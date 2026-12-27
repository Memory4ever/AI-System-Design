# 2023-05-26 Daily：新增十九项中的末九项独立证据复核

**复核者：Sagan（非作者）。结论：九项准入、标准完成和仅报告处置均可保留；下述三处正文收窄后，本票可由主协调纳入 §6，不代整日通过。** 对照 [Popper 交接](AUTHOR_TAIL_HANDOFF.md)及[实际报告 §3–4](../../26/README.md#3-候选与判断)，逐项读 exact-v1 的必要方法、对照和局限。两套现有 v1 PDF 缓存逐文件 SHA-256 相符；页次按 PDF 从 1 起算。范围仅 `#407/420/437/441/454/533/556/580/605`，不复核前十项、七个边缘项、源窗覆盖、早期候选、整日结论或 Books 写后。

## 关闭前给作者的三处收窄

- **#437 CaMeLS：** §4 加上「均匀权重基线在适配后另做一次 QA 微调，CaMeLS 不做；比较两条实测适配流程，不是只交换 token 权重的单因素试验」。v1 §4.2、p.6 明说该额外阶段只用于均匀权重模型，并复用初始 QA 微调的数据；Fig. 4 不应被当作严格的换权重消融。
- **#454 Fourier Transformer：** §4 把「4K LRA Text 相对 vanilla 17.7×、显存 .18×」写全为「同 batch 16、单 A100-80G 下，基准每秒步数 17.7×、峰值显存 .18×」。Table 2 不量在线生成速度。ELI5 的反向读数归于未追加预训的 Fourier-BART 行，不归于追加预训行。
- **#605 LayoutGPT：** §4 将「归一、示例和指令」改为「坐标归一、in-context 示例的 CSS 格式、前置任务指令」。Table 3 三个列开关不包含有无示例或示例选择；第 1、8 行都用 GLIGEN。若保留「选择样例」只作另计开销，不作这张表的消融结论。

## 九项确版读回

| 原榜项 / 原件 | 证据和边界 |
| --- | --- |
| #407 [SmartTrim v1](https://arxiv.org/pdf/2305.15033v1) | §§3–4、pp.6–7/Table 4。METER/VQA 单实例 Xeon E5-2640 v4 平均延迟；原版、SmartTrim 2.0×、FTKD 2.0× 的 GFLOPs / ms / VQA 分别为 `48.30/343/76.78`、`26.2/214/76.44`、`26.0/192/67.82`。相近 FLOPs 不等墙钟，FTKD 降模型深度；BLIP 任务表不能代这组 CPU 计时。 |
| #420 [Arithmetic Causal Mediation v1](https://arxiv.org/pdf/2305.15054v1) | §§3–4.1、pp.3–5/Figs. 3–4，主模型 GPT-J 6B，附录 E 是 Pythia 2.8B。Fig. 3 是所赋正确答案概率的间接读数，Fig. 4 才是预测正确性改换的频率（期望变化较高于 20–21 层、破坏性变化较高于 15–18 层）。同答案扰动不等每次预测转错；§4.4 事实题另测，不还原完整算术算法。 |
| #437 [CaMeLS v1](https://arxiv.org/pdf/2305.15076v1) | §3、p.4/Fig. 3，加权 token NLL 做内层一步，读后 QA 标签供外层损失。§§4.2–4.3、pp.6–7/Fig. 4 是 StreamingQA、SQuAD、ArchivalQA 的相对 F1、四条抽样流的标准误；82M DistilGPT-2 是训练 proxy，2.7B GPT-Neo 是实测迁移对象。适配收益不等无遗忘，比较条件按上补。 |
| #441 [Cream v1](https://arxiv.org/pdf/2305.15080v1) | §§3–4、p.11/Tables 3–4 的 Cream-Vicuna7B 有辅助与仅视觉输入，DocVQA/ChartQA/InfoVQA 为 `80.0/61.6/42.4` 对 `45.8/50.0/22.8`。只认原文无外部 OCR/对象检测器可用时的输入条件，不从跨表推断只有一项训练配置变化；192 是传给冻结 LLM 的软提示长度，不是整段 OCR 成本。 |
| #454 [Fourier Transformer v1](https://arxiv.org/pdf/2305.15099v1) | §4、p.4 对 hidden 序列做 FFT 后裁高频再逆变换，不是选择原始 token；§5、pp.6–8/Tables 2–4。相同长度内同 batch，1–3K 为 32、4K 为 16；CNN/DM 的 BART、Fourier-BART、追加预训 ROUGE-L `40.90/41.30/41.34`。ELI5 未追加预训的 `26.2/25.98` 低于 BART `26.8/26.6`（ROUGE-L/F1），不混不同任务、预训或在线账。 |
| #533 [SPECTRON v1](https://arxiv.org/pdf/2305.15255v1) | §§3–4、pp.4–9/Tables 1、3，只读普通语音的文本方法与汇总表。LibriSpeech 3 秒输入，续写经 ASR 转写后用 GPT-2 Medium，作者标作 log-perplexity 的 Table 1 为 `126.08` 对 AudioLM 3-RVQ `138.96`；Table 3 另消融文本监督、谱损失与预训练组件。未取音频，不将转写代理当声学保真或身份能力。 |
| #556 [Iter-RetGen v1](https://arxiv.org/pdf/2305.15294v1) | §3、pp.3–4/Fig. 1：首轮查原问题，后续把上轮完整生成作为原问题的检索上下文，不是把它原样当最终回答。§4、p.6/Table 2 HotPotQA T=1/2 EM `39.2/44.1`、text-davinci-003 评审 Acc† `65.5/71.2`，MuSiQue T=2/4 Acc† `41.0/40.8`。Table 3 的 T=2 是两次生成 API、每轮 5 个段落，不是总 token、时延或独立真值认证。 |
| #580 [SD + DINO v1](https://arxiv.org/pdf/2305.15347v1) | §4、pp.6–7/Tables 2–3。SPair-71k 最近邻 PCK@0.10 的 DINOv2-B/14、SD、融合为 `55.4/54.4/62.9`；TSS 有效流场一阶差分均值 SD `5.90`、融合 `5.96`，低才平滑。未为点匹配任务训练不等无表征预训，没有端到端吞吐测量。 |
| #605 [LayoutGPT v1](https://arxiv.org/pdf/2305.15393v1) | §§3–4、pp.6–7/Tables 2–3。GPT-3.5 普通二维空间提示，Table 3 第 1/8 行固定 GLIGEN，布局准确率/图像 GLIP 准确率 `55.12/34.35` 对 `82.54/52.86`；只开归一的第 4 行 `44.10/26.43`，并非各开关单独都增益。两阶段量尺不互代，未验证三维物理或控制。 |

九项 §3 实际为 `2+2+2=6`、标准完成、仅报告；不新增 Books 写入或改变候选日期。仅落本票，正文和共享文件未动。
