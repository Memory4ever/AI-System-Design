# Daily Research — 2023-04-16

**规范：** V3
**窗口：** 2023-04-15 ～ 2023-04-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:35:39+08:00

## 1. 结论

周六北京窗没有常规 arXiv 公告。实际恢复的榜仍标 04-14，不能把其 496 条算在本窗。机构可核的智谱仓只见两份限定在 README 的操作说明修订，不改变微调、量化或 checkpoint 机制。可核范围没有通过准入的家族，无 Books 改动；保留未能恢复的同期研究档，不推断全行业零发布。

## 2. 来源覆盖

CDX 的统一日期、过滤与分页界限见 [原始记录](../_sources/daily-20230416/DISCOVERY.md#机构入口)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)实取 1492 项按 pubDate 转北京，窗内无；`openai.com/research/` CDX 200 空。 | 受阻 | News 不证完整 Research；缺同窗目录。 |
| SRC-ANTHROPIC | `anthropic.com/research`、`anthropic.com/news` CDX 200 空；日期及主题限域未找到可读技术原件。 | 受阻 | 缺同窗官方 Research／News 目录。 |
| SRC-GOOGLE-AI | [Google Research 博客当日 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-14T16:00:00Z&published-max=2023-04-15T16:00:00Z&max-results=50)零；`research.google/pubs/`、`deepmind.com/research`、`deepmind.com/blog` CDX 200 空。 | 受阻 | 博客切片有效；同期 Publications 与 DeepMind 目录缺。 |
| SRC-META-AI | `ai.meta.com/research/`、`research.facebook.com/publications/` CDX 200 空；限域未定位本日正文。 | 受阻 | FAIR 同期目录或具名原件欠缺。 |
| SRC-QWEN | [阿里官方通义 04-11 发布](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)在窗外；`qwenlm.github.io/` 本窗 CDX 200 空。 | 受阻 | 不能用产品先前发布排除此窗同期技术材料。 |
| SRC-DEEPSEEK | `www.deepseek.com/` CDX 200 空。 | 受阻 | 缺同期可检索档或已证实历史入口开始时点。 |
| SRC-MOONSHOT | `platform.kimi.com/blog` CDX 200 空。 | 受阻 | 缺日期范围可核的首发或平台史原件。 |
| SRC-TENCENT-HUNYUAN | 依用户暂停，不访问研究、替代入口或代码。 | 受阻 | 解除暂停后才重开。 |
| SRC-ZAI | `www.zhipuai.cn/zh/research` CDX 200 空；[主仓定窗](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-14T16%3A00%3A00Z&until=2023-04-15T15%3A59%3A59Z&per_page=100)两条，两份 [补丁筛选](../_sources/daily-20230416/DISCOVERY.md#机构入口)已读。 | 受阻 | 可核补丁无实质贡献；缺独立同期论文/发布目录。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)，`x-tt-locale` US/CN × 论文/博客实返 11/0/0/0，均无续页。英文论文 `PublishDate` 转 BJT，无 04-15，最近前后为 02-20 和 05-25；Research CDX 空。 | 已检查 | 只覆盖现行可枚举年档，不能替代同期历史目录。 |
| SRC-BAIDU-ERNIE | `ernie.baidu.com/blog/zh/` CDX 200 空；PaddlePaddle/ERNIE 主分支及 develop 的 date-bound API 均 403。 | 受阻 | 两个 API 没有读到提交集；需有界目录或官方原件。 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将首个开源 MiMo 推理模型定在 2025-04。 | 不适用 | 仅指注册的 MiMo 公开线。 |
| SRC-MINIMAX | `www.minimax.io/blog`、`www.minimaxi.com/blog` 精确 CDX TLS 失败；技术限域没有恢复同日发布原件。 | 受阻 | 需要可重放的档案定位或具名原发布。 |
| SRC-ARXIV | [2023 同期日历](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)与 [当日捕获](../_sources/daily-20230416/20230415.arxiv.20230415013237.html.gz)独立核对。重放 New/Cross/Replace 皆 04-14，DataCite 日期查询仅旁证零登记。 | 已检查 | 限正常 CS 公告事件；不扩至站外首次公开。 |

## 3. 候选与判断

可核范围无通过准入的材料。未把历史旧榜、词面检索、日期不明的潜在线索或只改文档的补丁加入候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

无 Books 改动。智谱 `c34ad40` 新增本地基座路径文字；`e182e13` 的旧/新 checkpoint 和 config 示例先前已存在，当次只改列表 Markdown、同义措辞与量化行注释，未改变运行和兼容语义。两项均不进入 Ch30 或 Ch35。

## 5. 缺口与下一步

**本窗终态保留项：** §2 各机构的空索引或 TLS/403 所对应的未恢复同期目录；用有明确原始时间的官方日档、精确版本技术正文或可定位有效快照，定点重开该来源。如发现本窗确有官方 arXiv 特别公告，按准确 04-15 档头、事件版本和证据恢复对应条目。Hunyuan 只等待明确的解除暂停授权。上述保留项不用于正面证据、Books 或无遗漏断言，也不支持任何性能或安全保证。

## 6. 复核

复核者：主协调（非作者）

结论：通过

[整日独立复核](../_sources/daily-20230416/FINAL_INDEPENDENT.md)核实榜头为 04-14、两份智谱补丁没有机制变化、Seed 四切片日期不落窗，并检查 RSS/CDX 限定和暂停隔离。无候选和 Books 改动，未重审前一日旧榜。
