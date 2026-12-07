# Daily Research — 2025-05-12

**规范：** V3
**窗口：** 2025-05-11 ～ 2025-05-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T22:11:34+08:00

## 1. 结论

本窗无 arXiv 例行公告批次，但作者发布与实现合并仍有可核增量。DAPO 把更新的 checkpoint 和可检查的评估工件补到原有训练方法之后；llama.cpp 将 MoE 权重放置与 host 算子是否自动迁往 GPU 分成可分别控制的选择；OpenAI Cookbook 把普通用户轮次和应用函数返回后续接同一模型推理轮次区分开。三项分别涉及评估身份、执行归属和续接状态，均不是新模型论文。

本次 3 个唯一候选家族：2 项标准审阅、1 项深入审阅，未做运行时复现。Books 已有覆盖 2 项，另 1 项为工程工件事实仅报告，书稿无改动。腾讯混元依访问停止隔离，智谱历史目录的缺口另列；不以本次检查推断不存在其他发布。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research / Research News 首屏后，以官方域名和目标日定位 Cookbook；核 o3/o4-mini、05-16 Codex、05-21 Responses 公告及 05-14 同文讨论。 | 已检查 | Cookbook 的历史逐字版本未恢复，采信边界见 §4。 |
| SRC-ANTHROPIC | Research/News 渲染及内嵌日期，定点到 05-01 Integrations/Research 和 05-22 Claude 4；目标日限定模型、Agent、可靠性。 | 已检查 | 无具名本窗材料；当前目录非目标月完整历史存档。 |
| SRC-GOOGLE-AI | DeepMind Research/News 定点到 05-14 AlphaEvolve；Google Research Publications 窗口主题补检，Research Blog 五月单页九项读至 05-01；核 ADK 具名提交与 issue。 | 已检查 | 无具名本窗贡献；论文索引无本窗逐日档。 |
| SRC-META-AI | FAIR Research / AI at Meta Blog 的模型、开放架构及多模态切片；核对到 04-17 FAIR 原公告和 Llama 4 公告。 | 已检查 | 当前目录不作 2025-05 完整历史召回证据。 |
| SRC-QWEN | Blog page 2 的时间切口到 04-29 Qwen3，核 Qwen3 默认分支 24 小时时窗接口、无下一页。 | 已检查 | 无。 |
| SRC-DEEPSEEK | Research & News 索引中 05-14 / 05-28 临近发布，V3/R1 默认分支 24 小时时窗接口均无命中。 | 已检查 | 无。 |
| SRC-MOONSHOT | Kimi Blog 至 04-07，changelog 05-06 与 05-20 之间无当日条目；Kimi-VL 默认分支查询和有界 GitHub 创建日期查找。 | 已检查 | GitHub 范围仅已查仓库与建库切片。 |
| SRC-TENCENT-HUNYUAN | 按现有访问停止要求，本窗无主动请求、查询、转引或替代采集。 | 受阻 | 访问停止，非零命中；不用于任何覆盖断言。 |
| SRC-ZAI | Research 官方目录按加载更多读到 [page 2](https://www.zhipuai.cn/zh/research?page=2)，18 条至 2025-12-07、无后页；GLM-4 官方旧系列及 release notes 做定点补查。 | 受阻 | 未取得 2025-05 官方 Research 目录；旁证不替代。 |
| SRC-BYTEDANCE-SEED | 技术 Blog、论文目录核 05-11/12/13 相邻边界，追作者 GitHub、DAPO 精确权重和评估工件，检查 DeerFlow 具名事件。 | 已检查 | DAPO 工件入选，Seed1.5-VL 建库日不作技术报告公开日。 |
| SRC-BAIDU-ERNIE | 中文 Blog、Research 与 ERNIE 默认分支；切片核到 06-30 ERNIE 4.5 官方开源、本窗默认分支无命中。 | 已检查 | Blog 当前首页不是历史全量存档。 |
| SRC-XIAOMI-MIMO | Paper/Blog 早期尾段到 05-12 报告，核 MiMo 04-26 建库、本窗无默认分支提交，MiMo-VL 仓库 05-29 建立。 | 已检查 | 无。 |
| SRC-MINIMAX | 国际/中文 Blog、Agent Tech Blog 与 MiniMax-AI；定点核 Speech 02 的早期技术文和 05-16 发布、MiniMax-01 本窗空提交、M1 06-16。 | 已检查 | 仅针对指定机制及具名历史条目。 |
| SRC-ARXIV | [当年公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 和现行规则；相邻例行公告是 BJT 05-09、05-12。 | 已检查 | 无本窗例行公告；不把提交日或月列表当公布证据，也不排除作者另行发布。 |
| SRC-LLAMA-CPP | 已触发。默认分支本窗 API 首屏 11 个提交，无后页；核主要 PR merge 时间、精确 patch、作者正反证。 | 已检查 | 不把 upstream 合并冒充特定二进制发布；未复现。 |
| 补检：[Hugging Face](https://huggingface.co/api/daily_papers?date=2025-05-11) | 05-11 索引响应为 200 空数组；仅作补线索。 | 已检查 | 索引不是作者发布全集。 |

[原始入口、停止范围、触发与代表性排除](../_sources/daily-20250512/RESEARCH_20261122.md)；未从旧 Weekly 推导候选或分数。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DAPO：checkpoint 更新和 AIME 评估工件](https://huggingface.co/BytedTsinghua-SIA/DAPO-Qwen-32B/commit/87078ad8c677f659d0cd7043432df42ce5211181) | 2025-05-11 | 从作者结果记录推进到能核对权重、题集、生成设置与逐项判分的具体工件；1 + 2 + 2 = 5 | 标准完成 | 仅报告：新增可复查版本与评测入口，不新增训练或评估机制。 |
| [llama.cpp：host 算子放置与混合 CUDA 执行的官方合并](https://github.com/ggml-org/llama.cpp/pull/13386) | 2025-05-11 | 将 host tensor 的算子迁移从自动决策变成可显式关闭的选项，同窗另修混合放置与具体后端正确性边界；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复)。 |
| [OpenAI Cookbook：Better performance from reasoning models using the Responses API](https://developers.openai.com/cookbook/examples/responses_api/reasoning_items) | 2025-05-11 | 从保留可见对话升级到可带回同一推理轮次相关状态，区分用户新提问与工具结果返回；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md#可编辑-trace-仍是派生控制输入)。 |

## 4. 证据与知识整合

### [DAPO：checkpoint 更新和 AIME 评估工件](https://huggingface.co/BytedTsinghua-SIA/DAPO-Qwen-32B/commit/87078ad8c677f659d0cd7043432df42ce5211181)

本日不是 DAPO 论文或权重的首次公开。候选事件由 HF 精确权重修订的平台时间落在 BJT 05-11 确定；[标注同日作者时间的 GitHub patch](https://github.com/BytedTsinghua-SIA/DAPO/commit/1bd6d4c20230d1b7958085b259eaffbaf3fa328a) 新增 AIME parquet 和评估代码，但不能单凭该时间确定代码第一次公开时刻。精确脚本按输入行生成回答，用规则核对 ground truth，计算各行正确标记的均值；它打印的 `mean@32` 不等于脚本验证了每题 32 次，也不是 pass@32。作者的训练记录与旧分支得分不足以归因一个组件；没有运行 GPU，没有审计全量题目、实际训练预算或重复性。[证据 A](../_sources/daily-20250512/RESEARCH_20261122.md#证据-adapo-工件发布)

[Ch33 的 DAPO 小节](../../../../books/part-04-training-system/33-grpo.md#dapo-把朴素-grpo-的运行失败拆成四处修补) 已区分动态采样、loss 归约与更新限制，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型比较先固定候选池适配程序再看逐题得失) 已说明模型及评估适配版本都属于比较条件。此次工件令一个具体的作者口径可核、可尝试重跑，但不新增书稿命题，保留为版本资料。

### [llama.cpp：host 算子放置与混合 CUDA 执行的官方合并](https://github.com/ggml-org/llama.cpp/pull/13386)

默认允许部分 host-resident tensor 的 operation 在设备执行，是用较快 GPU 算力抵消搬运。合并选项允许保留原 tensor placement，却显式拒绝这一自动算子迁移路径；是否更快，须比较 CPU 计算和 activation 往返，与 GPU 计算和权重搬运两条实际关键路径。PR 中有固定负载的 prompt-processing 对照，也有后来不同机器上的反例，不能当端到端结果。本窗还实核混合张量 view 的 CUDA 路径 fallback、两处 F16 FlashAttention 块内同步，以及动态视觉预处理上限与 warmup 尺寸拆分，均限于这次上游提交，不推普遍正确性、性能或安全。[证据 B](../_sources/daily-20250512/RESEARCH_20261122.md#证据-bllamacpp-upstream-变更)

[Ch54 的扩展层级](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复) 已明确“常驻决定”和临时向 GPU promotion 是两份状态；CPU 可以直接执行未驻留 expert，但须比较 CPU 时间、权重移动、activation 与链路争用。现有论点覆盖这项配置决策；具体 fallback 与同步修补只在报告保留。

### [OpenAI Cookbook：Better performance from reasoning models using the Responses API](https://developers.openai.com/cookbook/examples/responses_api/reasoning_items)

以官方页头的 05-11 文档日期归档，04 月模型发布与 05-21 API 功能发布不移到当天。只采其 function round-trip 示例中的机制：应用在同一推理轮次返回工具结果时，应保留与原响应关联的状态，不把它降成重新输入一份可见文本；已保存的响应引用和显式回传关联 output items 是两种途径。05-14 的同文讨论已定位到这两种途径的比较；未取得 05-11 的逐字 notebook，现页关于 encrypted items、hosted 工具、reasoning summary 和性能数字不据此回填。该说明不证明可读原始推理、模型通用可移植、KV 沿用或成本下降。[证据 C](../_sources/daily-20250512/RESEARCH_20261122.md#证据-cresponses-cookbook-的早期说明)

[Ch75](../../../../books/part-07-agent/75-context.md#可编辑-trace-仍是派生控制输入) 已分别讲清保留前轮推理块与本轮重新推理；本章也分开执行状态与语义摘要。此处是厂商接口实例，不新增 Books 机制。

## 5. 缺口与下一步

以下未取得的材料作为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；定点重开条件如下。

- 腾讯混元（本窗外部保留）：访问停止不变。只有明确许可后，才检查目标窗官方 Research 原目录；其他来源不代替，不给零命中结论。
- [Z.ai Research](https://www.zhipuai.cn/zh/research?page=2)（本窗外部保留）：当前列表最早到 2025-12-07；无法判定目标日该历史目录的覆盖。可接受有日期的官方目标日历史目录，或能覆盖对应主题的同期官方原件与日期，取得后只按本窗检查。
- [OpenAI Cookbook 文件历史](https://github.com/openai/openai-cookbook/commits/main/examples/responses_api/reasoning_items.ipynb)（精确版本边界）：本窗只采用同一 tool round-trip 的文档命题，未恢复初版正文；后加功能、数据和上线声明不采。若取得原始日期及版本，按[证据 C](../_sources/daily-20250512/RESEARCH_20261122.md#证据-cresponses-cookbook-的早期说明)定点复核。

窗外线索：Seed1.5-VL 与 MiMo 原始报告均有 05-12 官方日期，针对真实归属日处理，不扩大本窗。

## 6. 复核

复核者：`/root`（独立于报告作者）

结论：通过

独立 PRE 与日级复核覆盖 3 个候选家族及其 Books 决定，核对 arXiv 例行公告时区、二月论文的五月转引抽样、DAPO 平台版本与代码中 `acc` 均值的区别、llama.cpp 三个主要合并及硬件适用域、OpenAI 官方 05-11 文档日期与 05-21 功能发布的区分。抽样不代表逐条重审其余排除项或完整恢复所有机构历史存档。日级复核要求厘清 HF 公开修订与 Git 作者时间的角色，正文已修正。V3 机器校验、Markdown 本地引用与空白检查仅作结构验证。
