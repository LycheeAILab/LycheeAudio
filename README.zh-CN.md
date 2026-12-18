<p align="center">
  <img src="docs/assets/lycheeaudio.svg" width="100%" alt="LycheeAILab 出品的 LycheeAudio。写下场景，导演每个声音。">
</p>

<p align="center">
  <strong><a href="https://lycheeailab.github.io/LycheeAudio/?lang=zh">打开互动示例 ↗</a></strong>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="ARCHITECTURE.zh-CN.md">模型架构</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="README.md">English</a>
</p>

**LycheeAudio** 是一款面向多人场景对白的语音合成模型。用自然语言写下场景、人物音色和台词，告诉模型谁要压低声音，谁急着接话，谁停一拍才回答。LycheeAudio 会遵循这些逐句指令，将整场对话合成为一段连续的立体声音频。

## 同一段台词，两种演法

末班车进站，阿宁和小川在站台上碰面。一句“哪次没等你”，笑着接话是玩笑，停一拍再说就像告别。

| 台词 | [老朋友的玩笑 ↗](https://lycheeailab.github.io/LycheeAudio/?lang=zh#last-train) | [最后一次告别 ↗](https://lycheeailab.github.io/LycheeAudio/?lang=zh#last-train/2) |
| --- | --- | --- |
| **阿宁** “你又迟到了。” | 故意拖长“又”字，笑着打趣他。 | 装作若无其事，最后一个字却有些哽咽。 |
| **小川** “你还在等我？” | 又惊又喜，马上接话。 | 有些难以置信，压低声音问。 |
| **阿宁** “哪次没等你。” | 扑哧一笑，轻快地回了一句。 | 轻轻呼出一口气，停了一拍，像在自言自语。 |

<details>
<summary><strong>展开查看「最后一次告别」的完整提示词</strong></summary>

> 末班车进站，两个人在站台上碰面。阿宁的女声低而温柔，小川的男声清亮，还有点喘。
>
> 阿宁装作若无其事，最后一个字却有些哽咽。“你又迟到了。”
>
> 小川有些难以置信，压低声音问，“你还在等我？”
>
> 阿宁轻轻呼出一口气，停了一拍，像在自言自语。“哪次没等你。”

</details>

[对照两版提示词](https://lycheeailab.github.io/LycheeAudio/?lang=zh#last-train)　·　[试试三人对白「直播间」](https://lycheeailab.github.io/LycheeAudio/?lang=zh#on-air)

## 模型架构

LycheeAudio 在**同一条音频时间线**上建模整场对话。Gemma 文本编码器和音频连接器对完整提示词编码一次，LTX-2.5 音频 Transformer 在每个采样步复用文本条件，联合更新所有角色的对白。

<img src="figures/architecture.zh-CN.svg" width="100%" alt="左图展示从 Gemma 多层隐藏状态到条件速度场、迭代采样和立体声解码的路径。右图展开带旋转位置编码的门控自注意力、文本交叉注意力、门控前馈网络及三条残差连接。">

**图 1**　（a）文本条件编码、潜变量迭代采样与立体声波形解码。（b）单层音频 Transformer 的内部结构。在自注意力和前馈网络之间，交叉注意力以音频隐藏状态作为查询，从文本条件中读取键和值。

[架构说明与公式](ARCHITECTURE.zh-CN.md)　·　[原尺寸矢量图](figures/architecture.zh-CN.svg)　·　[TikZ 源文件](figures/architecture.tex)

## 发布范围

本次预览包含[互动示例](https://lycheeailab.github.io/LycheeAudio/?lang=zh)、提示词和架构说明，暂不提供模型权重及推理代码。克隆仓库后，用浏览器打开 [`docs/index.html`](docs/index.html) 即可在本地浏览示例。

感谢 [LTX-2](https://github.com/Lightricks/LTX-2) 提供的音频组件和 [Gemma](https://github.com/google-deepmind/gemma) 文本编码器。
