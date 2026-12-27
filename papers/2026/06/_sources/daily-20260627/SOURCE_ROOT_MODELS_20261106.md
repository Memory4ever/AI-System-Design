# Jun27：四项模型、具身与评价材料的标准必要审阅

root（非 Report 作者），2026-11-06。27246/27251/27287/27295为原6/6/5/6，复用已经校准的题摘与正常日门。只读核心机制、关键评价及直接限制，不把理论或机器人题名默认升级为全证明/全附件审计。前三个可用HTML与27295的实际原件保存在本目录；27251的精确v1 HTML404，已有限恢复同版PDF200，不列外部受阻。未执行实现/仿真/机器人或复现实验。

## 2606.27246v1：Effective Covariance Dynamics in Solvable High-Dimensional GANs

[HTML](https://arxiv.org/html/2606.27246v1)实际200，[`ROOT_BODY_2606.27246v1_20261106.html`](https://arxiv.org/html/2606.27246v1)。实际读§3主要设定、§4.2假设、§5固定点/稳定性、§6相关性构造、§7主要模拟及image对照、§8；没全读§9–10证明。

二次能量discriminator与线性单层generator使总体梯度只消费latent的二阶矩；类均值与低rank相关因此进入effective second moment，不是已证明任意GAN只需covariance。高维极限固定latent维数、独立样本/噪声、有界矩/初始集中与正交化是理论前提。闭式“solvable region”另限真实/生成effectivecovariance及噪声matched、相应两时间尺度；不能从matched局部线性稳定条件授一般非对角、深层非线性模型的全局收敛。

具体增量：相关spike可以使某一个特征方向越过failure阈值，也可能过强使recovery失稳；**开始恢复一个方向与所有方向完整恢复不同**，后一条件还要最小特征值。Generator采用per-class PCA谱的informed支持与flat/heuristic支持不同，收敛更快不等终点更正确。理论模型的二次损失正则/导数条件按原假设保留，不把本文当作现实GAN精确学习率recipe。

评价为n1500、默认d2和限定rates下的ODE/SGD对照，图均值10seed/3σ；image实验MNIST、FashionMNIST、灰度CIFAR10、d64，用top-d PCA参考子空间与Grassmann距离，不是真实生成分布或sharp-image质量benchmark。CIFAR图像本身不sharp，PCA reference不是真实U；同一公开数据估谱的支持要算入比较。矩估计/PCA、正交化、全部训练/ODE和独立生成质量核验有成本；未给可用于生产吞吐的硬件/精度/并发/SLO。标准完成。建议只留“耦合优化的稳定性依赖谱/噪声/两侧更新与支持”的受限理论，若长期点已覆盖可NC，具体相图留Report，不为理论名称扩章。

## 2606.27251v1：OmniAct

[精确PDF](https://arxiv.org/pdf/2606.27251v1)实际200，[`ROOT_BODY_2606.27251v1_20261106.pdf`](https://arxiv.org/pdf/2606.27251v1)，22页。HTML404只触发这一版本的PDF恢复。实际读p1–9的身份/§3方法/§4评价与结论，并渲染核对p8 Figure4和Table2；未扫全部附录图像/代码。PDF首页Jun25是提交口径，不替已核Jun26公开日门。

Planner输出skill+参数，cyber用返回码、physical用并行低频VLM语义monitor；发现anomaly暂停VLA并把上下文交planner重排。FIFO视觉近期状态、按event-boundary摘要的episodic记录与检索failure reflection分开。它把高层语义中断与低层连续控制分层，**不是VLM取得实时碰撞安全/急停证明，返回码也不自动证明真实动作语义**。反思root-cause仍是模型提案，时间戳和压缩不保证保留全部先决条件；新事件不断增长时也不由“按事件压缩”推出数学上永久有界。

40真实任务，UR5e与Keenon各20，4IoT/12虚拟API，三复杂度，每任务3次人审；大部分方法Gemini3.1Pro同工具，RoboBrain2不同backbone，部分baseline缺能力的格计0。全系统比较不单独识别visualpreemption贡献，aggregate不能直接授全部架构因果或新硬件无调参迁移。长记忆三场景各10样本、40k+token，raw/window/turnsummary/episodiconly与full分责；270round的Figure4为**per-call estimated input**，p8图与正文范围表述不一，曲线也不是严格常数。只采该有限轨迹压缩与约束满足的对照，不采用“任意长时间、总推理成本与时长解耦”保证；compression/检索/monitor/反思、持续低层执行与失败恢复全计费。Table2的跨模型约束任务不等真实机器人全任务同能力或开放模型普遍达到厂商水平。

标准完成。现有具身高低层控制/观察频率/中断和memory原始-v-derived若具体覆盖可NC；若要整合应说明真正新增的控制交接，不把整套planner-memory-monitor名字直接搬书。

## 2606.27287v1：Résumé ranking 的多注入评价

[HTML](https://arxiv.org/html/2606.27287v1)实际200，[`ROOT_BODY_2606.27287v1_20261106.html`](https://arxiv.org/html/2606.27287v1)。实际读§2、§3主要单/多注入与异质组对照、Limitations；因分母/模型配置直接影响解释，定点补B.1/B.2/B.4，不读攻击模板全集或执行攻击。

固定ITsupport job、10份同模板合成resume，5年/10年经验仅是作者定义的qualityproxy；两短注入、top/bottom位置逐round共用、候选顺序随机。DeepSeekV3.2/GPT4omini，temperature0.2；single100round、multi30round且组合subsets，rankgain相对同设置baseline，success仅指严格上升。**只分析能解析且覆盖全部候选的完整JSON ranking**，invalid输出被排除，非全请求成功率。多年经验不是真实能力或公平招聘真值。

当更多候选采用相同注入，稀有差异信号消失、固定名次数量竞争使相对收益缩小；这不是模型识别注入、恢复正确质量排序或获得防御。异质组的质量proxy与注入比例也改变可上升空间；不能由平均rankgain下降推总危害下降。本文没测真实shortlist/录用、复杂ATS、多轮自适应攻击或防御净效用。全部模型请求/组合搜索/invalid与解析、人审/真实任务校准计费，未披露长度/硬件/并发/SLO，不引用部署防护承诺。标准完成。可保留“攻击流行度/机会集合/原始分母改变指标，受扰共同退化不等防御”的评价边界，若已有具体正文则NC或仅报告。

## 2606.27295v1：LA4VLA

[HTML](https://arxiv.org/html/2606.27295v1)实际200，[`ROOT_BODY_2606.27295v1_20261106.html`](https://arxiv.org/html/2606.27295v1)。实际读§3诊断设定、§4数据/验证构造、§5.1–5.7主要比较和§6；没泛读附录或下载机器人数据。

固定语言与state、去除/换错/给相反visual，诊断atomic方向预测是否过度依赖配对图像。训练把已有DROID示范按state keyframe/primitive词表→Qwen3VLPlus分段→人审score≥2筛成33k原子LA episode，视觉用于**造数与核验**但LA预训练batch遮掉；部署和downstream finetune仍恢复视觉。不是无需视觉来源、无需原机器人示范或在真实场景应忽略视觉安全事实。

InternVL3-1B+flowmatching actionhead，Base/LA/paired LA-33K-V VLA/顺序LA-VLA/MixPT在每实验组声明同架构预算/优化/下游协议；atomicpaired对照比引用外部方法更适合解释预训练接口，后者不是共同重跑。MetaWorld/LIBERO总体结果改善有具体slice退步和两种混训排名差异，不授所有task优胜。StarVLA扩展只比LA-v-不预训，不能当第二架构同预算LA-v-VLA证据。

实机xArm6双camera、三task各100demo，同checkpoint，每task20trials；含显式语言选择同场景不同目标。视觉Gaussian noise两task分别不同强度，仅限这些扰动。§5.7视觉masked的100方向case与state conflict支持有限语言动作关系，不是真实避障/接触安全；t-SNE可分不证明唯一因果或一般语义grounding。模型/造数、人审分段、所有预训练/下游/失败机器人trial、独立视觉冲突与任务安全回归均计费，不由去visual输入推全部训练更便宜或实时SLO。标准完成。建议实际Ch26比较“分别验视觉grounding与语言action消费”的具体已有命题，若确有缺口再只加深这一接口，非为数据集和新recipe强作整合。

## 后续

四首次必要READY交sole writer实际owner/Report处置；root对本人四项采用作一次核回。其余reader不重复Methods。本记录不代表四项Books已完成或全日验收。

## 实际 owner 比较（root，2026-11-06）

- **27246：仅报告。** 已定位Ch24生成机制及Ch4学习动力，但本篇真正新增的是二次判别器/单层生成器、matched covariance和固定latent维数下的相图；它没有给当前深层生成模型提供已核验的稳定训练规则。不能用“都谈谱或两时间尺度”宣称已有覆盖，也不把局部相图直接扩成书稿一般结论。保留上述受限理论与反侧，不删除候选、不改原6分。
- **27251：已有覆盖，MULTIMODAL-EMBODIED-VLA。** 实际完整读Ch26的Fast-Slow段（当前2154–2172行）：慢语义/快控制分责、缓存新鲜度和中断权，特别是OnFly段将低频CONTINUE/STOP/LOST监控、先停再恢复、独立planner/controller与组合消融归因边界写明。相邻Ch77当前437–449行已把派生episodic frame/source lineage、边界摘要与raw回读分开，明确派生事件不自证因果或事实、有限上下文并非总费用。OmniAct的planner-memory-monitor组合和有限per-call曲线不改变这些设计判断；不是逐一复现其系统，也不声称旧书已有该产品实现。无需新增Books段。
- **27287：仅报告。** 其有限排序竞争测量说明共同攻击下的相对rank gain不能当成防御，但没有可独立采用的防御机制，或对真实招聘质量/安全的外部验证。单职位、固定10人、完整JSON人口及经验代理不足以修改长期安全设计；保留具体评价反侧，而非把领域攻击例子扩成通用结论。候选与原5分不变。
- **27295：发现窄差额，交writer判断整合。** 实际读Ch26当前69–81行的“接入动作接口→识别与执行分测→原子示教”，并检索语言动作/遮视觉/LA4VLA；现有正文解释识别—动作条件分母及训练支持，但没有解释“配对视觉可成为语言动作学习捷径，因此仅LA预训暂时遮视觉、下游再恢复视觉，并分别验语言动作关系与视觉grounding”这个训练输入权限分支。相邻原子示教段可以承载，不需扩章。若writer确认差额，须只深入这一拟采用接口并写入Ch26；保留视觉仍用于造数/人审、同预算paired对照、StarVLA非LA-v-VLA与有限真实安全边界。当前只是差额建议，不是已整合或POST通过。

## 实际保存核回（root，2026-11-06）

writer已真实保存四Report行/各自§4及LA4VLA唯一Ch26正文。root实际完整读69–85行的能力继承前段、新LA输入权限段、原子示教后段及3149本人Review note，再读Report四行/四§4，确认3个非I处置与证据限制、LA视觉造数/恢复/预算反侧及controller边界一致。四采用和这一段Books POST通过；不是全日DAY/FINAL，不重Source/Methods。writer仅将原“待POST”行政状态同步，不另做第三轮内容审计。
