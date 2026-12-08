# W09 独立终验与实际 Books POST

复核者：本次独立 Codex（非 W09 作者、非 Ch45／Ch47 写入者）。日期：2026-12-08，北京时间。以下是读回已落盘的文本和原件，不是第二次 PRE，也不是运行复现。

## 窗口、来源和代表排除

- [实际 W09](../README.md) 汇编日 03-02；目标来源窗 02-23～03-01。亲核 [02-24 至 03-02 的七份 Daily](DAILY_REUSE.md) 文件名、标题、各自单日窗口、`完成` 和 §6 非作者 `通过`，核证据、已有 Books/POST 的指向，不把日级候选相加，也未重抓日源全组。`2040758` 旧稿首尾为 02-24～03-02，隔离旧审阅和计数。DeepSeek Day 0 只是预告；Day 1–6 的原日、实现/资料及已审限制复用，未重复认领。
- 逐行读 [周源与触发](WEEKLY_DISCOVERY.md) 的主题、实际入口、分页/明确版本停止点和原件限制。抽查制度边界： [FAST’25 技术日程](https://www.usenix.org/conference/fast25/technical-sessions)从 02-25 开始，四个具名出版页的 `article:published_time` 均为 `2025-02-25T00:00:00-08:00`，同时注明 proceedings 到活动开始向公众开放；收出版日，不猜精确上架时刻。不把 FAST 全集纳为队列。代表目录核 [Ai2 近窗页](https://allenai.org/research?o=81)、[π Hi Robot](https://www.pi.website/research/hirobot) 的已审复用，以及 [NCCL 2.26.2](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-26-2.html) 近邻期限约束，未独立遍历每个目录的所有页或非索引材料。
- 代表排除：重看 [METR 作者说明](https://metr.org/blog/2025-02-27-gpt-4-5-evals/)与 [System Card §3.4 / Fig. 1](https://cdn.openai.com/gpt-4-5-system-card-2272025.pdf#page=7)，是同一次早期 checkpoint、同一 o1-oriented scaffold 的时长评估，不是新实验。LeapGNN 更名和三项同核对照按 [作者旧版逐节记录](EVIDENCE.md#fast25camera-ready-与窗前版本逐篇对读)复用；02-25 TAID 英文整理与同一 v3/v4、[Sakana 纠错](https://sakana.ai/ai-cuda-engineer-post-mortem/) 所指初稿的测量不能当正面证据或按 03-03 回填，不使用任何规避/复现细节。普通 cache/storage 标题、keynote、IR/RAG 近义扩展不能替代机制筛选；抽查这些层，不把代表排除抽查写成全量。
- 外部例外按 [具体条件](DAILY_REUSE.md#具名缺口的周级定点对读)保留：COMET 的 Seed 著录早于已审可读正文，不重开 Ch36 或变更其 Daily 日期；SeTok、Probe Pruning、CLIP 频率、X-NeMo、Moonlight 次要制品、DiffuSearch、FlexPrefill、TC-MoE 等各自需要同版/同期的指定原件。一些历史目录短缺和访问限制不当作零命中。TensorRT-LLM 只有 PyPI stub 和 NVIDIA 同名 wheel 的有界证据，缺关键的同期 build→变更映射，不采后来的 stable 反推，不下载整件。沿用暂停、不访问混元或已指定不可隔离/暂停的家族；未用 Catchup。不要求重新处理各份已验收日报。

## 八项读回

| 家族 | 实际核对及接受边界 |
| --- | --- |
| FlashInfer 0.2.2 / post1 | 直接读取两 release 页首个 UTC `datetime`：`02-23T22:28:46Z`、`02-27T06:00:02Z`，北京 02-24、02-27；确认包记录不是该字段。确版 [scheduler L1134–1159](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.2/include/flashinfer/attention/scheduler.cuh#L1134-L1159)、[测试 L427–446](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.2/tests/test_deepseek_mla.py#L427-L446)和 [post1 合并 L620–654](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.2.post1/include/flashinfer/attention/mla.cuh#L620-L654)支持零跨度、不跳向量对照、单跳空输入 LSE，及 CTA 合并、`DTypeO partial_o`/`float partial_lse` 分开；[#887](https://github.com/flashinfer-ai/flashinfer/pull/887.patch)、[#898](https://github.com/flashinfer-ai/flashinfer/pull/898.patch)、[#900](https://github.com/flashinfer-ai/flashinfer/pull/900.patch)是不同改动，不将 #868 推广到其他后端或到 DeepSeek 的独立 FlashMLA 项目。 |
| JAX 0.5.1 | release UTC `02-24T21:03:58Z` → 北京 02-25。再核 [旧 ArrayImpl](https://github.com/jax-ml/jax/blob/jax-v0.5.0/jax/_src/array.py#L1030-L1038)、[新转换与 NamedSharding](https://github.com/jax-ml/jax/blob/jax-v0.5.1/jax/_src/core.py#L1497-L1529)及 [新 hash/eq](https://github.com/jax-ml/jax/blob/jax-v0.5.1/jax/_src/core.py#L1836-L1877)，两版 `pjit` 原有 `in_avals` 位置保留。确版支持默认追踪身份而非新硬件布局，不把现代 CHANGELOG 或旧 lowering 回归说成重编译实测。Gloo 只核条件默认变化，不挂第二候选。 |
| IMPRESS FAST’25 | [确版 Fig. 9/11、§4.3 和 §6.2](https://www.usenix.org/system/files/fast25-chen-weijian-impress.pdf#page=8)支持少数探测头 + 当前 query、平均集合重合度决定读集共享；探测不足时，为确定逐头读集可读各头候选 Key，但最终注意力仍消费选中的 K/V，不是 dense fallback。PIQA 25% 保留、阈值 1→0、加载 Key 约原 1/4、79.1%→77.5% 为阈值与质量反侧；RTE 的 2.95/3.90/5.90 秒为特定 p99、OPT-30B 和作者基线，非同长度跨模型或生产保证。 |
| GeminiFS FAST’25 | [确版](https://www.usenix.org/system/files/fast25-qiu.pdf#page=7) 读回 host 文件管理、独立 I/O 队列、GPU 读路径与不承诺 POSIX crash consistency；Fig. 6 的关闭 cache 和比较对象边界、Fig. 11 的短三步及 `GPT2-124M`/1.5B 原文矛盾保留。实际 [Ch57](../../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md#control-planedata-plane-与-evidence-plane)已有普通元数据入口和独立专用数据路径及分项验收，不需重复书写。 |
| Mooncake FAST’25 重要修订 | 实读 [窗前 v3 的 10P+10D／20 vLLM](https://arxiv.org/html/2407.00079v3#S8.SS1.SSS3)与 [FAST §5.3.2 / Fig. 10](https://www.usenix.org/system/files/fast25-qin.pdf#page=12)：后者另用十个 prefill 节点、每节点 3M、输出固定 1、本地已能按前缀选路，对照跨节点访问与主动迁移。命中和平均 prefill GPU 计算时间不等于交付延迟；§5.4.2/Fig.13 是另一组不同带宽条件，可作反侧不能拼成同试验。只计本窗修订，不重计机制首发。 |
| FusionANNS FAST’25 重要修订 | [旧 v1 原性能对照](https://arxiv.org/html/2409.16576v1#S6)已用 SPANN、DiskANN、RUMMY；[FAST §5.1/Fig.9](https://www.usenix.org/system/files/fast25-tian-bing.pdf#page=10)增 SPANN-GPU 与 DiskANN-GPU，仅 GPU 加速距离计算，在 Recall@10=90% 及指定并发时延相对约束下反落后各自 native。它支持把数据移动纳入比较，不隔离 PCIe 因果、不证明 reader/RAG 净收益。只计新增对照。 |
| Anthropic 层次摘要 | [作者原件 Fig. 3](https://alignment.anthropic.com/2025/summarization-for-monitoring/) 有 02-27 日期级字段，监控中的交互摘要评审分别为 96% 准确、98% 完整，均为作者样本的 `Mostly` 及以上，不能搬到高层总结、独立安全检出率或授权。[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#验证没有遗漏必须先建立应出现事实的-inventory)实际有已有事实支持与应出现事实清单的独立分母。只验非操作性防御主张。 |
| Ray 2.43.0 | release UTC `02-27T19:57:08Z` → 北京 02-28；[确版 Batch](https://github.com/ray-project/ray/blob/ray-2.43.0/python/ray/data/llm.py#L159-L238)明确 HTTP/自持 vLLM 两种 processor，[同发行官方说明](https://github.com/ray-project/ray/releases/tag/ray-2.43.0)明确 `VLLMService` 和 `LLMRouter` 各自角色及 α 范围。存档版长文当前浏览通道不可读，以同版本官方 release 与 tag 直接支持原命题，不用现行架构倒填。无跨面共享 KV 或兼容/性能保证。 |

## 实际写后复核

| 位置 | 实际状态、不变量和结论 |
| --- | --- |
| [Ch45 Eviction 与 Offload](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload) `SF-2025-USENIX-IMPRESS` | **POST 通过。** 读回正文 L1659、末注 L2390、前面的离线近似索引段及后面的 CPU 冷端聚合段。现文清楚区分在线 probe、逐头稀疏回退、完整读取和重算，保留 PIQA 反侧、额外探测与等待成本；不把 SSD 有完整副本等同本次全读或承诺 SLO。两肩机制完整，引用回到 W09 §4；未复现。 |
| [Ch47 分页状态如何交给其它算子](../../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) `SF-2025-FLASHINFER-868` | **POST 通过。** 读回正文 L249、末注 L312、前面的分段 softmax 公式及后面的共享加载/私有统计段。没有合法 KV 的 query 仍需输出；零跨度计划不制造 token，确版测试比较 `o` 但跳过零长 LSE 对照。文字没有替其他 backend 或全空统计签数值协议，不与相邻共享加载混为一谈。未运行 GPU 回归。 |

结论：八项影响本周的事件证据与处置、两项已有覆盖、实际两处 POST、来源边界和代表排除均在本次核对范围内通过。可关闭的 §5 工作已完成，外部终态保留条件不变；没有编辑任何 Books 或 Daily。本回执替代作者草稿里“待独立终验”的待办，不把它倒填为作者 PRE。
