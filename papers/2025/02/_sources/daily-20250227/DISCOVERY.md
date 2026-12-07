# 2025-02-27 Daily：发现与归属证据

- 检查时间：`2026-12-02T16:29:50+08:00`；窗口 `[2025-02-26T00:00:00+08:00, 2025-02-27T00:00:00+08:00)`，即 UTC 02-25 16:00 至 02-26 16:00。只处理此日，不补跑 Weekly 或 arXiv Catchup。
- 范围：训练、模型形成与表示、多模态、推理、平台、Agent。AI for Science 暂缓；安全仅保可隔离的防御或受控普通任务，不取攻击、步骤、复现和其依赖。腾讯混元整个来源、已知关联或不可隔离材料、指定 Google/OpenReview 单一家族未访问、补检或寻找镜像；其余独立 Google 正常检查。

## arXiv 真实公告与停止点

[02-26 原始官方列表的历史快照](https://web.archive.org/web/20250227001511id_/https://arxiv.org/list/cs/new) 页头 `Wednesday, 26 February 2025`，正文单页到 [#862]，New 448、Cross 83、Replacement 331。校验 SHA-256 `96ab5574bd178f659864a7241b4696268145ea0c0b919938b9fe781f9ad3918f`。快照捕获时间不是公布时刻。2025 年适用的[官方公布规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 给出周二美东 20:00 轮次，落入北京时间周三 02-26；当期 New/Cross 是实际公告，Replacement 用家族及精确版本，v1 提交字段不替代正文公开日。

用 12 类作主题检索身份，而非逐条变成评审队列：

| 类别 | 检索与同义扩展 |
| --- | --- |
| cs.CL/LG | foundation/large language model、Transformer/Mamba/SSM、in-context、预训练／post-training／distillation、LoRA、reward/preference、gradient matching、tokenization、sampling、test-time scaling、evaluation/faithfulness |
| cs.CV/RO | vision-language/MLLM、multimodal、Diffusion/denoising/flow、生成 codec、alignment、Gaussian/3D、world model、VLA、robot policy/sim-to-real；不扫领域应用 |
| cs.AI/MA | agent/workflow、tool、planning、search、test-time、state/replanning、RL/curriculum、协作与 typed feedback |
| cs.DC/AR/PL/OS/PF | distributed training/collective、GPU/CUDA/tensor core、GEMM/low precision、compiler/fusion、accelerator、execution graph、cache、排队、功率／device profile |
| cs.IR | retrieval augmented、RAG、rerank、retriever、embedding、文档模态、证据效用与可靠性 |

映射 New #1–448、Cross #449–531 与 Replacement #532–862，标题信号、同义项与具名补检均在该停止点内。词簇先给线索，再读完整题摘；另用标题不命中而摘要含多条主题线索的条目补检查漏，实际恢复 CoKV #18、Monkeys #47、PICASO #59、Training Wheels #107、SysDPO #109、RankCoT #193、CoT 粒度 #248、Causalizing CoT #346、SA-Softmax #358。不以词命中数称已审篇数；版内跨类以 arXiv ID 合并，已知机构公告/博客/GitHub/会议稿仅作实际版本与证据分责。非项目题名明确范围外时不需要再读方法和同义项；安全及暂停项不展开。

### 替换、旧稿和纠错

- `2407.00550v2` [Ethereal](https://arxiv.org/html/2407.00550v2) #609；[v2 提交历史](https://arxiv.org/abs/2407.00550v2) 02-25 18:59:04Z，Replacement 才是公开证据。对比 [v1](https://arxiv.org/html/2407.00550v1)；v2 §3.3 与 §4 Fig. 7 新增故障恢复条件和模拟对照，保留而不重复首稿。
- `2502.13662v2` #785；[精确 v2](https://arxiv.org/html/2502.13662v2) 对 [v1](https://arxiv.org/html/2502.13662v1)：受影响的是有界支持/no data noise 的误差指数和证明，不重列一般尾部假设。
- `2501.17187` #744 [withdrawal](https://arxiv.org/abs/2501.17187)：作者确认实验建模错误影响 Discussion；该版本不评分、不采用。按 arXiv ID 在 Books 中查，无现成引用依赖；不从旧版本补回被撤主张。
- `2410.04081` Epsilon-VAE #657：[v2](https://arxiv.org/html/2410.04081v2) 与 [v3](https://arxiv.org/html/2410.04081v3) 的 article 内段落、标题与图表说明（121 项）相同；榜单的 SD‑VAE 对照是此前 v2 的增量，不是本窗 v3。
- `2502.12115` SWE-Lancer #774：[v2](https://arxiv.org/html/2502.12115v2)／[v3](https://arxiv.org/html/2502.12115v3) 归一段落、标题和图注后唯一文字差额在致谢中增加命名来源；不重复评估，也不重新核安全样例。
- `2502.04420` KVTuner #755：[v2](https://arxiv.org/html/2502.04420v2) 已有 [v3](https://arxiv.org/html/2502.04420v3) §6 的 Table 6 GPQA 与 Table 7 L40 吞吐，v3 重组设置/附录，表 6 标题更正科学/数学用词，不由此推新的同硬件收益。书中已有 cache error proxy 讨论，不添加历史。
- `2407.00047` QLM #608：[v1](https://arxiv.org/html/2407.00047v1) 与 [v2](https://arxiv.org/html/2407.00047v2) §8 皆有单/多模型、对照及既存生产路由提及；v2 明确以 50 A100、Poisson 合成到达、ShareGPT 和固定到达率描述可比性，并声明 20s SLO 下不交换模型。作为旧结果的适用范围，不假称实际生产流量、全新路由或重新评分。
- 普通收录/轻改层代表：xFinder #585、NV‑Embed #593 的会议标签不改首发；VPNeXt #812 作者标记 minor fix。LaTIM #800 与 Mobile-Agent-V #820 的当日替换不凭编号当新机制，Mobile-Agent-V 的移动端执行不展开越权路径；DICEPTION #823 的原页面保留方法家族身份，不从 Demo 链接反推额外指标。Book 判断只针对为本次采用的明确增量。
- `2502.18326` CLIP Frequency #383：[本窗 arXiv](https://arxiv.org/html/2502.18326v1) 的对象共现缺失、独立训练频率预测已出现在 [NeurIPS 2024 作者 workshop 稿](https://openreview.net/pdf?id=NDXoM1wYgl) 的可见首两页。Forum/直接 PDF 现为 challenge，无法可靠确认较晚 §3.3 synthetic control／附录度量是否是独立新增；不当首发，仅保旧精确相应页或官方版本对照的定点恢复。
- `2502.18443` olmOCR #436：作者 [Ai2 首发原件](https://allenai.org/blog/olmocr) 标 02-25，[项目发布记录](https://github.com/allenai/olmocr#news) 亦称 02-25 初次 public launch，作者模型 [0225-preview commit](https://huggingface.co/api/models/allenai/olmOCR-7B-0225-preview/commits/main) 有 02-25 00:55:05Z（仅支持 artifact 身份，不当独立公开证明），与 [02-26 Daily 的首发](../../26/README.md) 去重。02-26 公告的 [v1 §5.3/Table 6](https://arxiv.org/html/2502.18443v1#S5.SS3) 有单独下游等 token 对照：仅收评价差量，不回填或重复权重、锚点、渲染及人评。
- `2502.18449` SWE-RL #440：官方 New/作者 [GitHub](https://github.com/facebookresearch/swe-rl) 身份相符；保留作者 arXiv v1 当日机制，窗内仓库修订或后来的会议程序不重计。可见提交时间不足以把未证明公开的初树归前日。
- `2502.18403` Kitsune #410：定点作者同名原稿、后续会务和 arXiv；[作者站可检索稿](https://nealcrago.com/wp-content/uploads/Kitsune_arXiv2025.pdf) 指向同一 2025 文本，未见具时间依据的更早公开核心，不凭稿件日期标签提前。

### 代表性排除

- #1 `2502.17439` 的 LLM 目标是产生普通 microservice trace，不是 AI serving 的新测量/执行机制；#5 `2502.17443` 给企业 API 概念框架，未有可分责的执行对照；#29 `2502.17516`、#57 `2502.17601` 归纳已有解释方法；#39 `2502.17535` 假设未以可核实验改写压缩选择。
- #82 `2502.17651` 特定绘图任务的多阶段协调；现有题摘和定点信息未立通用预算/校验差额。#167 `2502.17844` 的 KAN toy／ODE 没有足够机制证据改变本书的 LLM FFN 路线；#169 `2502.17848` 的 Exact Match/长度和反思例子没有反思阶段的受控因果对照。#196 `2502.17898` 即有 model checking 拼接、n=12 主观可用性不证明模型语义编译正确。#199 `2502.17903` 初步能耗估算、参数与设备核不足，不成为硬件测量和可比性证据。
- #298 `2502.18139` 多跳 planner 与改写后的搜索器是面向已知单/多跳集的组合，主要结果未匹配总体搜索预算；#330 `2502.18209` 在论文榜单场景未建立可比性/分母对齐的机制。只做视觉／语言任务应用的其他条目按明确范围收窄；不从领域科学或可能有害任务的技术题名推方法。
- 安全代表：#52 `2502.17591` 仅可隔离的效用与输出保护主张在题摘层未建立独立隐私边界，不采用宣传比例；#40、#160、#277、#362 是以攻击或不可隔离能力为主体，不读复现/操作，不以排除等于否定其风险。航空导航线索 #263 不取得相关操作配方；范围外分子与 DNA 项不追查正文。

## 机构目录和同日具名事件

- OpenAI [RSS](https://openai.com/news/rss.xml) 筛 02-25 至 02-27 夹窗：`Tue, 25 Feb 2025 10:00:00 GMT` Deep research System Card、`Thu, 27 Feb 2025 12:00:00 GMT` GPT‑4.5 System Card，不把后者迁入。Research 只查模型、训练和报告。
- Anthropic [Research](https://www.anthropic.com/research) 与 [Newsroom](https://www.anthropic.com/news?subjects=alignment) 的关联数据出现 02-24 Claude 3.7、02-27 policy 条目；日标签保原精度，完整历史 research 主题切片未恢复。
- Google 查 [Research Blog 02 月](https://research.google/blog/2025/02/) 的 19／28 日邻接、[DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 定点到 [Partition Tree Weighting](https://deepmind.google/research/publications/134306/) 02-26：完整摘要是在非平稳 Bernoulli bandit 中推广通用编码与控制，没有大模型/训练或基础设施证据；另查 [Research Pubs](https://research.google/pubs/) 只主线，未取得连续日切片。独立 OpenReview 定点不触碰指定家族。
- Meta/FAIR [Research](https://ai.meta.com/research/) 到 [Blog p6](https://ai.meta.com/blog/?page=6) 的 02-19／28 日相邻。已找到同日 SWE-RL 作者家族，仍缺历史完整 FAIR research 目录。
- [Qwen RSS](https://qwenlm.github.io/blog/index.xml) 的 QwQ-Max-Preview 为 `Tue, 25 Feb 2025 02:00:04 +0800`，对本窗是窗外；按近窗相邻条目停止。Moonshot [Kimi](https://platform.kimi.com/blog) 02-19 MoBA／03-03 Muon，已知作者 Moonlight 同期原始报告和提交分开处理，不以再次著录改日。
- Seed [论文 p60](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=60&order_desc=true) 使用 `x-tt-locale: US`，15 条后端记录、`next_page_token=80`。窗口行是 ID227 `PublishDate=1740499200000`（北京 02-26 00:00 的目录日期），链 [2406.05127](https://arxiv.org/abs/2406.05127)。两侧 02-25 字段 `1740412800000`（ID219 X‑NeMo / ID223 SDD），02-27 `1740585600000`（ID120 Comet / ID194 SuperGPQA）。[p80](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=80&order_desc=true) 首 ID202 为 02-17；本窗被 p60 相邻字段直接夹住，p80 仅校停止。技术 Blog [type2 p20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&count=20&page_token=20&order_desc=true) 18 条，ID2455 02-25 / ID2439 02-12 相邻，无本日记录。SeTok 作者 [v1](https://arxiv.org/abs/2406.05127v1) 在 2024-06，v4 的 `2025-02-26 02:55:53 UTC` 是提交、按日程最早公开在北京 02-27；Seed p60 是无版本 arXiv 链接，无法证明当日有新 v4。OpenReview [具名 ICLR forum](https://openreview.net/forum?id=n64NYyc6rQ) 反爬，不将收录和相同正文当实质首次公开；实际新版本由对应日报处理。
- [智谱 Research](https://www.zhipuai.cn/zh/research) 首屏见 2025-12，官方英文/旧路径、新发布说明和目标时段历史快照均未恢复北京本日论文目录；[百度文心技术博客](https://ernie.baidu.com/blog/zh/) 迁移，当前研究入口近年历史不达本窗，且季度原披露的 ERNIE 4.5/X1 在 03 月。MiniMax 中英/Agent 目录与两侧公告已定位，无法从现目录断言本窗有无；MiMo 官方仓实体状态 `2025-04-26T09:31:17.000Z` 晚于本窗。均只定点模型/系统发布，搜索无确证时记限制。
- DeepSeek [官方 day 3 索引](https://github.com/deepseek-ai/open-infra-index#202502-open-source-week) 与 DeepGEMM [零父提交](https://github.com/deepseek-ai/DeepGEMM/commit/a6d97a1c1b48a7a9d7994d0e155ee6f11d0a3f07) 配合 [官方外部 issue #1](https://github.com/deepseek-ai/DeepGEMM/issues/1) 在 02-26 的最早可见线程时间 `2025-02-26T01:33:19Z`，后续多条 NONE 外部响应及 [当日历史](https://github.com/deepseek-ai/DeepGEMM/commits/main/?until=2025-02-26) 同向。零父作者/提交 `2025-02-25T22:52:41+08:00` 只说明准备时间；repo 实体更早也不证公开。采用初树正文和当日工件，Hopper/H800、NVCC 12.8 的局部结果不回填后来的 FP4、Blackwell 和 backward。
- Amazon [直播](https://www.aboutamazon.com/news/devices/amazon-2025-devices-alexa-event-live-updates?p=alexa-connects-to-thousands-of-services-and-devices-to-take-action-for-customers) 发布段 `2025-02-26T15:36:21.490Z`，技术叙述段 `2025-02-26T15:45:04.315Z`，北京仍为 02-26。直播只说明模型无关选择和服务连接，未给路由方法、权限边界或可比评价；不纳入候选。另 [技术文](https://www.aboutamazon.com/news/devices/new-alexa-tech-generative-artificial-intelligence) JSON-LD 原字段 `datePublished=2025-02-26T16:46:17.233Z` 已为北京 02-27，不回填。

## 复核边界

首批、次批和限定的同义补检向非作者发送候选与代表排除做 PRE。根据校准补核反思阶段、edge 语言负载、期内改动、外部权限隔离、PICASO 的全排列/循环排列及 QLM 的 SLO 设置。所有候选的实际证据位置与处置在日报 §4；除 §5 的外部保留项，不再用新一轮无界搜索验证全市场没有遗漏。
