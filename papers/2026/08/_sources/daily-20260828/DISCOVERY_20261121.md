# 2026-08-28 Daily：增量补查初始发现

只补 2026-08-27 北京时间自然日。原 08-27 09:00 至 08-28 09:00 滚动窗口、39 原候选及 evidence 完整保留。本稿记录真实入口与当前线索，不是候选清单或终审。

## 机构日期与制品

- [DeepMind 官方 RSS](https://deepmind.google/blog/rss.xml) 100 项，用原 `pubDate` 边界查两条本窗材料。08-27 20:59:16 +08:00 的[双盲评测试点](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/)是原 08-27～29 表未见的设计事件；用机密执行环境使外部评测不拿权重、模型方不读原始试题，核可信执行的认证、参与方、允许输出及未披露攻击面；不把供应商发布当成已完成的效果/隐私证明。08-27 01:01:00 +08:00 的 [Gemini 3.5 Transcribe](https://deepmind.google/blog/intelligent-transcription-with-gemini-3-5-transcribe/)页面日期较早，RSS 日期带时区；可查实时双向与离线词级时间戳/说话人接口是否构成新合约，若只报产品效果不入，不搬未绑定场景/硬件/音频与 SLO 的数据。`Omni 1.1 Flash` RSS 08-28 00:11:32 +08:00，另一天；不纳。Google Research 同日 [Earth AI](https://research.google/blog/planetary-prediction-engine-automating-global-models-via-earth-ai/)是优先暂缓的领域建模，日期信号不当零命中，除非直接材料有另一个独立的基础设施贡献。
- [Kimi Code v0.39.0 官方日志](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)页日期 08-27；[作者 npm 注册表](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)的 `0.39.0=2026-08-27T11:36:25.525Z` 与 `0.39.1=2026-08-28T10:01:03.520Z` 支持分两日。普通 GitHub release tag 404，继续用发布包/官方仓库内对应文件。优先找 fork 的历史状态副本如何跟权限、会话/超时的执行所有权边界区别，限已披露行为，不把产品新功能或 remote-control 开关当机制，也不把 0.39.1 修复倒填。已有相同机制更早公开时只去重。
- [OpenAI RSS](https://openai.com/news/rss.xml) 1,421 项中仅 [教学使用与思辨训练](https://openai.com/index/what-students-gain-from-chatgpt-critical-thinking-training/) 17:00 与[区域业务公告](https://openai.com/index/expanding-our-presence-in-brazil/) 11:00（+08:00），分别是领域用法与业务，不用作模型架构证据。[Qwen Code npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code)无本窗版本；不替代 Qwen 模型 Research。

## 官方 arXiv 日页

[Catchup 08-27](https://arxiv.org/catchup?subject=cs.LG&date=2026-08-27)固定日、置换类别列到此页末；显示数等于原段总数。Cross 和 Replacement 不计初发，同一编号可跨类别，不能把下表当新论文分母。

| 类别 | New / Cross / Replacement | 类别 | New / Cross / Replacement |
| --- | --- | --- | --- |
| cs.CL | 69 / 39 / 74 | cs.LG | 105 / 85 / 121 |
| cs.AI | 55 / 154 / 142 | cs.CV | 90 / 18 / 66 |
| cs.DC | 9 / 7 / 7 | cs.RO | 43 / 8 / 26 |
| cs.AR | 7 / 3 / 8 | cs.PL | 1 / 2 / 3 |
| cs.OS | — / 2 / — | cs.PF | — / 1 / 2 |
| cs.IR | 16 / 10 / 14 | cs.MA | 5 / 8 / 4 |

`KV cache / speculative decoding / prefill / inference / on-policy distillation / agent memory / harness / world model / VLA` 等只作题目定位；先去除 08-27、08-28 冻结表已有同号，再看窄题摘。New 线索：`2608.24945` 对齐量化分配与敏感性，`25017` 训练 rollout 中重构损失位置，`25311` diffusion 生成一致性验收，`25643` sampled-token reverse KL 信用说明，`25936` 复核三个不同 OPSD 调整是否有实证别于综述，`26019` teacher/student feedback loop，`25329` 共享与个人记忆权力，`25518` 可审计轨迹制备，`25308/25356` 视觉路径与长视频的读出约束，`24959/25572/25659/25864` VLA 或世界模型的具体设计权衡。`25927` 如只是游戏 Agent 的类比不入选。Replacement 的 `2608.16287/2608.09263/2608.14940/2608.24650` 仅在具名实质改动时审受影响命题；`2608.23720` 是前日报 New 线索，此处只作时间和修订去重。明确领域应用、一般 MoE 换框架等不扩审；安全材料不读写可操作攻击方法。
