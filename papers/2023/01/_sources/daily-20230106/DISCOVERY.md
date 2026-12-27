# 2023-01-05 发现与排除

[arXiv cs/new 存档](https://web.archive.org/web/20230105012545id_/https://arxiv.org/list/cs/new) 三栏标题 Thu, 5 Jan 23，按北京时间公告日期，非提交日。New #1–146、Cross #147–178、Replacements #179–311 同页到底，编号仅作定位。cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 主类或交叉标签 198 条，按 ID 去重，语言模型与提示、Transformer、预训练、扩散与多模态、具身、优化、模型并行、加速器、量化、剪枝、推理与修订等题名、可用摘要和备注词检产生 41 条线索。补查相关标题的编译、奖励学习、前向训练和生成机制；按贡献读相关题摘，不做宽表逐篇评审。

- #1、13 分别处理 MuJoCo 分布外动作和赛车等模仿学习咨询，#103 是多智能体部分观测控制，未改变语言模型或通用具身基座训练条件；#5 部署观点未给新机制，#47 雷达专用，#84 梯度问题依赖胶囊路由结构，#134 二十问游戏换角色未隔离共享上下文与实际推理贡献。
- #24 的常数奖励反例在[早稿第 5–6 页](https://arxiv.org/pdf/2107.09251v3#page=5)已有，不作为本次新发现；#119 量化近邻搜索的约束调参有选型价值，但 [Google 论文记录](https://research.google/pubs/automating-nearest-neighbor-search-configuration-with-constrained-optimization/) 属 ICLR 2023，[公开讨论期](https://iclr.cc/Conferences/2023/AuthorGuide)截至 2022-11-18；#145 有 [TSAR 2022 原稿](https://aclanthology.org/2022.tsar-1.28/)。
- #184 为两层宽网回归的隐式曲率偏置扩展，未改变主线优化选择；#200、226、239、251、262、266、281、289、293、296 没有发现本次改变主线判断的修订信号；#311 企业游说相关性分类仍不验证实际说服或决策闭环。
- #275 [GEC v2](https://arxiv.org/pdf/2211.01962v2#page=72) 备注 D.4 已指出平方与求和错误，补强引理 D.2 前提。本窗 [v3](https://arxiv.org/pdf/2211.01962v3#page=72) 沿用，附录 E 调整一般在线探索界的证明，不改变已有主线论据。#280 SmoothQuant 比对 [v2](https://arxiv.org/pdf/2211.10438v2#page=7) 与 [v3](https://arxiv.org/pdf/2211.10438v3#page=7) 表 5 讨论：删去笼统无损措辞，BLOOM 与 GLM 的静态量化反例和校准限制已存在，未发现新增量化方法或证据反转。
