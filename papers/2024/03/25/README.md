# Daily Research — 2024-03-25

**规范：** V3
**窗口：** 2024-03-24 ～ 2024-03-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T09:27:12+08:00

## 1. 结论

本窗保留 1 个候选家族，已完成针对发布及纠错的证据审阅。Mistral 公开了此前 Instruct v0.2 所用的原始 Base 权重；旧模型卡的父权重说明也在同日更正。从此可以选用这份具体的 Base 权重，而不必用 v0.1 或已指令微调的 v0.2 代替。部署侧还须一起核对位置频率、实际可见的历史和 KV 保留策略：标称 32K 和社区格式的配置都不是长距离任务质量或容量保证。现有 Ch22 已覆盖这些取舍，未改 Books。

北京周日无 arXiv 常规公告批次，邻榜与 DataCite 登记旁证一致。个别机构的历史档案和分页缺口已隔离，不用来断言零命中或无遗漏；独立复核见 §6。

## 2. 来源覆盖

[当日发现记录](../_sources/daily-20240325/DISCOVERY.md)保留查询、停止位置、筛选和原始字段。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)与[官方 RSS](https://openai.com/news/rss.xml)：03-25 Sora 创作者展示、03-21 JetBrains 集成夹住当窗；无当窗主线事件。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)和[News 历史段](https://www.anthropic.com/news?subjects=alignment)：03-25 第三方测试政策到 03-20 企业合作，03-19 Claude 3 Vertex AI 在窗外。 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 5 页](https://deepmind.google/research/publications/page/5/)的相关发布从 03-27 回到 03-21、03-19；[Google Research 三月档](https://research.google/blog/2024/03/)近邻 03-28、03-20，未见当窗主线事件。 | 已检查 | 无 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/research/publications/)、官方域定窗查开放模型、表示、训练与系统；[Newsroom 三月档](https://about.fb.com/news/2024/03/)日期从 03-28 到 03-19，近邻内容为消息加密说明和选举准备，不是当窗模型事件。 | 已检查 | 无 |
| SRC-QWEN | [Qwen Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)从 04-16 读至 01-25，和本窗相邻的是 03-28 Qwen1.5-MoE 与 02-04 Qwen1.5，未见当窗技术帖。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API 历史记录](https://api-docs.deepseek.com/updates/)及[作者 DeepSeek-VL 发布栏](https://github.com/deepseek-ai/DeepSeek-VL#2-release)：03-11 权重、03-13 demo 支持、03-14 托管 demo，不是当窗发布。 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[变更记录](https://platform.kimi.com/docs/changelog)和限定日期的官方组织仓，补查 3 月长上下文线索，未恢复当窗官方档。 | 受阻 | 现行页面不可证实 2024-03-24 的目录切片；见 §5。 |
| SRC-TENCENT-HUNYUAN | 用户暂停；不访问或用等价来源代查。 | 受阻 | 等明确恢复授权；见 §5。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布栏](https://docs.z.ai/release-notes/new-released)、zai-org 定窗检索及 2024 GLM/多模态具名补检；现行 Research 可见日期未跨至本窗。 | 受阻 | 旧目录未恢复；见 §5。 |
| SRC-BYTEDANCE-SEED | [论文/Blog 目录及 2024 API](../_sources/daily-20240325/DISCOVERY.md#seed-分页)：论文 token 40 止、实返 47/52；Blog token 20 止、实返 2/31；可读记录无本窗卡。 | 受阻 | 返回差额不能视作未发表；见 §5。 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)、[千帆历史动态](https://cloud.baidu.com/doc/qianfan/s/tmh4stryt)近窗 04-02→03-13，[ERNIE 仓 release](https://github.com/PaddlePaddle/ERNIE/releases)所见是更晚的公开线；未找到当窗技术发布。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [MiMo 官方模型线](https://github.com/XiaomiMiMo/MiMo)首发在 2025，不外推为小米在 2024 年没有其他模型研发。 | 不适用 | 无 |
| SRC-MINIMAX | [英文研究](https://www.minimax.io/blog)、[中文研究](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)、官方组织仓定窗检索；现行页未恢复旧切片。 | 受阻 | 缺当窗技术原始目录；见 §5。 |
| SRC-ARXIV | [03-22 原榜](https://web.archive.org/web/20240322161809id_/https://arxiv.org/list/cs/new)、[03-25 原榜](https://web.archive.org/web/20240326000324id_/https://arxiv.org/list/cs/new)、[公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)及 DataCite 当窗和邻日正对照；北京周日无常规批次。未用邻榜作当日论文队列。 | 已检查 | 常规公告无当日批次；不证明站外首公开或所有修订。 |
| 表外：[Mistral AI Base 发布](https://x.com/MistralDevs/status/1771670765521281370) | 循具名线索定点核作者公告、CDN 权重、Instruct 卡片纠错和社区转换的精确版本；保留一个家族。不扫描 Mistral 每周目录。 | 已检查 | 本窗证据不足以给出训练归因或性能结论。 |

对 Base 转换的后端语义只打开相关 Transformers 精确版本的实现，不扫描其每周目录。没有需另审的会议发布、评测批次或按需版本事件；不扫描每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mistral 7B v0.2 Base 发布](https://x.com/MistralDevs/status/1771670765521281370) | 2024-03-24 | 旧 Instruct 权重不能代替精确的 Base → 新公开原始预训练权重且纠正父代说明，将标称 32K、RoPE 频率与去滑窗一起落实到同一身份 → 可用正确起点评估后训练，且须按实际 mask 和 KV 路径重做长窗验收；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#先拆开四种能力) |

## 4. 证据与知识整合

### [Mistral 7B v0.2 Base 发布](https://x.com/MistralDevs/status/1771670765521281370)

**当日新事件是 Base 权重的发布。** [作者帖子的平台原始载荷](https://cdn.syndication.twimg.com/tweet-result?id=1771670765521281370&token=ab)给出 `2024-03-23T22:50:01.000Z`（北京 03-24），链接 [Base 原始权重](https://models.mistralcdn.com/mistral-7b-v0-2/mistral-7B-v0.2.tar)与活动代码。当前 [Mistral 官方目录](https://docs.mistral.ai/models/mistral-7b-0-2)仍将 Base 与 Instruct 列为不同下载件；当次 CDN HEAD 验到对象存在，原包未完整下载或计算哈希。Instruct 仓早在 2023-12-11 创建。作者合入的 [Instruct 卡片 #70](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2/commit/41b61a33a2483885c981aa79e0df6b32407ed873)在 `2024-03-24T00:04:13Z` 更正 v0.1 父权重与 SWA 的旧描述：Instruct v0.2 来自 Base v0.2。该卡片纠错与 Base 发布同属一个家族，不算新 Instruct 权重；[v0.1 原论文](https://arxiv.org/abs/2310.06825v1)也不是本窗论文。

**长窗是模型和运行时的联合配置。** 作者披露 v0.2 标称 32K、RoPE θ 为 `1e6`、不使用滑窗；v0.1 的滑窗方案限制每步直接读的历史，以换计算和状态预算，远端影响可经多层传播，不是零可见性。固定 head 维度时 θ 改变 RoPE 的位置频率表，不能增添可见边；取消局部窗口才改变允许直接读取的历史。在按完整因果 Attention 实现且不另压缩或淘汰时，长序列的成对 prefill 工作量随长度平方增长，解码 KV 随保留历史线性增长。这是机制推断，不是该权重的性能实测。[活动指南的精确补丁](https://github.com/mistralai-sf24/hackathon/pull/1/files)把 θ 从固定常数改为由模型参数传入，保留 `10000` 默认用于原路径；其 [README 样例](https://github.com/mistralai-sf24/hackathon/blob/d9f22bd6c1d0a99df4077c9ac616ae3d8bb90b6d/README.md)仍用 v0.1，不能证明 v0.2 各条加载、训练和部署路径等价或可用。

**不要把转换配置当作者原包。** [社区首个权重快照](https://huggingface.co/mistral-community/Mistral-7B-v0.2/tree/3e3f3cf56deb1e741cd6e761e2a351bb03e29b8d)列出三个 safetensors 分片；[同版 config](https://huggingface.co/mistral-community/Mistral-7B-v0.2/blob/3e3f3cf56deb1e741cd6e761e2a351bb03e29b8d/config.json)将 `max_position_embeddings` 和 `sliding_window` 均设为 `32768`，同时用 `rope_theta=1000000.0`。次日北京才[显式改为 `null`](https://huggingface.co/mistral-community/Mistral-7B-v0.2/commit/a9c96452b03842672775338054f49f7b82c68854)。例如 [Transformers v4.39.1 的 FlashAttention 相关分支](https://github.com/huggingface/transformers/blob/v4.39.1/src/transformers/models/mistral/modeling_mistral.py#L381-L400)在支持滑窗的 FlashAttention、窗口非空且 KV 长度超过设定值时启用滑窗调用；这不能推成所有 backend 结果不同，也不能推成两份配置在所有请求下等价。连 [v0.1 的 Transformers 配置](https://huggingface.co/mistralai/Mistral-7B-v0.1/blob/27d67f1b5f57dc0953326b2601d68371d40ea8da/config.json)也有 `max_position_embeddings=32768` 和 `sliding_window=4096` 并存的例子，单字段甚至不能区分这两代读取规则。

能拿到确切 Base 后，可以设计 Base/Instruct 的分层对照或改用该起点做后训练；对照仍须对齐 tokenizer、输入/模板、目标、位置与 mask，并单列预测任务、指令任务及长距任务。未发现按相同训练数据和预算逐项隔离 θ、mask、预训练其他改变或后训练的受控对照；训练语料、配方、实际长序列曝光量及本次发布的目标硬件、量化、batch/concurrency、TTFT/TPOT、SLO、有效长距任务质量均不由该公告披露或验证。没有运行、没有从参数或模型名推导实际收益，也不把发布日写成机制发明日。

**Books：已有覆盖。** [Ch22 的四种能力](../../../../books/part-02-model/22-long-context.md#先拆开四种能力)已区分接受长度、位置有效性、任务利用和系统容量；[可寻址历史一节](../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)明确了局部 mask 改变直接读取边、与纯 IO 优化不同，并要求另验 KV 驻留和实际质量。本次是该设计合同的具体版本例，不改变既有知识边界，不改写书稿。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- [Kimi Blog](https://platform.kimi.com/blog)：现行 Blog、API 变更与组织仓不能补出 2024-03-24 官方日切。取得当日的官方 Blog/发布原件、等价同期快照或可定位的作者技术发布及时间后，只重开 SRC-MOONSHOT 行及关联筛选。
- [Z.ai Research](https://www.zhipuai.cn/zh/research)：当前目录和发布栏没有恢复当日的 2024 GLM 研究档，组织仓不能代替研究/发布入口。取得同日官方旧目录、快照或带可验证当日公开依据的具名发布后，只重开 SRC-ZAI 行及关联筛选。
- [Seed 论文和 Blog API](../_sources/daily-20240325/DISCOVERY.md#seed-分页)：短返 5 个论文条目和 29 个 Blog 条目，身份、日期不明，不能据此判断落窗。取得同日完整官方目录/快照，或能够还原短返记录身份及实际公开日期的原始发布后，只重开 Seed 范围。
- [MiniMax 研究](https://www.minimax.io/blog)：现行英中目录、Agent 技术博客与现存仓库创建搜索不能恢复当日技术档。取得 2024-03-24 官方研究目录/快照或带当日公开日的具名原件后，只重开 SRC-MINIMAX。
- 用户暂停：腾讯混元不访问、不代查；仅用户明确恢复授权后重开该来源本日切片。

窗外线索（不阻塞本窗）：社区仓 [#1](https://huggingface.co/mistral-community/Mistral-7B-v0.2/discussions/1) 的配置反馈始于北京 03-25 00:14:58，同日该仓改为 `null`；这里只用作本窗转换配置的版本反证，不将次日改动移入本窗或重计家族。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

复核唯一候选的公开事件和归属：作者平台原始载荷为 UTC 03-23 22:50:01，官方卡片变更合入为 UTC 03-24 00:04:13，均为北京 03-24。旧 Instruct、社区转存以及次日社区配置修订均不另计；资源头信息不是权重逐字一致的证明。校准了相邻产品案例、其它机构的历史切片及无当日常规公榜的正对照，没把零登记当全站没有首发。Ch22 的位置有效性、读取边和 KV 容量仍完整承载此处判断，不改书；6 分只对发布与纠错的实际边界加深。§5 留年目录、Seed 差额及暂停授权的精确边界。V3、链接与空白检查通过。
