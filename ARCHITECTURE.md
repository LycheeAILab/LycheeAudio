# LycheeAudio model architecture

[LycheeAudio](README.md)　/　**Architecture**　·　[简体中文](ARCHITECTURE.zh-CN.md)

LycheeAudio synthesizes multi-speaker dialogue as a single sequence of audio latents conditioned on one natural language prompt. The scene, voices, lines and delivery instructions form a single text sequence. All turns occupy the same temporal grid, so the model can represent a speaker’s pause and the next speaker’s response in the same sequence.

<img src="figures/architecture.svg" width="100%" alt="A. Gemma hidden states produce text context for an iterative audio velocity model and a stereo decoder. B. Each audio block contains gated self-attention with RoPE, text cross-attention and a gated feed-forward layer, with three residual connections.">

**Figure 1. LycheeAudio inference.** (a) The audio transformer predicts a velocity for the whole scene at each noise level. The codec decodes the final state once. (b) A single transformer block. Blue denotes the text path, ochre denotes timestep modulation and green denotes audio processing. Circled dots and plus signs denote elementwise products and residual additions.

[Full-size vector figure](figures/architecture.svg)　·　[LaTeX/TikZ source](figures/architecture.tex)

## 1. Text conditioning

For a prompt $p$, the Gemma encoder returns hidden states $H^{(0)},\ldots,H^{(J)}$. Each state has shape $N\times d_g$, where $N$ is the padded token count. The batch axis is omitted throughout. The text path applies RMS normalization independently to each token at each layer, concatenates the resulting features along the channel axis and masks padding.

$$
H = \operatorname{Concat}_{j=0}^{J}\bigl(\operatorname{RMSNorm}(H^{(j)})\bigr).
$$

After rescaling, an audio projection $W_a$ maps these features into the connector space. The connector consists of $M$ one-dimensional transformer blocks with rotary self-attention and feed-forward sublayers. Its output $c_p \in \mathbb{R}^{N\times d_c}$ supplies the text context at every sampling step. The empty prompt follows the same path to produce $c_{\varnothing}$ for classifier-free guidance.

## 2. Shared audio timeline

Let $D$ be the requested duration in seconds, $f_a$ the codec analysis rate and $r$ the mel hop length in samples. With a temporal downsampling factor of four, the reference implementation allocates

$$
T = \left\lceil \frac{D f_a}{4r}\right\rceil + 1
$$

latent frames, including the endpoint frame used by the causal codec. Each frame contains $C$ latent channels and $F$ frequency bins. At sampling step $i$, the input projection maps $x_i \in \mathbb{R}^{T\times (CF)}$ to $h_0 \in \mathbb{R}^{T\times d}$. The transformer then applies $L$ blocks at the same temporal resolution.

### Inside an audio transformer block

For layer $\ell$, let $e_i$ denote the embedding of noise level $\sigma_i$. For each modulated sublayer, a scale, shift and residual gate are derived from the timestep embedding and learned layer parameters. Write the modulation as

$$
\mathcal{M}(h,e_i) = (1+\gamma_i)\odot\operatorname{RMSNorm}(h)+\beta_i.
$$

The indices for the layer and sublayer are suppressed. The three residual paths in Figure 1b are

$$
\begin{gathered}
u = h_\ell + g_{\mathrm{sa}}\odot\operatorname{SA}_{\mathrm{RoPE}}(\mathcal{M}_{\mathrm{sa}}(h_\ell,e_i)),\\
r_\ell = u+\operatorname{CA}(\operatorname{RMSNorm}(u),c_p),\\
h_{\ell+1} = r_\ell+g_{\mathrm{ff}}\odot\operatorname{FFN}(\mathcal{M}_{\mathrm{ff}}(r_\ell,e_i)).
\end{gathered}
$$

- **Self-attention** applies rotary position embeddings (RoPE) to audio queries and keys using positions on the shared timeline.
- **Cross-attention** uses the audio states as queries and the text context as keys and values. The figure shows the base path. A checkpoint can additionally enable adaptive modulation of the cross-attention inputs and output.
- **Feed-forward layers** expand the hidden width, apply a GELU nonlinearity and project back to $d$ channels.

A timestep-modulated LayerNorm and a final projection $W_{\mathrm{out}}$ map $h_L$ back to the latent width to produce the velocity prediction $v_\theta$.

## 3. Guided sampling and decoding

Starting from Gaussian noise $x_0$, the sampler follows a [shifted noise schedule](lychee_audio/_core/schedule.py) from $\sigma_0 \approx 1$ to $\sigma_K=0$ over $K$ steps. For a fixed state $x_i$, define $v_p=v_\theta(x_i,\sigma_i,c_p)$ and let $v_{\varnothing}$ denote the corresponding prediction for the empty prompt. Classifier-free guidance (CFG) with scale $w$ and an Euler update give

$$
\begin{gathered}
v_i = v_{\varnothing}+w(v_p-v_{\varnothing}),\\
x_{i+1} = x_i+(\sigma_{i+1}-\sigma_i)v_i.
\end{gathered}
$$

At $w=1$ the sampler skips the empty-prompt prediction. The reference defaults are 32 updates, a guidance scale of 2.0 and seed 44. The layer counts and widths in Figure 1 are checkpoint-dependent.

The final sequence $x_K$ is reshaped to $z \in \mathbb{R}^{C\times T\times F}$. An audio VAE decoder reconstructs acoustic features and a vocoder produces a stereo waveform. The reference implementation trims it to $S$ samples per channel at the vocoder’s output rate and writes 16-bit PCM WAV. The two channels carry the stereo mix of all speakers.

## Scope and credits

LycheeAudio uses Google DeepMind’s [Gemma](https://github.com/google-deepmind/gemma) text encoder. See the [audio transformer](lychee_audio/_core/transformer.py), [inference loop](lychee_audio/model.py) and [usage instructions](README.md#inference). Model weights are not included.
