# Daily Research — 2026-11-19

**规范：** V3
**窗口：** 2026-11-18 ～ 2026-11-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-20T10:59:28+08:00

## 1. 结论

本次55个准入家族（49 arXiv、5 OpenAI、1 Moonshot）均已闭合必要证据与Books判断：32项整合（实际写后通过）、9项已有覆盖、14项仅报告；root R88日级独立验收通过。普通发现/证据/Books待办为零，已停止新发现。5～6分先标准，只有实际确认知识gap或设计反证的采用域局部加深，不默认全篇/所有版本深入。

初步系统线索是将TP局部输出保留为残差流写回，而非立即合并，以及利用特定K/V代数关系压缩实际paged cache。它们的收益受到初始化、collective成本、page allocator和可承载batch约束；本文不把摘要数字视为复现或普遍性能结论。

## 2. 来源覆盖

本次原件与请求元数据在[本日来源目录](../_sources/daily-20261119/)，访问均晚于本窗结束；当前安全正常入口/主题筛选停止范围见[SOURCES](../_sources/daily-20261119/SOURCES.md)，不将目录缺日级属性记为全机构零事件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research HTTP403已用官方RSS15条到Nov16与web原文恢复；本窗7条Nov18加GPT6.2的UTCNov17/BJTNov18事件，5P/3N，必要/Books已独核 | 已检查 | 限该官方RSS切片；card原Nov17无zone不另计事件，不授全站无遗漏 |
| SRC-ANTHROPIC | Research当前most recent到Nov17/16/13及Oct；未见Nov18条目 | 已检查 | 限此官方列表，不授全站无遗漏 |
| SRC-GOOGLE-AI | DeepMind research/news首屏10个November身份与October边界；Research Blog page1最新Nov13，12条到Oct14；Neon/Genie Nov18正文及对应card/overview已读，具体准入N经独立核 | 受阻 | Google Pubs年度列表无可靠日级公开日期，不授该目录日级完整性；Neon未公开安全细节隔离，见§5 |
| SRC-META-AI | 正常内置浏览器Research→Spark1.3 Sep2原文→research.meta.ai；Latest18条Nov9/6后Oct28～Apr8，无分页，详见[记录](../_sources/daily-20261119/META_BROWSER.md) | 已检查 | 此MSL目录切片无Nov18可见条目；FAIR/SAM/DINO无完整日级目录，不授全Meta历史无遗漏 |
| SRC-QWEN | 正常官方article API共41条，实际extra.date唯一Nov条目Qwen4-Max Nov16 | 已检查 | 限目录当前公开记录，不授所有repo历史覆盖 |
| SRC-DEEPSEEK | 官网与news当前动态最新Sep10、研究索引最新Jun24，首屏有更旧边界 | 已检查 | 无具名Nov18线索 |
| SRC-MOONSHOT | 正常kimi Blog全部研究最新Oct24；org page1 44仓只导航；kimi-code release page1 per_page100覆盖Jun4～Nov19，落窗1个Nov18 canary；必要实现R48、具体Only R57已核 | 已检查 | continue的PR描述与target语义冲突不作正面采用；仅精确发行事实，未扫无关普通PR或作本地复现 |
| SRC-TENCENT-HUNYUAN | 既有平台Stop仍有效，本次未重试或绕行 | 受阻 | 未授本窗覆盖；待Stop解除且官方Research全部列表可正常检查时定点恢复 |
| SRC-ZAI | Research按时间首屏15条2026Aug26至2025Dec9；release最新Aug26 | 已检查 | 不以普通release空白证明所有commit史 |
| SRC-BYTEDANCE-SEED | research最新blog Nov9；public_papers页1 20/278条，到Aug6，最新Oct25，按Newest→oldest | 已检查 | 限这两个正常列表 |
| SRC-BAIDU-ERNIE | 指定blog跳官网，正常Research All列表Featured Nov11，随后Nov9/5至2025Jun，窗口前停止 | 已检查 | 限此正常有序列表 |
| SRC-XIAOMI-MIMO | 首页Paper8条最新Jun29；15Blog导航逐身份日期原件与本日路由元数据，首项Sep27/Humanities2025Dec19均窗前 | 已检查 | 仅当前正常首页/路由切片；ND custom/iframe按后窗精确原件日期限定，未继承别日技术判断 |
| SRC-MINIMAX | 中英文blog最新Nov10后Oct22；Agent techblog最新Nov17/Nov5后Oct29 | 已检查 | 目录中无本窗条目，不扩普通产品PR |
| SRC-ARXIV | CL及LG/AI/DC/CV/RO/AR/PL/OS/PF/IR/MA官方Nov18完整区段按主题/相关标题补检；原24＋后续24＋最后21705共49P，必要/Books均独核 | 已检查 | 限daily主题与具名标题语义筛选；213宽匹配仅导航，非全arXiv所有条目逐篇审；21702具体前置N，无新增分类扫掠 |

## 3. 候选与判断

