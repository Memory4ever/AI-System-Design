# Daily Research — 2025-12-22

**规范：** V3
**窗口：** 2025-12-21T09:00:00+08:00 ～ 2025-12-22T09:00:00+08:00
**窗口说明：** 用户授权2025已有Daily遗漏补查，保留原完整候选行、日期/评分、小时window及连续§4；新增仅前一完整BJT自然日。
**补充窗口：** 2025-12-21 ～ 2025-12-21
**冻结候选日期：** [补查前原报告](../_sources/daily-20251222/baseline-before-supplement-20261015.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T17:25:48+08:00

## 1. 结论

本轮仅补 2025-12-21 北京时间自然日。原 Atlas 候选的 12-22 08:00、URL、6 分、Ch72 整合和已复核证据不变。新增两个候选家族，均已完成必要证据审阅：Word to World 的作者技术正文，以及 Diffusion Attention 的公开 1.0 产物。前者让 Ch25 分别验收模拟内成功、参考环境回放与直接运行；后者让 Ch14 的温标设计明确限制统计可见域，不能靠最终遮罩消除前缀对未来的依赖。两处均只整合局部结论，不采用通用模拟可靠性、热核替换、校准或净加速声明。

本日确定候选共 3 家族（原 1、新 2）。原 120 个导航身份及已审证据作历史复用，不是本日公开论文池。原 67 个 arXiv 潜力项，精确登记合界将 59 个公告限定在 12-23，另 8 个不能限定精确日，但共同下界已在补窗外。Word to World 仍因独立早于 arXiv 的作者正文落窗；Diffusion Attention 由独立 artifact 落窗，而非 SSRN 的写成日期。MiMo Flash 官方首发为 12-16，GLM-4.7 已知 release 为 12-22。已隔离无法恢复的历史目录和具名版本；不宣称全源无遗漏。

## 2. 来源覆盖

原始入口、有限邻接与页尾见[原来源记录](../_sources/daily-20251222/WINDOW_REVIEW.md)与[Newton 批次来源差额](../_sources/daily-20251222/SUP_SOURCES_20261015.md)。本轮只重开未消费的组合日期界与具名线索，查询、原件字段和停止点见[本轮作者记录](../_sources/daily-20251222/REPAIR_20261121.md#2-日期恢复与有界发现)；不继承前日响应或把辅助标题逐项投入方法审阅。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Newton3本日新RSS200/1293items，全pubDate按UTC[Dec20 16Z,Dec21 16Z)过滤0，Dec18→Dec22邻接；Atlas/customers旧核心有效 | 已检查 | 仅该feed有限结果，非全Research/全机构零事件；原Atlas Dec22行冻结 |
| SRC-ANTHROPIC | 本日原Research RSC publishedOn Bloom Dec19 19:45Z→Jan8 2026，下邻Vend2 Dec18；新增Dec21位于两侧之间 | 已检查 | 有限目录切片，不展开历年payload或授全机构召回 |
| SRC-GOOGLE-AI | 原Research真实2025 Blog page1/9 Dec18至Nov12，DeepMind path4跨月/原文year-review Dec23与Scope2 Dec19、path5更旧；pubs year query仅2026 page1/772 | 受阻 | pubs历史过滤/个体首公开未恢复，Blog邻接不替论文全覆盖 |
| SRC-META-AI | 本日已实际正确results publication page3，Dec26→Dec18四watermark→Dec16 SAM Audio；后部旧推荐不当全局严格排序 | 已检查 | 仅此主线历史邻接，公告不自动授各论文first-public |
| SRC-QWEN | 作者本日壳94344bytes→969/module44467/39759→home-index，真实page_config60/文章40；Newton3另取date/extra.date，新Dec21无元数据项，邻接Layered Dec19→Dec23 | 受阻 | 有限数组/未列历史，不冒作者40日期均核或全机构零事件；不读futurebody |
| SRC-DEEPSEEK | 本日原API Docs Change Log399行，Dec1 2025→Apr24 2026，更早Sep29，无新增日可见release | 已检查 | 仅release入口，未扫全GitHub提交或全研究 |
| SRC-MOONSHOT | 本日原Blog26项至2024May29、最新Nov7；changelog159行最新Nov6/Oct27/Sep5 | 已检查 | 指定原始切片，不以迁移文档代2025全历史 |
| SRC-TENCENT-HUNYUAN | 本日原Research shell/JS→read-only publicList全部page1/20，11/11均2026；T1 README有限替代 | 受阻 | 2025原列表缺段，当前全11不等2025覆盖或UI已核 |
| SRC-ZAI | 本日原Research page2 RSC18对象及143完整core有效；本轮实际release notes GLM4.7段明确Dec22，createAt Dec21 16Z也是BJTDec22午夜 | 受阻 | 已知release窗后不追小时；迁移字段/HF artifact不代不同更早研究first-public |
| SRC-BYTEDANCE-SEED | 原Paper publish_year2025 page1 20/94，Dec15→Dec2；Blog实际type2 20/49，Dec24→Dec18→Dec16，止Dec2 | 已检查 | 有限主线邻接，旧create/update时间不自动授首公开；不扫全年 |
| SRC-BAIDU-ERNIE | 本日原中文Blog两页，Dec23→Dec9→Nov21，page2止Jun30，无下一页 | 已检查 | 指定目录未见新增日项，不展开窗外榜单或宣绝无事件 |
| SRC-XIAOMI-MIMO | 原首页、HSS Dec19/Safety Dec18 及 Flash 核心复用；[官方 Flash 首发](https://mimo.xiaomi.com/mimo-v2-flash)与[联合技术公告](https://www.lmsys.org/blog/2025-12-16-mimo-v2-flash/)同列 12-16，已知首发窗外 | 受阻 | More 历史列表仍不可得；当前首发正文及 Jan8 技报不代本窗独立实质修订原件 |
| SRC-MINIMAX | 本日原模型英文12/中文13条Dec23→Oct27；本轮实际独立Agent techblog66行/llms54行，仅2026三路径无Next | 受阻 | Agent2025历史缺段，模型Blog不代Agent，未读2026文章正文 |
| SRC-ARXIV | 用 2025 官方日程、前后两侧 exact DOI 正控和 67 个精确旧身份合界；59 个公告限 12-23，8 个跨日但全部已晚于补窗；补查多模态/世界模型/生成相关标题 1–120 of 120 一页，对选出的 10 个额外身份取登记界，均不落窗 | 受阻 | 官方目标历史公告列表未取回，日期范围检索未召回正控；本轮只支持实际组合界和定向标题追查，不宣称公告全量覆盖，不从周末、月目录首页或宽列表推零 |
| SRC-OPENREVIEW | Reflection 21354 复用原同名 PDF 身份和 note API403；LessIsMore GitHub 固定旧摘要已恢复，所指论坛遇验证门，停止该链 | 受阻 | 两处均缺正式公开资格/正文日期，GitHub 提交时间及相对 Published 都不替代 |
| SRC-MIND-LAB | 只定点恢复 `2512.18832` 的[作者技术正文](https://www.mindlab.im/zh/updates/how-world-models-unlock-scalable-agentic-rl)与作者 News，确认 12-21 独立早稿；不是每周来源扫描 | 已检查 | 只核这个家族的日精度和科学内容，不主张整站或历史逐字覆盖 |
| 表外：[Diffusion-Based-Attention](https://github.com/JDCurry/Diffusion-Based-Attention/releases/tag/1.0) | 从 SSRN 具名论文恢复精确 tag 1.0：公开于 UTC 12-20 23:23:53，非 draft；核固定提交、README、必要实现与日志，SSRN 正文 12-23 分责 | 已检查 | 目录 API403 停止；不宣称全树、复现或日志与源码构建完全对应 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Hardening Atlas against prompt injection](https://openai.com/index/hardening-atlas-against-prompt-injection/) | 2025-12-22T08:00:00+08:00 | 静态单次测试难覆盖长程恶意工作流→RL attacker用完整defender trace反事实续跑反馈继续搜索→需区别特权feedback与生产能力、训练与部署修补；2 + 2 + 2 = 6，Feynman独立准入/必要安全深入通过 | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72 Safety Control](../../../../books/part-06-ai-infrastructure/72-security.md#safety-control-从生成后过滤前移到候选与失败轨迹)，root实际写在on-policy repair后/CDI前两段及末注；Feynman非写入者POST通过 |
| [From Words to Worlds: How World Models Unlock Scalable Agentic RL](https://www.mindlab.im/zh/updates/how-world-models-unlock-scalable-agentic-rl) | 2025-12-21 | 真前缀上的单步预测不能代理长程可用性；在参考环境回放模型选择的动作，与模型内判断、直接运行分账，决定何时须付费取真实锚；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25 评测区分三种结论](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#world-model-评测要分离三种结论) |
| [Diffusion-Based Attention 1.0](https://github.com/JDCurry/Diffusion-Based-Attention/releases/tag/1.0) | 2025-12-21 | 固定 score 尺度可改为依输入自适应，但公开实现的共享温标能跨遮罩汲取未来信息；因果注意力必须限制温标的输入；2 + 1 + 2 = 5 | 深入完成 | 整合：`MODEL-SELF-ATTENTION`，[Ch14 Attention Temperature](../../../../books/part-02-model/14-self-attention.md#attention-temperature-必须随-score-gap-结构校准) |

原 Atlas 不重新计入补充窗口。两条新增分别以作者早期技术正文与精确 release 为事件，后到的 arXiv 公告、SSRN 正文或 artifact 不重复计家族。其余日期和证据边界见 §5。

## 4. 证据与知识整合

### [Hardening Atlas against prompt injection](https://openai.com/index/hardening-atlas-against-prompt-injection/)

家族SF-2025-OPENAI-ATLAS-HARDENING；公开时刻依据官方RSS `Mon, 22 Dec 2025 00:00:00 GMT`，不是从网页日精度补造。实际采用官方2025-12-22 Blog，必要核心为open challenge、RL discovery、proactive rapid response、outlook及用户限制；安全变化触发加深。Feynman21:24:39实际独立原源校准通过，21:32:35实际写后POST通过，记录见[独立结果](../_sources/daily-20251222/INDEPENDENT_REVIEW.md)。厂商能支持其公开机制和自身已rollout声明，不能支持独立评估、本地部署或实验复现。

单次输出/工具调用测试能低成本定位已知失败，仍应保留；浏览器多步攻击目标使反馈稀疏且延迟。RL attacker在推理中提出候选、调用外部simulator反事实续跑，取得defender完整reasoning/action trace继续迭代后才提交最终攻击。test-time compute属于攻击搜索，不是defender在线学习；该特权可见性须写入威胁模型，不能假定生产攻击者也有。

失败响应分为当前攻击训练checkpoint和monitoring、安全指令/外围system safeguards两条，修补对象不同，不提升执行授权。恶意inbox/辞职信例子及更新后识别只支持具名演示；视频未播放、攻击未执行。没有受控总体ASR、训练/搜索预算、独立测试或统计不确定性；hardware/precision、sampling、可比总查询成本为`Not Disclosed`。不采用普遍风险降低、deterministic guarantee或“confirmation已可靠”的主张。

具体Books对读已完成：Ch72的Safety Evaluation run保存预算与attacker/judge身份；failure repair要求独立验证、训练分责并保留poisoning/overfit；Red-team archive/integration保存coverage与effect identity，incident loop承接响应/revision。Ch78 ToolContract/Proposal实际拥有执行授权，Ch71四隔离平面不接管攻击发现，Ch73 Readiness Gates拥有发布/rollback。现成内容并非空白，局部差额仅是“特权完整trace→反事实续跑→继续攻击搜索”和训练/部署防护两个反馈出口。root已在Ch72上述Safety Control的on-policy trajectory repair后、CDI guidance前实际写入两自然段及同家族Review note；作者实际对读新增正文及前后段，Feynman实际原源→两段→repair/CDI及Ch71/73非写入者POST通过。预算记录、各自回归、敏感轨迹治理是本书工程要求，不冒称厂商实现已审计；本作者没有修改Books。

代表负侧[One in a million customers](https://openai.com/index/one-in-a-million-customers/)与Atlas同RSS时刻，核心为客户采用和75%自报新任务，没有新模型/执行机制或可归因评价协议，贡献前关闭；未无差别读客户附件。arXiv67个potential及53个负侧的具体题摘/理由见[原始记录](../_sources/daily-20251222/WINDOW_REVIEW.md)，首批初始27/23、独立改判29/21与新增修正后的38/32分开保留。新增MEEA、XG-Guard、AI Code in the Wild、committee OWASP等安全信号，以及M3-Verse、tie-out、ICAC训练挑战等反证保留具体评价/安全限制；局部、负面、小模型结果没有自动排除，后来v2/v6的新机制不偷渡v1。

新增五项不能只按传统RL、SNN或时间序列标签关闭：GMM-QF18763的非对角协方差表示与紧集连续/非紧L2假设，DGCRL18670的回报选示范前缀及逐步缩短引导，SNN Memory18575的跨模态评价混杂，EOB18610的协方差平稳条件下联合/因子化目标，以及DR-MARL18558冻结旧策略最坏情形估计器的有效性边界，均保留有限潜力。Feynman已实际读取各自exact-v1必要局部，root复用同身份、版本及窄命题同步，不冒称重读全文。分别不采用通用收敛、等条件curriculum因果、603倍硬件效率、正交即任意独立或新策略最坏情形已知；位置与原源见[五项修正](../_sources/daily-20251222/WINDOW_REVIEW.md#新增五项具体误排修正)。首公开日期仍缺，不评分、无新增Books。

Feynman实际exact-v1必要局部后重开CAN18750（时空分支/通道分组与融合顺序对照）、EEG-CSANet18689（pooling稀疏损失、residual及结构差异不显著）、VizDefender18853（图像变化证据不等攻击意图）；SchedTwin18894的32 Docker/单AMD、150合成node/walltime作业与FCFS/WFP/SJF仅为通用HPC类比，具体关闭。MCP-BIM2601.00809保留server/adapter职责、Artifact/Diff与tool-success不等model-success及并发限制；MDToC18841保留concept/探索宽度的质量成本和geometry递减收益，不以成熟组合排除。以上复用本日同身份/v1/采用命题的独立局部原源结果，不冒称作者重新读了这些全文。

DPSR18932保留潜力但不采用ε-DP正证：Feynman实际§3.3.1/3.5/3.9式9–18指出全局均值校准使其他entries分布不变的前提不足，不同Laplace scale密度比缺归一化因子、2ε直接转ε组合界等具体异议；post-processing不能修补不合法Stage1，base-budget rescale不单独证明数据依赖scale的likelihood ratio。需要合法邻接/校准权限和完整概率证明后才可采用隐私命题，不能只补日期就授安全。

以上冻结证据的“仍缺日期”和“本作者没有修改Books”分别对应旧轮停点和原角色，不否定本轮的日期恢复与 Ch25、Ch14 整合。日期更新见 §2 和 §5，未采纳的原反证不因日期恢复而移除。

### [From Words to Worlds: How World Models Unlock Scalable Agentic RL](https://www.mindlab.im/zh/updates/how-world-models-unlock-scalable-agentic-rl)

家族 `SF-2025-ARXIV-2512-18832`。本窗用作者正文的 `发布 12.21.2025` 及[作者仓库 News](https://github.com/X1AOX1A/Word2World/blob/main/README.md)，后者分列 12-21 paper/blog、12-22 code/models/data 与 12-23 arXiv；不补造发布时间。采用同家族 [arXiv exact-v1](https://arxiv.org/html/2512.18832v1) §3–5/T1–2、§6.5/T3、§7.1/T4 与附录 A.1 的协议和限制。arXiv 合界 `[2025-12-23T01:00:00Z, 2025-12-23T03:50:16Z]` 只限定 12-23 公告，不倒当早稿日期。

文本交互成本高，作者以动作与历史预测状态和奖励；真实前缀上的单步 EM 只测局部。以同一任务设定与 agent 配置对读三种成功率：agent 直接在参考环境运行（Real）、模型内交互（WM）、把模型内选出的动作拿回参考环境重放（W2R）。T2 的 Qwen2.5-7B WM + GPT-4o：WebShop 分别 29.36% / 17.43% / 16.51%，ALFWorld 58.00% / 55.90% / 57.44%。比值 W2R/Real 对低基线敏感，并非单轨迹的安全概率；StableToolBench 单轮不进该表。只针对这处迁移反侧加深：真实搜索锚改善 WebShop 的实验属于另加观测后的混合条件；按真实查询成本计费，不外推到任意开放域。

附录 A.1 使用 GPT-4o 采集，三个环境各 40K 轨迹、WebShop 70K；SFT 为 4×H100-80GB、BF16、global batch 128。T3 等量 4K 的多行为来源对部分换用的 agent 有利、对原训练分布内 agent 的平均 CR 不升；T4 增加验证预算也不是单调获益。采集、训练、预测、真实查询和回放都付费；端到端成本、服务 SLO、置信区间未披露于所采用证据。不授模拟可替代实环境或正向预测取得执行授权。Ch25 已分离预测与控制；本轮只在[三种评测结论](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#world-model-评测要分离三种结论)加入三路回放对照和低分母/观测锚边界，实际书稿已写后复核。

### [Diffusion-Based Attention 1.0](https://github.com/JDCurry/Diffusion-Based-Attention/releases/tag/1.0)

家族 `SF-2025-GITHUB-JDCURRY-DIFFUSION-BASED-ATTENTION`。[原 release 字段](https://api.github.com/repos/JDCurry/Diffusion-Based-Attention/releases/tags/1.0)的 `published_at=2025-12-20T23:23:53Z` 对应北京时间 12-21；用 tag 指向的 `35a29501d2b55f0c2e056d0c4b7f9418638d696b` 固定 README、代码与必要日志。SSRN 12-21 写成与 12-23 上线分别记，不作为当日本文。公开产物的自适应温标带来具体设计反证，故在 5 分标准要求外，只深入该实现和指标目标。

[attention 源码](https://github.com/JDCurry/Diffusion-Based-Attention/blob/35a29501d2b55f0c2e056d0c4b7f9418638d696b/diffusion_attention_torch.py#L54-L87)在实际 dot-product 配置用 `softmax(QKᵀ/(2t))`，相对常见基线只是内层 logit scale，不是独立扩散求解。[自适应分支](https://github.com/JDCurry/Diffusion-Based-Attention/blob/35a29501d2b55f0c2e056d0c4b7f9418638d696b/diffusion_attention_torch.py#L209-L233)从未经遮罩的 query/key 两轴汇总一份每 head 温标，之后才遮边。于是合法权重仍可能受未来后缀影响；逐行 mask 后若共享统计依然读未来 query，也不保证前缀不变。推断限这个 tag 的静态依赖，不声称实测量化影响。

独核实际读取的 4 层同配置固定温标与标准分支用 seq256 / batch32 / seed42 / 1 epoch，500K 是输入 token stream 配置上限不是累计训练 token；README 报 RTX A4000，dtype、重复 seed 与等算力未能确认。step500 的 logged ECE .12045→.10631 而 logged PPL 1045.96→1066.17；不能解释成正常 next-token 质量取舍：tag 的[训练/评价 runner](https://github.com/JDCurry/Diffusion-Based-Attention/blob/35a29501d2b55f0c2e056d0c4b7f9418638d696b/train_diffusion_attention.py) L369–376 先将数据标签错开一位，L226–234 的 CE 又移位，L535–540 的 ECE 则用未再移位的标签，日志与源码的构建同一性也未验证。另算统计、训练/校准和真实部署回归均付费；不采用热核替换、深度缩放律或整体校准收益。Ch17 既有前缀不变量，Ch18 既有单次标签对齐；只在[Ch14 温标小节](../../../../books/part-02-model/14-self-attention.md#attention-temperature-必须随-score-gap-结构校准)补温标可见域与固定温标退路，实际书稿已写后复核。

## 5. 缺口与下一步

无可执行的来源、候选审阅或 Books 待办。两处 Books 已实际写后复核，本轮六部分独立语义复核通过。旧轮 [Newton DAY/FINAL](../_sources/daily-20251222/SUP_INDEPENDENT_20261015.md) 和 [root 接纳](../_sources/daily-20251222/ROOT_REVIEW_20261015.md) 只对应旧稿。

本窗终态保留项不支持正面证据、Books或无遗漏断言，亦不授Coverage/Evidence或安全/性能保证。恢复时只重开具名依赖，不补整月/全分类：

- **公告与早稿**：旧 67 的公告日期差额见[组合界记录](../_sources/daily-20251222/REPAIR_20261121.md#2-日期恢复与有界发现)，八个跨日界不指定某一天；这些界仅适用于 arXiv 公告。历史官方列表未取回，后续如有可审计本窗列表或确切落窗的一次性发布/实质修订线索，只重开相应家族。LessIsMore 的 [固定 README](https://github.com/Festyve/LessIsMore/blob/fb6851a5416b950a45981dcee8f0bfae19ddecb6/README.md)能核旧摘要，不能核论坛正文公开日；[论坛验证门](https://openreview.net/forum?id=kgfTFgPxQ9)与 [Reflection](https://openreview.net/forum?id=vUtz66IHD1) 的旧 note 403 停点保留，不换入口绕行。可接受作者或出版方公开的对应精确正文与日期。GLM-4.7 已知 release 与 MiMo Flash 已知首发窗外；未知不同早稿或独立实质修订只凭原件重开。
- **历史目录**：Google Research [pubs](https://research.google/pubs/) 的 2025 过滤/个体首公开、[Qwen](https://qwen.ai/research) 有限列表之外的旧索引、[混元历史目录](https://hunyuan.tencent.com/research)、[MiniMax Agent 2025](https://agent.minimax.io/docs/techblog)、[MiMo More](https://mimo.xiaomi.com/) 未恢复。须有当时的官方历史切片或带公开日期的具名原文；当前列表、迁移日期、模型 Blog 和二次索引不替代各自缺段，不从无可执行恢复推出零命中。
- **旧反证保留**：[DPSR 18932v1](https://arxiv.org/abs/2512.18932v1) 的公告合界落 12-23；另须合法邻接、校准权限与含 scale 归一化/组合的完整概率证明方能重开其隐私采用，不因日期恢复授 ε-DP。旧 20677v6、18809v3 与其他具名后版继续仅作各自版本的证据限制。

窗外不在本日报接续。合界、补检结果不移动原候选日期，也不把未采用的导航题目批量登记为完成审阅。

## 6. 复核

复核者：01a1fd5b-94c3-7303-b951-73e7ecf9cce7（本轮唯一非作者）。

结论：通过

[本轮独立记录](../_sources/daily-20251222/REPAIR_REVIEW_20261121.md)实际核完整六部分。核得精确 DOI 组合界的 59 同日／8 跨日、额外标题 10 个踪迹、前后正控与来源停止边界；独立校准两项新增及分层负侧，未逐项二读宽目录。核对两个新增家族各自首公开事件、原分与证据限制，Ch25 和 Ch14 两处实际书稿写后复核通过。原 Atlas 与 2026-10-15 有效题摘和反侧按原身份、版本及采用命题复用，未重 Methods 或移签旧结果。核回原窗口、原行及冻结 §4；当前 V3、本地引用与限定差异检查另行复跑。外部保留项不计为覆盖通过。
