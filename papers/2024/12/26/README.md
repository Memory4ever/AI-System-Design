# Daily Research — 2024-12-26

**规范：** V3
**窗口：** 2024-12-25 ～ 2024-12-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:54+08:00

## 1. 结论

本窗有 QVQ 视觉推理预览及 arXiv 的正常工作日批次，共纳入 32 个独立材料家族（含 3 个重要修订）；其中 5 项深入、27 项标准审阅，均已独立验收。进展集中在三个需要分开测量的边界：视觉推理的解题分不等于对原图的持续依赖；突发场景应分别核算冗余权重与请求 KV；RAG 引用能支持一句话，不等于这句话确由它生成。后两项受限的机制和检测边界已分别放回 Ch56、Ch76，其余保留在报告中观察。历史目录与暂停材料的保留项不用于无遗漏判断。[发现依据与停止位置](../_sources/daily-20241226/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 12-20 Deliberative Alignment 至 12-27 公司结构公告，核该段可见模型/系统条目。 | 已检查 | 未见本窗具名技术发布。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[2024-12-26 官网新闻原页回放](https://web.archive.org/web/20241226114908id_/https://www.anthropic.com/news)与邻近 [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)。 | 已检查 | Agent 工程文在本窗之前；只核可见官方新闻切片。 |
| SRC-GOOGLE-AI | [Research 2024 年 12 月档](https://research.google/blog/2024/12/)、[DeepMind 出版 p3](https://deepmind.google/research/publications/page/3/)及具名作者 [SpeechSSM](https://google.github.io/tacotron/publications/speechssm/)。 | 已检查 | 2025 ICML 目录日期不是 SpeechSSM v1 的首公开日，合并入同一 arXiv 家族。 |
| SRC-META-AI | [模型相关发布 p9](https://ai.meta.com/global_search/?page=9)、[p10](https://ai.meta.com/global_search/?page=10)和[官方博客 p13](https://ai.meta.com/blog/?page=13)夹查本窗。 | 已检查 | 可见目录未定位本窗底座/系统技术事件，不代表历史仓库无更新。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)，QwQ 11-28 → QVQ 12-25 → 2025-01-14 下一项；比对 [QVQ 发布文](https://qwenlm.github.io/blog/qvq-72b-preview/)和 [作者模型卡](https://huggingface.co/Qwen/QVQ-72B-Preview)。 | 已检查 | 一家族，权重与 Blog 合并；未披的训练机制不据公开接口补全。 |
| SRC-DEEPSEEK | [官方更新档](https://api-docs.deepseek.com/updates/) V2.5-1210 → V3。 | 已检查 | V3 北京 12-26 为窗外，非本窗候选。 |
| SRC-MOONSHOT | [Kimi 平台更新日志](https://platform.kimi.com/blog/posts/changelog) 12-02 → 2025-01-13，配合 [官方组织仓库限定查询](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A2024-12-24..2024-12-25)。 | 已检查 | 可见日志无本窗技术发布；组织建仓仅辅助查漏。 |
| SRC-TENCENT-HUNYUAN | 依用户授权暂停整源及不可分材料，不访问，不找替代入口。 | 受阻 | 明确获恢复授权才重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[模型发布](https://docs.z.ai/release-notes/new-released)，定点核 [CogAgent 提交档](https://huggingface.co/zai-org/cogagent-9b-20241220/commits/main)及[官方发布文](https://www.zhipuai.cn/zh/news/76)。 | 受阻 | 当前目录未抵当时原档；CogAgent 12-25 提交不能证明公众可见。 |
| SRC-BYTEDANCE-SEED | [2024 英文论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)、[英文 Blog](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)，US 降序两栏首榜分别至 12-19／12-12。 | 已检查 | 目录日期只锁停止位置，不替论文首公开。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)与[千帆更新档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)十二月相邻模型/运行时记录。 | 已检查 | 没有以部署日志代替论文断言；作者团队的 arXiv 事件按同一材料去重。 |
| SRC-XIAOMI-MIMO | [小米 2025 半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)记 MiMo 开源推理模型于 2025 年 4 月首发。 | 不适用 | 限清单中的 MiMo。 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog)及[英文](https://www.minimax.io/blog)研究、[Agent Tech](https://agent.minimax.io/docs/techblog)和 [官方组织限定仓库切片](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A2024-12-24..2024-12-25)。 | 受阻 | 现有入口未恢复本窗历史目录，不以现代列表或仓库建仓判零。 |
| SRC-ARXIV | [原始 cs 日榜](https://web.archive.org/web/20241225023302id_/https://arxiv.org/list/cs/new)题头为 12-25；对齐 [假日公告](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)；按项目主题检查 New、Cross-list 和 Replacement，规则/停止位置见 [记录](../_sources/daily-20241226/DISCOVERY.md)。 | 已检查 | 347/73/250 是宽榜未主题筛选的三段原数；不把提交日期、交叉列表和普通修订当新论文。 |
| SRC-OPENREVIEW | [NeurIPS 当年日程](https://neurips.cc/Conferences/2024/Dates)最近活动批次在 12-15，本窗未识别正式论文批次触发。 | 未触发 | 精确暂停记录及其替代入口不访问。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [QVQ-72B-Preview](https://qwenlm.github.io/blog/qvq-72b-preview/) | 2024-12-25 | 视觉多步生成的收益与图像锚定失效可同时发生；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实验预览的比较与异常，不是独立的预算因果定律 |
| [KunServe](https://arxiv.org/html/2412.18169v1) | 2024-12-25 | 用可释放的冗余层权重为突发请求换 KV 空间，并给在途 Decode 独立过渡路径；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#chain-capacity-必须同时预留共享权重与独占-kv) |
| [Correctness is not Faithfulness in RAG Attributions](https://arxiv.org/html/2412.18004v1) | 2024-12-25 | 分离来源支持与生成实际依赖，用同一句被保留后的错误引用反例检查因果宣称；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#答案覆盖引用支持与来源信用分别验收) |
| [XY-Serve: Hybrid Prefill/Decode/Verify Scheduling](https://arxiv.org/html/2412.18106v1) | 2024-12-25 | 固定 token 预算之外再将 P/D/V 拆成逻辑 tiles，以运行时元数据跨阶段分配算核；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ascend 对照与具体内核机制；不据此改写通用 GPU/引擎结论 |
| [Token-Budget-Aware LLM Reasoning (TALE)](https://arxiv.org/html/2412.18547v1) | 2024-12-25 | 把模型可感知的软提示预算与硬截断、实际计费分开，揭示预算过小未必更短；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可见输出的局部预算对照；不外推隐藏思考或尾延迟 |
| [Weak Scaling Capability in Token Space](https://arxiv.org/html/2412.18387v1) | 2024-12-25 | 视觉表示量与问题条件化是独立变量，对视觉 token 预算给出任务依赖的对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：配置与拟合局限不足以建立通用曲线 |
| [Mulberry: Collective Monte Carlo Tree Search](https://arxiv.org/html/2412.18319v1) | 2024-12-25 | 把多教师搜索和反思样本生成放在离线，单独检验树搜索及反思样本的增量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定教师、题集与搜索配额的训练数据构造样本 |
| [VLABench](https://arxiv.org/html/2412.18194v1) | 2024-12-25 | 把同类实例变换、未见对象类别和隐含常识指令拆开测，暴露 VLM 语义分与动作成功的落差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仿真验收实例，不能替代真实机器人闭环 |
| [DrivingGPT](https://arxiv.org/html/2412.18607v1) | 2024-12-25 | 同一 AR 模型中区分 action-conditioned 观测续写与 observation-conditioned 规划两种读法；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有 world-model 演进链的受限视觉/动作联合例，非闭环安全依据 |
| [SpeechSSM: Long-Form Speech Generation](https://arxiv.org/html/2412.18603v1) | 2024-12-25 | 在固定大小语义状态之外，另用有窗口的声学回解和按时间分层的质量验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语义状态与声学提交的长语音实验，不宣无限质量 |
| [AutoDroid-V2](https://arxiv.org/html/2412.18116v1) | 2024-12-25 | 将逐步端侧模型调用改为先生成受域解释器约束的脚本，明确可静态抽象的 UI 边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：端侧解释器与采集设置下的替代路径，不等于不再需要反馈 |
| [LongDocURL](https://arxiv.org/html/2412.18424v1) | 2024-12-25 | 把布局定位及解析器保真度变成单独的评价轴，反证图像输入必然胜过文本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：文档解析对照受具体工具和截断策略约束 |
| [CoLoR: Efficient Long Context Language Model Retrieval with Compression](https://arxiv.org/html/2412.18232v1) | 2024-12-25 | 用固定 reader 的检索结果构造 preference 监督，让离线压缩对 retrieval 效用负责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单窗口 passage-ID 排序，不替代原文或答案支持验收 |
| [Direct Advantage Policy Optimization (DAPO)](https://arxiv.org/html/2412.18279v1) | 2024-12-25 | 独立训练 critic 后离线拟合逐步优势，而非同批联合 Actor-Critic 更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：独立 critic 的 offline 分支，和其他同名 DAPO 不混用 |
| [A Statistical Framework for Ranking LLM-Based Chatbots](https://arxiv.org/html/2412.18407v1) | 2024-12-25 | 将平局概率和成对差方差从单一 Bradley–Terry 分数拆开，并显式处理不可辨识对称性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：榜单的替代统计模型，非统一能力尺度 |
| [Video-Panda](https://arxiv.org/html/2412.18609v1) | 2024-12-25 | 量化没有独立预训练视频 encoder 时，对齐层仍须承担局部时空和全局/帧级表示职责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：直接视频对齐的局部模型实现，不是视觉编码免费 |
| [Theoretical Constraints on RoPE-based Tensor Attention](https://arxiv.org/html/2412.18040v1) | 2024-12-25 | 给张量高阶关联下仍可能落在常深阈值电路类的条件边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定计算模型的表达性结果 |
| [StructTest](https://arxiv.org/html/2412.18011v1) | 2024-12-25 | 用组合可判定的输出约束检验模型是否同时完成多个要求，隔离评判器风格偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：确定性格式/内容约束检查，不充当通用推理测量 |
| [Do Language Models Understand the Cognitive Tasks Given to Them?](https://arxiv.org/html/2412.18120v1) | 2024-12-25 | 以理解探针与自回归保持对照反驳从 N-back 失败直接推断容量限制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体任务的测量反证，不设通用工作记忆标量 |
| [SlimGPT](https://arxiv.org/html/2412.18110v1) | 2024-12-25 | 把 OBS 局部误差估计与跨深度累计误差风险分开，用层间非均匀剪枝缓解后者；2 + 1 + 2 = 5 | 标准完成 | 仅报告：校准集/恢复训练限定的结构剪枝策略 |
| [Think or Remember?](https://arxiv.org/html/2412.18497v1) | 2024-12-25 | 把受控记忆/泛化样本对、可预测隐藏态和可干预行为区分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型两类受控任务的机制探查 |
| [Consistency Checks for Language Model Forecasters](https://arxiv.org/html/2412.18544v1) | 2024-12-25 | 在未来真值不可用时用逻辑关联问题的套利缺口先诊断不一致；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可靠性辅助诊断，不替代已结算真值 |
| [M-Ped: Multi-Prompt Ensemble Decoding](https://arxiv.org/html/2412.18299v1) | 2024-12-25 | 对同一已生成前缀同步融合不同 prompt 的下步分布，而非多条独立答案事后投票；2 + 1 + 2 = 5 | 标准完成 | 仅报告：额外分支成本对几类输出任务的有限对照 |
| [Defining and Detecting the Defects of LLM-based Autonomous Agents](https://arxiv.org/html/2412.18371v1) | 2024-12-25 | 以 CPG 提名静态控制流位置，由语义分析补找模型输出与硬编码接口不合之处；2 + 1 + 2 = 5 | 标准完成 | 仅报告：防御性工程审查；静态可疑点不是已发生事故 |
| [GeAR: Graph-enhanced Agent for RAG](https://arxiv.org/html/2412.18431v1) | 2024-12-25 | 在初步检索与多跳图搜索之间，用 query 条件的邻近三元组建立对齐后再回链 passage；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图扩展的具体检索变体，派生三元组非原始证据 |
| [LatentCRF](https://arxiv.org/html/2412.18596v1) | 2024-12-25 | 用可微 CRF 的局部状态更新替换一部分去噪步骤，明确少步是另一个学习/推理路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同 seed 的受限降步实验，不认为换 scheduler 即复现 |
| [BenCzechMark](https://arxiv.org/html/2412.17933v1) | 2024-12-25 | 在多任务计分时把样本不确定、度量差异与聚合投票规则分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：捷克语具体评估协议，不作为普适 leaderboard 聚合 |
| [LSAQ](https://arxiv.org/html/2412.18135v1) | 2024-12-25 | 把层敏感性和设备容纳条件接成混合精度配置选择，而非固定每层同位宽；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可用内存与质量的局部可行性，不作在线热切证明 |
| [Unveiling Visual Perception in Language Models](https://arxiv.org/html/2412.18108v1) | 2024-12-25 | 以 visual-attention head 的阶段化移除实测，不把注意热图单独当功能依据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定模型与 intervention 的表征诊断 |
| [SageAttention v3](https://arxiv.org/html/2410.02367v3) | 2024-12-25 | 重要修订：增加数据格式和平滑的误差切片、与线性层量化组合、RTX 3090 实测；不重复评分 | 深入完成 | 仅报告：新增数值与设备证据，不改 v1 的数学机制 |
| [YuLan-Mini v2](https://arxiv.org/html/2412.17743v2) | 2024-12-25 | 重要修订（纠错）：明确 μP 迁移代理规模和受控训练配置，不能把一般试验的 0.2B 与迁移源混用；不重复评分 | 深入完成 | 仅报告：修正本项目实验身份，不改预训练稳定性的通用约束 |
| [XRAG v2](https://arxiv.org/html/2412.15529v2) | 2024-12-25 | 重要修订：限定已报告比较的 API 成功分母和噪声抽样协议；不重复评分 | 深入完成 | 仅报告：修订影响特定 benchmark 的条件，不以此新增 RAG 机制 |

## 4. 证据与知识整合

### [QVQ-72B-Preview](https://qwenlm.github.io/blog/qvq-72b-preview/)

首发 Blog 的 Limitations、Evaluation 与例题、[模型卡 Performance](https://huggingface.co/Qwen/QVQ-72B-Preview#performance)。团队说基于 Qwen2-VL-72B；展示先读图表再推导、反复检查后给答案。QVQ 对官方 Qwen2VL-72B 在 MMMU(val) 为 70.3 对 64.5、MathVision(full) 为 35.9 对 25.9，而 MathVista(mini) 仅 71.4 对 70.5。作者也报告多步偏离图像、普通识别未明显改善，以及长输出循环未能作答。应分别验最终推理、原图证据与结束率；不能用长解释认证 grounding。训练/后训练细节、同 checkpoint 等视觉及生成预算对照、实际输出长度分布、硬件/精度、批量、并发和 SLO 未披露；不把预览基准差归因给特定优化器、视觉编码器变化或多算本身。

### [KunServe](https://arxiv.org/html/2412.18169v1)

v1 §3–5，Fig. 8–14。按 buddy group 协调释放互补层权重，确保组内模型覆盖；新请求以 PP 执行。已在 Decode 的请求仍可能把 KV 留在失去该层权重的原设备：持权重侧执行 QKV/投影等，驻留 KV 一侧做 Attention，迁移该层 KV 后才恢复本地 Attention。容量缓解后才恢复副本。Qwen-2.5-14B 单卡实例走 8 台 A100/200 Gb/s RDMA；BurstGPT、AzureConv、AGIEval-CoT 的速率/长度分布见 Table 2，作者以低负载的 P50×5 作 TTFT/TBT 门槛。相对 Llumnix replication 的 P99 TTFT 改善只在这些受压点；§5.3 的搬运对照显示链路条件改变停顿。在途流的 KV 位置及通信必须和实际释放的权重一起验收，不能按固定 TP view 或只迁 KV 来解释。权重精度未明确绑定主图；不作绝对 SLO、普适增益或亲测结论。

### [Correctness is not Faithfulness in RAG Attributions](https://arxiv.org/html/2412.18004v1)

v1 §3–6，Fig. 3。正确性问来源能否支持陈述；忠实性还问生成是否因它而变。作者在 NQ/KILT 用 BM25→ColBERT-v2→五文档，在 A100 上跑 4-bit Command-R+；把从原回答抽出的短片语附到无相应事实语境的文档中，重生成后只对可找回原陈述的情况统计：随机追加来源被误引 116/936，原相关未引用 273/476，原为别的内容引用 290/525。追加和替换会改变输入、并非完整因果识别；57% 是特定干预的条件比率，不是线上自然不忠实率。应保持 claim 身份及原件，分开报支持与干预敏感性。

### [XY-Serve: Hybrid Prefill/Decode/Verify Scheduling](https://arxiv.org/html/2412.18106v1)

v1 §3–6、Fig. 6/12/18：按 prefix cache 后未匹配 token 加 Decode/Verify 建 Token-Table，给 Decode/Speculation 保留 slot；Task-Table 让 core 领取 tile，而不改物理输入布局；GEMM 按有效行读写片外、片内虚拟补齐。Qwen2-7B/Ascend Nightly 在 ShareGPT 及受控输入/输出长度上比较 Ascend-vLLM；内核、C++ forward 和调度一起改变，不能把吞吐增益归给一个部件，开启融合在高压 decode-heavy 的 TTFT 还有反退。§6.4.2 的 910B/A800 MFU/MBU 是不同对照；主图精度/production SLO 未披露，不引速度倍率。

### [Token-Budget-Aware LLM Reasoning (TALE)](https://arxiv.org/html/2412.18547v1)

v1 §3–6。GPT-4o-mini 的 50-token 指令示例实际生成 86 token；预算搜索用有标准答案的可行性检查，不是部署时无标签可用的 oracle；零样本版本先另问长度再把估计写入 CoT prompt。Table 2 的 MathBench-College 78→70% 与 675.78→259.85 输出 token 共存，GSM8K 却可改善。正文和表注汇总不完全一致，因此不报全局降幅；要把估计调用、输入与输出/重试合计。API 端硬件/精度/批量并发/SLO 均未披露；不把软预算当硬上限或保证省钱。

### [Weak Scaling Capability in Token Space](https://arxiv.org/html/2412.18387v1)

v1 §3–5，Fig. 5/11/13。将视觉 token、可学习 queries 和可选问题 token 融合；先在 256/8 设置训练，再对 10% 子集试不同视觉 token 预算。MME、POPE、HallusionBench 等的变化及融合收益不一；拟合和对成对文本 hidden state 的界不等于视觉准确率定律，不按印出的幂式外推。对比模型训练数据不同；增加视觉 token、改变输入分辨率及给同模型更长语言输出不是同一干预。未实证全链 latency 或 SLO。

### [Mulberry: Collective Monte Carlo Tree Search](https://arxiv.org/html/2412.18319v1)

v1 §3–4，Alg. 1、Tables 1–3。四个模型扩展候选，评估并定位错步，回传与选择；从负 sibling 接回有效路径制作反思轨迹，以标准 SFT 学习。Mulberry-260k 中反思训练采样 15K；实验上限 20 iterations，Geo3K/GeoQA-Plus 约 1K 样本比较无树、只用 GPT-4o 及多教师的搜索成功。多教师增加调用与评估且共享错误，不证明等计算预算下普胜；推理展示的反思不是线上仍运行 CoMCTS。

### [VLABench](https://arxiv.org/html/2412.18194v1)

v1 §3–4 Table 2、Fig. 5。60 primitive/40 composite，未见对象指不同类别；开放策略测试对照基础指令与常识型，Voxposer/CoPA 工作流及 VLM 能力另测。Table 2(a) 如 OpenVLA 平均 seen/unseen 常规 11.74/7.93%，常识 8.46/5.11%；限定该仿真任务、策略及物体划分。低成功并不单独定位感知、常识、抓取或控制错误，不能由问答通过认证动作成功。

### [DrivingGPT](https://arxiv.org/html/2412.18607v1)

v1 §3、§4.3–4.5，Tables 1/3。压缩图像 token 与离散轨迹动作按时间配对后 next-token 训练。nuPlan 图像生成与 NAVSIM 切片中，以过去 2s 预测未来 4s 轨迹，作者声明不输入额外 ego status 并比较简单运动及 ResNet-50/MLP 基线。预测轨迹或非交互的规划指标不证明现实闭环安全、其他参与者对动作的因果响应，也不代替控制器。图像压缩/动作 token 的信息损失与 AR 成本须独立评估。

### [SpeechSSM: Long-Form Speech Generation](https://arxiv.org/html/2412.18603v1)

v1 §§3–7.4，Fig. 4、Table 3。RNN/SSM 主干推进 USM-v2 语义序列；窗内 SoundStorm→SoundStream 恢复波形、用 speaker prompt 延续声音身份。LibriLight 的 30s/4min/16min 切分以 16 TPU v5p 训练；对 LibriSpeech-Long 10s 提示后生成 4 或 16 分钟，与滑窗 Transformer 和作者构造的 SpeechTransformer 分别比较。MOS-T 取时间片，SC-L 用转写长度分片，避免只看短音频质量；ASR 可能看不见静音/非语音退化。固定语义状态不承诺无界保真、端到端实时或所有历史细节可读；训练长度与前端/后端还影响结果。

### [AutoDroid-V2](https://arxiv.org/html/2412.18116v1)

v1 §3–5。探索轨迹变为控件/跳转文档，据此合成任务和脚本微调，部署把一段 DSL 交给解释器；运行仍读取状态及匹配 XPath。DroidTask 158 任务/13 App、AitW 可执行子集 68，与逐步 AutoDroid 比较；Snapdragon 8 Gen 2 上 8-bit Llama3.1 8B 的局部数字是平均模型推理时间，不是全任务交付。App 探索、文档重建、解释器、动态 UI 的缺失状态和失败重试仍付费；无结构视图/不停变化页面不能以同样方式保证执行。

### [LongDocURL](https://arxiv.org/html/2412.18424v1)

v1 §§3–4、Table 4：2,325 QA 的理解、数值推理、位置分开评估。图像截断优于 PyMuPDF 平文本却低于保表格结构的 Docmind 解析文本；拼接图片也不一定比保留较少页好。改变的是解析和表示的信息保留，不是纯比较图像和文本模态；长文档长度、定位标签及切片需绑定，不推全行业解析器排名。

### [CoLoR: Efficient Long Context Language Model Retrieval with Compression](https://arxiv.org/html/2412.18232v1)

v1 §§3–5 Fig. 3/4、相关结果表。把依据特定 query 下 reader 是否选中 passage 的合成压缩对用于 preference 加长度正则；对 raw passages、title 与 RECOMP 等比较，在 9 个单/多文档检索集按 R@1 或 F1@k 与压缩比报告。检索到 ID 不等于压缩读本保留引文细节；GPT-4o-mini 受测 reader 下的判断、训练和离线压缩需计费，不承诺跨 reader 或 RAG 答案收益。

### [Direct Advantage Policy Optimization (DAPO)](https://arxiv.org/html/2412.18279v1)

v1 §3.1–3.3、§4–5。以参考策略下 rollout 构造价值目标，policy 的 log-ratio 对准温度缩放后逐步 advantage；精确分析的覆盖假设不能直接交给有限离线样本。数学/代码 Tables 1–3 相较相应 SFT/RL 配置有收益，但生成监督、critic 打分与离线分布改变，不证明任何 PPO 替代或训练稳定性保证。

### [A Statistical Framework for Ranking LLM-Based Chatbots](https://arxiv.org/html/2412.18407v1)

v1 §§2–4。用因子化 pair-specific ties、Thurstonian covariance 与规范约束来拟合 Arena 的胜负和平记录，对比 Bradley–Terry、原 Rao–Kupper 等及其拟合矩阵。解释的是相对差分散度，原协方差不唯一；数据拟合更佳不证明跨新选手、新提示或用户人群校准更好。保平局、抽样人群和 ranking uncertainty，不用单个元素做模型同质化断言。

### [Video-Panda](https://arxiv.org/html/2412.18609v1)

v1 §§3–5、Tables 1/3/4。小型 STAB 加局部时空编码、帧与全局聚合和 learned pooling；训练先对齐教师视觉 token，再逐级加入视频文本及指令数据。四组视频 QA、不同训练数据的比较与删除 row token/空间聚合的反侧有助于区分表征容量和参数数。45M 是该视觉模块，不能等同全模型成本；不能仅由逐题处理时间优势认证端到端 serving SLO。

### [Theoretical Constraints on RoPE-based Tensor Attention](https://arxiv.org/html/2412.18040v1)

v1 §4.4、§5.5、§6.3。多项式精度、宽度不超 O(n)、常数层数、辅助块可由多项式规模常深阈值电路计算时，分析给出 uniform TC⁰ 上界；在 TC⁰≠NC¹ 假设下某些 membership/closure 不可解。不是任意 RoPE、随序列增长的层数或测试期多步解码的结论，也不是实测模型能力或 runtime 复杂度。

### [StructTest](https://arxiv.org/html/2412.18011v1)

v1 §3–4 Tables 1/4。跨摘要、代码、HTML、数学构造组合要求并用规则打分，强模型也有明显 hard 切片下降。与 Arena/MMLU 的小组选型相关不建立一般 reasoning 因果；支持可复现的约束完成度测量，格式、题目人口和 instruction-following 仍可能共同变化，不称不可污染。

### [Do Language Models Understand the Cognitive Tasks Given to Them?](https://arxiv.org/html/2412.18120v1)

v1 §4.1–4.8。比较不同 m-back 延续的 log-prob、是否给示例、随 24-letter 轨迹的掉分，另用逐项复述最近输入的答案格式。低分组可把 2/3-back 解成 1-back；复述要求可改善一部分，提示解释了任务理解与任务集保持的混杂。增加提示改变计算和行为，不测得模型内部有效记忆上限；attention 图也不是因果机制唯一解释。

### [SlimGPT](https://arxiv.org/html/2412.18110v1)

v1 §§4–5，Tables 4–5。以 grouped Cholesky 估计注意头移除误差、FFN 动态组做近似贪心，改变层间比例而非每层等剪；C4 256×2048 校准、单 A100 剪枝、Alpaca LoRA 恢复另占设备。消融看 PPL 和零样本而非 serving，不能把参数比例直接折算吞吐，也不把局部贪心视为全局最优。

### [Think or Remember?](https://arxiv.org/html/2412.18497v1)

v1 §§3–6。训练 GPT-2/GPT-2-medium 在算术或 in-context 设置中同时可复述和泛化，取 FFN 后 LayerNorm 表示做层级分类及针对性干预。分类只是可分性，干预才提供一定行为控制证据，仍不能从两项小任务推出神经元在大型通用模型中永久分工或记忆已被删除。

### [Consistency Checks for Language Model Forecasters](https://arxiv.org/html/2412.18544v1)

v1 §§2、4–5。关联事件的概率必须满足一致性条件，作者用理想化交易者在声明规则下的收益刻画违反，再与已结算 Brier 分比较，另试将不一致预测投影回可行域。相关分析剔除 Brier 差于随机的 forecaster，训练截止和题集影响比较；能同时一致和错误，不把套利指标当真值。

### [M-Ped: Multi-Prompt Ensemble Decoding](https://arxiv.org/html/2412.18299v1)

v1 §2–4, Tables 7–8。不同 prompt 的各批行保留独立前缀状态，步内平均概率后提交同一个下步 token；left padding 只对齐。代码 pass@10、简化 LENS 对 n=1/2/3/4 不单调，翻译另用 BLEU。模型/任务与提示质量影响结果，每支 Prefill、Decode 和 KV 要计费，不把可并行批量当零额外算力。

### [Defining and Detecting the Defects of LLM-based Autonomous Agents](https://arxiv.org/html/2412.18371v1)

v1 §§III–V. 从开发贴定义缺陷类别；Joern code property graph 提取候选，再按类别调用语言模型判断。AgentSet 84 个项目、报告 889 个可疑点，抽 339 个核验；AgentTest 78 人工构造样本支撑召回估计，与自然缺陷分布不同。没有运行时 replay 或线上严重性验证，不能替代契约测试，也不把缺陷扫描说成自主进攻能力。

### [GeAR: Graph-enhanced Agent for RAG](https://arxiv.org/html/2412.18431v1)

v1 §§4–7。BM25 等初取 passage，读出 proximal triples 链到图节点，diverse beam 扩展并回到 passage；多轮版用 gist、可答性判断和改写再检索。多跳问答数据、MuSiQue 与迭代系统对照有收益，建图/链接质量、语义同源错误、beam 搜索、全调用和最终回答核验不由所报 token/轮数代理。

### [LatentCRF](https://arxiv.org/html/2412.18596v1)

v1 §§3–4，Tables 1/6。条件 CRF 学习中间 latent 到终态的替代，均值场迭代并和保留的 LDM 步交织；CFG 7.5/DDIM、相同 seed 下比较同样少步和完整基线，以 FID、CLIP、Vendi 对质量与多样性。教师生成中间态/终态、训练和 CRF 每步都计费；基准和图像样本不证明组件可替换任何 diffusion 或没有分布损失。

### [BenCzechMark](https://arxiv.org/html/2412.17933v1)

v1 §§4.1–4.4、7–8。各任务协议先评分，再用按各任务统计显著性构造的成对胜负以社会选择思想聚合，兼看 prompt 敏感性和数据污染。将不同指标硬平均的可比性问题真实存在，但胜负、任务覆盖和聚合规则仍有偏好；不能从一个捷克语任务组合推默认全国/跨语言榜单。

### [LSAQ](https://arxiv.org/html/2412.18135v1)

v1 §§III–IV，Tables I/III/IV。用层输入/输出 top-k token 集 Jaccard 当重要性代理，再按内存选择 FP16/INT8/INT4 层分配；Llama-2/3 测 weight-loading 用量、PPL 及零样本。权重装载不等于 KV/activation 峰值、混精内核效率或无缝切换；Table IV 的一档层数与其他档也不齐，不据此采用精确分配或速度。

### [Unveiling Visual Perception in Language Models](https://arxiv.org/html/2412.18108v1)

v1 §§3–5，§5.1 的分层 top-20 选择与头移除。多家族/尺寸观察 attention weight 及 concentration；早层删除后若干视觉任务明显跌、晚层效果不同。证明所测离线扰动会改变输出，不识别某头的唯一因果语义、无损剪枝或可直接用于加速。

### [SageAttention v3](https://arxiv.org/html/2410.02367v3)

[v1 原审](../../10/05/README.md)归 10-04；本窗 Replacement 对照修订前 [v2](https://arxiv.org/html/2410.02367v2) 与 v3，重点是新增 Appendix A.4/A.8/A.10。Table 17 的 INT8 比 FP8 E4M3/E5M2 精度好以 Unidiffuser 第 24 层的 Q/K 为限；Table 18 在所测 granularity 下居中改进误差，不是所有张量和下游质量结论。AWQ 的 Llama2 WikiText PPL 与 attention 局部速度分列，CogvideoX 的 ViDiT-Q 加速又是理论上界，不能当实测原位对照。RTX 3090 的 §A.10/Table 7 属列名模型、作者 Triton/torch 环境；带 batch、并发、输入输出分布的 serving SLO 未披露。保留 [Ch14](../../../../books/part-02-model/14-self-attention.md#数值与实现边界)关于共享 K 偏移下实数 softmax 不变的机制，不用新增设备与误差切片替换理论或宣通用生产倍率。版本史中 v4 在 `2024-12-25T02:23:02Z` 才提交，晚于这次批次的截点；不以当前 v9 内容解释 v3。

### [YuLan-Mini v2](https://arxiv.org/html/2412.17743v2)

[上一窗口首版](../25/README.md#3-候选与判断)已报告不同缩放/稳定化策略，v2 §3.2.2、Appendix B.1/Table 9 将 0.05B 与 0.4B 列为 μP 代理，0.2B 用于一般探索；明确 0.05B 的配置迁移有不稳定性、0.4B 与最终模型同为 56 层。`0.01` 和 20B token 是用于找问题的代理试验设置；不能把代理表直接当完整预训练部署值。§3.2.3 的重参数化观察仍在作者设置内，不得到仅 μP 即保证无 loss spike，也未增加新的生产结论。

### [XRAG v2](https://arxiv.org/html/2412.15529v2)

此前 [v1](https://arxiv.org/html/2412.15529v1) 已见于[北京 12-23 原榜](https://web.archive.org/web/20241223030844id_/https://arxiv.org/list/cs/new)，本窗只审修订。v2 §§4.1–4.2/Table 5 明确认知评估以三批各抽 100 条中的成功 API 调用为分母，规则测量和 judge 评价不共分母；App. A.2.4 列 20 条 query 配金标上下文、注入不同比例无关片段。测到的排序重排缓解以该小人群和干预为限，API 失败可能非随机、不能将成功分母结果充当全样本成功率。此为评价口径修订，不将噪声对照解释成自然流量、重新发布 benchmark 或无失效保证。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- [CogAgent-9B-20241220 仓库](https://huggingface.co/zai-org/cogagent-9b-20241220/commits/main)的 12-24 `publish`、12-25 `finish` 是提交记录；[厂商站现存发布](https://www.zhipuai.cn/zh/news/76)标北京时间 12-30。需要作者的首次公开发布、公告，或可证明仓库在北京时间 12-25 向公众可见的同期记录；仅恢复此家族及相应的智谱官方历史切片，不含未证候选。
- [MiniMax](https://www.minimax.io/blog)和[智谱](https://www.zhipuai.cn/zh/research)缺窗口当天的技术目录切片。以带日期的同期原始目录回放或具名的官方模型/系统材料定点重开；现在不能把不可恢复的日期记为零命中。
- 腾讯混元整源及不可分材料、用户指定的单条 OpenReview 记录保持暂停，未触发查询或替代恢复；只接受明确续跑授权。AI for Science 领域任务不属本窗。

窗外线索，不阻塞本窗：[DeepSeek-V3](https://api-docs.deepseek.com/updates/#date-2024-12-26)在北京时间 12-26 发布，按该日窗口处理，不能将时区未知的外部报道倒灌本窗。

## 6. 复核

复核者：`root`（非报告作者；Ch56/Ch76 写后复核者为非写入者 `day20241226`）。

结论：通过

核全部 32 项：28 个 arXiv 首稿、3 个重要修订均与对应原榜分区相符；QVQ 由带时区 RSS 与作者正文确认。逐项核贡献、证据范围及 Books 处置；回看 KunServe 的权重、KV 与执行权分离，原始归因实验的条件分母，以及三个重要修订的受影响比较。按排除原因抽查应用、重复、标题/引文更新与外部目录边界，不重读宽榜。实际 Ch56/Ch76 由非写入者核精确原文和前后段；移除未齐条件的速度数字，补正来源链接。V3、链接和空白检查通过；§5 的历史缺口仍未用作正面证据。
