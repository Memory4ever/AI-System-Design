# 本窗范围、具体准入与停止域

原件目录统一记为[D](../../02/_sources/)。以下不是由宽列表自动生成的Methods队列，而是先读完整题摘后有具体新增命题的材料。v1 HTML/PDF已取并实际题摘阅读；下载全文不等证据完成。准入已由同sole分批校准；准入后分数不因访问/Books处置改动。

## 1. 当窗拟入选与评分

原始DataCite四个主题查询及specific.json原参数/meta/links见D；57篇精确身份的当前官方轻检见[D/current-events.xml](../../02/_sources/current-events.xml)（total57，单页），未见withdraw/correction/error/revised类comment；不声称全版本审计。2507.23261是另行明确撤回排除。KLLM/current改名等身份变化已知，取v1命题、必要说明定点处理，不拿current数字替v1。

日期：57项唯一Submitted v1都在2025-07-30T18:00Z之后、Jul31T18:00Z之前；按适用2025官方schedule，最早公告Aug1T00:00Z，各same DOI的arxiv.content/findable registered最晚界在Aug1T01:27:45～01:46:37Z，整界08:00～09:46:37 BJT同Aug1。23577单DOI原件已核registered=2025-08-01T01:41:36.000Z。保原字段精度，不把Submitted/Updated/created改名公告时刻。此为arXiv公告界，不授全球首次，Self-Foveate的July同core出版方事件另行排除；SimuRA具名前身线索正核。

表中每项增量均指本篇新增的机制/证据，不以能映射章节作准入理由。分数按Design Delta+System Reach+Durability。

