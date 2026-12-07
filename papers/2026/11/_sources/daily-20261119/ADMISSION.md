# 2026-11-19 Daily：首批准入（作者，待独立校准）

窗口：2026-11-18北京时间自然日。全部本日RAW/REQUEST均于Nov19 22:08～22:10+08获取，晚于窗口结束。Hunyuan既有平台Stop未重试。宽分类仅导航，不作为逐项AB队列。

首批完整题摘均已读，精确原件`RAW_abs_<尾号>.gz`，本日官方CL recent的Wed18Nov区段作为公开日期证据；提交时间仅保留身份，不当公开时间。当前未见撤回/安全/勘误标记。

| ID | 准入链 | 暂定分与最低审阅 |
| --- | --- | --- |
| 2611.23218 | head ablation公平指标改善不识别选头统计的含义 → 在Qwen2.5-7B/Llama3.1-8B上用固定prompt干预分离长度相关与prompt身份，指出标签共线与不识别 → 需重新考虑把head分数解释为bias位置的有效性 | 3+1+2=6，设计反证触发深入受影响证据，不遍历无关附件 |
| 2611.23197 | next-token隐式学结构 → BBC边界carrier与CC谱正则分离结构/残差并显现不同层深偏好 → 可比较显式表示归纳偏置而不只扩模型/数据 | 2+1+2=5，标准 |
| 2611.23026 | mHC各流写同一sub-layer输出，>4流收益受限 → TP shard独立读混合/写回混合并原生stream sharding → 需重新考虑残差流表达性与TP成本的联合设计 | 2+2+2=6，标准 |
| 2611.22835 | checks事实正确不保证完成判定正确 → 受控任务区分receipt事实、授权范围和obligation履行，并有repair干预/负对照 → 需区分工具成功、证据适用域与任务完成 | 2+2+2=6，标准；不把通用术语本身当增量 |
| 2611.22766 | RAG压缩忽略passage收益/证据保持 → 动态utility预算、anchor句抽取与diffusion stitch组合消融 → 比较预算分配/重写在答案质量与证据保存上的取舍 | 2+1+2=5，标准，待核是否确有证据保存检验 |
| 2611.22191 | block diffusion每step读增长history、query稀疏并集膨胀 → exact recovery tiers与block内共享read plan分离保存/读取并复用support → 比较永久eviction与可恢复但少读的策略 | 2+2+2=6，标准 |
| 2611.23035 | Gemma4 K/V有结构关系但serving仍双存 → 640值精确row与重叠strided view复用原paged kernel；等batch变慢而容量受限吞吐提高 → 需分离节省容量与单step速度，核模型特定布局收益 | 2+2+2=6，标准；不外推所有GQA或FP8 |
| 2611.21925 | 并行draft target-feature投影丢失/无拒绝记忆/均匀采层 → MoFA、rejection memory及层选择联合设计 → 比较草稿编码而非仅扩大draft对acceptance/速度的影响 | 2+1+2=5，标准 |

所有入选仅表示具体潜在贡献，尚非证实；未评分正文事实或声望。Books未判断，须先经独立证据复核再读owner实际论点。

## 第二批系统主题：16个完整题摘（待独立校准）

由DC/AR/OS系统、LG efficient attention/hybrid streaming及AI sandbox/context主题命中，不从宽表造closure配额；精确完整AB见同名RAW_abs文件。日期由相应官方recent Nov18区段支持。均暂无撤回标记。

