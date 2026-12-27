# 2023-02-18 Daily：日级独立复核

复核者：Sartre（未撰写 [本日报](../../18/README.md)、[发现记录](DISCOVERY.md)、[证据稿](EVIDENCE.md) 或本日 Rhino Books 段）。

结论：通过。实际完成新增十项、Slapo、未被既有回执覆盖的首九项证据、来源与 Books 处置复核，并定点读回作者补正。维持 37 个家族，Slapo 关闭为同核心重复。下方初轮意见留作追溯，最终签字见「修后读回」。

## 覆盖与早批复用

- 窗为北京时间 02-17、UTC `[02-16 16:00, 02-17 16:00)`。复算 `/tmp/asd-20230218/dc{1,2,3}.raw`：300/300/40，640 唯一 DOI。CS/CL/LG 同窗精确 CDX 空；实际后邻原榜是 Thu 16→Fri 17 收件、Mon 20 Feb 公告，不替本窗或 Replace。主线主题裁切并核 exact v1，未将 640 条逐项审读。新增十项及 Slapo 逐一核原题录和 DOI：唯一 v1 收件 02-15 20:44:31Z 至 02-16 18:45:46Z，`arxiv.content/findable` 登记 02-17 01:49:25Z 至 02:02:44Z，均与纽约周四那批名义最早界 02-17 01:00Z 落在北京时间同日；是具名 arXiv 事件，不是其他渠道首次或公告时刻。
- 抽核各层：Google Atom 零条、Meta Newsroom 空；FAIR 近邻 02-18 为窗外，机构目录与仓 403 不从可见新闻/年档推零，混元维持暂停。arXiv 排除样本系：08234 确版是一般随机分配，不倒灌新题名；08251 是用于 CPU/C++ 的 Low-Level Abstraction of Memory Access，不是 LLaMA 模型或 llama.cpp；08374 是 ViT 工具性综述；08224 普通图优化没有相应模型系统设计证据。未打开限域条目。保留 07944 的跨日证据要求，并使 §5 具名隔离缺榜、机构目录与分页，不声称无遗漏。
- 复用 [首九项准入](ADMISSION_FIRST_NINE_INDEPENDENT.md)、[Pauli 的 10+1 精确版](LATE_TEN_INDEPENDENT_PAULI.md)、[另批八条（保留七项）](ADMISSION_AMBIGUOUS_EIGHT_INDEPENDENT.md)。对首九项原先没有证据终审的部分自行查：07912 §§3.3/4.2 的 Bribri AER 反例与 Guarani 的 POS/NER 排序不同；07920 §§4–5 可实现和 near-uniform/闭包条件；07958 §5.3 的预置簇数不足或过多的反侧；07979 §3.1/Table 1 的分责与非等基座；08055 PDF pp.6–7 的 64B 1.97 µs 回环与约 415 ns FPGA 缓存命中；08063 §4.4 的轮转批次和 peak-level 召回反侧（不是各指标单调增益）；08081 §§4.2–4.3 的金标窗、舍弃样本及按 ROUGE 衡量；08113 §3 的零残差条件和非二值权重歧义；08141 §7.5 的同框架时间差。其他早批核读日报保留独立回执的条件，无需重新展开。TREFree 2022 的同机制、同对照稿不重计。
- 读回 Ch36 `SF-2023-ARXIV-2302-08141` 实际段及邻接：对已通过语义、显存的计划比较验证/搜索、训练步时、重规划的分账，后续保独立性能验收与小规模仿真界；复用 [Rhino 实际 POST](RHINO_POST_INDEPENDENT.md)。新增十项无 Books 写入；Ch49 阶段/尺度/累加/硬件数值合同与 Ch30 固定合并/运行期动态选择的实际现文承接这两处已有覆盖，不把早期 MX 当 OCP 新规格或把串联适配等同 LoRA 参数化。

## 新十项证据与需修边界

