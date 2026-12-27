# Daily Research — 2023-04-18

**规范：** V3
**窗口：** 2023-04-17 ～ 2023-04-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T11:48:41+08:00

## 1. 结论

当日 arXiv 三段公告与 15 个候选家族已经独立复核。DINOv2 在 New；MiniGPT-4 项目与同期论文有独立可核的当窗实证，不用后来的 arXiv 日期替换。采用的对照分清检索在预训和下游的接入位置、视觉训练数据选择和读出指标，以及冻权后桥接训练和真实视觉覆盖。本次无 Books 写入。

## 2. 来源覆盖

查询 URL、时窗、按类筛选、补检和失败点见 [DISCOVERY](../_sources/daily-20230418/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1492 项当窗 0；[Research 原件](../_sources/daily-20230418/20230416213852.openai-research.html.gz)同窗实际重放，其 Research Papers 最新可见 03-17。 | 已检查 | 限所读 News 切片与同期 Research Papers 可见列表，不推全站。 |
| SRC-ANTHROPIC | Research/News 固定入口同窗 CDX 空。 | 受阻 | 缺同期目录及具名内容。 |
| SRC-GOOGLE-AI | [Google Research Blog Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-16T16:00:00Z&published-max=2023-04-17T16:00:00Z&max-results=50) 0；[同期 Publications 原件](../_sources/daily-20230418/20230417073831.google-publications.html.gz)是按研究领域分组的入口，没列按日正文；DeepMind 两入口 CDX 空。 | 受阻 | 博客独立切片和论文主题索引不代同期论文或 DeepMind 日目录。 |
| SRC-META-AI | [DINOv2 官方技术文](https://ai.meta.com/blog/dino-v2-computer-vision-self-supervised-learning/)标 04-17，与实榜同家族；[同窗早](../_sources/daily-20230418/20230416204636.meta-publications.html.gz)及[后](../_sources/daily-20230418/20230417053234.meta-publications.html.gz)两版目录首屏均标 06-18～08-06，有 Load More。 | 受阻 | 只证具名写法、同源日实榜及目录可见范围，不据官网标签推精确首公开或目录完整。 |
| SRC-QWEN | Qwen 主页同窗 CDX 空；[通义具名公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)明标北京 04-11，窗外。 | 受阻 | 早发仅作去重，缺同期目录或具名原件。 |
| SRC-DEEPSEEK | 官方首页同窗 CDX 空。 | 受阻 | 缺同期注册线目录或具名原件。 |
| SRC-MOONSHOT | Kimi 博客固定入口同窗 CDX 空。 | 受阻 | 缺同期注册线目录或具名原件。 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停。 | 受阻 | 只在用户解除暂停后恢复。 |
| SRC-ZAI | Research 固定页同窗 CDX 空；[精确代码变更](https://github.com/zai-org/ChatGLM-6B/commit/01e6313abf4122d789d6e68128856af52847b355.patch)本窗有提交对象；[GH Archive 09–15Z 检查](../_sources/daily-20230418/DISCOVERY.md#机构重放和次批核查)未找到主支公开推送。 | 受阻 | 定点尝试不覆盖整窗；不以提交日或新版本路径推实际公开、兼容性及质量。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)按 `x-tt-locale` 与论文/博客四切片为 11/0/0/0，无下一页；`ArticleMeta.PublishDate` 换北京日期后本窗 0，邻界 02-20、05-25。 | 已检查 | 仅覆盖当前年档，非同期全集。 |
| SRC-BAIDU-ERNIE | 技术博客同窗 CDX 空。 | 受阻 | 当前路由无同期可按日检查正文，不证明零发布。 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首开源 MiMo 推理模型 2025-04。 | 不适用 | 只指该注册模型线。 |
| SRC-MINIMAX | 中英文博客同窗 CDX TLS 错。 | 受阻 | 缺同期模型研究目录或具名技术正文。 |
| SRC-ARXIV | [04-17 实际公告](../_sources/daily-20230418/20230417.arxiv.20230417010311.html.gz) 224 New / 41 Cross / 156 Replace；选择与具名版本排除见 [当日主题记录](../_sources/daily-20230418/DISCOVERY.md)。 | 已检查 | 仅限所列主题和定点修订；安全范围外只作分流。 |
| 表外：[MiniGPT-4](https://minigpt-4.github.io/) | [当日项目正文快照](../_sources/daily-20230418/minigpt-4.20230417010507.html.gz) 04-17 01:05Z 含作者、机制、原仓论文/代码；外部公开 fork 与项目 issue 同窗。 | 已检查 | 只证具名项目及同期论文，不能推其他制品上线时间或覆盖机构目录。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Shall We Pretrain Autoregressive Language Models with Retrieval? A Comprehensive Study](https://arxiv.org/html/2304.06762v1) | 2023-04-17 | 按接入阶段对照检索预训、微调和推理；2+2+3=7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment](https://arxiv.org/html/2304.06767v1) | 2023-04-17 | 以候选生成、筛选和 SFT 的刷新周期替代生成器内 RL 更新；2+2+2=6 | 标准完成 | 仅报告：reward 代理及候选支持不足以替代在线探索 |
| [Multimodal C4: An Open, Billion-scale Corpus of Images Interleaved With Text](https://arxiv.org/html/2304.06939v1) | 2023-04-17 | 按文档全局相似度指派图文位置而非继承网页顺序；2+2+2=6 | 标准完成 | 仅报告：判配对与对下游改进的归因分开 |
| [AutoSparse: Towards Automated Sparse Training of Deep neural Networks](https://arxiv.org/html/2304.06941v1) | 2023-04-17 | 权重在前向被掩码但训练梯度逐渐收紧，改变稀疏搜索；2+1+2=5 | 标准完成 | 仅报告：估计 FLOPs 不代 kernel 与墙钟 |
| [TimelyFL: Heterogeneity-aware Asynchronous Federated Learning with Adaptive Partial Training](https://arxiv.org/html/2304.06947v1) | 2023-04-17 | 异构客户端以目标时间适配更新量和收集窗口；2+2+2=6 | 标准完成 | 仅报告：跨设备异构与攻击无关，不能代数据中心同步训练 |
| [Prompt Engineering and Calibration for Zero-Shot Commonsense Reasoning](https://arxiv.org/html/2304.06962v1) | 2023-04-17 | 原始提示、手工提示与得分校准的交互项必须实测；2+1+2=5 | 标准完成 | 仅报告：受限旧模型/离散选项，不能推通用校准退化 |
| [Improving Few-shot Prompts with Relevant Static Analysis Products](https://arxiv.org/html/2304.06815v1) | 2023-04-17 | 以静态分析产物扩展普通代码摘要提示并比较已有检索；2+1+2=5 | 标准完成 | 仅报告：文字重叠不等语义验证，也不用于攻击开发 |
| [Memory Efficient Diffusion Probabilistic Models via Patch-based Generation](https://arxiv.org/html/2304.07087v1) | 2023-04-17 | 加位置与全局内容条件后分块去噪，直测峰值/质量反侧；2+2+2=6 | 标准完成 | 仅报告：数据复杂度及空间衔接改变可用分块 |
| [The role of object-centric representations, guided attention, and external memory on generalizing visual relations](https://arxiv.org/html/2304.07091v1) | 2023-04-17 | 相同训练任务上的高分不能保证视觉同异关系跨域；2+1+2=5 | 标准完成 | 仅报告：小型程序合成图切片，不推成熟多模态理解 |
| [Model Predictive Control with Self-supervised Representation Learning](https://arxiv.org/html/2304.07219v1) | 2023-04-17 | 在策略消费的 latent 加重构监督以改表示训练；2+1+2=5 | 标准完成 | 仅报告：任务相关和反退均存在，不据重构当控制可靠性 |
| [DINOv2: Learning Robust Visual Features without Supervision](https://arxiv.org/html/2304.07193v1) | 2023-04-17 | 无标签数据的语义近邻清洗、稳定训练和 teacher 向小尺寸交付冻结特征；2+2+2=6 | 标准完成 | 仅报告：冻结特征本身不提供跨任务数据覆盖证明 |
| [MiniGPT-4: Enhancing Vision-language Understanding with Advanced Large Language Models](https://raw.githubusercontent.com/Vision-CAIR/MiniGPT-4/f1a33af2274217f6d2b0bd60639a7e0e965392f0/MiniGPT_4.pdf) | 2023-04-17 | 具名项目事件：冻结视觉与语言两侧，只训线性跨模态桥并分两种数据阶段；2+2+2=6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#消费者适配冻结权重之外还会变化什么) |
| [Structured Pruning for Multi-Task Deep Neural Networks](https://arxiv.org/html/2304.06840v1) | 2023-04-17 | 把多任务裁剪准则与同预算从零训练分开，暴露轮次历史对结果的影响；2+1+2=5 | 标准完成 | 仅报告：多任务单数据人群的受限重训，不能归因部署速度 |
| [SpChar: Characterizing the Sparse Puzzle via Decision Trees](https://arxiv.org/html/2304.06944v1) | 2023-04-17 | 同时看矩阵结构、算子和实测计数器以定位稀疏计算瓶颈；2+2+2=6 | 标准完成 | 仅报告：已有稀疏工作量分账，CPU 结果不作为 GPU 稀疏加速采购证据 |
| [Bandit-Based Policy Invariant Explicit Shaping for Incorporating External Advice in Reinforcement Learning](https://arxiv.org/html/2304.07163v1) | 2023-04-17 | 将长期学习路径与固定专家回报分开估计，避免早期高回报永久压过可学习分支；2+1+2=5 | 标准完成 | 仅报告：玩具/控制数据，单调训练效用是假设而非部署保证 |

## 4. 证据与知识整合

### [Shall We Pretrain Autoregressive Language Models with Retrieval? A Comprehensive Study](https://arxiv.org/html/2304.06762v1)

v1 §§4–7 / Table 2：把检索近邻在预训练时送入带 chunk encoder 和 cross-attention 的 Retro，区别于给预训 GPT 下游串入检索；还比较 Retro++ 在 decoder 直接读最相关证据而 encoder 读额外证据。验证 PPL，GPT/Retro Small 17.76/12.99、XXL 7.86/6.72；k=2 固定条件并不说明库、QPS 与训练算力等价。作者 NQ Retro/Retro++ EM 40.9/54.1 同时变了证据读路径，不当作纯预训因果。不是所有任务都收益，检索索引、泄漏排除、长程记忆和端到端推理预算还要分担。Ch28 已覆盖预训时读取知识与下游串接的不同接口，留作此前实例。

### [RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment](https://arxiv.org/html/2304.06767v1)

v1 §3 / Alg. 1、§4 Table 2：从当前或输入模型多采候选，按 reward 筛取再对保留响应 SFT；是否刷新模型和数据改变标注支持。IMDB 生成同底模报告 reward PPO 1.0331、RAFT 0.4293，表列 PPL 同 9.9375。不将代理分数作人偏好，不声称所有优化不反传；只是不对 reward 穿过生成器做 RL 梯度，采样、打分、微调仍费。

### [Multimodal C4: An Open, Billion-scale Corpus of Images Interleaved With Text](https://arxiv.org/html/2304.06939v1)

v1 §§3–5 / Tables 1–2：在同文档把 CLIP ViT-L/14 图文相似度作为二分图边权，每句至多一个图；按指派关系交错，不等网页 DOM 位置。全版 103M 文档、585M 图像，较严子集成本和覆盖另计；Story-DII p@1 由所列已微调基线 77.2 到 93.9，MSCOCO 同列 97.6 到 95.7 有反侧。该配对质量不证明所有交错数据带下游收益或自动核验每条授权。

### [AutoSparse: Towards Automated Sparse Training of Deep neural Networks](https://arxiv.org/html/2304.06941v1)

v1 §§3–5 / Tables 1、4：前向掩码和梯度许可分开，对被掩权重留下逐渐减弱的梯度，从探索连接到后段更稀疏。ResNet50 约 80% 非结构稀疏，STR 76.19、AutoSparse 76.77，表列训练 FLOPs 0.54×/0.51×；WMT BLEU 27.49/27.57 接近跨种子标准差。保原稠密梯度、优化与掩码维护成本；不是支持该不规则稀疏的硬件实测。

### [TimelyFL: Heterogeneity-aware Asynchronous Federated Learning with Adaptive Partial Training](https://arxiv.org/html/2304.06947v1)

v1 §§3–4 / Table 1、Fig. 5：按估计响应目标分配客户端更新工作，并用计时聚合窗口而非单用固定人数。不把减少慢客户端训练与加快每个客户端混同；CIFAR-10 FedAvg 到 60%，其受控人口 TimelyFL/FedBuff/SyncFL 为 5.50/7.86/76.81 小时。相同聚合目标不消除可见参与、非 IID 与通信差额；作者把仿真和轻量设备实测另列，不能外推训练集群。

### [Prompt Engineering and Calibration for Zero-Shot Commonsense Reasoning](https://arxiv.org/html/2304.06962v1)

v1 §§2–3 / Table 1：对固定小选项任务交叉测试原提示、提示变体、控制输入校准及二者组合。Flan-T5-Large COPA 72.8/71.6/87.6/84.0（原提示/校准/提示工程/组合），CSQA 51.6/51.5/62.2/67.6；相互作用有正反。背景提示、选项词概率及实验选择成本限定结论，不把某个旧模型的任务交互推广到聊天或通用信心。

### [Improving Few-shot Prompts with Relevant Static Analysis Products](https://arxiv.org/html/2304.06815v1)

v1 §§3–4、7 / Table 3：给既定代码注释生成加入静态标识和数据流提示、带检索例的同模型对照。Java 表列 24.97（BM25）至 26.82（ASAP）；Python BM25+repo 则 24.93 高于 ASAP 24.56。是代码摘要代理得分，编译、阅读收益和语义正确还需独立测；提取、上下文和执行预算也不同。

### [Memory Efficient Diffusion Probabilistic Models via Patch-based Generation](https://arxiv.org/html/2304.07087v1)

v1 §§3–5 / Tables 1–2：位置编码加全局内容特征后逐块生成，峰值随划分下降；划分数 1/2/8 为 7.46/3.25/1.83 GB，LSUN Bedroom 的 FID 对应 22.4/24.1/66.1；CelebA 则 14.8/14.0/16.2。装入卡的局部计算与整图一致性是不同门，未核所有序列块的合计时延，不能把峰值下降写成免费加速。

### [The role of object-centric representations, guided attention, and external memory on generalizing visual relations](https://arxiv.org/html/2304.07091v1)

v1 Models/Training/Results、Fig. 1：用 28,000 张 SVRT 图训练，多次种子并评 14 种 5,600 张变体。物体中心表示、引导注意和外部记忆不是普遍保证；ESBN 在这一同图任务为随机水平，作者额外检验把对象单独居中按序呈现形成不同输入条件，不能用其单独成功证明原任务泛化。OCRA 没跑随机色切片，不能当同分母。用低成本程序合成测迁移反证，不推广到开放世界识别。

### [Model Predictive Control with Self-supervised Representation Learning](https://arxiv.org/html/2304.07219v1)

v1 §§3–4 / Table 1：在 TD-MPC encoder 的任务损失外给 latent 加由 decoder 读出的重构监督；同观测和规划任务观察样本效率。500k 步 Reacher 668→768，Cheetah 561→435，Finger 442→392，且部分方差大。重构仍占训练资源，能补哪些状态与是否控制有效必须分测，不写成一般收益。

### [DINOv2: Learning Robust Visual Features without Supervision](https://arxiv.org/html/2304.07193v1)

v1 §§3–7 / Tables 1–2：以种子图像库的相似检索和去重建立 LVD-142M，用 EMA teacher／student 在整图及 masked patch 层训练，并向小模型蒸馏，冻结特征分别服务图像级和像素级读出。相同有限迭代下，未清洗 vs LVD 的 ImageNet-A 59.4/73.9，ADE-20k 48.5/47.7 不是同时改善；相对 ImageNet-22k 训练的 85.9，LVD ImageNet-1k 85.8。训练优化消融中加 LayerScale/随机深度可稳定训练而 linear 83.2→82.0。数据去重、训练稳定、读出与 backbone 规模分别计，不能把相关结果当任意视觉任务无监督外推。

### [MiniGPT-4: Enhancing Vision-language Understanding with Advanced Large Language Models](https://raw.githubusercontent.com/Vision-CAIR/MiniGPT-4/f1a33af2274217f6d2b0bd60639a7e0e965392f0/MiniGPT_4.pdf)

同期项目论文 §§3.1–3.3、4–5：冻结预训 ViT/Q-Former 与 Vicuna，单独学出到语言输入的线性投影；约 5M 通用图文对训练后，作者仍观察语言不连贯，再用筛过的约 3,500 个图文对按聊天模板适配。初/后二阶段演示不是盲法全量同题评估；作者列出幻觉和细粒度感知失败，不能把示例相似当闭源模型因果对比，也无端到端省费保证。投影训练以外仍需预训骨干、样本和推理预算。Ch23 已覆盖冻结生产者而改变读口，不重复写入。

### [Structured Pruning for Multi-Task Deep Neural Networks](https://arxiv.org/html/2304.06840v1)

v1 §§3–4 / Tables 1–3：多个任务共享骨干时，按任务梯度的余弦差异改变滤波器保留优先级，和已有 Taylor 指标的迭代剪枝配对。NYUv2 约 83% 参数裁减的迭代行，分割准确率 35.83→41.70；低裁减行差很小。从头按类似大小重训还会改变优劣，表中各法学习率也不同；不能把阶段最优选择、重训历史或相近参数量当同算力同机制，能否加速仍取决于执行粒度及真实硬件路径。

### [SpChar: Characterizing the Sparse Puzzle via Decision Trees](https://arxiv.org/html/2304.06944v1)

v1 §§3–4 / Fig. 5、Figs. 9–10：对 600 个矩阵、三种 Arm CPU 和 SpMV/SpADD/SpGEMM 分别把输入局部性及运行计数器放入解释模型。十折均误差低于 4% 是所采指标对本域吞吐/带宽等的拟合，部分平台缺观测使拟合较差；SpMV 低局部性更受访存、较高局部性时分支等因素变重要。不是未知矩阵不用跑计数器的精度承诺，也不把相关重要性直接等同因果；GPU 或稀疏 Transformer 须另测。

### [Bandit-Based Policy Invariant Explicit Shaping for Incorporating External Advice in Reinforcement Learning](https://arxiv.org/html/2304.07163v1)

v1 §§3–4 / Figs. 1、3：将外部建议与仍在学习的默认策略看作随训练变化的两条回报曲线，用结构假设估计长程价值。两臂玩具固定臂为 0.5，学习臂终值既可低于也可高于它；当终值高时，短期抽样可偏向固定臂。Cart-pole 有近优专家，不证明任意建议下均加速或在分布变化中保持不变。较强模型依赖单调等假设，真实测量、探索预算与训练分账保留。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 未恢复的机构日档只在有可按日检查的同期目录或具名第一方正文后定点重开。智谱 `01e6313` 先对模型做 `.half()` 再分派，替代旧 checkpoint 加载和 offload 路径；仅可在取得精确公开推送／版本日档及对应兼容原件后定点重开，不把 09–15Z 结果推全窗。Sparks 等范围外内容只作排除、不推修订无差额；混元仅解除暂停后定点重开。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日独立回执](../_sources/daily-20230418/FINAL_INDEPENDENT.md)核路径与北京源窗、真实公告、15 项确版证据、MiniGPT-4 同期项目原件及固定仓 PDF、代表排除与三组替换版本，并确认无待写 Books；机构和具名时间缺口保留为 §5 终态。
