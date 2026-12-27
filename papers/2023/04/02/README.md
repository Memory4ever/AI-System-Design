# Daily Research — 2023-04-02

**规范：** V3
**窗口：** 2023-04-01 ～ 2023-04-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:51:12+08:00

## 1. 结论

Google 原 Atom 证实 ViT-22B 博文落在本窗，但并行层、QK 归一化和 TPU 分片已见 2 月原稿。ChatGLM-6B 的公开推送改变评测前处理的 padding 时点，但未证实修正评价行为。同期日程、北京日界、原榜快照与注册补检支持本窗没有常规 arXiv 新公告批次。已核范围无准入家族或 Books 差额；非作者复核通过，机构档案保留不作全窗无新增断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 项换算日界 0，Research 精确 CDX 空。 | 受阻 | News 不代同期 Research。 |
| SRC-ANTHROPIC | [同期 Research](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)可见 03-16/05-04 邻项；精确 CDX 空。 | 受阻 | 旧捕获只支持可见题录。 |
| SRC-GOOGLE-AI | [Google 原 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-31T16%3A00%3A00Z&published-max=2023-04-01T15%3A59%3A59Z&max-results=150) 1 项，ViT-22B 是[旧论文](https://arxiv.org/html/2302.05442v1)解说，Pubs 与 DeepMind Research 精确 CDX 空。 | 受阻 | Atom 不代两家同期论文目录。 |
| SRC-META-AI | [Newsroom 日期 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-31T00:00:00&before=2023-04-02T23:59:59&per_page=100&_fields=link,date_gmt,title)一项 WhatsApp 应用叙事排除；旧 FAIR Publications 精确 CDX 空。 | 受阻 | 资讯与当前 Blog 不代同期 FAIR。 |
| SRC-QWEN | 官方 Blog 精确 CDX 空；[04-11 Tongyi 宣布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)仅作近界，[8 月开源仓](https://api.github.com/repos/QwenLM/Qwen)不等产品首发。 | 受阻 | 较后发布不能否定当天早期研发公开。 |
| SRC-DEEPSEEK | 注册主页精确 CDX 空，[DeepSeek-Coder 仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)仅较后具名工件。 | 受阻 | 缺同期技术原件。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 精确 CDX 空，官方域内定点未得同期原件。 | 受阻 | 缺同期技术目录或具名原页。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整个来源。 | 受阻 | 仅用户恢复后重开；无替代扫描。 |
| SRC-ZAI | [ChatGLM-6B 同窗主线](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-03-31T16%3A00%3A00Z&until=2023-04-01T15%3A59%3A59Z&per_page=100) 1 页 9 条；[4371f7a](https://github.com/zai-org/ChatGLM-6B/commit/4371f7a57285d94f6c22827418f7cebe2983c0b5)及公开推送已核；Research 精确 CDX 空。 | 受阻 | 具名代码差异不代 Research，同家族次日 position_ids 非该补丁。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客、US/CN 四组为 11/0/0/0、无续页；按 PublishDate 本窗 0。 | 已检查 | 只限现行年档切片。 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)精确 CDX 空；[同日主线](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-31T16%3A00%3A00Z&until=2023-04-01T15%3A59%3A59Z&per_page=100)0 条。 | 受阻 | 主线不代正式历史发布。 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓库创建证据](https://api.github.com/repos/XiaomiMiMo/MiMo) 和 [MiMo 官方技术入口](https://mimo.xiaomi.com/)。 | 不适用 | 该公开产品线的已核工件始于 2025 年，不代表小米此前无其他研究。 |
| SRC-MINIMAX | 英文与中文 Blog 精确 CDX 均空，[发行人简介](https://ir.minimax.io/en/corporate-information/company-profile)仅确认机构当时已存在。 | 受阻 | 缺同期技术目录。 |
| SRC-ARXIV | [2023 公告日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)、[当日官方 cs/new 存档](https://web.archive.org/web/20230401010814id_/https://arxiv.org/list/cs/new) 仍为 03-31 期；[DataCite 日注册补检](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-31T16%3A00%3A00Z+TO+2023-04-01T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 1 页 0 条。 | 已检查 | 限常规休刊与见到的原榜，如出现具名特殊公告、其他原始公开或重大修订证据可定点重开。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

截至当前可核切片，无已准入家族。ViT-22B 博文和 ChatGLM 代码差异不是技术候选，处置原件/日期见[筛选记录](../_sources/daily-20230402/DISCOVERY.md#机构与代表性排除)。

## 4. 证据与知识整合

无候选证据采用或 Books 修改。ViT-22B 日期推断仅对旧论文 v1 公告成立，不把旧论文回填。公开 4371f7a 把源文本 padding 提前到 validation/test 的批量 tokenize，未改目标标签、下游 collator 或评分路径。该版 Trainer 会转发已有的 `attention_mask`，但不会转发 `position_ids`；参考模型从实际 `input_ids` 回退计算位置。不能保证生成等价，也没有证据把本改动识别为纠正评价行为；次日 `padding=False` 与 `position_ids` 转发是独立改动。确切推送与前后代码见[证据记录](../_sources/daily-20230402/DISCOVERY.md#机构与代表性排除)。

## 5. 缺口与下一步

**本窗终态保留项**：§2 受阻的同期机构档案和暂停来源，不用于正面证据、Books 或无遗漏断言。取得可按北京 04-01 裁切的原始目录、具名发布或 arXiv 特别公告时，定点重开相应项；混元仅用户解除后恢复。若出现 4371f7a 对评价正确性影响的第一方说明或控制对照，只重开该条判断。[当日原始记录](../_sources/daily-20230402/DISCOVERY.md)。

## 6. 复核

复核者：主协调，非本日报作者

结论：通过

[整日独立复核](../_sources/daily-20230402/FINAL_INDEPENDENT.md)核验两份三栏旧榜的日期和顺序、ViT-22B 原 Atom 及精确 v1/DOI 日期、4371f7a 公开推送和实际前处理差异，以及限定机构覆盖、代表性排除和无 Books 差额。
