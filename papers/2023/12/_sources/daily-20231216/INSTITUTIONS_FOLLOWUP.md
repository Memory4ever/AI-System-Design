# 2023-12-16：机构定点复查与补批准入

窗口为北京时间 2023-12-15，UTC `[2023-12-14 16:00, 2023-12-15 16:00)`。下列记录不是日签。

## Qwen-VL 双语表与父版

[官方 Qwen-VL main 日切](https://api.github.com/repos/QwenLM/Qwen-VL/commits?since=2023-12-14T16%3A00%3A00Z&until=2023-12-15T15%3A59%3A59Z&per_page=100) HTTP 200 四条、无下一页；`1d007d4`/`5392292` 是图，`6fc17b88276c`/`f81c390f5414` 分别是英文、中文。重新实取[英文补丁](https://github.com/QwenLM/Qwen-VL/commit/6fc17b88276c.patch) 4,499 B、[中文补丁](https://github.com/QwenLM/Qwen-VL/commit/f81c390f5414.patch) 4,199 B，均 200。只分别改一份 README，两种语言和图是同一家族；删除段反证父版已经公开升版、网页/API、高分辨率和文字能力说明。此窗 Git 记录不是模型或服务的首次公开时钟。

**拟代表排除，送独立校准：** 新载荷确有七任务按模型比较，不是纯文字或排版。Plus/GPT-4V 的 DocVQA 为 91.41/88.4%，MMMU(val) 46.5/56.8%、MathVista 41.0/49.9%，不能归并为全面胜出。补丁不提供模型修订、输入/译文预算、训练或评价配方，无法将差额归于新增中文识别机制或改写验收标准；用作披露边界，不改 Books。早现行站无同窗 Research 目录，若取得带版本的当期报告或独立控制后的效果，只恢复该家族。

## CogVLM：模型稿和 demo 兼容边界

[官方 main 精确日切](https://api.github.com/repos/zai-org/CogVLM/commits?since=2023-12-14T16%3A00%3A00Z&until=2023-12-15T15%3A59%3A59Z&per_page=100) HTTP 200 21 条、无下一页。按 PR 和合入差分归并，不把支线 21 个提交报 21 个发布。#192 合入 `ed077496c327`（14:51:55Z）与当窗论文、工件同属 CogAgent 家族，首批已采；#186 只补量化模型说明，PR 为 12-14 21:07Z，而正文变更本身不构成新运行实现。#185 的 [最初公开 head→最终 head](https://api.github.com/repos/zai-org/CogVLM/compare/76b44c7a...4b99e1983da78e3473f84d214547c64b58bb1f96) HTTP 200 只清除客户端两项内置路径默认值；[最终 head→main 合入](https://api.github.com/repos/zai-org/CogVLM/compare/4b99e1983da78e3473f84d214547c64b58bb1f96...1cbcaecfe83ed1065f04457fe85150317853f75d) HTTP 200 无文件差，不把窗前已公开的六文件 demo 当本窗首发。

**拟窄收一个 demo 兼容家族，2 + 1 + 1 = 4，仅报告，送独立校准：** [#187 在 07:27:31Z 合入](https://api.github.com/repos/zai-org/CogVLM/pulls/187)，[原净 diff](https://github.com/zai-org/CogVLM/pull/187.diff) 200。CLI/复合 demo 原本直接读取 `cross_images`，变更后它须既存在且非空才作为参数传递，允许构建器不提供高分辨率分支。这个接口包容不代表两个 checkpoint 任意替换，不验证量化或精度配置；旧 CLI 的选择还发生变化，不能只凭 PR 标题认回归通过。[#188 在 10:13:48Z 合入](https://api.github.com/repos/zai-org/CogVLM/pulls/188)，[原净 diff](https://github.com/zai-org/CogVLM/pull/188.diff) 200，增加历史清理与 Retry 的界面，并非统一可靠状态迁移：当窗右侧固定 [VQA](https://raw.githubusercontent.com/zai-org/CogVLM/ed077496c32745de80dc925f415d35f80e3dfa03/composite_demo/demo_vqa.py#L37-L45) 先读末用户输入再截断；固定 [VAgent](https://raw.githubusercontent.com/zai-org/CogVLM/ed077496c32745de80dc925f415d35f80e3dfa03/composite_demo/demo_vagent.py#L41-L48) 反而先截断再按原位置读，不能宣称恢复正确。三份实际文件 HTTP 200，[最终 client](https://raw.githubusercontent.com/zai-org/CogVLM/ed077496c32745de80dc925f415d35f80e3dfa03/composite_demo/client.py#L99-L108) 在同日 #192 后仍保持可选输入。仅从确版静态核，不运行模型、不用作攻击或生产保证，也不重计 CogAgent 架构。其它 README/合并记录随家族归并。

## Google、OpenAI 与历史档边界

- [Google ML for ML](https://research.google/blog/advancements-in-machine-learning-for-machine-learning/) 作者正文 HTTP 200（展示 12-15，未见可靠原发布时区）；[TpuGraphs](https://arxiv.org/abs/2308.13490) 与 [GST](https://arxiv.org/abs/2305.12322) 原文属 8 月、5 月，比赛 11-17 最终提交，[名次技术原件](https://www.kaggle.com/competitions/predict-ai-model-runtime/writeups/viet-br-connection-1st-place-solution-for-the-goog) 11-23 已可获取。博客的特征/图压缩/配置间比较是具名报告线索，不放大成定量可归因消融；12-16 比赛复盘明确晚于本窗。[原 URL exact CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fblog%2Fadvancements-in-machine-learning-for-machine-learning%2F&matchType=exact&from=20231214&to=20231216&output=json&filter=statuscode%3A200) 实得 200 空。只在早于/位于本窗的具体首次公开证据能证明实质差额时重开，不把博客日期和论文混账。
- [DeepMind Challenges 目录](https://deepmind.google/research/publications/66937/) HTTP 200；现行结构化 `datePublished=2023-12-15T00:00:00+00:00` 且 `dateModified` 属 2025，`sameAs` 和 `encoding.contentUrl` 只去 [2312.10029](https://arxiv.org/abs/2312.10029)。[目录 exact CDX](https://web.archive.org/cdx/search/cdx?url=deepmind.google%2Fresearch%2Fpublications%2F66937%2F&matchType=exact&from=20231214&to=20231216&output=json&filter=statuscode%3A200) 实得 200 空，未得同日下载实件或同步原页；不把现在的 00:00 字段变成 12-15 正文公开事件，也不迁已验 12-19 的 arXiv 报告。StyleDrop 已有六月原稿；Google 另缺可枚举的同期 Pubs 目录。
- OpenAI Agentic Governance 的[历史作者正文](https://web.archive.org/web/20231214204656id_/https://openai.com/research/practices-for-governing-agentic-ai-systems)实得 HTTP 200、88,436 B，SHA-256 `64431dbcc1c94e6b4b13ca25d9f954ba6e468d3bb0af8c934b3643598cbda376`，标题吻合且正文有白皮书链接。[历史 PDF](https://web.archive.org/web/20231214204716id_/https://cdn.openai.com/papers/practices-for-governing-agentic-ai-systems.pdf)也实得 200、377,804 B，SHA-256 `3a929580d342400f1d046ad7f4f4ccce3d1b70b1a7c91cf34e8197b9c0bfa407`；现行 CDN 378,267 B 且哈希不同，不拿现件代确版。两捕获为 BJT 12-15 04:46:56/04:47:16 的最迟可见；现行 RSS 08:00Z 和旧页美国日期不是已证首发。需进一步定点核历史 PDF 章节与左界，不以白皮书作为治理效果实验。

- Moonshot 指定 [Cookbook](https://api.github.com/repos/MoonshotAI/MoonshotAI-Cookbook/commits?since=2023-12-14T16%3A00%3A00Z&until=2023-12-15T15%3A59%3A59Z&per_page=100)、[站点仓](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?since=2023-12-14T16%3A00%3A00Z&until=2023-12-15T15%3A59%3A59Z&per_page=100)、[组织配置仓](https://api.github.com/repos/MoonshotAI/.github/commits?since=2023-12-14T16%3A00%3A00Z&until=2023-12-15T15%3A59%3A59Z&per_page=100)精确日切各 200 `[]`，均无下一页。与[首页/历史回放记录](REVISION_NOTES.md)边界相加仍缺 Kimi 消费端同期可枚举研究档。没有带日期技术原件前只保缺档，不报机构零发布。

OpenAI 旧 PDF 已用 PDFKit 定点核实际 23 页：§4.2 把动作空间和高后果审批分开，§4.5 外置监测也付隐私、计算开销，且同源可能共失效；§4.6 归属与 §4.7 中断后的状态及回退是不同职责。不能将建议等同运行时原子事务、可靠监控或效果实证。若采入，只作为 Ch84 的治理作业边界；与相邻日不双计，在独立日期裁决前不转成正式候选。

## 三个历史目录的复取止点

以 UTC 2023-12-14 至 12-16 的 [Wayback CDX exact](https://web.archive.org/cdx/search/cdx) `statuscode:200` 查询实际原 URL。Anthropic 的 `www.anthropic.com/index`、无 www 的 `/index`、`/research`、`/news` 四个 200 空。[现行 Research](https://www.anthropic.com/research) 可读，[12-07 官方评估](https://www.anthropic.com/news/evaluating-and-mitigating-discrimination-in-language-model-decisions)及 [Claude 2.1 model-card 修订](https://www-cdn.anthropic.com/files/4zrzovbb/website/5c49cc247484cecf107c699baf29250302e5da70.pdf#page=15)是已定日旧发布，不代同期全集。

Meta 的 `ai.meta.com/research/publications/`、`research.facebook.com/publications/` 两个 200 空；[当期 Research 原回放](https://web.archive.org/web/20231215203707id_/https://ai.meta.com/research/)虽真实，已过右界。[FAIR 十周年](https://ai.meta.com/blog/fair-10-year-anniversary-open-science-meta/)的 Audiobox/Seamless 早于本日，[研究者官方条目](https://ai.meta.com/people/1852792045150192/matt-le/)的 Audiobox 论文标 12-11；只排这组近邻，不把 2024-12-12 的 FAIR 文章倒填。

MiniMax 当期 `www.minimax.io/blog`、`www.minimaxi.com/blog` 200 空，`agent.minimax.io/docs/techblog` 查询 503；现入口迁到 [MiniMax Code Research](https://code.minimax.io/docs/techblog)，不能代 2023 披露。[官方服务条款的备案链接](https://code.minimax.io/doc/zh/terms-of-service.html)证明备案身份而不提供本文所需的带时钟技术正文。三家均只随当期可枚举索引或具名技术原件重开；空捕获/503 不作零发布。
