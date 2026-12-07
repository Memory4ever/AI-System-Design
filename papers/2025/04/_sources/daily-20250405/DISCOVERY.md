# 04-05 Daily：04-04 原榜与首批准入校准

## 原始公告

2026-12-02 15:28–15:30 +08:00，公开存档的 `20250405000026id_` 近邻入口重定向至 [2025-04-05 00:03:59 UTC 抓取的官方 cs/new](https://web.archive.org/web/20250405000359id_/https://arxiv.org/list/cs/new)。HTTP 200，压缩传输 606,258 bytes，解压 2,160,207 bytes，SHA-256 `15c2a26145847b9e03e38b9ae4291ad8fbb953dad5c46719503848d3b2fb989d`。原页是 Friday, 4 April 2025：405 New、46 Cross、274 Replacement，共 725 榜位；顶部与页尾 `more/all` 非链接、只有 `fewer`，三段均显示全段条数。按 [2025 年适用的官方日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周四 20:00 EDT 是北京 04-04 08:00 档；原页确认公告日，不用存档时刻或稿件提交时刻定日。无 Catchup。

## 本次实际入口与停点

从 New/Cross 按标题查模型机制、训练稳定性、MoE/低比特/加速器、长视频表示与评估，关键词只为缩小入口：`speculative|KV cache|tokeniz|attention|MoE|inference|GPU|distillation|pretraining|world model` 等；下面四项已对完整原榜题摘和精确 v1 题摘，先交可独立复核的准入。Replacement 仅定位具名线索，尚未对 MoA 推测解码、缓存感知裁剪等做版本差分，不把整段转成待审队列。表中 DOI 来自 DataCite 原记录、`arxiv.content` 与 `findable`，字段仅佐证公开上界。

| 榜位与精确 v1 | 核验前的最小设计差额 | 公告佐证、下一步 |
| --- | --- | --- |
| #17 [PIM-LLM](https://arxiv.org/abs/2504.01994v1) | 低精度投影放模拟 PIM，而高精度注意力保数字阵列；先比较算子精度与放置，不能把整个模型当一位运算。 | [DOI](https://api.datacite.org/dois/10.48550/arXiv.2504.01994) 登记 `2025-04-04T01:46:24.000Z`；03-31 提交不是公开。核基线实际位宽、仿真/硬件范围、转换与数据搬运，不先采摘要倍率。 |
| #144 [MegaScale-Infer](https://arxiv.org/abs/2504.02263v1) | 同层 Attention/FFN 分开扩容，并用微批交错承担双向交换代价；这是层内专家执行分离，不是把 prefill/decode 服务分开。 | [DOI](https://api.datacite.org/dois/10.48550/arXiv.2504.02263) 登记 `2025-04-04T01:52:37.000Z`；北大同 DOI 索引的 04-03 与 arXiv 提交日同，不证明更早公开。精确 v1 的必要正文走论文 PDF，核微批、中间状态、网络和每 GPU 分母。 |
| #225 [ViLaMP](https://arxiv.org/abs/2504.02438v1) | 给关键帧保完整视觉表示，非关键帧缩到与 query 相关的 patch；时间差异和细节缩水不是单一降采样。 | [DOI](https://api.datacite.org/dois/10.48550/arXiv.2504.02438) 登记 `2025-04-04T01:56:38.000Z`。核关键帧选择和 patch 合并的独立消融、10K 帧条件及其不支持的时间证据；后续定版不能替 exact v1。 |
| #259 [ZClip](https://arxiv.org/abs/2504.02507v1) | 固定绝对裁剪改用梯度范数的滚动统计来区分异常尖峰；要分报警和实际裁剪强度，不预设收敛许可。 | [DOI](https://api.datacite.org/dois/10.48550/arXiv.2504.02507) 登记 `2025-04-04T01:58:13.000Z`。核暖启、现步算不算入统计、固定阈值训练对照及正常漂移反侧；代码存在不是论文已更早公开的证明。 |

### 排除样本与身份待核

- #24 [Urban Computing in the Era of Large Language Models](https://arxiv.org/abs/2504.02009v1)：项目范围外样本。完整题摘是城市计算领域的应用图谱、数据工具和研究方向，没有围绕训练/推理系统提出可抽取新判据。
- #2 [LLMs Working in Harmony](https://arxiv.org/abs/2504.01963v1)：主题在范围内、贡献门槛未达。完整原题摘汇总已有架构、记忆、ReAct 与 Mixture of Agents，不给新的执行条件或有同口径控制的可靠性证据。不因多 Agent 或综述体裁本身排除。
- #61 [TiC-LM v1](https://arxiv.org/abs/2504.02107v1) 列在本窗 New，但 [Apple 的 NeurIPS 2024 清单](https://machinelearning.apple.com/updates/apple-at-neurips-2024) 与 [可读的 Workshop 作者正文](https://openreview.net/notes/edits/attachment?id=F3bGE8At6B&name=pdf) 证同家族的按时间持续预训练、公共网页与分域评估早已出现。下一步仅比 04-04 v1 的回放、训练日程与结果是否构成实质增量；不暂填首发、不把早稿当本日候选。
- #329 [MiLo v1](https://arxiv.org/abs/2504.02658v1) 同题同作者也见 [MLSys 2025 正式稿](https://proceedings.mlsys.org/paper_files/paper/2025/hash/9032e5c9ec394ce768a2fa9bdc56af6c-Abstract-Conference.html)。[具名 OpenReview 论坛](https://openreview.net/forum?id=NXVXiJmhe1)现触发浏览器验证，已停；公开正文文段可确认同族，却不赋予早于本日的公开时间。只用可得公开正式页/作者材料核日期及早稿先后，不绕限制，归属判定前不入表。

## 官方来源的第一个停点

重新从本机缓存的 OpenAI 官方 News RSS 原件（1,434 items）按 `pubDate` 和 `Asia/Shanghai` 解析 04-04，不沿用其他日报结论。窗口内 0，直接邻接为 [nonprofit commission](https://openai.com/index/nonprofit-commission-guidance) 的 `Wed, 02 Apr 2025 12:00:00 GMT` 与 [EU Economic Blueprint](https://openai.com/global-affairs/openais-eu-economic-blueprint) 的 `Mon, 07 Apr 2025 00:00:00 GMT`，对应北京 04-02 20:00、04-07 08:00；范围仅所取 RSS，不声称 Research 与未列官仓无遗漏。

[OpenAI Research 历史目录恢复](https://web.archive.org/web/20250413005102id_/https://openai.com/research/index/)：已解包原件 241,270 bytes，SHA-256 `dd176466aa0887a7844c6ec4ddcf0d7e26fbae64a464ed10953e050a3ebb7518`。按可见日期与真实卡片链接复核 9 张，前两张是 [BrowseComp](https://openai.com/index/browsecomp/) 04-10、[PaperBench](https://openai.com/index/paperbench/) 04-02，两原页日期一致；第三张已到 03-25，末卡 02-27。PaperBench 的 `2025-04-04T15:30:48.873Z` / `2025-04-04T16:55:59.705Z` 分属 `Paperbench_Hero.png` 和 `Paperbench_1x1.png`，前者落北京 04-04，后者为北京 04-05，均非文章正文修订。此前 04-06 抓取只有路由壳，不再作为历史目录缺口；零项结论限此历史 Research 列表与另核的 News RSS。

[Anthropic 官方 Research 历史响应](https://web.archive.org/web/20250406110159id_/https://www.anthropic.com/research)由 04-05 就近请求取得（HTTP 200；传输 82,927，解压 366,851 bytes，SHA-256 `a0187b57bbf77a5c33b919f293385f56ea14bc5e355704f745af480748a29655`）。Research 的 `posts` 顶部是 [CoT 忠实性](https://www.anthropic.com/research/reasoning-models-dont-say-think)，`publishedOn=2025-04-03T14:32:00.000Z`，北京 04-03 22:32；响应中的 04-04 `siteSettings._updatedAt` 是站点设置更新，不是新研究。检查范围只到该快照的 Research 列表（无目标日发布字段），不覆盖全站或没有历史记录的当日事件。

可先交非作者核上述四项 exact v1 的榜位、日期和准入差额，以及两类排除与 TiC-LM 的同族关系。不验收实验、Books 或整日来源；后续补每日来源、剩余具名版本差分和正式审阅。
