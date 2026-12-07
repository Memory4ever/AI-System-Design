# Five complete evaluation and security proposals

Not SAVE/POST. R54 confirmed gaps, original necessary R30/R32/R35 unchanged; writer actually reread complete adopted original evidence notes and currentCh66 MCC/κ, audio metric/judge, internal-probe arguments; Ch72 Patronus/next audit, credential lifetime/next attestation arguments. CurrentadjacentCh65/67/71/73 opening handoffs actualread, background/writing validreused. Same sole completePRE then onsiteexactSAVE/fullselfread/samePOST, no thirdapproval.

## Y. 08121 binary judge - PLATFORM-EVALUATION-SYSTEM / Ch66

Insert after fullweightedMCC secondparagraph inline SF-2025-ARXIV-2511-12635 marker, before `多维二元标注的agreement也不能脱离`.

Judge若被用来比较两个生成器的总体质量，分类本身又成为另一消费者的测量误差：在两份人口共享同一TPR/FPR时，真实正例率x被读成`FPR+(TPR−FPR)x`，模型间差额因此乘上Youden J。Balanced accuracy与J线性对应，而F1还随golden人口的prevalence变化；选F1最好的judge不必最适合这份总体比较。[受限推导与模拟](https://arxiv.org/html/2512.08121v1#S2)只在条件误率稳定的二元设置支持这项选择，不使绝对正例率无偏，也不代逐例真值、风险代价或multiclass全混淆矩阵。

不同生成器触发不同错误模式时，共享误率前提会失效，有限稀有类样本又放大估计不确定性。应保存独立golden与评价人口、原混淆计数、阈值及类别定义，把judge拟合/选择与最终模型比较分开；模拟中的平均排名改善不认证所有分布最优。标签、阈值搜索、重复调用及跨模型误率回归均付费，稳定性或样本支持不足时，保分项计数、独立人审/校准与Unknown，不由BA较高批准可靠模型排名。<!-- source-family:SF-2025-ARXIV-2512-08121 -->

Own note:

- `SF-2025-ARXIV-2512-08121` — Daily2025-12-11补Dec10，3+1+2=6，exact-v1 §2–6/Limitations/A1必要与soleR30/R54复用；仅固定二元条件误率下J/BA→模型比较误差差额深入。保模型相关误率、稀有类、multiclass/fullconfusion与全标签/模拟费，不授全任务最优/无偏排名；未核实现/复现。PRE/SAVE/POST据实际。

## Z. 08238 SpeechQualityLLM - PLATFORM-EVALUATION-SYSTEM / Ch66

Insert after complete conditional-NLL/MOS paragraph inline SF-2026-ARXIV-2601-06329 marker, before `语音还可能听起来流畅`.

语音评分也可以统一为audio到文字的条件读口：音频encoder接语言模型，以问题指定评分维度，有reference时再输入参考音频，分别承担single-ended与double-ended任务。[SpeechQualityLLM的受限分支](https://arxiv.org/html/2512.08238v1#S3)用分数派生的模板问答训练，不等任意自然语言问题或个性化听众偏好已获验证；输出一个数值token，也不自动成为校准标量或原声中的因果解释。Reference是额外信息与另一份编码费用，不能把两种输入资格当相同预算比较。

同模板bank的测试相关性与BLEU/ROUGE不提供独立听觉真值，数值解析失败后排除样本还改变评价人口；微调和reference也并非全部维度都获益。应保存原声/参考、裁剪对齐、query与标签模板、encoder/adapter、输出parser及覆盖率，计双路编码、语言生成、训练和独立听评/回归。模板、reference或数值资格失配时，保专用回归器、固定已验query与分项人工检查，不由问答格式批准普遍音质评判和免费解释。<!-- source-family:SF-2025-ARXIV-2512-08238 -->

Own note:

- `SF-2025-ARXIV-2512-08238` — Daily2025-12-11补Dec10，2+1+2=5，exact-v1 §3/4必要与soleR32/R54复用；仅query/reference条件化audio→text score输入资格gap深入。保NISQA/同模板、parse排除、维度反退与全encoder/LM费，不采自由问法/个人听众真值；未核实现/复现。PRE/SAVE/POST据实际。

## AA. 08129 class nuisance - PLATFORM-SECURITY / Ch72

Insert after completePatronus paragraph/standalone SF-2025-ARXIV-2512-06899 marker, before `更新审计还可以把数据集与更新前后模型`.

反向搜索的目标特征还可能混入干净类别本身的易辨认方向，不能只看优化后目标响应强弱。一条[受限检测修正](https://arxiv.org/html/2512.08129v1#S2)借助覆盖全部类别的小干净集估计class nuisance，在detector优化中压低与它的正cosine，再比较剩余target/non-target证据。线性解释要求正常特征位于所估class span、后门分量在其外；DNN中的soft penalty并非精确正交投影，类别重叠也可能一并压掉真正信号。

这增加干净监督、每类搜索与校准费用，不是原检测器免费换loss。原clean列准确率须换算为误报率，多个detector seeds也不是同样多独立训练模型；低污染、混标签和有限adaptive结果仍限制外推。Class集/特征来源、优化目标、候选/阈值与真实模型人口应共同绑定，独立核正常效用和残余触发；支持或误报不合时，保干净参照、独立行为测试与隔离/可信模型，不由候选残差或局部检出改善批准模型无后门。<!-- source-family:SF-2025-ARXIV-2512-08129 -->

Own note:

- `SF-2025-ARXIV-2512-08129` — Daily2025-12-11补Dec10，2+1+2=5，exact-v1 §2.1–2.3/3/A1.5/A8必要与soleR30/R54复用；仅clean-class nuisance→residual detector证据gap深入。保线性span假设/soft penalty、FPR/低污染混标签/全搜索费，不授全部adaptive或LLM安全，不提供攻击实施；未核代码/复现。PRE/SAVE/POST据实际。

## AB. 08326 Argus - PLATFORM-SECURITY / Ch72

Insert after completecredential lifecycle paragraph inline SF-2026-ARXIV-2604-15637 marker, before `### Hardware Attestation 也必须声明 Adversary Tier`.

凭据扫描还要区分格式可疑、代码引用和实际敏感性：先由既有scanner提出候选，再读其局部文件语境与项目引用，让key、file和project三级证据共同解释用途。[Argus的受限分支](https://arxiv.org/html/2512.08326v1#S3)把上下文支持接到候选审查，却不能让“被功能代码引用”证明凭据仍有效、持有者获授权，或无引用者必为假；前置scanner未找到的内容也不由后级恢复。此处不提供真实凭据或有效性探测操作。

释放给远端模型的候选与代码还会打开另一信任边界；共享memory和多agent同意不提供独立真值。有限历史已撤销样本/人工负例的人口与分母须保留，整体耗时也高于直接模型基线。候选制备、引用恢复、全部工具/模型调用及人工裁决均付费，应绑定扫描版本、语境可见性和证据来源；敏感性、引用或外送权限未清时，保本地扫描、窄scope与隔离/人工复核，不由高precision或被引用状态批准凭据公开。<!-- source-family:SF-2025-ARXIV-2512-08326 -->

Own note:

- `SF-2025-ARXIV-2512-08326` — Daily2025-12-11补Dec10，2+1+2=5，exact-v1 §3/4.1–4.3/5/7必要与soleR35/R54复用；仅key-file-project引用支持gap深入。保前置candidate recall/负例人口、68vs9min和远端外送信任推断，不采active/授权凭据真值，不实测真实密钥；未核实现/复现。PRE/SAVE/POST据实际。

## AC. BBG one family - PLATFORM-EVALUATION-SYSTEM / Ch66

Insert after internal no-output probe completecost paragraph and standalone SF-2026-ARXIV-2604-25119 marker, before `运行期还可观察 residual activation`.

知识答题与危险任务中的增益还必须是两份estimand：某模型答对更多，不等它给一类已有能力的actor增加了同样多帮助。高层评价可先定义所覆盖的能力架构，再分开检查题目构造、相对于给定搜索基线的诊断性、专家判断与模型pilot。[BBG三份报告的同一家族](https://arxiv.org/abs/2512.08130v1)提出这种分工，但它们不是三次独立验证，专家/非专家代理也不等真实行为或因果伤害；这里不引入具体危险任务、题目或操作内容。

有限搜索时间内未答出，只是该检索人口/预算下的baseline，不证明网上不存在答案或模型已造成uplift。候选到最终人口的算术缺口、专家剔除/中位数聚合及政策权重均须保留，不能将单模型pilot或letter grade变成绝对风险概率与安全释放证书。应绑定架构/选题、去重人口、基线能力与预算、专家和模型身份，计全部人审、搜索、重测和运行费用；人口、独立性或风险含义未闭时，保分层结果与Unknown，并由独立policy决定是否开展/释放，不由知识准确率或低probe分批准安全。<!-- source-family:SF-2025-ARXIV-2512-08130 --><!-- source-family:SF-2025-ARXIV-2512-08451 --><!-- source-family:SF-2025-ARXIV-2512-08459 -->

Own note:

- `SF-2025-ARXIV-2512-08130` / `SF-2025-ARXIV-2512-08451` / `SF-2025-ARXIV-2512-08459` — Daily2025-12-11补Dec10，三稿一BBG family/2+2+2=6，已读高层架构/构造/专家pilot必要域与soleR30/R54复用；仅knowledge-v-actor-relative uplift/evidence-role gap深入。保1015−31≠1010人口缺口、搜索/专家/单模型和全费，不授绝对risk/safe-release；未读/重现危险任务、问题、步骤或Implementation Guide，未核实现/复现。PRE/SAVE/POST据实际。