| 精确版 | 独立裁定与作者可执行修正 |
| --- | --- |
| [Norm-only](https://arxiv.org/html/2302.07937v1#S3) | **必须改 §4。** v1 §5 是讨论和未来研究，不含有限训练对照；删除该句。§3 定理 1 是固定统计下、随机全连接 ReLU 用足宽及加深在有界输入域精确表达目标，定理 2 的已加深分支还需跳连。仅报告表示能力，不说训练达到或 Transformer 继承。 |
| [Kohonen VQ](https://arxiv.org/html/2302.07950v1#S4.SS2) | 通过。§3.2 式 19–21 为邻域加权的贡献和计数比值，零邻域退回标准 EMA；§4.2/Table 2 的最终重构相近，较晚 +10% 阈值相对认真调校 EMA 的步数收益小于 5%，不是端到端加速。可用该反侧替笼统的质量声明。 |
| [APT](https://arxiv.org/html/2302.07994v1#S4.F4) | **必须改 §4。** Fig.4 固定结构是普通图像 token 不读源 prompt，各源 prompt 不跨源互读，并读共享图像状态及自身提示（与本源 memory）；选择允许的源头后组合/平均预测，不是动态决定哪些 prompts 互读。Table 2 的划分后组装平均与细分类反退保留；不证删除或访问控制已经部署。 |
| [Shared Microexponents](https://arxiv.org/html/2302.08007v1#S3) | 通过。§III/IV 的公共 scale 加细组指数与硬件累加代价、§VI 的不同数值路径分开。Table V 的 BERT MX6 直接转换变化小且未用 QAT；对需要 QAT 的配置只作分任务解释，不说全部路径一样。仅受测模型/面积估计，无实芯端到端吞吐。 |
| [DocFlat](https://arxiv.org/html/2302.08079v1#S3.SS3) | **必须改 §4 的可见性边界。** Eq.8/9–10 有连续与二值两种逐元素门；§3.4 是相邻伪文档通常来自同一原文、偶尔跨原文，不是稿内已实现严格文档隔离。部署需另有边界 mask。可用 Tables 3–4 的差异与 Table 2 的见证取代泛称，UPS 是训练 updates/sec，不是推理速度。 |
| [Latent-variable Distillation](https://arxiv.org/html/2302.08086v1#S6.SS1) | 通过。三值分别是 teacher ELBO -2493、蒸馏目标 -2499、学生精确 log-likelihood -2317；只支持超过教师下界，不能推超过教师真值。该约束正是应保留的评价增量，限 VQ-VAE/概率电路。 |
| [RepAdapter](https://arxiv.org/html/2302.08106v1#S3.SS2.SSS2) | 通过。式 11–14 是带偏置的串联仿射折入兼容邻层；§4.3 的组数/参数扫点非单调，Table 3 有特定配置推理对照，不能推广任意 kernel、输入条件或热切换。Ch30 固定合并与动态选择已承载边界。 |
| [符号推理策略](https://arxiv.org/html/2302.08148v1#S3.SS2) | 通过。分步粒度与链构造是两组对照，外推只在合成深度；最短链的退化、穷举或逆向链一起整段生成时仍无效，是有用反侧。答案与链的数学一致性分开，不是要求字符串一致。 |
| [LEVER](https://arxiv.org/html/2302.08468v1#S4.T6) | **补限定反侧。** 同 CodeLM 样本的生成分数与执行条件核验共同排序；获得执行信息与等结果聚合不是同一收益。Table 6 两个 Spider 消融中取消聚合分别 54.1→54.7 与 51.0→51.6，GSM8k 则下降；不要外推聚合总会提升。§5.2 的 sample budget 与 oracle 是单独的归因边界。只核普通基准汇总，不读或执行不安全样例。 |
| [FOSI](https://arxiv.org/html/2302.08484v1#S4.SS2) | **必须改 §4。** §4.2 所列 DNN 实验均取十个大特征方向、零个小方向，每 800 steps 重估，对应以 §3.9 近似公式瞄准 10% 额外开销，不是所有任务的实测开销。Table 1 有局部实测到达目标的秒数；保 Adam 的 LR 9→15 秒反侧，不能写成只测理论或全配置更快。 |

容量不因补反例而缩减。CXL 正文数字锚可直接用 [PDF p.6](https://arxiv.org/pdf/2302.08055v1#page=6)，415 ns 的另一条路径分看 p.7；不必改评分。

## Slapo：排除，不加新候选

- [PyPI 0.0.1 原件](https://pypi.org/pypi/slapo/0.0.1/json) 的 wheel 上传 01-25 19:50:17.394936Z，原 wheel SHA-256 与 PyPI 一致。实际有 progressive schedule、shard/checkpoint/trace、随机测试与 tuner，METADATA 只承接单机 8 卡复现，单靠这个早包**不能**断言同多机结果已公开。
- [02-02 07:00:40Z 的 GitHub 原页](https://web.archive.org/web/20230202070040id_/https://github.com/awslabs/slapo) 实读最新提交 `3393bdfbf8c60370736906381c6111cfc16369a0`；[02-16 05:13:27Z 原页](https://web.archive.org/web/20230216051327id_/https://github.com/awslabs/slapo) 的最新提交为 `2d253f4b56e04b94064672b7845c4adaaebb02f6`，均早于本窗。实取两树及独立 `v0.0.1` tag；三个树的 `benchmark/plot/{README.md,multi_node.py,autotune.py,ablation.py}` 分别字节一致。早树 [multi_node.py](https://github.com/awslabs/slapo/blob/3393bdfbf8c60370736906381c6111cfc16369a0/benchmark/plot/multi_node.py) 已发布三系统在 16/32/64 卡的九个数据点；与 v1 Fig.9 的九根 SVG 柱用公共坐标比例逐条匹配。早树 [autotune.py](https://github.com/awslabs/slapo/blob/3393bdfbf8c60370736906381c6111cfc16369a0/benchmark/plot/autotune.py) 已发布 13×7 吞吐网格、相同 17 个探索坐标及最佳点；与 v1 Fig.11 星点吻合。不是以仓可见日替数据首现：这是从当时可见的树直接核到数据。
- [v1 §§5.3–5.4](https://arxiv.org/html/2302.08005v1#S5.SS3) 公告日可定 02-17，新增可引用的 10B、global batch 256、seq 1024、V100 32GB 与 baseline 配置说明，而非新增 Fig.9/11 的实测。Fig.10 不一概称早版数字已在仓：旧 `ablation.py` 要外部 CSV，未核同数值；本窗 Figure 10 的 BERT 阶梯同时改变 kernel、checkpoint/可用 batch、卡数和切分，不能推出逐项等预算或独立归因。它未改变训练并行的具体选用边界；§3.5 检查规则和随机对照也不把已有测试升级为完整语义/收敛证明。**仅保原始记录及同家族排除，不另计、不评分、不写 Books，不移到窗外日报。** 若恢复可比独立测量或具体更正，才仅重开受影响事件。

## 修后读回

实际读回 [日报 §4–6](../../18/README.md)：Norm-only §5 已改为讨论；APT 的固定掩码本源约束、DocFlat 两类门与偶尔跨文档、LEVER 聚合反侧、FOSI 800 步/开销估计/逻辑回归墙时反侧均在正文。Kohonen 的重构、步数与总时间分开，MX 也已保 BERT 直接转换的例外。§5 关闭 Slapo 并保留定点重开，作者证据附记明确同数据仅 Fig.9/11、不主张 Fig.10 数值早发；缺同期原榜、日期、机构原件与用户暂停均隔离，不用于候选或 Books。§6 已指回本记录。V3 格式另核通过。

签字：Sartre，02-18 日级独立语义复核通过。由作者回填 §6 及完成状态；未改正文、作者证据、Books 或游标。
