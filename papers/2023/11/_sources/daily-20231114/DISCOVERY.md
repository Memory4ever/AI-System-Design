# 2023-11-14 Daily：11-13 当窗发现

- 北京时间 2023-11-13，UTC `[2023-11-12T16:00:00Z,2023-11-13T16:00:00Z)`。检查 2026-12-11T10:49:10+08:00。
- [同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)：美东周日 11-12 20:00 EST 对应 BJT 11-13 09:00，非单篇时刻。[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20231113010000&to=20231113155959&output=json&filter=statuscode%3A200) 有多条 200；[15:06:02Z 原榜](https://web.archive.org/web/20231113150602id_/https://arxiv.org/list/cs/new) HTTP 200、891,435 字节，SHA256 `58b93d650e368434efc90453b07959e6344dd311ee1e549d4ba6aebffc78edfe`，三栏 Mon Nov 13，页尾 457 及 HTML 闭合。New #1–248、Cross #249–286、Replace #287–457。未用 Catchup。
- 12 分类的主题检索式包括基础/语言模型、MoE/Transformer/长上下文、注意力/运行时/GPU、压缩/量化/并行/训练、跨模态视觉语言/扩散/状态、工具/规划/检索/推理。首轮对三栏相关标题检索到 #451，New 具名题摘下列；Cross 与 Replace 的候选只能分别确认其首发或精确版本，不能把榜内旧 ID 重列。

## 首批拟准入

| 榜位/材料 | 约束 → 增量 → 设计判断 |
| --- | --- |
| #17 [Lumos v1](https://arxiv.org/abs/2311.05657v1) | 工具无关子目标与动作层需要不同监督 → 统一注释分别承载规划、grounding 和执行分工 → Ch81 能否让同一训练合同跨任务复用；拟 2+2+2=6，核数据与模型归因。 |
| #25 [Mirasol3B v1](https://arxiv.org/abs/2311.05698v1) | 视频/音频采样密且文本弱对齐 → 按片段包装时序 AV、与文本上下文分路 AR → Ch23 要保存的时间结构与跨模态表示容量；拟 3+2+2=7。11-14 的 [Google Blog](https://research.google/blog/scaling-multimodal-understanding-to-long-videos/) 是相关线索，不用其日期替代 11-13 原榜。 |
| #44 [Adapting Pretrained LMs to New Languages v1](https://arxiv.org/abs/2311.05741v1) | 新语言适配兼遇 token 膨胀与旧能力退化 → 词表扩展配合数据混合对照 → Ch11 判断是否同时更换 tokenizer 与训练输入人口；拟 2+2+2=6。 |
| #46 [Dollar Street CLIP 差异 v1](https://arxiv.org/abs/2311.05746v1) | 总榜掩盖资源/图像分布切片 → 对地理、主题与收入切片报告一致退化方向 → Ch66 重新判断聚合指标与子人群覆盖；拟 2+1+2=5，不从关联认因果。 |
| #54 [ADaPT v1](https://arxiv.org/abs/2311.05772v1) | 先统一拆解或只做下一步均难跟随任务复杂度/执行器能力 → 按执行不能继续而递归拆子任务 → Ch79 比较完整计划、逐步执行与动态递归分支；拟 3+2+2=7，仅限普通基准设计，不展开可用于外部攻击或危险执行的工作流。 |
| #67 [SWIM-IR v1](https://arxiv.org/abs/2311.05800v1) | 多语检索监督稀缺 → 文档摘要先于目标语言提问，生成密集检索训练配对 → Ch76 核合成监督在哪些语言与 cross-lingual 切片能替人工；拟 2+2+2=6。 |
| #77 [AccEPT v1](https://arxiv.org/abs/2311.05827v1) | 异构边缘设备的分段与链路代价会同时失配 → 逐层时延估测和数据传输压缩分别改善 cut 与 communication → Ch38 核 pipeline 设计；拟 2+2+2=6，不将小设备的局部收益写成 LLM 集群结果。 |
| #118 [Fake Alignment v1](https://arxiv.org/abs/2311.05915v1) | 单一安全问答形式难识别评估口径偏差 → 同一输入族比较多选与开放问答得分一致性 → Ch66 防御性校准；拟 2+2+2=6，不收规避方式、具体攻击样例或启用参数。 |
| #126 [The Shape of Learning v1](https://arxiv.org/abs/2311.05928v1) | 单层或终点有效维度掩盖模型族/训练阶段差异 → 观察 encoder/decoder 中 anisotropy 形态与训练期维度变化 → Ch5 评价几何指标的层与时间绑定；拟 2+1+2=5，须核估计器和反例。 |
| #148 [Vision Big Bird v1](https://arxiv.org/abs/2311.05988v1) | 高分辨率密集注意力成本 → 不同头各消费局部、随机采样与池化全局视野 → Ch14 判断混合路由和全局信息保留的条件；拟 2+1+2=5，理论与部署分别核。 |
| #150 [JARVIS-1 v1](https://arxiv.org/abs/2311.05997v1) | 多模态规划经验会随环境执行变化 → 检索先验/实际经历供计划，再交目标条件控制器 → Ch77 判断外置经验如何进入下一次计划；拟 2+2+2=6，只取模拟环境和可靠性边界。 |
| #209 [LoGiPT v1](https://arxiv.org/abs/2311.06158v1) | 解析错的符号表达会被外部 solver 拒绝 → 让模型学习演绎步骤与语法本身 → Ch79 比较模拟 solver 与外部可验执行；拟 2+1+2=5，不把预测轨迹当形式正确。 |
| #241 [Data Contamination Quiz v1](https://arxiv.org/abs/2311.06233v1) | 黑盒训练集不透明 → 用改写控制后的识别偏好作污染筛查信号 → Ch66 区分检测信号与泄漏证明；拟 2+2+2=6，需排原文自然度/偏好混杂。 |
| 表外 [NVIDIA HGX H200](https://nvidianews.nvidia.com/news/nvidia-supercharges-hopper-the-worlds-leading-ai-computing-platform) | 搬运/容量决定可行 batch → 扩大 HBM 并改变容量与带宽上限 → Ch54 比较同芯片架构代际下的驻留边界；拟 2+2+2=6，发布于 SC23，官文 06:00 PT 专场对应 22:00 BJT。另有 [TensorRT-LLM 官方附表](https://nvidia.github.io/TensorRT-LLM/blogs/H200launch.html)，不能把不同 batch 的结果视为同条件加速。 |

代表排除：#85 [Tamil-Llama](https://arxiv.org/abs/2311.05845v1) 完整摘要显示词表扩展、LoRA、既有指令翻译加本地语评价，暂未见脱离该语言场景的新边界。#111 [Non-Specialist LLM Baselines](https://arxiv.org/abs/2311.05903v1) 是一批有用的默认设置对照，但 100 道近期事件问答不能区分新鲜证据权限与方法因果，未见足以修改主线的新机制。#157 医疗模型只读身份/范围，不进入正文；#168 从标题识别为可促成隐私侵害的攻击研究，不纳入、不取可操作内容。 [Meta Mechanic](https://ai.meta.com/research/publications/mechanic-a-learning-rate-tuner/) 11-13 是目录日期，同作者同核心 [arXiv v2](https://arxiv.org/abs/2306.00144v2) 6 月稿早已出现，暂不作新首发；查 Meta 指向版本是否给与本窗相关的关键增量。其他实际命中不在首批闭合。

**恢复点：** 非作者先校准以上 14 项、代表排除与时窗。作者按 #249/#287 开始 Cross/Replace 具名分类与当窗精确版本对照（特别 #360/364/435/440/447）；回到首批其他主题边缘题摘、机构入口与有界日期补检。不要把未审替换记成无实质变化，也不要把 #16/#244 等安全材料提炼成可操作内容。

## 第二批与可恢复停点

- Cross #249–286 主题标题补检。#252 [EControl v1](https://arxiv.org/html/2311.05645v1) 读整摘及 §2.2/Table 1：有偏压缩误差回灌的增益在异质数据下影响稳定性；调 feedback 强度改变可证的收敛条件，且不依赖另一路无偏压缩。拟 `2+2+3=7`，TRAIN-DISTRIBUTED-TRAINING Ch36；数值实验不代实际分布式吞吐。此项跨列自 stat.ML，但 [DataCite 精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2311.05645) 同一 v1：Submitted 11-06T10:00:13Z，Updated 11-13T01:00:21Z，registered 11-13T02:03:15.000Z，findable；与本批跨列互证，registered 不是实际发布时间。独立核 stat.ML 新榜或精确版本元数据，尤其须确认未更早公开正文，不单用提交日推断。
- #310 [ASIF v3](https://arxiv.org/html/2210.01738v3) 对 [v2](https://arxiv.org/html/2210.01738v2)：v2 已有用配对数据连接冻结单模态表示的主机制，是旧贡献；v3 App B 给 EuroSAT 域外支持例。DINO ASIF 的本任务零样本 29.4%；添 100 配对后在剩 26,900 图像测得 82.5±2.8%，5 次 SD。后者是标签模板构 caption 的少样本支持扩张，非零样本，CLIP 私有训练集未核，不能主张基础方法更优或所有域同样收益。拟纳入仅此新证据，不重复评分；Ch23 核 support-set 与训练权重分离的已有论点。
- #364 [预条件 ICL v2](https://arxiv.org/html/2306.00297v2) 对 [v1](https://arxiv.org/html/2306.00297v1)：旧稿 §4–6 已有单/多层线性设置，不重报。v2 Table 1、§6 Theorem 5、App A.4 给出单层 ReLU attention 的全局极小解构造；适用 (x,w_\star) 均各向同性 Gaussian、相应参数块约束和 in-context 平方损失，不是 softmax、实际语言或所有多层临界点理论。拟纳入修订，不重复评分；待定核 v1 附录的同命题反证、v2 精确证明边界及 Ch8/Ch74 唯一 owner。
- #360 [Zero-TPrune v2](https://arxiv.org/html/2305.17328v2) 的 Table 2 与 App H/I 是应查的质效比较，但父稿 HTML 不可达；恢复 [v1 PDF](https://arxiv.org/pdf/2305.17328v1) 的对应段和表后才判断是新 throughput/crossover 证据还是原结论。#431/435/440/447 的精确版本分别为 v2→v3 / v1→v2 / v2→v3 / v1→v2，仍待读差分。直接 PDF 尝试有 HTTP 200 但超时截断；不将其当原件，也不放弃可用 exact HTML/PDF Web 读法。
- 原榜题摘补检：#16 仅非操作性判断综述无待纳入的实验新证据；#27 FMViT 有设备/延迟差异，待辨是可泛化的部署路径还是专用图像骨干；#32 Avalon 20 场有标注对话，待辨加入公开游戏状态是否有同协议反证；#53 仍是视觉 dense prediction 任务统一，暂未见基础系统增量；#82 6G 概念层，没有可验证的 LLM 执行接口；#97 多 DNN 量化需定点读评价，不能靠短摘要排除；#123 关系抽取应用、未见生成解释的证据权限突破；#141 AI for Science 不开原件细节；#244 安全高信号排除，仅留受控评估类别；#249 表格 MDP 理论非本窗 LLM 对齐证据；#281 泛表示理论题摘需确认浅 ReLU 的贡献是否与 Ch5 一般学习假设实质相交。
- 官方入口恢复与停止点见 [INSTITUTIONS.md](INSTITUTIONS.md)。NVIDIA H200 附表初版是同期 SC23 家族支持，不把后续 MLPerf 另测模式加入本窗。

## 本次复查停点

- 原榜标题补检越过原停点 #451 到 #457。围绕主线复查精确题摘与必要段落。#27 [FMViT](https://arxiv.org/html/2311.05707v1) 的 Table 5 消融中，高低频融合提高分类，但实际 runtime 成本并未在该消融匹配，替换轻量注意力还降低分类；主报比较特定图像骨干和完整组件组合，不采可迁移 runtime 机制。#32 [Avalon](https://arxiv.org/html/2311.05720v1) §5 评测仅 6 场、另 14 场训练，状态/对话、上下文与角色的反证有用但不能从游戏、长度、规则熟悉度的共变确定新的上下文机制。#97 [MediaPipe 量化](https://arxiv.org/pdf/2311.05870v1) §2/3 由每组件精度与时延阈值解离散选择，Table 1 未给匹配的全 pipeline 基线行，12× 不足以证明协调式量化的净收益，也未建立组件错误如何在级联传播。#23 [Forward Forward 稀疏](https://arxiv.org/abs/2311.05667v1) 是单样本激活性质与局部 goodness 训练的界，MNIST 验证不等 LLM 的稀疏执行接口；保留为基本学习理论边缘，非候选。#38 日志防御应用无 LLM 系统增量，仅身份与防御范围，不取攻击内容。
- 替换读法：精确 arXiv HTML 两版完整闭合；静态提取正文文本/数学文本，忽略脚本、CSS、SVG、空白，差异定点回看方法/表/附录，不把转换 diff 当 PDF 像素比对。#431 [InfoEntropy v2](https://arxiv.org/html/2310.19531v2)→[v3](https://arxiv.org/html/2310.19531v3)、#440 [FlashDecoding++ v2](https://arxiv.org/html/2311.01282v2)→[v3](https://arxiv.org/html/2311.01282v3)、#447 [mPLUG-Owl2 v1](https://arxiv.org/html/2311.04257v1)→[v2](https://arxiv.org/html/2311.04257v2) 三组正文文本对比仅版签变化；无新机制、限制或实验修订信号，不重复旧贡献。#350 [Visual CoT v1](https://arxiv.org/html/2305.02317v1)→[v2](https://arxiv.org/html/2305.02317v2) 只新增致谢/声明；#363 [Dynamic Sparsity v1](https://arxiv.org/html/2305.19454v1)→[v2](https://arxiv.org/html/2305.19454v2) 文字、标点/致谢微修。#414 [BrainTeaser v2](https://arxiv.org/html/2310.05057v2)→[v3](https://arxiv.org/html/2310.05057v3) 重命名原有的重构与两种口径、移动误差分析并补注释/代码链接和标注者信息；不将改名当成新测试或模型安全指标。
- 新修订据 §4：#339 引入直接两两评分，#360 引入均匀初始化消融且缩小模型反证在旧稿已见，#361 有固定 ED-LoRA 后融合对照及反侧，#435 补第二数据域；连同 #310、#364 共六家。#302 [LNSR v1](https://arxiv.org/html/2206.05658v1)→[v2](https://arxiv.org/html/2206.05658v2) 的 III-F 分开核噪声生成量级与统一基线，IV-B 新增 CWGNC 对照；只计子操作的推算不实测全网训练，新增结果对旧主张不形成可迁移的机制或显著边界。#365 [M3Exam v1](https://arxiv.org/html/2306.05179v1)→[v2](https://arxiv.org/html/2306.05179v2) 的 §4.4/Fig. 5 是四语 ChatGPT 学科切片，数学多较弱未控制各学科题型/难度，分类增加不构成新设计，数据说明不当新数据。
- #252 EControl 的主分类是 math.OC（前记 stat.ML 是并列分类，不是主分类）。[math 总原榜 15:24:40Z](https://web.archive.org/web/20231113152440id_/https://arxiv.org/list/math/new) HTTP 200、373,934 字节、SHA256 `6c5d795d9bc94654ecd6f463499e34b453406ba297880228069d3b5304cf1328`，当窗 New #6，13:54:09Z 同哈希。[同期 abs](https://web.archive.org/web/20231113014118id_/https://arxiv.org/abs/2311.05645) 亦有同 ID 原件；前一周 math 总榜定点 11-06 至 11-10 分别 15:54:23/15:40:21/14:43:40/15:04:04/15:46:45Z，均闭合且未见该 ID。故采用直接公告日，不把早提交或 DOI 登记当实际时钟。证据从 §6 Theorem 2 / App B.1/C、§7.3 起按正文续核。
- #281 [Minimum norm interpolation v1](https://arxiv.org/html/2311.06138v1) 的完整摘要在 cs Cross，主分类 [stat 总原榜 15:24:33Z](https://web.archive.org/web/20231113152433id_/https://arxiv.org/list/stat/new) HTTP 200、119,412 字节、SHA256 `1745efa167376264fce50371b551e3b378490f0ae94e9fac1ad448a6cb4168b5`，当窗 New #15。题摘约束：观察支持不能决定区间外延拓，ERM 受显式正则后可在规定缩放极限内得到最小半范数解，再比较没有显式正则的有限实验；影响到优化器隐式行为的结论资格。核 exact §2 Eq. 1 / Theorem 2.1 / App E 与 §5 反例，拟 2+1+2=5，只报告。
- 恢复非作者审阅：按正文 22 项＋§2 来源切片＋上述具名排除，优先首发归属、#360 新消融与旧反证的区分、#302/#365 判断、安全排除、以及 Ch23/36 是否确有必要整合。不要为查这些 ID 重跑其它日报。