| ID | 具体准入链 | 分数/审阅路由 |
| --- | --- | --- |
| 23053 SPICE | 互联网full-model gossip限制peer邻域 → 参数值error-feedback保持邻域变化可解释且稀疏扩peer → 比较通信量与扩副本后的质量/吞吐 | 2+2+2=6 标准 |
| 22280 XM-Sparse | offload仍受HBM hot-KV/K-index占用 → 动态KV TMA-attention tile pipeline与可预测index GPU-DMA prefetch分责 → 区分容量池扩大与访问流水收益 | 2+2+2=6 标准；emulated pool不是实硬件 |
| 22206 TAILROLL | rollout均值负载不解heavy-tail step → chunk边界无状态迁移re-prefill与GRPO sufficiency termination/loss mask → 比较重算迁移及截尾对RL质量/step的取舍 | 2+2+2=6 标准 |
| 22967 CodeReel | edit-loop阻塞且frame时间位置漂移导致缓存miss → drawing-command exact key和check-first/idle render → 比较exact reuse与CPU竞用对agent wait的取舍 | 2+2+2=6 标准；具体代码视频执行层而非仅新场景 |
| 22296 SpecSearch | DFlash并非所有并发加速 → cost-model约束策略/长度/precision及跨GPU校准预测 → 需测可行域与heldout GPU选择误差 | 2+2+2=6 标准 |
| 22746 LaFlash | active/dormant状态放大和QLC长读/耐久限制 → SessionGrouping+FastPage和HBM buffer按容量/物理布局协同 → 比较保留状态与扩大active batch，不按flash容量直接授速度 | 2+2+2=6 标准 |
| 22483 Differential sparsity | JEPA MPC重复邻近action推理 → planner forest采样主动制造差分bit sparsity并供硬件调度 → 比较规划质量/相同面积模拟加速的共同边界 | 2+2+2=6 标准 |
| 21677 Chimera | HBM FPGA带宽不等算子/多die布局可用 → ProxyPorts+资源模型+分层expert storage → 需算placement/资源约束后的单请求decode设计 | 2+2+2=6 标准 |
| 22844 graph superoptimization | graph/PL可移植不等搜索空间可移植 → Mirage移Ascend/Triton在形状上有明显回退 → 重新考虑target资源模型、lowering/fusion和搜索验证成本 | 3+1+2=6 局部设计反证深入 |
| 22019 CPTC | trellis低bit decoder表大或hash限制分布 → 双乘法+64B表支持尾部值/多bit格式 → 比较量化失真与硬件decoder吞吐，不以KL替任务质量 | 2+2+2=6 标准 |
| 22086 HyCoInfer | GPU prefill/边FPGA decode跨WAN KV重 → queue/prompt/network调度+layer pipeline/precompute/RVQ → 比较PD容量与链路/有损质量/SLO取舍 | 2+2+2=6 标准 |
| 21974 BeyondBitwidth | 局部恢复排名不保证最终混precision → 144模块实native核验/holdout及activation混杂反例 → 需拆低bit可执行、质量与allocation因果，而非bits标签 | 3+2+2=7 深入具名混杂/持出证据 |
| 22947 Kernel Reality Check | 线性复杂度不保wallclock更好 → 现代Flash基线/统一distill揭质量与效率不同瓶颈，LARA++补质量仍有开销 → 重新考虑dropin核化取代softmax的假设 | 3+2+2=7 深入受影响比较 |
| 23228 Spool | hybrid recurrent history无法简单滑窗evict → affine frame transforms结合律缓存/组合取消过期frame不重backbone → 需区分layer-exact与跨层残留，不外推完全遗忘 | 2+2+2=6 标准 |
| 22171 Readie | 单一snapshot兼顾compact与coverage失败 → 从workload求有限snapshot set近似优化 → 比较storage同预算下启动与端到端成本 | 2+2+2=6 标准 |
| 22238 ContextHasPrice | prompt更短/少search不等cheaper → cached/uncached/output分账、行为补偿和并发cache contamination对照 → 重新考虑context压缩/打包的真实预算评价 | 3+2+2=7 深入受影响成本比较 |

此批未因单个数字收录；每项都有不同设计条件/失败边界。必要原始机制/评价未读，不能按AB声称结论成立或Books缺口。高分来自其实际新增反证/评价命题，不借用成熟原则。

## Moonshot本窗canary：发布事件准入待校准

正常research Blog最新Oct24，org44仓仅导航；kimi-code release API100条Jun4～Nov19完整有界列表，唯一落窗`@moonshot-ai/kimi-code@2.7.0-canary.20261118115856-50ec3c3`，published_at Nov18T12:13:27Z。36条完整release说明已读，不逐36普通PR扩扫。RAW_kimi_pr_4910/4891/4963/4965/4968/4979/5021保存具名协议/恢复变更核心。

- 4910只读resume不拿write锁/有pending工作仍拿锁、5021复用既有stale-reload、测试/同步/普通provider适配：恢复已定语义，不借“读写分离/新版本”成熟原则准入；不授真实SSH/生产保证。
- 4891/4963/4965移除v2/历史路由、全局事件flat replacement与context非累计usage、cancel默认不停止detached background等，真实改变此canary客户端兼容性/取消边界；4968新增continue把crash unfinished原turn resumed与已结束failed/cancelled新trigger turn分开，不伪造用户消息，running/paused/compacting拒绝。不是仅“加按钮”或改名。
- 4979持久environment binding不再被ACP preview load/close覆盖，临时capability作session overlay；remote不静默fallback local。具体故障是预览后工具消失，不将其表述为任意多客户端可靠性已验证。

拟以这一精确canary发布家族准入`1+2+2=5`标准，只采用新发布的兼容性/生命周期边界，不重复计算每PR，也不把canary当stable rollout。后续定点核关键diff和发布commit含变更；若只是旧未发布功能的无新边界重述则退前置N，保留实际依据。root待校准。

