# Weekly Research — 2024-W45

**规范：** V3
**窗口：** 2024-11-03 ～ 2024-11-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:59:10+08:00

## 1. 结论

复用七份已验 Daily。候选分为协议版本、托管批作业、高分辨率输出契约、跨设备训练分母、ZeRO 参数协调及约束重分词的状态修复。A 唯一正式对象 DeepSpeed v0.15.4 与 SGLang 分发轮件已分别处置；未改书，独立复核通过。

## 2. 来源覆盖

汇编日 2024-11-10。逐份核对报告标题、实际前一日窗口、完成状态与非作者 §6：[11-04](../../11/04/README.md)、[11-05](../../11/05/README.md)、[11-06](../../11/06/README.md)、[11-07](../../11/07/README.md)、[11-08](../../11/08/README.md)、[11-09](../../11/09/README.md)、[11-10](../../11/10/README.md)。只复用实际 §2/§4/§5/§6，不重扫 Daily。周级查阅[机构档](../_sources/INSTITUTIONS.md)、[工程 A 恢复清单（七源 9 页）](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B 官方实查](../_sources/RELEASES_B.md)、[PyPI 窗](../_sources/PYPI.md#2024-w45)和[触发索引](../_sources/DAILY_TRIGGERS.md)。仅复用实际周切片，未重发 A 查询；不访问暂停源、不用 Catchup。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：检查 6 / 受阻 1；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-ANTHROPIC | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：检查 6 / 受阻 1；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-GOOGLE-AI | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：受阻 4 / 检查 3；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-META-AI | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：受阻 3 / 检查 4；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-QWEN | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-DEEPSEEK | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：检查 6 / 受阻 1；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-MOONSHOT | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：受阻 3 / 检查 4；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-TENCENT-HUNYUAN | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 维持用户暂停，不访问；仅明确恢复后定点重开 |
| SRC-ZAI | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：受阻 5 / 检查 2；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-BYTEDANCE-SEED | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：检查 6 / 受阻 1；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-BAIDU-ERNIE | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-XIAOMI-MIMO | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：不适用 7；逐日沿各报告 §2 与 §5 | 不适用 | 只限注册的 MiMo 公开发布线 |
| SRC-MINIMAX | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：受阻 5 / 检查 2；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-ARXIV | [W45 日级实际切片](../_sources/DAILY_REUSE.md#2024-w45)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-MISTRAL | 11-06 发布档、11-07 Batch API 官博分开 | 已检查 | 同一作业接口不双算 |
| SRC-AI2 | Research offsets 81/90/99/108 跨界，Papers 的年页和实际主题过滤范围 | 已检查 | 收录年不是首公开时钟 |
| SRC-BLACK-FOREST-LABS | 11-06 Ultra/Raw 官页；10-02 同族早版参照 | 已检查 | 无可控硬件与服务对照 |
| SRC-PHYSICAL-INTELLIGENCE | Research 官稿 10-31 π₀，下一技术点 2025-01-16 FAST | 已检查 | 晚出的 openpi 不是本周权重 |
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
| SRC-DEEPSPEED | A p1–p2 末页，本窗仅 v0.15.4（11-09），确版已入选 §3；另有同日 PyPI | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-VERL | A p1 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-VLLM | A p1–p2 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-SGLANG | A p1 末页，本窗正式对象 0；另有 PyPI 0.3.5，见 §4 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-TRITON-LANGUAGE | A p1 末页，无 2024 正式 Release；PyPI 本窗无 | 受阻 | 裸 tag 独立待证；只收同期官发时钟，不以目标 commit 替代 |
| SRC-FLASHINFER | B 4 页（100/100/100/91），最终无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-NCCL | B 第 1 页 20 条至底仅及 2025；旧 NVIDIA 说明档与实际 PyPI 时钟另账 | 受阻 | 恢复后八个具名 Release 对象均 404，需同期 NVIDIA 一手可定日公告或原对象 |
| SRC-HF-TRANSFORMERS | B 3 页（100/100/89），最终无 next；Transformers [v4.46.2](https://github.com/huggingface/transformers/releases/tag/v4.46.2) `2024-11-05T18:21:54Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-KSERVE | B 1 页（64 条），无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-RAY | B 2 页（100/39），最终无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-MCP | B 规范 1 页、Python 1 页、TS 3 页，均至末页；MCP TypeScript SDK [0.2.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.2.0) `2024-11-06T10:47:08Z`；MCP 规范 [2024-10-07](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2024-10-07) `2024-11-06T10:59:21Z`；MCP TypeScript SDK [0.3.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.3.0) `2024-11-07T13:11:08Z`；MCP TypeScript SDK [0.3.1](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.3.1) `2024-11-07T13:12:57Z`；MCP TypeScript SDK [0.3.2](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.3.2) `2024-11-07T13:40:56Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-OPENREVIEW | 4 个原触发日中 2 查、2 受阻，复用原报告 | 受阻 | 仅恢复同期具名版本；暂停的入口不访问 |

## 3. 候选与判断

六项已独立核证；不把 Daily 或同家族的小修计入周级候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MCP 2024-10-07 规范最终更新与同期 TS SDK](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2024-10-07) | 2024-11-06 | 固定修订和可消费的 SDK 双版本兼容边界，规范、实现、对外公告分账；2+2+2=6 | 标准完成 | 已有覆盖 · `AGENT-MCP` · [Ch83](../../../../books/part-07-agent/83-mcp.md#L45) |
| [SGLang 0.3.5 分发包](https://pypi.org/project/sglang/0.3.5/#files) | 2024-11-04 | jump-forward 重分词后，以共同 token 前缀修复约束状态，非只更新输出文本；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-SGLANG` · [Ch51](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) |
| [Mistral Batch API](https://mistral.ai/news/batch-api/) | 2024-11-07 | 异步文件型作业把提交与结果获取分开，不同于同一次 GPU batch；2+2+2=6 | 标准完成 | 仅报告 · 当时托管作业契约 |
| [BFL FLUX1.1 Pro Ultra / Raw](https://bfl.ai/blog/24-11-06-ultra) | 2024-11-06 | 发布可选高分辨率与渲染形态接口，不用单一风格指标代输出要求；2+1+2=5 | 标准完成 | 仅报告 · 明示 API 模式 |
| [Transformers v4.46.2](https://github.com/huggingface/transformers/releases/tag/v4.46.2) | 2024-11-06 | 可选用跨设备有效 token 总数作归一，补不等长分片的训练分母；3+2+2=7 | 深入完成 | 已有覆盖 · `TRAIN-DISTRIBUTED-TRAINING` · [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [DeepSpeed 0.15.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.4) | 2024-11-09 | 训练与推理共用 parameter-offload coordinator，状态归一个实际对象；2+2+2=6 | 深入完成 | 已有覆盖 · `TRAIN-DEEPSPEED` · [Ch41](../../../../books/part-04-training-system/41-deepspeed.md) |

## 4. 证据与知识整合

### [MCP 2024-10-07 规范最终更新与同期 TS SDK](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2024-10-07)

正式 Release 为 11-06T10:59:21Z，不按修订名记 10-07。固定 [schema/schema.ts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/2024-10-07/schema/schema.ts) 与当期 [TS 0.2.0 types](https://github.com/modelcontextprotocol/typescript-sdk/blob/0.2.0/src/types.ts) 分开核 init/version/capabilities；[TS 0.3.2](https://github.com/modelcontextprotocol/typescript-sdk/blob/0.3.2/src/types.ts#L3-L4) 同窗后续同时列 2024-11-05、2024-10-07，兼容结果类型在 L718–734。只取协商、结果形态与版本识别，不授任意互通、工具许可或自治。TS 0.3.0/1/2 均是 B 记的同线后续，不拆成三个新机制；10-23 已有 TS 初版，11-25 对外公告另记。Ch83 现有角色/能力协商不重复写。

### [Mistral Batch API](https://mistral.ai/news/batch-api/)

[发布档](https://docs.mistral.ai/resources/release-notes)与 11-07 官博不同日签，不做双家族。原文是提交文件、服务端异步处理、取输出文件；当时对象是 la Plateforme，官博的价格与并发限制不是内部 token 调度、普遍完成时间或失败重试合同。Ch46 的 continuous batching 拥有 iteration 调度；本材料仅落外层作业可用性，不借当期 API 声明改写引擎。

### [BFL FLUX1.1 Pro Ultra / Raw](https://bfl.ai/blog/24-11-06-ultra)

当期原文 Ultra/Raw 两节分别说明最高 4MP 和 Raw 风格开关；未给可用于验收的同模型同剂量硬件/采样/并发设置，不采 10 秒、横向速度或真实人群多样性结论，不推底层去噪网络改动。10-02 初版和 FLUX.1 Tools 的日签问题不是本事件。

### [Transformers v4.46.2](https://github.com/huggingface/transformers/releases/tag/v4.46.2)

GitHub UTC 11-05 18:21:54、包 18:21:50.811512。[#34373](https://github.com/huggingface/transformers/pull/34373.diff) 对 opt-in 路径 gather 各 rank token count、求和，并用 world_size 与平均归约匹配；依损失调用是否消费该 count，不由开关推出对自定义 loss/所有框架一致。4.46.0 的 GA 初次修复与本次跨设备条件不同，本处只核这个差额。现章按状态/分组、同步和真实归一分账；不广播为发布性能或全模型数学等价。

### [DeepSpeed 0.15.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.4)

GitHub UTC 11-08 16:26:20、包 16:31:30.123383，均北京 11-09。[#6662](https://github.com/deepspeedai/DeepSpeed/pull/6662.diff) parameter_offload.py 取消按训练标志找 coordinator，fetch/release/reset 指向同实例，Stage3 走该 getter。只审此处所有权，不推 CUDA stream 全重叠、缓存等价或性能；发布中环境镜像、CI 更新不另计。

### 其他具名

已有多模态、模型论文和 OpenReview 记录消费各 Daily 的原证据与 Books，不重复入候选。

### [SGLang 0.3.5 分发包](https://pypi.org/project/sglang/0.3.5/#files)

0.3.4.post2 和 0.3.5 wheels 的 SHA-256 与 PyPI 一致（`1694cf96f6a5…`、`5cdaa48e3a6b…`）。0.3.5 新 `srt/constrained/grammar.py` 的 `Grammar.jump_and_retokenize` 在 XGrammar 分支逐 token 找新旧输出的共同边界，回滚不再属于输出的旧 token，再接受新尾段；regex 分支用对应新状态，不假定两个 backend 更新方式相同。`schedule_batch.py` 实际调用该方法并要求 grammar 与 tokenizer 都存在；这不是发布新的 jump-forward 机制，也不证明 KV、概率分布、任意 schema 或完整吞吐等价。Ch51 已写约束、文本和 KV 必须回到同一边界，以及无确定路径时的逐 token 退路；不加重复正文。本窗包时钟为 `2024-11-03T21:48:37.893951Z`，没有同项目正式 Release 对象。

## 5. 缺口与下一步

**本窗终态保留项：** 逐日缺件依上述七份 Daily §5，按原机构、日期和必要材料定点恢复；不以当代站点零结果补足。NCCL 旧对象按 [B 对八个具名对象的 404 回执](../_sources/RELEASES_B.md#nccl-旧档与受阻)恢复；Triton 裸 tag 仅在取得具名同期官方公开时钟后重开，正式对象或包的零命中不作反证。混元/明确暂停身份需用户解禁。保留不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

核对 11-04～11-10 七份 Daily、原窗口、独立签收及 OpenReview 实际范围，核 A 的 DeepSpeed 单对象和 B 的 MCP/Transformers 窗内正式对象。六项独立反侧校准：TS 0.3.2 列前后两个协议版本并另供旧结果形态、不能说所有组合可互通；Mistral 官稿确证批作业文件交换，不说明 GPU batch；BFL 可选可见接口只够 5 分，不采用含 4MP 以外的厂商速度/审美评价；Transformers 明示 opt-in、跨 rank gather 与乘回 world size 条件；DeepSpeed 同实例不保证所有通信正确；SGLang 官方轮件按 SHA 校验并实读两套约束消费者，前缀回滚只属于 XGrammar 分支。对照现有 Ch83/51/36/41 和仅报告处置，无 Books 实写；未运行历史服务。

