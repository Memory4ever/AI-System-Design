# Daily Research — 2025-05-19

**规范：** V3
**窗口：** 2025-05-18 ～ 2025-05-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T12:26:13+08:00

## 1. 结论

本窗确认三项独立的公开合并事件，均完成定点审阅与独立复核。TensorRT-LLM 的 MNNVL MoE 实现表明，即使不用 CUDA Graph，也可以用接收缓冲上界避免为确定分配大小同步读取 GPU 上的实际计数；实际路由仍使用这些计数。这一取舍已写入 Ch49，并通过独立写后复核。另两项分别给出聊天接口的兼容选项和 PyTorch LoRA 的资产边界，不需新增书稿。

未发现本窗 arXiv 例行公告或 v1 DOI 登记命中。Seed-Coder 的官方发布落在次日；llm-d 的历史合并时间不能证明当时已公开。已审证据支持具体实现差异，不支持端到端加速、任意模板/模型兼容或生产 SLO。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及 05-15～22 的模型/系统定向检索；[Codex 原公告](https://openai.com/index/introducing-codex/)为 05-16 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与 05-14～23 模型、对齐和评估补检；[Claude 4](https://www.anthropic.com/news/claude-4)为 05-22 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)、[Google Research](https://research.google/pubs/)目标日补检；AlphaEvolve、Gemini I/O 原公告不在窗内 | 已检查 | 无 |
| SRC-META-AI | [Meta/FAIR](https://ai.meta.com/research/)及官方研究/新闻域名定向补检；无本窗具名原件 | 已检查 | 无 |
| SRC-QWEN | [Blog](https://qwenlm.github.io/blog/)、[Qwen3](https://qwenlm.github.io/blog/qwen3/)原公告及 Qwen3/Qwen-Agent 窗内合并补检；无本窗事件 | 已检查 | 无 |
| SRC-DEEPSEEK | [研究与动态](https://deepseek.com/news/)及 [API 发布](https://api-docs.deepseek.com/news/news250325/) V3-0324（03-25）至 R1-0528（05-28）；V3 仓库窗内合并补检 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[MoonshotAI GitHub](https://github.com/MoonshotAI)；平台 changelog、Kimi-Audio 窗内合并，无候选 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 用户明确停止整源；本次不打开研究页、不搜索或查替代原件 | 受阻 | 用户停查；不声明覆盖，无新授权不重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)与官方 GitHub GLM-4 定点补检；无窗内候选 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Foundation 日期列表](https://seed.bytedance.com/en/blog_list/foundation)、[Public Papers](https://seed.bytedance.com/en/public_papers)；Seed-Coder 作者公告 05-19，仓库与模型卡未见 05-18 公开证据 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)及 [GitHub](https://github.com/PaddlePaddle/ERNIE)；ERNIE 4.5 开源（06-30），窗内合并检索无候选 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [MiMo 目录](https://mimo.xiaomi.com/)与 [作者仓库](https://github.com/XiaomiMiMo/MiMo)；定位 7B 系列及 05-30 RL 更新，窗内无候选 | 已检查 | 无 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)、[Agent Tech Blog](https://code.minimax.io/docs/techblog)与 [MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)历史补检，无窗内候选 | 已检查 | 无 |
| SRC-ARXIV | [公告规则与实际登记](../_sources/daily-20250519/RESEARCH.md#arxiv-公告与登记)：本窗无例行公告，归档 0 条 v1 DOI 登记；核相邻批次与作者原件 | 已检查 | 不由登记证明全球首公开或未被归档事件 |
| SRC-LLAMA-CPP | 官方窗内 PR 合并两条，纳入聊天消息兼容 #13608，排除构建修复 #13595 | 已检查 | 无 |
| SRC-TENSORRT-LLM | 官方窗内 PR 合并五条，纳入 MNNVL MoE #4396、LoRA #4180，不把合并冒称版本发布 | 已检查 | 无 |
| SRC-LLM-D | [公开发布](https://llm-d.ai/blog/llm-d-announce)为 05-20；核六条历史合并，对 #40 定点查同期 GitHub 公开事件 | 受阻 | #40 缺 05-18 对公众可访问的日期凭据 |
| SRC-MLSYS | [2025 会期](https://mlsys.org/Conferences/2025/Dates)为 05-12～15；[卷期入口](https://proceedings.mlsys.org/)未见本窗批次线索 | 未触发 | 无 |
| SRC-OPENREVIEW | 仅保留用户指定停止的单一 Google 线索，不访问原件或替代检索 | 受阻 | 用户停查；不支持候选、覆盖或 Books |

查找过程、原始字段及停止点见[来源记录](../_sources/daily-20250519/RESEARCH.md)。未扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：可关闭末尾 assistant 续写](https://github.com/ggml-org/llama.cpp/pull/13608) | 2025-05-18 | 同一消息形状区分续写与结束历史回合后生成；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 角色与边界](../../../../books/part-02-model/11-tokenizer.md#special-tokens-是协议不是普通文本) |
| [TensorRT-LLM：移除 MNNVL MoE 实际大小分配](https://github.com/NVIDIA/TensorRT-LLM/pull/4396) | 2025-05-18 | eager 用接收容量上界免读设备计算的实际大小；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 执行身份](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从-routed-activation-materialization-到-indexed-execution)，独立写后复核通过 |
| [TensorRT-LLM：PyTorch LoRA 资产与配置边界](https://github.com/NVIDIA/TensorRT-LLM/pull/4180) | 2025-05-18 | 配置、目标模块与 adapter 是否拥有词表/头部参数分别约束运行时；2 + 2 + 2 = 6 | 深入完成 | 仅报告：该 backend 配置与模型支持边界不改变通用资产契约 |

## 4. 证据与知识整合

### [llama.cpp：可关闭末尾 assistant 续写](https://github.com/ggml-org/llama.cpp/pull/13608)

本窗是 [`6a2bc8bf` 合并](https://github.com/ggml-org/llama.cpp/commit/6a2bc8bfb7cd502e5ebc72e36c97a6f848c21c2c)，不是 [#13174](https://github.com/ggml-org/llama.cpp/pull/13174) 首次引入续写。兼容语义触发定点深审：`tools/server/utils.hpp` 支持 `--no-prefill-assistant`（对应 `LLAMA_ARG_NO_PREFILL_ASSISTANT`）；缺省续写末尾 assistant，关闭续写后将其作为已完成历史消息、另开生成回合。`/apply-template` 和 `/v1/chat/completions` 使用同一配置；作者用 Llama-3.2-1B-Instruct GGUF 展示模板和 completion 对照，回合结束标记与模型响应均可不同。它不定义通用 OpenAI API 规范，不是 GPU Prefill 优化，也不是所有模板通用的认证；硬件、完整推理配置和性能未披露。Ch11 已把 chat template 插入的角色/边界当作输入协议，并纳入 special-token 与模板回归，故不新增书稿。

### [TensorRT-LLM：移除 MNNVL MoE 实际大小分配](https://github.com/NVIDIA/TensorRT-LLM/pull/4396)

依据 [`3e08cd23` 两文件改动](https://github.com/NVIDIA/TensorRT-LLM/commit/3e08cd231ce2c84fe2ed81537a36c61065b64027)及[合并后函数](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/3e08cd231ce2c84fe2ed81537a36c61065b64027/tensorrt_llm/_mnnvl_utils.py)。旧代码在非图捕获路径用 `recv_rank_count_cumsum[-1].cpu().item()` 决定本地分配长度，至少留一行；新代码让 eager 也用 `max_token_count_per_rank × ep_size` 行，`moe_local_gather` 和 `moe_comm` 仍消费实际计数及索引。移除的是计算分配大小所需的设备到主机读取与等待，接收工作区可能多分配；不能推出无同步、无 padding 费用或实际更快。PR 不含对照性能/容量曲线，模型、GPU、精度、长度、批量、并发、SLO 未披露。

Ch49 既有固定容量内容解释稳定 shape 适应静态图。这里补的是不依赖图捕获的成立条件：将分配与设备实际计数解耦，可删一条主机关键路径依赖。该明确缺口触发定点深审；同名小节首段之后的实际写入已通过独立回读。

### [TensorRT-LLM：PyTorch LoRA 资产与配置边界](https://github.com/NVIDIA/TensorRT-LLM/pull/4180)

依据 [`27afcb99` 合并](https://github.com/NVIDIA/TensorRT-LLM/commit/27afcb9928f2bb41f84fd1465b442d836cfaed2e)与 [PR 文件](https://github.com/NVIDIA/TensorRT-LLM/pull/4180/files)。兼容性触发定点深审：PyTorch 路径将 rank/容量参数集中到 `LoraConfig`；仅在配置一个 adapter 且可读时优先加载 adapter tokenizer，否则回落基座。embedding/LM head 的替换分别要求单 adapter、实际张量与有效词表信息；Nemotron-NAS 用最大层 FFN multiplier 给共享配置定容量，源码承认可能超配，部分线性分支对 LoRA 显式报不支持。“Feature-complete”不代表所有投影、模型、量化方式或不同词表热换。

测试补丁可见单 adapter Nemotron-Super-49B 的短生成用例和 H200 测试入口、受限 FP8 Llama 用例；测试存在不等于读到通过日志、对照性能或线上测量。Ch11 已绑定 token ID、embedding 与 checkpoint；[Ch50 动态 LoRA](../../../../books/part-05-inference-system/50-vllm.md#dynamic-lora-进入-runtime-后改变了什么)已绑定 base+adapter 身份及 rank/target-module 约束。仅保留此实现的具体兼容边界。

## 5. 缺口与下一步

- 以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；仅在相应原件可证或用户明确解除停查时定点重开。
- 本窗隔离：[llm-d #40](https://github.com/llm-d/llm-d/pull/40)可读但无 05-18 公众可取原件；同期 GitHub 公共事件分片有其他项目正对照，未见该合并。阴性不证明私有，正式发布不能倒证明；取得同期公开事件、公告或有可验证公开日的 artifact 时只重开该项。
- 用户停止：腾讯混元整源和指定 Google OpenReview 原件，不再访问或补查，不支持候选、覆盖或 Books。

窗外：Seed-Coder 官方发布为 05-19；arXiv 的 05-19 相邻例行批次不是本窗，不接管次日。

## 6. 复核

复核者：`/root/audit_20250519`（独立日级和 Books 写后）；`/root`（分批准入校准）

结论：通过

逐项重核三条精确补丁、公开合并及同期公共事件，分层抽检 11 条具名排除中的 8 份补丁；复算 arXiv 登记分桶，另核 llm-d #40 的有界公开记录。回读 Ch49 实际段落与上下文，确认其区分缓冲上界与有效计数，并未授权性能结论。未重扫宽列表或访问停查来源。V3、本地链接和限定文件空白检查通过。
