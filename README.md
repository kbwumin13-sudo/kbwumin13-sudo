<picture>
  <source media="(prefers-color-scheme: dark)" srcset="cover-dark.svg">
  <img alt="kbwumin13-sudo · 量化研究与 macOS 软件开发，右图为三组历史模拟净值" src="cover-light.svg" width="100%">
</picture>

我做中国市场的量化研究，也开发 macOS 工具。这里收录了可以离线复算的实验、可以下载安装的软件，以及两个用合成数据演示的游戏分析项目。

## [China Quant Lab](https://github.com/kbwumin13-sudo/china-quant-lab)　量化研究

**模型多学了一步，能比一条趋势规则多判对几次？** 在 816 条 ETF 方向预测里，自监督模型答对 452 次，220 日趋势规则答对 464 次。把错误按上涨和非上涨拆开，才看清模型在哪一类样本上失分。

组合实验则比较了 2,992 个交易日里的 ETF 和可转债策略。换入场时间、提高交易成本、推迟一天执行，观察排名何时反转。图中曲线为历史模拟，尚未经过独立前向验证。

[研究笔记](https://github.com/kbwumin13-sudo/china-quant-lab/tree/main/research) · [用 Python 复算](https://github.com/kbwumin13-sudo/china-quant-lab/blob/main/research/evaluate.py) · [本地 A 股看板](https://github.com/kbwumin13-sudo/china-quant-lab/blob/main/docs/dashboard.md)

## macOS 工具

| 项目 | 我想解决的问题 | 安装 |
| --- | --- | --- |
| [觅迹 Miji](https://github.com/kbwumin13-sudo/miji) | 只记得文件里的几句话，或存放文件的硬盘已经拔掉。用本地索引搜索文档正文、图片文字和离线盘。 | [下载](https://github.com/kbwumin13-sudo/miji/releases/latest) |
| [Wumi](https://github.com/kbwumin13-sudo/Wumi) | 整理素材时要反复切换目录。把多栏浏览、标签页、快速预览和搜索放在同一个文件管理器里。 | [下载](https://github.com/kbwumin13-sudo/Wumi/releases/latest) |
| [Kownload](https://github.com/kbwumin13-sudo/kownload) | 下载链接散在不同窗口里。按 ⌃⌥D 唤出菜单栏下载器，统一管理链接、磁力任务和网页媒体。 | [下载](https://github.com/kbwumin13-sudo/kownload/releases/latest) |

## 游戏与数据分析

- [一币到底](https://github.com/kbwumin13-sudo/yi-bi-dao-di-godot)　用 Godot 做的像素投币消除游戏。关卡模拟和画面播放分开运行，便于复盘连锁计分和难度变化。
- [任务漏斗](https://github.com/kbwumin13-sudo/game-task-funnel)　玩家跳过最多的剧情，是流失最集中的地方吗？用合成事件比较首次曝光、短期推进与逐关流失。
- [运营指标](https://github.com/kbwumin13-sudo/game-metrics-pipeline)　用合成数据演示日活去重、留存计算和异常检测，区分“还没到观察日”和“到期无人回访”。
