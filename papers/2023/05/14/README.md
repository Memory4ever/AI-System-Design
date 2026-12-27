# Daily Research — 2023-05-14

**规范：** V3
**窗口：** 2023-05-13 ～ 2023-05-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:34:22+08:00

## 1. 结论

有三条与项目相关的公开事件，通过原件去重后无新增候选：Google 的移动 UI 与 F-VLM 博文介绍更早的论文；OpenAI 的浏览与插件公告扩大 beta 可用范围，未改变已披露的调用契约。常规 arXiv 没有本窗公告，实际周六快照仍显示周五名单。Books 无需改动，机构历史缺口和 F-VLM 代码确切公开日期作为本窗终态保留项。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 逐项按 `pubDate` 筛本窗，零条；定点补到 [Plus 插件 beta 公告](https://x.com/OpenAI/status/1657128759659745280) 北京 05-13，与 [3 月首篇](https://openai.com/index/chatgpt-plugins/) 去重并区分可用性事件。 | 已检查 | RSS 未覆盖产品公告；本次另查了有直接线索的 rollout。 |
| SRC-ANTHROPIC | [Alignment Science](https://alignment.anthropic.com/) 与 [100K 官方原页](https://www.anthropic.com/news/100k-context-windows) 定点核查，前者最早 July 2023、后者官方日期 May 11；05 月 News 的 CDX 查询未得到成功抓取条目。 | 受阻 | 需本窗 News/Research 的可读同期目录或具名发布原文；现页不足以宣称无遗漏。 |
| SRC-GOOGLE-AI | [北京日期 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-12T16:00:00Z&published-max=2023-05-13T16:00:00Z&max-results=50) 两条，读公开机制说明并对照首发及代码史；此博客子入口已筛，两项不新收。 | 受阻 | [同期 Publications](https://research.google/pubs/) 与 [DeepMind 独立研究目录](https://deepmind.google/research/) 未恢复到可裁自然日，不以博客覆盖裁整源。 |
| SRC-META-AI | [官方 Blog 第 15 页](https://ai.meta.com/blog/?page=15) 可见 05-09/11/18 的邻近档位；AI Research 的近同期 CDX 目录没有本窗口抓取。 | 受阻 | Blog 不替代同期 Research 主列表；以可读 05-13 公告或精确论文关联补开。 |
| SRC-QWEN | [阿里云官方 04-11 首次亮相报道](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 已明确通义千问公开存在；[官方 Qwen 代码仓](https://api.github.com/repos/QwenLM/Qwen) 的 08-03 创建不代表此前无产品或研究公开。当窗未找到限域技术原件。 | 受阻 | 需 05-13 通义/Qwen 模型机制或训练、推理历史发布原页，不将晚建仓边界扩大为整个来源不适用。 |
| SRC-DEEPSEEK | [官方 deepseek-ai 仓组织](https://api.github.com/orgs/deepseek-ai) `created_at=2023-10-18T09:17:52Z`，公开模型源晚于本窗。 | 不适用 | 不扩到其他组织历史研究。 |
| SRC-MOONSHOT | [组织资料](https://api.github.com/orgs/MoonshotAI) `created_at=2023-03-28T07:05:43Z`，不能凭“后来品牌”排除公司；[现平台博客](https://platform.kimi.com/blog) 无可用的同期次序。 | 受阻 | 需 05-13 研究原页或同期完整索引，不把组织创建当发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问所列入口或镜像。 | 受阻 | 仅在用户解除暂停后补查。 |
| SRC-ZAI | [ChatGLM-6B UPDATE.md](https://github.com/zai-org/ChatGLM-6B/blob/main/UPDATE.md) 相邻节点 04-16 与 05-15，未在本窗找到版本声明。 | 受阻 | 仅版本日志，需同期研究目录或具名原件。 |
| SRC-BYTEDANCE-SEED | [官方年筛 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)，论文 US/CN 与博客 US/CN 共四组 `11/0/0/0`，分别无续页；11 个 `PublishDate` 换算北京时间后无 05-13。 | 已检查 | 限现存官方 API 年档，不等 2023 同期完整目录。 |
| SRC-BAIDU-ERNIE | [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 当前维护代际非同期；按 ERNIE/文心、语言与多模态机制、05-13 定点查未恢复原始技术公告。 | 受阻 | 非同期仓库不能证明无发布；待同期公告/发布记录。 |
| SRC-XIAOMI-MIMO | [官方组织](https://api.github.com/orgs/XiaomiMiMo) 2025-04-19 建立，模型公开入口晚于本窗。 | 不适用 | 无。 |
| SRC-MINIMAX | [MiniMax 官方 Blog](https://www.minimax.io/blog) 当前入口按 05-13 限定的模型机制未定位到同期原件。 | 受阻 | 需日期归档或具名官方技术发布。 |
| SRC-ARXIV | [周末实际快照](https://web.archive.org/web/20230513010902id_/https://arxiv.org/list/cs/new) New、Cross、Replace 均仍标 `Fri, 12 May 23`；与常规日程相符，DataCite 当前窗零登记仅为旁证。 | 已检查 | 仅约定分类/主题的常规公告；非 arXiv 的周末发布与未留档的特殊公告不在此保证内。 |

逐项日期、原件、查询停止点和排除理由见[来源记录](../_sources/daily-20230514/SOURCES.md)。F-VLM 的 ICLR 2023 与移动 UI 的 CHI 2023 只用于定点判断旧稿身份，无当日正式批次触发；不另扫会议或 Weekly 组。

## 3. 候选与判断

无通过日期、贡献筛选的新家族：两条 Google 博文复述早已公开的技术；OpenAI 上线范围是新产品事件，但没有新机制或足以改变系统设计判断的证据。未评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

无候选证据审阅或 Books 改动。保留首发、同家族后续材料与产品访问范围改变的区别；不从 beta 扩围推断第三方执行机制变化。

## 5. 缺口与下一步

- 本窗终态保留项：§2 中不能由现目录恢复的机构材料、F-VLM 代码的确切公推日期均不用于正面证据、Books 或无遗漏断言。Google Pubs/DeepMind 与 Qwen 等各源只凭本日官方日级目录、具名精确版本或历史正文再开对应行；F-VLM 只在出现可核公开推送/归档或 05-13 独立可识别 artifact 版本时重开发布事件，不重计旧论文。Hunyuan 只在用户解除暂停后恢复。

## 6. 复核

复核者：主协调（非日报作者）

结论：通过

见[整日独立复核](../_sources/daily-20230514/FINAL_INDEPENDENT.md)：实读同期 arXiv 原页的旧榜日期、两条 Google Atom 的原始带时区时间和早期论文、OpenAI 署名公告与三月已披露机制；确认三项排除及无 Books 写入。同期 Publications/DeepMind 档、Qwen 适用性及 Seed 年档范围均按修正后边界验收，不将保留项视作覆盖通过。V3 结构校验通过。
