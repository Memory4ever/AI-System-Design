# Daily Research — 2023-06-24

**规范：** V3
**窗口：** 2023-06-23 ～ 2023-06-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T11:36:09+08:00

## 1. 结论

本窗审阅 30 个候选家族：27 个首公开事件和 3 个重要修订。日期与安全评估保留项不计入此数，见 §5。值得联读的是三种不等价的改变：CMAB 固定一组发起汇聚的 query，才能保持有界增量状态；Quantizable Transformers 让 attention 更容易做无更新，从训练端改变低精度的数值条件；MultiTASC 则不改层计算，而是按共享服务器压力重定向后续请求。都不能用局部指标替代真实部署收益。

Books 只整合 CMAB 的固定 query 增量状态；其余已有论点及限定实验在 §4 对照。arXiv 有可复核的公告与登记交叉证据；机构历史覆盖的缺项和暂停源保持隔离，不报全站零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | RSS 查 06-13/28 夹界；实读[本窗 Research index](https://web.archive.org/web/20230623040543id_/https://openai.com/research)，未识别当窗新研究。 | 已检查 | 限 RSS 与确版首屏，非整个旧站。 |
| SRC-ANTHROPIC | `/research`、`/news` 精确 CDX 空；当代 News 可辨早期 06-13 政策一项。 | 受阻 | 缺同期研究目录；不作零命中。 |
| SRC-GOOGLE-AI | [六月博客](https://research.google/blog/2023/06/)12+4 到末页，06-23 的 HALP 是先前论文解读；DeepMind 新闻定点补检，AudioPaLM 回到作者 arXiv v1。 | 受阻 | Publications 精确键空，缺同期可裁日书目。 |
| SRC-META-AI | 首页同窗 CDX 5 个；实读四份含同序六卡的首页及[当天 Publications 首屏](https://web.archive.org/web/20230623035757id_/https://research.facebook.com/publications/)，首屏显示日期 06-22 与 06-27 夹界。 | 受阻 | 不把捕获日或策展日期视为论文公开日；无独立完整日书目。 |
| SRC-QWEN | 官网历史精确键空，Qwen、Qwen-VL 默认分支同窗过滤空。 | 受阻 | 缺具日作者原件或可裁日目录。 |
| SRC-DEEPSEEK | 官网精确键空；DeepSeek-Coder 默认分支同窗过滤空。 | 受阻 | 缺同期研究目录，仓库不代全源。 |
| SRC-MOONSHOT | Kimi Blog 历史精确键空；两官网相关仓默认分支同窗过滤空。 | 受阻 | 缺同期技术记录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 仅经授权重开。 |
| SRC-ZAI | Research 精确键空；两 ChatGLM 仓分支同窗过滤空，06-25 首发不移入本窗。 | 受阻 | 缺整日官方书目。 |
| SRC-BYTEDANCE-SEED | 英文论文两页 10+1、06-13/08-28 夹界，博客年筛空，旧档精确键空；旧回放声明 12，实列同 11。 | 受阻 | 缺第 12 项身份、日期及同期独立目录。 |
| SRC-BAIDU-ERNIE | 中文技术博客历史精确键空、ERNIE 仓默认分支同窗过滤空。 | 受阻 | 缺同期可裁日研究原件。 |
| SRC-XIAOMI-MIMO | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开放 MiMo 推理模型 2025-04。 | 不适用 | 限本具名模型线。 |
| SRC-MINIMAX | 中文技术博客历史精确键空、MiniMax-01 仓默认分支同窗过滤空。 | 受阻 | 缺同期技术记录。 |
| SRC-ARXIV | 两份带 06-23 榜面原件一致（New/Cross/Replace 230/57/152），登记查询 668 条至末页；按主题浏览/复核原件，首次与修订分离。见[查询、时区与停点](../_sources/daily-20230624/DISCOVERY.md#arxiv-日期和范围)。 | 已检查 | 同窗精确 CDX 空，原榜靠窗后回放与同窗登记互证；只签可见公告和登记范围。 |
| SRC-USENIX | 按需核 [HALP NSDI 2023](https://www.usenix.org/conference/nsdi23/presentation/song-zhenyu)与当日博文的核心和生产评价，确认为旧家族解读。 | 已检查 | 仅该具名原件，不扫会议全表。 |
| SRC-OPENREVIEW | 按需核 [FFCV 较早公开正文](https://openreview.net/pdf?id=Ew9gIwAQ7wr)；forum 验证页不作日期依据。 | 已检查 | 只核同核心早稿，不把 OpenReview 界面时间当公开日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Deep Language Networks](https://arxiv.org/abs/2306.12509v1) | 2023-06-23 | 不再独立调每个提示，将中间文本视为隐变量来联合优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：基于闭源调用的两层实验。 |
| [Semi-Implicit Denoising Diffusion Models](https://arxiv.org/abs/2306.12511v1) | 2023-06-23 | 大步反推用隐式边缘和已知前向条件约束，而不是单独提高逆网络容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限早期少步支路。 |
| [SituatedGen](https://arxiv.org/abs/2306.12552v1) | 2023-06-23 | 对比句使同一词面任务必须消费地理/时间条件；1 + 2 + 2 = 5 | 标准完成 | 仅报告：构造式评价证据。 |
| [Improving Long-Horizon Imitation Through Instruction Prediction](https://arxiv.org/abs/2306.12554v1) | 2023-06-23 | 从只克隆动作转向联合预测指令，检验稀示范下长期语义表征；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定仿真表征对照。 |
| [NeuBAROCO](https://arxiv.org/abs/2306.12567v1) | 2023-06-23 | 分开形式有效性与内容置信，人类偏差条件构成模型的困难切片；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。 |
| [NoRefER](https://arxiv.org/abs/2306.12577v1) | 2023-06-23 | 用同样本的相对退化训练无参考打分，并分验组内排序和跨样本校准；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未替代有真值的 ASR 评价。 |
| [ARIES](https://arxiv.org/abs/2306.12587v1) | 2023-06-23 | 分离评论到编辑的对齐、文本表面合规和需要新证据的实际修改；1 + 2 + 2 = 5 | 标准完成 | 仅报告：编辑系统诊断，不作通用 Agent 结论。 |
| [Constant Memory Attention Block](https://arxiv.org/abs/2306.12599v1) | 2023-06-23 | 固定 bottleneck queries 使流式 softmax 的累积状态可跨追加复用，不再为任意后来的 query 保原历史；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14 的 Latent Routing](../../../../books/part-02-model/14-self-attention.md#latent-routing-是-attention-的替代分支不是免费等价)。 |
| [Resources and Evaluations for Multi-Distribution Dense Information Retrieval](https://arxiv.org/abs/2306.12601v1) | 2023-06-23 | 相同总 k 下，近分布语料会挤掉未见分布，任务固定配额是与全库排序对照的替代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定配额经受测两库验证；没有可部署逐题优化证据，也不把此差额冒认 Ch76 原有。 |
| [Class-Incremental Learning based on Label Generation](https://arxiv.org/abs/2306.12619v1) | 2023-06-23 | 不再为每个阶段单独扩分类头，以标签序列训练，并在损失而非推理中设标签词竞争范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：封闭分类/关系抽取增量学习的证据。 |
| [TaCA](https://arxiv.org/abs/2306.12642v1) | 2023-06-23 | 升级生产者时同时向旧图像特征和旧文本语义坐标对齐，维持旧消费者；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；具体双目标实例留报告。 |
| [From Word Models to World Models](https://arxiv.org/abs/2306.12672v1) | 2023-06-23 | 语言模型只负责上下文相关程序翻译，显式概率程序保留可执行推断语义；2 + 2 + 2 = 6 | 标准完成 | 仅报告：研究原型非通用世界模拟。 |
| [Identifying and Disentangling Spurious Features](https://arxiv.org/abs/2306.12673v1) | 2023-06-23 | 冻结 backbone 不会自动抹除伪相关；在已知伪因子的头部干预暴露纠缠；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部表征干预。 |
| [SoftGPT](https://arxiv.org/abs/2306.12677v1) | 2023-06-23 | 仿真预训练图动力学为后续策略提供可计费的 imagined rollout，而非直接动作；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)。 |
| [Generative Multimodal Entity Linking](https://arxiv.org/abs/2306.12725v1) | 2023-06-23 | 冻结图文主干，只训线性连接器并检验示例选择如何影响实体生成；1 + 2 + 2 = 5 | 标准完成 | 仅报告：任务受限的接口/检索消融。 |
| [On the Robustness of Generative Retrieval Models](https://arxiv.org/abs/2306.12756v1) | 2023-06-23 | 区分 ID 生成检索的查询改写、未见查询类型、未见任务三种迁移失效；1 + 2 + 2 = 5 | 标准完成 | 仅报告：限定索引与测试人口的反证。 |
| [Mapping and Cleaning Open Commonsense Knowledge Bases with Generative Translation](https://arxiv.org/abs/2306.12766v1) | 2023-06-23 | 给结构化语料的清洗保留源 tuple 作约束，不把无输入支持的常识生成当标准化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限常识 schema 的转换与核对。 |
| [Learning Unseen Modality Interaction](https://arxiv.org/abs/2306.12795v1) | 2023-06-23 | 不假设训练见齐组合；共享空间可加表征与可靠性监督处理未见模态集合；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。 |
| [XAI-TRIS](https://arxiv.org/abs/2306.12816v1) | 2023-06-23 | 用可知 ground truth 的非线性特征合成数据校验归因方法，给出不能稳定胜过简单基线的反证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控归因诊断，不取自然图像泛化。 |
| [MultiTASC](https://arxiv.org/abs/2306.12830v1) | 2023-06-23 | 共享重模型容量受压时调各设备转发门槛，而不只在拥塞后排队；2 + 2 + 2 = 6 | 标准完成 | 仅报告：消费者端视觉双阶段分流佐证。 |
| [Learning from Visual Observation via STG Transformer](https://arxiv.org/abs/2306.12860v1) | 2023-06-23 | 无动作视频先学潜在转移，在线 RL 主方案使用鉴别式内在奖励，区别状态先验与动作监督；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从图像与视频制备动作监督)。 |
| [Data-Free Backbone Fine-Tuning](https://arxiv.org/abs/2306.12881v1) | 2023-06-23 | 剪枝后无原数据时，用合成输入匹配旧 backbone 输出而保留原任务头；2 + 1 + 2 = 5 | 标准完成 | 仅报告：卷积剪枝的恢复支路。 |
| [xSIM++](https://arxiv.org/abs/2306.12907v1) | 2023-06-23 | 让双语挖掘代理区别近义难负样本，以真实下游训练选择校验代理排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语料选择验证，不替实际训练。 |
| [AudioPaLM](https://arxiv.org/abs/2306.12925v1) | 2023-06-23 | 给已有文本模型扩语音词表并作同构初始化比较，检验语言预训练可否被新输入继承；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；早期实证留报告。 |
| [Quantizable Transformers](https://arxiv.org/abs/2306.12929v1) | 2023-06-23 | 在训练结构内显式允许少/不更新 residual，改变低位宽面对的激活分布；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#归一化决定质量去向也限制-no-op)。 |
| [Can LLMs Express Their Uncertainty?](https://arxiv.org/abs/2306.13063v1) | 2023-06-23 | 不拿 logits 时，实测口述置信、自一致和组合读数的诊断差异；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。 |
| [Continuous Layout Editing of Single Images with Diffusion Models](https://arxiv.org/abs/2306.13078v1) | 2023-06-23 | 将源图对象表示与推理时位置约束分开，检验移动独立实例时的保真边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：逐图优化的历史实现。 |
| [Efficient Movie Scene Detection using State-Space Transformers](https://arxiv.org/abs/2212.14427v2) | 2023-06-23 | 重要修订：加入同骨干 BaSSL 对照，缩小主干混杂；不重复评分 | 深入完成 | 仅报告：限定 MovieNet 对照。 |
| [ToolkenGPT](https://arxiv.org/abs/2305.11554v2) | 2023-06-23 | 重要修订：增加可核的构造、调用、评测细节，限定原比较的训练/权限边界；不重复评分 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)。 |
| [VL-CheckList](https://arxiv.org/abs/2207.00221v2) | 2023-06-23 | 重要修订：复核数据与榜位后，同名测试的模型相对比较反转；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，版本变化不得混当成模型变化。 |

## 4. 证据与知识整合

以下是作者证据，不是复现记录。固定版位置见原文；未披露的系统负载、生产 SLO 或部署成本不推断为零。准入依据与修订取舍见[来源账](../_sources/daily-20230624/DISCOVERY.md)。

### [Deep Language Networks](https://arxiv.org/abs/2306.12509v1)
读 §§3–5、Alg.1–2、表 1–2。对中间输出构造离散候选并用变分推断近似更新上下层自然语言提示，基座不做梯度更新。三随机种子下 DaVinci-003 的四项从一层平均 63.4 到两层 69.5，Logic.7 从 47.5 降到 45.2，均非超过 GPT-4 ICL 的普遍结论。优化调用、训练样例和串行推理要另算，不以闭源 API 结果给泛化或部署承诺。

### [Semi-Implicit Denoising Diffusion Models](https://arxiv.org/abs/2306.12511v1)
读 §§3–6、表 2–5：用生成器隐式学习 noisy-data marginal，借已知 forward conditional 约束 joint，而非假定大步反向为单峰高斯。CIFAR-10 四步、CelebA-HQ 两步和 DDGAN 同步数比较；ImageNet 四步 FID 3.13，低于 DDGAN 20.63 但高于 ADM 2.07，跨配置不当等费。前向辅助权重极端时样本退化，训练对抗/选参成本不由推理步数抵消；不采 text-to-image 或实时推广。

### [SituatedGen](https://arxiv.org/abs/2306.12552v1)
§§4–7、表 2–4、附录 B：用共享非情境词的对比句复用现有语料，检验替换地理/时间实体时能否保持句意合理。词重叠指标与人对合理性的判断不是同一验收；句对含自动构造噪声、只有英文，不能推成普遍知识缺失或真实时间推理。

### [Improving Long-Horizon Imitation Through Instruction Prediction](https://arxiv.org/abs/2306.12554v1)
读方法与 BabyAI/Crafter 实验、表 1–2、5。用行为克隆动作头和辅助预测指令共同训练，可在部署撤掉指令预测读出；未来动作/视觉目标是反侧比较。优势更集中于少示范或复杂规划，不等简单任务皆改善，也不等真实机器人闭环可靠。

### [NeuBAROCO](https://arxiv.org/abs/2306.12567v1)
§§3–5、表 2–5 绑定英/日三段论、symbolic/内容相合/内容冲突和三种偏差切片；覆盖形式判断与内容信念相冲时的错误，而不是把模型等同人类推理。Ch66 已将形式有效、内容可置信及语言/人口切片分开；此结果不授权跨模型或通用心理归因。

### [NoRefER](https://arxiv.org/abs/2306.12577v1)
§§3–5、表 1：从同一语音的不同压缩输出获得相对质量，Siamese 排序；带参考的部分单独校准不同 utterance 分数。Common Voice/LibriSpeech 上对照 WER、同样本 rank 和无参考基线；自监督跨样本较弱，代理相关性不等逐条转录正确、语言/压缩模型一换仍校准。

### [ARIES](https://arxiv.org/abs/2306.12587v1)
§§4–6、表 2–6：先对齐评论与编辑，再分别验合规、实际技术内容与需要额外证据的编辑。直接措辞较易匹配；GPT 生成平均较合规，但有更多复述和承诺，不能用文风或“写到了”替代作者实验。仅限相关语料、标注协议和观察到的模型，不是通用编辑质量排名。

### [Constant Memory Attention Block](https://arxiv.org/abs/2306.12599v1)
§3.1、B.1 更新证明及 §4 表 2–3、图 2。第一阶段用固定数目的 bottleneck queries 读取历史，持久保每个 query 的归一化读出与 log 分母；追加时在同一尺度重标旧读出并加新 Value。只有旧 K/V 不重编码、固定 query 与投影且只追加才保该阶段全量聚合结果，槽间加工后供下游读的仍是有限槽。首次扫描并未免除，进一步的 token 级自由寻址也不继承。CelebA/EMNIST 与 MOOC/Reddit 点过程提供局部对照，Reddit 指标不全领先；不采用隐私保证。[Ch14](../../../../books/part-02-model/14-self-attention.md#latent-routing-是-attention-的替代分支不是免费等价)整合固定读口和持久归一化的差额，与一次 exact FlashAttention 不存分数但仍遍历可见 K/V 的情形分开；[独立写前和实际写后均通过](../_sources/daily-20230624/CMAB_PRE_REVIEW.md)。

### [Resources and Evaluations for Multi-Distribution Dense Information Retrieval](https://arxiv.org/abs/2306.12601v1)
§§4–6/Table 3 在 ConcurrentQA 与实体匹配的两库中，比较全库 top-k、静态配额和知道目标相关性的逐题 oracle：两个实体匹配任务用 k=10，ConcurrentQA 用 k=100。Fig.2 真实可用的设计仅以少数有标注的种子问题为整个任务挑静态比例；不同部署流量与语料更新需要重估，作者还报告静态与 oracle 有时差 5 点以上。不能把 oracle 说成实测动态调度效果。Ch76 已将库身份、权限和分数可比性分开，未覆盖这个固定 k 两库对照的全部因果条件；新证据只限定于两库、小人口和既定评分协议，因此保留在日报，不能从固定配额推导通用更新规则或 answer accuracy。

### [Class-Incremental Learning based on Label Generation](https://arxiv.org/abs/2306.12619v1)
§§3.2–3.3、表 1–2、图 4 和 Limitations：VAG 用 T5 和有含义的标签作序列目标，在训练损失限制当前标签子词表，旧类 replay 用对应旧任务子词表；不是上线假定已知任务再约束采样。Banking77、TACRED 等受限比较支持局部旧类保留，但标签必须可区分，生成增加费用，不能推出开放标签或一般语言能力不会遗忘。

### [TaCA](https://arxiv.org/abs/2306.12642v1)
§3.2–3.3、图 3、式 4–5、§4 表 2–5 与 limitations。只冻结下游不自动保持可读性：新 CLIP 图像端逐块 adapter 与维度 projector 同时拟合旧图像特征、对齐旧文本坐标。CLIP4Clip 检索、视频分类和 VQA/BLIP-2 是三个实测消费者；不同旧/新骨干、adapter 费用和数据不等，部分改善有限，不能宣布 provider 热换通用。Ch23 已明确“shape 一样不构成兼容”、冻结消费者仍要对具体任务回归；这条双读口适配作为历史实现留报告。该论文是独立 arXiv 材料，不是恢复混元来源。

### [From Word Models to World Models](https://arxiv.org/abs/2306.12672v1)
§§2–4 的 Church 程序接口和示例，语言生成负责候选语义，概率程序负责在给定世界假设下求值。四域示范和小范围检查支持可行性；世界假设、示例/背景与可执行性筛选进入输入，程序可运行不证明翻译或推断前提是真实世界。

### [Identifying and Disentangling Spurious Features](https://arxiv.org/abs/2306.12673v1)
§§2–4、表 1–3：在 Waterbirds 中以已知背景因素检验冻结 ResNet/RegNet/DINOv2，直接清除伪判别方向未必够，带因素目标的线性自编码拆分可改 worst-group accuracy。知道伪因素是前提，最差组结果不能证明无监督识别或表征真正独立。

### [SoftGPT](https://arxiv.org/abs/2306.12677v1)
方法、图 3/5 与局限：模拟中由异构图表示软物体和交互，GPT 动力学提供未来状态给下游策略优化；与无预训练或替代动力学比较只证明指定模拟任务中的样本效率路径。Ch25 已区分 imagined rollout 与实际环境控制、要求单独验分布外误差，暂不拿模拟收益推真实材料或动作可执行。

### [Generative Multimodal Entity Linking](https://arxiv.org/abs/2306.12725v1)
§§3–4、表 2–3：冻结视觉与语言基座、只训线性连接器，再由检索过的多模态例子提示实体名称；WikiDiverse/WikiMEL 的移除组和示例选择对照显示两条支路不等价。只训练很少参数不是端到端便宜，闭集实体、演示索引和基座先验都限制外推。

### [On the Robustness of Generative Retrieval Models](https://arxiv.org/abs/2306.12756v1)
§§4–6、表 2–5：在 NQ/FEV 等限定页索引中对比生成式 ID 与 dense，单测同分布不代表改写、未见查询类型或新任务。不同切片程度不一；合成变体和既有文档 ID 闭集不覆盖线上 corpus 更新或真实 RAG 正确性，不据此淘汰任何整个检索范式。

### [Mapping and Cleaning Open Commonsense Knowledge Bases with Generative Translation](https://arxiv.org/abs/2306.12766v1)
GenT 接收完整源 tuple，输出目标 schema。§6 表 5–6 分开看实体保持和人工对齐；表 10 的 COMET 只给 subject 或 subject/predicate，并不是无输入。方向是比较完整源事实约束和部分输入的生成，不是同一完整输入下一条纯架构控制。谓词和实体仍会出错，部分自动指标不计谓词；不把译成合法 schema 当事实真值或自动写库许可。

### [Learning Unseen Modality Interaction](https://arxiv.org/abs/2306.12795v1)
§§3–5、7，表 1–4：模态先投影到同空间再加和，以单模态/组合的预测可靠性作额外监督，任务含视频分类、机器人状态回归和检索。保多数训练组合子集平衡、未验证真实相关故障。Ch23 已分验完整输入、缺失切片和未见组合；能融合不代表补回未观测内容。

### [XAI-TRIS](https://arxiv.org/abs/2306.12816v1)
§§2–4、图 2–3、§5.1：在已知归因目标的非线性合成分类中，分训练准确率与解释定位，对照随机和边缘基线。多个方法未稳定超过简单对照，高任务正确率不认证热图忠实；严格限制真值特征本身是一项建模假设，不能外推至自然图像的唯一正确解释。

### [MultiTASC](https://arxiv.org/abs/2306.12830v1)
§§III–V、尤其 §V-A 和图 4–7：按设备差异与服务侧排队反馈调前端的转发门槛，与固定阈值比较。手机 CPU 与 Tesla T4 上的模型时延有实测；多客户端吞吐、分类精度与 100/200 ms SLO 满足率来自以上时延和 ImageNet 抽样轨迹驱动的模拟，并非实机群并发压测。调门槛以少转发控制拥塞仍可能伤精度或公平。Ch56 的 SLO slack/多阶段耦合承载通用约束，这个分类器控制器不是生成服务默认策略。

### [Learning from Visual Observation via STG Transformer](https://arxiv.org/abs/2306.12860v1)
§§3–4、Alg.1–2：从无动作视频学习潜在进展表征；STG 主方案在线与 Atari/Minecraft 环境交互，以鉴别信号作为内在奖励，不把视频当动作标签。§4.3 图 7 的 STG* 才在其上增加显式进展奖励；列出的四个 Atari 消融结果均弱于 STG。这只是受测环境下的对照，不证明进展奖励普遍不适合。Ch26 已区分从视频取得的状态先验、逆动力学制备的动作监督与真实控制回归。

### [Data-Free Backbone Fine-Tuning](https://arxiv.org/abs/2306.12881v1)
§§III–IV、表 I–III：L1 结构剪枝后用合成图像进行中间特征对齐，换回固定检测/姿态/分类头。与未修复的剪枝基线、训练成分消融比较，只能说在这些视觉任务恢复部分质量；仍须原 teacher，不能用“无原始样本”承诺不泄露或通用修复。

### [xSIM++](https://arxiv.org/abs/2306.12907v1)
§§2–3、表 1、3–4、局限：对英语句做能改变事实的近邻变体，让嵌入排序无法只靠粗语义，再与实际低资源 bitext mining 后 NMT 的 BLEU 顺序比较。代理在所测语言更一致，不是语料正确性或跨语言均有效；规则生成集与真实错误人口需要另验。

### [AudioPaLM](https://arxiv.org/abs/2306.12925v1)
§3、§5.1/5.4、表 2、5–6、§6：在文本 LLM 词表加离散音频 ID 并用任务标签串联 ASR/AST/S2ST；相同 8B 架构有随机初始化与文本 checkpoint 对照，另拆加 ASR 的任务混合增益。语音 tokenizer 的粒度、全模型更新和后置波形合成都要验，未见语言对不等未见语言/任意声音；不把 BLEU、WER、主观声质或身份保持混算。Ch23 已区分 token 表示留存、主干学习、codec 和下游质量，本工作提供早期语音迁移对照而不改写章节。

### [Quantizable Transformers](https://arxiv.org/abs/2306.12929v1)
§§3–6、表 1–2、附录 B。有限训练轨迹将部分异常激活与 softmax 强制分配及 residual 近空更新联系起来；clipped softmax 容许更稀/零权，另一条对头输出加 gate。BERT/OPT/ViT 的 W8A8 数值质量有所恢复，但 clipped softmax 在 OPT 反例未解决，且未做大模型训练或整网低精度 kernel 加速验收。Ch14 已有非空行概率质量、null/gate/非归一化及激活分布支路，Ch49 区分 W/A、outlier、校准与 kernel；不另造第二 owner，不把机制假说写成所有 outlier 单因。

### [Can LLMs Express Their Uncertainty?](https://arxiv.org/abs/2306.13063v1)
§§3–6：[表 1](https://arxiv.org/html/2306.13063v1#S5.T1)在四模型、八数据集比较单次口述置信；[表 2](https://arxiv.org/html/2306.13063v1#S5.T2)另用五个数据集比较重复生成一致性与混合。ECE、AUROC、正负 PR 分报。简单口述常过置信，一致性在算术更有帮助但付多次采样，专业域仍弱。Ch66 已将置信来源、校准与排序、覆盖/拒答成本分开，不能用早期闭源版横评确定当前上线阈值。

### [Continuous Layout Editing of Single Images with Diffusion Models](https://arxiv.org/abs/2306.13078v1)
§§3–5、表 1、图 6–10：先用对象 mask 作 textual inversion 留住各自外观，再对去噪中的布局读出作位置优化，背景用混合保留。比较的是为同一编辑任务改装的基线，逐图优化不是免计算；遮挡导致对象原图未见部位仍可能不正确，不能把视觉连续性当精确身份或几何保持。

### [Efficient Movie Scene Detection using State-Space Transformers](https://arxiv.org/abs/2212.14427v2)
[v1](https://arxiv.org/abs/2212.14427v1) 已公开 S4A 的短程 attention/长程 S4；本窗 v2 在 §6.1 补同 ViT-S/32 的 BaSSL 比较，报告 +2.77 AP 点，缩小骨干容量/特征混杂。训练、剪辑和场景边界分布仍是本任务读口；不是用 S4 替换通用长上下文的证据。采用新增对照，不给家族重计分。

### [ToolkenGPT](https://arxiv.org/abs/2305.11554v2)
[v1](https://arxiv.org/abs/2305.11554v1) 已有词表扩展和表 2–3；v2 把数据制备、baseline prompt、训练与评估放入附录 A–C，[附录 D](https://arxiv.org/html/2305.11554v2#A4)另披露制备资源。v1/v2 的 §4.1 分别写 LLaMA-30B/33B，Table 2 核对行未变，不能仅凭标签变化推断重跑或实际换权重。表 3 的 grounding/executable/success 是不同验收，不能把 LLaMA-13B 在 VirtualHome 的合法动作/终态结果推广到真实工具。Ch78/Ch79 已明确 tool representation 不发放 Runtime Legality；只收紧对照边界，不将原数值当新结论。

### [VL-CheckList](https://arxiv.org/abs/2207.00221v2)
[v1 表 2](https://arxiv.org/html/2207.00221v1#S5.T2)总体分为 OSCAR 74.81、ViLT 74.72；[v2 表 2](https://arxiv.org/html/2207.00221v2#S4.T2)为 OSCAR 69.31、ViLT 76.82。v2 §3.2 记载部分配对描述经人工修改；数据规则与版次变化会使排序不再可直接比较，不能把分数差单归因于这项人工修改或解释成模型能力进退。Ch66 已要求固定评价数据、协议和版本再比较，故保留为版本实证，不新增 Books 机制。

## 5. 缺口与下一步

本窗无待执行项。以下是隔离的保留项，不作正面证据、Books 依据或无遗漏声明；只在各自的重开条件满足时定点恢复。

- **论文归属保留：** [Slimmable Encoders](https://arxiv.org/abs/2306.12691v1)的 arXiv 事件仍为原记录的 2023-06-23；六月较早官方会议同名议程不能证明正文已公开，但 [IEEE](https://ieeexplore.ieee.org/document/10195768/)的当期历史正文入口不可读，[Crossref](https://api.crossref.org/works/10.1109/WoWMoM57956.2023.00014)只给 2023-06，尚不能确认首公开正文在本窗。保留确版及原日期而不当成本窗首公开候选；取得带日期的作者稿或出版商首发记录时仅重开此项。
- **研究范围隔离：** 原始记录 #192 `2306.12983v1` 与 #384 `2305.02383v2` 保留原榜身份和日期。独立复核只确认了元数据，未签出可与攻击过程分离的防御证据；本窗不列正面候选、Books 或保证。如有可单独验证的防御评价原件，可定点恢复其非操作性评价判断。
- **外部终态保留项：** §2 的历史书目/目录缺口不用于正面证据、候选、Books 或无遗漏断言。只在获得当窗可裁日的官方/作者记录时定点重开对应行；Seed 专门等待旧响应缺失的第 12 项身份与具日记录；混元仅收到明确授权后重开。

## 6. 复核

复核者：Codex `01a29bc9-7c6c-7493-a400-9378388a720c`（非报告作者、非 Books 写入者）
结论：通过

- **来源与日期：** 实查北京 2023-06-23 公开窗，复算两份同序归档的 New/Cross/Replace `230/57/152` 及独立登记查询 `668` 条至末页；仅按约定主题与停点确认来源范围，不把宽榜当全文审阅队列。分层抽查机构入口与 New/Cross/Replace 排除，包括 HALP、FFCV、两项 Cross 范围样本及撤回确版。#91、#192、#384 的原 arXiv 身份及日期保留，不入正面候选；机构缺档及暂停源按 §5 隔离，不计为来源全覆盖。
- **准入与证据：** 逐项确认 §3/§4 同一组 30 个确版（27 首公开、3 重要修订），复用[首批](../_sources/daily-20230624/INDEPENDENT_SAMPLE_REVIEW.md)、[续包 A](../_sources/daily-20230624/INDEPENDENT_EVIDENCE_A.md)和[续包 B](../_sources/daily-20230624/INDEPENDENT_EVIDENCE_B.md)。最终回读确认 #217 的 Table 1 和 Table 2 人口已分开、#311 两版排序反转已在来源账及正文同步，#389 已记新增歧义切片对照及不重收依据；复核范围内的前述回修项均已闭环。
- **Books 与校验：** [CMAB 独立 PRE 和实际 POST](../_sources/daily-20230624/CMAB_PRE_REVIEW.md#实际写后通过)均通过；Ch14 的唯一实际新增段与已批准文本一致，原两侧不改。其余处置见 §4。`scripts/validate_research.py --report` 的结构与一致性检查、42 项窗口测试和本次回修链接核对通过；机器检查不替代以上语义结论。
