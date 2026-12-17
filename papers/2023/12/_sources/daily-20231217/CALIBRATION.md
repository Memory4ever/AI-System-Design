# 2023-12-17 独立准入校准与验收前清点

复核者：相邻日期作者（12-11～12-15，非本日报作者）。2026-12-09 22:32～22:36 +08:00。首批限定结论通过；**当前不签 §6**：下列具名触发入口与源码活动仍有可执行核对。未改作者 README 或 DISCOVERY。

## 复算成立的边界

- 来源 BJT 12-16，即 UTC [12-15 16:00Z, 12-16 16:00Z)。独立取回 [05:03:21Z](https://web.archive.org/web/20231216050321id_/https://arxiv.org/list/cs/new)与[右界前 15:48:21Z](https://web.archive.org/web/20231216154821id_/https://arxiv.org/list/cs/new)均实际 200，字节 1,424,087 / 1,424,056，SHA-256 `30e7a48cb5665ac8be7845feca9a7b06e104315c0f28c4edd2fc7ba1726ca9d2` / `a8e79b1d9c32b53c9e812eb89992acae2a00854c33511da8d2921c47ee1bf391`。栏目、顺序及 ID 实比一致，Fri 15 Dec，403 New/52 Cross/253 Replacements，无后页。另按 [BJT 对应精确注册区间](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-12-15T16:00:00Z%20TO%202023-12-16T15:59:59.999Z%5D&page%5Bsize%5D=2)复得 `total=0,totalPages=0`；只支撑可见正常批次与登记边界，不重筛旧 708 栏目位。
- [CogAgent VQA 初始制品 README](https://huggingface.co/zai-org/cogagent-vqa-hf/raw/a2c2a1ed81cfb511db0f56b12c9d76a484fe63dd/README.md)与 [25c2f1e 精确补丁](https://github.com/zai-org/CogVLM/commit/25c2f1e.patch)可得；允许记录 VQA 别名、模型卡声称的单轮侧重、artifact 线索，不能以该发布链接替代已披露的模型变化或配平评估。据已见原件维持代表排除，不推成“没有发布”。
- [Seed US/CN 原接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)响应原件列名实际为 `ArticleSubContentEn.Title`，时间为 `ArticleMeta.PublishDate`；复核同为 US 11/12，CN 无实体，已见 Vista-LLaMA 目录日 12-12、PixelLM 12-04。缺实体隔离、接受带日期技术原件恢复的方向正确。[千帆 12 月变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)实见前 12-15 产品视频、后 12-20 计费和 SDK，无目标日表项；不补齐 ERNIE 研究档。
- [OpenAI 指定 Research 近档](https://web.archive.org/web/20231217114420id_/https://openai.com/research)本次独立请求实际 HTTP 200、50,436 B；有效载荷未显示可解析研究标题或 Research 文献链接，仍不足以核可枚举的同期 Research。作者应补“重试成功但内容不提供可用目录”的真实终点，不以一次 TLS 失败写终态。[Qwen 旧站末段 p9](https://qwenlm.github.io/page/9/)已恢复 HTTP 200，正文可见发布日期从 2024-01-23 跳至 2022-11-14 附近，补到表中（只限可见旧站条目，非其它历史渠道零）。

## 事实差额及签收前动作

1. 会议原文切片不可只限 SSL/Robot/FL。另核 [FMDM 官方日程](https://sites.google.com/view/fmdm-neurips23/schedule)，明确 CST、周五 10:00 后在本窗；[MLAgentBench workshop 正文](https://openreview.net/pdf?id=kXlTY0BmK3)与 [10 月 v1](https://arxiv.org/abs/2310.03302v1)同一核心 agent 迭代/基准证据，不重复。 [ML for Systems 主办方](https://mlforsystems.org/neurips2023/schedule.html)明确周六 09:00–09:55 CST（BJT 12-16 23:00–23:55）是开场与 Dally 分享，10:00 后离开 BJT 窗；同会 ZeRO++ 11:20 非当窗展示，而且[六月 v1](https://arxiv.org/abs/2306.10209v1)已有三项通信方法。将这两条具名主题边界写入会议覆盖，不把活动展示日期翻写成正文首发。
2. 同窗有可独立处理的 [NeurIPS 1 LLM + 1 GPU + 1 Day](https://llm-efficiency-challenge.github.io/dates.html)结果发布线索。[主办方合作者日程](https://www.microsoft.com/en-us/research/event/neurips-2023/sessions/)给 12-15 13:30–16:30 CST（BJT 12-16 03:30–06:30）。提交截止和获奖方通知是 10-25/11-15，不是可见 leaderboard 时钟；[组织者 leaderboard](https://llm-efficiency-challenge.github.io/leaderboard.html)链接精确队伍仓，[验收方案](https://llm-efficiency-challenge.github.io/challenge.html)有单 GPU 24h 和 HELM 的条件。定点核两硬件轨代表解决方案的作者报告/可读代码或主办方的当窗报告，区分公告、原工件时间和首个机制/负结果证据；若看不到可定日正文，单独记录恢复条件。当前有官方候选原件尚未筛，不签。
3. 作者记录 GitHub 窗至 12-17 15:59:59Z 比目标窗多一天，而且称 ChatGLM3/CogVLM 有活动却只明示一个 CogVLM 家族；请写明分支、裁剪后 12-16 的条目数和仍有实际相关性的具名处置。本人按 [ChatGLM3 精确窗 GitHub API](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2023-12-15T16:00:00Z&until=2023-12-16T15:59:59Z&per_page=100)独立取时为 403 限流，不把这次访问失败当零。

校准检查范围：未提议正面候选；复核两个原榜、一个精确登记窗口、CogAgent 一项工件排除、作者三工作坊的抽样口径并另核两个有原始日程的主题入口及竞赛触发，定点抽核 OpenAI、Qwen、Seed、千帆。其余受阻逐源在无可用同期档且确无可执行线索后，可依 §5 隔离，不需要为证明全站无遗漏无限扩池；先闭合上述新增可执行项，维持作者原稿进行中。
