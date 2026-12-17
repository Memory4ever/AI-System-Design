# 2023-12-17 非作者终查差额

复核者：相邻日期作者（12-11～12-15，非本日报作者）。检查 2026-12-09 22:38～22:42 +08:00。**当前不签 §6**：已恢复一项在作者返修后仍缺的具名技术原报告，不属于外部终态保留项。独立复核只增加本回执，不改作者稿件。

## 首批不变项和返修复核

- 继续采用 [首批独立校准](CALIBRATION.md) 已核的两份日榜、北京时间精确登记范围、Seed/ERNIE 与智谱 VQA 代表排除。本轮独立重开的是新差额，不重做不变项。
- 对 [SSL](https://sslneurips23.github.io/pages/schedule.html)、[Robot Learning](https://www.robot-learning.ml/2023/#schedule)、[FL@FM](https://federated-learning.org/fl@fm-neurips-2023/#workshop-program) 三份主办方程序复算 CST/UTC−6：本窗在当地是 [12-15 10:00, 12-16 10:00)。SSL 的 Diane Larlus 只含到 10:00 的前半段，Robot 的第一海报时段严格出窗，Profit/SLoRA 当日 14:20 也不纳。FL 首轮 oral 的 FedTPG、HePCo、FOCUS 与作者已列的早稿一致；同场隐私方向只保留防御需求，不采用操作性内容。[FMDM](https://sites.google.com/view/fmdm-neurips23/schedule)周五 10:00 起，MLAgentBench 是已比对的 10 月旧主机制；[ML for Systems](https://mlforsystems.org/neurips2023/schedule.html)周六只含开场和 09:05 的报告，ZeRO++ 11:20 在窗外，且既有六月正文。不存在把早期稿、展示时钟和 12-18 的后半日混成同一事件的问题。
- [GitHub ChatGLM3](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-12-15T16%3A00%3A00Z&until=2023-12-16T15%3A59%3A59Z)及 [CogVLM](https://github.com/zai-org/CogVLM/commits/main/?since=2023-12-15T16%3A00%3A00Z&until=2023-12-16T15%3A59%3A59Z)的普通公开历史页均不需认证实际 200。ChatGLM3 无条、无续页；CogVLM 返回 26 条且无续页，必须按每条 `committedDate` 再裁北京时间目标日，实为 6 条；与作者精确 API 裁剪一致。抽核 [c8913e6](https://github.com/zai-org/CogVLM/commit/c8913e6ca3d1efd0d7275400e8ed19c5a7b81029.patch)只列 VQA 对应 `chat_old`， [e4bd332](https://github.com/zai-org/CogVLM/commit/e4bd332077adf380fac31a8d2869a2aa67524aa4.patch)只修展示链接与文案，[93a8e4c](https://github.com/zai-org/CogVLM/commit/93a8e4c4b84dad138832dc9a5815a6f2b6bbc969.patch)仅 issue 模板，另外两条是该模板的合入链，不把它们拆成新机制。

## 新增：单卡训练比赛的两套时钟

[NeurIPS 官方节目](https://neurips.cc/virtual/2023/competition/66594)指定显示时区 America/Los_Angeles。结合[竞赛一方日期](https://llm-efficiency-challenge.github.io/dates.html)和[合作者现场排期](https://www.microsoft.com/en-us/research/event/neurips-2023/sessions/)，A100 技术讲解 12-15 12:15 PST = BJT 12-16 04:15，4090 技术讲解 13:15 PST = 05:15。榜、提交与当日现场的技术披露是不同事件。

| 材料 | 终查判断 |
| --- | --- |
| Percent-BFD A100 | 议程的 Ao Liu 讲解链接是事件 83962；主办站[同 ID 原幻灯](https://neurips.cc/media/neurips-2023/Slides/83962.pdf)首屏实名列该团队及其源码仓。题为 Model Selection 的两页不是旧仓 README 的训练命令：在同一单卡、LoRA、batch 2/梯度累积 4 的设定下对四个预训练基座分别给评测指标和每样本耗时；Qwen-14B 的选择同时受质量与耗时限制，不能归因为单纯模型规模。Datasets Selection 的同 Qwen-14B 核心案例显示 V2 混合需约 30h、超过 24h 硬上限，且作者未观察到对应数学/摘要明显收益。多处语料成分同时变化，样本耗时也未按 token 配平，不主张单一语料作用、跨卡外推或统计不显著。与 [v9 权重历史](https://huggingface.co/Percent-BFD/nips_qwen14b_lora_v9/commits/main)的 10 月记录分开；窄收会场新增的设计比较，建议 2+1+2=5、`TRAIN-SFT`，仅报告有限工程工作点。无需 Books 写入。这是正面证据可审，不应继续隔离为“需要获得原报告”。 |
| Upaya 4090 | [NeurIPS 同场单项](https://neurips.cc/virtual/2023/83966)与[作者讲解录制](https://slideslive.com/39014970/unveiling-success-4090-track-winning-teams-strategies)确认题名和日期。[精确 12-07 旧模型卡](https://huggingface.co/upaya07/Birbal-7B-V1/blob/6623e1ec77f20f7c152e86e99b49e501d0133b13/README.md)已承载胜出、Mistral-7B、4-bit QLoRA 与数据配方概要；[官方权重提交史](https://huggingface.co/api/models/upaya07/Birbal-7B-V1/commits/main)也区分 11 月工件与 2024 年新增评估条目。旧对象的提交时钟不是当时公开证明，但眼下未证比赛日另有可独立归因的新机制；限制不倒填后来的 16h 论文数字。若恢复同场题材的实质比较，定点重开，不用另一轨胜因解释它。 |

## 返修复核：A100 入稿与 4090 官方回放

- A100 已入稿。复读同一原件第 3–6、8 页：Qwen-14B 为四个基座里第二快，不是最快；V2 改动同时涉及不止一组数据，约 30h 是作者的预算估计；最终的 rank 8/bf16 不能倒灌给所有比较。现稿已保留这些边界。对照 ROADMAP 的 `TRAIN-SFT` 与 Ch29 数据质量及能力/行为评估，有限竞赛工作点不产生章节修改。V3 检出了 §3 与 §4 候选链接标题不同，统一后重跑。
- 4090 的 [83966 官方页](https://neurips.cc/virtual/2023/83966)直接嵌入 SlidesLive 39014970；浏览器实播并看到同题现场幻灯，原件播放器实际声明 [英文字幕](https://sl-subtitles.b-cdn.net/132685/subtitles.vtt)，实取 HTTP 200 / text/vtt / 19,066 B。匹配 03:26–04:18 先评 Mistral 再加采低表现任务，06:53–07:13 单 RTX 4090 与 4-bit QLoRA，07:22–07:49 验证损失和约 16h 取最佳 checkpoint。这是当窗演讲的直接证据，不用 2024 报告倒填；字幕词形有自动转录错字，不从错字推新超参。可读取的会议回放不再记外部受阻。
- 补读 [12-06 精确旧仓 README](https://raw.githubusercontent.com/Upaya07/NeurIPS-llm-efficiency-challenge/f37e2c42bedeec164e734975a75b33272b6c1dd3/README.md)的 Natural Instructions 与 Model Training，已明确给出 few-shot task accuracy/ROUGE 反向采样、按 eval loss 保留最佳 checkpoint，并链接[已实取的训练/验证曲线](https://github.com/Upaya07/NeurIPS-llm-efficiency-challenge/assets/5215386/1af496f4-43d5-4f70-b666-162a8687d45d)。图横轴是 global step，验证曲线在约 2k 附近最低、随后持平略高，不画 16h 墙钟；不能从图或演讲声称后续每个点都单调变差。会场相比已知旧对象确切增加的是约 16h 选择点的墙钟对齐，区分选中 checkpoint 和 24h 赛制预算；没有选择策略新机制、额外配平对照或独立重复。建议当作本窗证据补充/代表排除（只剩局部数字差额，未达标准审阅门槛；不把完整方法重新入选，也不写 Books）。精确旧对象的提交钟仍不单独证明当时的公众可见性。

**最终复核结果**：作者已统一 §3/§4 标题，最新稿以原回放及字幕处理 4090 墙钟增量并给出可证的代表排除，删除该项正文待办。A100 仅报告、其余外部档案不授覆盖断言，V3 通过。日级签收见 [日报 §6](../../17/README.md#6-复核)；这里保留此前的审核停点和发现，不另维护完成收据。
