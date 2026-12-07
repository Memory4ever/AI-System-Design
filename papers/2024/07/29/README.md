# Daily Research — 2024-07-29

**规范：** V3
**窗口：** 2024-07-28 ～ 2024-07-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:11:00+08:00

## 1. 结论

本窗没有进入审阅的材料家族（候选 0，证据审阅 0，Books 改动 0）。arXiv 周日没有新常规公告批次；机构入口和具名补查另有实际命中，但未发现符合门槛的当窗贡献。例如 Llama 3.1 GGUF 当日确有新构建，构建引入的上游 RoPE 适配此前一天已发布，不能把重打包记为新机制；ByteCheckpoint 的近窗索引命中不是当日正文公开。

此结论限于下列有界检查，档案缺口与用户暂停范围都未计为无命中。[原始入口、日期和筛选记录](../_sources/daily-20240729/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 的北京时间 07-25 SearchGPT 至 08-06 Structured Outputs 之间无 07-28 条目 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[解释性发布卡](https://www.anthropic.com/research/team/interpretability) 和官方新闻的当窗补查；Circuits Updates 的原条日期标 07-31，不是整月标题所含日期 | 受阻 | 未恢复 07-28 的历史目录；已查切片无当窗原件 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/blog/page/9/) 07-19 ICML 预告至 07-31 Gemma Scope 区间；[Google Research 7 月目录](https://research.google/blog/2024/07/) 的最近发布到 07-26，另查 Publications 主线定点题域和 ICML 日程，无当窗事件 | 已检查 | 无 |
| SRC-META-AI | [FAIR Publications 第 14 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14) 07-24 至 07-29 区间；Llama 3.1 为 07-23，SAM 2 的 [07-29 美国日期公告](https://about.fb.com/news/2024/07/our-new-ai-model-can-segment-video/) 换算为 BJT 07-30 | 已检查 | 无 |
| SRC-QWEN | [Qwen RSS](https://qwenlm.github.io/blog/index.xml) 06-07 至 08-08 无中间条目；[Qwen-Agent](https://github.com/QwenLM/Qwen-Agent/releases) 相邻 v0.0.6 和 v0.0.7 亦在窗外 | 已检查 | 无 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/) 07-24/25 至 08-02；官方项目目录 7 月创建切片及 ESFT 身份定点检查，无当窗新发布 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi 发布日志](https://platform.kimi.com/blog/posts/changelog) 07-10 至 07-31 相邻段、MoonshotAI GitHub 44 项日期筛选；MoonPalace 创建和发布皆在窗外 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 用户暂停该来源及不可分割材料，未访问 | 受阻 | 授权暂停，见 §5 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首查后补官方旧新闻第 3 页、GLM-4 与 CogVideo 当窗提交/版本入口 | 受阻 | 当日 Research 历史目录未恢复 |
| SRC-BYTEDANCE-SEED | [论文与博客 2024 接口](../_sources/daily-20240729/DISCOVERY.md#每日来源查询与停止点) 游标 0/20/40 及官网日期题域补查；ByteCheckpoint 为窗外 | 受阻 | 论文 US 只回 47/52 条、CN 为空；现存 Blog 没有当日页 |
| SRC-BAIDU-ERNIE | [千帆历史发布记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年 07-25、26、31 日相邻段及 ERNIE 版本入口；同页 07-28 条目异年 | 受阻 | 服务段不能代替当日 ERNIE 技术档 |
| SRC-XIAOMI-MIMO | [首个 MiMo](https://github.com/XiaomiMiMo/MiMo) 属 2025 年 4 月，GitHub 研究组织创于同月 | 不适用 | 无 |
| SRC-MINIMAX | 英/中文 Blog、Agent Blog 结合官方域名历史日期查漏；对照 2024-08-31 视频模型、2025 年 1 月的 GitHub 组织与 MiniMax-01 | 受阻 | 未恢复本窗历史技术档 |
| SRC-ARXIV | [聚合公告及精确窗口 DataCite 原件](../_sources/daily-20240729/DISCOVERY.md)；周日回放继续显示 07-26 榜，没有新的常规公告批次，不将旧榜逐篇重扫 | 已检查 | 无 |
| SRC-OPENREVIEW | ICML 主会正式放卷 07-08，工作坊在维也纳当地 07-26 至 07-27，部分时段跨入 BJT 07-28，但没有论文新公开的已知触发 | 未触发 | 无 |
| SRC-LLAMA-CPP | 由具名 artifact 追溯 [b3472](https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/b3472) 和相关 Llama 3.1 RoPE 变更；均在 BJT 07-27；不扩扫每次构建 | 已检查 | 无 |
| 补检：[Hugging Face](https://huggingface.co/) | 只复核具名 GGUF、Hermes 3 8B 两条线索的精确仓版本及对照来源，不扩大至模型榜或全站扫描 | 已检查 | 无 |
| 表外：[CyberGuardian](https://github.com/unibuc-cs/CyberGuardian) | 定点核两次本窗提交均只改 README；正式论文与文档提交不是同一事件，未发现安全设计变化 | 已检查 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无候选。[代表性排除项与当窗实物](../_sources/daily-20240729/DISCOVERY.md#按需与具名筛选)。

## 4. 证据与知识整合

无入选材料，无 Books 写入。精确原始证据只用于核对覆盖和关闭误归属或不足准入的条目，不证明推理收益、训练效果或安全属性。

## 5. 缺口与下一步

本窗终态保留项：

- Anthropic、Z.ai、Seed、ERNIE 和 MiniMax 有 §2 的具体缺页/档案限制；在取得覆盖 07-28 的官方目录、回包未显示的分页或具名带日期技术稿时，只重开受影响来源。相邻服务、模型和版本条目都不作覆盖完整的替代。
- 用户暂停的腾讯混元来源及不可分割材料、指定 OpenReview 记录及替代路径维持未检查；只在用户明确解除相应暂停后定点重开，不用于正面证据、Books 或无遗漏断言。AI for Science 继续按 ROADMAP 排除。

窗外线索（不阻塞本窗）：llama.cpp Llama 3.1 RoPE 适配的集成发布属 BJT 07-27；SAM 2 的 [原厂商公告](https://about.fb.com/news/2024/07/our-new-ai-model-can-segment-video/)元数据 `2024-07-29T22:45:28Z` 落 BJT 07-30；ByteCheckpoint 的 arXiv v1 公告亦属 07-30。在相应日期按源家族和事件类型去重后处理，不在本报告先占候选。

## 6. 复核

复核者：`/root`（非报告作者）。
结论：通过

复核 14 个日源的实际入口和停止点、原榜/登记的周日边界及 5 类具名排除（模型重建、薄卡、技术文档变更、会期和出版相混、临界论文日期）。确认没有把 23 次仓提交计为候选，且窗内重打包不重计前日的 RoPE 实现。补正 SAM 2 的北京时间以及五组历史目录限制，未把缺文档推成技术或覆盖结论。核实候选为空、无 Books 更改；未对旧榜、暂停来源和厂商实验再跑一轮。V3、报告本地链接和 diff 空白检查通过。
