# Daily Research — 2023-04-17

**规范：** V3
**窗口：** 2023-04-16 ～ 2023-04-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:38:50+08:00

## 1. 结论

北京周日窗无常规 arXiv 公告。智谱 ChatGLM-6B 的 04-16 公开主支有可证的多卡接口变更，但父版本已有相同的设备放置、分发和 offload；本次局部接口修订不入候选。INT8 制品文件早已上传，不能把公告当权重首次公开。可核范围无候选和 Books 改动。

## 2. 来源覆盖

精确归档查询范围与 CDX 请求参数见 [发现记录](../_sources/daily-20230417/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)1492 项按 BJT 当窗 0；`openai.com/research/` CDX 200 空。 | 受阻 | RSS 非 Research 目录；同日开发社区帖子非作者发布。 |
| SRC-ANTHROPIC | `anthropic.com/research`、`anthropic.com/news` 同窗 CDX 空。 | 受阻 | 需要同期技术档或具名原始正文。 |
| SRC-GOOGLE-AI | [Google Blog Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-15T16:00:00Z&published-max=2023-04-16T16:00:00Z&max-results=50)零；`research.google/pubs/`、`deepmind.com/research`和 `deepmind.com/blog` CDX 200 空。 | 受阻 | Blog 窗可核，不能代论文目录及 DeepMind。 |
| SRC-META-AI | 当前 `ai.meta.com/research/` 同窗 CDX 空；旧 Publications 有 [20230416074122 捕获](https://web.archive.org/web/20230416074122id_/https://research.facebook.com/publications/)，原始与普通重放 TLS 失败。 | 受阻 | 唯一已定位的同窗历史页正文待恢复。 |
| SRC-QWEN | `qwenlm.github.io/` CDX 200 空；模型官方通义产品 04-11 的发布在窗外。 | 受阻 | 缺当日可检索的技术原件，不能当作产品不存在。 |
| SRC-DEEPSEEK | `www.deepseek.com/` CDX 200 空。 | 受阻 | 缺同期可检索目录或原始模型历史入口。 |
| SRC-MOONSHOT | `platform.kimi.com/blog` CDX 200 空。 | 受阻 | 缺同期可检索档与当期平台线原件。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问原入口及镜像。 | 受阻 | 只在用户解除后重开。 |
| SRC-ZAI | [官方主支日期页](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-04-15&until=2023-04-17)和 [13Z 公开 PushEvent](../_sources/daily-20230417/GHARCHIVE_28446363442.json)确认接口修订的公开时刻；Research 入口 CDX 200 空。 | 受阻 | 具名审阅不证明首次支持多卡；缺同期独立研究目录。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)按 `x-tt-locale` US/CN × 论文/博文为 11/0/0/0、均无下一页；`PublishDate` 换算北京，04-16 无条目，邻界 02-20 和 05-25。 | 已检查 | 仅覆盖现行可筛年档，不证明同期全集。 |
| SRC-BAIDU-ERNIE | `ernie.baidu.com/blog/zh/` CDX TLS 错误；[develop date-bound API](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-15T16%3A00%3A00Z&until=2023-04-16T15%3A59%3A59Z&per_page=100)403。 | 受阻 | 未读取提交日档，要可访问目录或具名原件。 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将首个开源 MiMo 推理模型定在 2025-04。 | 不适用 | 仅指注册 MiMo 线。 |
| SRC-MINIMAX | 中英文两博客精确 CDX TLS 失败；官方域名补检无可核同日模型正文。 | 受阻 | 缺同期存档入口或具名技术发布。 |
| SRC-ARXIV | [同期规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)及 [实际重放](../_sources/daily-20230417/20230416.arxiv.20230416010459.html.gz)：周日北京窗尚未轮到纽约周日 20:00；榜的三个段落都停在 04-14。DataCite 0 仅旁证。 | 已检查 | 限 arXiv 常规 CS 榜，不做站外零发布判断。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

可核范围没有通过准入的材料。[ChatGLM-6B 多卡接口修订](../_sources/daily-20230417/DISCOVERY.md#具名排除chatglm-6b-多卡接口修订)有当日公开依据，但未改变已有的按层放置与分发方案。

## 4. 证据与知识整合

没有 Books 改动。[4f95c09 与 parent](../_sources/daily-20230417/DISCOVERY.md#具名排除chatglm-6b-多卡接口修订)文本与 AST 对照显示默认放置和多卡调度方式不变。变更把入口拆成模型 helper，移除 tokenizer/temp_dir 参数，单卡 helper 不再显式执行 `eval()`；该差异无运行验证，不能据此声称模型模式、兼容或吞吐实际回归。后一天的加载实现改动不回填本日。

## 5. 缺口与下一步

**本窗终态保留项：** §2 未恢复的同期目录，仅在具日级档案、有实际正文的 Meta 旧页、或可复核的版本化官方发布出现后定点重开。04-14 文件上传不等于 INT8 权重首次公网可用：只在有日期的同期可读仓快照或明确发布记录到手后定点重开该制品事件，不影响已确认的 04-16 主支公开推送。混元只在用户解除暂停后定点重开。保留项不用于正面证据、Books 或无遗漏断言，也不支持性能或安全保证。

## 6. 复核

复核者：主协调（非作者）

结论：通过

[整日独立复核](../_sources/daily-20230417/FINAL_INDEPENDENT.md)核实常规公告停在 04-14、公开事件与直接父版分别可证、已有多卡方案不因接口修订被重记为首次支持、INT8 上传和公网首次可用性分开；抽核 Google、Seed、受阻范围与暂停隔离。无候选和 Books 改动。
