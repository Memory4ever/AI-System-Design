# 2023-05-19 整日报独立复核

复核者：主协调（非本日报作者，未写 DoReMi 正文）
结论：通过，正文须同步下述范围修正与最终状态。

- 路径、标题和 05-18 北京自然日相符；重新取得[合并官方原榜](https://web.archive.org/web/20230518021349id_/https://arxiv.org/list/cs/new) 1,159,592 字节，三栏 341/55/190、末项 586。同窗 Google Atom、Meta GMT 原字段的窗外边界与作者记录一致；OpenAI iOS 作者正文只宣布同步、已公开语音能力和客户端交付，不说明服务/训练机制增量。Meta、Google 等未恢复同期目录不写为零，机构建仓证据不代正式首发；Hunyuan 保持暂停。
- 逐项核当天 13 家族。SpecInfer v1 §4/Fig. 3 是树祖先、目标 token 与接受 KV 提交；§6.2–6.3 四片 T4 FP32 目标设备、额外 SSM GPU、五类至多 1,000 prompts 的同输出比较支持局部结果，不能签任意采样或全面 TCO。DoReMi 复核了均匀代理与最后固定域分布、8B 主训练步数及估算预算，书稿[实际 POST](DOREMI_POST_INDEPENDENT.md)有效。ICL 的 RANDOM/ABSTRACT 对照只用于测量，不是前窗 Symbol Tuning 训练；Jacobi/混合策略是翻译 greedy、变化的目标迭代步和墙钟非同单位。
- Reprompting 原 v1 §3 有清楚的 Penguins 例外：只有 3 道非 BBH 题，另取 17 道 BBH 题进训练，正文应保留例外，不能说所有题型都从 BBH 之外抽 20；20,000/10 是两种方法的不同迭代上限。COOK 的 MMLU/Wikipedia 异构对照不签来源事实；POPE §5.2 是 500 图像×六问，不混 CHAIR 2,000 样本；MemoryBank 的简化衰减不由整体对话指标单独识别。位置研究的 LXMERT probe 可读与关系扰动下行为分别看；议价仿真没有真实成交保证。
- RPTQ 读 v3/v4 实体，v4 Table 3 的 OPT-175B batch 1/2048 和 64/8192 数值均核过，与附录的权重/KV/动态项分账；不当 low-bit latency。Selfmem 的 v2 Table 4 XGLM 1.7B/7.5B 的译向和低增益对照属新增，生成/选择器成本仍在。合成数据效用 v1 定理 1/3/4 的比较条件与 Fig. 8 的真实 10,000 图留出各自成立，不能用受限模型族结论给开放 LLM 排序签字。
- 对本窗具名排除，实读 M3KE v1 的 71 任务覆盖、NAT v4/v5 及 SatLM v1/v2 的相关机制与对照，不把数据横扩或条目改版等同独立机制、协议或结果边界更新。独立没有重审 586 份完整论文；无原件的日档按 §5 仅依具名新原件重开，不用于正面证据或无遗漏说明。
