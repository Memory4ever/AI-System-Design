# 2023-07-17 Daily：来源与制品查漏

北京时间 07-16，UTC 自 07-15 16:00 至 07-16 16:00（不含末点）。未取 Catchup、暂停源或周源。

## arXiv 原榜

[精确同窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230715160000&to=20230716155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest)及扩到 07-15～17 的查询均 TLS 失败，非空索引。用 [Availability](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20230716150000)定位代表回放。窗首 07-15 16:07:46Z 回放 TLS/503；中段普通路径 TLS、原版随后恢复。三份完整原件核 Memento-Datetime；按每一 dt 的主 Abstract 链顺序复算。

| UTC 原件 | 标题日及 New/Cross/Replace | 有序 ID 哈希前缀 |
| --- | --- | --- |
| [07-16 04:59:01](https://web.archive.org/web/20230716045901id_/https://arxiv.org/list/cs/new) | Fri, 14 Jul；225/39/130 | 9c66535a9399f702 |
| [07-16 14:58:54](https://web.archive.org/web/20230716145854/https://arxiv.org/list/cs/new) | 同一旧榜同序 | 9c66535a9399f702 |
| [07-17 01:02:40](https://web.archive.org/web/20230717010240/https://arxiv.org/list/cs/new) | Mon, 17 Jul；238/32/130 | 7570736166a1c7a4 |

[当期规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)下，美东周六 12:00～周日 12:00 无常规公告，周日 20:00 在窗外。[指定 DataCite 登记补检](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-15T16%3A00%3A00.000Z+TO+2023-07-16T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)返回 total=0,totalPages=0。只作有界组合，不推所有专题档、非常规更正或全部发行方；不逐篇外扩两组旧/次新榜。

## 机构检查

- OpenAI [RSS](https://openai.com/news/rss.xml)实取 1,481 条，窗口 0，邻接 07-07 / 07-18。旧 Research CDX TLS，最近快照查询无可用原件。Anthropic [07-14 22:06:22Z 窗前 Research](https://web.archive.org/web/20230714220622/https://www.anthropic.com/research)可读研究选编；Research/News 同窗 CDX 及旧 News 回放 TLS，窗前页不是日覆盖。
- [Google Research 7 月档](https://research.google/blog/2023/07/)两页同序 9 个文章，07-11/23 夹窗；[DeepMind 历史新闻](https://deepmind.google/blog/page/11/)查具名线索，两家 Publications 精确入口 TLS。[FAIR 07-16 04:12:24Z](https://web.archive.org/web/20230716041224id_/https://research.facebook.com/)有六张研究卡，所见动画与 [2305.20041](https://arxiv.org/abs/2305.20041)同题早稿；另有儿童绘图、检索、磁盘、点云、姿态合成。Publications 最近索引 07-13 在窗前，精确 CDX TLS。
- [GitHub 窗口过滤样例](https://github.com/QwenLM/Qwen/commits/main/?since=2023-07-15T16%3A00%3A00Z&until=2023-07-16T15%3A59%3A59Z)：十份实际 200；两 Qwen、DeepSeek-Coder、Moonshot 两站点仓、ChatGLM-6B、ERNIE main/develop、MiniMax-01 共九支无提交，ChatGLM2-6B 的一条见下。这些机构的历史 CDX TLS，不能以分支代目录。
- Seed [官站英文论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&order_desc=true&page_token=0&count=10)偏移 0/10 实得 10+1、末页无 token，论文 ID 15/29 的目录日期为 06-13/08-28；英文博客年筛 0。旧索引 TLS。小米[发行人报告第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)仅把首个开放 MiMo 推理模型定于 2025-04。腾讯暂停，未访问。

## ChatGLM2 INT4：差额和日期分开

- GitHub [9d50b01 原始 patch](https://github.com/zai-org/ChatGLM2-6B/commit/9d50b01310ad8f489e07accab3f2089c77822e71.patch)在 07-16 15:21:19 +08:00，仅把 README 从基础模型临时量化替换为直接加载 INT4 型号。作者 [HF 历史](https://huggingface.co/api/models/zai-org/chatglm2-6b-int4/commits/main)中已见 06-25 权重与 tokenizer 上传；[06-27 10:07:26Z 的同仓公开讨论](https://huggingface.co/api/models/zai-org/chatglm2-6b-int4/discussions/1)给旧制品已可见上界，不传给后续修订。
- [5579a9f 量化原始 diff](https://huggingface.co/zai-org/chatglm2-6b-int4/commit/5579a9f4c07b1dde911efedfba78af372aacd93a.diff?file=quantization.py)约 2.6 MB，只核 Python 显式路由和 dtype/尺度，不解析嵌入二进制。W8A16Linear 从总是展开权重再 mm，改为仅激活矩阵行数 m>8 保留旧路径，m≤8 调用接受 packed weight 和 per-channel scale 的 quant_gemv；新 quant_gemm helper 并非这一分支的调用。8 是该处行数，不是请求数或通用最优点；没有数值、硬件、完整负载性能对照。
- [8049563 prefix diff](https://huggingface.co/zai-org/chatglm2-6b-int4/commit/80495634a33c9eb7ac6bfcbd23bd96df48b0eb85.diff?file=modeling_chatglm.py)把启用投影时的输入/输出宽度绑到 2 × num_layers × kv_channels × multi_query_group_num，内部仍用 hidden width；另有 inference mode 变更，不承诺旧适配器或跨模型缓存仍兼容。[71189e7 tokenizer diff](https://huggingface.co/zai-org/chatglm2-6b-int4/commit/71189e7b356f501d232da8ded388befced18499b.diff?file=tokenization_chatglm.py)关闭输出空格清理并显式给 unk_token，不表示改变词表或训练输入。
- 三条确版提交钟是北京时间 15:08:54、15:09:21、15:10:46；[08-02 后继记录](https://huggingface.co/zai-org/chatglm2-6b-int4/commit/382cc704867dc2b78368576166799ace0f89d9ef)列量化修订为父，但不能用后继的 commit 字段本身证明实时公开。没有核到该修订束在 07-16 公开的发行日志或同期原件，故不先入候选。最接近的 [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)已区分低精度权重、解包、工作区及 target shape；未采用待确日制品，不改书。

独核交接：重算三个实际榜及窗口；核 14 个来源的实际范围、三条修订的身份、日期隔离及现有 owner。未将未确日材料写成确定发布、零命中或 Books 证据。
