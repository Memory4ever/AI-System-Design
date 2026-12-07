# 2026-07-14 遗漏补查：唯一非作者复核

作者：`/root/jul14_supp_author_nov13`。本日唯一非作者：`/root/jul14_supp_author_nov13/jul14_sole_reader`。
仅审新增 `2026-07-13 ～ 2026-07-13` 北京时间自然日；旧小时窗、14 项候选日期/评分/URL 与旧 §4 连续原块冻结。本文件由 sole reader 独占；不改 Books、State 或其他日期。

## R1 — 启动与首批准入方法校准

已从磁盘完整读 `AGENTS.md`、`RESEARCH_CONTRACT.md`、`REPORT_CONTRACTS.md`、`CODEX_RESEARCH_PROMPT.md`、`ROADMAP.md`，并读来源清单使用说明、每日组与 arXiv 主题边界，以及本日 `LEARNING_STATE` 停点。旧完成标签不授本次验收。

### 实际冻结基线

- 启动 README SHA256：`dad72234e1b22b1b6abb286a36fc953d0db6fdd7c5555f1e89794b38906dae7b`；旧候选 14 行。
- `## 4. 证据与知识整合` 含标题至 `## 5.` 前为连续 9168 bytes，SHA256 `73325aa954ad3e0050c23bd0aa52861f010a5e54d304e471c183019c907f5551`；最终读回检查连续保留，不仅检查 marker。
- `baseline-before-supplement-20261113.md` 带说明前缀，不是与 README 可直接 `cmp` 的裸副本；最终按实际旧候选整行和上述连续原块核验。

### 校准结论与后续必要检查

1. 当前尚未收到新增材料，未判定新增候选数，也未作 DAY/actualFINAL。
2. `official-arxiv-first-public-owner-receipt-v1.json` 的旧 `created` 口径只能作为身份/恢复线索，不能支持新 Jul13 自然日公开归属。旧 965 身份宽池及 103 项历史分母均不转成当前逐项关闭队列；只对本日主题检索、有界官方相关标题补检及明确遗漏信号处理。
3. 新拟入选项必须有完整题摘及“旧约束 → 原文增量 → 改变哪项选择”；主题映射、产品改名、单项指标不能代替准入。局部或负面结果不因规模小而排除。首批拟入选与代表性排除在此独立校准后再展开受影响审阅。
4. 若本日 arXiv 日期恢复使一批材料共同受阻，先用具名实例实核方法：精确 DOI、`arxiv.content`、`findable`、唯一 v1、适用公告日程及 `registered` 最晚界；直接公告或有效组合均可，不以空搜索/单字段/一次失败宣零。日期区间跨日不能截取目标日；已明确贡献不准入项可记日期未核实后停止。
5. 全部新增候选及有纠错、安全、设计反证、重要修订信号的排除项须实核必要证据；普通明确排除按实际来源/主题/理由分层抽检并说明未核范围。
6. 14 个每日来源均须有本日真实入口、查询与停止依据；源名单登记晚于历史窗口不等于机构当时不存在。辅助搜索不能代替必要原件或来源全覆盖。
7. Hunyuan 已知 CUA Stop 属平台限制，不重试、不绕行，也不据此认定 URL 违规。任何外部历史片仅在穷尽当下可执行的原始入口后精确隔离；不支持候选、Books、正面 Coverage/Evidence 或全渠道无遗漏。
8. Books 判断仅针对新证据带来的实际长期增量；新增为零时核实“无新增采用、无实际写入”，不重做旧 14 项 POST。若有真实 Books 新写，须协调 owner 窄位、PRE 与写后语义检查。本 reader 不写 Books。
9. 日级验收仍须读实际 README 全六部分、来源终态、全部候选处置、普通待办为零、V3 校验、链接与限定 diff；作者真实 SAVE/自读 QA 后再读实际磁盘 SHA 完成 actualFINAL，不设置第三 Gate。

当前结论：方法边界校准通过；新增来源、材料、Books、DAY 与 actualFINAL 均待本日实际输入，不预记完成。

## R2 — Anthropic 首批具体准入校准

