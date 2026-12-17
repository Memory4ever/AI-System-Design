# 2023-12-24 Daily：周末实榜、机构检查与首批

来源窗：2023-12-23 BJT，UTC [12-22 16:00, 12-23 16:00)。检查开始：2026-12-09T22:26:24+08:00。

## arXiv 与代表排除

- [同期规则](raw/arxiv-schedule-20231219.md)无周五 ET 公告，所以下一个 BJT 日在常规槽上无新榜，但这是名义规则。[CDX](raw/arxiv-cs-cdx.json) exact 返回本 UTC 日 117 条捕获；实重放 [04:48Z](raw/arxiv-cs-20231223044821.html)、[05:03Z](raw/arxiv-cs-20231223050342.html)、[15:47Z](raw/arxiv-cs-20231223154724.html) 都是 200 并逐字节一致（SHA256 `8a943bc101c69613da3530643eba30dce5642b4cb67c9dbed980124029dc7fed`，依非作者回执逐文件重算）。三段均标 Fri 22，确认可取得的 CS 实榜仍是上一批，未把旧 554 榜位重跑或认成本批命中。覆盖仅限常规 CS 公告，不能排除其他渠道异步发布。
- [DataCite](raw/datacite-window-p1.json)：第一请求查询 `client-id=arxiv.content`、2312 DOI 和全窗 `registered`，HTTP 200、total 0、无下一页；仅是该登记谓词零，不是 arXiv/其他机构全量零。具名反侧 [SOLAR v1](https://arxiv.org/abs/2312.15166v1) 的确在 12-23 05:11:37Z 提交，但不能在星期六等同公告；[DOI 上界](https://api.datacite.org/dois/10.48550/arxiv.2312.15166) 12-27 03:26:32Z，考虑下一正常工作日与 12-25 EST 假日后定点交真实窗口。较早的 [Upstage DUS 公告](https://www.upstage.ai/news/solar-10-7b-emerges-as-worlds-top-pre-trained-llm) 以及 [12-12 起权重提交记录](https://huggingface.co/upstage/SOLAR-10.7B-v1.0/commits/main) 属不同事件，不用提交时间倒填 12-23。
- 百度标准测试的同期新闻为报道线索；[百度官方原件](https://cloud.baidu.com/news/news_747c5551-1df7-40d8-be08-8d7910df2531) 12-25 发布，叙述 12-22 会议。仅有通过信息和能力维度，非本窗方法/协议正文。未触发扫描 MLCommons 等无关来源。

## 日级机构入口

| 入口 | 已检查范围与界限 |
| --- | --- |
| OpenAI | [同期研究索引 12-23 04:14 BJT](raw/openai-research-20231222201400.html) HTTP 200；读研究链接及日期块，邻近可证事项为 12-14。另 [RSS](https://openai.com/news/rss.xml) 解析 1,450 条到末，2023-12 样本只到 12-14，无 BJT 12-23 条。官方域同日查询未识别另有原技术页；检验范围不扩张成 OpenAI 产品日志。 |
| Anthropic | [Research](https://www.anthropic.com/research) HTTP 200 当代首屏；对 [www News 的 12-22～25 CDX](raw/anthropic-www-news-cdx.json)、[Research CDX](raw/anthropic-research-cdx.json) exact 及域内日期检索都未取回同期目录。隔离这条档案限制，若得带原日的研究列表/原项目公告才定点重开；不作零。 |
| Google | [Research 月档](https://research.google/blog/2023/12/) HTTP 200，最近一篇 12-22 年度汇编，月档无 23 日；[DeepMind 列表页 8](https://deepmind.google/research/publications/page/8/) HTTP 200，另按 12-23 精确日期与条目主题域查询，未识别可恢复具名候选；现有目录不是全部论文时标。 |
| Meta | [Research](https://ai.meta.com/research/) HTTP 200 当代目录；[Meta 官方 Blog 归档](raw/meta-blog-20231223175111.html.gz) 实取 200，标题 AI at Meta Blog，12-24 01:51 BJT 的近右界快照，所见最新有明确原日的研究发布为 12-07 Purple Llama/FAIR；另对同日补检，无具名原始研究，不外推论文目录。 |
| Qwen | [历史产品 README](https://raw.githubusercontent.com/QwenLM/Qwen/main/README.md) News 列 2023-11-30 最新重要模型件；[本期主支日期过滤](https://github.com/QwenLM/Qwen/commits/main/?since=2023-12-22&until=2023-12-24) 200 显示 No commits history。API 403 已用网页替代；限该主要项目。 |
| DeepSeek | [DeepSeek-LLM README](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-LLM/main/README.md) 200 指向 2401.02954、7B/67B；[DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2023-12-22&until=2023-12-24) 和 [DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-12-22&until=2023-12-24) 主支日期过滤均 HTTP 200，实见 No commits history；后者是 API 403 的网页替代。只确认这两个日期切片，不替其他官方公告。 |
| Moonshot | [Kimi Blog](https://platform.kimi.com/blog) 200，仅现行内容；[CDX 近窗](raw/kimi-blog-cdx.json) 无记录，官方域及 MoonshotAI 日期检索未定点恢复旧成果。重开条件为带当日可核发布日期的同主题文章或项目。 |
| 混元 | 用户要求维持暂停，不访问。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research) 200 未给可追溯日级目录；[ChatGLM3 本期 GitHub 主支](https://github.com/zai-org/ChatGLM3/commits/main?since=2023-12-22&until=2023-12-24) 200，12-23 16:23 BJT 合入一组微调示例修改。与 12-24 TensorRT-LLM 示例分别处理。见下方拟入选。 |
| Seed | [2023 论文 US 原件](raw/seed-2023-type1-US.json) 页号 0、count 20、`total=12`、实际返回 11 条、无下页，逐条看 `ArticleMeta.PublishDate` 和标题，最晚 BJT 12-12 Vista-LLaMA，次为 12-04 PixelLM；[CN](raw/seed-2023-type1-CN.json) 有 total 无明细，[博客 US](raw/seed-2023-type2-US.json) 与 [CN](raw/seed-2023-type2-CN.json) 无明细。现行前端 200，其论文请求明确加 `x-tt-locale: US`。缺失的 1 条及 CN/博客历史不能归零，取得可分页历史结果或有原日同主题索引后定点恢复。 |
| 百度 | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 200、[同期附近 CDX](raw/baidu-blog-cdx.json) 无、项目 release API 403；[千帆 2023-12 日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 200，12-21 后直至 12-26，无本窗行。保留 ERNIE 原研究目录不可复见的限制，不以千帆替代。 |
| MiMo | [小米 2025 报告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 明载 MiMo 2025 年 4 月首发，当前同名项目对本窗不适用。 |
| MiniMax | [技术博客](https://www.minimax.io/blog) HTTP 200 当代目录；[近窗 CDX](raw/minimax-blog-cdx.json) 空，官方域日期未识别原件。若取得同期确切带日期原文只重开该材料，不由当前列表宣称全覆盖。 |

## 拟入选：ChatGLM3 微调示例的 adapter 存取合同

[主支合入 #643/提交 174470a](https://github.com/zai-org/ChatGLM3/commit/174470a39343647e2780f8fd9d0edbf4786cdb23) 的 BJT 日为 12-23。[代码差分 0ffbe4c](https://github.com/zai-org/ChatGLM3/commit/0ffbe4cae8b40b93b24e902b7797d4b3f4bc092a) 的 base-model trainer 两条类型分支都改变保存路径；选择可训练张量再调用 `save_pretrained` 只适用于 `PreTrainedModel`，不是例中 PEFT 包装默认的 adapter-only 出口。消费端 `composite_demo/client.py` 的 prefix 分支同次调整设备放置，仍读旧式 `.bin` 和 `prefix_encoder` 键，不是 base-model LoRA 出口的配对加载器。经[非作者校准](CALIBRATION.md)收窄，评分与证据见[日报 §4](../../24/README.md#4-证据与知识整合)。同期[删除示例数据](https://github.com/zai-org/ChatGLM3/commit/9619d56262dc402bff41e4eabe1da083f5eb7525)无稳定设计增量，不由删除推断许可、隐私或数据迁移；不在仓库放无关样本。
