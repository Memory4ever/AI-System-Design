# Daily Research — 2025-04-14

**规范：** V3
**窗口：** 2025-04-13 ～ 2025-04-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:51:30+08:00

## 1. 结论

本窗独立日验通过：**1 个家族、1 项标准审阅、1 项仅报告、0 处 Books 写入**。Skywork-OR1 首发实现用已采响应 token 的负对数概率作反馈，而 actor 对当前词表分布的熵求导。固定配置不默认开启适配；首发阶段曲线与模型表不能识别反馈的单独收益。

当窗 CS 原榜仍是 04-11，04-14 才有后榜。OpenAI 的三条产品用法与 Z.ai 的初始化仓分别核过，不算新技术贡献。Anthropic 的 Research、News 和 Engineering 按实际夹窗材料完成检查；日验不外推到未取得的目录。

## 2. 来源覆盖

[来源原件和停止位置](../_sources/daily-20250414/SOURCES.md)；[原榜、首批及代表排除](../_sources/daily-20250414/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 实际 04-13 Research Index，近窗 BrowseComp；官方 RSS 1,434 条及本窗三篇教程原文。 | 已检查 | 三篇非机制；GPT-4.1 北京 04-14 18:00。 |
| SRC-ANTHROPIC | Research 04-12／04-19 实档最新日期字段相同；News 实档夹 04-09／04-15；Engineering 实档给 03-20／04-18 两界。 | 已检查 | 限三路实际可见目录，精确窗 CDX 空不等全历史无遗漏。 |
| SRC-GOOGLE-AI | DeepMind Publications p3 04-08／04-22；四月 Research Blog 04-08／04-17；DolphinGemma 04-14 窗外。 | 受阻 | 最近 Pubs 旧回放 04-20，排序按年，缺本窗日期目录。 |
| SRC-META-AI | Publications p9 04-04／04-14，Blog p5 04-05／04-17；日级 Research 精确窗 CDX 空。 | 受阻 | 邻后 04-15 回放本轮超时，不把两页当全部 FAIR。 |
| SRC-QWEN | p3 与 p2 相邻页，QVQ-Max 03-28／Qwen3 04-29。 | 已检查 | 限可见官方博客边界。 |
| SRC-DEEPSEEK | 官网动态 03-25 V3-0324／05-28 R1；API 日志 03-24／05-28。 | 已检查 | 不重开其他日资产，不泛推未列渠道。 |
| SRC-MOONSHOT | Kimi Blog 04-07／05-06 和日志 04-07，具名 Kimi-VL 官仓首发在窗前。 | 已检查 | 限博客、日志及具名线索，不遍历组织。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 用户解除后才定点重开。 |
| SRC-ZAI | 当窗 Rumination 初始化树只两文件；04-14 官仓发行与技术版在窗外；现 Research 有日级档缺口。 | 受阻 | 缺可定日旧 Research；不把建仓当公开。 |
| SRC-BYTEDANCE-SEED | 论文 token40 04-10／04-14；技术博客 token0 03-12／04-14；官稿及旧论文分开。 | 已检查 | 两个实际升序切片止于越窗，不泛指全部发布平台。 |
| SRC-BAIDU-ERNIE | 旧技术博客与准确窗 CDX；定点 04-02 X1 企业 API／04-25 Turbo。 | 受阻 | 缺本窗可定日旧列表。 |
| SRC-XIAOMI-MIMO | 小米首个开放推理系列与 04-30 北京资产创建界。 | 不适用 | 只指注册 MiMo 线。 |
| SRC-MINIMAX | 英文官网 04-13 实档含旧 Speech-02 等；查现行中英博客及 Agent，实核 04-02 Speech-02。 | 受阻 | 日级中文/Agent 旧页缺，英文实档只签精选范围。 |
| SRC-ARXIV | 04-11 前榜、04-13 窗内榜、04-14 后榜；前两份 SHA 一致，精确窗 CDX 98 条同 digest。 | 已检查 | 只及正常 CS 公告；不拿邻榜计本窗论文。 |
| 表外：[Skywork](https://github.com/SkyworkAI/Skywork-OR1) | 日级首发官仓、Math-7B 固定卡、首发代码和配套曲线。 | 已检查 | 先核固定代码，不拿五月报告或未披露的首发实跑设置填空。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Skywork Open Reasoner 1 首发](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/README.md) | 2025-04-13 | 用已采 token 的负对数概率反馈调节当前词表熵正则；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代码证分责，未证首发反馈开闭的单因果或净省 |

## 4. 证据与知识整合

### [Skywork Open Reasoner 1 首发](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/README.md)

[同窗固定仓、卡、EntController/Trainer/DP actor 与曲线](../_sources/daily-20250414/EVIDENCE.md#skywork-or1-首发受限证据)：反馈由响应 mask 下 `-mean(old_log_probs)` 提供，按目标增减系数且限幅，达标关闭正则；实际 loss 减去加权的当前词表熵。两份统计不是同一指标，默认配置还关闭适配。阶段曲线是 8K→16K→32K 的同一训练轨迹、AIME24 avg@8；卡表 AIME 是 avg@32，不与曲线或 pass@k 拼接。训练形态、题目筛选和反馈未隔离，计入完整采样与长窗费用后也无首发净省实证。[Ch33](../../../../books/part-04-training-system/33-grpo.md#L517)已分开观察量、优化项和反馈时钟；这版的具体实现作为局部反例保留，不重写长期规则。

## 5. 缺口与下一步

- **本窗终态保留项：** Google Research Pubs、FAIR、Z.ai、ERNIE、MiniMax 中文/Agent 的带日旧目录只恢复局部；混元由用户暂停。只有本窗可定日官方原稿、对应历史目录到达或用户解除暂停时才定点重开。Skywork 的反馈收益归因另须首发完整配置与同预算开闭对照；五月稿不补本窗。见[各源的停止位置](../_sources/daily-20250414/SOURCES.md#停点与重开)。不用于正面证据、Books、无遗漏或性能与安全保证。
- **普通待办：** 无。

## 6. 复核

复核者：主线程 Codex（非本日作者）。

结论：通过

[整日独立回执](../_sources/daily-20250414/INDEPENDENT.md)实核 Skywork 的首发时钟、固定代码、反侧及 Books 判断，复核当窗 CS 原榜、分层排除与 14 个日源和 1 个表外来源。完成态 V3 只验可判定的一致性。
