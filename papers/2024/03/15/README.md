# Daily Research — 2024-03-15

**规范：** V3
**窗口：** 2024-03-14 ～ 2024-03-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:12:47+08:00

## 1. 结论

同样是省 attention/MoE 的计算和状态，要先问改变了什么。ScatterMoE 保留原路由，用索引消掉一部分 expert 输入物化；CHAI 则在已有 MHA checkpoint 上近似共用注意力分布，只删冗余 K、保留每头 V，必须另验输出及请求前后两段成本。Ch15 已把 CHAI 与训练时固化的 GQA/GTA 区分开，新增段落写后核对通过。ScatterMoE 的执行边界已有 Ch49 承载。

预训练的高 token 工作点可用留出点验预测，但不能拿训练 FLOP 当 serving 节省；继续预训练须同时看旧分布保留、新分布适应和回放挤占。LiveCodeBench 让训练截点之后的同窗对照与不同代码能力分开；文本质量、社交 agent 的结果则分别表明，更好的代理分数不保证最终目标排序。

按材料家族计，20 项首次公告、3 项重要修订；19 项完成标准审阅、4 项完成深入审阅（整合 1 项、已有覆盖 2 项、其余仅报告）。宽榜条目数不是候选数；检索限制及独立终审见 §5–6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 在 March 13/18 两侧夹定 March 14。 | 已检查 | 仅公开 RSS 可见切片，无窗内命中。 |
| SRC-ANTHROPIC | [官方 News](https://www.anthropic.com/news?subjects=alignment) 对读 March 13/19 条目；Haiku 原页 datePublished 与显示日期均为 March 13。 | 已检查 | 无本窗新增。 |
| SRC-GOOGLE-AI | Google Research March 月份切片与 DeepMind Research p8–9 的同月卡片；查原页 Cappy、SIMA、TacticAI。 | 已检查 | Cappy 是 2023 论文解读；SIMA、TacticAI 官方日分别为 March 13 与 19。 |
| SRC-META-AI | 独立回读 [官方 Blog p8](https://ai.meta.com/blog/?page=8) 同页可核 02-15 V-JEPA 和 03-20 SceneScript；检查 FAIR/模型主题。 | 已检查 | p9 的返回顺序异常，不作为日期依据；p8 只覆盖可见历史切片。 |
| SRC-QWEN | [旧官方 Blog p8](https://qwenlm.github.io/blog/page/8/) 可见 February 4 的 Qwen1.5 与 March 28 的 Qwen1.5-MoE 夹定窗口。 | 已检查 | 无本窗命中。 |
| SRC-DEEPSEEK | [DeepSeek-VL 官方记录](https://github.com/deepseek-ai/DeepSeek-VL) 的 March 11 家族发布及后续记录，配合当日 arXiv 机构/题目线索。 | 受阻 | 现入口未取得 2024-03 可分页技术序列，组织 API 限频。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 到可见最早 2024-05-29；[官方组织](https://github.com/MoonshotAI) 与当日作者题名线索。 | 受阻 | 当前可见列表截不到 3 月，组织 API 限频。 |
| SRC-TENCENT-HUNYUAN | 用户暂停；未扫描、未通过替代入口重开。 | 受阻 | 用户授权边界，非历史不存在或访问失败；仅明确恢复后处理。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 当前论文目录与 [release notes](https://docs.z.ai/release-notes/new-released)。 | 受阻 | 当前目录无可用旧日期分页，组织 API 限频。 |
| SRC-BYTEDANCE-SEED | 英文 [Research](https://seed.bytedance.com/en/research)、[Paper](https://seed.bytedance.com/en/public_papers) 的 2024 API：paper 0/20/40 实际 47 条，blog 0/20 实际 2 条，均到 has_more=false。 | 受阻 | 返回条数小于服务器 total（paper 52、blog 31），非全量历史覆盖；具名邻项非本窗。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/) 与 [ERNIE release](https://github.com/PaddlePaddle/ERNIE/releases) 的可见技术条目。 | 受阻 | 现入口未覆盖 2024-03；不记为零命中。 |
| SRC-XIAOMI-MIMO | [小米 IR 报告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 与 [MiMo 原仓](https://github.com/XiaomiMiMo/MiMo) 定位其首个开源推理模型 2025-04。 | 不适用 | 仅指 MiMo，不涉及更早的非 MiMo 研究。 |
| SRC-MINIMAX | [英文站](https://www.minimax.io/blog)、[中文站](https://www.minimaxi.com/blog)、[组织](https://github.com/MiniMax-AI) 与 [abab 官方 News](https://www.minimax.io/news/abab7-preview-release)。 | 受阻 | 现技术目录及 2024 新闻原件没恢复到 3 月，组织 API 限频。 |
| SRC-ARXIV | [官方 3 月 14 日 cs/new 留档](https://web.archive.org/web/20240314041940id_/https://arxiv.org/list/cs/new) 的 New/Cross/Replacement 为 436/50/277 行。按类别主题收窄、浏览别名、消重并定点比对修订。 | 已检查 | 不等于全部分类的召回、全球首发或不漏稿保证。 |

实际查询、筛选和重开依据见[本日来源记录](../_sources/daily-20240315/SOURCES.md)。未触发额外会议公开批次或版本/协议入口；不用 Catchup，不扫描每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LiveCodeBench](https://arxiv.org/html/2403.07974v1) | 2024-03-14 | 题目公开日与同一测窗帮助识别曝光的可疑收益，分测生成、修补、执行、输出预测。2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期竞赛套件，污染证据为条件诊断。 |
| [CHAI](https://arxiv.org/html/2403.08058v1) | 2024-03-14 | 已训练 MHA 可到请求初段再决定共享评分，但 cache 只去冗余 K。2 + 2 + 2 = 6 | 深入完成 | 整合：MODEL-MULTI-HEAD-ATTENTION [Ch15 GQA/GTA 后](../../../../books/part-02-model/15-multi-head-attention.md#一个-gqa-分组例子)。 |
| [Mechanics of Next Token Prediction with Self-Attention](https://arxiv.org/html/2403.08081v1) | 2024-03-14 | 单层受限训练中，最后 token 索引的优先级图把选取与组合分成两个权重成分。2 + 1 + 2 = 5 | 标准完成 | 仅报告：特殊单层及训练假设。 |
| [BAGEL](https://arxiv.org/html/2403.08140v1) | 2024-03-14 | 轮换用轨迹产指令、用指令重走轨迹并检索为示范，弥补少人工示范时的执行偏差。2 + 2 + 2 = 6 | 标准完成 | 仅报告：小型受控环境，标签和执行错误未由自举证明已解。 |
| [ScatterMoE](https://arxiv.org/html/2403.08245v1) | 2024-03-14 | 把分组 gather 放入 expert linear，并让两侧 layout 独立，保留原路由而少复制。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49 MoE 执行计划](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从-routed-activation-materialization-到-indexed-execution)。 |
| [CoPa](https://arxiv.org/html/2403.08248v1) | 2024-03-14 | VLM 选出的任务相关部件约束落到 6-DoF 姿态，再由几何规划消费。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限实机侧证，不扩成通用闭环。 |
| [GPST](https://arxiv.org/html/2403.08293v1) | 2024-03-14 | 用代理表示和 hard EM 让无金标树的成分归纳与因果 LM 并行训练。2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部结构模型，不替代通用 Transformer。 |
| [StreamingDialogue](https://arxiv.org/html/2403.08312v1) | 2024-03-14 | 将可回看历史换成学习的回合结束表示，以稀疏保留交换质量和驻留。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限于对话格式和局部质量/开销对照。 |
| [CoIN](https://arxiv.org/html/2403.08350v1) | 2024-03-14 | 分测连续指令 tuning 后的输出遵守和重述知识题，任务退化不自动等于知识删除。2 + 1 + 2 = 5 | 标准完成 | 仅报告：问题改写与回答格式仍是混杂。 |
| [SMART](https://arxiv.org/html/2403.08370v1) | 2024-03-14 | 固定样本预算时同时选代表任务、任务占比与去冗余样本，验证更广覆盖不总更好。2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖数据与开发评价。 |
| [SingDiffusion](https://arxiv.org/html/2403.08381v1) | 2024-03-14 | 噪声端点 epsilon 参数化丢失初始方向信号，单独训练 x-predictor 做首步而不重训后续去噪器。2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像 VP 端点和有限采样器。 |
| [Language models scale reliably with over-training and on downstream tasks](https://arxiv.org/html/2403.08540v1) | 2024-03-14 | 将近 compute-optimal 小试验外推到高 token/参数比例和下游均值，并以留出点验证。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：WORLDVIEW-SCALING-LAW [Ch7 可检验外推](../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推)。 |
| [Readi](https://arxiv.org/html/2403.08593v1) | 2024-03-14 | 逐步问模型改为先给结构环境完整候选路径，由实例化错误触发局部编辑。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定结构化问答的可观察反馈。 |
| [Online IPO / IPO-MD](https://arxiv.org/html/2403.08635v1) | 2024-03-14 | 对比目标、采样器和偏好来源分账；self-play 期望梯度与混合策略驻点是不同结论。2 + 2 + 2 = 6 | 标准完成 | 仅报告：实验采样、正则和评价，不使离线 IPO 等同通用 RLHF。 |
| [Do Language Models Care About Text Quality?](https://arxiv.org/html/2403.08693v1) | 2024-03-14 | 人审可读性与相同训练步数下的下游排名反转，不能只按代理筛数据。2 + 1 + 2 = 5 | 标准完成 | 仅报告：低资源语言的小范围编码器结果。 |
| [Implicit Regularization of Gradient Flow on One-Layer Softmax Attention](https://arxiv.org/html/2403.08699v1) | 2024-03-14 | 分开训练 K/Q 的受限梯度流隐式范数为核范数；相同乘积形状不意味相同极限。2 + 1 + 2 = 5 | 标准完成 | 仅报告：可分性、收敛与初始化限制。 |
| [SOTOPIA-π](https://arxiv.org/html/2403.08715v1) | 2024-03-14 | 模型筛分训练收益用真人重新量度，模型与人评的差可随训练扩大。2 + 2 + 2 = 6 | 标准完成 | 仅报告：角色扮演评测，不移植为一般安全或现实能力。 |
| [Bootstrapped Preference Optimization](https://arxiv.org/html/2403.08730v1) | 2024-03-14 | 以受控减弱视觉信号时的模型回答当偏好反例，区分减少视觉依赖错误与只训练正确例。2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部多模态后训练，不认证视觉事实。 |
| [Simple and Scalable Strategies to Continually Pre-train Large Language Models](https://arxiv.org/html/2403.08763v1) | 2024-03-14 | 回热、重衰减与同预算回放联合改变新旧分布取舍，在两种迁移强度复测。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部模型验证，不写通用回放比例。 |
| [VLOGGER](https://arxiv.org/html/2403.08764v1) | 2024-03-14 | 分解多解的声音→动作与姿态→连贯图像，验证中间控制和时间损失的作用。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限人物合成，非可干预环境转移。 |
| [CacheGen v2](https://arxiv.org/html/2310.07240v2) | 2024-03-14 | 单次加载选择扩为逐块流式选择，新增动态链路及 TTFT 违约对照。重要修订，不重复评分。 | 深入完成 | 仅报告：抽样网络和质量-时延条件下的验证。 |
| [AMSP v2](https://arxiv.org/html/2311.00257v2) | 2024-03-14 | 补状态分片依赖、梯度 ready hook 和 overlap 消融，校验规模扩大后具体失速点。重要修订，不重复评分。 | 深入完成 | 仅报告：具体实现与 A800 集群验证。 |
| [SeeAct v2](https://arxiv.org/html/2401.01614v2) | 2024-03-14 | 清洗并视觉验证样本，明示每 split 30 任务的元素定位对照并更新数值，旧新版结果不混表。重要修订，不重复评分。 | 深入完成 | 仅报告：协议修订不保证网站通用执行或安全。 |

## 4. 证据与知识整合

### [LiveCodeBench](https://arxiv.org/html/2403.07974v1)

v1 §2–4、T1、§5.1/Fig.1、§7：保存题目发布日期及题库版本；如比较模型，用相同可比题窗，勿将每模型自选时段分数拼榜。DeepSeek-Instruct-33B 在其公开截点前后题窗与其他模型的相对趋势，提示旧题暴露风险；时间切分同时改变难度、平台等，训练结束未知，也不能排除早见同题衍生内容，不能据此证明某条训练样本已见或题库无污染。生成、自修、执行和输出预测分测；可执行判定不测真实工程维护，测试有限覆盖不等于所有代码行为正确。

### [CHAI](https://arxiv.org/html/2403.08058v1)

v1 §3.2–3.5/Fig.8–10、§4.1–4.5：各层用 1,024 个 C4 样本定组数，跑最初五个 token 后由注意力激活确定本请求分组，余下阶段不重分组。相似头复用代表 Q/K 的评分分布，每头仍乘本头 V，cache 减的是部分 K。替换 V 的消融导致额外准确度下降，不能把 CHAI 当 whole-head pruning 或训练中共享 K/V 的 GQA。五数据集上的精度代价随选项/模型而变；LLaMA-7B/V100/xFormers 的 2,048 长度 TTFT 图注约 1.73×、正文 1.72×，计时计入聚类，次 token 口径不计。21.4% 是同模型在该研究中的 **KV cache** 最大降幅，不是整模型显存；部署精度、并发和服务 SLO 不由此授权。

Ch15 新增段落后，未写该段的本日报作者对照原文 §3.2–3.5、Fig.8–10、§4.3–4.5/Table 4，复读 GQA/GTA、CHAI 与后续参数/KV 公式，确认保留所有 V、请求内冻结、丢弃 K 后不会自然恢复。最后一项是执行边界推断，并非原文实现在线回退。

### [Mechanics of Next Token Prediction with Self-Attention](https://arxiv.org/html/2403.08081v1)

v1 §2/Assumptions、Fig.3、§3/Thm.1：按最后 token 构造数据诱导的优先关系图，训练中发散的方向成分压低低优先级 token，有限成分在最高优先级 SCC 的可用 token 中作软组合，有环时也不必假设每组只有一个正确 token。结果限定于单层、固定表示与 readout 条件及优化假设；合成案例验证方向与有限分量，不识别深层实际知识所有权或任意 LLM 的检索方式。

### [BAGEL](https://arxiv.org/html/2403.08140v1)

v1 §3–6、§7–8/Tables 1–3：轨迹产合成指令、agent 再依指令生成下一轮轨迹，最终检索可描述的轨迹作当前示范，没有微调策略。MiniWoB++、ToolQA 对照零样本 ReAct，并分看迭代轮数和执行失败；收益限定为模拟环境，生成回环与逐请求示范本身开销不免。不能证明示范正确、未见 API 泛化、权限及真实副作用已经解决。

### [ScatterMoE](https://arxiv.org/html/2403.08245v1)

v1 §2.2/Alg.1–3、§3/Figs.4–7：按 expert 排的是路由索引，按索引 gather 原输入时立即算 grouped linear；中间可用 grouped 输出，末端按原 token reduce，仍有排序、offset、部分中间驻留与 top-k 合并。单 A100 单层对照包括 32 experts、top-4 和 61,440 tokens；1.5B、8×A100、2,048 token、有效批 256、100 步训练中作者报相对 MegaBlocks +38.1%，但两路径 microbatch/累积步不同。单层推理不等于整模服务；生产精度、并发与 SLO 未比。不能把 10 月新增 Mixtral 对照倒填到 v1。Ch49 已明示按同路由 indexed gather/reduce、临时状态及 fallback 取舍，未重复写书。

### [CoPa](https://arxiv.org/html/2403.08248v1)

v1 §III–V：分离“怎么抓”与“抓后如何放置/对齐”，按任务先选部件，再由深度和几何将之变成姿态约束交给低层规划；不是 VLM 直接产生电机控制。有限实机案例、部件及规划对照支持约束接口，复杂部件和 2D VLM 的 3D 不确定仍可造成失败；不授连续扰动、物理安全或任意操作的可靠性。

### [GPST](https://arxiv.org/html/2403.08293v1)

v1 §3–4/Tables 1–4、§6：成分模型归纳树并产表示，因果生成模型用代理表示，按 hard-EM 组织两者使训练并行，而不依赖金标树。约 9B OpenWebText token 与同量级 GPT‑2 对照验证语言任务及语法归纳；结构和目标共同改变，不能从结果反推任意语料唯一可辨识的句法或在线解析速度。

### [StreamingDialogue](https://arxiv.org/html/2403.08312v1)

v1 §3 的训练掩码与 SMR/LMR、§4/Tables 2–4/Fig.7：旧话语压入结束 token 表示，近回合保显式内容，重建与唤回训练检查不同信息损失。PersonaChat/MSC 的生成及重建指标不证明任意历史细节保真。论文 A100 下 2,048 输入长度、对 dense recomputation 的局部单 token 测量，不等同动态 serving；不能省掉训练和结束标记处理。200K utterance 只是潜力推算。

### [CoIN](https://arxiv.org/html/2403.08350v1)

v1 §4–5/Tables 2–4：8 类任务顺序训练，逐阶段与最后阶段核指令遵守，再用多选一般知识测同一任务相关内容；降幅不同，说明不能只凭原任务判断参数知识已删除。问题改写和回答空间变了，差值不是纯知识/纯遵循贡献。MoELoRA 是该顺序下的缓解分支，不证适合任意任务序列。

### [SMART](https://arxiv.org/html/2403.08370v1)

v1 §2–4/Tables 1–3：在 FLAN 类任务的表示上用次模目标决定权重/代表子集，再挑任务内的样本；比较等权/按规模混合以及不同预算、子集规模。预算紧时集中于代表任务可以比摊薄有效，但选样依赖表示/相似估计和开发任务；样本等量不是 token 或训练时长等量，不成为通用配方。

### [SingDiffusion](https://arxiv.org/html/2403.08381v1)

v1 §3.2–3.4、§4/Tables 1–2：在所设 VP 条件下，纯噪声端点 epsilon 表示的转换分母和方向信号消失；作者另训一个条件 x-predictor 补首步，后续走已有 checkpoint 的 DDIM。方案并非零训练或同时解决另一端点；SD1.5/SD2.0-base、50 步、CFG 7.5，亮/暗定点每 prompt 100 样本及有限 FID 只支持局部修正，设备/部署精度、并发/SLO 账未作为端到端验收。

### [Language models scale reliably with over-training and on downstream tasks](https://arxiv.org/html/2403.08540v1)

v1 §2.3–2.5、§3、§4/Figs.1、5、§6：以训练 FLOP 与 token/parameter multiplier 拟合 loss，再作经验映射预测固定任务套件平均 top‑1 错误。104 个 11M–6.9B 模型、三语料的训练中，以目标训练 FLOP 约 1/300 的试验预测 1.4B/900B 与 6.9B/138B 的 C4 loss，作者报约 0.7% 相对误差；平均下游预测需更多算力，单项可偏离均值。不要把配置试验总成本、倍率和实际部署经济性混用。Ch7 已覆盖联合外推、两段代理误差与训练/部署不同预算边界。

### [Readi](https://arxiv.org/html/2403.08593v1)

v1 §4、§5/Tables 1–3：模型提出路径、由有 schema 的 KG/表执行器实例化，失败再反馈并编辑。初稿损坏/空草案/禁编辑把初稿与编辑效用分账，但不能排除可执行而语义错的路径。五套结构化 QA 只支持该反馈粒度；调用量、token 和尾成本不同，没测生产负载。

### [Online IPO / IPO-MD](https://arxiv.org/html/2403.08635v1)

v1 §4–5、§6/T2、Appendix C：固定数据采样的求导语义下，当前 policy 取两样本，训练所得 pairwise preference model 标注；**期望**梯度与 Nash-MD-PG 自对弈端点对齐。正 β 的几何混合策略驻点关系不等于更新梯度相同，实际采样也不同。原文从 SFT 起点、用 TL;DR 人类偏好训模型，用 PaLM2 作 judge，XSum prompts 侧比和三 seed；不认证真人效用、任意数据及离线 IPO 的普遍等价。Rollout 与标注仍要付费。

### [Do Language Models Care About Text Quality?](https://arxiv.org/html/2403.08693v1)

v1 §4–5/Tables 6–8/Limitations：11 语人审用段落形态、语种作代理，同步数 encoder 下游比较实际只覆盖五语，POS/NER/简单推理有多次运行。人审前列的 MaCoCu/OSCAR 与任务聚合前列的 CC100 不一致，足以拒绝用该代理单独做筛选。语体、去重、内容与 token 暴露同时变化，不能改写成文本质量对生成式 LLM 没影响。

### [Implicit Regularization of Gradient Flow on One-Layer Softmax Attention](https://arxiv.org/html/2403.08699v1)

v1 §3–5：一层 softmax、指数损失、可分及损失趋于最小等条件下，分开的 K/Q 参数化对应核范数的 SVM 问题。对角与一般权重条件不同，后者另有限制奇异空间初始化；与已有合并参数化 Frobenius 结果是条件对照，不是 Adam、多层生成、任意随机初始化或优化器单因素实验证据。

### [SOTOPIA-π](https://arxiv.org/html/2403.08715v1)

v1 §3–5/Fig.1、Tables 1–2、§6–7：BC 后用 GPT-4 评过的合成互动筛正轨迹强化，受测 Mistral-7B 的目标完成有提升。GPT-4 judge 下接近专家，真人评分却未给相同结论；实际差距可随训练扩大，限于角色扮演。仍需真人子集、实际效用与独立安全检查，不由模拟得分签发部署可靠性。

### [Bootstrapped Preference Optimization](https://arxiv.org/html/2403.08730v1)

v1 §3–5/Tables 3–5、§7：把保留图像的标注回答和可体现模型先验偏差的负回答配成偏好数据，再做 DPO；作者用无定向弱化的自产负例和只取正例的 SFT 作为对照。MM-Vet/LLaVA-Wild 的作者结果说明负例构造会改变指标，但弱化图像或人为编造错误不保证每个负例都真实错误，且对照数据及目标不同；不凭评测授一般真实 grounding 或无幻觉。

### [Simple and Scalable Strategies to Continually Pre-train Large Language Models](https://arxiv.org/html/2403.08763v1)

v1 §4.1–4.2、§6/Fig.1、Tables 2–4、§8：回热给新分布更新空间、重衰减调节末端漂移，同增量预算的 replay 挤占新 token。405M 的 Pile→SlimPajama（示例 5%）及 Pile→German（25%）与从头训 union 对照；10B 只验证较弱英→英迁移。节省在于复用已付计算，不意味每任务无损；德语训练/验证未去重，旧损/新损/下游任务仍分验，迭代平均误差不是 seed 方差。v1 不含 v4 的优化器状态对照。

### [VLOGGER](https://arxiv.org/html/2403.08764v1)

v1 §3.1–3.2、§4/Tables 2–4：随机动作层把音频变成面部/人体姿态轨迹，视频去噪层再使用时空控制和参考图。MENTOR 消融里关时序损失或不预测动作残差会损害平滑性；使用真实动作控制的消融与完整音频输入比较不是同一来源，不能把所有视频质量归因于一个动作模块。有限 talking-head benchmark 不代表物理世界或真实行动，更不提供环境预测与在线控制保证。

### [CacheGen v2](https://arxiv.org/html/2310.07240v2)

v1 §4.2–4.3 已有带 anchor 的编码分块，以及按既定估算带宽给整个 context 选压缩 KV 或原文重算。v2 §5.3/Fig.7 把反馈放进传输过程，在传输 chunk 边界用上一段带宽预测来换档。§7.4/Fig.14 在 LongChat 用 20 条抽样 0.1–10 Gbps 轨迹平均，对比量化和无适应版；2.5s TTFT 下作者报同质量约 80% 相对违约率降幅，不是实环境尾保证。1.5K chunk 是实验默认，需合计压缩及解压、历史身份、重算、传输与预测错误费用。

### [AMSP v2](https://arxiv.org/html/2311.00257v2)

v1 已有 ZeRO 灵活分片、拓扑相关搜索与通信重叠；v2 §IV-B–D、§V-C/Fig.9、§VI-D 明示不同状态分片依赖、异步 ReduceScatter 完成前不得消费所得梯度，以及与前向/重算有关的 AllGather/Broadcast 寿命。消融在不同 microbatch 与 GPU 规模表现不同。1,024×A800 80GB、BF16、机内 NVLink/机间 HDR IB 的 7B：MFU 改善伴随比 MiCS 更高内存（约两倍），不能推出任意网络下线性扩展、精确恢复或训练质量等价。

### [SeeAct v2](https://arxiv.org/html/2401.01614v2)

v1 §2.3、Table 2 已分开动作生成和元素绑定，也已有人工 Oracle／不同定位方式的对照。v2 §3.1–3.4、§4.1–4.3/Tables 1–4 明示清洗及视觉验证后的 Multimodal Mind2Web，总表统一文本 Choices，另用每 split 30 任务的人口复查不同定位方式并报告新结果，贡献在改善协议区分和分母，而不是新发明 grounding 或 Oracle。online 由人工监看影响真实状态的动作；不混合新旧统计，不把 case study 当 action-conditioned world model 验证。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- 本窗外部来源限制：DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 当前公开目录没有可核的 2024-03-14 对应页，部分组织 API 限频，见[机构停止位置](../_sources/daily-20240315/SOURCES.md#机构停止位置)。若补得当日官档页、可信历史捕获或带日期的具名原稿，按相应机构和材料定点重开。
- 用户暂停的腾讯混元来源、指定 OpenReview 项及不可分割的等价材料不纳入；仅在用户明确恢复对应授权后定点重开。
- Seed 仅看到了官方回传的可见子集；列表实际 47 篇论文、2 篇 Blog 与 total 52、31 不一致，均止于 has_more=false，不假造缺失条目的归属或候选。若补得能枚举遗漏条目的官方档案快照、另一可核官方分页或带日期的具体原件，只复核 2024-03-14 的 Seed 缺口。不从 total 推出本日材料数。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

核对原榜三段的主题与停止位置、机构切片、全部 23 家族的准入、证据与处置，并定点检查排除和重要修订。SeeAct v1 已有元素定位和人工上界，v2 的新增是清洗后人口与定长子集比较；CacheGen 不重计 v1 的分块压缩和网络选择；AMSP 只采用明确新增的实现约束与对照。回读 Meta p8 的相邻日期，未依 p9 次序。CHAI 实际书稿由非写入者 `mar15` 对原文和两侧内容复核通过。V3 单份和修改范围内空白检查通过；未运行实现或复现实验。
