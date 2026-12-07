# 2024-06-10 Daily 来源核查

目标北京时间 2024-06-09，UTC `[2024-06-08T16:00:00Z, 2024-06-09T16:00:00Z)`。见[日报正本](../../10/README.md)。

## arXiv 当窗证据

- [2024 同期可用的公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)与实际星期日边界同向。目标窗 CDX 查得 159 个状态 200 的时间戳，全部同一 CDX digest，最早 06-08T20:50:40Z、最晚 06-09T15:33:52Z。实际恢复[窗首](https://web.archive.org/web/20240608205040id_/https://arxiv.org/list/cs/new)、[窗中](https://web.archive.org/web/20240609100427id_/https://arxiv.org/list/cs/new)和[窗尾](https://web.archive.org/web/20240609153352id_/https://arxiv.org/list/cs/new)，前控 [Friday 06-07 09:48:08Z](https://web.archive.org/web/20240607094808id_/https://arxiv.org/list/cs/new)，紧邻窗后的 [06-09 16:12:55Z](https://web.archive.org/web/20240609161255id_/https://arxiv.org/list/cs/new)。五份实得 HTML 均 2,578,805 bytes，SHA-256 `43f94a40b8bf91b3f7bba6f4cf95caf2da6f6dbd0485a53a342696b71d9fa8ac`，内页 Friday, 7 June 为 394 New、54 Cross、398 Replacement 共 846。该份榜按内标归属，不复选。
- [后控 06-10 06:12:55Z](https://web.archive.org/web/20240610061255id_/https://arxiv.org/list/cs/new)实得 2,225,111 bytes，SHA-256 `590f7838f17ca45764d88ee68c99d9924af7b2547d12cf3fd79582ad2be2ed8b`，内标 Monday, 10 June，370／48／313。按北京时间作为下一日，不移入本日。
- [DataCite UTC 本窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-06-08T16%3A00%3A00Z+TO+2024-06-09T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000)总量 0，前一周六也是 0；两端工作日分别 849、787，检索按 `arxiv.content` 注册字段，不当公告的替代。06-09 [OAI 的 cs](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-06-09&until=2024-06-09&set=cs)一笔是 [NovelGym exact v1](https://arxiv.org/abs/2401.03546v1)，元数据 datestamp 06-09，正文与 OAI 自身 proof 只有 2024-01-07 提交、无日内修订；没有首发信号。前后工作日 OAI 06-07／06-10 有 494／443，06-08 有零。
- 对 cs.CL/LG/DC/AI 的语言、基础学习、训练与推理、Agent／评估，CV/RO 多模态，以及 AR/PL/OS/PF/IR/MA 系统和应用主题，以整份已证旧榜及本窗元数据证据终止常规查漏。OAI 仅核具名异常，不把旧页打成新的逐项评审队列。

## 工件与已关闭的同日线索

- GLM-4 主仓公网事件 `39127281485`，`public=true`，原仓名 `THUDM/GLM-4`，`repo.id=800839481`，`refs/heads/main`，UTC `2024-06-09T08:11:30Z`。 [原小时](https://data.gharchive.org/2024-06-09-8.json.gz)正常 GET 截止后保前段，命中行 JSON 完整（解析到的前段止 08:16:59Z，未闭合 gzip 故不用它证其余范围）。事件 `before=56426f2186fc481e59b02b27453f250348e3f09f`，`head=adeeb0e8e0a461ed6882fc4743b0d5948890e8f2`。正文 payload 包含精确 `a9fe1aba0231fc32587b25fe00cf2ecc0ab08799`，原始 [#130](https://github.com/zai-org/GLM-4/issues/130)当窗 08:11:29Z 引用这个 commit，与一秒后的公网事件相符。复读[单 commit patch](https://github.com/zai-org/GLM-4/commit/a9fe1aba0231fc32587b25fe00cf2ecc0ab08799.patch) 和 [before→head 正式主线 diff](https://github.com/zai-org/GLM-4/compare/56426f2186fc481e59b02b27453f250348e3f09f...adeeb0e8e0a461ed6882fc4743b0d5948890e8f2.diff)，后者解码 15,996 bytes，SHA-256 `50d1ffa8145d8cfc7126d3099902469613fbfc96cad5afe3235c262db9754371`。同历史角色仅取本次默认分支适配差，不重记 GLM-4 发布；已做严格兼容性深入审阅。
- ChatGLM3 [#1260](https://github.com/zai-org/ChatGLM3/pull/1260)于 08:44:29Z 开立、08:48:01Z 合入，公网事件索引分别晚约两秒。实际 patch 只改 README.md／README_en.md，增加已经有的 GLM-4 应用入口和宣传。不给新的架构、接口或可执行行为。GLM-4 其他 Git 日期项明确以 UTC 转换，Web UI #91 等均属 06-08 自然日。CogVLM2 [README 精确对象](https://github.com/zai-org/CogVLM2/commit/d424c1ca632431bf2e69d22fa70c6150cdb7b658)写 06-08，作者时间 13:27:41Z；[HF 指定 TGI 模型](https://huggingface.co/zai-org/cogvlm2-llama3-chat-19B-tgi/commits/main) repo 初始化 06-08 09:30:57Z，主体 `1f6d03bc` 11:51:37Z。二者均属于北京 06-08。后到的访问报告不足以单独确证历史权重首个公用刻。该线归相邻报告。
- Qwen [#623](https://github.com/QwenLM/Qwen/pull/623) 当窗 06:43:23Z 关闭（公网索引 06:43:24Z），未合入；仅韩文文档，不重新核既有模型。DeepSeek-V2 [ee556bc](https://github.com/deepseek-ai/DeepSeek-V2/commit/ee556bc482d7cdf3afba01f7a87a4f13e9b1c0f7) README 徽标改变，归 06-08 09:10:13Z，不因为 Git 页面日期筛选多带一天而进入此窗。各目标 main 最后按精确时区核；不能只看查询返回非空。
- 4 个 [PyPI 首文件](https://pypi.org/)索引 openai/anthropic/erniebot/qianfan 在本窗均零，不推出在线端点状态。其他指定 org 的公网索引只查已出现的活动，branch 标签及 author time 单独不足以认定公开补丁。

## 固定来源的有限补查

- OpenAI 读实际 RSS、Research、API 更新与包时钟。Anthropic News／Research、API 更新和包索引直读，后页和历史日档不足。Google Research p1 年/月筛、DeepMind p4、博客 p9，Gemini 和 Vertex 现有时间表，均未找到本日必要的一手技术差分；相关已停止 OpenReview 身份依旧关闭。
- FAIR [前档](https://web.archive.org/web/20240607042203id_/https://ai.meta.com/research/) 229,789 bytes、[后档](https://web.archive.org/web/20240610131109id_/https://ai.meta.com/research/) 257,276 bytes，CDX 中间没有目标日捕获。Engineering 月档及 Llama3/Cookbook 主分支均核。Qwen p7 及两个历史仓、DeepSeek API／仓、Kimi Blog／历史 Changelog／Cookbook 均实际取得。本日无从这些现有口据到的独立新增。
- 智谱当前官方目录、新闻 p3、发布说明与四个仓，本日确切阳性在上节，历史日级 Research 仍受阻。Seed 计数论文 token 0/20/40/60 实得 19/18/10/0（应报总数 52），博客 2/0/0/0（总数 31），并核火山 2024 归档用于具名角色。百度博客、千帆历史、Paddle ERNIE 和两个包均实查；千帆 06-09 的确切记录见下一节，仍缺全站同期技术文章目录。
- MiMo 公开项目不适用。MiniMax 中英 p8–10、Agent 技术页实查，最远当前入档没有回到本窗。腾讯混元整源及已识别同身份无请求；已停特定 Google OpenReview 亦无请求。机构日线不可得时按正本 §5 同窗逐项重开，不以缺档替代阴性证据。

## 百度 06-09 的三个具名事项

直接复取[百度千帆历史更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月)得 1,357,521 bytes，完整 HTML 在“2024年6月”表下有两条 6月9日，而另有 6月7日的 `min_output_tokens` 日条归日前。被链接的旧 cloud.baidu.com 路径现在 301 到统一千帆门户，源页面明示的首方 page-data 仍能在对应字段取得当前载体，不能当 2024 同期页面。

- 数据管理行明确新增多轮对话 `weight` 选择性排除某轮模型回答的 SFT loss。[现行规格的原页面数据](https://bce.bdstatic.com/p3m/ai-doc/online/WENXINWORKSHOP/ai-doc/WENXINWORKSHOP/page-data/yliu6bqzw/page-data.json)为 56,232 bytes，`markdownRemark.fields.date=2025-05-15`。其正文段落“有标注信息”明写默认 1，并举同一三轮样例中第二轮 0，保可训练邻轮。在报告仅采用 2024 日志确证的回答 loss 边界，现行模型清单与默认不能溯及历史上线条件；无 2024 可比运行证据。
- 最佳实践在同窗补发[系统记忆教程](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Hlw79f5oq)并称开放该能力，早期原日志仅可证产品持久化 Bot 人设角色。[现行首方页面数据](https://bce.bdstatic.com/p3m/ai-doc/online/WENXINWORKSHOP/ai-doc/WENXINWORKSHOP/page-data/Hlw79f5oq/page-data.json)为 111,342 bytes，日期 2024-11-14，展示 `system_id` 选择、管理的问答条目及适用 ERNIE 服务。此处没有可归属 6 月的读写、提取、冲突、一致性或性能对照，不评分，也不从 11 月教程回填当时的数据模型。
- [外部模型导入](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/qlx4d9b7i)正文仍可读，为从 Hugging Face 取已有 Qwen1.5-1.8B、在平台创建服务和调用的教程。日条不给新的加载架构、吞吐对照、权重发布或服务兼容承诺，按既有工作流演示关闭。

## Lumina-Next 同族技术正文

- 2024-05-12 [作者项目快照](https://web.archive.org/web/20240512101014id_/https://github.com/Alpha-VLLM/Lumina-T2X)实际显示 2B Next-DiT、Gemma-2B、checkpoint 和 demo，技术报告行指向 05-10 的 Lumina-T2X `2405.05945`，未从这一快照找到具名 Next PDF 链。当前项目 05-29 条有 2K 与 Time-Aware Scaled RoPE，05-12 条的 PDF 则为后加关联，不能反推早文。
- [06-09T14Z 原始小时流](https://data.gharchive.org/2024-06-09-14.json.gz) gzip 压缩 64,294,083 B、197,917 条，SHA256 `ffa008e574724ea81e2585d646cd4fe6b0d870e04332dc3d86048ed216ed3485`。事件 `39131402839` 为 UTC `2024-06-09T14:57:25Z`（北京 22:57:25）、`public=true`、`Alpha-VLLM/Lumina-T2X`、`refs/heads/main`，before `700af138618bc555880fd42deb471c7e62db2af7` 到 head `1b0ee839a1bae13cfef015466e97c9147314e638`，唯一提交消息为 Update paper。前一对象的同路径 HTTP404，新对象直读 [`assets/lumina-next.pdf`](https://raw.githubusercontent.com/Alpha-VLLM/Lumina-T2X/1b0ee839a1bae13cfef015466e97c9147314e638/assets/lumina-next.pdf) 为 39,092,303 B，SHA256 `ff5884dd8f8e2a8cfc3e8c5e15f8be2cd8647ad1bb98008aa7f7529491e34337`。
- [06-10T01:11:50Z 公开 blob 回放](https://web.archive.org/web/20240610011150id_/https://github.com/Alpha-VLLM/Lumina-T2X/blob/main/assets/lumina-next.pdf)的后继固定对象 `04bb30bde5c2a1d2516251f6b9b92ad69bed2534` 的 [PDF](https://raw.githubusercontent.com/Alpha-VLLM/Lumina-T2X/04bb30bde5c2a1d2516251f6b9b92ad69bed2534/assets/lumina-next.pdf) 字节哈希同上，是后续内容控制。本窗角色由公网事件和固定正文合证。后来的 [arXiv v1](https://arxiv.org/html/2406.18583v1)保同核心，见 [06-29 的定点去重](../../29/README.md)；不以任何目录日期断言全渠道首次公开。
- 作者正文核对 §§2.2–2.3、§3.1、Fig.9(a)/(b) 与 Fig.10，正文视觉样图与计时面板分别读。2K 的 50 Euler steps 中，只在 FlashAttention 条件内观察到 74.1→50.3 秒；无 FlashAttention 的两组 OOM。现案没有净质量等价、通用稳定性或部署基准。
