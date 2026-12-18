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

![推理流程。Gemma 编码整段场景提示词，引导音频 Transformer 对整场对话采样。音频 VAE 解码器与声码器将结果还原为立体声。](docs/assets/architecture.zh-CN.svg)

所有角色共享**同一条音频时间线**。Gemma 文本编码器、音频投影层和可学习的连接器将提示词转换成文本条件。LTX-2.5 音频 Transformer 在每一步采样时更新整场对话的潜变量，最后由音频 VAE 解码器和声码器还原出立体声波形。

[深入了解模型架构与采样公式 →](ARCHITECTURE.zh-CN.md)

## 发布范围

本次预览包含[互动示例](https://lycheeailab.github.io/LycheeAudio/?lang=zh)、提示词和架构说明，暂不提供模型权重及推理代码。克隆仓库后，用浏览器打开 [`docs/index.html`](docs/index.html) 即可在本地浏览示例。

感谢 [LTX-2](https://github.com/Lightricks/LTX-2) 提供的音频组件和 [Gemma](https://github.com/google-deepmind/gemma) 文本编码器。
