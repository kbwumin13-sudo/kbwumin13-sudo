<picture>
  <source media="(prefers-color-scheme: dark)" srcset="cover-dark.svg">
  <img alt="kbwumin13-sudo · macOS 软件、AI 工作流与量化研究，右图为三组历史模拟净值" src="cover-light.svg" width="100%">
</picture>

做原生 macOS 效率软件、AI Agent 写作与协作工作流，也长期推进中国市场量化研究，并做过独立游戏与游戏数据分析项目。没有单一主线——这里汇总了所有公开仓库，也同步记录正在本地迭代、尚未上传 GitHub 的量化研究方向。

## 置顶项目 · macOS 软件与写作 Skill

| 项目 | 解决什么问题 | 技术栈 | 入口 |
| --- | --- | --- | --- |
| [**觅迹 Miji**](https://github.com/kbwumin13-sudo/miji) | 只记得文件里的几句话，或硬盘已经拔掉。在一个搜索框里本地检索文件名、拼音首字母、PDF / Office 全文、图片文字（OCR）与离线外置盘。 | `Swift` · `SwiftUI` · `FTS5` | [下载](https://github.com/kbwumin13-sudo/miji/releases/latest) · [源码](https://github.com/kbwumin13-sudo/miji) |
| [**Wumi**](https://github.com/kbwumin13-sudo/Wumi) | 整理文件与素材时反复切窗口。原生 macOS 文件管理器，把多栏浏览、标签页、快速预览、本地搜索与 iCloud 整合在同一个窗口里。 | `Swift` · `AppKit` · `SwiftUI` | [下载](https://github.com/kbwumin13-sudo/Wumi/releases/latest) · [源码](https://github.com/kbwumin13-sudo/Wumi) |
| [**Kownload**](https://github.com/kbwumin13-sudo/kownload) | 下载链接散落在不同浏览器和窗口。键盘优先的 macOS 菜单栏下载器，`⌃⌥D` 一键唤起，统一管理直链、磁力/BT、ed2k、网页媒体与网盘任务。 | `Go` · `Flutter` · `AppKit` | [下载](https://github.com/kbwumin13-sudo/kownload/releases/latest) · [源码](https://github.com/kbwumin13-sudo/kownload) |
| [**Academic Paper Writing Skill**](https://github.com/kbwumin13-sudo/academic-paper-writing-skill) | 面向中文社科经管法、数学建模与理工量化、英文顶会/SCI 三赛道的学术论文写作规则 v2.1；提供模块化 Agent Skill、单文件通用版、零依赖确定性检查脚本（LaTeX / Word / Markdown）与四层验收闭环。 | `Python` · `Agent Skill` | [规则与脚本](https://github.com/kbwumin13-sudo/academic-paper-writing-skill) |

## 量化研究

### 已公开 · [China Quant Lab](https://github.com/kbwumin13-sudo/china-quant-lab)

聚焦中国市场 ETF 与可转债的历史回测、滚动方向预测对照及本地 A 股看板，所有历史实验均附离线复算脚本。在 816 条 ETF 方向预测中对比自监督模型（答对 452 次）与 220 日趋势规则（答对 464 次），拆分上涨与非上涨样本定位失分点；在 2,992 个交易日组合实验里测试入场时间、交易成本与延迟一天执行下的排名变化。图中净值曲线为历史模拟，尚未经过独立前向验证。

[研究笔记](https://github.com/kbwumin13-sudo/china-quant-lab/tree/main/research) · [Python 离线复算](https://github.com/kbwumin13-sudo/china-quant-lab/blob/main/research/evaluate.py) · [本地 A 股看板](https://github.com/kbwumin13-sudo/china-quant-lab/blob/main/docs/dashboard.md)

### 进行中 · 本地投研终端与多路线量化研究（暂未上传 GitHub）

目前正在本地持续迭代一套个人投研终端与多路线研究框架，因涉及私有调度流程、模拟账本与中间研究制品，暂未公开仓库：

- **个人投研终端（macOS 本地桌面端）**：围绕 A 股、场内 ETF/LOF 与场外基金，整合统一搜索、盘中/收盘行情与基金走势对照、策略与因子研究面板、舆情关联及模拟账本。
- **反证式多路线策略与预测研究**：并行推进方向与共同下跌风险预测、事件驱动、宽基/可转债组合与小本金约束实验；重点建设**预登记对照、跨池与多起点敏感性检验、整手/流动性与扣费净收益压力测试、独立复算与否决门禁**，严格区分历史模拟与独立前向验证，未通过跨期与同风险门槛的候选方案直接否决。

阶段性脱敏方法与可复算数据集会陆续整理发布至 [China Quant Lab](https://github.com/kbwumin13-sudo/china-quant-lab)。

## AI Agent 与开发者工具

- [**web-gpt**](https://github.com/kbwumin13-sudo/web-gpt)　`TypeScript` · 在 Codex 中接入 ChatGPT Web 模型，提供原生模型选择器、任务绑定会话、MCP 工具与流式输出支持。
- [**codex-grok**](https://github.com/kbwumin13-sudo/codex-grok) & [**grok-codex**](https://github.com/kbwumin13-sudo/grok-codex)　`JavaScript` · Codex 与 Grok 的双向协作插件，分别支持在 Codex 中调用 Grok 执行迭代工作流，以及在 Grok Build 中反向调用 Codex。

## 游戏开发与数据分析

- [**一币到底 (yi-bi-dao-di-godot)**](https://github.com/kbwumin13-sudo/yi-bi-dao-di-godot)　`GDScript` · 用 Godot 制作的像素风投币消除游戏，盘面规则模拟与画面播放分离，便于复盘连锁计分与关卡平衡测试。
- [**game-task-funnel**](https://github.com/kbwumin13-sudo/game-task-funnel)　`Python` · 任务推进与剧情跳过分析，基于合成事件对比首次曝光、短期推进与逐关流失。
- [**game-metrics-pipeline**](https://github.com/kbwumin13-sudo/game-metrics-pipeline)　`Python` · 游戏运营指标流水线，基于合成数据演示 DAU 去重、自然日留存计算与连续七日异常检测，区分“未到观察日”与“到期无人回访”。
- [**merge-game-newbie-simulator**](https://github.com/kbwumin13-sudo/merge-game-newbie-simulator)　`Python` · 配置驱动的合成类游戏新手引导无头模拟器，用于批量模拟前期节奏与路径流转。
- [**game-data-station**](https://github.com/kbwumin13-sudo/game-data-station)　`Python` · 本地优先的数据中转服务与 Web 看板（基于合成数据演示）。
