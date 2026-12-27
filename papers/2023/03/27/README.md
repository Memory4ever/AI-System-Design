# Daily Research — 2023-03-27

**规范：** V3
**窗口：** 2023-03-26 ～ 2023-03-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:11:22+08:00

## 1. 结论

本窗 1 个确认家族、1 项标准审阅完成，独立终审通过。ChatGLM-6B #241 的公开提案把整层映射和装载失败后重新物化权重分开；异常不证明缺索引，也不等于张量并行或实测加速。Ch35 已覆盖权重转换与布局映射的职责，无 Books 写入。四份窗内 arXiv 回放仍标上一批，精确 DataCite 0 只支持例行边界；同期可见的 Google Pubs 和 FAIR 部分题录仍不构成日级覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1492 项裁窗 0；Research 可定位档在窗外 | 受阻 | RSS 不等同期 Research 日目录 |
| SRC-ANTHROPIC | [Research 近邻](https://web.archive.org/web/20230326174530/https://www.anthropic.com/research)晚于窗端 | 受阻 | 缺当窗可查看的日期索引 |
| SRC-GOOGLE-AI | [旧 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-25T16%3A00%3A00Z&published-max=2023-03-26T16%3A00%3A00Z&max-results=50)实际 0；[同期 Pubs](https://web.archive.org/web/20230326065955id_/https://research.google/pubs)与底层目录恢复，只标年份 | 受阻 | Pubs 年资料无法分配本日，缺 DeepMind 同期题录 |
| SRC-META-AI | [Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-25T16:00:00&before=2023-03-26T15:59:59&per_page=100&_fields=link,date_gmt,title)实际 0；[同窗 FAIR Research](https://web.archive.org/web/20230325221945id_/https://ai.facebook.com/research/)读可见章节 | 受阻 | 科研卡缺日级索引，新闻不替 |
| SRC-QWEN | [具名发布](https://home.alibabagroup.com/en-US/document-1582482069362049024)在 04-11 | 不适用 | 只限这条路线，不外推其它研究 |
| SRC-DEEPSEEK | [旧域名近邻](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)为 02-01 | 受阻 | 缺同窗具名发布或官网题录 |
| SRC-MOONSHOT | [发行人原始披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)为 2023 年 4 月成立 | 不适用 | 仅 Moonshot/Kimi |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅按用户明确恢复 |
| SRC-ZAI | [旧 ChatGLM-6B 精确窗](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-25T16:00:00Z&until=2023-03-26T15:59:59Z&per_page=100)复取 200、五条提交，归并 [PR #241](https://github.com/zai-org/ChatGLM-6B/pull/241) 为一个具名公开提案 | 受阻 | 这条仓切片已处理，仍无同期 Research 目录 |
| SRC-BYTEDANCE-SEED | [回填年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) US/CN × 类型 1–4 为 11/0/0/0 与 0/0/0/0，实返终页，按北京时间裁窗无行 | 已检查 | 不代表历史与地区全集 |
| SRC-BAIDU-ERNIE | [官方旧仓有界端点](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-25T16:00:00Z&until=2023-03-26T15:59:59Z&per_page=100)复取 200、默认支空数组 | 受阻 | 仓切片已查，仍需同期日期化 Blog 题录 |
| SRC-XIAOMI-MIMO | [官方项目](https://github.com/XiaomiMiMo/MiMo)为 2025 年路线 | 不适用 | 仅 MiMo |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog)入口的近邻在 2026 | 受阻 | 需同期目录或当窗具名材料 |
| SRC-ARXIV | [当窗四份实际榜及 DOI 精确窗](../_sources/daily-20230327/DISCOVERY.md#实际公告边界)，正文各节标 Fri 24 Mar、仅关闭例行边界 | 已检查 | 不代非例行首发、修订与其它渠道 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM-6B 多卡装载提案 #241](https://github.com/zai-org/ChatGLM-6B/pull/241) | 2023-03-26 | 将整层 GPU 归属和 checkpoint 制品 fallback 分开，暴露首启转换代价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 Resharding 为什么比 Load 更难](../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难) |

## 4. 证据与知识整合

### [ChatGLM-6B 多卡装载提案 #241](https://github.com/zai-org/ChatGLM-6B/pull/241)

[官方 PR 记录](https://api.github.com/repos/zai-org/ChatGLM-6B/pulls/241) 的 `created_at=2023-03-26T07:40:33Z`；[同期 GH Archive 7Z](https://data.gharchive.org/2023-03-26-7.json.gz) 的 `27981501337` 给出当时 opened head `8101d75` 与 07:40:34Z，不使用当前后改 head。先公开的 `8826b94` push `27981356755` 为 07:14:10Z，前两个提交在 [5Z 流](https://data.gharchive.org/2023-03-26-5.json.gz)；均落北京时间 03-26。这是同一 PR 家族的公开提案，不是 03-28 才发生的合并或 release。

实际比较了原先单卡 demo、[固定模型尺寸和显存估算的层映射](https://github.com/zai-org/ChatGLM-6B/commit/dc1a3df1ec286233e8dc0cd0ca49ecfda127d9b5)、[按所给 GPU 数分配](https://github.com/zai-org/ChatGLM-6B/commit/4ee042a8e64a00ad070e9321c712cd3b77ae2de4)以及[公开的统一装载代码](https://github.com/zai-org/ChatGLM-6B/blob/8826b947c3cb4901244ed4e3fa9c3f70814a673f/utils.py#L8-L52)。映射把 28 个完整 Transformer 层按连续顺序分配，以 embedding 首卡和 final norm/head 末卡作为两个端点，不按张量维度分片，也不度量当前显存来搜索最优布局。多卡路径先执行 `from_pretrained`，再按 `device_map` 调用 dispatch；遇宽泛 `ValueError` 假定缺索引，先将已有模型按 `max_shard_size='2GB'` 重存，再取缓存路径派发。这里 2GB 是传给分片函数的上限设置，不是整模型大小、实际单文件保证或峰值占用；异常捕获也不验明缺索引。

新能力是把既有权重交给多设备装载，代价包括先装权重的 CPU 驻留、额外磁盘 I/O、索引与层间传输。没有同模型配置的质量、GPU 型号/批量/长度/并发、显存峰值、冷启动或 SLO 实测；未执行该 PR。Ch35 已说明文件载荷与新的物理 owner 不等价，而且 weights-only conversion 与训练 resume 是不同资格；本例是在推理侧以完整层为单元复用已有权重，不把它泛化成训练重切分。采用该现有论点、无书稿写入。

## 5. 缺口与下一步

本窗终态保留项，不用于候选、正面证据、Books 或无遗漏断言：

- OpenAI Research 和 Anthropic Research 缺同期带日题录，现已检查 OpenAI RSS 切片、两站历史近邻；只在出现当窗可读题录或具名同核心第一方发布和北京日证据时重开该机构。
- Google Pubs 的同期目录只有年份字段，DeepMind 旧目录未恢复；FAIR 的同期 Research 面板无日级索引。已读 Google Blog、Meta Newsroom 只是各自的可见窗口切片；若取到同窗可定位到日期的研究题录或具名确版第一方公告，只重开对应机构/事件。
- DeepSeek 历史域名与 MiniMax 英/中文入口未给出本窗题录；智谱 Research 和 ERNIE 技术 Blog 也仍缺同期目录。GLM/ERNIE 查仓已恢复，不再保留原限额待办。仅在取回对应目录或带确切公开日的作者材料后定点重开。各入口与实际停止位置见[发现记录](../_sources/daily-20230327/DISCOVERY.md#机构路线与排除范围)。
- Hunyuan 未查，须用户明确解除暂停。arXiv 若有具名非例行公告、替换或更早正文的有效本窗日期证据，仅重开该事件。

窗外线索：PR #241 的实际合并 `2023-03-28T11:33:05Z` 只用于对应日期去重；不将当次合并计入本窗，若对应发布有独立实质差额，再审该事件。

## 6. 复核

复核者：本对话协调者（非日报及候选论证作者）

结论：通过

[独立准入](../_sources/daily-20230327/ADMISSION_COORDINATOR.md)恢复了官仓切片并重开 #241；[独立终审](../_sources/daily-20230327/FINAL_INDEPENDENT.md)读回具体候选与当时 head、整层派发、宽泛异常的装载界限，核对 Ch35 既有覆盖、实际窗口与四份旧榜、源退出和终态隔离。无 Books 写入；终态后的 V3 格式校验不替代上述复核。
