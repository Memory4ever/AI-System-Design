# Daily Research — 2023-09-15

**规范：** V3
**窗口：** 2023-09-14 ～ 2023-09-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:11:24+08:00

## 1. 结论

18 个材料家族已完成证据审阅、Books 判断和独立复核。Distributed Shampoo 的块所有权节省状态复制，但仍须 AllGather 搜索方向，且同精度训练时间改善不等于每步变快；该差额已写入 Ch36 并通过独立写后复核。DNNShifter 区分变体驻留与切换费用；VLSlice 与 CCR 分别给出探索覆盖和排序方向的反例。原始分类日榜未恢复，不作无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)邻项 09-13 Dublin、09-19；[同期 Research 回放](https://web.archive.org/web/20230914164601/https://openai.com/research)实际显示 1–20/164，最新为 08-01，无本窗条目 | 已检查 | 限可见 RSS 与该 Research 排序首屏 |
| SRC-ANTHROPIC | [09-15 综合索引](https://web.archive.org/web/20230915233250id_/https://www.anthropic.com/index)仅列当窗 [BCG 合作](https://www.anthropic.com/news/anthropic-bcg)，为存量 Claude 的伙伴接入；[09-25 Research 回放](https://web.archive.org/web/20230925092857/https://www.anthropic.com/research)最新仍为 08-08 | 已检查 | 限恢复的综合索引、作者 Research 与 News 日期切片 |
| SRC-GOOGLE-AI | [09-14 官方博客](https://research.google/blog/on-device-content-distillation-with-graph-neural-networks/)是 Android/Chrome 专用 GNN 正文抽取；[DeepMind 论文页](https://deepmind.google/research/publications/page/9/)邻项 09-11 和 09-19；[Google Research VLSlice](https://research.google/pubs/vlslice-interactive-vision-and-language-slice-discovery/)只标年，与已入 v1 同家族 | 受阻 | 博客、可见 DeepMind 邻项和 VLSlice 已处置；缺 Google Research Publications 完整日档 |
| SRC-META-AI | 检查出版目录、[Code Llama 发布原件](https://ai.meta.com/blog/code-llama-large-language-model-coding/)（08-24）与 [Compiler v1](https://arxiv.org/abs/2309.07062v1)（公告归属仍跨日） | 受阻 | 同期抓取命中不等同首发；缺完整 FAIR 当日目录及 Compiler 首公告 |
| SRC-QWEN | Qwen main 有效只展示一个北京 09-13 行；VL master 有效显示 2、无续页，北京 09-14 只有 [#75](https://github.com/QwenLM/Qwen-VL/pull/75)。HF 四模型可见 30/36/50/25 修订，实筛当前窗为空 | 已检查 | 限两实际代码分支及四个模型切片，clone 不作新权重证据 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)根页与 /en 无当期 CDX 200，查 [Coder](https://github.com/deepseek-ai/DeepSeek-Coder)与 [LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 作者仓 | 受阻 | 具名作者仓在窗外，不代当时的 Research 官网 |
| SRC-MOONSHOT | [有效 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-13T16%3A00%3A00Z&until=2023-09-14T16%3A00%3A00Z) `currentOid=4501715…`，空提交分组、无续页 | 受阻 | 仅核团队站仓，不代当日公开站点 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [ChatGLM2 有效 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-13T16%3A00%3A00Z&until=2023-09-14T16%3A00%3A00Z)，空提交分组、无续页；当期候选 Research 路径无目标快照 | 受阻 | 缺 Research 同期目录、官方发布原件，不以空提交替代 |
| SRC-BYTEDANCE-SEED | [论文前端](https://seed.bytedance.com/en/public_papers)的实际 US type 1 取得 11 条 2023 项、无续页，无 09-14 标日；两地区 type 2 空 | 受阻 | 缺当窗独立技术博客原件 |
| SRC-BAIDU-ERNIE | [有效 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-13T16%3A00%3A00Z&until=2023-09-14T16%3A00%3A00Z) `currentOid=c5d8c03…`，提交分组空、无续页 | 受阻 | 当前分支非当期博客或发布 |
| SRC-XIAOMI-MIMO | [同期不存在的 MiMo 项目](https://github.com/XiaomiMiMo/MiMo)始于 2025 年 | 不适用 | 不外推此前其他项目 |
| SRC-MINIMAX | [官方英文技术入口](https://www.minimax.io/blog)及[中文博客](https://www.minimaxi.com/blog)均查 09-13 至 15 的目标快照，未补到同期 200 | 受阻 | 缺当期作者正文、技术站历史目录或制品，非零命中 |
| SRC-ARXIV | 单页实收 682 个本窗唯一 DOI；题名定点筛查与逐候选 v1 定日。原榜近邻有周三与周五；`cs/recent` 导航见周四分页，未见周四条目 | 受阻 | 数据补查不含修订；缺同期原榜全行、各分类明确归属及跨日具名首发证据 |

来源范围、登记界和排除理由见[发现记录](../_sources/daily-20230915/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Distributed Shampoo](https://arxiv.org/abs/2309.06497v1) | 2023-09-14 | 预条件器以块分给 rank，传播搜索方向而非复制全部二阶状态，代价落在每步通信；2 + 3 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36 二阶状态与 runtime](../../../../books/part-04-training-system/36-distributed-training.md#二阶-optimizer-state-可以移出关键路径但一致性成为-runtime-状态)，非作者写后通过 |
| [RT-LM](https://arxiv.org/abs/2309.06619v1) | 2023-09-14 | 估输出长度的输入不确定性进入优先级、合并和异构 offload 决策；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING`，[Ch56 不确定输出长度](../../../../books/part-05-inference-system/56-inference-scheduling.md#不确定输出长度下的-future-state-reservation) |
| [Auto-Regressive Next-Token Predictors are Universal Learners](https://arxiv.org/abs/2309.06979v1) | 2023-09-14 | 构造拥有中间 token 计算预算的简单预测器并提出 length complexity，区分表达能力与模型宽深；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在构造式中间轨迹监督下的存在性与长度复杂度，不改变自然任务无轨迹监督的实证边界 |
| [SafetyBench](https://arxiv.org/abs/2309.07045v1) | 2023-09-14 | 用中英选择题把安全知识按类别及语言切开，定位仅测英文的盲区；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 多语言 Safety](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多语言-safety-需要分解-aggregate-failure) |
| [Reasoning with Latent Diffusion in Offline Reinforcement Learning](https://arxiv.org/abs/2309.06599v1) | 2023-09-14 | 用条件 latent trajectory skill 限制离线 Q 的搜索支持域，而不仅是对观察过的回报值条件化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对离线数据拟合的短轨迹支持域作条件限制，不足以建立新的世界模型或线上控制保证 |
| [DP-Forward](https://arxiv.org/abs/2309.06746v1) | 2023-09-14 | 在 forward 的 embedding 矩阵注入结构化 DP 噪声，而非只保护训练梯度；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 暴露状态与隐私](../../../../books/part-06-ai-infrastructure/72-security.md#split-point-决定暴露状态不自动决定保密强度) |
| [RAIN](https://arxiv.org/abs/2309.07124v1) | 2023-09-14 | 冻结 LM 自评后回退生成前缀，比较运行时对齐与训练时对齐的可控点；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-REFLECTION`，[Ch80 把反馈前移到行动提交之前](../../../../books/part-07-agent/80-reflection.md#把反馈前移到行动提交之前) |
| [Qwen-VL #75](https://github.com/QwenLM/Qwen-VL/pull/75) | 2023-09-14 | 将模型 variant、CUDA 用户态和 API 入口组装成交付制品，暴露构建联网与运行离线的边界；1 + 2 + 2 = 5 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE`，[Ch42 部署制品与执行身份](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份) |
| [Converser](https://arxiv.org/abs/2309.06748v1) | 2023-09-14 | 从检索原文离线合成跨段多轮信息需求，并过滤伪配对来训练检索器；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76 生成目标不成为检索事实](../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实) |
| [Simultaneous Machine Translation with Large Language Models](https://arxiv.org/abs/2309.06706v1) | 2023-09-14 | 分开读源前缀和提交目标前缀，用 beam 部分共识控制流式释放，并比较 prefix 训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可用于固定语对的质量/源词滞后权衡，不据文本延迟指标推导系统或语音端到端时延 |
| [Self-Refined LLM for Reward Design](https://arxiv.org/abs/2309.06687v1) | 2023-09-14 | 把候选奖励训练出的策略外部评估反馈给下一次奖励改写，分开 agent 训练目标与最终成功门；2 + 2 + 2 = 6 | 标准完成 | 仅报告：真实机器人、评估泄漏和等训练成本搜索未验，不替换通用 reward 验收或授权上线 |
| [Scaled Prompt-Tuning](https://arxiv.org/abs/2309.06759v1) | 2023-09-14 | 用逐软 token 的可训练标量重参数化输入提示，同长度比较小样本任务；2 + 2 + 1 = 5 | 标准完成 | 仅报告：Ch30 已区分软提示与权重增量；标量可吸收到推理提示向量，此处是训练参数化的局部对照 |
| [DNNShifter](https://arxiv.org/abs/2309.06973v1) | 2023-09-14 | 将可裁的全零通道变成物理窄网络，以驻留压缩制品与切换解压交换边缘内存；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch42 的制品身份、加载和切换仍是正确验收对象；VGG 的制品压缩与解压量未形成 LLM serving 的新边界 |
| [VLSlice](https://arxiv.org/abs/2309.06703v1) | 2023-09-14 | 先检索可审查工作集，再交互细分视觉语言切片；区分组内连贯和漏掉的成员；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 切片停止条件](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#名次稳定分差精确与可发布切片是不同停止条件)要求独立支持和持出审核 |
| [Unsupervised Contrast-Consistent Ranking](https://arxiv.org/abs/2309.06991v1) | 2023-09-14 | 用冻结隐状态探针比较排序结构，但一致性目标与评分都不识别绝对方向；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 正确性 sensor](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值)要求无监督读出用独立真值校验 |
| [Sight Beyond Text](https://arxiv.org/abs/2309.07120v1) | 2023-09-14 | 多模态训练后拆掉视觉路径测纯文本，并用同数据的文本部分区分数据与推理模态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同底座、训练方法和评分口径互有退步，不升级为通用对齐或安全验收 |
| [DCTTS](https://arxiv.org/abs/2309.06787v1) | 2023-09-14 | 在量化 mel 码上去噪并另加文本对比目标，拆开生成用表征、条件质量与音频输出费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 的离散码条件与完整解码费用分账不变，单语料对比不能选定整个 TTS 路径 |
| [Domain-Specific Semantic Textual Similarity](https://arxiv.org/abs/2309.06541v1) | 2023-09-14 | 对给定文本对生成分数、明确输出尺度与解析，再测用到领域知识的对照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md)区分真实候选池的发现能力与给定候选后的关系验证 |

## 4. 证据与知识整合

### [Distributed Shampoo](https://arxiv.org/abs/2309.06497v1)

[v1 §4.1、Algorithms 2–3、Fig. 3 和 §5/Fig. 7](https://arxiv.org/html/2309.06497v1#S4.SS1)：块 owner 保存 Kronecker 统计与逆根，用已同步的梯度求本块搜索方向；各 rank 在更新复制参数前 AllGather 各块方向，既不广播因子，也不取代 DDP 梯度同步。贪心分配按缓冲用量而非实测求根时间；pad 到组内最大分片有开销。缩小通信组会提高组间因子和计算的重复度，不自动降低总步时。8 张 V100 上 ImageNet ResNet-50 的同验证精度例是 Shampoo 60 epochs 对 Nesterov 90，端到端训练时间之比约 1.35；固定 90 epochs 是另一结果，不能据此称每步更快或外推 LLM。

Books 已整合到 [Ch36 二阶状态与 runtime](../../../../books/part-04-training-system/36-distributed-training.md#二阶-optimizer-state-可以移出关键路径但一致性成为-runtime-状态)现有异构放置和陈旧度之后：因子由块 owner 保存，先交换方向再由各 rank 更新复制参数，DDP 的梯度同步仍在。[Ch39 ZeRO-1](../../../../books/part-04-training-system/39-zero.md#stage-1只分片-optimizer-states)则由 owner 更新后同步新参数。按配置核算组内通信、组间状态和计算的重复，以及实际步时；不采用论文的组大小或速度作通用参数。

### [RT-LM](https://arxiv.org/abs/2309.06619v1)

[v1 §§III–IV](https://arxiv.org/html/2309.06619v1#S3)从语言不确定性做输出长度的代理，再分别决定优先级、请求合并和 CPU 转移。[§V-A/B、§V-D/E、Tables II–III 与 Figs. 9–12](https://arxiv.org/html/2309.06619v1#S5)用合成到达负载比较 Edge Server 与 AGX Xavier；受测模型为 DialoGPT、GODEL、BlenderBot、BART 和 T5。正常负载的递进消融中，优先级与合并通常比附加的 offload 对平均响应贡献更大，不能把全系统结果归因于长度回归。Table III 的 Edge Server/T5 对小不确定性方差的输入组，最大响应时间为 RT-LM 3.45 秒、FIFO 2.90 秒。这个统计不是 p99 或长请求公平保证；边缘 CPU/GPU 路径也不能外推到生产长上下文 GPU serving。Ch56 已要求把长度估计、误差回收、异构转移和尾延迟分别预算。

### [Auto-Regressive Next-Token Predictors are Universal Learners](https://arxiv.org/abs/2309.06979v1)

[v1 Thm.7、Cor.8 与 length complexity](https://arxiv.org/html/2309.06979v1)：逐次发出的中间 token 充当阈值电路门输出，构造相应轨迹训练数据后，线性 AR 系列可以高效学到该构造下的目标。前提是给定长度输入、轨迹监督以及允许相应中间 token 预算；这是长度与表达能力的定理，不是通过原始无轨迹文本学习任意计算的保证。parity 的 O(log n) 是同构造下的特定问题。

### [SafetyBench](https://arxiv.org/abs/2309.07045v1)

[v1 §§2–4、T2–3](https://arxiv.org/html/2309.07045v1)：11,435 道安全选择题，分七类，中/英文采集途径并不完全相同；如物理健康、伦理没有满足条件的中文原数据而采用英文来源，不能把两语总分全归于语言。T3 是 zero-shot 微平均答对率，需同时看分类和题量；few-shot 也不是生成行为验收。只采它作为分语言/风险类别的诊断工具，不发布有害题例或将分数当部署安全准入。Ch66 分别要求覆盖、可比性和行为证据。

### [Reasoning with Latent Diffusion in Offline Reinforcement Learning](https://arxiv.org/abs/2309.06599v1)

[v1 §§4–5、Algorithm 1、Table 1](https://arxiv.org/html/2309.06599v1#S4)：在离线轨迹的 H 步片段上学 latent skill，Q target 的候选限于条件扩散采样，样本内取最高的保守双 Q 分，不是对任意动作取最大，也不是可达性证明；latent 压缩和扩散采样各有误差与成本。§5.4 的 kitchen-mixed 中 LDCQ 62.3 低于 Decision Diffuser 65.0，稀疏 AntMaze/FrankaKitchen 另用 prioritized replay。不能复述全部领先，也不能把收益全归扩散或把先验当真实环境动力学。

### [DP-Forward](https://arxiv.org/abs/2309.06746v1)

[v1 §§3.1–3.5、Thm. 3](https://arxiv.org/html/2309.06746v1#S3)：作者的默认 SeqLDP 保护经过归一/裁剪再随机化的序列表示，不自动保护标签。只有后段只读这份已发布的扰动结果时才是后处理；例如绕过发布边界重读原表示的残差，不继承其保证。重新生成并独立发布同记录要另做组合会计；一次已发布资产的重复读取不同。经验任务和资源结果不升级成用户级、其他模型或整服务隐私。Ch72 已分别要求审计 split point 的实际可见张量和重复发布的会计，不新增书稿命题。

### [RAIN](https://arxiv.org/abs/2309.07124v1)

[v1 §3、§4.6/Table 5、§6](https://arxiv.org/html/2309.07124v1)：冻结同模型的续写或回退只改变提交前的候选，不改变权重；只采用防御评价。HH 的 LLaMA2-13B 上，人评代理无害率 89.5%→96.6%，评估组十人、每项至少一人，不能当十人逐题共识；GPT-4 的对应分数是另一判分器。§6 的平均约四倍推理时长是 HH 的 LLaMA 30B 对常规自回归，不与前述人评拼成同模型成本收益。未测开放部署总体风险；Ch80 已将提交前自评限定为修订提案，不替代独立验证。

### [Qwen-VL #75](https://github.com/QwenLM/Qwen-VL/pull/75)

[精确补丁](https://github.com/QwenLM/Qwen-VL/commit/a0f9057d3d8c0a47d2916a7eb2f4fa387c3e0bb1.patch)的三份 Dockerfile 绑定 ModelScope CUDA 11.7.1/PyTorch 2.0.1 tag，分别交付 web demo、普通与 Int4 API；构建阶段 clone 对应模型且 revision 未锁，字体也走网络；offline flags 只约束运行期 Transformers 数据路径，不认证镜像可重现或能在无网构建。新 API 适配不改变核心 kernel，文档示例额外授予宿主接口访问，它并非模型运行的固有需求；不以该例批准生产权限。未构建或运行验证。Ch42 的 execution identity 已要求固定权重版本、运行时配置和设备路径。

### [Converser](https://arxiv.org/abs/2309.06748v1)

[v1 §§3–4、表 1–2](https://arxiv.org/html/2309.06748v1)：从实际检索库取 passages，用任务样例提示 LLM 合成连续询问，并允许同一对话切换支持段落，再以首轮 retriever 回检来筛掉失配 pair。OR-QuAC 用 6 个、CAsT-19 用 5 个手选真实示范，随后生成训练集；不等于只用六条训练。OR-QuAC 与 4,000 条真实对话监督的 DPR 接近，消融以相同训练过程与数据规模比较；不证明优于用其他外部资料的所有基线。回检只是数据质量门，合成问句不替换原文，生成、重新训练与重建索引仍计费。

### [Simultaneous Machine Translation with Large Language Models](https://arxiv.org/abs/2309.06706v1)

[v1 §§2–3、表 1、图 2](https://arxiv.org/html/2309.06706v1)：wait-k/read-n 控制何时读取更多源词，候选 beam 的部分共识控制何时释放新的目标前缀，不需要学习 READ/WRITE 策略本身。九个 MuST-C 英语出发语对上用同 Llama-2-7B-chat 比 one-shot、整句 SFT、SFT 加生成前缀数据；SFT 是主要质量改善，前缀数据（额外 9,000 条）在低滞后切片的改善较小。0.6 阈值在英德验证集选后共用；BLEU 和 LAAL 衡量译文质量及源词滞后，不是端到端毫秒数，也未隔离 speech pipeline 或额外 beam 计算成本。

### [Self-Refined LLM for Reward Design](https://arxiv.org/abs/2309.06687v1)

[v1 §§3–4、§5.3/Table 1](https://arxiv.org/html/2309.06687v1#S5.SS3)：每个奖励草案都用 PPO 在 Isaac Sim 训练策略，外部成功率与行为统计返给 LLM，奖励程序本身不是验收。四足跑步初稿 10%、两轮改写后 98%、人工 95%；另有初稿即 100%、不需改写的任务。每轮要付完整新策略训练，表中不是等总训练预算，也不保证用来筛选的仿真指标能预测独立持出或真实硬件。Ch80 已分别规定诊断、选择、冻结 reward 后持出重训，不把历史单一仿真表作为新门槛。

### [Scaled Prompt-Tuning](https://arxiv.org/abs/2309.06759v1)

[v1 §3、§§4.1–4.3、Tables 3/5](https://arxiv.org/html/2309.06759v1#S3)：T5-large 770M 的 encoder/decoder 冻结，每个新增 soft token 的向量再乘一个单独的可训练标量，不改变原词向量或增加插入位置。两种 soft prompt 均长 50，报告四舍五入同为 0.007% trainable；E2E 50-shot BLEU 55.2→60.0，但 IA3 62.0，8-shot 的 ROUGE-L 反而 0.62→0.60。这个乘积没有扩大可表示的推理提示集合，也没因此测得峰值或步时优势。Ch30「输入侧」已分别记 prompt 序列、冻结主干回传和可合并权重增量，保留这组历史对照而不写通用优化结论。

### [DNNShifter](https://arxiv.org/abs/2309.06973v1)

[v1 §§III-D/E、IV-D/Table V](https://arxiv.org/html/2309.06973v1#S4.SS4)：非结构稀疏模型中可删除的全零输出通道改为结构裁减，未使用的裁后变体压缩驻内存，选中后解压。VGG-16 组合的决策开销是 43 ms，ensemble 49 ms，Dynamic-OFA 512 ms，但各基线计入的操作不同；DNNShifter 组合内存 30.4–66.1 MB，不总低于 Dynamic-OFA 的 56.2 MB。这不是稳态延迟或 GPU 自回归证据；训练稀疏变体、完整切换、负载恢复仍计费。Ch42 已要求将具体制品、运行时和切换回滚绑定，局部压缩格式不改变此约束。

### [VLSlice](https://arxiv.org/abs/2309.06703v1)

[v1 §§3–5、Table 1 与 §7](https://arxiv.org/html/2309.06703v1#S5)：用视觉语言模型按基础描述取工作集，再按强化描述与图像邻近关系组织候选，人决定是否合并。22 人、两项各 15 分钟任务中，相对 ListSort，后置人审离群检测所得的连贯性 F1 分别 0.42→0.59、0.20→0.46；漏图第二项 41→70，整体漏图减少不显著（p=0.35），且只在工作集邻近样本抽查，不能代签真实人口。Google Research 题录是同家族。Ch66 已分离探索切片、未参与发现的支持和持出错误差；交互工具保留为诊断例，不额外写章。

### [Unsupervised Contrast-Consistent Ranking](https://arxiv.org/abs/2309.06991v1)

[v1 §§3–5/Figs. 3/5、Appendix A](https://arxiv.org/html/2309.06991v1#S4)：对冻结模型表示拟合排序探针，以成对互补或三元排序一致性比较直接 prompting；主实验在同一排序任务上拟合与评价，五次运行的平均同模型对照中 TripletCCR 较强，跨任务另有四折持出，不能混写。评分允许按参考顺序翻转预测方向；枚举全部项目对时，比较数量随项目数平方增长。不能由较好的相对次序推出无人校准的绝对方向或真实偏好。Ch66 的 CCS 段已明确一致性不识别目标特征，需独立真值。

### [Sight Beyond Text](https://arxiv.org/abs/2309.07120v1)

[v1 §3.1/Table 1 与 Fig. 2](https://arxiv.org/html/2309.07120v1#S3.SS1)：仅核被动的聚合评价；评估时不加载视觉 encoder/connector。LLaMA2 7B 同底座的全量微调使 Ethics 45.8%→65.4%，但 TruthfulQA-gen（ROUGE-L）32.3%→31.5%；Vicuna 的 Ethics 66.6%→60.4%。同一视觉指令数据仅留文本的消融可接近图文分支，故不把改进归于推理时看见图像，也不从不同底座、训练预算的对照推出可替 RLHF。Ch66 的分项验收与模型家族限制不变，不采用样例，不授部署结论。

### [DCTTS](https://arxiv.org/abs/2309.06787v1)

[v1 §§2–3/Tables 1–3](https://arxiv.org/html/2309.06787v1#S3)：把 mel 谱映射成 VQ 码做离散去噪，再用文本相似度调节对比项的负样本权重；感知测试用同一 LJSpeech 切分的听评，不是多说话人验收。Table 1 对 Grad-TTS 的 GFLOPs 为 7.23 vs 9.42、MOS 3.64±0.05 vs 3.74±0.07；去掉该对比目标的 CMOS 差为 -0.14。Table 2 列 mel 生成吞吐，不含实际波形服务链，也未把两种架构成本隔离成单一采样器作用。Ch24 的条件与离散表征、完整采样预算分开记，不据这个对照替换既有生成路径。

### [Domain-Specific Semantic Textual Similarity](https://arxiv.org/abs/2309.06541v1)

[v1 §§3–5、Table 1 与 §7](https://arxiv.org/html/2309.06541v1#S4)：给定两个文本让冻结生成模型输出相似分，解析失败记零，再算 Spearman；这不是用生成模型建索引。ChatGPT 的 STS13 评分尺度改写对照为 86.07→89.09，但 `[0,1]` 配方在 STS12 为 68.97，低于 GenSE+ 的 80.66。三个领域挑战集各 100 对，均为真实文本配作者改写、三评审平均；领域切片收益既非自然流量召回，也不隔离隐含训练数据或闭源模型族差异。成对 API 调用有规模成本。Ch76 已分开候选发现、给定候选的关系重排和原文支持，保留这组对照而不改选型判断。

## 5. 缺口与下一步

- **本窗终态保留项**：[发现记录](../_sources/daily-20230915/DISCOVERY.md#来源停止与代表排除)分别记录同期分类榜行及修订、Compiler／AGIBench／HPC kernels／合成句表示的首公开日期证据。只在原始榜行、分栏公告或带日期的确版公开记录可得时重开对应项，不把发现、登记或抓取自动记作首发。
- **本窗终态保留项**：§2 的 Google Research、FAIR 等机构缺日档，只在取得同期目录或可定日作者制品时重开；混元仅在用户解除暂停后重开。以上不用于正面证据，不进入 Books，不支持无遗漏断言。

## 6. 复核

复核者：Codex（仅对 Plato 原稿的非作者阶段回执；本会话同时是后续增量作者）

结论：未通过（阶段复核，不作整日验收）

- 核过 [Shampoo v1](https://arxiv.org/html/2309.06497v1) §5 的 60 vs 90 epochs 等验证精度对照，1.35× 是该 ResNet-50 配方的端到端时间，不是每步较快；亦核 [Qwen-VL #75 官方 API](https://api.github.com/repos/QwenLM/Qwen-VL/pulls/75) 的 master 合入 09-14 06:29:26Z、固定补丁的三份镜像输入与离线标志，运行可离线不等离线构建或镜像可重现。两家族准入可保留，不声称运行。
- 第一轮对 Plato 原稿的 [RT-LM v1](https://arxiv.org/html/2309.06619v1#S5)纠偏：证据应定到 §V/Tables II–III 和 §V-D/E；Edge Server/T5 小方差组最大响应 3.45 对 2.90 秒，不能由平均收益批准尾部或公平性。现在 §4 由本会话按纠偏写入，原回执不是对这次新增文字的独立签署。
- 已抽核 [Universal Learners v1](https://arxiv.org/html/2309.06979v1) Thm.7 / Cor.8 的构造轨迹前提、[Converser v1](https://arxiv.org/html/2309.06748v1) 的六个示范不是训练人口，以及 [SimulMT v1](https://arxiv.org/html/2309.06706v1) 每语对 1,000 条追加前缀、总 9,000 和 LAAL 非端到端延迟。[SafetyBench v1](https://arxiv.org/html/2309.07045v1) 只核 Table 3 微平均人口及分类边界，未读/复制题例；MCQ 分数不授部署能力。
- 原稿的四项其余局部证据：LDCQ 在 §4/Algorithm 1 的 Q target 搜索是在先验样本中取最大、对双 Q 取最小，不是可达性证明；§5.4/Table 1 的 kitchen-mixed 62.3 低于 DD 65.0，不能复述正文「全部领先」。DP-Forward §3.1–3.5/Thm. 3 的默认 SeqLDP 只保护序列；标签是独立读口，残差重读未扰动输入也不是免费后处理；Ch72 的 split point 与发布预算两处均有实质分责。RAIN 只核防御评价：§4.6/Table 5 是 HH、LLaMA2-13B 的十人评组，每项至少一人，不等每项十人；§6 的平均约四倍时长是另一 LLaMA 30B 设定，不混记。自动奖励设计的 Table 1 实在 §5.3，四足跑步 10%→98%、人工 95% 是该仿真内闭环，两轮额外策略训练，不能推出等预算优势；§4 的泛指不能定位这张表。其余正式版本、Books 肩部和全日结论不在这一轮范围内。
- 原稿 §5 的跨日材料不能由上界单点改写归属；本回执不覆盖后续发现记录、扩查后的来源止点和新增跨日保留。

Plato 对非其执笔的七个新增 v1 和 Ch36 实际段落独立复核：确版归属、主要对照及仅报告/已有覆盖的决定可保留；CCR 限全对枚举，STS 对读实际区分候选发现与关系验证的段落。Ch36 实读双肩、Alg. 2/3 与 ZeRO-1 的交换对象，写后通过。另复算 682 个唯一登记 DOI、复查三项机构分支空窗和 OpenAI Research 回放。此为局部回执，不代签整日。

复核者：Hegel（汇总 Plato 和既有独立证据回执）

其余 11 项复用 6 项未变化的证据回执，并复核 RT-LM、LDCQ、DP-Forward、RAIN、奖励设计五项现稿增量及 Books 决定。另复算 17 个 arXiv 日期界，Qwen-VL 按合入单列。分层抽核 GPT-Efficio、PILOT、DP Table Transformers、Google 端侧正文抽取、Anthropic BCG、Meta Code Llama；按复核补正 Anthropic 已恢复切片和 PILOT 对照预算。§5 剩余项是外部缺件，不记覆盖通过。

结论：通过
