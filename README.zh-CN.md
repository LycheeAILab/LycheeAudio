<div align="center">

<br>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/wordmark-dark.svg">
  <img src="figures/wordmark-light.svg" width="350" alt="LycheeAudio">
</picture>
</p>

**基于自然语言指令的多人场景语音合成**

[English](README.md) &nbsp; | &nbsp; **简体中文**

<a href="https://lycheeailab.github.io/LycheeAudio/?lang=zh"><img src="figures/badge-demo.svg" alt="提示词示例"></a> <a href="https://lab.lycheeai.com.cn/lychee-audio#online"><img src="figures/badge-studio.svg" alt="在线工作台"></a> <a href="ARCHITECTURE.zh-CN.md"><img src="figures/badge-model.svg" alt="模型架构"></a>

</div>

**LycheeAudio** 是 [LycheeAILab](https://github.com/LycheeAILab) 推出的多人对话语音合成模型。用一段提示词写下场景、角色和台词，模型就能遵循逐句指令，表现不同角色的语气、语速和接话时机，生成一段连贯的立体声对白。

## 最新动态

- **2026.12.18**　[互动提示词示例](https://lycheeailab.github.io/LycheeAudio/?lang=zh)和[架构说明](ARCHITECTURE.zh-CN.md)已上线。本次预览暂不包含模型权重和推理代码。

## 模型总览

<p align="center">
  <a href="figures/overview.zh-CN.svg"><picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="figures/overview.zh-CN.mobile.dark.svg">
    <source media="(max-width: 600px)" srcset="figures/overview.zh-CN.mobile.svg">
    <source media="(prefers-color-scheme: dark)" srcset="figures/overview.zh-CN.dark.svg">
    <img src="figures/overview.zh-CN.svg" width="96%" alt="LycheeAudio 推理总览。Gemma 编码场景、表演指令和台词，通过交叉注意力引导音频 Transformer 采样，最终解码为立体声。">
  </picture></a>
</p>

- **文本条件**　Gemma 编码完整提示词。投影层和连接器整合多层文本特征，供音频模型通过交叉注意力读取。
- **多人对话生成**　所有角色共享一条时间线。*L* 层音频 Transformer 经过 *K* 步采样，联合生成整场对白。
- **立体声解码**　音频 VAE 解码器重建声学特征，声码器将其合成为连续的双声道波形。

[查看模型架构与采样公式 →](ARCHITECTURE.zh-CN.md)

## 提示词示例

### 末班车 · 双人对白

> 末班车进站，两个人在站台上碰面。阿宁的女声低而温柔，小川的男声清亮，还有点喘。
>
> **阿宁**故意拖长“又”字，笑着打趣他。“你又迟到了。”<br>**小川**又惊又喜，马上接话。“你还在等我？”<br>**阿宁**扑哧一笑，轻快地回了一句。“哪次没等你。”

把最后一句改为“阿宁轻轻呼出一口气，停了一拍，像在自言自语”。台词完全相同，玩笑就有了告别的意味。

[老朋友的玩笑](https://lycheeailab.github.io/LycheeAudio/?lang=zh#last-train)　·　[最后一次告别](https://lycheeailab.github.io/LycheeAudio/?lang=zh#last-train/2)

<details>
<summary><strong>直播间 · 三人对白</strong></summary>

> 电台直播间里，两位主持人正在准备节目。小乔的女声清亮偏高，阿麦的男中音圆润，导播小芮的女声低沉，略带沙哑。
>
> **小乔**打着哈欠，漫不经心地问，“开播了吗？”<br>**阿麦**慢悠悠地回答，语气很笃定。“还有五秒。”<br>停了好一会儿，**小芮**面无表情地说，语调毫无起伏。“你俩已经播了一分钟了。”

[冷幽默](https://lycheeailab.github.io/LycheeAudio/?lang=zh#on-air)　·　[手忙脚乱](https://lycheeailab.github.io/LycheeAudio/?lang=zh#on-air/2)

</details>

## 致谢

LycheeAudio 使用了 [Lightricks 的 LTX-2.5](https://github.com/Lightricks/LTX-2) 音频组件和 [Google DeepMind 的 Gemma](https://github.com/google-deepmind/gemma) 文本编码器。
