# 2023-12-08 Daily：首批准入与代表排除

北京时间来源窗 2023-12-07，UTC `[2023-12-06T16:00Z, 2023-12-07T16:00Z)`。2026-12-09 22:25–22:27 +08:00 启动。未用 Catchup、已暂停来源或其他报告的候选。

## 实际覆盖边界

- [CDX 精确日期查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231207&to=20231207&output=json&filter=statuscode:200)用日粒度成功，上一次时分秒过滤 HTTP 503 未当成不存在。实际 [05:01:04Z](https://web.archive.org/web/20231207050104id_/https://arxiv.org/list/cs/new)、[14:52:25Z](https://web.archive.org/web/20231207145225id_/https://arxiv.org/list/cs/new) 均 HTTP 200，1109144、1109145 bytes；三栏均为 Thu 7 Dec，New 309（#1–309）/Cross 47（#310–356）/Replace 205（#357–561），编号、ID、区段一致。[同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)名义批次为前一 ET 自然日晚 20:00，UTC 12-07 01:00；以实榜而非名义秒数确认该批。
- 在 12 类合同 CS 分类范围，只查 LLM 预后训练/评测、长上下文、Transformer/推理、编译/GPU/并行、生成与跨模态/VLA、检索和 Agent。来源实榜用于按主题标题补检；DataCite 以 2312.02–04 开头的可核 DOI 第 1 页（每页 1000，均满但等于总数）按 registered BJT 切片作交叉发现，不把登记当公开，也不等同替换事件。尚未关闭全主题、高信号修订及所有机构。

## 首批拟入选

| 来源原件 | 原有约束 → 原文的设计增量 → 核验要点 |
| --- | --- |
| New #12 [Abrupt learning in ICL](https://arxiv.org/abs/2312.03002v1) | 经验上 ICL 随训练突然出现 → 在最小 attention-only 的受控学习问题中，分解 induction head 前的进度变量与串联非线性学习 → 检查词频/重复率如何竞争 in-weights 与 in-context，而不是把玩具实验当模型普遍定律。 |
| New #47 [Visual Program Distillation](https://arxiv.org/abs/2312.03052v1) | 在线组合工具受流程遗漏和多模型加载成本限制 → 将经执行检查的程序翻译成训练推理文字，蒸馏到单个 VLM → 检查训练时程序成本、验证范围和无显式工具的可迁移边界。 |
| New #70 [LLMCompass](https://arxiv.org/abs/2312.03134v1) | 同一硬件带宽/FLOPs 不反映实际并行映射 → mapper 与面积成本模型一起搜索和评估 → 核实真实 A100 对照及硬件反事实是模拟，不把较优估算当现存部署。 |
| New #97 [Block Caching](https://arxiv.org/abs/2312.03209v1) | 不同去噪块随时间变化不同 → 按块定复用间隔 → 量化与减少 NFE 的同预算取舍，避免把同局部出力归为无损。 |
| New #127 [VLFM](https://arxiv.org/abs/2312.03275v1) | 几何 frontier 不能识别先去哪个语义位置 → 深度地图约束可达，RGB/VLM score 做语义导航先验 → 检查语义评分与明确几何状态/真实控制之间的接口，仿真与实机分开。 |
| New #190 [Compressed Context Memory](https://arxiv.org/abs/2312.03414v1) | 在线历史单调变长 → 条件 LoRA 将新块更新为可持续压缩的模型记忆 → 核 token 持久化、注意力开销及遗忘反例，不与随机访问的原证据等同。 |
| New #233 [FRDiff](https://arxiv.org/abs/2312.03517v1) | 减 NFE 改求解器更新次数，feature reuse 改每步成本 → 联合分配而非把各自倍率相乘 → 核对同一质量/耗时的比较及模型、采样器边界。 |
| New #300 [Discrim-Eval](https://arxiv.org/abs/2312.03689v1)，[Anthropic 官方页](https://www.anthropic.com/research/evaluating-and-mitigating-discrimination-in-language-model-decisions)同家族 | 汇总接受率掩盖群体判断差异 → 受控替换人口字段并固定情境，分报告不同方向偏差 → 查统计模型、模拟情境、措施有效条件，不能把代理降差写成现实公平或决策许可。 |
| [Purple Llama](https://ai.meta.com/blog/purple-llama-open-trust-safety-generative-ai/) 官方日级 12-07，待定位同版 | 推理服务需要独立 I/O 审核和风险评测 → 分类器按策略读取不同交互角色、评测分开合规和安全能力 → 先核具体工件和版本/时钟；安全证据仅用防御评估范围与误判边界，不提供攻击样本或工作流。 |

## 代表排除、同家族与待办

- New #20 [天气与气候基础模型综述](https://arxiv.org/abs/2312.03014v1)属于暂缓的 AI for Science，并未对项目主线给出新受控机制证据。Cross #342 [PneumoLLM](https://arxiv.org/abs/2312.03490v1)聚焦专科诊断，将文本分支和对话头改为分类，不把一种专科分类改进直接升级成通用多模态表示验证。
- New #73 [FlexModel](https://arxiv.org/abs/2312.03140v1)是范围内的边界样本；包装分布式 hooks 的可用性不能自动作为研究增量，先定点核其是否实际维护设备/分片身份并改变可复查观测。不要因关键词「分布式」自动收，也不要因开源库形式自动排。
- [Meta Imagine 当窗事件](https://about.fb.com/news/2023/12/meta-ai-updates/)的原始时钟是 12-06 09:00 PT，机器字段 17:00:14Z，即 BJT 12-07 01:00。原事件公布产品交互和即将上线的图像水印，尚未证明水印机制或同日已大规模部署；[Emu Video/Edit](https://ai.meta.com/blog/emu-text-to-video-generation-image-editing-research/)与 [Stable Signature](https://ai.meta.com/blog/stable-signature-watermarking-generative-ai)的技术页明显早于本窗，别用产品页日期重收这些家族。后注 12-12 另隔离。
- [DeepMind Publications p8](https://deepmind.google/research/publications/page/8/)独立找到 12-07 Dynamic Evaluation 条目，[arXiv 稿](https://arxiv.org/abs/2403.01518v1)是 2024 提交；需从作者页或当期 workshop 原件判断当窗是否曾给出同核心公开正文，不能因 index 日期与后发 arXiv 不同直接定为本窗论文。
- 继续从本榜约定主题扫剩余标题与具有修订/安全/纠错信号的替换，核首批作者早稿和适用时区；其余每日来源逐一走同窗原始入口。首批等待非作者，其他机构与排除可独立推进。

## 校准后停点与机构补核

- [CALIBRATION](CALIBRATION.md) 已到，新增准入 #73 FlexModel（分片张量重建、干预、回写路径），不把仅包装 hook 当贡献。Purple Llama 公告分发由 [Meta Newsroom 原稿](https://about.fb.com/news/2023/12/purple-llama-safe-responsible-ai-development/)的 `article:published_time=2023-12-07T14:30:02+00:00` 确定进窗；只审防御性角色分类与安全测量，不把分类器、技术报告和分发工件混成一个时钟。Dynamic Evaluation 的 [NeurIPS 会稿](https://openreview.net/forum?id=iRz8qi7QB8)需要定点证实公开时刻，不以 2024 arXiv 或作者索引取代。
- [Seed 历史接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)请求 `x-tt-locale: US/CN`，论文 `article_type=1`、博客 `article_type=2`，年过滤 2023、页 0、count 20、时间倒序，无后页。US 论文实收 11 条而总数 12，夹窗为 PixelLM（目录 12-04）与 Vista-LLaMA（12-12）；CN 论文总 12 未返实体；博客两 locale 此端点均实际 0（仅该端点）。没有用近两条目录日期代论文首公开；恢复缺记录需标题与实际发布日期。
- [千帆官方 2023 年 12 月变更账](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)明确本窗有 12-07 评估裁判选项、Prompt 评估、历史交互记录、已有模型/压缩模型接入、Post-pretrain 相关文档与 SDK。先保留运行时/产品事件与作者训练机制分开的证据，下一步定点查裁判任务口径、压缩模型实际公开技术材料；其他基本 UI、已有资产曝光及文档不从功能名自动变成新架构。

- **Cloud TPU v5p 补拟准入，待非作者：** [独立 Cloud 原文](https://cloud.google.com/blog/products/ai-machine-learning/introducing-cloud-tpu-v5p-and-ai-hypercomputer)原 HTML `published_time=2023-12-06T15:00:03-0800` 是 BJT 12-07 07:00:03，直接定公布边界。前窗 Gemini 官文主要公布型号名，没有披露这页的 v5p 3D torus / 每芯片 ICI、跨片容纳能力，以及 AI Hypercomputer 怎样和 v5e 的价格工作点作区分。拟以 Ch54 硬件扩张/带宽层次为主，初判 2+2+2=6：再核官方规范、内部基准的分母（芯片归一、工作负载和软件版本），不把名义 ICI、峰值 FLOPs 或售价视为真实生产模型性能，不以 v5p 回写此时 Gemini 的 v4/v5e 训练原稿。

## 机构同族与接口定点复查

- **Imagine 不另计研究候选。** [当期原文](https://about.fb.com/news/2023/12/meta-ai-updates/)在 BJT 12-07 01:00:14 公布面向美国的新 standalone 网页；同文把底座指向已有 Emu，不是公布新权重或评价。[Emu 研究原件](https://ai.meta.com/research/publications/emu-enhancing-image-generation-models-using-photogenic-needles-in-a-haystack)早有质量微调机制，[11-16 原文](https://ai.meta.com/blog/emu-text-to-video-generation-image-editing-research/)明确 Emu 已支持消息中的 Imagine，编辑/视频亦早于本窗单独发布。12-06 的隐形水印原文用未来时，只说明模型生成与匹配检测的功能及计划，无可复核运行证据、阈值或具体研究版本；[10-06 Stable Signature](https://ai.meta.com/blog/stable-signature-watermarking-generative-ai/)另为早期可核研究，不能因此认定 Imagine 用同确版。新网页入口、未来部署、既存研究三者分开；截止此原件无新技术候选。更广 Meta Research 目录仍未结束。
- **千帆，确定平台变更、不反推算法。** [12-07 变更账](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)具体记录创建评估任务加入 ERNIE 4.0 裁判选择、多 Prompt/多场景在线评分和诊断、发布压缩模型相关 API。可确认的是添加评审角色、平台功能或接口，不是新增独立评分算法、裁判可靠性实验、按缓存矩阵重评分的变更；[现行模型评估](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Hliu6wp0e)和 [Prompt 评估](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/ilpukpaiq)含后更新内容，不把当前裁判/计费或局部重算细节回写 2023。Post-pretrain 指南、记录界面及 SDK 包装本身不构成新训练/推理机制。
- **压缩模型区分日级事件。** 官方[模型卡](https://qianfan.cloud.baidu.com/qianfandev/model/88)的千帆预置标签是 `2023.12.08`，不是 `12.07` 的接口账，两者未证明同一个技术发布时钟。正文大量复用原 Meta Llama 2 介绍；[官方 API 文档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/floqj7kuh)与变更账只并列量化/稀疏/算子优化，无确版精度、稀疏结构、后端及相同质量/延迟口径足供该模型因果判断。仅保接口变更，不计为模型压缩论文或非作者证据；如果取得 12-07 已公开的具名确版报告／权重与对应配置、或明确体现部署取舍的同版比较，才定点重开。技术博客仍另查。
- **Qwen 12-07 具名差分拟准入。** [72B-Chat 制品默认支 API](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main)返回 [c23acd5](https://huggingface.co/Qwen/Qwen-72B-Chat/commit/c23acd50b623e0087fc17486f4ef98b11658ace5.diff) `2023-12-07T03:10:18Z` = BJT `11:10:18`。本次仅 torch SDPA 非量化 KV 分支把 mask 展开的 query 轴由 key 长度改为交换维度后的实际 query 长度；前一修订只是移除读空 `causal_mask` 的路径，不能重复计算；此步让遮罩对齐 q≠k 的缓存读形状，但未执行、也不验证 FlashAttention、量化 KV 或所有输入。送独立准入，不称新模型。Audio-Chat 同主支近边界 11-30 / 12-08 不证此窗独立变化，博客其它产品保持未覆盖。
- **其它官方目录抽查。** [Meta AI Blog 第 8 页](https://ai.meta.com/blog/?page=8)在 AI Alliance（页面标 12-04）与后继 2024-02-15 V-JEPA 之间只列 Purple Llama（已处理），仅这个当前选择性分页，不等 FAIR 研究全目录。[DeepMind 论文目录第 8 页](https://deepmind.google/research/publications/page/8/)对应 12-07 的唯一索引行是已打开的 Dynamic Evaluation，12-08 POMRL 及 12-06 多项仅作边界；不是独立证明该稿本窗已公开，也未代 Google Research 论文目录。官方域补检关键词未给 OpenAI/Anthropic 额外当窗具名研究，来源本身仍须恢复实际历史目录或 RSS 对应切片。

## Cross 和 Replace 主题续扫

重扫 08 日两份同序实际榜的 Cross #310–356 全栏标题，整段题摘实读 12 项（#310/315/321/331/333/341/344/346/347/348/349/352）。另以 Replace #357–561 的全栏标题定位修订信号，替换栏不含摘要，未把标题当父子正文差分。

| Cross | 主题与处置 |
| --- | --- |
| #310 [Zipformer](https://arxiv.org/abs/2310.11230) | 多帧率 U-Net encoder、复用注意力及 ScaledAdam 有实质，但已有十月 arXiv ID，同榜也列在 Replace #505；不以交叉曝光重收旧机制，转 exact 版本差分。 |
| #315 [Generalized Hopfield prototype learning](https://arxiv.org/abs/2312.03012v1) | 拟准入模型学习动力学：非线性强度跨鞍结时改变逐次原型分叉顺序/记忆分布，读小系统解析与仿真成立条件；不引入生物类比作事实，也不外推 Transformer。须先确认主分类确切首发事件。 |
| #346 [Invariance & Causal Representation Learning](https://arxiv.org/abs/2312.03580v1) | 拟准入理论反证：只用机制不变性仍不能识别潜在因果变量，相关表示目标要另证约束可辨；查输入、干预约束和反例范围，不从题摘推所有识别均不可能。须先确认主分类确切首发事件。 |
| #333 / #341 | 核方法谱预条件的对数采样结论限于核迭代求解，未给出与本项目训练当前约束的连接；表格单点 Shapley 精度是解释估计在输入分布边缘的统计提醒，不变成 LLM 内部可解释性保证。 |
| #347 / #348 | RMDP 的两种矩形不确定性集改变长平均回报的策略性质；旧主动采特征工作延展到静态观测。二者保留假设条件但未将机制连接当前模型后训练或 Agent 执行决策；#348 交叉事件本身亦不证首发。 |
| #331 | 隐私风险评价保留低假阳性下须看审计统计可靠性这一防御检查；不引入可操作的数据成员推断方法。 |
| #321 / #344 / #349 / #352 | 分布式麦克风信号处理、专科题库分类、说话人验证步长和预训练语音/语言模型接合，题摘所示分别未证主线的可迁移机制或反证；#349 并非 Google Gemini。#342 专科多模态边界见前。其余标题清晰范围外，包括医学、AI for Science、量子、非模型优化和领域工程。 |

**Cross 日期查闭。** #315 在主大类 Condensed Matter 两真页 [12-07 05:09:13Z](https://web.archive.org/web/20231207050913id_/https://arxiv.org/list/cond-mat/new) 与 [05:21:21Z](https://web.archive.org/web/20231207052121id_/https://arxiv.org/list/cond-mat/new) 均为 250900 bytes、Thu 7 Dec New #4；[12-06 14:18:20Z](https://web.archive.org/web/20231206141820id_/https://arxiv.org/list/cond-mat/new) 是实际 Wed 6 Dec 榜，本 ID 不在该页。`v1 12-04 21:28:14Z`、DOI 12-07 02:12:53Z 的可能区间单独跨日，采用主类实榜，非以 Cross 或登记独证。#346 主类 stat.ML 同日 CDX 空，组合：[arXiv 唯一 v1](https://arxiv.org/abs/2312.03580) 提交 `12-06 16:16:31Z` = Wed 11:16:31 EST，适用同期日程最早 `12-07 01:00:00Z`；[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.03580) 由 `arxiv.content`、`findable` 登记 `12-07 02:27:17Z`，从最早至最晚均在 BJT 12-07，且真实 CS Cross #346 成阳性旁证，不把登记时刻当实际公告。两项均可送独立准入，不证明站外首发。

### Replace 第一组精确父子

日期均用真实 Replace 栏配相邻该 ID 的官方版本历史，没用各自提交日。八对 exact arXiv PDF 实取并抽版本差分；拟收仅按实质差额送独立准入，不重收旧方法。

| 编号、父子 | 本窗差额或代表排除 |
| --- | --- |
| #439 [AlpacaFarm v2](https://arxiv.org/pdf/2305.14387v2) → [v3](https://arxiv.org/pdf/2305.14387v3) | 拟收新增 DPO 基线：§3.3、Table 2 的 46.8±1.7 模拟 win-rate 与 PPO 46.8±1.8 点估计相同，DPO 真人栏缺测，PPO 真人 55.1±1.7。拟核相对判分和训练分母；不把两数接近写成真人等价，也不复算模拟器旧设计。 |
| #505 [Zipformer v1](https://arxiv.org/pdf/2310.11230v1) → [v2](https://arxiv.org/pdf/2310.11230v2) | 拟收新增附录 A.4/T7–8：原 encoder 既有，本版给动态时长分桶训练条件、增加 CTC 与 CTC/AED 头的 LibriSpeech 比较；拟核 decoder、解码、训练配置与实际取舍，不只把文字重排当新贡献。#310 Cross 是同族，不另计。 |
| #539 [Nash LFHF v2](https://arxiv.org/pdf/2312.00886v2) → [v3](https://arxiv.org/pdf/2312.00886v3) | 拟收 §7 式 (9) 纠错：原梯度估计乘上下文级 KL 常数，本版改为该已采样响应的 log-ratio；题面常数乘 score function 期望可消，不能当有正常正则梯度。只核修正所支持的算法表述及同文其他公式，不称跑过实验或主目标改版。 |
| #490 [TpuGraphs](https://arxiv.org/abs/2308.13490) v2→v3；#533 [Subspace Activation Patching](https://arxiv.org/abs/2311.17030) v1→v2 | 各 21 页与 58 页的归一机读文本逐词一致，仅版本/发布标记不算机制变化；未以该结果证明 PDF 所有嵌图或工件全同。 |
| #502 [LLMLingua](https://arxiv.org/abs/2310.05736) v1→v2；#532 [Length Generalization](https://arxiv.org/abs/2311.16173) v1→v2；#551 [PEFA](https://arxiv.org/abs/2312.02429) v1→v2 | 抽出实差分别是压缩标签拼写、一个动词时态、作者/引用和标点。无正文机制/数字表差额；PEFA 不重计其前窗 v1，非声称所有已有外围工件已比。 |

尚可执行的下一位点为 #531 的 v2→v3 防御结论差额（只核防护边界），然后优先 #408/411/429/436/441/446/467/481/495/499/534/543/560/561 的高信号修订。两项 Cross、三项 Replace 与 Qwen 局部变更已经可交非作者，不用等其余；尚未进入作者全文证据审阅，不准共签 §6。
