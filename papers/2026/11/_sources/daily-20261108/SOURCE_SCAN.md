# Daily 2026-11-08：本窗来源与筛选依据

执行：2026-11-08，北京时间；窗口仅2026-11-07自然日。作者 `nov08_daily_author`。只操作本日README及本日_sources；既有大范围working/index修改未动。已重读AGENTS/当前Research与Report合同/Prompt/每日来源说明与主题边界/ROADMAP/当前checkpoint；旧Daily仅定点复用TCSExam已公开身份，不继承旧候选或规则。报告文体依当前仓库合同；可用工具中无个人写作检索接口，不声称已取得个人风格样本。

## 入口、原件与停止范围

`WEB_DISCOVERY_B`～`G`、`WEB_*RECOVERY*` 为本次公开网页工具真实返回，含查询URL、抓取说明和读到的原始行；不能将其搜索/爬取时间替代材料公开日。`.raw`/`arxiv-*.html`为本次官方原始响应。网页工具部分只返回所请求行段，以下只声称实际已读范围。

| 来源 | 本次实际入口及停止依据 | 当窗判断 / 限制 |
| --- | --- | --- |
| SRC-OPENAI | Research→Research Index；B内index前9卡Nov06→Oct26，Load more之前停止，最上条Nov06 BioBasicsBench | 未见Nov07相关卡；不把旧安全研究/产品卡重列为当窗事件 |
| SRC-ANTHROPIC | C/D内Research的Most recent部分，Nov06两条→Nov05→Nov04→Nov02→Oct27 | 没有Nov07卡；featured和列表不是两份材料；Nov06 memory不重审，Science条目不借评价owner回流 |
| SRC-GOOGLE-AI | D/F：DeepMind Publications最新Oct27、News当前Nov月份卡；Omni1.2原页Nov05，另Science卡不纳范围。Google Research Blog第一页Nov05→Oct05，页1/136停止。`googlepubs.raw`只读默认第一页1–15/11657，按publication year出现2027/2026，而非公开日；E与WINDOW_QUERIES的精确Nov07站内索引补检未恢复日期切片 | Blog/DM所见无确认当窗贡献；Pubs日级切片仍未知，不能用15条年序目录或空搜索证明Nov07零命中，隔离此来源片 |
| SRC-META-AI | 原Research页本次web空/CLI只壳；本次从Blog到Publications的官方results路径，`meta-pubs.raw`实际读到24卡：首Nov04 GSLM2、Oct20 retrieval、Oct19 on-device后Oct14及历史混排；Blog当前第一页Jul27及以前，有Next | 不沿用旧平台限制。所见无Nov07条目；默认publication页不是可靠逐日排序且有Next，Nov07相关发布片不授完备覆盖。未逐页扫历年，保精确日片缺口 |
| SRC-QWEN | qwenlm首页明确指向qwen.ai；新Blog空壳后从其本次公开JS [`qwen-7242.raw`](../daily-20261101/qwen-7242.js)定位 `/api/v2/article/retrieval`，依站点原调用传 `type=qwen_ai&language=en-US`；`qwen-retrieval.raw` success=true，data只含articles共40，逐条核extra.date，最大2026-09-20；没有分页字段。旧page_config返回500原存，不用该失败推零 | 本次完整返回集合内无Nov07；不以空首页或旧GitHub博客替代当前入口，不声称40条穷尽所有渠道 |
| SRC-DEEPSEEK | B主页→F官方news双目录；当前动态首Sep10、研究首Jun24，页面均向旧日期推进，在可见旧段停止 | 所见无Nov07；初始api-docs/news路由实际回首页API说明，不算新闻覆盖依据 |
| SRC-MOONSHOT | B官方Blog26条最新2025-11-07；`moonshot-gh.raw`updated排序per_page100实际43仓库，完整本次返回。只对Nov07 push的TCSExam/Kimi-Vendor-Verifier定点开窗内commits及core diff；kimi-code末pushNov06不再重审 | TCSExam重要修订P；Vendor两README分数更新N。仓库pushed_at只作事件线索，候选另做同一公开default branch联合日期核验 |
| SRC-TENCENT-HUNYUAN | 不发本次请求、不换浏览器/API | 既有记录中的CUA平台明确停止限制；这是受阻，不是本日已检或零命中，首查Research“全部”目录仍隔离 |
| SRC-ZAI | B/D网页超时后本次CLI原件`zai.raw`：Research全部、时间排序，当前首15卡Aug26→2025Dec09，查看更多之前停止；E发布说明首Aug26 | 当前有界切片无Nov07；网页超时已由原始HTML恢复，不沿用失败结论 |
| SRC-BYTEDANCE-SEED | B Research及Publications Newest→oldest第一页1–20/247，1/13页，最新Oct25即早于窗口；首页featured SeedRealtime无日期，另定点打开官方原页确认Aug05（UNDATED_ENTRY_RECOVERY） | 按排序越过窗口停止，不扫13页旧论文；没有当窗条目 |
| SRC-BAIDU-ERNIE | C Blog→F Research All，featured Nov05→May09及以下16可见卡，View more前停止 | 当前所见无Nov07；页面同时有无结果模板，不把它误作查询零结果 |
| SRC-XIAOMI-MIMO | C/D主页8篇Paper/15条Blog目录；相关最新Blog工具重复原页Sep27、V2.6内页Sep22（UNDATED_ENTRY_RECOVERY）、Code Jun10、Inference May30、UltraSpeed Jun09。新材料研发卡标题明确Science范围外未深读 | 所见相关入口无Nov07；首页undated卡已定点恢复必要日期，不扩旧论文或Science案例 |
| SRC-MINIMAX | C中英Research可见14/15卡；最新Code Mini App Oct22、M3.1 Oct19；Agent Techblog完整可见日组首Nov05→Oct29→Oct27→Oct26→Oct25→Oct20→Oct08→Sep22→Sep19 | 所见无Nov07；中英同家族去重；旧文章不成为待审队列 |
| SRC-ARXIV | 原始`arxiv-rule.raw`及C官方availability：美国东部周日～周四20点公告，周五/六无公告，包含replacement/withdrawal/cross-list。Nov07 BJT周六对应Nov06美国东部无公告。12个官方recent分类入口本次最高日期段均Fri6Nov；只看日期段，未读旧50项成逐项队列。WINDOW_QUERIES保本日日期+主线术语补检，返回旧Nov02线索，非Nov07公开证明 | 本窗无常规公告批次/无已确认例外线索；不把周五提交稿或列表旧论文带入。此规则不保证作者站/GitHub无独立发布 |

