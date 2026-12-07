# 08-27 · Newton 非作者独立附录：C/D 与日频停点

复核者：Codex（Newton，本日非作者）。窗口仅 **2025-08-26 BJT**，即 `[2025-08-25T16:00Z, 2025-08-26T16:00Z)`。换日已重读磁盘 AGENTS、Prompt、研究合同、来源清单、Report 合同和 ROADMAP/State 本日范围。按[实际交接](AUTHOR_TAIL_20261123.md#2026-11-24-续跑与分批交接)只接 C（10）与 D（9）及日频停点；[现有 A/B 回执](INDEPENDENT_EVIDENCE_20261124.md)由原复核者维护，不重做 15 项、既有首批准入或正式撤回。只对[实际日报 §3/4](../../27/README.md#3-候选与判断)与必要原件，不签整日、不写 Books。

日期核对：在[本地官方原榜](arxiv-cs-20250826-official.html)定点配对 C 的 8 个、D 的 9 个 New 榜位/ID，下表均为 08-26 公告的精确 v1，不用提交日期；两个非 New 事件按各自原件。沿用已有 869/78/517 的原始分母，不重复全榜计数；作者主题止于 New/Cross #947 与具名 Replacement 信号，不将题名命中当全文或无遗漏。5–6 分按标准域定点读机制、对照、成本与限制，不读整版；Seed 只深入固定修订。只签良性可分离结果。

## C 批 10 项

8 项证据在原处置下可采；#93、#820 有具体措辞需改，原评分、日期及「仅报告」处置不必变。下述章节为判断所对照的知识边界，不是建议同时写多个 owner。

| 项 | 固定原件与独立判断 |
| --- | --- |
| #5 [TMA-Adaptive FP8 Grouped GEMM v1](https://arxiv.org/html/2508.16584v1#S2) | **6，标准可采。** §2.2–2.3 的 descriptor pool 与残块双搬运有受限重叠，仍需 `block_N` 为 64 的倍数并对齐 scale 地址；不是「TMA 无对齐约束」。§3/Fig. 2 用随机分组的 H800 8K–64K、4–32 组，同 DeepGEMM+Triton padding 比组合操作，1.7–20.4%，输出只在这些测试形状 bitwise 一致。残块回写成本随 N，不能外推小 decode 或模型端到端。不改 `INFER-TENSORRT-LLM` Ch49 的形状门。 |
| #46 [Equinox v1](https://arxiv.org/html/2508.16646v1#S7.T1) | **6，标准可采。** §3 的用户计量与资源计量做归一后组合；§7.1/7.4 同合成台架的 VTC 1505.13、VTC+Single 3344.00、VTC+MoPE 1390.00、Equinox+MoPE 865.62 是最大累计**加权服务差**，并非 Jain/TTFT。只有同 VTC 的臂可看预测器替换方向，大模型回放另组；换负载、权重、预测器成本都另验。不改 `INFER-SCHEDULING` Ch56。 |
| #93 [Systematic Characterization of LLM Quantization v1](https://arxiv.org/html/2508.16712v1#S8.SS1) | **6，标准证据可用，改数据角色才可签现稿。** §8.1 报 H100 277、A100 172 为**基准数据源池**，不是每个 XGBoost 训练集；随机拆分、去 HumanEval 和跨 GPU 保留任务分别变分母。14.9% 是受限同域，73.1% 在 H100+部分 A100 训练、A100 ShareGPT 测试中，混有任务差异。§7/Fig. 10 A100 不能代 H100 的 FP8 臂；不从能耗遥测、这一预测器或单个配置改 Ch49。 |
| #126 [Interpreting the Effects of Quantization v1](https://arxiv.org/html/2508.16785v1#S4.SS5) | **5，标准可采。** §3.3/§4.5/Fig. 4：同模型 BoolQ 激活按相关阈值 ≥0.8 汇总；Phi-2 全精度→8 bit 907352→748867，Llama-2-7B 21644→24124，方向反；bitsandbytes 4/8-bit 算法也不同，不当只改位宽或等尺寸跨模型比较。无剪枝干预、长生成或部署实测，不改 `PLATFORM-EVALUATION-SYSTEM` Ch66 代理/因果边界。 |
| #441 [Retrieval Capabilities Scale with Pretraining FLOPs v1](https://arxiv.org/html/2508.17400v1#S3.SS5) | **6，标准可采。** §3.1–3.5 同 MS MARCO 微调及 BEIR 精确余弦；125M/1.5T 与 1B/25.2B 在平均 BEIR 接近，按作者的 `6NT` 粗估小模型约花 7.44 倍预训练 FLOPs。是参数与预训练数据可换的局部点，非等算力、索引成本或后续生成保证。不改 `WORLDVIEW-SCALING-LAW` Ch7。 |
| #534 [HERO v1](https://arxiv.org/html/2508.17588v1#S3.T1) | **6，标准可采。** 浅层按 patch 刷新，深层跨去噪步外推。Aether 的 M=2 速度**列** 1.73×、Img. Qual. 同为 64.21，但 subject/background/motion 列已退；M=3 的图像质量 61.92，且 FoRA M=2 速度列更快、画质更低。显式保速度列不作延迟倒数，缓存/刷新费及 VBench 不代真实状态。不改 `MULTIMODAL-WORLD-MODELS` Ch25。 |
| #820 [AdLoCo v1](https://arxiv.org/html/2508.18182v1#A1.SS3) | **6，机制表述需改。** §4.2 不是一过显存上限即累积：所请求 batch 超过 `n×max_batch` 才切（论文 `n=2`），中间区间保受限 batch。附录 Algorithm 3 把 `H` 作为输入，无自适应修改 `H` 步骤；§3 标明算法是在固定 local steps 的 DiLoCo 路径上加入本地 norm-test 批调、训练器合并、累积切换。§3 候选表的「外层同步间隔随批量累积调整」应改为「在外层步中按请求批量调本地计算与累积并重配训练器」；累积跨单位的通信命题另限 §5 假设。§6 四逻辑设备共一张 A100 80GB、MicroLlama/FP16，非跨 GPU 网络或固定等 tokens 的收敛证明。不改 `TRAIN-DISTRIBUTED-TRAINING` Ch36。 |
| #865 [InternVL3.5 v1](https://arxiv.org/html/2508.18265v1#S3.T18) | **6，标准可采。** §2.1/2.5 与表 17–18：视觉编码分离和 256/64 token 分配不是同一变量；38B、896、语言端 8×A100、发压 16/s 的 2.71→5.06→10.97 是 DvD→联合工作点，4.05× 非单 ViR、等总 GPU 或 SLO。8B 的 Overall 80.2→79.8 与 DocVQA 92.3→91.9 分列；[作者同日发布](https://internvl.github.io/blog/2025-08-26-InternVL-3.5/)不把报告内 Flash 试验当当天 Flash 权重已发。不改 Ch23 的表示、Ch56 的执行分界。 |
| [Wan2.2-S2V-14B 正式发布](https://github.com/Wan-Video/Wan2.2#-latest-news) | **5，标准可采，补同期正文依据。** 08-26 官讯与[固定卡改动](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B/commit/82f1693ddaa6b502081e11f803161586fece58ce)属公开发布事件、不是权重预上传。复用上一轮已实际取回并与 arXiv v1 对读的[作者 PDF 原始档](https://web.archive.org/web/20250826140224id_/https://humanaigc.github.io/wan-s2v-webpage/content/wan-s2v.pdf)：至迟 08-26 22:02:24 BJT 可公开取完整同核心正文，非精确首时。应把技术报告并入同一 08-26 家族说明；arXiv 的下一天公告不另计，08-26 提交戳不作公告。良性 §3/Fig. 5–6 的跨段是条件/定性比较，不能从单人 EMTD 表代长段、拒绝仿冒或同费；沿用 FramePack 非新发明。不改 `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24。 |
| Seed-OSS [Instruct](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/commit/497f1dca95ebdec98e41d517b9f060ee753c902f)／[Base](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base/commit/866afe247a1b86c297a2343900a6aa63747d2a67)／[Base-woSyn](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base-woSyn/commit/0788e4252b6a1d3a6fa8c3b256354982b592a1bb) | **窄重要修订可采，不重复评分。** 三份固定 `.diff` 实取只动 README/Jinja，三卡同一横向评测行与数据说明修订；旧表第一列 50.3、新表 1.16 不按同协议性能退化。Instruct 零预算生成前缀实际现在闭合，两个 Base 新增独立模板（含零预算处理）；未动权重，未证明运行时强约束或任意消费者会用新模板。官方 commit 02:33:00/44/26Z 均在本窗，一个家族事件；不改 Ch20/66。 |

## D 批 9 项

9 项均完成针对原采用命题的标准定点复核，建议仍仅报告。#38、#811 可按下列范围补清分母与成本；不把良性切片升级为执行资格、专业建议或安全保证。

| 项 | 固定原件与独立判断 |
| --- | --- |
| #33 [Learn to Memorize v1](https://arxiv.org/html/2508.16629v1#S5.T2) | **6，可采。** §4 与 §5.1/5.3 实核读、聚合、写入与采样条件；HotpotQA-fullwiki 的 Llama-3.1 Hard 非优化/off/on=.2478/.1416/.2920，GPT-4o-mini 的默认/on 同 .3274、Easy 的 on 还更低。off/on 并非只切分布且未配生成与重采总费；不改 `AGENT-MEMORY` Ch77 的写入职责。 |
| #38 [Cognitive Decision Routing v1](https://arxiv.org/html/2508.16636v1#S6.T1) | **5，可采窄口径。** §IV 从分析器到一次 fast/slow 路由，不是持续调度。表 I 78.9→81.4、342→226 与表 II 去不确定性 76.2 为作者报告；§V 的**混合题集**含事实/计算和专业判断，表 I/II 没拆出可单签的良性分项，不能把总表当良性子集、专业效果或服务 GPU 账。特征提取／预算未核，不改 `INFER-SCHEDULING` Ch56。 |
| #352 [SSFO v1](https://arxiv.org/html/2508.17225v1#S4.T1) | **6，可采。** §3 同生成器构造有/无证据的对比，并用复合目标与参数回答组偏好；不是额外线上判别器或对所有检索文档照单全收。表 1 Llama-3-8B MemoTrap 73.60→76.28→78.38，NQ-Swap 基础版 81.23 低于 Context-DPO 82.76；不同偏好来源/人工成本，不能归因到一个 DPO 项。证据服从不代事实正确，不改 `AGENT-RAG` Ch76。 |
| #463 [TreePO v1](https://arxiv.org/html/2508.17445v1#S3.T2) | **6，可采。** §2 树采样与树 advantage 分开；表 2 同 More Init Divergence 的顺序/b2/b8 数学 Major@16 为 58.21/54.67/58.06%，采样 GPU 小时 6.40/3.65/5.05。故存在省样本费用但掉质量，不能沿用表 1 的换训练分支口径；§4.1 单 H100 离线的 throughput 另有人口、固定 token budget，不代全训练费或 iid。不改 `TRAIN-GRPO` Ch33。 |
| #511 [Debate or Vote v1](https://arxiv.org/html/2508.17536v1#S3.T1) | **6，可采。** §3.1 均为同模型 N=5，direct vote 为 T=0；算术 .9900 对两轮去中心 .7600，CommonSenseQA .8300 对 .8567。只取良性分列；更多通信/生成非等费。§4 Theorem 2 是指定 Dirichlet 更新/通信假设下的平均正解信念鞅，不是最终投票正确率恒定。Ch82 通信消费和预算仍独立，不规定普遍去辩论。 |
| #540 [Gaussian World Model v1](https://arxiv.org/html/2508.17600v1#S4.T1) | **6，可采。** §4.1 的留出轨迹 FVD 63.2→61.5 是未来帧分布指标；表 2 是每任务 50 人工或 3,000 合成示范、在 50 episodes 的另一套聚合，确有任务反退。两类表不因都用相同 latent 就可归因单一因素，不能认证实物/闭环安全；只取良性统计。榜面 ICCV 字样是状态线索，[CVF 书目](https://openaccess.thecvf.com/content/ICCV2025/html/Lu_GWM_Towards_Scalable_Gaussian_World_Models_for_Robotic_Manipulation_ICCV_2025_paper.html)标 October，不倒置同核首公开或借后版数据。不改 `MULTIMODAL-WORLD-MODELS` Ch25。 |
| #675 [VISA v1](https://arxiv.org/html/2508.17857v1#S4.T6) | **6，可采。** 表 6 同 192 token/逐层比较 ToMe 和 VTA，TextVQA 52.2→58.0 但 VizWiz 50.8→49.5；表 7 改层组使用 128，POPE 84.8→82.4。表 4 的 LLaVA-1.5-7B 128-token MMBench VISA 6.00 vs FastV 6.06 样本/s，再证少 token 不等更快；不是在线延迟。只以榜和 v1 做证，接收标签不当早期公开稿，ACM 端点 403 不绕。不改 `MULTIMODAL-REPRESENTATION` Ch23。 |
| #811 [JSA-RAG v1](https://arxiv.org/html/2508.18168v1#S4.T2) | **6，可采。** §3/§4.2–4.3 同 BGE-large 与 Mistral-7B/LoRA，答案条件后验只给训练提议；NQ EM 与先验 R@1 是不同测量，GPT-4o 是在 BGE 后验 top 100 内选 passage 的参考，不是全库人工金标。补直接成本反侧：[附录表 8](https://arxiv.org/html/2508.18168v1#A2.T8) 在 OR-QuAC、batch 1 的 10 迭代 JSA 29–30 s、RAG 23 s，不套到 NQ 或整个训练/推理。不改 Ch76。 |
| #864 [MMTok v1](https://arxiv.org/html/2508.18264v1#S4.T7) | **6，可采。** §3 选图内和文本覆盖，扩写是另有成本和错误来源的良性文本观察。表 7 单 H100 LLaVA-NeXT-13B：POPE 1705→913 s/F1 86.22→85.11；六任务 15204→7768 s，不可交换分母。与 VisionZip 同 **上限**160，不等每样本同数；VisionZip 六任务略快 7551 s、归一均分更低 89.6 对 93.7。无完整扩写调用账或在线并发保证，不改 Ch23。 |

## 后两批的排除与修订抽检

- #62 [Trust but Verify v1](https://arxiv.org/abs/2508.16665v1)：完整题摘是训练方式、过程／结果与用法归纳，没有具名可改变当前 verifier 选择边界的新实证。#793 [Generative Retrieval v1](https://arxiv.org/abs/2508.18132v1)：确有生成检索后的测试时重排及商品排名改进，不说「没有机制」；题摘要回答的是封闭商品目录对变化意图的排序，未识别改变跨轮检索设计或可比较工作点的独立增量。#111 [GAICo v1](https://arxiv.org/abs/2508.16753v1)：既有多模态量表的统一接口与旅行助手案例，题摘自述 PyPI 06 月已发布，不能拿下载量当 08-26 的新量表、评价有效性反例或接口差分。三项仍不纳入，不给不影响处置的首公另开请求，不把抽样当全量。
- #1198 Replacement [2505.18397v2](https://arxiv.org/pdf/2505.18397v2)→[v3](https://arxiv.org/pdf/2505.18397v3)：实取双 PDF，以 pdfminer 抽词／标点作差，正文邻引有 [27]→[29] 等、并列引用删增与重新编号；文末含作者、书目和 URL 更正，故不是「仅排版」且引用应使用 v3。检查到的是支撑出处变化，未见足以改变本项目安全采用边界、执行机制或实际对照结果的新增独立命题；不重评、不把书目勘正冒充新论文。不展开危害引用的内容、方法和附件。旧回执已签的撤回项不重复。

## 真实日频停点

表中「可终结」只指实际可复查的相关子流；日期跨过窗口不代表其它栏目或历史页面都完整。前两批已签的正式预览、制品修订不二次审证；这里只核入口和未闭历史边界。

| 来源 | 实际入口、截止与证据权限 |
| --- | --- |
| SRC-OPENAI | [Research Index 原档](https://web.archive.org/web/20250831102221id_/https://openai.com/research/index/)本轮实取 200，解压后 260,466 bytes，首屏 9 个 `time`，相邻的 08-27T13:00 与 08-22T08:30 夹 08-26，但无区且是 08-31 回放，**只终结该索引首屏**。已记录的[当日防御性说明](https://openai.com/index/helping-people-when-they-need-it-most/)属具名公开说明，不用它补历史 Research 流，也不重读案例。若需签目标日历史 Research，仍缺同期可读日期索引或具名原始日期。 |
| SRC-ANTHROPIC | 原样解析 [窗内](anthropic-research-20250826120055.html)／[邻接窗后](anthropic-research-20250827030525.html) 的 `publishedOn`，让日期级和 ISO 字段分别保留，去重共有 72/73 个**值**，不是独立文章计数。窗内最新 08-15T16:52:42.888Z，后一档新增 08-27T00:09Z，非本窗；可终结两个目录切片。Chrome 具名日期沿既有原件，不复审技术。 |
| SRC-GOOGLE-AI | [08-29 Publications 档](https://web.archive.org/web/20250829044059id_/https://research.google/pubs/)本轮对 08-26 档案定位由超时改为真实指针，并回放 200、267,605 bytes，首屏 15 个不同单篇 URL，非逐条发布日期，不能夹 08-26 学术首公开。Blog 月档及 B 批 API 预览沿既有核验。尚缺同期按发布日期可查的 Publications/DeepMind 切片，只在补到具名论文或对应档时回查。 |
| SRC-META-AI | 实取 [08-25 Research](https://web.archive.org/web/20250825021619id_/https://ai.meta.com/research/) 200、310,296 bytes，和 [08-29 Research](https://web.archive.org/web/20250829075148id_/https://ai.meta.com/research/) 200；两份为研究主题与专题入口，没有目标日论文列表。`/research/publications/` 目标日定位最近仍晚至 `20261006102826`；工程插图与正文不共用日期的已有判断不重开。保同期 FAIR 学术日期流为外部缺口，不以首页 HTTP 200 补。 |
| SRC-QWEN | 官方[旧英文 Blog](https://qwenlm.github.io/blog/)实见 08-19 与 09-23 相邻；补看 [Model Studio 上架日志](https://help.aliyun.com/zh/model-studio/newly-released-models)中国内地 08-25/09-03、国际 08-25/09-05。当日两个产品子流无新增日志，具名 Image-Edit 同窗空提交沿作者记录，不再取。内地 08-25 另列 Wan 托管上架，不能称 08-26 开源发布是首次对外可使用；不把平台日与项目正文／制品首日合并。新研究站同期日期流仍未恢复。 |
| SRC-DEEPSEEK | [API Changelog](https://api-docs.deepseek.com/updates/)实见 2025-08-21 V3.1、2025-09-22 Terminus 相邻，只终结 API 日志；B 批双模型卡同家族并已签，不再核 diff，不证明生产消费。Research 历史只定位到窗前 08-21，仍与 API/卡分账。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)08-22 和 09-05 相邻；[K2 正式 Releases](https://github.com/MoonshotAI/Kimi-K2/releases)返回明确空发行列表，两个子流可终结。当日仓历史额外用明示 UTC 窗查 GitHub API，403 rate limit，未绕；空 Releases 不代普通或未挂牌制品、也不写零提交。 |
| SRC-ZAI | 用 `20250826110000` 作 `/zh/research` 档案定位，HTTP 200 但最近 `20260628180638`，非历史目标日；官方发布导航及作者具名 GLM-4.5/4.5V 有界空切片可保，不扩成 Research 零命中。精确重开需同期带日期目录或具名官方发布正文。 |
| SRC-BYTEDANCE-SEED | **补实作者原缺口的两个英文公开子流。** 官方前端 [2025 论文首屏](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&count=20&locale=en&publish_year=2025&page_token=0) 和 [2025 Blog 首屏](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&count=20&locale=en&publish_year=2025&page_token=0) 加 `x-tt-locale: US` 各实取 18 条、`has_more=true`；按 `ArticleMeta.PublishDate` 毫秒时刻换 BJT，论文的相邻日为 08-13 / 09-01、Blog 为 08-21 / 09-09，均没有 08-26。两个有序切片已穿窗，不需翻更老页。不带头的论文请求虽 200 但没有条目字段，不能当零。结合本回执 C 的三卡固定修订，可收束当日这两个子流与 Seed-OSS 具名事件，不签全部语言、仓库或页面历史。 |
| SRC-BAIDU-ERNIE | [中文 Research](https://ernie.baidu.com/zh/research/)与[英文 Blog p2](https://ernie.baidu.com/blog/page/2/)可读并各有 08-14 / 09-12 相邻，保这两个目录；用本窗 UTC 边界追加 [develop 固定期间查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2025-08-25T16:00:00Z&until=2025-08-26T15:59:59Z&per_page=100)得 403 rate limit，不能补为无工程变更。仅有具体当日兼容/纠错信号才用其固定公开制品重开，不跑普通提交清单。 |
| SRC-XIAOMI-MIMO | [官方 Paper](https://mimo.xiaomi.com/)实见相邻 06-04 MiMo-VL、09-19 MiMo-Audio；[正式 Releases](https://github.com/XiaomiMiMo/MiMo-VL/releases)普通 HTML 200 明示无发行。这两个子流可止；额外仓 API 403，Blog 首屏无同期有序日签，不由 Paper/空制品页补 Blog 或普通提交。 |
| SRC-MINIMAX | 实取英文 [News p5](https://www.minimax.io/api/news?page=5&locale=en)／[p6](https://www.minimax.io/api/news?page=6&locale=en)各 6 条；p5 末对 UTC 09-17 16:00、08-21 16:00 分别为 BJT 09-18、08-22，p6 起于 08-22，下一条 08-11。签 News 正式可见窗；英文/中文 Research 和 Agent Tech 历史仍只有晚档／当前入口，不用日期相近的 News 代理技术流。仅同期技术档、具名当日原始发布可重开。 |
| SRC-ARXIV | 复用已有官方原榜来源复核；本次独立只核 C/D 的 17 个榜位和表外两个事件、上述三个普通样本和一个 Replacement。实际读了题摘/必要证据，非 947 全部主题命中或 1,464 原始分母；不扩大到下一天、停查源或 Catchup。 |

**作者续写可直接接：** 改 #93 数据角色、#820 自适应对象，补 Wan 同窗全文与更早托管事实、Seed 两个公开子流；#38 不将混合总体当良性分项，#811 可补同任务条件下的局部训练费。以上普通修订/复读不写「受阻」。对于确无同期日期入口的目录，保留具体外部缺口，不让已有产品／论文或任何成功 HTTP 响应替它通过。附录不改日报、既有回执、Books 或 State，也不代作者回查或日级终验。
