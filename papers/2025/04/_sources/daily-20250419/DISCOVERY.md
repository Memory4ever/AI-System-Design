# 2025-04-19 Daily：发现与准入交接

作者范围仅北京 2025-04-18（UTC `[2025-04-17T16:00Z,2025-04-18T16:00Z)`）。不使用 Catchup，不访问或替代暂停的混元来源。与 04-18 非作者工作分开；以下是作者意见，未替独立人署名。

## 原榜

[Availability](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250418050000)定位到 [20250418051633 原样回放](https://web.archive.org/web/20250418051633id_/https://arxiv.org/list/cs/new)。实际原档 `/private/tmp/aisd-author-0419-cs-raw`：2,151,559 B，SHA-256 `eaecd4ddc3640c26be66910335057845ee19dda9d93a77151bb74c61bd3c7338`，原始日期头 Friday, 18 April 2025；402 New、41 Cross、261 Replacement，704 独立 ID。编号下文按实际 HTML 顺序，1 起算。用[当期官方公告日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)和实际日头，不把摘要页提交当公告。大榜遍历只看与训练、推理、压缩、Agent、评价和视觉时序有关的关键词及标题；命中再看具名完整摘要，不是 704 篇审阅队列。

## 首批拟项与排除

| 榜位 / 精确稿 | 原榜完整题摘支持的准入及须核反侧 |
| --- | --- |
| New #23 [Speculative Thinking v1](https://arxiv.org/abs/2504.12329v1) | 2+2+2=6。按推理结构分歧调度大模型介入，不是 token 验证；输出缩短不等 GPU 时间，尤其是大模型触发和双模型驻留。 |
| New #76 [Default MoE v1](https://arxiv.org/abs/2504.12463v1) | 3+2+2=7。未选专家以历史 EMA 代入 router 梯度估计，保稀疏专家计算；旧输出过期、是否同 compute、参数实梯度和代理 Router 梯度分别核。 |
| New #87 [Pre-training Indicators v1](https://arxiv.org/abs/2504.12491v1) | 2+2+2=6。用同尺度 50 个 1B 对照、SFT 后成对排序核 perplexity 代理失效，不由固定尺度反证否定 scaling law；防数据/任务及配对验证泄漏。 |
| New #106 [MOM v1](https://arxiv.org/abs/2504.12526v1) | 3+2+2=7。将中间推进峰值与 KV offload 一起核，不用长上下文可装入证明任务质量、端到端全快或无 CPU/搬运成本；摘要中的模型命名疑点由原表定点确认。 |
| New #157 [FramePack v1](https://arxiv.org/abs/2504.12626v1) | 初拟 3+2+2=7；**改为窗前同核心，不计本日。** 见下面实际作者 PDF 文本对照，原拟理由保留为归属日线索。 |
| New #286 [Exact Learning Dynamics of ICL v1](https://arxiv.org/abs/2504.12916v1) | 2+2+2=6。线性 Transformer 回归下 covariance 分离学习时标，与非线性实验证据分开；解析假设与非线性机制外推须核。 |
| New #310 [Low-Precision GPGPU VM v1](https://arxiv.org/abs/2504.12984v1) | 3+2+2=7。thread block 与布局代数保非标准位宽计算路径；不同编译器/手写 kernel 的任务、位宽、精度、形状和硬件不能合并成全面优势。 |
| New #336 [NoisyRollout v1](https://arxiv.org/abs/2504.13055v1) | 2+2+2=6。对同一输入混清晰与适中扭曲的 rollout 并 anneal；固定采样预算、优势组构成及噪声是否伤害可验证性须明列。 |
| New #382 [MIB v1](https://arxiv.org/abs/2504.13151v1) | 3+2+2=7。因果变量与 circuit localization 两条不同介入测量；限所测模型/任务和监督可用性，SAE 对 neurons 的反侧不是稀疏表示普适结论。 |
| New #387 [CLIMB v1](https://arxiv.org/abs/2504.13161v1) | 3+2+2=7。以语义聚类和代理预测迭代选无明示领域数据的 mixture；保基座、续训和 token/搜索预算，代理跨尺度仍待核。 |
| New #393 [Sleep-time Compute v1](https://arxiv.org/abs/2504.13171v1) | 3+2+2=7。问题未到先持久化上下文衍生计算，同状态多请求摊销；可预测性、离线预算与过期，不能把在线预算降幅当总成本。作者早期博客若明确同命题则定点去重。 |

- **New #59** [Position: The Most Expensive Part of an LLM should be its Training Data](https://arxiv.org/abs/2504.12427v1)：全文题摘为成本伦理主张和用工资估算重制成本，不等实际数据获取成本或训练系统改变；本窗不评分。
- **New #94** [Reinforcement Learning from Human Feedback](https://arxiv.org/abs/2504.12501v1)：完整题摘定位教材，梳理已有方法与问题，不由主题高度相关转成新训练机制。
- **New #102** [BrowseComp v1](https://arxiv.org/abs/2504.12516v1)：完整题摘的 1,266 个短答持久检索任务与 [OpenAI 04-10 原发](https://openai.com/index/browsecomp/)为同核心，已在 [04-11](../../11/README.md) 所属日处理；不因 arXiv 04-18 公告重列。
- **Replacement #655** [ReTool v2](https://arxiv.org/abs/2504.11536v2)：完整原榜同摘要、Comments `fix typos`，但版本尺寸明显变化；只比关键方法、训练评价和限制，不由标签直接关。#656 REAL 及其它具名修订进入额外筛查，不在此批签字。

独立初校请求：以上原拟 11 个位置中现有 10 个拟项，核日期和前 3 条明确排除，并定点复核 #157 窗前归属。非作者请另写本日 `INDEPENDENT.md`；作者继续来源和余批，不把提交交接当签收。

## 具名版本、归属和官发

- **#157 FramePack 归属证据。** [同一第一作者项目 PDF 的 20250417095920 快照](https://web.archive.org/web/20250417095920id_/https://lllyasviel.github.io/frame_pack_gitpage/pack.pdf)实际下载 `400579` B、SHA-256 `e9a1d17075a71cfce89e20476ff9a57e88ebf5cbe47799fa109575c1312a6385`（北京 04-17 17:59:20）。精确 [arXiv v1 PDF](https://arxiv.org/pdf/2504.12626v1)实际 `400575` B、SHA-256 `8c93993bf51ae8702fd169205e57f24ee42dc68b798bcd8d5e9709c3f098d274`。分别用 pypdf 提取并空白归一，5 个词差额仅早稿的 `arXiv:submit/6368464 [cs.CV] 17 Apr 2025` 水印；除早稿 submission 和 v1 arXiv 水印外，按 7,022 tokens 比对无差。北京 04-17 的 [公开项目讨论](https://github.com/lllyasviel/FramePack/issues/1)和[固定 README](https://github.com/lllyasviel/FramePack/blob/0e5fe5d7ca13c76fb8e13708f4b92e7c7a34f20c/README.md)仅作旁证。转交 04-18 作者；不在 04-19 把同核心再收为论文。原件临时文件 `/private/tmp/aisd-author-0419-e-frame-{early,arxiv}-pdf`。
- **Replacement #655 ReTool v1→v2：重要澄清，不重复评分（原发布在 04-18 报道）。** 精确 [v1](https://arxiv.org/html/2504.11536v1)/[v2](https://arxiv.org/html/2504.11536v2)的反馈 token mask、续接 KV 以及 Cold-start-only 的 AIME24 40.9% 在 v1 已存在；v2 §2.2/§3.1 补列冷启动两轮、Table 1 新脚注明确 text-based RL 使用 text cold-start，Cold-start-only 推理也启用解释器。比分和 32 次估 pass@1 的口径不变，结果表不是等整个 rollout 成本。只采用实际基线条件变化的披露，限报告，不把它叫新工具策略或授权变化。[独立校准](INDEPENDENT.md)已对原件确认。
- **Replacement #656 REAL v1→v2：明确排除为本窗重要修订，供独立定点抽检。** [v1](https://arxiv.org/html/2504.11543v1)/[v2](https://arxiv.org/html/2504.11543v2)归一段落/图表共 127 对 127；确有 §3–4 扩写 public hosting、例子和 WebArena 归类，但原已有 11 环境、112 任务、两类 evaluator 和可配置、上线基准以及主要结果；核心日不移动。不执行网页代理或产生作用于真实站点的操作。
- **Google Gemini 2.5 Flash preview：官发布拟 2+2+2=6（发布约束定点深入）。** [Google 官发](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-flash-preview/) JSON-LD `datePublished 2025-04-17T19:00:00+00:00` = 北京 04-18 03:00，是同一 [开发者公告](https://developers.googleblog.com/en/start-building-with-gemini-25-flash/) `gemini-2.5-flash-preview-04-17`。当时公开 0–24,576 thinking token 上限、0 关闭，实际用量可以低于上限；作者图为指定 benchmark 曲线，不是 p95 或总生成 token 通用 SLA。再核测试预算、收费与非推理分支；不采用后来 GA 的配置，不从控制表面推内部机制。
- **Anthropic Claude Code guide：原件排除。** 04-20 保留[工程原件快照](https://web.archive.org/web/20250420034405id_/https://www.anthropic.com/engineering/claude-code-best-practices)的 props `publishedOn 2025-04-18` 只有日期。实读其 1c 默认审批与 3b 独立测试证据的非操作性边界，作者明称是现有产品工作流举例，没有新发布语义、受控对比或安全保证；与已存在的 Claude Code 预览不重复，不需要为已排除的贡献继续查时刻。当前 /engineering 重定向的 live 文档不回填。
- **#393 Sleep-time Compute 的厂商博客不是先行稿。** [Letta 博客](https://www.letta.com/blog/sleep-time-compute/)的官方结构化日期是 2025-04-21；[代码最初提交](https://github.com/letta-ai/sleep-time-compute/commit/01fd7b30ab5489eefc3f47b17118353fe90d0812) `2025-04-18T14:32:30-07:00` 也已过本窗，提交本身非发布时间。4/18 原榜的 v1 仍单独处理，未推断全球首时。
