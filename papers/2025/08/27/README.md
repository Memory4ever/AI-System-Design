# Daily Research — 2025-08-27

**规范：** V3
**窗口：** 2025-08-26 ～ 2025-08-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-24T01:39:17Z

## 1. 结论

官方 CS 公告的 869 New、78 Cross、517 Replacement 是本窗原榜身份分母，不是逐篇筛读数。完成独立验收的是 29 篇新论文、2 项公开发布、3 条既有家族的重要修订。TokenLake 给出远端段注意力与热点平衡的可测原型；FSA 和 H2EAL 分别区分同算子访存重排、同稀疏策略的硬件负载平衡与端到端幅度；DeepSeek V3.1 补加载配置，Seed-OSS 同日改评测表与输入模板，均非替换权重。1 条已有覆盖、33 条仅报告，未写 Books。日频历史入口与独立复核见 §5–6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [08-26 官方公开说明](https://openai.com/index/helping-people-when-they-need-it-most/)及实读 [08-31 Research Index 回放](https://web.archive.org/web/20250831102221id_/https://openai.com/research/index/) 首屏，日期标签 08-22／08-27 夹窗 | 受阻 | 首屏时间无时区，且非目标日同期目录；当日说明不替完整 Research 流，也不给本日修复或同分母对照 |
| SRC-ANTHROPIC | 实读 [窗内 Research](../_sources/daily-20250827/anthropic-research-20250826120055.html)及[窗后邻接 Research](../_sources/daily-20250827/anthropic-research-20250827030525.html)，另查[具名 Chrome 试点](https://claude.com/resources/articles/claude-for-chrome) | 已检查 | 实例目录 72/73 个不同 publishedOn，新增教育研究属 08-27；试点为 08-25，不回填 |
| SRC-GOOGLE-AI | [8 月 Blog](https://research.google/blog/2025/08/)、[量表同核早稿](https://arxiv.org/abs/2503.23339v1)、[Gemini API 日志](https://aistudio.google.com/docs/changelog#08-26-2025)及实读 [08-29 Publications 回放](https://web.archive.org/web/20250829044059id_/https://research.google/pubs/)首屏 15 个不同单篇 URL | 受阻 | 已核公开预览，量表不另立；Pubs 首屏没有逐篇发布日期，DeepMind Blog 仍缺同期切片 |
| SRC-META-AI | 实读 FAIR [08-25](https://web.archive.org/web/20250825021619id_/https://ai.meta.com/research/)／[08-29](https://web.archive.org/web/20250829075148id_/https://ai.meta.com/research/)专题页及[工程选录 p2](https://engineering.fb.com/category/ai-research/page/2/) | 受阻 | 两份专题页并非按日期的论文目录；08-26 插图不是 09-02 通知排名正文 |
| SRC-QWEN | [旧英文 Blog](https://qwenlm.github.io/blog/)可见 08-19→09-23，新站目录档与 [Qwen-Image-Edit 历史](https://huggingface.co/Qwen/Qwen-Image-Edit/commits/main) | 受阻 | 已核具名制品同窗无提交；新站档定位在 09-08，未取得可读历史切片；不以 Wan 表外发布代替 |
| SRC-DEEPSEEK | [正式 API 目录](https://api-docs.deepseek.com/news/news250821/)的 08-21→09-22 和 [V3.1 制品历史](https://huggingface.co/deepseek-ai/DeepSeek-V3.1/commits/main)、[Base 制品历史](https://huggingface.co/deepseek-ai/DeepSeek-V3.1-Base/commits/main) | 受阻 | 两个 08-26 提交同属一项兼容性修订，已核 diff；Research 档只定位到 08-21，缺本窗目录 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 08-22→09-05 及 [Kimi-K2 Releases](https://github.com/MoonshotAI/Kimi-K2/releases) | 已检查 | 仅公告切片和空正式 Releases 页，不代任意制品 |
| SRC-TENCENT-HUNYUAN | 用户停查，未请求或替代 | 受阻 | 仅用户解除后定点重开 |
| SRC-ZAI | [Research 首面](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)与 GLM-4.5/4.5V 官方制品窗 | 受阻 | 两个具名制品窗无提交，说明只命中错年同日，Research 首面与存档未到目标月 |
| SRC-BYTEDANCE-SEED | [Foundation Blog](https://seed.bytedance.com/en/blog_list/foundation)、[AI Infra Blog](https://seed.bytedance.com/en/blog_list/ai-infra)、[论文目录](https://seed.bytedance.com/en/public_papers)及三个 Seed-OSS 制品 | 已检查 | 官方 2025 年英文论文/Blog API 首屏各 18 条，分别 08-13/09-01、08-21/09-09 夹窗；同日三份制品修订只计一家族，不外推其它语种或仓。见[独立入口](../_sources/daily-20250827/INDEPENDENT_CD_SOURCES_20261124.md#真实日频停点) |
| SRC-BAIDU-ERNIE | [中文研究目录](https://ernie.baidu.com/zh/research/)与[英文 Blog 第 2 页](https://ernie.baidu.com/blog/page/2/) 08-14→09-12 | 已检查 | 仅中英文技术目录可见段，不代普通提交 |
| SRC-XIAOMI-MIMO | [官方 Paper](https://mimo.xiaomi.com/) 06-04→09-19 与 [MiMo-VL Releases](https://github.com/XiaomiMiMo/MiMo-VL/releases) | 已检查 | 仅论文目录及空正式发行页，不代普通仓库变更 |
| SRC-MINIMAX | [英文 News p5](https://www.minimax.io/api/news?page=5&locale=en)／[p6](https://www.minimax.io/api/news?page=6&locale=en)实查，及中英文 Research / Agent Tech | 受阻 | News 09-18→08-22 夹窗，不代技术档；Research/Agent Tech 所定位回放在 2026 年，缺当日档 |
| SRC-ARXIV | [官方原榜](../_sources/daily-20250827/arxiv-cs-20250826-official.html)，按[主题及状态止点](../_sources/daily-20250827/AUTHOR_TAIL_20261123.md#本次主题检查与版本止点)补查；[独立复核](../_sources/daily-20250827/INDEPENDENT_DAY_READBACK_20261124.md)逐个确认 30 个候选版本，并保留首批 #131/#290、后批 #62/#793/#111 的抽样 | 已检查 | 限具名主题、修订和所列样本，不声称逐篇审 1,464 条 |
| 表外：[Wan 项目](https://github.com/Wan-Video/Wan2.2) | 仅核 08-26 官方 S2V 公告及制品日期 | 已检查 | 不将 arXiv 提交或制品预上传当正式公开时间 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GPT-OSS-20B 部署测量 v1](https://arxiv.org/html/2508.16700v1) | 2025-08-26 | 同单 GPU 台架首 token 与整个生成段方向相反；2+1+2=5 | 标准完成 | 仅报告：不同 checkpoint 的局部台架不隔离 MoE 因果 |
| [Fairness–Utility Frontiers v1](https://arxiv.org/html/2508.16752v1) | 2025-08-26 | 扫配置的双代理前沿能反转默认档排序，但可筛出人眼较差图像；2+1+2=5 | 标准完成 | 仅报告：单提示、代理量表与定性反侧不能给普适公平或画质标准 |
| [RuscaRL v1](https://arxiv.org/pdf/2508.16949v1) | 2025-08-26 | 采样条件、评分与无支架更新输入分开；2+2+2=6 | 标准完成 | 仅报告：良性数学对照未隔离支架策略的训练因果 |
| [ONG v1](https://arxiv.org/html/2508.17169v1) | 2025-08-26 | 受控小 MLP 反例显示在投影更新上加近似 Fisher 仍可更遗忘；2+1+2=5 | 标准完成 | 仅报告：局部顺序任务不定通用持续学习优化器选择 |
| [TokenLake v1](https://arxiv.org/html/2508.17219v1) | 2025-08-26 | 前缀段的存储与远端计算交接不绑请求落点，热点另算；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-DYNAMO` [Ch52 远端 KV、query/partial 与热点](../../../../books/part-05-inference-system/52-dynamo.md#L302) |
| [DashboardQA v1](https://arxiv.org/html/2508.17398v1) | 2025-08-26 | 按观察状态与结构输入分评良性面板问题；2+1+2=5 | 标准完成 | 仅报告：同一题库的观察差额不等一般执行能力，原文叙述和表有冲突 |
| [MoE-Inference-Bench v1](https://arxiv.org/html/2508.17467v1) | 2025-08-26 | 负载、专家裁剪和 fused 路径各有受测方向；2+1+2=5 | 标准完成 | 仅报告：固定的配置切片不授质量等价或跨设备排序 |
| [T2I-ReasonBench v1](https://arxiv.org/html/2508.17472v1) | 2025-08-26 | 将提示特定判据与生成图读图分开，并分别验符合度与画质；2+1+2=5 | 标准完成 | 仅报告：有限人评相关不认证生成模型的推理过程或通用 judge |
| [Flash Sparse Attention v1](https://arxiv.org/html/2508.18224v1) | 2025-08-26 | 反转 NSA 所选注意力的 kernel 循环，换掉小 GQA组的 padding／重复读；2+2+2=6 | 标准完成 | 仅报告：同算子调度是实质差额，受测硬件形状不决定通用选块或执行默认 |
| [DPI-PAC-Bayesian v4](https://arxiv.org/html/2507.14795v4) | 2025-08-26 | 重要修订：同一检验集上统一量词改为先固定假设再取概率，不重复评分 | 深入完成 | 仅报告：撤回误用空间，不替其它定理或实际泛化签字 |
| [H2EAL v1](https://arxiv.org/html/2508.16653v1) | 2025-08-26 | 在同一稀疏注意力下主动平衡近存 bank，隔离布局的局部收益；2+2+2=6 | 标准完成 | 仅报告：该 bank 拓扑和成本来自周期模拟 |
| [Beyond Memorization v1](https://arxiv.org/html/2508.16745v1) | 2025-08-26 | 留出规则的状态推演把静态深度、额外迭代和逐步标签的收益分开；2+2+2=6 | 标准完成 | 仅报告：非等计算量的合成结果，不定语言推理上限 |
| [DropLoRA v1](https://arxiv.org/html/2508.17337v1) | 2025-08-26 | 固定名义秩时随机遮蔽 A/B 的共同秩坐标，可单独检验训练约束；2+1+2=5 | 标准完成 | 仅报告：受测质量差不证明等费或低秩默认 |
| [Gemini 2.5 Flash Image 正式预览](https://developers.googleblog.com/en/introducing-gemini-2-5-flash-image/) | 2025-08-26 | 将多图条件和图像局部变更纳入可调用预览；2+2+1=5 | 标准完成 | 仅报告：可用接口事实，不是架构或质量认证 |
| [DeepSeek V3.1 制品配置修订](https://huggingface.co/deepseek-ai/DeepSeek-V3.1/commit/9e6c48c3fa6bb3e1cf684675dc02e813ca45d20f) | 2025-08-26 | 重要修订：将已发布 FP8 模型的 scale 格式写入配置并明确路由偏置精度建议，不重复评分 | 深入完成 | 仅报告：明确两个发布制品的加载合同，不签后端兼容性或性能 |
| [TMA-Adaptive FP8 Grouped GEMM v1](https://arxiv.org/html/2508.16584v1) | 2025-08-26 | 组尺寸不齐时以可选 TMA 描述符和残块搬运替代显式全组 padding；2+2+2=6 | 标准完成 | 仅报告：H800 合成形状的组合算子对照 |
| [Equinox v1](https://arxiv.org/html/2508.16646v1) | 2025-08-26 | 将租户服务与设备资源分开计量，预测误差也可使公平性回退；2+2+2=6 | 标准完成 | 仅报告：局部交通与目标口径，不能替代生产调度门槛 |
| [Systematic Characterization of LLM Quantization v1](https://arxiv.org/html/2508.16712v1) | 2025-08-26 | 分开评价同负载量化收益与跨硬件饱和点预测失效；2+2+2=6 | 标准完成 | 仅报告：硬件与栈受限的局部测量及回归反例 |
| [Interpreting the Effects of Quantization v1](https://arxiv.org/html/2508.16785v1) | 2025-08-26 | 量化前后高相关神经元对的方向可随模型反转；2+1+2=5 | 标准完成 | 仅报告：相关代理不能批准剪枝或生产无损 |
| [Retrieval Capabilities Scale with Pretraining FLOPs v1](https://arxiv.org/html/2508.17400v1) | 2025-08-26 | 小检索器的预训练投入可以换线上参数规模，但不等预算；2+2+2=6 | 标准完成 | 仅报告：固定微调及短检索协议下的经验点 |
| [HERO v1](https://arxiv.org/html/2508.17588v1) | 2025-08-26 | 扩散特征跨步外推与按位置局部刷新分配重算预算；2+2+2=6 | 标准完成 | 仅报告：同 Aether 切片部分画面指标随刷新间隔退化 |
| [AdLoCo v1](https://arxiv.org/html/2508.18182v1) | 2025-08-26 | 在外层步中按请求批量调本地计算、累积和训练器组合；2+2+2=6 | 标准完成 | 仅报告：单卡线程模拟不替真实网络或大模型验证 |
| [InternVL3.5 v1](https://arxiv.org/html/2508.18265v1) | 2025-08-26 | 把视觉编码阻塞和视觉 token 长度分别消融，识别两段的吞吐贡献；2+2+2=6 | 标准完成 | 仅报告：同日报告与制品发布合并，不能外推 Flash 普遍等质或当日可用 |
| [Wan2.2-S2V-14B 正式发布](https://github.com/Wan-Video/Wan2.2#-latest-news) | 2025-08-26 | 将分段视频历史压缩接入音频条件制品，跨段稳定性仅有定性对照；2+2+1=5 | 标准完成 | 仅报告：正式发布不等 FramePack 新机制或同费用长视频证明 |
| [Seed-OSS 36B 模型卡与模板修订](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/commit/497f1dca95ebdec98e41d517b9f060ee753c902f) | 2025-08-26 | 重要修订：更正跨模型评测人口与成绩，并改变零预算时的输入模板，不重复评分 | 深入完成 | 仅报告：绑定具体制品修订，不推评测重现或等质推理 |
| [Learn to Memorize v1](https://arxiv.org/html/2508.16629v1) | 2025-08-26 | 将交互记忆的读、聚合、写入拆开学习；2+2+2=6 | 标准完成 | 仅报告：局部检索模拟和换策略后的样本分布边界 |
| [Cognitive Decision Routing v1](https://arxiv.org/html/2508.16636v1) | 2025-08-26 | 先估任务难度再选择思考路径，需对齐路由的额外费用；2+1+2=5 | 标准完成 | 仅报告：选定题集的对照不定生产 token/时延节省 |
| [SSFO v1](https://arxiv.org/html/2508.17225v1) | 2025-08-26 | 同一模型在有/无检索上下文下生成偏好对，训练时改变证据服从；2+2+2=6 | 标准完成 | 仅报告：有据回答不等事实正确或可抗不可信文档 |
| [TreePO v1](https://arxiv.org/html/2508.17445v1) | 2025-08-26 | 分段分支复用前缀，分清训练 advantage 与采样费用；2+2+2=6 | 标准完成 | 仅报告：较省的分支设置也可能损质量 |
| [Debate or Vote v1](https://arxiv.org/html/2508.17536v1) | 2025-08-26 | 同一多样本的投票与进一步通信分开比较，部分任务反退；2+2+2=6 | 标准完成 | 仅报告：受限模型和通信协议不证明普遍辩论无效 |
| [Gaussian World Model v1](https://arxiv.org/html/2508.17600v1) | 2025-08-26 | 用动作条件化的 3D latent 预测未来，再与策略表现分别评估；2+2+2=6 | 标准完成 | 仅报告：画面相似度和实体执行不是同一指标 |
| [VISA v1](https://arxiv.org/html/2508.17857v1) | 2025-08-26 | 同 token 数下区分相似图聚合与跨层分组选择；2+2+2=6 | 标准完成 | 仅报告：图构建与选择成本不能由较少 token 代签 |
| [JSA-RAG v1](https://arxiv.org/html/2508.18168v1) | 2025-08-26 | 用答案条件后的 passage 提议训练检索器及生成器，线上不依赖该输入；2+2+2=6 | 标准完成 | 仅报告：局部增量依赖候选集和离线标注设置 |
| [MMTok v1](https://arxiv.org/html/2508.18264v1) | 2025-08-26 | 剪视觉 token 时兼顾文本与图内覆盖；2+2+2=6 | 标准完成 | 仅报告：同预算的画面问答收益与时延不总同向 |

## 4. 证据与知识整合

### [GPT-OSS-20B 部署测量 v1](https://arxiv.org/html/2508.16700v1)

New #84。§3.1–3.6、§4 Tables 1/5/6：单 H100、BF16、直接 Transformers、无分片和 offload；各模板后 2,048 输入、64 生成。GPT-OSS-20B 对 Qwen3-32B 的 TTFT 为 459.72/369.46 ms（含 prefill 的单 token 试验，五次中位），64-token 整段 p50 为 2056.73/2738.99 ms，论文把整段吞吐 31.27/23.73 tok/s 叫 TPOT，这里不当 ms/token 或服务端 ITL。43,461/63,650 MB 是保留 PKV 的 allocator 峰值，包括参数及临时空间；不是 KV 字节、设备总驻留或不同批并发容量。Table 6 的 J/1K 为短运行功率采样与时长估计，不是插座电表。[Ch42 指标时间边界](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#L213)继续成立。不同总参数、活跃参数和权重、无正确率比较、未跑 vLLM，不用 APE 归因或签等质性能。

### [Fairness–Utility Frontiers v1](https://arxiv.org/html/2508.16752v1)

New #110。§3–4、Fig. 3/Table 1 按 CFG 与处理强度采样配置，一点由归一化类别熵与 CLIPScore 表示，而非把默认档当唯一对照。DeCoDi 的实验只用单一职业文本，50 档各 100 图/不同种子；默认 SDXL 点 1,000 图，不能把搜索预算和默认试验看成对称。表中 DeCoDi 的 (CLIP, 熵) 从 (0.240, 0.366) 到 (0.225, 0.999)，与 SDXL 默认 (0.236, 0.06) 对照时不能说所有前沿点同时严格占优；作者 §4 视觉抽看还见扭曲。类别来自 VLM 的封闭标签而不是图像人物真实身份，人工是定性反侧。[Ch66 代理与参照](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L203)已要求独立人评和有效人口；这里不移植归一化熵为社会公平、感知真实性或普适默认档。

### [RuscaRL v1](https://arxiv.org/pdf/2508.16949v1)

New #210。§4.2–4.3、Algorithm 1：生成端在同组给不同的评分准则子集并随训练衰减；同一评估者仍读完整准则，更新时用无支架问题条件的 log-prob。固定打分分母不能消除行为条件与更新条件的差异，不认其为同条件无偏 GRPO。§5.1–5.2/Fig. 4 的良性数学中 Math-500 77.1→77.5，AIME25 6.0→10.7，为作者报告的五次独立运行均值，训练与评估的重复单位未披露；Initial↔RuscaRL 不能隔离增益来自子集、训练数据还是更新。同章写有无支架及全支架的对照设计，但本稿不拿另一领域的消融数值作数学因果或普适日程。准则生成、多个带条件的样本、裁判与训练都付费；[Ch33 条件前缀与行为概率](../../../../books/part-04-training-system/33-grpo.md#L864)的分责不变，留作良性实证，不读临床示例或结论。

### [ONG v1](https://arxiv.org/html/2508.17169v1)

New #318，按反证重开。§4.4–4.5 与 §§5.2–5.4：理想下降方向证明依赖与正交分解一致的内积，不能直接搬给带阻尼逐层 EKFAC、持续更新旧方向基的实现，更不证明不遗忘。三层约 115k 参数 MLP、15 个序列任务、A100、六种子、共同报告的批 32／每任务 3 epoch／每任务 100 条记忆的 + 臂，ONG+ 对 OGD+ 平均遗忘在 Permuted MNIST 为 57.57/1.06、Rotated 为 27.62/6.01；最终验证准确率分别 33.57/85.87、70.18/87.70。遗忘是旧任务历史最好值到最终值的平均差，非最终准确率；共同超参非各法独立等预算调优。统计、预条件、记忆正交和旧任务回归付费，无全链墙钟可转签。[Ch29 更新约束需另验旧能力](../../../../books/part-04-training-system/29-sft.md#L133)不变，仅采用这一反例。

### [TokenLake v1](https://arxiv.org/html/2508.17219v1)

New #349。§§3–4/6–7：缓存 manager 对 segment 管位置、复制和分布式 query，计算调度仍读 cache load；常规散列、热段选择性复制，路径发送 query 并合并 partial/归一量，异步写新 KV，不是系统整体没有状态。模型是 LWM-1M-Text Llama-2-7B；单机主组 8×A100 80 GB、NVLink、TP2（比较配置按 §7），来自数据集的请求配 Poisson 到达。LooGLE 的 P90 goodput 对同组两种 SGLang-MoonCake P/D 比分别 2.08×/2.04×，其 SLO 取 batch 1 时延 10×、90% 请求满足才计，不是直接吞吐或生产 trace。568 tokens 是 §4.2 的台架摊销估计，短段、弱链路及热点/复制费用可反向；§6.2 无法满足约束时退回吞吐导向，§7.5 两台 16×A800 混合负载另报，不混单机。无故障恢复证明。[Ch52 同驻／发送 query／搬迁／重算](../../../../books/part-05-inference-system/52-dynamo.md#L302)已讲远端 holder、统计归并、热端饱和和费用；作者的 segment 布局及 P90 点作为本稿对照，不改 Ch45/55。

### [DashboardQA v1](https://arxiv.org/html/2508.17398v1)

New #440。§3/Table 3 区分全集合 112 面板、405 问题，与表内按所需状态统计的较小人口；例如 MCQ 80 条中 17 条可用单状态、48 条需 2 状态，不用 405 作该表同一分母。§5.3/Table 4 的固定 v1 HTML 与 PDF 两个表头和数列一致：Gemini Pro 2.5 的纯截图总体 11.86%、截图加可访问性树 38.69%，后者多面板为 15.22%。紧邻 §5.4 的 40.80% 与表冲突，无法确定适用切片，不拼进表或凭摘要作纯截图结果。采用作者数值容差与文本相似判分的受测对照，不因附树成绩上升证明全部差额只来自定位；采集、环境可见性、判分和完整观察预算均要分账。[Ch66 可见性、任务与评价分责](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L305)已有相应原则，不收浏览器操作、轨迹或执行许可。

### [MoE-Inference-Bench v1](https://arxiv.org/html/2508.17467v1)

New #477。§6.2/Fig. 11 按专家内/跨专家裁剪和 TopK 读四 H100、batch 16、图注输入/输出长度 2048 的切片；OLMoE 在较大 TopK 的高比例专家内裁剪可不降吞吐，Qwen1.5-MoE-A2.7B 的低 TopK 激进裁剪却反降，不能把两模型当单变量对照。§7.2/Fig. 14 同 Mixtral-8x7B、四 H100 的融合/非融合比较在扫 batch 的一臂约高 15–20%，扫序列长度为另一臂；是作者实现的吞吐观察，不由硬件差比较或量化配置反推质量等价。Fused 路径的形状、dispatch、通信、工作区与质量回归都要算；不改 [Ch21 专家职责](../../../../books/part-02-model/21-moe.md)或 [Ch49 形状切片](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L51)。

### [T2I-ReasonBench v1](https://arxiv.org/html/2508.17472v1)

New #480。§4/4.1、Fig. 4/Table 1 先针对提示建问题与判据，再让 Qwen2.5-VL 读最终图，按符合度和画质分别评分，不观测生成器内部过程。整份人评 4 维每维 20 prompts×5 生成模型＝各 100 图；每图三名研究生标注者，先平均人评再做秩相关。只取良性文本设计切片：Reasoning Accuracy 的 Kendall/Spearman 为 .5829/.7426，CLIP 为 .5372/.7187，Image Quality 为 .3457/.4611；不拿同表较弱的质量轴与理由轴测成同一目标，不迁移域专用题或 400 张的总体结论。两段可共偏、判据生成及读图均需额外预算；[Ch66 代理、量尺与参照人口](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L203)已负责该分责，不增写通用 judge。

### [Flash Sparse Attention v1](https://arxiv.org/html/2508.18224v1)

New #840。§§3–4/Figs. 3–6、9–11：保持 NSA 的选块和可见集，将外循环从 query 改成按 KV block 收集关联 query，减小小 GQA group 的 padding 和重复读取；非连续索引/装载、在线 softmax 的中间状态及归并都是新费。H20/H200 的图 4 是 Triton NSA 对 FSA 的同算子对照，H20 的 g=1、32K 工作点最高 3.5× 是 kernel；Llama3-8B/Qwen3-14B/Qwen2.5-32B 的 32K/64K setup，作者相对 NSA 报平均 1.09× 训练、1.11× prefill，不签后版 decode。图 3 交叉点随 GPU/block/top-k 不固定；dense full attention 是异算子，训练损失相近不是全任务/逐元素等价。书里 [Ch22 NSA 选择语义](../../../../books/part-02-model/22-long-context.md#L389)与 [Ch49 kernel 形状](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L51)分责，此处只记受测调度和净收益边界。

### [DPI-PAC-Bayesian v4](https://arxiv.org/html/2507.14795v4)

Replacement #1282。与[既有家族 v3](https://arxiv.org/html/2507.14795v3)逐字对照 §II-A/Theorem 1、Eq. (1)：旧式在概率内写所有 w 同时成立，新式是先固定 w，后对独立测试集 S 取概率；数值右界未改，解释段本来也是固定后取样。不能拿同一留出集选候选再向选择结果签发该单假设的界。版本号与作者所说 typo 不单独构成证据，此处以量词改变收窄实际可用条件；不复审余下证明、不重复评分、不动原稿日期和 Books。

### [H2EAL v1](https://arxiv.org/html/2508.16653v1)

New #51。§§III–IV 按 head 的静态窗口和动态检索工作量放置计算及 KV；平均分 head 并不使 bank 等忙。§V-A/Table II 的 22 nm、32 GB 四层、mesh 带宽及访存能耗来自周期模拟的输入；有温度档的 refresh 参数，不等于已经验证芯片热行为。Fig. 9 在 256K decode attention 切片里，同模型同稀疏策略的 LLaMA3-8B 平衡版对未平衡版为 1.195×；Fig. 11 的 2.01× 只是一层一个 tile 的三个 head。与 full attention 的对照同时改变算子，不用来归因 bank 布局。Table IV 给出 8-bit 模型的 LongBench 平均 39.48→38.88，不能签等质；真实 interconnect、热和长请求吞吐未实测。保留设计反侧，不改 [Ch22 稀疏可见集](../../../../books/part-02-model/22-long-context.md)或 [Ch54 显存核算](../../../../books/part-05-inference-system/54-gpu-memory.md)。

### [Beyond Memorization v1](https://arxiv.org/html/2508.16745v1)

New #105。§§2–3/Figs. 2–6：一维元胞自动机按规则留出，用整状态精确匹配，不是逐 token 正确率。四层 GPT-NeoX 的不同预测距离分别训练；即使显示规则，直接预测多步仍退，不能把下降全归因于规则识别。四层配置下添加 ACT 改变实际计算步数而非静态层数；单步监督设置中，ACT 改善两步但未推广到三步，带额外中间 token 的 GRPO 路径能到三步；另用逐步真值监督的自回归臂能到四步。后两者不配平额外 token、反馈和训练成本，不能当成 ACT 与 GRPO 或 CoT 的单变量赛跑；Fig. 3 中直接四步即使加深仍差。仅保同一任务能分离「猜规则」与「连续执行」，不改 [Ch8 模型能力解释](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md)或 Ch33 的策略更新。

### [DropLoRA v1](https://arxiv.org/html/2508.17337v1)

New #407。§3/Eq. (2) 在训练迭代重新抽共享秩掩码，约束本步参与的坐标而非删掉 A/B 参数；有效矩阵秩至多是保留坐标数，也不能推出普通 LoRA 的学习子空间随训练永远固定。§4.1/Table 1 自测 LLaMA3-8B 两臂同 56.62M 可训练参数、4×A100/ZeRO-2，八项测试平均 LoRA 86.78→DropLoRA 87.61；只采用此对照。固定 [v1 PDF Table 1](https://arxiv.org/pdf/2508.17337v1#page=5) 也有相邻 DoRA 的无效 881.27%，不猜正确值或据此排名。同名义参数不是同有效秩、训练墙钟、算子开销或统计等价；训练掩码与可合并的固定低秩产物分开。[Ch30 的训练费用与适配容量](../../../../books/part-04-training-system/30-lora.md#L149) 不据这个切片改默认。

### [Gemini 2.5 Flash Image 正式预览](https://developers.googleblog.com/en/introducing-gemini-2-5-flash-image/)

[08-26 官方 API changelog](https://aistudio.google.com/docs/changelog#08-26-2025)确认公开预览，[App 公告](https://blog.google/products-and-platforms/products/gemini/updated-image-editing-model/)是同日另一个界面，同家族计一次。API、AI Studio、Vertex 的厂商发布稿列明多图条件与局部修改；Gemini 2.0 Flash 已有原生图像能力，因此新增是这版的可调用条件与接口，而非首次图像编辑。发布稿的 1,290 output tokens／图是当时计价口径，不由此推多轮状态已持久、延迟等价或编辑质量保证。可见标识和 SynthID 分开，不把厂商水印说明当检测准确率或攻击耐受证明。更早试用和 09-26 模型卡均不移入本日。仅保产品接口历史，不改 [Ch24 多模态生成机制](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。

### [DeepSeek V3.1 制品配置修订](https://huggingface.co/deepseek-ai/DeepSeek-V3.1/commit/9e6c48c3fa6bb3e1cf684675dc02e813ca45d20f)

Chat 与 [Base](https://huggingface.co/deepseek-ai/DeepSeek-V3.1-Base/commit/d3d4eafdc470de44bbf6f0a74f852eb522357be8) diff 都只改 `README.md` 与 `config.json`，新增 `quantization_config.scale_fmt: ue8m0`，原 `weight_block_size` 不变；说明将格式明确到权重及激活的 scale，并建议 `mlp.gate.e_score_correction_bias` 以 FP32 加载和计算。范围是解读与加载的两个独立约束，不是将整个模型改成 FP32、增加一条新的量化精度、发布权重或实证后端加速。作者原帖已有 UE8M0 说明，修订使格式可由配置显式读取；消费端是否遵守及具体后端数值/工具链支持未测。对具体制品建议核对版本、格式和精度，而不改变 [Ch49 执行路径](../../../../books/part-05-inference-system/49-tensorrt-llm.md)或 [Ch21 路由机制](../../../../books/part-02-model/21-moe.md)。

### [TMA-Adaptive FP8 Grouped GEMM v1](https://arxiv.org/html/2508.16584v1)

New #5。§2–3/Fig. 2：残块通过描述符选择、分段读写和对齐管理处理，不是让 TMA 不再要求对齐；`block_N` 仍限 64 的倍数。H800/PyTorch 2.6/CUDA 12.6，对比 Triton 显式 padding 加 DeepGEMM，随机组尺寸，总 M 8K–64K、4–32 组；全文 1.7–20.4% 是该组合算子链的加速，不是模型端到端。只在测试形状上实证有效元素 bitwise 一致；分支、描述符选择与随 N 变化的残块回写仍付费。仅报告 [Ch49 形状与执行路径](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L51)的一例，不推未测试的小 decode 组或其他代际 GPU。

### [Equinox v1](https://arxiv.org/html/2508.16646v1)

New #46。§§3–6 分开加权 token 与体验、吞吐与设备利用率；部分量事后才知道，调度前用预测器估计。§7.1/7.4/Table 1 是 A100 80GB/Llama-2-7B 的合成负载臂，VTC 单模型预测的最大积累服务差 3,344.00，反高于原 VTC 1,505.13；同表换 MoPE 后 1,390.00，Equinox+MoPE 为 865.62。差值是作者定义的加权服务，不能当 Jain 指数、端到端时延或 SLA；8×A100 40GB/Llama-2-70B 的真实数据回放另计。预测器训练和偏差、计数权重、调度开销与负载漂移均要独立核。[Ch56 工作负载与公平调度](../../../../books/part-05-inference-system/56-inference-scheduling.md) 不改成单一预测器默认。

### [Systematic Characterization of LLM Quantization v1](https://arxiv.org/html/2508.16712v1)

New #93。§§4、7、8.1/Fig. 10：TensorRT-LLM 的量化方案在给定输入输出、QPS、硬件和精度下比较；单卡 Llama-2-13B 的 H100 80GB／A100 40GB 切片不是固定硬件只改量化，A100 不跑 H100 的 FP8 路径。作者的 H100/A100 的基准数据源池分别有 277/172 点，每个预测拟合按任务另分；H100 同域且排除 HumanEval 可报 14.9% MAPE，混用 H100 与部分 A100 任务后测 A100 ShareGPT 为 73.1%。后者同时变硬件和任务，不能拆出纯硬件因果；telemetry 的每 token 能耗不等全机插座能耗，不能推线上容量或质量默认。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)只保量化、kernel 和负载同验的原则。

### [Interpreting the Effects of Quantization v1](https://arxiv.org/html/2508.16785v1)

New #126。§4.5/Fig. 4、§7 在 BoolQ 激活上比较相同模型的 4/8-bit 与全精度，统计各层相关度 ≥0.8 的神经元对。Phi-2 的全精度/8-bit 为 907,352/748,867，Llama-2-7B 则为 21,644/24,124；各自对照方向相反，总对数不能跨架构直接比较。相关代理不是逐神经元因果，也不证明真的可剪；单 token 任务欠缺长输出行为验收，位宽之外还有具体量化方法及校准条件。无实际费用/剪枝部署对照，不改 [Ch66 评价证据边界](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L203)。

### [Retrieval Capabilities Scale with Pretraining FLOPs v1](https://arxiv.org/html/2508.17400v1)

New #441。§3.1–3.5/Fig. 1：MPT checkpoint 后都做 MS MARCO 对比微调，BEIR 以精确余弦检索、nDCG@10 测试；微调和评估都截到 128，未对每个规模各搜超参。125M/1.5T tokens 与 1B/25.2B tokens 平均检索成绩接近，但作者用 `6·参数·tokens` 的训练计算近似，二者明显不是等 FLOPs，更不是等 serving 延迟。只表明参数与数据预算可换，且线上检索好不等 ICL 或后续生成好；预训练、微调、索引与线上重排分别计费，不改 [Ch7 Scaling Law](../../../../books/part-01-worldview/07-scaling-law.md)或 RAG 选型默认。

### [HERO v1](https://arxiv.org/html/2508.17588v1)

New #534。§3 与 §4/Table 1 在连续去噪步外推缓存特征，另一层只刷新一部分 patch 对应 token，其余复用旧值；缓存、合并与更长间隔的漂移是代价。A100-80G 上同 Aether 视觉规划，M=2 的报告 FLOPs 14,352.50→8,295.21 T、速度列 1.73×，图像质量均为 64.21；M=3 速度列 1.97×、质量 61.92；不把速度列当成延迟列的逐项精确倒数。FoRA 的 M=2 行速度列更高、图像质量更低，未呈现单向支配。VBench 的局部质量代理不证世界状态正确，另一个几何重建任务也不混用本表分母。[Ch25 世界模型](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)不改状态一致性要求。

### [AdLoCo v1](https://arxiv.org/html/2508.18182v1)

New #820。§§3–4、6/Figs. 1–2：相对固定本地批量与同步法，本地按请求批量与训练器组合调整；超过 `n×max_batch` 才切累积（作者 `n=2`），中间区间继续用受限批量。外层同步步数 `H` 仍是输入，不能写成自适应缩放；调整累积、trainer 组合和通信的得失另算。作者在一张 A100 80GB 上线程模拟四个 20GB 逻辑设备、MicroLlama，对比 DiLoCo 和去掉适应批量、合并或累积的臂，报告 perplexity 曲线差异；没有真实跨 GPU 网络的速度、故障或收敛验证。§5 的通信界以外层 SGD 等假设为条件，不当经验 wall-clock 或任意切换保证。不改 [Ch36 分布式训练](../../../../books/part-04-training-system/36-distributed-training.md)的网络与计算验收。

### [InternVL3.5 v1](https://arxiv.org/html/2508.18265v1)

New #865。[同日作者公告](https://internvl.github.io/blog/2025-08-26-InternVL-3.5/)与论文是同一个家族，公告明确 Flash 权重后发。§§2.1、2.5、3.15/Tables 17–18：patch 选择送向语言端的 256 或 64 token 表示，DvD 把视觉执行从语言设备队列中分离，两者不是同一种优化。发压 16 req/s、语言端 8×A100、38B、896 分辨率，三臂实得 2.71→5.06→10.97 req/s；4.05× 是两项合用对 baseline，不是路由自身收益，也未证明同总 GPU 预算。Table 17 的 8B Overall 80.2→79.8，DocVQA 是 92.3→91.9，不沿用原邻段把总体分混作 DocVQA 的写法；质量、链路、额外视觉 GPU、SLO 与闭环 Agent 效果均不能由该工作点外推。不改 [Ch23 多模态表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)或 [Ch56 调度](../../../../books/part-05-inference-system/56-inference-scheduling.md)。

### [Wan2.2-S2V-14B 正式发布](https://github.com/Wan-Video/Wan2.2#-latest-news)

官方 08-26 发布记录和[模型卡历史](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B/commits/main)共同支持具名制品发布；仓库首批上传早于公告，[Model Studio 中国内地的托管日志](https://help.aliyun.com/zh/model-studio/newly-released-models)也已在 08-25 列此模型，均不当成相同事件。[作者原 PDF 回放](https://web.archive.org/web/20250826140224id_/https://humanaigc.github.io/wan-s2v-webpage/content/wan-s2v.pdf)证明同核心报告至迟于 08-26 22:02:24 BJT 可见，和本次具名发布归同一家族，不称该时刻是首发。论文另有 [arXiv 固定 v1](https://arxiv.org/html/2508.18621v1)，这里只作技术对照，不用 08-26 提交日给 arXiv 事件定日。§3 与 Figs. 5–6：沿用 FramePack，对较早的运动历史使用更强压缩，换取长跨度条件输入；受控反侧只保留良性的物体跨段连贯性定性例。§5.2 的 EMTD Table 1 主要是单人片段，部分指标与其他方法互有胜负，不能代长段或同预算验证。历史压缩会舍弃细节，生成还付缓存、去噪与评估费用。仅记这一公开接口实现实例，不改 [Ch24 生成框架](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)或写实际复现。

### [Seed-OSS 36B 模型卡与模板修订](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/commit/497f1dca95ebdec98e41d517b9f060ee753c902f)

Instruct 与 [Base](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base/commit/866afe247a1b86c297a2343900a6aa63747d2a67)、[Base-woSyn](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base-woSyn/commit/0788e4252b6a1d3a6fa8c3b256354982b592a1bb) 的 08-26 提交组成一次家族修订。三版模型卡替换 ARC-AGI-V2 整行，新增官方 evaluation set、作者称未参与训练的脚注；第一列 50.3→1.16，不可当同协议下模型退化，也不保留旧排序或从脚注推整套无污染。Instruct 对 `thinking_budget == 0` 的续写前缀从开启思考/预算标记改为包含零预算提示并闭合两组标记；两 Base 提交此前没有独立 Jinja 文件，此次新增。除此之外 Instruct 有不少注释翻译，不能把全 diff 当行为变化。没改权重、未运行服务端模板，不声称停止思考的 runtime 保证；部署仍需要对齐模板实际来源、消费版本和良性任务回归。是 [Ch20 生成预算](../../../../books/part-02-model/20-sampling.md)和 [Ch66 参数/人口](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L203)的具体修订实例，不改两章机制。

### [Learn to Memorize v1](https://arxiv.org/html/2508.16629v1)

New #33。§§3–5.3/Table 2 将检索门控、上下文聚合、任务反思写入拆开；离线重用参考策略轨迹，在线臂由当前策略采样。HotpotQA fullwiki 模拟中，以终局 Exact Match 给反馈；Hard/Llama-3.1 的默认、off、on 是 .2478/.1416/.2920，Hard/GPT-4o-mini 的 on 与默认同为 .3274。离线变差不能仅归因分布漂移，当前策略也不普遍获益；在线轨迹、记忆生成与评估的总成本更未配平。不改 [Ch77 记忆职责](../../../../books/part-07-agent/77-memory.md)。

### [Cognitive Decision Routing v1](https://arxiv.org/html/2508.16636v1)

New #38。§§III–VI/Tables I–II 将不确定性等请求特征交轻量策略，选择直接答或较长推理；不等连续动态调度。论文以 Uniform Slow、Neural 路由和置信／长度阈值作对照，Table II 还去除不确定性特征。表 I/II 使用包含专业判断的混合题集，没有单列可复核的良性分项；这里不采用混合总表的准确率或生成量作为一个纯良性效果。尚不能确认路由特征计算、API 条件和复试分母都等价，不把总 token 或其占比直接当 GPU 成本、服务时延或任意领域反例。[Ch56 工作预算](../../../../books/part-05-inference-system/56-inference-scheduling.md)不据此改默认。

### [SSFO v1](https://arxiv.org/html/2508.17225v1)

New #352。§§3–4/Table 1：同一生成器加/不加上下文分别产出偏好对，在训练端改 DPO 目标，不新增在线判别器。Llama-3-8B 的 MemoTrap Span EM 从原模型 73.60% 到基础 SSFO 76.28%、带附加项 78.38%，但 NQ-Swap 中基础 SSFO 81.23% 低于 Context-DPO 的 82.76%；该两臂的偏好来源不同，不作目标函数单变量归因。Span EM 与长回答 ROUGE 是不同测量；标注替换成采样与训练仍付费，不能由服从原文推事实真或来源可信。不改 [Ch76 检索与证据责任](../../../../books/part-07-agent/76-rag.md)。

### [TreePO v1](https://arxiv.org/html/2508.17445v1)

New #463。§§2–4/Tables 1–2：以固定片段为分叉边界复用共同前缀，另在训练对局部/全局分组算 advantage，两个改动分账。同一 More Init Divergence 模型，数学 Major@16 的 sequential 与 `b=2` 为 58.21%/54.67%、采样 6.40/3.65 GPU 小时；`b=8` 为 58.06%、5.05 小时。保留省预算损质量这一反侧；这是同 checkpoint 的采样切片，不把 Table 1 换训练策略或 §4 单 H100 离线效率混作全程同质。树维护、分组相关性及未探索分支都有限制。不改 [Ch33 rollout 与更新](../../../../books/part-04-training-system/33-grpo.md)。

### [Debate or Vote v1](https://arxiv.org/html/2508.17536v1)

New #511。§3/Table 1 与 §4/Theorem 2：比较同模型多响应的直接多数投票和交互后投票；Qwen2.5-7B-Instruct 算术上直接投票 .9900、两轮去中心辩论 .7600，但 CommonSenseQA 分别 .8300/.8567，不能写一律输赢。作者的鞅刻画依赖 Dirichlet–multinomial 更新假设，量是单体均值的正解信念，不等最终投票准确率或外部证据条件。投票与新增通信、生成预算和错误相关性未配平，不据此给所有 Agent 任务定协议。不改 [Ch82 多 Agent](../../../../books/part-07-agent/82-multi-agent.md)。

### [Gaussian World Model v1](https://arxiv.org/html/2508.17600v1)

New #540。§§3–4/Tables 1–2：动作条件化的 DiT 在 3D Gaussian latent 上预测未来，评估用留出动作轨迹，策略则另外消费预测表示。Franka-PnP 对 iVideoGPT 的 FVD 63.2→61.5，不是抓取成功率；RoboCasa 的模仿学习在 50 人工/3,000 生成示范两臂分别验 50 episodes，部分任务反退，不能把下一帧相似度当执行保证。3D 表示准备、渲染、更新与动作误差都需核账；没有独立跨场景或真实安全回归。不改 [Ch25 环境状态](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)。

### [VISA v1](https://arxiv.org/html/2508.17857v1)

New #675。§§3–4/Tables 6–7：相似图把移除 token 的信息聚进保留 token；另一层以文本引导分组选择，选择集和聚合并非同一变量。LLaVA-1.5-7B 的 192-token 臂同逐层压缩，对照 ToMe 与 VTA，TextVQA 52.2→58.0 但 VizWiz 50.8→49.5；128-token 的分组对照另计。注意力选择、建图与合并都付费，特定预设、图像问答和原实现对照不等线上 latency，也不采用格式不齐的 Table 5 行。不改 [Ch23 多模态表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。

### [JSA-RAG v1](https://arxiv.org/html/2508.18168v1)

New #811。§§3–4/Fig. 1/Tables 2–3：训练端的答案条件后验检索器提议 passage，经采样筛选当伪标签更新检索与生成；线上只用先验检索器和生成器。NQ 的 RAG/VRAG/JSA-RAG EM 为 50.52/49.03/51.05，先验检索的 R@1 为 27.58/26.95/29.23；两层指标分开，用 BGE-large/Mistral-7B LoRA，同一数列不保证因果。无金标的 passage 评价参考含 GPT-4o 选择，且候选池、采样/索引成本与方差同预算未证明；原文相对提升文字不代原表。附录 Table 8 仅在 OR-QuAC、batch 1 的 10 次迭代报告 JSA 约 29–30 s、RAG 23 s，不等 NQ、整训或在线成本。不改 [Ch76 检索责任](../../../../books/part-07-agent/76-rag.md)。

### [MMTok v1](https://arxiv.org/html/2508.18264v1)

New #864。§§3–4/Table 7 将视觉覆盖和文本对视觉的覆盖共同用于剪枝；文本先验或二次扩写出错时也可删掉关键证据。单 H100、LLaVA-NeXT-13B，POPE 人口的累计耗时 1,705→913 s，F1 86.22→85.11；六任务累计是 15,204→7,768 s，与 POPE 不是一项。相同 160 上限下 VisionZip 为 7,551 s，六任务归一化均分 89.6%，MMTok 为 93.7%，以较小速度差换质量；单看保留 token 不批吞吐。未验证扩写调用总费、任意输入与线上并发。不改 [Ch23 视觉 token 表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。

## 5. 缺口与下一步

**复核记录：** [A/B 批](../_sources/daily-20250827/INDEPENDENT_EVIDENCE_20261124.md)和 [C/D 批](../_sources/daily-20250827/INDEPENDENT_CD_SOURCES_20261124.md)覆盖 34 项实际证据和 Books 处置；[非作者读回](../_sources/daily-20250827/INDEPENDENT_DAY_READBACK_20261124.md)确认回写及日期分母。DashboardQA、DropLoRA 与撤回/修订保留原反侧。

**本窗终态保留项：** §2 标为“受阻”的历史入口（不含混元）只有具名单项或不完整目录。按[独立核实的实际来源停点](../_sources/daily-20250827/INDEPENDENT_CD_SOURCES_20261124.md#真实日频停点)，只在取得可读目标日目录或日期可定位的具名官方原件时定点重开。隔离的缺口不用于正面证据、Books 或无遗漏断言。混元仍待用户解除停查；不替代、不绕行、不使用 Catchup。

## 6. 复核

复核者：Avicenna（原榜及首批准入）、Boyle（A/B）与 Newton（C/D、来源及独立终验）。

结论：通过

[日级验收](../_sources/daily-20250827/INDEPENDENT_DAY_READBACK_20261124.md#day-通过来源小修已读回)读回 34 家族／证据段、30 个精确 arXiv 版本及可定位的机构事件；对作者更正、来源终态和 Books 判断逐项闭合。未恢复的历史子流及受限结论保持隔离。

作者机器校验：V3 结构、34 个候选与 34 个证据段、30 个精确 arXiv ID/原榜位、本地链接和空白检查通过。只检查结构与一致性，不替代独立语义复核。
