# 独立复核回执：2024-02-26 Daily

- 复核者：Codex 续班对话，非作者。复核日期：2026-12-03，北京时间。投影：[02-26 README](../../26/README.md)。报告日与标题均为 2024-02-26，来源日为北京时间 2024-02-25。
- 结论：通过；范围包括来源停止点、四项证据和 Books 处置。主题覆盖限来源清单当日切片，不是外部目录完整性证明。

## 来源与排除

- 复用[先行独审](INDEPENDENT_FIRST.md)：官方主线 25 条中 7 条在窗，精确补丁 7/7；常规排除按日志格式、公开枚举命名、UI 链接分三层，各核一项。四个纠错提交均进入证据。#5699 的合入是本日的纠错事件，前一报告只在窗外注明该版本、没有重复入选；#5691 仍为窗外。原榜三段同为 02-23，378/40/244 共 662；不重筛旧榜，也不把 DOI 登记零当旧 DOI 修订零。DeepMind FLT 再索引、OpenAI 社区报告两项原排除仍成立。
- [OpenAI RSS](https://openai.com/news/rss.xml)重新解析 1,441 条有效日期：按北京时间在窗 0，两侧 02-15/03-05。重开 [Anthropic 02-29 News](https://web.archive.org/web/20240229121208id_/https://www.anthropic.com/news)和 [03-02 Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)，可见最近研究为 01-14；Wayback 以 02-25 查询 Research 仍给 03-02，不是当窗原件。Google 二月博客止 02-22，DeepMind 第 6 页当日只见 FLT；普通 Pubs、Meta FAIR 回放有正文而没有可定日的 02-25 目录。Qwen 两侧博客回放正文均可读，首项仍是 Qwen1.5。
- API 403 保留作旧取得记录，未当无命中。[DeepSeek-Math 公开主线](https://github.com/deepseek-ai/DeepSeek-Math/commits/main/?since=2024-02-24&until=2024-02-26)确实无该近窗提交；02-01～03-14 对照返回 9 条，最后一条是北京时间 02-19 17:05:02。[ChatGLM3 公开主线](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-02-24&until=2024-02-26)实际 9 条，按北京时间夹住当窗的是 02-24 15:35:14 和 02-26 15:46:47，当窗 0。仅关闭两个具名仓的主线检查，不能覆盖机构历史目录。
- [Seed 官网论文目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)读 `ArticleMeta.ArticleID` 和毫秒 `PublishDate`。US 头，正序与反序分别查 0/20/40，也经 47/50 定点核尾部；集合仍为 47，总数元数据 52，02-23 ID 21 和 03-02 ID 26 邻接，已返回部分当窗 0。放大 count=100 仍给下一 token 20；CN 响应无实体。未把剩余实体或未入目录渠道记为零。
- Kimi 可见官方博客最早 05-29，近窗 archive 查询博客只得 2026；MiniMax 中文 API 第 9 页 5 项、`hasMore=false`，末项 10-23。百度千帆 2024 年 2 月真实表格夹住 25 日的是 02-05 两项和 02-27 一项，非研究博客。小米官方披露 MiMo 于 2025-04 首次开源，本窗该项目不适用。其余无法取得的同期档案按 §5 定点恢复；未扩查每周或未触发来源，未查暂停的腾讯混元。

## 证据与 Books

- #5699 的 `return true` 改 `continue` 是当轮 slot 推进，与 #5708 的结果通知无关；Ch46 的 [iteration-level 成员变更](../../../../../books/part-05-inference-system/46-continuous-batching.md#continuous-batching-的直觉)明确区分单请求完成及其他请求推进，适用的长期约束已覆盖，不承诺普遍公平或混合 batch 表现。
- #5708 的共享条件通知更改与阶段采样分别看证据。阶段 bucket 取快照即清除、与进程累计量不同，已有查询复用会改变分段速率口径；抓取测试只验格式和存在 KV 样本。Ch67 的 [指标与工作负载](../../../../../books/part-06-ai-infrastructure/67-monitoring.md#rateerrorsduration-与-saturation)和[采集窗口、重置和开销](../../../../../books/part-06-ai-infrastructure/67-monitoring.md#monitoring-也会改变系统)已有覆盖；线程唤醒属于此版本实现，不以观测章节代证并发正确性。
- #5703 已对照上游配置和转换器版本，分别核实两个架构分派及 rotary/epsilon 元数据映射，不声称闭环 logits 等价。Ch35 的[目标 artifact build 与重新评估](../../../../../books/part-04-training-system/35-checkpoint.md#格式转换与在线交接让目标消费者接收到同一候选)已要求独立验目标配置、tokenizer、表示与运行结果。
- #5702 的结论限于 CMake 目标分支与 FPU 参数；无 NDK/设备实测，不构成 Books 增量。四项均满足受影响范围的静态深证；未运行历史构建、压力测试或服务评测。三项已有覆盖、一项仅报告，无新增书稿写入需要验收。
