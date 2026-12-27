# 2026-11-01 Daily 原始研究记录

窗口：BJT 2026-10-31；作者 nov01_daily_author；唯一 reader nov01_daily_reader。启动时本日目录不存在；既有工作树修改（含其他日期）不触碰。AGENTS 与当前适用四份合同/Prompt、ROADMAP 已完整读取；State 只读取当前路由。using-agent-skills 用于范围与验证约束，本次不实现代码。

## 发现层（进行中）

2026-11-04 实际请求原件保存在同目录。curl 返回码：OpenAI research 列表403（web工具成功恢复）；其他首批入口200。200不表示可读目录：Meta仅脚本壳，Qwen与Hunyuan需动态恢复。不得把这些壳记零事件。

- OpenAI 官方 `/news/research/` web可读的首页按Nov3、Nov2、Oct29、Oct26、Oct23、Oct21、Oct19排序，跨越本窗；无Oct31。原始curl文件为403，不用于证明列表内容。当前页面无本窗撤回/纠错信号。
- Anthropic `anthropic.html` 最新Nov2→Oct27→Oct23→Oct20，首页已跨本窗；不读取与本日无关的正文。
- DeepMind `deepmind.html` blog首页到Aug2026；顶部置顶Genie4并非按日顺序，逐项恢复相关October页日期后才能关闭。
- Google `google.html` 为year2026 + language model查询当前第1页，仅年字段，不证明首公开日；宽列表不转为本日候选或逐篇Methods队列。
- Meta `meta.html` 原始200但正文无可读列表，待替代官方入口。
- Qwen `qwen.html` research壳；旧qwenlm首页明确已迁移qwen.ai，不能用2025旧页授2026覆盖。
- DeepSeek `deepseek.html`官方changelog由2026-10-17下接09-10，未见本窗事件；首页导向该公告。模型页不因有旧模型反复重审。
- Moonshot `moonshot.html`组织research/infra导航有K3、FlashKDA、MoonEP等；仓库updated不是发布日。平台blog为旧2025目录，待有限官方新发布检查。
- Z.ai `zai.html`首查官方Research全部、时间排序，最新2026/08/26，下接08/14、06/16；首屏跨窗，停止，不遍历旧条目。
- Seed `seed.html`论文目录按Newest→oldest，page1/13，最新Oct25 Recycler，下接Sep28；无需遍历旧247条。`seed-blog.html`为不可读壳，需恢复实际blog列表。
- ERNIE `ernie.html`中文Blog page1，最新2026-05-09、04-30，下接旧文；未见本窗。
- MiMo [`mimo.html`](../../../../2025/08/02/_sources/mimo.html)含8篇Paper（最新June29）与15篇Blog标题；blog无日期，要恢复当前相关文章日期后关闭。
- MiniMax `minimax.html`与`minimax-zh.html`中英研究列表最新Oct22/Oct19，下接Aug13；[`minimax-agent.html`](../../../10/_sources/daily-20261030/MINIMAX_AGENT.raw)最新Oct29 notes05，下接Oct27，已跨本窗，未见本窗。

## arXiv 窗口边界

`availability.html`原件明确Sunday–Thursday美东20时公告、Friday/Saturday无公告；包括new、replacements、withdrawal notices、cross-lists与journal refs。Oct31 BJT为周六，常规批次为空。时区换算只解释日程，不给date-only文章补时间。

`cl.html`/`ai.html`是Oct月页前50，仅导航；`cl-tail.html`为3301–3346、`ai-tail.html`6501–6559，仅月尾cross-list标题的有界查漏，不是日公告证据；无逐条全文义务。`cl-day.html`尝试/list/cs.CL/261030返回404，此URL不是有效日列表形状，不称材料不存在。`cl-nov.html`recent用于实际公告组核查，待读。

[`arxiv-status.html`](../../../10/_sources/daily-20261030/ARXIV_STATUS.raw)仅当前状态，不支持历史Oct31无例外断言；`arxiv-blog.html`为例外/维护有限检查入口，待读。不得据周末规则宣称全球无首次公开或把月尾标题当N；如有本窗例外则按主线主题局部恢复。

## 本轮收口（2026-11-04 22:50 +08:00）

上面的“待”保留初始执行状态，以下为实际解决结果，不能将旧待办读成当前缺层。

### arXiv实际边界

本日实际请求`https://arxiv.org/list/cs.<分类>/recent?show=2000`。CL保存为`cl-nov.html`，AI/LG/DC/CV/RO/AR/PL/OS/PF/IR/MA保存为`<小写分类>-recent.html`。12类实际日组均从Fri,30 Oct直接跳Mon,2 Nov，无Oct31组；OS Nov2组无条目不影响边界。页面的他日材料不入本窗池。月首/月尾页只作导航查漏，不授日级证据、不产生逐篇待办。

