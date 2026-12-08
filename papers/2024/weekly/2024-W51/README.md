# Weekly Research — 2024-W51

**规范：** V3
**窗口：** 2024-12-15 ～ 2024-12-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:00:00+08:00

## 1. 结论

七份已验 Daily 的窗口复用已核。A 的 vLLM v0.6.5 与 DeepSpeed v0.16.2 已分别完成确版审阅；SGLang post2 的排队前缀与物化命中分开。五项均通过独立复核，FlashInfer、Transformers、vLLM、SGLang 沿现有章节覆盖；Ch41 的 LoCo 窄段和独立末注经独立写前批准、实际保存及写后复核。

## 2. 来源覆盖

汇编日 2024-12-22。逐份核对报告标题、实际前一日窗口、完成状态与非作者 §6：[12-16](../../12/16/README.md)、[12-17](../../12/17/README.md)、[12-18](../../12/18/README.md)、[12-19](../../12/19/README.md)、[12-20](../../12/20/README.md)、[12-21](../../12/21/README.md)、[12-22](../../12/22/README.md)。只复用实际 §2/§4/§5/§6，不重扫 Daily。周级查阅[机构档](../_sources/INSTITUTIONS.md)、[工程 A 恢复清单（七源 9 页）](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B 官方实查](../_sources/RELEASES_B.md)、[PyPI 窗](../_sources/PYPI.md#2024-w51)和[触发索引](../_sources/DAILY_TRIGGERS.md)。仅复用实际周切片，未重发 A 查询；不访问暂停源、不用 Catchup。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-ANTHROPIC | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-GOOGLE-AI | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-META-AI | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-QWEN | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-DEEPSEEK | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-MOONSHOT | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-TENCENT-HUNYUAN | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 维持用户暂停，不访问；仅明确恢复后定点重开 |
| SRC-ZAI | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-BYTEDANCE-SEED | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-BAIDU-ERNIE | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-XIAOMI-MIMO | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：不适用 7；逐日沿各报告 §2 与 §5 | 不适用 | 只限注册的 MiMo 公开发布线 |
| SRC-MINIMAX | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-ARXIV | [W51 日级实际切片](../_sources/DAILY_REUSE.md#2024-w51)：检查 6 / 受阻 1；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-MISTRAL | 官 News 旧段与 release notes；限机构账已实读目录 | 已检查 | 不将仓创建或晚出官卡改作首公开 |
| SRC-AI2 | Research offsets 81/90/99/108 跨界，Papers 的年页和实际主题过滤范围 | 已检查 | 收录年不是首公开时钟 |
| SRC-BLACK-FOREST-LABS | Blog/sitemap 取得的四条 2024 官稿，Research 最早可见 2025-05-29 | 已检查 | 非全部历史；日期冲突只在受影响候选打开 |
| SRC-PHYSICAL-INTELLIGENCE | Research 官稿 10-31 π₀，下一技术点 2025-01-16 FAST | 已检查 | 晚出的 openpi 不是本周权重 |
| SRC-WORLD-LABS | Research 12-02 原型至下一 2025-09 卡，继承机构账切片 | 已检查 | 不拿后出的产品功能回填 |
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
| SRC-DEEPSPEED | A p1–p2 末页，本窗仅 v0.16.2（12-19），另有同日 PyPI；确版判断见 §4 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-VERL | A p1 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-VLLM | A p1–p2 末页，本窗仅 v0.6.5（12-18），确版已入选 §3；另有同日 PyPI | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-SGLANG | A p1 末页，本窗正式对象 0；另有 PyPI 0.4.0.post2，见 §4 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-TRITON-LANGUAGE | A p1 末页，无 2024 正式 Release；PyPI 本窗无 | 受阻 | 裸 tag 独立待证；只收同期官发时钟，不以目标 commit 替代 |
| SRC-FLASHINFER | B 4 页（100/100/100/91），最终无 next；FlashInfer [v0.2.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0) `2024-12-17T12:59:20Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-NCCL | B 第 1 页 20 条至底仅及 2025；正常窗口同一官方 API 的 8 个具名旧 Release 均 404，旧 NVIDIA 说明档与 PyPI 时钟另账 | 受阻 | 正式对象当前不可得，已非限流，不据此否定发布；需具名同版的同期官方公开时钟 |
| SRC-HF-TRANSFORMERS | B 3 页（100/100/89），最终无 next；Transformers [v4.47.1](https://github.com/huggingface/transformers/releases/tag/v4.47.1) `2024-12-17T15:42:54Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-KSERVE | B 1 页（64 条），无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-RAY | B 2 页（100/39），最终无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-MCP | B 规范 1 页、Python 1 页、TS 3 页，均至末页；MCP TypeScript SDK [1.0.4](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.0.4) `2024-12-17T13:07:10Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-OPENREVIEW | 日级 2 查、2 受阻、3 未触发，沿原 §2/§5 | 受阻 | 缺原具名修订身份/日期；不碰暂停条目 |
| SRC-TENSORRT-LLM | 按 Daily 原触发处置：2 查、1 不触发 | 已检查 | 不重新抓全部版本线 |

## 3. 候选与判断

五个家族已核准，LoCo 的实际写入已通过独立写后复核。不把 Daily 或同家族的小修计入周级候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer 0.2](https://flashinfer.ai/2024/12/16/flashinfer-v02-release.html) | 2024-12-16 | 分配 AOT/JIT 职责，并把算子副作用/形状与图回放元数据显式交给消费者；3+2+2=7 | 深入完成 | 已有覆盖 · `INFER-TENSORRT-LLM` · [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L518) |
| [Transformers v4.47.1](https://github.com/huggingface/transformers/releases/tag/v4.47.1) | 2024-12-17 | `SpeechEncoderDecoder` 把计数交给 decoder kwargs；Trainer 的训练步实际传入该参数；3+2+2=7 | 深入完成 | 已有覆盖 · `TRAIN-DISTRIBUTED-TRAINING` · [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#L89) |
| [vLLM v0.6.5](https://github.com/vllm-project/vllm/releases/tag/v0.6.5) | 2024-12-18 | 按当前有效可复用前缀而非静态命中布尔决定新增 token 预算；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-VLLM` · [Ch50](../../../../books/part-05-inference-system/50-vllm.md#L152) |
| [DeepSpeed v0.16.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.2) | 2024-12-19 | ZeRO++ 的可选 LoCo 分支分层保存压缩误差反馈；该 ZeRO-3 步检测数值溢出时清已有两份缓冲；3+2+2=7 | 深入完成 | 整合 · `TRAIN-DEEPSPEED` · [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#L228)（独立写后通过） |
| [SGLang 0.4.0.post2 分发包](https://pypi.org/project/sglang/0.4.0.post2/#files) | 2024-12-21 | 用等待队列的 token 前缀相似性延后部分请求，不把虚拟匹配当已物化 KV；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-KV-CACHE` · [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L1874) |

## 4. 证据与知识整合

### [FlashInfer 0.2](https://flashinfer.ai/2024/12/16/flashinfer-v02-release.html)

官博 12-16、[v0.2.0 GitHub](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0) 12-17T12:59:20Z 是同族两个事件。官博 JIT 章保少量 AOT，变体通过模板与 functor 首次编译/缓存，冷编译和驻留并不消失；[#554](https://github.com/flashinfer-ai/flashinfer/pull/554.diff) 中 custom op 与 fake op 分开，in-place merge 显式声明被修改的 v/s；[#586](https://github.com/flashinfer-ai/flashinfer/pull/586.diff) 按层绑定 graph mode 的辅助指针数组，不能推出任意长度、布局 plan 或任意 GPU FA3。Ch49 L513–522 已具体处理固定图地址和每轮工作描述，版本事实不改章节。后出论文和 12-23 维护不回填本窗。

### [Transformers v4.47.1](https://github.com/huggingface/transformers/releases/tag/v4.47.1)

GitHub UTC 12-17T15:42:54Z、包 15:42:35.100450Z。[#35121](https://github.com/huggingface/transformers/pull/35121.diff) 在 `SpeechEncoderDecoder` 的模型实现中，把 `num_items_in_batch` 从 encoder kwargs 转交 decoder kwargs；Trainer 的这条 `training_step` 调用实际把该参数传给 `compute_loss`。只证这些确版消费点，不推广到全部 encoder-decoder 模型，也不把参数送达当所有自定义 loss 都正确归一。区别 W45 的跨设备计数，本次是送达。同期 FSDP/ZeRO no_sync 的 Release 摘要不等同该 patch 已证明完整后端矩阵，Whisper MPS 局部修补不另列。Ch36 L89–95 已有计数与消费两层及回退。

### [vLLM v0.6.5](https://github.com/vllm-project/vllm/releases/tag/v0.6.5)

GitHub UTC 12-17 23:10:37、包 12-18 00:02:45.582048，两者北京 12-18。[#10128](https://github.com/vllm-project/vllm/pull/10128.diff) tracker 用已缓存的 contiguous block prefix 估 count；测试含部分缓存、驱逐后的截断和 prefill/已计算状态分开，不拿名义 prefix 当可复用页。不能外推公平性、所有滑窗/多模态组合或服务 SLO。Ch50 已把 prefix cache identity 和真实重算分开，工程实现留报告。

### [DeepSpeed v0.16.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.2)

正式对象 `2024-12-18T17:51:35Z`、PyPI `17:52:34.448889Z` 均北京 12-19。[#6730](https://github.com/deepspeedai/DeepSpeed/pull/6730.diff) 在低位梯度通信的节点内、节点间各使用反馈；残差更新为旧状态和本次量化重建误差的加权和。[确版调用](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.2/deepspeed/runtime/zero/stage3.py#L1385-L1394)要求已有 all-to-all process group 且多节点，配置未设置时走原量化路径；[通信函数](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.2/deepspeed/runtime/comm/coalesced_collectives.py#L90-L151) 保留误差缓冲初始化/重置，并对一维梯度或元素数不能被 `2 * global_world_size` 整除的梯度逐张量回退到 reduce-scatter。这个 [ZeRO-3 步骤](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.2/deepspeed/runtime/zero/stage3.py#L2018-L2053)检测到训练数值溢出才删除已有的节点内、节点间误差缓冲；未溢出但 loss scale 变化时只调整两份已有缓冲的量化 scale。只证 [早出 LoCo](https://arxiv.org/abs/2407.04480v1) 的确版接入，不推 checkpoint 保存、通用收敛或整步提速。[独立 PRE 与作者保存回读](_sources/BOOKS_PROPOSAL.md)。另一条 [#6797](https://github.com/deepspeedai/DeepSpeed/pull/6797.diff) 只是在 `get_num_kv_heads()` 已有值，或不整除且当前 `scatter_idx >= 2` 时选 uneven 路径；不改变并行算法，无独立候选，不推任意 attention 形状。

### [SGLang 0.4.0.post2 分发包](https://pypi.org/project/sglang/0.4.0.post2/#files)

取得 0.4.0.post1 与 post2 两份完整 wheel，SHA-256 匹配 PyPI（`5989da07be33…`、`67c13c603e35…`）。`srt/managers/schedule_policy.py` 的 `calc_priority` 先查真实 prefix cache：真实匹配长度 `<=` 检查阈值才查本轮临时树；临时匹配长度 `>=` 独立降权阈值时，只在 LPM 排序中把请求放到未降权请求之后。临时树存占位值，不增加物理命中长度，也不合并或拒绝请求。方法试图先让代表请求填充缓存，代价是短前缀和同族等待顺序可能变化，未验证吞吐、公平性或其他调度模式。Ch45 已明确队列前缀提示、缓存实际驻留与执行资格必须分开，确版排序策略留报告。包 UTC 12-21T13:16:58.567185Z；本窗无同项目正式 Release 对象。

### 其他具名与复用

[TS SDK 1.0.4](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.0.4) 12-17T13:07:10Z：传递 notification 参数、接入可选 parsed body 是局部 SDK 兼容，不能证明新协议、不同 transport 和部署互通；先作版本事实，不重报 W45。SGLang post2 另有 stop reason 和 logprob 消息结构的重排，不从 IPC 字段变化自动推出新公网契约，不另计家族。Daily 原证据与 Books 不重跑。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理；Books 写后与整周独立复核见 §6。

**本窗终态保留项：** 不用于正面证据、Books 或无遗漏断言。逐日缺件依七份 Daily §5 的原机构、日期和必要材料定点重开，不以当代站点零结果补足。[NCCL 八个具名旧对象](../_sources/RELEASES_B.md#nccl-旧档与受阻)在原 API 恢复且有剩余额度时均返回 404；不是当前限流，也不否定旧 tag、分发或版本发布。只在取得同版正式对象的公开时钟或同期 NVIDIA 可定日一手公告后重开，不重跑清单。Triton 裸 tag 仅接受具名同期官方公开时钟，正式对象或分发包空结果不作反证。混元及明确暂停身份只在用户解禁后定点重开。

## 6. 复核

复核者：主协调（非作者、非写入者）
结论：通过

核 12-16～12-22 七份日报窗口、OpenReview 与 TensorRT-LLM 实际触发及 A/B、PyPI 时钟。独立核 FlashInfer #554 的 mutation/fake、#586 逐层图元数据、Transformers #35121 的确切 SpeechEncoderDecoder 参数和 Trainer 调用、vLLM #10128 的连续已缓存前缀及驱逐反侧；检查两份 SGLang wheel 的 SHA-256 及排序差分，只有 LPM 消费临时降权，未物化的前缀不是已命中。实读并检查 #6797 的 uneven 分支及 TS SDK/IPC 版本不等新契约的排除。实际回读 Ch41 LoCo 正文、完整次级分片与 Checkpoint 两侧及独立末注，确认两级反馈、溢出删除、缩放与逐张量回退，无 checkpoint 或性能承诺，独立写后通过。未运行历史训练；V3 一致性校验通过。
