# 2024-07-09 Daily：来源停点与初筛原件

目标窗口：北京时间 `2024-07-08`；UTC `[2024-07-07T16:00:00Z, 2024-07-08T16:00:00Z)`。时刻仅用于恢复边界；本日报不以时分秒筛选条目。腾讯混元整源、其他入口的混元不可分材料、指定 OpenReview 单项和 AI for Science 维持暂停；不经镜像或通用节点重新引入。

## arXiv 日期和主题边界

- [官方 CS 当窗原页回放](https://web.archive.org/web/20240708042014id_/https://arxiv.org/list/cs/new)在 UTC `2024-07-08T04:20:14Z` 抓取，正文三个榜头均是 **Monday, 8 July 2024**；[CDX 原件](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240708&to=20240708&filter=statuscode%3A200&output=json)指纹与回放原始字节复算同为 `WKSRNGAWFBSPO7YDCPC5TBHEP2NWOANQ`。New 630（`2407.03322` → `2407.04699`），Cross 93（`2310.02839` → `2407.04687`），Replacement 415（`1907.05940` → `2407.03089`）。榜期与 [2024 当时官方公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)的 EDT 周日晚 / 北京周一一致。抓取时刻不是精确公告时刻，论文的版次提交时刻也不是公开日。
- 原件中定位到 New/Cross/Replacement 各自末条，而非筛完广义 CS 的每一条；按 `CL/LG/AI` 的 model architecture、pre/post-training、tokenization、long context、reasoning/evaluation，`DC/AR/PL/OS/PF` 的 GPU/serving/cache、parallel/placement/recovery、edge accelerator，`CV/RO` 的 multimodal foundation、diffusion generation、world model/embodied/VLA，`IR/MA` 的 retrieval/rerank、memory、planning/agent 协作与同义表述取交集。先以 arXiv 根 ID 合并同一公告内的跨类，再读可能相关记录的题摘；New 与 Replacement 的事件分开。宽列表的 1138 个原始位置并非研究池或独立家族数。
- 标题释义补检优先选择容易漏的系统及表示命名，而非再启一份逐条工作队列。跨 `DC/AR/PL/OS/PF/MA` 的标题样本：Lazarus（弹性 expert placement，进入证据），Corki（具身实时控制，进入证据），Loki 与 PaSE（查到前发原件），NCPP `2407.03385`（通用 CPU predictor，无大模型服务/训练联系），`2407.03685`（通用 SSA 验证，不是大模型编译证据），`2407.04272`（推荐模型压缩通信，不因分布式训练标签自动入选），`2404.08826`（M/G/1 尾调度理论无具体大模型机制）；另核 `2407.04172` ChartGemma 的从图像生成而非从底表生成监督、`2407.04693` ANAH-v2 的迭代标注和 `2407.04681` 的空间视觉提示。类别命中不等于准入。

## 机构日历与停止位置

| 源 | 原始入口、停止位置与可支持结论 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml) 1435 个带日期条目（BJT `2015-12-11`～`2026-12-02`）；相邻窗口边界为 [CriticGPT](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4) `06-27T18:00+08:00` 与 07-10 条目 `14:30+08:00`；RSS 没有 07-08 条目。 |
| Anthropic | [Research](https://www.anthropic.com/research)、[Alignment Science Blog](https://alignment.anthropic.com/)、官方域 `after:2024-07-05 before:2024-07-11` 的模型/Agent/可靠性查询；对照 [第三方评估资助](https://www.anthropic.com/news/a-new-initiative-for-developing-third-party-model-evaluations)作者页 07-01；研究目录首屏不是 2024 年档，Alignment 列表只界定其公开可见子流。无当窗具名原文，保留 Research 日期切片断口。 |
| Google | [Google Research 2024/07 Blog](https://research.google/blog/2024/07/)末条 07-09，日期 07-09/16/18/18/22/25/26；另查 [DeepMind Publications](https://deepmind.google/research/publications/) 和两官方域主题查询锁定作者为 Google DeepMind 的 [`2407.04622v1`](https://arxiv.org/html/2407.04622v1)（当窗 CS New），[Google 年度原件](https://ai.google/static/documents/ai-responsibility-update-published-february-2025.pdf)仅支持月份和机构。不把 Research/DeepMind 的 Blog、研究成果目录和 arXiv 同家族重复计数；出版物目录的完整当日切片未恢复。 |
| Meta | [Meta AI Blog page 9](https://ai.meta.com/blog/?page=9)核到 06-20、07-23 相邻日期条目；[Meta 3D Gen](https://ai.meta.com/research/publications/meta-3d-gen/)作者页为 07-02，不能跟随 WAIC 或重现日留在本窗；官方域主题复检未得 07-08 独立原件；Blog 相邻记录不证明 Research 页的当日历史切片。 |
| Qwen | [Qwen RSS](https://qwenlm.github.io/blog/index.xml) 44 条，BJT `2022-11-14`～`2025-09-23`，近邻 [Qwen2](https://qwenlm.github.io/blog/qwen2/) 06-07、[Qwen2-Math](https://qwenlm.github.io/blog/qwen2-math/) 08-08；07-08 RSS 零。独立查同一 Tongyi 技术报告和原工件，见下表。 |
| DeepSeek | [更新日志](https://api-docs.deepseek.com/updates/)在 `date-2024-06-28` 与 `date-2024-07-24` 之间无日期条目；[ESFT 原论文](https://arxiv.org/abs/2407.01906v2)属于本窗 Replacement，不能拿 API 日志否定版本事件；[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)为较早家族，不并入。 |
| Moonshot | [Kimi 更新](https://platform.kimi.com/blog/posts/changelog) 07-01 → 07-10，无 07-08 技术项；[MoonshotAI 工件](https://github.com/MoonshotAI)只对长上下文/Agent 具名路线探针补检，不用现存组织页证明完整历史发布。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)和官方域 `GLM/CodeGeeX/WAIC + 2024-07-08`；[作者回顾](https://www.zhipuai.cn/en/news/108)是 07-10 发文，实际 CodeGeeX4 07-05 发布，不搬入本窗。研究目录未恢复日期切片。 |
| Seed | [Paper US 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)与同一端点 [Blog](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)，`x-tt-locale` US/CN 跨游标至 `has_more=false`。Paper US `0→20→40` 返回 19/18/10，CN 0/0/0，各声明 52；Blog US `0→20` 返回 2/0（总 31），CN `0→20→40` 返回 2/0/0（总 43）。可见 `PublishDate` 按 Unix 毫秒转 BJT，07-01～15 只有 US Paper 游标 20 的三条 `07-10`（Seed-ASR、IDA-VLM、LLaVA-NeXT-Interleave）；不足总量不能用零窗内返回归零。补 [火山引擎模型台账](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh) 限基础模型/语音 WAIC；缺当日未返回的论文与 Blog 日期页。 |
| ERNIE | [千帆开发日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年 7 月 `07-04 → 07-08 → 07-10`，本窗数据管理 SDK 文档更新一个参数说明、删除两个请求参数；未宣称训练或推理实现改动。[模型资产台账](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)模型入/退记录 07-04 → 07-11。另核 [百度智能云 WAIC 回顾](https://cloud.baidu.com/news/news_bcd448b8-4739-47a4-8429-ab06eb40ba53)的 07-05 实际发布。PaSE 为旧文再收录，千帆条目不替代 ERNIE 技术博客日期切片。 |
| Xiaomi MiMo | [官方 MiMo](https://mimo.xiaomi.com/)与 [MiMo 项目](https://github.com/XiaomiMiMo/MiMo)项目起始于 2025 年，2024-07-08 无本清单所列 MiMo 发布源。 |
| MiniMax | [中文 News p9](https://www.minimax.cn/api/news?page=9&locale=zh)到 `hasMore=false`，现存 WAIC 展台帖迁入日期 `2024-10-30T04:05:35.221Z`；[英 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)与 [Agent Tech](https://agent.minimax.io/docs/techblog)无可复查 07-08 历史技术日期段。展台预告不能证明目标日技术披露或缺失。 |

## 具名日期和代表性排除

| 身份 | 处置依据 |
| --- | --- |
| [Loki `2407.03583v1`](https://arxiv.org/abs/2407.03583v1) | [ACM HPDC 原出版](https://doi.org/10.1145/3625549.3658688)、[作者会稿](https://guanh01.github.io/files/2024hpdc-loki.pdf)早于 07-08；本窗 New 是 arXiv 再收录，同名同作者、同一硬件与精度伸缩核心，无本窗实质修订信号。 |
| [PaSE `2407.04001v1`](https://arxiv.org/abs/2407.04001v1) | [Baidu 作者仓库](https://github.com/baidu-research/PaSE)直链更早 IEEE 正式版；arXiv New 不重置首次公开。 |
| [百度 WAIC](https://cloud.baidu.com/news/news_bcd448b8-4739-47a4-8429-ab06eb40ba53)／[InternLM2.5 WAIC](https://www.shlab.org.cn/news/5443966) | 两篇网页 07-08，但正文回指文心 4.0 Turbo/千帆为 07-05、InternLM2.5 为 07-04，无同文可独立辨认的本窗技术发布。 |
| [FunAudioLLM 家族](https://arxiv.org/abs/2407.04051v1) | GitHub [SenseVoice #1](https://github.com/QwenAudio/SenseVoice/issues/1) 和 [CosyVoice #3](https://github.com/QwenAudio/CosyVoice/issues/3) 的 API `created_at` 分别为 `2024-07-05T01:38:22Z`、`2024-07-05T06:06:31Z`；后一条直接讨论已公开的官方 demo，二者证明最晚 07-05 的公开可见性，非所有型号的权重出库证明。[07-08 阿里云开发者社区介绍](https://developer.aliyun.com/article/1562292)称“近日”，不是首发。v1 是旧家族的汇总版论文事件；§2–4 主要给识别与合成模型分系统证据及串接示例，未发现受控的独立交互系统增量；不把组件实验再当作家族整链端到端证据。 |
| [CodeGeeX4 function-call demo](https://github.com/zai-org/CodeGeeX4/commit/b06faf7347479bb3159e517cf67be3bf79592990) | GitHub 默认分支提交检索 `add a function call demo` 返回 `2024-07-08T02:08:29+08:00`，精确 commit 对照 `2024-07-07T18:08:29Z`，只改 `function_call_demo/main.py`。只证明提交日期，不证明公开推送；同家族能力曾于 07-05 宣布，这里无新协议、训练或隔离行为的证据，不因 demo 单独入候选。 |
| C-ShipGen `2407.03333` / MiniGPT-Med `2407.04106` | 船体生成/领域诊断，停止于应用范围；不沿扩散或通用模型接口引入。 |
| CoMix `2407.03550` / VQA Corruptions `2407.03386` / M5 `2407.03791` | 漫画任务不改变评价设计；视觉腐化与文化语种任务有评价变化信号，查题摘及正文，保留可证实的局部协议边界，不能以新增类别或样本量本身视为机制贡献。 |
| `2407.03624` / `2407.03884` / `2407.03955` | 前置问题复述、既有 SOP+在线计划及 RAG meta-prompt 并不单凭其 QA/流程指标说明哪一执行假设改变。题摘后不进入全文遍历。 |
| `2407.03611` / `2407.03525` / `2407.03841` | 看了代码等价变换、去事实化时间推理和老对话生成器三类评价盲区；这些不是单纯排行榜，按对照局限检查后区别于当窗有直接机制对照的候选。 |
| 安全信号组 `2407.03391`、`2407.03876`、`2407.04108`、`2407.04151`、`2407.04215`、`2407.04295`、`2407.04482` | T2IShield 的防御性评价入候选，只保模型可见性、检测分布迁移与良性质量回归；Soft Begging 是特定模型内的 soft prompt 缓解，不能推出提示权威隔离，未给足可移植的边界；`2407.04151` 仅保若只测单轮不能声称已验证跨轮的设计负例，不引入依赖攻击构造的新流程；综述、攻击方法及其余不能分离的攻防环节不采用。操作链、复现路径、负载和示例不记录，不产生生产安全保证。 |

版本抽检：`2312.10105v4` 对 v3 与 `2406.06399v2` 对 v1 可提取正文仅版次行变化；`2406.01549v2` 补出版说明，`2406.14343v4` 可见改动为机构/措辞及图注，不改变任务生成/原评价；`2407.01509v2` 主要加示例、署名及附录解释，不重记 v1 的 benchmark。`2312.12379v5` 与 v4 的 Universal Expert、gating 正文按内容比对，不因章节重编号、排版或旧方法名出现就自动立项。明确变化的修订及其受影响范围见日报 §3–4。

Exact v1 非撤回 New 与重要 Replacement 的题摘不等于证据完成；精确正文与 Books 决定以日报 §3–5 为准。
