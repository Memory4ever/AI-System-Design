# 本日证据笔记（作者，非独立复核）

仅当前实际读过的证据；尚未做Books决定。arXiv均v1，原件为本日`RAW_html_<尾号>.gz`。未运行论文代码、未复现性能。

## 2611.23026 TPHC — 标准必要证据已读

位置：§3.1～3.4、§4.1～4.4/Tables1～3、Limitations。mHC先将TP局部输出all-reduce成单一写回，TPHC让各shard读各自stream mixture，保留局部输出供不同流混合写入。replicated流用all-gather而非all-reduce；sharded流的read/write用reduce-scatter，mapping generation仍会有集体通信。注意不是免费移除通信。sparse固定更新日程与identity initialization是最终配套，不把独立shard写回的收益全归于单组件。

质量比较：TinyLlama样式1.1B，从零训同一100B SlimPajama、seq2048/global batch2M tokens、AdamW/cosine；mHC、mHC-TFA、TPHC分别4/8/16流。Table1同N mHC4 val2.0985/TPHC4 2.0838；16流2.0885/2.0688。平均六项zero-shot mHC4 48.6/TPHC4 48.9，mHC16 49.0/TPHC16 49.7，并非每个benchmark均提高。未见主表重复seed区间，因此不能把0.3pp当可靠普遍优势。§4.3 MiniPile消融支持初始化/分组/稀疏配套，纯grouped read/write在N8反而略差，不能声称单机制独立必然提高。

系统比较Table2：H20、batch1、seq2048，torch.compile max-autotune；prefill禁CUDA graph；训练1或4 GPU/TP4。8B sharded mHC4训练411.5ms、20.66GiB，TPHC4 447.0ms、21.73GiB，TPHC16 531.0ms、27.40GiB。即增加表达性有真实step/memory成本。1.1B shard训练TPHC4从185.8ms变193.3ms，较mHC4开销27%，不能外推8B“仅9%”到所有规模。8B是成本测试，质量训练只1.1B/100B。dense Transformer分组不能直接转MoE expert parallel。SLO/concurrency不适用（训练/固定prefill微基准）。采用最小命题：TP切分可作为残差写回多样性的结构资源，但集体通信、初始化与流更新策略共同决定收益。

## 2611.22835 — 具体准入补核，标准核心局部已读

位置§II-C/D、§III、§IV-A～G、TablesI～V。完整摘要之上的具名新增反例是Django13516：两Qwen条件生成同一patch，把无条件底层flush加到write，显式wrapper.flush仍无效。官方check先write、再flush、再write，仅断言mock.called，因此write产生的旧见证可让错误/正确patch均表现(F,P,P)。reset observation后显式flush仍失败；write-only sink兼容性新增异常。对照保留原/official/Devstral修复，不把两份相同patch视为两个独立问题。§IV-E保留wrapper强引用可去掉cleanup见证；“调用处必要性”“事件归因”“显式活体操作履约”不同，简单callsite gate也会过严。新增的边界是测试见证的操作/生命周期归属，不是泛泛说tests非证明。

118 episodes/31 tasks/9异质cohort不能相加估一般发生率；Qwen3-Coder30B native FP8/DevstralSmall2 24B/L20，cohort内工具预算一致，但cohort间不同且E/F、H/I共享task。§II-C明确C输入配对token ceiling混杂已撤效力推论。§III receipt实验all122 delivered labels正确却只有95/128联合fact/scope通过，只支持有限任务判定，不代表任意completion质量。§IV-A startup-reference仅恢复reachability，不授normal correctness；pytest5262 component reversions是单一candidate因果定位，不变多个独立尝试。§IV-F人工coarse-mtime时钟只定位polling进度，不估部署频率；§IV-G更广未改测试已能拒warning patch，因此不是新工具普适优越证据。SLO、token长度、并发Not Disclosed/不适用此有限正确性实验，不采用性能数字。

目前只采用有限反例及对照边界，不声称一般诊断优势、Skill退化或生产多Agent复现；是否Books已有具体覆盖待查。root尚需确认22835补核准入及证据。

## 2611.23035 — 标准必要证据已读

