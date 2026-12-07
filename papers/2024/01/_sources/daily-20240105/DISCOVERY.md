# 2024-01-05 Daily 首批发现

北京时间来源日 2024-01-04；UTC `[2024-01-03T16:00Z, 2024-01-04T16:00Z)`。执行于 2026-12-03 13:22–13:24 +08:00。仅作者初筛，待独立校准。未用 Catchup、未访问混元。

## 同期原件

- [arXiv 05:02:51Z CS 原榜](https://web.archive.org/web/20240104050251id_/https://arxiv.org/list/cs/new) HTTP 200，860954 bytes，SHA-256 `56af79e76aa835307c3f521ab51545f5b87bac9195749bc2470fda39d673d0cc`。实际三栏标题 Thu, 4 Jan 24；New 249、Cross 25、Replace 154，共 428 唯一。共享 [CDX exact 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20240104&to=20240104&output=json&filter=statuscode:200) 的 05:02:51Z 与 05:17:51Z 行指向相同原始 digest；采用实际下载过的前一原件，不把第二个索引记录算作另行获取正文。
- 对三栏的 12 类标签及交叉先以标题同义项筛至末项：模型/视觉表示、长视频和音频生成、attention 取舍、压缩、Agent/评估、多语言训练、闭环与模型遗忘；人工读首批及样本完整摘要。未完成所有相关主题补检和精确版本，不以全榜逐篇做深审。
- [OpenAI News RSS](https://openai.com/news/rss.xml) 01-04 的具名条为 [WHOOP 交付案例](https://openai.com/index/whoop/)，RSS `Thu, 04 Jan 2024 08:00:00 GMT`，北京时间 01-04 16:00。官方正文说产品在此前 9 月发布，概述 GPT-4 与成员数据适配，不给该训练机制、可比基线或安全/效能试验。2024-01-04 是回顾条的日期，不是该产品或模型首次发布。按项目贡献排除，不作健康建议或安全背书；本日 Research 原目录待核。

## 首批准入校准

| 原文 | 原约束 → 本文增量 → 待核解释/选择 |
| --- | --- |
| [Token Propagation Controller](https://arxiv.org/abs/2401.01470v1) | 层内冗余不意味后层无用 → 设 pause/restart 概率使 token 可恢复 → 量化保留状态与不可逆裁剪的质量/计算边界。 |
| [Geo-Diverse Prompting](https://arxiv.org/abs/2401.01482v1) | 同对象名在地域迁移下图像语义分布不同 → 用按地域语言描述作 CLIP prompting 的约束 → 给出目标域无标注时的有限适配边界，不外推普遍公平性。 |
| [Skip-Step Diffusion](https://arxiv.org/abs/2401.01520v1) | 训练时间格与少步生成格不一致 → 用跨步训练目标补偿 → 同 NFEs、不同 sampler 上分别验证，不以低 FID 推理速度当已测。 |
| [Glance-Focus](https://arxiv.org/abs/2401.01529v1) | 封闭动作词表与逐帧全读取各有瓶颈 → 生成高层事件槽，再按问题定位相关时段 → 核两阶段读域和无监督数据成本。 |
| [One-shot Weight-Coupling Quantization](https://arxiv.org/abs/2401.01543v1) | 每种混合位宽候选再训练代价高 → 共享一次训练的权重，但加入抗位宽干扰措施 → 查共享权重下候选质量和总离线搜索费用，非“无需任何训练”。 |
| [SEEACT](https://arxiv.org/abs/2401.01614v1) | 视觉能读懂任意页面不等于计划可靠绑定控件 → 将人工 oracle 和自动 grounding 分开评估 → 查 50% 是人工绑定时的上界参照，不当自动成功率；仅正常授权任务，不运行 Agent 或攻击。 |
| [Few-shot Adaptation Survey](https://arxiv.org/abs/2401.01736v1) | few-shot 适配对域差并不鲁棒 → 除综述外，提出含域差、模型容量及样本数的泛化界 → 待核假设和界是否有具体设计增量。 |
| [Relearning Removed Concepts](https://arxiv.org/abs/2401.01814v1) | 局部神经元删改不等概念持久消失 → 追踪再训练时表征迁移和行为恢复 → 只核聚合的耐久性反证，不提供危险概念获取、恢复或绕过流程。 |
| [Multilingual Instruction Tuning](https://arxiv.org/abs/2401.01854v1) | 各语言都需要大量指令其实未证 → 比较低配比混合 SFT 的见过/未见语言迁移 → 不把 40 样本推广为不同底座和语言常数。 |
| [Vision Check-up](https://arxiv.org/abs/2401.01862v1) | 文本模型不接收原图，不宜用传统视觉测法 → 用图形代码区分概念识别、生成与合成监督 → 核程序表征可迁移性不等像素视觉理解。 |
| [Neural Transducer TTS](https://arxiv.org/abs/2401.01498v1)（Cross） | 自回归语义规划与声学波形高频生成不同 → 单调 token transducer 后接非自回归生成，两个阶段接受参考语音条件 → 先核主分类首公开，再比边界、吞吐和说话人/韵律。 |

代表性排除：`2401.01571` 完整摘要的 Datalog 与增量事实抽取是代码查询工程，不把 CodeFuse 名称当 LLM tooling 机制；`2401.01753` 是云迁移建议助手和用户研究，榜摘要未识别新 Planning、权限或验证机制；`2401.01519` 是心理学领域综述；`2401.01600` 是暂缓的植物科学应用，仅记范围。不根据这些排除宣布源无命中。`2401.01835` 待核命题是停止判据是否有真实对照，暂不按自称并行和更快准入。

Replace 恢复点：`2305.19555` 抽象推理、`2309.08163` 自评人格、`2310.06452` RLHF 多样性、`2312.13307` 分阶段 Diffusion、`2401.00028` OCR scaling、`2401.00110` perceptual diffusion。`2312.10997`、`2310.19923`、`2309.17207` 只核本窗与前窗精确版本是否同一发榜事件及是否有新变更，不移动初发归属、不重复计分。其余到期厂商和实际触发入口仍待补。

## 续跑：原件与具名新增线索

- 重算本地同日原榜 SHA-256 与原记录一致。查三栏直到 #428，按同义主题过滤，另外人工检查跨类标题，不读无关全文。续补 New #77 [Syntax Eval](https://arxiv.org/html/2401.01512v1)：候选排序准确不等代码语法依赖已保持，检查扰动控制和子人口；#83 [GOAT-Bench](https://arxiv.org/abs/2401.01523v1)只核可采用的防御评测聚合、反例和分母，不保留攻击/滥用样例；#164 [De-Hallucinator](https://arxiv.org/html/2401.01701v1)须先核是否已有公开同稿，再看模型输出作下一次检索查询的控制；#221 [MoonShot 视频生成](https://arxiv.org/html/2401.01827v1)是同名而非 Moonshot AI 发布，待核不同图文条件的竞争与独立对照；#226 [Concurrent Brainstorming](https://arxiv.org/html/2401.01835v1)只在有停止时间、工作量或质量对照才判断是否超过串行改名。不是封闭候选，不替代首批独立准入。
- [Neural Transducer TTS v1 的 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2401.01498)为 `arxiv.content`、`findable`；唯一 v1 `Submitted=2024-01-03T02:03:36Z`，同期最早可能公告 `2024-01-04T01:00:00Z`，`registered=2024-01-04T02:19:53Z`。上下界均为北京时间 01-04；用登记推界，不把 Cross 的位置或登记时刻当成实际首公开时间。审阅限单调对齐与分工/测量，不讨论个人声音复现。
- [DeepMind 01-04 原公告](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics/)披露 AutoRT 的场景观察、任务提议、已有控制器、受监督采集和回收；作者的累计试验不证明部署安全。原公告同组合介绍了窗前已公开的 [RT-Trajectory v1](https://arxiv.org/abs/2311.01977v1)与 [SARA-RT v1](https://arxiv.org/abs/2312.01990v1)，精确 DOI 的登记界分别在 2023-11、2023-12，不重计两者。AutoRT 的 [arXiv v1](https://arxiv.org/abs/2401.12963v1)记录 01-23 UTC 提交、01-24 UTC 登记，与当窗公告是两类事件。找到 [ICLR 匿名早稿线索](https://openreview.net/forum?id=xVlcbh0poD)；forum 与公开 notes 端出现 `ChallengeRequiredError`/403，不越过挑战、不猜公开日期。先界定可独立核验的 **01-04 官方披露事件**，不宣布其论文首发、也不据后版补强公告。待比较同期原件后判断是否为独立可入选技术增量；早稿只作具体日期恢复线索。
- [智谱 ChatGLM3 主分支时间过滤](https://api.github.com/repos/zai-org/ChatGLM3/commits?sha=main&since=2024-01-03T16:00:00Z&until=2024-01-04T15:59:59Z&per_page=100)两条，实读[健康端点](https://github.com/zai-org/ChatGLM3/commit/45a5426d81063d640100d9faf2d2c812cc941e87.patch)和[容器参数](https://github.com/zai-org/ChatGLM3/commit/e56d36d678867b8a8deb2e4c4ea520cd951758b6.patch)：前者加固定成功应答与探针，后者是 demo 配置。没有给连通性以外的模型 readiness 验证、兼容语义或端到端对照；排除此普通变更，不由提交时刻推首次公开。精确窗 Qwen `main`/Qwen-VL `master` 及 DeepSeek-LLM/Coder `main` 均返回空数组，只证这两组仓库的指定分支、非源级无发布。Baidu 现 ERNIEKit 仓的 `main` 查询 404，不能记零；继续找本日官方目录与技术说明。

## 续跑：机构日期与精确修订差分

- 实取 Qwen 官方博客第 9 页，最后可见 2024 年日期 01-23 后跨到 2022；仓库过滤的默认分支纠正为 Qwen `main`/Qwen-VL `master`。实读 DeepSeek 两篇精确 v1 的原始提交字段均晚于本窗，未恢复更早同期的机构目录。Seed 对 `ArticleMeta.PublishDate` 毫秒做独立北京时间日过滤：论文 US 19/18/10，CN 0/0/0，声明均为 52，实际返回无 01-04；两 locale 博客各 2 条，最早当天字段在 10-11。总数不代替实体。MiniMax 中文首屏实际最早可读为 2025-01-15，`01-02` 至 `01-06` 的官网博客 CDX 无同期条；不把月份级 abab6 回顾挪成本窗新版本。
- [千帆 2024-01 版本档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88)实读取 01-04 技术接口行：创建训练运行时新暴露 `loggingSteps`、`warmupRatio`、`weightDecay`、`loraRank`、`loraAllLinear`。这是宣告的控制面参数可表达范围，不证明底层实现、实际 adapter 目标模块、可重复性或性能。待非作者按“声明的训练契约发生实质变化”校准准入；同表余项为说明升级或没有公开实现差分，不由文字概括为新算法。旧端点不替研究目录，当前 ERNIE 仓默认 `release/v1.5`，不能由不存在的 `main` 推零。
- **有实质候选信号**：#352 [`2309.08163v1`](https://arxiv.org/html/2309.08163v1) 使用 IPIP-120，v2 变为 IPIP-300 并加入提示/顺序敏感的分布对照和检验（§3–4/Figs.1–3）；同题跨模板的依赖性、多重比较和模型版本漂移不能靠 p 值消去，拟只采用测量仪表对选项呈现的依赖与新题群控制。#333 [`2307.04049v1`](https://arxiv.org/html/2307.04049v1) 到 v2 Table 2 将对照从 500 iterations/5 seeds 改到 2,000/3，并加缩小 hidden size 的表 3–4；原作并行监督不是新设计，只核容量变小后的反例，训练时间不可直接跨代比。#334 [`2307.05134v1`](https://arxiv.org/html/2307.05134v1) 到 v2 App. K/Table 7 新人评对照，32 张/57 人、Fleiss κ 0.73 支持所测提示场景的对照，不授通用视觉真值。#414 [`2401.00110v1`](https://arxiv.org/html/2401.00110v1) 到 [v2](https://arxiv.org/html/2401.00110v2) 只见式 (9) 在 `x_t` 项前由减改加；这会改变给定速度预测的噪声读出，属计算语义纠错，不假定代码做过同一错误或重跑过质量。#375 [`2310.19923v2`](https://arxiv.org/html/2310.19923v2) 到 [v3](https://arxiv.org/html/2310.19923v3) 同参量的结构不变，但 Table 3 `jina-small-v2` 检索 45.14→45.64、平均 58.00→58.12，不全是格式；未给新运行控制，若入选仅作为可能影响历史数值比较的纠错，不再采用旧版 large 455M/435M 矛盾为新观察。#323 对读 [`2305.19555v2`](https://arxiv.org/html/2305.19555v2)／[v3](https://arxiv.org/html/2305.19555v3)，CoT 与代码读出本就存在；新表增加 LLaMA2/Zephyr 等底座，须只核是否实质改变受限抽象推理的反例，不把新增模型本身认作评估新机制。以上仍待独立准入及只核差额，不把满榜计为候选。
- **不重复或排除**：#358 `2309.17207v3` 是后续确版，不移 01-03 的 v2；两版正文/表与图注结构对比唯一失去页眉署名旁一行，无新证据。#387 `2312.05288v2` 同样提取的 61 个正文/表/图注节点相同，仅不作图像字节同一声明。#397 [`2312.13307v1`](https://arxiv.org/html/2312.13307v1)／v2 的分阶段和结构剪枝路径不变，关键比较行仅引用序号改动且表值一致。#413 [`2401.00028v1`](https://arxiv.org/html/2401.00028v1)／v2 的 OCR case 解说有修改，157 个表行一致；既有 OCR 补充与无独立预算控制的对照不重计。#395 [RAG survey v2](https://arxiv.org/pdf/2312.10997v2)／[v3](https://arxiv.org/pdf/2312.10997v3) 的检索、生成与评价表有重写与归类，未发现改变本项目决策的新增受控实验，按综述不入。#366 [`2310.06452v1`](https://arxiv.org/html/2310.06452v1)／v2 都有同题及跨题多样性定义与 Figs.5–6 的证据；新增摘要/归纳不是新实证，继续核关键数值而不重报已有二分。第二批和有信号的其它 Replace 仍须完成有界核对。

## 续跑：同榜遗漏主题与端侧触发

[已完成的修订独审](INDEPENDENT_REVISIONS.md)取代上一节未决：R352, R334, R414, R323 和 R366 局部差额已经投影；R366 只重新收公式符号纠正，不更改过去已有的实验和采用日期。R333、R375 按日报 §5 隔离，R358 维持排除。

对原榜直到 #428 补出以下具名分支，未按关键词把全榜变成全文队列。初步准入与排除待独立复核：

- N39 [Modular-DCM v1](https://arxiv.org/html/2401.01426v1#S4)：旧方法假定能得到高维条件分布；给定因果图和可识别查询后，可将生成模块按照混杂依赖分组训练，利用已有条件生成器而不让生成器学习因果图。拟核 §4 的假设、组依赖和非敏感合成/复杂度证据；不采用医疗实验、外推到真实世界因果或任何用高质量生成代识别的说法。
- N106 [ASR Hallucination v1](https://arxiv.org/html/2401.01572v1#S4)：平均 WER 不能分辨流畅但与原语音无关的系统性失效，独立测错类才改变评估口径。只核同 WER 对照、语义/流畅性标注和可辨性限制；不采用诱发办法、生成过程或可操作数据变更。
- N145 [SIGNeRF v1](https://arxiv.org/html/2401.01647v1#S3.SS2)：从逐视角生成的相互矛盾出发，以共享多视图参考参与条件生成，再一次更新 NeRF；是 2D 编辑与 3D 状态一致性的实质约束。拟核 Figures 4–5、T1 及配准、深度、重建成本，不把出图一致当物理三维正确。
- N235 [T-NAF v1](https://arxiv.org/html/2401.01855v1#S4)：将随机变量的各维作输入元素，masked transformer 只输出受先前维度条件化的可逆变换参数，不是语言 token 自回归模型。相比为不同维单独配置变换，共享 conditioner 带来参数/似然权衡。拟核 §4.2、§5/T1–2，限定密度估计、逆过程成本和对照方向。
- N153 [端云 BAIM v1](https://arxiv.org/html/2401.01666v1#S3)暂不收。案例是 10 个边缘节点的 VAE 图像质量仿真，没有证实大模型上线的网络、模型切分、通信/隐私隔离和真实服务预算；不把场景名称或愿景作系统证据。N167 是知识图查询任务上已有接口的 few-shot/微调比较，仍需定点核无可迁移的可执行性与语义错类对照前，不先排；N48 的 CLIP 参考条件表征、N96 的预测/解释共形集合也先核具体控制。N223 的逐次 mask 替换在原榜题摘要说的是普通文本分类增广，未见面向生成模型或训练数据选择的新界；不收为基础模型训练研究。其余替换稿余信号及这些边界未核者按独立停点续处理。

[llama.cpp 官方主线日期切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-03&until=2024-01-05)第 1 页实际 23 条、无下页，按 BJT 本窗 7 条。提交者日期不是公开合入时间，先判内容再按官方记录核入选事件。

- [#4767](https://github.com/ggml-org/llama.cpp/commit/3c0b585561d74a56977cf3a3844535ecc9e37972.patch)在 SwiftUI 示例中增加从运行时选取的用户文件加载模型，既定内置路径之外多出文件生命周期和导入失败分支；仅在实际执行和制品合同变化的范围内拟收，不称增加模型格式或设备支持。
- [#4754](https://github.com/ggml-org/llama.cpp/commit/46cea79e1f32499bb24b9fab12123cd386e96728.patch)改 Xcode Metal shader 编译产物与资源表；[#4691](https://github.com/ggml-org/llama.cpp/commit/ece9a45e8ffb73ad461c792720c2fec28b0137bc.patch)把 Swift package 的 GGML 来源更换成外部 `master` 依赖。分别改变运行产物构建和依赖身份；两个消费路径需分开，拟核精确差异，不作为实际设备性能或构建验收。
- [#4736](https://github.com/ggml-org/llama.cpp/commit/dc891b7f7a23158d54f9383790b92c79cc5906c1.patch)是 MinGW 特定的标准库 header 顺序兼容性纠正，非推理算法变更；[ #4751](https://github.com/ggml-org/llama.cpp/commit/a91928014fcf51fe297823fcff0788de4f14206e.patch)只完善后端测试失败归因的名称输出、不改阈值或测试种类；#4758 与 #4765 是帮助信息/文档修正。均先按具体影响定点复核，不能把整个榜都算重要变更。

## 续跑：Replace 范围末批定位

在同一 01-04（北京时间）原榜中按多模态控制、RAG 评测、推理后端和结构化语义几个信号核精确父子版。版史中落在 01-03 UTC 的戳不替换 01-04 公告日。正文、表、公式或图题的归一化对比只是定位，不证明图像字节一致或整个家族在窗外无其它事实。

- **拟入重要修订 R370 [ViCrop v1](https://arxiv.org/html/2310.16033v1)→[v2](https://arxiv.org/html/2310.16033v2#S5.T2)**：旧版已有人工和借外部模型选裁剪的对照。v2 在相同 VQA 任务的 T2 加两种从模型内评分定位的路径，并在 T4–T6 加问题类型、滤波和裁剪时间核验。采用设计差额是外部检索/检测依赖可换成模型内信号，但代价和失败类型不同。BLIP2 FlanT5XL 的 TextVQA 25.91（未裁剪）/34.26（att-CROP），OPT2.3B 的 VQAv2 却从 51.22 到 47.68；不横拼人口、不把额外裁剪求值当免费或生产可定位。
- **拟入纠错 R412 [DB-GPT v1](https://arxiv.org/html/2312.17449v1#S4.T5)→[v2](https://arxiv.org/html/2312.17449v2#S4.T5)**：T5/T6 和附录 T9 原标签 FastChat/TGI 改为 vLLM/HF，同时补单位、小数、模型 Chat 名称和 CPU/GPU 条件。Qwen-7b 条件 4 的 22/765 变为 22.5/765.7 ms，尚不证明重测；另有少量值不只是四舍五入。此处可确认的是被比较后端和记录口径实质纠正，不能把历史初版当 FastChat vs TGI 的性能证据，也不能据 v2 表把不同软件层当同一种 execution engine。实际 input/output、batch 和总吞吐/单请求延迟的分母须对应原配置；不执行性能复现或实际数据库操作。
- R310 [Follow Your Pose v1](https://arxiv.org/html/2304.01186v1)→[v2](https://arxiv.org/html/2304.01186v2#S4.T1)：T1 新增比较对象，且既有行的 quality 数值实际改变（作者方法 50.23→39.96、Tune-A-Video 34.81→23.81，pose 和 frame consistency 未随之变化）。需核质量量尺/样本是否改、仅限普通姿态一致性和视频方法的对照；不讨论身份复现。R379 [CogTale v3](https://arxiv.org/html/2311.07878v3)→[v4](https://arxiv.org/html/2311.07878v4)改写题例和答法、补列实验采用的研究对象 ID；只核文档 QA 的文本/输出评价，领域对象不采用。仍须判定 T6 是否改变评价目标或仅重排。
- R399 [Align Your Gaussians v1](https://arxiv.org/html/2312.13763v1)→[v2](https://arxiv.org/html/2312.13763v2)：主对照与人评数字仍在，附录两处把单个 batch 写成每 GPU/设备数/渲染数，3D 版为 4/1/16，动态为 1/4/64；保留实际配置披露差，暂不由它推重训、画质新增或新的物理世界模型机制。R411 [LISA++ v1](https://arxiv.org/html/2312.17240v1)→[v2](https://arxiv.org/html/2312.17240v2)21 表行、10 图注未变，添加的结果表述指向旧实例分割读数，不能据更有力文字当新证据。
- 其它明确无实质差额者：R364 GMMFormer 对应 80 表行与 20 图注不变；R385 SCLIP v2/v3 的 dense attention 路径和 52 表行、10 图注均保留；R389 EQ-Bench、R394 USM-Lite、R406 LLM-SAP、R409 SVGDreamer、R420 egocentric captioning、R421 DialCLIP 对读未见新方法、表值或关键分母。R426 fairness certification v1/v2 的 43 表行和 12 图注一致，主要改访谈分类描述，未建立新的保障或审计对照。研究评价/防御条目只核汇总。暂不扩展到攻击或通用领域材料。
