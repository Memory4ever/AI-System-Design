# 2023-12-01：非作者首批证据与 Elo 写前复核

范围：独立对照 [EVIDENCE.md](EVIDENCE.md) 的 17 份确版正文与所引关键方法、表和限制；Elo 到 Books 写前，其余只核证据关键点。不是日级复核、Books 授权或写后检查。

## Elo：有可写入的窄差额

[2311.17295v1 §2.2、§§5–7](https://arxiv.org/html/2311.17295v1#S5) 的主结论成立。一次在线 Elo 更新读取上一轮 rating 所隐含的期望分，因此同样胜负记录按不同顺序消费，不保证得到同一终值。§5.1.1 先生成一份 1,000 场序列；每次**只重排该序列**，不生成新结果、不换题目或样本，每次从 1400 起算。§5.2 固定场数另比较 K 和重排数；不能把 K 敏感与样本顺序混作一个因果。Table 1 Knight 情形固定 K=16，更换单序列与 100 次重排均值后，B/C 从 1386.17/1406.39（C 在前）变为 1392.75/1374.99（B 在前）。这是同实验设计下的聚合反例，不表示真实能力顺序已被识别。

§6/T2/F4 的人评另为 400 prompts、四来源、排除 tie；Flan 0.64/0.36 较稳，Dolly 0.51/0.49 更易受 K 与重排数波动。§7 的 100 次重排和 K 建议是经验，重排离散度不等测量总体、战局覆盖或人群的不确定性；不能解决比较图缺边、真实偏好循环、评委展示顺序及人群异质性。

**写前结论：可在 `PLATFORM-EVALUATION-SYSTEM` 的 [Ch66「Judge Ranking 要同时校准局部比较与全局区间」](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-ranking-要同时校准局部比较与全局区间) 补一小段。** 放在全局区间的原说明之后、“先核局部比较的来源、顺序与质量差额”之前。现有正文处理的是局部 judgment 误差、校准区间、真实非传递或人群混合；这里即使比较证据不变，也要核聚合器处理顺序。建议记录对战日志、初始 rating、K、重排协议及名次翻转；接近且不稳时报告并列/局部 pair 证据或另比静态拟合，不承诺静态拟合是真值。不要另增章节、不覆盖原发布区间策略。写入由 owner 协调；未编辑 Ch66，实际写入后另需独立 POST。

## 首批其它证据定点

| 项 | 独立对照 |
| --- | --- |
| CCoT；SEED-Bench-2 | T1 的 68.4/66.7/69.9 与 Fig. 1 只到 L3 均吻合；CCoT 不能从 T4 推出同 token 成本，选择似然只检验对应代理。 |
| UniIR；E-ViLM | M-BEIR T2 5.6M/Recall@5 与两对数值匹配；CLIP score fusion 的 multi-task 对照不同于未训练基座。E-ViLM T1 的 16M/四帧及 MSRVTT 39.3 匹配，模型/数据共变仍保留。 |
| VLN；DeltaMask | T3/4 确认错误配对高于不预训、全去语言反退；保持完整语言仍合理。DeltaMask 核 IID 30 客户端全参与和误报开销，不把 IID 人数直接当全部非 IID 设定。 |
| USC；VITATECS | USC 长摘要表支持 GovReport 增益且 SummScreen 指标不齐；VITATECS T3 支持 64.1 / 随机子集人类 94.3，只是任务协议。 |
| LLM-State；MM-Narrator | 状态模块与有限机器人案例、长视频角色库与短上下文分别存在；MM-ICL 48.0/47.1 不是两路记忆隔离。 |
| HiDiffusion；TaskWeaver | SD1.5 1024² T1 20.13→12.21 秒，勿将 4K 子集或另一方法效率拼入；TaskWeaver 只核合法会话状态和原生对象边界，不核/复现安全执行。 |
| LanGWM；SODA | LanGWM T1 确认 6.8 对空语言 1.5、外部 grounding 37.1 的反侧；SODA 瓶颈与 novel-view objective 的线性 probe 证据不等于可逆或完全解耦。 |
| OPERA；Drive-WM | CHAIR 512 token 同表有保持不变的子项；Drive-WM T3/4 的 0.80 对 oracle 0.72 是离线 L2，不是道路 safety。 |

日期另有局部待核：[DeepMind SODA](https://deepmind.google/research/publications/44213/) 和 [USC](https://deepmind.google/research/publications/50879/) 官方目录都标 11-29，应区分页面著录、实际 PDF 首公开和 arXiv 公告。Elo v1 有 [GEM 论文](https://aclanthology.org/2023.gem-1.28/) 的同族线索；不因会议月份推归属。上述不撤销已实证的 11-30 arXiv 榜事件，也不代替作者的更早正文定点核验。未核后续首批之外候选、完整覆盖和 Books 实际写入。

## Ch66 实际写后复核

结论：仅 `SF-2023-ARXIV-2311-17295` 的 [Ch66 实际补段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-ranking-要同时校准局部比较与全局区间) 通过。2026-12-09 22:26 +08:00 读工作树第 3299 行及其前后的校准区间、回退和下一小节。正文与 v1 §2.2、§5.1–5.3 直接对应：用当前 rating 算期望，固定对战记录和初值，只改变聚合顺序，并把 K 的影响与 judge 展示顺序分开。前文仍拥有校准与发布边界，后文仍处理局部比较来源；新增段不重复、不改权责。保留原 pair、并列、独立拟合为对照，未把经验重排次数写成处方，也未混入缺边、偏好循环或人群抽样的不确定性。

实查该路径的 unstaged diff 只增加此段；`git grep --cached` 未找到该段，故既有索引没有纳入该补段。该路径 `git diff --check` 通过。没有改 Books 或索引，没有复现实验，也没有签整日或其余材料。
