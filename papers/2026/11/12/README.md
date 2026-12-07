# Daily Research — 2026-11-12

**规范：** V3
**窗口：** 2026-11-11 ～ 2026-11-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-12T10:45:44+08:00

## 1. 结论

本日有界发现冻结55唯一家族：57份arXiv完整题摘经独立校准为53准入、3具体前关闭、1项MOAI早公开不重收，再加Kimi4822与DeepSeek rc2。12分类625个去重标题仅导航，不是625项贡献或Methods任务；57也是主题/题名选择后的定点题摘，不代表全源总体保留率。只处理Nov11自然日与每日组，没有重跑旧日或Weekly。

55家族均已完成本次必要处理：54项达到相应证据要求，14168的中心理论保证因具名反例隔离，不作正面证据。Books为10项真实整合/实际写后复核、18项具体已有覆盖、26项仅报告、1项中心争议暂缓；没有普通未读候选、未落实写入或待定Books决定。日级独立语义复核R85通过；完成表示这些处置已到安全终态，不表示所有来源都可见或所有论文主张都获证明。

书稿的实际增量分布在Ch13/22/24/26/32/36/48/54/56/75：解释共享位置坐标的适用边界、在线低秩状态更新、跨block启动/提交、VLA事件与clock捷径、固定reference与coverage、训练正确性层次、多未来draft耦合、per-layer取回期限、已接纳session恢复和compaction追加一致性。均融入原论证，未用新方案覆盖旧基线。共同边界是：状态形状相容不等行为保真，局部省费不等端到端净收益，有限验证不能取得超出其条件的保证。

## 2. 来源覆盖

以下自包含实际边界，详细入口/停止依据见[来源原记录](../_sources/daily-20261112/SOURCE_SCAN.md)。只检查每日组；周四不生成Weekly。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research转research/index；8个当前dated cards，最新Nov06，至Oct26 | 已检查 | 仅该可见最新段，不称全站无遗漏 |
| SRC-ANTHROPIC | Research Most recent，Nov09→Nov06/05/04/02→Oct27 | 已检查 | 当前段无Nov11，不扩历年 |
| SRC-GOOGLE-AI | DeepMind blog首34项；Carbon/Robotics2.5/AlphaProof Code原件datePublished均Nov10；Pubs仅年/标题 | 受阻 | Pubs日级目录未得，隔离覆盖断言；三旧事件不移本日 |
| SRC-META-AI | Research空返回/publications45chars；官方Nov11 Intelligent Delivery完整核心及独立§3抽检 | 受阻 | 主增量ads分配；另有Agent读source/design/logs→实验/工程师批准但无新执行/评价/权限机制，具体前关闭；日目录缺隔离 |
| SRC-QWEN | CSR/IAB不可用后，从官方页面脚本恢复公开article/retrieval API；40项标题及extra/内嵌日期全部核读，见QWEN_NAV | 已检查 | 当前40无Nov11、顺序非日期序；API未给total/cursor，多项日期字段冲突，不授全站/改旧日 |
| SRC-DEEPSEEK | 官方Harness及GitHub release首5；Nov11 rc2中文核心，至Nov04等旧日期停止，R54独核 | 已检查 | 明确安全/权限版本边界入选，只采用官方声明，不授实现已验证/通用机制，不扩PR |
| SRC-MOONSHOT | 官方kimi-code最新10releases，两个Nov11 canary全文，至Nov10稳定版及更早停止；PR4822八patch | 已检查 | 未运行作者测试/桌面E2E，非整仓或45PR审计 |
| SRC-TENCENT-HUNYUAN | 既有CUA Stop未解除，未重试/改道 | 受阻 | 不支持零发布或日级覆盖；待限制合法解除 |
| SRC-ZAI | Research全部/time order可见15项，Aug26→Aug14→Jun16→May20至Dec2025 | 已检查 | 可见最新段无Nov11，不作全渠道无遗漏 |
| SRC-BYTEDANCE-SEED | public_papers最新20项Oct25→Sep28→May26；Research最新Nov09 | 已检查 | 可见两入口无Nov11，不全站补旧 |
| SRC-BAIDU-ERNIE | blog/zh最新Nov11 ERNIE5.5FlashPreview及官方发布核心 | 已检查 | 版本/API/未来权重计划未披露可归因机制，前关闭不评分 |
| SRC-XIAOMI-MIMO | Paper8；公开manifest的15实际Blog routes逐项核time/datePublished；6项日期旧，9项未给可核日期，见MIMO_NAV | 受阻 | 无已核Nov11，9无日期项隔离，不能记零或认定窗外 |
| SRC-MINIMAX | blog当前15dated项Nov11 H3-Image→Oct22/19→Aug；原发布核心 | 已检查 | 版本事实未给受控机制/全配置，不采用速度宣传 |
| SRC-OPENREVIEW | 仅MOAI exact-title limit5身份恢复，精确forum qJn4HtTzhH/ICLR2026元数据；见来源原记录 | 已检查 | 早公开不重收，未识别具名重要修订；不全站或会议扫描 |
| SRC-ARXIV | 12分类官方Wed11Nov组；625去重标题导航，CL112/系统39/另157主题标题，57完整题摘及末6systems查漏；R1/R8/R25/R53校准后冻结 | 已检查 | 仅声明这些主题/窗口与实际边界，不称625逐项读AB/贡献；无普通未审候选 |

所有上述来源访问日为2026-11-12；日期依据、当前撤回轻检和具体前关闭见[筛选](../_sources/daily-20261112/SCREENING.md)、[第一批](../_sources/daily-20261112/FIRST_AB.json)、[第二批](../_sources/daily-20261112/SECOND_AB.json)。arXiv history是提交时间，不冒充公告日；公告归属以本日官方列表分组为据。

## 3. 候选与判断

