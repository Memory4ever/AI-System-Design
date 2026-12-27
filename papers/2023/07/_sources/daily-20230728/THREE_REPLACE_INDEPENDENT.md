# 2023-07-28 Daily：尾批三项 Replace 与机构口径独核

范围仅限三项 Replace、当前 §2 的非零覆盖口径与 §1 的结论，不代签 §6。北京时间 07-27 窗口为 `[2023-07-26 16:00:00Z, 2023-07-27 16:00:00Z)`。两份同期 CS 原页 `20230727004725` / `20230727153434` 在 `Replacements for Thu, 27 Jul 23` 下均定位到 #338、#356、#398；#338 同见于 stat Replace #37，只计一个家族。公告位置不等于内容首公开日期。

| 原榜 / 确版 | 独立证据与反证 | 判定 |
| --- | --- | --- |
| CS #338 · Time-Reversed Diffusion Sampler [v1](https://arxiv.org/pdf/2211.01364v1#page=13) / [v2](https://arxiv.org/pdf/2211.01364v2#page=9) | v1 已有逆向采样与小样例。v2 §4/Fig. 4 新增 GMM、Funnel 和 double well（d=20，w=5，δ=4）的 PIS 同训练设置对照，报告 10 个训练 seed 的中位数和四分位范围。Fig. 4 的 100/200/400/800 步是分段提高步数的训练进程，固定步数另见 Fig. 9；同训练设置不等于实测等墙钟。Double well 的差距仍大。[App. A.13](https://arxiv.org/pdf/2211.01364v2#page=29) 对所需目标信息、时间离散和估计开销的边界不能省去。 | 重要修订、仅报告。通过，不重评分；不外推通用采样质量或计算净收益。 |
| CS #356 · Quantifying Multimodal Interactions [v1](https://arxiv.org/pdf/2302.12247v1#page=6) / [v2 §4.2](https://arxiv.org/pdf/2302.12247v2#page=7) / [App. C.5](https://arxiv.org/pdf/2302.12247v2#page=27) | 仅读普通多模态评价。v1 §4.3/Table 2 已有基于数据构造与单模态结果的解释；v2 新增三名标注员对每个纳入数据集十个人工挑选、类别平衡样例的参照。VQA 2.0/CLEVR 的最高协同项一致；UR-FUNNY/MUSTARD 的估计最高项仅对应人审次高项。后两者 U1/S 的 Krippendorff α 分别为 −0.14/−0.03 和 −0.08/−0.04。交互评级、标注员信心和 PID 估计均不可互换。 | 重要修订、仅报告。证据通过；§3 的「限定模型交互量的解释」建议改为「限定数据集 PID 的解释，不据此识别模型内部因果」。 |
| CS #398 · WikiTIG [v1](https://arxiv.org/pdf/2306.02115v1#page=4) / [v2](https://arxiv.org/pdf/2306.02115v2#page=4) | [ACL 出版方仓作者 issue](https://github.com/acl-org/acl-anthology/issues/2682) 的[官方 API](https://api.github.com/repos/acl-org/acl-anthology/issues/2682) 给出创建时间 `2023-07-26T02:38:53Z`，早于当前窗口。独立提取[帖内 PDF](https://github.com/acl-org/acl-anthology/files/12167378/main-v2.pdf) p.4–5：Table 3 OFA Both 九格全部与 arXiv v2 相同，包括 Header Table-F1 43.5±0.1、Value Table-F1 3.7±0.0（v1 分别为 39.8±0.1、2.6±0.0）；Table 4 四个 FID 格也全同，依次为 31.1±0.2、28.5±0.3、32.4±0.3、33.1±0.4。作者明说是勘误；两个版本都未证明用不同数据重跑，不能把表值变化归因于文件格式。 | 窗外同勘误，排除通过。保留 07-27 原榜位置和早源证据，不计正项或 Books，不改候选日期、不重跑此前日报。 |

## §2 机构与 §1 结论

- 当前表有 14 个已注册来源行：11 个机构档案 `受阻`，暂停的 Tencent 一行另标 `受阻` 并未查，MiMo 的 `不适用` 只限所注册的产品线，arXiv 仍 `未完成`。OpenAI 的 0 只限定于已读 RSS 的 1,487 条；Seed 的 11 论文/0 博客只限定于现行回填的 2023 筛选结果；空 CDX、仓库最早建档或发行人月粒度不等于全机构零覆盖。Meta 两条当窗 Newsroom 文本不是 FAIR 技术清单；Baidu 的两条使用入口不等于披露新机制；ChatGLM2 的 57.0 Chat 与已有 61.6 Base 评价口径不同，不能当同期同协议对比。Qwen 08-03 应改指[官方仓的发布记录](https://github.com/QwenLM/Qwen)（Qwen-7B/Chat 和技术备忘的落款），现用博客不是该日期的证据，也不能由该日期倒推出此前机构无成果。
- 当前 §3 为 17 个正项（15 New + 2 Replace），#398 已不在正表。§1 的两项反例成立：否定敏感度和通用检索分开，区域融合用户偏好不能抹去自动指标反侧。继续保留「进行中／未写 Books」；等作者冻结各账后，重算正项并把暂态「继续验证选样成本」及 §5 的首批「待非作者」换成实际结论和批次回执，不将本回执当源覆盖或日级终审。
- 未替作者处理其余 Replace 停点；未替 Kuhn 签同期来源和早源审阅，未改主稿、Books 或 §6。
