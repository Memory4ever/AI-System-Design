# Daily Research — 2023-03-26

**规范：** V3
**窗口：** 2023-03-25 ～ 2023-03-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:48:00+08:00

## 1. 结论

本窗没有确认达到日期及主线贡献门槛的候选，无 Books 写入。arXiv 两份窗内实际回放和窗末近邻仍是旧公告，精确 DataCite 无登记，只支持例行边界。Google 唯一博客条目为特定临床应用；恢复的 ChatGLM 三条仓提交与具名 PR 复核后未给出可采用的新机制或可归因证据。整日通过独立复核，未恢复的目录仍隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 同窗可见回放](https://web.archive.org/web/20230325040643/https://openai.com/research)，1492 项 News RSS 按窗口裁 0 | 已检查 | 专题/发布切片，不声称研究目录无遗漏 |
| SRC-ANTHROPIC | [Research 最近回放定位](https://web.archive.org/web/20230326174530/https://www.anthropic.com/research)落北京 03-27 | 受阻 | 缺同窗题录 |
| SRC-GOOGLE-AI | [博客定界 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-24T16%3A00%3A00Z&published-max=2023-03-25T16%3A00%3A00Z&max-results=50) 1 条临床应用；DeepMind Blog 与 Pubs 定位均窗外 | 受阻 | Blog 不代同期带日期的 Research/Pubs |
| SRC-META-AI | [Newsroom 精确窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-24T16:00:00&before=2023-03-25T15:59:59&per_page=100&_fields=link,date_gmt,title)返回空，FAIR Research 最近回放北京 03-26 | 受阻 | 新闻不代论文档 |
| SRC-QWEN | [通义千问](https://home.alibabagroup.com/en-US/document-1582482069362049024)04-11 具名线路发布 | 不适用 | 不外推旗下其他研究 |
| SRC-DEEPSEEK | 当前站历史查定位落 [02-01 域名近邻](https://web.archive.org/web/20230201222427id_/http://deepseek.com/) | 受阻 | 缺同窗带日期的 Research 或具名发布 |
| SRC-MOONSHOT | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)Moonshot 2023 年 4 月成立 | 不适用 | 不外推更早的其他机构工作 |
| SRC-TENCENT-HUNYUAN | 用户暂停、未查 | 受阻 | 仅用户解除后恢复 |
| SRC-ZAI | [历史 ChatGLM-6B 有界仓查询](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-24T16:00:00Z&until=2023-03-25T15:59:59Z&per_page=100)从 403 恢复到 200、三条提交；[PR #235](https://github.com/THUDM/ChatGLM-6B/pull/235)窗内仅公开提案 | 受阻 | 仓切片已查；缺同期官方 Research 目录，不外推其它发布 |
| SRC-BYTEDANCE-SEED | [官方年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四类成功各 0 条，无下一页 | 已检查 | 现行可见回填，不是各地区、语言或历史全集 |
| SRC-BAIDU-ERNIE | [旧仓默认分支精确窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-24T16:00:00Z&until=2023-03-25T15:59:59Z&per_page=100)从 403 恢复到 200、空数组；技术博客近邻在 2025 | 受阻 | 仓结果不代机构 Blog 的同期目录 |
| SRC-XIAOMI-MIMO | [官方项目](https://github.com/XiaomiMiMo/MiMo)2025 年具名路线 | 不适用 | 不外推小米其他研究 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog)技术发布入口的近邻档为 2026 | 受阻 | 无同期日期题录 |
| SRC-ARXIV | 两份窗内和一份窗外近邻实际回放，三公告分段均标 Fri 24 Mar；规则与 [DataCite](https://api.datacite.org/dois) 窗内登记 0 相容，见[原始依据](../_sources/daily-20230326/DISCOVERY.md#例行-arxiv-公告) | 已检查 | 只关闭例行区间 |

## 3. 候选与判断

无已确认候选。窗口、来源受阻和临床题名排除见[发现记录](../_sources/daily-20230326/DISCOVERY.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有候选或新的正面证据命题，无书稿写入。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- GLM 与 ERNIE 的具名仓端点已恢复，不再把两个 403 留作待办。GLM 两条是 README 演示链接删除与模块拼写/模型路径小改；第三条对应的 [PR #235](https://github.com/THUDM/ChatGLM-6B/pull/235)北京 03-25 19:07 公开、03-28 合并。API demo 新增采样参数转发及请求后缓存回收调用，不能据此证明服务启停、运行时显存泄漏修复或同配置性能；仅提案，无可采用新机制，不入选。合并在本窗外，只作跨日去重线索。
- Anthropic Research、Google Pubs/DeepMind、Meta FAIR、DeepSeek、智谱 Research、ERNIE 技术 Blog、MiniMax 的同期日期目录仍受限。只在取得带日期题录或同核心确版与同期明确发布原件后重开对应一源/事件。已读切片与停止点见[记录](../_sources/daily-20230326/DISCOVERY.md#机构切片与分层排除)。
- arXiv 未来出现具名非例行发布、替换或其它渠道更早公开的直接日期依据时，仅重开受影响事件；不由落窗旧榜和空登记排除这些可能。
- 腾讯混元仅在用户明确解除暂停后重开。

## 6. 复核

复核者：主线程（非日报作者）

结论：通过

依据[独立终审](../_sources/daily-20230326/FINAL_INDEPENDENT.md)，核对了完整北京窗口、两份同 SHA 窗内旧榜与窗后近邻、精确登记、分层排除和到期机构切片。两份限额原件恢复后已同步 §2/§5，对影响性 PR 定点审查后仍为零候选、零书稿写入。