| 精确v1身份（HTML名同ID末5位；Seed-Prover为PDF） | 约束 → 实际增量 → 被改变的选择 | 拟分 |
| --- | --- | --- |
| 2507.23010 Invertibility of Multimodal Latent Spaces | 前向任务对齐不等逆映射语义可读 → 优化目标文本可达却产生感知混乱 → 区分target-score与可解释逆表示 | 2+1+2=5 |
| 2507.23035 KLLM | 非均匀WAQ反量化重 → 双侧index频数归约与在线极值检测 → 格式必须匹配执行consumer | 2+2+2=6 |
| 2507.23063 Math NLI | 做对数学QA不保证蕴含/数据标注 → 人类配对语料、模型共识及hypothesis-only控制 → 分测推理与生成标签可靠性 | 2+1+2=5 |
| 2507.23067 FairReason | 推理提升可能改变偏差 → 同条件SFT/KD/RL及数据配比比较 → 公平与能力须共同验收 | 2+2+2=6 |
| 2507.23083 CARoPE | 固定频率不依赖内容 → token条件head-specific旋转相位 → 用额外条件化换位置表达 | 2+1+2=5 |
| 2507.23121 Chinese Ambiguity | 单一回答置信不显示歧义 → 歧义/消歧配对揭示过信/过思考 → 评价必须允许多解释 | 2+1+2=5 |
| 2507.23135 ISO-Bench | 视觉识别不等步骤先后推断 → 图文procedural配对评测 → 时序推断与一般VLM得分分开 | 2+1+2=5 |
| 2507.23158 User Feedback | 隐式反馈不等可靠偏好标签 → 反馈内容短问收益/长问不增且依赖初始prompt → 分人口使用反馈训练 | 2+2+2=6 |
| 2507.23159 Full-Duplex-Bench v1.5 | 一味让话不等正确交互 → 四重叠事件/延迟与韵律分测 → 区分interrupt/backchannel/ambient行为合同 | 2+1+2=5 |
| 2507.23167 LENS | 平均投票忽略局部可靠性 → hidden-state轻量置信预测后选最大置信答案 → ensemble增加有监督校准而非加权投票 | 2+1+2=5 |
| 2507.23194 GEAK | 直接生成kernel难同时正确与快 → AMD测试反馈/执行迭代与基准 → correctness和speed必须同预算比较 | 2+2+2=6 |
| 2507.23202 AGD | 高频过滤未必消除攻击 → reverse diffusion噪声中的全谱target信号 → 图像保真不能签多模态安全 | 2+2+2=6 |
| 2507.23211 Negative ICL | 只取相似成功例忽略失败邻域 → 用negative检索相关positive再组合 → 失败可用于选择而非直接展示错误答案 | 2+1+2=5 |
| 2507.23220 MTM | 词袋主题难表达抽象feature → SAE特征主题及steering → 解释读出与因果控制分别评价 | 2+1+2=5 |
| 2507.23242 RL-QR（v1原题不同于current） | 不同retriever对query偏好不同 → 合成问题与GRPO训练，lexical/多模态增而semantic/hybrid失败 → 不泛通用改写 | 2+2+2=6 |
| 2507.23248 Bengali benchmark（v1原题） | 英文成绩不保跨文字泛化 → 翻译8数据/10模型与token化错误分析 → tokenizer成本与能力差距分验，不把相关称因果 | 2+1+2=5 |
| 2507.23268 PixNerd | VAE两阶段瓶颈与像素token成本 → patch neural field端到端扩散 → 表示/解码与生成共同设计 | 2+2+2=6 |
| 2507.23277 iLRM | 多视图full attention成本随输入膨胀 → compact场景迭代/两阶段attention并补高分辨信息 → 精度/视图扩展取舍 | 2+2+2=6 |
| 2507.23278 UniLiP | CLIP语义与重建冲突 → 两阶段/自蒸馏及dual-condition → 不直接用语义相似代替可生成细节 | 2+2+2=6 |
| 2507.23279 Super Experts | 平均重要性遗漏稀少结构producer → down_proj极值干预与sink衰减/生成崩溃 → 专家压缩另验特殊功能 | 2+1+3=6 |
| 2507.23284 BLiM | 候选likelihood混入先验 → 双向likelihood与CPN → 检索相关性分离易生成性 | 2+1+2=5 |
| 2507.23292 SequenceLayers | batch训练与step流式语义易漂移 → 显式state/step及等价测试contract → 状态接口与执行chunk共同定义层 | 2+2+2=6 |
| 2507.23300 FreeFine | 大几何编辑单步混合目标 → transform/inpaint/refine解耦 → 原区域与目标区域各自承担保持责任 | 2+1+2=5 |
| 2507.23311 Merging/Forgetting | 共享成绩掩盖独有知识丢失 → 受控视觉线索拆shared/task-specific保留 → 线性merge不能自动保全部知识 | 2+1+2=5 |
| 2507.23317 TP-GRPO | outcome奖励稀疏/step切分含糊 → thought级PRM与能力自适应reward → credit粒度与off-policy训练共同验 | 2+2+2=6 |
| 2507.23318 FastDriveVLA | 通用token相似度剪枝损控制前景 → 前景重建训练pruner → VLA压缩评价须绑定动作信息 | 2+1+2=5 |
| 2507.23325 FASTopoWM | 历史query传播依赖pose可靠性 → 新旧query并行与action-conditioned latent转移 → 预测状态不是当前观测认证 | 2+1+2=5 |
| 2507.23348 SWE-Debate | 独立定位易局部收敛 → 依赖传播trace/竞争讨论/MCTS → 结构化多路径定位而非多agent票数 | 2+1+2=5 |
| 2507.23361 SWE-Exp | 每issue重走失败路径 → 多层成功/失败经验bank → 经验重用必须检索并防错误迁移 | 2+1+2=5 |
| 2507.23362 Short-LVLM | NLP层剪枝不保视觉语言接口 → 重要VL tokens/层间gap修复 → 结构压缩需跨模态回归 | 2+1+2=5 |
| 2507.23370 Trae Agent | ensemble搜索/仓库理解受限 → generation/pruning/selection模块化搜索 → 推理扩展需计全候选成本 | 2+2+2=6 |
| 2507.23382 MPCC | 任务难度与约束数量易混 → 预算/时空难度分层与可行plan判定 → 规划质量分离搜索空间大小 | 2+1+2=5 |
| 2507.23386 Causal2Vec（v1原题） | causal mask与全文embedding冲突 → 双向预编码contextual token+EOS读出 → 不改mask但额外producer要计费 | 2+2+2=6 |
| 2507.23391 PLARE | 离线robot RL需reward标签 → VLM成对偏好直接contrastive policy → 省显式RM不等省偏好误差 | 2+2+2=6 |
| 2507.23453 CFE | judge可被无关答案注入 → 假ground-truth反事实二次评价 → 同时判真可作blind-attack信号非全安全保证 | 2+2+2=6 |
| 2507.23465 Role-Aware LM | 统一拒答不表达角色权限 → 分类/role-conditioned生成与攻击比较 → 模型行为控制不替后端授权 | 2+2+2=6 |
| 2507.23511 MECAT | 通用caption相似分奖励空泛 → 专家细节数据/DATE跨样本discriminability → 细节评价须区分语义近似与特异性 | 2+1+2=5 |
| 2507.23554 DICE | demo可转移/无关知识混入决策 → 因果分解/逐步检索criterion → 控制不可迁移依赖而非固定示例集 | 2+1+2=5 |
| 2507.23577 T-Detect | 作者提出以t式归一处理重尾 → 对照检验归一是否真改变检测 → 区分排序/阈值与分布解释 | 2+1+2=5 |
| 2507.23581 GraphRAG-R1 | 长检索链低效/无结构奖励 → process-constrained RL与多轮graph读取 → 检索预算进入训练目标 | 2+2+2=6 |
| 2507.23588 DiffLoRA | differential attention收益不自动迁到低秩适配 → 大部分任务反退、局部coding收益 → 不按原机制名批准PEFT改造 | 2+1+2=5 |
| 2507.23589 LLM vs Classical Planning | 文本plan不等可执行约束满足 → PDDL对照Fast Downward的失败路径 → 保留外部planner/validator | 2+1+2=5 |
| 2507.23632 Softmax/RNN | 精确指数核与有限核差异 → 无限阶递归/截断与norm消融 → 递归表示不等可行固定状态 | 2+1+3=6 |
| 2507.23674 TweakLLM | 相似cache直接返回不保个性化 → 小模型改写cache与route → 缓存命中仍需生成/质量责任 | 2+2+2=6 |
| 2507.23675 FPMD | diffusion policy多步采样慢 → variance/单步离散误差联系与mirror descent → 训练目标改变支持单步非免费蒸馏 | 2+1+2=5 |
| 2507.23682 villa-X | 相邻帧latent动作不一定利于policy → 改LAM学习及latent/action actor接口 → latent plan与真实执行分开验证 | 2+2+2=6 |
| 2507.23698 Visuomotor multi-task RL | 环境过拟合/人工task瓶颈 → cross-view goal空间+自动任务生成 → 统一目标/训练人口决定迁移边界 | 2+2+2=6 |
| 2507.23701 TextQuests | 工具成功不等内生长程探索 → 无外部工具的状态化游戏协议 → 测自包含reasoning而非产品全能力 | 2+1+2=5 |
| 2507.23751 CoT-Self-Instruct | 自生成prompt质量不足 → 先规划后生成/过滤 → 合成数据收益须绑定teacher/筛选预算 | 2+1+2=5 |
| 2507.23755 DIAS | slot重复竞争/重建监督不足 → 冗余slot重初始化和首末attention自蒸馏 → 改变表示分配而非只加物体检测任务 | 2+1+2=5 |
| 2507.23776 Cascaded Disclosure | 终答混合知识回忆与求解 → 逐段披露题目信息 → 评价协议可改变模型间差距 | 2+1+2=5 |
| 2507.23777 XSpecMesh | 长mesh串自回归慢 → 多头proposal/验证重采样/蒸馏 → 验证规则决定是否保原分布 | 2+2+2=6 |
| 2507.23779 Phi-Ground | grounding分数与端到端agent混淆 → 数据/分辨率/训练成败的受控分析 → perception与action成功分验 | 2+2+2=6 |
| 2507.23785 Gaussian Variation Field Diffusion | 4D显式拟合与高维motion成本 → 直接mesh-to-GS variation VAE+时序DiT → canonical状态与variation分别建模 | 2+2+2=6 |
| Gemini 2.5 Deep Think Aug1博客+模型卡 | 更长推理与实际产品版本混淆 → parallel thinking/RL声明及不同IMO评价协议 → 不把金牌版或best32当公开版pass1 | 1+2+2=5 |

