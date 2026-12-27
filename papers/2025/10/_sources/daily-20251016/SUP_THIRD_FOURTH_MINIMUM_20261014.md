# Oct16五最低门与FADE必要反侧

作者Kierkegaard，root非writer独核。THIRD十题摘已rootactual六P/一C读域，三个最低如下；FOURTH十七题摘为新提案待root核，两个最低/FADE反侧仅受影响域。本包作者最低4P1C提案：THIRD合9P1C/noN，FOURTH合10P7C/noN；不是正式/日期/评分/完整Evidence/Books。

## 13892 THTB：窄P选择人口条件提案

实际[v1 S2/3.1/3.2完整含Table1–2](https://arxiv.org/html/2510.13892v1)。qualityRM先留20%、intrinsic(Bloom六level＋LLMdiscipline描述embeddingdistance)留半、extraneous(lengthratio＋TFIDF Kmeanssilhouette)再留半，实际区分认知标签/文本长度/孤立性三种数据资格，不采用“Harder必更好/无LLM知识依赖”。同2.6K的随机和AlpaGasus有限对照使该筛选条件可继续核TRAIN-DATA潜力，不是5%数字独立准入。

RM/LLM分类/生成discipline描述仍有额外费用/模型知识；没有把三stage在匹配quality/长度控制后分离的消融。满52K与2.6K训练全费/steps不可仅hyperparams同即同；5%随机也胜full，不能将full差完全归hardness。Table1 1B心理/生物等退步；AlpacaEval Qwen3-32B评审/随机顺序不是人truth，Table2部分子集不全胜。Eq4单discipline组合分母/极值归一边界未闭合，不静默修配方。仅选择人口/具体反側潜力，非cognitive因果定律。

## 12283 DL-DKD++：窄P

本日[HTML原件](SUP_CORE_12283_V1.raw)http200但exit28/20秒，323492/371885传输partial、无结束html；必要III-C/D/E/F、IV-C/D/E与完整TableII–V节点已实际可读，未重抓、不称全正文/附件。部分截断不自动阻塞已闭合最小命题。

III-C Eq5/8同时sample比例alpha与score插值beta从hard label向branch/teacher预测softtarget转；III-E w只KD随epoch衰减，III-F推理只student双branch、sigma融合。不是均匀蒸馏改场景：TableIII fixedKD在TVR/Charades反向，动态相对fixed/none改变teacher资格；IV-E alpha0或beta0退化说明保humananchorvsmodelpred条件。可保MULTIMODAL-REPRESENTATION潜力，不授普适更好/零teacher成本。

Cos相似度作为KL/InfoNCE原公式未明确非负归一/softmax，Eq5slice floor(alphaN)-1与Eq8floor(alphaN)边界差未静默补。TableIII Charades R@5 dualdynamic7.1<fixed7.3，非全部指标优；TableII同双branch/有无dynamic等消融不是等全预算。低Pearson相关不等可归因互补能力证明；partial后域不用来作没有反证。

## 13131 OS-HGAdapter：窄P、中心entropy争议隔离

实际[v1 III-B/C、V-B/C/TableIII–IV及必要前表](https://arxiv.org/html/2510.13131v1)。LLM同义词扩展→KNN incidence拼接original与synonymhypergraph/learnedweight→投回原维/残差，文图两侧adapter更新。TableIV single-side一向R@1崩而dual恢复，支持**跨模态两侧变换共同消费固定embeddingspace的资格/失配反侧**，不因HGNN成熟或16.8/40.1数字本身收，窄MULTIMODAL-REPRESENTATION。

不授entropy保真/全correctmatching：differentialentropyNMI比率Eq16并不从原文给出总在[0,1]的可用实现，Eq14高alpha减弱HG而正文称增强有方向张力，k=maxembeddingdimension的邻居数量边界也未闭合。Ldiv/gradientdeviation不授对称真alignment，公开LLM synonym未证语义truth/标签无泄漏。单side/dual与Text/Visual参数不同，TableIII GCN/Avg/Max不隔离所有concat/额外知识费用。仅条件反側，不静默修核心recipe/据内部大数认证。

## 12785 MVP4D：窄P

实际[v1 S3完整/4/6.3Table7/7](https://arxiv.org/html/2510.12785v1)，没有遍全部18页附录。CogVideoX独立编码每view后联合spatial/time/view tokens；VAE保首帧后每4frame压缩，condition只留第4frame时，另sub-frame 2D displacement map恢复被丢帧动作carrier；reference/generated masks支配四mode输入/生成资格。这个**压缩后的condition采样/丢帧高频信息人口**相对直接沿旧video接口有具体差额，可保MULTIMODAL-REPRESENTATION，不仅头像应用pipeline。

Table7 mvCFG8 LPIPS.294差于mvCFG4 .291且noCFG8 .297/PSNR23.34接近mvCFG8 23.39，不能宣全指标最好/独立motioncarrier归因。root实际核指出正文/Table7称训练V4不能概括全部：Table3 stage2已有8×29，stage3已有8×29/16×9/16×1，因此撤回快捷“4trainviews→8inferenceviews/训练未见8view”；只8×49 joint形状及其checkpoint差额尚待原澄清，不静默替作者解释。长seq迭代退化、teeth/highfrequency/极端lighting失败保；4D蒸馏需生成全view并优化，不采real-time“生成”或完整费用为0。S4明确最多48view单pass不可行，须keyviews/nearestreferenceviews分批与后续time扩展，不授所有identity共同条件无误差。

## 13586 Deflanderization：具体C

实际[v1 API4.1/5全Table1–2/6及AppC.4原prompt](https://arxiv.org/html/2510.13586v1)。具体指令只是短自然回答、不夸张roleplay/不猜、知识与角色/worldview分栏；实际上榜方案D+RW+两轮fewshot，现有prompt约束与SFT/LoRA不同track组合。未新增执行/学习算子，也没有隔离persona真实性vsfunctionargument的可迁移新边界；短prompt/榜单成功alone不构成长久机制。

Table2 D-only wordF1 .273<zero .293、train/sample/test CPDC分责，ourBest与D-F-G等条件混合不能把最高joint全归D；表Task3列Task1/2/All口径也不合并作per-personatruth。仅原challenge实例具体C，非NPC/小prompt/没实验自动关闭；若新匹配控制展示可迁移persona-content错配失效再只重此项。

## 12981 FADE：必要隐私/遗忘强claim限制

实际[v1 3.1/3.3/4完整/5.1Table1–2/6](https://arxiv.org/html/2510.12981v1)。两分布互sample估条件对称KL、LLM每query100祖先采样不beam/topk；T2I用denoiseMSE差假设两个ELBO gap相似，非exactlikelihood。采样负值取绝对和改了有限估计量，不能与理论非负、无偏或全distributionzero无条件混用。三retain-only训练seedbaseline是实验噪声参照，不是全模型分布的最低界/安全认证。

TOFU Llama3.1-8B全data5epochs/base1e-5，LoRAr32五unlearn方法5epochs1e-4/1,5,10% forget与三seedgold。Table1/2双向NLL/拒绝和gibberish反側支持referencebased成功会漏错，但goldretain须单独重训/费用，100samples及固定prompt不证所有未知attack/参数删除/DP/真实隐私。参考模型从未见该forgetset也不等从未见真实worldknowledge。当前保原窄P，不采用FADEscore代表全局真实遗忘；不运行attack或访问全部生成内容。

全部普通最低原域已形成可核包，作者没有自签独立通过。精确日门/current/剩有界AB/six仍继续，不为本包P未知day遍全文或写Books。
