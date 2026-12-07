# Daily Research — 2024-11-29

**规范：** V3
**窗口：** 2024-11-28 ～ 2024-11-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:46:43+08:00

## 1. 结论

**抢占的代价不只取决于暂停哪条请求，还取决于恢复时必须重新搬多少状态。** FastSwitch 将仍有效的 host KV 留作下一次换出的底稿，只补新段或失效段；它优化的是同一请求反复轮转的执行成本，不是跨请求 prefix hit 或公平性证明。已在 [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 补入这条边界。

另两项推理证据从不同位置缩减工作：MiniKV 先决定各层保留哪些 token，再对保留记录量化；SVIP 让 draft 决定何时停止提案，target 仍负责真正验证。视觉侧也有相同的分责问题：给每个帧附加发言判断不等于满足墙钟时限，用合成多视角补足重建也不增加真实观测。

本窗按材料家族入选 15 项，完成 1 项必要深入、14 项标准审阅。QwQ-32B-Preview 确认在窗口内发布开放权重；首版卡还明确记录了混语、循环推理和安全局限。只记录这个可查的版本事件，不从模型示例和作者评测倒推 RL 目标、预算或普遍胜率。各来源的历史留存边界、用户暂停项和复核见 §5、§6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 主题，同期 [官方 News RSS](https://openai.com/news/rss.xml) 的相关相邻条目由 11/21 Research 跳到 12/04；按带时区字段核日。 | 已检查 | 可见 RSS 不代表任何未入 feed 的页面。 |
| SRC-ANTHROPIC | [同期 Research](https://web.archive.org/web/20241201172924id_/https://www.anthropic.com/research) 最新 `postedOn` 为 11-19；[同期 News](https://web.archive.org/web/20241129235416id_/https://www.anthropic.com/news) 最近为 Styles `2024-11-26T16:00Z`，MCP 公告内部字段为 11-25 15:50Z，均不落窗，定点补查未见新增具名材料。 | 已检查 | 只覆盖实际恢复的官方目录与主题。 |
| SRC-GOOGLE-AI | [DeepMind Research/News](https://deepmind.google/blog/) 和 [Google Research Publications](https://research.google/pubs/) 可见索引，站点限时补检模型、多模态、训练与推理。CAT4D 从 arXiv 获得 v1，本窗口内未核到独立更早的 Google 站点发布。 | 受阻 | 两站目标日完整相关索引未恢复；不影响有独立直接证据的 CAT4D。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[官方检索第 11 页](https://ai.meta.com/global_search/?page=11) 跨 11-20 与 12-09–12，没有目标日定点线索；[12-02 官方 Blog 回放](https://web.archive.org/web/20241202065153id_/https://ai.meta.com/blog/)最晚 11-22，核归档内容而非抓取时间。 | 已检查 | 所查主题、可见研究索引及当期博客，不作全站穷尽。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml)（相邻为 11/15、12/25）、[QwQ 公告](https://qwenlm.github.io/blog/qwq-32b-preview/) 与 [窗口内首版模型卡](https://huggingface.co/Qwen/QwQ-32B-Preview/blob/fbc0ca8f1e38c503b659e72643d564b89f4c671e/README.md)。 | 已检查 | 发布事实可核，完整训练和基准条件未披露，不构成本次必要证据。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)、[API 更新史](https://api-docs.deepseek.com/updates/) 和当期官方域限定位；[R1-Lite Preview](https://www.deepseek.com/en/news/r1-lite-preview/) 的公告列 11/20，本窗未确认新技术事件。 | 受阻 | Research & News 可见索引未给本窗完整段。 |
| SRC-MOONSHOT | [Kimi 开放平台变更史](https://platform.kimi.com/blog/posts/changelog) 历史段 11/04→12/02；[MoonshotAI](https://github.com/MoonshotAI) 官方组织与同期技术线索补定位。 | 受阻 | API 日志区间内无列项，但未恢复 Kimi Blog/研究可见快照的当日历史段。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分离的同族内容，本窗未访问。仅核独立原文是否确有同族关系，不按集团名称扩张暂停。 | 受阻 | 待明确授权恢复，不能当作零命中。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) “全部”、[发布说明](https://docs.z.ai/release-notes/new-released) 与 [Agent OpenDay 原公告](https://www.zhipuai.cn/zh/news/68)。原公告 JSON 换算为北京 11/28；内测说明与实际活动不是同一事件。 | 受阻 | 已恢复一项原公告，未恢复 Research 全目录的目标日技术档。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 与 [研究/博客](https://seed.bytedance.com/en/research) 的 2024 US 年筛快照，读到越过 11/28 的日期区间；arXiv 所见 2411.17866v1 按同一论文家族处理。 | 已检查 | 官方年月目录是有界切片，不代表所有机构合著；详见来源记录。 |
| SRC-BAIDU-ERNIE | [文心 Research](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 和 [千帆年度原档 2024 年 11 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)。本日四条涉及从推理结果发起 SFT、数据配比、checkpoint 参数和 SDK/配额；未披露训练执行、血缘验证或调度的新机制，不列候选。 | 受阻 | 已核年度平台记录，未恢复文心研究技术博客目标日完整段。 |
| SRC-XIAOMI-MIMO | [XiaomiMiMo/MiMo](https://github.com/XiaomiMiMo/MiMo) 首代 MiMo 系列的公开日期远晚于本窗。 | 不适用 | 不代表小米其他研究不存在。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[官方组织](https://github.com/MiniMax-AI)及 [Agent Tech Blog](https://agent.minimax.io/docs/techblog) 可见索引；同期域限补检找到 [11/28 条款变更](https://chat.minimax.io/doc/terms-of-service.html)，不是模型/系统技术发布。 | 受阻 | 2024-11-28 的旧研究、Hailuo 模型公告历史段未恢复。 |
| SRC-ARXIV | [原始 Computer Science 公告留存](https://web.archive.org/web/20241129010043id_/https://arxiv.org/list/cs/new)，页题 Thursday, 28 November 2024。按 12 类对应主题检索，新投、跨列、替换分别定点补看。查询与停止点见 [来源记录](../_sources/daily-20241129/SOURCES.md)。 | 已检查 | 不宣称全学科召回；用户暂停及安全材料不由本行批准。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FastSwitch](https://arxiv.org/html/2411.18424v1) | 2024-11-28 | 同请求反复换出可保留有效的 host KV 副本，并将新段或失效段作为增量与异步搬运一起管理；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [MiniKV](https://arxiv.org/html/2411.18077v1) | 2024-11-28 | 将每层历史 token 保留量、保留记录的 2-bit 编码与融合读取分开选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [SVIP](https://arxiv.org/html/2411.18462v1) | 2024-11-28 | 用 draft 熵控制追加提案长度，验证提交仍交 target；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Distributed Sign Momentum with Local Steps](https://arxiv.org/html/2411.17866v1) | 2024-11-28 | 本地 optimizer 与基于平均位移的外层 sign momentum 分账，减少同步次数但改变优化轨迹；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Retrofitting (Large) Language Models with Dynamic Tokenization](https://arxiv.org/html/2411.18553v1) | 2024-11-28 | 词元边界可以在线变化，hypernetwork 产生输入 embedding，生成词表另作选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER`，[Ch11](../../../../books/part-02-model/11-tokenizer.md) |
| [MMDuet](https://arxiv.org/html/2411.17991v1) | 2024-11-28 | 在逐帧交错输入中独立决定是否发言，评测需要同时对账内容、时刻和重复生成；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Cross-modal Information Flow in Multimodal LLMs](https://arxiv.org/html/2411.18620v1) | 2024-11-28 | 分层阻断特定 token 组的 attention 边，检查视觉证据传到答案的阶段假设；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [VDMini](https://arxiv.org/html/2411.18375v1) | 2024-11-28 | 用逐帧与跨帧信号分开诊断视频扩散裁剪，并用双目标蒸馏找回质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CAT4D](https://arxiv.org/html/2411.18613v1) | 2024-11-28 | 让带姿态和时刻的补全视角成为显式动态重建的输入，合成证据不升格为环境真值；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [VisToG](https://arxiv.org/html/2411.17773v1) | 2024-11-28 | 在视觉编码器内学习分组，缩短交给语言端的序列，而非在连接器随机丢 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MAS-Attention](https://arxiv.org/html/2411.17720v1) | 2024-11-28 | 小片上容量下按依赖重叠矩阵与向量流，不靠近似替换 attention；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION`，[Ch14](../../../../books/part-02-model/14-self-attention.md) |
| [Lift3D](https://arxiv.org/html/2411.18623v1) | 2024-11-28 | 给 2D 预训练位置表示增加点云消费者，区分深度辅助适配和显式三维位置输入；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [PROGRESSOR](https://arxiv.org/html/2411.17764v1) | 2024-11-28 | 从人类视频学可迁移的任务进度 reward，并在 online RL 与真实离线策略训练中分开消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Critic-V](https://arxiv.org/html/2411.18203v1) | 2024-11-28 | 将图像可见的自然语言批改和答案生成分开，观察额外评审轮的收益及预算边界；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-REFLECTION`，[Ch80](../../../../books/part-07-agent/80-reflection.md) |
| [Efficient Self-Improvement in MLLMs](https://arxiv.org/html/2411.17760v1) | 2024-11-28 | 将用于构造偏好数据的 VLM 裁判换为对比式图文编码器，评估偏好反馈与任务效用应分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [FastSwitch](https://arxiv.org/html/2411.18424v1)

v1 §3.1–3.3、Alg. 1、§4 与 §5.3.3。动态 block group 加大 PCIe 搬运粒度；独立 swap manager 重叠搬运和别的请求的计算，冲突时需等搬运事件，未换入完成的请求不能回 running；将已换回请求的 CPU KV 副本保留，下次只补被覆盖或新增的段。Table 1 的 swap-out 对照为 122,030→58,187 块，累计换出延迟 15.5→6.7 s，不是整请求延迟。主测试为 LLaMA-8B/A10 24GB、Qwen-32B/A100 80GB、每卡 60 GB host swap、PCIe 4.0×16，ShareGPT 长度、Poisson 到达、离线预生成的 Random/Markov 优先级，与 vLLM 0.3.3 定制对照；不能把三个变化的端到端合计都归因于 host 副本，精度未披露。

深入仅针对书稿缺口：[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) “Age 只计等待多久”后一段，在下一条 SuperInfer 首次搬运前移之前，新增 FastSwitch 的**同一请求再次换出时复用有效状态**与 ready 语义。host 驻留、重叠带宽和同步等待均有成本；不存在从局部换出改善到公平性或生产 SLO 的推导。

### [MiniKV](https://arxiv.org/html/2411.18077v1)

v1 §3.2–3.3、§4.1–4.4/Alg. 1、§5.1–5.4/Tables 1–2。Prefill 融合计算提供不做逐行完整归一的列统计；它按层决定 heavy hitter 的保留量，而非逐层选择不同位宽。保留 KV 的主体编码为 2-bit（Key 按子通道组织，Value 按 token），scale/zero 和近期待批量压缩的缓冲仍用 FP16；Decode 将反量化与后续计算融合。稀疏选择的漏失与数值量化不可互相抵扣。例：4096 输入、512 生成口径下，作者估算 MiniKV 0.33 GB，对照全 KV 2.4 GB；在近似同容量 0.32 GB 的 H₂O 之外，KIVI 和 full 使用更大缓存。LongBench 的 LLaMA2-7B-chat 平均 34.65 vs full 35.19，但 Qasper 19.92 vs 22.78，不能用平均替代分项。此口径也不是并发、尾延迟或常驻全链状态。

[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩预算从单轴推进到-token--feature-二维) 已将 token 选取、存储格式、尾部和融合 kernel 分成不同约束；本证据保留为早期组合实例。

### [SVIP](https://arxiv.org/html/2411.18462v1)

v1 §2.2/Eq. 6、§3.1/Table 1、§3.3/Table 4。对 draft 分布的熵应用经经验近似的下界代理，过阈值时停止继续起草，已提出的 token 仍经过原 target verifier。SpecBench 主测温度 0；Qwen2.5 14B/0.5B 在单 A100 40GB 中相对 target-only 从固定长度的 1.07×到 1.29×，阈值从另 8 条 MT-Bench 样本选择。LLaMA-3 70B/8B 使用 5 张 A100 40GB，启发式对照有两个领域反胜。EAGLE-2 路径为降低条件分支代价改成隔两个 draft token 判断，不可据均值推出任意 batch、温度或引擎赚到净收益。

[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#verify-length-不是孤立的固定超参数) 已将深度作为 proposal 推进与验证容量的控制量，保留 target 的 correctness/commit 权。

### [Distributed Sign Momentum with Local Steps](https://arxiv.org/html/2411.17866v1)

v1 §2/Alg. 1、§3、§4/Figs. 1–2。worker 从共同参数用本地 AdamW 走若干步；同步时聚合本地位移，外层优化器再对聚合位移形成动量并取 sign 更新。取 sign 并非在 worker 之间只传一位。OpenWebText 的 GPT-2 125M/355M/770M 从头训练，1024 context、总 batch 480、100k 步，8 或 16 worker。间隔 12/24/36 时作者均观察到低于 SlowMo 的验证 loss；两法差距会随间隔增长缩小，与同步 AdamW 仍可有差距。间隔降低的是同步次数，不等网络字节或到目标质量的墙钟同比降低；理论速率只覆盖特定随机化 sign 加本地 SGD，不能给 AdamW 实验路径签同一证明。

[Ch36](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合) 已解释局部步如何改变求梯度的位置，以及内外 optimizer、drift 和同步成本要分别计算。

### [Retrofitting (Large) Language Models with Dynamic Tokenization](https://arxiv.org/html/2411.18553v1)

v1 §3–5/Tables 1–3、Fig. 5。XLM-R 批内贪心合并常见子词序列，HN 动态算未在原表中的 embedding，任务与切分用 LoRA 适配；XNLI 的平均长度 −22.5% 伴绝对准确率 −1.9 pp，不是每种语言持平。Mistral-7B 另用最长前缀切分压缩 Prefill；输出可以保留原始词表/embedding，也可用 HN 权重和 ScaNN 近邻检索 1M 词表。MT-Bench 无额外采样控制时，原表/原 embedding 7.54，LP/HN/1M/ScaNN 6.26；后者并非对前者只换一个变量，重复惩罚与采样设置也会改变分数。没有把合并、HN、索引和生成一起计费的生产延迟或加速保证。

[Ch11](../../../../books/part-02-model/11-tokenizer.md#tokenizer-与-checkpoint-是联合行为接口) 已区分动态 codebook 的输入合并与输出竞争、位置/embedding 共同身份；本文不提供可热替换的通用接口，保留其受限实现作例。

### [MMDuet](https://arxiv.org/html/2411.17991v1)

v1 §§3–5/Listing 1、§6.3/Table 4。视频帧持续写入 KV 并与用户/模型文本交错；帧级 informative / relevance 分数触发解码，不是下代 MMDuet2 的显式 `NO REPLY` token。MAGQA 中阈值松一点可提高分数但会产生更多重复；Table 4 阈值 0.3 的每例用时为全文后答基线的 2.73 倍，不是低延迟证明，两种路径也没有相同的实时输入权限。决定发言的内容与时间标注成本皆存在，采样频率和视频时间不能替代墙钟。

[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) MMDuet2 段已明确阈值门与直接发言动作的差别，并分开实际到达、发言去重、真实时钟和提交权限。

### [Cross-modal Information Flow in Multimodal LLMs](https://arxiv.org/html/2411.18620v1)

v1 §§3.2–6/Appendix B、E。在 LLaVA 系列的特定 VQA 设置中按窗口屏蔽 image→question 或相关位置的 attention 边，记录同一原预测答案词概率的变化（不是对其准确率重标定）。主文以 LLaVA-1.5-13B 为主；结果区分早期较全局视觉信号、中层更相关的局部信号、最终位置读出。多个层和其他通路可补偿，屏蔽同时改变剩余注意力的归一，不证明每个模型必须按此分工，更不能据此安全删层或确认事实 grounding。该读数作为分层干预诊断保留，不采用固定层位结论。

### [VDMini](https://arxiv.org/html/2411.18375v1)

v1 §3.2–3.3 与 §4/Tables 3、5–7。U-Net 不对称移除块，用单帧特征蒸馏和多帧对抗项分别约束重训。在受测单 A100 上，SF-V 与 VDMini-I2V 都用一步，345 vs 512 ms，FVD 却从 166.26 变为 198.13；与 16-step SVD 的倍率不能说成同实验验证了剪枝。T2V-Turbo-v2 对照 2554.05→1662.26 ms，VBench Quality 降、Semantic 小升，另有 8×A100 训练和 VAE 相关费用。只保留两轴验收的工作点，不能拿一个 U-Net 的层位切分作视频 DiT 普遍规则，故不写 Books。

### [CAT4D](https://arxiv.org/html/2411.18613v1)

v1 §3.1、§3.3–3.5、§4/Tables 4–5、§5。多视角视频扩散按指定相机和时间合成缺少的相机—时刻观测，对其优化可变形 3D Gaussian；交替采样维护一致性，不是用于 roll forward 的动作条件转移。在 DyCheck 五个双同步相机场景，masked PSNR 17.39 vs 自家不使用生成视角的 4D-GS 16.54；Shape-of-Motion 的 mSSIM 0.630 高于作者的 0.607，MoSca 使用额外信号/不同分辨率也不能作为全预算匹配。作者说明时间外推和遮挡时相机—时间因素分离会失败。

[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#视觉逼真与三维一致性是两份不同证据) 已在显式重建和补齐分支区分真实观测、合成视图、几何一致性与 action-conditioned 状态。

### [VisToG](https://arxiv.org/html/2411.17773v1)

v1 §3.2–3.3、§4/Tables 1–2、Fig. 4。把额外语义 token 插到预训练视觉 encoder 内，用隔离式 attention 分组，接口向语言端交付 128/64 个分组 token；不能由此认为视觉 encoder 已不再处理原输入 patch。LLaVA-1.5 对照按相同可恢复训练数据重训，评估 GQA、TextVQA、POPE 等，与随机丢弃和 Q-Former 比较；作者的 98.1% 是跨不同指标相对全量 baseline 的保留率，不意味着每项只降 1.9%。受限模型和训练人口支持连接器前的压缩选择，不提供小目标可逆、整类视觉模型或服务收益的新定律。

### [MAS-Attention](https://arxiv.org/html/2411.17720v1)

v1 §3–4、§5/Tables 1–3/Fig. 5。针对片上空间有限且有独立 vector 与 matrix 单元的边缘加速器分层 tile，再按依赖安排矩阵操作与向量 softmax 两条流。Tables 2–3 的周期/能耗分析与 Huawei MatePad Pro 13.2 DaVinci 实验是不同证据；Fig. 5 对 FLAT 的归一耗时优势受网络和 tile 形状限制，不是数据中心吞吐或生产 SLO。较小 tile 省状态但增加调度与搬运，输出“精确”是算法不改变 attention，并不证明硬件间逐 bit 相同。

[Ch14](../../../../books/part-02-model/14-self-attention.md#flashattention-优化的是执行不是模型语义) 已区分 attention 语义与分块/片上 IO；保留此异构边缘工作点，不复刻平台调度配方。

### [Lift3D](https://arxiv.org/html/2411.18623v1)

v1 §3、§4/Tables 1–2、§5。通过 affordance patch 遮蔽和深度重建适配 2D 视觉先验，再按位置映射让 2D 预训练 encoder 消费 3D 点云，用于下游操作策略；不是将图像上采样成为点云。DINOv2 分支在 MetaWorld、Adroit 的 Table 1 是有限的模拟比较；真实实验每任务用对应数据训练、不同位置测 20 次，wipe table 仍只有约 40% 成功。作者明确未能处理语言条件，故不称 VLA、跨任意动作泛化或物理安全；此定点适配记录不改 Ch26。

### [PROGRESSOR](https://arxiv.org/html/2411.17764v1)

v1 §4/Alg. 1、§5.1–5.2/Figs. 5–6。以初始、当前与目标帧为条件在大规模人类视频上学习阶段进度，在线仿真把偏离示范分布的观察加入 reward 更新；真实机器人部分是以视频学来的 reward 对既有带动作示范做 RWR-ACT，不是已在真实世界证明在线自我纠偏，且需要任务级示范（各 20 条成功/失败）。R3M 和 VIP 的预训练素材/协议不同；四个实际任务的对照不证明人类—机器人表征无条件迁移，更不证明进度是物理安全或真实奖励。只在日报保留两种消费路径的差别。

### [Critic-V](https://arxiv.org/html/2411.18203v1)

v1 §2、§3.1–3.2/Tables 1–2。Reasoner 与独立 Critic 消费图文，Critic 用插入人工生成错误并排序的偏好样本做 DPO，交给 Reasoner 的是自然语言反馈而非执行权限。评估接近 greedy 的两轮对话中，Qwen2-VL/DeepSeek-VL 等在若干基准有改善；相对裸模型多 critic 与再生成一轮，不能把所有提升归因 DPO 或声称等预算提升，错误插入的覆盖也不等真实错误空间。

[Ch80](../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值) 已要求以独立信息增量、部署时反馈权限及反思全成本确认净收益，不按步骤名称授可靠性。

### [Efficient Self-Improvement in MLLMs](https://arxiv.org/html/2411.17760v1)

v1 §§3–4/Tables 1–2、Fig. 7。在 LLaVA-1.5-13B 的偏好构造中，图文对比编码器核先验分差、筛选或交换偏好对；它替代的是构造反馈时的 VLM judge，未去掉 evaluator 或人工依赖。批次样本源自指令集，DPO 使用 8×A100 80GB，Object HallBench 按对象幻觉、150 张 IC 图像另检查覆盖；有限消融支持其设计，不把相似度当事实、不把自制集当开放人口的普遍改善。只报告该反馈成本与支持集，不采用其阈值或训练配方。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- **官方历史索引。** §2 单列 Google AI、DeepSeek、Kimi、Z.ai、ERNIE、MiniMax 未恢复的研究目录切片。只在获得对应源目标日的官方索引页、带时区的历史发布 feed/快照，或具名候选的可核作者公告时定点重开相应行。不用当前页面、关键词零命中、条款或 API 记录推论该机构全源零发。Z.ai 已核的原公告只保发布/内测事实；[12/30 回顾](https://www.zhipuai.cn/zh/news/76) 所述 11/29 活动不扩入本窗。
- **用户暂停。** SRC-TENCENT-HUNYUAN 整源及不可分离同族，另有用户指定单项 OpenReview 暂停，未查询或借镜像恢复；若需重启，先有用户明确重开，再只处理真实同族和日期，不扩到独立 arXiv 项。AI for Science 仍处项目阶段边界。

这些保留项不作正面材料、Books 依据或“无遗漏”断言。

## 6. 复核

复核者：主智能体（独立于当日报告作者）

结论：通过

从实际 `Thursday, 28 November` 的原榜 New 段逐一核 15 个身份、日期和 V3 审阅深度。回查 FastSwitch §3.2–3.3 的 copy、冲突及 ready 条件；核 MiniKV 的层内保留量并非层间换位宽、SVIP 的 draft 决策不是 target 验证，CAT4D 的合成观测仍为模型输出。抽检修订、文本重合、受限任务与安全分支的排除，区分 QwQ 可核权重和未披露训练、智谱公告与活动；补证 Anthropic 和 Meta 的历史官方页面、百度实际 11-28 四条。Ch56 写入段经非作者以 v1 和前后文 POST；14 项未默认升级深审。V3 与新文件空白检查通过，未主张外部保留项已获证。
