# 2023-09-23 Daily：来源与作者侧交接

2026-12-16T11:16:09+08:00；本窗为 2023-09-22 北京时间。没有更改 Books、状态或索引。

## 来源窗与抓取末端

- 本窗是北京时间 09-22 自然日，即 UTC [09-21 16:00, 09-22 16:00)。[同期原榜原 HTML](https://web.archive.org/web/20230923124230id_/https://arxiv.org/list/cs/new)标题明确写 Fri, 22 Sep 23，公榜写 received Wed 20–Thu 21，二者不混。真实 HTML 1,183,520 bytes，SHA256 `e199ec121f9842f303d7b7d8e8894abb7971a1b9edc554667e866e1f4048999f`。页面显示 entries 1–594 / 594、每页 2000；直接按 h3 和最近 dl 解析三栏 New #1–350、Cross #351–405、Replace #406–594，非以快照 URL 日期推断。可查漏各分类题头，按源合同去重、先挑训练/推理、多模态机制、Agent 独特执行与评价反例；全量条目不是候选队列。
- 具名入本报告确版 New 行：#16 EPTQ、#33 Sentence Attention Blocks、#78 LLM Guided Inductive Inference、#110 DP ICL、#134 Document-grounded Response Evaluation、#216 LMSYS-Chat-1M、#333 MetaMath、#334 Reversal Curse、#345 LongLoRA。EPTQ 是前窗只登记为字段不一致的具名待证，不是前窗已有 §3 项，不移动候选。其它站标 09-21 往往是提交；以原榜和身份为准。
- [LMSYS dataset API](https://huggingface.co/api/datasets/lmsys/lmsys-chat-1m) 给 createdAt=09-20T06:33:44Z，制品 commit API HTTP 401，两个历史作者博客猜测路由未取到；只按本窗技术论文、不要暗示首次放行或门控等于仓库不存在。7 月 [Arena 另一次数据发布](https://www.lmsys.org/blog/2023-07-20-dataset)不可覆盖 v1 报告的 1M 语料统计。
- 官网 RSS 1470 项按 BJT 过滤；Anthropic 复核历史 News 登记键；Meta 精确现存第 24 页；Google 九月月档与 DeepMind 第 9 页均实取，只给范围内结果。其余入口不把后期首页和准入不明当否定证据。腾讯混元暂停未访问，不用 Catchup。

## 具名排除与修订对查

- [You Only Look at Screens](https://arxiv.org/abs/2309.11436) Replace #593，核 v1/v2 两份精确 HTML 的 section 段落与表文本，目标的模型和实验未见实质差额；v3/v4 是 2024 年版本，不并入。
- [Retrieve-Rewrite-Answer](https://arxiv.org/abs/2309.11206) Replace #589，核 v1/v2 方法与实验直接差额涉及关系路径输入写法、数据集描述等澄清，未见能改变结论的替代设计/新对照；不重报首发。
- [ERNIE-Music](https://arxiv.org/abs/2302.04456) Replace #465，模型直接输出波形、网络书写及两项提示词相关性核心对照在 v1 已有；v2 举出固定短时长、迭代慢和无歌声等限制，没有对应长样本或延迟对照。保留限制，未把已知机制包装为本日首发。
- Memory-Augmented LLM Personalization #83 摘要、Methodology 与任务设置以医疗来源合成会话为主；本轮不从领域环境推广通用记忆租户或真正隐私保证。AdBooster #3 只将现有扩散 outpainting 用于广告；Autograding #4 任务替换，均不入。安全数据和提示案例只查题摘的防御采用性，未采用且未提取操作内容。
- 真实外部恢复点：同期各机构技术发布目录；受限数据仓的官方发布事务或按版本的可见性记录。不扩大到其它日。

## 2026-12-16T13:32:22+08:00 复取

- 独立复算原榜 HTML 1,183,520 bytes、SHA256 与上方相同，按锚点定位九项和 #465/#589/#593。后两项的缓存 HTML 内文页眉确为各自 v1/v2，不是同一 latest 重定向。LMSYS #216 是 New；v1 自述数据可得，不把仓创建或 v2 提交时钟用作下载首次放行的依据。
- GitHub 当窗参数为 `since=2023-09-21T16:00:00Z&until=2023-09-22T16:00:00Z`，Qwen main／Qwen-VL master／Moonshot 旧官网 master／ChatGLM2 main／ERNIE release/v1.5 返回空、无续页；HF Qwen-7B／7B-Chat／VL／VL-Chat commits/main 各 30／36／33／50 条可见历史，窗内为零。Seed [2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)以 EN 前端 `x-tt-locale: US` 返回 11 项、`has_more=false`；`ArticleMeta.PublishDate` 为毫秒，转 BJT 后邻近 09-09／10-20。
- 同期 CDX 限 `20230922–20230923`、200：DeepSeek 官网、Kimi 首页、智谱 Research、Seed Research、ERNIE Blog、MiniMax 英文 Blog 的精确路径均空。Google Research Publications 有 `20230922124758` 和 `20230923200806`；前者落在本窗，原页取到 75,164 bytes，未出现目标日期可辨别结果。不以捕获时间替代机构发布记录。
- [DP-ICL v1 附录 A](https://arxiv.org/html/2309.11765v1#A1)：高斯机制证明采用 Poisson sampling，作者明确为了实现和稳定性在实验使用 sampling without replacement；不把二者的隐私会计混写。此项以及 §2 补查均由续跑者写，须由另一审阅者认证。

## 独立复核与实际 POST

本会话没有写原稿、上轮增量或下列 Books 单段。以下是先前的窄复核与本轮对已保存书稿的回执，不包括本会话之后撰写的日报/来源补查，不代整日复核。

- **DP-ICL：附录 A 局部通过。** 固定 [v1 Remark A.6](https://arxiv.org/html/2309.11765v1#A1)和它指回的 Theorem 4.2：Gaussian 分支按 Poisson 子采样、增删一位用户作分析，每轮的隐私曲线再作组合。固定数量无放回是该分支的实测抽法，原文说近似，不提供足以将同一数值保证直接搬到该实测实现的证明。Report-Noisy-Max 指数噪声分支另是无放回与替换一位用户；Table 1 的效用度量和标签集独立抽 4-shot 不能代隐私保证。不审攻击。唯一 owner `PLATFORM-SECURITY`：实际 [Ch72 的固定私有产物复用](../../../../../books/part-06-ai-infrastructure/72-security.md#从固定训练集到交互发布明确机制在何处读取私有数据)及[抽样与会计匹配](../../../../../books/part-06-ai-infrastructure/72-security.md#privacy-accountant-必须与真实实现同构)已承载原则。
- **REBEL：§5/Table 5 局部通过。** [固定 v1](https://arxiv.org/html/2309.11688v1#S5)只给 Compositional Celebrities 每题平均时间，裸 GPT-3 0.94 秒、REBEL 无工具 5.358 秒、有工具 9.76 秒；不是同预算 ReAct 或 FEVER 计时，也不签服务/单位费用。仍仅报告，owner `AGENT-PLANNING`。
- **机构切片抽核 4 项。** 在 UTC `[2023-09-21T16:00:00Z, 2023-09-22T16:00:00Z)`，真实 GitHub 嵌入数据确认 [Qwen-VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-21T16%3A00%3A00Z&until=2023-09-22T16%3A00%3A00Z) `aa00ed0`、[Moonshot master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-21T16%3A00%3A00Z&until=2023-09-22T16%3A00%3A00Z) `4501715`、[ERNIE release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-21T16%3A00%3A00Z&until=2023-09-22T16%3A00%3A00Z) `c5d8c03` 均零分组、无续页；Google 09-22 12:47:58Z Publications 实际回放 75,164 bytes，可解析页面但无日级刊目。原榜本地精确 HTML 重算哈希一致。此回执不含其余机构、HF 四仓或下面新增来源。
- **Ch22 LongLoRA：POST PASS。** 用户写入唯一 `SF-2023-ARXIV-2309-12307`，实际[正文及两侧](../../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)按 [v1 §§3.2–3.3、Tables 1–2/8](https://arxiv.org/html/2309.12307v1#S3)回对。半数 head 错半组是适配训练的访问图，仍是完整输入长度；在所测模型的推理可用全因果 Attention。Table 8 的低秩对照另开 embedding 与 norm，不能按普通 LoRA 归因。紧邻两段是运行时少读不等少驻留、GQA 组内读集并集，新增段不改变它们；不签在线 KV/Prefill 降耗、SLO 或任意长度能力。owner `MODEL-LONG-CONTEXT`。
- **Ch49 EPTQ：更正段实际 POST PASS。** 用户修订唯一 `SF-2023-ARXIV-2309-11531` 后，本会话重读[实际新段及校准人口／AWQ 紧邻段](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)，回对[固定 v1 §3.1–3.2、Theorem 3.1、Eqs. (2)–(6) 与 Table 1](https://arxiv.org/html/2309.11531v1#S3)。首轮唯一问题已解决：含 `A` 的 Eq. (3) 是有假设的迹近似，实际以 `Tr(JᵀJ)` 的校准样本均值并经对数归一化给 Eq. (6) 的离线重构项加权，没把省略 `A` 写成定理恒等。保留校准样本、浮点模型、反向量估计与离线优化费用；Table 1 是有限图像分类对照，不签通用 LLM 压缩、混精运行期调度或内核提速。上下文仍区分校准人口和目标、以及 EPTQ 跨层加权与 AWQ 通道缩放。唯一 owner `INFER-TENSORRT-LLM`；此回执不包括其余书稿改动或整日报。
- **其余 Books 处置。** [Ch66 的 RAG 分阶段评估](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因)已明确分别测回答依据与效用，Document-grounded 只保早期反例；[Ch8 的两跳组合例](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#记住两个事实不等于学会组合它们)不是 Reversal 的单事实逆向取回，本次只在日报保留配对诊断。两者均未写 Books。

## 作者补查：当日来源与可见性

- 北京时间 09-22 的前半段有两个晚 09-21 UTC 的有效回放：[OpenAI 18:35:57Z](https://web.archive.org/web/20230921183557id_/https://openai.com/research)为 164,052 bytes，实际是 Research index 旧论文和 DALL·E 3 指针；[Meta 19:17:49Z](https://web.archive.org/web/20230921191749id_/https://ai.meta.com/research/)为 233,301 bytes，实际有 Curated publications 六条（如 NLLB 与 LLaMA），无可判日的完整技术列表。此前「OpenAI 无目标日旧快照」只对旧查询成立，这两页均落在目标 BJT 日；正文公开日和捕获日不能互换。
- [Anthropic 09-25 Research](https://web.archive.org/web/20230925092857id_/https://www.anthropic.com/research)正文 70,923 bytes，实际有具体 Research 卡片，最近可解析标日为 08-08；与历史 News 的目标日空切片分开。结论限公开栏目，更早或未归档文章不从索引空白推断。
- Google 窗内 HTML 实际引用 `publications-66674a24…a98`，相同哈希的[目录 JSON 回放](https://web.archive.org/web/20230922180950id_/https://research.google/static/data/publications-66674a24c0b34dbc2ce627b3313b5f54b0c1c07b95aff92a9aa1e20305073a98.json)的缓存字节做 SHA-256 与文件名一致。共 15,017 条，2023 年 413 条，字段含 `year`、标题、作者、venue、BibTeX，无日级发布字段。资产捕获在次一北京日，但哈希与窗内页面指针一致；这只修复「未见结果集」为「有同内容目录但无日」。恢复需要确有公开日期的同期索引或具名正文。
- LMSYS：当前[历史提交 API](https://huggingface.co/api/datasets/lmsys/lmsys-chat-1m/commits/main?limit=100)仍受门控；[讨论元数据](https://huggingface.co/api/datasets/lmsys/lmsys-chat-1m/discussions?p=0)一次 23 条，最早可见讨论 `#1` 为 09-23 21:41Z，下一分页起点 50 为空，只查元数据而不读对话。实取 [10-08 HF 页面回放](https://web.archive.org/web/20231008071703id_/https://huggingface.co/datasets/lmsys/lmsys-chat-1m)能看到用户需同意分享信息才能访问的界面。10-08 门控、讨论、仓创建均不给 09-22 BJT 的首次放行时间，不改变原榜 #216 论文判断。

## 作者补查：原榜具名分流

- 重用实盘 SHA-256 一致的 [CS 当批](https://web.archive.org/web/20230923124230id_/https://arxiv.org/list/cs/new)，按训练与校准、多模态定位/场景评估和推理费用筛标题，再回到四条具名 New 确版；不按 594 行逐篇入队。本轮三项新候选的范围仅限日报 §4，未获独立回执。
- #243 [AceGPT v1](https://arxiv.org/html/2309.12053v1)仅比较 v1 资料：§3 三阶段、Tables 7/9–11 与 §6，ChatGPT 比率不是正确率，清洗子集不是统一人口。#329 [LLMR v1](https://arxiv.org/html/2309.12276v1#S8)只核虚拟场景的错误／耗时对照；项目站的近邻历史指针到 2024-04-06，不能据此声明 2023 无早稿，也不用后版补证。
- #347 [LLM-Grounder v1](https://arxiv.org/html/2309.12311v1#S4)只收 ScanRefer 的论文证据：[窗前固定 README](https://github.com/sled-group/chat-with-nerf/blob/b74485cef35ad38de04df866d112ba9e8685d3d6/README.md)对应提交 09-20 06:14:05 BJT，已有 5 月框架发布记录；[09-10 的旧评估提交](https://github.com/sled-group/chat-with-nerf/commit/814d59db570e203a6d65ca78b61ea5a3e97fdc67)已有评估 notebook。固定该版的有／无 GPT 两份 notebook 各只有一条可见输出，没有发现与论文 Table I 一致的数值表；这不能排除未公开或其他工件的旧结果，取得同表的更早公开正文才重开具体去重。现行 README 的无时区 09-21 不覆盖本日 arXiv 的直接公告。v1 Table I 和 §IV-C 文字的 LERF 数值有出入；不采该数，独立复核以同提案 OpenScene 各阈值及 GPT-3.5 反退为重点。
- #283 [Code Soliloquies v1](https://arxiv.org/html/2309.12161v1)已读 §§2–5 与表 1。它用已给逐步解法和计算器帮助构造物理辅导对话，测试是同一组 50 条任务中的调用／不调用、可编译和计算核验，未改通用工具验证或任务分解机制；可编译也不等能完成物理题（方程重排有反例）。保留为既有计算工具在特定数据任务的实例，不据此新增本日候选。
- **交叉复核最小范围：** AceGPT 的 v1 训练分责、Tables 7/9–11 与评价人口；LLMR 的 v1 §8、Tables 2–3 的错误定义、相邻模块与耗时；LLM-Grounder 的窗前已实现范围、Table I/Methods 以及较紧 IoU 的反侧。分层抽检可用此次 #283、既有 #3/#4、修订 #465/#589/#593，再核来源补查原始窗和停止点；实际覆盖与未查范围由主会话记录。本节是新增作者材料。
