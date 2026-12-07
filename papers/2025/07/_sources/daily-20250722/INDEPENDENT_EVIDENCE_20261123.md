# 2025-07-22 候选独立证据复核

复核者：主会话，未撰写本日报或本日两处 Books 修改。以下只签候选证据与 Books 判断边界，不签来源分母或全日验收。窗口为 2025-07-21 北京时间。仅回读固定版本的主张、比较和必要局限；已签局部 #556 见[首批独立回执](INDEPENDENT_ENTRY_20261123.md)，两处实际改动见[写后回执](BOOKS_POST_20261123.md)。

| 唯一家族 | 查到的原证与适用边界 | 结论 |
| --- | --- | --- |
| [Tunnel Vision v1](https://arxiv.org/html/2507.13361v1#S4) | Fig. 6 单色移除颜色捷径；最高 27%，随机 14.3%，不能由局部 OCR 认证连线或内部视觉算法，也不能概括为完全失败。 | 通过；Ch66 已有分层，保具名反例。 |
| [MADI v1](https://arxiv.org/html/2507.13401v1#S4) | §4.1/Tables 1–2，编辑程度与保持度分开，0.126→0.134 CLIP-Dir、0.873→0.869 DINO 是 Table 1 与同段文字，不用附录另写法混比。Pause token 档位不等同去噪步；逐样本择优另计。 | 通过；无无损编辑或在线单次证据，仅报告。 |
| [NABLA v1](https://arxiv.org/html/2507.13546v1#S4) | §3.1.2–3 为块均值造候选和固定邻域取并集；§4.3 的 512×512 视频阶段 10.9→7.5 秒/迭代，非 4×H100 14B 蒸馏比较或 50 人偏好同一口径。 | 通过；Ch24 实际写后另签。 |
| [LoopServe v1](https://arxiv.org/html/2507.13681v1#S6) | Fig. 7 分预填稀疏、decode 压缩及组合，Fig. 6 时延只相对作者实现。基于样本的可见质量、周期重选和物理缓存能否回收/跨轮仍是三回事。 | 通过；Ch45 不因逻辑稀疏承诺实际显存或 SLO。 |
| [DistFlow v1](https://arxiv.org/html/2507.13833v1#S7) | Figs. 9–10 的 PPO/GRPO 不混；Fig. 11 的 80.5% 是同一模型规模下、每 GPU 吞吐从 64 到 512 的保留比例；72B 越过 256 退化，Fig. 12 是基线可行 batch 的另一个实验。不能以作者归因排除其他变化。 | 通过；Ch36 实际写后另签。 |
| [CUDA-L1 v1](https://arxiv.org/html/2507.14111v1#S2.SS4) | §2.4 和 §§3.1–3.4，验证后才用时延分，分数可同时进入参数优化及后续条件样例，不把固定权重搜索当作后训；Table 4–5 不是同采样预算。后续 [v13 说明](https://arxiv.org/abs/2507.14111v13)不能倒填本版。只核可信评价，不提供规避验证或生成代码。 | 通过；仅报告信号职责，不采用 headline。 |
| [Qwen 固定制品](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/3d2db25e0e076aabc0e35029940678544eab7134/tokenizer_config.json) | 读取该 commit 的原始 JSON，生成入口只有 assistant 起始串，没有 `enable_thinking`；历史 `reasoning_content` 仍存在。是模板路径区别，不等同不会推理、不含任何历史标记或服务端行为已测。 | 通过；仅当时接口，不采用后来的 1M。 |
| [DyG-RAG v1](https://arxiv.org/html/2507.13396v1#S4) | Tables 2–3 与 Fig. 5 只是同一有限 QA 设定；事件单位、时间提示和图索引同时变化，HippoRAG/LightRAG 查询与建索引更快；时间邻近不证真值。 | 通过；仅报告受限方案。 |
| [Value Probing v1](https://arxiv.org/html/2507.13490v1#S5) | Fig. 4 多数相关 0.1–0.3，部分 Qwen 文本方法约 0.4，与合成动作打分而非实际决策比较。模板/顺序敏感和行为相关是不同轴。 | 通过；仅报告测量反侧。 |
| [LoRA-Loop v1](https://arxiv.org/html/2507.13568v1#S4.SS2) | Tables 3–4 的 no-AWC +0.4 pp Avg/+0.9 pp Last，较高 rank 结果回落。真实样本选高低两侧与生成候选保高分是不同阶段，局部的存储与得分不能抵消额外生成费用。 | 通过；仅报告合成回放。 |
| [PLUS v1](https://arxiv.org/html/2507.13579v1#S6) | Table 1 PRISM 无真实 oracle 且只一 seed，profile 只能用于代理；合成 Pets 跨主题不是在线用户接受，摘要是条件输入与对摘要选择的反馈并非同一变量。 | 通过；仅报告。 |
| [When Seeing Overrides Knowing v1](https://arxiv.org/html/2507.13868v1#S4) | Fig. 4 的 22→74% 是两个受控 token 的相对排序，强干预时目标 token 的全词表平均排名 3→31；不能换算成自回归实际正确。只核结果与边界。 | 通过；仅报告反例。 |
| [VLA-Mark v1](https://arxiv.org/html/2507.14067v1#S3) | 此处只核正常输出与防御检测：同 AMBER 的 DeepSeek-VL，SWEET 99.92 AUC / 7.00 PPL、VLA-M 97.36 / 5.73；不能同时宣称质量、检测全面改善，也没有真实来源认证。未取扰动或复制细节。 | 通过；仅报告有限评价。 |
| [Agent KB v3](https://arxiv.org/html/2507.06229v3#S4) 对 [v2](https://arxiv.org/html/2507.06229v2#S4) | GAIA 的 GPT-4.1 输出 73.94 不变，旧 +18.79 分母是 55.15；新同 pass@3 分母 68.48，差 5.46。pass@1 分列 55.15→61.21；不把同尝试数下的机制因果冒认成已隔离。 | 通过；只采用分母修订，不补写 Books。 |

共 14 项独立证据回读，另 #556 已有独立回执，实际对应正文 15 家族。继续分别核对来源停止点与分层排除，不能用本表替代。
