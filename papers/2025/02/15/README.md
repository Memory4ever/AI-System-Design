# Daily Research — 2025-02-15

**规范：** V3
**窗口：** 2025-02-14 ～ 2025-02-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T15:14:19+08:00

## 1. 结论

本窗保留 25 个唯一材料家族：23 份 arXiv 首版和两项版本化发布。4 份论文、2 项发布完成深入审阅，其余做了定点标准审阅；结论是作者理论、实验或发布证据，不是本项目复现。最值得带回系统设计的是三个边界：masked diffusion 的平均 token 质量与整串正确性有不同的并行条件；约束正式输出不必约束临时推理；在线 P/D 改派可以保持已部署分片不变，但不能省略 KV 交接与故障处理。

上述三个差额已分别写入 Ch24、Ch44 和 Ch55，并由非写入者读回。InfiniteHiP 的完整可寻址历史与 HBM 热工作集已由 Ch45 承载；本日不重复写入。两项发布只记录当时实际新增的 backend 组合和可取得的复现工件。机构历史目录的不可见部分与用户暂停来源按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 当日末公开目录快照](https://web.archive.org/web/20250214164852id_/https://openai.com/research/) 的可见研究卡；[Model Spec 公告](https://openai.com/index/sharing-the-latest-model-spec/) 为 02-12，未发现本窗新增 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research 2 月 14 日快照](https://web.archive.org/web/20250214114544id_/https://www.anthropic.com/research) 与官方日期边界 [02-10 Economic Index](https://www.anthropic.com/research/the-anthropic-economic-index)、[02-24 Claude 3.7](https://www.anthropic.com/news/claude-3-7-sonnet)；可见项未命中 | 受阻 | 回放的动态目录不能证实 02-14 傍晚更新；见 §5 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 夹住 02-12/02-20；[Google Research 2 月归档](https://research.google/blog/2025/02/) 与 arXiv 官方批次；保留 Google 作者的 Universal Model Routing，跨来源不重复计数 | 受阻 | Google Research 独立论文目录当前无可按日还原列表；其可见主题与博客、论文原件交叉，不外推完整机构目录 |
| SRC-META-AI | [FAIR Research 窗后近邻快照](https://web.archive.org/web/20250215183502id_/https://ai.meta.com/research/)、官宣 [02-07 FAIR 已公开研究](https://ai.meta.com/blog/machine-intelligence-research-new-models/) 与 arXiv；保留 Meta 作者的 Spectral Journey | 受阻 | Research 回放不是完整按日论文索引；见 §5 |
| SRC-QWEN | [官方 Blog 历史列表首屏](https://web.archive.org/web/20250215132716id_/https://qwenlm.github.io/blog/) 从 01-28 Qwen2.5-Max、VL 到 01-26 的 1M 模型，停止在已早于窗口的条目；未发现本窗发布 | 已检查 | 无 |
| SRC-DEEPSEEK | 主页接官方 [API 发布时间索引](https://api-docs.deepseek.com/news/news250120/) 01-20 R1 至 03-25 V3，以及 [Open Source Week](https://github.com/deepseek-ai/open-infra-index#readme) 开源顺序；DeepGEMM 仓库创建不是公开发布 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 时间序 02-19 MoBA、02-17 Kimi Latest 至 2024-09，补查 [Kimi k1.5 官方仓库](https://github.com/MoonshotAI/Kimi-k1.5) 与本窗建库日期查询，未发现另一个首发 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 按用户授权暂停整源，关联或无法隔离材料不作为发现、证据或 Books 输入 | 受阻 | 用户明确恢复授权前不查，不作零命中判断 |
| SRC-ZAI | 先查 [官方 Research 全部目录](https://www.zhipuai.cn/zh/research) 可见首屏至 2025-12-09，再查 [GLM-4](https://github.com/zai-org/GLM-4) 和 [官方发布说明](https://docs.z.ai/release-notes/new-released)；这些入口未提供本窗条目 | 受阻 | 2025-02-14 历史 Research 的可检验完整日期切片未恢复；见 §5 |
| SRC-BYTEDANCE-SEED | [Seed Research](https://seed.bytedance.com/en/research) 与 [论文目录](https://seed.bytedance.com/en/public_papers) 主线主题，补 arXiv、[VideoWorld 同日版本树](https://huggingface.co/maverickrzw/VideoWorld-GoBattle/commits/main) 与 GitHub README；当窗保留 VideoWorld 工件及共同作者的 MME-CoT | 已检查 | 仅限可恢复的公开研究和相关工件，不外推完整历史机构目录 |
| SRC-BAIDU-ERNIE | [ERNIE 博客](https://ernie.baidu.com/blog/zh/) 当前跳转产品页，[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 为更晚 4.5 线；本窗定点无可确认发布 | 受阻 | 早期官方研究目录需历史快照或等价官方日期索引；见 §5 |
| SRC-XIAOMI-MIMO | [首个 MiMo 系列官方仓库](https://github.com/XiaomiMiMo/MiMo) 的首次发布记录为 2025-04，晚于本窗 | 不适用 | 无；仅 MiMo 来源，在本窗尚未发布 |
| SRC-MINIMAX | [技术博客](https://www.minimax.io/blog) 与 [MiniMax-01 官宣](https://www.minimax.io/news/minimax-01-series-2) 01-15，官方仓库补核；可见资料未提供 02-14 有效事件 | 受阻 | Feb 2025 机构发布切片不可见，不能把 MiniMax-01 初次官宣作为窗口全覆盖；见 §5 |
| SRC-ARXIV | [Fri 14 Feb 官方 cs/new 历史快照](https://web.archive.org/web/20250214055137id_/https://arxiv.org/list/cs/new) 在窗口内抓取；按 12 分类与项目主题限定，分 New 494 / Cross 35 / Replacement 329 检查相关切片，按 arXiv ID 去重后停止于当批尾部 / 858。见[具体选择和排除](../_sources/daily-20250215/DISCOVERY.md#arxiv) | 已检查 | 并非 858 篇逐项评审；暂停关联材料未查，早稿/版本判断按 §5 保温 |
| SRC-MLSYS | 由 ThunderServe 的 MLSys 注记定点比对[官方会议记录](https://proceedings.mlsys.org/paper_files/paper/2025/hash/c2a0e26dd9ee7d57e92bb1c24b39659a-Abstract-Conference.html)，不扫整届；正式记录不是 02-14 首发依据 | 已检查 | 无 |
| SRC-OPENREVIEW | 用户暂停一个指定家族；不访问此家族的页面、检索或镜像，本窗不扫描论坛批次。其他已见会议线索只使用独立作者入口/正式索引核对 | 未触发 | 不把暂停家族视为已覆盖 |
| SRC-DEEPGEMM | DeepSeek 建库时间触发定点核查；[官方 Open Source Week](https://github.com/deepseek-ai/open-infra-index#day-3---deepgemm) 自 02-24 起的 Day 3 才公告公开 | 已检查 | 窗外，不计作候选；未从建库时间推断上架 |
| SRC-SGLANG | 不是周级扫描；仅由已有重要发布线索定点 [v0.4.3](https://github.com/sgl-project/sglang/releases/tag/v0.4.3) 和对应标签/PR。GitHub `published_at` 当窗，限定 MLA、FA3、EAGLE2 变更 | 已检查 | 无；不扫描普通修复或重报宣传数字 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [InfiniteHiP: Extending Language Model Context Up to 3 Million Tokens on a Single GPU](https://arxiv.org/html/2502.08910v1) | 2025-02-14 | 从常驻/删历史转为分层 sparse 读取、UVM 全历史和双热工作集，容量、读集质量与延迟另验；2+3+2=7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 完整可寻址历史与 HBM Residency](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#完整可寻址历史与-hbm-residency-可以分离) |
| [ThunderServe: High-performance and Cost-efficient LLM Serving in Cloud Environments](https://arxiv.org/html/2502.09334v1) | 2025-02-14 | 异构云 joint placement 将 KV 链路纳入分组与 P/D 配对，在线仅改角色而非重新分片；2+3+2=7 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [Ch55 阶段专用硬件与可改派余量](../../../../books/part-05-inference-system/55-pd-disaggregation.md#阶段专用硬件与可改派余量) |
| [Theoretical Benefit and Limitation of Diffusion Language Model](https://arxiv.org/html/2502.09622v1) | 2025-02-14 | 同一并行因式化在 token 质量与整串有效性下有不同轮数边界；3+1+3=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 学习误差与因式化误差](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同样的步数仍有学习误差与因式化误差两本账) |
| [CRANE: Reasoning with constrained LLM generation](https://arxiv.org/html/2502.09061v1) | 2025-02-14 | 受限答案语法若从第一 token 生效会压缩计算前缀；区分自由工作段与受限答案段；3+2+2=7 | 深入完成 | 整合：`INFER-DECODE` [Ch44 Structured Output](../../../../books/part-05-inference-system/44-decode.md#structured-output-要在预算耗尽前证明可完成) |
| [SGLang v0.4.3](https://github.com/sgl-project/sglang/releases/tag/v0.4.3) | 2025-02-14 | 明确改变已发布 FlashInfer MLA、FA3 prefill 与 EAGLE2 backend 边界；2+2+1=5（重要发布） | 深入完成 | 仅报告：旧标签的支持矩阵，不改变通用 planner / backend 合同 |
| [VideoWorld：tokenizer 与 CALVIN policy 工件](https://huggingface.co/maverickrzw/VideoWorld-GoBattle/commits/main) | 2025-02-14 | 作者公开主支新增从 CALVIN 配置到权重 / tokenizer 的两项缺失依赖，缩小可运行性缺口；2+2+1=5（重要发布） | 深入完成 | 仅报告：工件可达性不改变已知世界模型或动作机制 |
| [Universal Model Routing for Efficient LLM Inference](https://arxiv.org/html/2502.08773v1) | 2025-02-14 | 以共享有标签探针刻画未见模型，不必每新增模型就重训固定类别头；2+2+2=6 | 标准完成 | 仅报告：探针覆盖和成本代理限制迁移，未证明线上路由质量 |
| [IHEval: Evaluating Language Models on Following the Instruction Hierarchy](https://arxiv.org/html/2502.08745v1) | 2025-02-14 | 把普通任务能力、角色对齐和权限冲突分开测，避免用单一遵循率替代冲突验收；2+2+2=6 | 标准完成 | 仅报告：具体 benchmark 版本与人口，不是权限执行证明 |
| [CopySpec: Accelerating LLMs with Speculative Copy-and-Paste Without Compromising Quality](https://arxiv.org/html/2502.08923v1) | 2025-02-14 | 以会话历史的重复续写为条件，增量 n-gram 索引与目标复验可和模型 draft 共存；2+1+2=5 | 标准完成 | 仅报告：只支持重复工作负载的局部选择，未推出新 verifier |
| [RoSTE: An Efficient Quantization-Aware Supervised Fine-Tuning Approach for Large Language Models](https://arxiv.org/html/2502.09003v1) | 2025-02-14 | 在 SFT 内模拟 W/A/KV 量化，按误差选择旋转，反证全部模块统一旋转；2+2+2=6 | 标准完成 | 仅报告：作者质量实验不足以签实际低比特部署成本 |
| [On multi-token prediction for efficient LLM inference](https://arxiv.org/html/2502.09419v1) | 2025-02-14 | 用未来位置分布与接头对照解释冻结 NTP 层对 MTP 的适配限制；2+1+2=5 | 标准完成 | 仅报告：预测指标非目标验收率或系统加速 |
| [SelfCite: Self-Supervised Alignment for Context Attribution in Large Language Models](https://arxiv.org/html/2502.09604v1) | 2025-02-14 | 固定句子，分别移除/仅保留所引证据的 ablation 给引用候选打分；2+2+2=6 | 标准完成 | 仅报告：代理依赖不能作为独立证据蕴含门 |
| [CoT-Valve: Length-Compressible Chain-of-Thought Tuning](https://arxiv.org/html/2502.09601v1) | 2025-02-14 | 把输出预算由软 prompt 转成可调参数方向，对比简单与难题压缩边界；2+2+2=6 | 标准完成 | 仅报告：不是硬长度限制或通用难度控制 |
| [When do Neural Networks Learn World Models?](https://arxiv.org/html/2502.09297v1) | 2025-02-14 | 偏向低阶 proxy task 的任务分布可打破未辨识性，而任务多本身不够；2+1+2=5 | 标准完成 | 仅报告：Boolean latent 的可辨识性，不当作世界动态或行动保证 |
| [You Do Not Fully Utilize Transformer’s Representation Capacity](https://arxiv.org/html/2502.09245v1) | 2025-02-14 | K、V 从同一 token 多层表示择取，Q 不变，区别于只扩 token 窗；2+2+2=6 | 标准完成 | 仅报告：架构对照限定，小模型的表征/容量不能换成 serving 结论 |
| [EmbodiedBench: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents](https://arxiv.org/html/2502.09560v1) | 2025-02-14 | 高层语义与低层原子执行分层测，视觉 grounding 与 action 接口影响可归因性；2+2+2=6 | 标准完成 | 仅报告：模拟器、观察和执行接口的局部评价，不是实体控制验证 |
| [MME-CoT: Benchmarking Chain-of-Thought in Large Multimodal Models for Reasoning Quality, Robustness, and Efficiency](https://arxiv.org/html/2502.09621v1) | 2025-02-14 | 让同一模型在 perception/reasoning 分桶下比 direct 与 CoT，并另计冗余步骤；2+2+2=6 | 标准完成 | 仅报告：部分同模态任务上的提示反证，不迁移排行或通用预算规则 |
| [Task Generalization With AutoRegressive Compositional Structure](https://arxiv.org/html/2502.08991v1) | 2025-02-14 | 可辨识的有限子任务与中间观测将指数个组合拆回原语覆盖；2+1+2=5 | 标准完成 | 仅报告：构造任务族与示例限制，不等开放域泛化 |
| [Escaping Collapse: The Strength of Weak Data for Large Language Model Training](https://arxiv.org/html/2502.08924v1) | 2025-02-14 | 迭代合成与可判分困难项的弱外源标注配合，避免把合成比例本身当塌缩原因；2+2+2=6 | 标准完成 | 仅报告：结论依赖理想 learner / evaluator，实测跨任务效果不一致 |
| [Variational Rectified Flow Matching](https://arxiv.org/html/2502.09616v1) | 2025-02-14 | 在平均速度场外显式引入轨迹共享 latent，决策问题是局部速度有歧义时是否值得引入后验；2+1+2=5 | 标准完成 | 仅报告：同 NFE 的 FID 对照没有同总训练费用或普适速度证据 |
| [Cost-Saving LLM Cascades with Early Abstention](https://arxiv.org/html/2502.09054v1) | 2025-02-14 | 小模型能直接拒答而不触发贵模型，需同时付可答覆盖率损失；2+2+2=6 | 标准完成 | 仅报告：离线阈值与成本函数的局部界限，不作一般服务建议 |
| [SelfElicit: Your Language Model Secretly Knows Where is the Relevant Evidence](https://arxiv.org/html/2502.08767v1) | 2025-02-14 | 深层注意力可作为已有上下文中证据的 proposal，再以高亮重新生成；2+1+2=5 | 标准完成 | 仅报告：attention 不是证据支持或正确性判定 |
| [Spectral Journey: How Transformers Predict the Shortest Path](https://arxiv.org/html/2502.08794v1) | 2025-02-14 | 从小图 Transformer 的边表示提取与 line-graph 谱几何关联的启发式，而不是只看任务准确率；2+1+2=5 | 标准完成 | 仅报告：受控小图和事后算法，不等通用规划机理 |
| [Self-Consistency of the Internal Reward Models Improves Self-Rewarding Language Models](https://arxiv.org/html/2502.08922v1) | 2025-02-14 | 将同底座的 judge / implicit reward 分歧用作筛选与训练信号；2+1+2=5 | 标准完成 | 仅报告：一致性与人类偏好/独立真值非同一合同 |
| [DiffoRA: Enabling Parameter-Efficient LLM Fine-Tuning via Differential Low-Rank Matrix Adaptation](https://arxiv.org/html/2502.08905v1) | 2025-02-14 | 先用可微门选择层内模块，再用固定 rank 适配，区分选位置与选 rank；2+1+2=5 | 标准完成 | 仅报告：局部搜索与理论条件不能宣布多数 LLM 的最优放置 |

## 4. 证据与知识整合

### [InfiniteHiP: Extending Language Model Context Up to 3 Million Tokens on a Single GPU](https://arxiv.org/html/2502.08910v1)

§4、Appendix A/G：对 Query block 由粗到细用代表 key 估分，各级 mask 分频刷新，随后以不同 RoPE 规则读被选 KV；GPU 为 mask 选择和实际 BSA 分设 bank，host 持完整可寻址副本，页表与 LRU 只改变驻留。Tables 3–5、Fig. 5、Appendix E.4：attention kernel 与服务口径不同；Table 4 用单 RTX 4090、PCIe 4.0 ×8、AWQ Llama3.1/FP8 KV，Fig. 5 另有 L40S 48 GB，极长 dense 参照含逐层估算。RoPE 处理会增加 prefill 时间；passkey 找到远位置不等长文任务不退，首字和 host 容量仍增长。Ch45 已明确证明「未读取／未驻留／语义删除」不同，且保留精确性和全部 I/O 的边界，不为此写第二条主线。

### [ThunderServe: High-performance and Cost-efficient LLM Serving in Cloud Environments](https://arxiv.org/html/2502.09334v1)

§3.1–3.4：离线用链路矩阵初始化 GPU 分组，试探 phase designation / 并行布局并以 α–β 估计 KV 通信选择 P/D 配对；TP 限制节点内。在线只在固定分组与参数布局上改角色/匹配，失去的 KV 不会因此恢复。§5.1–5.4、Appendices C/G/J：LLaMA-30B、Azure coding/conversation 到达按 Poisson 重放；异构云和同构对照分别报告阈值下的 SLO attainment，链路和模拟器另验；Fig. 6 用 LLaMA-13B/A5000 展示工作负载和配比互作，非同一个端到端配置。实验绑定池和工作负载，不能推出跨地域、任意故障或零迁移费用。Ch55 新段区分离线上线成本、角色改派、在途 KV 权属及全重规划回退，实际写后读回。

### [Theoretical Benefit and Limitation of Diffusion Language Model](https://arxiv.org/html/2502.09622v1)

§4.1–4.2 的 TER 是论文定义的 log generative perplexity，不是逐词匹配率。假定反向逐位置条件 KL 小、固定 n-gram 阶与目标误差，Theorem 4.2 存在不随序列长度长大的 schedule 步数上界；§4.3 Theorems 4.3–4.4、Appendix C 则用构造 HMM 与逐位置独立逆向生成，支持最坏情形把低 SER 所需轮数推向线性。两者不是在同一个指标/分布上相反结论。§5 正式语言与 §6 MDLM-OWT/GPT2-medium、GSM8K 部分对照不是受控的通用 dLLM 性能证明；每轮宽度、KV 复用及推理质量仍须单独验收。Ch24 实写「整串约束要测序列」而不外推理论适用域，写后已读回。

### [CRANE: Reasoning with constrained LLM generation](https://arxiv.org/html/2502.09061v1)

§3 Proposition 3.1 是有限输出语言、常深模型下的表达力边界；构造定理对特制模型/语法成立，不能移作任意已训练 checkpoint 的保证。§4 Algorithm 1 用显式 delimiter 在 unconstrained 工作段和 formal grammar 段间切换，依赖 logits 与可靠状态机。§5 Tables 1–2 分开 parse/compile 与功能正确，用同 IterGen/SynCode 的全程限制和自由 CoT 作对照（GSM-Symbolic、FOLIO；PyTorch、两张 RTX A5000、任务分别 600/800 new-token cap）；不是普遍支持提升或不增加预算。Ch44 新段在原长度预算/完整性门前补语法作用域：边界不成或截断就不发布下游 payload，仍独立做语义验证，写后已读回。

### [SGLang v0.4.3](https://github.com/sgl-project/sglang/releases/tag/v0.4.3)

GitHub `published_at=2025-02-14T02:50:47Z`（北京 10:50:47）。[#3550](https://github.com/sgl-project/sglang/pull/3550) 把 FlashInfer MLA paged wrapper 接入指定 DeepSeek 路径；[#3442](https://github.com/sgl-project/sglang/pull/3442) 是 Hopper/CUDA 12.4+ 上的 ragged FA3 路径，不等任意硬件或整个 decode；[#3466](https://github.com/sgl-project/sglang/pull/3466)、[#3500](https://github.com/sgl-project/sglang/pull/3500) 与发布说明确定 EAGLE2 扩到 Triton（另有 FlashInfer 路径）。这改变标签可选执行路径，未按本项目 workload 独立对照、运行或验证任意组合兼容。宣传倍数没有进入采用链；长期的 backend/correctness 解耦已有，不把版本矩阵写入 Books。

### [VideoWorld：tokenizer 与 CALVIN policy 工件](https://huggingface.co/maverickrzw/VideoWorld-GoBattle/commits/main)

公开 <code>main</code> 的 [02-10 精确树](https://huggingface.co/maverickrzw/VideoWorld-GoBattle/tree/36e8082c8c67421c9f7b16c419ff3a95f753ea1c) 有 Go/视觉权重/初始化，但无 CALVIN policy 与语言 tokenizer；北京 02-14 16:55:08 的 [b46bec6](https://huggingface.co/maverickrzw/VideoWorld-GoBattle/tree/b46bec6d71130407eadf8031db2f70ba69fe7d67) 新增六个 tokenizer 文件，18:32:04 的 [dd32db3](https://huggingface.co/maverickrzw/VideoWorld-GoBattle/tree/dd32db3670915366a312b2e1e4d319280ba85c8c) 再新增 `calvin_model.pth`。[同日作者 README](https://github.com/ByteDance-Seed/VideoWorld/blob/0fa123391b7603aef1a7249cb70b993794d0cfce/README.md#robotics) 实际列出两项依赖，并说明默认 Go 路径不再绑 KataGo，原论文的 KataGo 测法并未因此改变。以既已公开的同一工件仓库的首次可见主支新增作归档事件，不把 git 时间当全球首发证明；未下载大权重或运行，不宣布整套复现闭合。原 [2501.09781](https://arxiv.org/abs/2501.09781) 不重报论文首发。

### [Universal Model Routing for Efficient LLM Inference](https://arxiv.org/html/2502.08773v1)

§§3–4 定义 route 到软成本加权预期损失最小的模型；模型入池先在共同标注探针得到 correctness vector，按 K-means 或 learned prompt cluster 压缩，再对未见模型做路由。§6/Fig. 2 的 model split 与 prompt split 分离，测试模型只在 validation probe 测表现；对照 random、K-NN、clairvoyant 固定池。它把重训换成每个版本的校准与错误代理，未覆盖探针分布外、评分器不可靠、负载 SLO 或新提供商的真实账单。

### [IHEval: Evaluating Language Models on Following the Instruction Hierarchy](https://arxiv.org/html/2502.08745v1)

§3 与 §4/Tables 1–4：在同一任务族分别测单一 reference、按角色组织但无冲突、角色之间有冲突。九项任务 3,538 个实例；普通任务能做不表明能在低权限数据干扰下保主指令。设定中提示强调规则未明显修复问题，措辞严格程度可能压过预期优先级。该层只测有限模型和任务的行为，不公布可执行注入素材，也不以测得模型遵循率替代服务端 authorization、协议隔离或独立工具检查；[NAACL 正式公开](https://aclanthology.org/2025.naacl-long.425/) 在后，不重算首发。

### [CopySpec: Accelerating LLMs with Speculative Copy-and-Paste Without Compromising Quality](https://arxiv.org/html/2502.08923v1)

§§3.1–3.3 在已有会话维护长度 γ 的增量 hash map，匹配生成后缀时借原上下文后续作为 proposal；目标模型复验，失败不 commit，未匹配可继续模型 drafter。相对既有 n-gram copy，只保留其工作负载证据：§§4–6 的 MT-Redundant 改写、普通 QA/摘要与多轮纠错的命中不均，γ 与 copy 长度改变误匹配与复验费用；§6.1 有组合消融而非只有新数据集。实现计时和 greedy/复验设定不外推到生产吞吐、一般采样等价或任何上下文都能越长越快。

### [RoSTE: An Efficient Quantization-Aware Supervised Fine-Tuning Approach for Large Language Models](https://arxiv.org/html/2502.09003v1)

§§3–4/Algorithm 1：用 STE 在训练过程中考虑部署量化，依据经验误差决定是否置入随机 Walsh–Hadamard 旋转，而非全层统一 rotation；分析限定过参数最小二乘。§5/Tables 1–3：Pythia/TL;DR、Llama3.1 8B/Tulu3，作者的 W4A4KV4 与多个 PTQ、STE 比较支持选择式 rotation；全加 rotation 反退，Llama 仍有 BF16 质量差。额外训练与量化 kernel/吞吐不是同一证据，未跑部署。

### [On multi-token prediction for efficient LLM inference](https://arxiv.org/html/2502.09419v1)

§2 用已有 next-token 模型的数值边缘化近似估计多步预测，真实中间 token 给出的条件式属于不同信息权限。§3 对比冻结骨干加 MTP heads 与联合微调；冻结时越远的预测更难，联合训练可缓解但不消除。有限预测/数据分布的观察只支持把 frozen head 作为需验的接入方案，不能用 accuracy 代替目标 verifier 的连续接纳长度、推理形状和墙钟。

### [SelfCite: Self-Supervised Alignment for Context Attribution in Large Language Models](https://arxiv.org/html/2502.09604v1)

§2.2 保留/去掉同一组引用后，比较固定句子的模型似然以分别近似 sufficiency 和 necessity；§2.3–2.4 保持陈述不变为 BoN 重排 citations，或做 SimPO。§§3–4/Tables 1、3–4 的 LongCite-8B / LongBench-Cite 对照显示长度偏差必须控制：不限制会把引得更长当作高 reward，随机改 citation 的 off-policy 对照会退。裁决同一模型的行为依赖不等事实蕴含或独立人工证据；重排和二次前向也不是免费。

### [CoT-Valve: Length-Compressible Chain-of-Thought Tuning](https://arxiv.org/html/2502.09601v1)

§3/§4 Tables 1–3：从同问同答不同长度的解中构造或训练 Δθ，用系数 α 改变输出长度；MixChain 的生成和正确答案筛选要计入。QwQ-32B-Preview 在 GSM8K 的短链代价小于难题 AIME，但出现额外错误；prompt 控长亦非同义替代。这只是模型/题族的长度—正确性取舍，不是逐请求最优路由、硬 token cap 或 task CoT 真实性度量。

### [When do Neural Networks Learn World Models?](https://arxiv.org/html/2502.09297v1)

§§2–4：Boolean 潜变量、可逆观测生成与 realization-degree 的理想化目标。Thm. 4.4 均匀取任务仍不能区分潜变量的任意双射，Thm. 4.8 对特定低阶偏重且包含非零 degree-1 概率的任务分布，使极限最小器恢复到符号和置换。§4.3 OOD 是 Hamming-ball 到全 Boolean 支持上的 parity 等构造；不证明 SGD 找到最小器，也不证明视频网络有因果动力学或行动可控。

### [You Do Not Fully Utilize Transformer’s Representation Capacity](https://arxiv.org/html/2502.09245v1)

§§4.1–4.3 的查询依然取上一层，K/V 从同一 token 的历史深度输出按 head 做 convex mixing，static/dynamic router 不等增加序列历史。§5、Appendix D 对比同类 LLaMA 与 Hyper-connections，并看 linear probe、entropy、参数/forward FLOPs；训练可重用已存的中间激活，推理的 reading/暂存仍有代价。小模型对照不能把表征度量当普适因果解释、上下文扩展或运行时 KV 证书。

### [EmbodiedBench: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents](https://arxiv.org/html/2502.09560v1)

§§4–5、Appendices C/E/F：1,128 个任务，四环境分别用语义动作/原子导航与操控；控制观察、可调用动作和输出接口，另测分辨率、bbox 与跨步图像。作者 13 模型的显示结果及失败归类支持「高层规划分数不能搬给低层控制」；检测框移除退步，多历史图像也不自动帮助。不是实体机器人闭环或跨动作接口的公平冠军榜，无实体安全采用。

### [MME-CoT: Benchmarking Chain-of-Thought in Large Multimodal Models for Reasoning Quality, Robustness, and Efficiency](https://arxiv.org/html/2502.09621v1)

§§2–4/Figs. 6–7：标注关键步骤、perception 与 reasoning 分桶，分别计算同模型 direct/CoT 的 stability、efficacy，再由 evaluator 判步骤相关和反思是否有用。§4.2 对部分视觉任务观察到 CoT 反退；结果限题目、prompt、解析/判分和模型，忽视不同推理接口会混淆强制反思与模型能力。作者 [数据页](https://huggingface.co/datasets/CaraJ/MME-CoT) 同日公布；只采用评价设计和安全分层，不采模型排行榜或同族不能隔离部分。

### [Task Generalization With AutoRegressive Compositional Structure](https://arxiv.org/html/2502.08991v1)

§3.3–3.5/Theorem 3.3：有限阶段子任务、可辨识条件和带中间结果的训练/测试示例下，用 MLE 学原语、用测试 demonstration 区分，所需已见 task 数约为 D·log(DT)，不是说样本、模型容量或推断成本都与 T 无关。§4/Fig. 2、§5 的 parity/算术/多步翻译说明存在有限迁移；未见组合不等未见原语或开放任务。

### [Escaping Collapse: The Strength of Weak Data for Large Language Model Training](https://arxiv.org/html/2502.08924v1)

§§4–6/Algorithm 2：弱 labeler 对任意请求组保证非零平均好标签比例，独立评价器筛输出并重加权困难 prompts；定理另假设 learner 可拟合条件分布。§8/Tables 1–2 固定标签查询预算和训练设置，GSM8K 中无筛选迭代退化，但 MBPP test 上 focusing 不是赢家。不能说随意混少量差数据就免 collapse，也不把训练 pass@k 当测试 greedy。

### [Variational Rectified Flow Matching](https://arxiv.org/html/2502.09616v1)

§3/Algorithms 1–2：训练用 inference encoder 读取配对端点得到 z 后验，以 KL 约束向标准高斯；推理从 prior 只采一次 z，固定它走完整条件 ODE，不是在每一步重抽速度。§4/Tables 1–2 对 MNIST/CIFAR-10 的 Euler/Dopri5 与 ImageNet SiT-XL 作 FID/NFE 对照；不同 variant/步数有交叉，训练增加后验网络及梯度。未经同总开销比对，不把条件多路速度推广为所有 flow 的无条件收益。

### [Cost-Saving LLM Cascades with Early Abstention](https://arxiv.org/html/2502.09054v1)

§§2–4/Fig. 1、Tables 1–2：在相同答错/拒答/调用单价损失上，比只能末端拒答与小模型也能直接拒答；阈值用 joint confidence 拟合。拒答不贵且调用贵的网格才更合算，TriviaQA 的整体损失反侧仍在；错误率下降同时有更多请求失去答案。成本是模型/阈值设定下的离线代用，不是延迟、分布漂移或真实服务保障。

### [SelfElicit: Your Language Model Secretly Knows Where is the Relevant Evidence](https://arxiv.org/html/2502.08767v1)

§3 把第一响应 token 前向的深层注意力聚合到句子，再在原上下文做标记构成第二个输入；高亮不删原证据。§4/Table 1 比 6 模型、4 个上下文 QA 数据和 direct 及外部选择策略，RQ4/5 测层选择与阈值；需要读注意力和用新上下文重做生成。模型错误样本也会看向相同位置，故题答成功与可追溯证据需分别验收，不能当因果归因证明。

### [Spectral Journey: How Transformers Predict the Shortest Path](https://arxiv.org/html/2502.08794v1)

§§3–6：从随机初始化的两层 decoder、至多约 10 个点的简单连通无向图出发，读第一层边控制 token 的表示及第二层对邻边的注意，比较 line-graph 谱嵌入，得到事后提出的 greedy SLN 启发式。它把谱结构和模型行为相连，但表示相关不等证明模型逐步执行 SLN，近似路径也不等保证最短；不外推有向、带权或真实 Agent 规划。

### [Self-Consistency of the Internal Reward Models Improves Self-Rewarding Language Models](https://arxiv.org/html/2502.08922v1)

§3 用同底座的 prompted generative reward 与 DPO 隐式 reward 给候选对打分，有可信度门槛的一致性惩罚和 DCPO 只保同意的样本。§4/Tables 2–3、Fig. 2 和消融区分原始 win rate、length-controlled 评价及判分一致；额外四种 judge prompt 与长度正则都参与，不把共同盲点或选择人口不确定性说成外部独立对齐。

### [DiffoRA: Enabling Parameter-Efficient LLM Fine-Tuning via Differential Low-Rank Matrix Adaptation](https://arxiv.org/html/2502.08905v1)

§§3–4/Algorithm 1 用验证损失更新连续 DAM，并与更新低秩参数交替，最后逐层 top-K 二值化再训固定 rank。这不是自动调各层 rank。§5 的 benchmark 和消融为局部放置对照；§3 的宽单隐藏层分析不能直接证明 Transformer 的搜索最优，搜索过程中要付额外临时模块、训练/验证划分及调参成本。

## 5. 缺口与下一步

- 本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得对应原件或授权后才定点重开。
- 用户暂停：腾讯混元整源及不可独立切分相关材料、指定 OpenReview 单家族不访问；AI for Science 依 ROADMAP 暂缓。以上不支撑候选、Books 或覆盖断言，只有用户改变授权才定点重开。
- 隔离的机构目录缺口：Anthropic、FAIR 回放只恢复可见层，Google Research 单独的历史 publication 日期目录未恢复，智谱 Research、ERNIE 技术博客、MiniMax 技术目录未取得足以枚举本窗历史发布的原始切片。需官方带日期完整归档、同窗完整历史目录数据或能限定到相同日期/主题的官方发布日志；回到 §2 对应行，仅重开受影响来源。不用当前站点首屏、无命中搜索或晚近项目当作当日零命中。
- 版本/早稿线索：[筛选记录](../_sources/daily-20250215/DISCOVERY.md#早稿版本与排除) 保留未用于正面证据的项目。这些保留项不用于正面证据、Books 或无遗漏判断。仅在获得可证明具体早稿公开日、图修订改变主要结论或旧 source family 依赖确受影响的原件时定点重开。窗外 DeepGEMM 正式发布、OpenAI Model Spec、Kimi Latest/MoBA 等不移入本窗。

## 6. 复核

复核者：主会话（非本日报作者）；`feb15_author` 为 Ch24、Ch44、Ch55 非写入复核者

结论：通过

独立检查 14 个每日源及实际触发，核对 23 项 arXiv 均属 02-14 原榜，并核对当日 SGLang 正式标签、VideoWorld 作者制品版本与既有正式发布；逐项复核 25 个家族的准入、证据边界和处置。对关键修订、撤回、日期信号逐项定点，对局部评估、一般应用、综述按类抽检。理论明确区分 n-gram 的局部质量界和构造 HMM 的整串支持界；Ch24、Ch44、Ch55 已实际修订，由非写入者顺读实际前后内容。具体支持矩阵和工件可达性留日报，未签生产性能、故障零中断或复现。V3 机器校验不代替语义复核。
