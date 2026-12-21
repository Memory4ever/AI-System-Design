# Daily Research — 2023-10-10

**规范：** V3
**窗口：** 2023-10-09 ～ 2023-10-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T09:45:15Z

## 1. 结论

把成本移出推理关键路径并不保证各工作点都获益。LCM 的少步画质、RECOMP 的证据压缩与 Wanda 的结构化稀疏对照都保留反侧。29 个家族已有必要证据与独立复核，含八项重要修订、两个工程家族与三处已独立写后通过的 Books 差额。源窗缺失的历史页只作定点保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 条按 UTC 半开窗过滤无条目；实取[四个同窗的历史 Research API 响应](../_sources/daily-20231010/DISCOVERY.md#同期官方目录增量)（两个默认、两个专题），只见 DALL·E 3、GPT-4V 等旧项；10-10 捕获另作旁证。 | 受阻 | 只关闭实际响应、首屏和 RSS；仍缺其它分页及当时未入索引的官方原文，仅在同期分页或具名定时技术叶出现时重开。 |
| SRC-ANTHROPIC | [10-12 同期 Research 快照](https://web.archive.org/web/20231012153844id_/https://www.anthropic.com/research)实际正文顶部相邻条目为 10-05 两项及 10-04 一项，无本窗题录。 | 已检查 | 限该快照的当时 Research 公开切片。 |
| SRC-GOOGLE-AI | [DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)穿过 10-09；三张目录卡与确版 DOI 分开；Google Research 找到本窗 SANPO 原发，作范围排除。 | 受阻 | 三张卡的同期正文公开性未证，Google Research 的历史目录未闭。 |
| SRC-META-AI | [10-12 Research](https://web.archive.org/web/20231012183500id_/https://ai.meta.com/research/)与 [10-04 Blog](https://web.archive.org/web/20231004140244id_/https://ai.meta.com/blog/)正文已得；后者核到 Llama 2 更新等窗外内容。 | 受阻 | Research 门户卡片不是全量带日期的 FAIR 目录，Blog 仅有前侧。 |
| SRC-QWEN | 主仓四次公开推送及一条未合并拼写 PR；六个托管模型历史共 221 条，窗内 14 条 Git 时钟，两个 VL 仓均为 0。GitHub 07Z 独立定日，见 §4。 | 受阻 | 已核主支与六个制品切片；Git 时钟不代模型仓发布，未取得同期博客或可定日托管原件。 |
| SRC-DEEPSEEK | [11-07 历史回放](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)正文是 DeepSeek Coder；本窗目标 org/repo 推送、发布扫描无命中。 | 受阻 | 捕获晚于窗口，不用它证明机构 10-09 没有制品。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)所返 26 个日期最早为 2024-05-29；有本窗初次媒体会/内测产品线索。 | 受阻 | 原公告或公式、评测配置等同期原始技术证据未恢复；不采宣传口径。 |
| SRC-TENCENT-HUNYUAN | 本批按协调暂停，未访问。 | 受阻 | 仅用户解除暂停后恢复；不把暂停写成无命中。 |
| SRC-ZAI | [ChatGLM2 11-05 仓库回放](https://web.archive.org/web/20231105174740id_/https://github.com/THUDM/ChatGLM2-6B)已实读；本窗 ChatGLM/2/3 与 GLM 样本仓事件无命中。 | 受阻 | 仓事件不代机构历史发布目录；Paddle 预缓存是第三方配套。 |
| SRC-BYTEDANCE-SEED | 现 [2023 官方论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true)以 US locale 实取 11 项 / 无下页，BJT 09-09 与 10-20 夹窗，本日无条目。 | 受阻 | 现代回填已经读完，不代当时发布账；只在取得同期可枚举资料或当日具名定时原文时重开。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)仅可见 2026 日期；PaddlePaddle/ERNIE 本窗新建 PR 查询无命中。 | 受阻 | GitHub 查询不覆盖已有 PR 更新或当年官方研究发布。 |
| SRC-XIAOMI-MIMO | [MiMo 首代公开模型](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base)对象于 2025-04-29 23:41:27Z 建立，[团队报告](https://arxiv.org/abs/2505.07608v1)随 2025 年项目发布。 | 不适用 | 排除的是已登记 MiMo 项目及该来源，不推断小米其它团队。 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)实取现代条目，本页可解析日期最早 2025-10-27。 | 受阻 | 缺可穿越本窗的官方研究/博客历史目录。 |
| SRC-ARXIV | [同期 CL/LG 三栏](../_sources/daily-20231010/DISCOVERY.md#12-19-续查同日完整子榜与精确修订)合并 141 个 New/Cross、94 个 Replace；AI 当日头部 25/62，聚合 cs 25/314，另据登记集按相关主题补筛确版。 | 受阻 | 仅关闭实际查询和可确认事件；AI 尾段与其余分类同期 Replacement 仍需原榜分页或同等历史原件。 |
| 表外：[PaddleNLP](https://github.com/PaddlePaddle/PaddleNLP) | 本窗公开合并的量化线性 LoRA、外载 ChatGLM 预缓存、GPT-3 cache/mask、分支 MoE trainer 改动定位至实际合并件。 | 已检查 | 仅定点同事件，非通用发布或 ERNIE 新模型证据；未运行。 |
| SRC-OPENREVIEW | LCM、FIRE、[RECOMP](https://openreview.net/forum?id=mlJLVigNHp)、[Constrained RLHF](https://openreview.net/forum?id=gkfUvn0fLU)及后批五个同题 note 的历史公开字段均为北京 10-14；FFM/CoNLI 当前论坛验证未取得带日附件。 | 受阻 | 只在具名固定到窗前的确版影响本窗独有证据时重开；当前题录不代早件。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Latent Consistency Models v1](https://arxiv.org/html/2310.04378v1) | 2023-10-09 | 将 CFG 纳入 latent 终点映射的蒸馏，用跨步跨度和 teacher solver 换少步质量，但有过大跨度反侧；2+2+3=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 离散 guided 配对](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#lcm-guided-discrete-pairs)，已保存并独立写后通过。 |
| [RECOMP v1](https://arxiv.org/html/2310.04408v1) | 2023-10-09 | 以固定 reader 的下游效用训练摘要和空材料分支，而非单凭摘要相似度；2+2+2=6 | 标准完成 | 仅报告：证据压缩由 Ch75、reader 条件的检索净收益由 Ch76 承担；这组局部对照不改保真要求。 |
| [DSTI v1](https://arxiv.org/html/2310.04361v1) | 2023-10-09 | 转换既有 dense FFN 时，把稀疏微调与输入相关的专家数分开控制，改变 ReLU encoder 分类的算量/质量工作点；2+2+2=6 | 标准完成 | 仅报告：Ch21 可变执行预算的局部对照；没有可采用的真实墙时或 decoder 服务结论。 |
| [Constrained RLHF v1](https://arxiv.org/html/2310.04373v1) | 2023-10-09 | 以独立评价定位代理的转折点，再把复合奖励分量改成约束而非固定加权一直推高；2+2+2=6 | 标准完成 | 仅报告：Ch31 的独立效用校准边界保留；单任务两代理不能给通用阈值或安全承诺。 |
| [Language Agent Tree Search v1](https://arxiv.org/html/2310.04406v1) | 2023-10-09 | 给带真实观察的搜索树加入语言启发式与失败反馈，消融区分局部作用及预算依赖；2+2+2=6 | 标准完成 | 仅报告：Ch79 的节点支持、启发式及最终验收分工已有承载；作者不是同服务预算的净收益证明。 |
| [FIRE v1](https://arxiv.org/html/2310.04418v1) | 2023-10-09 | 用当前 query 的可见位置给相对距离定标，让测试长度扩大仍落在训练所用函数输入域，并以短窗阈值保原距离；2+2+3=7 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` [Ch13 逐 query 相对偏置](../../../../books/part-02-model/13-position-encoding.md#fire-query-relative-bias)，已保存并独立写后通过。 |
| [Why Do We Need Weight Decay v1](https://arxiv.org/html/2310.04415v1) | 2023-10-09 | 将 decay 的优化日程效应与验证正则分开，并给出 BF16、LR 与长上下文的受限稳定性边界；2+2+3=7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 decay 与 BF16 稳定性](../../../../books/part-04-training-system/28-pretraining.md#weight-decay-bf16-stability)，已保存并独立写后通过。 |
| [Amortizing Intractable Inference v1](https://arxiv.org/html/2310.04363v1) | 2023-10-09 | 不直接选最高分文本，而对有限目标分布训练摊销 sampler，可利用后缀约束且保多解；2+2+2=6 | 标准完成 | 仅报告：没有完整后验校准或相同生命周期成本，不能替换 Ch20 的采样与验收边界。 |
| [Wanda v2](https://arxiv.org/html/2306.11695v2) | 2023-10-09 | 重要修订，不重复评分；新增 2:4 实际工作点与稀疏后适配反侧。 | 深入完成 | 仅报告：Ch49 的 kernel／完整请求及质量预算分账。 |
| [PriDe v3](https://arxiv.org/html/2309.03882v3) | 2023-10-09 | 重要修订，不重复评分；新增模型、格式与同留出集的循环置换对照，逐题口径父版已有。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 固定候选与逐题得失](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型比较先固定候选池适配程序再看逐题得失)。 |
| [MaskDM v3](https://arxiv.org/html/2306.11363v3) | 2023-10-09 | 重要修订，不重复评分；撤下旧隐私主张及评价，扩展分辨率质量/预算对照；高遮蔽不稳是旧反侧。 | 深入完成 | 仅报告：Ch24；不是安全保证或通用训练日程。 |
| [DragDiffusion v4](https://arxiv.org/html/2306.14435v4) | 2023-10-09 | 重要修订，不重复评分；新增 benchmark、条件保持支路和反演深度反侧。 | 深入完成 | 仅报告：Ch24；不以代理给内容保真/通用净加速。 |
| [CARTIER v2](https://arxiv.org/html/2307.11865v2) | 2023-10-09 | 重要修订，不重复评分；扩对象/定位对照与单实机演示，区分离线地图和执行。 | 深入完成 | 仅报告：Ch26，无真实闭环普胜或安全性证明。 |
| [Critical Initialization v4](https://arxiv.org/html/2111.12143v4) | 2023-10-09 | 重要修订，不重复评分；新增 ResNet-BN 反侧和小型 ViT 架构相图。 | 深入完成 | 仅报告：Ch28，初始化诊断不代完整训练稳定。 |
| [SGD + decay low rank v5](https://arxiv.org/html/2206.05794v5) | 2023-10-09 | 重要修订，不重复评分；以权重复用次数统一梯度秩界，保留 SGD 和范数假设。 | 深入完成 | 仅报告：Ch28，不用于 AdamW、真实压缩或部署决定。 |
| [NeuralMatrix v2](https://arxiv.org/html/2305.14405v2) | 2023-10-09 | 重要修订，不重复评分；撤下摘要通用误差/能效措辞，核对应旧数值及新版测量范围。 | 深入完成 | 仅报告：Ch49，不以跨设备散点授同工作负载的净效率。 |
| [ALBERTA v1](https://arxiv.org/html/2310.03841v1) | 2023-10-09 | 针对非恶意瞬态硬件故障，区分算子出错、影响最终输出和检测后的重算，保留计算少而访存可能大的反侧；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 保护与故障预算](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，不以图像分类注错数据替代实际服务验收。 |
| [Open-Fusion v1](https://arxiv.org/html/2310.03923v1) | 2023-10-09 | 可查询语义附着于不断更新的几何地图，分别验几何重建和语义更新时间；2+2+2=6 | 标准完成 | 仅报告：Ch25/26 已区分状态、语义定位与可执行动作，局部室内结果不建立新控制承诺。 |
| [DiffMAViL v1](https://arxiv.org/html/2310.03937v1) | 2023-10-09 | 视听掩码重建里，减少可见 patch 与变更 batch 分别改变 FLOPs 和设备实际用时；2+2+2=6 | 标准完成 | 仅报告：Ch23 视听表示与 Ch28 训练成本的局部对照；不改变通用遮蔽或 batch 默认。 |
| [Neural PG-RANK v1](https://arxiv.org/html/2310.04407v1) | 2023-10-09 | 在限定候选池直接训练列表效用；同一个打分器转去全库检索后反退，明确两级评价不能互证；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 重排效用与首段召回](../../../../books/part-07-agent/76-rag.md#效用监督落到-retriever-以后第一阶段召回仍要独立检查)。 |

| [LLM-Coordination v1](https://arxiv.org/abs/2310.03903v1) | 2023-10-09 | 同一游戏分别验自配、代理配对和换位，策略排序会逆转；2+2+2=6 | 标准完成 | 仅报告：Ch82 的相异伙伴与观察条件有独立验收；不采人工合作保证。 |
| [Missing Modalities via Parameter-Efficient Adaptation v1](https://arxiv.org/abs/2310.03986v1) | 2023-10-09 | 按缺失组合选择冻结多模态模型的轻量适配分支，对专用训练有局部胜负反侧；2+2+2=6 | 标准完成 | 仅报告：Ch23 管缺失与模态路由；没有新通用降级条件。 |
| [COPRA v1](https://arxiv.org/abs/2310.04353v1) | 2023-10-09 | 把证明验证器的实际状态纳入有限搜索，比较一次生成和主动验证的边界；2+2+2=6 | 标准完成 | 仅报告：Ch79/80 已承载候选、可回退状态与独立验收。 |
| [CoNLI v1](https://arxiv.org/abs/2310.03951v1) | 2023-10-09 | 用实体级补充句级漏检，并将检测效果与重写效果分开；2+2+2=6 | 标准完成 | 仅报告：Ch66 区分 judge 与独立效用；局部实验不认证事实保真。 |
| [Thought Propagation v1](https://arxiv.org/abs/2310.03965v1) | 2023-10-09 | 生成并求解类比问题后再向原问题传递计划，递归深度的边际收益与 token 成本分开；2+2+2=6 | 标准完成 | 仅报告：Ch79 的过程先验与预算分账不变，生成类例不算独立事实。 |
| [Fast and Forgetful Memory v1](https://arxiv.org/abs/2310.04128v1) | 2023-10-09 | 以可并行聚合的带衰减状态替代串行 RNN 路径并测消融反侧；2+1+2=5 | 标准完成 | 仅报告：Ch22 已有固定状态、显式历史和遗忘取舍。 |
| [Hard-Attention Encoder Languages v1](https://arxiv.org/abs/2310.03817v1) | 2023-10-09 | 理论上区分只读一个赢家和对同分赢家取平均的固定 encoder 表达能力；2+1+3=6 | 标准完成 | 仅报告：Ch14 的读取规则与表达边界不改；不外推为普通 causal softmax。 |
| [Qwen 词表扩展示例](https://github.com/QwenLM/Qwen/commit/cbfaada8deed6377edc7ae45ca3b8cb69a6ee4d7) | 2023-10-09 | 公开示例将额外普通词条与保留的特殊 ID 分开；同族固定 tokenizer 版本可解释为什么不能从新表长度重排特殊 ID；2+2+1=5 | 深入完成 | 仅报告：Ch11/12 的 ID 到权重行、特殊 token 与词表迁移的接口不变。 |
| [PaddleNLP 量化 LoRA 与缓存接口](https://github.com/PaddlePaddle/PaddleNLP/pull/7138) | 2023-10-09 | 同窗公开的权重低比特与适配器独立路径、跨片导出约束，以及两项缓存接口修正，分开验证表示、加载和真实算子；2+2+1=5 | 深入完成 | 仅报告：Ch30/45 已有部署与状态兼容边界，不根据补丁签字运行质量。 |

## 4. 证据与知识整合

### [Latent Consistency Models v1](https://arxiv.org/html/2310.04378v1)

§4.1–4.3 让 latent 上同一 guided PF-ODE 轨迹两时刻映向同一终点，student 条件显式包括 CFG 强度；teacher 的 solver 仍用于构造跨 `k` 个时标的训练配对，不是部署每次都跑 teacher，也不等推理步数。§5.1 表 2（768×768、LAION-Aesthetic-6.5+、`ω=8`、LCM 用 DDIM 配对 `k=20`）2 步 FID `16.32` 对 DDIM `77.26`/Guided-Distill `30.70`，8 步 LCM `14.97` 反而不如 DPM `14.08`；1 步 LCM `34.22` 明显退于自己的 2 步。§5.2 中 DDIM `k=1` 收敛慢，`k=50` 又有较大求解误差，DPM 系对大跨度更耐受；较高 guidance 的 CLIP/FID 不同向。不把 32 A100 GPU-hours 蒸馏开销或不同方法的步数变成同硬件端到端倍率，不重收后续 LoRA 权重事件。

[早公开页与确版论文](../_sources/daily-20231010/DISCOVERY.md#早稿和目录边界)须分开：窗前项目页已介绍机制与展示，表 2／图 3–4 的受限定量原证仍按本窗 v1；不把已呈现的概览、回填链接或权重报作新事件。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 离散 guided 配对](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#lcm-guided-discrete-pairs)已在 Diff-Instruct 后、sCM 前保存一段。只补 latent CFG 配对及求解器/训练跨度两端取舍，不复写 sCM 的导数或 AdaSDE，也不采用净部署倍率。独立写后通过，见 §6。

### [RECOMP v1](https://arxiv.org/html/2310.04408v1)

§§2–3 分开检索、抽取/生成压缩及终端 LM。生成器的教师摘要由指定 reader 的参考目标/下游表现选，劣于无增广可用空摘要作训练标签；这不是部署有参考答案，也不等于跳过上游检索。§5 表 2 的 Flan-UL2 20B、NQ 同口径下，top-5 原文 660 证据 tokens/39.39 EM，生成式压缩 36/37.04；排除 ICL 示例 token。HotpotQA 同列 684/32.80→64/28.20；§6 表 4 生成式摘要手审，HotpotQA 的模型摘要仅 67% 完全忠实。减少 reader 证据 token 未计压缩器在线成本，不承诺全流水线净速或证据无损。比较了实际 [Ch75 压缩保真](../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制) 与 [Ch76 reader 净收益](../../../../books/part-07-agent/76-rag.md#扩库与缩库都必须回到指定-reader-的净收益)，留作可核的历史局部对照，不建立第二处 owner。

### [DSTI v1](https://arxiv.org/html/2310.04361v1)

§3 在已有 dense checkpoint 上以中间激活稀疏微调、再分组 FFN、最后训 router；动态 `k` 不是部署删除权重，而是按相对 expert 分数决定实际执行集合。§4 图 1 对照为同 checkpoint 的 BERT-base ReLU 情绪分类、128 experts、三随机种子，报告计算量/准确率，图 2 显示层和样本执行量不统一。未拿后续修订的大模型/模态或原版作者文字中的实时加速断言填充本窗。对照 [Ch21 可变专家预算](../../../../books/part-02-model/21-moe.md#从固定-top-k-到受总预算约束的-variable-k)的预算与语义分工；仅报告这组早期实证，实际 dispatch、尾延迟和转换成本仍需测。

### [Constrained RLHF v1](https://arxiv.org/html/2310.04373v1)

§§3–4 在 GPT-2/DailyDialog 用 METEOR 与 RoBERTa 意图作为不同代理；根据独立评价找转折点，尝试将代理值设目标或限幅，与只在固定权重和 KL 上调参分开。§5.1 图 5.4 的单次运行内 Nelder–Mead 校准仍查询评价、使用训练步数而非墙时，不能说不需外部目标；§6 又明确原始 primal–dual 的末步参数不保证鞍点。该工作不证明人格偏好、安全、跨领域真实 reward 或通用阈值，不将局部训练规模当净开销。[Ch31 RLHF 的代理边界](../../../../books/part-04-training-system/31-rlhf.md)已有问题分工，这份局部阈值与调参边界留日报。

### [Language Agent Tree Search v1](https://arxiv.org/html/2310.04406v1)

§4.2 把动作和真实返回存进树节点，用 LM 启发式选分支、把终局值回传，失败反思在后续尝试读取。§5.1/5.4 表 2/5 的 HotpotQA（GPT-3.5、ReAct、默认展开五子节点、至多五十轨迹），完整 EM 0.61，去启发式 0.37、换 DFS 0.42、去反思 0.56；相同论文上 CoT 配置与 RAP 均 0.60。不能将合并更多条件的 0.71 归于单个组件，也不能将固定最大轨迹号称配平实际模型/检索调用、token 或墙时。只采用良性问答对照，不引入真实站点自主执行或代码复制。[Ch79](../../../../books/part-07-agent/79-planning.md)已区分候选生成、代理择优、独立终局与预算，不另写通用搜索配方。

### [FIRE v1](https://arxiv.org/html/2310.04418v1)

§§3.1–3.3 式 (2)–(4)：因果位点 `0<j≤i` 时让 bias MLP 读 `ψ(i−j)/ψ(max{L,i})`；较长 query 的位置网格变细，不要求先定一个部署最大长度，短窗仍用稳定分母。定理 3.1 是给定有限 `L0`、存在参数可表示列出的 T5/ALiBi/Kerple/Sandwich bias，不是一次训练能覆盖所有长度、也不含 RoPE 的旋转算子。§4.1 的 125M/350M C4 预训长度 2,048；§4.3 表 10 则是 125M 另在 NarrativeQA 8,192 微调后，无后续调参测至 32,768，FIRE/Kerple 的该长度 token-overlap F1 `9.417/9.010`。不能把该结果叫未在任务上微调或准确检索保证；§4.2 表 1 的 base GovReport FIRE `16.31` 低于 RoPE-PI `16.86`，不能用总体均值抹掉。未核推理 kernel、硬件与服务成本，不从位置输入有界推出 Attention 算量下降。

`MODEL-POSITION-ENCODING` 是唯一 owner：[Ch13 逐 query 相对偏置](../../../../books/part-02-model/13-position-encoding.md#fire-query-relative-bias)接在 LaMPE 的全输入共享映射之后、位置验收之前。只补因果行的分母和短行阈值，保留留出长度/任务反侧，不在 Ch22 重写位置算子。独立写后通过，见 §6。

### [Why Do We Need Weight Decay v1](https://arxiv.org/html/2310.04415v1)

§4 图 4–6 的 GPT-2-124M/OpenWebText 对照把训练 loss 与验证 loss 分开：同样的训练 loss 下未见这组 decay 提供额外验证差额；`10×` cosine LR decay 有受益，恒定 LR 对照没有。图 7 / App. C 图 18（同模型、1,024 context）里 LR `0.001` 的无 decay BF16 组出现三种子后期发散，FP32 对照稳定；降低 LR 到 `0.0006` 可避免发散但训练 loss 较差，原 LR 配 decay 是本设置另一选项。不由 BF16 指数位宽或权重范数代理证明所有失稳同因；不能引用摘要的全域否定显式正则，或把更小训练 loss 当独立泛化/生产保证。没有复现实验，不外推未比对的模型、硬件与训练预算。

`TRAIN-PRETRAINING` 的 [Ch28 decay 与 BF16 稳定性](../../../../books/part-04-training-system/28-pretraining.md#weight-decay-bf16-stability)已写到既有 Weight Decay 稳定性小节，位于 sharpening 的匹配运行约束之后、Huber decay 分支之前；不重复 AdamW 更新式，不将该反例归为统一失稳机理或默认配置。独立写后通过，见 §6。

### [Amortizing Intractable Inference v1](https://arxiv.org/html/2310.04363v1)

§3.1–3.3 把需生成的中间段视为 `p(Z|X,Y)`，不同于只给前缀的左到右生成；用已有 LM 对完整路径的未归一分数作目标，训练生成完整序列的终止概率与目标质量成比例，而非最大化单条路径得分。理论拟合依赖容量与训练探索覆盖，不宣称实际恢复真后验。§4.2 表 2 的 GPT-2 Large/ROCStories（900 适配、100 未见评估、五次），GFlowNet 的 BERTScore `0.184±0.004`、SFT `0.094±0.007`；是对参考中间句的相似度，不是分布校准或事实验收。§6 明说不直接改善 LM 知识，适配、离线 teacher 评分和反复采样仍付费。实际 [Ch20 学习采样参数](../../../../books/part-02-model/20-sampling.md#从固定processor到学习采样参数)是冻结基座之上的在线控制，此处另训练条件 sampler，不混成同一接口；仅报告早期任务级比较，不证明任意约束、规模或后验都可廉价复用。

### [Wanda v2](https://arxiv.org/html/2306.11695v2)

在 [v1](https://arxiv.org/html/2306.11695v1) 的既有权重×激活分数之外，采用 v2 新加的 65B A6000 batch-1 2:4 CUTLASS 线性层 1.54–1.63×，与独立披露的 7B 312→251 ms 分开；表 6 的 2:4 零样本分数 48.53→56.19 仍低于稠密 59.99，恢复训练需付费。不能把实际 kernel 加速归于 Wanda 评分器，或由零权重批准不具结构支持的 kernel。仅报告，见 [Ch49 稀疏执行合同](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份)。

### [PriDe v3](https://arxiv.org/html/2309.03882v3)

[此前材料](../../09/09/README.md)已解释位置先验，[v2 Appendix F](https://arxiv.org/html/2309.03882v2#A6)已有逐题改对与改错。v3 §§2.4、4.3/Table 6 扩展模型/格式，并把 PriDe 和循环置换放在**同一留出集**上。MMLU/Llama-7B 的 PriDe 单跑改答 27.2%，只在该子集中有 25.6% 改错、30.7% 改对；循环置换的改答覆盖 50.6%，该子集分别为 21.3% 和 40.7%，子集不一样，不能直接用这些比例宣称普遍提升。表注声称没有错→错而实际该行印 43.7%/38.1%，不采用这句表注或其排除前提。GPT-3.5 的去标签 ID 分布反侧在 v2 已有，不重算。校准和多次求值仍付费，保 Ch66 现有配对验收位置。

### [MaskDM v3](https://arxiv.org/html/2306.11363v3)

v3 移除 [v2](https://arxiv.org/html/2306.11363v2) 的隐私表述与对应实验；v3 §4.3 Tables 2–4/Fig. 5 扩展 64/128/256 像素下的比较，并非三种分辨率都首测。Table 3 的 128² CelebA 对照在表列均为 102M 参数时，Baseline/MaskDM-B 的 FID 为 12.96/6.83；不是同训练费用或线上净速。Appendix C 的 90% 遮蔽时 batch 128→2048 仍发散、较保守配置较慢，父版 Appendix D.1 已有，仅作反侧。不同分辨率的采样、训练预算与架构不可混比，报告不沿用隐私、通用最优比例或相同成本的说法。

### [DragDiffusion v4](https://arxiv.org/html/2306.14435v4)

不同于 [v3](https://arxiv.org/html/2306.14435v3) 的质性展示，v4 §§3.4、4.2–4.6 增加保持对应的分支及 DragBench。Fig. 6 上随反演变深 IF 下降、目标距离先改善再反退，30–40 只限该扫描。DIFT 负责估对应点，LPIPS 负责相似度，两者都不是严格像素保留；LoRA、反演、优化、重生成全计费。仅报告 [Ch24 条件影响取舍](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从修改范围走向条件影响的控制)的历史工作点。

### [CARTIER v2](https://arxiv.org/html/2307.11865v2)

相邻 [v1](https://arxiv.org/html/2307.11865v1) 已有仿真，v2 加入 NLMap 比较及单个实机证明例。表 I 对话/GPT-4 的 ObjectDepth 1.20 m 对 NLMap 2.11 m，指标同时含选物和地图定位误差；文本匹配另由人校同义/共址，VLMaps 不是同类文本输出。实机先遥操作录图，不证明未知场景闭环或安全。只留 Ch26 的观察－目标－动作分工对照。

### [Critical Initialization v4](https://arxiv.org/html/2111.12143v4)

[v3](https://arxiv.org/html/2111.12143v3) 的 partial Jacobian 主张不重复，v4 Appendix B/C 切出 BN 残差反侧及 24 层 ViT 的 Pre/Post-LN、MLP 开关与纯 attention 对照。初始化 χ 的相图只说明该架构配方的传播敏感性，不能从约 1 的局部诊断批准真实 decoder 的长期训练或一套可移植权重尺度。仅报告 Ch28。

### [SGD + decay low rank v5](https://arxiv.org/html/2206.05794v5)

[v4](https://arxiv.org/html/2206.05794v4#S3) 以 ReLU/卷积推近似界，v5 §§2–3 把参数矩阵经 `m_l` 个向量消费者的假设单列，并给每个样本梯度秩不超过 `m_l`。长期近似界仍要求正则化 mini-batch SGD、`μλ<0.5`、相邻范数比趋一；复用或大 batch 会增界。只报告 Ch28 的几何解释，不得从这里批准精确低秩、AdamW 或真实压缩节省。

### [NeuralMatrix v2](https://arxiv.org/html/2305.14405v2)

与 [v1](https://arxiv.org/html/2305.14405v1) 比较，ALBERT/SST-2 的 INT8 `89.76→85.28` 在两个版本均在，不把它说成新测量。v2 的贡献是收窄摘要并以跨硬件 Pareto 标示流量用途，GNN 仅有准确率对照；旧的统一误差/能效宣传不可延用。Ch49 仅保有明确 kernel、精度、任务的对照，不从不同设备散点组合请求 SLO。

### [ALBERTA v1](https://arxiv.org/html/2310.03841v1)

§§III–V、Fig. 11/13。仅核非恶意计算瞬态故障的防护：先区分某层翻转与最终分类变化，再在浮点误差基线下分别验检测和重跑。DeiT-base 的 Fig. 13 有 3,890 次导致分类 mismatch 的模拟注入，其中 31 次漏检；不是占真实部署请求的故障率。§IV 的目标模型计算开销小于 0.2% 与报告约 26% 的平均额外内存／传输口径不能合成墙钟，末层保护、提前计算和重新执行也消耗资源。只把它当受控 fault model 的证据；不能推广到生产 GPU、计算以外的故障或真实攻击。Ch49 已要求按算子、精度和恢复边界验收，未写 Books。

### [Open-Fusion v1](https://arxiv.org/html/2310.03923v1)

§§III–IV、Table II、Fig.3。给定带位姿的 RGB-D，用 TSDF 更新几何体，再将预训练区域语义与已见 3D 区域关联后服务文字查询。ScanNet 20 个室内场景的语义标签作询问词；对 ConceptFusion，语义更新 0.15→4.5 FPS、f-mIoU .58→.59，mAcc 则 .63→.62。50 FPS 是仅几何重建，不是语义结果或控制回路；实机演示的时间配对丢弃没有 10 ms 内位姿对应的图像且没有真实语义掩码。必须计同步、区域编码和跨时关联，不能从静态结果推动态可达性、闭环或生产端到端延迟。保 Ch25/26 的地图、语义与动作三层。

### [DiffMAViL v1](https://arxiv.org/html/2310.03937v1)

§§3–4.2、Tables 1–2。以加噪的遮蔽 patch 替代单一 mask token，视听表示用重建与对比任务训练；在该模型内部，视频解码 cross-attention 后 FLOPs／平均每 epoch 时间为 .81/.96，加入遮蔽率调度后为 .68/.96，最后动态 batch 为 .68/.82。它把算量下降与设备实际吃满分开。只用论文自实现 MAViL 比较；ESC-50 93.7→93.1 与 AS-20K 35.9→35.8 不能写成逐任务无损。改变 batch 和有效可见输入的训练也影响吞吐之外的优化，未给线上生成质量或 Serving 工况。仅留报告对照。

### [Neural PG-RANK v1](https://arxiv.org/html/2310.04407v1)

§§4–6，Tables 2–4。按 Plackett–Luce 排列采样并用列表排序效用更新同一得分模型；训练仍有候选边界和已监督效用。MS MARCO 的 1,000 候选重排池由 gtr-t5-xl 结果**加标注相关文档**构成，模拟理想首段，在该设置中 SBERT 0.892→0.987 nDCG@10，迁到 8.8M 全库首段则是 0.434→0.416；同一模型在 SciFact 重排也从 .597 降到 .316。不能合为单一提升，更不能拿含金标池分数证明普通线上召回。候选生成、排序采样与评价都付费；已有 Ch76 先测召回、再测重排与最终消费的明确分责。

### [LLM-Coordination v1](https://arxiv.org/abs/2310.03903v1)

§5 Tables 1–2：Overcooked-AI 的 Asymmetric Advantages 中，GPT-4 方案自配 280、PBT 190.1。混配代理下的 LLM-Co/PPOBC 从原位 180/72.6 变为换位 140/178.8。自配与混配的比较对象不同；固定提示轨迹的零标准差不是多种子稳定性，行为模仿代理也不是真人。只保伙伴与角色分开验收的反侧，不增 Ch82。

### [Missing Modalities via Parameter-Efficient Adaptation v1](https://arxiv.org/abs/2310.03986v1)

§3.3、§§4.2–4.3/Table 1：对照缺失位置置零的预训 CMNeXt、独立专用网络，以及冻结底座后按已知组合选 SSF。NYUDv2 仅 HHA 深度输入的 mIoU 5.26/33.49/36.72，MFNet 仅 thermal 则 35.48/53.34/50.89。没有自动感知未知坏通道、适配器热切换或吞吐验证；只留缺失身份、专用质量和共享开销分开的局部证据。

### [COPRA v1](https://arxiv.org/abs/2310.04353v1)

§§3–4、Tables 1–3：受限 Lean/Coq 环境返回实际证明状态，搜索可回退，最终由形式验证器验收。miniF2F 上 GPT-4 一次生成 26/244、带搜索 57/244（至多 60 次模型推理）、ReProver 54/244；回退消融只从 56 到 57，不等整体差额。CompCert 的 76/118 和 Proverbot 98/118 不是全 501 题结果：118 题含 Proverbot 已解的 98 道和另随机取的 20 道。训练、检索和调用预算不同，单推理与单成功证明时长也不同。只保受控数学验证的职责分工。

### [CoNLI v1](https://arxiv.org/abs/2310.03951v1)

§§3–4 Tables 3–5：先按句判定，未检出时以实体级补检；另一阶段才按反馈改文本。FactCC503 GPT-4 macro F1 由句级 0.858 到组合 0.876；QAGS-CNNDM 组合 0.799 低于 oracle 阈值 AlignScore-L 的 0.829。FactCC503 重写后自用 CoNLI 评价 88.27→96.22，ROUGE-L 28.84→28.36；同 judge 改善不是独立事实验证，亦没有同预算推理对照。

### [Thought Propagation v1](https://arxiv.org/abs/2310.03965v1)

§4、Table 1、Figure 5：GPT-4 zero-shot 最短路径的 IO/TP 最优解比例 0.78/0.88，可行解比例都是 1.00。增加第二层类比消耗更多 token，其边际改善小于从无到一层；不等同预算部署，也不是预先验证的检索记忆。保 Ch79 候选、评价和预算分工。

### [Fast and Forgetful Memory v1](https://arxiv.org/abs/2310.04128v1)

§5 Table 1、§6 Table 3/Figures 3–5：可学习衰减的结合累计让训练扫描可并行，在线保持固定状态。POPGym 完整/无衰减均值 0.399/0.333；Figure 3 比较一个 PPO epoch 的前反向，App. G 也有用 Python loop 的循环基线，不是用特化 kernel 达到相同策略质量或 LLM decode 的净速。旧仓已有实现线索，本日只收确版消融以及计算与效果边界。

### [Hard-Attention Encoder Languages v1](https://arxiv.org/abs/2310.03817v1)

§2 假定有限字母表、固定 encoder、依位置与词长的编码和首位线性读出。UHAT 同分选最小索引，AHAT 对全部同分赢家取平均。§3 Proposition 1 给出 UHAT 不能识别的一类 approximate-majority 语言；Theorem 1 给每个 FO(Mon) 句子定义的语言构造对应 UHAT，FO(Mon) 是可接受的一类，不是完整刻画。§4 Theorem 2 给每个指定 LTL(C,+) 计数时序公式构造 AHAT。可见集合相同不表示聚合等价，不是训练收敛、有限精度部署或普通 decoder 的上界。

### [Qwen 词表扩展示例](https://github.com/QwenLM/Qwen/commit/cbfaada8deed6377edc7ae45ca3b8cb69a6ee4d7)

[07Z 的公开 PushEvent](https://data.gharchive.org/2023-10-09-7.json.gz) `32409167393` 绑定示例与扩展脚本：微调分支的新增词表 ID 从保留的特殊 token 后开始，不以扩展后的词表长度重新计算特殊 token。固定模型仓 [早件](https://huggingface.co/Qwen/Qwen-7B-Chat/commit/4f49d06278b0c858e80a62833124730d25ba4953)显示原文件按字典长度分配特殊 ID，子版改为固定 151643 起并过滤额外表的重复内容及 ID 冲突；[后一提交](https://huggingface.co/Qwen/Qwen-7B-Chat/commit/de5bfb782c802c048f75dcbf8af171a2ccacae24)把特殊 token 字符串单列成集合，防止把字符串误同 (ID, token) 元组比较。模型仓时间只用于固定树的证据，不敢断言这两份托管文件在各自提交时刻已公开；本窗以 GitHub 已公开示例为主事件。没有扩权重矩阵、适配新词语义、运行 tokenizer 或模型质量回归的证明，不把 CUDA GC 变更叫作 KV 新协议，Ch11/12 不另写。

### [PaddleNLP 量化 LoRA 与缓存接口](https://github.com/PaddlePaddle/PaddleNLP/pull/7138)

公开归档 `32406151659` 的 #7138 固定 diff 让低比特权重留在原量化线性，叠加独立适配器残差；非并行和列切分的类显式拒绝 `llm.int8`，量化加多片 TP 时禁用合并导出。行切分的影子路径除了还原主输出，还在低秩中间表示上做一次跨片归并；不能仅据小矩阵推出吞吐，亦不授训练数值、所有路径可用。另两项已公开 [#7109 外载缓存](https://github.com/PaddlePaddle/PaddleNLP/pull/7109)与 [#7088 分层缓存](https://github.com/PaddlePaddle/PaddleNLP/pull/7088)独立改 ChatGLM 的前缀可见范围与 offset、GPT 的层级缓存传递与 mask 宽度。它们不等普遍的两个模型前缀可共享、KV 语义兼容或已跑过回归。合并日按[原始事件](../_sources/daily-20231010/DISCOVERY.md#来源停止点)保留，不另作模型发布或框架稳定版。

## 5. 缺口与下一步

无剩余可执行的普通待办。以下是本窗终态保留项，不支持本窗正面证据、Books 或无遗漏断言；只在相应原件可得时重开当项。

- arXiv 的 AI 25/62 后段和其它分类同期 Replacement 没有取回；CL/LG 原榜、具名原版和相邻版本的必要查询已处理。只凭带本窗标题和相应页号的官方榜、同期等效公告、或可独立确认的具名修订原件重开，不用登记总数冒充榜单。CoNLI/FFM 只在前窗可定日的必要原件确实改变比较时复点。
- LCM 早项目页与 RECOMP 早空链接项目已处理；窗前可公开确版连同拟采用表格出现时才重开归属。UniSim、Step-Back、DyST 只见 10-09 机构卡与后到精确 v1，早正文未绑定；仅在具名技术正文能定日本窗时重新判断，不将后到 PDF 倒填。Kimi 的活动线索也仅在同期技术原文、可确日期的官方档案或独立可验证技术报告恢复时重开。
- OpenAI、Google Research、FAIR、Qwen、DeepSeek、Z.ai、Seed、ERNIE、MiniMax 只恢复 §2 缺失的同期技术清单、可枚举分页或具名可定日制品；已见首屏、专题、主支和模型历史不代整站。Anthropic 已闭实际历史切片，MiMo 项目不适用；混元保持暂停，只在用户解除后查，不写零命中。

## 6. 复核

复核者：主对话与 Boyle（各自不复核自己写入的材料，分工见回执）
结论：通过

- [证据与独立回执](../_sources/daily-20231010/CALIBRATION.md)逐批核先前十二个初版、八项相邻版本、新增七个 v1 和两个工程家族。已纠正 PriDe、MaskDM 归因，以及 COPRA 样本偏置、FFM 基线、Hard Attention 定理和 SSF 对照。Qwen、PaddleNLP 只以公开事件和精确代码确认静态接口，不授实跑或性能。
- 复核原榜、确版与 DOI 的交叉身份及日源实际分页，按主题复查设计信号、早公开、重要修订和代表排除，未把覆盖说成全网逐项无遗漏。未将缺页、较早附件以及机构目录当作可用证据。
- Ch13、Ch24、Ch28 的三处实际写入已独立读回正文与两侧，确认因果行分母、guided 离散配对与部署时钟、同 GPT-2 试验中的精度与学习率反例，未扩为通用长度、倍率或稳定配方。其它处置不新增书稿。
