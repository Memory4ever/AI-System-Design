# 2023-12-05 Daily：精确 v1 作者证据

仅 2023-12-04 BJT；日期依据见本日 [同期榜和登记](DISCOVERY.md#原榜与范围)，准入口径见 [非作者校准](CALIBRATION.md)。本文件是续跑记录，不是最终候选表或签收。

| 材料 | 采用的事实、反侧和待判断 |
| --- | --- |
| [AMED-Solver v1](https://arxiv.org/html/2312.00094v1#S3) | §§3.1–3.5、4/T2–5：近二维是观察，不是对全部轨迹成立的恒等式。预测中间时刻和步进修正量，在固定去噪器内做第二次评估来近似学习平均方向，另有复用既存多步求解器的插件。T2(a) CIFAR10 无条件同 5 NFE，iPNDM 13.59 FID 与同 solver 加插件 7.14；同表 AMED 独立 solver 在 9 NFE 是 3.59，反而不及 iPNDM 3.17。T4 的教师/时间近似改变结果，还付离线 teacher、浅网络训练和运行费用。不能宣传无截断误差、全程提速、或把 NFE 当成时延。Ch24 的步进与蒸馏处待比较长期差额。 |
| [DREAM v1](https://arxiv.org/html/2312.00210v1#S3.SS3) | §§3.2–3.3/Eq8–12、§4/T1、附录 T5：先由当前模型估计训练噪声的偏差，再把偏差的受控份额同时写回训练输入和目标，区别于仅做推理求解器修正。作者 DIV2K/SR3 的 T1 中 DRM `p=0` 到 `p=1`，PSNR 28.67→28.10 而 LPIPS 0.189→0.121，支持失真与感知指标可逆向；DRM 不是未修正基线。T5 报训练开销的比值依配置变化，§4.3 的迭代数或步数不是墙钟。只采条件超分辨率，不转成任何基础模型普遍净提速。最终处置见[首批独立回执](EVIDENCE_REVIEW_FIRST.md)。 |
| [LinguaLinked v1](https://arxiv.org/html/2312.00388v1#S3) | §§3.2–3.4、4.1–4.3/F4–6、T2、§5：按设备 FLOPS、内存、链接能力分配图段，单独保顺序和残差依赖，实际不平衡可换段但迁移有开销。固定 int8 BLOOM-3B、2×Pixel 7 Pro+1×Cubot X30，F4(a) 优化分配 vs 论文同构配置的基准分配吞吐 1.61×；全精度用 4 台不同实验，不混分母，多线程/负载均衡是别的操作点。§5 已报告长跑热衰减、续航与框架限制；无跨设备激活隐私保证、严格尾延 SLA 或服务容量推断。待对 Ch54/Ch56 定点唯一 owner。 |
| [SPEC v1](https://arxiv.org/html/2312.00081v1#S3) | §§3.1–3.3、4.1–4.3/T2、5.2/T3–4：受控合成改计数、大小等目标属性，图文双方向做组内候选匹配，把类别分类单报。CLIP 在相对大小 text→image 为 33.4%，同组随机 33.3%，类别分类另为 94.9%；各指标不是同分母下降，也不定位内部病因。结构化合成与人工筛检不是自然图片无偏证明；微调的同任务增量与外部 EqBen/ARO 结果分开。待比 Ch23 既有双侧配对章段，重点是双向分报、不重复泛化反事实。 |

## 第二组已读确版，待 Books 判断和独立证据

| 材料 | 作者证据与可采范围 |
| --- | --- |
| [CoLLiE v1](https://arxiv.org/html/2312.00407v1#S4) | §3.1、§4.1–4.3/F3–4/T1：为了 TP/PP 适配重构模型，接口相似不意味可以透明分发任意 HF 实现。F3 的状态/激活/通信 buffer 差异不由参数数决定；F4 对 HF+ZeRO-3 使用首 10k Pile 样本、pretrain batch 1024 与微调 batch 128，A100/NVLink 对照同时改变 FlashAttention，RTX3090/PCIe 比较也不是各平行手段的单变量。T1 的 LLaMA-65B 指令调优 LoRA 和 AdaLomo 五项均值同 56.9，但 GSM 为 60.5 与 59.7、AlpacaFarm 69.6 与 73.4；是不同目标间折换，不是优化器/PEFT 普遍等价。需对照 Ch41 已有的实测配置预算；不移植原倍率。 |
| [Merlin v1](https://arxiv.org/html/2312.00589v1#S4.SS5) | §§3.2–3.3、4.1/4.5、T5：FPT 用轨迹位置/目标状态做预训练，FIT 将预测轨迹产出放在后续问答前。固定 ITP/FPT/ITD 有、只有 FIT 数据开关的 T5 两行，GOT10K AO 同 51.4，future-reasoning dev 61.2→64.4；不是跟踪和未来判断同时改善。带 FIT、去 FPT 的跟踪为 `-` 不写零。混合图文/跟踪和指令数据，不是对正确轨迹信息做独立操控，也没有可控动作接口，不称 action-conditioned world model。可核 Ch25 对观测预测与行动的既有边界。 |
| [SPOT v1](https://arxiv.org/html/2312.00648v1#S3.T1) | §§3.1–3.3、4.2/T1–4：decoder 的注意力掩码给下一阶段 encoder 自监督，在 AR patch 顺序上每训练步抽一个排列，不等测试多次免费。COCO T1 同 `50+50` 步轮、无测试组合的 (e→f)：有 self-training 时加排列，decoder mBO_i 30.1→34.7、FG-ARI 22.5→36.6；只给 self-training 时 decoder 与 slot attention 方向可相反。T2 的 teacher 默认/随机排列只有 34.6/34.7，不能把全部增益归给 teacher 使用随机。无真实持久对象身份结论，另计 teacher 和九排列推理选项。 |
| [GIFT v1](https://arxiv.org/html/2312.00700v1#S3.SS2) | §§3.2–3.3、4.1/T1–2：冻结的投影权重自身成为 hyper-Transformer 的条件，输出参数残差，不是以当前 token/样本作动态路由。ImageNet-21k 预训 ViT-B/16 的 VTAB-1k 均值，GIFT Dim=48 为 72.1、同投影位置 LoRA Rank=4 为 70.8、Rank=48 为 61.1；Dim 和 Rank 不是等参。ImageNet-1k 预训的同类 GIFT 为 69.7，TOAST 69.6，不作大幅通用优势。视觉分类与投影选择不证明 LLM 适配质量或端到端时延。 |
| [SeaLLMs v1](https://arxiv.org/html/2312.00738v1#S2.SS2) | §2.2/T1、§4.3/T2：从 NLLB 提取并按频次裁剪词片，加 16,512 token 到 Llama-2 基础；T1 的同义英文 ChatGPT tokenizer token 数是统一分母，不是两种模型实际吞吐。泰文对照所报 4.29→1.57 只说编码长度变化；继续训练、指令/对齐与语种覆盖共变，不能由此归因 M3Exam 或翻译质量。保 5L/10L 的覆盖取舍，不拿少 tokens 承诺全端成本或普适性能。 |

## 第三组作者证据

- [StableKeypoints v1](https://arxiv.org/html/2312.00065v1#S3)：优化文本 embedding 令冻结扩散模型的 cross-attention 近似局部单峰；不是直接把原模型注意力最大值当真值。§4/T1 的野外面部 K=8 归一误差 4.35 对 Autolink† 5.24，已对齐 K=10 则 3.60 不优于 IMM 3.19；不能跨列比幅度。CUB-all T4 去等变项 5.4→22.2，去 test ensemble 是 5.4→5.6；timestep 经选择且需学习 embedding/对齐，不能将归属只归高斯约束或声称免费迁移。
- [BAM-DETR v1](https://arxiv.org/html/2312.00083v1#S4.T6)：§3.4–3.6 把区间内部 anchor 和两边相对距离分开更新；分类置信和质量打分也不同。QVHighlights T6 R1@0.7 由 baseline 47.87 到只改边界表示 49.23，继续加双支路 50.26、再加质量打分 51.61，不能把完整差额从评分或 decoder 里挪回表示。限定 temporal grounding 基准，交互或普通 VLM 不自动获得边界精度；核精确时空读出与已有章节的差异前不提出写入。
- [Super Images PRVR v1](https://arxiv.org/html/2312.00414v1#S4.T4)：把 `N×N` 帧排成输入网格，在保覆盖的定 FPS 方案减少 encoder 调用；实际丢单帧分辨率且不证明 encoder token 或墙钟按格同比省。T4 固定 QASIR-L14-336/ActivityNet Captions 的 2×2 输入，R@1 mean 10.1、max 7.6、query attention 15.7；不用 T5 稀疏行两格的小数去补百分比单位，保该表作者仅按调用尺度作等预算设计。效果来自画幅、聚合和时间粒度共变，不作通用视频检索迁移。
- [VideoBooth v1](https://arxiv.org/html/2312.00777v1#S5.T2)：§3.2–3.4/§5.3–5.5，粗层将参考图映为文本条件 token，细层用加同等步噪声的参考 latent 先影响首帧的值再传播给其它帧；不等同每帧贴参考图。在 T2 独立消融，粗单路、细单路、联合训练、粗到细的 DINO 分别 64.9568、66.0378、67.4201、69.7374，不和 T1 外部对照跨表接均值。细路单独可能首帧相似但后续变形；DINO/CLIP 不作长期身份真值，不把无逐样本调参写成训练/时空注意力无开销。

停点：首四项已被 [非作者独核](EVIDENCE_REVIEW_FIRST.md)；另五项的作者证据及 Books 处置已入[日报 §3/4](../../05/README.md#3-候选与判断)，待非作者独核。第三组四项已读确版证据，待对现有书的具体论点后合入 §3/4。首批尚未足量读 STIP、HiFi、10k Words、ViP-LLaVA；#41、#145 仍须解决具体身份与可采防御证据。不据下载计已审，未提取攻击或规避步骤。
