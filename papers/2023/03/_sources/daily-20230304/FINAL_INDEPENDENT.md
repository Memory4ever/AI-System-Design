# 2023-03-04 Daily：日级独立终审

复核者：本对话协调者（不是当日报告或 Ch24 新段作者）。复用未改动的[首批 21 项实物证据与分层排除复核](EVIDENCE_FIRST_21_INDEPENDENT.md)，结合[双路补检准入](ADMISSION_SUPPLEMENT.md)，逐项实核增量 §3/4 和最终 §1/2/5。路径/H1 为 03-04、北京时间 03-03 来源窗；原榜三段是 Fri, 3 Mar，DataCite 仅作定点补检。Google DDP 是本窗另有时间戳的部署披露，不把已公开 2021 算法算首发，安全含义不超原作者条件。

- [ParaFormer v1](https://arxiv.org/html/2303.00941v1#Sx4.SSx4) Table 5 复算 108.72/99.05 GFLOPs、89.98/90.02 F1。就同构型复用的是预归一评分，不是转置两份 softmax；Table 7 的 2048 descriptor 整体比较未隔离该开关。受测同两图匹配，不修改通用 Attention。
- [Google USM v1](https://arxiv.org/html/2303.01037v1#S5.T7) Table 7 同 0.6B/24 层的 128 帧与 8 秒注意力工作点真实，en-US 16.2→12.5、uk-UA 15.5→15.3 WER；Table 8 是不同加速器/离线 batch 口径，日报未迁其速度结论。BEST-RQ、MOST、下游 adapter 和 decoder 的 18 语种切片分开，后发博客不进入本窗。
- Ch24 仅 [Weighted ELBO 实际写后](ELBO_POST_INDEPENDENT.md)通过，按 v1 式推有限端点而非继承后来排版。其它 22 项留受限日报，无额外 Books 改动。已实查的 Google 博文、FAIR/Meta 分类、机构日级入口恢复状态分别记录；看过的排除包括撤回、精确版未改主张及主题范围外，未开展整榜复查。外部保留只认对应同期目录、具名可定日正文及用户解除暂停这类精确条件，不置零或用来支持装订/无遗漏。

结论：通过。作者须以合同终态标题整理 §5（除外部项及窗外提示，无尚可执行项）、在 §6 落复核身份和结果，重跑 V3 校验；不将独立复核外的历史缺档认作已覆盖。
