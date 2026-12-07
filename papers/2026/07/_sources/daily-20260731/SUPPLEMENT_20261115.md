# 2026-07-31 遗漏补查工作记录


## A13 同精确事件33项身份与有效层复用

只定位Jul30已保护的实际§4段落与精确v1原件锚，不据候选行冒Evidence。原报告完整段含机制、对照/限制与取舍；本次不搬旧日期/评分、不重整日技术或再写Books。Jul30 same sole R16 DAY/R17 actualFINAL与root授权复用有效未变层；26159具名后到纠错已由本日R17定点确认旧NC不依受影响充分性，窗外v2不冒已审修订。以下是实际磁盘身份指向，不是第二次技术背书，待本日same sole核身份层。

| 精确事件 | 题名 | 实际旧Evidence位置 | 旧段采用边界片段（仅定位） |
| --- | --- | --- | --- |
| 2607.26159v1 | Projectibility in AI evaluation | Jul30 README L235 / https://arxiv.org/html/2607.26159v1#S2.SS3 | 指出前一研究的 system、population、outcome 或条件常与下一推论目标不同，共享数据/模型 lineage 还会破坏独立性；已知真值示例说明 aggregate stability 可掩盖投 |
| 2607.26246v1 | Weak-to-Strong On-Policy Distillation | Jul30 README L139 / https://arxiv.org/html/2607.26246v1#A3 | 多个弱模型给强 student 的 on-policy trajectory 提供蒸馏信号；证据只支持作者模型与任务，不证明弱教师组合天然优于强教师或离线 SFT。它以在线 rollout 成本、teacher |
| 2607.26253v1 | Early Verdicts, Better Budgets | Jul30 README L145 / https://arxiv.org/html/2607.26253v1#A1 | 在 rollout 过程中依据已观察 reward 逐步决定是否继续为某 prompt 分配样本；1.5B/3B、数学与规划、单 GPU 结果支持比固定 dynamic sampling 少用 rollout， |
| 2607.26335v1 | The Fabric Is the Cluster Driver | Jul30 README L151 / https://arxiv.org/html/2607.26335v1#S3 | 把跨 GPU、driver、NIC/DPU 与 CXL hook 的动作编译为带 ownership、ordering 和 transformation 的 semantic movement graph；这是 |
| 2607.26340v1 | Incast-Free MoE Rate-Based Scheduling | Jul30 README L157 / https://arxiv.org/html/2607.26340v1#S2.SS3 | 用接收端约束和主动 rate allocation 避免 many-to-one oversubscription；模拟中的近满链路利用率不等于真实多租户 fabric 或故障下保证。速率估计误差、公平性和控制 |
| 2607.26358v1 | Post-Training at the Edge of Detectability | Jul30 README L187 / https://arxiv.org/html/2607.26358v1#A3.SS2 | 论文把“reward 最大、又不希望 policy 离 reference 太远”的启发式 KL 系数，重写成 policy 与序贯检测 monitor 的对策：均衡解仍对应 KL-regularized RL |
| 2607.26411v1 | Do Unified Multimodal Models Think in One Space? | Jul30 README L297 / https://arxiv.org/html/2607.26411v1#A1.SS4 | §3 从一个分支提取 contrastive semantic direction，并在另一个分支做受控 steering；Appendix B/C 的多架构、random/unrelated directio |
| 2607.26444v1 | StrataCL | Jul30 README L163 / https://arxiv.org/html/2607.26444v1#S2.SS1 | 让通信库直接管理用户 buffer 的注册、可见性与 fabric path，减少复制/重复注册；作者三类 workload 的数字只属于其 supernode。更紧的 buffer/runtime 耦合扩大了 |
| 2607.26448v1 | Mergeable Model-Side Aggregation States | Jul30 README L119 / https://arxiv.org/html/2607.26448v1#S4 | 长上下文分片先形成可合并中间状态，再由模型内路径聚合；作者 Oolong-Synth 子集结果证明受测模型能利用该状态，不证明任意任务都满足结合性或顺序不敏感。它以训练/接口约束换较小上下文压力。Ch22 已区 |
| 2607.26455v1 | ForgetBench | Jul30 README L195 / https://arxiv.org/html/2607.26455v1#S3 | 把 continual knowledge editing 表示为有序 update stream，并分别测 acquisition、retention、temporal decay、cross-instanc |
| 2607.26475v1 | DualDecoder | Jul30 README L125 / https://arxiv.org/html/2607.26475v1#S5 | 利用相邻 decode step 的稀疏 KV 索引可预测性，从 host 提前预取下一步候选；作者最高吞吐提升不能外推到不同 sparsity、互联和 tail-SLO。预测错误、额外 decoder 与 h |
| 2607.26491v1 | LLMET | Jul30 README L215 / https://arxiv.org/html/2607.26491v1#S2.SS1 | §3 将 model/operator trace、capacity-aware mapping、RF/L1/L2/DRAM/link traffic、cycle count 与技术特定 PPA 串成同一个 c |
| 2607.26515v1 | HiFloat4 | Jul30 README L169 / https://arxiv.org/html/2607.26515v1#S4 | 展示 rollout 与 forward/backward 都使用模拟 FP4 的 RL post-training 路径；论文明确没有原生 FP4 硬件，因而不能证明实际训练加速或能效收益。它仍提示低精度必须 |
| 2607.26520v1 | Graph-Native Bitemporal Memory Store | Jul30 README L267 / https://arxiv.org/html/2607.26520v1#S3.SS1 | 用稳定 Memory identity 和 append-only versions 分离 current/as-of retrieval；60 问样本只证明原型能表达更新与时间查询，不能证明隐私、删除、多写者 |
| 2607.26627v1 | Revisiting Lossy Verification in Speculative Decoding | Jul30 README L209 / https://arxiv.org/html/2607.26627v1#S1 | 形式化放松 exact distribution matching 后的 per-token/per-position gap；结论只覆盖论文定义的 truncation/collaboration rules |
| 2607.26633v1 | NELSSA | Jul30 README L203 / https://arxiv.org/html/2607.26633v1#S3 | 按请求长度把 decode 放置到 GPU 或 processing-near-memory 设备；mixed-length 实验支持受测配置的 throughput/tail 改善，不证明静态阈值能适应线上漂 |
| 2607.26654v1 | Constitutional Midtraining | Jul30 README L181 / https://arxiv.org/html/2607.26654v1#S2.SS2 | 把对齐内容放入 midtraining，作者结果显示部分倾向在后续微调后仍保留；实验不证明内容出现位置的因果机制可推广到其他价值、模型与数据。与普通 pretraining 共存时需保留 data proven |
| 2607.26657v1 | Enfold | Jul30 README L291 / https://arxiv.org/html/2607.26657v1#S4 | 在训练期让 future-observation objective 塑形 policy representation，部署时避免在线 imagination；表示分析只支持作者环境中的 long-horizo |
| 2607.26712v1 | ActSWM | Jul30 README L303 / https://arxiv.org/html/2607.26712v1#A1 | §3 用 recorded action 与 zero/alternative action 产生对照 rollout，并让冻结 action readout 迫使相邻 latent transition 保留 |
| 2607.26773v1 | Do Latent Channels Actually Communicate? | Jul30 README L285 / https://arxiv.org/html/2607.26773v1#Sx3 | 在 sender representation 进入 receiver 的边界做 matched、mismatched、zero/random replacement，区分“依赖 latent”与“传递正确队友 |
| 2607.26789v1 | CheckVLA | Jul30 README L309 / https://arxiv.org/html/2607.26789v1#Sx3 | 用独立冻结的 action-conditioned world model 在 action chunk 执行中预测结果并触发修复；模拟证据支持恢复反馈，不证明真实机器人安全。验证模型误差、额外 latency |
| 2607.26831v1 | Language Models are not Equally Robust to Non-Canonical Tokenization | Jul30 README L273 / https://arxiv.org/html/2607.26831v1#S3 | §4 保持底层字符串不变，只改变送入模型的合法 token segmentation；§5 在 27 种语言、六类任务和 Llama-3.1-8B/Qwen3-8B/Gemma-3-12B 上观察到不同程度的下 |
| 2607.26862v1 | ReCo | Jul30 README L175 / https://arxiv.org/html/2607.26862v1#A2.SS3 | 在 rollout 已采样后重加权 GRPO gradient，以缓解高频轨迹支配与 Pass@k coverage 收缩；它不改变 sampling distribution 本身，也不证明跨任务稳定。权重估 |
| 2607.26922v1 | Two Calls Beat Five Agents | Jul30 README L333 / https://arxiv.org/html/2607.26922v1#S3 | 在相同预算下显示部分本地 7B 场景里简单 self-refinement 不弱于多 Agent，并暴露 JSON/通信格式导致的误差累积；它不能证明多 Agent 普遍无效。Ch82 已要求先冻结 singl |
| 2607.26988v1 | A Compositional Theory of Causally Masked Transformers | Jul30 README L279 / https://arxiv.org/html/2607.26988v1#A2 | 论文把有限精度 causal attention 写成逐位置更新的有限内部 memory，并用 semigroup composition 连接 attention type 与可识别语言；§7 明确限制于无位 |
| 2607.27017v1 | What Can Latent World Models Know? | Jul30 README L321 / https://arxiv.org/html/2607.27017v1#S6 | 说明训练 objective 决定 latent 能否恢复某类物理参数，增加数据只改善已经被目标识别的量；论文的确定性 point-prediction 和受控环境不覆盖开放世界。更强 identifiabil |
| 2607.27042v1 | GPTQ-2D | Jul30 README L221 / https://arxiv.org/html/2607.27042v1#A1 | §4.2 证明 anti-diagonal sweep 在 Kronecker 双侧二次度量下产生与向量化 fixed-order rounding 相同的矩阵，并把 dense sweep 从 quartic |
| 2607.27080v1 | MemSecBench | Jul30 README L327 / https://arxiv.org/html/2607.27080v1#A1.SS3 | 把 memory poisoning 分成写入、持久化、读取、执行和选择性修复；作者 benchmark 揭示只测注入成功会遗漏后续 consequence，但 judge、模型和 memory substra |
| 2607.27083v1 | Scores Are Not Decisions | Jul30 README L339 / https://arxiv.org/html/2607.27083v1#S5 | §5 把已经排好序的 tool prefix 转为 stop/continue 决策：离线计算“现在停止”与最佳继续的 payoff gap，用符号作标签、幅度作 regret weight；§4 只在声明假设 |
| 2607.27090v1 | InferScale | Jul30 README L131 / https://arxiv.org/html/2607.27090v1#S3 | 用训练出的 writer 生成可被目标模型消费的 KV，避免每次把个性化记忆重新 prefill；LoCoMo 上的 TTFT/吞吐结果绑定三种 open-weight 模型和披露的 k。它不证明任意文本可无损 |
| 2607.27187v1 | A Photonic-CXL Memory Appliance | Jul30 README L227 / https://arxiv.org/pdf/2607.27187v1#page=5 | 精确 v1 PDF §III–V 用 passive optical fiber shuffle 替代 electrical CXL switch，并让 16 hosts 以 offset-addressed  |
| 2607.27205v1 | TurboVLA | Jul30 README L345 / https://arxiv.org/html/2607.27205v1#S4 | §5 将 DINOv3 视觉、BERT 指令编码、双向交互与 ACT-style action decoder 组成直接 `V+L→A`，并在 LIBERO、RoboTwin 2.0 与实机设置比较参数、VRA |
| 2607.26818v1 | Ripple | Jul30 README L315 / https://arxiv.org/html/2607.26818v1#Sx3 | 以有界跨模态 recurrent memory 支持流式音视频生成；作者 480p 帧率与长片一致性只属于披露硬件和生成设置，不证明 object identity、任意时长稳定或 action-conditi |

