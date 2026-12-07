# arXiv — 推理系统、Agent/RAG、多模态（2026-11-21 Daily）

目标事件窗：2026-11-20 北京时间。2026-11-21 14:03–14:15 +08 查入口、日期和三批准入项的必要证据；本记录不包括模型/训练作者切片。共用精确 arXiv ID 去重；未逐项审阅宽列表。三批各 6 个 P 和首批 2 个排除已获 root 独立准入校准；以下证据是作者侧标准审阅，不冒充后续独立证据/Books 复核。

## 来源、停止点与日期口径

- Atom 只用于发现，提交检索条件为 `submittedDate:[202611181900 TO 202611191900]`。一开始单查 `cat:cs.DC AND submittedDate:[202611181900 TO 202611191900]` 得 429；缩到主题后，按记录的三个精确查询获得实际 HTTP 200。各 `start=0,max_results=100, sortBy=submittedDate,sortOrder=descending`，总量等于返回条数，首屏即止：[系统（14）](https://export.arxiv.org/api/query?search_query=(cat%3Acs.DC%20OR%20cat%3Acs.AR%20OR%20cat%3Acs.PL%20OR%20cat%3Acs.OS%20OR%20cat%3Acs.PF)%20AND%20(ti%3A%22LLM%22%20OR%20ti%3A%22KV%20cache%22%20OR%20ti%3A%22inference%20serving%22%20OR%20ti%3A%22GPU%20scheduling%22%20OR%20ti%3A%22inference%20accelerator%22%20OR%20ti%3A%22agent%20runtime%22)%20AND%20submittedDate%3A%5B202611181900%20TO%20202611191900%5D&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending)、[Agent/RAG（3）](https://export.arxiv.org/api/query?search_query=(cat%3Acs.AI%20OR%20cat%3Acs.IR%20OR%20cat%3Acs.MA%20OR%20cat%3Acs.CL)%20AND%20(ti%3A%22agent%20memory%22%20OR%20ti%3A%22agentic%20workflow%22%20OR%20ti%3A%22large%20language%20model%20agents%22%20OR%20ti%3A%22tool%20calling%22%20OR%20ti%3A%22retrieval%20augmented%20generation%22%20OR%20ti%3A%22agent%20evaluation%22%20OR%20ti%3A%22context%20compaction%22)%20AND%20submittedDate%3A%5B202611181900%20TO%20202611191900%5D&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending)、[多模态/World/VLA（35）](https://export.arxiv.org/api/query?search_query=(cat%3Acs.CV%20OR%20cat%3Acs.RO)%20AND%20(ti%3A%22world%20model%22%20OR%20ti%3A%22world%20models%22%20OR%20ti%3A%22video%20diffusion%22%20OR%20ti%3A%22video%20generation%22%20OR%20ti%3A%22vision-language-action%22%20OR%20ti%3A%22VLA%22)%20AND%20submittedDate%3A%5B202611181900%20TO%20202611191900%5D&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending)。组内组间按 ID 去重：52 次 Atom 命中、52 个精确 ID；这不是候选计数或公开日计数。
- 有界标题补检：在 arXiv 官方 `/list/<cat>/pastweek?skip=0&show=2000` 的 `Fri, 20 Nov 2026` 小节从标题到该段末，下一日期不处理。[DC](https://arxiv.org/list/cs.DC/pastweek?skip=0&show=2000) 18、[AR](https://arxiv.org/list/cs.AR/pastweek?skip=0&show=2000) 31、[PL](https://arxiv.org/list/cs.PL/pastweek?skip=0&show=2000) 8、[OS](https://arxiv.org/list/cs.OS/pastweek?skip=0&show=2000) 1、[PF](https://arxiv.org/list/cs.PF/pastweek?skip=0&show=2000) 2、[AI](https://arxiv.org/list/cs.AI/pastweek?skip=0&show=2000) 252、[IR](https://arxiv.org/list/cs.IR/pastweek?skip=0&show=2000) 21、[MA](https://arxiv.org/list/cs.MA/pastweek?skip=0&show=2000) 13、[CV](https://arxiv.org/list/cs.CV/pastweek?skip=0&show=2000) 213、[RO](https://arxiv.org/list/cs.RO/pastweek?skip=0&show=2000) 92、[CL](https://arxiv.org/list/cs.CL/pastweek?skip=0&show=2000) 96、[LG](https://arxiv.org/list/cs.LG/pastweek?skip=0&show=2000) 213；这些均为原站各类整段的显示数（含重复及非首次项）。系统侧看 serving/GPU/KV/调度、推测/解码与编译适配，Agent 侧看记忆、工具路由、运行、检索与评价，视觉机器人侧看跨模态表示/生成、时序状态、动作条件预测、闭环策略与控制；只打开有语义相关性的题摘。补到 TideCache、Held While Waiting、ScaleWorld、Berth、CompAct、GrepMem 等具体材料，未把标题段做全文队列。
- 公开日：按 [arXiv 发号/公告日程与 2026 节假日](https://info.arxiv.org/help/availability.html)，Wed 2026-11-18 14:00 EST 至 Thu 11-19 14:00 EST 的普通批次最早 Thu 20:00 EST＝Fri 11-20 09:00 +08＝11-20 01:00Z；11-19 无假日。以下逐条核对官方 v1 摘要历史、确切 DataCite DOI、唯一 `Submitted/v1`（值一致）、`arxiv.content`、`findable`、`version=1`、`registered`。登记上界与最早界同一北京时间自然日，结论只限 arXiv 公告日；`created`、提交时刻、搜索/收录日均未冒作正式公开日。未见原件具体早稿、撤稿或纠错信号。

| v1 | Submitted v1 (UTC) | registered 上界（UTC） | 题摘 P / owner |
| --- | --- | --- | --- |
| [26619](https://arxiv.org/abs/2611.26619v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26619) | 2026-11-19T18:58:31Z | 2026-11-20T05:46:53.000Z | 2+2+2=6，INFER-KV-CACHE：固定虚拟布局下重配物理池，按历史 prefix/生成态选择性分层流动。 |
| [25112](https://arxiv.org/abs/2611.25112v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25112) | 2026-11-18T19:50:23Z | 2026-11-20T05:08:48.000Z | 2+2+2=6，INFER-KV-CACHE：依据工具完成预计时点预取 SSD→DRAM，而非提前占 GPU。 |
| [26480](https://arxiv.org/abs/2611.26480v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26480) | 2026-11-19T17:40:09Z | 2026-11-20T05:43:25.000Z | 2+2+2=6，AGENT-PLATFORM：CPU 空闲不等于隔离环境配额释放，阶段计量与关闭生命周期需分开。 |
| [26427](https://arxiv.org/abs/2611.26427v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26427) | 2026-11-19T17:05:55Z | 2026-11-20T05:42:01.000Z | 2+2+2=6，AGENT-MEMORY：先压检索单位数，再用事实恢复检查压每单位上下文。 |
| [26615](https://arxiv.org/abs/2611.26615v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26615) | 2026-11-19T18:58:04Z | 2026-11-20T05:46:47.000Z | 2+2+2=6，MULTIMODAL-WORLD-MODELS：低清长因果预测和高清短细化共享骨干但分状态/蒸馏策略。 |
| [26617](https://arxiv.org/abs/2611.26617v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26617) | 2026-11-19T18:58:14Z | 2026-11-20T05:46:50.000Z | 2+1+2=5，MULTIMODAL-WORLD-MODELS：同视频生成先验初始化正/逆动力学，再用信息约束瓶颈学习潜变量动作。 |

## 首批标准证据（日期均 2026-11-20）

### [TideCache — 2611.26619v1](https://arxiv.org/html/2611.26619v1)

§4.1–4.3、§5 图9–13、表3。固定虚拟地址给每层的 global KV/window KV/recurrent state，等待在用行退役后按 epoch 跨池重映射物理页；不搬 live rows。选中的历史 prefix 用两份物理 slot 周转各全局层，H2D 与 bounded-state/attention 重叠，新生成 KV 依旧常驻，调度在 HBM 争用时才让请求走流动模式。七个 GB300/GH200 模型×平台配置用 ShareGPT 短请求的 open-loop 与 Claude Code 长 Agent turns 的 closed-loop 混合，短请求平均约 896–1152 输入/703 输出，Agent 40K–110K 上下文、8–28 turns；对最优实测固定配比分区的 SGLang+HiCache，每配置只取一个 memory pressure 点，观察到较多 Agent turns 和更低中位延迟，但不能当生产 SLA。隔离例 GPT-OSS-120B/GH200、BF16 global KV、8K 输入下，同批单步可稍慢但最大稳态 batch 提高；若全部会话走流式，估算的传输时间超过测得的 decode step，可见系统需要 H2D 和逐层 deadline 可覆盖、限制 streamed 请求类/数量。非 superchip 链路和无历史 prefix 的任务不推广。只报告这一具体实现与受控 workload，非生产复现。

### [TripleKV — 2611.25112v1](https://arxiv.org/html/2611.25112v1)

§5.1–5.4、§6.1 表3–4、§6.2–6.4 图15/19/23。接续 inference 的 prefix 已知、下一次消费时间未知；harness 用 tool/参数、历史和 live cue 推断结束点，从 SSD L3 精时搬到主机 L2，优先保证需求读，避免 GPU 预留；L1 仍有的块不上来，若被驱逐，watch-list 才补到受保护 L2。vLLM v0.24、单 H100 NVL 94GB、BF16 Qwen3-30B-A3B、64GiB 主机 KV、64-token offload block；从四类 Agent 的真实 50-task trace 重放统一输入输出与工具耗时，在作者测试曲线和 64GiB 条件下，相对扩成三层的 vLLM 改善了 P95 TTFT，接近由录制数据直接给定 tool 时点的对照。较长输入且工具间隙短的 BC+ 改善较小；GAIA/BC+ 20 并发时 DRAM 已满，原本需从 GPU 下层读取的数据命中 DRAM 的比例下滑，块会二次读 SSD。保留作者基线实现依赖、无通用 P95 保证；和 TideCache 的一轮 decode 中 host→GPU 分层流水不同，此处跨 tool gap SSD→host 以移出下轮关键路径。报告用，不声称跑过 artifact。

### [Held While Waiting — 2611.26480v1](https://arxiv.org/html/2611.26480v1)

§3 表1、§5 表4、§6、§7、§9。测量保留 model SDK 的序列化/鉴权/反序列化、仅移除 socket，再以部署 τ2-bench 384 sessions/3,549 warm steps 反观 Bedrock AgentCore/LangGraph 与 Strands。作者用线上 overhead 加序列化估计夹住 CPU，不是部署 CPU 的直接精确值；部署的模型等待中位 2.74s/2.59s，与 CPU 约 4.5–38.9ms 分开计。按作者公式，在这种 workload 下千个并发会话约占 1.6–15 个 busy cores 却需近千隔离环境；会话完成后要显式关闭，否则继续按约定 idle timeout 保留（作者设定 15min，勿写成所有平台配置）。§7 的会话复用减少环境且尾部排队较少，是依赖这类负载和等待占比的 trace 驱动离散事件**模拟**，不是线上已部署的多租隔离实验；工具状态隔离、burst、不同任务与冷启动未据此保证。只报告负载计量与显式会话生命周期，不提供执行或隔离绕过方案。

### [MemFolder — 2611.26427v1](https://arxiv.org/html/2611.26427v1)

§3.2–3.4、§4 表1–7、图3。先 canonical entity、anchor 补充覆盖和非分支时序链聚记录，LLM 合并；第二阶段用同组事实清单、压缩和仅依赖压缩文本的问答核验，失败再编码。两个阶段分别折叠检索单位数和单单位 tokens，不等于证明总端到端资源下降。Mem0、MemOS、M3-Agent 用各原始同 store；两 A100 80GB，合并 gpt-4o-mini，三运行均值。在 50% 记录缩减，Mem0 三文本集平均保留 99.0%，MemForest 97.1%；MemOS 同口径只保留 91.0%，不能推成普遍无损。Table7 条件为固定 50% record reduction，移除 verifier 虽略省 token 却损失 1.9/1.4 pp（LoCoMo/LongMemEval）；不是根据用户负载的线上健全性保证。合并与验证新增模型调用，报告以存储/检索单位、上下文长度和可测准确率上的局部取舍为准，不由 GPU 型号/词数推端到端 P95、吞吐或 SLO，线上这些字段未披露。

### [ScaleWorld — 2611.26615v1](https://arxiv.org/html/2611.26615v1)

§3.1–3.3、§4.1–4.3 表5–8、附录 E。当前低清 chunk 的已提交历史给 WM 长窗口，Ref 以当前 LR 条件和短窗口的当前生成 forward 所得 noisy KV 细化，噪声历史和高清回写不进入 WM；分开优化效果专长再按各自采样/历史策略蒸馏合并同一个因果骨干。固定 LR 输入、其余同配置时，去每块用于生成 clean HR 历史的额外前向，16-frame chunk 的 refiner generator 节省的时间不能当作全链路（含 VAE）的同倍率收益，且 motion-compensated L1 残差略升。四 GPU、BF16、batch=1，同一 checkpoint 的一份与两份部署，仅一份权重但 KV 分流保留；不是总显存减半。论文明示 camera-controlled visual prediction 非显式物理模拟，refiner 可添加低清动力学未支持的细节，不超出测试控制/域/时域，也不从视觉质量推 robot 闭环。

### [O²LaF — 2611.26617v1](https://arxiv.org/html/2611.26617v1)

§3.2–3.5、§4 表1–3、§5 表4、附录 D。Wan2.2-TI2V-5B 分别初始化 IDM/FDM 并各 LoRA，逆动力学单次前向带 action query，正动力学因果预测接受 32d latent action；控制两边噪声/可见内容以抑制用目标外观替代动作。MiraData→MIND 用四轴联合 exact-match 线性 probe；EgoDex 人类示范→GR-1 人形示范用双腕 EEF 线性 probe R²，均非自主真实机器人执行；cross-embodiment 用视频 cycle reconstruction，不是闭环控制。表4 V-JEPA2 probe 更强却带显著源外观泄漏，而共享生成 prior 的 Wan 更好保留目标外观；这是本配置 probe 与实际生成迁移非等价的反证，不证明所有生成先验更优。潜动作可解释性与跨操作组合性仍未解决；报告仅采用局部泛化证据，不作实时性、物理或安全保证。

## 代表性排除和安全边界

- [Thinflow 26526v1](https://arxiv.org/abs/2611.26526v1)：完整题摘说明普通 HPC 可复现 Bash 工作目录及矩阵乘扩展性案例；没有模型训练/服务条件或评价机制的具体增量。独核支持排除；不再专门核公开时间。
- [PlayCraft 26624v1](https://arxiv.org/abs/2611.26624v1)：完整题摘说明使用已有玩家/创作者智能体步骤感知、记录、修改游戏，评价目标是游戏 mastery 成长曲线，未提可独立采用的 Agent 执行或可靠性机制。独核支持排除；不再专门核公开时间。
- [ToolPulse 25470](https://arxiv.org/abs/2611.25470)：题名指向工具 Agent 侧信道侦听，不打开攻击原文/代码/实验细节、不复现、不提供攻击证据。仅在覆盖中保留不采技术细节的安全限制；不能由此证明防御有效。
- [SteerTrace 25719](https://arxiv.org/abs/2611.25719)：题名指向世界动作模型的定向攻击，不开启攻击证据/复现；不给物理执行或安全保证。细域如农业世界模型 [26145](https://arxiv.org/abs/2611.26145) 属项目暂缓领域，未审领域实验；普通类目标题不据此称全量覆盖。

## 第二批日期与标准证据（均 2026-11-20）

| v1 | Submitted v1 (UTC) | registered 上界（UTC） | 题摘 P / owner |
| --- | --- | --- | --- |
| [26435](https://arxiv.org/abs/2611.26435v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26435) | 2026-11-19T17:09:37Z | 2026-11-20T05:42:14.000Z | 2+2+2=6，INFER-SCHEDULING：以同引擎队头阻塞的可预计空档压语义 tail，另队列避免争抢。 |
| [25091](https://arxiv.org/abs/2611.25091v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25091) | 2026-11-18T19:29:56Z | 2026-11-20T05:08:16.000Z | 2+2+2=6，PLATFORM-GPU-SCHEDULER：不修改驱动或 kernel，控制低优设备队列与按 deadline 分类的 slack。 |
| [25971](https://arxiv.org/abs/2611.25971v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25971) | 2026-11-19T11:55:06Z | 2026-11-20T05:30:32.000Z | 2+2+2=6，INFER-TENSORRT-LLM（量化执行链，不指 TensorRT 实装）：bit-serial datapath 同一次累积取得降精候选与 reference，替代离线固定配置。 |
| [26361](https://arxiv.org/abs/2611.26361v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26361) | 2026-11-19T16:29:16Z | 2026-11-20T05:40:21.000Z | 2+2+2=6，AGENT-MEMORY：同 scaffold 内不同 model/memory 的剂量响应不等，不能把固定全量注入当普适最优。 |
| [25673](https://arxiv.org/abs/2611.25673v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25673) | 2026-11-19T07:49:37Z | 2026-11-20T05:23:00.000Z | 2+2+2=6，AGENT-CONTEXT：固定保留率、boundary state、执行器与预算，辨析有损压缩改变任务状态和显式持久状态的代偿。 |
| [26438](https://arxiv.org/abs/2611.26438v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26438) | 2026-11-19T17:12:48Z | 2026-11-20T05:42:18.000Z | 2+2+2=6，MULTIMODAL-EMBODIED-VLA：依据动作不确定性选择人工协助，按任务失败率而非检索相似度校准。 |

### [Aggron — 2611.26435v1](https://arxiv.org/html/2611.26435v1)

§4.1/4.2/4.4、§5 表4、§6.1–6.3 图8–9 表5。保护结构化工具结果，只用同引擎压缩自上次边界以来可压的 prose 尾；固定既有摘要保缓存前缀，不做 KV 元素量化。主请求处于 head-of-line stall 才评估剩余空档，把摘要送同引擎的独立队列并要求先于请求可执行时点完成，会生成新文本、有主动失真风险。以 Qwen3.6-35B-A3B FP8、H100 NVL 94GB、vLLM 实测 vanilla 时延校准离散事件重放；四任务族顺序做质量、并发重放为**校准的仿真**。高负载时相对 APEC/Slipstream 改善模拟 program 尾延迟和吞吐；低载相近，去掉时间匹配 gate 的独队列反而可能使 P99 更差。质量主要为两个固定阈值的代理实验，不是完整自适应策略的严格保真证；Terminal-Bench 波动大，最激进阈值下两个 SWE 模型增加复查工具次数。只采用拥塞、压缩时机局部比较，不作端到端 SLA/线上吞吐保证。

### [Berth — 2611.25091v1](https://arxiv.org/html/2611.25091v1)

§3.2–3.6、§5.1/5.2/5.8、§6，图8/13/14。用户态对低优工作 feed control 有界；区分 request-arrival 与 engine-iteration deadline，后者可用可预计 step slack，依赖现有 time slice 而非新抢占内核。同一 A100 PCIe 40GB、vLLM 0.11.0、Qwen2.5-1.5B/0.5B、Azure LLM trace 形状、180s，TTFT 250ms/TPOT 25ms，以 BERT-large 训练或 GEMM 作低优；无请求型服务混跑时保留更多训练进展而 LLM 大多数请求仍达标；但混入 ResNet-50 的点 LLM TPOT P99 27.7ms（超 25ms），且到达型服务也并非全达标；粒度护栏不是 SLO 保证。仅可信单运营者、footprint 已容纳且可观察 launches 的部署模型；排队、内存/PCIe copy 带宽和不可信租户隔离不受保证，结果不适用于任意异构交付。只报告调度设计及限定实测。

### [Kameleo — 2611.25971v1](https://arxiv.org/html/2611.25971v1)

§II-A/B、§IV-A/C/D/E，表I、图4–5。bit-serial 逐位累加的部分输出可和全精度完成值同取，选择让局部 GEMM 代理误差不过阈值的 mantissa，只在启动的两趟检验后锁定；因此能把每模型每域多轮 PPL 校准换成 workload 开头的处理，但 mid-job shift 不自动再学习。Llama2-13B、Llama3.1-8B、Qwen2.5-7B 与 Yi1.5-34B，7 语料（含 Python/German），INT4 权重，2048-token 窗，质量是相对 W4A16 11-bit BFP 的 1% PPL 预算。WikiText2 和其它测试语料中，相对 FP16 activation 节省估算的 MXU prefill cycle；不是 E2E 或 GPU CUDA 实测；Llama2-7B 将 ANDA 单域配置迁移其它域有 18/42 超预算，证明配置转移风险但不验证任务准确或 OOD 线上质量。TSMC 16nm 综合面积 +3.7%、活跃选择时功耗更高；host、HBM、端到端 SLO 不从综合推。只报告特定加速器+proxy 的质量/硬件代价边界。

### [How Much Should an Agent Remember? — 2611.26361v1](https://arxiv.org/html/2611.26361v1)

Measurement Setting、Insights 1/3/4/5/6，图1 与表1–3。原 ReAct scaffold、AppWorld test_normal 168 个任务（另有 challenge 417），各模型自己从轨迹提教训、保留合并 support/provenance 后全量或择取注入。DeepSeek-V3.2 0→191 guidelines，TGC 79.8→89.3（16 tasks 差，完整集额外 tokens 78%，中间 2–4 task 变化在噪声内）；gpt-oss-120b 0→199 为 39.9→51.2，约 29 条 retrieval 为 55.4，两次 56.0/54.8。排序反证的有效边界是两种具体模型和各自记忆；挤 token、guideline 内容/选择不同、最优检索策略在 test 选择，本样本不能归因为通用 model strength 阈值。ACE 比较的无记忆 baseline 分别 79.8/72.0（DeepSeek，不同 scaffold），accuracy lift 接近，报告只保同 scaffold 剂量比较及适用资源取舍；support 计数不是正确性，注明反例。无普适记忆条数结论。

### [CompAct-Bench — 2611.25673v1](https://arxiv.org/html/2611.25673v1)

§2.1/2.2、§3.1/3.2/3.4/3.5，表2、图4–5。只收固定 executor 同任务三跑均成功、至少八步的轨迹，分别在 25/50/75% 边界重建外在工作状态并替换历史；将**字符**保留率校准到目标 10%，同 executor、同剩余动作数，压缩一次且 downstream 三次取均值。200 个 Search/Coding/Workspace 实例，压缩器整体 46.0–68.5% 任务完成（均值 56.7%），不是模型独立能力榜或所有生产任务掉同等点数。Coding 75% 处不给完整/压缩历史，恢复边界环境比重启 71.9% vs 15.6%；给压缩史变为 86.1%；这证明对这一固定执行器和流程，持久工件能承载一部分但非全部状态，单看压缩文本的可读性不够；错误类型分析是相关，尤其 premature commitment 与 progress loss，不把分类等同逐例因果。对评测数据、比例及配额以外不推广。

### [R²-VLA — 2611.26438v1](https://arxiv.org/html/2611.26438v1)

§3.3–3.5、§4 表1–2 图2。把检索有用性与执行不确定性分开，按 calibration 任务失败率选择 ASK 程序，记忆更新后用新校准 episode 重选；定理2 明示每轮独立同于当轮部署分布的条件，不可投到现场真实安全。LIBERO Franka 仿真空间、物体、目标、长序列四 suite，三 backbone π0-FAST/MiniVLA/OpenVLA，构建演示与校准各隔离 20/task；11/12 达标，其中 π0-FAST LIBERO-Object 实测 78.9% 而目标 80.0%。同 ASK 预算随机问人比方法低 6.5pp（整体对照），并非仅多问人的效果，仍依赖专家策略、部署分布和校准成本，实际工作站、现实风险、任务未遵守时的约束均未验证。仅报告前述良性仿真与人工升级/重新校准的认知，不转作物理执行指南或武器/危险应用。

## 第三批日期与标准证据（均 2026-11-20）

全为此前已读完整题摘、root 逐项校准的六个；不再从宽标题表引入第三范围。每个精确 v1 日期与单 DOI 核验口径同首批。

| v1 | Submitted v1 (UTC) | registered 上界（UTC） | 题摘 P / owner |
| --- | --- | --- | --- |
| [25436](https://arxiv.org/abs/2611.25436v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25436) | 2026-11-19T03:17:52Z | 2026-11-20T05:16:57.000Z | 2+1+2=5，INFER-SPECULATIVE-DECODING：按拒绝结构区分宽度不足与深层浪费。 |
| [25433](https://arxiv.org/abs/2611.25433v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25433) | 2026-11-19T03:16:18Z | 2026-11-20T05:16:53.000Z | 2+2+2=6，INFER-KV-CACHE：推理步骤置信和近期表达冗余共同分预算，并保 vLLM 既有 paged layout/graph。 |
| [25905](https://arxiv.org/abs/2611.25905v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25905) | 2026-11-19T10:54:57Z | 2026-11-20T05:28:52.000Z | 2+2+2=6，PLATFORM-EVALUATION-SYSTEM Ch66：重放保负载一致性，但 live/replay/synthetic 覆盖不同状态。 |
| [25855](https://arxiv.org/abs/2611.25855v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25855) | 2026-11-19T10:08:26Z | 2026-11-20T05:27:35.000Z | 2+1+2=5，AGENT-MEMORY：按当前请求重建有支持证据、作用域、可修订状态的偏好信念。 |
| [25429](https://arxiv.org/abs/2611.25429v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25429) | 2026-11-19T03:11:24Z | 2026-11-20T05:16:47.000Z | 2+2+2=6，AGENT-REFLECTION：将既有 instruction coverage label 送入持久诊断/跨迭代检验，不是新分类法。 |
| [25123](https://arxiv.org/abs/2611.25123v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25123) | 2026-11-18T20:02:57Z | 2026-11-20T05:09:05.000Z | 2+2+2=6，AGENT-CONTEXT：将有损当轮摘要与无索引的原日志按需恢复分开，贡献重在同训练对照。 |

### [Raptor — 2611.25436v1](https://arxiv.org/html/2611.25436v1)

§3.1/3.2、§4.1–4.3、B.1/B.3/B.5。目标验证中的 accepted progress、frontier coverage 与冗余 draft 能区分树宽覆盖不足或深度过度，从而可联合调深度/宽度/实际 draft budget，不改 greedy target verification。两 RTX3090 24GB、LLaVA-1.6-7B 和 Qwen2.5-VL-7B、七个图像任务子样本；同目标、draft checkpoint、题目和 greedy 匹配 Medusa/EAGLE/ViSpec 各原配置及 SAGE/TALON，初始或上限节点 30，捕获 generation 含内部 prefill/视觉处理等但非含上游/加载/请求排队的 E2E。作者有 accepted length 降低但吞吐提高的同框架反例，固定单一树维度也可延长 acceptance 却降低速度；不同组合收益非等。仅固定顺序无独立重跑，precision 为自动选择、实际 dtype 与分布输入长度、并发/SLO 未确证，因此不保留跨配置倍数或声称 stochastic/在线 serving 同益。

### [RoCoKV — 2611.25433v1](https://arxiv.org/html/2611.25433v1)

§2.2–2.4、§3.1–3.4 图4 表1–2、附录 D。在 RocketKV 类的稀疏路径上，不确定推理阶段放宽 token budget、用近期表征摘要弱化锚点近似重复，无需全缓存两两相似；GPU 内按请求预算减少 CPU 同步，三阶段评分/择取/精确稀疏注意力保 paged cache/CUDA graph。R1-Distill-Llama-8B/Qwen-7B、GSM8K max new 2048，MATH500/AIME25 max new 16384，同 token budget 与 Full-KV、RocketKV/R-KV 等对照；置信方向反转和单项剥离显示联合有贡献，而冗余单项在 AIME25 较小。效率是在 A40 上 R1-Llama-8B、512 budget、AIME25 batch16/长合成 batch6；相对 Full-KV 和集成 R-KV 报告降低完成时长且改善吞吐，精度、在线并发、SLO 没有用于检验线上广泛外推，别把固定稀疏预算等同任意产品流量/框架。报告含作者融合路径，未读取或运行代码。

### [Validation-driven deployment — 2611.25905v1](https://arxiv.org/html/2611.25905v1)

§4.3 表1–2、§7.1–7.5 表3、§8.1。trace replay 复用记录工具结果/依赖，并可保留模型输出反馈；同一 40-session 每任务集，重放让输入与峰值上下文尾部分布比直播重跑更靠近 trace，优势部分是固定工具选择的设计使然，不等 live 成功判定。vLLM v0.31.0/DeepSeek-V4.1-Flash-1017/八 H200 同单一配置测 Python statements；live/replay/synthetic 各只有部分接口/状态，目标式合成补了其余均未触碰的 CPU→GPU restore。覆盖的是实际执行到的 Python 分支，不含 kernel、分支正确、未选模型/SLO 或系统上线认证。llm-d case 显示目标轨迹与公开负载给出的并发/吞吐方向不同，但不共享为精确容量系数；完整 replay 涉及观测记录授权与数据保护，不提供对抗 workload 的构造或执行。

### [HabitusMem — 2611.25855v1](https://arxiv.org/html/2611.25855v1)

§3.2、§4.1/4.3 表3–5、Limitations、附录 C.3。对每个请求从交互提证据、作用域和状态的信念记录给冻结执行 agent；相同 writer 固定 adapter、history、解码，删 request 或换无关请求都削弱 PersonaMem-v2 32K（英语 5,000 queries），说明收益不是多塞一个请求格式；同训练设定把结构化 record 换同数据的 plain text 仅有较小差别，VitaBench 2.0 的选择/工具匹配主要由训练任务组合贡献，不能把收益都归因字段。writer 自身每次 history/request 变化要再处理输入；显式字段不保证撤回偏好和执行限制都正确，固定预算可能漏历史证据；Qwen/DeepSeek 两个执行族比较并不证明真实用户部署、跨域人格或隐私删除合规。

### [SkillPlumber — 2611.25429v1](https://arxiv.org/html/2611.25429v1)

§3（复用已有 coverage 判别）、§4.2、§5、§6.2/6.3 图4 表3–4、Limitations。诊断 Agent 把跟随、不跟随、未覆盖变成不同归因问题并记录预测，之后检验修改是否实际改变下一次执行；跟随不等诊断因果成立。52 个 GPT-5.5 SkillsBench 初始失败里，同底稿/相同轮次预算，w/o Coverage 仍能看轨迹和 verifier，却净少修复五项（24 vs 19）；冻结后新执行三轮均值差仍在。初次通过计数近似 pass@k，作者在**同任务**反复迭代；同包既出题又修复不能证明新任务泛化，完整方法 revision token 约双倍且 maintainer 独立收益在该 ablation 很小。只报告维护与诊断的局部对照，不采用任何漏洞开发、攻击优化、或现实系统自主流程。

### [GrepMem — 2611.25123v1](https://arxiv.org/html/2611.25123v1)

§3.1/3.2、§4.1/4.2、§5.1/5.2/5.4、Limitations。保持有损压缩的请求上下文与 append-only 交互原文分离，词法查阅在需要时重找信息；无损是存档性质，不是召回或答案保证。Qwen3.5-9B 五方式各自相同 GRPO recipe、32,768-token 窗、统一交互预算及 4,000 训练 episodes；精确值/日志题优于 lossy，对照训练 mix 也含 synthetic ContextBench-style 数据，不能讲普遍 long-context 净收益。BCP-Multi 多问重复检索、可保存线索；AMA-Bench stream 准确率收益很小但成本约为 SUPO 2.3 倍 token。研究搜索/已知 key/词法线索显式与可从原文件重新读取分别影响替代价值；别把 tokens 等同 IO 时延或长时存储成本，也不因 append-only 设计证明合规。

## 明确跨承接与停止

本记录共读 27 个去重精确题摘：18 项本文件标准证据、2 项完整摘要排除、1 项由日报作者负责（[TCDA 25895v1](https://arxiv.org/abs/2611.25895v1)），另 6 项由 `nov21_official_sources` 接收（[LSP-RAG 25229](https://arxiv.org/abs/2611.25229v1)、[AgentRoboCritic 26613](https://arxiv.org/abs/2611.26613v1)、[DriftGuard 25583](https://arxiv.org/abs/2611.25583v1)、[PRKV 24969](https://arxiv.org/abs/2611.24969v1)、[AutoRAGBench 25582](https://arxiv.org/abs/2611.25582v1)、[PhyDEX 26565](https://arxiv.org/abs/2611.26565v1)）。这些已读题摘未被本记录重复打分、宣布关闭或冒称证据完成；原题摘相关日期、分流和安全约束已交承接人。尤其 PRKV 的同 DOI `registered=2026-11-20T05:05:13.000Z` 与唯一 `v1 Submitted=2026-11-16T02:29:03Z` 的下界跨北京市历日，只据此不能入选；已提供官方 Fri nav 与早稿线索供定点恢复。source 结果不包括任何《Books》写入、实验复现或全栏目无遗漏断言。

## 14:20 +08 定点补核：FrontierReplay

### [FrontierReplay: Split-Free Exact Prefix Caching for Hybrid Language Models — 2611.26020v1](https://arxiv.org/html/2611.26020v1)

- **身份与日期。** 本日报作者从此前已经读取的 [cs.LG 官方 Fri 20 Nov 小节](https://arxiv.org/list/cs.LG/pastweek?skip=0&show=2000)找到，本次仅复核该 ID，不重开列表。当前[精确 v1 题摘/history](https://arxiv.org/abs/2611.26020v1)只有 `Submitted=2026-11-19T12:34:25Z`；[DataCite 原件](https://api.datacite.org/dois/10.48550/arXiv.2611.26020)同标题、ID、唯一 Submitted v1，`version=1`、`arxiv.content`、`findable`，`registered=2026-11-20T05:31:46.000Z`。公告日程下界 11-20 01:00Z 与登记上界均落在北京时间 **2026-11-20**；不沿用搜索站的 Nov19 提交水印。题名和两作者定点查首稿、GitHub/OpenReview 小窗搜索，所见精确命中回指同 arXiv ID；当前原件没有早稿/撤回/纠错/修订信号、关联 DOI 为空，源码所链接的公开 vLLM tag 是底座，不是 FrontierReplay artifact，未验证独立公开实现。同时不与 Ch45 引用的 SuffixReplay（2609.33477v1）混为一个家族。
- **准入 2+2+2=6，INFER-KV-CACHE（Ch45）。** [§3.2–3.3，图3–4/表1](https://arxiv.org/html/2611.26020v1#S3.SS2)与[§4.1–4.5](https://arxiv.org/html/2611.26020v1#S4)：同一块 prefill 中部不能直接保 in-place 最终 recurrent state；传统做到精确需要把块切在内部目标位置。此设计保持原 prefill chunk 不切，租用该块起点的真实 state，在前向暂存每层 recurrent inputs，需要时仅在设备端重走从起点到已知 frontier 的状态递推，不重算模型输出、attention 或 MLP；在同 scheduler step 生成目标 checkpoint，GPU event 完成后才发布。结构线索为可预知 turn/branch，保活 frontier 并让失效 state 的空间回流给 attention KV；窗过长、缺起点/日志或空间不足保留 exact cut。不是从零开始用短 suffix 近似恢复。
- **同条件证据与反例。** [§6.1–6.4，图6/8–11、表3–4](https://arxiv.org/html/2611.26020v1#S6)：单 A800 80GB，vLLM 0.30、BF16 weights；主对照 Qwen3.5-9B（GDN FP32 state）和 Falcon-H1-7B（Mamba-2 BF16 state），2048-token chunk 预算、32GiB 总缓存，joint SLO 为 TTFT ≤500ms 和 mean TPOT ≤50ms；ShareGPT、SWE-agent、LongBench、ToT 重放相同响应和依赖，用 Poisson offered load，并比较 align vLLM、Marconi、SPC、Fixed-1024。总显存预算相同但子池配置不同，不能将端到端差额全归给 replay。图4a 的同权重、同 checkpoint 位置、同 prefill token 数的有切/无切对照能独立说明调度步减少；图9 累加消融又表明保留/回收对不同负载另有贡献。微基准是 isolated GPU state-only 斜率，不是整体加速。§6.3 的 greedy 质量检验在所测 Qwen 长文本持平，动态 batch 浮点近并列仍有 token 差异，`exact` 指 recurrence 从真实状态重放，不是所有 batch 形状 bitwise。§6.4 细 tile GDN 的内核内导出在部分负载反而略优；§6.5 大模型 TP 的 KV 容量瓶颈/稀少重用，LongBench 即使 median TTFT 改善仍可输 goodput。成本包括短日志工作区、同 GPU replay、持有起点/状态槽、固定子池和 fallback；没有可泛化倍率或无条件 SLO。
- **处置：标准完成，建议仅报告。** Ch45 [Sparse Recurrent Checkpoint](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#sparse-recurrent-checkpoint-让-partial-prefix-hit-变成可恢复状态)已有真实旧 checkpoint+suffix replay 与准确边界；[Group 输入锚点](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#group-输入锚点与旧-state-checkpoint-是不同对象)已有近似状态重建与先完成后发布；Ch47 面向 paged storage/layout，不接管 recurrent 语义。本文不与这些混同：新增的是用真实起点和发往每层的临时输入，在自然 prefill chunk 内延后产生精确中段 checkpoint，无须新增调度切口；当前证据只在所测模型/工作负载说明这一实现分支，无证据替换通用取舍，不建议开书或声称已覆盖同一技术。此补核该 Agent 的独立证据验收仍由 root 执行。加上此前交接，当前记录是 28 个完整题摘、其中 19 个有本文件的标准证据。
