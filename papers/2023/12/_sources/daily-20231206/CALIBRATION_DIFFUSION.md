# 2023-12-06 Daily：三项扩散方法独立准入

复核者：Pascal（非本日作者）。仅核 [FOLLOWUP](FOLLOWUP.md#追加首批准入) 的 #15、#567、#262，不重做视觉四项或 ToT Replace，也不签 §6。实际读 [Tue 5 Dec 同期日榜](https://web.archive.org/web/20231205050347id_/https://arxiv.org/list/cs/new) 的三条 New 位置，分别与 2312.00820、2312.02139、2312.01408 精确 v1 同族；只确定 12-05 BJT 的 arXiv 事件，不据 v1 页头提交日声明站外首公开。

| New 与精确版本 | 独立准入和证据限制 |
| --- | --- |
| #15 [Non-Cross Diffusion v1 §§3–4／Fig.2、T1](https://arxiv.org/html/2312.00820v1#S3) | **准入。** 扩充去噪器条件：训练混用零条件与模型自己的噪声估计；推理的 `Ours` 用上一时间步估计，`Ours†` 则每个当前步先零条件估计一次、再用它条件化推进。CIFAR-10 DDIM-5 的 FID 为基线 / Ours / Ours† 31.37 / 50.25 / 27.83，DDIM-10 同样有单预测反退；不能把两次求值的 dagger 当相同 NFE 成本。IFC 是中间预测与自身终图的 PSNR，不是独立语义真值、路径不交的证明或有限步质量保证。 |
| #567 [DiffiT v1 §3.2、§§5.2–5.4／T4–6](https://arxiv.org/html/2312.02139v1#S3.SS2) | **准入。** 独立时间 token 投影加入各空间 token 的 Q、K、V，改变实际注意力输入，不只向 residual、MLP 或位置偏置加时刻。不是动态重训投影参数，也不是视频跨帧时间注意力。CIFAR-10 T4 的 5.34→1.95 同时换多分辨率、encoder 和 decoder；机制较窄的 T5 是替换 DDPM++ 的注意层，VE 3.77→3.49、VP 3.01→2.76 FID，作者称各自不改原超参。只保对应模型的去噪时刻条件，不将跨规模结果或 FID 直接解释为时延。 |
| #262 [iPromptDiff v1 §§3.1–3.3、§4／T2–3](https://arxiv.org/html/2312.01408v1#S3) | **准入。** 由视觉例对编码的向量替代文本中的专用 token embedding，再经 CLIP Transformer 改写文本条件；不是只换控制图，也不是上下文示例不需训练即可内化。以同一 Instruct-Pix2Pix 训练集的 PromptDiff 与 iPromptDiff 对比，未见 lineart／scribble 有任务名时 RMSE 0.42/0.46 对 0.45/0.47，去文本后才是 0.35/0.35 对 0.29/0.32（更低为好）。MultiGen-20M 不是同数据量消融；参照图来自标注器，不代真实深度或任意任务，额外视觉编码和多任务训练仍计。 |

仅关三条独立准入及关键反例。可先同 Ch24 已有的采样状态、时间条件和多源条件责任对照；不据该回执宣称实际 Books 差额或全日验收。
