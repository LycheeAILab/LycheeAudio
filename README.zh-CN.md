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

- **2026.12.18**　首批 5 段[中文音频示例](#音频示例)、原始提示词及[模型架构说明](ARCHITECTURE.zh-CN.md)已发布。暂不提供权重和推理代码。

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

点击标题或播放图标打开 MP3。右侧摘录了原始提示词中的表演指令和台词，可逐条展开全文。

<table>
  <thead>
    <tr>
      <th width="30%" align="center">试听</th>
      <th align="left">原始提示词</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center" valign="top">
        <strong><a href="https://lycheeailab.github.io/LycheeAudio/audio/chives.mp3">牙上有韭菜</a></strong><br>
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/chives.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/chives.small.svg">
          <img src="figures/audio/chives.svg" width="204" alt="播放牙上有韭菜 · 0:16">
        </picture></a><br>
        <sub>3 人对白</sub>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>辗迟_青年：</strong>他忽然眨眨眼，嘴角微微上扬，一本正经地压低声音，用平直的语调抛出一个俏皮的玩笑。<br>“你牙上有韭菜。”</div>
        <details>
          <summary>展开完整提示词 · 0131</summary>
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
        <strong><a href="https://lycheeailab.github.io/LycheeAudio/audio/umbrella.mp3">我来送伞</a></strong><br>
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/umbrella.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/umbrella.small.svg">
          <img src="figures/audio/umbrella.svg" width="204" alt="播放我来送伞 · 0:14">
        </picture></a><br>
        <sub>2 人对白</sub>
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
      <td align="center" valign="top">
        <strong><a href="https://lycheeailab.github.io/LycheeAudio/audio/hospital.mp3">病房里的道谢</a></strong><br>
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/hospital.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/hospital.small.svg">
          <img src="figures/audio/hospital.svg" width="204" alt="播放病房里的道谢 · 0:17">
        </picture></a><br>
        <sub>4 人对白</sub>
      </td>
      <td valign="top">
        <div lang="zh-CN"><strong>佳莉_青年：</strong>佳莉躺在病床上，费力地睁开眼，用虚弱沙哑的声音缓慢地开口，气若游丝。<br>“若珊，谢谢你救了我。”</div>
        <details>
          <summary>展开完整提示词 · 0203</summary>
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
        <strong><a href="https://lycheeailab.github.io/LycheeAudio/audio/family-argument.mp3">谁说了算</a></strong><br>
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/family-argument.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/family-argument.small.svg">
          <img src="figures/audio/family-argument.svg" width="204" alt="播放谁说了算 · 0:26">
        </picture></a><br>
        <sub>2 人对白</sub>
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
      <td align="center" valign="top">
        <strong><a href="https://lycheeailab.github.io/LycheeAudio/audio/backstage.mp3">戏班噩梦</a></strong><br>
        <a href="https://lycheeailab.github.io/LycheeAudio/audio/backstage.mp3"><picture>
          <source media="(max-width: 600px)" srcset="figures/audio/backstage.small.svg">
          <img src="figures/audio/backstage.svg" width="204" alt="播放戏班噩梦 · 0:18">
        </picture></a><br>
        <sub>2 人对白</sub>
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
  </tbody>
</table>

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

感谢 Google DeepMind 提供 [Gemma](https://github.com/google-deepmind/gemma) 文本编码器，感谢西北工业大学 ASLP 团队提供音频示例所用的 [DRAMA-Eval](https://github.com/ASLP-lab/DRAMA-Eval) 脚本（[Hu 等，2026](https://arxiv.org/abs/2610.31796)）。
