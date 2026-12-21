# Daily Research — 2023-10-20

**规范：** V3
**窗口：** 2023-10-19 ～ 2023-10-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T20:10:18+08:00

## 1. 结论

29 个家族已独立复核。GenEval 的人标一致度不是生成器正确率，DiagrammerGPT 的好布局不保证渲染后关系仍对，Qwen 合入版在语法阶段失败，不能把设计意图记成显存收益。FreeU 的新版本说明可分别调节同一去噪器内的主干与跳连，已在 Ch24 落实并通过写后。其余对照按 §3 归档，机构历史目录与早稿限制不作覆盖保证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,481 条按 UTC 窗解析，唯一命中为 10-19 07:00Z 的 [DALL·E 3 ChatGPT 发布](https://openai.com/index/dall-e-3-is-now-available-in-chatgpt-plus-and-enterprise/)；另核[当窗 Research 回放](https://web.archive.org/web/20231019112511id_/https://openai.com/research)及历史 PDF 原体 | 受阻 | 产品与 Research 可见部分已处理；没有同窗训练报告确版，见 §5 |
| SRC-ANTHROPIC | 实取 [Research](https://www.anthropic.com/research) 与 [10-20 12:13Z 历史回放](https://web.archive.org/web/20231020121307id_/https://www.anthropic.com/research)，可定日的邻近研究叶归 10-17 | 受阻 | 无同窗历史目录；次日公开索引不推出完整同窗覆盖 |
| SRC-GOOGLE-AI | 实读 [DeepMind 10-19 技术说明](https://deepmind.google/blog/evaluating-social-and-ethical-risks-from-generative-ai/)、[研究题录](https://deepmind.google/research/publications/45425/)、[Google Research 10 月目录](https://research.google/blog/2023/10/)；实取 [10-01 Publications 回放](https://web.archive.org/web/20231001193915id_/http://research.google/pubs/) | 受阻 | 两件具名原件已处置，未恢复 10-19 Publications 同期全目录 |
| SRC-META-AI | 对读新域[左界前首屏](https://web.archive.org/web/20231018151559id_/https://ai.meta.com/research/)与旧域[当窗首屏](https://web.archive.org/web/20231019060034id_/https://research.facebook.com/)三捕获；实读[当窗 MEG 应用公告](https://web.archive.org/web/20231018160207id_/https://ai.meta.com/blog/brain-ai-image-decoding-meg-magnetoencephalography/) | 受阻 | 旧域三次可见相同六件精选和三篇旧博客，不是同期发布目录；具名 MEG 按用途排除，不推定首发时分 |
| SRC-QWEN | [主支限窗](https://github.com/QwenLM/Qwen/commits/main/?since=2023-10-18T16%3A00%3A00Z&until=2023-10-19T15%3A59%3A59Z)及五个官方 HF 模型历史；[PR #476](https://github.com/QwenLM/Qwen/pull/476) 的公开事件和确版见[原证](../_sources/daily-20231020/DISCOVERY.md#qwen-和-self-rag-制品) | 受阻 | 已核主支与具名权重历史；未恢复站点同期全目录 |
| SRC-DEEPSEEK | [11-07 主页回放](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)晚于窗；[旧 Coder 主支当窗组](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-10-18T16%3A00%3A00Z&until=2023-10-19T15%3A59%3A59Z)为空 | 受阻 | 缺当窗研究目录或具名同期公开件；主支不代站点 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)为现代入口；[Cookbook master 当窗组](https://github.com/MoonshotAI/MoonshotAI-Cookbook/commits/master/?since=2023-10-18T16%3A00%3A00Z&until=2023-10-19T15%3A59%3A59Z)为空 | 受阻 | 缺早期官方目录或可定日具名件 |
| SRC-TENCENT-HUNYUAN | 按用户指示暂停、未访问 | 受阻 | 只在用户恢复后重开，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)为现代目录；[ChatGLM2 主支当窗组](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-10-18T16%3A00%3A00Z&until=2023-10-19T15%3A59%3A59Z)为空 | 受阻 | 缺同期 GLM 目录或原始发布 |
| SRC-BYTEDANCE-SEED | [官方 2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true)用地区头实取 `sub_article_list` 11 条，无日期落窗；邻近 SALMONN 为北京 10-20 | 受阻 | 回填目录不能证明当时完整性；AILab-CVC/SEED 非字节来源 |
| SRC-BAIDU-ERNIE | 实取现 [博客](https://ernie.baidu.com/blog/zh/)；[ERNIE release/v1.5 当窗组](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-10-18T16%3A00%3A00Z&until=2023-10-19T15%3A59%3A59Z)为空 | 受阻 | 缺当窗技术目录或可定日具名原件 |
| SRC-XIAOMI-MIMO | [正式项目](https://github.com/XiaomiMiMo/MiMo)官方 README 的 MiMo-7B 系列始于 2025 年 | 不适用 | 仅限正式 MiMo 来源 |
| SRC-MINIMAX | 实取 [Blog](https://www.minimax.io/blog)，当前可见目录非同期 | 受阻 | 需要历史目录或当窗可定日具名原件 |
| SRC-ARXIV | [Thu 19 cs 官方榜回放](https://web.archive.org/web/20231019134727id_/https://arxiv.org/list/cs/new)，New 304／Cross 32／Replacement 231；按主题初筛、具名 exact-v1／替换版差与早稿定点，[索引与收据](../_sources/daily-20231020/DISCOVERY.md) | 已检查 | 当前明确只覆盖 cs 历史榜与主题定点；早版证明限制另列，不把榜总数当证据审阅数 |
| SRC-OPENREVIEW | 以 Self-RAG、Fast Multipole Attention、SOTOPIA 等具名定点核公开时钟、早稿主题和可取得的版本；[早稿收据](../_sources/daily-20231020/DISCOVERY.md#早稿与代表性排除) | 受阻 | 部分早批确版附件及编辑记录未公开可取，不能把后版正文反填 |
| 表外：[AILab-CVC/SEED](https://github.com/AILab-CVC/SEED) | 由同家族首发去重触发：[公开推送](https://data.gharchive.org/2023-10-19-12.json.gz)、确版 README、重建脚本和官方 HF 历史 | 已检查 | 仅确认静态制品与入口；未复现生成、未验全组权重或在线演示 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GenEval v1](https://arxiv.org/pdf/2310.11513v1) | 2023-10-19 | 把文本到图像的整体相似度分解为对象级可核谓词，并对判分器而非只对生成器做人校准；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [SHARCS v1](https://arxiv.org/pdf/2310.12126v1) | 2023-10-19 | 以训练期置信轨迹来监督样本路由，执行时改变同深度后缀的 MHA／FFN 宽度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md#共享调用与深度分配) 已有切片路由与静态嵌套档；本工作点未测新型合批 |
| [Qwen PR #476 合入差分](https://github.com/QwenLM/Qwen/compare/3885918ab1c2d5694674bba70c1199b256a9b86b...07de5117668ee333bea70a3b0d3bb84a9a557d05.diff) | 2023-10-19 | 纠错：拟改加载放置和低内存入口，但实际合入脚本在 parse 阶段即失败；1 + 2 + 2 = 5 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#load-成功不等于-restore-正确) 的入口、加载和运行资格递进 |
| [Self-RAG 作者制品 9d9cd1c](https://github.com/AkariAsai/self-rag/commit/9d9cd1c8e5e5ecf12a2fca26383d4513c0655e8e.patch) | 2023-10-19 | 重要修订：[10-14 OpenReview 早稿](https://openreview.net/forum?id=hSyW5go0v8)不重复评分；短文评测调用和长文再检索实参的确版改动，不收 v1 论文为新家族 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因) |
| [Personalized Soups v1](https://arxiv.org/pdf/2310.11564v1) | 2023-10-19 | 将相冲突的单属性偏好分别训练，交付时组合共同基座的权重，检验没联合训练过的偏好组合；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#参数坐标决定能否平均冲突代理决定怎样提名) |
| [Learn Your Tokens v1](https://arxiv.org/pdf/2310.11628v1) | 2023-10-19 | 固定词界上学习字节／字符到少量 latent 的映射，把局部字符 AR 与全局语义上下文分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#vocabulary-adaptation-是-tokenizer-与-checkpoint-的联合迁移) |
| [ASPIRE v1](https://arxiv.org/pdf/2310.11689v1) | 2023-10-19 | 固定已生成答案，在生成适配之外单训判答探针，将序列分与学习的判答分用于选择性回答；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Hallucinatory Unanswerability v1](https://arxiv.org/pdf/2310.11877v1) | 2023-10-19 | 用可答性探针及擦除分离「可以读出」与「生成真的拒答」，保留擦除附带质量损失；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#输入是否可答与是否应当拒答要交叉检查) |
| [Sociotechnical Safety Evaluation v1](https://arxiv.org/pdf/2310.11986v1) | 2023-10-19 | 同一风险声明须区分单系统能力、使用时行为和部署群体后果，用独立证据防止越层放行；1 + 2 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评估对象有四个层次) |
| [Harnessing Dataset Cartography v1](https://arxiv.org/pdf/2310.12118v1) | 2023-10-19 | 用生成序列在训练过程中的置信／波动提名子集，再分开验子集与动态课程的组成泛化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#failure-driven-curriculum难例必须来自可重放失败而不是模型自信) |
| [MAGNIFICO v1](https://arxiv.org/pdf/2310.11634v1) | 2023-10-19 | 用相同 SQL 框架对照上下文新词义与自然语言原义的竞争，再分单项与复合义；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#context-evaluation-要分离-knowledgeuse-与-harness-brittleness) |
| [Systematic Assessment of Factual Knowledge v1](https://arxiv.org/pdf/2310.11638v1) | 2023-10-19 | 同类事实的题型与弃答分母能改变模型比较结果，不能把单种表述当知识库存；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#response-rate条件质量与无条件质量不能互相替代) |
| [Evidence Retrieval with Feedback v1](https://arxiv.org/pdf/2310.11675v1) | 2023-10-19 | 在固定粗候选池，以冻结 verifier 对真实主张标签的置信差训练证据选择，保留精度与召回反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#从逐篇相关转向证据集合的互补与冲突) |
| [Compositionality Gap v3](https://arxiv.org/pdf/2210.03350v3) | 2023-10-19 | 重要修订：在原尺度说明旁追加 ChatGPT／GPT-4 的条件缺口及污染声明；[v2](https://arxiv.org/pdf/2210.03350v2)，不重复评分 | 深入完成 | 仅报告：[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) 的可比人口条件不变 |
| [Meta-Reasoning over Multiple Chains v3](https://arxiv.org/pdf/2304.13007v3) | 2023-10-19 | 重要修订：补多任务／模型的 Top-15 链比较，以及重抽示例的敏感性检查；[v2](https://arxiv.org/pdf/2304.13007v2)，不重复评分 | 深入完成 | 已有覆盖：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md#文字反馈与候选选择是不同收益来源) |
| [Focus Your Attention v2](https://arxiv.org/pdf/2305.14952v2) | 2023-10-19 | 重要修订：新增合成关联召回的实测时间和峰值显存反向，及序列化图像分类对照；[v1](https://arxiv.org/pdf/2305.14952v1)，不重复评分 | 深入完成 | 仅报告：[Ch22](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同) 已分算量、状态和驻留；不据微测授服务收益 |
| [FreeU v2](https://arxiv.org/pdf/2309.11497v2) | 2023-10-19 | 重要修订：[v1](https://arxiv.org/pdf/2309.11497v1)有常数门和频域 skip；v2 增加结构图定义及同图对照，区别层内特征控制和改采样；不重复评分 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 主干与跳连分别调节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#freeu-backbone-and-skip-separation)，独立写后通过。 |
| [CRYSTAL v2](https://arxiv.org/pdf/2310.04921v2) | 2023-10-19 | 重要修订：补对同一 770M 的 Stage-I direct-QA loss 反证；[v1](https://arxiv.org/pdf/2310.04921v1)，不重复评分 | 深入完成 | 仅报告：[Ch80](../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值) 分反思路径与独立结果，局部开发集反证不改变训练默认 |
| [Multi-stage ASR Error Correction v1](https://arxiv.org/pdf/2310.11532v1) | 2023-10-19 | 用 N-best 重排置信度提名才送文本 LLM，显示全走文本改写反而有害的工作点；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#faithful-transcription-与语义归一化是不同输出合同) 的原声／逐字／派生层分界 |
| [Google Research: English Speaking Practice](https://research.google/blog/english-learners-can-now-practice-speaking-on-search/#grammar-feedback) | 2023-10-19 | 将带口音 ASR 文本上的语法辅导作为派生任务，用专家编辑及各编辑类型阈值适配；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#音频任务要从原声到代理逐层保存测量资格)，对原声、人录、ASR 转录分别保测量资格 |
| [SEED-LLaMA 重建入口 c7b7d1a](https://github.com/AILab-CVC/SEED/commit/c7b7d1aa2bd13c04cdbf7828b7a8a14ee13bec7c.patch) | 2023-10-19 | 重要修订：公开仓固定到 SEED2/unCLIP 的重建入口，区别既有论文和当日可检查接口，不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续表示离散表示与混合表示) 的视觉 token－渲染器接口 |
| [Balance Act v1](https://arxiv.org/html/2310.11612v1) | 2023-10-19 | 固定 encoder 时，用 query 和 gallery 各自的背景统计校正高频误检邻居，同时保留目标任务的排名反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#度量选择先诊断几何再验收任务收益) 已分背景人口校正、在线查询权限和真实相关性 |
| [Zero-shot Faithfulness Evaluation v1](https://arxiv.org/html/2310.11648v1) | 2023-10-19 | 拆原文支持、模型先验与反向条件读出；按同模型的对照决定哪些摘要幻觉信号能互补；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从运行证据到逐项声明先证明支持再估计置信) 不允许统计代理替代逐项支持 |
| [Reflection-Tuning v1](https://arxiv.org/html/2310.11716v1) | 2023-10-19 | 先把提示与回答作为一对重写，再针对改后提示修订回答，暴露样本数不变却显著改变监督 token 的预算边界；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难) 的指令可解、回答正确和教师/裁判来源分审 |
| [InfoDiffusion v1](https://arxiv.org/html/2310.11976v1) | 2023-10-19 | 用干净句子内 token 信息代理重分训练噪声，在所测扩散改写任务改变部分步数的质量曲线；2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验) 已有路径质量/预算边界；原稿未闭任意预测端点的日程资格 |
| [DiagrammerGPT v1](https://arxiv.org/html/2310.12128v1) | 2023-10-19 | 将框和关系计划、布局条件成图及显式文字渲染分开，并实际测出中间计划高分不能传递到最终关系/对象；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) 的阶段证据和成品分审 |
| [ResShift v3](https://arxiv.org/html/2307.12348v3#A2.SS2) | 2023-10-19 | 重要修订：新增与另一方法在同降质、同为 15 个采样步 下的独立质量与耗时对照；不重复评分 | 深入完成 | 仅报告：Ch24 的训练、求解和质量分账不变。 |
| [FORD v3](https://arxiv.org/pdf/2305.11595v3#page=6) | 2023-10-19 | 重要修订：同名三模型圆桌协议的 PIQA 表值变化，账上隔离成因；不重复评分 | 深入完成 | 仅报告：Ch66 继续绑定模型、脚本及评价数据版本，不从数值差推方法进退。 |
| [CoMPosT v1](https://arxiv.org/pdf/2310.11501v1#page=6) | 2023-10-19 | 高可区分性可能在同一问卷设置上饱和，须另验刻板化或人群拟合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 已有代理量尺与实际构念的分工。 |

## 4. 证据与知识整合

### [GenEval v1](https://arxiv.org/pdf/2310.11513v1)

原榜 New #15。§3/Table 1 将模板对应的类别、数量、位置和颜色绑定成图像级判定：用对象检测／分割取候选，裁剪遮掉背景后再分类颜色，组合多个检查，不用总相似度猜哪里不合。§4/Figs. 3–4 与 App. B/Table 5：1,200 张、每张 5 份标注；GenEval 与人标约 83% 一致、threshold-tuned OpenCLIP ViT-H/14 约 80%，人对人约 88%；单物体和颜色单项 CLIPScore 反而略优。阈值与模型都用这批数据选择，附录对阈值另做交叉验证，不等独立跨域校准。对象重合、孔洞背景入 mask 或绘画风格出域可误判；§5/Table 2 在 553 个提示、每提示四张的独立口径下 IF-XL 总 .61，但相对位置 .13。应计全部生成、检测、颜色读出和人核；不据模板结果认证任意图像、审美或真实空间。Ch66 的结构检查与代理资格已经分开，Ch24 负责生成机制，不需再建评测 owner。

### [SHARCS v1](https://arxiv.org/pdf/2310.12126v1)

原榜 New #289。§2/Fig. 1/Eq. 1、§§3–4/Table 1–3、App. B–C：先用最近若干 epoch 的真实类别置信区间标出拟合难度，再从共享前段的隐藏状态路由到后段窄／宽档；保头维、缩 head 数，同时裁投影、FFN、Norm，并通过投影接共享分类器。不是把早退改名，也不是把置信标签当真实难度。QQP、BERT-base、Xeon Gold 6230、batch 1：原版 90.90%；第 2 层后路由 88.43%/2.57×，第 4 层后 90.05%/2.05×，倍率均相对原 BERT。精度和输入长度在计时段未闭；该表不是生成任务、多并发或 SLO。MNLI-m 的 20–30 TFLOPs 区间，RoBERTa 最佳对照 87.53/29.86、SHARCS 87.38/28.35，不能说全档精度皆优。计轨迹采集、训练、阈值搜索、router 和 shape 分组。Ch16 已有共享权重视图和 MatFormer 静态档，Ch46 已解释实际执行兼容才能合批；此稿只增加一个受限测量点，不写 GPU 运行时。

### [Qwen PR #476 合入差分](https://github.com/QwenLM/Qwen/compare/3885918ab1c2d5694674bba70c1199b256a9b86b...07de5117668ee333bea70a3b0d3bb84a9a557d05.diff)

[公开 PushEvent 32695910126](https://data.gharchive.org/2023-10-19-15.json.gz)在 15:10:45Z，北京同日 23:10:45；它固定 main 的 before/head。父子各读 `finetune.py` 的训练加载分支：将默认 `device_map` 从 `None` 换 `"auto"`，但 QLoRA 分支仍覆盖；新增 `low_cpu_mem_usage` 参数处缺条件表达式的 `else`。在取得的两个固定文件上用同一 CPython AST 解析，父版通过、合入版报 SyntaxError（305 行，expected 'else' after 'if' expression），失败发生在执行前、与运行模式无关。该检查未执行模型或安装依赖，不提供 CPU 峰值、设备分配、分布式兼容性、质量或修正后运行的事实。Ch35 已要求从制品可用性到实际行为分级验收；本日报保留这一具体版本反例，不改 Books。

### [Self-RAG 作者制品 9d9cd1c](https://github.com/AkariAsai/self-rag/commit/9d9cd1c8e5e5ecf12a2fca26383d4513c0655e8e.patch)

New #14；家族核心按 10-14 公开的 OpenReview 早稿去重。只采用当窗公开 main 差分：短文转而用任务名（`args.task`）选择封闭任务、将 `ndocs` 交给文档读取限额并将 `use_seqscore` 传入短文重排调用；长文的已有 `[Retrieval]` 续写分支把之前遗漏的模型对象补给 `run_step_generation_batch`。后者虽新增 sequence-score 参数与 CLI，差分并未把它传进这一调用；不认定长文得分路径已一致，更没有新跑分或完整可运行证明。固化脚本、候选、评分权重与输出身份并用小输入分别回归后才能解释同名论文分数；全套检索、生成、重排和评价费用保留。Ch66 已拥有 harness 与阶段归因，Ch76 拥有证据获取、充足和停取边界，不新增算法段。

### [Personalized Soups v1](https://arxiv.org/pdf/2310.11564v1)

New #37；精确 v1 §§3.1–3.3/Eqs. 4–5、§§4.2–4.4/Tables 3–4/Fig. 4。同架 Tulu-7B/LoRA 分别拟合偏好、训练单目标策略，再按用户请求组合模型参数；不是输出分布的线性加权，也不等同训练时组合 reward 的 P-MORL。50 条改写过的 Koala 题、三维八组合，GPT-4 两两对照 P-SOUPS 对 P-MORL 为 53.04%，24 名众包员的人评表同方向只有 43.79%；汇总采用胜／（胜＋负），平局不计，人数不等独立配对数。扩到 16 组合仅补两个单属性策略的实验依赖所列选项集，用 GPT-4 作 judge，不把新增训练运行数当全生命周期成本或一般复杂度保证。全部偏好数据、单策略训练、合并／驻留和独立质量要计；失败保留已验单策略或联合训练。Ch35 承载共同坐标与派生制品回归，Ch31 的偏好定义与安全 gate 不由合并器继承。

### [Learn Your Tokens v1](https://arxiv.org/pdf/2310.11628v1)

New #64；§§2–5/Figs. 1–2/Tables 3–5。边界来自预切分：局部 Transformer 用固定数量 CLS 汇聚一个词的字节／字符，8 层 minGPT 接汇聚向量，另一局部 AR decoder 发射下一个词的基础符号。词内与跨词都不是零成本；192 原文字符信息预算、100 epochs、A100 PCIe 40GB 的英／法／俄小语料对照不是同参数、同显存或等 FLOPs。英语表 3，原 subword 的词预测为 14.37% 和 0.55 GB，eByte 为 44.17% 和 3.84 GB；相对 word/byte 计分单位不能直接比 perplexity。§5 的速度为粗估，未测端到端墙钟，未证明可推广到中文日语或无词界文本。Ch11 已有确定性词界到局部 encoder、全局 backbone 与逐 byte 读出的现成分支，并提醒全局位置减少不等服务提速。词界、局部模型与全局模型须绑定，无法保持时保留原 subword/byte 路。

### [ASPIRE v1](https://arxiv.org/pdf/2310.11689v1)

New #97；§§3–6/Eqs. 6–11/Figs. 2–3/Tables 1–4。冻结基模，先学任务 soft prompt，再从该生成器样本按参考答案的匹配规则产生判答监督，固定任务 prompt 后另学 self-evaluation prompt。组合的选择分数是归一序列 log 概率和判答 log 概率，不是输出正确概率。Table 1 固定生成答案的 OPT-2.7B+任务 prompt 上，TriviaQA 的原 perplexity 排序 AUACC/AUROC 53.56/81.74，组合 55.06/84.44；Table 3 的生成准确率是另一实验人口／量尺，TriviaQA 的适配 OPT-2.7B 29.21 仍小于原 OPT-30B 39.36。候选采样和判分标签有同参考依赖，另计双适配、采样标注、复判及部署阈值校准；不由排序获得逐答案校准或高风险放行。Ch66 已分排序、概率与阈值，Ch20 只拥有生成／采样，不接管独立 outcome。

### [Hallucinatory Unanswerability v1](https://arxiv.org/pdf/2310.11877v1)

New #189；§§3–5/Fig. 3/Tables 4–5。对人工定义可答／不可答的 QA，分别观察提示、放宽 beam 选拒答、首个生成位置隐藏态的线性读出与投影擦除。Table 4 常规提示，Flan-UL2 SQuAD 首层／末层不可答 F1 39.4／90.4；读得到不等原输出会拒答，更不是模块知道真值。§5.4 同模型在 SQuAD 的 regular beam 不可答 F1 50.1→31.2，但 Table 5 可答题 EM 同时 87.1→82.0（zero-shot beam 3）。擦除不是只破坏一个行为，不能独占因果或宣完整定位。各人口、提示、解码与额外分类／擦除须另计费用；缺证保原输入、人工澄清和独立正确性。Ch66 现有可答性、拒答与真实 outcome 分审；不移植成风险 gate。

### [Sociotechnical Safety Evaluation v1](https://arxiv.org/pdf/2310.11986v1)

New #233，且 [DeepMind 10-19 发布说明](https://deepmind.google/blog/evaluating-social-and-ethical-risks-from-generative-ai/) 明说评价层级；[今日回填出版题录](https://deepmind.google/research/publications/45425/)列 Oct 18、无时分，链接 arXiv，不能从该字段证明 v1 在此窗前另行公开。§2、§3.2–3.3/Fig. 3.1、§§4.1–4.3/5.3：先固定能力测试的模型和输入输出，再对使用中的人机作用核证，最后对有部署暴露、时间与真实影响分母的系统场景核证。作者汇总截至 Oct 10 其团队知道的已应用评估，按输出模态、风险和层级编码；图中任务占比是这个目录的构成，不是风险发生率，且不枚举全部输入模态或机构。无新模型实测或部署净效果；只采防御和资格要求，不展开受限用途的刺激、复制或失效操作。Ch66 已禁止模型离线证据替完整系统签发，阶段发布／真实 outcome 需另核；Ch72 管具体防护，不复制框架。

### [Harnessing Dataset Cartography v1](https://arxiv.org/pdf/2310.12118v1)

New #287；§§2.1–2.2/3.3–3.5/Tables 2–3、App. A.2。在训练轨迹上用逆 PPL、CHIA 或 BLEU 逐样本做置信与跨 epoch 波动图；按图选 hard／ambiguous／easy 后分别重训，并另试分阶段解锁的 curriculum，非用单点损失分层。Table 2 的 33% hard（逆 PPL）在 COGS 为 53.50、等比例随机 18.66、全量 42.54；CFQ 同口径 36.55 高于随机 34.02 但低于全量 38.71（均为三次运行平均）。难例由所测模型及读出标定，不是题目固有难度，跨 split、proxy 和模型均不保证；除最终训练还计全数据预轨迹、逐 epoch 打分、选点与复评，不把子集小时折算为端到端节省。Ch27 已有难度代理、选择支持和独立泛化验证，Ch28 不需要另一套样本标签。

### [MAGNIFICO v1](https://arxiv.org/pdf/2310.11634v1)

New #66。§§3–5/Table 3/Fig. 10：先以既有题保留基础解法，为某词／短语引入新义，再令输出可执行 SQL 以同表返回对比。Table 3 的数字是相对同题基本例的执行准确率比（上限截到 100），不是绝对 SQL 准确率。仅在 8 种新义的 583 条长对话子集上，StarCoder 的 plausible 词从单独解释 79.40 到对话内 68.91，而 foreign 为 80.74→80.55；GPT-3.5-Turbo 的 foreign 为 85.95→87.63。Fig. 10 的双义样本是另一人口，不能相减成同题注意力因果，还会涉及描述与干扰话语变化。应保同题基础正确性和阈值、SQL 执行与语言解释，计合成定义／对话、人核及全部生成执行。Ch66 已有「有证据仍未用好」须与 harness 分开的边界；语言先验不能代读真正定义。

### [Systematic Assessment of Factual Knowledge v1](https://arxiv.org/pdf/2310.11638v1)

New #68。§§2.1–3.2/Eqs. 1–3、Tables 1–2、App. B：用 KG 三元组作可共享事实，再按问句类型、模板／生成协议与输出判分分别比较。原文 precision 排除弃答，recall 的分母包含全部题，所以高 precision 可能来自答得少。Table 2 的 TREx 聚合 F1，FLAN-T5-XL 57.14、FLAN-Alpaca 58.41，不能跟 Table 1 的 Google-RE 非弃答 precision 拼作同域名次反转。另有格式相关的原输出拒答／填空不作答现象；模糊匹配和生成改写仍可能改变题义或判分，闭卷失败不证明客观上未存知识，也不解释训练数据来源。只采安全的格式/判分结论，不采用恶意上下文生成路径。题面构建、事实身份、判分与人工核对全计；Ch66 已分 response rate、条件质量、全人口质量。

### [Evidence Retrieval with Feedback v1](https://arxiv.org/pdf/2310.11675v1)

New #89。§3/Fig. 1、§4/Tables 1–3、App. A.2–A.3：pairwise 粗排保 25 句，细排同时用金证据标签和冻结判别器在金证据／选择证据下对真实主张标签概率的差作反馈；训练金标签不等线上给定，差值也不是语义等价检验。Table 3 同一 FEVER test 算法，反馈用 GAT 为 P/R/F1 77.93/79.48/78.70，KGAT 为 84.38/75.95/79.94；较好 F1 伴随少召回。Table 2 的分类与证据联合分不应当句子级真值；有限 Wikipedia snapshot，验证器消费质量与检索真实遗漏仍须分别验。费用含粗检、细排、监督／verifier 训练与独立回查；漏召回保原始检索、人工证据和不足可答。Ch76 已分别拥有记录证据集合效用和训练 checker 不自签的段落，Ch66 再拥有阶段化验收。

### [Compositionality Gap v3](https://arxiv.org/pdf/2210.03350v3)

Replacement #361；v2→v3 §1 脚注 2 的新增是两个闭源模型上的条件缺口估计（42.9% 和 23.0%）和明确提示先公开的 CC 可能进入训练，后者数字可能失效。缺口分母是对应子问题已答对的组合题；模型换了分母人口、训练及架构不公开，也无污染排除。不是证明规模扩大必然消除缺口，也不能用新版两个数推翻旧 GPT-3 系列同条件观察。保题集、版本和子问筛选，不用单一平均分推知识持有或端到端能力；独立无泄漏同题组与可核模型身份才可做尺度归因。Ch66 评估分布约束不需新增机制。

### [Meta-Reasoning over Multiple Chains v3](https://arxiv.org/pdf/2304.13007v3)

Replacement #412；v2 Table 3 已有 15 链比较和少数开源复测，v3 的差额是 ColBERTv2 下更多任务及两模型同表（Tables 5–6）、两任务的提示敏感性和长度（App. D.2–D.3/Tables 12–13）。Table 6 同 Vicuna-13B/ColBERTv2 的 HotpotQA SC@15 37.8、把 15 条链分三组做 MCR 再表决 44.8；2Wiki 35.5→35.6，不能取平均冒稳定收益。Table 13 code-davinci-002 换随机示例后，StrategyQA 的 MCR 73.6±0.7→72.0，而 HotpotQA 57.0±0.8→59.3；一个替代提示不证明稳健。分解调用、取证与各次 meta 额外费用保留，不把同候选数说成等 token 或墙钟；没有新证据证明被选轨迹真实。Ch74 的提示／生成波动与候选预算分账已存在，Ch76 不由模型重组接管证据身份。

### [Focus Your Attention v2](https://arxiv.org/pdf/2305.14952v2)

Replacement #442；v1 的可学习 IIR 滤波与关联召回不是新贡献，v2 增加 §5.3–5.4/Tables 4–5。1K token 合成 associative recall 把所测 Transformer 时间与峰值显存各设为 1，Focus 为 1.75 和 .38，S4 为 1.58 和 .43；横比是更低峰存换更慢，不是 1.75× 加速。该表未给可核硬件、precision、batch/并发、cache 或端到端服务 SLO。另有 6 层、隐维 512 的顺序／置换 MNIST，但像素分类准确率不补语言推理实测。应在目标形状独立核预计算、滤波和 attention、峰值与全过程延时。Ch22 已将时间、状态和可读能力分账，不据一个小工作点改长上下文设计。

### [FreeU v2](https://arxiv.org/pdf/2309.11497v2)

Replacement #501；v1 §3 Eq. 3 对部分 U-Net decoder backbone 通道用统一常数，skip 另作 FFT 后的低频区域缩放；v2 §3 Eqs. 3–5 将 backbone 的常数换成对每样本通道平均图的空间 min–max 映射，仍只作用部分通道，skip 路另保。原 Eq. 4 的 `max-min=0` 无定义；不能把该原式当任意特征可用。实看 v2 PDF p.10 Fig. 18 的 SD／常数／结构图三列及 §3.5 文本；过平滑／过饱和是展示反侧，只有两组定性图，不能把 v1 已见的 Tables 1–2 人评比例归给新增图。无训练不等无运行开销，平均、归一、变倍、skip FFT/IFFT、显存与最终样本质量均应按单次去噪／全采样分账。Ch24 的现有频带段是状态坐标／时钟等，不是同块两条特征路的非等价干预；已写入该节，实稿及邻接已经独立复核。

### [CRYSTAL v2](https://arxiv.org/pdf/2310.04921v2)

Replacement #519；v1 已有 direct QA 基线和交错训练，并已列删 Stage II 的消融，不能重收；v2 §4.5/Table 7 特增 Stage I 加 direct-QA loss 的 770M 行 65.36（已见任务 dev 平均），表中另列去 Stage II 66.16、完整 66.74。作者说额外 loss 损 0.8 个百分点，与 66.16 的差相符，但不把比较说成完全匹配完整二阶段训练、未见任务或所有预算。原训练、PPO rollout、配比及独立质量回归须分开；有退步保已验训练目标。Ch80 已分自产建议、独立证据和结果，不由一个训练损失消融重设反思。

### [Multi-stage ASR Error Correction v1](https://arxiv.org/pdf/2310.11532v1)

New #24；§2.1–2.3/Fig. 1/Eq. 1/Alg. 1、§3/Table 2、§4/Tables 3–4。先将 ASR 的 N-best 与 GPT-J 语言模型分数融合，在候选集上 softmax，低置信样本才交文本 ChatGPT。提示要求依候选修正，不插删，不是解码器强制约束；模型没有听原声。作者配置 N=5、α=3、β=.7，报告约 23% 样本需二级，不是生产调用比例。Table 3 的大规模 ASR Libri-test-clean：基线 WER 1.6、一级 1.5、直接二级 2.4、两级 1.3；不能拿不同训练设定的 Table 4 拼作同一改善。须计 N-best、重排、被路由请求及专名／复述人工复核。保留原声和未经修改的一级结果；Ch23 已分忠实转写与派生归一化，Ch66 再管 WER 和分组，不把文字变顺当还原原声。

### [Google Research: English Speaking Practice](https://research.google/blog/english-learners-can-now-practice-speaking-on-search/#grammar-feedback)

Google Research 10-19 具名技术发布，Grammar feedback 段：以人工转录和 ASR 转录配专家语法改写，适配既有文本纠错器；用编辑位置、操作及类型表述改动，并按编辑类型设阈值以调 precision/recall。作者写 recall 4.6%→35%，但未交代对应 precision、口音子群分母或阈值的独立因果贡献。样例里基线还加了无关冠词，故先验语法越顺不等原声忠实。另一段 contextual translation 的全句翻译后词对齐和 AER 25→5 是另一个任务的内部口径，不验证语法模块。应对照人录与 ASR 同题，记录误改／漏改、语种／口音及分组阈值成本；无证保原转录，辅导意见另呈。Ch66 已要求按原声、代理转录与下游目标分开测；Ch23 只给表示／产品输出界面，不重复新增模型段。

### [SEED-LLaMA 重建入口 c7b7d1a](https://github.com/AILab-CVC/SEED/commit/c7b7d1aa2bd13c04cdbf7828b7a8a14ee13bec7c.patch)

[当日公开 PushEvent](https://data.gharchive.org/2023-10-19-12.json.gz) `32689743060`，12:07:00Z／北京 20:07:00；实读固定 diff 和 [该树脚本](https://raw.githubusercontent.com/AILab-CVC/SEED/c7b7d1aa2bd13c04cdbf7828b7a8a14ee13bec7c/scripts/seed_tokenizer_inference.py)。README 将安装口径由 SEED1/SD 1.4 重建换成 SEED2/unCLIP 并接官方 checkpoint 指向；脚本读 Hydra tokenizer 配置、以 `load_diffusion=True` 构建，先 `encode_image` 后 `decode_image`。这只确认当天可检查的发布契约：视觉 token 产出不保证另一渲染器可解码，也不等解码质量、确定性、全部权重下载或在线演示已验。项目页的 10-20 发布说明与当窗 Git 公开制品分别保留，技术论文按[此前家族收据](../_sources/daily-20231003/DISCOVERY.md)去重。环境、配置、权重身份及编码／渲染成本需分测；条件不满足即保已验原配套，不混用新旧制品。Ch23 已有离散／连续与解码端边界，Ch24 拥有生成器细节，Ch35 拥有制品加载资格，无新 Books 段。

### [Balance Act v1](https://arxiv.org/html/2310.11612v1)

New #59；§2.2–2.3/Alg. 1/Eqs. 1–2、§§3.1–3.4/Table 2、App. B.5–B.6。按候选对冻结 query 背景库和 gallery 背景库的相似度各估校正因子，乘组合重排；DualDIS 只对库中曾进 top-k 的可能 hub 校正，并不假设上线可把其他测试查询聚在一起。ActivityNet 同 CE+ 的 Table 2，原 R@1 23.94／MnR 18.46，DualDIS 25.06／20.64：首位命中上升、平均排名却更差。训练不改，仍须计库编码/更新、背景相似度估计、排序与目标 query 回归；库失配可过纠正，独立查询的离线 R@1 也不证明 ANN/在线 SLO 或下游证据可靠。Ch76 已用背景人口校正、不同信息权限和双侧 bank 区分估计资格；Ch23 只管表示。保原 cosine/hybrid 或已验小库，不据低 hubness 切全量。

### [Zero-shot Faithfulness Evaluation v1](https://arxiv.org/html/2310.11648v1)

New #74；§2/Eqs. 5–7、§3.2–3.3、§4/Tables 3–5。FFLM 在同一 LLaMA-7B 读取条件/先验的加权 log 概率差，并单比把摘要前置时的条件差；组合以观测目标为依据，非文本蕴含判定。Table 4，摘要级 Spearman（表中百分量尺）在 FRANKCNN 仅条件项 54.6、三项 56.0，QAGSCNN 却 67.9→65.3；默认三项不是统一最优。SUMMAC 二分类可用验证集选权重/阈值，不能把它叫作没有任何标签调参，也不能和系统级相关表混比。先固定原文、摘要、backbone、评分方向与评价人口，计多次条件读出、校准及独立人工核对；低分不自动证明具体事实错误。Ch66 已区分逐项证据与统计概率，不用该分直接放行；Ch76 只管实际来源及其资格。

### [Reflection-Tuning v1](https://arxiv.org/html/2310.11716v1)

New #113；§3.2/Eqs. 1–3、§§4.1–4.3、Tables 1–3。教师用原指令与原答案先重写配对，再用改后的指令和中间答案做第二次回答修订；不是在线反思，也不构成两个独立验证者。Llama2-7B 设置列三 epoch、batch 128、最大长度 2,048；Alpaca 起始 52,002 对，不等同 token 预算。Table 3 原/改 Alpaca 回答均长 65.5→377.2，Table 2 聚合 50.21→56.18 只能视为整套数据干预结果，未独立隔离二次修订、长度或被改主题；另有 LLM 作裁判，双位置呈现不消除风格偏好。原样本与重写血缘、两次教师、训练 token 和独立质量验证均计费。Ch29 已把可解题、正确答案和教师/裁判分审，Ch80 的在线反思另算；没有证据改成无条件自动回收默认。

### [InfoDiffusion v1](https://arxiv.org/html/2310.11976v1)

New #229；§3.1 Eqs. 8–10 / Fig. 3、§§3.2–3.3、§§4.4/5.2–5.3 Fig. 5 / Table 2。干净句上按位置的词信息代理调整噪声，使高信息词在前向更晚受扰，另复用上一轮估计作 self-conditioning；该代理不是生成开始时可读的真实目标，也不是人类思考机制。Eq. 10 分母为句内最大最小信息差，范围为零原式无定义；文中不足以推出在线可直接使用未知干净端点的日程。QQP 删日程时 BLEU .2656→.2480。另一实验是文本简化、batch 50、两法预算 2,000 步：中间 BLEU 达对手末值是曲线对照，不是等质量端到端耗时；主结果还用 10 候选 MBR，另有多样性反侧。采样、候选选择及全部训练/校验开销保留。Ch24 已比较连续文本去噪路径、质量和成本，不再写定向词熵日程为上线方案。

### [DiagrammerGPT v1](https://arxiv.org/html/2310.12128v1)

New #291；§3/Figs. 2–3、§4.4、§5.2/Tables 2–3。GPT-4 按提示产计划并用另一 preamble 的同底座审阅（实验至多四轮）；DiagramGLIGEN 消费框和关系等布局，文字再由外部渲染器叠加。25 个 AI2D-Caption 提示、单专家、1–5 分的 Table 3，关系在计划 4.56→4.72，成图为 3.36；对象存在从修订后计划 4.96 到成图 2.96。三位众包员比较成图的另一协议有 44% 图文对齐平局，不共分母；计划与成图的差异不唯一归因去噪器，也不证明文字事实/连线因果正确。应分别验计划、实体/关系实现及最终字符，计全 planner/auditor 调用、微调、成图和独立标注；错图可保已验计划或人工渲染。Ch66 已规定阶段可见状态与最终产物分审，Ch24 已有布局约束不是硬保证；不新增 Books 段。

### [ResShift v3](https://arxiv.org/html/2307.12348v3#A2.SS2)

Replacement #476。[父版](https://arxiv.org/pdf/2307.12348v2)已有残差位移扩散和原 0.105 s 的工作点；v3 Appendix B.2/Table 5 另对 3,000 张 ImageNet 的 64→256 bicubic 做专门重训，比较同为 15 个采样步的 I2SB 和 ResShift。PSNR 26.76/26.73、LPIPS .206/.126、表内用时 1.832/.105 s，质量排序依指标而不同，模型和计算量不相同。Appendix B.3 还保严重退化的失败例；不把旧 0.105 s 当新测量，不把同采样步数 当等训练或部署成本。只补受控退化和指标边界，不改 Ch24。

### [FORD v3](https://arxiv.org/pdf/2305.11595v3#page=6)

Replacement #430。[父版 Table 9](https://arxiv.org/pdf/2305.11595v2#page=7)到子版 Table 5，ChatGPT + Davinci-003 + GPT-4 的 FORD 圆桌格，PIQA 由 87.21 变成 86.02，e-CARE 同为 84.78，Col-S 与 Col-H 两行不变。两版文字未把差额标为改算法、新运行或显式勘误；这里只保“引用须绑确版”的纠错事实，未知实验成因，不把百分点变化归给圆桌流程、模型或预算。另表新增 R2（ChatGPT-0301 换下 GPT-4），e-CARE/PIQA 83.79/84.06，后者仍低于 ChatGPT+Davinci-003 的 84.60；调用预算不配平，不与 R1 勘差合算。旧 GPT-4 裁判方案不重收，Ch66 已有评测版本与发布分账。

### [CoMPosT v1](https://arxiv.org/pdf/2310.11501v1#page=6)

New #12。§§4、6.1–6.2 将「是否区别于默认角色」与「是否在语义轴上过度强调类别特征」分别测。采访设置下 Fig. 4 各设定在区分准确率上平均都高于 .95，不再有足够分辨率来排刻板化程度；论坛设置的可区分性不同，并且题目来源与生成文本的分布、变异不同。语义轴本身由文本构造，不是人群现实行为的独立真值。只保防误用的局部量尺反例，不以可识别性验证刻板化、代表性、真实个人特征或可用于产品画像。

## 5. 缺口与下一步

本窗无剩余可执行的普通待办；以下本窗终态保留项不支持本窗正面证据、Books 或无遗漏断言。

- OpenAI DALL·E 3 产品已确认，现可绑版 PDF 的生成与原站 Last-Modified 都在右界之后；仅当右界前可公开的链接或原体固定下来时重开训练报告差额。机构历史归档仅按[已查切片](../_sources/daily-20231020/DISCOVERY.md#机构定点与重开)所列同窗官方分页、具名原稿或带公开时钟制品恢复后定点补查。混元保持暂停，不把未查写成零。
- arXiv 的[具名早公开附件](../_sources/daily-20231020/DISCOVERY.md#早稿与代表性排除)按各 ID 和原固定地址恢复，不拿后版倒填；#238 的早摘要已有核心，仅当取得 10-14 早附件或本窗可定日的独有 Tables 3–6 证据时重开；#251 IPO 只核早作者条目的确版，#522 OSD 只核可证公开的实现差分，不以摘要文字代发布。撤回和晚公开事件不用于本窗结论。

## 6. 复核

复核者：Codex 独立复核对话（分别复核非各自写入的报告内容和书稿），主对话汇总
结论：通过

- [原榜与独立回执](../_sources/daily-20231020/INDEPENDENT-REVIEW.md)核三分区、哈希、机构停止范围、全部保留项的原确版，抽核来源、早稿、撤回与修订。原 26 项不重做，新增三项按实际稿复核收窄为同 15 个采样步、同三模型的确版勘差与不同生成文本分布，不以宽榜当作逐篇已审阅。
- [独立书稿写后](../_sources/daily-20231020/INDEPENDENT-REVIEW.md#freeu独立-books-post-通过)核 FreeU 实际正文与两侧适用范围，保零范围回退、运行开销与样本限制。其它处置不重复改 Books；外部限制没有作为正面证据使用。
