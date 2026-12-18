<div align="center">

<br>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/wordmark-dark.svg">
  <img src="figures/wordmark-light.svg" width="350" alt="LycheeAudio">
</picture>
</p>

**Multi-Speaker TTS with Natural&nbsp;Language&nbsp;Control**

**English** &nbsp; | &nbsp; [简体中文](README.zh-CN.md)

<a href="https://lycheeailab.github.io/LycheeAudio/"><img src="figures/badge-demo.svg" alt="Prompt Demo"></a> <a href="https://lab.lycheeai.com.cn/lychee-audio#online"><img src="figures/badge-studio.svg" alt="Online Studio"></a> <a href="ARCHITECTURE.md"><img src="figures/badge-model.svg" alt="Architecture"></a>

</div>

**LycheeAudio** is a multi-speaker text-to-speech model from [LycheeAILab](https://github.com/LycheeAILab). Describe the scene, the voices and the dialogue in a single prompt. LycheeAudio closely follows your directions for each speaker’s tone, pacing and timing, generating the entire conversation as one continuous stereo track.

## News

- **2026.12.18** &nbsp; We released the [prompt demo](https://lycheeailab.github.io/LycheeAudio/) and [architecture notes](ARCHITECTURE.md) without model weights or inference code.

## Model Overview

<p align="center">
  <a href="figures/overview.svg"><picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="figures/overview.mobile.dark.svg">
    <source media="(max-width: 600px)" srcset="figures/overview.mobile.svg">
    <source media="(prefers-color-scheme: dark)" srcset="figures/overview.dark.svg">
    <img src="figures/overview.svg" width="96%" alt="Gemma encodes the scene, directions and dialogue. The audio transformer attends to the text context at each sampling step, then a VAE decoder and vocoder produce stereo audio.">
  </picture></a>
</p>

- **Text conditioning.** A learned connector maps Gemma features to the context used in cross-attention.
- **Multi-speaker generation.** The *L*-layer audio transformer refines all turns together over *K* sampling steps.
- **Stereo decoding.** The audio VAE decoder and vocoder turn the final latents into a stereo waveform.

[Architecture and sampling equations →](ARCHITECTURE.md)

## Prompt Examples

### The last train · Two speakers

> The last train pulls in as Ning and Chuan meet on the platform. Ning has a low, warm female voice. Chuan has a bright male voice and is slightly out of breath.
>
> **Ning** teases him, stretching out the last word. “You’re late again.”<br>**Chuan** jumps in, delighted. “You waited?”<br>**Ning** gives a short laugh and answers lightly. “I always do.”

In the second take, Ning takes a breath and waits a beat before saying *“I always do.”* The words stay the same, but the joke becomes a goodbye.

[An old joke](https://lycheeailab.github.io/LycheeAudio/#last-train)　·　[A goodbye](https://lycheeailab.github.io/LycheeAudio/#last-train/2)

<details>
<summary><strong>On air · Three speakers</strong></summary>

> Two hosts are in a radio studio. Jo has a clear, high female voice. Max has a smooth baritone. The producer, Rae, has a low, slightly raspy female voice.
>
> **Jo** asks casually, mid-yawn. “Are we live?”<br>**Max** replies slowly, sounding certain. “In five seconds.”<br>After a long beat, **Rae** delivers the news in a perfectly flat voice. “You’ve been live for a minute.”

[Deadpan](https://lycheeailab.github.io/LycheeAudio/#on-air)　·　[Panic](https://lycheeailab.github.io/LycheeAudio/#on-air/2)

</details>

## Acknowledgements

LycheeAudio builds on [Lightricks’ LTX-2.5](https://github.com/Lightricks/LTX-2) audio components and [Google DeepMind’s Gemma](https://github.com/google-deepmind/gemma) text encoder.
