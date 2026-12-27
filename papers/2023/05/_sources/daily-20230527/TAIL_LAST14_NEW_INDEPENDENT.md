# 2023-05-27 Daily：有界尾部 New 后十四项独立确版复核

**结论：14 项的准入与窄证据均成立；下列五处正文更正后，本分项通过。** 复核者：Popper，非作者。逐项对照[当前 §3–4](../../27/README.md#3-候选与判断)、[当日追踪](DISCOVERY.md)及原件 v1 的摘要、主机制、比较条件和负边界。只复核指定后十四项；不复核 Beauvoir 的前十、原 23 项、Replace、机构源、Books 实写或整日完成。

**版本及当窗归属。** 北京 2023-05-26，UTC `[2023-05-25T16:00Z, 2023-05-26T16:00Z)`。重读[回放 01:11:38Z](https://web.archive.org/web/20230526011138id_/https://arxiv.org/list/cs/new)和[回放 15:32:13Z](https://web.archive.org/web/20230526153213id_/http://arxiv.org/list/cs/new)的缓存实体 `arX05-26a.raw`、`arX05-26b.raw`，两份均标 `Fri, 26 May 23`，有序的 760 个 ID 一致，以下序号均在 New #1–414。不把投稿时刻当公开，也不据此断言其他来源覆盖。十四份原 PDF 均打开确版，#403/#409 用完整的 `.may27c-recover.pdf`；下表页码为 PDF 页。

## 作者需要更正

- **#106，ZS-SC §3.3/3.4：** 把「位置扰动与同义词排名」拆为两步。先按模板在句前/句后、连词以及 MLM 措辞生成候选；再在无标签句子内，分别替换成反极性标签词或同义词，按预测应翻转或保持打分。不能写成只给模板同义词排序。Table 2 数字可保留。
- **#306，ChatBridge §3.3：** 把「合成/人工检查的指令训练」改为「任务模板人工筛修；多模态对话由描述和手工种子辅助合成」。原件不支持逐条人工审查 MULTIS 合成对话；Table 1 两个 QA 对照不变。
- **#366，Prompt-Free Diffusion §3.3/4.2/4.4：** Fig. 8 的七个展示包括用于训练 SeeCoder 的自家 diffuser，对其余**六个**外部底模才是同一个 SeeCoder 免重训直接替换。位置感知版是另外一版模型，不写成所有试验都必经的第二阶段；训练时原 diffuser、VAE 和视觉 backbone 冻结，只更新 decoder 与 query transformer。
- **#390，ALIA 定位：** 生成领域描述、图像编辑和两段过滤实际在 **§3.1–3.3**，CUB 对照在 **§5.2/5.4、Table 1**。保留原数字及不同任务不共用量尺的边界。
- **#403，OPTIMUS §§IV–V/Fig. 4、§VII/Table II：** 把「运行策略只读视觉」改为「运行策略读多视角图像和机器人本体感知，不使用 TAMP 教师的特权仿真状态」。PickPlace-19/72 的 `85/61`、`75/50` 均为 OPTIMUS 对同表最强基线 BC-MLP 的仿真成功率，不是连续执行 19/72 步。

## 逐项证据

| 原榜 / exact v1 | 独立实读的机制、对照与边界 |
| --- | --- |
| #42 [Plasticity Injection](https://arxiv.org/pdf/2305.15555v1#page=4) | pp.4–7，Eq. 1/Figs. 2、4：旧头冻结，一对同初值的新头相减，只更新其一；共享 encoder 继续接收各分支梯度。初始输出相消且可训练参数量不变，不代表总参数、前向开销不变。Double DQN 每组 3 seeds，Fig. 4 是三个注入时点事后最优，不是预选时点或可塑性单因果。 |
| #106 [ZS-SC](https://arxiv.org/pdf/2305.15689v1#page=4) | pp.4–8，§3.3/3.4/Eqs. 1–3 分候选生成和无标签替换评分。Table 2，BERT-base 的 SST-2 星号模板 base/top-1 为 `63.22/72.18`，CR 匕首模板为 `74.90/73.36`；Fig. 5 是另一组 BERT-large top-k 曲线。只核普通情感任务；词典、未标注句和模板前向均未省。 |
| #136 [KD Interpretability](https://arxiv.org/pdf/2305.15734v1#page=5) | pp.5–6，Tables 1/2、Fig. 4：network dissection 概念探测器与共同判对样本的类内/全类熵是不同指标。固定 α=.1 的标签平滑教师、改变蒸馏温度，并非重训教师；该对照中学生准确率下行而概念代理上行，不是一般解释忠实性。 |
| #160 [CCT](https://arxiv.org/pdf/2305.15775v1#page=3) | pp.3–7，§§3.1–3.3 对每个输入动态绑定概念槽，再由 patch 到槽的交叉注意力聚合到 logits。Table 1 的 CIFAR100 CT/CCT 细类 `73.3±2.9/80.3±.4`、超类 `92.1±.2/92.6±.1`；Fig. 2 是单独 MNIST 奇偶任务的训练样本量扫描与解释损失，不是 CIFAR 解释或全局因果检验。 |
| #197 [SIG](https://arxiv.org/pdf/2305.15853v1#page=4) | §§2–3/Table 4，固定其他词、逐词插值。同一 SST2 BERT，IG 逐句 10×N 步 vs SIG 每词 10 步：comprehensiveness `.351/.373`，有符号 completeness 差 `.066/4.93`；表中相同的是按步数估算的时间复杂度，不是实测相同墙钟。遮蔽代理不代因果。 |
| #306 [ChatBridge](https://arxiv.org/pdf/2305.16103v1#page=5) | pp.5–8，§§3.3–4.2：先各模态接语言，再做 MULTIS 指令训练。Table 1 去掉/保留 MULTIS：OKVQA `41.4/45.2`、MSVD QA `23.5/45.3`，二者均 accuracy，不混 caption CIDEr；Table 2 是输入模态消融，Table 3 GPT-4 只评文本。仅读原件文本和汇总，未取得或播放媒体。 |
| #330 [Generative Particle Models](https://arxiv.org/pdf/2305.16150v1#page=7) | §§3–4、Table 3：Score GAN 在生成器分支跟踪当前生成分布 score，对照预训练的加噪数据 score；直接粒子分支叫 Discriminator Flow，用随时间的判别器，不要混成两路 score 估计。只核 MNIST，EDM/Discriminator Flow/GAN/Score GAN FID `3/4/3/15`。不是质量或计算量等价。 |
| #331 [Automated Planning](https://arxiv.org/pdf/2305.16151v1#page=8) | §§4.3–5.2，Table 5：普通符号任务的微调 CodeT5 hard、无映射，改名 V2/V3 的 satisficing `55.17%/.17%`，不是最优率；有映射先还原训练词表，是另一接口。长短外推每难度 10 题，两个方式都未达到作者 Epg 门槛。仅汇总，不能外推真实执行。 |
| #360 [ProlificDreamer](https://arxiv.org/pdf/2305.16213v1#page=6) | Fig. 2/Eqs. 7–9，固定图像先验减去随当前渲染学习的 score，3D 可用 LoRA。Fig. 3/附录 H 是另一个 2D 对照，实际用单独训练的小 U-Net；SDS 两档 CFG 7.5/100 与 VSD 7.5 不证明 3D 同算力优势。Table 1/§4 同时改渲染分辨率、蒸馏时段、初始化，mesh 第二段明确可选。 |
| #366 [Prompt-Free Diffusion](https://arxiv.org/pdf/2305.16223v1#page=5) | pp.5、8，视觉参考语义替换文本 encoder 的条件；结构 ControlNet 为可选另一路。Fig. 8 是一原训底模加六迁移底模的定性展示，不等同任意底模、相同评测预算或结构保真。 |
| #390 [ALIA](https://arxiv.org/pdf/2305.16289v1#page=8) | §§3.1–3.3 区分生成提示、编辑、CLIP 语义过滤和原数据训练分类器的置信过滤。Table 1 CUB balanced accuracy 手写/自产/自产加过滤 `71.02/71.25/72.70`；§5.2 增加真实数据在该分类对照仍更好。编辑样本不等于真实稀有分布。 |
| #403 [OPTIMUS](https://arxiv.org/pdf/2305.16309v1#page=5) | pp.5、7，Fig. 4 多图像与本体感知；Table II 的 PickPlace-19 和 -72 是单步、多物体集合基准，多步 PickPlaceTwo/Three/Four 另行。只核普通仿真和汇总，不外推到真机或安全保证。 |
| #409 [Shift-Equivariant ViTs](https://arxiv.org/pdf/2305.16316v1#page=7) | pp.7–9，ImageNet A-Swin-T/Swin-T 两个随机移位预测相同的比例是循环 `99.98/86.68`，普通 `93.24/92.41`；ImageNet 普通位移用中心裁切，不是 CIFAR 的零填充。Table 5 删除 A-token，CIFAR-10 accuracy `93.39→93.66` 而 C-Cons. `100→96.29`，两个量尺不互代，仍有限精度/tie-break。 |
| #414 [Uni-ControlNet](https://arxiv.org/pdf/2305.16322v1#page=7) | §3/Fig. 3、§4.2/4.3：默认分别微调两个 adapter、推理时合并不再联合微调。Table 2 是由 COCO2017 验证集逐图抽一 caption 的 5,000 图单条件 FID，Canny 本法/ControlNet `17.79/18.90`，seg `23.40/23.08`。Fig. 6 多局部条件或局部加全局仅定性，不保证冲突消除、等预算或无缝新增条件。 |

**处置：** 14 项保持「仅报告」，不改分数、不提 Books 新写入。作者可读回落实五处后在 §6 引用本分项；全日与 Books 实际验收由各自独立人完成。未改报告正文或共享文件。
