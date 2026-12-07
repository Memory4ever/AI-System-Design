# Daily Research — 2025-04-21

**规范：** V3
**窗口：** 2025-04-20 ～ 2025-04-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T01:02:06+08:00

## 1. 结论

本窗未见正常 arXiv 新公告，但官方模型资产有 **1 个已知家族的重要修订**。Kimi-VL 的 Thinking 和 Instruct 在同日生成配置中都从仅声明 temperature 转为显式启用采样；在读取仓内配置的默认 Transformers 调用下，解码行为可以改变而无需改权重。两变体合为一项，不重新评分；深入审阅和独立日验通过，Books 仅报告、实际写入 0 处。未恢复的历史目录不支撑无遗漏。

## 2. 来源覆盖

[实际原件、条目时钟和各源停止位置](../_sources/daily-20250421/SOURCES.md)；[候选与具名排除](../_sources/daily-20250421/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 04-21 Research Index 实档；官方 RSS 1,435 项按时间转北京，04-16／04-22 夹界。 | 已检查 | 所见官方入口无本窗条目；04-23 图像 API 不计。 |
| SRC-ANTHROPIC | Research 与 News 两端均有实际回放；Engineering 04-25 榜最新卡为 04-18 Claude Code，已核官文。 | 已检查 | 限各自可见目录；04-21 Values 是窗后。 |
| SRC-GOOGLE-AI | DeepMind Publications p3 04-08／04-22；Research 四月 Blog 04-18 InstructPipe／04-21 quantum；邻后 Pubs 实档按年。 | 受阻 | Pubs 缺本窗日级论文目录，不以博客代替。 |
| SRC-META-AI | FAIR Publications 相邻 p9／p8 04-17／04-25，Blog p5 及 04-17 官方研究批次、04-23 边界。 | 受阻 | 历史 Research 根路径定位超时；已查可见刊页和博客，不替代根目录。 |
| SRC-QWEN | 官方 Blog 相邻 p3／p2：03-28 QVQ-Max／04-29 Qwen3。 | 已检查 | 未见本窗日条目，仅限公开博客切片。 |
| SRC-DEEPSEEK | 官网动态 03-25 V3-0324／05-28 R1；API 日志 03-24／05-28。 | 已检查 | 未见本窗技术稿；官网和 API 日期不拼成同一公开钟。 |
| SRC-MOONSHOT | 平台 Blog 04-07／05-06；Kimi-VL 两个官方资产及提交差分。 | 已检查 | 一项默认解码修订、一类 tokenizer 清理排除；不扫全组织。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 用户解除后才定点重开。 |
| SRC-ZAI | Research、发布说明与官方 GLM-4-32B 和 Rumination 固定历史；目标窗 Research CDX 空。 | 受阻 | 无日级旧 Research 目录；具名资产在本窗未见提交，不替代全目录。 |
| SRC-BYTEDANCE-SEED | 实读论文 token40 04-15／04-22 及博客 token0 04-17／04-22。 | 已检查 | 当窗无带日稿卡；不把稿卡与后续正文时钟混用。 |
| SRC-BAIDU-ERNIE | 官方旧技术路径现模板、目标窗 CDX 空，具名 04-25 Turbo 窗外。 | 受阻 | 无本窗带日旧目录；缺口不等零命中。 |
| SRC-XIAOMI-MIMO | 官方 MiMo 线首发工件元数据，北京 04-30 创建。 | 不适用 | 仅指注册的 MiMo 线。 |
| SRC-MINIMAX | 英中 Blog 与 Agent 现路径、精确窗档索引与具名 Speech-02 分别检查。 | 受阻 | 缺本窗带日历史目录；不得用当前页证明没有发布。 |
| SRC-ARXIV | 实换原榜：04-20 23:47:56 北京仍 Friday 18；邻后实取 Friday 18 和 Monday 21 两状态。 | 已检查 | 96 个本窗档同 digest；只判断正常公告，不逐项移交旧榜。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Kimi-VL-A3B-Thinking / Instruct 生成配置修订](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/commit/16681d8ac24e505088698e4e34ea494dd6e24400) | 2025-04-20 | 重要修订：[同一旧家族](../11/README.md#3-候选与判断)的两官方工件显式打开默认采样，改变消费此配置的调用，不重复评分 | 深入完成 | 仅报告：固定版本事实；Ch20 已要求共同固化采样开关、变换顺序与完整解码配置 |

## 4. 证据与知识整合

### [Kimi-VL-A3B-Thinking / Instruct 生成配置修订](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/commit/16681d8ac24e505088698e4e34ea494dd6e24400)

固定 [Thinking `16681d8`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/blob/16681d8ac24e505088698e4e34ea494dd6e24400/generation_config.json)、[Instruct `7a3c132`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/blob/7a3c132a7b0f1f1677f5a72f258bd3afded7d357/generation_config.json) 的文件只有配置改动，均保留 `do_sample=true`，temperature 分别为 0.6、0.2。当天首次配置只给 temperature；[具体提交、代码和反侧](../_sources/daily-20250421/EVIDENCE.md#kimi-vl-默认生成配置)表明 Transformers v4.50.3 的常规单束默认调用在没有额外配置时走 greedy，只有 temperature 不会开启采样，调用方显式参数仍优先。至此能确定默认策略差异，未运行模型、不推断质量、时延或各 serving runtime 行为，也不把最终文件的特殊 token 字段等同已验证的停止行为变化。[Ch20](../../../../books/part-02-model/20-sampling.md#参数组合的顺序很重要)已有完整解码配置与算子顺序原则，本次无 Books 写入。

## 5. 缺口与下一步

- **本窗终态保留项：** Google Research Pubs、FAIR Research 历史根、Z.ai Research、ERNIE 技术目录、MiniMax 中英/Agent 当日历史切片不足；混元按用户暂停。[各源实际停点](../_sources/daily-20250421/SOURCES.md)给出精确重开条件：只有对应 04-20 带日官方目录、具名官方原件或解除暂停才定点重开。仅隔离这些缺口，不用于正面证据、Books、无遗漏或性能/安全保证。

## 6. 复核

复核者：主会话（非本日作者）。

结论：通过

[日级独立回执](../_sources/daily-20250421/INDEPENDENT.md)实核北京窗口及正常 arXiv 公告断点、Kimi-VL 两变体固定 JSON 与 Transformers v4.50.3 调用语义、两条 tokenizer 差分、14 个到期来源及其限制、仅报告处置。未将静态代码当模型运行或跨框架验证；本窗终态保留项仍不支持正面证据或无遗漏。V3 只查结构及可判定一致性。
