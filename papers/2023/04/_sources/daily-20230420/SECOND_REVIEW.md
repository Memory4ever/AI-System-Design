# 2023-04-20：Beauvoir 非作者证据复核

复核对象：[作者交接](AUTHOR_READY.md)、[日报 §§1–5](../../20/README.md)和来源原件。**局部通过，需修正；不是日级 FINAL。** 本回执未改正文、Books 或共享状态。实际核 14 份 v1 的必要方法/实验、AttMemo 两版、ChatGLM 交付与直接父版；其余按有影响的修订及代表性排除抽检，没有遍读附件或复现。

## 要求作者处理

1. **Video LDM 比较跨了 Table 1 的两半。** [v1 §4.1 / Table 1](https://arxiv.org/html/2304.08818v1#S4.SS1)左侧的同组结果是 LVG `478/53.5`、Ours `389/31.6`、Ours (cond.) `356/51.9`（FVD/FID），都不是右侧小模型消融里的 `534.17/48.26`。要说明两个指标会背离，可分别用右侧小模型 Ours `534.17/48.26` 对 context-guided `508.82/54.16`，或同一 latent decoder 图像／时序微调的重建 FVD `390.88→32.94`、FID `7.61→9.17`。像素上采样是另组 `165.98→45.39` FVD、`19.71→19.85` FID，不可混为解码或生成对照。准入机制通过，修正对照后保留。
2. **Outlier Suppression+ 的具体 Books 覆盖还没有成立。** [Ch49 分布诊断](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果)实写 WHT/列尺度的所有消费者匹配及量化前后区别；校准段的 AWQ 是成对缩放；通用 affine quantizer 的 zero-point 也不是把非对称输入中心平移后补偿后继线性的偏置。不能用旋转标题盖住本次作者主张的独立平移与缩放消融。请给确切现有段，或定点提出差额给 Ch49 主协调；若判断只列在报告，需有不改变已有设计判断的具体理由。正文 [v1 Table 4](https://arxiv.org/html/2304.09145v1#S4.T4) 的数字通过（`77.5/76.5`、`69.4/66.5`、`80.2/77.7/63.7`）；保实际非对称中心和平移只在相邻仿射消费者能完整补偿的条件。
3. **数据预处理的数值和性能口径补齐。** [§4 / Fig. 5b](https://arxiv.org/html/2304.08925v1) 的 ResNet50 用 8 GPU；DALI hybrid 16 vCPU 已能喂满，推预处理回 CPU 后 48 vCPU 才喂满、约 3.03% 训练改善。Fig. 4 的流水画像可保留，但不是该数值出处。[CPU DeepGEMM §4](https://arxiv.org/html/2304.09049v1#S4) 的 `1.66×` 是 i7-9700K/AVX2 上抽取卷积层的 geometric mean，端到端 `1.58×` 是另一组选定 CNN；明确其 W2/A2 对 QNNPACK INT8，ARM NEON 实现没有漂亮结果，别将它与今天同名 GPU 库或同精度 kernel 速度相混。

## 其余入选证据

| 材料 | 实际独立核验与边界 |
| --- | --- |
| UniMax [§§2–4](https://arxiv.org/html/2304.09151v1) | 通过单语言重复上限和无余量再分配。Table 2 的 τ=1.0 `81.2`、τ=3.33 `82.8`、主 UniMax `83.1`；限制 N 的三行是另一小对照，不能把 N=1 的 `82.2` 当主配置。Table 3 XL 的 TyDi QA 对原 mT5 有反退，按语种限制和尺度，非公平保证。 |
| SViTT [§§3.2–3.4、Tables 1–3](https://arxiv.org/html/2304.08809v1) | 通过局部／随机／全局 attention 边及后续 token 节点的差异。DiDeMo 16 帧直接稀疏 `47.7` 对 4→8→16 `52.2`，课表是改变的条件，不是只换帧数或确定硬件速度。 |
| Behavior Retrieval [§§3–4](https://arxiv.org/html/2304.08742v1) | 通过少量目标轨迹决定选择普通离线状态–动作数据，实际 Office Image `0/10/64%`、Office State `76/76/85%`；物理扰动 `3/10` 对 `4/10` 是小样本不同支路，非真实可靠性或安全声明。 |
| 摘要校准 [§§3–4](https://arxiv.org/html/2304.08653v1) | 通过 sequence/token ECE 与选择性生成分责。表中 DE/SNGP+DE 的 Reddit `0.63/0.90`、跨集均值 `0.88/0.70` 的单位均乘 `10^-3`；保十成员预算、选定质量代理和负切片，不给置信度等于事实。 |
| Romanization [§§3–4](https://arxiv.org/html/2304.08865v1) | 通过 WikiAnn 未见脚本的原词表 `18.39→26.89`，另为不同适配策略的 `Non-TransLA+EmbLex 49.01` 对 `TransLA+mPLMft 47.44`；不得把第二对叫同一扩词表 A/B。可按现有报告边界继续。 |
| Symbolic solver [§§3–4](https://arxiv.org/html/2304.09102v1) | 通过普通代数受限对照；配置相同的 3-shot+principles 加／不加 SymPy 为 `69.4/22.4`，同表 3-shot PAL `73.3`、作者 Algebra 声明式 `76.3` 对 3-shot PAL `56.2`。非所有普通题都优于 PAL，不能由求解保证形式化正确。 |
| NaturalSpeech 2 [§3.1、语音 Table 5](https://arxiv.org/html/2304.09116v1#S3.SS1) | 只核文本所述 RVQ 后向量表示和时长/音高，以及 WER `7.10/14.80` 与 `2.26/6.99`，不同训练人口不是相同预算。未访问音频、歌词或音乐。 |
| Relevance Judgment [§§5–6](https://arxiv.org/html/2304.09161v1#S5) | 通过既有 TREC 人评对照；`κ=0.26` 在 Table 5 的特定二值裁切，不同 Table 4；`0.52` 为所引另一实验的两种人评，不能称同批直接对照。正文宜把该段模型写成确版 §5 的 GPT-3.5，而非 GPT-3。 |
| TPVQA [§§IV–V](https://arxiv.org/html/2304.08587v1) | 通过动作前状态和动作后效分别决定重规划、复查或重试；普通洗碟 Table II `0.79/0.45` 是后效措辞与直接问成功的问答准确率，不是机器人完成率。只取普通家务对照，不给安全许可。 |
| Straggler SGD [§IV](https://arxiv.org/html/2304.08589v1#S4) | 通过联合决定采纳到达人数与局部 batch 的时延模型；50 worker 是理论凸设定、`1e-3` 是计算目标，约 17% 是较有利区域的通信额外开销而非普遍值。非现代 GPU 生产测量。 |
| AttMemo [v1](https://arxiv.org/html/2301.09262v1)／[v2 §§6.8–6.9](https://arxiv.org/html/2301.09262v2#S6.SS8) | 重要修订通过：旧版已有 GPT-2、APM 库、按层选择，新版 Fig. 14 以三个高度剪枝模型给保守档平均约 19%；Table 8 `90.31→89.69`、激进 `82.97`。65B 对照实际为不同 CPU/GPU 资源，并非启用 AttMemo；7B 只有在 SST2 的两个代表层的相似性诊断。实际 Ch45 现文先保相同 prefix KV 下的 `(a,Z)` 聚合，再切 Session State；此设计复用整个从旧序列取得的 softmax APM，仍乘当前 V，差异真实。Ch45 PRE/授权/实际 POST 由主协调处理，非本回执授权。 |
| ChatGLM [PR #707](https://api.github.com/repos/zai-org/ChatGLM-6B/pulls/707) | 通过具名交付：同窗创建 `13:36:21Z`、主支合并 `14:54:09Z`，merge `44c9b8b…` 确增 `ptuning/web_demo.py/.sh`；与直接父版 `1ce0b76…` 中原 `ptuning/main.py` 实读相同 prefix state 装载和条件量化。互动消费者增加，不等重新训练、新格式、量化发明或运行可靠性实测。 |

## 来源和排除抽检

- 从本地 gzip 独立复算原榜为 Wed 19 Apr `264/30/214=508`；14 个 v1 原位 `31/33/57/87/121/124/144/172/221/244/257/259/261/290`、重要修订 `#414` 均匹配。实际检查只限已记录的训练、执行、多模态、RAG、评估与工具普通任务。独立未重放旧榜 TLS 故障或每个机构 CDX；仅依据成功本地原始正文和交接记录保留它们的边界。
- Google Atom 原字段 `2023-04-18T13:19:00.000-07:00`、单条热图，与具名较早原稿去重。实际回读 DeepMind 本窗首屏 12 个可识别的 2023-03 或更早 arXiv ID 和 Next；FAIR 的实际 `.timestampContent` 卡片日期为 06-18 至 06-22，另有未加载部分，不将捕获时点视为这些论文公开日。Anthropic 的 `Privileged Bases` 可见，现行 Seed 检索不替历史日窗。作者 `DISCOVERY.md` 开头的 Anthropic/Meta 重放失败现在已有正文，请标明是旧状态或用后续成功条目覆盖解释。仍不把未恢复机构档案用于正面证据、Books 或无遗漏断言。
- 代表性排除：`2304.09103` 完整题摘确提 GPT-3.5/GPT-4 实验，不应说无实验；未展示改变具体项目评估决策的报告限制或控制，排除理由成立。KALE `#458` 两版必要主表不变、GeLaTo `#487` 同数值但有多处行标签改名（不只 `+`）、Canvas `#494` 摘要增仓链接不等技术首次发布；不传回旧日报。ChatGLM #685/#704 的实际改文件均为 `PROJECT.md`，不作运行新增。没有给未抽检标题、无关领域或没恢复的目录盖无遗漏章。

恢复点：作者修正上述硬错误与指向，再由相应独立复核者核 Ch49 具体 disposition、AttMemo PRE/POST（写则必核）、实际修改和整日 §6；V3 结构在本次读到的文档上已独立复跑通过，不替代语义审查。
