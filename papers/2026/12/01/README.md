# Daily Research — 2026-12-01

**规范：** V3
**窗口：** 2026-11-30 ～ 2026-11-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-01T09:04:10+08:00

## 1. 结论

节后 arXiv 公告归北京时间 11 月 30 日。12 个分类的列表包含重复、修订和项目外条目，未按宽列表大小建立候选池。保留并完成证据审阅 **44 个家族**：arXiv 首次公告 33 个、重要修订 7 个，机构与独立评价 4 个。32 项做标准审阅；其余 12 项因达到深入门槛或涉及重要版本、纠错而加深。星期二没有到期 Weekly。

本窗把三个可复用的设计区别写入书稿：**Ch31** 逐位对齐不一定要求相同并行布局；**Ch54** 总缓存容量相同，按类分配仍会改变有效留存时间；**Ch14** mask 只挡直接读取，也要查量化准备是否读到未来。各章保留旧路线与适用条件。其余结果不外推为生产性能、全局正确性或部署承诺。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)可见上沿 11-24 至 11-20，点查[开发者更新](https://developers.openai.com/api/docs/changelog)近端。 | 已检查 | 未见本窗新研究机制。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)和 [News](https://www.anthropic.com/news)检查 11-30 邻接卡；点核负责人 11-30 公开说明。 | 已检查 | 防御披露未作为可迁移机制；12-01 公告窗外。 |
| SRC-GOOGLE-AI | [Google Research 11 月目录](https://research.google/blog/2026/11/)上沿 11-30→11-25；[DeepMind 新闻](https://deepmind.google/blog/)和[论文目录](https://research.google/pubs/)的公开入口。 | 受阻 | 当天气候卡超出项目范围；日级论文目录不完整，指定材料保持停查。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)可核 11-09→11-06 的研究卡，[旧 FAIR 目录](https://ai.meta.com/research/publications/)不可用。 | 受阻 | 可读卡片不替代正式日级目录。 |
| SRC-QWEN | [研究入口](https://qwenlm.github.io/)重定向；[首页](https://qwen.ai/home)公开研究卡 11-16→09-20，[Cloud 变更](https://docs.qwencloud.com/changelog/models)近端；[Code Atom](https://github.com/QwenLM/qwen-code/releases.atom)与具名稳定版、nightly。 | 受阻 | 研究页未形成可确认的完整日级目录；Code 当窗事件可核。 |
| SRC-DEEPSEEK | [官方新闻切片](https://deepseek.com/en/news/)和 [API 更新](https://api-docs.deepseek.com/updates/)未发现本窗技术事件。 | 受阻 | 主站请求返回限流，公开切片未证明完整的机构日级目录。 |
| SRC-MOONSHOT | [研究博客](https://www.kimi.com/en/blog/)上沿 10-24→07-16，[平台博客](https://platform.kimi.com/blog)近端，[Code Atom](https://github.com/MoonshotAI/kimi-code/releases.atom)和 c90910b→1bf92ea 精确差额。 | 已检查 | SDK/CLI 标签不代表 Desktop CDN 已交付。 |
| SRC-TENCENT-HUNYUAN | 按既有停查边界，不访问该组或替代路径。 | 受阻 | 不是零命中。 |
| SRC-ZAI | [Research「全部」](https://www.zhipuai.cn/zh/research)可见 11-22 GLM5.4→08-26，[正式发布说明](https://docs.z.ai/release-notes/new-released)点查近端。 | 已检查 | 不由 CMS 编辑日期推新模型。 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers)可见 11-14→11-08，[研究首页](https://seed.bytedance.com/en/research)及 [VeOmni](https://github.com/ByteDance-Seed/VeOmni/releases.atom)至 0.1.14（11-26）。 | 已检查 | 学科暂停范围和旧置顶不计入。 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)首批 11-11→11-09，[ERNIE 发行列表](https://github.com/PaddlePaddle/ERNIE/releases.atom)最近可见 4.5 为旧版。 | 已检查 | 未见本窗新披露。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)公开卡，[MiMo-Code Atom](https://github.com/XiaomiMiMo/MiMo-Code/releases.atom)到 v0.1.18（11-27）。 | 已检查 | 无日期卡片不支持全站完整性判断。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)至 11-26→11-11，[中文博客](https://www.minimaxi.com/blog)至 11-28→11-24，[Agent 技术博客](https://code.minimax.io/docs/techblog)至 11-17。 | 已检查 | 站点重渲染、置顶和旧内容不计为新技术事件。 |
| SRC-ARXIV | [11-30 批次与停止依据](../_sources/daily-20261201/DISCOVERY.md)：12 类核对 New/Cross/Replacement，宽类按 ROADMAP 主题和同义表达切片，跨类按家族去重。 | 已检查 | 不等于全学科逐篇筛选；DataCite 只辅助锚定日期。 |
| SRC-METR | 因固定研究任务的评价合同触发，点查[当日研究原文](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/)方法、结果及必要附录，未重扫周频目录。 | 已检查 | 随机化不覆盖所有对照。 |
| 补检：[公开日期检索](https://www.google.com/search?q=2026-11-30+LLM+AI+system+research) | [两条日期查询及具体回查](../_sources/daily-20261201/DISCOVERY.md)仅首批结果；不采用聚合站时间和机构名单作发表证据。 | 已检查 | 无法证明搜索索引或外部网站无遗漏。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [We Must Pace the Frontier II](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) | 2026-11-30 | 区分训练启动条件与新模型进入下一轮能力研发的资格；2+2+1=5。 | 标准完成 | 仅报告：企业自述的试验承诺，不提供效果证据。 |
| [Qwen Code v0.29.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.1) | 2026-11-30 | 重要修订：前日认领机制的正式发布，新增客户端、持久恢复视图与丢响应的有界实证，不重复评分。 | 深入完成 | 仅报告：精确版本和故障实验，不扩大 Ch84 的已知授权边界。 |
| [Kimi Code Desktop canary 1bf92ea](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.6.0-canary.20261130105144-1bf92ea) | 2026-11-30 | 重要修订：区分恢复时事件到达顺序和模型调用顺序，不重复评分。 | 深入完成 | 仅报告：单一预发行实现；Ch84 的持久日志与投影视图分责保持。 |
| [Unimatch：RL 训练与生成的逐位对齐](https://arxiv.org/html/2611.37869v1) | 2026-11-30 | 不同并行布局仍可消掉不一致的归约路径；3+2+2=7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 数值执行身份](../../../../books/part-04-training-system/31-rlhf.md#traininginference-mismatch-也可能来自-numerical-execution-identity) |
| [Barter：Agent 推理中的准入与 KV 处置](https://arxiv.org/html/2611.36233v1) | 2026-11-30 | 联合比较推进工作流的价值与回收尾部 KV 的代价；2+2+2=6 | 标准完成 | 仅报告：当前 replay 给出调度分布反例，不替代 Ch56 真实多轮回放。 |
| [Headway：拆分推理的流水线空洞](https://arxiv.org/html/2611.36722v1) | 2026-11-30 | 分层、微批、分块和草稿长度要按交接瓶颈协同；2+2+2=6 | 标准完成 | 仅报告：Ch55–56 已分离传输、排队与微批；未证固定旋钮可跨硬件推广。 |
| [Pacemaker：以可交付的 GRPO 完整组计量](https://arxiv.org/html/2611.37166v1) | 2026-11-30 | 组到齐而非 token 率才表示 trainer 有工作；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) 的完整组准入与分段 overlap。 |
| [Ambar：暂停 Agent 的主机内存驻留](https://arxiv.org/html/2611.35212v1) | 2026-11-30 | 等待窗口中的页迁移可提高共存密度，也可能抬高恢复尾延迟；2+2+2=6 | 标准完成 | 仅报告：`AGENT-PLATFORM` 的生命周期分责不变；保留新的主机实现案例。 |
| [ZenAttention：流式视频的 KV 精度反馈](https://arxiv.org/html/2611.35314v1) | 2026-11-30 | 缓存误差会成为未来帧的条件，单块失真不等长程质量；2+2+2=6 | 标准完成 | 仅报告：固定头尺寸和 Blackwell 实现，不改变跨模型量化建议。 |
| [SmolVLA：请求时延与完整 episode](https://arxiv.org/html/2611.36267v1) | 2026-11-30 | 端侧模型压缩节省内存却可能慢；单请求占比不能替代控制周期；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 已分策略、执行、反馈时钟。 |
| [静态 NPU 图中的树式推测解码](https://arxiv.org/html/2611.35587v1) | 2026-11-30 | 将下一轮 KV 修复折进固定图，并分离数值漂移与树算法错误；3+2+2=7 | 深入完成 | 仅报告：特定 SDK/固定图的局部工程路线；Ch48 的等价条件不变。 |
| [Visual KV pruning：相同准确率下的行为漂移](https://arxiv.org/html/2611.37419v1) | 2026-11-30 | 同一题对错互换会被聚合精度掩盖；2+2+2=6 | 标准完成 | 仅报告：Ch45 的同前缀配对与独立质量检查不变，增加视觉反例。 |
| [Memory-Aware Scheduling of Large Task Graphs](https://arxiv.org/html/2611.36304v1) | 2026-11-30 | 编译器计划与执行事件共同保证模型内的存活预算；2+2+2=6 | 标准完成 | 仅报告：现有训练编译/运行时职责不变，忽略 allocator 的证明不移作部署保证。 |
| [Multi-LoRA 系统的基线身份](https://arxiv.org/html/2611.35270v1) | 2026-11-30 | 同名基线至少对应五种真实执行路径，横向速度数不可直接排名；2+2+2=6 | 标准完成 | 仅报告：Ch66 已要求记录执行合同；新增是多适配器证据分类。 |
| [More Informed Teachers, Less Reliable Supervision](https://arxiv.org/html/2611.36826v1) | 2026-11-30 | 教师选对答案的能力和在同一答案上的 token credit 不同；2+2+2=6 | 标准完成 | 仅报告：Ch29 已拆目标、路径和权重；此为附加信息改善选择却损局部梯度的实证。 |
| [On-Policy Self-Distillation Does Not Require Verified Privileged Information](https://arxiv.org/html/2611.35936v1) | 2026-11-30 | 同题专家轨迹即使答案错，对自蒸馏与直接 SFT 的影响不相同；2+1+2=5 | 标准完成 | 仅报告：不能取消训练验证，局部数学结果不作一般规则。 |
| [Which Signal Should Select a Compressed LLM?](https://arxiv.org/html/2611.35558v1) | 2026-11-30 | 恢复前 calibration KL 可粗筛，却可能错排最终的强候选；2+1+2=5 | 标准完成 | 仅报告：真实恢复排序与成本取舍，不建立所有模型的压缩准则。 |
| [Scaling Laws for LLM Memory Sparsity](https://arxiv.org/html/2611.37471v1) | 2026-11-30 | 不同的计算与容量约束会改变 dense、MoE 和 PKM 的适用次序；2+2+2=6 | 标准完成 | 仅报告：Ch21 的总量与活跃参数职责不变，不采用统一稀疏率。 |
| [Rectifying Latent Dynamics inside Looped Transformers](https://arxiv.org/html/2611.37814v1) | 2026-11-30 | 共享参数不阻止逐步状态漂移，控制深度信号与残差大小可分别干预；2+1+2=5 | 标准完成 | 仅报告：受模型与任务限制的深度分支，不改 Ch17 通用机制。 |
| [Self-Regression-Test](https://arxiv.org/html/2611.36802v1) | 2026-11-30 | Skill 的持久回归测试是独立状态，不等于重复修复或多花 token；2+2+2=6 | 标准完成 | 仅报告：Ch81 已分 Skill、运行状态及候选验收；局部测试不证明组合提交安全。 |
| [Recall or Recheck?](https://arxiv.org/html/2611.37136v1) | 2026-11-30 | 历史记忆和当前应用状态回答不同问题，适合做两源隔离消融；2+2+2=6 | 标准完成 | 仅报告：Ch77 已分来源、留存与检索；合成环境不证真实使用体验。 |
| [Lightweight Tool Probing](https://arxiv.org/html/2611.36974v1) | 2026-11-30 | 冻结的返回示例启发 schema，实际执行仍消费当前字段身份；2+2+2=6 | 标准完成 | 仅报告：Ch78 的接口与 live receipt 分工不改，把预探查成本计入。 |
| [A Single Pass Captures the Gain of Document Assessment in RAG](https://arxiv.org/html/2611.37839v1) | 2026-11-30 | 固定证据集合时，重复同指令往往不等证据增量；2+2+2=6 | 标准完成 | 仅报告：Ch76 已区分证据实际交付和排序，本例是短答条件。 |
| [ClawShiftBench](https://arxiv.org/html/2611.35510v1) | 2026-11-30 | 任务和 checker 相同也不能让不同 harness 的模型排序自动迁移；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 绑定 harness 和依赖图。 |
| [The Cost of Failure](https://arxiv.org/html/2611.35727v1) | 2026-11-30 | 失败记录应保留作证据，但把失败全文塞回工作上下文可能有额外代价；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md) 分工作上下文与证明留存。 |
| [Beyond Sharpening](https://arxiv.org/html/2611.37158v1) | 2026-11-30 | 正确率与同答概率是不同目标，正确在少数时更一致可能更错；2+2+2=6 | 标准完成 | 仅报告：分解与实测诊断有用，PSPO 新目标没有真实 LM 训练证据。 |
| [Spontaneous Reasoning Reorders Gains from Chain-of-Thought](https://arxiv.org/html/2611.37660v1) | 2026-11-30 | 比较 CoT 增益时区分自行展开的短答要求与被强制截断的基线；2+2+2=6 | 标准完成 | 仅报告：Ch66 的对照合同不改，不能声称观测到模型无内部推理。 |
| [Token-Level Credit Assignment via In-Context Value Learning](https://arxiv.org/html/2611.35388v1) | 2026-11-30 | 给 critic 其它同题轨迹而不泄漏目标轨迹后缀；2+2+2=6 | 标准完成 | 仅报告：Ch32 的训练 critic 与动作执行分工不改，局部轨迹成本账需另算。 |
| [UniCoRn：压缩、重排与动态检索的分层评估](https://arxiv.org/html/2611.35302v1) | 2026-11-30 | 带金证据的固定池只回答证据消费，不能签发在线召回；2+2+2=6 | 标准完成 | 仅报告：Ch76 的证据交付与消费分账不变，保留回归夹具。 |
| [FINDER：检索失败后的阶段化修正](https://arxiv.org/html/2611.35455v1) | 2026-11-30 | 用真实 retriever 反馈和成败差分约束下一阶段，不只贴失败标签；2+1+2=5 | 标准完成 | 仅报告：单 benchmark 的纠错分支，不替代 Ch80 的独立修正验证。 |
| [Improving Hit Ratios in LLM Serving：WAQ-LRU v2](https://arxiv.org/html/2609.02027v2) | 2026-11-30 | 重要修订：同容量从描述统一 LRU 转向独立子池配额；见[原日报](../../09/03/README.md)，不重复评分 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 KV 容量](../../../../books/part-05-inference-system/54-gpu-memory.md#kv-cache-为什么改变推理显存) |
| [ResBM v2](https://arxiv.org/html/2604.11947v2) | 2026-11-30 | 重要修订：将 identity 限于通信子空间并补齐匹配比较；见[原日报](../../04/15/README.md)，不重复评分 | 深入完成 | 仅报告：旧版未入书，Ch38 低带宽设计继续按预算验证。 |
| [PACE v2](https://arxiv.org/html/2611.10240v2) | 2026-11-30 | 重要修订：声明的上游实现与实验 overlay 不等；见[原日报](../../11/11/README.md)，不重复评分 | 深入完成 | 仅报告：作者状态声明不替代验证上游发布。 |
| [Cognitive Decision Routing v2](https://arxiv.org/html/2508.16636v2) | 2026-11-30 | 重要修订（纠错）：v1 旧计算节省与专业任务结论被作者撤回；见[原日报](../../../2025/08/27/README.md)，不重复评分 | 深入完成 | 仅报告：旧日报未将受撤结论写入书稿，不另改旧候选日期。 |
| [Conversation Autocorrelation v2](https://arxiv.org/html/2604.14414v2) | 2026-11-30 | 重要修订（纠错）：配对、缺值、样本人数及显著检查分母改正；见[原日报](../../04/17/README.md)，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 不以旧人数定义聚类原则。 |
| [Search-Order Breadth v2](https://arxiv.org/html/2611.25916v2) | 2026-11-30 | 重要修订：加入两受测模型及新结构类；[v1](https://arxiv.org/html/2611.25916v1)只是公开版本基线，仓库无旧分，本次不重复评分 | 深入完成 | 仅报告：不把可选解的行为顺序当模型内部搜索轨迹。 |
| [Constrained Decoding of Diffusion LLMs v2](https://arxiv.org/html/2508.10111v2) | 2026-11-30 | 重要修订：新增 DINGO 同约束评价比较；见[原日报](../../../2025/08/16/README.md)，不重复评分 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) 的扩散约束与核验职责不变。 |
| [RebaseKV：近似首段与精确缓存交接](https://arxiv.org/html/2611.35764v1) | 2026-11-30 | 换角色时重叠精确 prefill，随后把已生成前缀重放到精确缓存；2+2+2=6 | 标准完成 | 仅报告：属于短前缀近似，不替代 Ch45 状态身份或 Ch48 精确核验。 |
| [cuDNN Linear Attention](https://arxiv.org/html/2611.36424v1) | 2026-11-30 | 常驻递推状态并按占用率改变切分；2+2+2=6 | 标准完成 | 仅报告：训练核特定代际实现，不将相对核吞吐写成长程训练或服务收益。 |
| [PocketRL](https://arxiv.org/html/2611.37942v1) | 2026-11-30 | 投影优化器状态并保留量化舍入余量，可减少常驻显存；2+2+2=6 | 标准完成 | 仅报告：单卡受限 RLVR 对照，不替换 Ch31/Ch33 的一般流程。 |
| [A Masked Future Is Not a Hidden Future：Causal MXFP8](https://arxiv.org/html/2611.36044v1) | 2026-11-30 | 共享量化 scale 可让被遮未来值改变可见值；3+2+2=7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14 掩码边界](../../../../books/part-02-model/14-self-attention.md#mask-定义哪些边可以存在)。 |
| [When, Which, and What to Fork](https://arxiv.org/html/2611.35172v1) | 2026-11-30 | 固定活跃并发时，仍需分别决定何时放行和从什么工作快照起跑；2+2+2=6 | 标准完成 | 仅报告：受限单引擎实验，不能推出通用分叉或外部副作用处理。 |
| [The Content–Geometry Tradeoff in World Models](https://arxiv.org/html/2611.35007v1) | 2026-11-30 | 约束 latent 的防塌缩与时间先验会选掉不同任务信息；2+1+2=5 | 标准完成 | 仅报告：Ch25 已分任务状态和可规划几何；此处是有限仿真目标比较。 |
| [Measuring AI Uplift on a Fixed Research Task](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/) | 2026-11-30 | 同一质量约束下分账人工活跃时间、计算和工作交付；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 固定结果质量、时间与资源口径 |

## 4. 证据与知识整合

### [We Must Pace the Frontier II](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)

原文 `time` 日期字段为 11-30。“从 11 月延后至 1 月”是 Anthropic 自述的下一代**预训练启动**条件；另一条是对训练完成的前沿模型试行 14 天内不用于后续能力研发。它不是一律延后公开发布 14 天，也不是文中讨论的外部监管方案。两个 Gate 按对象与时间分别记账，不能互相替代；尚无执行审计、独立衡量或风险降低的证据。此例留在报告。

### [Qwen Code v0.29.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.1)

稳定版 `published_at=2026-11-29T17:43:37Z`，北京时间 11-30。与[前日 nightly](../../11/30/README.md)的[精确比较](https://github.com/QwenLM/qwen-code/compare/c66e3b5a...07d45cb)有 26 个前进提交；不是重报旧 PR 的首次公开。[#18626](https://github.com/QwenLM/qwen-code/pull/18626)接上 opt-in 的客户端容量轮询，短时认领会话仍须走 writer 授权；[#18641](https://github.com/QwenLM/qwen-code/pull/18641)让仍在进行的 turn 的恢复视图依赖持久控制面，避免暖副本与冷副本因本地状态而分歧，并不更换修复/settlement 逻辑。[#18640](https://github.com/QwenLM/qwen-code/pull/18640)的 MySQL 测试核 workspace 字节级身份在分页前生效，不证明外部数据源权限规则一律等价。

[#18650](https://github.com/QwenLM/qwen-code/pull/18650)是测试增量，不是单独的新机制：作者在本机 macOS/JDK21、共享 MySQL 的两 Java 副本和两实际 Harness 中验证了认领响应丢失后的原 epoch 再提供、同操作 ID 重复回答只结算一次、旧 writer 无法补写；未验证跨主机 broker、关闭的事件链路或生产流量。后续 nightly 属同家族，未把其发版标签重复记作一篇或更广的兼容承诺。Ch84 本已区分恢复位置和写入授权；这里记录本次正式交付及新增实验。

### [Kimi Code Desktop canary 1bf92ea](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.6.0-canary.20261130105144-1bf92ea)

GitHub 发布 `2026-11-30T11:00:14Z`，与较早 c90910b 的[差额](https://github.com/MoonshotAI/kimi-code/compare/c90910b...1bf92ea)共有 15 个提交。[#5659 的精确提交](https://github.com/MoonshotAI/kimi-code/commit/d0a3bbe172a048a38228a6f15fb0434481f17cb6)在 journal 存可选 `callIndex`；并发工具结果的物理写入可能因未执行/被拒调用而改变顺序，投影按模型调用顺序恢复同一批次，避免仅因重启重排上下文。旧记录缺索引及从步中间开始的回放仍依赖既有顺序，作者有聚焦测试而没有发版后的完整 E2E 结果。[#5481](https://github.com/MoonshotAI/kimi-code/commit/b31ad09c4fead200f583f520bdb2a2fe73fb7de0)另将 Tower 与 Plan/Swarm/Goal 的相斥做在状态转换处。菜单出现、安全授权、已执行副作用和 CDN GA 均不能从这些提交推出；较早的设置切换和本家族昨日基线不重新给分。

更长的精确版实验设置、原始数字和排除依据见 [模型/Agent 切片](../_sources/daily-20261201/ARXIV_ML.md)和[系统/多模态切片](../_sources/daily-20261201/ARXIV_SYSTEMS.md)。

### [Unimatch：RL 训练与生成的逐位对齐](https://arxiv.org/html/2611.37869v1)

§4–5、§7 与限制：完整输出 tile 后 gather，或固定绝对位置的浮点块、只对块间统计用有界定点归约。64 张 H20、两个 Qwen MoE，固定响应的运行时对照不等在线质量；只有 Qwen3-30B-A3B 有每完整条件一次 300 步对照，额外校正条件从第 200 步开始。显存、通信及罕见精度尾部仍付费，反向也不承诺逐位一致。已改写 Ch31 的一般性取舍，不声称任意 kernel、并行布局或训练可替换。

### [Barter：Agent 推理中的准入与 KV 处置](https://arxiv.org/html/2611.36233v1)

§III–V：同一决策同时处理进度收益与 KV 回收。RTX 3090、BF16 Llama-3.1-8B、固定缩短 SWE 轨迹；中长或变动等待改善 P90，短等待的低负载反而可能退化，CPU 调度成本也提高。不是自由运行的 Agent 正确率或通用延迟保证。

### [Headway：拆分推理的流水线空洞](https://arxiv.org/html/2611.36722v1)

§3–6：在单机 PCIe 多卡、两个受测 Qwen 配置、复用相同多轮轨迹下，组合调度改善吞吐，但平均首字延迟并非全面最优；不同实例并行配置的主要增量不同，不是一般的硬 SLO 证明。

### [Pacemaker：以可交付的 GRPO 完整组计量](https://arxiv.org/html/2611.37166v1)

§2–5、F9–12：优先结束快到齐的组，在物理 KV 水位下放行，按剩余 rollout 是否可被训练覆盖切资源。64 张 H200 上的 Ling-3.0-Flash 有同算法和迟延上限受控的长上下文训练对照；不把短窗最快倍率或单 workload 外推到收敛。

### [Ambar：暂停 Agent 的主机内存驻留](https://arxiv.org/html/2611.35212v1)

§3–5：预恢复热页、按缺页取冷页，实际工具执行与模型响应重放分开。CXL 机器对某压缩路径使用成本模拟；无跨硬件线上 SLA 或隔离保证。CPU 短任务密集时可预测窗口和收益会缩小。

### [ZenAttention：流式视频的 KV 精度反馈](https://arxiv.org/html/2611.35314v1)

§3–7：teacher-forced 与自由滚动分离局部失真和跨块累积；将较新帧保持较高精度，校正低精度读的系统偏差。RTX 5090 多个作者模型上局部改善，在短缓存、非 Attention 瓶颈及其它硬件不构成同等净收益。

### [SmolVLA：请求时延与完整 episode](https://arxiv.org/html/2611.36267v1)

§3–5、T3–4：Jetson Orin Nano 策略加 PC 模拟，LIBERO Spatial 每配置 50 episode。权重压缩设备内存可降、策略时延不一定降；策略占请求的大头，请求只占 episode 的一部分。deadline 是重放估计，非实体机器人实时验证。

### [静态 NPU 图中的树式推测解码](https://arxiv.org/html/2611.35587v1)

§3–7、T2/F4：32 行固定图容纳候选和修复，比较更快的线性基线而非只比朴素回放。ATOM+、Qwen3-4B/8B、FP16、单请求 greedy 120 个固定 GSM8K；树与线性输出有差异，受影响的 4B 题可在线性大图重现，不归咎树掩码或 KV 规则，不据此认证逐位或生产 SLO。

### [Visual KV pruning：相同准确率下的行为漂移](https://arxiv.org/html/2611.37419v1)

§3–4、T1–3 对 LLaVA-NeXT-Video-7B 的等帧数/等输入视觉缓存进行 greedy 剪枝，平均准确率变化小但许多单题输出改变。用共同前缀诊断不等同自由滚动；长度匹配的 dense 对照仍优于极低预算剪枝的描述反检索，不测试含 dense verifier 的原生 STD。

### [Memory-Aware Scheduling of Large Task Graphs](https://arxiv.org/html/2611.36304v1)

§3.1–3.2、§4.2：输出由生产者开始持有至最后消费者结束，以事件落实计划；返回解只在模型内可行，不保证总有解。Ascend/MindSpore 的受控模型对照和 Python 通用 DAG 的计划开销分开，不混作训练收益。

### [Multi-LoRA 系统的基线身份](https://arxiv.org/html/2611.35270v1)

§3–5：62 个系统按共同字段编码，27 项称基线为 vLLM，却包括原生多适配器、合并权重、底模等。分母因多条基线重合，且部分 artifact/流量不可查；研究未以统一工作负载重跑。

### [More Informed Teachers, Less Reliable Supervision](https://arxiv.org/html/2611.36826v1)

§3–5、A/B：同学生 rollout 由不同信息权限的教师重评；固定正确答案序列诊断，能将一部分梯度差移回选择对象，不能重建历史更新或保证少证据更优，另有相反题集。

### [On-Policy Self-Distillation Does Not Require Verified Privileged Information](https://arxiv.org/html/2611.35936v1)

§2–3、T1–3 改同题结尾及搭配错误题的对照。OPSD 局部更新相近而错误 SFT 退步；轨迹仍来自较强专家，不支持无条件采用未核证据。

### [Which Signal Should Select a Compressed LLM?](https://arxiv.org/html/2611.35558v1)

§3–6 固定恢复步数与候选，在两种 Qwen 尺寸比较代理与任务对照。部分早期任务信号比校准 KL 更能排序，但额外恢复不免费，固定步未达收敛，不等在线服务 SLO。

### [Scaling Laws for LLM Memory Sparsity](https://arxiv.org/html/2611.37471v1)

§3–5 的同家族多个停止点不是独立重复，受限外推比较容量/训练预算反转；特定带宽下的 roofline 是推算，不是手机、全模型或集群实测。

### [Rectifying Latent Dynamics inside Looped Transformers](https://arxiv.org/html/2611.37814v1)

§3–4 将显式深度和步幅控制施加到共享 block，关闭 early exit 后在两种递归模型/视觉分支比较。深度保留率相对自身基线，不是准确率百分点；不能保证无限加深有效。

### [Self-Regression-Test](https://arxiv.org/html/2611.36802v1)

§3–5、F/K/S 固定候选、种子及验证预算，比较持久保留与重建测试、是否修复。测试在多个 benchmark 保留旧行为，但降低近任务适配；错标签可能阻止有效修正，单 Skill 夹具不保证多 Skill 组合。

### [Recall or Recheck?](https://arxiv.org/html/2611.37136v1)

§2–4 的双语合成任务分只历史、只当前、已更新及两源联合，oracle 给记录区分留存与召回。历史源不能替代当前权限或环境真值；统一文本投影不能证明 UI 可无损抽取。

### [Lightweight Tool Probing](https://arxiv.org/html/2611.36974v1)

§3–5.7 对隔离探查形成示例库，固定数量和字符预算检索；示例不是现在的运行 ID 或授权。作者同题比较包括预置 token 成本，个别 SFT 模型反退，不能用版本间旧记录代替 live API。

### [A Single Pass Captures the Gain of Document Assessment in RAG](https://arxiv.org/html/2611.37839v1)

§3–6 固定候选、生成器和文档预算，再分开集合与摆放次序；重复调用未稳定改善。有些排序差异来自次序；按调用计费不等 token 或墙钟，也不约束多步重新检索。

### [ClawShiftBench](https://arxiv.org/html/2611.35510v1)

§3–5 实验固定任务、选中 skill、checker 和 seed，改变整套 exposure/runtime 后出现排序翻转。多组件同时变化，不能归因到单个工具；样本是受控构造而非真实使用总体。

### [The Cost of Failure](https://arxiv.org/html/2611.35727v1)

§3–5 先识别失败自然相关性，再固定状态、turn、token 与后续预算插入失败或中性回合。局部内容效应不支持删除失败日志，去除令牌还改变可用预算，执行成功奖励权重也不可全局固定。

### [Beyond Sharpening](https://arxiv.org/html/2611.37158v1)

§2–4、6–7：按答案等价类分离标签相关项与同答概率，实测 GRPO 多在可挽回层变化；新校正在共享参数仿真中测试，不冒充真实模型优化、稳定性或成本结论。

### [Spontaneous Reasoning Reorders Gains from Chain-of-Thought](https://arxiv.org/html/2611.37660v1)

Results/Methods/S5/S14：同题使用两种基准，一种请求简答却允许自然展开，一种修改起始上下文/停止条件；增益排序可反转。结论受模板、模型输出及 evaluator 影响。

### [Token-Level Credit Assignment via In-Context Value Learning](https://arxiv.org/html/2611.35388v1)

§4–7：用重复分支的回报估计参考价值，并非无噪真值。critic 离线预训、检索/构造辅助轨迹和更长输入都要计入，不冒充总预算相同或真实 Agent 验证。

### [UniCoRn：压缩、重排与动态检索的分层评估](https://arxiv.org/html/2611.35302v1)

§3–6 把无检索诊断、固定池和动态检索分开，前两者不是线上总体。补齐漏掉的金证据是归因对照；跨档任务与消费者不一致，不能做单因果估计。

### [FINDER：检索失败后的阶段化修正](https://arxiv.org/html/2611.35455v1)

§3–6 在同一检索协议下用冻结 policy 比较对照；标签来自辅助模型及已知成功参照。额外归因、轨迹和写库必须计费，搜索次数不增加不表示系统总成本不增加。

### [Improving Hit Ratios in LLM Serving：WAQ-LRU v2](https://arxiv.org/html/2609.02027v2)

§5 定理 2–3：以统一池的隐式分配设配额，可恢复相同的总极限块命中率；优化后弱改善仅属独立不共享的类、固定总容量及比例缩放近似。§6.3 在 Qwen3-32B、vLLM/P-D/Mooncake、8 张 Ascend 910B2 及 5,000 条混合重放对照固定配额，输出只生成一个 token，关闭 CPU KV；报告收益只属作者场景，不支持 P99、goodput、每类都改善或线上漂移下保证。书稿保留统一池与同分母验收。

### [ResBM v2](https://arxiv.org/html/2604.11947v2)

§3.3 改成整条路径的最小维数决定 rank，原 2→1→2 反例仍表明不是端点全空间 identity。§4 和 C–F 增加训练配方、上下文/stage 与带宽对照；限速下的大倍率分母本身受限，不是全模型或公网上普遍结论。

### [PACE v2](https://arxiv.org/html/2611.10240v2)

摘要、§3.5 和代码说明：作者限定 upstream 为 plan-aware retention 与 bounded positions，tiered rehydration 不在其内；论文中的受测 overlay 不因此成为公开版本或线上支持证据。

### [Cognitive Decision Routing v2](https://arxiv.org/html/2508.16636v2)

§4–6/8：以受控算术场景和固定初稿看短复核、加预算或重启，各干预有修复和破坏旧正确两种方向。v2 不支持旧专业任务与一般省算力声明；不把新版局部路由证据外推到整服务。

### [Conversation Autocorrelation v2](https://arxiv.org/html/2604.14414v2)

§4.3、§5.2、§6 按会话重抽样，样本中人数改为四，未经确认是 30/65 而非旧 34/81；不能当假阳性率。在其它公开语料结果明显不同，步内相关不直接推出跨会话依赖或统一的显著性校正方案。

### [Search-Order Breadth v2](https://arxiv.org/html/2611.25916v2)

§3–6/App. E 固定解集、控制输入/声明顺序，验证可召回并非默认的输出多样性；只数有效解、样本预算受限，模型训练制度与提示含混。只在适用条件内比较宽度。

### [Constrained Decoding of Diffusion LLMs v2](https://arxiv.org/html/2508.10111v2)

§4 与附录增加正则约束比较：匹配设置的语法、功能正确性相近，依赖的预处理和开销口径不同。它只对选定比较成立，不是新 CFG 算法、普遍端到端时延或无超时保证。

### [RebaseKV：近似首段与精确缓存交接](https://arxiv.org/html/2611.35764v1)

§3–6：旧角色缓存只用于短前缀；并发建立新角色精确缓存后，把已发出的 token 回放。后续状态精确只对该已接受前缀成立，不能追回已发错 token。两款 Qwen 的单卡、单 batch 对照支持局部 TTFT 路线，全乐观配置有质量损失；将格式决定路由到精确路径后未检出差异不是等价。额外同时驻留与背景争用需计费，未验多租户、Agent 实际工具或上线 SLO。

### [cuDNN Linear Attention](https://arxiv.org/html/2611.36424v1)

§4–6、§8：每个训练 pass 的常驻 kernel 将 FP32 递推态放片上，在低 batch×heads 区用卡内上下文并行或 value 维拆分提高 SM 利用；这两路已见于 FlashQLA，厂家增量还包括合并归一和门控正反向。GB200 的 tensor 对照按形状和是否存状态，非端到端训练、解码、实流 SLO；论文指出的仓库未另验各固定 release。

### [PocketRL](https://arxiv.org/html/2611.37942v1)

§2–3、附录 F：由激活拟合梯度子空间，换基时投影一阶矩；低位差额用于后续增量，训练与推理解复用权重。作者在 7B、一张 RTX 5090 及小组 RLVR 下达到容量边界，代码库对照有 GPU 数、优化器/layout 差别；不推出质量等同于密集训练或容量可线性推到任意模型。

### [A Masked Future Is Not a Hidden Future：Causal MXFP8](https://arxiv.org/html/2611.36044v1)

§2–5：固定 shape 仅干预未来后缀，沿 token 轴将多个位置共用 Value scale，会改变可见值的舍入，即使未来位置在显式 mask 后权重为零。完整块可共尺度，混有未来的边界块改用 token-local Value scale 并折入权重；反向改用解量化输入与保存的前向统计，替代反向不是量化前向的严格微分。Ch14 只采用 Value 在 mask 外引入未来依赖的反例及修正原理；不指定生产配置或通用算子性能。

### [When, Which, and What to Fork](https://arxiv.org/html/2611.35172v1)

§3–4、T1：由客户端限制同时运行数，follower 恢复不可变容器快照和对应历史，继承的步骤也扣原预算；未启动尝试按未解决计。固定活跃上限时，放行条件与继承状态组合可改善主案例的批次完成时间，在低压力任务和别的并发配置并不稳定。作者使用单 Qwen3-Coder-30B-A3B 推理实例及配对配置；不同部件的时间未单拆，不支持单由快照、缓存复用或更强独立性解释，也不保证真实副作用安全。

### [The Content–Geometry Tradeoff in World Models](https://arxiv.org/html/2611.35007v1)

§2–5：在不使用 stop-gradient 的目标中，对随机投影设方差下限而非只看坐标，再让一部分 latent 变化更慢并默认复制、预测残差。仿真中操控某些旋钮使高度更可读，却可能损伤以距离作代价的几何；只看探针或回报都会漏掉另一面。证据区分受控因子、仿真规划和真实部署，不为未见环境指定通用慢通道。

### [Measuring AI Uplift on a Fixed Research Task](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/)

11-30 官方日期。17 名开发者分配 Fable 5 或 Opus 4.6；分配后排除 3 名，主分析 14 人。固定受测训练优化任务用浮点容差检查最终权重，不等每项要求独立验收。参与者使用 4 张 H100 的 VM；8 小时指人工计时，工具等待暂停，日历历时为 5–9 天。时间对比的两项主区间跨过无差异；纯 Agent 用另一 harness 和预算，不等随机同底盘人机对照，无工资/有工资成本也不同。只确认该试验的评价合同，不证明生产率、全研究价值或风险变化。

## 5. 缺口与下一步

**本窗终态保留项：不用于正面证据、Books、无遗漏断言或性能、安全保证。仅在下列条件满足后定点重开。**

- Google/DeepMind 和 Meta/FAIR：需要 11-30 带公开日期的官方论文切片或具名版本。现有博客和年份目录只支持有限覆盖；保持指定 Google/OpenReview 家族停查，不寻找替代。
- Qwen 需要可完整核日期的 11-30 研究列表或原稿；DeepSeek 需要解除原目录限流、获得可验证日期的官方研究列表或原稿。取得后只补对应来源的研究差额，不重跑已核的 Code/API。
- 腾讯混元：只在用户解除停查后重新核官网「全部」的 11-30 主列表，不查镜像和替代入口。

## 6. 复核

复核者：`/root/dec01_audit`

结论：通过

独立复核核对 12 类的窗口与官方分组、33 个首发和 7 个替换家族，并对公告截点单独抽查精确 v1 和 DataCite 关联日期；另核 4 项机构或独立评价原件。初次切片交接漏掉四项，另有两项边界处置偏窄；复核后按本窗原件补入六项。逐项对照 44 个候选的证据和 Books 决定，排除项抽核 CL/CV 入口差额、OS 五项、教育应用及三种修订情形（正式发表说明、范围澄清、撤稿），不将抽检表述为全量题摘。Ch14、Ch31、Ch54 实际改动与两侧论证完成独立写后读回；Ch54 无关既有修改保留。

V3 接口校验、42 项窗口回归、本次 Markdown/本地链接和 `git diff --check` 通过，未复现实验或检验生产性能。定时运行没有另加跨模型复核。没有到期 Weekly 或未暂停的历史 Report 游标。
