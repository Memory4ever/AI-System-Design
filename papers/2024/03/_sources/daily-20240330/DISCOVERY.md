# 2024-03-30 Daily：发现、身份和排除依据

单日恢复：北京时间 2024-03-29 ～ 2024-03-29；2026-12-03 CST 复核历史原件。仅扫描 Daily 与实际触发的按需入口。

## 公告底本与停止点

- [arXiv CS 日期公告原件](https://web.archive.org/web/20240329190813id_/https://arxiv.org/list/cs/new)：Internet Archive 保留的官方 `/list/cs/new` 原始 HTML，抓取 `2024-03-29 19:08:13 UTC`，原页标题 `Fri, 29 Mar 2024`；抓取时点不是公告发布时间。公告常规的美东周四晚批次转换为北京时间周五，归属依据是这个底本的公告分组及日期，不按各 abs 的 submission date。当日 New 385 / Cross 48 / Replacement 251 是原页宽表计数，不是候选数或逐篇复核数。SHA-256：`474df80f587abb1a0c3f61e82c6908ec8799746e4478e51debf79d1cca61cd72`。从首项到 Replacement 尾项只作下述带主题限制的检索与补检；无下一分页，不用 Catchup。
- 先扫三组相关题名及分类，按 arXiv ID 和事件分组去重。核心 `cs.CL/LG/DC/AI`：language/foundation model、transformer、pretraining、checkpoint/merging、MoE/expert/activation routing、quantization/PEFT、preference/reward/length/online、CoT/clarification、representation/circuit/recall。并覆盖 `cs.CV/RO` 多模态/视觉语言、音视、diffusion/denoising/video generation、VLA/机器人 primitive 与仿真，`cs.AR/PL/OS/PF` 硬件、低位宽非线性、张量/并行、运行时与评估，`cs.IR/MA` reranking、RAG、可答性与多 agent。短名或异名补检包含 Sparse Feature Circuits、LocCa、TextCraftor、Model Stock、RAIL、Dataverse、WaterJudge、RH20T-P。Cross 条目只作同主题查漏；没有将类表全量纳入审阅。
- 对边界题读原公告的完整摘要；对通过贡献门槛的条目另外核精确版本方法、对照、关键限制，以及当前 abs 的提交记录与备注是否标注纠错/撤回。Replacement 的摘要栏通常省略，以当前记录确定当日版本，围绕会变更原结论的段落或表格定点比较；不能按后续版本最新注释倒推本次修订，也不把投稿日和版本号当新增贡献。

## 机构入口与限界

| 来源 | 实际检查界线及结果 |
| --- | --- |
| OpenAI | [研究入口](https://openai.com/research/) 与 [官方 RSS](https://openai.com/news/rss.xml)（从 04-02 Harvey、04-01 Oscar 与 Instant ChatGPT 到 03-28 Zelma）；唯一当窗对齐披露为 [Voice Engine 受限预览](https://openai.com/index/navigating-the-challenges-and-opportunities-of-synthetic-voices/)。RSS 原字段 `Fri, 29 Mar 2024 00:00:00 GMT` 与文章署日同日；整点为 RSS 字段，不宣称检测到实际公开时钟。这是公开披露合作方预览的事件，非底模研发时点或普遍可用。 |
| Anthropic | [Research](https://www.anthropic.com/research) 及 [官方对齐/新闻入口](https://www.anthropic.com/news?subjects=alignment) 的 03-25 测试政策、04-02 发布边界；日期与 topic 限制在模型/Agent/可靠性，未见 03-29 对应原始正文，不检查窗外项的攻击机制。 |
| Google | [DeepMind Blog](https://deepmind.google/blog/?page=9) 的 03–04 月相邻条目与 [Google Research 3 月归档](https://research.google/blog/2024/03/) 的 03-29 条目；[天气集合预报](https://research.google/blog/generative-ai-to-quantify-uncertainty-in-weather-forecasting/)为既有生成范式的气象应用，AI for Science 暂缓。[Long-form factuality](https://deepmind.google/research/publications/85420/)署日 03-27；LocCa 作者稿采用 arXiv 同家族证据。[Gecko 索引](https://deepmind.google/research/publications/85521/)署 03-29，但两个正文链接均指向 [arXiv:2403.20327](https://arxiv.org/abs/2403.20327)，03-29 17:56:40 UTC 是提交值；[官方 04-01 New 快照定点 ID](https://web.archive.org/web/20240402020025id_/https://arxiv.org/list/cs/new)与 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2403.20327) registered `2024-04-01T02:11:17.000Z` 将这份正文归到后窗，除非取得其独立更早的完整作者发布。 |
| Meta / FAIR | [Research](https://ai.meta.com/research/) 至 [Blog 历史页](https://ai.meta.com/blog/?page=8)、[日期与 CVPR 公开目录](https://ai.meta.com/results/?content_types%5B0%5D=publication&filter_locations%5B0%5D=CVPR&sort_by=most_recent)按 03-29 / 基础模型和多模态原件查漏；[G-HOP](https://ai.meta.com/research/publications/g-hop-generative-hand-object-prior-for-interaction-reconstruction-and-grasp-synthesis/)署 03-29、有摘要与 CDN 正文入口，但 CDN PDF 当前不可读；[作者项目页](https://judyye.github.io/ghop-www/)无同正文首公开日期、链接 [2404.12383](https://arxiv.org/abs/2404.12383) 属 4 月版本，CVPR 正式稿不能回填为 03-29 的精确原件。另触发 [xFormers tag v0.0.25.post1](https://github.com/facebookresearch/xformers/releases/tag/v0.0.25.post1)：release 页 `relative-time.datetime=2024-03-29T14:05:53Z`，属于北京时间 03-29 的 release 声明；[PyPI](https://pypi.org/pypi/xformers/0.0.25.post1/json)最早 wheel upload `2024-03-29T16:19:46.279410Z` 属北京时间 03-30，不能合并为本日安装能力的证据。 |
| Qwen | [Blog p.8](https://qwenlm.github.io/blog/page/8/) 达到 04-02 MoE 与归档所列 03-28 Qwen1.5 边界。Qwen1.5 正文是旧发布家族，列表的日期与同家族精确初版不能互代；未确认目标日新增可核验事件。 |
| DeepSeek | [官网](https://www.deepseek.com/) 与官方 [DeepSeekMoE](https://github.com/deepseek-ai/DeepSeek-MoE)、[DeepSeek LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 年初家族定点核；不将署 DeepSeek 作者的外部论文或使用 DeepSeek checkpoint 的消融重计为官方 03-29 发布。官网未独立恢复 2024-03-29 的完整研究历史切片。 |
| Moonshot | [Kimi 平台 Blog](https://platform.kimi.com/blog) 与 [MoonshotAI](https://github.com/MoonshotAI)，按 2024-03-29/长上下文与 Agent 项定点查；历史原目录未能覆盖 2024-03-29，不把当前 app/平台归档当日目录。 |
| 腾讯混元 | 遵守暂停授权，不请求、扫描或拿转载恢复。 |
| Z.ai | [官网 Research](https://www.zhipuai.cn/zh/research)、[zai-org](https://github.com/zai-org)、[官方发布记录](https://docs.z.ai/release-notes/new-released) 的日期/GLM 模型机制切片。只计本日可见目录，无定点命中；若目录未给具体时间，不把条目更新日期当首发。 |
| 字节 Seed | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[ByteDance-Seed](https://github.com/ByteDance-Seed) 可见有界 2024 切片。已有缓存仅能解析论文目录 47/52 与研究页 2/31（页面动态结构）；主题/年月匹配和官方链接查漏没有补齐未返回的条目，不能据此断言零命中或完整目录。 |
| 百度 ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 的模型/方法、目标日期补检；无当日确定稿。从可见博客载荷只能证明当前页面及近条目，不能复原 2024-03-29 历史技术目录。 |
| 小米 MiMo | [MiMo 官方项目](https://mimo.xiaomi.com/) 与 [XiaomiMiMo](https://github.com/XiaomiMiMo) 的系列首发在 2025，本日注册表所指系列尚不存在。 |
| MiniMax | [英文技术博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[MiniMax-AI](https://github.com/MiniMax-AI) 的标题和 2024-03-29 定点官方检索；无可确认当日原文，当前目录不足以证明历史切片没有发布。 |
| 按需 | 查到 [MLPerf Inference v4.0](https://mlcommons.org/2024/03/mlperf-inference-v4/) 原公告 03-27，并非 03-29。论文的 NAACL/CVPR/ACL 等后续接收标签不是本日会议批次。未触发未列的会议批次、系统主要版本/协议或数据测量协议；暂停的 OpenReview 指定条目及等价不可分证据不访问。 |

## 局部排除与安全边界

下表不是所有宽表条目的清单；只列题摘边界、需明确分层复核或具有修订/安全信号的处置。

| 身份 | 当日处置 |
| --- | --- |
| [2403.18872](https://arxiv.org/abs/2403.18872)、[2403.18969](https://arxiv.org/abs/2403.18969) | DeepView 应用到 BERT 的已有解释方法迁移、以及从概念到实现的综述；无足以使主线的机制/操作选择改变的新增证据。 |
| [2403.18932](https://arxiv.org/abs/2403.18932)、[2403.19101](https://arxiv.org/abs/2403.19101) | 主题/政治立场与词汇极性切片、现有图像生成质量打分的度量建模；早期特定标注基准的改善并不单独识别可跨任务的可靠性边界。 |
| [2403.19016](https://arxiv.org/abs/2403.19016)、[2403.19257](https://arxiv.org/abs/2403.19257) | 前者以已有层切分为固定结构做车路网络仿真资源优化，非新 LLM runtime；后者为一般科研基础架构函数联邦，非 LLM 执行/部署机制。 |
| [2403.19181](https://arxiv.org/abs/2403.19181)、[2403.19021](https://arxiv.org/abs/2403.19021)、[2403.19347](https://arxiv.org/abs/2403.19347) | 推荐 listwise 目标/ID 学习/点击预测针对推荐指标，题摘要不直接证明通用 RAG 的证据选择或生成系统机制。 |
| [2403.18938](https://arxiv.org/abs/2403.18938)、[2403.19511](https://arxiv.org/abs/2403.19511)、[2403.19031](https://arxiv.org/abs/2403.19031) | 医疗领域转写/分类/合成文本应用；不由基础模型工具名重新引入当前暂停的领域研究。 |
| [2403.19340](https://arxiv.org/abs/2403.19340)、[2403.19318](https://arxiv.org/abs/2403.19318)、[2403.19454](https://arxiv.org/abs/2403.19454) | Dataverse 的块接口与演示具实用价值但没识别 ETL 一致性、资源权衡或对照边界；办公表格任务及文档 QA 数据集不凭指标、语言/场景扩张入选。 |
| [2403.19050](https://arxiv.org/abs/2403.19050) | 过拟合 MAE 以训练重建损失侦测人为 modified dataset 的复制，未建立真实生成的独立误报/检出对照；保留受限直接研究 [2403.19593](https://arxiv.org/html/2403.19593v1) 的另一评价命题。 |
| [2403.19267](https://arxiv.org/abs/2403.19267)、[2403.19275](https://arxiv.org/abs/2403.19275)、[2403.19253](https://arxiv.org/abs/2403.19253) | 游戏模拟/人设和情景设置、或传统多 Agent RL 协作图；不凭场景多或认知术语推断真实工具执行契约。 |
| [2403.18920](https://arxiv.org/abs/2403.18920)、[2403.18957](https://arxiv.org/abs/2403.18957)、[2403.19254](https://arxiv.org/abs/2403.19254) | 只核可分离保护目标：特定图像版权/内容分类、归因与保护机制不能外推平台安全；不采可复制攻击、规避或危险工作流。 |
| `2402.01786`（Replacement） | 真实军事行动规划，不展开材料的实现、评估指南或流程；不采入候选、证据和 Books。 |
| [2311.06958](https://arxiv.org/abs/2311.06958)、[2403.16898](https://arxiv.org/abs/2403.16898) | 前者当期明确记为错误上传且天气预报超范围；后者作者说明仅改版面。均不作为主线机制或安全证据。 |
| [2403.11687](https://arxiv.org/abs/2403.11687) | 公告明确指出一般非光滑隐式微分的导数乘积假设被撤去；这是通用数值优化结论，未给本道路图的语言/基础模型配置、训练状态或对应采用链，保留纠错信号但不把普通梯度训练结论与其混同。 |
| [2403.19649](https://arxiv.org/html/2403.19649v1) | GraspXL §3、§4.3–4.4 证实在特定手抓仿真 curriculum 下，抓持成功率与各执行目标偏差可能不同；没有新 VLA 语言控制接口、跨感知—规划—控制的信用路径或 foundation/世界模型选择反证。限定抓取控制研究，不把目标裁判重复包装成系统贡献。 |
| [2403.19305](https://arxiv.org/html/2403.19305v1) | MATEval §3–4 有组合消融，但所选故事评测仍未使同基础模型、同生成/通信预算下的多角色讨论对比独立评委有可归因的差额；其建制不足以替代评价独立性或批准多 Agent 必要。 |
| [2403.18827](https://arxiv.org/abs/2403.18827)、[2403.18958](https://arxiv.org/abs/2403.18958)、[2403.19062](https://arxiv.org/abs/2403.19062)、[2403.19063](https://arxiv.org/abs/2403.19063) | 认知架构对应图、发布检查清单的灰文献综述、专用仿真边例生成、图超边预训练方法分别无可证主线新增机制或比较；不凭流程结构、GenAI 标签、普通控制/RL 或文字条件入选。 |
| [2403.19103](https://arxiv.org/abs/2403.19103)、[2403.19235](https://arxiv.org/abs/2403.19235)、[2403.19646](https://arxiv.org/abs/2403.19646) | 不扩大到黑盒安全控制绕过、人脸编辑实现或遥感应用工具链；可分离的新设计边界不足，不援用操作细节。 |

## 版本信号的局部关闭

- 重要修订在报告 §3–4 的八个版本：`2306.17563v2`、`2401.01286v4`、`2403.14472v2`、`2403.12031v2`、`2312.07360v2`、`2312.02051v2`、`2311.09363v2`、`2311.09336v2`。以当日 Replacement 分组配版本历史锁定；首稿只用来定位被修正的段/表，不重开首审或搬已入选日期。首次与修订总数分别在报告 §1 计数。
- [LISA v2](https://arxiv.org/html/2403.17919v2)：与 [v1](https://arxiv.org/html/2403.17919v1) §3.2、表4 定点比较，加入使用说明与计算条件文字，Llama2-7B full FT 的 MT-Bench 汇总 5.10→5.18，子项不变，LISA 5.42 不变。已收 v1 的 [03-28 判断](../../28/README.md)不使用旧的均值数字来建立机制，故这次不重列重要修订与第二份评分。
- [Adaptive-RAG v2](https://arxiv.org/html/2403.14403v2) 与 v1 方法、表实值保留原组，摘要修饰不改变 Reader 相对的三路 cutoff；[Retrieval Helps or Hurts v3](https://arxiv.org/html/2402.13492v3) 与 v2 四组机制论点及主表无有效对照改动；[Unimodal Bias v2](https://arxiv.org/html/2403.18346v2) 与 v1 中的主评估表不变，Intro 瘦身不改干预选择；[Oh! We Freeze v2](https://arxiv.org/html/2403.18159v2) 与 v1 的主要量化/蒸馏实验表不变，定位正文转会议版本；[SSM Diffusion v3](https://arxiv.org/html/2402.05608v3)、[ACT-Diffusion v3](https://arxiv.org/html/2311.14097v3) 与前版的主方法/评价表不因修改引文措辞重审。
- [Prompt Risk Control v2](https://arxiv.org/html/2311.13628v2) 与 v1 的有限样本条件、校准算法与主要表对照未见撤改；§5.3 新增医学摘要说明，不拿该段的领域应用变化回填通用风险证书。不采可复制有害流程。其余老家族如 2212.08635、2212.08686、2305.12612、2306.03799、2308.16682、2310.19056、2311.09682、2311.15596、2311.17216、2312.03596、2312.07330、2312.11598、2401.00365、2401.16456、2402.08714、2403.14760、2403.15268、2403.16097、2403.16385、2403.17752、2403.18361 在当日分组与版注只作 scope/异常筛查；无与本日报已采用命题挂钩的纠错或变化线索，未无差别逐版读全文。
