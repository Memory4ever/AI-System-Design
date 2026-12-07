# 2024-01-16 Daily：原 §3 第 10–19 项独立证据和 Books 判断

复核者：本对话 Codex（非日报作者）。范围为[当日报告](../../16/README.md)原序 #10–19：MCSD、Batch-ICL、Qwen、七项 arXiv 修订。重读 AGENTS、研究入口、三合同、ROADMAP、当日 §5 和相关发现记录。**十项都支持当窗准入；证据有定点更正，MCSD Books 可从「暂缓」结到「已有覆盖」；不签 §6。** 两项初稿评分 7 的材料、6 分但属纠错的 Qwen、七项不重复评分的修订均按深入要求核受影响部分，并非把标准审阅冒充深审。

## 窗口与版本

来源窗北京时间 2024-01-15（UTC `[2024-01-14T16:00Z,2024-01-15T16:00Z)`）。实解析[共享官榜原样回放](https://web.archive.org/web/20240115050223id_/https://arxiv.org/list/cs/new)文件 `20240115-20240115050223.html`，941,261 bytes、SHA-256 `c73a112fe98b85f5ed58bdae819f4f648efb417367876134e16ec5e89527fa13`；栏头均 Mon, 15 Jan 24，New #1–260、Cross #261–306、Replace #307–466，首尾显示 1–466，466 个唯一 ID。回放是 05:02:23Z（北京 13:02:23）的存在证据，不是出版秒。九个 arXiv ID 与榜位逐一相合；下表时钟为**版本提交** UTC，非公告。星期五名义截点和 01-15 ET 假期只作日程解释，未用于证明单篇或移动后日的旧榜。本轮只读具名范围，不复审完整来源停止或其他行。

| 原序 / 榜位 | 精确版本和提交时间 (UTC) |
| --- | --- |
| #10 N235 / #11 N140 | [MCSD v1](https://arxiv.org/abs/2401.06706v1) 01-12 17:15:23；[Batch-ICL v1](https://arxiv.org/abs/2401.06469v1) 01-12 09:31:17 |
| #13 R311 / #14 R368 | [HAT-Net v4](https://arxiv.org/abs/2106.03180v4) 01-12 12:07:31；[Active Forgetting v3](https://arxiv.org/abs/2307.01163v3) 01-12 12:01:15 |
| #15 R372 / #16 R407 | [Lightweight Reranking v3](https://arxiv.org/abs/2307.06857v3) 01-11 21:20:02；[O3D v3](https://arxiv.org/abs/2310.14403v3) 01-12 16:42:19 |
| #17 R414 / #18 R433 / #19 R444 | [MCKD v2](https://arxiv.org/abs/2311.08640v2) 01-12 13:57:53；[NPHardEval v3](https://arxiv.org/abs/2312.14890v3) 01-12 05:54:13；[MERA v2](https://arxiv.org/abs/2401.04531v2) 01-12 15:04:43 |

## 两篇新作与一项公开纠错

**#10 MCSD / N235，7 分深入。** [v1 §§3.1–3.3 与附录 A/B](https://arxiv.org/html/2401.06706v1#S3) 的两种候选抽样均在同已接受前缀下依实际 proposal 做接受和残余修正；无放回时每个候选的条件 proposal 排除已抽兄弟，不能用任意后排序的同一个边缘分布替代。批验证只允许看祖先并保逻辑位置；这一分布论证不等任意剪枝、同随机种逐条重放或实际运行已验。[表 2/4](https://arxiv.org/html/2401.06706v1#S4.T4) 固定 Alpaca、68M→LLaMA-33B、温度 1、同节点 A6000 48 GB 半精度、目标双卡且草稿共卡、最多 128 新 token，非投机为 1×；与调过长度的单链 SD 1.73× 对比，无放回加树掩码为 2.17×，同型去树掩码为 1.84×。**§4 必改量尺：2.68/2.71 是块效率 τ，即每块平均产出 token 数，包含该块输出的目标校正或末尾额外 token，不是草稿接受量或接受率。** §4.3 的 `K≤32` 是候选宽度乘积限制，不是总验证节点数；§4.4 在实际受测形状中 32 预算组比 16 预算组推进更多但墙钟更差，属直接反证。**Books：已有覆盖**，`INFER-SPECULATIVE-DECODING` [Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md#verify-length-不是孤立的固定超参数) 的实际段落已有无放回顺序、真实 proposal/接受比/正部残余；前邻 Coverage/Verification Waste 和本节还明确分别计候选、祖先存活、验证及墙钟，保链/target-only。A6000 旧台架可留报告，不新写速度或代价保证。

**#11 Batch-ICL / N140，7 分深入。** [v1 §§2–3、表 1/2](https://arxiv.org/html/2401.06469v1#S4.T1) 的近似双重形式来自简化线性 attention；实测 Llama-2 是同查询在多条单示例前向得到层内相对零示例的差量，聚合后用于零示例的后续前向，不更新模型参数或认证真实 softmax 层在执行梯度下降。10 次运行的 7B、4-shot RTE 为标准 53.0（SD 6.77）、Batch 62.9（0.85）；64.2 是逐测试样本挑层的 Batch oracle，不是最优排列。层位取 300 个不用于评分的样本：能用测试标签就用验证集挑层；否则验证集评分、从训练集挑层。SST-2 7B 4-shot 的 65.8% 是超过的排列比例，不是准确率；几何/attention 复杂度不能代 GPU 墙钟，额外前向、分支驻留/聚合及 layer/epoch 选配照计。**Books：本日可仅报告**；[Ch74「Instruction、Example 与 Schema」](../../../../../books/part-07-agent/74-prompt.md#instructionexample-与-schema) 已有固定示例集验排列、开发选择/独立留出和全成本，但没有把白盒独立 1-shot 状态聚合写成现有覆盖。该具体替代消除显式排列，也改变了顺序依赖交互；目前不以 Llama-2 的有限任务和算术分析要求通用改书。将来若比较保持顺序关系的任务或同口径端到端收益，则只重开这个白盒设计差额；不把本项降级为普通提示重排。

**#12 Qwen / #964，6 分但纠错深入。** 独立取 GitHub 官方 [PR 元数据](https://api.github.com/repos/QwenLM/Qwen/pulls/964)，`merged_at=2024-01-15T04:50:47Z`、base=main、合并头 `204c2c59f49cfa7461e8e02d5ad2f6b3d082f08c`；两父为 `ab109ced9fe05781f5bbd2c3b41500bc58c17eba` 和 [73b34d4a](https://github.com/QwenLM/Qwen/commit/73b34d4a9d32b2cf5c40c10ccd4e1a749deb6b50)。这与 DISCOVERY 留存的 GH Archive 公开 push 04:50:49Z（北京 12:50:49）是不同事件字段，都落窗；本轮未重下载整小时归档，不以子提交 04:43:39Z 代公开合入。实核父版净补丁、[调用链与锁定版入口](https://github.com/QwenLM/Qwen/blob/73b34d4a9d32b2cf5c40c10ccd4e1a749deb6b50/finetune.py#L275-L318)、[Transformers 4.32.0 守卫](https://github.com/huggingface/transformers/blob/v4.32.0/src/transformers/modeling_utils.py#L2294-L2369)及 [实例化](https://github.com/huggingface/transformers/blob/v4.32.0/src/transformers/modeling_utils.py#L2867-L2873)：前版对普通无 `device_map`、非量化的非 ZeRO-3 分支不传此参数，后版显式为真；存在 device map 或特定量化的路径可能已隐式打开。ZeRO-3 前后皆关闭该开关并优先用 `zero.Init`。Accelerate 等前提存在，不推没有 CPU RSS、设备放置、量化/分布式兼容或启动提速。**Books：仅报告**，Ch39「Stage 3」已有分片 ownership、临时完整视图，Ch35 的真实恢复成本段已有物化/暂存峰值分责；旧 HF/Qwen 开关不是通用契约变化。

## 七项重要修订：相对父版的必要证据

| 事项 | 确版差额、采用边界与 Books |
| --- | --- |
| **#13 R311 HAT-Net** | [v3](https://arxiv.org/html/2106.03180v3) 已有分层局部/全局设计及 Table V 的有无对照；[v4 §4.3/T6](https://arxiv.org/html/2106.03180v4#S4.SS3.tab1) 才给固定同 HAT-Net-Small、Mask R-CNN、COCO val2017 和局部网格下的不同全局下采样：338/303/291 GFLOPs 对框 AP 45.7/45.2/44.6，mask AP 41.7/41.6/41.0；独立局部尺寸比较不混算。不是 GPU 时间、峰值或新架构。**仅报告**；Ch15 有改变全局匹配范围须与模型、算术和实测成本分账的规则，新增只是特定检测器的档位比较。 |
| **#14 R368 跨语周期重置** | [v2](https://arxiv.org/html/2307.01163v2) 已有重置与三个 zero-shot 平均提升；[v3 Fig. 4 与 App. E](https://arxiv.org/html/2307.01163v3#S3.F4) 才有预训练损失回弹/恢复、频率反侧和同尺寸多语比较。泰语 49.4→55.0 是同 125M/50 GB/100 语种下的 **Thai XNLI accuracy**，同「泰语 embedding + 英语任务 body」适配，且泰语已在多语预训练数据里，不是完全未见语言；别与同文 Table 3 的 49.4 混用。v3 XNLI Tables 1–2 中 vi 65.8→62.8、en 86.1→85.1，老证据仍是反侧；频率扫描不替每语种和更大模型。**仅报告**；Ch11 词表/checkpoint 对应与 Ch28 预训/适配分责无需因一次旧模型实验改为周期重置惯例。 |
| **#15 R372 共识重排** | [v2](https://arxiv.org/html/2307.06857v2) 已有文本共识与使用 token 概率的变体，**不是 v3 发明有/无 logprob 路径**；[v3 §4.3/T1](https://arxiv.org/html/2307.06857v3#S4.T1) 新的是两种 WMT14 翻译方向上的实验，以及按接口可见性分列。德→英 Codex002 Mean-logp 33.2 对 Consensus-WUCS 34.0 BLEU，同方向 Llama-13B 4.0 对 3.6；这里只针对拥有概率的同表比较，不能与无概率的 UCS 基线混为同一接口。125 是代码任务的样本池，50 是 MiniF2F/XSum 的池，不能充当此翻译结果的总调用/墙钟预算；API 退役使部分模型缺行。**仅报告**，Ch20 的候选池、概率接口与外部正确性已经分账；局部新 BLEU 不改合并原则。 |
| **#16 R407 O3D** | [v2](https://arxiv.org/html/2310.14403v2#S4.SS2) 把两任务在线 Reflexion 笼统报 10 轮，[v3 §4.2](https://arxiv.org/html/2310.14403v3#S4.SS2) 改为 ALFWorld 10、WebShop 3；按实际表题用 Tables 3–4。两版表数未改：WebShop 的 GPT-3.5-0613，Reflexion/O3D/合用的成功率 35/35/46，而 Score 55/61/62；不是新训练或新实验。分开离线轨迹、技能蒸馏费用和在线交互预算，不把 3 轮旧分数解释成与离线路径等成本。**仅报告**；Ch80 的停止上限、额外调用费用和独立验证已分责。 |
| **#17 R414 MCKD** | [v1](https://arxiv.org/html/2311.08640v1) 已有交叉分区标注、成阶段的蒸馏，固定 4k 第二池的增长实验也不是新版第一次出现；[v2 表 1、图 2、§5.3/图 7](https://arxiv.org/html/2311.08640v2#S5.SS3) 新增 ATIS/Snips 语义解析人口和两个分区的联合大小对照。各 50 个金标，Vanilla KD→三阶段为 ATIS 89.5→91.8、Snips 89.3→91.4 F1；阈值自标的 Snips 留 25% 是 70.8，非“筛得越严越好”。图 7 除第二池太小时第一池加量未必有效，还给第一池较小时扩大第二池反向（该图 71.3→69.0 F1）；不把该图读数当新的 ATIS/Snips 行或通用阈值。**仅报告**；Ch29 已有 teacher 代理不等真标签、蒸馏全费用的验收；可保“两池都须核覆盖/伪标质量”的局部条件，不把小金标等同于低总训练预算。 |
| **#18 R433 NPHardEval** | [v2 §4.3/§5.3](https://arxiv.org/html/2312.14890v2) 这组是 few-shot 难度比较、旧 Fig. 6 是任务热图；[v3 §4.3/§5.3/Fig. 6](https://arxiv.org/html/2312.14890v3#S5.F6) **替换**为基准稳健性检查，不只是新增图注或保留原 few-shot 对照后再加图。只核安全聚合：同难度的改善不代表跨难度、跨任务稳健，动态题源不是独立留出；仍需要基准版本、独立评测身份及按任务/难度分母。无操作、样例或规避细节。**仅报告**；[Ch66 的训练污染/行为记忆/运行时泄漏](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) 已明确行为观测不能代直接血缘或独立终测。 |
| **#19 R444 MERA** | [v1 表 4–5](https://arxiv.org/html/2401.04531v1#S5.T5) 对 [v2 表 4–5](https://arxiv.org/html/2401.04531v2#S5.T5)，Mistral 30.4→40.0、Llama-2-13b 28.4→36.8 是总体分，Llama-2-7b 的 MathLogicQA Acc 25.5→27.7 是一项任务；旧榜序失效，并非模型升级对照。**两版 §6 的脚注 14 都写代码 v1.1.0**，建议正文显式写两版共享该标签，不把它当可解释分差的变更。问题解答、考试、诊断随机基线不可混用。**仅报告**；[Ch66 的版本与可复现 Evaluation Object](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-object-必须携带依赖图时间与可复现条件) 已分任务、verifier、执行条件。只有恢复同权重/输入/评分器的 dated run 与输出差分才追原因；当前纠错不因此受阻。 |

## 交接

作者定点投影：#10 更正 τ 的分母语义、补 16/32 反侧并标 Books 已有覆盖；#11 可补开发切分；#14 加 Thai XNLI 与泰语预训练边界；#15 明示 logprob 机制已在 v2；#17 加 v2 双分区反侧、勿与新增语义解析行混用；#18 写「替换」、#19 写「两版同代码标签」。其余保持具体的「仅报告」理由，不改候选日期、不加 Books 写入。精确材料已足够完成本批，不另开外部请求；V3 当前通过仅为格式证据。本轮未改日报、DISCOVERY、Books 或共享状态；不签全日或写后。