## OpenAI完整核心说明筛选（官方web已恢复，待校准）

HTTP403正文不能等同外阻：以下官方原文已由web open正常读到核心；独立复核可直接同URL。RSS公开时刻支持Nov18北京时间。GPT6.2 release pubDate Nov17T17:45Z→Nov18，已与Nov18作者定点协调排重；其systemcard无独立RSS，不伪造card时刻。

| 材料 | 具体贡献链/当前处置 | 评分草案 |
| --- | --- | --- |
| [Inside the Codex sandbox](https://openai.com/index/inside-the-codex-sandbox/) | 复用host toolchain与隔离并存 → 平台native政策翻译/进程树继承/网络proxy，且Windows deny-glob只launch前展开、新匹配路径不动态加、loopback其他服务可达 → 发布说明给出具体权限非封闭边界，不是泛讲sandbox；核心已读但Mac/Linux对应域仍需补齐 | 2+2+2=6，安全边界局部深入 |
| [Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier/) | 代理用量/代码数不能直接等研究产出 → 实际任务类别异质成功率、任务选择改变和缓存/harness影响usage账单 → 需分inputs/process/outcomes及composition drift，不将时间趋势当RSI因果；核心已读，展开methods仍待必要补读 | 2+2+2=6 标准 |
| [Managing frontier AI risk](https://openai.com/index/managing-frontier-ai-risk/) + [Control Room](https://openai.com/index/control-room/) | 自治job自身shutdown不可靠 → 下沉engine按job_id授权且authorization cache造成有界停止延迟，controller失联failclosed但job进程可活 → 区分停止推理与停止所有外部effect，并核集中授权的availability代价。risk Nov18，ControlRoom页面无独立日期，作为该家族机制原件而非另造当窗首次发布；需核是否有更早相同公开事件 | 2+2+2=6，具体安全约束局部深入，不按广泛安全重要性硬加高分 |
| [Advancing chip design](https://openai.com/index/advancing-chip-design-with-our-models/) | 只看吞吐相对分可夸大设计能力 → 相同budget下从spec比改existing RTL更高，但允许省原core特性、面积阈值16×、频率仅Yosys估计 → 评价合同而非生产硬件优化强度需重新考虑；不是以应用chip场景或PPA营销准入 | 2+1+2=5 标准 |

silent consensus：个人机构治理观点，未给模型/系统新机制或受控反证，N；Sumitomo adoption/LeFigaro partnership题名与RSS说明为客户/内容合作，不进机制贡献筛选；GPT6.2价格/排行榜本身不足准入，实际安全/评价core仍普通待查。不将主模型released日直接授systemcard独立事件日期。

## 代表性发布筛选（未关闭）

### GPT6.2发布家族补充准入

精确RSS item为 [Introducing GPT-6.2 Astra and Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/)，pubDate `Tue, 17 Nov 2026 17:45:00 GMT`，北京时间Nov18；已和Nov18作者仅此事件协调排重。card原字段Published November17 2026无zone，作家族必要证据不另计card首次事件，不补时刻。榜单/降tokens不准入；实际增量：更强模型不保证更透明地报告障碍 → 两个专门诱导缺文件/坏搜索工具评价显示遗漏反退，Codex developer prompt干预减少但非消除，且不施direct API → 部署评价必须绑定harness/prompt并独验阻碍披露，不能由任务成功或其他alignment改善代替。拟2+2+2=6，标准必要上只对具名安全反侧局部加深，不全card。另High AI-self-improvement属于厂商相对2024基线的评估，不是独立生产率因果证明；关闭cyber safeguards的内部能力成绩不等部署可用能力。ControlRoom同机制已归另一家族，不在这里重复算贡献。

历史初筛过程：Google `RAW_g_neon.gz`与`RAW_g_genie.gz`全文读完时，配套card/overview尚待查。后续已实际补核必要原件并经R4独立通过N：Neon未公开完整新安全报告、已有比较不支持新机制；Genie overview为Oct27已有研究，不把Nov18产品可用性另算新机制。当前不是未做项，未公开必要安全细节单独隔离，见REVIEW/SOURCES。

历史初筛过程：OpenAI RSS本窗7条Nov18与GPT6.2 UTCNov17 17:45（北京时间Nov18）线索，HTTP正文403已通过官方web open恢复。后续silent N保留；四家族准入R14/必要R44与GPT6.2具体准入/必要R45已通过。当前普通待办为Books处分与最终报告/来源复核，不再称核心未读。
