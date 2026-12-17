# Daily Research — 2023-12-18

**规范：** V3
**窗口：** 2023-12-17 ～ 2023-12-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:25:49+08:00

## 1. 结论

实取的 arXiv CS 早晚回放均为 12-15 旧榜，下一批于北京时间 12-18 出现；不能外推为架外正文、非常规公告或机构制品均无进展。两条智谱变更是演示客户端更新。三个 NeurIPS 专题的代表稿已有更早正文，当日议程不作为论文首发。核定 0 个候选，无 Books 改动；会议公开时间数据和历史机构目录的缺口按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,450 项换算至 BJT；窗内没有记录，可见邻条在 12-14；同期 [Research 回放](https://web.archive.org/web/20231217114420id_/https://openai.com/research)实取 TLS 失败 | 受阻 | 该快照或其它同期日期化 Research/News 载荷，RSS 未枚举的范围不能写零 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)查看现行分页；同期 12-15～18 exact CDX 返回空；[12-07 原文](https://www.anthropic.com/news/evaluating-and-mitigating-discrimination-in-language-model-decisions)窗外 | 受阻 | 同期可枚举目录或具名早期原件 |
| SRC-GOOGLE-AI | [DeepMind P7](https://deepmind.google/research/publications/page/7/) 12-15 夹至 19 无当日标签；[12 月 Blog](https://research.google/blog/2023/12/) 定日条目，无本窗具名原稿 | 受阻 | [一般论文库](https://research.google/pubs/)同期不提供已确认的逐日清单；12-18 CDX 快照 TLS 失败 |
| SRC-META-AI | [FAIR 12-11 研究原发布](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/)经官方日期线索补检，仅窗口外；[研究入口](https://ai.meta.com/research/)现行精选、12-15～18 exact CDX 超时 | 受阻 | FAIR 同期论文与技术博客日期切片 |
| SRC-QWEN | [旧 Blog](https://qwenlm.github.io/blog/)带迁移提示；[Qwen](https://github.com/QwenLM/Qwen)与[Qwen-VL](https://github.com/QwenLM/Qwen-VL)本窗默认分支日期过滤实返空 | 受阻 | 旧站连续日期页或同期精确公告，不以单分支推出发布零 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)和 [DeepSeek LLM](https://github.com/deepseek-ai/DeepSeek-LLM)仓，本窗默认分支实返空 | 受阻 | 当时研究目录或可定日的具名正文 |
| SRC-MOONSHOT | [官网历程](https://www.moonshot.cn/)确认组织 2023 年已成立，[平台博客](https://platform.kimi.com/blog)现行页、同期 CDX 超时 | 受阻 | 2023-12 技术目录或同日官方发布，不判不适用 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅获授权才恢复 |
| SRC-ZAI | [CogVLM](https://github.com/zai-org/CogVLM/blob/main/README.md#release) 与 [ChatGLM3 仓](https://github.com/zai-org/ChatGLM3)，本窗默认分支见 demo 提交；团队 UI 公开记录是次日 | 受阻 | [Research](https://www.zhipuai.cn/zh/research)其余同期论文目录不可枚举，具体已核对象见过程 |
| SRC-BYTEDANCE-SEED | [2023 年目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) US/CN × 论文/博客各限 offset 0/20；US 论文声明 12、实得 11，最新可见 Vista-LLaMA 12-12 BJT、次项 PixelLM 12-04；其余空 | 受阻 | 1 个未返回实体或同期博客/外部直接原件，不能用空目录填零 |
| SRC-BAIDU-ERNIE | [千帆 2023 年 12 月变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 12-15 介绍视频直接接 12-20 计费/SDK，无本窗条目；[ERNIE Blog](https://ernie.baidu.com/blog/zh/)同期 CDX 超时，[官方仓](https://github.com/PaddlePaddle/ERNIE)默认主线实返空 | 受阻 | 千帆可枚举段已处理；仍缺技术博客同期档或明确日期候选 |
| SRC-XIAOMI-MIMO | [发行人披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首发 MiMo 开源在 2025-04 | 不适用 | 只限 MiMo 项目 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog)现行条目，CDX 重放入口 TLS 失败；备案不是技术正文 | 受阻 | 早期 MiniMax 技术正文及发布日期 |
| SRC-ARXIV | [早档](https://web.archive.org/web/20231217050242id_/https://arxiv.org/list/cs/new)和[右缘](https://web.archive.org/web/20231217154754id_/https://arxiv.org/list/cs/new)均为 Fri 15 Dec，403/52/253 到第 708 项。按当期日程与 DataCite 阳性/本窗 UTC 零登记交叉核对。只核覆盖边界不重审旧榜 | 已检查 | 非例行事件须有具名同期公告才重开，不对架外发布断言 |
| SRC-OPENREVIEW | [NeurIPS workshop](https://openreview.net/group?id=NeurIPS.cc%2F2023%2FWorkshop)按 12-16 10:00～12-17 10:00 CT 定向核 SSL、机器人学习与 FL/Foundation 的主线日程、接受目录和具名早稿；OpenReview 两个邀请后缀的 API 403 | 受阻 | 可见项目的首发代表排除见过程；无法导出带本窗首次公开时间的完整主题切片，不把会期或接口拒绝写零 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

实际已查范围内没有满足日期和贡献准入的候选；缺失的外部档案不计为零。

## 4. 证据与知识整合

本日报告的首批为日期和代表性排除校准，无可采用的正面证据或书稿变动。智谱工件与代码提交的差异、实际入口及核验边界见 [DISCOVERY](../_sources/daily-20231218/DISCOVERY.md)。

## 5. 缺口与下一步

本窗无未处理的可执行事项。§2 所列外部终态保留项不支持正面证据、Books 或无遗漏断言，仅按[发现记录](../_sources/daily-20231218/DISCOVERY.md)定点重开。

- 机构入口分别需要 §2 指定的日期化历史目录、同期回放正文或具名项目的同窗作者发布。Seed 缺一条实体的标题与日期；不从 API 的总数反推它属于本窗。混元仅在用户明确恢复后检查。
- NeurIPS 三个指定主题组需要可公开读到的正文发布时间元数据，或某个新制品/重要修订的同期同身份作者原件；当前组级查询 403，已用主办方议程和具名原稿补足可执行核对，不把普通展示当发表。

## 6. 复核

复核者：主对话复核（非本日报告作者）
结论：通过

独立回放两个窗内档和翌日新榜，逐栏复算本窗为 403/52/253 及下一批 324/63/204。用精确 UTC 半开区间补验 DataCite 2312 登记查询，本窗 0、翌日 779；不当实际公告时刻。抽核两个智谱补丁、Google/百度官方月档、两组文档型近窗光标和三个指定会议目录。会议中抽核作者列出的 5 个早稿，另发现 FederatedGPT 与 Recycle-and-Distill 均已有 2023-05 原版，已补入[复核记录](../_sources/daily-20231218/DISCOVERY.md#独立复核补充)，只定点查相应日期和同族身份。无拟入选或纠错/安全增量需要采用；未逐站重扫未抽样入口，不批准全源无遗漏。未写 Books，获准外部保留边界见 §5。