作者：`/root/jul31_supp_author_nov15`；唯一非作者：`/root/jul31_sole_reader_nov15`。
只新增 2026-07-30 北京时间自然日。旧33完整候选行、日期、评分、URL、小时窗和完整旧§4连续保护。baseline SHA256 `ac0ba285f49c826371d47b25133dabffd3b6bcf0de864f26698c2e0ea09a06d8`，与首次Report逐字一致。宽导航不作逐项closure分母。

## C01 首批准入校准（待 sole）

P1 [Gemini Robotics 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/)：官方July30原文，RAW_robotics2_20261115.gz为HTTP响应体gzip封装，内部原响应另有gzip，读取须解两层。旧VLA上半身/单体执行约束→同checkpoint跨三种embodiment的whole-body/手指控制、ER高层时序监督与On-Device适配分工→需要区分动作泛化、adaptation成本及物理安全提交条件。拟2+2+2=6/标准，实际ASIMOV-Agentic安全约束变化仅对受影响安全段深入，不机械全附件。收益不外推所有机器人；多指仍困难，硬件/数据/运行成本需绑定披露。关联BLOG ER2是同家族的说明，不另计。

N1 [GPT5.6 price-performance](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)：核心§Matching intelligence/efficiency/availability已读；July30 RSS10Z=BJT18及官方页日期。Luna/Terra降价、Fast替代Priority且priority参数向后兼容；机制证据为前日文章的重复总结，未新增可归因技术比较。价格与offer变更自身不满足长期知识准入；不评分，不将厂商2.5x通用化。若实际接口/正确性有新约束则定点重开，不以改名触发全release深入。

