# How LycheeAudio renders a scene

[LycheeAudio](README.md)　/　**Architecture**　·　[简体中文](ARCHITECTURE.zh-CN.md)

The pause between a question and its answer can change the meaning of both lines. LycheeAudio models all turns on **one shared audio timeline**. One prompt describes the speakers, their lines and how each line should sound. The model generates one continuous stereo recording.

![A scene prompt passes through Gemma and an audio connector. The context guides iterative sampling from noise, followed by VAE decoding and a vocoder.](docs/assets/architecture.svg)

## 1. Encode the direction

Consider the line *“I waited.”* In a prompt, the same words can come with different instructions.

> She answers immediately, laughing. “I waited.”

> She takes a breath. In a low, even voice, she says, “I waited.”

The **Gemma text encoder** reads the full prompt, including the other speaker’s lines. For each token, the conditioning path normalizes hidden states from multiple layers using their root mean square, concatenates them and masks padding. An audio projection and a learned connector transform these features into the context used by the audio transformer.

Speaker descriptions and delivery cues travel through this same text path. They do not require speaker IDs, separate style tags or timestamps for each turn.

## 2. Sample one sequence for the conversation

The audio-only transformer follows the [LTX-2](https://github.com/Lightricks/LTX-2) architecture. The requested duration determines how many latent frames to allocate. The seed initializes a sequence of Gaussian noise with that length.

At each step, **self-attention** connects positions on the audio timeline. **Cross-attention** lets those positions attend to the prompt context. The transformer predicts a velocity for the entire sequence, so a single update covers all speakers and the spaces between their turns.

<details>
<summary><strong>Sampling equations and reference settings</strong></summary>

The reference implementation uses the LTX-2 noise schedule. With classifier-free guidance (CFG), the same audio state is evaluated against the scene prompt and an empty prompt. For guidance scale $w$, the velocity is

$$
v = v_{\mathrm{empty}} + w\,(v_{\mathrm{scene}} - v_{\mathrm{empty}}).
$$

At $w=1$, only the scene prediction is needed. An Euler step advances the latent sequence from one noise level to the next.

$$
x_{i+1} = x_i + (\sigma_{i+1} - \sigma_i)\,v.
$$

| Setting | Reference default | Role |
| --- | ---: | --- |
| Sampling steps | 32 | Number of latent updates |
| CFG scale | 2.0 | Strength of the difference between the two predictions |
| Seed | 44 | Initialization of the noise sequence |

The duration is specified separately for each scene. These values describe the reference sampler. Individual demo settings may vary.

</details>

## 3. Decode the waveform

After the final update, the sequence is reshaped into the audio codec’s latent grid. The **audio VAE decoder** reconstructs acoustic features and the **vocoder** converts them into a two-channel waveform. The reference implementation trims the waveform to the requested sample count at the vocoder’s output rate and writes a 16-bit PCM WAV.

The left and right channels carry the stereo mix of all voices.

## Scope and credits

This overview covers inference. The preview includes documentation and examples. Model weights and inference code are outside this release.

LycheeAudio uses the audio components of [Lightricks’ LTX-2.5](https://github.com/Lightricks/LTX-2) and the [Gemma](https://github.com/google-deepmind/gemma) text encoder from Google DeepMind.
