# 第三批标准必要证据

原件备份NECESSARY_BATCH3_RAW.json从article起至bibliography前，保MathML alttext；备份前一次误在TOC References截断仅394–1182字，已最小定位并重抽，有正文长度/标题与section正控，不以错误短文本作证据。保存不等已读；以下逐项写实际停点。root另own11761/11299/12062必要域，作者不重复Methods。

## 2611.12864v1 Persona Generalization — 标准必要主文完成

2+1+2=5。实际读§2–3.4及§5，含原probit/continuitycorrection式与全部直接反侧、五model/14pair说明；未遍55页附件/代码。SFT人为构造unsafe/sycophantpersona，各domainpersona-independentprompts；三个连续blockchunk与full/LoRArank/weightdecay、ID学习强度关系不同，activationsteering层序不复现同depthslope。Qwen3.6-27B-FP8 judge，unsafe另GPT4ojudge核；≥25%degenerate的evaluation被排除，不能把其人口外推全输出。

支持：同trainablelayer集合改变常规超参多沿同一probitline，换更新位置可改所测unsafe ID/OOD关系；泛化较弱可能只是ID没学会，所以要在相当IDelicitation比较。反侧：pooled R²高不等跨模型精准预测，unsafe leave-one-model-out median仅.67、model/domain例外；sycophancy top/bottom近同line，unsafe低ID/截距也不能只看slope。作者未解释为何weightupdate与activationsteering深度趋势不同，不能把相关层或rank当已核因果mechanism/通用安全recipe。主文未给完整runseed/CI与totalcompute，不补造；未复现。若采用固定ID点改善精确数字，需定点AppendixL，不以当前主文替代；当前只保上述局部定性，标准证据已足，Books具体比较尚未作。

## 2611.12501v1 Translation grouping — 标准必要完成

2+2+2=6。实际全核心§2–4、§5/Limitations，含Table1–2、Eq1–4和CosyVoice直接反侧；不遍stream/prompt/wordtiming附件。十talk探索与预选20talk确认EnglishGerman、同StreamAttcheckpoint两种audiohistory；固定的是每种translation自己已保存text与availability，不是两translator文字相同。timer由oldestpending触发、busyTTS不改变groupmembership，endofstream提早释放；completion为sum音频duration+playbackidle-source，不等首音延时，w非总latency硬界。

固定backend内grouping改变两translator完成差额，XTTS与Piper方向相反但mean排序未反转；跨backend voice/frontend/hardware不同不能归架构。bootstrap按talk成对给sourcevariation，非所有合成随机；先选后看的其他bufferpolicy是探索。CosyVoice continuing短block里pairedwaveform相同、19/20延后，但blockcontext/voice/backend混不能只归persistence。loading/warmup/logging/存储与线上翻译共运行反馈/设备竞争不在replay账；原ASR/alignment不是human听感/翻译quality，短音频可能漏内容，paper未做人类充分性验证。故只采用“输入grouping是speech timing比较身份的一部分”，不把短音频/较早完成当质量保持或生产SLO。若报告跨机绝对速度须另核AppendixA具体硬件；当前不作该主张。未复现，具体Books比较待作。

## 2611.12538v1 LanguageDefaults — 标准必要完成

2+1+2=5。实际读§3–6及Limitations，包括patch Eq2–4/SAE Eq5–10和Table1直接反侧，不追无关全部附件。三个base模型Gemma3-4B/Qwen3.5-9B/Llama3.1-8B；FLORES多parallel成功/失败阈值筛contrast，Belebele与FLORES共享material，不是完全独立内容replication。只patch prompt末固定template token的单层residual，不是全网络locate；matched/shuffled/mean/mean_diff区content-specific与shared signal，但mean_diff是add，前三replacement，不能把所有差额都当同类因果方向。

主测支持英语flip前导、紧邻content可转移、late目标语言区分的局部顺序；xCOMET选择样本有语言偏差，chrF surface与xCOMET adequacy会排序不同；sistertarget本来只能少量flip，Kashmiri弱baseline/判别器饱和例外。SAE sparse可读/可操纵分开：Gemma稀疏字典部分不重现denseflip，但不能证明不存在任何sparse机制；Qwen/Llama重建fidelity更低，尤其Llama未作同级sparseflip结论。读出/patchstate中信息可用不等该层执行了全部底层计算，null不证明模型无信号，也不授模型“用英文思考”或普遍one-layer定律。主文未核完整硬件/吞吐，不作性能主张，未复现。标准证据支持该donor-control/局部instrument边界，Books具体比较待作。

## 2611.12628v1 Romanized Nepali — 标准必要完成

2+1+2=5。实际读精确HTML §3–7，含Eq1 pooled-byte denominator、Table3–10与直接限制；未扩所有Appendix/代码。三2–3B base家族/补充8B同tokenizer，9K训练/500valid/1Ktest、每家族三seed，QLoRA同recipe未permodel调优，单T4 NF4/fp16。当前Unsloth不同模型保不量化modules不同，一次跨软件环境复核只覆盖一adapter；不授全部实现重现，作者脚本重算不是我们复现。

支持局部选择反侧：最低fertility模型不最优、byte-normalized参考likelihood清楚分离Llama/Qwen但greedy overlap不能分离；同tokenizer8B的BPB优势仅部分反映于生成。不能据此归因tokenizer/规模因果，家族的data/非embedding容量/架构/distillation并变，fertility仅2.72–3.00窄区间。R1/R2/R3 romanization变化本身影响fertility约等tokenizer差异；lowercase合11字母组并抹contrast、文本无自然拼写变化，不外推真实RomanizedNepali。

