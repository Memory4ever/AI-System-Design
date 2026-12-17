# Daily Research — 2023-08-12

**规范：** V3
**窗口：** 2023-08-11 ～ 2023-08-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T14:57:09+08:00

## 1. 结论

九个候选的相应证据和 Books 处置已获独立复核。有界补查新增 gZCCL、AutoFL：压缩减少传输量不一定缩短 collective，定位普通回归故障也不证明解释正确或修复通过。DDM v4 的 Replacement 日期不变，完整 v3 已含推导和配置，撤回重要修订准入。Ch63 增补 vClos 的联合准入边界，写后通过；同期机构缺档仍保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)逐项换算到北京日，08-01 与 08-15 夹住目标日；[08-10 同期 Research 快照](https://web.archive.org/web/20230810094455id_/https://openai.com/research)可回读相邻原件 | 已检查 | 所核 Research／官方公告切片无窗内项；不覆盖论坛与服务状态 |
| SRC-ANTHROPIC | [08-15 同期 Research](https://web.archive.org/web/20230815154338id_/https://www.anthropic.com/research)最高日期为 08-08 Influence Functions；[官方 News](https://www.anthropic.com/news?subjects=alignment)的 08-09 Claude Instant 与 08-15 SKT 之间无条目 | 已检查 | 所核原始 Research 和 News 切片无窗内项 |
| SRC-GOOGLE-AI | Google Research 月档 08-09／08-15、DeepMind Publications 第 9 页 08-04／08-19 均夹住目标日；[Google Research Publications](https://research.google/pubs/)的 2023 年度分类或现有搜索回包不能恢复公开日切片 | 受阻 | 需要同期可定日论文／工件目录或 08-11 具名原文；不以博客夹点代替论文覆盖 |
| SRC-META-AI | [Generative Graph Dictionary Learning](https://ai.meta.com/research/publications/generative-graph-dictionary-learning/)机构标 08-11，[PMLR 原件](https://proceedings.mlr.press/v202/zeng23c.html)已属七月 ICML，且无大模型表示增量；[08-03 Blog 快照](https://web.archive.org/web/20230803115640id_/https://ai.meta.com/blog/)未跨本窗，Publications 目录当前不可读 | 受阻 | 待 FAIR 同期主题目录或带日期的具名原件；已核图字典不重开 |
| SRC-QWEN | [初代仓当窗提交](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-08-10T16%3A00%3A00Z&until=2023-08-11T15%3A59%3A59Z&per_page=100)仅两条，实际补丁为演示依赖及鸣谢修正，非模型或系统机制变更 | 已检查 | 结论仅及初代公开项目的里程碑和仓库切片；模型镜像当前历史不作八月无变更的独立证明 |
| SRC-DEEPSEEK | [DeepSeek-Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)的仓库创建时间在十月；早期主页的 08-11 档案查询未返回正文 | 受阻 | 缺 DeepSeek 当日作者正文、带日期的公开工件或同期技术目录，不能由 Coder 判整个机构无发布 |
| SRC-MOONSHOT | 作者历程只有创立季节级线索；[平台博客](https://platform.kimi.com/blog)及官方仓当前列表未覆盖 2023-08-11，主页最近可定位快照为 2023-12-10 | 受阻 | 待当日长上下文／模型系统原始发布或同期目录 |
| SRC-TENCENT-HUNYUAN | 原授权暂停，未访问 | 受阻 | 仅收到授权后在本日定点重开，不记零命中 |
| SRC-ZAI | [ChatGLM2-6B 主分支的历史查询](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-10&until=2023-08-12)无行，已核 32K 的作者公告属 07-31；[Research](https://www.zhipuai.cn/zh/research)未给出当年切片 | 受阻 | 具名仓与该里程碑已止；要扩大覆盖需该日 GLM/Agent 技术原件或同期目录 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)同源接口以 `x-tt-locale: US` 返回 11 条、无后页，06-13／08-28 夹窗；默认和 CN 的 2023 论文切片为空，US/CN 技术博客切片均为空 | 受阻 | 限目前可读档；需可定位的同期技术正文或历史目录，不把缺档当机构零命中 |
| SRC-BAIDU-ERNIE | [现行技术列表](https://ernie.baidu.com/zh/research/)未恢复 2023；[ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)两分支的目标日日期夹段无提交；旧站最近定位到 08-02 捕获 | 受阻 | 待 08-11 文心技术公告、当日工件正文或同期日期连续目录 |
| SRC-XIAOMI-MIMO | [项目官方仓](https://github.com/XiaomiMiMo/MiMo)对应 2025 初代系列 | 不适用 | 不将此结论外推到同期其它小米团队 |
| SRC-MINIMAX | [官方中文技术博客](https://www.minimaxi.com/blog)当前日期未达 2023-08-11；早期主页最近快照为 2024-01-12，不能倒证当日模型版本 | 受阻 | 待可审计的当日模型／技术公告或同期索引 |
| SRC-ARXIV | [同期原榜](https://web.archive.org/web/20230811004946id_/https://arxiv.org/list/cs/new)三段日期一致；首批题摘及[补查专题](../_sources/daily-20230812/DISCOVERY.md#同日原榜有界补查)做了题摘、确版及修订排除，补入 #21 和 #130 | 已检查 | 仅限约定题摘切片和具名修订，不把 416 条原榜当作全量已筛；不扩整榜 |
| 补检：[KDD 2023 论文索引](https://dblp.org/db/conf/kdd/kdd2023.html) | 为 vClos 早稿定点核索引、[官方会期](https://www.kdd.org/conferences/kdd-2023/)及[通讯作者目录](https://jhc.sjtu.edu.cn/~shizhenzhao/)，未定位到同机制 KDD 原件；可核的是 2025 扩展稿 | 检索受限 | 不作全会覆盖；有早于 arXiv v1 的同机制作者稿或 DOI 才重开 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Fixing Rust Compilation Errors using LLMs](https://arxiv.org/abs/2308.05177v1) | 2023-08-11 | 用编译诊断迭代修复，分离构建通过与行为保持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：编译及有限单测不能授权自动接受修改 |
| [PromptPaint: Steering Text-to-Image Generation Through Paint Medium-like Interactions](https://arxiv.org/abs/2308.05184v1) | 2023-08-11 | 将区域和去噪时刻变为可编辑条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人机界面小样本不能建立普遍编辑效率 |
| [gZCCL: Compression-Accelerated Collective Communication Framework for GPU Clusters](https://arxiv.org/abs/2308.05199v1) | 2023-08-11 | GPU 有损编解码改变 Ring 与递归倍增的选择：不能只按传输量选算法；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36 通信压缩的代价与误差](../../../../books/part-04-training-system/36-distributed-training.md#通信压缩必须把编解码写进-critical-path) |
| [RTLLM: An Open-Source Benchmark for Design RTL Generation with Large Language Model](https://arxiv.org/abs/2308.05345v1) | 2023-08-11 | 分开综合、有限功能验证及 PPA；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原理有用，本实现未作等价性或跨流程验证 |
| [LLM As DBA](https://arxiv.org/abs/2308.05481v1) | 2023-08-11 | 诊断回答可接受与根因正确分别验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：初步诊断不等自动恢复 |
| [A Preliminary Evaluation of LLM-Based Fault Localization](https://arxiv.org/abs/2308.05487v1) | 2023-08-11 | 对照普通回归测试中的按需证据与仅测试输入，终点设为已标注的方法级位置而非解释外观；2 + 2 + 1 = 5 | 标准完成 | 仅报告：受单模型、旧基准和位置匹配限制；Ch78 已有独立 Outcome Contract |
| [NUPES : Non-Uniform Post-Training Quantization via Power Exponent Search](https://arxiv.org/abs/2308.05600v1) | 2023-08-11 | 联合优化非均匀网格的幂指数和权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把视觉 W4/A4 或 PowerQuant 表写成 NUPES 的 LLM 执行收益 |
| [Isolated Scheduling for Distributed Training Tasks in GPU Clusters](https://arxiv.org/abs/2308.05692v1) | 2023-08-11 | GPU 放置和路由联合控制隔离，以可放集合与等待换争用控制；3 + 3 + 2 = 8 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63 拓扑碎片](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生)，独立写后通过 |
| [Testing GPT-4 with Wolfram Alpha and Code Interpreter plug-ins on math and science problems](https://arxiv.org/abs/2308.05713v1) | 2023-08-11 | 区分工具可用、实际调用、正确参数与答案采纳；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING`，[Ch78 的 Outcome Contract](../../../../books/part-07-agent/78-tool-calling.md#tool-result-之后还需要独立的-outcome-contract) |

## 4. 证据与知识整合

### [Fixing Rust Compilation Errors using LLMs](https://arxiv.org/abs/2308.05177v1)

v1 §§3、5–6、表 1–3 用 Rust 编译诊断反馈迭代选择候选；270 个微基准、50 个 Stack Overflow 样例和 crate 提交用例的分母不同。表 2 同用 GPT-4，更多备选并未提高这 50 例的成功数；另有构建通过但测试失败、或与仓库修改不同的例子。保留以独立编译测试约束普通修复的判断，不推断作者意图、行为等价或安全性。

### [PromptPaint: Steering Text-to-Image Generation Through Paint Medium-like Interactions](https://arxiv.org/abs/2308.05184v1)

v1 §§4–5 让操作者控制 prompt 混合、空间遮罩和干预时刻；不是给同一 prompt 重新生成一次。§6 与 prompt 拼接等对照显示哪些属性更便于引入，§7 只有八名参与者，功能固定顺序且研究重在观察，没有相同熟悉度下的效率或无损保留对照。因而只保留多维编辑接口，不保证区域外不变或端到端效率。

### [gZCCL: Compression-Accelerated Collective Communication Framework for GPU Clusters](https://arxiv.org/abs/2308.05199v1)

v1 §§3.2.2–3.3.4：GPU 上把压缩直接套进分块 Ring，可能反复启动低利用率的小块编解码；可用递归倍增以更大的单位处理并减少编解码轮次，但每轮传输量不同。只转发数据的集合操作允许压缩块跨跳复用，沿途要合并 partial sum 的归约则须解码、合并再编码，误差和时间都要逐阶段验。§4.4 图 9 的 64 张 A100 配置中，压缩 Ring 对部分消息胜过 Cray MPI，却仍输给 NCCL；§4.5 表 2／图 13 检验的是图像叠加重建，不是训练精度、收敛或完整步时。Ch36 已分别保留编解码开销、逐跳 partial sum 误差、完整 collective/step 成本和原生回退，不重复写；本项只增加受限实验证据。

### [RTLLM: An Open-Source Benchmark for Design RTL Generation with Large Language Model](https://arxiv.org/abs/2308.05345v1)

v1 以 30 个 Verilog 设计区分综合、给定 testbench 的功能检查和工具链下的 PPA。[§V-C、Tables III–IV](https://arxiv.org/html/2308.05345v1#S5.SS3) 对可综合的候选报告 PPA，即便功能检查未过；只有功能通过的候选才参加最佳 PPA 评比。有限 testbench 能抓到可综合但错误的输出，不构成形式等价，最佳候选也不代表所有生成结果。30 是本版口径。

### [LLM As DBA](https://arxiv.org/abs/2308.05481v1)

v1 §§5–7、§9 表 1：同用 GPT-4 以及 PostgreSQL/Prometheus 观测，D-Bot 的检索、分步工具观察和回退相对于直接喂指标，能找出一些被基线过早停止漏掉的根因。两者都可能给出形式合理的回答；指标可达不等于根因正确。表 1 以初步单因案例为主，附录 B 是多因个例；未隔离全部组件的贡献，未证明自动执行修复或跨库迁移。

### [A Preliminary Evaluation of LLM-Based Fault Localization](https://arxiv.org/abs/2308.05487v1)

v1 §§3、4.1–4.2、图 2/表 1 研究已有失败测试的普通回归调试。gpt-3.5-turbo-0613 对 Defects4J 的 357 例按类名、方法名和参数与已知位置匹配；有仓库证据的分支相对仅给测试的同模型基线有更多首位命中，但在表 1 的单失败测试对照中，较高精度伴随低于覆盖基线的召回。§5.1 未排除训练数据污染或验证跨项目泛化，匹配到方法不验收解释因果、修复正确性或安全性。保留「额外观察是否改善所声明的终点」作报告对照，不提取操作流程；[Ch78 Outcome Contract](../../../../books/part-07-agent/78-tool-calling.md#tool-result-之后还需要独立的-outcome-contract) 已有工具返回与独立结果验收的边界。

### [NUPES : Non-Uniform Post-Training Quantization via Power Exponent Search](https://arxiv.org/abs/2308.05600v1)

v1 §§III–IV 用软量化使幂指数和权重可共同优化；相对于固定 PowerQuant 网格或局部取整，不只选择相邻离散码。表 III 是卷积和 ViT 的 W4/A4；表 V–VI 则讨论 LLM 上的 PowerQuant 或其分组版本，后者包括 W3/A16，不能合并成 NUPES 的 LLM W4/A4 对照。乘法形式可变换不等整数核已实现或净加速；不从模型准确度外推硬件部署。

### [Isolated Scheduling for Distributed Training Tasks in GPU Clusters](https://arxiv.org/abs/2308.05692v1)

v1 §5.2 Lemma 5.1 的作业内无争用是叶级置换流量和该源路由下的充分条件；§6.1 的跨叶分支则通过保留链路与端口，隔离不同作业。§5.3 的双二叉树 AllReduce 是不能按该条件给每条流独占链路的反例；§6.1 开头又同时写出质数前提和合数填充，均不用于推导通用配置。无适配子拓扑时即使有空卡仍会等待；§7 的光交换只重连闲置链路，可缓解碎片，但有切换时延及原型可靠性代价。

§8 是 8 台机器 × 4 张 V100 的实机，含有限光交换原型；§§9.2、9.5 的 512/2048 GPU 是 trace 参数化模拟，图 13b 的 64.91% 是 2048 GPU、到达间隔参数 15 秒下 OCS-vClos 对 Source Routing 的平均**等待**变化，不是实机训练吞吐。§11.1 记录原型 RDMA 连接不稳，不将其写成生产保证。未验证代码或复现。

对 [Ch63 拓扑碎片及 Cassini](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生) 的净差额已落盘：硬隔离分支同时检查 GPU 和可保留的网络子拓扑，置于共享链路错峰之后、Gang/Queue/Fairness 之前；实际段落已通过非作者写后复核。归属用本窗 arXiv v1；疑似 KDD 早稿未取得原件，不借 2025 扩展稿补写 v1。

### [Testing GPT-4 with Wolfram Alpha and Code Interpreter plug-ins on math and science problems](https://arxiv.org/abs/2308.05713v1)

v1 §§2–5、7 与表 3–7 确认两个系统有共用题池（32 + 53 + 20）；这纠正先前回执可能把 105 题理解成非共用试题的表述。105 不是每种工具的实际调用次数或等预算独立重复次数：有未调用、改写后重跑、测试时段不同和同一会话连续题；表还记录得到结果但后续处理失败。只采用调用是否实际发生、输入是否有效、返回是否被正确解释和最终答案的分层；[Ch78 的 Outcome Contract](../../../../books/part-07-agent/78-tool-calling.md#tool-result-之后还需要独立的-outcome-contract) 已区分工具返回与用户任务完成。不采用工具普遍排名或科学结论。

## 5. 缺口与下一步

- **本窗终态保留项**：§2 中 Google Research／FAIR、DeepSeek、Moonshot、Z.ai、Seed、百度和 MiniMax 的历史缺件分别在[来源停止点](../_sources/daily-20230812/DISCOVERY.md#来源停止点)保留具体重开条件。混元仅在恢复授权时重开。vClos 的 KDD 线索缺早于 v1 且同机制的可定位作者稿／DOI，取得后只重开 vClos 日期及实质差额。以上不用于正面证据，不进入 Books，不支持无遗漏断言。

## 6. 复核

复核者：Plato

复取同批两份原榜回放，复核九项准入和对应证据/Books；定点重核 gZCCL、AutoFL、#341 撤回、#274/#361/#397 新旧版本，复用 #363 完整 PDF 的纠正回执。抽核 #33/#75/#99/#164/#167/#177 与 Meta 图字典，另查 §2 新增来源停点。按复核纠正 RTLLM 的综合/功能评比口径和 Seed 区域请求；未重扫全榜。Ch63 实读 vClos 新段、Cassini 两肩和后继 Gang/Queue/Fairness，隔离与错峰边界清楚，写后通过。

结论：通过
