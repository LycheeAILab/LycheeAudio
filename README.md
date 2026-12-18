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

- **2026.12.18** &nbsp; Five [Mandarin demos](#audio-demos) and prompts are live. Weights and inference code are not included.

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

Select a title or play icon to open the MP3. Expand any excerpt to read the full Chinese prompt.

<table>
  <thead>
    <tr>
      <th width="30%" align="center">Audio</th>
      <th align="left">Original prompt · Mandarin</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center" valign="top">
        <strong><a href="https://lycheeailab.github.io/LycheeAudio/audio/chives.mp3">A family joke</a></strong><br>
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/chives.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/chives.small.svg">
          <img src="figures/audio/chives.svg" width="204" alt="Play A family joke · 0:16">
        </picture></a><br>
        <sub>3 speakers</sub>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>辗迟_青年：</strong>他忽然眨眨眼，嘴角微微上扬，一本正经地压低声音，用平直的语调抛出一个俏皮的玩笑。<br>“你牙上有韭菜。”</div>
        <details>
          <summary>Full prompt · 0131</summary>
          <p lang="zh-CN">背景：温馨的家庭客厅内，母亲伤感地诉说着遗憾，儿子用玩笑化解悲伤，气氛由沉重转为轻快，父亲在一旁欣慰地看着。<br>
<br>
辗迟母亲_中年：中年女性，音色温暖，气声较重，标准普通话，带宠溺语气。<br>
辗迟_青年：青年男性，音色清亮温暖，标准普通话，语速适中，富有弹性。<br>
爸爸_中年：中年男性，音色浑厚温暖，富有磁性，标准普通话，语速缓慢。<br>
<br>
辗迟母亲_中年：<br>
她垂下眼帘，声音轻得几乎像叹息，气声裹着哽咽，缓慢而无力地诉说着，仿佛每个字都带着自责。<br>
“也没能让你亲眼看到妈的样子。”<br>
<br>
辗迟_青年：<br>
他凝视着母亲，目光温柔而坚定，声音清亮平稳，带着安抚的暖意，缓缓说道。<br>
“妈，我现在才看得无比清晰。”<br>
<br>
辗迟_青年：<br>
他忽然眨眨眼，嘴角微微上扬，一本正经地压低声音，用平直的语调抛出一个俏皮的玩笑。<br>
“你牙上有韭菜。”<br>
<br>
辗迟母亲_中年：<br>
她先是一愣，随即忍不住笑出声，鼻音轻哼，语气带着宠溺和无奈，像在责备又像在纵容。<br>
“嗯，臭小子，这你也能听得见？”<br>
<br>
辗迟_青年：<br>
他得意地挑了挑眉，语速轻快，声音里满是笑意，尾音上扬，带着调皮的孩子气。<br>
“不用听啊，闻就闻到了。”<br>
<br>
爸爸_中年：<br>
他站在一旁，看着母子俩的互动，鼻音轻应，声音浑厚而缓慢，带着欣慰和感慨，仿佛在回忆什么。<br>
“嗯，这回更像了。”</p>
        </details>
      </td>
    </tr>
    <tr>
      <td align="center" valign="top">
        <strong><a href="https://lycheeailab.github.io/LycheeAudio/audio/umbrella.mp3">Just an umbrella</a></strong><br>
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/umbrella.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/umbrella.small.svg">
          <img src="figures/audio/umbrella.svg" width="204" alt="Play Just an umbrella · 0:14">
        </picture></a><br>
        <sub>2 speakers</sub>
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
      <td align="center" valign="top">
        <strong><a href="https://lycheeailab.github.io/LycheeAudio/audio/hospital.mp3">At the bedside</a></strong><br>
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/hospital.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/hospital.small.svg">
          <img src="figures/audio/hospital.svg" width="204" alt="Play At the bedside · 0:17">
        </picture></a><br>
        <sub>4 speakers</sub>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>佳莉_青年：</strong>佳莉躺在病床上，费力地睁开眼，用虚弱沙哑的声音缓慢地开口，气若游丝。<br>“若珊，谢谢你救了我。”</div>
        <details>
          <summary>Full prompt · 0203</summary>
          <p lang="zh-CN">背景：安静的医院病房内，阳光透过窗帘洒落，病床上的佳莉刚苏醒，医生和几位朋友围在床边，气氛凝重而关切。<br>
<br>
医生_中年：中年女性，声音沉稳清晰，语速平缓，带有专业医护人员的口吻。<br>
佳莉_青年：青年女性，声音虚弱沙哑，带有气声，语速缓慢断续。<br>
若珊_青年：青年女性，声音柔和清晰，语速舒缓，充满安慰意味。<br>
女友人_青年：青年女性，声音圆润，语调平缓，带有感慨。<br>
<br>
医生_中年：<br>
医生站在病床前，目光扫过众人，语气平稳而专业，带着不容置疑的叮嘱。<br>
“他刚醒过来，你们不要跟他说太多的话。”<br>
<br>
佳莉_青年：<br>
佳莉躺在病床上，费力地睁开眼，用虚弱沙哑的声音缓慢地开口，气若游丝。<br>
“若珊，谢谢你救了我。”<br>
<br>
若珊_青年：<br>
若珊俯身靠近佳莉，目光温柔，语气轻柔而坚定，试图给她力量。<br>
“幸亏你打电话给我，是你自己救了自己。”<br>
<br>
女友人_青年：<br>
女友人站在一旁，看着佳莉，声音中带着一丝叹息，语气平缓而感慨。<br>
“佳莉是我们这帮朋友当中最坚强的一个。”</p>
        </details>
      </td>
    </tr>
    <tr>
      <td align="center" valign="top">
        <strong><a href="https://lycheeailab.github.io/LycheeAudio/audio/family-argument.mp3">The last word</a></strong><br>
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/family-argument.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/family-argument.small.svg">
          <img src="figures/audio/family-argument.svg" width="204" alt="Play The last word · 0:26">
        </picture></a><br>
        <sub>2 speakers</sub>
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
      <td align="center" valign="top">
        <strong><a href="https://lycheeailab.github.io/LycheeAudio/audio/backstage.mp3">Backstage</a></strong><br>
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/backstage.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/backstage.small.svg">
          <img src="figures/audio/backstage.svg" width="204" alt="Play Backstage · 0:18">
        </picture></a><br>
        <sub>2 speakers</sub>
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
  </tbody>
</table>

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

We thank Google DeepMind for [Gemma](https://github.com/google-deepmind/gemma), our text encoder, and the ASLP team for the [DRAMA-Eval](https://github.com/ASLP-lab/DRAMA-Eval) scripts used in the audio demos ([Hu et al., 2026](https://arxiv.org/abs/2610.31796)).