配对item bootstrap条件于训练seeds，Welch seed区间条件于test，二者都不联合覆盖；仅三seed且Qwen发散排除规则在看test后定、checkpointsteps未全保留。greedy最多256token/repetitionpenalty1.1，与teacherforced参考前缀不是同一问题；单reference自动overlap非人类充分性，9–12%references长于generationcap，BERTScore encoder未对该语言验证、Englishflag词表用testreferences筛过。zeroshot未明确要求输出romanized，gain按prompt翻转主要混languagechoice，不称模型plasticity机制。数据Alpaca翻译来源/许可不全，backtranslation有meaningerror、少量output跨split重复。标准证据支持上述localproxy失配与统计边界已足，Books具体比较尚待；不为了一个局部语言实验重读长附件。

## 前10个已成必要项：实际Books比较（拟8NC/2Only，待root独核）

以下作者实际读了各列具体正文和前后段，不重Methods；只判断本次拟保留的长期命题，不声称现书已包含整份新实现。没有新正文写位/PRE，也不为产生diff强造gap。

| 家族 | 拟处置/owner | 实际承载与本次采用边界 |
| --- | --- | --- |
| 11761 BridgeKV | 已有覆盖 INFER-KV-CACHE Ch45:169–179 | 原文已明确sourceKV→learnedtranslator→frozen target continuation；绑定checkpoint/tokenizer/layer/layout/context/precision，translation+transfer+assembly与原生prefill/质量gate共同验。新实测/仿真范围留报告，不把大modelprefill/小modeldecode新数值改成长程兼容保证。 |
| 12062 Hybrid Translation | 已有覆盖 INFER-KV-CACHE Ch45:152、169–183 | 原文保producer身份、有界重放不等完整状态、FA/REC/Conv组合及suffixcontinuation质量；低stateerror不保证续写、转换非native。当前MLA/tokenindexer/copy-replay实现细节留报告，不声称现书已实现其plugin；长期采用限多对象身份与正确consumer恢复资格。 |
| 11299 EASE-KV | 已有覆盖 INFER-KV-CACHE Ch45:169–181，Ch5:49/103–109为读出分责交接 | 原书转换须质量gate、state重建误差不等continuation；表示可读不等实际使用、受控patch不定位完整计算已明确。本次只保encoding/映射/消费不同权限，不把oracleallocation或弱learnedpolicy性能当新通用recipe；三诊断局部结果留报告。 |
| 12538 LanguageDefaults | 已有覆盖 WORLDVIEW-REPRESENTATION Ch5:49、101–109 | 实际正文已要求排entity/format捷径、不同donor/错位置/置换controls，statepatch改变输出不定位构造/读出完整circuit，也不等事实纠错。英语flip/SAEfidelity是本次base模型局部证据，不给通用层序定律另造长期owner。 |
| 12628 Romanized Nepali | 已有覆盖 MODEL-TOKENIZER Ch11:132–156；Ch20:82/153为生成消费交接 | 已分objective/search/corpus/下游contract，低fertility不授覆盖/精度，Unicode normalization与原文曝光非token数；Ch20明确greedy局部最大不保任务质量、goldprefix参考统计不自动迁自生成prefix。仅采用这些受控比较条件，不把本地三家族排名或BPB差额作为tokenizer因果/语言部署recipe。 |
| 12464 Phrase-Level | 已有覆盖 INFER-SPECULATIVE-DECODING Ch48:54–83/261 | 任意已知候选串交target并行逐前缀核、只commit连续acceptedprefix，target持最终分布；learned/ngram可作proposal。新phrase-vocab head本身留报告，不能声称书已有其全部tokenexpansion；采用限proposal表示/来源变了不移交target权限，greedy结论不签随机exactness。 |
| 12240 PruneDon’tMerge | 已有覆盖 MODEL-MOE Ch21:333–337/427–434 | 现书直接分格式变化与内容goldcontainment；同mask/TopK替代与gate归一另验，utility/支持/完整性、领域与一般输入分别验，近PPL不认证无损/速度。新生产rubric/per-language结果留报告，不重复写25%通用阈值或把gate×均分当内容因果。 |
| 12763 PORT | 已有覆盖 TRAIN-DPO Ch34:192–197 | token权重改变rewardcredit/KLgeometry；pairlabel/weightpolicy/reduction/optimizer分责及swapinvariance/weightstability/likelihood/KL/行为gate和额外forward费用已在正文。采用仅此前向proxy仍须资格验核，PORT特定CDF配方/未闭指数冲突不进入书，不声称既有正文已证明它。 |
| 12864 Persona | 仅报告 | 实际读Ch30:205–216，已有同base/recipe独立layer更新支集、ID选最好与搜索预算/retain回归限制。新probitline/unsafe层序是有限行为诊断，跨model/domain/activationsteering反侧和未解释底层机制禁止变成普遍layer安全recipe；当前不修正既有更新支集机制，不伪称所有probit结论已覆盖。 |
| 12501 Text Grouping | 仅报告 | 实际读Ch24:100–120与相关chunk/state段；已有speech表示、history/stop/波形与质量/全成本分责。本次新增离线replay的grouping敏感性属于该协议比较上下文，尚无等质线上deadline/竞争闭环，不把timer局部完成差额变成通用TTS架构选择；不伪称现书已含其整个replay实验。 |
