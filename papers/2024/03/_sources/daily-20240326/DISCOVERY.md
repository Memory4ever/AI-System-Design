# 2024-03-26 Daily：03-25 北京时间发现与准入

- 本窗 2024-03-25 Asia/Shanghai，即 UTC `[2024-03-24T16:00:00, 2024-03-25T16:00:00)`。本次在 2026-12-03 09:23–09:44（+08:00）重建。只查本窗和必要的边界，不用历史 Weekly 倒推、Catchup 或暂停来源。
- 首批独立准入抽查：PruMerge 的局部取舍、in-context exploration 的可利用状态反证、Spotlighting 的防御信号与实测边界；反例是 BDD 应用和 ECHO 非 ML 分布式。其余按“约束 → 增量 → 选择”在同一有界主题集筛；未用评分反推候选。

## arXiv 公开日期和主题边界

从 [Mon 25 Mar 24 官方 CS 列表原件](https://web.archive.org/web/20240326000324id_/https://arxiv.org/list/cs/new)解析三组全分页的 `397 / 42 / 237`（New/Cross/Replacements），原始 HTML SHA-256 `5cf1078f7acabc62b5b8ce00384aa35b140c2d3e9020ce27f618128e81d0000a`。下一份 [Tue 26 Mar 24 公榜](https://web.archive.org/web/20240326053350id_/https://arxiv.org/list/cs/new)另有组标，不用其新稿补本日。历史捕获是独立于公告的后验核对；捕获时间 03-26T00:03:24Z 不改动组标或公开日期。

按 [arXiv 历史公告与发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周日 20:00 EDT 的常规发布对应北京周一 08:00，周一晚的下一边界为北京周二 08:00。官方榜标签和精确 v1 摘要、登记正控联合使用；标签归属不从提交日直接推。DataCite 客户 ID 均检查为 `arxiv.content`、状态 `findable`，只取原件的 `registered`：

| 登记正／负控 | UTC 登记原字段 | 同一榜单的归属 |
| --- | --- | --- |
| [2403.14720](https://api.datacite.org/dois/10.48550/arxiv.2403.14720) | 2024-03-25T01:53:29.000Z | Mon 25 New，提交早于常规最早界不等早公开 |
| [2403.14919](https://api.datacite.org/dois/10.48550/arxiv.2403.14919) | 2024-03-25T01:58:01.000Z | 同上 |
| [2403.15195](https://api.datacite.org/dois/10.48550/arxiv.2403.15195) | 2024-03-25T02:04:41.000Z | 同上 |
| [2403.15246](https://api.datacite.org/dois/10.48550/arxiv.2403.15246) | 2024-03-25T02:05:53.000Z | 同上 |
| [2403.15371](https://api.datacite.org/dois/10.48550/arxiv.2403.15371) | 2024-03-25T02:08:49.000Z | 同上 |
| [2403.15377](https://api.datacite.org/dois/10.48550/arxiv.2403.15377) | 2024-03-25T02:08:57.000Z | 同上 |
| [2403.15388](https://api.datacite.org/dois/10.48550/arxiv.2403.15388) | 2024-03-25T02:09:12.000Z | 同上；`v1` 提交 03-22T17:59:52Z，03-25T17:59:55Z 是 v2 提交 |
| [2403.15391](https://api.datacite.org/dois/10.48550/arxiv.2403.15391) | 2024-03-26T03:44:26.000Z | Tue 26 New，作边界负控，不作本日材料 |

按 `cs.CL/LG/AI` 查看 language model / LLM / foundation, attention / Transformer / token / context, pretraining / tuning / data / learning / optimization、reasoning / robustness / evaluation；按 `cs.DC/AR/PL/OS/PF` 补充 inference / serverless / batching / data movement / kernel / compiler / quantization / GPU；按 `cs.CV/RO` 查 multimodal / audio / video / generation / diffusion / vision-language / 3D / state / manipulation；按 `cs.IR/MA` 查 instruction following / retrieval / tool / collaboration / planning。对标题还定点复验 `policy, control, memory, adapt, efficient, scalable, softmax, logit, stream` 的语义变体，未把匹配当贡献；同一 arXiv ID 合并一次。New 和 Cross 到三组原件终点；Replacement 只检查具体系统相关、版本、纠错或安全信号；当前摘要页仅用身份、勘误/撤回检查和版本历，并不以当前摘要替代当时精确正文。

### 代表性排除、范围与安全约束

| 原始线索 | 对处置有用的事实 |
| --- | --- |
| [2403.14965 BDD](https://arxiv.org/abs/2403.14965)、[2403.15112 LLM text clustering](https://arxiv.org/abs/2403.15112)、[2403.15185 Haskell case study](https://arxiv.org/abs/2403.15185) | 已有模型/提示或 embedding 被换到具体工作流；测试置于场景，未见改变模型训练、生成机制、验证可信度或供应接口的新增。 |
| [2403.15191 ECHO](https://arxiv.org/abs/2403.15191)、[2403.14792 CASPER](https://arxiv.org/abs/2403.14792) | TEE 账本与碳感知 web services；不是模型并行或模型服务特有约束，不靠 cs.DC/PF 标签纳入。 |
| [2403.14735 Time Series Foundation Models](https://arxiv.org/abs/2403.14735)、[2403.14683 Continual Superalignment](https://arxiv.org/abs/2403.14683) | 前者主要为领域教程和现有路线归纳；后者两个例子说明价值会变，但未验证一条新的对齐更新合同。 |
| [2403.14666 SyllabusQA](https://arxiv.org/abs/2403.14666)、[2403.14888 AutoRE](https://arxiv.org/abs/2403.14888)、[2403.15273 Event Temporal RE](https://arxiv.org/abs/2403.15273) | 教纲/关系抽取检验特定任务质量，没有原文支撑可迁移的检索控制或失败边界；与 FollowIR 控制变量只改真实相关条件不同。 |
| [2403.14783 Multi-Agent VQA](https://arxiv.org/abs/2403.14783)、[2403.15137 CACA](https://arxiv.org/abs/2403.15137)、[2403.15105 Influencer selection](https://arxiv.org/abs/2403.15105) | 以既有特长工具组合、概念性开架构/demo 或具体业务应用；没有将协作的状态/授权、反证或费用条件识别到足以成为本项目新机制的程度。 |
| [2403.15341 Collaborative AI Teaming](https://arxiv.org/abs/2403.15341)、[2403.14796 Planning While the Clock Ticks](https://arxiv.org/abs/2403.14796)、[2403.15180 Self-Improvement for Neural Combinatorial Optimization](https://arxiv.org/abs/2403.15180) | 传统 goal-conditioned policy 的对手目标估计、显式时间规划器及组合优化任务各有方法，但没有共享面向 LLM/表示/多模态的证据接口；不因 agent/planning 名称泛化。 |
| [2403.14716 gradient coding](https://arxiv.org/abs/2403.14716)、[2403.14853 iSpLib](https://arxiv.org/abs/2403.14853)、[2403.15173 LSK3DNet](https://arxiv.org/abs/2403.15173) | 分别是特定编码/联邦式并行背景、GNN 稀疏操作 autotuning 和 3D perception；抽查看到任务与并行设定与本项目的大模型执行需求不同，不推测 LLM kernel 兼容。 |
| [2403.14685 Cyclical Log Annealing](https://arxiv.org/abs/2403.14685)、[2403.14999 Quantized DNNs](https://arxiv.org/abs/2403.14999) | CIFAR 小范围 schedule 比较未识别相对余弦的发生边界；量化线索在读原摘要后仅依其题目可读贡献判定，非本日 LLM 量化执行证据。 |
| [2403.14679 TPC](https://arxiv.org/html/2403.14679v1)、[2403.14684 FOCIL](https://arxiv.org/html/2403.14684v1)、[2403.14729 ATO](https://arxiv.org/html/2403.14729v1) | 准入复核后从早稿移出。TPC §IV–V 改图像新类分类 head 的梯度与 replay，FOCIL §3–4 在已知任务下冻结随机稀疏连接、无需样本回放，但没有验证模型共享表征或大模型持续预训；ATO §3/5/附录是目标网与组掩码控制器交替训练的视觉分类证据，没建立主线模型可导出图、训练流或执行增量。 |
| [2403.14800 Deep Active Learning](https://arxiv.org/html/2403.14800v1)、[2403.15045 DP-Dueling](https://arxiv.org/html/2403.15045v1)、[2403.15301 Learned Policy Basis](https://arxiv.org/html/2403.15301v1) | 准入复核保留负证据但不误收：前项在普通图像监督标注预算比较熵/随机等挑样，未挂到基础模型数据流水线；中项是预设 utility 偏好矩阵的差分隐私排序反馈，未作用于模型后训练反馈链；后项在显式有限 automaton、确定 exit 特征与训练过的子策略覆盖下可做全局策略组合，仍非从观测/语言取得可核状态或供模型选择工具的新接口。 |
| [2403.14932 Attention-Driven Reasoning](https://arxiv.org/html/2403.14932v1) | v1 §§3–5/Figs.1–3/Table 1 局部读注意力变化及 dropout 训练；对照主要是 category 独有解题分布，训练也有新结构化信息。实际尚未识别更改 attention 分配本身在固定任务与训练下能分离的机制，不把图上非语义 token 或通用推理提高的宣传当新结论。 |
| [2403.14727 Protected group bias](https://arxiv.org/abs/2403.14727)、[2403.14988 Risk and Response](https://arxiv.org/abs/2403.14988) | 安全/偏差信号查其评价口径，不复刻测试内容。前者实测单个公开 LLM 的提示/人工评估，报告经验效应而没有改动可独立使用的评估变量；后者的风险类型盘点不作控制面保证。这些与同一情境按人群保留相异标注的 SilverSpoon 不等。 |
| 视觉攻击相关发现：`2403.14774`、`2403.14778`；旧榜安全信号 `2203.05222`、`2311.00117`、`2401.11170` | 只核身份和研究角色；操作性利用、目标适配与绕过不可采用，不传播原件中的实施细节，也不把未审攻击路线当排除防御证据。Spotlighting 和 ECSO 可分出有用的高层防御/评价层。 |
| `2403.15076`、`2403.15267`、`2403.14997` 等 | AI for Science 的具体生物/物理求解不进入宽主题；带暴力攻击指向的操作研究亦不进入，未采用可实施材料。 |

### 版本决定和不移动归属

- 重要修订优先 exact HTML：`2402.15220v2` 增系统 Fig.5，`2310.15929v2` 增所述局部算子及零样本评价，`2403.08763v2` 对照其 [03-15 收录](../../15/README.md)核 v2 的回热时长，`2312.12379v4` 对比 v3/v4 Table 1 的人口分组与受测输出协议变更，`2403.09572v2` 实际新增的是 §3.2/Fig.2 的判别/生成对照，主防御和良性任务表不重新算作新增。Replacement 组不是再次首发，也不计重复分数。
- `2304.14178v2`、`2312.14125v3`、`2403.12373v3` 新旧 exact HTML 正文归一段落对齐（忽略页眉、格式和参考列表），核心机制与评价未变；`2403.09919v2` 只见相关研究/致谢变化，回指 [原记录](../../19/README.md)，未见新增 decoder 或系统证据；`2403.14520v2` 精确正文差仅在导论措辞，未改设备、对照或机制，保留 [原记录](../../23/README.md)。`2403.11905v2` 主段可见差额在措辞和相关工作链接，未改变受测行为或授权模型，不将网页评价指南扩成通用 agent 可靠性。
- MM1 [v3 PDF](https://arxiv.org/pdf/2403.09611v3?download=1) 用原站精确版取到 `18782810` bytes / 完整 EOF / 41 页 / SHA-256 `19d5173e6a9200d9f923b65612183230c5d8f990f72d28d542cdd6eaee9f0f51`；与 [精确 v2](https://arxiv.org/pdf/2403.09611v2) 对照的文本差只在作者、贡献致谢和页眉，模型规格和主实验不变，不把 [03-21 当时 v2 的规格校正](../../21/README.md)再收。
- CVPR/会议正式版、作者 repo 以及后续 v2+ 可能补材料，不替换历史 v1。PruMerge 的后续项目页不作更早独立全文。InternVideo2 [03-28 确切仓版本](https://raw.githubusercontent.com/OpenGVLab/InternVideo/bc303083a4c1abc0eb2e4001161aa931cec73113/InternVideo2/README.md)称日期为 03-22，但短句与全文都只链同一 arXiv，03-22T17:57:42Z 是该 v1 的提交，03-25 New 与 DataCite 支持公开；未发现该 repo 发布本身或另一个更早正文。
- [LATTE3D v1](https://arxiv.org/html/2403.15385v1)技术目的是两阶段摊销，不宜仅按榜单入本日。[NVIDIA 03-21 官方 Blog](https://blogs.nvidia.com/blog/latte-3d-generative-ai-research/)的 published_time 为 03-21T13:00:51Z，但页面后改；真正决定早公开的是 [03-22T09:20:33Z 作者项目捕获](https://web.archive.org/web/20240322092033id_/https://research.nvidia.com/labs/toronto-ai/LATTE3D/)（gzip 原件 SHA-256 `94feca44a86d9773c536286ed937fa7af54144828a974c347b70d9ae7e615651`），已含原摘要、先共同训练几何/纹理再冻结几何的分工、SDS/3D 先验与 ATT3D 对照。不是只有产品短文；原项目底稿首公开精确日期仍由归属日处置，不把 arXiv v1 算再次首发。
- `2309.04669v3`（LaVIT）精读受影响 §3–4 与 v2 对照：选择→补合→量化→AR 与独立像素解码本来已存在；Table 1–4 的实验结构和对照人群不变，文本解释及引用重整不再入。 `2311.02945v3`（PhoGPT）改 4B 的方言问答词表、对照与描述的披露，主要受测仍是既定越南语 truthfulness 应用基准；不视修订为新的预训方法或更稳跨语言对照。

## 机构来源

| 来源 | 本日实际入口、近邻与停止点 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml)实际过滤所有 2024 年 3 月，03-25 `00:00:00 GMT` 指向 [Sora first impressions](https://openai.com/index/sora-first-impressions/)；作者说明样例由艺术家编辑，无法分离模型和后期，不是 [原 02-15 模型技术说明](https://openai.com/index/video-generation-models-as-world-simulators/) 的新实验。前邻 03-21 JetBrains 与后邻 03-28 Zelma、03-29 Synthetic Voices 不挪入。 |
| Anthropic | [Research](https://www.anthropic.com/research)与 [News alignment](https://www.anthropic.com/news?subjects=alignment)在 Claude/Agent/eval/interpretability 限日，回读 [Claude 3](https://www.anthropic.com/news/claude-3-family) 03-04 和 [Claude 3 Haiku](https://www.anthropic.com/news/claude-3-haiku) 03-13，未有新技术稿命中，搜索不覆盖已下线历史。 |
| Google AI | [Google Research 日期月档](https://research.google/blog/2024/03/)回读 03-19 ScreenAI、03-20 到 03-28 AutoBNN；[DeepMind March 分组](https://deepmind.google/blog/?page=9)检查所在页分界，读 SIMA/TacticAI 近邻并查精确日；本窗无可定位新机制事件。 |
| Meta | [官方 Blog 历史页](https://ai.meta.com/blog/?page=8)近邻 [SceneScript](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/) 03-20、[OpenEQA](https://ai.meta.com/blog/openeqa-embodied-question-answering-robotics-ai-benchmark/) 04-11；当前卡片与日期检索没有本日新增。 |
| Qwen | [官方 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)读至 2024 年 2 月，定位 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) 02-04、[Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/) 03-28、32B 04-02 三相邻组；归属只限本日，不回填几日后新模型。 |
| DeepSeek | 现主页无可回溯至本窗的日期档；以 [DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL#2-release) 03-11/13/14 与 [DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math) 家族记录和本日作者域为界，未识别具名窗内机制；仍不代全历史。 |
| Kimi | [作者 Blog](https://platform.kimi.com/blog)的可见下界为 05-29，比本日晚；按 [作者仓](https://github.com/MoonshotAI) 长上下文、当日日期与早已报道的 200 万字线索补查。03-25 二手报道不是作者新正文，不用后来模型证明参数/模型机制。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)、[release notes](https://docs.z.ai/release-notes/new-released)的现目录外，用 [GLM-4 v1](https://arxiv.org/html/2406.12793v1)和 [开放作者仓](https://github.com/zai-org/GLM-4)明确较后家族；无本日具名原件，历史切片缺口单列。 |
| Seed | [Research](https://seed.bytedance.com/en/research)、[Public papers](https://seed.bytedance.com/en/public_papers)、[官方仓](https://github.com/ByteDance-Seed)；从公开 JSON binding 的已取原始响应按北京时间 03-25 过滤。论文 type=1 token 0/20/40 分别 19/18/10，末页 `has_more=false`、总 47/52；博客 type=2 token 0/20 为 2/0，结束，总 2/31（40 仍空）。该结果和总数的差不是已知“漏报篇数”，没有外推。 |
| ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)加日期/模型名，现 ERNIE 4.5 库/新版目录不跨回；报道瞄到的新版宣发不提供本日技术原文，保留历史源限制。 |
| MiMo | [XiaomiMiMo](https://github.com/XiaomiMiMo)和 [2505.07608](https://arxiv.org/abs/2505.07608)在 2025，不把“源当时不存在”外推为整个小米研究都没有。 |
| MiniMax | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)现存卡片下界分别 2025-10-27/2025-01-15，另查 [组织仓](https://github.com/MiniMax-AI)和 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)的已知历史发布及 03-25 精确题名，不能证明当日档案覆盖。 |
| 暂停 | SRC-TENCENT-HUNYUAN 与明确暂停的 OpenReview 条目/不可分等价不访问、不替补。 |

## 按需与表外

**llama.cpp：** 从 03-25 的端侧构建/兼容信号定点查 [官方 master 历史窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-24&until=2024-03-26)。API 的两个 repo owner 路径均为 HTTP 403；官方 HTML 的内嵌分支记录已同时含窗前与窗后，再将 `committedDate` 换 UTC 紧裁。本窗确有如下 8 个合入事件。只打开影响执行、正确性和接口的原 PR/commit；勿把上一窗口的讨论或翌日的变更当作本日部署事件。

| 事件（官方原件） | 本窗处置 |
| --- | --- |
| [#6272 a32b77c](https://github.com/ggml-org/llama.cpp/commit/a32b77c4b2c1808654d0b952f26c37d73d2e746b), 03-24T21:45:56Z | 安全/可靠性纠错：Windows 兼容内部路径的内存边界修复。仅采良性范围管理，不传播输入触发、复现或攻击步骤，不视为任意文件访问或平台安全保证；没有长期新机制，不入候选。 |
| [#6280 7733f0c](https://github.com/ggml-org/llama.cpp/commit/7733f0c76081b2a69b5f8b192db2db7c43629d58), 03-25T05:39:56Z | 已有量化 dot-kernel 的编译条件纳入 AVX512VNNI，不是新 dtype/精度保证；diff 只有条件扩展，与旧回退共存。没有可继承的负载/设备性能对照，不由 PR 体验报告夸大设计增量，关闭。 |
| [#6193 64e7b47](https://github.com/ggml-org/llama.cpp/commit/64e7b47c6986221f2ff5c57c89dfc018bb0e9e6d), 03-25T07:38:22Z | adds retrieval example；不是底层排位算法、索引一致性或服务接口保证，不以 demo 抬成核心检索贡献。 |
| [#6290 95ad616](https://github.com/ggml-org/llama.cpp/commit/95ad616cddda50273e955bfe192328acd9aa4896), 03-25T07:52:41Z | Windows SYCL 编译回归，不宣称修了量化和语义。 |
| [#6284 ad3a050](https://github.com/ggml-org/llama.cpp/commit/ad3a0505e3b6cd777259ee35e61d428357ffc565), 03-25T08:42:17Z | 消费请求字段行为真变化，虽题名 clean up，详见日报 §4。 |
| [#6269 ae1f211](https://github.com/ggml-org/llama.cpp/commit/ae1f211ce2138448b47ebb148e25c58406845278), 03-25T12:50:23Z | CUDA 多文件重构，核 Make/CMake 与代码分离。单独的后续 F16 修复需留痕，但分文件、编译选择不作新训练/推理内核。 |
| [#6298 2f34b86](https://github.com/ggml-org/llama.cpp/commit/2f34b865b62b1d2b5eb8a27885e4de220deeacbd), 03-25T14:43:22Z | 修 CUDA_F16 build，未将编译能过外推到数值、性能或硬件正确。 |
| [#6266 43139cc](https://github.com/ggml-org/llama.cpp/commit/43139cc528909c3de8c144ed174e09a1f7912a80), 03-25T15:22:27Z | flake pin 更新，不从依赖更新推出运行语义、性能或安全改进。 |

**Stability/其他定点：** [厂商官网 Mar 25](https://stability.ai/news-updates/introducing-stable-code-instruct-3b)页面 JSON-LD 与 HTML `itemprop=datePublished` 均写 `2024-03-25T19:07:00+0000`，即北京时间 03-26 03:07。该页所链 [Stable Code Technical Report](https://stability.ai/s/Stable_Code_TechReport_release.pdf)的当前 PDF metadata `CreationDate=D:20240325162104Z` 只是文件制备字段，比本窗末端晚 21 分钟，不当公告。官网/技术 PDF 与 [模型仓提交原件](https://huggingface.co/api/models/stabilityai/stable-code-instruct-3b/commits/main)分离：初始提交 03-06T17:46:21Z、Model Upload 03-19T20:31:49Z、[带评估卡](https://huggingface.co/stabilityai/stable-code-instruct-3b/raw/471f1494837ade28f4a6b00ba986b6e71f59d3bb/README.md) 03-23T14:15:46Z；不挪这些更早事件。另由 [Amazon 03-25 文章](https://www.amazon.science/blog/updating-large-language-models-by-directly-editing-network-layers)反查确切链接；[MEND](https://arxiv.org/abs/2110.11309) 显式为旧技术并非本日新首次公开，不扩扫该机构。按诸机构域名、`after:2024-03-24 before:2024-03-27` 配 `model research / technical report / release / long context / LLM inference` 作一轮有界补检。由近窗结果查 [MLPerf 4.0](https://mlcommons.org/2024/03/mlperf-inference-v4/) 明确 03-27，未触发本日；未见另须查看的会议或协议发布，不扫描每周或未触发列表。
