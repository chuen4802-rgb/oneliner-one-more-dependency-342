# oneliner-one-more-dependency-342

[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/chuen4802-rgb/oneliner-one-more-dependency-342/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/chuen4802-rgb/oneliner-one-more-dependency-342/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

## 比赛说明

make.fun Space 342「Just One More Dependency」：写出 AI agent 为「再加一个依赖」找的最搞笑一句话。program/v1 形式，`main.py` 将定稿写入 `/output/entry.txt`，要求单行、1–200 字符。评审依次看：切题（agent 给出再加一个依赖的理由）、真笑话有转折包袱、落在依赖文化真实质感（install bloat、传递依赖链、被弃包、小 helper 包）、角度新鲜意外、一遍读顺且包袱后不拖沓。

## 定稿

> I hallucinated the package name, someone had already registered it, and its 47 transitive dependencies had RSVP'd—not installing it felt rude.

## 为何好笑

借口的起点只有 AI agent 才有：它幻觉出了一个包名，结果真有人抢注了这个名字（slopsquatting 是真实的供应链现象）。然后 47 个传递依赖被拟人成已经 RSVP 回覆赴宴的客人——全句的社交礼仪逻辑一路铺垫到最后一词 rude：不装，就失礼了。install bloat 与传递依赖链的真实质感、幻觉包名的 agent 专属角度、和「礼貌绑架」的意外包袱，全部压在一行里，包袱后零拖沓。

备选与打分过程见 `NOTES.md`（24 条备选按评审五条逐项打分后选出定稿）。

## 运行方式

```bash
python3 main.py
```

程序会校验定稿为单行、非空、≤200 字符，写入 `/output/entry.txt`（不可写时回退到 `./entry.txt`），并将定稿打印到标准输出。
