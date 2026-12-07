# 12/26 独立原始窗口与停点

检查时间：2026-10-02T18:13:55+08:00。窗口：[2025-12-25T09:00:00+08:00, 2025-12-26T09:00:00+08:00)。

本日启动重读AGENTS、RESEARCH_CONTRACT、RESEARCH_SOURCES每日与arXiv主题组、REPORT_CONTRACTS、CODEX_RESEARCH_PROMPT、ROADMAP。本日旧checkpoint不存在，为新建；未从前日结论套完成。固定原始目录按本窗重新比较的逐行邻接见[原始摘录](../daily-20251225/DISCOVERY.md#固定官方目录的原始邻接摘录)，只复用原始目录段，不复用前日候选/评分/验收。14源的具体本日判断保留在README覆盖表。

## 本日实际补检

官方域日期查询三组：openai.com/research或anthropic.com/research + December25,2025；deepmind.google或research.google + December25,2025 language model；qwen.ai或hunyuan.tencent.com或mimo.xiaomi.com + 2025-12-25。搜索返回community.openai.com等非机构研究内容，未用于原始正面证据，不当零。原始历史接口有限恢复失败的事实仍适用，但本窗独立隔离，不把此前结果当本日零。

arXiv官方advanced三组title OR：
1. large language / LLM / MoE / Transformer / GPU：80项；
2. vision-language / world model / vision language action / diffusion / multimodal：42项；
3. agent / RAG / memory：44项。
共用submitted_date_first=2025-12-24至2025-12-26、cross include、size200,start0、order=-announced_date_first。三组均实际无next，交叉未归并，不报166唯一候选。提交窗仅恢复身份，不等于公开窗。含Lorentz transformation、材料memory、医学/农业领域套用等过宽条目，标题明确者范围关闭，不强制完整宽库存阅读。

实际相关潜在线索保留（2512前缀）：21859 TimeBill、21852 KL estimators、21835 LOIP、21651 1bit output alignment、21571 nncase、21487 disaggregated expert scheduling、21326 eval noises、21017 key answer tokens、20967 spot fine-tuning scheduling、20953 heterogeneous spot GPUs、22288 Co-GRPO、21815 high entropy multimodal、21734 Knot Forcing、21714 AstraNav-World、21446 dUltra、21336 uncertainty diffusion paths、21276 GriDiT、21268 attention supervision、20963 diffusion generalization、22280 Valori、21757 code optimization agents、21708 MoRAgent、21627 AstraNav-Memory、21567 decision-theoretic memory、21302 AndroidLens、21024 policy-conditioned policies、20957 One Tool。安全/反证身份21818 code injection、21250 CoTDeceptor、21008 GateBreaker、21220 RoboSafe一并保留，未降分或删掉。仍待日期确认后贡献/精确正文，不先记入候选。

官方月身份表有限补检：cs.CL TimeBill实际在entry758，读取752至770相邻相关标题，新增21911 sparse verification、21919 SWE-RM、22087 Context as Tool、22208 Moxin、22322 SmartSnap身份；cs.CV定点Co-GRPO未匹配，未以空find证明不存在。catchup/cs.CL/2025-12-25实际Cache miss。announced_date_first只支持年月、Submitted/OAI字段不提供首公告的原始语义边界已核，不再次请求无效日参数。

## 新发现潜在准入

[Meta AdvGame原始说明](https://ai.meta.com/research/publications/safety-alignment-of-lms-via-non-cooperative-games/)完整题摘已读：顺序生成攻击并防御训练→attacker/defender非零和联合在线RL、成对偏好奖励→需核安全/效用frontier和奖励归因。目录原值December26,2025，无时区/时刻；[arXiv2512.20806v1](https://arxiv.org/abs/2512.20806v1)已打开，Submitted Tue Dec23 22:13:14 2025不能替代首公开。已报root校准潜在增量；无足够落窗证据，不评分、不开无关正文或写Books，也不按顺序训练原理成熟而关闭。

代表性范围负侧：2512.21837 tobacco pest control是领域应用；2512.21697 Dirac equation GPU加速按AI for Science暂缓；2512.21767 spin-ice memory不是模型状态。Jan/Feb前缀datehold身份不归December本窗，不用早Submitted移回。

## 外部安全终态与恢复

本窗未确认当窗候选，不等于零研究。OpenAI/Anthropic/Google/Qwen/Hunyuan历史日目录、MiMo Blog日期及上述arXiv/Meta必要首公开安全隔离：不采用、不评分、不写Books、不支持零遗漏、性能或安全保证。可接受替代为原始历史分页/作者公开记录，及逐ID官方首次new公告或完全落窗的可验证首公开范围；只重开具体源/ID。Meta安全反证不因缺日期降分关闭。

普通可执行作者待办0；独立核验留root，报告进行中。无新增Books采用命题，本窗不制造No Change的已有覆盖成果，作者继续12/27。
# 可恢复目录纠正

本段最终以[ROOT原始恢复段](../daily-20251225/ROOT_ADMISSION_REVIEW.md#可恢复的-blog-范围补正与最终结论)的原始观察更新，而非复用其25日结论：type2本次HTTP200实际18,total45,has_more=true,next20；五置顶12/24 Prover1.5→12/18 Seed1.8→12/16 Seedance→12/02 GRRL→11/27 DA3，后段混合置顶/非置顶至6/25。与Nash15/49不同不能合并成同次响应；本日独立比12/2509至12/2609，采用最新18/45，以下旧15/49只保留恢复沿革。Prover日编码1766505600000不证明准确上线，主体潜在机制由root另处理25，不复制准入结论或挪成本日。

DeepMind page4最新December原文年度回顾12/23，仅既有事件汇总；Gemma Scope2等相邻已知字段仍在本窗之前。Alignment December邻接已恢复，Research主目录缺口独立保留。README撤销可恢复部分过宽隔离，不宣称全源无遗漏。

2026-10-02定点重读[原始SOURCE_STOPS](../daily-20251217/SOURCE_STOPS.md)，按本日12/2509至12/2609独立比较：Seed type2十五项/total49/next20，Dec24 SeedProver1.5→Dec18 Seed1.8→Dec16 Seedance→Dec2 GRRL→Nov27 DepthAnything3至Jul23；type1十八项/total94/next20，两置顶Dec15/Dec2后Oct21至Jun25，不把置顶说成全局排序。两类型分别处理，本窗未在已读邻接中发现条目，不证明机构绝无事件。

DeepMind正确/blog/page/4/二十四条Feb2026至Nov2025，December模型/研究切片原始字段Gemma Scope2 Dec19T12Z、Genesis Dec18T19Z、Flash Dec17T16Z、audio Dec12T17Z、AISI Dec11、UK Dec10、FACTS Dec9；GoogleResearch2025 Blog Dec18/Dec15至Nov12。AnthropicAlignment Blog Dec19 Bloom/Activation Oracles→Dec16 alignment-faking→Dec12 replication→Dec8 masking→November。仅撤销这三个实际恢复Blog部分的过宽隔离；Google publications个体首公开与AnthropicResearch主目录失败不被Blog升格为通过。

ZaiResearch page2实际累计18且没有更多，补漏Dec21 GLM4.7/Dec8 AutoGLM/Dec7 GLM4.6V；release Dec22/Jan14另比。报告覆盖表已纠正。原SCAN相应Blog隔离/严格排序旧表述由本段覆盖，不重复失效接口或复制别日报结论。

## 2026-11-21 补查：12 月 25 日北京时间的具名日期恢复

以 12 月 25 日北京自然日补查，不改原 09:00 小时窗。源站 12 月 25 日美东的假日延期不是北京时间 25 日早先的公告；该早先批次仍按公告规则与具名登记恢复。[2025 专项排期](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/)只给受影响提交范围与计划下界，不单独证明个体实际首公开。

本轮将原 [ADMISSION](ADMISSION.md) 表格 36 个身份和已发现具名 UltraShape、AdvGame 做精确 DOI 复算，DataCite `client-id=arxiv.content`、`query=doi:(完整 DOI OR ...)`、`page[size]=10`，共八组（七组各 5、末组 3），每组一页、身份与请求全部相同。按常规日程的保守下界与正式登记，16 个公告可定北京时间 25 日、8 个定 29 日，14 个跨日。只处理公告归属，不以此确定准入或全球首发。

- 可限本窗公告的 16 个身份：20806、20953、20957、20963、20967、21008、21017、21024、21185、21220、21250、21268、21276、21302、21326、21336。其中 [UltraShape](https://api.datacite.org/dois/10.48550/arxiv.2512.21185) v1 12-24 14:08:38 UTC，最早公告 12-25 01:00 UTC，登记 02:24:33 UTC；推理制品不同于本日论文。Meta 较后目录所列[同题论文](https://api.datacite.org/dois/10.48550/arxiv.2512.20806) v1 12-23 22:13:14 UTC，下界同 01:00 UTC，登记 02:15:41 UTC。后者只允许非操作性的防御评价和有效边界，不处理攻击工作流或复现。
- 跨日集合中 `22208` 公告范围包含 25 日但不能限定；其余 13 个保守最早界更晚，不能截取为 25 日。跨日身份：21446、21487、21567、21571、21627、21651、21708、21714、21734、21757、22208、22280、22288、22322。
- 正常公告批次的同主题查漏、当时作者文档及学校/厂商附加公开仍要分别核实。结果不把没确日的候选、原题摘、不同 versions 或同一家族后续制品混为一体；现有源缺段仍保留。

该段仅记录作者恢复可复查的日期输入，未写报告结论或 Books，尚无本轮日级独立验收。

### 目标日精确登记的四组主题补检

实际以 `client-id=arxiv.content`、`registered:[2025-12-24T16:00:00Z TO 2025-12-25T15:59:59.999Z]`、标题分组、`page[size]=250` 搜索：模型（language model、LLM、Transformer、mixture of experts、foundation model、diffusion、flow matching、state space model）82；系统（GPU、LLM serving、inference engine、kernel fusion、parallel training、KV cache、speculative decoding、checkpointing、tensor parallel、attention kernel）0；Agent（语言 Agent、Agentic、tools、RAG 和 memory）12；多模态（vision language、VLM、world model、VLA 相关全称、text-to-motion/video、multimodal foundation 与 video diffusion）13。非空组各一页、无下一页；跨组 94 个不同身份，82 个标有来源清单关注的分类。题名匹配与登记范围仍只是发现；系统组空不授全系统覆盖、晚登记不由该查询排除。关联条目须在官方原件完成准入，继续用当日相关分类标题与具名一手发布补检。
