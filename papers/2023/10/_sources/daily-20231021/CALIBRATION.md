# 2023-10-21 独立实际稿复核

复核者：主对话，非该日报实际稿作者。限 [§3–4](../../21/README.md#3-候选与判断) 已落稿的 15 个项目，及原作者所列确版证据。同期身份复用 [10-20 CS 原榜](DISCOVERY.md#同期主榜实取与分区)，不把本回执当成来源及代表性排除的整日报验收。未复现实验。

| 对象 | 按原件复核结果 |
| --- | --- |
| GPT-4 Doesn’t Know It’s Wrong | [§4.1/Figs.2–3](https://arxiv.org/html/2310.12397v1#S4.SS1)：自评批准停止的 4/100 个无正确，另有一个到轮次上限才正确；检测整段是否出现过正确为 40%，独立 15 个、温度 1 的候选也为 40%。不等最优或等 token 对照，现稿/Ch80 的判断可保。 |
| MASFormer | [§4 Table 1/4](https://arxiv.org/html/2310.12442v1#S4)的 1610/402/436/671M 是注意力模型代理，不是 GPU 时间；4 层和 8 层的 ArXiv PPL 比较成立。Table 4 分清 24 层各配置底部集中与交错，保仅报告。 |
| REFT | [§6](https://arxiv.org/html/2310.12670v1#S6) 的 DP-6 单节点故障把较慢的参数读入、58 秒实例、十分钟以上重算减少分开；20.45 GB 是含数据缓存的 OPT-2.7B 峰值，不是纯快照空间。保 Ch35 已有覆盖，不认证 RNG、游标恢复或相关故障下的持久性。 |
| Eureka | [NVIDIA 10-20 发布](https://blogs.nvidia.com/blog/eureka-robotics-research/) 与 [v1 Fig.6/§4.4 Table 1](https://arxiv.org/html/2310.12931v1#S4.SS4)：仿真原结果 28.6% 是训练反馈消融；20 人的 5/20 和 15/20、速度 7.53/5.58 是另一工作点。只以制品为本窗事件，不计论文首发，不外推真机。 |
| AutoMix | [§4 Table 1/App. B.1](https://arxiv.org/html/2310.12963v1#S4) 13B/70B 成本 1:50 是人为单位，Qasper 不是单调好转；拟合的 POMDP 读取 verifier 多采样分箱，主要执行动作仍是信小模型答案或升级。保 Ch62 的既有模型资格和账本，不从 v2 借动作或版本结果。 |
| Habitat-Lab v0.3.0 | [原发布](https://github.com/facebookresearch/habitat-lab/releases/tag/v0.3.0) 的 v0.3.0 / `afe4058`、20 Oct 01:17 及人在环重排。后续 [论文 Table 1](https://arxiv.org/html/2310.13724v1#S4.SS3) 验 30 人、三条件、每条件 10 episode；1253.17/936.60 为步骤，0.12 是有碰撞 episode 比例。只记仿真制品，不并计 HSSD/HomeRobot。 |
| SEED-LLaMA 制品 | [作者项目更新](https://ailab-cvc.github.io/seed/seed_llama.html) 分开 10-20 checkpoints/demo 和更早论文；[HF 时间线](https://huggingface.co/AILab-CVC/SEED/commits/main)复用日期路由。当前 demo 不确认仍可运行，不将 10-23 量化发布并入；仅作当时可取得资产依据。 |
| MAF | [v1 Table 2](https://arxiv.org/html/2310.12426v1#S4) 对 ChatGPT GSM-IC 的 500 个抽样：72.0/77.8/82.8（原/标准/oracle）；DROP 70.7→67.9 的负侧成立。准确 oracle 不等上线时可取得的信号，费用不可比。 |
| CLAIR | [Tables 1–2](https://arxiv.org/html/2310.12971v1#S3)确认为样本级 Kendall 及五系统排名两个不同分母；COMPOSITE 0.604/0.592/0.554 与 COCO 0.296/0.374/0.305 并存。参考图文覆盖不同，文本裁判不能证明原图事实；保 Ch66。 |
| Speech LM ICL | [§§3.1–3.2/Table 1](https://arxiv.org/html/2310.12477v1#S3) 所见预热重复同一话语、推理不重复话语且保标签集合；Arabic SC 40.9/3.9/50.8 正确。仅限普通命令分类，无需接触风险应用，不将低基线当普遍优势。 |
| Self-Verification v5 | [v5 §4 Table 2](https://arxiv.org/html/2212.09561v5#S4) 的 601/1306 已用一个正确加一至四个错误候选过滤，58.9% 是选择；随机代理 35.7% 用平均长的倒数。[v4](https://arxiv.org/html/2212.09561v4)无该表，非机制首发。 |
| Patch Diffusion v2 | [v2 Tables 2–3](https://arxiv.org/html/2304.12526v2#S4) 的 LSUN 50 NFE、ImageNet 250 次评价、CFG 差值与 IS 反侧完整；[v1](https://arxiv.org/html/2304.12526v1)无该 ImageNet 对照。ControlNet 20k 步为定性可视化，不按作者泛称双倍外推实测。 |
| Prompt Diffusion v2 | [v2 Table 1](https://arxiv.org/html/2305.01115v2#S4.SS4) 5000 步与每反向任务 10000 张，FID 和归一化前向 RMSE 的方向及正文一致；[v1](https://arxiv.org/html/2305.01115v1)无该表。保条件与泛化边界。 |
| Logic-LM v2 | [v2 Tables 2–3](https://arxiv.org/html/2305.12295v2#S4) AR-LSAT/FOLIO 运行比与可运行子集准确率确被分别统计；[v1](https://arxiv.org/html/2305.12295v1)无 AR-LSAT。失败后 CoT 回退不入纯求解分母，Ch66 的分责不改。 |
| Voyager v2 | [v2 App. B.4.4 / Table A.4](https://arxiv.org/html/2305.16291v2#A2.SS4.SSS4) 309 组、80.2→96.5 的是 top-1/top-5，不是同策略改善执行；[v1](https://arxiv.org/html/2305.16291v1)无该表。限定游戏实验，不推授权、安全或外部执行。 |

**未通过整日报。** 上述 15 行必要证据和落稿范围已核；机构余项、具体未决早稿及原榜剩余主题不是本批的复核结果。§2–5 补齐可做项后复用本表，不重审这 15 行未变命题。
