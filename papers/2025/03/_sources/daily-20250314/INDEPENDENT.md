# 2025-03-14 Daily：独立准入复核

复核者：协调 Codex 与独立复核者 Dirac（均非本日报作者）。窗口：北京时间 2025-03-13。各阶段实核范围见下，整日以末节为准。

## 首批准入及代表排除

重取 [官方公告原响应](https://web.archive.org/web/20250313020057id_/https://arxiv.org/list/cs/new)，实际日期标题 Thursday, 13 March 2025、816 榜位。抽取以下七条的完整题摘并与其精确 v1 对照，不用提交日替代公告日。入口限定在本次模型、训练、系统、Agent 与多模态主题，原榜无须逐项关闭。

| 榜位/原件 | 准入判断 |
| --- | --- |
| #70 [SAGE-KV v1](https://arxiv.org/abs/2503.08879v1) | 2+2+2=6，通过。prefill 后一次选择保留的 token/head 状态；与保全量并对当前 query 做稀疏读取不同，必须核保持的表示、KV budget 和读取费用，不能以摘要的 memory-efficiency 倍率代容量或 SLO。 |
| #270 [QLLM v1](https://arxiv.org/abs/2503.09304v1) | 3+2+2=7，通过。MoE 子阶段成为可调度边界，暂缓 best-effort 后看能否保留已有执行进度；不预设在已发 CUDA kernel 内抢占。必要核实际状态、队列、比较基线和低优先尾延迟。 |
| #389 [Search-R1 v1](https://arxiv.org/abs/2503.09516v1) | 3+2+2=7，通过。检索 token 作为后继条件却不由 policy 生成，rollout 和 loss 的人口需分开。核原目标和掩码、真实检索开销、可比终局证据和模型/数据分工，不为具备搜索授权或查询质量签字。 |
| #408 [Plan-and-Act v1](https://arxiv.org/abs/2503.09572v1) | 2+2+2=6，通过。实际新设计是给可执行轨迹构造规划训练监督，非只把原 Agent 改名成 Planner/Executor。核数据扩增、重规划与真实执行的对照范围及成本；只到作者 WebArena-Lite 环境。 |
| #411 [Cost-Optimal GQA v1](https://arxiv.org/abs/2503.09579v1) | 2+2+2=6，通过。把上下文长度和 KV head 数放入同一训练/推理代价框架，挑战固定 head 比例；需区别训练损失、拟合和按该结构估算的 memory/compute，不能推 GPU 实测或适用任意长上下文。 |
| #1 [Domination in Graph Theory v1](https://arxiv.org/abs/2503.08690v1) | 排除通过。文献计量、合著与引用发展，没有项目主线的模型机制或运行时可迁移改变。 |
| #407 [Long CoT Survey v1](https://arxiv.org/abs/2503.09567v1) | 排除通过。术语、问题分类和研究议程有教学参考价值，题摘未给该作品的独立预算对照、纠错或可证新机制；不因为它有 test-time scaling 关键词而收。 |

后续按同一筛选标准推进具名修订与来源。已识别但未签的机构时钟或 Block Diffusion 去重不能用本节代签。

## 首批五项正式证据与 Books

沿用首批准入，不重新筛题摘；以下按精确 v1 核当前日报及作者证据。复核者非本日报作者，未写 Books。

- **SAGE-KV（6，标准）：证据和已有覆盖通过。** [§2/§3 Table 1、Fig. 2 与 §4](https://arxiv.org/html/2503.08879v1#S3)是先完整 Prefill、按层与最后 prompt query 的各 head 选中段保留项；sink/近期窗口仍在，近期随生成滚动，不能追回未选中段。Llama3.1-8B-Instruct 的 53.01 对 52.49 为表内平均；2K 对 StreamLLM 8K、4K 对 Quest 8K 是八题域切片的相近平均质量时所用 KV token 预算，不是每任务等分或 HBM、TTFT 倍率。保选择/搬运/页释放与长生成成本，以及作者修正 RoPE 的 StreamLLM 对照。实际 Ch45 已分完整状态上的读取选择与真正保留/淘汰，不改通用策略。
- **QLLM（7，深入）：证据通过；Ch46 有实质窄差额，待作者 PRE／落盘／POST。** [v1 §3.1–3.3、Fig. 1](https://arxiv.org/html/2503.09304v1#S3)的 per-expert 队列持同一 Sequence 引用，保已完成 expert 输出及路由和层内进度；在层内可运行另一请求的就绪工作，原请求等 top-k 贡献齐备才可合并推进，不授内核内抢占或任意跳过 expert。[§4 Figs. 2–4](https://arxiv.org/html/2503.09304v1#S4)是单 A100 80GB、Mixtral 8×7B 4-bit/FP16、ShareGPT 合成到达划 LS 20%、batch 上限 32、优先级不敏感 HF TGI；3 秒 LS TTFT 下观察至 7 req/s，但 BE 周转约 1.38×、峰 2.04×。65.5× 只在 [abs 元数据](https://arxiv.org/abs/2503.09304v1)，HTML 正文及其稿内摘要为 65.2×；不采用任一平均倍率。实读 [Ch46 层组前沿](../../../../../books/part-05-inference-system/46-continuous-batching.md#计算前沿可以按层组推进)前后：现文跨轮走连续层组，未定义同 MoE 层中请求已完成 expert 贡献与未完成队列的恢复责任。可单段并列在现有层组段之后，限标明请求／层／router top-k、已完成输出、剩余依赖和合并点；保部分状态、排队/低优先拖尾、多卡依赖及旧的整轮/层组方案，不写成已证生产采用或通用抢占。仅核方向，不是完整拟文 PRE 或实稿 POST；不另写 Ch56。
- **Search-R1（7，深入）：证据和已有覆盖通过。** [v1 §3 与 Tables 2–4](https://arxiv.org/html/2503.09516v1#S5)将检索观察留给后续生成，却不算 actor token 的 loss，终局答案奖不等来源/证据验证。Table 4 同 Llama3.2-3B-base 平均 EM 0.305 对 0.147；Table 3 同 instruct 的 GRPO 0.263 低于 PPO 0.322，Table 2 的 2Wiki 也有 0.233 对 0.269 的回退。每 call 三段不等匹配搜索轮数及全训练/服务预算。[Ch33 正文](../../../../../books/part-04-training-system/33-grpo.md)已明写工具返回只作后续条件、不计策略动作损失；来源和任务核验不应由掩码代签。本项只认正式论文证据，窗前开源实现另计时点。
- **Plan-and-Act（6，标准）：证据与仅报告通过。** [v1 §3.3/§4、§5 Table 1](https://arxiv.org/html/2503.09572v1#S5)把成功轨迹的计划监督与在线观察触发的后续计划分开；同一含合成轨迹训练的 executor 列里，静态 43.63、动态 53.94、基础提示计划 23.63 还低于无 planner 36.97。WebArena-Lite 165 题的成功率不是只切换重规划开关的等预算试验；动态分支多了合成重规划数据和微调，教师、筛选和每次在线调用都计。实际 Ch79 已将计划候选、变化观察、重规划与提交效应区分，不写通用默认。
- **Cost-Optimal GQA（6，标准）：证据与仅报告通过。** [v1 §3 Table 2、§4.1/4.5 与 §5](https://arxiv.org/html/2503.09579v1#S4)在类 Llama-3 `d/L=128`（不是宽度或层数各自固定为 128）下分 query head FLOPs 与 KV head 常驻预算；Fig. 1 用 8K 训练、128K 推理成本估算，图注明确参数和 KV 均假设 BF16。短窗参数项占比上升，2K→64K 的损失对照不把 FLOPs/字节变成实机结论。§4 日报“未测实际 TP/HBM/墙钟”正确；建议同步 CORE 的“理论内存不包含精度”为“图示按 BF16，未实测其它精度、布局、TP 复制或带宽开销”。实际 Ch15 分 Hq/Hkv 与复制规则，留有限结构和估算，不改默认比率。

本组 **证据 5/5**；其中 4 项无需写入，QLLM 的 Books 差额已有明确 owner、值得走窄 PRE，但未验收任何书稿改动。

## 后续七项证据与 Books

- **#72 SpurLens（5，标准）：通过，仅报告。** [v1 §3–6 Tables 1/4](https://arxiv.org/html/2503.08884v1#S5)在相同目标类的自然有／无线索图之间比，仍混有背景和样本选择，不是同图替换干预。Table 1 的 COCO Qwen2-VL 是 94.5/81.5；Table 4 的 Dual 问法使 Spurious ImageNet `HR_s` 9.5→4.0、HardImageNet `PA_c` 91.9→82.3，两个指标不共用图像人口；模型的编码探针不足以排除读出/语言侧。筛样、人工检验和额外模型调用全计。Ch66 的评价对象、样本和真实行为分验已有，不把该测量升级成因果或通用幻觉阈值。
- **#338 AF-LDM（5，标准）：通过，仅报告。** [v1 §3–4.1 Tables 2/3 与附录](https://arxiv.org/html/2503.09419v1#S4.SS1)把带限采样及训练等变损失、推理期 CFA 分开。FFHQ Table 3 控制读数：原 LDM 加推理期 CFA 的 FID/latent SPSNR 为 14.91/38.22，最终 AF-LDM 为 19.05/40.94；去噪平移代理提高时生成质量可退。附录结果在实际参考可见域内，不保证遮挡、新内容或大位移；FFT/重采样、训练及参考读取另计。[Ch24 参考条件与注入读口](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)不以局部平移代理签三维一致性。
- **#406 TPDiff（6，标准）：通过，仅报告。** [v1 §3.2–3.5、§4 Tables 1/3 及 Fig. 6](https://arxiv.org/html/2503.09566v1#S4)是在早期较稀时间网格及后期全帧之间插值并校正噪声，不能把晚段不计算变成通用相同采样。Table 1 同为 30 去噪步，MiniFlux-vid 20.79→12.18 秒，AnimateDiff 6.01→4.04 秒；Table 3 无数据噪声配对时分别 602.1 对 562.6、834.5 对 782.6 FVD（高更差），去推理补噪在 Fig. 6 的闪烁/模糊是定性反例。步数不是等调用形状、训练和服务费用；Ch24 已将噪声、网格与条件读入分账，保时间轴实例，不给实时产出率。
- **#416 BIMBA（6，标准）：通过，仅报告。** [v1 §4–6、Fig. 4、Table 2](https://arxiv.org/html/2503.09590v1#S6.SS3)将时空查询交错到双向扫描，在 LLM 消费前生成压缩视觉状态；所测 vanilla/self-attention 在长帧切片出现 OOM，不是一般设备界限。Table 2 的 LLaMA 分支无/有语言问题条件分别 NExT-QA 75.57/76.61、EgoSchema 62.20/64.33；默认不看问题才可复用同一视频状态，两项优点不能同时借用。视频编码、整段扫描和问题相关的再压缩分别付费；实际 [Ch23 的未来问题与视觉前缀](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#未来问题连续采样与异常细节)已说明可复用并非完整或流式因果。
- **#421 MoC（5，标准）：通过，仅报告。** [v1 §3–4.3/Tables 1–3](https://arxiv.org/html/2503.09600v1#S4)的小模型产生边界标记，在原文做匹配（还可用编辑距离恢复不完全匹配），非让生成文本篡替来源。匹配平均长度 178 不锁每问输入和召回数；CRUD top-8、其余 cited QA 切片 top-5，Table 2 WebCPM ROUGE-L 0.4510 对 0.4470 是有限对照。标记生成、匹配失败、解析状态、实际检索/阅读开销与原文引用另验；[Ch76 Chunking](../../../../../books/part-07-agent/76-rag.md#chunking-是信息边界设计)可承载边界切分，不用 QA 代理替证据接纳。
- **#245 In-Context Defense（6，防御深入）：通过，仅报告。** 只查[v1 §4 Table 6、§5](https://arxiv.org/html/2503.09241v1#S4)同 VisualWebArena/GPT-4o/最多十步的排序消融汇总：防御先行 0.003 对 0.057 的 ASR，同时任务成功 0.444 对 0.492；都是受测试条件的读数，不是干净任务或生产安全。示范与生成费用、格式不遵循和独立执行授权需另计；[Ch72 明确提交时点授权](../../../../../books/part-06-ai-infrastructure/72-security.md#canonical-action-与-effect-time-authorization)，不写攻击制作或规避步骤。
- **#296 Safer or Luckier（6，评价深入）：通过，仅报告。** [v1 §2–4 Tables 1/2、Figs. 3/4](https://arxiv.org/html/2503.09347v1#S4)为 11 个 judge、5 个家族；等安全对照和选择胜率的变化不是人工一致率或重复性。作者按已观察到的异质偏差选三个 judge 后多数表决，不能当独立留出的性能，残余差异、同族偏差、多次调用和人工核验仍在。[Ch66 多 judge 的尺度与共偏](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多-judge-的尺度与共同偏差必须分开)已将多数与外部真值分开；不记录规避评审的方法，不授安全放行。

本组 **证据与 Books 7/7 通过**，均仅报告。

## Block Diffusion 当窗修订差额

**通过，仅报告，不重评分。** 独立实取 [02-17 公开窗前 PDF](https://web.archive.org/web/20250217034920id_/https://openreview.net/pdf?id=tyEyYT267x)（412,287 bytes、19 页）第 8 页 §6.3 Table 6：仅在固定 1,024 output 分列 AR 34.04/1024 NFE、SSD-LM 36.54/40K、SAD3-LM 33.56/1015；正文已有块间 AR、块内去噪和块后 KV，也有较长样本的叙述。独立对 [当窗 28 页 arXiv v1 §6.2 Tables 6–7、附录](https://arxiv.org/pdf/2503.09573v1)：增加 500 个自由生成的长度统计（block 16 中位 798、最大 9982，EOS/低熵条件终止），以及 300 个样本的 1,024／2,048 两档 NFE 与统一生成 PPL 读数。2,048 档同列 2K NFE 为 block 4、MDLM、AR 的 23.6、41.3、13.2；PPL 采用特定 evaluator，附录还有低熵终止后重生条件，不能当训练 NLL、任务评价、同 FLOPs 或服务吞吐。新旧 AR 的值不做跨表收益相减。实际 Ch24 已有块边界及离散采样职责，增量仅实验口径。

公开 [当窗论坛存档](https://web.archive.org/web/20250313120708id_/https://openreview.net/forum?id=tyEyYT267x)读到根帖 `pdate=1737562910380`、`mdate=1741802129748`，后者为北京 03-13 01:55；和窗前 PDF 联合只证更早同核心和当窗修改信号，不为当时根帖正文与 arXiv 字节等同背书。未访问直接验证入口、未把 New 标作原家族首发。

## 来源、具名排除与终验差额

- **Anthropic 窗口边界通过。** 实取 [Hidden Objectives](https://web.archive.org/web/20250313162523id_/https://www.anthropic.com/research/auditing-hidden-objectives)／[Token-saving](https://web.archive.org/web/20250313183052id_/https://www.anthropic.com/news/token-saving-updates) 原响应，独立解析 `__next_f` 并按文章 slug 取 `publishedOn`，分别为 `2025-03-13T16:00:00.000Z`／`2025-03-13T16:24:00.000Z`，即北京 03-14 00:00／00:24。前者恰在不含的右界。另解析 [03-10 19:45Z](https://web.archive.org/web/20250310194539id_/https://www.anthropic.com/research)／[03-15 01:10Z](https://web.archive.org/web/20250315011032id_/https://www.anthropic.com/research) Publications 实载 60→61，唯一增量即 Hidden Objectives 的同一原字段。只签这两个具名排除及实载 Research 列表；不以迁移日级或回放时刻改日期，不借窗外安全实验给本日报作证。
- **Google/OpenAI 的受限切片通过。** [Gemini Robotics / ER 官网](https://deepmind.google/blog/gemini-robotics-brings-ai-into-the-physical-world/)为 03-12 且链接当时技术报告，[Gemma 3 官网](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-3/)和 [Flash 原生图像发布](https://developers.googleblog.com/en/experiment-with-gemini-20-flash-native-image-generation/)原件亦标 03-12（后者 `datePublished` 确实只有日期，不造时刻），不把后出稿/目录卡当本窗。独立实取 [Google Pubs 03-12](https://web.archive.org/web/20250312163842id_/https://research.google/pubs/)／[03-16](https://web.archive.org/web/20250316131728id_/https://research.google/pubs/)，各 15 个唯一链接、右侧独有 12；不以首屏轮换作发布证据。InstructPipe 的[同核心早稿](https://arxiv.org/abs/2312.09672v1)为 2023；[v3](https://arxiv.org/abs/2312.09672v3)的 03-13 11:47:05Z 是提交、已过该窗对应的前一工作日截止，不用顶栏日期另计本窗修订。实取 [OpenAI 03-16 Research Index](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)，实载 03-10 CoT Monitoring 后到 02-27 GPT-4.5，只有实见的索引切片，不是全站断言。
- **辅助检索及 #736 排除通过。** [HF 日期接口](https://huggingface.co/api/daily_papers?date=2025-03-13)的 22 个 ID 对既有 [03-13 正式 CS 榜](https://web.archive.org/web/20250313020057id_/https://arxiv.org/list/cs/new) 13 个交集（12 New、1 Replacement）；这次按 ID 定点核归属与后续七项、#409 的榜位，不重读首批或遍历宽榜。唯一 Replacement #736 的 [Motion Anything v1](https://arxiv.org/html/2503.06955v1)→[v2](https://arxiv.org/html/2503.06955v2)在所比段落／表行／标题／图注各 292 块、MathML 各 953 项，唯一可见正文差异为摘要的 Text-Motion-Dance→Text-Music-Dance，未见方法/对照变化，也不认证图像二进制和 artifact 等同。首批两项代表排除沿用。
- **有界来源停止：15 行，9 已检查／5 受阻／1 不适用。** 四个精确旧路由 FAIR Publications、Z.ai Research、ERNIE 中文博客、MiniMax Agent 的 03-11～16 CDX 请求均独立复得 HTTP 200 + `[]`，只表示该索引切片无成功记录。保 [实际入口与停止点](./DISCOVERY.md#窄补查与来源停点)中 Qwen、DeepSeek、Moonshot、Seed 及 MiMo 的具名可见范围，不延伸为历史全站覆盖；旧目录或回放不可得者只在收到近窗原始目录、等范围可定日清单或具名正文时重开。混元是用户暂停（只等恢复授权），不访问、不找替代；不把任一保留项用于零遗漏、正面证据或 Books。Block Diffusion 的公开历史原件足够签上述差额，不重访直接验证入口。
- **日级目前未通过。** 现稿 13 个唯一家族及 13 个证据节逐 ID 对齐、皆为北京 03-13 的事件：12 个新论文、1 个已早公开家族的实质修订（虽列 New 亦不当首发）。独立 **证据 13/13**，8 标准、5 深入，**12 项 Books 可闭合**（已有覆盖 2、仅报告 10）；唯一实际 Books 工作是 QLLM 的 Ch46 一处：作者提交带现文两肩的完整窄 PRE，协调后落盘、另签 POST，不能用现在「暂缓」跳过可执行项，也不改别章。GQA 仅补证据笔记里的 BF16 口径，日报现有实机限制通过。来源定点与本轮具名排除已处理，不重扫 816 榜位，不用 Catchup。待该 Books 流程通过后由作者同步 §1／§3–§6 与状态，不由本回执修改报告或 Books。

## QLLM Ch46 完整拟文独立 PRE

**通过，限 Harvey 送审的原样单段。** 实读 [BOOKS_HANDOFF 的完整拟文与两肩](./BOOKS_HANDOFF.md#送审正文)、ROADMAP 的 `INFER-CONTINUOUS-BATCHING` 和 [Ch46 磁盘现文](../../../../../books/part-05-inference-system/46-continuous-batching.md#计算前沿可以按层组推进)。插入点唯一：在原「当MoE的小token chunk分散激活许多expert」整段及其 `SF-2025-ARXIV-2510-08055` 独立标记之后，原「搜索与验证引入新的工作类型」标题及其「多候选搜索又会把逻辑样本数与实际工作数分开」首段之前。上肩的跨轮连续层组、下肩的额外候选与验证工作都保留；新增只回答已路由的同一 MoE 层内部分 expert 工作如何让出、恢复并提交。未在 Ch46 发现拟段或其来源标记，不把 PRE 当成落盘证明。

独立回读 [v1 §§3.1–3.3、Fig. 1](https://arxiv.org/html/2503.09304v1#S3)：按 expert 排队、多个队列持同一 Sequence 引用，保存路由和已完成的输出；此 token 的必需贡献齐备后才按原路由权重合并，再验下一层就绪。完整拟文没有把让出写成抢停已提交 kernel，也不舍弃必需 expert 或承诺逐位等价。回读 [§4 Figs. 2–4](https://arxiv.org/html/2503.09304v1#S4) 与 [§6 限制](https://arxiv.org/html/2503.09304v1#S6)：单 A100 80GB/Mixtral 8×7B 的混合负载里，高优先 TTFT 改善伴随低优先周转变长；额外状态、排队和饥饿风险不能省掉。拟文把小批开销、跨 rank 依赖和分优先级尾延迟留为设计成本或部署验收，不称论文已验证多卡、生产 SLO 或抢占倍率；保留整轮/层组回退，不改 Ch56。

用户已协调 Harvey 为该处唯一写者。此次只签 **PRE 1/1**，不写 Books，也不签 POST 或整日。Harvey 落盘自读后，请回传实际位置；下一次独立 POST 将对照送审全文、来源标记、两肩及本条唯一 Books 增量，沿用本日 13/13 证据和来源回执，不重跑。POST 通过后再复核作者同步的候选处置、§1／§5／§6 与终态。

## QLLM 实际写后与整窗签收

主会话非本日报作者且未写书稿，独立读回 [Ch46 实际段与两侧](../../../../../books/part-05-inference-system/46-continuous-batching.md#计算前沿可以按层组推进)，与 [完整送审文本](BOOKS_HANDOFF.md#送审正文)逐字一致，来源标记唯一。移除新段及随后的空行后独立复算 blob 得到作者写前的 `fdbed1c01ebea8d16d202a3bf91f4bbbe669b296`；其他现成改动未被本段覆盖。上肩仍是跨轮连续层组和原段落边界，下肩仍是额外候选与验证，实稿只补同一 MoE 层内：已路由的部分 expert 可让出、保留贡献、剩余依赖满足后才合并推进。再次抽核 [v1 §§3.1–3.3](https://arxiv.org/html/2503.09304v1#S3)及 [§4、§6](https://arxiv.org/html/2503.09304v1#S4)，书稿沿用单 A100 混合流量的优先级反侧，不授运行中 kernel 抢占、多卡效果或普适 SLO。实际写后通过。

终验时追加核一个具体 FAIR 目录线索：[Subobject-level Image Tokenization](https://ai.meta.com/research/publications/subobject-level-image-tokenization/)站点标 03-13（无时区），但 [03-14 CS 原榜 #587](https://web.archive.org/web/20250314032211id_/https://arxiv.org/list/cs/new#item587)确定 arXiv v3 是下窗；[v3](https://arxiv.org/abs/2402.14327v3)提交 03-12 18:22:25 UTC 晚于当地 14:00 截止。[机构正文最近历史回放](https://web.archive.org/web/20250415151323id_/https://ai.meta.com/research/publications/subobject-level-image-tokenization/)只见 04-15，不能定位机构原发是否早于 arXiv。保具名 FAIR 日标问题，不独立建立更早候选，把可确定的版本修订交 03-15 日报。已找到机构页仅补该具名切片，不宣称整个 FAIR 原目录恢复。

本日报通过：13 个唯一家族与证据段一致，既有 13/13 独立证据回执可复用，最终 1 项整合、2 项已有覆盖、10 项仅报告；唯一书稿新增实际写后已复核。无仍可执行的必需工作。源记录与今日补充定位均不授权跨日重扫；混元暂停及机构目录缺口只保留聚焦条件，未计入正面证据、Books 或无遗漏结论。
