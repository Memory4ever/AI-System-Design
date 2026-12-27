# Daily Research — 2023-07-26

**规范：** V3
**窗口：** 2023-07-25 ～ 2023-07-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T13:56:23+08:00

## 1. 结论

本窗验收 21 个家族，含 3 项重要修订和 1 项机构公仓发布。Rail-only 已整合 Ch36 并通过实际写后核验；旧研究目录及 CodeGeeX2 权重日期未由公仓日期代签。低步数生成不能只比较调用次数，语音适配的校准成本也不等在线时钟。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [现行 RSS](https://openai.com/news/rss.xml) 1,487 条逐项转北京时间，本窗 0；[官方发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)另有 07-25 Android 地区上架，非技术机制 | 受阻 | RSS/产品日志已查；缺可切分 07-25 的同期 Research 或具名技术原件。 |
| SRC-ANTHROPIC | [旧 News 和具名原件](../_sources/daily-20230726/DISCOVERY.md#机构已查段)证 07-25 15:00 BJT 的 Frontier model security；属既有防护建议，不是新实现或运行报告 | 受阻 | 当日 News 坐实，旧 Research 精确/相邻窗无可核目录，不混同。 |
| SRC-GOOGLE-AI | [Blog 相邻卡、Google Publications 前后档及 DeepMind 旧 Publications 实读](../_sources/daily-20230726/DISCOVERY.md#机构原件续查) | 受阻 | 所查入口和静态卡不能切出同期研究目录；补具日官方原件才定点重开。 |
| SRC-META-AI | [Newsroom 当窗 JSON](https://about.fb.com/wp-json/wp/v2/posts?after=2023-07-24T16:00:00&before=2023-07-25T15:59:59&per_page=100&_fields=link,date_gmt,title)为空；FAIR 原/新两域当窗和相邻精确地址无档，Llama 2 官方发布为 07-18 | 受阻 | Newsroom 与旧公告不能代 07-25 的 FAIR 研究目录；需同期技术材料。 |
| SRC-QWEN | [精确 CDX 和默认分支切片](../_sources/daily-20230726/DISCOVERY.md#机构已查段)空；[作者模型日期表](https://qwenlm.github.io/blog/qwen/)把该 7B 开放放到 08-03 | 受阻 | 只界定该 7B 家族，不否定此前通义公告；缺具日原件。 |
| SRC-DEEPSEEK | 官方站精确 CDX 与 Coder 主分支当窗切片均空 | 受阻 | 缺同期具日技术原件，后来的 Coder 仓不能代原站。 |
| SRC-MOONSHOT | Kimi Platform Blog 精确 CDX 与官网仓当窗切片均空 | 受阻 | 缺具日作者发布或可分日旧站材料，不能倒填当窗技术事件。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，未访问 | 受阻 | 仅用户解除暂停后重开，不作覆盖或候选判断。 |
| SRC-ZAI | [CodeGeeX2 公仓事件和同窗确版 README](../_sources/daily-20230726/DISCOVERY.md#机构原件续查)，按单一家族计；官方 Research 精确 CDX 空 | 受阻 | 公仓发布已核，权重首公开/实现不代签；同期 Research 目录仍缺。 |
| SRC-BYTEDANCE-SEED | [US/en-US 现存 2023 年筛](../_sources/daily-20230726/DISCOVERY.md#机构已查段)论文 11 至末页、英语 Blog `article_type=2` 零条；官网和确切旧接口无当窗回放 | 受阻 | 年筛不代本站历史，也不代其它日；只等具日英语原件或旧目录。 |
| SRC-BAIDU-ERNIE | 中文技术 Blog 精确 CDX、旧研究 Blog 相邻档与 ERNIE 主分支当窗切片无记录；未找到能对应 07-25 的具名技术原稿 | 受阻 | 缺本窗可定日原件，不将先前版本公告、媒体转载移作新发布。 |
| SRC-XIAOMI-MIMO | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将初代开放 MiMo 记在 2025 年 4 月 | 不适用 | 只限 MiMo 模型线。 |
| SRC-MINIMAX | 中英文 Blog 的精确/相邻旧地址未返回本窗原件，MiniMax-01 主分支切片无组；公司披露仅给期前月级产品线索 | 受阻 | 缺按日技术原件，月份和现代仓不能当同期覆盖。 |
| SRC-ARXIV | [07-25 官方原榜与日期夹界](../_sources/daily-20230726/DISCOVERY.md#arxiv-原榜与日期夹界) 509 New/67 Cross/337 Replace；[主题与具名确版停止点](../_sources/daily-20230726/DISCOVERY.md#后批确版与停止边界)；登记切片 409 个中唯一榜外超范围 | 已检查 | 仅限注册主题投影、具名确版和辅助登记；不向全学科扩大或声明没有漏项。 |

## 3. 候选与判断

首批为 07-25 的 arXiv New，已按[非作者校准](../_sources/daily-20230726/FIRST_BATCH_INDEPENDENT.md)收窄；后批的采用命题和反侧见[独立证据回执](../_sources/daily-20230726/FOLLOW_ON_INDEPENDENT.md)。这些回执不替代整日验收。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Selective Perception (BLINDER)](https://arxiv.org/pdf/2307.11922v1) | 2023-07-25 | 以任务条件下状态描述的动作价值选给模型看的环境字段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定任务和已有结构化观测下的字段选择，不改变 Ch75 的可信状态与压缩合同。 |
| [Optimized Network Architectures for Large Language Model Training](https://arxiv.org/pdf/2307.12169v1) | 2023-07-25 | 依据稳定并行流量矩阵裁减跨域物理直达边，而不只是映射既有链路；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 拓扑映射](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理)的同 rail 物理裁剪与转发/回退边界，[实际 POST 通过](../_sources/daily-20230726/RAIL_ONLY_POST_INDEPENDENT.md)。 |
| [ResShift](https://arxiv.org/pdf/2307.12348v1) | 2023-07-25 | 高低分辨率间残差迁移作为扩散路径，替代只在旧训练轨迹上压步数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已区分条件改变源路径与后验求解；新增是特定超分工作点的时间与指标反侧。 |
| [In-Context Learning Learns Label Relationships](https://arxiv.org/pdf/2307.12375v1) | 2023-07-25 | 用随机/翻转标签及上下文中途翻转区分示例映射与预训练先验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 标签映射的上下文接口](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#in-context-learning-改变了任务接口)。 |
| [RLCD](https://arxiv.org/pdf/2307.12950v1) | 2023-07-25 | 用同输入、不同条件生成的成对响应构造偏好对，和生成后再判分分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成条件自赋标签的受限代理，不升级为人类偏好或通用评估结论。 |
| [RippleEdits](https://arxiv.org/pdf/2307.12976v1) | 2023-07-25 | 把应随编辑变化的有关事实和应保留的旁侧事实拆开评估；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 动态知识的关系型回归](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#动态知识系统需要关系型回归而不只是静态答案分数)；报告保留参数编辑的分母限制。 |
| [3D-LLM](https://arxiv.org/pdf/2307.12981v1) | 2023-07-25 | 从多视图融合获得 3D 表示，配合空间位置与语言配对，让 2D VLM 骨干消费三维输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三维特征及定位词是接口实例；ScanQA 的文本指标反侧不足以授权坐标正确或闭环动作。 |
| [Why Is Prompt Tuning for Vision-Language Models Robust to Noisy Labels?](https://arxiv.org/pdf/2307.11978v1) | 2023-07-25 | 在共享提示与类别锚的参数化间比较人为标签噪声的鲁棒性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定类别 tokens 对当前 CLIP 的作用不证明对任意噪声或人群稳健。 |
| [myQASR](https://arxiv.org/pdf/2307.12659v1) | 2023-07-25 | 用目标无标签音频的全精度激活给层排序，再按存储预算分配混合位宽；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 ASR 校准群体的 WER 对照，不当公允性、隐私或移动端速度保证。 |
| [CLIP-KD](https://arxiv.org/pdf/2307.12732v1) | 2023-07-25 | 同一教师学生和数据下对照直接特征、双向检索与组合损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：直接特征是有竞争力的基线，测试不识别唯一机制或通用配方。 |
| [Rating vs. Preference in Contextual Bandits](https://arxiv.org/pdf/2307.12975v1) | 2023-07-25 | 区分绝对评分的期望偏置及同状态成对比较的识别/覆盖条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件化理论反例，不推出所有注释员和 RLHF 的通用优先级。 |
| [Prompting LLMs with Speech Recognition Abilities](https://arxiv.org/pdf/2307.11795v1) | 2023-07-25 | 将有监督音频编码器作为 decoder 的软序列前缀，独立对照步长和冻结；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限语音段的序列长度与 WER 取舍，不认证实时性、长音频或原语言能力。 |
| [LMEye v4](https://arxiv.org/pdf/2305.03701v4) | 2023-07-25 | 重要修订：扩展指令训练并新增 MMBench 的分项正反侧；不重复评分 | 深入完成 | 仅报告：版本级数据/评估证据，不由训练更广和横向分数识别交互模块单因果。 |
| [WebAgent](https://arxiv.org/pdf/2307.12856v1) | 2023-07-25 | 对长页面先按子任务提取可见工作集，再分别验规划和动作来源；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测网页任务和分模块反侧，不等开放网页权限或可靠自主执行。 |
| [SPSA](https://arxiv.org/pdf/2307.12018v1) | 2023-07-25 | 将全局空间统计作为各位置的门控参照，而不显式建立位置对矩阵；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作为空间门控与两两路由不同的反例，不改 LLM Attention 或运行时结论。 |
| [DFA3D](https://arxiv.org/pdf/2307.12972v1) | 2023-07-25 | 分离表示空间中的深度加权与是否物化整份三维数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测升维算子、深度误差和局部内存取舍，不是整车或安全保证。 |
| [TF-ICON](https://arxiv.org/pdf/2307.12493v1) | 2023-07-25 | 反演阶段的空信息表示与合成阶段的文本条件可分开控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测扩散逆解与合成中间态反例，不等训练/推理零成本或通用重建。 |
| [CodeGeeX2：当窗公仓制品](https://github.com/zai-org/CodeGeeX2/blob/956a7c3c5f5433f7ca835b8eaa7d3c6e7d25788a/README_EN.md) | 2023-07-25 | 基座再做代码预训练并同时换部署路径，确版给跨语言、速度和显存不同分母；2 + 2 + 2 = 6 | 标准完成 | 仅报告：确版发布与受限指标，机制、参数量、训练数据和实现不能单因素归因。 |
| [Leveraging Label Variation](https://arxiv.org/pdf/2307.12973v1) | 2023-07-25 | 将不同模型的同题意见做标注者式聚合，并与最佳单模型和监督基线分验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型错误重叠和语言切片决定能否聚合，不能以共识替代独立 gold。 |
| [DSNO v3](https://arxiv.org/pdf/2211.13449v3) | 2023-07-25 | 重要修订：同一模型求值次数下补轨迹训练目标的 LPIPS 对照和新的质量工作点；不重复评分 | 深入完成 | 仅报告：更新的是质量证据，不把单次求值与同算力、同内存或线上时钟等同。 |
| [BoxDiff v2](https://arxiv.org/pdf/2307.10816v2) | 2023-07-25 | 重要修订：在已有布局监督的 GLIGEN 上验证推理时空间引导的增量；不重复评分 | 深入完成 | 仅报告：受限布局指标的互补性非所有生成模型的通用收益。 |

## 4. 证据与知识整合

### [Selective Perception (BLINDER)](https://arxiv.org/pdf/2307.11922v1)

New #76。§§4–6 从已有、可枚举的结构化状态字段构造短描述，用已知任务下描述对 actor 决策的估计价值选择字段，不让文本自行发现真实观测。Figs. 2–4 分别与完整状态、模型自行摘要、已有手工选择对比；NetHack 的 Fig.3b 在其工作点将上下文缩至约六分之一，可将额度留给例子。少 token 不代表总计算同幅下降：选择器训练、状态提取、actor 交互和每步动作有实际成本；机器人排列的输入本身取自检测结果，不是状态真值验证。Ch75 已强调任务条件与保留可回读观测，受限选择结果仅报告。

### [Optimized Network Architectures for Large Language Model Training](https://arxiv.org/pdf/2307.12169v1)

New #180。§§2.2/3.1、Fig.6 在高带宽域内保留任意互连，跨域只为同 rail 保留直接网络；异 rail 并非绝对不可达，可经域内节点转发，但不把额外跳数当免费。流量矩阵来自指定模型、并行分组、rank 放置与批次；跨域通信一旦变密，结论不继承。Figs.7–8 是取 GH200 参数、16K/32K/64K 等配置的迭代时间模型，不是生产集群测试；Table 2 的 37–75% 只估指定端口数的交换机/收发器网络成本，不能乘到整集群。未实测混合业务、checkpoint 或拓扑故障恢复。[Ch36 拓扑映射](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理)已整合一段（rank grid 段后、Store 汇合段前，标记 `SF-2023-ARXIV-2307-12169`），只补物理直连裁剪、域内转发与必要时保留 Clos 的边界；[PRE](../_sources/daily-20230726/RAIL_ONLY_PRE_INDEPENDENT.md)及[实际 POST](../_sources/daily-20230726/RAIL_ONLY_POST_INDEPENDENT.md)均由非作者通过。

### [ResShift](https://arxiv.org/pdf/2307.12348v1)

New #263。§§2.1–2.2 在成对高低分辨率样本间用 residual shift 构造前向状态，使低分辨率观测成为近终端的锚，并训练相应逆链；不是给旧 LDM 删步。Table 2 的 V100、4×（64→256）本地任务中，ResShift-15 为 0.105 s / LPIPS 0.231 / CLIPIQA 0.592；LDM-20 为 0.102 / 0.269 / 0.512，LDM-1000 为 4.171 / 0.248 / 0.636。ResShift 的 CLIPIQA 明确低于 LDM-1000，时钟也略慢于 LDM-20；正文泛称全优不采。batch、精度、服务 P99 不从表补造。成对数据、退化分布、重训、编码/解码和保真回归另计。不把低感知距离当真实细节恢复；v2 提交不自动变成当窗修订。

### [In-Context Learning Learns Label Relationships](https://arxiv.org/pdf/2307.12375v1)

New #269。§§4–7/Figs.3–8 以随机、替换、翻转及前后半段映射不同的示例，分别看模型对任务、标签名字和证据顺序的反应。似然、准确率与输出熵不保证同向；预测更集中不等于遵守上下文映射。受测前缀和模型的行为支持“当前映射与已学先验可能竞争”，不能识别唯一内部算法或证明固定权重下没有学习。测试应保存示例/查询关系、示例顺序、模板和合法标签集合；构造多套互换标签并重复前缀也计费。Ch8 已用翻转标签拆解同一接口，不新增。

### [RLCD](https://arxiv.org/pdf/2307.12950v1)

New #495。§§3–5 同一个输入分别带正/负生成条件取响应，由生成条件给出有向偏好对，再训练偏好模型和 RL 学生；与先取样后由评价器判优、或只蒸馏正侧不同。7B/30B 是造数据模型，所对齐的学生均为 LLaMA-7B。Table 2 的人工分数归一自偏好强度，并非成功率；在独立帮助性和故事大纲两列，RLCD7B 对 RLAIF7B 为 5.88/3.12 和 5.97/3.03，30B 生成时则变成 4.51/4.49 和 4.76/4.24；Table 3 的模型裁判是另一评价，其 30B 故事大纲反向。不把条件标签当已核偏好，造对、偏好学习、RL、人工抽核和裁判成本均付费。不采用其它安全任务的机制或结果。

### [RippleEdits](https://arxiv.org/pdf/2307.12976v1)

New #505。§§3.1、4、5.1–5.2 建立应更新的后效与不应改变的邻接事实，Table 2 的后效分母限编辑实际触发的案例，并再过滤此前能答的查询；不当整批成功率。Table 3 的 RECENT 中 GPT-Neo 上的上下文编辑 ICE 对 ROME 在逻辑推广是 48.3 对 27.2，却在 CI 为 29.0 对 54.3；均值也不是 ICE 全优。把新事实留在输入与修改参数是不同执行接口，不能据此认定模型内部有或没有关系图。要另计编辑、依赖样本、旧知识保留和问答实测；Ch66 的受控变化、关系型回归已有覆盖。

### [3D-LLM](https://arxiv.org/pdf/2307.12981v1)

New #508。§4 将多视图特征聚到三维输入位置，再由 2D VLM 骨干消费三维特征、位置词与语言目标；三维采集、重建、特征提取和教师生成配对不能当免费。§5.1/Table 1 ScanQA validation，3D-LLM (BLIP2-flant5) 对 ScanQA 的 BLEU-1 为 39.3/30.2，EM 20.5/21.0；Table 2 同一 test 比较为 38.3/31.6、EM 19.1/23.5。不能把不同分割拼成统一百分比；Table 3 的持内任务不是独立迁移，文字匹配也不是位置误差或动态环境动作成功。Ch23 由坐标、观测和实际消费方分验，本结果仅作实例。

### [Why Is Prompt Tuning for Vision-Language Models Robust to Noisy Labels?](https://arxiv.org/pdf/2307.11978v1)

New #95。§3/§4 用 CLIP 的类名语义作固定锚而只训练共享提示，与类名可训练及线性探针区分。Table 2 在 UCF101 的 50% 合成标签翻转，固定类名提示 60.93、全提示训练 40.42；干净条件是 73.12 对 73.02。Table 1 的可训练文本编码器另变参数化，预训练先验也未与全部因素正交消除。噪声注入、伪标签生成及 prompt 训练有成本；能抵抗这个受控噪声不意味着任何标签系统、偏置人群或真实误标均可恢复。

### [myQASR](https://arxiv.org/pdf/2307.12659v1)

New #389。§§2–3/Alg.1 先在小批无标签目标音频上统计原精度激活（如中位数），以其作为敏感度代理，再在给定权重存储预算分配位宽；不是对每层反复量化求 loss。Table 2 给所测 W2V2 工作点：中位数的两组 WER 6.6/7.1，对 L1 距离 7.3/7.2；分组 WER、CER 与模型/存储大小不互代。Table 4 五种子实测 4、8、16、32、64、128 句：32 句是作者因该档波动较小而选用的工作点，不是上限；32 到 128 句，两组 WER 分别从 6.6 到 8.5、从 7.1 到 6.8，不支持随样本数单调改善。Table 3 的秒数只计校准，不是端上加载或解码。仍须保留分组校准、原模型前向和实际部署内核对照；少量无标签数据不是隐私保证。

### [CLIP-KD](https://arxiv.org/pdf/2307.12732v1)

New #418。§3 的直接 MSE feature mimicry 不同于教师-学生对比项、关系蒸馏或梯度对齐。§4/Table 1 在 ViT-B/16 教师与 ViT-T/16 学生的任务中，ImageNet Top-1 从无 KD 的 30.55 到直接 FD 的 34.23、只用交互对比的 33.11，FD+ICL+CRD 为 34.90；CC3M image→text 的 FD 37.13、masked FD 37.37，不能写所有分项由直接 MSE 统治。教师特征、学生投影、损失权重搜索与额外训练都计费；不同教师规模或数据表不作为同预算因果，不由平均相似推出三维定位或其它推理行为。

### [Rating vs. Preference in Contextual Bandits](https://arxiv.org/pdf/2307.12975v1)

New #504。§§3–5/Theorems 1–2、4 以同一状态的动作排序拆绝对评分中的非线性期望偏置和成对比较的可识别性。所构造的评分实例，即使有均匀覆盖，也让直接用评分的 LCB 界受期望偏置影响；成对端则以独立的 BTL 标签、有限动作与对比覆盖条件得到悲观 MLE 界。不是同一人审噪声下做随机实证对照：换了反馈模型、覆盖要求和算法，结论不授对非传递偏好、多步轨迹、任意评审或标注总成本的全序。保留为受限判断边界，不改 Ch31 的真实反馈接口。

### [Prompting LLMs with Speech Recognition Abilities](https://arxiv.org/pdf/2307.11795v1)

CS Cross #514；同窗 [eess 主榜 New #2](https://web.archive.org/web/20230725012025id_/https://arxiv.org/list/eess/new)与登记只计一次。§§2–3 用 Conformer 生成音频 soft prefix，同一个因果 decoder 生成转写。Table 1 的 MLS 多语 LLaMA-7B 在 80/480/960 ms 音频向量间隔下平均 WER 为 9.7/10.8/11.1，编码器参数随配置变。冻结实验与整套适配是不同消融，不能从冻结权重推出原文本能力保持；转写以不加外部 LM 的 greedy 解码计，原话语至约 20 秒，不能当长音频、流式延迟或配音对话。音频编码器训练、任务数据、投影与 prefill 分开计费。

### [LMEye v4](https://arxiv.org/pdf/2305.03701v4)

Replace #790。[v3](https://arxiv.org/pdf/2305.03701v3)已有按文本请求获得动态视觉特征及同旧任务对照；v4 §§4.1–4.2/Table 1 新增约 20 项多模态任务训练集合和 MMBench 分项。LMEye 4.4B 对 Shikra 7.2B 的总体分 61.3/60.2，但细粒度跨实例 60.0/61.8、粗粒度 68.9/71.7。没有同训练集合、模型规模和预算仅替换交互模块的该表对照。数据制备、额外监督和真实工作集/响应时钟需单列；只收本版评价与反侧，不从较高综合分推出开放环境感知正确性。

### [WebAgent](https://arxiv.org/pdf/2307.12856v1)

New #465。§§3–4 让 HTML-T5 根据可见页面和目标给当前子任务及相关 HTML 片段，另一个模型只消费这份窗口来提出页面动作。要区分子任务正确、片段包含所需控件、以及实际任务结果。Table 2 的受测地产/社交网站中，两组件都有时成功率为 65%/70%，两者均不使用的对照为 10%/20%；仅用摘要的地产行是 0%，并不是任一组件独立都有效。训练 HTML 模型、页面回读、程序求值及动作验收均付费，不能从固定任务与页面脚本给一般权限、外部完成真实性或开放网站保证；正文不采用任何可执行自动化配方。

### [SPSA](https://arxiv.org/pdf/2307.12018v1)

New #111。§2 用全局空间平均作单份参照，对各位置独立做相似度门控，而不是构造任意位置对的关系再聚合 value；对图像像素数线性的局部计算不等能表达一般 Attention。Table 1 的 ResNet-50，报告同为 4.11G FLOPs、Top-1 77.28→78.08，但原表 Inference 一列为 1,879→1,644（未给可复核的完整运行口径），不是免费算子。图像训练、池化、控制全局参照的数值退化和真实运行成本另计，不外推序列路由、训练免调或通用吞吐。

### [DFA3D](https://arxiv.org/pdf/2307.12972v1)

New #502。§3.2–3.4 用二维特征与估计深度分布的可分结构，让 3D query 在深度条件下取多视角特征，并改写采样以避免物化外积的整块 3D 体。不能仅凭同位置像素把沿同条视线的物体视为同一点。Table 2 只比较特定算子的两种实现：Full 报 161.9 ms/3,204 MB 对 5.2 ms/29 MB，逐阶段内存数字不宜相加，也不代表整模型峰值，勿外推完整检测链；待保持相同 depth/grid/interpolation 支持才有等价性。估计深度不是观测真值，真实相机、深度估计与前后处理另计，不据局部检测收益认证几何或动作可靠性。

### [TF-ICON](https://arxiv.org/pdf/2307.12493v1)

New #316。§4.1 把图像反演的条件表达与随后的文本合成拆开；默认空字符串仍带特殊标记，反演侧另选不携同种信息的表示。§5/Table 2 在相同二阶采样器的 COCO 重建对照，用其反演条件的 LPIPS 0.073，对常规无条件 0.363、VQAE 上界参考 0.069；不能把重建分数当合成区与保留区的实际质量。还要支付两幅图反演、掩码与合成求解，多步采样并非“无训练所以免费”。不从个别构型证明精确可逆或所有条件下更好；后续版提交时间不用来标公开日。

### [CodeGeeX2：当窗公仓制品](https://github.com/zai-org/CodeGeeX2/blob/956a7c3c5f5433f7ca835b8eaa7d3c6e7d25788a/README_EN.md)

不借旧 CodeGeeX 论文日期重收。GH Archive 的 [07-25 01Z](https://data.gharchive.org/2023-07-25-1.json.gz) 记录公仓切换、[09Z](https://data.gharchive.org/2023-07-25-9.json.gz) 记录本 README 的公开推送，均在窗；权重何时首公开另无边界。当窗确版披露在 ChatGLM2-6B 上继续 600B code tokens，HumanEval-X 的 Overall 28.1 对旧 CodeGeeX-13B 16.0、较大 StarCoder 27.9，但 Java/JS 分项不都领先；不能把此表和 HumanEval 或当前主支被更新的表混用。该确版声明单 RTX 3090、batch 1、max_length 2048 的模型/栈联合差异，不由 32/94 token/s 单归 MQA、低比特或同质量，也不授服务成本。仅用作基座变更、预训练和部署评估必须绑定制品版本的报告实例。

### [Leveraging Label Variation](https://arxiv.org/pdf/2307.12973v1)

New #503。§§3.3/4.3–4.4 对五个模型的固定任务标签比较简单投票和按估计标注者能力加权，与随机、最佳单体及另表的监督比较分开。Table 4 的英语主题宏 F1，MACE 0.596、最佳单体 0.588；英语情感则 MACE 0.495、最佳单体 0.553，法语主题也未胜最佳单体。讨论中监督模型总体仍有优势，不由平均鲁棒批准替换人工标注或 gold。多次推理、失败响应、语言/标签口径和人类抽验另计；在此只采用普通主题与情感任务，不迁移至推断个人属性。

### [DSNO v3](https://arxiv.org/pdf/2211.13449v3)

Replace #678。[v2](https://arxiv.org/pdf/2211.13449v2)已有时间轴 Fourier 层、并行预测求解轨迹和一次模型求值，均不重收。v3 §§4.1–4.3 与损失消融表给 CIFAR-10 的 L1/LPIPS FID 4.12/3.78；ImageNet-64 报 FID 从 v2 的 8.35 到 v3 的 7.83（仍为一次模型求值），不是把 CIFAR-10 的 LPIPS 消融因果迁给 ImageNet。Table 3 在 V100 比原 ImageNet 骨干一次 0.066s、DSNO 0.080s，且模型参数增多；单次携带多个时刻的计算不等原网络一次成本。教师轨迹生成、存储、训练和求值量均计费，未证明任意引导方式或长分辨率下免费。仅采用新增目标对照与质量更新。

### [BoxDiff v2](https://arxiv.org/pdf/2307.10816v2)

Replace #904。[v1](https://arxiv.org/pdf/2307.10816v1)已有基于框的推理时约束、Stable Diffusion 的位置/文本取舍。v2 §5.4/Table 3 新增同一有布局训练的 GLIGEN 开关 BoxDiff 对照，FP16 口径下 YOLO AP 29.7→40.2，文本相似度 0.3489→0.3511。这里只支持一个已有布局监督底座可叠加推理约束，不能把 GLIGEN 训练开销算零或把检测体分数当布局和外观已同时满足。在线约束、额外求值、定位器/文本指标偏差及完整生成时钟都需另验；不重新采用旧机制。

## 5. 缺口与下一步

- **本窗终态保留项：** [历史目录与权重事件](../_sources/daily-20230726/DISCOVERY.md#机构原件续查)仅在取得可定日的 07-25 官方/作者技术原件、可实际切分的目录或具日期权重发布时重开对应项；不用于正面证据、Books、无遗漏或安全保证。暂停源只等用户解除。

## 6. 复核

复核者：主协调者（非日报作者）。
结论：通过

[首批 7 项](../_sources/daily-20230726/FIRST_BATCH_INDEPENDENT.md)和[后批 14 项](../_sources/daily-20230726/FOLLOW_ON_INDEPENDENT.md)复核全部候选；[Ch36 实际写后](../_sources/daily-20230726/RAIL_ONLY_POST_INDEPENDENT.md)通过。核 433 槽前界、两份 913 槽同期和末位、eess #2 与 CS #514 去重、DataCite 两页原件和分组限制；OpenAI RSS 实数 1,487、Meta Newsroom 空数组、Seed 两路 11/0 分别只证各自切片。实际从原 GH Archive 取出 CodeGeeX2 同仓两个事件与确版正文，未借来证明权重日。分层核 #6/#18/#23/#100/#211 与 #263 的题摘或证据，重要版差/反例核 #678/#790/#813/#893/#900/#904/#908，只对受影响项判，未检查各大榜其余全部条目。保留项不能代覆盖。结构一致性检查通过。
