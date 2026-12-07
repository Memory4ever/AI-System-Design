# Daily Research — 2024-08-27

**规范：** V3
**窗口：** 2024-08-26 ～ 2024-08-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:25:54+08:00

## 1. 结论

真正改变设计选择的两项都不只是「减小」：**NanoFlow** 拆小的是同一设备上的执行粒度，让不同小批的计算、访存和集合通信有机会重叠；只切不重叠反而增加开销。**Online Subspace Descent** 缩小的是优化器状态，让低秩基随梯度更新；若它一直看不见某个非零梯度，投影梯度归零也不是收敛。前者的边界写入 Ch46，后者的边界写入 Ch28。

同日的多模态与评价结果提示：给了两种模态不代表题目需要两种；增加分辨率或直接给正确文档，也不能单独消除理解失误。17 个唯一材料家族均已审阅：2 个新稿深入审阅、11 个标准审阅、4 个由原榜确认的重要修订深入审阅。仅上述两项整合进 Books；来源外部缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [原始 RSS](https://openai.com/news/rss.xml) BJT 8/26 的两项：[微调 webinar](https://openai.com/business/fine-tuning-gpt-4o-webinar/)及 [ASU 采用](https://openai.com/index/asu/) | 已检查 | 不是新训练机制/版本；不重收 8/20 GPT-4o 微调开放 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[解释性目录](https://www.anthropic.com/research/team/interpretability)、[API 历史](https://platform.claude.com/docs/en/release-notes/overview)目标日前后；`Circuits Updates – August` 非本日 | 受阻 | 可见解释性、API 及日期搜索切片无本日候选，不等于完整历史目录 |
| SRC-GOOGLE-AI | [Google 2024 年 8 月索引](https://research.google/blog/2024/08/)至 8/22；[DeepMind 论文](https://deepmind.google/research/publications/page/4/)旧页及 8/26 技术主题定点检索 | 受阻 | 可见范围未找到新机制；不以当前分页代替历史全量 |
| SRC-META-AI | [FAIR 论文页 13](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)目标日附近与作者原稿交叉 | 已检查 | Meta AI 的 Fair-Speech 通过本日 arXiv 原榜入选，不把 9 月 Interspeech 再计为首发 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)核对相邻 Qwen2-Audio 8/09、Qwen2-VL 8/29 | 已检查 | 未见窗内合格事件 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/)8/02 缓存至 9/05 V2.5 日志段 | 已检查 | 未见窗内可证合格事件 |
| SRC-MOONSHOT | [Kimi 历史日志](https://platform.kimi.com/blog/posts/changelog) 7/31–8/28 界及 [官方组织](https://github.com/MoonshotAI)可见发布 | 已检查 | 目录可见范围未见合格新事件 |
| SRC-TENCENT-HUNYUAN | 用户主动暂缓源，完全排除及不通过替代恢复 | 受阻 | 不作零命中结论；只在用户恢复授权后重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)与 [CogVideo](https://github.com/zai-org/CogVideo) 8/06 的 2B、8/27 的 5B | 受阻 | 没有当日完整研究历史截面；相邻日期不能填缺 |
| SRC-BYTEDANCE-SEED | [官方 2024 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)论文 `0/20/40`、博客 EN `0/20`、CN `0/20/40`；可见对象按 BJT 日期过滤，详[发现记录](../_sources/daily-20240827/DISCOVERY.md) | 受阻 | 可见英论文 47 对 total 52、中文对象为空；博客也不完整，不能作零发布 |
| SRC-BAIDU-ERNIE | [文心原始 API/SDK 更新 8 月段](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年8月) 8/26 的 Node.js SDK 说明及[技术博客](https://ernie.baidu.com/blog/zh/)主题定点 | 已检查 | 已有 V2 调优/压缩加 SDK 客户端调用，未披露新训练、压缩或兼容保障；不把使用 ERNIE 的外部案例冒作官方 |
| SRC-XIAOMI-MIMO | [MiMo 独立官方项目](https://github.com/XiaomiMiMo/MiMo)由后续时期启动 | 不适用 | 不反推小米其他团队 |
| SRC-MINIMAX | [现存英文](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog)与 [Video-01](https://www.minimax.io/news/Video-01)的后到官方公告 | 受阻 | 2024-08-26 历史研究日档未恢复；8/31 非本窗 |
| SRC-ARXIV | [cs.AI 官方三段](https://web.archive.org/web/20240826131631id_/http://arxiv.org/list/cs.AI/new) 34/84/52；[DataCite](https://api.datacite.org/dois)按 12 分类主题分成两组单页 16/7 命中、去重为 21；其余 11 个 `/new` 日切 CDX 无可用快照 | 受阻 | 不是全分类覆盖，未见分类的 Replacement 不能用 `Updated` 反推；见 §5 |
| 表外：[Hugging Face M4](https://huggingface.co/HuggingFaceM4/Idefics3-8B-Llama3) | 具名技术稿与先前模型/数据工件去重，核 [公开讨论](https://huggingface.co/HuggingFaceM4/Idefics3-8B-Llama3/discussions/1)与本日 cs.AI Cross | 已检查 | 正文技术报告与旧权重/数据不混记；不把 paper 索引加入日期当首发 |
| 表外：[NVIDIA AI Workbench](https://developer.nvidia.com/blog/nvidia-ai-workbench-simplifies-using-gpus-on-windows/) | 8/26 原文的 WSL/Docker 集成、模板与环境改动 | 已检查 | 工具发布/样板，无新的模型执行或 Agent 机制可采用 |

仅处理实际具名触发。KDD 当日[会期／工作坊](https://kil-workshop.github.io/)不是论文共同首发时间，未发现必须打开的窗内新一批主线正文、评测规则或 runtime/协议事件；没有扫描周源、暂缓来源或其替代。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [NanoFlow](https://arxiv.org/html/2408.12757v1) | 2024-08-26 | 将同轮批次拆成同设备的小执行单元，限制资源争用并重叠异类算子；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` [Ch46 Trade-off](../../../../books/part-05-inference-system/46-continuous-batching.md#trade-off) |
| [Memory-Efficient LLM Training with Online Subspace Descent](https://arxiv.org/html/2408.12857v1) | 2024-08-26 | 在线追踪投影子空间，并揭示投影梯度归零不一定消除完整梯度；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，低秩优化状态对照段 |
| [IAA](https://arxiv.org/html/2408.12902v1) | 2024-08-26 | 在多层融入视觉状态，冻结基座并分开纯文本与多模态输出路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分路与训练设置下的质量，不把冻结等同所有执行都不变 |
| [Systematic Evaluation of LLM-as-a-Judge in LLM Alignment Tasks](https://arxiv.org/html/2408.13006v1) | 2024-08-26 | 在相同回答对上分开重复判定、左右位置偏置与人类偏好一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两数据集上的有界 judge 审计 |
| [MME-RealWorld](https://arxiv.org/html/2408.13257v1) | 2024-08-26 | 高细节图像、可拒答与感知/推理分层揭示常规分数看不到的评价盲区；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限制在明确可分离的数据和非暂停模型，非分辨率因果对照 |
| [Assessing Modality Bias in Video Question Answering Benchmarks](https://arxiv.org/html/2408.12763v1) | 2024-08-26 | 用单模态、联合和置换反侧检查多模态题目是否真的依赖各路信息；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型评分只是问题级模态诊断代理 |
| [How Diffusion Models Learn to Factorize and Compose](https://arxiv.org/html/2408.13256v1) | 2024-08-26 | 有交叉轴训练值的组合和单轴未见值插值须分别验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：2D Gaussian 人工设置中的反例，不是开放世界规律 |
| [Multi-Layer Transformers Gradient Can be Approximated in Almost Linear Time](https://arxiv.org/html/2408.13233v1) | 2024-08-26 | 将受限注意力低秩近似由单层反传推到跨层误差传播；2 + 1 + 2 = 5 | 标准完成 | 仅报告：近似定理依赖形状、范数及误差条件，无训练提速实测 |
| [Less for More](https://arxiv.org/html/2408.12799v1) | 2024-08-26 | proxy 与标注冲突不等于错误，但等条数反侧发现两类训练集可能不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限数据和 judge 协议，不批准一律过滤分歧样本 |
| [CustomCrafter](https://arxiv.org/html/2408.13239v1) | 2024-08-26 | 静态主体 adapter 从全程开启改为按扩散时间控制，减少对生成运动的干扰；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 backbone 和采样步的有限权衡 |
| [TReX](https://arxiv.org/html/2408.12742v1) | 2024-08-26 | 用跨层重用 attention 的局部质量代价换 crossbar 写入与延迟，按设备模拟选择复用层；2 + 2 + 2 = 6 | 标准完成 | 仅报告：近存模拟和有限任务；非通用 attention 替换 |
| [Fair-Speech](https://arxiv.org/html/2408.12734v1) | 2024-08-26 | 同时报告总体 WER 与控制说话者聚类后的群体差异，检验总体改善的盲区；2 + 1 + 2 = 5 | 标准完成 | 仅报告：美国英语指令及代表性约束，不作群体因果结论 |
| [Building and better understanding vision-language models: insights and future directions](https://arxiv.org/html/2408.12637v1) | 2024-08-26 | Idefics3 技术正文新增 Florence-2 更换文档训练配方的对照，区别于 Idefics2→3 跨代比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不是权重/Docmatix 再发布，两臂的数据与训练量不等 |
| [DesignQA v2](https://arxiv.org/html/2404.07917v2) | 2024-08-26 | 重要修订：给定相关原文的 oracle 和普通 RAG 对比，分离检索缺失与解释失败；不重复评分 | 深入完成 | 仅报告：限定文档评价，不扩成工程验收 |
| [Wonderful Team v2](https://arxiv.org/html/2407.19094v2) | 2024-08-26 | 重要修订：真实桌面条件、比较方案及失败边界；不重复评分 | 深入完成 | 仅报告：局部良性桌面任务，不外推动态物理环境 |
| [Distillation Contrastive Decoding v2](https://arxiv.org/html/2402.14874v2) | 2024-08-26 | 重要修订：补不使用该弱模型构造的 CP+CD 对照及输出长度；不重复评分 | 深入完成 | 仅报告：对照不隔离单一因素，不采通用净加速 |
| [Phi-3 Safety Post-Training v2](https://arxiv.org/html/2407.13833v2) | 2024-08-26 | 重要修订：由英语单域扩展到可分语种结果，揭示拒答代理不覆盖全部安全约束；不重复评分 | 深入完成 | 仅报告：采用防御性聚合评估，不保留操作方法或扩大安全结论 |

## 4. 证据与知识整合

### [NanoFlow](https://arxiv.org/html/2408.12757v1)

§3–5/Fig. 5–9：先按全局 batch 与 KV 容量选可运行请求，再在同设备切分而不改变每批内部的依赖；用实测曲线为 GEMM、attention、TP collective 分配 SM 预算，而不是假设 streams 自动消除串行和干扰。§6.5/Fig. 13 把同一框架和 kernel 里的不切分、只切分继续串行、切分加重叠分开；后两种对照明确显示小 GEMM 有代价、可重叠才可能回收它。§6.1–6.4 用 A100 80 GB SXM、Llama-2-70B 及定长或 ShareGPT、LMSYS-Chat-1M、Splitwise 的长度轨迹；离线同时到达、在线指数到达和最大吞吐一定比例的尾分布不是同一场景。§5.3/Fig. 9 把 D2H 和下一轮准备重叠，可能多算一次已 EOS 请求，不等于提前释放 KV 或免费推进。§3 的理论模型最优值也不等所有 LLM 的上限。不声称复现、已核早期实现或任意 SLO。Ch46 只写同设备执行粒度，与下邻 POD 的 SM/CTA 注意力内映射区分开。

### [Memory-Efficient LLM Training with Online Subspace Descent](https://arxiv.org/html/2408.12857v1)

§3.2 在压缩后的梯度坐标更新优化器状态，再映回 dense 权重；用在线 PCA 随 minibatch 方向调整基而非周期性整块 SVD，不会取消当前梯度与更新基的工作区。§4.1 在具有光滑连续极限的 Hamiltonian+descent 模型保留 Lyapunov 结构；§4.2/Assumption 4.4/Thm. 4.5 的有界轨迹和逃离非零完整梯度的投影盲区才关联驻点。证明需要实际轨迹不能长期留在 `PᵀG=0, G≠0` 的集合，不能将只存在可逃方向读成所有轨迹必逃，更不是有限步长、随机训练或局部最小值证明。§5/Fig. 2–3/T1–3 在 C4 上比较 LLaMA 60M–7B、GaLore 与可用的全秩基线；常见设置用 A100，7B 是指定的 10K 步训练而非任意长度复现。rank 和基学习率改变曲线，保留部分波动、墙钟与峰值代价，不把单步 profile 外推完整训练。Ch28 写入可检查的失稳边界，不采用作者的普适措辞。

### [IAA](https://arxiv.org/html/2408.12902v1)

Methodology/Fig. 2 把冻结的语言层作为共享路径，多模态分支另用输入投影、多个深度的 adaptor 和独立嵌入／输出头，文本路径仍可走原权重。§Experiments 的训练阶段、视觉 grounding 和 placement 消融表是所检验的分路；多模态适配仍付图像 encoder、监督及新增参数成本。冻结不能替代对两个实际请求路径、输入契约与相同任务的回归，也不能由已有语言层推出新输出头等价。只留受测模型与数据下的候选实现依据。

### [Systematic Evaluation of LLM-as-a-Judge in LLM Alignment Tasks](https://arxiv.org/html/2408.13006v1)

Methods 与 Experiments 在 TL;DR、HH-RLHF-Helpfulness 的同一回答对上交换顺序并重复请求，分别算一致性、位置/长短偏好及相对人标的准确率；T3 的 GPT-4o 即使温度设 0 也未达到完全重复一致，准确率未与温度共同单调变化。模板排名会随任务而变，裁判稳定不是正确，人工标注也非无噪真值。只记录当版 API／模板和这两个任务，不把自动互审当独立验证。

### [MME-RealWorld](https://arxiv.org/html/2408.13257v1)

§3.1、§3.4、§4.1/4.3 定点采用协议与可独立审阅的 OCR、图表/表格切片；挑战不仅来自题量，而是看清小细节和使用它推理是两件事，默认多选及 E 选项的出答率也会扭曲单一准确率。原稿可让 GPT-4o、InternVL 等的非暂停结果用于局部比较，但输入预处理、分辨率、模型与训练不同，不能从跨模型排名推「多给像素必提升」。也不把没有动态证据的静态图像任务认证为实际驾驶或监控系统能力。

### [Assessing Modality Bias in Video Question Answering Benchmarks](https://arxiv.org/html/2408.12763v1)

§4/A.1 的 TVQA、LifeQA、AVQA 协议用视频、字幕或音频单路与组合，再置换被模型估计为重要／不重要的特征；只有高重要度的置换更伤表现，才能支持「捷径对应特定输入」的解释。标注抽样包含四名参与者对 TVQA 197 题的代理对照；字幕时轴、外部常识和基准模型语言强于视觉均可影响估计。观察到很多题由单模态可解，不代表所有多模态任务可去掉另一路。

### [How Diffusion Models Learn to Factorize and Compose](https://arxiv.org/html/2408.13256v1)

§2/3.1–3.3/Fig. 4、附录 C 把已见一维因子的未见搭配与整段未见取值两类缺口拆开。受控 2D Gaussian/stripe DDPM 可凭较少组合例学出组合结构，但对未见轴上取值的插值有失败条件，不能从前者推后者。早稿 [2402.03305](https://arxiv.org/abs/2402.03305)已有 Gaussian manifold 与数据间距分析；本日只记新增组合/插值分离和因子化证据。拓扑/渗流近似不是通用扩散训练定律，real-image 泛化仍未证明。

### [Multi-Layer Transformers Gradient Can be Approximated in Almost Linear Time](https://arxiv.org/html/2408.13233v1)

§4.2、§5.1/5.4 和附录 H 的分析先近似单层注意力矩阵，再追踪近似梯度与误差跨层传播。`n` 是 token 数、`d=O(log n)`，数值位宽 `O(log n)`，论证还要逐层控制 attention 量级和误差增益、不能让深度把这些因子无限放大；所得是指定条件下渐近和绝对误差，不是所有维度/深度以及所有算术精度的整条训练承诺。未给 GPU kernel、优化器收敛和训练墙钟的验证，也不与 exact FlashAttention 的 I/O 工作混为一谈。

### [Less for More](https://arxiv.org/html/2408.12799v1)

§3/T1 与补充 A.2 同条数取 UltraFeedback 中 proxy 与标注方向相符／冲突的两组再训 DPO；结果说明不同的选择集合会产生质量差距，但相符性也可能挑到容易样本，不能将 proxy 认可当真实性标签。随后在同一数据族的消融看近零 margin 被另一代理重新反转；训练代理和重复评分有成本，GPT-4 judge 与原数据生成倾向也可能耦合。只适用于有限 DPO/data 审计，不建议无条件清除模型分歧。

### [CustomCrafter](https://arxiv.org/html/2408.13239v1)

Method/Fig. 4 和 Experiment/T1–2：以静态样本训练主体视觉 adapter，视频采样早期弱化该分支以保留基础运动路径，后期恢复做外观细节。作者用 20 个主体、每主体 10 prompts、同 seed 和步数评估，并用只换模块的消融检查外观/运动的反侧；CLIP 分数和 20 位人员的局部评估不是可控物理或任意视频模型证据。两段的切换点是实测策略，未证明是 diffusion 所有步骤固有的严格功能分解。

### [TReX](https://arxiv.org/html/2408.12742v1)

§V/VII 与 TIII–V 比较在候选层不再运行整块 attention、改用前层拼接输出和新增变换块的模型，和无复用、其它裁剪策略的同框架结果；机制少做 crossbar 对当前 K/V 的写入与乘法，不是 decode KV 复用。DeiT-S／LV-ViT-S 的 ImageNet 对照和 BERT/CoLA 扩展示例所用成本来自 64×64 SRAM/FeFET、ADC 与通信的 TReX-Sim 参数，误差率与目标延迟改变复用布局，较激进配置明显退化。没有芯片实测，不把 EDAP 模型当 GPU 推理时延或服务 SLO。

### [Fair-Speech](https://arxiv.org/html/2408.12734v1)

§3–5/T2–3 报告 593 人英语语音命令，比较几个 ASR 的总 WER 与群体差距，并在一个半监督模型上以说话者随机效应和群体固定效应诊断混淆。更多训练数据的配方能改善总 WER，却不一定缩窄各地理分组相对差距；同一人多条音频不是独立参与者，高龄和少量群体代表性不足。分组训练和人口并非随机干预，不推出群体本身是错误的原因或生产公平保证。9 月正式会刊不是本窗新增。

### [Building and better understanding vision-language models: insights and future directions](https://arxiv.org/html/2408.12637v1)

与[已在 8 月 12 日公开的模型卡](https://huggingface.co/HuggingFaceM4/Idefics3-8B-Llama3/raw/54b2639fe2f193b085d7b1d57451a4929097007c/README.md)不同，本窗技术报告 §5.1.2/T2 公开了同一 Florence-2 起点的对照：仅用 DocVQA 多轮训练，对比先在 Docmatix 子集上训练、再用 DocVQA 校准输出格式。后者的 DocVQA ANLS 更高，但数据量和训练安排不等，且两臂都不是 Idefics3；只能说明在该配方下文档数据有额外作用，不归因到图块、投影或 Idefics3 架构。[原榜](https://web.archive.org/web/20240826131631id_/http://arxiv.org/list/cs.AI/new)与[当日作者模型卡加入论文标识](https://huggingface.co/HuggingFaceM4/Idefics3-8B-Llama3/raw/a1b83a37d8d96d88410a8db293f4299b0247b1ef/README.md)确认本日可见的报告；较早的权重、分块参数和 Docmatix 数据不重记。

### [DesignQA v2](https://arxiv.org/html/2404.07917v2)

相对 [v1](https://arxiv.org/html/2404.07917v1)，v2 §4–5/T2–4 将普通 RAG 与给定正确原文片段／全规则对照补进文档理解评测。`GuaranteedRAG` 使用已知答案的文档区段来定位检索错误，不是线上可实现的召回基线；给定相关段落仍有理解失败。文档选择、字数、图片布局、模型版本以及各类任务样本量不同，不能泛化工程合规能力或外推模型绝对排名。

### [Wonderful Team v2](https://arxiv.org/html/2407.19094v2)

相对已含真实桌面实验的 [v1](https://arxiv.org/html/2407.19094v1)，只取 v2 §5.2–5.3、§6.3 对不同受控桌面设置的补充对照：报告把实验任务、重试条件与真实观察来源写清，并补定位、遮挡和深度估计造成的反侧。不同方案所拿网络、图像标记和调用费用不完全一致，且静态桌面与动态三维任务不是同一总体。不采用实现、复杂行动流程或安全结论。

### [Distillation Contrastive Decoding v2](https://arxiv.org/html/2402.14874v2)

相对 [v1](https://arxiv.org/html/2402.14874v1)，v2 §7.3/T2 增加不使用作者式弱分支的 CP+CD 对照，Fig. 6 单列生成长度。Llama2 7B/13B 与 GSM8K/StrategyQA 的差说明弱分支选择可能重要；此处论文用 dropout 或量化来构造对比输出，不能按名称误认为实训了独立学生。模型组合和提示等差异未被完全控制，短输出不等低端到端延迟，也不证明对任意推理任务有效。

### [Phi-3 Safety Post-Training v2](https://arxiv.org/html/2407.13833v2)

相对 [v1](https://arxiv.org/html/2407.13833v1)，v2 §3.3/T6–9 分开英语多轮、不同语言的内容与拒答聚合指标，并由作者明确中、低资源语言测试覆盖不足。只采用可分离的防御性评价事实：指标使用的判定器、语言与安全代理不同，拒答表现不能代替总体安全、也不能从英语外推全部语种；无攻击实例、方法或复现。该事件是报告扩证，不替 Phi-3.5 权重另定首次公开日期。

## 5. 缺口与下一步

- 本窗终态保留项不用于正面证据、Books 或无遗漏断言。
- arXiv 非 `cs.AI` 的目标主题 New/Cross/Replacement 原公告缺失。11 个分类的 `/new` 精确定日 CDX 查询无存档返回，具名 `/recent` 失败/无有效目标公告；DataCite 限定 v1 包络可处理，不能修复 Replacement。若取得当日官方入口、精确分类分页或具名确切版本公告，只重开受影响的主题，不把剩余范围当零候选。
- Google、Anthropic、智谱、Seed、MiniMax 缺各自 2024-08-26 的研究原始截面。可见相邻机构发布不能反推旧日；Seed 返回 `total/has_more` 与对象数不一致。若有目标日期作者正文或能解释差额的原始目录分页，只重开得到证据的对应来源。混元及不可分割材料待用户恢复授权，未查替代源。
- NanoFlow 的论文足以支持本稿限域机制；仓库历史 API 403、本日具名 commit 未证实，不拿今日 README 或 9 月更新作初版实现。若以后取得可核原日版本源码，只重新审该发布事件，不影响现有论文的证据边界。
- 未保留后续正式发表记录作为本窗新增；SpeechPrompt 的 arXiv 名录不替换其早期项目／出版记录，细目见发现记录。

## 6. 复核

复核者：`root`（未撰写本日报的独立复核角色）
结论：通过

独立核对 14 个每日来源和两个具名触发、17 个唯一家族的归属和证据边界、4 组实质修订、撤回状态及范围外、弱贡献和旧稿几个层次的排除样本。将 Idefics3 的增量收紧至新增 Florence-2 对照，Wonderful Team 不再暗示首次真实实验；CDX、历史目录和暂缓范围不计为零。Books 写后读 NanoFlow §4.3/§5.1/§6.5 与 Ch46，以及 Online Subspace §3.2/§4.2/Fig. 3 与 Ch28 实际正文及邻段，均通过。格式校验不替代语义检查。
