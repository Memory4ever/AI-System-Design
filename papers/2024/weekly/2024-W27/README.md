# Weekly Research — 2024-W27

**规范：** V3
**窗口：** 2024-06-30 ～ 2024-07-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:55:00+08:00

## 1. 结论

七份 Daily 已核。五项分别覆盖 FlashInfer 空 KV、vLLM 后端接入、SGLang 两路 prefill、Mixtral tokenizer 修订及 Ray 预览包的超时边界。A 两对象均已按确版处置；分发与正式发布分账，未改书，独立复核通过。

## 2. 来源覆盖

汇编日 2024-07-07。逐份核对报告标题、实际前一日窗口、完成状态与非作者 §6：[07-01](../../07/01/README.md)、[07-02](../../07/02/README.md)、[07-03](../../07/03/README.md)、[07-04](../../07/04/README.md)、[07-05](../../07/05/README.md)、[07-06](../../07/06/README.md)、[07-07](../../07/07/README.md)。只复用实际 §2/§4/§5/§6，不重扫 Daily。周级查阅[机构档](../_sources/INSTITUTIONS.md)、[工程 A 恢复清单（七源 9 页）](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B 官方实查](../_sources/RELEASES_B.md)、[PyPI 窗](../_sources/PYPI.md#2024-w27)和[触发索引](../_sources/DAILY_TRIGGERS.md)。仅复用实际周切片，未重发 A 查询；不访问暂停源、不用 Catchup。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-ANTHROPIC | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：检查 2 / 受阻 5；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-GOOGLE-AI | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-META-AI | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-QWEN | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-DEEPSEEK | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：检查 6 / 受阻 1；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-MOONSHOT | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：检查 6 / 受阻 1；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-TENCENT-HUNYUAN | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：受阻 6 / 不适用 1；逐日沿各报告 §2 与 §5 | 受阻 | 维持用户暂停，不访问；仅明确恢复后定点重开 |
| SRC-ZAI | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-BYTEDANCE-SEED | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-BAIDU-ERNIE | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：检查 5 / 受阻 2；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-XIAOMI-MIMO | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：不适用 7；逐日沿各报告 §2 与 §5 | 不适用 | 只限注册的 MiMo 公开发布线 |
| SRC-MINIMAX | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-ARXIV | [W27 日级实际切片](../_sources/DAILY_REUSE.md#2024-w27)：检查 6 / 受阻 1；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-MISTRAL | 07-04 北京时确版 tokenizer 对齐提交，08-21 另一次修订不回填 | 已检查 | 只核当期配置/行为，不从文件名推效果 |
| SRC-AI2 | Research offsets 81/90/99/108 跨界，Papers 的年页和实际主题过滤范围 | 已检查 | 收录年不是首公开时钟 |
| SRC-BLACK-FOREST-LABS | 08-01 官方公开启动和首模型在后 | 不适用 | 仅该公开发布线 |
| SRC-PHYSICAL-INTELLIGENCE | Research 最旧官稿 10-31 π₀ | 受阻 | 缺本窗可定日同期原件，不据晚稿推不存在 |
| SRC-WORLD-LABS | Research 最早可见 12-02 原型；前期个人外链不算机构技术 | 受阻 | 同期官方可枚举历史段 |
| SRC-SSI | 官网及 Updates 所见 09-04 融资等有限记录 | 受阻 | 缺本窗可定日的范围内技术资料；不扩风险主题 |
| SRC-REFLECTION-AI | Blog 实际卡片迄 2025-08，Newsroom 更晚 | 受阻 | 缺同期机构原始技术档 |
| SRC-AMI-LABS | 官方明确 2026-03-10 公开启动 | 不适用 | 限该机构发布线 |
| SRC-THINKING-MACHINES | Connectionism、News 最早实得 2025-09/10 | 受阻 | 缺可定日早档或自证起点 |
| SRC-PRIME-INTELLECT | 机构 Blog 04-23 至 11-29 等五项，2025-01-06 为翻年夹界 | 已检查 | 限可见目录及具体稿日期，不把路线或商业接入当技术事件 |
| SRC-SAKANA-AI | 官方 Blog 2023-07 至 2025-01 夹住 2024，英日归并 | 已检查 | 限机构账主题和具名差额 |
| SRC-RECURSIVE | 官方公开研究线在 2026 | 不适用 | 不以此前人员工作补档 |
| SRC-MIND-LAB | Updates 止于自报 2025-12-01 公开介绍 | 不适用 | 不套母机构作品 |
| SRC-SAND-AI | Research 三条 2025-04-21；两项目 Release 可见历史边界 | 受阻 | 缺可定日同期技术制品 |
| SRC-EVERMIND | Blogs 最旧可证卡片 2025-11-18 | 受阻 | 缺 2024 机构署名原件 |
| SRC-METR | Research 可见 2023-07-31 至 2025-01-31，消费普通评价切片 | 已检查 | 不打开或采用危险任务/实现 |
| SRC-PYTORCH | A p1 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-MEGATRON-LM | A p1 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-DEEPSPEED | A p1–p2 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-VERL | A p1 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-VLLM | A p1–p2 末页，本窗仅 v0.5.1（07-06），确版已入选 §3；另有同日 PyPI | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-SGLANG | A p1 末页，本窗仅 v0.1.18（07-04），另有同日 PyPI；确版判断见 §4 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-TRITON-LANGUAGE | A p1 末页，无 2024 正式 Release；PyPI 本窗无 | 受阻 | 裸 tag 独立待证；只收同期官发时钟，不以目标 commit 替代 |
| SRC-FLASHINFER | B 4 页（100/100/100/91），最终无 next；FlashInfer [v0.0.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.8) `2024-07-03T07:58:48Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-NCCL | B 第 1 页 20 条至底仅及 2025；旧 NVIDIA 说明档与实际 PyPI 时钟另账 | 受阻 | 旧具名 Release 403 停止，需同期 NVIDIA 一手可定日公告或原对象 |
| SRC-HF-TRANSFORMERS | B 3 页（100/100/89），最终无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-KSERVE | B 1 页（64 条），无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-RAY | B 2 页（100/39），最终无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-MCP | B 规范 1 页、Python 1 页、TS 3 页，均至末页；最早 TS SDK 10-23 晚于本窗 | 不适用 | 历史通用工具 API 不是 MCP |
| SRC-OPENREVIEW | 两份实际日报均登记未触发 | 未触发 | 有暂停身份不访问；不泛扫会场 |

## 3. 候选与判断

下表五项已独立核证；不把 Daily 或同家族的小修计入周级候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer v0.0.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.8) | 2024-07-03 | 空 KV 仍调度输出，同时 paged KV 真实跨度为零；3+2+2=7 | 深入完成 | 已有覆盖 · `INFER-PAGED-ATTENTION` · [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#L249) |
| [Ray 2.32.0rc0 分发包](https://pypi.org/project/ray/2.32.0rc0/#files) | 2024-07-03 | 预览 Compiled DAG 把等待提交与等待结果的 timeout 分开；2+2+2=6 | 标准完成 | 仅报告 · 此版参数与消费点，不将 timeout 当取消或端到端时限 |
| [SGLang v0.1.18](https://github.com/sgl-project/sglang/releases/tag/v0.1.18) | 2024-07-04 | 新 token 和缓存前缀用不同布局算 prefill，按 LSE 合成而不是平均；3+2+2=7 | 深入完成 | 已有覆盖 · `INFER-PAGED-ATTENTION` · [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#L247) |
| [Mixtral 8x22B base tokenizer 修订](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/commit/56c5f47124733df7d4a5e2fc083c8ce9a950ab99) | 2024-07-04 | tokenizer 改词表与文本预处理，没动模型权重；2+2+2=6 | 标准完成 | 已有覆盖 · `MODEL-TOKENIZER` · [Ch11](../../../../books/part-02-model/11-tokenizer.md#L162) |
| [vLLM v0.5.1](https://github.com/vllm-project/vllm/releases/tag/v0.5.1) | 2024-07-06 | 把 FlashInfer 接入 attention 后端并承担 Decode graph 所需 workspace/metadata；2+2+2=6 | 标准完成 | 仅报告 · 确版后端接入，不重写 paged KV |

## 4. 证据与知识整合

### [FlashInfer v0.0.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.8)

正式时钟 07-03T07:58:48Z。[#353](https://github.com/flashinfer-ai/flashinfer/pull/353.diff) handler 保至少一份规划跨度，但 kernel 在相邻 indptr 相等时实际 kv_len=0，避免把空页带入末页长度公式；测试的 lse 指针是 nullptr，只查向量/NaN，不认 LSE 已修或 decode 同一变化。Ch47 L249 已分开全空行的调度、向量写回、统计消费；不另写书。

### [vLLM v0.5.1](https://github.com/vllm-project/vllm/releases/tag/v0.5.1)

GitHub UTC 07-05 19:47:01，首包 07-06 02:32:58.721936，均北京 07-06。[#4628](https://github.com/vllm-project/vllm/pull/4628.diff)同时修改 selector、attention backend 和 model runner，按选择分配后端 workspace；历史 CI 条目明确限定配置，不能由选项推出默认、全部模型组合或性能。不是 FlashInfer 空行语义本身；Ch50 的 scheduler/执行分界不变。

### [SGLang v0.1.18](https://github.com/sgl-project/sglang/releases/tag/v0.1.18)

正式对象 `2024-07-04T06:35:42Z`，包 `06:31:29.197720Z`。对照 0.1.17/0.1.18 wheels，SHA-256 与 PyPI 一致（`6b75425d959d…` / `ed819ad04cae…`）。[确版 #579](https://github.com/sgl-project/sglang/pull/579.diff) 把 prefill/extend 的新段交 ragged wrapper，旧 prefix 的 page index 只到 `prefix_lens`。有前缀时用同一 query 取两份 `(output, LSE)` 后 `merge_state`；全无前缀只用新段输出，decode 仍走独立 wrapper。区分确版消费者与 FlashInfer 的空页行为，也不称首创分段 softmax。Ch47 已说明合法 KV 的分段覆盖和按分母合并；不重写。未跑 kernel，不取发布页 2× 或跨模型性能保证。

### [Mixtral 8x22B base tokenizer 修订](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/commit/56c5f47124733df7d4a5e2fc083c8ce9a950ab99)

[官仓提交列表](https://huggingface.co/api/models/mistralai/Mixtral-8x22B-v0.1/commits/main) 显示修订 `56c5f47` 的时钟是 07-03T22:14:56Z（北京 07-04），前一版为 `b03e260`。固定前后 `tokenizer.json` 的 BPE merges 相同，但 vocab 项 32000→32768，added tokens 3→771；原 normalizer 被移除，新文件有 pre-tokenizer。`tokenizer_config.json` 也移除了该 base 仓的 `chat_template`，不推 Instruct 仓同步改变。不是重新出权重，不断言全部输入改码、任意编码可互换或与 mistral-common 已运行对拍；08-21 另有修订，不回填。Ch11 已将规范化、模型 token ID、embedding 行与特殊 token 作为需绑定的协议。

### [Ray 2.32.0rc0 分发包](https://pypi.org/project/ray/2.32.0rc0/#files)

当窗 PyPI 首包 `2024-07-03T06:29:06.657918Z`。对 CP310 Linux wheel 用官方文件的 HTTP Range 读取所需 ZIP 成员并校验成员 CRC；`ray/_version.py` 实载 `2.32.0rc0` 与源码 commit `54b19b73d27bf16615aea660383bb6da0f10a387`，此检查不是整包 SHA。2.31.0 的固定文件已有实验 `CompiledDAG`；RC 的 `dag_node.py` 新传 `_execution_timeout`，到[确版 `execute()`](https://github.com/ray-project/ray/blob/54b19b73d27bf16615aea660383bb6da0f10a387/python/ray/dag/compiled_dag_node.py#L1295-L1331) 实际以它写入提交通道；[取结果](https://github.com/ray-project/ray/blob/54b19b73d27bf16615aea660383bb6da0f10a387/python/ray/dag/compiled_dag_node.py#L1242-L1285)另走 retrieval timeout。仅取接口与消费点，不能把 timeout 当作任务已取消、状态已清理或整个请求达到硬时限；不复现故障。[正式 aDAG 预览公告](https://github.com/ray-project/ray/releases/tag/ray-2.32.0)是北京 07-11，不倒填 RC 日期或宣传结论。仅报告确版阶段实证。

## 5. 缺口与下一步

**本窗终态保留项：** 逐日缺件依上述七份 Daily §5，按原机构、日期和必要材料定点恢复；不以当代站点零结果补足。NCCL 旧对象按 [B 八个具名对象 404 的实查](../_sources/RELEASES_B.md#nccl-旧档与受阻)恢复；Triton 裸 tag 仅在取得具名同期官方公开时钟后重开，正式对象或包的零命中不作反证。混元/明确暂停身份需用户解禁。保留不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

实核 07-01～07-07 七份 Daily、原时间和触发，有一日 arXiv 的原边界保留；A 的两个正式对象和 B 里的 FlashInfer 分别与各自时钟相符。五项独立主要反侧：FlashInfer 的空行规划至少一份但实际零长、测试 LSE 为 null；vLLM 已有 FlashInfer 旧接入，新版只认 graph workspace 及限定路径，不称首次；SGLang 只有有前缀才合并同一 query 的 LSE；Mixtral 两份固定 tokenizer 的 merges 相同但词表、normalizer 和预分词改变，不凭结论推权重重发；Ray RC 定点源码区分提交通道和输出读取 timeout，正式预览邻周、没有取消或全链路硬限证据。对照 Ch47、Ch50、Ch11 已有覆盖或仅报告；未运行历史 wheel 或 GPU 回归。

