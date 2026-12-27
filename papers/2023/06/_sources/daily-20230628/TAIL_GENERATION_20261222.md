# 2023-06-28：生成侧确版交接与三项先公开追查

2026-12-22，北京时间。由[前一轮 29 条](TAIL_NEXT_20261222.md#普通执行队列29-条)转入 6 条[分项准入独核通过](TAIL_GENERATION_INDEPENDENT.md)并已落实际稿、2 条作者筛选关闭、21 条仍待逐项判断。下面定点确认 [06-27 公告原榜](ARXIV_CS_NEW_20230627011857.html.gz)榜位及 arXiv ID，实读 v1；分项独核不改变候选日期、不作整日验收。

## 可交非作者的五项

| 榜位与确版 | 拟留的独立增量与证据上限 |
| --- | --- |
| #32 [Decoupled Diffusion Models v1 §§3–4／Table 1](https://arxiv.org/html/2306.13720v1) | 训练时把信号演化与布朗噪声分开建模，分别预测重建项和噪声；不是直接对现有 checkpoint 插入 Restart。在无条件 CIFAR-10，10 NFE 下 DDM/LSGM FID 为 13.92/27.64，1000 NFE 为 2.40/2.19；只能说明该表预算交叉，不是全预算最优、同 checkpoint 消融或墙钟提速。正文与表内修复数字不一致，不采用。 |
| #45 [ZestGuide v1 §§3–5／Tables 1–2](https://arxiv.org/html/2306.13754v1) | 启用引导的步从冻结模型内部交叉注意力构造掩码代理，以 BCE 梯度纠偏；不需额外布局训练，但采样要算梯度，默认引导前半程。优先同一 2.2B LDM 的外部分类器与原模型消融，不当成 Stable Diffusion 对照；掩码 mIoU 和 FID 要分开看，小物体／强引导取舍保留，不归功于另加的 Paint-with-Words。 |
| #349 [Decompose and Realign v1 §3／Tables 1–2](https://arxiv.org/html/2306.14408v1) | 用户先指定文本片段和条件图的配对；分别做局部配对和全局提示分支，按配对替换全局分支注意力再组合。Table 1 深度例中 **SD+ControlNet**→该方法的文本相似从 0.6971 到 0.7554，而深度条件距离从 91.54 到 93.24（低更好）；该行不是 T2I-Adapter。新的是多条件分解与对齐，不是同时提升两项、自动解冲突或没有额外分支。 |
| #403 [A-STAR v1 §§3–4／Table 2、Fig. 8](https://arxiv.org/html/2306.14544v1) | 在测试时 latent 优化中分开处理同一步概念注意力重叠和跨步消失，不依赖用户掩码。Table 2 在三组双对象提示上分别消融两项；例如 animal–object 的 BLIP 文本代理为基础 0.78、只留存 0.83、只分离 0.82、两项 0.84。补充 CLIP 图文相似不是独立真值，也不把 proxy 当成属性绑定保证或无开销。 |
| #440 [CAC v1 §§3–4／COCO 对照表](https://arxiv.org/html/2306.14636v1) | 把用户空间布局直接注入前向交叉注意力，不像 #45 每步用掩码损失回传。SD 2.1 的 COCO mAP50 0.0588→0.1650，但 KID 0.00733→0.00786（低更好）、50 步 V100 墙钟 9.20→9.28 秒；mAP 是检测器代理，不能写成生成质量全面提升或零成本。 |

## 执行侧补一项交接

- #412 [U-TOE v1 §§IV–VI／Tables III–V](https://arxiv.org/html/2306.14574v1)：拟仅日报收编译后量尺。整模型重复原生测时与编译后算子经 uTVM RPC 各计各的；ELF 内存／存储是关闭动态分配后的静态口径，算子可能已融合或插入量化操作，权重标签可辅助回溯而非一一对应。Table V 的 STM32F746 上小型 TFLite sinus 案例第二个 fused dense/add/ReLU 为 46.682 µs、算子测时占比 80.23%，不是整模型墙钟占比；跨板实验用一个量化 LeNet-5、关闭缓存、十次测量，不做通用板卡排名。

## 筛选关闭与余队列

- #469 [SEAttnGAN v1 §§3–6／Table 1](https://arxiv.org/html/2306.14708v1)：作者筛选关闭，不给分。删去一组注意力同时更改上采样、残差和多阶段损失；参数与运行时报告改善，但未把删注意力的因果效果隔离，也未给出等质量端到端计时。对原 AttnGAN 的 CUB IS 4.36→4.32，而 FID 23.98→15.03；COCO 也承认偶有缺陷需生成多次。保留为单个 GAN 配方的取舍，不作为普适执行机制。
- #163 [GPU CFD 搜参 v1 §§3–5／Figs. 5–10](https://arxiv.org/pdf/2306.14011v1#page=4)：作者筛选关闭，不给分。固定 SENSEI 二维入口 3328×1024，三类 GPU 各 7,500 训练与 2,500 组配置内留出；合训把三类 GPU 都加入训练，只用理论 FLOPS 特征近似硬件。结果是同问题、已见硬件的配置排序，不是真实留出 GPU 的迁移；每卡采样另需约 24 小时，原文 70 倍是程序 GPU/CPU 对照，不是本搜索收益。没有独立的项目执行增量。
- **生成余 4：** #240/#358/#456/#501。**行为评测/反馈 11：** #111/#170/#181/#197/#207/#223/#302/#310/#414/#536/#544，沿用前包范围限制。**模型/执行 6：** #88/#90/#252/#296/#337/#444。#296 [MobileSAM v1 §3](https://arxiv.org/html/2306.14289v1) 已读：蒸馏图像编码后保留原 mask decoder；与 teacher mask 的同 prompt mIoU 是一致性，非人工 GT；GPU/数据不匹配不作训练提速。下一步定点核代码与权重首次公开，不把当前 README 倒推到公告时刻。以上 21 条全是普通执行，不依赖本包 6 条独核。

## 具名工作量

- **H2O #180（只剩论文增量裁决）：** [06-21 早仓证据](H2O_DELTA.md)外，再读该公开 PushEvent 精确头的 [OPT-30B 脚本](https://github.com/FMInference/H2O/blob/1182ffdc0224b5d9a872f9af2ce9606c521b4b00/h2o_hf/scripts/lm_eval/experiments.sh#L1-L8)：已有 OpenBookQA/COPA 的 full/H2O/local 配方，不能当成 06-27 首次披露。在该头自带 `h2o_hf/` 非 vendored 树中未找到结果表，不证明外部从未公开。[分项独核](TAIL_GENERATION_INDEPENDENT.md)指定 [v1 p.9 Table 4](https://arxiv.org/pdf/2306.14048v1#page=9) OPT-30B 5-shot COPA：Local 48、H2O 84 都是 20% KV 预算，Full 85 是全量参照。暂只留该增量裁决，不重收机制、吞吐或理论 headline，也不写无损。
- **RVT #543（再查早期是否已披露消融）：** 06-26 北京时间 21:00:42 第一作者已有[公开视频](https://www.youtube.com/watch?v=mIQN4f3KSA8)。正常回放实际取回 [早档](https://web.archive.org/web/20230626205340/https://robotic-view-transformer.github.io/)（北京时间 06-27 04:53:40）和[次档](https://web.archive.org/web/20230627042434/https://robotic-view-transformer.github.io/)（12:24:34）；两份页面均已有 18 RLBench 任务／249 变体、较 PerAct 相对成功高 26%、36 倍同效果训练速度和 2.3 倍推理速度，不能按论文重算。项目页所链方法图和窗外视频的实际消融披露仍要定点读；只比较 [v1 Table 2 左表](https://arxiv.org/html/2306.14896v1) 的同设置受控差值（如仅改正交到透视 62.9→40.2），不以两页摘要未列数值证明从未公开或已获准入。
- **LongCoder #541（早权重 vs 当窗正文/实现，尚一次裁决）：** [HF 讨论 API](https://huggingface.co/api/models/microsoft/longcoder-base/discussions/1) 记录第三方转换 PR 创建于 06-12 10:53:04Z，未隐藏、未编辑；PR 提交 `73d5c4da86a3afa0694067dee0bb1fe27da40f4c` 的父节点是 06-08 权重提交 `d7ce2671b43b69abca215495dc8d1f7b573d23ea`。这表明权重已被第三方处理，不能单靠当前 PR 可见性确定当时的公开范围。[CodeBERT 路径历史](https://github.com/microsoft/CodeBERT/commits/master/LongCoder.atom) 中 [Add LongCoder](https://github.com/microsoft/CodeBERT/commit/7831e8df6b678a3060eeeb7de28a6caca65892c6) 与 [README 后续](https://github.com/microsoft/CodeBERT/commit/177cb0a11732c83b726307ae599c054c8741054e)的提交时间分别为 06-27 06:15:35Z／06:18:28Z（窗内，提交时间不是 PushEvent）。剩下只比早权重制品已能读出的 bridge/memory 与 [v1 Table 6](https://arxiv.org/html/2306.14893v1) 的无预训练和固定 KV 预算对照，再决定是否只收论文证据；不改候选日期，本次不进 §3。
