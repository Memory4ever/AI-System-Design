# Weekly Research — 2024-W33

**规范：** V3
**窗口：** 2024-08-11 ～ 2024-08-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:56:10+08:00

## 1. 结论

七份验收 Daily 独立复用。四项证据分别核 FlashInfer 空 KV、DeepSpeed ZeRO-3 转换、Megatron 图文续步游标与 SGLang 的已分词请求接口。工程 A 两对象均已处置；Digital Socrates 的 v3 与制品分开筛除。修订后已通过独立终验，候选日期不变，无 Books 写入。

## 2. 来源覆盖

汇编日 2024-08-18。逐份核对报告标题、实际前一日窗口、完成状态与非作者 §6：[08-12](../../08/12/README.md)、[08-13](../../08/13/README.md)、[08-14](../../08/14/README.md)、[08-15](../../08/15/README.md)、[08-16](../../08/16/README.md)、[08-17](../../08/17/README.md)、[08-18](../../08/18/README.md)。只复用实际 §2/§4/§5/§6，不重扫 Daily。周级查阅[机构档](../_sources/INSTITUTIONS.md)、[工程 A 恢复清单（七源 9 页）](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B 官方实查](../_sources/RELEASES_B.md)、[PyPI 窗](../_sources/PYPI.md#2024-w33)和[触发索引](../_sources/DAILY_TRIGGERS.md)。仅复用实际周切片，未重发 A 查询；不访问暂停源、不用 Catchup。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-ANTHROPIC | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：检查 2 / 受阻 5；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-GOOGLE-AI | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：受阻 3 / 检查 4；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-META-AI | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-QWEN | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-DEEPSEEK | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：检查 5 / 受阻 2；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-MOONSHOT | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-TENCENT-HUNYUAN | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 维持用户暂停，不访问；仅明确恢复后定点重开 |
| SRC-ZAI | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：检查 2 / 受阻 5；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-BYTEDANCE-SEED | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-BAIDU-ERNIE | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：检查 2 / 受阻 5；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-XIAOMI-MIMO | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：不适用 7；逐日沿各报告 §2 与 §5 | 不适用 | 只限注册的 MiMo 公开发布线 |
| SRC-MINIMAX | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：检查 2 / 受阻 5；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-ARXIV | [W33 日级实际切片](../_sources/DAILY_REUSE.md#2024-w33)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-MISTRAL | 官 News 旧段与 release notes；限机构账已实读目录 | 已检查 | 不将仓创建或晚出官卡改作首公开 |
| SRC-AI2 | 08-12 Digital Socrates 官稿对照 2023 论文与 2024 修订；Papers/Research 沿机构账 | 已检查 | 区分技术首公开、ACL 修订和官博/制品 |
| SRC-BLACK-FOREST-LABS | Blog/sitemap 取得的四条 2024 官稿，Research 最早可见 2025-05-29 | 已检查 | 非全部历史；日期冲突只在受影响候选打开 |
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
| SRC-MEGATRON-LM | A p1 末页，本窗仅 core_r0.8.0（08-13），同日有 0.8.0 wheel，分开核日期和内容 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-DEEPSPEED | A p1–p2 末页，本窗仅 v0.14.5（08-16），确版已入选 §3；另有同日 PyPI | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-VERL | A p1 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-VLLM | A p1–p2 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-SGLANG | A p1 末页，本窗正式对象 0；另有 PyPI 0.2.12、0.2.13，见 §4 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-TRITON-LANGUAGE | A p1 末页，无 2024 正式 Release；PyPI 本窗无 | 受阻 | 裸 tag 独立待证；只收同期官发时钟，不以目标 commit 替代 |
| SRC-FLASHINFER | B 4 页（100/100/100/91），最终无 next；FlashInfer [v0.1.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.5) `2024-08-13T10:19:44Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-NCCL | B 第 1 页 20 条至底仅及 2025；正常窗口同一官方 API 的 8 个具名旧 Release 均 404，旧说明档与 PyPI 另账 | 受阻 | 正式对象当前不可得，已非限流，不据此否定发布；需具名同版的同期官方公开时钟 |
| SRC-HF-TRANSFORMERS | B 3 页（100/100/89），最终无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-KSERVE | B 1 页（64 条），无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-RAY | B 2 页（100/39），最终无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-MCP | B 规范 1 页、Python 1 页、TS 3 页，均至末页；最早 TS SDK 10-23 晚于本窗 | 不适用 | 历史通用工具 API 不是 MCP |
| SRC-LLAMA-CPP | 08-16 Daily 已核的触发/合入原件 | 已检查 | 限原具体补丁 |
| SRC-OPENREVIEW | 2 个实际受阻、另 2 日未触发，复用 §2/§5 | 受阻 | 同步期可定日原件，不访问暂停身份 |
| SRC-MLCOMMONS | 日级 1 次明确未触发 | 未触发 | 不扩扫 |

## 3. 候选与判断

下表已按独立复核修订并通过落盘回读；不把 Daily 或同家族的小修计入周级候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer v0.1.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.5) | 2024-08-13 | 空 KV 的 LSE 写回修正，并分配独立整数/浮点 workspace；3+2+2=7 | 深入完成 | 已有覆盖 · `INFER-PAGED-ATTENTION` · [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#L249) |
| [DeepSpeed v0.14.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.5) | 2024-08-16 | ZeRO-3 的 Universal Checkpoint 转换按 DP rank 重组分片，不执行 TP 合并；2+2+2=6 | 深入完成 | 仅报告 · ZeRO-3 支持的确版证据 |
| [Megatron Core 0.8.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_r0.8.0) | 2024-08-13 | 同次图文生成消费图像 token 数更新 KV 游标，已预填时不重插视觉 embedding；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-KV-CACHE` · [Ch45 同一请求的 KV 生命周期](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#kv-cache-的生命周期) |
| [SGLang 0.2.12 分发包](https://pypi.org/project/sglang/0.2.12/#files) | 2024-08-12 | 托管 tokenizer 从执行入口拆开，可走已分词 token 输入与输出；embedding 另有请求和结果类型；2+2+2=6 | 标准完成 | 仅报告 · 已分词输入的确版接口和制品范围，不重复写 tokenizer 身份 |

## 4. 证据与知识整合

### [FlashInfer v0.1.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.5)

正式 UTC 08-13T10:19:44Z。[#440](https://github.com/flashinfer-ai/flashinfer/pull/440.diff) 对 ragged、paged prefill 写回前的 num_kv_chunks 都改为 ceil_div(max(kv_len,1),chunk_size)；不改变实际空 KV 数据长度，不重报 W27 的输入跨度修正。[#442](https://github.com/flashinfer-ai/flashinfer/pull/442.diff) 分开 float buffer 临时数值和 int buffer 索引/metadata，锁页缓冲按整数需求计；不是 float/int dtype 任意替换或总占用变小的保证。Ch47 已明确输出和辅助统计量独立可验，Ch49 已规划 workspace 责任；不加独立 owner。

### [DeepSpeed v0.14.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.5)

GitHub UTC 08-15 18:04:31，包 18:06:11.203918。[#5475](https://github.com/deepspeedai/DeepSpeed/pull/5475.diff) 与[确版 `ds_to_universal.py`](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.5/deepspeed/checkpoint/ds_to_universal.py#L477-L529) 的分支不同：ZeRO-3 用参数逻辑尺寸和 DP 分片宽度计算去 padding 的片段，在代码里写入固定的 TP 索引 `0`，再由 `merge_zero3_slices` 按 DP rank 重组 `fp32`、`exp_avg`、`exp_avg_sq`，并另存共同的 optimizer state。`_merge_tp_slice_files` 仅由 ZeRO-1/2 分支调用，不是本版 ZeRO-3 转换的一部分。不是 UCP 论文首发，不证明任意旧 checkpoint、MoE、跨配置恢复或无损断点续训。Ch35 已将状态与逻辑 rank 归属和恢复费用分开；转换未运行。

### [Megatron Core 0.8.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_r0.8.0)

正式对象 `2024-08-13T12:12:40Z`，早一份同日 CP310 Linux wheel 为 `11:14:53.914711Z`，wheel SHA-256 匹配 PyPI `3b76fbffb61ced25b5f59ba0e9f77145e218563d0cc81d7386891edd765eb441`。wheel 的 `llava_model.py` 与两份 MoE 文件和 tag 对应文件逐字节相同，不扩为全包等价。[v0.7.0](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.7.0/megatron/core/models/multimodal/llava_model.py)已有 ViT→投影→与语言 embedding 拼接；[v0.8.0 L160–210](https://github.com/NVIDIA/Megatron-LM/blob/core_r0.8.0/megatron/core/models/multimodal/llava_model.py#L160-L210)增加 `image_tokens_count`，同份 inference state 已有该计数时不再走视觉编码和插入；[示例消费者](https://github.com/NVIDIA/Megatron-LM/blob/core_r0.8.0/examples/multimodal/run_text_generation.py#L344-L348)用长度调整游标。只证同个样本生成续步，不授跨请求换图共用、所有并行配置或性能；不复用 release 的 “initial” 措辞作为视觉训练首发。Books 实际落点是 [Ch45「KV Cache 的生命周期」](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#kv-cache-的生命周期)：正文已要求区分已写位置、下一步输入与 KV 归属，并由 Decode 追加位置；本例只是已有合同在图文输入的确版实现，不是跨请求复用或 KV intervention，也不称书中已经记载该字段。

### [SGLang 0.2.12 分发包](https://pypi.org/project/sglang/0.2.12/#files)

两版 wheels 校验 SHA-256，0.2.11 `240238a09cc7…`，0.2.12 `2f3e98cbf2f5…`。0.2.12 的 `srt/server.py`、`managers/tokenizer_manager.py` 和 `detokenizer_manager.py` 接通 `skip_tokenizer_init`：不装服务端 tokenizer 时使用调用方给的 token ID，返回端有 ID 路径；`/encode`、`/v1/embeddings` 分到 `EmbeddingReqInput` / `BatchEmbeddingOut`。两者只证接口和消费，不承诺任意 tokenizer 互换、所有文本服务仍可用或所有模型可做 embedding。Ch11 的 tokenizer–embedding 身份仍有效，这次不新增机制段。[0.2.13 wheel](https://pypi.org/project/sglang/0.2.13/#files)（`90c1b5ab1615…`）的 `schedule_batch.py` 在适用路径把显式 stop IDs 与 tokenizer EOS 取并集，修上一版有 tokenizer 时只查其 EOS 的局部结束行为，不另立家族或推通用 stop 优先级。

### 代表性复用和排除

[Ai2 08-12 Digital Socrates](https://allenai.org/blog/digital-socrates-evaluating-llms-through-explanation-critiques-12f0bed7fb7a)：错误定位、类型与建议已见 2023 v1。对照 [v2](https://arxiv.org/html/2311.09613v2) 与 [v3](https://arxiv.org/html/2311.09613v3) 的方法、结果和附录，v3 实有同一标注数据的重叠/一致性描述及限制扩写，也有编号移动；不把描述统计扩大为新的 critique 流程、独立真值或训练准入。[正式数据文件提交](https://huggingface.co/datasets/allenai/DS_Critique_Bank/commit/c962c5d7102bcc97fa41594deead2e50d6390d78)是 08-08，模型仓已在 2023-11 上传 [7B](https://huggingface.co/allenai/digital-socrates-7b/commit/5529092a4ed34650a990b9610b04c469308303be) 和 [13B](https://huggingface.co/allenai/digital-socrates-13b/commit/90a563436ed5f5261781113051221dc2d58b0375)，未见当窗资产更换；官文不另列。Megatron MoE 的广义 CP 兼容不由单个 dispatcher 或本版说明推出，不另立家族。

## 5. 缺口与下一步

**本轮已处理：** A 当窗两个正式对象均已处置，四项候选及 Books 决定通过独立终验。DeepSpeed 分支、Megatron 实际 Books 落点和 NCCL 停点均已回读；原日期不变，没有待写入项。

**终态保留项：** 不用于正面证据、Books 或无遗漏断言。逐日缺件依七份 Daily §5 的原机构、日期和必要材料定点重开，不以当代站点零结果补足。[NCCL 八个具名旧对象](../_sources/RELEASES_B.md#nccl-旧档与受阻)在原 API 恢复且有剩余额度时均返回 404；不是当前限流，也不否定旧 tag、分发或版本发布。只在取得同版正式对象的公开时钟或同期 NVIDIA 可定日一手公告后重开，不重跑清单。Triton 裸 tag 仅接受具名同期官方公开时钟，正式对象或分发包空结果不作反证。混元及明确暂停身份只在用户解禁后定点重开。

## 6. 复核

复核者：Erdos（非作者）

结论：通过

核实 08-12 至 08-18 七份 Daily 的路径、标题、前一日北京时窗、完成及独立 §6，并与已取得的 A 两个正式对象、B 的 FlashInfer 对象和 PyPI 包时钟分开对照；核对实际触发及机构目录停点，不重查日报全组或暂停入口。

四个候选逐项复核。FlashInfer 定点读 #440/#442；DeepSpeed 确认 ZeRO-3 固定 TP 索引 0 并按 DP 重组，TP 合并仅在 ZeRO-1/2 分支。本次未运行转换，也不确认全 padding 分片的裁切正确性。Megatron 的 Linux CP310 wheel 哈希及三个具名文件对齐 tag；示例只在多 token 调用分支加视觉长度，并注明不支持 pipeline parallel，不作通用 prefill 检测。Ch45 生命周期正文只用作已写位置与下一输入的长期约束，不声称已记载该字段。SGLang 实查 0.2.11/.12/.13 三个 wheel 的哈希、IO 与停止分支。没有本周 Books 写入或 POST 待办。

另抽检 FlashInfer #439 的硬件转换与受限软件分支、DeepSpeed #5626 的双侧 TP 分支（去重后需重新 gather），两者只留同版本的局部实现边界，不由来源标题认定整体收益或另计发布家族。Digital Socrates v2/v3 的评分范围同为 0–5；新版标注重叠统计、08-08 数据文件提交及后到官文不重置原评价机制。Triton 裸 tag、NCCL 404 和暂停身份按 §5 原样隔离。本次 V3 结构校验通过，不代替语义复核。
