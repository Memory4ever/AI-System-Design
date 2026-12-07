# 2025-01-25 Daily：来源发现与日期原件

- 目标窗：2025-01-24 北京时间（UTC `2025-01-23 16:00` 包含至 `2025-01-24 16:00` 不含）。2026-12-02 12:09 CST 开始核验。
- 独立从官方来源重建；不消费 Weekly，不访问或恢复用户排除的腾讯混元来源、指定 Google/OpenReview 家族。AI for Science 暂缓。

## 官方 arXiv 公告恢复

- [2025-01-24 arXiv CS 原始快照](https://web.archive.org/web/20250124120339id_/https://arxiv.org/list/cs/new)，UTC 2025-01-24 12:03:39 捕获。已读取响应正文（非仅 Wayback 索引或回放时间；本次 `curl` 响应正文 SHA-256 `f96e162476e309180572b544b0e8599047049f404e18f594dffa82bd8971868d`）。arXiv 标题为 `Showing new listings for Friday, 24 January 2025`，新增 355/355、交叉 51/51、修订 276/276，三节到底。首个 New 条目为 arXiv:2501.13111 iServe（cs.SE / cs.LG）。不是全量审阅池。
- [cs.AI](https://web.archive.org/web/20250124104105id_/http://arxiv.org/list/cs.AI/new) 原页同日期：新增 7/7、交叉 94/94、修订 76/76；[cs.RO](https://web.archive.org/web/20250124114044id_/http://arxiv.org/list/cs.RO/new) 同日期：12/12、9/9、12/12。[cs.LG 边界反例](https://web.archive.org/web/20250123184738id_/http://arxiv.org/list/cs.LG/new) 原页明确显示的是前一批 Thursday, 23 January 2025，不复用为本窗记录。
- [arXiv 官方 2025-01-06 规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)（[纯文本原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)）：当地周四 20:00 EST 公告对应周五上午邮件和北京周五；公开标题和新／替换身份直接取快照。当地 2025-01-23 20:00 对应 UTC 2025-01-24 01:00 与北京 09:00；日程是解释公告日期与最低边界的制度，不把它冒作快照中每条记录的实际时分秒。
- DataCite 补线索：`GET https://api.datacite.org/dois`，`query=doi:10.48550/arxiv.2501.* AND registered:[2025-01-23T16:00:00Z TO 2025-01-24T15:59:59Z] AND (subjects.subject:"cs.CL" OR ...)`，依次使用 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`；`page[size]=300`，只取 DOI／题名／类别／提交／登记字段，结果 287 条、1/1 页；这是登记命中，不是官方公告论文总数或贡献总数。原始公告补回登记接口未覆盖的作者题名和同日修订。
- 两路合并后，在上述 12 个主题切片按标题和分类路由：架构／预训练／后训练／评价，长上下文／MoE／KV／低比特，模型训练／推理／GPU 并行／编译与通信，Agent／规划／工具／记忆／RAG，基础多模态／生成／世界模型／VLA。用 `language model / LLM / transformer / foundation model / attention / quantiz* / inference / agent / video generation / token / world model / diffusion / compiler / kernel` 及扩展同义词找线索，特别补查相关类别交叉及原名／新命名。关键词没有替代完整题摘；不逐篇处理纯视觉、通用机器人／规划、通用语言学等大池。

### 组合日期的原字段示例（同时有官方直接公告）

精确 DOI 的 `publisher=arXiv`、`relationships.client.data.id=arxiv.content`、`state=findable`；以下由 `scripts/arxiv_publication_date.py` 复算。下界来自唯一 v1 提交和官方排程，最晚界为 DataCite `registered`，不是 `created`；不认证其他平台的首次公开。

| v1 | 提交（UTC，arXiv history 与 DataCite） | 登记（UTC，DataCite） | 可核验结论 |
| --- | --- | --- | --- |
| [QRazor](https://arxiv.org/abs/2501.13331v1) | 2025-01-23 02:20:08 | [2025-01-24 02:43:13](https://api.datacite.org/dois/10.48550/arxiv.2501.13331) | 下界 Jan 24 01:00 UTC，两端均 Jan 24 北京 |
| [MambaQuant](https://arxiv.org/abs/2501.13484v1) | 2025-01-23 08:57:33 | [2025-01-24 02:46:59](https://api.datacite.org/dois/10.48550/arxiv.2501.13484) | 同上 |
| [LVPruning](https://arxiv.org/abs/2501.13652v1) | 2025-01-23 13:31:51 | [2025-01-24 02:51:08](https://api.datacite.org/dois/10.48550/arxiv.2501.13652) | 同上 |
| [UGMathBench](https://arxiv.org/abs/2501.13766v1) | 2025-01-23 15:46:43 | [2025-01-24 02:53:55](https://api.datacite.org/dois/10.48550/arxiv.2501.13766) | 同上；另核已知 OpenReview 早稿信号，不单以 arXiv 定家族首公开 |
| [iServe](https://arxiv.org/abs/2501.13111v1) | 2025-01-08 14:38:13 | [2025-01-24 02:37:47](https://api.datacite.org/dois/10.48550/arxiv.2501.13111) | 排程下界跨日，所以不用区间强推；已恢复官方 New 区原条目，直接判公告归属 |

### 首批准入校准

- 第一批：独立复核者 root 核 QRazor、MambaQuant、LVPruning、UGMathBench 的原始 v1 题摘及日期线索，确认四项都有足够贡献进入证据工作。要求分清 4-bit 存储与算术、SSM 中间激活与驻留状态、冻结底模与选择器训练、扰动稳健与抗污染。若 ICLR 有更早正文，日期处置可以变，但不修改审阅门槛。
- 第二批：root 核 iServe、ExLM、BenchForm、Sigma、QMamba、DI-BENCH、RHIO 的原始题摘与公告归属，确认贡献足以入证据；特别核对 Sigma 实算与 cache、BenchForm 同模型关联、DI-BENCH 静态和运行证据，以及 RHIO 的 2024 ARR 投稿是不是已公开的具体版本。

## 日期与内容排除样本

- ICLR 早稿：官方 OpenReview 原页的 [UGMathBench](https://web.archive.org/web/20250226030620id_/https://openreview.net/forum?id=fovPyqPcKY)、[Spurious Forgetting](https://web.archive.org/web/20250526045416id_/https://openreview.net/forum?id=ScI7IlKGdI)、[StreamChat](https://web.archive.org/web/20250808220029id_/https://openreview.net/forum?id=JbPb6RieNC) 均显示 `Published: 22 Jan 2025` 和 `everyone since 04 Oct 2024`。UGMathBench 页内对应 `pdate=1737562193906`，与可见性起日是不同字段；Spurious Forgetting 还有[原匿名附件](https://openreview.net/notes/edits/attachment?id=dIqucxVK6N&name=pdf)可回读。现有同核机制先于本窗；批准的 arXiv 公告日不是它们的家族首公开。Data Matters Most 的 [TMLR 原页面快照](https://web.archive.org/web/20251028045234id_/https://openreview.net/forum?id=3vF2fn9owm) 日签 `Published: 21 Oct 2025`，未据此推更早正文；原 arXiv New 与精确 v1 独立支持本窗。
- 窗外模型 datestamp：用相同组合规则从三条 exact DOI 复算，得到 [Kimi k1.5](https://api.datacite.org/dois/10.48550/arxiv.2501.12599) `Submitted v1=2025-01-22T02:48:14Z; registered=2025-01-23T02:35:04Z`、[DeepSeek-R1](https://api.datacite.org/dois/10.48550/arxiv.2501.12948) `2025-01-22T15:19:35Z; 2025-01-23T02:43:51Z`，两者公告均 01-23 BJT；[MiniMax-01](https://api.datacite.org/dois/10.48550/arxiv.2501.08313) `2025-01-14T18:50:05Z; 2025-01-15T02:51:45Z`，公告为 01-15 BJT。产品公告是另一个事件，不据 DOI 修改其归属。
- Operator：官方视频标题与 `Begins at 10am PT` 公告对应 Jan 23（北京时间 Jan 24 凌晨）；[同期线程](https://community.openai.com/t/live-23rd-january-25-introduction-to-operator-agents/1101532) 18:20 UTC 已出现产品、研究和系统卡链接，只用做链接可见的最晚上界，不采用其首帖冲突的时区渲染，也不把三页各自的精确首上架时点写成已知。初始 PDF 的出版日期与 §4 措施用于证据，后加 §5 API 段的 March 11 更新不回算。
- 领域应用样本：`2501.13247` 现有 DeiT＋DeBERTa 融合用于伤口转诊，官方当批注明文字重合；无新增一般多模态机制。 `2501.13687` 是病历领域微调，`2501.13353` 是针对超分的视觉 block，`2501.13416` 是多人社交信号预测，`2501.13746` 是企业知识图谱查询部署并按固定领域模式评价，没有独立检索/执行合同增量。材料、药物和其他 AI for Science 应用不入池。
- 贡献／证据样本：`2501.13344` ReLLaX 的 CFLoRA 与推荐里的行为向量和联合检索/软提示一起评价，论文没有给出可单独采纳的通用 LoRA 选择证据；`2501.13333` AgentRec 的匹配标签是合成编排角色，不足以推真实执行与路由收益；`2501.13787` PEFT 综述未有新机制或可分离的因果证据。 `2501.13773` GeomRel 有不定实例，但 v1 表 4 只分基本／进阶和几何类别，没有独立校验不定子集的拒判质量；记录题摘及定点表结构、不用领域排行榜代表系统增量。 `2501.13920` IMAGINE-E 提供广泛生成样例，而没有把模型差异与具体视觉机制/评价偏差隔离。 `2501.13379` 近似 Softmax 是 FPGA 分类输出与局部函数误差，无 LLM Attention／消费端数据；`2501.13553` 是一般 DAE 编译，不处理大模型执行路径。
- 安全样本：`2501.13115`、`2501.13340`、`2501.13563` 的主要增量为主动风险生成而非可采用的防御约束；不复述流程或给操作性材料。 `2501.13677` 的改变拒答表述未单独证实动作权限、正常任务安全与部署鲁棒的联合目标；`2501.13772` 的模型／数据局部语音基准不支持防御部署余量。报告仅保已采 2410.16454v2 和 2411.08923v2 的防御结论，不运行样例。
- 撤回：公告中 `2501.08615v2`、`2311.15368v2` 明确 withdrawn，已核原记录，均不给分或采用；其引用替代作品不因此自动视为本日公开。

## 修订的精确版本与停止点

- 接收本日五项重要修订：公告中 `2501.04686v2`、`2410.16454v2`、`2411.08923v2`、`2412.19048v2` 的 exact HTML 标识，及 `2406.09827` 的精确 history（v3 Thu 23 Jan 07:25:28 UTC 提交）与公告 Replacement 一致。正文仅审新增评价、适用边界或安全信息，不重复评分。
- 对具体疑点作局部版本核：`2501.07523v2` 的 KV Fusion 变更是措辞、拼写与说明更清楚，核心模型／训练与已报比较没有新增证据；`2501.13106v2` 明确分辨率适配和 vision-language alignment 的阶段叫法，未新增架构或实验；`2501.13107v2` 主机制与关键结果不变。 `2501.04322v2`、`2501.04561v3`（非 v2）、`2501.08331v3`、`2408.05200v4` 的核心变化为书目信息、引文／术语或命名，不用旧核心另计候选。
- 其他旧卷 Replacement 的正式接收/排版信号（例 `2407.01492`、`2410.08159`、`2409.03797`）不自动成为实质事件；按当批题名／说明定位影响范围，未把 276 项全部逐版本重读。窄主题题摘之外不声称逐项审阅。

## 机构检索边界

- 顺序依 14 个每日注册 ID；搜索范围均按日期边界使用 `after:2025-01-22 before:2025-01-26`（仅作发现），以研究页／精确作者稿再判公开。关键词随注册主题选 `model architecture / LLM / training / inference / agents / system / release`。Anthropic Research 历史页本次 HTTP 200 且为 gzip 实体，解码正文后可见 Clio、Alignment Faking 等较早条目；Meta Research 历史页 HTTP 200，正文可见 Featured Project 与 Research 模块，记录区和日期限查补足；未把现代首页或空响应当历史证明。
- Google Research 的 [当月档](https://research.google/blog/2025/01/) 页尾明确 01-23 Chain of Agents、01-22 Parfait 与 01-16 声音工作。Chain of Agents [作者复述页](https://research.google/blog/chain-of-agents-large-language-models-collaborating-on-long-context-tasks/)自证同机制来自 NeurIPS 2024。DeepMind 旧 Blog 快照存在但正文未恢复，限定日期检索补核 [MONA 原页](https://deepmind.google/research/publications/148850/) 与 [Imagen 3 API 官方原页](https://developers.googleblog.com/imagen-3-arrives-in-the-gemini-api/)，不宣称旧站覆盖完整。用户排除的指定 Google 家族和整腾讯混元未访问或替代恢复。
- 智谱、Seed、ERNIE、MiniMax／Kimi 官方会发布更多材料但现代目录不都可重放 2025 日历；价格、服务状态、招聘、产品预告不当技术论文候选。正文保每家可验的目录或附近相关原稿与实际日期；不推断历史页面全站无遗漏。小米中期报告说 2025-04 首发 MiMo 推理模型，指定 MiMo 研究发布源在此历史日不适用。
- [COLING proceedings](https://coling2025.org/program/proceedings/) 导向官方 Anthology；仅见会议日期与月份，未把 01-24 会期结束当正文首发。按需 OpenReview 仅为上列具名材料及身份复核，不做整届索引或 Weekly 检查。

## 移交独立复核

核对于题摘阶段的 PRE A／B／C／D 与日报正文实际材料；施工结束后不把日级有效性预判为通过。独立复核重点为有纠错、安全、日期和后来版本信号的排除项、全部候选的精确证据和 MambaQuant 写后实际位置；其余明确排除按来源／主题／理由分层抽检。
