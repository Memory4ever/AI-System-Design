# Daily Research — 2023-04-21

**规范：** V3
**窗口：** 2023-04-20 ～ 2023-04-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:15:00+08:00

## 1. 结论

十一项家族已完成审阅并通过整日独立复核：八项首次公开、三项重要修订。MetaBEV 的缺 LiDAR 检测大幅改善与全模态分割退步并存，不能用一个融合分数验收两种输入条件。三项修订只采用新的 rank × 生成任务对照、重参数量化补证和实际 attention 吞吐反例。NeuralField-LDM 与 EVAPORATE 的两处 Books 写入已各自通过[独立写后复核](../_sources/daily-20230421/BOOKS_POST_INDEPENDENT.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1492 个 item 以原日期转换到 BJT，无当窗条目。 | 已检查 | 只证 News RSS，不等于完整旧 Research 目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Alignment](https://alignment.anthropic.com/) 现站；补检日期域名找到的 Claude 发布是 03-14。 | 受阻 | 缺可读的当日 Research／发布切片。 |
| SRC-GOOGLE-AI | [当窗原站 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-19T16%3A00%3A00Z&published-max=2023-04-20T16%3A00%3A00Z&max-results=50)一条 TASC 综述已读并排除；[DeepMind 组织公告](https://deepmind.google/blog/announcing-google-deepmind/)不入选。月档标 04-20 的 TiDE 实归 BJT 04-21，未计此窗。 | 受阻 | 博文与具名公告可核；独立 publications 日级列表未恢复。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 200；日期加模型／训练／推理／多模态主题限域补检。 | 受阻 | 未恢复当日 Research 切片，补检不作零命中。 |
| SRC-QWEN | [04-11 通义原公告](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)校正历史适用性。 | 受阻 | 当前项目入口不代替当日公布记录。 |
| SRC-DEEPSEEK | [官方入口](https://www.deepseek.com/)本窗精确 CDX 复尝 200/空，不证明当期已经公开或尚未出现。 | 受阻 | 当日带日期的官方原件或可核公司公开里程碑。 |
| SRC-MOONSHOT | [官方平台博客](https://platform.kimi.com/blog)本窗 exact CDX 复尝 200/空。 | 受阻 | 未知消费端及开放平台当日可见状态。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问，不以替代源扫描。 | 受阻 | 需用户明确恢复授权；不作覆盖断言。 |
| SRC-ZAI | [ChatGLM-6B 主支四条](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-19T16%3A00%3A00Z&until=2023-04-20T15%3A59%3A59Z&per_page=100)，核四份补丁：只改文档/社区项目链接，其中合并与源提交为同一变更；主要被引项目有更早公开痕迹。 | 受阻 | 不代替同期 Research 或第三方制品目录，原件与时序见 `_sources`。 |
| SRC-BYTEDANCE-SEED | [官方 2023 作者目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) US，11/11、无下一页、BJT 无当日条目。 | 已检查 | 只限当前 US 论文目录可见集，不覆盖站外作者先发或旧 Blog。 |
| SRC-BAIDU-ERNIE | [ERNIE develop 分支当窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-19T16%3A00%3A00Z&until=2023-04-20T15%3A59%3A59Z&per_page=100)200 空。 | 受阻 | 此分支不代当日文心研究／发布记录。 |
| SRC-XIAOMI-MIMO | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)的首个开放 MiMo 模型是 2025-04。 | 不适用 | 只限 MiMo 公开模型研究线。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)本窗 exact CDX 复尝 200/空；未恢复可裁日期的官方模型事件。 | 受阻 | 缺本日模型/训练/推理原件。 |
| SRC-ARXIV | [同期 CS 官方榜](https://web.archive.org/web/20230420110442id_/https://arxiv.org/list/cs/new)全页 1–471（275 New、34 Cross、162 Replacements）。按目录 12 类限模型／训练、并行和执行、检索／规划、多模态生成及动作主题；可疑项走题摘和确版，按家族去重。 | 已检查 | 题域覆盖不是逐项审读 471 条；登记只用于定点日期联合验证，不代原榜。 |

[查询、原始入口、排除与准入交接](../_sources/daily-20230421/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Chameleon: Plug-and-Play Compositional Reasoning with Large Language Models](https://arxiv.org/html/2304.09842v1) | 2023-04-20 | 受约束的顺序模块计划、执行中传递中间结果；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING`，[Ch79](../../../../books/part-07-agent/79-planning.md#plan-不是解释文本) |
| [Is ChatGPT Good at Search? Investigating Large Language Models as Re-Ranking Agent](https://arxiv.org/pdf/2304.09542v1) | 2023-04-20 | 文本列表排列重排及较小 pair-scorer 蒸馏；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md#reranking-与-context-packing) |
| [NeuralField-LDM: Scene Generation with Hierarchical Latent Diffusion Models](https://arxiv.org/pdf/2304.09787v1) | 2023-04-20 | 从多视角重建承载三维场的分层压缩潜变量；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#几何共同生成扩大了输出类型没有自动升级为环境动力学) |
| [Language Models Enable Simple Systems for Generating Structured Views of Heterogeneous Data Lakes](https://arxiv.org/pdf/2304.09433v1) | 2023-04-20 | 以合成抽取器与弱监督汇总摊销逐文档调用；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-PLANNING`，[Ch79](../../../../books/part-07-agent/79-planning.md#近似语义算子不能只按执行成本重排) |
| [Pretrained Language Models as Visual Planners for Human Assistance](https://arxiv.org/pdf/2304.09179v1) | 2023-04-20 | 区分前缀视频动作分段与目标条件下的计划预测；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING`，[Ch79](../../../../books/part-07-agent/79-planning.md#状态表示的充分性与经验适用条件) |
| [EC²: Emergent Communication for Embodied Control](https://arxiv.org/pdf/2304.09448v1) | 2023-04-20 | 以视频涌现符号与自然语言联合预训练少样本控制的表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成词汇是受限表征对照，尚不能改变 Ch26 已验动作监督条件 |
| [LipsFormer: Introducing Lipschitz Continuity to Vision Transformers](https://arxiv.org/pdf/2304.09856v1) | 2023-04-20 | 将分支尺度、注意力平滑和有界初始化作为同一深层设计；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER`，[Ch17](../../../../books/part-02-model/17-transformer-layer.md#尺度几何与训练路径的条件控制) |
| [DyLoRA: Parameter-Efficient Tuning of Pretrained Models using Dynamic Search-Free Low Rank Adaptation](https://arxiv.org/html/2210.07558v2) | 2023-04-20 | 重要修订：v2 新增 GPT-2 Medium 的 rank × NLG 对照，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-LORA`，[Ch30](../../../../books/part-04-training-system/30-lora.md#rank-与-target-modules-决定更新空间) |
| [NoisyQuant: Noisy Bias-Enhanced Post-Training Activation Quantization for Vision Transformers](https://arxiv.org/html/2211.16056v2) | 2023-04-20 | 重要修订：v2 增加重参数化串接和校准样本大小对照，不重复评分 | 深入完成 | 仅报告：特定 vision W6A6 增量，不新授低位服务、TensorRT 兼容或通用校准下界 |
| [Fast Vision Transformers with HiLo Attention](https://arxiv.org/html/2205.13213v5) | 2023-04-20 | 重要修订：v5 补池化 Q 与单层 CPU/GPU 的相对吞吐，不重复评分 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY`，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动) 的 FLOPs、访问与设备成本分账 |
| [MetaBEV: Solving Sensor Failures for BEV Detection and Map Segmentation](https://arxiv.org/pdf/2304.09801v1) | 2023-04-20 | 对同一融合架构用切换训练并测实际无某路特征，区分检测与分割的反向取舍；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 完整／缺失训练支持](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共同索引与实际融合深度)、[按任务和可用坐标验收](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#输入资格缺失与派生模态) |

## 4. 证据与知识整合

### [Chameleon: Plug-and-Play Compositional Reasoning with Large Language Models](https://arxiv.org/html/2304.09842v1)

§3/Eqs. 1–4 把编排和执行分开：在具名工具清单、约束及 few-shot 示例下生成一次顺序计划，模块输出逐步更新后续输入和暂存状态。§5／Tables 4–6 的 ScienceQA 同基座 ChatGPT-CoT 78.31% 对 Chameleon 79.93%，但可用工具不同；同用 GPT-4 的 CoT 与组合方案亦不是同工具访问。TabMWP 的 PoT 是更具体的符号工具子集，比较不是单一规划形式或等成本归因。相同 planner prompt 下换 GPT-4 后计划种类下降，不表示合法性或动作正确。模板、模型调用和异构工具调用均有成本；未报告等工具集、等预算的生产运行，也未复现。Ch79 对执行器要核前置条件、依赖及输出证据已有更严格表述；该论文只作历史对照，不重复建立治理机制。

### [Is ChatGPT Good at Search? Investigating Large Language Models as Re-Ranking Agent](https://arxiv.org/pdf/2304.09542v1)

§2.3 的输出是候选 ID 排列，不依赖打分 API；反向推进的 20 项窗口、步长 10 会重复阅读并受初排影响。§3／Tables 1–4：TREC 同 BM25 top-100 可比，GPT-4 有优势但 GPT-3.5 的 nDCG@10 低于 monoT5-3B；BEIR/Mr.TyDi 先 ChatGPT，再以 GPT-4 重排 top-30，不是单次 GPT-4 top-100；随机/逆序，以及增加 pass 后 top-1 的下降直接限制位置稳定性。§4／Table 5：用 10k MS MARCO query、每 query 20 个 BM25 候选产出 ChatGPT 排列，相同 DeBERTa-v3-base cross-encoder 的 RankNet 比较约 38.79→50.53 BEIR（MARCO 标签对 ChatGPT 标签），而 monoT5-3B 是 51.36；不把不同参数和标注规模解释成因果。约 40 美元仅造标 API，不含训练、在线逐 pair、窗口调用或端到端延时；无服务 SLO。Ch76 的候选池条件、重排读出与离线监督/online item scorer 已承载本论点。

### [NeuralField-LDM: Scene Generation with Hierarchical Latent Diffusion Models](https://arxiv.org/pdf/2304.09787v1)

§3.1–3.4/Fig. 2：用标定相机位姿和深度写入共享的密度、特征体素场；把该场压成 1D 全局、粗 3D 体素和细 2D BEV 潜变量，按全局→粗→细训练条件 diffusion；生成场后按相机视点体渲染。相机轨迹参与全局模型而非动作转移，条件鸟瞰语义不等于可控真实动力学。§4/Tables 1–4：Carla 层级从粗到粗+细到加全局，FID 46.43→43.52→35.69；此消融同时改变 LAE 和 LDM/容量。部分基线不训练于深度；FVD 的轨迹采样来源不同。训练多阶段及生成/可选后优化付费，质量不代绝对几何或线上速度。Ch24 已区分几何生成与环境动态；候选差额是共用三维场的受限分层生成与相机交接，见 [书稿建议](../_sources/daily-20230421/BOOKS_PRE.md)。

### [Language Models Enable Simple Systems for Generating Structured Views of Heterogeneous Data Lakes](https://arxiv.org/pdf/2304.09433v1)

§3.1–3.3/Alg. 1：直接路径逐文档求 schema/value；编译路径分开从样本文档提 schema、为每属性合成可重复执行函数，再对多个候选筛查及弱监督汇总。重复格式是摊销条件，机器生成函数可能低质量、同偏差或返回空值，由小样本筛选不能保证长尾正确。§4.1、§4.4/Table 3 比较相同 text-davinci-003，DIRECT 和 CODE+ 的 Pair F1 来自同一小样本（每设置 10 篇），+12.1 点是汇总，邮件设置反退 3.8；110× 是按每设置 1 万文档估算的 LLM 输入与输出 token 口径，不是整链加速。局部函数运行测量也不包含造函数、语料遍历、汇总和再验证。作者正文 4.4.1 有 DIRECT/CODE+ 方向措辞与同段推理不一致，采用表/机制的条件结果，不采用固定拐点。Ch79 已承载计划、执行者及摊销分工；精确差额是程序候选而非训练单 proxy、弱监督需要独立验证；见 [书稿建议](../_sources/daily-20230421/BOOKS_PRE.md)。

### [Pretrained Language Models as Visual Planners for Human Assistance](https://arxiv.org/pdf/2304.09179v1)

§4.1–4.4 用分别训练的 VideoCLIP 从视频前缀分段，再让 GPT-2 条件于目标、预测动作及视觉历史预测未来步骤。§5/Tables 3–4 在 CrossTask/COIN 用带时间边界的操作录像并按 1、3、4 步评估；CrossTask 4 步 mAcc 31.7 对改配 DDN 24.1，但整段顺序成功率只 4.4 对 3.6。Table 4 的 ablation 是 5 seeds 且使用真值分段，不能当端到端输入；Fig. 5 额外以随机替换人工检查感知错误，最长连贯预测更脆弱。观察编码、监督分段和 beam 解码是额外成本，不授现场控制。Ch79 已把状态构造与决策消费者分开、要求按省略的历史重新验收，这里保录像任务的历史证据及对照。

### [EC²: Emergent Communication for Embodied Control](https://arxiv.org/pdf/2304.09448v1)

§3.2–3.4 视频片段先经自监督通信任务学离散符号，再与自然语言和视频轨迹联合做 masked 预训练，少量目标任务 demo 适配轻量行为策略。§4/Tables 1–2 的 MetaWorld、Franka Kitchen 仿真每种 10/25 demos，联合模型在 video/text 两协议有正侧；例如 10 demo Kitchen 用视频时 53.6% 对移除自然语言的 49.0%。以现成 MARN caption 代视频符号也较弱，但不同生产者的数据与监督可能混杂，不能说任何离散瓶颈都更好。预训视频、学习符号、示教和策略适配均计成本；符号不当可执行动作、真实接触或迁移保证。该仿真配方是视频辅助控制的具名证据，不单凭收益修改 Ch26 哪类观察与行动数据应配对的通用判断。

### [LipsFormer: Introducing Lipschitz Continuity to Vision Transformers](https://arxiv.org/pdf/2304.09856v1)

§4.1–4.2/Theorems 1–2：平滑归一化 Q/K/V 的单头 scaled cosine attention 给出含 token 数、平滑项和矩阵范数的 Lipschitz 上界；多头缩放是启发式。总体界依各子层、初始谱范数和按深度设的残差系数，不是训练后范数恒等或优化收敛定理。§5/Table 3 是相同 CSwin-T 100-epoch 消融：去 warmup 81.6 vs 加 5 epochs warmup 81.2，Xavier 与谱初始化均收敛且 81.6；在这一 no-warmup 配方以普通 dot-product 替换会发散，不代表正常 ViT 带 warmup 皆发散。主表 300-epoch ImageNet，与消融预算不同；未测 LLM、闭环稳定性或吞吐。Ch17 已把分支幅度、初始化的条件和训练后实际传播分开，保此早期实例不另外建立视觉训练定理。

### [DyLoRA: Parameter-Efficient Tuning of Pretrained Models using Dynamic Search-Free Low Rank Adaptation](https://arxiv.org/html/2210.07558v2)

仅对 [v1→v2](../_sources/daily-20230421/DISCOVERY.md#重要修订的准入交接) 新增 §5.7、Table 6 和 Appendix C/Table 9 深读。共享低秩适配器先训练一段秩范围，再选部署 rank；不是本修订发明。新证据在 GPT-2 Medium 的 E2E、DART 与 WebNLG；DART 的 rank 1 LoRA 0.71 BLEU 对 DyLoRA 44.77，rank 4 原 LoRA 47.10 对 46.56，说明收益主要限低秩局部，不加载为所有 rank/任务提高。单一程序训练替代多次选秩训练是搜索预算，不是上线跨租户净收益、也不能把另节 7× 当固定配置加速。Ch30 的同 base 与 task 下 rank 及任务曲线、部署秩与训练选点成本已有覆盖。

### [NoisyQuant: Noisy Bias-Enhanced Post-Training Activation Quantization for Vision Transformers](https://arxiv.org/html/2211.16056v2)

v1 已有静态噪声偏置校准机制，不重评。v2 Appendix E/Tables 8–9 新增先作重参数化再加 NoisyQuant，三模型 W6A6 中 ViT-S 76.66→78.90±0.06，DeiT-B/Swin-S 增量较小；32 条校准相近限作者设置，不能推出任意分布的小样本阈值。两个阶段分别改变尺度和分布，不能由精度表推出 kernel 支持、权重/偏置融合成本或端到端净收益。仅保日报确版 vision 结果，不给 TensorRT 或 LLM 额外结论。

### [Fast Vision Transformers with HiLo Attention](https://arxiv.org/html/2205.13213v5)

v4 正文已有 HiLo 拆分；v5 Appendix D/Table III 将 Q 也池化：LITv2-S 的 FLOPs 3.7G→3.5G，吞吐 1471→1084 images/s、Top-1 82.0→81.9，需要把低分辨率 Q 产生的输出插值回去。内存访问是作者解释，表未分别计时归因每一步。Appendix E/Table IV 的固定 14×14 feature map、12 heads、每头 64 维中，MSA FLOPs 低于 Linformer，但后者在 i9-10900X 和 RTX3090 均略高吞吐；有限单层比较的各方法默认超参不一定同质量。同 FLOPs 数本身也可跨窗口实现反排，不把 images/s 换算 LLM token/s。Ch54 已明确分开理论算量与访问/设备时间，不再加一份 benchmark 旧表；原版到修订的边界保留于日报。

### [MetaBEV: Solving Sensor Failures for BEV Detection and Map Segmentation](https://arxiv.org/pdf/2304.09801v1)

v1 §§3.2–3.4 将 camera 和 LiDAR 取样到共享 BEV 查询，在实际少一条模态时可不传该路特征，并在训练中切换传感组合。§4.5/Table 5(d) 同架构普通训练与切换训练，在 nuScenes 缺 LiDAR 时检测 NDS `9.8→42.6`，无 camera 时 `68.2→69.2`，全模态检测 `71.0→71.5`，但全模态地图分割 mIoU `70.4→68.5`。额外切换训练是该策略的一部分，非等优化步数的纯模块替换；不将别的架构的补零协议或 Table 1 跨模型结果混入。收益取决于可观测的组合与下游任务；对照不覆盖同路多种故障、未知传感器、真实驾驶或安全。Ch23 已将全模态删除归为训练支持变化，并要求全／缺模态、坐标误差和不同任务分开验收；留这份同架构实例，不改书。

## 5. 缺口与下一步

- **本窗终态保留项：** 独立论文档案或本窗技术发布原件未恢复的机构，定点重开条件见 §2；受限项目须另获明确授权或安全的合法材料。这些保留不用于正面证据、Books 或无遗漏断言。
- LLM-Brain 官方后续撤回的身份记录留在[原始筛选](../_sources/daily-20230421/DISCOVERY.md#第二批准入与抽检交接)，不作方法证据。除上述终态保留项，无本窗可执行待办；新证据到达仅定点重开受影响结论。

## 6. 复核

复核者：主协调（非报告作者）

结论：通过

[整日独立复核原件](../_sources/daily-20230421/FINAL_INDEPENDENT.md)：独立重取公告并核 471 条原榜与 11 项实际位置；复核精确版本、具名代表排除、同架构效应及两处 Books 实写，不把限题筛查或保留项写成无遗漏。V3 和工作区范围检查通过。