`maintenance.html`实际官方Oct21公告解释Oct28维护暂停当晚公告，恢复Thursday Oct29 20:00EDT（BJT Oct30）。因此没有把维护期间批次推到BJT Oct31。`arxiv-blog.html`首页最新Oct21到更早，当前status仅辅助，不用作历史零事件保证。已覆盖主线LLM架构/训练/优化、推理/调度/通信、Agent/RAG/记忆、生成/World Model/VLA与编译kernel诸主题的公告批次边界；无当日批次，不为每个同义词发空查询，不重扫窗外全文。轻检未出现本窗特殊公告、撤回/勘误或重要修订信号；并非证明全球其他渠道没有首公开。

### 本窗明确排除 N1（唯一已确认日期、完整核心说明的条目）

[Speeding up planning decisions with AI](https://deepmind.google/blog/speeding-up-planning-decisions-with-ai/)：`dm-planning.html`实际published=2026-10-31T09:00:00+00:00，BJT Oct31；modified=2026-11-02T09:55:11.306245+00:00，仅字段变化不证明重要修订。完整核心已读：PlanAssist验证文档/建筑图、检查政策与遗产约束、生成带引用草稿、规划官员终审；三地pilot作者报告householder assessment时间降低58%、70%以上报告无需编辑获批，本次新增12 councils/12月Beta。

具体贡献判断：旧有流程在扩展beta中获得业务任务局部效率数字，但本次并未给出新增执行机制、可比质量—资源边界或新失效条件来改变本项目设计选择；“扩大用户范围+效果数字”不够准入。不以缺新模型/摘要缺细节单独排除，不把人工审批等成熟原则计作新命题。贡献前N、不评分、不入候选或Books；reader R2已真读原件通过。无可见本窗撤回/纠错/安全约束变化。DeepMind置顶Genie4精确页`dm-genie.html`为Oct27（modified Nov3并非自动修订事件），不因月字段或置顶误收。

### 动态目录与替代入口

**Hunyuan实际CUA原始观察转录。** 本日HTTP同源publicList404不可用；`hy-api-js.html`确证真实接口/POST形状，但失败响应不支持列表。按来源要求改用Safari原生UI（浏览器控制inventory无browser；IAB unavailable后选择现有Safari、新开标签，不覆用户页）。实际URL `https://hunyuan.tencent.com/research?page=1`；AX在`research all list`显示“全部/论文/模型”，全部13条如下，页上无下一页/更多按钮；顶部featured前4与之重复、不加数量：

1. 2026-11-04 Hy4 正式发布
2. 2026-11-02 Hyra 2.0：自动化科研的下一步
3. 2026-09-22 Hy Image3.5 preview 发布：为专业创作提供高性价比模型
4. 2026-09-22 当大模型强化学习走向规模化，Batch Size Scaling 有什么不一样？
5. 2026-08-28 Hy4 preview 发布
6. 2026-08-11 From LR to ELR: A Better Heuristic for Pretraining Dynamics
7. 2026-07-21 Hyra: 简单有效的科学发现智能体
8. 2026-07-06 Hy3 正式发布
9. 2026-05-21 Hy-MT2：面向实际应用场景的高性能多语言翻译模型
10. 2026-04-30 Real life is where context gets hard
11. 2026-04-23 Hy3 preview : 混元大模型重建的第一步
12. 2026-02-13 Stabilizing RLVR via Token-level Gradient Diagnosis and Layerwise Clipping
13. 2026-02-03 Learning from context is harder than we thought

仅授此本日实际暴露中文All范围，无Oct31记录，不用别日副本。CUA工具会话保留实际AX，本文是其文本转录而非声称截图落盘。浏览器可读All恢复完成，未遍历旧正文。

**Qwen。** `qwen-7242.js`确证retrieval和research config入口，`qwen-js.html`确证type=qwen_ai/language=en-US为主页真实调用。`qwen-list.html`40项全部解析extra.date，最大2026-09-20；`qwen-zh-list.html`中文补查须独立解析。`qwen-config.html`真实research.research-list为60项，最新2025-12-23，仅旧研究类目录；不能授2026 Research完整覆盖。实验type=research/qwen_research的空数组不作零证据。没有拟准入条目；2026研究类目录缺额单独隔离，待官方当窗完整目录/带公开日期记录恢复，只重开受影响项。

**Google/Meta。** `google-blog.html`官方Google Research Blog page1/136按日期最新Oct27→Oct23→Oct21，跨窗停止；`google.html`year2026+language model当前第1页11条仅年字段，无法恢复本窗首公开切片，不能把11条转为Methods队列或当日排除。Google Pubs历史日切片隔离。Meta Research原始壳+web无可读行，Safari实际HTML仍空，无正文；`meta-blog.html`替代官方Blog首屏含最新Jul27/Jul21/Jul9且有Next，不能覆盖不可读Research历史目录，精确隔离其缺额，不授无遗漏。

**其余。** `moonshot-news.html`当前Moonshot官方首页Latest Research最新Oct24 K3.1 Pro→Jul16 K3；结合组织Research导航及旧平台blog，没有本窗发布线索，未把updated当新事件。`moonshot-research.html`尝试kimi.com/research只返回产品客户端，不用于覆盖。`seed-research.html`为真正Blog & Publication首页，Blog最新Aug5→Jul31、论文最新Oct25→Sep28，停止；`seed-blog.html`错误路径壳不作证据。MiMo官网Paper8项最新June29，Blog当前首条[`mimo-repetition.html`](../../../10/_sources/daily-20261030/MIMO_TOOL_REPEAT.raw)实际Sep27；同一官网[`mimo-data.html`](../../../08/_sources/daily-20260801/mimo-4752.js)路由frontmatter保存long-horizon June10、TileRT June8、inference May30、repetition Sep27。[`mimo-blog-index.html`](../../../../2025/07/_sources/daily-20250707/mimo-blog.html)实际是旧MiMo-V2-Flash Dec16,2025页面，不是新列表；[`mimo-model.html`](../daily-20261110/mimo-v26.html)与slash是无日期产品壳，不作Oct31事件证明。当前Blog仍有无日期项目，无法把它们排为Oct31零事件；仅把未恢复的无日期条目作为日期切片缺额隔离，不授正面采用。其余已读目录均已在发现层记录真实停止位置。

### 外部保留项（不授正面覆盖/证据/Books）

- Google Pubs：当前year+主题页可读但无首次公开日，缺BJT Oct31官方日期级目录或该窗新增清单；不要把当前年导航作当天新论文。替代可接受：官方带公开日期的目录快照/作者原始公告。恢复本条，不重扫整年。
- Meta Research：HTTP/web/实际Safari均无可读目录；Blog替代只是当前有限导航，缺本窗Research可读快照。恢复有日期的官方研究目录/公告后局部重开。
- Qwen：主页40项及旧research60项已实际取，缺2026 Research完整日期切片。允许官方当窗目录/带公开日期条目替代；空数组、旧目录与搜索零不授零事件。
- MiMo原V2.6产品壳日期缺口已由下方实际官方Model Release解决，撤出终态保留。未实取的其他Blog不能写成实取失败，也不生成泛化材料请求。

### 最后有界差额

中文Qwen `qwen-zh-list.html`实际40项，extra.date最大2026-09-20T20:00:00+08:00，与英文当前暴露范围一致，无Oct31日期。Seed首页五个blog类别不是All，reader指出后按原页真实href逐一请求：`/en/blog_list/foundation`最新Jun23 2026、`visual`最新Jul31 2026、`audio`最新Aug5 2026、`ai-infra`最新Aug14 2025、`frontier-research`最新Jul7 2026。原件分别`seed-<类别>.html`，均Newest→oldest且首条已早于窗，未重扫旧正文或重审已有有效来源。该差额已实际闭合，不留普通源扫描待办。

reader指出DeepMind月字段不足后，只批取本首页其余8项October链接的实际published字段（非全文Methods队列）。精确原字段：`dm-carbon.html`2026-10-28T17:00:00+00:00（BJT Oct29）；`dm-forest.html`2026-10-22T14:30:00+00:00（BJT Oct22）；`dm-antimicrobial.html`2026-10-15T16:00:00+00:00（BJT Oct16）；[`dm-singapore.html`](../../../10/_sources/daily-20261031/GOOGLE_SCAM.html)2026-10-14T02:00:00+00:00（BJT Oct14）；`dm-argon-safety.html`2026-10-13T18:00:00+00:00（BJT Oct14）；`dm-argon.html`2026-10-13T16:00:00+00:00（BJT Oct14）；`dm-argon-robotics.html`datePublished=2026-10-13，仅日期不补时间；`dm-embedding.html`2026-10-06T16:00:00+00:00（BJT Oct7）。连同Genie/PlanAssist共10项：唯一Oct31是已校准N1。不以旧邻日报结论代替本次原件。

MiMo定点补检恢复官方[模型发布](https://mimo.mi.com/docs/zh-CN/updates/model)，本日HTTP200原件`mimo-official-releases.html`及web可读正文核：最新事件2026-09-22 MiMo-V2.6系列（含Pro/Flash/UltraSpeed），下接2026-06-02 ASR、04-23 V2.5/Pro/TTS、03-18系列；页面更新日期Sep22。此实际官方日期表解决当前V2.6产品壳的归属，不使用搜索第三方Sep21日期、也不把更新时间当首次公开时刻。官方页没有本窗发布/重要修订信号，停止，不重复读旧模型技术正文。此前泛称“其余产品页实取无日期壳”不准确：实际请求过的无日期壳只包括`/mimo-v2-6`、slash变体和错误`/blog/mimo-v2-6`；其他首页Blog只是导航/已解析route frontmatter，不称它们实取失败。无必要日期保留项继续悬挂，不授超出所查当前官网Paper/Blog/发布表的完整历史保证。

## 当前停点

贡献筛选完成0候选、1具名N；无评分、无Books写入或“已有覆盖”假认领。中文Qwen/Seed五类及来源表已同步，reader R3 DAY通过。2026-11-04完成态已实际保存，作者整稿自读与最终机器检查后交唯一reader一次actual FINAL，结果见REVIEW末节；普通研究工作0。保留GooglePubs/MetaResearch/QwenResearch三个精确外部缺额，不授其正面覆盖/证据或Books。不创建Weekly、不改共享State与Books。
