# Daily Research — 2024-04-10

**规范：** V3
**窗口：** 2024-04-09 ～ 2024-04-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:21:20+08:00

## 1. 结论

两个问题不能用同一个指标替代。MoE 方面，ScMoE 把 router 和 expert 的输入一起前移，才有机会在原 attention 工作期间进行通信；它改变模型计算图。DS-MoE 则允许全专家训练、硬稀疏推理；同一模型训练与服务的路由合同不必一致。Context 方面，证据已进入窗口并不说明模型采用它，分布受影响又不说明答案更正确。三个窄命题已经进入 Books；层预算和无外部信号自我改写的风险已有书稿覆盖。没有复现作者基准。

本窗共处理 76 个候选家族：67 个首发或发布家族、9 个重要修订家族；均按对应强度审阅。arXiv 公告、官方日期级发布和带时区的工件提交分别判定，Magic-Boost 作者先于 arXiv 收录。外部来源限制和独立复核见 §5–6。

## 2. 来源覆盖

查询词、排序停止点、公告快照及排除理由见[原始发现记录](../_sources/daily-20240410/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与 [RSS](https://openai.com/news/rss.xml)，`pubDate` 转北京，停在 04-05 与 04-14 的邻接条目。 | 已检查 | 只证可见 feed 与定向补检。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及[新闻旧段](https://www.anthropic.com/news?subjects=alignment)加本窗技术主题补检。 | 已检查 | 只证可见段。 |
| SRC-GOOGLE-AI | [DeepMind 博客 p9](https://deepmind.google/blog/page/9/)、[Google Research 4 月档](https://research.google/blog/2024/04/)、[Google Labs Gemini](https://developers.googleblog.com/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/)及 [Gemma 作者说明](https://developers.googleblog.com/en/gemma-family-expands-with-models-tailored-for-developers-and-researchers/)。 | 已检查 | 04-09 量子研究排除；工件内部上传时钟未披露，不影响官方发布日；不把当前索引当全部历史。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[历史 Blog p8](https://ai.meta.com/blog/?page=8) 及具名 MTIA 原帖。 | 已检查 | MTIA 宣布为 04-10，窗外。 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/)及 Qwen1.5-32B base/chat 工件比较，查至相邻发布段。 | 已检查 | 未由卡片或仓更新改动旧归属。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)与[日志](https://api-docs.deepseek.com/updates/)，VL/V2 具名原件限历史边界。 | 受阻 | 缺当日官方历史段。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[官方组织](https://github.com/MoonshotAI)，旧端与本窗长上下文线索。 | 受阻 | 缺当日官方平台技术档。 |
| SRC-TENCENT-HUNYUAN | 既有授权暂停，未查等价入口。 | 受阻 | 须明确恢复授权。 |
| SRC-ZAI | [现行研究目录](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)与 GLM-4/CogView3 边界。 | 受阻 | 缺当日历史技术档。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)及官方 2024 论文/博客 API 到 `has_more=false`。49 个实返中 1 个同日家族，核作者原帖。 | 受阻 | 论文实返 47/52；博客 2/31，不知道余项日期。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)和 [官方仓](https://github.com/PaddlePaddle/ERNIE)及季度具名披露。 | 受阻 | 缺当日档，季度指标不替代。 |
| SRC-XIAOMI-MIMO | [首代仓](https://github.com/XiaomiMiMo/MiMo)与[首代报告](https://arxiv.org/abs/2505.07608)定位到 2025 年。 | 不适用 | 本窗无此来源世代。 |
| SRC-MINIMAX | [英文/中文入口](https://www.minimax.io/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)、[abab6.5 锚](https://www.minimax.io/news/abab65-series)。 | 受阻 | 缺当日原始目录。 |
| SRC-ARXIV | [4 月 9 日公告](https://web.archive.org/web/20240409041802id_/https://arxiv.org/list/cs/new)三组按题摘及主题范围检查；New/Cross/Replacement 原行数 704/67/508，不是候选。 | 已检查 | 修订差分见记录与 §4；不推断其他类别完全召回。 |
| SRC-JAX | Cloud 原帖具名触发，核 [0.4.26 与相邻发布说明](https://docs.jax.dev/en/latest/changelog.html#jax-0-4-26-april-3-2024)，仅查是否窗内发生版本或编译变更。 | 已检查 | 0.4.26 为 04-03，0.4.27 为 05-07；不把 Cloud 集成说明当 JAX 本日新 release。 |
| 表外：[Google Cloud](https://cloud.google.com/blog/) | 具名 Cloud Next 三类技术差分：AI Hypercomputer/GKE 多主机支持，[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024) 与 [Agent Search](https://cloud.google.com/generative-ai-app-builder/docs/release-notes#April_09_2024) 当日精确 release notes。 | 已检查 | 日期级字段；活动总索引、未来发布和早期 JetStream/DWS 不当本窗新机制。 |
| 表外：[Intel Vision](https://www.intel.com/content/www/us/en/newsroom/resources/intel-vision-2024.html) | 仅追具名 Gaudi 3 架构发布，原 IR 时间 04-09 11:35 EDT＝北京 23:35。 | 已检查 | 规格与厂商估算，未采生产性能或发布兑现。 |

其余按需源未触发，无每周扫描；未使用 Catchup，没有查暂停的 OpenReview 或等价入口。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Context versus Prior Knowledge](https://arxiv.org/html/2404.04633v1) | 2024-04-09 | 固定问题的总体正确率混淆材料影响 → 单材料对混合分布 KL 与跨材料平均 → 分解上下文接受度。2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md#observability-与-evaluation) |
| [SqueezeAttention](https://arxiv.org/html/2404.04793v1) | 2024-04-09 | 先决定总量再均匀分给各层会错配 → Prefill 残差变化代理先分层，层内仍用 token selector → 两个预算旋钮分开。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算) |
| [ScMoE](https://arxiv.org/html/2404.05019v1) | 2024-04-09 | 同层 EP 有计算→dispatch 关键路径 → 一路改读前层 attention state → 换模型依赖以重叠通信。3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#保持依赖的-kernel-融合与改变依赖的架构分支) |
| [SELF-IN-CORRECT](https://arxiv.org/html/2404.04298v1) | 2024-04-09 | 自我精炼常默认能辨别优劣 → 对同模型同任务比较生成与判别 → 先检验改写净收益。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值) |
| [Iterated Learning](https://arxiv.org/html/2404.04286v1) | 2024-04-09 | 上代模型生成样例不等持续改参数 → 固定模型 ICL 传递显式/隐式假设 → 可比较重复交互放大先验。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限对照或版本事实 |
| [CONFLARE](https://arxiv.org/html/2404.04287v1) | 2024-04-09 | 固定 top-k 不表达覆盖目标 → 用校准取相似度阈值 → 返回大小可变的候选检索集。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Regularizing Self-Play LM](https://arxiv.org/html/2404.04291v1) | 2024-04-09 | 只拿上一轮作对手训练可能振荡 → KL 几何混合与 fictitious-play 平滑 → 分开比较正则和历史长度。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Koala](https://arxiv.org/html/2404.04346v1) | 2024-04-09 | 短视频模型直接加帧撞上表示预算 → 稀疏关键帧同时条件化 segment 和 video tokenizer → 对比更多帧与更好选择。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [PXPO](https://arxiv.org/html/2404.04356v1) | 2024-04-09 | 全图一标量难定位局部反馈 → 像素反馈加权梯度 → 选择更细 credit 粒度。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Public Synthesis for DP Federated LM](https://arxiv.org/html/2404.04360v1) | 2024-04-09 | 公共语料和手机词预测分布不匹配 → 用公开语料生成/过滤预训练输入，再作端侧 DP-FL → 分开验公开数据质量与隐私机制。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Counting Like Transformers](https://arxiv.org/html/2404.04393v1) | 2024-04-09 | 标准 softmax 归一化不直接给绝对计数 → 因果前缀均匀 attention 传递归一化计数 → 给受限 Transformer 的可表达类下界。2 + 1 + 3 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Diffusion-KTO](https://arxiv.org/html/2404.04465v1) | 2024-04-09 | 同 prompt 偏好对昂贵 → 单图二元反馈与 reference-based utility → 条件生成偏好训练可选择无配对途径。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Diffusion-RWKV](https://arxiv.org/html/2404.04478v1) | 2024-04-09 | 高分辨率 patch 全注意力成本高 → Bi-RWKV 替换空间聚合 → 比较同目标下 FLOPs 与画质。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Q-PEFT](https://arxiv.org/html/2404.04522v1) | 2024-04-09 | 固定 soft prompt 不处理 query 差异 → 按查询从候选文本选择 token 或学习注意力 → 比较 reranker 的动态条件。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限对照或版本事实 |
| [BeyondScene](https://arxiv.org/html/2404.04544v1) | 2024-04-09 | 超训练尺寸的图像直出易失去局部一致性 → 先成图再按实例联合去噪逐级扩大 → 分开处理全局构图与局部细节。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [TempNet](https://arxiv.org/html/2404.04575v1) | 2024-04-09 | 统一温度不反映样本难度 → 以 DRO 目标学输入依赖的温度 → 把 temperature 作为可共同训练或冻结适配的配置。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [STEVE-2](https://arxiv.org/html/2404.04619v1) | 2024-04-09 | 多个推理组件联机费用高 → 从教师层级任务轨迹蒸馏到单一多模态模型 → 对比训练付费与运行角色数。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [VisReP](https://arxiv.org/html/2404.04627v1) | 2024-04-09 | 视觉程序无逐步标注 → 用环境任务结果筛自身程序作训练 → 必须额外核功能实现而非只看答案。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [InitNO](https://arxiv.org/html/2404.04650v1) | 2024-04-09 | 只修采样中间态忽略初值敏感 → 初始噪声先经提示相关指标筛选/优化 → 用额外推理预算换局部指令符合。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Binary Classifier Optimization](https://arxiv.org/html/2404.04656v1) | 2024-04-09 | 非配对正负样本来源不同 → 奖励平移与分布匹配 → 将偏好差和 prompt 选择偏差拆开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Cross-Lingual Knowledge Alignment](https://arxiv.org/html/2404.04659v1) | 2024-04-09 | 同语问答分数不足以代表跨语可迁移 → 分开 performance、consistency 与 conductivity → 单语言 CPT 看他语回归。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Multicalibration for Confidence Scoring](https://arxiv.org/html/2404.04689v1) | 2024-04-09 | 总体 reliability 图可掩盖子群失配 → 交叉群组校准与早停 → 将报告指标切到题群。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [ESPIM](https://arxiv.org/html/2404.04708v1) | 2024-04-09 | 输出稀疏不等 pin-bound 读成本变小 → 固定稀疏形状与 DRAM bank 广播联排 → 改变化带宽瓶颈的硬件执行选择。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [PoLLMgraph](https://arxiv.org/html/2404.04722v1) | 2024-04-09 | 只看输出文本丢失轨迹信号 → 隐状态聚类和转移模型做预测 → 将可观测性和可信判断分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Multilingual Brain Surgeon](https://arxiv.org/html/2404.04748v1) | 2024-04-09 | 只用英语校准可能损失他语 → 按预训练语言分布采样并对照均匀采样 → 压缩验收须分语言。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Lucky 52](https://arxiv.org/html/2404.04850v1) | 2024-04-09 | 多语 SFT 语言越多并非等比例更好 → 1–52 种受控指标 → 以曝光和相似性而非数量独选语料。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Gaussian Shading](https://arxiv.org/html/2404.04956v1) | 2024-04-09 | 水印可改变初始 latent 和生成质量 → 保持初始分布边际 → 分开评价视觉质量与可检出性。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [MLaKE](https://arxiv.org/html/2404.04990v1) | 2024-04-09 | 单语言单跳编辑成功掩盖外溢与多跳失败 → 跨语检查单步、多步和保持性 → 不能用 edit success 代表广泛传播。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [FGAIF](https://arxiv.org/html/2404.05046v1) | 2024-04-09 | 序列级奖惩掩盖哪类视觉幻觉 → 按片段/错误类训练奖模并送给 PPO → 检查细粒度奖励责任。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [SEER-MoE](https://arxiv.org/html/2404.05089v1) | 2024-04-09 | 活跃专家少不代表全部专家驻留少 → 先删专家再用正则缩 top-k → 分开参数容量和活跃算量。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Model Collapse Statistical Analysis](https://arxiv.org/html/2404.05090v1) | 2024-04-09 | 只用自身生成或有真实锚是不同递归链 → 用有限条件分布模型给坍塌与混合稳定分析 → 重新评价 anchor 而非统一合成比例。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#递归合成语料要先分清-corpus-recursion-与-parameter-recursion) |
| [DLoRA](https://arxiv.org/html/2404.05182v1) | 2024-04-09 | 端云都更新全量 adapter 使设备算传预算受限 → kill/revive 分配 adapter 计算 → 同时观察任务损失和客户端资源。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [LLM Reasoners](https://arxiv.org/html/2404.05221v1) | 2024-04-09 | 最终答对不代表过程正确 → 统一 search/reward/world-model 接口并并行核过程与答案 → 比较推理策略时显式匹配评估。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [LayoutLLM](https://arxiv.org/html/2404.05225v1) | 2024-04-09 | 文档 VLM 只有通用图文输入时局部证据弱 → 文档/区域/段落分级布局训练 → 比较先定位再读而非只增加输出。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [STSS](https://arxiv.org/html/2404.05337v1) | 2024-04-09 | 社会对话表象可与行动完成脱节 → 在 sandbox 以环境事件验收并保语言层基线 → 区分对话质量和目标达成。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Spatial Classifier-Free Guidance](https://arxiv.org/html/2404.05384v1) | 2024-04-09 | 全图一个 CFG 系数造成不同区域利用条件程度不同 → 自/交注意力分区后分段调整 → 把引导强度视为局部动作。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Knowledge Capacity Scaling Laws](https://arxiv.org/html/2404.05405v1) | 2024-04-09 | 验证 loss 不能代表装下多少可问答知识 → 用合成事实元组编码下界和检测概率度量 → 把容量比例绑定数据与读取合同。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [XL2Bench](https://arxiv.org/html/2404.05446v1) | 2024-04-09 | 能输入超长文本不等能完成长依赖任务 → 拆定位、细节、整体与开放生成 → 不只验 needle 召回。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Reflection on Search Trees](https://arxiv.org/html/2404.05449v1) | 2024-04-09 | 只复盘最终答案不解释搜索错误 → 从关键分枝提炼跨题指南 → 独立比较经验复用和当题扩大搜索。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [HAMMR](https://arxiv.org/html/2404.05465v1) | 2024-04-09 | 把专门工具说明拼成一个长 prompt 会增加选择错误 → 上层调专门 Agent → 对照平面工具集与层级执行。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [YieldLang](https://arxiv.org/pdf/2404.05499v1) | 2024-04-09 | 自由采样解析错误随结构长度升 → coroutine grammar 把自由生成部分与固定结构交替 → 对照格式可解析与业务正确。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Interventional Reasoning](https://arxiv.org/html/2404.05545v1) | 2024-04-09 | commonsense 因果题不能识别干预理解 → 改变量命名和图结构，隔开检索记忆与干预 → 测失败因素。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [DS-MoE](https://arxiv.org/html/2404.05567v1) | 2024-04-09 | 训练与推理都固定 Top-k 限制专家得到梯度 → 全专家训练并学尖路由，推理才限制活跃专家 → 权衡训练支出与部署驻留/形状。3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#长尾-expert-低频不等于无知识) |
| [UniFL](https://arxiv.org/html/2404.05595v1) | 2024-04-09 | 单一偏好反馈不能同时反映细节与采样开销 → 分开感知、美学和少步轨迹目标 → 验证各自预算条件。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [SpeechAlign](https://arxiv.org/html/2404.05600v1) | 2024-04-09 | codec AR 真前缀训练与 NAR 实际读自产 token 失配 → 以金标和模型样本做偏好优化 → 分开验上游 token 与下游重建。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [MULTIFLOW](https://arxiv.org/html/2404.05621v1) | 2024-04-09 | 仅某一任务校准的 VLM 稀疏权重不易复用 → 跨模态参数贡献与稀疏预算分派 → 保留不同 consumer 回归。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [MLP Can Be A Good Transformer Learner](https://arxiv.org/html/2404.05657v1) | 2024-04-09 | token pruning 仍需驻留整注意力模块 → 按层特征信息选删部分 attention，以 MLP 处理 → 将结构删减和临时 token 稀疏区分。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [BinaryDM](https://arxiv.org/html/2404.05662v1) | 2024-04-09 | 普遍低比特 QAT 到达 1-bit 权重质量瓶颈 → multi-basis 表示+低秩模仿 → 比较极低位宽的真实机理与估算。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [MoMA](https://arxiv.org/html/2404.05674v1) | 2024-04-09 | 单图主体个性化需要每个对象重新调参 → 训练共享多模态 adapter，使用时给参考图 → 拆训练成本与每主体增量。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [ReasonEval](https://arxiv.org/html/2404.05692v1) | 2024-04-09 | 答案准确掩盖过程反退 → 将步骤 validity 和 redundancy 分开 → 判断增大问题解答率是否真的提高过程质量。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Ferret-UI](https://arxiv.org/html/2404.05719v1) | 2024-04-09 | 自然图像编码小 UI 元素不充分 → 按长宽布两视图并保原图/位置 → 把 UI 局部可见性与操作授权分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [MA-LMM](https://arxiv.org/html/2404.05726v1) | 2024-04-09 | 同时读取所有帧使序列预算增长 → 在线视觉与 query 双记忆、合并相邻冗余 → 选择有损历史摘要而非全帧直读。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Magic-Boost 早期作者发布](https://arxiv.org/html/2404.06429v1) | 2024-04-09 | 一次性粗生成保不住纹理和几何 → 多视参考作为 SDS refinement 条件 → 将粗生成与后付逐物体成本分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Gemini 1.5 Pro 开发接口与 Vertex 预览](https://developers.googleblog.com/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/) | 2024-04-09 | 渠道间输入能力不能互推 → native speech、File API 和不同端点预览公开 → 按 model/endpoint/mime 分开验收。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Vertex Agent Builder 的依据检查接口](https://cloud.google.com/generative-ai-app-builder/docs/release-notes#April_09_2024) | 2024-04-09 | 检索生成与证据检查职责不同 → 接口对给定事实返回支持分和引文 → 只把结果当依据诊断。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Imagen 2 v006：seed 与默认配置契约变化](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024) | 2024-04-09 | 只记录 seed 原可用于重现验证 → v006 默认行为使 seed 不再单独确定输出 → 发布测试绑定模型与配置。2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限对照或版本事实 |
| [Google Cloud TPU v5p / GKE 多主机部署 GA](https://cloud.google.com/blog/products/compute/whats-new-with-google-clouds-ai-hypercomputer-architecture) | 2024-04-09 | 跨 host 的 shard 不能视为多个独立可用副本 → GKE GA 以逻辑单元管理多 host 模型服务器 → 区分 group readiness 与单实例可用性。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [RecurrentGemma-2B 工件发布](https://developers.googleblog.com/en/gemma-family-expands-with-models-tailored-for-developers-and-researchers/) | 2024-04-09 | 论文中的 hybrid 不等可运行模型 → 2B 开放模型落实 recurrence 与局部窗口 → 工件可得性与表示贡献分账。1 + 2 + 2 = 5 | 标准完成 | 仅报告：受限对照或版本事实 |
| [CodeGemma：FIM 续训与补全工件](https://huggingface.co/google/codegemma-2b) | 2024-04-09 | 仅从左向右预测无法直接利用待补区域右侧 → FIM 续训覆盖 fill 与 completion variant → 区分补全接口与领域指令版本。1 + 2 + 2 = 5 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Intel Gaudi 3 架构公布](https://www.intc.com/news-events/press-releases/detail/1689/intel-unleashes-enterprise-ai-with-gaudi-3-ai-open-systems) | 2024-04-09 | 大模型执行吞吐不只由峰值矩阵算力决定 → 公布 HBM 和片上 Ethernet 互联配置 → 设计比较应并列容量与系统拓扑。1 + 2 + 2 = 5 | 标准完成 | 仅报告：受限对照或版本事实 |
| [下游模型变更后的防御性质量门](https://arxiv.org/abs/2404.04392v1) | 2024-04-09 | 基础模型通过安全测试不能自动继承到变体 → 受测微调/量化后风险改变且外围防护仍有价值 → 将安全回归绑定制品与部署防线。2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限对照或版本事实 |
| [Long-Horizon Quadruped Planning](https://arxiv.org/html/2404.05291v1) | 2024-04-09 | 语义计划和实际技能的连续参数是不同输出 → 在同样低层技能集合比较高层分工 → 检查分解错误与低层执行边界。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [SafetyPrompts：安全评价覆盖审计](https://arxiv.org/html/2404.05399v1) | 2024-04-09 | 公开模型可能以一项安全分掩盖维度缺失 → 按 release 样本核公开覆盖 → 合同需讲明指标、人口与可复验范围。2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限对照或版本事实 |
| [Zero-Shot Video Cross-Attention Editing](https://arxiv.org/html/2404.05519v1) | 2024-04-09 | 图像的注意力方法直接移到视频会遇到更嘈杂的空间/时序图 → 核 forward/backward 引导的受限对照 → 不能把热图当稳定区域。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限对照或版本事实 |
| [Stable Diffusion 可插拔水印](https://arxiv.org/html/2404.05607v1) | 2024-04-09 | 每版重新训练生成器有迁移成本 → 用冻结 VAE 训练独立保护模块 → 冻结 backbone 与模块免训练是两个承诺。2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限对照或版本事实 |
| [模型来源保护在权重派生下的局限](https://arxiv.org/html/2404.05188v1) | 2024-04-09 | 原模型证明可能不能传到派生权重 → 单独测保护信号的继承与误检 → 不能只依赖内嵌标志。2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限对照或版本事实 |
| [The Fact Selection Problem](https://arxiv.org/html/2404.05520v1) | 2024-04-09 | 上下文更多不意味着诊断更准 → 对候选证据集系统交叉测试 → 选择服从缺口而非向长窗倾倒全部。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对照或版本事实 |
| [nanoLM v4](https://arxiv.org/html/2304.06875v4) | 2024-04-09 | v3 的同架构宽度外推 → 新增 32 层 FSDP/64 层 Megatron 目标宽度实验 → 分开验证扩展复用与任务外推。重要修订，不重复评分 | 深入完成 | 仅报告：受限对照或版本事实 |
| [Symbolic Evaluation v2](https://arxiv.org/html/2305.12563v2) | 2024-04-09 | 由 encoder 扰动分类扩到 GPT ICL 与算子归因 → 同静态/扰动证据可查出推理近邻捷径。重要修订，不重复评分 | 深入完成 | 仅报告：受限对照或版本事实 |
| [TRAQ v2](https://arxiv.org/html/2307.04642v2) | 2024-04-09 | 旧 TRAC 有语义集合和全局检验 → 新稿显式约束候选支持与 PAC，并扩黑盒/开源对照 → 审阅覆盖分母。重要修订，不重复评分 | 深入完成 | 仅报告：受限对照或版本事实 |
| [Post-Fusion Fallback v2](https://arxiv.org/html/2308.12574v2) | 2024-04-09 | v1 有 concat/post-fusion 与 unknown fallback → v2 增模型和解码/k 对照 → 识别策略得分对上下文人口与采样预算敏感。重要修订，不重复评分 | 深入完成 | 仅报告：受限对照或版本事实 |
| [HiCRISP v2](https://arxiv.org/html/2309.12089v2) | 2024-04-09 | v1 给出层级状态/动作纠错 → v2 新增低层仿真消融 → 观测使用和纠错成功分别计数。重要修订，不重复评分 | 深入完成 | 仅报告：受限对照或版本事实 |
| [SALMONN v2](https://arxiv.org/html/2310.13289v2) | 2024-04-09 | v1 已有 activation tuning → v2 加任务偏置的有/无音频条件对比 → 识别输出格式偏见不同于是否听见。重要修订，不重复评分 | 深入完成 | 仅报告：受限对照或版本事实 |
| [S3Eval v2](https://arxiv.org/html/2310.15147v2) | 2024-04-09 | v1 已有可控合成查询 → v2 新设标准 2K–40K 套件，分长度与任务比较 → benchmark 版本不能混表。重要修订，不重复评分 | 深入完成 | 仅报告：受限对照或版本事实 |
| [IterCQR v2](https://arxiv.org/html/2311.09820v2) | 2024-04-09 | 原先用候选奖励让改写适应 retriever → 补同起点 MBR/SCST 对比 → 判断收益条件随候选生成而变。重要修订，不重复评分 | 深入完成 | 仅报告：受限对照或版本事实 |
| [FPGA Spatial Acceleration v2](https://arxiv.org/html/2312.15159v2) | 2024-04-09 | 旧稿以可解析资源/延迟图为主 → 新增流水硬件分段与非线性临界路径分析 → FPGA 计时不可等同 GPU 或总服务。重要修订，不重复评分 | 深入完成 | 仅报告：受限对照或版本事实 |

## 4. 证据与知识整合

首次公开按对应的首版或作者原始发行。Replacement 只讨论本窗发生且能核定的差分，不复用旧结果冒充新增。标准审阅的“仅报告”指受限执行、任务或版本还未改变书中长期推理链；未披露的生产条件和在线质量不可当作零或已核证。

### [Context versus Prior Knowledge](https://arxiv.org/html/2404.04633v1)

§3 式 2–4、§4.1–4.2 图 2–4、附录 A：分母是同一材料池的混合，不是空 prompt 的参数先验；固定 query–entity，按同权重聚合到条件互信息。Pythia 70M–12B 以首 token 近似，6.9B 实验中开放/封闭问式的方向验证只有 59%/34% query topics 通过；问式、上下文池会改结果，不能当支持度、答案真值或通用 RAG 保证。书稿把这个诊断接在检索、排序、压缩和消费的分责之后。

### [SqueezeAttention](https://arxiv.org/html/2404.04793v1)

§3–5、图 2–4、表 2–3：用 attention 前后 hidden cosine 聚类，预算较低的层使用已有 eviction；不是直接跳过 attention。相同名义预算比 Sliding Window/H2O 等有质量收益也有低预算例外。Mistral-7B、Llama2-70B 的 8×A100-40GB 生成吞吐是在 20%/30% KV 预算、作者设定的可比 batch 对 FullCache 的局部结果；大 batch OOM 属容量而非同负载加速，权重内存未计入逐 token 图。precision/SLO 未披露，不把 cos 当作因果重要性。Ch45 已分开删谁、分多少和物理页能否回收。

### [ScMoE](https://arxiv.org/html/2404.05019v1)

§3.1–3.3、图 3–4、表 1–3：ScMoE 的 router 与 sparse expert 均读前一层 attention 表示，本地 dense MLP 吃本层 attention，经加法合并；DGMoE 还保留当前层路由，其通信只能部分解耦。异步 All-to-All 可以与本层计算重叠，不保证两种 compute kernel 同时跑。作者 8×A30 PCIe SwinV2-MoE-S 与 8×A800 NVLink GPT2-MoE-Medium/GPT3-MoE-XL 是各自模型/互联/迭代口径，不能据跨硬件数值归因网络或外推在线尾延迟；非原模型等价重排。现有 Ch21 分支补入前层表示和 merge 边界。

### [SELF-IN-CORRECT](https://arxiv.org/html/2404.04298v1)

§2–4 的统一生成/判别比较及多种任务模型：把模型的生成分布、候选来源和识别条件分开，不把随机答选项或多尝试隐含优势算给自修。判别并不稳定强于生成，不能证明所有带外部反馈的修正无效；候选分布、题型和判别格式决定测量。Ch80 已分开误改、纠错和独立验证。

### [Iterated Learning](https://arxiv.org/html/2404.04286v1)

§3–6、表 1–2：Bayesian IL 框架预测迭代朝 agent 偏好的假设收敛；ACRE、语言映射任务对比传递方式，部分模型自反思不足，Mixtral 无该对照。有限提示代理不说明训练权重跨代变化，实验是小规模机制诊断。

### [CONFLARE](https://arxiv.org/html/2404.04287v1)

§2.2–3.4 的覆盖目标仅针对校准定义下命中正确证据，依赖可用标注/构造及相同数据生成条件；自动构造问答和判定相关块的错误能进入阈值，集合较大还把读上下文成本推回线上。没有匹配真实用户负载的端到端答案正确性证据；与已公开 TRAQ 的联合生成集有不同契约。

### [Regularizing Self-Play LM](https://arxiv.org/html/2404.04291v1)

§3–4、表 1：KL 解对应旧策略与 reference 的几何混合；另用历史策略生成数据。MT-Bench/OpenLLM Leaderboard 只有短轮实验，权重与历史长度要在相同预算下核，不能外推任意训练步稳定或采样免费。

### [Koala](https://arxiv.org/html/2404.04346v1)

§3、§4 表 1–4：在 Video-LLaMA 上给短片段和全视频两类 query 注入关键帧信息，用 HowTo100M 学表示；EgoSchema/Seed-Bench 和语言-only 对照提醒题库先验，最佳取帧数因规程而异。消融支持受测分钟级任务，并非任意时长/无丢帧。

### [PXPO](https://arxiv.org/html/2404.04356v1)

§III.2、实验图 1/下游示例：将偏好热图映到 latent 空间并给局部去噪轨迹加权；区域例上相同图可被不同反馈引导，反馈对齐、VAE 空间对应和人力密度都是约束。结果不证明像素奖励互相独立或开放任务更省标注。

### [Public Synthesis for DP Federated LM](https://arxiv.org/html/2404.04360v1)

§3–5、表 2–4：C4 基线与经公开模型处理的 pretraining 数据比较，Gboard 的 en-US/en-IN DP 联邦评估及生产 A/B 只属该任务；人口间增益不同。合成器不访问私有数据，不由此获得匿名性或更强正式 DP，未采用私有访问流程。

### [Counting Like Transformers](https://arxiv.org/html/2404.04393v1)

§4–5 Theorem 5.7 与编译构造、§6 与逻辑关系：将 C-RASP/时间计数逻辑编译到特定 future-masked softmax Transformer，利用同前缀分母比较计数。是给抽象模型的存在性下界，不是上界、任意长度有限精度鲁棒性或梯度训练能得到该电路。

### [Diffusion-KTO](https://arxiv.org/html/2404.04465v1)

§4、§5 表 1、附录表 2–3：SD v1.5 对 SFT、Diffusion-DPO 作同测试 prompt 生成，自动裁判及人评支持部分设置；成对来源转成单图标签不等真实单边反馈天然可比，utility/reference、标注分布、画质与 judge 仍须单核。

### [Diffusion-RWKV](https://arxiv.org/html/2404.04478v1)

§2.2–2.3、§3 表 2–4：对非因果图像去噪用双向的空间聚合，不直接搬 causal 文本 cache。CIFAR10、CelebA、ImageNet 256 比较样本与计算口径，部分模型宽度/参数并不匹配，FLOPs 降低不能证明吞吐、视觉质量各分布同时提高。

### [Q-PEFT](https://arxiv.org/html/2404.04522v1)

v1 方法与四个排序数据集：以 query 条件从候选文档取提示，再评分生成目标 query；与固定 prompt/重排基线相比只支持受测 IR 配方，增加每 query 的条件计算；打开查询本身这一混杂要求独立复核，不把重排收益理解为召回改善。

### [BeyondScene](https://arxiv.org/html/2404.04544v1)

§3–4、表 1–3：高频注入与 instance-aware refinement 组合；按人物数量/分辨率对照大图和视觉先验基线，人评偏好与全局 CLIP 分不一致。示例的最高分辨率并不是所有对照分辨率，分段开销和适用分布保留。

### [TempNet](https://arxiv.org/html/2404.04575v1)

§4–5、表 1–4：TempNet 可取冻结模型或联训；作者 GPT-2 消融拆出 robust objective 与温度预测，CLIP 检索与 AlpacaEval 得分不可跨任务合并。动态标度改 logits 分布，不等全局概率校准或稳定节省试验算力。

### [STEVE-2](https://arxiv.org/html/2404.04619v1)

§3–4、表 1–4：并行 Minecraft 场景中教师含外部专家，将多粒度指导迁入学生；导航/创建分别验，去掉专家或蒸馏的消融支持组合贡献。成功率、交互迭代与作品质量分属不同轴，环境外迁移未证。

### [VisReP](https://arxiv.org/html/2404.04627v1)

§3.2、§4.2–5、表 2–4：同 ViperGPT 骨架比较受训模型和 few-shot，GQA 等结果与功能组合对照并看；只有粗粒度真值，布尔/多选可长期奖励错误路径，迭代并不自动消除这些错误。

### [InitNO](https://arxiv.org/html/2404.04650v1)

§4–5、表 1：按 cross-attention 激活与冲突代理处理初始 latent，对比文本控制基线和小型用户研究。评价面向构图/目标词对齐；搜索与反向额外多步，不能推导采样速度、随机多样性或任意抽象指令收益。

### [Binary Classifier Optimization](https://arxiv.org/html/2404.04656v1)

§4.1–4.3、§5 表 1：二元分类 logit 作为隐式 reward，分别看 shift 与匹配同源分布。稳定的正负类概率并不证明同一 prompt 的反事实偏好；人工构造分布偏差和两个基础模型只是受测条件，自动 win-rate 不授通用对齐。

### [Cross-Lingual Knowledge Alignment](https://arxiv.org/html/2404.04659v1)

§3–6、表 2–4：中文持续和混合预训练及 instruction tuning 单独比较；虚构知识 plus 辅助推断证据中传导提升有限。不同语言分数提升并未把相同知识访问路径识别出来，也不能推出通用的跨语编辑保证。

### [Multicalibration for Confidence Scoring](https://arxiv.org/html/2404.04689v1)

§3–5、表 1–2及图 2：LLM 标注或 embedding 聚类构造校准组，对 MMLU 等题集多模型与普通校准基线比较；早停缓解小群过拟合，校准群语言模板和答对定义都要留存，不能保证未见类别或生产回复逐条正确。

### [ESPIM](https://arxiv.org/html/2404.04708v1)

§架构及评估：细粒度 interleave 使 broadcast 跨多行复用，已知稀疏结构可让编译期排程和 index ahead 预取；对 Newton 的证据出自模拟；可变化的激活稀疏、真实加速器功耗和端到端 Transformer Serving 仍未核。

### [PoLLMgraph](https://arxiv.org/html/2404.04722v1)

§3–4、表 1–4：同类 hidden access 使用静态 probe 作对照，白盒 HMM 在 TruthfulQA/HaluEval 受测条件可辨别部分结果；标签、训练类别、迁移以及开放云 API 不可同等，AUC 不是单回答事实认证。

### [Multilingual Brain Surgeon](https://arxiv.org/html/2404.04748v1)

§3–5、表 1–4：BLOOM-7b1 等上的 WANDA/SparseGPT/GPTQ 校准用不同语言选择；配比、相似度与低资源回归有关，覆盖少数语言的平均结果不能给所有语种或未知预训练分布通用最优比。

### [Lucky 52](https://arxiv.org/html/2404.04850v1)

§2–4、表 1–3：固定基础模型，多语 SFT 看 XCOPA/XStoryCloze/XWinograd 变化；语言份额、相关性与真实曝光纠缠，逐任务最优不同，不把实验上语言数写成编排规定。

### [Gaussian Shading](https://arxiv.org/html/2404.04956v1)

§3–4、表 1–4：理论针对初始 latent 的同分布条件；作者 SD1.4/2.0/2.1 的设定下报告固定低 FPR 的检出率，采样器/反演等改变检测效果。没有从分布相同推成逐图不变或绝对来源认证，不复述任何削弱追溯的操作。

### [MLaKE](https://arxiv.org/html/2404.04990v1)

§2–3、表 1–4：英语做指定编辑，其他语种问答；多跳问题并非五语逐题完全对齐，base 跨语 QA 能力本已不均。仅在方法/模型与所给语种样本支持边界，不能推导编辑器结构或语言家族全局迁移。

### [FGAIF](https://arxiv.org/html/2404.05046v1)

§4–5、表 1–4：存在、属性、关系三类 AI 标签构造不同监督，POPE/MMHal/CHAIR 等有删组件对照。AI 标签和裁判会共享偏差，奖模/rollout 成本不能从模型参数小推出，自动评价不等事实或不幻觉保证。

### [SEER-MoE](https://arxiv.org/html/2404.05089v1)

§3、§5 表 1–4：由校准路由计数选保留专家，再调模型恢复任务；软计数/全局删减有消融，单任务和 FLOPs 估计不等跨负载省时，未核 SRAM/HBM 数据路径或服务 SLO。

### [Model Collapse Statistical Analysis](https://arxiv.org/html/2404.05090v1)

§2–4，Thm 1–3、图 1–3：固定上下文离散 token、有限样本重新拟合，纯合成最终趋向吸收的点质量；给新采真实样本的混合场景有误差及样本量条件，比较基准含初代采样。小 Transformer 对照不能把理论混入真实 GPT，经验较好不是任意比率推荐。Ch27 已把递归、参数继承、人类锚与逐代回归分开，界留在日报的假设内。

### [DLoRA](https://arxiv.org/html/2404.05182v1)

§3–4、表 1–4：拆分训练职责，对同任务和算量预算核精度与资源；低预算有多任务反退，保留激活/梯度传输和往返费用，数据不直接传并不构成形式 DP，不采安全保证。

### [LLM Reasoners](https://arxiv.org/html/2404.05221v1)

§3–5、表 1–3：AutoRace 自动创建任务准则后由 GPT-4 判断，部分任务另有 oracle；统一库在多题型比较 CoT/ToT/RAP 等，世界模型误差和 reward 可靠性改变效果。策略之间调用预算/评价人口不自动相同，不把 judge 一致当证明。

### [LayoutLLM](https://arxiv.org/html/2404.05225v1)

§3–4、表 1–2：布局预训练和 SFT 的分项消融在 DocVQA/FUNSD 支持差额；LayoutCoT 坐标是模型产出的读区提议，不证明真的只从框内采证，受 OCR、分辨率和任务种类限制。

### [STSS](https://arxiv.org/html/2404.05337v1)

§3–5、表 2–4：会面约束等客观评分与语言 benchmark 配对比较，目标驱动模块改变执行；高语言分不足以说明状态完成。局限于沙箱任务、环境可记录事件与有限 agent，不声称普适社交测度。

### [Spatial Classifier-Free Guidance](https://arxiv.org/html/2404.05384v1)

§4–5、表 1–3及扩展试验：Stable Diffusion 等按模型/sampler/步数对比，有人评/ControlNet 对照；分区每步付费，attention 不是正确语义分割，错误区域和不同 CFG 值仍会损失全局构图。

### [Knowledge Capacity Scaling Laws](https://arxiv.org/html/2404.05405v1)

§2–6、Theorem 3.2、图 1 起：biography 控制集区分属性值、实体和多样性项，千次事实暴露非同于千遍语料，短训练及稀疏配置会变。约 2 bit/参数是受测协议附近经验结果，不采为普适模型容量、真实 Wikipedia 可容纳量或推理能力上限。

### [XL2Bench](https://arxiv.org/html/2404.05446v1)

§3–5、表 1–4：六模型/英文汉语，不同上下文窗口与任务评分协议，长篇小说、论文、法律对人评与 RAG 分开；总长度和需要跨段推理不是一个变量，数据污染缓解亦非保证无污染。

### [Reflection on Search Trees](https://arxiv.org/html/2404.05449v1)

§3–5、表 1–5：用较强模型总结搜过的状态来引导较弱模型；Blocksworld/GSM8K 等与单纯提示/样例指南对照，强教师、树搜索和历史成本应分账；不将历史经验当当前事实。

### [HAMMR](https://arxiv.org/html/2404.05465v1)

§3–4、表 2–4：统一多任务视觉问答中 naive ReAct 与分治的工具模型得到配对结果；层级还改变示例、可见工具与执行步数，专门 Agent 带额外调用，不能只凭平均改进签发更多层普遍胜出。

### [YieldLang](https://arxiv.org/pdf/2404.05499v1)

exact-v1 PDF §3.3 图 6/表 3、§4 的 coroutine parser 及 JSON/Mermaid 实验：括号微任务对 GPT-2/Gemma 测字符序列增长下的下一 token 违规风险，和后面生成实际 DSL 的接受率不是同一测量。固定可确定文字、暂停解析交给模型填槽并检验 grammar，能提高受测可解析率，但调用/采样预算、grammar 表达力及业务真值/调用权限仍需分别约束。

### [Interventional Reasoning](https://arxiv.org/html/2404.05545v1)

§3–6、表 1–4：confounding/mediation 和随机合成图用已知干预效果作标签；GPT-4 系列也受语义干扰，模型与替换设置交互。该受控任务适于测 shortcut，不是现实因果识别或替代实验。

### [DS-MoE](https://arxiv.org/html/2404.05567v1)

§3.2、§4 表 3/4/7：所有 expert 参与 soft mixture 训练并配 input–route 互信息目标；推理可定 K 或过概率阈值，变 K 使批处理形状不规则，作者部署实验一支保留全 attention experts。表 7 A100/H100 80GB、输入/输出各 1000、GPU 使用率阈 0.9，是选定 vLLM 模型和负载的比较，不与同模型纯 serving 切换同义，也没有线上 SLO。 已把该 train/infer 执行分叉写入 Ch21，和前文的低频专家不是无知识及相邻的独立 condenser 分支区隔。

### [UniFL](https://arxiv.org/html/2404.05595v1)

§4–6、表 1、附录 T2–3：SD1.5/SDXL 有分模块和用户调查；少步对比绑定各自 sampler 和多目标配置，用户偏好不等准确性，统计质量比较也不消除额外训练。

### [SpeechAlign](https://arxiv.org/html/2404.05600v1)

§2–4、表 1–3：比较 golden 与 synthetic AR 输出对 NAR 的影响，再在 LibriSpeech/VCTK 评估；小模型及主客观维度非同口径。反馈来自 codec 对比，不等覆盖所有听者偏好，也不验证身份和授权。

### [MULTIFLOW](https://arxiv.org/html/2404.05621v1)

§方法、表 1–3：BLIP/X-VLM 在固定 63%/75% 疏度上对比检索、问答、说明文字，dense 作上界，并测重要度和分配；权重归零不等物理压缩或硬件净加速。

### [MLP Can Be A Good Transformer Learner](https://arxiv.org/html/2404.05657v1)

§3–5、表 1–4：DeiT-B/ImageNet 与迁移有比较，特征熵代理并非注意力冗余的证明；训练/配置并未全等，视觉 encoder 结果不外推语言解码或整个模型驻留。

### [BinaryDM](https://arxiv.org/html/2404.05662v1)

§3–4、表 1–4：多基二值化与激活模仿、渐进初始化共同训练；CIFAR10/LSUN/ImageNet 等比较 FID 与 W1A4，FLOPs、存储估算不同于含量化转换的 GPU 延迟或生产画质。

### [MoMA](https://arxiv.org/html/2404.05674v1)

§3–4、表 1–4：模型离线训练后推理取单参考图，经特征 shortcut 注入扩散 attention；定量与人评/消融互证，但并非整个模型训练免费，参考图 identity fidelity 不等普遍保真或可安全复用。

### [ReasonEval](https://arxiv.org/html/2404.05692v1)

§3–5、表 1–4：人标与扰动检验两维级别，Math-Shepherd/PRM800K 的训练污染关系有标注；合成扰动、学得评分和逐题真推理不是同一概念，覆盖部分数学任务而非开放世界证明器。

### [Ferret-UI](https://arxiv.org/html/2404.05719v1)

§3–5、表 2–4：iOS/Android 的基本 pointing/OCR 与高级评价分开，换不同裁剪和数据有消融；局部像素代价、解析分辨率和受限评价，不能把截图识别等同动作真实执行。

### [MA-LMM](https://arxiv.org/html/2404.05726v1)

§3.2–3.3、§4.4 图 3/消融表与 LVU/Breakfast/COIN 主表：双 bank 从每帧向下一帧传历史，末帧读出固定 token 给 LLM，最相似相邻项合并保持顺序。100 帧下增至约 10–20 槽收益趋缓；串行编码全帧和合并仍计费，历史细节有损，不等实时长视频召回。

### [Magic-Boost 早期作者发布](https://arxiv.org/html/2404.06429v1)

[作者项目页](https://magic-research.github.io/magic-boost/)与 exact-v1 §3–4 图 2–4/表 1：用 Instant3D 粗物体与四视图作 anchor，融合跨视图 key/value 给精修。作者的等时预算对照并非所有指标均胜，去掉粗初始化也不能按少数范例下的开销外推。方法仍受参考不一致及逐对象优化约束，不回填 05-26 代码或后续 v2/v3。4 月 9 日归属取作者所记项目与论文公开日和同日具名工件，不用 arXiv 提交、收录或当前页面修订来推断每项实测的公开时点。

### [Gemini 1.5 Pro 开发接口与 Vertex 预览](https://developers.googleblog.com/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/)

正文的 Unlock new use cases / API Improvements 与 [Vertex 04-09 日志](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024)：Google Labs 的 Gemini API/AI Studio 有 speech；视频中的画面加 audio 首帖在 Studio 可用，Developer API 当时未承诺；Vertex `gemini-1.5-pro-preview-0409` 明列视频带 audio。JSON mode、system instructions、函数输出类型是各通道接口能力而非函数权限/语义校验。2 月的模型首介绍、4 月发布通道、后续 GA 分事件。无同配置性能对照。

### [Vertex Agent Builder 的依据检查接口](https://cloud.google.com/generative-ai-app-builder/docs/release-notes#April_09_2024)

04-09 日志的 Check Grounding 与 Ranking API：前者公共预览，接收给定 facts 检查文本；冲突引文是实验功能，后者文档重排 stateless 不要求提前 index。根据当前输入的事实校验不能建立原事实真值。独立的 [Search Grounding 发布](https://cloud.google.com/blog/products/ai-machine-learning/grounding-gen-ai-in-enterprise-truth)限 Gemini 1.0 Pro Preview，当时不是 1.5 也不是 GO-TO 证明；无受控公开检测能力比较。

### [Imagen 2 v006：seed 与默认配置契约变化](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024)

04-09 两个日志条目把确定性与 `imagegeneration@006` 默认水印限定绑定；这是 API 正确性变化，记录 model revision、请求配置与允许的运行条件才能谈重现。公告不证明其他版本、后端和设备可作 bitwise 重放，也没有新水印机制证据；不提供削弱追溯的操作。

### [Google Cloud TPU v5p / GKE 多主机部署 GA](https://cloud.google.com/blog/products/compute/whats-new-with-google-clouds-ai-hypercomputer-architecture)

原文 hardware 与 GKE 段：TPU v5p GA、GKE support GA、TPU multi-host serving GA 为相关支持事件；这里只确认声明的同组管理/监测接口，不能推出分布式检查实现、失败域处理、任意 tensor parallel 或 fleet SLO。A3 Mega 原文是下月 GA，JetStream/调度模式已分别有早期发布。

### [RecurrentGemma-2B 工件发布](https://developers.googleblog.com/en/gemma-family-expands-with-models-tailored-for-developers-and-researchers/)

Google 04-09 主文发布 2B 门控线性 recurrence 与局部 attention 的模型；[作者报告](https://storage.googleapis.com/deepmind-media/gemma/recurrentgemma-report.pdf)早期 2B 版本给质量及 TPU 执行条件，Griffin 机制此前已公开，4 月后续 arXiv 收录与 9B 不是本窗首次机制。注意 cache 净显存还包括局部窗口、固定递推状态和其他运行内存，厂商说明不当独立复现。

### [CodeGemma：FIM 续训与补全工件](https://huggingface.co/google/codegemma-2b)

[官方 04-09 发布](https://developers.googleblog.com/en/gemma-family-expands-with-models-tailored-for-developers-and-researchers/)区分 2B completion、7B 补全/生成、7B instruction 模型；作者 card 描述 FIM 和代码语料转换。FIM 是已有训练方法，贡献是可用模型/任务边界；不从访问受限的工件列表推断精确上传时间、相同服务吞吐或 safe code。

### [Intel Gaudi 3 架构公布](https://www.intc.com/news-events/press-releases/detail/1689/intel-unleashes-enterprise-ai-with-gaudi-3-ai-open-systems)

Intel IR 当日 `11:35 AM EDT` 即北京 04-09 23:35；正式公告及 [技术说明](https://www.intel.com/content/www/us/en/newsroom/news/vision-2024-gaudi-3-ai-accelerator.html) 辨认 HBM、矩阵计算和 Ethernet scale-out，厂商与 H100 的训练/推理百分比为 projection，不能当生产实测，OEM 上市也另有时间。无同版本 software stack、功率与 SLO 的独立证据。

### [下游模型变更后的防御性质量门](https://arxiv.org/abs/2404.04392v1)

仅核 v1 §3 的整体防御比较和 §4 结论：微调/量化模型族与外部防护是不同干预，有限设置的风险变化不代表可归因单一算法或已消除风险。保留制品级回归、外围强制和失败闭环的方向，不保留攻击样例、利用步骤或隐私提取材料。

### [Long-Horizon Quadruped Planning](https://arxiv.org/html/2404.05291v1)

§III–IV 表 I、实机对照：分别做语义/参数/代码的有限组合，和同低层技能的层次 RL 比较；三 seed 在两个日常实验任务，不能将模拟对照和实机演示拼称安全性或通用物理规划。只采用任务分解的角色和实验设计。

### [SafetyPrompts：安全评价覆盖审计](https://arxiv.org/html/2404.05399v1)

§2–5、表 2：目录在论文前已有公开版本，新增核的是 31 份模型发布材料的使用切片，不是列表首公开。24 份报告安全结果，只用了 12 个公开数据集，部分只用未公开材料，地区/语言覆盖也有限；这是研究审计而非某模型不安全的断言，不列操作性数据。

### [Zero-Shot Video Cross-Attention Editing](https://arxiv.org/html/2404.05519v1)

§3–4 图 2–4：同 prompt 例上早期公开 T2V 模型热图噪声更高，编辑幅度/时序一致性被限制；视频编辑对照多为定性，跨模型差还含数据、模型和训练变化，不能推出通用可控性或一个注意力因果路径。

### [Stable Diffusion 可插拔水印](https://arxiv.org/html/2404.05607v1)

§4–5 表 1–4：在 SD v1-1 学保护模块、在 v1-4/v1-5 迁移；统计视觉失真与检测分开，实际训练和跨版推理开销仍存在。有限版本共用结构不代表不同 VAE/path 免校准。仅保留防护设计与验证语义，不含规避内容。

### [模型来源保护在权重派生下的局限](https://arxiv.org/html/2404.05188v1)

§3–4 主表 4–5 只采用防御结论：在受测派生模型上两类来源保护的信号保持程度不同，因此需要独立制品追踪、误检检查和登记，用单信号无法裁决归属。仅两基础模型和作者的变体，指标不能证明通用持久性，不引用削弱保护的方法或配置。

### [The Fact Selection Problem](https://arxiv.org/html/2404.05520v1)

v1 §3–5 的 BugsInPy：在多种信息种类组合与多次请求里衡量通过既有测试的修订，不同问题最佳组合不同，收益对证据数量非单调。选择器预估的是受测代码维护设置，运行测试不是覆盖/安全保证；不转载目标缺陷、补丁或复现程序。

### [nanoLM v4](https://arxiv.org/html/2304.06875v4)

Replacement 事件；对读[前一版](https://arxiv.org/html/2304.06875v3)。§3.2、§4.1–4.2 图 4：较小宽度拟合，同架构各自比较宽度 8192。v3 的宽度变化、embedding 计数与 HP basin 讨论已存在；本窗新增分布训练和语料/架构 protocol。各组的 depth/数据、验证损失和硬件设置不同，不能由 v4 证明跨架构统一 scaling 或迁移实际算力账。

### [Symbolic Evaluation v2](https://arxiv.org/html/2305.12563v2)

Replacement 事件；对读[前一版](https://arxiv.org/html/2305.12563v1)。§3–4/附录：v1 无 GPT-3.5/GPT-4 对照；v2 加入 GPT ICL 并对扰动样例做算子序对分析，观察不同模型在相同表达下的泛化失败模式。Encoder 有微调、GPT few-shot，并非结构受控或任何数学题都失败。

### [TRAQ v2](https://arxiv.org/html/2307.04642v2)

Replacement 事件；对读[前一版](https://arxiv.org/html/2307.04642v1)。§3.1–3.3 Theorem 3、§4 与 §7：在 i.i.d. 和 retriever 最相关候选、generator 正确回答都可出现的正支持前提下，用 union bound 合并 error budgets；PAC 与边际覆盖分开。v1 已有语义聚类和独立 tuning set，v2 才将命题限到可生成覆盖并系统展开 PAC、Llama2 和多个公开 QA 对照。实验先筛满足支持的样本，不能转成线上真值或逐题保证。

### [Post-Fusion Fallback v2](https://arxiv.org/html/2308.12574v2)

Replacement 事件；对读[前一版](https://arxiv.org/html/2308.12574v1)。§3–4：v1 主对照 gpt-3.5-turbo-16k greedy；v2 分开有/无 gold passage、增跨模型答案与 §4.3–4.4 的 top-k/top-p 反侧，抽样增多边际收益衰减。即便取回正确段，多个答案的投票也可把它盖掉；‘unknown’ 是生成回退信号，不是校准真值，额外采样/融合付费。

### [HiCRISP v2](https://arxiv.org/html/2309.12089v2)

Replacement 事件；对读[前一版](https://arxiv.org/html/2309.12089v1)。§III-D/§IV-B 表 II：相较 v1 主要的 VirtualHome 高层对照，v2 用 Gazebo/Bullet 受测环境区分局部反馈启用与禁用。部分步骤和提示次数较低，但感知由人为给定描述，多步修正不保证恢复、实时或物理安全。

### [SALMONN v2](https://arxiv.org/html/2310.13289v2)

Replacement 事件；对读[前一版](https://arxiv.org/html/2310.13289v1)。§5.3 图 4 新增同任务有/无音频及 LoRA 缩放处理的响应 PPL 比较；原 v1 的十二条故事自训与听觉架构不是本日新机制。比较支持受测格式过拟合解释，不用 PPL 宣称无音频泛化、广泛逆转灾难遗忘或通用 LoRA 配方。

### [S3Eval v2](https://arxiv.org/html/2310.15147v2)

Replacement 事件；对读[前一版](https://arxiv.org/html/2310.15147v1)。§2.2 表 2、§3：v1 有长度与真实数据相关性剖面，但无独立命名且同模板的标准套件主表。v2 分开短/长段、同时设多种查询操作；相关性在给定模型/任务，合成标签易得不保证等价真实任务。

### [IterCQR v2](https://arxiv.org/html/2311.09820v2)

Replacement 事件；对读[前一版](https://arxiv.org/html/2311.09820v1)。§6 表 5：从同一模型出发，稠密和稀疏召回指标均有 MBR 对照；SCST 用采样，MBR 用 beam search，候选数也不同。因此新增是训练方案比较，不是仅调整奖励优化器的因果结果；不重收已有余弦指导机制。

### [FPGA Spatial Acceleration v2](https://arxiv.org/html/2312.15159v2)

Replacement 事件；对读[前一版](https://arxiv.org/html/2312.15159v1)。§VI-B–C 的 BERT W4A8/CoLA 对照和实际各 SLR 分段分析：区分片间串接和部分重叠、非线性接在 producer 后的开销；模型总线、逐层 off-chip 访问及低 bit 格式 / launch confound 保持。仅据作者 on-board encoder layer 与分析，未核完整 decoder、竞品同协议或 SLO。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。当前可执行的本窗工作已收尾。

- [DeepSeek](https://api-docs.deepseek.com/updates/)、[Kimi](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/)、[MiniMax](https://www.minimax.io/blog)缺覆盖北京时间 04-09 的机构技术档，不能用邻日正文、季度数字、流量或现行目录证明当日空白。取得原始技术目录捕获、作者带日期公告或可定界版本材料时仅重开 §2 对应行。
- [Seed 论文分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)与[博客分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true)分别缺 5、29 个身份和原公开日；取得遗失官方分页或具名当日发布后定点重开相应切片。
- 暂停的腾讯混元与 OpenReview 具名路径 `FDruZlKWUb`（含等价）只在明确恢复授权后重开；未计入覆盖。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

复算原榜 704／67／508 及报告归属：最终 58 个 New、1 个可确认首公开的 Cross-list、9 个实质 Replacement、1 项早先具名作者发布及 7 项官方发布材料；原始分组不是人工审阅分母。核对候选贡献与对应 §4、九项修订的独有增量、可恢复的来源停点和代表性排项；校准后排除了 DTC123／RoboMP2／CAMP 等仅靠任务应用的例子，以及 Radial 只有提议未验证可执行的选项。复核 Magic-Boost 作者原帖和提交锚点、独立的 Google 端点/默认行为、当日 DS-MoE 稀疏部署与 ScMoE 通信机制。只用精确来源支持局部结论，去掉了 Magic-Boost 配置不足以归因的耗时数字；水印和安全处只保留可分离的防御/版本边界。三处实际入书由未写入该处的 `apr10_v3` 逐段对照原文和邻段复核。未重读无关附件、未复现；外部归档限制见 §5。V3、链接、Markdown 与空白检查通过。
