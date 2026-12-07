# 2025-06-29 Daily 来源记录

检查日期：2026-11-23。仅覆盖北京时间 2025-06-28，自 06-27T16:00Z 起至 06-28T16:00Z，右端不含。不引用旧 Weekly。

## arXiv

[当时的公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)的正常公告为美东周日至周四晚上；本窗自美东周五 12:00 至周六 12:00。最近一期为北京时间 06-27，非本窗。[06-28 11:58:21 UTC 的官方 CS 页面副本](https://web.archive.org/web/20250628115821id_/http://arxiv.org/list/cs/new) HTTP 200、2,154,351 bytes，页头仍为 Friday, 27 June 2025，718 条旧列表，不把它作为本窗候选。DataCite 的 `prefix:10.48550 AND registered:[2025-06-28 TO 2025-06-28]` 返回 0，仅为 UTC 目标日登记旁证，不用于证明站外事件为零；精确 UTC 半开窗口查询超时。此日没有发现具名、同窗新宣布的学术来源。

## 机构候选与排除

- [Seed-1.6-Embedding 简体中文首方技术文](https://seed.bytedance.com/zh/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched)及[同次英文版本](https://seed.bytedance.com/en/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched)同为 06-28，归同一家族。日期属于技术披露，不从 API ID 后缀倒推上线日。已有文本／图像／视频双塔、EOS 读出、分阶段 InfoNCE 和输出宽度细节；只核具体接口和分阶段目标，不从榜单断言机制增益。
- [Qwen 页二](https://qwenlm.github.io/page/2/)的方言 Qwen-TTS 为 06-27、Qwen VLo 为 06-26；不把现有后发目录的重新展示当本窗技术公开。
- [OpenAI API](https://developers.openai.com/api/docs/changelog)六月段最后为 06-27 Priority；[Anthropic Engineering](https://www.anthropic.com/engineering)的 06-26 tools 文章在窗外，无理由重开其证据。
- [Anthropic 原始 Research 快照](https://web.archive.org/web/20250628143917id_/https://www.anthropic.com/research)本窗 22:39 BJT 抓取，gzip 解码后最新具名 Project Vend 的 `publishedOn` 显示 `2025-06-27T06:05:00.000Z`。初筛把这个索引字段当早班公开时间；纠正：它只能证明该 CMS 记录带此字段。[TIME 独家报道](https://time.com/7298088/claude-anthropic-shop-ai-jobs/)说明发布前获独家材料，公开稿为 `2025-06-27T16:00:00Z`；[Anthropic 公告](https://x.com/anthropicai/status/1938630297756876837)的[原平台 JSON](https://cdn.syndication.twimg.com/tweet-result?id=1938630297756876837&lang=en&token=0)中 `created_at=2025-06-27T16:07:35.000Z` 且 URL 指向 `project-vend-1`；[原件存档](https://web.archive.org/web/20250627180741id_/https://www.anthropic.com/research/project-vend-1)在 `18:07:41Z` 返回 HTTP 200。三条正向公开证据同落北京时间 06-28，据此纳入第一期；不给正文虚构精确公开分钟，也不把后续实验或模拟器另计为当天候选。
- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)本窗邻条为 06-30 与 06-26，仅证明抓取到的 RSS 范围；[MiniMax 原始 News 快照](https://web.archive.org/web/20250622044642id_/https://www.minimax.io/news)可核 M1 与 Hailuo 02 的早期披露，但早于本窗。智谱 Research 的历史可用性回指 2026-06-28 快照，不当 2025-06-28 历史原件。
- 对 Qwen3、DeepSeek-R1、Kimi-Researcher、ERNIE、MiMo-VL、MiniMax-M1 的官方 GitHub `commits` 分别限定 `since=2025-06-27T16:00:00Z&until=2025-06-28T15:59:59Z&per_page=50`，回空列表，仅作具名仓库证据。初查 Seed Blog 的 `article_type=2&page_token=20` 返回 Seed1.6-Embedding `PublishDate=1751040000000`（北京时间 06-28 目录日期字段）；地区切片和正式分页停止位置见下。
- [DeepMind Robotics On-Device](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices/)明列 06-24；[Google 六月 Blog](https://research.google/blog/2025/06/)的 06-27 推荐与 06-30 ETA 两条不移入 06-28。指定 OpenReview 单件和同身份替代端点未查询。腾讯混元整源及替代路径按用户要求不查。
- [LMCache 上游版本线](https://docs.lmcache.ai/v0.3.7/getting_started/installation.html)显示 v0.3.1 为 06-25、下个 v0.3.2 为 07-14。06-28 社区转发未给出同窗新增实现、发行版或受控测试，不按 PR/Release 入选，亦不引用其倍率。
- ERNIE 技术博客现有历史最早显示 06-30 正式开源；[llama.cpp 模型支持 PR](https://github.com/ggml-org/llama.cpp/pull/14408)是独立上游兼容事件，不能据此倒推原模型权重或系列技术报告日期。

## 工程查询

GitHub API `/search/issues` 的 `q=repo:<slug> is:pr is:merged merged:2025-06-27T16:00:00Z..2025-06-28T15:59:59Z`，`per_page=100`。三处分别返回 llama.cpp 7、JAX 17、TensorRT-LLM 5；均未分页。仅围绕当窗有具名触发的设备后端／转换、算子 lowering、并行语义及推理兼容，标题后定点核相关 diff 和 merge 字段，不扩到 Weekly 组。29 是发现记录数，不是最终分母。

- [llama.cpp](https://api.github.com/search/issues?q=repo%3Aggml-org%2Fllama.cpp+is%3Apr+is%3Amerged+merged%3A2025-06-27T16%3A00%3A00Z..2025-06-28T15%3A59%3A59Z&per_page=100)：#14432 09:35:41Z、#14410 06-27 18:42:02Z、#14408 14:08:21Z、#14378 15:36:40Z、#14333 15:17:10Z进入首批技术核验；#14431 更换 Windows CI/打包 runner 未引入新执行机制；#14427 shader debug 定义修正仅添故障定位可见性，非运行接口或数值改变（核 diff，留下纠错排除）。
- [JAX](https://api.github.com/search/issues?q=repo%3Ajax-ml%2Fjax+is%3Apr+is%3Amerged+merged%3A2025-06-27T16%3A00%3A00Z..2025-06-28T15%3A59%3A59Z&per_page=100)：按 sharding 输出合同、mutable `scan`、Mosaic dtype/布局分支、Pallas 复制/等待、collective shutdown 分组；`#29826` build target 边界、`#29820` IR dump 缺省、`#29793/#29790` roofline 注册/dtype 接受不作运行机制。`#29796` 的实际回退为 Mosaic TPU 浮点拓宽/截断分支及 Cloud TPU 兼容界，不将 PR 的泛化 `Reverts` 标题推为 semaphore 修复。
- [TensorRT-LLM](https://api.github.com/search/issues?q=repo%3ANVIDIA%2FTensorRT-LLM+is%3Apr+is%3Amerged+merged%3A2025-06-27T16%3A00%3A00Z..2025-06-28T15%3A59%3A59Z&per_page=100)：#5445 06-27 20:39:40Z、#5412 22:48:33Z、#5013 21:10:35Z、#4875 18:33:11Z（北京时间均 06-28），核接口或机制。#5553 17:15:04Z 仅跳过一项明确配置的 accuracy 用例；无公开根因补丁，不当成支持、修复或安全保证。

## 机构补查与停止位置

- [Meta FAIR 官方目录第 8 页](https://ai.meta.com/global_search/?page=8)的相关相邻出版条目，Seamless Interaction（06-27）与 ASTRO（07-01）；[前者官方博客](https://ai.meta.com/blog/seamless-interaction-natural-conversational-dynamics)也标 06-27。两条不是本窗新增。
- [Kimi Platform Blog](https://platform.kimi.com/blog)目录由 07-11 K2 回溯到 05-06 长思考 API；同时核具名 Kimi-Researcher 仓库切片。 [DeepSeek 官方日志](https://api-docs.deepseek.com/updates/)日期分隔 R1-0528 与 V3.1；命中另一年（2024-06-28）的 V2-0628 不误作 2025。 [MiMo 官方目录](https://mimo.xiaomi.com/)论文 07–08 号到 06-04 MiMo-VL 与 05-12 MiMo；06-04 的最新邻条在可见排序中是 09-19 MiMo-Audio；同时核具名仓库，未把它们当站外首公开证明。
- Seed 复查：[论文 `article_type=1` 原接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=true&count=20&page_token=0)和 [Blog `article_type=2` 原接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=true&count=20&page_token=0)加 `x-tt-locale: US`。论文实际返回 18 条（`total=94`），目标点邻条 07-04 手部重定向、06-27 Hessian、06-26 Active Reward Modeling；确认第 2 页 20 条，最晚 06-20，之后不作逐篇审阅。Blog 实际第一页 18 条（该 locale `total=45`），07-14 → 06-28 Embedding → 06-25 Seed1.6 Techniques，第二页 18 条从 06-18 起；同 ID 或同 slug 的中英正文不重复。并行探查的 token 40 均仅有更早条目，不属于必要审查范围。
- [DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/)显示 07-01 Rethinking Example Selection 与 06-26 Performance Prediction，夹住目标日期，但这是机构精选；[Google Research Publications](https://research.google/pubs/)显示 2025 年级过滤值，非日级可查列表。[MiniMax Agent Tech Blog](https://agent.minimax.io/docs/techblog)转向现行 Code Research，当前正文不见 2025 日期切片。
- 明确不做窗口之外的历史搜罗。对 Google Research 出版索引、智谱和 MiniMax 隔离未恢复的分段；没有具名当窗待准入的论文。重新查看以原始目录/分页或具名原件的新证据为触发，不从当前站点无结果推为当年不存在。对用户排除的整源、单件及替代入口，不查询、不作覆盖或日期判断。

## 具名工程裁决

上面三个 API 查询均用合并事件 `pull_request.merged_at`；PR 创建与 merge 不等价。候选取合并态差额，不断言这是补丁首次可见或首次打包。不引用测试状态图标代替实测；以下为北京时间对应当窗的原 UTC 字段。

| 仓库与已筛选家族 | 精确合并或版本依据 | 留下的证据 |
| --- | --- | --- |
| [llama.cpp #14408](https://github.com/ggml-org/llama.cpp/pull/14408.diff) | `2025-06-28T14:08:21Z` | `convert_hf_to_gguf.py`、GGUF 常量、`load_hparams`/`load_tensors` 和模型图；只接入该 dense 0.3B 格式 |
| [JAX #29505](https://github.com/jax-ml/jax/pull/29505.diff) | `2025-06-27T17:36:01Z` | `jaxlib/xla_client.py` 的 GPU client 参数；非新的通信算法 |
| [JAX #29713](https://github.com/jax-ml/jax/pull/29713.diff) | `2025-06-27T18:45:57Z` | `pipeline.py` 两路径中的输出回写、group commit / final wait 与无输出回归 |
| [JAX #29817](https://github.com/jax-ml/jax/pull/29817.diff) | `2025-06-28T14:28:02Z` | `loops.py` 可变余切参考的 cotangent 转置与 `mutable_array_test.py` |
| [JAX #29700](https://github.com/jax-ml/jax/pull/29700.diff) | `2025-06-27T21:42:55Z` | TPU 布局及 canonicalization 条件分支，FP8 格式/代际 guard 来自 diff，而不是标题里的 faster |
| [TensorRT-LLM #5013](https://github.com/NVIDIA/TensorRT-LLM/pull/5013.diff) | `2025-06-27T21:10:35Z` | `moe_kernels.h/.cu`、插件和测试中的专家尺度旗标与索引；预量化限制及单尺度分支 |
| [TensorRT-LLM #5412](https://github.com/NVIDIA/TensorRT-LLM/pull/5412.diff) | `2025-06-27T22:48:33Z` | `create_moe.py`、`fused_moe_cute_dsl.py`、`moeUtilOp` 接口、量化/router 限制及对照测试 |
| [TensorRT-LLM #5445](https://github.com/NVIDIA/TensorRT-LLM/pull/5445.diff) | `2025-06-27T20:39:40Z` | C++ 输出约定、Python response、配置传播和测试限定的 token 计数接口 |
| [TensorRT-LLM #4875](https://github.com/NVIDIA/TensorRT-LLM/pull/4875.diff) | `2025-06-27T18:33:11Z` | `convert_checkpoint.py` 移除内嵌目标转换参数、读已转换目标配置，`examples/redrafter` 保留具体 Qwen/FP8 用例 |

另外 20 条合并记录不进候选表。其中信号型排除看差额，不只看 `fix`、`revert` 标题：

- **llama.cpp 余 6 条。** [#14432](https://github.com/ggml-org/llama.cpp/pull/14432.diff)原构造函数中局部变量遮蔽 CANN context 的 `async_mode`，改为给成员赋值；恢复原开关意图、没有定义新的执行方式，不把日志等同设备真的按需异步。[#14410](https://github.com/ggml-org/llama.cpp/pull/14410.diff)给 graph context 基类加 virtual 析构；局部对象生命周期纠正，不改变模型图数据流。[#14378](https://github.com/ggml-org/llama.cpp/pull/14378.diff)为非连续 F16/F32 copy 恢复按 stride 的 dispatch，另放宽若干 Vulkan matmul 的 BF16 断言；不等于任意 stride 或 BF16 路径通过测试，保留为该后端派发修正。[#14333](https://github.com/ggml-org/llama.cpp/pull/14333.diff)以同一递归 mutex 保护 pinned buffer 表增删查，修容器并发访问，不提供新的 host/GPU 所有权或传输协议；不从锁覆盖推断无全部竞态或生产可用。[#14427](https://github.com/ggml-org/llama.cpp/pull/14427.diff)将 debug 开关传给独立 shader generator 的 CMake，只改诊断构建；#14431 变更 Windows CI runner，不改推理接口。
- **JAX 余 13 条，sharding/运行库 6 条。** [#29827](https://github.com/jax-ml/jax/pull/29827.diff)将 sharding 传播并入已有 `multi_broadcast_in_dim`，是原变换链重构；[#29823](https://github.com/jax-ml/jax/pull/29823.diff)为 `.at().add()` 的 Auto axes 保住输入 sharding，避免把现有放置规则误当新规划器；[#29816](https://github.com/jax-ml/jax/pull/29816.diff)与[#29814](https://github.com/jax-ml/jax/pull/29814.diff)分别把既有的显式输出 sharding 合同贯通至 `matmul` 和 array creation，属于新增 API 接入点，不新增 placement 决策、通信算法或性能证据；[#29798](https://github.com/jax-ml/jax/pull/29798)只以 transfer guard 检查已存在复杂 mesh 间重分片路径，未改变算法；[#29784](https://github.com/jax-ml/jax/pull/29784.diff)删除 IFRT 旧版本 dtype 守卫，旧 XLA 条件分支退场，不是新增精度执行机制。
- **JAX 余 13 条里的 Mosaic 3 条。** [#29796](https://github.com/jax-ml/jax/pull/29796.diff)恢复 Mosaic TPU `extf`/`truncf`、常量折叠和 `is_cloud_tpu_older_than(2025,6,29)` 的兼容分流，还是已知 dtype 兼容路径的重置；没有新数据流或运行测量，不能称 semaphore 修复。与另项 #29700 不捆绑成一个事件。[#29729](https://github.com/jax-ml/jax/pull/29729.diff)把已有 packed `(1,128×packing)` ↔ `(packing,128)` 的局部分支扩到反向，仍走既有 unpack/pack，不提出另一种 tiling 决策。[#29661](https://github.com/jax-ml/jax/pull/29661.diff)添窄 bitwidth scalar prefetch 测试，相关非 interpret 路径预期异常；未加 backend 实现，不是硬件支持证明。
- **JAX 余 13 条里的构建/工具 4 条。** #29826 拆 `checkify` 构建规则；#29820 选 StableHLO 为 IR dump 默认值，影响诊断输出而非 lowering；#29793 把 dispatch primitive 加入 roofline 记录，#29790 让 `RooflineShape.dtype` 接受 PRNG key 型别；不改变硬件执行或提出新的性能模型。
- **TensorRT-LLM 余 1 条。** [#5553](https://github.com/NVIDIA/TensorRT-LLM/pull/5553.diff)仅将 DeepSeekV3Lite 四卡 `ep4`、FP8 KV、attention DP、CUDA Graph、overlap scheduler 的一个组合写入 accuracy waiver；未修 kernel，失败根因未公开，不保证该组合或其他配置的正确性。

首批独立准入校准：Codex `/root` 同意 Seed、中间表的 #14408、#29505、#29713、#5013，以及首批排除 #14427、#5553、社区 LMCache。独立复核提供了 Project Vend 的作者公开发帖线索，作者重新对照第一期原件和日期。定稿候选池为 11 个家族，20 条工程排除按上表/说明可重放；首批校准不替代剩余候选、纠错排除和来源全窗的日级复核。
