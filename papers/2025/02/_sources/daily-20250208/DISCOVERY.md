# 2025-02-08 Daily：来源与筛选

窗口：北京时间 2025-02-07 自然日。检查：2026-12-02，UTC+08:00。只查每日来源与本日信号引出的精确原件，不使用历史 Weekly 或 Catchup 推断候选。跳过用户暂停的腾讯混元来源与指定 Google 材料家族；非混元腾讯和其他 Google 材料仍按相同标准判断。AI for Science 暂缓；安全材料仅用于评估或防护判断，不保留攻击复现细节。

## arXiv 日期与入口

- [CS Recent 原榜存档](https://web.archive.org/web/20250207072115id_/https://arxiv.org/list/cs/recent?show=2000&skip=0)：页头 `Fri, 7 Feb 2025`、446/446，序号 1–446，下一日期标题 `Thu, 6 Feb 2025` 停止。SHA-256 `30ffc6fd1ca4effd0e6b042152a19a9c7b036927d9614519cf0898749c584bf2`。446 是 New/Cross 原榜行数，不是 446 篇入选，也不代表覆盖了 Replacements。旧 ID 和跨类别重复不计作新稿。用清单 12 个分类的标签与主题截取，以论文 ID 归并。页头是正式公告日期，捕获时间只标存档；[适用公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)为美东前晚公告，对应北京时间当天早上。
- 本窗主题：`CL/LG/AI` 语言模型架构、表示、统计对照、数据与后训练、长上下文、推理/评估、Agent 工作流；`DC/AR/PL/OS/PF` LLM 训练通信、加速/低比特算子、推理缓存与调度；`CV/RO` 多模态表示和生成、几何、具身策略；`IR/MA` 检索对齐、多 Agent 预算。以 `attention, KV, transformer, language model, foundation, quantiz*, token, diffusion, instruction, scaling, retriev*, agent, robot, parallel, generat*, inference` 及同义题名定位，再在同日截段浏览主题相关标题作查漏；只给存在范围/贡献疑问的材料读完整题摘，不把榜单当成 446 个全文审阅任务。
- [cs.CL New 原榜存档](https://web.archive.org/web/20250207123318id_/https://arxiv.org/list/cs.CL/new)：明确 `Showing new listings for Friday, 7 February 2025`，121/121（49 New、15 Cross、57 Replacements）；序号 65–121 是 Replacements。SHA-256 `ed397ab261d1aae7799129f44e31db297264b2553ad7a6fcabed35a0ad189ded`。New/Cross 按 ID 与 CS 榜去重；替换列表按上述主题、可疑变化、纠错信号局部筛选，绝不以版本号推断机制变动。
- [CS New 捕获](https://web.archive.org/web/20250207004420id_/https://arxiv.org/list/cs/new)的页头为 **Thursday, 6 February**，不能拿 UTC 抓取路径补证明周五的 Replacements；`show=2000` 邻近捕获跳到 2025-11-02。CDX 对 `/list/cs/new`、`?show=2000`、`?show=1000` 及 `cs.CL/LG/AI/DC/CV/RO/new` 在 UTC `2025-02-07T01:00Z ～ 2025-02-09T00:59:59Z` 的一次精确查询只有 `cs.CL` 有本窗回放；没有取得其余分类的同日修订清单，不能用空 CDX 声称零修订。

## 机构切片：入口、线索与停止点

查询固定在 2025-02-07 日标记/Feb 7/2 月 7 日及清单指定术语；分页没有历史日切片时以命中原件、已知相邻官方发布和其日期为停止点。结果限定为这次检索，不保证旧动态目录可以完整回放。

| 来源 | 原始入口、邻近记录或实际命中 | 处置 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与日期检索：[2 月 7 日 Paris AI Action Summit](https://openai.com/global-affairs/openai-at-the-paris-ai-action-summit/)、[2 月 2 日 Deep Research](https://openai.com/index/introducing-deep-research/)、[2 月 25 日 System Card](https://openai.com/index/deep-research-system-card/) | 2 月 7 日帖是活动与已有治理承诺更新，预告未来卡片；没有当日新机制或卡片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与日期限定；[Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers) 是此前的公开研究。 | 无具名本日新事件。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) / [Google Research Publications](https://research.google/pubs/) 与日期限定；[Gemini 2.0 更动](https://blog.google/technology/google-deepmind/gemini-model-updates-february-2025/) 页面日标 2 月 5 日。 | 其他相关家族照常查；指定暂停的一个家族未打开或恢复。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) → [2 月 7 日四条主题公告](https://ai.meta.com/blog/machine-intelligence-research-new-models/) 及 [同期神经信号研究](https://ai.meta.com/blog/brain-ai-research-human-communication/)。 | Audiobox 有独立正文，见下。PARTNR 数据旧、BOUQuET 单独看 arXiv，WhatsApp 转写旧发布；语言合作征集和脑信号科学应用未当作本窗基础机制。 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/) 和日期检索；[Qwen2.5-Max 公告](https://qwenlm.github.io/blog/qwen2.5-max/) 是 1 月 28 日。 | 未见本日具名新机制。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/) → [R1 新闻](https://deepseek.com/en/news/deepseek-r1/) 与 [V3 公告](https://api-docs.deepseek.com/news/news1226/)；后者的 2 月 8 日是价格变更日，不是新的技术报告。 | 未见本日具名新机制。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)、[GitHub](https://github.com/MoonshotAI)、[Kimi-k1.5 作者材料](https://github.com/MoonshotAI/Kimi-k1.5)及日期检索。 | 未见本日 k1.5 模型/训练或 Agent 新事件。 |
| SRC-TENCENT-HUNYUAN | 用户暂停。 | 未访问、未恢复，不按零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[GLM-4](https://github.com/zai-org/GLM-4)、[发布说明](https://docs.z.ai/release-notes/new-released)与日期检索。对 `/zh/research` 和 `/research` 独立查 CDX，`2025-01-25～2025-02-15` 均返回 `[]`。 | 当前动态入口不提供同日历史，不用空记录保证覆盖；见报告外部保留项。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[GitHub](https://github.com/ByteDance-Seed)、[CTRL 条目](https://seed.bytedance.com/en/public_papers/teaching-language-models-to-critique-via-reinforcement-learning)。 | CTRL 按首次可证正文与 arXiv 合并，见下。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)与日期检索；[百度官方季度记录](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)把 4.5/X1 明确列为 3 月。 | 日近邻隐私政策不是模型研究；未见本日具名新机制。 |
| SRC-XIAOMI-MIMO | [官方站](https://mimo.xiaomi.com/)和 [MiMo](https://github.com/XiaomiMiMo/MiMo)首批 7B 发布链。 | 本窗早于该 MiMo 模型发布，未追当时其他小米产品。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[GitHub](https://github.com/MiniMax-AI)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)切片；[MiniMax-01 公告](https://www.minimax.io/news/minimax-01-series-2) 是 1 月 15 日。 | 未见本日具名新机制；现存 Agent 博客不是同日档。 |

## 当窗事件与重复家族

- `2502.03492` CTRL：CS Recent #382。Seed 条目日标 2025-02-05 与 [arXiv v1 提交日](https://arxiv.org/abs/2502.03492v1)同日，现有页面正文仅题摘，唯一 PDF 入口指向不锁版本的 `arxiv.org/pdf/2502.03492`；它还列后来 ICML，会后状态不能反证二月首次公开。作者仓库当前 [News](https://github.com/HKUNLP/critic-rl#-news)连到 [作者公告](https://x.com/_zhihuixie/status/1889576723425141079)；该链接的 snowflake 推得 2 月 12 日 UTC，仅作较晚宣传线索，不决定首次正文日。没有必要因重复摘要把已证 arXiv 首稿移到 Feb5。
- `2502.03492` 和 `2502.03490` 均是 2 月 5 日 UTC 提交而 2 月 7 日原榜公告，前一日的同一存档段未见这两个 ID；[CTRL DOI](https://api.datacite.org/dois/10.48550/arXiv.2502.03492)与 [Two Hop DOI](https://api.datacite.org/dois/10.48550/arXiv.2502.03490)注册字段分别为 `2025-02-07T02:43:14Z` 和 `2025-02-07T02:43:11Z`，仅对直接公告交叉核验，不把 DOI 注册时刻改成公开时刻。Llasa 的 [作者模型卡](https://huggingface.co/HKUSTAudio/Llasa-3B)也明确把论文更新列在 2 月 7 日，早存在模型资产不等于完整论证已公开。
- `2411.00081` PARTNR：当日 [FAIR 公告](https://ai.meta.com/blog/machine-intelligence-research-new-models/#meta-partnr-unlocking-human-robot-collaboration)不等于新论文。[作者数据提交链](https://huggingface.co/api/datasets/ai-habitat/partnr_episodes/commits/main)有 [2024-10-30 初始](https://huggingface.co/datasets/ai-habitat/partnr_episodes/commit/1c7efa4fb529d9c8b3aa6842612116e4f4745ed6)、[Nov12 加 HITL](https://huggingface.co/datasets/ai-habitat/partnr_episodes/commit/798a17b1b3388d30d15e8b644f11953c62942549)、[Dec18 验证训练集](https://huggingface.co/datasets/ai-habitat/partnr_episodes/commit/91c1770390a3544755819616bc17175096607b39)，Feb7 BJT 的 `bd84b42` 至 `94faba2` 为 README 数据说明/引用更正。公告所述规划和任务协作实验也已见 [2024 v1](https://arxiv.org/abs/2411.00081v1)；不拿它们做当日贡献。
- Audiobox Aesthetics：[Meta 独立发布日期页](https://ai.meta.com/research/publications/meta-audiobox-aesthetics-unified-automatic-quality-assessment-for-speech-music-and-sound/)直接下载 `475941290_1082969453602014_2080888948846738665_n.pdf`，17 页、SHA-256 `eb9edbf99855cb0e3f14fda83a9fd8756085d207a4c355e94dd8014f0fe55d54`；签名 CDN 地址会更新，保留恒定发布页。PDF 内“January 2025”和 2 月 6 日制作元数据不是公开日期；[Meta 2 月 7 日公告](https://ai.meta.com/blog/machine-intelligence-research-new-models/)同日介绍并开放。后来 [arXiv 2502.05139v1](https://arxiv.org/abs/2502.05139v1)的提交记录是 2 月 7 日 UTC，不拿来代替首稿审阅或判首公开。

## 代表性筛选与需复核信号

| 身份 | 判断 |
| --- | --- |
| 2502.03814；2502.03671 | 分别是多机器人中的 LLM 与推理方法综述，归纳而没有新的可验证设计条件。 |
| 2502.03948；2502.04095；2502.03916 | 教育资源拼合、领域助手、闭源仿真软件问答；有限领域任务结果未建立可迁移的新 RAG/执行/权限机制。 |
| 2502.03933；2502.03499 | 分别是物理与生物领域基础模型，AI for Science 暂缓；未查正文。 |
| 2502.04116；2502.04050；2502.03810 | 创意应用、部件编辑、单任务去模糊；不因使用已知生成架构或改善单应用指标自动收录。 |
| 2502.04176；2502.03950；2502.04314 | MRAMG、低分辨率零样本和 BOUQuET 有明确任务评价用途；题摘新增针对各自协议的语料、指标与覆盖，不能凭同一数据集上的排行榜就判断既有模型系统方案失效，未按通用机制评分。 |
| 2502.03512 | 矛盾目标作为 T2I 标注任务；v1 题摘支持基准资源，不足以认定有可泛化的多目标优化取舍。 |
| 2502.04262；2502.04249 | 前者用基础模型辅助一般统计试验，未改变 AI 系统自身的评测或训练证据；后者示范局部交通/控制仿真，不是通用 LLM/Agent 安全证据。 |
| 2502.04322；2502.03692；2502.04229 | 安全信号分别涉及模型服务的交互安全、数据泄露和训练数据来源风险。此处不采用攻击策略或复现，不以原性能数声称实战能力。仍应按防御职责分别设计交互级验收、训练数据保管和访问控制。 |
| 2502.04066；2502.03643；2502.03766 | 原精确页面提示新版本撤回（后两者 arXiv admin），撤回事件不评分、不纳入候选或 Books。 |

## cs.CL 同日替换：受影响语义判断

57 条是原榜边界，不是必须审阅的全文队列。按架构/上下文/训练/检索/可信评估主题与标题/版本异常定位 28 个候选线索，使用原榜顺序和锁版本链接核对可变动范围；其余为范围外、综述、旧工作纯刊录或没有具体重要信号，不递归检查。解析比较了主文语义、表格、图注和追加附录；核心附近比对只是定位，筛选不是根据文本似然或包大小阈值。九个实质修订的准确版本、前版关系与采用限制见日报 §4。

| 原榜位置/版本 | 关闭理由与证据边界 |
| --- | --- |
| #94 ReGLA v2、#117 MambaQuant v2、#120 Twilight v2、#121 Feature Flow v2 | 精确两版的可见主文内容和相关表格未变；前两项及 Twilight 可据原首发报告的结论，不因新增公告重算。 |
| #70 Context Steering v3、#74 AgentGen v3、#85 Compositionality v4、#102 ColPali v5 | 主要方法与必要表格未见改变；对照版本的重排、刊录和微小措辞改动未改变相应决策。 |
| #75 Latent Steering for Unlearning v3、#82 Root Defence Strategies v2、#108 Likelihood Displacement v3 | 旧防御/训练问题不借修订名重新入选；两版必要处核对后，未提取会改变已知防御主张的独立新证据。留意只有版本内对照可用，不采用攻击细节、测试用例或现网安全主张。 |
| #77 LoRA-Dash v3 | 附录多一个数学模型和图像配对性能表，可算迁移证据，但主文仍是原先方向识别及 rank 参数化；新增套件单独不足以改变 LoRA 选型，未列修订贡献，不用改写首版评分。 |
| #78 Grok to Copy v2、#99 Predicting Downstream Capabilities v2 | 前者扩大讨论，原版已有训练步/正则化与 copy 实验；后者改写说明链，v1 已有预算、候选概率重新归一与错误选项波动。新解释不能当作新的规模实验。 |
| #107 Reward Model Evaluation v4、#109 Forgetting in SFT and DPO v3 | 前者相关数据表和排序/Regret 假设未变；后者用同一配对凸/简化设定重写先后和交替界的表述及图，现有 outcome 仍不授普适非凸优化收敛。 |
| #112 EVQAScore v3 | 对齐数据类别与 caption/QA 展示更清晰，v2 已有分支、耗时、筛选、模型训练和主要评估；未用重新汇总的表重复计数。 |
| #118 Humanity's Last Exam v2 | Table 3 明确替换 Gemini Flash Thinking 检查点和温度；不与 v1 该行直接做榜单差分，也不视为测试方案新版。 |
| #119 AceCoder v2 | 原有 RL/reward model/test-case 路径保留；差异主要含提示附表和图/说明，数值结果未构成新可采用条件。 |
