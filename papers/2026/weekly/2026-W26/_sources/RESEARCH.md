# W26 来源与复用依据

2026-11-22 北京时间检查。自然窗 06-21～06-27，release 的 UTC 选择区间为 **06-20 16:00（含）—06-27 16:00（不含）**。GitHub 只用各发行卡自己的 `released this` 成对 `relative-time datetime`，不把 tag、签名、提交或 PyPI 上传改名为同一次发布。机构页面只用原页面公开日期或明确机器字段，不为日期级信息补造时刻。原始官方响应在本机以 2026-11-22 的公用缓存作原件复用，不继承其他周的覆盖判决；以下稳定入口、邻接及原字段可独立复算。

## 旧 ISO 周报原件

旧窗 **2026-06-22～06-28**，40 评分行，保持原六维数值、分数、版本与日级归属。旧原文完整保存于 Git commit `20407589620098ebaf209b5737a0510084907a63` 的 `papers/2026/weekly/2026-W26/README.md`；blob `9515ac7d1cd0b8cf69f1f5cc7a2cb57745dd4234`，原 bytes SHA-256 `4cccc726e2d8fc38e5a248f5f4710bc6dad0c4bb351e02ae32fc553fd8773a5f`。可用 `git cat-file -p 9515ac7d1cd0b8cf69f1f5cc7a2cb57745dd4234` 取原字节。旧 37/39 full reviews、blocked-skip 及 Archive/Discovery 是原稿自己表达的历史状态，不是本周覆盖、证据或 Books 的验收。

针对旧三类先做差额定位，不建第二份旧表：

