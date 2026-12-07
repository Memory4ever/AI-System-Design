# Daily Research — 2024-06-16

**规范：** V3
**窗口：** 2024-06-15 ～ 2024-06-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:00:00+08:00

## 1. 结论

本窗深审一项同家族重要修订。GLM-4 的本地 OpenAI 风格示例为同一个流固定响应标识和时钟，并以结构化分片和结束原因表示工具调用。不同流分支及客户端收尾语义有独立验证成本，当前差分仅报告。Anthropic 0.28.1 虽在本窗首次分发，两个 wheel 的 77 个运行文件中仅版本号不同。周六实得的三份原榜均保留周五公告，本窗无新的 arXiv 常规批次。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research 回放](https://web.archive.org/web/20240616004946id_/https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API 变更](https://developers.openai.com/api/docs/changelog)及[包历史](https://pypi.org/pypi/openai/json) | 受阻 | 近邻回放仅当时 Research landing，未给完整历史日档。指定包当窗无新上传。 |
| SRC-ANTHROPIC | [目标日 News 原档](https://web.archive.org/web/20240615035045id_/https://www.anthropic.com/news)、[Research](https://www.anthropic.com/research)、[API 发布说明](https://platform.claude.com/docs/en/release-notes/overview)、[0.28.1](https://pypi.org/pypi/anthropic/0.28.1/json) | 受阻 | 在窗快照可见最近技术公告标 06-12。包首分发及比较完成，晚段完整研究日档仍无。 |
| SRC-GOOGLE-AI | [六月 Blog](https://research.google/blog/2024/06/)、[Research](https://research.google/pubs/?category=2024)、[DeepMind p9](https://deepmind.google/blog/page/9/)及 p8/p10 界、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)和[Vertex AI](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) | 受阻 | 近界两篇均是 3 月论文的说明，无新增候选。当前目录不能证明 2024-06-15 完整日切。指定旧 OpenReview 身份保持停止。 |
| SRC-META-AI | [同期 Meta Blog](https://web.archive.org/web/20240615081026id_/https://ai.meta.com/blog/)、[工程六月](https://engineering.fb.com/2024/06/)、Llama3 与 Cookbook main 的日期过滤页 | 受阻 | 可见同期 Blog 条目、工程双界与两条 main 历史当窗无新。FAIR 论文完整日切及机构其他公开路径仍缺原件。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/)连接 06-07 至 08-08；[Qwen2 历史主线经改名保留的记录](https://github.com/QwenLM/Qwen3/commits/main?since=2024-06-14&until=2024-06-16)及[72B Instruct 工件历史](https://huggingface.co/Qwen/Qwen2-72B-Instruct/commits/main) | 已检查 | 旧主线已到查询尾，3 个对象均是 BJT 06-14；固定 HF 时间切片无本窗差额。未推断其他分支。 |
| SRC-DEEPSEEK | [API 历史](https://api-docs.deepseek.com/updates/)、[机构页](https://www.deepseek.com/)、DeepSeek-V2、Coder-V2 及 LLM 的 main 日期页、DeepSeek-V2 基础与 Chat HF main | 已检查 | 06-14 中文来源日期的 Coder-V2-0614 为既有前窗线索；当前固定分支未见本窗差额。对象日期或版本名未用作首公开。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)、[API 更新](https://platform.kimi.com/blog/posts/changelog)、[组织仓](https://github.com/MoonshotAI) | 受阻 | 有界日志 05-29→06-28 未列 06-15，旧博客最近存档在 08-24，旧 Cookbook 路径 404。需原日目录或有日期的作者正本。 |
| SRC-TENCENT-HUNYUAN | 按用户停止全源和已识别同身份 | 受阻 | 无请求。仅在用户恢复范围后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方 Release](https://docs.z.ai/release-notes/new-released)和 News p4，GLM-4、CogVideo、CogVLM2 当前可见 main 的日报查询 | 受阻 | GLM-4 的唯一窗内主线差分与公开事件闭合。旧作者机构研究目录仍无。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)的 2024 分类与实际分页 | 受阻 | 到可见停止位置取得 47/52 篇论文、2/31 个博客条目，剩余不可据此断零。 |
| SRC-BAIDU-ERNIE | [2024 年原厂日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月)、[文心技术博客](https://ernie.baidu.com/blog/zh/)、ERNIE release/v1.5 和 develop 日期段及[千帆包](https://pypi.org/pypi/qianfan/json) | 受阻 | 日志近界 06-14 和 06-17，没有本窗记录。包与两固定分支无本窗差额；博客同期索引未恢复。 |
| SRC-XIAOMI-MIMO | [官方项目](https://mimo.xiaomi.com/)和[第一代精确报告](https://arxiv.org/abs/2505.07608v1) | 不适用 | 窗口早于该项目同期初代材料。 |
| SRC-MINIMAX | 英文和中文 Blog、News p8–10 的有日期原始响应、[Agent 博客](https://agent.minimax.io/docs/techblog) | 受阻 | 早达中文 2024-10-23、英文 2025-02-09 后到分页尾。未恢复目标日作者目录。 |
| SRC-ARXIV | [窗初 16:02:42Z](https://web.archive.org/web/20240614160242id_/https://arxiv.org/list/cs/new)、[中段 02:55:47Z](https://web.archive.org/web/20240615025547id_/https://arxiv.org/list/cs/new)、[窗末 15:48:07Z](https://web.archive.org/web/20240615154807id_/https://arxiv.org/list/cs/new)连同 DataCite 和 OAI | 已检查 | 三份原站 HTML 同哈希，均是 Friday 14 June，440 New、60 Cross、285 Replacement 是上一公告，周六不重扫。 |

[原始证据、实际停止位置及日期关口](../_sources/daily-20240616/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GLM-4 本地示例统一流分片的响应封套及工具结束对象](https://github.com/zai-org/GLM-4/commit/5c4bf6201c2b2cc0c12f851c5996526c68357997.patch) | 2024-06-15 | 保持同一流身份，加入结构化工具增量和结束原因，具体路径独立校验。重要修订，不重复评分。 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [GLM-4 本地示例统一流分片的响应封套及工具结束对象](https://github.com/zai-org/GLM-4/commit/5c4bf6201c2b2cc0c12f851c5996526c68357997.patch)

[原公开 PushEvent](https://data.gharchive.org/2024-06-15-12.json.gz) `39325279440` 于 UTC 06-15T12:59:27Z 将旧官方仓 ID `800839481` 的 `main` 从 `920425c9…` 更新至 `5c4bf620…`，北京时间 20:59:27。此前同家族已有函数参数按字符回传、历史工具消息转换和普通文本流。本次改的是 `basic_demo/openai_api_server.py` 中 `predict_stream` 的响应封套与工具分支的收尾。[同家族早期报告](../10/README.md#4-证据与知识整合)

一次 `predict_stream` 开始时生成并固定 `id`、`created` 与 `system_fingerprint`。工具增量放入带索引的 `delta.tool_calls`，工具分支以 `finish_reason="tool_calls"` 的完成对象代替旧的裸尾文本。补丁也删去了该生成器旧的 `[DONE]` 分支，以及 `parse_output_text` 的单独 `[DONE]`。后者仍有独立序列化路径和默认字段，不能把 `predict_stream` 中的路径结论推广到所有 SSE 输出。保留需独立验证的客户侧参数组装、结束识别与流中断，未运行服务或验证完整 OpenAI 兼容。`requirements` 中的 vLLM 改动是注释，不当作运行依赖兼容测试。工具请求的传输不授实际执行权限。[Ch62 入口状态的归属与协议兼容](../../../../books/part-06-ai-infrastructure/62-gateway.md#入口状态的归属与协议兼容)已说明 request-scoped 工具身份、参数缓冲及结束事件，补丁只作为该本地示例的历史版本证据。

## 5. 缺口与下一步

- 本窗终态保留项。OpenAI、Anthropic、Google、FAIR、Kimi、智谱、Seed、文心与 MiniMax 的可见范围如 §2。缺目标日完整官方目录、具名作者原件或明确落窗的公布材料，因而不能填零。Seed 特定分页缺 5 篇论文和 29 个博客条目。取得有确切时间口径的对应材料后，在 §2 与 [来源证据](../_sources/daily-20240616/SOURCE_EVIDENCE.md) 只重开该来源切片。这些保留项不用于正面证据、Books 或无遗漏断言。
- 腾讯混元全源、已识别同身份，以及已停的 Google OpenReview 具名身份保持停止。只在收到明确范围恢复或获准的直接原件后定点处理。

## 6. 复核

复核者：/root（独立于报告作者）
结论：通过

- 回读三份周内 UTC 原件和 DataCite/OAI 结果。三份 2,326,542 B 原榜同一 Friday 原榜和三栏 440/60/285，判定本窗没有新的例行 arXiv 公告，没有把前一日旧榜重新纳入。逐行核日级来源的已达范围与精确保留项。除该项候选外，按源和关闭理由核 Anthropic 两个 wheel 内 77 个运行文件仅 `_version.py` 不同、Google 两条日期相邻博客已有各自原论文相同对照、Qwen 公共主线的相邻日期、Seed 页尾及 MiniMax 目录。未逐篇重审同一份周五广榜。
- 解包公共原档定位 `39325279440` 的 true public、UTC 时钟与 `main` 变更前后两个对象，对读实际 patch、已录的旧协议和 Ch62。按路径验证固定身份与结构化增量，保另一序列化分支，未改 Books。V3、证据配对、Markdown 本地链接、工作树和暂存区 whitespace 检查通过。
