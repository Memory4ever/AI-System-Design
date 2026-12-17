# 2023-12-06：R790/R792/R931 评价修订的独立父子核验

仅核 [作者最后一批拟采用差额](FOLLOWUP_CROSS_REPLACE.md#其它父子候选与代表排除)。本窗 BJT 12-05，R790/R792/R931 实见于 [同期 Replace 原榜](https://web.archive.org/web/20231205050347id_/https://arxiv.org/list/cs/new)，并实读父子确版 PDF，不以投稿标签改日期。

- **R790 Dromedary** [v1 pp.10–13](https://arxiv.org/pdf/2305.03047v1#page=10) → [v2 App. E pp.18–20](https://arxiv.org/pdf/2305.03047v2#page=18)。TruthfulQA 和 GPT-4 judge 的 Vicuna 对比已经在 v1；v2 App. E 新增按题类拆分的 win/tie/loss 与分别展示 0/2-shot 图，允许看见总胜率遮掉的任务差异和提示协议差异。不是独立新 benchmark、真实训练结果或人工一致性证据；题类样本少，一些对照复用原对话答案，不能证齐预算提升或类别内差异显著。仅采新增评价条件，重要修订，不重复评分，不改 Books。
- **R792 HistAlign** [v1 §6.3 p.9 T7](https://arxiv.org/pdf/2305.04782v1#page=9) → [v2 p.9 T6](https://arxiv.org/pdf/2305.04782v2#page=9)。作者初稿误把旧版开放生成 T4 当作 N=1 的唯一人评；旧版实际另有 XSum 人评 T7，忠实度 19.33/20.00/26.33、信息量 63.67/66.33/65.33、两组一致性 α 0.52/0.34 均与 v2 T6 完全相同。v1 已明确相对 BART 的忠实度检验和信息量未显著改变；不拿表重编号当新反证。本次按已知准入主张排除，不重计。
- **R931 ImagenHub** [v2 p.8 及附录](https://arxiv.org/pdf/2310.01596v2#page=8) → [v3 p.31 §A.6/Fig.20](https://arxiv.org/pdf/2310.01596v3#page=31)。旧版已有多模型 rater 一致性，新增直接改变评估成本问题：10 名 Prolific 标注者评 Midjourney 的同一组 15 个样本，按所用人数组合观测均分约 0.70，α 从三人约 0.70 到十人 0.64。它说明均分稳定与跨人一致是不同检查，不能证明加人降低评价质量、三人通用最优、或任意模型可精确估这些差值；固定图像组及招募程序产生相关估计。重要修订、不重复评分、仅报告这个采样边界。
