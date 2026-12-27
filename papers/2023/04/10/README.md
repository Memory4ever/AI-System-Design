# Daily Research — 2023-04-10

**规范：** V3
**窗口：** 2023-04-09 ～ 2023-04-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:43:58+08:00

## 1. 结论

北京 04-09 的官方 arXiv 快照仍列 04-07 批次，下一份实读公告是北京 04-10；Google Research Atom 与 OpenAI News 切片无当窗条目。确认 1 项候选：ChatGLM-6B 演示入口默认不再请求 Gradio 创建公共分享链接，不等于部署不可达或增加认证。受影响的可见性边界已审，Ch72 已有覆盖，无书稿写入；整日独立复核通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 项换算日界，本日 0，Research 精确 CDX 空。 | 受阻 | 当前 News 不代同期 Research。 |
| SRC-ANTHROPIC | [同期 Research 捕获](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)可见三月中至五月初邻项；精确日窗 CDX 空。 | 受阻 | 无完整历史分页。 |
| SRC-GOOGLE-AI | [日窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-04-08T16%3A00%3A00Z&published-max=2023-04-09T16%3A00%3A00Z&max-results=50) 0；Google Pubs/DeepMind Research 精确 CDX 空。 | 受阻 | 博客结论不覆盖论文档。 |
| SRC-META-AI | [Newsroom 日期 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-08T00:00:00&before=2023-04-10T23:59:59&per_page=100&_fields=link,date_gmt,title)一条且在北京 04-10；旧 FAIR Publications 精确 CDX 空。 | 受阻 | Newsroom 不是完整的研究目录。 |
| SRC-QWEN | [Qwen 官方博客](https://qwenlm.github.io/)精确 CDX 空；[官方回顾](https://qwenlm.github.io/blog/qwen/)只约束后续具名开源起点。 | 受阻 | 缺本日具名技术公开原件。 |
| SRC-DEEPSEEK | 注册主页精确 CDX 空，[Coder 仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)仅同年较后的具名公开项目。 | 受阻 | 不以项目起点否定较早组织活动。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)精确 CDX 空。 | 受阻 | 同期技术目录未恢复。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问任何备用来源。 | 受阻 | 仅用户解除后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)精确 CDX 空；仓图窗内 7 项，[f1407be](https://github.com/zai-org/ChatGLM-6B/commit/f1407bec5f190dfa7d9855d512485a6fecd8bbfe)的演示默认值对应本窗可证的[公共推送](https://data.gharchive.org/2023-04-09-13.json.gz)。 | 受阻 | 具名 GitHub 发布不代实际 Research 目录。 |
| SRC-BYTEDANCE-SEED | [年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四组现行切片 11/0/0/0，日期过滤本日 0。 | 已检查 | 不保证历史全集。 |
| SRC-BAIDU-ERNIE | 官方博客精确 CDX 空，仓 API 限流后本地已捕获 legacy 分支同窗 0 提交。 | 受阻 | 0 只指捕获的历史树，缺同期原始技术公告。 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)与[官方仓](https://api.github.com/repos/XiaomiMiMo/MiMo)支持 MiMo 2025-04 的公开路线。 | 不适用 | 不外推至其他小米研究。 |
| SRC-MINIMAX | 英文、中文 Blog 精确 CDX 均空；机构已存在。 | 受阻 | 暂无本日同期原件。 |
| SRC-ARXIV | [同期日历、两份官方榜及注册复核](../_sources/daily-20230410/DISCOVERY.md)，旧榜 04-07、下期 04-10。 | 已检查 | 只判无已证常规批次，不把邻榜题摘记作本日报内容。 |

没有触发按需技术发布来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM-6B：Web 演示关闭默认公共分享](https://github.com/zai-org/ChatGLM-6B/commit/f1407bec5f190dfa7d9855d512485a6fecd8bbfe) | 2023-04-09 | 启动时不再默认请求公共分享链接，缩小该入口的默认可见性；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 资产与信任边界](../../../../books/part-06-ai-infrastructure/72-security.md#从资产与信任边界开始)与[实际监听和默认值](../../../../books/part-06-ai-infrastructure/72-security.md#生命周期威胁) |

## 4. 证据与知识整合

### [ChatGLM-6B：Web 演示关闭默认公共分享](https://github.com/zai-org/ChatGLM-6B/commit/f1407bec5f190dfa7d9855d512485a6fecd8bbfe)

[同期公共主线推送](https://data.gharchive.org/2023-04-09-13.json.gz)事件 `28293043249` 的提交列表含 `f1407be`，UTC 13:01:02 即北京 04-09 21:01:02。`web_demo.py` 精确前后版本仅将同一 `demo.queue().launch(...)` 的 `share=True` 改为 `share=False`，未改队列、打开浏览器参数、模型入口或本地监听参数。[Gradio 3.24.0 实现](https://github.com/gradio-app/gradio/blob/v3.24.0/gradio/blocks.py#L1547-L1613)在本地服务不可达的环境有单独处理，其常规分支在 `self.share` 为真时尝试建立分享链接；显式关闭会跳过该自动路径。该项目当时的 Gradio 依赖未钉版本，未启动实例或实测公网可达，不据此推断其他版本、代理、监听地址、认证或生产安全。Ch72 已将实际默认值、网络可达性与访问授权分别核验，无书稿差额。排除仅属文档依赖说明的 #439、第三方制品链接 #477 及不在本窗的 Meta Newsroom 近邻，见[原始记录](../_sources/daily-20230410/DISCOVERY.md)。

## 5. 缺口与下一步

**本窗终态保留项**：§2 受阻的同期机构档案及暂停来源，不用于正面证据、Books 或无遗漏断言。取得可按北京 04-09 裁切的同期官方目录、具名发布或 arXiv 特别公告时定点重开对应项；混元仅在用户解除暂停后重开。演示部署状态不是本文采用命题；若新增特定实例的依赖锁或可达性证据，只定点重开该部署主张。

## 6. 复核

复核者：主协调，非本日报作者

结论：通过

[整日独立复核](../_sources/daily-20230410/FINAL_INDEPENDENT.md)核查当窗旧榜和窗后边界、公开推送以及精确代码差异，确认 Ch72 对实际可见性和认证分责的覆盖；复查代表性文档排除及机构档案保留条件。
