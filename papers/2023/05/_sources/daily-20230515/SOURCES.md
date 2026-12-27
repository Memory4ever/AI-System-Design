# 2023-05-15 Daily：北京时间 2023-05-14

- [Google Research Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-13T16:00:00Z&published-max=2023-05-14T16:00:00Z&max-results=50) 逐节点解析：零 `entry`，无 `next`；同日 [OpenAI RSS](https://openai.com/news/rss.xml) 按带时区 `pubDate` 的零条不外推到所有产品更新。补检 `"May 14, 2023" language model multi modal AI research after:2023-05-13 before:2023-05-15`，限定 OpenAI/Anthropic/Google/DeepMind/Meta，代表性结果为 [OpenAI 社区的基础论文讨论](https://community.openai.com/t/discussion-thread-for-foundational-must-read-gpt-llm-papers/207389)：用户贴出旧 [ReAct v1](https://arxiv.org/abs/2210.03629v1) 和使用经验，非研究首发或更新。另对 ERNIE/ChatGLM/Seed/MiniMax/Moonshot 进行同日期定点查询，结果未形成上述组织的同期原始模型技术公告；不拿索引作为完整性证据。
- [arXiv CDX 日期查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230514010000&to=20230514155959&filter=statuscode:200&fl=timestamp,original&limit=5) 可读，共取前五条可尝试定位，CDX 不是公告正文。[01:00:36 UTC](https://web.archive.org/web/20230514010036id_/https://arxiv.org/list/cs/new)、[01:06:00 UTC](https://web.archive.org/web/20230514010600id_/https://arxiv.org/list/cs/new) 和 [02:04:31 UTC](https://web.archive.org/web/20230514020431id_/https://arxiv.org/list/cs/new) 直接回放均 `curl: (35) TLS connect error` / HTTP `000`，另一个 01:21:56 的网页读取工具亦报不可访问。**未见 dateline**；同窗的 [DataCite API](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-13T16%3A00%3A00Z+TO+2023-05-14T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 缓存 `20230514.datacite.json.gz` 在 `2026-12-25T09:18:30.705300+08:00` 取得、总数 0、1 页，不覆盖替换事件。只依据 [官方公告日程](https://info.arxiv.org/help/availability.html) 判北京周日无正常批次；有特殊公告线索或回放恢复时，检查原页实际日期和本项目分类，不展开旧期。
- [Meta 旧 Research 00:47 UTC 捕获](https://web.archive.org/web/20230514004706id_/https://ai.facebook.com/research/) CDX 中真实存在，在本北京窗口，直接回放 `curl: (35)` / HTTP `000`，网页工具也无法访问；不将当前 Meta Blog 的旧日期分页补成当日研究目录。可用镜像须是同一时刻官方研究页的可读存档，而非现代页面的标题集合。

### 原始回放复查

- [arXiv 01:21:56 UTC](https://web.archive.org/web/20230514012156id_/https://arxiv.org/list/cs/new) 后续重试 HTTP 200，New/Cross/Replace 的实际 dateline 皆 `Fri, 12 May 23`，三段 277/32/195；旧榜不跨日再筛。上方 TLS 是早期失败，不再阻塞实际旧榜证明。
- [Meta 00:47 UTC 原捕获](https://web.archive.org/web/20230514004706id_/https://ai.facebook.com/research/) 后续重试 HTTP 200、gzip；解压读到 6 项 Curated publications，含 LLaMA 与 NLLB，不是同期时间序列。已恢复实际原件，但没有把精选列表当日级目录。

## ChatGLM-6B-INT4-QE：状态早于本窗

- [官方 PR JSON](https://api.github.com/repos/zai-org/ChatGLM-6B/pulls/1015) `created_at=2023-05-14T02:41:50Z`、`merged_at=2023-05-14T07:54:22Z`，`merge_commit_sha=61abef4b3004362d007600b6dee59640575db315`，`changed_files=1`、`body=null`。[确版 diff](https://github.com/zai-org/ChatGLM-6B/commit/746a3e1567660fd2416bb3b269518f700919ec37.patch) 只对 03/23 历史条目里的 **INT4-QE** 加划线和停止维护标记，邻接普通 INT4 不变，不是权重仓删除。PR 时间而非提交作者时间判断文档公开。
- [Hugging Face 作者卡 3946e1b](https://huggingface.co/zai-org/chatglm-6b-int4-qe/commit/3946e1ba23fd9663e6bc7415b2f07f8122823a46) 差分已明确表示 QE 仓不再维护，并指向 [ChatGLM-6B-INT4](https://huggingface.co/zai-org/chatglm-6b-int4/tree/main)。[作者卡历史 API](https://huggingface.co/api/models/zai-org/chatglm-6b-int4-qe/commits/main) `3946e1b` 原日期 `2023-04-11T05:26:17.000Z`；当前 [QE metadata](https://huggingface.co/api/models/zai-org/chatglm-6b-int4-qe) 为 `disabled=false,private=false,gated=false`，末次修改 `2023-04-14T08:35:41.000Z`。这是能定位到维护声明的更早作者版本，不把 commit 毫秒当作公众最早可见时点。未见停止维护的技术原因，附近 tokenizer 或 MPS 变更不能反推原因、不兼容或下载关闭。未下载权重或执行模型。
- **作者拟排除，待独立校准**：05-14 实际是 GitHub 文档同步 04-11 已有的 producer 声明，未新增兼容、正确性或支持约束；若另有同窗政策/访问/兼容性确版再做深入审阅。相关 owner 是 `PLATFORM-MODEL-REGISTRY` [Ch59 一次 Promotion 的状态转换](../../../../../books/part-06-ai-infrastructure/59-model-registry.md#一次-promotion-的状态转换)，已分开 deprecated、实际产物与兼容回滚；不借该 PR 写新量化算法或构造故障原因为长期机制。

## 当窗其他修正

- Seed 四组官方年档 `article_type=1/2` × `x-tt-locale: US/CN` 的论文/博客组 `11/0/0/0`，无续页；11 条实际 `PublishDate` 离本窗最近的两条为北京 02-20（ID 22）与 05-25（ID 18），不使用 UpdateTime。Qwen 读 04-11 官方公开材料，不按 8 月建代码仓倒推来源不适用。ERNIE 年代与本窗默认分支查询区分，实际 0 提交不代表全部研究发布。
