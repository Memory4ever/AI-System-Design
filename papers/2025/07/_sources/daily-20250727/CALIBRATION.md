# 2025-07-27 Daily：首批准入校准交接

目标窗：北京时间 2025-07-26 一个自然日，UTC `[2025-07-25 16:00, 2025-07-26 16:00)`。这是作者初筛，不是独立校准回执；不更改原候选归属。首批落盘后继续来源扫描及未受影响的核查；请主会话安排独立读者复核准入和共因，再确认受影响项的证据结论。

| 身份与精确事件 | 首批作者建议 | 可检查依据与要复核的判断 |
| --- | --- | --- |
| RockAI Yan 2.0 Preview，07-26 WAIC 现场演示 | 首批拟入选（保留历史）：`MODEL-LONG-CONTEXT`，暂拟 `2 + 1 + 2 = 5`；现改为具名重复排除 | 原设想是端侧冻结模型/外部检索 → 设备原型提出可微模型内记忆 → 要重评记忆放在哪里。首批依据为[团队翌日复盘](https://www.rockai.net/info/dynamic/rockai-waic-2025-native-memory-offline-ai)与[当日报道的厂商转载](https://www.rockai.net/info/activity/world-first-native-memory-non-transformer-ai-model)。[原文对照及改判](./SOURCES.md#yan-20-preview-具名重复排除)：媒体已见同 Preview 的延后利用信息，展台变换设备/任务但未新增机制或有区分力的验证；后续回顾不能补成当日增量。没有把原分数调低再排除。 |
| SII/无问芯穹 InnoMegrez2-Preview | 贡献拟准入；日期未签，不列确定候选 | [SII 作者正文](https://www.sii.edu.cn/2025/0730/c27a380/page.htm)的贡献是改变物理参数驻留量与逻辑层专家空间的关系，不是端侧榜单。页面可见发布日期 07-31，仅说明 WAIC 现场展示、未给具体日期；[作者卡历史](https://huggingface.co/api/models/sii-research/InnoMegrez2-Preview/commits/main)有 07-22/24 初始内容和 07-28 RoPE 修复，不能把提交当开源日。复核 26 日是否有具体作者或可定位的现场原件；在此之前只作恢复线索。 |
| Step-3 `2507.19427v1` | 排除论文事件：北京时间 07-28，不否定贡献 | [精确 v1](https://arxiv.org/abs/2507.19427v1)提交 `07-25T16:53:13Z`，早于周五 14:00 EDT；[后榜原件](https://web.archive.org/web/20250728045833/https://arxiv.org/list/cs/new)在 Monday 28 New 栏列名，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2507.19427)同 ID `registered=07-28T01:34:42Z`、`findable/arxiv.content`。复核别把提交、现场展示与权重合并。 |
| Qwen3-235B-A22B-Thinking-2507 | 07-25 首发布不移日；07-26 LICENSE 单独检查 | [作者项目 News](https://github.com/QwenLM/Qwen3)和[模型卡历史](https://huggingface.co/api/models/Qwen/Qwen3-235B-A22B-Thinking-2507/commits/main)分别指向 07-25 发布/文件及 07-26 `6203b69` 新增许可文本。应核上一版卡片是否已经声明同一许可；若相同则不是新的权利边界。 |
| Huawei CloudMatrix384 WAIC 展示 | 代表性排除：不把首次展出当新技术正文 | [华为云 06-20 公告](https://www.huaweicloud.com/intl/en-us/news/20250620192415143.html)已公开 peer-to-peer 超节点与 MoE serving 方向，[技术报告](https://arxiv.org/abs/2506.12708)六月已存在。只在找到 07-26 新技术原件时重开本日增量，不凭现场展示幅度入选。 |

抽检建议：复核全部拟准入项及许可/纠错信号，另选日期窗外和已公开机制重复两个不同理由；以来源记录继续抽查覆盖、语义范围与未检查部分。作者不签独立通过。腾讯混元访问停止继续适用，不访问或代走其他入口。

## 已收到的独立首批意见

用户在本会话以“独立首批校准”回传：Yan 只接受 07-26 离线原型展示和作者关于可更新可微内部记忆的主张，不认可具体参数、相对旧版机制差额、跨重启因果或成本/质量；后续仍仅演示则仅报告或按实际准入门槛排除，不写书。SII 保留日期缺项；Step-3 后榜与 DOI 核为 07-28，其他发布分事件；华为六月已有技术，不收纯展出；Qwen 查前一版许可，不把提交直接当公开。该意见只覆盖首批，不是 DAY / FINAL 签署。

用户随后独核重取 Aleph 的 `07-25T16:22:35.195Z`，确认归北京 07-26、评价反侧和仅报告方向成立；指出 RockAI 两个页面直连异常，要求用原段比较 07-25/26 与旧版，若无新验证对象则排除；要求 OpenAI、Anthropic、Google、MiMo 分列已查入口和不可恢复的必要历史切片。已按[原文定位](./SOURCES.md#yan-20-preview-具名重复排除)和[历史切片重开条件](./SOURCES.md#历史切片重开条件)修订，等待实际最终复核。

## 后续增补，待独立抽核

- **Runway Aleph（初代），`2 + 1 + 2 = 5`。** [官方公告](https://runway.com/research/introducing-runway-aleph)可见美方 07-25 日期，页面 `datePublished=2025-07-25T16:22:35.195Z`，北京 07-26。增量是已有时间序列本身成为可编辑条件，一个接口受文本或参考图约束执行多种编辑；不是新架构或首个 video-to-video。[后续 EditVerseBench](https://arxiv.org/html/2509.20360v1#S5) 只作有比较条件的能力回看，不能给 Aleph 补造其内部实现。日期、评价边界和仅报告方向已获上述独立初读反馈，不重复模拟通过。
- **ACL 工作坊代表项。** [出版方公告](https://groups.google.com/g/acl-anthology/c/D6JLayDkpHY)两条消息不能混用：主会卷/Findings 窗前，工作坊的“已发布”通知落窗、只给正文已可用上界。复核 [SOURCES 中原件、去重与待定样本](./SOURCES.md#acl-工作坊时间与候选归并)；检查是否找到发布方部署日志或更早能读到正文的快照。安全线索只复核防护边界。
- **Qwen 已回查。** [07-25 固定前版](https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507/blob/4cd68849b2a0fadb84866c703b133aa8c8636130/README.md)已声明 Apache-2.0，[07-26 固定 LICENSE](https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507/blob/6203b69a3689ec264865bee9102db9f12f92d949/LICENSE)为同一许可正文；关闭为补档。官方 News 的 07-25 发布记录不改。
