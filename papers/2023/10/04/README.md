# Daily Research — 2023-10-04

**规范：** V3
**窗口：** 2023-10-03 ～ 2023-10-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-17T09:28:48+08:00

## 1. 结论

已审阅 44 个本窗材料家族：4 项深入、40 项标准；已有 Books 写入 2 项、已有覆盖 14 项、仅报告 28 项。本轮补 24 个家族，DataInf、BooookScore 和已有书稿回执沿用，既有候选日期不变，未写共享文件。

新增对照保留几项无法合并的结论：Corex 的候选选择差额不计作调用费；CLIPSelf 的区域收益不覆盖所有背景类；两个驾驶稿的开环量尺不可互换；PB-LLM 的位宽不能代质量与内核，UniAudio 的帧内码层与实测工时也须分开。正文、版本和取舍见 §3–4；整日独立复核已通过，未恢复的原榜分组和机构材料按 §5 隔离，不据此宣称全量覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)两次实取的 XML（1,459、1,481 项）按 UTC 筛本窗均只见 DALL·E 3 系统卡，与 09-20、10-19 是不同事件；[同期 Research 首屏](../_sources/daily-20231004/CALIBRATION.md#回填验收与整日复核)两个正文响应同内容，另实取 Twill 默认 4/165 | 受阻 | RSS 和已见首屏已查；只用取得 10-03 的缺页或可定日具名原页重开对应范围 |
| SRC-ANTHROPIC | [Research 两侧快照与具名原文](../_sources/daily-20231004/DISCOVERY.md#机构同期证据和恢复边界)实取；评价文章原页 10-04、两条解释性研究 10-05，均在窗外 | 受阻 | 近邻索引非 10-03 完整目录；需当窗档案或可定日的具名正文 |
| SRC-GOOGLE-AI | [RT-X 原公告](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types/)入窗；[DeepMind Publications p9](https://deepmind.google/research/publications/page/9/)两条 10-03 题录都只链翌日 arXiv。Google Research Blog [p1](https://research.google/blog/2023/10/)、[p2](https://research.google/blog/2023/10/?page=2)夹窗；[旧论文入口、现行年筛](../_sources/daily-20231004/DISCOVERY.md#机构同期证据和恢复边界)不绑定首公开 | 受阻 | 已读博客和 DeepMind 具名项；Google Research 论文缺 10-03 同期列表或独立公开时钟的原文 |
| SRC-META-AI | [10-03 FAIR 快照](https://web.archive.org/web/20231003112652id_/https://ai.meta.com/research/)只取得 29,984 bytes 的部分首页；[10-04 快照](https://web.archive.org/web/20231004094049id_/https://ai.meta.com/research/)为精选目录；[作者目录](https://ai.meta.com/people/791994286528464/victoria-lin/)旁证 RA-DIT，不另计 | 受阻 | 部分首页和精选不能代首公开顺序；需同期可按日枚举的 FAIR 快照或具名原稿 |
| SRC-QWEN | [现行题录](https://qwenlm.github.io/publication/)是 Selected Publications，[Blog p9](https://qwenlm.github.io/blog/page/9/)是回顾末页；[旧项目发布历史](https://github.com/QwenLM/Qwen#news-and-updates)见 Qwen-14B 09-25、Int8 权重 10-17 | 受阻 | 10-02 至 10-05 [博客 exact 200 索引](https://web.archive.org/cdx/search/cdx?url=qwenlm.github.io%2Fblog%2F&from=20231002&to=20231005&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Clength)为空，主页与题录的历史索引复取未连通。仅复开 10-03 官方正文或有同期公开证据的具名制品；当前条目与分支不代同期官网。 |
| SRC-DEEPSEEK | [现行官网](https://www.deepseek.com/)不覆本窗；[Coder 原仓对象](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)创建 10-20 UTC，具名作者原稿也在窗后 | 受阻 | 缺 10-03 同期目录或具体第一方技术产出，不把仓库创建日当公开日 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)与现行应用页无早期原件；API 限流后改核[网页分支](../_sources/daily-20231004/DISCOVERY.md#机构同期证据和恢复边界)，Cookbook 本窗无提交组 | 受阻 | 仅确认所见分支时钟；需旧域同期快照或能定日的官方确版技术材料 |
| SRC-TENCENT-HUNYUAN | 来源按本历史任务暂停，不访问 | 受阻 | 当前授权内不复查；不作无命中或检查完成，仅在用户恢复来源时定点重开 |
| SRC-ZAI | [Research、ChatGLM2 与 CogVLM 分支核对](../_sources/daily-20231004/DISCOVERY.md#机构同期证据和恢复边界)；[CogVLM 精确补丁](https://github.com/zai-org/CogVLM/commit/524dd4f8224371c7f1aafdbf09a89247a37cb0f4.patch)有 10-03 Git 时钟，17B 明确发布记录是 10-05 | 受阻 | 10-03 的 10Z／11Z 公开归档现已可取，未匹配具名仓/提交；不代全窗。须绑定该 head 的公开事件或同期具名原文 |
| SRC-BYTEDANCE-SEED | [官方论文年筛 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)带 `x-tt-locale: US` 重现 11/11、无下一页，按北京日期本窗零条 | 受阻 | 当前年度回填目录已查，不证明同期其他渠道无发布；只以 10-03 同期目录或具名技术原件重开 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)限窗；PaddleNLP develop 与 ERNIE release/v1.5 日切片均空；[迁移回顾](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/im88gs8p4)只给 V2 月份，4.0 具名活动是 10-17 | 受阻 | 缺 10-03 旧目录或 V2 具日原说明；分支和月级回顾不给首公开 |
| SRC-XIAOMI-MIMO | [MiMo 官方论文目录](https://mimo.xiaomi.com/#paper)和[原仓创建记录](https://api.github.com/repos/XiaomiMiMo/MiMo)均在 2025 建立这条研究线 | 不适用 | 只限 MiMo，不代表小米所有团队 |
| SRC-MINIMAX | [MiniMax Blog](https://www.minimax.io/blog)定点检索及[公司公开里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100324.pdf#page=6)只能确认 2023 已运营和部分年度模型，不见 10-03 原技术发布 | 受阻 | 需该日确版技术档或模型公告，不能由月/年和官方组织对象日期做归属 |
| SRC-ARXIV | [Tue, 3 Oct 23 公告](https://web.archive.org/web/20231003070141id_/https://arxiv.org/list/cs/new)只回放 #1–432 完整；[CV、AI、CL 分页、DOI 与 OAI 实取](../_sources/daily-20231004/DISCOVERY.md#主榜回放旁路与早稿差额)分账，定点比对具名修订 | 受阻 | New #433–698、Cross #699–781、Replacement #782–1206 原文缺失；现行 DOI/OAI 非原分组，现已隔离，恢复条件见 §5 |
| SRC-OPENREVIEW | 按需查同家族公开事件；保留已取 [GenSim](https://openreview.net/forum?id=OI3RoHoWAN)、[DITO](https://openreview.net/forum?id=wHlYlC2TCM) 等 10-14 note 的具名记录，复点 [InstructCV](https://openreview.net/forum?id=Nu9mOSq7eH) 回页面验证 | 受阻 | 只及具名 note，不从 note 日期推出更早附件是否包含所用差额。采用内容仍由原榜、确版和有效回执支持；只在对应旧附件带公开时点可取时恢复受阻的早稿比较。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DALL·E 3 system card](https://openai.com/index/dall-e-3-system-card/) | 2023-10-03 | 同一图像生成器在不同产品入口未必同防护，卡片公开请求变换和分层检查，还报告自动补全可能改变用户原意，使入口、变换与输出的责任必须分别验；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [图文输入的控制通道与联合语义](../../../../books/part-06-ai-infrastructure/72-security.md#图文输入的控制通道与联合语义) |
| [Open X-Embodiment 与 RT-X：数据和 checkpoint 发布](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types/) | 2023-10-03 | 专用示教受目标本体样本规模约束，RT-X 给出合并多本体数据训练的实机替代证据，值得在低样本本体上把混训列为需对照的选项；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [数据演进：从专用演示到多来源对齐](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#数据演进从专用演示到多来源对齐) |
| [P3O v1](https://arxiv.org/html/2310.00212v1) | 2023-10-03 | 成对偏好不识别提示条件下的奖励零点；在线同题两条完整回答用分差更新并裁剪相对 log-odds 项，允许在只有终局反馈时选择不同于 learned critic 的 surrogate；3+2+2=7 | 深入完成 | 整合：`TRAIN-PPO` [比率形状、投影与自适应半径](../../../../books/part-04-training-system/32-ppo.md#比率形状投影与自适应半径)，已独立复核实际写入 |
| [GrowLength v1](https://arxiv.org/html/2310.00576v1) | 2023-10-03 | 固定长度训练的每批成本和长程暴露绑定；短到长日程在有限对照中可用阶段切换改变费用和损失，但大跳变可能反退；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Batch、tokens 与 optimizer steps 不是同一计量](../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量) |
| [FELM v1](https://arxiv.org/html/2310.00741v1) | 2023-10-03 | 已有标注材料不能证明检测器有效；论文拆开片段/回答、给标注参考和实际抓取参考文段，得出粒度及预给证据会改变检测效果的局部对照；2+2+2=6 | 深入完成 | 仅报告：作为受限检测器评价，未证明哪种切分或证据入口应全局默认 |
| [MEET v1](https://arxiv.org/pdf/2310.00819v1) | 2023-10-03 | 在共享参数联合拟合中，轻量偏好条件可能学弱；先单独训练条件再联合拟合，在受测任务中比一步训练改进局部代理评价；2+1+2=5 | 标准完成 | 仅报告：单一小模型、两种有分歧的模型评价，尚不能给可切换多偏好或通用训练配方 |
| [RA-DIT v1](https://arxiv.org/html/2310.01352v1) | 2023-10-03 | 把生成器用片段的能力，与检索器为指定生成器提高候选效用的能力分别适配和消融；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 Retriever 效用与独立召回](../../../../books/part-07-agent/76-rag.md#效用监督落到-retriever-以后第一阶段召回仍要独立检查)及[Reader 缺口训练](../../../../books/part-07-agent/76-rag.md#从缺口诊断进入-reader-与补检训练) |
| [SparseMixer v1](https://arxiv.org/html/2310.00811v1) | 2023-10-03 | 硬路由省掉未选专家执行，但普通反传会漏选择概率项；以单选专家的局部近似补给 router 学习信号，仍不执行其他专家；2+1+2=5 | 标准完成 | 仅报告：`MODEL-MOE` [Ch21 路由训练](../../../../books/part-02-model/21-moe.md#路由训练与状态均衡选择和贡献不能混成一个目标) 的早期 Top-1 替代分支；不外推通用无偏、训练吞吐或 Top-k |
| [BTR: Binary Token Representations for Efficient Retrieval Augmented Language Models v1](https://arxiv.org/pdf/2310.01329v1) | 2023-10-03 | 将不读 query 的段侧 reader 中间态二值化保存，在请求内恢复并执行必要融合；区分减少重算、减少存储与改变在线交互的收益；2+2+2=6 | 标准完成 | 仅报告：`AGENT-RAG` [Ch76 信息可见性与预计算](../../../../books/part-07-agent/76-rag.md#预计算能复用哪一端由信息可见性决定)的早期读者实例，不推广具体 codec 或无损结论 |
| [Merge, Then Compress: Demystify Efficient SMoE with Hints from Its Routing Policy](https://arxiv.org/html/2310.01334v1) | 2023-10-03 | 少执行专家不等少驻留；权重匹配对齐后，按校准路由统计分组并合并权重，仍可保留原逻辑路由 ID；2+2+2=6 | 深入完成 | 整合：`MODEL-MOE` [Ch21 专家权重与运行时工作集](../../../../books/part-02-model/21-moe.md#固定显存下副本数量与精度预算必须联合选择) |
| [UltraFeedback v1](https://arxiv.org/html/2310.01377v1) | 2023-10-03 | 把多维评分聚合与独立整体评分分别用于同规模奖励模型的混训对照；可据此设计反馈合同实验，不把两个标注流程的差额解释成评分粒度的因果收益；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-RLHF` [Ch31 反馈与奖励来源](../../../../books/part-04-training-system/31-rlhf.md#rlhfrlaif-与-verifiable-reward)已承载代理反馈及独立验证原则；本对照有流程混杂，不新增 Books 结论 |
| [DataInf v1](https://arxiv.org/html/2310.00902v1) | 2023-10-03 | LoRA 子空间中用逐样本阻尼逆响应的均值替代聚合后求逆，以受控精度损失换局部归因成本；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 目标与曲率](../../../../books/part-04-training-system/27-data.md#以最终参数为目标的-data-influence-是-endpoint-relative-attribution)已经区分代理曲率、局部排名和匹配反事实 |
| [BooookScore v1](https://arxiv.org/html/2310.00785v1) | 2023-10-03 | 用人工标注校准逐句连贯性量尺，发现摘要策略的相对结果随分块和评价维度改变；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 分开定义量尺与消费者](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先确认量尺的含义再读取分数)；不新增摘要默认路由 |
| [LLM-PFC v1](https://arxiv.org/html/2310.00194v1) | 2023-10-03 | 将动作提议与检查分开，局部消融使非法动作相对成功长度的不同作用可测；2+1+2=5 | 标准完成 | 仅报告：小规模符号任务对照，不修改 Ch79 的合法性与外部核验分工 |
| [ICL Repetitions v1](https://arxiv.org/html/2310.00297v1) | 2023-10-03 | 不改正确语义而重排选项，会改变分答案槽的准确率，不能从示范整体得分归因为学会规则；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 固定候选与逐题得失](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型比较先固定候选池适配程序再看逐题得失) |
| [Inference-time Dynamic Prompting v1](https://arxiv.org/pdf/2310.00867v1) | 2023-10-03 | 固定压缩权重后按请求选择软提示，量化与稀疏两种设置的恢复表现不同；2+2+2=6 | 标准完成 | 仅报告：对具体压缩、提示与任务的受限补救，不保证内部知识完整或净加速 |
| [SEED-LLaMA v1](https://arxiv.org/html/2310.01218v1) | 2023-10-03 | 在已有视觉 codec 上扩大 embedding 与输出词表，联合学习交错图文 ID，另换回图像的条件表示；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 的离散协议和联合训练](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享离散编码协议)与 [Ch24 的生成职责](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已分别承载此差异；不重收七月 tokenizer |
| [Conditional Diffusion Distillation v1](https://arxiv.org/html/2310.01407v1) | 2023-10-03 | 让条件适配和少步一致性共同进入同一阶段；更少步数仍不能替代条件保真和全费验收；2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的超分有限对照，未证等墙钟或任意任务的采样优越性 |
| [LEGO-Prover v1](https://arxiv.org/html/2310.00656v1) | 2023-10-03 | 从固定参考库转为消费可形式检查的派生引理，新增库与搜索要分别核对；2+2+2=6 | 标准完成 | 仅报告：特定 Isabelle、可重复尝试、库和探索器联合消融，不作一般 Agent 技能自动晋升依据 |
| [Motif v1](https://arxiv.org/html/2310.00166v1) | 2023-10-03 | 用语言模型的事件偏好训练探索奖励，奖励相加会改变行为分布，必须验真正任务结果；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-RLHF` 的设计反例，不把游戏内代理分数外推成语言模型偏好或现实控制保证 |
| [Corex v1](https://arxiv.org/html/2310.00280v1) | 2023-10-03 | 对独立生成的理由和答案择优而不只投票，保留相对固定抽样的任务反退与 token 计量；2+2+2=6 | 标准完成 | 仅报告：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md#扩展-agent-数量之前先测量-coordination-tax)已有同候选池、judge 与预算分责；局部一致性打分不是外验。 |
| [CLIPSelf v1：区域监督对照](https://arxiv.org/html/2310.01403v1) | 2023-10-03 | 固定学生输入分辨率后分辨图级和区域监督差额，另验候选框带来的前景／背景取舍；2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)已有全局表示与稠密消费者分责；不重计较早仓树里的训练配方。 |
| [GPT-Driver v1](https://arxiv.org/html/2310.01415v1) | 2023-10-03 | 把上游结构化观测接到语言轨迹提案，却在距离与碰撞代理上得到不同对比方向；2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环主干)已有提案与实际执行分责，不从离线回放新增实际控制保证。 |
| [DriveGPT4 v1](https://arxiv.org/html/2310.01412v1) | 2023-10-03 | 同一模型的解释和低层信号预测分别验证，历史信号作为输入会显著改变量出的预测能力；2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环主干)已区分可见状态、动作提案和验证，保 BDD-X 的开放环路反例。 |
| [LLM-KICK v1](https://arxiv.org/html/2310.01382v1) | 2023-10-03 | 在同底模分开闭卷、给相关证据和指令交付，说明压缩后的掉分不能仅由 PPL 或单一答案任务归纳；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化发布必须按语言与任务切片)按实际功能做压缩回归，不能用 PPL 或单一量尺放行。 |
| [GenSim v1](https://arxiv.org/html/2310.01361v1) | 2023-10-03 | 用可执行的仿真任务扩大示教的任务支持，而非仅扰动场景，再分验仿真任务质量与实机适配；2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#sim-to-real-不只是视觉-domain-gap)已有仿真与实机分责；小样本、任务量混杂不支持把此自动生成流程设成默认。 |
| [PB-LLM v1](https://arxiv.org/html/2310.00034v1) | 2023-10-03 | 把敏感权重和二值主体的精度、布局及付费分开；同一名义位宽不保证同质量或实测加速；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 粒度、校准与元数据](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算) |
| [LoRA ensembles v1](https://arxiv.org/html/2310.00035v1) | 2023-10-03 | 共享底座、聚合独立适配后的任务分布；驻留副本、前向分叉和校准是不同账；2+1+2=5 | 标准完成 | 仅报告：Ch30 共享权重与共享执行已区分，有限闭集不设置信阈值 |
| [Daemon v1](https://arxiv.org/html/2310.01041v1) | 2023-10-03 | 序列量尺进入分布期望，用有限候选近似消费；不将分布匹配当逐条达标；2+2+2=6 | 标准完成 | 仅报告：Ch20 的受限候选重采样案例 |
| [Muffin / UniMM-Chat v1](https://arxiv.org/html/2310.00653v1) | 2023-10-03 | 将同图不同源的标注合并再转多轮指令，区别于把独立实例混训；双量尺受益不同；2+2+2=6 | 标准完成 | 仅报告：Ch27 采集、标注与转换分责；不将同图合并设为默认 |
| [LURE v1](https://arxiv.org/html/2310.00754v1) | 2023-10-03 | 有图后置修订与给原模型追加训练数据分开比较；对象幻觉与真实信息遗漏分开验；2+2+2=6 | 标准完成 | 仅报告：Ch66 判分和视觉证据分验，无净质量或成本保证 |
| [D²Controller v1](https://arxiv.org/html/2310.00385v1) | 2023-10-03 | 在训练侧选择每类示例数量，并给出同一模型同一任务随 shot 不单调的反例；2+1+2=5 | 标准完成 | 仅报告：Ch8 示例与临时关联的局部分类工况 |
| [Resolving Knowledge Conflicts v1](https://arxiv.org/html/2310.00935v1) | 2023-10-03 | 受控冲突集把检出、位置和分别回答拆开；高 precision 不能证明判无冲突可信；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 保留竞争主张](../../../../books/part-07-agent/76-rag.md#冲突先保留竞争主张再决定仲裁与融合) |
| [PIT v1](https://arxiv.org/pdf/2310.00898v1) | 2023-10-03 | 优化给参考回答之后的改进目标，而不是单次生成奖励；评价分歧直接限制提升结论；2+2+2=6 | 标准完成 | 仅报告：Ch31 已分开监督对象和参考，不设迭代默认 |
| [EvALign-ICL v1](https://arxiv.org/pdf/2310.00647v1) | 2023-10-03 | 同视觉语言模型把字幕幻觉、解释与拒答分验；更多示例可能提任务分却加重幻觉；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 幻觉量尺与替代解释](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#幻觉指标改善前先排除-decoding-与输出分布的等价替代解释) |
| [ZeroI2V v1](https://arxiv.org/pdf/2310.01324v1) | 2023-10-03 | 同帧/跨帧读权限可分给既有 heads，线性适配另可合并；同 FLOPs 不等同实际时钟；2+2+2=6 | 标准完成 | 仅报告：Ch23 的适配与读权限；无通用视频执行方案 |
| [DITO v1](https://arxiv.org/html/2310.00161v1) | 2023-10-03 | 图文预训练时对齐检测的区域读出和尺度；窗口过细反而下降，不等 CLIPSelf 区域蒸馏；2+2+2=6 | 标准完成 | 仅报告：Ch23 稠密监督下的有限检测对照 |
| [Representation Engineering v1：只取防御监测](https://arxiv.org/html/2310.01405v1#S4.SS3.SSS2) | 2023-10-03 | 可用内部读数提示进一步检查，但提示人口的分类与预测输出事实是两个任务；2+1+2=5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 可读出与因果证据](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)；不研究干预或绕过 |
| [InstructCV v1](https://arxiv.org/html/2310.00390v1) | 2023-10-03 | 把视觉任务结果编码成统一图像接口，逐条比较固定/改写训练对同义指令的影响，保留模板退步；2+2+2=6 | 标准完成 | 仅报告：Ch24 条件接口；仍须独立验证原任务语义和多次采样成本 |
| [Pink v1](https://arxiv.org/html/2310.00582v1) | 2023-10-03 | 把指称位置和关系、粗空间、计数等任务分别组织，清楚显示同一数据改动可能帮助局部问答而削弱参考框；2+2+2=6 | 标准完成 | 仅报告：Ch23 全局/局部消费者与训练数据边界，不改默认组合 |
| [Win-Win v1](https://arxiv.org/html/2310.00632v1) | 2023-10-03 | 训练减少空间 token，但保留相离窗口的交互；相近 token 下有窗口策略反例，不是缩放输入的同义词；2+2+2=6 | 标准完成 | 仅报告：Ch23 的全局读出与局部消费；不授通用 token 比例 |
| [UniAudio v1](https://arxiv.org/pdf/2310.00704v1) | 2023-10-03 | 把长程帧级条件与帧内声学码自回归划开；同质量或同码层下的资源反侧不能混作普遍便宜；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的三层音频时钟](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#音频把时间推进帧内细化和播放提交分成三层) |
| [LatentDiffuser v1](https://arxiv.org/html/2310.00311v1) | 2023-10-03 | 压缩动作分支与生成 latent 规划联合学习，改变搜索成本，但低维提案不等低风险可执行动作；2+2+2=6 | 标准完成 | 仅报告：Ch26 [动作表示](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-representation)的仿真限定对照；不承诺真实控制 |
| [Instruction-tuning behavior shift v1](https://arxiv.org/html/2310.00492v1) | 2023-10-03 | 同家族模型的指令词归因和解释出的 FFN 概念只是局部诊断，区分跟随行为、归因量和持久知识；2+1+2=5 | 标准完成 | 仅报告：Ch5 已分证据水平；不追加特定归因方法或知识类别阈值 |

## 4. 证据与知识整合

### [DALL·E 3 system card](https://openai.com/index/dall-e-3-system-card/)

原件为 OpenAI 10-03 的[同日系统卡 PDF](https://cdn.openai.com/papers/DALL_E_3_System_Card.pdf)。按安全约束深读相关范围：§1/§1.1 区分训练数据过滤与产品防护，说明 ChatGPT 会先生成送往图像模型的请求；作者称过宽筛选影响人群在训练样本中的保留，收窄到更具体的类别可在两项要求之间调整。§2.2 分开评估提示扩展和图像输出；§2.3 说明评估入口不共享完全相同的防护、探查不完备。§2.4.5 承认对不充分指定的提示增补细节可能改善局部表征，同时展示过度增补改变原始含义的反例；它评估的是生成结果，不是用户如何使用图像。原件支持阶段/入口分责及其副作用，未提供各环节独立净收益、统一阈值、跨入口保证或公开生产成本。不复述样例或规避方法，不把安全准备卡当发布许可证。

与 [Ch72 输入边界](../../../../books/part-06-ai-infrastructure/72-security.md#图文输入的控制通道与联合语义) 对照：正文已要求保存原请求、改写及目标模型版本，分别验证合法语义和输出，不从输入变换推导模型自身已经安全；这正承接本卡可支持的系统命题。把本卡保留为有日期的原始案例，不把限于该产品与测试设置的信号扩大为 Books 新规则。

### [Open X-Embodiment 与 RT-X：数据和 checkpoint 发布](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types/)

采用 10-03 作者公告的 Dataset、RT-X、Emergent skills 与发布段。公告明确开放的是 Open X-Embodiment 数据与 RT-1-X checkpoint，没有把 RT-2-X 权重列为已开放。RT-1-X 的同日结论限于五个合作实验室的试验及原各自任务模型基线，作者报告平均成功率约 63% 对 41%；不能由平均差额断言五处均改善。RT-2-X 则是另一比较：Google 的一类机器人、针对原 RT-2 数据未见但其他数据源存在的对象与技能，以原 RT-2 对照；不和 RT-1-X 的评估混作覆盖面，也不据此认定策略可直接用于从未参与训练的新本体。同日公告未完整披露 rollout 数、抽样、训练预算、硬件、精度、批量、并发或 SLO（Not Disclosed）；非文本场景的 token 输入输出长度不适用，未下载/运行 checkpoint。

后来出现的 [arXiv v1 §IV-C、§V-A 与 Tables I–II](https://arxiv.org/html/2310.08864v1#S4.SS3) 只作同家族证据边界交叉检查，不将论文视为 10-03 已公开：实验混合实际用的是 9 种本体，不等于 22 种总目录；小数据场景对原方法为五中四胜，较大单本体数据场景 RT-1-X 对单本体 RT-1 有反退，且 RT-2-X 的新技能收益不在原 RT-2 泛化测试中复现。不同架构和混合数据不识别一个通用模型容量阈值。Ch26 [多来源数据](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#数据演进从专用演示到多来源对齐) 已将任务广度、每任务样本密度与本体来源拆开，要求在目标本体做每任务/真实闭环对照、缺少支持时保留原有密集示教；本窗原公告的受限结论已获承载，不改书稿。

### [P3O v1](https://arxiv.org/html/2310.00212v1)

精确 v1 §3.1、§4.1–4.4、附录 B.3：将完整回答视为一次动作，从同一旧策略为同一提示采样两条回答；§4.1 的式 (5–6) 对交换两条响应的更新取对称平均，使奖励只以分差出现。§4.2 的 joint 形式以分差乘两条整序列新旧比率之积作 stop-gradient 权重；min surrogate 比较原对数概率差和以旧对数概率差为中心的裁剪版本。separate 形式对当前比率项分别裁剪，和 joint 不是同一个式子。§4.4 定义的等价是共享同提示的加性项；固定样本下该项在分差中消去。它不允许对各回答分别加项、不保证对任意重标定不变，也不能由 bandit 结果推出多步 MDP 的优势估计、策略单调改善或边界保证。PPO 的不变性反例限定在论文描述的同 critic 初始化等条件，不能推广到任何消除公共偏移的 PPO 实现。

§5/Figs. 2–4、Appendix C.1–C.3：TL;DR 以 6B SFT 为起点；HH 对照使用 1B/6B Pythia SFT，比较 PPO、在线 DPO 等。前沿的 reward 由所用代理打分，另用 GPT-4 对选择出的 HH checkpoints 做成对评价，不是假设已拿到同分布真人偏好。C.1 对 PPO 加倍 batch 使回答数相等，但 P3O/在线 DPO 看到的提示数为其一半，不是等样本组成或等墙钟。C.2 局部联合裁剪消融支持较早的代理 reward–KL 取舍改善，也报告稍低的最终代理 reward。未比较全训练费用、未复现；公开证据不支持绝对吞吐或泛化，额外 rollout、奖励求值和序列比率方差仍是代价。

日期见 [精确日期核验](../_sources/daily-20231004/DISCOVERY.md#当日-arxiv-公告与主题切片)：10-03 arXiv 公告有可复算上下界，FMDM 和 ICLR 的同题稿公开均更晚。Books 不重复 Ch34 离线目标的差分推导或 Ch33 的组内 baseline；Ch32 新段只补在线成对的权重和裁剪作用对象，保留普通 PPO 与逐步估值的可用边界。

### [GrowLength v1](https://arxiv.org/html/2310.00576v1)

§3.1–3.2 的阶段方案先在较短定长窗口训练，再换更长窗口；并非新的注意力算子。Tables 1–2 的受限微测为单张 A100-80G、每批固定 16,384 token；128 与 16,384 是序列长度，不是输出长度，不能把每步差额外推整训，也不引用 Table 2 与其 GB 原值不一致的百分比行。§4.1 / Fig. 2 的主要对照以 Pythia 配置 160M、同总 0.36B token，比较固定 128、固定 1,024 与短到长，所见是比固定 1,024 的用时短、比固定 128 的报告 loss 低；§4.2–4.3 另做等时间，不把更多 tokens 当等量。§4.4 的文字把 GrowLength-1 同时称为 matched 和更多 token，故不采用该段精确预算归因；§4.5 启发式比例及大跨度 loss 反跳也不单独识别顺序收益。未把单卡配置套到未披露的其他训练配置（Not Disclosed）；没有长程行为的充分对照或训练复现。

Ch28 的 [长度课程与训练计量](../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量) 已把同 token、每样本长度、token 暴露、loss 归一及硬件/长程能力分开；保留原长度作为基线。论文可作早期小模型案例，未新增跨模型最优切换规则。

### [FELM v1](https://arxiv.org/html/2310.00741v1)

深读 §3–4 / Tables 2、4、§5 与 [v2 对应表](https://arxiv.org/html/2310.00741v2#S4.T4) 的已知纠错：v1 §3 正文写 817 个回答、3,948 个片段，同版 Table 2 却写 847、4,425；v2 仍保留这组冲突，不能自行选定总体分母。所有 responses 来自 ChatGPT，两名专家标注并复议；OpenAI 0314 GPT-4、0301 ChatGPT 与 Vicuna-33B-v1.3 是检测器，不是多种生成源。应分别比较原片段、额外拆出的 atomic claims、整响应聚合；参考 Link 与 Doc 使用标注给的参考地址，后者在这些页面取 BM25 片段，并不测开放互联网中发现正确来源的能力。数学/推理缺相应引用、且不采用原子 claim 方法，相应 aggregate 以 vanilla/segment 回退，不可把总分变化全归检索。用 v1 Table 4 的一个窄对比，GPT-4 的 All segment 在固定 segment 判别下 Doc F1 高于 vanilla（48.3 vs 35.4），其 Doc claim 列 F1 反低于 Doc segment（46.0 vs 48.3）；不采用 v2 更正过的 Vicuna 数项，不将表文分母冲突解释成版本差异。批量、并发、测时 SLO 非此评价目标；设备、精度和端到端检索用时 Not Disclosed。

早期数据卡已说明细粒度标注与参考链接，不把它们当作 10-03 新制品。这个窗口采用的是论文 v1 的检测器比较，见 [早期制品界限](../_sources/daily-20231004/DISCOVERY.md#当日-arxiv-公告与主题切片)；没有把给定参考效果写成开放检索或事实保证。仅报告受限对照，不把特定 detector 的局部排序升为 Books 规则。

### [MEET v1](https://arxiv.org/pdf/2310.00819v1)

确版 PDF §3.2–3.3、§4.1–4.6、Tables 4–5 和 Appendix D：第一阶段固定 GPT-Neo 1.3B，只用各自响应拟合正/负条件的 soft prompt 或 LoRA 参数；第二阶段按两路条件联合拟合，基座可更新，不是端到端只有 adapter 训练。作者只在推理用优选一侧，不能把架构能表达多条件当论文实测任意可切换、多目标保证。HH-RLHF / OpenAI Summary 表 5 的两阶段对照比只做任一步好，但比较以 DeBERTa 代理为主，不能消去附加阶段的总计算；表 4 在 HH 上的 soft-prompt vs DPO，DeBERTa 和 GPT-4 的方向不同，而 GPT-4 只有 128 个比较，文末明确无人工评价。较长 soft prompt 在 HH 有反退，采样温度和任务偏好的回答长度也是反侧。机制是所测条件学习与拟合次序的工程例子，未独立覆盖大模型、多偏好切换或成本/能力边界，故暂不扩写 Books。

### [RA-DIT v1](https://arxiv.org/html/2310.01352v1)

§2.1–2.4、§5.1–5.2 和附录 B。最简单的外挂检索能保原模型与索引，却不能保证 reader 会用片段，或语义相似的片段对该 reader 的答案真有帮助。RA-IT 用检到的单段构建独立样本，只在输出位置计训练损失，改变生成器怎样使用含干扰的证据；部分任务仍用给定上下文。另一路不以“当前微调出的 reader”滚动更新检索标签：用起始 Llama 65B 和 Dragon+ 为离线候选计算已知目标答案的条件得分，固定其候选与软标签，只更新 query encoder，保留 doc encoder 及数据库 embedding。线上按检索结果为不同片段分别求值再合并，不把答案当成在线检索输入，也不把训练标签当事实支持或用户授权。

同一 65B / Dragon+ 家族的五样例开发集消融把只调 LM、只调 retriever 和两者一起区分；组合均值改善，但有单项退步，继续交替一两轮未看到额外收益。双塔一起更新的反侧限于作者受测配置，不能由结果推断所有语料的文档编码器都应冻结。召回遗漏、teacher 偏好与端到端运行预算仍须独立验，离线造标签和在线多段计算都付费；不引用异配置摘要涨幅或推断服务时延。已有 Ch76 正文分别解释了固定 reader 的离线效用蒸馏、原索引兼容及 reader 对支持/干扰/缺证的训练，确版适配次序和受限对照留在日报，不重复写书。日期和早稿核验见[发现记录](../_sources/daily-20231004/DISCOVERY.md#ra-dit-的日期与去重核验)。

### [SparseMixer v1](https://arxiv.org/html/2310.00811v1)

精确 v1 §3.1–3.5、§4／表 1–3、附录 A–B。训练时每次只采样并执行一个专家。固定这一次采样结果做普通反传时，已选专家的加权输出仍有反传路径，缺的是抽样概率对期望损失的另一项；用所有候选的真实专家输出直接估这一项会破坏稀疏执行。作者沿零输出到当前所选专家输出的路径，把损失差用当前单个样本的一阶或中点近似。命中最大概率时用全输出的一阶项，其余用中点，缓和训练向量比例与推理 argmax 的差异。应用到 Switch 的分支还更换了采样入口（有 margin mask）并加入可学习缩放，不能把整组收益归给中点，也不声称无偏或任意 Top-k 等价。

§4.3 在 WMT’14 En–De 对照欧拉和中点（均去掉可学习缩放比较），§4.1 则另有 ELECTRA-base/GLUE。与 Switch 比训练损失在部分配置以较少更新达到同值，但专家数变多时翻译 BLEU 仍可低于 dense，全用中点的两专家配置也有不稳定反例（图 5）。表 3 只报告取整到两位小数的平均秒／更新，不能当现代多机通信、固定下游质量或生产吞吐。Ch21 已分开任务梯度、离散选择与负载代理；它的未选专家 EMA／精确边际等是不同近似路线。这个 Top-1 数值方案作为确版历史案例留报告，不为同一抽象重复扩章。

日期与去重见[确版原件记录](../_sources/daily-20231004/DISCOVERY.md#sparsemixer-确版与较早线索)。窗口指 arXiv v1 的公开正文；更早的代码提交时钟不证明同日在公开发行完整实验，保留为具名来源限制。

### [BTR: Binary Token Representations for Efficient Retrieval Augmented Language Models v1](https://arxiv.org/pdf/2310.01329v1)

确版 v1 §3.1–3.3、图2：FiD/Atlas reader 的前几层将 passage 与 query 独立编码，段侧产物经过校准的符号化并保留尺度信息，离线按段保存。查询时查出实际检索到的段，把表示恢复到浮点范围，与本次 query 拼接后进入共享的高层计算，因此不等 decoder KV 命中、检索向量命中或回答复用。预计算省段侧重算，二值化降低存储量但本身未使对照的 reader 测量更快；在线相似 token 合并另降低后段成本，却不适用于要求原位置输出的 BERT 抽取读者。蒸馏与表示恢复是训练用来补偿质量损失，不是无损逆变换。

v1 §4.2–4.4、表1–3：2018 Wikipedia 固定段库，Atlas 同系多任务，A100 上每任务抽 100 条测试查询计 reader QPS，保留非零质量回退。NQ 拆件表无二值分支质量稍好、存储明显变大，去掉在线合并才使 reader QPS 下降；不把“压得更小”归为“服务更快”。建库刷新不计入该读者比较；冷读、推理批量／并发与服务 SLO 未披露，不外推到现代 decoder-only 栈；不引用 headline 倍率、不声称运行代码。Ch76 已说明只有不依赖当前查询的中间表示可预计算，变更表示精度、版本或消费方仍需重新验收；此处保留对照，不为特定旧 reader 另加书稿分支。

### [Merge, Then Compress: Demystify Efficient SMoE with Hints from Its Routing Policy](https://arxiv.org/html/2310.01334v1)

精确 v1 §3.1–3.2、算法1：两层 FFN 先成对重排中间坐标，不改变单个专家的函数；再以校准样本上 router 的 logits 相似度分组，用激活频率融合参数。置换等价不证明非线性专家平均后仍保原函数，频率也不保证冷门能力。Switch 的表6–8区分对齐、合并及低秩加结构稀疏的后压缩；设置还含微调和蒸馏，跳过敏感首层。fairseq-moe-15b 零样本对照的任务有退步，不能外推到免训保质。

因 Ch21 原先只说明合并不保证 runtime 少算，缺少原路由 ID 对共享权重的机制，定点扩读附录 A1.2 和 A3。作者把组内原 ID 都指向同一代表专家，router 分类空间仍在；Switch / SQuAD 的 BF16 计时中，合并前后延迟接近。压缩物理权重、裁剪 router 与减少派发调用是不同决策，不能由其中一项批准另两项。Ch21 补这一分界，保留长尾、任务回归和原路由退路；不外推生产吞吐。日期与早稿见[发现记录](../_sources/daily-20231004/DISCOVERY.md#m-smoe-确版与归属)。

### [UltraFeedback v1](https://arxiv.org/html/2310.01377v1)

确版 §3.2、§3.4、§4.1 表 2：同一提示的四条回答由 GPT-4 一起作四维打分，再取均分；独立整体评分则逐条生成批评并给整体分。作者在同为 LLaMA2-13B、使用相同混训来源的奖励模型之间比较人类偏好对的预测；WebGPT 上四维方案的差距较大，其余三个语料两者相近。该对照比较的是整套标签流程：评分粒度、模型同时看到的回答数量均有变化，不能只归因于四维规则。WebGPT 没直接参与训练，也不能外推至所有语料的无污染；附录 B 的 13-gram 核查仅覆盖 AlpacaEval、Evol-Instruct 和 UltraChat。所测为奖励模型的成对偏好预测，不是产品效果或 PPO 提升。

日期及[早期作者制品](../_sources/daily-20231004/DISCOVERY.md#ultrafeedback-确版与作者制品)只支持本窗计论文新增对照，不重复纳入 09-26 已公开的多维评分、批注、权重或混训。后续作者更正了公开制品的 `overall_score` 误读；没有 v1 表 2 用更正数据重跑的证据，不把勘误写成重测结果。仅报告，不改 Books。

### [DataInf v1](https://arxiv.org/html/2310.00902v1)

[v1 §§2–4，Figure 1、Figure 2、Table 2](https://arxiv.org/html/2310.00902v1#S3)：只对可更新的 LoRA 参数估计训练点加权后的局部 loss 响应，以逐样本梯度外积作曲率近似。将阻尼后平均矩阵的逆换成各样本阻尼逆的平均，避免物化完整 Hessian，但两者一般不相等，受参数维度、阻尼与样本梯度分布限制。固定 RoBERTa-large、二元 GLUE、20% 随机翻标的比较中，MRPC rank 1 的近似分数与论文 Exact 的 Pearson 分别为 0.64（DataInf）、0.50（去曲率）和 0.45（十步 LiSSA）；相关性不是逐样本排名无误。另组 QQP rank 4、单 A40 的 4,500 个分数求解分别为 13、70 和 11,279 秒（DataInf、LiSSA、Exact）；最快的去曲率另有质量退步。这是归因计算时钟，不是整次微调、全部数据诊断或线上时延。Llama-2-13B-chat / Stable Diffusion v1.5 的同类样本检索用类别作伪标签，不是删样本重训后的行为真值；生产精度、服务负载与端到端成本无证据。Ch27 已区分 checkpoint、目标梯度、逆曲率和匹配重训，保留本结果作受限近似案例，不用它宣布删除样本或行使归责。

### [BooookScore v1](https://arxiv.org/html/2310.00785v1)

[v1 §§3–6、Table 2 与附录 Table 4](https://arxiv.org/html/2310.00785v1#S5)：以人工标注的八种连贯性问题约束逐句 GPT-4 判分，分数表示无所定义错误的句子比例，不核事实是否来自原书，也不衡量读者需要的全部细节。2,048 token 块同模型比较中，GPT-4 分层／滚动为 89.1／82.5；Claude 2 在 88,000 token 块的同模型比较为 90.3／90.9，不能写成永远分层更好。§5 有一句将一般方向写反，此处只采表与对应例外。另用 4 人看 100 对 GPT-4 摘要：滚动在细节维度更常获选（83% 对 11%），和总偏好不是一回事。不同模型提示、温度和成功产出存在差异，不作等预算模型排名；逐句评估本身另付调用成本。Ch66 已要求把代理、独立人类评价和放行阈值分开；不以此分数决定生产摘要或绝对事实忠实。

### [LLM-PFC v1](https://arxiv.org/html/2310.00194v1)

v1 §§2–4 与附录 Table 4：把提议、冲突监控、状态预测和重选拆分为多次 GPT-4 调用，Valuepath 用树搜索，Steppath 不用，不能把全部收益归搜索。三盘 Hanoi 中撤掉 Monitor 的成功率 .74→.27、非法动作比例 0→.31；四盘外推是一次运行。直接 GPT-4／ICL 没有配平总调用量；监控仍是模型，不能认证现实动作合法。[微软 9 月题录](https://www.microsoft.com/en-us/research/publication/a-prefrontal-cortex-inspired-architecture-for-planning-in-large-language-models/)链接同一 arXiv，不是更早独立全文。仅报告该定点消融。

### [ICL Repetitions v1](https://arxiv.org/html/2310.00297v1)

v1 §§3–4、Table 1：将示范中的正确选项移位时同时交换选项内容，示范仍正确，测试端按正确选项槽分报。五份示范全偏向 D 时，A/B/C 的均分为 58.05，普通五份示范为 64.37。D 槽改善是同一实验的另一切片，不是总准确率上涨，也不识别 ICL 唯一内部机制。早期建仓只含标题；[公开实验代码推送](https://data.gharchive.org/2023-10-02-16.json.gz) `32252823005` 是北京 10-03 零点后，与论文同窗，不替其正文。Ch66 已要求固定候选、评价口径再看逐题得失，不新增位置偏差常数。

### [Inference-time Dynamic Prompting v1](https://arxiv.org/pdf/2310.00867v1)

v1 §§3.2–3.3 Tables 2–3 在注意力中比较请求对两套已训练软提示的响应，按选中项约束后续读出。3-bit GPTQ Llama-7B 的九个所测任务均分从 57.55 到 58.79；50% 无结构稀疏 OPT 的 IDP 与单提示却都是 52.18。软提示学习、比较与遮罩仍付费，实验不支持省掉备选计算、端到端净省或全局保存全部知识。局部准确率只说明该任务和配置，将其保留为报告对照。

### [SEED-LLaMA v1](https://arxiv.org/html/2310.01218v1)

[七月 v1 §2–3](https://arxiv.org/html/2307.08041v1#S3)已有因果视觉码、离散码本，以及固定 OPT-2.7B 主干加 LoRA 的图到文／文到图。十月 v1 §§3.1.2、3.2、4.3 把文字与视觉码放进同一交错序列和预测接口，扩大 embedding 及输出头，再分阶段从 LoRA 过渡到固定 embedding、更新其余主干；生成仍需通过图像条件表示交给 unCLIP-SD，并非从 ID 精确还原像素。COCO 表 4 在 LoRA 后继续更新的两个报告指标为 CIDEr 124.5→125.0、CLIP 相似度 68.87→69.07；这是附加训练后的变化，不是与额外训练等预算的 LoRA 对照，也无法归因于整个 codec 的改变。离线编码、扩词表、后续训练及生成端另付费；两版基座、数据与训练条件不同，不能从跨稿数值推出某个变化单独有效。同期 CV 榜与 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2310.01218)限定到北京 10-03，只计新增训练与条件读出。Ch23 已将离散表示与联合训练分成两选项，Ch24 负责条件生成，均不再加平行定义。

### [Conditional Diffusion Distillation v1](https://arxiv.org/html/2310.01407v1)

确版算法 1 同步优化跨时点的噪声预测一致性和条件数据的信号误差，用 EMA 目标支路训练，不是直接把两次推理合并。§4 表 1 在真实退化的模拟超分基准中，同 1.22B、4 步的简单 LDM-SR 和本方法的 FID/LPIPS 为 30.99/.3070 对 19.64/.2656，但同表 200 步 LDM-SR 的 18.63/.2551 更好；364M 只训练 adapter 的 4 步分支也退为 25.21/.2941。表文有冲突，只采用表内各工作点。采样步数不是等墙钟；教师初始化、条件网络、重训和目标数据各自付费。Ch24 的推理步数、每步内容约束与生成验收已分账，不采个例配方。[日期和作者入口](../_sources/daily-20231004/DISCOVERY.md#确版数据与早稿的第二轮核对)。

### [LEGO-Prover v1](https://arxiv.org/html/2310.00656v1)

§§3–4 将模型提出的引理交给 Isabelle 验证后作为后续检索材料，库中证明有效与能改善另一题的成功率不同。确版表 1 的 50 次比较在 miniF2F-valid 为 47.1→50.4%，没有该组 test 数值；它同时移除库与扩展器，不能隔离两者，也不能和 100 次、另外有人写非形式证明的合并结果互换。外部验证器、候选生成、索引、失败重试都要算进去，重复面向同一验证题集的库扩展不代未见任务回归。沿用 Books 的工具执行、复用与验证分责；不以此推广无形式验证器的工具成功。[日期与版本](../_sources/daily-20231004/DISCOVERY.md#确版数据与早稿的第二轮核对)。

### [Motif v1](https://arxiv.org/html/2310.00166v1)

§§3–4 先让 Llama 2 判断已有事件描述的成对偏好，训练奖励模型，再用环境交互训练另一个策略。语言模型不直接控制环境；只用该奖励会改变探索，加入原任务奖励也可能形成满足代理规则但不满足人类目标的行为。Figure 3 到达第二层的任务较快学会，后段表现却低于 RND；更稀疏任务的正例不能抵销这一反侧，成功标签也需要独立核真实状态。标注、奖励模型及交互总预算并未由步数配平。Ch31 的代理奖励、独立目标和行为回归仍为正确分责，只留这项游戏对照，不复述可类推出的规避做法。[确版日期与作者仓边界](../_sources/daily-20231004/DISCOVERY.md#确版数据与早稿的第二轮核对)。

### [Corex v1](https://arxiv.org/html/2310.00280v1)

§3.3 的 Retrieve 是对候选推理链/答案配对做一致性选择，并非查外部知识源；选择不能超出候选池，也不等可执行或事实验证。Table 5 的 GPT-3.5-Turbo 上，Retrieve 对 CoT-SC(10) 的 FinQA 为 55.4 对 52.7，ConvFinQA 为 57.7 对 57.2；另在同用 GPT-3.5-Turbo-16k 的附表 6，TAT-QA 为 73.7 对 76.6，虽三任务平均改善仍有反例。§5.3 Fig. 10 的 AddSub 横轴是输入输出 token、点大小是平均调用，并非相同调用数、墙钟或付费成本，不能拿另一组任务的准确率除这条成本曲线。只保留候选池、选取权与实际费用分责。

### [CLIPSelf v1：区域监督对照](https://arxiv.org/html/2310.01403v1)

§§3.2、4.1–4.2 和 Tables 1–2：以裁剪区域在冻结教师中所得表示监督学生在整图内读相应区域。固定学生 1024×1024 输入后，图级 COCO Caption 对照的框 Top-1 mAcc 为 52.1%，区域蒸馏为 72.1%；监督形式与内容一起变，不是只换一个 loss 的因果隔离。候选框又把同项推到 74.0%，却把 stuff mask Top-1 从 46.8% 降到 36.8%，不能同一训练布局兼顾所有稠密读出。较早仓树的 README、脚本、权重链接及 F-ViT 的下游检测表不能替代这组成对区域分类/背景反例；[当窗公开推送与确版](../_sources/daily-20231004/DISCOVERY.md#主榜回放旁路与早稿差额) 也只作同族证据。本日仅收论文这组受限结果，不重收制品或声称训练配方首次公开。

### [GPT-Driver v1](https://arxiv.org/html/2310.01415v1)

§§3.2、4.1–4.3、4.6 与 Table 1。模型消费上游检测/预测而输出坐标轨迹提案；切到数据集的完美感知是换输入资格，不是模型自身更准确。使用 UniAD 上游输出时，对照 UniAD 的平均轨迹距离 1.03→0.48 m，而离线碰撞比例 0.31%→0.35% 反向；两种量尺不可相互替代。v1 明确没有取得调用时延，nuScenes 离线对照不认证闭环、实车安全和控制周期；生成的自然语言解释也不作独立验证。

### [DriveGPT4 v1](https://arxiv.org/html/2310.01412v1)

§§4.1、5.1–5.4、Tables 3、5–6。BDD-X 比较单帧向前的开放环路预测，不是 GPT-Driver 的轨迹量尺。相对 ADAPT-32，转角 RMSE 5.87→4.57 度，但 1 度内比例 91.06→84.47；拿掉历史控制输入后，速度 RMSE 1.09→2.84 m/s，而拿掉生成式问答训练的一个分支也并非所有数值变差。解说的文本代理、标签过滤后的控制误差和闭环安全分开验；不能把跨数据集的文字示例称为跨域控制，更不以历史控制可读为部署中当然成立。

### [LLM-KICK v1](https://arxiv.org/html/2310.01382v1)

§§2、3.1–3.3、Figs. 2、4–6。把固定 Vicuna 的事实 QA 从闭卷切到给外部文档条件，测试的是现有证据可否被使用；§3.2 观察到 13B 的部分非结构化稀疏/4-bit 工作点仍匹配 dense，而 N:M 切片未找到匹配品。较低 PPL 与闭卷任务可分离，提供文段也不是权重知识未受损的证据；摘要与指令对话另用 GPT-4 裁判和不同参考，不能与闭卷精确匹配合为统一分数。只用作压缩后逐功能回归的证据，不选全局稀疏阈值或推断净加速。

### [GenSim v1](https://arxiv.org/html/2310.01361v1)

§§2.1–2.3、3.2–3.4、Table 1。可执行任务和仿真专家轨迹扩的是任务维度，任务可运行不保证语言描述、奖励与目标真正对齐。XArm-7 的九个任务每项十次，具体实机适配后原表报 CLIPort 预训练 43.3%、GenSim 50/70 个任务 53.3%/68.8%；68.8% 是原表列值，不作从九行计数精确复算的值。未适配为 0，且 `pack-spheres` 从 CLIPort 7/10 到 50-task 4/10、70-task 7/10。任务量/组成不同，不能把总差归给 LLM 教师，不授无需实机数据或任意长程任务保证；生成、验证、仿真训练与实机微调都计费。[公开推送与仓树](../_sources/daily-20231004/DISCOVERY.md#主榜回放旁路与早稿差额)未见此实机表，不另计制品，只收这组确版论文证据。

### [PB-LLM v1](https://arxiv.org/html/2310.00034v1)

§§3.2–3.4、Tables 1–3：把多数权重放入二值支路，小部分敏感权重保较高精度并用位图指明归属。10% 保留用 8-bit 时给出约 2.7 bits/weight 的估算，不是 GPU 请求测量。OPT-1.3B C4 的 10% GPTQ-PB 同为后量化时，Hessian 选择的困惑度 165.6767，对 magnitude 895.0322，仍不可称相当于全精度；LLaMA-7B 七项常识任务同 10% 的 GPTQ-PB 为 36.5、PB-LLM QAT 为 60.6，FP 为 68.7。换量化与训练配方，不能只归给位宽；保留 mask、量化参数、校准/后训成本及实际算子。参照 [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算)，不授单一格式和净提速。

### [LoRA ensembles v1](https://arxiv.org/html/2310.00035v1)

§§3.1–3.4、4.1–4.2、Table 1：成员独立训练 LoRA，评估在给定闭集答案上归一后平均概率，不是平均适配器参数或权重合并。CQA 的 LoRA/末层 ensemble 报 accuracy 0.83/0.52，NLL 0.58/1.25，而 ECE 同为 0.06。低 ECE 不认证同样可靠的逐题概率；不能推广开放生成的拒答门槛。按 [Ch30](../../../../books/part-04-training-system/30-lora.md#多租户-fine-tuning从共享权重转向复用-backbone-执行) 的分责，只减去重复储存的底座；不同成员的执行仍付费，未核实推理融合、并发、显存或生产时钟。

### [Daemon v1](https://arxiv.org/html/2310.01041v1)

§§2.2–2.3、3.5–3.6、Table 4/Fig. 2：以若干可测统计量的目标期望约束分布，用有限候选重要性重采样近似，不是逐条达到硬阈值，也非重训练底座。移除短重复约束时 sr-4 0.42→3.57、div 92.2→86.8；固定提议温度、batch=1 的图 2 显示增候选付出时延，不能由多样性目标宣布更便宜或任意文本更真。对照 [Ch20](../../../../books/part-02-model/20-sampling.md#从候选集合到选择状态)，保留普通解码、独立验证及未达线时不交付。

### [Muffin / UniMM-Chat v1](https://arxiv.org/html/2310.00653v1)

§§3.1–3.3、4.1、5.4/Table 4：同一个 COCO 图像的不同标注合并后再用模型生成指令/对话；并非多个独立图像标注相加，也不是免预训练。Muffin 的原数据／不合并／合并三组，UniMM-Bench 为 72.5/70.7/72.6，LLaVA Test 为 36.6/65.6/78.6。只取这一同框架来源制备对照；标签种类、合成文本及分布会一起改变，评分也非逐图真值。按 [Ch27](../../../../books/part-04-training-system/27-data.md#collection-protocol-为什么先于-filtering-定义数据) 保存原图、各标签的来源、合成模型和采样成本，不以单表推定另一数据集有效。

### [LURE v1](https://arxiv.org/html/2310.00754v1)

§§3、4.1–4.2／Tables 1–3：把图像和原句交给训练后的视觉修订器。Table 3 同一组 MiniGPT-4 的原文本／额外数据直接微调／LURE 分别为 CHAIR-S 26.8/31.0/19.7，CHAIR-I 7.3/7.2/4.9；直接微调的两个分母方向不同。句级含幻觉和对象实例比例都不证明把所有真实对象保留，也只覆盖 COCO 的限定类别。数据制备、第二次视觉/文本推理、覆盖和人核都计；按 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#幻觉指标改善前先排除-decoding-与输出分布的等价替代解释) 保留独立视觉核验，不称修订必改善定位或关系。

### [D²Controller v1](https://arxiv.org/html/2310.00385v1)

§§2–5、Figs. 2–4：这里每类有 k 条，类别平衡。Cerebras-GPT 6.7B 在 MPQA 的 8、16、32-shot 对应 71.5/83.1/79.8；同组图中 SST-5 随加多示例可下降。作者用训练侧另取的标注例比较候选 k；选择和校验本身要反复运行，未证明线上逐请求省费。保留模型、任务、示例随机性和 token 上限单独验，不由分类分数推断 ICL 的唯一机制或添加示例的默认策略。

### [Resolving Knowledge Conflicts v1](https://arxiv.org/html/2310.00935v1)

§§3–5、Tables 1–3：在预先建立的参数侧回答与修改的外部材料之间，测检出、找具体句和按来源各给一条回答。Table 1 的 CoT 精度/召回 0.998/0.639，所提方法 0.893/0.728；Table 3 的两个答案均满足分别来源索引仍仅 0.569。多次模型调用和对照分解不是真实信息溯源；人不能以参数输出、构造标签或双答案自授事实权威。 [Ch76](../../../../books/part-07-agent/76-rag.md#冲突先保留竞争主张再决定仲裁与融合) 已要求保留候选主张与证据，证据不足不代外部核验。

### [PIT v1](https://arxiv.org/pdf/2310.00898v1)

§§3.1–3.3、4.4/Table 1、§4.5 和附录 F：从提示和待改进回答出发，训练条件式 revision，比较参考条件下的质量差，而不是把第二次生成视同由原提示再抽一次。Anthropic/HH-RLHF 的 PIT 相对 Self-Refine，按胜率减败率 GPT-4 给 −3.91 个百分点、DeBERTa +3.70、人评 +23.53，后二者不证明普遍获益，作者明确存在训练来源、长度和判分偏好等条件。额外训练/奖励模型、参考生成与重复解码皆付费；按 [Ch31](../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性) 保原回答及独立回退，不由代理批准自改进链。

### [EvALign-ICL v1](https://arxiv.org/pdf/2310.00647v1)

§§2.1–2.2、3.3、Fig. 2a／Table 3：COCO 字幕在四示例时可比零示例少对象幻觉，但多加示例后 CHAIR-S 上升，CIDEr 上涨也不能抵销这个问题。TDIUC 的 OFv2-9B 32-shot 后，再用 32-shot 问是否可答，整体 accuracy 46.63→47.86、abstention accuracy 79.13→77.49、F1 56.44→59.93；分母和拒答决策必须保留。额外多模态上下文和第二次请求都付费。只作 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#幻觉指标改善前先排除-decoding-与输出分布的等价替代解释) 的受限行为回归，不证明解释真实或能直接部署。

### [ZeroI2V v1](https://arxiv.org/pdf/2310.01324v1)

§§3.2–3.3、Fig. 2、Table 5：固定 q 的一部分 head 改读其它帧的 K/V，另把线性 adapter 折叠进原投影，前者不保留原函数，也不授未来帧在流式任务中可见。同一 V100-32G、8×3 views，ViT-B/16 两组均 422 GFLOPs，K400 81.0→83.0、SSv2 44.0→67.7，B1 时钟 28.72→28.89ms，吞吐用可容纳的最合适 batch 单测而非同一 B1。‘零成本’限参数/理论计算对照，不等零搬移、训练或任意任务 SLO。

### [DITO v1](https://arxiv.org/html/2310.00161v1)

§§3、4.2/Tables 4–6：区域级图文特征带检测消费端进入预训练；窗口视图另改变尺度，不能与 CLIPSelf 的教师/学生监督互换。ViT-L/16 的 LVIS rare box AP，baseline 36.2、DOP 38.5、SWL 40.3、两者 41.2；在窗口扫点中 4×4 为 40.3，8×8 为 35.2；去冻结支路亦退。比较同时依赖骨干、数据、区域汇聚、检测头和词表，不能由开放词表宣称开放域校准；增加预训练及检测适配付费，只保留局部读出反例。

### [Representation Engineering v1：只取防御监测](https://arxiv.org/html/2310.01405v1#S4.SS3.SSS2)

仅核 §§4.3.1–4.3.2 防御监测。作者报告其读出在明确要求诚实/不诚实的同分布留出样例区分超过 90%；换成长场景是示例非误报率评估，读数也会标到模型谈论虚假陈述而非实际发出虚假结论的文字。不能当模型意图、外部真值或发布许可，更不作自动封禁；需要独立行为/事实核验和误报、数据漂移及计算成本。 [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强) 写明探针证据分层；不研究或转述干预、绕过和攻击机制。

### [InstructCV v1](https://arxiv.org/html/2310.00390v1)

§§2.1–2.2、4.1–4.2、Fig.4、Table 3 和 [App. A.3](https://arxiv.org/pdf/2310.00390v1#page=15)：以任务指令和输入图像预测承载分割、检测等含义的输出图；检测/分割多类别展示是各类别单独提示再叠合，不是一遍统一完成。Table 3 只在 200 张 ADE20K 图及人工选择的措辞上比较分割：固定措辞训练 FP→改写训练 RP 时，模板 mIoU 45.503→42.793，而一条未见“Segment …”变体为 36.315→48.739。检测则是另一评价协议：App. A.3 的后处理用数据集真值框，按与标注 IoU > 0.5 保留预测框，不能当无标注推理下的独立部署表现，也不为 Table 3 的分割结论背书。图解、后处理、类别循环和生成均付费；只保留受测分割的措辞反例，不承诺新任务或开放词表。

### [Pink v1](https://arxiv.org/html/2310.00582v1)

§§3.2–3.3、4.2/Table 1：Visual Genome 的定位/框注释基线与加关系、空间等任务的模型同列；PointQA Local 从基线 0.0 到只加 R 的 17.1，RefCOCO_val 却 55.0→52.1。含 R/S/C/D 时，引入未过滤/过滤的 Object365 分别为 RefCOCO_val 73.8/77.0、Local 52.1/57.2；不要把数据量、分布和全部差额都归为筛选本身。视觉适配与数据生成、过滤仍需付费，候选框和局部回答各需独立验。

### [Win-Win v1](https://arxiv.org/html/2310.00632v1)

§§3–4、Tables 1–2、App.F：整图坐标系采片段并在同一序列保留可见的跨窗口关系，测试仍可读原大图。分割同 softmax 温度的 1024-token 单窗 61.8 mIoU，968-token 双窗 63.6，1014-token 六窗 62.5；较接近的计量非完全相同，不把差额解释成窗口数的唯一作用，双窗标准差 0.28。裁剪位置、稀疏覆盖与实际长序列测试费均要保留，不推训练节省等线上加速。

### [UniAudio v1](https://arxiv.org/pdf/2310.00704v1)

§2.3 Fig.1、§4 Table 5/Fig.3：全局按帧推进，局部仍逐 RVQ 码自回归，最终另有 codec 解码。LibriTTS 的 20 秒、同参数量、100 次均值是训练资源对照：3 层码的 SpearTTS 第二阶段 36.7 GB/1.63 秒每轮，对本方法 19.4 GB/0.73；同 8 层时 VALL-E 18.7 GB/0.58，对本方法 24.0 GB/1.10，且 VALL-E 每轮实际只看两层，SpearTTS 使用首阶段真值。不能拼装不同方法的条件宣称等费，训练时钟不代波形首包。只采一般音频表示/运行账本，不做身份仿冒或数据权限外推。

### [LatentDiffuser v1](https://arxiv.org/html/2310.00311v1)

§§4–5、Table 1、附录 E.1：先界定环境动作、latent 提案和状态条件解码；一个潜变量可跨多个动作步，既改变搜索跨度也改变解码误差。Gym locomotion 五个规划种子，表 1 所列的归一化回报均值 LatentDiffuser 87.5 对 D-QL 88.0；Med-Replay Walker2d 为 82.6 对 95.5。另组 Adroit 把 D-QL 候选从默认 50 调成 1，不能拿它给相同策略预算或完整推理延迟背书。训练表征、去噪、解码、再规划和闭环验证分别结算，不外推实机。

### [Instruction-tuning behavior shift v1](https://arxiv.org/html/2310.00492v1)

§§3.2、4.2–4.3 Tables 1、3：Vicuna 在 Self-Instruct 中，跟随样本的指令词归因密度均值 1.2999，未跟随 0.9088；是按行为先分组，不能说提高该读数就可使模型遵循。FFN 方向的概念标签来自赋义和分类，Vicuna/LLaMA 的数学概念比率在 Table 3 不显著（p=.5193），不说明数学能力或记忆量没变。归因、相关解释和新的数据配对分别付费；按 Ch5 保留行为回归，不把小样本关联变为因果或唯一内部机制。

## 5. 缺口与下一步

本窗 44 项已处置，暂无剩余可执行的候选、Books 或复核工作。[24 项独核及实际回填](../_sources/daily-20231004/CALIBRATION.md#回填验收与整日复核)保留补充证据和逐项口径；复用以前有效回执，不扩大其范围。

已关闭的窗外重复：[PixArt-α v1](https://arxiv.org/abs/2310.00426v1) 的 arXiv 公告是北京时间 10-03；[历史公开事件与作者确版](../_sources/daily-20231004/DISCOVERY.md#pixart-α-的早稿归属核验)却能证明至迟 09-29 已公开同核心全文，包含本次拟采用的具体机制。不能把后来的 arXiv 公告当首次证据，不在本日报入选、评分或整合，也不移动任何既有候选日期。

本窗终态保留项不用于正面证据、Books 或无遗漏断言。原公告无法取得 New #433–698、Cross #699–781、Replacement #782–1206；只在恢复同期主榜分片/对应分栏、同期分类原件或有公开事件可绑定的精确版本时定点重开。DOI/OAI 只发现具名线索；[差额表](../_sources/daily-20231004/DISCOVERY.md#修订旁路的有限差额)中的 MiniGPT-4 v2、Speech-LLaMA v3、L2CEval v2、RCoT v2 有可核内容变化，但未得对应当窗公开绑定。其他机构缺口见 [恢复表](../_sources/daily-20231004/DISCOVERY.md#机构同期证据和恢复边界)和本次复核：CogVLM 的 10Z 和 11Z 公共小时包已可取而未匹配特定 head；Qwen 历史官方入口、ERNIE V2 首公开日期及 OpenAI、FAIR 缺页须取得同期原件才重开；Seed 已复得现行回填，只保留潜在历史目录缺口。混元只在用户恢复授权时重开。

窗外定点线索：arXiv `2309.17421v1` 的公告归属 10-02；`2310.01798v1` 与 `2310.01714v1` 两个 Google 题录的 arXiv 公告归属 10-04（均北京时间），题录原页标 10-03 而仅链接 arXiv，先留给真实 arXiv 公告日核早稿及证据；仅在获得独立的同期全文发布时重开本日归属。arXiv `2310.08864v1` 的 arXiv 公告归属 10-16（北京时间），只作为同家族后来确版的反侧证据，不移入本窗候选，也不改变该家族 10-03 数据与 checkpoint 发布日。若发现当日可取的作者全文，则定点恢复首次全文事件，不挪动原公告。

## 6. 复核

复核者：主线程（非候选稿作者，复用 Heisenberg、Boyle、Nietzsche 及既有各项独立回执）
结论：通过

核对来源切片和停止范围、首公开/同族去重、44 项实际证据与 Books 判断、P3O 和 M-SMoE 两处已写正文、三处实际回填，以及 §5 外部缺口的定点重开条件。CLIPSelf 与 GenSim 不把早期制品当论文新对照，InstructCV 的检测筛选不能作为部署证据；Seed 的有效年度目录不是同期全来源。原榜缺页及其他缺原件的部分未被强行记作完成覆盖。各窄回执见下文，[本轮实际检查](../_sources/daily-20231004/CALIBRATION.md#回填验收与整日复核)与结构检查分列。

非作者 Boyle 定点通过 GrowLength 与 MEET；FELM 的同版正文和表 2 分母冲突已分列，表 4 同配置对照仍成立。Boyle 另核 LLM-PFC、ICL Repetitions 和 IDP 的本窗归属、关键反例和适用范围；书稿实际核了 Ch28，Ch66 等处置及整日范围仍待独立验收。

独立复核者 `/root` 已先校准两份具名当窗发布及窗外样本 `2309.17421v1` 的归属：卡片不是模型首次产品公告；后来的 RT-X arXiv v1 不能反向证明 10-03 已公开论文。该校准没有签证据完成、Books 决定或整日覆盖，后续仍须独立复核。

`/root` 另校准了首组四项 arXiv 的准入，并对 P3O v1 关键公式与已知 OpenReview 稿的较晚公开做了独立读核。P3O 的 Ch32 实际新增首段及相邻论证已获独立写后通过：分差和两条新旧比率的乘积是停止梯度权重，联合裁剪输入是新旧对数概率差，送入 min surrogate，不授真实概率界；同题加性偏移、代理评估及保留普通 PPO 的边界在正文清楚。仅属该项，新增的其他证据及整日未验收。

`/root/hist1004_pre` 独立复核 PixArt-α：历史公开事件与作者 PDF 绑定，已在早稿读到本次拟采用的机制；10-03 arXiv 公告不另计。本次仅关闭该排除项，非整日复核。

`/root/hist_radit` 独立核验 RA-DIT v1 的北京时间归属、同家族去重、确版两路训练与受限对照，以及 `AGENT-RAG` 正文覆盖。通过的是该家族的本窗审阅，不是整日报。

`/root/hist1004audit` 独立核验 SparseMixer v1 的 arXiv 公告上下界、两个同题 OpenReview 公共日期、较早 ReinMax 与代码记录、单专家梯度近似、WMT 反例与平均秒／更新的边界；复读取舍和 Ch21，单项标准审阅通过，未改 Books，整日报仍在进行中。

`/root/oct04_btr` 单独从确版 v1 复核了 arXiv 日期区间、OpenReview 较晚公开、已有 v2 独立事件、表3 的存储／吞吐拆件及 BERT 精确位置限制，并对照 Ch75、Ch76、Ch45 的实际分责。2+2+2=6 的单项标准审阅通过，仅报告；该结论不验收当日其余材料或来源。

`oct04_msmoe` 独立核验 v1 公告区间与早稿身份、表6–8 和 A1.2/A3 的路由身份及计时边界，并顺读 Ch21 的静态合并、ID 对共享权重和后续在线适配。通过的是 M-SMoE 单项与实际写后，不是整日报。

2026-12-19：`daily19_ultrafeedback_audit` 独立核验 UltraFeedback 的北京公告日、OpenReview 较晚公开、作者 09-26 和 10-01 快照、v1 新增对照和后续数据勘误；对照 Ch31 正文后，单项标准审阅通过，仅报告。未验收整日报。

2026-12-19：非作者 Nietzsche 核 DataInf 的 arXiv 公告区间、早代码树及 OpenReview 时钟，并确认「Exact」仅是阻尼分块对照；式 (5) 同式两行符号冲突，报告未采用争议式。非作者 Heisenberg 核 BooookScore 的准入，并独立对照 SEED 两篇 v1，只允许十月的新图像条件读出和交错训练，不重计七月机制；另确认不从 CPU SIMD 样本向 LLM 服务归纳。上述回执不代其余候选或覆盖。

本日 `validate_research.py --report` 结构与一致性校验、窗口测试 42 项及 `git diff --check` 通过，不代语义审阅。
