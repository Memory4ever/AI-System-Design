# Daily Research — 2025-05-06

**规范：** V3
**窗口：** 2025-05-05 ～ 2025-05-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T19:47:00+08:00

## 1. 结论

本窗有 30 个已审材料家族。低位权重不只要算数值码，还要算例外位置的编码成本；磁盘向量检索也可按一批请求将要读取的簇重排工作。两项确认书稿差额后定点深审，已融入 Ch49 与 Ch76 并通过写后复核；不据此声称线上服务提速。其余 28 项标准审阅，1 项已有覆盖、27 项仅报告。整日独立验收见 §6。

## 2. 来源覆盖

日期口径、原始响应与代表排除见[来源记录](../_sources/daily-20250506/RESEARCH_20261122.md)；本日没有扫描每周组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与保存的[官方 RSS](https://openai.com/news/rss.xml) 1,287 条，按 pubDate 换算本窗；两项是组织公告和具名零售案例 | 已检查 | 仅限已返回历史记录，不作全站断言 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 存档原字段和 [News 当日公告](https://www.anthropic.com/news/ai-for-science-program)；资助与 API 访问政策不属当期技术机制 | 已检查 | 限所返历史条目与具名公告 |
| SRC-GOOGLE-AI | [月 Blog](https://research.google/blog/2025/05/)跨 05-02、05-06；[DeepMind Research](https://deepmind.google/research/)按目标日与模型/训练/系统做有界补检 | 受阻 | 尚未恢复当期两家 Publications 原始日级切片；检索空不等于无发布 |
| SRC-META-AI | 官方历史 Blog 第 4 页与 Publications 第 7 页可见切片分别跨越本窗，未见目标日卡 | 已检查 | 不将目录日期作为实际首公开日；仅限可见切片 |
| SRC-QWEN | [Blog 第 2 页](https://qwenlm.github.io/blog/page/2/)跨 04-29 到 06-05，未见本窗条目 | 已检查 | 限 Blog 日历与具名发布 |
| SRC-DEEPSEEK | [API 变更目录](https://api-docs.deepseek.com/updates)相邻 03-24、05-28，主站研究索引历史返回不足 | 受阻 | 需当期 Research 官方目录；API 日志不能代替 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)和[官方更新记录](https://platform.kimi.com/blog/posts/changelog)均以 04-07、05-06 跨窗；核目标日具名的模型／仓库发布线索，原项目无此日的确认发布 | 已检查 | 限当日主题和可索引的具名工件；05-06 长思考 API 不计入本窗 |
| SRC-TENCENT-HUNYUAN | 依既有访问停止；未访问、绕道、重试或委派 | 受阻 | 尚无授权可核的同期官方材料 |
| SRC-ZAI | [Research 第 2 页的保存响应](../_sources/daily-20250504/SUP_zai-page2_20261011.txt)止 12-07；[官方发布说明](https://docs.z.ai/release-notes/new-released)止 09-30；[GLM-4 仓](https://github.com/zai-org/GLM-4)仅作近窗具名发布旁证 | 受阻 | 需要当前目录已不覆盖的 05-05 当期官方切片 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)和 Blog 的已保存页按日复算，本窗有 MxMoE 一条目录，外链后续才提交的 arXiv v1 | 已检查 | 目录摘要不是本日全文，见 §5 |
| SRC-BAIDU-ERNIE | [官方 Research](https://ernie.baidu.com/research/)与[旧 Blog 终页原件](../_sources/daily-20250504/SUP_ernie-page2_20261011.txt)均仅至 06-30；具名 ERNIE 4.5 原报告页首为 06-29 | 受阻 | 两个目录均不能回溯到 05-05，不能把晚发技术报告写作本日发布 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)现版与当期保存目录，加核 [MiMo-7B 官方仓](https://github.com/XiaomiMiMo/MiMo)及[技术报告 v1](https://arxiv.org/abs/2505.07608v1)；v1 提交到 05-12，不由旧模型口径推本窗 | 受阻 | 恢复到当期的 Paper/Blog 项并不完整；具名产品和技术报告不回拨 |
| SRC-MINIMAX | 审阅 [英文](https://www.minimax.io/blog)／[中文](https://www.minimax.cn/blog)研究目录及保留快照，Agent [Tech Blog](https://code.minimax.io/docs/techblog)只覆盖 2026；限制到目标日期和模型／系统的官方域查询 | 受阻 | 未还原 05-05 项目相关的历史日清册；已查目录补线索不替代历史页 |
| SRC-ARXIV | 当窗 DataCite 按 `registered` 的 4 页响应共 722 个不同 DOI；259 个与当前允许的 12 类相交。按模型、训练、推理系统、检索/Agent、生成与多模态由标题摘要收窄 | 已检查 | 若联合公开日区间跨日期，只隔离相关具体身份，见 §5；两数不是候选分母 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Uncertainty-aware Latent Safety Filter](https://arxiv.org/html/2505.00779v1) | 2025-05-05 | 将世界模型不确定性纳入可达性过滤，不用预测均值单独决定动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Similarity-Aware MoE](https://arxiv.org/html/2505.00792v1) | 2025-05-05 | 用 token 关系稳定独立专家选择，区分路由置信度与容量；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ICQuant](https://arxiv.org/html/2505.00850v1) | 2025-05-05 | 离群权重独立成组并压缩位置图；2 + 1 + 2 = 5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 粒度与校准](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算) |
| [Transformer 正则语言训练动力学](https://arxiv.org/html/2505.00926v1) | 2025-05-05 | 在玩具任务分开注意力表征形成与分类间隔增长；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Compact Recurrent Transformer](https://arxiv.org/html/2505.00929v1) | 2025-05-05 | 以固定大小的循环状态替代多段 token 缓存，实测耗时限制 FLOPs 解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Llama-Nemotron 技术报告](https://arxiv.org/html/2505.00949v1) | 2025-05-05 | 部署约束进入架构搜索，报告另公开异构训练/生成权重转换的内存压力；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Synthesize-on-Graph](https://arxiv.org/html/2505.00979v1) | 2025-05-05 | 跨文档关联和稀有实体预算改变合成训练语料支持面；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Distributed Hybrid Order Optimization](https://arxiv.org/html/2505.00982v1) | 2025-05-05 | 区分曲率分解、局部一阶步与跨设备聚合；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [行动序列相似度选例](https://arxiv.org/html/2505.01009v1) | 2025-05-05 | 区分问题文字相似与动作计划相似，并量出近似选择代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Value Portrait](https://arxiv.org/html/2505.01015v1) | 2025-05-05 | 用外部心理量表和被试回答验证候选题的测量含义，而非按标注标签拟合；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [评分 Rubric 的粒度对照](https://arxiv.org/pdf/2505.01035v1) | 2025-05-05 | 固定作文和评测定义后，实测详细程度与模型/人类评分一致性并非单调关系；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Multi-Step Consistency](https://arxiv.org/html/2505.01049v1) | 2025-05-05 | 将少步 consistency 的条件性收敛与真实求解总成本分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Retrial-Augmented Learning](https://arxiv.org/html/2505.01073v1) | 2025-05-05 | 把假说、验证记录和已积累经验分别持久化，按已检索的验证片段数量决定是否生成经验；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [FedOA](https://arxiv.org/html/2505.01075v1) | 2025-05-05 | 单独管理本地可训练和聚合适配器，让全局特征约束客户端偏移；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Layer-wise Memory for Sequential Image Editing](https://arxiv.org/html/2505.01079v1) | 2025-05-05 | 多轮编辑保留分层条件与中间态，明确保留旧区域与允许重新生成的边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [异步 Pipeline Nesterov](https://arxiv.org/html/2505.01099v1) | 2025-05-05 | 对过时梯度预测位置并折扣幅度，分别支付版本保留与错配风险；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38 异步 Pipeline](../../../../books/part-04-training-system/38-pipeline-parallel.md#异步-pipeline去掉-bubble-会把成本移到参数版本) |
| [MateICL](https://arxiv.org/html/2505.01110v1) | 2025-05-05 | 多块独立上下文经校准的注意力合并，揭示只扩容但不保护查询权重的失配；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [语言模型 Steering 的局限](https://arxiv.org/pdf/2505.01162v1) | 2025-05-05 | 检查有限提示情景下行为纠偏与事实过度纠正、叙述冲突是否共存；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CaGR-RAG](https://arxiv.org/html/2505.01164v1) | 2025-05-05 | 对批内请求按预期簇访问重排，不混用各自检索候选；2 + 1 + 2 = 5 | 深入完成 | 整合：`AGENT-RAG` [Ch76 SSD 检索](../../../../books/part-07-agent/76-rag.md#ssd-检索可以先分开图导航与向量读取) |
| [Initial/Terminal Velocity Matching](https://arxiv.org/html/2505.01169v1) | 2025-05-05 | 将双时间流映射蒸馏的初始与末端约束分开归因；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [FreePCA](https://arxiv.org/html/2505.01172v1) | 2025-05-05 | 以长短窗口一致性成分在训练外调节长视频的局部运动／整体外观；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Conditional OT Visuomotor Policy](https://arxiv.org/html/2505.01179v1) | 2025-05-05 | 噪声和动作端点保留条件相容性，避免低步数生成退化；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CAV-MAE Sync](https://arxiv.org/html/2505.01237v1) | 2025-05-05 | 将音频／视频对齐粒度与重构读取分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ViSA-Flow](https://arxiv.org/html/2505.01288v1) | 2025-05-05 | 用共享动作流作为人类视频预训练与机器人条件化执行之间的接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [BalancEdit](https://arxiv.org/html/2505.01343v1) | 2025-05-05 | 单独寻址可失效编辑，不以直接改模型权重换生效范围；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [扩散 Guidance 的平均质量边界](https://arxiv.org/html/2505.01382v1) | 2025-05-05 | 说明何种整体概率评价可改进、为何不推出单样本改进；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CATransformers](https://arxiv.org/html/2505.01386v1) | 2025-05-05 | 在架构可行域同时纳入制造与运行碳账，指出仅能耗目标何时会挑错配置；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [iTUP：视觉语言模型驱动的具身工具使用](https://arxiv.org/html/2505.01399v1) | 2025-05-05 | 将 VLM 的工具语义选择与动作可行性校验分成独立边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [VidStamp](https://arxiv.org/html/2505.01406v1) | 2025-05-05 | 暴露视频生成溯源的帧级检测与篡改定位不能由整段 watermark 分数代替；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GENMO](https://arxiv.org/html/2505.01425v1) | 2025-05-05 | 用同一生成器区别有明确观测约束的运动估计和自由条件下的多样生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [Uncertainty-aware Latent Safety Filter](https://arxiv.org/html/2505.00779v1)

§3–5 对比只在世界模型的预测均值上做可达性分析与显式跟踪预测分歧，利用数据校准减少把域内状态误作域外的情况。校准能控制的是原文假设下的域内判定，不保证看见所有域外危险；§6 的 Dubins、视觉操作和 Franka 对照也不是覆盖任意风险的安全证明。保留“估计与动作放行要有独立证据”的局部反侧，不用它代替人工安全验证。

### [Similarity-Aware MoE](https://arxiv.org/html/2505.00792v1)

§2–4 让相似 token 或注意力读出的 token 参与专家分布；低温极限的熵界有指定邻居和重加权假设。§5 的 WikiText-103、ImageNet 和模型扰动对照支持局部路由稳定性；不等于各专家收到相同 token，更不能推 all-to-all 更快。保留为研究分支，不用置信度代理替换既有容量和负载模型。

### [ICQuant](https://arxiv.org/html/2505.00850v1)

§3.1–3.2 与 §4 分开两套量化参数的数值误差及位置码占用。默认索引成本依其稀疏度、间距假设与续码宽度；§2 的层级检验反例不允许跨层认定等分布。Table 3 在 Llama3-70B 上的两个工作点有效位宽不同，某些任务提升但语言模型 PPL 有反侧；没有 kernel、并发或 SLO 对照。由于 Ch49 先前只计规则组的共享参数，本项定点加深并补上非规则位置码的实际位账。已独立复核落盘和邻段，不采用速度主张。

### [Transformer 正则语言训练动力学](https://arxiv.org/html/2505.00926v1)

§3–5 限于一层、零初始化，早期 attention 学习率另作设置；在指定小字母表题目分布上先形成偶对模式相关表征，后续读出方向趋向最大间隔。parity 另比较截断推理链与 teacher forcing 训练链。§6 的合成对照既非多层预训练的一般相变，也非模型在推理时重新寻优。仅报告有限解释，不替换通用训练叙述。

### [Compact Recurrent Transformer](https://arxiv.org/html/2505.00929v1)

§3–5 让分段内的注意力只看当地，GRU/LSTM 向后传一个压缩状态，避免持久存历史 token；固定状态也会限制记忆容量与梯度传递。WordPTB、WikiText-103 的低 FLOPs 不是同幅度的实测吞吐收益，Table 6 的 WikiText-103 16 层作者配对中 GRU 测时与对照 Transformer 几乎相同。只比较该分支，不当通用长上下文机制。

### [Llama-Nemotron 技术报告](https://arxiv.org/html/2505.00949v1)

[模型发布在 3 月 18 日](https://nvidianews.nvidia.com/news/nvidia-launches-family-of-open-reasoning-ai-models-for-developers-and-enterprises-to-build-agentic-ai-platforms)，本日只看精确 v1 披露的机制。§2 将 H100 拓扑、缓存容量与吞吐目标放进选型；§5.2 的生成侧权重转换和 reshape 紧随训练权重聚合，并要与 CPU/共享内存、GPU 峰值和图捕获一起计费。论文同时改变架构和执行配置，不单从 FP8 或 reasoning toggle 推通用净收益；版本特定配置仅报告。

### [Synthesize-on-Graph](https://arxiv.org/html/2505.00979v1)

§3.1–3.3 先将源文档的实体和上下文构图，再以路径、二次采样与分配生成跨文档训练文本。§4.5 的 CoT 加对比分配在多跳实验较好，却不在 QuALITY 同样优于仅 CoT；§4.6 的联用也未稳定高于分别使用 CPT 或 RAG。§5 仍承认长度调参和继续预训练输出不稳定。不能把小语料域内问答的收益写成 RAG 已可省略。

### [Distributed Hybrid Order Optimization](https://arxiv.org/html/2505.00982v1)

§III–IV 将 FOSI 原先集中计算的曲率子空间分片，用独立设备处理局部更新并在边界聚合。每个 rank 少驻留一份状态不等总显存或通信消失；谁执行曲率工作、执行频率、跨 rank 求平均与局部结果误差都是代价。§V 只覆盖 RTX 3090、CIFAR-10 和小型视觉模型至 Swin，采用达到目标准确率的口径；没有 LLM 多机训练的直接净收益。

### [行动序列相似度选例](https://arxiv.org/html/2505.01009v1)

§2–3 在计划任务上比较只匹配题目与匹配可执行动作顺序。真实答案未知时要用生成或学习到的代理，验证器和候选重采样的费用归在选择侧；§3.6 的不同近似并非同成本。有限 PDDL 和旅行任务不证明对任意工具调度的适用性。

### [Value Portrait](https://arxiv.org/html/2505.01015v1)

§3.2–3.3 将与既有量表相关的人类回答用于验证题目的测量含义，再用可复查的 query-response 候选测模型输出。受试者是英语样本，候选回答有 GPT-4o 的生成环节；§6 的限制不许把测得的外显倾向当模型内在价值、跨语言刻度或社会群体的代表性测量。

### [评分 Rubric 的粒度对照](https://arxiv.org/pdf/2505.01035v1)

§2–4 在同一 TOEFL11 的作文上让四个当时的模型分别用无、简化、完整 Rubric，对照人工评分的加权一致性与输入 token。三组模型简化与完整的差异未显著，不能当统计等效；Gemini 1.5 Flash 在更细规则时有反侧。没有跨领域、更新模型或 token 成本之外的服务指标；不由单一任务推导“提示词通常越少越好”。

### [Multi-Step Consistency](https://arxiv.org/html/2505.01049v1)

§3.2–3.5 的 consistency map 可从轨迹中间点跳到另一个时间，计算界依 score 误差和蒸馏逼近。非平滑目标仍需在正的截断噪声时间处理更严格的步长约束并承担维度项；理论步数、训练得到此映射和真实模型每步耗时须分开，不转成部署倍率。

### [Retrial-Augmented Learning](https://arxiv.org/html/2505.01073v1)

§3 与 Appendix A 把假说、来自前后状态的验证片段和综合经验分库，先积累约定数量的检索验证片段，再生成可供后来决策读取的经验；阈值不证明片段独立或正确。§4.1 比较即时反思，最后一个任务的胜率更低，且最佳回合与固定 25 轮结果不是同一口径。整个证据限 StarCraft II 生态的 LLM-PySC2／LLM-SMAC 仿真任务，不能授权无人监督的持久写入或保证独立验证。

### [FedOA](https://arxiv.org/html/2505.01075v1)

§3–4 用聚合的全局模型提供特征距离正则，让客户端适配器在个性化时不直接抛弃共享表征；它依赖聚合和分布假设，不把 OOD 分析结果理解为本地隐私证明。§5 比较模型/测集、距离函数和正则权重，证明范围不等任意客户端漂移或异构企业部署，本窗仅留有限分支。

### [Layer-wise Memory for Sequential Image Editing](https://arxiv.org/html/2505.01079v1)

§3 的层内记忆保存既有编辑的 latent 与各自 prompt，用背景一致性约束和不同查询使按次序加的物体不过度互相覆盖。§4–5 的多轮编辑评测和 Appendix B 的资源对照还需为随着轮数增长的常驻历史与计算付费；粗遮罩不保证所有区域严格不变。不给出跨生成器安全编辑或服务速度结论。

### [异步 Pipeline Nesterov](https://arxiv.org/html/2505.01099v1)

§3.1 在参数空间 look-ahead，另对延迟梯度折扣。保留 stash 的前后向一致与 §3.2 不 stash 的错配分支；§5.6 去掉折扣只在给定模型、stage 和配置下验证反侧。固定延迟的确定性凸光滑理论不覆盖实际 NAdam 训练。[Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md)已区分优化器纠偏、权重版本和内存账，不把该变体当替代方案的通用保证。

### [MateICL](https://arxiv.org/html/2505.01110v1)

§3 独立处理多个窗口，调整查询方向的权重，避免随样例增加统一稀释。§5 的分类和阅读对照有依模型、窗口数和额外计算的变化，限制节明确具有先后依赖的输入并不适合这样分块。作为窗口不可互见的条件分支，不写为任意长上下文替代。

### [语言模型 Steering 的局限](https://arxiv.org/pdf/2505.01162v1)

§2–4 以单个 GPT-2 XL 的隐藏层干预和三个情景的输出对照检查局部取向，§4/Table 2 的反侧包括转移话题、保留偏差与叙述不一致。主要是作者定性案例，缺隔离提示复杂度的单变量对照和可泛化的人群效应；不能因某个提示行为改善就把该向量当成稳定控制合同，也不证明控制向量整体无效。

### [CaGR-RAG](https://arxiv.org/html/2505.01164v1)

§3 用各请求已有的 IVF 簇集合估计重叠，分组不替换每条查询的探测集合；组末预取下一组首个请求的簇。§4 的单机 SSD、合成批次和编码到 top-k 延迟不包含真实入队、重排等待或生成；Fig.8 的高重叠阈值组几乎没有看到预取差额，文章把小组导致的驱逐作为解释，而非一个普适阈值。Ch76 先前侧重读出的向量怎样被共享，本项定点加深以解释可在读盘前按需求重排；已独立复核落盘和邻段。不宣称在线吞吐、尾延迟或最终回答质量收益。

### [Initial/Terminal Velocity Matching](https://arxiv.org/html/2505.01169v1)

§4 在双时间流映射上分别约束近起点的瞬时／平均速度和近终点的一致性，以 EMA 目标降低训练目标变化。§5 的多数设置单个初始项已足够，最优 EMA 衰减也依数据而变；少步 student/teacher 对照不许将两项或特定 EMA 写为通用必要条件。

### [FreePCA](https://arxiv.org/html/2505.01172v1)

§3–4 在短时与长时特征的 PCA 空间作相似性选择和渐进融合，并重用噪声均值以减少片间漂移。§5.3 对比无 PCA、随机选择和直接重用；§5.1 的给定长视频对照中耗时也有变慢的一侧。免训练不等于无在线代价，不证明外观运动在一般数据上线性可分。

### [Conditional OT Visuomotor Policy](https://arxiv.org/html/2505.01179v1)

§2 不在整批动作上做无条件耦合，先按条件接近度配对，减少不同输入条件下轨迹的冲突。§3 对照显示少量聚类会接近无条件的退化路径；模拟和 KUKA 三任务仅支持对应低 NFE 工作点。保持评估控制频率、成功率和动作多样性独立，不称经安全或泛化验证。

### [CAV-MAE Sync](https://arxiv.org/html/2505.01237v1)

§3 将音频保留成随帧变化的序列，并给跨模态对比和掩码重构分别读出的表征。§4.4 逐步增加训练 batch、取样帧和改变读取机制，只有对应控制可以支持单因素判断。AudioSet、VGG Sound 上的结果不确立视频推理或任意音画同步。

### [ViSA-Flow](https://arxiv.org/html/2505.01288v1)

§3 把手和物体的识别、追踪得到的时序动作流作为两阶段的同类输入，再用机器人数据适应实际动作。§4 比较 CALVIN 及几项真实任务；§5 未明确建模三维和接触，视觉前端误差也可传入策略。该证据不支持由人类视频直接得到精密物理能力。

### [BalancEdit](https://arxiv.org/html/2505.01343v1)

§3 将局部事实编辑保存在可检索的 codebook，利用正负实例标定影响范围；主模型权重未改变。§4 将顺序编辑、通用性和局部性分开评测，§5 明示跨层查询开销及多跳匹配困难。只承认版本内显式编辑状态的取舍，不说已获得无遗忘的参数知识纠错。

### [扩散 Guidance 的平均质量边界](https://arxiv.org/html/2505.01382v1)

§3 Theorem 1 在连续逆 SDE、精确条件和非条件 score、正指导强度的条件下，所列时间区间内分类器后验倒数的期望随逆过程不增；不等于提高指导强度会单调改善结果，也不是逐点或人类偏好保证。离散误差和实际学习到的分类器另算，不用该代理替换 Ch24 的质量和多样性论证。

### [CATransformers](https://arxiv.org/html/2505.01386v1)

§3–5 联合搜索模型和加速器，制造摊销会令总碳较小的构型不等于单推理能耗最低；算力约束收紧时两种排序也可能接近。22nm、三年使用期、固定推理频率与地区电网是估算前提，结果并非测得的实际部署足迹。当前仅为模型／硬件共同设目标的受限实验。

### [iTUP：视觉语言模型驱动的具身工具使用](https://arxiv.org/html/2505.01399v1)

§3–4 分别对照视觉语言模型的目标选择、轨迹规划和真实接触条件下的动作可行性；语义选择正确并不能使动作自然成立。§6 列出遮挡、估计错误和没有完整碰撞检查的限制。只采 exact v1 的实验分工，不用后来修订的成功率，也不把少数真实任务写成硬件或人身安全保证。

### [VidStamp](https://arxiv.org/html/2505.01406v1)

§III-B/C 和 §IV–V 先训练帧级编码再校正时间一致性，分别评价检测到水印与定位时序破坏，作者对 SVD 的 image-to-video 实验有有限的比较管线和扰动集，不能合称通用 T2V 验证。§VI–VII 说明方法要求改生成器 decoder、需要额外训练；不保证面向黑盒或未知情况的溯源可靠性。只保留防御性评价边界。

### [GENMO](https://arxiv.org/html/2505.01425v1)

§3 根据条件挑选目标：视频、2D 骨架等强条件用回归估计和生成两种训练模式；抽象文本与音乐仅用生成模式。仅有二维数据时，估计模式生成伪 3D 动作作为生成训练输入，加噪后以二维重投影误差监督。§4 在估计与生成上使用不同评测；遮挡下的实验不保证任意观察条件严格满足，也不外推机械臂接触或全部具身能力。

## 5. 缺口与下一步

- 本窗终态保留项：未恢复的历史官方条目切片见 §2，只在相应来源的当期原始目录或具名原件到达时定点重开；腾讯混元仍受既有访问停止约束。均不用于正面证据、Books、性能保证或无遗漏断言。
- 本窗终态保留项：[MxMoE 作者目录](https://seed.bytedance.com/en/public_papers/mxmoe-mixed-precision-quantization-for-moe-with-accuracy-and-performance-co-design)只有 5 月 5 日摘要，正文所链 v1 到 5 月 9 日才提交。能证明 05-05 可访问的正文或作者公开快照到达时只重开这一家族。另有 [MoSAM](https://arxiv.org/abs/2505.00739v1)、[Zoomer](https://arxiv.org/abs/2505.00742v1)和 [MT2IE](https://arxiv.org/abs/2505.00759v1)在潜在贡献层有边界，但现有 v1 提交及官方登记之界跨日，需同期直接公告或可靠的同版公开证据才能归入本窗。三个原件不用于本窗正面证据或 Books。

## 6. 复核

复核者：`/root/may06_check`（非本日报作者）

结论：通过

逐个复算 30 个精确 v1 的联合日期，复查所有候选的准入、必要证据、分数和 Books 去向；纠正了水印生成器范围、steering 比较对象、动作生成条件和 RAL 仿真范围。分层抽查历史机构目录、范围外应用、局部 benchmark 与只具框架概念的排除项，确认没有把宽列表升级为候选；不把抽查写成全量复验或复现。ICQuant 与 CaGR-RAG 的实际落盘、所在章节和两侧论证均作写后复读。其余未恢复来源和跨日材料只在 §5 保留，不支持全源无遗漏结论。
