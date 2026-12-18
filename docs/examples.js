// Each scene keeps the cast and the lines fixed across takes.
const examples = [
  {
    id: "last-train",
    title: ["The last train", "末班车"],
    cast: ["2 speakers", "双人对白"],
    setting: [
      "The last train pulls in as Ning and Chuan meet on the platform. Ning has a low, warm female voice. Chuan has a bright male voice and is slightly out of breath.",
      "末班车进站，两个人在站台上碰面。阿宁的女声低而温柔，小川的男声清亮，还有点喘。"
    ],
    lines: [
      [["Ning", "阿宁"], ["You’re late again.", "你又迟到了。"]],
      [["Chuan", "小川"], ["You waited?", "你还在等我？"]],
      [["Ning", "阿宁"], ["I always do.", "哪次没等你。"]]
    ],
    takes: [
      {
        title: ["An old joke", "老朋友的玩笑"],
        cues: [
          ["Ning teases him, stretching out the last word.", "阿宁故意拖长“又”字，笑着打趣他。"],
          ["Chuan jumps in, delighted.", "小川又惊又喜，马上接话。"],
          ["Ning gives a short laugh and answers lightly.", "阿宁扑哧一笑，轻快地回了一句。"]
        ]
      },
      {
        title: ["A goodbye", "最后一次告别"],
        cues: [
          ["Ning tries to sound casual, but her voice catches on the last word.", "阿宁装作若无其事，最后一个字却有些哽咽。"],
          ["Chuan asks in a whisper, barely believing it.", "小川有些难以置信，压低声音问，"],
          ["Ning lets out a breath, waits a beat and answers almost to herself.", "阿宁轻轻呼出一口气，停了一拍，像在自言自语。"]
        ]
      }
    ]
  },
  {
    id: "on-air",
    title: ["On air", "直播间"],
    cast: ["3 speakers", "三人对白"],
    setting: [
      "Two hosts are in a radio studio. Jo has a clear, high female voice. Max has a smooth baritone. The producer, Rae, has a low, slightly raspy female voice.",
      "电台直播间里，两位主持人正在准备节目。小乔的女声清亮偏高，阿麦的男中音圆润，导播小芮的女声低沉，略带沙哑。"
    ],
    lines: [
      [["Jo", "小乔"], ["Are we live?", "开播了吗？"]],
      [["Max", "阿麦"], ["In five seconds.", "还有五秒。"]],
      [["Rae", "小芮"], ["You’ve been live for a minute.", "你俩已经播了一分钟了。"]]
    ],
    takes: [
      {
        title: ["Deadpan", "冷幽默"],
        cues: [
          ["Jo asks casually, mid-yawn.", "小乔打着哈欠，漫不经心地问，"],
          ["Max replies slowly, sounding certain.", "阿麦慢悠悠地回答，语气很笃定。"],
          ["After a long beat, Rae delivers the news in a perfectly flat voice.", "停了好一会儿，小芮面无表情地说，语调毫无起伏。"]
        ]
      },
      {
        title: ["Panic", "手忙脚乱"],
        cues: [
          ["Jo blurts out the question, her pitch rising sharply.", "小乔脱口而出，尾音一下子拔高。"],
          ["Max rushes through his answer, suddenly unsure.", "阿麦急忙回答，说到一半突然没了底气。"],
          ["Rae cuts in, speaking fast and stressing the last two words.", "小芮急着插话，语速很快，重读“一分钟”。"]
        ]
      }
    ]
  }
];
