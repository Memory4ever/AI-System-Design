# 2023-09-24 Daily：2023-09-23 来源窗

独立窗口：北京时间 2023-09-23，UTC `[2023-09-22T16:00:00Z,2023-09-23T16:00:00Z)`，美东夏令时周五 12:00 至周六 12:00。不查混元，不用 Catchup；近邻只用于日期归属、差额和停止边界。

## arXiv

- [2023 年同期公告规则与发号条款](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)说明周五、周六不发常规批；前后两个名义时刻为北京 09-22、09-25 的 08:00，不用于推单篇公开日期。
- [CS new CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230922&to=20230926&output=json&filter=statuscode%3A200)在范围内返回 `20230923124230`。[实际回放](https://web.archive.org/web/20230923124230id_/https://arxiv.org/list/cs/new)约 1.18 MB，New、Cross、Replacement 三个栏头均为 `Fri, 22 Sep 23`，最后编号 594；停在栏头、末号和具名定位，不把旧批作题摘队列。
- [CS recent CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Frecent&from=20230922&to=20230926&output=json)返回 09-23 的五个指针，[窗内末次回放](https://web.archive.org/web/20230923124336id_/https://arxiv.org/list/cs/recent)的最新栏头为 `Fri, 22 Sep 2023 (showing first 25 of 405 entries)`；停于最新栏头，不把 recent 的 405 与 new 的三栏总号当同分母。CS new 09-24～10-02 exact CDX 只返回 09-30 13:33:30Z；[09-25 最邻回放查询](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20230925010000)仍指回 09-23。相邻日期材料不并入本日。
- [DataCite 2309 月份窗内登记](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.%2A+AND+registered%3A%5B2023-09-22T16%3A00%3A00Z+TO+2023-09-23T16%3A00%3A00Z%5D&page%5Bsize%5D=1)为 0；前一日相同切片亦 0；[后续正常批登记阳性对照](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.%2A+AND+registered%3A%5B2023-09-24T16%3A00%3A00Z+TO+2023-09-25T16%3A00%3A00Z%5D&page%5Bsize%5D=1)为 728，示例 `2309.12759` 登记于 09-25 01:20:49Z。只证月前缀下登记及该查询有阳性，不证 Cross/Replace、撤回或任何未归档例外事件。

## 具名日期与重复

- [DeepMind 09-23 的影响函数出版页](https://deepmind.google/research/publications/56635/)与 [2305.16971v1](https://arxiv.org/abs/2305.16971v1)对应同作者、同题、同关键结论：训练轨迹参数发散限制长期留一重训预测，但受限纠错可用短步微调。原件只有 v1，唯一提交是 05-26 14:26:36Z；对应 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2305.16971) 为 `arxiv.content/findable`、05-29 01:11:29Z 登记，已证明窗前存在，不用 09-23 的索引日期重记。当前作者条目没有额外方法或评测，非 Anthropic 的另一篇。
- [Meta CoVe v1](https://arxiv.org/abs/2309.11495v1)是 09-20 提交，v2 为 09-25 提交；09-23 传播帖转述不证明当窗发生新 arXiv 事件。编译优化报道相邻日期的可核主件是 [2309.07062](https://arxiv.org/abs/2309.07062)，不以二手报道时点重计为新论文。
- [OpenAI RSS](https://openai.com/news/rss.xml)按 2023-09 条目日期检查，09-19 07:00Z Red Teaming Network、09-25 07:00Z GPT-4V 系统卡及语音图像产品公告之间无条目；[DALL·E 3](https://openai.com/index/dall-e-3/)另保原页，不能据 RSS 通道静默略去其它 Research 发布。

## 机构目录与工件补查

- [Google Research 同期资料页回放](https://web.archive.org/web/20230923200806id_/https://research.google/pubs/)指向 [可读出版物 JSON](https://web.archive.org/web/20230922180950id_/https://research.google/static/data/publications-66674a24c0b34dbc2ce627b3313b5f54b0c1c07b95aff92a9aa1e20305073a98.json)，数据捕获于北京时间 09-23 02:09。15,017 条中有 413 条 YEAR=2023；只有年字段，题名、venue 和 BibTeX 无明确 09-22/23 字样，不能重建逐日首发清单。[Google Research Blog 九月段](https://research.google/blog/2023/09/)和具名 DeepMind 论文已分查；其余出版目录只在可定日原件到达时重开。
- [FAIR 出版目录](https://ai.meta.com/research/publications/)当前可读相邻切片一侧为 09-27～30，另一侧为 09-21 及更早；结合上面的 CoVe/编译具名信号与下面的 Llama 确版变更。当前目录不能证明历史版本从未列过其他条目。
- [Moonshot 作者仓](https://github.com/MoonshotAI)的可读默认分支窗内查询为空且无下一页；[作者主页同期 CDX](https://web.archive.org/cdx/search/cdx?url=www.moonshot.cn%2Fabout%2F&from=20230901&to=20230930&output=json)未提供本窗原件。MiniMax 官方 Blog/About 及 [同期 CDX](https://web.archive.org/cdx/search/cdx?url=www.minimax.io%2Fblog&from=20230901&to=20230930&output=json)没有恢复可读日段；两者的作者域日期/语义补查未发现指向本窗的一手具名项。DeepSeek、智谱、Seed 技术博客的官方入口同期 CDX 同样未获得本窗原件。空目录、空 CDX 与现代仓库不是零发布证据。
- [Anthropic Newsroom 历史段](https://www.anthropic.com/news?subjects=alignment)给出 09-19、09-23、09-25；[09-23 作者稿](https://www.anthropic.com/news/prompting-long-context)明记 Published，按官方日期归属。Evaluation、Results、脚注 1 及两张原图均已对读。70K/95K 是原图标记；正文另外有拼接时约 75K/90K 的表述，不倒推出每组实际截断长度。指向当前 Cookbook 的跳转不等于核验当期 notebook；本次只依赖作者正文和原图。
- GitHub 主线 REST commits，`since=2023-09-22T16:00:00Z`、`until=2023-09-24T16:00:00Z`、`per_page=100`，联合结果后按本日左闭右开 UTC 切片。QwenLM/Qwen、zai-org/ChatGLM2-6B、zai-org/ChatGLM-6B、PaddlePaddle/ERNIE 返回空；QwenLM/Qwen-VL 仅 [a1f5e1f7](https://github.com/QwenLM/Qwen-VL/commit/a1f5e1f7aed3b2925db10775d98237aaa745ab7b)（07:21:46Z 只改 RefCOCOg Markdown 标题级别）；facebookresearch/llama 仅 [4660bd3b](https://github.com/facebookresearch/llama/commit/4660bd3b288d1beabe68bb724dfe18d2d55e768b)（01:24:39Z 在已有下载流程增加恢复传输，不改模型、读取协议或校验）。计量只是已存主线提交；两件有原补丁，可直接排除贡献，不需用精确公开时钟补成候选。
- [Seed 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)：前端 `x-tt-locale: US`、type 1 的 `total=11`，实得 11 条，`has_more=false`，按 `ArticleMeta.PublishDate` 转北京，09-09 至 10-20 间无标日，不把年份切片论文都逐篇审。CN type 1、US/CN type 2 为空；没有博客历史正文证据。
- [百度千帆平台更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)已恢复明确年份的九月表。09-22 的知识库、训练与 ERNIE-lite 变更和 09-25 插件 API 属窗外，2024 段同月日的 ERNIE 4.0 Turbo 不混入；仅核本窗夹点。

## 表外运行时与 Agent 发布

- [GitHub release API](https://api.github.com/repos/langchain-ai/langchain/releases/tags/v0.0.300) `published_at=2023-09-22T17:02:41Z` 为北京 09-23 01:02:41；[PyPI 确版 JSON](https://pypi.org/pypi/langchain/0.0.300/json) 的最早文件时间为 09-22 17:02:47.665166Z。是正式发布，不是 Git commit 日期的推断。
- Python 分发查漏：PyPI 公开包 JSON 的 `releases` 取每版最早 `upload_time_iso_8601`，筛 UTC 09-22T16:00Z 到 09-24T16:00Z。vllm、transformers、accelerate、optimum、llama-cpp-python、text-generation 空；langchain 只有 v0.0.300。不会排除未发包的公开 commit、厂商模型工件或其他包。
- v0.0.300 release notes 的 #10873、#10938 对应正文检索改动；以精确标签前后实现复核，不采版本名罗列。#10928、#10869 的实际补丁分别关闭为默认模板变量替换及单后端读序修复，并入同族，不独立评分；文档和表格改动不逐个深审。等模型质量、并发运行和失败实验未复现。
