# Daily Research — 2024-01-11

**规范：** V3
**窗口：** 2024-01-10 ～ 2024-01-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T20:26:27+08:00

## 1. 结论

1. 线性注意的长窗吞吐改善来自跨块状态和块内并行的配合，不等总训练时长恒定；注意权重的低通谱也不能替带残差和投影的完整更新作判决。这是两个不同的架构问题。
2. 固定 rank、可训参数数、训练显存和结果质量必须分别配平：COLA 多轮合并与 RoSA 固定稀疏支集改变的是不同约束；DP-ZO 又调换了私有更新所需的计算路径和会计对象。
3. 长文稿反馈、受控桌面重规划与普通代码调试分别暴露了证据可见性、观测时机和反馈类型的边界，不互相借用安全、正确性或生产成本结论。

01-10 CS 官榜 221 New、33 Cross、192 Replace，共 446 个去重记录；这是约定主题检索的原池，不是逐篇审阅数。§3–4 的 20 个候选家族均经独立复核，包括最后补入的 E2S2 重要修订。[独立最终核查](../_sources/daily-20240111/INDEPENDENT_FINAL_CHECK.md)确认来源停止范围、代表性排除和最终候选，并通过 Ch14 的联合谱、Ch72 的零阶隐私会计、Ch30 的双支路适配三处实际写入。未恢复的历史目录和无法确认的旧稿差额保持隔离，既不作正面证据，也不算零命中。

## 2. 来源覆盖