| 2507.23536 PEFT Edge | 相同低秩适配在标准/深度卷积上有不同可折叠/内存行为 → 参数量不能代训练资源 → 分算权重与activation成本 | 2+1+2=5 |
| 2507.23771 CODA | 均匀标注未必利于选最佳模型 → 按P(best)信息增益买标签 → 选模regret与精确accuracy估计分责 | 2+1+2=5 |
| 2507.23372 UniEmo | 理解/生成条件与合成回灌混同 → expert条件与双筛选反馈 → 条件相关不等标签真值或双向无损 | 2+1+2=5 |
| 2507.23042 NovaDrive + 2507.23064 XYZ-Drive（一个家族） | goal只在下游planner消费 → goal-query前置空间读取 → 注意力接口不等真实记忆或物理安全 | 2+1+2=5 |
| 2507.23104 RASL | 大schema整段读取昂贵 → typedentity召回/选表/完整schema回装 → table cap与token预算分别验 | 2+2+2=6 |
| 2507.23319 Taboo | 普通改写默认中性 → 未要求去毒仍发生敏感类别定向迁移 → 语域保持需独立验收 | 2+1+2=5 |
| 2507.23358 TeQoDO | 人工固定ontology → SQL查询现状态/DST/更新构建ontology → 自生成schema与证据资格分开 | 2+1+2=5 |
| 2507.23404 Arabic ARS | 固定DPR交互 → 非线性adaptive relevance scorer → 编码与匹配/训练目标收益分别核验 | 2+1+2=5 |
| 2507.23407 Proactive Questioning | 做对完整题不等会问缺项 → 删变量/干扰配对及交互后训练 → 问了与问对/完成分测 | 2+1+2=5 |
| 2507.23400 MRGSEM-Sum | 固定簇数/句间单关系丢结构 → 多关系图greedySE分组与position裁组 → 分组目标和证据保留充分性分开 | 2+1+2=5 |

