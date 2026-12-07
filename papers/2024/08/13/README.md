# Daily Research — 2024-08-13

**规范：** V3
**窗口：** 2024-08-12 ～ 2024-08-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:25:04+08:00

## 1. 结论

今天最清楚的区分是**保留多少计算输入**与**能从这些输入提取多少有用证据**。CREST 小字典可让同一验证器接受更长草稿，但作者没有完成可比的线上速度测量；mPLUG-Owl3 把视觉 patch 从文字 self-attention 序列中移出，能在给定预算下处理更多图，但图片被指明之后，任务准确率仍随干扰图增加而下降。ToolSandbox 则说明工具调用格式正确与真实环境效果正确不是同一个指标：允许多条合法路径，也要观察关键状态是否实际到达、禁止事件是否发生。

恢复的 arXiv CS 榜含 284 New / 30 Cross / 196 Replacement，是未按主题筛选的展示量。本窗保留 14 个唯一家族（2 个重要修订），9 项标准审阅、5 项深入审阅；本日报告未改 Books，覆盖依据和外部保留项见 §4–5。没有复现实验。

## 2. 来源覆盖

具体止点、日期归属和排除样本见[发现记录](../_sources/daily-20240813/DISCOVERY.md)。没有扫描每周组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research / RSS](https://openai.com/news/rss.xml)查 08-08 System Card 至 08-13 SWE-bench Verified；对读[模型更新日志](https://help.openai.com/en/articles/9624314-model-release-notes) 08-12 GPT-4o。 | 已检查 | 日志不公开具体机制、评价分母或可区分的发布约束，未入选；不把当日 ChatGPT 更新冒充新一代模型或 API 版本。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)和具名 [July Circuits](https://www.anthropic.com/research/circuits-updates-july-2024)，限模型、Agent、解释性与可靠性。 | 受阻 | 可见具名更新在窗外，目标日独立历史目录未恢复。 |
| SRC-GOOGLE-AI | [DeepMind 历史博客](https://deepmind.google/blog/page/9/)与 [Google Research 八月](https://research.google/blog/2024/08/)（08-09、08-16 邻界），定点核 Gemma Scope 早晚原件和 arXiv v1。 | 已检查 | 晚代 GCS 对象独立首公开日不可由对象头推出；本窗采用 08-12 官榜可核的 arXiv 技术稿增量。 |
| SRC-META-AI | [FAIR p13](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)从 08-15/16 至 08-11 邻界；08-12 ConPaS 论文只解决通用 MILP；UniBench 回到 08-12 arXiv 首发证据。 | 已检查 | 作者 UniBench 机构条目标 12-18，不与本窗重计。 |
| SRC-QWEN | [原 RSS](https://qwenlm.github.io/blog/index.xml)08-08 Math、08-09 Audio 至 08-29 Qwen2-VL。 | 已检查 | 可见官方模型技术博客无本窗新条目。 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/#date-2024-08-02)与[项目仓](https://github.com/deepseek-ai)，限 08-02 缓存至 08 月中旬及目标日具名模型/系统。 | 已检查 | 可见入口没有可归属本窗新增，不能替代未公开研究。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog)07-31～08-28，与 [MoonshotAI](https://github.com/MoonshotAI)具名推理、长上下文和 Agent 查漏。 | 已检查 | 可见公开项目无本窗新披露；非整站历史目录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问或以其他入口替代。 | 受阻 | 不计作本窗覆盖；仅用户明确恢复后定点继续。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[GLM-4](https://github.com/zai-org/GLM-4)、[CogVideo](https://github.com/zai-org/CogVideo)，限当日模型、训练、推理与 Agent。 | 受阻 | 可见项目记录不足以复原目标日研究目录，不写零命中。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)和[技术报道](https://seed.bytedance.com/en/research)按 2024 年相关主题筛，英文论文见 offset 0/20/40，博客接续 07-29～09-03。 | 受阻 | 英文响应 47/52、中文论文接口空，缺目标日完整切片。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)及[千帆更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)，限八月文心模型、训练和推理。 | 受阻 | 可见日志不替代 2024-08-12 原研究目录。 |
| SRC-XIAOMI-MIMO | [作者仓](https://github.com/XiaomiMiMo/MiMo)的创建记录为 2025-04-26。 | 不适用 | 该项目入口晚于本窗。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[作者仓](https://github.com/MiniMax-AI)查同日模型、后训练与交互系统。 | 受阻 | 缺可回放的该日研究/工程列表。 |
| SRC-ARXIV | [08-12 CS 原榜](https://web.archive.org/web/20240812013448id_/https://arxiv.org/list/cs/new)的 284/30/196；限定清单 12 个 CS 分类内的模型、训练、推理、多模态及 Agent 术语与相关标题查漏。 | 已检查 | 榜日是公告日；不把所有宽表条目算作有效新候选，也不以提交或收录日代替正文披露。 |
| 表外：[Apple ToolSandbox](https://machinelearning.apple.com/research/toolsandbox-stateful-conversational-llm-benchmark) | 定点核当窗家族，Apple 页标后续会稿日期。 | 已检查 | 不用 2025 年会稿给 v1 补指标。 |
| 表外：[X-PLUG](https://github.com/X-PLUG/mPLUG-Owl) | 对照当日 arXiv v1，作者记录代码与权重的发布。 | 已检查 | 未复现或核运行时。 |
| 表外：[VITA](https://github.com/VITA-MLLM/VITA) | 对照当日 arXiv v1，代码当时还在审核。 | 已检查 | 不用后续实现或榜单给 v1 补指标。 |
| SRC-OPENREVIEW | 指定页面暂停；本窗没有其他已确认的该入口触发。 | 未触发 | 不从镜像恢复暂停材料。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Language-Contrastive Decoding](https://arxiv.org/html/2408.04664v1) | 2024-08-12 | 单路多模态解码容易沿语言先验 → 用 text-only 分布及其熵决定对照强度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部幻觉评价，不推出通用采样规则。 |
| [LLM Stability](https://arxiv.org/html/2408.04667v1) | 2024-08-12 | 固定请求参数不等可重复 → 分开原串一致、解析答案一致和正确率的重复测量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体 API 与解析器下的复测证据。 |
| [CREST](https://arxiv.org/html/2408.04678v1) | 2024-08-12 | REST 的全量索引可因稀有长匹配过早选定低质量树 → 压缩与频率选择改变存储—验收长度边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：INFER-SPECULATIVE-DECODING 的检索起草实例，未证墙钟。 |
| [ToolSandbox](https://arxiv.org/html/2408.04682v1) | 2024-08-12 | 固定答案或轨迹漏掉状态依赖 → 用真实模拟状态和必需/禁止事件验多条合法路线；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Outcome Witness](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#outcome-witness-决定分数能够声明到哪里)。 |
| [Understanding the Performance and Estimating the Cost of LLM Fine-Tuning](https://arxiv.org/pdf/2408.04693v1) | 2024-08-12 | 参数激活比例不能直接报价 → 拆稀疏路由、批量上限和算子利用率，分两类瓶颈估计吞吐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单卡两种模型的拟合，不作成本公式。 |
| [UniBench](https://arxiv.org/html/2408.04810v1) | 2024-08-12 | 综合零样本榜会压平关系和计数 → 同家族规模比较与分簇任务显示不同能力不按同一斜率变化；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 平均值与切片](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#平均值切片与不确定性)。 |
| [FUSE](https://arxiv.org/html/2408.04816v1) | 2024-08-12 | tokenizer 边界不同使目标梯度不能直接传 → 正向重分词、反向用按词对齐的近似映射；2 + 2 + 2 = 6 | 标准完成 | 仅报告：联合离散 prompt 搜索的原型接口。 |
| [mPLUG-Owl3](https://arxiv.org/html/2408.04840v1) | 2024-08-12 | 将图像 patch 一律拼进文字流会消耗主干序列预算 → 少数层平行读取视觉，分开输入容量与抗干扰质量；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 Fusion](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#fusion在哪里让模态相遇)。 |
| [ProFuser](https://arxiv.org/html/2408.04998v1) | 2024-08-12 | teacher-forced 拟合排序不等自由生成排序 → 比较两种 teacher 选择并分段融合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理评价与训练流程共变，结论限作者对照。 |
| [Visual Token Complement](https://arxiv.org/html/2408.05019v1) | 2024-08-12 | 冻结原图文接口可能忽略无文字标签细节 → 用生成先验构造补充 visual tokens，并与增量相同 token 数作对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限重建代理和质量对照。 |
| [Depth Information Injection](https://arxiv.org/pdf/2408.05107v1) | 2024-08-12 | 真实深度不总可在线获得 → 训练使用深度，部署用 RGB 条件预测作为 policy 旁路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测传感器/任务，不把预测深度当事实。 |
| [Gemma Scope 技术稿 v1](https://arxiv.org/html/2408.05147v1) | 2024-08-12 | 重要修订：已有 07-31 资产及早代正文；arXiv v1 新增 base→IT 对照及同稀疏度的 transcoder 反侧，不重复评分。 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 稀疏字典](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从重构字典到读写接口)。 |
| [VITA v1](https://arxiv.org/html/2408.05211v1) | 2024-08-12 | 语音存在不等用户要发问 → VAD 后再区分查询状态，由双实例分开听与说；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 全双工状态路由已有论证；v1 无及时取消/不误触的实测。 |
| [HETHUB v2](https://arxiv.org/html/2405.16256v2) | 2024-08-12 | 重要修订：同质 GPU 等层切分不适用于给定混合配置；新增等分/不等分实测、计算与互连约束，不重复评分。 | 深入完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38 Stage Balance](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要)。 |

## 4. 证据与知识整合

### [Language-Contrastive Decoding](https://arxiv.org/html/2408.04664v1)

§3 Eq. (4)–(5)、§4–5 Tables 1–2、附录消融：同前缀分别取得有图与无图分布；无图分布越集中，其对比扣减越强。POPE 12 个模型/切片配置中 11 个 F1 升高，仍有反侧；它主要是单步二元读出。COCO 详细描述用 CHAIR 与 GPT-4V 评分，残余幻觉仍明显。能压制部分语言先验，不能还原视觉 encoder 未提供的事实；两路前向、温度和 judge 都有成本，性能与并发未披露。

### [LLM Stability](https://arxiv.org/html/2408.04667v1)

§3–4 Tables 1–3/Figs. 1–3：固定相同 prompt、few-shot 样例、temperature=0、top-p=1 和 seed，使用 OpenAI 兼容调用协议同设定重复五遍，college math 另有 20 次对照。原串全等 TARr 与抽取答案全等 TARa 都是同题重复一致率，不是正确率。手写 parser 针对观测答复，后端批调度、硬件与精度未披露；没有把差异归因于某 GPU 实现或判分规则，没有铺开一般概率分布结论。

### [CREST](https://arxiv.org/html/2408.04678v1)

§3.2–5.5/Figs. 4–9/Table 2：Postgres 内预存有限的短/常见 n-gram 对应树，对树的 mask 压缩；不是压缩 target KV。草稿仍由 target 验证，删除罕见长 key 可让搜索退到候选更好的短 key，但这是作者解释，非逐因子判定。1×L4/8 vCPU，Vicuna‑7B/MT-Bench 上限 1024 输出 token、CodeLlama‑7B/HumanEval 上限 512，分别查 ShareGPT/The Stack，默认树上限 64。在相近验收长度的两配对设置中盘占用约少 10.6–13.5 倍；固定盘占用时验收长度约高 16.5–17.1%。REST 对照按训练样本随机缩库，未用同种格式压缩；索引、树构造、淘汰和磁盘缓存有账，论文未得到可比的端到端加速。精度、并发与 SLO 未披露。

### [ToolSandbox](https://arxiv.org/html/2408.04682v1)

§2.2–2.3/Eq. (1)、§3–4 Tables 2–4、§7 与 App. A.6/D.2：把对话 bus 与可变的模拟数据库分别存为轨迹状态。必要事件的偏序只限制有依赖的里程碑，按相似度最佳匹配实际对话与状态；匹配禁止事件时整轨迹归零。工具使用效率另用轮数衡量，不等通过分。1032 个两位专家编写/复核的模拟任务中，多轮/多调用和信息不足的排序不等总体排行；不调用工具也可能因为任务能力弱而碰巧得到信息不足项分数，模拟用户自己也会误解或提前结束。Ch66 已明确终态不足、必须留中间 witness 和负向行为，并允许多条合法路径；控制副作用的权限和执行语义在 Ch78，不把离线评分器变成线上授权或安全声明。

### [Understanding the Performance and Estimating the Cost of LLM Fine-Tuning](https://arxiv.org/pdf/2408.04693v1)

§III–V/Figs. 3–4、8–10、13–15：在 A40 48GB 上分别对 Mixtral（QLoRA）与 BlackMamba（全参）比较 top-2 vs 全专家激活，跟踪 routed 核的 SM 和 DRAM 指标；Mixtral-CS 的 batch 1→2 与 1→8 吞吐约 1.9×、4.8×，局部饱和后不能按激活比例或 batch 线性外推。拟合用 A40、两档 A100、H100 做容量/吞吐校准，费用还取决于时价与实际序列长度；不是同精度下所有稀疏 kernel 的定律，也不是今天的云采购报价或多卡结论。

### [UniBench](https://arxiv.org/html/2408.04810v1)

§2.1–2.4、§3.1–3.3/Figs. 2–6、§5/App. E：59 个主要用图文对比训练的开放视觉语言模型、53 个零样本视觉任务；需要先分开“任务类型”与“能力分组”。固定家族的规模比较与跨家族回顾分别看，视觉识别通常随规模改善，关系/推理明显弱于该趋势；所测小模型 NegCLIP 在关系切片有反例，MNIST 也暴露提示—图像—标签的可读性局限。跨模型筛选不能给数据质量或特定损失唯一因果，零样本协议不覆盖经指令调优/长推理的 VLM；七项快测来自相关性，不能自动代替未见任务的完整回归。Ch66 已要求任务分项与独立运行复核，聚合均值不能作分布外验收。

### [FUSE](https://arxiv.org/html/2408.04816v1)

§3.2–3.3、§4–5/Tables 1–2/Appendix B：正向按文本使用目标 tokenizer，反向用对齐的词级 token 序列构造三阶表示和预计算线性变换，在来源 embedding 空间近似梯度；不是将一个跨 tokenizer 权重当作等价词表，也不是离散分词可微。GPT2-M、CLIP ViT-B/32 与独立情感模型的图像描述对照支持梯度携带有限任务信息；情感正确率弱于对照，优化器和目标不同会共变。不证任意语言、分词体系、预训练梯度或模型能力迁移。

### [mPLUG-Owl3](https://arxiv.org/html/2408.04840v1)

§2/Figs. 2–3、§4.4 Tables 8–10、§4.5/Fig. 4：文字流只保图占位符；少数层复用文字 Q 给平行视觉读路径，视觉 K/V 有独立投影，MI-RoPE 和 mask 保持交错位置与可见边。Qwen1.5‑7B 结构消融中直接拼接单图 GQA/TextVQA 略强；四层分支在多个多图指标更强，八层并不稳定更优。Distractor Resistance 给目标图索引，只要不同干扰/选项排列中有一次错就整题判错；50 图本模型为 43.09%，400 图跌到 28.58%，不是“能输入就能准确读”。图编码、视觉 K/V、交互层仍有费用，各模型可运行图数不同，不能拿受限比较认证生产吞吐。Ch23 Fusion 已把独立表示、读路径、mask 与文字自注意力预算分账，不再新增同义架构；此稿保存具体消融与量尺边界。

### [ProFuser](https://arxiv.org/html/2408.04998v1)

§3.2–3.3、§4–5/Fig. 3/Tables 1–2/Limitations：先用 source models 的自由生成结果和 reward proxy 选 teacher，再转向以 reference 为条件的 teacher-forced CE；不是仅更换参数合并权重。Vicuna/Llama-2/MPT 的三组本地融合中，阶段策略的报告均值 53.48，按长度划分者 52.75，奖励划分者 52.59。奖励模型、语言覆盖、课程顺序与 teacher 数据共变，附加生成和打分都要付费；不把较高分归成通用难度理论，更不是上线安全结果。

### [Visual Token Complement](https://arxiv.org/html/2408.05019v1)

§3.1–3.3、§4/Tables 1–3/Fig. 6：固定原视觉提示接口，从图像重建先验监督补充视觉 token，可多轮追加而不用再训练每轮。原模型增加同样数量 queries 的对照在所测 MME 变化小于 VTC，支持不是长度单独解释全部收益；仍要支付离线生成器/辅助模块和额外输入/推理。caption-irrelevant 是训练代理，不证明每一遗漏细节可逆；不同迭代数出现平台/反退，自动 VQA 指标不是像素真值。

### [Depth Information Injection](https://arxiv.org/pdf/2408.05107v1)

§III–V/Tables II–IV：训练可读实测深度，RGB-only 部署用 DCM 估计视觉深度，离散码本反馈给 policy；所测 LIBERO 对照与 Franka 小样本任务支持局部差额，码本使 Object 切片低于 DCM-only。预测读数不等增加传感器观测。记录训练/推理输入不同、现场专用相机与计算成本；不外推普遍 3D 精度、物理安全或其他任务成功率。

### [Gemma Scope 技术稿 v1](https://arxiv.org/html/2408.05147v1)

仅审相对[早版 20 页作者 PDF](https://web.archive.org/web/20240731171006id_/https://storage.googleapis.com/gemma-scope/gemma-scope-report.pdf)的增量。精确 v1 §4.5/Fig. 8、App. C.4/Figs. 19–23：在 Gemma 2 9B IT 的 1024 个生成轨迹上替换同位点 residual activations，base 字典对下一词 CE 的扰动接近 IT 专训字典，但 FVU 未同样接近；这不是 feature 身份或跨 checkpoint 通用读写接口。App. B/Fig. 11：Gemma 2 2B PT 上，匹配平均活跃项数后，以 MLP 输入预测输出的 transcoder 比重构 MLP 输出的 SAE 更伤 CE，反向于对 GPT-2 Small 的旧观察，模型结构、训练和实现均可能解释。Ch5 分开稀疏度、激活重构、下游扰动与因果干预；选择跨模型字典仍须复测，不改书。没有重计 07-31 权重开放、JumpReLU 或早版正文；网页换代实际可见日见 §5。

### [VITA v1](https://arxiv.org/html/2408.05211v1)

§3.3–3.4/Figs. 1–3、§4/Tables 3–4：VAD 只检测人声，模型状态 token 再判是否请求。监听和生成由两个 VITA 实例承担，识别新查询后旧生成停下，保留上下文并交换角色；这和把视觉/音频向量并到 Mixtral 的训练能力是两份证据。v1 给 ASR、语言、视觉分项与演示，不给可比较的误触发率、端到端停止时间或吞吐/并发，服务输出和音频播放提交没有由图证明。Ch23 [全双工](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#full-duplex-输入让-fusion-变成在线状态路由)已有检测、路由、取消和交付分责；此例仅报告实现选择。同日作者页称代码还待审核，不能把后发权重当作本日可核结果。

### [HETHUB v2](https://arxiv.org/html/2405.16256v2)

对读 [v1](https://arxiv.org/html/2405.16256v1) §3/§4：异构通信、预测器和并行规划原已存在；v2 §4.4.2–4.4.3/Figs. 7–8 增加不均匀 vs 均匀 PP 切分对照，并说明 AMD/异厂链路实测带宽限制。正文报告 128 AMD + 640 GPU-A 上的 LLaMA2‑70B 配置中 507.3→412.49 ms，约 18.69% 降幅；不要把它与摘要另述 140B 或 97.49% 理论 MFU 上界占比混作同一测量。匿名 GPU-A、真实互连及 tensor 同组约束限制可迁移性，不是训练收敛或纯异构额外收益证明。Ch38 已明确平衡前后向、显存和边界字节而不是平均层数；端到端对照保留为历史实例。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言：
- 外部保留：Gemma Scope 晚代 [GCS PDF](https://storage.googleapis.com/gemma-scope/gemma-scope-report.pdf)成立的是对象换代时间与不晚于 08-21 的归档可见性，不是独立早于 arXiv v1 的公众读取日。若取得当时明确的作者公告或 08-10～08-11 的晚代公开回放，仅重开对应日期事件；在此前不另计一次。
- 外部保留：Anthropic、Z.ai、Seed、ERNIE、MiniMax 缺当日可读机构研究目录或有可核内容的同期日志。现有入口、边界与可见限制见 §2 和发现记录；只在取得上述原件后重查受影响的 08-12 主题切片，不以这些来源的缺口证明当日无遗漏。
- 用户暂停的混元与不可拆分材料、指定 OpenReview 不属于可执行待办。AI for Science 保持暂缓。

## 6. 复核

复核者：`root`（非报告作者 `aug13`）。
结论：通过

核 14 个日源边界、具名触发、公告日、重要修订和 14 条候选的原件位置与处置，抽检机构产品稿、通用优化、应用及安全信号的具体排除理由。重取 ToolSandbox v1、mPLUG-Owl3 v1 与 Gemma Scope v1 的关键对照，按精确 HETHUB v2 PDF 核不同 PP 分法；把 07-31 资产、GCS 对象时间和 08-12 arXiv 公告分开。对照实际 Ch66/23/5/38 验证已有论点，无需 Books 改动。独立语义验收与 V3/空白检查分别通过；未复现实验。
