# Daily Research — 2023-09-30

**规范：** V3
**窗口：** 2023-09-29 ～ 2023-09-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T14:36:00+08:00

## 1. 结论

已恢复 arXiv 原始 CS 新榜三栏；18 条候选的本窗证据和 Books 决定已复核。Transformer-VQ 与 ViT Registers 分别进入 Ch22、Ch23，两处写后通过；DeepPCR 与 D-ODE 的已有覆盖不重复写。外围机构历史档案的缺口按 §5 隔离，不把初筛称为全网无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)重算 1,470 项，09-25 GPT-4V 系统卡至 10-03 DALL·E 3 系统卡之间无北京时间 09-29；当窗 Research 的有／无末尾斜杠 CDX 都空。 | 受阻 | 邻近的 [Research 回放](https://web.archive.org/web/20230930223302id_/https://openai.com/research/)不在窗口，需目标日研究档或具名正文。 |
| SRC-ANTHROPIC | [News 历史回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)的 `publishedOn` 字段跨北京时间 09-28 产品与 10-04 研究；现 [Research](https://www.anthropic.com/research) 结果载荷也是选编，09-29 未见；两精确路径当窗 CDX 空。 | 受阻 | 可见结构字段已查；需同期可枚举 Research 切片或具名一手正文。 |
| SRC-GOOGLE-AI | [Google Research 九月月档](https://research.google/blog/2023/09/)与[DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)跨窗无日标，两份 Publications 邻界回放都实取，未见可辨别目标日结果。 | 受阻 | 需目标日技术目录或可定日具名研究，不能以两个邻界壳页穷尽。 |
| SRC-META-AI | 窗内 Research 首页与[出版目录第 2 页回放](https://web.archive.org/web/20230928211412id_/https://ai.meta.com/results/?page=2&content_types%5B0%5D=publication)已核，后者实际列 5–6 月。现存第 23 页的 ZeroSeg 为 6 月同家族再刊；AnyMAL 按 #64。#56 已对读 09-27 机构稿，同贡献不在本窗重列。 | 受阻 | 仅保留同期完整结果页的外部缺口；具名处置不是机构档案受阻。 |
| SRC-QWEN | [原榜 #298 技术报告](https://arxiv.org/html/2309.16609v1) 对读 8 月 memo、09-25 模型代码及 09-28 README。Qwen main 六项显示结果实有四项落窗，HF 三仓落窗均为 README，Qwen-VL master 与 VL-Chat HF 无窗内项。 | 已检查 | 限所列项目分支和具名正文；论文不再计早期分发或长窗数字为新贡献。 |
| SRC-DEEPSEEK | [官方研究入口](https://www.deepseek.com/en/)英文及根路径，精确 CDX 无当窗捕获；官方 [DeepSeek Coder 33B base 仓元数据](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-33b-base)的创建字段为 BJT 10-28，非本窗。 | 受阻 | 仓创建不作公开时间，不外推为机构零发布；需同期技术切片或具名工件。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)及旧入口的精确 CDX 空，早期官网仓 master 有效日切片为空、无续页。 | 受阻 | 需同期可读原件；分支零不作机构零。 |
| SRC-TENCENT-HUNYUAN | 按授权暂停，未访问 | 受阻 | 只在用户授权后重开，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 精确 CDX 重试返回空；ChatGLM2 主分支有效日切片空，无续页；现[发布说明](https://docs.z.ai/release-notes/new-released)不覆盖目标日。 | 受阻 | 需同期原文或具体发布记录。 |
| SRC-BYTEDANCE-SEED | [2023 EN 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实得 11/11、无下一页，前后标日为北京 09-09 与 10-20；同范围 EN 技术博客查询返回空 | 受阻 | 论文切片已核；技术博客需同期可读目录或原件，不以空接口报零 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/) 精确 CDX 重试返回空；ERNIE release/v1.5 有效日切片空、无续页。 | 受阻 | 缺同期可定日研究公告；Git 分支不能替代技术目录。 |
| SRC-XIAOMI-MIMO | [系列官方仓](https://github.com/XiaomiMiMo/MiMo#updates)的 MiMo 系列早期发布始于 2025 | 不适用 | 限该系列 |
| SRC-MINIMAX | [MiniMax Blog](https://www.minimax.io/blog)英文与中文旧路径的当窗 CDX 均空；中文现入口迁到 minimax.cn，未提供可核目标日的结果。 | 受阻 | 需同期原件或可定日作者历史目录。 |
| SRC-ARXIV | [三栏原榜与具名记录](../_sources/daily-20230930/DISCOVERY.md#arxiv)已恢复 New 327、Cross 52、Replacement 203；七个重点修订已经对读，具名补筛与代表排除通过独立复核。 | 已检查 | 限实际原榜、主题和版本信号；不称 582 条逐篇通读。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ModuLoRA v1](https://arxiv.org/html/2309.16119v1) | 2023-09-29 | 只收论文相对先有实现新增可核的反向生命周期和条件对照，不授机制首发；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 量化底座及反传](../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)，确版实现是边界内的历史例 |
| [Transformer-VQ v1](https://arxiv.org/html/2309.16354v1) | 2023-09-29 | 只收已有同码归并的正式等价条件和长程状态消融，留近端显式状态；2 + 3 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 同地址手算例后](../../../../books/part-02-model/22-long-context.md#线性attention的最小读写桥梁)，只写固定量化模型的代数等价；主线程独立写后通过。 |
| [Activation Patching 评价协议 v1](https://arxiv.org/html/2309.16042v1) | 2023-09-29 | 控制干预对象和输出度量，显示单一电路定位会因腐化和读出口径变化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 模型机制证据](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)，Ch8 不重复写 |
| [AnyMAL v1](https://arxiv.org/html/2309.16058v1) | 2023-09-29 | 分模态对齐到共享语言输入接口，再分开训练指令使用方式，保留原模态及训练阶段的适用边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#新传感器的初始化与采样接口) 已分开 encoder、projector、适配和消费者验收；只保留历史模态条件，不补一个重复例。 |
| [Distilling ODE Solvers v1](https://arxiv.org/html/2309.16421v1) | 2023-09-29 | 固定去噪器，以多步输出监督少步求解器的推进；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 数值修正的 GS/GAS 段](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)已覆盖不重训生成器、学习部署求解器并验收少步终态；D-ODE 的早期受限证据留本日。 |
| [Counterexample Guided Planning v1](https://arxiv.org/html/2309.16436v1) | 2023-09-29 | 将不可行前缀与完整计划验证分开，反馈给候选生成而不把反馈当作通过；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`AGENT-PLANNING` Ch79；有限封闭环境和迭代预算，不改执行授权。 |
| [Leave-One-Out Ensemble v1](https://arxiv.org/html/2309.16082v1) | 2023-09-29 | 按用户分片训练教师，为发布模型更新提供排除该用户分片的监督；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27 负责用户分仓与数据血缘，`PLATFORM-SECURITY` Ch72 负责删除验收；教师近似不能代签学生或产物删除。 |
| [LLM-Pruner v3](https://arxiv.org/pdf/2305.11627v3) | 2023-09-29 | 重要修订：新增 13B 的块/通道剪枝及有无恢复，限定质量证据，不重复评分。 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` Ch49；加入一档受测规模不证明更通用的压缩策略。 |
| [SignRound v2](https://arxiv.org/pdf/2309.05516v2) | 2023-09-29 | 重要修订：新增 MMLU 和校准长度对照，延长校准序列有局部反退，不重复评分。 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)已强调校准人口和未参与选择的验证；此例未等校准 token，留作组别反例，不新增长度规则。 |
| [KLoB v1](https://arxiv.org/pdf/2309.16535v1) | 2023-09-29 | 用同一事实改写、相关事实链与不承载知识的输入分开检测参数定位的一致性，不能由一致性断定权重真实存储；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`WORLDVIEW-REPRESENTATION` Ch5，已有定位、干预与因果主张分层。 |
| [Vision Transformers Need Registers v1](https://arxiv.org/html/2309.16588v1) | 2023-09-29 | 让非空间计算槽接手部分 patch 内部计算，并分别验收局部特征与下游；2 + 2 + 2 = 6。 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 局部与全局读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#局部可读全局正确与风险代理)，写后通过，不推荐默认加 register。 |
| [Residual Memory Transformer v1](https://arxiv.org/pdf/2309.16231v1) | 2023-09-29 | 把文本控制条件放进独立训练的记忆支路，从冻结底座读状态，逐步组合两路预测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-SAMPLING` [Ch20 条件分布组合](../../../../books/part-02-model/20-sampling.md#条件分布的对比组合与门控)已有同前缀多路状态、分布组合与回退边界。另留 GPT-2 控制插件的有限比较，不将 v1 的打印求和当部署概率协议。 |
| [DeepPCR v1](https://arxiv.org/html/2309.16318v1) | 2023-09-29 | 用 Newton 与块消元改写相邻依赖链，线性求解缩短串行深度但增加块存储与并行需求；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 非线性递归的并行求解](../../../../books/part-02-model/22-long-context.md#ssm把累加器推广为有动态的状态)已说明联立、块双对角和迭代成本；跨轴用例留日报，不增推理框架条目。 |
| [ReCAT v1](https://arxiv.org/html/2309.16319v1) | 2023-09-29 | 在已可诱导的短语树上堆叠上下文组合，并让叶与非终结节点在后续 Attention 内直接交换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-TRANSFORMER-LAYER` [Ch17 内部计算图](../../../../books/part-02-model/17-transformer-layer.md#改变子层顺序与内部计算图)收模型结构变化；有限编码器的 span 与句级取舍不改变通用层接口，不新增树结构分支。 |
| [Unsupervised Fact Verification by Language Model Distillation v1](https://arxiv.org/pdf/2309.16540v1) | 2023-09-29 | 用冻结文本表征监督图证据表征，再另拟合标签读出，证据宽度可有非单调影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已区分证据核验与判定，Ch76 已区分候选噪声与读出；FEVER 监督线性头不支持开放域主张。 |
| [Can LLMs Effectively Leverage Structural Information for Graph Learning v1](https://arxiv.org/pdf/2309.16595v1) | 2023-09-29 | 对比目标节点文本和邻接信息的边际贡献，并用同标签邻居诊断解释部分增益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已要求固定可见节点字段、局部图和污染证据层级；不新增通用图推理保证。 |
| [TPE v1](https://arxiv.org/html/2309.16090v1) | 2023-09-29 | 固定对话示范数后，工具说明旁另加示例可使两种对话流程反退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`AGENT-PROMPT` [Ch74 说明、示例与 Schema](../../../../books/part-07-agent/74-prompt.md#instructionexample-与-schema) 已分开示例和指令及其回归预算；保留局部反例，不另立 persona 或工具接口规则。 |
| [HyperPPO v1](https://arxiv.org/html/2309.16663v1) | 2023-09-29 | 多架构通过超网络共享更新，但 rollout、优势和新旧概率仍须绑定同一采样架构；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-PPO` [Ch32 行为概率](../../../../books/part-04-training-system/32-ppo.md#为什么需要旧策略概率) 已要求恢复实际行为条件，有限 MLP 模拟结果不改 LLM PPO 接口或支持部署。 |

## 4. 证据与知识整合

### [ModuLoRA v1](https://arxiv.org/html/2309.16119v1)

§3.1、Figure 1 与附录 A.2 区分冻结底座和可训练低秩参数。图中的 autograd 只存低精权重及零点、尺度，反向按需要重建高精权重以计算输入梯度，不积累冻结权重的梯度；可按行，也可物化后一用即释放，或调用量化器提供的乘法。[早期作者仓确版](https://github.com/kuleshov-group/MODULoRA-Experiment/blob/a1832cbf77237b4e4c53ef73bf518dd30390b1b7/README.md)已有路径，不以提交时刻定首公开。本窗采用论文证据，不称新发明。Table 2 的 LLaMA-65B MNLI-m 3-bit 的 91.42 与该方案 4-bit 的 91.59 都是单任务结果，Table 3 在 SAMSum 的三项 ROUGE 也不等于相同；65B 适配可在所述 RTX A6000 48GB 上运行，不等于任何端侧条件、吞吐提高或在所有任务无损。Ch30 已分开低精驻留、反量化反传和激活，保留该历史例不重复写。

### [Transformer-VQ v1](https://arxiv.org/html/2309.16354v1)

§3.3 Theorems 3.6/3.7 对近端块显式算因果偏置，远端在偏置为零的条件下按量化 key 的码聚合 value，且归一化须由相同码的 token 个数提供分母权重。[较早作者代码](https://github.com/lucaslingle/transformer_vq/blob/abe7f5b0100dbe2ed5ae61c58e2aee60cbda389f/src/transformer_vq/nn/attn.py#L281)已有同码分组，本窗采用明确的等价条件与完整消融。它对该量化 key 模型的代数等价，不等价于先前任意连续 key 模型；固定码本和近端块尺寸才使序列轴的计算为线性。§5.1 Enwik8 在码本大小 256 下，移除长程状态后评估 BPB 由 1.010 到 1.026，而相对训练步时由 0.927 到 0.836；§5.2 的 PG-19 26.6 WLP 不优于表内 26.5。作者 TPU v3-128 的训练测量不批准生产 GPU 的任意上下文质量或时延。

### [Activation Patching 评价协议 v1](https://arxiv.org/html/2309.16042v1)

§§3–4 对同类 patching 分别替换 token 或加 embedding 噪声，并比较答案概率和两答案 logit 差。两种污染可产生不同定位；作者以 IOI 提供分布外解释的有限证据，不证明所有噪声都无效。§5–6 与附录 F 表明，patch 一段层是联合干预，改动另一输入 token 也会改变检测结果。v1 附录 F 回述污染位置写 IO，但主文与附录 B 写 S2，[v2 定点更正](https://arxiv.org/html/2309.16042v2#A6)写 S2，不作为本窗新增实验。Ch5 已要求锁定 clean/corrupt、位置和读数，再区分充分性与自然运行；本例不再写相同规则。未扩审其他任务或复现。

### [AnyMAL v1](https://arxiv.org/html/2309.16058v1)

§3 的逐模态 encoder 先提供特征，投影层再以配对 caption 的条件生成训练对齐，交付给共享 LLM 的是连续输入序列，不是把传感器直接变成同一批词表 token。Figure 2 的指令调优另学如何把系统指令、查询和感知上下文结合；论文 §1 将人工多模态指令集限定为图像、视频、音频三类，不能暗示 IMU 也接受同等指令覆盖。§4/Table 8 的 IMU 是 Ego4D 对齐的 7B 样例，显示的同步视频帧只是给读者看的参照；Table 11 的交错输入是定性例，不能从能描述运动推任意模态组合、精确定位或真实环境可执行性。

### [Distilling ODE Solvers v1](https://arxiv.org/html/2309.16421v1)

§3.3 Eqs. 11–12 和 Fig. 2 中教师与学生使用同一冻结去噪网络，只拟合学生每个采样步的求解器系数，让一步逼近教师多步的终点。§4.2 在 NFE 约 2 时原 DDIM 偶尔略优，作者还指出极差教师的 FID 可超过 250；不能推出固定 NFE 下常胜。§4.3/Table 1 比较 CIFAR-10 达到 FID 3 时的蒸馏/优化加生成 50k 样本总时间，以 10-step DDIM 生成 50k 样本的时间为单位；不是单次延迟或等 NFE 比值。此处交付少步终态，不同于预览后完整重跑；现有 Ch24 的 GS/GAS 段已经承载直接交付分支。两篇的校准目标和参数化不同，不混用实验数值。

### [Counterexample Guided Planning v1](https://arxiv.org/html/2309.16436v1)

§§3–4、Figs. 3–5 的受限 PDDL 实验分工是模型生成、外部 SMT 验证、把一段不可行前缀返回给下一轮提议。外部验证决定计划是否满足已编码规范，提示里的反例不是正确性证书；需保持动作、初态与目标的模型正确。原文 GPT-4 的直接结果由 3 块 19/20 退到 10 块 2/20，反例迭代图是 3/4 块，不能混报大规模收益或通用规划收敛。核对编模、迭代与验算费用；此处不涉及真实世界执行。

### [Leave-One-Out Ensemble v1](https://arxiv.org/html/2309.16082v1)

§3.1–3.2/Eqs. 2–4 按用户划分教师训练集，目标用户所属教师不参与本轮软标签，学生仍从见过原数据的发布模型更新。§4/Theorem 4.1 假设模型概率是相对频数的平滑函数，私有数据不交叠、公共分布共享、私有记录量相对公共记录量满足 n_p=o(n)；结论仅比较该请求用户数据支持上的教师聚合与重训分布的渐近概率比。它不保证学生精确遗忘，也不是差分隐私证明。§5/Table 1 的有限合成目标及效用分别核，不外推副本、历史模型或日志已删除。分仓保 Ch27，参数/产物删除验证保 Ch72。

### [LLM-Pruner v3](https://arxiv.org/pdf/2305.11627v3)

LLM-Pruner #471 对读 [v2](https://arxiv.org/pdf/2305.11627v2)，v3 Table 2 新增 LLaMA-13B 的 20% 剪枝；Block（Element1）未恢复→恢复的零样本平均为 61.79→64.02、WikiText2 PPL 为 16.01→15.18，未剪为 64.97 与 11.58。62.12 属同表 L2 w/ tune，不能与 Block 行混用。恢复后分类均分接近，不等困惑度等价；Table 3 的 7B 延迟也不能替 13B Table 2 签性能。

### [SignRound v2](https://arxiv.org/pdf/2309.05516v2)

SignRound #531 对读 [v1](https://arxiv.org/pdf/2309.05516v1)，v2 Table 4 在同一 LLaMA-7B-V2 以 512→2048 校准时，5-shot MMLU 的 W4G128 46.95→45.69、W3G128 40.82→39.34，而 W4G-1 42.10→43.00。长度变化不自动保证等 token 校准预算，GPTQ 对照仍未开 act-order；不据此推出最优长度、通用量化质量或部署加速。

### [KLoB v1](https://arxiv.org/pdf/2309.16535v1)

§§3.3–3.4 将输入分为同一事实的改写、单事实与相关事实链、随机词和标点。RSim 对照同组定位结果的相似性与全子任务背景；RSD 用全体参数定位分数的标准差，比较有事实与无事实输入的分散程度，不读出完整分布形状。事实按 Llama2-7B 能回忆筛选，随机词输入又改变了人口；这只诊断定位器，不证明定位真值、参数存储唯一性或因果控制。与 #58 的干预尺度不相同。

### [Vision Transformers Need Registers v1](https://arxiv.org/html/2309.16588v1)

§2.2 和 Fig. 6 的学习槽进入训练和推理时的序列，在 encoder 输出处丢弃，空间 patch 和任务读出仍按原位置分工。普通/高范数 token 探针支持某些视觉主干用部分背景 patch 携带全局信息，但不是所有架构的唯一内部因果。§3 的 Table 2 中，DINOv2 的 ADE20k 线性探针为 46.6→47.9，OpenCLIP 的 ImageNet 线性 Top-1 为 78.2→78.1；Table 3 中 OpenCLIP 的 LOST 在三组均下降（VOC 2007 为 38.8→37.1），与该节泛化叙述冲突，以确版表为准。数值是各自训练及读出条件下的结果，不是显著性断言、热图变干净等于全部任务变好，或推理无额外 token 成本。

### [Residual Memory Transformer v1](https://arxiv.org/pdf/2309.16231v1)

#149，§§3.1–3.3、Fig. 1、Eqs. (6)–(9)：冻结底座照常处理已生成前缀；可训练插件把文本条件编码为 memory，解码端因果地读前缀与底座末层状态，再 cross-attend 条件。v1 印的是两份各自 softmax 后的输出相加，Eq. (9) 未写归一化；不把它改述成 logits 相加、也不把原式直接当已归一的概率。插件关掉只返回当前前缀下的底座路径，不能恢复此前被控制改写的轨迹。[2022 NRP §3.1](https://aclanthology.org/2022.acl-long.471.pdf#page=3) 已能位置独立地引入条件，差额是把条件和底座上下文交独立训练的输出侧插件，不是首次可中途控制。

§4.1 Table 1 在无上下文 CommonGen 上，GPT-2-large RMT（无长度控制）相对论文所用 NeuroLogic 同解码算法口径，词覆盖 77.7→93.1，但 GPT-2-large 评估器测得的 PPL 23.3→56.4；§4.4 Table 5 中去掉对底座的因果 Attention 时同组覆盖 93.8→75.1。C2Gen 的 NRP 81.0 是借用早文，不把跨文数字当同次重跑。插件仍付训练、额外前向及状态读取，§6 明确仅文本的闭源 API 不满足接口；词覆盖不等事实性、通用指令遵循或服务提速。

### [DeepPCR v1](https://arxiv.org/html/2309.16318v1)

#186，§§2–3、Eqs. (2)–(6) 与 Alg. 1：相邻状态约束线性化后，Newton 更新量满足块下双对角系统。PCR 并行合并相邻方程，使依赖间隔从 1 到 2、4 等，单次线性求解在并行资源足够时只需对数级串行轮次；这不是总工作量，非线性路径还乘以 Newton 次数，不保证固定迭代或整体收敛。Eq. (5) 的右端项符号不沿抄：按 Eq. (4) 写 `δz_l = A_l δz_(l-1) + r_l` 再代入，上轮右端贡献是 `+A_l r_(l-1)`；Alg. 1 初始化的是带符号的下对角块。固定前向状态后的反向递推本身线性，不能把前向和反向曲线混作同成本。

§4.1 Fig. 3 是随机初始化的等宽 ReLU MLP 单次 pass（100 次取最小）的计时；在该设置前向约 128 层、反向约 32 层才到交叉点，变宽后块乘法不能同时运行，实测可回到近线性。附录 B.2 给额外块存储约 `w²L`；附录 E Fig. 18 的 1024 层、宽 16 ResNet，以上一步激活均值作初值时 3 次足够，随机或零初值要超过 5 次。§4.3 / App. D.2–D.3 Table 2 中 32×32 输入、latent 维 16、1024 步的 11.22× 是 Jacobian 顺测后按理想并行修正的估算，且报告平均 Newton 13.40 次；用相同预采样噪声对照轨迹误差，不当端到端实测、一般生成质量或 LLM 加速。这里与 D-ODE 改少步积分器不同：尝试并行求同一条离散步进链。

### [ReCAT v1](https://arxiv.org/html/2309.16319v1)

#187，[Fast-R2D2](https://aclanthology.org/2022.emnlp-main.181/) 已有学得 top-down parser、剪枝及快速树编码。v1 §§3.1.2–3.3 的差额是堆叠 inside/outside：自底向上组合，自顶向下把父与相邻成分的信息带回 span，再送所选树的叶与内部节点进同一 Attention。新路径会让旧 DIORA 目标见到待预测信息，改用 MLM；v1 只在编码阶段遮盖词，剪枝阶段的 parser 仍看全输入。快速路径直接使用已训练 parser 选树再组合，并非全 chart 在推理时展开。

§4.1 Table 2 的 Wiki-103 同预训练设置下，OntoNotes 给定 span 或 span pair，SRL 测试 F1 是 Transformer-9 max pooling 89.12、ReCAT 不共享 93.01；对照的读出接口和结构同时不同，不把总差归给某个单独算子。§4.2 Tables 1/3 中同为 88M 的不共享配置和 Transformer-9，GLUE 验证 CoLA 26.69 对 36.89，句级非一致获益；§5 快速模式仍约为 Transformer 的两倍开销。§4.3 的句法 F1 检查诱导树，不证明因果可解释性、所有任务改善或长上下文性能。

### [Unsupervised Fact Verification by Language Model Distillation v1](https://arxiv.org/pdf/2309.16540v1)

§§3.2–3.4 用冻结的文本 encoder 产生 claim 特征，图模型编码事实三元组，打分后从正候选取 top-k，再以负候选、对比项和蒸馏项训练表征。§4.1 的最终线性 probe 另用 FEVER 标签训练，因此 Table 1 测试 88.45 的 label accuracy 与 85.23 的 FEVER score 是不同结果，不能称标签判定端到端免监督。§4.3 Fig.3 的开发集标签准确从 `K=5` 的 89.51 到 `K=30` 的 73.81；只说明该图与配置下多取候选没有单调受益，不建立相关性噪声为唯一原因、通用最优 K 或开放事实验证权限。

### [Can LLMs Effectively Leverage Structural Information for Graph Learning v1](https://arxiv.org/pdf/2309.16595v1)

§3.2/Table 2 对比只读目标节点标题与能额外读摘要的设置；OGBN-ARXIV 上给邻居标题及可用标签的最好结果相对各自零样本基线是 4.5 与 1.1 个百分点，但文本较充足的 CORA 仍有 8.6 个点。该设置只可读取训练／验证邻居的标签，不能把这些增益归给纯拓扑，也不能简化为“有摘要就不需要邻居”。§3.4/Fig.2 按照目标真实标签决定移除同标签与异标签的邻居，是诊断性干预，不是线上能拿真实目标标签做过滤。跨年引用图比较改变了图结构和主题，不能排除污染；此处保留文本缺失与邻居可见性要分开控制，不从分类分数推所有图任务或实际推理证据。

### [TPE v1](https://arxiv.org/html/2309.16090v1)

#78，[ReWOO](https://arxiv.org/abs/2305.18323v1) 和 [ReAct](https://arxiv.org/abs/2210.03629v1) 已有先规划后取证和交替观察。§3.2 的多来源路径让模型按顺序取实际检索结果；纯对话策略路径则将计划、执行合并到同一角色，策略名只组织文本，不是外部工具已执行。采用差额是实测的提示选择：§5.3 Table 3 和 App. B.4 Table 12 固定三条对话示范，工具定义旁加策略示例时，CIMA 的 F1 36.42→31.50；加来源示例时，FoCus 验证集 F1 36.95→36.30。两组删掉说明也分别退到 35.19 和 36.38。该对照没有配平提示 token 或隔离例子措辞；不能说示例普遍有害，亦未单独证明角色拆分带来收益。Table 1 中 CIMA 的 ChatGPT ReAct F1 53.13 高于 TPE 36.42，App. A.3 Table 8 又显示 FoCus 上 TPE 费用高于 ReWOO；不采统一优胜、免费编排或实际执行可靠性的结论。

### [HyperPPO v1](https://arxiv.org/html/2309.16663v1)

#322，[2022 Graph Hyper Policy](https://arxiv.org/html/2210.00140) 已有从架构图生成不同尺寸策略及 off-policy 训练。v1 §§III-A–C 的差额是改为 on-policy 时把架构同时绑定到行为采样、新旧动作概率、critic/GAE；跨架构共享的是超网络参数和更新，不把一种架构的轨迹当另一种架构采得。作者在 HalfCheetah 的初始朴素替换中报告各架构回报坍到一起，这是局部观察，不证明所有共享训练都会坍缩。

§IV-A Fig. 4 的模拟 Humanoid 中，共用探索尺度起步较快，各架构独立尺度后来达到更高平均回报；采样构成也影响浅层架构获益。§IV-C 用四项 Brax 模拟、每项十亿环境转移与八个种子，Table I 的同尺寸小 MLP 使用回报表单位 `×10²`：Walker2D 的普通 PPO 19.84 对 HyperPPO 58.50，Ant 则 71.88 对 70.49。小架构是在已评估集合按 80% 回报门槛事后选出；未独立证明搜索一般化、共享梯度形成蒸馏或抽样效率等于墙钟节省。论文另报相对普通 PPO 的约 2–3 倍训练时间，筛选仍需逐架构 rollout 验证。这里只采用模拟对照，不纳入实体平台实验、操作方法或部署结论。

## 5. 缺口与下一步

- **补筛作者侧已落盘：** 主线程写 #56 Xiong 长上下文与 #287 ViT Registers；续跑者写 [#106 的具名排除](../_sources/daily-20230930/DISCOVERY.md#续跑者四项确版补筛)和 §4 的 #149、#186、#187。#56 只作 09-27 同贡献去重，保留早稿与日期，不在本窗重列。
- **已完成的来源定点：** Qwen #298 已核四笔窗内主仓文档、三笔模型卡改动和早期技术材料，只记分层窗口叙述差额；FAIR 的 ZeroSeg 再刊、AnyMAL 原榜身份和目录边界都已写入[来源停止清单](../_sources/daily-20230930/DISCOVERY.md#09-29-北京日源停止点)。不再将可访问的对应页留为检索待办。七项重点 Replacement 均已对读，五项未入的原因在来源侧；原抽样及本次漏检扩查另列，不等同全榜审阅。
- **单篇首发边界：** #186 的本窗 arXiv 公告已核；若取得 OpenReview 同稿的可核窗前公开凭据，只重开首公开归属。不把通知日写成确稿公开日，不采用全球首发主张。补筛及排除处置见 §6。
- **本窗终态保留项：** OpenAI、Anthropic、Google/DeepMind、FAIR 的目标准确日级研究档，以及 DeepSeek、Kimi、Z.ai、Seed 技术博客、ERNIE、MiniMax 的同期档案；各自只在 §2 对应可定日清单或具名一手原件出现时重开。不用于正面证据，不进入 Books，不支持无遗漏断言。混元仅授权恢复，不作为本次待执行项。

### Books 收口

**Ch22，整合，独立 POST 通过。** 主线程实读 [同地址手算例及新增段](../../../../books/part-02-model/22-long-context.md#线性attention的最小读写桥梁) 落盘 702–712 和 exact v1 Theorem 3.7 Eqs. 26–34，确认状态、计数分母、近两块显式、可见性、同码同偏置及连续 key 有损边界，唯一 `SF-2023-ARXIV-2309-16354`。作者算例是局部浮点算术，不是模型实测。

**Ch24，已有覆盖，主线程实读认可，未写。** [GS/GAS 正文段](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)已写不重训生成器、校准求解器、直接交付少步终态并验收，与 ConsistencySolver 的预览后重跑不同。D-ODE 的逐步教师终点与低 NFE 反例留在本日报，不增加书稿或标记。

**DeepPCR 已有覆盖，未写。** Ch22 的 ParaRNN 段已经写出将非线性递归联立、对块双对角线性更新并行求解的成立条件。DeepPCR 的不同计算轴和 profiling 边界留日报；Ch49 不重复，也不暗示 TensorRT-LLM 实现。

## 6. 复核

复核者：Plato（非报告作者，交叉核对各批独立回执）

结论：通过

重算原榜三栏、核具名补筛与各组排除、18 条候选与证据链接、全部 Books 处置及实际 Ch22、Ch23 改动。表外补筛与档案限制均在 §2、§5 定界；未逐篇读完 582 项或证明外部目录无遗漏。

主线程作为非作者读 #78 v1 Table 3/12，确认固定示范数不等 token 预算；核 #322 模拟 Table I 与墙钟限制，两项仅报告。对 #52/#232 核原论文是否独立证明反馈增益或拒执成功率；均不满足。#98 的 Table IV 与 ASE 日程由主线程核，7:59 同表内容由 Euler 核；只排除本窗重列，不给全文首发结论。最终单报 V3 校验通过。

局部独立回执：Euler 重取三栏与快照摘要一致，核初批三项、两处较早实现与四个具名排除（#4/#109/#245/#346）；收窄 ModuLoRA、Transformer-VQ 采用面，指出 activation patching 协议在 v1/v2 的定位口径和实际 owner。此回执不是所有候选的最终证据复核，不代整日。

独立局部回执（Codex，非 #64 旧稿作者）：AnyMAL v1 §3、Fig. 2 与 Table 8/11 符合旧段采用边界；IMU 输入分离、人工指令覆盖范围与 Ch23 责任已核，保为历史例。此回执不涵盖本轮新写的候选、Qwen 的具名处置、机构补查或 Books PRE，整日继续进行。

主线程独立确版回执（续跑者录入，主线程未写本轮六项证据）：#471 核正 Block w/ tune 为 64.02（62.12 是 L2）；#531 核对三种分组的同表正反及校准 token 预算；#75 核教师渐近比较与 Ch27/Ch72 分工；#229 核低 NFE 反侧与固定 FID 总费；#237 核块数退化和 SMT 的规范边界；#270 核回忆筛与 RSim/RSD 口径。主线程另批准 Ch22 线性 Attention 手算例后的精确拟稿窄写；Ch24 要求先查同类终态分支，实际已有覆盖，未写。此回执不核源、不替代实际 Ch22 写后复核或整日验收。

主线程独立 Books 写后回执：Ch22 POST PASS，实际核读 702–712、v1 §3.3 Theorem 3.7 Eqs. 26–34、标记唯一性与段落衔接；Ch24 现有 GS/GAS 终态段覆盖通过，不新增。此回执不替代补筛或整日结论。

Plato 独立复查 #56 的旧稿同表、#287 的日期与两表反例，并读实际 Ch23 段和相邻诊断；写后通过，来源标记唯一。主线程作为非作者复核 #106/#149/#186/#187：#106 的答前后接近度及分箱不能代独立校准；#149 的双分支输出、条件归一缺口和 Table 1/5 的反侧不当可投产概率；#186 Fig. 3 是等宽 MLP 与最小计时，附录 D.2 源说明确有顺序测量按并行调时，App. B/C/E 的存储和初始化压力不能略；#187 Table 2 span 与 Table 3 句级回退不能合并。Ch22 已有 DeepPCR 拟议机制，未重复写入。这些回执不代签尚未处理的具名来源。

Plato 非作者复查 #271/#292 的原榜和 v1：FEVER 标签头另训，候选数反例限开发集；图结果来自 `title+label`，不是只读拓扑，目标真标签的删边实验只作离线诊断。与现有 Ch66/Ch76 对读后，均保留仅报告。并复核 Qwen 早期代码的聊天窗口和逐层窗口并不等同、FAIR 回放的 12 项均为 5–6 月，以及 #4/#245 的两种排除。