最新65唯一候选家族经sole分批准入（MRGSEM因具体范围误判重开，不因未用LLM排除）。原SelfFoveate/SimuRA/Seed-Prover因具名较早同core移出首次事件，不再本表评分；五项共同错误N理由已撤、四家族重开。全部候选必要层已完成，实际POST当前43；MRGSEM具体Books待PRE/落实，最终数按实际处理，不设配额。

## 2. 代表性关闭与未扩池

已有完整题摘四N与Persona core复述见启动过程§3、sole R2；新增实际读题摘N：

- 2507.23009 position paper：给出人类心理测试本体/效度批评与未来框架倡议，未给新的已执行测量机制或具体反证实验；不因position标签拒绝，而因本篇增量尚停在已知效度原则倡议。
- 2507.23336 DSBC：八类数据科学任务/三模型/三workflow及temperature比较；完整题摘未指出新增测量机制或区别已知泄漏/含糊敏感性的具体证据命题，作为应用benchmark导航，不仅凭“评估Agent”入选。
- 2507.23540 Unified PLA：多传感器+GPT4.1推理/VLA组合与一个施工路口评价；没有独立的新动作执行/安全保证机制，不能从safety-bounded标签准入。
- 2507.23437 Coflex：将已有sparse GP与多目标Bayesian search用于边缘DNN HW-NAS；未建立大模型执行/训练的新机制或边界，不能以accelerator词进入LLM系统队列。
- 2507.23778 Half-Physics：learning-free运动学SMPL-X与物理仿真，原文重点是图形人体交互，不是学习的world dynamics或VLA策略闭环；不将“物理”名词自动归入基础模型主线。
- 2507.23070 E-FineR：开集细粒度分类中的LLM候选名/改进组合，领域分类成绩不充分改变基础模型机制。
- 2507.23488 Causal Reasoning in Pieces：对Corr2Cause套用已有ToT/CoT模块化pipeline与近期推理模型，摘要收益不能分离新机制与模型替换/搜索预算；不在缺少具体设计增量时扩大审阅。

