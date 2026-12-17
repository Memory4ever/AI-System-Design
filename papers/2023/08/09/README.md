# Daily Research — 2023-08-09

**规范：** V3
**窗口：** 2023-08-08 ～ 2023-08-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:24:47+08:00

## 1. 结论

23 个唯一材料家族已有相应证据与 Books 处置，LoRA-FA 的 Ch30 写后独立复核通过。Qwen 保留固定工具评测分母；仿真中的自评反馈可能损害动作质量，视觉检索也不因扩大候选数而单调改善。Anthropic 多条发布属同一家族；本日水印修订只支持防御评价对照。原榜和登记补查各有明确范围，整日复核见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 08-01 / 08-15 夹住本窗；[ChatGPT 更新](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)区分产品与研究 | 已检查 | 仅限公开主题切片 |
| SRC-ANTHROPIC | [当日作者博客](https://www.anthropic.com/research/influence-functions)和[论文原页](https://www.anthropic.com/research/studying-large-language-model-generalization-with-influence-functions)为同一影响函数家族；Research 和 Alignment 目录与 News 邻日分开 | 已检查 | 另一条须有同期可定位的独立原件，不从 News 预测研究数 |
| SRC-GOOGLE-AI | [八月第 2 页](https://research.google/blog/2023/08/?page=2)实际 08-09、08-08、08-03；[AdaTape](https://research.google/blog/adatape-foundation-model-with-adaptive-computation-and-dynamic-read-and-write/)复用 [2301.13195](https://arxiv.org/abs/2301.13195)及已得独核 | 已检查 | 目录仅支撑可见切片，非所有当日论文 |
| SRC-META-AI | [出版归档第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25) 08-10/08-06 夹住本窗，两邻页补界 | 已检查 | 仅限公开目录及定位主题，不以 FACET 现代目录卡推其他日期 |
| SRC-QWEN | [官方仓主线日期过滤](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-07T16%3A00%3A00Z&until=2023-08-08T16%3A00%3A00Z)另按 `committedDate` 裁窗，#121 对照合并与补丁 | 已检查 | #121 是同家族工件修订，不等新模型；日期裁切见来源记录 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[作者制品最早列表](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=2)从 2023-10 开始 | 受阻 | 早于可见制品的机构研究档缺原件 |
| SRC-MOONSHOT | [作者历程](https://www.moonshot.cn/about/)及 [Kimi Blog](https://platform.kimi.com/blog)可见最早 2024-05 | 受阻 | 需同期研究快照或具名原始发布，不能由机构已存在推出当日有/无材料 |
| SRC-TENCENT-HUNYUAN | 依原授权持续暂停，未访问 | 受阻 | 仅经用户授权重开，不作零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[初代 ChatGLM2 制品历史](https://huggingface.co/api/models/THUDM/chatglm2-6b/commits/main)，AgentBench 已在 arXiv 去重 | 受阻 | 无同期机构档；单个资产历史不能覆盖机构 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)的 2023 接口实取 11/11、无下一页；博客同年公开接口 0 | 受阻 | 只确认论文可见切片；空博客目录不能代同期原档 |
| SRC-BAIDU-ERNIE | [平台发布日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B48%E6%9C%88)定位 **2023** 年 8 月表，不混入别年的 8 月 8 日 | 受阻 | 现有产品日志支撑有限，不能替代同窗模型与研究档 |
| SRC-XIAOMI-MIMO | [官方模型仓](https://github.com/XiaomiMiMo/MiMo)定位 2025 年的该模型系列 | 不适用 | 不是对小米其它研究团队的无命中断言 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog)能打开但未恢复 2023 同期标题或发布原件 | 受阻 | 需可定日的作者稿、发版记录或快照 |
| SRC-ARXIV | [08-08 原榜](https://web.archive.org/web/20230808011835id_/https://arxiv.org/list/cs/new)三栏 568/89/327 项；十二分类的登记补查读至末页，493 个具目标分类的登记 DOI 均命中原榜；所列具名修订已处置 | 受阻 | 各精确分榜缺历史回放，登记切片只用于 v1 的发现复点，不能覆盖分榜独有修订 |
| 表外：[Stability AI](https://stability.ai/news-updates/stablecode-llm-generative-ai-coding) | `datePublished=08-08 13:31:08Z` 与两条模型权重提交落窗；确版 4K/16K 卡对照训练阶段、语料与 HumanEval | 已检查 | 分阶段加长已见于六月 XGen；现有评价未隔离延长窗口带来的收益，细节见同日来源 |

## 3. 候选与判断

首批 14 个家族已局部独立校准；没有把原榜分母或外部主类当已完成。样本和日期见[发现记录](../_sources/daily-20230809/DISCOVERY.md#首批准入与分层抽样)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GPT-4 评分一致性 v1](https://arxiv.org/abs/2308.02575v1) | 2023-08-08 | 重复测量与风格干预刻画固定 grader 的稳定性，不验证人类效标；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 构念与参照](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合) |
| [Adapt and Decompose v1](https://arxiv.org/abs/2308.02582v1) | 2023-08-08 | 离线覆盖语法构件的少样本提示按目标库改写，以维护费用换逐问取例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据库专用的示例构建与执行验证，无通用成本对照 |
| [Influence Functions v1](https://arxiv.org/abs/2308.03296v1) | 2023-08-08 | 用经过小规模局部参照检验的曲率近似和梯度分摊，扩大数据归因可搜索段；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 端点归因](../../../../books/part-04-training-system/27-data.md#以最终参数为目标的-data-influence-是-endpoint-relative-attribution) |
| [LoRA-FA v1](https://arxiv.org/abs/2308.03303v1) | 2023-08-08 | 冻结输入投影改变反传需保留的源激活与可学习子空间；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-LORA` [Ch30 为什么会节省训练显存](../../../../books/part-04-training-system/30-lora.md#为什么会节省训练显存)，区分消除本分支对宽输入的保存与仍需传递输入梯度 |
| [RecycleGPT v1](https://arxiv.org/abs/2308.03421v1) | 2023-08-08 | 用上一历史状态与新 token 估计本步深层结果，以近似换较少完整 forward；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch44 有不保持原分布的计算分支；本模型对实际服务硬件和负载未充分交代 |
| [AgentBench v1](https://arxiv.org/abs/2308.03688v1) | 2023-08-08 | 以可执行环境、多轮动作和按任务尺度校正把答案评分与 Agent 行为拆开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 行为层级和测试分布](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评估必须把行为层级测试分布与发布证据分开) |
| [Linear Convergence Bounds for Diffusion Models v1](https://arxiv.org/abs/2308.03686v1) | 2023-08-08 | 在有限二阶矩和时间加权 score 误差条件下，给早停反向 SDE 对维数近线性的步数充分界；3 + 1 + 3 = 7 | 深入完成 | 仅报告：定理解释早停和误差分账，不由步数界推出真实模型质量与延迟 |
| [Average-Hard Attention v1](https://arxiv.org/abs/2308.03212v1) | 2023-08-08 | 把已知非一致电路模拟扩到一致 TC0，限定平均硬注意力等模型假设；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限定的形式模型只支持模拟上界，不改变通用注意力或可训练性边界 |
| [UniversalNER v1](https://arxiv.org/abs/2308.03279v1) | 2023-08-08 | 开放标注空间蒸馏时显式采样不存在的类型，改变学生如何学习负例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：负例粒度有清楚消融但受七个实体语料和教师标注限制 |
| [FLIQS v1](https://arxiv.org/abs/2308.03290v1) | 2023-08-08 | 把整数与浮点位宽放进共享训练和一次搜索，用切换阈值换硬件格式与准确率联合选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留成本模型与实际硬件差异，不把代理 Pareto 说成线上加速 |
| [DiT Dynamic Token Routing v1](https://arxiv.org/abs/2308.03409v1) | 2023-08-08 | 让视觉 token 的路由选择处理尺度和深度，而不是固定路径或只丢 token；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉主干的尺度路由与分辨率对照，不由平均 FLOPs 外推 runtimes |
| [TPTU v1](https://arxiv.org/abs/2308.03427v1) | 2023-08-08 | 对照工具与子任务绑定方式和无关工具干扰，检查顺序与一次规划的具体失效点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限计划文本和工具干扰反例，不能替代执行轨迹或权限验证 |
| [K-pruning v1](https://arxiv.org/abs/2308.03449v1) | 2023-08-08 | 按输出和中间表示损失选结构，并作逐子层线性重建以避免梯度重训；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅验证早期 encoder 的局部重建损失与推理代理，不能外推 decoder 能力 |
| [Tiny LVLM-eHub v1](https://arxiv.org/abs/2308.03729v1) | 2023-08-08 | 对照词匹配、裁判和人类三者，暴露同一自动 grader 改善并不跨模型一致；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 构念、参照和通道](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合) |
| [Qwen-7B-Chat #121 工具评测工件](https://github.com/QwenLM/Qwen/pull/121) | 2023-08-08 | 重要修订：公开原发布中只有结果的工具评测脚本和正负集入口，并更正误调用数字；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 评测执行身份](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#完整对象怎样落到输入适配器与执行路径)，不改书稿 |
| [Pre-Trained Large Language Models for Industrial Control v1](https://arxiv.org/html/2308.03028v1) | 2023-08-08 | 比较固定策略配置下有无自评和规则评语，反驳附加自评必然改善闭环调节；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 自产诊断与外部证据](../../../../books/part-07-agent/80-reflection.md)，不外推生产控制 |
| [REAVL v2](https://arxiv.org/html/2304.13923v2) | 2023-08-08 | 重要修订：补实体检索规模及实际代价，局部反例显示多取实体未必提高召回；不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)已分候选支集、噪声与答案验收，不重载 v1 机制 |
| [COPA v1](https://arxiv.org/pdf/2308.03475v1) | 2023-08-08 | 把已标目标框变为 patch 监督，训练文本条件选择器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已区分跨模态读取和输出约束，不新增 token 通用裁剪比例 |
| [PPIMCE v1](https://arxiv.org/pdf/2308.02648v1) | 2023-08-08 | 线性与非线性保护路径的计算代价降低后，交互流量可反过来成为瓶颈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch72 区分保护机制与实际运行成本；不以模拟签吞吐或隐私保证 |
| [ConceptLab v1](https://arxiv.org/html/2308.02669v1) | 2023-08-08 | 用当前生成结果补充负约束，保留类别一致与远离已知样本之间的反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 外部条件与先验边界；不把识别近似类别当新颖性证明 |
| [Mask Frozen-DETR v1](https://arxiv.org/html/2308.03747v1) | 2023-08-08 | 复用冻结检测器的空间提议，另训分割与掩码质量读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的表示消费者与独立评价；没有计入提议模型的历史训练成本 |
| [SGD Batch Size and Feature Learning v1](https://arxiv.org/html/2308.03215v1) | 2023-08-08 | 定点比较 full batch 与小批随机更新在同一非凸目标选到的不同全局极小点；2 + 1 + 3 = 6 | 标准完成 | 仅报告：Ch4/5 的优化解和表示取向边界，单神经元不定一般模型 batch |
| [图像来源水印的防御评价 v2](https://arxiv.org/html/2306.01953v2#S6) | 2023-08-08 | 重要修订：增加生成时水印的防御对照，将检测稳健性和图像变化分开评价；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 内容来源证据](../../../../books/part-06-ai-infrastructure/72-security.md#内容来源证据声明统计与归属分别负责)，不新增归属认证机制 |

## 4. 证据与知识整合

### [GPT-4 评分一致性 v1](https://arxiv.org/abs/2308.02575v1)

[v1 §3.3、表 4–5 与 §4.2](https://arxiv.org/html/2308.02575v1#S3.SS3)把同一 GPT-4 对宏观经济学作业的重复打分视为不同 rater。四至六月十次的 mean-rating ICC 约 0.999；七月单次与上述平均的比较为 0.944，不是新批独立专家间一致性。风格改写后内容均分未报告显著改变（p=0.665），但单题可波动，风格差异也只是 p=0.073；没有独立人类效标，不能宣称准确、绝对不变或可代替教师。保留为 Ch66 重复性与效度分开的历史例，不改书。

### [Adapt and Decompose v1](https://arxiv.org/abs/2308.02582v1)

[v1 §4–5、表 1–3](https://arxiv.org/pdf/2308.02582v1#page=6)离线选覆盖构件的样例，然后对目标库适配。三阶段分别拆自然语言、形成 NatSQL，再生成 SQL；目标域拆解和 NatSQL 由人工形成，在线仍需模型完成三阶段。对检索基线优先匹配 few-shot 数，而非三阶段总 token/调用/人工成本。KaggleDBQA 表 2 用执行准确率，GPT-3.5 Turbo 和 text-davinci-003 分别为 33.89% 和 38.04%，并非模型间预算相同，后者也不排除数据巧合的等执行。该有限对照不能把离线选例推广到动态工具/RAG 或声称净时延下降。

### [Influence Functions v1](https://arxiv.org/abs/2308.03296v1)

[v1 §2、§3 和 §5.1 图 6–7](https://arxiv.org/pdf/2308.03296v1#page=24)：估计给训练点局部上调权重的输出响应，不是删除数据后按原过程重新预训练。EK-FAC 先拟合可复用的分层近似曲率，再摊薄各查询的逆向量求积；向量检索还有 TF-IDF 剪枝和查询批处理。PBRF 匹配用小型数据集及 810M；810M 本身也用较多 Adam 迭代近似参照。图 7 计拟合成本但计时任务是 Concrete/FashionMNIST/CIFAR10，不是 52B 的实测加速曲线。52B 实例只计算指定 MLP 参数、候选语料非全量；语义相近实例和词序反例均为局部实验，不能给全语料排归责。Ch27 已绑定 checkpoint、输出目标、近似与删样本重训，亦有 EKFAC 的具体角色。

### [LoRA-FA v1](https://arxiv.org/abs/2308.03303v1)

[v1 §3.1–3.2 与 §4 表 3–4](https://arxiv.org/html/2308.03303v1#S3)。令一行输入 `x`，低秩支路 `h=xA, y=hB`；普通 LoRA 求 `dA` 需 `x`，而固定 `A` 后此梯度不再计算，求 `dB` 只需 `h`。输入梯度仍须传回，其它分支也可能保存 `x`；若已经全量重算，作者指出该份存储优势不再自动出现。固定随机 `A` 让更新留在预选子空间，不等同学习两个因子；表 3 是 LLaMA-7B 的 Alpaca/FLANv2 多项平均，不能以小差距证明逐项等价。表 4 的 A100 40GB、LLaMA-7B batch 1、rank 同为 64，峰值 29.4 GB 对 27.5 GB；表 3 的任务质量设置是 batch 32，不能合并成同一次质量和显存实测，也不移植到长序列或 QLoRA。

写前复核（Leibniz）确认 Ch30 缺少该反传因果链；落盘只补 `W_0` 的输入梯度与跨层冻结讨论之间一段，按书稿列向量约定写 `z=Ax`。独立写后复核（Euler，非书稿作者）重读该段、相邻段和 [v1 §3](https://arxiv.org/pdf/2308.03303v1#page=4)，核标记 `SF-2023-ARXIV-2308-03303` 在 Books 仅一次。通过范围是：不再计算 `dA` 便不用为本低秩支路保存宽输入，`dB` 仍需低秩激活，前层需要时仍算 `dx`；不声称省掉全部激活、质量不变或吞吐提升。

### [RecycleGPT v1](https://arxiv.org/abs/2308.03421v1)

[v1 §3、图 2、表 1–3](https://arxiv.org/pdf/2308.03421v1#page=4)让新 embedding 与上一步的隐状态一起进小模块；从头训练时合并主干与循环分支两项损失。交替解码重回主模型，但没有原 target 对每个小模块生成 token 作逐步概率校验，因此不是 exact speculation 或普通 KV 复用。表 1 标准模型 1.3B 与交替模型 1.5B 的均值为 53.5 和 53.3，不是配平参数的对照；同文表 3 只在缓存开或关各自衡量 64–1024 长度范围，不能混用。该表不能建立通用硬件、并发与 SLO 性能。Ch44 已分近似读旧状态与保语义计算，本例仅报告。

### [AgentBench v1](https://arxiv.org/abs/2308.03688v1)

[v1 §3.6、§4.1–4.3](https://arxiv.org/html/2308.03688v1#S4.SS1)评估八套环境；不同任务原分数不能按原尺度直接相加，v1 以其受测模型的每任务均分倒数作权重。部分环境把不合法输出映射到最相似有效动作，另有动作预算和重复停止；所以通过率属于模型与 harness 组合，不是只测单步生成准不准。大多数环境温度为 0，DCG 例外；明确不使用 v2 才新增的五类终止比例。Ch66 现有构念、实际动作和分布脚手架已覆盖。

### [Linear Convergence Bounds for Diffusion Models v1](https://arxiv.org/abs/2308.03686v1)

[v1 §2 定理 1、推论及 §4](https://arxiv.org/pdf/2308.03686v1#page=5)分解时间加权的 `L²` 得分误差、反向过程离散化和有限加噪时间的初始化误差；步长受离终点的距离约束，协方差归一用于简化表述，有限二阶矩仍必要。足够步数的维数依赖近线性（省略对数），结论的 KL 方向从目标噪声平滑边缘到近似采样分布。在早停的非零残余噪声下成立，不声称无平滑的原始分布同样接近，也不把理论步数当调用硬件时间。不为 Ch24 重复添加一般误差分账，保留为数学证据。

### [Average-Hard Attention v1](https://arxiv.org/abs/2308.03212v1)

[v1 §2–3](https://arxiv.org/pdf/2308.03212v1#page=3)保持 average-hard 注意力和对数精度条件，证明能用 uniform `TC^0` 电路族模拟指定模型。分母是随输入长度增长且可统一构造的电路，不是设备执行时间，也不提供 (TC^0) 到所有训练 Transformer 的逆命题。它比非一致上界多了构造约束，但不能由此限制 softmax 多层部署、普通 CoT 或任意有限精度实现。以理论边界留报告。

### [UniversalNER v1](https://arxiv.org/abs/2308.03279v1)

[v1 §3、§5.4 表 4](https://arxiv.org/html/2308.03279v1#S5.SS4)为教师未列出的类型补空结果监督，比较无负例、均匀和按训练频率抽取；Pile 上同类训练的 UniNER-7B 在七组基准的均值 F1 分别为 31.5、47.7、53.4。Movie 的 uniform 42.5 略高于 frequency 42.4，并非各分项同方向。实体类型监督是教师标签，缺漏会形成假负例；表 4 不是整类指令微调的泛化结论。不把一次 NER 口径写成 Ch29 的通用合成数据法。

### [FLIQS v1](https://arxiv.org/abs/2308.03290v1)

[v1 §3–4、附录 A.11](https://arxiv.org/html/2308.03290v1#S3)训练共享权重时切换候选精度，用层 MAC 加权的位操作数奖励搜索，而不是把每个候选从头重训。条件是在较高熵的共享训练中有足够覆盖，表 8 的 ResNet18 小宽度重训反而有一格明显改善（FLIQS-S 的 0.75× 是 64.93 对 66.47）；所以不承诺再训永远无益。FPGA LUT 对照是资源代理，不含 LLM 的带宽、内核形状、精度转换和请求延迟。其准确率/成本权衡只作历史局部证据。

### [DiT Dynamic Token Routing v1](https://arxiv.org/abs/2308.03409v1)

[v1 §3、§4.1 表 1](https://arxiv.org/html/2308.03409v1#S3)允许视觉位置按门控被派到不同分辨率方向或继续/退出特征变换；参数可增加，实际激活的路径运算由预算项约束。ImageNet 验证裁切 224×224；DiT-B1 列 30.3M 参数、2.0 GFLOPs、79.9%，PVTv2-B1 为 13.1M、2.1 GFLOPs、78.7%；V100 是训练集群，GFLOPs 不是实测单图响应。Ch23 需保持空间读出契约；这里不改它或把动态路由写成语言模型 MoE。

### [TPTU v1](https://arxiv.org/abs/2308.03427v1)

[v1 §3.3–3.4 表 4–6](https://arxiv.org/html/2308.03427v1#S3)把先生成工具序列、再生成解释，与一次生成工具–子任务字典比较。ChatGPT 55% 到 75%、Claude 15% 到 90%，但 ChatGLM 10% 到 0%，且两方案提示和格式示例不同；未隔离一项变量。加入十个无关工具的试验还有纯数学题被误分到 SQL 工具的例子。保留工具集合污染与配对错误的实证，不把规划文本一致当实际函数执行正确或同预算吞吐。不新增 Ch78 的回执机制。

### [K-pruning v1](https://arxiv.org/abs/2308.03449v1)

[v1 §4–5 与附录 B](https://arxiv.org/pdf/2308.03449v1#page=7)以中间状态和输出距离选头及神经元，再用保留输入范围解逐子层最小二乘，而不是反传整个模型。BERT、DistilBERT 在 GLUE/SQuAD 上，裁剪率按数据集平均长度下删去的 FLOPs，作者用 100K 校准 token、5 seeds、GTX 1080 Ti。最高 F1 增益是重压缩基线对应的百分点差，不是相对原模型无损或 80% 实测提速。若训练预算、校准分布或真实 kernel 未配平，不替换 Books 的一般结构压缩处置。

### [Tiny LVLM-eHub v1](https://arxiv.org/abs/2308.03729v1)

[v1 §3.3、§4.2 表 7](https://arxiv.org/html/2308.03729v1#S4.SS2)只在从大套件手选的 5 个数据集，以人工标注对比词匹配与 ChatGPT Ensemble Evaluation 的一致性；12 个被评模型有 11 个上升，Bard 从 87.2% 降至 77.6%。作者猜测长答案的额外错误干扰判分，未做等长度反事实，且过滤了部分图像类别；这不足以证明 CEE 能验一般图像事实或长回答。Ch66 已要求 scorer 与输入人口、参照分别校准，不重复写。


### [Qwen-7B-Chat #121 工具评测工件](https://github.com/QwenLM/Qwen/pull/121)

PR 于 08-08 09:48:59Z 创建、09:54:55Z 合入，合并对象 `84cbc73`，代码提交 `9139fbd`。[固定补丁](https://github.com/QwenLM/Qwen/commit/9139fbdf99a425b97f37a728dcfe302c59d026d0.patch)在中英 README 和技术备忘录都把 Qwen-7B 误调用率 8.5% 改为 9.7%，并公开正负样本入口和脚本。 [脚本 L15–23、L80–113、L225–257](https://github.com/QwenLM/Qwen/blob/9139fbdf99a425b97f37a728dcfe302c59d026d0/eval/evaluate_plugin.py#L225)的正样本工具选择是规范化后的名称匹配，参数是文本 ROUGE-L F 值；两者都按正样本 `jobs` 数归一，参数分数并非仅在选工具正确时计算。负样本计首个生成输出含换行 `Action:` 的 `jobs` 比例，不探测授权、参数可执行性或真实状态变化。未运行样本；不从数字变化反推参数或策略改动。Ch66 已区分构念、实际路径和最终行为。

### [Pre-Trained Large Language Models for Industrial Control v1](https://arxiv.org/html/2308.03028v1)

§§4.1–4.2 限定 BEAR 仿真，每个场景 240 步、五个 seed，目标场景是 OfficeMedium/CoolDry。§4.5 Table 3 同 GPT-A 配置下均值/标准差为无评语 `0.99/0.10`、规则评语 `1.16/0.04`、模型自评 `0.59/0.32`，组合 `1.11/0.07`。规则评语是人工设计函数把仿真奖励与下一状态转成文本，不是独立人评，也不是轨迹终点反思；GPT-A 的候选专家示范来自另训 PPO，调用和示范制作未作等总成本比较。需要反思时以环境结果而非评语的可读性验收；不认证真实楼宇、控制时限或执行安全。

### [REAVL v2](https://arxiv.org/html/2304.13923v2)

[v1 §3、Table 3](https://arxiv.org/html/2304.13923v1#S3)已用图像 patch 检索外部实体、经图聚合并训练多种目标，v2 不计机制首发。v2 新增 §C.3.1 Table 10：WikiDiverse `K=50` 的 R@10 为 83.20，`K=100` 为 82.96，这个很小的回退只说明作者切片下并非单调保证，不证明噪声是单因或存在通用最佳 `K`。§A.1–A.2 说明检索索引一次构建、实体在后续模型中仍可更新，两份状态不同；额外索引与推理开销的作者报告并非等质量、等模型预算对照。不从检索指标推生成答案准确率。

### [COPA v1](https://arxiv.org/pdf/2308.03475v1)

§3 和 §4.6 将已有目标框转成 patch 监督来训练选择器。[TRIPS](https://aclanthology.org/2022.emnlp-main.273/) 更早已用文本选 patch 并融合其余位置。VQA Table 10 完整配置 77.84；固定检测层和保留比例，去 PTA、改用图像自注意力选择为 77.12，选出的坐标并不固定；保留 PTA、不做 patch 检出为 77.98。表中 FLOPs 沿用 Table 4 的固定输入口径，不能当作 384 像素 VQA 对照的同分辨率计时，也不能推服务吞吐。

### [PPIMCE v1](https://arxiv.org/pdf/2308.02648v1)

§VIII/Fig. 6 将 Table II 的计算部分与不同带宽假设拼接；受测 ResNet20 单次推理约 2 GB 通信，对照的纯同态加密路径为 8 MB，低带宽下后者估计总时延更小，但非线性近似使其受测精度低一些。高带宽可能换主瓶颈，不能用芯片侧计算时间独自选端到端路径。只采带宽、通信量和质量得同时对齐的系统约束，不把网络模型、器件估算或分类器结果写成 LLM 在线实测、通用速度或保护证明。

### [ConceptLab v1](https://arxiv.org/html/2308.02669v1)

§4.1–4.2 在冻结先验输出空间约束学习出的概念 embedding；用 BLIP-2 识别当前生成图像中的近似类别，将其补到负集，训练仍只优化概念。§5.3 Fig. 13 的定性对照是正条件过弱会跑出目标类别、过强会重回已列负类，样本序列不能定通用权重。类别识别错误可能扩大不当约束，迭代生成与打分都有成本。相对已知词的视觉新颖不能证明从未在训练语料出现。

### [Mask Frozen-DETR v1](https://arxiv.org/html/2308.03747v1)

§3 只在已有检测器给出候选后学习区域掩码；检测置信和掩码 IoU 的预测分开。Table 9 增大 RoI 采样尺寸增加 FLOPs，Table 12 两种 mask head 的总 AP 同为 45.7、开销略异；这支持局部质量/成本分拆。Table 8 的 55.3 对 54.7 同为 COCO test-dev 但 backbone 不同；复用的 detector 先已训练，不把后续头的训练时间当同起点全系统成本、推理时间或任意输入定位性能。

### [SGD Batch Size and Feature Learning v1](https://arxiv.org/html/2308.03215v1)

§4 使用权重绑定的线性单神经元自编码器，样本正交归一，且初始化在数据张成空间上的投影非零。Thm. 1 的全批极限是该投影的归一化方向；Thm. 2 的随机小批（每步均匀抽取固定 `b<m` 的批次、常数学习率 `0<η≤1/5`、初始范数小于 1）几乎必然选中某条样本方向，符号受初始内积约束。两种极限都可极小化目标，但表示不同；不保证有限运行已收敛。循环抽样的 Thm. 4 另限两个样本等条件，不支持一般非正交深网络的收敛结论或 batch 推荐。

### [图像来源水印的防御评价 v2](https://arxiv.org/html/2306.01953v2#S6)

原榜 #894 的 [v1](https://arxiv.org/html/2306.01953v1) 已有像素级隐藏水印的评测；本次只取 v2 §VI 的新防御对照。Table III 所测两个数据集上，Tree-Ring 的检测准确率保持在 0.994–1.000；Fig. 8 同时显示水印相对原图的改变量更大，不能把检测率写成不损外观。实验用 MS-COCO captions 和 DiffusionDB prompts 生成新图，不是对已发布图像作原样追溯，也没有认证来源或覆盖未测变换。按 Ch72 分别核检测表现、内容变化和归属证据，已有原则不需改书。

## 5. 缺口与下一步

- 23 项证据及 Books 处置已经整理。#121、Ch30、#245/#862、StableCode 和最新五项已有局部独立回执，[具名修订](../_sources/daily-20230809/DISCOVERY.md#防御与评价修订停点)亦已独立复核；原回执不重做，整日复核汇总见 §6。
- **本窗终态保留项**：十二主题分榜仅在取得 08-08 有日期标题和事件栏的同期原榜、归档邮件或同等可核公告时重开。不拿登记切片补写 Cross/Replacement 的全量覆盖。
- **本窗终态保留项**：§2 的相关机构只在同步作者目录、具名有日期原件或确版发布修订出现时重开；混元仅在明确恢复授权时重开。以上不用于正面证据，不进入 Books，不支持无遗漏断言。

## 6. 复核

Avicenna 独立核 #65、#75、#453、#566 在 New、#628 在 Cross，以及各自 v1 关键正文、反侧和仅报告决定。按回执修正近似类别识别、COPA 与 TRIPS 的差额及 FLOPs 口径、正交归一和初始化前提。未核其余具名修订，不代签整日。

下一轮 Avicenna 独立回对 #894  v2 §VI/Table III/Fig. 8，确认只取新生成水印的防御对照，L2 改变不是人评或归属认证；核 #797/#890/#910/#963 的范围排除和 #937 没有新增翻标签实验。复算登记切片 1,000 + 267 个唯一 DOI，493 个主题分类命中原榜，不能替代分榜修订；本回执不替其余候选的独立证据。

Avicenna 独立核本轮 #245 v1 Table 3 的四组对照与规则反馈边界、#862 v1/v2 的实体检索增量与非单调反侧，及 StableCode 原公告、固定两模型卡和早期 XGen 差额。前两项现章覆盖不改书；StableCode 不重报已知阶段训练，也不从 HumanEval 证明长窗口收益。仅覆盖这些具名项。

局部独立复核（主线程，非 #121 补记作者）：复取 `9139fbd` 固定脚本与补丁，确认正样本名称与参数各按全体正 `jobs` 计，负样本只查首条文本中的换行标记，三处文字纠正一致。未运行样本，不扩大到模型行为或权限。Avicenna 的原榜交叉抽样另找到 #245 排除错误，详见来源记录，不签当前新增作者证据或整日。

独立首批准入：Archimedes 非本日作者，回读 08-08 原榜，复核 20 条完整题摘及必要的确版/近邻比较。原标题 7 项保留，补 #325/#361/#368/#422/#435/#442/#559；#8/#124/#245/#399/#1 不补入，#437 的摘要显存标签与表 6 对不上，未采。#42 调整到 5 分；AgentBench v1 不使用 v2 新增的失败分母。AdaTape 只转述六月已有机制与图表，不另计。此回执只核首批准入；全日证据、来源和 Books 未独立验收。

复核者：Avicenna

独立补核首批 14 项正文必要证据；其余九项复用所列独立局部回执，Ch30 复用 Euler 的实际写后复核。#361、#430 的正文和 #437 的排除已按确版修正。核对原榜、登记切片及机构停止点，代表排除覆盖 #1/#8/#124/#399/#536、StableCode、具名修订和防御信号；登记命中不推广为分榜或修订全覆盖。§5 的外部缺件不参与正面结论。

结论：通过