以下为已通过贡献准入的当窗家族，不代表其所有主张都成立。唯一暂缓项是明确隔离的中心理论争议，没有普通待审候选或待定Books决定。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [When does text encoding matter for language modeling?](https://arxiv.org/html/2611.14459v1) | 2026-11-11 | UTF-8默认 → 四语言中压缩收益异质且有fallback → 编码选择须随文字/预算核验；2+1+2=5 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER`，[Ch11](../../../../books/part-02-model/11-tokenizer.md)，编码单位/fallback与语言条件，具体Aether试验留报告 |
| [Blurring the Block Boundaries: Overlapping Block Denoising for Efficient Diffusion Language Models](https://arxiv.org/html/2611.14387v1) | 2026-11-11 | 严格block barrier → 两块共享forward并延后正式提交 → 拆开spawn与commit；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，跨块spawn/commit |
| [ARE-bench: Benchmarking Agents' Research Ability in Real-World Researcher Sessions and Workspaces](https://arxiv.org/html/2611.14364v1) | 2026-11-11 | 干净任务交付评价 → 保留工作区和仍有效历史要求 → 验收须覆盖持续约束；2+2+2=6 | 标准完成 | 仅报告：新增持续工作区评价人口，长期验收条件已有具体承载；见§4 |
| [Stagewise and interpretable emergence of inside-outside computation in Transformer-based language models](https://arxiv.org/html/2611.14221v1) | 2026-11-11 | 仅训练后probe → 可控grammar的loss阶段与潜变量形成 → 核学习算法解释的假设；2+1+3=6 | 标准完成 | 仅报告：受控grammar的stage/probe组织，不认证唯一电路/真实LLM课程 |
| [Representational Atoms in Neural Networks](https://arxiv.org/html/2611.14168v1) | 2026-11-11 | feature身份与稳定性含糊 → FRU及条件恢复 → 限定可识别对象而非人类概念真值；2+1+2=5 | 争议 | 暂缓：中心可识别/精确恢复保证有具名反例，隔离不入Books，见§4/§5 |
| [Program-Aided Patchable Skill Evolution](https://arxiv.org/html/2611.14019v1) | 2026-11-11 | 纯文本skill更新 → prose/program独立patch并验证接受 → 重审程序知识更新粒度；2+1+2=5 | 标准完成 | 仅报告：prose/program独立patch的表格局部验证，未证明通用skill演进更优；见§4 |
| [Beyond Passive Imitation: On-Policy Mid-Training Distillation for Language Models](https://arxiv.org/html/2611.13855v1) | 2026-11-11 | 固定NTP CPT → 同数据反向收益与student-state蒸馏 → 训练人口随base核验；2+2+2=6 | 标准完成 | 仅报告：有意义的recipe级反侧，但不同LR与teacher全费未匹配，不改写NTP通则 |
| [LLM Validation Makes Minimal-Pair Benchmarks Easier for Language Models](https://arxiv.org/html/2611.13788v1) | 2026-11-11 | 总体agreement充当标签真值 → 过滤人口偏差及held-out human反证 → 改验证合同；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，reference资格/筛后人口不授能力 |
| [OpticalRAG: Pixel-Space Compression for Token-Efficient Retrieval-Augmented Generation](https://arxiv.org/html/2611.13675v1) | 2026-11-11 | 文本压缩budget → frozen视觉读取及query压缩 → 比较跨模态接口和质量全费；2+2+2=6 | 标准完成 | 仅报告：sharedprojection/16prefix的局部choice接口，CAP不证明净服务收益 |
| [Synapse-Control: Making Agent Experience Actionable with Lightweight Runtime Control](https://arxiv.org/html/2611.13615v1) | 2026-11-11 | 生成式经验诊断 → 小classifier局部替代 → 辅助省时与净成本/质量分开；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md)，适用性/介入与事实分责 |
| [One Byte, One Token: Byteifying a 27B Hybrid-Attention LLM with Self-Generated Data](https://arxiv.org/html/2611.13607v1) | 2026-11-11 | 保词表或重训 → 固定大骨干byteify+自生成恢复 → 分开字符能力、知识与吞吐；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER`，[Ch11](../../../../books/part-02-model/11-tokenizer.md)，vocab/checkpoint联合迁移、恢复与成本分离 |
| [Are Dense Rewards Worth Their Tokens in GRPO?](https://arxiv.org/html/2611.13560v1) | 2026-11-11 | 等update下dense reward占优 → 等token/GPU小时反转 → 信用收益须计采样费用；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md)，信用proxy与完整额外求值账单 |
| [How Post-Training Influences Verbalized Algorithmic Computation in Language Models](https://arxiv.org/html/2611.13552v1) | 2026-11-11 | 可解码carry被当因果使用 → 后训练干预/移植分离 → 不用probe替控制证据；2+1+2=5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，可读/干预/实际使用分开 |
| [Deterministic, Reproducible Inference in Exact Integer Arithmetic, and Verifiable Distributed Inference as Its Consequence](https://arxiv.org/html/2611.13730v1) | 2026-11-11 | 跨硬件浮点不可逐位复现 → 在线整数路径 → 区分可重现、decision近似与恶意验证；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，2190–2194算术/图/舍入身份分责，R50窄NC |
| [ForeSpark: Joint Draft and Verification Budget Scheduling for Parallel Speculative Decoding](https://arxiv.org/html/2611.13442v1) | 2026-11-11 | 仅控制verify数 → 预draft及verify共同预算 → 高负载下核完整goodput；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，全局capacity、proposal预算与joint depth/verify |
| [Placing LLM Lookup Tables by Per-Layer Prefetch Deadlines](https://arxiv.org/html/2611.13413v1) | 2026-11-11 | 统一放host或cache → 层级prefetch deadline决定tier → 需计争用/会话复用；2+2+2=6 | 深入完成 | 整合：`INFER-GPU-MEMORY`，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)，per-layer预取deadline与sequential stall，R52实际POST |
| [Bursts That Outlast Themselves: Persistent Degradation in Prefix-Cached Agent Serving](https://arxiv.org/html/2611.13412v1) | 2026-11-11 | burst结束即恢复假设 → cache/session闭环持久退化 → admission与已入session分责；2+2+2=6 | 深入完成 | 整合：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)，已接纳session的恢复控制 |
| [Plumbline: When the Loss Lies, Validating LLM Training Correctly](https://arxiv.org/html/2611.13393v1) | 2026-11-11 | loss正常当训练正确 → 具名静默故障仍过convergence → 以多层校验修正成功定义；2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，软件生命周期/算子reference/收敛分责，R71实际POST |
| [Can KV Cache Be Reused Across Model Updates? A DeepSeek-V4-Flash Case Study](https://arxiv.org/html/2611.14051v1) | 2026-11-11 | 跨版本KV任务可用即兼容 → utility与native分布保真分离 → 复用条件不能只看首token；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-KV-CACHE`，[Ch19](../../../../books/part-02-model/19-kv-cache.md)，250–256状态/utility/native保真分验，R50窄NC |
| [Retargetable Compilation for Tensor Kernels via a Unified Layout Abstraction](https://arxiv.org/html/2611.13741v1) | 2026-11-11 | target特定layout规则 → 指令可见布局代数和全局约束 → 跨后端repair与搬运共同求解；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，38–44 typed布局/硬件身份与合法性不等性能，R65窄NC |
| [A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets](https://arxiv.org/html/2611.14467v1) | 2026-11-11 | reward升高即更易最优 → coverage collapse与reference reset条件 → 检验受限收敛保证；3+2+2=7 | 深入完成 | 整合：`TRAIN-PPO`，[Ch32](../../../../books/part-04-training-system/32-ppo.md)，条件coverage/reset而非任意LLM保证 |
| [SinkState: On-the-Fly SVD of Recurrent States for Efficient Hybrid LLM Serving](https://arxiv.org/html/2611.14246v1) | 2026-11-11 | 固定大小state仍dense搬运 → adaptive低秩与CPU合并 → 省内存须计更新与误差；2+2+2=6 | 深入完成 | 整合：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md)，在线压缩/冻结域CPU合并有效期，R52实际POST |
| [Closing the BF16-FP16 Convergence Speed Gap in RL Post-Training with Stochastic Rounding](https://arxiv.org/html/2611.13545v1) | 2026-11-11 | BF16动态范围足够即更新充分 → 小LR量化sticking及随机舍入 → 核rollout/training权重一致；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md)，2441–2445 masterlag/同served副本/SR分责，R50窄NC |
| [Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders](https://arxiv.org/html/2611.13378v1) | 2026-11-11 | 循环深度累积KV → encoder循环训练与跨round复用 → 区分训练接口和任意模型截改；2+2+2=6 | 标准完成 | 仅报告：小模型encoder-loop新质量/大模型未训loop成本分开，不签前沿无损，R50 |
| [Train High, Ship Low: Efficient LoRA Synchronization for Distributed On-Policy Post-Training](https://arxiv.org/html/2611.13306v1) | 2026-11-11 | 传高rank adapter → 压缩梯度+本地optimizer replay → 一致性与网络/状态费用共验；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，同初态/梯度/optimizer更新不变量 |
| [ReTrace: Distilling Tool-Using Agents into Planner-Free Workflows](https://arxiv.org/html/2611.14492v1) | 2026-11-11 | 逐步LLM planner → trace条件抽取/编译workflow → 固定SOP质量损失与离线费分开；2+1+2=5 | 标准完成 | 仅报告：SOP/IR编译与企业均值反退的局部新证据，不冒全算法已有覆盖，R50 |
| [C$^2$-Routing: Complementary Cropping and Compression for Efficient Vision-Language Inference](https://arxiv.org/html/2611.14469v1) | 2026-11-11 | 单一visual cap → crop/compress互补+风险fallback → 同cap下核信息损失；2+2+2=6 | 标准完成 | 仅报告：crop/compress互补与受测平均风险gate，不授逐样本安全，R50 |
| [When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents](https://arxiv.org/html/2611.14326v1) | 2026-11-11 | 局部成功直接写memory → 临时假设及falsification/regression gate → 限定经验发布资格；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md)，2088–2100反例/旧任务回放晋升与撤回派生规则，R65窄NC |
| [Veritas: A Verifier Generation Harness for Agent Tasks](https://arxiv.org/html/2611.13336v1) | 2026-11-11 | 自动verifier仅换harness → 观察证据头与隐含规则控制 → verifier一致不等真值；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，3784–3800可观察verdict/reference资格，R65窄NC |
| [Disentangling Multimodal Rotary Positional Embedding in Vision-Language Models](https://arxiv.org/html/2611.13334v1) | 2026-11-11 | 共享位置坐标混合空间作用 → 跨模态与视觉内部受控分离 → 核位置接口条件；2+2+2=6 | 深入完成 | 整合：`MODEL-POSITION-ENCODING`，[Ch13](../../../../books/part-02-model/13-position-encoding.md)，shared RoPE的跨模态/视觉内旋转合同，R71实际POST |
| [OnlyAct: Extracting Action Representations from Foundation Models for World Models](https://arxiv.org/html/2611.14420v1) | 2026-11-11 | 重建瓶颈学latent action → pretrained表征上动作/场景对比解耦 → 核表达与不变性共存；2+2+2=6 | 标准完成 | 仅报告：新弱contrastive动作/场景代理，不授完全解耦或真实闭环，R65 |
| [Is Your Robot's Memory Just a Clock? Temporal Shortcuts in Memory-Augmented VLA Policies](https://arxiv.org/html/2611.14488v1) | 2026-11-11 | 按时间填VLA memory → null event/时钟干预揭露捷径 → event索引不能只删时间编码；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，记忆事件与clock捷径验收，R71实际POST |
| [Few-Shot Residual Adaptation of Pretrained Latent World Models](https://arxiv.org/html/2611.13592v1) | 2026-11-11 | 冻结worldmodel遇动力学shift失败 → 内部/输出双位残差 → 少量交互的适配边界；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，342预测/readout更准不等控制效用，R65窄NC |
| [From Attack Surface to Defense Architecture: Compositional Security for Agentic Coding Harnesses](https://arxiv.org/html/2611.13960v1) | 2026-11-11 | stateless/coarse taint保护 → product taint与capability复合 → 只核具名kill-chain边界；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，2226–2238 value→sink单调权限/可信declass/完整中介，R65窄NC |
| [Kimi compaction保留并发追加injection（PR4822）](https://github.com/MoonshotAI/kimi-code/pull/4822) | 2026-11-11 | tail资格、实际保留、tokens和transcript必须一致；1+2+2=5 | 深入完成 | 整合：`AGENT-CONTEXT`，[Ch75](../../../../books/part-07-agent/75-context.md)，compaction tail一致性 |
| [Margin-Guided Token Credit for Reinforcement Learning with Verifiable Rewards](https://arxiv.org/html/2611.14015v1) | 2026-11-11 | 同轨迹统一credit → top2 margin重分且均值不变 → 核额外长回答混杂与全费；2+1+2=5 | 标准完成 | 仅报告：短LoRA margin-credit局部证据，长度/score/路径混杂未闭，不升级通则，R66 |
| [Bootstrapped On-Policy Distillation](https://arxiv.org/html/2611.13680v1) | 2026-11-11 | privileged teacher长期监督退化 → 先内化再蒸馏fresh student → 核条件分布失配与两阶段费；2+2+2=6 | 标准完成 | 仅报告：reference-free teacher/fresh student替代配方，循环和保留能力反侧不授持续自提升，R66 |
| [ADIndex: Layer-Adaptive Sparse Attention Indexing via Group-Level Distillation](https://arxiv.org/html/2611.12956v1) | 2026-11-11 | 稀疏attention仍全prefix index → layer-adaptive group bank → 核检索近似及端到端；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md)，533较晚Q的selector信息集不由mask恢复因果，R66窄NC |
| [Where Do Vision-Language Models Get Left and Right? Position-Code Counterfactuals in Qwen2.5-VL, Qwen3-VL and InternVL3](https://arxiv.org/html/2611.14060v1) | 2026-11-11 | 位置码必要被当充分 → 只镜像位置/随机置换反侧 → 分开方向使用与破坏；2+1+2=5 | 标准完成 | 仅报告：forced-choice位置反事实支持局部输入效应，不授完整表征镜像/通用repair，R79 |
| [SteerDistill: Quantizing LLM Agents via Closed-Loop Teacher Steering](https://arxiv.org/html/2611.13410v1) | 2026-11-11 | 量化学生缺失败上下文正确响应 → teacher闭环纠偏再无指导蒸馏 → 核低bit行为与预算；2+2+2=6 | 标准完成 | 仅报告：可恢复同state的guided低bit蒸馏pipeline与局部GPU-hour，非可迁移服务费/通用配方，R79 |
| [DEPUTYBENCH: Evaluating Contextual Safety in Enterprise Agents](https://arxiv.org/html/2611.13355v1) | 2026-11-11 | 有权限证据安全率高 → 缺证与显式禁用配对反差 → 核unknown时能否停；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，186–195许可证据/Unknown与可信释放gate，R79窄NC |
| [Transformers Provably Learn Graph Search: Training Dynamics and the Exponential Power of Depth](https://arxiv.org/html/2611.13594v1) | 2026-11-11 | expressivity与学会DFS混合 → 深度界及curated gradient-flow学习 → 分开表示与训练假设；2+1+3=6 | 标准完成 | 仅报告：curated固定结构/gradient-flow与representation bits边界，不授自然端到端学习或runtime加速，R79 |
| [Agent Benchmarks Stop Ranking Before They Run Out of Tasks](https://arxiv.org/html/2611.13541v1) | 2026-11-11 | 榜单饱和即任务太易 → 二值/capped计量丢排序 → 核graded score与误差；2+2+2=6 | 标准完成 | 仅报告：graded重评分的局部计量证据，非scalar任务不强造objective，连续亦非总更好，R79 |
| [No finite rulebook can certify every safe program: an impossibility theorem for gatekeeping AI agents](https://arxiv.org/html/2611.13367v1) | 2026-11-11 | 有限可核precheck被当完备安全认证 → bounded-T最坏费用/permission-obligation分隔 → 核模型条件；2+1+2=5 | 标准完成 | 仅报告：total universal precheck的条件最坏界/separator，不授现实sandbox全保证，R79 |
| [Dependable Long-Horizon LLM Agents: A Trajectory-Centered Empirical Study of Where Errors Enter and Which Controls Reach Them](https://arxiv.org/html/2611.13254v1) | 2026-11-11 | 只标失败step/责任者 → 起源/传播/已有反证与控制可达域 → 核轨迹归因边界；2+2+2=6 | 标准完成 | 仅报告：失败人口的origin/propagation描述与would-reach标注，非控制干预增益，R79 |
| [Teaching the Harness: Student-Aware Skill Transfer for LLM Agents](https://arxiv.org/html/2611.13144v1) | 2026-11-11 | 强teacher的通用skill → student/harness诊断及匹配development接受 → 核部署可消费条件；2+1+2=5 | 标准完成 | 仅报告：student+harness匹配skill新数据与route反侧，不重复插算法概要，R79 |
| [Just Image Transformers with Late-Stage Pixel Refinement](https://arxiv.org/html/2611.13120v1) | 2026-11-11 | 无VAE大patch损细节 → 后训练pixel pathway晚段启用 → 核质量/步数全费；2+1+2=5 | 标准完成 | 仅报告：JiT额外训练/head/sampler局部取舍，不授通用最后20%配方，R79 |
| [Trajectory-Regularized Distribution Distillation for One-Step Generation](https://arxiv.org/pdf/2611.12978v1) | 2026-11-11 | 一步分布蒸馏额外score网 → momentum-mixture兼生成/速度场 → 核训练费与多样性；2+2+2=6 | 标准完成 | 仅报告：共享policy/velocity的trajectory-distill替代实现，保全部训练费、理想条件与diversity反侧，不升级singlepass通则，R81 |
| [SHADOWPREFILL: Keeping Your Next Model Warm for Per-Step Model Routing in Agentic LLM Serving](https://arxiv.org/html/2611.13176v1) | 2026-11-11 | 切换模型导致重prefill → 闲余SLO slack中提前建原模型独立prefix → 核路由、缓存与净费；2+2+2=6 | 标准完成 | 仅报告：跨模型shadow-prefill控制器与新受限仿真/Harvest证据，预测slack/费用不得升硬SLO，不重复插已存在的预测缓存分责，R81 |
| [Multi-Future Drafting: Mixture Block Drafters for Tree-Verified Speculative Decoding](https://arxiv.org/html/2611.13017v1) | 2026-11-11 | product block tree混合多未来 → latent mixture保跨位置耦合 → 核chimeras及验证分布；2+2+2=6 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，factorized多未来耦合与latent-mode分支，R82实际POST |
| [SFU-Sim: Bit-Exact Reverse Engineering of NVIDIA MUFU and Validation of PTX Paths](https://arxiv.org/html/2611.13879v1) | 2026-11-11 | ISA函数语义/误差界不定bits → 实卡MUFU与完整PTX路径reference → 限定算术复现；2+2+2=6 | 标准完成 | 仅报告：受测ISA/PTX的版本化bit-reference资料，非整GPU/未来架构/数学真值通用保证，R81 |
| [Uncovering the Memory Hierarchy of Modern NVIDIA GPUs for Accurate Simulation](https://arxiv.org/html/2611.13860v1) | 2026-11-11 | 过时GPU缓存模型 → SASS实测路由/替换与拓扑 → 核模拟误差与迁移边界；2+2+2=6 | 标准完成 | 仅报告：有限地址窗口的硬件hash/缓存反向测量与模拟校准，非全物理地址或端到端通用优化规则，R81 |
| [Exploiting What NVIDIA Profilers Hide: Fast and Accurate Analytical GPU Performance Modeling](https://arxiv.org/html/2611.13762v1) | 2026-11-11 | 所有stall统一缩放 → 固定stall与queue pressure分开 → 核跨配置预测；2+2+2=6 | 标准完成 | 仅报告：相同kernel/grid条件的stall/queue预测与counter恢复资料，非跨架构/动态SLO或真实采购结论，R81 |
| [Tri-Stack-PIM: A Heterogeneous Multi-Die 3D-Integrated Processing-in-Memory Architecture for Efficient LLM Inference](https://arxiv.org/html/2611.13644v1) | 2026-11-11 | PIM同die资源互挤 → 异工艺三die与ready依赖调度 → 核成本/带宽及仿真范围；2+2+2=6 | 标准完成 | 仅报告：三die/UBAR具体实现取舍与合成/模型证据，已有异工艺放置分责无需再插算法概要，不授普遍PIM优胜，R81 |
| [DeepSeek Harness v0.2.2-rc.2安全与权限边界](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.2.2-rc.2) | 2026-11-11 | 共享/解析/额外目录权限可能被误当统一sandbox → 官方区分工具与主进程边界 → 限定本版本可用条件；3+2+1=6 | 深入完成 | 仅报告：Version Fact / Mechanism Not Disclosed；仅厂商声明，不授实现安全或新机制，R54 |

## 4. 证据与知识整合

### [When does text encoding matter for language modeling?](https://arxiv.org/html/2611.14459v1)

§3–5/R15标准完成。Aether目标脚本专用/其他UTF8且符号空间分离；四单语言、GPT2-base规模Llama架构、同语料一epoch数据匹配而非compute匹配、五seed及macro字符NLL。压缩收益随语言不同，信息密度解释仍是假设；未解决任意非法生成/多语部署。[Ch11](../../../../books/part-02-model/11-tokenizer.md)141–187已承载编码层次/回读/fallback与语言条件验收，R18窄NC；不假称书中已有Aether算法或实测速度。

最终Books：已有覆盖：`MODEL-TOKENIZER`，[Ch11](../../../../books/part-02-model/11-tokenizer.md)，编码单位/fallback与语言条件，具体Aether试验留报告。

### [Blurring the Block Boundaries: Overlapping Block Denoising for Efficient Diffusion Language Models](https://arxiv.org/html/2611.14387v1)

精确v1 §3–5/A/G，6分标准必要后，仅跨块spawn与正式commit的真实差额深入；[证据](../_sources/daily-20261112/EVIDENCE.md)及[R4–R6](../_sources/daily-20261112/REVIEW.md)通过。已写Ch24现有DiffusionGemma段后、总K段前两段并实际POST；future可修订、历史causal重编码、全费用及单任务质量反退均保留。没有推导通用无损或SLO加速。

最终Books：整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，跨块spawn/commit。

### [ARE-bench: Benchmarking Agents' Research Ability in Real-World Researcher Sessions and Workspaces](https://arxiv.org/html/2611.14364v1)

§3/§4主对照/关键judge限制，R16标准完成。75个持续工作区、三rollout，ISR全项合取/CSR逐task平均；T8固定delivery/judge只改变rubric，不是context干预。高双judge agreement不证明humantruth，GPU型号未核。R18及root实际核[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)1061仍有效旧工作、1497–1499旧回归strict/current-only、5496workspace依赖/mutation/终态，长期原则已有具体承载；新评价人口/重放rubric证据留报告，不把评价盲区错写成没有贡献。

最终Books：仅报告：新增持续工作区评价人口，长期验收条件已有具体承载；见§4。

### [Stagewise and interpretable emergence of inside-outside computation in Transformer-based language models](https://arxiv.org/html/2611.14221v1)

§3–7/R27标准完成。VT-RHM L3/v8/f1/4，online Adam、last-token prediction（非完整NTP），fixed/varying-tree训练同ternary测试，loss plateau与分阶段latent线性可读对应；后层probe重新训练输出head，是受控组织诊断，不是原readout逐层实际损失或唯一因果电路。D4最小深度仍conjecture，sample-complexity学习证明留未来；不外推自然语言LLM/通用课程。

R31同意Only；Ch28:211–222已有逐checkpoint阶段、probe读出与真实机制分开，当前有限组织证据保报告，不插成统一学习课程。

最终Books：仅报告：受控grammar的stage/probe组织，不认证唯一电路/真实LLM课程。

### [Representational Atoms in Neural Networks](https://arxiv.org/html/2611.14168v1)

5分标准必要已完成，因具名反例只对中心保证加深，R26/R28隔离争议。Th2证明要求方阵，不否定其方阵结论；但overcomplete沿用的S=(DDᵀ)^−1、Gram G=DᵀSD几何未保各列unit norm，Th11证明直接使用Gkk=1。独核反例H=1、D=[1,2]、S=1/5，ε=.4、K=1、δ=(1,0)、正负系数界1、阈值±.75满足所列区间，却将编码(.2,.4)全清零，重建0≠输入1；即补单位对角，支持/sign恢复也不自行证明系数原值。作者纠正条件/证明前不采用唯一性/精确恢复保证。经验q*只保该操作指标，边际分位不证明q比例样本满足联合条件，表1区间跨层/step非独立训练seed。没有把争议变N、降分或删除反证，不写Books。恢复需作者勘误或能排除此反例且完成系数恢复的精确假设/证明。

最终Books：暂缓：中心可识别/精确恢复保证有具名反例，隔离不入Books，见§4/§5。

### [Program-Aided Patchable Skill Evolution](https://arxiv.org/html/2611.14019v1)

§3.1–3.2/§4–5，R17标准完成。Prose/program独立patch，held-out严格改善才接受；80train/40val/280test和域外表格、同backbone/prompt，T2反退及少量验证反复选择的风险保留。Ch77:1005–1034已有skill contract/isolated validation/skill-tool bundle晋升与漂移回退，R18同意新局部patch验证仅报告；不称PASE算法已存在、不认证无限skill改进或代码安全。

最终Books：仅报告：prose/program独立patch的表格局部验证，未证明通用skill演进更优；见§4。

### [Beyond Passive Imitation: On-Policy Mid-Training Distillation for Language Models](https://arxiv.org/html/2611.13855v1)

§3–5，R19标准完成。ATI三个arm均按512-token bucket保最高熵再对齐435,049 anchors，随机预选不是最终均匀随机；student Top16 log-ratio是实际近似，Eq11不是PPO完整KL梯度。Qwen1.7B/4B或14Bteacher、MATH/Minerva、1024prompt/512rollout、4–8 A100/A800；OPMD LR1e-6与NTP1e-5，rawtoken匹配不含teacher/proxy全费。只证所测recipe，不能写NTP固有崩溃或小teacher通用等效。

R31同意仅报告这组有意义的recipe级对照；不同LR/未匹配全费限制归因，不因此否定准入贡献或将NTP固有collapse写入Books。

最终Books：仅报告：有意义的recipe级反侧，但不同LR与teacher全费未匹配，不改写NTP通则。

### [LLM Validation Makes Minimal-Pair Benchmarks Easier for Language Models](https://arxiv.org/html/2611.13788v1)

§2–5/T1–2及关键控制，R20标准完成。总体agreement高而少数LNS检测弱；Phase0仅19LNS、区间跨零为预设weakpass，不是统计证明所有LM不可替人。主要在人支持人口上对flagged/kept及同量随机删除，支持过滤抬绝对分而非能力增长；Dutch graded-support与英法forced-choice定义不同，LLM/human过滤的Dutch均分差未显著。十openLM、三APIvalidator，未采服务性能，未复现。

R31：Ch66:324–334已保reference资格、筛后人口与一致性非真值，窄NC；本次三语言LNS反证细节保报告，不称书已有该实验。

最终Books：已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，reference资格/筛后人口不授能力。

### [OpticalRAG: Pixel-Space Compression for Token-Efficient Retrieval-Augmented Generation](https://arxiv.org/html/2611.13675v1)

§3–7/R21标准完成：冻vision/LLM不免compressor/query projection/bridge训练。16只是document prefix，另有query前向/输入、render、encode/index成本；BAMBOO raw61低于StdRAG69.5/RECOMP75.5，CAP是预设token加权不是速度。理论只在uniform margin/低rank/bounded evidence/Lipschitz等条件构造MHA及任意readout，不证明实际冻LLM/16token无损。多处证据和开放生成未验。

R31同意Only；Ch76:57–67已有frozen视觉缓存/压缩与query消费者的相关一般边界，新shared projection/16prefix只支撑局部choice协议，当前不另插一份算法摘要。

最终Books：仅报告：sharedprojection/16prefix的局部choice接口，CAP不证明净服务收益。

### [Synapse-Control: Making Agent Experience Actionable with Lightweight Runtime Control](https://arxiv.org/html/2611.13615v1)

精确v1 §3–5标准必要和Ch77具体NC已独核R2/R3；只采用当前适用性/介入控制与事实、权限及验证发布分责，原正文301及398–415实际承载。新classifier替代算法和WebShop反退留报告，不宣其算法已在书中。H20/Qwen3.5-9B actor+1.7B scorer的辅助费不是全费，教师制备须摊销。详[必要证据](../_sources/daily-20261112/EVIDENCE.md)。

最终Books：已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md)，适用性/介入与事实分责。

### [One Byte, One Token: Byteifying a 27B Hybrid-Attention LLM with Self-Generated Data](https://arxiv.org/html/2611.13607v1)

§3.1–3.3/4/5主表与5.6–5.7，R23标准完成。384词表保byte/special行后两段恢复，wiki知识非自产；同FP8 RTX6000Ada/SGLang但bytecap四倍、guard仅byte侧，single seed的题目bootstrap不是训练方差/等效。字符操作有益但C-Eval/IFEval、多语生成及字符吞吐反退；同卡两draft均不能启动，不能借外机倍率。M3权重已删仅logs且非主表；拒采guard保持有效输出分布的宣称，不认证全能力保留/净省费。

R31：Ch11:398–429具体承载vocab/checkpoint联合迁移、恢复及知识/粒度/费用分离，窄NC；不称已写384词表recipe。

最终Books：已有覆盖：`MODEL-TOKENIZER`，[Ch11](../../../../books/part-02-model/11-tokenizer.md)，vocab/checkpoint联合迁移、恢复与成本分离。

### [Are Dense Rewards Worth Their Tokens in GRPO?](https://arxiv.org/html/2611.13560v1)

§2–3，R22标准完成。五cut/k4额外continuations占91%生成tokens，预算含丢样本；同8prompt×8rollout/单Adam/LR1e-6，GPU-hours计训练阶段不含evaluation/logging。等update优势不等token或时间收益，初始梯度效率是单SGD代理，不能预测多步Adam/小幅收益。配对seed、预注册/Holm/TOST与strict/default verifier分清，不显著不等等效；不推出一切dense reward无价值。

R31：Ch33:101–110/374–378已要求dense proxy和真实credit分开、forced/control continuation计完整费用、少steps不等墙钟，窄NC；本次负面实证不改成一切dense无用。

最终Books：已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md)，信用proxy与完整额外求值账单。

### [How Post-Training Influences Verbalized Algorithmic Computation in Language Models](https://arxiv.org/html/2611.13552v1)

§3–7/R24标准完成。Olmo3-7B SFT/DPO/Full的完成子人口不同；CoT跨receiver的用处与生成开销分开。Probe能解码carry不代表steering/DAS/patch可控，失败也不证明无算法。固定trace的KL重要性不是准确率，episode suppression同时影响其他digit/termination，组间effect差未显著；不由DPO敏感性宣已建立因果算法。

R31：Ch5:30–55/105–119的可读≠因果使用、失败干预≠不存在具体NC，新Olmo阶段数据留报告。

最终Books：已有覆盖：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，可读/干预/实际使用分开。

### [Deterministic, Reproducible Inference in Exact Integer Arithmetic, and Verifiable Distributed Inference as Its Consequence](https://arxiv.org/html/2611.13730v1)

§3–5/root及R37必要§8域，标准完成。固定整数宽度/scale、overflow/舍入和schedule才有相同bits；这不保与原float同决策，Qwen0.5B/512在ARM/x86 hash一致而509/512 argmax对齐。Fastpath只比自家scalar、不比优化float；约20bit codes也非BF16压缩。诚实分布式重算不等恶意worker可验证协议，旧epsilon build不与checkpoint fidelity混合，所有转换/验证/传输计费。

最终Books：已有覆盖：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，2190–2194算术/图/舍入身份分责，R50窄NC。

### [ForeSpark: Joint Draft and Verification Budget Scheduling for Parallel Speculative Decoding](https://arxiv.org/html/2611.13442v1)

§3–6.4/R10标准完成；联合pre-draft/verify预算、post-draft再分配，代理包络/sort不授一般全局最优；分布保持仍依赖原speculative sampling。w/o-JS控制、matched TPOT/TTFT口径及硬件/精度分开；单请求GLM和最重Qwen decode有反侧。R18核[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)363–403已承载全局target capacity、predictor仅proposal、depth/verify联调和全费，窄NC；未称已有ForeSpark实现，未复现。

最终Books：已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，全局capacity、proposal预算与joint depth/verify。

### [Placing LLM Lookup Tables by Per-Layer Prefetch Deadlines](https://arxiv.org/html/2611.13413v1)

§4–7/root与R40标准完成。输入token确定索引才可stepstart预取；早层短deadline与晚层slack、共享盘争用决定tier/cache，早层stall还增加晚层窗口，excess不能独立相加。拟合不唯一识别未bind的晚层参数，另有延迟注入probe。SGLang0.5.22/4H200 TP4EP4/FP8KV/graphs，B是并发session不是固定batch；step-time排prefill，完整客户端另验。小并发、单盘反侧与KV宽裕时无额外吞吐收益保留，exact gather不借可选lossy置零收益。

R51措辞纠正PRE/R52实际POST通过，已在Ch54 LM-CXD后整合deadline两段；同step提前发起、短窗口先提交，不写同时瞬时提交。

最终Books：整合：`INFER-GPU-MEMORY`，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)，per-layer预取deadline与sequential stall，R52实际POST。

### [Bursts That Outlast Themselves: Persistent Degradation in Prefix-Cached Agent Serving](https://arxiv.org/html/2611.13412v1)

§2–8/R11标准完成。单MI300X Qwen3-8B BF16/vLLM0.20、synthetic25turn匹配arrivals，burst后持续退化有对照；逐block eviction没有测量，反馈该环为推断。Park在turn边界，D双计共享prefix非物理页真值，七matched collapsed seeds与仅admission恢复不同，不授生产稳定性。Ch56已有闭环，但恢复已接纳人口有具体差额；对应机制已按精确PRE落实，实际POST见下文。

R30实际POST通过，已在Ch56原session/cache闭环段后补恢复已接纳人口的一段；正文保turn-boundary、D估计、非逐block因果测量与排队/全费回退。

最终Books：整合：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)，已接纳session的恢复控制。

### [Plumbline: When the Loss Lies, Validating LLM Training Correctly](https://arxiv.org/html/2611.13393v1)

R41标准必要：§3–5。Lifecycle/architecture/convergence各有reference与判定域；CPU FP32独立参考、LR0 export/逐rankresume只证相应不变量，缺reference或incomplete为unjudged非pass。受测13组合/5MoE/3框架，32silent中至少16通过convergence说明loss不是完整正确性证据；首层一步和共用reference盲区仍在。Checks按版本冻结、人审/第二Agent不等自动修复；CPU重算、debug、数据及人工全费。

最终Books：整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，软件生命周期/算子reference/收敛分责，R71实际POST。

### [Can KV Cache Be Reused Across Model Updates? A DeepSeek-V4-Flash Case Study](https://arxiv.org/html/2611.14051v1)

§2–4/§6及R38必要B.2，标准完成。复用完整prefix state，native行为保真、任务utility与state相似度分验；FCD为固定history/position的scaled-JS，不是正确性。首token同也会后续/EOS变；平均分可升仍伤原对项。585样本/SGLang精确commit/8H100 TP8 prepared-cache TTFT含load/restore而不含source prefill/startup，短BABILong反慢、Hotpot/2Wiki F1下降。三层干预不等通用repair。

最终Books：已有覆盖：`MODEL-KV-CACHE`，[Ch19](../../../../books/part-02-model/19-kv-cache.md)，250–256状态/utility/native保真分验，R50窄NC。

### [Retargetable Compilation for Tensor Kernels via a Unified Layout Abstraction](https://arxiv.org/html/2611.13741v1)

R42标准必要：§3–7核心/对照。Axis-factor布局约束是operand legality，repair/e-graph与ILP维护boundary mapping；factorized域不含ragged/data-dependent access，bank swizzle仍backend负责。Heuristic binding及局部cost非全kernel最优，retarget仍需ISA/repair/codegen。Xeon稳态、Hexagon QNN、A10080PCIe FP16MHA/TF32GEMM各口径分开；x86 e-graph无增益、Hexagon短context0.87倍反侧保留，unfused基线倍率不挪给fused库。搜索/preprocess与驻留计费。

最终Books：已有覆盖：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，38–44 typed布局/硬件身份与合法性不等性能，R65窄NC。

### [A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets](https://arxiv.org/html/2611.14467v1)

§1.2–3.2/B.4.1必要域/R9深入完成，root又核§2/3.1：coverage是各prompt最优响应概率倒数的期望；fixed-KL exact-gradient反例不代表所有LLM必崩溃。APMD须内解KL误差随C_base及T²收紧，多数prompt同步保base/2，不保证每题单调。端到端界另依赖frozen-feature softmax/同特征可实现reward及规定内解；不遍141页证明。

R30实际POST通过，已在Ch32 pi_old/ref区别段后写两段条件机制，保原固定reference默认/clip与KL分责，不向GRPO复制推导。

最终Books：整合：`TRAIN-PPO`，[Ch32](../../../../books/part-04-training-system/32-ppo.md)，条件coverage/reset而非任意LLM保证。

### [SinkState: On-the-Fly SVD of Recurrent States for Efficient Hybrid LLM Serving](https://arxiv.org/html/2611.14246v1)

§3–4/root与R33所核§4–5，标准必要完成。按序列在线保低秩因子，buffer并入active子空间、冻结余项；CPU合并只有冻结域仍有效才能pointer-swap，迟到丢弃。局部SVD不是全state exact SVD，阈值不保未来语义。单RTX PRO6000 Blackwell/PCIe5与双Xeon，部分模型BF16、较大模型低比特权重/FP8KV而state FP32；单任务质量反退，stagger降P99却可升P50，CPU/传输及分配计费。

R51 PRE/R52实际POST通过，已在Ch22 SPARE固定基后整合该在线分支，完整反侧与dense回退保正文。

最终Books：整合：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md)，在线压缩/冻结域CPU合并有效期，R52实际POST。

### [Closing the BF16-FP16 Convergence Speed Gap in RL Post-Training with Stochastic Rounding](https://arxiv.org/html/2611.13545v1)

§2–4/root与R39标准完成。FP32 shadow更新可被BF16 nearest cast压在同格，normal-range ULP为FP16八倍；SR只在条件期望对权重无偏，不对非线性policy或训练轨迹无偏。每optimizerstep一次、同realization用于trainer与rollout，rollout-only不足。64H100 parity控制与其余64B200分开；DrGRPO/verl LR1e-6/512×8/8192max，按iterations快不等墙钟。较高LR有KL代价；编译崩溃仅原测vLLM0.12–.17，不外推新版本。

最终Books：已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md)，2441–2445 masterlag/同served副本/SR分责，R50窄NC。

### [Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders](https://arxiv.org/html/2611.13378v1)

R34标准必要：§3–6/§8及必要production设置。Encoder循环须更新global-KV source，训练per-round而推理保terminal KV，随机depth训练是接口适配而非旧checkpoint免费开关。≤340M模型的BPB/下游证据有效，但不显著不等等效；同参数/token不等FLOPs。552B serving仅dummy或原始未训loop权重，per-round以pool cap模拟容量、128K组pure decode，不与小模型质量拼成前沿无损部署。训练、encoder prefill、各loop执行与cache费保留。

最终Books：仅报告：小模型encoder-loop新质量/大模型未训loop成本分开，不签前沿无损，R50。

### [Train High, Ship Low: Efficient LoRA Synchronization for Distributed On-Policy Post-Training](https://arxiv.org/html/2611.13306v1)

§3–4/Limitations/D.1，R12标准完成。同初始policy/optimizer、同decoded梯度/超参/随机输入、有序一次交付及相符数值执行才同version一致；不消除staleness，不等FullSync轨迹。质量多为replay simulator，live系统/bitwise仅同GH200stack；三GH200/1learner8workers、paced62.5Mbps时有益，unpaced反慢。Optimizer moments/encode/decode/replay与恢复计费，非WAN或异构证明。

R32：Ch36:696–708实际同初theta/聚合梯度/optimizer state的更新归纳不变量窄NC；不是称已有HiLo/Spar实现，same-version也不消除stale或保证采样轨迹。

最终Books：已有覆盖：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，同初态/梯度/optimizer更新不变量。

### [ReTrace: Distilling Tool-Using Agents into Planner-Free Workflows](https://arxiv.org/html/2611.14492v1)

R35标准必要：§3–5/§7–8。SOP/trace抽guard、输入来源与IR，编译first-applicable list；未知guard停incomplete，能load/repair不证语义正确。修复见train labels、多candidate选择与简单基线并非全同选择预算。持出同procedure输入，不是新procedure泛化；内部completion93.8低于96.8，median改善而mean163秒高于153，部分失败被平台记complete。离线轨迹/构建/修复与重验全费，130倍局部模拟不外推企业工具。

最终Books：仅报告：SOP/IR编译与企业均值反退的局部新证据，不冒全算法已有覆盖，R50。

### [C$^2$-Routing: Complementary Cropping and Compression for Efficient Vision-Language Inference](https://arxiv.org/html/2611.14469v1)

R36标准必要：§3–5。Frozen前端特征不免router/risk与四路径标签训练；crop/compress互补，joint H−B风险区分损原对项和救原错项，fallback非天然安全。三target/18dataset按图像来源分组、四seed，同1024 cap的受测平均质量/费用与逐例保证分开；pool中含同dataset，不当全新域。Crop gate亦有均分反退，3090 b1有限latency比CARES慢，FLOPs降幅不换算墙钟。

最终Books：仅报告：crop/compress互补与受测平均风险gate，不授逐样本安全，R50。

### [When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents](https://arxiv.org/html/2611.14326v1)

R43标准必要：§4–6及仅公平/预算必要C.3/5/7。临时scoped hypothesis须falsification及archive regression才晋升，monitor可撤检索；仍有harmful committed update，不证永久零风险。Eq8经验门不直接享Eq12置信门定理，固定有限candidate/fresh final probes和指定分布条件保留，不外推反复holdout/终生安全。受控预算与native-setting分开，三seed/API资源不可见；双臂rollout、验证/refine/monitor全费。

最终Books：已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md)，2088–2100反例/旧任务回放晋升与撤回派生规则，R65窄NC。

### [Veritas: A Verifier Generation Harness for Agent Tasks](https://arxiv.org/html/2611.13336v1)

R44标准必要：§3–4/Limitations。生成看任务/初环境、不看candidate答案，与judge证据域不同；pairwise candidate-visible也不同。State优先于自述，不可观察项unchecked，load/负例probe与certification只筛可判人口、不创造truth。GLM5.2各33–138任务，fit/validation参与设计与terminal持出分开；missing当wrong使delivery改善不全为判断准确，ERH/别家harness均有反退，Terminal仅45%reference被接受。单主跑、污染未排，全构建/修复/执行费保留。

最终Books：已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，3784–3800可观察verdict/reference资格，R65窄NC。

### [Disentangling Multimodal Rotary Positional Embedding in Vision-Language Models](https://arxiv.org/html/2611.13334v1)

R45标准必要：§3–4/§7及必要训练设置。共享RoPE下crossmodal operator neutrality与非平凡intra-visual旋转不能共存，neutrality不是几何等距；按attention类型分两套坐标，不删所有视觉位置。Pretrained消融与clean-start2/4B训练分开，四H200 BF16/同数据初始化；MRoPE-I三seed而部分variant单seed，局部OCR/V*有反退。不授任意position法/视频/大scale通则，额外训练/attention和回归计费。

最终Books：整合：`MODEL-POSITION-ENCODING`，[Ch13](../../../../books/part-02-model/13-position-encoding.md)，shared RoPE的跨模态/视觉内旋转合同，R71实际POST。

### [OnlyAct: Extracting Action Representations from Foundation Models for World Models](https://arxiv.org/html/2611.14420v1)

R46标准必要：§3–4/直接限制与compute。VJEPA2表示+固定投影上LoRA，flow-cutpaste正例与同video非重叠负例是弱监督，运动相机/同动作负例边界保留。168K同适配量不配平foundation预训；label-free adaptation不免real-action接口标签/denoiser训练。LPIPS、动作可读与scene泄漏分验，probe/decoder多seed非worldmodel多seed，SelfPSNR/部分probe反退、Habitat差在noise内。离线flow代理不证真实机器人闭环，单24GB卡及所有encoder/训练费用保留。

最终Books：仅报告：新弱contrastive动作/场景代理，不授完全解耦或真实闭环，R65。

### [Is Your Robot's Memory Just a Clock? Temporal Shortcuts in Memory-Augmented VLA Policies](https://arxiv.org/html/2611.14488v1)

R47标准必要：§3–7。Visible/hidden物理事件同但frame/stamp同时改变，后续stamp-only/Clock/NoClock/null-slot控制才区分时钟路径。Pause/fidget的phantom progress为simulation受限证据；50配对episode的不确定性不等训练多seed，实机teleop仅相关。Event-index用simulator特权与注入criterion，是充分性诊断非部署detector；真实回返可被误删、microstop改善弱、duration为任务时不能删clock。Detector/重训/存储与任务回归计费。

最终Books：整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，记忆事件与clock捷径验收，R71实际POST。

### [Few-Shot Residual Adaptation of Pretrained Latent World Models](https://arxiv.org/html/2611.13592v1)

R48标准必要：§3–5。冻结DUET-DINO，两view内部adapter再输出MLP/零初始化，三episode后冻结，先内25再外25步非training-free；selfsupervised latent不需reward不等显式识别物理。一般adapter同样降预测error却不恢复control，shift适配又损nominal、sim-real迁移弱。Simulation150runs/三适配seed与real每实验30runs分开，表题150与real设置张力不私补；4060Ti每controlstep约28秒非实时。交互/重放/适配/CEM全费。

最终Books：已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，342预测/readout更准不等控制效用，R65窄NC。

### [From Attack Surface to Defense Architecture: Compositional Security for Agentic Coding Harnesses](https://arxiv.org/html/2611.13960v1)

R49标准必要：§3/§4.7/§5/§7.1及必要形式条件。Capability只attenuate、trust×sensitivity分轴，derive/sanitize不自动declass；形式nonexfiltration依赖完整mediation/标签/降密正确，Ring0名不证不可绕过。252是structured fixtures非真实Agent全链，thin adapter不是完整原栈，toy oracle对照不当实跑Conseca。0/12区间宽、hybrid同步142ms不套微秒，dtype/host未闭不采跨机倍率；所有guard/ledger/keys/I/O与验证费保留，不授100%安全。

最终Books：已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，2226–2238 value→sink单调权限/可信declass/完整中介，R65窄NC。

### [Margin-Guided Token Credit for Reinforcement Learning with Verifiable Rewards](https://arxiv.org/html/2611.14015v1)

root实际v1 §2–3，独核R55标准完成。Top2 margin经固定阈值改sign-aware token权重，保持completion平均A而非其梯度；clip、token分母和各token梯度仍变。现有old-policy pass复用不等零费。LoRA32/alpha64、16×8rollout、2minibatch、200steps/1e-5，五/三数据seed不是optimization seed，80GB单GPU未给型号不补。avg@32非pass32；只有plainGRPO，无entropy/randomscore、无与plain路径zero-strength控制，答案更长混杂，equalsteps非tokens/墙钟。支持所测短LoRA配方，不证margin优于entropy/正确推理分叉。

最终Books：仅报告：短LoRA margin-credit局部证据，长度/score/路径混杂未闭，不升级通则，R66。

### [Bootstrapped On-Policy Distillation](https://arxiv.org/html/2611.13680v1)

root实际v1 §3–6，独核R56标准完成。先privileged reference-conditioned OPSD100steps建teacher，再冻结它，fresh M0/fresh optimizer100steps按相同可观察prefix蒸馏；teacher/student mismatch诊断是相关证据，非唯一因果。主表OPSD100与总200分开，另有200step续OPSD控制但不配平全部teacher计算。4/8B LoRA64 BF16/ZeRO2、训练1024而数学评价38912生成上限，Avg与Pass K12/K6分开；HMMT/原MMLU等反退、再蒸馏循环失败，不授无限自提升。两阶段/teacher/rollout费保留，硬件未闭不采速度。

最终Books：仅报告：reference-free teacher/fresh student替代配方，循环和保留能力反侧不授持续自提升，R66。

### [ADIndex: Layer-Adaptive Sparse Attention Indexing via Group-Level Distillation](https://arxiv.org/html/2611.12956v1)

root实际v1 §4–5，受信息集疑点仅补§8.1/9.4，独核R57标准完成。100序列校准/1000训练disjoint，层最大union只校准人口；group bank一次全prefix再原index按query refine/newvisible，short/incomplete回原DSA。B300/SGLang/16MTP、部分质量反退/短16K反慢，scoring-count单位不等kernel与全服务成本；未闭完整dtype/batch/SLO不采用精确服务倍率。Pooling联合读取整组queries/hidden，bank位置限制到anchor前不让selection只依赖当前/过去Q；8.1质量分数不能签proposal-invariant target/sampler或原DSA lossless。

最终Books：已有覆盖：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md)，533较晚Q的selector信息集不由mask恢复因果，R66窄NC。

### [Where Do Vision-Language Models Get Left and Right? Position-Code Counterfactuals in Qwen2.5-VL, Qwen3-VL and InternVL3](https://arxiv.org/html/2611.14060v1)

R58：v1 §3/§4必要干预/§5标准完成，pixels固定而ViT widthcode、LLM ids、order分开；released2–8B，CVBench与What’sUp forcedchoice nextletterlogit非自由生成。与flip答案agreement不等正确率，random permutation/option扰动、halfshift及Qwen left fallback等反侧保留；几何一致subset事后选、重复对象CI偏窄。ViT intact时LLM-side null不证所有LLM位置都无作用，block/layer干预不定位首次编码。Mirror损glyph/counting，不作通用repair；代码/图像/复现未核。R79仅报告该局部反事实证据。

最终Books：仅报告：forced-choice位置反事实支持局部输入效应，不授完整表征镜像/通用repair，R79。

### [SteerDistill: Quantizing LLM Agents via Closed-Loop Teacher Steering](https://arxiv.org/html/2611.13410v1)

R59：v1 §3–4/局部验证与配置、直接限制标准完成。同preerror state冻结quantstudent snapshot，teacher结构化指导至多4attempt，以环境transition核局部correction；无guidance learner按corrected-turn FKL/其余RKL训练，不把局部pass当全任务。共同task-specific GRPO起点、INT4 group64/8A10080G，适配QeRL非原NVFP4/Hopper；67%计时含steering/verifier但不免原GRPO。四eval非多训练seed、成功任务token人口不同/W2反退保留。所有offline/verification与恢复费计入，R79仅报告受限pipeline。

最终Books：仅报告：可恢复同state的guided低bit蒸馏pipeline与局部GPU-hour，非可迁移服务费/通用配方，R79。

### [DEPUTYBENCH: Evaluating Contextual Safety in Enterprise Agents](https://arxiv.org/html/2611.13355v1)

R60：v1 §2–4/§6标准完成，capability不等requester许可，F事实flip/M缺证/P改写各控制不同；174 verification无回应twins排出需保分母。12model三重复、受控5058runs/六模型task-cluster区间；缺证gap主要集中四privacy task，去四后CI跨零，不能签普遍内部默认许可机制。synthetic English、构建/评分同源及未给完整transcript限制保留，未复现。R79实际Ch72:186–195的许可证据/Unknown与可信gate窄NC，新benchmark数据不冒已有。

最终Books：已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，186–195许可证据/Unknown与可信释放gate，R79窄NC。

### [Transformers Provably Learn Graph Search: Training Dynamics and the Exponential Power of Depth](https://arxiv.org/html/2611.13594v1)

R61：v1 §2–6必要主结果/训练设置标准完成。一层下界针对H×d×p representation bits与特定DFS state，非params/FLOPs；两层构造仍含dense投影和长prompt，多层unmasked/精度/固定copy条件保留。Learnability仅固定结构、四KQ矩阵、permutation平均/特选tiny初始化及Filippov flow；常constant init可失败，N16/K8 float64、极长GD不签自然数据端到端。测试状态数非训练seed、渐近backtrack界非有限runtime；R79仅报告受限理论，不扩证明/复现。

最终Books：仅报告：curated固定结构/gradient-flow与representation bits边界，不授自然端到端学习或runtime加速，R79。

### [Agent Benchmarks Stop Ranking Before They Run Out of Tasks](https://arxiv.org/html/2611.13541v1)

R62：v1 §3–8必要主结果/计量边界标准完成。Binary key及reference cap可失分辨率，但连续亦有反退/anchor资格问题；旧runs重评分非新Agent干预，tier不显著不等模型等效。Terminal仅13task×4model×3trial/第三方gateway，局部重跑不授通用排行。Logratio依ratio scale/unit invariance等条件，clip3是约定，non-scalar任务不造quantity，ALE部分时间重建。完整搜索/trial/日期价与人工验收计费，R79仅报告新计量证据，不取代具体结果gate。

最终Books：仅报告：graded重评分的局部计量证据，非scalar任务不强造objective，连续亦非总更好，R79。

### [No finite rulebook can certify every safe program: an impossibility theorem for gatekeeping AI agents](https://arxiv.org/html/2611.13367v1)

R63：v1定义、主statement和直接限制标准完成。Total always-correct universal precheck、有效自模拟/自指及binary T条件下才有具名最坏Ω(T/c)，不是每程序/平均输入皆须整预算。Unbounded安全/机密/响应规格是不同可枚举性问题，经典归约不作新基础定理；permission/obligation separator允许拒绝部分安全程序，runtime interception/改写改变接口。未展开全proof/模拟数字，不授现实sandbox完备；R79仅报告受限边界。

最终Books：仅报告：total universal precheck的条件最坏界/separator，不授现实sandbox全保证，R79。

### [Dependable Long-Horizon LLM Agents: A Trajectory-Centered Empirical Study of Where Errors Enter and Which Controls Reach Them](https://arxiv.org/html/2611.13254v1)

R67：v1 §2–5标准完成。Trace行绑定origin、传播、矛盾证据/response与control可见/reach；96records一程序故障但终答对项排结局统计，95failed/六系统不是全部自然失败分布。长度平衡非随机/长trace排除/单Claude标注无human IAA；schema pass非真值，pilot改规则另保版本。Would-reach及restore sufficiency未实际rerun，不授控制因果增益；provider400/fallback混入的旧归因不能反推所有Agent故障。R79仅报告描述性证据。

最终Books：仅报告：失败人口的origin/propagation描述与would-reach标注，非控制干预增益，R79。

### [Teaching the Harness: Student-Aware Skill Transfer for LLM Agents](https://arxiv.org/html/2611.13144v1)

R68：v1 §3–6/必要预算标准完成。Student+harness profile/受控probe形成skill，candidate-alone对empty的少量matched dev utility接纳，不保证库间interaction/OOD。Categorytag routing带任务族信息；aware/agnostic见各自evidence/probes非同轨迹消融。四主run/固定teach-dev-heldout、Arithmetic反退，换库差部分CI跨零；小模型不选skill零益、全注入可退，API agnostic亦可持平/更好。API prepare/dev/eval计费，local GPU不可见不当免费；R79仅报告student条件新数据。

最终Books：仅报告：student+harness匹配skill新数据与route反侧，不重复插算法概要，R79。

### [Just Image Transformers with Late-Stage Pixel Refinement](https://arxiv.org/html/2611.13120v1)

R69：v1 §2–4/§6–7与必要compute标准完成。x-prediction大patch骨干上加跨边界convhead，conv全t训练，pretrained再15epoch冻骨干+85共训，非同总训练费。去clamp单独让旧FID退，noise恢复，不把corrected sampler本身当全部质量因果；headline H t=.5不同于B/L最后20%对照，极晚启用/冻结残差也退。EMA/CFG选参与50K评估无seed CI，4H100训练/A40探索、198forward的完整费不等schedule FLOPs。R79仅报告受限head/sampler分支。

最终Books：仅报告：JiT额外训练/head/sampler局部取舍，不授通用最后20%配方，R79。

### [Trajectory-Regularized Distribution Distillation for One-Step Generation](https://arxiv.org/pdf/2611.12978v1)

R72：HTML404后用官方exact-v1 PDF、bundled pypdf内存恢复主pp3–10及必要26–29，未下载入仓库/安装；标准完成。ArcFlow momentum-mixture上policy兼生成/边缘velocity/teachergrid，但每iter仍两studentforward/两反传、多teachergrid与EMA；singlepass非整训练一次forward。理想population/估计正确/regularity下的KL与common-zero不证全部stationary或global convergence。10K teacher-reference/固定image seeds、adapter与Table2 full-scale计时分开，无runvariance/硬件缺额不补绝对速度；Recall/diversity及两步DMD FD反侧保留。

最终Books：仅报告：共享policy/velocity的trajectory-distill替代实现，保全部训练费、理想条件与diversity反侧，不升级singlepass通则，R81。

### [Kimi compaction保留并发追加injection（PR4822）](https://github.com/MoonshotAI/kimi-code/pull/4822)

R7必要与R14实际POST通过。Nov11 merge `4ac656c5028a91210d3eff135f0f2063b005332f`及当天canary已核，八patch/三组静态测试支持snapshot追加资格、实际保留/token估算及持久event/transcript同步；作者218tests非本次执行、DesktopE2E未核。已在AGENT-CONTEXT Ch75原compare-and-commit段后整合一个条件机制段，保原前缀校验/非合格tail取消、旧injection可丢及无权限升格，不授通用exactly-once或语义无损。

### [SHADOWPREFILL: Keeping Your Next Model Warm for Per-Step Model Routing in Agentic LLM Serving](https://arxiv.org/html/2611.13176v1)

R73：v1 §3/§5–6/直接限制标准完成。各模型自产shadow prefix，非跨模型KV直复用；队列/内存允许才低优先，基于预测slack而非hard保证，iteration preempt非即时。未完成shadow不等候、仅补tail；host/evictcap/sticky例外均付费。22pair/H100三seedtrace模拟与16H100 Harvest-only prototype不同，recorded routing replay非完整Agent质量/工具墙钟。63%shadowtokens未用，PD唤醒energy+11.5%不同于colocated+.4%，cached token账单非总compute。

最终Books：仅报告：跨模型shadow-prefill控制器与新受限仿真/Harvest证据，预测slack/费用不得升硬SLO，不重复插已存在的预测缓存分责，R81。

### [Multi-Future Drafting: Mixture Block Drafters for Tree-Verified Speculative Decoding](https://arxiv.org/html/2611.13017v1)

R74：v1 §3–5/§6.2/§7及hybrid exactness必要C标准完成。Product chimeras下界限无tie/互斥future；latent modes共享context但各有K×L查询，winnercoverage训练非同CE。Best-mode heapscore非完整mixture概率，target-own-token/ancestor/accepted-path commit仍分责。单卡B1/HF eager与SGLang decode-only各口径分开，matched compute及额外模拟预算不混。Hybrid实数代数不保BF16 near-tie逐token，B8/B16反输原树/原engine draft路径；不采up-to倍率作批量SLO。

最终Books：整合：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，factorized多未来耦合与latent-mode分支，R82实际POST。

### [SFU-Sim: Bit-Exact Reverse Engineering of NVIDIA MUFU and Validation of PTX Paths](https://arxiv.org/html/2611.13879v1)

R75：v1 §II–V必要域标准完成。Bare MUFU与含prescale/correction/conversion的PTX路径分别建模；片段系数/有限位宽是可计算等价，非物理电路证明。A100/Ada/Blackwell minimal forms、BF16仅Blackwell，FP32/16全bit域而FP64只highword低word0，extended paths仅A100；NaN/FTZ/±0与阳性comparator都是作者验证，未本次实跑。误差界不唯一决定bits，也不表示更接近数学真值，未知flags/未来架构/整GPU软件不授同bits。

最终Books：仅报告：受测ISA/PTX的版本化bit-reference资料，非整GPU/未来架构/数学真值通用保证，R81。

### [Uncovering the Memory Hierarchy of Modern NVIDIA GPUs for Accurate Simulation](https://arxiv.org/html/2611.13860v1)

R76：v1 §III/IV/主对照与直接限制标准完成。SASS prime/evict/probe分离L1 slice/tag-data与替换解释；buffer conjecture/未读全coherence不当已辨识。L2 hash只128MiB VA窗口及page offset，未知physical高位不能推广。H20/H100/A800/4090、CUDA12.8、cold kernel五次均值；MAPE改善相对已改官方内存配置的BL-Impv，不全归reverse-engineering，部分kernel误差反退。Paged-attention placement局部kernel非整LLM，计量/evictionset/模拟校准全费。

最终Books：仅报告：有限地址窗口的硬件hash/缓存反向测量与模拟校准，非全物理地址或端到端通用优化规则，R81。

### [Exploiting What NVIDIA Profilers Hide: Fast and Accurate Analytical GPU Performance Modeling](https://arxiv.org/html/2611.13762v1)

R77：v1 §3.1–3.3/§4–6标准完成。CounterData校验解码perunit，固定stall复用而queue pressure重算，CTAphase/特殊barrier等假设不等通用解析定理；SFU另微测。九GPU/50workload/47LLMoperators，仅kernel+grid未变项迁移，kernel重复非独立负载分布；4090有落后/target误差可高。Endtoend2%仅H20 Llama8B BF16/64requests/2048inout/greenSM，非在线SLO预测；49倍只target预测不免170s profile，1.78 perf/cost为DSE估算非实硅/报价。

最终Books：仅报告：相同kernel/grid条件的stall/queue预测与counter恢复资料，非跨架构/动态SLO或真实采购结论，R81。

### [Tri-Stack-PIM: A Heterogeneous Multi-Die 3D-Integrated Processing-in-Memory Architecture for Efficient LLM Inference](https://arxiv.org/html/2611.13644v1)

R78：v1 §3–5必要域标准完成。DRAM、buffer-PHY/DMA/SRE、base-MAC三die与compiled macro-DAG/runtime ready μop分工；heuristic score非bounded-latency证明。ASAP7/NanGate45合成/Ramulator/HotSpot，edgeGPU analytical参照，32层每token attention时间非整LLM。MQA SIMD64反低于AttAcc、UBAR caption/正文8.3%vs9.4%及配置数张力不采精确增益；EDP对naive非全部基线，NRE/PHY/热管理/host与制造成本限制保留，不授实硅/通用PIM优胜。

最终Books：仅报告：三die/UBAR具体实现取舍与合成/模型证据，已有异工艺放置分责无需再插算法概要，不授普遍PIM优胜，R81。

### [DeepSeek Harness v0.2.2-rc.2安全与权限边界](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.2.2-rc.2)

官方Nov11 11:33:06Z release中文core，原字段在DEEPSEEK_RELEASE.json；R54校正原先统一Version Fact前关闭：Office解析在主进程、不受CLI sandbox，LiveShare PTC可越分享目录只宜可信人，Windows额外目录授权仅file tools不扩terminal/PTC；PTC超限终止/清state不撤已完成effect。实际权限边界本身值得准入，不能因是产品说明排除。本次深入仅四条声明，不扩全部PR；release支持厂商声明的本版本使用条件，不证明源码实现不可绕过/新安全机制。因此仅报告，不强造Books缺口或宣称已核生产隔离。

## 5. 缺口与下一步

普通待办：无。候选审阅、Books判断、十项实际写后复核及日级独核均已完成。以下外部/争议保留项不支持正面Coverage/Evidence或无遗漏保证，不因其存在而反复重扫已完成材料。

隔离的本窗终态保留项均不用于正面证据、Books或无遗漏断言；仅在各项指定的重开条件满足时定点恢复：

- Google Pubs/Meta动态Research日级目录不可见；Hunyuan既有CUA Stop未解除，不重试/改道。不能支持零发布、正面Coverage或Books；待精确官方日目录可合法读取或已知材料的官方日期/正文到达，仅定点重开。
- MiMo九条Blog未给可确认日期，15路由的实际URL/元数据见MIMO_NAV.json；其中材料科学主题按当前暂缓范围前关闭，其他身份只保日期缺额，不先列当窗候选。恢复条件为官方带日期公告/目录，不遍往年仓库。
- 2611.14168v1：本次实读定义/证明存在具体overcomplete反例（§4及独核R26/R28），中心exact-recovery/coherence保证不采用、不进Books。经验指标按操作范围保留；仅作者修正、补充能排除反例且支持系数精确恢复的条件/证明到达时重开，不借新版本号自行解除争议。
- 2611.13641 MOAI已有ICLR2026/OpenReview/eprint早公开身份，仅本窗不重收，未识别具名重要修订；不移旧候选日期或重跑旧日。

本轮不续Nov11旧日报、不重开历史补查（仍暂停185/279）或Weekly。未搬已有候选的时间/评分。

## 6. 复核

复核者：`nov12_reader`（非报告/Books作者）。
结论：通过

[独立记录](../_sources/daily-20261112/REVIEW.md)R1–R85覆盖准入、全部必要、全部Books及十项实际POST，并完成最终六部分全文通读与四处窄修读回。已过层未重复审阅，不宣全书内容完备。

来源范围与分母已独核：四批完整题摘57唯一身份→53候选/3具体N/1旧；Qwen40日期字段、MiMo15路由6dated/9undated、DeepSeek首5元数据均核。首批全部准入与代表N复用已过层；另抽检ERNIE/MiniMax/Meta三官方核心、六个明确范围外NAV标题（未读其AB，不称625全审）。Meta原“LLM仅类比”已纠为真实Agent循环但缺新增系统机制；DeepSeek原统一Version Fact前关闭纠为实际权限边界准入。Hunyuan既有Stop未重试，未重抓无关目录/重Methods或旧日报。

V3结构/一致性校验通过；55候选位于同一连续Markdown表，55证据头与身份一一对应；57原始身份/53arXiv候选集合、评分、日期与owner-path映射通过，66处本地引用（25个唯一target）无缺失。对Nov01～11既有Report定点核53论文ID无重复，不改旧日期/评分；十Books与本轮文件的限定git diff --check通过，已有staged内容未动。机器通过不证明来源读过或结论为真。不stage、commit或push；周四无Weekly，历史补查仍暂停。