arXiv主题范围：模型/表示/Transformer/MoE/学习优化；训练/后训练/并行通信；推理/KV/cache/kernel/编译与调度；多模态/生成/world model/VLA；评价/可靠性与Agent/tool/RAG/memory/多Agent。没有本窗官方公告段时，以公告规则和12入口日期头完成日历检查，未执行旧日期分类主题池筛选，也未跑月级DataCite抓取。没有触发会议或每周组扫描。

## 唯一家族、准入校准与代表N

- P1：TCSExam `29e5ae6c70cf7268cd38de5cf59f4e08507b1ff6`，本次只收评价正确性/目标定义修订。原约束“kernel/scorer接受即可声称目标完成”→原固定predicate允许空图的vacuous满足、现加入非空条件，并明确固定scoring reference/条件性证明目标→必须分别核目标语义与实际接受合同。不是科学结果或新benchmark条目数准入。Design Delta3仅给实际accepted predicate纠错，Reach1为评价组件，Durability2为可复用失效边界，总6。具体正确性变化触发窄深入，而非6分默认深审。root已实际读完整core diff并通过此准入范围。
- N1：Kimi-Vendor-Verifier `3478197987b82123695a905af6788de574e4e525`与`7b938c38bbd89c2404a9ed5e7cb40da8079206b4`（两README语言副本）仅新增供应商行、填TBD和更新分数；没有新验证协议、机制、对照/运行条件或安全约束，不因模型部署主题关联而准入，不评分、不中转数值。root已实际校准代表N；两commit同一更新家族。
- 窗外材料只作日期排除，不计本窗候选、不追加全年恢复队列；来源卡身份与日期保在上述本次原件。不把任一原始目录总量称为本日论文数。

