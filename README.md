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

<a href="ARCHITECTURE.md"><img src="figures/badge-model.svg" alt="Architecture"></a> <a href="#audio-demos"><img src="figures/badge-demo.svg" alt="Audio Demos"></a> <a href="https://lab.lycheeai.com.cn/lychee-audio#online"><img src="figures/badge-studio.svg" alt="Online Studio"></a>

</div>

**LycheeAudio** is a multi-speaker text-to-speech model from [LycheeAILab](https://github.com/LycheeAILab). Describe the whole scene in one natural language prompt, including each speaker’s lines and how to deliver them. LycheeAudio follows your directions for tone, pacing and timing to generate a continuous stereo conversation.

## News

- **Coming next** &nbsp; We plan to publish the **LycheeAudio Preview** weights on Hugging Face.
- **2026.12.18** &nbsp; We released the model and inference code for **LycheeAudio Preview**, along with five two-speaker demos and their original prompts.

## Models

| Model | Status | Resources |
| --- | --- | --- |
| **LycheeAudio Preview** | Current release | [Inference code](#inference) · [Audio demos](#audio-demos) |
| **LycheeAudio Lite** | Upcoming | — |
| **LycheeAudio Pro** | Upcoming | — |

## Model Overview

<p align="center">
  <a href="figures/overview.svg"><picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="figures/overview.mobile.dark.svg">
    <source media="(max-width: 600px)" srcset="figures/overview.mobile.svg">
    <source media="(prefers-color-scheme: dark)" srcset="figures/overview.dark.svg">
    <img src="figures/overview.svg" width="96%" alt="Gemma encodes a single natural language prompt. The audio transformer attends to the text context at each sampling step, then a VAE decoder and vocoder produce stereo audio.">
  </picture></a>
</p>

- **Text conditioning.** Gemma encodes one prompt. A connector maps its features to the cross-attention context.
- **Multi-speaker generation.** The *L*-layer audio transformer refines all turns together over *K* sampling steps.
- **Stereo decoding.** The audio VAE decoder and vocoder turn the final latents into a stereo waveform.

[Architecture and sampling equations →](ARCHITECTURE.md)

## Audio Demos

Click a waveform to play the audio. Expand the prompt on the right to read the full input.

<table>
  <thead>
    <tr>
      <th width="30%" align="center">Audio</th>
      <th align="left">Original prompt · Mandarin</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center" valign="middle">
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/backstage.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/backstage.small.svg">
          <img src="figures/audio/backstage.svg" width="204" alt="Play sample 0191 · 0:18">
        </picture></a>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>阿华_儿童：</strong>阿华抓住大师兄的衣袖，带着哭腔急切地恳求，语速飞快，生怕对方听不清。<br>“大师兄，快拉我上去啊，我还要上台唱戏啊。”</div>
        <details>
          <summary>Full prompt · 0191</summary>
          <p lang="zh-CN">背景：昏暗的戏班休息室内，年幼的阿华刚从噩梦中惊醒，呼吸急促，眼神涣散。大师兄坐在床边，一只手轻拍他的后背，试图将他从恐惧中拉回现实。窗外隐约传来前台的锣鼓声，与屋内的寂静形成对比。<br>
<br>
阿华_儿童：男童，约七八岁，声音尖细清亮，惊恐时音调急剧上扬，哭腔明显，语速快。<br>
大师兄_青年：青年男性，约二十出头，声音温暖浑厚，沉稳有力，安抚时语速平缓，带气声。<br>
<br>
阿华_儿童：<br>
阿华猛地从床上坐起，眼睛圆睁，仿佛还在坠落中，他用尖利的声音急促地呼喊，带着强烈的回声。<br>
“我又摔下去了！”<br>
<br>
阿华_儿童：<br>
阿华蜷缩着身子，声音低沉哽咽，断断续续地吐字，眼中含泪，满是委屈与恐惧。<br>
“这次回去，师傅一定要打死我啊。”<br>
<br>
大师兄_青年：<br>
大师兄俯身靠近床边，语气沉稳而坚定，仿佛要穿透黑暗，给阿华传递力量。<br>
“不用怕，大师兄一定把你拉上来，抓紧了。”<br>
<br>
阿华_儿童：<br>
阿华抓住大师兄的衣袖，带着哭腔急切地恳求，语速飞快，生怕对方听不清。<br>
“大师兄，快拉我上去啊，我还要上台唱戏啊。”<br>
<br>
大师兄_青年：<br>
大师兄轻轻将阿华搂入怀中，声音温柔得像哄婴儿入睡，气声明显，试图平复他的情绪。<br>
“阿华，你回到台上了，你没事，放心吧！”<br>
<br>
大师兄_青年：<br>
大师兄松开阿华，目光明亮，语气转为轻快，带着鼓励的笑意，仿佛一切阴霾都已散去。<br>
“咱们哥俩继续唱下去吧！”</p>
        </details>
      </td>
    </tr>
    <tr>
      <td align="center" valign="middle">
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/0524.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/0524.small.svg">
          <img src="figures/audio/0524.svg" width="204" alt="Play sample 0524 · 0:13">
        </picture></a>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>云飞_青年：</strong>云飞低垂眼帘，声音低沉而坚定，缓慢地吐出这句话，透露出三年的隐忍。<br>“我装了三年的傻子。”</div>
        <details>
          <summary>Full prompt · 0524</summary>
          <p lang="zh-CN">背景：僻静的柴房内，光线昏暗，干草堆旁，云飞与老者对峙而立。云飞刚伪装成柴夫被揭穿，空气中弥漫着紧张与压抑。远处隐约传来悲伤的背景音乐，更添沉重。<br>
<br>
云飞_青年：青年男性，音色低沉，语速缓慢，带有压抑的悲痛与坚定。<br>
老者_中年：中年男性，音色沙哑，语速平稳，语气带有推断与肯定。<br>
<br>
云飞_青年：<br>
旁白响起，云飞的声音低沉而缓慢，带着沉重的悲痛与遗憾，仿佛在回忆中挣扎。<br>
“没想到出师未捷已死在石少峰的手下。”<br>
<br>
老者_中年：<br>
老者目光锐利，盯着云飞，沙哑的声音平稳地陈述，带着一丝推断的意味。<br>
“你给石少峰做柴夫。”<br>
<br>
老者_中年：<br>
老者语气转为肯定，沙哑而有力，仿佛看穿了一切，直指云飞的真实目的。<br>
“就是为了找机会给你哥哥报仇。”<br>
<br>
云飞_青年：<br>
云飞低垂眼帘，声音低沉而坚定，缓慢地吐出这句话，透露出三年的隐忍。<br>
“我装了三年的傻子。”<br>
<br>
云飞_青年：<br>
云飞抬起头，目光坚毅，声音坚实有力，低沉的音调中充满决心。<br>
“就是要等这个机会。”</p>
        </details>
      </td>
    </tr>
    <tr>
      <td align="center" valign="middle">
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/umbrella.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/umbrella.small.svg">
          <img src="figures/audio/umbrella.svg" width="204" alt="Play sample 0041 · 0:14">
        </picture></a>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>小薇_青年：</strong>小薇被撞见，心头一紧，声音不自觉地拔高，带着颤抖，急于撇清关系，结结巴巴地开口，眼神闪躲。<br>“啊，他他是来接我的，来接我。”</div>
        <details>
          <summary>Full prompt · 0041</summary>
          <p lang="zh-CN">背景：雨夜，狭窄的街巷中，昏暗的路灯下，小薇与小平头被意外撞见，两人神色慌张，试图解释为何深夜共处。雨声淅沥，远处传来紧张的背景音乐，气氛压抑而微妙。<br>
<br>
小薇_青年：青年女性，音色偏尖细，语速快且不稳，紧张时易口吃。<br>
小平头_青年：青年男性，音色平稳干净，语速适中，试图保持镇定。<br>
<br>
小薇_青年：<br>
小薇被撞见，心头一紧，声音不自觉地拔高，带着颤抖，急于撇清关系，结结巴巴地开口，眼神闪躲。<br>
“啊，他他是来接我的，来接我。”<br>
<br>
小薇_青年：<br>
对方显然不信，小薇更慌了，音调愈发尖锐，语速急促，话语间带着迟疑，手指无意识地绞着衣角。<br>
“那个我我是跟他我们俩看的电影。”<br>
<br>
小平头_青年：<br>
小平头见小薇语无伦次，赶紧接过话头，他深吸一口气，努力让声音平稳，但语速稍慢，带着一丝不易察觉的迟疑。<br>
“我我来送伞。”<br>
<br>
小平头_青年：<br>
见对方仍盯着他，小平头强装镇定，重复着解释，这次语气更肯定，语速流畅了些，试图用平静的外表掩盖内心的不安。<br>
“下雨了，我回来送伞。”</p>
        </details>
      </td>
    </tr>
    <tr>
      <td align="center" valign="middle">
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/family-argument.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/family-argument.small.svg">
          <img src="figures/audio/family-argument.svg" width="204" alt="Play sample 0011 · 0:26">
        </picture></a>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>母亲_中年：</strong>母亲别过脸去，从鼻腔发出一声冷哼，声音压抑而平直，带着赌气的意味。<br>“哼，成、成、成。”</div>
        <details>
          <summary>Full prompt · 0011</summary>
          <p lang="zh-CN">背景：简陋的屋内，昏黄的灯光下，一对夫妻因儿子远行之事发生争执。窗外隐约传来动荡时期的喧嚣，室内气氛凝重，弦乐背景音乐缓缓流淌，更添压抑。<br>
<br>
父亲_老年：老年男性，声音浑厚低沉，语速偏慢，带岁月沧桑感，语气严肃。<br>
母亲_中年：中年女性，音色柔和，语速略快，情绪易波动，带担忧与急切。<br>
<br>
父亲_老年：<br>
父亲坐在木椅上，眉头紧锁，语气缓慢而沉重，试图用道理说服妻子。<br>
“太阳、水和柴火我们都可以不出去买，可这盐巴就不一样了。”<br>
<br>
母亲_中年：<br>
母亲停下手中的活计，转身面向丈夫，声音带着恳切与不安，为儿子辩解。<br>
“现在世道这么乱，我这也是为了我们儿子。”<br>
<br>
母亲_中年：<br>
她向前一步，眼神焦虑，声音因担忧而微微发颤，句尾上扬，急切地追问。<br>
“他去那么老远的地方，你能放心吗？”<br>
<br>
父亲_老年：<br>
父亲猛地一拍桌子，声音陡然严厉，语速加快，不耐烦地打断妻子的话。<br>
“妇道人家，你懂得什么？”<br>
<br>
父亲_老年：<br>
他站起身，居高临下地瞪着妻子，一字一顿地宣告，语气不容置疑。<br>
“这个家还得我说了算。”<br>
<br>
母亲_中年：<br>
母亲别过脸去，从鼻腔发出一声冷哼，声音压抑而平直，带着赌气的意味。<br>
“哼，成、成、成。”<br>
<br>
母亲_中年：<br>
她垂下眼帘，声音低缓无力，带着深深的失望，仿佛耗尽了所有力气。<br>
“想要干什么就干什么吧。”</p>
        </details>
      </td>
    </tr>
    <tr>
      <td align="center" valign="middle">
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/0010.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/0010.small.svg">
          <img src="figures/audio/0010.svg" width="204" alt="Play sample 0010 · 0:24">
        </picture></a>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>女反派_青年：</strong>她深吸一口气，声音变得机械而平稳，逐字报出坐标，仿佛在宣读文件。<br>“坐标是，天零三、地幺幺、人三幺二。”</div>
        <details>
          <summary>Full prompt · 0010</summary>
          <p lang="zh-CN">背景：一间宽敞的机密办公室内，灯光冷白，墙上挂着大型地图。女下属站在办公桌前，将军坐在桌后，气氛严肃。背景音乐低回，空间带有回响。<br>
<br>
女反派_青年：青年女性，音色清脆，略带紧张，语速急促，音高较高。<br>
将军_中年：中年男性，音色浑厚，语速缓慢沉稳，音调低沉，语气不容置喙。<br>
<br>
女反派_青年：<br>
她站在桌前，双手微微握拳，急切地辩解，试图推卸责任，声音带着委屈。<br>
“将军，刚才我不是有意的，他们根本就是心猿意马，心不在焉。”<br>
<br>
将军_中年：<br>
他眉头微皱，抬手打断她，语气低沉而果断，透出不耐烦。<br>
“行了，你不必多说。”<br>
<br>
将军_中年：<br>
他目光锐利，直视她，语气冷静而直接，下达命令。<br>
“去把三组密码报出来。”<br>
<br>
女反派_青年：<br>
她深吸一口气，声音变得机械而平稳，逐字报出坐标，仿佛在宣读文件。<br>
“坐标是，天零三、地幺幺、人三幺二。”<br>
<br>
将军_中年：<br>
他微微点头，目光专注，缓慢而清晰地重复坐标，确认信息。<br>
“天零三，地幺幺，人三幺二。”</p>
        </details>
      </td>
    </tr>
  </tbody>
</table>

## Inference

**Model weights are not included.** Local inference requires three compatible safetensors files. The audio checkpoint contains the transformer and connector, the packed Gemma encoder includes the tokenizer and audio projection, and the audio VAE file contains the decoder and vocoder.

Use Python 3.12 and a PyTorch build for your device. From the repository root, run the following with your local file paths. The [input file](examples/0191.txt) contains the full prompt for demo 0191.

```bash
python -m pip install .
python infer.py \
  --checkpoint models/audio.safetensors \
  --text-encoder models/text_encoder.safetensors \
  --audio-vae models/audio_vae.safetensors \
  --prompt-file examples/0191.txt --duration 18.32 --output dialogue.wav
```

For a single prompt, use [`infer()`](lychee_audio/model.py). For multiple prompts, load [`LycheeAudio`](lychee_audio/model.py) once and call `generate()` for each conversation.

<details>
<summary>Python API and sampling options</summary>

```python
from pathlib import Path
from lychee_audio import LycheeAudio, ModelPaths, save_wav

paths = ModelPaths(
    checkpoint="models/audio.safetensors",
    text_encoder="models/text_encoder.safetensors",
    audio_vae="models/audio_vae.safetensors",
)
model = LycheeAudio(paths, device="cuda:0")
prompt = Path("examples/0191.txt").read_text(encoding="utf-8")
audio = model.generate(prompt, duration=18.32, steps=32, cfg=2.0, seed=44)
save_wav(audio, "output.wav")
```

- Pass one complete prompt with `--prompt` or `--prompt-file`. The duration is in seconds.
- Defaults are 32 Euler steps, CFG 2.0 and seed 44. Set `--cfg 1` to skip the empty-prompt pass.
- Use `--check` with just the three model paths to check keys and shapes on CPU. Use `--device cpu` for CPU inference. The default device is `cuda:0`.
- [Audio transformer](lychee_audio/_core/transformer.py) · [Text conditioning](lychee_audio/conditioning.py) · [Weight loading](lychee_audio/weights.py)

Run the [offline tests](tests/test_inference.py) with `python -m pip install ".[test]"` and `python -m pytest`. They use small random models to verify the inference path. Speech quality depends on the trained weights.

</details>

## Acknowledgements

We thank Google DeepMind for [Gemma](https://github.com/google-deepmind/gemma), our text encoder, and the ASLP team for the [DRAMA-Eval](https://github.com/ASLP-lab/DRAMA-Eval) scripts used in the audio demos ([Hu et al., 2026](https://arxiv.org/abs/2610.31796)).
