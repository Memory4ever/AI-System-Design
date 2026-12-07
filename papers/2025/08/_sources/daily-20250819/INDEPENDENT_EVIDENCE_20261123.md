# 08-19 · 非作者 Evidence 与 Qwen 开放事件准入

复核人 Popper。窗口为 2025-08-18 BJT；回读[实际作者稿 §3/4](../../19/README.md#3-候选与判断)，复用[已签榜位与准入](INDEPENDENT_ENTRY_20261123.md)。本回执实读 9 个 arXiv 新家族的固定 v1 必要段和 2 个既有家族的固定版本差额；另核 1 个机构开放事件的准入。未改日报、Books、索引或 State。Hume 正在处理机构日频原件，尚可执行的来源不是终态外缺；不签 Coverage、Books Gate 或整日 DAY。

## 首五 · 实际证据

| 固定证据 | 非作者判断及作者需落实的边界 |
| --- | --- |
| [SeamlessFlow v1 §§3–5，Fig. 5](https://arxiv.org/html/2508.11553v1#S5.F5) | **修后确认。** §4.2 区分节点的能力标签和实际活跃角色；§3 是恢复前后每个 token 记录实际模型版本，不保证整轨 on-policy。32×H800 的单轮数学对照，样本吞吐 8K、token 吞吐 20K，作者报 token 吞吐平均约翻倍及训练时间缩短，不能归因单一标签。§5.1.2 的 64K 代码 RL 实验仍是 Qwen3-8B／32B，且另有 32／64 GPU 条件。删稿中“不同模型”，改成“相同两种模型，任务、上限和集群设置为另一个对照”；只核良性任务评价。Books 仍待独立 owner/差额确认。 |
| [CHORD v1 §3.2–3.3](https://arxiv.org/html/2508.11408v1#S3.SS2)、[Table 1](https://arxiv.org/html/2508.11408v1#S4.T1)／[Table 2](https://arxiv.org/html/2508.11408v1#S4.T2) | **机制通过，主稿须补一个实际质量对照。** Table 1 同 Qwen2.5-7B，SFT-best+RL、衰减全局系数版、固定全局系数加 token 权重版的 AIME25 分别为 16.3／17.9／17.2，MMLU-Pro 51.3／43.3／56.2。两种 CHORD 变体的全局调度也不同，不签单独 token 门控造成全部差额。Table 2 是长度；可补这两组反向读数之一及 5k 专家／20k RL 不重合，勿将同底座写成等训练成本。Books 仍待实际 owner/差额确认。 |
| [ELIB v1 §4.2](https://arxiv.org/html/2508.11269v1#S4.SS2)、[Table 6](https://arxiv.org/html/2508.11269v1#S5.T6) | **通过，仅报告。** Eq. 1–3 用权重和估算 KV 字节除 TPOT，再除硬件名义峰值；不等计数器或每请求 TPOT 与批吞吐倒数互换。三设备是同 LLaMA-7B 的五种量化配置，不是五个独立模型。表 6 Q4_0 的 NanoPI CPU OpenBLAS→GPU OpenCL：吞吐 2.93→3.97 tok/s、MBU 0.45→0.49，PPL 6.58→54.32；可作必要反侧，不能归因为 OpenCL 的通用错误。TTLM 是加载时间、TTFT 是加载后的首 token。 |
| [MoNaCo v1 §5.4/Fig. 9](https://arxiv.org/html/2508.11133v1#S5.SS4)、[附表 6](https://arxiv.org/html/2508.11133v1#A1.T6) | **修后确认。** 核了 1,315 个已完成人工标注任务和 GPT-4.1 答案判分；请把“自动/字符串判分”收为 GPT-4.1 到 gold 的匹配，不把这里称为字符串比较。附表 6 的 closed-book／BM25 top-20／oracle F1：GPT-4o 48.98／37.28／58.67，Llama-3.1-405B 47.67／35.06／58.83。§5.4 的 58.7 不能写“两模型最高”；可写“约 59”或并列原表，不与摘要 61.2 合并。Fig. 8 是中间列表问答，不是三臂主证。不能由 BM25 跌幅单证无关内容是唯一原因。 |
| [IOVQA v1 §§3–4，Table 5](https://arxiv.org/html/2508.11170v1#S4.T5) | **通过，仅报告。** 同一 Qwen2.5-VL-7B-Instruct 的小数／整数无 mask／整数有 mask 是 0.60／0.63／0.64；0.01 是最后一项的局部差，不是全部离散化收益。读数为挑战赛复合分而非逐题准确；SFT 位置掩码不构成解码约束，也不验证人类主观分已校准。 |

## 后四 · 实际证据

| 固定证据 | 非作者判断及作者需落实的边界 |
| --- | --- |
| [GVT v1 §§3–4，Table 4](https://arxiv.org/html/2508.11183v1#S4.T4)／[Table 3](https://arxiv.org/html/2508.11183v1#S4.T3) | **修后确认。** Table 4 UCF101 固定分组和完整模型同为 1,868 tokens，rFVD 分别 40 和 12.6：前者是后者约 **3.17 倍**，即相对增加约 217%，不能照正文写成“为其 2.2 倍”。用原始两数最清楚。去 GSP 的 9.2 与完整模型的 12.6 各用 2,560／1,868 tokens，也不采用普遍改善 rFVD 的句子。Table 3 是重建后给 VideoMAE，对照还含原视频，不证生成器训练或实际码率。 |
| [DR. SAF v1 §3](https://arxiv.org/html/2508.11582v1#S3)、[§4.4 Table 2](https://arxiv.org/html/2508.11582v1#S4.T2)／[§4.3 Fig. 5](https://arxiv.org/html/2508.11582v1#S4.F5) | **方向通过，仅报告。** 所采反侧以表 2 为准：完整组 vs 用简单长度惩罚替 ALM，准确率 75.28→67.54、平均长度 2,773.2→2,105.1、作者效率分 13.65→11.96。正文所写长度相对降幅与表值不闭，不补百分比。五个数学集合是该消融的汇总，图 5 则是另一模型 R1-Distill-Qwen-3-8B 与 FEDH 的训练速度。给稿中引用补 4.3/4.4，不合并总输出、ACC/LEN 或训练时间，不把经验可解边界写成直接识别何时该停。 |
| [CSGO v1 §§III–V，Fig. 3](https://arxiv.org/html/2508.11287v1#S5) | **通过，仅报告。** 先前层的计算和后段本地权重装载重叠，模拟针对加载、激活传输和前向共同决定的冷启动；1 AP、4 个异构设备、Qwen3-14B 参数，256–8192 token 中相对每个长度最强基线平均少 17.43%。无限显存单设备是理想对照，组合复杂度仍随设备数指数增长。不能改称实机、实测 TTFT 或稳定队列改善。 |
| [ADMIRE-BayesOpt v1 §§5–6.2](https://arxiv.org/html/2508.11551v1#S6) | **方向通过，仅报告，需校正图号与预算口径。** 59.19→59.35 是 §6.1/Fig. 5(b) 的单保真代理规模对照，不是 Fig. 2 或多保真单项增益；Fig. 7 才是多保真搜索。已有试验库内搜索时，IFT 的成本按各规模平均训练墙钟计，Pile/RegMix 因缺时延以模型规模代价代理；不能拿加总预算当一次在线完整复跑、每次训练加速或无限空间最优。 |

## 两项 Replacement · 受影响层

- **通过，仅报告。** [ElasticMM v1](https://arxiv.org/html/2507.10069v1#S4.SS1) → [v2](https://arxiv.org/html/2507.10069v2#S4.SS1)：实际日报准确保留 v2 对 vLLM 0.6.6 基线补 Qwen2.5-VL 模型代码的披露，并区别 v1 有而 v2 移除的生产流量图。token 归一与轻载乘数 SLO 不变；不能把澄清写成重跑、新搬移实测或曲线反证。不重复评分。
- **通过，仅报告。** [Central Path PPO v1](https://arxiv.org/html/2506.00700v1#S3.E14X) → [v2](https://arxiv.org/html/2506.00700v2#S3.E12X)：原损失式重编号，§3 的适用措辞缩为最终策略的约束制度；多数迭代可行仍不等每步保证，§5 限定单约束小型模拟。报告没有据此推出新算法、新 LLM 实验或训练安全保证。不重复评分。

## Qwen-Image-Edit · 开放事件准入

**准入通过，只作为已有 Qwen-Image 家族在 08-18 BJT 的开放事件，建议仅报告。** [保存的 PR #1 原始事件](hume-qwen-image-edit-pr1.json)首事件 `author.isOrgMember=true`；PR 创建 09:37:10Z、合并 09:40:08Z（17:37:10、17:40:08 BJT），merge SHA 为 3cdedf061e0d86b7c0d8051f64f8e3b1ac73d0a9。[固定制品目录](https://huggingface.co/api/models/Qwen/Qwen-Image-Edit/tree/3cdedf061e0d86b7c0d8051f64f8e3b1ac73d0a9)有处理器、编码器、VAE 和模型索引，既有读回的 Transformer 子树列九个权重分片，未下载。[作者仓固定 README](https://raw.githubusercontent.com/QwenLM/Qwen-Image/6c0567a70a60dfc8d44cba7c67b6b898175dd96b/README.md)明示 2025.08.18 开源，是正式开放日的依据；PR 与制品树固定仓库活动和版本，不是外部账户访问正控，不证明首次外部可见分钟或全部分片何时可下载。

[英文官博](https://qwenlm.github.io/blog/qwen-image-edit/)的 datePublished 为 2025-08-19T01:30:00+08:00，是次日技术说明，不回填为当日博客、不改 08-20。双路视觉语义与外观条件及编辑基准早已见[根论文 v1 §4.3](https://arxiv.org/html/2508.02324v1#S4.SS3)及 [§5.2](https://arxiv.org/html/2508.02324v1#S5.SS2)；当日增量是可按固定制品独立评价一般指令跟随、语义和外观保持，不是新架构或新性能证据，不新增家族、不重评根论文、不认身份或像素保真，不涉及身份仿制。

**DAY / FINAL 后极窄纠正读回：通过。** 同一非作者 Popper 复查已保存的原始 JSON（首条 comment 和同刻 commit 均标组织成员，合并状态不推出外部用户）、固定作者 README 的发布行及合并 SHA 的顶层树；收回本回执原先「第三方 PR／同日外部互动」这一证据角色判定。实际 [SOURCES_HUME 定日说明](SOURCES_HUME.md#已核正控qwen-image-edit-开放事件提请独立准入)和[日报 §4](../../19/README.md#qwen-image-edit--制品开放)已按此分责。§3 日期、家族开放事件及「仅报告」未变，08-19 次日官博不倒填。V3 重跑通过；这次只替换错误前件，不重开 20/20 或改变[既有 DAY / FINAL](INDEPENDENT_DAY_20261123.md#final--通过)结论。
