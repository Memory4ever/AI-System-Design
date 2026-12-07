# Daily Research — 2026-11-09

**规范：** V3
**窗口：** 2026-11-08 ～ 2026-11-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-09T09:17:14+08:00

## 1. 结论

本窗确认1个候选家族：vLLM对Qwen2.5-Omni视频预算与启动profiling修订的默认main采纳事件；不是论文/机制首次公开。模型processor、admission与profile dummy的尺寸语义失配，会分别造成错拒绝或已准入请求的encoder OOM；修正更保守的encoder预留又挤占KV容量。

该项5分，标准条件和实际correctness受影响域的静态证据审阅完成，仅报告当前实现版本事实、Books实际修改0；未运行代码或GPU复现。补检另有1项具体贡献前排除，窗外原始事件不计本日新增，目录总量亦不当本日论文数。

14项每日来源已实际检查当前有界片或明确隔离；arXiv本窗无常规公告批次，未把周末提交或Nov09批次移入。Hunyuan既有平台Stop限制、Google Pubs和Meta Publications本日日级片仍不能用于零命中/无遗漏或正面采用。root独立日级复核通过：1候选完成证据与Books处置、仅报告1、Books修改0，普通待办0；三外部片按精确条件保留，不授正面覆盖。

## 2. 来源覆盖

