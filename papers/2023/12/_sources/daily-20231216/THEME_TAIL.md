# 2023-12-16：限定主题的后到补筛

作者工作记录，非日签。北京时间 12-15，UTC `[2023-12-14 16:00, 2023-12-15 16:00)`；[早榜](https://web.archive.org/web/20231215060316id_/https://arxiv.org/list/cs/new) 与 [右缘](https://web.archive.org/web/20231215154721id_/https://arxiv.org/list/cs/new) 的 Fri 15 Dec 403 New/52 Cross/253 Replace 已独立复对。由语言模型/表格问答/检索和系统误差、训练预算/量化/网络/并行、注意力/长序列、Agent 和动作反馈、视觉/音频/3D/时序生成与编辑的同义标题补回题摘；对约定的 12 个 cs 类用标题、主/交叉分类及候选语义共同限定。列表到末不等逐篇阅读全文。BiPFT/VTG 等已判的候选沿用原回执；下面只送剩下可改变判断的具名线索。

| New | 待独立首批校准：拟审的设计约束 |
| --- | --- |
| N75 [Efficient-NeRF2NeRF](https://arxiv.org/abs/2312.08563v1) / N77 [NViST](https://arxiv.org/abs/2312.08568v1) | 两个家族。前者将多视角一致移入生成过程而非事后多轮全景反复改，核同编辑条件、迭代账和质量反侧，勿直接采 `10×`；后者以 feed-forward 单图译成辐射场，对训练域、内外参和一次前向与每视角渲染分账。各自只在 Ch23 几何表示/Ch24 生成现有约束内判断。 |
| N98 [Factorization Vision Transformer](https://arxiv.org/abs/2312.08614v1) | 局部聚合再把远距支持补回，与纯窗口和全读矩阵是不同读图；核特征宽度/输入分辨率/窗口大小固定的算量及任务反侧，视觉空间线性不推语言因果。 |
| N135 [TigerBot](https://arxiv.org/abs/2312.08688v1) | 先查 Hugging Face/GitHub 和早作者发布，系列整体不按 “we release” 重计；只在 exact v1 有更早材料未披露的、明确对照的中英文数据/训练配方/容量条件时窄收，非将榜单差归单一改动。 |
| N167 [GOEnFusion](https://arxiv.org/abs/2312.08744v1) | 将视图映射到选定 3D 表示并训练先验，部分自编码器和真实生成两个检验；核零/单/多视角、与逐视图 autoregressive diffusion 的成本反侧，不从场景 proxy 认可 3D 真值。 |
| N221 [Semantic-Driven Initial Image Construction](https://arxiv.org/abs/2312.08872v1) / N222 [Diffusion Cocktail](https://arxiv.org/abs/2312.08873v1) | 前者调整初始随机量及已有 seed 的筛选/准备，后者跨两个已训去噪器传递控制而非重新训练或直接混权重。各自核质量、准备/多模型计算及失败，尤其是否有隔离初始条件或不同模型的有效对照。 |
| N236 [SpeedUpNet](https://arxiv.org/abs/2312.08887v1) / N371 [共享 encoder 的多阶段多 decoder](https://arxiv.org/abs/2312.09181v1) | 前者是可移植的 CFG 蒸馏模块，核新微调模型何时仍需原分支及额外训练/净费用；后者有共享编码器与时段专用解码器的训练干扰、计算和驻留折中。两种不同家族，不以论文声称统一加速作实测结论。 |
| N300 [Style Injection](https://arxiv.org/abs/2312.09008v1) / N403 [LIME](https://arxiv.org/abs/2312.09256v1) | 前者固定内容查询、替换风格内容的注意力，后者估计局部区域再限制无关注意力。不因“免训练”忽略反演、匹配和采样成本；看风格/保结构与编辑/保非目标两类反侧，不误判为同一篇。 |
| N316 [TAP4LLM](https://arxiv.org/abs/2312.09039v1) | 采样、补数据和序列打包是三个预算/错误入口；核表行/列采样、上下文容量与独立任务消融，不能用更长提示把漏掉原行变成已恢复证据。Ch76。 |
| N326 [Auto-Prox](https://arxiv.org/abs/2312.09059v1) | 代理本身由带训练结果的 ViT 架构数据搜索，单个候选免训不等代理开发免费；只看训练预算、排名质量与架构或数据分布复验条件。 |
| N359 [Triplane Meets Gaussian Splatting](https://arxiv.org/abs/2312.09147v1) / N399 [Single Mesh Diffusion](https://arxiv.org/abs/2312.09250v1) | 前者把点表示和三平面分别解码再查高斯特征，后者把三维纹理扩散放在已有网格内在字段表示中。核训练域和同任务测量，不能把已给网格的局部纹理生成为一般单图几何重建。 |
| N374 [Fast Sampling via De-randomization](https://arxiv.org/abs/2312.09193v1) | 区分离散演化的确定路径、神经网络求值次数及换为 continuous-time 的另一协议；核样本质量、机器翻译/生成分账及 ref 预算，不由调用数换算端到端。 |
| N391 [Auto MC-Reward](https://arxiv.org/abs/2312.09238v1) | 只考虑游戏环境内代理评分的生成、复核、真任务成功三条证据是否分离；不转录执行代码、开放端点、工具操作或把有限模拟评价当真实安全。 |

待处理题名不归零。已有代表排除：N4 医疗推荐、N40 病理分类、N88 营养评估；N191 领域问答，N210 水面感知，N310 场景识别量化；X413 息肉分割、X425 声场重建、X429 光声成像属于专用测量。N39 仅核正常静态告警人工复核和基准分母，不转录漏洞路径、样例、攻击流程或给复现；仅当与本项目可信证据门有区别才再读。N257 的数学工具角色不单独准入，必须给控制预算和通用 agent 职责的较稳定对照；N396 的车辆任务只在有独立的模型/规划契约、而非闭环仿真总分时才窄取。另复看 R514/536/600/667/680/693/701 的既有差分，不把剩余 253 作为全逐版待办；筛到具名增量才比父子确版。

## 早期仓与同名工程入口

- **N135 TigerBot：** 窗前 GitHub 确版 `13879bd25aba0054b43463f31f79e7cbd276f047` 之[中](https://raw.githubusercontent.com/TigerResearch/TigerBot/13879bd25aba0054b43463f31f79e7cbd276f047/README.md)/[英](https://raw.githubusercontent.com/TigerResearch/TigerBot/13879bd25aba0054b43463f31f79e7cbd276f047/README_en.md)均可读，作者 12-08 发布行已有 500B、4k 训练长度与外推说法、TP/PP、分组 SFT、拒绝采样和 DPO；[官方 HF 13B chat](https://huggingface.co/api/models/TigerResearch/tigerbot-13b-chat-v5-4k) 元数据 12-13、[70B base v2](https://huggingface.co/api/models/TigerResearch/tigerbot-70b-base-v2) 元数据 11-17，[180B chat v2](https://huggingface.co/api/models/TigerResearch/tigerbot-180b-chat-v2) 为 12-01。作者发布条目、工件身份和仓提交时间不混；报告只待验是否有新配方证据/严格反侧，不把当窗论文称模型初发，当前 README 的 12-29 回顾也不是初发秒。
- **N316 TAP4LLM：** [Microsoft TableProvider 固定树 `c80bd1881`](https://api.github.com/repos/microsoft/TableProvider/git/trees/c80bd1881f5e0005b66148c044a090ea95a4ccde?recursive=1) 的 12-13 commit 当时只见模板 README 及五份常规项目文件，未见三段技术或代码。现有 [Microsoft EMNLP 正文](https://www.microsoft.com/en-us/research/wp-content/uploads/2024/11/emnlp24-TableProvider.pdf)是后版勿倒填。现只说明该窗前固定树不是同核心公开证据，不把仓创建/首次提交当公开日期。

## 三个锚点与一条防御范围判定

- **N135 拟代表排除，不把文告当新模型。** [确版 v1 §§2.1–2.2](https://arxiv.org/html/2312.08688v1#S2) 比早仓更细：T2 清洗后明细为 470.12B，约 500B 含后加 5%；同样本分组 SFT 以 mask 隔离样本，已有早仓的分组名称不单独计。正文给出组装吞吐范围，但缺等长人口、硬件细节与受控的预算和质量表；中文增益也混用底座、分词、数据组成、适配，不能归单个因果。RoPE 请求长度计算在作者窗前长上下文记录已提及。以待独立复核的文档/尺度边界处理，不取 5–10× 或模型升版。
- **N257 MathAgent 拟窄入标准审阅。** [确版 v1 §3.1–3.3/T2–4](https://arxiv.org/pdf/2312.08926v1#page=6) 已有明确的角色去除反证：100 个 miniF2F 样本的 H 组 71，去 observation 47、去 verification 56，各行不能混作主表 66.2；M 在 Algebra/PreAlgebra 的分项还会输直接 GPT-4。属于有限数学任务上的任务拆分与验证设计，不采专门数学成果；同 GPT-4 并不等调用数、搜索预算相同，自查不等独立证明。只报告 Ch81，待独立校准。
- **N396 DriveMLM 拟窄入标准审阅。** [确版 §3/§4.3/T4](https://arxiv.org/html/2312.09245v1#S4.SS3) 明确 MLLM 只提供给传统运动规划的有限行为状态，不由自然语言直接控制。CARLA Town05 Long 的 Apollo/DriveMLM DS 71.4/76.1、RC 92.2/98.1，而 IS .80/.78，不能用综合分遮盖违规代理反侧；开环 few-shot 比较、模拟闭环与执行解释不能相互验真。只取约束接口和仿真反侧，不采高风险操作或部署指引、真实驾驶或安全认可。待独立校准。
- **N39 E&V 防御范围排除。** [确版 §§6–7](https://arxiv.org/html/2312.08477v1#S6) 只确认报告的结果对象是具名崩溃归因任务、token 统计与人工给出的规格。未证明对一般程序或模型输出有独立正确性检查，不能将同一模型内的纠错与可信静态 oracle 合并。本日只记该限制，不保个案、执行方法、路径或复现。

**N391 作者确认可独立窄判。** [确版 §4/T2–3](https://arxiv.org/html/2312.09238v1#S4) 表 2 获得金刚石与表 3 找到矿石不是同任务；表 3 比较只生成代理、复核和反馈时，成功 .5/35.1/40.5/43.1/45.2 随设置变化，但稀疏基线低死亡率是探索少；不是安全表现越高。前置模仿与专家数据、代理复核、轨迹模型调用及策略学习均另计；[Eureka](https://arxiv.org/abs/2310.12931v1) 已展示语言模型赋分，不重计大思路，仅取独立复核角色与任务结果的分账。拟 6，仅报告，限 Minecraft，禁止从本文抽取外部目标操作或执行路线。

**时钟再核。** 除实榜外，实取一次 [DataCite 精确 BJT 窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-12-14T16%3A00%3A00Z+TO+2023-12-15T15%3A59%3A59.999Z%5D+AND+doi%3A10.48550%2Farxiv.2312.%2A&page%5Bsize%5D=1000&fields%5Bdois%5D=titles%2Csubjects%2Cdates%2Cregistered%2Cstate) HTTP 200，单页共 883，最早/晚登记 12-15 02:19:48/02:42:13Z；早一笔 UTC 单日 883 数相同不是同一查询。后到拟审 N75/N77/N167 登记 02:24:34/02:24:41/02:29:04Z，N221/N222/N300 为 02:32:15/02:32:16/02:35:49Z，N359/N391/N399/N403 为 02:39:33/02:41:47/02:42:05/02:42:13Z；N257/N396 02:33:37/02:41:57Z。只是定向佐证，仍以真实 New 榜及早载体去重，不把登记作首公开秒，不给 Replace 当日时钟。

## 图像生成和重建定点对照

以下是作者定点取得确版后的待独立校准边界；不包含已由主对话分配的 N75/N77/N167，不因同为 diffusion 就合并报告或共享修改。

- **N221** [v1 §§3–4/T1/App.6.1](https://arxiv.org/html/2312.08872v1#S4)：控制在初始化，去噪器不再改，输入候选库相当于前置费用而非无代价。COCO 的 6,000 份输入各只有一或两个标注目标；SD/Ours 的布局 IoU .19/.26、FID 20.8/24.6，两尺度方向反向。App.6.1 的共享候选库约三小时/V100，不把被选出的输出响应当任意多物体、全分布或线上加速。拟 6，仅报告 Ch24。
- **N222** [v1 §4.1/T1](https://arxiv.org/html/2312.08873v1#S4.SS1)：风格从一个已训练目标模型而非一张参考图来，控制在推理中而非合并权重。五个手选微调模型、90 个提示、20 种有向组合；固定第一组系数开关闭 injection 时，DINO 距离 .0849→.0425、目标 FID 173.98→196.41，结构代理变好不等迁移目标分布更近。训练-free 保反演/模型双路径、样本筛选、所测 Stable Diffusion 族；定性基线不当同预算量化。拟 6，仅报告 Ch24。
- **N300** [v1 §5/T2–3](https://arxiv.org/html/2312.09008v1#S5)：一张内容图和一张风格图，固定内容查询与参考键值读出，初始 latent 的色调又是独立干预。800 组合、SD1.4 的 T3 去掉初始 AdaIN 时 FID 18.13→20.05、LPIPS .505→.390，内容和风格取舍反向；T2 单 TITAN RTX 的 12.4 秒包括 8.2 秒反演与 4.2 秒采样，不与非 diffusion 族或服务时延混。拟 6，仅报告 Ch24。
- **N359** [v1 §§4.3–4.5/T1–4](https://arxiv.org/html/2312.09147v1#S4.SS3)：点位置与三平面特征职责分开，前者几何定位、后者供 Gaussian 的局部外观读取。GSO 的 T4 全局条件/投影条件的 CD（×10^-3）22.22/21.04，但体素 IoU 同为 .401；T1 的重建与 T2 新视图的单视图渲染时钟不能合并。没有同分布长期可靠性，训练域、点云、投影与后处理均另计。拟 6，仅报告 Ch23。
- **N399** [v1 §§5–7/T1–2](https://arxiv.org/html/2312.09250v1#S6)：对已给网格用切向量场表示纹理，扩散只改纹理而非生成对象的形状。T1 同 30k 顶点 FL-VAE/重心版本 PSNR 22.38/21.33，是纹理重建而非生成多样性；T2 讨论 Sin3DM 同时改变几何会抬动多样性度量。等距结构有条件，不会保证壳表方向保存（§7 反例）。OpenImagesV4 预训练与每网格扩散训练、反复三角化均计成本。拟 6，仅报告 Ch24。
- **N403** [v1 §§4–5/T1/Fig.6](https://arxiv.org/html/2312.09256v1#S5)：用特征估计局部区域后约束注意力，不必从人工提供掩码开始。MagicBrush 的 HIVE 未微调单轮 L1 为 .109→.051，多轮另列 .152→.080；各实验的 mask/标注用途不同，Fig.6 仍可能受基础模型耦合改到颜色和物体，不能授非目标完全不动。多阶段各计去噪及区域估计成本，拟 6，仅报告 Ch24。
