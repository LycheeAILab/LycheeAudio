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

<a href="ARCHITECTURE.zh-CN.md"><img src="figures/badge-model.svg" alt="模型架构"></a> <a href="#音频示例"><img src="figures/badge-demo.svg" alt="音频示例"></a> <a href="https://lab.lycheeai.com.cn/lychee-audio#online"><img src="figures/badge-studio.svg" alt="在线工作台"></a>

</div>

**LycheeAudio** 是 [LycheeAILab](https://github.com/LycheeAILab) 推出的多人对话语音合成模型。只需用一段自然语言写出场景、角色、台词和表演要求。模型会遵循逐句指令，把握每个角色的语气、语速和接话时机，生成一段连贯的立体声对白。

## 最新动态

- **发布预告**　计划在 Hugging Face 发布 **LycheeAudio Preview** 的模型权重。
- **2026.12.18**　发布 **LycheeAudio Preview** 的模型与推理代码，以及 5 段双人对白和对应的原始提示词。

## 模型列表

| 模型 | 状态 | 资源 |
| --- | --- | --- |
| **LycheeAudio Preview** | 当前版本 | [推理代码](#推理) · [音频示例](#音频示例) |
| **LycheeAudio Lite** | 待发布 | — |
| **LycheeAudio Pro** | 待发布 | — |

## 模型总览

<p align="center">
  <a href="figures/overview.zh-CN.svg"><picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="figures/overview.zh-CN.mobile.dark.svg">
    <source media="(max-width: 600px)" srcset="figures/overview.zh-CN.mobile.svg">
    <source media="(prefers-color-scheme: dark)" srcset="figures/overview.zh-CN.dark.svg">
    <img src="figures/overview.zh-CN.svg" width="96%" alt="LycheeAudio 推理总览。Gemma 将一段自然语言提示词编码成一条文本序列，通过交叉注意力引导音频 Transformer 采样，最终解码为立体声。">
  </picture></a>
</p>

- **文本条件**　Gemma 将整段提示词编码为一条序列。投影层和连接器整合多层特征，供交叉注意力读取。
- **多人对话生成**　所有角色共享一条时间线。*L* 层音频 Transformer 经过 *K* 步采样，联合生成整场对白。
- **立体声解码**　音频 VAE 解码器重建声学特征，声码器将其合成为连续的双声道波形。

[查看模型架构与采样公式 →](ARCHITECTURE.zh-CN.md)

## 音频示例

点击左侧波形试听，展开右侧提示词查看完整输入。

<table>
  <thead>
    <tr>
      <th width="30%" align="center">试听</th>
      <th align="left">原始提示词</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center" valign="middle">
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/backstage.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/backstage.small.svg">
          <img src="figures/audio/backstage.svg" width="204" alt="播放音频 0191 · 0:18">
        </picture></a>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>阿华_儿童：</strong>阿华抓住大师兄的衣袖，带着哭腔急切地恳求，语速飞快，生怕对方听不清。<br>“大师兄，快拉我上去啊，我还要上台唱戏啊。”</div>
        <details>
          <summary>展开完整提示词 · 0191</summary>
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
          <img src="figures/audio/0524.svg" width="204" alt="播放音频 0524 · 0:13">
        </picture></a>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>云飞_青年：</strong>云飞低垂眼帘，声音低沉而坚定，缓慢地吐出这句话，透露出三年的隐忍。<br>“我装了三年的傻子。”</div>
        <details>
          <summary>展开完整提示词 · 0524</summary>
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
          <img src="figures/audio/umbrella.svg" width="204" alt="播放音频 0041 · 0:14">
        </picture></a>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>小薇_青年：</strong>小薇被撞见，心头一紧，声音不自觉地拔高，带着颤抖，急于撇清关系，结结巴巴地开口，眼神闪躲。<br>“啊，他他是来接我的，来接我。”</div>
        <details>
          <summary>展开完整提示词 · 0041</summary>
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
          <img src="figures/audio/family-argument.svg" width="204" alt="播放音频 0011 · 0:26">
        </picture></a>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>母亲_中年：</strong>母亲别过脸去，从鼻腔发出一声冷哼，声音压抑而平直，带着赌气的意味。<br>“哼，成、成、成。”</div>
        <details>
          <summary>展开完整提示词 · 0011</summary>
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
          <img src="figures/audio/0010.svg" width="204" alt="播放音频 0010 · 0:24">
        </picture></a>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>女反派_青年：</strong>她深吸一口气，声音变得机械而平稳，逐字报出坐标，仿佛在宣读文件。<br>“坐标是，天零三、地幺幺、人三幺二。”</div>
        <details>
          <summary>展开完整提示词 · 0010</summary>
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

## 推理

**本次发布不含模型权重。** 本地推理需要三个配套的 safetensors 文件。音频主模型包含 Transformer 和连接器，Gemma 文本编码器文件包含分词器和音频投影层，音频 VAE 文件包含解码器和声码器。

使用 Python 3.12 和适配当前设备的 PyTorch，在仓库根目录执行以下命令。请将权重路径替换为本地路径。[输入文件](examples/0191.txt)是试听 0191 的完整提示词。

```bash
python -m pip install .
python infer.py \
  --checkpoint models/audio.safetensors \
  --text-encoder models/text_encoder.safetensors \
  --audio-vae models/audio_vae.safetensors \
  --prompt-file examples/0191.txt --duration 18.32 --output dialogue.wav
```

单次推理可以调用 [`infer()`](lychee_audio/model.py)。生成多段对白时，加载一次 [`LycheeAudio`](lychee_audio/model.py)，再逐段调用 `generate()`。

<details>
<summary>Python 接口与采样参数</summary>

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

- 用 `--prompt` 或 `--prompt-file` 传入一整段提示词，时长单位为秒。
- 默认执行 32 步欧拉采样，CFG 为 2.0，随机种子为 44。设置 `--cfg 1` 可跳过空提示词分支。
- 只传入三个权重路径和 `--check` 即可在 CPU 上检查张量名称与形状。默认推理设备为 `cuda:0`，可通过 `--device cpu` 切换到 CPU。
- [音频 Transformer](lychee_audio/_core/transformer.py) · [文本条件编码](lychee_audio/conditioning.py) · [权重加载](lychee_audio/weights.py)

依次执行 `python -m pip install ".[test]"` 和 `python -m pytest` 可以运行[离线测试](tests/test_inference.py)。测试使用随机初始化的小型模型验证推理流程，实际音质需要使用训练后的权重评估。

</details>

## 致谢

感谢 Google DeepMind 提供 [Gemma](https://github.com/google-deepmind/gemma) 文本编码器，感谢西北工业大学 ASLP 团队提供音频示例所用的 [DRAMA-Eval](https://github.com/ASLP-lab/DRAMA-Eval) 脚本（[Hu 等，2026](https://arxiv.org/abs/2610.31796)）。
