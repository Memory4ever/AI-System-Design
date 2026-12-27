# 2026-12-26 Daily 来源记录

范围：北京时间 2026-12-25；未扫描每周组，不使用 arXiv Catchup，不启用暂停来源。

## arxiv 公告边界

[官方节日通知](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)的停发针对美东 12-25；美东 12-24 20:00 EST 对应北京时间 12-25 09:00。实际原件标题 `Showing new listings for Friday, 25 December 2026`；不按提交日期归档。末条是停止位置，0 表示原页不含相应版块。

| 分类 | New / Cross / Replacement | 原件末条 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/new?show=2000) | 79 / 51 / 78 | 2612.39741 |
| [cs.LG](https://arxiv.org/list/cs.LG/new?show=2000) | 97 / 80 / 188 | 2612.39364 |
| [cs.DC](https://arxiv.org/list/cs.DC/new?show=2000) | 20 / 7 / 11 | 2612.35695 |
| [cs.AI](https://arxiv.org/list/cs.AI/new?show=2000) | 119 / 121 / 161 | 2612.39741 |
| [cs.CV](https://arxiv.org/list/cs.CV/new?show=2000) | 112 / 41 / 148 | 2612.39173 |
| [cs.RO](https://arxiv.org/list/cs.RO/new?show=2000) | 72 / 17 / 45 | 2612.20403 |
| [cs.AR](https://arxiv.org/list/cs.AR/new?show=2000) | 9 / 5 / 4 | 2612.13720 |
| [cs.PL](https://arxiv.org/list/cs.PL/new?show=2000) | 6 / 5 / 4 | 2612.38245 |
| [cs.OS](https://arxiv.org/list/cs.OS/new?show=2000) | 2 / 1 / 0 | 2612.40458 |
| [cs.PF](https://arxiv.org/list/cs.PF/new?show=2000) | 0 / 6 / 2 | 2612.38436 |
| [cs.IR](https://arxiv.org/list/cs.IR/new?show=2000) | 10 / 5 / 18 | 2612.09438 |
| [cs.MA](https://arxiv.org/list/cs.MA/new?show=2000) | 6 / 10 / 13 | 2612.31168 |

New/Cross 有 623 个基础 ID，Replacement 有 469 个；宽列表不是“当天新论文”或逐篇应审分母。主题切片按模型/训练（attention、蒸馏、optimizer、并行）、推理（KV/prefill、speculation、kernel/serving）、多模态/世界模型（flow/diffusion、streaming、rollout、VLA）、平台与 Agent（评估/授权/记忆/监控）。辅助相关标题浏览检回非标准词的 Everett、Rill；相同 ID 只计一次。对入选项以 exact-version 题摘和正文定点审阅，纠错信号逐项核。

## 代表排除与日期纠错

- [2612.41272](https://arxiv.org/abs/2612.41272v1) 是本地交通预测任务；[2612.41344](https://arxiv.org/abs/2612.41344v1) 是照护专门量表；[2612.41421](https://arxiv.org/abs/2612.41421v1) 在金融过程下优化计算分配，不能移作通用 action-conditioned 动力学。
- [PlateauTree 作者 RFC](https://github.com/vllm-project/vllm-ascend/issues/23931) 11 月已披露主要设计和对照，未证本窗新增机制或真实合并。[Looped KV 作者固定版本](https://raw.githubusercontent.com/ElementQi/looped-kv/1af77b1f43af3fe61ff6d025b9fd7fdc9c9fc586/README.md) 12-24 14:51:55Z 的公开 push 已给核心读/写反转、writer-class key 和跨深度 read-only 结论。
- [PeerEval](https://arxiv.org/html/2612.39779v1) 复用已有 PRD 评分，新工具有双序互评和人类偏好对照，但配对改善不保证模型排行优于最佳单评者，新证据不足以改现有评价决策。
- [HyLin 早稿](https://openreview.net/forum?id=OAX2QPoTJg) 有具体旧版本线索，必要原件受阻。[TorchSpec 早期作者说明](https://lightseek.org/blog/torchspec-speculative-decoding-training-at-scale.html) 已公开解耦和流式传输；不将本窗论文的已有机制当新增首发。
- [MiniCPM-o](https://github.com/OpenBMB/MiniCPM-o) 官方 README 的 API 事件是 12-23。Ling 作者[社交官宣](https://x.com/AntLingAGI/status/2136548667024883920)显示 12-25 19:44Z，已是北京时间次日；独立 vLLM 合并落本窗。
- 现有候选证据与对应精确窗口保留在[日报](../../26/README.md)。高风险论文只记录防御和测试证据，不纳入可复用攻击/自动漏洞利用流程或密码破解。

- 本窗已核官方撤回：[ProxyKV v2](https://arxiv.org/abs/2605.16360v2)、[ACPO v4](https://arxiv.org/abs/2607.03126v4)、[Dual-Gated v3](https://arxiv.org/abs/2603.23722v3)、[DVLA-RL++ v2](https://arxiv.org/abs/2610.12095v2)。均不计候选或正面证据。ProxyKV 已在旧日报及 Ch45 清除采用；官方理由涉及的实验术语与 ProxyKV 题目不一致，不据此推断技术根因。其他三项未发现 Books 采用。
