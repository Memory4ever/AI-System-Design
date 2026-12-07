# Four complete precise-delta proposals for same-sole PRE

Not SAVE/POST. R29/R34 confirmed these four gaps after necessary evidence passed. Writer actually reread current Ch24 representation/generation and prefix-reconstruction arguments; Ch17 complete loop/individual-token-depth shoulders before Normalization; Ch31 role/two-stage shoulders and next orchestration branch. Adjacent Ch16/18, Ch30/32 opening handoffs and current PROJECT_CONTEXT/LEARNING_PHILOSOPHY/WRITING_GUIDE read; Ch23/25 handoffs valid unchanged. Exact original necessary domains in EVIDENCE remain valid; no new all-appendix or implementation claim. Please same sole read complete texts and notes, then writer onsite samegap check/SAVE/fullselfread and same actualPOST.

## K. 08505 NoisyCLIP - MULTIMODAL-GENERATIVE-PARADIGMS / Ch24

Current argument reconstructs an ordered prefix into a clean-looking intermediate image for a verifier; it does not train a dedicated reader on noisy diffusion states. Insert AFTER full SoTo paragraph ending `也不证明无需预训练的生成。`, BEFORE `跨尺度生成还可先扰动text condition增加候选差异`.

评分器还可以不先把每份中间状态完整重建成图，而直接学习读取指定噪声域的latent：保持文字tower冻结，用生成轨迹中的noisy latent和配对文字训练visual reader，再据其中途分数截断较差候选，把剩余采样预算交给保留项。[NoisyCLIP的受限分支](https://arxiv.org/html/2512.08505v1#S3)把评分reader的训练支持与生成器的采样状态分开；其四通道latent还须适配到原visual encoder输入，不能把clean-image CLIP原样用于任意时刻，就假定分数仍有相同意义。噪声时间、codec/latent尺度、文字与visual版本、适配映射和候选选择规则共同定义这个接口，reader自己的对齐分数不等最终事实或画质真值。

在固定20–29噪声时段训练、相同候选集合的有限Best-of-N比较中，累计denoising steps可减少，同时接受部分外部评分损失；这不是实测整条生成墙钟减半。不同reader在图文对齐评分与干扰caption辨别上的排序也可相反，因而必须分别验筛选代理和最终任务。轨迹与标签构建、reader训练、全部中途评分、未保留候选的已花采样及最终解码都计费。换生成器、噪声域或语义目标后支持失配时，保完整Best-of-N、先重建再评分或重新训练reader，不让较早可评分批准任意采样时钟上的可靠早停。<!-- source-family:SF-2025-ARXIV-2512-08505 -->

Own global end Review note:

- `SF-2025-ARXIV-2512-08505` — Daily2025-12-11补Dec10，2+2+2=6；exact-v1 §3.2/3.3/4/5标准必要与soleR23/R25/R29有效复用，仅noisy-latent reader训练支持/时钟→候选截断消费者gap深入。保20–29支持、冻结text/训练visual、150vs300累计steps而非全墙钟、VQAScore-vR@1排序反侧及轨迹/训练/评分全费；未核实现/复现，不授语义真值或任意时钟早停。PRE/SAVE/POST据实际记录。

## L. 08506 OCCDiff - MULTIMODAL-GENERATIVE-PARADIGMS / Ch24

Current projection/gradient-consumer argument does not distinguish occupancy-query function as codec target, frozen latent prior and final mesh consumer. Insert AFTER paragraph/source marker ending `保留固定 PCA/encoder、重构导向 latent 与原独立生成目标。`, BEFORE `联合表示与生成还可以共享同一主干`.

三维生成的codec目标还可以不是点集本身，而是对连续坐标query回答occupancy的函数：先让autoencoder压缩完整形状的query–occupancy监督，partial-point encoder另供条件，decoder同时读取latent与局部点特征；随后冻结这些表示生产者，让conditional flow matching学习完整函数latent的分布。[OCCDiff的受限分支](https://arxiv.org/html/2512.08506v1#S3)改变的是表示目标和后续生成消费者的配对，不由连续函数或较平滑latent自动保证几何真值、严格full rank或缺失背面的唯一恢复。训练query坐标/标签、部分点来源、冻结边界、latent尺度和decoder必须一起保存。

单独AE重构更好，也可能在随后生成时更差：有限建筑数据对照中，点latent的AE指标较优，却输给occupancy目标的最终diffusion；增加重构项也可能以部分AE退步换最终生成改善。因此应同时验重构、条件生成与最终mesh，而不让codec榜单替下游选择。部署仍需partial-point编码、迭代latent求值、occupancy查询与mesh提取，所列diffusion内存不是完整场景预算；部分Chamfer指标也弱于点云补全基线。Query支持、采样或最终几何不合时，保点集/原codec、可信观测及独立mesh检查，不因局部重构或连续表示批准全形状保真和免费解码。<!-- source-family:SF-2025-ARXIV-2512-08506 -->

Own global end Review note:

- `SF-2025-ARXIV-2512-08506` — Daily2025-12-11补Dec10，2+1+2=5；exact-v1 III-B–E/IV/V必要与soleR23/R25/R29有效复用，仅occupancy-query AE→冻结conditional latent FM→mesh consumer目标选择gap深入。保AE与生成排序可反、partial-point条件、CD负面项与全部query/mesh提取费用；5748MB非全链，未采full-rank/真实几何/未见背面保证，未核实现/复现。PRE/SAVE/POST据实际。

## M. 08819 MIDAS/LIDAS - MODEL-TRANSFORMER-LAYER / Ch17

Current loop stack/token-depth body before Normalization is explicit recurrent weight sharing; training-time parameter+optimizer deep copies that then diverge are not described. Insert AFTER standalone `SF-2025-ARXIV-2511-08577` marker, BEFORE `## Normalization 控制什么`.

形成较深网络还可以发生在训练过程中，而不要求推理时循环共享同一组权重：先训练较浅的stack，再按阶段复制中间层或中间block的参数与optimizer状态，插入新增深度后继续训练；复制出的层此后允许独立分化。[MIDAS/LIDAS的受限分支](https://arxiv.org/html/2512.08819v1#S3)把初始化来源、增长时点与最终计算图分开，既不同于tied-loop，也不是从头训练的同深度模型只少跑几个batch。Checkpoint应保存层身份/复制映射、optimizer状态、增长阶段及cooldown，不能仅凭最终层数恢复训练历史；打印索引存在端点含糊时，不补唯一可执行的复制recipe。

这种分支还需区分block之间的功能相似与block内部的运算顺序：有限skip/swap诊断对某些block交换较稳健，反转内部层序却明显退步，不能由表征近似或交换实验推任意层可置换、模型已执行同一循环算法。相同tokens下逐步增长节省早期深度计算，但不等总FLOPs、墙钟与所有任务质量都配平；理论计算比、有限seed和逐任务反退应保留。复制/状态搬迁、阶段训练、完整最终深度推理和独立质量回归均付费，增长、顺序或预算失配时，保静态已验stack、较浅模型或明确共享权重的循环分支，不由深度组织诊断签发通用推理能力和实测净加速。<!-- source-family:SF-2025-ARXIV-2512-08819 -->

Own global end Review note:

- `SF-2025-ARXIV-2512-08819` — Daily2025-12-11补Dec10，2+1+3=6；exact-v1 §3/4/5/A1/A2/T7必要与soleR27/R34有效复用，仅训练期复制参数/optimizer后允许分化、block交换-v内部顺序gap深入。保LIDAS端点歧义、静态/增长计算比非29%墙钟与任务反退，不授任意置换或tied-loop/通用推理定理；未核代码/运行复现。PRE/SAVE/POST据实际。

## N. 08777 Norwegian fluency - TRAIN-RLHF / Ch31

Current role and verdict→generation two-stage paragraphs distinguish policy/reward/reference but do not separate pretrained target-language fluency, translated SFT load and judge discrimination-v-generation. Insert AFTER full two-stage limitation paragraph ending `生产收益保证。`, BEFORE `semantic-body-binding:SF-2026-ARXIV-2605-20863:start`.

Policy已经拥有的语言先验，也应与reward通道分开：若底座经持续预训练已会流利目标语，翻译来的SFT示范可能注入不自然表达；另一条分支只用少量指令样本建立回答格式，再从这份policy自产目标语候选，由multilingual judge选择较好回答并配合KL约束更新。[受限挪威语对照](https://arxiv.org/html/2512.08777v1#S2)中，judge能辨别目标语质量，不要求它自己生成同样流利的长回答。这个角色差异允许比较翻译示范、policy采样先验和评价监督三条路径，却不意味着从未学过目标语的policy可凭弱judge免费获得流利能力。

目标语辨别力仍须独立验证，而不因采用较弱judge就默认足够。原实验只有一个语言、有限母语者长回答比较和代理评分，流利度不等任务正确性或安全；policy采样、judge、reference与全部RL预算也未和翻译SFT逐token配平。三步陈旧的rollout不能称精确on-policy，短英文SFT、既有流利先验和KL共同约束结果。应保存底座/持续预训练身份、示范语言与制备来源、采样policy版本、judge的目标语辨别校准与更新时滞；先验、judge或质量支持不合时，保可信目标语示范、较强评价与原SFT checkpoint，不由局部胜率推弱judge普适或流利生成无需语言数据。<!-- source-family:SF-2025-ARXIV-2512-08777 -->

Own global end Review note:

- `SF-2025-ARXIV-2512-08777` — Daily2025-12-11补Dec10，2+2+2=6；exact-v1 §2/3/4/B必要与soleR26/R34有效复用，仅流利policy采样先验/翻译SFT/judge辨别-v生成能力gap深入。保NorMistral11B既有先验、1000英文样本、五annotator/100prompts、三步stale与全rollout/judge/reference预算，不采弱judge普适、零语言先验或正确/安全保证；未核实现/复现。PRE/SAVE/POST据实际。