v1 §2～6、§8限制，Tables1～2。Gemma4 global layer V是normalized K projection，K是V乘fixed weight后仅四分之一维RoPE；把不旋转部分的scale吸收到query，持久cache只存512 V+128 rotated K。布局640行的两个512 strided view起点0/128共享384值，不改attention kernel；不是任意K/V共享，也不是raw K/V总能只存512。实数等价不保证浮点bitwise等于stock；COMPACT只与相同变换的EMULV bit-identical，不把这个等价替换成与原stock完全相同。

原型vLLM0.33.0rc1.dev229+g3966924d5/Triton3.8/A10080GB/16-bit Gemma4-31B-it和16-bit KV，runtime hook约110额外小kernel/step。global理论1.6倍容量受page unifier/padding降成1.5，all-layer32K/64K只1.338/1.404；prefill reserve又限制admission（1.15/1.23）。15GiB pool、max16seq、eager、无prefix cache：32K最大batch3→4吞吐56→69.7 tokens/s；64K均batch2，36.3→34.8，容量节省并不自动提速。同batch step慢8.7%/4.3%。只各128step窗口，非tail SLO。graph探索一项输出检查失败，作者判invalid，不能采near-zero cost作为成熟路径。

精度432条（400GSM8K/32needle最长7.7K）greedy，COMPACT/EMULV所有答案与1264 logprob arrays bit相同；stock final答案2条改向正确，生成文本88条变。near-ceiling且FP8阳性对照未分离，因此只是no-break-found，不证明32K～64K目标长度下质量不退。FP8 default scale1.0 compact不达attention-error阈值，不授与低bit KV可叠加。

§6两A100 PD/NIXL/CPU64GiB，decode15GiB固定pool/eager/max16，持续backlog，两点median input16K/8K、output2K、random tokens/ignore_eos。tokens/work-step比1.376/1.237，实际throughput1.30/1.11且是单run、stock A/A2.7%。初run35～42% NIXL lease过期，不能授正确输出；延长lease复跑只支持capacity计数，另8条7.7K/batch1 output对EMULV完全相同。模型范围额外放宽1%后才通过，不能称1%准确。未测prefix caching、TP/speculation或>16并发，load-time folds未测，代码/records只计划发布。最小采用：模型特定代数冗余可用重叠view兑现容量，但allocator、admission、传输及浮点误差必须分层验证；不授生产benchmark、安全保证或任意模型优化。

## 2611.22191 RISA — 标准必要证据已读

v1 §3～5/Table1～3及Conclusion。明确区分存储寿命和读取计划寿命：HOT/COLD都保存exact GPU KV，grace内多步query观察仅做priority，block seed联合选page避免per-query union膨胀；后续step只复用地址，使用新query/currentKV重算分数并按同一softmax归一化。full-prefix finalization仍读全部legalKV，seed/metadata/finalization仍随history增长，故不是constant-time、非KV memory压缩，也非dense等价轨迹。预算cap只约束eligible HOT，不包括protected/recent/current/COLD，不能把cap当总read上限。每个block完成即丢该plan，后续block可重读早期冷页。

评价DreamReasoner8B、SDAR8B-chat、LLaDA2.2mini BF16/H200/32token block/每设备1请求；同权重/tokenizer/prompt/native decoder/paged kernel/CUDA graph。MAGE/LoSA是作者按paper重实现，不等官方实现复现。quality最多配置window32K（LLaDA原生128K），Dream/SDAR64/128K仅YaRN执行scaling，不能授其任务质量。Table1 Dream Hotpot F1仍39.9对dense40.2，MATH MAGE89.0高于RISA88.8，不能称所有任务最优。

主per-request budget sweep回放dense denoising trajectory、固定512输出，使step数相同，隔离attention execution，但不是所有自然解码E2E。Dream32K request1.36倍；128K2.67倍仅超配置执行。另native book-prefixed MATH500只48配对题/model才包含自然长度变化，不能把matchedKL或dense-state局部KL当质量保证。Attention profile纳selection/indices/merge/cache/finalization，非直接HBM counter；重复sample/CI不足不推普遍。恢复消融同近read预算COLD改HOT或不恢复时KL明显恶化；每step reselection同read略增保真却更慢，cap在Dream16K未绑定，在SDAR绑定，因此三部件并非同一收益。HOT/COLD及scratch令峰值内存高于dense；64block speedup较低。SLO、服务concurrency>1无证据。最小采用是“历史保留与重复读取可以分责”的block-diffusion替代执行分支，不授内存压缩/无损/生产tail保证。未实跑代码。

