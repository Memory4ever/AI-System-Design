# Weekly Research — 2025-W03

**规范：** V3
**窗口：** 2025-01-12 ～ 2025-01-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T09:49:20+08:00

## 1. 结论

本周新增两个发行家族，均完成定点深入审阅与独立复核。**JAX 0.5.0** 将可自动分片的 Threefry 实现设为默认，原 seed 和 key 不足以保证升级后生成旧序列；Ch35 已有相应复现合同。**SGLang 0.4.1.post6** 把 token 接口、KV 精度及共享显存交接的变更带进一个版本。只将「引擎再次可用不等于旧请求续跑」的具体边界整合到 Ch51，运行结果与泛化不靠版本发布签字。

周窗由 01-19（周日）汇编。逐份核对了 [01-13 至 01-19 七份 Daily](./_sources/DISCOVERY.md#日级复用与旧稿隔离) 对源日 01-12～01-18 的覆盖、原始记录、证据、Books 和独立结论。下文综合其已处理事件，不相加候选数，也不重列。Git 旧稿的 01-13～01-19 窗口、评分和完成标签不继承。Transformer² 官文不是第二份研究；精确论文公开日、FAST 作者版的日期和若干历史入口仍有限制，见 §5。

## 2. 来源覆盖

[发现原件](./_sources/DISCOVERY.md)保存逐日日报路径、周源入口/停止位置、发行字段和筛选样本；[恢复记录](./_sources/RECOVERY.md)保存具名日期、保留项和 Books 协调位置。表内日级结果是七天并集的实际可复用范围，非新扫描；相邻目录夹窗不是全站无遗漏保证。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Daily §2 的 Research 与产品记录；定点限 01-16～18 查研究原件。Tasks/Canvas/个性化不构成已披露模型机制。 | 受阻 | 当期 Research 切片未恢复；产品日志不替代。 |
| SRC-ANTHROPIC | Daily 的 Research 与 Alignment 日期段；01-13 ISO 管理体系公告不作模型证据，01-21 对齐正文在窗外。 | 受阻 | 01-16～18 其他 Research 栏目原档未恢复。 |
| SRC-GOOGLE-AI | 日级 DeepMind 刊物页 01-08→17→22、Google Research 01 月博客及机构题域；Mind Evolution 馆藏日期与实际正文分开。 | 受阻 | Publications 日档及具名 Physics-IQ 等日期；停查家族不计覆盖。 |
| SRC-META-AI | 复用 Meta/FAIR 论文和 Blog 日期段，限官方域补缺；应用案例不另计机制。 | 受阻 | FAIR 当期 Publications 片段未恢复。 |
| SRC-QWEN | 复用博客页 4–5，Qwen2.5-Math-PRM 官文 01-14 与 same-family 论文合并，01-21 MoE 窗外。 | 已检查 | 无。 |
| SRC-DEEPSEEK | 官方日志 V3→R1 的实际片段、01-15 App 公告；新客户端不是模型机制变化。 | 已检查 | 无。 |
| SRC-MOONSHOT | 平台 changelog 01-13 vision preview、研究博客与仓库日级原件；k1.5 正文 01-20。 | 已检查 | 无。 |
| SRC-TENCENT-HUNYUAN | 整源沿用授权隔离，未访问、不走替代入口。 | 受阻 | 仅明确恢复授权才重开；不是零命中。 |
| SRC-ZAI | 日报 Research/发布说明/项目小切片，限目标日官方域查 GLM 与 Agent；ComplexFuncBench 论文 01-20 与代码公开问题分开。 | 受阻 | 当期 Research 切片与 ComplexFuncBench 历史工件公开记录。 |
| SRC-BYTEDANCE-SEED | 日报历史目录和 APT、Tarsier2、VideoWorld 定点；本周复取 2025 正序博客前两条跨窗，论文 API 200 空壳。 | 受阻 | 01-18 论文切片、VideoWorld 论文或工件日期待定。 |
| SRC-BAIDU-ERNIE | 复用中文研究页、仓库及 01-13/16 千帆日期记录；定点官方域查询历史技术稿。 | 受阻 | 千帆 SDK/API 日志不能替代 ERNIE 同期技术档。 |
| SRC-XIAOMI-MIMO | 日级首作时间线和 MiMo 初代项目均从 2025 春季开始。 | 不适用 | 无。 |
| SRC-MINIMAX | 复用 01-12 I2V 产品与 01-15 MiniMax-01 发布及 exact-v1 原件。 | 受阻 | 01-17～18 Agent 专栏无法还原；不影响已审基础模型。 |
| SRC-ARXIV | 复用七份 Daily 的 12 类主题范围、实际停止位置、联合日期和独立验收；仅追加具名 DOI 与旧 cs/new 切片恢复。 | 受阻 | 不能恢复周内完整历史日档；具体未确认首发日及早稿见 §5。 |
| SRC-MISTRAL | News 模型切片与版本日志跨 01-13→01-28；读 Codestral 25.01 原公告与评价。 | 已检查 | 只作版本背景；没有可归因的架构或速度证据。 |
| SRC-AI2 | Papers 首层、OLMo/Tülu 原记录和一月 newsletter；OLMo 2 v1 的 DOI 上界 01-03，不重复计入。 | 受阻 | 需要 2025-01 的 Papers 技术日期切片；现精选目录不替代。 |
| SRC-BLACK-FOREST-LABS | Research/Blog 定点 FLUX 表示、生成、训练；01-16 微调 API 原帖关闭为产品接口。 | 已检查 | 历史作用限所见官方目录与该公告。 |
| SRC-PHYSICAL-INTELLIGENCE | 研究目录从 π₀ 至 FAST、再至 02-04 权重发布；核 FAST 官文/PDF 和精确 DOI。 | 受阻 | 同核心作者版 01-16 原标无时区，精确公开日未闭合。 |
| SRC-WORLD-LABS | Research & Insights 2024-12-02→2025-09-16，检查 News 路径。 | 已检查 | 无本窗可见主题条目。 |
| SRC-SSI | Updates 2024-09-04→2025-07-03 的夹窗条目为机构消息。 | 已检查 | 无。 |
| SRC-REFLECTION-AI | Blog 首查、Newsroom 与限月官方域专题补检，未达当期可查目录。 | 受阻 | 需同期研究索引或带日期发布原件。 |
| SRC-AMI-LABS | Updates 明示 2026-03-10 官方启动。 | 不适用 | 无。 |
| SRC-THINKING-MACHINES | Connectionism 至 2025-09-10 最早可见技术条目。 | 已检查 | 未用后发公开技术倒填本窗。 |
| SRC-PRIME-INTELLECT | Blog 01-06→01-21 相邻原始条目；未展开窗外、非主线内容。 | 已检查 | 无。 |
| SRC-SAKANA-AI | 博客 12-24→01-15 Transformer²→01-30；官文、精确 v1 和工件归一。 | 受阻 | 官文无独立技术增量；论文及工件首公开日期仍待精确材料。 |
| SRC-RECURSIVE | Recent Stories/Updates 的 2026-05 机构公开与 2026 技术原件。 | 不适用 | 无；本窗早于该来源公开体系。 |
| SRC-MIND-LAB | 入口跳转 Publications/Updates，公开研究列表始于 2026-05。 | 不适用 | 无；不把个人早期研究算在该来源。 |
| SRC-SAND-AI | MAGI-1 项目与 MagiAttention Releases 页 1～2；后者最早发行 2025-04-21。 | 已检查 | 项目原记录没有窗内公开实现/机制。 |
| SRC-EVERMIND | EverCore 首页、EverMemOS 2025-12 的机构公告。 | 不适用 | 本窗早于所注册研究产品的公开时间线。 |
| SRC-METR | Research/Updates 从 2024-11 RE-Bench 向后核至 2025 一季度评估序列。 | 已检查 | 无本窗可见主题发布。 |
| SRC-PYTORCH | Releases 页 2–3 与正式包 2.5.1→2.6.0 相邻发行。 | 已检查 | 无本窗正式发行。 |
| SRC-MEGATRON-LM | Releases 页 5–6 与 megatron-core 包 0.9.0→0.10.0。 | 已检查 | 仅已核出版与包版本，不用于无日期卡。 |
| SRC-DEEPSPEED | Releases 页 4–5 与包 0.16.2→0.16.3。 | 已检查 | 无。 |
| SRC-VERL | Releases 页 2 与包 0.1→0.2；核后训练架构范围。 | 已检查 | 无窗内发布。 |
| SRC-VLLM | GitHub Releases 页 7 的 0.6.6.post1→0.7.0 相邻，页 6/8 前后夹持，PyPI 同序复核。 | 已检查 | 无窗内正式或该页可见预发。 |
| SRC-SGLANG | Releases 页 5–6、post5→post6 官方比较和 01-15 包发行。 | 已检查 | 一个发行家族；未跑 GPU 测试。 |
| SRC-TRITON-LANGUAGE | 3.1.0→3.2.0 具名 tag 与 PyPI 夹窗。 | 已检查 | 无本窗正式包或已知重要 RFC。 |
| SRC-FLASHINFER | Releases 页 38 的 0.2.0.post1→post2 相邻，页 37/39 前后夹持，另核 01-09→01-31 UTC 包原件。 | 已检查 | 无窗内可见发行；GitHub 与包日期分开。 |
| SRC-NCCL | Releases 页 2 与 2.24.3-1/2.25.1-1 精确 tag、CUDA 12 包记录。 | 已检查 | 仅所列 tag 和包频道，不覆盖其他分发。 |
| SRC-HF-TRANSFORMERS | Releases 页 12–13 与正式 4.48.0→4.48.1，GitHub/PyPI 均窗外。 | 已检查 | 只确认正式发行边界，未声称 GitHub-only 预览齐全。 |
| SRC-KSERVE | Releases 页 3–4、0.14.1→0.15.0-rc0 标签和包。 | 已检查 | 无。 |
| SRC-RAY | Releases 页 4–5、2.40.0→2.41.0 精确发行与包；01-15 是签名验证时钟，01-23 发行。 | 已检查 | 无窗内具名发行。 |
| SRC-MCP | Releases 页 1 与已公开的 2024-11-05 规范；01-18 新 GitHub 发行对象并非新协议。 | 已检查 | 无新协议语义。 |
| SRC-JAX | 具名触发；tag、PyPI、changelog 和维护者迁移原件，定点 RNG 与分片语义。 | 已检查 | 不将原 changelog 日期当北京时间发行日。 |
| SRC-OPENREVIEW | 具名早稿触发；复用两项已关闭日级记录，重核 ILR/Flow/RLHS 与 ICLR 2025 时间表。 | 受阻 | 需具名论坛可见版本或同核心旧公开原件；暂停家族不查询。 |
| SRC-TENSORRT-LLM | 旧稿发布线索触发；Release 页 9–10，v0.16.0→v0.17.0，包后端在 01-30，均不在本窗。 | 已检查 | 无。 |

其他按需源未见具名版本、评测轮次或会议发布触发，范围见[触发记录](./_sources/DISCOVERY.md#按需触发)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [JAX 0.5.0](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.0) | 2025-01-18 | 分片 RNG 默认切换改变跨版本的具体采样序列；2 + 2 + 2 = 6，行为兼容触发深入 | 深入完成 | 已有覆盖：TRAIN-CHECKPOINT [Ch35 RNG State](../../../../books/part-04-training-system/35-checkpoint.md#rng-state-为什么影响可复现性) |
| [SGLang 0.4.1.post6](https://github.com/sgl-project/sglang/releases/tag/v0.4.1.post6) | 2025-01-15 | 共享显存交接引入占用释放/恢复路径，但不继承被清空 KV 的请求状态；2 + 2 + 2 = 6，运行时合同及反侧触发深入 | 深入完成 | 整合：`INFER-SGLANG` [Ch51 · Cache Tree 与状态生命周期](../../../../books/part-05-inference-system/51-sglang.md#cache-tree-统一的是-identity不是所有状态的物理语义) |

## 4. 证据与知识整合

### [JAX 0.5.0](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.0)

[原日志](https://docs.jax.dev/en/latest/changelog.html#jax-0-5-0-jan-17-2025)标 Jan 17；PyPI 首文件和 GitHub Release 分别为 01-17T17:40:30.655985Z、01-17T18:27:26Z，均落 BJT 01-18。跟 [0.4.38 的默认 false](https://github.com/jax-ml/jax/blob/jax-v0.4.38/jax/_src/config.py#L1039-L1049) 对照，[0.5.0 改为 true](https://github.com/jax-ml/jax/blob/jax-v0.5.0/jax/_src/config.py#L1043-L1053)。精确源码的 [split 和 random bits](https://github.com/jax-ml/jax/blob/jax-v0.5.0/jax/_src/prng.py#L1099-L1159)用新计数布局与 Threefry 通路，利于按结果形状自动分片；旧路径的具体随机值不构成对照等价。[维护者迁移说明](https://github.com/jax-ml/jax/discussions/18480)明确以同 seed 值敏感断言作为兼容性反例，并给旧路径回退开关；不影响此前已启用新路径的同一默认行为，也不把其他 PRNG 归入这次变化。

这里没有跨硬件、shape/mesh、吞吐或通信成本的可信统一实验，未做 JAX/GPU 重跑。旧默认继续适合要求旧序列逐位复现的工作；新默认应按版本、开关、算法、采样消费者和目标布局重做复现验收。Ch35 已要求保存状态和实际算法，辨别 bitwise 恢复与统计等价；本例不引入新知识 owner，不改书，也不把 JAX 开关照搬到其他框架。

### [SGLang 0.4.1.post6](https://github.com/sgl-project/sglang/releases/tag/v0.4.1.post6)

[正式包](https://pypi.org/pypi/sglang/0.4.1.post6/json)与 tag 均在 BJT 01-15；以 [post5→post6 官方比较](https://github.com/sgl-project/sglang/compare/v0.4.1.post5...v0.4.1.post6.patch)定位，在发行 SHA b3e99dfb2292ee9de83ca1a29800dff900da19af 复核三条职责：

- **释放/恢复不等于请求续跑。** [scheduler](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/python/sglang/srt/managers/scheduler.py#L1556-L1568)保存的是 [named buffers](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/python/sglang/srt/managers/scheduler.py#L1608-L1619) 的 clone，而非参数或轨迹。它先暂停受管理显存，后尝试 [缓存清理](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/python/sglang/srt/managers/scheduler.py#L1469-L1489)；只有等待队列和运行批次为空才 reset tree 并 clear request/KV pool，release 不检查返回值。恢复先恢复分配，再原地写回缓冲区。旧路径重建引擎虽代价更高，但不能把这条重新可用路径当成热迁移。 [固定测试](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/test/srt/test_release_memory_occupation.py#L14-L95)用 Llama-3.2-1B-Instruct 同一提示、greedy、最多 8 新 token，检查大张量仅在释放阶段能申请，并在第二次生成前从同名 BF16 HF 模型重载参数。它没有测试保留旧 KV、跨权重继续旧请求、并发排空或通用容量。GPU、运行时长或生产 SLO 未据此量化；本轮未运行。
- **token-in/token-out 管的是身份。** [#2843](https://github.com/sgl-project/sglang/commit/c4f9707e16146d7bc85d2744693aa78642e75e18)把实际 token 和 logprob 序列暴露给对应调用者；[发行测试](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/test/srt/test_skip_tokenizer_init.py#L55-L104)检查 EOS/长度与输入输出 logprob 数量，不证明任意 adapter 或 policy 版本兼容。TRAIN-GRPO [Ch33 rollout 交接](../../../../books/part-04-training-system/33-grpo.md#rollout-变成服务environment资源与-policy-freshness)已将 token 序列身份、policy lineage 与环境终态分开，无需重复写。
- **低位宽 KV 不是无损承诺。** [#2786](https://github.com/sgl-project/sglang/commit/0bb0f7631114b8a4b614ec8f197327ea7fce645d)引入 E4M3 存储，[model runner](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/python/sglang/srt/model_executor/model_runner.py#L287-L307)按模型接口加载 KV scale，未给则按 1.0 并警告；FlashInfer 适用读写路径消费这些 scale。[测试](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/test/srt/test_fp8_kvcache.py#L15-L64)是 Llama-3.1-8B-Instruct 配置和 MGSM/MMLU 阈值，不是同模型同负载的 BF16 A/B 或运行结果。本发行不改变 Ch45 已有的 KV 格式、scale 与实际消费 kernel 必须共同验证的判断。相邻 tag diff 中 TurboMind AWQ 的引入被同区间撤销，不列为最终功能。

已整合到 Ch51 的长期增量仅是版本化交接反侧：释放调用尝试清理但不承诺排空；恢复缓冲与再次生成都不能认证请求续跑。原先的清理门和按模型状态重新验证保留。见 [§6](#6-复核)。

### 跨日综合：长上下文要分别算状态、迁移和带宽

[01-16 Daily 的 MiniMax-01/PRESERVE/Chiron](../../01/16/README.md#4-证据与知识整合) 与 [01-15 Daily 的 Mell](../../01/15/README.md#4-证据与知识整合)解决的是不同瓶颈：MiniMax-01 用多数递归层改变历史状态形态，但保留全长 softmax 的 KV 和内容寻址；Mell 在搬 KV 和搬 token 后重算间付不同的链路与 prefill 费用；PRESERVE 在 Ascend 受测配置中遮蔽部分 HBM 读，而 Chiron 使用 SLO 余量选择容量和批次。只有状态语义、硬件/互连、长度及负载一致时才可比较端到端收益。复用 Daily 对 Ch22 的混合层双状态合同判断；不把近似容量、模拟负载和局部 ITL 当成同一吞吐结果。

### 跨日综合：内部打分不是最终成功条件

[01-15 Daily 的 Qwen Process Reward](../../01/15/README.md#the-lessons-of-developing-process-reward-models-in-mathematical-reasoning-v1)区分从固定候选选答案与识别首个错误推理步骤；即使答案选优相同，也可能有明显的首错识别差异。 [01-18 Daily 的 Diffusion Inference-Time Scaling](../../01/18/README.md#inference-time-scaling-for-diffusion-models-beyond-scaling-denoising-steps)同样把验证器上升和生成分布覆盖分开，过度按验证器选样可以提高 Precision 并失去 Recall。共同取舍是在增加搜索预算前先承诺哪个评价目标不能退，不把两个任务的指标当作同一构念。复用 Daily 在 TRAIN-RLHF [Ch31 的首错与终答双验收](../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度) 的实际写后记录。

## 5. 缺口与下一步

**外部终态保留项。** 不用于正面证据、Books 或无遗漏断言；到件后按 [具名原件与恢复条件](./_sources/RECOVERY.md#暂不能采用具名日期与早稿)定点重开：

- **日期包络仍未闭合**：Transformer²、MinMo、Utility-inspired Reward Transformations、SCOT、IGVA、Decompose-ToM、iTool、HyGen、FAST、Physics-IQ、VideoWorld。已有范围内的日期不强填某天；只接受精确榜位、作者带日期同核心原件或相应公开工件记录。Transformer² 官文不另计，证据锚点是 [v1 §3–4](https://arxiv.org/html/2501.06252v1) 与 [Sakana 同家族文章](https://sakana.ai/transformer-squared/)，两者在奇异谱调节与任务选择的核心等价，官网标日不能给更早论文定日。
- **更早正文或独立工件**：ILR、Agentic Flow、RLHS、Go-with-the-Flow 需早稿确切对公众可见记录及必要正文；VideoWorld、ComplexFuncBench 工件需同期公开工件原件。后者的论文 BJT 01-20 已在窗外，不借代码创建时间移入。
- **源历史片段**：仅在取得明确目标日的官方账页、快照或具名原始正文，再恢复相应机构切片与 arXiv 例外。腾讯混元整源与 FDruZlKWUb 只有明确恢复授权才可能重开。实际日级范围和 Seed 空壳测试见[外部覆盖切片](./_sources/RECOVERY.md#外部覆盖切片与限制)。

## 6. 复核

复核者：本批主执行者（独立于 W03 作者 Raman 和 Ch51 写入者 Erdos）。

结论：通过

核七份 Daily 的窗口、接受状态、复用及 §5 边界，核周源入口和分页实际范围。逐一复核 JAX 的旧/新默认、maintainer 的同 key 反例和 Ch35 实际覆盖；核 SGLang 的 wheel UTC、固定源码的缓存尝试与缓冲恢复、独立重载后才重跑的测试顺序，以及有限 token/位置和数值路径。代表排除抽核包括已审的 PRESERVE、01-23 的 Ray 2.41.0（不是被误认成 Release 的签名时刻）、没有新机制可归因的 Codestral，以及与 v1 核心等价、不替论文判日期的 Sakana 技术文；未逐一重读旧稿全部排除。只核能结论化的范围，没有用 DOI 上界抹去同核心早稿问题。

主执行者对 Ch51 作独立写前和写后复核。实际新段在清理门之后，保留“未确认旧引用退出就延后清理”的原条件，明确旧实现的 flush 返回值未被确认及运行测试的限制。Erdos 写入，本报告作者未改该章内容。未运行历史测试或在真实集群复现。

机器校验：`python3 -B scripts/validate_research.py --report papers/2025/weekly/2025-W03/README.md`；结构校验不能代签语义验收。