- Frozen MTP、Recall、GPT-5.6、Cadences／Qwen-AgentWorld、MemoryData、Wan-Streamer、Verification Horizon 等以旧证据和相应 Daily 的有效证据分层复用；例如[06-24 日报 MemoryData](../../../06/24/README.md#are-we-ready-for-an-agent-native-memory-system)及[06-26 日报 Wan-Streamer](../../../06/26/README.md#wan-streamer-v01-end-to-end-real-time-interactive-foundation-models)均保留原版本和自己的日期。不同记录的日期字段，不为拼一份周表重算。不因 Weekly 旧日期和同对象当前日级字段不同便覆盖两份原件。
- DFlash 已有 W06 算法与旧 W26 工程适配记录，TensorRT 11 是旧版独立发布面，本轮只审 TensorRT-LLM rc19 的具名差额。不能累加两项或旧测试上的性能倍数。METR 06-26 的独立评价涉及同一 GPT-5.6 家族、带不同实验协议，因此增加佐证与反侧而不增加一份模型评分。
- AOHP 2606.23449v1 和 Self-Compacting 2606.23525v1 旧档当时未取得全文，旧 provisional 分不作正面证据。这不等于当前未取：AOHP exact-v1 已见 [06-23 原日级写后独立核对](../../../06/_sources/daily-20260623/POST_WRITE_FRESH_AUDIT_V1.md)与 [Ch84 实际 review note](../../../../../books/part-07-agent/84-agent-platform.md#source-specific-exact-v1-review-notes)，只复用平台边界审阅，不把旧记录变成本周初发；Self-Compacting 对应[已复核 06-24 日报正文](../../../06/24/README.md#self-compacting-language-model-agents)与 Ch75 采用，较旧转接不覆盖当前 owner。旧档归属与增量窗不是同一层，不迁 06-28 原条目。

## 七个日窗

下列七份**补充窗口**覆盖真实本周；同页旧小时窗保持原位。各日走实际 §2、采用依据 §4、具名限制 §5、独立结果 §6，不重新扫描日频源；七份 Daily 家族数或各自旧候选数不相加。有限目录／证据冲突不随汇总消失。

| 北京自然日 | 已验报告及具名限制 |
| --- | --- |
| 06-21 | [06-22 日报](../../../06/22/README.md)、[§5](../../../06/22/README.md#5-缺口与下一步)：Google Publications、Meta Research、Kimi Blog、旧 MiniMax Agent Tech 缺历史切片；ASAP/MCHF 只是该日窗外线索，已指 06-23 公告边界。 |
| 06-22 | [06-23 日报](../../../06/23/README.md)、[§5](../../../06/23/README.md#5-缺口与下一步)：Qwen-AgentWorld 正文/元数据日界，Anthropic/Google/Meta/Kimi/MiMo/MiniMax 精确目录空白，保实际停止位置。 |
| 06-23 | [06-24 日报](../../../06/24/README.md)、[§5](../../../06/24/README.md#5-缺口与下一步)：同一 Qwen-AgentWorld 冲突只作身份引用；20698／20754／23740 公告包络跨日，22249 量化表达定理、22830 DEAR 是中心争议，保各自勘误／同版实现重开条件。 |
| 06-24 | [06-25 日报](../../../06/25/README.md)、[§5](../../../06/25/README.md#5-缺口与下一步)：24650／24898／23717／23695 日期缺口、Meta Blog 缺失及八个中心争议，均照原 DOI、最早最晚界与精确证据重开。 |
| 06-25 | [06-26 日报](../../../06/26/README.md)、[§5](../../../06/26/README.md#5-缺口与下一步)：19 个具名范围跨日，DFMU 25410 中心机制和实验链冲突、Google/Kimi/MiniMax 历史切片，不以已验候选数代隔离。 |
| 06-26 | [06-27 日报](../../../06/27/README.md)、[§5](../../../06/27/README.md#5-缺口与下一步)：17 具名日期缺口、CATQ 的更早会议论坛验证、六个中心争议和隔离子命题；保 D3/D4 与 R133 实际验收链，而不是重新遍历论文。 |
| 06-27 | [06-28 日报](../../../06/28/README.md)、[§5](../../../06/28/README.md#5-缺口与下一步)：Google Publications、MiniMax Agent Tech Blog 的实际历史限制依旧，已核 Blog 和具名官方卡有效。 |

## 周频与触发记录

机构公开目录的停止位置见[周报 §2](../README.md#2-来源覆盖)。机构缓存追溯：`w02-research.V2qqht` 中 MISTRAL／AI2P／AI2R／BFLR／BFLB／WORLD／SSI／REFLB（不读获准范围外的 REFLN）／AMI／TMLB／TMLN／PRIME／SAK／REC／MIND／EVER／METRR／METRN／METRB 对应上述官方入口，现按本周窗口重筛；检索/出版目录只负责身份和发现，不替代作者原件。Sakana、Ai2、Prime、Mistral、METR、EverMind 的当窗实际技术卡连到 §4 的原件。Reflection Blog 是独立合法栏目；PI 与 Reflection Newsroom 没有新请求。

| 入口或版本 | 公司／发行原字段；日期为北京时间，除非另标 |
| --- | --- |
| [Mistral](https://mistral.ai/news/) | 原 Blog 的日期级 06-23 OCR、06-24 Connectors；精确模型 `mistral-ocr-4-0`，不使用后发 4.1 证历史。 |
| [Ai2 Latest offset 9](https://allenai.org/research?o=9)、[18](https://allenai.org/research?o=18) | o=9 尾 06-29 DiScoFormer；o=18 首 06-25 hybrid token loss → 06-17 MolmoMotion → 06-12 olmo-eval，官方 Papers 精选不足以授完整历史日级覆盖。 |
| [Prime 官方目录](https://www.primeintellect.ai/blog)、[v0.6.0](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.6.0) | `w02`/W24 旧快照的 06-10 日期字段与当前正文和目录 06-22 不同；现列表 07-06 Algorithms layer 不在窗内。保存的 exact `PRIME6.body` 的 `2026-06-23T01:01:31Z` 只限定 v0.6.0。详见[旧差额记录](../../2026-W24/_sources/RESEARCH.md#周频入口与精确事件)，不由来源到达日倒填博客。 |
| [Sakana Blog](https://sakana.ai/blog/) | 07-03→06-26 CoffeeBench→06-22 Fugu→06-15 Marlin。Fugu [v1](https://arxiv.org/html/2606.21228v1) 的印日/提交 06-19 不是发布时间；候选记 06-22 产品发布，v1 的北京 06-23 arXiv 事件是同周机制依据。CoffeeBench 的日期与排除见下面。 |
| [EverOS releases p3](https://github.com/EverMind-AI/EverOS/releases?page=3) | `v1.1.0 2026-06-24T15:20:18Z`；v1.0.1 `2026-06-16T13:50:05Z`、v1.1.1 `2026-07-07T10:33:58Z`。复用原 EO3 列表，不重开目录 API。 |
| [PyTorch](https://github.com/pytorch/pytorch/releases)／[DeepSpeed](https://github.com/deepspeedai/DeepSpeed/releases)／[verl](https://github.com/verl-project/verl/releases) | PT v2.12.1 `2026-06-18T00:41:17Z`→v2.13.0 `2026-07-08T17:39:58Z`；DS 0.19.2 `2026-06-16T20:52:17Z`→0.19.3 `2026-07-23T01:08:19Z`；verl 0.8.0 `2026-06-01T11:24:51Z`→0.9.0 `2026-08-14T07:55:09Z`。各止相关夹段。 |
| [Megatron releases p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) | `core_v0.18.0 2026-06-23T00:16:28Z` 对 `core_v0.17.1 2026-05-28T20:31:44Z`；#3797 是具体已发布组合不是 W26 新 PR。其他相邻 α 不代 Core。 |
| [vLLM p2](https://github.com/vllm-project/vllm/releases?page=2)／[SGLang p2](https://github.com/sgl-project/sglang/releases?page=2) | vLLM `0.23.0 2026-06-15T05:27:20Z`→ `0.24.0 2026-06-29T19:41:59Z`；SGL `0.5.13 2026-06-13T00:17:49Z`→ `0.5.14 2026-06-26T22:57:30Z`。明确后者落 06-27，不按 UTC 日名。 |
| [Triton](https://github.com/triton-lang/triton/releases)／[FlashInfer](https://github.com/flashinfer-ai/flashinfer/releases)／[NCCL](https://github.com/NVIDIA/nccl/releases) | Triton `3.7.1 2026-06-18T14:38:51Z`→v3.8.0 `2026-08-28T18:25:56Z`。FI exact `v0.6.13 2026-06-24T22:36:15Z`，rc2 `2026-06-17T22:48:26Z`。NCCL core v2.30.7-1 `2026-06-04T22:33:08Z`→v2.31.2-1 `2026-08-11T00:24:08Z`；另 EP 06-09 与 Python 06-12/08-12，止此。 |
| [Transformers p3](https://github.com/huggingface/transformers/releases?page=3)／[KServe](https://github.com/kserve/kserve/releases) | HF v5.12.1 `2026-06-15T17:29:59Z`、v5.10.3 `2026-06-15T17:29:39Z`→v5.13.0 `2026-07-03T16:06:27Z`。KServe v0.19.0 `2026-06-14T03:09:11Z`→v0.18.1 `2026-07-15T02:18:38Z`（按卡日期，不用 semver 顺序）；v0.20.0 08-06 更晚。 |
| [Ray p1](https://github.com/ray-project/ray/releases)、[p2](https://github.com/ray-project/ray/releases?page=2)／[MCP](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) | Ray 2.55.1 `2026-04-22T20:24:41Z`→2.56.0 `2026-06-29T20:32:55Z`。MCP RC `2026-05-29T12:51:22Z`→正式 `2026-07-28T16:47:49Z`，未触发 specification 普通 PR。 |
| [TensorRT-LLM p2](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2)／[llm-d](https://github.com/llm-d/llm-d/releases) | TRT-LLM `rc19 2026-06-23T16:49:25Z`；rc18 `2026-06-10T00:10:37Z`、rc20 `2026-06-30T01:11:27Z`夹段。llm-d `0.8.0 2026-06-24T21:20:22Z`，`0.8.1 2026-06-26T19:13:10Z`，同一项目两次发行，仅一次机制评分。 |
| [SGLang tag 源码](https://github.com/sgl-project/sglang/tree/v0.5.14/python/sglang/srt) | 精确 raw 三文件皆 HTTP 200。mem_cache/mamba_checkpoint_pool.py L117–163 与 L199–259、mamba_radix_cache.py L997–1018、layers/attention/hybrid_linear_attn_backend.py L58–84。作者 #28185 对照把 WARM 命中次数与 COLD/BF16 单独记；只用受限对照，不从路径静态读回声称已复现。 |

## 有信号的分流、排除和停止

- [CoffeeBench](https://pub.sakana.ai/coffeebench/)项目页为 06-26，链接 [2606.16613v1](https://arxiv.org/abs/2606.16613v1)。题摘及精确 v1 §3–5/§7 显示六角色中的被测 Roaster A、固定五个对手及三次重复本来已在论文，同核心没有 06-26 的已验证修订。v1 提交 Mon 06-15 `12:04:44Z`；按 [arXiv 当时适用的公告/发号原则](https://info.arxiv.org/help/availability.html) Monday 20 EDT 最早为北京 06-16 08:00， [同 DOI DataCite](https://api.datacite.org/dois/10.48550/arxiv.2606.16613) HTTP 200、`arxiv.content/findable/registered=2026-06-16T03:49:08.000Z` 最晚为 11:49:08，整个区间同北京 06-16。并非全球首公开证据，不采用后来 11 月 v2 回写。W25 线索，不在此周计入。
- [Fugu](https://arxiv.org/abs/2606.21228v1) v1 提交 Fri 06-19 `08:47:40Z`。复用已验 Daily 的[当期官方延期公告原件](../../../06/_sources/daily-20260623/SUP_ARXIV_HOLIDAY_20261030.html)：06-21 美东 Sunday 的新提交公告延至 Monday 06-22 ET，20:00 EDT 是北京 06-23 08:00 的最早界；[同 DOI](https://api.datacite.org/dois/10.48550/arxiv.2606.21228) HTTP 200、`arxiv.content/findable/registered=2026-06-23T04:28:53.000Z` 是北京 12:28:53 最晚界。两个界限定北京同日，不能倒写成精确小时或宣布全球首发。06-22 作者 GA 发布为独立同周事件；精确 v1 的 §3.2.2 已支持工具返回归属，不借提交日声称另一次公开，也不把 09-11 更新用于原日期。
- [Ai2 06-25 token prediction](https://allenai.org/blog/hybrid-token-prediction)指 [2606.20936v1](https://arxiv.org/html/2606.20936v1)，同一 matched pair、自然标签/合成 probes 与分类型 NLL；不存在可独立重评的 June 25 新机制。采用[已验 Daily 原处置](../../../06/24/README.md#comparing-transformers-and-hybrid-models-at-the-token-level)及 Ch22 已有覆盖，不重算旧 5 分。
- Mistral 05-28 Summit、BFL 06-18 创业政策和 06-17 供方案例、Ai2 AI 气候/科学新闻、SSI/AMI 的组织消息不提供当前范围新增机制。EverMind 06-22 供应商汇编 leaderboard 不提供同一模型、预算和评价的可比环境，筛掉排名叙述；Skill Hub 采用的是有／无方法对照，不采安全任务细节。
- FlashInfer rc1 已复核的 tactic 缓存键、SSU barrier 两项维持 W24 判断；两个 tag 的 raw fp4 wrapper 均有同一 FP32 scale 归一化。官方 compare 返回 HTTP 200，四提交分别为 sampling、文档、版本号、文档；commit patch 单独请求 HTTP 503 不重试，实质差额由两个 exact tag 的 sampling.cuh 对照定位。只采防御性纠正，不推导攻击。TensorRT-LLM rc19 的 GDN backend 纠错不推翻旧 TensorRT 11；Megatron 0.18.0 的组合不把 0.17.1 回移再列。llm-d 0.8.1 的版本/guide/评测依赖小修是同一族，不当作新算法。
- 复用用户已决定的访问停止；准确受限范围见[报告 §5](../README.md#5-缺口与下一步)。未用搜索摘要、替代 API、委派或日期字符串回填限制。现行检查不把受阻链条写为通过；实际成功 HTTP 次序只用于对应已读原件。