root独立核明确数值口径冲突：摘要称32K attention2.67×，正文§5.2为2.32×，Table2的32K request1.36×、128K超配置request2.67×。本文不复制摘要attention数字，不扩全文猜解释；数值冲突与无损/质量边界分别保留，机制判断不依赖该有争议倍率。

## 2611.21925 DNeo — 标准必要证据已读

v1 §3～5/Table2～7。MoFA按层scalar混合相同hidden coordinate，避免dense跨coordinate投影；不意味着dense表达能力不足（后者含restricted特例），是有限训练的归纳偏置。Masked positions对全部已拒postfix的target states做额外cross-attention，拒绝特征只作KV不作预测/提交，不能当target已接受的前缀；target原verify采样规则仍负责lossless保证。Rejection memory使轮间串行依赖，需on-policy speculative rollout训练避免train-test mismatch。Prefix-only删masked self-attention依赖causal head与2tap卷积补局部依赖，不是所有parallel draft可直接删self-attn。选首层+后半层是受测目标的经验protocol，softmax scalar不授普遍layer语义重要性。

主实验固定Qwen3-4B target、LlamaNemotron posttraining prompt、每prompt4 rollouts/1024 cap/thinking、同data/loss/训练预算；full1.6M rollouts，消融100K、encoder50K。H100/SGLang、draft block16，batch1主latency、batch1/4/16/32/64吞吐，6个math/code/knowledge/chat benchmark；precision、实际输入/输出长度分布、SLO/系统尾部Not Disclosed于已读核心，不补造。EAGLE3使用official weights不是与parallel arms同预算训练，不能把全部方法比较宣称纯architecture因果。

Temp1 DNeo受测更快；Temp0 GPQA和MTBench不及DFlash，causal head overhead与TPF取舍明确。SGLang B64 DNeo10324对AR10335 tokens/s近parity，不是高并发持续speedup；Transformers分支吞吐更大相对比不能混为SGLang同倍率。Independent subtractive Table4非累积消融，MoFA/conv/rejection/head各作用不等可加总；restricted diagonal encoder2.517近MoFA2.526，支持coordinate mixing局部解释，不证明任意target训练普遍损害。Rejection cross-attention3.112 TPF高于fusion+memory3.078/无memory2.923，但固定单目标、有限rollout未见多seedCI，不能定义普遍最佳记忆。采用最小命题是draft feature结构、拒绝proposal状态和选层可改变acceptance/overhead边界，仍需target验证与真实并发测量。未核代码或GPU复现。

## 2611.23218 — 设计反证受影响域深入已读，有限采用

精确v1 §3～5/Tables1～4及Limitations。Qwen2.5-7B/Llama3.1-8B Instruct、4bit NF4、English/greedy；识别60question×两style/128max_new，heldout80 question/8protectedpair无trait-pair重叠。zero query-head o_proj input所有生成位置，先验证KL非零/文本改变防失效hook。以layer-matched10随机draw而非单次随机为null。source specification reference空间/average set/head-set定义不清，作者实施两reference reading与自己64token cap且未对原实现验证，不能宣严格复现反驳原论文全部实现。

相关ρ≈-.95/-.768初看是length confound，但四prompt干预（DA/CoT/verbose/terse）在固定prompt内否定纯length：terse length只解释1%，prompt arm总解释64%；这不自动识别“bias”，terse label与group-token几乎共线且label部分按group词定义。prompt wording/position/format一起变，故64%不隔离具体prompt属性。CoT被截长、无全标签分母，干预也只单个generative judge-labelled方法，不把其关联结论外推所有minimalpair attribution。

Table3 stored set无改善，另reference某arm显著朝更unfair而非简单null；Llama final-reference31% unclassifiable，表面改善需排除为breakage，不能当debias。Complement positive control证明同pipeline可测refusal改变，但不证明唯一bias circuit，random-band rate-level证据两模型不完全一致，item-level对照才支撑有限方向。单个author annotation、250char窗口、只80/60小人口和量化影响未验限制结论；文中§3.1写0.907 agreement但Table1/Limitations写0.867，未解决的数值口径不用于采用。也不把“所有统计都可靠”作为前提：这里只保留原文可复查的干预/构造边界，不采用其泛化或完整公平率主张。最小采用是显式alternative-control高相关不足识别混杂成因，需破坏耦合的干预、matched null/positive control与degeneracy分母；不否认模型bias存在或bias可定位。未核代码/独立重实现/复现。

