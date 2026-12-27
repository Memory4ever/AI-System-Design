# 2023-02-04 Daily：首批必要证据预读

这是作者在确认候选前的原件记录，不代表独立校准、最终评分、Books 写入或整日验收。实质修订均从当日报告的 [实际 Replace](DISCOVERY.md#具名确版差分更新) 恢复。

## 注意力、表示和生成消费者

- [FAVOR# v1 §3–5.3](https://arxiv.org/html/2302.00787v1#S5.SS3)：有限特征数近似 Gaussian/Softmax kernel，重新参数化正随机特征，解析选参数降低指定估计方差。论文 §5.3 按特征数比较 Performer 类 Conformer-Transducer：少特征时优势更明显、较多特征时与 FAVOR++ 接近。GLUE base Table 1 不是所有指标同向；STS-B 85.48 对 FAVOR++ 85.90、ELU 87.91。kernel 估计无偏不推出归一结果无偏；特征抽样、数据相关参数、算量及最终任务回归分开，不把理论方差倍率写成 TPU/GPU 吞吐。Ch14 的精确 Attention 与近似分界不同，这里是否保留早期误差控制例需另核窄段。
- [LQAE v1 §3.2、§5.2–5.4/Table 3](https://arxiv.org/html/2302.00902v1#S3.SS2)：冻结 RoBERTa 语言码本和去噪器，只训视觉 encoder/decoder；图像先在预训练词向量中量化，随机遮挡码，再由语言模型读出 logits 前的表示供图像 decoder 重建。方向相近码字不等独立可读词义；语言与图像预训练各有自己的数据，测试仍含少量图像—类别对。移除 L2 normalization 或随机初始化 RoBERTa 反退，加大 BERT loss 可改善线性分类却损 few-shot，和较小消费者的 Frozen 对比混有下游模型容量。因此可测量动态的生成消费者和细粒度重建，不能签自然语言翻译或全任务跨模态迁移。Ch23 已用 SPAE 讲冻结语言码本及缺监督反侧；这里的掩码重建与预训练语言去噪是不使用配对语义目标的不同分支，若考虑整合须在同 owner 内先核实际增量和写前。
- [HAHT v1 §§3.1–3.4、5.4/Table 5](https://arxiv.org/html/2302.00907v1#S3.SS3)：先分会话编码并让当前上下文更新历史向量，再用每个生成位置的动态开关混合通用词表与历史词表质量；历史分布来自上下文更新后的池化记忆，同一词两边不是不同事实。MSC 消融中去掉整个历史 encoder 降幅最大，flatten/取消开关也下降，但 BLEU/ROUGE 和小型人工对话评价不证跨会话长期真实性、删除、权限。历史长度、选入内容和复制行为需分别核。
- [Multimodal-CoT v1 §§3.2、4、5/Table 4–5](https://arxiv.org/html/2302.00923v1#S4)：仍给两个阶段图像特征；第一阶段生成解释，第二阶段在原文字输入上附生成解释后预测答案。作者的 ScienceQA 独立阶段对照有益，控制重点在同任务以文本 caption 或隐藏视觉特征而非模型参数越大越好。须为生成解释与答案分别计费；分开输出不证明解释忠实、未见题泛化或正确选项源于理由。未借后版新错误表。已有 Ch8 的可靠性/解释边界，不用此版的排行榜改一般结论。
- [Speculative Sampling v1 §§4–6、Table 1/Fig. 1](https://arxiv.org/html/2302.01318v1#S6)：在当前已成立前缀上，若本稿用 (p) 写 draft、(q) 写 target，则接受 (min(1,q/p))，拒绝补归一的 ((q-p)_+)，整块全收可多得到一 token；符号与 Ch48 的分配相反而算法相同。随机种子以及验证/串行浮点路径改变时，不承诺逐条相等。70B Chinchilla / 同 tokenizer 的 4B draft / 16 TPU v4、batch 1、K=4，XSum 1-shot、max128、nucleus 0.8：14.1→7.52 ms/token；HumanEval 100-shot、max512、nucleus 0.95、T=0.8：14.1→5.73。只报作者这个配置的均值，precision 与服务并发/SLO 未披露；Fig. 1 的 XSum 最优 K=3，不随草稿长度无界增益，尾时延也需测。Ch48 [已载前缀存活与每轮费用](../../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本)和更早算法原件，本稿是同原理的独立早期系统证据，不重复写算法。

## 扩散、因果和恢复

- [Dreamix v1 §§4、6/Table 1–2](https://arxiv.org/html/2302.01329v1#S4)：粗结构仍可来自降采样/加噪源视频，目标文本控制高频和内容；若要保持身份和细纹理，额外把同一原视频按顺序 clip 以及不保时序的单帧作为同一轮微调的两个联合监督目标。29 段 5 秒 YouTube-8M、127 文本，人评分别问视觉质量、保真、文本匹配；同一配方不是全输入最优，改风格时不微调有时更好、改变运动时整视频微调可限制可编辑性。每视频适配及生成均付费，未评现实状态或生产吞吐。现有 Ch24 恢复/编辑的保真边界可用，保留实证为受测分支。
- [DCM v1 §§3.1、4–6](https://arxiv.org/html/2302.00860v1#S3.SS1)：给定无潜在混杂的 DAG，顺序采样；观察预测、把指定变量设值的干预、在已观察个体上编码出噪声再重用的反事实是三套执行条件。DDIM 编解码有足够近似时可把该 latent 作为外生噪声代理，单节点误差界不能由出样的近似分布反推出真实结构图或个体噪声。合成图、已知图实验与受限反事实指标不构成现实闭环可验证保证。
- [RePaint+ v1 §3.1–3.2](https://arxiv.org/html/2302.01217v1#S3.SS2)：理论实例是低维线性生成，生成矩阵列正交，观测 mask 还须满足可识别性条件；RePaint 直接组合已有像素噪声与反向漂移的误配在两状态都能导致偏差。重置漂移和 dispersion 中的对齐系数后证明在给定模型及最优训练条件下收敛；自然图片的非线性表示、真实遮蔽、有限模型和质量不由线性证明获得。本窗小模型假设和原反例比“无需重新训练”更重要。
- [Score-based Bounds v2 §§2.1–2.3](https://arxiv.org/html/2211.01916v2#S2)：对 [v1](https://arxiv.org/html/2211.01916v1) 不重报已有三类场景。v1 Cor. 3 已有组合界；v2 明确缩放后平滑代理和修正误差口径，只有纯 Wasserstein 截断 Cor. 4 是新保证。误差、初始化和离散化分账；早停收敛到 Gaussian-smoothed (p_delta)，不是直接对任意原目标的 KL，纯 Wasserstein 再要求截断及数据尾部。Table 1 的实际界与摘要简记并非对所有配置可交换的复杂度，且误差量尺/平方口径不同。不把 NFE 与 kernel/服务时延或训练质量混为结论。

## 训练、评价预算与具名修订

- [Policy Expansion v1 §§4、6.3/Fig. 5、§7](https://arxiv.org/html/2302.00935v1#S4)：离线分支冻结并保留作为 sampler 候选，新增可训练分支由给定 value/温度规则适应，按 D4RL 上 IQL、SAC 分开的对照；不把冻结参数理解为线上固定 action 分布。若原策略质量差或选错分支，仍需探索与回归，切片 normalized return 不证更稳定的 LLM 对齐或现实安全。
- [Saliency Prompt v1 §§3–4/Table 4–5](https://arxiv.org/html/2302.01171v1#S4)：伪显著性区域到静态 query/kernel 的匹配，给分割 decoder 不同的定位监督，而非自然语言 prompt；消融分别拿掉伪掩码、匹配和 kernel 学习。ResNet-50/DenseCL、8 A100、少标签 COCO 路线与普通 instance segmentation；伪 mask 会漏物、受生成器阈值和数据域偏差影响，不能论通用无标签监督，新伪标签及训练也计费。
- [Single Model + Lipschitz Value v1 §§3.2–5/Fig. 2–3](https://arxiv.org/html/2302.01244v1#S4)：值函数变缓和可界住转移误差在期望 Bellman 更新的影响；单一 deterministic dynamics 加值网络谱正则或局部输入扰动作独立对照。Inverted-Pendulum 数值切片 5 种子，MBPO 五个 MuJoCo 任务的均值/CI 为 8 seeds，不把每任务最优、对照改成相同模型数或一般 world model 保证。部署是否值得保 ensemble 还要看不确定性感知和短期 rollout。
- [ReLOAD v1 §§2.2、3–4](https://arxiv.org/html/2302.01275v1#S4)：目标与约束的双主更新可来回震荡，均值可能达标而最后可发布 policy 不达标；在 CMDP 的占用度形式下用 optimistic update 证明相应条件的 last-iterate 收敛。普通低维/连续 benchmark 的拟合效果与精确值估计理论条件分开，toy case 的 OGD 接近也是反证，不从平滑训练曲线签发上线上岗或所有 PPO 可收敛。
- [Model-free Robust MDP v1 §§3–6](https://arxiv.org/html/2302.01248v1#S3)：在规定的鲁棒分布距离与样本访问下，用带惩罚的可进行随机逼近对偶避免完整 `S²A` 转移表和强最优 oracle。变成较小状态—动作表示不等采样数据较少；§5 Alg. 1 / Thm. 5.1 的 `SA` 级内存依赖按状态与动作访问名义生成模型，普通行为日志覆盖不能替代该接口。样本费用、内层逼近和数值收敛成本单列。
- [DPO v2（不是偏好优化的 DPO）](https://arxiv.org/html/2302.00533v2)比较 [v1](https://arxiv.org/html/2302.00533v1)：表行 142 个均不变，但 v2 不再列 PPO 使用 MuJoCo v2、其他对照为 v3 的例外理由。还是同一任务比较证据的局限，不能由删除说明推断环境对齐或实验重做，之后 v3 撤回不影响 v2 当时的版本身份。只为证据裁决留报告，不新增 RL 主机制。

待复核：候选分数和精确 owner 判断依准入回复收口；#443 的窗口版本收益条件不从 v3/v4 重建。
