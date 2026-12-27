# Daily Research — 2023-03-03

**规范：** V3
**窗口：** 2023-03-02 ～ 2023-03-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T11:21:56+08:00

## 1. 结论

实取 arXiv `cs.AI` 本窗公告、三页补助 DOI 与 OpenAI 同期 API 原发布；缺全 CS 同期页面。17 个家族通过确版证据及独立日级复核：12 个首次事件、5 个重要修订。证据边界包括流式翻译的发射时刻与实际耗时、分层生成的步数与各层费用、API 接口与未披露的内部机制。EnGCN v2 改正主表绝对值并撤回原表现声称，不是论文撤稿；Google 本窗 Atom 博文只回顾 2022 研究。Books 5 项已有覆盖、12 项仅报告，无实际书稿改动；§5 缺档保留，不证无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 早快照](https://web.archive.org/web/20230301171100id_/https://openai.com/research)及[晚快照](https://web.archive.org/web/20230302000722id_/https://openai.com/research)，News RSS 1,492 项定窗为 0；独立取得[本窗 API 原发布](https://web.archive.org/web/20230301180254id_/https://openai.com/blog/introducing-chatgpt-and-whisper-apis)及 [03-02 北京首帖](https://community.openai.com/t/80485.json) | 已检查 | RSS 后更新不替发布原件，实际只代表已检查的入口 |
| SRC-ANTHROPIC | 旧 Research 精确窗 CDX 空；现行 Research/News 与[此前研究](https://www.anthropic.com/research/superposition-memorization-and-double-descent)、[后续 Claude 公告](https://www.anthropic.com/news/introducing-claude)为定点可见切片 | 受阻 | 缺同期研究日目录或具名首发 |
| SRC-GOOGLE-AI | [精确 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-01T16%3A00%3A00Z&published-max=2023-03-02T16%3A00%3A00Z&max-results=50)有 1 项：2022 KTN 的介绍；Pubs 和 DeepMind 旧 Research 的精确 CDX 空，现行 Publications/DeepMind News 年参数未恢复同期目录 | 受阻 | 两条 Research/出版题录需要同期日期载荷 |
| SRC-META-AI | [Newsroom API 日期切片](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-01T00%3A00%3A00&before=2023-03-02T23%3A59%3A59&per_page=100&_fields=link,date,date_gmt,title) 0；[Blog 页 16](https://ai.meta.com/blog/?page=16)仅见界外近邻，FAIR 两旧入口 CDX 空 | 受阻 | 缺 FAIR 历史日题录，不以 Newsroom 代论文 |
| SRC-QWEN | [通义千问原始官宣](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)日期 04-11，本表限具名 Qwen 模型线 | 不适用 | 不外推阿里其它研究 |
| SRC-DEEPSEEK | 现名 Site 精确 CDX 空，所知 [DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder#news)公开线在本窗后 | 受阻 | 不把缺档或后建公开仓当组织不存在的证明 |
| SRC-MOONSHOT | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2) Moonshot AI 于 2023-04 成立，只限 Moonshot/Kimi 这条路线 | 不适用 | 不外推创始团队更早研究 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问、未查 CDX | 受阻 | 用户明确解除暂停时才重开 |
| SRC-ZAI | Research 历史精确 CDX 空；[ChatGLM-6B 官方仓](https://github.com/zai-org/ChatGLM-6B)可见活动晚于本窗；旧 GLM 分支的定窗 REST 限流 | 受阻 | 缺同期机构题录或具名研究原件 |
| SRC-BYTEDANCE-SEED | [2023 官方年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)默认四类各 0；非作者以 `x-tt-locale: en-US` 复取四类均终页，11/0/0/0，英文论文日期标签无北京 03-02；历史主入口精确 CDX 空 | 受阻 | 当前语言切片的日期标签不代历史完整目录；缺同期载荷或具名带日原发布 |
| SRC-BAIDU-ERNIE | 技术 Blog 精确窗 CDX 空，旧 ERNIE develop 分支的定窗 REST 限流 | 受阻 | 缺同期技术目录或带日期的具名原发 |
| SRC-XIAOMI-MIMO | [小米披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)第一代公开 MiMo 模型线起于 2025-04 | 不适用 | 仅 MiMo，不外推集团研究 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)现档可达，历史精确窗 CDX 空；[公司披露](https://ir.minimax.io/corporate-information/company-profile)支持当时已存在 | 受阻 | 缺同期技术题录或具名版本和日期 |
| SRC-ARXIV | [同窗 cs.AI 日榜](https://web.archive.org/web/20230302233348id_/https://arxiv.org/list/cs.AI/new)为 1–94，New 1–5/Cross 6–46/Replace 47–94；全 CS 与其它 11 个目标分类 `/new` CDX 未取回本窗公告；[DataCite 补检](../_sources/daily-20230303/DISCOVERY.md#实际公告与补助入口)三页 751 个不同 DOI，按主题定点约束 v1 日期，具名信号按父版和早稿收束 | 受阻 | 不能用 v1 登记补足其它分类的 Cross/Replace；原档缺口按 §5 处理 |

## 3. 候选与判断

[首批独立准入](../_sources/daily-20230303/ADMISSION_COORDINATOR.md)的 10 篇 arXiv v1 依据同 ID 的公告最早界与 `arxiv.content/findable` 上界定在北京时间 03-02，Teriyaki 另有 cs.AI New #2。OpenAI 的公开界来自官方还原正文和时间戳；后核 SpeechPrompt 的独立新文在本榜 Cross #46。[首批三项修订](../_sources/daily-20230303/REVISION_INDEPENDENT.md)与[后续具名独立准入](../_sources/daily-20230303/FURTHER_ADMISSION_INDEPENDENT.md)区分精确版本，不增加同家族评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Visual Context and Dynamic Injection (VDI)](https://arxiv.org/abs/2303.00040v1) | 2023-03-02 | 在静态图文特征上补文本条件的时间上下文和帧间空间变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Plain Point Transformers](https://arxiv.org/abs/2303.00086v1) | 2023-03-02 | 把不参与重建的 drop patches 与 mask 后要预测的 patches 分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Convolutional Visual Prompt](https://arxiv.org/abs/2303.00198v1) | 2023-03-02 | 无标签测试时将可写输入变换约束到卷积参数空间；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#测试时适配必须声明可写对象与重置) |
| [Hidden Markov Transformer](https://arxiv.org/abs/2303.00257v1) | 2023-03-02 | 将同一目标词的源前缀发射时刻作为潜状态训练，单验平均滞后与算时；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Collage Diffusion](https://arxiv.org/abs/2303.00262v1) | 2023-03-02 | 各层区域和文本语义可分别控制，局部保留与全局协调独立；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GPT-3.5 robustness evaluation](https://arxiv.org/abs/2303.00293v1) | 2023-03-02 | 分开清洁任务、普通标注变体与各端点的局部能力排序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [Mask-Shift Restoration](https://arxiv.org/abs/2303.00354v1) | 2023-03-02 | 邻块保留局部相容，低分辨率恢复提供全图条件，评价责任不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Teriyaki](https://arxiv.org/abs/2303.00438v1) | 2023-03-02 | 普通符号任务中分开生成伪似计划、形式可验证性和时间口径；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#学习到的-transition-只能验证候选不能提交环境事实) |
| [Lazy Model-Based Policy Search](https://arxiv.org/abs/2303.00694v1) | 2023-03-02 | 优势目标连接模型拟合与局部策略改善，不默认每轮精确内求解；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [StraIT](https://arxiv.org/abs/2303.00750v1) | 2023-03-02 | 共享码本的两套粗细 token 序列先后依赖，层内并行；重验两层计算与实际耗时；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ChatGPT and Whisper APIs 首发](https://web.archive.org/web/20230301180254id_/https://openai.com/blog/introducing-chatgpt-and-whisper-apis) | 2023-03-02 | 从产品能力到结构化消息、确认的 API 版本与数据使用合同；2 + 2 + 2 = 6 | 深入完成 | 仅报告：历史发布与政策，不作为现行规范或内部机制 |
| [SpeechPrompt v2](https://arxiv.org/abs/2303.00733v1) | 2023-03-02 | 由固定 speech-unit 到标签映射转为消费整个输出分布的可学习读口；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Do Transformers know symbolic rules? v3](https://arxiv.org/html/2203.00162v3) | 2023-03-02 | 重要修订：重做生成/检测任务对照，并将新词零样本与训练后词表翻转分开；不重复评分 | 深入完成 | 仅报告：具体 T5 任务与输出合同，不授规则机制的内在实现 |
| [WSGAN v5](https://arxiv.org/html/2203.12023v5) | 2023-03-02 | 重要修订：新增原始弱监督投票直接作生成条件的训练非收敛反侧；不重复评分 | 深入完成 | 仅报告 |
| [Analog Bits v2](https://arxiv.org/html/2208.04202v2) | 2023-03-02 | 重要修订：增加更少评估次数的连续求解器在三种离散编码上的正反对照；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的采样路径重验](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验)已区分去噪目标、离散表示、求解路径和实际成本 |
| [IRIS v2](https://arxiv.org/html/2209.00588v2) | 2023-03-02 | 重要修订：新加两种空间 token 粒度及更长交互的闭环回报对照；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 像素重建与环境验证](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#latent-world-model-可以绕过像素重建但不能绕过环境验证)已要求分验重建、动作响应及控制效用 |
| [EnGCN v2 图规模结果纠正](https://arxiv.org/html/2210.07494v2) | 2023-03-02 | 重要修订（结果纠正）：替换 ogbn-products 绝对数值、补无 SLE 对照，不再支持旧排名；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Visual Context and Dynamic Injection (VDI)](https://arxiv.org/abs/2303.00040v1)

v1 §§3–4 由图文联合预训特征出发，一路用文本相关的上下文注入、一路增加空间动态特征，测试未见词的视频时段定位。[Table 3](https://arxiv.org/html/2303.00040v1#S4.T3) 中 Charades-STA 基线 R@1（IoU=0.7）24.17／mIoU 39.50；只做无文本查询的上下文注入为 25.32／39.43，使用特定文本查询的一路为 29.35／40.61，双路为 28.63／41.60。注入有新配对与帧处理成本，两个指标不能互代，联合也不在所有阈值上最强。仅报告局部定位证据，不取视频，也不从未见词切片推出完整事件理解。

### [Plain Point Transformers](https://arxiv.org/abs/2303.00086v1)

v1 §§3–4 在稀疏点云预训中区分目标 mask 与完全 drop 的 patch；前者仍是重建目标，后者用来降低从邻域猜遮挡块的机会。[Table 5](https://arxiv.org/html/2303.00086v1#S4.T5) 的 FPC／512 patches、保留 25% 对照，不 drop 时 AP25/AP50 62.7/42.2，50% drop 时 64.1/43.0；40% drop 的 AP50 44.3 更高，但 AP25 63.4。保留数相同不表示被重建目标数或总算量相同；Table 7 不同 patch 数的内存／延时也不直接当训练同配置因果。只保留该稀疏几何和遮盖配方对照，不写通用点云规模规律。

### [Convolutional Visual Prompt](https://arxiv.org/abs/2303.00198v1)

v1 §§3–5 用无标签测试信号优化输入侧的小卷积变换，不让冻结分类器权重或高维自由逐像素提示承担同一写入权限。[Table 2](https://arxiv.org/html/2303.00198v1#S4.T2) 的 ResNet50 在 ImageNet-C 的 mCE 基线 76.87，CVP-F3† 75.88；ImageNet-R 错误 63.83→63.56，同表可训练 patch prompt 为 68.86。ImageNet-A 仍有 99.2% 错误；收益小且与基座、自监督和优化步骤联合，不保证逐请求低延时。Ch23 的测试时更新已有可写对象、冻结基线、优化费用、重置和跨域反侧，保留本表作为历史实例。

### [Hidden Markov Transformer](https://arxiv.org/abs/2303.00257v1)

v1 §§3–5 用源前缀的多个可发射状态承载同一个目标词，以有序潜状态边际化学习译文与等待；不是服务器 decode 的调度器。[Table 2 同图组](https://arxiv.org/html/2303.00257v1#S5.T4) 的边际化为 AL 3.46／BLEU 29.29，仅优化最可能状态为 1.77／24.02，比较点不同不能声称等滞后质量多 5.27。[Table 1](https://arxiv.org/html/2303.00257v1#S4.T1) 中 wait-k 为 0.205 s/batch、0.0108 s/token，对 HMT 的一组选项 0.531／0.0204；用原语言对和配置，不把源词滞后单位当实际计算秒或全服务时延。仅报告同步翻译定点权衡。

### [Collage Diffusion](https://arxiv.org/abs/2303.00262v1)

v1 §§4–5 接受全图文本和逐层 RGBA／描述，一路约束区域关联，一路允许整体变化以协调原拼贴。§5 无人介入的比较共八个场景，与只用合成图的全局和 self-attention 保持基线对读，及有／无某个局部条件的去项；证据是定性场景，有些过强保持会阻碍全局协调，不给可靠同质量平均数。交互例每轮生成十个候选供人挑选，不能把选后的效果当单样本；扩散、层标注和重试都要付费。只用 v1 文字和条件边界，不取图或用后版填写实现。

### [GPT-3.5 robustness evaluation](https://arxiv.org/abs/2303.00293v1)

采用 [v1 PDF §3.2–3.4、§4.7.1 与 Table 22](https://arxiv.org/pdf/2303.00293v1#page=23) 的 21 数据集覆盖定义、清洁基准和普通部分序列标注聚合，比较的是当时特定 `text-davinci-003` 响应，不是当日本报告的 `gpt-3.5-turbo` 聊天 API，后者不据此取得评价。Table 22 中 0/3/6/9-shot 的 CoNLL-2003 得分 51.83/59.45/61.51/74.49，MRPC 是 74.50/79.00/77.60/78.20；更多示范不是同分布统一改善。标签人口、不同模型的监督、上下文和采样均改变比较/费用。Ch66 的基准分布、任务切片与当时版本边界已覆盖；不读取或采用对抗样本、提示攻击与复现方法。

### [Mask-Shift Restoration](https://arxiv.org/abs/2303.00354v1)

v1 §§3–5 把局部拼接与全局结构分开：固定方形去噪器先靠相邻重叠约束保局部相容，层级分支再用小尺度全图作更大结构的参考。[Figs. 4–5](https://arxiv.org/html/2303.00354v1#S3.F4) 的大图补全只是定性对照，局部 patch 裁切可不跨边界理解整体；4× 超分和加噪 4× 的设置使用不同采样次数，不能当等预算耗时消融。片数、重复去噪、重叠和粗层生成都增加费用；论文限制明确指出较监督方法慢，不采「无限尺寸」的外推，也不以定性输出认证任意布局。

### [Teriyaki](https://arxiv.org/abs/2303.00438v1)

cs.AI New #2。v1 §IV 以普通符号任务的形式检查器确认计划是否有效并到达目标；高预测词准确率不足以给可执行计划签字。[Table III](https://arxiv.org/html/2303.00438v1#S4.T3) 对 1,000 个未见题，两个域所列有效率分别为 95.5/94.0%，Probe 均 98.6%；前者是客户端 API 返回耗时、后者为本地求解器报告，不能推同设备时间倍率，失败尝试和训练样本成本也要分开。Ch79 已把候选提议、验证和环境事实提交分权；仅保留普通任务的验证与聚合，不扩展自主执行。

### [Lazy Model-Based Policy Search](https://arxiv.org/abs/2303.00694v1)

v1 §§4–7 用一个优势式目标连接在探索分布上做局部策略改进、以及偏向关键状态的模型拟合，与每轮先拟合后精确求解的路线作对照；加强版的值矩估计在大状态空间并不总能精确求得。普通模拟 [Fig. 3](https://arxiv.org/html/2303.00694v1#S7.F3) 是五种子、同类探索数据入口的比较，MBPO-SysID(2×) 有额外更新和模型交互；不要把这条对照当实测硬件能耗或现实互动效率。探索支持、专家参照及模型误差决定边界，拟合、价值估计和验证还要付费。只保留所测仿真中的算法取舍。

### [StraIT](https://arxiv.org/abs/2303.00750v1)

v1 §§3–4 的 VQGAN2-R 用同一个 8,192 项码本量化粗细特征，但各层有自己的 token 序列和生成 Transformer；粗层向细层提供条件，各层内部可并行，不是所有 token 独立生成。按 [Table 6](https://arxiv.org/html/2303.00750v1#S4.T6)，同为分层两 Transformer 时，VQGAN2-C／VQGAN2-R 的 ImageNet256 FID 为 6.11／3.96，分差不能只归层次解码。按 [Table 7](https://arxiv.org/html/2303.00750v1#S4.T7)，同为 24 步，12+12 到 18+6 的 FID 4.21→3.97，21+3 又略回退；1.5× 是作者生成 50,000 份样本估计的墙钟倍率，不是由 FLOPs 或步数纯推算，附录给出 18+6 的 TPUv3 等实际推理设置。共享码本仍要付两层训练和细层 token 计算；不把这组加速外推任意硬件或上线时延，也不取图片。

### [ChatGPT and Whisper APIs 首发](https://web.archive.org/web/20230301180254id_/https://openai.com/blog/introducing-chatgpt-and-whisper-apis)

同期官方正文与[首帖 UTC 字段](https://community.openai.com/t/80485.json)交叉定北京 03-02。原发布给 `gpt-3.5-turbo` 结构化消息（后端仍渲染为 tokens），稳定别名可更新，另可选择 `gpt-3.5-turbo-0301`；共享默认按请求使用量计价与独享按保留容量时间计价是两份合同，不推硬隔离或可用吞吐。Whisper large-v2 单列为转写／译成英语接口，不把早期模型首发挪来本日。历史 API 政策另明示，未选择加入的 API 数据不用于改进训练，默认保留 30 天并有更严格选项；这不是当前条款、零日志或任何 SLA。只采用已发布的接口和策略边界，不以厂商成本宣传推内部优化或写入长期机制。

### [SpeechPrompt v2](https://arxiv.org/abs/2303.00733v1)

cs.AI Cross #46，标题里的 v2 是方法名，论文是 arXiv v1。[2022 早作](https://arxiv.org/html/2203.16773v1#S3)已经冻结 spoken LM、训练提示并用预定义映射；本窗 v1 §3.2 新增线性可学习分类读口，读取离散单元的整个输出分布。在 [Table 1](https://arxiv.org/html/2303.00733v1#S3.T1) 的 Lithuanian 命令分类，固定随机映射→训练读口时，同 GSLM 为 93.2→95.5%，pGSLM 则 90.9→79.5%，不把括号所列跨 SOTA 差当同列提升。仍需语音基座前向和目标分类标签，不能用少量可训练参数推净部署成本，也不把韵律差异归因于读口。仅报告普通分类，不采用人物身份、声线或原媒体结果。

### [Do Transformers know symbolic rules? v3](https://arxiv.org/html/2203.00162v3)

cs.AI Replace #57。对读 [v1 §§4–5](https://arxiv.org/html/2203.00162v1#S4) 与 [v3 §§4–5/Table 2](https://arxiv.org/html/2203.00162v3#S5.T2)：从 BERT/RoBERTa 的旧词汇对照改为 t5-base，并拆开未见词和训练后类别相关词表翻转。在 0% 混合的翻转设置下，复制/倒序生成分别 0.75、0.72，对应检测两类为 0；新词零样本设置检测可达 1.00、0.88，不能把两者合为一次“词外泛化”。词汇、生成与分类的目标、输出形式和提示共同决定实际实验，不由这张表证实模型内部真的实现抽象规则。v2 标撤回，未采用、不回填。Ch66 现有输出合同和规则可执行性区分已足够承载推理方法；这一明确词表划分的实例仅报告。

### [WSGAN v5](https://arxiv.org/html/2203.12023v5)

cs.AI Replace #58。[v4 App. D.1](https://arxiv.org/html/2203.12023v4#A4.SS1) 已有把弱标签模型产出的软／硬伪标签用于 ACGAN 的数值对照；[v5 App. D.1](https://arxiv.org/html/2203.12023v5#A4.SS1) 新记直接以原始弱监督投票作条件的 ACGAN、投影判别 GAN 未获得合理收敛，原数值对照移表号不是新收益。这个非收敛记录只收窄「未经标签处理也可以直接替换」一项假设，没有配套得分或等资源扩大验证，不得填成效果差多少或说其他 GAN 均不可能；训练失败、伪标签制备和验证仍有成本。只作为作者配置的具名负结果留报告，不将其升为 Books 通用机制。

### [Analog Bits v2](https://arxiv.org/html/2208.04202v2)

cs.AI Replace #66。[v1 App. F](https://arxiv.org/html/2208.04202v1#A6) 已有 EMA、同一步双遍 self-guidance 和它们的对照；[v2 App. G](https://arxiv.org/html/2208.04202v2#A7) 的重排不是新增证据。真正新增的 [App. E/Tables 7–8](https://arxiv.org/html/2208.04202v2#A5) 在 ImageNet-64 比较连续求解器：UINT8、gray、随机 bit 的 100 NFE DDIM FID 为 8.80/11.31/8.76，相应 30 NFE DPM-Solver 为 7.85/9.64/10.39。表示改变时优势可反转；单独的连续 RGB 和 self-conditioning 对照不与这组离散码混报。NFE 不是实机延时或 SLO，运行配置和完整成本未被证实。Ch24 已要求联动重验表示、连续去噪路径和质量／费用，这只是同一决策的有限历史对照。

### [IRIS v2](https://arxiv.org/html/2209.00588v2)

cs.AI Replace #68。[v1 App. E–F](https://arxiv.org/html/2209.00588v1#A5) 已有 16/64 token 的重建示例和主配置资源说明；[v2 App. E–F/Tables 7–8](https://arxiv.org/html/2209.00588v2#A5) 才加三种游戏的控制回报和更长交互下的结果。16→64 token 在作者三种虚拟游戏上回报均有上升，但幅度不同，不能由重建改善推任意任务控制；100k→10M 环境步的重报同时将更新/环境步由 1:1 降至 1:50，不能签同训练预算或唯一归因。资源段移至 App. G，不是新披露，也不完整覆盖这些新配置。Ch25 已要求用独立环境区分局部重建、动作响应和真实闭环回报，在书稿复用此结论而不重写。

### [EnGCN v2 图规模结果纠正](https://arxiv.org/html/2210.07494v2)

cs.AI Replace #75。对读 [v1 Table 4](https://arxiv.org/html/2210.07494v1#S5.T4) 与 [v2 Table 4](https://arxiv.org/html/2210.07494v2#S5.T4)，最大图 ogbn-products 上 EnGCN 87.99±0.04% 改为 75.59±0.04%，并新增同表无 SLE 行 76.35±0.06%；v1 原超越比较组的声称不再采用，旧 SAGN+SLE 比较行也未在 v2 同样保留，不能拼成新版本同协议排名。只采用绝对数纠正和这份版本内反侧，不猜改值原因，不推出 SLE 普遍退化或规模收益；未发现 Books 依赖原行。保留报告事实，不等同论文撤稿，也不重报训练机制。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- arXiv 只恢复本窗 cs.AI 原榜，DataCite 可对具名 v1 交叉定日但不能替代其它分类公告。重开条件是带已核 03-02 公告头的全 CS/指定分类列表、同期官方邮件原件或具名确版及其可核发布日期，按受影响主题定点重开而非重扫。
- Anthropic Research、Google Publications/DeepMind、FAIR、Z.ai、DeepSeek、Seed、ERNIE 和 MiniMax，各缺的内容与实际有界路线见 §2 和当日发现记录。接受带 03-02 窗的同期可读官方目录/分页，或具名材料的第一方正文及原始公布日期；只定点重开有关源或家族。
- Hunyuan 用户已暂停，未获取其同步材料；仅用户解除暂停后重开。

## 6. 复核

复核者：Sartre（非作者）

结论：通过

[日级独立终审](../_sources/daily-20230303/FINAL_INDEPENDENT.md)实核 17 项、具影响与分层排除、五项已有覆盖及机构限制。作者按终审意见修正 StraIT 的共享码本和抽样墙钟估计、Seed 的地区切片与缺档；Sartre 已读回并通过。V3 仅确认结构与可判定一致性。
