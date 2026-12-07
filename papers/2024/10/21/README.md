# Daily Research — 2024-10-21

**规范：** V3
**窗口：** 2024-10-20 ～ 2024-10-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:17:56+08:00

## 1. 结论

- Janus 1.3B 的 tokenizer 修补恢复图像生成空条件分支使用的 pad ID。LayerSkip 给普通 AR 基线加上与投机路径相容的 KV 接口。两项改变了实际执行或比较条件，均没有随补丁发布匹配的质量、吞吐或时延对照。
- MovieGenBench 公开了包含题型与运动级别的 1,003 行视频评测 CSV，使既有样本可以分层比较。版本链里还有表头修订、文档合并和无内容变化的历史重写。
- 本窗有 3 个去重家族，均为重要修订、已完成影响范围内的深入审阅，未重复评分。Books 判断均为仅报告，无书稿改动。本日无 arXiv 公告候选，依据是原榜回放、公告日程与注册补检。历史目录和访问限制见 §5，独立复核待完成。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml) 2024 条目 170，10-17 o1 → 10-22 Lenfest；[API 日志](https://developers.openai.com/api/docs/changelog) 2024 年 10 月列 10-01、10-17、10-30。 | 已检查 | 本日所查目录与发布日志无适用新事件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[10-08 同期原档](https://web.archive.org/web/20241008204154id_/https://www.anthropic.com/news)、[API 日志](https://docs.anthropic.com/en/release-notes/api) 10-08 → 10-22。 | 受阻 | 2024-10-20 Research/News 同期目录缺，API 邻项均在窗外。 |
| SRC-GOOGLE-AI | [DeepMind 出版 p4](https://deepmind.google/research/publications/page/4/) 的 10-14、10-09 近邻，[Google Research 2024](https://research.google/pubs/?category=2024) 与 [博客 2024](https://research.google/blog/?category=2024)，[Vertex 日志](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_18_2024) 10-18 → 10-22。 | 受阻 | Publications CDX 空，Gemini API 当前页无此历史段，先前具名 Google/OpenReview 挑战保持停止。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog p9](https://ai.meta.com/blog/?page=9)／[p10](https://ai.meta.com/blog/?page=10) 10-18→10-22、[10 月工程日志](https://engineering.fb.com/2024/10/) 10-15→10-22；定点 LayerSkip、Lingua、MovieGenBench。 | 受阻 | 两家族有明确差额，缺本日完整 Publications 原目录。旧视频 HF 权限墙停止。 |
| SRC-QWEN | [Blog p5](https://qwenlm.github.io/page/5/)／[p6](https://qwenlm.github.io/page/6/) 09-19 → 11-12；定点 [72B](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)／[AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main) 11／8 条。 | 受阻 | 可读切片无本日工程变化，缺完整当日工程入口。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/) 09-05 → 12-10、V2.5 固定 8 条，Janus [HF 历史](https://huggingface.co/api/models/deepseek-ai/Janus-1.3B/commits/main)／[Git 主干](https://github.com/deepseek-ai/Janus/commits/main/?since=2024-10-19&until=2024-10-20) 核到修补。 | 受阻 | Janus 已审，完整当年研究目录缺。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[更新日志](https://platform.kimi.com/blog/posts/changelog) 09-30 → 11-04、[作者组织](https://github.com/orgs/MoonshotAI/repositories)。 | 已检查 | 所查公开目录中本日无适用新事件。 |
| SRC-TENCENT-HUNYUAN | 用户指定整源停止，未请求该源和已识别同身份。 | 受阻 | 仅在用户明确解除范围后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首屏和 p2、[News p3](https://www.zhipuai.cn/zh/news?page=3) 09-12 → 10-28、[发布说明](https://docs.z.ai/release-notes/new-released)；CogVideo、GLM-4 两日 PR 和主干窗口。 | 受阻 | #434 仅 README 列表，准确初开/合并均窗外。缺本日研究原档。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)／[Papers](https://seed.bytedance.com/en/public_papers)，[论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 0→20→40、[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) 0→20。 | 受阻 | 论文 19/18/10、博客 2/0，结束。实得 47/2、目录声明 52/31，论文邻项 10-10、10-22，缺未显示条目的日级证据。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[作者发布](https://github.com/PaddlePaddle/ERNIE/releases)、[千帆旧日期表](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp) 10-11 → 10-29 → 10-31。 | 受阻 | API 日期表无本日项，博客最近存档为 2025-06-30，历史 Research 缺。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)、[作者组织](https://github.com/XiaomiMiMo)与 [首批论文](https://arxiv.org/abs/2505.07608v1)对照。 | 不适用 | 登记的 MiMo 研究家族与入口当时尚未成立。 |
| SRC-MINIMAX | [英文作者博客](https://www.minimax.io/blog)、[中文作者博客](https://www.minimaxi.com/blog)、[实验组织](https://github.com/MiniMax-AI)，两语言新闻 API p8/p9/p10 各 6/5/0。 | 受阻 | 中文末到 2024-10-23，英文末到 2025-02-09。缺本窗技术清单。 |
| SRC-ARXIV | [Friday 原榜](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new) 三次请求落同一实际 archived body，959 个旧榜位；本窗 DOI page 1 total 0，两 UTC 日的 OAI 分别 0 和 1 条行政更新，按[日期证据](../_sources/daily-20241021/ARXIV_EVIDENCE.md)核定。 | 已检查 | 本窗无登记候选。近邻抓取在本窗末后 56 秒，正文仍为周五，未把旧榜或下一个 BJT 日的原件算入。 |
| SRC-LM-EVAL-HARNESS | LayerSkip 实验分支使用 `lm_eval==0.4.5`，定点比 [上游 HFLM.generate_until](https://github.com/EleutherAI/lm-evaluation-harness/blob/v0.4.5/lm_eval/models/huggingface.py#L1182-L1300) 及本日分支。 | 已检查 | 只核 `until` 的调用边界与消费差异，上游没有在本报告被认定发生新发布。 |
| 补检：[GH Archive](https://www.gharchive.org/) | 有同家族版本线索后，按具时记录取两 UTC 日实际 10 个小时档，筛五个具名项目，仅核公开主线或分支证据。[时钟、定点查询和排除样本](../_sources/daily-20241021/SOURCE_EVIDENCE.md) | 已检查 | 只确认 GitHub 的具名公开事件，不覆盖其它工件分发渠道。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Janus 1.3B tokenizer 修补](https://huggingface.co/deepseek-ai/Janus-1.3B/commit/b238799f20be0c338bfab6cd598c526ff6b92dc6) | 2024-10-20 | 重要修订。显式补齐图像生成空条件路径消费的 pad 配置。不重复评分。 | 深入完成 | 仅报告 · 限于旧 checkpoint 的 loader/配置配套与作者定性返回。 |
| [LayerSkip 普通 AR 基线对齐 cache 接口](https://github.com/facebookresearch/LayerSkip/commit/62debc0db07f26e6652ac176bae303d63b03873b) | 2024-10-20 | 重要修订。对照的 AR 执行引入本地 forward 与 legacy cache 往返，另有本日 stop 条件实验分支。不重复评分。 | 深入完成 | 仅报告 · 静态改进确定了一个实现侧比较条件，缺实际等价和收益对照。 |
| [MovieGenBench 作者主线新增视频标签 CSV](https://github.com/facebookresearch/MovieGenBench/commit/d026c37d00f7409de76ed89d635ccb81f7be441b) | 2024-10-20 | 重要修订。既有视频题增发题型和运动等级数据以及准确列名。不重复评分。 | 深入完成 | 仅报告 · 可复查的分层输入，缺标签独立验证、评分器或可归因的新评测结果。 |

## 4. 证据与知识整合

### [Janus 1.3B tokenizer 修补](https://huggingface.co/deepseek-ai/Janus-1.3B/commit/b238799f20be0c338bfab6cd598c526ff6b92dc6)

10-18 Janus v1（`2410.13848`）原模型和最初 HF 权重身份保持。10-20 依次在 [special-token map](https://huggingface.co/deepseek-ai/Janus-1.3B/commit/5294d91ce52b7c3ef88699d49768ee843226eac2) 和 tokenizer config 显式登记既有 pad。前一版 JSON 的值是 null，固定 tokenizer 文件中的 pad 仍是已有 token 100015。代码 `VLChatProcessor.pad_id` 读不到 pad 时以 EOS 代用，`generation_inference.py` 把 CFG 空条件各行的内部 token 位置填成此 id，然后才作 embedding、取 generation logits。作者 [模型卡](https://huggingface.co/deepseek-ai/Janus-1.3B/commit/2cf2f4092e27d56c18860bb21ff910fb54cd77cb) 和 [Git 当日 patch](https://github.com/deepseek-ai/Janus/commit/b5a50686d6e21208a23edafdd82f3b491c98c759) 都把旧配置的遗漏关联到较差的视觉结果，后者的 Gradio demo 重用同一生成角色。确定的差额是 loader 能取得不同 token ID，未复现图像质量变化，亦未把中间 map 和最终 config 的解析效果对所有 loader 作同一化处理。Ch24 [图像生成范式](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已有条件和空条件分支的输入角色。本次是特定 tokenizer 资产配套的修复，保留版本事实。

### [LayerSkip 普通 AR 基线对齐 cache 接口](https://github.com/facebookresearch/LayerSkip/commit/62debc0db07f26e6652ac176bae303d63b03873b)

10-20T02:57:43Z 主干实际 push 后，普通 AR 不再直接通过原模型外部 forward，改由本地 forward 取历史长度、构造位置与 mask。全部 decoder 层内部消费 DynamicCache，返回给外层循环时恢复 legacy cache。作者明确把这项变化用于与先前 `forward_early`／`forward_remainder` 的外部格式对齐。此前 Llama 3.2 1B 的合入是不同版本事实。静态对读仅证格式和执行路径，不说明前后 logits 或 tokens 必然相同，也不把某个速度差归因给 cache 变更。

独立的 [14:46:35Z 实验分支](https://github.com/facebookresearch/LayerSkip/commit/e38784d6ece628681056ef5b43ba3b925052471a) 把 harness 请求的 `until` 给运行时 StopStringCriteria，仍用文本切掉返回后缀。普通 AR 步进会把 `input_ids` 改为最新单 token，投机一侧在草拟循环内用步首输入检查。因此静态不支持跨 token 停止或两条路线有效长度一致的结论，且分支未证明已合主线。Ch48 [投机解码](../../../../books/part-05-inference-system/48-speculative-decoding.md) 已区分真实提交状态与提案状态。本日是具名仓库比较和评测入口修订，未提出新的长期机制。

### [MovieGenBench 作者主线新增视频标签 CSV](https://github.com/facebookresearch/MovieGenBench/commit/d026c37d00f7409de76ed89d635ccb81f7be441b)

[公开 push](https://data.gharchive.org/2024-10-19-16.json.gz) 10-19T16:24:38Z 即本窗日 00:24:38 首次将 CSV 放到主线，相对于 BJT 10-19 有 1,003 行视频 prompt 的无标签文本。CSV 在 BJT 00:37:32 的[后一精确版本](https://github.com/facebookresearch/MovieGenBench/commit/b82ee1788f57b4c8a8539a15bcd39020961d3507) 将 header `motion_class` 改为 `motion_level`，保留 `prompt,concept` 和所有数据行。实读有 998 个不同的 prompt 值，low/medium/high 为 439/299/265 行。与无标签文本按顺序比对差两项尾空格与一处仍留旧拼写，按 prompt 文本直接拼接会遇到重复和不匹配。这个差额能支持用固定版本的标签做分层评测，不能把分层本身当改进了模型分数或验证了标注。两份较早音频 JSONL 保持一致，晚些时候的主干重写也保持基准数据 blob 一致。技术报告 §3.5.2／§6.3.2 的定义和现在的可用输入角色分开，Books 保留既有机制，不引入数据快照。

## 5. 缺口与下一步

**本窗终态保留项。** 旧研究目录方面，Anthropic Research/News 缺 10-20 日档，Google 缺 DeepMind Publications 和历史 Gemini 切片，Meta 缺同日 Publications，Qwen 缺完整工程入口，DeepSeek 缺历史研究目录，Z.ai／ERNIE 缺 2024-10 当期研究页，Seed 的 5 条论文和 29 条博客差额未在可读列表显示，MiniMax 两语言当前公开列表都未到本窗。接受目标日期可核的官方索引、原文章页或明确版本活动记录，只重开对应源和身份。当前已取得的各源入口、实际停止与定点候选见 [来源侧记](../_sources/daily-20241021/SOURCE_EVIDENCE.md)。这些缺口不用于正面证据、Books 或无遗漏断言。

用户停止的腾讯混元和已知 Google/OpenReview 挑战不触达。旧 MovieGen 视频 HF 历史已遇权限墙，本日只使用独立公开的原 Git 标签和作者技术报告。仅在用户解除适用停止或交付可授权直接阅读的必要原件后定点重开其自身，避免以今天的工件反推历史。

本窗外线索为 MovieGenBench 的音频 JSONL 独立工件，公开 push 发生于 10-18T14:31:34Z（BJT 10-18），归 [10-19 Daily](../19/README.md) 定点复查，与本日视频标签分开。同家族报告初稿定义见 [10-05 Daily](../05/README.md)。本日报告不把它当当日新项。

## 6. 复核

复核者：/root（非作者）。

结论：通过

独立核对 14 个固定入口、代表性排除及 LM Eval Harness 定点触发，复算周末原榜和注册正控。三项同族修订均回到发生在本窗的原件：Janus tokenizer 显式 padding 与静态 CFG 消费；LayerSkip 主干原差分及另外实验分支的停止边界；MovieGenBench 前后两个公开主支版本与实际 CSV 的 1,003 行、998 个题和各运动组。抽样对照了重复 reset、已在前窗的音频、CogVideo 文档差分及未取得的研究日档，相关保留只按精确条件重开。无 Books 写入，V3、内部 Markdown 链接和两侧 Git 空白检查通过。
