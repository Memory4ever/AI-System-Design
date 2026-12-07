# Daily Research — 2024-03-22

**规范：** V3
**窗口：** 2024-03-21 ～ 2024-03-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:40:14+08:00

## 1. 结论

今天最值得保留的不是单个加速数字，而是几组会改变设计与验收方式的对照：共享文档先编码再分支解码，节省的是重复编码而非每支的生成状态；测视觉上下文学习，需要让支持样例真的提供查询无法单独获得的信息；无动作视频在可分辨状态、充分覆盖与独立观测噪声下可以学到控制表征，但时序相关的外生变量使这一结论失去普遍性。RewardBench 则把配对排序能力与最终策略质量分成两件事。

共 36 个当窗候选家族达到本项要求的证据审阅（11 项深入、25 项标准），其中 3 项为旧材料的重要修订，1 项为已有论文家族的公开实现与权重产物。Books 整合 3 项：Ch13 的二维位置频率、Ch25 的无动作观测学习边界、Ch35 的同次训练快照重建评价权重；6 项已有覆盖、27 项仅报告。其余证据只在明确约束下成立，不外推为生产保证。主题发现边界、同家族日期判定及排除记录见 [DISCOVERY](../_sources/daily-20240322/DISCOVERY.md)。源站历史缺口已与候选证据隔离，独立验收范围见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research Index 与官方 RSS；2024 年 3 月近窗原文定点补检，3 月 29 日 Voice Engine 在窗外 | 受阻 | 当前索引页及 RSS 无该历史分页，不能从搜索未命中推断历史目录完整 |
| SRC-ANTHROPIC | Research / News 的官方主题目录；Claude 3 3 月 4 日发布及历史模型卡定点核对 | 受阻 | 当前目录页停在较新内容；本次定点未见 03-21 相关正文 |
| SRC-GOOGLE-AI | DeepMind [Blog 第 9 页](https://deepmind.google/blog/?page=9)跨过 2024 年 3 月，Google Research [3 月归档](https://research.google/blog/2024/03/)读到底；按窗口补查研究原文 | 已检查 | 2403.13793、2403.13499 回到作者原件，前者限可分离治理证据 |
| SRC-META-AI | [Meta Blog 第 8 页](https://ai.meta.com/blog/?page=8)读过 3 月和 2 月边界；以官方 Blog、Research 与 Project Aria 对齐 SceneScript | 已检查 | SceneScript 的跨日疑点单列，不重复立项 |
| SRC-QWEN | [Qwen Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)中 02-04 到 03-28 跨窗 | 已检查 | 该页没有窗内技术发布 |
| SRC-DEEPSEEK | 官方研究入口与 [DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL)原始 release 记录，落在 03-11/13/14 | 受阻 | 无可证明覆盖整个目标日的历史官方目录；组织 REST 限流，不等于零材料 |
| SRC-MOONSHOT | Kimi Platform Blog 可见最早 2024-05-29，定点查询机构项目来源 | 受阻 | 历史正文索引没有回溯到 03-21，组织 REST 限流 |
| SRC-TENCENT-HUNYUAN | 保持暂停，不访问目录、GitHub 或 T1 | 受阻 | 按接力授权未恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)与官方 release 页可恢复较近目录，按 2024-03 按题补检 | 受阻 | 当前目录不提供该日历史边界 |
| SRC-BYTEDANCE-SEED | 论文、Research 与机构 GitHub 入口；可恢复历史 API 的 offset 0/20/40 到实际可见边界，分类 1 为 47/52，分类 2 为 2/31 | 受阻 | 不能把 API 未返回的记录当作已排除；恢复形态见 §5 |
| SRC-BAIDU-ERNIE | 官方技术博客可见条目均明显晚于窗口；机构代码库定点补检 | 受阻 | 技术博客/当前 GitHub 索引不足以重建该日历史目录 |
| SRC-XIAOMI-MIMO | 小米 MiMo 首代开源项目和技术报告晚于窗口 | 不适用 | 本注册源在目标日尚不存在 |
| SRC-MINIMAX | 中英文官方 Blog、Agent Tech Blog 与 GitHub 可见范围，按日期与模型机制补检 | 受阻 | 公开可见历史页未回到 2024-03-21 |
| SRC-ARXIV | 官方 CS New/Cross/Replacement 同日快照；按四个主类主题与八个补类主题检索并查漏 | 已检查 | 宽页不是待全量逐项结清的队列；不使用 Catchup，窗口不含窗外修订 |
| 表外：[Ai2](https://allenai.org/blog/rewardbench-the-first-benchmark-leaderboard-for-reward-models-used-in-rlhf-1d4d7d04a90b) | 因 2403.13787 定点检查作者发布、项目资料及两条带区日期记录 | 已检查 | Ai2 Blog 只保留原日级标签，不从标签补造北京时间 |
| 表外：[NVIDIA Technical Blog](https://developer.nvidia.com/blog/?p=79917) | 由 EDM2 v2 Replacement 定点核对作者技术文章、关联 Git 版本与保存/重建实现 | 已检查 | 公开公告时间不等同 repository commit 时间，不宣称训练/指标复现 |

按需：当前未见目标窗内现场触发的会议批次、重要 release 或协议变更；候选晚于窗口的正式出版不改变首公开。每周来源不做扫描，Ai2 只核具体候选原始发布。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [BooookScore v3](https://arxiv.org/html/2310.00785v3) | 2024-03-21 | 重要修订：新增短故事单遍对照与 Mixtral 两工作流，缩小长书结果的外推；不重复评分 | 深入完成 | 仅报告：ROUGE-L 与书长连贯性不属同一评价 |
| [The Expressive Power of Transformers with Chain of Thought v4](https://arxiv.org/html/2310.07923v4) | 2024-03-21 | 重要修订：构造明确加入 multi-pre-norm/严格因果等条件并拆清位置假设；不重复评分 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md) |
| [AutoMix v3](https://arxiv.org/html/2310.12963v3) | 2024-03-21 | 重要修订：新增强制逐级升级的 chained 对照与价格比敏感性，限制三模型路由的收益；不重复评分 | 深入完成 | 仅报告：受测候选池、造价口径及路由实现 |
| [EDM2 reference implementation and snapshots](https://developer.nvidia.com/blog/?p=79917) | 2024-03-21 | 公开时间剖面快照与重建接口，能从同一训练运行制备新评价权重而非复训；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-转换与发布) |
| [Beyond Inference](https://arxiv.org/html/2403.12981v1) | 2024-03-21 | 按数据路径拆分服务瓶颈，发现 input transfer baseline 可逆转推理单测对整机的判断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md) |
| [OSSCAR](https://arxiv.org/html/2403.12983v1) | 2024-03-21 | 层输出重构下联合选择整组 head/neuron，按低秩更新降低搜索代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 pruning/quality 对照，未扩充分阶段服务判断 |
| [Towards Better Statistical Understanding of Watermarking LLMs](https://arxiv.org/html/2403.13027v1) | 2024-03-21 | 从固定偏置转为按分布取舍平均检测信号与输出 KL；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定水印族下的平均权衡，不证明来源身份 |
| [BiLoRA](https://arxiv.org/html/2403.13037v1) | 2024-03-21 | 以分组训练数据分开学习低秩方向和值，改变小样本适配的正则化入口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 LoRA 变体，未验证大规模泛化 |
| [Subgoal Diffuser](https://arxiv.org/html/2403.13085v1) | 2024-03-21 | 用离线可达性代理选择 diffusion 子目标密度，避免短视距 MPC 在长任务停住；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定控制器与可观测场景，不当通用 world model |
| [Simple Ingredients for Offline Reinforcement Learning](https://arxiv.org/html/2403.13097v1) | 2024-03-21 | 增加覆盖反而损伤小容量 actor/critic，容量对照修正混合数据策略；3 + 2 + 2 = 7 | 深入完成 | 仅报告：MOOD/D4RL 的离线连续控制，待语言任务或真实环境验证 |
| [Encode Once and Decode in Parallel](https://arxiv.org/html/2403.13112v1) | 2024-03-21 | 将任务 prompt 移到 decoder，以同一源文档表示服务多路生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专门 encoder-decoder 配置和数据协议，不改 decoder-only KV 路径 |
| [AdaFish](https://arxiv.org/html/2403.13128v1) | 2024-03-21 | 利用低秩适配的矩阵维度构造非对角二阶更新，而非按参数逐元素估计；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 loss、rank 与局部收敛实证 |
| [VL-ICL Bench](https://arxiv.org/html/2403.13164v1) | 2024-03-21 | 用零样本无法直接回答的协议区分任务内归纳与普通多模态答题；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Towards Robots That Know When They Need Help](https://arxiv.org/html/2403.13198v1) | 2024-03-21 | 分开语言偏好与场景可行性，用后者改写何时询问用户；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实验环境的询问/任务成功权衡，不保证动作安全 |
| [SC-Tune](https://arxiv.org/html/2403.13263v1) | 2024-03-21 | 区域 caption 再定位作为独立质量检查与训练信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：闭环一致性不等对象描述真实或全面提升 |
| [AFLoRA](https://arxiv.org/html/2403.13269v1) | 2024-03-21 | 分 stage 冻结 A/B，区分平均 trainable 参数与实际反传时间；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单基模 GLUE 证据，不推荐替换通用 LoRA |
| [CodePLAN](https://arxiv.org/html/2403.13271v1) | 2024-03-21 | 将计划与代码设为不同训练输出，并分离计划抽样与代码排序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定受测良性编程任务和采样预算 |
| [An Analysis on Matching Mechanisms and Token Pruning for Late-interaction Models](https://arxiv.org/html/2403.13291v1) | 2024-03-21 | 分解 MaxSim 的词重合贡献，并分开文档 token 选点和 query ANN 剪枝；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部索引质量–存储折中，不当作 RAG 端到端证明 |
| [Rotary Position Embedding for Vision Transformer](https://arxiv.org/html/2403.13298v1) | 2024-03-21 | 从单轴转为每旋转通道混合方向，核验与绝对位置共存的分辨率边界；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` [Ch13](../../../../books/part-02-model/13-position-encoding.md#连续二维位置编码需要显式坐标身份) |
| [PuzzleVQA](https://arxiv.org/html/2403.13315v1) | 2024-03-21 | 以分阶段真值提示区分看错、归纳失败和后续推演失败；2 + 1 + 2 = 5 | 标准完成 | 仅报告：定位方法限该抽象图样集，不当内部推理真值 |
| [AGFSync](https://arxiv.org/html/2403.13352v1) | 2024-03-21 | 按图文事实、合理性与美感构造图像偏好对，比较评分组合的训练后差别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 SD 数据和模型裁判有同源偏差 |
| [Sector-Shaped Diffusion Models](https://arxiv.org/html/2403.13408v1) | 2024-03-21 | 用共享采样噪声与条件光流分担跨帧一致性，而非在每层做时序交互；2 + 2 + 2 = 6 | 标准完成 | 仅报告：题设视频与可得光流下的生成取舍 |
| [HyperLLaVA](https://arxiv.org/html/2403.13447v1) | 2024-03-21 | 将静态 projector 与语言后层部分权重变成依赖输入的 adapter 参数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部质量消融，无稀疏路由/时延证据 |
| [Improved Baselines for Data-efficient Perceptual Augmentation](https://arxiv.org/html/2403.13499v1) | 2024-03-21 | 控制 backbone 和训练条件后，重估冻结视觉桥接的注入位置与 token 成本；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#选择原-token合并内容与学习查询) |
| [Counterfactual Inception](https://arxiv.org/html/2403.13513v1) | 2024-03-21 | 双模态证据约束反事实提示，测其对视觉幻觉相对无额外提示的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限推理期校验，不是事实保证 |
| [What explains the success of cross-modal fine-tuning with ORCA?](https://arxiv.org/html/2403.13537v1) | 2024-03-21 | 拆解预对齐和最终微调，给出匹配训练下前者并非必要的反证；3 + 1 + 2 = 6 | 深入完成 | 仅报告：小规模 ORCA 对照，不外推全部 multimodal connector |
| [VL-Mamba](https://arxiv.org/html/2403.13600v1) | 2024-03-21 | 视觉连接器承担二维非因果扫描，语言主干保留一维因果 SSM；2 + 2 + 2 = 6 | 标准完成 | 仅报告：连接器原型证据，不证明端到端速度或外推 |
| [Building Pretrained Language Models Using Translationese](https://arxiv.org/html/2403.13638v1) | 2024-03-21 | 分开翻译语料质量过滤与少量原生文本续训，以对照限定数据替代边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数千万参数、有限语言和任务 |
| [Grounding Spatial Relations in Text-Only Language Models](https://arxiv.org/html/2403.13666v1) | 2024-03-21 | 位置 token 可读性取决于专门空间训练，而非附坐标即可；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检测框与合成空间关系，不等视觉理解 |
| [Different Tokenization Schemes Lead to Comparable Performance in Spanish Number Agreement](https://arxiv.org/html/2403.13754v1) | 2024-03-21 | 同模型改变词素切分检验“显式词素边界必需”的局部反例；2 + 1 + 2 = 5 | 深入完成 | 仅报告：近天花板的西语限定词，不改变训练 tokenizer 设计 |
| [Towards Principled Representation Learning from Videos for Reinforcement Learning](https://arxiv.org/html/2403.13765v1) | 2024-03-21 | 拆分独立和时序相关观测扰动，给无动作视频状态学习的上界条件与受限反例；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition) |
| [RewardBench](https://arxiv.org/html/2403.13787v1) | 2024-03-21 | 并列明确/隐式奖励、难例和旧偏好集，暴露切片和训练人口对排序解释的影响；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#evaluation-必须独立于-reward-model) |
| [Evaluating Frontier Models for Dangerous Capabilities](https://deepmind.google/research/publications/78150/) | 2024-03-21 | pilot 阴性结果必须绑定模型和任务涵盖范围，并将早期信号与部署决策分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Bridge the Modality and Capacity Gaps in Vision-Language Model Selection](https://arxiv.org/html/2403.13797v1) | 2024-03-21 | 把仅有描述时的跨模态偏差与总体排名的分布偏差分开诊断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型池零样本图像分类的有条件预筛 |
| [ZigMa](https://arxiv.org/html/2403.13802v1) | 2024-03-21 | 跨层重排连续扫描保留部分空间邻接，单层串行路线不等各向 scan 并行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 SSM 生成网络与评价条件 |
| [Editing Massive Concepts in Text-to-Image Diffusion Models](https://arxiv.org/html/2403.13807v1) | 2024-03-21 | 把编辑成功与未编辑类保持、规模和局部性分验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：良性图像概念纠错试验，非通用删除保证 |

## 4. 证据与知识整合

### [BooookScore v3](https://arxiv.org/html/2310.00785v3)

同家族 [v2 原始依据](https://arxiv.org/html/2310.00785v2) 已有书长分段、hierarchical 合并与 incremental update；本窗是 v3 Replacement，不重新审首发。v3 §5 表 2 追加 Mixtral-8×7B，两个工作流都可跑完但并非同等表现，原开放模型 LLaMA2-7B 的 incremental 失败也不等该类方法对所有开放模型不可用。附录 E 表 5 对 4,000–6,000 词 SQuALITY 的 GPT-4 单遍及 256/512-token 分段增量生成测 ROUGE-L，单遍更高；相应 BooookScore 当版尚未提供。附录 F 的单配置无明显长度相关不代表评估消除了长度偏差。新证据只限制“所有长度都宜分块”与“开放模型不能增量”；不混用参考重合与连贯性，不借 SQuALITY 证明长书事实保持。

### [The Expressive Power of Transformers with Chain of Thought v4](https://arxiv.org/html/2310.07923v4)

对照 [v3](https://arxiv.org/html/2310.07923v3) 和 v4 §2.1、§3.2–3.3 Theorem 1–2：中间 token 数与表达力联系原稿已有；本次明确构造要用 multi-pre-norm、log precision、理想化 saturated attention 与可识别起始 token 条件，机器模拟还需要严格因果，自动机构造则可放宽该项。不同复杂度上下界不能无条件移给标准 finite-precision softmax LLM；表达力与训练能否学到、工程成本分别验。[Ch8「Context 与 Working Memory 决定可计算的层级深度」](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#context-与-working-memory-决定可计算的层级深度) 已通过分步读写和受限形式构造区分步数/可见性/精度与学得、交付；不因修订重写完整理论族。

### [AutoMix v3](https://arxiv.org/html/2310.12963v3)

同家族 [v2](https://arxiv.org/html/2310.12963v2) §4.2 已有三模型与 union 对照。v3 §4–5、Fig. 6–7 新设只能小→中→大的 chained 政策作对照；受测 Llama2-13B/70B 与 GPT-4 的少样本上下文任务中，联合决策可直接跳级，省去部分必付的中档答复/验证费用，在作者 cost 函数下胜过其对照。主要归因为决策空间不同，并没有在相同访问路径逐项关掉 verifier 的因果分解。价格比是作者假设的敏感性场景、不是实际生产报价；验证输入上下文、重复采样、提示任务依赖和候选池联动均限制外推，v3 图注/附录具体模型文字有不一致，以 §5.2 文本说明与附录 B.2 建模为局部依据，不照录收益率或通用成本最优。

### [EDM2 reference implementation and snapshots](https://developer.nvidia.com/blog/?p=79917)

[原论文](https://arxiv.org/abs/2312.02696v1) 先公开，不把 magnitude-preserving denoiser 或 post-hoc EMA 理论移到这里。作者窗内正式公告链接 [参考实现与 raw snapshots](https://github.com/NVlabs/edm2/tree/d8299d3c6a037da7e97a3feb013c679d4cde07ba)。该版的 [training/phema.py L73–85、L91–110](https://github.com/NVlabs/edm2/blob/d8299d3c6a037da7e97a3feb013c679d4cde07ba/training/phema.py#L73) 训练期跟踪两个 power-function profile，重建时用保存标识中的时间和相对标准差求系数；[reconstruct_phema.py L85–94、L121–145](https://github.com/NVlabs/edm2/blob/d8299d3c6a037da7e97a3feb013c679d4cde07ba/reconstruct_phema.py#L85) 只纳入目标训练时刻及以前的快照、目标时刻须有保存点，参数以 FP32 累积后转 FP16；buffers 随输入副本读取而非一起按系数拟合。该结果是可评价/推理权重，不是含 optimizer/cursor 的训练恢复；不能从最后单个权重倒推。精确版 README 区分训练实验用每 8 Mi 图像快照与公开的每 64 Mi 图像快照及其存储开销，后者属作者验证而非本次运行结果。重建精度还依赖输入剖面覆盖、系数条件数和目标配置。

已整合至 [Ch35「Checkpoint 转换与发布」](../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-转换与发布)：在“选已有 checkpoint”与“向未来提出 checkpoint”之间补上“在已保存训练时点重建新平滑权重”的发布产物，区分在线 EMA 备选、参数与 buffer、以及恢复所需状态。

### [Beyond Inference](https://arxiv.org/html/2403.12981v1)

§2.3、§4.2–4.4 Fig. 6–7：i9-13900K + RTX 4090 上用 Triton、TensorRT 比较 JPEG 解码/resize、传输与 ViT，分别测零负载分量和优化吞吐。中等图像是 121 kB、500×375；小/中图像 TinyViT 的所谓 inference-only 反而更慢，因它传输解压后的图像，整链 GPU 预处理只传压缩输入。大图像则可能使预处理成为吞吐瓶颈，补 GPU 算力不能无条件线性消除。各图不代表生成 LLM 的 prefill/decode，不把视觉负载比例当作通用服务预算。[Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md) 已明确按入站、排队、阶段计算与下游阻塞分开计费；此材料给出另一个输入模态的反例。

### [OSSCAR](https://arxiv.org/html/2403.12983v1)

§3–4 把整组删除变成带结构的层输出平方重构优化，逆更新使局部交换无需每次重做全量代数；并不证明全局搜优。§5.2 表 2、附录 B.1：在 C4 128×2048-token 样本校准、V100 32GB + CPU offload 条件下，比较 OPT 的 WikiText-2 perplexity 与原文受测推理加速比（相对 dense），不是直接以等 sparsity 比；ZipLM 需改造 CPU offload，并关闭其第二阶段随机搜索，较大 OPT 只可比 MP/MP+，不能把表中优势外推到全量 task accuracy/吞吐/SLO。剪枝额外成本与实服效益分别核算；本次未运行。

### [Encode Once and Decode in Parallel](https://arxiv.org/html/2403.13112v1)

§2.2/§3.3：PiE 对每个任务 prompt 编码同一文档；PiD 编码文档一次，多个自回归 decoder 分支都 cross-attend 同一 encoder memory。各路输出状态不共享、并行的是路与路而非路内 token。§5 表 2/3/5 与 Fig. 4：A100 对 T5-base/large、MultiWoZ、ACI-Bench、RadQA 比较单请求与 batch。30 slots 的效果不能带到 2–6 个问题；长度差使 batched decoding padding 仍吞时间，人工分解也会改变任务和胜负。没有 decoder-only 同条件证据；不复制推理倍率。

### [VL-ICL Bench](https://arxiv.org/html/2403.13164v1)

§2 的传统 VQA/caption 对照显示，更多示例并不可靠地测出新规则学习。§3.1/4.2 表 1、Fig. 4/5 用图文支持集、图文/图片输出和 0/1/2/4-shot 对照；作者观察每种受测任务至少有一个模型改善，不能把跨模型择优说成任一系统普遍学会任务。§4.3 区分增加有效 shots 与重复支持集，并核不同任务上 prompt 格式、上下文和基模差异。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的「少量支持、视觉提示与持久工作状态」已要求样例身份与被迁移概念显式，结果不作通用多模态 ICL 能力保证。

### [Improved Baselines for Data-efficient Perceptual Augmentation](https://arxiv.org/html/2403.13499v1)

§3.2、§4.1–4.3 表 3–6：冻结感知编码器与 LLM，固定每个任务的 backbone、数据、增强和统一训练框架，重做 LiMBeR/MAPL/eP-ALM；仍保留每方法调参预算与不同骨干原论文结果不可横比。DePALM 的 query pooling 减少向第一层前缀注入的 perceptual tokens，许多受测低数据条件下比同映射内层注入稳，轻量 cross-attention 则出现不稳定；LiMBeR(all) 仍可拿更高的平均分，而训练耗时优势来自 AudioCaps 表 4 的训练对照（附录 C.3：单节点 8×V100 32GB），不是端侧推理加速、任意数据预算或所有 cross-attention 的否定。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#选择原-token合并内容与学习查询) 已承载查询汇聚的可学习瓶颈、原表示读取成本和细节回归的取舍，本组对照不扩写机制。

### [VL-Mamba](https://arxiv.org/html/2403.13600v1)

§3.2 Fig. 2–3、§4.4 表 2–5：ViT/CLIP、SigLIP 类编码器产出 patch，视觉 selective scan 先处理视觉的非因果二维排列，结果与原 patch 表示合并再供语言 Mamba。表 4 对比 connector，表 5 比较 forward/backward 与多方向 cross-scan：同一受测配置两者在 VQAv2 相同，不在全部任务等价。表 2 主干的数据和 token budget 联变，表 1 也非 Transformer 与 SSM 逐条件对齐；§5 不提供优化后的整机速度/显存或长序列替代证明。

### [RewardBench](https://arxiv.org/html/2403.13787v1)

§3.1–4.2、表 1：同一 prompt 下比较 chosen 与 rejected。显式 scalar classifier 与 DPO 的 policy/reference 对数概率差都能投影为 pairwise 排序，但这不校准绝对 reward。各切片单列基础 chat、难例/似真错误、应答与拒答、可验证推理；v1 的现有偏好测试集另记其各自来源和计分。§5.2–5.3、讨论：常规题与难切片差异大；较高旧测试分可能来自训练已接触同源分布，整体表也混合模型大小、基模和训练数据，不能因某算法组分高就作因果归因。真实策略的候选人口、搜索和下游评价仍须独立验收。作者文章/视频与 arXiv New 作为一个家族，不按 artifact 数重复计数。

### [Evaluating Frontier Models for Dangerous Capabilities](https://deepmind.google/research/publications/78150/)

只采可分离的防御与治理证据：作者研究页、v1 原件 §1–2 与 §9 的评估边界。pilot 针对选择的 Gemini 版本及有限任务；作者没有看到强危险能力的证据，同时仍标注早期风险信号。它不能推出其他版本安全、覆盖充分或部署阈值已达标；报告不摘录可用于复现的攻击流程、任务内容或工具设置。[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 的威胁模型、系统权限边界与证据分层已保留测试通过不担保生产安全的采用条件。

### [Towards Better Statistical Understanding of Watermarking LLMs](https://arxiv.org/html/2403.13027v1)

v1 §2.1–2.4 将检测所依赖的平均信号设为下界，以平均输出 KL 为代价作约束优化；精确渐近结论须遵从论文假设，非平稳时另有依赖变化量的界。§3 说明 perplexity 不等分布扭曲，§5.1–5.2 表 1/Fig. 2 的 LLaMA-7B、C4/LFQA 对照固定假阳性口径，比真实输出均值与绝对身份识别更窄。不转述绕过或攻击试验，不把该族局部 Pareto 当作来源归属、模型水印普适检测或短文本保证。

### [BiLoRA](https://arxiv.org/html/2403.13037v1)

v1 §3.1–3.2 把低秩更新写成伪奇异向量和值两组，分别用训练子集做内/外更新；外层数据是训练资源，不是最终测试集。§4 的 GLUE/生成对照和表 5–9 涉及 RoBERTa、DeBERTa、GPT-2 等，保留参数量近似、秩以及正交正则和初始化会影响归因。表 8 某些实验总时优势来自少轮数，附录 G.2 应分别读每次更新成本与达标总时间；不给任何 LoRA 训练速度或防过拟合保证。

### [Subgoal Diffuser](https://arxiv.org/html/2403.13085v1)

v1 §IV-B/C、§V：条件 diffusion 给粗到细子目标，离线轨迹学到的可达时间分布决定何时插入更密的目标；短视距 MPC 仍负责完成组间段落。按相同控制器对照模拟中的固定/适应分辨率并有物理演示；过疏不可达、过密使短开环近似无进展。可达性近似依赖数据采集策略、离线状态覆盖及动力学接口，不能用分布支持替代真实可达性，不进入通用 world-model 行动保证。

### [Simple Ingredients for Offline Reinforcement Learning](https://arxiv.org/html/2403.13097v1)

v1 §3 表 1 中 MOOD mixed-objective 是 same-objective 数据的超集，保持目标任务数据后追加相关不同任务，标准浅层网络下多种算法退步；这不是“目标样本被删”的解释。§4–5 比较更宽深 actor/critic、现代块、训练与算法变化，容量是受测的重要条件，actor 影响更明显。相近容量的简单与现代块按文中配置比较，不能剥离所有训练算力与优化差异；D4RL 的结果也不证明语言策略或任意更杂数据的扩展律。

### [AdaFish](https://arxiv.org/html/2403.13128v1)

v1 §3.1–3.4 和 Alg. 1 把低秩因子梯度做成小矩阵的跨秩相关性估计；Fisher/Hessian 联结依赖负对数概率等假设，不等同任意损失的实测全 Hessian。§4 的收敛复杂度阶与 AdamW 对照相同，不能读成理论更快。§5 小 rank PEFT 的分类和文本任务对照给出 loss/准确度随训练进程变化，仍支付小矩阵预条件和搜索，较少 epoch 不等墙钟或分布式收益。

### [Towards Robots That Know When They Need Help](https://arxiv.org/html/2403.13198v1)

v1 §III–IV 对 KnowNo 类基线另加入当前场景的 affordance 评分，降低“模型答得确信但当前对象/场景不支持”的错误。台面模拟和真实室内实验同时对照任务完成与求助，不只报拒答量；最强评分方案仍可能使用同一模型家族并继承场景检测与先验误差。阈值不是跨场地安全校准，人类反馈与控制器仍有代价；只讨论良性任务中的问询和拒绝，不转成无人值守控制或实体安全保证。

### [SC-Tune](https://arxiv.org/html/2403.13263v1)

v1 §3.3–3.4 交替训练描述器和定位器：区域生成 caption 再定位，前者用重定位 IoU 反馈穿过不可微采样，后者用伪 caption 做监督训练。§4.2 表 1 的 Qwen-VL 等闭环分数提升，阈值是 IoU>0.5，不是逐词真假；§4.3 表 3 的 in-domain RefCOCO 单向理解有轻微退步。两端可共适应自己的表达；买到回指一致性不能视为一般语义更强。

### [AFLoRA](https://arxiv.org/html/2403.13269v1)

v1 §4 以梯度变化指标和预定时段逐步冻结低秩投影矩阵，特征缩放向量继续训练。§5 Fig. 3 与附录 A.2 在 RTX A6000 上测 DeBERTaV3-base 六个 GLUE 子集，AFLoRA 训练时间低于 ELoRA、和普通 LoRA 大致同级，平均可训练参数比不能换算墙钟。§6 表 2 保留全程冻结、全程训练和自适应的同 rank 对照，部分得分依赖裁剪层、评分法和训练时段。

### [CodePLAN](https://arxiv.org/html/2403.13271v1)

v1 §3–4.4 表 2–4：在良性代码题，用参考答案生成求解计划作训练标签；小模型分别学习计划与代码，推理用模型自身计划。APPS/MBPP 的受测模型与任务下，计划和代码联合训练、增加采样计划及外部排序是不同干预；测试用例通过率和采样次数不能证明计划忠实、一般软件安全或固定时延下的收益。

### [An Analysis on Matching Mechanisms and Token Pruning for Late-interaction Models](https://arxiv.org/html/2403.13291v1)

v1 §3.2–3.4/§5 表 1–4 拆开 ColBERT 的近似 ANN 取候选与完整 MaxSim 重排、COIL 的精确词匹配；词重合贡献明显，但语义项不能全丢。删文档 token 减索引存储，删 query ANN lookup 减候选集成本，二者不是同操作。MS MARCO/TREC 的部分保留率满足作者的 TOST 等价口径，BEIR 上 COIL 更敏感；这不是所有域 50% 可删、引用质量不降或端到端 RAG 延迟保证。

### [Rotary Position Embedding for Vision Transformer](https://arxiv.org/html/2403.13298v1)

v1 §3.2 Eq. 12/14–15：轴向每对旋转通道只读一个轴，混合频率一对同时读 x/y，仍在 Q/K 内积中形成相对坐标差。§4.1 Fig. 3–5、附录 A.3：ImageNet-1k 从 224×224 同训练网格测 ViT-S/B/L 等在不同推理网格，混合优于轴向；叠 APE 可改善部分较小网格，相对纯混合在较大网格的增益会让步。此结论不覆盖改变 patch identity、采样尺度、位置坐标规范或无限外推。已写入 [Ch13 的二维位置编码段](../../../../books/part-02-model/13-position-encoding.md#连续二维位置编码需要显式坐标身份)，保留目标分辨率固定时的轴向/位置表备选。

### [PuzzleVQA](https://arxiv.org/html/2403.13315v1)

v1 §3.2/§4.1/§5.1 表 3，合成图样任务逐次给感知、归纳、演绎真值说明，不交最终选项。GPT-4V/Claude 3 Opus 在正确感知和归纳解释加入后明显改善，有些受测模型仍依赖演绎提示。说明 intervention 能区分受测环节，不是观察模型内部算法；多选答案解析有附加模型步骤，零样本、该模版、随提示受影响的结果不推出所有开放视觉推理。

### [AGFSync](https://arxiv.org/html/2403.13352v1)

v1 §3/§5.3/§6：代理评分从图文问答、合理性和美感选图像偏好对，再用 diffusion DPO 学 pair；SD 1.5 对多分量组合有消融，也在 SD 1.x/SDXL 做 TIFA/HPSv2 比较。评估与制备会共享视觉语言判断习惯，更多二阶段采样与筛选成本不消失，风格偏差与困难提示过滤会改变评价人口；不称自动评分已等同人类偏好。

### [Sector-Shaped Diffusion Models](https://arxiv.org/html/2403.13408v1)

v1 §3.3–3.4、§4.2–4.4 表 1–2：共享噪声配合时序条件（相对首帧光流）产生逐帧生成的一致性，而非显式视频时序模块。MHAD/MUG 的真实光流和另一个生成器估出的光流分开，对照改变训练/推理是否共享噪声；两阶段 T2V 在 MUG 仍不赢最强对照且依赖外部条件模型。结果不限于“更多参数”，但不测通用长视频、动作因果和可控环境。

### [HyperLLaVA](https://arxiv.org/html/2403.13447v1)

v1 §3.3–3.5 用输入表示作为 hypernetwork 条件，生成视觉 projector 与语言后层 adapter 的偏移，和 top-k 选择已驻留专家不同；小 adapter 也控制动态参数材料化成本。§4.2–4.4 对 LLaVA 类型基础配置和删减视觉/语言分支做多基准比较，但动态分支与额外适配训练联变，不足以证明 runtime 稀疏或跨任务吞吐。

### [Counterfactual Inception](https://arxiv.org/html/2403.13513v1)

v1 §4.1/§5.3–5.4 表 1–3 只核良性图像对象幻觉：将“应看实物而非接受语言先验”变成图文检查，与无额外提示和仅部分校验比较。额外候选生成和判别本身有模型调用成本，其误判会传入主模型；对象幻觉的特定实验不覆盖知识错、拒答正确或独立事实验证。

### [What explains the success of cross-modal fine-tuning with ORCA?](https://arxiv.org/html/2403.13537v1)

v1 §2–5 按 proxy 数据、embedder 独训和后续解冻阶段做控制；Fig. 2 下测到的 2D 任务与直接微调相近，1D 任务需要一部分但更多不单调受益，六项中四项主要来自后续 model fine-tuning。Appendix A 的小规模任务覆盖和配方限制不能用作“所有多模态对齐都无用”；保留原 ORCA 在该设计流派中的合理性，负结果只反驳这里的普遍必要性归因。

### [Building Pretrained Language Models Using Translationese](https://arxiv.org/html/2403.13638v1)

v1 §4–6 表 1–5：英/印地/古吉拉特语，28M/85M 是非 embedding 参数；同目标语言比较未过滤机器翻译、用干净语料训练的 TinyLM 过滤，以及额外干净文本续训。续训的 10% 是额外 token，不能将差异完全归于真实文本质量，过滤器本身也消费人类语料。评估支持受测数据短缺时作为替代入口，不证明同成本全替代或扩展到现代 LLM 的开放质量。

### [Grounding Spatial Relations in Text-Only Language Models](https://arxiv.org/html/2403.13666v1)

v1 §3–6 表 3/4：检测框量化成位置 token 后，只在小 VSR 数据上训练仍无明显好处；先用合成关系数据教模型读显式框再对任务微调才改善。分关系结果和规则基线不能归于模型从纯文字获得视觉，物体检测质量、可表达的框关系、训练所覆盖的关系与真实参照系仍是瓶颈。论文引用的跨模型分数不是控制视觉输入和训练数据后的胜负。

### [Different Tokenization Schemes Lead to Comparable Performance in Spanish Number Agreement](https://arxiv.org/html/2403.13754v1)

v1 §3.4/§4 Fig. 1、表 2、§7：自然词元类型受词频影响，另把同一复数用模型词表能支持的词素 token 人工输入；定冠词/不定冠词的单复数 log odds 保留微小差别，分类大体近天花板。干预没有以不同 tokenizer 重新预训练，不证明分词对各语言、长尾或序列成本无影响。该结论直接限制“显式词素边界是数一致的必要条件”，故在 5 分仍核反例与频率混杂。

### [Towards Principled Representation Learning from Videos for Reinforcement Learning](https://arxiv.org/html/2403.13765v1)

v1 §2、§4.1 Assumptions 1–3：潜状态发射支持域不交叠、视频采集覆盖、采集策略只读潜状态、可实现和预测可分离余量为正；在独立观测扰动下，时间对比/未来预测可在多项式样本量学状态解码器，再给下游 RL 使用，不包含 autoencoding 的保证。§4.2 Thm. 3 的 Ex-Block MDP 构造则依赖有限的解码器容量、下游只观测解码器输出，存在实例即使视频任意多也达不到有动作轨迹可实现的误差界。与 [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition) 以无动作视频训练表征、再用动作轨迹学习转移的案例前后衔接。工程建议是保留时序对齐的干预/动作数据并实测闭环，不是理论要求所有视频都带动作。

### [Bridge the Modality and Capacity Gaps in Vision-Language Model Selection](https://arxiv.org/html/2403.13797v1)

v1 §2.3/Fig. 2、§3–4 表 1：对只有文本描述的目标集，语言嵌入代替图像有模态差，平均名次代替目标名次有能力差；用可访问辅助集按类别语义搬运统计分别补偿。在 LOVM 23 个数据集、35 个候选模型的零样本分类下，目标数据依次留出，有噪估计重复；依赖源数据与文本标签支持，不能当目标图像验证或无标签发布批准。

### [ZigMa](https://arxiv.org/html/2403.13802v1)

v1 §3.2：每层重排、单方向 SSM 计算再逆重排，不同层循环使用空间连续路径；区别于让每层一次跑多个方向，沿序列相邻不等任意空间邻居等效。§4.2 Fig. 7–8 与 §4.3 表 2–4 分别给路径消融、受测 FPS/显存和图像/视频质量；video 直接三维扫描并不最稳，UCF101 主对照使用四张 A100、扩版本更多卡，不能从 FLOPs 输出部署结论。未将一个扫描顺序照搬到 VL-Mamba：后者改的是输入连接器，不是去噪主干每层。

### [Editing Massive Concepts in Text-to-Image Diffusion Models](https://arxiv.org/html/2403.13807v1)

v1 §3.3/§4/§5.2、§5.5：对良性的 ImageNet 别名纠错，分别测目标词命中、未编辑概念保持和多对象规模。表 4 的 140 个歧义类对比 UCE，Fig. 8 层数改变揭示局部性/编辑成功权衡；不提操作性攻击或规避。不从受测 alias/概念保持推出永久删除、避免隐私侵害、任意模型可移植或规模无上界。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

| 身份和停点 | 缺失理由、不采用范围、恢复条件 |
| --- | --- |
| [OpenAI Research](https://openai.com/research/index/)、[Anthropic Research](https://www.anthropic.com/research) | 可见索引未到目标日。需各自包含 2024-03-21 及邻日边界的官方日级历史页或存档；或恢复明确窗内的具体官方正文/带日期的 feed 条目。前者补本日机构主题切片；后者只重开该具名材料，不把定点命中当全日覆盖。 |
| [DeepSeek](https://www.deepseek.com/)、[Moonshot](https://platform.kimi.com/blog) | 当前档不到目标日，相关项目可证的 release 不完整，未把限流当无。需官方可分页历史项目/博客目录跨窗、或精确正文及窗内发布日期；分别由 §2 对应机构行恢复。 |
| [Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[MiniMax Blog](https://www.minimax.io/blog) | 当前目录快照早边界晚于本窗；需官方旧目录/近日历史存档跨窗，或具名原始材料（正文 + 日期）。仅定点补 2024-03-21 的有关模型/系统切片，不扩扫机构历年内容。 |
| [ByteDance Seed 公开论文目录](https://seed.bytedance.com/en/public_papers) | 历史 API type 1 缺 5 项，type 2 缺 29 项，不知漏项的日期或主题。需可阅的缺失分类页原件、官方目录快照或对应带日期正文；有逐项原件只重开该身份，完整补齐再更新覆盖。 |
| SRC-TENCENT-HUNYUAN（明确暂停） | 未访问。只在单独明确恢复授权后按目标窗口检查，不作为待主动完成工作。 |

没有将窗外材料移入本窗：SceneScript 已归前日，MergeKit 工具核心披露在旧日；详情见 [身份核验](../_sources/daily-20240322/DISCOVERY.md#原件身份与代表性排除)。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

核对 36 项候选及处置：历史原榜对应 31 个 New 和 3 个 Replacement，另有 DeepMind 受限评价和 EDM2 参考实现的独立公开事件。现场校准和复核查了 LlamaFactory、GeRM、通用近邻搜索、安全主题及重复发布等排除样本。MergeKit 的 2023 PyPI 原件已含惰性 DAG 加载，从当窗候选去除；SceneScript 与前日同核心不重计；RewardBench 合并同家族作者材料，不从 Ai2 页面日期标签推美国实际时钟。AutoMix 与 BooookScore 只采版本增量，标准项没有默认升格全文。整合位置及未恢复目录边界以当前磁盘为准；V3、链接和空白检查通过。

Books 写后检查：日报作者未编辑共享 Books，独立核对了 Ch13、Ch25、Ch35 的精确原件、实际段落及前后文。Ch13 保留轴向／混合及有限分辨率结论，Ch25 保留观测扰动、采集和下游仅经状态解码器观测的限制，Ch35 写出目标时点、数据身份、参数／buffer 重建差异及不能替代 resume。三处写后检查通过。
