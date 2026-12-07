# Daily Research — 2024-03-31

**规范：** V3
**窗口：** 2024-03-30 ～ 2024-03-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:05:05+08:00

## 1. 结论

本窗没有通过贡献筛选的新增材料（0 个候选家族，0 项待证据审阅），无 Books 改动。北京时间周六没有常规 arXiv 公告；这个结论只适用于该发布渠道，不等于没有公开事件。定点补检核到 llama.cpp 的兼容性报告、旧论文的解读和既有模型的第三方权重转换，均未提供足以改变设计判断的新增证据。部分机构未能恢复当窗的官方历史目录，见 §5；不将其计作零命中。

## 2. 来源覆盖

查询、原件停点和代表性排除见[原始发现记录](../_sources/daily-20240331/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [RSS](https://openai.com/news/rss.xml)；核对 03-28 至 04-02 的相邻条目，Voice Engine 原文和 RSS 均归 03-29，本窗未见适用新材料。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 及列到 2024 年的[官方新闻归档](https://www.anthropic.com/news?subjects=alignment)；03-25 到 04-02 的记录跨过本窗，模型、研究和工具方向日期补检无具名新发布。 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind [研究](https://deepmind.google/research/)的 2024 年 3～4 月新闻条目与原页；Google Research [3 月](https://research.google/blog/2024/03/)至[4 月](https://research.google/blog/2024/04/)博客归档及 [Publications](https://research.google/pubs/) 定点补检。本窗未见适用新材料。 | 已检查 | 无 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与[历史 Blog 第 8 页](https://ai.meta.com/blog/?page=8)；从 03-20 SceneScript 到 04-11 OpenEQA 的归档条目及属域补检未见本窗新发布。 | 已检查 | 无 |
| SRC-QWEN | [官方 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)；03-28 Qwen1.5-MoE 与 04-02 Qwen1.5-32B 是相邻发布。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)、[DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL) / [DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2) 与 [API 变更日志](https://api-docs.deepseek.com/updates/)；近窗模型发布与公开更新中未发现本窗候选。 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)可见归档止于 05-29；查[官方 GitHub](https://github.com/MoonshotAI) 及近窗长上下文署名线索，无可确证当窗增量。 | 受阻 | 平台早期技术发布目录/官方归属页缺失，见 §5。 |
| SRC-TENCENT-HUNYUAN | 依用户约束暂停，不访问官方入口、不从镜像恢复。 | 受阻 | 授权边界，见 §5。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[里程碑](https://www.zhipuai.cn/en/about)、[发布说明](https://docs.z.ai/release-notes/new-released)及 GLM-4 官方仓。当前研究目录未回溯到本窗，里程碑 2024 年 GLM-4 节点记 1 月。 | 受阻 | 2024 年 3 月逐日研究目录不可恢复，见 §5。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers)与[组织仓](https://github.com/ByteDance-Seed)；复用原始官方 2024 API 分页定点筛本窗，走完 `has_more`，可见页未命中。 | 受阻 | 论文仅返回 47/52、博客 2/31；其余的当窗状态未知，见 §5。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与[官方仓](https://github.com/PaddlePaddle/ERNIE) 现行入口，补查百度历史披露里的 ERNIE 模型发布；现行入口不覆盖本窗，未找到当窗技术原件。 | 受阻 | 缺覆盖当日的官方技术目录，见 §5。 |
| SRC-XIAOMI-MIMO | [官方项目](https://github.com/XiaomiMiMo/MiMo)于 2025 年 4 月建立；本窗尚无该来源。 | 不适用 | 无 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)博客、[组织仓](https://github.com/MiniMax-AI)及技术博客；现行列表不回到本窗，具名模型原页 abab6.5 日期为 04-17。 | 受阻 | 缺本窗官方研究发布日期索引，见 §5。 |
| SRC-ARXIV | [官方排程](https://info.arxiv.org/help/availability.html)、[03-29 CS 原榜](https://web.archive.org/web/20240329190813id_/https://arxiv.org/list/cs/new)和[04-01 CS 原榜](https://web.archive.org/web/20240402020025id_/https://arxiv.org/list/cs/new)夹核；DataCite 当窗登记查询为零，相邻工作日正对照非空。本窗无常规公开批。 | 已检查 | 无 |
| SRC-LLAMA-CPP | 具名触发，仅核 [#6396](https://github.com/ggml-org/llama.cpp/issues/6396)、[#6394](https://github.com/ggml-org/llama.cpp/discussions/6394)和误标年的[#613](https://github.com/ggml-org/llama.cpp/pull/613)；无入选变更。 | 已检查 | 无 |
| 表外：[Graphcore Research](https://graphcore-research.github.io/2024-03-30-potm/) | 03-30 的 Papers of the Month 原文各节对既有论文作解读，不含新增机制或可单独审阅的实验。 | 已检查 | 无 |
| 表外：[xFormers](https://github.com/facebookresearch/xformers/releases/tag/v0.0.25.post1) | 仅核 `v0.0.25.post1` 的 GitHub 发布与 [PyPI wheel](https://pypi.org/pypi/xformers/0.0.25.post1/json) 的本窗分发；同一版本的既有兼容约束，无新机制或重复候选。 | 已检查 | 无 |
| 补检：[Hugging Face](https://huggingface.co/) | 从限定日期的具名线索回到 Smaug 衍生工件的精确版；无另行发布的机制或评测。只查具名工件，不逐站扫描。 | 已检查 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

没有通过准入的候选家族。其余按需来源无已知实际触发；不扫描周级来源，也不运行 Catchup。

## 4. 证据与知识整合

不重列作者已在窗外公开的 [Jamba](https://www.ai21.com/blog/announcing-jamba/)；其 [arXiv v1](https://arxiv.org/abs/2403.19887v1) 也只在相邻的 04-01 公开榜出现。03-30 的 Marlin 解读不构成新发布：[AutoGPTQ v0.7.0](https://github.com/AutoGPTQ/AutoGPTQ/releases/tag/v0.7.0) 已在 02-16 集成这项 kernel。llama.cpp 的具名入口兼容性问题只支持报告者的局部观测，未见项目确认的比较或当窗修复，不能据此推断通用模型/分词器行为。xFormers 的 wheel 分发落实了既有的 PyTorch 2.2.2 兼容约束，未发现分发时伴随的新增执行语义。没有可供写入 Books 的新增设计结论。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。不以查询未命中替代缺失的当窗官方清单。

- **Moonshot / Z.ai / Seed / ERNIE / MiniMax**：所查平台博客、研究目录或现行工程仓不能枚举其在 2024-03-30 的完整技术公开事件，现有上下界原件只能证明各自发布日期。只有取得对应机构带日期的当窗官方目录快照、发布 feed，或这一天带原文/版本的具名发布时，才在 §2 的该来源行和[发现记录的对应停点](../_sources/daily-20240331/DISCOVERY.md#每日机构入口)定点重开。无需重复检索无具名线索的其他条目。
- **腾讯混元**：保持用户暂停授权，未作该来源覆盖断言；只有用户明确解除暂停后，才只回接本日报 §2 对应行。未发生需访问暂停项的按需触发。

未发现需要立即回填或改动归属的窗外工作，也没有尚可执行的窗内待办。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

核对 14 项每日入口、4 个具名补检入口及其报告边界。三月末相邻原榜与 UTC 转换后的 DataCite 工作日正对照共同支持本窗无常规 arXiv 批次；不推出其他渠道无发布。定点抽核当窗 Graphcore 解读、Marlin 旧 release、xFormers 同版 wheel、llama.cpp #6396/#6394 与 Smaug 衍生工件，各自未满足新增系统贡献门槛；Jamba 按作者原文/原榜分开归属。独审恢复 Seed API 已见游标页并按北京日期复算，确认现有条目无命中、分页缺额仍不得当作零。无当窗候选或 Books 改动。V3、链接和空白检查通过。
