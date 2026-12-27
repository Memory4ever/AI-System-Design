# 2023-06-10 Daily：新增尾批前 11 项非作者复核

复核者：Codex 本会话（与 Bohr 分开；未撰写本批日报正文、作者决定或对应书稿）。**结论：7 项通过，4 项需修正后回读；不签整日。** 本批为当前 [§3/4](../../10/README.md#3-候选与判断) 新增 22 项按正文顺序的前 11 项：New #96/#130/#194/#245/#345，Replace #475/#494/#570/#580，Cross #372/#386。既有 14 项不复核。

## 窗口与精确版

报告日为 06-10，来源窗为北京时间 2023-06-09。独立解析 [已保存的三份同期 arXiv 综合公告原始回放](DISCOVERY.md#arxiv-同期公告)，只以各 `<dt>` 的主 ID 计数，三份均得 634 个唯一 ID（358 New、67 Cross、209 Replace），有序序号与 ID 哈希一致：`dd2ec942e8cc6dce92934a7a275d0347239f3d4190f2a0654cce1216d7dfe2e3`。逐个核对本批 11 个榜位，公告三段均标 `Fri, 9 Jun 23`；不把该宽榜变成审阅队列。两条 Cross 另重取精确 [DSL DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.04746) 和 [Sampler DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.04952)，均为 `arxiv.content` / `findable`，`registered` 分别为 `2023-06-09T00:56:47.000Z` 和 `2023-06-09T01:01:47.000Z`，只作同窗身份旁证。

四条 Replace 用原榜榜位和官方版本历史绑定；相应子版提交时刻分别为 [#475 v3](https://arxiv.org/abs/2210.12023v3) 06-07 22:03:16Z、[#494 v3](https://arxiv.org/abs/2212.10754v3) 06-08 11:58:21Z、[#570 v3](https://arxiv.org/abs/2305.07895v3) 06-08 15:14:16Z、[#580 v2](https://arxiv.org/abs/2305.14825v2) 06-08 16:38:51Z。提交时刻不代公告日期，尤其不能用 #580 的北京时间提交日单独确认归属。不移动候选，不重复评分。

## 证据与 Books 判断

| 榜位与原件 | 非作者判定 |
| --- | --- |
| #96 [TCD v1 §§5–6 / App. C](https://arxiv.org/html/2306.04875v1#A3.T6) | **通过。** 历史、即时和期望回报条件分别进入轨迹扩散；Gym-MuJoCo 三环境 × 三数据配置，Table 2 的 successful 85.67/82.87 不可并入 Table 6 的 general 77.65/66.45；后者移除即时 guidance 仍为 77.17。`MULTIMODAL-EMBODIED-VLA` Ch26 的轨迹 proposal、控制器和真实状态分责不变；仅报告离线基准与保留多步代价。 |
| #130 [InfoPrompt v1 §§3–5 / Table 3](https://arxiv.org/html/2306.04933v1#S5.T3) | **通过。** 冻结 RoBERTa-large，输入编码经可训投影成软提示；两项辅助损失分别约束分类 head 和表示，实际是对比代理。四个软 token、64/256 例、5 seeds；四个平均值 .5559/.5077/.4925/.6153 相合，且不是每任务都优于 WARP。`TRAIN-LORA` Ch30 已区分可训参数与完整训练 step 费用；此处并非 LoRA 更新法，不用步数代墙钟、不改书。 |
| #194 [ODiMO v1 §§III-B/C、IV-C / Table I](https://arxiv.org/html/2306.05060v1#S4.T1) | **通过。** 卷积层输出通道分给 8-bit 数字与三值权重模拟计算，离散映射后按真实格式微调；1.55/1.07/0.80 ms 和 38.71/34.43/25.94 µJ 是 DIANA 260 MHz/CIFAR-10 的**实测延迟/能耗**，非 IV-B 搜索估算。保持三组准确率、布局和训练成本。建议主稿将「功耗」写为「能耗」以贴合 µJ；不改变 `INFER-TENSORRT-LLM` Ch49 的异构映射与完整交付验收，也不把芯片结果移给 GPU/LLM。 |
| #245 [Robot Task Planning v1 §§III–V / Tables 3–4](https://arxiv.org/pdf/2306.05171v1#page=8) | **通过。** Manager/Planner 产出抽象树，Allocator 再绑定机器。少量手工装配任务、默认在线 ChatGPT 记录重复生成；格式、子任务参数、整计划人判的统计单位不同。递归 Table 3 的 100/100、100/81.8、0/100 与 Table 4 的 83.3/83.3 均相合，三人中两人判计划可行不是实机执行。规划机制的对照 owner 是 `AGENT-PLANNING` Ch79；`MULTIMODAL-EMBODIED-VLA` Ch26 只是实机边界，不作第二写入点。仅报告。 |
| #345 [ProxNPI v1 §3.2 / Alg. 1、Figs. 3/5/6](https://arxiv.org/pdf/2306.05414v1#page=6) | **需改 §3/4 及引用的作者记录。** 阈值作用于目标提示相对**源提示**的噪声预测差；源提示取代常规 CFG 的无条件参考，不可写成空提示预测。可选纠偏是对当前预测 clean latent 的未编辑位置做一次显式掩码残差更新，虽可解释为梯度下降，但没有因此执行去噪器反传或逐图重新优化嵌入。保留 DDIM 反演、两条件求值、阈值/掩码计算及定性对照，不发净加速。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#direct-inversion-source-only-correction) 已要求区分源保真、目标编辑和实际开销；确版的局部阈值变体只留日报。 |
| #475 [v2 §3](https://arxiv.org/html/2210.12023v2#S3) → [v3 §3.3 操作数小节 / §5.4 Fig. 6](https://arxiv.org/html/2210.12023v3#S5.F6) | **需改 §3/4。** 父版已有答案保持的操作数干预和另一路文本表面干预；Fig. 6 的新增 LLaMA/Alpaca 数据是**操作数**，不是改写题面。TCE 是未按正确答案约束的操作数变动，DCE 固定正确答案；报告差值 9.0、5.2 个百分点可保留。对 Alpaca 应写「操作数 TCE 与 DCE 均降低，差值仅 9.0→9.5 个百分点」，不写「较少受表面干预」或准确率提升。不混合置信度/分词；`WORLDVIEW-LLM-INTELLIGENCE` Ch8 的行为干预不证明原生算法，局部新模型证据仅报告。 |
| #494 [v2 Table 1](https://arxiv.org/html/2212.10754v2#S4.T1) → [v3 Table 1 / §4.2](https://arxiv.org/html/2212.10754v3#S3.T1) | **通过。** v2 已有 GPT-3 的单例 56.5% 和 CoRRPUS 三个代码结果 99.1/78.7/67.0%；v3 新增 Codex 同为单例、复用自然语言基线 prompt 的 57.8%。控制模型和例数，不控制脚手架、提示内容与外部状态执行；仅 bAbI Task 2。`PLATFORM-EVALUATION-SYSTEM` Ch66 已要求把结构化状态/任务正确性与文本读数分验，局部基线不改书。 |
| #570 [v2 Table 1](https://arxiv.org/html/2305.07895v2#S2.T1) → [v3 Table 1 / §§2.1/2.5](https://arxiv.org/html/2305.07895v3#S2.T1) | **需改 §3/4 及 `TAIL_DECISIONS.md`。** 父版已按 ESTVQA 英/中分列，同一 BLIP-2 的 42.46/.04 和整体监督参考 43.26 也已存在，不是 v3 差额。仅将各 3,000 个样本的 IAM 与 ReCTS 记为新增切片；40.50/0 与 91.24/94.77 可并列作有条件参考，但 §2.5 明示 ReCTS 的 94.77 是归一化编辑距离参考，不可与 LMM 子串命中判法当同一准确率比较。`PLATFORM-EVALUATION-SYSTEM` Ch66 的 scorer/输入分布与切片边界不变；仅报告。 |
| #580 [v1 Table 2](https://arxiv.org/html/2305.14825v1#S4.T2) → [v2 Tables 2–3](https://arxiv.org/html/2305.14825v2#S4.T2) | **通过。** 同标 ChatGPT few-shot-CoT 的符号/语义溯因 9.81/9.77→18.2/21.8，GPT-4 补空；新 ProofWriter Table 3 只看 ChatGPT 演绎，深度 5 零样本符号 52.8 对语义 51.4。不同任务/表示、跨版变分不等对内在算法的因果识别。`WORLDVIEW-LLM-INTELLIGENCE` Ch8 不凭局部操作变化重判内部推理；仅报告。 |
| #372 [DSL v1 §§2–5 / Prop. 1、Table 2](https://arxiv.org/html/2306.04746v1#S5.T2) | **通过。** 已知正抽样概率、分折拟合的是以固定 LLM 代理标签为输入之一的金标预测器；其逆概率加权金标残差纠正总体 estimand，不保证单条标签。Prop. 1 是相应 logistic 回归条件下的渐近结论，与 Humor 在 100 金标下的覆盖 0/94.8/94.8% 及 RMSE（×100）22.8/5.0/5.0 分开。Figure 2 段内 SO/GSO 冲突确有，主稿未用错句。`PLATFORM-EVALUATION-SYSTEM` Ch66 已有配对人工残差校正及抽样/区间资格，局部论文仅报告。 |
| #386 [Neural Implicit Sampler v1 §3 / Alg. 1、§4.3 / Table 3、App. B.3](https://arxiv.org/pdf/2306.04952v1#page=9) | **需改 §4。** §3 不是让生成映射直接拟合目标梯度，而是用目标 score 与估计的采样器自身 score 更新生成器；KL 和 Fisher 均训练 sampler score 网络。保 200/1 NFE、20.92/22.29（MNIST WideResNet 特征的 FID 变体）与 Fisher 在 EBM 上失败。墙钟 0.6658/0.0012 只可作表内读数，原表未标时间单位，§4.3/B.3 未披露实测硬件、精度和计时 batch；标 `Not Disclosed` 或删时间数，不算等质量或全链加速。`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 已对读少步蒸馏的更新/质量/成本分责；固定 EBM 的单一 MNIST 案例不改扩散书稿。 |

## 交接

11 项的 Books 处置均保留「仅报告」，没有本批写入、PRE 或 POST。当前可执行项是报告作者修订 #345/#475/#570/#386 后由非作者定点回读；不需要重开本批其余原件。未认领也未审本尾批后 11 项 #394/#408/#16/#82/#85/#163/#173/#183/#198/#203/#249，及 §5 单列的不重收、分层排除、机构与整日覆盖。未打开受限原件，未使用 Catchup，不涉及 06-17。
