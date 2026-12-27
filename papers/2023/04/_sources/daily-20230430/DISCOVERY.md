# 2023-04-30：当窗发现与准入交接

当窗 UTC 从 04-28 16:00 到 04-29 16:00（右开）。

## 原始来源与日界

- [精确 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230429000000&to=20230429155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest%2Clength) 35 个有效索引项，两种 digest 27/8；实际读取 [20230429000107](https://web.archive.org/web/20230429000107id_/https://arxiv.org/list/cs/new) 和 [20230429122041](https://web.archive.org/web/20230429122041id_/https://arxiv.org/list/cs/new)，两者 New/Cross/Replace 都为 Fri 28 Apr 23、517 主条目。10:20:17Z 单次超时未纳入。[同期公告时间表](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)北京时间周六无常规时槽；[当窗 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-04-28T16%3A00%3A00Z%20TO%202023-04-29T16%3A00%3A00Z%5D)是 1 页 0 登记，只作旁证。不重筛旧榜或用旧榜代本窗主题。
- 本窗精确 CDX 使用 `from=20230428160000&to=20230429155959&filter=statuscode:200&limit=5`；对 OpenAI、Anthropic、Google/DeepMind Publications、旧 FAIR、Qwen、DeepSeek、Kimi、智谱、文心和英文 MiniMax 均返回 HTTP 200、空索引。不视为零发布。OpenAI RSS 1492 条中本窗 0，Google Research Atom 为 0，Meta Newsroom 宽至 04-28～30 结果为空；Seed 四路年档可判范围与报告 §2 相同。另以日期与模型、训练、推理、Agent、多模态主题和官方机构检查，未得足以填补同期目录的实际发布。

## 仓库发布与范围

- GitHub REST 对 ChatGLM 与文心当前限流，使用同一官方站按日期的 HTML route。ChatGLM 本窗四项源条目为 `5dee917`、`c95b6b9`、`78615dc`、`baec759`。文心 develop 的 HTML JSON `commitGroups=[]`，不把它外推为机构无发布。
- [原 PR #861](https://github.com/zai-org/ChatGLM-6B/pull/861)实见 2023-04-29T15:07:33Z 合并（北京时间 23:07:33），[具体补丁 78615dc](https://github.com/zai-org/ChatGLM-6B/commit/78615dc1558e2646c50618bcc2368e5ea09a448c.patch)仅改 PROJECT.md 的第三方描述，新增已经有“监督微调和完整 RLHF”措辞，无算法/实现/可比结果。合并与其提交不重复计；当前 [第三方仓](https://github.com/hiyouga/LlamaFactory)换名后在 main 和 master 的限时 HTML 均无命中、[v0.1.0 官方发布页](https://github.com/hiyouga/LlamaFactory/releases/tag/v0.1.0)的原时间 2023-07-17T16:35:16Z，不能反推历史前身的代码或公开日期。无同窗独立版本时不判断 RLHF 系统机制或未出现。
- [c95b6b9 原补丁](https://github.com/zai-org/ChatGLM-6B/commit/c95b6b9d0d53c788ce6d16599e3a9ac75ceb1e65.patch)路径仅为英文/中文 README 与英文教程，建议在 Transformers 的 `from_pretrained` 固定 `revision`，并非发明版本固定或改变生成入口。[模型仓原 refs](https://huggingface.co/api/models/THUDM/chatglm-6b/refs)指向 `f8318248`，[同 tag 历史](https://huggingface.co/api/models/THUDM/chatglm-6b/commits/v0.1.0)顶部时间是 04-19 10:05:28Z，但它不是 tag 公开时间；没有用这两字段封口重要修订。索引所列 Langchain-ChatGLM 有[作者 04-15 公开发布](https://github.com/chatchat-space/Langchain-Chatchat/discussions/100)；这次文档不提供具名的新版本或新增证据，不广扫第三方。
- [5dee917](https://github.com/zai-org/ChatGLM-6B/commit/5dee917a67fa5e0fe29762aedfba51aca096f005.patch)仅改 README 与项目维护说明；其新增 [2304.12986v1](https://arxiv.org/abs/2304.12986v1) 评测链接的记录实际为 04-25 16:51:53Z 提交，[同 DOI 原登记](https://api.datacite.org/dois/10.48550/arXiv.2304.12986)为 `arxiv.content`、`findable`、registered 04-26 01:08:44Z；从同期日程得最早 04-26 00:00Z，可证属于北京 04-26 而不是本窗。无复用旧日期为新评测。

## ICLR 与 F-VLM 制品线索

- [官方会程](https://www.iclr.cc/Conferences/2023/Dates)的大会为 05-01 至 05-05，未发现该日有具名新论文批次的触发证据。只检查与源线索关联的 F-VLM，不扫全部会议材料。
- F-VLM 的冻结视觉语言编码器、只调整检测头以及推理时两种分数融合已经见于 [2209.15639v1](https://arxiv.org/abs/2209.15639v1) 和 [ICLR 正文](https://openreview.net/pdf/7d9f5b2672aa5a14a75728dc195e5033b0f308aa.pdf)。[作者代码提交](https://github.com/google-research/google-research/commit/d7883f790ffe8f9ce52a0707f83917baeda5cb26)自称 ICLR demo 开源，日期字段 04-28 04:45:02 PDT，仅证明本窗开始前已有该提交；[作者项目](https://sites.google.com/view/f-vlm/home)有代码链接但没有公开日期，[04-28～05-01 精确 CDX](https://web.archive.org/cdx/search/cdx?url=sites.google.com%2Fview%2Ff-vlm%2Fhome&matchType=exact&from=20230428&to=20230501&filter=statuscode%3A200&fl=timestamp%2Coriginal&output=json)实返空数组。只把代码的公开日期隔离，不在两个窗口复用为新技术。
