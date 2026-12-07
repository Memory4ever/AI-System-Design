# 2026-06-27 — 26560 / 26790 necessary Source

作者：`jun27_source_pair`。仅负责这两个已准入并过日门的精确 v1 必要 Source；不拥有 README、canonical、REVIEW、Books 或 State。日期、准入分数和 current notice 复用本日 sole-reader R14–R15，不重抓版本史；本备忘不是第二份状态账本或独立验收结论。

## S-26560 — Erase-then-Delta Attention v1

原件：[精确 v1 HTML](SUP_BODY_2606.26560v1_20261105.html)，[官方 v1](https://arxiv.org/html/2606.26560v1)。首次必要阅读为 §2–4、§6 Limitations、Appendix A；§3.3/Eq8–17、§3.4/Eq20–22、Table1–5 与 Figure2 caption/伴随定义足以支持以下有限命题。未读代码、未复现实验；Figure2 使用正文与图注的数值、未另做像素级图形审计。MathML `alttext` 与原始公式节点均保留核对，不以普通去标签文本是否残缺判断原论文对错。

### 问题、增量和状态责任

已有 channel-wise gated delta 的合理处是：固定尺寸关联状态 $S\in\mathbb{R}^{d_k\times d_v}$ 以 $D_t$ 决定坐标保留，再在当前 $k_t$ 纠正重构误差；并非简单累加或完全不能遗忘。EDA 增量不是首次提出“一步多方向修改”，而是将独立学习的 cleanup address 与当前 write key 分开，且明确先后责任：

$$
S_t=(I-\beta_t k_tk_t^\top)(I-\gamma_t e_te_t^\top)D_tS_{t-1}+\beta_t k_tv_t^\top.
$$

Eq8/9–13 右到左执行 **decay → erase old state → delta correction/write**。$e_t$ 是单独投影并 L2-normalize 的地址，不由本步 $k_t$ 强制派生；Figure1 指低秩投影，AppA 明确 MoE 配置为每头 rank16。$\frac12\|\widehat S_t^\top e_t\|^2$ 对状态的梯度步给出 erase factor；这是在线关联记忆的解释，不表示训练另运行一个独立优化器。对任意查询 $q$，erase 单步改变为 $-\gamma_t(q^\top e_t)\widehat S_t^\top e_t$：正交查询在这一步不变，不保证经过后续 delta 后仍不变，也不保证学到的地址对应人类可辨认的“过期事实”。

次序不是标签：一般对角 $D_t$ 不与 $e_te_t^\top$ 交换；反转最后两步会让 erase 作用于刚写入的新值。Eq16 的 cross-term 是 $\beta\gamma(k^\top e)ke^\top$，所以只在近正交等条件下近似独立修正；几何均值不能变成所有 token 的无干扰保证。safe gate Eq15 用下界 $\ell=-5$ 将单步 retention 保在 $(e^{-5},1]$，保留小输入处 $-A\Delta$ 近似；它与 KDA 的 sigmoid safe gate 不同，因此下游比较不能将所有收益唯一归因于多一个 erase address。

### 可支持的 lowering 与明确未闭的 printed solver

Eq17 的精确概念映射成立：原 token 变为两个 DPLR substep，odd 为 $(q'=0,k'=e,v'=0,\beta'=\gamma,\alpha'=\alpha)$，even 为 $(q'=q,k'=k,v'=v,\beta'=\beta,\alpha'=1)$；只读 even 输出。由这两步直接代入即恢复 Eq8，说明可复用 DPLR 递推结构，但内部长度翻倍，不能称与原 KDA 相同工作量。

**不采用 Eq20–22 作为已认证实现。** 原始 `S3.E21Xb.m3`/MathML 与 alttext 都印 $M=I+\operatorname{StrictTril}(\cdots)$，不是其 inverse；`S3.E21Xc/d` 随后给 $W=M(A\odot K')$、$U=MV'$，而 Eq20 的逐行定义含 $\beta'$。这是原件本身，不是 parser 丢符号。最小合法反例：单个原 token，$d_k=2,d_v=1$、incoming state 为零、$e=(1,0)^\top,k=(0,1)^\top,v=1$、$\gamma=\beta=1/2,D=I/2$。Eq8/17 得 $S=(0,1/2)^\top$；Eq21 中两地址正交使严格下三角为零、$M=I,U=(0,1)^\top$，Eq22 的 even write 却给 $(0,1)^\top$，缺少本次 $\beta$。该反例只反驳 printed Eq21–22 与公布 recurrence 等价，不证明训练实际用了这个式子或整项方法无效。重开这一执行主张需要修正公式/明确 absorbed scaling 以及对应的有限递推验算；必要时可用精确 artifact 定点确认，不要求复现全部预训练。

§3.5 仅定性说明 doubled chunk 增加 prefill compute、fusion 后多输入为 $e,\gamma$、decode 主要 state traffic；未给直接 wall-clock table、hardware、batch/concurrency、SLO 或端到端计时。这些性能字段是 Not Disclosed，不能采用“moderate overhead”作为实测结论，也不能以 linear-attention 占比小推出生产端到端成本。

### 真实对照、收益及反侧

§4/AppA：dense 2.5B 与 MoE 25B-A2.8B，各训练 400B tokens、length4096、global batch1024，BF16/AdamW；线性模型为 3 linear : 1 full hybrid，不是纯 recurrent 模型，更不是不带增长 KV 的完整模型。dense 有 Transformer/GDN/GDN-2/KDA/EDA，MoE 有 GDN/KDA/EDA。MoE 再做 80B tokens、32k midtraining。参数近似而非完全相同：dense KDA2.5218B/EDA2.5295B；MoE active KDA2.7885B/EDA2.8119B。训练硬件、训练 seed 重复与误差区间未披露；两次/四次评价是同 checkpoint 的 evaluation runs，不是多次独立训练。

Table1 六任务无权均值：dense EDA28.44 对 KDA27.81/GDN-2 28.14；MoE EDA49.38 对 KDA48.31。不是所有任务赢：dense MMLU49.27 低于 KDA50.03；MoE GSM8K57.71 低于 KDA58.61。Table2 midtraining EDA58.45 对 KDA58.31，差额小且 EvalPlus51.78 低于 KDA53.82。不能用这些表证明因果纯净或大幅普适优势。

Table3 RULER 四次评价，EDA 在4k/8k/16k为93.84/90.88/87.55，优于两基线；32k低于GDN（81.52 vs82.15），64k低于KDA（71.90 vs72.00），128k低于GDN（44.22 vs45.16）。六长度均值78.32 对GDN77.45/KDA77.02，只支持该聚合取舍；摘要“4k至128k均更好”的宽读法被表直接限制。

§4.5/Figure2/Limitations：raw write-key recall **KDA 更好**；额外 erase 不是统一增加记忆保真。35.4%/31.8%/32.8% 是把各头 diagonal retention 均值化后的 gate-strength allocation，不是精确删除能量；高 retention bin erase69.1% 只说明控制预算分配。固定 gates 重放 actual/random/shuffle/same-address 的局部 readout perturbation raw means0.064/0.143/0.115/0.223，测量局部扰动而非任务收益。$|\cos(e,k)|\approx0.105$ 接近128维独立方向参照，说明没有同址塌缩，不直接证明学习到了“过期事实”。作者也承认没有把单次删除追到 downstream prediction 改善。未见同参数、同safe-gate、独立 erase/erase-order 的完整训练消融，不能声称已隔离所有新增设计因素。

### 最小采用建议及未核边界

建议候选命题收窄到 **learned independent cleanup address 的控制责任、decay→erase→delta 次序、可逐token严格恢复的双substep DPLR映射、以及 recall/删除取舍**。Eq21–22 的 printed lowering 与未计时开销不进正面采用；这不自动使 Eq8/17 的独立机制暂缓，也不改已准入7分。sole-reader已具名同意可分层处理，最终仍待 writer 的实际 owner 差额与 reader PRE/POST。

ROADMAP owner 是 `MODEL-LONG-CONTEXT`（Ch22）。writer 已提示现书2608.13668分支有 query-derived extra erase direction，因此“有额外地址”不足以称新知识缺口；本作者未另读共享 Books，不授 I/NC。若现有正文已经解释上述 learned address/顺序/双步工作量，则可具体已有覆盖；否则只补那一处差额。未核代码、生产kernel、单次erase→task的因果、训练seed不确定性、长程持续agent任务；不为它们建立无界补读队列。

## S-26790 — OPID v1

原件：[精确 v1 HTML](SUP_BODY_2606.26790v1_20261105.html)，[官方 v1](https://arxiv.org/html/2606.26790v1)。首次必要阅读为 §3–4、Table1–3、Appendix A.2–A.4 的命题/证明与限定、B.1–B.2/B.3 Algorithm1/B.4、C.3 图注、E 的直接成本讨论。未遍历 skill 示例库、无关理论 objective 综述、全部 case-study 附图、代码或复现实验；技术结论不依赖那些材料。图表数值采用原文 table/图注及解释，未独立解析曲线像素；“约15–16步”“60%数据接近”等只作作者曲线/正文报告，不升格严格计时或统计推断。

### 问题、关键新增和控制流程

仅给完整轨迹 outcome 的 GRPO 可以避免手工过程标签，但一组动作共享同一 scalar advantage，无法解释何时具体错误决策；持久检索 skill 又可能和当前 policy 的多轮状态错配。OPID 的实际增量是把**刚完成的本 policy 轨迹**变为本批训练用的层级 hindsight context，重评分原动作，而不是另采教师动作或线上强制提示 skill。

§3.2/B.4 的 analyzer 读取任务、逐步 observation、原 action/response、环境反馈和 terminal outcome，输出 episode skill（成功 workflow 或失败避让规则）及 sparse critical-step skills。关键区别：analyzer **不是同一个 policy**；B.4 默认是作者标注的 GLM-5.2，temperature0.4、max output4096；每轨迹最多5个 critical steps（ALFWorld/WebShop）或2个（QA）。本备忘只归因作者的实验配置，不独立断言该产品版本的公共可用时间。它不提供外部专家 action，不等于没有外部模型知识或特权。

§3.3 critical-first routing 在被标 critical 的 step **只取 step skill**，其它 step 取 episode skill，并非叠加二者。确定性 $H(h,s)$ 在保留原 history 的基础上 prepend/append skill。固定 behavior snapshot $\pi_{old}$ 在普通 history 与 $H(h,s)$ 下评分同一个已采样 response/token，不重新生成：

$$
\Delta_i=\log\pi_{old}(a_i\mid H(h_i,s_i))-
\log\pi_{old}(a_i\mid h_i),\qquad
A_i=A_i^{ep}+\lambda_{skill}\Delta_i m_i.
$$

普通 history 下新 policy/behavior 的 token importance ratio进入**合并 advantage**的 PPO clip；teacher/scoring/skill均 detached。正 log-ratio 只表示该 skill 条件下更倾向这枚 token，不是真实 process reward，也不保证 token 正确。失败轨迹生成的“避免规则”也可能含 analyzer 的事后解释错误；原文没有给 detector 的外部 ground-truth 精度或 skill 事实校验保证。

§3.4 的 inference boundary 是实际部署选择：新 policy 只吃普通 $h_t$，不调用 analyzer/retrieval/skill scoring。**训练 teacher 仍有未来信息和 outcome 特权**，因为 skill 来自完整 episode 后验；on-policy 只对采样的普通 histories/response occupancy 给出处，不把后验 skill 变成当时在线可获得信息。不能以“同轨迹”推出无泄漏、去偏真实 credit assignment 或可部署原history已经包含同样事实。

### 理论支持到哪里为止

A.2 在本次 update 固定 rollout context、routed skill、behavior分布 $b_i$、skill teacher $q_i$ 且 common support 的条件下，有

$$
L_{skill}^{unclip}=-\lambda E_{i\sim\nu_b,a\sim b_i}
\left[\frac{p_i(a)}{b_i(a)}\log\frac{q_i(a)}{b_i(a)}\right]
=\lambda E_{\nu_b}\left[KL(p_i\|q_i)-KL(p_i\|b_i)\right].
$$

换测度只换 $b$ 为 $p$ 的采样权重，**不会将 detached 分母 $\log b$ 改成 $\log p$**。只在 $p=b$ 的 behavior 点，loss value/一阶梯度与 scaled reverse-KL matching相同；离开该点有 behavior-relative KL 差，combined PPO clipping 更不能全局分成两个独立 clipped objective。A.2 Remark1 自带直接反例：$b=(1/2,1/2),q=(3/4,1/4)$，unclipped surrogate 为线性 $p_1\log(2/3)+p_2\log2$，趋向 $p_1=1$；直接 $KL(p\|q)$ 的 optimum 则是 $p=q$。保留这层差异，无需把它误标为推导错误或整项争议。

A.2 Corollary2 的“加KL可恢复”还要求同一个 ordinary-context behavior $b$、且 coefficient exactly $\beta=\lambda$；Table6给 KL0.01、skill0.001，不能直接据该推论宣称实跑loss等于reverseKL，KL参考对象也未在该配置表明确。Corollary3 是固定context、free categorical logits、full-support 下的 skill gradient，跨context共享参数仍可能抵消；不是所有 reward tie 的实际训练均有非零有效梯度。主文与 Algorithm1 将 $A^{ep}=(R-\mu)/\sigma$ 直接写成除std；当全组reward相同为0/0，没有印出epsilon或tie convention。窄采用需要明确实现应有tie处理，本次未核代码，不将其默认为可执行保证；也不据此否定已定义的skill logratio机制。

A.3 对**同一固定且有界 per-context loss map**给 ordinary-context occupancy 的 TV/Pinsker界；signed logratio本身没有天然 uniform bound，需要概率下界、ratio clipping或紧参数邻域等条件。它不控制不同数据policy导致的 hindsight、routing/teacher 本身改变，也不消除完整episode提炼本身的内生性。A.4 的 routing最优性假定 oracle criticality 正好区分哪位teacher更接近理想teacher；错误detector的regret由错误概率×teacher error gap控制，既未实测证明这组假设，也不是直接student reverseKL或task reward上界。

### 真实对照、人口与预算

§4/B.1–B.4：Qwen2.5-3B/7B-Instruct与Qwen3-1.7B-Instruct；三个benchmark **分别训练**，不是一个跨域共同训练模型。ALFWorld train2400/test140 seen+134 unseen、WebShop train2400/test128、Search QA train19200/test51713，QA为七数据集macro-average，ALFWorld为六任务类型macro-average，不能称所有episode加权总体成功率。WebShop Score是partial-credit均值、Succ是exact success，不能混读。

作者称 reproduced baselines在适用处匹配backbone/environment wrappers、rollout budget/task batch/150 update steps/eval；星号表示validation/test有skill，与普通context evaluation分清。仅匹配交互预算，不证明总训练FLOPs、analyzer token或费用相同。主要执行配置是8×Nvidia A80080G、group N8、learning rate1e-6、PPO clip0.2、skill coefficient0.001、KL0.01；task batch16（ALFWorld/WebShop）、128（QA）；max prompt2048/4096、response512、交互上限30/15/4。precision、并发、serving SLO、analyzer wall-clock/token费用、端到端训练时间是 Not Disclosed；训练GPU数量不替代这些字段。未见跨训练seed均值/置信区间，不能把小差额解释为确定统计优势。

Table1 最小支持是多数所测model/domain优于GRPO、且ordinary-context student不依赖测试skill：3B的ALF84.3 vs75.0、QA45.0 vs36.4、WebShop Succ74.2 vs63.3。反侧必须同列：3B ALF84.3仍低于SDAR84.4；Qwen3-1.7B QA40.4低于GRPO40.8/GRPO+OPSD42.2；7B WebShop OPID79.7低于SDAR82.8。两Qwen2.5 QA对强baseline仅+0.4/+0.2，未带训练重复，不能称普遍领先。

Table2（仅3B、两域）OPID ALF84.3；去episode skill74.1、去step skill79.1；WebShop Succ74.2→67.2/65.6。Table3（仅3B ALF）critical-first84.3对“每步episode、critical再叠step”的no-routing77.5。它们支持该局部pipeline中两级信息/互斥路由有用，不隔离analyzer质量、prompt长度/重评分预算或证明oracle detector成立；部分task会反退，如Table3 Pick92.7低于no-routing95.1。

§4.3–4.5 报作者曲线episode长度约15–16对17–18、60%训练数据71.9对full-data GRPO75.0、80%78.9超过75.0；只支持所测数据效率/行为步数，不是训练时间减少40%或省40%总体算力。unseen ALF macro78.6对GRPO70.9是同benchmark未见配置泛化，不是更广开放web/真实机器人部署验证。AppendixE也将更长horizon/更复杂交互环境留作future work，并承认重复scoring的训练优化空间。

### 最小采用建议、费用与未核边界

建议最小长期命题是：**以当前普通history采样，事后完整轨迹提炼层级skill，critical-first只在teacher context提供，双context给同token构造detached logratio，再并入outcome advantage；部署仍保持普通history**。同一段必须保留未来/outcome/外部analyzer特权、错误hindsight风险、relativeKL局部而非全局等价、额外分析与重评分成本；不采“teacher无特权”“全reverseKL”“distribution matched已解决全部bias”或“等算力更快训练”。必要配置说明若实际实现全reward tie需明确处理0/0。

按ROADMAP可路由 `TRAIN-GRPO`（Ch33）的训练advantage/condition责任，不因名称skill另建persistent Agent memory owner；具体与现有正文差额、唯一位置和PRE/POST由writer/sole-reader完成。本作者未读共享Books，也不代授I/NC。不因未读代码或成本未披露改分/排除；当前证据可支撑上述窄机制及局部实验，7分准入保留。若要扩大到直接reverseKL、无特权teacher、实际tie安全、定量端到端省算，则分别需要符合公式条件的objective/明确教师输入/实现tie convention/同预算cost记录后定点重开，不无限请求全部artifact。
