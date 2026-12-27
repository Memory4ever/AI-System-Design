# 2023-03-19 Daily：独立终审

复核者：Schrodinger（03-19 非作者）。结论：通过。范围为[日报实稿](../../19/README.md)与[当日来源记录](DISCOVERY.md)。作者可同步 §5/§6 与状态；下列切片缺口仍隔离，不改成覆盖通过。不写日报或 Books。

- **窗口与旧榜。** 北京 03-18 00:00 至 03-19 00:00，对应 UTC `[03-17 16:00, 03-18 16:00)`。复读 [实际原榜](https://web.archive.org/web/20230318190753id_/https://arxiv.org/list/cs/new) 背后原件 `/tmp/asd-20230319/arxiv-actual.raw`，SHA-256 `5d7c46b342900e63fb163b872a69f06d2dcc7bdc2c5511cfaf59b0aad7d13d46`；总公告头与 New/Cross/Replace 三段都仍是 Fri 17 Mar。回放 UTC 03-18 19:07:53 晚于窗端，未冒充窗内回放。原件的 CS 和 cs.AI CDX 返回空，DataCite 精确窗 0 条/0 页；与同期日历无周末例行批相容，但不能排除非例行改版、其他首发或恢复缺失。没有重抓或逐项审查宽榜。
- **影响性排除。** 实读 Google Atom 唯一 Vid2Seq 的 `2023-03-17T10:52:00.001-07:00`，即北京 03-18 01:52；精确 [arXiv v1](https://arxiv.org/abs/2302.14115v1) 原文题摘、[Scenic 仓回放](https://web.archive.org/web/20230316145704/https://github.com/google-research/scenic/tree/main/scenic/projects/vid2seq)实际文件树与 README 共同成立。更早回放为 UTC 03-16 14:57:04，README 明示已提供 YT-Temporal-1B 预训练和 ActivityNet-Captions/YouCook2 下游适配，树中也有配置、数据处理、模型和训练入口；不是只从提交戳推公开。博文没有给出可据以立项的独立新权重/工件，故不重报已有模型及代码；不从此否定其他日期的确版修订。
- **其余实物分层。** 复算 OpenAI RSS 1,492 条轴上按 UTC 窗裁出 0；Meta Newsroom 返回 `[]`，只支持新闻查询，不代 FAIR。抽核 Anthropic、Google Pubs、DeepMind、FAIR 四份 CDX 空响应和 Research/FAIR 近邻均不落窗的限制，接受其为受阻而非零历史；Claude 官方发布在本窗前。GLM-130B、ChatGLM-6B 和 ERNIE 的实际响应均为 API 限额，非零。对 [Seed 2023 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)独立加 `x-tt-locale: US/CN` 核四类 (1–4) 各首页：US 为 11/0/0/0、CN 为 0/0/0/0，均无下一页；11 条的前两个北京日标签为 02-20、05-25。证实本窗未出现该现行切片条目，不证明整个 Seed 与其他地区/语言历史。未恢复暂停的 Hunyuan。
- **机构适用性与隔离。** Qwen 04-11、MiMo 2025 只限具名产品线。Moonshot 行的组织注册本身只证明仓路线后建；独立补核[发行人原始披露第 2 页](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)明确称目标实体 2023-04 成立，支持项目级「不适用」，不外推创办者团队的此前工作。DeepSeek、MiniMax 的后建/现有入口未填成历史零。§5 的日期化原件和事件定点恢复条件足以保留外部缺口。

没有可复核的当窗独立新候选，无 §4 采用证据或 Books 写入。V3 结构校验通过；该结果不代替上述实物及语义复核。
