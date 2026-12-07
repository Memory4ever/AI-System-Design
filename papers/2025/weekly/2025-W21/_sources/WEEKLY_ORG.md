# 2025-W21 · 周级机构来源与停点

北京时间 2025-05-18～05-24，2026-12-02 本次读取。只复查有日期的现行官方序列、跨窗最近的相邻正式发布与本窗具体成果。[Daily 复用](./DAILY_REUSE.md)负责每日原入口与 Stop。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-MISTRAL | [官方 News](https://mistral.ai/news/?categories=research) 05-07 Medium 3、05-21 Devstral、05-27 Agents API 两侧夹住窗口，打开本窗作者公告与卡 | 已检查 | 05-21 Devstral 仅采具名权重、脚手架和厂商对照 |
| SRC-AI2 | [Research 第 73～81 条](https://allenai.org/research?o=72) 06-03 CBS→04-28 Atlantes，另核 [Papers](https://allenai.org/papers) 精选入口、[五月通讯](https://allenai.org/newsletters/2025-05-newsletter) 与 [OLMo 2 1B 05-01 版本](https://docs.allenai.org/release_notes/olmo-release-notes) | 受阻 | 新闻切片已查，尚缺可校验五月日期的完整主题论文档案或具名原稿 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 最早 05-29 Kontext，[Blog](https://bfl.ai/blog) 05-29 到 01-16 相邻卡夹住窗口 | 已检查 | 只证当时可见官方日期序列 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 历史序列 05-28 VLAs that Train Fast 与 04-22 π0.5 相邻。HTTP 429 后从官方网页检索读取日期卡 | 已检查 | 限官方博客已发布条目 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 09-16 Bigger and Better Worlds 与 2024-12-02 Generating Worlds 相邻，同时核访谈分栏 | 已检查 | 只授栏目公开日期与范围 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 可见三条，05 月两侧最近为 07-03 与 2024-09-04 | 已检查 | 官方条目无本窗技术原文线索 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [News](https://reflection.ai/news) 现行日期卡止于窗后，结合 [W19 已核官方加载边界](../../2025-W19/README.md#2-来源覆盖) | 受阻 | 需能覆盖该周的同期机构目录或带日具名原件 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 机构启动为 2026-03-10 | 不适用 | 窗口早于机构公开发布入口 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 8 项止 09-10，[News](https://thinkingmachines.ai/news/) 现行最早 10-01 | 受阻 | 两个目录末项皆晚于窗口，需同期技术目录或具名原稿 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 06-23 SYNTHETIC-2→05-20 Prime PCCL→05-11 INTELLECT-2。打开 PCCL 代码、公告与 exact v1 报告 | 已检查 | 首发与随后的 arXiv 正文合为同一新集体通信家族 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 05-26 附近条目→05-19 MUFG 同族英日公告→05-12 CTM；核本窗公告为合作，不披露模型或运行机制 | 已检查 | 05-19 合作关闭，无技术候选 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 最早 2026-05 机构公开，结合 [W19 检查](../../2025-W19/README.md#2-来源覆盖) | 不适用 | 目标周早于机构正式研究入口 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 最早 2025-12-01 介绍，[Publications](https://www.mindlab.im/publications) 末项 2026 年 | 不适用 | 目标周早于机构正式研究入口 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 04-21 MAGI-1 与后续 2026 研究相邻，[MagiAttention 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 五条，05-13 v1.0.1 到窗后 2026 条目 | 已检查 | 命名相似的晚到正文另按其实际家族和日期 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 121 个日期止 2025-09-30，[EverOS Releases 第 3 页](https://github.com/EverMind-AI/EverOS/releases?page=3) 末项 2026-06-06 | 受阻 | 需同期历史目录或作者原件，不由当下文章倒推本窗 |
| SRC-METR | [Research](https://metr.org/research/) 06-05 Reward Hacking 与 04-16 o3/o4-mini 相邻，[Blog](https://metr.org/blog/) 06-27 Risk Transparency 和 03-15 OSTP 跨窗 | 已检查 | 只授已检查的日期卡和相关主题 |

## Mistral Devstral

官方公告 05-21，模型卡原历史 commit `887d1e7cade0` 为 UTC `2025-05-21T14:56:45Z`，支持同一北京时间日期的卡版本。模型为 Mistral Small 3.1 的专门适配，移除 vision encoder 并保留 128K 声明上限。精确 2505 模型卡 Table 以 OpenHands 运行同一 SWE-bench Verified 给 Devstral 46.8%。同一 scaffold 的其他模型与不同 scaffold 的总榜分开，研发方的 compare 支持可部署模型＋harness 的边界。量化、真实上下文占用和设备响应未披露可比对照，保留不运行作者代码及任意任务程序安全性的范围。`2+1+2=5`，标准，具体开放配置仅报告，既有系统设计把模型、可执行环境及 evaluator 分开。 [公告](https://mistral.ai/news/devstral/) · [同期模型卡](https://huggingface.co/mistralai/Devstral-Small-2505/blob/887d1e7cade0/README.md) · [卡历史](https://huggingface.co/api/models/mistralai/Devstral-Small-2505/commits/main)

## Prime PCCL

05-20 作者公告。论文 `2505.14065v1` 后续作为同一家族的设计与实测正文，区别于 W18 另一 PCCL 缩写。§2.3～2.6 的 coordinator 分开注册、正式接纳、共享状态同步、按 tag 的 collective 进度。从已接纳成员批准变更，失败可取消本轮并由应用调整参与者重试。§3.3.1 以已有训练成员对上一轮尚未消费的 outer update 保持发布权，用两次同步解决新成员漏过的进度。新成员人数更大时，普通 popular hash 会选择错误版本。此处同一 communicator 的成员重配置与在途 collective 的边界取 prose 限定，Algorithm 4 对第二次同步与下一轮 async launch 的印式顺序不用于一般执行证明。§2.6.1 的约八小时 CI 反复启动/杀死 peer 是受测环境的协议压力。§6 WAN 字节吞吐取决于实际多条 TCP 连接、节点、链路和量化，无法作为统一到账训练吞吐或生产故障保证。`2+2+3=7` 深入。Ch36 只整合成员加入、两次同步和旧状态写权限，独立写后已通过。 [首发](https://www.primeintellect.ai/blog/pccl) · [论文 exact v1](https://arxiv.org/html/2505.14065v1) · [作者项目](https://github.com/PrimeIntellect-ai/pccl) · [书稿](../../../../../books/part-04-training-system/36-distributed-training.md#跨地域电力约束会把全局同步改成层级且有陈旧度的聚合)

## Microsoft NLWeb

旧稿地址由官方 Microsoft Source 重新定位。05-19 的发稿及 Microsoft Build 官方总公告同日，采用作者给出的公开日。首发的具体部署选择是在站点的 Schema.org/RSS 上同时给人提供自然语言界面，并为机器提供站点自己启用的 MCP `ask` 入口。站点自身的发布选择仍决定这里能查询什么。当前 NLWeb `main` 仅支持实现存在，近期规格中的 A2A、异步 promise 或 action 模式不倒写为 05-19 的特性。以 Proof of Concept 为限，实际认证、文档权限传播、可信网页与结果准确率均缺生产对照。`2+1+2=5`，标准，仅报告部署模式。 [作者首发](https://news.microsoft.com/source/features/company-news/introducing-nlweb-bringing-conversational-interfaces-directly-to-the-web/) · [Build 总公告](https://blogs.microsoft.com/blog/2025/05/19/microsoft-build-2025-the-age-of-ai-agents-and-building-the-open-agentic-web/) · [当前作者实现](https://github.com/nlweb-ai/NLWeb)

## API 与模型发布的家族分界

Anthropic 原稿的 agent capabilities 为 05-22 的日期级公告，主题是 API 上代码执行、远端 MCP 连接职责、按 file ID 复用上传物、长提示缓存。从原 Daily 已审的 [Claude 4 定时发布](../../../05/24/README.md#introducing-claude-4)援引同次产品发布，保留 API/安全功能作为同周事实，不把未独立锁公开日的网页当另一日首发，已知 CLI、接口或模型机制也不重计。OpenAI `openai-python` v1.80.0 `2025-05-21T16:40:09Z` 对应 BJT 05-22，tagged `ToolParam` 支持 scoped allowlist 与按工具的审批选择，[^approval]为当日已独立通过的 Responses API 公开公告提供接口旁证。并行 schema 另属产品版本事实，日期仍沿 Daily 的 changelog 与上架边界。 [Anthropic 具名 API 说明](https://www.anthropic.com/news/agent-capabilities-api) · [OpenAI SDK 1.80.0](https://github.com/openai/openai-python/releases/tag/v1.80.0) · [OpenAI 原 Daily](../../../05/23/README.md#responses-api开发者社区功能公告)

[^approval]: 只采用接口的审批归属和可信边界，不采用调用不受信任外部工具的运行流程。
