# Daily Research — 2026-11-16

**规范：** V3
**窗口：** 2026-11-15 ～ 2026-11-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-19T21:56:21+08:00

## 1. 结论

本轮有界来源检查结束，没有确认落在本窗且通过贡献准入的材料家族：候选0、评分0、证据审阅家族0、Books写入0。root独立日级复核通过；Qwen正常目录后来恢复并经窄复核，剩余三项外部覆盖限制已精确隔离，不等于这些受限来源覆盖通过或全网零事件。无普通研究待办。原始响应、请求时间及可重复取数方法保存在[本日来源目录](../_sources/daily-20261116/)，日期排除与范围样本见[来源停止记录](../_sources/daily-20261116/NOTES.md)。

## 2. 来源覆盖

以下原件均以该目录 `RAW_<名称>.gz` 与 `REQUEST_<名称>.json` 配对；HTTP 成功不等于覆盖通过。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 news/research 当前首屏按时间 Nov18、17、16、6、4、3，已越过 Nov15；web读取成功，直连403不作证据 | 已检查 | 无；仅该研究目录范围 |
| SRC-ANTHROPIC | research实际最近期列表 Nov17→16→13→9→6，读取跨窗停止；RAW_anthropic | 已检查 | 无 |
| SRC-GOOGLE-AI | Research Blog首屏Nov13→11→9→5；DeepMind首屏十个November身份逐项日期/范围处置见来源停止记录；随后October停止 | 受阻 | 已见Blog处理完；Pubs年级无公开日，不能授日级全覆盖 |
| SRC-META-AI | research web正文0行、直连HTML shell，未取得日期论文目录；RAW_meta | 受阻 | 需要正常公开可读的Nov15目录切片，不把shell当零命中 |
| SRC-QWEN | 同正常article/retrieval URL后续Nov19 21:53:48+08原件英中各41条，extra.date唯一November为Qwen4-Max Nov16；Nov15本窗无条目，原件路径及恢复过程见来源停止记录 | 已检查 | 无；仅该正常目录41条限定窗口检查，不授全机构无遗漏 |
| SRC-DEEPSEEK | 首页研究入口与官方updates，最新Date 2026-11-13；RAW_deepseek/deepseeknews | 已检查 | 无；不推断未公告内部研究 |
| SRC-MOONSHOT | 当前Blog首Oct24→Jul16→Apr20；Nov19正常org page1共44身份作导航；kimi-code release page1共100项Jun4至Nov19，公开日期过滤本窗0，邻接2.6.2 Nov14与2.6.3 Nov17；见来源停止记录的快照纠正 | 已检查 | 无；有界Blog/release入口，不声称所有仓历史commit完整性 |
| SRC-TENCENT-HUNYUAN | 受限目录不访问、不重试、不更换路径绕行 | 受阻 | 需要用户可提供的合法公开Nov15列表/原件；不作零发布保证 |
| SRC-ZAI | 官方research全部时间排序首Aug26、Aug14，首屏至2025 Dec9；RAW_zai | 已检查 | 无；停于已早于窗口的最新日期 |
| SRC-BYTEDANCE-SEED | public_papers newest→oldest第1/14页20条首Oct25至Aug6；Research Blog首Nov9；RAW_seed/seedpapers | 已检查 | 无；未遍历历史页 |
| SRC-BAIDU-ERNIE | research当前列表Nov11→9→5，跨窗停止；RAW_ernie | 已检查 | 无 |
| SRC-XIAOMI-MIMO | Paper最新Jun29；Blog当前15身份与原件逐项对应日期/范围，见来源停止记录；不假定列表严格日期序 | 已检查 | 无；未展开窗外机制审阅 |
| SRC-MINIMAX | 英文Blog首Nov11→Oct22；中文首Nov10→Oct22；Agent techblog Nov17→Nov5；RAW_minimax/minimaxcn/minimaxagent | 已检查 | 无；dateModified不是新研究事件 |
| SRC-ARXIV | 官方公告日程：Nov15北京时间周日无常规新公告；此结论只用于常规公告域。具名2611.17811另行核对 | 已检查 | 不覆盖作者独立发布或非标准事件；无具名当窗线索未扩扫旧列表 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

暂无已确认当窗候选；目录跨窗排除不是贡献评分。

## 4. 证据与知识整合

### [AI Reviews Are Biased Towards the Appendix](https://arxiv.org/abs/2611.17811)

本窗资格先行：v1唯一提交为Nov13 06:47:34 UTC，按官方公告日程最早北京时间Nov16；精确DOI登记方arxiv.content、findable、registered `2026-11-16T04:16:23.000Z` 可限定公告上界也在Nov16。原件见RAW_appendix/appendixdoi及RAW_arxivschedule。PDF封面Nov15不证明Nov15已公开；本日不收录、不评分、不作Books判断。Nov16公开日对应Nov17 Daily恢复线索，不冒已审重复材料。

本日没有确认需进入证据审阅/Books比较的家族，未制造No Change对照或新知识缺口。

## 5. 缺口与下一步

普通研究待办：无。

终态保留项：Meta research不可读日期目录；Hunyuan受限入口不访问；Google Pubs只有年份不能恢复Nov15公开切片。以上不支持正面证据、Books或无遗漏断言，也不支持零命中或正面覆盖；定点重开条件为对应来源正常公开且带日期的本窗切片，或具名必要原件。不得为恢复目录无限展开全站。

窗外线索：2611.17811公告日Nov16及Qwen4-Max目录日期Nov16，归Nov17 Daily恢复线索；本日不评分、不展开证据审阅。

## 6. 复核

复核者：root（非作者，作者为nov16_author）。

结论：通过

实际范围与纠错见[独立复核R1/R2](../_sources/daily-20261116/REVIEW.md)：限定来源停止范围、全部拟入选0、17811日期资格、DeepMind月签原文日期、MiMo当前15身份对应日期、四项外部限制及0 Books；Moonshot误用旧早快照在R2前被阻断并换当前44/100项原件重新核验，未继承错误覆盖。没有逐全部机构或全部历史仓库无差别复核，不授无遗漏。V3校验及限定git diff --check通过；机器结果不替代独立语义复核。

后续Qwen窄恢复由root独立核正常同URL英中各41条原件身份、extra.date及Nov15无条目，撤销该目录原滞后限制，剩余三限制不变；不重审其他来源或窗外技术内容。