范围明确的领域应用标题只导航关闭：医学诊断/眼科/病理/试验入组，电力营销、金融情感/旅游/翻译工具体验、材料断裂/蛋白/流体模拟、城市热环境等。对应身份仍在官方API/DataCite/CL原件，不把全年/月表条目算当日已审，不为这些标题另索Methods。传统CV segmentation/feature matching/场景重建若无foundation新表示/生成机制也不纳；与iLRM/DIAS/GVF三项已给具体表示增量分开，不整类关闭。

## 3. 尚需定点日期恢复的具体项

2507.22917 TA-RAG、22925 H-MEM、22927 PRGB、22928 CoT-SAE、22931 ACC-RAG、22940 Trustworthy Reasoning：完整题摘显示潜在增量，但Submitted v1显著早于Jul30 deadline，联合最早/registered最晚界跨BJT日期，不能截取Aug1；需目标公告原件或作者明确首次公开日期。当前只定点官方abs/公告索引检索，尚未穷尽，不先标终态H、不评分/进入确定候选。22915理论综述题摘是否有实质新定理仍待限定判断，不因日期难自动去掉。

原API中2508前缀若干后延发布条目，仅按相关线索核身份/实际v1边界；提交日不等本窗，不扩当天候选也不顺带处理真实归属日。具体名单与有限恢复后果待落盘。

## 4. 后到已闭与仍隔离层（覆盖§3历史普通待办）

SelfFoveate23440：July24 ACL官方历史XML/Findings paper380同core，R8后精确排首次；SimuRA23773：作者LLM360 Feb21完整同core，R17；Seed-Prover23726：官方July23完整轻/中/重预算与lemma search core，R43。只是本次首次归属排除，不是旧日已审/永久家族重复。原分不移入其他日报。

MLESTAR与22915代表贡献N已由R36核，KimiTurbo具体N亦通过。早六中PRGB22927 July23作者README完整协议/主要结果同core，R43，移出日期请求；CoT July23 README只有patching接口/脚本，不能认完整论文先公开。其他五早提交、八后延精确资格、同一CL尾段新增恢复均见[NAVIGATION](./NAVIGATION_20261115.md)和[SOURCES](./SOURCES_20261115.md)。未确认日期的潜在贡献不评分，不把缺口算当窗候选或零命中。不存在关闭配额；本次只按实际材料裁定。

SMART-Editor23095当前官方明确withdrawn v2 Aug5、DynaSwarm23261 contenterror撤回，均不评分/Books；当前完整AB未改不能忽略withdrawn。其他NAV范围/贡献排除实际理由与读层见NAVIGATION，不将宽月列表全量送Methods。

最终当前状态：65确定家族的必要/Books逐项层均闭，44I/18owner全部实际POST（末AU R58）、15具体NC/5中心H/1Only。R58撤回PRGB旧R43仅凭commit的窗前重复签名；已读同core有效，首次公开资格和C3同标准保留，六早+八后延+八NAV=22，不评分/Books。R60完整六部分DAY已过，作者完成态保存/全稿回读与最后同sole实际FINAL另记canonical，不用本段预签。
