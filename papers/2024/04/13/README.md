# Daily Research — 2024-04-13

**规范：** V3
**窗口：** 2024-04-12 ～ 2024-04-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:31:00+08:00

## 1. 结论

本日最值得留下的两项机制，一项改采样、一项改训练数据：图像扩散的条件外推不必全程开启，去掉区间外的空条件前向也不等于少做求解器步；图文表示的偏差不一定来自 encoder 没对齐，也可能是数据配对从未稳定描述下游要区分的属性。此外，ExeGPT 让长度分布进入离线配置搜索，但搜索通过不等线上 SLO 通过；OSWorld 展示了初态、动作与最终产物应怎样进入同一个评价合同，低任务成功率不能由可读的操作说明弥补。

共 30 个材料家族（29 个本窗 v1、1 个实质修订），4 项深入、26 项标准审阅均完成。Books 实际整合 2 项，已有覆盖 2 项，其余 26 项仅报告。两处书稿已通过独立写后检查。公告范围、机构止点、去重与排除见[发现记录](../_sources/daily-20240413/DISCOVERY.md)；数字是作者研究结果，不是本仓复现或生产承诺。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml) 4 月 1–21 日段，4 月 5 日与 14 日相邻；社区贴回指 4 月 4 日 | 已检查 | 无具名合窗技术正文 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Alignment](https://www.anthropic.com/news?subjects=alignment) 四月旧段及官方日期补检 | 已检查 | 无具名合窗技术正文 |
| SRC-GOOGLE-AI | [Google 2024 四月档](https://research.google/blog/2024/04/)至月底、[DeepMind p8–9](https://deepmind.google/blog/page/9/)四月旧段；双麦音频分离旧论文解读，不跨基础模型范围；RecurrentGemma 与 4 月 9 日作者报告去重 | 已检查 | 无 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog p8](https://ai.meta.com/blog/?page=8) 04-11 OpenEQA 与 04-15 邻段，目标日补检 | 已检查 | 无具名合窗技术正文 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/) 从 04-02 32B 至 04-16 批次与目标日定点 | 已检查 | 无具名合窗技术正文 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新说明](https://api-docs.deepseek.com/updates/)旧端，VL/V2 锚点及日期补检 | 受阻 | 缺当日可复查技术档，见 §5 |
| SRC-MOONSHOT | [博客](https://platform.kimi.com/blog)旧端、[官方仓库](https://github.com/MoonshotAI)至早期长上下文锚点，目标日补检 | 受阻 | 缺当日可复查技术档，见 §5 |
| SRC-TENCENT-HUNYUAN | 用户要求本批不恢复暂停来源；未访问或替代 | 受阻 | 仅在明确恢复授权后重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)旧端，定点 GLM-4/CogView3 | 受阻 | 缺当日可复查技术档，见 §5 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)两类 2024 官方列表至 `has_more=false`，49 实返均不在本日 | 受阻 | 总数和实返不一致，见 §5 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与[官方仓](https://github.com/PaddlePaddle/ERNIE)旧端，季度出版锚点和目标日补检 | 受阻 | 缺当日可复查技术档，见 §5 |
| SRC-XIAOMI-MIMO | [官方仓](https://github.com/XiaomiMiMo/MiMo)与[首报告](https://arxiv.org/abs/2505.07608)定点，来源系列在窗口后建立 | 不适用 | 无 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)可见旧端及 [04-17 abab6.5](https://www.minimax.io/news/abab65-series)锚点 | 受阻 | 缺当日可复查技术档，见 §5 |
| SRC-ARXIV | [04-12 原始 CS 公告回放](https://web.archive.org/web/20240412193638id_/https://arxiv.org/list/cs/new)，三组 334/54/233 到榜尾；按主线主题浏览、合并 ID、核关键精确版本 | 已检查 | 仅约定主题切片，不据宽榜宣称无遗漏 |
| 表外：[Lil’Log](https://lilianweng.github.io/posts/2024-04-12-diffusion-video/) | 04-12 视频扩散综述，逐类回指已公开工作 | 已检查 | 无新增机制或对照，不入选 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [We're Calling an Intervention](https://arxiv.org/html/2404.07304v1) | 2024-04-12 | 方言式扰动按字符、子词、词义拆分，数据规模不再是单一旋钮；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控变换、非自然方言 |
| [PEAVS](https://arxiv.org/html/2404.07336v1) | 2024-04-12 | 把整体感知同步与单片判断拆开，校准生成模型的时序评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定受扰视频与人评协议 |
| [Learn from Failure / TrialMaster](https://arxiv.org/html/2404.07382v1) | 2024-04-12 | 对形式验证搜索，正路径监督改为同时暴露失败尝试；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Lean 可判的狭窄任务族 |
| [EBAMA](https://arxiv.org/html/2404.07389v1) | 2024-04-12 | 推理时给对象绑定和对象保留设不同目标，避免只追单一 attention 峰值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部文本图像代理 |
| [AdaDemo](https://arxiv.org/html/2404.07428v1) | 2024-04-12 | 按失败初态与任务缺口重分配 demonstration 和采样，不再平均添数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖 reset、任务成功判据及示范器，未验真机 |
| [Learning to Localize Objects](https://arxiv.org/html/2404.07449v1) | 2024-04-12 | 让文本坐标参与监督，测试坐标读写是否让 VLM 具备额外局部空间能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：坐标指令配方和数据范围 |
| [WESE](https://arxiv.org/html/2404.07456v1) | 2024-04-12 | 试探与执行分工：廉价探索先产观察图，强代理只消费任务相关部分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：交互环境的局部成本对照 |
| [Scalable Language Model](https://arxiv.org/html/2404.07470v1) | 2024-04-12 | 适配器随任务增量写入，读取由向量检索决定而不假定可给 task ID；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索与持续学习的指定任务验证 |
| [LATTE](https://arxiv.org/html/2404.07519v1) | 2024-04-12 | head-wise 可训练阈值让低精度注意力粗筛有可调质量—计算边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：bit-op 计数非设备加速 |
| [PromptSync](https://arxiv.org/html/2404.07520v1) | 2024-04-12 | 测试态跨模态对齐用 per-class 原型约束，避免一份目标均值被类别偏斜主导；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CLIP 图像分类适配点 |
| [From Words to Numbers](https://arxiv.org/html/2404.07544v1) | 2024-04-12 | 给定同域示例的数值回归，分离 few-shot 行为与可学习算法声明；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成分布及作者 ICL 预算 |
| [Decomposing Label Space, Format and Discrimination](https://arxiv.org/pdf/2404.07546v1) | 2024-04-12 | 拆开解析可评性与语义判别，避免把格式遵从全部归给 few-shot 学习；2 + 2 + 2 = 6 | 标准完成 | 仅报告：preprint 的解析定义和任务反例 |
| [ObjBlur](https://arxiv.org/html/2404.07564v1) | 2024-04-12 | 对生成训练加空间局部难度课程，而非均匀提高全图分辨率或模糊度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：布局生成的局部训练日程 |
| [GLID](https://arxiv.org/html/2404.07603v1) | 2024-04-12 | 通用 query–mask 预训练时让 decoder 也学可迁移接口，不等下游从头装任务 decoder；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测视觉任务的迁移配方 |
| [Language Model Saturation via the Softmax Bottleneck](https://arxiv.org/html/2404.07647v1) | 2024-04-12 | 用冻结表示上的 head rank 干预区分窄读出、训练退化与数据量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Pythia 与受控线性预测头诊断 |
| [Observation-Driven Agent](https://arxiv.org/html/2404.07677v1) | 2024-04-12 | KG 邻域探索由观察反馈决定；对照无观察、相似／随机／生成事实；2 + 2 + 2 = 6 | 标准完成 | 仅报告：四个 KBQA 集合和图后端 |
| [Applying Guidance in a Limited Interval](https://arxiv.org/html/2404.07724v1) | 2024-04-12 | CFG 从全程单强度变为可独立验收的噪声区间和强度；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 CFG](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) |
| [Sketch-Plan-Generalize](https://arxiv.org/html/2404.07774v1) | 2024-04-12 | 将具身技能的任务级循环结构与由示范标定的神经动作概念分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：带物体状态的桌面模拟 |
| [Post-Hoc Reversal](https://arxiv.org/html/2404.07815v1) | 2024-04-12 | 以实际下游变换后的结果选 checkpoint，原模型排序可能反转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 transform 与可比验证集 |
| [GPTfluence](https://arxiv.org/html/2404.07840v1) | 2024-04-12 | 数据影响从单点模型评价扩到随训练步变化的可拟合轨迹；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理估计而非训练来源真值 |
| [Towards Faster Training of Diffusion Models](https://arxiv.org/html/2404.07946v1) | 2024-04-12 | 将 timestep 训练频率与 momentum 调度分别干预，针对作者的去噪难度差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限数据上的成组优化配方 |
| [ExeGPT](https://arxiv.org/html/2404.07947v1) | 2024-04-12 | 以 workload 长度分布和阶段 profiling 搜可行批量、并行和 P/D 编排；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 校准配置搜索](../../../../books/part-05-inference-system/56-inference-scheduling.md#从逐配置压测到校准后的配置搜索) |
| [OSWorld](https://arxiv.org/html/2404.07972v1) | 2024-04-12 | Agent 评价回读真实起始态与任务结果，不能用可读回复代替已执行；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 评估对象演进](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-snapshot-到-feedback-conditioned-policy评估对象也会演进) |
| [Ferret-v2](https://arxiv.org/html/2404.07973v1) | 2024-04-12 | 把全局读口、高清分块和局部特征绑定，避免把输入放大等同获取局部细节；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ferret 体系的分块与对齐复合改动 |
| [LLoCO](https://arxiv.org/html/2404.07979v1) | 2024-04-12 | 把静态长文的表示计算和领域适配预付，在线只取命中文档的有损表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：长文 QA 的离线换在线取舍 |
| [Language Imbalance Can Boost Cross-lingual Generalisation](https://arxiv.org/html/2404.07982v1) | 2024-04-12 | 固定预算改变语言比例，揭示平衡采样并非等价覆盖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：克隆词表与真语言反侧 |
| [Two Effects, One Trigger](https://arxiv.org/html/2404.07983v1) | 2024-04-12 | 控制图文共享因素是否稳定出现在配对 caption，区分表示簇分离与对象偏好；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 配对关系](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#均值间隔与配对关系必须分验) |
| [ControlNet++](https://arxiv.org/html/2404.07987v1) | 2024-04-12 | 把全链控制反馈换作从低噪训练样本的一步估计、维持像素代理监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已训 extractor 与训练/采样失配 |
| [Any2Point](https://arxiv.org/html/2404.07989v1) | 2024-04-12 | 投影只取可复用的位置编码，保留 3D token 本体并单独训局部适配器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测点云识别的迁移配方 |
| [Grokking as the Transition from Lazy to Rich Training Dynamics v3](https://arxiv.org/html/2310.06110v3) | 2024-04-12 | 重要修订：高阶与多 index 目标实验证据新增，DMFT 分析移出当前稿；不重复评分 | 深入完成 | 仅报告：多项式 GD 受限的扩展与删除 |

## 4. 证据与知识整合

### [We're Calling an Intervention](https://arxiv.org/html/2404.07304v1)

§3–6、Tables 2–4：将正字法、子词边界、词法句法、词义变换分别施策，在不同训练量与 mixed/full 组成下比较同一任务准确率。字符变换少量数据即改善后趋平，部分词义干预须大预算才跳升；无干预组仍领先多项。不是多用数据一律无效，也不是自然方言覆盖或 tokenizer 优劣排名。

### [PEAVS](https://arxiv.org/html/2404.07336v1)

§3–5：对野外短视频构造九类音画错位并取读者 1–5 主观标签，再拟合参考无关分数。作者验证的 Pearson 集合级 0.79 与片段级 0.54 不能合并；后者较低意味着不能依据这个分数独立验收一段生成视频或确定可感知同步时钟。

### [Learn from Failure / TrialMaster](https://arxiv.org/html/2404.07382v1)

§3–5、Fig. 5、Tables 2–4：合成 PropL 中保留成功、失败和回退路径，fine-tune 后用相同类型的 DFS/Lean 验证；无失败轨迹版本是直接消融。简单 ID 表现接近，上分主要在长证明 OOD；提升采样数或温度会多付 Lean 调用。调用数不是完整推理耗时，不外推复杂数学定理或无可靠验证器的 Agent。

### [EBAMA](https://arxiv.org/html/2404.07389v1)

§4–5（Tables 1–2）：以对象／属性匹配中的吸引和排斥项更新 noisy latent，另维持对象 attention，和 AnE/SG 对比并消融排斥项。默认 DDIM 50 步，前半段做额外 latent 更新；文本／图像相似度和人评改善不证明任意复杂场景的对象绑定正确，且需额外反向与句法解析。

### [AdaDemo](https://arxiv.org/html/2404.07428v1)

§III–VI、Tables I–III：能从初态 reset 时，失败后让专家从同一初态重新演示，不要求会纠正每个任意中间状态；低成功任务有上限地多收，按轨迹数调训练分布。RLBench 与 Adroit 共 22 个任务，相同收集器/策略架构及可比示范数量，RLBench 为三种子、每任务 100 episodes。部分最难任务增量很小，评估/reset 工时未完全入账，不能以示范条数代替真实采集费用。

### [Learning to Localize Objects](https://arxiv.org/html/2404.07449v1)

§3–4：同一文本接口将坐标编码用于区域描述、定位与空间关系目标；对照坐标表达、目标及伪数据来源后，保留作者 BLIP-2/LLaVA 路线的局部空间任务收益。跨任务提升不能只归单目标；伪数据和弱标注、不同图像/视频任务计分限制归因，不升级为真实几何或定位保证。

### [WESE](https://arxiv.org/html/2404.07456v1)

§3–4：弱探索与强执行分账，环境观察写入图，再用一跳取相关信息；对照无探索或不筛观察的边界。四种作者文字交互任务的成功率与成本随图质量、模型和环境变化；探索本身消耗动作与上下文，图是已观察记录，不等真实或完备环境。

### [Scalable Language Model](https://arxiv.org/html/2404.07470v1)

§3–4、Tables 1–3：JARe 与动态任务知识检索将可训练增量配合冻结骨干；BERT、T5 与 LLaMA-2 对照须区分是否给 task ID、是否 replay。BERT 与 T5 的汇总分别 2、3 runs，不把不同协议合为同效；未知任务、错误路由与不断增长的知识库仍要验代价。

### [LATTE](https://arxiv.org/html/2404.07519v1)

§III–IV、Fig. 4：先低精度打分按头门限筛键，幸存者用精细计算并复用粗阶段结果；在 DeiT/ImageNet-1K 与 GPT-2/WikiText-2 的计算—质量曲线做固定/可学阈值比较。作者极端点过滤 85.16%／89.91% 键时仍付质量损失；粗筛仍触达候选，bit-ops 不代表 HBM 流量、kernel 净速或线上尾时延。

### [PromptSync](https://arxiv.org/html/2404.07520v1)

§3–4、Tables 1–3：由代理源数据建双路类原型，用筛选过的增强视图类别概率加权对齐并加入 contrastive discrimination；跨域和 base-to-novel 支持作者配方，类概率本身可能先错，逐样本增强、反传及原型维护成本没有消失，不推通用 VLM 质量。

### [From Words to Numbers](https://arxiv.org/html/2404.07544v1)

§3–5、Figs. 1–2：同训练/留出样本，LLM 通过上下文读数值示例，传统方法用相同样本拟合；稀疏线性及 Friedman 非线性等模型排序不同，比较 MAE 和示例数增加的经验曲线。网页模型训练或潜污染未控制，sublinear regret 是经验现象，不是对任意序列的上界或成本优势。

### [Decomposing Label Space, Format and Discrimination](https://arxiv.org/pdf/2404.07546v1)

精确 v1 PDF §3–5：分开 in-space、in-format 和 discrimination，比较随机、相似检索、错标签示例及详细提示。对四个 instruction 模型，随机示例大部分收益可由标签空间/格式解释；相似检索能增判别，却可因全部示例同标签损失多样性及格式支持。分数依输出分类规则和任务，不声称分解是模型内部因果。

### [ObjBlur](https://arxiv.org/html/2404.07564v1)

§3–4、Fig. 1/Table 1：按对象与背景分配、逐步衰减训练图模糊程度；布局条件下与原配方、不同模糊方式比较全图和对象 FID，并报告三次运行变化。作者测试 GAN 与扩散分支，不保证一般文生图训练稳定或评价协议可跨配置拼接。

### [GLID](https://arxiv.org/html/2404.07603v1)

§3–4 和 Fig. 2：编码器、通用 decoder 与 queries 同做 masked image 预训练，下游换任务读出头并微调主体；对象检测、分割、姿态、深度中表现接近或超过分开的专用构造。不同目标和训练预算不能全归 decoder，亦不是冻结同模型零样本解决四任务。

### [Language Model Saturation via the Softmax Bottleneck](https://arxiv.org/html/2404.07647v1)

§3–6、Figs. 1/4–7、Table 1：小 Pythia 晚期部分任务退化，作者另在较大冻结骨干的表示上训练受秩约束的线性读出，并以 n-gram 的条件分布作维度代理。该干预说明线性读出能单独造成瓶颈，但共同出现的谱变化不是所有训练退化的唯一因果；约 1000 是实验域经验，不是任意词表、头或模型的最小宽度。

### [Observation-Driven Agent](https://arxiv.org/html/2404.07677v1)

§3–4、Tables 2–3：在观察、行动与反思之间回读局部多跳图；无观察及替代检索的消融说明部分增量来自图读取，不等图中谓词天然可信。不同集均用严格 Hits@1；作者的在线 Wikidata 与本地镜像有不同读取成本，未建立同硬件和并发的可迁移时延对照。

### [Applying Guidance in a Limited Interval](https://arxiv.org/html/2404.07724v1)

§3–4.3、Table 1、Figs. 2–4：只在校准的 (σlo, σhi] 放大条件差，外面是原条件预测 g=1，求解器步和条件前向继续；早期全程外推在合成分布可丢模。相同 EDM2-XXL 1523M / ImageNet-512 / 32-step deterministic Heun，FID 1.81（全程 g=1.2）→1.40（g=2、6/32 步、σ∈(0.19,1.61]）；FD DINOv2 的最优窗和 g 不同，不合报两个最优为一套设置。SDXL 是定性侧证；硬件、精度、并发、端到端时延并非完整披露。Ch24 在原 CFG 公式后落盘区分区间外省空条件分支与减少迭代，非作者核验正文及两侧衔接。

### [Sketch-Plan-Generalize](https://arxiv.org/html/2404.07774v1)

方法及 Tables 1–2：示范先约束符号草图，在模拟中以 model-based 搜索编排神经原语，再抽象可提升到更多物体的循环程序。PyBullet Franka 标准桌面/作用对象，和结构扩散等在大尺寸结构切片呈不同退化；假设已知的动作语义、框和可控环境阻止外推真机、动态碰撞和任意概念。

### [Post-Hoc Reversal](https://arxiv.org/html/2404.07815v1)

§2–4/作者语言实验：先冻结温度缩放、SWA 或 ensemble 的使用方式，再比较按原分数和按变换后分数选 checkpoint。噪声标签场景可出现原模型早过拟合而平均后较晚更好，指令微调有局部 MMLU 反转。选模型必须付评估和保存/组合 checkpoint 成本；不可将其读成取消 early stopping 或一般化净增。

### [GPTfluence](https://arxiv.org/html/2404.07840v1)

§3–4、Tables 1–3、Limitations：从记录的训练轨迹拟合 featurized simulator，用新实例特征估 test loss 或生成指标；指令训练表在 5 个留出 run 上对照 TracIn/Simfluence 等。跨测试样本泛化是局部拟合证据，采集完整轨迹仍昂贵，预测个别训练样本的作用不等逐条删除反事实或真实来源审计。

### [Towards Faster Training of Diffusion Models](https://arxiv.org/html/2404.07946v1)

方法、Fig. 6、Tables 2–3：对高噪近纯噪步减少后续训练频率，并衰减 Adam 动量、补学习率；分项消融支持有些设置更快达到 FID。ImageNet-128/CIFAR-10 的同迭代指标不等同墙时，也没有由模型同噪相似输出证明全部扩散目标景观平滑或唯一极小点。

### [ExeGPT](https://arxiv.org/html/2404.07947v1)

§3–7.9/Alg. 1：RRA 混用设备、WAA 分设编码和解码，后者付 KV 交接；离线用逐阶段 profile 和输入/输出长度分布仿真，近单调控制量用带容差 branch-and-bound。A40 PCIe／A100 NVLink/IB、T5/OPT/GPT-3 六配置，报告的 bound/吞吐仅这组 benchmark；与 FasterTransformer 的早停、compaction 等差异不全归搜索。分布变更须重搜，profiling <2 小时、搜索秒到分钟仅作者测量，近单调/尾时延和上线 SLO 不同。Chapter 56 已把离线提议、P/D service rate、KV transfer 与真实队列回归分开。

### [OSWorld](https://arxiv.org/html/2404.07972v1)

§2.1–2.2、§3、§4.2、§5：隔离快照、任务专设初始条件与运行后文件/应用状态判据，形成可重演的真实应用回归。v1 的 369 Ubuntu jobs 与需激活的 43 Windows 附加项不同；作者人类 72.36%、最强被测 12.24% 仅同版本受测模型/观察协议，工具接地与操作知识常失败，后续 361/Verified/2.0 不并入这些数。状态断言可检本次任务产物，不认证权限或安全；Ch66 已分开静态任务终态与动态 checkpoint/simulator、产物归属。

### [Ferret-v2](https://arxiv.org/html/2404.07973v1)

§3–5、Fig. 2、Tables 1–4：比较直接放大与分块，给全局/分块不同适配读口，再叠 DINOv2 和高分辨率中间对齐阶段。基础模型、数据和监督共变，细粒度定位、GPT-4 judge 的 refer、以及训练图像已见的 MLLM 切片不得合成定位真值或吞吐承诺。

### [LLoCO](https://arxiv.org/html/2404.07979v1)

§2–4、Table 1：AutoCompressor 在请求前做文档压缩，并检索对应嵌入，LoRA 让有限上下文骨干适配该分布。比较原文截断、top-5 passages 和无领域适配的压缩分支；裸压缩有时比无上下文差。128k 是原文口径，不等原模型同时读入 128k 个真实 token；速度数字不计全库更新、LoRA、索引与章节逐字证据。

### [Language Imbalance Can Boost Cross-lingual Generalisation](https://arxiv.org/html/2404.07982v1)

§3–5、Tables 1–2：同分布的英语语料用独立词表做对称 cloned languages，固定总体训练步骤改组成与时序；足够训练或容量时 90/10 可优于 50/50，由对应子词表示支持局部迁移。真实语言实验只支持少数语种受益，不排除语料相似性和词表/难度混杂，不能下发生产采样比例。

### [Two Effects, One Trigger](https://arxiv.org/html/2404.07983v1)

§3–7、Figs. 3–8、Table 1：112 个 OpenCLIP 模型里训练集大小混杂使跨模型 gap–表现相关性变号/改变；少数维度对质心分离贡献大，直接删除会跌分。合成 MAD 保持图像因子，改每条 caption 稳定出现的因素，测得图侧偏好随之移位；全局词频不能替代配对覆盖。不能把自然大规模图文现象唯一归因于稀疏 caption，也不能把压小 gap 当发布标准。 Ch23 在几何间隔/配对关系诊断前补配对数据覆盖的前提；非作者已核验新增段和相邻论证。

### [ControlNet++](https://arxiv.org/html/2404.07987v1)

§3.2–3.3/§4、Figs. 3–4/Table 1：从加小噪的训练样本得到单步 clean estimate，抽取边缘/深度/分割并与输入控制做循环一致性；省的是训练整条 rollout 反传，不是部署去噪步。SD1.5、512×512 的控制比较受条件 evaluator、数据和低噪范围约束；抽取器指标提高不等一般人感质量或任意条件准确。

### [Any2Point](https://arxiv.org/html/2404.07989v1)

§3–4、Fig. 2 与分类/适配器对照：冻结图像、文本或音频 backbone，另学点云 tokenizer；虚拟投影给各 3D token 分配原骨干位置编码，再在 3D 邻域做 adapter 聚合，而非先丢点成真实 2D 投影。点云分类验证迁移可行，但位置碰撞、采样与小任务评估不支持三维几何无损或任意模态均适用。

### [Grokking as the Transition from Lazy to Rich Training Dynamics v3](https://arxiv.org/html/2310.06110v3)

精确 v3 核 §§4–6 与 Additional Experiments 的高阶 Hermite/多 index 图（Figs. 14–15），并按其版本说明把移出的 DMFT 分析从新版证据排除。小双层网络、可调 initialization/target 拟合下可见训练先降、测试后降；未给所需样本、等待时间的通用公式，分类阈值甚至可使相同损失曲线看似出现或消失 grokking。不是 LM 任意训练目标的普遍归因。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。当前可执行的本窗工作已收尾。

- [DeepSeek 更新说明](https://api-docs.deepseek.com/updates/)、[Moonshot Blog](https://platform.kimi.com/blog)、[Z.ai Research](https://www.zhipuai.cn/zh/research)、[百度 ERNIE Blog](https://ernie.baidu.com/blog/zh/)、[MiniMax Blog](https://www.minimax.io/blog)：已查现存目录旧端、各自历史技术锚点及本日日期定向入口，缺逐日官方历史列表或带可信首公开日期的目标日技术原件。可接受同入口的 2024-04-12 历史抓取，或来源机构明确标注日期、内容和版本的技术正文。收到后仅重开各自 §2 对应行和本日受影响事件。
- [Seed 2024 论文列表](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)与[博客列表](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)到服务宣告末页，报 52/31 而实返 47/2，无可用 next token。不把空日期切片当完整覆盖；需更完整的机构归档、能续取遗漏差额的分页或当日带首公开依据的技术正文，仅回开 Seed 行。
- 混元依用户暂停；没有发起检查。仅收到明确恢复授权才重开本日对应入口。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

核对源日 arXiv New／Cross-list／Replacement 原榜 334／54／233、30 项候选的准确版次、贡献、对照和处置；用相邻版本与作者发布判断例证，Grokking v3 新增高阶与多 index 实验并移除 DMFT，RecurrentGemma 早先已披露的评估不重复。复查 LATTE 等的算量不等服务速度、AdaDemo 的同初态 reset、ICL 判别与格式分解、ControlNet++ 的训练步与部署步、OSWorld 的原版评价人口；移除图回读不具备可比服务条件的孤立时延数。定点抽检域外综述、应用、重复和有安全信号的排除，不构成宽榜全文召回断言。Ch24 和 Ch23 的写入均由非写入者 `apr13_v3` 对照 exact-v1 与前后段复核；Ch56／Ch66 的现有章节实际承载相应机制。V3、相对链接、Markdown 与空白检查通过。
