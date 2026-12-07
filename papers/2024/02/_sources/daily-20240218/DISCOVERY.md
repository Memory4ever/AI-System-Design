# 发现记录 — 2024-02-18 Daily

- 接力 `ASD-DAILY-2024-0102-RELAY`；报告日 2024-02-18，来源窗北京时间 2024-02-17（UTC 2024-02-16T16:00Z 至 2024-02-17T16:00Z，不含末端）。本轮证据核对于 2026-12-03T13:10:37+08:00 已进行。未使用 Catchup，不恢复暂停来源，不从 Weekly 反推候选。

## 首批：供非作者准入校准

- **拟入选：llama.cpp [#5525](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5525) 的主线合入事件。** 第一页[本窗主线提交](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-02-16T16%3A00%3A00Z&until=2024-02-17T15%3A59%3A59Z&per_page=100)仅一项，PR `merged_at=2024-02-16T17:05:56Z`（北京 02-17 01:05:56），SHA `5bf2b94dd4fb74378b78604023b31512fec55f8f`；PR 创建时间仍在北京时间 02-16，不是本窗首次披露。原先 Vulkan/ROCm 独立 object targets；[本窗 patch](https://github.com/ggml-org/llama.cpp/commit/5bf2b94dd4fb74378b78604023b31512fec55f8f)把后端源纳入 `ggml`，ROCm 三个依赖改为必需，且 CMake 的 SYCL 宏拼写改变；这会改变构建配置何时失败、何时实际选择后端的判断。只审该历史构建变更，不把厂商/后端配置外推成性能保证。
- **排除代表：** OpenAI [Sora 技术报告](https://openai.com/index/video-generation-models-as-world-simulators/)官方日期 02-15；它属于相关机制，并非因主题排除，是不属于本日报。OpenAI 社区 [用户自行报告 Azure API 模型版本疑问](https://community.openai.com/t/azure-openai-api-model-inaccurate/632858)虽命中 02-17，既不是官方机制事件，也不能建立模型路由、版本或可复现故障的判断。近邻 [#5544](https://github.com/ggml-org/llama.cpp/commit/d250c9d61d4d9f7346930814cc4aef3f3673dc3e) 提交者 UTC 02-17 16:28:37（北京 02-18），且是 IDE 忽略规则，不改变推理运行时。
- **反证信号：** [#5555](https://github.com/ggml-org/llama.cpp/commit/f3f28c5395cd25b371617981b341616dbdd31e85) 的后续 SYCL 宏纠正提交者 UTC 02-18 17:17:00（北京 02-19）；作为 #5525 解释的版本边界，不移作本窗事件。

## arXiv 初查：没有常规批次不是覆盖完成

1. [历史官方公告日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)规定美东周五/六无常规公告；2024 假期表无 02-16/17 例外。周四 02-15 20:00 → 北京 02-16 09:00，周日 02-18 20:00 → 北京 02-19 09:00；这是名义排期。
2. [本窗 DataCite](https://api.datacite.org/dois?query=registered%3A%5B2024-02-16T16%3A00%3A00.000Z%20TO%202024-02-17T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=5)使用 `arxiv.content` / `findable` 和毫秒闭区间，返回 `meta.total=0,totalPages=0,page=1`，无下一页。[前一窗阳性对照](https://api.datacite.org/dois?query=registered%3A%5B2024-02-15T16%3A00%3A00.000Z%20TO%202024-02-16T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=5)返回 `total=806,totalPages=162`，首条 `10.48550/arxiv.2402.10129`，有下一页，止于对照第一页。旧 DOI 的 Replace 不受新登记查询覆盖。
3. [cs.CL 月表](https://arxiv.org/list/cs.CL/2024-02?skip=0&show=25)使用 curl 返回 200，是 ID 月，从月初开始，并非可重建公告日的 New/Cross/Replace 快照。查询 [Wayback 发现入口](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs.CL%2Fnew&timestamp=20240217)得到 `client timeout at 5.0 seconds`，不是无存档证明。待继续查历史入口、其余主题片段、必要机构来源。

## 同期原档恢复

只读共享 CDX `/private/tmp/asd240102-arxiv-cdx.json` 中本日最接近 05:00 UTC 的早档是 04:26:20（没有 05:xx），另取 10:57:17 作后段对照。CDX 不是正文证据；实际 HTTP 200 回放：

| 原档 | CDX digest | 回放 SHA-256 | 实际 h3 与段计数 |
| --- | --- | --- | --- |
| [20240217042620 原始响应](https://web.archive.org/web/20240217042620id_/https://arxiv.org/list/cs/new) | Y2KXCHLIMCEXEUMG34OI45SRU3BETPDR | `a6e961e1ead1ed09895cb545034afbf927b6dc32be5be72f544370a4c1c486ae` | 三段均 `Fri, 16 Feb 24`；New 366、Cross 84、Replace 242，总计 692，页首/尾 1–692，无下页 |
| [20240217105717 回放](https://web.archive.org/web/20240217105717/https://arxiv.org/list/cs/new) | G45U3CYJMDQXCU3SCL4UIWR26KB7IGYB | `0373b59369ee13a6ee42d6c3c72f1a5fa0096dc9efb0c61f86e12c30bf35d730` | 同三段、计数及有序条目 ID |

早档 `memento-datetime=Sat, 17 Feb 2024 04:26:20 GMT`，源 `date` 是 04:26:21；后档分别是 10:57:17、10:57:18。按整段标签判断窗外，不把其 692 条变成筛选队列；只有用于公告批次验真的具名样本补查。New 段 [2402.09656v1](https://arxiv.org/abs/2402.09656v1) 唯一 v1 提交 `2024-02-15T01:50:38Z`，即周三美东 20:50:38，按同期日程最早 02-16 01:00Z；[同 DOI DataCite](https://api.datacite.org/dois/10.48550/arxiv.2402.09656) `registered=2024-02-16T02:32:49.000Z`、`findable`、`relationships.client.data.id=arxiv.content`。上下界同在北京时间 02-16，且身份在回放 New 段，无矛盾；不是本窗论文。v2 的 02-18 UTC **提交**不在此处定公开日。初次 Wayback API 超时并非最终结果。

## 机构入口实际停止位置

- 搜索两组官方域的通用日期与主题查询：`"February 17, 2024" OR "17 February 2024" OR "2024-02-17" OR "2024年2月17日"` 加 LLM、生成、长上下文、多模态、训练和 Agent；外加 `after:2024-02-16 before:2024-02-19` 的 Anthropic、Google Research、Seed 和 Kimi/智谱/百度/MiniMax 定点查询，止于首批返回；搜索过滤不当发布日期证明。公开目录只查首屏或明确跨 02-17 的分页，不宣称历史全量。
- [Anthropic Research](https://www.anthropic.com/research)当前目录及同期搜索无可确认本窗技术项；[Claude 3 原发布](https://www.anthropic.com/news/claude-3-family) 03-04，窗外。[DeepMind 第 6 页](https://deepmind.google/research/publications/page/6/)实际跨 02-17：相邻条目 02-18 的 LMP 和 02-15 的 Gist Memory/Experts，不将目录日期当正文首发；[Google Research](https://research.google/pubs/)仅恢复现入口及日期检索。[Gemini 1.5](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/)和 [Meta V-JEPA](https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/)官方日期是 02-15。
- [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)作者页标 02-04；[DeepSeekMath v1](https://arxiv.org/abs/2402.03300v1)官方版本历史列 02-05、02-06、04-27 提交，并无当日提交，不能仅靠提交字段证整个发布史；原仓库和日期检索无当日可核项。
- [Kimi Blog](https://platform.kimi.com/blog)返回后来平台文章；智谱 Research 首入口不可读，定点查 [官方 About](https://www.zhipuai.cn/en/about)与公开 Search 原文只得到其他时段；不给这些公司标“不适用”。[Seed 论文目录](https://seed.bytedance.com/en/public_papers)可读首屏偏近年；[官方组织](https://github.com/ByteDance-Seed)确认团队 2023 已存在，第三方月份级模型清单无一手窗内文档，不入选。[ERNIE 博客](https://ernie.baidu.com/blog/zh/)落到新站产品页，[官方仓库](https://github.com/PaddlePaddle/ERNIE)是后来的 ERNIE 4.5 / Kit；不是 2024 全档。
- 小米 [2025 一季度业绩报告，第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 MiMo 于 2025 年 4 月推出，不适用。[MiniMax 中文博客](https://www.minimaxi.com/blog)跳往当前中文站；首批有日期的官方 [Partner Day](https://www.minimax.io/news/3-billion-interactions) 2024-08-31，不是当窗。

## #5525 的静态依据与 Books 比较点

- [合入后 CMake](https://github.com/ggml-org/llama.cpp/blob/5bf2b94dd4fb74378b78604023b31512fec55f8f/CMakeLists.txt#L429-L536) 与 [官方 patch](https://api.github.com/repos/ggml-org/llama.cpp/commits/5bf2b94dd4fb74378b78604023b31512fec55f8f)：Vulkan 仍以 `if (Vulkan_FOUND)` 作条件、未找到是警告；显式启用 HIP 后三项包都 `REQUIRED`，静态链接仍明确拒绝；Vulkan/ROCm 源进入最终 `ggml OBJECT`。不能概括成所有后端统一 fail-fast。
- 同一 patch 把 SYCL 条件分支中的 `GGML_USE_SYCL` 改错为 `GML_USE_SYCL`，后续 #5555 的精确 patch 做反向更正。原件能证明宏不一致与修正，不证明每种 SYCL 安装的运行结果或具体回退比例。未构建或跑硬件，静态证据没有 workload、吞吐或 SLO。
- 对比 [Ch49 执行计划的下一阶段](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#执行计划的下一阶段可移植语义局部精度与闭环验证) 已明确将 feasibility 和性能 ranking 分开；编译成功不能替代实际端到端/数值验证。差异是本版本具体对象库/包检查与宏回归；不把这些版本细节扩为章级新机制。作者拟仅报告，等非作者确认。

首批校准待非作者反馈。向接力来源对话发送时返回 `thread not found`；此文件是原始交接点，不是独立验收记录。

## 当窗机构目录补检

以下只检查本窗目录与紧邻日期，未采用窗外论文机制。

- OpenAI：[02-18 UTC 05:32:57 的 Research 原样回放](https://web.archive.org/web/20240218053257id_/https://openai.com/research)是出窗后的真实 Research index，解压 345,208 bytes，SHA-256 `b0df5a7c6fc775afbf494b7f0d2b00d6e93e017433b3ac45d0723d9206f8be1e`。首项 [Sora 研究稿](https://openai.com/index/video-generation-models-as-world-simulators/)是 02-15；官方 [News RSS](https://openai.com/news/rss.xml) `item/pubDate` 共解析 1,441 条，按 UTC `[02-16 16:00,02-17 16:00)` 为 0，夹窗上一项 02-15、下一项 03-05。只对已读两目录的可见范围作覆盖判断。
- Anthropic：[02-14 News](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news)及 [02-10 Research](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research)均为真目录；[03-02 Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)，解压 99,795 bytes，SHA-256 `08cd8802b56c4eae0ba3a68f65e325959f1c629a18df8eb92f01612c5cb0bf73`。按索引可见研究正文的邻接日期最晚仍为 01-14，03-04 官方产品公告是窗外；无本窗技术正文链接，不断言全部频道的历史记录都未发布。
- Google：正式 [Research 二月博客](https://research.google/blog/2024/02/)可见完整该月 7 条，夹本窗的是 02-14 和 02-21；[DeepMind Publications 第 6 页](https://deepmind.google/research/publications/page/6/)可见 02-15、02-18，两目录本窗无题目。未将目录所标日期当论文首公开，单独的 Google Research 正式论文历史按日切片尚未恢复。
- Meta：[02-17 窗内 FAIR Research](https://web.archive.org/web/20240217053129id_/https://ai.meta.com/research/)解压 210,268 bytes，SHA-256 `acf4dba9772ed375b9823226e2f052b16f4b71595928e3a36957752e1acc673c`，6 篇旧作精选与专题链接，不是按本窗排版的完整论文目录；仍需同期可定日的出版物切片或具名发布原件。
- Qwen：[02-20 05:08:52Z Blog](https://web.archive.org/web/20240220050852id_/https://qwenlm.github.io/blog/)，解压 12,734 bytes，SHA-256 `51793921501023bde9d862c04cab14ca43e165e339b82a46666c6f0251b3bd8f`；首条 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)标 02-04，下两条 01-25/01-23，按所读官方同期编辑目录无本窗项，不扩为所有仓库的全历史判断。
