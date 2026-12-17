# Daily Research — 2023-12-23

**规范：** V3
**窗口：** 2023-12-22 ～ 2023-12-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-10T00:10:19+08:00

## 1. 结论

本窗 25 个已审家族：23 个 arXiv v1 事件、ChatGLM3 #637 和 CSD 的重要修订，均有具名独立证据。断言通过与任务成功分账，SSE 心跳不等于 deadline；语音、定位和生成的局部评价不替换时钟、真值和控制边界。Paint3D 只收本窗新增评价，TinySAM、AppAgent、Fairy、VideoPoet 不重计已公开核心。Google 年度汇编不计新机制，五条具名替换只收 CSD 的窄差额；无 Books 写入。外部覆盖限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 1,450 项按 BJT 切片；[同期 Research 目录](https://web.archive.org/web/20231221173022id_/https://openai.com/research)与过窗较晚快照均可读 | 已检查 | 限 RSS 和两目录快照，无完整未存档文章保证 |
| SRC-ANTHROPIC | 当前 Research、旧 index exact CDX 两天 HTTP 200 空 | 受阻 | 需当窗有日期的官方技术原件或同期目录 |
| SRC-GOOGLE-AI | [独立机构补查](../_sources/daily-20231223/INSTITUTIONS_PART.md)：Google 月档、DeepMind 出版页 7–8、旧 Pubs 200 真回放在窗前；两站同一年度汇编不计新技术 | 受阻 | 已处理可见入口；历史 Pubs 无本窗可枚举正文，须当期可读目录或有时间的具名原件 |
| SRC-META-AI | 现站/旧 Blog exact CDX 200 空，回核当天 arXiv 榜的 Fairy 作者项目 | 受阻 | Fairy 同核心已证提前公开；缺同期 FAIR Research 目录 |
| SRC-QWEN | 仓库主支两行均窗前；[独核两个工件](../_sources/daily-20231223/INSTITUTIONS_PART.md) 72B-Chat/Int4 主支 12/11 条且无本窗项；Qwen-Audio v2 仅表内分组更正 | 已检查 | 只证已验仓库、工件和修订；取得旧官博原件或其他具名工件再定点恢复 |
| SRC-DEEPSEEK | LLM/Coder 两主支日切无项；[独核两个工件](../_sources/daily-20231223/INSTITUTIONS_PART.md) 67B-Chat/Coder 33B Instruct 主支 7/27 条且无本窗项 | 受阻 | 工件与仓库均已核；需带当期时钟的 Research 或作者技术原发，不以主支判断研究活动为零 |
| SRC-MOONSHOT | 现站、旧官网 exact CDX 两天 200 空；三具名仓主支 12-21～23 页面 200，均显示无提交 | 受阻 | 需有同期日期的消费端技术原件或目录，不能以新站或主支片段代 2023 |
| SRC-TENCENT-HUNYUAN | 按既有暂停，未访问 | 受阻 | 不用于本窗无命中判断 |
| SRC-ZAI | [独立补查](../_sources/daily-20231223/INSTITUTIONS_ZAI_ERNIE.md)：当前 Research 不含 2023，现行版本说明最早可见 2025；ChatGLM3-6B/32K/Base 工件主支 45/14/20 条两天 UTC 日切无项；[#637](https://github.com/zai-org/ChatGLM3/pull/637) 单独成立 | 受阻 | 仅覆盖已读工件和确版修订，缺历史 Research 目录 |
| SRC-BYTEDANCE-SEED | [Seed 2023 分年接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 复核中英文论文及博客四切片，英文论文计数 12，实返 11 | 受阻 | CN 论文和双语博客无实体；不能作同期全量，恢复条件见 §5 |
| SRC-BAIDU-ERNIE | [独立补查](../_sources/daily-20231223/INSTITUTIONS_ZAI_ERNIE.md)：千帆 2023-12 日志的 12-21、12-26 相邻，无 12-22 行；ERNIE 现站和已核 develop 指定日切 | 受阻 | 千帆是产品日志，不替完整同期 ERNIE 研究目录 |
| SRC-XIAOMI-MIMO | [小米发行人资料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)和 MiMo 技术目录：首代 2025-04 | 不适用 | 只限 MiMo 来源 |
| SRC-MINIMAX | 当前 Blog 与旧中文站 exact CDX 两天 200 空 | 受阻 | 同期 2023 技术原件或原始发布目录才可重开 |
| SRC-ARXIV | [当日实榜、主题筛选和五个具名替换](../_sources/daily-20231223/SCREENING.md)；554 个榜位、867 个登记为各自宽集合；右界具名批已审 | 已检查 | 覆盖限定主题及必要确版，不逐条审所有替换，不以 DOI 登记推首发 |

## 3. 候选与判断

首批五项经[独立准入](../_sources/daily-20231223/CALIBRATION.md)；#637 另经[增量准入](../_sources/daily-20231223/EVIDENCE_RECHECK.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DSPy Assertions v1](https://arxiv.org/html/2312.13382v1) | 2023-12-22 | 同一应用约束可进入提示编译，并在运行中触发局部有界回溯；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 Testing 与 Evaluation](../../../../books/part-07-agent/81-workflow.md#testing-与-evaluation) |
| [On Task Performance and Model Calibration v1](https://arxiv.org/html/2312.13772v1) | 2023-12-22 | 变提示与示例的自集成可改变小样本任务得分和置信校准的折中；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 排序、概率校准与放行阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [T-Eval v1](https://arxiv.org/html/2312.14033v1) | 2023-12-22 | 按工具使用阶段分别测量能力，协议及 evaluator 可改变观察到的差距；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Tool 与 Skill 评测](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#tool-与-skill-评测要把失败阶段拆开) |
| [Diffusion Reward v1](https://arxiv.org/html/2312.14134v1) | 2023-12-22 | 用专家视频的条件预测分布提供稀疏环境反馈之外的探索信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件预测的不确定性是一种受任务和示范分布约束的奖励代理，未改变通用反馈职责 |
| [V* / SEAL v1](https://arxiv.org/html/2312.14135v1) | 2023-12-22 | 令问题驱动局部搜索并保留总览和高分辨率证据，改变视觉预算分配；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 输入配置、重渲染与区域搜索](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#输入配置重渲染与区域搜索) |
| [ChatGLM3 #637](https://github.com/zai-org/ChatGLM3/pull/637) | 2023-12-22 | 流式示例改类默认心跳周期，不改变请求 deadline；2 + 1 + 1 = 4 | 深入完成 | 仅报告：确版示例的心跳配置，不证明断流根因及生产修复 |
| [Progressive Diffusion v1](https://arxiv.org/html/2312.13307v1) | 2023-12-22 | 训练共享基座后按去噪时段切分模型和计算容量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 单步成本与阶段网络](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一次求值内部的压缩不等于压短采样轨迹) |
| [Time Vectors v1](https://arxiv.org/html/2312.13401v1) | 2023-12-22 | 用不同时间域的权重差插值或以无标签时域向量转移源任务更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：划定语料权限的时域适配，未证明权重合并的通用时效性 |
| [How to Prune Your Language Model v1](https://arxiv.org/html/2312.13547v1) | 2023-12-22 | 复核 BERT 剪枝训练配方能改变对幅值剪枝基线的否定结论；3 + 2 + 2 = 7 | 深入完成 | 仅报告：具名稀疏运行时/任务组合的基线反证，不能批准通用硬件净收益 |
| [LASER v1](https://arxiv.org/html/2312.13558v1) | 2023-12-22 | 对部署前权重的具名矩阵做验证集择层减秩，可改写任务分数和 loss 的折中；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖任务的权重干预与选择成本，不泛化为低秩压缩部署事实 |
| [Carve3D v1](https://arxiv.org/html/2312.13980v1) | 2023-12-22 | 用同视角回渲误差为多视图生成提供反馈，区分更多 SFT 和代理优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：重建闭环代理及有限人评，不认证几何真值 |
| [SimQ-NAS v1](https://arxiv.org/html/2312.13301v1) | 2023-12-22 | 联合选择超网子结构与静态量化，绑定离线训练、目标机评测与部署约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定超网与分类设置，不外推自回归部署 |
| [Headless-AD v1](https://arxiv.org/html/2312.13327v1) | 2023-12-22 | 把预测从固定分类头换成嵌入，再由当次已枚举动作集约束选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可变臂数的 Bernoulli bandit，不改 Ch26 执行权限 |
| [Critic-Guided Decision Transformer v1](https://arxiv.org/html/2312.13716v1) | 2023-12-22 | 区分观测轨迹回报与期望回报，以 critic 给离线策略训练加约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限任务中的估值与数据支持反侧，不改 Ch26 |
| [Typhoon v1 的评价披露](https://arxiv.org/html/2312.13951v1) | 2023-12-22 | 补泰语 tokenizer 训练分母与具体任务对照，不重计模型方案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：公式与效率表冲突，不采用倍率或吞吐主张 |
| [Temporal Video-Text Alignment v1](https://arxiv.org/html/2312.14055v1) | 2023-12-22 | 区分原 ASR 时间、改写步骤伪标签与人工定位评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同 R@1 口径不合并，不把训练伪段当动作真值 |
| [TagAlign v1](https://arxiv.org/html/2312.14149v1) | 2023-12-22 | 把 captions 拆为图像级对象与属性标签，另验局部分割；2 + 2 + 1 = 5 | 标准完成 | 仅报告：独立定位验证不能由图像级代理标签替代 |
| [LLM-ST v1](https://arxiv.org/html/2312.13585v1) | 2023-12-22 | 用模型最后一个时间 token 推进长音频切片，分开对齐与翻译；2 + 2 + 2 = 6 | 标准完成 | 仅报告：英中有限视频和语音工作点，不推生产时间边界 |
| [DreamTuner v1](https://arxiv.org/html/2312.13691v1) | 2023-12-22 | 用粗主体与细节注意力分别约束参考图像；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限代理与主体适配费用，不改 Ch24 |
| [Align Your Gaussians v1](https://arxiv.org/html/2312.13763v1) | 2023-12-22 | 让图像、多视角和视频教师分别约束动态表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界文本到 4D 评价，不泛化物理动态 |
| [Paint3D v1 当窗评价](https://arxiv.org/html/2312.13913v1) | 2023-12-22 | 同核心窗前已公开，论文补文本到纹理比较与人评；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不重计机制，纹理代理不是光照真值 |
| [LiDAR-LLM v1](https://arxiv.org/html/2312.14074v1) | 2023-12-22 | 显式方位的稀疏跨模态桥，分开描述与定位证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：nuScenes 任务内比较，不授控制安全 |
| [HD-Painter v1](https://arxiv.org/html/2312.14091v1) | 2023-12-22 | 将提示驱动注意、采样重权和后续超分分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：提示与局部结构的双量尺，不推逐像素保真 |
| [NPCD v1](https://arxiv.org/html/2312.14124v1) | 2023-12-22 | 在同一扩散表示里固定粗坐标或附着特征以重采另一侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部控制示例不等几何独立或真值 |
| [Cascade Speculative Drafting v2](https://arxiv.org/html/2312.11462v2#S3) | 2023-12-22 | 重要修订：明确递归内层标志和草稿长度从已有前缀后计起；不重复评分 | 深入完成 | 仅报告：Ch48 已有 exact 验证权，印刷伪代码仍不足以认证 |

## 4. 证据与知识整合

### [DSPy Assertions v1](https://arxiv.org/html/2312.13382v1)

§§3–4 分开声明硬性 Assert 和可降级 Suggest。应用给出失败判据后，编译侧可用失败反馈和修正演示调整提示，推理侧在有限预算内回溯；重试耗尽后硬断言仍失败，软建议可能保留不满足的输出。§5 Table 1 中，HotPotQA few-shot 同编译口径比较未开启与开启 Suggestions：约束通过 65.0% → 82.7%，答案 49.3% → 50.0%，检索 40.3% → 42.0%。新增重试并非等调用成本，不把通过率当任务等幅增益，也不把程序能观测的谓词当外部副作用审计。Ch81 已把可见测试反馈、隐藏回归、结构约束和终局结果分开出账，另区分硬约束与软偏好；本论文是这种分账的一组实证而非新的验收权限。

### [On Task Performance and Model Calibration v1](https://arxiv.org/html/2312.13772v1)

§§4–6 分别改变 prompt template、示例组合与聚合，不以任务指标替概率校准。Flan-T5-large 的短标签小样本任务（3 个随机种子）中，SST-2 由 ICL 到 SICL，任务分 95.22 → 95.63（Table 1），ECE .915 → .945（Table 2），方向相反；Table 2 的 NLU++ ECE .129 → .002，不把 SST-2 的趋势外推。Table 5 的 SST-5 用 8 个模板自集成，任务分 45.75 → 45.12，ECE .403 → .272。校准是所用离散分箱与样本上的概率误差，不是更高置信或开放式生成的放行保证；模板、示例、调用数量与延迟另计，论文不是等预算生产对照。Ch66 已区分排序、概率校准和阈值决策，且明确校准器的容量、可用信息和部署成本；无需为自集成实例增写理论。

### [T-Eval v1](https://arxiv.org/html/2312.14033v1)

§§2.1–2.4 将指令执行、规划、推理、工具检索、理解和复审各拆出测量责任；从 1,500 条原始指令选择 553 条，构造 23,305 个例项，不等于 23,305 个独立真实工作流。Table 1（2023-12-01～10 的模型评价）中 Llama2-7B-Instruct 的 Instruct 项 String 68.7、JSON 0.2，同表 Qwen-7B 28.7、94.2，方向相反。两种出入格式的评价也不同，不能从差额单独剥离模型是否会用工具或 JSON 序列化的因果贡献。阶段评分与完整流程参照另列，不证明工具有权限执行、现实副作用发生或任务终验成功。Ch66 已要求阶段归因和独立终局证据，采用已有论点。

### [Diffusion Reward v1](https://arxiv.org/html/2312.14134v1)

§§4.1–4.2 依据专家视频，估计给定上下文时预测后续视觉的条件熵，将负熵及专家统计归一化用作探索信号，再配独立的新颖度项；这不是稀疏环境成功，也不能认证未来真实。§§5.2–5.5 比较不同预测目标和奖励变体：有任务、模拟阶段及预算差异，成功曲线的十任务实验报告三个种子；五个未见任务仍为模拟器切片。Appendix F 的真实 Franka、Allegro、RealSense 案例是单一抓碗任务 20 条视频（10 示范、10 随机），专家示范用于训练，并非两个独立持出队列；只比较奖励曲线，不是在真机训练策略。模拟任务也有奖励末段回落。专家采集、视频模型和采样、真实稀疏奖都计成本。Ch26 已按代理进展、真实成功和独立控制拆账；本例作为专家分布预测置信的一种训练代理，仅报告，不写 Books。

### [V* / SEAL v1](https://arxiv.org/html/2312.14135v1)

§§3.1、3.3 用总览保留场景上下文，按问题寻找目标或上下文线索，把找到的高分辨率局部和总览交给回答端。Table 5 的 Vicuna-7B SEAL 对 LLaVA*：作者 V*Bench 为 75.3 对 45.0，通用 MMBench 33.1 对 34.4、MM-Vet 27.7 对 30.4；Table 2 的另一组精度 75.39 对 45.02 不混为进一步增长。即使 VQA 模块同结构同数据，是否保留视觉工作记忆也变化，不能把差额全归搜索。Table 3 中搜索步数 4.65 对 BFS 6.62 只在成功定位样本上统计；§5.1 的单 A100 每目标平均约 6 秒也非端到端。搜索失败、额外裁剪和视觉调用均须计入。Ch23 已比较重新渲染与区域搜索、要求保留原信息并计算选择成本；本结果不新增 owner 或普遍收益保证。

### [ChatGLM3 #637](https://github.com/zai-org/ChatGLM3/pull/637)

官方 PR 于本窗 07:51:32Z 公开、07:51:40Z 合入 main，确版 `f53ea7c`。[变更补丁](https://github.com/zai-org/ChatGLM3/commit/9030d0c7fba11bf6fcc8a5bd08f53e117dbbaad9.patch)只为示例进程设置 `EventSourceResponse.DEFAULT_PING_INTERVAL = 1000`；[合入实现](https://github.com/zai-org/ChatGLM3/blob/f53ea7c791cea889cd54b29018ae9791328da4dc/openai_api_demo/openai_api.py) 三个构造均没有显式传 `ping`。合入版 requirements 的 `sse-starlette>=1.8.2` 是下界，不是锁定；[v1.8.2 确版](https://github.com/sysid/sse-starlette/blob/v1.8.2/sse_starlette/sse.py) 默认 15，未传参时取类默认值，`_ping` 路径按秒等待并发送心跳。这里是示例使用该库实现时把心跳推迟，不改服务器 deadline、反向代理 idle timeout 或模型执行；后续依赖实现不能由这个下界保证。#636 用户只报告一次中断，没有同配置代理/客户端/服务端对照或运行回执；未复现，不据注释判故障根因。Ch62 [入口如何看待长连接与 timeout](../../../../books/part-06-ai-infrastructure/62-gateway.md#llm-请求改变传统代理假设)已按层处理流式生命周期；历史实现事实仅报告，不改书。

### [Progressive Diffusion v1](https://arxiv.org/html/2312.13307v1)

§§3–5：先训练共享去噪器，再按时间步分组；对要减算量的组，以 SNR 作为难度线索、结构重要度代理筛选裁剪，并在组内继续训练。Table 1 的 CIFAR10 上，裁剪分支平均 FLOPs 8.14G→6.56G、FID 4.08→3.76；Table 2 的 3.52 不裁剪，是复制同结构后分组续训的另一对照。训练的 4,000 时间步和推理的 100 采样步是不同概念，活动参数/FLOPs 按推理步平均，不包括所有副本驻留、跨阶段加载和实际延迟。Ch24 已区分阶段专家与压短轨迹、活动和驻留费用；本例不需再写普遍论点。

### [Time Vectors v1](https://arxiv.org/html/2312.13401v1)

§4.3 同一基座在不同时间片微调，权重差的插值可用区间两端模型，不是只用过去的在线推演。§4.4 的类比用目标时段与来源时段的无标签文本所得 LM 向量，与来源任务向量组合；正文一处说仅来源时段，但公式与总结明确消费目标时段的无标签文本。系数由实验扫描，单独缩放来源权重也可能得益；不是自动选择新的生效版本。§4.5 Table 3 T5-small 在 WMT 的最佳单年、均匀合并和所有年份同训 PPL 分别 34.45、34.70、29.17。旧/新时段分别验收，算入各时段微调及扫参成本，不能视为不接触目标信息的通用事实更新或检索替代。不新写 Books。

### [How to Prune Your Language Model v1](https://arxiv.org/html/2312.13547v1)

§§3–4：不同目标稀疏率需要不同的渐进剪枝和学习率时钟；蒸馏与是否剪 embedding/head 也改变配方。Table 7 的 BERT-base、10 epoch、97% 下，SQuAD F1 的 GMP 对照 59.6→81.3；配方不只改一项，且 Table 8 的 30 epoch、97% 同任务 oBERT 86.0 大于 GMP 85.4。三个种子的作者 GMP 均值与文献基线不保证每项等训练成本。Fig. 2 的 DeepSparse 推理限四核 EPYC、batch 32、长 384；进一步剪 embedding/head 没见显著额外吞吐增益，不能把每个逻辑非零减少当服务加速。仅报告配方改变简单方法的基线地位，不改书。

### [LASER v1](https://arxiv.org/html/2312.13558v1)

§5 / Tables 1、3 与 Appendix C/E：在验证集按模型和任务择层、矩阵类型及 rank，再在留出集评价；截断的是原矩阵，不是训练另一个低秩 adapter。GPT-J 的 CounterFact 在 §5.1/Fig. 2 的 top-1 是 13.3%→24.1%，Table 1 同名行报 13.1%→24.0%，不混用；App. C/Fig. 8 过度降秩的退化用 top-10 展示，不是同一条 top-1 曲线。Table 1 有 accuracy 升而 held-out loss 变差的格。Hotpot 的 App. A 与 Table 1 用的 App. E 要区分原数据划分和过滤重组再切内部集，未证实体隔离或预训练未知；替代幅值裁剪在 Appendix D 的单样例也能显示改进，不能独证奇异方向的机理。受测单层干预和选择预算不认证任意 task/模型压缩、服务节省或知识被永久修复。仅报告。

### [Carve3D v1](https://arxiv.org/html/2312.13980v1)

§§3–5：用生成的多视角图像重建 NeRF，在同一视角回渲并和输入生成图比较，作为 MRC 反馈；训练含 KL 参考、选择低初始代理分的提示，以及重复采样。Table 1 的 DreamFusion 414 提示 × 4 个配对噪声样本，base / 100K SFT / RLFT 的 MRC 分别 .0892 / .0685 / .0606；仍是训练所用代理而非独立真实几何，人评只对 base 的 20 个未见提示。App. C 所述生成训练提示的特征从该测试分布的排序提取，不能称严格不接触测试分布；48×A100 的重建与更新按作者设定另计，不把训练协议间的步数当同预算。Ch24 已要求多路生成反馈与终态证据分开，本例不新增跨任务的代理采用保证。

### [Cascade Speculative Drafting v2](https://arxiv.org/html/2312.11462v2#S3)

同期 Replace #532；[v1 Algorithm 1](https://arxiv.org/html/2312.11462v1#S3)已提出同一纵向/横向级联，v2 递归显式传 `isFirstCall=False`，并用扣掉已有 prefix 的新 token 数与本轮上限比，调整返回与概率列表约定。按旧图实现时，已有长 prefix 会误占预算；内外层也需要不同的 leniency 处理，不是只换符号。两版仍在满足看似接受的条件时退出，补采样又只印分布差；不得由注释补出正部、归一及全通过分支、或宣布 v2 exact。§6 的 0 temperature / FLAN-T5 工作点和 T2 的 SWI（按模型大小或既有调用数据归一）不代任意温度下的分布验证、实际墙钟或服务提速。[Ch48 Exact Acceptance](../../../../books/part-05-inference-system/48-speculative-decoding.md#exact-acceptance-机制)已给目标分布和拒绝修正规则；保这一版本澄清，不将有歧义的伪代码写入 Books。[独立两版核验](../_sources/daily-20231223/REVISION_REVIEW_CSD.md)已消费。

### [SimQ-NAS v1](https://arxiv.org/html/2312.13301v1)

两端同期榜 New #4。§3 用轻量预测器和目标机实评迭代选择子网深度、head/FFN 与静态 PTQ 策略，受测权重/激活为 INT8 或 FP32。§4.1 Fig. 3 在相同 BERT SST-2 超网上比较只搜量化与联合搜索，类似准确率可得到更小模型；Fig. 1 是另一目标，Xeon 上单样本同准确率参考全线性 INT8 的归一时延为 2.20×，不和尺寸消融合并。BEiT-3 时延目标的最高准确率点反而更慢，作者报告比基线慢 1.06×。超网准备、校准、候选实评和预测器开销另计，不把不同 Xeon、模型、目标或分类前沿并成自回归服务结论。Ch49 不改，复用[原独立回执](../_sources/daily-20231223/CALIBRATION_SEARCH_SEGMENTATION.md)及[精确增量](../_sources/daily-20231223/CALIBRATION_MODEL_DATA_CONTRACT.md)。

### [Headless-AD v1](https://arxiv.org/html/2312.13327v1)

同期 New #20。训练随机化可用动作的正交编码，预测动作嵌入；评估时动作映射在回合内固定，最终近邻只从完整枚举的当前集合中选。UCB 既产 170,000 条各 300 步的学习轨迹，又作对照。Fig. 1 在 4–20 臂比较奖励偏向转移，Fig. 2 才测训练最多 20 臂到测试 50 臂；每配置 500 个 bandit、3 seed。推理仍付候选、历史与近邻的成本，未证明训练从未见过的动作语义、交互前适配、任意重分配映射或物理执行权限。Ch26 已区分动作表示、真实执行和权限，该玩具反例只用于本报告。

### [Critic-Guided Decision Transformer v1](https://arxiv.org/html/2312.13716v1)

同期 New #155。§5/Algo. 1 保留轨迹 RTG 作策略条件与行为动作回归，另用离线学出的 critic 约束训练损失；不是用真值重标 RTG 或部署时重选。按 v1 Eq. 2 印式，`u=(R-μ)/σ` 且 `τ_c=.7` 时，高于 μ 的样本该项权重 .3、其余 .7，不把文字描述直接当“高回报样本获得更高权重”。Fig. 3 双臂、5 seeds 每组 1,000 回合，D4RL 是每组 100 回合的独立设置；T2 delayed reward 的 Hopper Medium 65.9→78.1，而 HalfCheetah Medium-Replay 40.9→40.2。期望只来自有限离线人口和学到的估值；无新分布真实回报校准，也不由此保证 stitching、闭环控制或安全。[两项独立确版回执](../_sources/daily-20231223/CALIBRATION_ACTION_VALUE.md)。

### [Typhoon v1 的评价披露](https://arxiv.org/html/2312.13951v1)

同期 New #232。早于本窗的 HF Git 确版已有 Mistral 7B 泰语适配、2.62 声称及基准图链接，但版本时钟本身不证当时公开。只收论文给出的独立评价：§3.2 加 5,000 泰语子词、约八百万 tokenizer 训练例；T3 ThaiExam 的 Typhoon/GPT-3.5 均值 .442/.460，其他任务双向变化，不概括成等同 GPT-3.5。式 (1) 印为本模型 token 数/GPT-4 token 数，却把表的 262% 称效率更高；无相同文本原计数不采用倍率，更不是 wall-clock。词表、数据、续训、后训练不能全归一个变量；Ch11 已要求多语分母与回归，暂不新增 Books。

### [Temporal Video-Text Alignment v1](https://arxiv.org/html/2312.14055v1)

同期 New #265。§3 先把 ASR 改写为步骤，经“步骤到原话、原话到时间”近似定位，再用视觉训练收窄伪段；不拿同一视文相似直接充独立时间真值。固定 InternVideo，T1 ASR 替换使旁白 HTM-Align R@1 60.4→63.8，步骤 HT-Step 反由 36.1→35.9；T3 加步骤监督分别到 69.9/46.7，T4 是仅步骤的伪标签消融，不能拼。ASR、模型改写过滤、训练与独立人标付费；定位对象不是经验证执行边界。Ch23 已区分时间锚及生成再标签。

### [TagAlign v1](https://arxiv.org/html/2312.14149v1)

同期 New #290。§§3–4 的同源 caption 提取对象/属性 **图像级** 标签，使用池化 patch 与冻结文本向量施加辅助分类，非像素真标。T2 同 CC12M 属性增量使 RefCOCOg mIoU 18.59→23.69；T5 LLM/NLTK 固定 20k 标签，Tag2text 词表更小，不能混口径；T6 的 asymmetric 在 IN300 31.7 略过默认 31.5，Fig. 6 有漏标/错标。保标签生成过滤、模型训练与单独定位测试的费用，不用总体提升认证每处定位。详见[非作者确版](../_sources/daily-20231223/CALIBRATION_MODEL_DATA_CONTRACT.md)，不改 Ch23。

### [LLM-ST v1](https://arxiv.org/html/2312.13585v1)

New #106。§2.4 以最后时间 token 决定舍弃已处理前缀后下一段的起点，仍逐次处理 30 秒窗口，允许附旧文本。T6 长视频作者方法/商业级联 BLEU 37.6/41.0、COMET 82.8/81.8；T7 相比 Whisper 的时间 F1 86.52/80.71，是另一对照。35 个平均约两分钟的英中视频片段不证无限上下文、跨片错误可控或生产总成本。Ch23 不改。

### [DreamTuner v1](https://arxiv.org/html/2312.13691v1)

New #140。§3–4 分开压缩的主体读出与参考细节注意力；T1 同单张参考里 CLIP-T .281 低于 MasaCtrl .296，CLIP-I .767 低于 DreamBooth .788。§4.4 的过强参考可能损失编辑性，只是局部示例。编码器训练和每主体适配 800–1,200 步都计成本；可插拔的细节模块不使整体免训。Ch24 不改。

### [Align Your Gaussians v1](https://arxiv.org/html/2312.13763v1)

New #166。§3–4 用图像监督单帧外观、视频监督运动、多视角监督跨视点表示；仍须拟合动态高斯和形变。App. E–F 人评只看运动前景；300 固定 prompt 的 4D-stage R-Precision 81.7 低于 MAV3D 83.7，且本量尺不测时间一致性。App. C.9 项目页资产另两阶段加训，不代表论文对照本身；多教师、优化和渲染各付费。只报告生成取舍，不认证真实物理环境或反馈。

### [Paint3D v1 当窗评价](https://arxiv.org/html/2312.13913v1)

New #219。窗前公共推送绑定的[作者确版](https://raw.githubusercontent.com/OpenTexture/Paint3D/9adbb85e3b4eab0793fd75f30c4a77a8623a1e87/README.md)已含深度条件、多视图融合、UV inpainting 和 UVHD，无量化表。本窗只取 §4.2/T1 文本条件的 Text2Tex 38.93/7.94 与 Paint3D 27.28/4.81（FID、以 10^-3 为单位的 KID）；60 网格、30 人的质量/提示评分不是光照材质真值，不并入图像条件 T2。多视角和两个 UV 模型仍有成本；不重计机制，不改 Ch24。

### [LiDAR-LLM v1](https://arxiv.org/html/2312.14074v1)

New #273。§3 的 BEV 桥按六视向表示，§4.6/T4 的 MLP/加 QTrans/再加 VPE BLEU-4 为 11.37/15.41/19.26，属于描述消融。T2 的 Car BEV mIoU 14.3 缺同表基线，与附录 T7 不同 Car 值未获相同评测身份，不合并；5/19 类分类也不代定位。构造语料和阶段训练成本仍在，nuScenes 不替真实控制验证，Ch23 不改。

### [HD-Painter v1](https://arxiv.org/html/2312.14091v1)

New #276；同窗另有公开主支说明，合计一个家族，不把 Git 作者时间当公开日。§§3–4/T2 的 10,000 个 MSCOCO 2017 triplets 中，RASG 单用/组合的 Acc 62.0/61.4，CLIP 25.85/26.34，代理方向相反；细层注意也增加成本而未获益。超分是后阶段，2K 不推出未编辑区域逐像素保真或端到端提速；不授同期代码运行或新 Books 结论。

### [NPCD v1](https://arxiv.org/html/2312.14124v1)

New #281。窗前公共确版只含题名和占位。§§3–4/Fig. 3 分开点坐标的粗形状和含局部几何/外观的特征，在固定一侧时生成另一侧。T2 无条件 SRN Cars 的 SSDNeRF/NPCD FID 为 11.08/28.38，不是同解耦约束的排名；Fig. 3 的控制演示不证明几何真值。Point-NeRF、联合扩散、渲染均计费用。七项证据见[独立确版](../_sources/daily-20231223/CALIBRATION_SEVEN_VISION_SPEECH.md)。

## 5. 缺口与下一步

- [最后七项](../_sources/daily-20231223/CALIBRATION_SEVEN_VISION_SPEECH.md)已落稿并经日级复核。Paint3D 只收 T1；HD-Painter 的论文与同窗公开说明不双计，NPCD 早期题名不代本窗技术原文。五条具名替换已对读，CSD 窄修订复核，其余为重复/说明更正，不逐篇读 213 条 Replace。LASER 的表图口径已修；Fairy 只在取得能改变评价的实质新证据时重开。
- ChatGLM3 #637 独立证据和仅报告已通过。已核 AppAgent 确版早仓与 VideoPoet 排除见来源记录；如发现首次公开日期明确且足以改变机制或评价判断的 AppAgent 历史正文，只重查该差额。
- **本窗终态保留项**：以下机构缺档不用于正面证据、不进入 Books，不支撑无遗漏或性能、安全保证。Anthropic、Meta、Moonshot、MiniMax 仅在取得同窗有日期具名正文或历史日档时定点重开，混元维持暂停。Seed 分年接口不含完整题名/日期，等待带同期日期的官方实体、可重放目录或作者正式正文，再从 [机构查询记录](../_sources/daily-20231223/SCREENING.md#机构及追加来源)定点重开，不据残缺结果判断零命中。
- [Google、Qwen、DeepSeek 的独立机构核查](../_sources/daily-20231223/INSTITUTIONS_PART.md)已消费。Google 只随可枚举当期 Pubs 或具名论文恢复；Qwen 随旧官博原文/具名其他工件；DeepSeek 随公开原件或历史 Research 目录。可见工件、窗前页面及年度回顾不构成未存档发布不存在的证据。
- [Z.ai 与百度独立机构核查](../_sources/daily-20231223/INSTITUTIONS_ZAI_ERNIE.md)已消费；仅在同期 Research 目录或带作者、版本和公开日期的具名研究原件出现时恢复相应来源。不把有限工件、产品日志空段或现行站当正面证据、Books 或站级无遗漏依据。
- TinySAM 的 arXiv #183 当窗成立，同核心却已经在 [BJT 12-21 20:04 的公开合入](../_sources/daily-20231223/TINYSAM_PUBLIC_CLOCK.md)披露，原图也已列 1.78→0.93s。v1 T2 新披露的实验条件和小幅 mIoU 反退留[确版对照](../_sources/daily-20231223/SCREENING.md#tinysam-公开时钟交叉核对)，不依此重计同核心，不迁两日候选，不改 Books。
- 已消费[动作与回报](../_sources/daily-20231223/CALIBRATION_ACTION_VALUE.md)和[模型配置与视觉数据](../_sources/daily-20231223/CALIBRATION_MODEL_DATA_CONTRACT.md)确版回执。Typhoon 只保论文项目级对照，若取到带公开时钟且含同配置或原表的更早原件才重开评价归属。其余普通排除按[主题近邻](../_sources/daily-20231223/SCREENING.md#右界主题近邻二次筛选)分层抽核，不把宽榜当候选队列。

## 6. 复核

复核者：Bernoulli（非本日报作者）

结论：通过

[日级独立回执](../_sources/daily-20231223/TERMINAL_REVIEW.md)记录独立重放 arXiv 右界与当窗 OpenAI Research、核实两份 arXiv 原件的有序榜位、七个普通排除样本与五个具名替换。25 项候选与证据一一对应；原有独立回执复用，最后七项只复核报告如何落实，不重复审原稿。五项已有覆盖、二十项仅报告，无 Books 写入；机构缺档已按 §5 隔离，不作未发布或无遗漏结论。V3 格式与一致性校验通过，非语义复核替代。
