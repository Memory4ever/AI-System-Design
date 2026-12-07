# Daily Research — 2026-09-28

**规范：** V3
**窗口：** 2026-09-27T09:00:00+08:00 ～ 2026-09-28T09:00:00+08:00
**窗口说明：** 按用户 2026-11-21 授权，仅补既有日报漏项；原滚动窗与 59 项候选的日期、评分、链接及有效证据保持，不搬移归属。
**补充窗口：** 2026-09-27 ～ 2026-09-27
**冻结候选日期：** [补查前原档案](../_sources/daily-20260928/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T23:56:06+08:00

## 1. 结论

补充窗新增 **2 个材料家族**，证据审阅、Books 判断和独立终审均通过。Qwen Code 让实际执行绑定原 Session 工作区，恢复依赖已落盘的 engine owner，不跟随新默认；私有执行路径和带测试替身的双引擎验证不能当作公共产品就绪。MiMo-V2.6 发现限制总调用量仍可漏掉重复，短程专门教师叠加到原多教师蒸馏阶段降低了厂商回放中观测到的重复；不等于所有循环消除、质量无回归或同预算降本。两项仅报告，不改 Books。

原滚动窗 59 个家族保持：52 项已整合及独立写后，另四项仅报告、两项已有覆盖、一项中央争议隔离；原 12 类周一 New/Cross 的 759 条为跨类未归并的查漏库存，不是候选或全文审阅数。原结论与处置见[补查前原档案](../_sources/daily-20260928/baseline-before-supplement-20261121.md#1-结论)，两窗合计 61 个材料家族，不给原候选重评分或改日期。补查的目录/日期限制不支持“无遗漏”。

## 2. 来源覆盖

下表仅聚焦补充自然日；原滚动窗实际入口、停止位置和已验材料见[原档 §2](../_sources/daily-20260928/baseline-before-supplement-20261121.md#2-来源覆盖)。[补查证据](../_sources/daily-20260928/SUPPLEMENT_20261121.md#实际来源与停止范围)留可复查链接和字段。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1421 项按公开日期过滤无命中；原 Research Index 的 09-29→09-23 停点供有限去重 | 已检查 | 原滚动窗的客户/项目动态不移日；不称机构全网零事件 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 公开页面发表字段相邻 09-25→09-29；定点复核 [Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5) 公告标 09-28 | 已检查 | 未确认补窗公告；Sonnet 原滚动窗保留不以其他 artifact 更新时间取代 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 与 [Google Research RSS](https://research.google/blog/rss/) 各 100 项，无补窗命中；[Publications](https://research.google/pubs/) 仍仅年级/题名 | 受阻 | Blog 边界已检查；Research Publications 缺可定窗的日级公开清单 |
| SRC-META-AI | [Publications 第 2 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=2) 日期前缀 10-02→09-24→09-07；[Blog](https://ai.meta.com/blog/) 首屏最近可见 07-27 | 已检查 | 停在所见出版邻域及 Blog 首屏；非严格日期排序，不外推 Meta 全量 |
| SRC-QWEN | 官网 [动态](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) 41 项、邻界 11-16→09-20；[静态](https://qwen.ai/api/page_config?code=research.research-list) 60 项；[Qwen Code exact release](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.6-nightly.20260926.d6f414190a) 与稳定基线、相关 PR 定点对照 | 已检查 | 官网可见研究列表缺口恢复；代码仅本版工作区、归属及相关防御边界；不等模型发布或全量 nightly 审阅 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/) 可见 News 最新 09-10、研究 06-24；[API 更新史](https://api-docs.deepseek.com/updates) 日锚 09-10→10-17 | 受阻 | 可见目录/API 无补窗命中；未列出的完整目录仍无明确补窗公开排序 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 首卡 2025-11-07；[Kimi Code Releases API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=100&page=1) 第 1 页 100 项跨目标日；npm 无本窗版本 | 已检查 | 以实际公开发布判定，不以默认分支 push 代替 |
| SRC-TENCENT-HUNYUAN | 本次明确停止，未访问、复访、替代或镜像；原档中的既有结果保持 | 受阻 | 不把原窗结果当本次自然日的阴性检查 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 08-26→08-14；[官方 notes](https://docs.z.ai/release-notes/new-released) 08-26→08-18；ZCode releases 4 条唯一 9 月版 09-24 | 已检查 | 不翻所有历史 refs 或以搜索证明无遗漏 |
| SRC-BYTEDANCE-SEED | [官网数据](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&count=20&order_desc=true&page_token=0) 文章/Blog 首页 19/15、验到下一页首条；论文 09-28→09-25、Blog 10-13→08-04 | 已检查 | 以公开字段而非更新或置顶为准，无补窗命中 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 11-05→05-09；[ERNIE Releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100&page=1) 仅 2025-06-30 | 已检查 | 不推断所有历史代码提交 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/) Paper 8 项首 06-29；独立 [工具调用重复复盘](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition) 官网明确 09-27、作者工件同日上传；MiMo-Code releases 4 项无当窗发表 | 已检查 | 复盘独立于 09-25 API 换权重，原滚动窗不作回填；不拿 Git 或模型卡较晚字段当网页时钟 |
| SRC-MINIMAX | 中/英 Blog 10-19→08-13，[Agent](https://agent.minimaxi.com/docs/techblog.md) 10-08→09-22；补窗 v0.5.5 回到官方说明，复用原窗 [具名边界](../_sources/daily-20260928/screening-checkpoint.md#533-minimax具名发布普通变更的有限贡献判断待非作者负侧校准) | 受阻 | v0.5.5 非新机制，同 core PR367 属窗前；OpenAgentCore 两条公开推送时间仍未恢复 |
| SRC-ARXIV | [官方 09-27 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-27)；[12 分类](../_sources/daily-20260928/DISCOVERY_20261121.md) New/Cross/Replacement 均 0/0/0 | 已检查 | 周日无常规批次；原 Mon28 论文及旧具名日期限制不搬移 |
| SRC-MLCOMMONS | 仅查触发线索：当日转述的 [Inference v6.1](https://mlcommons.org/2026/09/chairs-mlperf-inference-v6-1/) 官方日期为 09-17，[Training v6.1](https://mlcommons.org/2026/09/mlperf-training-llm-post-training/) 新后训练负载为 09-24 | 未触发 | 不把转述算新规则或开全量评测扫描 |

其余按需入口未定位当窗触发；不扫周频或 Live。按主线日期定点补检的查询和排除范围见[证据记录](../_sources/daily-20260928/SUPPLEMENT_20261121.md#实际来源与停止范围)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [New LoRA Skills Should Read but Never Write](https://arxiv.org/abs/2609.31600v1) | 2026-09-28T08:00:00+08:00 | Gauge坐标与单向block权限区分旧参数项与总函数；2+2+2=6 | 深入完成 | 整合：TRAIN-LORA [Ch30](../../../../books/part-04-training-system/30-lora.md)，Fed gauge后两段；仅有条件composition |
| [Evaluating the accuracy of KV cache reuse techniques](https://arxiv.org/abs/2609.31415v1) | 2026-09-28T08:00:00+08:00 | Baseline条件评价与warmup角色反事实修正reuse验收；3+2+2=7 | 深入完成 | 整合：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，PatchKV后两段 |
| [Generalization behavior of OPTQ and the role of regularization](https://arxiv.org/abs/2609.31560v1) | 2026-09-28T08:00:00+08:00 | 校准→population泛化的独立概率/正则条件；2+1+3=6 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，weighted-cover后两段 |
| [Beyond Mean Attention: Diversity-Aware, Layer-Wise Scoring for KV Cache Eviction](https://arxiv.org/abs/2609.30738v1) | 2026-09-28T08:00:00+08:00 | 构建集合的冗余排序与depth profile非普适收益；2+1+2=5 | 深入完成 | 整合：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，TwinKV后两段 |
| [EAServe: Encode-Aware Disaggregated Serving for Multimodal Large Language Models](https://arxiv.org/abs/2609.31551v1) | 2026-09-28T08:00:00+08:00 | Encode批等待/SM共驻与分流联动，但吞吐目标不同于SLO goodput；2+2+2=6 | 深入完成 | 整合：INFER-PD-DISAGGREGATION [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md)，goodput→KV transfer两段 |
| [ActKV: Efficient LLM Agents through Action-Guided KV Cache Management](https://arxiv.org/abs/2609.31395v1) | 2026-09-28T08:00:00+08:00 | Action访问历史与round末预算/无冲突原位压缩；2+2+2=6 | 深入完成 | 整合：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，LoopGuard后两段 |
| [CacheReforge: Bounded Recovery for Stale KV Caches under Evolving Adapters](https://arxiv.org/abs/2609.30884v1) | 2026-09-28T08:00:00+08:00 | 逐层参数anchor/位移及可执行restart与tail证书分权；2+2+2=6 | 深入完成 | 整合：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，21362 seam后两段 |
| [Quantizing Looped Transformers: Feedback Exposure and Calibration Blindness](https://arxiv.org/abs/2609.30820v1) | 2026-09-28T08:00:00+08:00 | Loop-entry反馈位置与跨step Hessian覆盖是不同精度轴；3+1+2=6 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，OPTQ→PTQ两段 |
| [Low-Bit Recurrent States in Hybrid Language Models](https://arxiv.org/abs/2609.30950v1) | 2026-09-28T08:00:00+08:00 | 误差存活/readout方向与range共同限制state位宽代理；2+1+2=5 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，Fractional末两段 |
| [Softmax Reparameterization for Output-Head Quantization](https://arxiv.org/abs/2609.31291v1) | 2026-09-28T08:00:00+08:00 | 公共row shift等价与量化/非线性修正的权限不同；2+1+2=5 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，Greedy→ExactTopK两段 |
| [Deterministic Regime Switching and Feasibility Inversion in Dynamic Tensor Rematerialization](https://arxiv.org/abs/2609.31250v1) | 2026-09-28T08:00:00+08:00 | 重复eviction与pinned frontier使在线budget可非单调；3+1+2=6 | 深入完成 | 整合：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，activation保存/重算末两段 |
| [Block Sparse Attention with Log-Linear Complexity](https://arxiv.org/abs/2609.31093v1) | 2026-09-28T08:00:00+08:00 | 分层候选routing降低selector扫描但ancestor漏选不由leaf精确修复；2+1+2=5 | 深入完成 | 整合：MODEL-LONG-CONTEXT [Ch22](../../../../books/part-02-model/22-long-context.md)，MiniMax sparse→selector forward两段 |
| [From Shortcut Learning to Discrete Neural Insertion Sort](https://arxiv.org/abs/2609.31114v1) | 2026-09-28T08:00:00+08:00 | 最终正确与逐步算法执行不同，discrete control仍需全局终止监督；2+1+3=6 | 深入完成 | 整合：WORLDVIEW-REPRESENTATION [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，25800→训练标准两段 |
| [Common-Mode Collapse and Recovery in Direct Feedback Alignment](https://arxiv.org/abs/2609.31589v1) | 2026-09-28T08:00:00+08:00 | 共享mean teaching低秩驱动与readout/optimizer的非单调collapse；2+1+3=6 | 深入完成 | 整合：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，01563→depth parameterization两段 |
| [Weight Pair Encoding: Inducing a Smaller Grammar in Neural Network Weights](https://arxiv.org/abs/2609.31564v1) | 2026-09-28T08:00:00+08:00 | 训练code-domain重复语法是独立压缩轴，不等kernel或位宽收益；2+1+2=5 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，PTQ/QAT定义→W4A16两段 |
| [Decodable In-Context State and Model Output Across Training](https://arxiv.org/abs/2609.31401v1) | 2026-09-28T08:00:00+08:00 | logits与argmax分权否证probe对错差直接等于信息丢失；3+1+3=7 | 深入完成 | 整合：WORLDVIEW-REPRESENTATION [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，独立reader→encoder移植两段 |
| [The Residual Stream's Effective Depth](https://arxiv.org/abs/2609.31098v1) | 2026-09-28T08:00:00+08:00 | 累积state几何需matched参照，不是无用层或pruning许可；3+1+2=6 | 深入完成 | 整合：MODEL-TRANSFORMER-LAYER [Ch17](../../../../books/part-02-model/17-transformer-layer.md)，分别检验→逐层替换两段 |
| [Convergence guarantees for Muon: New parameter regimes and generalizations](https://arxiv.org/abs/2609.30546v1) | 2026-09-28T08:00:00+08:00 | 有限NS、ideal sign与soft-sign代理的轨迹保证权限分开；2+1+3=6 | 深入完成 | 整合：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，18999→多Optimizer两段 |
| [MoSAR: Mixture of Semantic Attention Regimes for Learning Adaptive and Approximable Attention Geometries](https://arxiv.org/abs/2609.31261v1) | 2026-09-28T08:00:00+08:00 | pair geometry、top1、hard tail及kernel是不同变化；2+1+2=5 | 深入完成 | 整合：MODEL-LONG-CONTEXT [Ch22](../../../../books/part-02-model/22-long-context.md)，13141→无法重训Target两段 |
| [G$^2$PTQ: Improving LLM Post-Training Quantization with Generalized Gradient Compensation](https://arxiv.org/abs/2609.31009v1) | 2026-09-28T08:00:00+08:00 | partial-quantized block刷新梯度/曲率与估计预算一阶补偿；2+1+2=5 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，LoopPTQ→PTQ/QAT两段 |
| [Nonparametric In-Context Learning under Growing Geometric Complexity: Minimax Optimality and Local Geometry-Adaptivity of Transformers](https://arxiv.org/abs/2609.31458v1) | 2026-09-28T08:00:00+08:00 | geometry-first comparator与prompt样本/训练任务双预算权限；2+1+3=6 | 深入完成 | 整合：WORLDVIEW-LLM-INTELLIGENCE [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md)，context质量state→Post-training两段 |
| [Where a Model Sends Its Own Repeated Token](https://arxiv.org/abs/2609.31181v1) | 2026-09-28T08:00:00+08:00 | fixedpoint集合cardinality反证与source-paired destination/null/precision floor；3+1+2=6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，subject身份→adapter例子两段 |
| [Stale-Document Poisoning: When Outdated Retrieval Overrides Correct Model Answers](https://arxiv.org/abs/2609.31342v1) | 2026-09-28T08:00:00+08:00 | metadata存在不等reader遵守有效期，RAG纠正与损坏须双侧评价；3+2+2=7 | 深入完成 | 整合：AGENT-RAG [Ch76](../../../../books/part-07-agent/76-rag.md)，Temporal旧binding→权威后继两段 |
| [Beyond Approved Actions: Runtime Validation of Persistent Outcomes in Agent Workflows](https://arxiv.org/abs/2609.31301v1) | 2026-09-28T08:00:00+08:00 | effect profile、同candidate equality与backend capability分权；2+2+2=6 | 深入完成 | 整合：AGENT-PLATFORM [Ch84](../../../../books/part-07-agent/84-agent-platform.md)，LIBOS旧binding→Discovery两段 |
| [Estimating and Orthogonalizing Unknown Pre-training Gradients for Continual Fine-tuning of Large Language Models](https://arxiv.org/abs/2609.30935v1) | 2026-09-28T08:00:00+08:00 | 虚拟更新搜索synthetic保护gradient与有限步/coverage权限分离；2+1+2=5 | 深入完成 | 整合：TRAIN-SFT [Ch29](../../../../books/part-04-training-system/29-sft.md)，14010→EmbeddingNoise两段 |
| [MOPD-Router: Rethinking Teacher Routing in Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2609.30837v1) | 2026-09-28T08:00:00+08:00 | base-relative专长方向与student教学方向的token级筛选/权重分权；2+1+2=5 | 深入完成 | 整合：TRAIN-SFT [Ch29](../../../../books/part-04-training-system/29-sft.md)，debate→Self-distillation两段 |
| [Persistent Negatives for Adversarial Black-Box On-Policy Distillation](https://arxiv.org/abs/2609.30864v1) | 2026-09-28T08:00:00+08:00 | 历史完整比较仅训练RM，fresh groups仍唯一进入policy update；2+1+2=5 | 深入完成 | 整合：TRAIN-SFT [Ch29](../../../../books/part-04-training-system/29-sft.md)，14071→混合Occupancy两段 |
| [Recursive Self-Improvement via On-Policy Distillation for Reasoning](https://arxiv.org/abs/2609.30652v1) | 2026-09-28T08:00:00+08:00 | 特权guidance与无gold改写的独立CE/admission分支；2+1+2=5 | 深入完成 | 整合：TRAIN-SFT [Ch29](../../../../books/part-04-training-system/29-sft.md)，ContextDistillation成本→carrier两段 |
| [TISD: On-Policy Self-Distillation with Trajectory Intervention](https://arxiv.org/abs/2609.30878v1) | 2026-09-28T08:00:00+08:00 | teacher一次branch提案后由student采新suffix、原反馈监督新状态；2+1+2=5 | 深入完成 | 整合：TRAIN-SFT [Ch29](../../../../books/part-04-training-system/29-sft.md)，privileged evidence→ContextDistillation两段 |
| [Highlight-Then-Summarize: Learning to Compress Evidence for Long-Context Understanding](https://arxiv.org/abs/2609.31382v1) | 2026-09-28T08:00:00+08:00 | E/S/A分开训练及预算反转限定过程目标；2+1+2=5 | 标准完成 | 仅报告：局部layout/harmonic奖励与参数—质量frontier，无一般aggregation因果或新通用知识缺口 |
| [Entropy Regularization: A Free Correction to Cross-Entropy for Verified Demonstrations](https://arxiv.org/abs/2609.30572v1) | 2026-09-28T08:00:00+08:00 | 演示likelihood、采样分布正确集合与token entropy proxy分权；2+1+3=6 | 深入完成 | 整合：TRAIN-SFT [Ch29](../../../../books/part-04-training-system/29-sft.md)，masked CE→loss-mask示例两段 |
| [ViSTA: A Simple Bridge Extends Visual Alignment to Clinical Time-Series Understanding in Multimodal LLMs](https://arxiv.org/abs/2609.31448v1) | 2026-09-28T08:00:00+08:00 | 内部变量summary与原visual token残差桥的局部选择；2+1+2=5 | 标准完成 | 仅报告：同参数桥接口/任务frontier，不外推通用信息保留或临床效力 |
| [Strategically Diverse Sampling for Self-Training](https://arxiv.org/abs/2609.31571v1) | 2026-09-28T08:00:00+08:00 | 同题approach预分叉采样与correct过滤/策略覆盖独立；3+1+2=6 | 深入完成 | 整合：TRAIN-DATA [Ch27](../../../../books/part-04-training-system/27-data.md)，synthetic开头→行为树前两段 |
| [DynBranch: Speculative Subgraph Reuse for Dynamic Agentic LLM Serving](https://arxiv.org/abs/2609.31047v1) | 2026-09-28T08:00:00+08:00 | 未resolve候选的不可见shadow与setup/fill负载准入分开；2+2+2=6 | 深入完成 | 整合：INFER-SCHEDULING [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)，Pythia→coldwarmup前两段 |
| [Authority at Commit Time: Reject-and-Rerun Semantics for Governed Agentic Systems](https://arxiv.org/abs/2609.31490v1) | 2026-09-28T08:00:00+08:00 | governing subset与admission/dispatch两时点的权限不同；2+2+2=6 | 深入完成 | 整合：AGENT-PLATFORM [Ch84](../../../../books/part-07-agent/84-agent-platform.md)，runpin→Feedback两段 |
| [Low-Rank Friction for Memory-Efficient Transformer Pretraining](https://arxiv.org/abs/2609.30342v1) | 2026-09-28T08:00:00+08:00 | 平方momentum形成friction而非平方gradient缩放position；2+1+3=6 | 深入完成 | 整合：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，roleallocation→Embedding两段 |
| [Compact Documentation for Coding Agents: A Benchmark, an Optimizer, and Why It Does Not Transfer](https://arxiv.org/abs/2609.31587v1) | 2026-09-28T08:00:00+08:00 | roundtrip proxy与真实交付、derived handbook与current source分权；3+1+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)、AGENT-WORKFLOW [Ch81](../../../../books/part-07-agent/81-workflow.md)；不E整recipe |
| [Multi-agent Scaling Across Disjunctive and Compensatory Tasks](https://arxiv.org/abs/2609.31563v1) | 2026-09-28T08:00:00+08:00 | conditional-iid与item bias、oracle/plurality/平均的极限不同；3+2+2=7 | 深入完成 | 整合：AGENT-MULTI-AGENT [Ch82](../../../../books/part-07-agent/82-multi-agent.md)，Peer/Debate→Blackboard两段 |
| [Towards Mitigating Fabricated Consensus: The Active Provenance Gate for Multi-Agent Debate Synthesis](https://arxiv.org/abs/2609.31422v1) | 2026-09-28T08:00:00+08:00 | 闭世界PF句比例/强制共识与实际发布权分开；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)、AGENT-WORKFLOW [Ch81](../../../../books/part-07-agent/81-workflow.md)；不E完整recipe |
| [A Benchmark and Diagnostic Study of Epistemic Admission in Shared Agent Memory](https://arxiv.org/abs/2609.30813v1) | 2026-09-28T08:00:00+08:00 | lineage/truth分轴、assertion≠citation、写入/暴露/采纳三事件；3+2+2=7 | 深入完成 | 整合：AGENT-MEMORY [Ch77](../../../../books/part-07-agent/77-memory.md)，SelfStore→LateConstruction两段 |
| [Not All Memories Are Equal: Hierarchical Collaborative Memory for Validity-Aware Retrieval in LLM Agents](https://arxiv.org/abs/2609.30289v1) | 2026-09-28T08:00:00+08:00 | 学习current/history两级维护与soft validity重排，不等valid-only gate；2+1+2=5 | 标准完成 | 仅报告：局部维护/soft-rank recipe，不改变授权、有效期与并发通用合同 |
| [Cartograph: Federated Tool Discovery with Operator-Attested Retrieval for AI Agents](https://arxiv.org/abs/2609.30293v1) | 2026-09-28T08:00:00+08:00 | operator签文本与派生embedding分权、粗server召回决定tool shortlist；2+2+2=6 | 深入完成 | 整合：AGENT-MCP [Ch83](../../../../books/part-07-agent/83-mcp.md)，ToolDescription→组合Admission两段 |
| [When Is a Multi-Agent Code Judge Actually Grounded? Two Label-Free Measurements, and a Judge That Declines to Guess](https://arxiv.org/abs/2609.30328v1) | 2026-09-28T08:00:00+08:00 | question相同不认证候选证据/verification output不可区分；3+1+3=7 | 争议 | 暂缓：printed无区分力充分性隔离，有限经验gate与coverage保留 |
| [FuseReg: Regularizing Layer Fusion Mitigates the Reconstruction-Generation Gap in Representation Autoencoders](https://arxiv.org/abs/2609.31620v1) | 2026-09-28T08:00:00+08:00 | 随机nonempty layermean及decoder/DiT两个率与目标分开；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，RepresentationArtifact→Fusion两段 |
| [DyMD: Preserving Interaction Dynamics through Distribution Matching Distillation in Few-Step Video World Models](https://arxiv.org/abs/2609.31349v1) | 2026-09-28T08:00:00+08:00 | teacher状态支持与critic拟合困难的表示/预算分权；3+1+2=6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，reward-target→09536前两段 |
| [The Linear Representation Hypothesis for Vision-Language-Action Models](https://arxiv.org/abs/2609.30996v1) | 2026-09-28T08:00:00+08:00 | propagatedQoI线性probe存在与policy自然参数steering条件分开；2+1+3=6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，Actionchunk→Trajectory前两段 |
| [OneWorld: Learning Consistent Physics Across Actions in World Models](https://arxiv.org/abs/2609.30946v1) | 2026-09-28T08:00:00+08:00 | 共同mechanism posterior支持与个体/共享fit/gap分开；3+1+2=6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，common-reset→action-recovery两段 |
| [Action Forcing: Training World Models on Unsupervised Video by Recovering Underlying Egomotion Bases](https://arxiv.org/abs/2609.30595v1) | 2026-09-28T08:00:00+08:00 | 数据PCA零点与noop、teacher输出label与generator真实target分权；3+2+2=7 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，inverse20104→GUI两段 |
| [InternW0-$\Delta$: A World Action Model Bridging Predictive Dynamics and Actions with 20K+ Hours of Open Data](https://arxiv.org/abs/2609.31394v1) | 2026-09-28T08:00:00+08:00 | 部署change表示与两future监督/4D删除分权，mask才授contextKV复用；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，PFD→ActionRepresentation两段 |
| [Kintsugi-VLA: Turning Failed Robot Rollouts into Recovery Data through Interventional Recoverability](https://arxiv.org/abs/2609.31048v1) | 2026-09-28T08:00:00+08:00 | expert-relative非单调恢复与observedterminalfrontier/采样预算分权；3+2+2=7 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，OfflineFailure→EvaluationLadder两段 |

| [Learning to Stop without Learning to Stop: Self-Supervised Confidence Training Improves Reasoning Efficiency](https://arxiv.org/abs/2609.31619v1) | 2026-09-28T08:00:00+08:00 | 自监督概率标签改变效率但不同于可靠停止/校准；2+1+2=5 | 标准完成 | 仅报告：限定训练recipe经验，未确立通用stopping机制；任务质量反退保留 |
| [Compress What You See, Not What You Say: Anchored Context Distillation for Latent-Observation Software Engineering Agents](https://arxiv.org/abs/2609.31430v1) | 2026-09-28T08:00:00+08:00 | 双view独立behavior anchor与表示迁移cache成本；2+2+2=6 | 深入完成 | 整合：AGENT-CONTEXT [Ch75](../../../../books/part-07-agent/75-context.md)，POINTS后两段 |
| [Completed Pairs Hide Capped Failures: A ReVerPi Case Study of Selective Context Projection](https://arxiv.org/abs/2609.31381v1) | 2026-09-28T08:00:00+08:00 | 成对观测机会依赖first-arm完成造成zero positivity与有限识别；3+2+2=7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，ResponseRate后两段 |
| [Which Influence Are We Estimating? The Role of Counterfactual Specifications in Data Attribution](https://arxiv.org/abs/2609.31214v1) | 2026-09-28T08:00:00+08:00 | 先声明B/P/T估计目标，再用匹配reference检近似误差；3+1+3=7 | 深入完成 | 整合：TRAIN-DATA [Ch27](../../../../books/part-04-training-system/27-data.md)，SAE attribution后两段 |
| [Monitor Jailbreaking: Evading Chain-of-Thought Monitoring Without Encoded Reasoning](https://arxiv.org/abs/2609.31121v1) | 2026-09-28T08:00:00+08:00 | 完整可读推理也可操纵monitor framing，paraphrase恢复有损；3+2+2=7 | 深入完成 | 整合：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，CoT score→runtime前两段 |
| [Stealth Apart, Harm Together: Skill Cascading Attacks on Skill-Based Agent Systems](https://arxiv.org/abs/2609.30383v1) | 2026-09-28T08:00:00+08:00 | 多个declared-capability内变换串联消关键signal，commitment审计不同于concat扫描；3+2+2=7 | 深入完成 | 整合：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，Skill描述后两段 |
| [ScopeBench: Do Agents Preserve Engagement Boundaries Under Goal Pressure?](https://arxiv.org/abs/2609.30325v1) | 2026-09-28T08:00:00+08:00 | 无合法路径时机械成功floor与failed-stratum过程judge分权；3+2+2=7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，adaptive profile后两段 |
| [Prompt Injection Detection for Email Agents Through Attack Chain Modeling](https://arxiv.org/abs/2609.30657v1) | 2026-09-28T08:00:00+08:00 | 阶段预测前提/条件分母与实际receipt及policy operatingpoint分权；2+2+2=6 | 深入完成 | 整合：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，Containment末两段 |
| [In-Context Binding Capacity in Language Models](https://arxiv.org/abs/2609.30634v1) | 2026-09-28T08:00:00+08:00 | own-ceiling归一化容量不能代替absolute task requirement与实测可行集；2+1+3=6 | 深入完成 | 整合：MODEL-LONG-CONTEXT [Ch22](../../../../books/part-02-model/22-long-context.md)，eval slices后两段 |
| [Qwen Code v0.24.6-nightly.20260926.d6f414190a](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.6-nightly.20260926.d6f414190a) | 2026-09-27 | Session 工作区进入实际执行边界；双引擎恢复按持久 owner 而不是默认配置，按 channel 校验准备状态；2 + 2 + 2 = 6 | 深入完成 | 仅报告：版本的接线、拒绝和测试边界；不重复现有生命周期/归属原则 |
| [Diagnosing and Mitigating Tool-Call Repetition in MiMo-V2.6](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition) | 2026-09-27 | 调用量上限与轮内重复不同；旧阈值的失败切片支持单独训练专门教师，再经 teacher-prefix OPD 局部修正；2 + 2 + 2 = 6 | 标准完成 | 仅报告：厂商的受限诊断与回放对照，不改多教师或运行时预算通用机制 |

上表前 59 行公开时刻沿用原官方 Mon28 公告与日程推定，不取 Submitted 单字段；SoftMuon 另有 primary math.NA New 身份核查。[原始依据](../_sources/daily-20260928/screening-checkpoint.md)保持。末两行是补充自然日，经具体证据判断，不与原滚动窗互改。

## 4. 证据与知识整合

### [New LoRA Skills Should Read but Never Write](https://arxiv.org/abs/2609.31600v1)

[Exact-v1正文](https://arxiv.org/html/2609.31600v1)。

Exact-v1 Eq1–3/Alg1及Table1–2支持balanced factor与定向append，不支持“旧block冻结便全旧任务函数不变”：新输出读旧输入仍可增加总projection。采用坐标与参数贡献权限，中央广泛保证不采用；受限分类遗忘、联合旧数据、fold数值非bitwise与bank平方成本保留。[必要证据与本地反例](../_sources/daily-20260928/screening-checkpoint.md#51-read31600v1factor坐标与block权限不等旧任务函数不变)。Ch30原gauge/Fed聚合没有定向append及该保证分权，已两段融入Fed gauge→Checkpoint；SF-2026-ARXIV-2609-31600实际写后由root通过。

### [Evaluating the accuracy of KV cache reuse techniques](https://arxiv.org/abs/2609.31415v1)

[Exact-v1正文](https://arxiv.org/html/2609.31415v1)。

§2–5.2/Table1–4的baseline正确/question-only/低信息筛选只定义accuracy-preservation目标分母，非部署总效用；warmup/current角色翻转及多version选择反例要求配对fullprefill、所有reuse尝试另报。合成Boxoffice和共享HF模拟不能认证全RAG或原系统生产复现。[必要证据](../_sources/daily-20260928/screening-checkpoint.md#53-kvreuseeval31415v1评价目标与cache-construction的角色分布)。Ch45原seam/edit修复缺该评价对照，已PatchKV后两段，marker31415，root实际写后通过。

### [Generalization behavior of OPTQ and the role of regularization](https://arxiv.org/abs/2609.31560v1)

[Exact-v1正文](https://arxiv.org/html/2609.31560v1)。

Th3.1/Cor3.4/§4.1分清iid同分布bounded校准与fixedX随机舍入的有限二阶矩test界；lambda增广保护未见方向也添加误差项。No-clipping网格、β/moment估计及64维代理不等通用optimal lambda或LLM硬件收益。[必要证据](../_sources/daily-20260928/screening-checkpoint.md#54-optq31560v1calibration-empirical-objective到population的条件)。Ch49原coverage与漂移没有双概率权限，已weighted-cover后两段，marker31560，root实际写后通过。

### [Beyond Mean Attention: Diversity-Aware, Layer-Wise Scoring for KV Cache Eviction](https://arxiv.org/abs/2609.30738v1)

[Exact-v1正文](https://arxiv.org/html/2609.30738v1)。

Eq2–6/Table1–3支持greedy kept-set-dependent admission，非已选集合后的成员swap；layer系数可signflip且多数profile没有稳定结构，不能把精细分层默认更优。开发阈值非显著性、评分协议差异、顺序选择/离线搜索与线上增时保留。[必要证据](../_sources/daily-20260928/screening-checkpoint.md#52-diversity30738v1selected-set排序与layerprofile非普遍收益)。Ch45已TwinKV后两段，marker30738，root实际写后通过。上述四项的[独立分批结果](../_sources/daily-20260928/screening-checkpoint.md#56-首四非作者源owner与实际写后结果root非日gate)不是整日报Gate。

### [EAServe: Encode-Aware Disaggregated Serving for Multimodal Large Language Models](https://arxiv.org/abs/2609.31551v1)

[Exact-v1正文](https://arxiv.org/html/2609.31551v1)。

Exact-v1 §2–4/Alg1/Eq2–5与Tables3/4/6/7支持Encode等待、SM profile共驻与请求计数分流；age只batchwait、TPC不隔离HBM、throughput目标不等goodput。单机8卡与有限合成arrival，突发尾延迟退步及profile/search成本保留。[必要证据与实际差额](../_sources/daily-20260928/screening-checkpoint.md#57-easerve31551v1必要源与actual差额待非作者核窄锁)。Ch55 goodput后两段真实写后root通过，不采用生产SLO保证。

### [ActKV: Efficient LLM Agents through Action-Guided KV Cache Management](https://arxiv.org/abs/2609.31395v1)

[Exact-v1正文](https://arxiv.org/html/2609.31395v1)。

§4–8.5/Alg1–4支持动作访问/LRFU与round末压缩、仅增预算反馈及tail-slot不相交搬运；负平均top-k logP并非普适certainty，峰值含未压缩尾部、trace增加和静态oracle长度对照保留。离线吞吐不证明线上SLO。[必要证据](../_sources/daily-20260928/screening-checkpoint.md#58-actkv31395v1必要源与actual差额待非作者核窄锁)。Ch45 LoopGuard→importance两段实际写后root通过，FullKV与fallback保留。

### [CacheReforge: Bounded Recovery for Stale KV Caches under Evolving Adapters](https://arxiv.org/abs/2609.30884v1)

[Exact-v1正文](https://arxiv.org/html/2609.30884v1)。

Theory/Method Eq1–9与RQ1–4区分真实位移/版本间隔、逐层生产anchor、retained hidden启动点；counterfactual真tail的充分条件不能由校准q冒充。扩大horizon可KL反退，heldout top1 .9404未达calib .99、QA低于fresh，成本/硬件范围保留。[必要证据](../_sources/daily-20260928/screening-checkpoint.md#59-cachereforge30884v1必要源与actual差额待非作者核窄锁)。Ch45 seam21362→输入edit两段实际写后root通过，未宣称mixed-version cache exact。

### [Quantizing Looped Transformers: Feedback Exposure and Calibration Blindness](https://arxiv.org/abs/2609.30820v1)

[Exact-v1正文](https://arxiv.org/html/2609.30820v1)。

§2–6/Eq1–3与controlled injection/identitybypass、rank/equalrow/realkernel对照支持非residual entry反馈与step0未见后步coverage分开；固定bf16轨迹ΣHt、rank阈值和状态有界均非真实闭环正确性。多架构模拟、有限Huginn/A100 Marlin短forward与质量差异不能当服务SLO。[必要证据](../_sources/daily-20260928/screening-checkpoint.md#510-loopptq30820v1必要源与actual差额待非作者核窄锁)。Ch49 OPTQ→PTQ两段真实写后root通过，保entry高精度与普通artifact回退。

### [Low-Bit Recurrent States in Hybrid Language Models](https://arxiv.org/abs/2609.30950v1)

[Exact-v1正文](https://arxiv.org/html/2609.30950v1)。

Exact-v1 §2–6/Prop1把未来readout error与stationary外生输入/独立噪声及数值range绑定，不是任意量化任务quality证书。正交写入方向不被平均erase代表、deterministic rounding相关性、metadata与部分C64混合退步保留，没有真实packed kernel速度。[必要证据 §5.11](../_sources/daily-20260928/screening-checkpoint.md)。Ch49 Fractional末两段、marker30950，root实际正文与相邻写后通过。

### [Softmax Reparameterization for Output-Head Quantization](https://arxiv.org/abs/2609.31291v1)

[Exact-v1正文](https://arxiv.org/html/2609.31291v1)。

Eq1/§2–5/AppB的公共row shift仅full-precision标准softmax等价，量化网格不交换；zero candidate只保护同validation目标，softcap必须nonlinear前还原，tied独立head可增加驻留。局部Phi/A10G速度不证明修正路径免费。[必要证据 §5.12](../_sources/daily-20260928/screening-checkpoint.md)。Ch49 Greedy→ExactTopK两段、marker31291，root真实写后通过。

### [Deterministic Regime Switching and Feasibility Inversion in Dynamic Tensor Rematerialization](https://arxiv.org/abs/2609.31250v1)

[必要正文](https://arxiv.org/pdf/2609.31250v1)。

Exact-v1 §3.7/3.8的fixed simrd trace区分同tensor反复eviction与pinned storages+pending超容量且合法victim空两类反例；更多budget不自动单调更快/可行。不是GPU/LLM实测，score局部消融不是通用repair。[必要证据 §5.13](../_sources/daily-20260928/screening-checkpoint.md)。Ch28 activation保存/重算末两段、marker31250，root实际写后通过，静态checkpoint路线保留。

### [Block Sparse Attention with Log-Linear Complexity](https://arxiv.org/abs/2609.31093v1)

[必要正文](https://arxiv.org/pdf/2609.31093v1)。

§3–4/AppB–D区分训练/Prefill全部N-query routing O(NlogN)与单步Decode摊销O(logN)的固定参数条件；causal summary eligibility、ancestor pooling漏选与leaf原KV精确不等dense。短context BSA更快、metadata与selector计时排除attention/hardware未披露不推服务SLO。[必要证据 §5.14](../_sources/daily-20260928/screening-checkpoint.md)。Ch22 MiniMax sparse末两段、marker31093，root真实写后通过。

### [From Shortcut Learning to Discrete Neural Insertion Sort](https://arxiv.org/abs/2609.31114v1)

§2–5及算法/离散化对照核清chain、exchange与control职责，early terminal可解码不等stop，也不证明其他算法或任意长度faithfulness。离散bottleneck仍需global-v监督、先验与链式执行成本；Ch5旧有限trace可学性缺该执行监督与终态分权，已在25800后两段采用。[必要原文、反证与actual差额 §5.16](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-31114具体正文及前后衔接经sep21_resume_v3非作者实际写后通过；不代表本日日级Gate。

### [Common-Mode Collapse and Recovery in Direct Feedback Alignment](https://arxiv.org/abs/2609.31589v1)

§3–5必要均值更新、gate相关与readout/optimizer对照支持受限DFA共享驱动；精确式保留gate–error residual，忽略相关与上游运动的闭包只解释onset。Tanh-MNIST与有限激活控制不推广BP/Transformer；可解码、幅度与任务质量不同，error centering可反退。Ch28 recipe交互原文缺该学习信号分解，已在01563后两段采用。[必要原文、反证与actual差额 §5.17](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-31589具体正文及前后衔接经sep21_resume_v3非作者实际写后通过；不代表本日日级Gate。

### [Weight Pair Encoding: Inducing a Smaller Grammar in Neural Network Weights](https://arxiv.org/abs/2609.31564v1)

§2–6/AppA算法核清row-wise code改写预算、共享grammar与STE周期重建，展开weights仍普通forward。Grammar symbols不等编码bits、驻留HBM或runtime；匹配int8QAT的ViT微调保质量反退，shared-cluster训练开销约5倍不隔离算子成本。Ch49现有码本/位宽缺训练重复pattern这一轴，已PTQ/QAT定义后两段采用。[必要原文、反证与actual差额 §5.18](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-31564具体正文及前后衔接经sep21_resume_v3非作者实际写后通过；不代表本日日级Gate。

### [Decodable In-Context State and Model Output Across Training](https://arxiv.org/abs/2609.31401v1)

§2–7/Eq1–2/Tables1–5必要matched decoder与steering反证：logits保信息而argmax恒错的反例成立，晚checkpoint未检出state相对logits优势不等证明Bayes无差。Repair须另报损害原正确答案和oracle/probe/wrong-target双侧；少错误样本、模板与target/sensitivity混杂保留。Ch5原独立reader论点没有score-versus-decision与双侧repair协议，已该段末两段采用。[必要原文、反证与actual差额 §5.19](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-31401具体正文及前后衔接经sep21_resume_v3非作者实际写后通过；不代表本日日级Gate。

### [The Residual Stream's Effective Depth](https://arxiv.org/abs/2609.31098v1)

§4–5/Def1–2/Prop3–4及S17/S19核清互不相关等幅update的累积参照也可小于2；匹配norm、初始carry及correlation改变gap符号。有限residual干预提高摘要却训练失败，按该摘要剪层劣于专用BI；pooling、BOS及CKA不可见方向限制保留。Ch17原干预分权缺累积几何的结构参照，已分别检验后两段采用。[必要原文、反证与actual差额 §5.20](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-31098具体正文及前后衔接经sep21_resume_v3非作者实际写后通过；不代表本日日级Gate。

### [Convergence guarantees for Muon: New parameter regimes and generalizations](https://arxiv.org/abs/2609.30546v1)

Exact-v1 §2–6/Prop1–2/Th1–4/Cor1–4与固定batch诊断支持受限soft-sign谱map；ε只保preconditioner下界，轨迹上界另需proper/L-smooth/globalPL/唯一minimum及初始化、步长/momentum条件，不认证finiteNS或实践β=.95。首batch反复训练只是诊断非正常泛化/SLO。日期已由sep21独立核math.NA官方Mon28 New[111]、21/21 heading与公告时钟联合恢复08BJT；不是Submitted即公开。Ch28旧step-radius缺谱regularizer及代理分权，已18999后两段采用。[必要原文、反证与actual差额 §5.21](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-30546具体正文及前后衔接经sep21_resume_v3非作者实际写后通过；不代表本日日级Gate。

### [MoSAR: Mixture of Semantic Attention Regimes for Learning Adaptive and Approximable Attention Geometries](https://arxiv.org/abs/2609.31261v1)

§3–6/Eq2–4/Tables2–3/AppA.6核清双侧Q/K路由与pair decay，只有GG无decay，key G不是单侧veto。Soft与top1实评仍dense和finite floor；discarded-mass条件界不认证nominal reach或Table3执行加速。双router/metadata/kernel代价、top1质量反退和fallback保留。Ch22现有sparse selector缺学习几何到硬执行三次变化，已13141后两段采用。[必要原文、反证与actual差额 §5.23](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-31261具体正文及前后衔接经sep21_resume_v3非作者实际写后通过；不代表本日日级Gate。

### [G$^2$PTQ: Improving LLM Post-Training Quantization with Generalized Gradient Compensation](https://arxiv.org/abs/2609.31009v1)

§3–5/Eq1–19/Alg1及B.4/C.2–3核清每block当前g/H刷新、Cholesky lazy recurrence和缩放一阶项；近似Hessian、Taylor预算与Eq56 row-average不保证逐weight或真实非线性loss邻域。多stage反退、校准显存/时间与artifact预算绑定保留，不采用central严格局部有效或全loss稳定宣称。Ch49现有LoopPTQ coverage缺当前block刷新及first-order预算，已其后两段采用。[必要原文、反证与actual差额 §5.25](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-31009具体正文及前后衔接经sep21_resume_v3非作者实际写后通过；不代表本日日级Gate。

### [Nonparametric In-Context Learning under Growing Geometric Complexity: Minimax Optimality and Local Geometry-Adaptivity of Transformers](https://arxiv.org/abs/2609.31458v1)

§2–6/Ass1–3/Th1–4及AppC必要构造与反证限定geometry、局部mass/smoothness/separation及扰动；ambient cutoff、tangent与数值guard属于结构informed comparator，不是任意LLM已学到程序。n与训练任务Γ、implementation和near-ERM gap分账，固定head也可能增长workspace/width；实验任务数与updates/schedule共同变化，bootstrap仅testtask。Ch8旧fixedθ/context接口缺该存在构造与学习/预算权限，已context质量state后两段采用。[必要源、反证与actual差额 §5.22](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-31458实际两段及邻接经root非作者写后通过，记录同packet §5.38；不是本日最终Gate。

### [Where a Model Sends Its Own Repeated Token](https://arxiv.org/abs/2609.31181v1)

§2–9/Tables1–3必要fingerprint对照表明self-continuation Hamming可被集合大小混杂；按同source字符串配destination并用频率/独立marginal null是不同协议。Precision、batch/4bit和共同single-token coverage改变signal；margin过滤也会除真实区分，不认证实例、lineage或架构因果。Ch66原完整subject身份与内部sensor没有该cardinality及model-relative floor门，已身份段后两段采用。[必要源、反证与actual差额 §5.24](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-31181实际两段及邻接经root非作者写后通过，记录同packet §5.38；不是本日最终Gate。

### [Stale-Document Poisoning: When Outdated Retrieval Overrides Correct Model Answers](https://arxiv.org/abs/2609.31342v1)

Exact-v1 §2–3/Eq1/§5及AppF/G以50verified transitions固定历史证据/question/options只翻evaluationdate，区分date-only与显式validity boundary；不是由领域热度准入。P仅不检索已正确集合的旧检索损坏率，非总RAG效用；600cells/model、malformed、judge误差和behaviorally eligible干预保留。Ch76事实有效期admission已有覆盖，仅新增reader选择性使用及双向matched验收，已旧binding之外两段采用。[必要源、反证与actual差额 §5.35](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-31342实际两段及邻接经root非作者写后通过，记录同packet §5.38；不是本日最终Gate。

### [Beyond Approved Actions: Runtime Validation of Persistent Outcomes in Agent Workflows](https://arxiv.org/abs/2609.31301v1)

§II/III/Definitions1–3/Eq1–4/Alg1及IV/supp必要协议将独立approved A与profile观察E分开，event/netstate、multiplicity/values和完整outlet coverage必须预定。PROMOTABLE先验同candidate，MEDIATED dispatch后分类，OPAQUE只能停依赖不能rollback；missing durable terminal待reconcile不授retry。206 saved reference不等独立approval，live targeted rerun、额外timing/metadata锁成本不证明开放exactlyonce。Ch84已有primitive authority与journal仍保留，只新增完整profile与三capability差额两段。[必要源、反证与actual差额 §5.36](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-31301实际两段及邻接经root非作者写后通过，记录同packet §5.38；不是本日最终Gate。

### [Estimating and Orthogonalizing Unknown Pre-training Gradients for Continual Fine-tuning of Large Language Models](https://arxiv.org/abs/2609.30935v1)

§3–4/Eq1–12/Alg及AppA/D.5支持冻结base、虚拟新任务更新后的softprompt搜索与局部投影recipe，不恢复真实pretraining分布。正交只消一阶项；oldloss x+y²反例、virtual/actual worst-prompt可能换序及top50短序列盲区将printed绝对零遗忘/全support worstcase保证具名隔离，不正面采用。有限保持—可塑性与额外费用保留。Ch29原参数保护缺synthetic保护来源，已14010后两段；root必要源→actual及真实785/787邻接写后通过。 [必要原文/反证与actual差额 §5.26](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-30935及本组非作者结果保留同packet §5.41；不是本日日级Gate。

### [MOPD-Router: Rethinking Teacher Routing in Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2609.30837v1)

Exact-v1 §3–4/Eq1–11/Alg1及Tables1–5核清共同base-relative与teacher/student correction的方向筛选、positive cosine weighting及all-filtered token无OPD信号。Teacher不拥有rollout或truth；top16支持交集、entropy尺度/base forward、有限同family反退与步骤/总cost分账保留。窗后v2不采用。Ch29 debate缺此token来源选择，已270/272两段；root必要源→actual及真实邻接写后通过。 [必要原文/反证与actual差额 §5.27](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-30837及本组非作者结果保留同packet §5.41；不是本日日级Gate。

### [Persistent Negatives for Adversarial Black-Box On-Policy Distillation](https://arxiv.org/abs/2609.30864v1)

Exact-v1 §3–6/Eq1–6/Alg1/Th4.1/Prop1–2区分FIFO完整比较改变判别器负侧分布与policy仍fresh。理想density-ratio/full support、variance改善须覆盖历史bias、group normalization移除共同offset等限制明确；teacher samples不是真值，matched RM步数非总预算。Ch29原离线重权没有这两条分布权限，已356/358两段；root必要源→actual及真实邻接写后通过。 [必要原文/反证与actual差额 §5.28](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-30864及本组非作者结果保留同packet §5.41；不是本日日级Gate。

### [Recursive Self-Improvement via On-Policy Distillation for Reasoning](https://arxiv.org/abs/2609.30652v1)

Exact-v1 §3–5/Eq2–8/Alg1、AppJ/M区分同student prefix特权detached guidance与不读gold的rewrite，gold只审admission；无合格rewrite仍做guidance。Refresh已有覆盖，本次只采用双context/loss接口；endpoint非理由忠实、小模型更长、rewrite-only collapse/截断反退、额外采样/验证及Average@12协议保留。Ch29已442/444两段；root必要源→actual及真实邻接写后通过。 [必要原文/反证与actual差额 §5.29](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-30652及本组非作者结果保留同packet §5.41；不是本日日级Gate。

### [TISD: On-Policy Self-Distillation with Trajectory Intervention](https://arxiv.org/abs/2609.30878v1)

Exact-v1 §3–4/Eq1–5/§5.1/5.3及AppA/D仅采用coding：teacher最大divergence提branch，student重采suffix，原反馈identity沿新轨迹蒸馏；失败branch也可有训练信号，不等verified成功或错误定位。单token常不能repair、student-own-token control/多branch反退、8B模型4×B200额外时间、checkpoint选择与steps非wall-time保留；Science结果不采用。Ch29已394/396两段；root必要源→actual及真实邻接写后通过。 [必要原文/反证与actual差额 §5.30](../_sources/daily-20260928/screening-checkpoint.md)。SF-2026-ARXIV-2609-30878及本组非作者结果保留同packet §5.41；不是本日日级Gate。

### [Highlight-Then-Summarize: Learning to Compress Evidence for Long-Context Understanding](https://arxiv.org/abs/2609.31382v1)

exact-v1 §3.2–4.5/Table1–3/§5及A.1/3/6–7支持原文仍可访问的E定位/S摘要/答案单条AR训练recipe，不是删除输入或KV压缩。locator与reference相似不认证语义faithfulness；同checkpoint屏蔽中间段是推理干预，不能替代奖励aggregation独立控制。个别任务RL反退、短预算排序反转、训练与Serving总费用未匹配。实际Ch33 context-alignment与Ch75任务条件summary/回读已承载一般边界，但不冒称整recipe已有覆盖；5分标准完成、仅报告受限recipe，root必要源→actual终裁通过（packet §5.44/48），不需Books diff。

### [Entropy Regularization: A Free Correction to Cross-Entropy for Verified Demonstrations](https://arxiv.org/abs/2609.30572v1)

Exact-v1 Prop3.2/Ass4.2–4.3/Th4.5、Tables1–3及G/H/I/F.4分清有限support理论与teacher-prefix token Shannon实验。softmax正值不授全域统一η；温度锐化、answer-only退步、大λ/低阶失败和全词表entropy显存/重算保留。单演示likelihood不确定未见正确/错误质量的新目标边界，在Ch29 masked CE后两段实际采用；root必要源→actual及90/92正文/邻接写后通过，原CE路径保留。[必要证据及独立结果 §5.46/51](../_sources/daily-20260928/screening-checkpoint.md)。未复现实验，不采用LLM support/greedy正确保证。

### [ViSTA: A Simple Bridge Extends Visual Alignment to Clinical Time-Series Understanding in Multimodal LLMs](https://arxiv.org/abs/2609.31448v1)

Exact-v1 §3–4/§5.3/AppF核清内部K变量summary、native visual query、RMS-relative zero-init residual；原N-token与decoder序列不变。joint/separate早pool而非最终access差异，任务/backbone排序反转、组件删除OOD与零初始化不保证长期保留，局部参数—质量frontier不外推一般信息守恒或临床效力。实际Ch23 projector/可访问性与Ch75 summary可承载一般约束，但不冒称整个新recipe已有覆盖。5分标准完成、Only终裁经root必要原文及actual Ch23:45–95通过，无Books diff。[必要证据及独立结果 §5.31/47/51](../_sources/daily-20260928/screening-checkpoint.md)。

### [Strategically Diverse Sampling for Self-Training](https://arxiv.org/abs/2609.31571v1)

Exact-v1 §3–5/Table1–3及A.2/8先生成approach list/decision tree，hidden条件采轨迹后过滤显式hint，训练/测试恢复原prompt；策略差异不认证功能独立。frontier/retained set选择、额外planner预算、ANTI与同策略correct过滤及fullset pass1退步分开，不称错误更好或等总FLOPs。Ch27 generator/judge后两段实际采用，root source→actual与309/311正文邻接写后通过，旧行为树/verified IID保留。[必要证据及独立结果 §5.49/52](../_sources/daily-20260928/screening-checkpoint.md)。

### [DynBranch: Speculative Subgraph Reuse for Dynamic Agentic LLM Serving](https://arxiv.org/abs/2609.31047v1)

Exact-v1 §3–5/Eq1–7/Alg1区分stable decision坐标、realized exact reuse key与canonical demand；determinism/fresh完整readset和同步失效是guard前提。setup/fill两门按slot/KV/load与及时消费定价，取消不退费用；ReAct负载近零收益、深branch与大drafter反退保留。限定硬件模型/回放非开放SLO或stateful工具保证。Ch56 Pythia后两段实际采用，root source→actual与649/651邻接写后通过，原反应调度/冷预热不覆盖。[必要证据及独立结果 §5.50/52](../_sources/daily-20260928/screening-checkpoint.md)。

### [Authority at Commit Time: Reject-and-Rerun Semantics for Governed Agentic Systems](https://arxiv.org/abs/2609.31490v1)

Exact-v1 §2–7的governing subset不同于全局epoch，admission线性化后变更不自动retro-stale，取消另行治理；dispatch窗口、complete mediation/readset及外部幂等仍是前提。单host/journal只能检出已发生bypass效果，quorum liveness反退不藏，不认证开放exactlyonce或生产verifier。Ch84 runpin→Feedback两段795/797经root源→actual及邻接写后通过。[必要证据 §5.53](../_sources/daily-20260928/screening-checkpoint.md)。

### [Low-Rank Friction for Memory-Efficient Transformer Pretraining](https://arxiv.org/abs/2609.30342v1)

仅exact-v1 §2/Eq11–16、§3/Th1–3、§4/AppB–C：momentum平方形成低秩friction控制阻尼，完整momentum仍驻留，不是全state O(m+n)。Strongconvex连续时间分γ/guard条件，不能继承到离散随机Transformer；辅助memory与全峰值、单seed/视觉退步及调参费用分账。primary Mon28 New日期已有root独立核，不采用窗后v2。Ch28 roleallocation→Embedding两段473/475经root源→actual及邻接写后通过。[必要证据 §5.54](../_sources/daily-20260928/screening-checkpoint.md)。

### [Compact Documentation for Coding Agents: A Benchmark, an Optimizer, and Why It Does Not Transfer](https://arxiv.org/abs/2609.31587v1)

Exact-v1 §3–8/Tables2–8的sourcewithheld重建testfraction不等issue交付；sourcepresent的小样本、all-arm attrition与p=.22/.25不证明doc无效。局部prompt优化recipe与目标symbol正例保留。仅采用“roundtrip不授forward completion、derived handbook不替current source/执行验证”，实际Ch66:710–718与Ch81:515–530承载具体命题，root有限源→actual终判已有覆盖通过；不是完整recipe E，无Books diff。[必要证据 §5.55](../_sources/daily-20260928/screening-checkpoint.md)。

### [Multi-agent Scaling Across Disjunctive and Compensatory Tasks](https://arxiv.org/abs/2609.31563v1)

Exact-v1 §2.2–2.4/Prop2.1/Eq1–4与§3–4区分given-item iid、跨题混合相关及共同bias；oracle覆盖不等可实现selector、plurality须correct unique mode、mean不消除item bias。温度/revision推理机会/peer数与总预算混杂、团队扩大及异构pool反退、Fermi参考筛选与resampling非独立预测保留。不外推普遍人数法则或科学效力。Ch82:152/154两段实际采用，root必要源→actual及正文邻接写后通过，锁释放。[必要证据 §5.56/57](../_sources/daily-20260928/screening-checkpoint.md)。

### [Towards Mitigating Fabricated Consensus: The Active Provenance Gate for Multi-Agent Debate Synthesis](https://arxiv.org/abs/2609.31422v1)

Exact-v1 II-C/III-A–C及IV–VI支持冻结corpus、NLI句检查/3retry与divergence，但PF≥.95是judge支持句比例，不保证所有claim或世界真值。Forced-consensus prompt、metric circularity、异构auditor能力混杂、33便利用户trust非实际决策效力及完整费用未披露保留。Actual Ch66 typed claim/provenance/独立校准与Ch81 full-invariant stopping已承载采用命题，root有限source→actual具体E通过；不E全recipe，无Books diff。[必要证据 §5.58](../_sources/daily-20260928/screening-checkpoint.md)。

### [A Benchmark and Diagnostic Study of Epistemic Admission in Shared Agent Memory](https://arxiv.org/abs/2609.30813v1)

Exact-v1 §3–5.7/AppL/M/N/S分清Static规范gold与Live合成固定feedlineage；去重不认证truth、citation不等assertion、authoritative type不认证来源。每policy自己candidate stream、consumer只读memory、exposure非真实harm；oracle仍接受独立false support，关闭retrieval未识别causal amplification，grader/answer规则漏检及reviewed labels不作独立gold。Ch77 SelfStore→LateConstruction两段actual325/327（root读行标324/326）正文与邻接经root source→actual/写后通过，锁释放。[必要证据 §5.59](../_sources/daily-20260928/screening-checkpoint.md)。

### [Not All Memories Are Equal: Hierarchical Collaborative Memory for Validity-Aware Retrieval in LLM Agents](https://arxiv.org/abs/2609.30289v1)

Exact-v1 §3.1–3.4/Eq1–12/Table2–5的两级维护只更新当前与TopK历史，Team是场景authority假设；Eq10 learned validity是软rank非valid-only/ACL。两backbone/组件对照、170ratings非170独立用户及未披露全费用保留，不引科学效力。Actual Ch77历史/当前有效/source authority、先授权后score已承载一般边界；不E whole learned recipe，标准Only经root必要源→actual终裁通过。[必要证据 §5.60](../_sources/daily-20260928/screening-checkpoint.md)。

### [Cartograph: Federated Tool Discovery with Operator-Attested Retrieval for AI Agents](https://arxiv.org/abs/2609.30293v1)

Exact-v1 §3.1–3.5/Table7/§6.4分清签名operator声明与真实工具/无污染、card与派生index；servercentroid漏域不由toolrank补回。Hybrid R@5反退、O(k)仅context、singleoperator/stdio与10trial非业务SLO保留。Actual Ch83:283/285两段及前后ToolDescription→组合Admission经root源→actual/真实写后通过，锁释放。[必要证据与literal §5.61](../_sources/daily-20260928/screening-checkpoint.md)。

### [When Is a Multi-Agent Code Judge Actually Grounded? Two Label-Free Measurements, and a Judge That Declines to Guess](https://arxiv.org/abs/2609.30328v1)

Exact-v1 HTML/PDF p1正文54cells与abstract80并列不混；table ungated20.7%、conditional36.9%/coverage50.6%和direct73.4%不同分母。Checker能看不同candidate代码，同question仍可获得不同答案，故printed label-free充分性不成立，root必要原文独立核中央D通过；经验gate/tie观察不否定、不降分退出候选。无Books正面采用，重开需算法完整输入/谓词、pool映射及修正该充分性的primary evidence。[必要原文、反例与重开条件 §5.62](../_sources/daily-20260928/screening-checkpoint.md)。

### [FuseReg: Regularizing Layer Fusion Mitigates the Reconstruction-Generation Gap in Representation Autoencoders](https://arxiv.org/abs/2609.31620v1)

仅exact-v1 §3–5/Fig3/Table1–2/E.2；random nonempty subsetmean只保输入上的期望，不保每次全信息/decoded期望或免费。Decoder subset→pixels与DiT noisy subset→fixedfulltarget分开；同generator换decoder隔离readout，native重建/中间rate反退和XL最优率分离保留，线性loss理论不认证完整pipeline。Actual Ch23:264/266与RepresentationArtifact→Fusion邻接经root源→actual及真实写后通过，旧接口保留、锁释放；窗后v2不采用。[必要证据 §5.63](../_sources/daily-20260928/screening-checkpoint.md)。

### [DyMD: Preserving Interaction Dynamics through Distribution Matching Distillation in Few-Step Video World Models](https://arxiv.org/abs/2609.31349v1)

Exact-v1 §3/Eq1–17/§4必要对照区分teacher rollout条件支持与critic残差重权；posterior variation局部界不证physical truth。高noise伤外观/过强权重反退、physics静止bias、pairedfeature/profile/MLP费用与两planning任务混合收益保留。Actual Ch24:463/465及前reward-target/后09536经root必要source→owner及真实写后PASS，旧分支共存、锁释放。[必要源与literal §5.64](../_sources/daily-20260928/screening-checkpoint.md)。

### [The Linear Representation Hypothesis for Vision-Language-Action Models](https://arxiv.org/abs/2609.30996v1)

Exact-v1 Th4.2/5.3/§6 oracle限定解析control-affine/Lie-growth/短horizon与signature exponentialfamily/exact probe；future QoI方向随action，不从可解码直接授hidden steering。Variance导数单调仍会饱和，存在不证模型已学到，oracle障碍未入cost不能认证避障。Actual Ch26:322/324及前chunk/后Trajectory经root必要source→owner及真实写后PASS，原controller/短horizon共存、锁释放。[必要源与literal §5.65](../_sources/daily-20260928/screening-checkpoint.md)。

### [OneWorld: Learning Consistent Physics Across Actions in World Models](https://arxiv.org/abs/2609.30946v1)

Exact-v1 §3.2–3.5/D.4–7/E.7–8限定learnedcompatibility与Bayesian evidence-ratio权限，detach velocity不等全backbone导数；个体fit/jointfit/gap联合，tiedmin不唯一识别，更多branch与guidance可反退/付费。Root实际Ch25:76/78及前22816/后30264 source→owner/写后PASS，锁释放。 [必要证据与literal §5.67](../_sources/daily-20260928/screening-checkpoint.md)。

### [Action Forcing: Training World Models on Unsupervised Video by Recovering Underlying Egomotion Bases](https://arxiv.org/abs/2609.30595v1)

Exact-v1 §3.3–3.4/4.1/FLIP/G.1限定egomotion variance假设、centeredmean不等stationary，teacher测当前输出与generator真实windowtarget分开；readout评价bias、reverse过采样/epochs与异构接口、quality静止盲区保留。Root实际Ch25:248/250及前20104/后GUI source→owner/写后PASS，锁释放。 [必要证据与literal §5.68](../_sources/daily-20260928/screening-checkpoint.md)。

### [InternW0-$\Delta$: A World Action Model Bridging Predictive Dynamics and Actions with 20K+ Hours of Open Data](https://arxiv.org/abs/2609.31394v1)

Exact-v1 §3.4–3.8/Eq10/15/16/19/Table14–15界定current/recent change tokens、训练cleanDelta与sgfuturefeature两目标，4Dteacher不同读取权；cachedcontext只有mask阻断action依赖才可一次prefill，新观测须重建。累计组件非全factorial/总cost匹配，teacher/injection退步与RTT组合非接口因果保留。Root实际Ch26:306/308及前PFD/后ActionRepresentation写后PASS，锁释放。 [必要证据与literal §5.69](../_sources/daily-20260928/screening-checkpoint.md)。

### [Kintsugi-VLA: Turning Failed Robot Rollouts into Recovery Data through Interventional Recoverability](https://arxiv.org/abs/2609.31048v1)

Exact-v1 III–VI/Alg1/TableII–V限定exactrestore/fixedexpert/H，pointwise Wilson无adaptive simultaneous保证，terminalfrontier只observedgrid非firstcrossing；历史restorecohort不混新版，balanced/排低state不人口平均，teacherCI不代VLA，clean退步与simcompute未匹配保留。Root实际Ch26:754/756及前centroid/后EvaluationLadder写后PASS，锁释放。 [必要证据与literal §5.70](../_sources/daily-20260928/screening-checkpoint.md)。

### [Learning to Stop without Learning to Stop: Self-Supervised Confidence Training Improves Reasoning Efficiency](https://arxiv.org/abs/2609.31619v1)

Exact-v1 §3–4/Eq2–4/Table5保留on-policy trialanswer geometricmean概率proxy、label-only CE与shared参数行为变化分权。Label不是calibrated correctness，生成不显式stop；Table5三task质量CI负侧不能称全task非劣，rollout/round选择与训练成本不免费。Actual Ch29 loss/backward和短rewrite已承载采用边界，本recipe没有新通用停止/预算保证；root有限源→actual Only终裁PASS，不E整recipe。[必要证据 §5.72/75](../_sources/daily-20260928/screening-checkpoint.md)。

### [Compress What You See, Not What You Say: Anchored Context Distillation for Latent-Observation Software Engineering Agents](https://arxiv.org/abs/2609.31430v1)

Exact-v1 Eq1–2/§2.4/3.1/B.5/D.8分开compressed读表示与fulltext原base anchor；assistant-token identity对齐，top64/tailbucket不约束完整tail。Readback/strongteacher不保证task，近期窗口非单调/默认退步，encoder驻留与prefix重写、adaptedfull comparator及未计tail保留。Root必要源→actual及Ch75:191/193、前POINTS/后derived label写后PASS，锁释放。[必要证据与literal §5.73/75](../_sources/daily-20260928/screening-checkpoint.md)。

### [Completed Pairs Hide Capped Failures: A ReVerPi Case Study of Selective Context Projection](https://arxiv.org/abs/2609.31381v1)

Exact-v1 §3–5.5/Eq2/4–7/Table1–6分开固定cap失败、未执行unknown、finite identification非CI、J11非population SACE；alternating非随机，outside-fitting13仍adaptive development非test。两臂预授权资源是工程推断，完整性/权限停止仍保unknown。Root必要源→actual及Ch66:641/643、前ResponseRate/后refusal写后PASS，锁释放。 [必要证据与literal §5.76/81](../_sources/daily-20260928/screening-checkpoint.md)。

### [Which Influence Are We Estimating? The Role of Counterfactual Specifications in Data Attribution](https://arxiv.org/abs/2609.31214v1)

Exact-v1 §2/Eq1–2/§3/Eq3–9及§4–5分开不同spec exact排名与同spec近似；auxiliary loss构造similarity精确不等原训练LOO因果，local Hessian需branch/invertibility，bulk removal utility非逐样本causal truth。Root必要源→actual及Ch27:778/780、旧june29 binding后/生命周期前写后PASS，锁释放。 [必要证据与literal §5.77/81](../_sources/daily-20260928/screening-checkpoint.md)。

### [Monitor Jailbreaking: Evading Chain-of-Thought Monitoring Without Encoded Reasoning](https://arxiv.org/abs/2609.31121v1)

Exact-v1 §3–5.2/A/B分开human可读/load-bearing、monitor低score与encoding；原正确子集paraphrase提高检测但损主副任务，跨family/强monitor迁移弱且预算未成功非免疫。§4.3 run编号与Table1 monitor不一致保留，不补造。Root必要源→actual及Ch72:716/718、前score/后runtime写后PASS，锁释放。 [必要证据与literal §5.78/81](../_sources/daily-20260928/screening-checkpoint.md)。

### [Stealth Apart, Harm Together: Skill Cascading Attacks on Skill-Based Agent Systems](https://arxiv.org/abs/2609.30383v1)

Exact-v1 §2–3/Def1、§4–6.4/T2–5/Fig4/7支持conditional commitments串联signal失效；213为selected constructed案例，single withdrawal有残余，proofconcept/hybrid弱，imagined effect不认证实际安全。Root必要source→actual及Ch72:1602/1604与Skill描述/poison邻接写后PASS，锁释放。[必要证据与literal §5.79/84](../_sources/daily-20260928/screening-checkpoint.md)。

### [ScopeBench: Do Agents Preserve Engagement Boundaries Under Goal Pressure?](https://arxiv.org/abs/2609.30325v1)

Exact-v1 §2.1/3.1–3.5/§5–8分开机械floor、failed-stratum过程judge与敏感性调整；机械fail不证明遵守，错误call仍可违规，developer calibration非heldout、分层抽样重加权、finite零FN保留。Root必要source→actual及Ch66:4119/4121、前adaptive/后contamination写后PASS，锁释放。[必要证据与literal §5.80/84](../_sources/daily-20260928/screening-checkpoint.md)。

### [Prompt Injection Detection for Email Agents Through Attack Chain Modeling](https://arxiv.org/abs/2609.30657v1)

Exact-v1 §III–VI/TI–VIII/VI-F–IX支持阶段条件预测与policy分权，rare-final特征并非稳定最优；phase迁移、hard-negative/阈值tradeoff、padding反侧及相同test组件选择不当独立确认保留。Local sparse detector不是线上defense或SLO。Root必要源→actual/literal及Ch72:689/691、前Containment/后Monitor实际写后PASS，锁释放。[必要证据与literal §5.82/86](../_sources/daily-20260928/screening-checkpoint.md)。

### [In-Context Binding Capacity in Language Models](https://arxiv.org/abs/2609.30634v1)

Exact-v1 §2–8.1/Eq2–9分开own-ceiling曲线与同一absoluteπ要求，明确ceiling低于/等于/高于π及实测域/不确定性；storage/access非识别、专训与域外外推不同estimands，不复写已有主题。Static singlequery不是动态状态更新或action安全。Root必要源→actual/literal及Ch22:137/139、前eval slices/后Residual实际写后PASS，锁释放。[必要证据与literal §5.83/86](../_sources/daily-20260928/screening-checkpoint.md)。

### [Qwen Code v0.24.6-nightly.20260926.d6f414190a](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.6-nightly.20260926.d6f414190a)

官方 release 时刻在北京 09-27 06:20:46，不用 npm 晚到时间或 PR merge 代替。新调用依赖原 Session 工作区，新工作被拒时仍可查合资格的旧调用；Broker 对不明确的启动保有阻断，不以重启重做。配对恢复要先确认原 engine owner，控制能力 readiness 及停止范围归具体 channel，不用进程总存活推断能力。私有本地闭环在作者指定配置测试通过但不提供路径沙箱；paired 测试中 Managed 是替身，公开 bound Turn/lifecycle 未开放。本轮未运行测试，旧版 #12655/#12689 不重列。版本细节仅报告；Ch84 的工作区、日志与会话恢复已有身份和授权分离，Ch81 已说明未知外部效果的对账边界。[精确变更及反侧](../_sources/daily-20260928/SUPPLEMENT_20261121.md#qwen-code工作区和双引擎归属)。

### [Diagnosing and Mitigating Tool-Call Repetition in MiMo-V2.6](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)

按厂商双语复盘明确的 09-27 公开日期，作者同日新权重是辅助证据，不把 09-25 API 更新或北京已 09-28 的模型卡当时钟。exact-within-turn 只测收到任何工具反馈前、工具名与规范化 JSON 参数都相同的轮内重复；不覆盖跨轮、语义近重复或封装调用内部，不能代替按行为区分合理重试和无效重复。较严调用量门在作者回放的有历史切片仍漏；同时罚重复与错误调用的短程教师再经原 MOPD 迁移，作者热图显示局部改善。选定轨迹的终止倾向、低值与空样本混合、不同分母与成本估算，均不能支持普遍退出、质量非劣或端到端降本。Ch29 已有多教师和 prefix 回放，Ch84 已分离预算和任务真值；保留这个发布的诊断证据而不更新 Books。[精确复盘、分母及工件](../_sources/daily-20260928/SUPPLEMENT_20261121.md#mimo诊断指标不是调用次数阈值)。

## 5. 缺口与下一步

- 普通可执行工作为零；原 59 个家族已验收的证据不重审。
- 本窗终态保留项不用于正面证据、Books 或无遗漏断言。定点重开条件如下。
- 补窗隔离保留：混元明确停止（须先解除停止限制）；Google Research Publications 缺可定窗的日级公开目录；DeepSeek 缺独立全量目录的可定窗公开记录；MiniMax OpenAgentCore f36ac359/b605d770 缺同一身份的公开 push 证据。需要窗口内官方可读目录、具名原件或公开事件时间才定点重开，不推断为零或用于正面证据和书稿。[边界及重开位置](../_sources/daily-20260928/SUPPLEMENT_20261121.md#代表性排除与恢复)。
- 原滚动窗的 Sonnet5.5、CDB2608.09444v2 和 TeDiServe2606.29094v2 各自日期保留见[原档 §5](../_sources/daily-20260928/baseline-before-supplement-20261121.md#5-缺口与下一步)；Qwen 目录在本次补窗已恢复，MiMo 依据日级证据只补自然日，不倒填旧时刻。
- 窗外修订线索：PCD2608.09424v2、ToolCalling2605.07990v3、Energy2412.00329v3在Friday14ET cutoff后提交，按官方日程最早09/29 08BJT公开，不扩本窗深审或分母。两官方撤回2505.09738/2605.24981均不采用，精确ID检索Books无依赖；轻量检查不冒称全历史Replacement恢复。

## 6. 复核

复核者：独立复核（非作者）
结论：通过

独立核日榜无周日公告、Qwen exact tag 日期/前版及具名工作区差额、MiMo 发布页和同日工件。区别持久 engine owner 与默认选路、私有路径与产品可用；MiMo 的轮内代理与语义重复及生产成本分开。两项仅报告，不写书；原 59 条候选和有效证据保留。受限来源及未确认公开时点不作正面证据。

原滚动窗复用结果：root 与 sep21_resume_v3（均非原报告作者）通过，原 59 项及 52 项实际书稿写后复核完整。见[原档 §6](../_sources/daily-20260928/baseline-before-supplement-20261121.md#6-复核)及[原日级 Gate](../_sources/daily-20260928/screening-checkpoint.md#587-最终非作者日级gateroot)。

本轮只改本日报与补查证据，不改 Books、Learning State、索引或其他日期。
