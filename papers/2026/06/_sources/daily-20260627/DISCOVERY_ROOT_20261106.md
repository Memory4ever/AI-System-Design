# Jun27 补查：MiMo 无日期卡片的有限恢复

执行者：root；访问日期：2026-11-06。只核 2026-06-26 自然日归属，复用 `ORG_IAB_ROOT_20261105.md` 实际展开的15张Blog卡、8项Paper与既有四项frontmatter日期；不重读窗外Methods，不修改既有候选日期或评分。

无日期Blog卡不是正文不存在：本轮直接打开卡片HTTP页，再跟随页面实际 `iframe src` 到官方原文。九个卡片入口及九份iframe原件均HTTP200，保存在 `ROOT_MIMO_<slug>_20261106.html` 与 `ROOT_MIMO_IFRAME_<n>_20261106.html`。编号7是旧blog1的Flash模型说明辅助身份，不是第16张卡或新增事件。V2.6入口及其实际article另存 [`ROOT_MIMO_V26_20261106.html`](../../../11/_sources/daily-20261110/mimo-v26.html) / `ROOT_MIMO_V26_ARTICLE_20261106.html`；HSS为 `ROOT_MIMO_HSS_20261106.html`。只读取标题、日期与必要身份，不核宣传指标。

| 实际卡片/原文 | 官方原字段 | 原件与处理 |
| --- | --- | --- |
| [MiMo-V2.5-ASR](https://mimo.xiaomi.com/mimo-v2-5-asr/index.html) | April 2026 | iframe0；月份已与Jun26不相交，不补造具体日 |
| [MiMo-V2.5-Pro](https://mimo.xiaomi.com/mimo-v2-5-pro/index.html) | April 27th, 2026 | iframe1；窗外 |
| [MiMo-V2.5-TTS Series](https://mimo.xiaomi.com/mimo-v2-5-tts/index.html) | April 2026 | iframe2；月份已排除本窗 |
| [MiMo-V2.5](https://mimo.xiaomi.com/mimo-v2-5/index.html) | April 22nd, 2026 | iframe3；窗外 |
| [MiMo-V2-Omni](https://mimo.xiaomi.com/mimo-v2-omni/index.html) | March 18th, 2026 | iframe4；窗外 |
| [MiMo-V2-TTS](https://mimo.xiaomi.com/mimo-v2-tts/index.html) | March 18th, 2026 | iframe5；窗外 |
| [MiMo-V2-Flash](https://mimo.xiaomi.com/mimo-v2-flash/index.html) | December 16, 2025 | iframe6；窗外，旧blog1说明不另计 |
| [MiMo-V2-Pro](https://mimo.xiaomi.com/mimo-v2-pro/index.html) | March 18th, 2026 | iframe8；窗外 |
| [Introducing MiMo-V2.6 series](https://mimo.xiaomi.com/mimo-v2-6/article.html) | September 22nd, 2026 | 实际入口 `/mimo-v2-6/` 的iframe指向该article；窗外 |
| [Humanities and Social Sciences Capability Assessment](https://mimo.xiaomi.com/blog/mimo-v2-flash-hss) | 正文 December 22, 2025；route frontmatter 2025-12-19 | 两字段不一致，但均能排除Jun26；不替其他日选择first-public或改旧报告 |

其余五张卡：Tool-Call Repetition 的既有frontmatter为2026-09-27；Code为2026-06-10；TileRT为2026-06-08；Full-Pipeline Inference为2026-05-30，原件见既有 `RAW_ORG_MIMO_ROUTES_JS_20261105.js`；Materials R&D为暂缓的AI-for-Science领域应用，按范围关闭，不为不影响处置的日期继续扩搜。

结论仅为该次实际完整15卡与Paper目录切片未新增Jun26候选。日期不是全球首次公开证明，不授MiMo全渠道零发布、全网无遗漏或技术性能结论；现有原始证据保留，未扩扫历年机构研究或重开其他日报。本轮发现层不再有“其余无日期卡HTTP尚未核”的普通待办，须由本日独立reader检查后由唯一Report作者采用。

## NAV2 去重算术与本批题摘

复算既有官方月页实际有界 `2606.26101–27377` 标题，不新增查询或用ID推日期：官方切片486唯一身份；原七主题导航280；交集204，因此额外标题282、两者并集562。canonical原“486包含280，额外206”是集合算术错误，修正原始导航数字，不增加候选或扩大需逐项关闭的队列。既有110份完整题摘中20项来自这些额外标题；其余导航仍只作主题查漏，不是候选。

本批实际读取16份精确v1完整标题/摘要，原件 `ROOT_ABS_2606.<ID>v1_20261106.html` 均HTTP200。下列是准入提案，独立校准前不冒充冻结候选/证据审阅完成。

| ID | 实际增量与拟处置 |
| --- | --- |
| 26620 | 不准入提案：发布Qwen3若干模型/层/activation-site SAE资源并展示常规reconstruction/recovery稀疏取舍与拒绝steering，题摘未提出超出新资源实例的具体新机制或解释边界。不是因局部实验/模型名排除，不否定该资源学术价值。 |
| 26629 | 拟准入6=2+2+2：逐weight重要性难隔离polysemantic知识→按SAE activation mask正则并仅留mask→重新比较持续学习保留对象/稳定-可塑预算，不能先采monosemantic真值或无旧数据全流程。 |
| 26633 | 拟准入6=2+2+2：同构设备/通信模拟→异构非均匀切分、collective与tensor resharding共用模拟→重新选择训练布局/校准边界，预测误差不是实机加速。 |
| 26701 | 不准入提案：双稀疏SpGEMM专用accelerator的动态复用/负载分配；当前题摘未建立与foundation-model实际算子/稀疏格式和执行约束的对应，不能由通用硬件加速数字推LLM kernel收益。若原文另有直接对应可定点重开，不仅因没有LLM名称而关。 |
| 26705 | 拟准入7=2+2+3：仅regularity衡量逼近复杂度→按预定gate语言编译计算电路、给规模界与non-affine资格→重新理解UAT的能力与算法/精度代价；需核模型类/parallelization假设，不普遍化所有NN。 |
| 26749 | 拟准入6=2+1+3：one-hot监督与语义几何的张力→三个控制setting中先形成后消退的结构及Gram分析→重新解释训练阶段、容量与表征稳定性，不由toy证明真实LLM终将collapse。 |
| 26783 | 拟准入7=3+2+2：原AlphaEdit范围内复现成立→架构与更长编辑/能力安全回归暴露保护界→修正无条件知识保留解释；保原范围成立，纠错只深入有关保证/评估。 |
| 26836 | 拟准入6=2+2+2：单model/single-run评价→含选择偏差校正的oracle质量-成本前沿→区分组合上界与真实可部署routing，不将82%标题当实际系统改善。 |
| 26902 | 拟准入6=2+2+2：静态合并干扰/保全专家推理费→offset恢复与离线SVD residual任务识别→比较单merged checkpoint与条件恢复的能力/状态预算；不先授无router或OOD保证。 |
| 26918 | 拟准入6=2+2+2：相似任务中沿用原action→替换/破坏任务条件的控制诊断与task-perturbed loss→重新校验训练是否依赖真正任务，不把attention相关当唯一因果。 |
| 26924 | 拟准入5=1+2+2：agent配置是未声明共享供应链→10,008repo具名测量与确定性permission/phase/编译控制实现→重新判断配置资产/采用边界；一般hash/状态机不算新机制，developer结果未证，必要Source须判断其具体增量而非术语堆砌。 |
| 26969 | 不准入提案：将visual world-module rollout作可检查推理假设的blueprint，与既有工具调用/想象rollout组合相比，题摘尚未说明新执行机制、有效条件或修正判断的证据；非因无实验形式自动拒绝，若算法具体差额明确可局部改判。 |
| 27014 | 拟准入7=2+2+3：latent predictive好坏与planning效用未对齐→conditional co-occurrence谱分解及pretrain error/regret界→重新选择latent维数与评价适用条件。 |
| 27027 | 拟准入6=2+2+2：单tool逐项检查→多description secret shares+更新trigger的组合威胁→重新界定审计/聚合后的可信边界；安全变化只深入威胁/重建/攻击条件，不把Shamir保密等同LLM必执行。 |
| 27288 | 拟准入7=2+2+3：pairwise error相关不足以判ensemble上界→all-wrong联合尾部与有限样本界→重新决定只选择成员答案的routing/voting收益；新生成/改写consumer不在同一上界。 |
| 27321 | 拟准入5=2+1+2：固定Top-k硬预算不适应有效feature复杂度→batch-active preselection两种soft正则→重新比较稀疏架构与正则互补，不由monosemantic metric授语义真值。 |

13项拟准入的精确DataCite原件 `ROOT_DOI_2606.<ID>_20261106.json` 均HTTP200。逐一核ID/DOI一致、arxiv.content、findable、唯一v1 Submitted；与官方公告/发号规则组合后最早界均 `2026-06-26T00:00:00Z`，registered最晚界依ID为：26629 01:56:35Z；26633 01:56:40Z；26705 01:58:11Z；26749 01:59:07Z；26783 01:59:51Z；26836 02:01:05Z；26902 02:02:28Z；26918 02:02:48Z；26924 02:02:56Z；27014 02:04:52Z；27027 02:05:08Z；27288 02:10:46Z；27321 02:11:32Z。全部可能区间落Jun26 BJT，helper复算bounded；不是把registered/citation_date重命名为公开时刻或全球first。

这些exact-v1页面同时提供当前版本史，实际轻量检查Comments/notice：26783有Jul7 v2、26902有Aug13 v2、26918有Oct19 v2、27321有Jul14 v2，未见撤回/勘误说明；其余本批无新增重要修订信号。26924 Comments只给复现Zenodo/ancillary来源，accepted标签不当早公开正文。必要正文出现具名早稿/冲突后仍需定点处理。未执行Methods、代码或复现；待独立准入/日期校准，不能据上述摘要预记整合或全日完成。剩余相关标题查漏仍可执行。

## 第二批：61份完整题摘的贡献判断提案

原件仍为 `ROOT_ABS_2606.<ID>v1_20261106.html`，61份均HTTP200并实际读完整摘要。不是全类题摘队列；从上述额外标题按明确相关/含糊含义定点补读，标题已明确的领域应用、传统方法和暂缓科学方向未因此扩成Methods。原45P/15N/1撤回提案经reader后到校准，将27350具体误收纠正为N，现44潜P/16N/1撤回；26215只贡献潜力仍日缺，其余43正常日门。分数针对本次增量，不给已有原则、论文热度或可能联想到的章承分。

| ID | 贡献判断及边界 |
| --- | --- |
| 26213 | N：sock-puppetry故事呈现/教育参与度pilot，没有改变模型或大模型系统的学习/执行机制。 |
| 26215 | P，2+1+2=5：全轨迹模仿→人标关键interaction window与少量skill/demo、仿真补轨迹→比较人指定约束与policy学习的分工，不把网球单域指标当贡献。 |
| 26410 | P，2+2+2=6：2D video相关→带depth prior的V-JEPA voxel lifting与action-conditioned advection→比较几何状态/预测条件，不由视觉合理证明物理真值。 |
| 26422 | P，2+1+2=5：小样本/高准确率/嵌套观测置信区间失配→区间与分层bootstrap的覆盖对照→重选LLM评价的有效N/自由度，不采用医疗或社会结论。 |
| 26423 | P，2+2+2=6：刚性pipeline/monolithic policy→semantic/predictive/reactive behavior在共同SE(3)上右乘组合→核动作修正接口/顺序与高频反馈的适用条件。 |
| 26425 | N：传统humanoid runtime-editable behavior authoring thesis，主要是操作员/BT/whole-body控制工程，不因“runtime/authoring”词引入为foundation-model机制；没有具体本项目新约束。 |
| 26428 | P，2+1+2=5：高精度接触稀疏reward难探索→task-agnostic play预训练再专门化、比较多样性与goal precision→重选具身预训练人口/迁移预算。 |
| 26432 | N：tabular foundation模型的运输经济离散选择utility适配；特定经济单调性/价值系数保证不直接建立大模型或其基础设施贡献，不因foundation名称入选。 |
| 26437 | P，2+1+2=5：支持/反驳二选一分数遮蔽同时冲突→claim×document关系与冲突数量/比例分账→改变grounding评价的证据聚合条件。 |
| 26442 | P，2+2+2=6：并行编译不等请求级proof verification→多版本/隔离/具体Lean工具服务接口→比较形式verifier的身份、任务隔离与可扩展消费边界，不把请求量当正确性证明。 |
| 26449 | P，2+1+2=5：citation看似干净不等source实际影响→correctness/citation/leave-one-resource-out三层读数→核可引用证据与consumer影响是否被混同；非将消融代理当唯一因果。 |
| 26488 | P，2+2+2=6：局部cell精度掩盖递推reasoner整体解崩溃→架构/precision对照与carry-trajectory保真→重选压缩质量Gate，不把量化数字泛化全LLM。 |
| 26490 | N：303个C函数/VeriFast prompting组合的专用benchmark；主要新增模型/提示排名和SL领域错误比例，题摘未提出超出既知可验证性与功能正确性分离的机制或有效性条件。 |
| 26525 | P，2+2+2=6：孤立statement验证遮蔽整理论定义失配→依赖signature规划与definitional equivalence评价→重选长依赖formalization的验证对象，不因Lean通过授原意正确。 |
| 26535 | P，2+1+2=5：端到端spatial QA混合感知/推理→metric scene graph+oracle干预拆误差→核诊断归因，而非只加spatial题集。 |
| 26538 | P，2+2+2=6：uniform residual深度/gradient norm代理→宽度taper、累积gradient pruning及path-count干预→重新比较层价值与norm相等的意义；不授100B普遍律。 |
| 26574 | P，2+1+2=5：混合action比较把factorization与algorithm混一起→交叉控制及branching critic PPO→比较action依赖/credit/计算取舍，不由framework名称承分。 |
| 26590 | P，2+2+2=6：target scanner消警即视repair成功→plan可达/行为/安全意图分层oracle→改变code-agent修复验收；保conditional人审分母与统计界。 |
| 26603 | P，2+2+2=6：observed handheld action混当controller desired action→按robot state路由phase-specific experts/补接触片段teleop→重选监督身份与mix策略，非仅多数据。 |
| 26627 | P，2+1+2=5：逐数据面privacy benchmark→跨surface/跨session同policy的组合测量缺口→核评价遗漏；只有该具体盲区可承分，综述归类/成熟IFC不作新机制。 |
| 26668 | P，2+1+2=5：content/style/motion LoRA交叉干扰→分解训练与保layer趋势的scale对齐→比较adapter composition身份/尺度；不先采可完美解耦。 |
| 26694 | P，2+2+2=6：普通game rollout不能归因物理参数→相同初态/action/camera下多gravity replay→比较world-model物理编辑评价，不因数据小时数承分。 |
| 26719 | P，2+1+2=5：unlearnable perturbation遇low-pass失效→跨频带mask/一致性约束→核数据保护的预处理威胁边界；不外推生成式预训练或权限保证。 |
| 26738 | P，2+1+2=5：VLM/人判高层光照合理性不等pixel transport→实拍HDR开关灯与校正摄影效应的指标→重新选择生成模型物理评价，不因新数据集本身入选。 |
| 26741 | P，2+1+2=5：视觉kinematics不能给contact真值→pressure贯通motion capture与policy监督→核跨感知/控制共用接触变量及其条件。 |
| 26772 | P，2+2+3=7：迭代参数噪声→public-trained hypernetwork消费一次DP dataset embedding并产LoRA→比较privacy预算位置/公共数据假设，而非宣所有训练免费私密。 |
| 26819 | N：IWSLT具体赛道submission、segmentation秒数与新task分数；局部长语音repetition/取舍未建立新的通用机制/评价修正。 |
| 26829 | N：MAE anomaly proposals+NOVIC的已知workspace组合与局部识别提升，题摘未给超出模块接线的新机制/成立条件或mainline设计反证。 |
| 26872 | P，2+2+2=6：whole-image reward难给局部credit→region advantage映射latent positions→重新选择flow-GRPO更新的空间信用分配。 |
| 26904 | P，2+2+2=6：帧/工具可靠性混同→具名temporal evidence接口、calibrated score消费与confidence-cost reward→核该分数是否真的改变consumer及新增费用，不预认已校准真值。 |
| 26923 | N：verification/explanation/localization合并成新image-text任务/标注集与SFT baseline；摘要只有任务/域指标增量，未指出会改变现有设计的机制或评价混杂。 |
| 26933 | P，2+2+2=6：无instrumentation的crypto误用难验→自然差异信号+differential tests沿库依赖传播→核发现与验证权限/证据，不由100漏洞数量授全部漏洞有效。 |
| 26981 | N提案：LLM候选motion+模拟reward+MPC-like重选的组合；摘要未说明超出既有receding-horizon候选选择的新执行机制、控制条件或原方案失效证据，不能只重命名闭环。 |
| 26982 | P，2+1+2=5：对话framing变动只测行为→matched lexical control/probe/steering的架构反侧→核base LLM表征与行为关联边界，非临床建议/医学效果。 |
| 26987 | P，2+1+2=5：单模型emotion轴被泛化→跨模型深度反向分布与提取corpus影响→收窄representation probe的普遍性；不赋模型真实情绪。 |
| 27005 | N：一般多classifier fairness/latency合成utility+标准反馈控制模拟，未建立真实大模型资源/执行机制的对应，不从HJB/Lyapunov术语推生产平台收益。 |
| 27036 | P，2+2+2=6：latent affordance/单contact点缺明确关节约束→semantic anchor关系图转SE(3)物理manifold→比较foundation perception输出与确定性执行的边界。 |
| 27045 | N：软件工程成熟原则的spec/context/drift-gate综合设计，摘要未提供改变现有Agent设计的新机制/有效边界；不把本项目熟悉的“context”问题当准入捷径。 |
| 27088 | P，2+1+2=5：仅局部neural mesh refinement→跨scale序列/保拓扑coordinate offset与global-local接口→核native 3D生成表示与固定topology条件，而非只换任务名套AR。 |
| 27089 | P，2+2+2=6：单一结构/任务pruning→tree mixed-policy覆盖MoE/DiT与已蒸馏模型→比较压缩单位、任务与24GB可行性条件，不采无损倍率。 |
| 27095 | N：固定random reservoir+SLDA的exemplar-free image classifier组合/跨split结果；未建立对当前大模型学习或infra的具体新约束，不以“continual”词直接对应Books。 |
| 27147 | P，2+2+2=6：外部过滤/整模更新→自判pair构造harmful space并改AR visual codebook→核安全更新面/反馈闭环及良性质量，不采自评=安全。 |
| 27154 | P，2+2+2=6：只root-cause label容许pattern match→具名fault injection重建前向传播路径→改RCA agent的过程证据验收，不把新题数量承分。 |
| 27163 | P，2+1+2=5：VLA policy/critic割裂→同网success/progress读数用于advantage/在线失败/候选选择→核共享预测的可靠性与异步训练配方条件，不由competition名次承分。 |
| 27188 | N：确定性BPM engine外围policy-governed task/decision/flow hooks及贷款demo，摘要未建立超出既有engine-authority/LLM-proposal分离的新机制或证据；不从TDF新名称造owner缺口。 |
| 27239 | 撤回排除：当前官方页明确“This paper has been withdrawn”，v2 Jul7说明本应替换旧2605.03452，后续更新归旧ID。取消本次准入/评分提案，不作为selected或Books证据；仅留原始撤回/身份路由依据，不自行重开May旧日。 |
| 27246 | P，2+1+3=6：solvable GAN只单一/diagonal latent→effective second moment下的学习率/噪声/可恢复谱区间→核相关性何时助益或失稳，不授真实GAN普遍动力学。 |
| 27251 | P，2+2+2=6：open-loop技能/无界memory→异步visual preemption+event-boundary memory与统一cyber-physical action→核长期行动中中断/验证的控制权。 |
| 27275 | N：历史语料的tokenization/surprisal/embedding/prompt测量；摘要的跨语言局部实例与相似度代理未建立超出既有编码成本不等理解能力的新机制/评价修正，不采cosine即语义安全。 |
| 27287 | P，2+1+2=5：单攻击者case忽略相互干扰→攻击流行度/候选质量的控制对照→核prompt-injection评价人口边界，不导出招聘公平或普遍安全结论。 |
| 27295 | P，2+2+2=6：dense visual监督掩盖语言action→无视觉LA预训练/混训与相同预算对照→重新选择VLA条件训练接口。 |
| 27307 | N：按semantic category合成visuo-olfactory pairs并用既有dense alignment，主要新增modality数据/任务与指标，摘要未给超出该领域扩展的新机制/适用性证据；不因新感官模态自动扩章。 |
| 27313 | P，2+2+2=6：continuous semantics与discrete detail冲突→text-aligned stage+proximal compact/head-wise位置quantization→核任意分辨率codec的语义/重建/训练费取舍。 |
| 27326 | P，2+2+2=6：world rollout视觉流畅遮蔽transition漂移→分pipeline hallucination信号及coverage采样/在线补数据→核失效检测与缓解范围，不采所有hallucination唯数据论。 |
| 27344 | P，2+1+2=5：真实触觉waveform难仿真→contact/slip中间表示分开estimator训练与simulation policy→核sim-real观测/动作接口与失配。 |
| 27350 | N（独核纠偏）：AB列cyclic tool图、model/tool隔离、profiling/fault-tolerant与五case-study，尚无超出成熟异构workflow能力的新执行机制、成立条件或反证。root原6分仅提案已取消，不以工具/开源/规模名称承分，也不进Methods强造gap。 |
| 27353 | P，2+1+2=5：每次环境变动在线residual refit→从近期交互推断recurring latent condition并共同条件化model/policy→核识别与学习的时效/状态分工，不采真实环境总可识别。 |
| 27354 | N：PDE surrogate/residual修正的科学计算研究；按当前AI-for-Science暂缓，不通过“误差/验证”通用owner引回。 |
| 27364 | P，2+2+2=6：view-dependent pixel world→world-coordinate mesh trajectory的一次diffusion与time/space/object分解→核几何环境预测的表示/概率及物理约束边界，非PDE科学应用。 |
| 27371 | P，2+2+2=6：同条件flow多样性collapse→内部feature batch dispersion与所称manifold regularizer→比较无外部reward的采样分支，不先认该projection为真实data manifold。 |
| 27374 | P，2+2+2=6：continual imitation留真实replay受存储约束→WAM递归合成先前task replay→核视觉退化/action-observation一致性对遗忘的限制。 |

以上61项尚未获得独立准入/日门或必要Source完成，普通可执行工作继续，不改旧日期/评分、不预增年度已验日数。标题补检剩余范围与日期确认须按实际记录收尾，不因抓取成功宣无遗漏。

后到日期/notice初核：46份原始DOI均真实HTTP200，45个区间按相同官方规则/helper为Jun26 BJT；唯一26215 Submitted=2026-06-24T17:56:30Z、registered=2026-06-26T01:47:39Z，可能跨Jun25–26，不能截成Jun26，也不先列确定候选。27239虽日界可限Jun26，但当前官方撤回优先，见 `ROOT_NOTICE_2606.27239_20261106.html` 与[官方现页](https://arxiv.org/abs/2606.27239)；该ID不入选/不评分。其余44项拟正常候选的原始逐项Submitted/registered/client/findable与版本字段保于上述ROOT_DOI/ROOT_ABS文件；最早界均2026-06-26T00:00:00Z，最晚界01:51:54Z–02:12:44Z，同一个BJT自然日。accepted/venue/competition标签未被当作旧完整正文或实际公开日；必要Source若有具名早正文/更正仍定点处理，不要求证明全球first。

26215有限恢复：精确标题检索只沿作者具名[项目](https://ilonadem.github.io/tasknpoint_website/)和第一作者[公开discussion](https://github.com/mujocolab/mjlab/discussions/1066)核日期，原件 `ROOT_DATE_26215_PROJECT_20261106.html` / `ROOT_DATE_26215_DISCUSSION_20261106.html` 均HTTP200。项目有同四作者/实质内容/Paper链接，但无明确公开日期；discussion完整原timestamp为2026-06-26T18:13:43Z，即Jun27 BJT02:13:43，不是搜索摘要所写“June26”就算本窗。该后到分享不能区分本paper于Jun25还是Jun26已公开，亦不另造Jun26 release来绕开paper归属问题。只隔离这一具体日界，不评分/Books/零命中，重开需paper-specific官方公告日、作者首完整正文的dated公开依据或能合法收紧该界的原字段；未声称所有互联网渠道永不可恢复，不重开Jun28或追查所有作者社交历史。

## 第三批：19份含糊标题的完整题摘

原件 `ROOT_ABS_2606.<ID>v1_20261106.html` 均真实200并已实际读完整题摘/当前notice及Comments/版本史。拟5P/14具体N，待独立校准；未读Methods、不因数学/基础模型字眼自动准入。

| ID | 实际判断提案 |
| --- | --- |
| 26169 | N：NAS-GAN综述分类、方法优劣和需更好metrics的一般建议，未具名新机制/评价混杂或设计反证。 |
| 26246 | N：LLM将metadata/论文转markdown与多阶段report agent的常见pipeline及检索/报告分数，未说明新执行机制或适用性修正；不因与本项目相像承分。 |
| 26273 | P，2+1+3=6：硬equivariant架构与augmentation之争→指数族variational BNN达到exact equivariance的条件/误差及symmetrization→收窄数据增强可代结构的资格，不外推Transformer。 |
| 26316 | P，2+1+3=6：PL-SGD相关样本high-prob混合时间二次预算→lag-blocking线性界及heavy-tail block clipping/下界→重选相关梯度的有效样本预算，不授一般LLM目标满足PL。 |
| 26350 | P，2+1+2=5：金融task孤岛→同执行/验证接口中的host-side verifier隔离与deferred resolution→核RL rollout评价时效/泄漏边界；金融产品/收益不入采用命题。 |
| 26398 | N：V2X感知用saliency pruning+RVQ+位置索引的常见组合/bitrate与simulated LoRa数字，未给新codec机制或有效性边界；不从DINO/压缩名字泛化LLM收益。 |
| 26452 | N：词/字符channel的小型similarity encoder用于speech-adjacent分类与模型大小对比，是特定任务组合/指标增量，未有长期模型/系统设计修正。 |
| 26467 | N：TabPFN的因果structure/outcome预测扩展，不是当前LLM及其infra主线，仅foundation名称不构成联系。 |
| 26497 | N：经典数据同化的ensemble Bayesian filter/科学动力学估计；未形成当前大模型或生成环境模型的新机制链，按科学应用边界不通过uncertainty通用节点引回。 |
| 26763 | N：周期INR用于多维数据恢复的harmonic superposition/谱prior，局部拟合稳定与恢复分数未建立当前foundation-model表示/训练的具体条件变化；不从“稳定/深度”类比承分。 |
| 26913 | N：传统graphics中per-material texture compressor由hypernetwork代逐材优化，是该领域既有方法扩展，未建立多模态foundation codec/大模型部署的新约束。 |
| 26973 | P，2+1+2=5：过滤/soft权重仍会让伪label辅助梯度冲突→以监督anchor投影辅助梯度并处理mini-batch噪声→核局部first-order不冲突与整体学习收益的资格，不采全模型下降/安全保证。 |
| 26975 | N：经典kernel empirical-Bayes二阶XMSE shrinkage权重与控制benchmark，未建立当前模型学习或infra的具体增量，不借regularization通用词入选。 |
| 27082 | N：光滑非凸目标的comparison-oracle stationarity/量子query理论，没有具体当前模型训练/反馈协议对应；不把任意optimization定理都纳主线。 |
| 27199 | P，2+1+2=5：forecast泄漏只做输出审计→跨任务SAE feature介入/不奏效的lookahead方向反侧→核历史时间条件与模型真实使用未来信息的关系，非预测业务效果。 |
| 27258 | N：一般OO模块分解的软件方法论，不是AI模型/Agent runtime研究。 |
| 27282 | N：Ridge time-series预处理调参及域benchmark排名，摘要未给当前LLM系统可迁移的新机制/条件；不以“胜Transformer”标题承分。 |
| 27319 | N：RV32I衍生IMPLY memristive通用低功耗MCU/环境sensor仿真，非大模型accelerator/执行机制；Comments还具名源自June2025 BSc thesis，不追窗内日门或Methods。 |
| 27315 | N：GEQ与Blackwell的算法归约/在线优化framework关系，没有给当前模型或系统选择的具体联系，不因calibration/gradient成熟概念扩池。 |

五P精确DOI原件同ROOT_DOI命名，ID/client/arxiv.content/findable/唯一v1均核。Submitted及registered为：26273 June24T18:12:58Z/June26T01:48:54Z；26316 June24T19:00:56Z/June26T01:49:53Z；26350 June24T19:42:55Z/June26T01:50:37Z；26973 June25T12:45:42Z/June26T02:03:59Z；27199 June25T15:59:20Z/June26T02:08:46Z；联合区间均Jun26 BJT。26350后v2/v3与27199后v2只记录，不自动比版或重评分；未见具名withdraw/erratum。必要原文若显示具体早正文/修订信号，仍只恢复该项。

## 第四批：最后23份含糊/可能相关标题

同ROOT_ABS命名的23份精确v1原件均HTTP200、完整题摘实际读完；不沿机构历史或整月继续扩搜。11P/12N提案待独立校准。

| ID | 实际判断提案 |
| --- | --- |
| 26109 | N：临床eating-disorder persona的psychometric稳定/准确率研究，输出症状偏差未给新的模型机制或可迁移系统条件；不把患者模拟案例引回主线。 |
| 26203 | N：LLM辅助DAO/A2A治理discourse/参与不平等分析，非协议执行/权限机制，名称Agent Infrastructure不构成联系。 |
| 26392 | P，2+1+2=5：任务reward难塑出可用行为→向off-policy replay注入同MDP controller transitions而不改reward/objective→核状态人口如何传递行为偏好及更新偏差，不只因机器人成功率。 |
| 26487 | P，2+1+2=5：连续数值被语言token界面破坏→digit-wise multiwavelet embedding直接覆盖token表示→核数值格式/尺度与LLM输入接口，不采任意forecast必改善。 |
| 26494 | N：Clinical Harness仅列register/orchestrate/guard/monitor与osteoporosis例，未给超出成熟runtime治理的实际机制或证据；不以“harness”造Books缺口。 |
| 26507 | N：音乐选择、diffusion舞蹈生成和用户pose比较平台/user study，主要是应用体验，不改变模型/系统设计。 |
| 26508 | N：摄像头/纸键盘检测与指甲颜色算法的HCI原型，没有大模型/infra新机制。 |
| 26602 | P，2+1+2=5：显式文字cue/低分辨率测试掩盖自主跨图细节→隐式cue与近2K多图诊断→核MLLM评价输入条件；不采multiple-choice就消除所有metric偏差。 |
| 26662 | N提案：sparse graphon上的GNDE size-transfer/adjoint与Euler极限定理，未把这些特定graph dynamics条件接到当前foundation-model学习/执行选择；不因Neural ODE即映射world model。 |
| 26687 | P，2+1+2=5：continual NF参数隔离可能破坏可逆/Jacobian→affine coupling subnet内frozen base+task LoRA→核适配面保结构资格及correct-routing前提，不由anomaly AUROC承分。 |
| 26711 | N：SAM3 soft concept embedding调优+uncertainty/box一致性的medical annotation组合，题摘未给超出既有prompt适配/人工纠错回路的新机制或成立边界；不因冻结foundation模型就入选。 |
| 26734 | P，2+1+2=5：open-vocab detector噪声鲁棒性归因不明→逐层controlled degradation与对象规模/dataset反侧→重新选择backbone/评估人口，非检测domain指标。 |
| 26839 | P，2+1+2=5：单action loss让encoder几何不区分有序action→ordinal neural-collapse约束单轴/类内方差→核representation prior和后续policy的条件，不授通用一维状态。 |
| 26930 | P，2+2+2=6：纯on-policy图像GRPO受已有生成support限制→inversion给真实图latent/transition概率并入group→核proposal人口/概率及reward信用接口；portrait reward实例不单独承分。 |
| 26994 | N提案：referring-video segmentation加learnable Event Query与object/pixel hybrid学习，题摘主要是任务模块/表征组合与五bench分数，未给长期新机制或适用性反证。 |
| 27023 | P，2+1+2=5：只看文本confidence忽略视觉依赖→image presence×text integrity factorial信号进入calibration/alignment loss→核置信校准与模态利用分责；medical效果不作为本项目结论。 |
| 27122 | P，2+1+2=5：整份语言迁移难保持可验证状态→feature-reduced完整可测试milestone再恢复功能→核code-agent长任务的中间验收单位，保heldout/已见tests分账。 |
| 27215 | N：经典classifier黑盒logit下GA/GloVe换词攻击及扰词/时间对比，未改变当前LLM生成/Agent协议或新发布安全约束；读完安全相关题摘，不仅按域标签跳过。 |
| 27291 | P，2+2+2=6：训练judge/RLoptimizer收益归因混杂→固定复制reward漏洞、比较critic-free/group-normalized更新→核reward floor/评价judge身份，限单task不授GRPO普遍更易hack。 |
| 27314 | N：间接语言编码taxonomy放进prompt改善社媒classification；主要是语言类别/任务分数，不是LLM执行、moderation安全保证或新威胁机制。 |
| 27332 | P，2+2+2=6：只2D位置移动难保持场景关系→depth-aware RoPE spatial-field干预+PEFT→核位置表示如何影响生成及几何保真，不把转坐标当真实3D可控证明。 |
| 27339 | N：既有SAM tracker+region bridge/matting heads接线、图像训练/视频任务结果，未给超出tracker/细节head分工的新机制或有效条件；非因SAM名称排除。 |
| 27361 | N：molecular equilibrium/peptide Boltzmann sampling是当前暂缓AI-for-Science，虽借AR/LLM架构也不通过生成范式节点引回。 |

11P的ROOT_DOI原件逐身份/client/findable/唯一v1与current notice已核，联合最早界均Jun26T00:00:00Z、registered上界为26392 01:51:31Z；26487 01:53:33Z；26602 01:56:00Z；26687 01:57:48Z；26734 01:58:47Z；26839 02:01:08Z；26930 02:03:04Z；27023 02:05:03Z；27122 02:07:08Z；27291 02:10:50Z；27332 02:11:48Z，均同Jun26 BJT。26392/26687/26734/26839后版只作版本路由，当前未见具名withdraw/erratum；camera-ready/accepted不证明早正文日期，必要原文有具体线索时再定点核。未据API成功赋予完整证据或Books完成。

## NAV2 其余明确标题范围与停止点

上述官方额外282身份恰为：20项既有完整题摘（AB7）+本轮119项完整题摘+以下143项标题明确的范围关闭。143的身份/完整标题保留于既有官方月页原件，各组按标题语义人工判断；代码只复核集合，无关键词/正则代替语义准入。未读这143的摘要、正文或附件，也不据它们声明任何技术主张正确；标题若被独核发现含糊或可能有主线贡献，就只补该具名摘要。普通域应用和传统方法不因出现AI、model、agent、infra或neural而进入候选。

以下ID均为`2606.<ID>`，每项只属一组，143个唯一、无重复/差额：

| 标题关闭理由 | 明确身份 |
| --- | --- |
| 49项医学/自然科学/农业/科学工程应用：预测疾病/病理、fMRI/生理、PDE/量子/天气、领域材料/遥感/生物等，不是当前大模型学习/infra机制；暂缓科学方向不通过通用data/eval节点回引 | 26128,26165,26179,26194,26204,26205,26236,26260,26279,26299,26312,26359,26361,26399,26421,26431,26448,26468,26520,26561,26563,26634,26647,26706,26710,26716,26718,26722,26757,26816,26828,26874,26879,26880,26898,26901,26955,27001,27002,27018,27029,27084,27119,27126,27140,27174,27285,27304,27334 |
| 36项具体业务/社会法律/经济/语言学/使用研究：将模型用于金融、分类、文献或治理/用户现象分析，不把任务/行业或参与关系当模型执行、训练、协议的新机制 | 26111,26112,26114,26115,26117,26118,26173,26189,26277,26346,26360,26382,26400,26485,26489,26522,26593,26595,26690,26698,26803,26845,26866,26963,26970,27039,27069,27106,27206,27228,27233,27234,27274,27302,27316,27347 |
| 30项传统视觉/几何/控制或特定任务方法：机器人本身不等VLA机制，普通vision/轨迹/pose/控制/图像恢复/低资源LoRA应用未显示foundation-model或系统约束增量；保留其领域意义但不送Methods | 26188,26295,26313,26315,26317,26465,26533,26557,26559,26609,26615,26616,26618,26636,26643,26661,26700,26715,26754,26780,26812,26849,26850,26863,26928,27071,27201,27214,27223,27257 |
| 21项一般CS/network/hardware/数学工具：普通路由、共识、MCU、query/database、无线、编程方法或游戏形式，不由“分布式/硬件/安全”泛词映射成LLM infra | 26125,26137,26139,26177,26192,26254,26292,26308,26369,26385,26386,26426,26567,26765,26885,27051,27068,27041,27138,27217,27250 |
| 7项一般方法/任务理论：fairness、GNN代数任务、lattice oracle、prophet inequality、clustering、tabular Q-learning变体和GNN跨域综述；目前未显示与当前模型能力/训练/推理/平台选择的具体联系，不将全ML/数学扩为每日任务 | 26200,26212,26418,26893,27061,27112,27202 |

独核建议分层标题样本：科学26165/26279/26563/26955/27119；社会/应用26111/26117/26382/27234/27347；传统任务26188/26618/26715/27257；一般CS26177/26385/27051；一般方法26212/27112。实际复核样本/结果由reader记录；这不是把抽检说成143摘要全量核验。

至此root的NAV2额外标题发现已到上述有限停止点，不继续月页缺失中段或其他月份/分类。原七theme280导航是否还有未路由的真实潜相关标题，仍须由writer/reader核已有有效记录，不能仅由该额外282结束代替；明确普通待办不得改终态保留。日级候选冻结/完整验收仍在后续，不由root发现笔记宣告。

## 标题抽检的具名修正

reader R116实际抽19/143完整标题，对26618/27234/26715补读精确v1完整AB，记录在 `DISCOVERY_READER_NOV06_TITLE_SAMPLE.md`（实际web阅读，不冒本地HTML已保存）。26618漏收已纠正：26h两语言同adapter中一强一弱、rank增加反退及val-loss选rank与MOS选rank分离，足以核LoRA支持人口/评价选择边界，不是仅新语言分数；拟2+1+2=5，尚未Methods。root核其精确DataCite原件 `ROOT_DOI_2606.26618_20261106.json`：arxiv.content/findable/唯一v1 Jun25T05:27:18Z，registered Jun26T01:56:20Z，联合Jun26 BJT。独核后可入表，未提前记Source/Books完成。

同组只有此一低资源adapter标题；root定点补相近low-resource理由的26112完整v1AB，实际200原件同ROOT_ABS命名。它是WordNet转instruction pairs+既有4bit LoRA的Hindi教学chatbot及pedagogical分数，未有新的模型/训练/系统条件，具体N成立；不是低资源语言本身不入选。27234安全相关AB只社会伤害/使用分布，未有新bypass/mitigation或执行条件；26715是graphics inverse-material恢复，二者仍N，理由以reader笔记为准。143原title组现139仅标题+4完整AB（1P/3N），不得继续称143全为title-only或全摘要核验。除这一具名误判及相近理由条目，没有据抽检重跑143全文；这也不把抽样称全量语义证明。

## 原七主题的最后32个具名题摘缺层

writer定点对canonical旧停点884行和全部已成AB层确认这32没有先前完整AB记录；root实际取得并逐一读完精确v1完整题摘，ROOT_ABS同命名全部200，不是重读旧源或用metadata列表冒审阅。以下28P/4N提案待独立校准；其余旧280的已成层仍复用，不扩全类。

| ID | 新增命题与拟评分/处置 |
| --- | --- |
| 27091 | P，3+2+2=7：security classifier heldout精度提高却引入behavior-preserving evasion→继承circuit干预/indicator角色漂移对照→核SFT后应覆盖的变换空间，不采所有安全finetune更危险。 |
| 27103 | P，2+1+2=5：riddle高准确可能只取surface策略→结构相似/内容需literal的对照→核reasoning评价是否测策略切换，不证明错误必为训练集记忆。 |
| 27123 | N提案：traffic diffusion接proposal/compact action latent/test-time guidance的任务组合与Waymo指标，摘要未说明超出已知初始化/引导的新机制或通用有效边界，不由closed-loop词承分。 |
| 27136 | P，2+2+2=6：外部经验rule与更新policy不同步→同轨迹联合修改rule pool和weights→核两类学习状态的对齐与反馈权力。 |
| 27144 | P，2+1+2=5：共享VLA action expert阶段冲突→phase predictor/aux alignment+两段MoE训练→核phase监督与部署路由可得条件。 |
| 27146 | N提案：feasibility/explanation/reflection三模块和两阶段训练的VLA harness，题摘未给超出普通检测-反思-纠正loop的新执行机制/可靠性条件；不由operator新名或成功率升级准入。 |
| 27161 | P，2+1+2=5：单relevance/diversity选择在预算不同时失效→带动态coverage的greedy子集与text-aware细化→核pruning预算下criteria取舍。AB“first principles”含糊，root仅定点实际读[§3.1/3.3及4.1](https://arxiv.org/html/2606.27161v1#S4.SS1)：目标MI与实际normalized attention+coverage+diversity代理不是同一个保证，确定有可核的选择算子/预算条件，而不凭原则名入选；尚未完整Source/证据完成，不授optimal/无损。 |
| 27171 | P，2+1+2=5：mini-batch梯度噪声/VR额外成本→finite population+aux gradient-prediction模型辅助估计→核估计器偏差/方差和aux成本，不以epoch少当walltime。 |
| 27180 | P，2+1+2=5：VLM reward易hack且费用高→small-VLM偏好学习potential再用于PBRS→核potential身份/边界与原optimal-policy资格，非低精度label总无害。 |
| 27187 | P，2+1+2=5：binary harm命中遮蔽需外部context的判断→observable/clip-internal/beyond-clip分层及boundary驱动检索→核证据域/动态检索的控制边界，不由MCQ分数授安全。 |
| 27192 | P，2+2+2=6：side feature作用难归因→projected likelihood-score代理的aux alignment→核condition sidebranch的目标/额外训练和推理资格。 |
| 27205 | P，2+2+2=6：量化后总修复数相近掩盖具体解集/端到端成本变动→weight/KV/model/task受控对照→核quantization的质量/时延/能耗验收，不采单bitwidth冠军。 |
| 27210 | P，2+2+2=6：reasoning长度不等intent faithful→显式intent中间监督/错误偏好/GRPO reward跨配方→核安全classifier监督对象，非小数据必泛化。 |
| 27237 | P，2+2+3=7：LM weights被当单一fact KB→同事实不同task不共现及参数定位/CoT干预→核事实提问形式与参数路径的耦合，不授唯一知识存储因果。 |
| 27240 | N：SPM/异构CGRA的FFT/GEMM与seizure-transformer对比，所述本地复用/面积取舍是既有架构选择在该平台的测量，未有新的大模型执行机制/边界；不借GEMM或Transformer字眼准入。 |
| 27242 | P，2+2+3=7：activation similarity不能辨同表示不同head-error更新→Fisher alignment的joint activation-error kernel embedding与streaming sketch→核LLM transfer/source选择的评价对象。科学字符串任务不作为领域结论，通用共享head理论及Llama verbalizer控制建立主线联系，不绕回科学应用。 |
| 27243 | N提案：industrial recsys architecture agent的verification cascade/风险分级与“architecture gradient”反馈汇总，目前只有成熟workflow能力组合及业务案例，未给新的通用执行/验证机制；不从13x或GMV承分。 |
| 27268 | P，2+1+2=5：reasoning/action分开TTS与当前obs不足→history-aware成对采样/评分/反馈→核联合候选与history验证的范围，不将更多采样等同正确/安全。 |
| 27280 | P，2+2+2=6：ANN快但误差/不可复现→训练major/minor规范后用真实minor上界作exact branch-and-bound→核表示和检索共同定义的exactness，不授未改原embedding/hardware浮点确定性。 |
| 27281 | P，2+1+2=5：本地重复采样费大→typed finite-domain翻译/traceability检查/solver替代→核支持问题类与model-dependent失败，不授solver正确就原意正确。 |
| 27306 | P，2+1+2=5：翻译cascade各阶段丢原始语义→保original query至final translator的控制干预→核跨语言context流和错误传播，非仅新增语言指标。 |
| 27317 | P，2+2+2=6：sensor异步采样/latency不同→modality tokenizer和arrival-driven token cache→核融合表示的时间身份/可消费状态，不因多传感器数据集入选。 |
| 27325 | P，2+2+2=6：高DoF action混尺度压成整体→dim token/局部refinement/global调制→核action-conditioned world状态的接口和小量信号优化条件。 |
| 27330 | P，2+1+2=5：atomic GUI skills不保证高层OOD planning→hindsight对齐的高层task训练与粒度对照→核训练人口/组合能力，不由模型size排名承分。 |
| 27345 | P，2+2+3=7：grid-RoPE不编码ray关系→Plucker additive Q/K与content-geometry交叉项、尺度gate/norm→核3D positional接口与相机尺度资格，不授真实几何不变量。 |
| 27355 | P，2+2+2=6：smoke-test winner丢条件信息/复用已评分trial污染评估→outcome-disjoint cross-fitting的expert profile→核commissioning routing与scorer容量来源，不采通用robot安全。 |
| 27369 | P，2+2+2=6：连续execution reward的尺度/频率支配group update→instance ranking校准与有界低rank反馈→核无GT答案但有确定性评分的RLVR边界。 |
| 27372 | P，2+1+2=5：softmax视觉attention混无关近邻→positive/negative query及分离subspace→核attention primitive的判别/去噪条件，而非单Imagenet增益。 |
| 27373 | P，2+2+2=6：self-consistency reward允许只靠语言→geometry/semantic perturbation invariance reward约束visual conditioning→核自演化反馈的证据来源，非internal agreement自签真。 |
| 27375 | P，2+1+2=5：sim ablation不能自动代真实评价→公开co-training与sim-real correlation验证recipe→核具身设计选择的低成本proxy条件，不由130K/开源规模承分。 |
| 27376 | P，2+2+2=6：多角色binary自一致失灵→STE连续难度信号及solver-mediated跨理解/生成评价→核共同source模型的训练反馈闭环与局限。 |
| 27377 | P，2+2+2=6：多能力flow离线teacher状态与student漂移→每sample一个capability field在student低noise状态求velocity监督→核on-policy field composition与CFG operator吸收的条件。 |

28P精确ROOT_DOI原件逐一client/DOI/findable/唯一v1与current notice核回，均normal Jun26联合日界；最早Jun26T00:00:00Z，registered上界02:06:29Z–02:12:47Z，28原字段保原件，helper全部bounded/no reason。27377 SubmittedJun25T17:59:58Z未过/等cutoff，不四舍五入；accepted/venue标签非早正文证明。32当前notice/版本史未见withdraw/具名erratum；27243后v2/v3只路由且不改N处置。必要Source若遇具名早稿/冲突，仅定点恢复，不用版本号扩全history。准入尚待独核，未记Source/Books完成。
