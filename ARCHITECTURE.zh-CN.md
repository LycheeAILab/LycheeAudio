# LycheeAudio 模型架构

[LycheeAudio](README.zh-CN.md)　/　**模型架构**　·　[English](ARCHITECTURE.md)

LycheeAudio 接收一段自然语言提示词，在同一条音频潜变量序列上合成多人对白。场景、角色声音、台词和逐句表演要求共同构成一条文本序列。所有轮次共享同一时间网格，因此上一位说话人的停顿和下一位说话人的回应可以在同一条序列中建模。

<img src="figures/architecture.zh-CN.svg" width="100%" alt="左图展示从 Gemma 多层隐藏状态到条件速度场、迭代采样和立体声解码的路径。右图展开带旋转位置编码的门控自注意力、文本交叉注意力、门控前馈网络及三条残差连接。">

**图 1　LycheeAudio 推理架构。**（a）音频 Transformer 在每个噪声水平上预测整场对话的速度场。采样结束后，编解码器对最终状态解码一次。（b）单层音频 Transformer 的计算图。蓝色表示文本条件，棕色表示时间步调制，绿色表示音频处理。圆圈内的点和加号分别表示逐元素相乘和残差相加。

[查看原尺寸矢量图](figures/architecture.zh-CN.svg)　·　[LaTeX/TikZ 源文件](figures/architecture.tex)

## 1. 文本条件编码

给定提示词 $p$，Gemma 文本编码器输出多层隐藏状态 $H^{(0)},\ldots,H^{(J)}$。每层的形状为 $N\times d_g$，其中 $N$ 表示填充后的词元数。下文省略批次维度。模型在每一层对各词元分别做均方根归一化，沿特征维拼接各层的结果，并屏蔽填充位置。

$$
H = \operatorname{Concat}_{j=0}^{J}\bigl(\operatorname{RMSNorm}(H^{(j)})\bigr).
$$

拼接后的特征经过缩放，再由音频投影层 $W_a$ 映射到连接器的特征空间。连接器包含 $M$ 层一维 Transformer，每层依次执行带旋转位置编码的自注意力和前馈运算。连接器输出的 $c_p \in \mathbb{R}^{N\times d_c}$ 在所有采样步中复用。启用无分类器引导时，空提示词经过同一条路径得到 $c_{\varnothing}$。

## 2. 共享音频时间线

设目标时长为 $D$ 秒，编解码器的分析采样率为 $f_a$，梅尔谱的帧移为 $r$ 个采样点。参考实现采用四倍时间下采样，音频潜变量的帧数为

$$
T = \left\lceil \frac{D f_a}{4r}\right\rceil + 1.
$$

末尾额外的一帧用于因果编解码器的端点对齐。每帧包含 $C$ 个潜通道和 $F$ 个频率位置。在第 $i$ 步采样中，输入投影将 $x_i \in \mathbb{R}^{T\times (CF)}$ 映射为 $h_0 \in \mathbb{R}^{T\times d}$，后续 $L$ 层 Transformer 保持相同的时间分辨率。

### 单层音频 Transformer

在第 $\ell$ 层，记噪声水平 $\sigma_i$ 的时间步嵌入为 $e_i$。各调制子层根据该嵌入和层内可学习参数得到缩放量、偏移量和残差门控系数。省略层与子层的下标后，调制运算可以写成

$$
\mathcal{M}(h,e_i) = (1+\gamma_i)\odot\operatorname{RMSNorm}(h)+\beta_i.
$$

图 1b 中的三条残差路径依次为

$$
\begin{gathered}
u = h_\ell + g_{\mathrm{sa}}\odot\operatorname{SA}_{\mathrm{RoPE}}(\mathcal{M}_{\mathrm{sa}}(h_\ell,e_i)),\\
r_\ell = u+\operatorname{CA}(\operatorname{RMSNorm}(u),c_p),\\
h_{\ell+1} = r_\ell+g_{\mathrm{ff}}\odot\operatorname{FFN}(\mathcal{M}_{\mathrm{ff}}(r_\ell,e_i)).
\end{gathered}
$$

- **自注意力**根据音频时间位置，对查询向量和键向量施加旋转位置编码（RoPE）。
- **交叉注意力**由音频隐藏状态提供查询向量，文本条件提供键和值。图中画出基本路径，具体权重配置还可启用交叉注意力输入和输出的自适应调制。
- **前馈网络**先扩展隐藏层宽度，经过 GELU 非线性变换后，再投影回 $d$ 个通道。

最后，模型对 $h_L$ 施加随时间步调制的层归一化，再通过输出投影 $W_{\mathrm{out}}$ 还原到潜变量的宽度，得到速度场预测 $v_\theta$。

## 3. 引导采样与波形解码

采样从高斯噪声 $x_0$ 开始，沿[平移后的噪声调度曲线](lychee_audio/_core/schedule.py)执行 $K$ 次迭代，噪声水平从 $\sigma_0 \approx 1$ 降至 $\sigma_K=0$。固定当前状态 $x_i$，记场景提示词对应的预测为 $v_p=v_\theta(x_i,\sigma_i,c_p)$，空提示词对应的预测为 $v_{\varnothing}$。设无分类器引导（CFG）系数为 $w$，则引导后的速度场和欧拉更新分别为

$$
\begin{gathered}
v_i = v_{\varnothing}+w(v_p-v_{\varnothing}),\\
x_{i+1} = x_i+(\sigma_{i+1}-\sigma_i)v_i.
\end{gathered}
$$

当 $w=1$ 时，采样器跳过空提示词分支。参考实现默认执行 32 次更新，CFG 系数为 2.0，随机种子为 44。图 1 中的层数和网络宽度取决于具体的权重配置。

采样完成后，最终序列 $x_K$ 被重排为 $z \in \mathbb{R}^{C\times T\times F}$。音频 VAE 解码器重建声学特征，声码器将其转换为立体声波形。参考实现根据声码器输出采样率计算目标长度，每个声道保留 $S$ 个采样点，写入 16 位 PCM WAV 文件。左右声道共同承载所有角色的混音。

## 发布范围与致谢

LycheeAudio 使用 Google DeepMind 的 [Gemma](https://github.com/google-deepmind/gemma) 文本编码器。仓库提供[音频 Transformer](lychee_audio/_core/transformer.py)、[推理流程](lychee_audio/model.py)和[使用说明](README.zh-CN.md#推理)，暂不包含模型权重。
