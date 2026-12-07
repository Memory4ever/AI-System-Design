# 2024-01-03 作者续核

来源窗北京时间 2024-01-02，UTC `[2024-01-01 16:00, 2024-01-02 16:00)`。恢复执行日 2026-12-03 +08:00；仅本日原件与必要身份比较。

## 直接原榜与主题边界

- 看板原件实读：左侧 [02:02:37Z](https://web.archive.org/web/20240102020237id_/https://arxiv.org/list/cs/new) 仍为 01-01 三栏 196/21/131；[02:17:37Z](https://web.archive.org/web/20240102021737id_/https://arxiv.org/list/cs/new) 已到 Tue 2 Jan。后者与[首批 05:02:12Z](https://web.archive.org/web/20240102050212id_/https://arxiv.org/list/cs/new)及[右侧 15:48:12Z](https://web.archive.org/web/20240102154812id_/https://arxiv.org/list/cs/new)三栏有序 ID 完全相同，三份解压原件 SHA-256 分别为 `3bf447b35a148bd8c5e6722ed767ba8132dd3d8b90a090c427f587e2b2ffc04a`、`8fa4c9ae72ba01d83a50f2dbf1afc587b844d0d6c1abc5b3c0cbe4e07f3b5ae5`、`9b05fa69dda75b6dea6f580ba10d83fe21b8e21a79498e5481e405288f4955cd`。按刊头加列表锁 01-02 BJT；由夹窗得日期，不给每篇补造时分秒。
- 实际 New `2401.00004…2401.00850` 共 305，Cross `1409.7291…2401.00844` 共 55，Replace `2007.05690…2312.17660` 共 223，合计 583 唯一身份，小于单页容量，三栏至页脚。按模型训练（含长序列、对齐、量化、目标和数据）、推理/分布式（kernel/通信、故障、排队、batching、隐私约束）、视听表征与生成/VLA、检索、Agent/工具与评估的同义题目到榜尾；只读含糊/可能相关的完整摘要和定点必要段落，不把全学科当 583 个候选。
- New 的新增边界信号：`2401.00158` 子图感知注意力、`2401.00437` 批量比较的 judge、`2401.00676` 训练集归属推断（只限安全的证据强度，不采用内容提取或操作细节）、`2401.00701` 视频粗召回与细重排、`2401.00761` 图谱事实题的分母、`2401.00789` 跨视角检索监督并不是同一种“使用现有 LLM”。写在这里供独立校准/作者语义回查，不预先计入；其他含糊例 `2401.00374` 偏固定 audio→body 任务但有 masked 条件表示，`2401.00475` 情绪分类条件能否跨输入保留尚需和通用语音接口增量区分，`2401.00546` 多地理模态投向语言桥但覆盖不等可互换机制。Cross 候选 `2401.00273` 是代码切换下的 ASR/翻译反侧，需要按 corpus、任务和文字口径分开判定。
- 覆盖与安全：`2401.00563` 的漏洞探索、`2401.00280` 中操作型攻击用途不审也不采。允许的安全评估只取服务可用性、聚合防御、正常请求过度拒答及独立边界，不保留可复现攻击细节。科学应用不绕入通用节点。
- Cross 在 55 项内的含糊领域例：`2401.00108` 是一般随机优化理论，没有本项目主要训练约束线索；`2401.00225` 是专病语音特征变换，未涉 foundation 语音建模；`2401.00242` 是特定光学控制实验，未连接代表性 world-model/VLA 状态接口；`2401.00740` 是光场超分的视图结构，不给基础模型表示的可复用约束。已读这些榜载题摘，不继续无关全文。`2401.00273` 以 [精确 v1](https://arxiv.org/pdf/2401.00273v1) 和[后来 IEEE 出版稿登记](https://ieeexplore.ieee.org/document/10626762/)定位同一家族，不能以后者发行为当日复用。v1 Table 1 在 CSZS-correct 上，裸 SeamlessM4T v2 / Whisper-large-v3 的 MER 为 63.69/60.17，NTUML2021 为 14.26/10.11；同一 Whisper 加上下文与提示后 MER 改变，出错包含把 ASR 输出部分翻成另一语言。保留“跨语言读出协议和句中切换须独立验”的窄准入建议，不归因为某类预训练优劣，Table 2 BLEU 另计。作为本日 Cross 的确切校准目标，不能自动视为已完成或重复。

## 直接验证的同家族去重

| 条目 | 可审计的早稿差分 |
| --- | --- |
| [Generalization of contrastive world models](https://arxiv.org/pdf/2401.00057v1) | [NeurIPS SSL Workshop 2023 原稿](https://sslneurips23.github.io/paper_pdfs/paper_64.pdf)六页，两稿提取正文、图注与结果有序内容相同，仅日榜稿多 arXiv 版戳。未见可另计的模型机制或反证。 |
| [Math red teaming](https://arxiv.org/pdf/2401.00290v1) | [ACL 2023-11 正式原件](https://aclanthology.org/2023.artofsafety-1.1/)，十页：去版式空白后新稿的独有行只有 arXiv 版戳，旧稿独有为会议信息及分页。原有数学分层诊断不二次入窗，不需要还原任何攻击流程。 |
| [Beyond Chinchilla-Optimal](https://arxiv.org/pdf/2401.00448v1) | [NeurIPS ENLSP 2023 公开 PDF](https://neurips2023-enlsp.github.io/papers/paper_75.pdf)与[工作坊条目](https://neurips2023-enlsp.github.io/accepted_papers)为同作者八页。§2 计算与 §3 成本模型同一，两版附录数值和假定八位部署一致，变化是版戳、引用和排版；新文字未改变观察到的推理需求阈值与适用条件。不得把后续扩展稿的作者/实验填到本窗。 |
| [ToolEyes](https://arxiv.org/abs/2401.00741v1) | [作者仓](https://github.com/Junjie-Ye/ToolEyes)回顾记 01-01 发工具库/数据并称 paper available，后者连同一 arXiv。实际对照 [01-01 提交的 README](https://raw.githubusercontent.com/Junjie-Ye/ToolEyes/b2d7dad01f4043df63126d3882abc428d9eae6b9/README.md)与 [01-02 02:24:52Z 公开回放](https://web.archive.org/web/20240102022452id_/https://github.com/Junjie-Ye/ToolEyes)：有 7 场景、568 tools、382 queries 的工件统计，无方法、五维量化结果或外部 paper 原件。01-01 commit 属 artifact，不用 commit 时间冒充正文公开。另见 [01-02 样本/工具目录差分](https://github.com/Junjie-Ye/ToolEyes/commit/d03c9942c52ef11d0c32ae5f13de9ff230f7dd65)；当前 JSON 不能未经对照地回填 v1 的具体样本语义。仅评价用，不运行工具。 |
| [E5-mistral](https://arxiv.org/pdf/2401.00368v1) | [发布方模型版本历史](https://huggingface.co/api/models/intfloat/e5-mistral-7b-instruct/commits/main)记录 12-21 上传权重，12-22 [旧卡](https://huggingface.co/intfloat/e5-mistral-7b-instruct/raw/7e2aa4f340d9b42558fdf983a6194a2bbe98dbd4/README.md)已有不到 1000 步、部分三元组由 LLM 生成及 MTEB 结果；报告链接是 TODO，01-02 01:52:55Z 才在卡的历史新增技术报告链接。将摘要命题收窄到 v1 §3–4/Table 1 的纯合成、合成加 MS-MARCO、完整混合数据差异（56 English MTEB 平均 63.1/64.5/66.6，检索子项 46.9/52.2/56.9）；早期模型卡最先公开日期没有从 commit 倒推，也不将完整混合模型当作纯合成。 |
| [RAGTruth](https://arxiv.org/pdf/2401.00396v1) | [12-28 提交的 README](https://raw.githubusercontent.com/ParticleMedia/RAGTruth/3b7170082419481ec17e0e9c695e7a38010331c1/README.md)和[01-02 02:19:07Z 窗内回放](https://web.archive.org/web/20240102021907id_/https://github.com/ParticleMedia/RAGTruth)都只有项目名/一句定位，不能把仓库设立日当成原文公开日；拟判断是 §3–4 对 span 与整个响应的分别标注/打分，而非仓库首次出现。 |
| [Astraios](https://arxiv.org/pdf/2401.00788v1) | [12-19 模型卡](https://huggingface.co/bigcode/astraios-7b-ptuning/raw/eb3ab27bbe7ef793b7562900b7da06e6d56381cc/README.md)包括适配器及模型规模链接、数据名和评测名，paper URL 为空。[官方工件历史](https://huggingface.co/api/models/bigcode/astraios-7b-ptuning/commits/main)只证版本/上传记录。需只判断正文的同家族受限 PEFT 资源/质量对照，不重复 count 工件发布、不采用攻击或漏洞复现内容。 |

三份已确定重复均按实际早稿保留，不移动旧候选、不打开 2023 年日报。两场工作坊只为身份/差分定点访问，不扩展会议发布范围。

## Replace 差分入口

版本来自实际日榜与精确版史，不用当天提交时刻作公告时间。以下前后版本值已经核到可重放位置；有实质变化的条目待非作者校准及作者证据稿，不据摘要计候选。对于安全领域只取防御/数据效用与更正的实际影响，不运行或复述攻击。

| 版本差分 | 局部实读处置 |
| --- | --- |
| [Symbol Tuning v1](https://arxiv.org/pdf/2305.08298v1)→[v2](https://arxiv.org/pdf/2305.08298v2) | 都是 89 页，文字差分只见版戳/日期、附录表格标记重排；核心任务配置、标签扰动结果和图注未见变化。不能因版本号或 EMNLP 发表重计。 |
| [Lightening-Transformer v2](https://arxiv.org/pdf/2305.19533v2)→[v3](https://arxiv.org/pdf/2305.19533v3) | 13→18 页，原有 DDot、三层内存等已在 v2；v3 Fig.3 及相关段补传播色散模型的稳健性边界，并加 artifact 复现实验文档，需分设备模型、架构仿真与端到端实测。 |
| [Differentially Private Diffusion Models v2](https://arxiv.org/html/2210.09929v2)→[v3](https://arxiv.org/html/2210.09929v3) | PDF 传输未完整后改精确 HTML，两版 253 个正文/表/图注项；唯一变动是 Table 7 的 v-pred 参数化两格实质修正（skip 与 output scaling，其中 output 改符号），input 仅排式。隐私主文和实验无新数据；必须复核实现语义纠错，不把表变更等同新训练或隐私预算。 |
| [Negative Transfer v2](https://arxiv.org/html/2306.00354v2)→[v3](https://arxiv.org/html/2306.00354v3) | PDF 大原件未完整后改精确 HTML；196 项中 4 项为摘要/措辞/缩写编辑，实验与图表不变。旧任务分组与去噪机制不能再计。 |
| [Corr2Cause v1](https://arxiv.org/pdf/2306.05836v1)→[v2](https://arxiv.org/pdf/2306.05836v2) | 重要评价纠错是 §3.7/Table 3/Appendix D：把关系逆向与语义等价模板的重复压到 207,972、测试到 1,162，并从 dev 排出与 train/test 跨集重复。作者只预期影响小，未证明用新 dev 重新选模型后的结果等价。§4.6/Appendix B 的自然故事只有生成例与统计，不是新测试的有效泛化对照。 |
| [Polish Ratio v1](https://arxiv.org/pdf/2307.11380v1)→[v2](https://arxiv.org/pdf/2307.11380v2) | §4.6 新中文/不同生成模型试验；只重开“检测信号能否跨分布”这一聚合评价，不采规避内容，不把分类器当来源证明。 |
| [Data Conversion Bottleneck v3](https://arxiv.org/pdf/2308.01719v3)→[v4](https://arxiv.org/pdf/2308.01719v4) | §3 新增光 Transformer 每层 O/E、ADC、数字激活、DAC、E/O 的成本链，引用阈值不是本文新实测；§3.1 仍是原 Fourier/卷积案例。只按有无新的可证成本约束判断，不追逐图格式。 |
| [Q-Bench v2](https://arxiv.org/pdf/2309.14181v2)→[v3](https://arxiv.org/pdf/2309.14181v3) | v2 已有 softmax 读出，v3 附录/Tables 10–11 才是本次需要的读出变更：同一 InstructBLIP-Flan-T5-XL 在 KONiQ-10k 的 good/poor vs high/low SRCC/PLCC 0.288/0.289 对 0.334/0.362，SPAQ 则 0.581/0.618 对 0.582/0.599，不能声称改词在每项同向；集成在默认前五名的试验没有变动相对名次，不保证榜单一般不变。 |
| [VL Instruction Tuning Dataset v1](https://arxiv.org/pdf/2310.06594v1)→[v2](https://arxiv.org/pdf/2310.06594v2) | v1 已有 tune-cross-evaluation 和两种数据 refinement。v2 §4.4/Table 5 直接对照三种 MQ 定义与留出的 Eval600 排名，C1/C2 仍各有名次反转；§4 Tables 4/6 用 Q-Former 的 SPLIT1/2，不能把个别 DQ 和 MQD 统成一个因果量，也不能宣称 Eval600 能筛任意新数据。 |
| [Split-and-Denoise v1](https://arxiv.org/pdf/2310.09130v1)→[v2](https://arxiv.org/pdf/2310.09130v2) | 15→21 页，原机制保留；v2 的隐私效用及代价新增只按合法高层聚合评估。不要把模型准确率、本地扰动、威胁边界和正式预算当成同一保证。 |
| [GLaMM v1](https://arxiv.org/pdf/2311.03356v1)→[v2](https://arxiv.org/pdf/2311.03356v2) | 14→20 页；GranD、像素 grounding 与主任务已在 v1，但 v2 §5/Table 3 新增 `GLaMM†`（排除 1,000 张人工标注图像）。test 中 `†` 对完整 v2 的 CIDEr 37.9/43.5、AP50 27.2/29.2、mask recall 38.0/40.8；v1 单一 GLaMM 行为 34.8/26.0/36.8。v2 Table 5 对部分 FT 数值也有变化（Visual Genome CIDEr 157.8→180.5），Table 6 的 GLaMM 行相同；旧 Table 7 的对话 QA 移到 v2 Table 8，不能把编号变动计作新实验。拟只判新增人工监督对照能否说明这个 GranDf 训练配置的取舍，不把 v1→v2 数值全归此 1,000 张，也不外推标注的单位成本或一般替代率。 |
| [Characteristic Guidance v1](https://arxiv.org/pdf/2312.07586v1)→[v2](https://arxiv.org/pdf/2312.07586v2) | 同 24 页，§4.1 的 characteristic correction、必要 fixed-point 附录、KL/采样质量图均已有；摘要和引言把高 guidance scale 的饱和、理论问题展开，Fig.3 的提及调整位置，未识别新的求解器或对照。 |
| [Time is Encoded v1→v2](https://arxiv.org/abs/2312.13401v2)、[Aurora v1→v2](https://arxiv.org/abs/2312.14557v2)、[MobileVLM v1→v2](https://arxiv.org/abs/2312.16886v2) | 按精确 PDF 对照，前者是引用更新；Aurora 更正模型称谓 Mistral→Mixtral，同一底座非架构变化；MobileVLM 主要是文字、引文、图注，无新端侧性能。 |

## 待独立校准的 Books 差异

- `INFER-SCHEDULING` Ch56 [单 worker 的客户记账和 prefix 排序](../../../../../books/part-05-inference-system/56-inference-scheduling.md)（正文约 359–361 行）已有 DLPM 的可续补额度与新算输入/逐步输出计量，也已有持续积压者的服务差不等尾延迟。VTC [精确 v1](https://arxiv.org/pdf/2401.00588v1) §4.1/Alg.2/Def.4.1/Theorem 4.4–4.8 给的是另一条件：仅在客户无 waiting 请求后回流时用待等待客户的最小 counter 作向上基准；若全队列空则使用最后离开等待队列的客户，不能按历史空闲积存优先权。这不是 DLPM 给耗尽客户补额度。窗口内两个客户始终有请求在等待，按 `w_p`/`w_q` 加权服务差上界是 `2*max(w_p*L_input,w_q*M)`，其中 M 是 batch 可容单客户 token 上限，不是客户端时延或硬件费用上界；算法遇首选不 fit 会停止填充，不能泛称任何队列条件都有效。作者 §5 的 A10G 24GB/Llama-2 7B 固定 256+256 合成小样本，与 A100 80GB/13B 的 KV 容量消融、Arena 轨迹构造负载分别解释。可考虑在 Ch56 两段之间或之后加窄段，保留 DLPM 为不同记账分支。待非作者必要证据/owner 复核及共享写权限，不写 Books。
- `TRAIN-DISTRIBUTED-TRAINING` 与 `TRAIN-CHECKPOINT` 先比较而不双写：Unicron [精确 v1](https://arxiv.org/pdf/2401.00134v1) §4–6 把故障检测、可恢复状态、全任务资源重分配及重配置代价分开。Ch35 已有 optimizer 事务的停止/提交条件；潜在新项是 Ch36 的多任务决定以 WAF 增益抵扣过渡停顿和因重配产生的内存迁移，不是为 Ch35 另改一致性语义。§7.1–7.5 的 16×8 A800 80GB 实体平台、部分 64 卡稳态和 trace 回放/加压结果不能相乘，WAF 非最终模型训练质量。待比较 Ch36 的实际近邻和作者进一步必要证据核，不写书。

## 机构与目录

| 来源 | 本窗实际入口、末项及可证范围 |
| --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1441 日期项按 +08:00 转换，本窗 0，跨 12-14→01-04；精确 Research 原址 CDX 01-01～03 返回空，无法代替当日页。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)同段 CDX 无；[12-19 公告](https://www.anthropic.com/news/expanded-legal-protections-api-improvements)的 01-02 生效对象为 Bedrock 商用条款，和 12-19 已公开的 API 技术事项不混；具名 01-14 研究正文在窗外。未取得日级研究目录。 |
| SRC-GOOGLE-AI | [Research 博客 2024-01](https://research.google/blog/2024/01/) 最早公开条 01-08；[DeepMind 论文 p7](https://deepmind.google/research/publications/page/7/) 直接跨 01-04 与 12-25 并读到 12-10，在实际目录无 01-02 命中。 |
| SRC-META-AI | [本窗 02:16:02Z Research 回放](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/) 六精选卡（从 No Language Left Behind 到 Online Backfilling），非连续日期列表。[1 月 Engineering 归档](https://engineering.fb.com/2024/01/)三项 11/18/29 日，未据精选页认定全天论文都已列。 |
| SRC-QWEN | [博客最终 p9](https://qwenlm.github.io/page/9/)四项跨 01-23/2022。[Qwen](https://github.com/QwenLM/Qwen/commits/main/?since=2024-01-01T16%3A00%3A00.000Z&until=2024-01-02T15%3A59%3A59.999Z)、[Qwen-VL](https://github.com/QwenLM/Qwen-VL/commits/main/?since=2024-01-01T16%3A00%3A00.000Z&until=2024-01-02T15%3A59%3A59.999Z) 日级 API 403 rate limit，改实读官网 HTML payload 的 `filters` 与 `commitGroups=[]`，限 main 历史。 |
| SRC-DEEPSEEK | 官网/API 历史加 [LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2024-01-01T16%3A00%3A00.000Z&until=2024-01-02T15%3A59%3A59.999Z)、[Coder](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2024-01-01T16%3A00%3A00.000Z&until=2024-01-02T15%3A59%3A59.999Z) 同窗 main HTML；两个 payload 的 `filters` 准确，空 `commitGroups` 和 `hasNextPage=false`；技术报告 v1 的提交在本窗后。不推其余分支。 |
| SRC-MOONSHOT | [变更记录](https://platform.kimi.com/blog/posts/changelog)最早 04-30，官方[回顾](https://platform.kimi.com/blog/posts/kimi-latest)定 01-31 开放平台公测。近窗主域精确 CDX 空，早期研究原目录未取得。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 |
| SRC-ZAI | 当前 Research、发布说明非 2024-01 日历；[ChatGLM3 main 日级官网历史](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-01-01T16%3A00%3A00.000Z&until=2024-01-02T15%3A59%3A59.999Z)匹配过滤时间，空 `commitGroups`，无后页。仅限已查官方入口。 |
| SRC-BYTEDANCE-SEED | [论文列表](https://seed.bytedance.com/en/public_papers) 调 [站内公开 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)，`article_type=1`、`x-tt-locale: US`、`publish_year=2024,order_desc=true,count=20,page_token=0/20/40`；三页可见 19/18/10 个实体、47 唯一 ID（`total=52`）、最早 01-19、末页无续。type 2 用 US 和 CN 各跑至 40 末页，各见 2 个实际可读对象，最早 10-11；不是两个 locale 统计相加。[2024 模型公告](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)需读实际文档字段，修正为本窗一条模型发布，见[原始公告恢复](#seed-方舟模型公告定点恢复)。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)的近窗原址 CDX 空，[ERNIE main 历史](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-01-01T16%3A00%3A00.000Z&until=2024-01-02T15%3A59%3A59.999Z)的 HTML 过滤准确但无匹配提交；现仓不能代当时官方完整工件。 |
| SRC-XIAOMI-MIMO | [正式披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)最早开源推理模型为 2025-04，该来源家族在本窗不适用。 |
| SRC-MINIMAX | 当前中文目录已知最老 2024-10；近窗原址 CDX 空，重取中文 p9/p10 本轮超时，[官方 08-31 回顾](https://www.minimax.io/news/3-billion-interactions)不替代 01-02 的技术目录。 |

CDX 范围：各上述原址 `matchType=exact,from=20240101,to=20240103,filter=statuscode:200`，未见回放只能说明相应原址/时间没取到。若取得对应当期可读官方目录、逐项公告、精确历史公开工件，只重开该源和有关家族。

## 准入排队期间补核

- 机构恢复：同一 CDX 参数补查 `openai.com/blog`、`openai.com/research`（无尾斜杠）、`www.anthropic.com/news`、`www.anthropic.com/research`、`ernie.baidu.com/`、`www.minimaxi.com/`、`www.moonshot.cn/`、`kimi.moonshot.cn/`，八个请求均未返回 HTTP 响应（TLS 连接错误或 18 秒超时），不记为 CDX 空。官方域名的带日名搜索仅作查漏，没有发现可纳入的当日原件，不能替代目录，正式覆盖状态不因此上调。
- VTC 复算定位：[v1 §4.1 Def.4.1/4.2、Eq.2、Thm.4.4](https://arxiv.org/pdf/2401.00588v1) 中 backlog 是整个区间始终在 **waiting queue** 有请求，不能以运行中的一个 request 代替；定理对持续积压段无回流抬升，用两个端点的 counter 差上界约束累计服务差。因此界中的 `M` 是 running batch 可容单客户 token 上限，不是并发请求数或显存字节，不能换算 TTFT 上限。此处只校对既有定点，不先评分或写 Books。
- Corr2Cause 复算定位：[v1](https://arxiv.org/pdf/2306.05836v1) 与 [v2](https://arxiv.org/pdf/2306.05836v2) 的 Table 3：总样本 415,944→207,972；train 411,452→205,734，dev 2,246→1,076，test 2,246→1,162。只有总数恰减半；不从 Appendix D 的文字推出三份拆分各减半，亦不为新 dev 口径下旧模型选择的得分背书。正式准入待非作者。

## 可重启停点

1. 原榜三栏目到末项、并列主题、有实质信号的 Replace 都已进行作者筛选。首批 [8+3 校准](INDEPENDENT_FIRST.md) 已纳入 [01-03 §3/§4](../../03/README.md#3-候选与判断)，不重复执行首批准入。普通新增与重要修订的作者证据已在正文；待非作者逐项检查必要证据及改变范围的排除。
2. [Books 差额](#待独立校准的-books-差异)只在 Ch36 跨作业重配、Ch56 客户回流记账两处有潜在写入。作者未写书，非作者先复核差额和拟位置，共享写权由协调者另给；如认可后实际写入，另做非作者写后。其余项按正文处置，既有 Books 各 owner 不被覆盖。
3. [OpenReview 两条](#具名版本归属保留)与六家机构的[同期目录缺失](#机构备用入口与重开条件)已定点隔离；不当候选、不声称原日首发或无遗漏。只在所列原件可用时重开。用户暂停项不参与重复恢复。整日 §6 未签。

## Cross 日期和跨任务恢复定点

- `2401.00273`：[精确 v1 版史](https://arxiv.org/abs/2401.00273v1)只有 `2023-12-30T16:15:02Z` 提交，主类 `eess.AS`、交叉 `cs.CL`。[01-01 内页回放](https://web.archive.org/web/20240102020237id_/https://arxiv.org/list/cs/new)无此 ID；[01-02 内页回放](https://web.archive.org/web/20240102021737id_/https://arxiv.org/list/cs/new)实见 Cross `#328` 并注明来自 `eess.AS`。[DataCite 登记原件](https://api.datacite.org/dois/10.48550/arXiv.2401.00273)的关系 client 为 `arxiv.content`，状态 `findable`，`registered=2024-01-02T02:52:23.000Z`（BJT 10:52:23），晚于已见 CS 公告，因此只作身份与日期旁证。日期归属采用直接可见的 01-02 Cross 对象和唯一 v1；不写成 `eess.AS` 历史主榜已核，不把发现、提交、登记任一时刻称为精确首公开。待非作者判原有 MER/BLEU 诊断是否入选。
- Unicron [v1 §5.1、§7.5](https://arxiv.org/html/2401.00134v1#S5.SS1) 的跨作业目标是将新分配下的任务优先权加权 FLOP/s 乘预计运行时间，再扣除改配或受故障触发作业的旧 WAF × 预计过渡时间；最低资源不满足的任务贡献为零，并受共享 GPU 总数约束。它依赖任务 profile、分配权重和模型化运行时长，不等价于完成期限、训练质量或逐任务公平。Fig.11 Case #5 的 128 GPU 多任务配置中，作者报告相对 Megatron 累计 WAF 约 1.2×（真实日志衍生 trace-a、恢复延迟含建模）与 1.9×（压力 trace-b、泊松模拟），基线在故障后只调整受影响作业，不能宣传为配平调度器下的实机净加速。Books 只读对照：[Ch36 Live Reconfiguration](../../../../../books/part-04-training-system/36-distributed-training.md#live-reconfiguration-需要-target-world-与显式-commit)已覆盖 source/target world、迁移账与原子提交，[Ch35 Checkpoint](../../../../../books/part-04-training-system/35-checkpoint.md)承载恢复状态和一致边界。候选差异只剩同一集群的跨作业选择和给健康作业停顿计机会成本，不重复写上述机制；入选、最终 owner 或共享写入仍待独立校准与协调。

## Seed 方舟模型公告定点恢复

- [官方原始页面](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh) HTTP 200，HTML SHA-256 `7a8f797fe9286b6255007dd60f2327680770135fc7e84cb05debe000ca559450`。从 script `window._ROUTER_DATA` 的 JSON 中精确定位标题「模型发布公告 2024」、DocumentID `1866361`，读取 `MDContent`，共 272 行、28 个 yyyyMMdd 日期标题（`20241224` 到 `20230628`）。对本日只取 `# 20240102` 到下一标题 `# 20231228`；唯一产品行是字节跳动对话模型 `Skylark2-pro-character-4k` v1.0，公告标为新发布，调用文档列 `-`。这是公告载日期，不以页面 `FirstPublishedTime` 或晚期归档编辑时间代替，也不杜撰时刻。
- 这修正前一轮以可见标题误报的零发布；论文与博客查询结果不变。作为一次已证产品发布记录，不凭 `character` 或 `4k` 名字推断训练架构、上下文实现、评测结果或申请写 Books。近邻 `20231228` 的 `Skylark2-pro-4k` v1.100 不是同一 SKU；`20240418` 的 v1.1 也是另一事件，其内容不倒填 v1.0。具名官方搜索只找到目录、升级或后续下线相关材料，未见对应 v1.0 的独立技术阐述。作为缺可验证研究增量的作者排除，留给非作者按机构发布样本复核。若取得该版本同期技术说明或可配平评价，定点重开 Seed 这条；不改变已有候选日期，不重跑目录。

## 机构备用入口与重开条件

用同一 `matchType=exact; from=20240101; to=20240103; filter=statuscode:200; output=json` 重取可取得的备用原址。下表的空结果是 HTTP 200 `[]`，和上文先前 TLS/超时不同。

| 来源 | 此轮实际读到的对象与重开条件 |
| --- | --- |
| OpenAI | [openai.com/blog 09:15:39Z 回放](https://web.archive.org/web/20240101091539id_/https://openai.com/blog) HTTP 200、标题 Blog，但落在窗起 16:00Z 之前；无日级 Research 列表。另一 Research 路径 `openai.com/research/` CDX 空。只接受本窗 Research 发布时间/实际清单或某项未在已读 RSS 内的同期官方正文。 |
| Anthropic | 无 `www` 的 News、Research 两条 CDX 均空；[Alignment Science Blog](https://alignment.anthropic.com/) 实读归档，不能替代同期机构 News/Research；12-19 公告记 01-02 商用条款生效并非当天新技术。仅重开可定日的本窗技术目录或正文。 |
| Meta FAIR | 旧域 `ai.facebook.com/research/` CDX 空；本窗 Research 回放只给六个精选。接受 FAIR 当日有日期/页边界的清单、或项目正式原件，工程月刊不代全机构。 |
| Moonshot | `www.moonshot.cn/` CDX 空；平台 changelog 及公测回顾均晚于本窗。只重开 01-02 早期 Kimi 官方技术公告/目录，不倒推自后期平台。 |
| Baidu ERNIE | 英文技术入口和根域 CDX 皆空；[现行英文博客](https://ernie.baidu.com/blog/en/)此轮可见时间到 2026-04-15，不能补 2024。只接受同期 ERNIE Bot 或 ERNIE 技术目录/有定日的官方工件。 |
| MiniMax | `www.minimax.cn/`、`www.minimax.com/` CDX 皆空；可重放的[中文页](https://www.minimax.cn/blog)末日期 2025-01-15、[英文页](https://www.minimax.io/blog)可见日期至 2025-10-27（单独拉取的历史入口范围不同），不能按新页代替 2024。只重开当期 MiniMax 官方技术或模型 release 原件。 |

## 补充主题的作者处置

- 子图结构、批量 judge、视频粗细召回、事实题 grader、跨视角监督及多模态提示保留为不同命题，见正文各精确版本。独立已指出的 MultiCoNER II `2401.00698` 按 v1 §5.2/§6 保留近邻 token 混合和粗粒度辅助目标；排除理由是同赛题对照不能建立跨任务迁移/系统边界，不是“无新做法”。体育重识别及指定科学应用仍按范围排除，不因使用预训练模型改判。
- [OpenContra v1](https://arxiv.org/pdf/2401.00006v1) §4 双向适配有模型到结构化目标、策略反馈两个接口，但 §5 整体行为验证只在原娱乐仿真环境，未见第二环境验证接口与迁移的效果。本日报不把它计作可迁移具身控制证据，不采用高风险目标、模拟操作细节或策略复现；可在存在跨任务的安全仿真可区分证据时重开这一条。另 [Digger v1](https://arxiv.org/pdf/2401.00676v1) Table 1 只用于判断版权审计证据强度：受控 GPT-2 规模、重复数与样本长度改变聚合 AUC，未证明未知生产模型中具体文档的训练归属或侵权。排除作正面证明，不保留内容提取、推断实现或其他操作步骤；只有合法授权前提下的独立聚合校准能重开这个命题。
- [E-chat v1](https://arxiv.org/pdf/2401.00475v1) §2–4 有情绪绕过纯文本通路的新输入条件，Table 2 比较整条声学链、Table 3 只测第一阶段 CER；E-chat200 受文本/声音生成与标注分布约束，不能拆出跨输入的情绪保真或统一语音接口边界。排除为特定对话场景验证，不否定局部条件机制。[AllSpark v1](https://arxiv.org/pdf/2401.00546v1) §3/§4 的共同潜空间有分模态桥、不同任务头；分科表不证明共享接口可互换，缺隔离桥/头的跨模态测试，按场景适配排除。
- [CommonScenes v4→v5](https://arxiv.org/html/2305.16283v5) 既有 layout/shape 两支及 3DSSG 图约束测试保留。精确 HTML 逐表行比：Tables 1–10 的数值未变，Table 3/4 的高度关系由 lower/higher 改写为 taller/shorter，§4 Zoom-in 示意和表注重写；不开新的机制或实测。若日后找到标签语义曾实际改变而不只是表头，重开对应 Table 3/4，不另立一般结论。
- [Foundation Models × Federated Learning v1→v2](https://arxiv.org/html/2306.15546v2) 扩写双向动机、通信/数据限制图与文献，无新可配平训练比较；[Dual-Stream Diffusion v2→v3](https://arxiv.org/html/2308.08316v3) 与 [Bi-Step Grounding v1→v2](https://arxiv.org/html/2308.08434v2) 精确 HTML 正文、表、图注归一后分别 46/83 项不变，改动不支持重复入选。对推荐工作未因含 LLM 扩大覆盖。
- [DiffusionLight v1→v2](https://arxiv.org/pdf/2312.09168v2) 两份精确 PDF 各 30 页，§3 光照估计管线和 §4、附录核心结果保持；版式文字调整不提供另一次对照。[Wikiformer v1→v2](https://arxiv.org/html/2312.10661v2) 5 张表单元未变；[Machine Mindset v2→v3](https://arxiv.org/html/2312.12999v3) 93 个分段及表注归一后无变化；[Causal Decision Making v1→v2](https://arxiv.org/pdf/2312.17122v2) 18 页对照，主要因果评估表未变。均非重要修订。
- [Situational Awareness Planning v1→v2](https://arxiv.org/html/2312.16127v2) 保留安全场景的评价局限即可：两个固定版 Tables 1–11 单元相同，§3.3/§4 的分组与限定文字有改写/清理，不改变同模拟测试集的证据，没有新增独立安全验证；不复述真实危险处置或把综合评分当安全保证。

## 具名版本归属保留

- #440 [DiffusionNAG arXiv v1→v2](https://arxiv.org/html/2305.16943v2)：直接本窗 Replace 的 v2 §2.2/§3 相对 arXiv v1 新增 MobileNetV3 与 BO 对照；Table 1 Aircraft 平均 81.47 对 TNAS 80.86，但各自最好 82.28 对 82.31。这个具体差分也见后来 ICLR 2024 正式稿，不能用正式稿反填初稿。[同家族 OpenReview](https://openreview.net/forum?id=dyG2oLJYyX) 有 2023 提交记录，现有 PDF 是会议最终版；历史 revisions 页面只有加载页，API notes/edits 要求验证，不能判断这两处差量何时面向公众。需取得 01-02 前所见的 OpenReview 固定公开稿或可定日的作者同家族公开副本（看 §3/Table 1/Figs.3–4），才判断是旧实质证据或新增；不列 §3。
- #473 [SAS-Det arXiv v1→v2](https://arxiv.org/html/2308.06412v2)：v2 Table 8 的无外部 RPN 迁移 38.1/58.3/53.0（原路径 37.4/58.5/53.0），Appendix B.5/Table 17 的首轮外部伪标签 novel 31.4→33.5，都在[同家族 OpenReview 匿名稿](https://openreview.net/pdf?id=7QUwypJ8Vq) Tables 11/16 逐值相同。只证明两个 arXiv 表不是独立于匿名稿的实验；匿名稿的公开版本时间不可从 watermark、搜索索引或抓取时刻推出，forum/API 要求验证。取得带公开时间的该匿名 PDF 或同期原件才判断最早可证日期；不列 §3，不写 Books。
