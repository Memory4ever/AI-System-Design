# 08-20 Daily · 独立 Evidence 分批交接

唯一窗口：2025-08-19 BJT。12 项沿用 Popper 的[独立准入](INDEPENDENT_ENTRY_20261123.md)和已落盘的[实际日报 §4](../../20/README.md#4-证据与知识整合)。四批各三项，均可单独签回执、不等其余批次。每项回执点明精确版本、实际读段/表、中心句与反侧，以及通过/具体缺项；不以本作者交接代签，不重扫日期、原榜、无关版本或全文。

续点：[主协调者 exact-v1 回执](INDEPENDENT_EVIDENCE_PRE_20261123.md)已覆盖四批，单/多更新和榜单分母已按原表修复；本清单保留原拟独核边界，不再重复派发。书稿只按四处授权写入，见[实际写后交接](BOOKS_WRITEBACK.md)。

**Books：** 四批只做 Evidence。独核未过不写共享 Books；Ch44、Ch45、Ch36 现有 08-23 作者段均不占用、不锁定、不拟插点或执行 PRE/POST。既有 [Books 差额](BOOKS_HANDOFF.md)是备忘，不作为书稿任务。机构具名材料独立走[日期与正文校准](INSTITUTIONAL_PREVIEW.md)，不计入四批的 12 项。

## Batch 01 · KV 与统一内存

| 本稿项 | 复核最小范围与必验反侧 |
| --- | --- |
| #5 [SamKV v1](https://arxiv.org/html/2508.11661v1#S3) | §§3.1–3.3、4.1–4.2/Tables 1、3、4。检分文档选读、逐层补算与再 prefill 问题；15% 为长度口径、非字节，Llama 3.1 8B 的 HotpotQA 与 MuSiQue 同臂正反各一；跨硬件基线只对齐 F1，不能证明同台 TTFT。仅审论文，不碰 Ch45。 |
| #359 [ZigzagAttention v1](https://arxiv.org/html/2508.12407v1#S2) | §2 的层内角色互斥、§3/Figs. 1–2/Tables 1–2。同 50% 名义预算，核 2WikiMQA/LongBench 反退，固定 16k prefill 的每 token decode 与另图 prefill 分开；不能由少分支宣称同质量整请求加速。仅审论文，不碰 Ch45。 |
| #529 [MI300A UPM v1](https://arxiv.org/html/2508.12743v1#S5) | §§5.1–5.3、6/Figs. 7–9、11。UPM 同一物理池不等无缺页；核 GPU major/minor 与预触页全费，dwt2d 计算段非总时长、heartwall/nn 反例、10–44% 峰值仅四例。不得外推生成推理。 |

## Batch 02 · 训练目标、量化与派发

| 本稿项 | 复核最小范围与必验反侧 |
| --- | --- |
| #69 [Uncalibrated Reasoning v1](https://arxiv.org/html/2508.11800v1#S3.SS3) | 只读 §§2、3.1–3.3、4、合成 Table 1 及必要数学附录。验去标准差的期望比例因子、条件标准差加权的近似、ECE 改变而阈值准确率不变；不采生物部分，不外推真实多 token RL 或生产。 |
| #207 [TCEC v1](https://arxiv.org/html/2508.12094v1#S3) | §3/Eqs. 7–18，§4/Tables 1–2。验忽略局部 Jacobian、时间邻近截断与时间步/通道校准；保 OpenSora 同 W4A8 和 W16A16 的具名相反指标，补偿增量不等低位与浮点的总加速。 |
| #558 [MaxScore v1](https://arxiv.org/html/2508.12801v1#S3) | §3/Fig. 4/Alg. 1、§4/Tables 3–4/Fig. 8。验离散容量流与训练亲和分离、top-2 两阶段不等任意全局精确；比较单因素与组合消融、首层利用率与实际 all-to-all/墙钟不可替。 |

## Batch 03 · 扩散轨迹与量尺

| 本稿项 | 复核最小范围与必验反侧 |
| --- | --- |
| #501 [MixCache v1](https://arxiv.org/html/2508.12691v1#S3) | §3/Figs. 2–6、§4/Tables 1–2，仅采用非停查底模。验全算热身、定期差值调整与粒度选择分层；Wan 14B 480p 的 acc/effi 与各质量维度反侧，区分整任务时延与 offline profiling、实验数据并行规模。 |
| #718 [Signal and Noise v1](https://arxiv.org/html/2508.13144v1#S5) | §§2.2、3.1、4.1、5.1–5.3/Table 1。核小模型预测大模型排序和 scaling error 两个分母、平均 checkpoint **分数**并非多种子或输出集成，MMLU Pro/SocialIQA 的真实反侧和选题再验证。 |
| #719 [MDPO v1](https://arxiv.org/html/2508.13148v1#S3.SS2) | §§3.2–3.4、4.1–4.3/Table 2/Fig. 4。核 masked 状态上的训练目标与 RCR 推理分支分别成立；保 MATH-500/Countdown 的 block/步数，特别纯扩散 256 步组合反退；探测筛样、rollout 与更新数不能混算。 |

## Batch 04 · 状态与评价反证

| 本稿项 | 复核最小范围与必验反侧 |
| --- | --- |
| #88 [FAE v1](https://arxiv.org/html/2508.11836v1#Sx5) | Experimental Setup、Results/Tables 3–6、Limitations。真值逐帧输入与从首帧滚动不可合并；GEL 复用基线和罕见状态漂移；程序条件数不认证迁移，只审预测。 |
| #280 [Text-to-Structure v1](https://arxiv.org/html/2508.12257v1#S6.SS4) | §6.4/Tables 3–4、附录 F；人工三人均分、每数据集 30 实例是 judge 比较，不混作全部实验通用分母。分事实/连贯性与不同图表 judge，相关性不等结构真值。 |
| Cross #27／总 #750 [Preference ranking v1](https://arxiv.org/html/2508.11847v1#S4) | 仅 §§4.1–4.3/Table 1 的非操作统计：原评数与成对人口分母、顶端名次敏感性、不同 top-k 对人/machine 判分的反侧。只核缺失稳健性，不读目标选取、具体记录或操纵/复现内容。 |

## 已准入尾批 · 实际证据交接

[尾批准入](INDEPENDENT_TAIL_ENTRY_20261123.md)不代替证据或 DAY；以下已入实际日报，均为仅报告，无共享书稿动作。

- **A，四项：[§4 从 Sound-CoT 起](../../20/README.md#audio-flamingo-sound-cot-v1)。** #79 的 AQA/近邻分类分母、AF2 对 AF3 反向和混合训练非等费；#151 的网格与 Tulu3 下游反侧；#337 的相同 NFE、SDXL 质量冲突与 SD2.1 反例；#447 同机、模拟链路、两档表值与非 exact。
- **B，五项：[§4 从 ToolACE-MT 起](../../20/README.md#toolace-mt-v1)。** #498 相同样本数/验证器与终态；#579 同机限流与迁移的摊销、别把模拟当实机；#628 只核 Wan2.1 的表口径和质量反侧；#651 的两个消融及 Sudoku 不同位置压力；#990 只核 v2 的 Qwen3-8B 表和共同解码设定、不重复评分。
- **读回结果：** [尾批证据回执](INDEPENDENT_TAIL_EVIDENCE_20261123.md)已通过这九项，并用同版 PDF 关闭未计入的 #551。[DAY 交接](DAY_PACKET.md)只留待查的具名差分及来源分层。首批与四段 Books 的独立证据和 POST 已在原回执，不重做。
