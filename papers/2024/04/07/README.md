# Daily Research — 2024-04-07

**规范：** V3
**窗口：** 2024-04-06 ～ 2024-04-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:50:44+08:00

## 1. 结论

本窗收录并审阅了 1 个工程家族：llama.cpp 把服务端 token 用量带到流式结束响应，并让客户端基准用首个 SSE 事件切开两个计时段。原基准把 prompt token 数标成速率，并用总 token 数除以整体请求时间作为生成速率；新口径不再混用，但首事件耗时仍不是内核 Prefill 时间，也不一定是首个文本 token。改动改变的是测量，不是推理执行；现有 Books 已覆盖这一边界，无需改书。

北京时间周六没有 arXiv 常规公告。具名的 “04-06” 论文线索回核为提交日期，未纳入本窗。独立复核通过；机构历史目录的外部缺口单独隔离（§5），不能推导这些机构当日无发布。

## 2. 来源覆盖

原始字段、筛选理由和停止位置见[发现记录](../_sources/daily-20240407/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及[官方 RSS](https://openai.com/news/rss.xml)，`pubDate` 转北京时间；04-05 Klarna 与 04-14 日本办公室公告间无 RSS 条目。 | 已检查 | RSS 不作全站历史备份。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[新闻归档](https://www.anthropic.com/news?subjects=alignment)及 04-02 原始可靠性文章只核日期；限 04-05～04-08 的主线标题补检未见当日技术发布。 | 已检查 | 只覆盖可见归档和有界属域查询。 |
| SRC-GOOGLE-AI | [DeepMind 历史新闻 p9](https://deepmind.google/blog/page/9/)的 3 月 SIMA／4 月 AI 助手研究，以及 Google Research [3 月](https://research.google/blog/2024/03/)、[4 月](https://research.google/blog/2024/04/)档至 04-09 最早条目；[论文入口](https://research.google/pubs/)限本窗主题线索。 | 已检查 | 不把选载新闻当机构论文全集。 |
| SRC-META-AI | [FAIR 研究](https://ai.meta.com/research/)及 [Blog 历史切片](https://ai.meta.com/blog/?page=8)，03-20 SceneScript 与 04-11 OpenEQA 夹核；另核 MTIA 原文日期 04-10。 | 已检查 | 无当窗具名技术发布。 |
| SRC-QWEN | [官方 Blog p8](https://qwenlm.github.io/blog/page/8/)，回查 04-02 [Qwen1.5-32B 原文](https://qwenlm.github.io/blog/qwen1.5-32b/)；base、chat 官方工件史核对本窗。 | 已检查 | 正文与权重更新按不同事件处理。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新日志](https://api-docs.deepseek.com/updates/)及 VL/V2 具名原始资料作前后边界，未恢复当日公告段。 | 受阻 | 缺涵盖 04-06 的官方技术档。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)可见旧端未到 04-06；从[官方组织](https://github.com/MoonshotAI)作早期长上下文、API 技术线索补查。 | 受阻 | 缺涵盖当日的平台研究档。 |
| SRC-TENCENT-HUNYUAN | 依既有授权暂停；未访问其站、仓或等价入口。 | 受阻 | 须明确恢复授权。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、“全部”目录、[发布说明](https://docs.z.ai/release-notes/new-released)及 GLM-4、CogView3 具名边界。 | 受阻 | 现行历史段不能恢复 04-06。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)与官方 2024 API；论文 token 0/20/40、博客 0/20 查至 `has_more=false`；可见 49 条按 `PublishDate` 转北京均非 04-06。 | 受阻 | API 实返论文 47/52、博客 2/31，差额日期未知。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方仓](https://github.com/PaddlePaddle/ERNIE)和季度原始披露作为有界线索，现行入口未回溯到本日。 | 受阻 | 缺逐日技术目录；季度结果不能替代。 |
| SRC-XIAOMI-MIMO | [官方站](https://mimo.xiaomi.com/)、[MiMo 首代仓](https://github.com/XiaomiMiMo/MiMo)与 2025-05 技术报告共同定界。 | 不适用 | 本窗尚无此来源世代。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)博客、[组织](https://github.com/MiniMax-AI)和 [Agent 技术博客](https://agent.minimax.io/docs/techblog)，以 04-17 abab6.5 官方页作窗外线索。 | 受阻 | 缺当日技术归档。 |
| SRC-ARXIV | [日程](https://info.arxiv.org/help/availability.html)，以 [04-05](https://web.archive.org/web/20240405043353id_/https://arxiv.org/list/cs/new) / [04-08](https://web.archive.org/web/20240408225509id_/https://arxiv.org/list/cs/new) 原榜夹核；两侧是北京时间日程对应的公开批。 | 已检查 | 只判常规公告批；不用邻日列表代替本窗。 |
| SRC-LLAMA-CPP | 具名触发：流式计时纠错、格式及测试变动。只核 [历史提交切片](https://github.com/ggml-org/llama.cpp/commits?after=22f281aa16f44d8f6ec2c180a0685ff27e04e714+804)中 #6495、#6472、#6500、#6504，并定点核 #6464 的窗外时间。 | 已检查 | 无其他被触发的工程范围。 |
| 补检：[Hugging Face](https://huggingface.co/) | 由限定日期的具名线索回查精确 Hub 快照；BLOOM 序列化转换、Model Stock 合并和 Text-to-SQL adapter 未通过贡献门槛；论文索引日期不作公开日。 | 已检查 | 仅检查具名事件，不扫平台；不计为 arXiv 覆盖。 |

其余按需源未出现需核的当窗触发；未扫描每周来源，未使用 Catchup，未访问暂停的 OpenReview 路径或等价入口。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #6495：流式统计与 benchmark 时间口径](https://github.com/ggml-org/llama.cpp/pull/6495) | 2024-04-06 | 非流式整段不能区分两段速率 → 用 SSE 事件与结束用量切分客户端计量 → 重建同口径基线，不能沿用旧数值。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md#ttft-不等于-prefill-kernel-time)、`PLATFORM-TRACE` [Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md#span-的最小语义) |

## 4. 证据与知识整合

### [llama.cpp #6495：流式统计与 benchmark 时间口径](https://github.com/ggml-org/llama.cpp/pull/6495)

看最终合入 [`75cd4c7` 差分](https://github.com/ggml-org/llama.cpp/commit/75cd4c77292034ecec587ecb401366f57338f7c0.patch)而非 PR 早期方案。旧客户端等非流式响应结束，图表把 `prompt_tokens` 的数量标为 `tk/s`，`tokens_second` 则以 `total_tokens` 除整个 HTTP 响应时间。新 [`script.js` L98–145](https://github.com/ggml-org/llama.cpp/blob/75cd4c77292034ecec587ecb401366f57338f7c0/examples/server/bench/script.js#L98-L145)改发 `stream:true`：从调用开始到首 SSE 事件，用末端计数中的 `prompt_tokens` 算客户端 prompt 速率；从首事件到流返回，以 `completion_tokens` 算生成速率，跳过零生成或非正时长。[`utils.hpp` L565–581](https://github.com/ggml-org/llama.cpp/blob/75cd4c77292034ecec587ecb401366f57338f7c0/examples/server/utils.hpp#L565-L581)在非空 `finish_reason` 的 chunk 加 `usage`，两个计数来自 `tokens_evaluated` 和 `tokens_predicted`。

新老结果不能直接比较：输运从非流式换到 SSE，工作流同时将 p90 改为 p95，且移除旧的总 pp/tg 展示。首事件计时含客户端、网络与排队，代码在解码事件内容前即记时；不能当作 Prefill kernel 时间或保证首文本 token 已交付。客户端按 HTTP 200 检查成功、计数起始为 0，因此未收到 `usage` 不能解释为零 prompt、零成本；生产使用需单独核验终止事件和 accounting 传播。CI 改用 SSE 扩展构建，发布差分没有保持计时定义、负载和工具链不变的对照；这里只确认实现与口径变化，不采纳吞吐收益，未运行基准。

已有覆盖：Ch43 的“TTFT 不等于 Prefill Kernel Time”已分列排队、执行、采样和首流式交付；Ch69 在“Span 的最小语义”已有 transport/revision 绑定的 usage 与终止状态传播，并要求字段缺失保留 unknown。合入让既有原则在一个基准里可观察，没有超出这两个段落的长期命题，保留报告而不改书。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。没有尚可执行的窗内待办。

- **隔离的外部来源**：只按北京时间 2024-04-06 定点重开 [DeepSeek 更新](https://api-docs.deepseek.com/updates/)、[Kimi Blog](https://platform.kimi.com/blog)、[Z.ai Research](https://www.zhipuai.cn/zh/research)、[ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)和 [MiniMax Blog](https://www.minimax.io/blog)。缺各自当日可定界的官方技术历史目录，现存索引、邻日工件或季度披露不能证明覆盖。取得带原始日期的当日目录捕获、作者/机构正文或对应公开的版本归档后，仅重开 §2 对应行；未将缺失记录计为排除、候选或净覆盖。
- **Seed 分页差额**：[官方论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)缺 5 条、[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true)缺 29 条的身份和公开日期。恢复覆盖该差额的官方分页原件或具名当日正文后，只复核缺失切片，不重筛 49 条可见记录。
- **授权保留**：腾讯混元与具名暂停的 OpenReview 路径 `FDruZlKWUb`（含等价入口）只有取得明确恢复授权才重开；不计作已覆盖。

窗外转接：`2404.04633v1` 归 arXiv 04-09 公告，仅供其对应日期定点发现，与本窗验收无关。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

复核 14 个每日入口、按需触发、非 arXiv 具名原件和周末相邻公告。#6495 的合入时点及最后代码差分支持流式计时和用量口径纠错，未转成内核计时或实际吞吐收益；对照 Ch43、Ch69 的实质覆盖，不需修改 Books。按层抽核 arXiv 提交/公告差、Qwen 卡时区、序列化/转换工件和工程合入周边的参数、测试、元数据变更，未凭版本号重收。只确认本窗没有常规 CS 公告，不用它证明其他渠道没发。V3、链接和空白检查通过，机构缺档与暂停来源仍隔离。
