# Daily Research — 2024-03-11

**规范：** V3
**窗口：** 2024-03-10 ～ 2024-03-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:47:27+08:00

## 1. 结论

本窗保留 1 个候选家族、1 个实现事件，已完成标准审阅：llama.cpp 在主线合入 GritLM 支持，让同一模型实例按任务选择非因果向量表示或因果生成。需要对齐的是注意力可见域、读取的输出和可复用状态，不只是权重或提示词。证据限于静态实现和串行示例，不证明检索质量、共享缓存加速或并发隔离。Ch42 已有覆盖，未修改 Books。

北京周日没有 arXiv 常规新公告批次：当窗原榜仍显示上一批，纽约周日 20:00 的下一批已是北京周一。机构目录的未恢复部分单列，不计成零命中；独立复核范围见 §6。

## 2. 来源覆盖

[发现记录](../_sources/daily-20240311/DISCOVERY.md)保留原始范围、停止点及筛选理由。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)与官网 03-08～03-13 定窗补检；03-08 是治理公告，03-05 文章的 03-11 更新是诉讼程序，均无当窗研究增量。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及[有历史记录的 News](https://www.anthropic.com/news?subjects=alignment)回溯到 03-13 Haiku→03-04 Claude 3；主线当窗未见新事件。 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind Research、Publications 定点查 03-08～03-13；[Google Research 3 月博客](https://research.google/blog/2024/03/)日期从 03-11 Chain-of-table 连到 03-08；核对 DeepMind 03-11 条目和 03-13 SIMA，均不在本窗。 | 已检查 | 无 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/research/publications/)、[Meta 3 月新闻](https://about.fb.com/news/2024/03/)和官方域定点查开放模型/表示学习；新闻档 03-14→03-04，具名 V-JEPA 研究首发在 02-15。 | 已检查 | 无 |
| SRC-QWEN | [Qwen Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)从 04-16 读到 01-25，靠窗条目是 03-28 MoE、02-04 Qwen1.5；同期模型更新未见当窗技术帖。 | 已检查 | 无 |
| SRC-DEEPSEEK | 官网研究入口、官方仓及 DeepSeek-VL 原稿/发布栏；技术稿 03-08 提交，03-11 历史原榜及 DOI 确认正文公告；模型家族发布也标 03-11，是另一事件。 | 已检查 | 无 |
| SRC-MOONSHOT | Kimi [Blog](https://platform.kimi.com/blog)、[API 更新记录](https://platform.kimi.com/docs/changelog)和组织仓；定窗仓库查询只有 Koishi 接入插件，创建记录明确早于本窗，正文定位为 API 接入。 | 受阻 | 现行公告没有恢复 2024-03-10 的历史目录切片，见 §5。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，本窗不访问也不以其它来源代查。 | 受阻 | 仅按用户明确恢复后的授权定点查，见 §5。 |
| SRC-ZAI | [中文/英文 Research](https://www.zhipuai.cn/zh/research)、[现行发布栏](https://docs.z.ai/release-notes/new-released)、官方组织仓；可读 Research 的日期字段只回到 2025-12，补查旧 CogView/ChatGLM 线索未恢复当窗目录。 | 受阻 | 当窗旧官方 Research/发布归档未恢复，见 §5。 |
| SRC-BYTEDANCE-SEED | 2024 官方论文 API 翻至 token 40，共可读 47/52；Blog 到 token 20，共可读 2/31；唯一可见本日卡片 #220 的原文身份是 2025 年论文，不计入本窗。查官方组织限定日期的仓库创建作为补检。 | 受阻 | 论文和 Blog 目录均有条数差额，见 §5。 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)、[千帆历史更新](https://cloud.baidu.com/doc/qianfan/s/tmh4stryt)、[ERNIE release](https://github.com/PaddlePaddle/ERNIE/releases)；千帆目录的近窗发布为 03-13→02-28，现行仓的公开 release 晚于本窗。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [MiMo 团队](https://mimo.xiaomi.com/)与[官方同名模型仓](https://github.com/XiaomiMiMo/MiMo)；小米 MiMo 公开模型线始于 2025，不泛化为小米当时没有模型项目。 | 不适用 | 无 |
| SRC-MINIMAX | 英/中文研究博客、Agent Tech Blog、MiniMax-AI 组织及[发行人历史里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)补查；现有页面未恢复当日技术条目。 | 受阻 | 作者档缺当窗逐日技术目录；组织仓定窗辅助查受额度影响，见 §5。 |
| SRC-ARXIV | 按美国东部公告日程/DST、[03-10 15:49Z 历史原榜](https://web.archive.org/web/20240310154920id_/https://arxiv.org/list/cs/new)和同窗 DataCite 登记交叉核验；原榜的 New/Cross-list/Replacement 仍属 03-08，下一批日期 03-11，无当窗常规公告，不把旧榜各分类当当天候选。 | 已检查 | 常规公告切片无缺口，不推断站外首次公开。 |
| SRC-LLAMA-CPP | 端侧双执行路径变更触发。GitHub 主线按源时钟截取后共 3 个合入事件，分页末索引 22 且无后页；保留 #5959，#5950、#5969 均在发现记录说明。 | 已检查 | 无 |

按需入口只定点排查实际线索：本窗实际触发 llama.cpp；邻期会议、评测及版本事件没有另构成本窗触发，未扩扫每周组。Seed 的会议信息只用于核对具名卡片身份，不扩扫 OpenReview。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：Add support for GritLM（#5959）](https://github.com/ggml-org/llama.cpp/pull/5959) | 2024-03-10 | 原先依模型默认注意力配置执行 → 同一可生成 checkpoint 的上下文可改写当前 mask 策略并调用相应输出 → 接入双用途模型须验收执行模式及状态隔离，而不只核对权重；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42（旧 Ch38）](../../../../books/part-05-inference-system/42-what-happens-during-inference.md) |

## 4. 证据与知识整合

### [llama.cpp：Add support for GritLM（#5959）](https://github.com/ggml-org/llama.cpp/pull/5959)

当窗事件是主线合入 [`bcebd7dbf62fd7b293d5ed089023e4e733269c71`](https://github.com/ggml-org/llama.cpp/commit/bcebd7dbf62fd7b293d5ed089023e4e733269c71)，不是 [GRIT 论文 v1](https://arxiv.org/abs/2402.09906v1) 的首次公开；后者的 arXiv DOI 在 2 月已登记。PR 合入时间 2024-03-10 15:56:30 UTC 对应北京 03-10 23:56:30。

[合入版核心实现](https://github.com/ggml-org/llama.cpp/blob/bcebd7dbf62fd7b293d5ed089023e4e733269c71/llama.cpp#L8537-L8598)把随上下文切换的 `cparams.causal_attn` 与模型能力属性 `hparams.causal_attn` 分开：前者决定 mask；因果分支按序列与位置限制可见 KV，非因果分支只放行本批同序列位置、遮蔽超出本批的缓存位置。后者仍参与 [KV 槽分配](https://github.com/ggml-org/llama.cpp/blob/bcebd7dbf62fd7b293d5ed089023e4e733269c71/llama.cpp#L8819-L8838)；切换 mask 不是把可生成模型的底层 KV 缓冲区撤掉。

[串行示例](https://github.com/ggml-org/llama.cpp/blob/bcebd7dbf62fd7b293d5ed089023e4e733269c71/examples/gritlm/gritlm.cpp#L25-L141)在同一个 context 中，表示分支清缓存，以非因果注意力计算逐 token 向量，平均池化时不计 instruction 位置并归一化；生成分支再次清缓存，切回因果 mask，取末位置 logits 做 greedy。示例初始化启用 embeddings 输出能力，不是每次重载权重或替换模型 head；instruction 位置不进池化，不等于这些 token 对上下文化表示不可见。它把同一份权重用于两条执行路径，但不把双向表示产物当作可追加的因果前缀。

证据是版本化代码、接口和小样例的静态审阅；没有同成本的性能/精度对照，也未运行复现。清缓存会放弃跨模式前缀复用；分别重算与读出、池化的端到端成本、硬件和精度敏感性、任意批形状及多请求并发隔离均未由该提交验证。原论文的 RAG 实验不能替此合入版证明收益。

**Books：已有覆盖。** [Ch42 的执行身份段](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份)已经要求共享 backbone 的检索/生成绑定 attention mode、输出读出和状态消费者，并在切换时清理或隔离不相容状态。合入版是这个边界的早期局部实例，没改变该设计判断；不新增书稿、知识节点或进度文件。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- 外部保留：Kimi [历史公告](https://platform.kimi.com/blog)和智谱 [历史 Research](https://www.zhipuai.cn/zh/research)的当日官方切片未恢复，现行页、组织目录及附近已知项目不能证实日级目录无遗漏。分别取得 2024-03-10 当日官方公告/Research 目录、等价同期官方快照，或带当日公开依据的具名原始发布后，只重开相应 §2 行及对应筛选。
- 外部保留：Seed [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)与[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true)已查至终止页，少返条目的身份、日期不明，不假定这些条目落窗。可接受当日完整官方目录/可读快照，或明确指出短返条目的作者公告及首公开日期；只重开 Seed。当日标签冲突卡片 #220 只有在出现有日期的同期原始正文或独立当日技术事件时才重开。
- 外部保留：MiniMax [研究目录](https://www.minimax.io/blog)只有后来的可见内容，发行人里程碑只支持月级判断；定窗仓库创建补检未取得正常响应。可接受 2024-03-10 官方技术目录/快照或具名原件及公开日，只重开 MiniMax 行；恢复 GitHub 正常额度后可补同一日期约束辅助查询。
- 用户暂停：腾讯混元的当窗历史入口未查询、不支持候选或覆盖结论；仅用户明确恢复此来源后重开当日该行。

窗外线索（不阻塞本窗）：DeepSeek-VL 的[官方模型家族发布](https://github.com/deepseek-ai/DeepSeek-VL#2-release)和[论文 v1 公告](https://web.archive.org/web/20240311040328id_/https://arxiv.org/list/cs/new)均在北京 2024-03-11，事件不同；论文的 03-08 提交不作为公开日。留给真实公开日的日报去重和独立准入。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

独立核对 arXiv 原榜、北京周日 DOI 空窗与工作日正对照、三项 GitHub 合入的时区和停点，以及 GritLM 精确补丁中当前 mask、缓存、输出及示例的区别。对照 #5950 的局部验证、#5969 的锁文件变更和 Seed #220 的目录／正文日期冲突，均不升格为新候选；旧论文与新合入不混计。Ch42 的实际状态契约已有覆盖，无书稿写入；不声称实现已运行、评测已复现或多请求隔离已验证。V3 单份校验与修改范围内空白检查通过；其余历史目录限制保留在 §5。