## TCS本次事件日期：有限联合，而非commit日期冒充公开时间

已知同一公开项目身份见前日报告SRC-MOONSHOT（当时已访问suite；这里只复用公开身份，不重Methods）。本次`moonshot-gh.raw`官方repo对象为private=false/default_branch=master/created_at2026-11-03T07:32:03Z/pushed_at2026-11-07T12:13:21Z；精确窗内commit列表仅29e5，committer记录2026-11-07T11:08:09Z；本次官方公开commit页可读，`TCS_CURRENT_MASTER.json`确认default branch当前确为同SHA，没有后续SHA或日期冲突。以同一既有public项目、精确当前分支身份及这组提交/推送界限定Nov07修订事件；不称全球首发、不编造精确公开时刻、不将pushed_at改名actualpubtime。

恢复过程限制原样保留：未认证Events/tree API本次额度403，Activity只返回壳；没有反复请求。曾错误假设分支main，单次返回422，已由原repo对象更正为master，仅做一次实际默认分支定点核。失败不替代上述正面组合，也不隐去失败记录。

## P1最小证据闭环与Books决定

本次精确16文件diff原件`tcs-change.raw`全部core已读；只顺着实际纠错域补读，不遍历Lean库/所有环境/运行实验：

1. `TCS_BASIC.json`：WellFormed包装wellFormed，后者新增`decide (0 < G.n)`；submission_lower的存在量词要求该谓词。旧空range上的all为真，正的上界N不等同于对象非空，这是本次代码的静态语义推断，未展示可执行利用/实验通过率。
2. `TCS_score_py.json`196–199把提交fixed part与image-owned reference作去注释/空白匹配，`TCS_judge_json.json`绑定claim头的WellFormed。score244的min_n只约束声明上界N，256–278编译与axiom审计后判分；因此旧min_n=1并不能替代G.n非空条件。修订同样改tests/reference的predicate，核对的是实际消费而非只改教学模板。
3. diff同时将cage instruction的current literature record表述改为fixed scoring reference；negations任务改称formula-size/给定hypothesis；qma明加q'=q、qQ=n且题目说明保条件性。只承认这些精确接口变化，不复核领域定理、模型排名或科学发现。
4. 反侧：score.py285–290仍有literature-level/record措辞，Basic固定注释亦有旧叙述。不能称整个pipeline的叙事已全部纠正，也没有证据量化旧suite多少输出受影响。没有运行Lean、环境、攻击、模型或benchmark，不采任何新性能/安全保证。
5. 已读PROJECT_CONTEXT/LEARNING_PHILOSOPHY/WRITING_GUIDE、Ch66开头/相邻Ch65/67交接与实际目标段。Ch66:358–362已经明确原intent/spec/precondition/proof/独立执行及四类反例、kernel只保护提交命题；424–426已有固定响应重评分、错误修复vs合法合同变化、新输入义务。与本次纠错的通用采用命题一致；具体空图修订只是新的局部证据，不是长期知识缺口。决定已有覆盖 `PLATFORM-EVALUATION-SYSTEM`，不写Books/Review notes，不强造Integration。

root已实际通读本日Report/SOURCE_SCAN，定点核原件、全部P1及代表N，来源范围、日期联合、窄深入与Ch66具体已有覆盖均通过，见[独立R1](./REVIEW.md)。本日普通待办0、Books写入0；外部片仍隔离。作者按实际R1保存完成态，不以本文件自签独立通过；实际终存由root核对。
