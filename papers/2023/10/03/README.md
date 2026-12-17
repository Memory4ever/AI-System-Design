# Daily Research — 2023-10-03

**规范：** V3
**窗口：** 2023-10-02 ～ 2023-10-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-12T11:21:53+08:00

## 1. 结论

本窗 8 个唯一材料家族，1 项深入审阅和 7 项标准审阅均已过独立证据、日期和 Books 复核。StreamingLLM 把**持续读入新 token**和**可读取全部过去**分开：保留起始少量 KV 及最近窗口能稳定受测流式模型，却不恢复逐出的旧证据。DRaFT 将**前向去噪步数**与**可微反馈反传步数**分开；GAIA-1 将**未来状态步进**与**像素输出帧率**分开，画面连贯不等于控制行为已通过验证。Ch22 补入早期纯文本因果对照并通过写后复核，其余 7 项的机制已有对应章节覆盖。同期榜单与机构档案未恢复的范围见 §5，不据此次验收声称无遗漏。

## 2. 来源覆盖

对应 UTC `[2023-10-01T16:00Z, 2023-10-02T16:00Z)`。实际查询分页、回放、日期组合和具名筛选见 [DISCOVERY](../_sources/daily-20231003/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 现 Research、News RSS 1,459 项按 UTC 切片；具名 DALL·E 3 system card 为 10-03，近左界历史回放尝试 | 受阻 | 现 RSS 本窗无条目，但同期 Research 完整目录未恢复 |
| SRC-ANTHROPIC | 现 Research/News、10-01 回放中的旧日期卡片；具名字典学习报告为 10-05 | 受阻 | 目标日同期技术发布目录未恢复 |
| SRC-GOOGLE-AI | DeepMind 和 Google Research 现入口、Blog 9/10 月邻接卡片；RT-X 官页 10-03；同日 ICCV 两项范围排除，Batch Calibration 博客 10-13 | 受阻 | 同期论文公开清单未恢复；不能由后续博客反推具名 arXiv 首公 |
| SRC-META-AI | FAIR 现目录和 10-04 回放；具名 Meta AI/Emu 09-27 原页 | 受阻 | 回放不提供覆盖 10-02 的带日期研究切片 |
| SRC-QWEN | 官方 Blog，初代 Qwen/Qwen-VL 本窗提交 HTML 切片空 | 受阻 | 该分支时间切片不代表完整同期研究和发布档案 |
| SRC-DEEPSEEK | 官方现站、11-07 DeepSeek Coder 近邻档；DeepSeek-Coder 当窗分支查询空 | 受阻 | 待同期目录或可核时间的制品，晚期仓不能代替 |
| SRC-MOONSHOT | Kimi Platform Blog 现入口，Kimi-k1.5 当窗分支切片空 | 受阻 | 后代仓不代表早期团队，当窗官方目录未恢复 |
| SRC-TENCENT-HUNYUAN | 按授权暂停，未访问来源或替代入口 | 受阻 | 仅授权恢复后重开，不代表零 |
| SRC-ZAI | 现官方 Research，ChatGLM2-6B / ChatGLM3 分支切片空；CogVLM 具名 10-03 UTC 提交 | 受阻 | 当窗有日期的完整早期公开目录未恢复 |
| SRC-BYTEDANCE-SEED | 2023 官方论文接口，美区升/降方向共 8 页；近邻 09-09/10-20 为所见完整页 | 受阻 | 现历史目录不代时点首发；最新位置缺失不遮目标切片，视觉 SEED-LLaMA 不是字节来源 |
| SRC-BAIDU-ERNIE | 现博客，PaddlePaddle/ERNIE `develop` 当窗分支切片空 | 受阻 | 同期技术发布目录未恢复 |
| SRC-XIAOMI-MIMO | 小米公司[官方时间线](https://www.mi.com/global/about/) 记 MiMo 2025 年推出 | 不适用 | 仅限 MiMo 这一注册来源 |
| SRC-MINIMAX | 英文、中文及 Agent 技术博客 3 个现入口、官网按 date/Abab/架构主题定点补检 | 受阻 | 无可用同期技术目录或具名原件 |
| SRC-ARXIV | 12 类主题补检；AR、PL、PF 已获 10-02 日标题原榜，OS 已读实际回放；DataCite 8 页 781 个唯一登记、37 个具名 v1 核题摘；OAI 当日 337 个现 metadata；另恢复 4 个同期 v1 单页和 1 个 8 月 v2 单页 | 受阻 | 个别身份有直接证据，不转授给全批；缺其余主题原榜、Cross/Replacement 分段及具名公开证据，见 §5 |
| SRC-OPENREVIEW | 定点读 ICLR 2024 官方日程；截稿与竞标不是当窗公开 | 未触发 | 尚无本窗成批论文公开原件；只查已有候选的具名早稿 |
| SRC-JAX | 官方 changelog，近邻 0.4.17 标 10-03 | 未触发 | 不把相邻日期 release 当本窗事件 |
| SRC-TENSORRT-LLM | NVIDIA 官发的公开版本日期为 10-19 | 未触发 | 仅核具名公开事件，不检查每周发布来源 |
| 表外：[MIT HAN Lab](https://github.com/mit-han-lab/streaming-llm) | 作者仓 09-29 固定占位、本窗核心代码、README 与第一条公开讨论，合并同家族 | 已检查 | Git committer 日期不作为上架时间或多计一个家族 |
| 表外：[ToRA 作者仓](https://github.com/microsoft/ToRA) | 窗内 public main PushEvent 及固定 SHA 的作者正文；前版 README 仅模板 | 已检查 | 作者稿与 arXiv 同家族；公开事件不独立确定 arXiv 首发时钟或权重可用性 |
| 表外：[CRAFT 作者仓](https://github.com/lifan-yuan/CRAFT) | 窗内 public main PushEvent 指向同论文 ID 的具体实现与说明；父 README 仅有题名 | 已检查 | 同名旧仓的早期头链接无法恢复，不把名字或建仓时刻当同内容的早稿 |
| 表外：[SEED / AILab-CVC](https://ailab-cvc.github.io/seed/seed_llama.html) | 专页把 10-02 条目明确为 arXiv 报告，该报告换算到北京时间 10-03；此前预告与后续权重、演示分别核对 | 已检查 | 只关闭具名条目；若有实际 10-02 的独立新事件快照再定点重开 |
| 表外：[Wayve](https://wayve.ai/press/wayve-releases-gaia-1-technical-report/) | 6 月同家族预告、10-02 arXiv 确版原件与 10-03 Wayve 新闻稿分别核时 | 已检查 | 只纳入同窗首次确版披露的实现差额，不重复计预告或窗外新闻稿 |
| 表外：[DataComp](https://www.datacomp.ai/dcclip/leaderboard.html) | 复查 8 个 track/scale 的官方 TSV；DFN 在 filtering 中/大/最大版的 `Created` 为 10-02，medium 原行链接同论文 ID | 受阻 | 该日期字段是提交记录，不证明同期公开时钟，Apple 制品创建记录也较晚 |
| 表外：[ICCV 2023](https://iccv2023.thecvf.com/main.conference.program-107.php) | 检查具名 Google 论文的会议关联；10-02 是工作坊安排，主会论文政策为会前公开 | 未触发 | 不由开幕日批量移入整届论文；具体同窗制品仍按自身日期 |

未做每周来源扫查；按需只处理明确出现的候选依赖与发布信号。机构源的档案缺口不用于断言没有其他触发信号。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Efficient Streaming Language Models with Attention Sinks](https://arxiv.org/html/2309.17453v1) | 2023-10-02 | 在不重训的 decoder 上保少量初始化 KV 与最近 KV，并压紧位置，建立固定容量流式分支；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 Passive Sink](../../../../books/part-02-model/22-long-context.md#context-anchor-从-passive-sink-演进为独立状态轨道)，本段独立写后复核通过 |
| [Training and inference of large language models using 8-bit floating point](https://arxiv.org/html/2309.17224v1) | 2023-10-02 | 同一 FP8 linear layer 的权重、激活、梯度分别定标，揭示单全局静态缩放在较大模型微调中变窄甚至对 seed 失稳；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 低精度训练](../../../../books/part-04-training-system/28-pretraining.md#原生低比特训练可以来自参数几何而不只是额外缩放补丁) 将 scale 粒度、tensor role、生命周期和数值 fallback 分开，2023 对照不改变这些设计选择 |
| [L2CEval: Evaluating Language-to-Code Generation Capabilities of Large Language Models](https://arxiv.org/html/2309.17446v1) | 2023-10-02 | 同一批代码生成模型增加校准与选择性分类，显示执行任务分与接纳决策的置信排序并不相同；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) 明确区分正确性、置信刻度和 risk–coverage 工作点 |
| [ToRA: A Tool-Integrated Reasoning Agent for Mathematical Problem Solving](https://arxiv.org/html/2309.17452v1) | 2023-10-02 | 教师轨迹之后，按学生实际失败前缀生成且验证可用续写，扩展工具监督的支持集；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 失败轨迹](../../../../books/part-04-training-system/29-sft.md#demonstration-可以由当前失败轨迹反向生成) 与[恢复监督](../../../../books/part-04-training-system/29-sft.md#恢复训练可看见失败历史但不模仿失败动作)已有数据生产与实际执行边界 |
| [CRAFT: Customizing LLMs by Creating and Retrieving from Specialized Toolsets](https://arxiv.org/html/2309.17428v1) | 2023-10-02 | 先将校验过的单题解泛化为可复用工具，再用问题、函数名和文档三个视角检索有限菜单；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 Tool Discovery 与选择](../../../../books/part-07-agent/78-tool-calling.md#tool-discovery-与选择)已区分离线工具制备、短名单、执行许可和结果验证 |
| [Directly Fine-Tuning Diffusion Models on Differentiable Rewards](https://arxiv.org/html/2309.17400v1) | 2023-10-02 | 终态可微奖励沿完整采样轨迹更新 LoRA；可以截短反传而不省去对应的前向去噪；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Denoising Trajectory](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-rl-的-credit-可以沿-denoising-trajectory-分配但-reward-仍须可验证) 已分开反传长度、部署采样及独立验收 |
| [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/html/2309.17080v1) | 2023-10-02 | 在六月预告之外具体披露低频动作条件图像 token 转移与高频视频扩散读出之间的接口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 表示转移与画面重建](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从重建-observation-到预测可推进的-representation) 已区分预测表示、解码和控制证据 |
| [Promptbreeder: Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/html/2309.16797v1) | 2023-10-02 | 冻结答题模型，仅按固定任务反馈共同选择任务提示和产生后续候选的改写提示；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74 候选生成与选择](../../../../books/part-07-agent/74-prompt.md#自动-prompt-优化还要区分设计信号与采样噪声)与[优化状态](../../../../books/part-07-agent/74-prompt.md#从固定-prompt-score-到-constraint-residual-feedback)已分开可变改写器、任务提示、选优反馈、独立验收与成本 |

## 4. 证据与知识整合

### [Efficient Streaming Language Models with Attention Sinks](https://arxiv.org/html/2309.17453v1)

作者仓在本窗已有[正文引用与摘要](https://raw.githubusercontent.com/mit-han-lab/streaming-llm/b1005844e17cf3b521e05a9fc2a853f034a3c1d7/README.md)，[首个公有 Issue](https://github.com/mit-han-lab/streaming-llm/issues/1) `10-02T06:15:34Z` 已具体讨论此机制；09-29 固定占位未给正文。[公开事件原件](../_sources/daily-20231003/PUBLIC_EVENTS.md)亦证作者仓同窗可见。该家族取本窗可核公开，不将 Git 时间或 DOI 注册时间当实际论文发号时刻；arXiv ID 月份告警保留在来源收据。

[§3.1 Table 1](https://arxiv.org/html/2309.17453v1#S3.T1) 把 1024 个最近 KV 与同总长度的“4 个起始 + 1020 个最近”比较，还用从序列初始就置入的换行符作为对照；PG19 第一本书的困惑度恢复不等于作者证明初始每个词对任务都有语义，也不是可把任意已算 KV 热替换。Table 2 显示不同模型一个起始 token 往往不够，四个只是受测常见配置。[§3.2](https://arxiv.org/html/2309.17453v1#S3.SS2) 按缓存槽把起始 KV 与新窗口拼成连续相对坐标；RoPE 路径保存旋转前的 K，按滚动槽重新施加位置，ALiBi 用连续偏置；这不是直接复用旧绝对坐标中已经旋转的 K，也不会找回中段原文。[§3.3 Table 3](https://arxiv.org/html/2309.17453v1#S3.T3) 的 160M 预训对照显示可学习 sink 与固定零 sink 并非同效果；与基座免重训路径分开。

[§4](https://arxiv.org/html/2309.17453v1#S4) 在拼接 PG19 上观察超长流困惑度，StreamEval 的答案固定在 20 行以前，不是远程召回试验。§4.5/Fig.10 的最高 `22.2×` 是单 A6000、HF Transformers、Llama-2 7B/13B、针对每步重算最近窗口的解码延迟比较；看同一图的窗口采样，不等价于 full KV 对照、端到端并发吞吐或 SLA。独立 precision 和并发/SLO 未披露或不适用该逐 token 基准，不做生产推断。

Ch22 已区分“语义 task prefix、被动 sink、可训练双轨 anchor、只进分母的 sink”，但受限视觉流分支与后训练保持 task prefix 的绝对位置方案不能解释早期**无需迁移原基座、且重映射已有相对位置**的故障修复。已在 [Passive Sink](../../../../books/part-02-model/22-long-context.md#context-anchor-从-passive-sink-演进为独立状态轨道) 小节起首加入同容量对照与紧凑相对位置：保起始加近期、重旋转有成本、旧证据不可恢复；只以 PPL/近邻问答限定证据。未改 Ch45。非作者 `Codex / root` 独立检查实际 Books 段落与前后关系，通过该项写后复核，不代整体日验收。

### [Training and inference of large language models using 8-bit floating point](https://arxiv.org/html/2309.17224v1)

arXiv 同期 [AR](https://web.archive.org/web/20231007142207id_/http://arxiv.org/list/cs.AR/recent#item19) / [PF](https://web.archive.org/web/20231007143022id_/http://arxiv.org/list/cs.PF/recent#item11) 两份 10-02 栏都列同一篇，跨类不增加事件。[§2–3](https://arxiv.org/html/2309.17224v1#S2) 把输入缩放位、matmul 与较高精度累加分开：AMAX 依线性层、microbatch、相关副本更新权重、激活和反传梯度的 scale；CSCALE 用同一固定 scaling bias，仍须 sweep。[§4.4 / Table 6](https://arxiv.org/html/2309.17224v1#S4.SS4) 的 GPT MNLI 微调比较中，以达到 FP16 参考准确率的 99.5% 为界，固定 bias 可用区间由 111M 的 `[-3, 2]` 缩至 13B 的 `[-1, 0]`，较大模型换 seed 在区间中也可能发散；§4.4 的 sweep 预算为小模型 3 epoch、6.7B/13B 1 epoch，不能按参数规模作孤立因果。Table 5 才是 AMAX 与 FP16 的多任务对照，§4.5 的 Table 6 交叉引用与表题不一致。Llama 2 7B–70B 的结果是测试时输出质量，不能当同规模从头 FP8 预训练证据；[App. H](https://arxiv.org/html/2309.17224v1#A8.SS2) 用软件支持 FP8 的 Graphcore IPU，未提供原生 FP8 GPU 吞吐证据。§3 指出内存往返可能抵消 FP8 matmul 收益，属于硬件条件判断，不保证任一部署的净收益。

Ch28 的低精度部分明确把 per-tensor scale 和高精度 master state 作为可沿用的旧保护，并在同小节分解前向、dW、dX 运算的操作数、升精度支路、scale lifecycle 与 amax 刷新费用。Ch49 已区分测试时固定校准与动态 reduction；训练论点仍归 Ch28。早期全局 bias 的区间和 seed 例证强化已有机制，但 MNLI 的配置不提供可转移的默认阈值或新的 scale 算法，不再另写书。

### [L2CEval: Evaluating Language-to-Code Generation Capabilities of Large Language Models](https://arxiv.org/html/2309.17446v1)

[PL 同期 Cross #16](https://web.archive.org/web/20231007143057id_/http://arxiv.org/list/cs.PL/recent#item16) 位于 `Mon, 2 Oct 2023`。确版 [§3](https://arxiv.org/html/2309.17446v1#S3) 与 [§5.6 / Fig.6](https://arxiv.org/html/2309.17446v1#S5.SS6)、[App. B.3](https://arxiv.org/html/2309.17446v1#A2.SS3) 同时评价 7 种常规语义解析、数学和 Python 任务的模型正确性、ECE 与 selective coverage–accuracy；受测模型组中正确率排名与校准不是同一排序。输入、输出判定、prompt 与模型混合影响排序；不是大模型必然不校准，也不签署生产执行安全。Ch66 已明确区分正确、置信刻度与按阈值部署时的风险覆盖工作点；本次只作历史验证，不重复编辑。

### [ToRA: A Tool-Integrated Reasoning Agent for Mathematical Problem Solving](https://arxiv.org/html/2309.17452v1)

[公开 PushEvent 与作者定稿件](../_sources/daily-20231003/PUBLIC_EVENTS.md) `10-01T16:32:05Z` 指向的固定 README 已可读同家族 PDF，北京是 10-02。核同正文 §§2.2/2.3、Table 3 和 arXiv v1 的[训练与消融](https://arxiv.org/html/2309.17452v1#S2.SS3)：先模仿自然语言推理与外部算术执行结果交错的轨迹；然后从学生已到达的前缀采样有效续写，或由验证后的替代续写修复失败前缀，保留有效动作与通过判分的结果，不把失败后缀原样当目标。Table 3 的 CodeLLaMA 7B 在 MATH 去掉 shaping 为 40.2，保留为 44.6；部分子域不一致，两者数据量/修复产物不同，因此不能把收益唯一归给前缀修复，也不支持不限任务、工具或计算预算的普遍优势。作者推理为贪心解码、2048 上限和最多 3 次工具执行，判分为数学答案，不是对中间解释真值或开放工具可靠性的确认。Ch29 已明确受失败条件的示教生成、可信反馈、可见失败而不监督失败动作；本次以前期小范围实验补证，不重复写该原则。

### [CRAFT: Customizing LLMs by Creating and Retrieving from Specialized Toolsets](https://arxiv.org/html/2309.17428v1)

[公开 PushEvent](../_sources/daily-20231003/PUBLIC_EVENTS.md) `10-02T11:34:34Z` 绑定[固定作者制品](https://github.com/lifan-yuan/CRAFT/tree/710893bac827e90c1714bf817e4273c4e643e42c)，包含同论文 ID 与已公开机制，父版本题名本身不计首发。确版[§2.1–2.2](https://arxiv.org/html/2309.17428v1#S2) 由已有答案的训练题产生解、抽象参数后**再**用原题检查和去重；新题按题语义、函数名、文档检索，合并一致候选；无支持时保留直接求解。§4/[Table 2](https://arxiv.org/html/2309.17428v1#S4.T2) 在 GPT-3.5-Turbo 与受测 VQA 上控制去抽象、去单一检索视角，均有不同程度损失，但弱化版本仍保留部分受测收益，不能把收益全部归抽象或说明该 catalog 可保证新题覆盖。验证原题、生成代码、候选检索和端到端运行各付成本；不将试验的函数正确性或检索命中当作真实权限或泛化验证。Ch78 的离线制备、短名单与实际执行检查已分别承载上述机制边界；具体三视角表与工具搭建配方只作日报的历史证据。

### [Directly Fine-Tuning Diffusion Models on Differentiable Rewards](https://arxiv.org/html/2309.17400v1)

[同期 arXiv v1 原件](https://web.archive.org/web/20231002040216id_/https://arxiv.org/abs/2309.17400) 和唯一首版公告下界都落北京 10-02。[§4 式 (2)、Fig.2](https://arxiv.org/html/2309.17400v1#S4) 在 SD 1.4 上固定基座、训练 LoRA，用终图可微奖励沿 DDIM 采样轨迹反传。DRaFT-K 仍运行完整前向，只允许梯度穿过最后 K 步；完整反传的梯度检查点也需额外重算。DRaFT-LV 在 K=1 时由同一终图重加噪来平均额外梯度贡献，增加评分和末段去噪计算，不是多条独立完整轨迹。

[§5.1–5.2](https://arxiv.org/html/2309.17400v1#S5) 在作者奖励与评估设置中观察到较短反传在一些设置仍取得较好的目标分，但也表明高代理奖励不保证独立质量，不能签发通用 K、偏好一致性或上线速度。Ch24 已区分完整与截断反传、梯度代理与部署采样，以及独立质量检查；这套末步估计与 LoRA 配置只保留为早期对照，不改写章节结论。

### [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/html/2309.17080v1)

[06-17 Wayve 预告](https://wayve.ai/thinking/introducing-gaia1/) 已公开视频/文本/动作条件的基本设计。此次只采用 [10-02 arXiv v1 原件](https://web.archive.org/web/20231002135221id_/https://arxiv.org/abs/2309.17080) 的具体实现增量，10-03 Wayve 新闻稿不另计。[§2.3–2.4](https://arxiv.org/html/2309.17080v1#S2) 将 25 Hz 训练视频降采样至 6.25 Hz 供世界模型训练；自回归预测的目标是图像 token，文本和动作等是条件；视频 diffusion decoder 消费预测 token，用插帧恢复原帧率。高帧率输出不等于以同等频率计算了独立的新动作后果。

[§7.2–7.3](https://arxiv.org/html/2309.17080v1#S7.SS2) 给出从共同历史出发改变条件的视觉样例，支持该接口能生成不同续写；不提供动作影响的因果识别、同条件闭环驾驶验收或实时性认证，[§9](https://arxiv.org/html/2309.17080v1#S9) 明示自回归生成不是实时。Ch25 已区分表示预测器、画面读出、可信状态与闭环验收；两段的具体帧率只属于该实验，不是可迁移的控制预算。

### [Promptbreeder: Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/html/2309.16797v1)

[同期 arXiv v1 原件](https://web.archive.org/web/20231002154728id_/https://arxiv.org/abs/2309.16797) 在北京当日右界之前捕获。[§3.2.3](https://arxiv.org/html/2309.16797v1#S3.SS2.SSS3) 把生成后续改写的文本也作为可变产物；[§4](https://arxiv.org/html/2309.16797v1#S4) 固定 LLM 权重，由当轮任务得分做成对选择。外层选择优化的是当前任务的候选生成与提示，不是模型权重、真值或发布规则。[Table 1](https://arxiv.org/html/2309.16797v1#S1.T1) 的持出结果与[附录 L](https://arxiv.org/html/2309.16797v1#A12) 的局部消融支持受测任务中的有限收益；同用 PaLM2-L 的对照不是等搜索次数或等调用费，不能把收益唯一归因于演化改写提示，更不能推出持续自我提升。Ch74 已讨论可随迭代更新的优化器提示、版本/验证/生成成本和独立验收；实验的种群与锦标赛规则不需另写书。

## 5. 缺口与下一步

下列为本窗终态保留项，不作为正面证据，不进入 Books，也不支撑无遗漏断言。仅在取得对应原件后定点重开。

- **外部保留：** [23 个具名身份](../_sources/daily-20231003/DISCOVERY.md#其余具名身份的档案定位)已经过具体 ID 的同期原件检索；两种精确地址返回无法解析的索引，抽验捕获服务限流，另一归档索引样本不可用。不能把事故响应、跨月的 DOI 簇或其它论文的同期捕获转作这些身份的公开证据。恢复到可取索引、同期原榜、作者的同内容带日期正文或独立原始归档时，只重开该材料。
- **外部保留：** arXiv 目标 `cs.New/Cross/Replacement` 原榜及部分主题的分页档案缺失。已实见同期 AR/PL/PF 分段和具名公开证据；以 [DISCOVERY](../_sources/daily-20231003/DISCOVERY.md#arxiv榜单与补检) 的近邻捕获、查询、官方日期与 37 个确版定位为停止点。未定日期的具名材料只在取得带 UTC/时区的原榜、同期公告邮件、同内容作者发布或可界定的公开事件时定点重开。尤其 [DFN](https://arxiv.org/abs/2309.17425v1) 的 [DataComp medium 记录](https://www.datacomp.ai/dcclip/data/filter_medium.tsv) 只有该提交的 `Created`，缺同期公开时钟；需同 ID 的同期原件或该榜记录当日已经可见的证据。缺口不作零命中、正面证据、Books 或无遗漏保证。
- **外部保留：** §2 未恢复的机构档案在取得本窗带日期的目录、公告或同正文发布记录时定点重开；混元只在解除暂停后重开。视觉 SEED-LLaMA 的报告已归北京时间 10-03；只在得到 10-02 的独立新增制品或公开记录时查该新事件。这些缺口不用于本窗正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：`h23_1003_final_review`（前 5 项和日期原件）；`Codex / root`（Ch22 写后、后 3 项与最新排除）
结论：通过

非作者 `h23_1003_final_review` 已复核 StreamingLLM、FP8、L2CEval、ToRA、CRAFT 的日期、证据和 Books 处置，通过这 5 项；独立实读另 4 个同期 v1 原件以及 8 月 ALERT v2 原件，解决相应日期停点。`Codex / root` 复核了 Ch22 实际落稿与上下文、DRaFT／GAIA-1／Promptbreeder 的方法和 Books 处置，以及 GPT-4V 局部定性证据、ALERT 旧 v2 的两项排除。来源合并检查对照每日表、实际触发、12 类主题筛选、分页停止条件及 23 个身份的窄补检；不把不能恢复的历史目录或月份异常队列签成完整覆盖，不让任何保留项支持正面结论或 Books。未复现实验，结构校验不代语义验收。
