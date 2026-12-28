# Daily Research — 2023-01-11

**规范：** V3
**窗口：** 2023-01-10 ～ 2023-01-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:49:37+08:00

## 1. 结论

提高近邻搜索精度不一定降低插值困惑度。Ch16 增补候选选择、打分和温度的区别。arXiv 宽表 598 项，主题筛选后 12 个家族完成审阅，1 项整合、11 项仅报告；另核实 MAQA 和图文检索的期刊扩展稿均已在窗前公开。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；无匹配条目 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；图像检索索引回填需核首发 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [当日 CS 三段公告及筛选](../_sources/daily-20230111/DISCOVERY.md)；按清单 12 类查模型、训练、推理、平台与 Agent，查完当日列表 | 已检查 | 仅限主题切片 |
| SRC-OPENREVIEW | 复查 MAQA 的工坊论坛存档、公开字段和论文表 4，见 §5 | 已检查 | 仅据此识别早稿 |
| 表外：[IEEE TPAMI](https://web.archive.org/web/20240709133747id_/https://ieeexplore.ieee.org/abstract/document/10005816/) | N231 对照原刊题名、摘要、DOI 和在线日期，见 §5 | 已检查 | 仅核该扩展稿 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Why do Nearest Neighbor Language Models Work? · 2301.02828v1](https://arxiv.org/html/2301.02828v1) | 2023-01-10 | 精确近邻不是插值困惑度的单调代理；要分开校准邻居与权重；3 + 2 + 2 = 7 | 深入完成 | 整合：MODEL-FFN [Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md#mlp-不必独自保存每条事实) |
| [Grokking modular arithmetic · 2301.02679v1](https://arxiv.org/html/2301.02679v1) | 2023-01-10 | 无显式正则仍可能出现迟发泛化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模算术构造限于特殊输入与激活。 |
| [FlexShard: Flexible Sharding for Industry-Scale Sequence Recommendation Models · 2301.02959v1](https://arxiv.org/html/2301.02959v1) | 2023-01-10 | 查表频率与节点带宽可共同决定副本放置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：访问及更新成本模型只据序列推荐验证。 |
| [Mind Reasoning Manners: Enhancing Type Perception for Generalized Zero-shot Logical Reasoning over Text · 2301.02983v1](https://arxiv.org/html/2301.02983v1) | 2023-01-10 | 随机测试可能掩盖未见推理类型退化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖 ReClor 类型划分。 |
| [InPars-Light: Cost-Effective Unsupervised Training of Efficient Rankers · 2301.02998v1](https://arxiv.org/html/2301.02998v1) | 2023-01-10 | 合成查询回查源文档改变小型重排器的收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限五个英文检索集。 |
| [Removing Non-Stationary Knowledge From Pre-Trained Language Models for Entity-Level Sentiment Classification in Finance · 2301.03136v1](https://arxiv.org/html/2301.03136v1) | 2023-01-10 | 实体扰动暴露预测依赖名称而非局部语境的风险；2 + 1 + 2 = 5 | 标准完成 | 仅报告：掩码也改变了输入格式。 |
| [Learning Bidirectional Action-Language Translation with Limited Supervision and Incongruent Extra Input · 2301.03353v1](https://arxiv.org/html/2301.03353v1) | 2023-01-10 | 哪一种模态提供冲突输入，会改变跨模态读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未单独识别注意力方向的影响。 |
| [Diffused Heads: Diffusion Models Beat GANs on Talking-Face Generation · 2301.03396v1](https://arxiv.org/html/2301.03396v1) | 2023-01-10 | 逐帧去噪与帧间自回归叠加，历史长度会改变运动稳定性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据限于有声人脸视频。 |
| [ERNIE 3.0 Tiny: Frustratingly Simple Method to Improve Task-Agnostic Distillation Generalization · 2301.03416v1](https://arxiv.org/html/2301.03416v1) | 2023-01-10 | 通用蒸馏还受教师此前接触的任务影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：教师训练预算和任务暴露未对齐。 |
| [An Impartial Transformer for Story Visualization · 2301.03563v1](https://arxiv.org/html/2301.03563v1) | 2023-01-10 | 共享上下文编码器不等于所有判别器都应回传；2 + 1 + 2 = 5 | 标准完成 | 仅报告：梯度冲突主要为定性观察。 |
| [Balance is Essence: Accelerating Sparse Training via Adaptive Gradient Correction · 2301.03573v1](https://arxiv.org/html/2301.03573v1) | 2023-01-10 | 稀疏训练中可按梯度相关性调节历史校正；2 + 1 + 2 = 5 | 标准完成 | 仅报告：收敛轮次不等于执行时间。 |
| [Doc2Query–: When Less is More · 2301.03266v1](https://arxiv.org/html/2301.03266v1) | 2023-01-10 | 在建索引前过滤生成查询，同时影响检索排名和存储；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索相关性不是事实核验。 |

## 4. 证据与知识整合

以下为作者实验或推导，未作复现。质量对照不据以比较部署速度；未列硬件、精度、批量等不作跨配置推断，非在线负载不适用服务并发、生成长度与 SLO。

### [Why do Nearest Neighbor Language Models Work? · 2301.02828v1](https://arxiv.org/html/2301.02828v1)

§3、§5 表 3、图 4–5：WikiText-103 的 268M Transformer 用约 1.5 亿 BPE token 构建约 300 GB 的库，取 1024 邻居，插值权重在开发集调。默认温度偏向 FAISS 近似打分；固定近似名单后分别扫温度，全量库改用精确距离略优，5% 子库相反。精确名单加精确距离仍未胜过近似名单配精确距离。正则化只是解释假设；建库、重取向量和重打分均有成本。Ch16 在近邻分布蒸馏前补充两种误差的分离，不把在线评价当成蒸馏效果。

### [Grokking modular arithmetic · 2301.02679v1](https://arxiv.org/html/2301.02679v1)

§2–4、式 4、图 1/3/4：无偏置两层 MLP、平方激活、MSE 和普通梯度下降下，训练拟合后才逐步出现周期特征，测试成绩后跳。作者给出模加法的一组构造，也观察到只记忆的轨迹；宽度、训练样本与优化器改变所需步数，不能把解析解当普遍的优化路径。

### [FlexShard: Flexible Sharding for Industry-Scale Sequence Recommendation Models · 2301.02959v1](https://arxiv.org/html/2301.02959v1)

§4.3–4.5、表 6：先复制热行，预算允许时把下一档行放在节点内分片、跨节点复制，冷行仍全局按行分。TorchRec、四节点各八张 A100 40 GB、本地批 4096，RM-1 对纯按行方案，两档与三档全局 All-to-All 流量分别少 53.7%、69.4%，另引入小 collective。§6.3 关闭缓存分配器后峰值低于预算，作者归因于复制开销估高。精度 Not Disclosed；未验证绑定输出头的语言词表。

### [Mind Reasoning Manners: Enhancing Type Perception for Generalized Zero-shot Logical Reasoning over Text · 2301.02983v1](https://arxiv.org/html/2301.02983v1)

§III-C 图 2：同超参、同训练样本量，RoBERTa 五次均值显示仅在已见类型训练，比混入全类型的对照更容易在留出类型掉分。表 IV 的 TaCo 通过类型感知重构和对比学习在六种划分改善均值；要额外构造类型，不能等同于脱离题型的开放推理。

### [InPars-Light: Cost-Effective Unsupervised Training of Efficient Rankers · 2301.02998v1](https://arxiv.org/html/2301.02998v1)

§3.3、§5.1 表 2：先用合成查询训练模型，再剔除原文档未排在前列的查询。MiniLM-L6-30M 三种子均值中，MS MARCO 的 MRR 由 0.2117 到 0.2336；回查与二次训练额外付费。表 3 为最优种子，不能替代均值；和原 InPars 还同时改变生成器、模型及重排深度，不能归为单一缩模或端到端 RAG 收益。

### [Removing Non-Stationary Knowledge From Pre-Trained Language Models for Entity-Level Sentiment Classification in Finance · 2301.03136v1](https://arxiv.org/html/2301.03136v1)

§5.2–6.1 表 4 对照韩语 KorFin-ASC 原集和扰动集，在输入位置遮住目标实体的模型更稳定；未遮盖基线另把目标名放在句尾。XLM-R 等的高增益同时有中间迁移训练，不能证明参数中的过时知识已移除，也不证明需要身份线索时应遮掉名称。

### [Learning Bidirectional Action-Language Translation with Limited Supervision and Incongruent Extra Input · 2301.03353v1](https://arxiv.org/html/2301.03353v1)

§3–5、图 5–7：PTAE 以语言作 Q、动作作 K/V，减少配对监督后，句子准确率和关节误差相对 PGAE 更稳。额外动作冲突比语言冲突更扰动输出；动作包含视觉与本体信息，通道内容不等，不能只归因于 K/V 身份。离线翻译还需单模态重构训练，不等真实闭环控制。

### [Diffused Heads: Diffusion Models Beat GANs on Talking-Face Generation · 2301.03396v1](https://arxiv.org/html/2301.03396v1)

§4.2、4.5、5.4–5.6：逐帧扩散用先前帧作条件。图 5 与历史消融中，零帧条件易抖，两帧较稳，三帧未训成功。表 3 在 LRW 观察到的灰度化收益不延续至 CREMA。每帧仍需反复去噪；训练读真帧，推理读生成帧，长序列会累积误差。

### [ERNIE 3.0 Tiny: Frustratingly Simple Method to Improve Task-Agnostic Distillation Generalization · 2301.03416v1](https://arxiv.org/html/2301.03416v1)

§3–4、表 1/2/4：先用约 50 项任务增强 RoBERTa Base 教师，再在预训练语料用 MiniLMv2 蒸馏注意力关系。相对原始 Base 及更大 Large 教师，学生在域内、域外汇总有优势。附录 A.4 要核教师接触的任务；§6 明示多任务微调开销，不能把通用蒸馏解释为无下游监督。

### [An Impartial Transformer for Story Visualization · 2301.03563v1](https://arxiv.org/html/2301.03563v1)

§4.1–4.4、图 4–5：CLEVR-SV 中生成器和单帧判别器共同更新编码器；再加入故事判别器梯度，作者观察到上下文表征错配。三路学习率另经调参，相邻和遮挡物体仍有语义混淆；不能从整套方法的感知分数推出唯一的梯度冲突原因。

### [Balance is Essence: Accelerating Sparse Training via Adaptive Gradient Correction · 2301.03573v1](https://arxiv.org/html/2301.03573v1)

§4–6 图 4、表 2–3：估计当前与历史梯度的相关性，再缩放旧梯度校正。99% 稀疏 BSR-Net 下 VGG-16、WRN-28-4 达到指定准确率所需轮次减少，RigL 对照并非每格都胜。理论以光滑损失和梯度有界为前提；额外状态与计算不因 epoch 下降而消失。

### [Doc2Query–: When Less is More · 2301.03266v1](https://arxiv.org/html/2301.03266v1)

§3 式 1、§5 表 1 和图 2：用相关性模型筛掉与原文不符的扩展查询后再拼入索引。MS MARCO Dev 上每篇生成 80 条、按 ELECTRA 全局得分只留前 30%，RR@10 从 0.279 到 0.323，索引词数也下降。离线仍付全量生成及打分费，低相关不必然是幻觉，DL’19、DL’20 的差异未达显著；不能据此担保回答真实性。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外早稿（N203）：[MAQA 的 OpenReview 存档](https://web.archive.org/web/20230531163029id_/https://openreview.net/forum?id=THVTj5ZwYu)中，`forumNote.id=THVTj5ZwYu`，`readers=["everyone"]`，[公开字段 odate](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public.md) 为 `1666290996426`，对应北京时间 2022-10-21。该记录有后续修改，只证明投稿已公开。[工坊稿](https://openreview.net/pdf?id=THVTj5ZwYu)和 [2301.03238v1](https://arxiv.org/pdf/2301.03238v1#page=6) 表 4 的 MT5-Base + VGGish 否定题对照一致，原问答、加入否定问答及模板训练分别为 0.218、0.814、0.690。该评测不在本窗重复计入，若处理原窗再核更早公开正文。

窗外修订（N231）：[2301.03344v1](https://arxiv.org/html/2301.03344v1) 相对 ICLR 2020 增加跨模态检索与跨任务实验。[IEEE 原刊存档](https://web.archive.org/web/20240709133747id_/https://ieeexplore.ieee.org/abstract/document/10005816/) 的同题扩展版 DOI 为 `10.1109/TPAMI.2023.3234170`，`displayPublicationDate` 为 04 January 2023。按在线日期归入 [1 月 5 日 Daily](../05/README.md)，不以 7 月卷期、Crossref 登记日或本次 arXiv 公告重复计入。

窗外：[Meta 回填论文](https://ai.meta.com/research/publications/online-backfilling-with-no-regret-for-large-scale-image-retrieval/)标 01-10，Publisher 为 arXiv，日期与 [2301.03767v1](https://arxiv.org/abs/2301.03767v1) 提交日同；01-14 目录存档未见该标题，01-31 目录才可见，不据此确定独立首发。按次日公告定点核查，如有独立更早正文再重开。BeamCLIP 已见 2022 NeurIPS 论文集，见 N74。

## 6. 复核

复核者：主协调者（非作者）

结论：通过

核机构窗口和三栏范围、12 项机制与对照限制、N45 撤回及 R564 纠错范围；校准追回 N92，后续按修订线索核回 N207，不把筛选后相关性当作事实性。抽查近邻温度、分片、蒸馏与查询过滤，核 Ch16 写后例子与蒸馏交接；早稿不确定项未采用，未重读所有附件。 V3 单份校验通过。

补核（2026-12-27T22:39:54+08:00）：early_audit 核对 12 项题名和版本、N203 的论坛公开字段及两稿表 4、N231 的原刊日期及 1 月 5 日归属，确认 8 个题名已补全，两项早稿均已去重。原候选、评分和 Books 处置不变。独立复核和 V3 校验通过。
