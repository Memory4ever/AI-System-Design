# 2026-06-23 增量补查原始记录

本次只补北京时间 2026-06-22 自然日。保留旧 09:00 小时窗、旧 50 候选日期/评分与可核实证据；不重生成。作者 `jun23_supp_author`，独核 `jun23_supp_reader`。按当前 AGENTS、Research/Report 合同与每日来源执行；没有候选配额。

## 日期与首批准入校准

- arXiv 官方 [2026-06-17 假日公告](https://blogs.cornell.edu/arxiv/2026/06/17/attention-authors-temporary-change-to-announcement-schedule-due-to-upcoming-summer-holidays/)已用 curl 实际恢复，[本地原件](./SUP_ARXIV_HOLIDAY_20261030.html)正文说明 Jun19 使 Sunday 新提交公告延至 Monday Jun22 ET。结合 [availability](https://info.arxiv.org/help/availability.html)正常20:00ET、EDT时区，下一新批属于Jun23 BJT；不把该notice外推为replacement/撤回已覆盖。
- DataCite实际GET `https://api.datacite.org/dois?query=prefix%3A10.48550%20AND%20registered%3A%5B2026-06-21T16%3A00%3A00Z%20TO%202026-06-22T15%3A59%3A59Z%5D&page[size]=3` 返回 data=[]、total=0。Jun23正控非空；精确23670的client=arxiv.content/state=findable/registered=2026-06-23T05:23:23.000Z。登记为空不是全源或修订零证明。
- 错误旧式 `/list/cs.CL/2606` 首次404；已改合法 `/list/cs.CL/2026-06?skip=0&show=2000`，CL/LG/DC恢复。月目录仅作有界相关标题线索，不进入逐条待审队列，不把未翻全年目录当作日覆盖。
- [Daybreak](https://openai.com/index/daybreak-securing-the-world/)：官方正文Jun22；[RSS](https://openai.com/news/rss.xml)同canonical guid给 `Mon, 22 Jun 2026 10:00:00 GMT`，即Jun22 BJT。贡献准入：permissive-only preview与能力强化是不同release轴，新版本仍限verified defenders并附scoped controls/monitor/review，改变可交付边界而非仅增加benchmark。拟2+2+2=6；独核已认可有限准入，安全发布边界深入受影响段，不因此遍历全部模型附件。Books待实际比较。
- [Qwen-AgentWorld](https://qwen.ai/blog?id=qwen-agentworld)：潜贡献为受控模拟、充分初态与对照揭示SimRL何时可迁移，不以7域或三阶段recipe本身准入。官方搜索/首页显示Jun22；实际浏览器正文中英均Jun23，DOM published_time=2026-06-22T16:08:30+08:00（reader独立恢复），尚有字段冲突。GitHub开源News Jun24、arxiv v1提交Jun23是不同事件，不能据此搬Blog日期。当前仅潜准入、日期定点恢复中，不作确定当窗候选。

## 窄主题与notice线索

执行日期2026-10-30。查询均限定 arxiv.org，日期字符串 `22 Jun 2026`，按模型/训练（language model/Transformer/MoE）、推理/系统（inference/serving/kernel/compiler）、Agent/RAG（agent/retrieval/memory/tool）、多模态（world model/multimodal/VLA/diffusion）四组检索；另两组纠错查询 `Jun22 2026 correction/withdrawn/revised/erratum language model` 与 `attention/diffusion/robot/agent withdrawn/replacement/revised`。搜索不是公告日期依据；命中回原始abs题摘与版本说明，得到日期分流即停止，不深审窗外全文。

实际原始abs已读：22729（action-only diffusion guidance）、22798（routing密度selector）、23525（SelfCompact）、23670（depth-aware width）、23574（VLA watermark）、23196（task-sensitive self-correction）；搜索也命中旧23521 Concordia。22729/22798/23525/23670/23574/23196标题完整题摘具有主线潜贡献，不因局部机器人/小改动泛化排除。当前v1均提交Jun22 UTC，结合假日/正常公告最早界都不可能Jun22 BJT首次arXiv公开；23670另有登记同日上界。23525当前为v2 Jul10，修订信号已注意但不属本窗。未见当窗纠错/withdrawal信号；不声称全站notice完整召回。

## 机构来源实际停点

已访问清单全部13机构原入口。下列是恢复层，不是最终覆盖结论：OpenAI发现Daybreak；Qwen发现上述日期冲突。Hunyuan动态页已实际IAB核查“全部”列表，2026-07-06→05-21夹住本窗，无6月条目。Z.ai Research可见08-14→06-16→05-20；ERNIE Blog首项05-09，后04-30；Seed public_papers第1页1–20/247可见06-30→06-19→06-11，未把化学AI-for-Science条目入候选。DeepSeek changelog已恢复，待记录具体边界。MiMo页面可读待抽取日期；MiniMax中英Blog解析仅壳，Agent目录可读待取06月边界；Moonshot旧Blog仅到2025，需精确隔离历史目录覆盖；Meta空正文与GooglePubs日目录不足需隔离，不授已检查零命中。

### 本轮最终窄处理（19:38 BJT后保存）

- 七主题的其余三组实际查询是 `22 Jun 2026 (GPU OR parallel OR communication OR scheduling)`、`22 Jun 2026 (attention OR pretraining OR quantization OR optimization)`、`22 Jun 2026 (compiler OR runtime OR distributed training OR accelerator)`，均限arxiv.org；并未扫描其余日期。新增原始abs实际读23406 HyperQuant（非新量化数字就准入）、23087 FlowTrain（异构producer/consumer与module parallelism有潜贡献）、23113 GOOSE challenge（既有encoders/decoder/weighted ensemble和任务指标，不改变基础模型机制；前N）、22984 spin glasses（AI-for-Science暂缓；前N）。前两项提交均Jun22UTC，按最早公告界窗外，故不进一步投入证据审阅。BluTrain24780仅搜索线索，Jun23提交，未当作已审全文/本窗材料。
- CL月份有界相关标题导航仅取ID205xx/206xx临近边界：20527 StylisticBias、20571 Less is More、20572 Linguistic Steering、20632 Post-Training Recipe、20650 EmoInstruct-TTS、20691 Domain Ontology、20696 MindAlign。仅标题导航，未计完整题摘筛选；没有把七条变逐项关闭队列，更未把月份2000条称本日命中。
- [A24官方全文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/deepmind-a24-research-partnership/)核心四段已读：创作者合作、反馈、未来工作流，没有已公开模型机制/评价条件，贡献前N。Google Research [六月单页](https://research.google/blog/2026/06/)实际12条6/30至6/03，相关日期6/24→6/16夹住Jun22；GooglePubs仅年份，历史日段仍隔离。DeepMind目录的搜索可见6/25与6/15不替代全Pubs日界。
- Seed五实际官方topic URLs：`/en/blog_list/foundation`（6/23→6/19）、`visual`（7/08→4/23）、`audio`（7/20→4/09）、`ai-infra`（首项2025-08-14）、`frontier-research`（7/07→2025-12-02）。实际读到各自窗口前边界停止，不检查无关旧论文。
- DeepSeek完整changelog日期4/24→7/31；MiMo Paper日期6/29→3/13；MiniMax中英Blog用curl恢复实际HTML `<article>/<time>` 而非沿web壳判空，7/31→6/09→6/01夹住Jun22，英语Jun9精确13:43Z与中文一致。MiniMaxAgent目录首日期9/19，不能继承旧记录声称6月已全部恢复。
- 官网定点搜索实际按源分组：OpenAI/Anthropic/Meta用June22/Jun22研究/model；Qwen用2026与06-22；DeepSeek用2026与06/22；Moonshot官方域及GitHub/MoonshotAI用2026与June22；Research Google用2026与June22；Seed、ERNIE、MiMo与MiniMax均用2026-06-22/2026/06/22/June22/Jun22同义。结果只OpenAI与Qwen有确定/潜在相关发布；搜索结果出现MiniMax用户站点及OpenAI Community等非机构材料，范围前排除且不作官方证据。未从未命中推导历史目录完整；Anthropic/sitemap lastmod也不是公开时间。
- Qwen日期冲突原字段已由独核实际DOM恢复；作者实际中英切换前中文AX同样Jun23，reader英文仍Jun23。shell精确原页仅返回应用壳，已引用JS的窄检索没有得到可审计article payload；没有继续遍历站点包或假设meta优先。当前隔离，待官方纠正或可信同identity发布时间/历史原公告。潜贡献不是被降为N。
- Daybreak仅采用有限release机制分责，未转录benchmark。Books上下文、Ch71/73交接与Ch72实际段已读：Ch72规范/人口判定、安全效用独立回归、拒绝行为≠身份认证、补丁公开≠实例替换四处承载本次命题；无具体新增差额，NC。未改书，不需要制造PRE/POST。原件与RSS已保存，正文候选+证据已推进；待非作者日级验收，不自行complete。

剩余外部来源限制已逐源融入Report第2/5节，不另建平行状态账本；这些切片不授正面Coverage。旧50与其日期/评分/证据块本轮未重审或改写。

旧日期保护：启动时git status未列本日README；已从当时未变化的`git show HEAD:papers/2026/06/23/README.md`保存[补查前精确原档案](./baseline-before-supplement-20261030.md)，不是重建候选。两者SHA256均`ce392bb829d12c8e57fac5725e1e39934cca9b8ce58af977f474d3fbbb356d40`，Report显式引用`冻结候选日期`。删除新行前意外空行使51项保持同一候选表。V3当前校验通过，限定diffcheck通过；机器通过不代替DAY。
