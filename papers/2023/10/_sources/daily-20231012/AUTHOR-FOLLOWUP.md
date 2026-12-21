# 2023-10-12 Daily：Pascal 作者落盘交接

本页记录新增文字，不作独立验收。可复用[改前 20 项独立回执](CALIBRATION-PASCAL.md)，不把它延伸到 Pascal 本轮新增或修订的正文。

- **Books：** 主对话已独立 PRE：exact [2310.06452v1 §§5–6/Eqs.2–3/Figs.5–6/App.D](https://arxiv.org/html/2310.06452v1#S5)，限定同题重复与跨题各取一份两种量尺。实际保存 [Ch31 目标扩展](../../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性) BOND 的费用和低频正确答案段之后、Q-sharp 逐 token 目标段之前，一段、标识 `SF-2023-ARXIV-2310-06452` 一次。不包括 Ch31 的其它未提交段落。作者顺读新段、前后两段；待主对话对这一实际段独立 POST。
- **日报实稿：** [§3](../../12/README.md#3-候选与判断)同步 Books 真状态、收窄 Lemur 与 OptiMUS；[§4](../../12/README.md#4-证据与知识整合)修正 LongLLMLingua 粗排反侧/输出回读及独立延迟配置、Selective Context 拒答分母与参考答案边界、FTFT 的单位和附录位置、Repeating Text 的词级微调、OptiMUS 专家测试及多次改写、CDF 仅摘要任务 +30.0pp 与表列平均 +13.8pp，并同步 RLHF 的确版范围和实际落位。保留原 20 项、候选日期与评分。
- **来源：** [§2](../../12/README.md#2-来源覆盖)同步 Qwen 四仓的确版 diff、Seed 当前 2023 接口及 Anthropic/Meta 旧目录回放失败范围；[原发现记录](DISCOVERY.md#代表排除与第三批处置)补明 LVLM 微调有定量结果但编辑分支没有独立量化对照。没有新增候选；PaRO、Motion Memory、原榜和具名 Replace 的恢复条件不变。
- **交还：** 主对话核本页列出的实稿改动及 Ch31 实际段；Pascal 不签自身实稿、Books POST 或 §6，不改 Learning State、索引或 Git 暂存。

## 独立实稿与日级复核

复核者：主对话，非报告或这段书稿的作者。复用 [Pascal 对作者原稿 20 项的逐条回执](CALIBRATION-PASCAL.md#实稿-20-项)，此次只点检改后正文与书稿实际段。对照报告与原件，LongLLMLingua 分开精度表和压缩端 V100 量尺、Selective Context 分开温度协议及放弃回答、Lemur 保留只对 base 的列表、FTFT 不将归一化训练计算当 PFLOP 或墙钟、Repeating Text 明写微调后词级切分、OptiMUS 明写专家修订与重复尝试、CDF 的 +30.0pp 只属于摘要且不能替相对收益或因果，均已落实。Qwen 四仓只支持所列静态改动；Seed 的目录是现行回填，无历史覆盖断言。抽查档案失败、早稿日期、具名修订与条目筛选，保留精确恢复条件，不作零命中。

**Books 写后通过。** 实读 [Ch31 新段及前后两段](../../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性) 与 [v1 §5.2、式 2–3、§6、Figs.5–6](https://arxiv.org/html/2310.06452v1#S5.SS2)：500×16 为测量，跨输入按每个输入同一输出索引取一份，不把输入混合效应计成题内变化。报告及章内补足 EAD/Sentence-BERT 和 NLI 的不同证据、输出长度混杂、摘要与指令初试边界及全采样评分成本；未把观察升级为有效答案数或普遍坍缩。实际段接 BOND 的候选成本与低频覆盖，再进入 Q-sharp 的序列目标读出，唯一 `SF-2023-ARXIV-2310-06452`，未重写旧机制或改其它节点。

结论：通过。20 个材料家族的已有证据、7 处稿面纠正、日级范围与一处实际书稿均闭合；§5 外部原件不足仅定点重开，不支持候选新增、Books 或“无遗漏”。V3 只确认格式与一致性。
