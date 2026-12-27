# 2023-02-24 Daily：作者确版证据

北京 2023-02-23。[来源和筛选](DISCOVERY.md)与[非作者准入](ADMISSION_COORDINATOR.md)分开；本页不是独立语义回执。六篇取原版 arXiv HTML；没有复跑、没有验证生产部署，未触及暂停入口。

| 确版定位 | 控制、反侧及采用上限 |
| --- | --- |
| [RRR §3–4、表 1](https://arxiv.org/html/2302.11552v1#S4)、[§5 表 2–3](https://arxiv.org/html/2302.11552v1#S5)、[C.3](https://arxiv.org/html/2302.11552v1#A3.SS3) | Eq. (11) 是终态乘积过前向噪声核的 score，Eq. (12) 是分别过核后的分量 score 之和；算法使用后者的逐层目标，正文一个波浪号不改变公式。仅有 score 的分支可做未校正 MCMC；显式未归一 log-density 才能用于论文的 Metropolis 比，跨模型混合仍需相对归一（该实验设为 1）。表 1 报 score 合成的等步数逆过程作为反侧；图像另用一次反向更新启动每层、去掉中间 clipping；CLEVR 的 5 方块 energy 反向/HMC 为 51.0/72.7，不能当成同费用；ImageNet 的质量与条件准确率对比见日报。没有普遍收敛或实际等延迟声明。 |
| [DN §3.2、§4.3、§4.6–4.7](https://arxiv.org/html/2302.11084v1#S4) | 两边参考均值一次估计后可复用；检索 100 无标签验证样本与五随机试验，表 5 采样消融中小样本行取训练集而 test 行为整测试集。Stanford Cars 的 CLIP Acc@1 在表 2 的 100 样本配置不变（58.6），Acc@5 90.9→90.7。论文不以同线上 batch 跨用户聚合做验证。 |
| [DSP §2、§3 图 3/表 1](https://arxiv.org/html/2302.11520v1#S3) | 只核普通新闻摘要、MultiWOZ。News 500 验证和 500 测试样本，训练档 2k/4k/8k；生成者不更新，SFT 启发伪标签与后续奖励不是同一监督，摘要 RL 四份输出聚合，文中报 102k episodes，不推 API 计费条数。表 1 仅对相同的 250 样本条件比较 SFT 与 SFT+RL 的指标改变；与 8,438 样本全监督系统不是严格对照。 |
| [IPT 表 1–2、图 2–3](https://arxiv.org/html/2302.11521v1#S2)、[§4](https://arxiv.org/html/2302.11521v1#S4) | 表 2 同 25 个 soft token，均值与跨次波动必须各看；§4 的 BLOOM token 扫描稳定性观察不抹去 GPT-2-XL/MTOP 反例。ToTTo 的表近邻重合不代表无重合泛化；近邻、检索索引、输入增长与优化预算尚须分验。 |
| [DeTT §4–5 表 2–3](https://arxiv.org/html/2302.11187v1#S5)、[§6 局限](https://arxiv.org/html/2302.11187v1#S6) | 只使用防御性准确率聚合。Waterbirds 的教师平均/最差 91.9/90.8，完整学生 90.1/87.5；另一组测试的移植单支最差 89.0 与完整 89.5 接近，不能从一组大幅增益推出两支都普遍必要。重权需识别模型，projector 可能占部署资源；表 6 的域外蒸馏不等原任务保真。 |
| [KS-DETR §3.2 式 (6)、图 3](https://arxiv.org/html/2302.11208v1#S3.SS2)、[§4 表 1–3](https://arxiv.org/html/2302.11208v1#S4) | GT 框掩码不是免费自监督；辅路和主路在共享投影相关量上合流，正常路径承担推理。表 1 的 12 epoch DN-Deformable-DETR-R50 为 43.4→46.5 AP，但不用该结果替换表 2 的 50 epoch 析因；三个注意力需要额外训练计算，不报推理墙钟。 |

Books：RRR 的跨方法结论已有同 owner [Ch24 §先定位真正承载语义的生成窗口](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先定位真正承载语义的生成窗口再讨论动态调度)（实读处约 5043 行，clean 条件幂与噪声平均不交换、局部场未必定义同一轨迹），另读约 604–610 行的 score 与 CFG 身份。现存讨论不是同一个 MCMC 实现，本文保留该算法特定对照、不追加书稿。DN 的人口选择、DSP 的局部代理任务、IPT 的近邻和波动、DeTT 的分类训练切片、KS 的 DETR 专属 GT 辅助仅保留证据，不外推为新通用接口。无 Books 改动或写后门。
