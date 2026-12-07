# Daily Research — 2024-05-06

**规范：** V3
**窗口：** 2024-05-05 ～ 2024-05-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:41:45+08:00

## 1. 结论

北京时间 5 月 5 日没有 arXiv 公告批次。同日五个原始回放仍显示 5 月 3 日批次，后续回放已切换到 5 月 6 日。定点核验未确认当日符合研究合同的机构增量，候选 0，Books 无更新。部分机构的早期记录和 GitHub 查询受限，范围见 §2 和 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [新闻 RSS](https://openai.com/news/rss.xml) 05-01→05-06；[目标窗原新闻](https://web.archive.org/web/20240504185956id_/https://openai.com/news)；[SDK 1.25.2](https://pypi.org/project/openai/1.25.2/) first wheel 属次日 BJT | 已检查 | README 超时示例纠正与分发时间均未产生本窗客户端新接口。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News 05-01 原回放](https://web.archive.org/web/20240501095149id_/https://www.anthropic.com/news)；[API 日志](https://platform.claude.com/docs/en/release-notes/overview) 05-10 起、Python 分发日内 0 | 已检查 | Team/iOS 归北京时间 05-01。News 近点只覆盖原页可见内容。 |
| SRC-GOOGLE-AI | [DeepMind Blog p9](https://deepmind.google/blog/page/9/) 可见 2024-01 至 09，[Google Research](https://research.google/pubs/) 现刊定点；[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 04-18→05-14、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog) 04-09→05-10 | 已检查 | 技术公告目录两侧日期已核，ICLR 2024 汇总标 05-03，未触发已停 OpenReview 身份。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Engineering 5 月](https://engineering.fb.com/2024/05/)、[05-04](https://web.archive.org/web/20240504121153id_/https://ai.meta.com/blog/) 与 [05-09](https://web.archive.org/web/20240509002121id_/https://ai.meta.com/blog/) 原 Blog；Llama3/Recipes 日内 GitHub 主线 0 | 已检查 | 05-04 见 05-02；05-09 目录见 05-02、05-07、05-08。结论限所查目录与主线。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 04-25→05-11、[p8](https://qwenlm.github.io/page/8/) 续向前；Qwen1.5 与 Qwen-VL 指定主线日内查询 0 | 已检查 | 未见所查目录或仓库内目标日的技术变更。 |
| SRC-DEEPSEEK | [模型作者 README](https://github.com/deepseek-ai/DeepSeek-V2#2-news) 05-06 release，[V2 报告 v1](https://arxiv.org/abs/2405.04434v1) 为 05-07 UTC 提交；Coder/MoE/V2 主线日内查询 0 | 已检查 | HF 04-22 为对象创建。正式公开与论文分别落实际日期。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)；[Changelog](https://platform.kimi.com/blog/posts/changelog) 04-30 Tool Calling 至 05-29 Blog，区间无 05-05；Cookbook 与站点日内主线 0 | 已检查 | 已查产品日志与这两路主线，网站现刊不支持全早期研究覆盖。 |
| SRC-TENCENT-HUNYUAN | 继承用户整源停止，无访问 | 受阻 | 等解除或用户提供可使用的原件。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 与 [Release Notes](https://docs.z.ai/release-notes/new-released)；ChatGLM3、CogVideo、GLM-4 目标窗主线查询均 0 | 受阻 | 仓库日界已核；现研究目录起点晚，无同期研究目录正文。 |
| SRC-BYTEDANCE-SEED | [官方目录](https://seed.bytedance.com/en/public_papers) 2024 papers 19/18/10/0、Blog 2/0，计与 API 自报分别 47/52、2/31。五月现见夹口和 StoryDiffusion 同身份已核 | 受阻 | 只确认可见子集，缺余量的同期原目录。 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/) 与 [官方 2024-05 历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)，最早五月项为 05-06 SDK；ERNIE release/v1.5 日内查询 0 | 已检查 | 已核该日志和指定发布分支。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与 [初代模型原件](https://arxiv.org/abs/2505.07608v1)，提交在 2025-05 | 不适用 | 登记的模型研究源在目标窗尚未建立。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog) 早尾 API 各 6/5/0，末项 2025-02／2024-10，[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 更晚 | 受阻 | 早期官方档案不足以覆盖目标月份。 |
| SRC-ARXIV | [05-05 末段原榜](https://web.archive.org/web/20240505154831id_/https://arxiv.org/list/cs/new) 与 [下一批](https://web.archive.org/web/20240506110224id_/https://arxiv.org/list/cs/new)，核 [五份回放、官方日程及两项元数据](../_sources/daily-20240506/SOURCE_EVIDENCE.md#arxiv-公告与日期证据) | 已检查 | 零新批次只适用于日内 arXiv 公告。 |

## 3. 候选与判断

本窗没有达到准入及日期要求的材料。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有需进入审阅或整合的当窗候选。原榜 Old Fri 与后续 Mon 的证明链、机构日期交接和实际停止条件留在 [来源记录](../_sources/daily-20240506/SOURCE_EVIDENCE.md)。

## 5. 缺口与下一步

**本窗终态保留项。** 以下原件缺失与暂停范围不用于正面证据、Books 或无遗漏断言。只有取得相应原件或解除停止后才定点重开。13 个具名 GitHub 日期查询已在正常额度重置后恢复，均为 HTTP 200 的空数组。

- MiniMax 2024-05、Z.ai 目标历史段、Seed（论文可见 47/52、博客可见 2/31）中不可见条目缺同期可读目录。恢复各自原厂日期目录后可定点重开 §2 对应行。
- Hunyuan 延续用户整源停止。本次没有请求。只有解除该范围的原停止或收到可合法使用的原件再定点重开。

窗外交接：DeepSeek-V2 的 05-06 正式发布与后到 arXiv 另落实际日期。OpenAI SDK 1.25.2 的下一日分发和原有超时设置说明分开。

## 6. 复核

复核者：/root（非本报告作者）
结论：通过

复核北京时间与纽约时区、窗内五份原榜的同一旧批次、下一公告回放以及 DOI/OAI 的辅助口径。检查 14 个源的实际日期段，尤其核实普通额度复位后的 13 条 HTTP 200 空数组、DeepSeek-V2 窗外事实、Kimi 日志夹界和 Seed 返回差额。没有将旧榜作为候选队列。无本日合格候选，Books 无改动。V3、Markdown 本地链接及 Git 空白检查通过。
