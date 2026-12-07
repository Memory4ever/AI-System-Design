# 2024-01-30 Daily：01-29 发现与首批校准

来源窗只取北京时间 2024-01-29（UTC 01-28 16:00 至 01-29 16:00，右开）。

- 实读 [20240129050229 原件](https://web.archive.org/web/20240129050229id_/https://arxiv.org/list/cs/new)，HTTP 200，954,428 解压 bytes，SHA-256 `668dd925aff8c6347a26e32c65e6b59e5418b718007bfc5f04ce2e0f07a20c14`，共享 CDX digest `BIWP4YFNIUAQ5RJYPKFR4XYMQVVUT6OX`。H1 Computer Science，dateline `announced Mon, 29 Jan 24`，三段 h3 同一日期。原页声明 1–471，结构化解析 471 对 dt/dd：New #1–280、Cross #281–309、Replacement #310–471。同年[排程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)名义周日 20:00 EST 是北京时间周一 09:00，日期据当日榜，时刻不是实测。
- 对注册表 12 类，以 `language model / LLM / foundation model / multimodal / prompting / MoE / world model / vision-language / GPU / quantization / retrieval-augmented / speculative decoding / universal predict` 等术语和同义短语筛标题与页内摘要，输出至 #471 共 84 个粗筛位置。三段后续按机制/范围、完整摘要与精确版本语义判断，471 不当逐篇队列，也不把关键词命中当候选。

| 身份与位置 | 初判 | 审查路线 |
| --- | --- | --- |
| #280 [EAGLE v1](https://arxiv.org/html/2401.15077v1) | 只拟入当窗新增论证/消融，不算算法首次公开 | [标 2023-12-08 的作者页](https://sites.google.com/view/eagle-llm)已披露 feature extrapolation 与 next-token conditioning；[2024-01-18 固定 README](https://github.com/SafeAILab/EAGLE/blob/0aeb81e86ff9db540a895faa512c45ad8987eb65/README.md)证仓库当时已自述 gpt-fast/Mixtral 与后续论文。检查新稿可否独立支持 shifted-v-unshifted 对照及误差边界，分开原实现、可见机制和论文证据；§5.2 段落 7B 与 Table 4/abstract 13B 矛盾，不批准该速度数字得分给单一模型或机制。 |
| #256 [SliceGPT v1](https://arxiv.org/abs/2401.15024v1) | 相关，早稿待核 | 用 RMSNorm 与正交变换的可交换性在剪裁前保持函数，再做 PCA 选子空间和 dense 缩维；剪裁本身非无损。[OpenReview](https://openreview.net/forum?id=vXxardq6db)遇校验、API 403，会议 PDF 清楚是 ICLR 2024，但已有可能更早同核心公开稿，不能用接受标签定出日期。 |
| #206 [The Power of Noise v1](https://arxiv.org/abs/2401.14887v1) | 拟入，Ch76 | 翻转“任意额外文档都以近似相同方式干扰”：随机无关材料与相关无答案材料分组、位置与数量对照。仅采用有限负面/条件证据；v1 HTML 的 Woodstock 模板 DOI 不能用作身份或日期。 |
| #235 [Learning Universal Predictors v1](https://arxiv.org/abs/2401.14953v1) | 真实 arXiv 公告日已证；机构早公开仍需拆 | 将有限程序生成数据与 next-symbol loss 联系，能用有限 OOD 检验逼近的边界；不是有限 Transformer 已具普适归纳。[DeepMind 目录](https://deepmind.google/research/publications/42394/)标 01-26，链接到同一 arXiv 而未提供可定界当日原正文的早稿。不可用目录日期自动覆写官方榜；若查到 01-26 原文，按真实归属定点交接。 |
| #37 [Model–hardware co-design v1](https://arxiv.org/abs/2401.14489v1) | 拟入，Ch36/Ch37 | 参数近似相同但 GPU shape 不可互换，需核 TP/模型/训练规模下对齐假设与等质量条件。 |
| #54 [欧洲宪法文本摘要](https://arxiv.org/abs/2401.14524) | 代表范围排除 | 本窗原榜标题和正式摘要指向法域特定文档摘要能力；未见新的训练、推理或评估机制，不因使用 GPT-3.5 即收。 |
| #112、#118、#179 | 代表范围排除 | 科学领域的分子/生化任务或专门综述，按 ROADMAP 与安全范围不深入，不保留操作做法。 |
| #24 [AI audit access](https://arxiv.org/abs/2401.14446v1) 与 #423 安全综述 | 保留独立分层抽检 | 只可核合规访问权限、适用性、纠错与防御聚合；不复现攻击或入侵。 |
| Replacement #469 [DeepSeek-Coder](https://arxiv.org/abs/2401.14196v2) | 原论文 v1 归属已经证为 01-26，不新开首次 | v2 公告位置，待核是否有重要实质修订。 |

- 到期源先行线索：SRC-META-AI 的[作者增补](https://ai.meta.com/blog/code-llama-large-language-model-coding/)标正式 70B 发布 Jan 29，独立于 2023 论文；需核模型卡、真实 release 日期/时区与训练或评价差额，不因参数规模及榜分自动拟入。SRC-TENCENT-HUNYUAN 按用户暂停未访问。
- SRC-OPENREVIEW 已因 SliceGPT 触发并尝试定点访问，不扩扫会刊；待同一稿件的首个公开 metadata/版本记录，不把权限页作覆盖。

## 续跑核验

- 实读共享 [20240129020355](https://web.archive.org/web/20240129020355id_/https://arxiv.org/list/cs/new)，新闻榜三段日期均 Mon 29 Jan，首尾 1–471/471；核 #37/#206/#235/#256/#280，以及 Replacement #469。旧稿提交字段只辅助辨版本，不用作公开日。
- [DeepSeek-Coder v1](https://arxiv.org/html/2401.14196v1) 与 [v2](https://arxiv.org/html/2401.14196v2) 比较：用 HTML::TreeBuilder 取各版 heading、段落、表格文本后作 diff，定位 §3.1.2 PSM 样本起始标记、§4.1.3 的已公开题库脚注、Table 7 百分号。回读原节：标记是输入协议的明确勘误，其他是链接/单位，未见训练机制或指标变化。#469 疑问已处置为重要修订，不重新给原家族评分或移 v1 日期。
- EAGLE v1 §5.3.2 Fig. 10 的对照是 Vicuna 7B、MT-bench；比较 feature-only、token-only、未移位组合与移位组合，区分精确输入与含一个不精确特征的接受率。作者公开页已经解释以已抽样的下一 token 消除下一特征的条件歧义，但是可变版本；当窗的新增实验须同早版本对比，不能重算机制。§5.2 的正文/表格型号矛盾不以 Fig. 10 的独立型号纠正。
- Learning Universal Predictors v1 §3 以 1000 步、200 工作单元、256 输出截断生成训练数据，三随机种子；Fig. 2 中训练窗内 VOMS 的 Transformer-L/LSTM-L 接近 CTW，1024 长度外推时 Transformer 反退；CTW 只对该过程族，Fig. 4 的程序上界较松。DeepMind 页面并无 01-26 日期的独立正文快照；先维持日期争点，不用结果写 Books。
- SliceGPT 的 OpenReview forum 校验页、notes / edits API 403 已重试；Microsoft publication 只记 2024 年 1 月，[仓库承诺的日期切片](https://api.github.com/repos/microsoft/TransformerCompression/commits?until=2024-01-29T16:00:00Z&per_page=4) 返回最晚的 adapter 重构（例如 [42eed86](https://github.com/microsoft/TransformerCompression/commit/42eed860d7b5427f30a219a87319172b2dbd2023)），不是当时公开的会议正文。可替代原件为能定到自然日的 forum 初版公开记录、同期作者稿或 release 直接引用同核心正文；不拿当前会议 PDF 或 commit 时间作首次公开。
- Meta 官方公告实读，01-29 是 70B 三种已知模型角色的 release 增补。[arXiv 家族版本史](https://arxiv.org/abs/2308.12950#submission-history)的 v3 提交字段是 01-31 19:47:26Z，晚于此窗；不倒填原文机制至 01-29。现卡可证版本差异线索，不证同期公开；当窗 MODEL_CARD 路径提交查询返回空，不是发布反证。若无同时公开的机制或独立证据，公开参数规模和榜分不够单独准入。

停点：两项原候选的证据与现文差额已入 §4，DeepSeek-Coder 精确修订已核。待独立校准、Ch37/76 PRE 与共享写入协调；其余主题/机构/按需来源仍需继续，不能交日级验收。

## 当窗机构与早稿定点

- OpenAI [官方 RSS](https://openai.com/news/rss.xml)共 1,441 项，按 UTC+8 转 `pubDate`，01-25 至 02-02 仅 01-25 和 01-31 两项，不把内容移窗。Anthropic [当窗 10:31:20Z](https://web.archive.org/web/20240129103120id_/https://www.anthropic.com/research)和[之后 23:06:07Z](https://web.archive.org/web/20240129230607id_/https://www.anthropic.com/research)回放中 `PostList` 最晚日期皆为 Jan 14，限可读 Research 列表。[Qwen 回放](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)按网页时间标签最晚 01-25 13:33 和 01-23 22:13（UTC+8），未见 01-29。
- Google [Research 月档](https://research.google/blog/2024/01/)未见 01-29，DeepMind [选编页](https://deepmind.google/research/publications/page/6/)邻接为 01-26 Learning Universal Predictors 与 02-01，选编本身没有早期论文正文。仅取得 01-26 原作者正文或有正文带时标的机构快照才调整本项的首公开判断。
- Meta 的 Hugging Face 模型提交接口盖到 01-29 16:00Z 门限，只有门限前的固定卡进入本窗： [Base](https://huggingface.co/codellama/CodeLlama-70b-hf/blob/9e1464641a7e1f26fdf00279e1dce497dae73ae4/README.md) 15:16:11Z、[Python](https://huggingface.co/codellama/CodeLlama-70b-Python-hf/blob/c647022b56fa9d18607288031c152b1afe89f34e/README.md) 15:16:05Z、[Instruct](https://huggingface.co/codellama/CodeLlama-70b-Instruct-hf/blob/6d018796e796fd66078f55082767a72955444001/README.md) 15:15:00Z，各卡均有 70B 身份和原报告链接，未给可以独立审定的新架构或实验。HF 后加 `safetensors`、Instruct template 和上下文配置更正的提交均在 16:00Z 之后，不放进本窗。首批镜像从别处复制的提交不能单独证下载开放时分；官方 01-29 公告与固定卡可以共同证明本窗 release 身份。其余机制不从晚版报告补入，排除 70B 产品列；需日级原技术档补机构覆盖。
- Seed [官方 2024 分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)：US 论文实体 19/18/10（声明 52），CN 过滤未返回实体；两地技术博客各返回 2 条可读实体且均不在窗。按 `next_page_token` 读至 `has_more=false`，将 `ArticleMeta.PublishDate` 转北京时间筛 01-29，没有命中，不证明缺失实体均在窗外。另试 DeepSeek 作者仓库 01-29 16:00Z 截止提交查询返回 403，不以空响应宣称当日无发布。
- EAGLE [作者页](https://sites.google.com/view/eagle-llm)同时有后来论文链接，是可变页；实读可见稿的示意图、Vicuna 33B 任务对照、Lookahead/Medusa 对照，与 v1 §5.3.2/Fig. 10 的 Vicuna 7B/MT-Bench 同架构 shifted/unshifted 比较不同。早期页面 CDX 定点超时，固定 01-18 README 未见同一消融；没有指向同图的具体较早线索，按可证 01-29 公告送校准。feature-only 对比含不同输入投影，最干净的作者控制是两个 feature+token 方案保持输入结构但 token 分别移位或不移位；一个非精确特征格子不是长链失真、服务并发或分布无损的实测。
- SliceGPT 两个 OpenReview 公共 notes 入口仍 403，具名 forum 的 2023-09-28 至 2024-01-28 CDX 为 `[]`；[ICLR 2024 规则](https://iclr.cc/Conferences/2024/CallForPapers)说明审稿期间有公共讨论，是早版本线索，不证明该篇具体版本与本论文同核心或可定其公开日。等待同期带日期的接受前论坛正文或可核公开版本记录；不将晚出的 proceedings 倒推。

## 作者收束

- 复用当期公告三段到 #471；在登记 12 类内加查 `agent / Transformer / prompt / pruning / quantization / serving / diffusion / retrieval` 等标题，相关题摘归并到版本和实际命题。#24/#37/#42/#69/#113/#138/#206/#211/#267/#280 的原件证据与停止条件在 §4。范围排除不仅以主题名决定：#57 精确 [v1 PDF](https://arxiv.org/pdf/2401.14530v1) Figs. 2–4/Table 2 是模拟固定奖励转移与提示条件下的选择变化，未能把模型的环境学习从提示历史分开，不据之建立通用 agent 奖励逆转规则；#133 [v1](https://arxiv.org/html/2401.14688v1) Tables 1–2 是中英文检索/生成的汇总，语言编码器、训练数据及评估条件捆绑，未见独立可复用的新条件接口；#189 [v1](https://arxiv.org/html/2401.14840v1) Tables 2–7 是 ECG 和小模型加密计算的防御成本，不外推为基础模型服务约束；#254 [v1](https://arxiv.org/html/2401.15006v1) Tables 3–6 是 Hindi 指令微调与翻译基线的地方性方案，不证新预训练或生成接口。法域摘要及分子主题维持原范围排除。
- 重要修订 #351 `2305.15260v3`、#369 `2307.07164v2`、#400 `2310.02998v2` 分别加入多源与成本、同任务标签消融、同稀疏率新模型与层预算控制；旧母事件和具体本窗差额见报告 §4。#469 `2401.14196v2` 的原家族已经在 01-27 日报 §4 首审，本次只核确切 FIM 勘误。
- 非候选修订：#378 `2308.07610v2` 的图、标注实例和日志提示补充仍限于现有日志解析/异常数据及局部提示设置，不足以增加平台通用可信诊断；#382 `2308.12060v3`、#410 `2310.18628v2`、#437 `2401.03568v2`、#468 `2401.14111v2` 定点核正文、表行与图题，未见改变项目采用的新增对照（不声明图文件同一）；#427 `2312.08463v2` 仅保留有限 MARL 历年评测样本解释，不外推 LLM Agent。#430 `2312.09631v3`、#449 `2401.09972v3` 的所核版本差额未带来新的可比控制。#423 [安全综述 v2](https://arxiv.org/html/2312.02003v2)对比[精确 v1](https://arxiv.org/html/2312.02003v1)只检查防护图题、分类及聚合边界；所核文稿未提供新增受控防御结果，不采攻击方法或可执行内容。
- [CDX](https://web.archive.org/cdx/search/cdx?url=kimi.moonshot.cn%2F&from=20240127&to=20240201&output=json&filter=statuscode:200&fl=timestamp,original,digest)用于 01-27～02-01 定点恢复：Kimi 主页有 01-29 14:37:43Z 壳和 01-31 近邻，旧平台 Blog、智谱 Research、文心 Blog、MiniMax Blog 和旧主站无 200 快照。01-29/1月29日 配模型、技术、训练、推理查各官方域，未得到当日技术正文。Kimi 当前平台 Blog 最早可见日期为 2024-05-29，回顾明确开放平台为 01-31；MiniMax 公司记事仍只到月。按 §5 的定日正文或同期列表恢复，不用访问失败填历史覆盖。

## 独立日级范围核对

- 独立复算 [02:03:55Z 原榜](https://web.archive.org/web/20240129020355id_/https://arxiv.org/list/cs/new)为 471 个唯一 ID、280/29/162；SHA-256 `668dd925aff8c6347a26e32c65e6b59e5418b718007bfc5f04ce2e0f07a20c14`。全部 14 个候选身份、栏目和精确版本同榜；宽列表不转成全文队列。14 个材料的实质证据由[两项写前](INDEPENDENT_BOOKS_PRE.md)和[其它十二项](INDEPENDENT_EVIDENCE.md)覆盖；[书稿写后](INDEPENDENT_BOOKS_POST.md)已核实际两章改动。
- 分层核非候选：#54 原榜摘要为特定法域文本摘要；#112/#118/#179 只查身份、分类和范围，遵守 AI for Science 暂缓。#133 同时更换训练数据及双语模块，原 v1 Tables 1–2 无法把收益归因独立设计；#254 v1 Fig. 2 有同数据的 LoRA 对照，但其可用结论受特定 OpenHathi、英/印地 FLAN 切片和评价控制限制，未提出另一个独立设计选择。#378 v1/v2 查诊断方法主体、表头与同类日志人口；#427 v1/v2 查历史 MARL 结果协议，不作 LLM 运行时结论；#423 只查防御分类与证据角色，没有新增受控防御结果，不审操作。其它无信号排除保持作者有界切片，不宣称逐项正文复核。
- 复算 OpenAI RSS 的 1,441 项，01-25/01-31 间本窗无条目；Meta 官方 Jan 29 的 Code Llama 70B 确为三角色版本公告，而后出技术报告不回填。Qwen 与 Anthropic 只按实际可见日期停，Seed 按可枚举年度实体和末页重验。仅 SliceGPT 有实际 OpenReview 触发；核原日榜及当期查无原稿记录的具体分工，公共 403 或空 CDX 都不证明没有早稿。Google 的 Universal Predictors 另有明确 01-26 机构线索，两者仍不作日期/覆盖正证。其余机构外部缺口继续按实际来源与恢复条件列明；混元不恢复。
