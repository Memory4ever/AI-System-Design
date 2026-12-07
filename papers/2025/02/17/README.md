# Daily Research — 2025-02-17

**规范：** V3
**窗口：** 2025-02-16 ～ 2025-02-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T15:27:01+08:00

## 1. 结论

从可核原始来源保留 **1 个候选家族、3 个发布事件**，均已完成相应证据审阅。llama.cpp 的 Q6_K 改动保留原量化格式、改变 Metal 解包实现；维护者的对照表显示，部分 prompt processing 受益，但同组的单序列生成对照未显示同类增益。另两个版本改的是运行资格：x86_64 macOS 不再启用可选 residency set 路径；Vulkan 为特定 RoPE 模式与输入步幅提供实现。前者不能外推成 decode 或服务加速，后两者也不证明全设备兼容。

长期判断已见 Ch49 的格式与 kernel 消费分责、执行计划接口验证，以及 Ch13 的多轴坐标身份。无 Books 写入，也没有待写项。腾讯混元及指定 OpenReview 对象按用户暂停边界不检；另有无法完整恢复的历史入口，均在 §5 隔离，未据此作零命中或无遗漏断言。arXiv 在本窗没有例行公告批次；NSA 的 2 月 16 日字段是提交日。

## 2. 来源覆盖

