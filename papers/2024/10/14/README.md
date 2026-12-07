# Daily Research — 2024-10-14

**规范：** V3
**窗口：** 2024-10-13 ～ 2024-10-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:36:41+08:00

## 1. 结论

- **CogView3-Plus 的工程修订。** 智谱公开了 Diffusers 工件的加载入口，而发布时的演示固定指向作者分支。同一补丁也收紧 SAT 构造和前向接口。随附 Plus 配置已使用必需的尺寸与裁剪条件，依赖原通用形态的调用者则需要重新核验。
- 本窗审阅 1 个已知家族的重要修订，深入完成，不重评分。Ch24 已有同一骨干的长期设计论点。arXiv 本窗没有常规公告排程，全类别 DOI 登记实为 0；原榜回放覆盖的限制另留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[官方 RSS](https://openai.com/news/rss.xml)及 [API log](https://developers.openai.com/api/docs/changelog)。RSS 跨 10-10 MLE-bench 至 10-15 fairness。 | 已检查 | 可读官方时间流未给本窗独立材料。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API log](https://docs.anthropic.com/en/release-notes/api)的 10-08→10-22。 | 受阻 | API 有明确边界；Research／News 没有目标日完整的可读目录，近档索引在 10-08。 |
| SRC-GOOGLE-AI | [DeepMind publications p4](https://deepmind.google/research/publications/page/4/)跨 10-09→10-14，[Research 2024](https://research.google/pubs/?category=2024)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)及 [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 10-09→10-18。 | 受阻 | DeepMind 10-14 的具名文章另核为窗外；Google Research 年入口缺逐日证明。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[2024-10 工程文章](https://engineering.fb.com/2024/10/)及官博 [p10](https://ai.meta.com/blog/?page=10)／[p9](https://ai.meta.com/blog/?page=9)。可读博客日期段 10-09→10-18。 | 受阻 | Research Publications 未获目标日可读切片，现博客不替代研究目录。 |
| SRC-QWEN | 作者博客 [p5](https://qwenlm.github.io/page/5/)／[p6](https://qwenlm.github.io/page/6/)相邻 09-19→11-12；定点 [Qwen2-VL-72B](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)及 [AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)历史。 | 受阻 | 目标家族可读 11／8 条，无本窗变化；完整历史工件日索引缺失。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API logs](https://api-docs.deepseek.com/updates/)的 09-05→12-10 与 [V2.5 作者工件](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main) 8 条。 | 受阻 | V2.5 在 10-08 后至 12-11 无该历史分支事件；旧研究目录无法完整复原。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[具日日志](https://platform.kimi.com/blog/posts/changelog) 09-30→11-04 与[项目组织](https://github.com/orgs/MoonshotAI/repositories)。 | 已检查 | 可读发布轴的联网搜索及平台改版是相邻窗外项；组织页不证明各私下工件。 |
| SRC-TENCENT-HUNYUAN | 保持整源停止。 | 受阻 | 未请求该源及已确认的同身份；解除后才定点重开。 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)首屏和 p2、[Release Notes](https://docs.z.ai/release-notes/new-released)、[官方组织](https://github.com/orgs/zai-org/repositories)。精确复核 CogView、CogVideo #411。 | 受阻 | CogView 工程修订已核；CogVideo #411 两个公开端点在窗外。历史研究目录无可读当期切片，宽 commits API 403 rate limit 后停止。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[2024 官方年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)的 US locale。论文 0→20→40，博客 0→20，分别至 `has_more=false`。 | 受阻 | 实 47／2，声明 52／31；已读论文最近 10-10→10-22，博客最近 10-11→12-12。缺行不足以断言整源无命中。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方发布](https://github.com/PaddlePaddle/ERNIE/releases)、[千帆当月模型日志](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)和 [sitemap](https://ernie.baidu.com/sitemap-0.xml)。 | 受阻 | 千帆模型具日项邻 10-11／10-29；技术目录缺同期快照，宽 commits API 403 后停止。 |
| SRC-XIAOMI-MIMO | [MiMo 项目](https://mimo.xiaomi.com/)、[组织](https://github.com/XiaomiMiMo)和[首代论文 v1](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 登记的研究项目始于 2025，历史窗尚无该来源。 |
| SRC-MINIMAX | [双语博客](https://www.minimax.io/blog)、[中文站](https://www.minimaxi.com/blog)、[技术博客](https://agent.minimax.io/docs/techblog)及[组织](https://github.com/orgs/MiniMax-AI/repositories)。双语新闻 API 至 p9 终止、对照 p10 空页。 | 受阻 | 现可读旧中文条目仅到 10-23；最邻档索引为 2025，未复原 10-13 技术目录。 |
| SRC-ARXIV | [官方公告排程](https://info.arxiv.org/help/availability.html)、[本窗全类别 DOI 注册](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-12T16%3A00%3A00Z%20TO%202024-10-13T15%3A59%3A59.999Z%5D&page%5Bsize%5D=10&sort=name)、[目标窗 CS 归档查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20241012&to=20241014&output=json&filter=statuscode%3A200)。 | 已检查 | 北京窗内无常规公告，实登记 0；归档未提供本窗正文，不能据此断言所有非例行变更也不存在。 |
| SRC-OPENREVIEW | 本窗没有需查询的具体会议稿身份。 | 未触发 | 既有明确停止仍有效。 |
| 表外：[Hugging Face Diffusers](https://github.com/huggingface/diffusers/pull/9570) | CogView 移植明确触发，比对首 PR、当日作者工件和窗外 main／包发布。[来源侧记](../_sources/daily-20241014/SOURCE_EVIDENCE.md)列精确版本。 | 已检查 | 结论限固定源码及清单，不代运行验证。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogView3-Plus：Diffusers 适配与 SAT 条件边界](https://github.com/zai-org/CogView4/commit/aa192fd76d990c447bf904cb8c5c1b0f92c8592f) | 2024-10-13 | 作者公开可分组件的 Diffusers 加载工件与独立分支入口；同次 SAT 实现去掉条件模式切换并要求传入批次匹配的条件。重要修订，不重复评分 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#多通道统一后条件角色与输出角色仍需声明) · 同一骨干的读域、权重和调制分责已有；本次包工件及 SAT 兼容边界仅在日报维护。 |

## 4. 证据与知识整合

### [CogView3-Plus：Diffusers 适配与 SAT 条件边界](https://github.com/zai-org/CogView4/commit/aa192fd76d990c447bf904cb8c5c1b0f92c8592f)

[9 月 30 日原报告](../../09/30/README.md)已记录北京时间 09-29 的 SAT 工件和 DiT 主干。本窗 GitHub 公开 `PushEvent 42788673892` 在 10-12T16:03:56Z，即北京时间 10-13 00:03:56。该事件公开的精确补丁包含双语公告、CLI、Gradio 和 SAT 调整。HF [固定工件清单](https://huggingface.co/zai-org/CogView3-Plus-3B/blob/0defbe58650cc249eb077c025ea4c119e23ae249/model_index.json)记录 `0.31.0.dev0`，明列 `CogView3PlusPipeline`、T5 tokenizer／编码器、2D transformer、`AutoencoderKL` 与 `CogVideoXDDIMScheduler`。比对 10-12 两个 HF 树，早树已经有各组件，后树只增双语卡，保对象时钟和技术公告角色。作者 CLI 示例声明 CPU offload 与 VAE 切片／分块；[Space 固定依赖](https://huggingface.co/spaces/THUDM-HF-SPACE/CogView3-Plus-3B-Space/blob/47a3780c8d1844f8414dfe0f9c2f5b8f2ae5e459/requirements.txt)指向作者 fork 的分支。上游 [#9570](https://github.com/huggingface/diffusers/pull/9570) 10-02 提案、北京时间 10-14 合并，0.31.0 wheel 到 10-22。按组件可组装及版本依赖分别验，现有证据不证明当时无条件安装上游 main 即可运行、服务实际在线或与 SAT 的输出数值一致。

同一补丁的 SAT `DiffusionTransformer` 取消具名 `activation_func` 参数、内部固定 tanh 近似 GELU，且取消按 `num_classes` 选 label embedding 的分支。构造必须有 `adm_in_channels`，前向实际无条件读取 `y.shape[0]`、与 `x` batch 对齐后加到时间 embedding；此前无类别条件可传 `y=None`。旧自定义条件模式、activation 覆盖及无条件调用因此要重新验证。两版随附 [Plus YAML](https://github.com/zai-org/CogView4/blob/aa192fd76d990c447bf904cb8c5c1b0f92c8592f/sat/configs/cogview3_plus.yaml)同字节，已经走 sequential 1536 维条件，编码原尺寸、裁剪起点和目标尺寸。两版精确 SAT 文件的 AST 对比显示图文调制、共同 Attention／MLP 与只取图像输出沿用旧逻辑。没有 GPU 对照；Ch24 保留其已证的设计取舍，本次报告限定移植工件和运行接口。

## 5. 缺口与下一步

**本窗终态保留项。** [来源侧记](../_sources/daily-20241014/SOURCE_EVIDENCE.md)保留各入口的边界。机构旧日目录或缺失分页只在取得可覆盖目标日的同期官方目录或确切技术原件时定点重开。混元整源及既停身份依原停点。arXiv 排程与 DOI 记录能说明常规公告边界；取得目标日标题页、例外公告或实际修订时，仅重核对应项。上述缺口不用于正面证据、Books 或无遗漏断言。

窗外定点交接。CogVideo [#411](https://github.com/zai-org/CogVideo/pull/411) 在北京时间 10-12 初开，只有一块同日 patch，10-14 合并；Diffusers #9570 main 与 DeepMind 的 Predicting from Strings 记录亦在本窗后。交对应日期独立处理；不在本日报重复处理。

## 6. 复核

复核者：/root（非作者）。

结论：通过

独立核有效期、14 个每日入口、定点触发和对应归档停止位置。逐项对照唯一候选的当期公开 push、两个 HF 树、实际 Space 依赖、SAT 前后十个顶层类／函数及相同 YAML，确认唯一类发生条件接口调整。核既有 Ch24 实际段落后保留「已有覆盖」。抽检了 #411 无同日独立差分、上游稍后合并、Seed 两个 locale 及下一常规公告对照，不由空档证明无遗漏。V3、内部 Markdown 链接及 Git 两侧空白检验通过。
