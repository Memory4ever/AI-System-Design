# W03 首批准入申请

窗口：北京时间 2024-01-14～20。先核七个已验收日的 [来源、实际证据、触发和 Books 回执](DAILY_REUSE.md)，再按共享 [PyPI 周切片](../../_sources/PYPI.md#2024-w03) 收窄发行点。没有再拉全年包索引。以下是作者读核心 release/PR 后送主协调的准入及代表排除；不是独立通过，也不是证据审阅完成。

| 拟收家族 | 原件、日期与需要改变的判断 | 拟最低深度和反侧 |
| --- | --- | --- |
| DeepSpeed v0.13.0 | [官方发布](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.0) `2024-01-19T23:25:35Z` → 北京 01-20，另有包日。已读 [#4966](https://github.com/deepspeedai/DeepSpeed/pull/4966) 核心用途和 patch：标记 leaf 后不为其子模块递归装 ZeRO-3 参数钩子，协调器对该 leaf 的参数递归取集合，不让活跃专家先后决定抓取序列。同家族的 [#4946](https://github.com/deepspeedai/DeepSpeed/pull/4946.diff) 删除 ZeRO-1/2 的 `allreduce_bucket` 开头对 `rank` 的覆盖，待确版判定何时真正走定向 reduce，属于纠错而非新的 collective。 | 深入，拟 3+2+2=7，先限定显式 leaf 的参数抓取合同；不把后续 [#5008](https://github.com/deepspeedai/DeepSpeed/pull/5008) 的反传修正、整个 MoE 训练正确性或少通信/峰值收益回填。不重报已验 FastGen。 |
| Ray 2.9.1 | [官方发布](https://github.com/ray-project/ray/releases/tag/ray-2.9.1) `2024-01-19T00:28:32Z` → 北京 01-19，包首件另见共享表。[#42001](https://github.com/ray-project/ray/pull/42001.diff) 使队列查询期限可调；[#42041](https://github.com/ray-project/ray/pull/42041.diff) 的同一选择回路上为候选副本的 queue-length 查询做有上限的指数退避，错过探测期限的候选不参与本轮。如果网络慢，固定短期限不应将慢响应误判为持续不可用。 | 标准，拟 2+2+2=6。须核初值、上界、推进条件及测试；不把 queue 探测预算当端到端请求过期、容量扩充或 SLO 改善。不采用同版 debugger 等非该命题变更。 |
| SGLang v0.1.5 | [官方发布](https://github.com/sgl-project/sglang/releases/tag/v0.1.5) `2024-01-18T02:40:44Z` → 北京 01-18；[v0.1.3→.5 官方比较](https://api.github.com/repos/sgl-project/sglang/compare/v0.1.3...v0.1.5) 13 commits，[#32](https://github.com/sgl-project/sglang/pull/32.diff) `22ec7bc2` 已见实际 `new_token_estimation_ratio()` 乘 `schedule_conservativeness`。改变的是估算与调度保守度，不是实际 KV 占用或 RadixAttention 首次实现。 | 标准，拟 2+1+2=5。须确证比例如何进入 admission、独立静态内存旋钮、过保守代价与 OOM 回退。0.1.3/.4 包日不推出三次机制；二者精确版本范围另记录，不以 Releases 的 tag 查询 404 当成没有 tag/工件。 |

**代表排除／源限制。**

- **日级已处理：** [FastGen](../../../01/21/README.md#deepspeed-fastgen变长调度的-kv-查询开销) 的当窗官方代码与公开事件已验；v0.13.0 指向同一文章，不重列。异步 Local-SGD 的 01-17 机构标签不代次日 exact v1，[日报](../../../01/19/README.md#异步-local-sgd-v1) 已证 01-18，亦不重列。
- **上线范围与对照不够：** [DeepSpeed #4854](https://github.com/deepspeedai/DeepSpeed/pull/4854.diff) 标题写 sharded loading，该具体入口实际按后缀在 `torch.load(..., map_location='cpu')` 与 `safetensors.torch.load_file` 之间切换并加载 state dict；不凭这段补丁断言逐 TP shard 切片、跨设备零拷贝或峰值改观，不作为独立机制。无关日志、文档、例行 CI 均不送证据审阅。
- **出窗与日期争议：** [Transformers v4.37.0](https://github.com/huggingface/transformers/releases/tag/v4.37.0) 01-22 11:20:12Z 正式发布、同北京日才有包；[vLLM v0.2.7](https://github.com/vllm-project/vllm/releases/tag/v0.2.7) 01-04、[v0.3.0](https://github.com/vllm-project/vllm/releases/tag/v0.3.0) 01-31，不搬到 W03。不拿 Depth Anything 01-19 可见目录标签及员工协作补当窗公开时间，按 [01-20 §5](../../../01/20/README.md#5-缺口与下一步)保留。
- **纯机构事实：** [Sakana AI 01-16 官方融资文](https://sakana.ai/seed-round/)给公司、融资和研究方向，没有实现、对照或架构机制；不倒填后来论文。

## 实际准入回执与新增线索

主协调在这份申请后独立实查并批准三项及上述代表排除：DeepSpeed 3+2+2=7 深入，要求确版递归 fetch、`#4946` 的定向与全组两个分支及后续反向修正边界；Ray 2+2+2=6 标准，核探测期限的封顶公式、候选并发取消、只在未选中时升轮次，不混 sleep/SLO；SGLang 2+1+2=5 标准，核已有预算估计里的乘数、默认 1.0 和实际扣减，不把实现选项说成新的 Radix/KV。此回执在 [作者确版证据](EVIDENCE.md) 之前，不替本周终验。

周机构共享首轮到达后追加：已读 [Mistral 官档和带日目录](https://docs.mistral.ai/resources/release-notes/2024-01-16-token-usage-in-streaming-requests)，拟收其流式末块用量回执，2+2+2=6，限 wire 契约及收到与未收到的区别。Ai2 01-16 官博同 N251 Easy-to-Hard v1，实对[已验机制与评价](../../../01/_sources/daily-20240116/INDEPENDENT_BATCH_20_31.md)，无新实验或机制，不重复候选。SGLang 同族另外核 [01-17 公开博文](https://www.lmsys.org/blog/2024-01-17-sglang/)新增的 Mixtral 对照背景及 0.1.4 wheel 的实际 GPU 分支；不提高 #32 分数、不报新的 RadixAttention 首发。