日窗为北京时间 01-10 的完整自然日，即 UTC `[2024-01-09T16:00Z, 2024-01-10T16:00Z)`。逐入口原件、停止点与可接受恢复条件见[来源记录](../_sources/daily-20240111/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 的本窗两条对读 [Store](https://openai.com/index/introducing-the-gpt-store/) 和 [Team](https://openai.com/index/introducing-chatgpt-team/) 正文。 | 已检查 | Team 只作同日工作区旁证。 |
| SRC-ANTHROPIC | [01-19 回放的 Research](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research) 实得 32 个带日期链接、无下一页，最近两个为 01-14 与 12-07，夹住目标日；[01-17 News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 可见最晚 12-19，不取代 Research。 | 已检查 | 仅可见研究发布切片；不将其推广为任意公开渠道。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 7 页](https://deepmind.google/research/publications/page/7/) 夹界，仅范围外神经科学；[Google Research Blog 月页](https://www.research.google/blog/2024/01/) 跨过目标日。 | 受阻 | [01-18 论文目录回放](https://web.archive.org/web/20240118124302id_/https://research.google/pubs/) 有筛选项但没有可用的带日期结果；待恢复历史结果页。 |
| SRC-META-AI | [同期 Research 回放](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/) 是精选，另核 [01-13 Meta Research publications](https://web.archive.org/web/20240113132033id_/https://research.facebook.com/publications/) 的年份导航。 | 受阻 | 2024 年份结果页无同期回放，当前主页和窗前博客分页均不足以证明目标日。 |
| SRC-QWEN | [01-30 官方博客回放](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/) 的五项至末页，2024 最早 01-23；Qwen/Qwen-VL 默认分支精确 UTC 查询为空。 | 已检查 | 仅博客及两个公开默认分支的可见切片，不等于其他项目、私有或历史 push 记录。 |
| SRC-DEEPSEEK | [DeepSeek LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 默认分支窗口为空；DeepSeekMoE repo 创建元数据不代表公开，[v1 提交](https://arxiv.org/abs/2401.06066) 与实际可见最早默认分支提交均窗外。 | 受阻 | 同期官网日窗或带可归日发布日期的官方发布原件。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 可见内容始于 2025 年，组织仓库首屏不是公开历史。 | 受阻 | 同期列表或确题官方原文、日期。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 不适用 | 仅对本次执行的明确豁免，不是来源历史不存在。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 可见近期内容，ChatGLM3 默认分支当窗查询为空。 | 受阻 | 早期研究与公开发布清单缺目标日期。 |
| SRC-BYTEDANCE-SEED | [Seed 目录](https://seed.bytedance.com/en/public_papers) 原接口 0/20/40 页，US type 1 实得 47 个、宣告 52，最早 01-18 16:00Z；其余类别同样只判可见实体。 | 受阻 | 目标日历史列表或补齐服务未返回的实体；方舟公告不是 Seed 目录。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/) 返回现行动态；ERNIE 默认分支查询为空。 | 受阻 | 早期技术博客缺日期目录或可自证日期的具体发布稿。 |
| SRC-XIAOMI-MIMO | [MiMo 公开项目](https://api.github.com/repos/XiaomiMiMo/MiMo) 官方仓库创建于 2025-04-26。 | 不适用 | 只对清单所指 MiMo 项目，不外推至 2024 年小米研究。 |
| SRC-MINIMAX | 英中官方技术博客的可见列表未覆盖 2024-01；最近可查的英文博客回放为 2026 年。 | 受阻 | 早期公开原件或有起止边界的日期列表。 |
| SRC-ARXIV | [01-10 CS 原榜 05:08:06Z](https://web.archive.org/web/20240110050806id_/https://arxiv.org/list/cs/new)，全三栏日期一致，221/33/192、末项 `2401.03988`，无下一页。按清单主题跨三栏补看题名与有意义的修订。 | 已检查 | 不宣称全站召回；重要排除和具名修订证据还需独立复核。 |
| SRC-OPENREVIEW | 按需定点对读两篇 ICLR 2024 的官方 forum 回放：[Chain-of-Table](https://web.archive.org/web/20240330113726id_/https://openreview.net/forum?id=4L0xnS4GQM) 和 [MAGNeT](https://web.archive.org/web/20240422213416id_/https://openreview.net/forum?id=Ny8NiVfi95)。 | 受阻 | 有早期公开 note 的 `odate`，无可用的当时匿名 PDF/精确版本链；不从接收日期或当前稿推匿名版本内容。 |
| 表外：[ACM CIKM 2023 / G-Meta](https://www.sigweb.hosting.acm.org/toc/cikm23.html) | 为 01-10 榜位 N80 的可能更早正文定点核同题、同作者、同机制和出版方登记。 | 受阻 | 已排除首发；会议确版正文未取得，不能断言日窗 arXiv 的图 4 有新增。 |
| 表外：[AI Alliance / MERA](https://a-ai.ru/?page_id=2216) | 为 N153 定点核组织方 2023-11-22 官方发布及项目历史；早期基准介绍与 01-10 方法论文不是同一事件。 | 受阻 | 本窗终态保留，不纳入候选或 Books；仅在取得同期任务、脚本、榜单或可信确版差分后，重开论文 T1–2 的实质增量判断。 |

## 3. 候选与判断

下表复用首批 7 项、第二批 12 项的独立证据和[最后一项 E2S2 的独立核查](../_sources/daily-20240111/INDEPENDENT_FINAL_CHECK.md)。修订只计当窗差额；两项较早公开者只在 §5 保留终态与触发条件。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Chain of LoRA v1](https://arxiv.org/html/2401.04151v1) | 2024-01-10 | 向已吸收前轮增量的模型继续分轮低秩适配；2+2+2=6 | 标准完成 | 仅报告：周期低秩合并有前序，不从应用结果单立机制 |
| [RePLan v1](https://arxiv.org/html/2401.04157v1) | 2024-01-10 | 将受控桌面反馈拆成观察和失败判定再重规划；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#skill-schema-必须先声明-geometric-contract) |
| [MARG v1](https://arxiv.org/html/2401.04259v1) | 2024-01-10 | 长文分视图与评论职责分别分工；2+2+2=6 | 标准完成 | 仅报告：预算不匹配，未超出现有角色与新增信息验收 |
| [Transformer Oversmoothing v1](https://arxiv.org/html/2401.04301v1) | 2024-01-10 | 残差更新联合谱区分平滑与锐化分支；2+2+3=7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14 联合谱例](../../../../books/part-02-model/14-self-attention.md#从路由矩阵到表示动力学的诊断边界) |
| [DP-ZO v1](https://arxiv.org/html/2401.04343v1) | 2024-01-10 | 零阶前向的逐例方向统计可单独界定为隐私化对象；3+2+2=7 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72 零阶隐私会计](../../../../books/part-06-ai-infrastructure/72-security.md#privacy-accountant-必须与真实实现同构) |
| [Lightning Attention-2 v1](https://arxiv.org/html/2401.04658v1) | 2024-01-10 | 因果块内与跨块递推分工，减少前缀累加的执行负担；3+2+2=7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) 的分块递推与显式历史共存 |
| [RoSA v1](https://arxiv.org/html/2401.04679v1) | 2024-01-10 | 固定基座上联合训练低秩和固定稀疏支集；2+2+2=6 | 深入完成 | 整合：`TRAIN-LORA` [Ch30 联合支路与预算](../../../../books/part-04-training-system/30-lora.md#adaptation-support-与-support-内变换应分开) |
| [Quantized Diffusion Personalization v1](https://arxiv.org/html/2401.04339v1) | 2024-01-10 | 区分中段训练全程消费与分时段 scale 切换；2+2+2=6 | 标准完成 | 仅报告：量化 scale 的具体反例，未建立现实成本优势 |
| [ReCo v1](https://arxiv.org/html/2401.04514v1) | 2024-01-10 | 两侧生成用于缩小检索表述差异，同时保留原代码与查询；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 生成辅助表示](../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实) |
| [Agency through Negotiations v1](https://arxiv.org/html/2401.04536v1) | 2024-01-10 | 用受控文本成对评估区分完成、结果和配对；1+2+2=5 | 标准完成 | 仅报告：限定实验人口，不转入操作知识 |
| [EDA-DM v1](https://arxiv.org/html/2401.04585v1) | 2024-01-10 | 分离去噪激活的校准样本和重构层次；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 校准](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替) |
| [DebugBench v1](https://arxiv.org/html/2401.04621v1) | 2024-01-10 | 将普通调试反馈按错误类型及执行结果分开；1+2+2=5 | 标准完成 | 仅报告：具体任务的反馈反侧，自身不改评估设施 |
| [Editing Can Hurt General Abilities v1](https://arxiv.org/html/2401.04700v1) | 2024-01-10 | 对模型编辑的步次/批量和非目标能力分别检查；2+2+2=6 | 标准完成 | 仅报告：补回归证据，不重复既有分布/任务验收 |
| [HiRace v1](https://arxiv.org/html/2401.04701v1) | 2024-01-10 | 在限定同步模型下用固定访问记录比较动态竞态诊断开销；2+2+2=6 | 标准完成 | 仅报告：通用 GPU 检测结果，未建立 LLM 生产执行路径的新职责 |
| [ZEST v1](https://arxiv.org/html/2401.04511v1) | 2024-01-10 | 分开评价普通音频内容保真及表达条件；1+2+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 说话者状态](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#角色意图与说话者状态) |
| [GPT Store](https://openai.com/index/introducing-the-gpt-store/) | 2024-01-10 | 产品将公共分发、创建者审核与私有工作区区分；1+2+2=5 | 标准完成 | 仅报告：官方发布策略，不增内部机制或实证安全 |
| [Auditing and Generating Synthetic Data v3](https://arxiv.org/html/2304.10819v3) | 2024-01-10 | 重要修订 v2→v3：新增自然图像的换域与噪声对照；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 分布](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [Risk Assessment and Statistical Significance v2](https://arxiv.org/html/2310.07132v2) | 2024-01-10 | 重要修订 v1→v2：排名方法增加实测成本与一致性；不重复评分 | 深入完成 | 仅报告：单榜分数和多指标聚合各有明确局部边界 |
| [mPLUG-PaperOwl v2](https://arxiv.org/html/2311.18248v2) | 2024-01-10 | 重要修订 v1→v2：更正数据统计、主结果与消融结论；不重复评分 | 深入完成 | 仅报告：用来约束 v1 引用，不按修订结果推新设计 |
| [E2S2 v3](https://arxiv.org/html/2205.14912v3) | 2024-01-10 | 重要修订 v2→v3：增加随机初始化的预训练对照；不重复评分 | 深入完成 | 仅报告：新增适用性反例，短训练及正文/表格分支冲突不足以改写 Ch28 |

## 4. 证据与知识整合

### [Chain of LoRA v1](https://arxiv.org/html/2401.04151v1)

§3.2/图 1 先冻结当前基座，训练一轮 `B_i A_i` 并合入，再以零增量的新因子和重置的 optimizer 开下一轮。最终相对原基座是各轮增量之和，不能把单轮的秩上限施加给整条链，也不能从上界推出实际达到该秩。§§5–6/T1–2 对比每轮/常规 LoRA 同 rank 8 和相同 epoch 数；Llama2-7B 的 RTE 82.09→85.70，SST-2 都是 95.82，等 epoch 不是合并、重置与真实 wall time 的配平；无独立消融给这些因素归因。Ch30 的[训练 Rank、部署 Rank 与分配预算](../../../../books/part-04-training-system/30-lora.md#训练-rank部署-rank-与分配预算)已拆训练状态和最终产物。更早的 [ReLoRA](https://arxiv.org/abs/2307.05695v1) 已有低秩更新获取高秩累计的思路；COLA 保留为下游适配证据，不作首创或另写知识块。

### [RePLan v1](https://arxiv.org/html/2401.04157v1)

§3 的 verifier 判断预期动作结果是否达成，perceiver 提供新观测，规划器消费失败反馈而不是仅延长原文本计划。T1 受控良性桌面七项各十次：完整 88.6%，去 verifier/去 perceiver/不 replan 分别 74.3/42.9/34.3%；任务 6 去 verifier 为 100%、完整仅 90%。由此支持该任务组的组件必要性证据，而非三个贡献可加或任何动作可安全执行；额外观测、判断与重规划调用都应计时，完成率不测物理安全、停止可靠性或无人接管资格。Ch26 现有[几何技能合同及相邻反馈论证](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#skill-schema-必须先声明-geometric-contract)已区分提案、新观测、动作门与接管，不把案例写成通用安全流程。

### [MARG v1](https://arxiv.org/html/2401.04259v1)

§§4、6–7 将长稿分给不同工作视图，再按评论任务专门化，不是把同一个全文提示复制给若干实例。T5 MARG-S 每篇约 3.7 条作者评为好的评论，SARG-B 为 1.7；总评论 17.1/16.1，不能解释成只是多出评论。T4 平均输入约 1,236,344/15,532 token；作者评语、上下文覆盖、传话遗漏、研读时间与总体成本是不同轴，未验证科学结论真实，也没有等预算的通用质量优势。Ch82 已有[新增信息与新增流程分开验收](../../../../books/part-07-agent/82-multi-agent.md#把新增信息与新增流程分开验收)，本例只报告长稿视图和角色的昂贵受限对照。

### [Transformer Oversmoothing v1](https://arxiv.org/html/2401.04301v1)

§3 的反例先固定 attention 矩阵 `A` 与合并值/输出投影 `H`，简化更新 `X' = X + AXH`。向量化得到 `I + H^T ⊗ A`（行/列向量化写法可换），其模最大的联合特征值对应的方向支配长期反复；逐元素正且可逆的 `A` 有 Perron 常数方向，但最大 `|1+λ_A λ_H|` 不必来自那个方向。图 1 的平滑与锐化因而不是单看 softmax 后权重。谱主导的结论依赖论文固定、简化的层更新和初态投影条件；不能从它推出数据依赖、多头、Norm、MLP 或有限深度的任意 stack 行为。T1 在预训练 ViT 上检查模式；T5 的同 NanoGPT-Ti 在 MiniPile/Shakespeare 的 PPL 21.864/62.084，三种强制非平滑配置均更差（如 NS* 22.968/64.599）。这是拒绝从全局谱结论直接选强制设计的反侧，不证明真实网络处处平滑。

Books 已整合到 [Ch14 路由矩阵到表示动力学](../../../../books/part-02-model/14-self-attention.md#从路由矩阵到表示动力学的诊断边界)，标记 `SF-2024-ARXIV-2401-04301`。[写前](../_sources/daily-20240111/INDEPENDENT_EVIDENCE_FIRST.md#仅通过以下-books-差额)与[独立写后核查](../_sources/daily-20240111/INDEPENDENT_FINAL_CHECK.md)均通过：离散例接在 attention-only rollout 的限制后、既有连续模型前；只说明严格主导模和初态投影条件下的相对方向翻转，不推断反差绝对增长或整网行为。

### [DP-ZO v1](https://arxiv.org/html/2401.04343v1)

§§2–3 与附录 A 把逐例反传替换成随机方向上成对正负扰动的 loss 差；对邻接变化真正敏感的是逐例一维方向统计，裁剪界定敏感度，带独立噪声的聚合再回投到同一方向，不是“随机方向自动私有”。作者的结论还绑定逐例邻接、Poisson 抽样、机制各自的会计和跨步组合；不把逐例原始 loss、日志、额外 checkpoint 或更大的用户级单位附带算进一个预算。Gaussian 和 Laplace 的预算与效用分开，不将近似 DP 的对照当纯 DP。T2 在 1,000 样本 SQuAD、OPT-13B LoRA、同 `(1, 10^-5)` 下，Gaussian DP-ZO/DP-SGD F1 为 81.35/82.14；30B、66B 的 DP-SGD 直实现空格只说明该工程对照未扩展。T3 同机制放大样本量有不同效用；两次前向、方向估计方差、会计和端到端费用不会由较少保存反传激活消失。

Books 已整合到 [Ch72 Privacy Accountant 必须与真实实现同构](../../../../books/part-06-ai-infrastructure/72-security.md#privacy-accountant-必须与真实实现同构)，标记 `SF-2024-ARXIV-2401-04343`。[写前](../_sources/daily-20240111/INDEPENDENT_EVIDENCE_FIRST.md#仅通过以下-books-差额)与[独立写后核查](../_sources/daily-20240111/INDEPENDENT_FINAL_CHECK.md)均通过：接优化器随机性反例，只补受裁剪方向统计、独立噪声与真实会计边界，不纳入性能点、攻击或服务级保证。

### [Lightning Attention-2 v1](https://arxiv.org/html/2401.04658v1)

§3 的因果线性算子把块内按掩码的乘积留在 tile，跨块将历史汇总为递推的 `K^T V` 中间状态（论文带衰减版本），以固定块工作方式组织前向/反向和 IO；固定模型宽度下状态随长度不增长，不等真实训练 activation 或总耗时固定。§4 T1 的 2×A100 80 GB、0.4B 同 TransNormer 同骨干 LA1/LA2，在 1,024 为 41,789/38,615、65,536 为 8,247/38,278 tokens/GPU/s；1B 在 94,208 都 OOM。图 3 的单卡算子时长与 T1 模型吞吐是不同单位，LLaMA/FA2 也不是同骨干比较。T2 单独使用 0.4B、2K、100K updates，训练 loss LA1 2.229、LA2 2.228，不能代全长验证或宣称 softmax 语义等价。短序列不赚、真实 HBM 不够或需显式回读时仍保原算子/混合路径。

Books 已有覆盖：Ch22 [MiniMax-01 递推状态与显式寻址段](../../../../books/part-02-model/22-long-context.md)已说明分块、乘法顺序、递归状态和检索反侧。历史吞吐只留报告；不覆盖 Ch22 的位置有效性，不混为同一 softmax 的位置扩展。

### [RoSA v1](https://arxiv.org/html/2401.04679v1)

§§3–4 固定基座，低秩和非结构化稀疏加性增量共同拟合；以制备 mask 的样本梯度统计选支集后固定，这些样本不是独立验证。不是动态稀疏推理，也非从 RPCA 得到唯一分解。稀疏算子要支付索引、读取和 kernel 费用。T1 LLaMA2-7B 约 41M 可训参数时，LoRA rank16 对 RoSA rank12/密度 0.15%，GSM8K 一 epoch 24.3/29.3，但显存为 20.8/22.2 GB，全量一 epoch 31.8 且 >60 GB；分支容量改动、mask 制备、并行和总费用不等同。T2 对比不同 mask 估计/样本量，说明初始稀疏支集也有选点成本，不能拿更长训练的最佳点替同 epoch 对比。

Books 已整合到 [Ch30 Adaptation Support](../../../../books/part-04-training-system/30-lora.md#adaptation-support-与-support-内变换应分开)，标记 `SF-2024-ARXIV-2401-04679`。[写前](../_sources/daily-20240111/INDEPENDENT_EVIDENCE_FIRST.md#仅通过以下-books-差额)与[独立写后核查](../_sources/daily-20240111/INDEPENDENT_FINAL_CHECK.md)均通过：接固定支集的分支，只补低秩与固定稀疏残差并存、支集制备和同参数不等显存；不改旧任务曲率约束，不外推正交、唯一性或部署提速。

### [Quantized Diffusion Personalization v1](https://arxiv.org/html/2401.04339v1)

§3.3–3.4 把时间段作为训练条件，S1 只在 middle/content 段学 scale，却全时段消费同一份；S2 才是 coarse/content/cleanup 各学一份并按步段切换。§4.2 T1 4-bit baseline/S1/S2 的 local CLIP-I .817/.807/.827，CLIP-T .281/.288/.283；后者部分取舍不是两指标齐升，分数越高也不替代独立保真。论文的模型大小不是峰值，额外 scale 存储、加载/切换和全采样费用另计。Ch24 只报告这两种支路的受限差别，不能用它改写普适 timestep 分工。

### [ReCo v1](https://arxiv.org/html/2401.04514v1)

§§4–6 比仅生成 query 示例的 GAR 与同时改写索引侧的 ReCo；原查询和原代码没有被合成表示取代。T3 CoNaLa 的 UniXcoder MRR 77.2，ReCo 85.1，去原查询/代码 83.1；四套题和稀疏/稠密设置的差额不是运行正确性或安全性，保留原项消融也没有单独隔离每一侧的贡献。在线生成、离线重写、索引重建与原文身份校验各有费用。Ch76 的[生成辅助表示](../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实)已区分双侧输入版本与原文证据，不扩设代码检索 owner。

### [Agency through Negotiations v1](https://arxiv.org/html/2401.04536v1)

§§3.3–4 T1–4 将纯文本模拟的 self-play 与 qualifying models 的 cross-play 分开，另记 soft/hard 完成、全局结果及条件于完成的效用；后者的分母可随对手和模型变化。普通模型 25+ 次、GPT-4 约 15 次的平均运行范围也不等同，部分模型未通过资格或未进入跨组，不把它泛化为所有模型、真实用户或现实操控能力。Ch66 仅报告评估人口和条件分母；不记录策略实施。

### [EDA-DM v1](https://arxiv.org/html/2401.04585v1)

§3 把时间步校准激活的人口失配与层/块重构的输出失配分开；T3 固定重构，在 1,024/5,120 样本下 TDAC FID 4.42/4.40 对 TSC 4.55/4.93，同表 FP 4.26。T4 反过来固定校准样本来源，FBR 在 5,120 个样本 FID 4.29，块级 4.93；不能把两表最优拼成联合对照、把增样当单调或把模拟低位宽/画质换算成端到端提速。Ch49 [校准人口与重构目标](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)已有同一分工；闭环只保报告证据。

### [DebugBench v1](https://arxiv.org/html/2401.04621v1)

§2 的 4,253 条是受控常规习题错误集，评估看是否同时通过可见和保留测试，不是单个观测到的错误能否绕过，也非生产事件。§3.1 图 5 的 GPT-4-0613 和 GPT-3.5 实验中，运行反馈对语法、引用和普通逻辑错误方向不一，后者聚合可反退；题目发布日期和测试不能证明训练从未见等效实例。Ch66 只留反馈分层和独立保留测试的证据，不提取任何攻击或复现实例。

### [Editing Can Hurt General Abilities v1](https://arxiv.org/html/2401.04700v1)

§4 先区分单次/顺序、单实例/批量，图 3–6 再把普通任务回归按方法、编辑数量及骨干比较。图 5 的 MEND/GPT2-XL 批量和顺序曲线不是一个编辑预算下的单点，也不能把 ROME/KN 的另一模型曲线凑进同对照；结果支持局部成功并不验一般能力。记录基座、编辑序列、非目标任务及 matched budget 才可做回归；局部知识指标不作安全判定。Ch66 仅报告局部/原行为必须分别测试的历史反证。

### [HiRace v1](https://arxiv.org/html/2401.04701v1)

§§III–V 的固定访问记录用于普通 GPU 程序的动态竞态诊断，不是独立于执行的全程序判定。§V 区分 3,480 次 Indigo 比较与另 5,105 次大图执行；前者的总结列 2,076 个注入竞态、HiRace 漏 215 个，原称 93% 与这组计数不能对应。只保原计数，百分比分母或统计口径待证，无误报也不是零漏检。大图切片的平均/中位 slowdown 为 7.5×/1.08×，不可用中位数抹平尾部。仅报告防御性计数、口径和开销，不给检测覆盖、触发操作或攻击方法。

### [ZEST v1](https://arxiv.org/html/2401.04511v1)

§§3–4 的内容、表达和说话者条件有不同消费者，T1 的 CER 与表达准确率不是同一指标。未见 source speaker 切片，ZEST 14.8 CER 对 Polyak 14.6；移除 F0 预测为 14.9，支持有限组合取舍，不保证普遍内容保真。只用作者公开普通音频评估的聚合，排除个人模仿和生成操作。Ch23 的[角色、意图与说话者状态](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#角色意图与说话者状态)已说明分开绑定状态和说话者身份；不增产品用途。

### [GPT Store](https://openai.com/index/introducing-the-gpt-store/)

[官方 RSS](https://openai.com/news/rss.xml) 和文章落在 01-10，正文区分公开可见性、builder 身份、结合人工和自动审核及用户举报。[同日 Team](https://openai.com/index/introducing-chatgpt-team/) 支持私有工作区/管理员及 no-training 的公开政策，不证明存储隔离或私有训练机制；文章预告的未来 Enterprise 管理和收益不计当日发布。Ch72 仅保产品权限历史证据，不将政策翻成执行可靠性。

### [Auditing and Generating Synthetic Data v3](https://arxiv.org/html/2304.10819v3)

用[论文父版 v2](https://arxiv.org/html/2304.10819v2) 的合成数据审计框架作不重复基线；[论文 v3 表 3](https://arxiv.org/html/2304.10819v3#S1.T3)新增在 ImageNet v1 和 ImageNet v2 **两套评测集**上的自然图像合成与噪声交叉对照，两组数值都在论文 v3 表内。ResNet50 零附加噪声的 top-1，真实/仅合成训练在 ImageNet v1 为 74.9/54.8、在 ImageNet v2 为 63.1/45.6；ImageNet v2 噪声档 0.5 下，真实/加半份合成是 34.8/35.4，同两组零噪声则为 63.1/62.3。只认可特定生成器、分类器和人口的局部取舍，不批准全量替代真实数据、通用鲁棒性或生物应用。Ch66 [评估相对分布](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)已明确代表性和部署分布；历史实证留报告。

### [Risk Assessment and Statistical Significance v2](https://arxiv.org/html/2310.07132v2)

[v1](https://arxiv.org/html/2310.07132v1) 已有相对占优、指标风险组合及多重检验；不把这些重计。v2 [附录 A](https://arxiv.org/html/2310.07132v2#A1) 新增 Mix-Instruct 的同批次比较：5K 样本、5 bootstrap 设置，先汇指标后做占优约 32.01±4.51 s，对逐指标做占优再聚合秩 254.99±16.76 s。R-SSD Kendall τ=0.848，较快不等秩不变；图 2–3 的小样本稳定度、与大样本排名一致性和与模型裁判相似性是三个对照。附录 B 对离散模型裁判分数建映射，不是人工标签；仍需分指标、保样本和预处理、付重采样和 judge 成本。Ch66 仅报告这份带条件的计算/排序差额，不从无硬件配平的单项耗时推通用节省。

### [mPLUG-PaperOwl v2](https://arxiv.org/html/2311.18248v2)

精确 [v1](https://arxiv.org/html/2311.18248v1)→v2 读 T1/T3/T6。captioning 训练样本 346,864→343,546，测试仍 1,133；T3 PaperOwl 首配置的 captioning CIDEr 32.12→25.50。T6 固定 224、不裁剪时 r1/r2（是否微调 Vision Abstractor）captioning CIDEr 21.47/27.61→23.73/22.18，方向反转；v2 其它分析指标可不同方向。旧结果不可再拿来作通用因果或整体性能陈述；两版本变更多项，不归因到某笔数据统计。Books 仅保版本要求，不在更正上再立科学文档能力或 AI for Science 结论。

### [E2S2 v3](https://arxiv.org/html/2205.14912v3)

R268 的 [v2](https://arxiv.org/html/2205.14912v2) 已有给编码器加去噪/对比目标的机制，主实验从既有 BART/T5 继续训练。[v3 表 IX](https://arxiv.org/html/2205.14912v3#S4.T9)及相邻小节新测 BART-base 从随机初始化预训练五个 epoch：Vanilla 与 DeNo 的 GLUE dev 综合分 76.0/77.6，SST 均为 88.5，MNLI-mm 77.0/76.9。只支持收益不必全依赖 warm start 的一个受限对照，不证明各任务严格改善、训练稳定、足预算收敛或等墙钟。正文说该对照不采用 JoBa、表 IX 却列 JoBa，故不采用该行或其归因，待作者勘误才重开该子结论。Ch28 只保报告；这个短程对照不改长期预训练设计。

## 5. 缺口与下一步

无尚待执行的本窗来源、候选或 Books 工作。[独立最终核查](../_sources/daily-20240111/INDEPENDENT_FINAL_CHECK.md)已覆盖来源停止范围、代表性排除、E2S2 新增差额和三处 Books 实文及衔接。

本窗终态保留项不用于正面证据、Books 或无遗漏断言，也不支持任何性能或安全保证。不重试受限入口；新材料到达后，只按下列条件重开受影响项，不移动公告日期。

- 未恢复的历史目录：只在取得 §2 与[来源恢复点](../_sources/daily-20240111/DISCOVERY.md#机构入口与恢复点)所指的同期目录、带日期结果页或确题原始发布时定点恢复；不把缺页当无发布。
- Chain-of-Table（`4L0xnS4GQM`）与 MAGNeT（`Ny8NiVfi95`）：仅在取得可归属的当时公开匿名原稿或可信确版差分时比较实质增量；早期 note 与技术历史留在[归属记录](../_sources/daily-20240111/DISCOVERY.md#首批的新增归属冲突openreview)。
- G-Meta 与 MERA：只在取得 G-Meta 同作者 2023 正式全文时对读 arXiv 图 4，或取得 MERA 同期任务、脚本、榜单或可信确版差分时对读 T1–2；不重计首发。
- E2S2 的 JoBa 行不采用；仅在取得可归属的作者勘误或配置证明时重开该子结论，不影响已核的 Vanilla/DeNo 对照。

## 6. 复核

复核者：主对话独立复核者，非报告与三处 Books 写入作者。
结论：通过

实际复核覆盖日窗、14 个登记入口与具名触发、原榜主题筛选和分层排除、候选 20/20 的证据与处置、Ch14/Ch72/Ch30 实文及相邻衔接。[最后独立核查](../_sources/daily-20240111/INDEPENDENT_FINAL_CHECK.md)记录两项早稿去重、重要修订的口径收窄和三处写后的证据；§5 外部保留仅在具名条件满足时重新打开，不把不可恢复当作无来源。未复现实验或宣称全站无遗漏。
