<p align="center">
  <img src="docs/assets/lycheeaudio.svg" width="100%" alt="LycheeAudio by LycheeAILab. Set the scene. Direct every voice.">
</p>

<p align="center">
  <strong><a href="https://lycheeailab.github.io/LycheeAudio/">Explore the demo ↗</a></strong>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="ARCHITECTURE.md">Architecture</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="README.zh-CN.md">简体中文</a>
</p>

**LycheeAudio** is a text-to-speech (TTS) model for multi-speaker dialogue. Describe the scene and the voices in natural language, then write the dialogue in the same prompt. LycheeAudio closely follows your directions for each turn, from a hesitant pause to a sudden change of pace, and renders the conversation as one continuous stereo track.

## One script, two readings

Ning and Chuan meet on the platform as the last train pulls in. The words stay the same. A laugh or a pause changes what they mean.

| Dialogue | [An old joke ↗](https://lycheeailab.github.io/LycheeAudio/#last-train) | [A goodbye ↗](https://lycheeailab.github.io/LycheeAudio/#last-train/2) |
| --- | --- | --- |
| **Ning** “You’re late again.” | She playfully draws out *again*. | Her voice catches on *again*. |
| **Chuan** “You waited?” | He jumps in, delighted. | He whispers in disbelief. |
| **Ning** “I always do.” | She laughs before answering. | She exhales, waits a beat and speaks almost to herself. |

<details>
<summary><strong>Read the full prompt for <em>A goodbye</em></strong></summary>

> The last train pulls in as Ning and Chuan meet on the platform. Ning has a low, warm female voice. Chuan has a bright male voice and is slightly out of breath.
>
> Ning tries to sound casual, but her voice catches on the last word. “You’re late again.”
>
> Chuan asks in a whisper, barely believing it. “You waited?”
>
> Ning lets out a breath, waits a beat and answers almost to herself. “I always do.”

</details>

[Compare the two prompts](https://lycheeailab.github.io/LycheeAudio/#last-train)　·　[Try a three-speaker scene](https://lycheeailab.github.io/LycheeAudio/#on-air)

## Architecture

![LycheeAudio inference. Gemma encodes the scene, an audio transformer samples the conversation, and the audio VAE decoder and vocoder produce a stereo waveform.](docs/assets/architecture.svg)

All speakers share **one audio timeline**. A Gemma text encoder, audio projection and learned connector turn the prompt into context for the LTX-2.5 audio transformer. The transformer updates the whole scene at each sampling step. An audio VAE decoder and vocoder then convert the final latents into stereo audio.

[Read the architecture notes and sampling equations →](ARCHITECTURE.md)

## Release status

This preview includes the [interactive demo](https://lycheeailab.github.io/LycheeAudio/), prompt examples and architecture notes. Model weights and inference code are not included. To explore the demo locally, open [`docs/index.html`](docs/index.html) in a browser after cloning the repository.

Built with audio components from [LTX-2](https://github.com/Lightricks/LTX-2) and the [Gemma](https://github.com/google-deepmind/gemma) text encoder.