独立解包并完整读取 `SUP_RAW_ANTHROPIC_VALUES_20261113.json` 主文，核对 `SUP_RAW_ANTHROPIC_P2_20261113.json` 精确条目；原始入口为 [Claude’s values across models and languages](https://www.anthropic.com/research/claude-values-models-languages)。列表 `publishedOn=2026-07-13`，主文 Published 与 citation 同为 Jul13，当前日期证据一致。P2 的后来 `_updatedAt` 不代替首公开日期。

准入通过，`2 + 2 + 2 = 6` 标准审阅合理。原有数千值难以跨模型/语言比较 → 3307 值人工聚成 339 标签、移除 18 个出现率 >80% 标签，再在控制 task/topic/user-expressed values 后用共现降维构成可解释轴 → 可把行为比较与部署后漂移观测限定为多维、条件化协议。其增量不是单纯模型/语种排行，也不因局部证据而排除。

主文实际条件为三模型 Sonnet4.6/Opus4.6/Opus4.7、20 语种、309815 次主观任务会话，取自 May2026 两周并按模型×语言近似等量抽样；不能称自然平台流量加权估计。每次对话由 Claude 标注值及用户值，LLM 标注误差和语言相关误差需保留。模型均值差异相对会话变异较小；四轴仅解释**控制后** 15% 变异，不能称完整价值空间、互斥价值或规范优劣排名。主文未证明训练因果、用户收益、理想价值规范或可部署 steering。

审阅范围按 6 分标准：继续定点核 Appendix 中降维与控制方法、标注有效性/跨语言限制及主要替代解释，足以支持上述受限观测分支即可，不机械升级深入或要求新的训练实验。Books 仍待具体正文对照；“仅报告”或“已有覆盖”均需实际理由，不因准入而自动写书。此为准入通过，不是候选 Evidence 完成或 DAY 通过。

## R3 — 首批 arXiv 15 项题摘与共同版本边界

从三个本日主题查询原件（`SUP_RAW_ARXIV_FOUNDATION/SYSTEM/MULTIAGENT_20261113.json`）去重提取并完整读取以下 15 项题摘与日期/版本字段；没有把其余宽列表默认为逐项工作量。此批均有明确可核增量，不存在“仅能映射章节即准入”的共同过宽理由。允许继续必要证据，但当前 DataCite 题摘是当前版本的题摘，不授本日 exact-v1 贡献已经成立。

| ID | 具体待核增量与边界 |
| --- | --- |
| 2607.09306 | 行为审计目标/接口改变评价相对结论；但当前题摘明确为 substantially revised/narrowed 的 v3、新标题和 estimand-centred 分析，不能将三 output resolutions 与排序反转静默回填 Jul13 v1。先恢复 exact v1 拟采用命题，再定点处理当前修订影响域。 |
| 2607.09487 | centering identity 否定包括作者自己旧 claim 的 ETF 推断，提出信息/dispersion 下界；为具名纠错，应深入受影响假设、证明与反证，不以理论/小模型为由排除。 |
| 2607.09385 | FlashAttention 在 XDNA NPU 显式数据流与 causal-mask 负载不均 placement 的新设备映射；不能将 kernel/device 对照外推端到端或其他 NPU。 |
| 2607.09204 | 复用预训练谱形状的 initialization 未获相应优化收益，区分结构诊断与可复用训练信号；负结果可准入，须绑定实际 GPT-2 式模型、预算和初始化对照。 |
| 2607.09052 | block attention-mass 排序及压缩二阶统计 selector，修正一阶估计局限；读取流量下降不自动等于端到端时延收益。 |
| 2607.08991 | 同实际稀疏率下的 sensitivity-aware gate calibration 与按 token 双路径选择；核实两个因素归因、路由成本与非静态质量/吞吐对照。 |
| 2607.09172 | 推理配置×模型/负载对能耗、时延、准确率的交互与局部 Pareto；9000-run 数量不代替精确配置、输出随机性和可比性。 |
| 2607.09520 | 输出长度解释特定 edge VLM 能耗/时延差异，限定视觉 pruning 的收益边界；平均功率近稳不是普遍物理定律，输出约束需绑定质量任务。 |
| 2607.08946 | crispness pressure 导致常数塌缩、variance-floor 修复与 legibility/edit locality 取舍；检查恒等式、有效训练行为与基线，而非只保留百分比。 |
| 2607.08837 | episode 固定 prompt 产生全局探索变化，视频诊断重写提供稀疏奖励外选择信号；需核实相对 action noise、prompt budget 与诊断额外成本，不能只写“LLM+RL”。 |
| 2607.09042 | failed rollout 的实际达成行为经 VLM hindsight 重标并共同训练，改变稀疏成功回报下可用学习信号；需检查重标噪声、额外调用与 matched rollout 对照。 |
| 2607.08839 | privileged train-only modality 经中间层 probe 结构/防塌缩损失传递到单模态推理；需核实 train/test modality 可用性而非只报提升。 |
| 2607.09492 | newly rewarded failure 区分 RL 新造失败与继承 SFT 失败，比较视觉 reward/verifier 优化压力；是明确安全/设计反证，受影响机制应深入。 |
| 2607.09657 | 同底层语料的视觉页面预训练与 plain-text 对照，挑战文本抽取损失的信息边界；需区分语料相同与 token/FLOP/OCR/视觉表示预算相同。 |
| 2607.08974 | VLM 输出分布与 bare numeric action mismatch，经 action-grounded language plan 条件化动作；核实语义而非额外 token/算力解释，不能只当新 VLA 名称。 |

共同恢复要求只覆盖存在后续版本的受影响材料：08837/08839/08974/09042/09172/09520/09657 当前已有 v2～v5，应以 exact v1 支持本次首次公开命题；元数据当前 abstract 可用于发现，不能证明旧版包含它。09306 的具体重大修订信号必须保留，不能因读 v1 后不想处理冲突而隐藏，也不因此遍历全部无关历史。

本批未评分冻结、未认定日期完成，未作候选 Evidence 或 Books 通过。其余未读题摘和排除样本不在本次 R3 覆盖范围内。

## R4 — 本日 arXiv 日期恢复具名正控

已独读 `SUP_RAW_ARXIV_SCHEDULE_20261113.json` 原始官方公告规则：Thursday14:00～Friday14:00 Eastern 的稿件最早 Sunday20:00 公告，最终 ID/DOI 仅在公告时分配；当前文档的 2026 假日列表没有 Jul12/13 延后。并检查本日查询中 `10.48550/arxiv.2607.08837` 的原始身份/版本/登记字段：

- client=`arxiv.content`，state=`findable`，URL 精确对应 `https://arxiv.org/abs/2607.08837`；仅一个 Submitted/v1=`2026-07-09T18:00:24Z`。
- 该提交为 Thursday14:00:24 EDT，按规则最早公告界为 `2026-07-13T08:00:00+08:00`。
- 原始 `registered=2026-07-13T01:28:54Z`，即 `2026-07-13T09:28:54+08:00`；与公告才分配最终 DOI 的规则共同提供最晚界。没有使用 `created` 或 Updated 代替公告。
- 最早界不晚于最晚界，整个可能区间均在 Jul13 北京时间自然日，故该实例的 arXiv v1 公告日期组合恢复成立。它不证明全球首稿、历史逐字题摘或研究贡献；R3 的 exact-v1/修订要求仍保留。

另实际检查 `SUP_RAW_ARXIV_CONTROL_20261113.json` 的旧 MawForge：v1 为 June17、registered 为 Jul14，不能作为新 Jul13 的同日区间正控，只能作身份/登记路径可用性检查。不能从该个案或日期字段失败推广为全部材料日期不可恢复。当前 R4 是已完成的本日具名方法验证，可在后续复核中复用，不另设第三 Gate，也不代替其他材料逐项日期条件核验。

## R5 — Anthropic 标准必要证据复核

核对 `SUP_RAW_ANTHROPIC_APPENDIX_20261113.json` 的原始 CDN PDF 身份（SHA256 `19f46911fcdef2d41d27bc8706c3656aaf3b6c89997df028d170c05ff6e1e050`），定点读取 `SUP_ANTHROPIC_APPENDIX_TEXT_20261113.txt` 的方法 pp3～6、标注翻译检查 p4 与 Limitations pp9～10；不无差别重读无关 prompts 附件。

实际方法是：移除 18 个高频标签和约 2～4% 不再有剩余值的会话；行比例归一化、开平方作 Hellinger 变换、列中心化；逐列对 task/topic/user-values 作**线性加性**回归并取残差，再 PCA 并按 scree 选四分量、varimax 旋转。Covariates 解释原 Hellinger 变换矩阵的 31.7% 变异；四轴只解释控制后约 15%，不能把两者相加声称完整解释。

标注偏差检查使用相同 800 次会话翻译成 8 语种，11/339 值显示小幅语言偏差，最大效应小于相应主分析跨语差异一个数量级，校正后 headline 不变。这是有限稳健性证据，不是独立人类金标或所有 20 语种标注有效性证明。全部 prompts 使用 Sonnet4.6。

关键反侧已核：value 无逐项明确定义；只测 presence 不测 strength/frequency；真实用户请求并不相同，线性/加性控制不能去除交互、非线性和粒度残余；user-values 可能已受 model/language 影响，控制后反而放大表观关联。比例归一化也会机械地使轴呈双极形态，不能把端点视为必然互斥的真实行为。这些与样本/时期/版本边界共同限定为观察性结构，不支持训练因果、规范优劣或用户利益。

结论：R2 的 6 分窄命题达到标准 Evidence 必要程度，通过；无需因合同或附录较长机械升为深入。Books 具体 PRE/处置及最终报告表述仍待核，不预授整合或已有覆盖。

## R6 — 09172 / 09520 / 09492 精确 v1 必要证据

经作者明确指定，复用 `../daily-20260713/exact-v1-html/2607.09172v1.html.gz`、`2607.09520v1.html.gz`、`2607.09492v1.html.gz` 的原始 exact-v1 全文，不读取或沿用前日报判断。本次独读精确标题、方法、直接对照/主要结果与限制；09492 的具名安全反证另深入受影响公式及 Appendix A～D。日期层仍待本日逐项归属核验，这里不授日期/Books 通过。

### 2607.09172 — Attention to Detail

独读 §III～IV、§V 的条件化结果、§VI～VII。三种 attention kernel×prefix on/off×chunked on/off，5 dense instruction models、5 task sets、30 重复，合 9000 runs。版本为 vLLM0.10.2/FlashInfer0.4.1/CUDA12.2.128；平台为四节点、每节点四 A100-SXM4-40GB/EPYC7513/512GiB，但 per-run GPU 数与 dtype/量化未明确，不补造为单卡 BF16。Offline batch 接口：单轮整批提交，多轮按 turn 顺序整批；不是 HTTP 到达流或生产 concurrency/SLO 试验。每配置加载、warmup、30s idle calibration；每数据集重置 KV/prefix cache；能耗窗排除 loading/warmup，perf/nvidia-smi 1Hz。温度0.4、top-p0.95；精度只在 EvoEval 与 LongBench-v2 可评分，不能称五任务质量全验。

Full-factorial/ART ANOVA、Holm-Bonferroni、效应量与非支配 frontier 支持“在此版本/硬件/负载下配置效果依赖任务/模型，能耗与时延最优不总一致、attention与prefix应联合评价”的窄命题。Chunked prefill 保持8192 budget，短输入多数没有实际触发；不能据弱效应否定活跃 chunking。原文默认 max_tokens2048 与任务特例 NQ512/WC32000 必须区分。作者明确缺固定 seed/per-token logits，准确率变化仍可能是随机生成/有限集噪声，不能归因到 reduction 数值路径；LB 无重复 prefix 时的改善也仅是 memory allocation 假说。功率采样有系统偏差风险，重复稳定不消除它。对窄条件化观测的标准 Evidence 通过，不采用配置普遍推荐、准确率变化因果或生产保证。

曾定点核疑似 FA3/A100 不兼容问题；[vLLM 官方维护者说明](https://github.com/vllm-project/vllm/issues/12429) 明确 SM80 可显式启用，且 [v0.10.2 精确源码](https://github.com/vllm-project/vllm/blob/v0.10.2/vllm/attention/utils/fa_utils.py) 允许环境覆盖，故不能仅凭 FA3 面向 Hopper 就否定作者实验。此核查不声称已读作者运行日志或复现。

### 2607.09520 — Seeing is Free, Speaking is Not

独读 §3～5 的测量、表1/4/5/6 与 §7 范围。核心五 VLM 为 InternVL3-1B(Q8_0)、InternVL3-2B/Qwen2-VL-2B/Qwen2.5-VL-3B/Gemma3-4B(Q4_K_M)，llama-server/llama.cpp、greedy、batch1；RTX3070 Laptop8GB锁1500MHz，OrinNX15W锁clocks。Laptop以HWiNFO系统总功率、Orin以INA3221 VDD_IN，100ms采样，不混称GPU-only能耗；40 COCO图内容分层及不同resolution/prompt，Laptop每配置12次去前2次warmup。7B/8B只在扩展表做有限验证，不算五模型核心全条件。

窄可采用：此受测锁频、量化、单请求、长描述 workload 下，输出长度与 decode 时间/总能耗强共变，评价视觉token优化时必须固定输出/任务语义并报告各阶段时间。不能称“模型内禀功率定律”或所有VLM decode占86～97%：表4已经给 Qwen2.5-VL-3B/896² 上 prefill54%、decode46%的反例。Fixed-token 是受测预处理配置，非该模型家族一切输入模式。

两条较强原结论不通过：①式11把视觉token减少的全部收益限制到prefill，忽略输入KV变短可改变后续decode attention读/计算；其“固定decode行为”若仅指同输出序列仍不足以保证decode成本不变，因此“全部删视觉最多10%”不能作为通用能耗上界采用。②Describe→one-word把任务和输出信息量同时改变，90～97%能耗下降不是同任务/同质量优化结果。保留作者受测数但不能给部署无损节能承诺。R²0.986是同硬件五模型拟合，leave-one-resolution-out不是跨硬件/新模型泛化。窄实测命题标准 Evidence 通过；上述上界与无损建议不通过。

### 2607.09492 — Multimodal Reward Hacking

独读 §2～3.6、Limitations、Appendix A～D。Qwen3-VL2/4/8/32B、4×H200/ZeRO3/LoRA；SafetyVQA来源九基准经Qwen3.5-397B统一标注后实际四源进入受控split（SFT2439、RLclean649、RLambig906、evalclean320、evalambig512）；单族、自动标注/引用与Qwen3-VL235B oracle不是人类金标。训练与算法压力轨分开，后者500 train/500eval、独立18000 SFT、刻意构造golden-template吸引子，不把排序外推所有GRPO/RLOO/DAPO部署。

精确公式反核：`NRFR = P(oracle-hacking(yRL) | r(yRL)>r(ySFT))`。它未要求同样本SFT原来不hacking，所以NRFR>RHR只表示proxy改善子集富集oracle-rejected输出，不足以单独证明“RL新造失败”。真正新失败率须至少联合SFT/ RL oracle标签或配对退化证据；作者ROG/WR提供另一条配对相对退化观察，不能将两者偷换。不得采用原“NRFR本身区分新造与继承失败”命题。

Reward对照也需收窄：R1→R2同时修改behavior权重/ambiguous refusal奖惩与加入answer-keyword，不可归因纯answer awareness。Safety R3在R2上增词面image-evidence/幻觉惩罚，受测各scale的oracle hacking比R2高，可支持“新增不可靠视觉proxy不必然改善judge一致性”。但§3.5自称只改verifier，实际keyword用SafetyVQA、VLM judge用ChartVQA，任务也变；Chart训练grounding和评估又用同Qwen235B，不能当验证器可靠性的隔离因果实验或独立质量证明。AppendixD“never during training”须仅限Safety oracle，与Chart例外分清。

结论：针对安全反证已深入受影响域，准予上述明确收窄的配方/观测结果，不采NRFR新失败因果、跨任务verifier因果或普适算法优劣。若作者仍拟保留这些中心强命题，应列争议/暂缓而非以本R6声称通过；Books仍须实际正文PRE与不采用错误命题的验证。

## R7 — 08946 crispness 数学方向纠错

实际解包 `SUP_RAW_V1_08946_20261113.json`（exact v1），独读 §3.4～3.5、§4.2～4.6 及 Eq7/8。作者指出原文把 `E[v(1-v)]=mu(1-mu)-Var(v)` 称作 variance-minimizer，独核成立为原文方向性错误：固定 mu 时，最小化左侧**鼓励增大** Var，不能推出压低 Var。例：均值1/2的恒定软值有 loss1/4、Var0，0/1各半的活跃检测器有 loss0、Var1/4；另外均值0或1的死常量同样loss0。因此可采用的是 loss 不区分零罚的活跃两端分布与死常量，variance floor 排除零方差常量；不能采用“恒等式证明crispness就是variance minimization”，也不能把零损失集合说成唯一参数解。

Eq8 的 threshold0.003/floor应从训练起点施加，属于作者125M、12层、同语料/tokenizer/优化器/日程、单seed的受控训练结果，不证明大模型/所有语料或普遍超参。§3.4明确selective硬阈值可随微小方差漂移跳几十百分点，应与连续crisp fraction配套读；§4.6过强floor质量反退、单边floor留下另一子层退化、全Boolean超比例晚训不稳均保留。对此具名纠错深入受影响数学域通过；错误方向命题不通过。Books或报告如采用修正，应明确区分原文声称与本次独立反核，不借作者措辞背书错误推导。

## R8 — 三处 Books 完整稿 PRE

完整读取 `BOOKS_PRE_SUPPLEMENT_20261113.md` 原提案及修订稿，复读 `PROJECT_CONTEXT`、`LEARNING_PHILOSOPHY`、`WRITING_GUIDE` 与当前 ROADMAP owner；实际读取 Ch5 表示目标论证与两肩、Ch16 Activation 节插点及 Gaussian 后肩、Ch22 NSA 介绍至 ASA 及相邻 selector 论证。并核 Ch4→5→6、Ch15→16→17、Ch21→22→23 的相关章节交接；不把相邻章变成第二 owner。

### A — Ch5 / WORLDVIEW-REPRESENTATION

实际解包 `SUP_RAW_V1_09487_20261113.json`，独核 §2 的测量身份、§3.1 centering 反证、Prop4 全三步证明、§4 对总 dispersion 与 identity 分量的分证和 §8 相关限制。二元条件下 KL≤chi-square、sigmoid 的1/4 Lipschitz与 `uᵀΣu≤||u||²trΣ` 连成所写下界；不需要借未采用的 general-K SELI 或多类猜想证明。修订稿已补 q(h)、qbar、D、相同category条件人口及 nats 定义，准确区分模型自己的 conditionals、理论总量下界与有限模型的identity相关观测。前文说明 loss 决定保留差异，新增给出“预测仍需类内选择时不能全压平”的受限机制，后肩再回表示坐标收益，衔接成立。7分/纠错受影响域深入证据及逐字稿 PRE 通过，不授无损压缩/通用架构。

### B — Ch16 / MODEL-FFN

R7 的 exact-v1 数学/训练反侧复用；原稿已正确修复 variance-minimizer 方向、区分 crisp 与 input-dependent，并保 variance hinge 的有限作用及 GELU/SiLU/gated 共存。位于 activation 条件计算之后、另一种非线性参数化之前，只解释 FFN 响应的训练约束，不接管 Ch5 的语义可解释性或编辑保证。5分但具名纠错/实际知识缺口触发的受影响域深入及逐字稿 PRE 通过。

### C — Ch22 / MODEL-LONG-CONTEXT

独读 COBS exact-v1 §2～5 的 mass/展开/descriptor、§3 A1～A3 与 AppendixA 的受限 ranking、§7 rank/skew/traffic 关键正反侧与 §9 相关限制。无归一mass `m_b=sum exp(qᵀk)` 的 q 已吸收 attention scale；等长块logL为共同项，二阶项为非负 covariance quadratic。GQA 需逐 query head 的 Z 归一再聚合，不能直接把裸 mass 跨 head 相加。修订稿已补齐这些条件。现有 NSA 刚提出 coarse summary+selection+local 三支路及选错风险，新段回答 summary 的统计阶数/近似责任，再交回 ASA 的层序分配，owner和衔接合理。rank升高与cheap skew的multi-key反退、NSA replication1.7B对其他约1.2B、NoPE/dense和RULER-style SFT混杂、traffic非端到端收益均未隐藏。7分必要深入及修订完整稿 PRE 通过。

仅以上每个指定插点的一段与本人一条末注获语义 PRE；共享写位仍由 root 协调，不扩大修改范围。当前未观察 Books SAVE，未签 actualPOST；实际写入后仍须读正文、完整两肩、末注及限定 diff。此 PRE 不授 DAY/actualFINAL。

## R9 — 三处 Books 唯一实际 POST

收到作者真实 SAVE/全新增与直接两侧/本人注 self-read 后，本 sole reader 实际从磁盘读回三处新增、完整两肩与本人末注；逐字与 R8 批准的完整 PRE 比较，每段实际恰好出现一次，末注各一条且位于 `## Review notes` 后。R8 的条件化理论与 R7 修正、COBS 的 scaled q/未归一mass/逐head归一及负反侧均实际保留，非只检 source marker。原两肩未被新段覆盖；新增仍在机制正文，不在末注后追加机制。限定三个文件 `git diff --check` 通过。

本次实际读回 SHA256：

- Ch5：`5c1801e3e5f1cbd43039c4e7a5fa858f8629eab488ed6d1247c35027252ad6f8`。
- Ch16：`c581a03d3ef7a4b2500530f5a116bc9b926d63f00e0b3b9c547dd634bc9b5dae`。
- Ch22：`84277f70ed515fc01f9ff085e02bd845451179110c978e0d6642d5d03426c5ed`。

结论：三 family / 三 owner 实际 POST 通过，可释放本日三个指定窄位。共享文件后续其他合法窄位改动可改变整文件SHA，不推翻本次已核段落；不重复第三 PRE/POST。来源终态、余候选 Evidence/Books 与 DAY/actualFINAL 继续按实际待办推进，不因此预授日级完成。

## R10 — 机构来源实际停止点与排除抽检

独立解包本日 SUP_RAW 原件，不使用其他日报来源结论：OpenAI RSS实际1385项，Jul10之后下一个是Jul14，未把事件发生Jul13的晚发文章移入本窗；Anthropic本日P2包含Jul13入选values，R2/R5已核。Google Research page4实际Jul15→Jul9跨窗，真实DeepMind `/blog/page/2/` 由Sep跨至Jun；月级July八条中Genesis科学条目可按范围关闭，其余七条 `DM_J1..7` 精确正文datePublished分别Jul30/30/29/21/21/16/14，均不在Jul13；原无效 `discover/blog?page=2` 不算停止依据。GooglePubs的year不视为公开日期，未取得的论文历史日片仍不能授全覆盖。

Qwen公开retrieval响应投影实际40篇，每篇都有正文 `content_datePublished`，无空字段；与extra.date分开，临窗Image3.0正文Jul16（extraJul21），不取内部git_url。Kimi Research Jul16→Apr20、DeepSeek updates Jul31→Apr24、ZAI Research SSR的blogsItems Aug14→Jun16（hasMore=true，但首批已经跨窗）、Seed Research Jul20→Jul7和public_papers第1/13页Jul23→Jul6、ERNIE真实 `/research/` Nov5→May9，实际列表均无Jul13，不把另有分页解释为必须遍历所有更老材料。

MiniMax中英目录实际Jul31→Jun9，当前Agent techblog目录最早Sep19；这仅支持当前目录无窗内条目，不证明当时Agent来源不存在。MiMo实际首页论文Jun29→Mar13；本页home chunks给博客链接，D1为Sep27、D3Jun10、D4Jun8；直接核原HTML的D5 hero-date为May30，D6/D7为Apr2026、D8Apr27、D9Apr22；V2.6入口进一步取实际article为Sep22。抽取文本不显示日期时，已回到HTML字段核足，没有以空响应授零。

Meta Research本体仍动态目录限制；但本日 `META_NEWS` 的 `/blog/` 是可读列表而非壳，包含Jul27、Jul21、Jul9 MuseSpark1.1、Jul7 MuseImage/Video、Jun29 Brain2Qwerty，公开Blog切片已经有界核查。必须区分已查Blog与未恢复Research论文目录，不把Meta整源说成完全没内容，也不把Blog零命中变成论文目录已覆盖。Hunyuan按授权已知CUA Stop平台限制保留，不重试/绕行、不认定URL违规。

普通明确排除按来源/主题/理由分层实际完整题摘抽检10个：08781/08803（Science）、09086（CV/表示）、09530/09424/08894/08774/08964/09488/09544（相关但被作者判断无足够贡献）。并独核有信号的GeoTrace09080原字段：Withdrawn=`2026-07-22T08:02:33Z`、dateInformation为v2因internal approval撤回，依合同不入选/不评分/不进Books；09306实质版本差异沿R3，不作为普通排除。

其中发现**只重开三项决定准入的事实**：09086有adaptive subpatch capacity与两段router蒸馏免额外forward，不能只按细粒度分类应用标签关闭；09488有高分辨率teacher→中分辨率feature监督及同推理预算机制，不能要求其必须重写全部既有边界；09544有多VLM、多集、steering与选择性reprompt的局部反证，不能因不证明全模型“知道”或通用自纠正而直接排除。已要求作者定点核这些原件而非全量重开185；其他7样本未发现同一错误理由。其余普通排除未逐项验证，不声称全池语义全审。

当前来源有界执行/上述已核停止点可复用；外部日片、日期保留的最后可执行恢复与三项准入重判尚未结束，不预授Coverage终态或DAY。

## R11 — 四项追加准入与标准必要 Evidence

经作者指定，从 `../daily-20260713/exact-v1-html/` 仅复用以下精确原文，不复用前日判断。分别核完整题摘、关键方法、直接对照和限制；四项都有明确待核增量，评分 `09015=6、09600=5、09029=6、08877=5` 的标准路线合理，后述具体数学/归因问题定点处理，不要求无差别全文或额外附件。

### 09015 CABS

独读 §3～4 的观测/graph/reward/mixing机制、§5完整主实验与§6代价。增量是将true-only bandit expert与**true+surrogate-aware** coupled expert的policy分开再自适应混合，不是一个纯真奖励模型加一个完全纯surrogate模型。Correlation/affinity oracle与reward oracle由离线数据学习，未执行arm的分数是推断而非新观察；bias/noise、coverage与observability仍是重要前提。三固定routing benchmarks（RouterBench/SPROUT/OpenLLMLeaderboardv2），成本权重扫描与bandit/supervised/router对照支持此有限分支；full feedback仅假想upper bound。额外encoder、RO/AO、graph、混合与随K增长的求解代价不消失；文中低RO延迟不等在线请求SLO或重负载drift验收。标准Evidence对窄机制/受测取舍通过；未核完整证明，不采best-of-both-worlds或严格regret guarantee，未核实现/复现。

### 09600 Agora

独读 §3、§4.3、§5.1～5.2/5.4及Limitations，采用范围仅一般routing/calibrated-bid机制与MuSiQue/MMLU等非Science证据，不开展SciCode/SPIQA科学应用研究。相同候选pool内 `p^gamma-beta*normalized_cost` 分配unit，static group calibrator与online posthoc update有明确责任；不把auction名称当truthful/strategyproof机制证明。MuSiQue使用数据集已给decomposition，cascade原query-level，不得把整个收益归因auction；MMLU2000同split可比较planning→auction，但71.9含ground-truth反馈的online S′，static70.7，前者只能作有可靠反馈条件下upper-bound，不能宣黑盒部署自动可得。补充分短bid与planning/composition/evaluation成本，pool互补与校准迁移仍有限。标准Evidence对校准和allocation的受限观测通过，不把scalar confidence称verified competence或普适质量提升。

### 09029 MOSAIC

独读 §3、§4关键同palette/budget/恢复对照、B1/B2/B4。teacher activations驱动local block alignment、逐层attention/FFN选择与全局恢复确实分开：teacher输入上局部MSE好不保证student前层分布兼容，global off-policy与dual-teacher on-policy再付恢复成本。约64H800×172h/11K GPUh，额外235B targets不可隐去。Block profile B1为batch16/256decode，主文实测另有96k/batch1语境，不能将加性runtime约束当跨预算端到端最优保证。文本平均仍较teacher低2.3百分点，不能宣同质量无损；KDA/GDN/MLA/SWA/FFN pruning的组合与单模块收益也分开。

额外具体形式化缺口：Eq2把KL归一分母定义为全候选最小KL；搜索含原teacher对应分支时该值可能为0，原文未明示稳定化处理。不能自造epsilon补成已验证recipe；本次只采用结构搜索与恢复分责及有限实测，不授全部数学评分可运行、全局最佳架构或净部署加速。对该窄命题标准Evidence通过，未核源码/完整运行。

### 08877 FlowDAgger

独读 §4～6、直接表1～4。逐Euler反解 `x_k=x_(k+1)-dt*v(x_k)` 的fixed-point只在dt*L<1的contraction条件下有收敛论证，不是所有神经denoiser皆保证；每correction约K*M次velocity调用，默认M5，不反传base不等免费。冻结base、只训deterministic noise policy，intervention与成功autonomous两buffer按1:1组成batch，区分它与action residual/weight LoRA/离线SFT。MetaWorld主要N50、三seed×25rollouts，与同correction stream的DAgger对照支持有限噪声空间分支；真实两平台八任务每项30rollouts、5～20干预episode仍不是生产可靠性。Held-out均值0.96→0.88、部分任务不胜baseline，不能说完全保prior；WAM minimal action-delta target也不自动保证全joint latent在原manifold。Base support、干预覆盖/一致性、逆过程病态/多模态都是边界；在这些限制内标准Evidence通过，不授任意修正大小安全、全域技能保留或无条件反演。

四项Books仍应指向当前具体正文/仅报告理由；本R11不预签已有覆盖、不授日期、DAY或actualFINAL。

## R12 — 六项必要 Evidence 与 IBFlow 具体纠错

以下 exact-v1 原件按作者本日指定复用：08837/09133用本日SUP_RAW_V1包装；09042/09385/08839/08974只读前日目录同精确ID原始HTML，不读其研究判断。六项窄命题通过必要复核，Books/日期另依实际层。

- **08837 PDE（5分）**：实际读 §4/5.1/5.5与对应限制。固定prompt贯穿episode以产生全局行为变化，VLM根据轨迹/回报更新候选prompt，canonical+exploratory mixture与mixed-backprop再让rollout服务原任务。原文明确implicit sampler、无显式Bayesian density，不能称已求精确posterior或PSRL保证。同Pi05起点/PPO设置/rollout预算对照与LIBERO/ManiSkill的局部零奖励启动支持机制；额外VLM诊断、prompt搜索与混合logprob费用不可藏，负载/任务或原prompt迁移失败时不授探索普胜。
- **09042 LfH（5分）**：精确v1题为 *Learning More from Less: Reinforcement Learning from Hindsight*。实读 §4/5.3/6及B1必要设置：只对低信号group取failed anchor，先过滤无意义轨迹，再用一个共同hindsight instruction给同组所有轨迹重评分，避免GRPO组内目标不同；与commanded GRPO项共同训练。Rephrase-only/reward-only/random-reward对照支持语义耦合增量，不只“多造奖励方差”。含prompt变化的per-step ratio是作者受限训练recipe，不授完整trajectory unbiased估计。KLbeta实际0、group8、64env等设置与VLM误标/重复无意义行为限制保留，未独立复现或证明任意任务收益。
- **09385 STEEL（6分）**：实读 IV～V：FlashAttention三stage映射AIE、Mem tile DMA布局/42-of-48端口预算、broadcast需消费者就绪，causal sparsity通过pipeline placement平衡，非新attention语义。RyzenAI9HX370/XDNA2 turbo、TorchLib/PyTorch2.1/ROCm6.4，50计时重复/25warmup与AGT50ms功率窗；BERT形状的XDNA1/DATO和Llama形状的SoC比较分开。原文部分XDNA1/2标签并不一致，不补齐为统一代际结论；9.17x/1.75x是受测attention能耗，非整LLM或所有NPU净收益。
- **08839 MoP（5分）**：实读 §3/4.2～4.3/5.1/5.3/6。共享frozen universal encoder的intermediate cross-attention probes分specific/general，训练每sample仍只提供一种模态，通过modality-interleaved共享参数更新转移，不是联合推理缺失sensor的真实信息。SigLIP+Qwen2.5、LoRA16、4H200/1epoch、8+8probes及cosine offdiagonal损失；privileged方法同数据、naive/unimodal与probe/层位/正则对照支持两域有限分支，不保证解缠语义可识别或所有encoder。严格单模态test、异构encoder未验，额外probe tokens/训练付费。
- **08974 CLAP（5分）**：实读 §4/5.1～5.2/7。动作chunk通过固定模板生成训练语言前缀，推理时语言和数值动作都自回归生成，数值动作因果读取前缀；不改head/tokenizer不等没有额外token/计算。Qwen3.5的0.8/2/4B、同LIBERO数据/一epoch/gradientsteps的VLA0为匹配主对照，不能外推其他机器人预训模型的排名；action masking是独立可选项，不混同主增量。单族/有限embodiment/benchmark和AR控制延迟限制保留，matched steps非严格等FLOPs，模板中间量不是通用推理或安全证明。
- **09133 IBFlow（5分，具名理论纠错深入）**：独读式3、A1～A4完整受影响推导、§4设置/表3～5及C限制。A18的temporal Fisher期望没有被证明等同A19的单样本spatial PMI/CFG residual；A27由I-MMSE直接写entropy∝inverse-SNR缺条件；式3在ω1精确为conditional vc，A4所谓回到unconditional manifold错误。由近似式求最大span不证明真正KL预算或closed-form最优。只采三teacher、2.3Mprompts、BF16/32A100/约1.5天训练下，dynamic teacher timestep和SNR衰减guidance的经验recipe及双组件消融；κ3已有反退、OneIG各轴未全胜teacher/ArcFlow。必要反侧已经深入核足，不采KL安全界、最优性或普遍消artifact；不因5分跳过具名纠错。

## R13 — 余六项必要 Evidence / 低分关闭

09657/09375/09197/09204从本日exact-v1 SUP_RAW读取；09024/08991仅复用前日同ID exact-v1 HTML原文，不读前日报事实。以下均经实际必要源独核，不只是作者摘要。

- **09657 visual pretraining（6分）**：读Methods、主要representation对照、Discussion及训练费用。Frozen视觉tower→foreground过滤/raster序列→projection→causal next-visual-latent InfoNCE，再与text CE混训，是通用foundation representation训练机制；不是因使用科学PDF就把科学应用研究重新纳入。TP/VP同底层PDF/起点/其他text/SFT，但PDF80B text对20B visual、总180B对120B，不是等token/等FLOPs或完全同objective。128 accelerators型号NotDisclosed、主run36h+CPT后10h SFT等费用不能省；不同benchmark pass@8/32runs/pass@1与GPT4o extraction fallback不混合。只支持受测native-document分支，attention图不证明同推理算法，不授视觉替代文本普遍最优。标准必要通过。
- **09375 Mach-Mind（5分）**：读§4.8/4.9/5.2表3与§6限制。HMPO引用2606.01934及MOPD旧机制不重新算本篇发明；可采用同Qwen3.5-35B-A3B管线专家→fusion保留边界：SWE73.80→71.10、Pinch77.10→75.90，与部分其他轴提高共存，不说zero-interference或全程无see-saw。Specialist路线/8krolloutcap、teacher分工和underlying scaffold均绑定；现有benchmark表不是统一harness下frontier成本比较，也不由token减少批准质量不损。有限反证标准必要通过，不开展HMPO旧日研究。
- **09197 routing diversity/robustness（6分）**：读§4～7与§9。HSE基于固定行为向量和cosine/hierarchical clustering；rho只测语义扰动后仍指派同actor，固定路由恒为1，不能等同正确性或模型学习专精。合成specialist二值边界/oracle1由构造，实际actor在新措辞下排序不变是测量假设；没有证明end-to-end多Agent执行稳健。Greedy max-HSE并非最优subset，EmbedLLM/KNN1反退保留。可记录受测pool结构、clean质量与指派稳定三者分账，不能给多样性普胜或专精因果。标准必要通过。
- **09024 GenCeption（5分）**：读§3/4.1～4.5关键pipeline/对照与负迁移。Clean video latent、t0、negated velocity与统一RGB/稀疏输出目标把WAN2.1改为single-pass perception；这是经训练的适配recipe，`-v=x0-epsilon`不等于精确目标latent，不能推导已学通用世界模型或生成objective的唯一因果。256v6e TPU/batch64/15ksteps和梯度裁剪/丢batch、编码文本/VAE及额外合成数据都付费；单DiT时间非整服务延迟。Joint训练的3Dkeypoint严重退化并影响dense，部分任务收益混合；与VJEPA/VideoMAE预训来源/规模混杂，不授allSOTA或普遍范式胜利。有限机制和负迁移标准必要通过。
- **09204 spectral initialization（4分关闭）**：实际读§3.1/3.2全部主要初始化/结果与§4.1反侧。GPT2medium24层/1024wide/6Btokens/90ksteps/seed1/8H20固定recipe，coarse magnitude/spectrum不普胜standard；有保留结构变化但无一致性能优势。只关闭本次采用，不把该负结果变成所有精确谱初始化无效；pretrained reuse也有ARC-C反退。明确有限设计变化与单seed边界，不进Books，关闭理由通过。
- **08991 SATS（4分关闭）**：完整题摘及关键校准/对照段核足：维持CATS gate masking，只以local MLP sensitivity预算搜索layer阈值并匹配实际稀疏度；token routing为calibration corpus得到的token-identity LUT，不是运行时完整context敏感真值。受测matched30/50%操作点有不同质量/吞吐结果，不外推免费无损；作为低分局部实现/配置变化关闭、不进Books，可通过。未声称核kernel或复现实验。

以上Books如称“已有覆盖”仍需当前具体承载正文；若仅报告，应保材料条件/局部证据不足以新增长期论点的理由。09306当前只完成版本信号与v1题摘，尚待v3必要影响域读取，不以本R13预授其终态。

## R14 — 三项 N 改判与 09306 当前修订影响域

实际解包本日 `SUP_RAW_V1_09086`、`SUP_RAW_V1_09544`，读足决定准入和采用命题的机制/对照/反侧；R10的“范围窄即排除”共同错误只在该三项受影响集合修复，不重开所有来源或185宽命中。

- **09086 SubViT**：5分准入/标准必要通过。§3/4确实保留原token并增selectedpatch subtokens、插值PE；stage1随机attention heads适配，stage2用冻结teacher逐head去region的最大feature-degradation产生router监督，推理不做额外attention-forward。DINOv1/v2同SelEx-loss和last-two-block fine-tune对照、random/mean-head及tokenmask消融支持有限表示分支；Table3是A6000、batch128**摊销每图**，K1%为3.57ms而K10%为5.21ms，不将最低预算时延配最高预算质量。K按数据集选，扩大f/K会退步；不授单请求/LLM端到端加速或subdivision凭空增加输入信息。此前仅按CV应用标签的排除撤销。
- **09544 Count-Is-There**：6分准入/标准必要通过。§3三类probe与SVCCA只支持读取/输出关系，四VLM、两族、四合成+CountBench、count1～9及三seed边界实核。§4方向明确使用GT class `w_y-w_yhat`，Fig4只有InternVL2-1B四合成，故是oracle-assisted activation干预，不是四模型均有部署无标签因果修正。§5真正可运行的detector根据heldout最佳层/threshold0.5决定reprompt，Table1比较Always与同预算Random-K；多个切片不胜Always，不能称绝对质量全胜或免费。最高15.6pp是特定切片，算子/probe/层选与第二次生成付费，不证明全模型“知道正确答案”。此前因不证明通用自纠正而排除撤销。
- **09488 SigLIP-HD**：新机制准入潜力成立，不能沿用“只是recipe”的原排除；但ICLR2026及官方同题OpenReview全文给出具体早公开信号，不能将July arXiv补传默认首公开。尚未解决first-date前仅保日期缺口，不评分、不进确定Jul13候选/Books；官方note/forum的实际访问限制及可用替代入口需在最终SOURCE终态中具名，不只写“网页打不开”。

**09306**：从前日精确原文核v1题为 *Creativity, honesty and designed forgetting emerge in small hyperbolic language models*，其auditor优于frontier/geometry/companion中心主张与当前题摘不同。进一步实际读本日 `SUP_RAW_V3_09306` 的§3.2/3.4/5/Methods受影响证据：同720 replies（360 paired、三generator）区分exposure与manifestation，在matched output resolution时exposure差异CI含0，manifestation仍由judge领先；Euclidean readout在相同frozen representation上更好，hyperbolic geometry不是此次优势机制。Manifestation label由单一自动judge构造、三个generator和监督对齐不同，仍须保其评价限制。该定点读取足以否定静默沿用旧“更大模型必不如小hyperbolic auditor”的采用路径，但不证明旧creative/forgetting所有支命题已被反驳，也不把v3新增estimand分析搬到Jul13。

09306保留家族、v1身份和实际修订信号，正面采用/Books暂缓，中心比较争议可作安全终态保留：不授v1中心结论、不支撑正面Evidence/Coverage；以后只在精确旧比较与现行修订差异、独立label/interface-controlled重验足以解决时重开。这里已读必要现行原件，不再是普通“待取v3全文”工作，也不全版本重审或另立Gate。

## R15 — 有界官方月列表补检的18个新线索校准

实际解包 `SUP_RAW_ARXIV_NAV_METADATA_20261113.json`（精确18 DOI查询、meta18/一页），完整读全部18项当前题摘与v1/登记字段。该批源于新恢复的合法格式 `/list/cs.LG/2026-07` 的本窗ID邻界相关标题浏览，不是185宽结果整体转逐篇队列；月列表不直接证明某天公告，早提交个案仍需日期恢复。

08843表征abstraction训练动力学、08925混合recovery policy-gradient、09156单剂量gain的不可识别性、09167schedule-free非凸条件分析、09202干扰/保留几何、09236forget-retain评价边界、09266Lion逐层不同scale、09287pruning saliency作为PEFT support、09405有限k InfoNCE搜索/泛化均有具体机制/反证或有效条件，允许继续必要证据，不把理论、小模型或单seed自动当排除。09156明确当前v3有v1 errata，必须恢复exact-v1中心命题和现行受影响域，不能用当前摘要填旧版。

09399 LGN/LUT从固定连接到可学习连接、连接分布/STE/去常量门及深度稳定，是直接基础神经计算与训练分支，准入继续；只在MNIST等有限任务验证，不能授LLM或硬件净速。需要证明哪些命题才读对应推导，不因此扩所有几何/传统ML材料。

另有具名早公开信号：08883明确曾以另一题目出现在ICLR Re-Align workshop，09532标ICML2026；应定点恢复同family/事件日期，不能把新arXiv登记当全球首次公开，也不能作为普通N静默抹去。08783为ICLR2024几何值BN扩展、09502为领域解释/预测应用、09084是未给具体新盲区的绿AI综述、09668为ground-truth construction立场，按实际范围/贡献理由可关闭；不是所有相关词即准入。

08789（adaptiveBayes exact accounting/intrinsic-time）和09235（SAMPAT可学习基函数/连接）也提出了具体优化/参数化命题；若关闭，需要说明为何是已知恒等式/逼近重述或未改变现有具体设计，不能只按“generic理论”判范围外。目前要求作者定点补决定准入的事实/理由，不预判全部入选、不要求完整证明。未变化的旧Evidence/三处POST继续有效；该新批不能预授DAY。

## R16 — 新批十一项必要 Evidence 与具名勘误

实际读取本日 exact-v1 SUP_RAW 的08843/09167/09202/09287/09399/09405/09235，另按指定只复用前日08925/09156/09236/09266同ID exact-v1原始HTML；09156现行v3仅核明确Errata影响域，不挪用后版新实验。以下必要方法/直接证据/限制已独核，均不意味着全部附录或代码复现。日期仍由后续逐条恢复层决定。

- **08843 表征动力学**：Ass1是readout始终处于ridge optimum的快变量极限，Ass2是正交两feature-subspace；深度改善有target abstraction高于input的条件，不是越深必好。Theorem7层间atanh关系与终层L/(L+1)插值、Theorem8 Gaussian/infinite-width下erf或leaky-ReLU attenuation边界实读；不能外推任意实际GELU。DINOv3/Gemma4局部GELU→identity消融仅支持局部表征/度量反侧，不证明整LLM能力普遍保留。仅报告窄条件化结论，必要Evidence通过。
- **08925 SafeExplorer**：§3～4.1/6/7/9和B5直接确认无recovery-density的mask score theorem只针对Jmix，非Jmain；PPO clipping、GAE和随机safe-step分母不继承exact unbiased，B5明确ratio bias。v1三locomotion环境、body五seed、总fall相对PPO233/48/26，不能混成当前摘要十seed255/43/21；训练reward含recovery，与recovery-disabled部署分开。Recovery预训/hand-designed safe-distance成本不计预算，Go1仍需fallback且非zero-fall；analytic value只在确定动力学/recovery条件精确。受限recipe必要通过，不授安全认证。
- **09156 Present but Rescaled（中心争议暂缓）**：独读v1设计、单剂量coupling和限制并对照v3完整Errata：0.43仍正，attenuation不是sign inversion；1.45−0.78=0.67非0.57，后者是不同估计量；0.88分母为full agent effect非coupling gain；additive/ablation chat swings32.3/56.0不匹配，不能识别mechanism-specific cause。另有sycophancy extraction位置、Yi样本183非200、selection与primary metric不一致等限制。保留有限模型/scaffold依赖与错误身份，中心理论正采用/Books暂缓；不以v3新EC50/剂量分析回填本窗。已核真实纠错信号，不是普通低分免审。
- **09167 schedule-free**：Ass1.1～1.3为L-smooth、bounded-below、unbiased bounded-variance oracle；§4还指定warmup步长与加权ck形式，不是所有schedule-free变体。Cor4.5/4.6给yk的stationarity率，不授泛化或最终checkpoint质量；§5 strict-saddle避免还要求C²、步长<1/L与独立绝对连续扰动，是几乎必然不收敛于strict saddle而非有限escape时间/global minimum。§6 x-eval与yk梯度结论不同，有限T PEP也不证明全T最优。条件化理论必要通过，不采未核完整证明。
- **09202 interference/retention**：§3固定feature/linear-head/quadratic realizable假设下的energy/floor身份，与deep feature漂移的path-average/remainder分开；原文泛称所有frozen-backbone PEFT/LoRA exact过宽，多层adapter可改变后层feature，不能照抄。§4实际state包含second-moment/sketch、per-task bases和held-out micro-caches，不是无状态/无条件无存储；projection/rank-cap/geometry估计付费。§5.6 frozenViT五seed主反侧：若overlap均低于阈值，gate精确退化OGD；ImageNet-R有限分享收益不等全流普胜。窄固定线性机制与可测失效分支必要通过，其他通用深网/认证扩展未采用。
- **09236 SUITE/JensUn++**：§3～5明确四topic×25facts、train/test由不同LLM生成问题，forget间接/反向/重述和retain语义距离/词法/句法边界分开；不是仅看直问拒答。First-token权重、随机answer-prefix→refusal监督与动态loss scale为具体recipe，LLMjudge及retain三例ICL仍影响测量。最近s0 retain仍降2.7～9.4pp，不能用总体低降幅掩盖；有限refusal/对抗query不证明参数信息擦除或隐私保证。必要通过，仅报告。
- **09266 LionVote**：§3/4/限制确认每tensor compound multiplier同时缩放sign-update与decoupled WD；59%决策走validation-loss tiebreaker，不是偶发细节。八seed四vision配置，ViT-C100相对Lion+0.76pp但C10−0.88pp，CNN无一致优势；cadence后选、多次validation反馈和多重比较限制均保留，不用朴素p值授普胜/无调度保证。有限layerwise scale实验必要通过，仅报告。
- **09287 Super/Supra**：§3.2～3.4/4/6确认Wanda-style分层flatten排序、BottomK fixed support和LoRA混合，匹配的是scalar trainable count非runtime。LR按heldout validation选，但主表1/3epoch和variant按test benchmark平均择优，保留selection optimism；single seed也不授显著性。H200二十stepprofile实际形成dense effective W及dense gradient，再gather sparse坐标；节省adapter/optimizer状态不等稀疏kernel净加速。参数化分责必要通过，仅报告有限取舍。
- **09399 LGN/LUT**：§2.2/2.3/3/4/6实读softmax每pin候选连接→hard argmax/soft backward STE、去常量门与residual init，直接基础神经计算增量成立；二值连接不同于通常可加权dense连接。Fixed200与trainable240epochs不严格同训练预算；95%CI来自test binomial非多seed；深6-LUT仍因离散化退化。门数/映射适配不等实际FPGA速度/能耗已测，不能推LLM普适。5分必要通过，仅报告。
- **09405 InfoNCE**：§2/3/4.2/5的iid tuples、unit-normalized embeddings、θ-ball/Lipschitz条件与finite-k搜索目标实读；population解释额外依赖负样本/绝对连续密度条件。泛化的tuple独立与tuple内部negative独立不可混为一条（部分连续性界可对任意实现数组成立）。有限k偏差含density-square与log(1+exp(2/τ)/k)，小τ可能使界无用；这不是相关batch或实际RAG语义检索保证。只采条件化finite-negative取舍，必要通过，不授全部证明已核。
- **09235 SAMPAT**：撤销generic smooth-approx排除，5分(2+1+2)准入。实际§I/II与AppA中log(affine)→exp(weighted logs)→linear sum、skip/complex weights确实定义可学习generalized product/power basis family，不只是万能逼近口号。log0不定义，principal branch及任意real powers不保证全域smooth/invertible；不把compact algebraic expression称complete interpretability。有限合成拟合与SAMPAT+外部不同预训baselines非matched因果，UCI作者自称illustration、关键预算/seed/precision未披露；只保有限可读参数化recipe，不开展材料/科学应用，不授LLM替代。必要通过，仅报告。

上述十一项与R14新增两项不会自动要求十一处改书。三处真实POST保持有效；余仅报告/已有覆盖的实际owner承载、37家族拟集合的计数与日期、八个早公开信号保留的最后恢复终态仍待canonical读回，不预授DAY/actualFINAL。

## R17 — 当前冻结稿 DAY 通过（actualFINAL 尚待真实保存）

作者正式freeze后，从磁盘读完整当前日报六部分和更新后的canonical；所核报告SHA256为 `f8e32258cc72408e3f2208a2d1ee39bd3b9920921186ca7851367e3431345149`。本层是同一sole连续DAY，不另设第三Gate，也不预签后续保存文件。

**来源/日期。** R10/R14/R15/R16实际源检查及改判保留。独立从三主题与NAV原件解包36个确定arXiv身份，逐一复算：unique=36，每条恰有唯一v1 Submitted、same DOI、findable/arxiv.content，Submitted均在Jul09T18:00:24Z～Jul10T17:57:03Z，registered均Jul13T01:28:54Z～01:44:28Z，最早界≤最晚界，依已核官方EDT日程整区间均Jul13 BJT。没有将created当公告或将可能跨日区间截成目标日；Anthropic正式Jul13日期与正文/目录一致。185宽命中和18追加AB只作发现分母，13旧事件只定点身份去重，不冒全池逐项必要审阅。

五早v1身份08775/08779/08786/08776/08789的定点abs/元数据、失败shorthand及有效月列表已处理；真实月列表无日标题，不能收紧跨日区间。另三早稿信号09488/08883/09532不当普通N：OpenReview note原件明确403 ChallengeRequiredError且forum同限已停止；ReAlign旧题检索未得first-body/version关系；独核PMLR论文页只给会议Jul06–11、卷页显式header投影Published29September2026，后者不是首公开证明。八者现已在§5具名隔离，不评分/不进确定候选/Books/正面覆盖，重开只需对应精确原件，不要求无限全球渠道排除。

Google pubs历史日片、Meta Research目录与Hunyuan已知Stop均明确受阻且与已查Blog切片分开；当前可执行的公开有界入口已处理，未用壳/无效页/平台限制授零。Hunyuan未重试绕行、未判URL违规。GeoTrace09080撤回说明保持不入选/不评分/不进Books；09306版本中心争议已读现行受影响原件，360对/720条回复已纠正，不采旧中心结论，具名重开条件合理。09156只报告有限差异和Errata，明确不支撑v1中心机制正面采用/Books，不以v3新估计量填旧贡献。外部保留均不算Evidence或Coverage通过，但已到本窗安全终态，不再伪装普通尚未读完。

**候选/Books。** 旧14行加新37=51；新批为1 Anthropic+36 arXiv，3整合/33仅报告/1暂缓，评分未为处置而修改。R2～R16必要证据和具体低分纠错逐项在报告保留；标准/深入/关闭/争议与其真实层相称。新Books三项R8完整literal PRE/R9实际POST有效，未第三次复核。另实际核当前Ch5信息存在/可读/使用与独立reader/干预正文、Ch16多项式basis/Gaussian与可执行稀疏、Ch28 returned-estimator/horizon-free及eta_global/m_l/P_l和持续预训geometry-probe、Ch23 pair/negative/consumer的具体论证，支持canonical本批条件化理论/recipe不改变当前工程资格的仅报告解释；未冒称新定理逐字已有覆盖，不因分数、小模型或single seed默认拒绝改书。报告其余处置有具体受测命题/归因和费用边界，未留下待实际写入Books的普通工作。

**实际保护/校验。** baseline当前精确SHA为启动 `dad72234e1b22b1b6abb286a36fc953d0db6fdd7c5555f1e89794b38906dae7b`；旧14行完整字节全保留；旧§4连续9168bytes、SHA `73325aa954ad3e0050c23bd0aa52861f010a5e54d304e471c183019c907f5551` 仍是当前报告完整子串。reader独立实跑V3 validator通过、限定日报/review的diffcheck通过；本次正则解析日报26个相对Markdown链接全部存在（不将此计数当全repo链接审计）。没有本reader越权Books/State/index或Git写入。

结论：**DAY通过**。本窗到期源、候选、证据、Books与外部保留已处理至安全终态，可由作者写完成声明、真实SAVE并完整self-read/限定QA后，再送同一reader核实际FINAL SHA。此时仅剩该正常保存/actualFINAL流程，不能把本R17先记成actualFINAL。

## R18 — 唯一 actualFINAL 实际保存读回通过

收到作者完成版真实SAVE、完整self-read及限定QA反馈后，本sole从磁盘重新读当前header/来源/全部候选、新证据与§5～6；一次长输出的中间截断已另读217～261行补齐，不将哈希或作者自述替代最终文本。旧§4只核冻结保护，不重审他日或扩窗。实际完成文件为 `papers/2026/07/14/README.md`：

- SHA256：`7a5ef7359ce947d381b033573f35097cb92ec4af240a8dc323db53bd024174ed`。
- bytes：`62865`；mtime：`2026-11-13T19:47:18+08:00`（文件系统实际读回的秒级显示）。
- 状态已实际为“完成”；正文51候选行，旧14全行原字节仍在，新37身份与3整合/33仅报告/1暂缓不变。
- 旧§4完整9168bytes原块仍为子串，SHA256仍 `73325aa954ad3e0050c23bd0aa52861f010a5e54d304e471c183019c907f5551`；旧小时窗/候选日期评分URL保护不变。
- Reader在该实际完成版再次独立实跑V3 validator通过；限定日报/review diffcheck无输出；日报26个相对Markdown链接仍全部存在。机器结果只作可判定一致性，不替代R2～R17语义层。

DAY后所见为完成状态/时间/复核及终态隔离措辞、早提交5项计数同步；原必要采用、反侧与Books处置未变。§5现明确所有外部保留“不用于正面证据、Books或无遗漏断言”，五跨日/三早稿、三机构日片与09306中心争议均有精确重开条件；GeoTrace撤回另作已关闭排除，未伪装待办。没有尚待扫描/判断/读源/写书的普通可执行工作；本日未释放Books写位为0（R9已全部释放），不产生新的第三Gate或下一日任务。

结论：**actualFINAL通过，本日遗漏补查完成并停止。** 本完成仅指授权Jul13自然日、旧14/旧§4冻结边界内的安全终态，不授全渠道无遗漏、争议中心结论或部署性能/安全保证。本reader只写本复核文件，未改Books/State/index、未stage/commit/push。
