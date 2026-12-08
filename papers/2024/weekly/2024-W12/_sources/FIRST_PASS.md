# W12 定点差额与首批准入准备

北京时间 2024-03-17～03-23，汇编日 03-24。[七份已验 Daily](../../_sources/DAILY_REUSE.md#2024-w12)可复用。这里不是独立审核回执或空候选声明；正式记录须联系本周触发、其余到期周频来源及既有 Books。

## Sakana：模型参数混合和固定层路径

- [作者当期官博](https://sakana.ai/evolutionary-model-merge/)显示 03-21（HTML 日期控件写 00:00 JST，只作作者日签，不能认证真实可访问时刻）；文首 2025-01-28 更新不作为 2024 技术依据。固定 [论文 v1](https://arxiv.org/html/2403.13187v1#S3) 与 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2403.13187)分别核版本与时间：v1 提交 03-19T22:56:53Z，v1 更新 03-21T00:13:58Z，登记 03-21T02:02:36Z；北京时刻两者均为 03-21。提交在美东常规截止后，首公告组合指向北京 03-21；登记只是佐证，不当公告时分秒。W12 归属兼容官博/论文同周。七份日报定点核精确 ID、Sakana 和题名未见同家族入表；不改已验日报。
- 拟 `3+2+2=7` 深入。固定 v1 §3.1 在共同网络架构上，用每层的 TIES/DARE 参数搜索改变保留与混合权重；§3.2 保持块参数，按预算选本任务的**静态**串行 layer 路径。实际候选从按顺序列出并重复的块中选保留项，不接受任意排列；层间过渡还可带经搜索的 (W_{ij}) 缩放，以缓解不同父模型间 activation 分布的差异。这个缩放不改块内权重，不是每 token 在线路由、不是 MoE，不能连接任意不同 residual width。§3.3 把两个空间结合，但不说明每个任务都会改善。
- v1 §4.1 日文数学三个父模型同起于 Mistral-7B-v0.1。PS 搜索为 1,000 次 trial；DFS 的两路父模型、首尾层和 tokenizer／输入输出 embedding 加了固定约束，使用 100 代、每代种群 128。优化数据与 MGSM-JA 测试分开，但取最后一个数值和日语识别的计分约束仍限制结果，不能将“无需重新训练父模型”等同“没有计算与评价成本”，也不能从同基座窄任务外推异构任意合并。Ch59 已有贡献集、recipe、artifact identity、行为回归和可执行架构；此处可能长期增量只限冻结块的静态执行路径与缩放需一起留痕，待独立判断是否已由现有架构身份覆盖。
- Ai2 [RewardBench 原件](https://allenai.org/blog/rewardbench-the-first-benchmark-leaderboard-for-reward-models-used-in-rlhf-1d4d7d04a90b)与 [03-22 日报实际 v1](../../../03/22/README.md#rewardbench)已处置，同核官博与精确论文时钟不能当两条周级候选；仅可作为评价预算与合并质量的证据界线。

## Megatron Core：分发、正式发布与机制不是同一事件

03-23 北京有 [core_v0.5.0 官方 Release](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.5.0)，原 UTC 03-22T16:44:29Z，[原精确 token dispatcher](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.5.0/megatron/core/transformer/moe/token_dispatcher.py)确有本地专家重排、histogram/分段计数和反路径 reduce-scatter。周频合并前与 [W09 的 02-26 同号分发](../../2024-W09/README.md#megatron-core-050-分发包)对照：发行说明列 EP 组合、Top-K 与 GroupedGEMM 不证明它们在三月首次实现。若两次实际代码与应用条件无新的差额，三月只记正式交付时钟，不复用同号另列候选或推性能。

## 同窗两个工程差额

- **[Transformers v4.39.0](https://github.com/huggingface/transformers/releases/tag/v4.39.0)，北京 03-21。** [#29753](https://github.com/huggingface/transformers/pull/29753.diff) 的因果遮罩回归和精确 [Llama v4.39.0 L1068–1077](https://github.com/huggingface/transformers/blob/v4.39.0/src/transformers/models/llama/modeling_llama.py#L1068-L1077)表明：把 query row 和 key target 时钟按真正的 `cache_position` 表达，静态缓存目标长度仍按配置，动态路径按输入 mask 长度或当前进度；此范围不再先扩大一个模型级固定三角矩阵。v4.39.1 同位置仍同一逻辑，须定点核同版本其他实质差额后再决定是否并入。仅在固定 Llama 路径比较，内存/性能要验工作负载；不等静态 K/V 本身首次公开或兼容所有编译流程。拟 2+2+2=6，兼容性受影响深入。
- **[Ray 2.10.0](https://github.com/ray-project/ray/releases/tag/ray-2.10.0)，北京 03-22。** [固定 router L87–116](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/serve/_private/router.py#L87-L116)在单 Router 的待分配队列计数达阈值时显式返回 BackPressureError；默认无限的原路径仍可保留，排队计数通过 try/finally 跟踪，而非 replica 的在跑并发。自动扩缩容默认设置和下个发布会改变的默认值要分开，不同进程/handle 不得合并成一个全局上限。另有 Ray Train 产物 staging 的发布线索，需确版证明后再决定是否收，不用说明盖全机制。拟 2+2+2=6 标准。

## 续做

[周频机构与 03 月具名原件](../../_sources/INSTITUTIONS.md#13-月先交付的具名入口)、[Release B 固定对象](../../_sources/RELEASES_B.md#2024-03)、[PyPI](../../_sources/PYPI.md#2024-w12)已路由。A 的[原 API 实取](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)本窗只有 Megatron Core `core_v0.5.0`；0.1.14 为 SGLang 分发而非 A 正式对象。

- **[SGLang v0.1.14](https://pypi.org/pypi/sglang/0.1.14/json)**：首件 03-22T20:44:04.872030Z，即北京 03-23。对读 0.1.13 与 0.1.14 的官方 wheel（后者 SHA-256 `6fda7a728b4386c476fd6596935e8f29bb116de8bb11937ee6389b01eb04ea86`）。Python 差异含 Anthropic completions→messages 适配、Outlines 不同版本的 Tokenizer 包装，及 `model_runner.py` 对 vLLM `MarlinConfig` 接入；后者是加载/量化配置的消费适配，未改内核数值机制。`server.py` 多四个可传开关，与已存在的 runtime 分支名一致，不代表新引入 radix cache、FlashInfer 或 jump-forward 原理。作为兼容/接入差额提请独立校准，不临时加分或写 Books。
- **[Transformers 4.39.1](https://github.com/huggingface/transformers/releases/tag/v4.39.1)** 正式对象 03-22 17:01 UTC（北京 03-23）。[#29389 原差分](https://github.com/huggingface/transformers/pull/29389.diff) 实际使 LLaVA 合并后的 padding embedding 清零，以保后续 KV 填充路径判断；解码处构造 past slots，再拼当次输入对应的掩码后缀，不颠倒两段顺序。还兼容 setter，并影响 LLaVA-Next/VIP-LLaVA 的相关固定模型路径。它是影响 padding/缓存组合的同周重要反例，但不代 Llama、各后端、多模态或任意 zero 值判定。[#29806](https://github.com/huggingface/transformers/pull/29806) 是 Cohere/Gemma 清理，SuperPoint 为 doctest。待核能否限为同一发布家族的反侧。
- **[Ray 2.10.0](https://github.com/ray-project/ray/releases/tag/ray-2.10.0#ray-train)** 的 Train/Tune 具名 `#43369/#43403/#43689` 将 [driver staging 与 worker working directory](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/train/_internal/storage.py#L640-L683) 分开；[确版同步 API](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/train/_internal/storage.py#L544-L587) 按 `sync_artifacts` 选择 worker working directory（关闭或目录空不发），checkpoint 由独立的源/目的文件系统复制入口处理。旧 [2.9.3](https://github.com/ray-project/ray/blob/ray-2.9.3/python/ray/train/_internal/storage.py#L572-L604) 使用 `trial_local_path`；反例是本地可写位置不自动等于可恢复的持久位置，强制异常或 checkpoint 原子提交没有在本路径验证。提请非作者对 Ray 同版本的另一机制/Books owner 判断，不以 Serve 的审阅结果代签。
