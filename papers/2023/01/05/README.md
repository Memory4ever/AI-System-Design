# Daily Research — 2023-01-05

**规范：** V3
**窗口：** 2023-01-04 ～ 2023-01-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:55:44+08:00

## 1. 结论

结构序列按键拆开不一定胜过逐记录编码，蒸馏也不宜默认取教师末层。arXiv 宽列表 320 条经主题筛选与标题查漏，5 个家族入选并完成标准审阅；各有任务、抽象模型或验证范围限制，均仅报告。机构历史索引缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；Yabble 反馈归纳案例，无新推理约束 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；多尺度 SVM 属图像小样本分类 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [发现与筛选](../_sources/daily-20230105/DISCOVERY.md)：单页三栏至 #320，按主题核题摘、修订和早稿 | 已检查 | 仅上述范围 |
| SRC-OPENREVIEW | [#46、79 论坛与会议日程](../_sources/daily-20230105/DISCOVERY.md)，只查早稿归属 | 已检查 | 非全站检索 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Detecting Information Relays in Deep Neural Networks](https://arxiv.org/pdf/2301.00911v1) | 2023-01-04 | 定位传递信息的节点后，仍需检验删除它是否有损；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小网离散统计受样本量和冗余限制 |
| [Semi-Structured Object Sequence Encoders](https://arxiv.org/pdf/2301.01015v1) | 2023-01-04 | 长结构序列容易被截断，可先按键建模时间再跨键聚合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖稳定键结构，任务间排序反转 |
| [A Theory of I/O-Efficient Sparse Neural Network Inference](https://arxiv.org/pdf/2301.01048v1) | 2023-01-04 | 稀疏推理不能只数权重，调度还要控制激活与部分和的搬运；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单次、等宽标量 I/O 模型不足以改变硬件上的调度选择 |
| [Speed up the inference of diffusion models via shortcut MCMC sampling](https://arxiv.org/pdf/2301.01206v1) | 2023-01-04 | 跳步采样的累计误差可在训练时用跨步重建约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成点集可视化不足以判断等质量推理收益 |
| [TinyMIM: An Empirical Study of Distilling MIM Pre-trained Models](https://arxiv.org/pdf/2301.01296v1) | 2023-01-04 | 师生深度不匹配时，蒸馏词元关系与教师层选择可分开验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：层位选择随任务而变，不固定蒸馏配方 |

## 4. 证据与知识整合

### [Detecting Information Relays in Deep Neural Networks](https://arxiv.org/pdf/2301.00911v1)

v1 图 6–7、附录 A。把隐藏节点分为候选中继与其余部分，在其余部分给定的条件下估计中继与输入、输出共享的信息，以贪心移除近似寻找中继组。在 MNIST 上，以拼接的十个子网为阳性对照，再看整体训练网络；图 6 的数字 1、节点 16 虽传信息，从中继集移除却不损失信息。逐次估计和搜索均有成本，冗余编码甚至可令贪心定位失败，不能据高分直接决定剪枝。

### [Semi-Structured Object Sequence Encoders](https://arxiv.org/pdf/2301.01015v1)

v1 方法与表 2–3。先将同一键的历次取值编码为序列，再让各键表示互相注意，两模块共享部分注意力头并交替训练。Cloud Service Logs 上相对不交替版本宏 F1 升高；Loghub 上却不及参数更少的逐记录视图。平铺 BERT 还受 512 词元截断影响，双编码器的容量和训练成本也不能忽略，不能把相对平铺的差值全归于共享头。

### [A Theory of I/O-Efficient Sparse Neural Network Inference](https://arxiv.org/pdf/2301.01048v1)

v1 §II–III、定理 1 式 (1)。连通前馈图有 W 条边、N 个神经元（含 I 个输入、S 个输出）。边连同索引与单个数值都计一格，快存至少三格，计算免费，慢存不限。权重、偏置与输入至少读 W+N 格，结果至少写 S 格；按目标节点拓扑序连续处理其入边，累加器留在快存，每条边至多读连接和源值各一次，每个非输入节点至多另读偏置和写回结果各一次，故最优总搬运在 W+N+S 与 2(W+N−I) 之间。重排本身、缓存行粒度和批间复用不在这项界内，不据此预报 GPU 加速。

### [Speed up the inference of diffusion models via shortcut MCMC sampling](https://arxiv.org/pdf/2301.01206v1)

v1 算法 1、图 3–4。除局部噪声预测损失，再随机抽取反向时点，用估计的干净样本构造下一状态，并惩罚最终重建偏差。作者用带傅里叶特征的三层 MLP、1,024 个旋涡点，在 200 步时间轴上取 10 步训练，比较跳步及全程推断与 VDM 的轨迹。图形提示较早恢复轮廓，训练却需展开多次预测，没有等质量耗时证据。

### [TinyMIM: An Empirical Study of Distilling MIM Pre-trained Models](https://arxiv.org/pdf/2301.01296v1)

v1 §3、表 7–10、12。学生可拟合教师的查询与键、值与值之间的关系分布，不必逐维复原特征。表 8 的 300 轮预训练比较中，ViT-B 在 ImageNet-1K 上关系蒸馏优于特征与分类词元蒸馏。以 24 层 MAE ViT-L 教 12 层 ViT-B，表 10 分类最高在第 21 层，ADE20K 分割在第 18 层，均非末层；正文笼统称第 18 层最佳，按表分任务保留。增加教师前向和关系计算不能省略，表 12 再加掩码重建也未胜过原图蒸馏。

## 5. 缺口与下一步

本窗无普通待办。

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外：§2 筛选记录 #46、79、102、179 和 #283 的旧更正应在各自早稿或首次更正的公开日核定处理；#283 后续表格变更另按 v4 公告日核验，不列入本窗。

## 6. 复核

复核者：主协调者（非作者）

结论：通过

核三栏范围、五项论证与限定、仅报告处置，抽核 DMOps、范围外任务、两项 ICLR 早稿及 #283 图示修正，未把不变的算法或会议状态计新。区分三格下的理论计量和硬件吞吐、TinyMIM 不同任务的教师层选择；未逐条重算宽表或复现实验。 V3 单份校验通过。
