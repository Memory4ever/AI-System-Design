# Daily Research — 2023-07-18

**规范：** V3
**窗口：** 2023-07-17 ～ 2023-07-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T13:52:00+08:00

## 1. 结论

来源窗为北京时间 07-17 全天。10 个唯一家族完成标准证据审阅并[通过整日独立复核](../_sources/daily-20230718/FINAL_INDEPENDENT.md)。Books 处置为 4 项已有覆盖、6 项仅报告，未写 Books。后批的局部收益不改变世界模型执行边界、旧域回归验收、图谱覆盖检查或部署模态资格；#221 首公开日期仍不可判，不计入候选。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,487 条，窗内 0；[Research](https://openai.com/sitemap.xml/research/)与[Publication](https://openai.com/sitemap.xml/publication/)站点地图各 70/217 个 URL，同 RSS 路径核对后只余目录页和 [DALL·E 3](https://openai.com/index/dall-e-3/)；[原始 system card](https://openai.com/index/dall-e-3-system-card/)为 2023-10 | 已检查 | 结论限现存官源；两份次日归档只有索引、回放超时，不作为覆盖证据 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)及 [Alignment 目录](https://alignment.anthropic.com/)均已取；Claude 2 为 07-11，两个可定位的忠实性研究原页均标 07-18，确版 DOI 的 07-17 字段仅为提交 | 受阻 | News 的页号探测仍返回现代首页、旧入口无同期存档，不能由已知近邻推出旧 Research/News 全覆盖 |
| SRC-GOOGLE-AI | [DeepMind News 第 11 页](https://deepmind.google/blog/page/11/)五张 07 月卡片原页日期为 11/17/20/21/28；07-17 [CoDoC](https://deepmind.google/blog/codoc-developing-reliable-ai-tools-for-healthcare/)属临床工作流，非本轮技术正项。Google Research 出版年筛、旧 Blog 归档和日期 Feed 已试 | 受阻 | DeepMind 新闻范围已收；Google Research 年筛非日级，旧 Blog 重定向现代首页、日期 Feed 404；需要历史切片或有日级日期的原出版记录 |
| SRC-META-AI | [2023-07 官方新闻月档](https://about.fb.com/news/2023/07/)及 WordPress 发布字段交叉命中 [Facebook Video](https://about.fb.com/news/2023/07/facebook-video-keeps-getting-better/)（窗内 15:00:52Z，产品更新，不纳）；[AI Blog 第 13–15 页](https://ai.meta.com/blog/?page=14)日期非单调；[Llama 2](https://about.fb.com/news/2023/07/llama-2/)窗外 | 受阻 | 本窗 [FAIR 快照](https://web.archive.org/web/20230717124253id_/https://ai.meta.com/research/)三种回放超时；新闻月档结果不代历史 FAIR 研究目录 |
| SRC-QWEN | [阿里云 04-11 公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support)证实通义千问已存在；实查旧博客跳转到 [Qwen Research](https://qwen.ai/research)、阿里云新闻与日期定向，早期公开仓元数据为 08-03 | 受阻 | 开源仓日期不能覆盖此前产品研究，现有入口未交付 07 月日级原条目；仅以官方同期稿或档案补齐 |
| SRC-DEEPSEEK | [官网模型档案](https://www.deepseek.com/en/transparency/)、[API 更新](https://api-docs.deepseek.com/updates/)、[官方组织](https://github.com/deepseek-ai/)均实查；早期 Coder 仓创建 10-20、[33B 官方模型卡元数据](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-33b-base)创建 10-28、可复验作者补丁日期 11-29 | 受阻 | 官网档案只交付后期模型，组织历史 API 403，后发 Coder 原件不能替代本窗适用性和覆盖；不据此判零发布 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)返回 25 条日期卡，最早 2024-05-29；另实查 Kimi 官网、[MoonshotAI 组织](https://github.com/MoonshotAI)和历史定向，组织历史 API 403 | 受阻 | 2023-10 Kimi 公测报道只作后发线索；须以当年官方技术原页、可读档案或首发说明建立本窗归属 |
| SRC-TENCENT-HUNYUAN | 该来源仍暂停；本轮未访问 | 受阻 | 仅在明确解除暂停后重开，不影响其他来源的独立推进 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)与[发布说明](https://docs.z.ai/release-notes/new-released)为现代入口；两代 ChatGLM 主线 0/3 条，后者为演示文档和同一社区移植回引；[PR #323 原补丁](https://github.com/zai-org/ChatGLM2-6B/pull/323.patch)确认只改中英文 README | 受阻 | 无旧 Research 日级正文；当窗回引不等 TPU 移植首次公开，移植仓历史 API 403、Atom 404，见 §5 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)14 页、266 个唯一 ID，末页 6 条且无下一页，按北京时间窗内 0；[Research](https://seed.bytedance.com/en/research)实际交付 10 张卡、两组各 4 条现代策展；独立的 [Mega-TTS 2](https://arxiv.org/abs/2307.07218v1)按当窗 eess 公告入选 | 已检查 | 现存官源目录已读到终点，不用目录零命中否定独立 arXiv 原件或宣称历史全集无遗漏 |
| SRC-BAIDU-ERNIE | 查 [文心博客](https://ernie.baidu.com/blog/zh/)首屏、[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)主线当窗 0 提交，并读完[千帆 2023-07 官方更新小节](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)：日级行只标 25、27、28 日 | 受阻 | 同一小节的 ERNIE Lite 升级只标 7 月，尚无 07-17 归属证据；不能据日级行判机构零发布 |
| SRC-XIAOMI-MIMO | [小米 2025-Q1 官方披露](https://ir.mi.com/static-files/e07843ff-6f2f-4647-b3e3-cf71211b0fb4#page=3)记录推出首个品牌推理模型；[MiMo 仓](https://api.github.com/repos/XiaomiMiMo/MiMo)2025-04-26 创建 | 不适用 | 只判清单指定 MiMo 发布线不适用，不扩张到小米全部研究 |
| SRC-MINIMAX | 英/中研究、Code Tech Blog 和官新闻均查；[发行人里程碑原件](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)记 2023-05 abab5.5、06 Talkie、09 星野、11 Speech-01，无 07 月里程碑 | 受阻 | 原件是月粒度且只记录主要事件，现代目录与组织历史查询未还原当窗技术页，不宣称无发布 |
| SRC-ARXIV | [CS 同期榜](https://web.archive.org/web/20230717004326id_/https://arxiv.org/list/cs/new) 238 New / 32 Cross / 130 Replace；[eess](https://web.archive.org/web/20230717012435id_/https://arxiv.org/list/eess/new) 27 / 31 / 25；[stat](https://web.archive.org/web/20230717011550id_/https://arxiv.org/list/stat/new) 14 / 10 / 22。条数为榜内唯一 ID；语言、系统、多模态、Agent 三轮定向检索到三个榜尾，相关命中跨榜去重 | 已检查 | 主题筛选非全量逐篇读；#221 归属及 #284 版缺正文单独隔离于 §5，不用它们证明覆盖 |
| SRC-OPENREVIEW | 对 arXiv CS #221 按当次 workshop 同事件线索触发，定位到 [OpenReview 原件](https://openreview.net/pdf?id=85xH9cdmOh)；摘要页要求验证，两个元数据 API 本次均返回 403 | 受阻 | 取得可公开读取的精确公开日期；本行不是全站扫描，详见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Bootstrapping Vision-Language Learning with Decoupled Language Pre-training](https://arxiv.org/abs/2307.07063v1) | 2023-07-17 | 文本预训练出的软提示作为视觉连接器的额外监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定语言解码器和受测视觉桥的训练对照，不建立一般桥接配方 |
| [Learning to Retrieve In-Context Examples for Large Language Models](https://arxiv.org/abs/2307.07164v1) | 2023-07-17 | 用下游 LLM 的示例效用监督检索器，而不是以语义相似度代替效用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线似然依赖目标模型和示例协议，不改变 Ch74 的选例与独立验收原则 |
| [PiTL: Cross-modal Retrieval with Weakly-supervised Vision-language Pre-training via Prompting](https://arxiv.org/abs/2307.07341v1) | 2023-07-17 | 把已有类别标签转成图文预训练用的弱文本配对；2 + 1 + 2 = 5 | 标准完成 | 仅报告：类级文本只在受测配对和初始化下有效，不改变 Ch27 的实例标签真值边界 |
| [Safe DreamerV3: Safe Reinforcement Learning with World Models](https://arxiv.org/abs/2307.07176v1) | 2023-07-17 | 把代价预测和回报预测分开，代价进入想象轨迹选择而非单靠奖励；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#转移准确率不等于规划可用性)，模型分与真实反馈分验 |
| [Replay to Remember: Continual Layer-Specific Fine-tuning for German Speech Recognition](https://arxiv.org/abs/2307.07280v1) | 2023-07-17 | 选择层组与保留旧域真实样本分别控制适配和遗忘；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#早期回退还要区分暂态欠优化与持续遗忘)，对旧任务和各阶段单独验收 |
| [C3: Zero-shot Text-to-SQL with ChatGPT](https://arxiv.org/abs/2307.07306v1) | 2023-07-17 | 用 schema 约束输入，在评测执行结果空间聚合结构输出，不只按文本一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：评测环境内的离线对照，非运行期通用执行或安全机制 |
| [Using Large Language Models for Zero-Shot Natural Language Generation from Knowledge Graphs](https://arxiv.org/abs/2307.07312v1) | 2023-07-17 | 给定三元组的忠实性不能由生成流畅度替代，需核漏写和不忠实关系；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#验证没有遗漏必须先建立应出现事实的-inventory)，先定事实清单，再核遗漏与来源 |
| [Multimodal Distillation for Egocentric Action Recognition](https://arxiv.org/abs/2307.07483v1) | 2023-07-17 | 训练时多模态教师、推理时只留 RGB；弱教师与配权改变学生可回收的收益；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#输入资格缺失与派生模态)，训练特权观测不进入部署输入合同 |
| [Improving Zero-Shot Generalization for CLIP with Synthesized Prompts](https://arxiv.org/abs/2307.07397v1) | 2023-07-17 | 用类别名条件生成视觉特征补未见类，再适配 CLIP，报告基类回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定生成器和类划分下的取舍，不补一般未见类配方 |
| [Mega-TTS 2: Zero-Shot Text-to-Speech with Arbitrary Length Speech Prompts](https://arxiv.org/abs/2307.07218v1) | 2023-07-17 | 语音参考条件按音色、时长和韵律拆分；同机制比较中更长参考不改善全部指标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单一引擎及参考预算下的局部比较，不能外推任意长度或部署开销 |

## 4. 证据与知识整合

### [Bootstrapping Vision-Language Learning with Decoupled Language Pre-training](https://arxiv.org/abs/2307.07063v1)

§3.1、§3.3、图 2–3：用冻结语言解码器建立文本到固定长度软提示的目标，再给视觉桥提供额外监督；视觉桥仍消费配对图文。表 4 同一 OPT-2.7B 的 VQAv2 46.8→52.6 属于两个训练阶段都开启该监督的对照，不归功于任一阶段。部署不运行 P-Former，但增加了训练，换语言解码器不能假定旧师信号可复用；表 5 不构成 4M 对 129M 的同预算比较。

### [Learning to Retrieve In-Context Examples for Large Language Models](https://arxiv.org/abs/2307.07164v1)

§4 用目标答案在单个示例条件下的似然生成排序监督，经奖励模型蒸馏到双塔；打分费用发生在离线。§6.1 表 2 一轮训练对无奖励模型的均值 65.7 对 64.9，但 paraphrase 66.5 对 70.2，并非各任务都获益；表 3 仅四个 held-out 任务，不保证任意新模型或提示。部署仍有检索和示例上下文预算，原件不据此支持端到端时延结论。

### [PiTL: Cross-modal Retrieval with Weakly-supervised Vision-language Pre-training via Prompting](https://arxiv.org/abs/2307.07341v1)

§2 从已有类别标签生成训练对的文本侧，不需要额外对象检测器但仍消费标签；类级描述不是逐图实例真值。§3.2–3.3 表 2 的初始化及弱/真配对量并非逐行等价，表 3 的提示词对照仅支持该初始化、数据与任务下的结果。它改变样本监督来源，不同于 P-Former 用连续目标监督视觉桥。[ACM 正式出版记录](https://api.crossref.org/works/10.1145/3539618.3592038)标 07-18，不用后续版替代。

### [Safe DreamerV3: Safe Reinforcement Learning with World Models](https://arxiv.org/abs/2307.07176v1)

v1 §4.1–4.3、图 2：RSSM 的预测状态给回报与代价不同的解码和估值；PLAN 在每个决策点根据模型想象的轨迹筛选，LAG 路线当作不同比较，而非两者叠加后每种场景都更好。§6.1–6.3 图 4–5 分开报告回报和代价：图像模拟对照采用 5 个随机种子，目标任务 100 万、推物任务 200 万环境交互。§7 局限明确收敛时低代价不等于每一回合都满足约束；组合过度悲观可能损伤回报收敛。在线想象有每次决策的计算开销，模型估计不是实机安全证明。

### [Replay to Remember: Continual Layer-Specific Fine-tuning for German Speech Recognition](https://arxiv.org/abs/2307.07280v1)

v1 §3.3、§4.2 表 3：限定 Whisper-small 编码器和解码器最后六层时，加入旧域回放后 SVC-de / CV-de 的 WER 从 3.2/24.5 变为 3.0/18.1；这是两域的成对条件，不用不同层组的行归因回放比例。XLSR-53 全层条件增回放能改善旧域、但新域 5.5→5.6→5.9；旧数据的保留与再训练有访问和计算成本。测试只支持德语特定域和受测模型，并非一般遗忘消失。

### [C3: Zero-shot Text-to-SQL with ChatGPT](https://arxiv.org/abs/2307.07306v1)

v1 §4.1–4.3、§5：在 Spider 基准先限定表和列语境，再区分候选 SQL 的文本差异与基准执行结果差异。表 3 的 GPT-3.5 系统移除一致性，dev 执行准确率 81.8→80.5；表 1 的 test 82.3 来自完整系统，未给此消融的 test 对照，同页 77.5 是图 6 纵轴刻度。多次生成和比较带来额外推理及基准执行开销；图 6 的任一候选命中不是上线策略命中。结论限基准，不支持生产自动执行或正确性保证。

### [Using Large Language Models for Zero-Shot Natural Language Generation from Knowledge Graphs](https://arxiv.org/abs/2307.07312v1)

§4.2–4.3 保持小型连通图结构，比较事实、反事实和虚构内容。70 组各产生三个条件，作者最终手工标记表 3；众包三元组覆盖的一致性 κ≈0.016，未拿来当主要真值。设计上应分开核流畅度、漏写关系和不忠实关系：表 2 文本评价不能解释表 3 的错漏，虚构条件有 13/490 条漏写，事实条件为 2/490；结果受受测版本、提示和 KG-to-text 协议限制，不能外推为模型普遍优先相信参数记忆，也不是生产 RAG 测量。

### [Multimodal Distillation for Egocentric Action Recognition](https://arxiv.org/abs/2307.07483v1)

§3.2 由多个单模态教师生成合成监督，学生训练时使用该监督、推理只收 RGB。Epic-Kitchens 表 5 的同骨架 Action 38.3→41.2 属于标签与加权教师联合训练条件，不是每加一个模态都更好，§4.2 明示弱音频教师反例。§4.3 图 5 的 584.36 对 140.33 GFLOPs 是按在线计算光流的三教师组合对单 RGB Swin-T 算一次输入更新和分类的计算量，不是设备时延、能耗或等质量部署保证；训练仍需额外模态和教师，配权需留出验证数据。

### [Improving Zero-Shot Generalization for CLIP with Synthesized Prompts](https://arxiv.org/abs/2307.07397v1)

v1 §3、图 1：训练侧按类名产生视觉特征供 CLIP 适配，不生成真实图像，也不等于不需要基类图像。§4.2 表 1 同用 CoOp，平均新类 63.22→73.69 同时基类 82.69→80.03；新类仍不是在任何设定下都胜过原始 CLIP。表 2 的跨数据集效果出现 Flowers102 和 FGVCAircraft 的细粒度限制；代价是额外生成器和适配，不能从准确率表推出推理或训练节省。

### [Mega-TTS 2: Zero-Shot Text-to-Speech with Arbitrary Length Speech Prompts](https://arxiv.org/abs/2307.07218v1)

v1 §3.1–3.3、图 1：把音色、时长和韵律的条件分开，放宽固定单段参考假设。§4.2 表 3 改变参考条件时 LibriSpeech test-clean 的 WER 基本不变，主观韵律和相似度是不同指标；同时改变多类参考预算不能归因给其中一条支路。§4.3 表 4 固定同一参考预算再分别替换时长和音色模块，支持模块作用的局部对照；标题的任意长度不证明无限扩展、固定推理成本或实际身份。只采用原 v1，不拿后续标题的版本加入。

## 5. 缺口与下一步

- **当前可执行：** 无。两批证据、C3 消融口径、全部 Books 处置和来源停止点已复核。
- **本窗终态保留项：** 下面具有具体外部缺口的日级索引和具名材料不用于正面证据、Books 或无遗漏断言；到达各自的原件及授权条件才定点重开。
- arXiv #221 [Population Expansion](https://arxiv.org/abs/2307.07477v1)：日榜确认 07-17，但[非作者定位的 07-15 workshop 快照](https://web.archive.org/web/20230715035818id_/https://fl-icml2023.github.io/)只给 accepted papers 路径，不能证实这个确版当时可访问；Apple 公告和程序日期也不能代替。维持 §3 之外，只在取得能判定具体 PDF 首次公开日期的原始记录时重开；不重复发起本轮查询。
- CS #391 已完成逐页版差；#332 的 v3 公式乘号经渲染证实本就存在，是抽取漏符，不是设计修复。#284 [BARGAIN-MATCH v2](https://arxiv.org/pdf/2203.14064v2) 报告窗中的 PDF 从模型与问题陈述跳到参考文献，不能以 v1 或后发 v3 的结果代填；取得当窗含方法、实验的确版或发布方明确等价版本时只重开此项。[其余比较和待核点](../_sources/daily-20230718/DISCOVERY.md#后批版差与恢复)见记录。
- [ChatGLM2-TPU](https://github.com/sophgo/ChatGLM2-TPU) 的项目首页可读，但历史 API 本轮 403；Z.ai 的 07-17 文档合并只证实当日回引。待取得移植仓同期文件树、可核时间的发布/PR 或归档，不采用现版速度或日期代填，不把该线索记为 GLM 新版或正项。
- 百度 [千帆 2023-07 更新小节](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 的 ERNIE Lite 输入上限及延时升级只标月份。精确语句及官方域定向检索未找到日级原件；要用当时的日级公告、变更记录或同期快照确认是此项升级并落在本窗，单有同型号服务文档不够。目前不列候选、不引用其性能作当日结论。
- §2 其余机构缺口只在可按日裁的历史目录或带明确日期的官方技术原件到达时重开，暂停来源仅待用户授权。不以 RSS 或一篇相邻公告替代整机构覆盖。

## 6. 复核

复核者：本轮主协调（非 07-18 报告作者）
结论：通过

[整日非作者复核](../_sources/daily-20230718/FINAL_INDEPENDENT.md)复用两批候选回执，并定点读回 C3 更正、来源停止边界和余下 Books 处置。未写 Books。机器校验通过，仅检查报告结构与一致性。
