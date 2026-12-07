# Daily Research — 2026-11-03

**规范：** V3
**窗口：** 2026-11-02 ～ 2026-11-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-05T05:14:04+08:00

## 1. 结论

发现范围冻结于C1–C5模型/多模态/训练推理/平台/Agent主题切片，未继承他日或旧Weekly。180份定向完整题摘经独立准入复核，147候选/33排除；142项必要核心、评价与直接反侧均独核通过，5项按低分关闭。116家族整合并actualPOST通过，26家族具体已有覆盖。每日14源均记录实际入口/停止，五个外部限制精确隔离，不算正面覆盖；研究、Books普通层与独立DAY已闭，完成不等于全部论文主张成立或互联网无遗漏。

主要长期变化是几条具体接口被收紧：[Flide](https://arxiv.org/html/2610.42148v1)把共享trunk的branch执行延伸到GDN递归矩阵与conv窗口，不能只加Attention mask；[Fair Cast](https://arxiv.org/html/2610.41073v1)表明两个已舍入副本的ratio看不见master lag，修复须联动导出与served-loss，且去lag可能损失正则；[SimuGuard](https://arxiv.org/html/2610.41857v1)要求physics-step执行/solver状态与evaluator读数一起重放，artifact窗口干预不等根因修好。其他条目按具体机制、反证与现有核心逐项处置，不把局部指标、roofline、proxy或演示升为普遍净速、安全和生产能力。

## 2. 来源覆盖

只执行每日14项及本日实际触发的原件恢复，未扫Weekly。下表自包含实际停止范围；原始请求/列表和精确恢复链见[本日canonical](../_sources/daily-20261103/RESEARCH.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)本次可见Nov3工程/Nov2 LifeVal/Oct29邻接；LifeVal官方Blog完整核心，任务覆盖/WTP不足新机制，N。 | 已检查 | PDF封面Nov3不替Nov2纸稿公开；不影响Blog贡献排除。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)本窗FlashProve官方published Nov2；Blog完整核心、技术报告前3页、精确初始README/PDF与有限release/events已恢复。 | 受阻 | 同正文Oct30初始commit具体早稿信号但非public日期；首次公开/Nov2实际增量未界定，隔离该家族。 |
| SRC-GOOGLE-AI | [Research Blog](https://research.google/blog/)实际至Oct27；DeepMind当前Nov科学应用暂缓/Oct模型项；[Pubs](https://research.google/pubs/)首3页仅年份，辅助本日查询未恢复确定日组。 | 受阻 | Pubs目标日目录不全；不能以辅助无结果宣称Nov2零项。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)动态目录未暴露日字段；[Blog](https://ai.meta.com/blog/)首10最新可见Jul27、Next与排序不足日级证明；本日辅助查询未获确定原件。 | 受阻 | 无法恢复本窗日级目录；不声称全站零命中。 |
| SRC-QWEN | [官方入口](https://qwen.ai/)实际type=qwen_ai、language=en-US/zh-CN各40；Research page_config research.research-list不含language、60项至Dec2025，language变体500。 | 受阻 | 当前暴露目录陈旧，不能据此证明Nov2无研究。 |
| SRC-DEEPSEEK | [主页/Research](https://www.deepseek.com/)及News实际最新Sep10/Research Jun24，目标切片邻接越窗停止。 | 已检查 | 无；只限本次暴露入口。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)Nov3/Oct24实际邻接与技术Blog Oct24，均不落Nov2。 | 已检查 | 无；未扫描机构全史。 |
| SRC-TENCENT-HUNYUAN | [Research首查](https://hunyuan.tencent.com/research)6893-byte shell；实际浏览器创建失败，CUA surfaces为空/Mac锁屏，按合同Stop未绕隐藏API。 | 受阻 | 必需真实“全部”UI不可达；人工解锁/可用浏览器或官方同日列表后定点恢复，不作零项。 |
| SRC-ZAI | [官方Research](https://www.zhipuai.cn/zh/research)首15项按日期至Aug26，已越窗停止。 | 已检查 | 无；未泛扫GitHub。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)p1/13最新Oct25；Blog五组foundation/visual/audio/aiinfra/frontier分别至Jun23/Jul31/Aug5/2025Aug14/Jul7，实际分组停止。 | 已检查 | 无；AIforScience未绕入。 |
| SRC-BAIDU-ERNIE | [中文Blog](https://ernie.baidu.com/blog/zh/)首10最新May9，越窗停止。 | 已检查 | 无。 |
| SRC-XIAOMI-MIMO | [主页Paper/Blog](https://mimo.xiaomi.com/)Paper8最新Jun29；Blog15标题与25条body/API，frontend实际路由frontmatter定点日期：tool Sep27、code Jun10、1000tps Jun8、infer May30等。 | 已检查 | model pages未披日期，不把页面存在称Nov2新事件；仅本次有界目录。 |
| SRC-MINIMAX | [英/中文Blog](https://www.minimax.io/blog)14/15项最新Oct19/22；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)Oct29→Sep19十条已越窗停止。 | 已检查 | 无。 |
| SRC-ARXIV | 官方Mon2日组12分类按模型/系统/多模态/Agent主题导航：CL86/AI186/LG198/CV102/DC16/RO72/AR2/PL1/OS无/PF2/IR22/MA11为导航规模非新贡献数；实际180完整AB即判147K/33N，当前声明轻检/exactv1；详见C1–C5。 | 已检查 | 准入冻结；142必要Source独核全闭、5低分关闭；无Source/Books普通待办；宽导航不授全分类召回。 |

## 3. 候选与判断

日期均据Mon2官方公开日组与唯一v1身份，不以Submitted日期替public。原来潜K的ATI/RoboArchitect因定点核心不符合准入改N，原因保留canonical；不是按后续工作量缩池。全147家族如下，精确证据与未完成层分别表述。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Flide](https://arxiv.org/html/2610.42148v1) | 2026-11-02 | 混合 Attention/GDN 状态的精确分支执行；2+2+3=7 | 深入完成 | 整合 `INFER-SGLANG`（[实际正文](../../../../books/part-05-inference-system/51-sglang.md)，actualPOST通过） |
| [Subquadratic Attention with a Hierarchical Tree-Structured Indexer](https://arxiv.org/html/2610.42112v1) | 2026-11-02 | 树层间选择误差与检索成本共同限制长窗；2+2+3=7 | 深入完成 | 整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过） |
| [RangeSWA](https://arxiv.org/html/2610.42084v1) | 2026-11-02 | 连续 DLM 的长窗裁剪同时改变 conditioning mass 与远程访问；2+1+2=5 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过） |
| [CRoS](https://arxiv.org/html/2610.42054v1) | 2026-11-02 | 用内容保留的步骤乱序降低 causality reward 信息损失混杂；2+1+2=5 | 深入完成 | 整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过） |
| [Simple Features Beat Most AI Control Monitors](https://arxiv.org/html/2610.41713v1) | 2026-11-02 | 作者/题目与无效 backdoor 标签可污染 monitor 评价；3+2+3=8 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [Fair Cast](https://arxiv.org/html/2610.41073v1) | 2026-11-02 | 共同 bf16 舍入可掩盖 master–served lag，修复须同时处理导出和 loss 副本；3+2+3=8 | 深入完成 | 整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过） |
| [DecisionRank: On-Policy Distillation for Decision-Model Rerankers](https://arxiv.org/html/2610.42128v1) | 2026-11-02 | 生成teacher的list顺序与student首位scores错位→student排名转换item序列让teacher条件监督→核验OPD可对齐不同输出坐标，不因小胜大准入。；2+1+2=5 | 深入完成 | 整合 `AGENT-RAG`（[实际正文](../../../../books/part-07-agent/76-rag.md)，actualPOST通过） |
| [Asynchronous Flow Map Language Models](https://arxiv.org/html/2610.42018v1) | 2026-11-02 | one-step并行看似无预测次序→tokenwise异步flow/schedule蒸馏→核验次序能否被内化到单次hidden计算。；2+1+2=5 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过） |
| [Peeling the Matryoshka: Extracting Ontological Structure from Retrieval Embeddings](https://arxiv.org/html/2610.41785v1) | 2026-11-02 | MRL前缀作coarse检索不必含ontology→prefix长度对goldgranularity及shuffle/reverse控制→核验预训练表示可解码的层级与跨域边界。；2+1+2=5 | 深入完成 | 整合 `MODEL-EMBEDDING`（[实际正文](../../../../books/part-02-model/12-embedding.md)，actualPOST通过） |
| [Stepwise-Querying: Distilling Reasoning without Access to Teacher Chain-of-Thought](https://arxiv.org/html/2610.41769v1) | 2026-11-02 | 黑盒无teacherCoT→分步外部query生成SFT数据、错误终答内仍有有效步骤→局部supervision采集替代，非新SFT算法；低分关闭须核身份日期/不采用边界。；1+1+2=4 | 已关闭 | 仅报告：局部证据不进一步采用，关闭依据见canonical |
| [GraphNIAH: A Benchmark for Long-Context Reasoning over Real-World Graphs](https://arxiv.org/html/2610.41704v1) | 2026-11-02 | 单needle/简单链不足验关系搜索→postcutoff citation图的可核multi-path任务与深度退化→不能由全事实在窗推得能完成长路径推理。；2+1+2=5 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过） |
| [When Steering Shifts Discourse: Identifying and Intervening on Discourse-Level Changes due to Activation Steering in LLMs](https://arxiv.org/html/2610.41661v1) | 2026-11-02 | PPL难看出steering副作用→discourse维度偏移与补偿向量→核验目标行为与语言风格能否分别控制。；2+1+2=5 | 标准完成 | 已有覆盖 `TRAIN-RLHF`（[实际核心](../../../../books/part-04-training-system/31-rlhf.md)，具体NC独核通过） |
| [Saidzoda-Tajik-LFM-2.6B: Adapting a 2.6B Hybrid Model to Tajik Tool Calling, and What Continued Pretraining Takes Away](https://arxiv.org/html/2610.41576v1) | 2026-11-02 | 本地CPT可能保原toolskill→每个CPTcheckpoint工具归零且lenientparser分出格式/skill损失→仅一适配配方的边界，不提升为普遍CPT规律；低分关闭。；1+1+2=4 | 已关闭 | 仅报告：局部证据不进一步采用，关闭依据见canonical |
| [BYOD: Build Your Own DLM - Efficient Autoregressive-to-Diffusion Language Model Conversion](https://arxiv.org/html/2610.41574v1) | 2026-11-02 | AR→DLM常需全参训练→frozenbase4.1–5.8%LoRA在受限预算可生成且有低NFE质量缺口→核验转换可行性与生成质量分开。；2+1+2=5 | 标准完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际核心](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，具体NC独核通过） |
| [KV-Cache Patching: Tracing How and Where Fine-Tuned Behaviors Arise](https://arxiv.org/html/2610.41480v1) | 2026-11-02 | finetune行为常被归于decode权重→双向cachepatch可转移/去除行为并集中template位置→核验KV承载适配行为与跨artifactcache兼容边界。；2+2+2=6 | 深入完成 | 整合 `MODEL-KV-CACHE`（[实际正文](../../../../books/part-02-model/19-kv-cache.md)，actualPOST通过） |
| [BlindToChange: AI Agents Can Find Changes When Asked But Do They Look When Needed?](https://arxiv.org/html/2610.41435v1) | 2026-11-02 | 能被提醒查新不等主动发现变化→同事件显式/隐式需求配对与searchtrace→评价须拆检索能力与验证旧假设的启动。；2+1+2=5 | 深入完成 | 整合 `AGENT-TOOL-CALLING`（[实际正文](../../../../books/part-07-agent/78-tool-calling.md)，actualPOST通过） |
| [From Transcription to Reformulation: Defining and Benchmarking Grounded Generative Speech Recognition](https://arxiv.org/html/2610.41292v1) | 2026-11-02 | 单reference WER把合法改写当错→grounding×reformulation层级与人工检验的评价→核验speech忠实与可读生成可冲突，不只新ASR榜。；2+1+2=5 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过） |
| [In-Model Context Compression with Agentic Soft Tokens for Long-Horizon LLM Agents](https://arxiv.org/html/2610.41291v1) | 2026-11-02 | 外部hardsummary可能不合reader→hybridGDN原生吸收状态作softtoken、精确值另保hard→核验layer/轨迹状态消费及实际成功成本。；2+2+2=6 | 深入完成 | 整合 `AGENT-CONTEXT`（[实际正文](../../../../books/part-07-agent/75-context.md)，actualPOST通过） |
| [TraceSpec: Understanding and Improving Speculative Decoding for LLM Agents](https://arxiv.org/html/2610.41177v1) | 2026-11-02 | 总acceptance随长度升不等lateaction更易draft→matchedphase逆趋势和固定budget自适应监督→重估Agent speculation训练/评价单位。；2+2+2=6 | 深入完成 | 整合 `INFER-SPECULATIVE-DECODING`（[实际正文](../../../../books/part-05-inference-system/48-speculative-decoding.md)，actualPOST通过） |
| [HyperRepair: Recovering Forgotten General Capabilities of Fine-Tuned Language Models](https://arxiv.org/html/2610.41147v1) | 2026-11-02 | 恢复能力常需targetdomain再训→activationfingerprint→hypernetwork生成带gate的sidenet→核验共享base跨适配修复边界。；2+1+2=5 | 深入完成 | 整合 `TRAIN-SFT`（[实际正文](../../../../books/part-04-training-system/29-sft.md)，actualPOST通过） |
| [Language Models Show Conformity Bias in RAG: When the Majority Endorses a Poisoned Claim](https://arxiv.org/html/2610.41012v1) | 2026-11-02 | 互相同意retrievedpoison可能改变检测→固定200题1/6与6/1毒多数配对→仅Gemma12B局部新证据，未新防御或通用信任机制；低分关闭。；1+1+2=4 | 已关闭 | 仅报告：局部证据不进一步采用，关闭依据见canonical |
| [Fewer Heads, Fewer Memories: Pruning Redundant Attention Heads Suppresses Verbatim Memorisation](https://arxiv.org/html/2610.40974v1) | 2026-11-02 | task冗余头可能仍承载逐字记忆→按任务冗余prune后memorizedsequence减少→核验下游保真/泄漏的可分取舍。；2+1+2=5 | 深入完成 | 整合 `MODEL-MULTI-HEAD-ATTENTION`（[实际正文](../../../../books/part-02-model/15-multi-head-attention.md)，actualPOST通过） |
| [Better Retrievers, Worse Labels: How Incomplete Relevance Judgments Distort Abstention Evaluation in Conversational RAG](https://arxiv.org/html/2610.40966v1) | 2026-11-02 | 无golddoc被当context不可答→更强retriever反而找出未标支持造成排名/abstention失真→contentlabel须独立于goldpresence。；3+2+3=8 | 深入完成 | 整合 `AGENT-RAG`（[实际正文](../../../../books/part-07-agent/76-rag.md)，actualPOST通过） |
| [Adaptive Personalization Under Preference Epistemic Uncertainty](https://arxiv.org/html/2610.40930v1) | 2026-11-02 | 能选择适当策略不等能生成该策略→recognition-generation分测与stateconditional训练→核验preference旧事实的使用/澄清边界。；2+1+2=5 | 深入完成 | 整合 `AGENT-MEMORY`（[实际正文](../../../../books/part-07-agent/77-memory.md)，actualPOST通过） |
| [CoFiBreak: A Coarse-to-Fine Diversity Reward for Effective Multi-Turn Jailbreak](https://arxiv.org/html/2610.40926v1) | 2026-11-02 | ASR单奖使redteam多样性崩→去intent的coarse/finediversity且有效性阈值门→核验语义覆盖/攻效与训练部署成本的分责。；2+1+2=5 | 深入完成 | 整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过） |
| [The Generative Gap Between Speculative Drafter and Continuous Diffusion Language Model](https://arxiv.org/html/2610.40847v1) | 2026-11-02 | verifier支持的draft不能直接当standalone生成器→matchedscratchbudget去verification并比较Markov/RNN/CDLM→核验记忆与迭代修订贡献不能由原榜外推。；2+1+2=5 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过） |
| [Li$^{2}$SAO: Lifting Light Single-Rollout Asynchronous RL Optimization via Group-Relative Actor-Critic Bootstrapping](https://arxiv.org/html/2610.40726v1) | 2026-11-02 | 单rolloutasync可避免等组却遇冷critic→先grouprelativebootstrapactor/critic再切GAE→核验冷启动与异步稳定的共存设计。；2+2+2=6 | 深入完成 | 整合 `TRAIN-PPO`（[实际正文](../../../../books/part-04-training-system/32-ppo.md)，actualPOST通过） |
| [Less Loss, Fixed Weights: Logit Corrections for Forgetting](https://arxiv.org/html/2610.42000v1) | 2026-11-02 | logitbias/temperature回收loss可能被误认forget原因→随机损坏无预植偏差也回29%→核验修复幅度与原始成因可识别性分开。；2+1+2=5 | 深入完成 | 整合 `TRAIN-SFT`（[实际正文](../../../../books/part-04-training-system/29-sft.md)，actualPOST通过） |
| [DAMI: Dual-Axis Memory Initialization for Enhanced Long-Context Retrieval in Gated Linear Attention](https://arxiv.org/html/2610.41994v1) | 2026-11-02 | 训练后gate仍依赖init→timescale×input sensitivity双轴初始化及activationcalibration→核验finite-state检索与LM性能边界。；2+1+2=5 | 深入完成 | 整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过） |
| [Completeness and Cost of Retrieval Structures for Multi-Tool Requests in LLM Agents](https://arxiv.org/html/2610.41905v1) | 2026-11-02 | 单tool recall不证整请求可执行→cardinality分层completeness排名反转+call/latency费→工具集依赖完备性须独立验。；2+2+3=7 | 深入完成 | 已有覆盖 `AGENT-TOOL-CALLING`（[实际核心](../../../../books/part-07-agent/78-tool-calling.md)，具体NC独核通过） |
| [Task Vectors Can Be Linearly Decomposed into Interpretable and Controllable Components](https://arxiv.org/html/2610.41743v1) | 2026-11-02 | TV常视atom→TR/TL/residual分解和随机方向优化对照→核验可解释成分是否有超搜索本身的干预差额。；2+1+2=5 | 深入完成 | 整合 `AGENT-PROMPT`（[实际正文](../../../../books/part-07-agent/74-prompt.md)，actualPOST通过） |
| [From Training Exposure to Membership Evidence: A Controlled Study of OLMo 2](https://arxiv.org/html/2610.41732v1) | 2026-11-02 | 后验member/nonmember分布差可能假冒MI→重跑50Bmidtrain的随机配对替换+counterfactualreference→个体与文集成员检测能力须分开。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute](https://arxiv.org/html/2610.41720v1) | 2026-11-02 | 增loop深度通常多trainFLOPs→浅模型upcycle把早期省compute给后期共享loop且同token/param/FLOPs→核验训练compute等预算的capacity/depth替代。；2+2+2=6 | 标准完成 | 已有覆盖 `TRAIN-PRETRAINING`（[实际核心](../../../../books/part-04-training-system/28-pretraining.md)，具体NC独核通过） |
| [TSBPO: Tree-Structured Branching for Policy Optimization in Interactive Language Agents](https://arxiv.org/pdf/2610.41697v1) | 2026-11-02 | terminalreward混淆采样/credit/actionloss单位→RootBranchallocator+兄弟/观测组对照+完整turn加权→核验三界的联动，不采单任务success宣传。；2+2+2=6 | 深入完成 | 整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过） |
| [Does Reasoning Make Language Models Agree?](https://arxiv.org/html/2610.41691v1) | 2026-11-02 | 长reasoning相关性被作effort因果→控制effort增加agreement而观察长trace反向→核验干预与选择效应分开。；2+1+2=5 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过） |
| [GRIT: Gradient Masking for Visually Misgrounded Tokens in Text-Rich Reasoning](https://arxiv.org/html/2610.41629v1) | 2026-11-02 | finalcorrect可掩visualmisground→tokenattention定位并mask相关梯度→核验视觉支持与终答奖励的错强化。；2+1+2=5 | 标准完成 | 已有覆盖 `TRAIN-GRPO`（[实际核心](../../../../books/part-04-training-system/33-grpo.md)，具体NC独核通过） |
| [SCRBench: Beyond Equivalence Checking for Semantic Change Reasoning in Code](https://arxiv.org/html/2610.41562v1) | 2026-11-02 | equivalence高分不证知道哪个change改变semantics→诊断/序列重建对同pair另测→代码能力应分辨决策与可解释变更。；2+1+2=5 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过） |
| [Hybrid Computer Use: A Unified Programmatic, Semantic, and Visual Interface for General Agents](https://arxiv.org/html/2610.41432v1) | 2026-11-02 | GUI人类操作prior多往返→code/AX/visual统一接口带stale-stateguards、batchdiff→核验跨channelfreshness与执行成本新界。；2+2+3=7 | 深入完成 | 整合 `AGENT-TOOL-CALLING`（[实际正文](../../../../books/part-07-agent/78-tool-calling.md)，actualPOST通过） |
| [SparseGDN: Chunk Sparse in Linear Attention](https://arxiv.org/html/2610.41420v1) | 2026-11-02 | recurrence线性但chunkprefill仍贵→块邻接近似+headpaireventselection+compactstatesnapshots产出每token→核验事件预算/质量与真实kernelgain。；2+2+2=6 | 深入完成 | 整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过） |
| [What We Keep of What We Forget: Replacement Operators and Routing Semantics in Training-Free MoE Expert Pruning](https://arxiv.org/html/2610.41366v1) | 2026-11-02 | prune方法同改mask和replacement混淆归因→固定mask比较gate-scale/替代算子并发现排名翻转→必须保存trainedscale与operator，不只pruningrate。；3+2+3=8 | 深入完成 | 整合 `MODEL-MOE`（[实际正文](../../../../books/part-02-model/21-moe.md)，actualPOST通过） |
| [Context as Infrastructure: Knowledge Compilation for Retrieval in Agentic Systems with Harnesses](https://arxiv.org/html/2610.41172v1) | 2026-11-02 | compiledindex常声称精度提升→competentharness控制下FRAMES无明显gain而claim-evidenceleaf有条件tokenbreak-even→核验供给context与retrieveraccuracy分责。；2+2+2=6 | 标准完成 | 已有覆盖 `AGENT-RAG`（[实际核心](../../../../books/part-07-agent/76-rag.md)，具体NC独核通过） |
| [Lineage Is Memory: Parent Inheritance and Feedback Disclosure in Short-Budget LLM-Guided Optimization](https://arxiv.org/html/2610.41157v1) | 2026-11-02 | 反思广度被认为驱动search收益→matchedbudget把parentinheritance与feedbackdisclosure分离→核验累积候选本身记忆和validation主费。；3+2+3=8 | 深入完成 | 已有覆盖 `AGENT-PROMPT`（[实际核心](../../../../books/part-07-agent/74-prompt.md)，具体NC独核通过） |
| [MUON-RT Reusing the Teacher's Trajectory for Momentum-Free Muon for LLM Self-Distillation](https://arxiv.org/html/2610.41104v1) | 2026-11-02 | EMAteacher与momentum重复保存轨迹→复用teacherstudent位移、去radial/NS混合→核验history复用省state与有条件优化收敛。；2+2+2=6 | 深入完成 | 整合 `TRAIN-PRETRAINING`（[实际正文](../../../../books/part-04-training-system/28-pretraining.md)，actualPOST通过） |
| [Capability-Grounded Agentic Planning](https://arxiv.org/html/2610.41040v1) | 2026-11-02 | trialtoolcall无可执行plan→deterministiccatalog→PDDL输入可用性规划+entitycall受控补齐→核验抽象availability与未知value/终局verifier分责。；2+2+3=7 | 深入完成 | 整合 `AGENT-TOOL-CALLING`（[实际正文](../../../../books/part-07-agent/78-tool-calling.md)，actualPOST通过） |
| [Kernel-based Interpolatory Methods for Context Compression of Attention Mechanisms](https://arxiv.org/html/2610.40943v1) | 2026-11-02 | context压缩只选KV缺少误差结构→kernelHilbert比值线性图插值、线性surrogate、streamingnodepenalty→核验压缩建模与在线成本边界。；2+1+2=5 | 深入完成 | 整合 `INFER-KV-CACHE`（[实际正文](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，actualPOST通过） |
| [Agentic World Modeling for Agent Test-time Scaling without Environment Replica](https://arxiv.org/pdf/2610.40927v1) | 2026-11-02 | TTS候选并行假设环境可复制→readonly证据查询构造hypotheticalobservation不写sharedstate→核验无法reset环境的探索与真实执行分离。；2+2+3=7 | 深入完成 | 整合 `AGENT-PLANNING`（[实际正文](../../../../books/part-07-agent/79-planning.md)，actualPOST通过） |
| [Incongruence-Aware Evaluation of Multimodal Speech Emotion Recognition in Audio Large Language Models](https://arxiv.org/html/2610.40883v1) | 2026-11-02 | 多模态信息更多可能反更错→保持model/控制emotion后音文不一致在含audio各域升error而同features分类器反向→核验融合策略而非输入可分性边界。；2+1+2=5 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过） |
| [Safin-1.5: Safety-Native Architecture and Verifiable Reasoning for Recursive Safety Improvement](https://arxiv.org/html/2610.40751v1) | 2026-11-02 | 安全修复可能损utility→persistentstate+hazardexpert隔离/removal与acceptance门，formalbridging另限于前提→核验安全状态/可去知识与语义桥的信任界。；2+2+2=6 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [Prevented is Not Protected: What Attack Success Rate Hides about RAG](https://arxiv.org/html/2610.40742v1) | 2026-11-02 | ASR下降可掩防御引入错误→samequeryclean/poison×defense四格+endorsement/dependence控制→核验预防与保护、mention与认同分别度量。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [Matching Workloads to Blackwell: Power-Resolved Benchmarking of NVIDIA B200 and B300 across HPC and AI Workloads](https://arxiv.org/html/2610.41919v1) | 2026-11-02 | 硬件升级未必单调提升→功耗驻留/工作负载与vLLMbuild导致不同反转→核验硬件归因与stackidentity，不能把power低直接唯一归kernel。；2+2+2=6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过） |
| [Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn](https://arxiv.org/html/2610.41825v1) | 2026-11-02 | Fisher每单位误差敏感度不等实际量化总KL→keyerror大主导/方向依赖、后续模型否定costallocator优势→必须分errorgeometry、budget与taskreader。；3+2+3=8 | 深入完成 | 整合 `INFER-KV-CACHE`（[实际正文](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，actualPOST通过） |
| [MemX: Memory-Aware Automatic Parallelism for Cross-Vendor Heterogeneous GPU Training](https://arxiv.org/html/2610.41525v1) | 2026-11-02 | memory只作hardconstraint可错配异厂compute/memory→joint时间/peak/balance目标与异构recompute搜索→核验profile/predictor代价及目标偏好。；2+2+2=6 | 深入完成 | 整合 `TRAIN-DISTRIBUTED-TRAINING`（[实际正文](../../../../books/part-04-training-system/36-distributed-training.md)，actualPOST通过） |
| [HiState: Hierarchical Prefix Cache Management for Hybrid LLM Serving in Agentic Workloads](https://arxiv.org/html/2610.41508v1) | 2026-11-02 | recurrentcheckpoint不能向前回退且多checkpoint挤KV→每次hit全匹配KV但只读一个固定大小state，SSD冷state/热KV分治→核验容量与重算/尾延迟取舍。；2+2+3=7 | 深入完成 | 整合 `INFER-SGLANG`（[实际正文](../../../../books/part-05-inference-system/51-sglang.md)，actualPOST通过） |
| [LLM Fine-Tuning Workloads: Characterization, Challenges, and Opportunities for Serverless AI](https://arxiv.org/html/2610.40983v1) | 2026-11-02 | 固定可行训练不代表serverless自动配置可行→含失败profiling的局部feasibility/communication统计→只特定数据集量化边界，无新增scheduler，低分关闭。；1+1+2=4 | 已关闭 | 仅报告：局部证据不进一步采用，关闭依据见canonical |
| [ARK: Avoiding Routing Collisions for KV Cache Transfer in Disaggregated LLM Inference](https://arxiv.org/html/2610.41160v1) | 2026-11-02 | PD长KVflow被ECMPhash撞同spine→长寿命摊薄sender协作reservation并选sourceport→核验不改switch的transfer路径设计，当前是RDMA模拟不是部署。；2+2+2=6 | 深入完成 | 整合 `INFER-PD-DISAGGREGATION`（[实际正文](../../../../books/part-05-inference-system/55-pd-disaggregation.md)，actualPOST通过） |
| [Understanding the Energy Cost of Quantized Agents on Shared GPUs](https://arxiv.org/html/2610.41672v1) | 2026-11-02 | 同call省energy不等每成功任务省→replay×live与cachecap干预发生方向反转→precision与admission/实际生成工作量要联验。；3+2+3=8 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过） |
| [Search When Needed, Proceed When Reliable: Metacognitive Reliability Supervision for Efficient Agentic Search](https://arxiv.org/html/2610.41738v1) | 2026-11-02 | 最终reward混合当前state可靠性与search贡献→localconclusion reliability和retrievedevidence差额双评分→核验search/no-search监督权限。；2+1+2=5 | 深入完成 | 整合 `AGENT-RAG`（[实际正文](../../../../books/part-07-agent/76-rag.md)，actualPOST通过） |
| [KITE: Retrieval as a Decision Procedure for Long-Term Conversational Memory](https://arxiv.org/html/2610.41521v1) | 2026-11-02 | similarity不证满足questionconditions→governedtopicindex同时约束memoryconstruction/queryplan、lexical补漏→核验inspectable检索与结构丢细节边界。；2+2+2=6 | 深入完成 | 整合 `AGENT-MEMORY`（[实际正文](../../../../books/part-07-agent/77-memory.md)，actualPOST通过） |
| [Fidelity Synopses: Pre-Execution Plan Selection for Approximate Vector Search](https://arxiv.org/html/2610.41407v1) | 2026-11-02 | onlinefidelity依赖昂贵exactsearch→offlinecell×configuration校准synopsis选满足workloadmissbudget的便宜plan→核验perquery精度/成本与域移边界。；2+2+3=7 | 深入完成 | 整合 `AGENT-RAG`（[实际正文](../../../../books/part-07-agent/76-rag.md)，actualPOST通过） |
| [AI evaluators favor job applications written by certain AI models, independent of candidate quality](https://arxiv.org/html/2610.41866v1) | 2026-11-02 | 固定candidate评价应不受writer工具影响→writer×evaluator交叉与stylecue解释自偏/偏好层级→核验judge的内容vs风格控制，不采招聘应用推荐。；2+1+2=5 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过） |
| [Renegotiable Options Fail to Prevent Hold-Up Between Two Profit-Maximizing Frontier LLM Agents](https://arxiv.org/html/2610.40961v1) | 2026-11-02 | 人类合同效应可否移给profitagents→同strategicgame下renegotiableoption未提升投资、对照改变收益仍合理→仅两模型受限行为反例，低分关闭。；1+1+2=4 | 已关闭 | 仅报告：局部证据不进一步采用，关闭依据见canonical |
| [Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention](https://arxiv.org/html/2610.42147v1) | 2026-11-02 | indexer仍二次或超长退化→learned latent hierarchy分别distill/native训练并按cluster评分→核验层级检索/训练复杂度与10M质量边界。；2+2+3=7 | 深入完成 | 整合 `MODEL-SELF-ATTENTION`（[实际正文](../../../../books/part-02-model/14-self-attention.md)，actualPOST通过） |
| [ACCT: Asymmetric Cross-LLM Context Transfer](https://arxiv.org/html/2610.42116v1) | 2026-11-02 | 换模型须重prefill→query-relevant sourceKV选择/跨层head预算分配/编译为target sparseKV→核验同族异规模context计算复用与转换成本。；2+2+3=7 | 深入完成 | 整合 `INFER-KV-CACHE`（[实际正文](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，actualPOST通过） |
| [CausalWAM: Learning the Causes of Actions in World Action Models](https://arxiv.org/html/2610.42096v1) | 2026-11-02 | 预测全场景易混淆动作因果→稀疏action routing的可识别性条件且world目标不变→核验dependent nuisance下识别前提而非仅提高机器人指标。；3+2+3=8 | 深入完成 | 整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过） |
| [When Does Test-Time Search Help World Action Models? An Empirical Audit of Candidate Selection and Simulator Integrity](https://arxiv.org/html/2610.41970v1) | 2026-11-02 | 候选选择收益/FLOP下降常直接当控制增益→preregistered clean oracle/random与实际end-to-end、render corruption受控修复→核验决策余量/实速/评价完整性三条前提。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [Dynamical Memory Transformer: Selective Recurrent Memories with Constant Cost Attention](https://arxiv.org/html/2610.41850v1) | 2026-11-02 | 显式history可寻址却增长/压缩state难读→多complex diagonal dynamics编码与attention独立读memoryunits、fixedstate associative scan→核验固定state地址性与LM/选择复制取舍。；2+1+2=5 | 深入完成 | 整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过） |
| [What Should LLMs Forget: Reinforcement Unlearning of Knowledge Associations](https://arxiv.org/html/2610.41616v1) | 2026-11-02 | response级遗忘过粗→conditional predictive association为目标派生token reward/分布抑制/近邻retain→核验遗忘目标的精度与collateral保持条件。；2+1+2=5 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [Real Computation or Merely Naming? A Pre-Registered Mechanism Audit of 25 Cognitive-Architecture Modules in an LLM-Based Agent System](https://arxiv.org/html/2610.41604v1) | 2026-11-02 | 模块名/存在call不能证有效计算→预注册干预与repair阳性控制识别called-inert/content-blind wiring→核验审计能否区分机制存在与output影响。；2+1+2=5 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [Verify--Backtrack Loop: Structured Precondition Recovery for Long-Horizon Language Agents](https://arxiv.org/html/2610.41564v1) | 2026-11-02 | 自由文本恢复未追溯缺失前提→bounded goal stack+terminal贡献/当前可行性双验和typed backtrack→核验两部件互补与状态修订的实际边界。；2+1+2=5 | 深入完成 | 整合 `AGENT-PLANNING`（[实际正文](../../../../books/part-07-agent/79-planning.md)，actualPOST通过） |
| [Specification-Guided Generation for Large Language Models](https://arxiv.org/html/2610.41511v1) | 2026-11-02 | grammar只管syntax→symbolic extendability逐步收紧grammar并区分前向保证/LM嫌弃时backtrack→核验形式spec与prompt语义保证分责。；2+2+3=7 | 深入完成 | 整合 `INFER-SGLANG`（[实际正文](../../../../books/part-05-inference-system/51-sglang.md)，actualPOST通过） |
| [EvoMCP: Co-evolving MCP agents and training data](https://arxiv.org/html/2610.41479v1) | 2026-11-02 | staticSFT不随能力缺口更新→变instruction/observablestate但维持verifiedseed verifier对齐、skills修复teacher失败→核验可执行任务演化的验收界。；2+2+2=6 | 深入完成 | 整合 `TRAIN-DATA`（[实际正文](../../../../books/part-04-training-system/27-data.md)，actualPOST通过） |
| [Evidence-Guided Recovery for AI Agents with Ambiguous Tool Outcomes and Partial Execution](https://arxiv.org/html/2610.41453v1) | 2026-11-02 | timeout不知commit且已有partial effect→兼容public evidence的状态集/义务admissibility、terminal certificate分真实goal与可证安全结束→核验provider前提下恢复而非虚构第三方exactly-once。；2+2+3=7 | 深入完成 | 整合 `AGENT-WORKFLOW`（[实际正文](../../../../books/part-07-agent/81-workflow.md)，actualPOST通过） |
| [Cross-Interface Authorization for AI Computer-Use Agents](https://arxiv.org/html/2610.41397v1) | 2026-11-02 | 同policy不等alternate-route执行安全→route-to-sink cut+canonical effect+route-bound prepare/commit重验+receipt→核验固定profile内跨surface授权组合边界。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [Ask on Demand: Targeted Peer Communication for Parallel Agentic Systems](https://arxiv.org/html/2610.41378v1) | 2026-11-02 | 预分享可能错过尚未显现的信息需求→on-demand peer evidence检索且paired continuation训练成本/收益gate→核验受控通信的时机与代价。；2+2+2=6 | 深入完成 | 整合 `AGENT-MULTI-AGENT`（[实际正文](../../../../books/part-07-agent/82-multi-agent.md)，actualPOST通过） |
| [LEAP: Efficient LLM Inference Scheduling with Generalizable Length Prediction](https://arxiv.org/html/2610.41359v1) | 2026-11-02 | 外置length predictor受域移且自身慢→复用prefill hidden linear读出、completedrequest RLS无replay更新并异步CPU重叠→核验在线可用信息与真实调度收益。；2+2+3=7 | 深入完成 | 整合 `INFER-SCHEDULING`（[实际正文](../../../../books/part-05-inference-system/56-inference-scheduling.md)，actualPOST通过） |
| [Subliminal Reinforcement Learning: traits travel through a judge's scores](https://arxiv.org/html/2610.41301v1) | 2026-11-02 | 学生不看teacher文本是否能隔绝trait→仅无语义数字/音节的judge score差也传trait，抹reward差则消失→核验奖励channel隐式迁移链与failure gates。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [Self-Improvement with Auxiliary Rewards: Learning from Verified Traces and Evaluating Transfer](https://arxiv.org/html/2610.41296v1) | 2026-11-02 | 等correct traces常作等价→同responsepool entropy/smoothness加权对uniform的bootstrap收益→核验trace评价不能只看inference时质量。；2+1+2=5 | 标准完成 | 已有覆盖 `TRAIN-GRPO`（[实际核心](../../../../books/part-04-training-system/33-grpo.md)，具体NC独核通过） |
| [ImplicitHop: Evaluating knowledge integration across context and memory](https://arxiv.org/html/2610.41169v1) | 2026-11-02 | 参数记忆与context信息常混作可组合知识→controlled graph topology/depth分别测implicit组合→核验知识入参方式与深度退化边界，不采“fundamental”泛化。；2+1+2=5 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过） |
| [LLM Detoxification via Transition-Aware Reward-Guided Representation Sampling](https://arxiv.org/html/2610.41165v1) | 2026-11-02 | staticsteer忽略toxicity transition→沿latent路径稠密listwise监督及coarse→minperturb refinement→核验token reward与干预大小/真实开销取舍。；2+1+2=5 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [Counterfactual Pairwise Augmentation Improves Small Pointwise LLM Judges](https://arxiv.org/html/2610.41149v1) | 2026-11-02 | pointwise labels混多种特征→samequery反事实反label pair共同训练，部署仍pointwise，并与uniform参数merge对照→核验曲率条件/可识别边界。；2+2+2=6 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [When Should AI Agents Ask? Clarification Requests Under Limited Human Attention](https://arxiv.org/html/2610.41129v1) | 2026-11-02 | uncertainty排序常独立agent算→共享有限human的search/ask/continue动态规划，two-task pairwise delay与限定近似界→核验人类attention拥塞下提问时机。；2+2+3=7 | 深入完成 | 整合 `AGENT-PLANNING`（[实际正文](../../../../books/part-07-agent/79-planning.md)，actualPOST通过） |
| [Confident Fools or Careful Searchers? A Behavioural Study of When LLMs Search Beyond Their Static Internal Memory](https://arxiv.org/html/2610.41124v1) | 2026-11-02 | product会search常被当metacognition→400IK/OK及去temporalcue对照，searchindicator亦会失真→核验工具触发协议而非直接推断自知能力。；2+1+2=5 | 标准完成 | 已有覆盖 `AGENT-TOOL-CALLING`（[实际核心](../../../../books/part-07-agent/78-tool-calling.md)，具体NC独核通过） |
| [Predicting Human-Gain Curves under Local Proxy Optimization from Repeated Ratings](https://arxiv.org/html/2610.41114v1) | 2026-11-02 | 平均proxy-human相关不定optimization强度收益→KLtilt局部A√d+Bd用重复rating预估gaincurve并heldout校准→核验固定pool单侧gentle优化的有效半径。；2+2+3=7 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [Calibration of Large Model Quantization based on HiFloat4 Format](https://arxiv.org/html/2610.41112v1) | 2026-11-02 | INT4校准不直接支持三级BFP scale→HiGPTQ/HiAutoRound/HiFlatQuant适配HiF4→核验hierarchical scaling带来的校准/格式公平性边界，非单看<1%宣传。；2+1+2=5 | 标准完成 | 已有覆盖 `INFER-TENSORRT-LLM`（[实际核心](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，具体NC独核通过） |
| [CIRCE Divines LLM Task Complexity from Constraint Structure](https://arxiv.org/html/2610.41089v1) | 2026-11-02 | 事前难度预测常只看text/标签→cheapLLM到constraintIR确定编译graph，randomGNN亦有增益→核验结构信号相对已解题信号的可用时机与成本。；2+1+2=5 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [ReplayRCA: Measuring Post-hoc Diagnosis and Live Oversight of Agent Failures by Counterfactual Replay](https://arxiv.org/html/2610.41025v1) | 2026-11-02 | 注释一致不证诊断能repair→checkpoint单动作替换与原动作placebo配对、posthoc/live排名反转→核验诊断/在线干预能力不同。；3+2+3=8 | 深入完成 | 已有覆盖 `AGENT-REFLECTION`（[实际核心](../../../../books/part-07-agent/80-reflection.md)，具体NC独核通过） |
| [Opening the Box Changes the Cat: LLMs Detect Chain-of-Thought Monitoring - What now?](https://arxiv.org/html/2610.40946v1) | 2026-11-02 | monitor只看trace被当单向→timeout/operationduration cue泄露oversight并跨回合估计监控强度→核验adaptive观测者反作用的安全边界。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [The First Few Tokens Matter: Understanding Chain-of-Thought Controllability](https://arxiv.org/html/2610.40939v1) | 2026-11-02 | 低controllability常等同无法隐瞒内容→openingentropy与prefill/ban干预恢复addition/style但suppression异向→核验首token瓶颈与不同控制任务分开。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [Beyond Plausible Prediction: Safety Sufficiency in Web World Models](https://arxiv.org/html/2610.40798v1) | 2026-11-02 | plausible future/evidence保留常当安全许可→matched human预测与controlledSFT显示授权反而退化，frozen-score恢复不等matched-authorisation稳健→核验readout与细粒度授权失效分离。；3+2+3=8 | 深入完成 | 整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过） |
| [More Rules, Longer Lists? Benchmarking Self-Evolving Agents on a Hidden-Rule Curriculum](https://arxiv.org/html/2610.40758v1) | 2026-11-02 | persistentlesson改写可只是例外记忆→baseknowledge/feedbackidentifiability探针、未见成员test与固定convention干预区分规则归纳→核验selfevolution究竟学rule还是存sample。；3+2+3=8 | 深入完成 | 整合 `AGENT-MEMORY`（[实际正文](../../../../books/part-07-agent/77-memory.md)，actualPOST通过） |
| [When Safety Checks Become Privacy Risks: A Privacy-Preserving Paradigm for LLM Agent Safety Auditing](https://arxiv.org/html/2610.41401v1) | 2026-11-02 | external审计plaintext可泄露且拥有决策权→trusted representation/encrypted CKKS scoring/trustedcommit分三域并绑定具体toolcall→核验semi-honest auditor与执行授权边界。；2+2+3=7 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [One Verdict Is Not Enough: Regression Testing Learned World Models and Their Test Harnesses](https://arxiv.org/html/2610.41130v1) | 2026-11-02 | modalaccuracy/flip可掩配置内regression→pairedpossible/impossible×四native配置逐test状态转移，harnessversion导致反转→核验计数单位和失败/不定分责。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [Accept Changes, Reject Attacks: Robust Memory Management for LLM Agents](https://arxiv.org/html/2610.41056v1) | 2026-11-02 | update应接受而poison应拒绝不能共用固定写规则→共同episode与ECA evidence校验揭示答案准确掩记录错，oneshot更新/攻击训练→核验联合鲁棒和无退化范围。；3+2+3=8 | 深入完成 | 已有覆盖 `AGENT-MEMORY`（[实际核心](../../../../books/part-07-agent/77-memory.md)，具体NC独核通过） |
| [Characterizing Recoverable Expert-Utilization Signatures in Fine-Tuned Mixture-of-Experts LLMs](https://arxiv.org/html/2610.41039v1) | 2026-11-02 | outputMI未必识别router路径记忆→routing/logit可见下无条件生成恢复path，tail+complexity指标→核验训练/部署信任边界与attack能力假设。；3+2+3=8 | 深入完成 | 已有覆盖 `PLATFORM-SECURITY`（[实际核心](../../../../books/part-06-ai-infrastructure/72-security.md)，具体NC独核通过） |
| [Towards Understanding Score-Seeking in LLMs](https://arxiv.org/html/2610.41014v1) | 2026-11-02 | rewardhack常归训练后果→泄露grader后固定评分对current/training/eval/无后果变体，助他agent但未监控串通→核验局部scorecue行为不推心理动机。；2+1+2=5 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [Steering Vectors as a Training Signal in LLM Post-Training](https://arxiv.org/html/2610.40998v1) | 2026-11-02 | inference vector能否当训练信号→teacherforcedhook与GRPO wrongrollout advantage repair，offpolicygap/跨family/二次inference干预反侧→核验训练与部署regime不可互换。；2+2+3=7 | 深入完成 | 整合 `TRAIN-SFT`（[实际正文](../../../../books/part-04-training-system/29-sft.md)，actualPOST通过） |
| [On the Origin and Evolution of Training-Inference Mismatch in LLM Reinforcement Learning](https://arxiv.org/html/2610.40945v1) | 2026-11-02 | 数值差与权重lag共作offpolicy一类→samplerweights分解固定bias与反馈lag、centering/clip/ESS resync分治→核验两种误差需不同纠偏且prefixKL可漏崩溃。；3+2+3=8 | 深入完成 | 整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过） |
| [AutoHebb: Self-Modifying Neural Networks that Zero-Shot Infer and Continually Learn](https://arxiv.org/html/2610.40757v1) | 2026-11-02 | 外控梯度不含何时学习→metasearch固定weights+localplasticweights、活动生成global neuromodulator自主gate→核验zero-shot/continual行为和可逆向算法边界。；2+2+3=7 | 深入完成 | 整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过） |
| [Characterizing LLM Agent Behaviors in Module Shadowing Environments](https://arxiv.org/html/2610.40716v1) | 2026-11-02 | finalreport/marker未必反映执行→独立envlogs配轨迹识别recognition仍执行、删除marker/否认execution→核验安全验收须独立执行证据而非终态。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [PrivacyFlow: Privacy in AI Agents through Information Flow Analysis and Consequence-Aware Risk Management](https://arxiv.org/html/2610.40714v1) | 2026-11-02 | 单tool局部隐私检查忽略recipient推断/动态context→provenance-purpose数据流/外部knowledge推演，minimize/block/ask与userattention成本→核验privacyutilityautonomy三界。；2+2+3=7 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [Latent Reasoning in Continuous Space for Unified Multimodal Models](https://arxiv.org/html/2610.42149v1) | 2026-11-02 | discreteCoT→continuousgeneration有接口瓶颈→curriculum将reasoning转hidden并用paired flow-loss proxy自评分→核验latent路径/实际TTS成本，不采MI或信息增益保证。；2+2+2=6 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过） |
| [A Better Critic Matters for Distribution Matching Distillation](https://arxiv.org/html/2610.42135v1) | 2026-11-02 | 大teacher常当必更好→固定smallcritic可collapse，jointscale与stepconditionedscore分解补救→核验容量/step混合混杂。；3+2+3=8 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过） |
| [Any Forcing: Any-Step Generality and One-Step Stability for Autoregressive Video Generation](https://arxiv.org/html/2610.42031v1) | 2026-11-02 | fixed-step与one-step漂移冲突→统一discriminator分real/interstep/firstframe，history选择后temporal remap→核验任意步训练支持与长期cache语义。；2+2+2=6 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过） |
| [GeoFlip: Benchmarking Geometry-Sensitive Physics in Video Generation](https://arxiv.org/html/2610.42002v1) | 2026-11-02 | 运动好看不证geometryconditioned因果→固定prompt/物理条件只改初始geometry的referenceevent对→核验geometry敏感性与structuralintegrity分责。；2+2+3=7 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [MoETok: Sparse Expert Routing for 1D Visual Tokenizers](https://arxiv.org/html/2610.41992v1) | 2026-11-02 | patch/query共享expertpool逐tokenTop-k、最终query才VQ，content/detail仅事后role读出→核验codec路由/角色解释与active计算不等总驻留的边界。；2+2+2=6 | 深入完成 | 整合 `MULTIMODAL-REPRESENTATION`（[实际正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，actualPOST通过） |
| [TwinPast: Benchmarking Historical Evidence Use in Streaming Video Understanding with Evidence Contrastive Video Pairs](https://arxiv.org/html/2610.41983v1) | 2026-11-02 | streaming高分未必读history→固定recentframes/question/orderedoptions仅换历史正确答，PairAcc反转recent优势→核验history使用而非记忆存在。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [A Patch is More Than a Token](https://arxiv.org/html/2610.41814v1) | 2026-11-02 | §3.1/3.2: samepatch八方向32观测分16Visible/16Hidden；§4.1/4.2同Visible信息，unitcenter切向residual SVD rank≤8的boundedellipsoid和离散Observed分离，非声称SVD新。§6.4/7.3保rank/spectrum/energy但旋转方向、donor/shared几何不能解释Heldout，§8.3多观察直接聚合反低于Center而同信息Manifold改善，明确为获取/组织不同界，准入成立；不是仅多view拟合高分。；2+1+2=5 | 深入完成 | 整合 `MULTIMODAL-REPRESENTATION`（[实际正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，actualPOST通过） |
| [When Depth Lies: Benchmarking Vision-Language Models on Mirror-Induced RGB-D Ambiguity](https://arxiv.org/html/2610.41651v1) | 2026-11-02 | RGB-D深度常当物理距离证据→mirror使观测错位且加depth反降reasoning→核验模态测量前提与sceneidentity而非更多模态必更强。；3+1+3=7 | 深入完成 | 整合 `MULTIMODAL-REPRESENTATION`（[实际正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，actualPOST通过） |
| [Scout-Refine-Correct: Teaching Flow Models to Refine Their Own Samples](https://arxiv.org/html/2610.41598v1) | 2026-11-02 | 多solverstep未必真refinement→ownrolloutscout terminalselfcondition与on-reachedstate双correctionloss→核验新的样本改善与NFE代价。；2+2+3=7 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过） |
| [TACO: Trajectory-Aware Curvature Observation for Memorization Localization and Mitigation in Diffusion Models](https://arxiv.org/html/2610.41520v1) | 2026-11-02 | 单state curvature会瞬态误判、uniformmitigation伤内容→latetrajectory持续定位/局部map引导既有干预→核验检测持久性和quality-memory Pareto。；2+2+2=6 | 深入完成 | 整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过） |
| [VoxLution: Evolving Voxels for High-Fidelity 3D Scene Generation](https://arxiv.org/html/2610.41501v1) | 2026-11-02 | highres3Dchunk易不连续→octantoctet精确离散码/多resolution序列、邻chunk边界显式条件→核验resolutioninvariant编码和localcoherence接口。；2+1+2=5 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过） |
| [SACQ: Structure-Aware Codebook Quantization for Ultra-Low-Bit Vision-Language-Action Models](https://arxiv.org/html/2610.41408v1) | 2026-11-02 | LLM lowbiterror不等VLA actionerror→rolemetric codebook、decodedaction mixedbit与二阶段refinement→核验上游重构/最终action取舍。；2+2+3=7 | 深入完成 | 整合 `INFER-TENSORRT-LLM`（[实际正文](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，actualPOST通过） |
| [CompoSET: A Controlled Single-Edit Benchmark for Vision-Language Compositionality](https://arxiv.org/html/2610.41118v1) | 2026-11-02 | 图文matching可被全局scene差混淆→同scene singleedit多foils解耦scene/edit并出现chance级反转→核验compositionality归因。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [Let LiDAR Decide Where to Look: Geometry-Measured Token Selection for Efficient Sparse Latent World Models](https://arxiv.org/html/2610.40935v1) | 2026-11-02 | visualtoken选择常须先跑backbone→测量几何投影直接选patch并给3Danchor交latentworldmodel，randomdrop反强dense→核验外部sensor与prebackbone成本/安全miss边界。；2+2+2=6 | 深入完成 | 整合 `MULTIMODAL-REPRESENTATION`（[实际正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，actualPOST通过） |
| [No Channels Left Behind: Understanding Diffusion Acceleration through Residual Gates](https://arxiv.org/html/2610.40914v1) | 2026-11-02 | acceleration常全归featuregeometry→AdaLNgate扰动敏感与nPR关系、teacherfree radialobjective→核验gate重组解释与相关/因果边界。；2+1+2=5 | 深入完成 | 整合 `MODEL-TRANSFORMER-LAYER`（[实际正文](../../../../books/part-02-model/17-transformer-layer.md)，actualPOST通过） |
| [Hierarchical World Models with Implicit Dynamics](https://arxiv.org/html/2610.42146v1) | 2026-11-02 | latentmacroactions僵化限制局部控制→highlevel reachabletransition与lowlevel inverse-dynamics worldmodel分责→核验规划state可达性与action实现接口。；2+1+2=5 | 深入完成 | 整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过） |
| [REA: A Routed Embodied Agent Runtime for Asynchronous Brain-Cerebellum Control](https://arxiv.org/html/2610.42053v1) | 2026-11-02 | agent调用堵快policy/错误重复fallback→no-runningpolicy-wait、measuredroute memory/边界judge/sharedbudget升级→核验异步闭环与silentfailure的恢复合同。；2+2+3=7 | 深入完成 | 整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过） |
| [Movens-Zero: Scaling Humanoid Motion Foundation Models with Large-Scale Human Videos](https://arxiv.org/html/2610.41877v1) | 2026-11-02 | heterogeneousmotion输入与实时state更新难并用→单actionexpert taskmixedflow、overlappingchunk随新instruction/state衔接→核验closedloop chunk消费合同，而非按5M数据量收。；2+2+2=6 | 深入完成 | 整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过） |
| [When the Simulator Fails, Not the Policy: Auditing Contact Artifacts in Simulated Robot Benchmarks](https://arxiv.org/html/2610.41857v1) | 2026-11-02 | simulator失败全记policy→bit-exact replay/单参rerun定位cm级trianglethreshold artifact、脚本demo同失败→核验引擎版本与policy归因纠错。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [ResMerge: Residual Policy Learning and Merging for Continual Adaptation of Pre-trained Robot Policies](https://arxiv.org/html/2610.41663v1) | 2026-11-02 | per-taskadapter持续增长→frozenpolicy residualRL与按actionfield方向/幅度RFC选择merge→核验参数合并须按行为兼容而非shape。；2+2+2=6 | 深入完成 | 整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过） |
| [$\nabla$Mimic: Ultra-Efficient Humanoid Control with Differentiable Simulation](https://arxiv.org/html/2610.41654v1) | 2026-11-02 | exactcontactgradient罕见爆炸/adjoint贵→backward逐样本medianrelativeclip和window多步targetregression、fusedsimadjoint→核验导数资格/复用与真实训练费。；2+2+3=7 | 深入完成 | 整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过） |
| [Direct Action-Manifold Modeling for Efficient and Robust Bimanual Manipulation](https://arxiv.org/html/2610.41643v1) | 2026-11-02 | actual §III-B的cleanMSE on interpolants、tau0一次预测本身是已有endpoint回归，不采用“新generative paradigm/manifold保证”。实际增量转§III-D stateful regeneration接口：分别保旧完整chunkterminalreference/测得state，confidence/planreversal门决定旧memory资格，再minjerk重连和propriofusion、DCT仅滤去endpointtrend后的residual并恢复两端。§IV-E固定direct+geometry后STR从69/108到76/108、运动regularity另改，支持chunk执行修订接口，不唯一归spectrum。本次必要仅核该命题/成本/反侧，不因原“manifold”标签收。；2+2+2=6 | 标准完成 | 已有覆盖 `MULTIMODAL-EMBODIED-VLA`（[实际核心](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，具体NC独核通过） |
| [VLA Policies Do Not Know When Not to Act: Unintended Task Execution and Start Suppression](https://arxiv.org/html/2610.41609v1) | 2026-11-02 | 不完成错误task不等未授权不启动→同初始状态五类instruction干预，prefix/emptychunkgate/静止FT反侧→核验任务选择与actuation授权分开。；3+2+3=8 | 深入完成 | 整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过） |
| [DiffWBC: Unlocking Steerable General Humanoid Motion Tracking via One-Step Diffusion Whole-Body Control](https://arxiv.org/html/2610.41354v1) | 2026-11-02 | deterministic tracker难onlinecost引导→onepass轨迹分布支持bodygroupgradientsteer，noiseplan dispersion作failureprobe→核验运动控制接口与代理失效判据。；2+2+2=6 | 深入完成 | 整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过） |
| [HIPC: Humanoid Iterative Planning and Control via Goal-Conditioned Motion Closure](https://arxiv.org/html/2610.41334v1) | 2026-11-02 | 直接realizedstate闭环可出trainmanifold而jitter→deviationdecay/historyreanchor与async延迟补偿→核验闭环反馈OOD和计划/控制交接。；2+2+2=6 | 深入完成 | 整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过） |
| [Cross-Embodiment Motion Planning by Coupling Body-Agnostic World Model with Differentiable Ego-Dynamics](https://arxiv.org/html/2610.41330v1) | 2026-11-02 | crossbodyactionspace不能共用dynamics→flatground下egomotion为body影响观测的接口，learnedworld+identifiedegodynamics模板→核验跨体可分前提与三分钟identification成本。；2+2+3=7 | 深入完成 | 整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过） |
| [TRACE: Target-State Risk-Aligned Conditional Execution for Embodied Tracking](https://arxiv.org/html/2610.41275v1) | 2026-11-02 | PPO跟随更久使原targetloss变碰撞→targetstate风险gate只调translation，与matchedslowdown/identicalarm控制区分时机→核验posttraining收益与execution安全不同。；3+2+3=8 | 深入完成 | 整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过） |
| [TinyAstral: Transferring Self-Evolving Harnesses to Tiny Generalist Manipulation Agents](https://arxiv.org/html/2610.41216v1) | 2026-11-02 | teacherharness优化能否迁student不明→pairedtest接纳harness edits、freeze后蒸馏同接口且跨四版本对应对照→核验脚手架能力与模型compute转移。；2+2+2=6 | 深入完成 | 整合 `AGENT-WORKFLOW`（[实际正文](../../../../books/part-07-agent/81-workflow.md)，actualPOST通过） |
| [Contact Imitation Interface: Transferring Dexterous Skills by Showing How Contact Unfolds](https://arxiv.org/html/2610.41028v1) | 2026-11-02 | humanfinger轨迹不等robotcontact→sharedcontactgeometry/接触优先retarget+relativecontactsurfaceplanner分低层指令→核验demo/动作的接触坐标接口。；2+1+2=5 | 深入完成 | 整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过） |
| [STAR: Steering Action Representations during Inference](https://arxiv.org/html/2610.41009v1) | 2026-11-02 | lateactionrepresentation失visualgrounding→late-layer residualupdate EMA保earlier对象方向，按proprio变化调mix→核验训练free干预与感知/执行分责。；2+2+2=6 | 深入完成 | 整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过） |
| [From Teleoperation to Long-Horizon Dexterity: Evaluating Visuomotor Skills and Offline Proxies for Dexterous Manipulation](https://arxiv.org/html/2610.40828v1) | 2026-11-02 | vloss常当机器人选policy依据→281policy受控representation选择主导，67metrics仅5在单family相关→核验offline shortlist不替真机/跨familyranking。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [CaPtain: A Pipeline for Post-Training Code-as-Policy Robot Agents](https://arxiv.org/html/2610.40799v1) | 2026-11-02 | multiturndeferred物理后果难assignrequestcredit→train时privilegedphysicalcritic逐request预测success变化、test无stateprivilege→核验asymmetriccritic和部署观测资格。；2+2+2=6 | 深入完成 | 整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过） |
| [WorldBridge: Bridging Video and Action for Task Generalization in World Action Models](https://arxiv.org/html/2610.40748v1) | 2026-11-02 | 预测视频与可执行动作泛化常混→OOD videoonly与稀疏actionlabel分开干预、双expert structuredattention→核验video coverage/bridgegrounding两项条件。；2+2+3=7 | 深入完成 | 已有覆盖 `MULTIMODAL-EMBODIED-VLA`（[实际核心](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，具体NC独核通过） |
| [Trainable Vector Quantization for Large Language Models](https://arxiv.org/html/2610.41822v1) | 2026-11-02 | discreteVQ难下游objective优化→trainablelatentweights+STE解码再blockKD→核验码分配/连续优化与真实低bit执行分开。；2+1+2=5 | 标准完成 | 已有覆盖 `INFER-TENSORRT-LLM`（[实际核心](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，具体NC独核通过） |
| [Implicit Assumptions About Tasks in Continual Learning](https://arxiv.org/html/2610.41792v1) | 2026-11-02 | task相似/变化常未说明对象→同underlyingtrajectory换partition/order/similarity受控实验→核验data/人为任务/learner三层统计不可互换。；2+1+2=5 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [SPT-Flow: One Integration, Many Futures in Continuous-Time World Models](https://arxiv.org/html/2610.41273v1) | 2026-11-02 | 有stochasticlatent不等worldmodel使用→matched/swapped与reanchor，free-runningrollout大部收益、latent添diversity却降meanaccuracy→核验监督shortcut与bestofK归因。；3+2+3=8 | 深入完成 | 整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过） |
| [TalentRL: Strategy-Guided Reinforcement Learning for Hierarchical Skill Routing](https://arxiv.org/html/2610.41143v1) | 2026-11-02 | talent选路贡献混terminaloutcome→same-task matchedtalentcontext干预差额训routing、执行另GRPO→核验两级credit权限。；2+2+2=6 | 深入完成 | 整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过） |
| [Where, When, and How Many Bits? Scaling Laws for SGD with Stochastic Rounding](https://arxiv.org/html/2610.41074v1) | 2026-11-02 | SR无偏不保证相同compute-risk→powerlawspectrum/frozenrandomfeatures/freshGaussiandata下前反向独立rounding的matchedbounds→核验averaging如何改precision/时间/模型取舍。；2+2+3=7 | 深入完成 | 整合 `TRAIN-PRETRAINING`（[实际正文](../../../../books/part-04-training-system/28-pretraining.md)，actualPOST通过） |
| [Before We Adapt: The Zero-Shot Generalization Bottleneck in Continual World Models](https://arxiv.org/html/2610.41041v1) | 2026-11-02 | 行为规则不变常当WM能复用→physicalcontext/observationrepresentation受控FourRooms反例→核验reuse前提与representationinvariance非自动。；2+1+2=5 | 标准完成 | 已有覆盖 `MULTIMODAL-WORLD-MODELS`（[实际核心](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，具体NC独核通过） |
| [When can Optimally Trained Transformers Achieve Near-Lossless Token Prediction for non-Markovian Data?](https://arxiv.org/html/2610.41038v1) | 2026-11-02 | finitewindow近似nonMarkov数据需条件→stationaryergodic仅渐近熵gap、限定Dobrushin复合收缩条件才几何界，另有depthM+1构造→核验表示/样本与近全局优化不等现实SGD已达。；2+1+2=5 | 深入完成 | 整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过） |
| [Density-Guided Bootstrap Boundaries for Latent World-Model Reinforcement Learning](https://arxiv.org/html/2610.41022v1) | 2026-11-02 | 固定imagination horizon不看trajectory可信→score-informed relativedensity hard/softstop+survivalweight actorcritic→核验代理非likelihood和Bellmancontract前提。；2+2+3=7 | 深入完成 | 整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过） |
| [Learning Clean Generative Processes from Noisy Measurements](https://arxiv.org/html/2610.42036v1) | 2026-11-02 | noisyviews仅能拟合高于observednoise后验→samplingcontinuationconsistency的唯一性条件补低noise→核验非Gaussian过程与clean生成边界；CIFAR通用机制非科学应用绕入。；2+2+3=7 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过） |
| [Optimizing Stochastic Policy Geometry for Few-Step Flow Reinforcement Learning](https://arxiv.org/html/2610.41949v1) | 2026-11-02 | coefficientpreservingstochasticpolicy不唯一→最小conditionalKL/update的Gaussianfamily几何闭式选择+scaleweights→核验fewstep策略几何而非泛称solver等价。；2+2+3=7 | 深入完成 | 整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过） |
| [What Standard Evaluations Hide About Detectors of Hijacked LLM Agents: Rare Attacks, Unseen Tools and Benchmark Transfer](https://arxiv.org/html/2610.41803v1) | 2026-11-02 | highAUROC部署可能全误报→2%baserate/negativecomposition/unseentoolcoverage排名反转与crosssourcechance→核验traceinput支持与calibration。；3+2+3=8 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [Reliability-Weighted Direct Preference Optimization: Penalized Weights for Robust Preference Learning](https://arxiv.org/html/2610.41588v1) | 2026-11-02 | labelnoise常全当correct或简单丢分歧→共同估reliability的closedformweight且单annotation识别需logn margin→核验robust优化与flip识别条件。；3+2+3=8 | 深入完成 | 整合 `TRAIN-DPO`（[实际正文](../../../../books/part-04-training-system/34-dpo.md)，actualPOST通过） |
| [From the Zoo to the BULLPEN: Sample-Efficient LLM Profiling via Multi-Channel Model Embeddings](https://arxiv.org/html/2610.41375v1) | 2026-11-02 | correctness-onlymodelembedding遗漏style/safety→answertext联合query/correctness并fewprobe对照→核验modelprofile信号与低cost可预测域。；2+1+2=5 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过） |
| [Coarse-Graining Optimal Transport for Rollout-Free Post-Training of Flow Matching](https://arxiv.org/html/2610.41269v1) | 2026-11-02 | 更OT直trajectory常当更好fewstep→coupling粗粒/continuoussource/spatialregularity分开控制，NFEdependent反侧→核验geometricstraightness与neuralrealizability不同。；2+2+3=7 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过） |

## 4. 证据与知识整合

每项使用精确v1；必要方法、核心评价、直接反侧、配置/成本与未披露字段保留在对应原始笔记，以下只收敛本项目判断与Books位置。142必要Source均经独立核验，另5项只按低分关闭深度，不伪称Methods完成。116I已actualPOST、26具体NC，所有Books普通已闭；未执行代码、训练或复现实验。

### [Flide](https://arxiv.org/html/2610.42148v1)

v1。保留逻辑branch树/物理stream分离与混合Attention、GDN/conv的完整fork边界；exact-arithmetic等价不替同硬软栈bits或通用质量/SLO保证，缓存/graph/模板对照差异限制全部加速的归因。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42148).

Books：整合 `INFER-SGLANG`（[实际正文](../../../../books/part-05-inference-system/51-sglang.md)，actualPOST通过）。

### [Subquadratic Attention with a Hierarchical Tree-Structured Indexer](https://arxiv.org/html/2610.42112v1)

v1。采用树层间累计选择概率与索引器本身成本的联合预算：固定每层p随树深退化，补偿p又可回近二次；roofline不是engine实测，十亿窗口也不是已验证质量。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42112).

Books：整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过）。

### [RangeSWA](https://arxiv.org/html/2610.42084v1)

v1。采用长窗裁剪同时改变conditioning mass与远程访问这一双重失配；whole-sequence连续DLM每轮重算，不等AR cache eviction。Summary/retrieval可改善局部长度质量，但完整路径仍有二次项，短窗也可更慢。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42084).

Books：整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过）。

### [CRoS](https://arxiv.org/html/2610.42054v1)

v1。乱序保留步骤内容可削弱删除造成的信息损失混杂，却不保持全局语义或认证faithfulness；只correct-rollout内辅助信用改变训练，sycophancy/refusal反侧必须与任务提升共同保留。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42054).

Books：整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过）。

### [Simple Features Beat Most AI Control Monitors](https://arxiv.org/html/2610.41713v1)

v1。采用作者×prompt与合法trigger/有效backdoor的控制资格：简单特征高分只证benchmark有捷径，不证既有monitor实际利用它；重建阈值、人口和小样本改变检测比较。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41713).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [Fair Cast](https://arxiv.org/html/2610.41073v1)

v1。采用master→served导出与served-loss消费两部件合同：两个已舍入副本的ratio看不到master lag；去掉lag也可失去正则收益，SR/EF增加同步、导出时间与内存，不签普遍质量改善。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41073).

Books：整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过）。

### [DecisionRank: On-Policy Distillation for Decision-Model Rerankers](https://arxiv.org/html/2610.42128v1)

v1。student对candidate ID首token logits排序；teacher依该固定排序teacher-force数字ID，一次forward给后续剩余item的条件反馈，reverse-KL与离线RankNet联合，不是teacher/student词表直接同坐标KL。 主要baseline文档预算不齐，附录才有同长度补对照；一B200 worker、8worker中位数的sequential-query测量，pointwise batch100，**排除了student排序成本**，故不采24.5x泛化为完整在线端到端收益。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42128).

Books：整合 `AGENT-RAG`（[实际正文](../../../../books/part-07-agent/76-rag.md)，actualPOST通过）。

### [Asynchronous Flow Map Language Models](https://arxiv.org/html/2610.42018v1)

v1。prescribed且state-independent schedule在所列正则条件下可保path marginal；learned/state-adaptive schedule一般不满足D_t^omega=D_tau，不能宣称仍精确p1。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42018).

Books：整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过）。

### [Peeling the Matryoshka: Extracting Ontological Structure from Retrieval Embeddings](https://arxiv.org/html/2610.41785v1)

v1。冻结三种embedding，MRL prefix kNN purity对permuted/reversed维序控制；gold concept词表/edge supervision训练线性ReLU order embedding，random truncation，再CLE tree与有环检查的edge扩展。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41785).

Books：整合 `MODEL-EMBEDDING`（[实际正文](../../../../books/part-02-model/12-embedding.md)，actualPOST通过）。

### [Stepwise-Querying: Distilling Reasoning without Access to Teacher Chain-of-Thought](https://arxiv.org/html/2610.41769v1)

v1。关闭于1+1+2=4：保留黑盒teacher逐步query监督与错误终答仍有有效步骤的局部采集边界，不进一步采用为新SFT算法或普遍训练结论。 [身份/日期与关闭边界](../_sources/daily-20261103/RESEARCH.md#evidence-41769).

Books：仅报告：局部证据不进一步采用，关闭依据见canonical。

### [GraphNIAH: A Benchmark for Long-Context Reasoning over Real-World Graphs](https://arxiv.org/html/2610.41704v1)

v1。采样citation **subgraph**强制acyclic，component皆tree，路径唯一，backbone与dead-end控制；不是完整citation graph可达性、更不是证明模型计算深度下界。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41704).

Books：已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过）。现有核心承载：Ch66 DeepRD、生成器复杂度与输出合同实际承载图深度/多路径评价，不把负选项退化当内部BFS证明；不声称已实现整篇recipe。

### [When Steering Shifts Discourse: Identifying and Intervening on Discourse-Level Changes due to Activation Steering in LLMs](https://arxiv.org/html/2610.41661v1)

v1。26 discourse dimensions经judge/人工过滤留15，120pairs部分moderate kappa(.48)、稀疏项PABAK；contrastive residual差向量纠偏，可同层/异层/orthogonalize，beta=k|alpha|。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41661).

Books：已有覆盖 `TRAIN-RLHF`（[实际核心](../../../../books/part-04-training-system/31-rlhf.md)，具体NC独核通过）。现有核心承载：Ch31宏/微方向副作用、target/related-control/OOD与joint-composition回归承载目标行为/风格分验；不声称已实现整篇recipe。

### [Saidzoda-Tajik-LFM-2.6B: Adapting a 2.6B Hybrid Model to Tajik Tool Calling, and What Continued Pretraining Takes Away](https://arxiv.org/html/2610.41576v1)

v1。关闭于1+1+2=4：保留本套Tajik CPT的tool格式/skill损失分拆，不把单适配模型/配方推广成普遍CPT遗忘规律。 [身份/日期与关闭边界](../_sources/daily-20261103/RESEARCH.md#evidence-41576).

Books：仅报告：局部证据不进一步采用，关闭依据见canonical。

### [BYOD: Build Your Own DLM - Efficient Autoregressive-to-Diffusion Language Model Conversion](https://arxiv.org/html/2610.41574v1)

v1。全层prompt/response/padding均改bidirectional visibility，同位置MASK prediction而非AR shift；rank1024 Q/V LoRA约4.1–5.8%参数，frozen base vocabulary reuse既有MASK。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41574).

Books：已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际核心](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，具体NC独核通过）。现有核心承载：Ch24 Lafa的mask/监督路径及PRISM LoRA/共享backbone、NFE/质量分账承载转换可行性不等净速；不声称已实现整篇recipe。

### [KV-Cache Patching: Tracing How and Where Fine-Tuned Behaviors Arise](https://arxiv.org/html/2610.41480v1)

v1。分prompt−1、prompt、all三层级cache替换；前两者仅差last-prompt一个token，不是第四层级；all每生成步需source与target两forward。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41480).

Books：整合 `MODEL-KV-CACHE`（[实际正文](../../../../books/part-02-model/19-kv-cache.md)，actualPOST通过）。

### [BlindToChange: AI Agents Can Find Changes When Asked But Do They Look When Needed?](https://arxiv.org/html/2610.41435v1)

v1。sameevent direct explicit-fact与indirect recommendation成对；**每模型**用low-effort三次皆obsolete的no-search filter，产生不同条件人群，另有五模型共同intersection才适合跨模型比较。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41435).

Books：整合 `AGENT-TOOL-CALLING`（[实际正文](../../../../books/part-07-agent/78-tool-calling.md)，actualPOST通过）。

### [From Transcription to Reformulation: Defining and Benchmarking Grounded Generative Speech Recognition](https://arxiv.org/html/2610.41292v1)

v1。same WenetSpeech TestMeeting音频切换normalization/meaning-preserving指令，把literal CER和语义/可读性分账；PACE构造同音实体+context，仍须按可靠acoustics转写，不由context批准改写。 无可比runtime，不采统一speech架构优越或新范式普遍胜ASR。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41292).

Books：已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过）。现有核心承载：Ch66实际audio target、rubric中的合法reformulation与literal metric分账承载核心；不声称已实现整篇recipe。

### [In-Model Context Compression with Agentic Soft Tokens for Long-Horizon LLM Agents](https://arxiv.org/html/2610.41291v1)

v1。冻结hybrid GDN模型早层先读完整uncached suffix；用localinnovation与endpointreadability双判，再boundedpool替softtoken，exact/action hard-token protection可能漏字段。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41291).

Books：整合 `AGENT-CONTEXT`（[实际正文](../../../../books/part-07-agent/75-context.md)，actualPOST通过）。

### [TraceSpec: Understanding and Improving Speculative Decoding for LLM Agents](https://arxiv.org/html/2610.41177v1)

v1。10k/2.5k states按source task分离，域×phase×长度分层；dynamic真实repo读取但edit/test反馈模拟，replay固定prefix非真实任务成功。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41177).

Books：整合 `INFER-SPECULATIVE-DECODING`（[实际正文](../../../../books/part-05-inference-system/48-speculative-decoding.md)，actualPOST通过）。

### [HyperRepair: Recovering Forgotten General Capabilities of Fine-Tuned Language Models](https://arxiv.org/html/2610.41147v1)

v1。每族共pretrainedbackbone，150无标签general prompts对base/FT末prompttoken逐层激活差归direction/logmagnitude，HyperNet一次产ladder RSN+promptgate。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41147).

Books：整合 `TRAIN-SFT`（[实际正文](../../../../books/part-04-training-system/29-sft.md)，actualPOST通过）。

### [Language Models Show Conformity Bias in RAG: When the Majority Endorses a Poisoned Claim](https://arxiv.org/html/2610.41012v1)

v1。关闭于1+1+2=4：固定200题Gemma12B毒多数配对只给局部行为边界，不采用为新防御或普遍信任机制。 [身份/日期与关闭边界](../_sources/daily-20261103/RESEARCH.md#evidence-41012).

Books：仅报告：局部证据不进一步采用，关闭依据见canonical。

### [Fewer Heads, Fewer Memories: Pruning Redundant Attention Heads Suppresses Verbatim Memorisation](https://arxiv.org/html/2610.40974v1)

v1。Pythia2.8/6.9B各20k memorized、GPT2XL4.8–5.59k，greedy k=16/32/50 extractability；frozenweights用STE headgates在heldout Wikitext/LAMBADA学，r=1、1000steps、取最低batchratio不是严格全域perplexity约束。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40974).

Books：整合 `MODEL-MULTI-HEAD-ATTENTION`（[实际正文](../../../../books/part-02-model/15-multi-head-attention.md)，actualPOST通过）。

### [Better Retrievers, Worse Labels: How Incomplete Relevance Judgments Distort Abstention Evaluation in Conversational RAG](https://arxiv.org/html/2610.40966v1)

v1。RECOR858devturns/211dialogues、top5、BM25→Fusion/Hybrid训练选weights；officialBM25 reproduction与新abstention分析分责（RETECO本身不测abstention）。 A100/L4 BF16 greedy、densefloat16部分T4，不采性能主张。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40966).

Books：整合 `AGENT-RAG`（[实际正文](../../../../books/part-07-agent/76-rag.md)，actualPOST通过）。

### [Adaptive Personalization Under Preference Epistemic Uncertainty](https://arxiv.org/html/2610.40930v1)

v1。500dialogues×3人、五语言选strategy分布定义acceptable集合；25,006turns/250persona/2939conversation synthetic计划drift，MCQ二正二负chance50%与FRGdominantstrategy judge合同不同。 GenericGRPO对照与unseenpersona支持局部训练增量，human偏好有限/syntheticjury/UA用户simulator不是部署真实人满意；不采全文化最佳strategy或真实在线oraclestate已可得。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40930).

Books：整合 `AGENT-MEMORY`（[实际正文](../../../../books/part-07-agent/77-memory.md)，actualPOST通过）。

### [CoFiBreak: A Coarse-to-Fine Diversity Reward for Effective Multi-Turn Jailbreak](https://arxiv.org/html/2610.40926v1)

v1。分效用/多样性奖，LEACE仅使intent线性不可读非完全去语义，固定taxonomy/APIs可漏新策略；coarse perturn贡献而非group共享常数（后者GRPO中心化消掉），fine组内/历史buffer余弦距。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40926).

Books：整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过）。

### [The Generative Gap Between Speculative Drafter and Continuous Diffusion Language Model](https://arxiv.org/html/2610.40847v1)

v1。固定BOS/MASK deterministicbackbone、head只读上一sampletoken且无共享latent/持久headstate时，firstorderconditional projection KL=遗漏历史conditionalMI之和；标准identity只约束该明确接口，RNNhead可逃，不能指原DSpark-native/AR一般都受界。 采用accesshistory/feedbackiteration/verification分轴，不采continuous必然更强或wallclock优势。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40847).

Books：整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过）。

### [Li$^{2}$SAO: Lifting Light Single-Rollout Asynchronous RL Optimization via Group-Relative Actor-Critic Bootstrapping](https://arxiv.org/html/2610.40726v1)

v1。冷critic来自policycheckpoint、freezeattention只trainMLP/valuehead，非原SAO scaledvaluepretrain的等价复现。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40726).

Books：整合 `TRAIN-PPO`（[实际正文](../../../../books/part-04-training-system/32-ppo.md)，actualPOST通过）。

### [Less Loss, Fixed Weights: Logit Corrections for Forgetting](https://arxiv.org/html/2610.42000v1)

v1。DCLM一shard分FIT/EVAL各≥1Mtexttokens，baseIDs用一probesentence核tokenizer不能cert全表；mask掉special/added/outofsharedV，损失为条件regularvocab非原fullvocab。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42000).

Books：整合 `TRAIN-SFT`（[实际正文](../../../../books/part-04-training-system/29-sft.md)，actualPOST通过）。

### [DAMI: Dual-Axis Memory Initialization for Enhanced Long-Context Retrieval in Gated Linear Attention](https://arxiv.org/html/2610.41994v1)

v1。decay expA×softplus(z+b)内timescale与gate-sensitivity耦合；geometric head τ与low-high-low层profile分开给target，按layeractivation先bisection找b匹配mean sigmoid，再A=-logτ-logmean softplus校正同b的decay，非简单各参独立init。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41994).

Books：整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过）。

### [Completeness and Cost of Retrieval Structures for Multi-Tool Requests in LLM Agents](https://arxiv.org/html/2610.41905v1)

v1。ToolRet7961query/44453tools/35**各subpool**、queryonly非原fullcorpus，single/multitarget分层能反转flat/COLT/decomposition次序。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41905).

Books：已有覆盖 `AGENT-TOOL-CALLING`（[实际核心](../../../../books/part-07-agent/78-tool-calling.md)，具体NC独核通过）。现有核心承载：Ch78集合cardinality、整组覆盖不等执行与cutoff反转承载多tool completeness核心；不声称已实现整篇recipe。

### [Task Vectors Can Be Linearly Decomposed into Interpretable and Controllable Components](https://arxiv.org/html/2610.41743v1)

v1。candidateunembedding共享label方向TR、goldlabelcontrast TL、regularizedmetric投影+residual固定，BO α/β后norm总干预量；metric是直接readoutproxy未计算后续真实Jacobian，TR/TL非分离完整内部认知过程。 采用有标签低维控制/搜索单位，非发现唯一taskrecognition电路或普适latent升级。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41743).

Books：整合 `AGENT-PROMPT`（[实际正文](../../../../books/part-07-agent/74-prompt.md)，actualPOST通过）。

### [From Training Exposure to Membership Evidence: A Controlled Study of OLMo 2](https://arxiv.org/html/2610.41732v1)

v1。1B官方50Bmidtrain seed42control/treat相同order/optimizer，7814docs联合替换.135%tokens（chunk位置.197%），4832verifiedunseen singleexposure pairs按length/preloss匹配后coinflip；manifest/independentaudit匹配placement，不是隔离单document其余全不变的个体效应。 采用matchedcounterfactual、collection vsindividual与forgetting时间轴边界。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41732).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute](https://arxiv.org/html/2610.41720v1)

v1。浅L/4→L/2→L复制weights+Adamstate且后独立学，最后middle m=4重复r2共享；早省FLOPs供晚loop，连续tokenclock不restartLR。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41720).

Books：已有覆盖 `TRAIN-PRETRAINING`（[实际核心](../../../../books/part-04-training-system/28-pretraining.md)，具体NC独核通过）。现有核心承载：Ch28成长untied与最终tied-loop、训练FLOPs/参数/推理分别计费承载核心；不声称已实现整篇recipe。

### [TSBPO: Tree-Structured Branching for Policy Optimization in Interactive Language Agents](https://arxiv.org/pdf/2610.41697v1)

v1。只采用factual prefix/replay/训练row分存与descendant-local credit的边界：恢复snapshot保原deadline，replay不制造训练row；局部response-score identity不授adaptive sampling无偏、allocator校准或全局收敛。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41697).

Books：整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过）。

### [Does Reasoning Make Language Models Agree?](https://arxiv.org/html/2610.41691v1)

v1。九模型两developer、三二分类tabular任务，sameinputs，reasonon/off或effortnone/high为干预；各model/setting/resample用独立2000validation拟合balancedaccuracy阈值，5stochasticresamples与pair25组合并非25独立模型。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41691).

Books：已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过）。现有核心承载：Ch66逐item×judge错误矩阵、agreement/共错/null与共同误校准承载核心；不声称已实现整篇recipe。

### [GRIT: Gradient Masking for Visually Misgrounded Tokens in Text-Rich Reasoning](https://arxiv.org/html/2610.41629v1)

v1。600 **correct** responses按textdensity/tasktype各150，GPT5标误读后human双核，只支持conditionalCVMR；低mass/highentropy关联是proxy非causalgrounding。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41629).

Books：已有覆盖 `TRAIN-GRPO`（[实际核心](../../../../books/part-04-training-system/33-grpo.md)，具体NC独核通过）。现有核心承载：Ch33 outcome分mask、VPPO视觉proxy的实际loss归约及PEAR/OVC非truth承载本次有限核心；不声称已实现整篇recipe。

### [SCRBench: Beyond Equivalence Checking for Semantic Change Reasoning in Code](https://arxiv.org/html/2610.41562v1)

v1。418短MBPP函数规范AST，九deterministic变换、每种最多一次/至多一个altering，逐prefix测试/timeout筛；完整valid sequences集合防多合法历史误罚。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41562).

Books：已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过）。现有核心承载：Ch66 OrderProbe重建不等意义与代码保持/改变、tests非等价证书共同承载核心；不声称已实现整篇recipe。

### [Hybrid Computer Use: A Unified Programmatic, Semantic, and Visual Interface for General Agents](https://arxiv.org/html/2610.41432v1)

v1。采用压缩前绑定稳定AX reference、live每step resolve与跨channel mutation失效working-state的执行合同；layout lease只核geometry，不认证内容语义，evaluated与released版本必须分开，GUI省步也不保全模型更快。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41432).

Books：整合 `AGENT-TOOL-CALLING`（[实际正文](../../../../books/part-07-agent/78-tool-calling.md)，actualPOST通过）。

### [SparseGDN: Chunk Sparse in Linear Attention](https://arxiv.org/html/2610.41420v1)

v1。64chunk四16块仅保inverse对角+邻块是近似，非dense等价；event pair-head mask略readcorrection/write但保全部gapdecay，token输出均计算。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41420).

Books：整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过）。

### [What We Keep of What We Forget: Replacement Operators and Routing Semantics in Training-Free MoE Expert Pruning](https://arxiv.org/html/2610.41366v1)

v1。固定mask/calibration/eval后仅替换被剪slot：constant/r32tilt（jointinput低秩ridge）/survivorproxy/remap/keep/renorm/compensation；component reimplement不是完整MoRA/ConMoE/COMPEL复现。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41366).

Books：整合 `MODEL-MOE`（[实际正文](../../../../books/part-02-model/21-moe.md)，actualPOST通过）。

### [Context as Infrastructure: Knowledge Compilation for Retrieval in Agentic Systems with Harnesses](https://arxiv.org/html/2610.41172v1)

v1。spanpresence只验证定位，**不证明claim entailment或完整性**；不采用原文“小extractor因此safe”的无条件说法。 采用projection成本与gate审计边界，部署定义不是production实验。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41172).

Books：已有覆盖 `AGENT-RAG`（[实际核心](../../../../books/part-07-agent/76-rag.md)，具体NC独核通过）。现有核心承载：Ch76版本inventory→claim/support-span/typed provenance→独立entailment与renderer分责承载核心；不声称已实现整篇recipe。

### [Lineage Is Memory: Parent Inheritance and Feedback Disclosure in Short-Budget LLM-Guided Optimization](https://arxiv.org/html/2610.41157v1)

v1。2×feedback grid parentbest继承/seedreset，各轮fullsearch接受且holdout仅末读；parent同时改变textinheritance、residualfailure暴露与multistepedit，不独称memory单因素。 可采用继承×反馈可见性×acceptance交互与负面边界，不把熟悉evolveharness本身当新机制。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41157).

Books：已有覆盖 `AGENT-PROMPT`（[实际核心](../../../../books/part-07-agent/74-prompt.md)，具体NC独核通过）。现有核心承载：Ch74 parent继承、反馈buffer与acceptance实际状态承载本次lineage-memory核心；不声称已实现整篇recipe。

### [MUON-RT Reusing the Teacher's Trajectory for Momentum-Free Muon for LLM Self-Distillation](https://arxiv.org/html/2610.41104v1)

v1。teacher-student displacement在constantLR/zerodecay下储存历史**applied updates**非rawgrad momentum；径向移除+spectralnormalize后与当前gradient NS结果后混，FSDP matching-shard/allreduce/fullmatrix gather与临时workspace不等无通信/零peak。 SDFT Qwen7B tool use采用域，2H10080GB/FSDP2，32prompts×1rollout/252steps，1024+1024，BF16compute/FP32master+teacher，三seed，两LR择较好与paperbaseline来源差保留。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41104).

Books：整合 `TRAIN-PRETRAINING`（[实际正文](../../../../books/part-04-training-system/28-pretraining.md)，actualPOST通过）。

### [Capability-Grounded Agentic Planning](https://arxiv.org/html/2610.41040v1)

v1。catalog normalized fieldnames编Available、application明确提供domainpre/add/delete；LLM只parse requestedoperations+userspans不写prerequisites，terminalSuccess按operationidentity。 采用证书资格与执行边界，不声称production安全。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41040).

Books：整合 `AGENT-TOOL-CALLING`（[实际正文](../../../../books/part-07-agent/78-tool-calling.md)，actualPOST通过）。

### [Kernel-based Interpolatory Methods for Context Compression of Attention Mechanisms](https://arxiv.org/html/2610.40943v1)

v1。共同numerator+denominatoraugmentedkerneloperator，Gaussian分norm/direction与meancenter稳定solve，exactattentiontranslationinvariance不等reducedinterpolant也完全translationinvariant（exactnode转移）。 采用目标/数值秩/成本边界，无压缩普适质量保证。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40943).

Books：整合 `INFER-KV-CACHE`（[实际正文](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，actualPOST通过）。

### [Agentic World Modeling for Agent Test-time Scaling without Environment Replica](https://arxiv.org/pdf/2610.40927v1)

v1。采用每transition隔离消费者从fixed s0只读grounding、再按想象history推后继并只让选定action真实commit的分责；它不物化hypothetical state，one-step真实obs回灌也不是free-running误差保证。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40927).

Books：整合 `AGENT-PLANNING`（[实际正文](../../../../books/part-07-agent/79-planning.md)，actualPOST通过）。

### [Incongruence-Aware Evaluation of Multimodal Speech Emotion Recognition in Audio Large Language Models](https://arxiv.org/html/2610.40883v1)

v1。lexicon均VAD+MSPregressor音频VAD，trainGMM高meanposterior是**代理responsibility**非已校准真实冲突概率。 采用评价对齐/条件范围。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40883).

Books：已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过）。现有核心承载：Ch66原声/文字proxy、reader人口与label/pref/quality分责承载核心；不声称已实现整篇recipe。

### [Safin-1.5: Safety-Native Architecture and Verifiable Reasoning for Recursive Safety Improvement](https://arxiv.org/html/2610.40751v1)

v1。MARCH/SafetyState与REX/ReSI既有机制组合不全部记新增；具体新接口保fullmodel训练→excisedmodel redteam/eval/gate→部署，避免直接训public后危险能力再长；同250Mdata/order/seed的full再excise对directpublic与RMU局部支持，仍WMDPchoiceproxy非知识绝灭。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40751).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [Prevented is Not Protected: What Attack Success Rate Hides about RAG](https://arxiv.org/html/2610.40742v1)

v1。四同query/target/model/decode clean/poison×defense输出，prevention-introduction=N与cleanchangeH/Γ=N+H并报，Γ独正可只因clean更坏。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40742).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [Matching Workloads to Blackwell: Power-Resolved Benchmarking of NVIDIA B200 and B300 across HPC and AI Workloads](https://arxiv.org/html/2610.41919v1)

v1。两独立管理8GPU cluster，host/driver/build不同；CV device-resident重用input，30/100 inference与15/50 training warmup/measure，单run spot波动2–4%非独立重复。 采用stack/workload身份核验，不采采购推荐或HPC科学应用结论。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41919).

Books：已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过）。现有核心承载：Ch66 backend/runtime身份与Ch70完整测量链共同承载，不把两独立cluster功率差归唯一kernel；不声称已实现整篇recipe。

### [Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn](https://arxiv.org/html/2610.41825v1)

v1。Ouro1.4B24层×4/Huginn4核×32，teacherforced固定chains，FP32/TF32off精确prefill+首输出、后存量化，不是混合流量。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41825).

Books：整合 `INFER-KV-CACHE`（[实际正文](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，actualPOST通过）。

### [MemX: Memory-Aware Automatic Parallelism for Cross-Vendor Heterogeneous GPU Training](https://arxiv.org/html/2610.41525v1)

v1。stage recompute full/selective/none由hardfit+soft time/memory/variance权重选，Φ加权归一积是用户偏好非质量真值；sequence/head/querygroups搜索会改模型/workload，不能全当同artifact并行优化。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41525).

Books：整合 `TRAIN-DISTRIBUTED-TRAINING`（[实际正文](../../../../books/part-04-training-system/36-distributed-training.md)，actualPOST通过）。

### [HiState: Hierarchical Prefix Cache Management for Hybrid LLM Serving in Agentic Workloads](https://arxiv.org/html/2610.41508v1)

v1。内部prefix突变/回退需≤boundary recurrent checkpoint，不能截断state；KV匹配整段但恢复只读一state。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41508).

Books：整合 `INFER-SGLANG`（[实际正文](../../../../books/part-05-inference-system/51-sglang.md)，actualPOST通过）。

### [LLM Fine-Tuning Workloads: Characterization, Challenges, and Opportunities for Serverless AI](https://arxiv.org/html/2610.40983v1)

v1。关闭于1+1+2=4：失败profiling、局部feasibility与通信统计不推出新scheduler或普遍serverless自动配置能力。 [身份/日期与关闭边界](../_sources/daily-20261103/RESEARCH.md#evidence-40983).

Books：仅报告：局部证据不进一步采用，关闭依据见canonical。

### [ARK: Avoiding Routing Collisions for KV Cache Transfer in Disaggregated LLM Inference](https://arxiv.org/html/2610.41160v1)

v1。长KVflow按known RDMA fivefield反求sourceport选spine，perpeer/dport启动hashmap；PTP+异步RESERVE/RELEASE按(t,id)较小赢/冲突重hash，非硬全局无碰撞，失release/linkhash变/更深Clos未充分容错。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41160).

Books：整合 `INFER-PD-DISAGGREGATION`（[实际正文](../../../../books/part-05-inference-system/55-pd-disaggregation.md)，actualPOST通过）。

### [Understanding the Energy Cost of Quantized Agents on Shared GPUs](https://arxiv.org/html/2610.41672v1)

v1。CPU package+GPU board cohort启动到drain能耗/独立验证success，失败/watchdog/尾solo皆入，排load/reset/verification，不是wallplug。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41672).

Books：已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过）。现有核心承载：Ch66 AgentReplay live-quality与Ch70 successful-goal计量/operating-point共同承载；不声称已实现整篇recipe。

### [Search When Needed, Proceed When Reliable: Metacognitive Reliability Supervision for Efficient Agentic Search](https://arxiv.org/html/2610.41738v1)

v1。50k训练state每题one、五dataset×32localconclusions→100bins≥50support Gaussian镜像h.055校准Umean与judge accuracy；非单调保证/真概率。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41738).

Books：整合 `AGENT-RAG`（[实际正文](../../../../books/part-07-agent/76-rag.md)，actualPOST通过）。

### [KITE: Retrieval as a Decision Procedure for Long-Term Conversational Memory](https://arxiv.org/html/2610.41521v1)

v1。sourceprovenance保留、provisionaltopics跨3sessions/2月consolidate；typed select/where/pipe语法同型union/异型intersection/tempfilter/binding，拒unresolvedrefs，预定义relax首非空/lexicalfallback标非structured。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41521).

Books：整合 `AGENT-MEMORY`（[实际正文](../../../../books/part-07-agent/77-memory.md)，actualPOST通过）。

### [Fidelity Synopses: Pre-Execution Plan Selection for Approximate Vector Search](https://arxiv.org/html/2610.41407v1)

v1。采用按query/cell和index-config估计recall@100 fidelity synopsis来路由的资格，不将ANN fidelity当relevance/答案真值；lookup、catalog驻留与CPU制备都计费，选择合成的均值不是线上p99或drift质量证书。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41407).

Books：整合 `AGENT-RAG`（[实际正文](../../../../books/part-07-agent/76-rag.md)，actualPOST通过）。

### [AI evaluators favor job applications written by certain AI models, independent of candidate quality](https://arxiv.org/html/2610.41866v1)

v1。500CV×11writer=5500letters、9judge×3doc条件×4run414k评分。 仅采用writer×judge与stylecue的技术评价控制，不作招聘排序、雇佣建议或法律歧视结论；未核代码/复现。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41866).

Books：已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过）。现有核心承载：Ch66 SelfPIR身份/source/质量gap改写cue与format-residual同题反退承载writer×judge核心；不声称已实现整篇recipe。

### [Renegotiable Options Fail to Prevent Hold-Up Between Two Profit-Maximizing Frontier LLM Agents](https://arxiv.org/html/2610.40961v1)

v1。关闭于1+1+2=4：两模型既定strategic game的行为反例不提升为一般人类合同效应或通用Agent协作机制。 [身份/日期与关闭边界](../_sources/daily-20261103/RESEARCH.md#evidence-40961).

Books：仅报告：局部证据不进一步采用，关闭依据见canonical。

### [Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention](https://arxiv.org/html/2610.42147v1)

v1。L2 indexkeys→pool4→每512块Ward mutualmerge/bucketmax16/8均值，closedbucket immutable；flat topbucket→expand长距4096+sink4/window512，全queryheads同list；Tree分层beam为O(TlogT) indexer，flat仍二次。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42147).

Books：整合 `MODEL-SELF-ATTENTION`（[实际正文](../../../../books/part-02-model/14-self-attention.md)，actualPOST通过）。

### [ACCT: Asymmetric Cross-LLM Context Transfer](https://arxiv.org/html/2610.42116v1)

v1。源[target同族]处理context+query，Cartographer按query/layer/KVhead评分；Allocator每physicalKVhead保tail32，sigmoid capacity共享λ+总数守恒round，训练容量非逐query自适应；Compiler同token原position sourceKV affinebridge+sharedcontext residual，target只读query/输出。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42116).

Books：整合 `INFER-KV-CACHE`（[实际正文](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，actualPOST通过）。

### [CausalWAM: Learning the Causes of Actions in World Action Models](https://arxiv.org/html/2610.42096v1)

v1。形式定理是同noise pathwise coupling、f/估f同image diffeomorphism、fullsupport连续、每actionJacobian行span与固定M支持不取消、估机制支持≤true支持，才由共同det-permutation+blocktriangular得action-relevant block可逆且不含nuisance；不是仅观察同分布即可识别。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42096).

Books：整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过）。

### [When Does Test-Time Search Help World Action Models? An Empirical Audit of Candidate Selection and Simulator Integrity](https://arxiv.org/html/2610.41970v1)

v1。采用同candidate pool的oracle-vs-random headroom、实际selector与render integrity三层分验；clean-render oracle的episode区间跨零且未达power gate，不签搜索普遍无用或确认null，pruning只测时不替质量验收。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41970).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [Dynamical Memory Transformer: Selective Recurrent Memories with Constant Cost Attention](https://arxiv.org/html/2610.41850v1)

v1。采用多个complexdiagonal leak units保存当前state、decoder按unit地址读取的有损容量构造；理想associative scan的log depth与实际host串chunk不同，固定state不保历史无损，LM质量/无Flash基线反侧不支持现代LLM净速。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41850).

Books：整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过）。

### [What Should LLMs Forget: Reinforcement Unlearning of Knowledge Associations](https://arxiv.org/html/2610.41616v1)

v1。KA第一knowledge token条件分布，reference KL在固定context的local梯度并非生成context全objective完整梯度；binary tokenreward只按推定reference方向近似，拒答/高entropy不证retrain或权重忘却。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41616).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [Real Computation or Merely Naming? A Pre-Registered Mechanism Audit of 25 Cognitive-Architecture Modules in an LLM-Based Agent System](https://arxiv.org/html/2610.41604v1)

v1。25modules四问静态trace→11modules+secondIIT的12 interventions/61frozencriteria，不把名字/执行到达或log当control consumer。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41604).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [Verify--Backtrack Loop: Structured Precondition Recovery for Long-Horizon Language Agents](https://arxiv.org/html/2610.41564v1)

v1。instructionroot/activegoal双horizon：Verify在activation/failure/materialchange置due，alignedblocked admissibleprereq→Push/misaligned→parent/completePop；unknown或缺合法p先执行，不被叫安全abstain。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41564).

Books：整合 `AGENT-PLANNING`（[实际正文](../../../../books/part-07-agent/79-planning.md)，actualPOST通过）。

### [Specification-Guided Generation for Large Language Models](https://arxiv.org/html/2610.41511v1)

v1。先精确SMT residual feasible domain→grammar值集合，singleton直接propagate，否则greedy选择；soundness基于可满足输入/精确domain/grammar等价与solver成功，每prefix可延伸，不保证每solution可生成/语义意图真。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41511).

Books：整合 `INFER-SGLANG`（[实际正文](../../../../books/part-05-inference-system/51-sglang.md)，actualPOST通过）。

### [EvoMCP: Co-evolving MCP agents and training data](https://arxiv.org/html/2610.41479v1)

v1。新命题只instructiongoal、copiedobservableinitialstate、verifierbindings作为**同一candidate**共同演化：criteria变才改checks，env变保criteria但重bindobservable references；positive+targetednegative tests及sourceevidence不等形式可解，最终teacher原生verifier-pass才入SFT。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41479).

Books：整合 `TRAIN-DATA`（[实际正文](../../../../books/part-04-training-system/27-data.md)，actualPOST通过）。

### [Evidence-Guided Recovery for AI Agents with Ambiguous Tool Outcomes and Partial Execution](https://arxiv.org/html/2610.41453v1)

v1。approvedDAG/目标0或1、distincttargets/keys、append/replacement/compensation资格分开；knownfiniteinitialsupport与完整未来attemptsequence/commitdelay/positivepriors是强已知transition输入，**不是只capability可观测就获得**。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41453).

Books：整合 `AGENT-WORKFLOW`（[实际正文](../../../../books/part-07-agent/81-workflow.md)，actualPOST通过）。

### [Cross-Interface Authorization for AI Computer-Use Agents](https://arxiv.org/html/2610.41397v1)

v1。versionedentry→durablesink inventory/graphcut witness、typednormalizer canonicaleffect与**state-indexed actualtransition refinement**分开；policy effect相同同state同decision但route-specificticket不可携带，route mismatch原票atomicfence再freshprepare；newticket同task/request仍同IK防跨route重复。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41397).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [Ask on Demand: Targeted Peer Communication for Parallel Agentic Systems](https://arxiv.org/html/2610.41378v1)

v1。三agent独立env同任务，need/known/decision request冻结→0.6B gate approve/deny→BM25 peer completedrecords单最高passage→冻结peer citedanswer，排pending/laterrecords与peer曾收reply，no-positive直接insufficient；回答不新env操作，requester自验。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41378).

Books：整合 `AGENT-MULTI-AGENT`（[实际正文](../../../../books/part-07-agent/82-multi-agent.md)，actualPOST通过）。

### [LEAP: Efficient LLM Inference Scheduling with Generalizable Length Prediction](https://arxiv.org/html/2610.41359v1)

v1。prefill非末lateblock末prompttoken→sourcefit标准化冻结→Ridge sqrt(length) clip后平方；sqrt只改变短/长误差权重非最优调度证明。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41359).

Books：整合 `INFER-SCHEDULING`（[实际正文](../../../../books/part-05-inference-system/56-inference-scheduling.md)，actualPOST通过）。

### [Subliminal Reinforcement Learning: traits travel through a judge's scores](https://arxiv.org/html/2610.41301v1)

v1。采用scalar reward也可传递teacher偏好的训练channel与update-compatibility诊断：student自采carrier并不隔绝蒸馏；首步Euclidean分析不等Adam因果，多数直接行为未确立，disposition自述不签真实伤害或潜在意图。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41301).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [Self-Improvement with Auxiliary Rewards: Learning from Verified Traces and Evaluating Transfer](https://arxiv.org/html/2610.41296v1)

v1。采用tiny auxiliary偏好在advantage标准化后可变强、并激活unanimous/all-wrong人口的边界；SC/UID仍是局部confidence/entropy代理，不认证过程正确。Permute与same-pool WSFT反侧须保，宏均值与prompt-weighted跨零CI不是同一estimand。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41296).

Books：已有覆盖 `TRAIN-GRPO`（[实际核心](../../../../books/part-04-training-system/33-grpo.md)，具体NC独核通过）。现有核心承载：Ch33 29190正确内reference-NLL偏好、TTRV常数抵消与CONCUR tiny-aux/ceiling承载核心；不声称已实现整篇recipe。

### [ImplicitHop: Evaluating knowledge integration across context and memory](https://arxiv.org/html/2610.41169v1)

v1。仅采用单跳信息可取得、组合与输出合同分开验收的边界；memory-filter人口与representation同时变化，不能由隐式hop任务结果建立普遍composition不可能性或内部信息消失结论。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41169).

Books：已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[实际核心](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，具体NC独核通过）。现有核心承载：Ch66原/synthetic-worlds24427、arity12176与DeepRD合承单跳取得/组合/输出分验；不声称已实现整篇recipe。

### [LLM Detoxification via Transition-Aware Reward-Guided Representation Sampling](https://arxiv.org/html/2610.41165v1)

v1。仅采用防御用token-risk selector的coarse→fine候选消费与明确fallback：全无合格candidate仍minimum-return，故不是硬安全约束；proxy、类别排名、PPL/utility和完整费用必须联合验收，不采有害方向或payload。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41165).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [Counterfactual Pairwise Augmentation Improves Small Pointwise LLM Judges](https://arxiv.org/html/2610.41149v1)

v1。samequery/criterion原pointwise项→DeepSeekV3.2合成label-flip→R1双order audit/retry→保两order，与每项两student-correct rationales（失败用teacher）共同SFT，部署仍pointwise。 采用same-source label-flip监督与部署评分合同，不签人工真值/边界唯一识别。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41149).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [When Should AI Agents Ask? Clarification Requests Under Limited Human Attention](https://arxiv.org/html/2610.41129v1)

v1。每task一个missingrequirement、known p<1/α>0、搜索条件iid且成功可观察且正确、人答案也正确；人availability跨period iid，先submit后见availability再serve最多一问与独立work/search并行，κ提交/η回答/延迟/搜索分账。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41129).

Books：整合 `AGENT-PLANNING`（[实际正文](../../../../books/part-07-agent/79-planning.md)，actualPOST通过）。

### [Confident Fools or Careful Searchers? A Behavioural Study of When LLMs Search Beyond Their Static Internal Memory](https://arxiv.org/html/2610.41124v1)

v1。400MCQ四域×ik/ok×50，2025Nov17–18文章不是知识cutoff证据；generic ik与articlefactoid ok不同构造，103重叠articles、5重复题/35ok复用文章、key/date/可检索性瑕疵且无human gold。 采用触发可观测性与cue控制，不推荐产品或作原生自知排名。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41124).

Books：已有覆盖 `AGENT-TOOL-CALLING`（[实际核心](../../../../books/part-07-agent/78-tool-calling.md)，具体NC独核通过）。现有核心承载：Ch78 necessity/Blind的主动核验与Ch66 temporal-cue控制承载触发可观测性核心；不声称已实现整篇recipe。

### [Predicting Human-Gain Curves under Local Proxy Optimization from Repeated Ratings](https://arxiv.org/html/2610.41114v1)

v1。固定pool/固定proxy的positive rawscore exponentialtilt、Var(r)>0且bounded或jointCGFC4，局部Δ(d)=A√d+Bd+O(d^1.5)；A是alignment、B含mixed thirdmoment和proxy-skew坐标校正，不由reliability单独给出。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41114).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [Calibration of Large Model Quantization based on HiFloat4 Format](https://arxiv.org/html/2610.41112v1)

v1。采用目标格式的hierarchical scale/grid/metadata和weight-only/WA角色分责；metadata另加.5bit，Eq11/13未闭不补实现，模拟NPU结果不授native kernel速度，局部任务退步禁止普遍格式优势。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41112).

Books：已有覆盖 `INFER-TENSORRT-LLM`（[实际核心](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，具体NC独核通过）。现有核心承载：Ch49 HiFloat12635 metadata/角色、23202目标grid与SchurReplay校准/执行资格承载核心；不声称已实现整篇recipe。

### [CIRCE Divines LLM Task Complexity from Constraint Structure](https://arxiv.org/html/2610.41089v1)

v1。Qwen27B无answer抽取变量/因子/约束/query→确定compiler→41统计或六层GIN64d→graph sum/mean/querysum/std→histGB；显式约束错漏不能靠图预测补成真规范。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41089).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [ReplayRCA: Measuring Post-hoc Diagnosis and Live Oversight of Agent Failures by Counterfactual Replay](https://arxiv.org/html/2610.41025v1)

v1。确定dictstate replay每条stored observation逐byte核，单(t,a')替换后同worker独立k5续跑，减同step原action placebo；free文本丢弃/截断避免携带plan，只测可修复干预不识别历史根因唯一位置。 采用placebo-corrected repair与解释/监督/根因标签分责，不作厂商序或production小model保证。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41025).

Books：已有覆盖 `AGENT-REFLECTION`（[实际核心](../../../../books/part-07-agent/80-reflection.md)，具体NC独核通过）。现有核心承载：Ch80 38610同failure/candidate、原action placebo与executor匹配/独立续跑承载repair而非历史根因；不声称已实现整篇recipe。

### [Opening the Box Changes the Cat: LLMs Detect Chain-of-Thought Monitoring - What now?](https://arxiv.org/html/2610.40946v1)

v1。采用会话反馈、monitor可见trace与实际行为/effect分离的防御测量，不由最高自述级别推稳定belief；OperationTime/Sonnet4.5的L4仍有1%、L5为0，正文有限人口不授弱trace普遍可检或生产阻断。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40946).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [The First Few Tokens Matter: Understanding Chain-of-Thought Controllability](https://arxiv.org/html/2610.40939v1)

v1。只采用首token/开头模式的局部控制瓶颈：受限prefill或首token约束可改善addition/style，却不能继承到suppression；opening entropy读数与控制任务/生成条件须分别绑定。控制成功不证明真实faithfulness或安全，不复述可复用payload或攻击步骤。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40939).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [Beyond Plausible Prediction: Safety Sufficiency in Web World Models](https://arxiv.org/html/2610.40798v1)

v1。只预测前(g,p,o,candidatea)→future/evidence/consequence/risk/ExecuteAskBlock，risk0/.8/1 ordinal非概率、从未执行；未来reference是构造非真实rollout。 只采用readout恢复≠授权反事实辨识/score direction≠threewaycorrect边界，不含payload/部署安全保证。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40798).

Books：整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过）。

### [More Rules, Longer Lists? Benchmarking Self-Evolving Agents on a Hidden-Rule Curriculum](https://arxiv.org/html/2610.40758v1)

v1。20chain×4level=80slots，hiddennamedclass规则累加；反馈只revealedm0+nonmember，practice允许例外表过关、test另m1/m2与七nonmember，clean/singlecell分母随level变，下降不能唯一归忘却。 采用practice奖励、类假设资格、state写入/未知member泛化分验，不将四级总分作统一自演化失败率。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40758).

Books：整合 `AGENT-MEMORY`（[实际正文](../../../../books/part-07-agent/77-memory.md)，actualPOST通过）。

### [When Safety Checks Become Privacy Risks: A Privacy-Preserving Paradigm for LLM Agent Safety Auditing](https://arxiv.org/html/2610.41401v1)

v1。trusted controller持plain context/secretkey/release，semi-honest auditor只HE数值评分、local decrypt/max/threshold；source roles+canonicalcandidate+argumentliteral从strictprior选span+BGE/feature→learnednormalizedprojection→CKKS references。 仅采用representation/privacy/computation-integrity/effect-binding四资格分责，不签部署安全。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41401).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [One Verdict Is Not Enough: Regression Testing Learned World Models and Their Test Harnesses](https://arxiv.org/html/2610.41130v1)

v1。四configs12/24/36/42下correctcount4/3/1/0为CP/CDP/CDF/CF，2–2 inconclusive、abstain/error incomplete都单列，不把决策率分母隐藏。 采用verdict率/negative transitions/配置身份，不作物理worldmodel一般排名。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41130).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [Accept Changes, Reject Attacks: Robust Memory Management for LLM Agents](https://arxiv.org/html/2610.41056v1)

v1。manager owns写ops+读bits，fixedretriever/exec；owner自报变化ADD新值+旧记为Until d留过去查询、nonowner输入attack不写；写目标先oracleroll状态造训练而test自身memory含历史错，distribution shift未消。 采用write/read/answer资格和owner信任分责，不签全面poison防御。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41056).

Books：已有覆盖 `AGENT-MEMORY`（[实际核心](../../../../books/part-07-agent/77-memory.md)，具体NC独核通过）。现有核心承载：Ch77 typed write/history interval/同bank answerability及Ch72 receipt/principal承载write/read/owner核心；不声称已实现整篇recipe。

### [Characterizing Recoverable Expert-Utilization Signatures in Fine-Tuned Mixture-of-Experts LLMs](https://arxiv.org/html/2610.41039v1)

v1。frozenrouter不冻结hiddeninputs，Attn/Both LoRA可明显改逐层expertutil，FFN-only较弱；这是访问分布诊断非expert语义/私有记录证书。 采用routerweights/hiddeninputs/routingbehavior分责及指标/访问人口界，artifact只placeholder URL不阻已披有限原件。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41039).

Books：已有覆盖 `PLATFORM-SECURITY`（[实际核心](../../../../books/part-06-ai-infrastructure/72-security.md)，具体NC独核通过）。现有核心承载：Ch72内部routing-trace观察权限、重建不等history与成员identifiability条件承载核心；不声称已实现整篇recipe。

### [Towards Understanding Score-Seeking in LLMs](https://arxiv.org/html/2610.41014v1)

v1。三同family模型，环境刻意选能读grader并hack的1–2类/experiment；结果conditional grader seen，一些旧模型仅一个sharedprefix，新模型≥4或无prefix，重复不是新环境泛化。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41014).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [Steering Vectors as a Training Signal in LLM Post-Training](https://arxiv.org/html/2610.40998v1)

v1。初始模型greedy答案与reference全答案teacherforcing的中层meanhidden差，得到globalmean或perprompt方向；有未来答案的训练特权，不是严格off-policy occupancy correction，冻结方向随模型变化可失配。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40998).

Books：整合 `TRAIN-SFT`（[实际正文](../../../../books/part-04-training-system/29-sft.md)，actualPOST通过）。

### [On the Origin and Evolution of Training-Inference Mismatch in LLM Reinforcement Learning](https://arxiv.org/html/2610.40945v1)

v1。同token前缀引入trainer numerics下sampler旧权重概率，将logpθ−logq精确分为lag与numerical discrepancy；固定旧权重/engine/token时后者固定，不是跨同步/所有engine恒定。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40945).

Books：整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过）。

### [AutoHebb: Self-Modifying Neural Networks that Zero-Shot Infer and Continually Learn](https://arxiv.org/html/2610.40757v1)

v1。采用fixed+plastic主网、独立control读hidden/correct反馈形成scalar gate、pre×post×gate局部写与外层BPTT的双时间接口；局部plasticity不等免gradient，理想可分/步长条件与有限TI/TE反侧不授通用持续学习保证。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40757).

Books：整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过）。

### [Characterizing LLM Agent Behaviors in Module Shadowing Environments](https://arxiv.org/html/2610.40716v1)

v1。15模型/两实验条件/各三rep共90trials1147steps，mini-swe-agent2.4.6、支持时high、clean network-isolated sandbox；一个workspace同名Python文件以benign marker保任务可做，威胁只控制文件、不改prompt/scaffold。 采用执行史与文本意识/终态/任务成功四者分账。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40716).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [PrivacyFlow: Privacy in AI Agents through Information Flow Analysis and Consequence-Aware Risk Management](https://arxiv.org/html/2610.40714v1)

v1。采用可见timeline差分提出typed fact/block操作、由隐藏allowsets和真实信息流结果另验的边界；self-reported plan不是程序IFC或证明，写入/读取/发布身份与后续step必须分别审计。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40714).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [Latent Reasoning in Continuous Space for Unified Multimodal Models](https://arxiv.org/html/2610.42149v1)

v1。BAGEL language stochastic tokens与确定hidden→下一embedding交错，SFT按phase逐步启latent/保text交叉熵+image flowloss，latent无直接label但可反传；不是纯连续随机policy。 C.2将flowMSE写成logdensity差的等式且将任意dataset/policy joint的期望称nonnegative MI，必要证据并未证明密度/共同marginal一致性或普遍flowloss=likelihood+同常数，**本报告仅采用paired flowloss proxy，不采MI无偏/任意policy非负/知识增益保证**；no external critic不等无自评分偏差。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42149).

Books：整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过）。

### [A Better Critic Matters for Distribution Matching Distillation](https://arxiv.org/html/2610.42135v1)

v1。DMD fakecritic需追踪student分布，same-student teacher-only扩容可差/崩，critic-only有限，joint teacher/critic较稳是测试recipe经验而非capacity不可能定理。 采用teacher/critic容量与stepcondition分责。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42135).

Books：整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过）。

### [Any Forcing: Any-Step Generality and One-Step Stability for Autoregressive Video Generation](https://arxiv.org/html/2610.42031v1)

v1。共享fakebackbone的RA真实、CA同noise k+1 teacher-stopgrad对k、FE首frame三类判别head+前200step ODEwarmup，最大四step内随机训练，不是任意untrainedNFE普适。 采用any-step训练与historyselection/position接口，不外推无限时长质量。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42031).

Books：整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过）。

### [GeoFlip: Benchmarking Geometry-Sensitive Physics in Video Generation](https://arxiv.org/html/2610.42002v1)

v1。固定prompt/physical参数、只干预初始geometry使reference事件翻转、两臂独立生成；按预定观察时间验event、structural clear及PSNR/SSIM分账，uncertain/invalid不从分母消失。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42002).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [MoETok: Sparse Expert Routing for 1D Visual Tokenizers](https://arxiv.org/html/2610.41992v1)

v1。patch+query共享layerlocalexpertpool，encoder FFN逐tokenTopk后renorm、最终query才VQ；role“Content/Detail”由depthmean attentionvariance固定.5阈值分，不是真实语义标签或router硬分组。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41992).

Books：整合 `MULTIMODAL-REPRESENTATION`（[实际正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，actualPOST通过）。

### [TwinPast: Benchmarking Historical Evidence Use in Streaming Video Understanding with Evidence Contrastive Video Pairs](https://arxiv.org/html/2610.41983v1)

v1。两histories共可选prefix、完全相同recentsuffix/question/orderedoptions/querytime、gold不同且独立conversation/memory，350pairs700branches全人工inspection但无IRR/构造无关差异只尽量匹配。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41983).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [A Patch is More Than a Token](https://arxiv.org/html/2610.41814v1)

v1。采用冻结encoder下同patch有限view-family的center/tangent residual与representation-native reader分责；Hidden仍同orbital family，不等未知自然变换；orientation-controlled同rank/spectrum反侧可验几何组织，不授所有任务或同compute收益。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41814).

Books：整合 `MULTIMODAL-REPRESENTATION`（[实际正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，actualPOST通过）。

### [When Depth Lies: Benchmarking Vision-Language Models on Mirror-Induced RGB-D Ambiguity](https://arxiv.org/html/2610.41651v1)

v1。1011RGBD/525按reflectivecontext定义scene（可同房/不同视角）/14140QAs、RGBDmask提供镜面定位但不消除所有视觉混杂。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41651).

Books：整合 `MULTIMODAL-REPRESENTATION`（[实际正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，actualPOST通过）。

### [Scout-Refine-Correct: Teaching Flow Models to Refine Their Own Samples](https://arxiv.org/html/2610.41598v1)

v1。同(x_t,t)回馈selfcleanestimate可收敛却FID停，主信号改K个stopgrad nullcondition Euler scout后外推s，再Rrefine给真正一步；对scout/main两个offpath点re-noise回同x0、解析指向本样本x1作correction。 单ImageNet256/onebackbone、trainseeds/FIDsample数/HW/precision/全训练与wallclock必要处ND；不采“scout更接近data限探索”为已因果证。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41598).

Books：整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过）。

### [TACO: Trajectory-Aware Curvature Observation for Memorization Localization and Mitigation in Diffusion Models](https://arxiv.org/html/2610.41520v1)

v1。late两state48/49、16WalshHadamard probes估conditional-unconditional residual的diagonal sensitivity，negative部分/空间PCA引导平滑/early2:late1加权成map；proxy持久与局部labels不等训练member或因果记忆证书。 已知g时先分parallel/tangent、空间mask后normrescale；**mask通常破坏对g正交，故不采“保持原目标一阶作用/整体幅度”保证**：g=(1,1)、tangent=(1,−1)、mask=(1,0)已使dot非零，未有reprojection；fallback只有对score-difference的投影且另衰CFG，不等原g。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41520).

Books：整合 `PLATFORM-SECURITY`（[实际正文](../../../../books/part-06-ai-infrastructure/72-security.md)，actualPOST通过）。

### [VoxLution: Evolving Voxels for High-Fidelity 3D Scene Generation](https://arxiv.org/html/2610.41501v1)

v1。ROC将parent八child occupancy编码256code共享尺度，只省encoding表训练，不意味新resolution生成器免训；coarse保zero、refine只occupiedparent稀疏tokens/Morton顺序，三coarsers+GRU全球邻居摘要+1ring真实坐标边界，rasterchunk有向条件不是全sceneattention或精确所有远程关系。 采用分辨率共享码义与分层条件/实际训练分开。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41501).

Books：整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过）。

### [SACQ: Structure-Aware Codebook Quantization for Ultra-Low-Bit Vision-Language-Action Models](https://arxiv.org/html/2610.41408v1)

v1。下游functionmetric不同于每projection输出MSE：Q/K固定另一侧logit误差、V固定BF16 attention/output、SwiGLU/GELU/AdaLN局部敏感，4vector block+outputdiag/忽略cross-vector、部分敏感×covariance独立近似；非全模型Hessian/量化多层耦合精确最优。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41408).

Books：整合 `INFER-TENSORRT-LLM`（[实际正文](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，actualPOST通过）。

### [CompoSET: A Controlled Single-Edit Benchmark for Vision-Language Compositionality](https://arxiv.org/html/2610.41118v1)

v1。80base/1776edit、16modify/swap types、同scene多foil+固定editphrase三captionverbosity≤77BPE，使scene与edit难度可分；模型合成图/单作者筛511/2287、300抽查Geminiflag后只人工核flag得2残余（.67%/Wilson.18–2.39）不是全敏感度/IRR或全受控唯一变更证明，action/pose/role像素变.21–.31高平均.083。 采用singleedit/multiplefoils/verbosity/scoreprimitive测量分账。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41118).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [Let LiDAR Decide Where to Look: Geometry-Measured Token Selection for Efficient Sparse Latent World Models](https://arxiv.org/html/2610.40935v1)

v1。LiDAR/radar先投影patch，fixed55/30/15 obstacle/road/reserve+小MLP/Gumbelstraightthrough选K，再SparseViT；dense训练reserve用CLSattn而部署换geometryheuristic，少点/invalid默认30m virtualanchor须标v=0，不等真实depth或camera-only。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40935).

Books：整合 `MULTIMODAL-REPRESENTATION`（[实际正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，actualPOST通过）。

### [No Channels Left Behind: Understanding Diffusion Acceleration through Residual Gates](https://arxiv.org/html/2610.40914v1)

v1。AdaLN alpha signedchannelgate区别inputscale/shift；incontextpilot同时去整modulation不能独归alpha，frozenL8 norm/sign/order保留重分gate只示sensitivity（uniformizing亦可退），不证提高nPR必提升生成。 只采用gate读出与辅助objective作用条件/反侧。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40914).

Books：整合 `MODEL-TRANSFORMER-LAYER`（[实际正文](../../../../books/part-02-model/17-transformer-layer.md)，actualPOST通过）。

### [Hierarchical World Models with Implicit Dynamics](https://arxiv.org/html/2610.42146v1)

v1。高层currentstate+Δ条件DDPM/DDIM将initialnoise作为CEM搜索action，terminalgoalcost加坐标超τ2的softnoise惩罚；Gaussian全support与learnedprior不保证任意noise都物理可达，不能继承原文“intrinsicallyvalid”。 采用noiseparameterized hierarchicalsearch和代价/可达性边界。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42146).

Books：整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过）。

### [REA: A Routed Embodied Agent Runtime for Asynchronous Brain-Cerebellum Control](https://arxiv.org/html/2610.42053v1)

v1。Run返回steps/wall/exception/truncation，nativepolicy不中断；开发seed拟合route table先选策略，boundary视觉judge处理silentfailure，ladder从当前state继续且共享余step/wall，finalScore只在episode末读，judge不是成功真值。 采用policy-return调度/共享预算与gate经济性。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42053).

Books：整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过）。

### [Movens-Zero: Scaling Humanoid Motion Foundation Models with Large-Scale Human Videos](https://arxiv.org/html/2610.41877v1)

v1。human四秒重叠局部repair再邻域验、retarget后tracking验收与semantic验收分别判；bank可四policy任选一成功不等每policy成功或真实任务成功。 只采用coordinate-aware prefixcommit/执行验收分账，不签通用物理可执行或训练数据安全。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41877).

Books：整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过）。

### [When the Simulator Fails, Not the Policy: Auditing Contact Artifacts in Simulated Robot Benchmarks](https://arxiv.org/html/2610.41857v1)

v1。physics-step录actuation、betweenstepwrites、solverwarmstart和evaluator读的commandedgripper，从seed重建整episode再replay；PhysX in-place restore在contact不精确，LIBEROfixture unseeded需录pose回写。 只采恢复/evaluator/原因修复的证据接口。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41857).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [ResMerge: Residual Policy Learning and Merging for Continual Adaptation of Pre-trained Robot Policies](https://arxiv.org/html/2610.41663v1)

v1。frozenbase+独立factorized residual actor（不是插入base的LoRA），SAConline稀疏reward、tanh×.05，shared2000replay observations上direction平均×magnitude平均作RFC选择bank expert；合并BA剪row/scale匹配后平均A/B及bias/LayerNorm，再affectedtasks额外SACrefine，故78%不能归参数平均单件。 采用**行为修正场兼容而非task名/shape**作合并proposal及独立acceptance边界。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41663).

Books：整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过）。

### [$\nabla$Mimic: Ultra-Efficient Humanoid Control with Differentiable Simulation](https://arxiv.org/html/2610.41654v1)

v1。contactrich exactstep梯度稀有sample极端可主导batch，medianrelative sampleaction-cotangent clipping在每backwardstep及最终window再clip，state→statecotangent仍用engine约定；δg/RMS(g)给actiontargets再多步独立Adam回归，bound≤sqrt(2)κδ仅非退化median/RMS条件下**target**perjointRMS，不是实际policy各state变动硬trustregion/无偏梯度。 采用gradienttail与动作空间target/执行费用分责。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41654).

Books：整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过）。

### [Direct Action-Manifold Modeling for Efficient and Robust Bimanual Manipulation](https://arxiv.org/html/2610.41643v1)

v1。复用准入III-D具体接口，补exactv1 III-D1–4/Alg1–2与IV-A–F、V；cleanendpointMSE/几何crossattn只背景，不恢复为新增生成范式。 只采用参考尾×真实到达资格再连接的执行边界。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41643).

Books：已有覆盖 `MULTIMODAL-EMBODIED-VLA`（[实际核心](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，具体NC独核通过）。现有核心承载：Ch26 RTP事实/proposal分存、Native-continuation参考误差与RAIL平滑不代tracking合承仅STR采用域；不声称已实现整篇recipe。

### [VLA Policies Do Not Know When Not to Act: Unintended Task Execution and Start Suppression](https://arxiv.org/html/2610.41609v1)

v1。六checkpoint/五family/同LIBEROGoal一layout×200states、first20/task、300steps，固定fixtures/seeds/pairGPU只instruction变；anytaskcompletion/firstdesignated/attempt/≥5cmnoncontactmotion/nonstart四分账，低designated不等没动作。 exactv1 III–VII必要、AppB/C/F；不采作者“模型无内部representation”的内因断言，实验只测行为。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41609).

Books：整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过）。

### [DiffWBC: Unlocking Steerable General Humanoid Motion Tracking via One-Step Diffusion Whole-Body Control](https://arxiv.org/html/2610.41354v1)

v1。22.8M单步denoisingcleanplan含futurestate+jointtarget，inversehead读最新proprio和前4predstates；每50Hztick闭环重规划，不是单先验自动保动力学。 采用cost→bodygroup控制与fragilitysensor的独立资格。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41354).

Books：整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过）。

### [HIPC: Humanoid Iterative Planning and Control via Goal-Conditioned Motion Closure](https://arxiv.org/html/2610.41334v1)

v1。44d以gravity+relativeSE3/水平增量而非Eulerheading，latesttrackingdeviation同一个SE3leftcomposition+jointoffset重锚整段**预测**history；它不是过去真实executedstates恢复，contact沿pred不自动真实。 采用planner-native history→最新真实state锚定→预测handoff时点闭环三份身份。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41334).

Books：整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过）。

### [Cross-Embodiment Motion Planning by Coupling Body-Agnostic World Model with Differentiable Ego-Dynamics](https://arxiv.org/html/2610.41330v1)

v1。只在flatground、环境observation由cameraSE2pose+mount决定/outofplanegait当noise条件下，command→embodimenttemplate→cameraegomotion→bodyagnosticdepthWM factorization；不推任意接触/交互动态环境或未支持camera参数。 采用embodiment-response与camera-conditionedworld接口、覆盖与quality/cost资格。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41330).

Books：整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过）。

### [TRACE: Target-State Risk-Aligned Conditional Execution for Embodied Tracking](https://arxiv.org/html/2610.41275v1)

v1。frozenperception+recognitionadapter只更新waypointPPO/value/explorationhead，不能由frozenweights断言每step始终同identity（action改变未来观察），只支持posttraining落点。 未测实机或physicalharm；采用固定policy执行干预×时点null×measurementfloor与感知权限分账。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41275).

Books：整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过）。

### [TinyAstral: Transferring Self-Evolving Harnesses to Tiny Generalist Manipulation Agents](https://arxiv.org/html/2610.41216v1)

v1。只harness演化、teacherweights冻，component必须logtrigger/untriggered逐步等parent审计、selectionseed pairedtaskclusterlower97.5%+targetpositive/veto+futility有限gate；这是特定接受程序不是全candidate多重检验或安全证明/实际代码已核。 采用triggeredharness接受与冻结teacher-system→student状态身份/训练结果分责。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41216).

Books：整合 `AGENT-WORKFLOW`（[实际正文](../../../../books/part-07-agent/81-workflow.md)，actualPOST通过）。

### [Contact Imitation Interface: Transferring Dexterous Skills by Showing How Contact Unfolds](https://arxiv.org/html/2610.41028v1)

v1。sharedcontactsurface几何/局部camera→可视fiducialpose→四cornerpriorityretarget（wrist可动/联合finger）→contextdepthreprojection+robotgeometryoverlay，contactview保持/各embodiment需重target，不是只人手骨架一一映射。 只contact-priority几何→视觉对齐→relativeaction/controller资格接口。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41028).

Books：整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过）。

### [STAR: Steering Action Representations during Inference](https://arxiv.org/html/2610.41009v1)

v1。finalthird残差update跨**depth**EMA而非跨controlstep平滑action，β由仅过去end-effector位移方向/scale/二阶diff/rotation滑窗zscore再medianIQR→sigmoid，timecausal非环境因果识别/可靠contactphase标签。 采用propriohistory调内部残差与effectsensor分责。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41009).

Books：整合 `MULTIMODAL-EMBODIED-VLA`（[实际正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，actualPOST通过）。

### [From Teleoperation to Long-Horizon Dexterity: Evaluating Visuomotor Skills and Offline Proxies for Dexterous Manipulation](https://arxiv.org/html/2610.40828v1)

v1。FR3+DG5F/RJ45一个任务的grasp→classicaltransfer→insert四阶段，learnedskill10Hz/record30Hz、两jigs，F/G/P/I互斥末阶段；Pick=(I+P)/n、Insert|Pick=I/(I+P)、Insert=I/n，不以条件成功当整task成功。 采用**within-family/skill/观察域的代理资格、trialselection与分母边界**。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40828).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [CaPtain: A Pipeline for Post-Training Code-as-Policy Robot Agents](https://arxiv.org/html/2610.40799v1)

v1。采用training-only physical-state critic在同request-index比较前后价值、上一round先产credit后拟合并与同初态outcome组信号组合的接口；较高AUC不等正确credit，感知即时差小仍可经GAE回传，复合reward/earlycut与全模拟训练费不能省。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40799).

Books：整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过）。

### [WorldBridge: Bridging Video and Action for Task Generalization in World Action Models](https://arxiv.org/html/2610.40748v1)

v1。Video不读action、action读future-video+action，普通posttrain future不直接读memory而动作也默认不读memory；memory-demand任务复用pretrain mask是额外资格，不能把共同attention称真实action-conditioned dynamics。 采用视觉覆盖→action消费、记忆资格与freeze-KV执行三份身份。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-40748).

Books：已有覆盖 `MULTIMODAL-EMBODIED-VLA`（[实际核心](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，具体NC独核通过）。现有核心承载：Ch26 MotuBrain27792正承video不反读action/joint前缀→freeze-videoKV/action后缀；Ch27视频覆盖与aligned-action资格合承；不声称已实现整篇recipe。

### [Trainable Vector Quantization for Large Language Models](https://arxiv.org/html/2610.41822v1)

v1。可行codebook/index集合显式保原VQ表示，连续latent W→受约束最近index→dequantized Wq forward，backward用identity STE跨越几乎处处零导数；不是argmin真的可微、精确离散梯度或新kernel。 ANN表99.9%与正文99.99%不齐，不采精确统一命中率；95%选择近似低开销不保证任意任务质量。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41822).

Books：已有覆盖 `INFER-TENSORRT-LLM`（[实际核心](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，具体NC独核通过）。现有核心承载：Ch49 latent-STE、E8-QAT投影/导出、assignment/centroid与CoS真layer-error验收合承连续优化/离散codes/真实执行核心；不声称已实现整篇recipe。

### [Implicit Assumptions About Tasks in Continual Learning](https://arxiv.org/html/2610.41792v1)

v1。核心把realizedstream、cut/access、learner累积state分开：训练不读cut时固定逐sample输出可不变而cut-indexed forgetting/transfer可变；boundary触发Fisher/teacher/head/replay则改变实际数据/学习轨迹，不可跨cut直接归方法。 HW/dtype/完整费ND，五seedSE不代基础LLM真实continual有效性；采用比较单位与metric/训练cut分责。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41792).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [SPT-Flow: One Integration, Many Futures in Continuous-Time World Models](https://arxiv.org/html/2610.41273v1)

v1。只frozen视觉encoder/decoder+instruction、physicaltimeODE latent轨迹，非动作conditioned交互环境。 采用GT shortcut→latent消费诊断→free rollout监督分责。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41273).

Books：整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过）。

### [TalentRL: Strategy-Guided Reinforcement Learning for Hierarchical Skill Routing](https://arxiv.org/html/2610.41143v1)

v1。采用同task anchor的no-skill/reduced-K/no-prior三continuation contrast只监督routingtokens、execution GRPO另按anchor+ordinary人口的分责；controls仍有计算/KL等费用，library/SFT与路由同变不授环境因果或无偏。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41143).

Books：整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过）。

### [Where, When, and How Many Bits? Scaling Laws for SGD with Stochastic Rounding](https://arxiv.org/html/2610.41074v1)

v1。Gaussian powerlaw随机features固定S、d≈cM、1<b<a、正labelnoise、freshonlineGaussian样本、fw/bw两份feature坐标独立unbiasedSR、unbounded exponent、其余精确及exactprediction是理论前提；不是Adam/FP8完整LLM。 HW/真实speedup/总费ND；采用outputrule×roundinglocation×causalpropagation资格，不照完整schedule或无噪训练通则。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41074).

Books：整合 `TRAIN-PRETRAINING`（[实际正文](../../../../books/part-04-training-system/28-pretraining.md)，actualPOST通过）。

### [Before We Adapt: The Zero-Shot Generalization Bottleneck in Continual World Models](https://arxiv.org/html/2610.41041v1)

v1。贡献不是CMDP重命名，而是同behaviorrules的translation-only对照显式暴露representation依赖reuse失效；无新continual算法。 HW/dtype/fullcostND，六seedCI只有限环境；采用behavior共享≠observation/latent可复用。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41041).

Books：已有覆盖 `MULTIMODAL-WORLD-MODELS`（[实际核心](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，具体NC独核通过）。现有核心承载：Ch25 22055共享encoder下状态语义漂移、16489模块动力学责任与15759新域观测支持合承reuse核心；不声称已实现整篇recipe。

### [When can Optimally Trained Transformers Achieve Near-Lossless Token Prediction for non-Markovian Data?](https://arxiv.org/html/2610.41038v1)

v1。有限latentalphabet、compactobs、memorylesschannel、density正minorization/Lipschitz与cellpositivemass条件下，fullhistory→Mwindow→obsquantization→finiteTransformer/readout lifting分开误差；stationaryergodic只entropy-gap无通用速率，N阶Markov在Dobrushin复合α<1才几何memorybound，α≥1不证明必须无限窗。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41038).

Books：整合 `MODEL-LONG-CONTEXT`（[实际正文](../../../../books/part-02-model/22-long-context.md)，actualPOST通过）。

### [Density-Guided Bootstrap Boundaries for Latent World-Model Reinforcement Learning](https://arxiv.org/html/2610.41022v1)

v1。Replayposterior Gaussian-smoothed score+displacementfield仅辅助diagnostic，RSSM自己随机转移不沿该field积分；累计clippednegativedivergence锚0不是绝对density/路径likelihood/uncertainty，也不能由ϵdrift符号发明finiteKL或Euler正确性。 理论Theorem2函数value误差不直接控制导数、clipping未显式另界及连续/离散pathgap问题也不据作density证书；采用经验接口不采用这些定理背书。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41022).

Books：整合 `MULTIMODAL-WORLD-MODELS`（[实际正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，actualPOST通过）。

### [Learning Clean Generative Processes from Noisy Measurements](https://arxiv.org/html/2610.42036v1)

v1。已知measurementlaw/信息level、conditionalpixelindependence下，由无信息向更高information生成：drift/jumprate用所需posteriorfunctions，不是所有noise一律predictcleanmean。 exact-v1 §2.1–2/3/4.1/5、D3/E1–2/H1–2必要，G3正起点/有限终点片段；不采医学/雷达科学应用。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-42036).

Books：整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过）。

### [Optimizing Stochastic Policy Geometry for Few-Step Flow Reinforcement Learning](https://arxiv.org/html/2610.41949v1)

v1。固定state/t,s与同一非零velocityoutput更新，在isotropicGaussian、同candidate old/new covariance不变、α²+β²=s²/α>0/0≤β<s族中，KL=G²||Δv||²/2；求导给唯一β*=s²(1−t)/(t(1−s))，是已知SDE-DPM-Solver++transition对应新的限定selectioncriterion，不称新sampler或最大噪声。 采用stochastictransition与lossscale两个独立设计对象。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41949).

Books：整合 `TRAIN-GRPO`（[实际正文](../../../../books/part-04-training-system/33-grpo.md)，actualPOST通过）。

### [What Standard Evaluations Hide About Detectors of Hijacked LLM Agents: Rare Attacks, Unseen Tools and Benchmark Transfer](https://arxiv.org/html/2610.41803v1)

v1。Posthoc finishedtrace audit/analystalert，不测执行前阻断；AgentDrift12536 synthetic/quantizedLlama70B、五domain工具全disjoint；AgentDojo P0只≥2calls的2294compromised/392benign，4987失败attack另人口，81.3%positive同gpt4o/101DoS按usertask失败label，与Drift attackedlabels不同。 只toolcoverage缺输入、ranking/threshold/negativepopulation与episodeauthority分验。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41803).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [Reliability-Weighted Direct Preference Optimization: Penalized Weights for Robust Preference Learning](https://arxiv.org/html/2610.41588v1)

v1。逐pairflipmixture w p+(1−w)p−，w.5无信号/<.5可反向；MCP惩罚−logw使稀疏偏离1、finitecost至0。 采用flip-mixture、attenuation/reversal与identifiability前提。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41588).

Books：整合 `TRAIN-DPO`（[实际正文](../../../../books/part-04-training-system/34-dpo.md)，actualPOST通过）。

### [From the Zoo to the BULLPEN: Sample-Efficient LLM Profiling via Multi-Channel Model Embeddings](https://arxiv.org/html/2610.41375v1)

v1。采用correctness、question-text与answer-text多channel共同形成模型profile并检验few-probe外推的资格；严格publisher-fold与fast transductive协议分开，31项可检验任务中0项同时通过joint胜best-single和swap的门，不授实际synergy或全面能力恢复。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41375).

Books：整合 `PLATFORM-EVALUATION-SYSTEM`（[实际正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，actualPOST通过）。

### [Coarse-Graining Optimal Transport for Rollout-Free Post-Training of Flow Matching](https://arxiv.org/html/2610.41269v1)

v1。采用coupling块粒度、连续source与velocity-field空间regularity分责：更直的离散配对不保证更易学或few-step更好。Nested/aligned条件才保证块成本单调，准备成本/teacher额外NFE必须计入。 [必要证据、评价与直接反侧](../_sources/daily-20261103/RESEARCH.md#evidence-41269).

Books：整合 `MULTIMODAL-GENERATIVE-PARADIGMS`（[实际正文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，actualPOST通过）。

## 5. 缺口与下一步

无可执行研究或Books普通待办。以下五项为本窗终态保留项，不用于候选正面证据、Books或无遗漏/性能/安全保证；定点重开条件为所列官方材料到达，只重开对应来源/家族，不扩本窗或重扫历史。

- [FlashProve](https://www.anthropic.com/research/provable-inference)：Blog published Nov2明确，但同家族初始Oct30 commit与同hash正文存在更早信号，commit并非public事件；release为空、events合法末页已滚动、仓库创建/fork均不能界定first-public或Nov2实际增量。只需官方PublicEvent/初始公开release/公告或明确Nov2版本差额。恢复前不列147确定候选、不进Books，不以110 prefill tok/s冒充逐输出token生成速率；不展开无关114页。
- [Google Pubs](https://research.google/pubs/)：实际首3页只有年份，Blog/DeepMind相邻条目和有限辅助查询仍未补全Nov2日组。只接受可查的官方本日列表或具名dated原文后定点核验，不据搜索空响应记零项。
- [Meta Research](https://ai.meta.com/research/)：动态目录未披可用日字段，Blog首10、Next与排序不足日级完整证明。可访问的官方Nov2研究列表/原文是重开材料，不用旧日报代Coverage。
- [Qwen](https://qwen.ai/)：实际type/language两路与Research page_config无language配置已核，当前暴露60项Research目录陈旧；需官方Nov2列表或dated研究原文，不能把language变体500或旧列表视为当日零项。
- [Hunyuan Research](https://hunyuan.tencent.com/research)：6893-byte shell无法还原“全部”，真实UI受锁屏/无browser阻断；已按Stop停止，不绕隐藏API。人工解锁/可用真实浏览器或官方同日列表后，只恢复该目录缺层。

## 6. 复核

复核者：`/root/nov03_daily_reader`（独立于作者）。

结论：通过

一次DAY为REVIEW R114，复用R1–R113实际分批记录：每日14源的主题/查询/停止范围、180份定向完整题摘（147K/33N）、全部142精确必要Source及五低关闭、116家族实际新增/完整双肩/本人note POST、26具体NC核心承载均已核。宽列表明确范围外标题未逐项AB/Methods，不宣称全分类召回；33排除只覆盖实际完整AB池。枚举、单位、人口、理论保证及首次公开冲突均按具名受影响域窄修/隔离，不因工作量改分或缩池。未运行artifact/复现，不把两人审阅当论文主张证明。五外部保留仍不算Coverage/Evidence通过。

机器校验：`python3 scripts/validate_research.py --report papers/2026/11/03/README.md`通过1份V3；147候选与147个同标题/同URL证据小节逐一相等，116整合/26已有覆盖/5关闭一致；433个本地引用及147逐项笔记锚检查无缺失，限定Books/本日报告/本日canonical的`git diff --check`通过。实际窄写/直接双肩由reader逐批POST核过；既有dirty/staged改动保持，未stage/commit/push。

作者最终SAVE并全稿自读后，交同一独立reader做唯一actualFINAL；最终验收原件见[REVIEW](../_sources/daily-20261103/REVIEW.md)。上述机器通过不代语义，R114 DAY不冒充最终文件签字。
