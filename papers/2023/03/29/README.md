# Daily Research — 2023-03-29

**规范：** V3
**窗口：** 2023-03-28 ～ 2023-03-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:14:00+08:00

## 1. 结论

原榜及精确 DOI 补检已恢复。1055 个榜项、1255 个唯一登记 DOI 都不是候选数。44 个家族通过独立终审：40 个新榜家族（含定点重开的 #371，以及只取技术报告消融的 EVA-CLIP）、4 项重要修订；25 项已有覆盖、19 项仅报告，无 Books 写入。模型与设备、校准与推断、视频骨干与输入帧数须分开比较；ChatGLM #241、APQ-ViT 和 PRESTO 的旧机制或工件不重复收录。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 同窗原件](https://web.archive.org/web/20230327213812id_/https://openai.com/research)可读，RSS 1492 项裁窗 0；瞄准 arXiv 的 GPT-4 v3 修订信号 | 受阻 | 现行 RSS 不代日级研究目录；v3 安全范围内的重要变更待确证 |
| SRC-ANTHROPIC | [同窗 Research](https://web.archive.org/web/20230327160930id_/https://www.anthropic.com/research/)实际回放 | 受阻 | 研究入口可读，缺按日的完整目录 |
| SRC-GOOGLE-AI | [本窗旧 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-27T16%3A00%3A00Z&published-max=2023-03-28T16%3A00%3A00Z&max-results=50)返 PRESTO 一项，原论文与旧仓下载路线早于本窗 | 受阻 | Blog 切片已查；DeepMind 旧入口与 Pubs 复得的近邻均窗外 |
| SRC-META-AI | [Newsroom 精确查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-27T16:00:00&before=2023-03-28T15:59:59&per_page=100&_fields=link,date_gmt,title)实际 0；FAIR 只有窗外近邻 | 受阻 | Newsroom 不代 FAIR 研究目录 |
| SRC-QWEN | [具名发布](https://home.alibabagroup.com/en-US/document-1582482069362049024)04-11 | 不适用 | 只限 Qwen 路线 |
| SRC-DEEPSEEK | [历史域名精确定位](https://archive.org/wayback/available?url=http%3A%2F%2Fdeepseek.com%2F&timestamp=20230328080000)复取 200，最近仍为 UTC 02-01 中间页 | 受阻 | 需同期日期题录或具名确版原件 |
| SRC-MOONSHOT | [发行人原始披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)为 2023-04 成立 | 不适用 | 只限具名项目路线 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除后恢复 |
| SRC-ZAI | [ChatGLM 历史仓](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-27T16:00:00Z&until=2023-03-28T15:59:59Z&per_page=100)实际 200、11 条；#241 合并包含[上一窗已公开的差额](../_sources/daily-20230328/DISCOVERY.md#chatglm-6b-241-当窗公开差额)，#235 旧 demo 与 #225 CLI 只限本地消费 | 受阻 | 仓切片已处理，Research 日级题录未恢复 |
| SRC-BYTEDANCE-SEED | [年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) US/CN 的 1–4 四类取终页，11/0/0/0 与 0/0/0/0，裁本窗无标签 | 已检查 | 仅当前地区回填切片 |
| SRC-BAIDU-ERNIE | [旧仓默认分支精确窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-27T16:00:00Z&until=2023-03-28T15:59:59Z&per_page=100)实返 200 空数组，Blog 近邻不在历史窗口 | 受阻 | 仅旧仓分支切片，不能代同期 Blog |
| SRC-XIAOMI-MIMO | [具名项目](https://github.com/XiaomiMiMo/MiMo)于 2025 | 不适用 | 只限 MiMo |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)及[中文](https://www.minimaxi.com/blog)回放定位复取均 200，最近都是 2026 年 6 月 | 受阻 | 无同期具名原件 |
| SRC-ARXIV | [同期实际 Tue 28 Mar](https://web.archive.org/web/20230328011948id_/https://arxiv.org/list/cs/new) New 1–554/Cross 555–637/Replace 638–1055；[发现](../_sources/daily-20230329/DISCOVERY.md)和[独立准入](../_sources/daily-20230329/ADMISSION_COORDINATOR.md)给出主题范围、确版和具名对照 | 已检查 | 不是全榜逐条审阅；#371 等具名排除随证据终审 |
| 补检：[DataCite](https://api.datacite.org/dois) | 完整 UTC 窗五页 300/300/300/300/55，1255 个唯一 DOI | 已检查 | 只补 v1 日期和漏项，不代替 Replace |

## 3. 候选与判断

以下为已通过[独立整日复核](../_sources/daily-20230329/FINAL_INDEPENDENT.md)的 44 个家族；重要修订只计确版差额，不重复评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DiffuScene](https://arxiv.org/abs/2303.14207v1) | 2023-03-28 | 在实例属性上扩散、用几何代码采购现有对象，分开对象组合和表面生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：库内对象检索及室内合成指标，不等真实几何或物理 |
| [Causality Detection for Efficient Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2303.14227v1) | 2023-03-28 | 用局部时序对团队奖励的预测贡献重分训练信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通协作仿真，不是环境因果识别 |
| [VILA](https://arxiv.org/abs/2303.14302v1) | 2023-03-28 | 把用户评论用于表征、用文字锚给审美排序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数据集的人类偏好与评价标尺相绑定 |
| [Train/Test-Time Adaptation with Retrieval](https://arxiv.org/abs/2303.14333v1) | 2023-03-28 | 少目标样本时从外部库补邻域而非只增强本样本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 资产与匹配](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度)；受测适配配方留报告 |
| [ViPFormer](https://arxiv.org/abs/2303.14376v1) | 2023-03-28 | 在同一轻量点图主干上验模态内与跨模态监督，部署仍可只用点云；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 对齐与监督](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#配对范围帧级目标与监督接入空间) |
| [Prompt-OVD](https://arxiv.org/abs/2303.14386v1) | 2023-03-28 | 先做类别条件解码，再限制 CLIP 区域前向，分别算新类质量与成本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 条件化执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从候选-kernel-到带条件的成本模型) |
| [Masked Diffusion Transformer](https://arxiv.org/abs/2303.14389v1) | 2023-03-28 | 训练先遮部分 latent，再插回去噪；训练分母与采样图分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 状态与执行网格](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#监督粒度执行网格与状态支持要分别匹配) |
| [IFSeg](https://arxiv.org/abs/2303.14396v1) | 2023-03-28 | 用类别词造空间训练栅格，真实图仍通过已预训练的视觉接口分割；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限目标适配不用真实图、不能推出免真实视觉预训 |
| [Better Aligning Text-to-Image Models with Human Preference](https://arxiv.org/abs/2303.14420v1) | 2023-03-28 | 比较 FID/文本对齐与真实成对偏好，再对不同生成器测一致；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Task-Attentive Transformer](https://arxiv.org/abs/2303.14423v1) | 2023-03-28 | 随任务扩展专属读取、保共享主干，用回放和蒸馏对付遗忘；2 + 1 + 2 = 5 | 标准完成 | 仅报告：显式任务身份与给定序列，未证明通用持续适配 |
| [Active Learning under Mixed Pools](https://arxiv.org/abs/2303.14433v1) | 2023-03-28 | 把无效/未知样本与有效标签的开销分开，再测主动采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：查验池的条件和成本分母，不向其他噪声率移植策略 |
| [EqSim](https://arxiv.org/abs/2303.14465v1) | 2023-03-28 | 用成对微小语义变化约束图文匹配并分测方向；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 局部消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局读出与局部消费者可能错配) |
| [Deep Augmentation](https://arxiv.org/abs/2303.14537v1) | 2023-03-28 | 增强施于指定隐层，分别控制 dropout 和梯度是否写回；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限层深、增强/梯度流程及下游协议，非通用最优层 |
| [Backward Feature Projection](https://arxiv.org/abs/2303.14595v1) | 2023-03-28 | 让新特征的线性读口可恢复旧特征，不直接锁定整套坐标；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 持续训练与回放](../../../../books/part-04-training-system/28-pretraining.md#continual-pretraining-可以减少-replay但不能宣称消除遗忘)；投影特例留报告 |
| [PDPP](https://arxiv.org/abs/2303.14676v1) | 2023-03-28 | 学起止条件下的离散步骤分布，核整链误差与预测长度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线步骤标签预测不认证可执行或正确动作 |
| [Instruction Data Scaling](https://arxiv.org/abs/2303.14742v1) | 2023-03-28 | 固定 7B 底座，按指令种类对比追加数据的边际收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一合成数据管线及评价分组，不宣布规模律 |
| [BlackVIP](https://arxiv.org/abs/2303.14773v1) | 2023-03-28 | 不读视觉塔梯度，用输入条件的小模块和黑箱损失估计做分类适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练内存、查询费及是否可部署分开，不用于绕过防护 |
| [WinCLIP](https://arxiv.org/abs/2303.14814v1) | 2023-03-28 | 把普通图像的全局状态证据与窗口异常定位分账；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 局部读出边界](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局读出与局部消费者可能错配) |
| [Finite Discrete Tokens](https://arxiv.org/abs/2303.14865v1) | 2023-03-28 | 用共享稀疏字典承接模态对齐与检索，不把各块单一硬量化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 共享词表](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#专门状态与共享词表的监督边界) |
| [TransCODE](https://arxiv.org/abs/2303.14882v1) | 2023-03-28 | 模型与训练/推断执行联合搜索，把激活、梯度和权重稀疏分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 稀疏执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份) |
| [Seer](https://arxiv.org/abs/2303.14897v1) | 2023-03-28 | 从图像扩散先验迁移时分开语句到帧的条件和预测时序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测视频预测而非确认真实环境状态 |
| [Lexicon-Enhanced Multilingual Retrieval](https://arxiv.org/abs/2303.14979v1) | 2023-03-28 | 用词法先提可信跨语训练对，再用 query 生成补匹配；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 检索表示](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度) |
| [Query Generator for Cross-Lingual Retrieval](https://arxiv.org/abs/2303.14991v1) | 2023-03-28 | 由查询生成器评分困难负例并用同段查询搭建跨语信号；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 配对与检索](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度) |
| [Curriculum Learning for Compositional VQA](https://arxiv.org/abs/2303.15006v1) | 2023-03-28 | 在同模块化 VQA 上分验被模型看到的样本、去重样本与准确率取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定 GQA 模块、课程及采样配方的局部取舍 |
| [ChatGPT Text Annotation](https://arxiv.org/abs/2303.15056v1) | 2023-03-28 | 同数据分看和人工参考的符合率、重跑一致及单次构建费；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 人审粒度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人审界面与诊断粒度属于测量路径) |
| [Role-Player Summary Evaluation](https://arxiv.org/abs/2303.15078v1) | 2023-03-28 | 将质量维度分给角色后聚合评分，与受测人类评分对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：相关不是独立评审错误的证据 |
| [Contrastive Learning and Spectral Clustering](https://arxiv.org/abs/2303.15103v1) | 2023-03-28 | 给配对图和 kernel 约束下的目标联系，再用混合 kernel 验局部收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：表示目标对应不是训练动态或全部任务等价 |
| [Quadrangle Attention](https://arxiv.org/abs/2303.15105v1) | 2023-03-28 | 对窗口坐标学习投影后重采样，连同开销和边界验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14 稀疏连接](../../../../books/part-02-model/14-self-attention.md#稀疏连接可以跨层补全可达性但不能免费替代内容路由) |
| [Human-Grounded Attention Evaluation](https://arxiv.org/abs/2303.15190v1) | 2023-03-28 | 分开量导览图对人类分类的作用与对模型决策的解释资格；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 人审界面](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人审界面与诊断粒度属于测量路径) |
| [Maple](https://arxiv.org/abs/2303.15199v1) | 2023-03-28 | CSR 行积的局部非零团簇可供多路乘加消费，收益须和模拟后端绑定；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 稀疏和代表形状](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份) |
| [Text-to-Image Diffusion Models are Zero-Shot Classifiers](https://arxiv.org/abs/2303.15233v1) | 2023-03-28 | 用 Imagen 条件 denoising 误差比较预定义候选类并计候选调用费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：此模型/读口的结果不认证精确似然或更快分类 |
| [SEARLE](https://arxiv.org/abs/2303.15247v1) | 2023-03-28 | 将图像伪词与编辑提示组合，并以多真值另验排序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 条件检索](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#修改意图与检索表示的正负条件) |
| [Active Self-Supervised Learning](https://arxiv.org/abs/2303.15256v1) | 2023-03-28 | 直接询问同类关系来改变对比图，而非给样本完整标签；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部 oracle 查费，不移植为人时或准确率通则 |
| [Exploring Continual Learning of Diffusion Models](https://arxiv.org/abs/2303.15342v1) | 2023-03-28 | 分时步和训练/验证人口测回放过拟合、避免聚合 BPD 遮蔽；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 回放和遗忘](../../../../books/part-04-training-system/28-pretraining.md#continual-pretraining-可以减少-replay但不能宣称消除遗忘) |
| [EVA-CLIP](https://arxiv.org/abs/2303.15389v1) | 2023-03-28 | 本窗论文给出训练配方与资源的受控消融，不重复计窗前公开权重；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 训练计算路径](../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径)；局部减费参数仅报告 |
| [DiffStyle](https://arxiv.org/abs/2303.15403v1) | 2023-03-28 | 分离中间层混合、归一和跳接，比较风格条件与内容保持；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 参考样例串扰](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从参考抽出风格或布局仍要检查内容串扰) |
| [Debiasing Scores and Prompts for Text-to-3D](https://arxiv.org/abs/2303.15413v1) | 2023-03-28 | 在分数与提示两处调 2D 先验带来的视点偏差，分验改词代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：像素距离改善不证明完整几何、语言忠实或物理 |
| [KPEval](https://arxiv.org/abs/2303.15422v1) | 2023-03-28 | 将语义一致、覆盖、多样性与用途的评价分开核；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 对象和合约](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [On the Stepwise Nature of Self-Supervised Learning](https://arxiv.org/abs/2303.15438v1) | 2023-03-28 | 对简化 Barlow Twins 导出模态学习进程，再比较有限网络的分段现象；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件化动力学不推广成普遍学习时间律 |
| [SwiftFormer](https://arxiv.org/abs/2303.15446v1) | 2023-03-28 | 用全局汇聚和加性交互替换成对窗口矩阵，另验端侧时延；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 代价验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从候选-kernel-到带条件的成本模型) |
| [BiasBed v3](https://arxiv.org/abs/2211.13190v3) | 2023-03-28 | 重要修订：拆分同源增强与普通图像评价切片，并报告逐次运行；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [PD-Quant v3](https://arxiv.org/abs/2212.07048v3) | 2023-03-28 | 重要修订：W2A2 的校准规模、DC 边际收益及制备耗时分开；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 校准人口](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替) |
| [Test of Time v2](https://arxiv.org/abs/2301.02074v2) | 2023-03-28 | 重要修订：同 Charades 适配读口新增三个骨干的负面转移边界；不重复评分 | 深入完成 | 仅报告：预训练、编码器和时间输入一起变，没有单因素帧数结论 |
| [Stochastic Interpolants v2](https://arxiv.org/abs/2303.08797v2) | 2023-03-28 | 重要修订：随机桥的单时刻边缘可以接入原输运和扩散方程；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 概率路径](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向)；桥构造特例留报告 |

## 4. 证据与知识整合

作者证据如下。[ChatGLM #241](https://github.com/zai-org/ChatGLM-6B/pull/241)本窗合并 `43b7241` 与上一窗已推的 `c313af` 的 `utils.py` 同字节；只确认主仓默认分支含已有机制。

### [DiffuScene](https://arxiv.org/abs/2303.14207v1)

[#4 v1 §3–4、表 2/3](https://arxiv.org/pdf/2303.14207v1#page=7)：对房间节点的类别、几何、姿态和几何代码整体去噪，再按代码挑库存形状。3D-FRONT 卧室消融有/无几何代码 FID 18.29/18.40、表列 CKL 0.35/0.66，两指标变化不同；补全实验只给三个对象，FID 27.32 对 ATISS 30.54，独立于无条件生成。新增约束是检索库存和布局表征，不是恢复新形状或真实力学，检索与完整采样付费。仅报告。

### [Causality Detection for Efficient Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2303.14227v1)

[#12 v1 §2、图 1b/2b](https://arxiv.org/pdf/2303.14227v1#page=2)：根据局部历史是否帮助预测团队回报重加权各成员的训练反馈，保留独立策略；不是对环境作随机干预。普通协作游戏 Lumberjacks 上，最终团队回报趋近 QMIX，但比 QMIX 慢；只读共享奖励的 IDQL 未到同一水平。因果代理模型和解决同一任务的额外学习均计入，短稿未给可迁移的真实因果、置信界或部署保证。仅报告。

### [VILA](https://arxiv.org/abs/2303.14302v1)

[#42 v1 §3–4、表 2–4](https://arxiv.org/pdf/2303.14302v1#page=7)：一般图文预训练后再学图像评论，以语言锚保持评分语义并学残差排序。在 AVA 冻结图像编码器的同任务消融，完整 rank adapter 的 SRCC .774，去锚 .763、去残差 .766；放开编码器 .780。评论与审美标签的来源、样本语言与作用角色不同；预训练人口不同的对照不能单归因于文字锚，不推人类通用审美。仅报告。

### [Train/Test-Time Adaptation with Retrieval](https://arxiv.org/abs/2303.14333v1)

[#59 v1 §3–4、表 2–4](https://arxiv.org/pdf/2303.14333v1#page=7)：外部库样本与当前目标域邻近才有助修正伪标签、提供对比支持；先区分有目标标注的训练设置和只有无标目标的测试适配。测试 VisDA-C 在 1%/10%/100% 目标数据下 T³AR 70.2/77.5/85.9，表中 100% 的另一基线达到 87.2，检索并非数据充足时单调更好。外部库和索引适配、部署时更新次数是成本；不把离线检索开销忽略成请求级免费。Ch76 已区分资产身份与 query 匹配，结果仅限受测域。

### [ViPFormer](https://arxiv.org/abs/2303.14376v1)

[#83 v1 §III–IV、表 VI/VII](https://arxiv.org/pdf/2303.14376v1#page=6)：跨模态共享预测目标与模态内部对比并存，下游可只读点云。ScanObjectNN 的微调 OA，模态内 87.6、仅跨模态 81.4、两者 89.7；同架构从头是 85.6。跨模态并非单独就强，表示位置、架构规模及预训状态共同影响耗时；不把模型参数差全归到学习目标。Ch23 已覆盖配对/监督粒度和下游读入。

### [Prompt-OVD](https://arxiv.org/abs/2303.14386v1)

[#89 v1 §3–4、表 2–5](https://arxiv.org/pdf/2303.14386v1#page=6)：根据类提示解码，再选择有限 RoI 经 CLIP；OV-DETR 逐步变更 12.28→改为 ViTDet 后 8.75→提示解码 2.89→加入 CLIP 3.03→裁剪 0.58 s，不能把首尾全差归裁剪。§4.1 是单 V100、六 Intel Xeon Gold 5120 CPU、batch 1，预热 5 次后 100 次迭代的平均，不称 100 张互异图或部署 SLA。OV-LVIS 加大融合权重可把新类 box AP 推到 30.5，但总 AP 跌到 14.5；预算与候选人群须一起验。Ch49 按实图与负载计费已覆盖。

### [Masked Diffusion Transformer](https://arxiv.org/abs/2303.14389v1)

[#90 v1 §3–4、表 2/3/5](https://arxiv.org/pdf/2303.14389v1#page=7)：训练让编码段跳过随机遮蔽的 latent，再补齐位置供去噪；不是把该训练遮罩自动复制到推断。ImageNet 256×256 作者跨稿比较 DiT-XL/2 7,000k 步 FID 9.62 对 MDT-XL/2 1,300k 步 9.60；不是同机器测到训练墙钟倍率。MDT-S/2 600k 步，从 30% 遮到 80% 的 FID 50.26→53.73。遮盖率、补齐解码与推断步数各自负责，Ch24 已区分监督粒度和执行网格。

### [IFSeg](https://arxiv.org/abs/2303.14396v1)

[#94 v1 §2.3、表 1/2](https://arxiv.org/pdf/2303.14396v1#page=6)：用类别词 token 在空间栅格中造训练图并复用视觉语言模型的解码器，真实输入仍由视觉编码器产生。COCO Stuff 15 个未见类 mIoU 55.6 对 MaskCLIP 24.8；COCO→ADE20K 的带同预训系统的 † 切片 16.8 对 OFA .5，不能与 COCO 分母合并。免的是任务适配阶段真实图片和掩码，不是上游预训数据、类别词及空间先验。仅报告。

### [Better Aligning Text-to-Image Models with Human Preference](https://arxiv.org/abs/2303.14420v1)

[#110 v1 §3–6、表 1–3](https://arxiv.org/pdf/2303.14420v1#page=6)：让带文本条件的图文评分器学人工选择；受测偏好集里的优选/未选 FID 38.2/37.7 方向不能替代偏好标签。5,000 选择题上分类器命中 43.5%；SD 与 DALL·E 的成对人机一致 HPS 61.5±1.1、CLIP 56.8±1.7，人际 63.5±4.3 是另一参照。不能拿分类题准确率和成对一致率混分母；同一评分器指导生成后也不构成独立人评。Ch66 的评估对象合同已覆盖，限作者采集人群和模型。

### [Task-Attentive Transformer](https://arxiv.org/abs/2303.14423v1)

[#113 v1 §3–4、表 3/图 3](https://arxiv.org/pdf/2303.14423v1#page=7)：新任务增 task-attention/readout，保共享主干，并用小量回放和中间层蒸馏做旧任务约束。表 3 给同一序列早期的通用视觉语言任务切片，首个序列相应旧任务消融 w/o TAB 53.68、w/o 回放 51.87，对完整 66.62；这些括号是当前旧任务准确率，不是遗忘率。回放、既有任务标识、专用支路及各序列分别验收；不读取领域任务材料、不推无标任务切换。仅报告。

### [Active Learning under Mixed Pools](https://arxiv.org/abs/2303.14433v1)

[#119 v1 §3–4、图 4/表 2](https://arxiv.org/pdf/2303.14433v1#page=7)：固定每阶段获得的 ID 标签数，额外付费询问被拒的样本，模拟混合标注池。距离采样+对比预训终点需 27,891 次询问、准确率 66.38；同样对比预训的随机采样为 34,560、68.38。表中 420.17 对 505.41 是累计次数与最终准确率的比，不是下一个百分点所需边际成本。保每类代价和曲线：少询问同时可能降低分数；未披露真实人工用时，不批准任意污染率都应按距离采样。

### [EqSim](https://arxiv.org/abs/2303.14465v1)

[#136 v1 §3–5、表 3–4](https://arxiv.org/pdf/2303.14465v1#page=7)：成对图文做局部变更，以两个方向上相似度差的对应约束训练，再把变化限制在一个可识别语义维度。EQBEN 表内 METER 的 Flickr 微调对照到加 EqSim，总平均 39.02→42.28，而其中有一列 84.46→84.07；并非所有子测都升。同基准分别检验文本选择、图像选择和整组，不称 CLIP 普遍取得人类组合能力。Ch23 已分离全局检索指标与局部读出。

### [Deep Augmentation](https://arxiv.org/abs/2303.14537v1)

[#172 v1 §5–6/Fig.4](https://arxiv.org/pdf/2303.14537v1#page=4)：在选定隐层给半个 batch 加 50% dropout，并比较该支路是否截梯度。图中第 4 层无 stop-gradient 时是较差位置，加 stop 后较好；带旧 SimCLR 权重的支路还比较继续训练的 SimCLR 对照，不能把继续训练的收益全算增强。论文保留输入层增强，非所有层共享优势，也没给新骨干统一最优层；需要层搜索和逐次预训，下游线性读出不认证全部迁移。仅报告。

### [Backward Feature Projection](https://arxiv.org/abs/2303.14595v1)

[#202 v1 §3–4、表 1/2](https://arxiv.org/pdf/2303.14595v1#page=7)：用可学线性映射从新表示预测旧表征，不直接强迫所有方向原地不动。Class-IL Split CIFAR10/回放槽 200，DER++ 65.41±1.60 加 BFP 后 72.21±.22（五次；表 1）；Split-TinyImageNet 槽 4000 三种直接蒸馏/ BFP 读头的表中为 42.40/43.40/42.91，不是每种投影都赢。仍依赖旧特征、回放和任务覆盖，线性可读性不保任意非线性下游。Ch28 已分回放成本和遗忘证书。

### [PDPP](https://arxiv.org/abs/2303.14676v1)

[#242 v1 §3–4、表 2/3](https://arxiv.org/pdf/2303.14676v1#page=7)：投影扩散在给定起止观察与预测任务类别下采样中间步骤，不用每个中间观察作为训练监督。CrossTask 的 OursHow 全链成功率，3/4/6 步分别 37.20/21.48/8.47；更换特征后不能只算步骤扩散改变了多少。全链成功等同每个步骤标签都命中，不是现实操作的可执行性或验证；前置类别头、视频特征及迭代采样仍付费。仅取普通视频任务统计。

### [Instruction Data Scaling](https://arxiv.org/abs/2303.14742v1)

[#272 v1 数据与 Fig.1](https://arxiv.org/pdf/2303.14742v1#page=4)：BELLE 7B 保同一系列底座，比较同管线的 0.2M/0.6M/1M/2M 指令。开放生成类还有局部上升，某些分类/抽取到约 1M 后趋平；数学和代码起点较低，没有按增加样本得到同方向提升。评估答案由模型草稿再经人更正；指令组分、每步更新、评价器和底座能力不是独立扰动。只报告各类不同趋势，不把数量作为质量或规模律。

### [BlackVIP](https://arxiv.org/abs/2303.14773v1)

[#287 v1 §3–4、表 3–5](https://arxiv.org/pdf/2303.14773v1#page=8)：将普通分类的视觉输入变换做成条件适配模块，用预测查询的损失改小模块，目标视觉塔不回传权重梯度。在 ImageNet 作者流程下，ViT-L 黑箱 BlackVIP 峰值 3260 MB/9K 可学参数，输入空间 VP 的同类零阶方案 3369 MB/69K；ViT-B 的 BlackVIP 2428 MB 反高于该零阶 VP 1665 MB。一个查询返回只证明访问接口，不认证低总查询成本、任意 API、数据安全或通用内存优势。仅报告普通分类适配。

### [WinCLIP](https://arxiv.org/abs/2303.14814v1)

[#299 v1 §3–5、表 1/4](https://arxiv.org/pdf/2303.14814v1#page=7)：提示描述正常与异常状态，多尺度窗口负责空间读出；少样本版另外用正常参考做特征距离，不改变 zero-shot 的支持。MVTec-AD 图级零样本 AUROC，普通提示集成 74.1、WinCLIP 91.8；同一方案在 VisA 是 78.1，不等像素 AUROC 或部署固定阈值。比较必须绑定窗数、正常参考数量与指标粒度，多窗口查询非免费。Ch23 已整体与局部读出分验。

### [Finite Discrete Tokens](https://arxiv.org/abs/2303.14865v1)

[#316 v1 §3、表 2–4](https://arxiv.org/pdf/2303.14865v1#page=5)：从图文局部特征选择有限共享语义原型，稀疏加权聚合而不是每块只指定一个永久离散词义。在 15M 设置，DeCLIP→DeCLIP+FDT 的多数据集零样本平均 50.0→53.8，另一骨干 CLIP+FDT 是 45.9，不与前者当同底座比较；分类、检索和 VQA 的分母不同。共享字典及词表容量本身不证明逐原型的人可解释语义，也需词到码计算。Ch23 已按共享词表和消费者接口验收。

### [TransCODE](https://arxiv.org/abs/2303.14882v1)

[#323 v1 §IV–VI、图 5/8–10](https://arxiv.org/pdf/2303.14882v1#page=10)：联合选择模型与加速器候选，训练侧分别裁活化和梯度，在 ELECTOR 中显式算分块、访问和缓冲。同一 SST-2 切片报告阈值 .0001 时约 90% 梯度稀疏和 .4% 准确率下降；权重稀疏固定 50%，不能当成完整运算统一降 90%。图 10 的 A100 BERT-Tiny 训练计时与自建执行器的模拟是不同层证据，不能把模拟加速直接签真实 GPU 吞吐。Ch49 已分代理、内存与执行图。

### [Seer](https://arxiv.org/abs/2303.14897v1)

[#331 v1 §3–4、表 2–4](https://arxiv.org/pdf/2303.14897v1#page=8)：把语言条件对齐到帧序列，再迁移图像扩散做时空预测；时间 attention 的自回归/有向/双向消融 FVD 200.1/222.3/258.2，初始化换随机时 367.9。这是固定短视频协议的序列质量代理，不能作目标状态正确或物理因果，条件分解和每个去噪步都需计费。仅报告，不取视频内容。

### [Lexicon-Enhanced Multilingual Retrieval](https://arxiv.org/abs/2303.14979v1)

[#363 v1 §3–4、§5.3 表 3/4](https://arxiv.org/pdf/2303.14979v1#page=7)：混合词法与零样本稠密检索挖配对，再生成目标语查询扩训练。Mr.TyDi 的 mBERT 消融 MRR@100，完整 49.0，w/o LR 46.9（仍让生成教师使用挖掘数据），w/o LR+ 37.9（两处同时去掉），w/o QG 48.1，全去 36.5。DeepQA 是另一个基线比较，表 3 的 MRR@10 训练集 35.1、测试集 30.3；不与前表换算。挖掘、生成及语言资产均计费，伪标签不是人工相关性。Ch76 已分训练配对、查询表示与索引身份。

### [Query Generator for Cross-Lingual Retrieval](https://arxiv.org/abs/2303.14991v1)

[#364 v1 §3–4、表 4/5](https://arxiv.org/pdf/2303.14991v1#page=8)：以查询生成器提供段落条件下查询得分，选训练样本并对齐同段查询。在 XOR-Retrieve dev 的 R@2kt 完整 61.3，去采样 59.5、去对齐 59.9、去生成 58.8、全去 41.5；R@2kt 是 2k token 预算下的召回，不等 top-2000 文档。仍用分语内容和生成教师，不说无跨语证据依赖，也不混入 20 个未见语种的另一评测。Ch76 的配对与预算边界已覆盖。

### [Curriculum Learning for Compositional VQA](https://arxiv.org/abs/2303.15006v1)

[#371 v1 §5、表 3/4](https://arxiv.org/pdf/2303.15006v1#page=8)：同 GQA 模块 VQA，表 4 随机采样 12×1M 次呈现、至多 12M 个不同样本，准确率 69.4%；课程组合 7×1M、少于 7M 个不同样本，68.1%；全量 9×14M、70.2%。重复呈现、实际独立样本、更新步骤与准确率须单列，不能换算墙钟或声称预算相同。表 3 的两种最佳值分别 11M/12M，作者另称同轮有趋势，但表并未控制热启动、排序与回放的单项作用。不因领域小排除这项可复用的计量反侧，仅报告。

### [ChatGPT Text Annotation](https://arxiv.org/abs/2303.15056v1)

[#389 v1 §2–3、图 1](https://arxiv.org/pdf/2303.15056v1#page=4)：2,382 条既有短文本上，按训练标注员作参考，零样本模型在五类标记中四类超过 MTurk；模型重复标记一致性在作者任务上较高，但同错也能一致。约 .003 美元是作者当时单条模型估算，不含质检、人工升级、API 重试或分布漂移，不能推出全面替代人类和生产总成本。Ch66 已把一致性、正确和审阅对象分开；不引原帖内容。

### [Role-Player Summary Evaluation](https://arxiv.org/abs/2303.15078v1)

[#396 v1 §3–4、表 1](https://arxiv.org/pdf/2303.15078v1#page=6)：为不同评分维度生成角色并聚合判分，另保人工设计角色、仍由 LLM 评分的 MDRPE 对照。与人评的绝对 Pearson 相关在 CNN 上，简单 LLM .58、MDRPE .75、作者方案 .90；XSum 对应 .62/.73/.87。MDRPE 不是人评自身，不把相关当摘要正确率或证明同底座角色相互独立。多提示前向、打包顺序和评分人群仍影响成本与方差。仅报告。

### [Contrastive Learning and Spectral Clustering](https://arxiv.org/abs/2303.15103v1)

[#407 v1 §4–5/7、表 1–2](https://arxiv.org/pdf/2303.15103v1#page=10)：将指定增广形成的配对概率图与高斯 kernel 下的 InfoNCE 目标对应到拉普拉斯项加分区正则；两塔图可非对称，原归纳允许完整样本集条件，不能推任意 mini-batch 或优化轨迹等价。线性读出 400 epoch 的 CIFAR-100：SimCLR 66.23，简单和 kernel 68.62，单 Laplacian 66.06。不是任何 kernel 都升，也不证明任务类别自然等于增强图簇。仅报告这类目标条件。

### [Quadrangle Attention](https://arxiv.org/abs/2303.15105v1)

[#409 v1 §3–4、表 2/3](https://arxiv.org/pdf/2303.15105v1#page=7)：在窗口局部坐标上学习投影，双线性从连续位置取 K/V，和固定窗不是相同访存；越界需要明确处理。ImageNet 同消融默认窗 Top-1 81.2、逐步加变换到完整 82.9，局部移位等已带来差额；给出的额外 FLOPs 是分析口径，不是测到端时延，随机/不规则访存可能抵消收益。Ch14 已将内容连接和实际可执行路径分开。

### [Human-Grounded Attention Evaluation](https://arxiv.org/abs/2303.15190v1)

[#448 v1 §3–4、表 1/2](https://arxiv.org/pdf/2303.15190v1#page=6)：把注意力可视化、LIME、SHAP 和随机提示用于受控人类分类，分读反应时间与准确率。实验 1 的 CLS 注意与随机为 10.52/11.21 秒，实验 2 却 9.13/8.79 秒，不是全场景更快；实验 3 则是 10.85/12.28 秒。人能利用某个显示不证明显示忠实于模型反事实决策，也不替代实际任务证据。Ch66 已把显示条件、人审与模型诊断分责。

### [Maple](https://arxiv.org/abs/2303.15199v1)

[#453 v1 §III–IV、表 I 与资源估算](https://arxiv.org/pdf/2303.15199v1#page=5)：以多个 MAC 读取同一 CSR 行的局部非零组并局部累积，减少在参考设计间搬运；映射是否有足够非零和重叠才决定价值。作者比较 Matraptor 与 ExTensor，分别报约 15%/22% 加速、50%/60% 能耗收益，属所选稀疏数据与 45 nm CACTI/Aladdin 等评估设置，面积是局部估计，不是实硅测速。芯片、精度和模型负载不能跨条件换算；Ch49 已将稀疏分布和能消费的执行结构一起判。

### [Text-to-Image Diffusion Models are Zero-Shot Classifiers](https://arxiv.org/abs/2303.15233v1)

[#472 v1 §3–4、图 3/表 1](https://arxiv.org/pdf/2303.15233v1#page=6)：对同一输入及候选类，用 Imagen 比较共享噪声下的条件去噪误差，逐步裁候选以换成本。CIFAR100 84.3 对 CLIP 68.6，但 ImageNet 62.7 低于表列 CLIP 63.4 和 75.1；后两者是不同 CLIP 工作点。图 3 报每类 diffusion 调用，不能将多次估计等同一次判别前向、精确似然或生产更快。不取医疗测试、图片，不重复另一窗的 Stable Diffusion 家族，仅留作者读口。

### [SEARLE](https://arxiv.org/abs/2303.15247v1)

[#476 v1 §3–5、表 1–3](https://arxiv.org/pdf/2303.15247v1#page=8)：先逐图反演出可进入冻结 CLIP 文字塔的伪词，再蒸馏成直接转换器；编辑词改变的是查询，不是图库。CIRCO 用多真值 mAP，不能和 FashionIQ/CIRR 单目标 Recall 直接比较；作者也明确 SEARLE-XL 参与 CIRCO 的候选准备，不能将同源最高结果当完全独立。FashionIQ 三分组平均 R@10，直接 XL 25.69，逐图优化 27.61；省请求期优化但有精度反侧。Ch23 已分图像身份、修改条件、正负支持。

### [Active Self-Supervised Learning](https://arxiv.org/abs/2303.15256v1)

[#477 v1 §3、图 3–4](https://arxiv.org/pdf/2303.15256v1#page=7)：构造有限关系图，主动询问两个样本是否同类，再用已查询边做 SSL 约束。图 3 是合成同心圆上同 oracle 查询次数的最优线性读出 MSE；图 4 横轴改为已知标签数，比较 SSL 混合图权重，不是另一条同查询预算曲线。请求次数不计实际比较与单标签的人时，也不是 ImageNet 人工 oracle；表 1 的 75.6 为所引既有 NNCLR。仅报告该监督形式。

### [Exploring Continual Learning of Diffusion Models](https://arxiv.org/abs/2303.15342v1)

[#505 v1 §3.2–3.3、图 1/2](https://arxiv.org/pdf/2303.15342v1#page=5)：固定旧任务，分看回放训练片与验证数据在不同加噪时刻的目标。五个后续任务期间，聚合 BPD 不能替代图样质量；同权重回放在时步 50 的旧回放损失下降而旧验证反升，时步 700 却不见相同过拟合且优于直接微调。不能从任一时刻外推整条路径；噪声权重、采样、缓存及旧任务可用性都要计费，留样不证明没有遗忘。Ch28 已分 Replay、持续目标和旧任务验收。

### [EVA-CLIP](https://arxiv.org/abs/2303.15389v1)

[#525 v1 §3–5、表 5/6](https://arxiv.org/pdf/2303.15389v1#page=5)：[窗前已公开仓版](https://api.github.com/repos/baaivision/EVA/contents/EVA-CLIP/README.md?ref=f9ca2c364a7aa5c628e6a966b07a75f73afa88d1)已有 80.4 与权重/训练入口；本窗只收论文新增的成对配方、资源分账。表 6 用 EVA-CLIP-B，16 张 40 GB A100、ZeRO-1、梯度检查点、batch 32k，均处理 40M 样本；无遮无 Flash 为 132 min/33 GB 每卡，只有 Flash 为 76 min/26 GB，只有遮盖 64 min/18 GB，二者 55 min/16 GB。表 5 的激活、初始化/数据人口另行比较；不把模型表的精度字段或任一布局推广到所有计时，不将更少 seen samples 等作全面训练效率。Ch28 已分训练目标和执行预算。

### [DiffStyle](https://arxiv.org/abs/2303.15403v1)

[#529 v1 §3–4、表 1](https://arxiv.org/pdf/2303.15403v1#page=6)：在去噪逆路径的 bottleneck 混合目标风格与源，单独调归一统计和 skip；直接相加/线性/Slerp 的 FID 分别 49.94/36.89/32.09，同表内容 ID .3581/.4040/.4390。重建参照 FID 是 38.71，不表示生成编辑更好就是输入像素更保真；反演和采样须付费，有限人脸域代理也不证语义完全解耦。Ch24 已按内容串扰和参考条件验收。

### [Debiasing Scores and Prompts for Text-to-3D](https://arxiv.org/abs/2303.15413v1)

[#535 v1 §3–4、表 1](https://arxiv.org/pdf/2303.15413v1#page=4)：分别减少 2D 去噪分数与视点提示冲突，保留不改原提示选项。相邻视图 A-LPIPS/VGG 从基线 .2054 到保提示 .1963，再到改提示 .1940；多视图距离下降不量真实几何，允许改词的 .1940 不是同一用户语义约束，且相邻距离可偏好过平滑。只报告此评价边界，不取输出素材、不声称真实 3D。

### [KPEval](https://arxiv.org/abs/2303.15422v1)

[#541 v1 §3–5、图 6/表 2–4](https://arxiv.org/pdf/2303.15422v1#page=8)：以短语嵌入接受语义近似匹配，仍另计内容覆盖、重复和检索用途。表 2 的短语级判断支持语义匹配，但图 6 在 KP20k 与人评的相关上只在 Precision/F1 领先，Recall 恰为精确匹配领先。表 4 参考式排名会偏向数据中出现的短语；两个语料的最高 SemF1 约 .6/.8 是不同分母，不认证绝对正确。Ch66 已将比较对象、子量尺与放行分账。

### [On the Stepwise Nature of Self-Supervised Learning](https://arxiv.org/abs/2303.15438v1)

[#548 v1 §3–5、Eq.17–20/Fig.2](https://arxiv.org/pdf/2303.15438v1#page=6)：在线性无归一化简化目标、从小权重起步且谱有间隙时，不同关联模态按谱增长速度分阶段占据相关矩阵；无限宽近似的 kernel 结果与有限网络曲线分开。图 2 的有限网络是小初始化的定性拟合，不检验所有优化器、部署网络或任务表现的转折点，更不由简化最小化推出普遍收敛律。仅报告约束和可观察的诊断。

### [SwiftFormer](https://arxiv.org/abs/2303.15446v1)

[#554 v1 §3–4、表 1/2](https://arxiv.org/pdf/2303.15446v1#page=6)：汇聚一个全局 query 表示，再以加性和逐位门控与 key 交互，替代成对 QK 矩阵；不是与 softmax 无损等价。作者逐步替换表末项为 1.1 ms/80.9%，上一项为 1.0 ms/79.7%；手机延迟是 iPhone 14/iOS 16 CoreML batch 1，A100 40 GB 是另测吞吐。算术量、编译布局和瓶颈不是同一变量，不向长上下文生成外推。Ch49 已要求按设备、执行图和负载验收。

### [BiasBed v3](https://arxiv.org/abs/2211.13190v3)

[#849 v3 表 2/3、附录 C](https://arxiv.org/pdf/2211.13190v3#page=7)相对 [v2 原表](https://arxiv.org/pdf/2211.13190v2#page=7)，旧版已有 DeepAug 方法主支，新版按 CAE/EDSR 列、训练同源 †、逐次运行与 checkpoint 选择拆清。表 2 的标准 ERM 例如原 ImageNet 73.8±.2、普通 ImageNet-R 22.8±.4，在新增两个增强切片分为 44.4±.3 与 48.3±.5；不同评价人口不能混成“纹理”一分，训练见过的增强域也不能当纯外域。表 3 与附录另保选择口径/逐次分布，不据增强、训练预算联变推单独因果。仅验普通图像评价；Ch66 的比较人口与 checkpoint 身份已覆盖。

### [PD-Quant v3](https://arxiv.org/abs/2212.07048v3)

[#874 v3 表 10/11](https://arxiv.org/pdf/2212.07048v3#page=11)较 [v2](https://arxiv.org/pdf/2212.07048v2)，新增 W2A2 校准样本 256/1024/4096 对照，旧 ViT W4A6 不重报。ResNet-18 的 PD→PD+DC：256 样本 46.76→47.28，4096 样本 55.30→55.33；数据量改变时 DC 边际不恒定。表 10 同型号制备时间，单 RTX A6000 上 QDrop 0.43h、PD .91h、PD+DC 1.11h；不拿这三项作部署内核或请求速度。Ch49 已区分量化校准人口、优化目标与实际运行成本。

### [Test of Time v2](https://arxiv.org/abs/2301.02074v2)

[#898 v2 Appendix Table 6](https://arxiv.org/pdf/2301.02074v2#page=15)相对 [v1](https://arxiv.org/pdf/2301.02074v1)：同 Charades 适配协议的 Atime 补 Frozen 4 帧 53.0、VindLU 8 帧 54.1、CLIP4Clip 12 帧 57.5，对已有 VideoCLIP 32 帧 77.0。冻结域、预训练任务/语料、架构及输入帧数同时改变；只支持同方法不能保证跨骨干同效，不是受控帧数响应、同预算或真实时间推断。旧空间/时间权衡不重报。此评估表独立留报告。

### [Stochastic Interpolants v2](https://arxiv.org/abs/2303.08797v2)

[#978 v2 §4 p.28–30](https://arxiv.org/pdf/2303.08797v2#page=28)对 [v1](https://arxiv.org/pdf/2303.08797v1)：旧稿已有同边缘 ODE/SDE 与桥的优化表述，本窗新增把端点随机化、以桥在每个时刻的条件边缘接入同族输运方程的构造。例如 Brownian bridge 固定两端后，中间的高斯均值由端点插值、方差随时刻消失于端点；做单时刻训练不必生成有时间相关的整条轨迹。但同边缘不代表联合路径同分布；一般桥需要可得条件密度与规则性，任意 h-transform 不提供闭式。不能据此批准有限步离散误差、训练成本或采样速度。Ch24 已分概率路径、速度估计和数值求解。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- OpenAI Research、Anthropic Research、Google Pubs/DeepMind、FAIR、DeepSeek、智谱 Research、ERNIE Blog、MiniMax 缺可核同期日级题录。只在取得相应具名同版作者发布或带可验证日期的完整原件后重开受影响事件；具名出处见[机构原件](../_sources/daily-20230329/DISCOVERY.md#机构原件)。Hunyuan 暂停，依用户明确解除恢复。
- GPT-4 v3 的作者摘要页能定位确版与 Replace，不能确认本窗实质的非操作性评估变化；只按[具名证据条件](../_sources/daily-20230329/DISCOVERY.md#replace-重要性检查停点)重开，不借新版日期覆盖首发。

## 6. 复核

复核者：当前对话主执行（非本日报作者）

结论：通过

[独立整日回执](../_sources/daily-20230329/FINAL_INDEPENDENT.md)复用[前 30 条](../_sources/daily-20230329/ROLLING_EVIDENCE_INDEPENDENT.md)和[后 10 条](../_sources/daily-20230329/TAIL_EVIDENCE_INDEPENDENT.md)，核同期原榜与时间、分层排除和旧工件去重、44 条证据与 Books 处置、四个相邻版差额及 §5 隔离。无 Books 写入，不需写后回执。终态 V3 格式与一致性校验通过，不替代上述语义复核。
