# 05-25 非作者分项证据复核

复核者：非日报、非书稿作者。范围：北京时间 2023-05-24 资料窗，作者首批已写入的具名证据及相应处置。复用[主协调准入](ADMISSION_INDEPENDENT.md)的榜单、日期、题摘及机构边界，不重复确认准入，不代 §6 整日日级复核。

## 需作者修改或收窄

- [2305.13534v1](https://arxiv.org/pdf/2305.13534v1) §3.3 与 Appendix Tables 6–7：**410/442 的分母是两个模型各自在 500 道航班连通题中答错的题数**。第二阶段对每个错误样本抽取一份航线解释，把其中航段及原图信息拿到新会话核查，人工按样本判是否识别错误；396/410 和 417/442 不是逐航段或逐原子断言的识别率，更不是一次线上请求的纠错率。保留同模型另开会话、仍非独立检查器的结论。Ch80 的续写接口、上下文可见性与独立验收边界已覆盖，不需写书。
- [2305.13735v1 ALMoST](https://arxiv.org/pdf/2305.13735v1) Table 3：合成比较训练量 13,687 对全人工 Helpful-base 43,835，**共同在 Helpful-base 切片评测，差的是训练集大小与来源**，不要只写「分母不同」让人误会评测人口不相同。人工单轮子集 11,738 也是 65.2%，有助防止把 65.2→71.8 全归来源。Table 2 的 SFT→PPO 31.5→28.9 / 68.0→65.4 确属 zero-shot 能力切片，维持仅报告。
- [2305.13786v1 Perception Test](https://arxiv.org/pdf/2305.13786v1) p. 10–11/Table 9：Flamingo 段称 test set，紧随的 Table 9 表注称 validation split；保留表中 3B/80B 配对，但不替原文判定拆分。现稿没有强行填 split，可加一句确版不一致。126 题/30 人/每题十答与 30 帧、1fps、中间片段、非音频两路阅读预算已有区分；不从模型大小反侧推独立的视觉因果。
- [2305.14314v1 QLoRA](https://arxiv.org/pdf/2305.14314v1) Table 3 的 62.0 来自 `BF16` 行，作者自己重跑的 `BF16 replication` 在 T5-11B 列为缺值；和 LoRA BF16 60.7 / QLoRA NF4+DQ 60.9 并列时应明确**全参文献对照，而非本次复跑的等条件三路对照**。Table 4 才是相同 adapter 调参协议下跨 7/13/33/65B、Alpaca/FLAN-v2 汇总，BF16 53.0、NF4+DQ 53.1。§§3–4 确分开权重反量化反传、量化常数和分页内存；Ch30 已覆盖，不需写书。

## 已核对的其他分项

- 深入：[2305.14342v1 Sophia](https://arxiv.org/pdf/2305.14342v1) §2.2/Alg. 3 的分母是逐坐标 `max(h, epsilon)`，之后另 clip；这与全局梯度剪裁是两个动作，也不表示负曲率方向被利用。§2.3 两估计器的对象及前提不同。§3/Table 1 的 770M 步时 3.25/3.40/3.42s；附录硬件为 **8 张 A100**（770M），125M/355M 是 10 张 A5000，不混计。原曲线需绑定预设终止步数与调度；上述核实不构成 Ch28 独立 PRE、写入授权或 POST。
- 标准 6 分：[2305.13999v1](https://arxiv.org/pdf/2305.13999v1) Table 4 的 Avg-K 4096→64 对应域外 PPL 16.59→15.11、估算 0.212→0.214 ZFLOPs；Switch 对照还依赖 load balancing，不能给路由算法单因素归因。[2305.14283v1](https://arxiv.org/pdf/2305.14283v1) §4.3/Tables 2–3 的 43.05/41.34/43.85/44.87 是 HotPotQA 各路的同名 F1，AmbigNQ “检到 gold”行是事后条件人口。[2305.14322v1 RET-LLM](https://arxiv.org/pdf/2305.14322v1) §§3–4 的外部三元组、调用与样例成立，只有定性比较，不推出并发写、冲突解决或参数内化。维持仅报告。
- 标准 6 分：[2305.14325v1 多路辩论](https://arxiv.org/pdf/2305.14325v1) §2、Table 1 和实验附录的同 gpt-3.5-turbo-0301、三实例两轮，算术多数 69.0 / 辩论 81.8，小学数学 81.0 / 85.0；调用数与共享上下文不配平，不把相关回答当独立事实。[2305.14279v1 自一致性](https://arxiv.org/pdf/2305.14279v1) §§2–3 的五选一识别正确完成和解析子树一致性是两个诊断；Wikipedia 26–31%、算术 <30%、GeoQuery <50% 没有通用一致性解释。
- 标准 6 分：[2305.13707v1 tokenization](https://arxiv.org/pdf/2305.13707v1) §4.1/Fig. 2 确有特定书写系统的平行文本用量相差接近五倍，语料不平衡仅为解释假说；不用历史价格或 token 倍率外推净费用。[2305.14292v1 WikiChat](https://arxiv.org/pdf/2305.14292v1) §3.1/§6/Table 1 的 86.6/58.3/64.7 为近期题材人评事实准确，其他维度由 few-shot GPT-4 评，模拟用户有原段可见性，不类推生产。[Google 第一方博客](https://research.google/blog/resolving-code-review-comments-with-ml/)仅复核工作流与试验结论：52% 评论覆盖绑定 50% 目标 precision，40–50% 是已预览建议的应用率，12 周生产率 A/B 是将来时；不重签其时区归属。
- 重要修订，不重复评分：[2210.03350 v1](https://arxiv.org/pdf/2210.03350v1) / [v2](https://arxiv.org/pdf/2210.03350v2) 已对读新增 Table 2 的 569/844、663/1020 输出 token 与两项质量反向，正文另说明部署与 Table 1 不同。[2212.09561 v2](https://arxiv.org/pdf/2212.09561v2) / [v3](https://arxiv.org/pdf/2212.09561v3) 保原 CoT/SV，新增条件分支表的 SC GSM8K 78.00→78.32 与 MultiArith 100→100，限制明确指出候选含真答案才有机会，非独立 verifier。[2304.01982 v1](https://arxiv.org/pdf/2304.01982v1) / [v2](https://arxiv.org/pdf/2304.01982v2) 新增 LoTTE 及 MIRACL；同 base 52.2→58.2 是 18 语种平均，最后两语种未参与 MIRACL 的那部分训练，不等对底座从没见过。
- 重要修订，不重复评分：[2305.02073 v1](https://arxiv.org/pdf/2305.02073v1) / [v2](https://arxiv.org/pdf/2305.02073v2) 核 §2 与 Limitations 的数据去重假设及相似 reranker 可能影响相关次序，没新增因果对照。[2209.07634 v1](https://arxiv.org/pdf/2209.07634v1) / [v2](https://arxiv.org/pdf/2209.07634v2) 核独立限制段、附录 E 的重放算法框差额，v2 保内存依赖与 139M/183M，框删除不等实现改变或人评翻案。[2212.08158 v1](https://arxiv.org/pdf/2212.08158v1) / [v2](https://arxiv.org/pdf/2212.08158v2) 核正文对 Fig. 1 的更正：ALBEF 的该词抑制对齐、CLIP 推高，LXMERT 的方向未变；本次只读两版原文及图例文字，不独立确认像素颜色。[2305.10626 v1](https://arxiv.org/pdf/2305.10626v1) / [v2](https://arxiv.org/pdf/2305.10626v2) 核 v2 新增 Tables 6–8；同 GPT-J 两条事实 40.48→26.08 与三条事实 22.46→30.41 不同向，不能由小模拟推出环境状态或动作可靠性。

无 Books 写入核准。未读范围不支撑整日通过；见下方作者修改读回。

补核：[MM-SHAP v1 p. 1 Fig. 1](https://arxiv.org/pdf/2212.08158v1#page=1) 与 [v2 同图](https://arxiv.org/pdf/2212.08158v2#page=1) 已分别实看两张原页渲染。两版同一 foil 的 `keyboard` 色块均是 CLIP 蓝色、ALBEF 橙红；正文由倒置改为与图一致。现在图色与措辞皆核过，仍只作该例局部纠错。

作者修改读回：[§4 现文](../../25/README.md#4-证据与知识整合)的 Snowball 分母已改为答错的题数，ALMoST 已写同评测切片/异训练资产，Perception Test 保留正文与表注的 split 冲突，QLoRA 已区分文献 BF16 与复跑缺值。这四点关闭。第二组现已入表的六项复用主协调[独立确版回执](SECOND_SIX_INDEPENDENT.md)，[Sophia](SOPHIA_POST_INDEPENDENT.md)与 [cuSync](CUSYNC_POST_INDEPENDENT.md) 实写沿用各自 POST；本回执不重复验。§5 若仍标该六项待分项独核，可据独立回执同步。其余主题候选、Cross/Replace 尾项及最终 §5 仍需作者锁表与独立整日读回。
