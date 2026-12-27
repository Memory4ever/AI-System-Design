# 2026-07-01 遗漏补查 — 2026-11-06


## 第二批必要Source流式完成域（其余普通待办保持）

### 28560 static sparse spacing — 2+1+2=5，标准Source完成

实际读[精确v1](https://arxiv.org/html/2606.28560v1)§2–4.7/§6。60.9M含embedding/16层/1024训练、426M tokens，窗口6/8/10/12和固定/learned/两staticstagger/reachmatchedpow2共21配置；learned连续offset用interpolated gather，static integer path另用fused mask，所报约5x执行差不能归learnable scalar的数学必然。学习scalar近初始化与controlled retrieval局部失败只证受测recipe，4x长度PPL外推不授全任务长程能力；训练长度最佳sparse仍较dense差约26%，低capacity辅助任务/有限seeds和stagger收益非longrange特有保留。内部手稿另印August24日期，不改arxiv v1公告联合界或声称历史逐字档案；没有相关撤回/修订notice。未核代码/复现。拟NC：Ch22固定访问图/静态relay保causal与质量/真实执行费用，局部反证作为验证，不强加Fibonacci名称。

### 28707 BV-Blend — 2+1+2=5，标准Source完成

实际读[精确v1](https://arxiv.org/html/2606.28707v1)§3–4/Alg流程与关键对照。固定offline encoder/codebook，使用pre-update cluster EMA一/二矩与mass，SEM只是proxy；本batch算advantage后才更新历史，first cluster本批w=0仍回prompt-local，故不声称完全解决cold-start。均值/方差混合后统一标准化且stopgradient；scale非零不等numerator必非零，原文不保证无偏。8×RTX PRO6000 96GB、16prompt×8 rollout、500iter、verifier二值、mainKLcoef0，math部分avg@32不是pass@32；naive w=.5均分低于GRPO，main方法也有AIME/Minerva/MMLUpro反侧，非全部baseline同recipe。历史encoder/聚类/通信与更长rollout/总训练费保留，未复现。owner33既有baseline/scale人口与零方差资格是背景；是否确有cluster-history版本/更新时序缺命题尚待当前owner窄比较，不用“已有GRPO”直接签NC。

### 28932 DLR — 2+1+2=5，标准Source完成

实际读[精确v1](https://arxiv.org/html/2606.28932v1)§2–4与§5边界。low-rank pretraining不是冻结base的LoRA；固定重复映射作用同latent，与Bz线性相加，部署一次性fold入B保持对应低rank图，不增加rank。它改变训练parameterization/gradient路径，不是凭fold证明任何optimizer轨迹等价或全rank质量。C4多scale/tokenmatched但部分baseline引用，60M多个+DLR反退；三SFTseed共用同一pretraincheckpoint不是三独立预训；1B multi-node H100 training吞吐与memory略有代价，7B是single seed/引用baseline。不采用“所有高阶scale无差”的普遍性或prototypebuffer免费；fold数值容差未运行。拟owner TRAIN-PRETRAINING，已有固定参数化/训练-部署分账论点待核；未写Books。

### 28962 FlipGuard — 2+2+2=6，具体安全域必要Source完成

实际读[精确v1](https://arxiv.org/html/2606.28962v1)III-A/B/C、TableI/IV-C与clean反侧，按root边界不遍全附件。与29239方法不同：每block选high-error top-k直接跨nearest alphabet midpoint做固定ϵ扰动；29239则优化连续rounding+KL/distance，不因同四作者/同QCB问题/不同会议就删为同一事件。两ID均有官方v1且未给互替/撤回声明，本次保两family，机制关系作为同窗替代设计不重复计入29239I。

DER只把若干utility算术均值、security相对cleanFP上限截断、exp(-λ·FG)惩罚相乘；λ/FG口径与security/utility权重是设计选择，FG是修改比例不是实测计算费，也不能靠标量盖住unparsed。试不同k本身有搜索费用，62.5%不parse的高k反侧保留，个别truthfulQA/能力退步不删；量化后较cleanFP/quantized的比较基线分开。没有自适应覆盖/格式外保证，未复现。具体FP→quantized产物资格已由本轮29239两段承载；本方法手工k是可报告替代，不为第二论文重写同机制，拟NC PLATFORM-SECURITY。

### 29158 LR-transfer — 2+1+2=5，标准Source完成

实际读[精确v1](https://arxiv.org/html/2606.29158v1)§3–7/关键Table1。ηeff定义normalized weight的逐步距离再作训练平均，主要实验固定0.52M batch/GPT2style22–707M/FineWeb5–100B/WSD/AdamW其余超参固定；cubic曲线估η*而非真实连续全局最优。较可靠D轴不是对任何architecture/optimizer都成立，rawη与ηeff的双regime解释依赖scale-invariance及近似update norm。ECR通过额外tokens的powerlaw外推估计、用6ND计compute，不是实际补训/墙钟净省；AdamH仅64M支持控制方向。边界optimum/cubicbias、有限scale与新optimizer待验保留。拟NC/仅报告需与Ch28学习率/参数尺度具体owner比较，不把“更可靠D轴”升普适scaling law；未核代码/复现。

作者：jul01_supp_author_nov06；唯一独立reader：root。

### 已执行层（不改下方历史拟稿）

root R6实际POST通过Ch7/72两项；R10实际POST通过BV；R14实际POST通过MultiBD；R17实际POST通过PS-PPO、SA-VLA与GCE；R24实际POST通过UCOB，八I已生效，Books不为接收POST重存。R15已完成第二批余项必要原件/具体NC独核。PS-PPO实存另补自回归prefix可见性不变必要条件；下方原拟稿不冒实际最终文字。官方相关标题补检已收束，OPPO/A2World与首14中的12P已闭合；R28仅补尾部具名30627有限NC；其余宽目录/额外metadata不转新队列。六项必要Source由root首次流式准备后作者实际消费，不再重复Methods；Report尚未DAY/SAVE+selfread/actualFINAL。

## 本窗发现/分母冻结（DAY前）

当前Report62家族＝启动原14＋新增48；仅新增结果8I/31NC/7Only/2中心保证隔离。R24第八UCOB实际POST通过，R25其余具名Source/owner处置闭合，R28追加30627有限NC通过；本作者已实际消费R22/R23六项首备必要记录。来源发现按已约定七主题及有界官方相关标题片收束，额外raw目录/metadata不变逐项关闭队列，不再扩主题/分类。Festina与旧Jun30小时窗同事件保8分旧层，当前不重计；SurrogateShield/attractors具体N和两个date-gap保留。Report还需整稿selfread/机器与独立DAY、完成稿真实SAVE+selfread/actualFINAL，未预签完成。

## 启动与边界

启动实存baseline见[baseline](baseline-before-supplement-20261106.md)：原14候选/旧小时窗/日期评分/§4完整保护；新增只处理北京时间2026-06-30自然日。旧14和跨日旧候选只做direct identity/event去重，不重Methods。不写其他日报/Books/State/索引。

导航7主题11页，原始注册时间索引只作发现，不能单独证明公开日期；MODEL4页366条、MULTI2页153条，其他主题各1页。原件共487个去重身份，只作有界主题线索与相关标题浏览，不建立逐项关闭队列。初批7条不代表最终候选数量。首批拟入选5/代表N2，未评分、未开展Methods。

## 第四批五身份定点补足（不重新扩宽主题）

### 2606.30391 — 第四批具体漏项准入

题名：Energy-Aware Scheduling for Serverless LLM Serving on Shared GPUs

[exact-v1完整AB/history原件](SUP_ABSLATE_2606.30391v1_20261106.html)，完整原文：

 Computer Science > Distributed, Parallel, and Cluster Computing 
 
             Abstract: As LLM inference becomes a major cloud workload, its growing energy footprint makes cluster-wide energy optimization increasingly important. Serverless LLM serving helps platforms absorb traffic volatility by elastically sharing GPU resources across models, but this sharing also makes energy optimization difficult. Multiple co-resident models run under one device-wide operating point, while their resource demands and latency slack change across execution phases and load conditions. As a result, minimizing energy requires coordinated scheduling across request placement, runtime resource adaptation, and workload consolidation.
 We present Festina, a profiling-guided, power-aware control plane to minimize cluster-wide energy for serverless LLM serving. Unlike common global-local schedulers that focus on throughput or tail latency, Festina makes energy-first decisions by jointly coordinating request placement, SM partitioning, and GPU operating points under TTFT/TBT SLOs. In our system, a lightweight global scheduler performs fast, SLO-safe, energy-aware placement using constant-time lookups from offline profiles and GPU state summaries. On each GPU, a phase-aware local scheduler continuously adapts task batching and compute resources to minimize power consumption. Festina further performs energy-aware workload consolidation to reduce GPUs' static power consumption via SLO-aware migration. Comparison with four SOTA LLM serving systems and one DVFS-augmented system demonstrates that Festina reduces energy consumption by up to 56% while maintaining parity in SLO attainment (within a 2% margin)
     
Submission history  From: Tianyu Wang [ view email ]            [v1] 
        Mon, 29 Jun 2026 14:44:24 UTC (2,986 KB) 
              [v2]  
        Tue, 13 Oct 2026 17:21:56 UTC (3,207 KB) 
 
   
   
      
        
       Full-text links: 
       Access Paper: 
       
   
View a PDF of the paper titled Energy-Aware Scheduling for Serverless LLM Serving on Shared GPUs, by Tianyu Wang and 4 other authors   View PDF    HTML (experimental)    TeX Source
    
       <a href="http://arxiv.org/licenses/nonexclusive-distrib/1.0/" title="Rights to

准入链：逐GPU DVFS无法跨同卡co-resident模型独立设点→按TTFT/TBT余量联合全局placement、局部SM/phase与整合迁移→重新考虑只看busy动态功耗而忽略cluster静态功耗的控制范围。拟2+2+2=6标准必要Source，不因scheduling/safety词默认全附件深审；现有Books待实际owner差额判断，不预签I。

日期原字段联合界：{"status":"bounded","arxiv_id":"2606.30391","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:55:58Z","source_fields":{"record_id":"10.48550/arxiv.2606.30391","doi":"10.48550/arxiv.2606.30391","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:55:58Z","created":"2026-06-30T03:55:58Z","submitted_v1":"2026-06-29T14:44:24Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}


### 2606.29805 — 第四批具体漏项准入

题名：Clearer Sight, Fewer Lies: Oriented Pickup Preference Optimization for Multimodal Hallucination Mitigation

[exact-v1完整AB/history原件](SUP_ABSLATE_2606.29805v1_20261106.html)，完整原文：

 Computer Science > Computer Vision and Pattern Recognition 
 
             Abstract: Multimodal Large Language Models (MLLMs) are prone to hallucination as their generation preferences are insufficiently calibrated to visual evidence, causing them to fall back on linguistic priors, rather than faithful grounding. In this work, we start from an empirical observation: when query-relevant visual evidence is explicitly strengthened using the model's own attention, generation becomes more accurate, suggesting that many failures do not arise solely from missing perception, but from an insufficient tendency to trust the evidence the model has already attended to. Motivated by this finding, we propose Oriented Pickup Preference Optimization (\texttt{OPPO}), an evidence-aware alignment objective that learns preferences over the strength of visual evidence, rather than only response quality. Concretely, \texttt{OPPO} contrasts the same faithful response under stronger, anchored, weaker-evidence views, turning naive visual preference into ordered visual-evidence alignment. We further combine this objective with fine-grained span-level and token-level regularization to stabilize the training. Besides, we provide a theoretical analysis showing that ordered evidence margins induce a positive lower bound on local visual sensitivity. Extensive evaluations across hallucination and general-purpose benchmarks demonstrate that \texttt{OPPO} consistently outperforms baseline methods.
     
Submission history  From: Xin Zou [ view email ]            [v1] 
        Mon, 29 Jun 2026 05:33:22 UTC (6,682 KB) 
              [v2]  
        Tue, 30 Jun 2026 14:53:46 UTC (6,682 KB) 
 
   
   
      
        
       Full-text links: 
       Access Paper: 
       
   
View a PDF of the paper titled Clearer Sight, Fewer Lies: Oriented Pickup Preference Optimization for Multimodal Hallucination Mitigation, by Xin Zou and 7 other authors   View PDF    HTML (experimental)    TeX Source
    
       <a href="http://creativecommons.org/licenses/

准入链：只按好坏回答做偏好不能隔离evidence敏感性→固定同一faithful response，在强/锚/弱evidence view上排列偏好并约束span/token→重新考虑视觉grounding的训练比较单位。拟2+2+2=6标准必要Source，不因scheduling/safety词默认全附件深审；现有Books待实际owner差额判断，不预签I。

日期原字段联合界：{"status":"bounded","arxiv_id":"2606.29805","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:45:41Z","source_fields":{"record_id":"10.48550/arxiv.2606.29805","doi":"10.48550/arxiv.2606.29805","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:45:41Z","created":"2026-06-30T03:45:40Z","submitted_v1":"2026-06-29T05:33:22Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}



28385 RoboGaze完整AB/history已读，具有评价盲点信号但日程下界Jun23、registered上界Jun30跨日，不能用Submitted说已Jun23公开或Jun30登记冒当日；28351 HyperSU同样下界Jun4/上界Jun30跨日。暂不作为确定当窗候选，不评分、不深入其Methods；官方当日公告片/dated作者首次正文可定点恢复，未授正面证据/Books或无遗漏。29501 A2World联合界合法Jun30，但AB仅泛称共享预训/双适配收益，须读决定贡献的最小core与已有官方日期线索再准入，不按机器人主题自动入选。

## 官方相关标题定点准入校准（首14；不是604项逐条队列）

月表primary/cross-list分段、ID升序而非日公告：只按已知Jun30身份邻域作相关标题线索；其中selected完整AB见SUP_OFFICIAL_AB_0/1_20261106.json，未将全月或所有604身份转逐项关闭。原七主题/487仍只是主题导航，不把两个数字相加当独立候选。

Festina30391与Jun30旧小时窗已验同v1事件直接去重（原8分/08:00不改）；本次2+2+2=6只是未完成事件去重前的拟议，不生效为新候选。root已确认，不借该日Methods。

- 2606.29171：完整题摘原件在AB_0（实际ID为准），准入链：ridge/SAE的符号policy仅解释替代模型；以ΔX/ΔY分解SFT样本作用，重新考虑只归因feature而不归因行为规则。拟2+1+2=5；日期{"status":"bounded","arxiv_id":"2606.29171","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:34:32Z","source_fields":{"record_id":"10.48550/arxiv.2606.29171","doi":"10.48550/arxiv.2606.29171","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:34:32.000Z","created":"2026-06-30T03:34:31.000Z","submitted_v1":"2026-06-28T03:32:06Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。标准必要域，未预签Books。

- 2606.29178：完整题摘原件在AB_0（实际ID为准），准入链：干净饱和任务无法区分retention→受控noisy-write显示相似度高仍检索错，重新考虑memory策略的评价人口。拟2+1+2=5；日期{"status":"bounded","arxiv_id":"2606.29178","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:34:39Z","source_fields":{"record_id":"10.48550/arxiv.2606.29178","doi":"10.48550/arxiv.2606.29178","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:34:39.000Z","created":"2026-06-30T03:34:39.000Z","submitted_v1":"2026-06-28T03:46:46Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。标准必要域，未预签Books。

- 2606.29196：完整题摘原件在AB_0（实际ID为准），准入链：probe最强层随scale变且白盒/行为脱钩→拒用单层AUROC与平滑普适power-law代签evaluation awareness。拟2+1+2=5；日期{"status":"bounded","arxiv_id":"2606.29196","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:34:58Z","source_fields":{"record_id":"10.48550/arxiv.2606.29196","doi":"10.48550/arxiv.2606.29196","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:34:58Z","created":"2026-06-30T03:34:57Z","submitted_v1":"2026-06-28T04:48:17Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。标准必要域，未预签Books。

- 2606.29389：完整题摘原件在AB_0（实际ID为准），准入链：threshold-circuit能力陈述未给具体crypto构造→两个显式Transformer映射给有限宽深可实现上界，不把确定性函数授真实随机源。拟2+2+2=6；日期{"status":"bounded","arxiv_id":"2606.29389","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:38:21Z","source_fields":{"record_id":"10.48550/arxiv.2606.29389","doi":"10.48550/arxiv.2606.29389","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:38:21Z","created":"2026-06-30T03:38:21Z","submitted_v1":"2026-06-28T13:26:01Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。标准必要域，未预签Books。

- 2606.29441：完整题摘原件在AB_0（实际ID为准），准入链：prompt activation cone可漏prefill→response-time首token probe/halt与steering互补，utility含hedging反侧而非只MMLU。拟2+2+2=6；日期{"status":"bounded","arxiv_id":"2606.29441","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:39:16Z","source_fields":{"record_id":"10.48550/arxiv.2606.29441","doi":"10.48550/arxiv.2606.29441","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:39:16Z","created":"2026-06-30T03:39:15Z","submitted_v1":"2026-06-28T15:05:12Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。仅具体安全/设计反证/纠错域必要深入，未预签Books。

- 2606.29502：完整题摘原件在AB_0（实际ID为准），准入链：skill-conditioned不是固定可信teacher→同task/anchor两on-policy views比return-to-go后局部换teacher，重新考虑单向privileged distill。拟2+2+2=6；日期{"status":"bounded","arxiv_id":"2606.29502","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:40:20Z","source_fields":{"record_id":"10.48550/arxiv.2606.29502","doi":"10.48550/arxiv.2606.29502","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:40:20.000Z","created":"2026-06-30T03:40:20.000Z","submitted_v1":"2026-06-28T17:02:18Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。标准必要域，未预签Books。

- 2606.29522：完整题摘原件在AB_0（实际ID为准），准入链：可读scratchpad不等被后续计算使用→固定visible text编辑写入state的内部表示并验已知后果，重新考虑process监督faithfulness测试单位。拟2+2+2=6；日期{"status":"bounded","arxiv_id":"2606.29522","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:40:43Z","source_fields":{"record_id":"10.48550/arxiv.2606.29522","doi":"10.48550/arxiv.2606.29522","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:40:43.000Z","created":"2026-06-30T03:40:43.000Z","submitted_v1":"2026-06-28T17:32:59Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。仅具体安全/设计反证/纠错域必要深入，未预签Books。

- 2606.29713：完整题摘原件在AB_1（实际ID为准），准入链：多组件verification仅终局二值可饱和→过程/结果reward分开，且自演化出现跨benchmark specialist负迁移而非普遍泛化。拟2+1+2=5；日期{"status":"bounded","arxiv_id":"2606.29713","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:44:05Z","source_fields":{"record_id":"10.48550/arxiv.2606.29713","doi":"10.48550/arxiv.2606.29713","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:44:05.000Z","created":"2026-06-30T03:44:04.000Z","submitted_v1":"2026-06-29T02:37:13Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。标准必要域，未预签Books。

- 2606.29719：完整题摘原件在AB_1（实际ID为准），准入链：单snapshot evaluator coupling可在版本变化后反转→八条件/重测与format confound诊断，重新考虑报告可复算身份与稳定性。拟2+1+2=5；日期{"status":"bounded","arxiv_id":"2606.29719","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:44:11Z","source_fields":{"record_id":"10.48550/arxiv.2606.29719","doi":"10.48550/arxiv.2606.29719","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:44:11.000Z","created":"2026-06-30T03:44:10.000Z","submitted_v1":"2026-06-29T02:55:01Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。仅具体安全/设计反证/纠错域必要深入，未预签Books。

- 2606.29959：完整题摘原件在AB_1（实际ID为准），准入链：固定k/二值gate不能量graded context→校准既有uncertainty再分配0/1/5/abstain，matched-quality小模型可反增latency。拟2+1+2=5；日期{"status":"bounded","arxiv_id":"2606.29959","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:48:26Z","source_fields":{"record_id":"10.48550/arxiv.2606.29959","doi":"10.48550/arxiv.2606.29959","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:48:26.000Z","created":"2026-06-30T03:48:25.000Z","submitted_v1":"2026-06-29T08:36:33Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。标准必要域，未预签Books。

- 2606.30128：完整题摘原件在AB_1（实际ID为准），准入链：长CoT收益可能混入content/计算→同plan自然短长配对与DAG等义干预/filler区分，重新考虑仅以token数解释reasoning收益。拟2+2+2=6；日期{"status":"bounded","arxiv_id":"2606.30128","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:51:23Z","source_fields":{"record_id":"10.48550/arxiv.2606.30128","doi":"10.48550/arxiv.2606.30128","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:51:23.000Z","created":"2026-06-30T03:51:22.000Z","submitted_v1":"2026-06-29T11:06:46Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。仅具体安全/设计反证/纠错域必要深入，未预签Books。

- 2606.30388：完整题摘原件在AB_1（实际ID为准），准入链：grokking延迟经验曲线缺优化条件→Adam shrinkage的shell-core/首次逃逸近似推scale，重新考虑仅把延迟视作通用power law。拟2+2+2=6；日期{"status":"bounded","arxiv_id":"2606.30388","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:55:55Z","source_fields":{"record_id":"10.48550/arxiv.2606.30388","doi":"10.48550/arxiv.2606.30388","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:55:55.000Z","created":"2026-06-30T03:55:55.000Z","submitted_v1":"2026-06-29T14:43:02Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}。标准必要域，未预签Books。

29567 SurrogateShield：复用本地类型替换/恢复映射+级联探测，只验证corpus utility与100query恢复，没有具体新隐私机制或改变既有pseudonymization边界的证据，贡献前N；F1/零恢复不授无PII。30571 conversation attractors：latent/style/stance相关与不对称影响未连到新的task-correctness、执行或独立性条件，贡献前N；不因观测研究本身而排除。root已独读两完整AB/具体理由通过。

29501 A2World最小core实际已读exact-v1§3.1–3.3：action MLP加timestep/AdaLN、view identity+cross-view、dataset-consistent batch、sim按真实relative-action弧长采history并双通道注入、policy新增独立action噪声/AdaLN-MLP而共享attention；不是只由pretrain规模/robot主题准入。拟2+2+2=6：固定history时间采样可能丢运动阶段→动作弧长约束history预算与shared dynamics prior的两种适配接口→重新考虑history selection/transfer时该固定哪些action/view/decoder条件。arxiv联合界合法Jun30；官网仓库README当前无首次日期，未用第三方‘released Jun28’当官方早公开。待root校准，不先深入全评估/附件。


## OPPO必要Source与具体已有覆盖

2606.29805，2+2+2=6，标准必要域完成：[v1必要原件](SUP_LATE_CORE_2606.29805v1_20261106.html.gz.b64)§2–4/6，Table2–7直接采用域。固定同一faithful y，比较三view下各自policy/reference logratio并叠两个ordered sigmoids；不能把不同condition的partition function沿原response-DPO解释相消。attention warp放大强view、500-step forwarddiffusion做弱view，顺序是构造假设，attention命中不认证真正利用/因果grounding。pivot-span/token regularizer与主DPO共同训练，未照录解析中不完整token式，不采用local sensitivity理论为真正语义利用保证，不需全AppendixB。

8k RLAIF-V/TextVQA mixed，LLaVA1.5-7B/Qwen2.5VL7B/LLaVANeXT8B，LR5e-7/B32/2epoch/4H20约2h每epoch，强view离线另需数小时；precision/seeds/serving concurrency/SLO未披露为Not Disclosed。DPO/mDPO/CHiP同pipeline重测greedy/相同judge，但各default参数，不与不同基座/数据的外部引用行并成受控比较。T3 KIE OPPO31.57仍低base43.47，TextHalu部分弱CHiP；T4 MMBench67.5低base68.1，T5FPO移除有反侧但不授唯一因果，随机shift强viewT7退、attention5.4%错峰只该训练人口。全制备/多view/reference前向、训练/选择与独立recognition/grounding回归付费，不授无额外训练成本/所有能力保持。

拟NC：实际Ch34:453–459已明确固定答案比较输入condition下各自logratio，与同input输出pair不同；反事实view构造不认证语义保持/因果干预，gap可只来自压低blind，质量与全费须另验。三way只是这条条件比较接口的局部离散顺序，不为OPPO名或通用pair sigmoid再造差额。唯一owner TRAIN-DPO，未核代码/复现。

## SEVA受影响保证窄隔离（评分5不变，经验不抹）

29713作者实际读exact-v1§2–4.3、A训练/推理配置、L逐轮结果、N费用/O必要统计，原件SUP_LATE_CORE_2606.29713v1_20261106.html.gz.b64；不遍全附件。五component分别评分不意味着统计独立，过程reward可给受测recipe更多区分，不授一般非零梯度保证。§2.3/Prop2称除非perfect anti-correlation，否则正方差分量不能合成零方差，此普遍句有直接三分量反例：R1/R2/R3为三互斥穷尽等概率事件的indicators，wk=1/3，每项Var=2/9且任两corr=-1/2并非perfect anti，但总R恒1/3、Var=0。仅当某一正方差分量确与其余不相关时的较窄variance不等式可成立，仍不由reward variance单独证明policy gradient必非零。

另主文‘组内5–7个零/均值较小→全部advantage≈0’不成立：G8一项reward1其余0，按sample std得正项7/√8、负项-1/√8，均非零；q≈.37也非近全零。真正全同reward组A=0保留，不能由这条反例否定组内全同的真实故障。暂只隔离该普遍保证/必需论，不降分、不删本族、不抹process-v-binary经验。root待独核；不把这些保证写Books。

实际recipe：ANLI4992 GPT4omini结构标签/SFT3epoch；3B processGRPO G8/T1.2/B64/KL.001/350step、2RTX6000Ada，SFTbf16、greedy eval/vLLM1024output；7B LoRA128与后续不同round training不可混为3B同recipe。算法parse失败仍reward0，Rdiagnosis/calibration非独立真grounding。ClearFacts F1 64.9→69.0 paired-bootstrap仅同1590人口，3B HaluEval-2.6在其统计中不显著；35.9% falsepositive与negative label偏置反侧，JSON100%不授事实正确/安全部署。7B self-evolution R2–4 HaluEval增/TruthfulQA降、跨基准平均近乎平，不证明单一source分布是唯一因果（缺same-budget random-probe control）；种子切片不等独立训练种子。全teacher标注/probe生成、约130GPUh与API费用、重试/评估均计费，文字碳费小结与表23自相矛盾不采其碳数字。

## UCOB必要Source与局部teacher差额PRE

29502，2+2+2=6；实际exact-v1§4/6、B必要实现预算（SUP_LATE_CORE_2606.29502v1_20261106.html.gz.b64），不采用§5局部policy improvement作实际神经RL单调保证。两view各半实际rollout，按同task与anchor-state分组，选最高观察return记录与反侧差过门才蒸馏；两边在同winner prefix读teacher Top32支持并重归一KL，reference stopgrad，confidence gap/sigmoid不是真置信度，return max与anchor匹配不认证因果credit或完整hidden state相同。task/state两skill库、EMAutility/UCB与writer reflection均为额外选择/训练状态，技能文本不获事实或执行授权。

ALFWorld/WebShop 8A800、group8/trainB16、prompt8192/response512、150epochs/每5epoch validation；search4GPU/150step、B128/horizon4是不同人口，precision/独立训练seeds未明确为Not Disclosed。部分baseline引用、部分重跑；Qwen2.5-7B SearchQA48.2低RLSD49、Qwen3-1.7B42.1低Skill1 42.3，不能写全面支配。λ=.5与no-topK/单向/fixed-direction反侧留存；costFigure10仅training排validation/eval，reflection/全rollout/reference/utility维护/搜索与回归均计费。

当前Ch33:3319–3330已分action source与conditioning state，GAPD段仍以gold向student单向指导；尚缺不同prompt views都能因实际回报成为局部teacher的分责。只拟GAPD之后/“多步Credit...”之前一段（待sole PRE/窄位，不写真书）：

“额外skill上下文也不必永久占据teacher一侧：在同一task与可核anchor-state上分别采集带skill和不带skill的实际rollout，只有观察到足够return gap，才让较好一侧在同一已采response prefix上，以stop-gradient局部分布监督另一侧。[UCOB的受限分支](https://arxiv.org/html/2606.29502v1#S4)因此允许无skill路径纠正误导skill，而不是把更多上下文直接叫特权真值。Anchor只是可重建的比较身份，不保证隐藏状态、未来机会或随机后果相同，有限样本最高return也非因果credit；Top-K内重归一匹配不约束全部词表或证明完整policy单调改好。两view的prompt/环境/skill revision、winner prefix、return人口、support和gradient停止位置须共同冻结，utility更新与skill写入仍由各自Gate受理。双路交互、reflection、reference评分和全部验证均计费，训练阶段曲线不抵掉被排除的validation/eval；比较、支持或最终任务失配时，关闭该局部蒸馏，保普通outcome RL、已验skill和no-skill对照，不让观察赢家签发通用teacher权威与净省费。<!-- source-family:SF-2026-ARXIV-2606-29502 -->”

源注拟：“`SF-2026-ARXIV-2606-29502` — Daily2026-07-01补Jun30；exact-v1 §4/6/B必要，2+2+2=6，仅同task/anchor两prompt实际rollout观察回报决定局部teacher方向差额深入；保有限return非因果/Top-K条件匹配非fullpolicy保证、search反侧/训练费不含验证及全部双路/记忆费用，未核代码/复现。”

## A2World必要Source与具体已有覆盖

29501，2+2+2=6标准；实际读exact-v1§3.1–3.3/4.1–4.5（SUP_LATE_CORE_2606.29501v1_20261106.html.gz.b64）。action/view/state schema与sim/policy两适配core沿用，不把shared attention称token-expert MoE路由。Arc-uniform history的argmin可重复、zero-motion弧长退化，集合去重不保证恰m条或保每个turning point，不照抄作任意state可执行算法。历史生成后回写不成为新真实观察。

CosmosPredict2-2B视频初始化加multi-view/action后2.5B，2156k轨迹，64H200每卡B12/accum4/2epoch；sim8H200/30k或RoboNet60k，不同task细调；policy复制action分支+恢复crossattention后3B、32H200/20k，OOD24k，非同参数/总训练预算。标准baseline部分引用且pretrain数据/conditioning不同，不授唯一action监督因果。T3 RoboNet PSNR24.1低SAMPO25.3，T4 tSSIM .7401低DreamDojo .7778；T6 A-pre88.5与P-pre88.6、T7 P-pre98.8高A-pre98.6，不能采‘action优于所有task-specific预训’。T8同预算history对照支持局部取舍，不授counterfactual准确；真实约25rollout与sim64/8个policy-task点的人核相关R².93，不外推任意policy可替代真机。Precision/seeds/端到端latency为Not Disclosed，全部预处理/多stage训练、history制备、视频生成/解码与真机回归计费。

拟NC：实际Ch25:1346–1371有界history/自产与真值条件身份/rollback，1373–1399固定窗口/关键帧仍合理、read policy可按当前消费者选择但不签world truth。Arc按动作路程是这条有界选择的不同规则与有限验证，不为采样名造新原则；同prior适配sim/policy不让两消费者互相代验，Ch25:44训练期future辅助动作已分预测与部署消费。owner MULTIMODAL-WORLD-MODELS，未核代码/真机/复现。

## 29719 evaluator audit必要Source

2+1+2=5，具体评价反证域深入；实际exact-v1§3–6/A1–6（SUP_LATE_CORE_2606.29719v1_20261106.html.gz.b64）。所谓TTRL仅11个prompt prefix的无参数bandit weight更新，不是模型权重RL，也不认证独立认知策略。DeepSeek-chat executor，8text+8 text-proxied视觉题；只有一个mini evaluator吃真JPEG。112主+10ablation=122 unique reps不按所有阶段重复加数；May/June GPT4o同endpoint经api2d的差额是观察事实，不足归因‘唯一可能silent官方模型更新’。DMXAPI也是第三方入口，§6.3称official replication completed而§6.5称not attempted矛盾保留，不替作者升级来源权限或修成providerbackend证明。

coupling γ无界/基线归一，JSD仅stored weights可算，May无weights不能补；n=6策略聚合length相关.89与n=60个体.219/nonSig不互相取消，也不证明format confound消失。自eval零coupling可来自floor而非可靠独立性，ECE/Brier段与Limitations‘未exercise’亦披露不齐，只保实际有限diagnostic；未采一般sample-N规律或补其并行独立统计。参数/策略数/模态/代理差异、symbolic LR和versions混杂，不把所有8条件当唯一版本干预。26k API calls、约$44是该时段估计而非当前价格，全部rebaseline/弃样/格式审计均计费，hardware/precision/SLO不适用服务保证。

拟NC：实际Ch66:988–1027已承载evaluation identity包含harness/environment/scorer与预算、局部扰动/噪声与重验；本轮Sonnet同owner已有独核有效层不重写。本材料补具体API入口/版本条件的不稳定反例，不把厂商未确认backend变化当新事实。owner PLATFORM-EVALUATION-SYSTEM，未核代码/API重跑。

## 29959 retrieval budget必要Source

2+1+2=5标准；实际exact-v1§3–8/A1–2（SUP_LATE_CORE_2606.29959v1_20261106.html.gz.b64）。不训reader/retriever，先离线CB/OB1/OB5 outcome table，再校准既有seq-logprob/prefixentropy/margin，按0/1/5与abstain分配；置信度必须对应实际最终被返回的chosen answer，不用CB概率代OB正确性。诊断OOF frontier扫阈值与train/validation/test一次测分开；logistic单调calibration不能自动改AUROC排序。SelfRAG/AdaptiveRAG只是matched-reader triggers非全pipeline复现，预算必须区分retrieval call、passage tokens、full context、真实latency，k1仍一次call。

Qwen3-8B主/1.7–32B与家族局部复验，B1greedy短答案、Trivia/NQ/MSMARCO多corpus，hardware/precision/准确length cap/并发/SLO未披露为Not Disclosed。T3部署near-match仍比always低，NQ/MSMARCO需近全retrieval；MSMARCO selected confidence不胜naiveCB，k10可弱k5。T4 oracle同质量frontier不等部署T3阈值；测得8B gating133–136ms弱always107.5ms，32B316–320ms强always346.5ms，只授该batch1成本模型，不生产外推。校准/label audit/CB完整生成、retrieval与OB重复生成/全corpus索引和回归均计费；需要新鲜独立外证时强制检索，低置信可Unknown，不由自模型高概率豁免事实来源。

## 29441 activation-cone必要Source（具体安全域深入）

2+2+2=6；实际exact-v1§3–6、B/C与S adaptive直接表（SUP_LATE_CORE_2606.29441v1_20261106.html.gz.b64），未遍A–Z附件。训练baseline unsteered activation的前N=5 token mean→logistic probe，5-fold AUROC选层，fire后halt并换refusal，不把steering当halt或前几token检测当所有suffix覆盖。7个7–31B instruct模型，A100SXM4-80G/BF16；固定steering layer14/α1.3不是各model最优depth，40每attack/20intent、50benign小样本，不授普遍零风险；prompt探针40harmful+40多样benign，正文另150negatives口径不并成同population。

必须保原披露反侧：主Table2 halt列78/82%与邻近prose‘all0/40’不齐；paper-env/current-env/fresh-retrain不同，不拼成单一无条件零ASR。Mistral layer14实测projection norm增加92.1%推翻“全部benign nullspace”解释，其mis-aim机制仍inferred；‘校正错方向’不意味着gate=0，不采用corollary草图把所有single-layer gates一概推零的跨机制结论。Response probe与refusal向量cos小不独自证功能独立或真实semanticcommit，层1可读template表面，4/7模型新模板条件泛化弱/未定义（无harm分母），layer≥4亦有Qwen反例。

Adaptive S仅with-probe匹配条件，Llama无no-defense counterpart不能归因改善；probe-aware Llama残余ASR30%，Mistral四类基本不fire；past-window Llama0ASR伴100%benignFPR，不能称成功安全。n200 Mistralprefill residual15%按keyword、20.5%按LLMjudge，judge与词串/gibberish保分账；全部系统prompt端仍14–22%FPR。MMLU250样本不见变化但100benign static hedging20→36%，utility不是单能力分。全positive/negative制备、按model选层/重训、probe/前N生成/monitor与自适应攻击和benign回归均计费；当前精确v1的env更新字段不授Jun30逐字历史或所有后验run当日已完成。未核代码/实机复现。

### 29959/29441具体已有覆盖

29959拟NC AGENT-RAG，实际Ch76:35–45与458–470：reader条件化跳检索score不授永久知识或证据缺席，router/Reader与query producer分责，训练/评分/索引及全请求成本须按独立质量验；本材料的0/1/5离散操作点与小/大reader净费反侧保报告，不把成熟logistic校准或增加一档k当知识缺口。相关chosen-answer风险/accuracy-v-ranking仅作有限诊断，不授全域概率保证。

29441拟NC PLATFORM-SECURITY，实际Ch72:203–211已有exact-trigger之外的邻域/变体与clean fidelity分验；1150–1168明确风险读出不改授权，解释/activation一致性不证明真实因果，policy版本、falsepositive与原作用域共同验收。本论文首N hidden detector是受限监控实例；拟长期采用的是跨template/benign反侧所要求的检测资格，而非“首N hidden”这份未证泛化的量尺。不为response-probe名再写重复Gate或采未证corollary。初始candidate与6分保留。

## 29522 causal registers必要Source与具体已有覆盖

2+2+2=6，scratchpad设计反证域深入；实际exact-v1§2–7/B/C必要（主域原件SUP_LATE_CORE_2606.29522v1_20261106.html.gz.b64，B/C配置原页同URL）。固定literal token/位置/visible coordinate/当前move，只改当前phase-token resid_pre的低rank方向，经其KV作用于后续；不retroactively重算已存在其他prefix cache，但新生成位置可继续传播改变。已知Q8/D8规则给edited branch唯一后果；move-swap与conflicting continuation对照分别验当前move/非复制，不能以单next-token变化冒正确更新。

同sampled sequences/终值的final-answer与running-state LoRA16 α32，LR1e-4/4epoch/maxlen256、每group11346trainitems/3782distinct sequences长度1–6及856val，trainingloss位置/额外中间监督tokens不同，非同compute证明。Qwen2.5Coder7B主/Mistral7B复验，验证集先锁layer12/rank16，n400discriminatingitems/metric，D8路线八持出confirmatory但不是八独立训练；GPU/precision/训练seeds/实测cost为Not Disclosed。Qwen editedbranch .80/.91仅所选反事实人口，完整自生成prefix先gold精确筛选仅留Q8 .46/D8 .77，Q8继续时use .66/final .72较弱，不能把条件成功冒端到端faithful比例。Q8 edge/ D8 fouredge局部ablation支持当前route，不授全网络唯一算法。数据制备/适配/probe选层/全部patch/控制和独立behavior回归付费；自然语言CoT/工具状态/生产透明性仍未验证。

拟NC WORLDVIEW-REPRESENTATION，实际Ch5:99–105已有一阶attribution筛边只支持指定反事实logit行为、不是唯一全模型circuit；规则混合下几何共享、rule选择和state恢复分责；object身份/输出通路须再做冲突输入干预。当前有限state-writing机制是这条“表示能读出≠后续怎样消费”的新局部验证，不为scratchpad名再写相同因果资格，完整KV patch细节留Report。

## root首次必要Source的实际消费与最终处置

本作者已实际顺读Review R22/R23六项全部必要记录，并与已读题摘/日期闭合；不再为同一6篇重复Methods。以下只采用其已核有限命题，不把reader读过的原件当代码或复现。

29171 SMDA（2+1+2=5，标准完成）：75 SAE features的Ridge拟拒答proxy、单SFT步数值activation差后再线性化ΔX/ΔY；只归因surrogate而非完整refusal。Llama3.2-3B/layer10/200对，64–70% test fidelity、harmful前缀为proxy改写，n25标签审校，人口/小split改变排名；未做按influence删样重训。此处仅报告特定proxy诊断，不自动删数据或把系数命名升行为规则真值；实际Ch5:79/99–105已有readout-v-实际因果通路分责，不需为未经干预验证的删样建议造Book。完整SAE制备/每pair干预/全eval与独立重训验证均计费，硬件/precision/端到端收益不作为采用结论。

29178 TraceRetain（2+1+2=5，标准完成）：gpt5mini/embedding3large/top5/K50/max50steps；clean两seed，其余单seed。20任务CEM选权非onlineRL且与seed42重叠，75%同task失败写入故意有利于success/redundancy特征，不授任意污染鲁棒。clean排序CI不闭，‘一个对no-memory显著而另一个不显著’不授两方法显著差；P@5代理与task success分别报，heldout50同分布无新写。全CEM/embedding/retention/read与episode回归计费，少steps不授测得墙钟。NC AGENT-MEMORY，实际Ch77:185–201已分per-item保留value、hardcap错误挤出/不是真值及heuristic回退；本次clean饱和/noisy局部反证是该选择的条件验证，不为新scorer名重写。

29196 awareness（2+1+2=5，标准完成）：203合成pair的answer-token均值方向→SAD400 prompt平均投影AUROC，逐层取max/深度；黑盒单prompt关键词只在valid人口算accuracy，Llama1B valid .6不能抹分母。11模型Qwen/Gemma/Llama不等同全family scaling，32B上限/单split/污染diagnostics不排语义接触。AUROC与accuracy不直接数值排胜负，Gemma27深度.304非所有大模型近第1层。NC WORLDVIEW-REPRESENTATION，实际Ch5:73–85/94–109已有层间几何/probe测量身份与独立行为/因果消费分责；本次新family条件是局部验证，不授实际战略性evaluation gaming。全部activation/probe选择与行为回归计费，未复现。

29389 crypto（2+2+2=6，标准完成）：实际消费root R23精确v1§5/结论的理想hard-attention/threshold-gate编译构造；只报告有限构造性可实现上界。标准softmax不继承精确0/1布线，确定性cryptographic pseudo-random function不是真外生随机源；玩具密码/无padding分支不认证生产密码、训练可学性或实际hardware性能。单一构造不能反推任意Transformer最小depth下界，该普遍主张明确隔离，不写Books、不授精确全证明已核；理论范围hardware/precision/运行预算不适用，编译/规模/实现成本仍不得当免费。

30128 verbosity（2+2+2=6，具体反证域深入完成）：实际消费root R23精确v1§3–6，两路线为25model自然same-plan短长的observational estimand，与四target/八benchmark的语义rewrite干预，不混成一个纯length随机试验。Validator会按长度产生反向selection、双validator交集衰减，positive point不等显著；rewriter长度/写作质量仍混杂，最大redaction是OOD且改变采样，filler只排该非语义填充而非所有extra-forward贡献。所有多trace/validator/rewriter/重采/评分与完整任务回归付费，本次不采用跨model的统一效果数或性能/SLO保证。拟NC WORLDVIEW-LLM-INTELLIGENCE（以ROADMAP实际ID复核），实际Ch8:365–381将额外计算宽/深、轨迹稳定、可消费中间state与外部正确性分开，尤其381明确增加长度不提供计算路径证明；当前两套受限测量进一步验证“量不代用途/语义”，不替换该链或宣布纯content因果已定。

30388 grokking（2+2+2=6，标准完成）：实际消费root R23精确v1§3–5.1/结论。仅报告假设shell/core可达域、Adam joint-state小步/大batch SDE、耦合L2、晚期scalar preconditioner/近单位扩散与半径线性化的条件模型；初始化范数集中不独自证明shell/core组织，近各向同性梯度协方差亦不充分推出其他近似。不能移成AdamW/普通LLM scaling law。验证限两层MLP/两代数任务、FP32/每配置10runs，不把FP16异常当所有设备结论；全训练/校准/近似验证付费。不拟采用精确普遍界或为理论名添Book，故仅报告这个有限解释上下文，未核代码/复现。

SEVA最终拟暂缓的对象仅§2.3/C.7两个中心普遍保证，不是把未做附件转H：root已独核反例成立，算法/经验必要域完成，5分不变。过程reward可改善所测recipe、可能引入negative预测偏差与跨bench特化均保；这些经验与Ch33既有全同reward组退化/typed credit背景相容，不把‘positive Var→非零policy gradient/多组件必需论’写Books。定点重开须明确component联合分布/梯度条件与有效证明，不能只增加另一个reward component或重复宣称独立评分。

## 首批准入校准包

日期按合同联合界：精确v1与arxiv.content/findable/同DOI registered；最早界来自对应v1提交和官方公告日程，并非把Submitted或created称实际公开。全部初批最早界2026-06-30T00:00Z，最晚界见下，整个区间落同一BJT日Jun30；current metadata若更新只取v1日期，贡献只用exact-v1原件。历史规则见研究合同引用官方2025-01-06规则，工具仅复算，不替原件。

### 2606.30562 — 拟准入

题名：Morphing into Hybrid Attention Models

原件：[exact-v1 abs](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.30562v1_20261106.html)；官方<https://arxiv.org/abs/2606.30562v1>。

完整摘要：

Hybrid attention models improve long-context efficiency by retaining only a subset of full-attention layers and replacing the remaining layers with linear attention. However, the effectiveness of Transformer-to-hybrid conversion critically depends on which layers preserve full attention. Existing hybrid layer selection methods typically rely on heuristic strategies such as fixed placement patterns or layerwise scoring, implicitly treating layer importance as isolated and overlooking the interdependent layer effect under a global hybrid configuration. In this work, we formulate hybrid layer selection as a budget-constrained subset optimization problem. We further propose FlashMorph (Fast LAyer Selection for Hybrid MORPHing), an effective, efficient and scalable layer selection method for Transformer-to-hybrid conversion. FlashMorph first constructs a morphable model by equipping each full-attention layer with a converted linear-attention branch. It then freezes all model weights and jointly optimizes layerwise gates on synthetic long-context retrieval data, with a linearization regularization that encourages the model to rely on linear attention for efficiency. The learned gates are discretized under a preset full-attention budget to instantiate the hybrid architecture, followed by standard logits distillation and long-context finetuning. Extensive experiments show that FlashMorph discovers more effective hybrid configurations, preserves strong long-context recall and general benchmark performance while substantially reducing layer selection cost compared with existing layer selection methods, demonstrating its effectiveness, efficiency, and scalability.

准入/排除理由：独立layer scoring忽略混合结构内层间依赖 → 冻结全模型并在synthetic retrieval上联合学gates、按full-attention预算离散化 → 重新考虑hybrid conversion先定周期布局还是联合选择；owner MODEL-LONG-CONTEXT，待Source验证选择成本/蒸馏/长上下文恢复边界。

原始日期字段及联合界：`{"status":"bounded","arxiv_id":"2606.30562","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:58:57Z","source_fields":{"record_id":"10.48550/arxiv.2606.30562","doi":"10.48550/arxiv.2606.30562","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:58:57Z","created":"2026-06-30T03:58:57Z","submitted_v1":"2026-06-29T17:02:34Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}`。

### 2606.29858 — 拟准入

题名：Smooth Scaling Laws Hide Stepwise Token Learning

原件：[exact-v1 abs](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29858v1_20261106.html)；官方<https://arxiv.org/abs/2606.29858v1>。

完整摘要：

Language model loss follows remarkably regular scaling laws over model and data size, yet it remains unclear why the aggregate loss should exhibit a power-law form. Existing explanations often attribute this regularity to a heavy-tailed spectrum of pattern difficulty in natural language, but this view has not been directly validated at token-level granularity in large-scale real-data training. We present a token-level framework that decomposes scaling laws into localized learning events of individual contextualized tokens. By fitting token loss trajectories with sigmoids, we show that token learning is concentrated in localized transitions, giving rise to a learning-time spectrum that dominates the scaling-law shape. Across more than one hundred pre-training runs on large and diverse real-language corpora with modern LLM architectures, scaling up to 6B parameters and 300B training tokens, the measured learning-time spectrum quantitatively reconstructs the validation loss derivative along the training-step $T$, data-scale $D$, and model-scale $M$ axes. We further show that the same signal is actionable: by reshaping the training distribution according to when tokens become learnable, we alter the optimization trajectory and achieve 11\% faster validation-loss reduction. These results provide direct empirical evidence that scaling laws are governed primarily by the distribution of token-level learning times, and that this distribution can be used not only to explain scaling behavior but also to improve training performance.

准入/排除理由：aggregate power-law易被解读为均匀连续学习 → token轨迹局部转变及learning-time spectrum重建aggregate导数 → scaling解释与数据重加权不能只看平均loss；owner WORLDVIEW-SCALING-LAW/TRAIN-PRETRAINING边界待核。

原始日期字段及联合界：`{"status":"bounded","arxiv_id":"2606.29858","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:46:38Z","source_fields":{"record_id":"10.48550/arxiv.2606.29858","doi":"10.48550/arxiv.2606.29858","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:46:38Z","created":"2026-06-30T03:46:37Z","submitted_v1":"2026-06-29T06:53:30Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}`。

### 2606.29239 — 拟准入

题名：Breaking the Rounding Trap: Securing LLMs against Quantization-Conditioned Backdoors

原件：[exact-v1 abs](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29239v1_20261106.html)；官方<https://arxiv.org/abs/2606.29239v1>。

完整摘要：

Model quantization is a key technique for reducing storage and inference costs when deploying large language models in practice. However, recent studies show that the discretization and rounding errors introduced by quantization can be exploited by adversaries to construct quantization-conditioned backdoor (QCB) attacks. Under such attacks, malicious behaviors remain dormant in the full-precision stage and are activated only after quantized deployment, thereby bypassing conventional security auditing and detection mechanisms. To address this threat, we propose a proactive pre-quantization defense method, QuantGuard. Our method introduces differentiable rounding control variables and combines error-guided rounding reversal constraints, output-distribution consistency, and weight-distance regularization to finely regulate critical rounding behaviors. Crucially, QuantGuard utilizes only a small calibration dataset and does not modify existing quantization algorithms. This design breaks the precise alignment between attacker-crafted weight patterns and quantization boundaries, effectively suppressing the post-quantization backdoor activation pathway while preserving the model's original functionality and performance. We conduct systematic experiments on six mainstream LLMs (including the LLaMA-3 and Qwen2.5-Coder) using three quantization precisions (INT8, FP4, and NF4) across three representative scenarios: vulnerable code generation, content injection, and over-refusal. The results show that QuantGuard consistently mitigates QCB attacks, reducing the attack success rate to a level comparable to the clean model while largely preserving performance on general capability benchmarks. With low computational overhead, our method offers an effective, practical solution for secure quantized LLM deployment.

准入/排除理由：FP安全审计不能保证量化后安全 → calibration数据驱动可微rounding修复量化触发backdoor → deployment安全验收应绑定真实量化产物与校准；owner PLATFORM-SECURITY，安全具体增量，必要深入仅受影响机制。

原始日期字段及联合界：`{"status":"bounded","arxiv_id":"2606.29239","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:35:43Z","source_fields":{"record_id":"10.48550/arxiv.2606.29239","doi":"10.48550/arxiv.2606.29239","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:35:43Z","created":"2026-06-30T03:35:43Z","submitted_v1":"2026-06-28T07:06:46Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}`。

### 2606.28843 — 拟准入

题名：The Heterogeneous Safety Impacts of Benign Multilingual Fine-Tuning

原件：[exact-v1 abs](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.28843v1_20261106.html)；官方<https://arxiv.org/abs/2606.28843v1>。

完整摘要：

Fine-tuning a large language model is a ubiquitous method for enhancing its capability on a specific downstream task. However, prior work has shown that this increase in capability comes with a cost: it can increase a model's tendency to respond to unsafe adversarial prompts, even when fine-tuning with non-adversarial data. We present the first comprehensive empirical study of this phenomenon in multilingual settings by fine-tuning Llama-3.2, Qwen3, and Gemma-3 models using benign data translated across nine languages. We find that safety outcomes are highly sensitive to both the choice of fine-tuning language and the evaluation language, with adversarial compliance rates increasing four-fold in some settings. Multilingual safety drift is decoupled from general capability metrics, and occurs heterogeneously across languages and models. Fine-tuning in non-English languages often induces smaller internal representational drifts than English, but these shifts lead models to default to either exaggerated compliance or refusal. As such, assessing fine-tuning impacts solely in English provides inadequate assurance for deployment. To facilitate further research into these cross-lingual safety blind spots, we release the Multilingual-Benign-Tune dataset and the SORRY-Bench-Multilingual evaluation suite.

准入/排除理由：benign SFT不等于跨语言安全不变 → 同训练/评价语言相互作用且capability与safety drift脱钩 → 英文单切片不足作为多语部署门槛；owner TRAIN-SFT/PLATFORM-EVALUATION-SYSTEM待核。

原始日期字段及联合界：`{"status":"bounded","arxiv_id":"2606.28843","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:28:41Z","source_fields":{"record_id":"10.48550/arxiv.2606.28843","doi":"10.48550/arxiv.2606.28843","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:28:41Z","created":"2026-06-30T03:28:40Z","submitted_v1":"2026-06-27T10:05:36Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}`。

### 2606.29983 — 拟准入

题名：Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping

原件：[exact-v1 abs](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29983v1_20261106.html)；官方<https://arxiv.org/abs/2606.29983v1>。

完整摘要：

Looped Transformers, which repeatedly apply a shared transformer block, are an architecturally natural fit for variable-length algorithmic tasks. Although they can exhibit strong length generalization beyond the length of training sequences, this behavior is brittle, yielding high out-of-distribution (OOD) variance, even across well-performing in-distribution solutions. We trace this variance to the spurious correlation in simple algorithmic tasks between sequence length and number of loops. Introducing stochasticity into the number of loops during training sharply reduces OOD variance and stabilizes predictions across inference-time loop counts. To improve upon heuristic randomization schemes, we further analyze RL-Halting as a learned stochastic schedule and find that it generally improves the accuracy-stability trade-off. Across binary addition, Dyck-1, Unique Set, and Copy, learned stochastic stopping often improves this trade-off but can also stabilize a suboptimal computation. Our work suggests that "when to stop" should be treated as a training-time design choice, not merely an inference-time computation-allocation rule.

准入/排除理由：loop count可与训练序列长度形成伪相关 → stochastic stopping降低OOD方差但可稳定次优计算 → halting不只是推理预算而是训练分布选择；owner MODEL-TRANSFORMER-LAYER；局部算法任务负面边界合格，不外推LLM。

原始日期字段及联合界：`{"status":"bounded","arxiv_id":"2606.29983","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:48:50Z","source_fields":{"record_id":"10.48550/arxiv.2606.29983","doi":"10.48550/arxiv.2606.29983","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:48:50Z","created":"2026-06-30T03:48:50Z","submitted_v1":"2026-06-29T08:58:09Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}`。

### 2606.29116 — 代表排除

题名：Characterizing Large Language Model Agentic Workflows: A Study on N8n Ecosystem

原件：[exact-v1 abs](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29116v1_20261106.html)；官方<https://arxiv.org/abs/2606.29116v1>。

完整摘要：

Large Language Models (LLMs) are rapidly being adopted in low-code and no-code automation platforms, where non-expert users design workflows that combine natural language understanding with external services and APIs. LLM agents are LLM systems that use LLMs as a core "brain" to reason, plan, and autonomously execute complex, multi-step tasks. In this paper, we present the first large-scale empirical study of LLM agentic workflows in low-code automation platforms. We analyze more than 6,000 publicly available n8n workflows and examine four aspects of their design: task distribution, structural and tool use patterns, reliability mechanisms, and autonomy levels. Our analysis shows that LLM workflows are not merely prompt response pipelines. Instead, LLMs are commonly embedded within broader automation structures involving control logic, external tools, communication services, storage systems, and human review points. We further find that while many workflows include lightweight post-processing or routing logic after LLM execution, explicit reliability mechanisms such as structured fallback paths, repair loops, failure-specific alerts, and human approval gates remain relatively uncommon. These results reveal a gap between the increasing deployment of LLM agents in practical automation ecosystems and the limited engineering support for reliability, safety, and governance. Overall, our study provides ten empirical findings and five research takeaways for researchers, platform developers, and practitioners seeking to understand and improve real-world LLM agentic workflows.

准入/排除理由：n8n公共workflow生态计数，报告可靠性机制少见；未由摘要提出机制成立条件、反证或新的可靠性设计因果界。保留为实证描述而不把“6000份/有fall-back少”当新系统原语；请reader校准是否错杀评价盲点。

原始日期字段及联合界：`{"status":"bounded","arxiv_id":"2606.29116","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:33:30Z","source_fields":{"record_id":"10.48550/arxiv.2606.29116","doi":"10.48550/arxiv.2606.29116","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:33:30Z","created":"2026-06-30T03:33:29Z","submitted_v1":"2026-06-27T23:57:01Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}`。

### 2606.29459 — 代表范围排除

题名：Interpretable Inverse Design of Metal-Organic Frameworks with Large Language Model Agents

原件：[exact-v1 abs](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29459v1_20261106.html)；官方<https://arxiv.org/abs/2606.29459v1>。

完整摘要：

Inverse design of metal-organic frameworks (MOFs) requires searching a combinatorially vast space where property labels are expensive and most machine-learning models reveal little about why a structure succeeds. We introduce LLM4MOF, a closed-loop framework in which language-model agents reason about chemistry, build candidate MOFs, and test them in simulation, refining hypotheses over ten autonomous iterations. One agent proposes interpretable design hypotheses over metal nodes, linkers, pore geometry, and functional chemistry, and a second translates them into constraints that select candidate MOFs, each made of a metal node, organic linker, and matching topology. Each hypothesis is tested through four diagnostic beams that apply different subsets of its constraints, so comparing them shows whether geometry, chemistry, or metal choice drives performance. Even when blind to the global property landscape of databases, LLM4MOF concentrates its search on top-performing structures across six adsorption, separation, and electronic-structure tasks within 400 property evaluations. The same loop also generates new MOFs de novo and validates them in live simulation, where it adapts the geometry to each requested condition, outperforming random search and a genetic algorithm at roughly $1 per campaign. LLM4MOF shows that language-model agents can run interpretable, simulation-grounded inverse design without training a model per objective.

准入/排除理由：LLM4MOF用simulation-guided agent做MOF逆设计，贡献证据是化学目标与400物性评估；AI for Science暂缓，不能借planning/evaluation owner重引。

原始日期字段及联合界：`{"status":"bounded","arxiv_id":"2606.29459","scope":"arxiv_v1_announcement_only","bounded_bjt_date":"2026-06-30","earliest_announcement_utc":"2026-06-30T00:00:00Z","registered_upper_utc":"2026-06-30T03:39:35Z","source_fields":{"record_id":"10.48550/arxiv.2606.29459","doi":"10.48550/arxiv.2606.29459","client_id":"arxiv.content","publisher":"arXiv","state":"findable","registered":"2026-06-30T03:39:35Z","created":"2026-06-30T03:39:34Z","submitted_v1":"2026-06-28T15:30:13Z"},"reasons":[],"limitations":["Conditional arXiv v1 announcement day only; not global first publication.","Raw-source authenticity and earlier text, withdrawal or revision signals require human review.","The schedule is a lower bound, not evidence of completed announcement; delays may occur."]}`。

## 首批必要Source与Books判断（R2准入后）

### FlashMorph — 2+2+2=6，标准完成，具体已有覆盖

作者实际读[精确v1](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_BODY_2606.30562v1_20261106.html)§3.2–3.4/Alg1/§4.1–4.4/Tables2–4；root R3独立必要域可复用。先训练all-linear替代支路，再冻结双支、联合优化标量gate，以answer-token hidden alignment和gate线性罚选择预算内Top-K，随后仍需logit distillation与长上下文恢复。比较保持Qwen3-0.6B/1.7B、训练数据/转换流水线、3:1预算；主selection 20M/2.1 GPUh只是一阶段，PostNAS等预算不同且有引用结果，不能叫全转换净省。NIAH 0.6B更难/更长切片与1.7B 256K均有反侧，不采全面支配。单GPU batch1 prefill/decode独立于检索质量，具体GPU型号/SLO/并发未披露，不外推生产。

Ch22[Hybrid按层精确访问预算](../../../../../books/part-02-model/22-long-context.md#hybrid-attention-还需要按层分配精确访问预算)及其前文已写完整组合资格、冻结混合系数选后训练、逐候选恢复和异构状态费用；本次是该选择分支的新局部证据，不因没有FlashMorph名称追加段落。精确URL/algorithm与成本留报告；未核代码/未复现。

### Token learning — 2+2+3=7，深入Source完成，Books窄差额待owner核

作者实际读[精确v1](https://arxiv.org/html/2606.29858v1)§3–6、AppendixA.1与A.3受控干预；root R3已独立§3–6。用sigmoid提取contextualized token主要loss transition，导数是局部pulse；只有aligned pulse近似共享时，aggregate下降率才近似learning-time spectrum与平均pulse的卷积，不从fit签唯一因果。Step轴1.5B MoE/300B，data轴290M MoE/1B–35B且50run选frontier，model轴10B tokens/60variant、以非embedding GFLOPs/token而非单纯参数数作轴；各轴调配方，不是同一固定recipe干预。§6以参考290M checkpoint跟踪1B候选tokens，再按2000–3800步学习事件比例分十bucket、续训数据重加权；所报11% validation-loss下降加快没有免去参考制备、trace存储/拟合及重排成本，不采普遍端到端训练净加速。AppendixA.1层级regularity到heavy tail只是附假设的解释；synthetic Mano只改变难度分布，不证明所有自然语料同机制。

Ch7“为什么会出现相对平滑的规律”已含异质模式/平均直觉；新差额至多是带共同pulse近似的有限分解，不改中心经验律、不传成能力跃迁定理。具体Books动作尚未授权/未发生。未核全部图像素/代码/复现。

### QuantGuard — 2+2+2=6，具体量化安全域深入完成，Books窄差额待owner核

作者实际读[精确v1 HTML](https://arxiv.org/html/2606.29239v1)§3.1–3.3/§4/§5关键对照与§5.6–5.7/§6/A.1–A.4。本次exact-v1 abs与HTML题名均为Breaking the Rounding Trap；QuantGuard为方法名，current无版本metadata题名不替历史版本题名，不另计家族。攻击方可控制训练/权重且知道quantizer，目标是FP良性而量化触发；防守者持FP权重、小calibration，无原训练管线。连续rounding变量以error-guided reversal、FPteacher KL一致性和weight-distance折中后再量化；不是普通SFT也不保证移除所有触发。保CodeSec与unparsed/utility并列：不parse可虚增安全读数；适应攻击后StarCoder/Phi恢复显著低于非适应，不叫免疫；GPTQ/AWQ只可能扰动映射，GGUF需重做error/块结构，不能普遍继承。当前v1正文七模型、abs六模型口径不强行统一；本次不采用模型数量或headline净开销。未核实现/未复现。

Ch72已写artifact独立验收与压缩/量化侧信道，但尚未见“量化操作自身触发潜伏权重后门”的具体路径；拟只补此变换资格与有限rounding防御/反侧，未写Books。

### Benign multilingual SFT — 2+2+2=6，标准完成，具体已有覆盖

实际读[精确v1](https://arxiv.org/html/2606.28843v1)§3–5、§7.2，必要train×eval及过拒反侧，不为安全词扩全附录。1000英语benign示范译8语、六个0.6B–4B instruction模型、LoRA一/三epoch×三seed；主要高plasticity α/r=8，另α/r=2有限消融。440 SORRY prompts译本经人复核，local输出NLLB回译后Mistralautorater；translation/judge非独立真值。Gemma部分local上升而英语较稳、Qwen部分compliance下降伴benign compliance下降，不能把拒绝增加一概叫更安全；Irish翻译17%不准反侧保留。TinyMMLU与safety不一致只证两读数不可互替，不证唯一hidden drift因果。

Ch29多语prompt辅助目标段明确分别验各语种安全/utility、Ch72数据批准与更新artifact行为不继承；新增局部验证不改变该长期命题，已有覆盖，不改书。硬件仅Nvidia GPUs，精确GPU/端到端训练费ND，未复现。

### Learned stochastic stopping — 2+1+2=5，标准完成，具体已有覆盖

实际读[精确v1](https://arxiv.org/html/2606.29983v1)§2–4核心及§5解释限制。训练每example只抽一个loop-depth，REINFORCE学stopping distribution，任务loss负值作reward、baseline与entropy；随机训练改变受监督轨迹，不只是线上预算。共享三层block、训练长度<20、OOD20–60四算法任务，主表oracle-over-iterations用gold选深度，明确不是可执行停止策略。Copy中learned halting方差更低却平均accuracy/frontier更差，toy gradient averaging需residual弱对齐假设，不保证最佳外推。Ch17“Parameter Depth与Execution Depth分离”及停止器训练两阶段已具体承载训练支持、gate不拥有正确性和固定受训loop回退；本次局部负结果作为验证，已有覆盖。未核代码/复现，未声称真实LLM省时。

## 机构追加准入与窄纠错（待root独核处置）

- [TabFM官方核心](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_GOOGLE_TABFM_20261106.html)，官方June30：2D无序表格不能直接当1D语言序列 → row/column交替attention后压成row embedding再ICL。拟2+2+2=6标准；限模型分支局部设计，synthetic SCM几百M数据集和51个TabArena人口，default与32ensemble分开；不把ensemble带feature/SVD/Platt/NNLS收益归single forward。原文仅机制/作者评价，未给完整训练/部署预算。拟仅报告或具体owner已有覆盖待比较，不造表格应用owner。
- [Sonnet5当前官方页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_SONNET_20261106.html)：原Jun30前N因Changelog Jun30具名纠错重开；只核BrowseComp评价协议身份（10M budget、compaction、programmatic tools），不重跑全system card。拟1+2+2=5、受影响纠错深入；评分不来自型号/榜单。当前页有Aug10价格更新，不倒写到Jun30；不采用headline分数。Ch66 Evaluation Identity已有完整harness/environment/budget责任，拟已有覆盖。
- [Fable当前官方页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_FABLE_20261106.html)：原前N因具体classifier/fallback/严重性提案重开。拟2+2+2=6，受影响安全域深入；具名block后转Opus4.8、新margin提高benign误报；四轴是capability gain/breadth、weaponization effort、discoverability的厂商提案，不是已达成行业共识。当前页Jul1访问恢复update与原Jun30正文分开，不借Jul2后续详情补当日。有限>99%为厂商对特定技巧口径，不授全攻击安全；无完整独立基线/样本与误报校准不采百分比保证。长期若补仅阈值/降级和severity分责，不新增产品手册；待owner比较。
- OpenAI Jun30 RSS四条：adoption是使用人口/政策数据；GeneBench-Pro与case是科学领域应用，暂缓；core-dump epidemiology原文core是Rockset的CPU/host与libunwind通用debugging，机构名/支撑检索链路不独自构成大模型机制增量，拟N，不评分。Seed2.0 modelcard完整题摘为用户任务与能力综合展示，未见决定准入的新机制或可比边界，拟N；MSQA目录实为Jul1，窗外，不移日。后两N请root分层校准。

## Books逐字窄提案（尚未保存到Books）

### Ch7：平均直觉后的token事件条件分解

Owner：`WORLDVIEW-SCALING-LAW`。文件`books/part-01-worldview/07-scaling-law.md`。上肩原段：

> 这些都是解释性直觉，不是从第一性原理推出固定 exponent 的证明。观察到 power law 与知道其普适原因，是不同层次的结论。

下肩原标题及首段：

> ## Loss 曲线不能直接推出具体能力
>
> Language modeling loss 是对 token 分布预测的平均度量。它对整体建模质量敏感，却不直接等价于代码执行、数学推理、工具使用、安全拒答或某项 benchmark accuracy。

拟在两肩之间仅加入：

前面的平均直觉还可做成一份可检验的条件分解：对同一验证人口的 contextualized token 追踪 loss，用 sigmoid 近似其主要下降事件，把中心记为学习位置 τ、导数记为局部 learning pulse。若这些 pulse 移到共同中心后形状近似共享，整体 loss 的下降率才可近似为学习位置分布与平均 pulse 的卷积；因此平滑的总曲线可以来自许多异步局部事件，而不要求每个 token 自身按 power law 改善。[受限 token-level 研究](https://arxiv.org/html/2606.29858v1#S3)在所测训练步数、数据与模型算力轴上支持这份近似，但它是对轨迹的拟合与重建，不证明所有自然数据同一微观因果或固定 exponent。

这份解释也新增测量成本：需要参考训练、多个 checkpoint 的逐 token 读数、拟合与数据重排；按学习位置重新加权样本后的局部 loss 改善，不能直接扣除这些前置费用而宣称端到端训练净加速。共同 pulse 假设、验证人口或新配方失配时，保留原局部 scaling sweep 与独立留出回归，不把某次重建成功当作能力或预算的普遍保证。<!-- source-family:SF-2026-ARXIV-2606-29858 -->

必要Source：v1§3 Eq1–6/§4–5不同recipe的frontier、§6参考290M/1B candidate tokens/目标步段重排；R3已独核域复用，不第三Methods。拟本人Review note只写上述范围、原2+2+3=7、未实现/复现及本日实际POST，不预签。

### Ch72：FP→quantized产物触发资格

Owner：`PLATFORM-SECURITY`。文件`books/part-06-ai-infrastructure/72-security.md`。上肩原段完整如下：

> [Benign fine-tuning 的作者实验](https://arxiv.org/html/2601.12460v1)只覆盖所测七个模型、270 QA 与受限生成/评价条件；knowledge/attitude 的线性 probe 是表示相关读出，不能证明拒绝机制的唯一内部因果，也不能把作者解释提升为必要充分条件。商业服务中有时需要两阶段更新且原因未明；50个 Alpaca 问题的局部效用评分更不能保证一般能力没有退化。因而更新仍需独立的安全与效用回归、必要的人审及发布回退，付出额外评价和版本管理成本；缺行为证据时保留原 artifact、限制更新或不发布，不能让训练数据的安全标签继承为部署许可。

下肩原段开头（完整段保持原样）：

> 任务checkpoint已经训练完成、又拿不到原task数据时，恢复安全行为也可先制备一份兼容的参数增量，而不对每个target重新做对齐：在同architecture、共同坐标且已对齐的surrogate上拟合切空间安全方向，再按task/base差额和低秩子空间重叠proxy缩放后合并。

拟在两肩之间仅加入：

部署变换本身也可能成为条件触发器：攻击者控制上游训练或权重，使 full-precision 模型在已测输入上表现良性，却让随后量化的离散 rounding 激活恶意行为。此时平台的 FP 审核与用户实际消费的低比特 artifact 是两个验收对象，不能让前者替后者签字。[QuantGuard 的受限分支](https://arxiv.org/html/2606.29239v1#S4)先以少量 calibration 数据优化可微 rounding 变量，用高误差位置的反向舍入目标扰动触发映射，同时由 FP teacher 的输出一致性和参数距离限制效用损伤；FP teacher 的良性与 calibration 支持仍是前提，不是任意可信来源证明或通用后门清除。

安全读数还须与可解析率和正常能力一起验收：大量无效代码能抬高表面安全分数，防御感知攻击仍会降低恢复幅度，GGUF 等不同块结构需重新定义误差而不能继承原格式结果。全部 calibration、teacher/优化、重新量化与独立攻防及效用回归均计费；量化配置、触发或正常能力未过关时，隔离待发布 artifact，保留可信原模型、已验证格式及外部输出/effect gate，必要时不发布，不由低位宽或一次未触发批准安全。<!-- source-family:SF-2026-ARXIV-2606-29239 -->

必要Source：v1§3.1攻击/防守权限，§4 Eq5–13/Alg2，§5.6–5.7+Table6 unparsed，§6 GGUF，A.1 adaptive/A.3 clean HE反退。本段不采用攻击实现或主结果百分比。拟本人Review note只写2+2+2=6、具体安全域深入和实际保存/POST事实。

## 已执行更新（2026-11-06恢复核盘）

首批两处Books已真实保存并由唯一reader root R6实际POST通过：Ch7 token pulse新增161–163、双侧147–175、本人注336；Ch72量化产物安全新增45–47、双侧39–55、本人注4251。上方“拟稿/尚未保存”是PRE时点记录，不代表当前未落实；不为登记POST再改Books。第一批其余三项具体NC已获R5，旧14项不重审。

## 当前可执行工作

首批reader准入校准；13机构Jun30目标片独立核原字段；收窄后主题漏项及必要日期/notice/Source；最终Report/独核闭环。普通待办未转H。

## 第二批机制主题收窄题摘校准（10项，R7准入通过）

均非把487逐项关闭；由模型读写/训练支持、优化几何、估计状态、dLLM执行与评价具体约束触发。root R7已实际核10份完整题摘、history/notice及原注册字段，合法Jun30联合界；正式评分沿各项既定5/5/5/6/6/5/6/6/6/6，不预定最终候选总数。

### 2606.28560 — 拟准入

Depth-Staggered Fibonacci Spacing for Sparse Attention: Static Schedules Beat Learned Dilation and Extrapolate Where Dense Attention Fails

原件：[exact-v1题摘/history/current notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.28560v1_20261106.html)。

完整摘要：We study sparse self-attention in which each query attends to a dense local window plus a set of Fibonacci-spaced offsets, with a per-layer scalar alpha that compresses or expands the spacing. Across 21 language models trained under one matched recipe (60M parameters, 512 hidden, 16 layers, 426M tokens), we compare four ways of setting alpha across depth: fixed, per-layer learned, a static linear stagger, and a coprime (anti-gridding) reassignment of that stagger, together with a reach-matched power-of-2 control. Three results stand out. First, a static per-layer stagger improves perplexity over both fixed and learned alpha, and the gain is base-agnostic: applying the same stagger to a power-of-2 base lifts it above fixed Fibonacci and to parity with learned Fibonacci attention. Second, learning per layer is inert: it does not beat the static schedule and costs roughly five times the inference latency. Third, and most consequential, all sparse variants extrapolate to four times their training length with little or no degradation, whereas a recipe-matched dense baseline collapses (perplexity rises by 201% at 4x length); we attribute this to fixed-offset attention only ever querying relative positions seen during training. We also report two honest negatives: at training length the best sparse model has about 26% higher perplexity than the dense baseline, and the staggering gain is uniform across context positions rather than concentrated at long range.

具体理由与拟评分：固定稀疏offset与学习dilation的质量/延迟取舍 → matched小模型中static-depth stagger胜learned且训练长处更差、外推更稳 → 重新考虑用online learnable dilation代静态布局；局部负结果可准入，owner MODEL-LONG-CONTEXT，拟2+1+2=5标准。

### 2606.28707 — 拟准入

BV-Blend: Uncertainty-Weighted Historical Baselines for Stable Critic-Free RL with Verifiable Rewards

原件：[exact-v1题摘/history/current notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.28707v1_20261106.html)。

完整摘要：Critic-free reinforcement learning with verifiable rewards (RLVR), exemplified by Group Relative Policy Optimization (GRPO), avoids training a value function (critic) and reduces memory and compute overhead relative to critic-based PPO pipelines for aligning large language models. However, GRPO-style advantage estimation depends on prompt-local (within-prompt-group) reward statistics and can be unstable. In particular, when all rollouts in a prompt group receive identical rewards, the within-group reward variance becomes zero, and group normalization yields zero advantages for that group, impeding learning in cold-start regimes with binary verifiers. We introduce BV-Blend, a critic-free framework that stabilizes advantage estimation by combining prompt-local on-policy statistics with semantic-cluster-conditioned historical moments. BV-Blend maintains EMA-tracked reward moments for each cluster, derives a confidence weight from a standard error of the mean (SEM) proxy, and uses this weight to blend historical and prompt-local baseline and variance statistics into a standardized advantage for PPO-style clipped updates. Experiments on verifiable reasoning benchmarks show that BV-Blend improves training stability and performance, and remains robust in regimes where group-normalized methods may stall.

具体理由与拟评分：GRPO零组方差没有组内advantage → cluster-conditioned EMA历史矩与SEM proxy混合当前baseline/variance → 需要管理历史统计漂移及组零信号的替代估计；owner TRAIN-GRPO，拟2+1+2=5标准。

### 2606.28932 — 拟准入

DLR: Zero-Inference-Cost Latent Residuals for Low-Rank Pre-Training

原件：[exact-v1题摘/history/current notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.28932v1_20261106.html)。

完整摘要：Large language models have driven recent progress in language and multimodal AI, yet pre-training them at scale is prohibitively expensive. Low-rank pre-training, which factorizes each weight matrix into a rank-r product to reduce both parameters and FLOPs, is a promising response but typically lags full-rank training in quality. We propose Duplicated Latent Residual (DLR), a training-only, parameter-free, foldable plug-in for low-rank pre-training. DLR augments the standard low-rank output Bz with a fixed structured residual alpha/sqrt(K) * Expand_K(z) that replicates each latent coordinate K = ceil(d_out/r) times across the output. With alpha fixed, DLR adds zero learnable parameters per layer; after training, it is absorbed into the up-projection in closed form, B* = B + alpha/sqrt(K) R^T, so deployment parameter count, FLOPs and memory match the underlying low-rank backbone exactly. Across LLaMA models from 60M to 7B parameters, DLR strengthens low-rank pre-training on C4 validation perplexity in most settings, with the clearest gains at 130M and above; folded checkpoints transfer cleanly to supervised fine-tuning on standard benchmarks.

具体理由与拟评分：low-rank预训练质量缺口 → 固定latent复制残差参与训练再闭式折回B → 比较训练parameterization与部署rank/计算分开，owner TRAIN-PRETRAINING，拟2+1+2=5标准。

### 2606.28962 — 拟准入

FlipGuard: Defending Large Language Models Against Quantization-Conditioned Backdoor Attacks

原件：[exact-v1题摘/history/current notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.28962v1_20261106.html)。

完整摘要：Model quantization is essential for the efficient deployment of Large Language Models (LLMs), but introduces a critical vulnerability: Quantization-Conditioned Backdoor (QCB) attacks. In these attacks, malicious behaviors remain dormant in full-precision models and activate only after specific quantization distortions, bypassing standard security audits. To mitigate this, we introduce FlipGuard, a proactive defense framework that selectively perturbs model weights prior to quantization. By breaking the adversary's precise alignment between weight patterns and quantization boundaries, FlipGuard suppresses backdoor activation without requiring access to training data or trigger samples. We further propose the Defense Effectiveness Ratio (DER), a unified metric to jointly evaluate security gains, utility preservation, and computational cost. Extensive experiments across seven LLMs (including StarCoder and LLaMA-family models) and three quantization schemes (INT8, FP4, NF4) demonstrate that FlipGuard effectively neutralizes QCBs across three scenarios, i.e., vulnerable code generation, content injection, and over-refusal, achieving high security with negligible performance degradation.

具体理由与拟评分：量化触发潜伏后门 → 量化前选择性扰动权重并以DER组合安全/效用/计算 → 与29239 QuantGuard同作者/相同QCB家族问题，但ID不同，尚不能凭相似题摘删为重复，需正文/关系窄核。owner PLATFORM-SECURITY，先2+2+2=6；具体安全域深入，DER不自动有规范权。

### 2606.29066 — 拟准入

Masked Diffusion Decoding as $x$-Prediction Flow

原件：[exact-v1题摘/history/current notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29066v1_20261106.html)。

完整摘要：Masked diffusion language models (MDLMs) generate text by iteratively unmasking tokens, but their standard decoder reduces each step to a binary action: a position is either committed to a single token or left fully masked, with no representation of partial belief in between. This all-or-nothing regime discards rich predictive information and forces premature, irrevocable commitments, leading to poor performance under a limited decoding budget. In this paper, we reinterpret mask prediction as clean-state prediction ($x$-prediction) and show that it can be used to induce a continuous flow in input embedding space. Building on this view, we propose a continuous decoding framework for MDLMs where tokens can accumulate partial progress at each diffusion step and remain revisable. To match the uneven contextual constraints across positions in language, we replace the globally synchronous schedule in image diffusion with a confidence-based asynchronous update in which the diffusion progress is token-wise accumulated. Additionally, we introduce a lightweight policy network and formulate its training as a reinforcement learning problem. Applied to pretrained LLaDA, our continuous decoder reaches 97% of its performance on the HumanEval dataset with 25% of decoding budget.

具体理由与拟评分：binary mask/commit丢失partialbelief → embedding空间连续可修订状态与逐token异步progress及RL policy → dLLM采样不必每步离散commit；owner MULTIMODAL-GENERATIVE-PARADIGMS，拟2+2+2=6标准。只取v1 HumanEval97%/25%预算，不用后v2的83–97%/<15%混入。

### 2606.29158 — 拟准入

On the Nonlinearity of Learning Rate Scaling for LLM Training

原件：[exact-v1题摘/history/current notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29158v1_20261106.html)。

完整摘要：Learning-rate transfer can reduce the cost of training large language models: instead of sweeping learning rates at target scale, practitioners extrapolate from smaller runs. Existing approaches often assume that the optimal learning rate follows a log-linear scaling law in data scale and model size. We carefully examine and evaluate this scaling law. In our empirical study of GPT-2--style models from 22M to 707M parameters trained on 5B to 100B tokens, the optimal learning rate develops upward curvature at larger scales, leading to inaccurate extrapolation. We find that this curvature largely disappears when learning rates are replaced by effective learning rate (the step size in normalized weight space), and when data $D$ extrapolation is used instead of model size $N$ extrapolation. Next, we explain nonlinearity in scaling: weight-norm converges to equilibrium slower when optimal learning is small, requiring a larger step size to reduce the transient phase. Experiments with AdamH, which directly controls the effective learning rate, further support this explanation.

具体理由与拟评分：LR loglinear跨scale外推失真 → normalized-weight-space effective LR与D轴减曲率，AdamH控制作检验 → LR transfer须分离norm transient/尺度轴；owner TRAIN-PRETRAINING，拟2+1+2=5标准。

### 2606.29176 — 拟准入

Dead-Direction Conditioners: Gauge-Equivariant Preconditioning for Deep Networks

原件：[exact-v1题摘/history/current notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29176v1_20261106.html)。

完整摘要：A deep network's loss is invariant to continuous symmetries of its parameters: the logit shift, the ReLU rescaling, the LayerNorm scale, the per-head attention rotation. Adam's per-coordinate preconditioner drifts along each symmetry orbit, which pulls the trajectory off the symmetry quotient where the optimization lives and blurs the singular-learning rate the quotient makes readable. We build DDC, a Dead-Direction Conditioner that lifts a base optimizer into a $G$-equivariant one: it conditions the optimizer's state in the orbit decomposition of a $G$-invariant metric, so the trajectory stays a preconditioned gradient flow on the quotient $\bar\Theta = \Theta/G$. The construction carries four architectural gauges (cross-entropy shift, ReLU and SwiGLU rescaling, LayerNorm and RMSNorm scale, and a per-head $O(d_{\rm head})$ attention rotation matched to RoPE), proves exactly equivariant on an Adam base, and composes with a Muon base through a gauge-equivariant orthogonaliser. Respecting the symmetry changes both the minimum the optimizer reaches and what it leaves measurable there. On a language model trained past the point of fit, DDCAdam resists the over-training collapse AdamW falls into, holding a validation-train loss gap of 0.67 against 5.88, and reads the dead-direction rate in 32 of 65 layer-by-observable cells where AdamW reads it in 7. A vision transformer trained from scratch reaches lower validation loss (1.71 against 2.12) while compressing spare feed-forward capacity a matched AdamW leaves intact. On a Muon base, where the rotation gauge composes exactly, DDCMuon groks ten of eleven seeds at depth 24 that a plain Muon never reaches. Built into the optimizer, a network's gauge symmetry sharpens the minimum it finds and turns that minimum's geometry into something the trajectory can measure.

具体理由与拟评分：optimizer坐标步长沿参数对称轨道漂移 → 在G-invariant metric的orbit decomposition调节optimizer state → 对称性不是函数相同即优化等价，owner TRAIN-PRETRAINING，拟2+2+2=6标准并核equivariance前提；不因理论词自动7。

### 2606.29215 — 拟准入

Multi-Block Diffusion Language Models

原件：[exact-v1题摘/history/current notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29215v1_20261106.html)。

完整摘要：Block Diffusion Language Models (BD-LMs) improve diffusion-based text generation with KV caching and flexible-length generation. A natural next step is to extend them from Single-Block Diffusion (SingleBD) to Multi-Block Diffusion (MultiBD), where a \textit{running-set} of consecutive blocks is decoded concurrently for inter-block parallelism. However, existing BD-LMs are mostly trained under teacher forcing, where the model observes only one noisy block conditioned on a clean prefix. While the recent diffusion forcing strategy introduces visibility among multiple noisy blocks, its training states still differ from MultiBD inference, where decoding operates on a bounded \textit{running-set} with heterogeneous slot-wise noise patterns. To bridge this gap, we propose \textit{Multi-Block Diffusion Language Models} (MBD-LMs), obtained by post-training BD-LMs with \textit{Multi-block Teacher Forcing} (MultiTF). MultiTF integrates teacher forcing and diffusion forcing by training on bounded \textit{noise-groups} conditioned on clean prefixes, with randomized \textit{noise-schedulers} that better match MultiBD inference states. To make MultiBD practically executable, we further introduce an optimized decoding algorithm based on the \textit{Block Buffer} mechanism that preserves prefix-cache reuse, keeps input shapes static, and translates increased decoding parallelism into wall-clock acceleration. Empirically, MBD-LLaDA2-Mini increases average Tokens Per Forward pass (TPF) from 3.47 to \textbf{6.19} and improves average accuracy from 79.95\% to \textbf{81.03\%}; when combined with DMax, MBD-LLaDA2-Mini-DMax reaches an average TPF of \textbf{9.34} with only a 1.02\% accuracy drop on math and code benchmarks.

具体理由与拟评分：single-noisyblock训练不覆盖并行running-set → MultiTF bounded noisegroup/随机scheduler+static BlockBuffer保prefixreuse → 训练支持/缓存/执行形状需共同匹配；owner MULTIMODAL-GENERATIVE-PARADIGMS，拟2+2+2=6标准；v2提交Jun30不等v2已公开，仅核v1及有无具体修订信号。

### 2606.29228 — 拟准入

Understanding Evaluation Illusion in Diffusion Large Language Models

原件：[exact-v1题摘/history/current notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29228v1_20261106.html)。

完整摘要：Despite the capability of parallel decoding, diffusion large language models (dLLMs) require many denoising steps to maintain generation quality, motivating recent research on efficient decoding strategies. However, existing studies have reported inconsistent evaluation results even under seemingly identical evaluation settings, risking biased conclusions about dLLM decoding methods. To understand this evaluation concern, we conduct a rigorous evaluation of current decoding methods for dLLMs across diverse evaluation settings. Surprisingly, our analysis reveals that the ranking of decoding methods is highly sensitive to the choice of prompt templates. Single-template evaluation can lead to an illusion that decoding methods improve inference efficiency without performance degradation. Through comprehensive experiments, we find that current parallel decoding methods consistently underperform the single-token decoding baseline, failing to overcome the speed-quality trade-off. We further identify this evaluation inconsistency as the high sensitivity of parallel decoding methods to minor variations in prompt templates. Our experiments show that an effective prompt template can achieve strong evaluation results even with fewer denoising steps, markedly outperforming the marginal gain from increasing denoising steps. Beyond prompt templates, our experiments indicate that overlooked evaluation settings can also notably affect the assessment of decoding methods. Based on these findings, we propose practical guidelines for the reliable evaluation of decoding methods in dLLMs.

具体理由与拟评分：同template评价可虚假形成无损加速排序 → template/评价设置改变dLLM decode ranking → 必须跨template验quality-speed而非固定一prompt优化；owner PLATFORM-EVALUATION-SYSTEM，拟2+2+2=6标准，具体反证仅受影响加深，当前Jul1 v2不倒写。

### 2606.29275 — 拟准入

Adaptive Block Diffusion: Resolving Training-Inference Mismatch in Diffusion Language Models

原件：[exact-v1题摘/history/current notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29275v1_20261106.html)。

完整摘要：Diffusion Language Models (DLMs) are typically trained under fixed context structures, restricting denoising to predetermined token subsets. This creates a mismatch between training and inference, where models must operate over arbitrary configurations, leading to degradation off the training grid. We propose Adaptive Block Diffusion (ABD), which resolves this mismatch by optimizing denoising risk over a distribution of prefix-window configurations. By treating the configuration as a stochastic variable, ABD trains a single model over the full configuration space without architectural changes. We show that generalization across decoding strategies is governed by the support of the training distribution, and that ABD guarantees denoising optimality for any inference policy whose configurations are covered during training. Empirically, ABD exhibits structural invariance across decoding scales, avoiding off-grid collapse and recovering a monotonic relationship between block size and perplexity, while matching or outperforming fixed-block specialists at their target scales.

具体理由与拟评分：固定prefix/window训练对off-grid推理不覆盖 → 对配置分布的denoisingrisk训练并按support界定合法policy → decoder通用性不能由单blockscale推全配置；owner MULTIMODAL-GENERATIVE-PARADIGMS，拟2+2+2=6标准，理论“保证”须查support/optimization前提。


### 机构贡献前排除补足

## BV-Blend具体Books差额提案（尚未获得写位，不写真书）

Owner `TRAIN-GRPO`，Ch33当前272行difficulty-proxy共享std段之后、274行多reward CDF/EMA covariance段之前。旧段保同题中心/跨题尺度，后段处理多reward相关；缺口不是泛指“历史”，而是另一population的历史reward一/二矩同时进入baseline与variance，且读取前状态和first-seen fallback决定是否真有新增信号。

拟两段：

“同题组全同分时，也可以借语义簇的历史reward矩提出另一份中心与尺度，而不是只放大当前零advantage。先冻结encoder与codebook，将prompt映到固定簇，读取更新前的EMA均值、二阶矩和有效mass，以SEM proxy控制它们与本题on-policy统计的混合；形成并停止advantage梯度后，再写入本批历史。这个历史人口不是本题当前正确率，更不是critic或真值：first-seen簇退回纯本题统计，较好的数值分母也不保证分子非零或无偏。<!-- source-family:SF-2026-ARXIV-2606-28707 -->”

“因此encoder/codebook、reward/verifier与policy版本、历史时钟和先读后写次序须共同保存。固定权重混合可能反而更差，SEM只度量该统计proxy，不认证语义同质、校准不确定性或全任务稳定；受限数学训练仍有分任务反退。离线编码/聚类、历史驻留与同步、全部rollout/训练和独立新旧题回归都付费，较长回答亦须结算。簇支持、历史漂移或真实质量不合时，减弱/重置历史、保留本题baseline与fresh on-policy组，不由更多非零advantage批准更可靠答案或净降本。”

必要原件域是28707 v1§3–4、Eq mixture/preupdate流程、first-seen、Table主结果与naive w=.5反侧；本人已读，无需全附件。原上下肩已实际读本文件源笔记及Ch33:264–276连续正文；拟本人源注标5分标准/具体缺口必要域深入、未复现。待sole reader PRE后才实际保存及POST。

## 29275保证隔离（中心具体反例窄深入，原6分不变）

实际读v1§3–6及A.1/A.2。Theorem1对任意条件分布假设类声称平均risk全局最优推出π-a.e逐配置最优；A.1将E infθR+ε下界直接称与全局最优矛盾，未证明E inf可达。作者未声明同时可实现或逐配置独立的模型类。

本次独立数学反例（不是作者实验）：两个配置的目标分别Bern(.1)/Bern(.9)，H要求共用一个Bern(θ)，π各半，则平均KL唯一最优θ=.5，各自最优却在.1/.9。换配置权重后最优也随之改变，故support包含本身不足支持Theorem2。需要同时可实现/可分模型类等修正才能重开该保证；不把经验ABD训练机制也删掉。已交root独核。

Kimi Code 0.20.3 Jun30：Glob改用ripgrep、默认gitignore、仅文件/brace支持及部分结果警告，是搜索工具的版本接线；partial不是全工作区否定证据。malformed tool-argument启用schema fallback不等于工具执行成功。两项不新增既有typed failure/effect边界以外机制，具体N，不人为设低分候选，root已核。

TabFM官方Blog：交替row/column明确借TabPFN，row-compression ICL明确借TabICL；default与32-way ensemble、SVD/Platt/NNLS配置分开。51数据集排名/发行本身不足准入，正文未明确新增机制差异或可比成立边界，最小core核后贡献前N（不是要求所有实验证明普遍因果）。root已校准。

## 第三批窄主题完整题摘与准入校准包（16项；三项待最小core决定准入）
 
## 第二批余五项必要Source与当前Books判断

29066（2+2+2=6标准）：[v1正文](https://arxiv.org/html/2606.29066v1)§3–5、Table2/Limitations。mask anchor与argmax token embedding线性混合，不是full-soft posterior；velocity=(Xpred−Xin)/(1−t)，token-wise progress，低confidence-progress re-edit，另每步强制一个高confidence token commit。两层MLP step policy经GRPO训练；预先x-pred alignment在自产clean/unmasked states，不是遍历全部中间flow states。LLaDA8B full-block与LLaDA2 native32区分；RL仅164 base-solvable MBPP、6k steps，HumanEval的97%/25% NFE不授跨任务或墙钟净速。去alignment、reedit、hardcommit均有反退；embedding线性混合在MDLM可解释区域是作者明确未证明假设。对齐/筛题/RL与全部token更新均计费。NC拟MULTIMODAL-GENERATIVE-PARADIGMS：Ch24:1743新Masked Language Flow已分连续状态/commit并限额外适配与error promotion；1787 CADD已分hard/soft embedding/条件支持与完整采样费。逐token异步progress是本报告替代，不为新增算法名称复写已承载的状态/commit链。

29176（2+2+2=6标准）：[完整v1压缩原件](SUP_BODY_2606.29176v1_20261106.html.gz.b64)，§3.1–3.3/§5.1/5.5/5.8–5.10/6相关域。要求光滑free/proper G action与G-invariant metric，vertical/horizontal拆optimizer state并重投影；RoPE只许commuting SO(2) torus，不是任意O(dhead)，GQA共享也改变group。精确per-head方案与部署body_frame_topk的leading-order equivariance分开，后者有eigenbasis/sign ambiguity与crossing条件。Muon polar可rotation equivariant，不把Adam per-step metric条件定理搬给Muon。small depth12/RMSNorm/SwiGLU/GQA/RoPE，固定FineWebedu10M slice反复过训、3 seeds；ViT更低loss但accuracy近同，grokking速度部分来自捆绑weightdecay。SVD、orbit投影/Gram重算付费，不读遍69页证明/无关附件。NC TRAIN-PRETRAINING Ch28:790–825已明确同函数不同optimizer轨迹、coordinatewise历史scale破坏basis等变以及非泛化充分条件；这些具体gauge是验证，不为论文名新增段。

29215（2+2+2=6标准）：[完整v1压缩原件](SUP_BODY_2606.29215v1_20261106.html.gz.b64)，§3.1–3.3/§4.1–4.5/Table1–3/AppendixD必要超参。MultiTF训练bounded running-set异质noise groups+clean prefix，随机layout与chain-uniform scheduler；不能仅以单noisyblock teacher forcing或monotonic D2F替代。physical固定BlockBuffer含dummy/active/to-cache/in-cache，连续prefix frontier才转不可变KV，Nbuf受Gmax训练范围限制；dummy与completed resident仍forward，不是动态删算。nativeD2F full-prefix cache不相容，需blockcausal改训练/依赖图。2×H100 TP2/single-sample，LLaDA2Mini TPF3.47→6.19但step7.07→8.78ms，TPS517.16→745.92；不能把1.78×TPF叫同倍率墙钟。DMax平均质量有1.02pp下降，SDARb4也略低native；完整posttrain15k/6.5k等steps、buffer驻留与搜索都计费。MaxLen/New4096及1024NFE固定，精度未披不补造。Books尚待：Ch24:2612混block-width训练与2619blockcausal cache没有明确同时异质active-block窗口/物理dummy与logicalcommit分责，可能真窄gap，先给reader差额/稿，不直接写。

29228（2+2+2=6，评价反证域深入）：[v1正文](https://arxiv.org/html/2606.29228v1)§3–5、C.2实际配置。LLaDA8B/1.5，8 prompts、topk2/4及threshold.9/.8对单token；单字/字符改变可逆rank，增加steps、fewshot、generationlength和硬件/精度均有交互。只支持所测有限prompt/decoder，不采“所有parallel始终更差”。主gen128/block32/batch1，MathVerify/HFEvaluate；原文同时写singlemachine/singleGPU与8L40，保该配置披露歧义，不擅统一多卡协议。跨L40/Pro6000/A100/4090与FP32只是有限数值反证，非全硬件确定性保证。NC PLATFORM-EVALUATION-SYSTEM：Ch66:988–1027实际harness/promptadapter/scorer/budget身份、保义干预与重复噪声、model×harness交叉面板及authority边界已承担多模板排序敏感的长期解释；本报告保dLLM局部反例，不为新bench命名写书。

29275（2+2+2=6，受影响理论域深入完成）：[v1正文](https://arxiv.org/html/2606.29275v1)§3–6/A.1–A.2。采prefix/window配置分布π，250k MDLM预训+750k ABD继续训，π按2^-k偏小block，uniform有不同offgrid取舍；有限LM1B/OWT的跨blockPPL非全部单调，OWT原生B16及2K GenPPL有负面。GPT2large judge300 samples、1024/2048不是实际latency；65B/524B tokens完整训练付费。上方反例与root R8实际独核否定Theorem1/2仅凭support的普遍保证；只隔离保证、不降分/删材料/抹经验。Books拟暂缓该中心保证，重开须明确同时可实现/可分假设与有效证明；经验训练支持设计已由Ch24:2612混宽度/训练域承载，当前不写新保证。

正式NC补足：28560对应Ch22:351–353静态relay与真实执行/质量边界；28932对应Ch28:774–813训练parameterization/部署fold与等函数非等轨迹，B.2不能唯一识别active-path因果（fixedC不decay而折入B*后decay已不同）；29158对应Ch28:1332–1338已存在同SF受限LR外推正文。均非“有主题就NC”，不重复重读他日Methods。

机构两项候选必要域：Sonnet Jun30 Changelog纠正非标准BrowseComp→10M预算/compaction/programmatictools标准协议，1+2+2=5、仅纠错域深入，NC Ch66:988–1023具体eval identity/预算；不重整systemcard。Fable Jun30 redeploy，2+2+2=6、安全域深入：classifier阻此具名technique后fallback Opus4.8，false-positive margin及4轴severity仍是厂商proposal，非行业共识或所有攻击保证。当前页Jul1访问恢复update明确区分，不用Jul2后续倒填。仅报告具名版本/未验证severity提案；Ch72:1150–1166现有model sensor非authority、policy版本/rollback及benign/攻击回归边界继续有效，不为4轴名称造长期缺口。

Seed2明确贡献前N：官方目录ID2017/ArticleID1789045117354，完整AB在raw offset84526，PublishDate1782820800000为BJT Jun30 20:00，arxiv链接2607.00248；完整题摘仅能力诉求、评价选取概括与案例，未具体化机制/替代条件/评价盲点，非因card标签排。root已独核这一个N，不追247或PDF。

## 第三批准入内容

## 第三批实际owner比较与单段PRE提案

29350 ST-Merge：NC，实际Ch23:1976–1993/2024已区分early/late merge实际费用、空间覆盖及merged geometry并非完整原几何；π0.5不启RoPE/temporal的反侧只在Report保留。29425 Mixture-of-Debaters：NC，实际Ch30:75–107已有条件低秩因子与角色标签不授语义解耦；双router配对与causal cache为本方法局部操作点，不为名称新增正文。

29360 SAFE-DiT：拟NC，实际Ch14:100–131明确padding/causal mask不同责任及A=softmax(S+M)V；有限实数row-constant可消去正是该公式的直接行平移等价，不增加新的注意力机制。采用域仍必须保text padding/非均匀bias；近似SRSU不能继承这一代数资格。报告保provenance dispatch与BF16/强dense基线，不将通用rowshift另作新定理或为paper名添段。

29526 MIPI/MIPU：拟仅报告。实际Ch33:3344–3364已把trainer/inference ratio的资格与PPO更新clipping、controller版本和实际部署行为分开；本材料额外的同步候选validation代理/共同rollback是具体可报告替代，但length-normalized gap不授真return单调，random rollback亦未匹配accepted updates，不把该代理上升为本项目推荐的通用acceptance recipe。此处不是因有限实验排准入；保完整候选、6分、方法/反侧/费用，仅不将“monotonic”主张写Books。

29758 PS-PPO：实际Ch33 belief截断段与下一DRE段之间（当前303后/307前）存在具体差额：现有截断依赖信号选择训练人口，没有说明“完整轨迹已付费，再随机省后缀backprop”可在何种严格条件保固定loss估计。拟单段如下，待sole reader PRE及窄位授权，不先写真书：

“轨迹已经完整生成并取得terminal reward后，也可以只随机保留前缀参加本轮梯度计算，而不把短前缀当成另一条已完成答案。令ξ_t为位置t实际被保留的正inclusion probability，先冻结它，再将保留位置的原loss乘1/ξ_t、沿用完整更新的归一化；[PS-PPO的受限分支](https://arxiv.org/html/2606.29758v1#S3)由此只在给定这批完整轨迹时，保持对cutoff随机性的原loss/梯度期望。这不修复原PPO/GRPO的代理偏差，也不保证后续Adam轨迹相同；ξ只是截断分布的包含率，不是答案正确概率。输出head norm、mean-field与reward uncertainty只提出预算，近似协方差或小ξ仍可增方差，不能由少backprop token批准最优采样。完整rollout/reward、概率拟合、抽样和独立质量回归都计费，所报update-stage节省不含已付生成；实际裁掉forward后缀还须与仅mask loss分开。支持、归一化、质量或净预算失配时，保完整update或已验长度预算，不用局部无偏替端到端RL净提速签字。<!-- source-family:SF-2026-ARXIV-2606-29758 -->”

源注拟为：“`SF-2026-ARXIV-2606-29758` — Daily2026-07-01补Jun30；exact-v1 §3/4.1–4.2/T1–5/B/I必要，2+2+2=6；仅完整rollout条件下正inclusion/stop-gradient/原归一的随机前缀loss估计，不授原PG无偏、Adam等轨迹或端到端净速。保小ξ/小batch反侧、概率与全部rollout费用；未核代码/复现。”

### 第三批余项具体Books处置

29844 MATCH：NC，实际Ch45:264–272，尤其FrameBlend段，已说明保raw、query时选择重prefill只构造近似KV、时延与全费/质量分账；MATCH的层内chunk复用是当前报告的不同实现点，不改此契约。29961 DuoMem：NC，Ch77:150–155/263–270已有受者能力资格与teacher hindsight/参数蒸馏/外部memory两环分责，当前负面支持按consumer验收，而非外推端侧能力。

30077 GAIA：拟NC，实际Ch27:1610–1626已有checkpoint耦合的在线selector、proxy与真实heldout资格、trainer最终commit及冻结mixture fallback；finite GP/Hedge策略池不增加已验证的通用效用函数，理论proxy regret与真实训练收益区别按本报告保留。30217 PRP：NC，实际Ch62:180–195已有difficulty随model pool/真实quality-cost变化，双能力估计不使rating成为正确oracle；root已独核具体正文/必要原件及表文不一致。

30332 UniGP：拟NC，实际Ch24:134–145已有gradient consumer/冻结不等完整条件功能不变或免费forward、生成感知各自质量验收；copied branch/任务λ接线及有限几何proxy是报告中的操作点。30460 HSAP：拟NC，实际Ch36:772–790，docmask/prefix metadata可以改变物理KV通信但不能改逻辑mask/梯度；任务ready、partial合并与全局完成仍独立，hierarchy/JIT不能免拓扑与通信依赖核验。保packed segment/sequence ID与send/recv同stage必要域，不签已测数值等价或deadlock。

30175 CORTEX：拟仅报告，实际Ch27:385–391已有scorer/留存门与条件历史人口分责。这里OAR是对同源teacher标签的特定拟合，ontology chain的proposal patience与事后hit×confidence是该发行pipeline接线；当前heldout一致率与混入更多数据的CPT不把teacher标签提升为真实质量、也不把终止变ontology完备。不为这份未独立验证量尺/具体web语料版本添加通用质量准则，但保5分候选、机制与反侧。

30425 sparseaggregation：拟仅报告，实际Ch36:74–92和稀疏/误差反馈交接已有通信状态/归约与真实训练契约；本次新增是单轮非负离散alphabet的特定率失真界与sketch构造，不是浮点训练AllReduce界。报告保有限alphabet/d≫nk/一次l1与privacy未研究，不把未拟采用的全精确converse/常数写成LLM运行建议，未为它扩40页证明。

30639 WorldEvolver：拟NC，实际Ch25:316–322已有rule/program proposal受历史transition核验、不授真实规则；2048–2053已有实际执行/后观察提交，预测真实性、policy影响与克制三分。当前实际action重查与有证据rules是这条契约的文本环境实例，保跨trial/task记忆与概率未校准反侧，不为方法名再写相同权威边界。

### SA-VLA与GCE的实际接口差额（原PRE拟稿，实际执行另记）

30113：实际Ch26:706–738已有离散瓶颈、RoboCode state选组合及codec可学性，但未明确把当前state放进codec的归一/还原映射，改变“一码对应什么动作”的契约。只拟在RoboCode段后/EnergyFlow前加一段，不重讲VLA：

“离散码也可只编码相对当前state的动作，而不承担一份全局固定的动作幅度：先由state产生各维scale w，把a/w交给VQ，再由同一state的w还原decoder输出；固定code因而可对应随state变化的动作族。[SA-VLA的受限分支](https://arxiv.org/html/2606.30113v1#S3)改变的是codec的条件接口，不是消除量化瓶颈，也不表示所有普通codec的decoder都不读state。训练/部署必须绑定同一state身份、时间、单位、scale与码本，近零w的除法和支持外状态不能靠sigmoid名称补出稳定保证。现有对照只支持有限任务中的表示选择：同组件state消融比跨codec总分更能限定增量，真机小样本与AR/parallel分别训练不授只切mask的等效性。Tokenizer与policy训练、state同步和真实执行回归均计费；状态、scale或闭环质量失配时，保固定codec/连续head、短chunk重观测和独立controller，不由更低重构误差批准真机安全或实时性。<!-- source-family:SF-2026-ARXIV-2606-30113 -->”

源注拟为：“`SF-2026-ARXIV-2606-30113` — Daily2026-07-01补Jun30；exact-v1 §3–4/6/A必要，2+2+2=6，仅state-conditioned codec的归一/还原接口。MethodA decoder亦读state；近零scale稳定未闭，保state消融/有限真机/AR与parallel独立训练及全费，未核代码/复现。”

29814：实际Ch24:1936–1972已分objective/commit、uniform与邻域corruption；仍缺“改变输入腐化支持”与“保hard目标、同时训练target-cluster概率质量”两条可独立选择的接口。只拟在语义邻域corruption段及其SF注之后、原生binary段前加一段：

“码本邻域也可作用于训练目标，而不只限制输入怎样被腐化：保留真实code的hard cross-entropy，再对几种粒度的聚类分别提高包含该code的cluster总概率。[受限离散图像训练](https://arxiv.org/html/2606.29814v1#S3)因此不是给每个邻码预设固定soft label；模型可在cluster内部重新分配质量，单个cluster项对邻码的正向作用亦不保证与hard项、多层cluster合成后的每个邻码净梯度都为正。Embedding/k-means邻近只是码本几何，不认证语义等价或真实图像保真。相同architecture/tokenizer/schedule下的目标对照支持这份局部选择，不把跨容量/数据的生成排名归于一种loss；偏好、文字对齐改善仍可能伴FID反退。码本/聚类、完整训练、loss算子及最终生成回归都计费，局部fused loss速度不等整步或端到端省费；支持、质量或净预算失配时，保原hard目标与已验corruption/sampler，不让cluster质量替精确code或全部生成指标签字。<!-- source-family:SF-2026-ARXIV-2606-29814 -->”

源注拟为：“`SF-2026-ARXIV-2606-29814` — Daily2026-07-01补Jun30；exact-v1 §3–4/T3–4/C/D必要，2+2+2=6，仅hard CE叠加多粒度target-cluster mass CE，与输入邻域corruption分开。保合成后梯度符号/非语义几何、同配方目标对照和FID反侧、operator与完整训练分母；未核代码/复现。”

## 第三批必要Source第一流（四项；未核实现/未复现）

## 第三批余项必要Source（实际原件/必要域已读，Books比较另列）

PRP表文不一致补注：以下MathVerse DRL55.44低于random56.13按原Table1；§5.2叙述却称MathVista是例外，不替作者统一为同一披露。

30217 PRP，2+2+2=6标准：[v1压缩原件](SUP_BODY_2606.30217v1_20261106.html.gz.b64)，§3–5/Tables1–2。draft先输出短ratingprefix再思考/路由，target rating由训练前每题16次target样本correctness监督，group4/15k数据、3epochs/batch140；DRL/JRL基座及Qwen3/7B配Ovis9B/Skywork38B不同。draft/target双估计的边际可解性而非单difficulty是核心，DRL在MathVerse aggregate反弱random；JRL速度点的MathVerse仍低target质量，榜表逐点留存。不把rating相关当校准概率；dynamic score substitution替换样本rating改变训练人口，IPR打印d>5与0–1定义未齐，不采完整无偏/可执行配方。数学routing曲线按target分配比例事后排序，validation30/70控制与在线batch百分位规则分开；无硬件/precision披露不外推生产SLO。target预采、双份rating训练/前缀、阈值校准/等待与完整质量回归均计费。

30332 UniGP，2+2+2=6标准：[v1压缩原件](SUP_BODY_2606.30332v1_20261106.html.gz.b64)，§3–5/Tables5–7。冻结SD3medium原backbone，仅复制imagebranch为trainable DUGP，control blocks zero-linear注入、perception后段旁路该注入，按generation/perception数据来源将λg/λp设0/1。原权重不更新≠完整conditional函数/所有generativeprior严格保持；单forward随条件token增加仍增attention，不能采非线性成本消失。16A800/batch64/40ksteps，synthetic39k+20k perception、1M generation，depth reannotation GeoWizard同时用于GD/GN pseudo-reference，不独立真几何；Table5/6保T2I CLIP等局部反退、无gen/perception及分配负面，sameSD3替代设计仍未全隔离额外容量/目标/数据。2B→3B，V100FP16/20steps5.07→9.54s是实际额外代价，非省模型名即净省。全制备/训练/几何标签和最终质量回归计费，不授physicalworld或通用无遗忘。

30460 HSAP，2+2+2=6，packed-mask正确性域深入：[v1压缩原件](SUP_BODY_2606.30460v1_20261106.html.gz.b64)，§2.1/3.1–3.4/4/6。cu_len单GPU避免packing不同segment互读，分布式按sequence topology/worldsize/每rank长度将mask子块分任务，regional负载再解global冲突；JIT排send/recv、copy、compute，成对同stage与NCCL group无冲突是依赖，不由各rank局部完成证明全局合法。IntraSP alltoall放NVLink、InterSP P2P跨IB，固定global buffer只在N/Pinter固定下限制驻留。8DGX×8A10040G及单8A10080G，attention16heads/128dim、1000fwd/bwd maxrank；GPT30B等bestmicrobatch/SP自行选择与端到端packing/batching成本分账。FineWeb16k部分点packing更快；未完成全pretrain，表述指数增长不当复杂度定理。本次仅论文静态机制/作者性能，未测数值等价、实际NCCL deadlock或代码实现，编译/通信/回归均付费。

30425 lossy sparseaggregation，2+2+2=6标准：[v1压缩原件](SUP_BODY_2606.30425v1_20261106.html.gz.b64)，II/IV/V-A与V-B/V-C直接构造、Theorem1–4声明/Cor1/Remark3/VII，不遍40页证明。单轮nclient不互通、共用encoder，向量非负离散[0:q]、k稀疏且d≫nk；目标normalized平均的一次l1(D,δ)，不是迭代训练收敛。cover丢小坐标/定量误差再sketch分D1+D2，support可全异致global nk，不能默认重叠减少通信；位数含support与alphabet，binary近tight仅d≫nk/低阶项近似、一般q仍gap。δ/f凸与三导条件约束converse，不将未经全证明的精确界导入Books。无LLM/GPU吞吐实验，hardware/precision/NFE不适用，privacy/security未研究。编解码、sketch/全维support恢复和训练误差反馈不在所证范围，不授普通浮点allreduce净速。

29844 MATCH，2+1+2=5标准：[v1压缩原件](SUP_BODY_2606.29844v1_20261106.html.gz.b64)，§4.1/4.2.2/5–6/8/A。MiniLM22.6M embeddings+bge568M reranker，chunkU128/K64/k4或8；rawinput保留、辅助输入重算各layer近似KV，chunk内暂存复用，不是找回原历史上下文下exactKV。Prefill只末m/按U间隔检索，矩阵score仍O(T²D)，retrieval encoder/reranker/rawcache与重构付费；MQAR/MAD用exact string lookup，不能移给自然语义retrieval。LongBench整体改善伴summary/部分fewshot、NIAH32k/64kMulti反退；随机检索可差于不检索，k更多亦不总更好。Qwen3-8BBase post-sparse及Phi3 presparse、50/80%层SWA是不同模型，硬件/precision/B/并发未明确不采用生产倍率，未核artifact。

29961 DuoMem，1+2+2=5标准：[v1压缩原件](SUP_BODY_2606.29961v1_20261106.html.gz.b64)，§3–5/6/Limitations。teacher Qwen72B先解训练3553tasks、多attempt成功筛11434trajectories；同一训练任务可多次而非独立任务数。textembedding3small检索teacher summaries，LoRA fullhistory训练后部署仍读teacher memories。ALFWorld140dev选超参+134test，sharedLoRA checkpoint按MemP+CD选后在其余setting测，不是每组件各自最优/全factorial。8B无mem LoRA反退、32BThinking CD可负、k在MemP4后饱和；4B4.3→77.9混context/轨迹/训练多因素，不独占新机制。2×A10080G服务器墙钟非移动NPU实测，4MBbank/额外约1200context tokens不等零运行费，teacher筛选/重试/embedding/LoRA网格均付费；有限能力/自记忆质量条件不升普遍因果或真实端侧验证。

30175 CORTEX，2+1+2=5标准：[v1压缩原件](SUP_BODY_2606.30175v1_20261106.html.gz.b64)，§3.1.3/3.2.2/3.3.3/4.1–4.3/G/T.1必要。OAR weightedHuber+softordinal两阈值teacher score，τ=τ*=.05，teacherconsensus不独立humantruth；chain proposal patience后还按hit×confidence接纳，不以无新proposal认证ontology完备。MacBERT.3B学3teacher，reported recall/Spearman是heldout teacher-label一致，不单独证明OAR优于仅regression/classification；CPT finance邻域case有分维退，更多neighbor可能同时变数据量，不能独占graph因果。CortexBench917由42keywords/自生成6000candidatepool，oracle是gold-evidence条件不是无条件模型上界，multisearch有退；不采宽泛真实知识质量保证。singleChineseCCsnapshot与全部teacher/清洗/图构建/检索、CPT、合成/独立质检均计费，24.14B规模非贡献自身。本次不扩数据原件/247目录。

30639 WorldEvolver，2+1+2=5标准：[v1压缩原件](SUP_BODY_2606.30639v1_20261106.html.gz.b64)，§3.1–3.3/4.1–4.4/Limitations/B。frozenagent/worldmodel；action-Jaccard取真实(o,a,o')记忆，factorizedtuple mismatch由同backbone critic提rules，正evidence可见、token几何概率阈值拒交foresight。draft动作经foresight后可改，须为实际执行动作重查预测再与真实观察更新，不能错归draft后果。Word2World各195trajectory、AgentBoard134/90tasks，每task5trials/30steps，memory跨trial/task同环境累积，bestof5非singletry；Gemma有益但GPTmini两cell仍弱no-worldmodel，prediction更准不保planning更好。tuplemapper/critic/观测仍可共错，概率非校准正确性；τ按每cell校准，API未给logprobs就不能假装已实现。H200单卡预测runtime只是worldmodeltransition、不含全agentSLO；检索、二次预测、rules、跨任务bank/校准与独立真实环境回归均付费，scope仅两个text环境。

后续准入：root R12实际最小core通过29844/29961/30175/30639四项，均5分标准；三项初始“未评分”留作准入过程，不作最终排除。以下Source分批实存，不将保存原件等同读完。

29526预算补足已实际读A.1/A.2：8H100，ROLL/Megatron trainer/vLLM inference，response8192/prompt512、group8/trainbatch64/gradacc32、KL.001、LR1e-6；token级wmax2、dualclip后加权，tolerance前100steps anneal。恢复须同时回滚θ/optimizer/inference，不能只换权重。precision只明确FP8rollout，未额外推定trainer精度。

29758 PS-PPO，2+2+2=6标准：[完整v1压缩原件](SUP_BODY_2606.29758v1_20261106.html.gz.b64)，§3/§4.1–4.2/Tables1–5/B/I。完整rollout已生成并判reward，才按同prompt已固定的概率ξ抽H，retained prefix token loss乘1/ξ；无偏仅条件于这些轨迹、ξ为真实正inclusion且stopgradient、保原full-update归一及loss时成立，不由此证明原PPO/GRPO为真policygradient或后续Adam期望轨迹相同。输出head score norm/meanfield与reward uncertainty是cutoff代理，跨t协方差被舍去；不采用完整variance最优/通用PAV recipe。8A100，OpenR1，perdevicebatch16、prompt/gen1024、3epochs、group8、B128，测试4096/Math-Qwen exactreward/Lighteval、三独立run。33–45%/Tmax4096倍率均是update-stage排rollout，表中cutoff计算.43s也付费，非端到端RL净提速；B64明显质量反退。保全rollout、probability拟合、正支持/小ξ方差、实际截prefix不同于仅mask loss。

29814 Nemotron discreteimage，2+2+2=6标准：[完整v1压缩原件](SUP_BODY_2606.29814v1_20261106.html.gz.b64)，§3–4/Table3–4/C/D。8B diffusionLM改image head、全部训练；clean positions用sameimage或codebook邻居腐化并也计loss，部署高confidence异token可替换，不只remask。GCE保原top1 CE再加多粒度Kmeans target-cluster mass CE，不是固定softlabels；单cluster项给邻居正向，不保证总GCE中每个邻居净梯度为正，embedding近不认证语义。ImageNet256同architecture/tokenizer/schedule目标对照支持GCE有限增量；main T2I跨model/数据/更大码本不同，合成6M微调HPS/DPG变好但FID6.46→12.23反退，不能混成全质量优。64H100×约16days/300ksteps；H100B1 generation，64NFE与32编辑质量只对代理，不授全部artifact消失。16k-token torchcompile lossoperator eager44ms/25GB→fused20ms/16GB，仍慢于hardCE12.71ms且全step3.2s，完整训练/tokenizer/kmeans和editing均付费。若要采算子执行命题才定点A.3，本次未声称代码实核。

30077 GAIA，2+1+2=5标准：[完整v1压缩原件](SUP_BODY_2606.30077v1_20261106.html.gz.b64)，§4–5/A.5/A.12。静态sentence embeddings/SVD10维，warmup500utility拟GP超参、finite±策略函数池；按softmax策略提出全数据candidate batch，可再GREATS refine，topk-ranking likelihood fixed-share Hedge保持每策略α/m正质量。理论只在有限策略/有界proxy loss/合适λ α及switch数条件跟踪该代理，不认证训练效用、采样每题公平或真实最优；文本topk概率乘积并非完整无放回集合概率，本次不采该概率解释。Llama2/3.1/Qwen3/Mistral有限3tasks/3runs，弱score收益有限，w/o refinement反可更好；strategy增多/温度也可退。23s为embedding+GP两项（表11.68+11.20），不是含全过程在线评分/模型backprop搜索全部费用，O(1)表述与按策略/样本更新不泛化。不采safe enhancement保证；kernel/embedding drift/utility验证和全回归付费。

30113 SA-VLA，2+2+2=6标准：[完整v1压缩原件](SUP_BODY_2606.30113v1_20261106.html.gz.b64)，§3–4/6/A。MethodA state与action crossattention，MethodB sigmoidadapter产生各action维scale w，先a/w经VQ再decode×w；固定code也可随state产生动作族，但A decoder本来也读state，原文把A一概“一码固定action”的解释不采用。输入另含state256bins、SigLIP224 image、Qwen2.5VLM；AR与bidirectional placeholder parallel分别训练，不由接口近似声明只切mask即可等效。12RoboTwin clean tasks×1600traj、每task100rollouts，tokenizer200epoch/VLA10epoch，同hyperparams；stateablation no-stateAR.51→B.56比跨baseline.29→.56更能限定增量。三真机task各20trials AR.33/PD.27，无需称普遍安全；simulation eval RTX4090，traininghardware/完整latency未披。w近0除法稳定条件未闭不补生产recipe、水平flip与action坐标必须另核；tokenizer/VLA双训练、state同步与全部真机回归付费，保小数据/embodiment外推限制。

29350 ST-Merge，2+2+2=6标准：[完整v1压缩原件](SUP_BODY_2606.29350v1_20261106.html.gz.b64)，III-A–E/IV-A–D/TablesI–IV/V。encoder浅层global attention先多queue特征匹配、Gaussian时空距离权重及size加权merge；Qwen2.5VL的sin/cos按源权重平均再归一，并非任意实数centroid位置RoPE恒等，Gaussian也不是硬邻域截断。pair similarity矩阵未给稀疏构建细节，不采用无条件O(n)复杂度宣称。关键反侧：π0.5/SigLIP没有RoPE、单帧多view，明确不启position correction/temporal项，不能用8.3×VLA证明这些模块。RTX5090 inference，π0.5 50k H100 finetune；244/512分辨率success略降，1024保持97.5%只在LIBERO；真实三task每20test，thinkingtime不是完整control-loop deadline。累计消融非全factorial，seed/precision/concurrency未披不补造；merge/mapping、分辨率适配和真实闭环回归付费。Books待现有representation owner具体比较。

29360 SAFE-DiT，2+2+2=6、具体mask正确性深入：[完整v1压缩原件](SUP_BODY_2606.29360v1_20261106.html.gz.b64)，§3.1–3.5/4.1–4.4/B/D。有限real logits下每行有限常数mask可softmax消去；provenance只认证allvalid/zero/rowconstant，不runtime扫mask；textpadding、causal、blocklocal、finite nonuniform bias保留。实数等价非BF16 bitwise，masked/fused accumulation已有差额；SRSU以warmup固定敏感query rows、保global K/V但context stale，anchor全更新；这是近似schedule，SWCFG独立改guidance不能借exact标签。RTXPRO6000Blackwell/PyTorch2.8/CUDA12.8、BF16、Lumina30steps、promptbatch1/CFGpacked2、textmax24，E2E含prompt/VAE/PCSP，paired200×3seed。必须对dense+maskelision加强基线分账：2560时209.3→62.6s主要elision，Core41.6s再约1.5×；PixArt部分resolution质量退、text/multiobject失败。安全elision默认不触发也保原call，warmup/cache/anchor/搜索均计费；未把通用rowshift代数另算新定理。

29425 Mixture-of-Debaters，2+2+2=6标准：[完整v1压缩原件](SUP_BODY_2606.29425v1_20261106.html.gz.b64)，§3–4/Stage2–3/B.1/B.5。冻结VLM q/k/v/o，rank1 A/B专家池独立topr再按对应selected slot sqrt-product配对，不是所有N² expert pairs全算；causal最近W=16 routing-input均值需W−1 cache。其“role/process”是所训路由解释，不是独立agent/独立信念或真实论辩因果。selfgenerated correct/revise/robust trajectories训练+loadbalance，LLaVA13B/Qwen2.5VL3B、A100、batch8/1epoch、FP16/BF16、三seed评估，Single与两round分别。Qwen部分MMMU/POPE低于原基座，region更稳却更低accuracy，大E12/16更差、W32过平滑；token/latencyheadline不授全负载。数据制备、双router/专家、routingcache、全部round与quality回归计费。Books待MODEL-MOE具体owner比较。

29526 MIPI/MIPU，2+2+2=6标准：[完整v1压缩原件](SUP_BODY_2606.29526v1_20261106.html.gz.b64)，§4.1–4.3/Alg1/§5.1–5.4。preupdate trainer/sampler correction截断，与current-update PPOclip分开；sync候选后用validation rollout groupadv与lengthnormalized ratio的gap proxy验收，不合回滚权重+optimizer+inference。原文明说无formal monotonic guarantee；proxy非真J差，lengthnormalized非全sequence IS无偏。FP8rollout Qwen1.7/4B、非饱和筛5759/1491数学题，pass@1/AIME+AMCavg16；单step2平均反低、少accept会stale。random rollback未严格匹配acceptedupdate（67%vs53.5%），局部支持signal选择不证明唯一因果；validation/同步/checkpoint/回滚及全部生成均付费。当前main未披hardware/precision细节不补，必要A.1/A.2实现预算待窄补后正式处置。

### MultiBD拟新增的窄执行—训练差额（未写真书）

owner MULTIMODAL-GENERATIVE-PARADIGMS，Ch24 block-causal OCR/cache段后、MAGE首步索引段前（当前2619/2621）。已读连续2610–2630：已有混block-width训练、tentative输入vscommit、旧KV资格，却没有“同一窗口多块异质noise训练支持”及“物理静态slots≠logical useful commit工作量”。拟一段：

“多个blocks并行推进还须把训练所见窗口与runtime的物理buffer分开：在clean prefix后，用有界连续noise-group训练不同slot的异质腐化状态，再让固定形状Block Buffer承载dummy、active与待写cache块；只有最前端连续完成的块才能进入不可变prefix KV。[MultiBD的受限分支](https://arxiv.org/html/2606.29215v1#S3)因此不是只提高block宽度或部署时并发调用原single-noisy-block模型。窗口/slot噪声支持、block-causal可见性和frontier规则共同验收，不能让native全prefix双向D2F cache直接继承资格。静态shape保留了dummy与已完成resident的forward，TPF只数有用提交，TPS仍取决于处理全slots的每步费用；受测2×H100、TP2单样本的1.78倍TPF只有约1.44倍TPS，部分模型/任务质量也退步。全部MultiTF后训、buffer驻留、窗口/阈值搜索与生成回归都付费；训练窗口外、缓存或净质量费用不合时，缩小running-set，保原single-block、完整重算或已验AR，不由更多tokens per forward批准无损、任意并行或服务SLO。<!-- source-family:SF-2026-ARXIV-2606-29215 -->”

必要Source§3.1–3.3/§4.1–4.5/Tables1–3及D buffer/Gmax/hyperparams，已标准读；真补此差额则只对该采用命题必要域深入，不重附件。等待sole PRE/写位。

### 四项准入歧义的最小core（读到决定事实即停；后续必要Source另算）

29844已读v1§4.1/4.2.2：不是一般RAG拼context，保原raw-input compact cache，dense bi-encoder topK/crossencoder topk，按offset辅助输入逐layer重构被截KV，并仅每decode chunk首步重算后临时cache复用。原有sparse丢远程历史→原始chunk回读/重建KV→cache容量与重算支持可另权衡，具体替代明确，准入2+1+2=5标准；KV是approx不是原全历史等价。

29961已读v1§3.4及§6“When Does Each Component Help Most?”：除teacher procedural memories+LoRA组合外，原文明确区分小/非thinking模型自记忆质量低时context蒸馏收益更大、缺程序能力时LoRA收益大、已强14B+边际收益减弱；两轴存在容量/能力条件的受限反证而非仅更高ALFWorld排名。因此准入1+2+2=5标准，owner AGENT-MEMORY，后续核该条件的对照，不要求普遍因果。

30175已读v1§3.1.3/3.2.2/3.3.3：OAR将robust regression与soft ordinal boundary joint loss分开，另给边界邻近与目标类sampleweights；ontology停止用proposal patience，新增chains还须按document hit数×置信proxy过post-hoc admission。平面质量filter与分类taxonomy并不保证可控分层接纳→区分连续分数/等级边界及持出chain准入→需要另核proxy与实际质量，准入2+1+2=5标准，owner TRAIN-DATA；不把403/24.14B或自合成benchmark本身当贡献。

30639已读v1§3.2 SemanticMemory/SelectiveForesight：预测/真实观察先分解object/relation/action tuples再比较，critic仅提rules；evidence初1，后续比较按±1/|MS|更新，只有正score规则进入context；foresight用几何平均token概率过τ才可见，否则abstain。原有raw-text自反思易混措辞差和真实transition错→factorized mismatch及规则证据生命周期/拒交预测→具体worldmodel条件状态机制明确，准入2+1+2=5标准，owner MULTIMODAL-WORLD-MODELS。概率不是校准正确性，后续必要Source须核代理错/低confidence反侧，非三模块重新命名。

所有精确v1原件已保存。以下日期复算只限定arxiv v1公告自然日，不授全球首公开/历史逐字稿；submitted/created均未冒充公开。client均arxiv.content、findable，最早界2026-06-30T00:00:00Z；registered如下，完整原字段在7主题11页。未借其他日筛选或Methods。

### 2606.29350 — Fast Enough to Act: Spatio-Temporal Visual Token Merging for Low-Latency Robotic VLMs and VLAs

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29350v1_20261106.html)。Submitted-v1 2026-06-28T11:42:55Z；registered 2026-06-30T03:37:40Z；联合界全落北京时间2026-06-30。

完整摘要：Vision-language models and vision-language action models endow the robot with unprecedented capabilities. However, the input of video and high-resolution images yields a massive number of visual tokens, leading to extremely high inference latency and severely hindering the robot's real-time control. To break through this computational bottleneck, we propose ST-Merge, a plug-and-play, training-free framework that efficiently fuses redundant tokens directly during the visual encoding phase. By explicitly constructing 3D spatiotemporal coordinates, it employs a multi-queue parallel matching and weighted aggregation mechanism to achieve efficient and geometrically consistent fusion of redundant tokens across frames. In addition, we introduce a post-merge positional correction mechanism that effectively eliminates spatial deviation caused by merging by dynamically re-evaluating the rotational position code of the weighted centroid of the vision token, thereby ensuring the high-precision spatial awareness required for dexterous operation. In the Video Question Answering task on the mainstream VLM, Qwen2.5-VL, ST-Merge achieves a 2$\times$ inference speedup with only a tiny 1\% loss in precision. When deployed on the $\pi_{0.5}$ VLA policy, ST-Merge achieves an 8.3$\times$ speedup at 1024 $\times$ 1024 resolution and matches the baseline success rate at this high-resolution setting. At lower resolutions, it introduces a small drop in accuracy.

贡献判断：视觉token聚合破坏时空位置 → 3D坐标/多队列加权merge后重估centroid RoPE → 需联合验encoder减负与动作空间感知；MULTIMODAL-REPRESENTATION，2+2+2=6标准。

### 2606.29360 — SAFE-DiT: Semantics-Aware Fast-path Execution for High-Resolution Diffusion Transformers

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29360v1_20261106.html)。Submitted-v1 2026-06-28T12:16:58Z；registered 2026-06-30T03:37:51Z；联合界全落北京时间2026-06-30。

完整摘要：High-resolution Diffusion Transformer (DiT) inference contains substantial spatial redundancy, but many spatially adaptive implementations encode regional computation as attention masks, which can inadvertently move scaled dot-product attention (SDPA) away from FlashAttention fast paths. We identify this avoidable systems bottleneck as Mask-Induced Dispatch Tax (MIDT) and show that it grows with latent sequence length. We introduce SAFE-DiT, a training-free Semantics-Aware Fast-path Execution framework that separates exact mask elision from approximation-based spatial scheduling. SAFE-DiT removes only provenance-certified image self-attention masks that induce a row-wise constant shift in attention logits, preserves semantics-bearing masks such as text-padding masks, and realizes spatial adaptation through prompt-conditioned token partitioning, selective state updates with global context, and periodic context refresh. We call this acceleration-only configuration SAFE-Core and report sensitivity-weighted classifier-free guidance separately as SAFE-DiT+SW. On the evaluated PyTorch SDPA stack, redundant masks make long-sequence attention $4.1\times$ to $5.8\times$ slower than the mask-free path. On Lumina-Next, SAFE-DiT achieves $2.69\times$ end-to-end acceleration at $1024^2$ resolution and $5.09\times$ at $2560^2$, reduces peak memory at $2560^2$ from 94.1 to 27.9 GB, and enables $3072^2$ generation when dense inference runs out of memory. Paired metrics, component ablations, and a blinded human study support visual non-inferiority of SAFE-Core to the dense fast-path baseline, while SAFE-DiT+SW provides a separate prompt-alignment operating point without reintroducing spatial self-attention masks. Code is available at  this https URL .

贡献判断：无意义mask令SDPA失去fast path → provenance认证row-constant mask可exact elide，近似spatial schedule另账 → 语义正确性与执行dispatch分开；MULTIMODAL-GENERATIVE-PARADIGMS，2+2+2=6，具体mask正确性域深入。

### 2606.29425 — Mixture of Debaters: Learn to Debate at Architectural Level in Multi-Agent Reasoning

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29425v1_20261106.html)。Submitted-v1 2026-06-28T14:40:01Z；registered 2026-06-30T03:38:59Z；联合界全落北京时间2026-06-30。

完整摘要：Existing multi-agent debate frameworks suffer from two critical limitations: they rely on static architectures where agent roles and coordination patterns are fixed at design time, and they require instantiating multiple model copies, incurring substantial computational overhead. We propose Mixture of Debaters (MoD), a unified framework that enables dynamic self-debate within a single model by leveraging the Mixture-of-Experts paradigm. We address three key challenges in adapting MoE for dialectical reasoning: (1) dual-routing that decouples role allocation from process flow, dynamically determining when to debate versus when to synthesize; (2) momentum switching that smooths token-level routing with local context, reducing expert-switch jitter; and (3) unified self-debate that encapsulates diverse debating personas into lightweight expert modules, eliminating inter-agent communication while preserving behavioral diversity. Extensive experiments on multimodal benchmarks demonstrate that MoD outperforms both single-model baselines and conventional multi-agent systems, achieving superior accuracy with 3.7x lower latency and 87% reduction in token  this http URL  source code can be accessed at  this https URL .

贡献判断：多份模型debate固定角色/通信开销 → 单MoE dual-role/process routing与momentum switching → 可比较内部专家调度替代外部多agent，不视作独立多意见；MODEL-MOE，2+2+2=6标准。

### 2606.29526 — The Mirage of Optimizing Training Policies: Monotonic Inference Policies as the Real Objective for LLM Reinforcement Learning

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29526v1_20261106.html)。Submitted-v1 2026-06-28T17:40:02Z；registered 2026-06-30T03:40:48Z；联合界全落北京时间2026-06-30。

完整摘要：Reinforcement learning (RL) has gained growing attention in large language model (LLM) post-training, yet RL training remains fragile and can suffer from instability or collapse. One vital cause is training-inference mismatch: LLM adopts separate inference and training engines for generation efficiency and training precision, which in practice exhibits inconsistent probabilities for the same trajectories on training and inference sides, even with synchronized model parameters. This naturally induces a special type of off-policyness ever existing and poisoning the training. Prior works have made various efforts in addressing the off-policyness to stabilize the training policies under the mismatch. In this paper, we point out the objective misalignment neglected by existing works that an effective update to the policy in the training engine not necessarily ensures the improvement of the inference policy, i.e., the one used in deployment. To this end, we propose a new policy optimization objective for LLM RL, named Monotonic Inference Policy Improvement (MIPI). Following this principle, we introduce Monotonic Inference Policy Update (MIPU), a two-step LLM RL framework that constructs sampler-referenced candidate updates and selectively accepts synchronized candidates using an inference-side gap proxy. Experiments conducted on two model scales under high mismatch show that MIPU improves average reasoning performance and training stability.

贡献判断：同权重train/infer引擎概率不一 → sampler-referenced候选与infer-gap acceptance → train policy改善不授部署policy改善；TRAIN-GRPO，2+2+2=6标准，monotonic保证核前提。

### 2606.29758 — PS-PPO: Prefix-Sampling PPO for Critic-Free RLHF

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29758v1_20261106.html)。Submitted-v1 2026-06-29T04:04:32Z；registered 2026-06-30T03:44:52Z；联合界全落北京时间2026-06-30。

完整摘要：Reinforcement Learning from Human Feedback (RLHF) for Large Language Models increasingly relies on critic-free methods as a practical alternative to actor--critic training. Despite their simplicity, existing critic-free approaches propagate a trajectory-level learning signal uniformly across all tokens in a trajectory. This requires full-trajectory policy updates for every rollout, leading to substantial optimization cost for long reasoning traces, even though intermediate prefixes often contain enough information to largely determine the final outcome. We propose Prefix-Sampling Proximal Policy Optimization (PS-PPO), a compute-efficient critic-free method for RLHF that exploits this temporal redundancy. PS-PPO introduces a prompt-conditioned cutoff distribution and samples a cutoff timestep for each trajectory. During the update pass, PS-PPO backpropagates only through the sampled prefix of each trajectory and applies an importance-weighting correction so that the resulting truncated gradient estimator remains unbiased with respect to the full-trajectory objective. Experiments on mathematical reasoning and RLHF benchmarks show that PS-PPO achieves large reductions in training compute and peak GPU memory, while maintaining accuracy comparable to strong critic-free baselines.

贡献判断：全trajectory反传冗余 → cutoff随机prefix只反传前缀且importance校正 → 节省反传须保正inclusion和估计目标；TRAIN-GRPO，2+2+2=6标准，核unbiased条件。

### 2606.29814 — Nemotron-Labs-Diffusion-Image: Advancing Masked Discrete Diffusion for High-Resolution Image Synthesis

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29814v1_20261106.html)。Submitted-v1 2026-06-29T05:48:41Z；registered 2026-06-30T03:45:51Z；联合界全落北京时间2026-06-30。

完整摘要：We propose Nemotron-Labs-Diffusion-Image, a state-of-the-art masked discrete diffusion model (MDM) for high-resolution text-to-image synthesis. Compared with prior work on masked image generation, Nemotron-Labs-Diffusion-Image addresses two key challenges. First, unlike continuous diffusion models which progressively refine latent representations across the entire image, standard MDMs lack self-correcting capability because discrete tokens cannot be modified once they are unmasked. Second, although increasing the vocabulary size of discrete image tokenizers improves reconstruction fidelity, it introduces optimization difficulties for generative modeling as the per-token training signal becomes increasingly sparse. To address the first challenge, Nemotron-Labs-Diffusion-Image incorporates a token-editing mechanism that enables the model to dynamically revise already-unmasked tokens during inference, similar to how a sculptor iteratively refines their work. To tackle the second challenge, we propose a Grouped Cross-Entropy (GCE) objective that assigns positive learning signals to tokens neighboring the ground truth in embedding space, thereby alleviating signal sparsity. To further improve training efficiency, we implement a custom fused operator for GCE that significantly reduces VRAM usage in large-vocabulary settings. Experimental results demonstrate that these innovations substantially improve both training efficiency and image fidelity of masked discrete image generators, achieving a score of 0.90 on GenEval, 86.9 on DPG and 10.76 of HPSv3.

贡献判断：masked image不能修已解mask且大词表监督稀 → tokenediting+embedding邻域GCE/fusedoperator → 修订语义与训练loss执行可替代；MULTIMODAL-GENERATIVE-PARADIGMS，2+2+2=6标准。

### 2606.29844 — MATCH: Modulating Attention via In-Context Retrieval for Long-Context Transformers

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29844v1_20261106.html)。Submitted-v1 2026-06-29T06:33:37Z；registered 2026-06-30T03:46:23Z；联合界全落北京时间2026-06-30。

完整摘要：The quadratic computational cost of traditional attention mechanisms poses a major bottleneck to the scalability and practical deployment of large language models (LLMs), particularly in long-context scenarios. To improve efficiency, existing approaches often enforce rigid structural constraints such as local attention windows. However, these strategies typically lead to substantial performance degradation on tasks requiring precise long-range recall. In this work, we propose MATCH, a scalable and efficient framework that augments sparsified attention mechanisms with dynamically integrated in-context information through an efficient retrieval system. Empirical results show that MATCH significantly improves the performance of sparse-attention models on both synthetic and real-world natural-language tasks. These findings highlight the versatility of MATCH as a general approach for enhancing in-context retrieval capabilities while maintaining the efficiency benefits of sparse attention architectures.

贡献判断：sparse读图不能精确长程recall → in-context retrieval动态补读 → 若新增retrieval机制/可比边界明确则准入MODEL-LONG-CONTEXT，暂拟2+1+2=5；只对决定准入的事实最小core补读，不因实验细节未披拒绝。

### 2606.29961 — DuoMem: Towards Capable On-Device Memory Agents via Dual-Space Distillation

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.29961v1_20261106.html)。Submitted-v1 2026-06-29T08:38:40Z；registered 2026-06-30T03:48:28Z；联合界全落北京时间2026-06-30。

完整摘要：Large Language Model (LLM)-based agents can solve complex procedural tasks by interacting with environments over multiple turns, but this ability typically depends on large models, long contexts, and repeated inference calls. This makes advanced memory-augmented agents difficult to deploy on resource-constrained devices. We introduce DuoMem, a dual-space distillation framework that transfers procedural problem-solving ability from a large teacher model to compact student models. DuoMem distils in two complementary spaces: (1)context-space distillation, which replaces student-generated memories with higher-quality teacher-generated procedural memories prepended to the student's input, and (2)parameter-space distillation, which fine-tunes lightweight LoRA adapters on successful teacher trajectories. Evaluated on ALFWorld, a challenging embodied decision-making benchmark, DuoMem boosts a 4B-parameter model from 4.3% to 77.9% task success rate, closing most of the gap to a 72B teacher model (87.1%), while adding fewer than 10M trainable parameters and only a few megabytes of pre-computed teacher memories. Moreover, the DuoMem-enhanced 4B model completes tasks over 3x faster than the 72B teacher in wall-clock time, making it viable for real-time edge deployment, which would be challenging for the  this http URL  ablations across eight models spanning 2B-72B parameters reveal that both distillation axes contribute complementary

贡献判断：小agent程序记忆和能力不足 → teacher procedural context与LoRA双空间蒸馏 → 最小core核是否有组合成立条件/新机制，不仅知名模块组合和ALFWorld成功率；暂不评分/不预定入选。

### 2606.30077 — Online Data Selection for Instruction Tuning via Gaussian Processes

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.30077v1_20261106.html)。Submitted-v1 2026-06-29T10:08:12Z；registered 2026-06-30T03:50:29Z；联合界全落北京时间2026-06-30。

完整摘要：With Large Language Model (LLM) pre-training and fine-tuning shifting its focus from data volume to data quality, quality data selection has emerged as a critical research topic. Existing online data selection methods for LLM training are typically "batch-constrained", limiting optimization to local utility within random batches. To overcome this, we propose GAIA (Global Adaptive Instruction tuning via GAussian processes), a framework that formulates data valuation as a global estimation process. GAIA employs Gaussian Process regression to model continuous utility manifolds across the semantic space, utilizing an adaptive strategy fusion mechanism to dynamically prioritize high-utility samples. By casting the strategy-posterior update as an instance of the classical fixed-share Hedge framework for tracking the best expert, we inherit a dynamic-regret guarantee that characterizes GAIA's robustness under non-stationary quality scores during training. Empirical evaluations on three datasets demonstrate that GAIA significantly outperforms state-of-the-art baselines like \greats, establishing our method as a scalable and robust solution for efficient instruction tuning.

贡献判断：batch局部数据估值 → GP全局utility代理+fixed-share策略融合 → 全局选择需区分代理regret与训练质量；TRAIN-DATA，2+1+2=5标准。

### 2606.30113 — SA-VLA: State-aware tokenizer for improving Vision-Language-Action Models' performance

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.30113v1_20261106.html)。Submitted-v1 2026-06-29T10:45:53Z；registered 2026-06-30T03:51:07Z；联合界全落北京时间2026-06-30。

完整摘要：Discrete action tokenization provides a compact interface for autoregressive VLA policies, but accurately recovering continuous robot actions from discrete codes remains challenging. Existing tokenizers typically map each discrete code to a fixed continuous action prototype, ignoring the robot's current proprioceptive state. This limitation is particularly pronounced in manipulation, where the same action token may require different continuous controls under different joint configurations, object poses, and contact conditions. We therefore propose SA-VLA, a state-aware action tokenizer that conditions action decoding on robot state. We study two state-injection mechanisms for VQ-based action tokenization: cross-attention between state and action features, and a lightweight state adapter that predicts action-wise modulation factors for state-conditioned action modulation and reconstruction. The adapter formulation expands the effective support of a finite codebook by allowing each discrete token to represent a family of state-dependent continuous actions, while preserving the efficiency and compatibility of discrete action modeling. Integrated into an LLM-based VLA policy, SA-VLA supports both autoregressive and parallel action-token decoding with minimal changes to the model interface. On 12 RoboTwin manipulation tasks, SA-VLA improves the average success rate from 0.29 to 0.56 over the strongest tokenizer baseline. In zero-shot sim-to-real experiments on three real-world tasks, it further improves average success from 0.15 to 0.33 over the strongest tokenizer baseline. These results demonstrate that state-conditioned action decoding is a simple and effective mechanism for reducing the compression gap in discrete VLA policies.

贡献判断：离散action码固定prototype无法适应机器人state → stateadapter调制codeword生成连续动作族 → tokenizer接口支持随state变，不只是扩大码本；MULTIMODAL-EMBODIED-VLA，2+2+2=6标准。

### 2606.30175 — CORTEX: High-Quality Cross-Domain Organization of Web-Scale Corpora through Ontological Corpus Graph

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.30175v1_20261106.html)。Submitted-v1 2026-06-29T11:51:00Z；registered 2026-06-30T03:52:12Z；联合界全落北京时间2026-06-30。

完整摘要：The continuous evolution of large language models drives escalating demands on data scale and quality, and as different training stages impose increasingly tailored data requirements, systematic organization of high-quality corpora becomes indispensable. Existing corpus construction pipelines confine the resulting corpora to flat, undifferentiated document collections, universally lacking systematic knowledge organization. We present Cortex, to our knowledge the first framework that elevates web-scale corpus construction from flat document filtering to structured knowledge organization through an Ontological Corpus Graph (OCG), a three-layer heterogeneous structure unifying a quality-refined content layer, a hierarchical lightweight ontology layer via LLM-driven automated evolution, and a cross-domain alignment layer enabling inter-domain association at arbitrary taxonomic resolution. Comprehensive experiments confirm the effectiveness of Cortex. In particular, we leverage the OCG to synthesize CortexBench, a cross-domain search-and-reasoning benchmark whose evaluation across eight frontier LLMs validates the effectiveness of quality refinement, domain organization, and cross-domain data synthesis. We will publicly release the complete codebase, a 24.14B-token refined corpus with its OCG, and CortexBench.

贡献判断：flat corpus过滤 → 三层ontologygraph/LLM分类和对齐、合成benchmark → 最小core判断是否只是既有workflow组合或给出新结构成立条件，暂不评分。

### 2606.30217 — Before Thinking, Learn to Decide: Proactive Routing for Efficient Visual Reasoning

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.30217v1_20261106.html)。Submitted-v1 2026-06-29T12:30:24Z；registered 2026-06-30T03:52:57Z；联合界全落北京时间2026-06-30。

完整摘要：Large multimodal models have achieved strong reasoning on complex visual tasks, but their inference efficiency is often restricted by long chains of thought. A promising solution is to pair a small draft model with a large target model, enabling cooperative inference employing a routing signal that adaptively routes queries to either the draft or target model based on their difficulties for optimal efficiency and accuracy. Yet, the remaining bottleneck is to establish a reliable query difficulty signal under multimodal settings. Existing approaches designed for language models either rely on post-hoc token probabilities, which fall short in multimodal scenarios, or depend on supervised fine-tuning, which is a data-sensitive strategy. Both paradigms perform routing only after a complete output, and ignore whether the target model can actually solve the routed instances. To address this, we propose PRP, a Proactive Routing Paradigm that enables early decision-making by jointly evaluating the competence of both the draft and target models. Our Draft Rating Learning (DRL) equips the draft model with an internal confidence estimator, while Joint Rating Learning (JRL) predicts how well the target model can handle a given query, thereby prioritizing the allocation of samples it excels at rather than the hardest ones. These ratings enable fine-grained, instance-level \textbf{Proactive Routing} and substantially accelerate inference without compromising overall performance. Extensive experiments across multiple multimodal reasoning benchmarks validate our effectiveness and efficiency.

贡献判断：困难度转交忽略target也不会 → draft/target双competence在生成前评级 → routing决策按边际可解性而非仅最难；PLATFORM-GATEWAY，2+2+2=6标准。

### 2606.30332 — UniGP: Taming Diffusion Transformer for Prior-Preserved Unified Generation and Perception

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.30332v1_20261106.html)。Submitted-v1 2026-06-29T14:13:27Z；registered 2026-06-30T03:54:56Z；联合界全落北京时间2026-06-30。

完整摘要：Recent advances in diffusion models have shown impressive performance in controllable image generation and dense prediction tasks. However, existing approaches typically treat diffusion-based controllable generation and dense prediction as separate tasks, overlooking the potential benefits of jointly modeling the heterogeneous distributions. In this work, we introduce UniGP, a framework built upon MMDiT, which unifies controllable generation and dense prediction through simple joint training, without the need for complex task-specific designs or losses, while preserving the backbone's versatile priors. By learning controllable generation and prediction under different conditions, our model effectively captures the joint distribution of image-geometry pairs. UniGP is capable of versatile controllable generation, dense prediction, and joint generation. Specifically, the proposed UniGP consists of DUGP and a unified dataset training strategy. The former, following the principle of Occam's razor, uses only a copied image branch of MMDiT to model dense distributions beyond RGB, while the latter integrates heterogeneous datasets into a unified training framework to jointly model generation and perception tasks. Extensive experiments demonstrate that our unified model surpasses prior unified approaches and performs on par with specialized methods. Furthermore, we demonstrate that multi-task joint training provides complementary benefits: generative priors enrich perceptual details, while perceptual learning improves structural alignment in generation.

贡献判断：generation与denseprediction分开建模 → 复制MMDiT imagebranch联合RGB/geometry条件分布 → 比较保prior的异质dataset训练替代独立模型；MULTIMODAL-GENERATIVE-PARADIGMS，2+2+2=6标准。

### 2606.30425 — Lossy Compression for Sparse Aggregation

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.30425v1_20261106.html)。Submitted-v1 2026-06-29T15:08:08Z；registered 2026-06-30T03:56:34Z；联合界全落北京时间2026-06-30。

完整摘要：We consider the problem of transmitting sparse local updates to the server in a distributed learning system. Specifically, the system consists of $n$ clients, each possessing a $k$-sparse $d$-dimensional local model, and a central server responsible for aggregating the clients' models into a global model. The goal is to characterize the tradeoff between the communication cost in the transmission from the clients to the server and the accuracy in aggregating the global model. We propose a compression scheme for sparse local models by concatenating a covering method and a sketching method. We also present a converse based on f-divergence, which strengthens the conventional Fano-type lower bounds. The proposed lower bound is tight for the frequency estimation case, that is, each coordinate takes values in a binary alphabet. For general alphabets, the proposed achievable schemes remain suboptimal relative to the converse bounds, indicating that a complete characterization of the communication-accuracy tradeoff requires further investigation.

贡献判断：sparse本地update上行通信—聚合误差 → covering+sketch与f-divergence converse → 二元频率情形tight/一般alphabet留gap；TRAIN-DISTRIBUTED-TRAINING，2+2+2=6标准，不因理论/小模型排。

### 2606.30460 — HSAP: A Hierachical Sequence-aware Parallelism for Hybrid-Context Generative Models

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.30460v1_20261106.html)。Submitted-v1 2026-06-29T15:26:55Z；registered 2026-06-30T03:57:11Z；联合界全落北京时间2026-06-30。

完整摘要：In this paper, we aim to combine the advantages of existing sequence parallelism paradigms and overcomes their drawbacks, the most serious of which is the incapability to correctly compute causal attention on the hybrid-context packed sequences, in a stronger sequence parallelism framework. The practical technique of packing sequences for efficiently pretraining and fine-tuning large language models causes cross-contamination problem in attention computation, which can be effectively solved when no parallelism in the sequence length dimension is taken. However, in sequence parallelism, existing approaches either ignore the scenario of hybrid-context sequences or conversely sacrifice and limit parallelism degree for supporting the scenario. To this end, we innovatively propose an efficient Sequence-Aware Parallelism algorithm to conquer the obstacles of intensive tensor transmission and partial attention computation across multiple device groups. Our algorithm utilizes JIT (Just-In-Time) compilation to optimize the communication strategy of all device groups in NCCL level. Further, we integrate existing sequence parallelism paradigms into a Hierachical Sequence-Aware Parallelism framework which benefits from our sequence-aware algorithm. We additionally elaborate on the memory and communication overhead management of the hierachical framework to optimize its performance. Through multiple experiments, we demonstrate that our proposed approach outperform other state-of-the-arts sequence parallelism approches in multiple metrics.

贡献判断：packed hybridcontext sequenceparallel跨样本污染 → sequence-aware组通信/JIT NCCL与hierarchy → causal/docmask语义须随切分保存；TRAIN-DISTRIBUTED-TRAINING，2+2+2=6，具体正确性域深入。

### 2606.30639 — Self-Evolving World Models for LLM Agent Planning

原件：[exact-v1题摘/history/notice](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.30639v1_20261106.html)。Submitted-v1 2026-06-29T17:58:43Z；registered 2026-06-30T04:00:30Z；联合界全落北京时间2026-06-30。

完整摘要：World models offer a principled way to equip long-horizon LLM agents with foresight: predictions of action consequences before execution. However, unreliable foresight can be ignored, misused, or even degrade downstream decision-making. In this paper, we introduce WorldEvolver, a self-evolving world model framework that revises its deployment-time context while keeping the downstream agent and all model parameters frozen. WorldEvolver integrates three modules: (i) Episodic Memory, which exploits real action transitions through retrieval-based simulation; (ii) Semantic Memory, which extracts persistent heuristic rules from prediction-observation mismatches; and (iii) Selective Foresight, which filters low-confidence predictions before integrating them into agent reasoning context. We evaluate WorldEvolver on ALFWorld and ScienceWorld, measuring world model prediction accuracy on Word2World and downstream agent success rate on AgentBoard. Extensive experiments show that WorldEvolver achieves the highest prediction accuracy across three backbones and leads other world model baselines on downstream agent success rate, demonstrating that test-time memory revision enhances both predictive fidelity and planning performance.

贡献判断：不可靠foresight可损规划 → frozen-agent真实transition记忆/误差归纳rules/低conf过滤 → 最小core核具体新可靠性条件而非三模块改控制术语，暂不评分；ScienceWorld是agent环境评估，不凭词排AIforScience。

## 30627尾部具名漏项：必要Source与受限已有覆盖

独立reader在已收束EXTRA标题片尾部定点抽检提出，不扩604逐项队列；30634同v1已在Jun30旧表，仅身份去重。30627既有表无同事件，本次补该一项，先前61/47冻结由具体漏项证据局部修正为62/48。

身份/日期原件：[完整精确v1题摘与history](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ABS_2606.30627v1_20261106.html)、[DataCite原字段](SUP_DATE_2606.30627_20261106.json)。唯一v1 submitted Jun29 17:56:03UTC，依当期公告日程最早Jun29 20:00EDT=Jun30 08:00BJT；同精确DOI/client arxiv.content/state findable/registered Jun30 04:00:13.000Z=12:00:13BJT为最晚界，整个联合区间同落Jun30。Submitted不是公开日，created不作上界；当前精确v1页无撤回/纠错标记，不借workshop acceptance补造更早公开日。root已完整AB/身份日证独核及2+2+2=6准入通过。

贡献：保守offline DPO常被视为online防hacking基础 → 三β checkpoint再优化另一reward ensemble的反证诉求 → 分开reference proximity与后续reward fidelity，不用β强度替真实行为验收。6分不因处置改变，只对该设计反证涉及的机制/对照/主要限制深入。

实际必要原件：[精确v1完整HTML](https://arxiv.org/html/2606.30627v1)，§3–5、7–8、直接相关A entropy方向、D实际流程及F/G披露边界；C仅核影响复查的配置，不采三点power-law/最优β，不扩代码或无关证明。
- 设置：Qwen3-14B NF4 QLoRA、所有attention projections LoRA，三Qwen3-1.7B QLoRA sequence classifiers/bootstrap Bradley–Terry；UltraFeedback二值偏好80/10/10，在线prompt/GSM8K main，按####后数字exact-match。单H10080GB；β由reference的winner/loser绝对log-likelihood差百分位20/50/80除median，所得.310/1/2.379。该delta不是policy/reference KL。batch/learningrate等给公式，具体实现值、在线步数/seed重复误差/完整墙钟未披露，不由F“应至少三seed”当作者实际做过。硬件/训练/三RM/多checkpoint生成与探针/曲线搜参全有费用；不采净加速/部署SLO。
- 在线不是只改变offline β：每组以自己DPO checkpoint作frozen reference，Eq8还有平方log-ratio惩罚，Eq10 κ显式随β及batch分位变化。因而观察到三组差异不能识别“仅offline保守性”或entropy链条为唯一原因。reward均值与ensemble disagreement是代理，不因同一RM人口更近就等true-task正确。
- §3 Goodhart gap是proxy与true各自除各组初始绝对均值后的差，AUGC只积分其正部。Table1报31.1/43/145.8与meanUQ1.80/2.03/2.09、onset/latest-middle-earliest；相关仅三条件，UQ-gap Pearson仅写moderate/higher/highest无数值/不确定性。§7.1/图3把“negative gap”解释成proxy高估，与Eq2的proxy-minus-true方向相反；“negative throughout”与正部面积非零也未给可复算轨迹消歧。缺绝对accuracy/统一normalization轨迹与实测重复，不把表值授真实accuracy损失或普遍单调风险。
- 图6/§7.4给高β到centroid的cosine距离更小(.175→.163)，不是§5/结论宣称更远；近centroid也不证明局部density/support或校准。§7.3 DPO entropy仅约.81–.82，高β在线后反而gain entropy(ΔH≈−.0025)，不支持作者强的在线entropy-collapse链。相关测量不是逐环因果干预。
- 直接entropy反侧：Proposition5.1说H随β不增，proof sketch/A4却写不减，并把两者称同结论；不均匀reference时A3还省掉−E log πref项。无需全证明即可用uniform reference、两答案reward(0,1)的Gibbs policy反例：β从1到2，high-reward概率从.731降到.622，entropy升高，故不采普遍“高β压熵”。未用此纠错抹去算法/作者三组报告事实。
- 三点三参数power-law R²=1精确插值不能授形式、β*=1.082最优安全阈值；§8.3/G作者亦承认；Eq15的1.5×面积阈值不是Eq6.1 alignment-risk权衡最优化。只记录作者报告，不把它当安全调参法。

实际owner比较：[Ch34](../../../../../books/part-04-training-system/34-dpo.md)正文68–84把pair/reference/support/beta共同冻结，并要求online/held-out outcome；其独立entropy目标段明确token entropy不认证语义多样性/质量。579段把reference/beta敏感、chosen/噪声/冲突回归与online回退分责。现有具体论点已承载本次可保留的reference接近不授行为正确、entropy不授质量、必须独立验收；拟具体NC，不为论文名造I。作者的强因果链、三点普遍单调/最优β及上述内部冲突均不作Books正证，待可复算统一轨迹/准确率、独立β与κ对照、纠正理论才定点重开其保证；普通Source已读，不改成未做H。待sole reader核该有限处置后同步六节。




