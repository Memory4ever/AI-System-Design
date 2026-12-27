# 2023-06-14 Daily 首批独立校准

复核者：Dalton（非作者；Mill 执笔）。**首批准入 3/3 通过、代表性排除 2/2 维持。** 只复核[作者首批](./DISCOVERY.md#第一批准入与排除校准)和[主稿相应 §3/§4](../../14/README.md#3-候选与判断)；LongMem 另给窄位置和拟文边界，不授 Books 写入、POST、来源覆盖或整日验收。

北京窗口为 2023-06-13 自然日，即 UTC `[2023-06-12T16:00:00Z, 2023-06-13T16:00:00Z)`。从[同期官方 CS 回放原件](./ARXIV_CS_NEW_20230613005933.html.gz)读取 `New submissions for Tue, 13 Jun 23` 下 #36、#489、#53、#96 的条目、ID 及完整摘要，两项论文入选以公告归日，不以提交字段或捕获秒数代替。只取这四条，不把整榜当待核队列。

## 三项准入

- **New #36 FasterViT `2306.06189v1`：6 分、标准、仅报告。** [§3 Figure 4、式 (3)–(7)](https://arxiv.org/html/2306.06189v1#S3) 是固定局部窗之外用每窗 CT 作双向中介：有 HAT 的分辨率阶段初始化一次，CT 跨窗互通后，各窗 patch 只与自己的 CT 合并做窗内注意，再拆回供下一块使用。不是让全部 patch 做全局注意，也不是只在各层重新池化的全局摘要。[§6.1 Table 9](https://arxiv.org/html/2306.06189v1#S6.SS1) 的 FasterViT-2 同一 CT attention 行：无该部件从头训练为 −0.13 个百分点，训练完才移除为 −3.85 个百分点，该行吞吐比 1.00；前者检验可适应性，后者检验现成模型依赖，不合成“模块带来 3.85 点”或加速。[§4 Table 1](https://arxiv.org/html/2306.06189v1#S4) 的 FasterViT-0 / Swin-T 在 224 px 为 5802/2758 img/s、82.1/81.3 top-1，A100、batch 128、主文 PyTorch 1.13；整模不同，计时精度未绑定。[附录 D](https://arxiv.org/html/2306.06189v1#A4) 为 TensorRT batch 1，不能并入该表或代签部署延迟、LLM Attention 或 KV 执行。
- **New #489 LongMem `2306.07174v1`：7 分、深入；Books 有窄差额。** [§§2.1–2.3、式 (2)–(3)](https://arxiv.org/html/2306.07174v1#S2) 冻结写者并用其指定层保存历史 KV；每个当前 token 的读者 query 与块平均 key 作内积，展开入选块的原 token KV。本地和历史分别 softmax，随后才用可训练的逐头门融合输出；门不是这里的逐 token 动态选择器。历史库按队列更新、读后写入并逐出旧块。冻结仅消除适配过程中的写者参数漂移，不保证命中、历史完整、跨编码版本兼容或恢复原前向。
- **LongMem 的数字边界。** [§§3.1–3.2 Tables 2–3](https://arxiv.org/html/2306.07174v1#S3) 的 24 层 407M GPT-2* 第 18 层写 KV，12 层 SideNet 的第 9 层读，合计 558M、适配 26B tokens。Table 2 是 1k 本地/65k 库工作点：arXiv PPL 10.05 vs 同窗同库 MemTRM 10.81，无库 GPT-2* 11.05；模型结构、容量和适配路径不同，不把差值归给冻结。精确 FAISS 每 query 取 16 个四 token 块；约 15 ms/1k tokens 是检索耗时、约为主干前向的 55%，不是端到端或净加速，计时未绑定具体 GPU 型号/精度。Table 3 的 ChapterBreak 仅加载 4k/6k/8k 前缀，不能按 `∞` 表头认领无界或任意历史。
- **Meta I-JEPA 工件：5 分、标准、仅报告。** 实取 [06-13 14:52:31Z 的作者旧页](https://web.archive.org/web/20230613145231id_/https://ai.facebook.com/blog/yann-lecun-ai-model-i-jepa/)，页面日期 June 13，并明确说当日开放训练代码及模型 checkpoint；该捕获为北京 22:52:31，证明当窗已有公开发布声明，不是上线秒数。[1 月论文 v1](https://arxiv.org/abs/2301.08243v1)是同一家族的旧论文；新事件是两条可实际检查的路径：用配置尝试重训与用已给 checkpoint 评估冻结表示。[作者现仓](https://github.com/facebookresearch/ijepa#pretrained-models)及[可追溯的初始提交 README](https://github.com/facebookresearch/ijepa/blob/52c1ae95/README.md#pretrained-models)都列 ImageNet-1K 300 epochs 的 H/14 224 和 H/16 448 的权重、日志与配置链接；提交时间不单独证明公开，各文件并未实取、运行或复现。不能重计论文首发、训练指标或动作条件世界模型证据。

## 两个代表性排除

- **New #53 [SAM Survey `2306.06211v1`](https://arxiv.org/abs/2306.06211v1)：主线相关，贡献不足。** 原榜与确版全文摘要都在整理既有 SAM 的迁移、应用及与其他模型的组合，未提出本作的新机制、对照或可改判的评测结论；不把引用项目贡献算给综述。只判 v1，不由未来滚动增补预先准入或一律排除综述。
- **New #96 [Arabic Multimodal Dataset `2306.06322v1`](https://arxiv.org/abs/2306.06322v1)：维持范围及贡献排除。** 原榜与直取确版完整摘要描述用现成 Transformer 和词对齐/特征抽取工具建设阿语情感小数据集，再用已有多模态 Transformer 作任务验证。语言覆盖有价值，但此摘要未给基础模型多模态机制、可迁移的数据条件或能改判的跨模型对照；不因语种、数据量或局部任务本身排除。相同标准正是 FasterViT 可进、此条不进的区别。

## LongMem：Ch22 写前位置与拟文边界

唯一 owner 为 `MODEL-LONG-CONTEXT`。实际 [Ch22 State continuity](../../../../../books/part-02-model/22-long-context.md#state-continuity历史可访问与计算连续性不是同一问题) 左段先讲原文可访问及递归延续但有损，右侧独立 binding 从「不断追加显式 token history」进入在线 compact latent context，再接 LiveMem 的状态换手。拟放在「通常不能逐 token 精确回读」之后、现有在线构造 binding **之前且在其外**。差额只在历史 K/V 的冻结写者、可训练读者和粗寻址/细消费；它没有重放当时前向，也不是低维递归状态、Agent 事实存储或 Serving cache 合同。现稿方向成立；将「按头融合」写实为两路分别归一后门控输出，并将「1k/65k」只绑定 Table 2。建议仅这一段：

> 本地窗口之外，还可以回读先前计算出的注意力 K/V，不必把取回的原文重新拼进输入。[LongMem v1](https://arxiv.org/html/2306.07174v1#S2)由冻结主干写入指定层的历史 K/V，另训侧网络。读者按当前 token 查询块的平均 key，展开入选块中仍保留的原 token K/V；历史与本地 attention 各自归一化，再用学得的逐头门融合输出。冻结只避免适配时写者参数改变造成的表征不一致，不保证检索相关、回放等价或换主干后可复用。语言建模对照使用 1k 本地窗口与 65k 记忆库，不能把困惑度差额全归冻结；侧网、适配、驻留、建索引和查询都要计费。更换编码版本须先验证兼容性或重建；需要审计、逐项回放，或检索质量与预算未过验收时，保留显式窗口与原文检索作为对照，缓存不替代原文的来源、权限和删除约束。

若主协调采用，只在该段末绑定 `<!-- source-family:SF-2023-ARXIV-2306-07174 -->`；本回执未写书、未批准扩大正文，不预签实际写后。

## LongMem Ch22 窄范围实际 POST

复核者：Dalton（非落盘写入者；曾提出 PRE 拟段）。**正文、两侧邻接与家族注通过；整项 POST 未通过，仅待该条 Review notes 修正。** 本次是对实际落盘差异的独立核验，不是对本人拟句的第三方审稿。

- [Ch22 State continuity](../../../../../books/part-02-model/22-long-context.md#state-continuity历史可访问与计算连续性不是同一问题) 第 1569 行的正文与上方 PRE 引文逐字相同；只在段末增加唯一 `SF-2023-ARXIV-2306-07174` 注。左段仍以原文可访问与递归有损作对比；新增段在右侧 `SF-2026-ARXIV-2605-09867` 在线构造 binding 之前且在其外，右侧两段及后接 LiveMem 未改。内存读取先按块寻址，再读入选块的原 token KV；两路分别归一后门控，不冒充精确回放或事实来源。带家族注与行末换行的段 SHA-256 为 `d70d4bcfa1b93a21f9eedc521f73d2d0639c607aff8959a3eabfca2224b14e33`。内存中移除本次正文和 note（及各自分隔空行），再剥离先前已验收的 FoT note，可还原旧章快照；无其它差额。
- [Review notes 首条](../../../../../books/part-02-model/22-long-context.md#review-notes)第 1847 行当前链接的是日报 §4，不是本独立证据回执；虽然已覆盖冻结写者、可训读者和块/原 token 粒度，但末句只排除精确回放与部署净收益，未写获准的跨编码版本边界。这些是书尾记录的差额，不要求改正文或重做证据。建议主协调仅将本条替换为下列一行，改后只复核该行及无范围漂移：

```markdown
- [LongMem v1 独立证据](../../papers/2023/06/_sources/daily-20230614/FIRST_BATCH_REVIEW.md)：冻结写者、另训读者；按块寻址，按原 token KV 读取。更换编码版本须先验证兼容性或重建，不默认复用。
```

未改 Books 或日报，不签整日。

### LongMem Review notes 差额闭环

复核者：Dalton。**通过，关闭 LongMem 的 Ch22 窄范围 POST。** 读回 `Review notes` 第 1847 行，与上方推荐行逐字一致，链接实际指向本回执，明确更换编码版本须验证兼容性或重建、不默认复用。将这一行在内存中还原为前次 POST 版本后，整章 SHA-256 与该次只读快照一致；正文和邻接未改。新 note SHA-256（含换行）为 `2bebc8c5922da61cc2b2e643fbef5b7d255486ac2680f85a86afdce80237d2f8`。仅完成首批和本处 Books 写后，不签 06-14 整日或后续批次。