入口、执行范围、查询和停止点及原件见[本日来源记录](../_sources/daily-20261109/SOURCE_SCAN.md)。所见无当窗只描述实际切片，不代表所有渠道没有发布。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research→Index前9卡Nov06→Oct26，Load more前止；[E](../_sources/daily-20261109/WEB_E.json) | 已检查 | 所见无Nov08卡，不重列旧事件 |
| SRC-ANTHROPIC | Research Most recent Nov06→Oct27；[B](../_sources/daily-20261109/WEB_B.json)；[News](../_sources/daily-20261109/anthropic-news.txt)科学合作实际Oct28 | 已检查 | 搜索页面当前日期不是合作条目公开日；所见无当窗相关项 |
| SRC-GOOGLE-AI | DM Publications页1/9首Oct27，News页1/19与Omni官页Nov05；GoogleBlog页1/136 Nov05→Oct05；[D](../_sources/daily-20261109/WEB_D.json)/[日期](../_sources/daily-20261109/undated-card-dates.txt)。Pubs本次[年序1–15/11658](../_sources/daily-20261109/google-pubs-range.txt) | 受阻 | DM/Blog有界片无当窗；Pubs年序目录与精确日期/主题补检不能恢复Nov08公开事件片，隔离不记零 |
| SRC-META-AI | Research空壳后本次实读[官方Publication results第一页24卡](../_sources/daily-20261109/meta-pubs.txt)，首Nov04/Oct20/Oct19后Oct14及历史混排、有Next；[F补检](../_sources/daily-20261109/WEB_F.json) | 受阻 | 本次列表可解析，但非可靠日序，Nov08相关发布片未闭；不扫历年全目录 |
| SRC-QWEN | qwenlm指向qwen.ai，本次官方retrieval `type=qwen_ai&language=en-US` 成功返[40条完整日期字段](../_sources/daily-20261109/qwen-dates.json)、data无分页字段 | 已检查 | 返回集合最大Sep20、无Nov08；不外推全渠道 |
| SRC-DEEPSEEK | 官方主页→News，动态首Sep10/研究首Jun24，向旧止；[E](../_sources/daily-20261109/WEB_E.json) | 已检查 | 所见无当窗，不重审旧报告 |
| SRC-MOONSHOT | Blog26条最新2025Nov07；[org43库](../_sources/daily-20261109/moonshot-repos.txt)仅kimi-code本窗push线索，default-main本窗commits空、[当前SHA](../_sources/daily-20261109/kimi-main-summary.json)/首10releases最新Nov06 | 已检查 | push不是新研究公开证据；不声称所有branch史已查全 |
| SRC-TENCENT-HUNYUAN | 既有CUA平台明确Stop限制未解除，本次不请求/不换浏览器或API | 受阻 | Research“全部”Nov08片未检；待原平台解除或合法授权官方导出，不记零 |
| SRC-ZAI | Research全部时间排序首15卡Aug26→2025Dec09、查看更多前止；[C](../_sources/daily-20261109/WEB_C.json)，release notes首Aug26 | 已检查 | 所见无当窗 |
| SRC-BYTEDANCE-SEED | Publications页1/13 Newest→oldest、1–20/247首Oct25；featured SeedRealtime原页Aug05；[C](../_sources/daily-20261109/WEB_C.json)/[日期](../_sources/daily-20261109/undated-card-dates.txt) | 已检查 | 越窗向旧停止，不扫旧论文或Science |
| SRC-BAIDU-ERNIE | Blog→Research All，featured Nov05，其后16卡May09及以前，View more前止；[E](../_sources/daily-20261109/WEB_E.json) | 已检查 | 所见无当窗，不把空态模板当零 |
| SRC-XIAOMI-MIMO | 首页8Paper/15Blog；相关最新无日期卡本次原页恢复Sep27/Sep22/Jun10/May30/Jun08；[D](../_sources/daily-20261109/WEB_D.json)/[H](../_sources/daily-20261109/WEB_H.json) | 已检查 | 所见无Nov08；新材料研发不在当前范围 |
| SRC-MINIMAX | 中英Research15/14卡最新Oct22/Oct19；Agent→Code techblog首Nov05→Sep19日组；[C](../_sources/daily-20261109/WEB_C.json)/[日期](../_sources/daily-20261109/undated-card-dates.txt) | 已检查 | 所见无当窗，中英去重 |
| SRC-ARXIV | 官方[公告规则](https://info.arxiv.org/help/availability.html)和[E本次原件](../_sources/daily-20261109/WEB_E.json)，12分类recent本次日期头均Fri6Nov，精确范围见来源记录 | 已检查 | Nov08 BJT无常规公告；周日20:00 EST是Nov09 BJT09:00，不以提交日替公开日 |
| SRC-VLLM | 补检具体线索定点恢复[PR66190](https://github.com/vllm-project/vllm/pull/66190)、API日期/精确diff，不扫描每周release组 | 已检查 | 默认main采纳入选；旧PR/实质commit不当本窗机制首发 |
| 补检：[公开网页索引](https://www.google.com/) | [F](../_sources/daily-20261109/WEB_F.json)/[H](../_sources/daily-20261109/WEB_H.json)：本日日期+主线术语、Pubs/Meta站点限定；只恢复具名原件 | 已检查 | 搜索非确定性目录，不关闭Pubs/Meta缺口；第三方汇编日期不授首发 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM PR66190：Qwen2.5-Omni视频预算与profiling修订的默认main采纳](https://github.com/vllm-project/vllm/pull/66190) | 2026-11-08 | 当前Omni实现按processor视频限制对齐admission与profile dummy，修正错拒绝/OOM并保encoder与KV容量取舍；2 + 2 + 1 = 5 | 深入完成 | 仅报告：精确模型/版本的兼容与正确性修订，不把成熟预算原则当新长期机制；Books无改 |

## 4. 证据与知识整合

### [vLLM PR66190：Qwen2.5-Omni视频预算与profiling修订的默认main采纳](https://github.com/vllm-project/vllm/pull/66190)

采用merge SHA `73d0083d282081e5fe8236338f36f03c19d34a01`。本次[API原件](../_sources/daily-20261109/vllm-pr-meta.json)明确`merged_at=2026-11-08T05:36:26Z`，即Nov08北京时间；首次PR是Nov07北京时间、两实质commit亦为Nov07，本窗branch commit仅merge upstream main。不同artifact事件分别记录，不把旧公开机制移日，也不把merge当新论文。

原来视频预算沿用image最大尺寸，HF视频processor实际使用较小上限；离散frame step可能使admission预算没填到max_model_len，启动dummy又可能远小于允许的真实视频。因此要分别核“请求能否准入”和“profile是否覆盖被允许请求的encoder峰值”。[精确diff](../_sources/daily-20261109/vllm-pr-files.json)实际改为合并视频processor kwargs、按视频size/temporal patch计frame数，并使size hint走同一resize路径；Qwen3-Omni继承、用自己的kwargs类。新增测试分别断言预算、实际embeds、dummy填充/hint一致和image budget不变，不是仅看修复标签。

标准条件和correctness采用域已窄深入，不把5分普遍送全文审阅。作者A10 23GB、Qwen2.5-Omni-3B合成视频的对照区分24k错拒绝与32k已准入但encoder OOM；它只证明所报局部配置，不是真实业务视频/多并发或SLO保证。增加encoder预留来自KV容量，较短视频可用支持的尺寸hint收窄；image路径未变，no-resize/Clef及共享VL路径仍有明确边界。precision、并发/batch、输出长度和服务SLO为Not Disclosed。作者所列测试、平台检查和运行结果未由本地复现；没有下载模型、跑GPU或确认生产部署。

Books决定仅报告。已定位`INFER-VLLM`的[Ch50](../../../../books/part-05-inference-system/50-vllm.md) request/KV/worker合同与实现版本边界，但不以主题相似声明该章完整覆盖此patch。本次新增命题限精确默认主干采纳事实、当前实现合同及Omni修订，没有新增一条长期预算机制或已确认Books差额，故不新增书稿段，不制造待POST。完整必要证据与限制见[来源记录](../_sources/daily-20261109/SOURCE_SCAN.md#p1必要证据与books处置)。

## 5. 缺口与下一步

本窗普通待办无。来源范围、全部候选1项、代表N与Books仅报告决定已由root独立验收；无待写Books或待POST，实验未复现的证据边界保持，不将其写成已验运行。

以下为本窗终态保留项，不用于正面证据、候选/Books采用，不支撑零命中、无遗漏或覆盖通过；仅在所列条件到达后定点重开：

- Hunyuan Research“全部”的Nov08窗口片：既有CUA平台明确Stop限制未解除，本次没有访问或经其他browser/API绕过。需原平台解除限制，或合法授权的官方当日目录/发布导出；仅重开此片。
- Google Pubs的Nov08相关公开事件片：当前年序、1–15/11658含未来年份，精确日期主题补检也不能恢复当日边界；需要官方带公开日的相关条目导出/当窗目录片或具名原始公告。DM/Blog有效范围保留，不重扫全年。
- Meta Publications的Nov08相关发布片：本次列表可解析但默认混排/有Next，不能从24卡首屏最大日期推出当日完整性；需官方当日相关列表/发布片或具名原始公告，只重开该片。

窗外线索：Xinference4.2.0原始release为Nov07 BJT；Inkling2Small官文Nov05、Bridgewater Tinker官文Jun30；KVGuard/ACCA在官方Nov05列表且当前仅v1。这里只纠正汇编日期，不评分、不顺带回补旧日或重读方法；不构成本窗待办。TwIL-8B已贡献前明确排除，不为不影响处置的日期继续追史。

## 6. 复核

复核者：root（非本报告作者）。

结论：通过

[独立R1–R3](../_sources/daily-20261109/REVIEW.md)已实际核本日六节/来源记录、14项每日来源与具名触发的边界、12分类日期头、Qwen完整日期、Moonshot当前分支/release和Pubs/Meta的真实缺片；全部拟入选1项核精确日期/默认main身份、必要processor/dummy与测试patch，保作者证据和未复现限制。代表N抽检TwIL官方核心；窗外卡只核日期/范围，不冒充全量方法审阅。明确正确性/安全信号均按受影响事件处理，未发现需扩查的共同筛选错误。Books仅报告1、实际改动0、不制造长期gap；三外部片只授隔离。

两处窄消歧已落实并读回：默认主干采纳事实不等构建/运行已验；平台检查不采用动态计数。作者按实际R3保存完成态并自读受影响段，未重开技术层或其他日期。

V3结构校验、Markdown空白和本地引用存在性检查、限定diffcheck已通过；机器检查只授格式/一致性，不替代独立语义复核或GPU复现。未stage、commit或push。