## 2611.23197 — 标准主机制已读，AppendixD具名纠错核验待完

v1 §2～6，BBC只在选定层限制过去segment仅通过boundary carrier可读，其他层/residual仍可能携带完整历史，不是全模型只依赖压缩边界。CC penalize相邻hidden变化，包含缩scale与smoothness而不是纯概念压缩。固定维度/频谱cutoff/精度下的code界不是直接优化Kolmogorov复杂度，也不证明概念充分。§5 multiplicity-corrected boundary attention在固定query/共享线性K/V/无dropout/敏感度和value有界且segment path energy趋零时误差趋零，不直接认证未加multiplicity correction的BBC mask或有RoPE模型。

GPT2small/medium FineWebEdu，1B sampled训练/1M同分布holdout，baseline先sweepLR后固定，BBC/CC在100M选hyper、300M/1B验证，通常三seed；BBC偏早层/CC偏晚是经验层深分工，不是普遍语义层论。same-density sliding/random及random carrier控制支持非单由sparsity，CC相对scale/roughness/cosine/CC2配套消融支持有限bias；20B仅单seed且中间checkpoint BBC+CC可落后BBC，后来adaptive dropout为额外策略，不把所有曲线统称持续胜。Pythia410M/RoPE1B复用GPT2medium hyper只支持局部跨position机制，不授frontier quality/加速。hardware/precision/latency/SLO在已读主核Not Disclosed，不补造。

AppendixD真实纠错：若PAD==EOS、DataCollator按tokenid mask所有PAD则连EOS也去loss；作者引用官方commit修复后Llama3.2-1B/NL-RX-SYNTH NTP从62.35到86.2，STP84.35到86.31，说明旧相对差距受标签mask混杂。不同PAD/EOS模型不受该问题；mask末2token的robustness仅preliminary、更多mask不成立。精确commit已请求，原件到达后只核该diff，不重全repo/旧paper；当前不将该纠错称本地复现/独立已证，更不因此推翻BBC/CC主表。

官方纠错原件后到：`RAW_jepafix.gz`为GitHub API精确commit `1c07b44fa2b0408a064be0ffc7816b5281384d7f`。实际diff在finetune.py/stp.py新增`--use_default_data_collator`，为true才用default_data_collator，否则仍保DataCollatorForLanguageModeling；这是提供opt-in修正路径，不是上游默认全修。没有run log/config证明论文复跑启用了该flag，因此只采“labels必须保EOS训练信号、baseline相对收益需核collator”的有限边界，论文accuracy仍作者自报，不授完整修复生效或本地复现。

## 2611.22766 StitchRAG — 标准必要证据已读

v1 §3/4 Tables1～6/Limitations。utility由yes/no relevance概率乘log-retention减quadratic length proxy，不是真实hardware端到端最优；固定passage长度/凹目标假设下解α，不能转任意长短或batch。AR answer候选+TFIDF hybrid anchors保原句、diffusion仅填句间mask不改原tokens，确实有verbatim保护，但新增连接仍可能暗示错误关系，冻结字符不等证据语义保真。AR stitch baseline不等同同样受约束的最强双向infilling算法，不能推autoregressive天生不能做约束编辑。

FlashRAG/E5basev2/2018Wiki、Llama3-8B-instruct生成、LLaDA stitch、A100，5个QA数据各随机500；compression baseline设75%而本方法均值72.29%，近预算非逐项严格等token/compute。iterative baselines最多3轮共9passages，与single retrieval协议不完全同，所以不把不同协议主表直接归因单stage。dynamic vs fixed与anchor/stitch消融支持局部QA质量，Table4 no-stitch Hotpot42.7F1至43.4、NQ50.9至53.3，但部分数据其他method更好。无多seedCI，不能因微增宣布稳健普优。latency只100Hotpot、mean/std、慢于BaseRAG和SelfRAG、快于IRCoT/DRAG，额外relevance/anchor calls+diffusion准备必须计费，不以压上下文/parallel就称总体降本。precision/服务并发/SLO/input-output长度Not Disclosed于核心，不引用1.3内部remasking微benchmark为全链提速。采用限定为动态预算/保护原句/填缝的质量与额外成本分责，不支持全语义无幻觉保证。未核artifact或复现。
