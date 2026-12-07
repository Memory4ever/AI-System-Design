# 2025-01-12 Daily｜发现与初筛

- 窗口：北京时间 2025-01-11 完整自然日（UTC `[2025-01-10T16:00:00Z, 2025-01-11T16:00:00Z)`）。独立首跑，不复用历史 Weekly；只扫每日 14 源及实际触发的按需项目。
- 检查启动：`2026-12-02T10:19:26+08:00`。不访问或镜像绕查 `SRC-TENCENT-HUNYUAN` 全源、Google/OpenReview 根帖 `FDruZlKWUb` 家族；其他 Google 来源照常。

## arXiv：周末公告与例外检查

1. 读取 [2025-01-06 当时档案](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：纽约周日到周四 20:00 常规公告，既包括 v1 也包括 replacements、withdrawals、cross-list；最终 ID 在公告才分配，延迟可以推后。目标北京时间对应纽约 1 月 10 日 11:00 到 1 月 11 日 11:00，在常规公告间隙；前后纽约 1 月 9 日和 12 日的常规公告对应北京时间 1 月 10 日和 13 日。旧 [cs.CL 日公告 catchup](https://arxiv.org/catchup/cs.CL/2025-01-11) 提示仅支持过去 90 天；[月页](https://arxiv.org/list/cs.CL/2025-01?show=25) 不按本日划界，不拿月列表做待筛队列。
2. 运行 [DataCite 注册范围接口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-01-10T16%3A00%3A00Z%20TO%202025-01-11T16%3A00%3A00Z%5D&page%5Bsize%5D=3)（`client-id=arxiv.content`、`query=registered:[起点 TO 终点]`、`page[size]=3`）。查询上界包含目标窗之外的边界秒，目标结果本身为空，不影响范围结论。[字段说明](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)区分可检索 DOI 的 `registered` 和可能尚在草稿的 `created`。

| UTC 登记切片 | `meta.total` / `totalPages`（page=1） | `arxiv.content`/`findable` 实例及原登记值 |
| --- | --- | --- |
| 2025-01-09 16:00:00Z ～ 01-10 16:00:00Z | 753 / 251 | `10.48550/arxiv.2501.05189` → `2025-01-10T02:44:53Z` |
| 2025-01-10 16:00:00Z ～ 01-11 16:00:00Z | 0 / 0 | `data=[]`；目标窗到此停止分页 |
| 2025-01-11 16:00:00Z ～ 01-12 16:00:00Z | 0 / 0 | `data=[]`；相邻非公告日对照，无需分页 |
| 2025-01-12 16:00:00Z ～ 01-13 16:00:00Z | 735 / 245 | `10.48550/arxiv.2501.05811` → `2025-01-13T02:35:10Z` |

对照切片仅取首屏 3 条验证 `registered` 查询确实命中，并非窗口论文计数。空切片说明没有同窗的 DataCite 登记线索；不能独自排除跨日登记、例外修订或撤回。常规规则和这一步均不以提交日、OAI 更新日或 `created` 代替公开日。下一步只做相关主题窄补检查与已知具体事件日期复核。

### 主题补检与代表性排除

- 模型/训练/Agent（`cs.CL/LG/AI`）：arXiv Atom `submittedDate:[202501101600 TO 202501111559] AND (cat:cs.CL OR cat:cs.LG OR cat:cs.AI) AND (ti:transformer OR ti:"language model" OR ti:attention OR ti:LLM OR ti:agent)`，首屏 `max_results=20` 返回 403；该查询原本也只能作为提交查漏。系统组（`cs.DC/AR/PL/OS/PF`）同时间字段，标题查 Transformer/语言模型/GPU/inference/kernel/collective，同样首屏 403。未把错误当作空集。约定 12 个分类的 2025-01 月页首屏均有 January 2025 标题；因均是月索引而没有目标日分组，不翻整月。
- 窄补以公开检索的 `"11 Jan 2025" site:arxiv.org/abs` 配合 Transformer/foundation/language model、GPU/CUDA/distributed/inference、multimodal/video/world model/foundation diffusion/VLA；另用 `site:arxiv.org/abs/2501` 配合 retrieval/RAG/diffusion/vision-language/Agent/reasoning、`v2 correction` 补查 IR/MA 与修订，并查 arXiv 站点状态和当日公告延期信号。各主题只读当次返回首批结果；论文落回作者/平台原件，预印本版面中的提交日和引用示例中的日期不作为公开证据。没有发现当日例外的具名 arXiv 公告、受影响的重要修订或撤回信号。
- [2501.06663v1](https://arxiv.org/abs/2501.06663v1)（`cs.LG/AR/CL`，端侧训练与计算映射）读全摘要和版本记录。双向 contraction 加张量压缩将参数与梯度保持于 FPGA 片上，是机制线索，不因只是 ATIS 小负载便判无价值。索引显示 1 月 11 日系取官方 v1 提交 `2025-01-11T23:29:51Z`，且北京时间已是 1 月 12 日。[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2501.06663) 为 `arxiv.content/findable`，`registered=2025-01-14T03:38:13.000Z`；纽约周六提交按同期规则最早纽约周一 20:00，即 `2025-01-14T01:00:00Z`。组合区间全属北京时间 1 月 14 日，排除本窗。未查到明确同核心更早正文信号；仅留给报告日 1 月 15 日，未在本日做证据、评分或 Books。
- [Transformer Design Guide (Part 2)](https://rohitbandaru.github.io/blog/Transformer-Design-Guide-Pt2/) 是作者页自标 January 11, 2025 的表外技术资料；开篇和方法段是对既有 RMSNorm、位置编码、注意力等常用设计的导读。可帮助理解，但没有对新设计的对照验证或足以改变原判断的新增机制；不继续考证作者时区。

## 每日机构源停点

主题限定为模型架构、后训练、上下文、生成、系统效率和 Agent；附加检索以日期邻窗和主线词收窄，只作为找原件的路由，不主张来源目录绝对完整。

| 来源 | 实际检查和停止处 | 与本窗关系 |
| --- | --- | --- |
| OpenAI | [研究索引](https://openai.com/research/index/) 当前首屏；以 [官方 RSS](https://openai.com/news/rss.xml) item/pubDate 读过 2025 年 1 月至 2024 年 12 月。1/14 董事任命与 12/27 组织结构相邻跨窗；邻窗站内主题补检还定位独立 [1/13 Economic Blueprint](https://openai.com/global-affairs/openais-economic-blueprint/)（政策）。 | 未发现当日研究候选；RSS 不代表官网所有栏目。 |
| Anthropic | Research 到 [Alignment Science January 2025](https://alignment.anthropic.com/) 档案，唯一一条 [reward-hacking 专题](https://alignment.anthropic.com/2025/reward-hacking-ooc/) 的作者页 HTML `section-authors data-published="January 21, 2025"`；辅以 January 10/13 站域主线查漏。 | 1/21 原件非该日。 |
| Google | [Google Research 2025-01](https://research.google/blog/2025/01/) 年/月页最早可见 1/16；[DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 的 Evolving Deeper LLM Thinking 1/17 → 1/8 Foundations of Algorithmic Thermodynamics 跨窗；[News 第 8 页](https://deepmind.google/blog/page/8/)显示 2025-02→2024-12 的档案切片。 | 只作目录主题与日期邻接，不改论文首公开。停查 Google/OpenReview 根帖家族不纳入零命中。 |
| Meta / FAIR | Research 首页到 Publications 静态目录不可用；用 [官方 Publications 结果第 10 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10&sort_by=most_recent) 的 HTML 日期 2/6→1/4 跨窗，及[官方博客第 12 页](https://ai.meta.com/blog/?page=12) 1/8、1/9、1/14 附近，再按 FAIR 训练/模型主题查邻窗。 | 可见切片无当日符合项，不主张目录逐日齐全。 |
| Qwen | [原归档第 4 页](https://qwenlm.github.io/blog/page/4/) 最早到 1/14 [Process Supervision](https://qwenlm.github.io/blog/qwen2.5-math-prm/)，[第 5 页](https://qwenlm.github.io/blog/page/5/) 首条 2024-12-25，已跨窗停止翻页。 | 1/14 是后窗。 |
| DeepSeek | [官方更新日志](https://api-docs.deepseek.com/updates/) API 记录跨 2024-12-26 V3 到 2025-01-20 R1；[1/20 正式稿](https://api-docs.deepseek.com/news/news250120/) 侧栏独立列 1/15 App、12/26 V3。 | 未见 1/11 技术公开事件。 |
| Moonshot / Kimi | [平台 Blog](https://platform.kimi.com/blog) 从 2/17 到 2024-09-02 已跨窗；[MoonshotAI API](https://api.github.com/orgs/MoonshotAI/repos?type=public&sort=created&direction=asc&per_page=100) 将目前可见仓库按创建时间排序，截到 1/24，Kimi-k1.5 repo 创建于 1/19 UTC，仅用以找到 [技术报告](https://arxiv.org/abs/2501.12599)，其 v1 提交 1/22 UTC。 | 此报告不可能因 repo 容器创建日期而归本窗。 |
| 腾讯混元 | 用户要求保持全源停查，未访问、未试镜像。 | 已隔离，不计检查通过或无命中。 |
| Z.ai / 智谱 | [Research](https://www.zhipuai.cn/zh/research) 首查，公开卡片见至 2025/12/09；[发布目录](https://docs.z.ai/release-notes/new-released) 至 2025-09-30；沿 [zai-org](https://github.com/zai-org) 核 [CogVideo](https://github.com/zai-org/CogVideo) 1/8 减显存的 LoRA 代码→2/28 DDIM Inverse，[GLM-4](https://github.com/zai-org/GLM-4) 2024-06-18 报告→2025-04-14 模型；历史别名 THUDM 按主线补检。 | 具名项目可核，本窗其他研究目录未恢复。 |
| 字节 Seed | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[团队仓](https://github.com/ByteDance-Seed)；同站查询 `/api/get_article_list_v2?article_type=1或2&publish_year=2025&order_desc=false&count=50&page_token=0` 带 `x-tt-locale: US`，读 `sub_article_list[].ArticleMeta.PublishDate` 正序。论文首条 APT 单步视频 `1736784000000`（BJT 1/14）；博客先征稿 `1736092800000`（BJT 1/6），后 [Doubao 实时语音](https://seed.bytedance.com/en/blog/doubao-realtime-voice-model-is-available-upon-release-high-eq-and-iq) `1737302400000`（BJT 1/20）。两类都已进入后窗，不随 `next_page_token=20` 继续。[模型时间线](https://seed.bytedance.com/en/seed_model_portfolio) Doubao-1.5-pro 为 1/22。 | 官网当前归档的论文/博客窗内无条目，未以厂商日期代替任何 arXiv 精确版本日期。 |
| 百度文心 | [技术入口](https://ernie.baidu.com/blog/zh/) 与 [现研究页](https://ernie.baidu.com/zh/research/) 可见到 6/30；[千帆官方更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月) 的 2025 年 1 月段读过 1/13 SDK 和 1/10 BearToken 鉴权，二者相邻；[仓库](https://github.com/PaddlePaddle/ERNIE) 与 [官方 releases](https://github.com/PaddlePaddle/ERNIE/releases) 定点核 ERNIE 4.5，[技术报告原件](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf) 6/29，[公司披露](https://ir.baidu.com/static-files/cd96c440-1fbc-4346-9d47-4248b2ef77c0#page=89) 给初代 ERNIE 4.5 为 3 月。 | 千帆有可证产品切片；不借此证明论文全档。 |
| 小米 MiMo | [MiMo 主页](https://mimo.xiaomi.com/) 和 [MiMo 官方仓](https://github.com/XiaomiMiMo/MiMo)，用 [团队公开仓 API](https://api.github.com/orgs/XiaomiMiMo/repos?type=public&sort=created&direction=asc&per_page=10) 按创建升序，首条 MiMo 为 2025-04-26T09:31:17Z。 | 窗口早于现有 MiMo 项目，记不适用。 |
| MiniMax | [英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog) 技术档案及 [Agent Tech Blog](https://code.minimax.io/docs/techblog)；沿官方新闻点核 [S2V-01](https://www.minimax.io/news/s2v-01-release) 标 1/10、[I2V-01-live](https://www.minimax.io/news/i2v-01-live-release) 标 1/12；[团队仓 MiniMax-01 权重许可证](https://github.com/MiniMax-AI/MiniMax-01/blob/main/LICENSE-MODEL) 标 1/15。 | 两侧发布与 1/15 模型均非本窗，不由博客首页推断全史。 |

## 按需：llama.cpp 低位执行具体线索

用 `"January 11, 2025" GPU inference training AI arxiv systems technical report github` 做目标日技术查漏。[同日期范围的第三方索引](https://buttondown.com/weekly-project-news/archive/weekly-github-report-for-llamacpp-january-04-2025/)的 CUDA/Vulkan 段直接列三个 PR；它不是日期或机制依据，只定点回三个官方原件，本次未进入 GitHub releases 分页或其他普通修复。

- [#11183](https://github.com/ggml-org/llama.cpp/pull/11183#issue-2781046192) 起帖 HTML `relative-time datetime="2025-01-10T20:10:49Z"`，BJT 1/11。作者说明指出已有上游 [#8151](https://github.com/ggml-org/llama.cpp/pull/8151) 定义 ternary 格式，也点到类似的 [fork #13](https://github.com/ikawrakow/ik_llama.cpp/pull/13)，故不主张全球首个 CUDA 三值实现。本窗身份只取上游发布带 MMVQ/MMQ 的实现提案。Mechanism SHA `970b5ab7ca1a335b178f6831534b066d529c90c5`；patch 的 `Date` 是作者提交字段，不作公开时间。内核后续 tweak、Metal 支持声明和 cleanup 严格留在后窗，不能倒灌进这个精确补丁。
- [#11166](https://github.com/ggml-org/llama.cpp/pull/11166) f32→多种低位 Vulkan copy：开 PR `2025-01-09T20:52:12Z`（BJT 1/10），合入 `2025-01-16T21:47:11Z`（BJT 1/17）；目标日可见评审动作，但不是新公开实现或重要修订。[#11130](https://github.com/ggml-org/llama.cpp/pull/11130) Vulkan q2_k dequant：开 PR `2025-01-07T20:58:00Z`（BJT 1/8），合入 `2025-01-16T21:16:39Z`（BJT 1/17）。两项仅作窗外排除，不从索引时间误收。
- 另一个定点查询返回的 [CUDA 编译 #11112](https://github.com/ggml-org/llama.cpp/issues/11112) 是 1/6 开始的 CUDA 11.5/Ubuntu 构建问答，1/11 的回帖不是新的项目兼容契约、修复发布或原机制纠错；[Vulkan benchmark thread #10879](https://github.com/ggml-org/llama.cpp/discussions/10879) 是 2024-12-18 发起的测量汇集，搜索所取同日回复不建立新统一对照或新运行机制。

## 定点补查：Data-Juicer 2.0 作者预览

- 2026-12-02T14:04:49+08:00 记本轮处理；继续使用报告原 2025-01-11 北京时间自然日。只查该家族，不重跑原始来源或其他日。1 月 29 日既有记录只用于排除 [arXiv `2501.14755v1`](https://arxiv.org/abs/2501.14755v1) 后来 1 月 28 日公告的重复；摘要身份与预览题名、作者和核心相合，未据后发版本回填正文或声称逐字相同。
- [现行项目 News](https://datajuicer.github.io/data-juicer/en/v1.4.4/index.html#news)的 `[2025-01-11]` 行标作者发布 2.0 论文，当前 `href` 是 arXiv。沿作者仓库 `main/README.md` 的 1 月近窗记录定点追到[作者的 `da1793b6` 补丁](https://github.com/datajuicer/data-juicer/commit/da1793b6c8f9d789cdff9b802c0b9da28b6c0d4a.patch)：`Date: Mon, 13 Jan 2025 11:18:04 +0800` 是提交原字段；新增的[英文 README 第 40 行](https://raw.githubusercontent.com/datajuicer/data-juicer/da1793b6c8f9d789cdff9b802c0b9da28b6c0d4a/README.md)和同补丁中文行均标 1 月 11 日，并直接链接同一个 OSS PDF。归属取该明确的作者公开日；不取提交字段，且不把后来替换的 arXiv `href` 说成发布时链接。
- [预览原件](https://dail-wlcb.oss-cn-wulanchabu.aliyuncs.com/data_juicer/DJ2.0_arXiv_preview.pdf)全文件 16 页、4,260,423 字节，SHA-256 `7ba207762d8d2121994218d2c549293ba61a9d00baf76457ff80808efbc7496e`；HTTP `Last-Modified: Fri, 10 Jan 2025 02:17:10 GMT` 只识别现存对象的修改时间，不证明其公开权限开启时间。以题摘、§5.5.1（第 9–10 页）及 §6.2.1 / 图 8（第 12 页）及 §6.1.1 对照口径作相称深入审阅；未追其他子功能、未验实现、未复现。
- 准入命题：语义可交换的过滤可以从配方的固定物理顺序分离，以工作负载探测提出执行计划；这是一个 data runtime 的设计边界，`2 + 1 + 2 = 5`。实际 Ch27 缺少这层物理次序判断，故按研究合同定点深入；图 8 仅支持两条配方的局部处理时间方向，不证明任意算子可交换、全局最优或净收益。报告 §4 记录主张与落书边界。

## 恢复点

- 14 个必查日源及两条按需边界均已在报告处置；#11183 通过独立准入和相称证据验收，初筛与证据路径见上。最终独立验收通过，见日报 §6；外部保留仅按日报 §5 的触发条件定点重开。
- 上条为原验收范围。Data-Juicer 2.0 增量的独立验收见日报 §6；原来源、候选及保留项不重开。
