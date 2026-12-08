# 2025-W03 具名证据与恢复点

2026-12-08 09:33～09:49 +0800。主执行者已给首批准入校准，未完成最终语义复核。外部保留不作正面机制、Books 或无遗漏证据。

## 可继续：准入、实现与 Books 归属

### JAX 0.5.0

[发行原字段](./DISCOVERY.md#按需触发)将实际事件定为 BJT 01-18（原 changelog 标 Jan 17）。[配置变更](https://docs.jax.dev/en/latest/changelog.html#jax-0-5-0-jan-17-2025)和[维护者说明](https://github.com/jax-ml/jax/discussions/18480)分别确认 Threefry 的 partitionable 路径成为默认、同 seed 不保证产生旧路径的相同具体值。适用边界是使用默认 Threefry、此前未启用该路径的调用；此前已用新路径或使用其他算法的代码不能混计。维持旧行为的开关与更新后独立核对采样语义是不同做法；分布相似性的预期不能代替 bitwise 续跑，一次版本升级亦不足以证明所有 mesh 下有固定性能收益。旧稿中 device-polymorphic export 并非该变化；按精确版本而非泛 JAX 文档归因。没有运行 JAX/GPU 实验。

初步 Books 判断：现 [TRAIN-CHECKPOINT / Ch35：RNG State](../../../../../books/part-04-training-system/35-checkpoint.md#rng-state-为什么影响可复现性) 已明确「按实际消费者核对每条流的状态和算法」，并区分 bitwise 与统计等价；本案例是会改变该算法实现的默认值/版本例证，不需要单为该版本加段。版本兼容性变化仍触发深入审阅，先由复核确认。

### SGLang 0.4.1.post6

[相邻版本官方 patch](https://github.com/sgl-project/sglang/compare/v0.4.1.post5...v0.4.1.post6.patch) HTTP 200，34 个变更，终点 [b3e99df](https://github.com/sgl-project/sglang/commit/b3e99dfb2292ee9de83ca1a29800dff900da19af)。定位而不逐个审普通 PR：#2843 的 batch token I/O 与输出保真，[#2786 E4M3 KV](https://github.com/sgl-project/sglang/commit/0bb0f7631114b8a4b614ec8f197327ea7fce645d) 的 scale、FlashInfer backend、pool 与测试，[#2630 释放/恢复](https://github.com/sgl-project/sglang/commit/923f518337ed4ec878a215ecc6193f8634e3b785) 的 allocation region、scheduler 和 test。TurboMind AWQ 在 PATCH 17 引入但 PATCH 19 撤销，不可写成发行功能。作为同一发布家族，不对各 diff 重复评分。

[发行终点 scheduler](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/python/sglang/srt/managers/scheduler.py#L1556-L1568) 先克隆 named buffers（不是 parameters），再暂停受管理显存、调用 flush_cache。后者仅在等待队列和运行批次都为空时 reset tree 和池；release 没消费其返回结果。恢复受管理显存后把 buffers 原地复制回各自位置；这不是旧权重/旧请求复原。 [源测试](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/test/srt/test_release_memory_occupation.py#L14-L95) 用 Llama-3.2-1B-Instruct、greedy、最多 8 新 token 与同一固定提示，检查释放前/后/恢复后的大张量分配（失败/可分配/失败）；恢复后从同名 BF16 HF 模型显式重载参数才第二次生成。只证明测试要求，不等执行通过、并发保留、任意状态无损或已测显存收益。

#2843 的发行终点 tokenizer manager 在跳过 tokenizer 初始化时读 token IDs，测试检查实际 token 数与 logprob 列长度，不保证任何 tokenizer 或 policy lineage 都兼容。#2786 的 model_runner 分 CUDA E4M3 路径，加载 scale 时要求模型支持该接口；不传时回到 1.0 并警告，FlashInfer 的适用读写路径消费 scale。测试配置有明确 scale 文件和 MGSM/MMLU 阈值，但没有同版本同负载的 BF16 对照，不能把测试阈值当无损、端到端性能或普适后端保证。精确链接见正文。

初步 owner：token 序列身份已由 [TRAIN-GRPO / Ch33](../../../../../books/part-04-training-system/33-grpo.md#rollout-变成服务environment资源与-policy-freshness) 的 token-in/token-out、policy lineage 与环境终态三分法承载；E4M3 的精度和 scale 仍由 [INFER-KV-CACHE / Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 判断，不在框架章重复量化原理。实际差异待审的是 [INFER-SGLANG / Ch51](../../../../../books/part-05-inference-system/51-sglang.md#一个-release-可能同时改变三种不同-ownership)：图与显存可接续不等于旧请求可接续。若独核确认现有段未承载这个精确交接，建议在该小节的版本职责说明后加入下段，提交协调；本作者不落 Books：

> 共享 GPU 的同步训练与 rollout 可以交替占用显存，却不能把引擎重新可用当作旧请求已恢复。[SGLang 0.4.1.post6 的实现](https://github.com/sgl-project/sglang/blob/b3e99dfb2292ee9de83ca1a29800dff900da19af/python/sglang/srt/managers/scheduler.py#L1556-L1568)暂存模型的命名缓冲区，暂停受管理显存，再尝试清空缓存；恢复时先恢复显存，再把缓冲区原地复制回去。清理只在等待队列和运行批次都空时成功，而该版本的释放路径不检查清理返回值，不能把应答当作已经排空。源测试在重新生成前还显式重载权重，没有证明旧 KV 或在途轨迹可续跑。交接应先停止接纳并确认没有在途消费，再分别验收新权重版本、首轮生成和内存峰值；条件不满足时保留独立资源或显式重建引擎。

## 暂不能采用：具名日期与早稿

本轮定点重取下列 DOI 的 registered 与 state（均为 findable），仅与日报已存的精确 v1 提交、登记方和同期公告规则组合；不使用 updated、索引日期或提交日补公开日期。对 [Jan 13 既有快照](https://web.archive.org/web/20250113120046id_/https://arxiv.org/list/cs/new) 和 01-14～17 四个对应 cs/new 日期页尝试直接回放，各自超时；浏览入口也未取回 Jan 13 内容。仅已验收的具名条目仍可依据保存的榜位记录复用。没有使用 Catchup，不打破授权隔离。

| 具名停点 | 周级结果及可接受的恢复材料 |
| --- | --- |
| [Transformer²](https://arxiv.org/abs/2501.06252v1)／[MinMo](https://arxiv.org/abs/2501.06282v1)／[Utility-inspired Reward Transformations](https://arxiv.org/abs/2501.06248v1) | DOI 01-14 UTC 03:27:48 / 03:28:32 / 03:27:42。日界分别 BJT 01-10～14、01-13～14、01-10～14。Transformer² 的 v2 提交 01-14 02:52:26Z 与 DOI 上界均不缩成一日，且早于 01-15 官文。官文与 v1 已同含奇异方向和两段适配；[Sakana 工件](https://github.com/SakanaAI/self-adaptive-llms)只有当前公开、无发行记录，不能截取当前提交日期当首次公开。需目标 arXiv 榜位/同核心带日期作者稿，或明确的独立工件公开记录；回 [01-15 日停点](../../../01/15/README.md#5-缺口与下一步)，不改 Daily。 |
| [ILR](https://arxiv.org/abs/2501.07886v1)／[Agentic Flow](https://arxiv.org/abs/2501.07834v1)／[RLHS](https://arxiv.org/abs/2501.08617v1) | 登记分别 01-15T02:40:58Z、01-15T02:39:41Z、01-16T02:34:41Z；可复用日级 arXiv 公告定位，不等首次正文。本轮 [ILR](https://openreview.net/forum?id=q5EZ7gKcnW)、[RLHS](https://openreview.net/forum?id=Io0ECcgFkh)返回浏览器验证，未继续绕查。 [Flow 正式会议页](https://proceedings.iclr.cc/paper_files/paper/2025/hash/ba84da6921f3040b74ee163aa7451f53-Abstract-Conference.html)证同一 AOV 核心，不给论坛最早可见时间。仅接受这些确切版本的公开历史、PDF 或同核心作者存档；见 [01-16](../../../01/16/README.md#5-缺口与下一步)、[01-17](../../../01/17/README.md#5-缺口与下一步)。 |
| [Go-with-the-Flow](https://arxiv.org/abs/2501.08331v1) | DOI 01-15T02:52:12Z；作者 01-09 视频与 Pages commit 是更早线索，[保存的 01-16 停点](../../../01/16/README.md#5-缺口与下一步)没有可证明部署已公开的快照。只重开该精确部署是否公开或 v1 新增的完整论文内容，绝不混同 Agentic Flow。 |
| [SCOT](https://arxiv.org/abs/2501.08347v1)／[IGVA](https://arxiv.org/abs/2501.08443v1)／[Decompose-ToM](https://arxiv.org/abs/2501.09056v1)／[iTool](https://arxiv.org/abs/2501.09766v1)／[HyGen](https://arxiv.org/abs/2501.14808v1) | 登记分别 01-16T02:27:54Z、01-16T02:30:20Z、01-17T02:31:39Z、01-20T02:25:37Z、01-28T03:46:39Z；原始 v1 字段和区间见 [01-17 原始停点](../../../01/_sources/daily-20250117/DISCOVERY.md#延迟登记补检与日期停点)。SCOT、Decompose-ToM 的整段在本周，但未确定具体归档日；SCOT 的 [HF 显示 01-12](https://huggingface.co/papers/2501.08347)复述提交字段，不能代公告。其他区间跨周界。只接受具名历史榜位或同核心有日期原件。 |
| [FAST](https://arxiv.org/abs/2501.09747v1) | DOI 01-17T02:48:47Z；Daily 证 arXiv 01-17，但作者同核心正文标 01-16 且无时区。本轮作者原件已在网页纸面核对，直接 HTTP 另返回 429；HF 纸页 01-16、展示提交 01-17 均不是作者页面公开时钟。须有作者正文的时区字段或同期载有同正文的 dated public post。两日均在周窗不等精确日已核。 |
| [Physics-IQ](https://arxiv.org/abs/2501.09038v1)／[VideoWorld](https://arxiv.org/abs/2501.09781v1) | DOI 01-17T02:31:12Z / 01-20T02:25:58Z；BJT 分别 01-16～17（周内跨日）/01-17～20（跨周界）。Seed 发布页目录日期与项目仓库创建不能证论文或当窗代码公开；找对应榜位/带日期的作者原件，工件需当时对公众的 release、可验证快照或 public visibility。见 [01-18 原始停点](../../../01/_sources/daily-20250118/DISCOVERY.md)。 |
| [ComplexFuncBench](https://github.com/zai-org/ComplexFuncBench) | 论文 v1 的 DOI 01-20T02:34:40Z 联合原日记录归 01-20（窗外），工件仅见 01-17 两个 commit；需要当时公开发行原件，不能由当前仓公开反推。 |
| [Mind Evolution](https://arxiv.org/abs/2501.09891v1) | DOI 01-20T02:28:39Z。Daily 所见 [DeepMind 馆藏](https://deepmind.google/research/publications/122391/)显示 01-17 但链接去 arXiv，未恢复同日具正文原件。按精确 v1 公告与任何独立正文发布分开；旧稿提交日不可替换。 |

### 已关闭的窗外发行线索

[Ray 2.41.0](https://github.com/ray-project/ray/releases/tag/ray-2.41.0)：初步提取误把签名 Verified 面板的 01-15 19:47:23 UTC 当成发布。按 DOM 字段纠正：released this 的 datetime 是 2025-01-23T10:02:16Z，精确 PyPI 包首文件 01-23T05:29:32.857746Z，各自窗外。 [编译图 #48963 的 patch](https://github.com/ray-project/ray/pull/48963.patch)最早提交作者日期 2024-11-27，自身不证明首公开，也没有可证本窗的新事件。无需继续把发行对象列为外部缺口。

## 外部覆盖切片与限制

- 不访问用户停查的腾讯混元整源及 Google/OpenReview FDruZlKWUb 家族；不找镜像或近义入口。仅明确恢复授权后定点处理，不计零命中。
- OpenAI 01-16～18 Research、Anthropic 01-16～18 Research、Meta/FAIR 未恢复的历史 Publications、Z.ai/ERNIE 具名旧目录：本轮仅对日报缺口作 01-12～18 官方域模型/训练/系统题域限日补检，现页和晚近错配结果不替历史档。接受对应日期切片、发布快照或具名同日期官方技术正文。Google Research 01-18 Publications、MiniMax Agent 01-17～18 没有原档；复用日级可读范围，需原日期目录/具名原件才恢复，不全量重扫。
- Seed 仅定点复核日级未恢复的历史切片：2025 正序首请求 article_type=1 得 200/total=94/next=20、无 sub_article_list；article_type=2 有明细，前两条 PublishDate 毫秒值 1736092800000（01-06 日期）与 1737302400000（01-20 日期），夹窗但只证博客这条序列。论文响应空壳不作无命中；待可见 Jan 18 论文原目录/具名正文。APT 已查明 01-15 arXiv v1 并由 Daily 审阅，01-14 目录标记不另计。
- 历史 arXiv 日档不能由零登记、日历、月榜或纪念日规则补足异常发布、替换/撤回和交叉分类。只收带日期标题及具名条目位置的当期官方邮件/公告或合同认可的联合日期证据，不重抓七份每日组。

仍需继续执行的是 SGLang Books 建议的独立审议、主执行者协调及（若采用）写后复核，并完成报告的独立语义验收。不是外部源材料缺失。
