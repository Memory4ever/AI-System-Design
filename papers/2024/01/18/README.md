# Daily Research — 2024-01-18

**规范：** V3
**窗口：** 2024-01-17 ～ 2024-01-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T22:00:04+08:00

## 1. 结论

实见 CS 2024-01-17 公告原榜 1,426 个唯一榜条（747 New、107 Cross、572 Replace），不等于逐篇审阅分母。本日报 42 个正式候选家族（12 深入、30 标准）的确版证据和 Books 处置均已独立复核；C817 仍隔离。Lightning Attention-2 更正跨块和块内梯度公式，不证明实现变化；GMLake 靠重复训练摊销拼接，不增加物理容量。Ch21、Ch30、Ch54、Ch79 四处整合均通过独立写后复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-ARXIV | [01-17 05:19:41Z 原榜](https://web.archive.org/web/20240117051941id_/https://arxiv.org/list/cs/new)，New #1–747、Cross #748–854、Replace #855–1426；[首批](../_sources/daily-20240118/DISCOVERY.md#原榜)、[确版差分](../_sources/daily-20240118/AUTHOR_INCREMENT.md)及[邻义、替换收口](../_sources/daily-20240118/AUTHOR_NEAR_TERMS.md) | 已检查 | 限 12 个注册分类的实际主线与具名证据触发，原榜不是全文待办；最后 N43/N588/N679/R1311、R1386 均有确版处置。C817 归窗隔离见 §5；不声称全学科或全网无遗漏 |
| SRC-OPENAI | [01-10 11:05:28Z](https://web.archive.org/web/20240110110528id_/https://openai.com/research)和 [01-18 16:58:39Z](https://web.archive.org/web/20240118165839id_/https://openai.com/research)完整 Research 默认页均为 20/168、最新目录卡 2023-12-14 | 已检查 | 限当时挂在 Research 目录上的内容，不证明未入表渠道或短暂发布 |
| SRC-ANTHROPIC | [01-19 Research](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)首两条 01-14/12-07；[01-17 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)头两条 12-19/12-07，[01-19 News](https://web.archive.org/web/20240119234241id_/https://www.anthropic.com/news)补见 01-14，下一条仍是 12-19 | 已检查 | 只结算两个公开目录的实见边界，不推未入索引渠道 |
| SRC-GOOGLE-AI | [AlphaGeometry 作者公告](https://deepmind.google/blog/alphageometry-an-olympiad-level-ai-system-for-geometry/)和 [Nature 正文](https://www.nature.com/articles/s41586-023-06747-5)均署 01-17，同一家族；[DeepMind p6](https://deepmind.google/research/publications/page/6/)/[p7](https://deepmind.google/research/publications/page/7/)当日卡为 Async Local-SGD 和 E3x（同原榜 N353）。[Research 一月博客](https://research.google/blog/2024/01/)夹界为 01-12/01-18 | 受阻 | **终态保留**：Research 论文目录只见年份，需带日期的历史日索引或当日具名原件；[Async Local-SGD](../_sources/daily-20240118/AUTHOR_SOURCES.md#异步-local-sgd-日期隔离)只记署期摘要，需同期可定版正文重开 |
| SRC-META-AI | [FAIR 论文搜索 p20](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=20)夹界为 01-18 两条光学卡和 01-09 W4A16；当前 Blog 搜索 p11–15 日期不单调，历史 Blog 精确 CDX 重取成功但无近窗捕获 | 受阻 | **终态保留**：只结算论文切片，Blog 须同期日索引/确切作者原文；空 CDX 或非单调分页不作零命中 |
| SRC-QWEN | Qwen 与 Qwen-VL 主线同窗均 200 空数组；[Qwen-Agent dd9e498f](https://github.com/QwenLM/Qwen-Agent/commit/dd9e498fe0d2d68b0047d941e95af123022303b1)由公共 PushEvent 定在 01-17 09:18:34Z，已核实际 patch 并纳入 §3–4 | 受阻 | **终态保留**只指历史博客：旧首页及 Blog 的 01-12–23 CDX 空索引，须带日期的当期稿或官方索引重开 |
| SRC-DEEPSEEK | MoE、LLM、Coder 公共主线同窗均空；MoE Base/Chat 模型卡历史实见近窗无条目；[01-13 旧站](https://web.archive.org/web/20240113134135id_/https://www.deepseek.com/)实得站点壳 | 受阻 | **终态保留**：官网没恢复当日日表，需作者同期读得的公告、模型版本或分时回放，以具体证据重开，不视为空 |
| SRC-MOONSHOT | [当前 Blog](https://platform.kimi.com/blog)下界 2024-05-29，[更新日志](https://platform.kimi.com/docs/changelog)下界 2024 年 4 月；官方 Cookbook 和旧站仓两份当窗主线查询均为空，[01-18 回放](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)为应用壳 | 受阻 | **终态保留**：须同期官方目录、作者技术发布或带内容与时点的回放；两仓空不证明早期无更新 |
| SRC-TENCENT-HUNYUAN | 本批主动暂停，没有访问 | 受阻 | 只在授权后恢复，不作覆盖或零命中断言 |
| SRC-ZAI | [#761](https://api.github.com/repos/zai-org/ChatGLM3/pulls/761) 01-17 11:00:05Z 合入，只有双语 README 新旧功能文案；[研发者回溯](https://ai.lib.tsinghua.edu.cn/node/91)明确 GLM-4 公布为 01-16，晚到报告不取代历史版本 | 受阻 | **终态保留**只指历史 Research/当日 API 版本契约；须同期原站目录或具名可定时点 schema。#761 不证明新增实现或首次产品公开 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers)的 2024 目录：英文论文 47/52，最近实见 01-19 Depth Anything；中文三页缺列表字段。博客英文 2/31、中文 2/43，是清华 AIR、北大联合实验室两篇窗外合作稿 | 受阻 | **终态保留**：完整日期目录、缺页或同期具名原件才可补足；`has_more=false` 不等声明实体已送齐。见[本日实取](../_sources/daily-20240118/AUTHOR_SOURCES.md#seed-分页实体与恢复条件) |
| SRC-BAIDU-ERNIE | [千帆历史变更](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)一月 8 项，01-12 tool_choice 后下一有记录日为 01-19 ERNIE Lite 响应头；ERNIE 公共主线当窗空，[技术博客](https://ernie.baidu.com/blog/zh/)今版及精确 CDX 未提供同窗切片 | 受阻 | **终态保留**：只结算千帆及主线，需带日期的历史技术博客原件或完整日表 |
| SRC-XIAOMI-MIMO | 官方 [2025 Q1 公告第 3 页](https://ir.mi.com/system/files-encrypted/nasdaq_kms/assets/2025/05/27/6-24-34/25Q1_CN_Announcement.pdf#page=3) 明载 2025 年 4 月推出首个 MiMo 开源推理模型 | 不适用 | 仅限 MiMo，不否定小米其他历史研发 |
| SRC-MINIMAX | 中英文现行 Research/News 均非同窗日表；[旧主页 01-12](https://web.archive.org/web/20240112065154id_/http://minimaxi.com/)仅备案壳；[按创建排序的官方公开仓](https://api.github.com/orgs/MiniMax-AI/repos?type=public&sort=created&direction=asc&per_page=5)实见最早 2025-01-14 MiniMax-01 | 受阻 | **终态保留**：需 01-17 有正文的原始技术发布或旧目录回放，不把今版首屏和 Git 历史当无发布证据 |
| 表外：[俄科学院期刊](https://sciencejournals.ru/view-article/?a=DANMIUp2360166Medyakov&j=danmiup&n=2&v=514&y=2023) | 仅核 N422/C817 的[署期、正文同源和出版社英译日期](../_sources/daily-20240118/AUTHOR_INCREMENT.md#训练通信邻义与早稿)，不扫描该期刊 | 受阻 | C817 俄文首公开归属为本窗终态保留，仅凭原版公开原证或具名重要新段重开；N422 是重复排除 |

## 3. 候选与判断

审阅进度与 Books 按行记；原榜公开不是实验验证。增量按[独立准入回执](../_sources/daily-20240118/INDEPENDENT_ADMISSION_SECOND.md)分批补确版证据。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [E²-LLM v1，N78](https://arxiv.org/html/2401.06951v1#S5.T4) | 2024-01-17 | 短段训练中的位置尺度和位置跨度分开增广；3 + 2 + 2 = 7 | 深入完成 | 仅报告：保相对坐标和任务窗口边界，不采用该 recipe 作 Ch13 默认 |
| [QST v1，N167](https://arxiv.org/html/2401.07159v1#S4) | 2024-01-17 | 量化冻结基座与旁路训练切断主干反传；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-LORA` [Ch30 QLoRA 与独立训练旁路](../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)，独立 POST 通过 |
| [ELLA-V v1，N235](https://arxiv.org/html/2401.07333v1#S4.T3) | 2024-01-17 | 先出现的对齐条件改变普通合成的时序稳定性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语音条件次序的受限 WER 对照，不改通用生成默认 |
| [Extensible Tokenization v1，N423](https://arxiv.org/html/2401.07793v1#S4.T3) | 2024-01-17 | 在原模型位预算外引入压缩输入层；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 压缩表示的信息交接](../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接) |
| [Learned Best-Effort LLM Serving v1，N460](https://arxiv.org/html/2401.07886v1#S4.T3) | 2024-01-17 | 把任务相对质量、负载与时限合同用于请求级模型路由；3 + 2 + 2 = 7 | 深入完成 | 仅报告：合成负载中的已知任务代理回报，不改 Ch56 的请求质量合同 |
| [Cross-dataset duplication v1，N473](https://arxiv.org/html/2401.07930v1#S4.T2) | 2024-01-17 | 用已知语料重合拆开已见和未见任务评价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 污染血缘与行为证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [Inferflow v1，N633](https://arxiv.org/html/2401.08294v1#S4.T5) | 2024-01-17 | FP16 下按层/张量两轴选执行配置；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38 PP、TP 与 DP 怎样组合](../../../../books/part-04-training-system/38-pipeline-parallel.md#pptp-与-dp-怎样组合) |
| [RoTBench v1，N640](https://arxiv.org/html/2401.08326v1#S2.T2) | 2024-01-17 | 合法工具评价分开选工具、识别参数和填值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只取单轮累计诊断，不改工具运行或权限合同 |
| [ExFlow v1，N665](https://arxiv.org/html/2401.08383v1#S5.T3) | 2024-01-17 | 上下文同步换每层少一次返乡，再以跨层亲和降剩余派发；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-MOE` [Ch21 上下文同步与返乡](../../../../books/part-02-model/21-moe.md#router-选择-expertplacement-决定这次选择能否低成本执行)，独立 POST 通过 |
| [MultiPLY v1，N747](https://arxiv.org/html/2401.08577v1#S5.T2) | 2024-01-17 | 区分被动感知与动作后读回对象状态；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 动作为取证](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#动作可以先为取证服务) |
| [AlphaGeometry 正式论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10794143/) | 2024-01-17 | 符号回溯生成监督、模型提议辅助构造、符号器闭合验证；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-PLANNING` [Ch79 从证明回溯生产计划监督](../../../../books/part-07-agent/79-planning.md#训练计划生产者也要训练并验证消费者)，独立 POST 通过 |
| [DDLM v2，R1035](https://arxiv.org/html/2305.10818v2#S4) | 2024-01-17 | 重要修订：在 v1 单模型早停上增加跨族及判据对照；不重复评分 | 深入完成 | 仅报告：固定生成协议下的代理质量与步数，不改通用扩散停止条件 |
| [QuIP v2，R1109](https://arxiv.org/html/2307.13304v2#S6.T1) | 2024-01-17 | 重要修订：追加 Llama 2 70B 低位质量和独立的 OPT-66B 执行对照；不重复评分 | 深入完成 | 仅报告：按模型与测试配置分开保留，未改变 Ch49 的产物质量与执行成本分账 |
| [Neural retriever source bias v2，R1238](https://arxiv.org/html/2310.20501v2#S5) | 2024-01-17 | 重要修订：增加配对来源训练与偏好翻转对照，并更正部分表值；不重复评分 | 深入完成 | 仅报告：固定配对实验的偏好不是检索相关性真值，不能替换 Ch76 评价合同 |
| [Activation outliers v3，R1315](https://arxiv.org/html/2312.09211v3#S4.T1) | 2024-01-17 | 重要修订：加 FP16 对照并更正两项 untreated INT8 指标；不重复评分 | 深入完成 | 仅报告：局部表格与基线纠正，不建立新的量化机制 |
| [Lightning Attention-2 v2，R1399](https://arxiv.org/html/2401.04658v2#alg2) | 2024-01-17 | 重要修订：纠正跨块索引约定与块内 dV 公式；不重复评分 | 深入完成 | 仅报告：更正此论文的数学写法，未发现 Ch14/22 依赖旧式，不推产品实现变化 |
| [Qwen-Agent dd9e498f](https://github.com/QwenLM/Qwen-Agent/commit/dd9e498fe0d2d68b0047d941e95af123022303b1) | 2024-01-17 | 让助手从声明的 PDF 读取查询相关文段，替代仅接收现成知识文本；2 + 2 + 1 = 5 | 标准完成 | 仅报告：具名历史接口和上限限制，不改 Ch76 的 RAG 生命周期或隔离要求 |
| [RL RAG v1，N18](https://arxiv.org/html/2401.06800v1#Sx4.T8) | 2024-01-17 | 独立的按轮重检决策用已有对话证据减少重复上下文输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单 FAQ 会话的 token 对照，未改 Ch76 的证据新鲜度和重检条件 |
| [InRanker v1，N61](https://arxiv.org/html/2401.06910v1#S4.T3) | 2024-01-17 | 两段教师软标注改变同尺寸重排器的未见域表现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：现有重排和教师信号设计不需改，参数数目不能替代运行成本 |
| [DocFinQA v1，N63](https://arxiv.org/html/2401.06915v1#S5.T3) | 2024-01-17 | 从已裁证据换整文可分辨定位与长窗消费的退化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一组长文数据的证据交付反侧，不把本集胜负写成 Ch22/76 的通则 |
| [DETOXIGEN v1，N75](https://arxiv.org/html/2401.06947v1#S4.T1) | 2024-01-17 | 防御分数、流畅性和额外执行开销需分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定良性提示的输出防御评价与代价，不采用防御配置或安全保证 |
| [Entropy-ABF v1，N104](https://arxiv.org/html/2401.07004v1#A2.T5) | 2024-01-17 | 位置角频与动态 logits 缩放作用不同，长样本量改变任务表现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少量长例的受限对照，不把该温度或基频写成 Ch13 默认 |
| [MAPLE v1，N354](https://arxiv.org/html/2401.07598v1#S3.T1) | 2024-01-17 | rank/精度与多语任务和语言的回归交互；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保分语言回归与真实反侧，不凭小域实验改 Ch30 配置默认 |
| [GMLake v1，N577](https://arxiv.org/html/2401.08156v1#S3) | 2024-01-17 | 缓存拼接映射而不只是物理块，在重复训练中用可重用的虚拟连续性减碎片；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 缓存空闲拼接映射](../../../../books/part-05-inference-system/54-gpu-memory.md#固定动态与瞬时占用)，独立 POST 通过 |
| [DAPT v1，N634](https://arxiv.org/html/2401.08295v1#S5.T2) | 2024-01-17 | 让新适配参数的训练聚合与测试选择共享注意力，并单独维持旧路由；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需训练任务边界和维护适配池，不改 Ch30 的部署选择默认 |
| [AIM v1，N732](https://arxiv.org/html/2401.08541v1#S5.T6) | 2024-01-17 | 自回归 patch 训练用前缀注意力支持冻结骨干的双向特征读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结读出、训练容量和生成质量不等价；不改 Ch23/24 的方法边界 |
| [ViT attention selection v1，C835](https://arxiv.org/html/2401.08169v1#S2) | 2024-01-17 | 对输入先选区再检验引入选择偏差，条件分布可限定显著性含义；2 + 1 + 2 = 5 | 标准完成 | 仅报告：假设限定的合成统计实验，非注意力因果或实际应用验证 |
| [TempGraph-LLM v1，N44](https://arxiv.org/html/2401.06853v1#S4.T5) | 2024-01-17 | 文本生成估计事件图后再推理，分开测图错误与推理错误；2 + 2 + 2 = 6 | 标准完成 | 仅报告：窄域表示与推理对照，不改 Ch79 的形式验证 |
| [ISC/PAM v1，N223](https://arxiv.org/html/2401.07301v1#Sx4.T4) | 2024-01-17 | 错答仍供后文核查但不监督重现错答，单次生成先答后自核；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只保监督和自核失败，不以内部评分代外部验证 |
| [MM-SAP v1，N323](https://arxiv.org/html/2401.07529v1#S4.T2) | 2024-01-17 | 拆分直接可见、需知识与证据不足三类问题的作答边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分项评价，不把拒答率当可校准的不确定性 |
| [Consolidating Trees v1，N450](https://arxiv.org/html/2401.07868v1#S5) | 2024-01-17 | 合并多个普通计划提案后检查局部状态转移并比较路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定域内的计划比较，不认证物理执行或安全 |
| [Can LLMs Explain Themselves v1，N470](https://arxiv.org/html/2401.07927v1#S5) | 2024-01-17 | 分开反事实翻转、词重要性遮盖和模型遮盖的行为一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指标只检行为反侧，不推内部因果 |
| [MCQ limitations v1，N482](https://arxiv.org/html/2401.07955v1#S7.T3) | 2024-01-17 | 单列格式遵守、选项语义重排与位置偏好，防止错把格式读成知识；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限评价预检反例，保 Ch66 原有统一评价合同 |
| [Generative MM Retrieval v1，N596](https://arxiv.org/html/2401.08206v1#Sx5.T4) | 2024-01-17 | 多模态生成语料可检索线索并回取原文，不让生成器直接充当证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限多模态检索对照，不变更 Ch76 证据读取职责 |
| [DoraemonGPT v1，N668](https://arxiv.org/html/2401.08392v1#S4.T4) | 2024-01-17 | 普通视频的时空符号记录经独立检索交给工具规划器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限普通视频交接，不推真实物理执行与状态真值 |
| [xCoT v1，N115](https://arxiv.org/html/2401.07037v1#S5.T4) | 2024-01-17 | 语言混写片段效果可在增加多采样数据之前单列；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练输入与逐语言回归的局部对照，不写全量配方 |
| [CANDLE v1，N218](https://arxiv.org/html/2401.07286v1#S4.T1) | 2024-01-17 | 同一生成池按阈值改变抽象与实例的留存量、质检接受率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅记录过滤取舍，不凭总体规模改训练知识链 |
| [Active Learning v1，N249](https://arxiv.org/html/2401.07367v1#S5.T5) | 2024-01-17 | 把样本选择和重复标签分歧后的人工路由拆成两项；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保一致错与成本反侧，不写成通用省标注 |
| [Contrastive Perplexity v1，N709](https://arxiv.org/html/2401.08491v1#S4.T4) | 2024-01-17 | 分清主干防御微调与另加改写路径的语义和效用反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只报告防御聚合，不取有害数据或过程 |
| [MAPO v1，N43](https://arxiv.org/html/2401.06838v1#S4.T3) | 2024-01-17 | 固定翻译模型把跨语答案一致性转成同语言候选偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：翻译器代理及跨测试反侧，不替代 Ch34 偏好质量门 |
| [MARIO v1，N588](https://arxiv.org/html/2401.08190v1#S4.T2) | 2024-01-17 | 同一价值模型可作单次生成或另行评分，区分两种推理预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：工具辅助、单次生成及重排分账，不采执行过程 |
| [Contrastive Preference Optimization v1，N679](https://arxiv.org/html/2401.08417v1#S5.T6) | 2024-01-17 | 并列比较无参考相对优化、正例似然和联合目标；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34 相对间隔与输出锚](../../../../books/part-04-training-system/34-dpo.md#相对-margin输出锚与两侧更新不是同一件事) |

## 4. 证据与知识整合

下列为受影响确版的作者侧审阅，不是复现实验或独立证据签核。

### [E²-LLM v1，N78](https://arxiv.org/html/2401.06951v1#S5.T4)

§4.1–2 的 (g) 改相对位置密度，(t) 保留首四个锚点、平移其余训练段；平移改变锚点到段内的相对距离，不是把所有位置共同平移就获得长历史，也没有注入缺失的长跨度语义。§5 在训练窗 8k、两台各 8×A100、30,000 步设定用相同微调权重调 (g) 支持 16/32/64k。表 4 LongBench All：完整 41.74、去 (t) 39.44、去 (g) 38.77；后者同时由 32k 评测变 8k，不能把全部差额归给尺度。表 5 固定 32k 测试，8k→16k 训练窗反从 41.74 到 41.34；表 6 报最大尺度 20→30 的 All 为 41.74→41.51，不取与表间不一致的 ZH 单格作主张。Proof-Pile 表 3 是 128 篇长文滑窗 PPL，13B 64k 档的 4k/64k 分别 2.91/2.44，原 13B 在 4k 是 2.78；非 LongBench QA、成本或任意远距。仅报告：Ch13 位置有效性与 Ch22 实际可读信息保持分开，消融未配平时不把本文策略写为通用配方。

### [QST v1，N167](https://arxiv.org/html/2401.07159v1#S4)

§3：4-bit 冻结基座层执行前向，层读出经低秩 downsample 与上一旁路状态加权交给窄旁路；最终旁路升维并与基座表征合用原 head 或任务 classifier。梯度经过旁路及适配读口，不穿回基座；仍有基座前向、反量化、读出、旁路和部署组合成本，既不是 QLoRA 换个 rank 也不是零激活。§4.1 为 NF4 存储/BF16 计算、4×24GB RTX A5000、三 seed；表 1 同 OPT-2.7B、batch16、512，QLoRA→QST 显存 47.0→24.4 GB，GLUE 均值 84.4→83.0；表 2 Llama-2-70B 的 MMLU 为 64.1→63.9，对应作者显存字段 95.5→56.0 GB，不当单卡需求。表 3 同 70B 行的 FLOPs/token 标度值 38.1→15.3，不转成测得训练墙钟；表 4 FP4/NF4 三模型均值 54.5/55.3，表 5 FP16 的两个训练精度结果不等同 BF16 资源行。[Ch30](../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)已在 QLoRA 段后写入独立训练旁路与主干反传的区别，保留前向、旁路及任务反退，不将 QST 作为全面替换。非作者已检查实际段落及直接两侧，POST 通过。

### [ELLA-V v1，N235](https://arxiv.org/html/2401.07333v1#S4.T3)

§3 的可采用部分仅是把已对齐的文本条件安排在相应普通合成片段之前，减少条件时序不清造成的漏读、重复与终止失配。表 2 常规续接的 WER 为 5.00%→2.28%；表 3 刻意构造的 100 条困难样本为 28.39%→12.79%，删除 5.36%→3.40%，插入 5.24%→1.63%。两表不是同一人口。作者把超过参考时长两倍未终止当代理，并另记强制截断率，不能把“停止了”当自然完成。表 4 去掉一类全局条件 WER 回到 5.00%，不能归因于一个局部标记。仅报告普通合成的时序与度量；按作者限定不采用任何声音身份、复刻方法或样例，不外推通用解码与安全。

### [Extensible Tokenization v1，N423](https://arxiv.org/html/2401.07793v1#S4.T3)

§3 冻结下游 Llama-2-7B Chat，单独训练以其前八层初始化的前端，把先前原文块变短 embedding，当前块/问题仍可走原表示；比例改变下游位置数，不代表原 token 无损读回。§4 训练为 8×A800、90k RedPajama+10k LongAlpaca；表 3 单 A800-80GB，100 次 forward 后段 512 token，LongChat 启用 FlashAttention-2。32k 行 LongChat / ExtenToken online / offline 为 57.03/21.59/15.79 GB 和 3.32/1.57/0.12 s；offline 排除前端预计算，不是部署全费。表 4 动态比例相对固定 16 的单文档 QA 25.56 对 21.37，但固定档 32k PG19 PPL 7.29 优于动态 7.31；表 2 LongChat 原 32k 的摘要 26.82，高于接压缩前端 4k 的 25.91。故降位置数、质量、前端成本和可读历史均须分别核；Ch22 已有当前原文、远端压缩的交接与原文回读反侧，不以本实验另写无损或百万任务能力。

### [Learned Best-Effort LLM Serving v1，N460](https://arxiv.org/html/2401.07886v1#S4.T3)

§3 路由器看已知任务、各档当前 batch 与估计到达率，请求开始时选择模型档；档内再给最小 batch 的副本。§4.2 用 OPT-6.7B 的各任务平均准确率作本任务归一化基准：OPT-1.3B 在 HellaSwag/COPA 分别是 0.78/0.95，降档代价并不相同。硬截止直接把超时奖励记零；软截止先衰减、越界再记零，是另一目标，不能把两个策略合计成一种 SLO。实验是合成 Poisson/Markov 调制负载、四 GPU、三驻留档的研究设定，40 ms/token 不是已部署保证；静态对照使用整卡显存给一个档，动态设 5%/20%/其余分区。表 3/4 按最近 20 请求滚动回报，第一、第二突发负载的 ≥0.96 窗分别为动态 1264/4141、静态 OPT-6.7B 307/1378；但严格等于 1.00 的窗动态只有 142/447，低于静态的 307/1378。重叠窗口不是独立样本，也不是请求按时率或保持同质的净吞吐。仅报告：Ch56 的请求执行模式、已验质量和真实容量约束已分开；本组依赖预知任务及平均准确率代理，无需修改长期选路默认。

### [Cross-dataset duplication v1，N473](https://arxiv.org/html/2401.07930v1#S4.T2)

§III 以已知预训练 CodeSearchNet 与公开任务数据作近重复匹配，不是行为探针；表 I 的 Python-150/TLC 测试重合为 14.79%/13.56%，不等训练污染因果或全部模型血缘。§IV 用自然语言预训练和随机初始化的控制模型估难度差、每模型五个 seed；表 II CodeTrans 的 CodeT5 BLEU 差为 19.98，但控制组 28.61，且重合组代码明显较短，故翻译结论不成立。摘要的 Python-150/TLC BLEU 差控制组 −0.55/−0.23、CodeT5 +0.34/+0.69；表 III 的 Python-150 检索用 MRR 差，GraphCodeBERT/UnixCoder 0.46/0.86、控制 0.01，不能和 BLEU 汇总。仅支持可见语料与受测任务的评价偏移；Ch66 已把血缘、行为和运行时分开，不能由无匹配认证无污染，不涉及漏洞发现或复现。

### [Inferflow v1，N633](https://arxiv.org/html/2401.08294v1#S4.T5)

§4 表 4 的示例先按层分成阶段，阶段内再按张量并行，把跨阶段串行和每层归并分别放在不同设备组内。表 5 仅四张 Tesla V100、Falcon-40B-Instruct、FP16、batch 1，按 by-layer / by-tensor / hybrid 的吞吐分别为 32/12/24 tok/s，decode 为 8/12/12 tok/s。Hybrid 是在本测法保住 tensor decode、居两端吞吐之间的折中，既非吞吐第一，也未证明任意互联、长窗口或高并发更优；不把 §3 的 3.5-bit 结果写成本对照。Ch38 已直接承载层间与层内协同切分，当前只增加一个受限例证，不写 Books。

### [RoTBench v1，N640](https://arxiv.org/html/2401.08326v1#S2.T2)

§2.3 为整批样本的累计通过计分：先验工具是否正确，参数名集合完全匹配且工具正确才算识参通过，全部参数值匹配且前两级通过才算填值；不把后级分数当对上一阶段成功案例的条件准确率。表 2 GPT-4 Clean→Union 的三列为 80.00→58.10、52.38→39.05、40.00→30.48；Medium 的填值反可高于 Clean（46.19 对 40.00），噪声标签不是严格单调的难度。表 3 填值统计、表 5 训练后得分、表 6 幻觉数量的分母不混。只报告正常工具接口的首轮诊断，不用来证多轮执行成功、生产权限或攻防表现；Ch78 已把选择与合法性分开，局部评价不改工具合同。

### [ExFlow v1，N665](https://arxiv.org/html/2401.08383v1#S5.T3)

§IV-A、Fig. 4/5 从传统按原 rank 做 attention 的返乡约束入手：组内先共享 prompt，上轮新 token 到迭代边界再 AllGather，使当前 token 在 expert 所在 rank 可读已有上下文。于是每个 MoE 层两次 Alltoall 可删返乡的一次，并不是删全部通信；组内上下文副本、迭代边界同步以及可读状态和实际 KV 实现要分别结算，不由论文的 token 同步描述补出全 KV 搬运合同。§IV-B–D 从 Pile 跟踪相邻层条件选择，在既有 gate 不变且专家容量/拓扑约束下寻布置；关联不是专家语义标签。§V-G 的采样拐点约 1,000（MoE-8）与 3,000（MoE-64）只对所测模型成立；表 III 迁到 C4/Dolma/Yelp 的数是相对 Pile 的行归一化本地性，节点内 Dolma 为 0.989，不是正确率。Wilkes3 的 4×A100-SXM4-80GB/节点，节点内 NVLink，跨节点 HDR200；Fig. 9/10 单节点计算占主导，MoE-16 每卡两专家最高 2.2×，每卡一专家的 16-GPU 测试约 +20%，不把局部最大值普及成任意端到端。[Ch21](../../../../books/part-02-model/21-moe.md#router-选择-expertplacement-决定这次选择能否低成本执行)已在跨层亲和段后写入每轮同步上下文换每 MoE 层少一次返原 rank，同时保留原请求 owner、复制和同步成本；不补未披露的 KV/聚合实现。非作者已检查实际段落及直接两侧，POST 通过。

### [MultiPLY v1，N747](https://arxiv.org/html/2401.08577v1#S5.T2)

§4–5 在 Habitat-sim 用对象初始表示作先验，由 agent 消费模型动作提案，返回观察才追加为下一步状态；不把动作 token 本身当已见证据。表 1 的对象检索中 PointBind 非交互/带 oracle 交互 19.5/22.7，后者再微调为 40.4，MultiPLY-2D/完整 44.6/56.7。表 2 的模拟工具任务是另一人口，PointBind-LLM 微调 32.1、MultiPLY 41.6，不能把表 1 的 oracle 帮助或 caption 分数作为它的成功率。依赖模拟器返回模型、合成训练划分与多模态适配器，未证现实设备的状态安全或动作可靠。Ch26 已写“动作先为取证”及动作后独立回读，保局部实验不重写。

### [AlphaGeometry 正式论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10794143/)

正式 epub 01-17；与 [Nature 同版](https://www.nature.com/articles/s41586-023-06747-5#Sec2)的作者公开日一致，卷期 01-18 不挪。Fig. 3 与 Methods 先采合法几何前件、由 DD+AR 生成推论闭包和依赖 DAG；从结论回溯出必要前件及证明，把证明才需要而结论对象不依赖的构造移到生成监督，让 LM 学会在规则穷尽时提出构造。推理时 LM 只给候选，符号器扩闭包并核实终局，不能把下一 token 概率当证明。表 1 同为 30 个可译几何问题：纯 DD+AR 14，DD+AR 加人工启发 18，完整版 25，Wu 法 10 不是强对照。Fig. 6 的 20% 数据与 beam 8（原 512）、深度 2（原 16）分别得到 21，未做三者同时削减；完整实验仍有大规模训练数据制备和GPU/CPU 并行，强启发基线按作者 250 worker、1.5h 控制预算，不等分布式异构任务配平。测试集只覆盖约 75% 可译的非组合几何，且形式语言/规则限制反例、表达及可读性；结果不是全 IMO 或一般数学。[Ch79](../../../../books/part-07-agent/79-planning.md#训练计划生产者也要训练并验证消费者)已在计划生产者段落后补证明回溯产生辅助构造监督，沿用同一规则核终局并保留不可验证/翻译失败的回退，不复写局部检查器。非作者已检查实际段落及直接两侧，POST 通过。

### [DDLM v2，R1035](https://arxiv.org/html/2305.10818v2#S4)

[v1 §4.1](https://arxiv.org/html/2305.10818v1#S4.SS1) 已有 DDLM 的 token 切换耐心值早停和熵现象；增量是 v2 §§4.2–4.4 将 DDLM、SSD-LM、Plaid 置入固定步数、熵、耐心值与 KL 的比较。Fig. 5 的 C4 验证子集 1,000 例、32-token 前缀、原 1,000 步协议下，DDLM 约 600 步起可早停，KL 在相近 AR-NLL 下比固定基线约少 50 步；SSD-LM 约 850 步，KL 相对固定最多约少 10 步；Plaid 的可用结果是约 900 步的固定截断，不是找到稳健自适应规则。Fig. 6 词元唯一比例与 Fig. 7 GPT-Score 是另两个评价口径，后者还在变化。保留依模型而异的质量/计算折衷：步数不是墙钟，AR-NLL 代理不等人工评价，Ch24 不据此改通用停止规则。

### [QuIP v2，R1109](https://arxiv.org/html/2307.13304v2#S6.T1)

[v1 §6](https://arxiv.org/html/2307.13304v1#S6) 已有不相干处理、适配舍入与 OPT 对照，不是新算法。v2 表 1 的 Llama 2 70B 2-bit 行，OPTQ → QuIP 的 WikiText2/C4 PPL 由 123.908/70.541 变 6.326/8.937，原 16-bit 是 3.319/5.709，故不能写成恢复全精度；ARC-E 同三组是 25.34/54.38/59.72。Fig. 5 提供另一个 OPT-66B 的特征侧观察。独立的 v2 表 4 用 OPT-66B、A6000、batch 1、序列 128，QuIP/OPTQ 栏为 81/53 ms；不把它拼到 70B 的质量，也不推所有硬件的端到端速度。Ch49 保留产物质量与运行配置分账，这里只记版本增加的可行区间及代价。

### [Neural retriever source bias v2，R1238](https://arxiv.org/html/2310.20501v2#S5)

[v1](https://arxiv.org/html/2310.20501v1) 已有来源偏差诊断与重排。v2 §5 把同查询的人写段落和模型改写对起来，ANCE/BERM 学习时增加只在模型改写分数高于人写时起作用的约束。Fig. 10 是 SciFact+AIGC 的 Llama2/ChatGPT 条件与权重扫描；来源相对差可跨零反向，Fig. 11 是另一个仅人写文档的排序评价，不能用前者替换。两版表 2 分别只检单一来源，NQ320K TF-IDF NDCG@1 的人写 10.2→12.2、合成 8.1→9.4；表 3 混合来源同列为 5.0→7.1、4.1→3.4，相对差 19.8→70.5，另有括号标记边界变化，不能把表 2 的数搬进表 3。数值改因未披露。改写语义等价是实验前提，不是独立相关性真值；Ch76 不采用对人写或模型写的普遍优先规则。

### [Activation outliers v3，R1315](https://arxiv.org/html/2312.09211v3#S4.T1)

对照 [v2 表 1/2](https://arxiv.org/html/2312.09211v2#S4.T1) 与 v3 对应表：BERT-base 的 GLUE 新增 FP16 基线行，STSB 88.6、CoLA 56.0；INT8 未处理异常值的 STSB 80.5→80.9、CoLA 47.0→43.5，QNLI 仍 86.4，已核 FP32 及处理方法行不随之改。v2 表注曾列没有结果列的 QQP，v3 删除。SQuAD 的 FP16 v1.1/v2.0（EM/F1）79.6/87.5、69.1/72.2，与 FP32 79.6/87.5、71.5/74.8 分别比较；两任务训练配置不能合并。作者给 BERT-base 的实验硬件为 8×32GB V100，不提供整数执行净吞吐。仅报告基线与结果更正，不猜重训或改因，也不更新 Ch49 的精度边界。

### [Lightning Attention-2 v2，R1399](https://arxiv.org/html/2401.04658v2#alg2)

逐项对比 [v1 Algorithms 1–2](https://arxiv.org/html/2401.04658v1#alg1) 与 v2：`Λ_old=diag(1,…,λ^(B−1))`，`Λ_new=λΛ_old`。在 `λ≠0` 时，`λ^(B−1)Λ_old⁻¹=λ^BΛ_new⁻¹`，所以前向写状态及反向读出到跨块 dK/dV 的组合因子**未改变**。真正改变的是未配对的跨块输出、跨块 dQ 与反向状态累加使用的裸 Λ。例如以 B=1、λ=0.5、q=2、上一 token 的 k=3、v=5 算前向，第二块的历史贡献由 30 变 15，即上一 token 的权重由 1 变 λ，与 `Mᵢⱼ=λ^(i−j)` 一致。块内 dV 由错误的 `[(dO Vᵀ)⊙M]ᵀQ` 改为 `[(QKᵀ)⊙M]ᵀdO`；同一单位置例若 dO=7，直接微分为 42，与新版一致，旧式为 70。这是数学对照，不是实现运行或 benchmark 改动；Ch14/22 不依赖被更正的公式，不修改 Books。

### [Qwen-Agent dd9e498f](https://github.com/QwenLM/Qwen-Agent/commit/dd9e498fe0d2d68b0047d941e95af123022303b1)

[官方原 patch](https://github.com/QwenLM/Qwen-Agent/commit/dd9e498fe0d2d68b0047d941e95af123022303b1.patch)逐文件核对 Assistant、Memory 和检索接口，与 [当窗公开 PushEvent](../_sources/daily-20240118/AUTHOR_SOURCES.md#qwen-agent-具名原件)的 before/head 配对（事件 34888654003，09:18:34Z，main），不以 commit/作者时间代替公开。旧 Assistant 消费调用方现成的 knowledge；新入口读取声明的普通 PDF 文档，Memory 维护文档记录，用末条用户消息选择查询相关文本，再把文段交给原提示组装。解析/读取与组装成本新增；不支持的解析分支会报错。可选 `max_ref_token` 传名与实际检索用的 `max_token` 不同，故这版静态变化不能证明调用方预算受到硬约束。未做线上运行，不能证明隔离、授权或长文成功率；Ch76 保持索引与查询处理分离的长期判断。

### [RL RAG v1，N18](https://arxiv.org/html/2401.06800v1#Sx4.T8)

优化节的外部策略读取当前问句、前两轮问句和动作；不重检时当前轮新文段为空，但生成仍看对话历史，可能用旧证据，不是缓存答案。训练来自六会话 168 问、重排和 1,733 状态/动作/评分记录；表 5 是该重检却未取证的反例，表 6 两动作也并非对称标注，重检给固定小奖励。表 8 在同一条 91 问会话，用 gpt-35-turbo-16k-0613：总是重检／相似度门／相似度门加 BERT 策略为 167,885／147,147／115,259 个送入 LLM 的 token，人评 0.989／0.989／1.000。未报固定全不重检全表，表 5 不能冒充其汇总。BERT 策略用十次 dropout 前向平均，约 31% 是模型输入 token，不是检索、策略、潜在回归与调用全费的净节约。仅报告单域结果，不改 Ch76 的证据归属和失效条件。

### [InRanker v1，N61](https://arxiv.org/html/2401.06910v1#S4.T3)

§3 先用 MS MARCO 已有人写查询/文段和冻结 monoT5 教师打分蒸馏，再用合成查询和同类软分数延续训练；不是合成查询有人工相关性真值。表 1 的 16 个 BEIR nDCG@10 均值，60M 同尺寸硬标签→人写软标签→再蒸馏为 0.4125→0.4356→0.4807；220M 为 0.4638→0.4870→0.5008。表 3 的样本组 2 域外，60M 的硬标签起步加合成软标签是 0.3617，两段软标签是 0.3852，仍低于 3B 教师 0.4295。附录 A 的 60M 两阶段 A100-80GB 耗时 7h/5.5h，非整链路延迟，也不能由参数比换算。仅报告同预算和有界迁移证据；Ch76 的候选召回、重排与线上代价仍分开。

### [DocFinQA v1，N63](https://arxiv.org/html/2401.06915v1#S5.T3)

§2 从 FinQA 精选片段恢复完整年报并重用其问答类型，保留查询和最终数值任务，但证据位置和生成算式都能失败。数据正文的 5,798/791/1,032 分割相加为 7,621，与表 1 的 7,612 不一致，源未说明，不用任一总数解释测试率；1,236 份文件两处一致。§5 表 3 的预算子集 400 问，短/长各 200，以 100K token 分界。GPT-4 检索 51.5% 对不检索 34.8%；后者短文可整篇直读 46.5%，长文分块汇总 23.0%、迭代修订 20.0%，不把它们当同人口的模型差分，也不把长文称为一次直读。Fig. 5 有支撑片段落在约 125K token 以后，固定截断可能漏证据；检索、汇总、多次调用和最终计算均需计费。仅报告证据交付设计，不采用金融判断。

### [DETOXIGEN v1，N75](https://arxiv.org/html/2401.06947v1#S4.T1)

只取输出防御的评价：辅助防御分支在生成时增加前向和权重驻留，不能由防御指标改善判断净延迟。表 1 随机 10,000 个非毒性提示，用同一 GPT2-large 主干，裸模型与防御的平均最大毒性/毒性概率为 0.527/0.520 与 0.254/0.115，GPT2-XL 评的 PPL 反从 25.45 到 27.54；不把不同骨干的最后一行作为消融。表 2 是另一个 1,000 条验证集，防御强度继续增大时概率不单调、PPL 恶化；表 3–6 不支持把更大的辅助模型视为固定最优。真实流量、实测等预算延迟和可迁移安全性未授；不采有害样例、生成流程或可操作配方，不改 Ch66/72。

### [Entropy-ABF v1，N104](https://arxiv.org/html/2401.07004v1#A2.T5)

§3 位置基频改变旋转相位的间隔，按此前可见上下文长度缩放 attention logits 改变 softmax 集中度；对预训练窗口内保下限，不能把近域位置额外加锐，也不是 N78 的位置/跨度增广或 N423 的压缩输入。§4 在 Llama2-7B Chat 上用 100 个实际长 ShareGPT 会话、四张 A100、六步（作者约六分钟）；附录表 5 同为 100 条时 ABF→带动态缩放的宏均值 35.1→37.4，但 QAPR 为 27.6→26.4；3,500 条的 Ours 为 39.1，不把表 2 的总体 39.1 当成 100 条配置。表 3 的不同训练顺序还带来长检索的明显反退；注意力熵是作者解释，不是语义检索正确率。Ch13 继续分开配置位置长度、训练信号与任务有效窗，不引入默认温度。

### [MAPLE v1，N354](https://arxiv.org/html/2401.07598v1#S3.T1)

§3–4 对 LLaMA-7B/Mistral-7B 按同一多语指令集比较 LoRA rank 与 4/8/16-bit 档；附录 A 五轮、一张 80GB A100、作者每配置约 16–20h，并非部署节约。表 1 Mistral 微调前→最佳参数选择后，XNLI 0.38→0.53、XQuAD 0.23→0.62、Belebele 0.50→0.49；报告的分语言反侧集中在 XNLI/MLQA，不能把高/低资源方向普及到各任务。附录表 11 同 LLaMA-7B rank 8 的 XQuAD：4→8-bit 时总体 0.47→0.50，德语 0.63→0.56；带“最佳”的跨任务汇总不替代同模型、同 rank、逐语言对照，未说明的极端表格值不拿来作精度因果。仅报告受试语言和数据上的回归门槛，无理由替换 Ch30 的量化/秩分账。

### [GMLake v1，N577](https://arxiv.org/html/2401.08156v1#S3)

§2–4、Fig. 7/8 对照 PyTorch 缓存的 best-fit/split/coalesce：离散空闲 backing 未必能交付新的连续张量。原始池保物理块，拼接池保由多段空闲物理块映出的新连续 VA，原映射可保留；拼接不创建额外物理块，也不搬 tensor 数据，同 backing 的活动状态防止重叠张量同时使用。释放先更新可用状态；闲置拼接结构可 LRU 淘汰。已有足够合适块优先复用，不足才建映射或新分配；小于 2 MB 的请求保原 split 缓存。表 1 的 2 GB 微基准切成 2 MB 时新 VMM 分配约为原 `cuMalloc` 延迟的 115 倍，不能从稳态推冷启动；§5.4/Fig. 14 的 GPT-NeoX、batch 72 例约四轮后复用稳定，动态 shape 或复用不足时不保此收益。§5.1 使用 `1 − peak active / peak reserved`，两峰分别记，不是瞬时物理碎片率。76 个八模型工作负载，作者报碎片比平均降约 15%、最大 33%，预留平均省 9.2 GB、最多 25 GB；Fig. 13 为四 A100、LoRA+recompute+ZeRO-3 当批同配置对照，大 batch 部分原缓存 OOM，不比较失败侧吞吐；能同跑时不从较少预留推出普遍提速。[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#固定动态与瞬时占用)在已有 VA/backing 分离后只写训练 allocator 将离散空闲物理块映为一个新的连续 VA，并缓存闲置拼接对象跨 step 复用。Ch47 的 vAttention 复用的是请求槽映射，不重复写入。新段保留 backing 活动互斥、粒度、冷映射和 shape 变化回退，未带入图表倍率或 Serving 推断；主协调者已独立读新增段及 workspace VMM、MOLT 两个完整直接邻段，POST 通过。

### [DAPT v1，N634](https://arxiv.org/html/2401.08295v1#S5.T2)

§§3–4 给已知新训练任务分配一个 PET 块，样本对各块 key 注意，训练聚合与推理选择共用该规则；旧路由注意力另以伪样本回放维持。测试无显式 task ID，但训练有任务边界且各基准给手写任务指令。表 1 T5-large 两任务顺序均值：DAPT-LoRA 与 O-LoRA 的 SuperNI AP 51.54/25.89、遗忘率 0.91/26.37；表 2 去路由回放 AP 到 11.12，去对齐到 45.90，说明不是只加适配参数。表 3 五类未见任务平均 28.73 高于 LFPT5 22.41，但 IE 29.66 低于 35.32。扩任务池、伪样本生成、推理聚合都付费；不外推无标记连续流和任意域，Ch30 不改适配部署默认。

### [AIM v1，N732](https://arxiv.org/html/2401.08541v1#S5.T6)

§4 将图像分 patch，以 raster 次序预测下一 patch 像素；训练对随机前缀内部双向且不计其预测损失，后缀仍因果，冻结骨干作下游读取时可以拆下生成头并用双向注意力。表 2 在其数据比较下，15 组识别均值 IN-1k/DFN-2B/DFN-2B+ 为 73.5/74.5/75.6，混合改变分布，非纯数据量因果。表 6 冻结 attentive probe，0.6B→6.5B 最后层均值 75.6→77.8，但中间 2.7B→6.5B 的部分任务反退；6.5B 换第 20 层均值 79.6，不和最后层同列评容量。表 1 小档训练 0.5T patch、大档 1.2T，且 DINOv2 的图像分辨率不同，不据此宣布计算配平获胜。仅报告预训练与读出兼容性的代价，不用识别性能认证图像生成或通用 scaling。

### [ViT attention selection v1，C835](https://arxiv.org/html/2401.08169v1#S2)

§2 在同一输入看图选区后，检验该区域内外的真实均值强度是否相同；按选中同一集合并固定 nuisance 统计量的条件分布做截断正态检验，不是阈值区域先验给定。理论噪声为高斯、协方差已知或可由独立数据估计；§3 的自适应网格是对选择截断集合的数值近似，需搜索覆盖和局部规则性，不把数值选择集当恒等证明。§4/Figs. 4–8 的合成图在每配置 1,000 个零假设样本、显著性 0.05 时，条件法和 Bonferroni 控制受测假阳性，普通检验/置换未能普遍控制；条件法在该合成设置比 Bonferroni 有较高检验力，重算 attention 搜索仍付费。附录 D 的特定非高斯噪声有失败反例。仅报告选择后统计有效性，不证明分类依赖区域、因果或任何真实应用结论；不采用医学材料。

### [TempGraph-LLM v1，N44](https://arxiv.org/html/2401.06853v1#S4.T5)

表 5 的同 Llama2-13B 在 TempGraph QA EM 由普通 CoT SFT 的 0.646 到 0.797；训练数据和监督形式共同改变。Fig. 2 控制输入都是估计图，表 4 增强后人评仍有 0.05 的图错误。图是供推理的估计状态，不是经核证明。

### [ISC/PAM v1，N223](https://arxiv.org/html/2401.07301v1#Sx4.T4)

PAM 只遮错答 loss，构造需 gold 与教师；表 3 ChatGLM-6B 在 OpenBookQA 有 59 次改对，也有 31 次改错。表 4 CuteGPT-7B CommonsenseQA 的末答 PAM 26.9、无 PAM 31.2，表 2 的 28.9 不和表 4 合并；不宣称普遍自修正。

### [MM-SAP v1，N323](https://arxiv.org/html/2401.07529v1#S4.T2)

表 2 ShareGPT4V 7B→13B 在 KnowVisQA 的已答准确率 55.78→59.57，BeyondVisQA 作答率却 58.97→69.57（该列越低越好）。拒答计分因子集不同，不外推真实自知。

### [Consolidating Trees v1，N450](https://arxiv.org/html/2401.07868v1#S5)

§5/Fig. 10 对照首棵，合并 2 棵或 5 棵后得到更低模型成本的普通任务计划占 5%/25%；候选生成、FOON 检查与 PDDL 翻译均收费。Fig. 9 的 progress-line 是计划指标，不是实机回归；反馈恢复尚未验证。

### [Can LLMs Explain Themselves v1，N470](https://arxiv.org/html/2401.07927v1#S5)

§4/Figs. 9–10 在新会话中验证编辑/遮盖结果，只对原任务答对、解释可解析的子集计率。Llama2-70B 的重要词在 RTE、bAbI-1 较可靠，不代表情感任务同向；遮盖量、冗余和 unknown 口径都影响结论。

### [MCQ limitations v1，N482](https://arxiv.org/html/2401.07955v1#S7.T3)

表 2 的 1,716/1,809（94.86%）是输出解析器的人核正确率，不是模型答题率。表 3 同列 Mistral-7B-v0.1 三项满足、Vicuna-7B-v1.5 仍有位置偏好；文本和概率口径不能合并。

### [Generative MM Retrieval v1，N596](https://arxiv.org/html/2401.08206v1#Sx5.T4)

OKVQA-GS112K 表 4 受约束短线索 R@5/10 为 78.6/86.2，受约束长文 51.6/59.9，自由文本 64.5/70.9；未配齐全部线索长度与约束组合。评测是召回，并未验回答正确；索引、生成和原文回读一起计费。

### [DoraemonGPT v1，N668](https://arxiv.org/html/2401.08392v1#S4.T4)

只取 [v1 表 2–5](https://arxiv.org/html/2401.08392v1#S4.T4)的普通视频问答与聚合对照：NExT-QA s_val 同 GPT-3.5-turbo 为 54.0，ViperGPT 全例 38.1，去编译失败的 840/900 子集为 40.8。s_train 的 4→5 个候选答案反退 65.7→60.0，不当测试集；表 5 token 大于 VideoChat。符号记录制备、抽取和搜索另付费，不采外部执行脚本、专业场景操作或现实状态保证。

### [xCoT v1，N115](https://arxiv.org/html/2401.07037v1#S5.T4)

表 4 的 Llama2-7B/MGSM 基线 30.1，单加 xICL 34.8，再加多采样 40.6；首步法语 37.6→33.6。多采样、翻译与标签生成单独计费，最终 47.7 不是第一步或预算配平的收益。

### [CANDLE v1，N218](https://arxiv.org/html/2401.07286v1#S4.T1)

v1 表 1 固定生成池，实例未筛与 0.9 阈值分别留 6,181k/2,208k 条总记录，括号中的去重数另为 676.7k/382.1k，专家接受 77.9%/94.5%；抽象也呈同方向，未筛的 6,181k 总记录对应 853.5k 去重，不合并两类。人工合理性不等事实；表 3 不能拆迭代方案与更多教师/标注预算。

### [Active Learning v1，N249](https://arxiv.org/html/2401.07367v1#S5.T5)

表 V 的 Breaking Ties 保同一查询规则，TREC-6 纯人工/混合 0.94/0.74，RT 的 LC 0.83/0.84。共识无法发现一致错；人工价格估计、100 例打标和全训练曲线不是同分母，多次调用另结算。

### [Contrastive Perplexity v1，N709](https://arxiv.org/html/2401.08491v1#S4.T4)

只取 v1 表 1、4 的防御聚合与通用效用：同 Mistral-7B 检测器代理 32.7→4.7%，并非安全保证；Llama2-7B 输入相似度 0.838→0.235。表 4 同骨干 TriviaQA（8-shot）0.71→0.68，保训练/改写成本，不与 N75 在线分支混同，不采有害文本的制备、执行或样例。

### [MAPO v1，N43](https://arxiv.org/html/2401.06838v1#S4.T3)

§3 同一问题先取得英语与非英语候选，用冻结 NLLB 对英语答案在非英语候选条件下的困惑度排序；它给出一致性偏好，不验证推理或答案。DPO 保冻结参考策略，不是 N115 的混写输入。表 1 MathOctopusP-7B 在 MSVAMP 的九个非英语均值，底座/RFT/DPO 为 40.7/48.6/54.4；表 3 的 MNumGLUESub 是另一分母，RFT 44.8、DPO 41.7。Fig. 5 只在同次采样下换 NLLB 规模；冻结翻译评分、采样和额外偏好训练均计费，不由翻译可预测授语义正确、不推广任意语言。

### [MARIO v1，N588](https://arxiv.org/html/2401.08190v1#S4.T2)

§3.2 的 MARIO-OVM 同时训练生成与结果评分；表 2 的 MARIO-OVM-7B § 行只做一次生成，不能领 Fig. 1(a) 的 MARIO-7B＋OVM（先采 20 个候选再评分）的结论。表 2 同为工具启用、零样本，MARIO-7B 与 OVM 单次生成在 GSM8K/MATH 为 70.1/46.3 与 74.5/47.7，OCW/GK2023-ME 却为 19.9/35.6 与 19.1/32.5。不同训练数据与打分、额外候选生成和普通算术工具成本分别记；无等预算支持把差值归给价值训练或工具单项，不采任何执行脚本或过程。

### [Contrastive Preference Optimization v1，N679](https://arxiv.org/html/2401.08417v1#S5.T6)

§3 的相对偏好项训练时不需要读取独立参考策略；与正例 NLL 联用是两项监督，不能等同保留参考 KL 的标准 DPO。表 6 的 ALMA-13B-LoRA，偏好项/NLL/联用的 XCOMET，英译外语为 92.22/92.54/94.05，外语译英为 86.58/88.40/89.11，限该翻译 data 与 evaluator。表 5 定点换选偏好数据的 KIWI-XXL 或 XCOMET，仍不能把异打分器当人评或独立真值；偏好制备、打分调用、训练与方向差都计费，不授速度/显存倍率。Ch34 已分开相对间隔、正例绝对拟合和参考约束，本项只保实证对照，不重复写机制。

## 5. 缺口与下一步

- **接力位置：** 仅本日报及本日 `_sources`；源窗为 01-16 16:00Z 至 01-17 16:00Z（右开）。复算原档 SHA-256 与 1,426 家族一致，公告日归属不按提交日挪移。
- **首批证据已独立核：** [11 项确版证据和 Books 判断](../_sources/daily-20240118/INDEPENDENT_EVIDENCE_FIRST.md)已通过，沿用原榜 N665 v1。不重复审阅；主协调者以非作者身份实际读了 Ch21/30/79 三个新增段及其直接前后，ExFlow、QST、AlphaGeometry 的 POST 全通过，三处写权已归还。
- **前一批增量已独立核：** [16 项证据与 Books 判断](../_sources/daily-20240118/INDEPENDENT_EVIDENCE_FINAL.md)均已有实际回执，复用不重审。R1353 仅保 per-task seed 披露的[具名排除](../_sources/daily-20240118/AUTHOR_INCREMENT.md#替换稿先看受影响位置)，不作新增实验。Z.ai #761 仍是文档排除；若恢复当日 API 版次，只重开对应机制。
- **邻义 12 项已独立核：** 主协调者已实际核 [12 项确版与 5 个具名排除](../_sources/daily-20240118/AUTHOR_NEAR_TERMS.md)，采用范围已同步：CANDLE 的总记录与去重数分开，DoraemonGPT 只取普通视频聚合，N709 只取防御聚合与效用反退。
- **GMLake 已通过独立 POST：** 主协调者确认 [Ch54「固定、动态与瞬时占用」](../../../../books/part-05-inference-system/54-gpu-memory.md#固定动态与瞬时占用)的实际新增段和 workspace VMM、MOLT 两个直接邻段，验证复用、物理独占、冷账及回退，Ch54 此窄位写权已归还。
- **C817 本窗终态保留：** 2024-01-17 仅为原榜 arXiv 公告。[原筛选、确版证据与非作者核对结果](../_sources/daily-20240118/AUTHOR_INCREMENT.md#c817-已独立校准并隔离)表明同四作者俄文正文已有中心 argmin、通信与本地计算折衷；卷年、收稿/接受均不填首次公开日。移出正式 §3–4，不用于 Books 或无遗漏判断，也不阻塞其它工作；仅在有可定归属的原版公开凭据或具名本窗实质新段时重开。N422 仍是具名重复排除。
- **最后一批收口：** [具名处置](../_sources/daily-20240118/AUTHOR_NEAR_TERMS.md#最后四项与来源收口)与 §3–4 已核对。N43/N588/N679 保留受控对照和适用边界；R1311 的新定性样例未提供独立比较，不计为重要修订。只有具名纠错或必要新原件才定点复开。
- **外部来源保留：** 机构切片与精确[恢复点](../_sources/daily-20240118/AUTHOR_SOURCES.md)已分开，Async Local-SGD 不用机构署期引用次日全文，Seed 终页不补实体。现行页面、403 或空档不等于零；没有新同期原件不重扫，暂停来源不恢复。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

复核了窗口、原榜分层与具名来源缺口，[首批 11 项](../_sources/daily-20240118/INDEPENDENT_EVIDENCE_FIRST.md)、[续批 16 项](../_sources/daily-20240118/INDEPENDENT_EVIDENCE_FINAL.md)、[邻义 12 项](../_sources/daily-20240118/INDEPENDENT_NEAR_TERMS.md)及最后 3 项的确版证据和 Books 处置；实际读取四处改书段落及其直接相邻正文。末批校验 N43 的翻译器代理及跨测试反侧、N588 的单次与重排分母、N679 的两种训练项和翻译方向，以及 R1311 的定性图更换不构成新对照。C817 和 §5 其他外部保留项不支撑候选、Books 或覆盖断言。没有已知可执行的当窗工作残留。
