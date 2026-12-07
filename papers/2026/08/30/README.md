# Daily Research — 2026-08-30

**规范：** V3
**窗口：** 2026-08-29T09:00:00+08:00 ～ 2026-08-30T09:00:00+08:00
**窗口说明：** 按 2026-11-21 恢复授权，只补遗漏；保留原滚动窗口、零候选事实及有效证据。
**补充窗口：** 2026-08-29 ～ 2026-08-29
**冻结候选日期：** [补查前原报告](../_sources/daily-20260830/baseline-before-supplement-20260830.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T21:16:20+08:00

## 1. 结论

原滚动窗的零候选结论、Google Publications 目录增量的早期归属及原复核均保存在[原档案](../_sources/daily-20260830/baseline-before-supplement-20260830.md)。以下是 08-29 自然日的增量结果，不改旧证据。

补窗新增 **1 个材料家族，1 项深入审阅，Books 无改动**。Qwen Code 稳定版把工具初始可见性和自动批准分开；同日 nightly 进一步把必须由人回答的对话和自动批准分开。它们是具体版本的约束，不代表整套 Agent 授权已验证。周六的 12 个 arXiv 官方日期页均无公告批次；几个厂商历史档案的外部限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,421 项换算北京时间无 08-29 项；[Research Index](https://openai.com/research/index/)公开首屏止于 11 月；[API changelog](https://developers.openai.com/api/docs/changelog)的当日认证 GA 不增研究机制 | 已检查 | 仅公开 RSS、索引可见页和具名发布，不作历史全集断言 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)近界 08-26／08-31；[Alignment Science](https://alignment.anthropic.com/)单独核八月卡，08-28 两项保留原归属 | 已检查 | 月粒度的 companion 日期线索见 §5 |
| SRC-GOOGLE-AI | [DeepMind 新闻第 2 页](https://deepmind.google/blog/page/2/)核 Omni 1.1 和双盲评测实际时间，两个 RSS 各 100 项无 08-29 项；[Publications](https://research.google/pubs/)仅作主题补检 | 受阻 | 未取得 Research 论文目录的 08-29 日期截面 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)和 [Results](https://ai.meta.com/results/)近界 08-05／09-02；八月官方新闻室首页亦核日期水位 | 受阻 | 可见新闻不等 FAIR 的 08-29 已公开研究日目录 |
| SRC-QWEN | [官方模型目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) 41 条，08-26／09-03 夹点；[Qwen Code 发行](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.3)同日 stable/nightly 去重后入一项 | 已检查 | 未复现或评估完整 Agent 运行时 |
| SRC-DEEPSEEK | [Research/News](https://www.deepseek.com/en/news/)与[官方日志](https://api-docs.deepseek.com/updates/)查 08-21 V4-Flash-Vision-Exp 至 09-10 V4.1-Flash；无本日具名新制品 | 已检查 | 仅公开目录可见的发布 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[Kimi K3 Releases](https://github.com/MoonshotAI/Kimi-K3/releases)、[Kimi Code 官方日志](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)核近界，0.39.1 的 npm 仍属 08-28 | 已检查 | 无本日具名发布 |
| SRC-TENCENT-HUNYUAN | 源平台的既有停止限制不变，未复访或换路；Hy4 原日期证据保留 | 受阻 | 本日 Research「全部」历史列表不可核 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)和[发布说明](https://docs.z.ai/release-notes/new-released)近界 08-26；GLM-5.3 [当日改动](https://huggingface.co/zai-org/GLM-5.3/commit/e0b07fd2751b42d5efa199cc02c2b271deadc516)只补旧模型卡榜单记录 | 已检查 | 未把制品创建、改榜单当作新权重发布 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)及[论文目录](https://seed.bytedance.com/en/public_papers)；第 1／14 页已见 08-26／两条 08-31，过窗即停 | 已检查 | 仅官方可见目录中本项目的主题 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)至[精选研究卡](https://ernie.baidu.com/research/)，05-09／11-05 夹点；[仓库 Release](https://github.com/PaddlePaddle/ERNIE/releases)仅旧版 | 受阻 | 缺可按日核的 08-29 技术目录 |
| SRC-XIAOMI-MIMO | [Paper / Blog](https://mimo.xiaomi.com/)公开 Paper 止于 06-29，Blog 概览及官方团队仓库无本日日期截面 | 受阻 | 缺有日级日期的历史 Blog 或具名当日原件 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)／[英文 Research](https://www.minimax.io/blog)可见 08-13／10-19 近界；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)列至 09-19 | 受阻 | 无可枚举的 08-29 Agent 技术历史截面 |
| SRC-ARXIV | [12 类 08-29 官方 Catchup](../_sources/daily-20260830/DISCOVERY_20261121.md)均到当日日页且无公告分段；相邻工作日作阳性对照 | 已检查 | 无本日官方批次，不外推其他来源无发布 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code v0.22.3（含同日 nightly）](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.3) | 2026-08-29 | 把工具菜单和自动批准分开；对可交互宿主，把真实回答与自动批准分开；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#discovery-frontier-可以修订但不能授予执行权)、`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md#human-participant-需要可寻址的-capabilityconsent-与-task-state) |

稳定版继承的既有团队回收保护不重计；Kimi 0.39.1 属前日。仅增一条 GLM 历史评价字段、开放已有认证能力的 GA 和其他无机制变化的发布说明，均未达准入。

## 4. 证据与知识整合

### [Qwen Code v0.22.3（含同日 nightly）](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.3)

对照 v0.22.2 和前一夜版，普通工具的 `permissions.allow` 原来还会影响初始 schema 列表。v0.22.3 的 [#10098](https://github.com/QwenLM/qwen-code/pull/10098)把菜单控制归给 `tools.eager`，自动批准仍归调用层。未列出的非豁免工具通常仍注册，由发现入口按需加载；发现入口不可用时，它们不能在该会话内被重新加载。更小菜单以额外查找往返为代价，不等于缩减实际权限，也没有测到普遍的性能收益。

同日 [nightly 的 #10160](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.3-nightly.20260829.e5cb60ad48)仅在能呈现对话的宿主强制询问，自动批准不能替用户作答，显式拒绝仍有效；无交互模式不外推。稳定版的 [#10236](https://github.com/QwenLM/qwen-code/pull/10236)只在已核的回收分支比较检查时与删除前的配置，变化或不确定即停止；同一保护在 08-28 nightly 已出现，不是本日新增设计，也不是原子删除保证。

这两次新变更以精确发布配置、源码及作者回归为限，未现场复现，不证明端到端安全。Ch78 已区分发现、schema 展开、调用及随执行再次核权限；Ch84 的人工参与段已明确自动授权不能代填用户意思。无需把产品配置或局部回收实现写入 Books。精确标签、发布日期、对照与限制见[补查证据](../_sources/daily-20260830/SUPPLEMENT_20261121.md)。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。定点重开条件：Google Research 论文目录、Meta FAIR、百度 ERNIE、小米 MiMo、MiniMax 的当前页面不足以盘点 08-29 相关历史原始材料；已到 §2 所列有界停止位置，仅取得官方有日期的历史索引或具名本日原件时定点重开。腾讯混元动态 Research 保持既有平台停止，不复访、不绕行；只在平台明确恢复并允许使用原入口，或用户提供具名的日期原件时复核。

Anthropic [companion](https://alignment.anthropic.com/2026/reward-seeker/)只标 2026-08 月份；[作者转发](https://www.lesswrong.com/posts/J76LZCC55RdHeqEhz/training-a-misaligned-reward-seeker)的北京时间为 09-01，不能反推出正文首发日。作为[既有日期待定线索](../../09/01/README.md)隔离，不在本日采用。仅有可确定其首公开日的作者档案或官方记录时按真实日期定点处理。

## 6. 复核

原滚动窗的独立复核（`/root/aug01_08`，通过）随[原档案](../_sources/daily-20260830/baseline-before-supplement-20260830.md)原样保留，不替代补查验收。

复核者：独立复核（非作者）
结论：通过

补窗终审复查唯一入选发布家族的稳定标签、nightly、两项改变及前夜已发布的回收保护；实质为可见性、执行授权、人工回答三个不同约束，评分只计一家族；深审限于已改变的发布行为。核对 Ch78 的分阶段 schema 发现与调用权限，以及 Ch84 人工参与者的 consent 和状态，没有新增实际缺口。抽查 Kimi 日期、GLM 榜单修订、OpenAI 认证 GA 及 Anthropic 月粒度保留项；核对全部日报来源的停止点，把缺日级 Google Research 目录标为受阻，不将可见样本当零。原报告据基线原样保留；无待执行候选审阅或 Books 修改，V3 结构、链接及差额检查通过。
