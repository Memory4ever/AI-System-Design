# Weekly Research — 2024-W20

**规范：** V3
**窗口：** 2024-05-12 ～ 2024-05-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:58:00+08:00

## 1. 结论

本周三个家族已通过独立复核。SGLang 的活动请求可在 prefill 完成后发布已经计算的 KV 前缀；Ray Data 把启动新任务或 actor 时的资源选项从固定值改为可逐次生成；Transformers 的 GGUF 导入解量化并重建普通权重，不是新增原地量化执行。均已作固定实现对读及 Books owner 比对；只保现有论点和有限历史实例，未写书。

## 2. 来源覆盖

[05-13 至 05-19 七份已验 Daily](../_sources/DAILY_REUSE.md#2024-w20)逐份核实际 §6，对应 05-12 至 05-18，各自然日不重跑；具名的四个 MLSys 及一项 MLCommons 沿用[原触发](../_sources/DAILY_TRIGGERS.md)。周频来源只复用[机构可见目录](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release A](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B](../_sources/RELEASES_B.md#全年-github-release-时钟索引)和[分发账](../_sources/PYPI.md#2024-w20)的实际切片。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 4/7 原日已检查，其余 3 日保留各日原停点 | 受阻 | 按已验 Daily §5 限定的原件与日期恢复 |
| SRC-ANTHROPIC | 5/7 原日已检查，其余 2 日保留各日原停点 | 受阻 | 按已验 Daily §5 限定的原件与日期恢复 |
| SRC-GOOGLE-AI | 1/7 原日已检查，其余 6 日保留各日原停点 | 受阻 | 按已验 Daily §5 限定的原件与日期恢复 |
| SRC-META-AI | 3/7 原日已检查，其余 4 日保留各日原停点 | 受阻 | 按已验 Daily §5 限定的原件与日期恢复 |
| SRC-QWEN | 7/7 原日已检查 | 已检查 | 限实际入口，不重抓 |
| SRC-DEEPSEEK | 5/7 原日已检查，其余 2 日保留各日原停点 | 受阻 | 按已验 Daily §5 限定的原件与日期恢复 |
| SRC-MOONSHOT | 3/7 原日已检查，其余 4 日保留各日原停点 | 受阻 | 按已验 Daily §5 限定的原件与日期恢复 |
| SRC-TENCENT-HUNYUAN | 7/7 延续暂停，不访问 | 受阻 | 仅用户授权重开 |
| SRC-ZAI | 1/7 原日已检查，其余 6 日保留各日原停点 | 受阻 | 按已验 Daily §5 限定的原件与日期恢复 |
| SRC-BYTEDANCE-SEED | 0/7 原日已检查，其余 7 日保留各日原停点 | 受阻 | 按已验 Daily §5 限定的原件与日期恢复 |
| SRC-BAIDU-ERNIE | 3/7 原日已检查，其余 4 日保留各日原停点 | 受阻 | 按已验 Daily §5 限定的原件与日期恢复 |
| SRC-MINIMAX | 0/7 原日已检查，其余 7 日保留各日原停点 | 受阻 | 按已验 Daily §5 限定的原件与日期恢复 |
| SRC-ARXIV | 7/7 原日已检查 | 已检查 | 限实际入口，不重抓 |
| SRC-XIAOMI-MIMO | 公开项目线晚于本窗 | 不适用 | 限此项目 |
| SRC-MISTRAL | 官方 News 与 Release Notes 显示 04-17、05-22 邻近具名项 | 已检查 | 限已查官档 |
| SRC-AI2 | Research 页到 2023 年底及 Papers 主题截面 | 已检查 | 年度归档／索引不替确日 |
| SRC-BLACK-FOREST-LABS | 该公开线于 08-01 启动 | 不适用 | 限该项目发布线 |
| SRC-PHYSICAL-INTELLIGENCE | 可见 Research 最早 10-31 | 受阻 | 同期官方目录或当周具名原件 |
| SRC-WORLD-LABS | 最早可见机构技术原型 12-02 | 受阻 | 更早同期机构原件 |
| SRC-SSI | 官网使命和 09-04 条目，未取早期技术档 | 受阻 | 具名同窗技术原件，限安全范围 |
| SRC-REFLECTION-AI | 可见 Blog 最早到 2025-08-09 | 受阻 | 同期官方档 |
| SRC-AMI-LABS | 官方公开启动 2026-03-10 | 不适用 | 限此项目 |
| SRC-THINKING-MACHINES | Connectionism 与 News 最早为 2025 | 受阻 | 同窗官方公开材料 |
| SRC-PRIME-INTELLECT | 官方 Blog 05 月夹在 04-23 与 07-01 可见条目之间 | 已检查 | 限可见项目与日期 |
| SRC-SAKANA-AI | 博客英日去重；04-22 与 06-13 为相邻的具名技术线索 | 已检查 | 限来源账实际截面 |
| SRC-RECURSIVE | 正式公开线始于 2026 | 不适用 | 不以前身替代 |
| SRC-MIND-LAB | 该研究线原始介绍为 2025-12-01 | 不适用 | 不查母机构历史 |
| SRC-SAND-AI | 官方 Research 可见始于 2025-04-21 | 受阻 | 同期可定日官方研究原件 |
| SRC-EVERMIND | 博客可见最早到 2025-11-18 | 受阻 | 同机构同期研究原件 |
| SRC-METR | 已查目录 02-29 前后夹界及后续 2024 普通评估原件 | 已检查 | 只采普通评估；范围外材料不打开 |
| SRC-PYTORCH | A 实取正式对象本窗无；PyPI 本窗无首件 | 已检查 | 限此两类事件 |
| SRC-MEGATRON-LM | A 本窗正式对象无；PyPI 无首件 | 已检查 | 不代主线 |
| SRC-DEEPSPEED | A 本窗正式对象无；PyPI 无首件 | 已检查 | 不代主线 |
| SRC-VERL | A 列表触底 11-01 v0.1rc | 已检查 | 限已见正式对象 |
| SRC-VLLM | A 05-05 v0.4.2 与 06-01 v0.4.3 夹住本窗；PyPI 本窗无首件 | 已检查 | 不引后版到此窗 |
| SRC-SGLANG | 05-14 v0.1.16 为唯一 A 正式项；PyPI 05-13 先有 0.1.15 | 已检查 | 两个版本与时钟分别记录 |
| SRC-TRITON-LANGUAGE | 旧 GitHub 正式目录不及本窗；PyPI 无本窗首件 | 受阻 | 需要同期正式原件 |
| SRC-FLASHINFER | B 正式对象切片包含相邻旧项与后续 06 月，W20 无正式对象 | 已检查 | 限正式目录 |
| SRC-NCCL | B 恢复后旧具名 Release 对象 404；PyPI 无本窗首件 | 受阻 | 只待具名同版的同期正式时钟 |
| SRC-HF-TRANSFORMERS | B 正式 v4.41.0 和 PyPI 首件均 05-18 | 已检查 | GGUF 与集成模型分开 |
| SRC-KSERVE | B 05-07 v0.13.0-rc0 和 05-21 v0.13.0-rc1 夹住本窗，W20 无对象 | 已检查 | 限正式目录 |
| SRC-RAY | B 正式 ray-2.22.0 与 PyPI 05-15 | 已检查 | 不把 Ray Data 的任务参数理解为 cluster quota |
| SRC-MCP | 正式协议与 Python SDK 都晚于本窗 | 不适用 | 不否定更早工具接口 |
| SRC-MLCOMMONS | 复用 [05-16 Daily](../../05/16/README.md#2-来源覆盖)具名记录 | 已检查 | 不另抓全站 |
| SRC-MLSYS | 复用 [四份日级触发](../_sources/DAILY_TRIGGERS.md)的会议切片 | 已检查 | 会期不挪论文首公开 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang v0.1.16](https://github.com/sgl-project/sglang/releases/tag/v0.1.16) | 2024-05-14 | prefill 后登记可共享前缀，同时保在途请求的引用和物理索引；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51 RadixAttention](../../../../books/part-05-inference-system/51-sglang.md#radixattention-的直觉)的树索引、引用和 KV ownership |
| [Ray 2.22.0](https://github.com/ray-project/ray/releases/tag/ray-2.22.0) | 2024-05-15 | Ray Data map 可在提交 task 或启动 actor 前刷新资源声明；2+2+1=5 | 标准完成 | 仅报告：Ch27 的生产／执行／消费分责不变，未证独立通用调度策略 |
| [Transformers v4.41.0](https://github.com/huggingface/transformers/releases/tag/v4.41.0) | 2024-05-18 | GGUF 导入中分开元数据与张量解量化，以及 PyTorch 执行表示；2+2+2=6 | 标准完成 | 仅报告：Ch59 的制品及转换身份仍适用，Ch49 的格式与执行支持仍须分别核 |

## 4. 证据与知识整合

### [SGLang v0.1.16](https://github.com/sgl-project/sglang/releases/tag/v0.1.16)

GitHub `05-14T00:36:05Z` 和 PyPI `05-14T00:30:44.335148Z` 同为北京 05-14；05-13 的 0.1.15 是本窗基线，不重复打分。[固定旧版](https://github.com/sgl-project/sglang/blob/v0.1.15/python/sglang/srt/managers/router/model_rpc.py)没有 `cache_filled_batch`；[#418 与 v0.1.16](https://github.com/sgl-project/sglang/blob/v0.1.16/python/sglang/srt/managers/router/model_rpc.py#L205-L217)先做 fill 再对仍在批中的请求登记。[登记调用](https://github.com/sgl-project/sglang/blob/v0.1.16/python/sglang/srt/managers/router/model_rpc.py#L488-L498)不把末尾尚无 KV 的 token 放入 key，不释放仍在用的 request slot。[RadixCache](https://github.com/sgl-project/sglang/blob/v0.1.16/python/sglang/srt/managers/router/radix_cache.py#L67-L93)插入后对重复的物理段减引用，重建索引并从旧末节点换锁到新节点；请求仍在执行，不等于只能等整条结束后才公开其有效前缀。反侧是物理 KV 尚未存在的最后 token，或旧路径被其他请求持有时，逻辑 key 不能审批读/回收。[#364](https://github.com/sgl-project/sglang/pull/364.diff)另维护可驱逐大小计数，不把 metadata 记账当成实际腾显存。已覆盖 Ch51 的复用身份和共同更新职责，不重复 Books；未做多请求速度、锁竞态或命中率实测。0.1.14 已见加载 Marlin 的入口，不随 0.1.16 Release 标题重报。

### [Ray 2.22.0](https://github.com/ray-project/ray/releases/tag/ray-2.22.0)

GitHub `05-14T23:39:54Z` 和 PyPI `05-14T23:39:50.227685Z` 都落北京 05-15。原 [#45143](https://github.com/ray-project/ray/pull/45143.diff)及[确版 task map](https://github.com/ray-project/ray/blob/ray-2.22.0/python/ray/data/_internal/execution/operators/task_pool_map_operator.py#L68-L86)在提交前取运行时参数；[合成规则](https://github.com/ray-project/ray/blob/ray-2.22.0/python/ray/data/_internal/execution/operators/map_operator.py#L235-L268)把用户回调覆盖静态键，然后才补缺省 scheduling strategy，特定 actor locality factory 仍在最后。与此不同，[actor 路径](https://github.com/ray-project/ray/blob/ray-2.22.0/python/ray/data/_internal/execution/operators/actor_pool_map_operator.py#L146-L157)是在创建新 worker 时刷新 class 的 remote args；不重配已有 actor，也不在每次 `actor.submit` 重做 actor 资源声明。不以此承诺资源预留、放置一定成功或并发／吞吐改善。Ch27 的流水线分责不被修改，故仅报告。

独立子差额 [#45188](https://github.com/ray-project/ray/pull/45188.diff)在复制每个 Dataset 的执行选项后，仅当资源限制等于默认值，才把训练 CPU/GPU 加入 Data 的排除量；显式改了限制就不自动加，也没清空调用方本来填写的排除量。它改的是 Data 和训练的预算记账，不是集群层隔离或任务自动迁移。[#45083](https://github.com/ray-project/ray/pull/45083.diff)把所改 LightGBM/XGBoost callback 的 checkpoint 保存限 rank 0（未设置 rank 的本地回调也允许），其余 rank 的 checkpoint 为空，不等于集体提交、分布式可恢复或其它回调都改变。两条限版本报告，不另写 Ch27/35。

### [Transformers v4.41.0](https://github.com/huggingface/transformers/releases/tag/v4.41.0)

正式对象 `05-17T16:28:45Z`、PyPI `05-17T16:28:24.727617Z` 均为北京 05-18。[#30391](https://github.com/huggingface/transformers/pull/30391.diff)添加独立 `gguf_file` 路径，配置读取不必解张量；[确版实现](https://github.com/huggingface/transformers/blob/v4.41.0/src/transformers/modeling_gguf_pytorch_utils.py#L115-L160)映射模型与张量键，按某些权重类型解量化；Llama 的 Q/K 另按该分支转置/重排，再复制进普通 Torch tensor。反侧是文件压缩不等运行时权重仍压缩，也不等所有 GGUF 量化/模型组合可读或重新导出无损。同版 [#30806](https://github.com/huggingface/transformers/pull/30806.diff)是已加载的 bitsandbytes 模型经量化器重建普通线性层的独立接口，不由 GGUF 读取链执行，也不能重建量化前丢失的信息；只保配置支持范围。沿用 Ch59 制品、转换及可执行身份的区别，Ch49 不改量化 kernel owner。发布中列出的模型集成不拿来改作者原件的归属；本条未安装、更未运行或转存验证。

[#29637 HQQ](https://github.com/huggingface/transformers/pull/29637.diff)与 [#30262 EETQ](https://github.com/huggingface/transformers/pull/30262.diff)都有各自依赖、设备适配和线性层替换，特定模块可排除；HQQ 的加载与序列化职责、EETQ 的 CUDA/预量化装载条件属可验证的集成边界，不是由 GGUF 或 bitsandbytes 自动继承。它们作为同发行的外部量化器接入记录，不单立算法、不追加 kernel 性能和质量承诺。

**复用与排除：** [05-15 Daily](../../05/15/README.md#4-证据与知识整合)已处置 GPT-4o 当期原件、Aladdin 及 Unified Sequence Parallelism 的证据；不另打分。[05-14 Daily](../../05/14/README.md#4-证据与知识整合)的 QServe 勘误保原日期和局部公式范围，不与 HF GGUF 解码实现合并。发布页其它模型名称不当本周原创机制；风险或超出实际选题的功能不取实现。

## 5. 缺口与下一步

**本窗可执行事项：** 三个确版家族及重要修订已处理，详见 §6。

**本窗终态保留项：** NCCL/Triton 正式旧对象、机构及日级档案按 §2 的原范围保留，不作否定公开的证据。只在拿到具名同期原件或日报记明的替代材料后定点重开。混元仍需明确恢复授权。 上述不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 05-13～05-19 七份日报、MLSys 和 MLCommons 实际触发、正式 A/B 与 PyPI。实读 SGLang 确版 fill 后发布已物化 prefix、未算末 token 和锁迁移；Ray #45143/#45188 的 task/actor 参数、默认预算、#45083 的 rank0 或无 rank 的保存范围；HF GGUF 非纯压缩执行、bitsandbytes 副路径。定点检查 HQQ/EETQ 修改具体加载资格、依赖及 Linear 接入而非重造算法；抽检 GPT-4o、Unified Sequence Parallelism 与 QServe 由原日报处置。已核 Books owner，无写入；V3 一致性校验通过；未运行历史环境。