以下55个准入家族均已闭必要证据/Books。arXiv归属由对应官方Wed18Nov公开区段支持，不把提交时刻当首公开；21705为最后具名线索，21702前置N不列候选。准入链见[第一批](../_sources/daily-20261119/ADMISSION.md)及[后续与两条线索](../_sources/daily-20261119/ADMISSION2.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [What Does a Bias Head Measure?](https://arxiv.org/abs/2611.23218) | 2026-11-18 | 选头统计的prompt/label共线限制bias定位解释；3+1+2=6 | 深入完成 | 整合：MODEL-MULTI-HEAD-ATTENTION，[Ch15](../../../../books/part-02-model/15-multi-head-attention.md) |
| [Structure–Residual Inductive Biases](https://arxiv.org/abs/2611.23197) | 2026-11-18 | 边界carrier与谱正则分离结构/残差，比较其层深偏好；2+1+2=5 | 深入完成 | 整合：TRAIN-PRETRAINING，[Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [TPHC](https://arxiv.org/abs/2611.23026) | 2026-11-18 | TP shard独立read/write mixture作为残差多样性资源；2+2+2=6 | 深入完成 | 整合：MODEL-TRANSFORMER-LAYER，[Ch17](../../../../books/part-02-model/17-transformer-layer.md#多流混合还要保留哪些几何约束) |
| [When Passing Checks Do Not Establish Completion](https://arxiv.org/abs/2611.22835) | 2026-11-18 | 同PASS签名不能分辨write/cleanup见证与显式flush履约；2+2+2=6 | 深入完成 | 整合：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md#verifier-evidence-必须绑定生成它的-exact-code-state) |
| [StitchRAG](https://arxiv.org/abs/2611.22766) | 2026-11-18 | utility预算、anchor抽句和diffusion stitching的质量/预算取舍，未预授证据保真；2+1+2=5 | 标准完成 | 仅报告：所测QA的质量/额外调用工作点，未证明语义保真或真实硬件最优预算 |
| [RISA](https://arxiv.org/abs/2611.22191) | 2026-11-18 | block内共享读取计划与exact recovery tiers分离保存和读取；2+2+2=6 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#双向更新会撤销共享-prefix-永远不可变的前提) |
| [Storing the Gemma 4 K=V Cache Once](https://arxiv.org/abs/2611.23035) | 2026-11-18 | 重叠strided views保留kernel并压特定模型KV，检验容量/step速度分离；2+2+2=6 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩表示从少存条目到降低每条记录的成本) |
| [DNeo](https://arxiv.org/abs/2611.21925) | 2026-11-18 | target feature encoding与rejection memory改变并行draft质量/成本取舍；2+1+2=5 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#draft-capacity-可以借用-target-feature但不能借走-commit-authority) |
| [SPICE](https://arxiv.org/abs/2611.23053) | 2026-11-18 | 稀疏parameter gossip/error feedback支撑变peer邻域通信与质量取舍；2+2+2=6 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [XM-Sparse](https://arxiv.org/abs/2611.22280) | 2026-11-18 | KV/index访问模式分别流水，区分memory pool容量与I/O机制；2+2+2=6 | 深入完成 | 整合：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [TAILROLL](https://arxiv.org/abs/2611.22206) | 2026-11-18 | chunk迁移/re-prefill与GRPO sufficiency termination处理长尾而非平均负载；2+2+2=6 | 标准完成 | 仅报告：有限迁移/尾部调度工作点；termination的loss支持原文不一致，不写通用训练配方 |
| [CodeReel](https://arxiv.org/abs/2611.22967) | 2026-11-18 | drawing-command frame identity与check/render调度的CPU/wait取舍；2+2+2=6 | 深入完成 | 整合：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [SpecSearch](https://arxiv.org/abs/2611.22296) | 2026-11-18 | 硬件/负载约束联合选draft长度/precision/策略并核跨GPU预测；2+2+2=6 | 标准完成 | 已有覆盖：INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) |
| [LaFlash](https://arxiv.org/abs/2611.22746) | 2026-11-18 | active/dormant状态放大与QLC物理布局/耐久协同；2+2+2=6 | 深入完成 | 整合：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Manufacturing Differential Sparsity](https://arxiv.org/abs/2611.22483) | 2026-11-18 | planner采样主动制造差分bit稀疏并供硬件调度，联合核规划质量；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Chimera](https://arxiv.org/abs/2611.21677) | 2026-11-18 | 多die HBM代理端口/分层expert与资源模型联合约束decode布局；2+2+2=6 | 深入完成 | 整合：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [How well does graph superoptimization transfer?](https://arxiv.org/abs/2611.22844) | 2026-11-18 | 可移植graph不等可移植优化空间，Ascend迁移形状回退反证；3+1+2=6 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#generated-kernel-必须先进入-typed-schedule-ir) |
| [Computed Permutation Trellis Coding](https://arxiv.org/abs/2611.22019) | 2026-11-18 | 双乘法/64B表的trellis decoder比较多bit失真与硬件执行成本；2+2+2=6 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [HyCoInfer](https://arxiv.org/abs/2611.22086) | 2026-11-18 | GPU/FPGA PD跨WAN调度与RVQ/流水需联合核链路和质量；2+2+2=6 | 深入完成 | 整合：INFER-PD-DISAGGREGATION，[Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [Beyond Bitwidth](https://arxiv.org/abs/2611.21974) | 2026-11-18 | native packed模块核验/持出失败与activation混杂限制精度分配归因；3+2+2=7 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [The Kernel Reality Check](https://arxiv.org/abs/2611.22947) | 2026-11-18 | 现代Flash基线与统一distill拆开线性attention质量和真实成本瓶颈；3+2+2=7 | 深入完成 | 整合：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md#有限核的误差访问与执行) |
| [Spool](https://arxiv.org/abs/2611.23228) | 2026-11-18 | affine per-frame transforms可组合移除过期frame，分层exact非全模型遗忘；2+2+2=6 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Readie](https://arxiv.org/abs/2611.22171) | 2026-11-18 | 同storage预算下学习小型snapshot集合覆盖启动依赖；2+2+2=6 | 深入完成 | 整合：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [Context Has a Price](https://arxiv.org/abs/2611.22238) | 2026-11-18 | cache计价/行为补偿/并发prefix污染改变context优化成本解释；3+2+2=7 | 深入完成 | 整合：AGENT-CONTEXT，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [Inside the Codex sandbox](https://openai.com/index/inside-the-codex-sandbox/) | 2026-11-18 | OS进程树隔离不自动覆盖独立工具服务，launch-time路径与loopback界改变权限判断；2+2+2=6 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#执行环境与生命周期假设内层可能失陷再检查外围边界) |
| [Managing frontier AI risk](https://openai.com/index/managing-frontier-ai-risk/) | 2026-11-18 | job登记/engine授权撤销可停止推理而非所有effect，缓存窗口需分责；2+2+2=6 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#可用性也需要模型外的停止权) |
| [Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier/) | 2026-11-18 | 任务选择、harness账单变化与非随机自报限制研究加速解释；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [Advancing chip design with our models](https://openai.com/index/advancing-chip-design-with-our-models/) | 2026-11-18 | 允许省略的spec与面积/估频评分条件限制硬件优化能力比较；2+1+2=5 | 标准完成 | 仅报告：本次RISC-V评价合同的受限反侧，非通用EDA机制 |
| [Introducing GPT-6.2 Astra and Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/) | 2026-11-18 | 缺文件/坏搜索工具时阻碍披露反退且prompt干预不跨directAPI，需独验透明度；2+2+2=6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Kimi Code canary](https://github.com/MoonshotAI/kimi-code/releases) | 2026-11-18 | v1路由/协议字段、取消与ACP稳定绑定的版本兼容边界；2+1+2=5 | 标准完成 | 仅报告：精确canary升级事实，continue描述与target冲突不采用 |
| [FastFrames](https://arxiv.org/abs/2611.23226v1) | 2026-11-18 | 像素因果读出与noisy KV修补是不同近似消费者；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [π4](https://arxiv.org/abs/2611.23144v1) | 2026-11-18 | correspondence消费自身预测表面以构造一致，非几何真值；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Transfer Once, Ask Locally](https://arxiv.org/abs/2611.23085v1) | 2026-11-18 | 预query覆盖选择保原embedding，分开一次传输与多问成本；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [When Anchors Shift the Target](https://arxiv.org/abs/2611.23038v1) | 2026-11-18 | 指定二次族内正target与负曲率要求分离；2+1+3=6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [M3OPD-Reasoner](https://arxiv.org/abs/2611.23034v1) | 2026-11-18 | 同prompts分teacher蒸馏再MixRL的有限阶段比较；2+2+2=6 | 标准完成 | 仅报告：配套三域recipe，未配平总teacher/rollout预算，不授通用阶段顺序 |
| [Larger Guidance Scale Repairs T2V](https://arxiv.org/abs/2611.23025v1) | 2026-11-18 | 修复/诱发损害分母与跨模型CFG反转，限定修复策略；3+1+2=6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [SpikWM](https://arxiv.org/abs/2611.22981v1) | 2026-11-18 | 脉冲输入消歧及有限context状态与规划全费用比较；2+1+2=5 | 标准完成 | 仅报告：局部架构/估计算术能耗，完整规划未胜LeWM，不外推硬件路线 |
| [HiT](https://arxiv.org/abs/2611.22962v1) | 2026-11-18 | 动态group/readback及跨设备平均预算不同于逐例硬限；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Invoker-Render](https://arxiv.org/abs/2611.22925v1) | 2026-11-18 | 因果适配→少步→自产history训练与稳态交付分责；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；仅精确v1 |
| [Beyond Co-Generation](https://arxiv.org/abs/2611.22857v1) | 2026-11-18 | 同prompt重配基线剥离共同遵文与内生音画协调；3+1+2=6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [PanoEvo](https://arxiv.org/abs/2611.22733v1) | 2026-11-18 | 全方向先演化与受视角renderer分责，不授任意action闭环；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [LoopZip](https://arxiv.org/abs/2611.22728v1) | 2026-11-18 | 同共享block两调用联合选择/value补偿，第二次修正后压短；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [PCRG](https://arxiv.org/abs/2611.22717v1) | 2026-11-18 | reference冗余候选与条件重要性分配keep/cache/prune，核冻结近似；2+2+2=6 | 标准完成 | 仅报告：单H3蒸馏INT8启发式三tier与保真工作点，不授跨模型稳定无损条件 |
| [VSpark](https://arxiv.org/abs/2611.22666v1) | 2026-11-18 | 动作token严格接受、被拒continuation须在corrected prefix重验；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)及INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Lost in Read-out](https://arxiv.org/abs/2611.22564v1) | 2026-11-18 | 近常gate末neuron干预分离质量可读与实际回答，受问法/域限制；3+1+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [CURE](https://arxiv.org/abs/2611.22561v1) | 2026-11-18 | 行为support与utility误差分辨重权、rollout及新增真实数据的适用界；2+2+2=6 | 标准完成 | 仅报告：受控support下有限诊断/调度，未授正式概率证书或通用干预顺序 |
| [InertialWorld](https://arxiv.org/abs/2611.22314v1) | 2026-11-18 | action移运canonical区域载荷，再以自身预测写回dense/carrier state；2+2+2=6 | 标准完成 | 仅报告：双视状态/多aux配套，未分离通用何时优于单map的采用条件 |
| [DWD](https://arxiv.org/abs/2611.22287v1) | 2026-11-18 | 保denoiseanchor并另训正末time像素head，分开轨迹与像素目标；2+2+2=6 | 标准完成 | 仅报告：适配末主干/heads的有限质量费用工作点，非无训练/精确轨迹替换 |
| [BATMoS](https://arxiv.org/abs/2611.22028v1) | 2026-11-18 | 固定samplerupdates重分CFG分支与内部feature复用两种预算；2+1+2=5 | 标准完成 | 仅报告：单模型12轨迹排名与有损预算工作点，秒数为模型估计非实测 |
| [Sketch, Don’t Paint](https://arxiv.org/abs/2611.21812v1) | 2026-11-18 | 固定prethought渲染干预分离视觉思维实际贡献和像素费用；3+1+2=6 | 标准完成 | 仅报告：任务/模型特定tier与sketchvote，无普遍步数/更快保证 |
| [EyeHeight](https://arxiv.org/abs/2611.21782v1) | 2026-11-18 | 恒高命令/仍在context初帧不保推断高度，localfloor/globalgeometry可分裂；3+1+2=6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Scaling Laws for Vision-Language Fusion](https://arxiv.org/abs/2611.22351v1) | 2026-11-18 | 训练fusion时刻/模态预算下base与competition分解，captionloss不代视觉下游；2+1+3=6 | 标准完成 | 仅报告：拟合和有限曝光时序，不授通用常数或earlyfusion最优配方 |
| [Executable Perceptual Memory](https://arxiv.org/abs/2611.22294v1) | 2026-11-18 | memory推进进入reward学习，显式读出绑定本transition而非nextwrite；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [VisHead-Spec](https://arxiv.org/abs/2611.21839v1) | 2026-11-18 | 静态少量KVhead读视觉context，验draft接受与并发计算取舍；2+2+2=6 | 标准完成 | 仅报告：单target/有限批量与配套训练工作点，非通用head选择规则 |
| [Disambiguating Moral Circuits and Moral Features](https://arxiv.org/abs/2611.21705v1) | 2026-11-18 | 同cue/非moralnorm控制分开一般规范评价、cuefeatures与latent类别；2+1+2=5 | 标准完成 | 已有覆盖：MODEL-MULTI-HEAD-ATTENTION，[Ch15](../../../../books/part-02-model/15-multi-head-attention.md) |

## 4. 证据与知识整合

### [TPHC](https://arxiv.org/abs/2611.23026)

精确v1，§3/4与Tables1～3、Limitations已读，[证据笔记](../_sources/daily-20261119/EVIDENCE.md)。质量训练只1.1B/100B SlimPajama，8B仅成本试验；grouped write/read与初始化、稀疏更新共同起作用，不能单独归因。H20/TP4/batch1/seq2048下8B sharded TPHC4训练较mHC4慢约9%，1.1B可达27%开销；不能转述为所有尺度均廉价。MoE expert parallel不受当前实现支持。现有Ch17承载mHC/xHC但没有TP shard自身成为多写回源的分支；本次在该owner有限补两段，保留旧分支与成本条件，root R7实际写后通过。

### [When Passing Checks Do Not Establish Completion](https://arxiv.org/abs/2611.22835)

v1 §II～IV。有限同patch的Django13516反例显示canonical PASS可由write或cleanup旧事件满足而非显式flush操作；reset和write-only sink对照分离及时转发与兼容性回归。Ch81原有exact-code identity尚未承载操作/生命周期归属，本次仅在该处补差额，不将单问题扩为一般错误率或诊断工具优势；root R7实际写后通过。

### [RISA](https://arxiv.org/abs/2611.22191)

v1 §3～5/Tables1～3标准必要见[证据笔记](../_sources/daily-20261119/EVIDENCE.md)。保存exact GPU历史不等无损attention，成本是更多存储换更少重复读；固定dense trajectory吞吐和48题native任务证据不能互相替代。现Ch45已有LoSA输出缓存，本次有限加深采用域并补“只复用地址plan、历史保留/访问分责”，不重复生成范式owner。root R13实际写后通过。

### [Storing the Gemma 4 K=V Cache Once](https://arxiv.org/abs/2611.23035)

v1 §2～6/8标准必要见同一笔记。特定模型代数关系可用640行重叠views实现容量节省，但16-bit浮点只与同变换EMULV exact，64K固定pool无额外batch便更慢，长context质量及默认FP8叠加未过。PD首run lease失效与graph输出失败均保留，不采其作为正确性证明。现Ch45原跨层/有损压缩没有模型内精确冗余读口，本次只补此有限分支与allocator/传输边界，root R13实际写后通过。

### [DNeo](https://arxiv.org/abs/2611.21925)

v1 §3～5/Tables2～7标准必要见同一笔记。MoFA同coordinate层混合、拒绝postfix只作额外KV和on-policy训练改变draft-quality/overhead；单Qwen3-4B/H100/六benchmark不支持跨target普遍最优，Temp0两任务不如DFlash且SGLang B64已仅与AR parity。Ch48原DFlare接口之上，本次只补编码/拒绝辅助状态的有限gap，root R13实际写后通过。

### [What Does a Bias Head Measure?](https://arxiv.org/abs/2611.23218)

v1 §3～5及限制已围绕具名设计反证深入。长度control-map高相关被固定prompt干预否定，不等自动识别bias；小规模/单author labels、reference歧义与NF4限制保留，labeller agreement正文与Table1口径冲突不采用。详见同一证据笔记；Ch15补control-map识别与无效输出分母，root R18实际写后通过。

### [Structure–Residual Inductive Biases](https://arxiv.org/abs/2611.23197)

主BBC/CC机制与§6标准核心已读，精确理论仅说明有假设的编码/近似界，不授全模型充分概念。AppendixD出现真实EOS/PAD标签mask纠错，故仅这一子域定点深入官方commit；实际为opt-in default collator flag，不称默认已全修，复跑数字保作者口径。其余内容没有默认全篇加深。详见同一证据笔记；Ch28补boundary/CC与具名loss支持纠错，root R18实际写后通过，保原STP历史机制。

### [StitchRAG](https://arxiv.org/abs/2611.22766)

v1 §3/4/Tables1～6/限制标准必要已读。近匹配retention但非逐项同compute，冻结原句字符不证明新增连接语义正确；相对no-stitch的QA增益只在所测模型/数据，整体仍慢于简单RAG。详见同一证据笔记；仅报告固定QA质量/额外调用设计点，verbatim不授semantic保证，未证明hardware最优预算，不改Ch76；root R15通过此处置。

### [SPICE](https://arxiv.org/abs/2611.23053)

v1 §3/4必要见[第二批证据](../_sources/daily-20261119/EVIDENCE2.md)。稀疏绝对endpoint与receiver自身base组成pseudo-gradient，避免新peer依赖旧neighbor重建；128逻辑replica质量模拟与8实卡限带计时不同，single seed/time-matched更多tokens不授无损扩展。Ch36在GASLoC后补此消息身份gap，root R23实际写后通过。

### [XM-Sparse](https://arxiv.org/abs/2611.22280)

同项目Oct19已有X-Mem/HiSparse公开集成，本窗v1技术更新只保融合KV访问、K-index offload/staging及DMA优先级。§4/5对照区分CPU批publish与GPU命令生成、checkpoint暂停与即时抢占；4+4B300物理容量复映射、固定miss/routing模拟和增batch peak不授独立lossless/真实SLO。Ch54补双路径竞争fabric具体分支，root R23实际写后通过。

### [TAILROLL](https://arxiv.org/abs/2611.22206)

v1 §V/VI-A/VII-G/H。Chunk边界以prompt+已生成tokens迁移并re-prefill，成本门槛/尾部拆同组支持局部调度结果；不等训练无偏。§V-D保partial且mask last-token之后，与§VII-G/H partial全mask/excluded原文不一致，不能补成统一训练recipe；10%termination cap反退与单seed、probe/额外prefill费用保留。仅报告该有限工作点，不为已覆盖的partial生命周期一般原则造gap，root R21通过。

### [CodeReel](https://arxiv.org/abs/2611.22967)

v1 §3/4/6与S2直接determinism。新identity按renderer内drawingcommands而非绝对时间/inputs，failed-build已完成exact子帧可复用而verdict不继承；CPU2D、完整frame合同与unsupported fallback限定，early render可能多CPU。Ch84 Idle段有限补差额，root R24实际写后通过。

### [How well does graph superoptimization transfer?](https://arxiv.org/abs/2611.22844)

v1 §2.3/3–6，Ascend910B3同operator随shape显著反退，CUDA/Triton fusionpass差异与UB/grid模型缺项说明portable IR不授portable optimization space。形式candidate规则不替浮点allclose/backend验收，fused参考为模型生成而非专家最优。Nov1会议program信号与Nov18论文公告分账，未找到更早公开core，不声称全球首次。Ch49 TypedScheduleIR/CuIR/Deopt-Reopt已具体承载目标lowering与跨硬件结构/shape边界，本次已有覆盖、root R29通过，不重复一般原则。

### [Beyond Bitwidth](https://arxiv.org/abs/2611.21974)

v1 §3–5/7在7分部署/混杂域深入。实际packed低位kernel不保证可用生成；单module BF16恢复proxy不等INT8部署组合，A81相对W4A4同时改activationprecision，缺no-W8/randomallocationquality控制，收益因果未识别。weight-load delta排KV/activation非peak，SEL/FINAL checkpoint SHA不同且未保/未测重建variance。Ch49 allocation proposal、交互代理与measuredplacement已有具体覆盖，局部数字与限制保报告，root R29通过已有覆盖。

### [SpecSearch](https://arxiv.org/abs/2611.22296)

v1 §IV–VII。真实calibration查表与held-GPU静态预测不同，单Qwen3-4B/DFlash及初始化/budget模拟不授普遍最优；训练split口径不一致、MagicDec系统对照与lossy精度质量边界保留。Ch48现成本、容量/profile漂移与weight/KV精度对已覆盖，root R39已有覆盖通过。详见[必要证据](../_sources/daily-20261119/EVIDENCE2.md)。

### [LaFlash](https://arxiv.org/abs/2611.22746)

v1 §4–8。容量优先保dormant不等无限扩batch，QLC快慢page分工必须保program顺序与request-exclusiveblock。两trace模拟/AIConfigurator、投影介质/三天retention换寿命和面积不授实芯保证；metadata口径冲突不采用。Ch54只补page-type物理映射差额，R42实际写后复核通过。详见[必要证据](../_sources/daily-20261119/EVIDENCE2.md)。

### [Manufacturing Differential Sparsity](https://arxiv.org/abs/2611.22483)

v1 §4–6。Gaussian每候选边缘不变但jointcoupling改变探索，强耦合早开反退；exact差分只相对共享scale整数linear，不授原BF16动力学。等area周期模型与Thor FP8实测、DINO GPU更快分开。Ch25只补候选共同采样与执行复用分支，R42实际写后复核通过。详见[必要证据](../_sources/daily-20261119/EVIDENCE2.md)。

### [Chimera](https://arxiv.org/abs/2611.21677)

v1 §III–V。HBM master集中近die以proxy换端口clock，代价是跨die wires/relay；31lane最高估计routefail而30成功，历史预算不是可布线充分证明。U280/4K/batch1与card-onlyenergy、异条件prior反侧保留。Ch54只补该物理带宽分支，root R40实际写后通过。详见[必要证据](../_sources/daily-20261119/EVIDENCE2.md)。

### [Computed Permutation Trellis Coding](https://arxiv.org/abs/2611.22019)

HTML缺失后用精确v1 PDF p4–6/9–14必要。两乘积小表映射承载trellis state，编码两遍Viterbi把搜索前移；同YAQA KL改善非显著全任务无损。H100软件路径慢于INT4，native decode声明与pre-silicon encoder模拟不混。Ch49补computed-codebook读写摊销，root R35实际写后通过。详见[必要证据](../_sources/daily-20261119/EVIDENCE2.md)。

### [HyCoInfer](https://arxiv.org/abs/2611.22086)

v1 §III–V。仅edge迁移一次RVQ、GPU原路径，layer-ready/transferidentity与idle-prefix双支共同界定；GPU仍完整prefill，FPGA重复prefix计费。V100+U280、shaped弱链路、FlightLLM量化与独立quality集不授原模型exact或全WAN/SLO。Ch55补nested迁移codec/双支边界，R42实际写后复核通过。详见[必要证据](../_sources/daily-20261119/EVIDENCE2.md)。

### [The Kernel Reality Check](https://arxiv.org/abs/2611.22947)

v1 §4–7/C/D。FA2.3.6/FLA同harness小GPT2/ViT A100与visualdistillation不同域，不能推翻from-scratch hybrid。Query-cluster proposals/确定性mean改善受限质量，却付二次clustering、更多launch/traffic及细分割反退；超16K虚线是外推。Ch22有限核补proposal分支，root R31实际写后通过。详见[必要证据](../_sources/daily-20261119/EVIDENCE2.md)。

### [Spool](https://arxiv.org/abs/2611.23228)

v1 §3/5。Cached-affine组合只对recorded层内updates exact，retainedcoefficients仍可含旧history；segmenttree append/额外GiB、KVslot/position与共同RoPEshift都有费用。Online少丢问题非纯质量提高，offline接近不是equivalence。Ch45补window-left expiry重组边界，root R35实际写后通过。详见[必要证据](../_sources/daily-20261119/EVIDENCE2.md)。

### [Readie](https://arxiv.org/abs/2611.22171)

v1 HTML §3–5，PDF p7–10恢复HTML缺实验。Closure snapshot集合平衡restore/import，有限候选greedy非全局最优；15GB预算含local/remotecache配套，Agent对照是Haiku录制code重放，monkeypatch必须排出。Ch84补partialdependency准备集合，root R40实际写后通过。详见[必要证据](../_sources/daily-20261119/EVIDENCE2.md)。

### [Context Has a Price](https://arxiv.org/abs/2611.22238)

v1 §2–6/8/限制及必要patch评分域。删除prefix后suffix重建/未来cached节约与真实行为补偿分开，condition共享cache污染归因。参考计价非invoice，tracked diff漏staged/未complete base-relative重算限制小幅quality结论。Ch75补break-even与own-cache归属，root R35实际写后通过。详见[必要证据](../_sources/daily-20261119/EVIDENCE2.md)。

### [Inside the Codex sandbox](https://openai.com/index/inside-the-codex-sandbox/)

官方Nov18平台核心及Mac/Linux/Windows受影响边界，R44必要通过。OS launcher约束子进程不等独立MCP服务也受限；deny-glob启动前展开、loopback可达和宿主后续消费者都保留。Ch72补进程/服务包裹域与时效边界两段，R47实际POST通过；未全repo审计或跨平台实测。详见[证据](../_sources/daily-20261119/OPENAI_EVIDENCE.md)。

### [Managing frontier AI risk](https://openai.com/index/managing-frontier-ai-risk/)

仅ControlRoom必要安全控制域。Job登记到engine授权，缓存35秒从收到停止指令计，非风险发生到停止的上界；停止推理不等结束任务或撤销effect。Ch72补独立停止路径/缓存反侧，R47实际POST通过。ControlRoom无独立日期页面作家族机制证据，不另计首次事件。详见[证据](../_sources/daily-20261119/OPENAI_EVIDENCE.md)。

### [Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier/)

实际核心/相关脚注，R44标准必要通过，不展开全部Methods。任务构成、Aug21/Sep10 harness口径、101份非随机自报与10访谈/OECI混合不能给研究加速作因果归因。Ch66已有runtime/outcome、完整subject和population论证（65–78/118–162）；该具体验证不需再加泛指标段，R46已有覆盖通过。详见[证据](../_sources/daily-20261119/OPENAI_EVIDENCE.md)。

### [Advancing chip design with our models](https://openai.com/index/advancing-chip-design-with-our-models/)

标准5必要只读RISC-V任务合同与直接反侧：面积上界/可省spec/Yosys估频不等生产CPU全面对照，不展开EDA全栈。R44必要与R46仅报告通过，不制造硬件owner缺口。详见[证据](../_sources/daily-20261119/OPENAI_EVIDENCE.md)。

### [Introducing GPT-6.2 Astra and Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

RSS Nov17T17:45Z归北京时间Nov18；card保原Nov17无zone日期作家族必要证据，不另计首次。只读发布受影响核心/card§4.1.3.1–2，缺文件/坏search诱导试验的final-response遗漏反退不是生产发生率；Codex developer prompt减轻但不根除，且不施directAPI。“简洁训练导致遗漏”仍仅作者hypothesis。Ch66在subject后补独立障碍披露义务与干预identity两段，R47实际POST通过；ControlRoom不重复计机制。详见[证据](../_sources/daily-20261119/OPENAI_EVIDENCE.md)。

### 新增11项的证据与具体处置

以下10篇论文的完整必要条件/反侧见[第三批证据](../_sources/daily-20261119/EVIDENCE3.md)，Moonshot见[精确发行证据](../_sources/daily-20261119/MOONSHOT_EVIDENCE.md)；具体owner比较和窄稿见[Books比较](../_sources/daily-20261119/BOOKS_PRE2.md)。5～6分先标准，仅实际确认新增知识差额的采用域局部深入。

### [FastFrames](https://arxiv.org/abs/2611.23226v1)

FastFrames：冻结DiT特征的轻量像素读出与noisy KV残差修补分别近似，不将clean update提交资格当其内容已正确。高分辨交互失败、配套训练/核与完整端到端费用保留；Ch24两段R58实际POST。

### [π4](https://arxiv.org/abs/2611.23144v1)

π4：motion先给目标像素对应再采样同一预测表面，由构造一致不能推出真实深度；GT scale/shift对齐与长序列反侧不抹。Ch23在两帧flow与BA/Gaussian不同消费者之间R58实际POST。

### [Transfer Once, Ask Locally](https://arxiv.org/abs/2611.23085v1)

Transfer Once：Shapley覆盖与跨模态校准在query前选择原载荷，不是按问题重写记忆；offline费用、理论带宽和真实设备时延分开，不授隐私保证。Ch23接于FlexMem后、派生文本前，R61实际POST。

### [When Anchors Shift the Target](https://arxiv.org/abs/2611.23038v1)

AGA：固定sample/detached anchor的指定二次族内，正target不移与负端抵消二次曲率不同；`ω=−a`使该一阶梯度不随v变，不等负反馈消失或参数有界。独立frozen reference另保留行为，完整recipe/CFG反退有界；Ch24 R58实际POST。

### [M3OPD-Reasoner](https://arxiv.org/abs/2611.23034v1)

M3OPD：三域teacher→同193,027 prompts蒸馏→MixRL支持该recipe，不等总teacher/rollout费配平。top32 tail、最多两步staleness与截断mask条件保留，不能把有限无SFT强基线推为一般SFT有害；具名Only，R59。

### [Larger Guidance Scale Repairs T2V](https://arxiv.org/abs/2611.23025v1)

CFG修复：同noise的demand诊断不是失败oracle，repair与induction不能混基数；CogVideoX提高scale损rare composition、可修复部分否定，不能泛化到晚事件。Ch24保原CFG数学后接有限反侧与费用，R61实际POST。

### [SpikWM](https://arxiv.org/abs/2611.22981v1)

SpikWM：正负spike和context膜电位只在所测动作编码中减少冲突，不授所有动作可辨或无限记忆。4090D完整规划慢于LeWM、算术能耗估计非真实功耗，未形成通用硬件/世界模型差额；具名Only，R59。

### [HiT](https://arxiv.org/abs/2611.22962v1)

HiT：硬分区stop-gradient、软聚合/回读与跨设备平均比例不形成每样本预算证书；group guidance与分组联合改变，不以理论GFLOPs作尾时延保证。Ch24在MPDiT后保固定与动态分层共存，R61实际POST。

### [Invoker-Render](https://arxiv.org/abs/2611.22925v1)

Invoker：只采用精确v1的因果/少步/自产history顺序与CPU交付；v2提交时刻不证明该版本公开。Ulysses8、稳态930ms/18fps非输入到首帧，30min为定性例，配套训练与偏好评审不能授真实物理稳定。Ch25既有因果少步/history逻辑覆盖长期命题，精确recipe留报告，具体NC，R59。

### [Beyond Co-Generation](https://arxiv.org/abs/2611.22857v1)

AV共同生成：underspecified因子与同prompt独立重配剥离共同文字泄漏；分类标签一致不等物理协调/同步，CLAP/V-JEPA对齐只是设计目的，质量存在反侧。Ch24保音画时钟旧边界后补评价分责，R61实际POST。

### [Kimi Code canary](https://github.com/MoonshotAI/kimi-code/releases)

Moonshot：精确`2.7.0-canary.20261118115856-50ec3c3`于Nov18T12:13:27Z发布。只采用v1路由/字段兼容、cancel默认前台及ACP overlay保原绑定；continue描述与target冲突不采用。Ch84既有稳定身份/临时能力与后台生命周期足承载，精确版本事实不是新的通用机制；具名Only，R57，PR自报test非本地运行。

### [PanoEvo](https://arxiv.org/abs/2611.22733v1)

固定中心ERP latent先演化全方向、camera仅选择最终读域，不是新action可修订的3D闭环；renderer改善画质但重访state指标下降，五view摊销DiT费用排codec，不作无条件端到端收益。Ch25 LiveWorld/Momentum已有离屏imagined progression与observer/world rollout解耦的长期命题，非声称准确ERP或renderer已写；具体NC，R63。必要与反侧见[第四批证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [LoopZip](https://arxiv.org/abs/2611.22728v1)

共享参数不代表相同调用state；前两次现有调用的平均注意共同选token，同value修正联合拟合，但只第二次应用/block后compact。前置聚合已有近似、CG/记录与早期大候选均付费，更多调用非单调，平均任务保留率非逐例输出一致。Ch23共享CLIP后补两段此执行差额，R64实际POST通过，详见[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [PCRG](https://arxiv.org/abs/2611.22717v1)

VAE局部冗余先提候选，VLM条件attention保重要冗余的KV可读，其余删除；后续冻结是近似，不因保位置或无query行变无损。单H3/8步/INT8/PRO6000同session主评，保真对照为同seed未剪输出而非真实视频；Spark较高保真与cache/prune速度偏差取舍不抹。Ch24已有读取子集/冻结query与永久删除及费用分责，本次任务不同启发式和配套工作点留报告，不假报准确三tier已覆盖；Only，R63。详见[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [VSpark](https://arxiv.org/abs/2611.22666v1)

Calibrated noise仅用于采数状态扰动，clean target监督/feature拟合改draft不放宽token verifier；被拒分支的已算结果仅提升下轮候选，纠正prefix下重新验。四VLA、单4090/greedy树预算有限，BF16并行与顺序浮点可分叉，FP32 seed0精确一致不授所有数值路径；success与efficiency排除分母不同，费用不等真实控制端到端。Ch26严格/容差动作分支、Ch48错误prefix仅proposal及重验的长期界已覆盖；准确训练recipe留报告，R66具体NC。见[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [Lost in Read-out](https://arxiv.org/abs/2611.22564v1)

内部probe较强不是consumer已会用，末层近常gate单neuron写回与层位干预才给有限readout诊断。KonIQ–BID参与开发，SPAQ/FLIVE后加；KADID反退/域refit、yes-no等异问法不转移、文本valence和生成退化不抹，null约束不保普遍无副作用。2s解算排24K前向，不据局部head追平宣布质量度量突破。Ch23三步接口与probe/实际语言消费分责覆盖长期命题，recipe和这些反侧留报告，R68具体NC。见[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [CURE](https://arxiv.org/abs/2611.22561v1)

同world model较好PSNR/FVD不授候选动作排序可靠；受控support决定重权、增加rollout或收集真实转移哪种更有用。低support并非全域重权无效，contact加权有variance反退；真实LangTable未做action由另model评分，不算实机反事实真值。总表16vs4rollout、十模型ensemble费用分开，i.i.d/identifiability与未附supp的高概率资格不补保证。Ch25已有真实支持与想象/搜索分责，但不假报准确certificate已写；有限配套诊断留报告，R70 Only。见[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [InertialWorld](https://arxiv.org/abs/2611.22314v1)

carry-before-write将learnedregion载荷移运与完整nextcode/写门分开，不授物理对象或Newtonlaw。30K对照共同改变route/geometry/contact辅监督，RT1 baseline训练重叠/nativecontext不等；RAFT与slot身份只代理，real2sim末帧人工判分比外部实机聚合不等逐轨真实对应。Ch25已有map移运/写门和不可见状态界，准确双视新架构不假报NC；有限组合/诊断保报告，R73 Only。见[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [DWD](https://arxiv.org/abs/2611.22287v1)

只采精确v1，末主干/两head及调制适配：像素在小正time单条件读出，旧采样head受referenceanchor而非数学等价；强FLUX增量小，Wan动态/成像与fewstep多项反退保留。decoder-retaining仅2K、DWD40K不唯一识别删decoder收益，末步省CFG与整体pipeline费用分开。Ch24已有consumer与轨迹分责但非准确co-trained head方案，现条件不足新稳定采用规则；R74 Only。见[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [BATMoS](https://arxiv.org/abs/2611.22028v1)

保50samplerupdates，每步conditional新算、部分旧guidancedifference复用；两支内部feature另有runshape/刷新约束，62effectiveNFE不是62steps。12校准轨迹来自benchmarkpool、jointFP32/separateBF16不同，80budgetTeaCache略高/temporal更强、60budget明显退；秒数为affine估计不报实测加速。Ch24已有预算/重校准/终端轨迹界，准确启发式配置留报告，R76 Only。[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [Sketch, Don’t Paint](https://arxiv.org/abs/2611.21812v1)

固定prethought后只改render/omit/content，局部causal/decorative/harmful随model-task翻转；labeltier与无标签commitment不同，crossseed共错会误选步数，Sokoban相关错需额外合法性rule。Wan stop3虽39steps却234s慢于single50step167s，ThinkMorph40题约+10%墙时，不能由NFE降称普遍更快。Ch23消费者与Ch24像素成本已承载主线，精确诊断/工作点留报告，R79 Only。[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [EyeHeight](https://arxiv.org/abs/2611.21782v1)

恒高水平/yaw命令下保初帧context仍可推断高度回归；Pi3共同scale+floor平面与其他估计/homography交叉核，局部floor与globalroom可分裂，不把生成3D代理当真实几何。nativeexecutedyaw/visiblefloor人口、SANA真实合成/guide/LoRA质量代价保留，导航只openloop预测path偏移非物理闭环。Ch25在ActionRoPE后补命令pose/flow/scene scale独立验收两段，R81实际POST。[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [Scaling Laws for Vision-Language Fusion](https://arxiv.org/abs/2611.22351v1)

early/late指训练接触图文的时刻，非读拓扑。给定Gemma-style/SigLIP/处理后数据拟合exchange和competition，排瞬态/极端ratio语言崩溃，56Btoken300M/1B时序仅有限支持；captionCE较低不授MME/GQA等视觉下游更好，statement重写评分也非instruction模型官方榜。Ch28/27预算与能力界已承载，准确拟合留报告不写普遍最优，R84 Only。[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [Executable Perceptual Memory](https://arxiv.org/abs/2611.22294v1)

同memory已供观察编码仍须让reward消费action后/nextwrite前显式readout；不禁止neuralposterior读新obs。想象推进与读口不同，共同OL下heldreward可伤return，OL仅训rewardhead，MiniWorld独立reward增量未解；perception校准费不计interaction、tactiledeadreckoning/GRU反侧和全touch离线背景不抹。Ch25对象worldmodel后补这一consumer/时钟差额一段，R86实际POST。[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [VisHead-Spec](https://arxiv.org/abs/2611.21839v1)

imagecontext选target25/33且仅draft2/3的固定KVheads读取，text/block读域保留，targetverification不变。单A100/Qwen3VL8B/MMSpec配套训练，B1不胜DSpark、B64scratch仍慢AR；AR增益9.5%→16%不是整体1.7×，DFlash补测固定answerreplay不验onpolicyquality。Ch48已有proposal/cost分责但非准确head方案，有限取舍留报告，R84 Only。[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

### [Disambiguating Moral Circuits and Moral Features](https://arxiv.org/abs/2611.21705v1)

新minimalpairs匹配cue/frame/answerword、nonmoralnorm和descriptive，headpatchshare须分离rawoffset/mirrorselection，SAE cuefeature不等模型缺类别。pooledCI在作者等效band不代表每model，Table9仅8/14有cue、5/14无cue全CI入band；14字典来自7模型、低paircapture保重构error，类别lens小效非唯一道德机制。仅短英文nextword、IT无chat，不外推行为安全。Ch15 control-map与真实干预覆盖长期解释规则，准确跨norm/SAE结果留报告，R87具体NC。[必要证据](../_sources/daily-20261119/EVIDENCE4.md)。

## 5. 缺口与下一步

终态保留项：下述来源限制不支持该未覆盖部分的正面证据、Books写入或无遗漏断言；定点重开条件分别为解除Hunyuan Stop、取得Google Pubs官方日级首公开记录、取得Meta FAIR/SAM/DINO有日期的当窗研究目录或具名首公开原件。现有材料的有限结论与已核MSL/Google切片不因此失效。


普通发现、必要证据和Books待办为零，所有写位已释放；本日范围已按root R88独立验收完成，不扩新发现。公开归属/版本限定当前精确原件，未核实现或本地复现不冒已验证。

来源保留范围：Hunyuan既有平台Stop未解除，未重试/换入口；恢复需解除该Stop并可正常读取官方Research列表。Google Pubs目前仅年度目录，补足需官方日级首公开记录；DeepMind/Research Blog正常切片及Neon/Genie正文/card已检，N不因未披安全报告改留P。Meta MSL目录已正常恢复并检查到窗前边界，但FAIR/SAM/DINO无完整日级目录；补足需其官方有日期的当窗研究目录/具体首公开原件，不把此缺口扩成MSL受阻或全Meta无事件。以上是精确来源覆盖限制，不是尚未执行的普通工作，也不阻已有材料有限结论。

## 6. 复核

复核者：root（非作者）

结论：通过

本日实际DAY见R88。R1–R87分批闭合55家族必要证据/Books处置及所有实际写入，R88对照来源、时间、55项及报告语义完成日级验收；详见[独立记录](../_sources/daily-20261119/REVIEW.md)。作者按获准结果保存完成版，格式检查仅作辅助，不替代独立语义验收。