公开日按北京时间判断。[入口、日期原字段及代表性筛选记录](../_sources/daily-20250217/DISCOVERY.md)列明每项实际停止范围；未扫每周来源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research](https://web.archive.org/web/20250217102618id_/https://openai.com/research/)模型栏目、当前 Research Index 与 [API 更新](https://developers.openai.com/api/docs/changelog)的 2025 年 2 月段；原始 [Model Spec](https://openai.com/index/sharing-the-latest-model-spec/)标 02-12，日期限域补检无窗内新材料 | 已检查 | 无 |
| SRC-ANTHROPIC | Research 当期归档及 [Newsroom](https://web.archive.org/web/20250217192204id_/https://www.anthropic.com/news)窗前后两份快照，本窗最近条目仍为 02-14 MOU；以 02-10 Economic Index 与 02-24 extended thinking 确认相邻技术线索非当窗 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)检视 02-12 至 02-20，News 第 8 页追原稿日；[Google Research 月档](https://research.google/blog/2025/02/)的相邻可见日期为 02-13、02-19；检查 Publications 的 2025 年视图并做日期限域题名补检 | 受阻 | 可见 Blog 月档和 DeepMind 所选论文已检查，Google Research Publications 的旧日级条目需 §5 G1 |
| SRC-META-AI | 同期 FAIR Research 项目区与 [AI Blog 02-16](https://web.archive.org/web/20250216145238id_/https://ai.meta.com/blog/)、[02-17](https://web.archive.org/web/20250217061816id_/https://ai.meta.com/blog/)档首段；两份最接近可见日期均为 02-12，02-07 FAIR research artifact 非本窗 | 已检查 | 无 |
| SRC-QWEN | 官方 Blog [第 3 页](https://qwenlm.github.io/blog/page/3/)末条 QwQ-Max-Preview 02-25，[第 4 页](https://qwenlm.github.io/blog/page/4/)首条 Qwen2.5-Max 01-28；以两页相邻边界及日期限域查主要模型制品 | 已检查 | 无 |
| SRC-DEEPSEEK | [窗内主页](https://web.archive.org/web/20250215223234id_/https://www.deepseek.com/)到[窗后主页](https://web.archive.org/web/20250217020518id_/https://www.deepseek.com/)均指向 01-20 R1；官方更新、项目入口定点排查 NSA 和 OpenInfra，未得到本窗发布的原件，NSA 的 arXiv 日期落窗外 | 已检查 | 无 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)在 02-17 Kimi Latest 与此前文章之间无窗内条目，以 [changelog](https://platform.kimi.com/blog/posts/changelog)核 dated release；官方 [MoBA](https://github.com/MoonshotAI/MoBA)仓库创建亦晚于窗末 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及关联或无法隔离的对象；未访问、未走镜像或补检 | 受阻 | 仅在用户明确恢复授权后重开，见 §5 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[zai-org](https://github.com/zai-org)、[Release Notes](https://docs.z.ai/release-notes/new-released)及官方发展历程相关段；保留了 GLM-Zero-Preview 与 AutoGLM 沉思的窗外日期边界 | 受阻 | Research 与 release notes 未提供可还原 02-16 切片的历史发布索引，见 §5 G2 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[技术 Blog](https://seed.bytedance.com/en/blog)及 [GitHub](https://github.com/ByteDance-Seed)；官方 2025 年分页接口收敛到论文 02-17 ⇄ 02-13、Blog 02-25 ⇄ 02-12，两列均无窗内配置日期，查询和日期字段见来源记录 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)、[Research](https://ernie.baidu.com/zh/research/)与 [官方 GitHub](https://github.com/PaddlePaddle/ERNIE)报告入口，现存新站主题列表早端晚于窗口；官方材料确认 ERNIE 4.5/X1 是 3 月而非本窗 | 受阻 | 早期 4.0 系列技术发布日历未恢复，见 §5 G3 |
| SRC-XIAOMI-MIMO | [官方站](https://mimo.xiaomi.com/)与[首发项目](https://github.com/XiaomiMiMo/MiMo)；该公开项目仓库创建于 04-26，配套技术报告在 5 月，MiMo 系列公开研究来源当时尚未建立 | 不适用 | 无 |
| SRC-MINIMAX | [英语 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)与 [MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)；[原始公告](https://www.minimax.cn/news/minimax-01-%E7%B3%BB%E5%88%97)实为 01-15 | 受阻 | 现目录、原始公告和制品可证个别事件，不能覆盖旧日级窗口，见 §5 G4 |
| SRC-ARXIV | [当期官方公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与[两份](https://web.archive.org/web/20250215000533id_/https://arxiv.org/list/cs/new)同内容的[官方列表快照](https://web.archive.org/web/20250217002749id_/https://arxiv.org/list/cs/new)；主线分类共同无周六例行批，三段仍挂东部 Friday 14，只读日期和段界，另定点查 NSA 日期 | 已检查 | 无 |
| SRC-LLAMA-CPP | 按需：当期[主支时间邻域](https://github.com/ggml-org/llama.cpp/commits/master/?since=2025-02-15&until=2025-02-17)定位 b4724–b4731；按相邻标签和精确 PR 核公开事件，合格 3 项，未遍翻普通 PR | 已检查 | 无 |
| 表外：[SGLang](https://github.com/sgl-project/sglang/releases) | 定点查 #3604 与 v0.4.3 到 post2 的发布时间；同日是单配置故障报告，近邻正式版本均未落窗 | 已检查 | 无 |
| SRC-OPENREVIEW | 没有发现本窗实际的会议放榜批次或候选触发；指定对象排除在补检范围，未向 OpenReview 请求其材料 | 未触发 | 用户暂停的单一对象见 §5 |

其余按需入口无本窗相关触发。日期限域的搜索只用来定位原件，既不替代正式发布，也不从结果数量推来源覆盖。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：Q6_K Metal 解包、Metal residency set 与 Vulkan RoPE 发布](https://github.com/ggml-org/llama.cpp/releases/tag/b4724) | 2025-02-16 | 同一制品家族的 b4724/b4727/b4728 三事件；既有低比特格式不限定 kernel 消费成本，Q6_K 分阶段对照收窄性能判断；后两项改变特定平台和真实输入的运行资格。2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [量化与 kernel](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)、[执行计划验证](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)；`MODEL-POSITION-ENCODING` [多轴坐标身份](../../../../books/part-02-model/13-position-encoding.md#多轴与结构坐标需要显式身份)。x86_64 条件为版本事实，仅报告。 |

## 4. 证据与知识整合

### [llama.cpp：Q6_K Metal 解包、Metal residency set 与 Vulkan RoPE 发布](https://github.com/ggml-org/llama.cpp/releases/tag/b4724)

- **b4724 · Q6_K Metal（标准审阅）。** 原 [#11892](https://github.com/ggml-org/llama.cpp/pull/11892)的 [合并 diff](https://github.com/ggml-org/llama.cpp/commit/22885105a6b034abaf1c1471ad90fb2ae96146bb)仅改 `dequantize_q6_K`：旧版逐值处理高低位，新版将 16 位读取组成 32 位字，成组掩码、移位及重建；GGUF 权重格式、块尺度并未随之变化。作者在 M1 Max 对 Llama 8B、Qwen2 14B 的 Q6_K 做 `pp64`–`pp2048` 对照；维护者在 M2 Ultra 使用 `llama-bench` 比较 Llama 8B 与 Qwen2.5-Coder 7B、Q6_K 与混合含少量 Q6_K 张量的 Q4_K_M，给出了 `pp1`–`pp512` 与 `tg128`。相对基线只有受测 Q6_K 的部分 `pp` 点显示清晰收益；`tg128` 接近基线，Q4_K_M 变化也较小。测试是项目自测，不是等负载在线吞吐、请求延迟或质量证明；未披露生产 batch/concurrency、SLO、跨 GPU 对照及数值 parity。未自行复现。
- **[b4727](https://github.com/ggml-org/llama.cpp/releases/tag/b4727) · Metal 可选 residency set（兼容性例外深入）。** [#11904 的精确差异](https://github.com/ggml-org/llama.cpp/commit/c2ea16f260445d1f2bd9fee78fb8acb2b3aaaad4)只在 macOS 预处理分支添加 x86_64 排除，规避该目标上的可选 residency set 路径；对应 [当时报告](https://github.com/ggml-org/llama.cpp/issues/11903)给出一个不支持此能力的 Intel Mac/AMD GPU 配置。旧 guard 用 SDK 可编译条件，本例说明这并不保证具体设备兑现该能力。没有新增逐设备能力探测，也未验证全部 Intel Mac 或其他 Apple 平台，不据此给出性能、防故障或设备覆盖承诺。
- **[b4728](https://github.com/ggml-org/llama.cpp/releases/tag/b4728) · Vulkan RoPE（兼容性例外深入）。** [#11902 的精确差异](https://github.com/ggml-org/llama.cpp/commit/bf42a23d0a515a508aecf10fde1d52c5ed5104c6)原先拒绝专门的多轴/视觉模式和非连续 `src0`；本版为多轴与视觉模式分别分派匹配 F32/F16 的 pipeline，把 `sections` 和 `src0` 的两个维度步幅传给 shader。不同模式消费各自的位置轴、通道分段与旋转配对，不是靠接受算子名就能实现位置语义。结果检查路径会用 `ggml_rope_multi` 重建相应模式，这不是执行过的回归结果；只采用 patch 所示布局范围，不授予任意非连续视图或未披露 dtype 的正确性。尤其 `rope_multi.comp` 中未旋转尾部仍另走 copy 分支；不能把旋转分支使用 `s1/s2` 外推为全部读写路径的验证，也没有全模型性能对照。

三个事件到此分别支持局部 kernel 取舍或特定后端兼容性。Ch49 已区分低比特表示与真实 kernel 开销、接口合法性与数值验收；Ch13 已规定位置轴、通道分配与 checkpoint 位置契约不能省略。实验条件与版本差异留日报，不做新章节、性能数字转写或 Books 修改。

## 5. 缺口与下一步

以下为 **本窗终态保留项**，不用于正面证据，不支持 Books 或无遗漏断言。打开可用的当前入口、相邻官方材料与限域历史索引后，仍无法由空归档或日期邻域证实整段未发布。仅取得所列材料后定点重开相应一行，不重跑当日其他来源。

| 定点 | 缺少的原件、必要性与可接受的替代 |
| --- | --- |
| G1 · [Google Research Publications](https://research.google/pubs/) | 当前年级筛选、Blog 月档和 DeepMind 选择性论文目录均不能证明 Google Research 全部受关注的 02-16 事件。需原生可逐日查询结果、同期带日期的官方目录快照，或本窗具名论文的作者原始公开记录；只复核 Google Research Publications 对应题名，不影响已查的 Blog 和独立 DeepMind 入口。 |
| G2 · [Z.ai Research](https://www.zhipuai.cn/zh/research) | 现存目录的旧时内容无法还原 02-16 的 GLM/Agent/系统技术发布；里程碑和晚期 release notes 不够。需同期官方目录、可公开日期的旧 GLM release/model card 或具名作者原始发布，闭其日期与正文后重开 G2。 |
| G3 · [百度 ERNIE](https://ernie.baidu.com/blog/zh/) | 当期 ERNIE 技术门户/旧版模型日志未恢复，4.5/X1 晚于本窗不能证明旧 4.0 线没有事件。需 02-16 可追溯的官方研究目录、4.0 系列技术发布或制品日志；只重开 ERNIE 当日受关注技术切片。 |
| G4 · [MiniMax](https://www.minimax.io/blog) | MiniMax-01 原始公告证明 01-15 事件，不能覆盖 02-16 的模型、系统或 Agent 发布。需历史中/英文官方 Blog 列表或带日期的模型卡/发布说明，恢复同一事件身份后重开 MiniMax 这一行。 |
| 用户暂停 | `SRC-TENCENT-HUNYUAN` 整源及关联或无法隔离对象、一个指定 OpenReview 对象（`FDruZlKWUb`）。本窗无权获取或采用，只有用户明确恢复才按相应 ID 定点重开；不使用镜像和替代路径。 |

**窗外路由，不计本窗待办：** [DeepSeek NSA](https://arxiv.org/abs/2502.11089v1)的 arXiv 公开按官方时程与 DOI 登记约束为北京时间 02-18；不把 02-16 提交、后来收录或未证实的更早发布当本窗事件。如使用此 arXiv 事件，路由至 `2025-02-19` Daily；若得到更早带日期的作者正文，仅重开首发归属。官方 [Kimi Latest](https://platform.kimi.com/blog/posts/kimi-latest)与 changelog 均标 02-17，路由至 `2025-02-18` Daily，不在此窗审阅。

## 6. 复核

复核者：主会话（非本日报作者）

结论：通过

独立核对每日 14 个来源、具体项目取源和局限；检查 Seed 官方 API 的论文与博客分页日期边界及 arXiv 两份同内容周末历史页。对唯一材料家族的三个事件逐项核公开标签时间、精确 patch、证据边界和处置，抽查例行帮助文字、未落窗 PR/提交和无实现请求。Q6_K 的 pp/tg 对照不外推到在线吞吐，Metal guard 和 Vulkan 模式/步幅是限定的兼容性变化，不形成实机回归证据；现有 Ch49 与 Ch13 的相应机制已复核，不改书。V3 格式校验与语义验收各自独立，保留未恢复的官方目录而不假定零事件。
