# Daily Research — 2024-03-10

**规范：** V3
**窗口：** 2024-03-09 ～ 2024-03-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:32:26+08:00

## 1. 结论

本窗审完两个材料家族、两项深入审阅。llama.cpp 的首个 Mamba 主分支接入以每序列固定的卷积缓冲和 SSM 状态替代逐 token 的 K/V；代价是不能在原状态上任意删掉一段历史再继续。Answer.AI 的 FSDP+QLoRA 仓库则撤回了 70B CPU offload 的主机内存估算，本窗没有可替代的容量数字。前者的长期设计约束已由 Books 承载，后者作为纠错留在报告，不改书。

北京时间周六没有 arXiv 常规新榜，官方榜历史快照与 DOI 登记对照见 §2。该结论不外推到机构和代码来源；Seed 目录差额和用户暂停来源仍隔离，见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research / Milestone 与官网 03-08～03-10 模型和系统原件补检；Sora 技术正文 02-15 | 已检查 | 首页面向现行研究，不是全量历史档案 |
| SRC-ANTHROPIC | Research、Newsroom 的 03-08～03-10 模型定点段，Claude 3 原发 03-04 | 已检查 | 按具名原件定日，不用转述 |
| SRC-GOOGLE-AI | DeepMind Blog p9、Google Research 03 月归档及 2024 Publications 有界主题切片；官方近邻 03-07 Social Learning、03-11 Chain-of-Table、03-12 Talk like a graph、03-13 SIMA | 已检查 | 归档不代替论文首次公开证据 |
| SRC-META-AI | FAIR Research、Meta AI Blog p8 的 02～03 月段和官方域定点补检；SceneScript 03-20 | 已检查 | 只覆盖相邻可回指的官方切片 |
| SRC-QWEN | Blog p8/p9，02-04 Qwen1.5 到 03-28 Qwen1.5-MoE | 已检查 | 只确认该有界目录段，无具名本窗增量 |
| SRC-DEEPSEEK | 官网 News、API 历史，定点回查 LLM、MoE、Math 作者项目 | 已检查 | 当前 API 历史覆盖较晚，不作 3 月全量判断 |
| SRC-MOONSHOT | Kimi Blog、平台 changelog、作者组织与 03-08～03-10 模型和长上下文定点补检 | 已检查 | changelog 可见的 2024 年条目晚于本窗，不是早期全量 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，不访问已暂停入口及等价或不可分割材料 | 受阻 | 不是零命中；明确恢复前不重开，见 §5 |
| SRC-ZAI | 官方 Research 首查，另核里程碑、DevDay、GLM-4 项目和官方发布说明 | 已检查 | 仅覆盖能回指的官方技术材料 |
| SRC-BYTEDANCE-SEED | 官方 Research / Public Papers、组织项目；2024 论文 API 可见 47/52，博客 API 可见 2/31，分页停止和临界日期见底账 | 受阻 | 可见记录无 03-09 目录日；差额不可归零，见 §5 |
| SRC-BAIDU-ERNIE | 技术博客、官方 ERNIE 仓库、百度 ERNIE 4.0 原发稿 2023-10-17 | 已检查 | 当前技术博客不覆盖全部早期历史 |
| SRC-XIAOMI-MIMO | 官网、首代作者项目、首代技术报告 v1 均定位到 2025 | 不适用 | 本窗该系列尚未上线 |
| SRC-MINIMAX | 中英文技术博客、Agent Tech Blog、作者 MiniMax-01 项目及 abab6.5 的 04-17 官方公告 | 已检查 | 有界早期材料，不作全部历史断言 |
| SRC-ARXIV | [官方榜首尾快照](../_sources/daily-20240310/DISCOVERY.md#arxiv-公告与登记交叉核验)仍显示 03-08 的 New/Cross/Replacements，日程无 03-09 常规公告；DataCite `registered` 精确日窗 0、前一日对照 810 | 已检查 | 仅说明常规公告与对应 DOI 登记；不是外部原件或无时标修订的零发布保证 |
| SRC-LLAMA-CPP | [主分支实际提交时间](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-08&until=2024-03-09)换算北京时间 13 条，聚焦 Mamba 以及实际接口、正确性变化 | 已检查 | 代码静态审阅，未运行性能及兼容性测试 |
| 表外：[Answer.AI](https://github.com/AnswerDotAI/fsdp_qlora) | 原发文章与主分支当窗精确更正，主机容量声明被删除 | 已检查 | 没有新容量实测；旧估算不作证据 |

[来源入口、查询、末页、排除与精确实现底账](../_sources/daily-20240310/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #5328：Mamba selective SSM 主分支接入](https://github.com/ggml-org/llama.cpp/pull/5328) | 2024-03-09 | 以每序列卷积/SSM 状态替换逐 token KV，并据此拒绝不能正确执行的部分历史删除。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 Fixed-state Recall](../../../../books/part-02-model/22-long-context.md#fixed-state-recall-要分解-transitionconvolution-与-interference)；请求恢复由 `INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#恢复必须覆盖下一步会读取的状态) 承载 |
| [Answer.AI FSDP+QLoRA：撤回 70B 主机 RAM 估算](https://github.com/AnswerDotAI/fsdp_qlora/commit/a920ad4) | 2024-03-09 | 重要修订：作者删除认为不正确的主机内存估算；不是训练机制变更或重发，不重复评分。 | 深入完成 | 仅报告：不采用撤回的数值；不改变 QLoRA 与 offload 已有设计结论 |

## 4. 证据与知识整合

### [llama.cpp #5328：Mamba selective SSM 主分支接入](https://github.com/ggml-org/llama.cpp/pull/5328)

精确合入版 `c2101a2e909ac7c08976d414e64e96c90ee5fa9e`。[运行时初始化](https://github.com/ggml-org/llama.cpp/blob/c2101a2e909ac7c08976d414e64e96c90ee5fa9e/llama.cpp#L12782-L12795)仍沿用 cache 容器，但以 `max(1,n_parallel)` 而非 `n_ctx` 定槽数，每层的两个 F32 槽分别保存 `(d_conv−1)×d_inner` 的滚动卷积缓冲和 `d_state×d_inner` 的 SSM 状态。[构图](https://github.com/ggml-org/llama.cpp/blob/c2101a2e909ac7c08976d414e64e96c90ee5fa9e/llama.cpp#L8179-L8272)按序列分派输入，清零需要初始化的状态，分别推进卷积和选择性递推，只写回最后状态。它支持在一个 batch 装入多 token/序列；不能从算子名 `ssm_scan` 推导这版已有按 token 并行的 scan，[CPU 内核](https://github.com/ggml-org/llama.cpp/blob/c2101a2e909ac7c08976d414e64e96c90ee5fa9e/ggml.c#L15061-L15098)实际沿 token 循环，通道内切分另计。

[最终合入 diff](https://github.com/ggml-org/llama.cpp/commit/c2101a2e909ac7c08976d414e64e96c90ee5fa9e.patch)把 `llama_kv_cache_seq_rm` 从 `void` 改成 `bool`，并新增 `llama_n_max_seq` 暴露可用序列槽数。[删除实现](https://github.com/ggml-org/llama.cpp/blob/c2101a2e909ac7c08976d414e64e96c90ee5fa9e/llama.cpp#L2335-L2363)在删除范围切进已有状态时返回失败：例如已得到 `ABC` 的递推状态，不能拿同一个槽直接当作 `AB` 的状态续写；无历史快照时需从可用前缀重放。固定的是给定模型和并行度的持久状态预算，不是权重、临时张量和整请求成本。PR 明载初版只支持 CPU 路径、变更 GGUF 元数据要求旧转换产物重转；未验证跨后端、量化稳定性或生产 SLO，无可直接比较的统一模型、硬件、batch、输入输出、精度和负载数据。Ch22 已把卷积缓冲、末状态与历史可回读性分开，Ch42 已要求恢复覆盖卷积窗口、递推状态和位置，并在状态不完整时允许冷重建。该快照提供具体早期实现，不要求另立 owner 或重复写书。

### [Answer.AI FSDP+QLoRA：撤回 70B 主机 RAM 估算](https://github.com/AnswerDotAI/fsdp_qlora/commit/a920ad4)

[3 月 6 日的作者原发](https://www.answer.ai/posts/2024-03-06-fsdp-qlora)不属于本窗新发。精确主分支 commit `a920ad4942c968b8c5fc5b6b1b6456e5e1ae246f` 的差异只删除 README 中一行有关 70B 模型加载与 FSDP CPU offload 的主机容量估算；提交理由明确说原估算不正确，要待额外 benchmark。该删行推翻的是一条具体资源规划依据，不否定原训练路线，也不提供新的主机峰值、对照配置或最低采购规格。

检查 [Ch30 QLoRA](../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储) 与 [Ch39 Offload](../../../../books/part-04-training-system/39-zero.md#offload-把状态放到更慢层级)：前者只采用冻结权重表示与计算精度分离，后者将 host capacity、带宽、CPU 算力和放置分别计费；两处都不依赖被撤回的估算。仅报告版本纠错，不将缺失的新实测冒充证据，不更动已有首发归属。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- **用户暂停（隔离）**：`SRC-TENCENT-HUNYUAN` 按授权范围未访问。这不是可用的覆盖或否定证据，不用等价或不可分割路径代查；仅在用户明确恢复后重开本窗该行。
- **Seed 可见目录差额（隔离）**：[官方 2024 API 查询和停点](../_sources/daily-20240310/DISCOVERY.md#seed-有界目录恢复)仍有论文 5 条、博客 29 条未返回。已到明确末页并验证越界页，当前缺少未返回条目的身份、真正公开日期与正文；不作候选或 Books 依据。取得补全目录，或收到能回指本窗的具名官方原文与发布日期时，只恢复该日 Seed 缺口。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

独立核对周六公告日与登记对照、GitHub 主分支停点、两项候选以及有接口、纠错或安全信号的排除项。回读 Mamba 合入时间、原始状态更新与部分删除拒绝的代码，以及 Answer.AI 准确删除的估计。#5956 是端点归一化契约变化，确认局部补丁、零范数边界与现有检索章节后保留在底账，不当新模型能力。Books 处置对照 Ch22/42 的实际状态边界及 Ch30/39 的显存／主机资源分工，无必要改书；无测试运行、实验复现或 SLO 结论。V3 单份校验和范围内 `git diff --check` 通过。
