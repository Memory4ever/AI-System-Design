# 2023-12-30 Daily：九项论文证据与具名版本校准

独立复核：Codex `01a25b22-0d3a-7032-a3dc-dc7be61cbeec`（非本日报作者）。来源窗 2023-12-29 BJT，UTC [12-28 16:00, 12-29 16:00)。复用[既有首批准入](CALIBRATION.md)，不重做用户负责的前四项[运行时回执](EVIDENCE_REVIEW_RUNTIME.md)和[两个接口](RELEASE_REVIEW.md)。这不是日报 §6 或 Books 写后。

## 具名修订和早发

- **#611 SwapMoE：准入重要修订，不重复评分。** [v1 §5.3 Fig. 4、Eq. 4–5、算法 1](https://arxiv.org/html/2308.15030v1#S5.SS3)已有给非驻留专家遮罩并重新选 top-k 的 exchange 路径，也给 skip 路径；不能以「v2 首次引入 mask、重定向或异步」作为差额。v2 [§§3.2–3.5](https://arxiv.org/html/2308.15030v2#S3)把 mask→softmax 固化为当前推理路径、明确新专家完成加载后的切换、分开量测加载与计算并将其用于按层配置；有新的 Jetson Nano/AGX、SwitchT/SAMSum 与 GPTSAN/日语维基证据，不与 v1 GPT-MoE/WikiText-103 合并。v2 T1 的 Swin 0.9 GiB 预算实到 0.94、SwitchT-16 3.5 GiB 档实到 3.58；SwitchT-16 2.0 GiB 档从原模型 4.08 GiB/0.82 s/.24 到 1.64 GiB/0.45 s/.21，非等质量。profile 用到并重复 10% 测试数据，不是完全独立压力测试。是允许改语义路径的近似服务，不能替本窗 Mixtral 的真 router 路径证明无损。
- **#707 Math-Shepherd：准入重要修订，不重复评分。** [v1 §6](https://arxiv.org/html/2312.08935v1#S6)明确缺生成器继续微调，v2 [§3.5 与 T2–3](https://arxiv.org/html/2312.08935v2#S3.SS5)增步骤末奖励 PPO，而非重命名已有的生成后 PRM。T2 是 greedy，Mistral-7B/MetaMATH 在 GSM8K/MATH 分别 77.9/28.6、ORM-PPO 81.8/31.3、步骤 PPO 84.1/33.0；T3 的 MATH500 是 256 条候选，PPO 后只用 PRM 的 41.1 低于纯自一致 42.3，而 PRM 加自一致是 43.5，不能串成同分母的单次逐步改进。继续采样标注、训练、采 256 条验收的费用全分开。Ch31 已分开训练过程评分器、搜索取分、策略更新及局部标签不是步骤真值；初步判断只报告确版，不需改变该分工。
- **#478 维持不重计首发。** 独立复取[公开 archive](https://data.gharchive.org/2023-12-05-14.json.gz)事件 `33906420939`，`public=true`、`refs/heads/main`、2023-12-05T14:39:07Z，head `023af89ff94bbda72eb87a232c43201a0b92ca8b`。实取[该 SHA 的会方首档](https://raw.githubusercontent.com/sslneurips23/sslneurips23.github.io/023af89ff94bbda72eb87a232c43201a0b92ca8b/paper_pdfs/paper_40.pdf) 357,665 bytes、14 页、SHA-256 `46eb5cf106930bdb45a2855f1437ac6631ca1cd088db20c1802dfd9e65b277ef`。旧稿 §§2.2–2.4 已含 SubLoRA、预测平滑和子样本界；p.12 Fig. A.2 的乱序对照也已公开，不能把[新排版 v1 Fig. 4](https://arxiv.org/html/2312.17173v1#S6.SS2)当首次机制或反例。公开上界是 12-05，不用会期或文件创建日期猜全球首发。
- **#721 / #729 关闭为非实质修订。** 独立实取四份确版 HTML，按顺序比较去空白的 `p/th/td/figcaption`。[LatestEval v1](https://arxiv.org/html/2312.12343v1)→[v2](https://arxiv.org/html/2312.12343v2) 25 表头、82 数据单元格同序不变，变化是行文、图注和重排，核人评和七月切片无设计差额。[InternVL v1](https://arxiv.org/html/2312.14238v1)→[v2](https://arxiv.org/html/2312.14238v2) 的 2,456 个数据单元及 80 个段落相同，37 条图表说明仅 T9 的 12→9 变化。此是文字与表格核对，不宣称原图像素完全一致。
- **DeepSeek PAL-Math：维持本窗版本订正的代表排除。** 本窗[3963f91](https://github.com/deepseek-ai/DeepSeek-Coder/commit/3963f912c0e2f09e226aaea21a3f5029d0a30edf.patch)只改 README 比较表；33B 末列 67.9%→65.8%，同一行也有首列上涨，不是权重升级。前窗[a1874c8](https://github.com/deepseek-ai/DeepSeek-Coder/commit/a1874c8784fffb543be6dfcf2ccb01aa311ab077.patch)在聚合循环使用当前 `rank` 而非 `args.rank`，确是纠错信号；没找到可绑定两版表的评估日志/配置，不把版本邻近当差额因果，也不推进本窗 Books。

## 九项作者证据

| 材料 | 独立核对与给作者的处理意见 |
| --- | --- |
| [ManipLLM v1](https://arxiv.org/html/2312.16217v1#S4.SS2) | **通过，建议补评价分母。** §§3.1–3.2 分开接触点/姿态预测、深度投影和闭环阻抗反馈。T1 里各公开 baseline 主对照限初始位移，同 train/test 划分与末端执行器，作者长程是自己的另行行；VoxPoser 14.0%/69.0% 仅开抽屉。不能推规模化动作成功或安全。Ch26 已区分可执行动作接口与真实反馈，只报告。 |
| [Causal Representations of Space v1](https://arxiv.org/html/2312.16257v1#S6) | **通过，建议补不同消费者。** §6.1 主要是另训国家分类器 logits，定向个例可移动 logits 却不翻最终类别；§6.2 是 GPT-Neo 12 层干预、受限国家提示的首个标签 token 预测，正向变化很小，反向破坏大并不能排除同时破坏其他特征。Fig. 13 图注与正文对变化标注疑有错位，不抄作精确对照。维持不称内部独立地图，只报告。 |
| [Cloud-Device Collaborative Learning v1](https://arxiv.org/html/2312.16279v1#S3.SS4) | **通过，需写明更新边界。** 式 (7)–(8) 与算法 1：筛中的实例上行，云侧 teacher→student，压缩相对于基座的更新再下行；不只是「蒸馏 adapter」，§4 允许更新 normalization、linear bias、LoRA 与 Q-Former queries。T1 源基线 MC/DA 47.95/45.55，对 51.88/48.74，T2 是另一任务。公式/论文不能验任意低比特融合、云联机尾延迟或隐私。只报告。 |
| [Task Contamination v1](https://arxiv.org/html/2312.16337v1#S2) | **通过。** §3/T1 的 12 个模型是 5 闭源和 7 开放权重；§§4–7 分开发布日期/时间筛查、可核语料、诊断证据以及各任务相对于多数标签基线，人口不同。§8 的相关只针对所测 Spider 分析，不是任务暴露给分数造成的独立因果量。仅保防御用途、不留操作细节，Ch66 已区分评估分布与污染，不写书。 |
| [PanGu-Draw v1](https://arxiv.org/html/2312.16486v1#S5) | **通过。** T1 COCO 7.99、CFG 2，仍劣于表列 Imagen 7.27 / RAPHAEL 6.61；T2 是 COCO-CN/CFG 9，T3 是另一个 339 prompt 人评。时间拆分、文本与数据加工同变；不把双语模型横比当分阶段训练唯一因果。Ch24 已有阶段分责，保持仅报告。 |
| [In-Context Majority Label Bias v1](https://arxiv.org/html/2312.16549v1) | **通过。** RB@10 的单位是网格上靠近该模型峰值的比例（两二分类各 11 格，三分类 15 格），不是越过统一质量门槛。T1 OpenLlama-7B/BoolQ 加指令后 RB@10 .546→.636，但平均加权 F1 .450→.443，是真正反侧。任务/家族/尺寸不能拼为规模定律；Ch66 现有相对人口和协议，保有限例不写。 |
| [I2V-Adapter v1](https://arxiv.org/html/2312.16693v1#S4.SS3) | **通过，建议补 50 对与反侧。** §4.1 第 1 帧不加噪、不纳入 16 帧训练损失；T1 实际只取 MJHQ-30K 的 50 对图文，CLIPTemp/FlowScore 分别 .9389/.7124，WarpingError 11.8388 高于 Pika 9.4587，不能称各维最好。分开首帧外观与目标时序，不以外挂示范授兼容性或无损。Ch24 已涵盖，保日报。 |
| [Gradient-based Planning v1](https://arxiv.org/html/2312.17227v1#S5) | **通过，建议保反向格。** 算法 1 返回所选轨迹的首动作；T1 是 100k、10 测试回合、三 seed，Grad-MPC 在 Reacher 优，Walker 和 Cheetah 均非最优。Fig. 3 图题 150k、基线虚线 100k；T2 另用预训练 500k Dreamer，ball-in-cup 方差很大。冻结 policy 初始化不表示梯度 rollout 免费，更不等真实环境能安全复现。Ch25 已分开预测、搜索与反馈，保日报。 |
| [The LLM Surgeon v1](https://arxiv.org/html/2312.17244v1#S4) | **通过。** §§3.2–3.6 区分块曲率与补偿更新，T1 为结构化、T3 为 2:4，不能以硬件可用性对齐；§4.1 明确 50% 结构压缩不胜直接小模型。T2 的交错 LoRA 表限 OPT-125m，含未剪枝 LoRA 自身收益，作者对较大模型未见改善。Ch49 已明确表示、执行和实际代价分别验，不需给这组 PPL 增加部署结论。 |

未签日报。两项重要修订待作者落稿后按实际措辞增量复核；第二批新增稿按单项另核。Spike No More 的前向尺度差额由作者提 PRE、主对话协调真实写入与另行写后。未编辑 Books、作者 README 或共享索引。
