# 2023-04-14 独立复核

复核者：主协调（非 04-14 报告作者）；结论：通过。复用 [第一轮非作者复核](ADMISSION_INDEPENDENT.md)的原榜计数、主题范围、完整题摘、分层排除与具名 release 原件，本轮核正文改正及新增具名证据。

- 原榜 252/31/197，归属 04-13 北京自然日，不按递交时间。Google 单条 UniPi 与旧同族论文分开，Sedna 用作者首版明确刊载信息和早期具名版本排除重复。Meta 取得的同期回放只有首屏后来日期卡片；Seed 年档仅代表可见当前分组；Google、Meta、智谱等未恢复的同期目录，以及暂停混元均在 §2/§5 隔离，不能证明零发布或无遗漏。
- 拟入选首版的确版证据与边界：TVM 的 A100 在按 target 切分对照为 0.8476/0.844，负载不是调优总时长；稀疏 RDU 原表的 KBK/DF/理想值和跨硬件整训区分；L3MVN 固定 Exp 的 0.518→0.542 与换 Near 的行分开。其余确版回读了 novel-intent 分组 R@10、位置–尺度噪声 Table 1、boosted prompt Table 1、ImageReward 人偏好样本和 baseline、C-LoRA Eq. 2–3 与两向指标、RECLIP 低分辨率阶段费用/下游反例、Unicom 紧凑读出和 VehicleID 反例、双条件文字编辑的 OCR 与人票、同模型多语 POS 提示切换。没有将局部测量推为跨预算、公平、忠实度或生产验收。
- 两项重要修订确版对照：DecomP v1 早有 handler，v2 图 16 的 14–17 点属于增加答案提取任务的读出改动，图 17 另含模型与上下文变化；SIGE v2 原有局部块、v3 才明确 attention 路径及 Stable Diffusion，8.2× 为最大的 MAC 降幅、非吞吐实测或换 prompt 的保证。
- 工程交付：DeepSpeed tag 发布时间与前期公开 PR 分开；确版开关和 Ch36 阶段布局/转换成本一致。直接读[三份公开推送原件](chatglm-public-push-three-events.jsonl.gz)中 `public=true`、`refs/heads/main`、`created_at` 和成员，验证主补丁 `5fb705c` 确于北京 13:56:13 公推，随后两个对象也在同窗。直接核父 diff，`pre_seq_len` 决定 `save_prefixencoder` 开关，整模支路将传入状态交 `save_pretrained`，不宣称跑过 round-trip 或已保存完整 optimizer/RNG。Ch35 的权重/训练恢复边界已有；直接查 Ch49 逻辑稀疏、数据流与物化段，只认执行边界覆盖，不认训练质量覆盖。
- 无 Books 写入。全部 16 个家族有实际证据、裁决和保留适用边界；只验收本日合同定义的合格范围，不声称读完该日全部原始条目、所有附件或未恢复目录。