N2 [avatarin](https://openai.com/index/avatarin/)：July30 RSS00Z=BJT08及官方页；完整核心为RAG产品信息、voice agent、prompt对话流程与两周30000用户/92%survey。是零售采用报告，未控制旧方案/voice/RAG/提示各自增量，不改变系统机制判断。范围关联不等于准入；不评分。

OpenAI两正文shell直接请求403，web open可读原页，不把直连失败当正文不可得；web正文行锚price13–87/avatarin13–107。正式引用原URL，原件恢复继续用正常可用工具。

## A01 实际arXiv主题发现

### C02 补恢复的官方入口具名项

- [Lyria3.5](https://blog.google/innovation-and-ai/models-and-research/google-labs/lyria-3-5/)原件RAW_lyria35：可见Jul29但schema `datePublished=2026-07-29T16:00:00+00:00`=BJTJul30。完整核心已读，仅musicality/lyrics/vocal质量与tempo/duration creativecontrol的product offer，没有披露足以改变模型/采样/训练设计的具体新机制或可归因比较，N，不评分；不是按显示日期/音乐应用整体排除。DeepMind下一[Genesis40](https://cloud.google.com/blog/topics/public-sector/accelerating-frontiers-of-scientific-discovery-40-million-dollar-commitment-genesis-mission)原日期Jul22，日界真正越下，资金/科学应用承诺题名明确非本次主线；不扩后续July研究。
- [ScienceOne Jul30 Blog](https://research.google/blog/science-one-framework-a-verifiable-autonomous-research-framework-via-chain-of-evidence/)完整核心与[ScientistOne exact-v1](https://arxiv.org/html/2605.26340v1)同CoE、75systems papers/337refs/12-of-12 score/14-of-15 alignment，未见新技术事件；不是因为Science字样排除AI研究系统。精确DC DOI arxiv.content/findable uniquev1 submittedMay25T21:30:27Z、earliestMay27T00Z/registeredMay27T02:06:56Z全BJTMay27。N此次laterexplanation，不评分/不移到Jul30；May同core只是窗外恢复线索，不冒旧日有效已审DUP。

执行2026-11-15，API submittedDate只用于发现，不作公告日证明。四主题均start0/max500，total分别165/133/74/81，returned等total；并集346 NAV身份，包括未来分配ID/后续版本线索，不能全称当日论文或强制逐项关闭。
- arxiv_models: https://export.arxiv.org/api/query?search_query=(cat%3Acs.CL%20OR%20cat%3Acs.LG)%20AND%20(all%3A%22language%20model%22%20OR%20all%3ATransformer%20OR%20all%3AMoE%20OR%20all%3Adistillation%20OR%20all%3A%22foundation%20model%22%20OR%20all%3Atraining)%20AND%20submittedDate%3A%5B202607281800%20TO%20202607291800%5D&start=0&max_results=500&sortBy=submittedDate&sortOrder=ascending
- arxiv_agents: https://export.arxiv.org/api/query?search_query=(cat%3Acs.AI%20OR%20cat%3Acs.IR%20OR%20cat%3Acs.MA%20OR%20cat%3Acs.CL)%20AND%20(all%3Aagent%20OR%20all%3Areasoning%20OR%20all%3Aretrieval%20OR%20all%3Amemory%20OR%20all%3A%22tool%20calling%22)%20AND%20submittedDate%3A%5B202607281800%20TO%20202607291800%5D&start=0&max_results=500&sortBy=submittedDate&sortOrder=ascending
- arxiv_multimodal: https://export.arxiv.org/api/query?search_query=(cat%3Acs.CV%20OR%20cat%3Acs.RO)%20AND%20(all%3A%22vision%20language%22%20OR%20all%3A%22world%20model%22%20OR%20all%3AVLA%20OR%20all%3Adiffusion%20OR%20all%3Amultimodal%20OR%20all%3A%22foundation%20model%22)%20AND%20submittedDate%3A%5B202607281800%20TO%20202607291800%5D&start=0&max_results=500&sortBy=submittedDate&sortOrder=ascending
- arxiv_systems: https://export.arxiv.org/api/query?search_query=(cat%3Acs.DC%20OR%20cat%3Acs.AR%20OR%20cat%3Acs.PL%20OR%20cat%3Acs.OS%20OR%20cat%3Acs.PF%20OR%20cat%3Acs.LG)%20AND%20(all%3ALLM%20OR%20all%3AGPU%20OR%20all%3Ainference%20OR%20all%3Akernel%20OR%20all%3A%22model%20training%22%20OR%20all%3Aquantization)%20AND%20submittedDate%3A%5B202607281800%20TO%20202607291800%5D&start=0&max_results=500&sortBy=submittedDate&sortOrder=ascending

精确v1摘要/轻量撤回纠错、date依身份独立恢复；不把current摘要新内容回填v1。官方分类相关标题有界补检待执行；必要旧日仅身份去重/早正文定位。

## 平台边界

Jul05 REVIEW_20261106.md R3的Stop保留：最后确认Safari误入搜索，随后正确Research地址粘贴后Stop无最终URL。不能断言整机构禁用，但不重试该受限会话/URL/Research目录切片，不切浏览器/API/reader绕过。Hunyuan Research全部Jul30切片保留精确外部限制；独立具名公开artifact只支持自身，不补目录coverage。

## A02 exact-v1 题摘首批20判断（待sole校准）

原件 RAW_exactAB_1_20261115.gz（id_list精确v1、返回ID逐核v1，后续版本标题与v1不同不混用）。完整题摘已逐项阅读，date原件 RAW_dc_registered/2_20261115.gz；以脚本联合约束逐项复算，仍需轻量当前撤回/修订cue及必要去重。这里P只是贡献准入，非最终当窗确定候选或Evidence完成。

| v1 ID | 准入 | 暂定评分 | 实际增量或具体N理由 |
| --- | --- | --- | --- |
| 2607.26148v1 | P | 2+2+2=6 | minimal-RGB/action反转forced waypoint的强弱模型收益；接口与预算需条件化 |
| 2607.26159v1 | P | 2+1+2=5 | valid相邻证据不蕴含端点/依赖对齐；审计跨阶段推断连接而非泛化平均分 |
| 2607.26173v1 | P | 2+2+2=6 | on-model混合保能力仍不保后续benign SFT下alignment；分离preservation/robustness |
| 2607.26178v1 | P | 2+1+2=5 | 小量slot级偏好校准改变scenario-specific turn-taking合成，挑战仅规模/提示 |
| 2607.26179v1 | N | 不评分 | 认知对应/类比综论未披露新的模型机制或设计选择证据 |
| 2607.26181v1 | N | 不评分 | RTL专用验证流程组合与覆盖指标，确定性enforcement/按需知识并非新增机制或可归因通用边界 |
| 2607.26191v1 | N | 不评分 | formality/scope/expiration元数据及mean与min排名不同本身不证实哪种推断有效，未见改变具体机制选择的验证 |
| 2607.26192v1 | P | 2+2+2=6 | 冻结coefficients再重分配隔离feedback；动态参数≠conditional execution的具名反证，受影响域深入 |
| 2607.26212v1 | N | 不评分 | 141综述taxonomy/未执行controlled benchmarking，不以分类整理准入 |
| 2607.26228v1 | P | 2+2+2=6 | prefill cached V归因和乘法干预恢复instruction hierarchy，实际安全claim受影响域深入 |
| 2607.26237v1 | P | 2+1+2=5 | feature distribution energy-guidance无需重训控制HDR，采样路径tradeoff可核 |
| 2607.26246v1 | P | 2+2+2=6 | weak正负logit差构造贴近strong student proxy teacher，改变teacher必须更强约束 |
| 2607.26253v1 | P | 2+2+2=6 | Beta/SPRT顺序停止饱和rollout组重分配GRPO预算，有固定预算与oracle反侧 |
| 2607.26286v1 | N | 不评分 | 九语翻译prompt scope/示例比较，任务条件局部结果未提供新的通用机制/反证；非因小模型排除 |
| 2607.26300v1 | N | 不评分 | trace GUI与steering集成/识别时间改善，未新增可复用执行或提交机制 |
| 2607.26306v1 | N | 不评分 | EVM/Lean per-artifact证明能力案例；证明机制成熟，不因token规模推广Agent正确性 |
| 2607.26307v1 | N | 不评分 | snippet history schema/position-key UI复用成熟追踪设计；task指标不证明新失效边界 |
| 2607.26313v1 | P | 2+2+2=6 | 模型看不到metadata缺陷→能力升级不改疑错率→pre-action predicate coverage决定恢复 |
| 2607.26314v1 | P | 2+1+2=5 | 真实OPSEC incident重放分safe-success与reckless-solve，安全完成不等同解题；judge偏差需核 |
| 2607.26316v1 | P | 2+2+2=6 | route-block边界选packed AWQ arithmetic trajectory，固定fixture causal intervention；数值具名反证深入 |

## A03 后续exact-v1完整题摘20项（待sole）

| v1 ID | 准入 | 拟Total | 原文增量/具体排除 |
| --- | --- | --- | --- |
| 2607.26326v1 | P | 6 | reconstruction+context sensitivity分离perception保留与post-perceptual利用瓶颈；patching定位 |
| 2607.26335v1 | P | 6 | semantic movement graph跨GPU/NIC/CXL lowering及consistency义务；只审提案机制不冒production |
| 2607.26336v1 | P | 6 | policy variance/sequential backdoor识别环境causal dynamics；假设与intervention强度需核 |
| 2607.26339v1 | P | 6 | leave-one-out semantic/entropy poison filter及k+1 generator成本；实际安全域深入 |
| 2607.26340v1 | P | 6 | MoE RR incast与rate-based fair schedule机制；simulation而非生产保证 |
| 2607.26348v1 | P | 5 | 两独立survey域/heldout人类baseline反证synthetic users可替代样本；仅限披露protocol |
| 2607.26350v1 | P | 5 | 固定一端改变codec/SSL训练语言，分离language sensitivity决定复用层 |
| 2607.26352v1 | N | - | 通用network实验后端，AI-assisted ideation只是使用场景非模型/AI系统机制 |
| 2607.26355v1 | N | - | 乐器gender关联的社会偏见任务测量，未新增模型机制或评价控制 |
| 2607.26358v1 | P | 6 | RL KL系数由reward/statistical distinguishability博弈求解，改变heuristic调参 |
| 2607.26369v1 | P | 6 | positive-definite modulation的Fourier rotation表达，RoPE衰减不是唯一频率目标 |
| 2607.26375v1 | P | 5 | sole指出controlled54学生agent编辑vschatbot与脱离agent扩展/理解直接反证completion不保human-oversight理解；原偏好HCI理由过窄，具名恢复，限定人群/任务 |
| 2607.26385v1 | P待核心核 | 6 | sole指出20LLM/19开发者same-model residual相关/temperature干预及marginal-only审计盲，原经济场景排除过宽；定点核multi-agent audit可转移边界，不采用监管政策 |
| 2607.26389v1 | P | 5 | graded trait intervention区分calibrated人格profile与binary steering；不能当机制因果定律 |
| 2607.26393v1 | N | - | Werewolf多模态perception/RL/avatar组合，未述可转移新控制机制 |
| 2607.26398v1 | P修订事件 | 3+1+2=6，不重复family评分 | Apr20已有SGFlow，Jul30精确v1新增Gaussian no-stopgrad反例/PDE端点修正与实质评价变化；旧stationary主定理不作新原创或已独证，E40限定采用 |
| 2607.26410v1 | P | 5 | frozen nbest corrector的外部Markdown规则经离线selection-gated更新，overcorrect/headroom反侧；核心读后纠正非异步声学/streamtime状态机制，准入不变 |
| 2607.26411v1 | P | 5 | understanding→generation steering非对称，统一架构不保证shared semantics的干预证据 |
| 2607.26417v1 | P | 5 | per-context reset pacing的构造冲突及最差组证据，非单一全局curriculum |
| 2607.26427v1 | P | 5 | pair atom序列分布双射/长度与词表平方取舍，可核factorization边界而非推荐指标 |

## A04 后续exact-v1完整题摘20项（待sole）

| v1 ID | 准入 | 拟Total | 原文增量/具体排除 |
| --- | --- | --- | --- |
| 2607.26444v1 | P | 6 | allocation registration免redundant copy+NPU SDMA/core partition，fabric-specific成本 |
| 2607.26448v1 | P | 6 | mergeable HLL外部model-side聚合状态，固定memory/抽取identity与精确误差责任 |
| 2607.26452v1 | P | 6 | CG pipeline states与intervention branch lineage显式分层，counterfactual supervision条件 |
| 2607.26455v1 | P | 5 | sequential knowledge edit的retention/relational decay测量，静态edit不保长期 |
| 2607.26457v1 | P | 5 | 依赖层级dense rewards及stage-aware token credit/curriculum，审可归因收益 |
| 2607.26460v1 | P | 5 | 冻结flow prior+latent actor/critic warmup及coarse-to-fine steering，减少RL漂移 |
| 2607.26465v1 | N | - | 心理动机story benchmark新任务/分数，未展示独立通用评价盲点或模型机制 |
| 2607.26470v1 | P | 6 | recurrent runtime state+evidence-grounded subquestion DAG，memory与retrieval依赖对齐 |
| 2607.26473v1 | N | - | persona迭代预测与Reddit指标，尚未给超出已有profile/memory流程的新机制 |
| 2607.26475v1 | P | 6 | speculated token预测next critical KV，双token预取隐藏auxiliary GPU状态成本 |
| 2607.26491v1 | P | 5 | validated cross-layer memory-size/energy模型，M3D缓存prefill/decode边界；simulation |
| 2607.26497v1 | P | 6 | 固定问答/bedrock nested corpus扩展及retrieval swap，raw-file agency退化归因；反证域深入 |
| 2607.26504v1 | P | 6 | masked interface不保any-order inference，position uncertainty→insertion或segment latent分支 |
| 2607.26506v1 | N | - | graphics RHI barriers独立研究，未建模LLM训练推理/AI accelerator workload |
| 2607.26509v1 | N | - | 通用continuous-control offpolicy critic优化，未给当前foundation/VLA系统具体链路 |
| 2607.26512v1 | N | - | claim-evidence ledger工作流/标签路由与F1，成熟traceability组合无新机制归因 |
| 2607.26513v1 | P | 6 | analytic concept programmatic kinematics/dense reward与online参数跟踪的VLA结构监督分支；实际dual-arm非humanoid |
| 2607.26515v1 | P | 6 | FP4 rollout activation underflow/train-rollout mismatch与ResQ correction；反证/训练正确性局部深入 |
| 2607.26518v1 | P | 5 | egocentric描述vscausal closure分级评价，不能以description分保安全推理 |
| 2607.26520v1 | P | 5 | valid/transaction time双时态retrieval的postfilter dilution负效应，非仅Neo4j组合 |

## A05 后续exact-v1完整题摘20项（待sole）

| v1 ID | 准入 | 拟Total | 原文增量/具体排除 |
| --- | --- | --- | --- |
| 2607.26523v1 | P | 6 | local sparse memory continual byteLM降低forgetting但accuracy gap/vision null/组合失败，真实tradeoff |
| 2607.26529v1 | P | 5 | pos/attention破temporal continuity并shot routing/anchor memory，无重训video切镜条件 |
| 2607.26533v1 | P | 5 | shared node policy source/channel/halting自适应propagation替代fixed GFM结构 |
| 2607.26536v1 | P | 6 | pressure logits负分支ASR/positive collapse与posthoc gate，label-free grounding安全瓶颈深入 |
| 2607.26541v1 | P | 6 | matched transcript/prosody预算对照，voice安全不等价text，安全受影响域深入 |
| 2607.26565v1 | P | 5 | depth transition identity保留final-state丢掉的OOD信号，architecture/shift条件化 |
| 2607.26566v1 | P | 6 | model-granular serverless T2I分解+slack GPU memory dataplane/fair scheduling |
| 2607.26567v1 | N | - | ALBEF小projector迁speech grasp的常规模态适配，任务收益未给新机制成立边界 |
| 2607.26571v1 | P | 5 | compute/parameter/KV write/read分项energy estimator与prefill/decode分离，非实测替代 |
| 2607.26574v1 | P | 6 | best-of-suite暴露guard decode-gap与recovery安全/误拒tradeoff，安全反证域深入 |
| 2607.26577v1 | N | - | 一般online conformal coverage theory，未给foundation/Agent/VLA当前具体问题链 |
| 2607.26579v1 | P | 6 | contact point trajectory去embodiment appearance/kinematics条件，human/robot world rollout共训 |
| 2607.26582v1 | P | 6 | OOD rank反转/level-vsharpness不可恢复+CEG channel controls，实际评价反证域深入 |
| 2607.26584v1 | N | - | OpenMP USM一般HPC应用，未指LLM计算或模型系统特有约束 |
| 2607.26587v1 | P | 6 | 冻结idea卡/跨fresh implementation vs rerun分解，idea branching证据不可用单artifact代替 |
| 2607.26595v1 | N | - | 3DGS scene quality encoder/head+MLLM组合，未新增当前foundation机制/受控评价反证 |
| 2607.26596v1 | P | 5 | shared底层后visual单block替代LLM上层的PEFT分支，quality/参数取舍可核 |
| 2607.26598v1 | P | 5 | trajectory evidence更新procedural memory+stategraph，冻结tools/base context隔离harness演进 |
| 2607.26604v1 | P | 6 | Wiki builder edit由冻结navigator utility/regression评分，joint role policy保留与index闭环 |
| 2607.26608v1 | P | 6 | crossscale injection方向一阶选择性/二阶曲率，reasoning迁移≠perception整体继承 |

## A06 exact-v1完整题摘判断

| v1 ID | 准入 | 拟Total | 原文增量/具体排除 |
| --- | --- | --- | --- |
| 2607.26611v1 | P | 5 | same-user跨session歧义记忆gating与可执行成功/clarification分离 |
| 2607.26618v1 | P | 6 | expert纯度vsrouter对比的非对称prototype aggregation，LM MoE-LoRA任务干扰 |
| 2607.26627v1 | P | 6 | lossy verifier真实输出distribution与truncation baseline/overshoot failure，反证域深入 |
| 2607.26633v1 | P | 6 | mixed length GPU/real PNM分配与context growth无重算migration，代价需端到端 |
| 2607.26637v1 | P | 6 | agent组织filesystem省search而不增answer quality，growth/toolset混杂反证 |
| 2607.26643v1 | P | 5 | 组件定位exploitation/prior exploration/regression-bounded acceptance防skill过拟合 |
| 2607.26646v1 | P | 5 | trajectory-controlled panoramic video桥生成/重建与4step shortcut，simulation asset条件 |
| 2607.26647v1 | P | 5 | textaligned noise LP-SDS加mid-generation视觉诊断局部修正，成本/互作需核 |
| 2607.26648v1 | P | 6 | 同架构neuron交换/双向firing probe，recurrence活动floor与attention KVwall取舍 |
| 2607.26652v1 | N | - | AIBoM标准inventory/collector整合，未新增模型系统机制或可归因约束 |
| 2607.26654v1 | P | 6 | 120B受控2x2 constitutional midtraining内容/结构与postSFT/benignFT稳健性分离；安全深入 |
| 2607.26656v1 | P | 6 | CPG既inference evidence又persistentID reward verifier，warmstart tool-use支持边界 |
| 2607.26657v1 | P | 6 | future-generator多层计算蒸馏current encoder，deployment跳过generator，task梯度隔离 |
| 2607.26661v1 | P | 5 | lowcorpus NPU知识注入定位feasibility而非speed，stage-adaptive evolution对照 |
| 2607.26680v1 | N | - | 一般continuousRL risk-aware HPO，未给当前foundation/VLA具体系统链 |
| 2607.26688v1 | N | - | Nix/Apptainer经验栈复用成熟环境隔离，未新增AI特有机制或约束证据 |
| 2607.26694v1 | P | 5 | bounded multiscale memory/chunk-distilled streaming generator+upscaler，实时长video局部operatingpoint |
| 2607.26698v1 | N | - | cover song添加phoneme/lengthregulator条件，既有SVS模块迁场景无新一般机制 |
| 2607.26706v1 | P | 6 | early-only temporalcounterfactual与lateframe lower-bound恢复suppressed guidance |
| 2607.26710v1 | N | - | 电网co-schedule Agent应用/benchmark；未述相对约束优化的新模型/执行机制 |


## A07 exact-v1完整题摘判断

| v1 ID | 准入 | 拟Total | 原文增量/具体排除 |
| --- | --- | --- | --- |
| 2607.26712v1 | P | 6 | latent高相似不保action responsiveness，transitionseparation constraint与recoverability反证 |
| 2607.26722v1 | P | 5 | harness state-dependent历史evidence再校准与function-level anchor/roleintent search |
| 2607.26735v1 | P | 5 | prompt-only inverse不保结构，joint noise/prompt inversion及编辑优化条件 |
| 2607.26754v1 | P | 6 | game explicitstate/visual separatebranch jointprediction/独立目标保证mechanics非pixel质量 |
| 2607.26760v1 | P | 6 | backbone native persistent memory state与forwardonly frozenweight更新，midtrain objectives |
| 2607.26762v1 | P | 5 | relation geometry symmetry/lexical-context差异的跨causal/masked/diffusion实证 |
| 2607.26769v1 | P | 6 | visual action/rendered state/uptake分离与corruptedfeedback干预，finalanswer不诊断 |
| 2607.26773v1 | P | 6 | message presence/examplecontent/other-agent value可因果分解，aggregate不能证明latentcommunication |
| 2607.26775v1 | P | 6 | multi-axis pathindependence iff commute；RoPE-like唯一性显式symmetry等假设 |
| 2607.26784v1 | P | 6 | cross-task skill curation由discounted downstreamcredit训练，区别重试采样收益 |
| 2607.26787v1 | N | - | 一般factoredMDP causal abstraction/传统planning，无model-drivenfoundation具体链 |
| 2607.26789v1 | P | 6 | actionconditioned WM episodecalibrated执行介入+latencydeployable suffix，安全域深入 |
| 2607.26791v1 | P | 5 | postcompromise silentintrusion/verifiedremediation分离alerts，安全benchmark域深入 |
| 2607.26801v1 | N | - | 通用FL classifier relationtopology交换，未给foundation或AI系统新约束 |
| 2607.26807v1 | P | 6 | train kinematic clusters监督MoE router，inference观察蒸馏跨平台动作结构 |
| 2607.26819v1 | P | 5 | repo规则检索/ban/escalation与任务完成分离，具名安全授权域深入 |
| 2607.26820v1 | P | 6 | dual-scale history风险状态预测futurefailureturn，leadtime/FAR必要约束 |
| 2607.26825v1 | N | - | concept taxonomy与designaxis立场整理，尚无新的机制或设计反证 |
| 2607.26828v1 | P | 6 | realizedcost/remainingbudget进入frontier credit而非外部stop，理论counterexample；只algorithmic非Science应用 |
| 2607.26831v1 | P | 6 | 27语言非canonicaltokenization失效与fragmentation/multitoken LoRA反证，跨语言不保invariance |


## A08 exact-v1完整题摘判断

| v1 ID | 准入 | 拟Total | 原文增量/具体排除 |
| --- | --- | --- | --- |
| 2607.26845v1 | P | 6 | thinking提升value use却无UCB/Thompson探索shift，matcheduncertainty/decodercontrols |
| 2607.26849v1 | P | 6 | trustedref-free backdoormodel鉴别/triggerrecover与jailbreak机制差异，安全受影响域深入 |
| 2607.26860v1 | P | 6 | denoiser polynomialprojection识别moment+matrixfree AMFDconditional训练信号 |
| 2607.26862v1 | P | 6 | GRPO重复occurrence及importance ratio集中分布→response/token双重weight保持Passkcoverage |
| 2607.26865v1 | P | 6 | actionconvergence halt+perplexityclouddeferral联合episode LTT校准，reward/callcost约束 |
| 2607.26873v1 | P | 5 | openended TTRL archives/rubrics/policy共演化及verdictlikelihood reward，selfjudge边界 |
| 2607.26913v1 | P | 6 | staleverbalprior方向集中，定向removevs等范数orthogonal causal grounding反证 |
| 2607.26922v1 | P | 5 | 7B多agent格式/错误积累及selfrefine毁高baseaccuracy，简单策略budget/任务条件 |
| 2607.26924v1 | P | 6 | SIGReg marginalGaussian aliasmultitask→temporalresidual正则保clusterseparation，反证域深入 |
| 2607.26927v1 | N | - | RTOS EDF具体实现验证，非LLM/AIruntime调度机制 |
| 2607.26929v1 | P | 5 | sameevidence换causaltarget成对prompt+heldoutlinearreadout，测targetrelation非lexical |
| 2607.26935v1 | P | 5 | 三类browser分类signal实为Playwright absenceartifact，不证明agentreasoning；评价泛化边界 |
| 2607.26946v1 | N | - | Go policy/beliefhead+memory/gate组合，无当前foundation/VLA具体链或新一般机制 |
| 2607.26947v1 | P | 6 | projectorforgetting独立于LLMbackbone，distribution-triggeredexperts及anchor/router |
| 2607.26952v1 | N | - | 信用卡财务规则问答场景和PoT对比，未新增主线机制 |
| 2607.26977v1 | P | 5 | jointconstraints/不可行typedcause确定性oracle可执行性评估，syntheticknowledge边界 |
| 2607.26981v1 | P | 5 | invertedPsuccess/Pfailure signedbias及base-chatmatchedposttrain，unsignedcalibration漏倾向 |
| 2607.26985v1 | P | 5 | trajectorysymmetry admissibility与ego/exo homography保证robotreplay augmentation |
| 2607.26988v1 | P | 6 | 有限精度attentionmemory algebra→expressivity，numeric semantics/order和freewiring假设 |
| 2607.26991v1 | P | 6 | frozenVLA flow与offlineRLlatentvelocity合成，预测failure才steer防高success扰动 |


## A09 exact-v1完整题摘判断

| v1 ID | 准入 | 拟Total | 原文增量/具体排除 |
| --- | --- | --- | --- |
| 2607.26998v1 | P | 6 | trajectoryadaptive decoy artifacts验证/一致状态延展，security受影响域深入 |
| 2607.27000v1 | P | 5 | binaryperceptron finitetemperature freezing/OGP与finiteerrorgeneralization边界；非普遍LLM定律 |
| 2607.27017v1 | P | 6 | rawrecoverability证书后input-targetfactorial识别latent物理参数，预测不保留全部physics |
| 2607.27030v1 | P | 5 | pinnedrealCVE detectorblind严格rootcause匹配/四pass，能力与triagecost/数据限制分离 |
| 2607.27036v1 | P | 6 | video drift effective-rankcollapse/数据扩展不能修objective，representation regularizer反证 |
| 2607.27042v1 | P | 6 | two-sidedquadratic metric exactroundedmatrix由quartic降cubic，antidiagonalparallel数学机制 |
| 2607.27054v1 | P | 5 | heteroKD统一decorrelation破structure→confusionevidence/strength/adaptivecoeff对照 |
| 2607.27056v1 | P | 5 | heterogeneousmemory语义/episodic/pattern/trait分层，而非事实retrieval当userunderstanding |
| 2607.27069v1 | P | 6 | 视觉额外support与relationspecificresponse两estimand分责，正确不保imagecredit |
| 2607.27077v1 | P | 5 | 沿optimizationtrajectory tempering维equilibrium的EBM训练算法；只genmechanism非Science应用 |
| 2607.27080v1 | P | 6 | Write-Execute-Forget七checkpoint跨memory/harness/model矩阵，persist不等consequence/repair |
| 2607.27081v1 | P | 6 | aligned-compromised distributionrouting OPD减template mismatch且保skill，安全域深入 |
| 2607.27083v1 | P | 6 | ranking≠heterocost工具获取stop，gapweightedobjective Bayesaligned及liveutilitycost |
| 2607.27090v1 | P | 6 | perfactGPUKV connector+prerotationkeys再定位/precedingcontext编码，非jointprefill等价 |
| 2607.27092v1 | P | 5 | LM residual曲面skyfeature经LOO/flatleak对照，只representationprobe非astronomy应用 |
| 2607.27110v1 | P | 6 | longvideo低频energy drift→anchorlow/localhigh融合，无训练自anchoring边界 |
| 2607.27132v1 | N | - | structuredPOMDP stablequotient最小记忆传统planning，无foundation/LM具体链 |
| 2607.27134v1 | N | - | 作者/模型语言分布社会互动utility理论，未刻画LLM训练/表示/执行机制 |
| 2607.27136v1 | P | 5 | anchortripletglobal/弱对齐connectedlocal检索分工与pair/element contrastivesupervision |
| 2607.27138v1 | P | 6 | distributionallatentaction mean/var/相邻相关composition/reversal，freezeencoder jointflowpolicy |


## A10 exact-v1完整题摘判断

| v1 ID | 准入 | 拟Total | 原文增量/具体排除 |
| --- | --- | --- | --- |
| 2607.27145v1 | N | - | depth+detector几何predicate注入既有结构prompt，任务指标未给新机制或失效边界 |
| 2607.27146v1 | P | 6 | compiledreference/docs sourcefreeprogram环境，teacher轨迹SFT跨lifecycle transfer |
| 2607.27155v1 | P | 5 | office deliverablequality与humanlabor/valueweighted经济信号分离，coderubricverifier |
| 2607.27167v1 | P | 5 | binaryprobed spec先固定再synthesis，200instances/modelcontrolled解释设计取舍 |
| 2607.27177v1 | N | - | 传统AHT Bayesiancapability/planner，无LLM或foundation明确链 |
| 2607.27178v1 | P | 6 | matcheddata/objective/backbone densevlateinteraction跨未翻译语种迁移差异 |
| 2607.27180v1 | P | 6 | atomicintent→身体execution解耦隔离motorfault，测embodiedselfstate而非recognition |
| 2607.27187v1 | P | 6 | passivefiberphotonicCXLpool新topology，hardwareemulation/simulation分别界定KVcapacity |
| 2607.27191v1 | P | 6 | unpublishedAIresearch shadoweval由原作者评，engineering完不等research问题推进 |
| 2607.27201v1 | P | 5 | coupledphysicalmentalstate/targetpartialobservation transition显式化，storydataset限定 |
| 2607.27203v1 | N | - | 一般continuousRL pretrainedQ与finetunepolicy mismatch，未给当前foundation/VLA具体链 |
| 2607.27205v1 | P | 6 | 独立V/L轻量双向融合直接A替代LLM中心接口，compactVLA latency/quality取舍 |

## A11 官方分类相关标题有界补检差额39（待sole校准）

校准：sole R13读38非DUP AB、26818复用；26390因作者实际安全复现FN恢复P6（R13），其余9N方向成立，27179理由已纠。原28潜P＋26390仍只是贡献层，不以工作量缩池。DATE A11逐项复算有13跨BJT界，其中9P（26071/26072/26075/26094/26099/26102/26117/26119/26120）资格待定点原件；不把submitted日当公开或强设same lower。

来自官方2026-07分类列表的本窗相关标题补检，精确DOI registered日包络只作日期线索；宽NAV非逐项队列。列表实际CL1833、LG4096（0/2000/4000）、AI4740（0/2000/4000）、CV2974（0/2000）、RO1177、DC352、AR211、PL157、OS27、PF89、IR439、MA314；unique11489仅NAV、DC窗交424亦非候选分母。相关/含糊题名另取exact-v1完整题摘39，原件`RAW_exactAB_EXTRA_20261115.gz`，作者已实读。题名明确领域应用、传统控制/规划不扩池。P仍待证据/日期/去重；5=2+1+2，6=2+2+2。

| v1 ID | 准入 | 拟Total | 原文增量/具体排除 |
| --- | --- | --- | --- |
| 2607.26062v1 | N | - | intellectually-disabled人物故事的bias测量与GPTjudge，未给新模型机制或评价控制，非因少数群体题材排除 |
| 2607.26067v1 | N | - | 32arithmetic题与770学生的learner-misconception测量，不足外推通用LLM task difficulty评价，不因人口小排除；same sole A11校准 |
| 2607.26070v1 | N | - | SimpleWikiSearch可运行offline环境不等新执行算法或被测评价盲区 |
| 2607.26071v1 | P | 5 | GuidedRAG先semantic KB selection再检索，改变多库搜索空间/费用选择 |
| 2607.26072v1 | P | 5 | IFCMemoryBench分live query/memory143tasks19projects4016sessions，ingestion/retrieval/utilization分工错位，不只BIM分数 |
| 2607.26075v1 | P | 5 | IDPAutoOpt对skills与raw source access控制可能界定harness/模型阈值，非行业成功率本身 |
| 2607.26094v1 | P | 6 | MeRLa meta reward shaping与policy-invariance明确条件，改变reward设计 |
| 2607.26099v1 | P | 6 | Lilith训练anchor向未见inference family迁移backdoor，representation/security域深入 |
| 2607.26102v1 | P | 5 | RAFS非补偿trace/answer双轴诊断可核评价设计；preregistered不冒实测性能 |
| 2607.26108v1 | N | - | Two2Four人体转四足动画conditioning/inpainting应用，未给当前foundation/VLA新机制或真实机器人链 |
| 2607.26117v1 | P | 6 | blind resampling与self-repair按attempt配平、placebo anchoring反证，改变修复harness选择 |
| 2607.26119v1 | P | 5 | RL/SFT probe及mean ablation区分representation可用性，不只accuracy排序 |
| 2607.26120v1 | P | 6 | Werewolf角色内objective shift与public cheap-talk concealment，coordination安全域深入 |
| 2607.26244v1 | P | 6 | semantic guidance/context perturbation控制分开，representation存在不等有效消费 |
| 2607.26285v1 | P | 6 | DGC diffusion schedule/localKL理论条件，改变guidance时序选择 |
| 2607.26315v1 | P | 5 | MoMo时空action tokenizer/continuous motion mode跨任务组合 |
| 2607.26390v1 | P待定点核 | 6 | sole在v1 Fig1/§1发现作者实际replicate Copilot两轮DBdebug后读/试改.env违反配置access restriction，原taxonomy-only排除遗漏该反证；只核配置→实际tool-effect失配，不冒446帖全复现 |
| 2607.26428v1 | P | 5 | ExistenceField diffusion continuous presence表达可变cardinality，改变固定slot约束 |
| 2607.26434v1 | P | 5 | >50ms actuator delay下time-aware POMDP policy，实际具身控制约束非所有低成本机器人 |
| 2607.26553v1 | N | - | ThinkOmni当前题摘是audio-forgery领域成熟modal alignment/multitask loss组合与领域分数，未给主线新机制或评价边界；same sole A11校准 |
| 2607.26591v1 | N | - | MultiFixer coordinator/proposer/toolcontext/two-stage refine多hunk流程，题摘无新执行协议或可归因通用边界 |
| 2607.26600v1 | P | 5 | JEPA-Depth masked DINO prediction+photometric loss，train-only predictor使infer graph不变分支 |
| 2607.26645v1 | P | 6 | FPSGen独立BEV point source隔离partial-scan train-infer偏差与teacher/student OT straightening |
| 2607.26723v1 | P | 6 | FARI low-curvature inversion/external-distortion主导反证→1step/advLoRA watermark，安全域深入 |
| 2607.26770v1 | P | 6 | VisionTLAction coordinate-free temporal-logic goal/image crossattention、K256/1024 success-cost，不需oracle geometry |
| 2607.26777v1 | P | 6 | CodeSpec双可执行architecture/behavior specs形成runtime verification完整性链 |
| 2607.26809v1 | P | 5 | HERO零demo分层收集/整合复用policy，需核更新机制而非流程组合 |
| 2607.26818v1 | P→DUP待有效层 | 6 | Ripple streaming AV memory；Jul30已有精确ID，先确认有效同事件，不重列/移日期 |
| 2607.26836v1 | P | 6 | HalluProp prehoc role/task semantic risk与topology NoisyOR传播，独立假设非因果认证 |
| 2607.26853v1 | P | 5 | SAE persona features跨情境intervention，区分descriptive profile/可控行为，非真人格测量 |
| 2607.26899v1 | P | 5 | 随机AI ideation/refinement对individual/collective diversity反向效果，限定人群任务的交互选择 |
| 2607.26910v1 | P | 5 | CinemaTraj scenegraph/parametric camera轨迹约束优化，需核新约束分工而非单场景数字 |
| 2607.26928v1 | P | 5 | LatentIM selection/realization干预分开speech act控制与表面生成 |
| 2607.26933v1 | N | - | generic classifier联邦backdoor defense未建LM/foundation/VLA具体链；安全N独核 |
| 2607.26937v1 | P | 6 | VITALRAG canonical code object稳定identity/semantic companion分责，budget下覆盖检索机制 |
| 2607.26953v1 | N | - | Reliability Assurance Intelligence/context capsule概念架构，成熟assurance属性改名未给新执行机制/控制证据 |
| 2607.27023v1 | P | 6 | BayesAME adaptive coreset uncertainty/auto-stop与ability joint prior，eval budget/历史相关利用 |
| 2607.27169v1 | P | 6 | diffusion proposal对exact solver random multistart配平polish，coupled/highdim收益成立条件 |
| 2607.27179v1 | N | - | AI teammate belonging/沟通测量未给本项目新的执行/oversight机制或受控工程选择；2human+AI对3human是随机研究处理本身，不据此泛称设计失效，不因社会人群实验整体排除 |

## A12 后到具名资格/版本差额（非改判缩池）

- 26071 GuidedRAG：same sole R33独核更早正式同core。官方[TScIT45 programme/proceedings](https://sites.google.com/utwente.nl/45twentestudentconference/programme-and-proceedings_1)两处同题链接公开Drive全文，`RAW_twente_programme`、`RAW_guidedrag_drive`14pp、`RAW_guidedrag_v1_pdf`13pp。旧PDF p1为UniversityTwente正式TScIT45 July3 2026出版/版权notice，非仅会期或Jun26编译元数据；不声称精确online首发时刻或Jul3 BJT自然日首次。作者实际比全部45 non-equal opcodes、wordratio .956754（sole未归一header为.9560008同层）：加两导师为作者/affiliation、删ack/AIstatement/rights/footer、删旧ARLtR数据生成图/背景、图OCR重排/换行/附录页字母，核心selection/steering与主要机制/结果数值不变。本窗不新增同core论文，留更早正式归属恢复线索，不冒旧有效DUP，不继续其Methods。
- 26117具名repo：`RAW_retry_repo`当前public、created Jul20不单独证明当时public；`RAW_retry_releases=[]`。`RAW_retry_early_body_commits`定位Jul25 head `b4056ce7dcb3d925099e45b1f45fcbd669fac062`完整body，`RAW_retry_early_body`27535B；`RAW_retry_exactsrc`85549B tar仅main.tex31336chars，按section到bib机械wordratio .928845，未把未完全归一内容称逐字同。该head Actions `total_count=0`，无release/公开deploy时间锚，commit日期与当前公开状态不合成历史公开日；不因看到早source自动定Jul25首发。此路径的身份/日期取得范围保留，arxiv earliest→registered仍跨日，不授本窗候选。
- 26072具名Zenodo20543002实际解析为BayesProp软件20545040、June4公开，是论文引用非本论文artifact，不能移用其日期。26094/26099/26102精确题名定点检索回arxiv/索引，未恢复目标自然日primary公告；搜索Published/提交日期均不替代联合包络，尚不授当窗资格。没有新具名原路径时不建立全作者/全渠道无限请求。
- 26935具名NEAgentsDay官方当前程序与其repo main（pushed May12）仅同题/作者span，无对应fullpaper链接；May08会期不等全文public。26120具名immutable OpenReview PDF `79f7399ab7a45f87215ab90eec82cbbac87dea9d.pdf`实际HTTP403，原forum/API已challenge/403，不解challenge或绕过。26119早Pages仅abstract已核，完整paper指向具名受阻OpenReview。三家族必要早正文/公开日期层仍精确保留，不声称无更早正文、旧有效DUP或当窗已定；仅恢复该具名paper/date即可重开。

- 26313：E09保留有效技术层；same sole R15独核public V1.0于BJTJul29、immutablehead d5f6b…同exact-v1完整body与宏，Jul30仅arxiv posting，无新technicalevent，窗外恢复线索不冒旧日已审DUP。
- 26723 FARI：[官方ICLR2026出版页](https://proceedings.iclr.cc/paper_files/paper/2026/hash/dad66bb085bab14fbca07cfa4271f00b-Abstract-Conference.html) meta `citation_publication_date=2026-04-20`；RAW_fari_iclr与官方Paper PDF22pp、arxiv v1 PDF22pp已实际恢复。作者只作身份差额比较，去header/page/空白后文本相似.9972123，全部差额是approximately/代码链接/复现说明/换行脚注，未见机制/评价变化。因此本窗不新增同core论文，不评分，不因窗口外而声称技术已充分审。新代码链接可追自身artifact，不由availability自动变新模型机制。普通日期恢复已闭，待sole独核此身份层。
- 26398 SGFlow：[官方ICLR2026出版页](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f535fbd110d5b460c9955bde27b548bb-Abstract-Conference.html) meta同2026-04-20；RAW_sgflow_iclr_pdf21pp与arxiv exact-v1 PDF23pp实际差额不只是改名：新增B2 Gaussian no-stopgrad Meanflow counterexample，B3 forward/reverse PDE修正，以及表格语义/结果条件化。故旧SGFlow机制不冒Jul30首次；当窗重要修订的实际差额继续受影响域核，不以旧body整体排除、不重全版本/全部旧证明。本窗唯一family、不重复评分，原拟Total6仍待按真正修订命题限定。
- A11九潜P跨BJT界：26071/26072/26075/26094/26099/26102/26117/26119/26120，原DC+Atom共同约束有效但不能截取Jul30。官方日路径`/list/cs.CL/2026-07-30?show=2000`实际HTTP400；官方月列表只有月heading/无日字段，不假冒日公告。精确currentabs均已读history/Comments；26119/26120有更早venue具名线索，定点恢复中。无正文贡献的4个cross N不额外造日期请求。
- OpenReview具名forum与API原件当前403/verification challenge；不解challenge、不换入口绕过。独立ICLR publisher与作者公开artifact仅支持各自身份/日期，不泛充OpenReview覆盖。26119作者repo January immutablehead/index仅已核abstract，不足冒完整早paper；26935具名NEAgentsDay页/对应repo仅title span，会期May08不单独等该文公开。same sole R47已核上述具名路径的有界停止，后到实际完整paper/date才重开，不无限搜索。
- 26075 IDPAutoOpt所引`getomni-ai/benchmark`普通repo/API/README/release原件已恢复：`RAW_idp_repo`当前public、created2024-12-16/pushed2025-10-21，`RAW_idp_release=[]`，`RAW_idp_readme` immutable blob `ec060f9f5aafb484ce0b384a75c55292f4488e8e`实际为OmniOCRBenchmark/JSON抽取与2025年OCR结果，不是IDPAutoOpt paper artifact。不得把引用基准的日期移用为本文首次公开；原arxiv跨日资格保持隔离，不新增全作者请求。
- 26339 RAGuard当前普通repo/README/commit路径已核：`RAW_raguard_commits`唯一head `f5c7e474266a8cd5b6e10e675011f67741ab6c1d` commit2026-07-28T20:08:07Z、message“Initial public release”；当前repo created/pushed与commit/message不独立证明当时已public。`RAW_raguard_readme` blob `6f4f85c59014822386e779d83a3a7a1e09327658`同题/机制与NeurIPS2025 Bibtex，但无早完整paper/dated release，tree无PDF/TeX。具名OpenReview `onh7sLJ1kl`/immutable `f7bd…`必要早body仍403/challenge，不绕行；当前README多seed/BEIR说法不回灌精确v1。该早body关系不明，不能先作确定当窗候选或Books；只需正常可用的早完整稿+实际公开日期/差额重开。

日期资格尾最终采用R47及上述两个正常路径结果：26071/26313/26723更早同core已闭（非冒旧有效DUP）；其余八cross潜P与26935/26339具名早body，共十家族资格隔离。SGFlow重要修订已在E40/R25受影响域完成，非日期待办。以上原“恢复中/待sole”仅保留历史过程，不覆盖这些后到实际停止与验收，不再遗普通日期动作。

最终评分逐项核A02–A11与实际E01–123：26646/E52、26661/E56、26819/E69、26928/E120均原拟5，证据记录误套2+2+2已恢复2+1+2=5；未提供新跨系统边界增量，不因多读或Only抬Reach。26845/E72原拟6在实际证据后为2+1+2=5：拟采只有first-choice对既有证据利用与采新证据的有限测量反侧，不授所宣Thompson/探索机制，Reach收窄单局部行为设置；不是因费时降分/排除，候选仍保留。26694/E57已按R34恢复5。SGFlow/E40重要修订3+1+2=6按唯一家族，不重复旧方法评分。

## 最终Report真实完成保存与作者QA

same sole R56 DAY通过后实际生成完成态；首次当前V3发现冻结候选档案字段、Google Pubs拆行ID、重要修订评分单元格及终态/复核字面格式问题，均在本Report修复，没有改旧33日期/评分或校验器。SGFlow表只重要修订/不重复评分，内部6是该唯一family已验审阅依据；120新数字评分＝55项5/65项6，加该修订才是55/66的121证据路由。§6实际独读196＋有效DUP复用15，未冒211全新读。无后到技术重审、未行政重存Books。

真实完成SAVE：2026-11-15T03:21:49.079451+08:00，1057行/248448B，SHA256 `8c66de77dda0bbd2c127f3b19483adf0a139be8127cc29e628b488b2f36cef79`。作者已按磁盘顺序完整实读1–95/96–211/212–390/391–554/555–675/676–796/797–918/919–1057行；末次仅具体表贡献措辞/已核域标签、`</think>`显示、§6评分口径与Hunyuan路径去错误短anchor，均实际回读，未动旧§4。全稿154唯一候选，新121日期均Jul30；旧33完整行同序/各一次、原小时窗与整个旧§4含heading42753B连续一次。Baseline SHA仍ac0ba285f49c826371d47b25133dabffd3b6bcf0de864f26698c2e0ea09a06d8。

QA实际输出：当前V3 exit0；49本地引用missing0；154唯一URL/121新增无内部重复；按精确新增ID对其他2026既有Daily候选行仅身份定点检索命中0，不读其他日技术。限定Report/本_sources/Ch29/Ch49 working与cached diffcheck exit0；七本人文本no-index对/dev/null whitespace warnings0（exit1仅有真实内容，非假冒exit0）。三来源片/十资格/三中心H仍隔离；普通研究/待写/POST/held0。现交同一sole实际FINAL，仅核真实完成保存差额，不由作者预签。
