# Daily Research — 2024-08-17

**规范：** V3
**窗口：** 2024-08-16 ～ 2024-08-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:04:25+08:00

## 1. 结论

当日最值得留下的是两个接口上的区别：P/D 分离并不要求网关预测到每个实例的实时余量，让网关排序、Prefill 自己接单可避免把请求锁进忙实例的队列；同一扰动预算也不保证不同模型的归因分数共用一个量尺。两点已分别落到 Ch55 和 Ch66。共享随机性的推测解码还把「输出分布相同」和「同一随机事件下输出序列相同」分开；这一点已有 Ch48 正文覆盖，本日不把后续 v3 定理当作 v1 结论。

按家族计，21 项完成当窗精确版证据审阅（17 个首次论文事件、4 个重要修订家族），包括 14 项标准和 7 项深入；原始 CS 三段计数和具体筛选理由见[发现记录](../_sources/daily-20240817/DISCOVERY.md)。未把各源重复入口、权重工件或日榜宽命中计入家族数。评测与性能均是原文限定结果，未运行作者实现或复现实验；特定历史目录与一个权重工件的公开可读日期另列隔离项。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)按原始时间换算，2024-08-16 本日一项平台处置披露；只核防御性治理证据，无新模型、安全机制或接口保证。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)分页参数未恢复到 2024；按本日模型、Agent 和系统主题补查官方新闻与平台发布档，未获当窗技术材料。 | 受阻 | 缺日档或可跨窗完整定位的官方研究列表；当前列表与定点搜索不能代签。 |
| SRC-GOOGLE-AI | [Google Research 当月目录](https://research.google/blog/2024/08/)本日音乐推荐文章不改变模型主线，另有 [Google 作者推测解码论文](https://arxiv.org/html/2408.07978v1)由当日 arXiv 榜定位；[DeepMind](https://deepmind.google/research/)日期主题定点补查。 | 受阻 | 该旧月档与具名论文可核；DeepMind 出版分页未恢复 08-16 的历史切片。 |
| SRC-META-AI | [Publications 第 13 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)见 08-15/16/20 夹口；08-16 DAPO 为一般策略镜像下降研究，Llama 3 只处理当日改版。 | 已检查 | 无 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml)以 08-09 Audio 与 08-29 VL 夹住目标日；无同窗主线发布。 | 已检查 | 无 |
| SRC-DEEPSEEK | [技术更新纪要](https://api-docs.deepseek.com/updates/)08-02/09-05 夹口；[Prover 论文](https://arxiv.org/html/2408.08152v1)与[作者项目](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5)同家族，论文归 08-16，另分查 Base/SFT/RL 工件。 | 受阻 | Base 最初外部可读自然日不定，见 §5。 |
| SRC-MOONSHOT | [官方更新纪要](https://platform.kimi.com/blog/posts/changelog)07-31/08-28 夹口及[官方工程](https://github.com/MoonshotAI)以长上下文、训练和 Agent 日期定点补查，未获同窗技术正文。 | 已检查 | 边界仅可恢复的主题记录。 |
| SRC-TENCENT-HUNYUAN | 按当前授权暂停，不扫描或替代恢复。 | 受阻 | 暂停不是零命中；仅由明确授权重开。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[GLM-4 作者工程](https://github.com/zai-org/GLM-4)以 2024-08-16 定点查开放模型、长文、Agent 与训练；没有可核同窗新原件，普通 issue 不当发布。 | 受阻 | 作者项目可核，但研究目录未恢复到当日。 |
| SRC-BYTEDANCE-SEED | [年度目录](https://seed.bytedance.com/en/public_papers)原站 API 的论文 0/20/40 到末页，共 47 个返回项、total 52；Blog 0/20 到末页仅两项带英文可见正文。返回项中未发现同窗主线发布。 | 受阻 | 论文目录差 5 条无法认定归属，博客历史条目不足；见 §5。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[历史更新纪要](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 2024 年 8 月段及 [ERNIE 官方工程](https://github.com/PaddlePaddle/ERNIE)，按训练、架构、多模态、部署主题定点复查。 | 受阻 | 服务更新可查，本日研究日档未复原。 |
| SRC-XIAOMI-MIMO | [MiMo 初版项目](https://github.com/XiaomiMiMo/MiMo)及[首份技术报告](https://arxiv.org/abs/2505.07608)始于 2025；本窗不适用。 | 不适用 | 无 |
| SRC-MINIMAX | [英文技术入口](https://www.minimax.io/blog)、[中文技术入口](https://www.minimaxi.com/blog)与[官方工程](https://github.com/MiniMax-AI)按本日长上下文、多模态与推理定点查；具名 Video-01 在 [08-31 官方页](https://www.minimax.io/news/Video-01)。 | 受阻 | 只核具名公开件；当日研究目录未复原。 |
| SRC-ARXIV | [Friday 08-16 完整官方 CS 榜](https://web.archive.org/web/20240816013006id_/https://arxiv.org/list/cs/new)三段按规定主题筛，跨类别去重并点查版本；查到三段各自末条，不以提交或抓取时间替代公开日。 | 已检查 | 宽榜仅补漏，不声明全学科召回或逐项复核。 |
| 表外：[FuseAI](https://huggingface.co/FuseAI/FuseChat-7B-v2.0) | 仅由同窗 arXiv 具名项目触发：核 08-16 发版、2 月原稿和当日具体 token 对齐及对照差额，归同一家族。 | 已检查 | 无 |

未扫描每周组。除上表作者原件定点核查，无已识别且需要额外扫描的当窗会议、协议或运行时触发；不查暂停材料及其替代入口。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Kraken](https://arxiv.org/html/2408.07802v1) | 2024-08-16 | 把 TP collective 的重叠余地写进模型分支设计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练、规模和引擎验证不闭合为通用选型。 |
| [Training Language Models on the Knowledge Graph](https://arxiv.org/html/2408.07852v1) | 2024-08-16 | 固定已见事实时区分生成错误变少与剩余错误更难辨别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控语料反侧，不改真实文本 scaling 合同。 |
| [Continuous Perception Benchmark](https://arxiv.org/html/2408.07867v1) | 2024-08-16 | 用人工可见性控件破除视频题可由独立短片段解决的假设；2 + 1 + 2 = 5 | 标准完成 | 仅报告：留下任务控件，不把计数困难确定为记忆瓶颈。 |
| [Coupling without Communication and Drafter-Invariant Speculative Decoding](https://arxiv.org/html/2408.07978v1) | 2024-08-16 | 目标边际不变之外，定义目标样本不受 drafter 切换的同事件耦合；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)。 |
| [FuseChat](https://arxiv.org/html/2408.07990v1) | 2024-08-16 | 重要修订：从 MinED 分布映射改为语料对齐统计，并把异词表教师对照扩到新模型；不重复评分。 | 深入完成 | 仅报告：单 pivot/数据/对齐策略的证据，不代通用 tokenizer 改判。 |
| [Asteroid](https://arxiv.org/html/2408.08015v1) | 2024-08-16 | 异构边缘节点的 stage 内复制和保留微批进行阶段 replay；2 + 2 + 2 = 6 | 标准完成 | 仅报告：边缘小规模运行点不改通用弹性状态合同。 |
| [PeriodWave-Turbo](https://arxiv.org/html/2408.08019v1) | 2024-08-16 | 将多步声码 flow 路径转为固定少步并单独训练保真；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部声码器推理，不是在线声流协议。 |
| [Mamba Retriever](https://arxiv.org/html/2408.08066v1) | 2024-08-16 | 验证 causal SSM 替换长文 dense 编码器的长度/准确率取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅 passage 编码，不改在线 RAG 延迟预算。 |
| [RAGChecker](https://arxiv.org/html/2408.08067v1) | 2024-08-16 | 以 claim entailment 分账 retrieval 覆盖、使用及生成错误；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。 |
| [Extracting Sentence Embeddings from Pretrained Transformer Models](https://arxiv.org/html/2408.08073v1) | 2024-08-16 | 简单随机 token 向量经同类聚合/整形可逼近 STS，分类不共享增益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控小基线，不据此改 dense retrieval 默认 encoder。 |
| [Cross-Modality Video Coding](https://arxiv.org/html/2408.08093v1) | 2024-08-16 | 把场景内容拆成文本/图像锚和运动，明确语义重建与像素保真不等价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。 |
| [Normalized AOPC](https://arxiv.org/html/2408.08137v1) | 2024-08-16 | 纠正原始 AOPC 跨模型比较的可达量尺差；3 + 1 + 2 = 6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。 |
| [KOALA](https://arxiv.org/html/2408.08146v1) | 2024-08-16 | 在 verifier 不换权的条件下验 draft head 容量与起草成本的折衷；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)。 |
| [P/D-Serve](https://arxiv.org/html/2408.08147v1) | 2024-08-16 | 区分入口调度、Prefill 接单与 KV 交接，多池闭环不等仅拆阶段；3 + 2 + 2 = 7 | 深入完成 | 整合：INFER-PD-DISAGGREGATION，[Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#从静态-pool-ratio-到耦合的-slo-control-state)。 |
| [DeepSeek-Prover-V1.5](https://arxiv.org/html/2408.08152v1) | 2024-08-16 | 一次生成可抽取被 Lean 核验的局部前缀，再恢复到搜索状态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-PLANNING，[Ch79](../../../../books/part-07-agent/79-planning.md)。 |
| [Towards Flexible Perception with Visual Memory](https://arxiv.org/html/2408.08172v1) | 2024-08-16 | 推理读取可编辑向量库和近邻身份，插入新类不改 encoder 权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：端到端有独立 index，但仍是视觉分类，不作全局遗忘保证。 |
| [BAM: Branch-Attend-Mix](https://arxiv.org/html/2408.08274v1) | 2024-08-16 | 将 dense 专家的 attention 与 FFN 一起 upcycle，按 K/V 共享换容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限的 attention/FFN 联合运行点，不改通用稀疏 dispatch。 |
| [ScalingFilter](https://arxiv.org/html/2408.08310v1) | 2024-08-16 | 用同语料大小模型的损失差替代外部参照集质量门；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单配方验证，不把它当普遍的预训练数据质量定义。 |
| [SamPO v2](https://arxiv.org/html/2406.10957v2) | 2024-08-16 | 重要修订：修正梯度系数的表达并加入大模型人工评价，影响原证据强度；不重复评分。 | 深入完成 | 仅报告：增量是公式澄清和有限评价，不改通用长度校准。 |
| [CoTFormer v2](https://arxiv.org/html/2310.10845v2) | 2024-08-16 | 重要修订：固定深度的中间状态读出之外，加训练期随机段容量和推理时路由预算；不重复评分。 | 深入完成 | 仅报告：理想 MAC–PPL 曲线未闭合 GPU 运行时选择。 |
| [Persona Inconstancy v3](https://arxiv.org/html/2405.03862v3) | 2024-08-16 | 重要修订：纠正低熵组中「单独异议者」与「处于支配下的 agent」混读的 Table 1 解释；不重复评分。 | 深入完成 | 仅报告：重新切分原观察，不提供可泛化的协作策略或权限合同。 |

## 4. 证据与知识整合

### [Kraken](https://arxiv.org/html/2408.07802v1)

v1 §3、§4.1–4.4 / Table 4 / Fig. 4–5、§5。层内在固定个数的窄子层上保局部残差计算，在下一层的独立计算期间并行进行来自前一层的 collective；仅把 Attention/FFN 并行、减少一次 AllReduce 的 GPT-J 式基线没有该重叠。OpenWebText 上训练的较小模型与 SuperGLUE 保留了单独的质量比较；TTFT 引擎实验为 TensorRT-LLM、8×A100 40GB/NVSwitch、4/8 路与多 context，65B/175B 因 OOM 只实跑四分之一层，且为匹配 kernel 支持更换了 dModel。参数不是严格一一相等，均值 TTFT 不能当训练后同等质量下的大模型服务优势；在线并发/SLO 未给出。

### [Training Language Models on the Knowledge Graph](https://arxiv.org/html/2408.07852v1)

v1 §2–5 / Figs. 2–5。同一知识图谱显式控制是否把事实列入训练；decoder-only 3.15M–1.61B（不计 embedding），报告已见与未见组，不把未见错误叫回忆失败。给定子集下加大模型/训练能降低已见事实错误，但温度控制改变 precision/recall，对每个 LM 单训检测器仍观察到被测较大 LM 的剩余错误难检测。剩余错误人口随模型改变，不能推出同一错误在任何更强模型中必更难检测；也不能以合成图谱的 FLOPs 点替普通语料 compute-optimal 训练。

### [Continuous Perception Benchmark](https://arxiv.org/html/2408.07867v1)

v1 §3–4 / Tables 1–3。沿扫描镜头只显露部分对象，把重复可见和没进帧的对象分开；200 个合成测试实例、10 类，变体改变遮挡、时长和视角。比较直接消费视频及短段 caption 后汇总的 LLoVi，Gemini 与开源模型在任务上均有计数偏差。设计支持增测跨时可见证据，不足以从跨模型差异单独归因记忆或去重，也不纳入后来版本新增的诊断模型与控制。

### [Coupling without Communication and Drafter-Invariant Speculative Decoding](https://arxiv.org/html/2408.07978v1)

v1 §§3–5 / Theorems 1–3 / Table 1 / Fig. 2。每个分布独立映射自身概率到共享随机事件，在正确目标前缀上由 target 自己定 token；draft 匹配才推进，换 drafter 不改变该协议同一随机事件上的目标 token。标准接受/残差能维持边际但不提供这份路径身份。零概率和 tie 处理属于协议定义；跨轮需保持目标概率、前缀和位置的随机索引，实际并行数值或不同采样器不由同种子自动等价。无通信指不交换分布来配对抽样，不代表系统无需消息。对离散分布对的最坏匹配下界为 `(1−TV)/(1+TV)`，不能承诺等于交换分布的最优值。Gemma 2 27B/9B/2B 的有限示例和 32 位置的碰撞重抽不是服务测速。Ch48「共享 Gumbel 耦合」正文已写分布与随机事件、费用与数值边界；其后续 v3 定理不回写 v1。

### [FuseChat](https://arxiv.org/html/2408.07990v1)

8 月稿 §3.3、§4.1、§4.6–4.7 / Fig. 10–11 对照[2 月 v1](https://arxiv.org/html/2402.16107v1) §3.2–3.3；[作者 card](https://huggingface.co/FuseAI/FuseChat-7B-v2.0/blob/main/README.md)明确是同技术报告更新和 6-source 工件，而不是首次发明 fuse-then-merge。新增将序列对齐累计成词表映射统计，遇 n→1 以频率混合来源分布，旧 MinED 是具体对照，在 InternLM2-Chat-20B/OpenChat-3.5-7B 配对的有限评测更优。单一对齐数据和 judge，teacher 数量、训练规模及 merge 变化不能合账为对齐单项收益；统计映射也不认证每个上下文等价或服从原教师分布。

### [Asteroid](https://arxiv.org/html/2408.08015v1)

v1 §3.2–3.4、§5.1、§5.4–5.7。异构 edge 中把不匀称的 pipeline stage 局部复制，用 stage 内 DP 分流瓶颈；planner 同时约束设备内存和传输。pipeline replay 用在途微批和可重新部署 stages 重放中断，训练时仍有激活、梯度与模型版本依赖。Jetson Nano/TX2/NX 固定小拓扑，退出恢复对照用 EfficientNet-B1 单环境；同条件与纯 DP、PP 对照看到吞吐和恢复差异，多个同时故障、版本提交一致性和任意 LLM/高速互连可移植性未证明。

### [PeriodWave-Turbo](https://arxiv.org/html/2408.08019v1)

v1「PeriodWave-Turbo」「Experiment and Result」「Ablation Study」。从已训练的波形向量场启动，改固定 Euler 2/4 步后加入多尺度重建与判别反馈，而非把原 16 步求解器直接截断；2 步更省但 4 步的质量较强，去重建/对抗的消融仍可能不稳定。LJSpeech/LibriTTS，实测声码 CPU AMD EPYC 7313/GPU RTX A6000，模型大小和部分基线训练语料不同；听感、xRT 和训练预算须分账，不能把少步、PESQ 或条件声码计时外推到整条流式 TTS。

### [Mamba Retriever](https://arxiv.org/html/2408.08066v1)

v1 §§3–4 / Tables 1–2 / Fig. 1。取末尾 EOS 状态形成 L2 归一 embedding，短文本用 MS MARCO/BEIR，长文本用 LoCoV0，长输入在适配后才试超预训练长度；不是把 generator 的长状态原样当 retrieval 效果。效率数据为单 A100 40GB、BF16、长 passage，逐长度各模型选吞吐最好的 batch、计时不含 tokenizer。该对照不能解释 query 在线 P95、索引构建或 RAG 成功率；不同预训练和规模也不隔离纯架构收益。

### [RAGChecker](https://arxiv.org/html/2408.08067v1)

v1 §3.2–3.3、§4.1–4.4 / Table 2。把参考、返回证据、实际输出拆成 claims，用 entailment 分清没召回、召回未用与无支持生成；扩大检索面不必然增加正确使用。八个系统、280 对答、每对双人标注，模型评分与人工的相关性是这套回答比较的 meta-eval，不是逐个归因标签准确率证明；参考本身、分句和判断器均可错。Ch66「检索阶段先要问召回文档还是所需信息」及其后 exposure/recovery 条款已经区分 evidence 份额和生成消费，故只留本日有限原始测量。

### [Extracting Sentence Embeddings from Pretrained Transformer Models](https://arxiv.org/html/2408.08073v1)

v1 §§2–5 / Tables 2–4。BERT 110M 的层和 token 汇聚之外，按相同家族技术改变静态/随机 token 向量的 pooling、中心化与后处理。随机表处理后能接近 BERT 的平均无监督 STS，聚类也有差异，但监督分类没有相同增益；这里可能保留词项重合而不验证表达关系。其反侧价值是强化便宜的 representation baseline，而不是随机表能支持长文检索或代替上下文表征。

### [Cross-Modality Video Coding](https://arxiv.org/html/2408.08093v1)

v1「CMVC Scheme」「Experiments」/ Figs. 1–6 / Tables 2–3。语义描述/运动与图像锚实际进入不同 decoder 路径，TT2V 的极低码率可保描述内容但不保证原像素，IT2V 增加关键帧和插值适配后更接近原画面。传统编码与学习式编码的 DISTS 曲线限于原文码率和数据，部分学习基线没有覆盖极低码率；关键帧选取、LoRA 拟合与生成成本不能当传输字节而省略。Ch23 已区分任务语义、生成后处理与原始信号保真，本实验不支持直接替代保真 codec。

### [Normalized AOPC](https://arxiv.org/html/2408.08137v1)

v1「Problem formulation」/ Tables 1–2、「Normalized AOPC」「Results」/ Figs. 2–4、「Limitations」。固定样本与扰动合同仍可能因为模型依赖特征数/交互不同得到不同的可达上下界，原 AOPC 排序不唯一反映归因方法。以每模型/输入的上下界归一，需同报原始量；分母退化不可做排序。作者短 Yelp 文本上用穷举验证 beam 近似，高维 beam 从 5 加到 50 变化小不代表找到真极值。写入 Ch66 共同遮挡预算之后，旧的同模型低成本基线仍保留；发布的是量尺校正，非因果归因证书。

### [KOALA](https://arxiv.org/html/2408.08146v1)

v1「KOALA」「Experiments」「Ablation Study」/ Fig. 4、Tables 1–2。同一个 frozen target 的末端 hidden states 供更深 draft head，额外判别训练校准候选；改 head 与训练目标增加起草成本，故对照看真实推进和净时延而非独看命中。Vicuna 7B/13B/33B、Medusa/EAGLE、MT-Bench 的 batch=1 实验有作者报告的增益，候选 depth、训练和硬件条件不可外推到高并发及 fleet；非 greedy 对照不另证明任意实现的采样校正。Ch48 已有「单位进展成本」与 draft/verify 分责，本日不复制专用 head 配方。

### [P/D-Serve](https://arxiv.org/html/2408.08147v1)

v1 §3.2–3.7、§4.1–4.2 / Figs. 9、12–15。把 SSE 连接数用于排候选，而不把它当实际可接单容量；Prefill 无槽即明确拒绝，网关在原文 timeout 内顺序尝试少量候选，等 KV 交接仍占 slot。布局和连续 D2D 传输是另一变化；恢复用替代实例和清理，在途 decode 不自动迁移。§4 的 Pangu/Ascend/MindSpore，镜像数百 NPU、生产数万 NPU，负载来自服务微调样本而非可公开生产流量，压力逐级增大使用完成补位；图与读数归一，具体并发、精度与绝对 SLO 未披露。原论文的拆分基线对 aggregate、池比例吞吐、转发稳定性与 D2D 搬运速度是不同对照，不相乘或归给单一改动。Ch55 仅写「网关排序 ≠ Prefill 接单」及超预算降级，局部拒绝不代表取消/完成，未改 KV 生命周期。

### [DeepSeek-Prover-V1.5](https://arxiv.org/html/2408.08152v1)

v1 §2.3–2.4、§3.1–3.4、§4 / Tables 1–3。RL 的终局奖励来自 Lean 验证；搜索另取第一次验证错误前的局部有效 tactic，保留路径与中间状态重启生成，RMaxTS 的探索奖励不代终局验收。miniF2F/ProofNet 给出了训练阶段、全稿采样和树搜索不同对照；原文统一列 generation 次数 K 的规则不是同 tokens、wall-clock、验证成本或算力，最高结果还依赖预算/混合提示。只适用于已形式化的普通定理验证；既不评陈述忠实于自然语言，也不评通用规划、外部实际执行。Ch79 已写形式状态身份、局部通过/最终 Lean file kernel 验收以及未证分支，故不新增第二套机制描述。

### [Towards Flexible Perception with Visual Memory](https://arxiv.org/html/2408.08172v1)

v1 §2、§3.1–3.7、§4 / Table 1、Figs. 2–4。用 frozen visual encoder 和可编辑 exemplar 库，由 cosine 近邻与 RankVoting 恢复标签；扩大 k 也可能因远邻失真降分，新类插入用 DINOv2+ImageNet/NINCO 的有限对应，规模实验另有机器伪标注。删除条目改变此索引可读集合，不会清掉 frozen backbone 记过的知识、其他索引副本或跨请求输出。交换了重训与 index 驻留/搜索/标签治理，未见联合维护费用的生产证据。

### [BAM: Branch-Attend-Mix](https://arxiv.org/html/2408.08274v1)

v1 §§4–7 / Tables 1–6。保留 dense 专家 attention 的不同投影，soft MoA 与 FFN 路由分开；K/V 可独立或共享，后者降 cache/投影开销但弱化 specialization。590M 与 2B seeds 的 BTX 对照分别看 token 与 compute matching，增添 FFN 专家做参数对照，稀疏 top-1/2 attention 多领域没有复制 soft 路由的增益。质量、训练预算和分析的推理 FLOPs/KV 不能合并成实测吞吐；soft attention 仍执行全部专家，模型尺寸和路由设置限制外推。

### [ScalingFilter](https://arxiv.org/html/2408.08310v1)

v1 §§2–3 / Tables 1–4。取同语料小/大 LM 的 PPL 比（等价于 log PPL 差）为文档排序，不需要额外正类参照集，但仍依赖这两个 meta-model 的数据分布。CommonCrawl/CCNet 底库，各过滤器保留 70% 文档，再用固定 1.3B 配方比较零样本；报告同时看 embedding 多样性，统计代理不等语义覆盖或偏差消除。对照包括大 meta-model 本身的 PPL；不能从一个配方、持留任务和过滤比例推出所有语种/规模收益；两次打分与 meta 模型训练也非免费。

### [SamPO v2](https://arxiv.org/html/2406.10957v2)

精确 v2 Eq. (4)、§4–5、Appendix I，对读 [v1](https://arxiv.org/html/2406.10957v1) 同公式与原自动评价：把梯度乘子从 margin 符号改为含 `β·sigmoid(−Δ)` 的系数，避免把 margin 自身当梯度权重。核心算法仍对偏好对较长响应的 token log-ratio 子样本匹配长度，不能消除所有长度偏好。v2 增加一个 Qwen1.5-72B 系模型、约 48 万偏好样本一轮适配、三任务人工二值评价；是新证据但不是公开可重跑数据或严格匹配总体训练预算。分别留人评与自动 judge，不认定所有对话/长短 response 的通用收益。

### [CoTFormer v2](https://arxiv.org/html/2310.10845v2)

精确 v2 §4.1–4.3、Figs. 4–5、§5；[v1](https://arxiv.org/html/2310.10845v1) §2–4 已有重复 block 与过去中间状态注意力，没有这份推理预算取舍。训练把后续 repeat 容量随机化并有可训练 per-repeat gate，推理以 router weights 决定 token 深度；同模型对照固定全体深度与自适应路径，以 MAC 而不是墙钟作预算。零 repeat 档 Block Universal Transformer 反胜；同预算下固定重复训练也有更优困惑度，且中间态增加 mask、历史驻留和 batching 成本。只确认 §4 新的算量/质量选择，不将其当任意服务的加速或默认执行计划。

### [Persona Inconstancy v3](https://arxiv.org/html/2405.03862v3)

精确 v3 §3、§4.1 / Table 1、§5 及限制，对照 [v2](https://arxiv.org/html/2405.03862v2) 同表与段。分开初始私下回答、讨论发言、组预测及事后私答后，「仍坚持自己初始答案」「在讨论中暂时附和」「事后转向组答案」不能用一个一致率代替；新版明确单独异议者在该配置下改成组答案的倾向高，并区分其他受支配的分组。GPT-3.5-Turbo/AutoGen 的单套群组模拟及各熵类样本不均，只支持这个表的条件解释，不是人类代表性、任意 Agent 团队失效率或 initiator 的独立因果估计。未采用涉及身份替换的操作或例子。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言：

- Anthropic [Research](https://www.anthropic.com/research) 的 2024-08-16 同窗条目：当前页面类似分页参数未返回该历史段，官方新闻/平台日期检索未定位具名材料。须可核日期的历史 Research 目录或同窗原作者页，只重开 §2 的 Anthropic 审阅。
- Seed [年度论文目录](https://seed.bytedance.com/en/public_papers)返回论文与 total 差 5 项，技术博客未恢复 2024-08-16 的完整日档。可接受同一官方列表原分页/历史快照或能独立定日的当窗技术原件，只重开该源当日切片，不以差额推定有论文。
- DeepMind 出版、智谱、文心和 MiniMax 只到 §2 的可见原件及具名边界。取得相应机构 08-16 的真实历史分页、带日期作者原文或具体有新证据的发布后，各自定点重开；不把当前通用首页或日期搜索当历史切片。
- [DeepSeek-Prover-V1.5-Base 权重历史](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V1.5-Base/commits/main)：首次模型文件 commit 落北京时间 08-15；作者公告及 README 在 08-16，并不能排除 08-15 公开或证明仍私有。需官方可审计的公开权限变更/该 revision 的对外访问记录，或带公开日期且明确该 revision 的原作者声明；只重开 Base 工件。论文日期与 SFT/RL 文件版本是不同事件。
- 暂停的来源只等明确授权重开，不扩大到替代渠道。

## 6. 复核

复核者：/root（非报告作者）
结论：通过

按实际 14 个日源、FuseAI 精确触发、当日原榜逐段及日期停止条件核对候选。21 个家族全部对证身份、精确版本、审阅档、证据与 Books；复查共享随机事件的 v1 采样、SamPO 式 4、CoTFormer 动态预算、Persona 分组读法，区分更新工件与新家族。重点核 OpenAI 处置仅作防御性元信息、Google 音乐场景、Meta DAPO 与后训练同名异族，分层抽查 07705、07930、08027、08145、07884、08070 及 Llama、DESV、DistTrain 版本排除；未把宽榜当逐条复审。独立实检 Ch55 与 Ch66 两处正文和直接相邻论证，隔离 Base 权重外部可读日期及机构历史档缺口。V3 与空白核验通过；未运行模型或工件。
