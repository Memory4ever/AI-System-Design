# 2025-03-05 Daily：当窗找源与首批准入

- 目标：北京时间 2025-03-04 自然日；起始核查 2026-12-02T10:56:57+08:00 前后。
- 用户停查 `SRC-TENCENT-HUNYUAN`，不改 Books、State，不处理其他报告。

## 日期与入口

- 已读取 [arXiv 2025-01-06 历史公告规则原文](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：周五 14:00 至周一 14:00 美东时段的最早公告是周一 20:00 美东；最终 ID 在公告前不得分配。目标时段是 EST（UTC−05:00），下表的最早界统一为 `2025-03-04T01:00:00Z`，即 3 月 4 日 09:00 北京时间。实际公告可晚于最早界。
- [DataCite 字段规则](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)：登记可见时间用 `registered`，不用 `created`。逐条 DOI 的归属、标题、正式 v1 提交记录核对后，用登记作最晚界。原始 `registered` 不是实际公告时刻；组合只限定 arXiv v1 公告日，不排除有证据支持的更早公开正文。
- 已打开 [官方 cs.CL 月榜](https://arxiv.org/list/cs.CL/2025-03?skip=0&show=50)：首 50 个 ID 的末端是 `2503.00845`，月榜有类别与 ID、无逐篇公告日。日期组合另核，不把这 50 项或整个宽榜变成逐篇队列。
- [DataCite 测试查询](https://api.datacite.org/dois?query=registered%3A%5B2025-03-04T01%3A00%3A00Z%20TO%202025-03-04T15%3A59%3A59Z%5D&client-id=arxiv.content&page%5Bsize%5D=5)：返回跨学科 1847 条、抽看第一页 5 个的字段是否可用，不作为项目候选数，不继续扫此宽入口。后续须结合类别、题摘主题。
- [Hugging Face 当日推荐 API](https://huggingface.co/api/daily_papers?date=2025-03-04)：读完当页 28 条推荐的 ID 与标题，只为定位具名线索；其日期字段不用于归档。不把剩余推荐作为待逐项处置队列。

## 首批待独立校准

每条 DOI 响应的 `id` 与 `attributes.doi` 对应表中论文，client=`arxiv.content`、state=`findable`。提交记录由 v1 摘要页与 DOI 中唯一 `Submitted/v1` 交叉匹配。

| v1 正式身份 | DataCite 原件 | Submitted/v1 UTC | registered UTC | created UTC | 作者首筛理由 |
| --- | --- | --- | --- | --- | --- | --- |
| [2503.00784 DuoDecoding](https://arxiv.org/abs/2503.00784v1) | [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.00784) | `2025-03-02T08:27:48Z` | `2025-03-04T05:05:08.000Z` | `2025-03-04T05:05:07.000Z` | 拟收，硬件分工和草稿预算改变串行草稿开销；6 |
| [2503.01496 Liger](https://arxiv.org/abs/2503.01496v1) | [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.01496) | `2025-03-03T13:08:00Z` | `2025-03-04T05:24:34.000Z` | `2025-03-04T05:24:33.000Z` | 拟收，K 投影迁为 gate、层内混合，有不同的转换成本；6。后续 v2 提交在 5 月，不作当窗修订 |
| [2503.01820 RSQ](https://arxiv.org/abs/2503.01820v1) | [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.01820) | `2025-03-03T18:46:33Z` | `2025-03-04T05:33:16.000Z` | `2025-03-04T05:33:15.000Z` | 拟收，选择哪些 token 主导 PTQ 重建是新变量，不能将旋转的效果归给重加权；5 |
| [2503.01307 Four Habits](https://arxiv.org/abs/2503.01307v1) | [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.01307) | `2025-03-03T08:46:22Z` | `2025-03-04T05:19:31.000Z` | `2025-03-04T05:19:30.000Z` | 拟收，受控对照区分初始推理行为与解答正确性，可能解释 RL 停滞；7。后续 v2 提交在 8 月 |
| [2503.01774 Difix3D+](https://arxiv.org/abs/2503.01774v1) | [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.01774) | `2025-03-03T17:58:33Z` | `2025-03-04T05:32:01.000Z` | `2025-03-04T05:32:00.000Z` | 代表性排除待校准：完整题摘有静态 NeRF/3DGS 新视角去伪影及蒸馏回填；非 action-conditioned/persistent dynamics，未显示改变基础生成模型训练或采样的判断。若校准认定“生成先验回填约束”直接改变 Ch24/25 的论点，只重开同类，不因 3D 标签统一排除 |
| [2503.01714 Word Form Matters](https://arxiv.org/abs/2503.01714v1) | — | `2025-03-03T16:31:45Z` | 未取 | 未取 | 代表性排除待校准：完整题摘以打乱单词的语义重构做定点指标和注意力图样分析，当前未给出通用 tokenizer 或注意力设计增量；不是仅凭小规模排除。公开日期未核；若全文具名因果干预确能改变解释，才恢复 |

## 续跑停点

首批已发出校准请求。Wegener 后续复核放在 [INDEPENDENT.md](INDEPENDENT.md)；首批四项留用，Difix3D+、LiteGS 与 Word Form Matters 维持排除。Word Form Matters 已定点看 v1 §4、§6–7 和 App. B：串扰动/遮挡是输入干预，但具体头的专门性仍来自分布统计而非头干预；不以小样本作排除理由。以下是当时扩展轨迹；最终状态看本页末尾及日报。

## 扩展主题检索及有界补检

- DataCite REST `/dois`，共用 `client-id=arxiv.content`；四组都附加 `registered:[2025-03-04T01:00:00Z TO 2025-03-04T15:59:59Z]`、`subjects.subject:(...)`，主题任一词匹配 `titles.title` 或 `descriptions.description`。实际分页均为 `page[size]=100; page[number]=1`，均返回 `totalPages=1`。四组有重叠，共 209 个唯一 DOI，是找源线索，不是 209 个本窗候选，也不保证登记较晚的事件被收回。
- 模型、训练：`cs.CL cs.LG cs.AI`；`"language model" OR Transformer OR MoE OR "linear attention" OR "state space model" OR "in-context learning" OR "post-training" OR "instruction tuning" OR "test-time scaling" OR "reinforcement learning"`，再与 `pretraining OR finetuning OR calibration OR reasoning OR alignment OR distillation OR scaling OR tokenizer OR "data selection" OR "attention mechanism" OR verification` 相交；47 条。
- 系统：`cs.CL cs.LG cs.AI cs.DC cs.AR cs.PL cs.OS cs.PF`；`"speculative decoding" OR "KV cache" OR "LLM inference" OR "language model serving" OR "distributed training" OR "mixture of experts" OR "GPU kernel" OR quantization OR "tensor parallelism" OR "context parallelism" OR all-to-all OR "GPU scheduling"`；95 条。未引号化的 all-to-all 产生噪声，未按噪声扩审；另跑系统分类 GPU/accelerator/Transformer/inference/分布式训练的窄查询作补足。
- 多模态：`cs.CV cs.RO cs.CL cs.AI cs.LG`；`"vision-language model" OR "multimodal language model" OR "world model" OR "foundation model" OR "video generation" OR "text-to-image" OR "vision-language-action" OR VLA OR "latent diffusion" OR "masked diffusion" OR "flow matching" OR "robot learning"`；51 条。
- Agent/评估：`cs.IR cs.MA cs.CL cs.AI cs.LG`；`"retrieval augmented generation" OR "retrieval-augmented generation" OR "agent memory" OR "tool use" OR "tool calling" OR "multi-agent" OR "language model agent" OR "LLM agents" OR "agentic" OR "evaluation contamination" OR "benchmark leakage" OR "LLM evaluation"`；39 条。
- 官方月榜对 12 个分类各请求 `/list/{cat}/2025-03?skip=0&show=500`，从首段标题浏览与上述机制同义的名称，定点看 `≤2503.01860` 的经验段，非公告边界。CL/LG/AI/CV/RO 各仅首批 500；DC/AR/PL/OS/PF/IR/MA 该页分别返回 301/137/82/21/58/255/188 条，不逐项关闭。AI 月榜首批末端回到 `2503.00206`，说明有独立交叉列表顺序，不以最后一项作日期边界。补检实际找回 EAGLE-3、ToolDial、SDRT 等 DataCite 四组没查到的命名；回到官方精确版本，不以是否命中某个查询准入。月榜本身不恢复逐日 Replacement；后续已恢复的 [CS 原榜及具名修订](#完整-cs-原榜具名对照)另计。

### 已核日期的后续初筛

下表各 arXiv DOI 使用 `https://api.datacite.org/dois/10.48550/arxiv.<ID>`；原始值以 UTC 保留。精确 v1 题摘与提交记录已取，组合条件同上：最早界统一 03-04 01:00:00Z，表内登记上界全部落在同一北京时间日。更早作者稿的具名信号另记；未读正文。

| 材料 | v1 UTC 提交 → 03-04 UTC 登记 | 判定与后续 |
| --- | --- | --- |
| [EAGLE-3](https://arxiv.org/abs/2503.01840v1) | 03-03 18:59:04 → 05:33:46.000 | 拟收：舍旧 feature prediction 约束，改写为 token loss、多层融合及训练时模拟自产输入；上游训练改变草稿推理边界。3 月 19 日 [项目记录](https://github.com/SafeAILab/EAGLE#update) 是代码发布，不替代首篇 |
| [PSA](https://arxiv.org/abs/2503.00392v1) | 03-01 07:56:42 → 04:54:30Z | 拟收：固定 top-k 改预算可变的迭代停止，增加 CPU/GPU 重叠及层间显存配置；区分被计算的 KV 与全驻留 KV |
| [PipeOffload](https://arxiv.org/abs/2503.01328v1) | 03-03 09:11:06 → 05:20:04Z | 拟收：按激活生存期选择 offload 子集，比较深 PP 的峰值与实际传输重叠 |
| [EliteKV](https://arxiv.org/abs/2503.01586v1) | 03-03 14:26:51 → 05:26:59Z | 拟收：按 head 留 RoPE 维度并联合低秩压缩 K/V，改变旋转前存储和解压成本；需区分改模/上训与无训压缩 |
| [ReMDM](https://arxiv.org/abs/2503.00307v1) | 03-01 02:37:51 → 04:52:13Z | 拟收：逆向转移允许 remask，使预训练 masked 模型能再分配推理步数；只审文本/离散图像，不展开暂缓领域 |
| [Large-Scale Data Selection](https://arxiv.org/abs/2503.01807v1) | 03-03 18:37:26 → 05:32:54.000 | 拟收：在百万量级用随机及更轻量的 RDS+ 检查小池筛选结论是否反转 |
| [VC-PPO](https://arxiv.org/abs/2503.01491v1) | 03-03 12:59:25 → 05:24:26Z | 拟收：拆开 critic 初始化与 actor/critic GAE 改动，长轨迹下不把 PPO 失效归结为算法名称 |
| [UVA](https://arxiv.org/abs/2503.00200v1) | 02-28 21:38:17 → 04:49:21Z | 拟收：视频/动作共 latent、分 head，保留联合训练信号而不把视频生成放进动作关键路径 |
| [STAR-Gen](https://arxiv.org/abs/2503.01238v1) | 03-03 07:03:00 → 05:17:31Z | 拟收：分别操纵视觉、语义、行为泛化，并以 VLA 的语义失败挑战只看总体成功率 |
| [ToolRet](https://arxiv.org/abs/2503.01763v1) | 03-03 17:37:16 → 05:31:43Z | 拟收：把工具选集从预选小集合扩成可检索库，测通用 IR 与任务通过率的断点 |
| [SEM-CTRL](https://arxiv.org/abs/2503.01804v1) | 03-03 18:33:46 → 05:32:50Z | 拟收：带背景知识的可计算约束改变仅靠语法 mask 的选择；待核可证正确的前提、搜索花费 |
| [Word Form Matters](https://arxiv.org/abs/2503.01714v1) | 03-03 16:31:45 → 05:30:24.000 | 经补核可限定 arXiv 公告日；准入仍按前述局部范围交独立校准 |
| [LiteGS](https://arxiv.org/abs/2503.01199v1) | 03-03 05:52:02 → 05:16:27Z | 代表排除：v1 优化的是静态 3DGS 的专用算子和 SDK，不接管 foundation 模型执行；DataCite 当前标题不同，不能倒填历史题摘 |

### 具名边界、修订和发布

- TensorRT-LLM：[维护者正式开发版公告 #2851](https://github.com/NVIDIA/TensorRT-LLM/discussions/2851) 的 HTML `relative-time datetime="2025-03-04T11:30:44Z"` 即北京时间 03-04 19:30:44。公告本身是本窗事件，不把链接的开发提交计作候选。具名增量：动态 logits processor 并弃用旧接口，以及动态槽位下累计 logprob 的正确性修复；须针对语义和修复范围查证，不扫其他功能。
- JAX：[0.5.2 changelog](https://docs.jax.dev/en/latest/changelog.html#jax-0-5-2-mar-4-2025) 标 03-04，无时区；[PyPI 原始记录](https://pypi.org/pypi/jax/0.5.2/json) wheel `2025-03-05T02:35:59.322994Z`，源码包 `2025-03-05T02:36:03.628022Z`，都为北京时间 03-05。补丁只恢复 TPU metrics 与 `tpu-info`，不是编译、并行或训练执行语义变更；不因 changelog 标签把 artifact 挪入此窗。
- [Adaptive IPI Defense Evaluation](https://arxiv.org/abs/2503.00061v1)：[同 DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.00061) v1 提交 `2025-02-27T04:04:50Z`，登记 `2025-03-04T04:45:32.000Z`，最初上下界跨日；现由官方日榜 Cross [198] 确认。v2 提交 `2025-03-04T03:32:46Z`，按日程最早北京时间 03-05，不并入；只采防守评价，不交付攻击方法。
- [KVCrush](https://arxiv.org/abs/2503.00022v1) 与 [Efficient Test-Time Scaling via Self-Calibration](https://arxiv.org/abs/2503.00031v1)：v1 分别提交 `2025-02-24T02:57:51Z`、`2025-02-25T00:21:14Z`，登记 `2025-03-04T04:44:29.000Z`、`2025-03-04T04:44:44.000Z`；时间组合原先跨日，现分别由官方日榜 Cross [195] 与 New [4] 恢复日期。
- [Microsoft Phi-4-Mini 技术报告 v1](https://arxiv.org/abs/2503.01743v1) 的 arXiv 公告在窗内，但 [2 月 26 日作者公告](https://azure.microsoft.com/en-us/blog/empowering-innovation-the-next-generation-of-the-phi-family/) 与作者账户固定 PDF 构成更早同核心证据。Wegener 对照两份 39 页 PDF，第 9–39 页归一化文本相同，前八页有差异但已确认同核心；不收为 03-04 新报告，不称文件字节相同。
- Google Research 的 [Gboard confidential federated analytics](https://research.google/blog/discovering-new-words-with-confidential-federated-analytics/)：此处初核留下日级日期与家族问题，后续已按合同 [定点判定](#google-cfa-日期与家族核验)，不是日期缺口。

## 来源停止点

仅查报告窗口；查询使用 03-04 字面日期（`March 4, 2025/Mar 4, 2025/2025-03-04`）及可落入该北京日的日期边界，站内或域名限制为下表。窗外行只为标定序列或处理同一具名实体，不开展其他报告；搜索未命中不是网页档案完整性保证。

| 来源 | 本轮实际停止点 / 处置 |
| --- | --- |
| SRC-OPENAI | 协调方恢复 [官方 Research Index 历史快照](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)，作者复取原 HTML：HTTP 200，241025 bytes，canonical 为 `https://openai.com/research/index/`，SHA-256 `04adce922a3f3cc8c8b7685c5d9869732321b2dec3623be2d9f96bca084cd88d`。按 DOM 列表顺序，03-10 的监测研究之后紧接 02-27 GPT-4.5 System Card 与发布，两侧足够跨过北京 03-04；索引夹档无当日条目。嵌入数据中的 System Card SEO `updatedAt=2025-03-04T23:20:42.385Z` 为北京时间 03-05，且是页面 SEO 元数据，不是正文重大修订。此前已定点检查 [API changelog](https://developers.openai.com/api/docs/changelog) 与 [Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes) 当期段，核 [GPT-4.5 原公告](https://openai.com/index/introducing-gpt-4-5/)与 [Responses API/Agents SDK 原公告](https://openai.com/index/new-tools-for-building-agents/) 的归属。没有据此新增候选，也不把索引夹档泛化成全站零命中。 |
| SRC-ANTHROPIC | 按[独立恢复回执](INDEPENDENT.md#anthropic-近窗来源恢复)核 [Research 窗前原页](https://web.archive.org/web/20250303042718id_/https://www.anthropic.com/research) 与 [窗后原页](https://web.archive.org/web/20250304235723id_/https://www.anthropic.com/research)：总目录各 60 条（四组 60/24/21/12），最新总卡均为 02-25 行为研究，无北京 03-04 卡。[News 原响应](https://web.archive.org/web/20250306124831id_/https://www.anthropic.com/news)嵌入 `publishedOn` 共 99 条，03-06 10:45Z 政策意见紧接 Series E 03-03 17:00Z，后者是北京 03-04 01:00、贡献排除。[03-07 Engineering 原页](https://web.archive.org/web/20250307015909id_/https://www.anthropic.com/engineering)仅载 SWE-bench、Building effective agents、Contextual Retrieval 三项旧记录。02-24 [Claude 3.7 与 Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet) 属别日。检查止于这些实取切片，不外推未载入分页或公司全渠道。 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/) 和 [Google Research Publications](https://research.google/pubs/) 入口、官方域日期与主题查到 CFA。补核 [Research 月档](https://research.google/blog/2025/03/) 及公告原 HTML，均标 03-04；无相冲突的原发元数据。按日级日期准入其生产披露及白皮书实质修订，不重计旧文。 |
| SRC-META-AI | [FAIR 研究页](https://ai.meta.com/research/) 与 ai.meta.com、about.fb.com、engineering.fb.com 的日期/架构、开放模型、训练限定结果；可见 [FAIR 02-07 研究发布](https://ai.meta.com/blog/machine-intelligence-research-new-models) 和 [03-18 Llama 下载公告](https://about.fb.com/news/2025/03/celebrating-1-billion-downloads-llama/)，均非本窗。补试 AI 博客分页，未从公开响应核得可夹窗的日期列表；不以索引片段反推 FAIR 当日覆盖，需历史列表或具名原件才重开。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 实际 44 项，历史邻接从 02-25 02:00:04 +0800 QwQ-Max-Preview 跳到 03-06 00:00:04 +0800 QwQ-32B；日期补检无本站窗口新条目。 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/) 与 [API changelog](https://api-docs.deepseek.com/updates/) 定点历史段；API 记录前后为 01-20 / 03-24。官方域及 DeepSeek GitHub 的窗口、Open Source Week、发布/技术报告关键词补检未见独立 03-04 公告，不把普通 commit 计事件。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog) 同一有日期目录中 Muon 为 03-03、下一可见条目 04-07；[MoonshotAI 官方组织](https://github.com/MoonshotAI) 核对应 Moonlight 家族。不是本窗首次论文，未见 03-04 单独实质公告。 |
| SRC-TENCENT-HUNYUAN | 用户停查，未打开该来源，不作零命中判断。 |
| SRC-ZAI | [Research 首页](https://www.zhipuai.cn/zh/research) 首屏最早 2025-12-09，动态历史未恢复；[发布说明](https://docs.z.ai/release-notes/new-released) 与定点补检找到 [CogView4 官方发布日志](https://github.com/zai-org/CogView4#project-updates)。按合同接受官方 03-04 日级条目确认开放 diffusers 权重/适配，不因缺时分排除。现行[模型卡](https://huggingface.co/zai-org/CogView4-6B)给出 BF16/FP32 与 FP16 溢出边界，引用的是 CogView3 论文，不是 V4 对照。代表排除理由是当日披露未给能支持独立技术贡献的 V4 机制或比较，不是源零命中。[模型 API](https://huggingface.co/api/models/zai-org/CogView4-6B)和[当日文档版本](https://huggingface.co/zai-org/CogView4-6B/commit/fdddd50f70e02fbec257077d8a7119297dc3abd1)只用于找原件，不拿建库或提交时刻当公开事件。 |
| SRC-BYTEDANCE-SEED | 协调方恢复 [官方历史分页 offset=200](https://seed.bytedance.com/en/public_papers?order_desc=true&offset=200)（340745 bytes）；作者复取原 HTML 为 HTTP 200 / 340801 bytes，[LLaVA-Critic 卡](https://seed.bytedance.com/en/public_papers/llava-critic-learning-to-evaluate-multimodal-models)下接 Babel Tower、TC-MoE、FlexPrefill、SuperGPQA。按[日级前置回执](INDEPENDENT.md#日级前置闭合检查)确认该卡标 03-04，题、作者和可见技术核心与 2024 年 [2410.02712v1](https://arxiv.org/abs/2410.02712v1) 同一，旧核心不重计。动态 PDF 不绑定当日重大正文；v2 `03-04T00:49:07Z` 是提交、错过该次公告截止，常规日程最早北京时间 03-05，不作当日首公开。只隔离当窗可能的重大增量，取得当日可绑定正文才重开。另查 [SuperGPQA 博文](https://seed.bytedance.com/zh/blog/doubao-seed-team-launched-supergpqa-an-open-source-benchmark-test-set-covering-285-disciplines)：[2502.14739v1](https://arxiv.org/abs/2502.14739v1) [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.14739) 登记在 02-21，后续 v3 提交在 UTC 03-05，未见本窗新增协议。 |
| SRC-BAIDU-ERNIE | [技术入口](https://ernie.baidu.com/blog/zh/) 和 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 可见后来的报告/模型；[官方季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results) 只给 4.5/X1 的 3 月归属。当天主题定位无可确认技术发布，未用整月结果或公司稿补齐历史目录。 |
| SRC-XIAOMI-MIMO | [官方 MiMo 项目](https://github.com/XiaomiMiMo/MiMo) 与 [首代模型 API](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL)：首代 RL 模型库创建 `2025-04-29T23:48:55.000Z`，公司 [Q2 说明](https://ir.mi.com/system/files-encrypted/nasdaq_kms/assets/2025/08/19/5-36-23/25Q2%20AC_ENG.pdf) 核的是本项目首代 Q2 节点。目标窗早于名录中的 MiMo 公开项目；不等于小米无其他 AI 研究。 |
| SRC-MINIMAX | [中文技术博客](https://www.minimax.cn/blog)按原 HTML 卡片日期读取，2025-10-27 [MiniMax M2 & Agent](https://www.minimax.cn/blog/minimax-m2) 下接 2025-01-15 MiniMax-01；[后者公告](https://www.minimax.io/news/minimax-01-series-2)同属 01-15 首发。该切片夹住 03-04，无当窗卡；[英文博客](https://www.minimax.io/blog)及官方域主题补检未定位具名原件。[Agent Tech Blog](https://agent.minimax.io/docs/techblog)现跳转 Code Research，旧路由 [03-01～03-10 CDX](https://web.archive.org/cdx/search/cdx?url=agent.minimax.io/docs/techblog&from=20250301&to=20250310&output=json)没有历史响应。旧历史片段受阻，不能用中文博客已查替代；只凭新取得的旧页或带日具名原件重开。 |
| SRC-ARXIV | 四组唯一页与 12 分类有界补检见上；此前复取 [cs.LG 原榜](https://web.archive.org/web/20250304091357/http://arxiv.org/list/cs.LG/new) 验证具名日期。协调方已恢复 [完整 CS 官方原榜](https://web.archive.org/web/20250304054249id_/https://arxiv.org/list/cs/new)，作者对原 HTML 回读。原榜可得但不等于已审，后续只核[具名项](#完整-cs-原榜具名对照)。 |
| SRC-OPENREVIEW（按需） | 只核 ToolDial、All Roads、DCWM、ReKV 更早稿线索。论坛验证停止且未绕过；可读作者稿与会议 PDF 不能证明更早公开日期。 |
| AAAI 2025（定点补检） | 只核 Online DPO 的官方排期、分发页与正文。[AIA 官方子排期](https://aaai.org/wp-content/uploads/2025/02/AIA-Poster-Schedule.pdf#page=2)把同题同作者 #245 明确列在 02-28；[出版方 Crossref 登记](https://api.crossref.org/works/10.1609/aaai.v39i26.34942)的 `published-online` 为 2025-04-11，`deposited` 为 2025-04-11T14:25:58Z。这锁定现有会刊版本的线上出版，不排除 02-28 展示的独立公开正文。出版方落地页返回验证后停止，不扫大会清单。 |
| SRC-JAX、SRC-TENSORRT-LLM（按需） | JAX 0.5.2 已核 changelog、PyPI 版本及范围，包上传在北京时间 03-05，TPU 监控补丁不纳入候选；NVIDIA #2851 成功定位 03-04 BJT 原公告，核 #2787 diff、#2849 patch 403 后停止。其他按需源未发现实际触发，不另扫历史发布库。 |

## 追加十四项作者证据

精确 v1 提交确认均为同一历史公告批次；最早北京时间 03-04 09:00，DOI `registered` 为同日登记上界，不当成实际公告时分。下面十四项证据均入日报，未在 Wegener 前序回执中签过，也没有追加 Books。

| v1 | UTC 提交 → 03-04 UTC DOI 登记（未注明提交日期者为 03-03） | 版本/家族边界 |
| --- | --- | --- |
| [DDO](https://arxiv.org/abs/2503.01103v1) | 02:06:22 → [05:13:50Z](https://api.datacite.org/dois/10.48550/arxiv.2503.01103) | [作者仓库](https://github.com/NVlabs/DDO)归同家族；以 v1 为准，不倒填后版 ImageNet 512×512 结果 |
| [CacheQuant](https://arxiv.org/abs/2503.01323v1) | 09:04:51 → [05:19:56Z](https://api.datacite.org/dois/10.48550/arxiv.2503.01323) | [作者仓库](https://github.com/BienLuky/CacheQuant)与正文同家族；不把权重/代码提交当发布 |
| [WeightedKV](https://arxiv.org/abs/2503.01330v1) | 09:12:34 → [05:20:08Z](https://api.datacite.org/dois/10.48550/arxiv.2503.01330) | 方法与比较对象 CaM 不归同家族；仅采用 v1 长文本证据 |
| [AdaptVis](https://arxiv.org/abs/2503.01773v1) | 17:57:03 → [05:31:59Z](https://api.datacite.org/dois/10.48550/arxiv.2503.01773) | v2 提交 `03-04T18:01:19Z`，不可能在本北京时间日公告 |
| [Visual-RFT](https://arxiv.org/abs/2503.01785v1) | 18:16:32 → [05:32:19Z](https://api.datacite.org/dois/10.48550/arxiv.2503.01785) | [作者发布日志](https://github.com/Liuziyu77/Visual-RFT#-news)把本篇、训练数据、代码同列 03-04；先建库不是公开。本家族不并入后续 Visual-ARFT |
| [DiffRhythm](https://arxiv.org/abs/2503.01183v1) | 05:15:34 → [05:16:01Z](https://api.datacite.org/dois/10.48550/arxiv.2503.01183) | 由相关音频生成机制触发定点核，不扩搜 eess.AS 日榜。[作者发布日志](https://github.com/ASLP-lab/DiffRhythm#news-and-updates)区分当日论文及 demo 和后来全曲权重；v1 摘要不能覆盖后者公告事实 |
| [ST-BoN](https://arxiv.org/abs/2503.01422v1) | 11:21:01 → [05:22:36Z](https://api.datacite.org/dois/10.48550/arxiv.2503.01422) | 论文独立于 Self-Calibration：本篇用在线隐状态并提前截断分支，不是离线蒸馏 |
| [DOVE](https://arxiv.org/abs/2503.01622v1) | 14:55:41 → [05:27:56Z](https://api.datacite.org/dois/10.48550/arxiv.2503.01622) | 候选来自 v1 的联合扰动协议；[作者项目](https://slab-nlp.github.io/DOVE/)与后续数据发包不另计 |
| [PreSelect](https://arxiv.org/abs/2503.00808v1) | 03-02 09:21:28 → [05:05:48Z](https://api.datacite.org/dois/10.48550/arxiv.2503.00808) | v2 提交 `03-04T06:15:27Z`，按日程最早北京 03-05；当日限定 v1 |
| [SampleMix](https://arxiv.org/abs/2503.01506v1) | 13:22:11 → [05:24:50Z](https://api.datacite.org/dois/10.48550/arxiv.2503.01506) | §4.1/Fig.4 与摘要相反处，以正文限定为“达标步数更少”，不借没有比较的算力 |
| [LADDER](https://arxiv.org/abs/2503.00735v1) | 03-02 05:16:43 → [05:03:50Z](https://api.datacite.org/dois/10.48550/arxiv.2503.00735) | v1 可读摘要/索引比分不完全一致，报告只采主文 3B 匹配超参对照及 TTRL 协议 |
| [Phantom](https://arxiv.org/abs/2503.00779v1) | 03-02 08:06:55 → [05:05:00Z](https://api.datacite.org/dois/10.48550/arxiv.2503.00779) | [作者项目](https://phantom-human-videos.github.io/)可见后续会稿，不倒灌；仅 v1 的 RGBD、受测机器人和失败边界 |
| [U-NIAH](https://arxiv.org/abs/2503.00353v1) | 03-01 05:05:24 → [04:53:27Z](https://api.datacite.org/dois/10.48550/arxiv.2503.00353) | v1 合成语料噪声和排序只作特定对照，不凭后续代码提交或榜单收录重计 |
| [Safety Tax](https://arxiv.org/abs/2503.00555v1) | 03-01 16:42:01 → [04:58:53Z](https://api.datacite.org/dois/10.48550/arxiv.2503.00555) | v2 远晚于本窗；只采用 v1 防守验证，不取攻击复现 |

## 外部原件缺口

- 需外部原件：ToolDial / [All Roads](https://arxiv.org/abs/2503.01067v1) 需要带早期可见日期的作者固定稿或论坛记录。All Roads 理论差额是 exact optima 的联接有附加策略/奖励可实现条件；arXiv 版本不能解决更早稿归属。论坛验证后停，不重复请求。
- [DCWM](https://arxiv.org/abs/2503.00653v1) v1 自标 ICLR 2025，同一[会议稿 PDF](https://openreview.net/pdf?id=lfRYzd8ady)可读，共有码本与 decision-time planning 主张；[作者项目](https://aidanscannell.com/dcmpc/)未给早期可见时刻，论坛需要验证。等带历史可见日期的同稿或修订链，不把会期或搜索引擎时间当首次公开。
- [Context-Enhanced Learning](https://arxiv.org/abs/2503.01821v1) 提交 `03-03T18:46:45Z`，[DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2503.01821) `03-04T05:33:17Z`，确认 arXiv 入窗。然而[作者 New Paper 博文](https://ultimatejupiter.github.io/post/cel-release/)标 Mar 3、无时区，内嵌串却标 Mar 5；另有[后续项目页](https://ultimatejupiter.github.io/blog/context-enhanced-learning/)谈 ICML 结果，不倒填。等带时区的原始发布记录或固定稿判“训练时辅助文本不承担直接 loss”的同核心材料何时首次公开；不采用样本复杂度、隐私或版权结论。
- [Seed LLaVA-Critic](https://seed.bytedance.com/en/public_papers/llava-critic-learning-to-evaluate-multimodal-models)机构卡 03-04 日级成立，卡片可见核心已有 [2024 v1](https://arxiv.org/abs/2410.02712v1)。仅缺能绑定当日重大增量的固定正文；动态 PDF 链和 arXiv v2 提交都不构成该证据，旧 v1 不重计。
- [ReKV](#完整-cs-原榜具名对照)只在取得可绑定 ICLR 早期公开日期的同核心版本，或能证明北京 03-04 有实质差分时重开；[Online DPO](#完整-cs-原榜具名对照)只在取得会期实际公开版本（而非排期／会刊日期），或可证明该窗实质差分时重开。两项限定入口和证据见下表。
- 上述七项仅作外部终态保留，不用作候选、Books 或覆盖正证；原件未变化，不重复现有验证入口。来源层面的历史片段和 #2849 另见[来源停止点](#来源停止点)，不扩大为全源零命中。
- [EAGLE 初代旧篇 v3](https://arxiv.org/abs/2401.15077v3) 提交 `2025-03-04T13:58:39Z`，最早北京 03-05，排除且不合并 EAGLE-3。此前未锁定的 Scaling Laws v3 日期已经由完整 CS 原榜 [1324] 恢复，移到下方具名差分审阅，不再列为日期缺口。

## 下一步独立复核

[主协调的整日独立终验](INDEPENDENT.md#整日独立终验通过)已回读日报和外部保留项。此前十四项证据及 Books 处置经[独立回执](INDEPENDENT.md)复核，正文已同步 EDC、Phantom。终验继承以下三组实证：

1. **具名证据**：Zeno 已核下方 11 项；主协调已签 FlashMask v2 补证及「仅报告」，并[签收](INDEPENDENT.md#日级前置闭合检查) DR-RLHF 和 Scaling Laws v3 的文字收窄。保 Comet、s1 排除和 ReKV、Online DPO 隔离；不复读 1,909 行。
2. **日期及范围**：[日级前置回执](INDEPENDENT.md#日级前置闭合检查)已核 43/43 身份窗口，按四组和 12 分类的有界查找及具名项停，不代表完整宽榜。机构方面含 OpenAI 夹档、Anthropic Research／News／Engineering 实取切片、Seed 历史分页、Google 当日公告和逐源受限范围；混元未访问，不作零命中判断。
3. **Books**：独立已认 CoSMoEs 已有覆盖及 RSQ、PSA、ToolRet 仅报告；前七处和[本轮追加七处](INDEPENDENT.md#本轮七处追加-books-写后复核通过)均已独立 POST，详 [实际落点](BOOKS_HANDOFF.md#开放-books-状态)。14 处实稿签收与整日回执分列。

没有新的具名证据则不继续发现候选。

### 代表排除对照

| 判定范围 | 代表材料与理由 | 当前复核边界 |
| --- | --- | --- |
| 贡献不改变本项目的长期判断 | Difix3D+ 的回填服务静态重建；LiteGS 的执行增量在专用静态 splatting；Word Form Matters 有输入干预，但特定头专门性的证据仍为图样关联，不能推出通用分词或注意力设计结论。 | 首批三项经独立校准；Word Form Matters 的机制排除后经[主协调独立复核](INDEPENDENT.md#日级前置闭合检查)。 |
| 已存在核心或仅有整理的替换 | Phi-4-Mini 有早期同核心 PDF；cs.LG [358] 只定位引言与流程说明差异，[425] 未见主要机制变动，[503] 代码链接及文字整理未改变原负结果。 | Wegener 已抽检上述代表，不外推未查替换。初代 EAGLE v3 则是作者按日程排除，非 EAGLE-3 的重复。 |
| 发布可见但不是本窗技术候选 | JAX 0.5.2 包为北京 03-05，且只是 TPU 监控补丁；CogView4 官方 03-04 开放权重/适配，证据不足以立 V4 可迁移机制或对照；Anthropic Series E 为北京 03-04 01:00，融资无技术机制。 | JAX、CogView4 和融资均已独立复核；两条当窗已见发布不算零命中。 |

ToolDial、All Roads、DCWM、Context-Enhanced Learning、Seed LLaVA-Critic 的当日重大正文及 ReKV、Online DPO 的早期原件，均属外部原件缺口，不计作贡献排除。Word Form 与 CogView4 由[日级前置检查](INDEPENDENT.md#日级前置闭合检查)加签；整日终验未把分层抽检当成宽榜逐项审阅。

## Google CFA 日期与家族核验

- [Google 原公告](https://research.google/blog/discovering-new-words-with-confidential-federated-analytics/)的可见日期与[官方月档](https://research.google/blog/2025/03/)均为 2025-03-04；原 HTML 没有给出相冲突的发布时刻。按报告合同 §3 采用官方日级日期，不从无时区推定跨日。
- 同一 [03-04 cs.LG 榜](https://web.archive.org/web/20250304091357/http://arxiv.org/list/cs.LG/new)的 Replacement [552] 链接 [2404.10764v2](https://arxiv.org/html/2404.10764v2)。与 [v1](https://arxiv.org/html/2404.10764v1)定点比对：v1 已有受限发钥、访问次数与 DP 重放边界；v2 加入公开日志及纳入证明，公告明确设备上传前实际检查。它们归一个家族；[438] 链接的 [2410.08892v2 §4](https://arxiv.org/html/2410.08892v2#S4)的策略/发钥链在 [v1 §4](https://arxiv.org/html/2410.08892v1#S4)已有，不为这一论点另计。
- [2024 Gboard 说明](https://research.google/blog/improving-gboard-language-models-via-private-federated-analytics/)已披露 TEE 试验，[2025-01 Parfait](https://research.google/blog/parfait-enabling-private-ai-with-research-tools/)也已披露验证服务端版本与存储密钥，不作本窗首发。Ch72 已写 attested binary/config 发钥及抗回滚 DP 状态，这次只提生产系统把公开纳入证明变成上传前置条件；证明不认证代码行为，也不是多方审计。[Ch72 实际单段](BOOKS_HANDOFF.md#ch72-google-cfa-独立-post-通过)已通过独立 POST，不代整日。

## 完整 CS 原榜具名对照

[完整 CS 官方原榜](https://web.archive.org/web/20250304054249id_/https://arxiv.org/list/cs/new)原 HTML 5704125 bytes，SHA-256 `a7bfb0d0b8a60349b0a3c9a34204144e94b2ed05770d0365d99e49592dc61083`，榜头 Tuesday, 4 March 2025；New 979、Cross 103、Replacement 827。只抽取下方具名行，不把 1909 行当作待逐项审阅或已审。CFA 唯一 Replacement [1205] 明确链接 `2404.10764v2`，与 cs.LG [552] 为同一公告。

本次从同校验和的原 HTML 按 `itemNNN` 回读：五个 New 用 `/abs/` 的家族 ID 与精确 v1 对照；五个 Replacement、另行重开 [1324] 和已签 [1205] 的版本均取各行 `View HTML` 所链的带版本 URL，不把无版本的 Abstract/PDF 链接当作历史版本证据。

| 原榜与精确版本 | 作者处置 | 根据与反侧 |
| --- | --- | --- |
| New [113] [CoSMoEs v1](https://arxiv.org/html/2503.00245v1) | 收，6，标准审阅 | BlES 给 routing 更换加训练成本；Table 4 需保普通 MoE 更快、服务器非端侧、低秩同时改拓扑 |
| New [510] [MorphKV v1](https://arxiv.org/html/2503.00979v1) | 收，6，标准审阅，只报告 | 对比固定长输出 KV 与长输入主张，Qwen 反退且头组织/保留长度非同口径 |
| New [273] [ReKV v1](https://arxiv.org/html/2503.00540v1) | 首公开保留，不入表 | 可读 [ICLR 稿](https://openreview.net/pdf?id=8g9fs6mdEG)有相同的视频编码/按问题回读核心；[官方发现入口](https://openreview.net/search?content=authors&group=all&sort=cdate%3Adesc&source=forum&term=~Fangxun_Shu1)索引作者 ICLR poster 为 01-22，但还不能绑定那天的公开版本与技术正文。[精确论坛](https://openreview.net/forum?id=8g9fs6mdEG)此次返回验证；不绕过。只等带确切日期的早期版本或当日实质 diff，不以日期化的索引取代原稿 |
| New [139] [Online DPO v1](https://arxiv.org/html/2503.00295v1) | 首公开保留，不入表 | [AAAI 官方海报排期](https://aaai.org/wp-content/uploads/2025/02/AIA-Poster-Schedule.pdf#page=2)把同作者同题列在 02-28，[大会分发页](https://underline.io/lecture/112636-robust-multi-objective-preference-alignment-with-online-dpo)同日同 DOI，但所链[论文正文](https://ojs.aaai.org/index.php/AAAI/article/download/34942/37097)的会刊线上出版为 04-11，不证 02-28 的海报何时公开。v1 Alg.1/Fig.5 具条件策略与 steerability 差额，不因日期未决判无贡献；等当时海报/正文或可核的当日实质增量 |
| New [272] [DR-RLHF v1](https://arxiv.org/pdf/2503.00539v1) | 收，6；标准证据经独立核验，Books 差额定点加深 | 奖励拟合在比较对分布、策略优化在 prompt 分布上分别设 TV 邻域；不共享集合或权重。实测加权 PPO 非理论 NPG；平均改善与 Chat Hard 反侧出自奖励模型表 |
| Replacement [1807] [Comet v2](https://arxiv.org/html/2502.19811v2) | 排除本窗实质修订 | 两版结构化抽取的 122 个正文标题、段、表行与图题在参考文献前相同；不同 HTML 哈希不等实验变化。Ch36 已采用 [v1](https://arxiv.org/html/2502.19811v1) 前向的两侧切分轴，不重计 |
| Replacement [1693] [s1 v3](https://arxiv.org/html/2501.19393v3) | 排除本窗实质修订 | 对 [v2](https://arxiv.org/html/2501.19393v2) 的旧预算强制主张无实质改判；v3 补 Appendix A、Table 5、QwQ 基线修正及 AIME25，s1.1 用同题换 R1 traces 与模型已在[作者发布记录](https://github.com/simplescaling/s1)标 02 月，非本日首次；表的新比较不支持普遍 Wait 收益，原 v2 已保饱和/重复反侧 |
| Replacement [1425] [FlashMask v2](https://arxiv.org/html/2410.01359v2) | **改判：收本窗重要修订，不重新评分** | 原排除只比了主文漏掉附录。[v1](https://arxiv.org/html/2410.01359v1) 已有列式稀疏 mask 与块跳算；[v2 Appendix B](https://arxiv.org/html/2410.01359v2#A2) / [精确 PDF](https://arxiv.org/pdf/2410.01359v2#page=19) 新增 Tables 10–14 的推理 forward 对照。A100-SXM 80GB、BF16、batch 1、FlashInfer 0.1.6、子文档 64 对齐；128K causal document FlashMask 较快，128K 双向 document 在 `R/C=32` 时 FlashInfer 较快。[补证和「仅报告」已独立通过](INDEPENDENT.md#共享章节三处窄写前及-flashmask-v2-回读)，Ch49 已有逻辑 mask 与物理分块分责；[ICLR 同附录](https://proceedings.iclr.cc/paper_files/paper/2025/file/44c624d8f4e802453ad12593b2aa8e38-Paper-Conference.pdf#page=19) 无可证明窗前公开日，验证入口不重试，有带日同内容原件才重开归属 |
| Replacement [1560] [TokenSelect v2](https://arxiv.org/html/2411.02886v2) | 收实质修订，不重新评分 | v1 已有索引缓存/分块 attention；v2 App.D Table 6 新增长度扫描、MInference/vLLM 对照和 OOM 界，改变何时有 prefill 收益的证据 |
| Replacement [1568] [RefreshKV v2](https://arxiv.org/html/2411.05787v2) | 收实质修订，不重新评分 | v1 Recycled Attention 已保全历史与动态 stride；v2 Tables 2–4 把长输出失败与“从全历史选子集、让当前步读全历史”各自作用拆开 |
| Replacement [1324] [Scaling Laws v3](https://arxiv.org/html/2408.00724v3) | 恢复确切日期并收实质修订，不重新评分 | 与 [v2](https://arxiv.org/html/2408.00724v2) 对读，v3 Fig.8/§4.3 只比较 MATH 1–2 vs 3–5 级上的 Rebase 与加权多数投票采样，按 Llemma 尺寸分开；没有 MCTS |

ReKV 另定点核到 [ICLR 官方卷页](https://proceedings.iclr.cc/paper_files/paper/2025/hash/67a9b444cbcd647572c88194619f72d5-Abstract-Conference.html)及[作者仓库](https://github.com/Becomebright/ReKV)，均印证家族核心，未标早期正文公开时刻。[GitHub 仓库元数据](https://api.github.com/repos/Becomebright/ReKV)仅给创建 `2025-02-25T16:12:00Z`，不证明当时已公开、也不证明含核心文件；原件缺口仍在，不对论坛验证页重复请求。

本批仅处理用户指定十项和早先一个具体日期缺口，经 [Zeno 独立回执](INDEPENDENT.md#feynman-新具名批次独立回执) 和作者改判后，7 项入表、2 项排除、2 项隔离。两首公开缺口不参与覆盖、评分或 Books，无新原件不重复访问。FlashMask 作者补证及两处证据收窄均已有回执；不因此签整日。
