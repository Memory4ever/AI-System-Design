# Daily Research — 2026-08-02

**规范：** V3
**窗口：** 2026-08-01T09:00:00+08:00 ～ 2026-08-02T09:00:00+08:00
**补充窗口：** 2026-08-01 ～ 2026-08-01
**窗口说明：** 用户授权对固定2026既有Daily只补遗漏，保留原小时窗、旧候选日期/评分及有效证据；新增材料按前一完整北京时间自然日检查，不搬旧归属。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-15T03:43:07+08:00

## 1. 结论

在原0候选基础上，Aug01自然日补入2个家族，均5分标准审阅完成、仅报告，Books无新增：MLX的动态scalar specialization会扩大编译缓存查找/保留状态，但不能把lookup当作全部退化主因；SAP v0.6提出图结构反事实proxy，解析准确性只在所定义chain内部，generator有效性和端到端收益仍待实验。未复现任何性能结果，未把未merge提案当修复。

OpenAI当日数学成果已读核心并按暂缓的AI for Science范围具体排除；四篇arXiv潜贡献的Aug01只是提交日，不当本日公告。日级14源按约定主题/真实停止点处理，GooglePubs、Meta动态Research、既有Hunyuan平台Stop及旧MiniMax Agent历史片仍隔离；Nemotron首公开日期资格亦保留。原零候选结论仅属旧小时窗历史，不代表本次补窗；不宣全网无遗漏。完整原件、准入、日期纠正及证据范围见[补查记录](../_sources/daily-20260802/SUPPLEMENT_20261115.md)；独立R8 DAY已通过，完成态保存后的实际FINAL以同一sole的REVIEW记录为准。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)转RSS；1387条原件定位Jul30–Aug03；Aug01数学/TCS正文核心已读并具体前N | 已检查 | 无；不授全站修订史零 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)真实listing p2 24项Sep17→Jun03、Jul28/Aug10夹窗；p3只核越界停止，列示段无当日项 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/publications/)首30条Jul28/Aug05夹窗已查；Google Pubs年级入口与定点Aug01主题检索 | 受阻 | GooglePubs完整日级历史目录仍隔离，搜索无命中不证明零 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)与publications未暴露可读历史表；Blog p1–3真实不同列表已读，最新Jul27、p2越2025、p3混2019即止 | 受阻 | 动态Research Aug01历史切片；Blog不替代完整目录 |
| SRC-QWEN | [qwen.ai](https://qwen.ai/research)公开retrieval `type=qwen_ai&language=en-US`40篇及page_config旧60篇；核原datePublished/extra.date，无Aug01条目 | 已检查 | 不以app config或rehost时间代替研究日期 |
| SRC-DEEPSEEK | [News](https://www.deepseek.com/news/)研究索引Jun24/Feb25、动态Apr24/Sep10夹窗；当前可见notice轻核，无Aug01列示研究 | 已检查 | 无 |
| SRC-MOONSHOT | [真正Kimi研究目录](https://www.kimi.com/blog/)完整可见到2024，Jul16后下一Oct24，无Aug01项 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 既有Jul05平台Stop的受限Research目录/浏览会话不重试、不绕行；独立Aug01具名artifact补检未得新线索 | 受阻 | 仅隔离该目录片；最终受限URL未确认，不泛称全机构禁令 |
| SRC-ZAI | [Research All](https://www.zhipuai.cn/zh/research)前15项，Jun16/Aug14夹窗，停止窗前2025段，无Aug01列示项 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Blog](https://seed.bytedance.com/en/research)Jul31/Aug05夹窗；publications p1 20/247项Jul23/Aug06夹窗即止，无Aug01列示项 | 已检查 | 不扩其余12页 |
| SRC-BAIDU-ERNIE | 旧blog迁[新Research](https://ernie.baidu.com/research/)18条May09/Nov05夹窗，无Aug01列示项 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [首页](https://mimo.xiaomi.com/)8papers/15blogs；route元数据及10个iframe正文页头定点补日期，均窗前或Sep后，无Aug01列示项 | 已检查 | 只恢复日期核心，不深读窗外机制 |
| SRC-MINIMAX | [Blog15条](https://www.minimax.io/blog)Jul31/Aug13夹窗已查；旧Agent techblog现迁Code且最早Sep19 | 受阻 | Aug01旧Agent技术历史片，迁站后目录不证明旧片零 |
| SRC-ARXIV | [官方日程](https://info.arxiv.org/help/availability.html)Aug01 BJT无常规公告；合法client-id本日registered/created各total0、page1已止；邻日total1421正控；CL月页只NAV；四具名v1仅提交日线索 | 已检查 | 不以提交日或空登记证明全球首次公开零 |
| 表外：[MLX](https://github.com/ml-explore/mlx/issues/3964) | 具名issue、四comments、后续未merge PR及精确base窄代码片，P1标准/Only | 已检查 | 未运行repro，不签生产修复 |
| 表外：[Zenodo](https://zenodo.org/records/21741686) | 具名concept三版metadata定点恢复index0/v0.6；精确DOI与发布规则限日期，仅读此版必要core，P2标准/Only | 已检查 | 后两正文/附件未遍历；理论proxy不认证generator效果 |
| 表外：[ACL](https://aclanthology.org/2026.acl-demo.18/) | 仅ArcLight具名core，同Mar11事件去重，非整会议扫描 | 已检查 | 无，不搬旧日期/分数 |
| 表外：[FlagTree](https://github.com/flagos-ai/community/blob/main/fep/sig-compiler/0097-flagtree-compiler-optimization.md) | 仅FEP-0097 core与单文件history，首commit为Sep17 | 已检查 | 窗外线索，不倒记CreatedAug01 |
| 表外：[NVIDIA](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | 仅具名HF精确upload/commit/tree/card，非机构目录扫描 | 已检查 | Nemotron首公开日期未确认，见§5 |

完整入口、查询/参数与停止依据见[原始记录](../_sources/daily-20260802/SUPPLEMENT_20261115.md)。没有扫Weekly来源或全年机构目录；具名触发已单独处理，不把宽导航条目变成closure队列。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MLX CompilerCache::find over per-constant entries — issue #3964](https://github.com/ml-explore/mlx/issues/3964) | 2026-08-01 | 动态scalar specialization会扩张常量key与编译状态，长decode须区分lookup/recompile/retention成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：精确版本故障路径，不签普遍性能主因或修复recipe |
| [Semantic Attribution Processing — v0.6](https://zenodo.org/records/21741686) | 2026-08-01 | 用query-conditioned absorbing chain作generator移除敏感性的解析结构proxy，并以离线校准检验对应；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可证伪提案，解析exact不等generator效果，实验仍计划 |

## 4. 证据与知识整合

无候选，因此没有 Books 改动或结构候选。

以上保留的是原小时窗旧§4的历史原块；本次补窗结论为下列2项，不再沿用“无候选”。

### [MLX CompilerCache::find over per-constant entries — issue #3964](https://github.com/ml-explore/mlx/issues/3964)

精确issue created在Aug01 22:40BJT。静态窄核base `fb5133e1049cc1482a330cd3a7135fda62a74b0d` 的`compile.cpp`300–400/1098–1145，per-function vector按shape/dtype/stream/shapeless及完整constant匹配，不命中追加、trace/compile，并保inputs/outputs/tape；支持动态常量specialization增长这一局部路径。Issue声称的28.8→17.7tok/s及CPU占比不是本项目复现，模型规模/precision/完整workload、batch/concurrency/SLO未充分披露为Not Disclosed，不外推一般端到端性能。

维护者指出反复compile本身也昂贵，应把动态值传array；后续hash提案只改善lookup、不解状态retention，never-hit时move-to-front无效。PR3992 `merged=false`，closed不表示修复已落地；cache cap又引入retrace语义取舍。标准必要与直接反侧已足，未扩全代码/全版本/运行测试。仅报告特定版本issue及设计边界，不把成熟specialization原则包装为本材料新增长期recipe，不造Books差额。精确原件和读域见[必要证据](../_sources/daily-20260802/SUPPLEMENT_20261115.md#p1-mlx-必要证据及-only)。

### [Semantic Attribution Processing — v0.6](https://zenodo.org/records/21741686)

最初命中后两版已跨Aug02BJT，不能反推首版。定点恢复index0/v0.6：record created Aug01 15:34:26.790132Z；精确DOI `10.5281/zenodo.21741686`由`cern.zenodo`登记、findable、registered15:34:27Z；Zenodo官方规则为发布后才登记、reserved不登记。这一创建下界/注册上界同落Aug01 BJT23:34，有限确认该版Zenodo公开日；不把registered改名实际发布时间或认证全球首稿。作者曾口述modified邻秒有误，实际modified16:27:58Z跨日，独核后已纠正且未用于候选日期。仅publication_date默认创建日自身不足，未靠该字段直接入窗。

必要机制是query-conditioned absorbing chain、节点excision解析damage和generator-ablation离线校准。`lambda_min>0`保证基本逆存在；固定reroute-to-null的非负damage不能表示“删有害distractor改善答案”。相对damage/累积retention guard及hard token ceiling有不同作用；解析decomposition只对该chain exact，不自动成为generator因果归因。gold-answer校准按(generator,domain)付费，F预测、三元组归属/语义重复、顺序与surrogate误差都可能破坏对应。

§4 E0/E1的同监督regressor/CSM/shuffled-edge比较及端到端实验仍是计划，不是已完成benchmark。dense解算/逐节点更新付费；n约100运行点、n1000昂贵是提案边界而非生产延迟认证。未复现、未签具体模型/hardware/precision/batch/concurrency/SLO，未读后两版全文或所有proof/附件。5分标准完成、仅报告可证伪替代设计与明确失效域，不将未验证generator对应升级为长期RAG recipe；Books0。详见[首版日期/必要证据](../_sources/daily-20260802/SUPPLEMENT_20261115.md#p2-sap-v06-日期恢复必要证据及-only)。

## 5. 缺口与下一步

普通来源/准入/Methods/Books/写位待办为0。独立R8 DAY已通过，本次为完成态实际SAVE；终存自读/QA与sole实际FINAL直接记录于§6及REVIEW，不再扩研究范围。

本窗终态保留项（不用于正面证据、Books、无遗漏或性能/安全保证）：

- GooglePubs完整Aug01日级历史目录、Meta动态Research同日片：已查真实原页、可见历史Blog和有界主题检索，仍缺可复查该日publication索引/清单。恢复对应原始列表或官方具名公告时只重开这一片，不泛重跑全年。
- 既有Jul05 Hunyuan平台Stop的受限Research目录/会话：不重试、不绕行；最终受限URL未确认，不扩大为全机构禁令。需平台允许的原始目录材料或独立合法入口；具名artifact不能替代目录覆盖。
- MiniMax旧Agent Aug01历史技术目录：当前入口迁Code、最早Sep19且文档源仓私有，不能证明迁站前零。需原当日技术索引、官方归档或具体具名正文，定点恢复，不由Blog零代替。
- [Nemotron3.5 Lightning30B-A3B BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16)首公开资格：Aug01创建/upload commit及完整shard tree不证明当时已public，官方card ReleaseDate为Aug11。需可核首公开日期证；当前不入候选/评分/Books。已读字段/原件见补查记录，不无限追假想早渠道。

窗外线索不属于本窗、也不阻塞本窗完成：2608.00485/00515/00894/00585均有潜贡献但Aug01只是提交且最早Aug04BJT公告，后续按真实公开归属恢复；FEP-0097 CreatedAug01但单文件首commit为Sep17，不倒填本日；ArcLight已Mar11同精确v1处理，ACL July正式发表不重复收录、不搬旧日期/分数。未恢复其他Daily。

## 6. 复核

复核者：`aug02_sole_reader_nov15`（唯一非作者）
结论：通过

R8 DAY已通过；完成态真实保存后的实际FINAL见同一sole的REVIEW，不以本句预签。

sole已核真实baseline、5分MLX准入与Only、OpenAI具体前N、四篇arxiv日期分流、SAP首版合法日期组合/必要域与Only，以及真实来源入口/停止。纠正SAP modified误口述，未用publication_date默认字段或created单独授当窗；不重复读后两版和无关附件。独立完整范围、分层样本及R8 DAY见[REVIEW](../_sources/daily-20260802/REVIEW_20261115.md)，旧2026-09-07完成声明不代替本次验收。V3、5个报告本地引用、限定working/cached diffcheck及旧窗/整个旧§4含heading86B连续一次保护已通过；终存后按同一套检查读回，不称机器校验替代语义审阅。
