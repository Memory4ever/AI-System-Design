# 2023-05-04：首批准入和来源停点

作者交接，非复核签名。窗口为北京时间 2023-05-03，UTC 半开区间 `[2023-05-02T16:00:00Z,2023-05-03T16:00:00Z)`。

## 公告实体与筛选边界

- [04:51:12 UTC 实体](https://web.archive.org/web/20230503045112id_/https://arxiv.org/list/cs/new)的 New/Cross/Replace 标题都写 **Wed, 3 May 23**，实体 286/37/179，共 502 条。另读 [10:22:10](https://web.archive.org/web/20230503102210id_/https://arxiv.org/list/cs/new)、[11:25:41](https://web.archive.org/web/20230503112541id_/https://arxiv.org/list/cs/new)、[14:01:29](https://web.archive.org/web/20230503140129id_/https://arxiv.org/list/cs/new) 和 [15:56:46](https://web.archive.org/web/20230503155646id_/https://arxiv.org/list/cs/new) 的正文，依次取 arXiv 链接 ID 行的 SHA256 同为 `c7cc55ddc9f24a08e852ebed7370db80fcd0d7505b0180935919bf83add48d70`。较早 [00:06:44](https://web.archive.org/web/20230503000644id_/https://arxiv.org/list/cs/new)实际是 Tue May 2。不能用抓取日期代替榜单归属。原件缓存 `/tmp/asd-may01-10/cs-20230503*.html`。
- 12 个分类用来源清单的 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`；标题与完整摘要的术语线索限模型/长上下文/注意力、训练数据/蒸馏、GPU kernel 与内存、文图表示与扩散、检索与 Agent 控制、评估。组合标题和原文摘要发现 New/Cross/Replace 为 55/1/13；这是题目线索，不是准入量。宽榜仅用来补新命名、同 ID 查重及修订身份，不遍历 502 个全文。
- [DataCite 定日查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-02T16%3A00%3A00Z%20TO%2023-05-03T16%3A00%3A00Z%5D&page%5Bsize%5D=150) 共 679、五页；宽元数据当时缓存 55 条主题线索。并不代历史题摘，例如 2305.01181 的现行标题变了，2305.01579 有公告实体、不能因元数据过滤未列而略过。[MTrainS 单 DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.01515) 揭示提交到登记容许跨日：最早界 04-20T00:00:00Z，`registered=2023-05-03T01:01:50Z`；这里只用实际公告认定这次 arXiv 归属。相反 [Unlimiformer 单 DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.01625) 的 `arxiv.content/findable`、最早界 05-03T00:00:00Z 和登记 05-03T01:04:26Z 可互证；仍不是全网首公开。

## 实读完整题摘后提出的首批判断

下列是要独立校准的审阅命题。已读实际历史实体及具名 v1（还没有用 v1 题摘替代采用证据）；已见已知早稿线索的保持条件性，不计作锁定候选。无数量配额。

| v1 | 原约束 → 实际增量 → 改变的设计判断 | 拟 owner；分数 |
| --- | --- | --- |
| [Anatomy of High-Performance GEMM with Online Fault Tolerance on GPUs](https://arxiv.org/abs/2305.01024v1) | 在线容错校验易与主 GEMM 争资源 → 不同线程粒度的算法容错、将校验与计算融合的可对照实现 → 检验同 GPU/形状/数值精度下的吞吐与普通硬件故障恢复取舍。只采用容错和可比开销，不涉及可用于破坏系统的细节。 | INFER-GPU-MEMORY；2+2+2=6 |
| [In-Context Learning Unlocked for Diffusion Models](https://arxiv.org/abs/2305.01115v1) | 每类视觉条件原先需要选专用适配器 → 示例图像对、查询图及文字指令共同定义变换，六任务联合训练 → 区分文本选任务、示例指定变换和真正未见任务泛化。 | MULTIMODAL-GENERATIVE-PARADIGMS；2+2+2=6 |
| [EvalPlus](https://arxiv.org/abs/2305.01210v1) | 固定 HumanEval 输出已有 pass@k 易高估正确 → 对同一批程序换更密的普通功能测试并复核有误的参考实现 → 测试覆盖与 oracle 质量分别验收，不将单集 pass@k 当正确性上界；仅读正常软件测试。 | PLATFORM-EVALUATION-SYSTEM；3+2+2=7 |
| [On Uni-Modal Feature Learning in Supervised Multi-Modal Learning](https://arxiv.org/abs/2305.01233v1) | late fusion 可借配对信号却淹没单路可学特征 → 按单源与配对可学信息选择独立 ensemble 或教师保留单路特征 → 不能由全模态分数代替单路够不够，理论条件和监督范围单记。 | MULTIMODAL-REPRESENTATION；2+2+2=6 |
| [Get Back Here](https://arxiv.org/abs/2305.01400v1) | 行为克隆部署偏离演示分布时误差累积 → 让规划器先返回演示有支持的状态并结合有限交互 → 比较何时恢复支持域比盲目延续 imitation 更合适，限普通模拟器任务。 | MULTIMODAL-EMBODIED-VLA；2+2+2=6 |
| [Great Models Think Alike](https://arxiv.org/abs/2305.01481v1) | 两模型隐向量维数/旋转不同，置信度也非正确率 → 比较样本邻域结构而不是点积坐标并融合置信度 → 将失效分流增益和额外参考模型成本分列，非保证。ICML 身份另查是否有先前正文。 | PLATFORM-EVALUATION-SYSTEM；2+2+2=6 |
| [MTrainS](https://arxiv.org/abs/2305.01515v1) | DLRM 训练常按容量而扩主机 → 不同 embedding table 的带宽和复用不均，用异构层级摆放 → 容量档不等吞吐档，须在所测稀疏 workload 复核目标吞吐、节点数和 I/O。直接是大模型系统存储研究，不推广到 LLM。 | TRAIN-DISTRIBUTED-TRAINING；2+2+2=6 |
| [Pick-a-Pic](https://arxiv.org/abs/2305.01569v1) | 样本分布和通用图文相似度未必代理真实用户选择 → 用真实请求和成对选择学习度量，并另测模型排序和重排 → 分开度量代理、生成器和 best-of-N 成本。历史 app/代码可能早于论文，需去重角色。 | MULTIMODAL-GENERATIVE-PARADIGMS；2+2+2=6 |
| [From Words to Code](https://arxiv.org/abs/2305.01598v1) | 仅在提示里塞入数据 schema 未利用运行结果 → 实际对普通 SQL/Pandas 表数据执行候选，按输出与一致性做重排 → 比较语义信号与额外执行/采样开销，不把可执行当正确。 | AGENT-PLANNING；2+2+2=6 |
| [Finding Neurons in a Haystack](https://arxiv.org/abs/2305.01610v1) | dense probe 能读出不等单神经元承担 → 变更 probe 稀疏度并比较多模型、多层的普通语言特征 → 记录定位预算、特征选择和因果差距，不作行为控制或安全声称。 | WORLDVIEW-REPRESENTATION；2+2+2=6 |
| [Unlimiformer](https://arxiv.org/abs/2305.01625v1) | encoder-decoder 逐头对全部输入读 KV → 共享 kNN 索引为每层检索不同键 → 将输入截断代价转移到建索引、近邻召回及 CPU/GPU 工作集，非免费无限因果上下文。 | MODEL-LONG-CONTEXT；3+2+2=7 |
| [The Benefits of Bad Advice](https://arxiv.org/abs/2305.01628v1) | 末层概率对多候选辨识不足 → 用同一模型的低、高层输出做对比读出 → 检验为何低层能作负参照、与已有跨模型方案的差异，避免泛化成事实真实性。 | MODEL-SAMPLING；2+2+2=6 |
| [Sequence Modeling with Multiresolution Convolutional Memory](https://arxiv.org/abs/2305.01638v1) | 全历史 Attention 的显式访问与卷积核扩张都付代价 → 多分辨率树共享因果滤波器 → 核查长程覆盖、状态和参数预算，限实际序列任务，非全面替代 Attention。 | MODEL-LONG-CONTEXT；2+2+2=6 |
| [Key-Locked Rank One Editing](https://arxiv.org/abs/2305.01644v1) | 视觉个性化出现过拟合且多概念互扰 → 共享上位语义键、保留小 rank 更新并在推理调节 → 将重现概念、组合与文字遵从作分维验收，查 SIGGRAPH/NVIDIA 早稿日期。 | MULTIMODAL-GENERATIVE-PARADIGMS；2+2+2=6 |
| [Distill or Annotate?](https://arxiv.org/abs/2305.01645v1) | 达到同一小模型目标既可付教师计算也可买新标注 → 六任务在预算约束内比较两条路径 → 所需教师开销/可用标注率不同，默认选项可能改变，ACL 早稿信号另查。 | TRAIN-SFT；2+2+2=6 |
| [Can LMs Learn New Entities from Descriptions?](https://arxiv.org/abs/2305.01651v1) | 能复述编辑事实不等会推导其后果 → 控制词重叠和推理模板，比较参数更新与上下文告知 → 将记住、传播和未变背景逻辑分三类评测。 | WORLDVIEW-LLM-INTELLIGENCE；2+2+2=6 |

## 代表性排除、尾批和后续

- [翻译方向草案 2305.01181v1](https://arxiv.org/abs/2305.01181v1)当时题摘表明主要是 stylized / interactive / memory-based MT 概念和案例，不给隔离机制或误差的匹配对照；不因当前改标题而反向赋予新贡献。[2305.01555v1](https://arxiv.org/abs/2305.01555v1)有 schema 约束的数据生成，但具名增量仍限四个关系抽取任务的提示流程与指标，未见泛化路线的新诊断；若受控说明 schema 约束如何改变监督信息而不是格式，局部重开。
- [FIREBALL 2305.01528v1](https://arxiv.org/abs/2305.01528v1)不能按“游戏数据集”直接排除：真实 bot 状态与启发式状态的差异可能是可转移的可观测边界；补读是否对同输入对比状态、能否区分仅可执行与游戏真结果。 [2305.01020v1](https://arxiv.org/abs/2305.01020v1)否定组合的具名差错可能改变语言能力测量，补读先验设置和可比基线。
- 还需定点读实际设计增量：[MMNDB 01447](https://arxiv.org/abs/2305.01447v1) 的跨模态证据与执行是否不只是应用框架；[LARK 01157](https://arxiv.org/abs/2305.01157v1)的 KG 提取与逻辑解析是否有成对失效；[DRPT 01239](https://arxiv.org/abs/2305.01239v1)的交替更新是否胜过同预算 joint；[01547](https://arxiv.org/abs/2305.01547v1)先核 ICLR workshop 原文，再看同 query 监督预算；[01616](https://arxiv.org/abs/2305.01616v1)查教学格式对照是否只是多任务配方；[01649](https://arxiv.org/abs/2305.01649v1)补 CVPR 早稿、不同学生架构上可比设置；[01579](https://arxiv.org/abs/2305.01579v1)仅可能采用普通 RAG 证据冲突的防御区分，不读取用于构造攻击的内容。其余明显领域应用如交通路径、专用医学信号、加密及会导致不当能力的项目不深读。
- Replace 13 个轻量标题线索中已核六个具名精确版本差；工业工作本窗是 v3（v2 属于前窗口）。两项重要修订提案、较早 ICLR 实体和其余版本差的实际处置见 [TAIL_SCREEN](TAIL_SCREEN.md#replace-精确版本差)，不作二次首发。
- [ChatGLM#899](https://github.com/zai-org/ChatGLM-6B/pull/899) 为当前边界排除而非缺失。实际 merge `ba8daf4c24159865495b5c561ba72712bfd6b2d9` 05-03 19:44:17 BJT，中文/英文 README 加 Mac CPU `libomp` 编译环境及已有 GPU MPS 路径的精度兼容；当窗八个可达 Git 记录皆此分支引入，实际合并仅文档与社区索引。是旧 INT4 产物的环境兼容说明，没有 artifact/kernel 发布、同机吞吐实测或新的 MPS INT4 支持；不改变 Books。
