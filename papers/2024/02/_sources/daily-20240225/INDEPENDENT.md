# 独立日级复核 — 2024-02-25 Daily

复核者：Aquinas（非作者）。结论：通过。范围是[实际日报 §§1–6](../../25/README.md)及其[发现记录](DISCOVERY.md)，窗口为北京时间 2024-02-24 自然日，即 UTC `[2024-02-23 16:00, 2024-02-24 16:00)`。

## 候选、版本与 Books

- 复算[主线历史](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-23&until=2024-02-26)原页的 3 组 18 条，按实际合入时间得四个对象；[首批准入回执](INDEPENDENT_FIRST.md)记录各自合入 SHA。#5684 仅将既有 K/V 参数接入 server，默认 f16 不变；是此版接口事实，不是新量化候选。#5699 为 02-24 18:16:04Z，虽在 GitHub 的 02-24 分组，按北京时间排在本窗之外。
- #5676：合入版 256 权重 block 的 `2+64+8+32+4` B 得 3.4375 bpw，不能用于 64 权重分支或整个混合张量配方。对照[原 PR](https://github.com/ggml-org/llama.cpp/pull/5676)图及正文，参照值为 fp16 PPL，所称改进是超额部分，横轴剔除了高位 `output.weight`；Arm NEON 的反向观察只提示后端差别。未运行质量或端到端测试。已看 Ch49 的既有分项验收边界，不需改书。
- #5566：固定版本在加载前走 `bind_to_port()`，底层可创建监听 socket；后移的是 HTTP accept 与处理线程。`IDLE && command == NONE` 与纯 `state == IDLE` 不等价，待装载任务能区分两者；`/health` 消费后者。静态证据不推出端口探针或吞吐保证。Ch42、Ch73 已承载相应约束，仅报告。
- #5690：精确补丁只在既有 Gemma 转换器补写 `general.file_type`；同版 loader 原可根据 tensor 类型推断并标记 `GUESSED`。未改 tensor/量化核，未重导出或跑 logits。保留为兼容性重要修订，不重评分；Ch35 已有制品与消费方独立验收，不动 Books。

## 来源与停止边界

- arXiv 原件：早档和右缘复解析，均为 02-23，378/40/244，662 个唯一且顺序相同的 ID；不是一早一晚两批。本窗另核 DataCite `arxiv.content`、`findable` 及 UTC 登记时间为零，只作可见登记辅助。DeepMind 重登项目的 arXiv 原榜在 02-14，下一版提交在 02-26 UTC；不按重登日期挪窗。未用 Catchup。
- OpenAI 公开 RSS 独立解析 1,441 个日期，本窗零项（Sora 02-15、下条 03-05 UTC）；同期 Research 首项和社区线索不扩大覆盖。Anthropic 边界只到可见 News/Research 快照，Qwen 只到 02-20/03-06 官方博客首项 02-04；不当作机构全站无发布。
- Google 除二月博客及 DeepMind 外，实读 [02-27 07:44 UTC](https://web.archive.org/web/20240227074426id_/https://research.google/pubs/) 和 [12:39 UTC](https://web.archive.org/web/20240227123947id_/https://research.google/pubs/) 普通论文库各 15 条首屏，未见可用于本窗的逐项日期；不是日切片。FAIR 02-23 研究页是精选，论文列表两域在近窗未恢复可定日页；V-JEPA 02-15 官稿仅为具名排除。DeepSeek、Kimi、智谱的实读近档分别是产品索引、产品页、应用容器，不替代同期研究正文；缺项按 §5 定点重开。
- Seed：按[官方接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)分别发 `x-tt-locale: US`、`x-tt-locale: CN`，沿 `next_page_token` 读取至 `has_more=false`。US 论文三个返回为 19/18/10，47 个唯一 ID 按 `PublishDate` 换算北京时间，本窗零；相邻 ID 21、26 为 02-23 MegaScale 与 03-02 SDXL-Lightning，只是目录日期。CN 论文没有返回实体。技术博客 `article_type=2` 两 locale 各只见两篇且均窗外，各自公布总数 31/43。未返回实体不能用分页结束或计数字段补成已读。
- ERNIE 仅核到 2024 官方更新条目的 02-05/27 邻接；另一个 02-24 实为 2025。MiniMax 末页五条最早 2024-10-23，不推早期覆盖。小米的历史不适用只限 MiMo 项目；腾讯混元是用户暂停，未查，既不属历史不适用也不计入外部档案缺口。

14 个每日来源及 1 个实际触发来源均按自身边界记录。外部保留项不支持候选、Books 或无遗漏断言。仅写日级复核投影与本回执，未写共享文件。
