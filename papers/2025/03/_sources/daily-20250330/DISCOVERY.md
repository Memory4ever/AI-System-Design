# 03-30 Daily 作者发现与独立交接

作者 Harvey。窗口仅北京时间 2025-03-29（UTC `[2025-03-28T16:00:00Z, 2025-03-29T16:00:00Z)`）。原件暂存在 `/private/tmp/codex-daily-20250330.SRXHwP/`；大页不入库。覆盖只及注册的主题和已取得的条目，不动其他日期。

## arXiv 当窗与前后原榜

| 官方 CS New 原样回放 | 解析页头及解码后的原件 |
| --- | --- |
| [前榜，20250328095633Z](https://web.archive.org/web/20250328095633id_/https://arxiv.org/list/cs/new) | HTTP 200；`arxiv28-official.html`，Friday, 28 March 2025；436 New / 44 Cross / 309 Replacement；2,334,539 B，SHA-256 `d765b06c3a1d6cd422f372f542b09acc4fd6631095b5f2db97bdb3ed2051cc4d`。 |
| [当窗，20250329115847Z](https://web.archive.org/web/20250329115847id_/https://arxiv.org/list/cs/new) | HTTP 200；`cs-in-window.html`，北京 03-29 19:58:47 抓档，直接读到仍是 Friday, 28 March，三栏同上且解码文件 SHA-256 与前榜完全一致。 |
| [后榜，20250331055958Z](https://web.archive.org/web/20250331055958id_/https://arxiv.org/list/cs/new) | HTTP 200；`cs-after.html`，Monday, 31 March 2025；383 New / 54 Cross / 230 Replacement；1,994,481 B，SHA-256 `3e9997890e27a135312ccadfe2c0e2bff526ac730b1e5efea7fa9db9ec85e91a`。 |

[精确北京窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250328160000&to=20250329155959&filter=statuscode%3A200&output=json&fl=timestamp,original,statuscode,digest) 实读 100 个记录，首末 UTC 为 `20250328160830` / `20250329155703`，均为同一归档 digest `OQN42KECDZIMSP3LYFNAPZEX4BGBBDWQ`；`arxiv-exact-cdx.json` SHA-256 `16e9ad4a6b40ed2f58d932f0a8b02374a994682cb4bf6be25dea5b21bf9b1834`。这是抓档数，不是公告数，digest 不代正文。本次直接检查了实际当窗页，与两侧原榜及[同期官方公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)一致：周日 20:00 EDT 的下一公告边界是北京 03-31 08:00。证据支持 **CS 正常新榜本窗无新批次**，不支持全球论文、其他发布机构或任何代码仓也为零。无 Catchup，无需对两侧上千条再筛。

## 具名准入与代表排除

1. **Gemini 2.5 Pro Experimental 的普及与 Canvas。** [Gemini Apps 官方发布说明](https://gemini.google/us/release-notes/?hl=en)的 `2025.03.29` 条实际说明从原先优先访问扩至一般用户，Canvas 可用；免费侧有频率限制，Advanced 保有更长上下文与更宽访问。按合同对该官页的日级字段使用 03-29；另有[官号帖子](https://twitter.com/GeminiApp/status/1906131622736679332)的 ID 推算北京时间 03-30 07:49:27，属于社交发布时钟，不是同一官页日期字段或 rollout 的首次可用证明。对照[原技术公告 03-25、03-26 更新](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)以及[04-04 API 公共预览](https://blog.google/products-and-platforms/products/gemini/gemini-preview-model-billing-update/)。这是现有 Experimental 的入口、限用层和 Canvas 接入，不是新的模型或 API 发布；官文未披露新上下文管理、分配机制、数值配额、可比时延或工作负载对照，不评分、不纳候选。
2. **LSDBench 具名 artifact。** [作者仓固定提交 340a469](https://api.github.com/repos/JIA-Lab-research/LSDBench/commits/340a469ae31eb54f85fa07cd298cc0a259cd4348) 作者与提交时间均为 03-29 09:15:54Z（北京 17:15:54），父提交 `3bee0193e90f04f3a362c8b214585bed25f8c3f2`；实际只改 `README.md` 并加 `assets/main_table.png`，不是评测代码改动。数据仓 [提交记录](https://huggingface.co/api/datasets/TainU/LSDBench/commits/main) 窗内三条均为 README；把 [窗前 540af24 原树](https://huggingface.co/api/datasets/TainU/LSDBench/tree/540af243c4f456bc30ea6cd3d322503321a5ab98?recursive=true) 与 [窗口 e12feec 原树](https://huggingface.co/api/datasets/TainU/LSDBench/tree/e12feec05a88d022e64f3b43706b35d8abe15a5f?recursive=true) 逐路径/oid 比对，返回的 404 条均在两侧，只有 README oid 变化；[新卡](https://huggingface.co/datasets/TainU/LSDBench/raw/e12feec05a88d022e64f3b43706b35d8abe15a5f/README.md)新增 tags、结果图及 Only Text / Oracle / Full Video 解释，不是独立的新样本/新对照。原论文 [2503.12496v1](https://arxiv.org/abs/2503.12496v1)已早于本窗，v2 在 03-31 后榜 §Replacement #580。GitHub Release API 为空，不把本日提交时间当公开首时；即使把这组快照作为窗内文档事件，证据仍不支持新候选。未下载视频或运行评测。能改变范围的材料是具名首公开评测资产、样本人口/预算变更或新的可比结果，不为同一 README 继续追时。
3. **QVQ-Max / Qwen2.5-Omni 时间排除。** [QVQ-Max 官文](https://qwenlm.github.io/blog/qvq-max-preview/)日期字段 `2025-03-28T00:00:04+08:00`，[Qwen2.5-Omni 官文](https://qwenlm.github.io/blog/qwen2.5-omni/) `2025-03-27T00:00:45+08:00`。两条均非本窗；不因周末报道或不同语言版本再计。
4. **FAIR Through-The-Mask 目录条。** [官方刊卡](https://ai.meta.com/research/publications/through-the-mask-mask-based-motion-trajectories-for-image-to-video-generation/)明标 03-30；对应同题同作者 [2501.03059v1](https://arxiv.org/abs/2501.03059v1)早于本窗。不是本窗候选，不以另一个目录首屏或 CVPR 分类倒灌。未触发整会扫描。

LSDBench 结果图补核：实看 [340a469 的主表 PNG](https://raw.githubusercontent.com/JIA-Lab-research/LSDBench/340a469ae31eb54f85fa07cd298cc0a259cd4348/assets/main_table.png) 并逐行对照 [v1 Table 1](https://arxiv.org/html/2503.12496v1#S5.T1)，Only Text、Oracle、Full Video 三组的可见数值相同，例如 Oracle Gemini 180 帧/64.8%，Full Video 的 RHS 225 帧/52.2% 与固定 768 帧/52.5%。支持旧结果再展示，不把 README 的 “2stage” 描述当成新增实验。图片 SHA-256 `ce66579cbe232ded5cc6e15262a7c49d5d41a1d196539a54aab6c254a4a6f5a7`。

**首轮独立任务：** 无正面拟入选。先核当窗原榜与两侧的页头/时钟，再核 Gemini 的官页日级归属与发布贡献门槛、LSDBench 仓/数据卡的必要差分和日期权限；QVQ-Max/Omni 替代日期反例、FAIR 旧稿目录作为分层抽样。对空候选仍需独立判断；各机构范围和外部停点见 [SOURCES](SOURCES.md)，不拿这组样本代整日独立验收。
