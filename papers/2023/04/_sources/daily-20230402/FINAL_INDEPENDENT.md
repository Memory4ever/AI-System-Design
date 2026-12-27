# 2023-04-02：整日独立复核

复核者：主协调，非本日报作者。结论：通过限定来源、两个具名排除和无 Books 写入处置。

- 独解压 [01:08:14Z](https://web.archive.org/web/20230401010814id_/https://arxiv.org/list/cs/new)与 [15:10:25Z](https://web.archive.org/web/20230401151025id_/https://arxiv.org/list/cs/new)两份同期实体，New/Cross/Replace 三栏皆 Fri 31 Mar 23；各 492 个有序主 ID，换行分隔哈希 `cfcb590622407b1868d1b7430969b2b2ef91cd5fce5562430ad9f0e2d8c16148`。与历史排程、日窗和零注册互证，不重筛前期宽表或预判特别公告。
- [ViT-22B 博客](https://research.google/blog/scaling-vision-transformers-to-22-billion-parameters/)原 Atom 日期 `2023-03-31T13:48:00.002-07:00` 即北京 04-01 04:48；对读 [2302.05442v1](https://arxiv.org/html/2302.05442v1)已有的并行 Attention/MLP、部分 bias 移除、QK 归一化与分片线性计算，不以博文当新研究。独验 [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2302.05442)为 `arxiv.content`、`findable`、registered 02-13 01:55:55Z；结合 v1 提交、正常公告最早 01:00Z，整个区间为北京 02-13。无新效能对照入窗。
- 独取 [GHArchive 15Z](https://data.gharchive.org/2023-04-01-15.json.gz)，原事件 `28137584097` 为 `public=true` 的主支推送，head `4371f7a57285d94f6c22827418f7cebe2983c0b5`，UTC 15:09:32（北京 23:09:32）。本地 Git 对应 diff 只在 eval 预处理的源输入 tokenize 加 `padding=True`，原 target 与 collator 独立；不从这种接口更改推断行为必然等价、一定纠错、性能变化或与次日 position_ids 转发同一事件。缺新的机制或正确性差分，保留为有公开依据的代表性排除。
- 检查修正后的 Qwen 历史近界、Seed 四切片、日级 RSS 与不能替代机构历史 Research 的范围。§5 缺档和暂停都只凭所需原件定点开启，无候选、无书稿写入；不承诺全部来源零发布。
