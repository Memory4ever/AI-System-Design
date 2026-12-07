# 08-20 Daily · 作者首批校准交接

只处理 2025-08-19 北京时间。此文件为作者初筛，**尚未独立准入，未做标准审阅或 Books 写入**。不继承别日候选池；独立复核者另派。

## 原榜与筛选范围

[正式本地原件](arxiv-cs-20250819.html)来自 [正常 availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250819120812) 定位的 [官方 CS 回放](https://web.archive.org/web/20250819120812id_/https://arxiv.org/list/cs/new)。原件 3,801,606 字节，SHA-256 `454496e4b56596bcb973448d06304eccc91d961c34532acc1a8e063c85954231`。自行解析标题、区段、`dt/dd` 和 ID：页头 Tuesday, 19 August 2025；New #1–723（723）、Cross #724–799（76）、Replacement #800–1269（470），1269 条、1269 个不同 ID，末号 `2508.11551`，页面声明三段均显示全数。回放 `12:08:12Z` 只是抓取。依 [2025 官方公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md#announcement-schedule)，该周二页面对应周一晚 EDT、周二 BJT 的公开公告；不以提交日或抓取时分定全球首公开。Replacement 仅表示该版公告事件，另核实质差分。

在来源清单 12 类中，以标题和分类并用作发现，先查 serving/KV/prefill/稀疏/内存/调度/低精度（New/Cross/Replacement 31/3/25）、训练/奖励/蒸馏/预训练/MoE（35/1/35）、多模态/扩散/动作/世界模型（69/5/42）、Agent/RAG/工具/评测/推理（109/2/51）；四组重叠，都是标题线索计数，不是摘要、候选或已审数量。第一轮实际读以下 15 项完整公告摘要；不以安全、局部或小样本字样代贡献判断，不把宽榜变成必须逐项关闭的队列。

## 首批拟准入（交独立校准）

下表只给待独立确认的增量、拟 owner 和之后最小证据域。所有 ID 都在本窗 New；是否已有早稿仍按具名线索个别处理，未确认的首次公开不冒签。未在初筛阶段先以评分倒推准入。

| 条目 | 原有约束 → 摘要实际增量 → 要重新考虑的选择 |
| --- | --- |
| #5 [SamKV](https://arxiv.org/abs/2508.11661v1) | 单上下文稀疏利用已存在的因果联系；独立预存的多文档 KV 没有这些跨文档依赖。摘要提出由其他上下文的互补信息判断保留，再做局部重算；要比较「留全再修」与「跨文档选后局部补」。拟 Ch45 `INFER-KV-CACHE`；核同等 RAG 质量、选取/重算/搬运成本及长短文档、文档重排反侧，15% 只作待核序列比例。 |
| #69 [Uncalibrated Reasoning](https://arxiv.org/abs/2508.11800v1) | 确定性 correctness 的组内标准化不是随机结果概率校准。摘要提出 GRPO 过度自信、去标准差归一能修正，并给 PPO/RLOO 与理论比较；拟 Ch33 `TRAIN-GRPO`，只核数学和非生物合成对照，分方差归一、概率评分和随机奖励条件；不取生物实验、设计、材料或操作。 |
| #207 [Quantized Diffusion Error Propagation](https://arxiv.org/abs/2508.12094v1) | 单步 PTQ 误差不等迭代轨迹误差；摘要给逐步传播、累积闭式与按时间步补偿。拟 Ch49 `INFER-TENSORRT-LLM`，核闭式成立假设、偏差如何传播、同底模/位宽/步数对照、补偿开销和不可转移边界，不采用摘要 SOTA。 |
| #359 [ZigzagAttention](https://arxiv.org/abs/2508.12407v1) | 混合 retrieval/streaming heads 省 KV，却可能切碎算子及索引；摘要改为让层内只剩一种头行为。拟 Ch45 `INFER-KV-CACHE`：核混排与整层选择的同等缓存预算、质量/长检索反例，分内核调用与端到端延迟。不是把所有流式头升级或泛化所有模型。 |
| #501 [MixCache](https://arxiv.org/abs/2508.12691v1) | step/CFG/block 缓存的触发不独立；摘要区分复用干扰、上下文触发和混合粒度选择。拟 Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS`：先核冲突例与单粒度同模型/质量比较，再核判断成本、真实节省和局部细节反侧；不把作者速度摘要当证据，不跟查停查机构。 |
| #529 [MI300A Unified Physical Memory](https://arxiv.org/abs/2508.12743v1) | UVM 的统一地址不能代物理统一；摘要测 UPM 分配、缺页、TLB 与一致性，并对六项应用比较显式管理。拟 Ch54 `INFER-GPU-MEMORY`：核同硬件、NUMA/分配/访问条件的测量及代价，区分峰值降低、墙钟和迁移；不是把 HPC 应用当生成推理。榜上注明将发表于 IISWC 2025；待定点核是否已有更早同正文，不因此扫会议。 |
| #558 [Maximum Score Routing](https://arxiv.org/abs/2508.12801v1) | 专家容量与选路分数之间有丢 token/补齐的折衷；摘要把分配建为最小费用最大流并接 SoftTopk。拟 Ch21 `MODEL-MOE`：先核精确求解/近似、训练梯度与 soft/hard 语义，再看同 FLOPs 是否同时配平路由费用、实际通信及负载，不能从 loss 推 GPU 吞吐。 |
| #718 [Signal and Noise](https://arxiv.org/abs/2508.13144v1) | benchmark 排名得分不能单独说明其能否支撑小规模选实验；摘要分辨别模型的信号和训练步噪声，分别测筛子任务、换度量与平均 checkpoint。拟 Ch66 `PLATFORM-EVALUATION-SYSTEM`：核隔离排名与尺度外推、30 基准/375 模型的校准和选择集污染反侧；平均 checkpoint 输出不等多独立训练种子。 |
| #719 [MDPO](https://arxiv.org/abs/2508.13148v1) | 随机 mask 训练和推理的逐步显露轨迹不一致；摘要提出让 RL 看推理式去噪轨迹，另有推理重 mask 插件。拟 Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS`：核两支各自消融、更新数不等总 rollout/FLOPs、质量/步数及生成可改写边界。 |

## 当窗具名更正，追加独立校准

**Qwen-Image-Edit / Diffusers 输入预处理更正，拟作同家族的独立更正事件。** [作者 News](https://github.com/QwenLM/Qwen-Image#news)标编辑模型 08-18，08-19 建议升级；[技术博客](https://qwenlm.github.io/blog/qwen-image-edit/)另有明确 `datePublished=2025-08-19T01:30:00+08:00`，不能把 News 的日期粒度套到博客。[HF PR #1](https://huggingface.co/api/models/Qwen/Qwen-Image-Edit/discussions/1)发起于 08-18 09:37:10Z，[固定卡 `5fad88a`](https://huggingface.co/Qwen/Qwen-Image-Edit/blob/5fad88a7025ae90aade787a85d58ae5163de7c82/README.md)提交于 14:13:45Z，窗前的卡已写 VLM/VAE 双路，[作者固定差分](https://github.com/QwenLM/Qwen-Image/commit/6c0567a70a60dfc8d44cba7c67b6b898175dd96b)已链接编辑资产。窗口内博客不是双路必然首次披露、也不证明所有早期权重可下载，先不定新模型日期。沿具名代码路径仅看两次当窗合入。[#12188](https://github.com/huggingface/diffusers/pull/12188) 09:12:26Z：取源图宽高计算默认尺寸时不再覆写调用者传入的输出宽高变量。[#12190](https://github.com/huggingface/diffusers/pull/12190) 12:45:18Z，精确合入 [`cc48b93`](https://github.com/huggingface/diffusers/commit/cc48b9368fc026fa1fd36d38bb3801bcb3be764d)：取消来源图按宽高比挑预设档/另一条可选尺寸路径，resize、preprocess 与 image-conditioning 的 shape 元数据改用同一组计算尺寸；输出 latent 的宽高仍单列。两者是相邻提交，分别解决输出请求形状和源图条件形状，不另加一族或当新权重。可变的是推理版本合同而非模型结构；作者身份保真/遵从只作主张，未见配平的质量数或运行复现。待独立校准；可考虑 Ch42 `INFER-REQUEST-LIFECYCLE` 的制品/预处理身份，仅关注更正，不扫 Diffusers 全仓或其他版本。

**DeepSeek-V3.1-Base：** [HF 可见仓和固定资产点检](DEEPSEEK_V31_BASE.md)另列 08-19 窗内制品事实。首条公开讨论已经存在时前一个固定树只有 42 个分片记录，不到索引的 163 个；22:53:25 BJT 的下一批最终固定树才使文件名集合齐备。可提一个当日资产状态事件，不重收 08-21 API、不给架构或部署推断。待独立判断是否仅报告发行事实；不动既有日期。

## 同窗近邻、排除与停止

- #646 [Matrix-Game 2.0](https://arxiv.org/abs/2508.13009v1)：完整摘要有因果少步视频、逐帧动作和交互数据管道。[作者 News](https://github.com/SkyworkAI/Matrix-Game#news)明确 08-12 发布；[08-12 固定子项目 README](https://github.com/SkyworkAI/Matrix-Game/blob/cde966d358d38de9d1f7d2150342c4970213d40e/Matrix-Game-2/README.md)同时已链接技术报告，不是只有权重。报告本体与本窗稿的同核心范围仍需按具体差额判，不能按 arXiv New 或更早权重日直接判定；先不列报告候选。
- Cross #750 [Preference ranking sensitivity](https://arxiv.org/abs/2508.11847v1)：摘要的 Bradley–Terry 排名对小部分偏好缺失敏感，是可能影响评价的非操作反证；仅考虑聚合稳定性、分母和置信度，不取如何选择目标记录或操纵排名的操作。Cross 先核重复及公开日；待单列校准。
- #7 [StackPilot](https://arxiv.org/abs/2508.11665v1)：完整摘要声称让 LLM 模拟执行、按调用栈切换快照和恢复；语言无关的模拟与真实运行时产生的状态/确定性不是一回事。暂不按「仿真可靠率」纳入，独立抽核是否有同程序、同运行时的状态等价和失败对照能让该选择重开。不取自主执行或攻击复现。
- #176 [Predicting ChatGPT Use in Assignments](https://arxiv.org/abs/2508.12013v1)：完整摘要是问卷加 XGBoost 的使用行为预测，不是 LLM 评价协议、模型训练或服务机制；范围排除。
- #280 [Text-to-Structure Review](https://arxiv.org/abs/2508.12257v1)：完整摘要有术语与评价框架整理，但未指向会推翻结构生成取舍的受控反例或能分离混杂的结果；不是看到综述即排除，当前差额不够。
- #88 [Finite Automata Extraction](https://arxiv.org/abs/2508.11836v1)：完整摘要有离散程序替代神经 latent 的潜在独立价值，保留近邻，不因游戏台架排除。仅补读低数据、可迁移和真实环境预测三者能否从已有 DSL 基线分开，未作排除或准入。

这些具名尾项已接续在 [TAIL_SCREENING](TAIL_SCREENING.md) 限定检查，尚待独立处置。真正触发的原始发布或会议只定点。不得使用 Catchup、不得请求停查机构、不得取危险操作。机构入口和实际停点见本日来源附件。
