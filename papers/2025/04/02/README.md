# Daily Research — 2025-04-02

**规范：** V3

**窗口：** 2025-04-01 ～ 2025-04-01

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T13:38:54+08:00

## 1. 结论

本窗 arXiv 原榜 795 New、87 Cross、542 Replacement 是发现范围，不是候选数。33 个新材料家族和 6 项重要修订留表；原公开日期不变。逐项独立复核后，PTQ benchmark v3 从候选改为有证据的排除：跨架构表旧版已有，实际新增项不足以改变采用判断。Quamba2 与 DyPRAG 各整合一处，实际写后通过；前者分开 SSM 的输入通道和状态组定标，后者分开共享驻留与请求期临时参数，不把局部实验外推为服务净收益。39 项证据、Books 处置及约定覆盖范围均通过整日独立终验。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [04-13 官方 Research Index 实际 dated cards](https://web.archive.org/web/20250413005102id_/https://openai.com/research/index/)中 04-02 PaperBench 紧接 03-25 4o 图像发布/系统卡，夹住本窗 | 已检查 | 只签该历史目录实际范围，04-06 非可读路由壳不作为证据，不纳入次日 PaperBench |
| SRC-ANTHROPIC | [04-04 官方 News 含 Research 卡](https://web.archive.org/web/20250404231652id_/https://www.anthropic.com/news) | 已检查 | 内嵌原始时间夹窗；专用 Research 捕获 503 |
| SRC-GOOGLE-AI | [DeepMind p3](https://deepmind.google/research/publications/page/3/)；[Google Research April](https://research.google/blog/2025/04/) | 已检查 | Snowplow 为普通 kernel 测试 |
| SRC-META-AI | [04-02 官方 Blog](https://web.archive.org/web/20250402050801id_/https://ai.meta.com/blog/)、[官方 Publications 第 9 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)，具名 Llama 4/FAIR | 已检查 | 只签可读片段；当前出版目录相邻卡为 04-04 和 03-30，不是完整历史存档 |
| SRC-QWEN | [官方 Blog p3](https://qwenlm.github.io/blog/page/3/) / [p2](https://qwenlm.github.io/blog/page/2/) | 已检查 | BJT 03-28 与 04-29 夹窗 |
| SRC-DEEPSEEK | [官方技术更新](https://api-docs.deepseek.com/updates/#date-2025-03-24) | 已检查 | 相邻 03-24、05-28；非全仓库 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 与 Kimi-VL 项目 | 已检查 | 03-03 技术报告与 04-07 价格更新夹窗 |
| SRC-TENCENT-HUNYUAN | 继承用户停查，未请求 | 受阻 | 用户明确恢复授权后重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、官方里程碑与属地原件 | 受阻 | AutoGLM 沉思 03-31；当期 Research 未恢复 |
| SRC-BYTEDANCE-SEED | [04-27 官方 Research](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research) 与作者原卡 | 已检查 | RoR-Bench 正式日标；AI for Science 已排 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/) 与官宣原件 | 受阻 | 已定点核 4.5/X1/Turbo 和免费入口；历史博客未恢复 |
| SRC-XIAOMI-MIMO | [官方仓](https://github.com/XiaomiMiMo/MiMo) 与首个推理家族对象 | 已检查 | 只查具名发布线 |
| SRC-MINIMAX | [官方 Research](https://www.minimax.io/blog)、中文研究、官方仓与 Agent Tech Blog | 受阻 | 具名后侧已查；历史 News 503 |
| SRC-ARXIV | [当日官方原榜](https://web.archive.org/web/20250401055524id_/https://arxiv.org/list/cs/new)、[主题与停止点](../_sources/daily-20250402/DISCOVERY.md#主题补检和停止点)、[精确修订](../_sources/daily-20250402/REVISIONS.md) | 已检查 | 不逐项闭宽榜；ORZ 日期另列 |
| SRC-OPENREVIEW | 对 PQCache 同名公开修订定点查 | 已检查 | 查询可达，命中为他文引用；公告与精确 v2 使用 arXiv 原件 |

详细查询、原始日期与限制见[来源日志](../_sources/daily-20250402/SOURCES.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ShieldAgent](https://arxiv.org/abs/2503.22738v1) | 2025-04-01 | 对行动轨迹做显式规则和工具证据核查；2 + 2 + 2 = 6，具名安全信号深入 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#always-on-guardrail-可以共享编码但不能共享最终-authority)，证据提案、规则漏选及 policy 放行分责 |
| [DiTFastAttnV2](https://arxiv.org/abs/2503.22796v1) | 2025-04-01 | 按图文联合注意力的 head 分配压缩及复用策略；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#current-step-adaptive-and-local-attention-support)，当步稀疏和跨去噪步旧输出分开验收 |
| [Quamba2](https://arxiv.org/abs/2503.22879v1) | 2025-04-01 | 选择性递推通道重排及分组量化，让多精度执行约束可分验证；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 §变换与 Scale](../../../../books/part-05-inference-system/49-tensorrt-llm.md#变换与-scale-范围不能独立于共享轴选择)，ConvRot 后区分 x 通道与 B/C 状态组；实际写后通过 |
| [Factored Agents](https://arxiv.org/abs/2503.22931v1) | 2025-04-01 | 分离多变上下文推理与静态工具格式记忆；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)，选择、结构化调用与真实执行分责 |
| [MoLE](https://arxiv.org/abs/2503.23100v1) | 2025-04-01 | 共享低维投影和专家特定变换，改变专家参数化；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#total-parameters-与-active-parameters) 的 MoBE 段，按投影类别将共享基、私有变换、原 down 与 active 成本分开 |
| [Cocktail](https://arxiv.org/abs/2503.23294v1) | 2025-04-01 | 将混精选位宽和执行从逐 token 改为分块；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，位置、压缩粒度、物理布局与消费口需共同验收 |
| [FindTheFlaws](https://arxiv.org/abs/2503.22989v1) | 2025-04-01 | 将整篇正确性与局部错误定位拆成两个独立评测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 多域定位对照 |
| [S2MoE](https://arxiv.org/abs/2503.23007v1) | 2025-04-01 | 不同专家消费原输入和受控扰动输入；2 + 2 + 1 = 5 | 标准完成 | 仅报告：Ch21 小规模对照 |
| [LiReF](https://arxiv.org/abs/2503.23084v1) | 2025-04-01 | 在已知题类和模型内检验方向干预；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 不用方向定因 |
| [PromptDistill](https://arxiv.org/abs/2503.23274v1) | 2025-04-01 | 浅层全读后裁掉后续层的部分 hidden，和 cache 截断分账；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-PREFILL` [Ch43 §永久裁剪](../../../../books/part-05-inference-system/43-prefill.md#永久裁剪省下后续工作也失去重新读取的机会)，浅层结果的复用与低层 KV 的未来读权限分开 |
| [Auditory Cognition](https://arxiv.org/abs/2503.23395v1) | 2025-04-01 | 给视为固定的音频输入分配不同测试时验证计算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch23 局部音频对照 |
| [SpeculativeETD](https://arxiv.org/abs/2503.23439v1) | 2025-04-01 | 端侧筛候选静音，服务侧判停顿与结束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch84 端侧、网络和误判取舍 |
| [三方 Turing 测试](https://arxiv.org/abs/2503.23674v1) | 2025-04-01 | 随机同场真假人比较，分离 persona 和招募群体；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 不当通用能力判断 |
| [STI-Bench](https://arxiv.org/abs/2503.23765v1) | 2025-04-01 | 视觉语义和精确时空量分列评测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25 不替真实控制 |
| [FlexiDepth](https://arxiv.org/abs/2503.23798v1) | 2025-04-01 | 逐 token 跳层时另处理后续 token 的 KV 资格；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch17 无端到端验证 |
| [Thinking Longer, Not Larger](https://arxiv.org/abs/2503.23803v1) | 2025-04-01 | 训练轨迹筛选与推理中间验证分别投入算力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch79 有限 SWE 对照 |
| [MVDRAM](https://arxiv.org/abs/2503.23817v1) | 2025-04-01 | 低位 GeMV 用片内编码和横向布局减少边界转置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 不外推硬件 |
| [OrchMLLM](https://arxiv.org/abs/2503.23830v1) | 2025-04-01 | 先采样再按模态子模块的计算负担分层重排 DP batch；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#长上下文训练负载不能只按-token-数均衡)，在原 step 内按算子实际成本重排 |
| [Hint-GRPO](https://arxiv.org/abs/2503.23905v1) | 2025-04-01 | 分别改善困难样本 rollout 正反馈及测试图像条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch33 区分提示与推理时成本 |
| [AirCache](https://arxiv.org/abs/2503.23956v1) | 2025-04-01 | 多模态稀疏 cache 用选择性观察点和分层容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch45 保存 prefill 反侧 |
| [Rethinking KV Cache Compression](https://arxiv.org/abs/2503.24000v1) | 2025-04-01 | 压缩改变实际输出长度，可能吃掉单步吞吐；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，SnapKV-D 段已要求同测完整输出和总时延 |
| [ReaLM](https://arxiv.org/abs/2503.24053v1) | 2025-04-01 | 按阶段和组件调可靠性检测，分开组件能耗及服务保证；2 + 2 + 2 = 6，可靠性信号深入 | 深入完成 | 仅报告：Ch49 测试环境不足以做部署证书 |
| [TransMamba](https://arxiv.org/abs/2503.24067v1) | 2025-04-01 | 同一架构跨预设转点切换 KV 与递推态；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch22 转点有差额，通用无损转换式未闭 |
| [Top-AFA](https://arxiv.org/abs/2503.24277v1) | 2025-04-01 | 从固定稀疏度改为按输入范数选择活跃 feature；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch5 表示诊断不授因果解释 |
| [SWIFT](https://arxiv.org/abs/2503.24320v1) | 2025-04-01 | 用多指标验证器选视频连续候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25 验证预算与世界状态边界 |
| [SQuat](https://arxiv.org/abs/2503.24358v1) | 2025-04-01 | 按观测 query 子空间校正 Key 的逐块量化残差；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#变换与-scale-范围不能独立于共享轴选择)，实际查询方向与误差预算分开验收 |
| [SEED-Bench-R1](https://arxiv.org/abs/2503.24376v1) | 2025-04-01 | 用跨环境和任务分层拆结果与解释质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch33 outcome 和过程分责 |
| [Aurelia](https://arxiv.org/abs/2503.23219v1) | 2025-04-01 | 运行期组织视听证据供目标模型消费，不更新权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 多视听支路费用 |
| [RoR-Bench / Seed](https://seed.bytedance.com/en/public_papers/recitation-over-reasoning-how-cutting-edge-language-models-can-fail-on-elementary-school-level-reasoning-problems) | 2025-04-01 | Seed 正式日标；近表面题、换解法的配对测试，辨别题设泛化和污染假说；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 非直接训练集证据 |
| [DAT](https://arxiv.org/abs/2503.23013v1) | 2025-04-01 | 按查询融合密/疏检索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch76 线上开销未闭 |
| [OpenDriveVLA](https://arxiv.org/abs/2503.23463v1) | 2025-04-01 | 对象/环境表示交轨迹消费者；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 开环非真实控制 |
| [RARE](https://arxiv.org/abs/2503.23513v1) | 2025-04-01 | 训练与测试都带外部可取证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch76 域内对照不证明无记忆 |
| [DyPRAG](https://arxiv.org/abs/2503.23895v1) | 2025-04-01 | 不持有每文档 adapter，改为临时预测更新；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 §参数化知识的边界](../../../../books/part-07-agent/76-rag.md#参数化知识的边界)，Poly-PRAG 共享池后区分新文档临时生成；实际写后通过 |
| [CARDS v2](https://arxiv.org/abs/2406.16306v2) | 2025-04-01 | 重要修订：概率接受和确定阈值对照；不重复评分 | 深入完成 | 仅报告：Ch20 回报与时延分账 |
| [PQCache v2](https://arxiv.org/abs/2407.12820v2) | 2025-04-01 | 重要修订：128K 及稀疏 prefill 兼容反证；不重复评分 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩索引与共享必须提交同一个-kv-identity)，producer 改写的状态不能靠 reader 复原 |
| [PortLLM v3](https://arxiv.org/abs/2410.10870v3) | 2025-04-01 | 重要修订：连续底座更新后的 patch 回归；不重复评分 | 深入完成 | 仅报告：Ch30 版本人口不可互借 |
| [DICE v2](https://arxiv.org/abs/2411.16786v2) | 2025-04-01 | 重要修订：10/20 步下并行陈旧状态差额；不重复评分 | 深入完成 | 仅报告：Ch24 不外推一般 SLO |
| [On-device Sora v2](https://arxiv.org/abs/2502.04363v2) | 2025-04-01 | 重要修订：LPL 的另一 rectified-flow 试点；不重复评分 | 深入完成 | 仅报告：Ch24 不能把附录计时移到手机 |
| [UI-R1 v2](https://arxiv.org/abs/2503.21620v2) | 2025-04-01 | 重要修订：为旧版 reasoning-tag 对照新增 ScreenSpot 三端分项图；不重复评分 | 深入完成 | 仅报告：Ch84 离线定位不认证执行 |

## 4. 证据与知识整合

[首批正式审阅及原 Books 窄案](../_sources/daily-20250402/REVIEW.md) · [补检证据](../_sources/daily-20250402/SECOND.md) · [精确版本差分](../_sources/daily-20250402/REVISIONS.md) · [实际写后复核](../_sources/daily-20250402/INDEPENDENT.md#两处实际写后复核通过)。

### [ShieldAgent](https://arxiv.org/abs/2503.22738v1)

当前动作、观察、已发生交互与规则图库进入独立检测器。检索候选 rule circuits 后使用证据收集工具，输出动作安全标签、逐规则结果和解释。规则是否检索到、工具结果是否可信、概率判断是否可靠是三个不同的失效面；检测器不拥有业务授权。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/REVIEW.md).

### [DiTFastAttnV2](https://arxiv.org/abs/2503.22796v1)

MMDiT 文本和视觉 token 联合注意力；arrow 将 sparse window 施于部分视觉对，同时保文本交互；逐头输出缓存与缩小当步读取支持是不同近似。单 A100、16,384 视觉+512 文本、75% 稀疏的 kernel 2.76ms，Flex 3.18、全 FA2 9.81；不能用 3.55×替代文中 FLUX 2K 完整出图最高 1.5×。SD3 1K 表 4 中 residual sharing 行 SSIM 更好而 HPSv2 .2906 低于原 .2926，不能说指标齐升。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/REVIEW.md).

### [Quamba2](https://arxiv.org/abs/2503.22879v1)

若 SSD 与相应归一化权重沿通道一致变换，将输入投影、卷积、归一化和输出侧权重离线配对置换，在实数未量化路径不会仅因改布局改变输出；用校准人口的幅度持久性给 x 分组定标，是独立经验假设。B/C 使用状态组尺度；不是 x 通道排序施给 B/C，也不证明不同序列上的排名不变。8B、batch 1、TTFT 1024：A5000 W4A8 TPOT 7.43ms vs W4A16 7.58ms，而 TTFT 140.78 vs 209.19；Orin Nano 8G 的 W4A16 TPOT 78.77 略快于 W4A8 79.91，但 TTFT 2316.23 慢于 2088.03、FP16 OOM。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/REVIEW.md).

整合至 `INFER-TENSORRT-LLM` [Ch49 §变换与 Scale](../../../../books/part-05-inference-system/49-tensorrt-llm.md#变换与-scale-范围不能独立于共享轴选择)，ConvRot 后的 `SF-2025-ARXIV-2503-22879` 段。实际写后复核通过；保配对重排条件、双硬件的 TPOT 反侧及单算子与整请求分别计费，不声称 TensorRT-LLM 原生支持。

### [Factored Agents](https://arxiv.org/abs/2503.22931v1)

GPT-4o planner 决定工具及所需信息，专门 SLM 把自然语言提案转为调用格式；工具结果回传 planner。等价提示基线 FAEP 上，Gemma3-4B Retail Pass@1 .45>.37，Airline .25<.29；12B 分支 Airline .31>.29，结论不能用零售胜率替航空。作者还承认交接单向、未与 constrained decoding 系统比较；二次调用时延、微调、跨工具漂移和 schema/参数业务校验不可省。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/REVIEW.md).

### [MoLE](https://arxiv.org/abs/2503.23100v1)

按组共享输入侧低秩基础映射，保留每专家在潜空间的变换。表 1 的 top-1 FFN 算量是设计计算而非实际 EP 越机通信。32 experts、8/group、序列≤512 的 Wikipedia 小规模从训损失稍高；它与压缩已有 Qwen1.5-MoE-A2.7B 是不同证据。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/REVIEW.md).

### [Cocktail](https://arxiv.org/abs/2503.23294v1)

按 query/context chunk 相似度选 2/4/16 bit，prefill 按位宽整理 cache，decode 全局拼分数统一 softmax、再按组乘 V 求和。置换等价的前提是 K/V 和 mask 成对采用相同置换（位置已在正确原坐标处理或同样传递），只在保存相同数值时讨论；算法伪码的 mask 未显式显示对应置换，不补实现细节。A800 80GB 结果与 Atom/KIVI（INT4）及 KVQuant（1% FP16）不是相同平均位宽强行比较；表 V 去掉物理重组一项，TPOT 29,653µs vs 全法 15,201µs，显存 20.6 vs 13.7GB，说明在该实现上不能只测位宽；无模块 I 的 F1 19.33 vs 21.21，原法不是各项无损。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/REVIEW.md).

### [FindTheFlaws](https://arxiv.org/abs/2503.22989v1)

§4.2/5、表 3/4：整解答分类和金标错误人口上的定位是不同任务。Std. Python650 .984 是表 3 的匹配基线；Meta Python650 的 0.596 是表 4 的定位基线，不可交换。原文 assessor 名称与模型标识不一致，不替其裁定实际部署。[续审证据与 Books](../_sources/daily-20250402/SECOND.md#续审第一批)。

### [S2MoE](https://arxiv.org/abs/2503.23007v1)

§3.2/4、表 1/2：对原状态和扰动状态分别执行 SMoE 后再合并；不补推理关噪配方。表 1 在 WikiText-103 上单 expert 的 31.31 不优于双 expert 普通 SMoE 的 30.16；正文的 93.19→60.79 实为 One Billion Word 两行，不用它主张同质量省算。[续审证据与 Books](../_sources/daily-20250402/SECOND.md#续审第一批)。

### [LiReF](https://arxiv.org/abs/2503.23084v1)

§3.2–4.1、表 1、Limitations：在 residual stream 构造方向并做已知题类的推理时干预，Llama3-8B MMLU-Pro-R 24.2→33.5，而 Mistral MGSM 12.0→12.0。标签和各模型/层预设范围均影响结论；跨题型的外部方向设定、拟合及实际生成付费。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [PromptDistill](https://arxiv.org/abs/2503.23274v1)

§2.2/3.2、表 1/3：先全 prompt 跑浅层、用查询相关选择留下中间 hidden，后续层只跑保留项；对浅层 cache 再截断是另一开销。InfBench 1,024 KV，Llama3.1 8B 均分 28.44 vs GemFilter 28.15，但原模型 35.73、KV retrieval 66.6→2.0。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [Auditory Cognition](https://arxiv.org/abs/2503.23395v1)

§3.1–3.2/4.2/5.2、表 1：有条件提示、采样多数表决及 verifier 在不同任务可胜可退；Qwen2-Audio 的 CoT task3 .250→.167，Audio-Flamingo 2 上 LLM Top1 总体 .400→.667。作者的背景提示/合成场景、几次采样与裁判调用须分开记；没有从听觉信号建立开放任务的判定真值。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [SpeculativeETD](https://arxiv.org/abs/2503.23439v1)

§4–6、表 4/5：GRU 在端上筛疑似非发声，再由服务端 Wav2vec 判停顿或结束；实录段 F1 28.0 vs Wav2vec 30.3、GRU 24.8，不是重模型准确率无损，合成段接近也不抵真实反侧。网络时延、隐私、编码和误判后的提前开口均另付账。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [三方 Turing 测试](https://arxiv.org/abs/2503.23674v1)

§2/3.3/4.3–4.6、表 1：两个独立招募群体进行五分钟随机对话，评审在同场 AI 和真人中选其一。GPT-4.5 persona 111/147、74/107；无 persona 为 32/76、18/65。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [STI-Bench](https://arxiv.org/abs/2503.23765v1)

§3/4、表 2/3：把距离、方向、速度和轨迹与语义理解分开，有客观值的任务转成五选一。1 fps 对各模型同一而本身会损失高速变化；20% 随机线、分项退化和答案编码均不能当真实控制/安全证据。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [FlexiDepth](https://arxiv.org/abs/2503.23798v1)

v1 §2.2/图 3：被跳过的 token 不计算 Q/注意力，但保同层 K/V 供后继 token 读，不等完整数值轨迹。§4 明说 GPU throughput 未改善；batch 内分支及不规则访问抵消 FLOPs。冻结主模型不等无需训练。[续审证据](../_sources/daily-20250402/SECOND.md#续审第二批)。

### [Thinking Longer, Not Larger](https://arxiv.org/abs/2503.23803v1)

§2–3/5、表 1/2：将训练时轨迹选择和推理时中间候选验证分账。表 2 去长 CoT 37.6→28.8%，去拒绝筛选→33.0%，只说明给定 SWE-bench Verified 组；外部预算扫描用 100 个议题，不把完整榜 46% 与任意搜索预算相乘。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [MVDRAM](https://arxiv.org/abs/2503.23817v1)

§IV–VI/VIII、图 12：输入在 DRAM 侧组织、矩阵横向放置，消除原路线的部分预编排/结果转置；1bit vector/2bit matrix 的 32,000×4,096 例 0.14ms 片内+0.05ms 聚合，CPU 1.44、GPU 1.70。表 II i7+DDR4 与 Orin Nano+LPDDR5 是异源基线；可靠列、控制器、软件聚合、不同操作仍收费，不外推其他位宽/服务器。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [OrchMLLM](https://arxiv.org/abs/2503.23830v1)

§5.2/6：保持样本身份，以 encoder 到当前 rank 的逆映射复合原 rank 到 LLM 的映射，省去一次回原位的 All-to-All。表 2 的 16.66→53.88ms 为 10B、mini-batch 60 的前向额外开销，3.79→4.05s 是对应 forward，不可拿去解释 84B 训练步。[续审证据](../_sources/daily-20250402/SECOND.md#续审第二批)。

### [Hint-GRPO](https://arxiv.org/abs/2503.23905v1)

§3.2–3.3/4.2、表 3：难题无正样本时给提示以改变 rollout 支持，不等在无提示生产环境给答案；测试另算有图/无图 logits 差来提图条件。表 3 原训练数据 GRPO 40.40、新数据 44.59、回答中插 hint 48.78，不能把数据全部差异归给 GRPO。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [AirCache](https://arxiv.org/abs/2503.23956v1)

§3.3–3.4/4、表 3：观察文本位置与逐层预算是两项。在已保存完整 prefill KV 后只压视觉 token 一次，10% 不是全缓存或显存比例。batch 8、32k/512 的 prefill 25.2→26.4s，decode 35.9→12.3s；两阶段不互换。[续审证据](../_sources/daily-20250402/SECOND.md#续审第二批)。

### [Rethinking KV Cache Compression](https://arxiv.org/abs/2503.24000v1)

§4.1–4.4/5、表 4：区分固定输出的 kernel 吞吐、允许模型自由终止的实际长度和完整服务；输出变长或重复可吞回压缩收益。表 4 的 LLaMA-7B 结果对 200 条事先选出的「压缩输出比 FP16 更长」的 ShareGPT 请求报告 KIVI-4 语义分 50.7 对 49.6、长度 1.69×。不是 1,000 条长度分布的平均值；不能把分数微升或 token/s 升单独当净收益。[原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md)。

### [ReaLM](https://arxiv.org/abs/2503.24053v1)

§IV–VI、表 II：按组件和阶段的容忍区做统计 ABFT，把不会影响所测能力的错误当作可忽略候选，检测并非逐次完全覆盖。OPT1.3B 的 Q 28.68% 与 O 3.38%、Llama3-8B 的 Q 24.26% 与 O 2.40% 是组件能耗结果，不等于整机。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [TransMamba](https://arxiv.org/abs/2503.24067v1)

§2.2–2.4/3、表 4：同一训练架构复用 Q/K/V 与 C/B/x 投影，在每层预定 token 位置形成递推初态。式 (8) 的递推输入含 Δ⊙x，式 (9) 中 V 按 §2.2 印式只是 x；仅共享投影并不证明这个系数已被吸收，同式也不恢复旧位置可寻址性。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [Top-AFA](https://arxiv.org/abs/2503.24277v1)

v1 §4–7、定理 2 和图 2–4：准正交字典下用输入范数校准 SAE 激活总量，与只比重建误差不同。GPT-2 主要改善层 6/8；估计的激活不是已发现真实语义特征。[原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md)。

### [SWIFT](https://arxiv.org/abs/2503.24320v1)

§4/5.1、表 2：在视频测试时提出多个继续片段，使用 multimetric verifier 做搜索而非将文本评语直接反馈给未训练模型。Cosmos-4B N=16 FVD 590.34/120.48 对 PRM 616.89/121.07，Waymo 从本法 N=4 的 114.27 退到 120.48；跨 nuScenes/Waymo 两数不平均。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [SQuat](https://arxiv.org/abs/2503.24358v1)

§3.1–3.3/4、附录 B/D/E，表 1–2：以已观测 Q 构低维子空间，对 K 的量化残差在该方向的分量施加二次惩罚。它是软约束，不保证残差严格正交；逐块仅未量化坐标仍能改变，未来 query 可能越出子空间，V 误差/softmax 和量化顺序另验。Llama2-7B 在 19.7% KV 大小平均 19.59 对 KIVI 18.86、FP16 20.87，不等质量无损。[原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md)。

### [SEED-Bench-R1](https://arxiv.org/abs/2503.24376v1)

§3–5、表 2/3：同一视频基座、按环境/任务分层比较 SFT 与 outcome-GRPO；L3 平均 44.89 对 38.15。未经人工逐项确认金标唯一性的部分是训练数据，验证集明确有人核；论文另报告推理链有时不连贯。视频题的终局分数和过程可信度不同，不能外推其他基座、人物环境或开放式生成。[原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md)。

### [Aurelia](https://arxiv.org/abs/2503.23219v1)

§3–5、表 1/2：运行期多个模型把视听线索和解释整理成目标模型可消费的上下文，不是更新学生权重的蒸馏；表 1 对零样本分开报回合 best/mean，Video-LLamA2 已针对个别数据集训练不能作同样对照。额外视听模型/评价模型和生成预算均计费，文本摘取若丢细节仍不可恢复。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [RoR-Bench / Seed](https://seed.bytedance.com/en/public_papers/recitation-over-reasoning-how-cutting-edge-language-models-can-fail-on-elementary-school-level-reasoning-problems)

Seed 历史 Research 的 #204 和正式原卡同题、同作者、同下载，官方日期 04-01；[arXiv v1](https://arxiv.org/html/2504.00509v1) 仅是同族正文，不是本窗 arXiv 公告。v1 表 1 DeepSeek-R1 原题 86.46、改题 22.66，不能据此量化训练数据泄露。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [DAT](https://arxiv.org/abs/2503.23013v1)

§4–6、表 1/3、附录 B：用两路各自 top-1 的 LLM 判断作为按查询混合 BM25 和稠密结果的系数，而不是固定全局权重。SQuAD P@1：GPT-4o-mini .8676 vs fixed .8461，DRCD .8417 vs .8113；是检索人口和指标，不是生成事实率。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [OpenDriveVLA](https://arxiv.org/abs/2503.23463v1)

§3–4、表 3/4：对齐多视角 2D/3D 对象和环境 token，把环境、其他参与者、自车交互与轨迹端点组织成不同消费者；nuScenes QA 3B 58.5 vs 7B 58.2，语义问答不保证轨迹。开放环轨迹和固定数据未测真实控制、安全、传感延迟或异常；训练、传感、3D 编码及执行分别收费。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [RARE](https://arxiv.org/abs/2503.23513v1)

§3/4、表 1：训练就把现时可取证据纳进输入，而不是只在推理时检索、训练让模型背领域文本。Llama3.1-8B MedQA 82.10 vs RAG 69.60；PubMedQA 76.60 vs 74.40，不能将整差额归因唯一的推理或无记忆。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/SECOND.md).

### [DyPRAG](https://arxiv.org/abs/2503.23895v1)

§3.2/4.4/4.7：离线仍有逐文 adapter 教师；新文档通过共享生成器为请求临时预测参数。表 3 的 Llama3-8B IIRC 43.27→57.90 是前 300 条与原文联合的对照；表 4 的 gold 和正确标记不一致，不作为证据。[续审证据](../_sources/daily-20250402/SECOND.md#续审第三批)。

整合至 `AGENT-RAG` [Ch76 §参数化知识的边界](../../../../books/part-07-agent/76-rag.md#参数化知识的边界)，Poly-PRAG 共享池后的 `SF-2025-ARXIV-2503-23895` 段。实际写后复核通过；在线生成与装载、联合分支的原文 prefill 仍计费，来源追溯和撤销不是论文已验证的能力。

### [CARDS v2](https://arxiv.org/abs/2406.16306v2)

新增概率接受与确定阈值的直接消融；Llama-7B/HH-RLHF 中概率法 RM 8.71 vs 9.01，却 66.1 vs 105.9 分钟，模型和 RM 调用皆更少。不能将偏好分数、输出质量和费用合为一数；拒绝回滚、尝试和验证成本、选择器/奖励偏差仍需在目标分布验收。。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/REVISIONS.md).

### [PQCache v2](https://arxiv.org/abs/2407.12820v2)

原来是 Mistral/Llama2 的 LongBench 对照，本次增 Llama3.1-8B 及 70B/128K，另增问题前置、InfiniteBench 和 prefill sparse / decode PQ 联用。以表 5 的同表口径，均分 Full 47.63，PQC 47.31，MInference 41.04，联合 40.18；KV retrieval 55.60/54.60/13.60/13.40。粗检索仍不等精确重选；即使 top-k 命中完整，若稀疏 prefill 已改写状态，不能恢复原 dense 轨迹。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/REVISIONS.md).

### [PortLLM v3](https://arxiv.org/abs/2410.10870v3)

新增四次模型更新的连续验证和 rank 分析，不能从一次可移植假定重复升级都保持同尺度。在 T=4 GPT4-LLM 底模上附原 patch 的 GSM8K 31.77 高于无 patch 14.94，低于 T=2 带 patch 的 42.15；异训练更新不是同一模型随时间的单变量因果。基础 patch 制备、更新匹配、每轮精度回归继续收费；不是对任意闭源 API 可打补丁。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/REVISIONS.md).

### [DICE v2](https://arxiv.org/abs/2411.16786v2)

50 步实验外增加 10/20 步，交错先前已存在；有限短采样下质量与时延重新折衷。ImageNet 256²，10 步、2 步同步，DICE FID 15.13 / 1.20×，displaced EP 27.61 / 1.28×，同步 EP 10.24；20 步表为 DICE 8.60 / 1.24×、displaced 15.27 / 1.33×、同步 6.41。改进的是异步质量而非同时严格支配速度与质量；冷启动、同步频次、条件通信计费，不把少步和并行复用的收益相乘。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/REVISIONS.md).

### [On-device Sora v2](https://arxiv.org/abs/2502.04363v2)

基础三件套已经在 2 月旧版；新证据信号是 LPL 跨到 Pyramidal Flow/MiniFLUX 同类 rectified-flow 的试点。1280×768，270→159 DiT forward，表 7 三次均值 262.03→165.15s，正文把基线另写成 264.60s，按带配置的表锚点保两说；视频质量主要定性。没有把这组硬件、结果或兼容范围挂到 iPhone 的 Open-Sora 对照；其他模型、轨迹曲率、端到端开销仍未验。 [原件位置、对照与 Books 判断](../_sources/daily-20250402/REVISIONS.md).

### [UI-R1 v2](https://arxiv.org/abs/2503.21620v2)

不重记 March v1 的 reward、grounding 或已有约 6% 的正文叙述。本次只采用 v2 App. B.2 Fig. 6 新增的固定 Qwen2.5-VL-3B / ScreenSpot 分端图：web、desktop、mobile 三组都显示 reasoning 分支定位准确率较高，不从图读精确表值、相对收益或推理链忠实性。原 AndroidControl 动作类型与 grounding 分开，不从离线定位推真实 UI state 或动作成功。选择/标注、额外输出及真实执行回归均计费。[原件位置、对照与 Books 判断](../_sources/daily-20250402/REVISIONS.md)。

## 5. 缺口与下一步

- 原候选日期不变；PTQ v3 的窗口、真实新增内容及排除理由已独立核对，保留在[差分记录](../_sources/daily-20250402/REVISIONS.md)。
- **本窗终态保留项**：Z.ai、Baidu、MiniMax 的当期历史片段与实际入口限制见[来源日志](../_sources/daily-20250402/SOURCES.md)，ORZ 的日期见[差分记录](../_sources/daily-20250402/REVISIONS.md#公开归属仍有条件)。不用于正面证据、Books 或无遗漏断言。可读的当期带日期官方原件恢复后仅重开对应一项；ORZ 只重开同一更新的公开时钟。混元未请求，只有用户恢复授权后重开。

## 6. 复核

复核者：主协调 Codex（非报告作者，早批）；Zeno（非报告作者，扩展批与整日终验）。

结论：通过

[整日独立终验](../_sources/daily-20250402/INDEPENDENT.md#整日独立终验)核起止窗口、39 项证据与 Books 处置、PTQ v3 排除改判、分层样本和来源范围。[两处实际写后复核](../_sources/daily-20250402/INDEPENDENT.md#两处实际写后复核通过)核了新增段和直接前后文，均通过。外部限制见 §5。
