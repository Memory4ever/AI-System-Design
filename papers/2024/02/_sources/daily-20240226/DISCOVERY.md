# 发现记录 — 2024-02-26 Daily

- 接力 `ASD-DAILY-2024-0102-RELAY`；本日重新加载合同及 ROADMAP，无既有报告。来源窗 2024-02-25 北京时间（UTC 02-24 16:00～02-25 16:00，不含末端）；核查时点 2026-12-03T13:39:28+08:00。混元暂停，无 Catchup。

## arXiv：本日观测的是旧公告

读取共享原件 `/private/tmp/asd240102-boards/20240225-20240225020011.html` 不重下；[回放 UTC 02:00:11](https://web.archive.org/web/20240225020011id_/https://arxiv.org/list/cs/new)，CDX digest `OGPZIAMYMRXAROQXVY6FJJO4O5USQP7O`，实文件 SHA-256 `4977c9b17305dc96a0e5bf4deff06c71c3451c3cf5c581aa4cfd5ef267436f1f`。H1 `Computer Science`、H2 `New submissions`；New/Cross/Replace 三个 h3 均是 `Fri, 23 Feb 24`，378/40/244，单页 662。无 02-25 当窗三段，把旧榜作为日前位置证据，不重复候选筛选。[本窗 DOI 登记](https://api.datacite.org/dois?query=registered%3A%5B2024-02-24T16%3A00%3A00.000Z%20TO%202024-02-25T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=5) `total=0,totalPages=0,page=1`；[同期日程](https://github.com/arXiv/arxiv-docs/blob/13add154e884df8501b38a929340c452660dac29/source/help/availability.md#L10-L43)无相应常规批次，周日美东 20:00 是北京时间次日。旧 DOI 的修订不能用登记统计断为零。

## 端侧推理按需入口与首批

[官方主线提交页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-24&until=2024-02-26)响应 25 条，`payload.commitsRefRoute.commitGroups` 序列的 `committedDate` 首尾 UTC 02-26 22:15:48 与 02-24 11:28:55；穿过窗首尾。将含 offset 的时间转换后剩 7 条，止于该页，不搜开发支线。

| 主线事件 | 首批判断 |
| --- | --- |
| [#5699](https://github.com/ggml-org/llama.cpp/commit/9e359a4f47c1b2dceb99e29706c9f7403d32ab5e) | **拟入选纠错**：UTC 02-24 18:16:04（北京 02-25 02:16），[精确 patch](https://github.com/ggml-org/llama.cpp/commit/9e359a4f47c1b2dceb99e29706c9f7403d32ab5e.patch) 对单个处理 embedding 的 slot 从退出整轮扫描改为继续其他 slot，有组合任务测试。应区分某 slot 完成即退出与同轮服务其他请求；未跑测试，不给总体并发公平性/SLO 保证。 |
| [#5708](https://github.com/ggml-org/llama.cpp/commit/d52d7819b8ced70c642a88a59da8c78208dc58ec) | 同一家族候选，UTC 02-25 12:49:43；[精确 patch](https://github.com/ggml-org/llama.cpp/commit/d52d7819b8ced70c642a88a59da8c78208dc58ec.patch)按 prompt/预测阶段累积计数、抓取时取汇总，并以可选接口对外发布；须核抓取与任务队列及 bucket 生命周期，观测非高并发实测。仅合法聚合监控，不扩展接口探测。 |
| [#5700](https://github.com/ggml-org/llama.cpp/commit/930b1780269a69948d106e2d1b838ab7661f679a) | UTC 02-25 12:50:32；统一日志格式选项，主题不等新增归因方法，留作版本上下文/排除。 |
| [#5702](https://github.com/ggml-org/llama.cpp/commit/12894088170f62e4cad4f8d6a3043c185b414bab) / [#5703](https://github.com/ggml-org/llama.cpp/commit/69917dfa55674c608360638bb4d6a12a315e2810) | UTC 02-25 10:53:11 / 09:54:04；分别是 Android ABI 编译和 StableLM 配置转换纠错信号，待非作者合看精确证据，不直记“无意义常规修复”或通用性能发现。 |
| [#5618](https://github.com/ggml-org/llama.cpp/commit/7d548a1827f6fc6aece6db74c9d112da42c40d68) / [#5697](https://github.com/ggml-org/llama.cpp/commit/ab336a9d5e5352ecdcdf4c12d2d54cf4ef82ce31) | UI 链接加入文档和 enum 命名整理，作为代表排除，不作调度机制。 |

[#5691 k-shift/整理 KV](https://github.com/ggml-org/llama.cpp/commit/bf08e00643fd529f748f0a858fd79f3061e3fa18)尽管展示 Feb 25，`committedDate=2024-02-25T22:12:24+02:00` 实为北京时间 02-26，留真实日处理。只为日期边界检查。

## 机构定点

当窗官方域首批按 `"February 25, 2024"` / `"2024-02-25"` 加模型、训练、推理、位置表示等词，邻近检查限 02-23～02-28。[DeepMind FLT 目录](https://deepmind.google/research/publications/49969/)标 02-25，该项目 [2302.01925](https://arxiv.org/abs/2302.01925) arXiv 历史首版为 2023-02；[AISTATS 出版方卷](https://proceedings.mlr.press/v238/)记 2024-04-18 出版，不凭中间目录日期再收入。[OpenAI 社区使用讨论](https://community.openai.com/t/threads-page-not-working-turning-blank/653338)仅个例，不写作官方系统研究或复现。

## 续跑：机构原件和停止位置

- 按官方切片：OpenAI News RSS 的 1,441 项有效日期经北京时间换算，本窗 0，邻接 02-15/03-05。Anthropic 02-25 快照请求未返回可用对象，实读 [02-14 News](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news)与 [03-02 Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)，最晚可见 Research 01-14；没有当窗同目录完整切片。Google 的官方二月博客末条 02-22，DeepMind 第 6 页夹在 02-24 与 02-26 的当日目录只见 FLT；另读 [02-27 普通论文库回放](https://web.archive.org/web/20240227074426id_/https://research.google/pubs/)，页面正文实际可读（解压后 197,073 B），首屏不带可限定当天的逐项日期。Meta [02-23 Research](https://web.archive.org/web/20240223003648id_/https://ai.meta.com/research/)为精选页（210,476 B），未获得可定日本日总表；旧 V-JEPA 官稿属于已知窗外，不重复读实验。
- Qwen [02-20](https://web.archive.org/web/20240220050852id_/https://qwenlm.github.io/blog/)和 [03-06](https://web.archive.org/web/20240306134117id_/https://qwenlm.github.io/blog/)为可见官方博客，首篇均 02-04。DeepSeek [02-22 主站](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)是 20,418 B 的产品主站，不是同期论文目录；智谱 Research 近档返回 2026，早期[主站回放](https://web.archive.org/web/20240223164144id_/https://www.zhipuai.cn/)只有应用容器。按窗口询问 DeepSeek-Math 与 ChatGLM3 的 GitHub 官方单仓 API 均 403，停止，不把它们写成空列表，不换凭证或通道规避。Kimi 官方 Blog 原文可读且有日期卡片，最早 2024-05-29、最晚 2025-11-07，未覆盖 02-25；同期主站只是产品入口。MiniMax 中文 API 末页实际五项、`hasMore=false`，最早 2024-10-23；近窗 Archive 只指向 2026 的网页，不替补本窗。
- Seed 论文公开接口限年份 2024、`article_type=1`，依网页语种头 `x-tt-locale: US` 和 `0→20→40` 至 `has_more=false` 解析 47 个实际唯一 ID（19/18/10；声明总数 52）；毫秒时间按北京时间 02-25 为零，邻接 `21`/`26` 为 02-23/03-02。中文论文响应未返实体，两 locale 的 2024 技术博客过滤只各可见两项，均不在窗。保留未返回实体和非目录发布的实际限制，目录日期不作论文首公开。Baidu 官方千帆变更表 2024 二月见 02-05/02-27 邻接，未覆盖独立技术博客。小米 MiMo 历史不适用。腾讯混元经用户暂停，不查。
- 实际触发仅端侧推理 llama.cpp。其独立首批已看 [7 条原始补丁与日期](INDEPENDENT_FIRST.md)：作者采用实际主线修订事件日期，不用 PR 发起日期改动既有候选。#5708 并发唤醒与观测不是 #5699 slot 循环的第二记分；#5703 和 #5702 均按具体兼容性审阅。#5700 的日志字段、#5697 的符号迁移、#5618 的 README 链接保留实际排除理由。留待同一非作者核对日报落地和 Books。
