# 2023-11-15 Daily：11-14 当窗发现

- 北京时间 2023-11-14，UTC `[2023-11-13T16:00:00Z, 2023-11-14T16:00:00Z)`。检查 2026-12-11T10:56:37+08:00。
- [同期日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 周一 11-13 20:00 EST 对应 11-14 09:00 BJT。[Availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20231114150000) 返回 [15:04:52Z 原榜](https://web.archive.org/web/20231114150452id_/https://arxiv.org/list/cs/new)。HTTP 200、1,932,084 字节，SHA256 `ff18dc933a333c8672d53741ecb4ac0ac2e094287c6dbf430f13be9eac4875eb`。三栏均 Tue Nov 14，已核页尾 1–987、#987 与 HTML 闭合。New #1–547、Cross #548–634、Replace #635–987。时钟与榜头确定日期，不给单篇臆造时刻。
- 在 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 入口，以长上下文/注意力/表示、模型授权与评价、量化/部署/GPU/并行、预训练/蒸馏/持续学习、视觉语言/音频/扩散、工具检索/代理为主线。已做 New #1–547 有界标题查漏，以下为实读完整题摘的首批，不把整榜当作逐项审核队列；Cross/Replace 尚待主题筛检，不使用 Catchup。

## 首批拟准入

| 原榜 | 约束 → 增量 → 设计选择 |
| --- | --- |
| #26 [PCR / QDiffBench](https://arxiv.org/abs/2311.06322v1) | 一次性量化校准不反映迭代误差 → progressive calibration、激活松弛与跨域评估 → Ch49 确定采样时序和校准域；拟 3+2+2=7，拆分作者的消融、校准成本及实际运行速度。 |
| #138 [CREA-ICL](https://arxiv.org/abs/2311.06595v1) | 低资源语言缺相似示例 → 跨语种检索高资源示例，分类稳定改善而生成困难 → Ch74 判断何时可跨语种搬示例；拟 2+1+2=5，分开语言能力与检索增益。 |
| #161 [In-context Vectors](https://arxiv.org/abs/2311.06668v1) | 示范占据 prompt token → 离线提取 activation 方向并以受限推理干预取代拼接 → Ch74/Ch75 核仅普通风格/格式的对应边界，拟 3+2+2=7；不取绕过安全或有害目标 steering 的细节。 |
| #174 [Trusted Source Alignment](https://arxiv.org/abs/2311.06697v1) | 对矛盾事实的普通正确率隐藏来源选择 → FactCheckQA 区分来源可信对齐、提示偏差与抽取判定 → Ch66 核评价协议；拟 2+2+2=6，PaLM-2 分层不变成普遍事实真值。 |
| #200 [General-Purpose Speech Abilities](https://arxiv.org/abs/2311.06753v1) | ASR 串接 LLM 的中间文本丢失某些输入支持 → 增设端到端语音输入与跨轮混合模态消费 → Ch23 核无人工严配数据的实际来源及级联对照；拟 2+2+2=6。 |
| #223 [MetaMix](https://arxiv.org/abs/2311.06798v1) | 不同位宽路径的激活漂移影响搜索 → 位宽选择的权重阶段与固定权重阶段交替 → Ch49 核搜索成本与真实执行而非算量；拟 2+1+2=5，只限原视觉骨干。 |
| #319 [ViLMA](https://arxiv.org/abs/2311.07022v1) | 视频任务总分未必依赖时间 → 反事实与能力先验测试分开，并对照静态图像模型 → Ch66 重新判定 temporal grounding；拟 2+2+2=6。 |
| #323 [ExpNote](https://arxiv.org/abs/2311.07032v1) | 黑盒不能改权重且单轮指令薄弱 → 离线从训练轨迹反思成文字经验、测试检索 → Ch77 判何时复用经验比重放原轨迹更合适；拟 2+2+2=6，需核任务划分和全部额外调用。 |
| #332 [Capacity Gap in Distilling Language Models](https://arxiv.org/abs/2311.07052v1) | 教师更大可能反而难蒸馏且更贵 → 比较跨学生规模/架构的有限最优比例 → Ch28 核教师选择是否优于只比教师质量；拟 3+2+2=7，不照字面宣布普遍定律。 |
| #355 [Fovea Transformer](https://arxiv.org/abs/2311.07102v1) | 平坦 local/global 切换缺中间分辨率 → 远距读树上的粗表示、近距读细粒 token → Ch22 分开表示损失和注意力节省；拟 2+2+3=7，保第三任务反侧。 |
| #400 [ElasticLM](https://arxiv.org/abs/2311.07204v1) | 静态蒸馏模型不能适应负载突变 → 同模型不同 compute axes 加按负载调度 → Ch56 核质量—时延曲线与队列反作用；拟 3+2+2=7，不用模拟代线上服务。 |
| #413 [IndexMAC](https://arxiv.org/abs/2311.07241v1) | 结构稀疏索引仍需搬移/读取非零数据 → 在向量执行内引入间接寄存器读并累加 → Ch49/Ch54 核索引搬移的层次和面积/带宽，拟 2+2+2=6，仅 CNN workload 实测/仿真口径。 |
| #453 [Volcano](https://arxiv.org/abs/2311.07362v1) | 一次图像问答写出的错误难核 → 先产生据图反馈、后改写初答 → Ch80 核多次推理是否可靠，不以自述代独立像素证据；拟 2+2+2=6。 |
| #458 [LM-Polygraph](https://arxiv.org/abs/2311.07383v1) | 方法依赖访问不同模型信号，散装实现不好同比 → 同接口和协议评 black-/white-box 不确定性 → Ch66 核失效预测、成本和可观测权限；拟 2+2+2=6，不当事实判定器。 |
| #466 [AMBER](https://arxiv.org/abs/2311.07397v1) | reviewer 模型本身会影响视觉幻觉结果 → 用对象/属性/关系的标注类规则分别评价生成与判别 → Ch66 核不调用大模型裁判的取舍；拟 2+2+2=6，另验规则覆盖和语言变体。 |
| #547 [SPHINX](https://arxiv.org/abs/2311.07575v1) | 单视图/单骨干可能损失细节且时序成本高 → 联合权重/任务/多视角表示并加多尺度切块 → Ch23 核各阶段独立贡献及高分图预算；拟 2+2+2=6。 |

代表排除/待辨：#266 FLAMES 按高信号独立校准，只保防御性评价边界，不保存 prompt、勘测或规避细节；现未确认是否能以非操作性证据支撑新评价取舍。#498 MEGAVERSE 新增任务集本身不足，需定点核非英语污染/评价失效的独立证据再定。#249 医疗 ontology 只是范围判断，#532 可用于后门利用的内容排除，不进入方法；不记操作性摘要。#223/#413 保留为设计对照，不假定任何结果已迁到 LLM。

机构定点：[Google Research Mirasol 作者博文](https://research.google/blog/scaling-multimodal-understanding-to-long-videos/) 的日级日期为 11-14，已有同核心 [11-13 的 arXiv New](https://arxiv.org/abs/2311.05698v1)，不再次计首次公开；只核博文是否给新的实质证据，以及未标时区时是否落本窗。[DeepMind GraphCast](https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/) 是领域气象，按阶段范围排除；[GenAI & Law workshop report](https://deepmind.google/research/publications/58352/) 摘要为议程和政策分类，不按同主题入系统候选。Defog SQLCoder 34B [官方版本日志](https://huggingface.co/api/models/defog/sqlcoder-34b-alpha/commits/main) 最早仓对象 `17:29:57Z`、权重 `17:44:41Z`、README `17:52:31Z` 均在 BJT 11-15，只交下一真实窗口查可公开性和贡献，不迁入本窗。目录搜索的 DeepSeek 1.3B 中间版本线索需回官方历史制品，未确认 11-14 新事件。

**恢复点：** 非作者首批校准上表 16 项和高信号排除；作者从 New 上述边缘题摘、Cross #548、Replace #635 的主题筛与精确版身份开始。随后补机构入口证据、首批采用后的原文条件和 Books 对读；当前无完整候选池、无完整证据审阅、无 Books 写入。

## 可复查交接

- 这是后续实际停点，覆盖前面初始停点。首批 16 个 exact-v1 HTML 已返回 200、HTML 闭合；PCR §3/§4/Table 5 和 Fovea §2/§3/Table 4/Fig. 3 已恢复，不用失败的 PDF 或后版。对照入口均为正文同标题链接。Ch28 的强教师反例、Ch24 的量化跨步偏差与对 FP 代理、Ch56 的速度/质量联合 admission 已在实际书稿段落核读；由主对话裁定 Ch22 是否需要 Fovea 的距离级读口实例。
- New/Cross/Replace 的第二轮主题标题检索实际到 #987；不逐篇审 987 条。Cross 的 #555 流体模拟、#571/#573/#593 医疗只作范围；#561 为劳动力市场表示应用。#618 [歌声分离](https://arxiv.org/abs/2311.07345v1) 读完整摘要：重叠片段和历史约束改善同类信号的身份接续，但单任务外推无对照，且明示早期 workshop，看好时须先核该 workshop 的实际公开稿，不当时序生成新方法入本窗。#757/#786/#847/#895/#910/#987 为高信号攻击或安全边界：不纳入可操作内容，辨识身份及评价类别后止；先前 #266/#532 同理。
- 已落盘的重要修订：#943 [Divergent Token Metrics v1](https://arxiv.org/html/2311.01544v1)→[v2](https://arxiv.org/html/2311.01544v2)，Prop. 3.3/App A 原标注 PPL 字段改为 base 轨迹 DPPL，§4.2 分母 280 全部组件与 160 个 attention 组件区分，App E/Fig. 10 新对照；GPU-days 在父版已有。#770 [Ghostbuster v1](https://arxiv.org/html/2305.15047v1)→[v2](https://arxiv.org/html/2305.15047v2)，§8/Table 6 的三组纯人类文本、字符/文本长度与语言分组混杂是证据增量，不把多域普通 F1、检测配方和规避内容作为本窗新证据。
- 已闭合的高信号排除：#982 [Mirasol v1](https://arxiv.org/html/2311.05698v1)→[v2](https://arxiv.org/html/2311.05698v2) 两版完整 226,799 字节，静态正文和数学文本差异仅版签，Google 博文未新增实验；v1 已归 11-14。本窗不重列。#772 [RCACopilot v3](https://arxiv.org/html/2305.15778v3)→[v4](https://arxiv.org/html/2305.15778v4)：§4.2 近邻检索移动段落，重复的诊断采集部署范围并非预测部署，旧稿 §5.5 已说部分 handlers 未启用；没有证据证明这次正式启用根因预测，不二次收旧机制。#940 [AWEQ v2](https://arxiv.org/html/2311.01305v2)→[v3](https://arxiv.org/html/2311.01305v3) 主要动介绍/相关工作、引用与复述，训练/校准范围和主对照不当新贡献。#719 [Grey Area v1](https://arxiv.org/html/2302.13439v1)→[v2](https://arxiv.org/html/2302.13439v2) 保留自表达不确定性 App A.1 和已有精度值；新增众包过程及额外语言特征消融，非一致效应、没有推翻既有结论，先留作独立校准的代表排除。#877 [RAG math v1](https://arxiv.org/html/2310.03184v1)→[v2](https://arxiv.org/html/2310.03184v2) 补评审、实现/提示附录，不把旧人与 groundedness 主对照重报。
- 当窗仓库修订只列本窗 default branch：Qwen 服务端 #632 与 ChatGLM3 客户端 #285 不是同一事件；形成正文窄纠错。曾受 GitHub REST 限制，改用官方 HTML 表和原 diff，日期分区用每提交时钟，完整工作见 [INSTITUTIONS](INSTITUTIONS.md)。
- 后续替换恢复：#704 v2→v3 两版完整 HTML 到位，0/0→0/1 的具体逻辑错误、#708 v4→v5 PDF 31/30 页的控制题修改与成绩降幅、#794 v1→v2 的 TL;DR 单 seed 证据、#841 v2→v3 的强底座消融进入正文。#813 v2→v3 只变许可版本识别；#842 v2→v3 只变 encoder/decoder 文字、标点与公式排版，机制及主表无变化；#904 v1→v2 只加相关工作和句法修补；#945 v1→v2 只改单位表述；#973 v1→v2 的计数不变，百分比改为一位小数；不把这些列为新事件。#498 [MEGAVERSE v1](https://arxiv.org/html/2311.07463v1) 查 §6.1，污染实测依赖已有 MEGA/GPT4 的原报告，没有覆盖新增数据与其他模型；大榜扩池不给新增的污染结论，不并入 11-14 的候选。
- #806 [MVDiffusion v4](https://arxiv.org/html/2307.01097v4)→[v5](https://arxiv.org/html/2307.01097v5) 主 Table 2/3 数字一致但 §4.2 改写深度分支（旧稿训练分段/分辨率说明与新稿 depth-conditioned base 说明）。[作者项目页](https://mvdiffusion.github.io/) 仍列同两任务和同摘要，未标明两版各自对应的权重和训练运行。在取得可分别绑定 v4/v5 的 commit、训练制品或作者勘误以前，只保留歧义，不能把这些不同表述当实际换实现或新实验。
- #701 保留 v2 §3–4/Fig. 2 的新模型对照；#811 的 v3 Table 3 Cohen κ 是父版没有的实质补证，排序双向非新。#907 v1→v2 §3.3 与 beam/erasure 结果对读，保留 v1 已有“beam 出现”与“第一选择”分责及模型/数据约束；v2 主要把措辞统一为 (un)answerability、调整索引与参考，指标正类和结果反例未改变，不重报。
- 独立复核可直接从正文 26 项与具名排除开始；Ch22 的窄增量先交主对话，不擅写共享内容，作者未签 §6。
