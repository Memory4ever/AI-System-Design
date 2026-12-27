# 2023-02-23 Daily：实际证据与 Books 独立终审

复核者：本对话协调者，非当日报告及原书稿作者。检查实际 §2–5、[准入](ADMISSION_COORDINATOR.md)、[证据记录](EVIDENCE.md)与[来源停点](DISCOVERY.md)。复用九个 v1 的联合时间界，708 个 DOI 是受控主题定位母集，旧榜与登记不证明 Wed 22 Feb Cross/Replace；报告不以这些缺口推零或全覆盖。

- [Deep Transformers §4 表2](https://arxiv.org/html/2302.10322v1#S4.T2)核 E-SPA 仍有 normalised skip 的 C4 配置；WT103 机械删除和协调初始化不同，基线上收敛更快不换算成任意 wall clock；Ch17 已有信号传播和训练稳定的取舍。[MaskedKD Table 1](https://arxiv.org/html/2302.10494v1#S3.T1)核 196/98 patch 的 DeiT-S→Ti，同时保同表较强 teacher 的 49 patch 反例，不把 teacher 单测吞吐当两路训练端到端。
- [Dual Pseudo Training 表2](https://arxiv.org/html/2302.10586v1#S5.T2)两人标／类与 1% 的收益不是同一个实验人口；两个生成—分类阶段的额外费用和伪标传播保留。[DPM calibration §4/表1](https://arxiv.org/html/2302.10688v1#S5.T1)实点 CIFAR-10 的标称 10/20 与实际 9/18 NFE、两个相反的 FID 变化；理论只在固定 score 与文中过程下收紧一个上界，没有推出真实 KL 或普遍画质。
- [Hyena §3.1/Eq.4、§4.4 Fig.4.3](https://arxiv.org/html/2302.10866v1#S3.SS1)证由输入投影构成逐位置门与共享长卷积的交替，不物化完整权重矩阵；355M/15B-token 训练配置与 batch 64 的受控算子实验不能混。在 [Ch22](../../../../../books/part-02-model/22-long-context.md#ssm把累加器推广为有动态的状态)实读固定核的卷积／递推等价、RTF 整段 FFT 和 Laughing Hyena 阶数近似；另一节已把输入相关卷积的整段并行同非固定 Decode 状态区分。原 Hyena 的具体分解与历史对照有价值，但不改变该设计选择，不需要为论文名增写定稿。**仅报告，不采用写稿提议**；无待写或待写后。
- [kNN-Adapter 表3](https://arxiv.org/html/2302.10879v1#S3.T3)是同基础模型可模拟候选下的 BookCorpus PPL，Top-5 20.70→17.39 仍弱于 full 10.35；保可访问向量、索引和概率质量，非任意黑盒接口。[Optical §3.2](https://arxiv.org/html/2302.10360v1#S3.SS2)确证只实际测来自模型的部分点积再建模整网，模拟预算不当成品吞吐/供能。
- [LMD 表1](https://arxiv.org/html/2302.10326v1#S4.T1)核普通偏移 12 组均值及 CIFAR 方向的反侧，只凭 AUROC 不能设放行阈值。[DiagFusion Tables IV/V](https://arxiv.org/html/2302.10512v1#S5.T5)核 D2 GloVe 的 A@1 提升且类型 F1 反退、不同诊断器时间不可作普遍收益；只证给定故障候选排序与归类，Ch69 已分遥测相关与根因确认。

复用显著排除与抽样记录，另核 Analyzing Multimodal Objectives 同版日期仍跨日、原 OpenReview 不足，不作本窗采用；FAIR 首页的产品/旧标签与同期未恢复的分页不等正面覆盖，机构限额与暂停无规避。§5 只保各缺口的定点重开条件，不作为书稿或候选正证。使用外部记录仅定点，未重排既有候选。

结论：通过。九项实证、实际 Books 处置、来源日期约束和分层边界已核；作者依明确的 Hyena 仅报告决定关闭提议后可登记日级通过。
