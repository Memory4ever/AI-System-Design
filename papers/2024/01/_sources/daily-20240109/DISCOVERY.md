# 2024-01-09 Daily 首批发现

北京时间来源日 2024-01-08（UTC `[2024-01-07T16:00Z, 2024-01-08T16:00Z)`）；2026-12-03 13:34–13:36 +08:00 核查。作者待非作者校准，未使用 Catchup 或恢复混元。

实读共享的 [20240108050344Z 原榜](https://web.archive.org/web/20240108050344id_/https://arxiv.org/list/cs/new)，810618 bytes，SHA-256 `daeef560f9f5b5dcc2081a26d9049941d3863551c38deaddf86ff9940d6e7af3`，H1 Computer Science，三段 Mon, 8 Jan 24，218 New/29 Cross/166 Replace，共 413 唯一。筛注册的 12 类及交叉的架构、模态表示/生成、扩展、分布式状态/编译、训练优化、规划、评估、检索等主题，至三栏末项；人工读下列和代表初排的完整题摘，不审无关条全文。

| 首批 New 线索 | 约束 → 具体增量 → 待核 |
| --- | --- |
| [Compressed 3D Gaussian Splatting](https://arxiv.org/abs/2401.02436v1) | 存储与光栅渲染成本限制可交付 3D 表示 → 敏感度分组、VQ 与 QAT → 画质、真正传输量与 GPU 渲染路径分别验，静态视图不等世界状态。 |
| [Adapting VLMs with Text Descriptions](https://arxiv.org/abs/2401.02460v1) | 类级文本对具体图像的正例关系太粗 → bag-level 训练而非只拼属性文本做推理 → 目标类未见、视觉/地理先验、任务域收益分开。 |
| [CoCoT for Multi-image LMMs](https://arxiv.org/abs/2401.02582v1) | 多图来源之间串扰 → 比较再回答的提示和分开两种匹配任务 → 核来源定位是否真的改善，等提示费用与对照范围。 |
| [Hierarchical Diffuser](https://arxiv.org/abs/2401.02644v1) | 离线规划的长轨迹采样昂贵 → 高层稀疏子目标条件化低层的细轨迹 → 查离线 OOD 样本和实执行不是同一验收；只看非攻击/非现实暴力环境。 |
| [Infinite-LLM](https://arxiv.org/abs/2401.02669v1) | 长上下文请求的 KV 容量和 attention 工作量负载不均 → DistAttention 分段计算、全局调度缓存 → 区分跨机归约、KV 迁移与 CPU/GPU 异构，核吞吐和上下文上限的真实条件。 |
| [Progressive SDXL Distillation](https://arxiv.org/abs/2401.02677v1) | 只缩模型会损生成质量 → 逐层移除 U-Net 块并以中间监督蒸馏 → 先区分早期 SSD/Vega 工件与本稿机制，核总成本与取舍。 |
| [PESC](https://arxiv.org/abs/2401.02731v1) | Dense 继续 SFT 共享容量有限 → adapter 区分复制的 MoE 专家且主体权重可冻 → 激活参数、部署全量参数与通信开销分开。 |
| [OCI](https://arxiv.org/abs/2401.02814v1) | 对象语义与相对位置分布脱节 → 用 MLLM 给对象位置增强指令、共享视觉特征 → 在受控抓取任务核指令及特征分别贡献，不延伸暴力用途。 |
| [ASR word-confusion networks](https://arxiv.org/abs/2401.02921v1) | ASR 只传 top-1 隐藏歧义 → 将 lattice 中可竞争词传给语音理解 → 查失败随误识别率/提示预算如何变。 |
| [ADMM layer pruning](https://arxiv.org/abs/2401.02938v1) | 剪枝后全量再训练贵 → 对固定/迭代 mask 做逐层更新 → “optimal” 只核局部目标，稀疏部署速度另验 kernel。 |
| [DeepSeek LLM](https://arxiv.org/abs/2401.02954v1) | Scaling 外推受语料条件约束 → 报告把预训练数据质量、尺度拟合及后训练评测拆开 → 对照 token 预算和数据变化，不把 2023 权重制品当 01-08 技术稿首发。 |
| [Denoising Vision Transformers](https://arxiv.org/abs/2401.02957v1) | 视觉 feature grid 可能编码位置伪影 → 跨视图特征一致性提取 teacher，再用可学去噪器外推 → 核位置成因与观察矫正，避免把“所有 ViT”当经验结论。 |

代表初排：`2401.02643` 训练/部署综述的摘要仅分计算、网络、存储，无新对照或明确决策反例；`2401.02777` 已有 ReAct 的双记忆组合应用于销售对话，未给不同持久化、可追溯或权限选择的对照，待非作者校准；`2401.02797` 属暂缓领域；`2401.02727` 的攻击优化不展开。Cross 的 `2401.02509` 需检查是否只讨论意识类比，不由 Memory 标题拉入架构研究。Replace 如 `2305.13301`、`2311.01282`、`2312.04889`、`2312.07910`、`2312.10997`、`2312.11514` 待精确榜配版本和实际变更，先行去重。

DeepSeek `2401.02954` 具名同日原榜已确认，不能以 UTC 01-05 提交或现行报告的日期字段替代公告。已有旧权重及其日期证据作为另一事件处理；具体训练稿的最早正文仍按作者/公开原件查。其他到期机构入口、按需触发及未筛主题待补，不宣称全天覆盖。

## 作者接续与首批交接

执行授权：当前对话负责 **2024-01-09 单日作者稿**，北京时间 01-08 来源窗；请主协调者安排早期独立准入，不由作者代签。只写[日报](../../09/README.md)和本目录，不写 Books/Learning State，不领新日，也不改原段。下文是作者推进记录，不是非作者回执。

**首批准入：16 个暂定家族。** 重算原榜 413 个连续编号、唯一身份与摘要清单；网页首尾均 1–413，三栏同写 Mon, 8 Jan 24，无下一页，SHA-256 与原段相同。上表 12 份精确 v1 完整题摘重取并绑定榜号：N14、N26、N59、N86、N104、N108、N134、N164、N204、N209、N216、N218。另有下述 5 个公开合入，共 4 个工程候选家族；#3856 与 #4815 合为 Self-Extend 实现家族。审阅类型可按[日报 §3](../../09/README.md#3-候选与判断)核，但此批不是正式证据验收。

**代表排除、边界与替换。** N85 `2401.02643v1` 是训练/服务系统分类综述，完整题摘无独立对照或改变选择的反例；N152 `2401.02777v1` 的 ReAct 派生双记忆报告以销售对话的初步评估为主，现有题摘未拆出对通用持久化或状态控制的独立贡献，留给首批抽核；C222 `2401.02509v1` 讨论记忆与意识类比，无新增基础模型机制或可证比拟，只留范围排除。N157 `2401.02797` 为暂缓领域，N132 `2401.02727` 仅记录攻击主题、无采用和技术细节。仍可定点核的 Replace：R295 `2305.13301v3→v4`、R354 `2311.01282v3→v4`、R372 `2312.04889v1→v2`、R376 `2312.07910v1→v2`、R380 `2312.10997v3→v4`、R382 `2312.11514v1→v2`。提交版本史已与榜位对上，尚未以确版变化判断重要性，故不计入 16。

**早制品与报告。** [DeepSeek 67B base](https://huggingface.co/deepseek-ai/deepseek-llm-67b-base/commits/main) 2023-11-29 04:51:45Z 已有 `ff93d889` 的权重上传，旧 card 已有 67B/2T 等说法；[报告 v1](https://arxiv.org/abs/2401.02954v1)的 01-05 18:59:13Z 是提交，与 01-08 N216 公告不同。公开 [#27](https://github.com/deepseek-ai/DeepSeek-LLM/pull/27) `mergedTime=2024-01-08T06:22:03Z`、`867e0f68` 只有 README 的 BibTeX 由 2023 项目指到报告，不另计发布。SSD-1B 的 `b6bb0305` 为 2023-10-19 05:23:21Z，Vega 的 `2d1bd507` 为 2023-11-30 19:17:40Z；[SSD 旧卡](https://huggingface.co/segmind/SSD-1B/blob/73290d64723f237ee5f61735ceaa78ad0444a53a/README.md)和 [Vega 旧卡](https://huggingface.co/segmind/Segmind-Vega/blob/ecfa8a6353a08c6253bdf7e9a5d5a21d0772956f/README.md)已讲多教师蒸馏及速度宣传，不能在 N108 重计。两份报告仅对技术稿的新增比较拟准入；发现可定日的同核心旧正文时只重开该项差分。

### 公开工程合入

[llama.cpp 主线](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-07&until=2024-01-09)结构化切片 27 条、无下一页，北京窗内 8 条；前后邻接 `9dede37` 与 `a9a8c5d`。用各公开 PR 的 `mergedTime`、`mergeCommitSha` 对应主线和补丁，非把提交者时钟当公开事件。

| PR | 实际公开合入（UTC） | 证据边界 |
| --- | --- | --- |
| [#4809](https://github.com/ggml-org/llama.cpp/pull/4809) | 2024-01-07T16:24:08Z，`d5a410e` | CUDA f32/f16 单值转换、成对反量化网格及浮点取行索引纠错；未测性能。 |
| [#4812](https://github.com/ggml-org/llama.cpp/pull/4812) | 2024-01-07T16:59:02Z，`226460c` | 基准配置映射到 `offload_kqv` 并记录，不新造 offload runtime。 |
| [#3856](https://github.com/ggml-org/llama.cpp/pull/3856) | 2024-01-08T09:14:05Z，`b0034d9` | 合成长上下文诊断，同时加入 `llama_kv_cache_seq_div` 原语，不能只按示例题名排除。 |
| [#4815](https://github.com/ggml-org/llama.cpp/pull/4815) | 2024-01-08T09:18:33Z，`52531fd` | 普通 main CLI 消费序列位置变换；与 #3856 同家族。 |
| [#4773](https://github.com/ggml-org/llama.cpp/pull/4773) | 2024-01-08T15:02:32Z，`dd5ae06` | IQ2_XXS 类型/格式和后端执行；须另验实际兼容、质量、速度。 |

余三项是两个文档引用/README 与 [#4822 Swift 包装](https://github.com/ggml-org/llama.cpp/pull/4822)，后者尚待核上下游构建影响，不把其静态排除列表当用户可见故障证明。

## 具名修订补核

保留上面的 16 项首批独立复核边界。以下按 01-08 原榜的 R 身份锁定确版，取各一对一手版本正文定点差分，提出三项**补充准入**；均不把旧家族本体或未核数据换版重计：

| 榜位及确版 | 作者判断 |
| --- | --- |
| R295 [DDPO v3](https://arxiv.org/html/2305.13301v3) → [v4](https://arxiv.org/html/2305.13301v4) | **拟收重要修订。** 新 App. B/C 分别比较仅推理引导和 DPOK，并把训练 reward 与另一评价分开。App. B 的 T1 只在一个提示的 50 个样本报告 Universal Guidance 6.14±0.05 / DDPO IS 6.63±0.03；App. C/Fig. 8 抄录 DPOK 在 20k 次 reward 查询的一点，不是独立等算力重跑。允许核「优化在哪一阶段付费」与评估分歧，不推普遍风格、收益或上线成本。 |
| R354 [FlashDecoding++ v3](https://arxiv.org/html/2311.01282v3) → [v4](https://arxiv.org/html/2311.01282v4#S6) | **拟收数表/汇总边界更正。** 摘要/结论对 AMD 相对于 Hugging Face 的最大数由 2.18× 改 3.93×，§6 的 NVIDIA 平均对照也调整，例如 OpenPPL 1.34×→1.24×，A100 对 FlashDecoding 的括注 1.37× 保留；不把单卡数当跨卡均值。三项核心机制在 v3 已有，未证重跑或改变哪一实现。后续复核 Figs. 10–13 的不同设备/模型/基线，不取最大值当通用收益。 |
| R372 [KwaiAgents v1](https://arxiv.org/html/2312.04889v1#A2.E8) → [v2](https://arxiv.org/html/2312.04889v2#A2.E8) | **拟收评价规则更正。** Eq. (8) 对参考/候选分差的方向变更，并将 `max(...,5)` 改为 `min(...,5)`；这会改变按文字和式子读出的评价映射，不能只说措辞。未见所核主表新增数值，不宣称作者重算到哪一版；复核评分定义、实现对应及依赖该式的结论。只核一般评价，不采用攻防或执行流程。 |
| R376 [PromptBench v1](https://arxiv.org/html/2312.07910v1) → [v2](https://arxiv.org/html/2312.07910v2#A1.T1) | 不拟重收。新 App. A T1 比库的范围/接口与已有组件，不是新的防御对照；只核安全的评价范围，不转述扰动、规避或复现。版号与目录补充不能替代安全有效性。 |
| R380 [RAG Survey v3](https://arxiv.org/html/2312.10997v3) → [v4](https://arxiv.org/html/2312.10997v4) | 不拟重收。归一化小节、技术段落、表行、图题未见新增机制或对照。不重计原综述。 |
| R382 [LLM in a flash v1](https://arxiv.org/html/2312.11514v1) → [v2](https://arxiv.org/html/2312.11514v2) | 不拟重收此修订。改写摘要、图题和讨论，包括无文件系统缓存测量的适用性；分开 I/O、内存管理与算子的办法、窗口复用/权重打包和表中比较在 v1 已有。只补清条件，不把同一结果重作本窗新实验或实际端侧产品性能。 |

[#4822 精确补丁](https://github.com/ggml-org/llama.cpp/commit/668b31fc7d86245435ad6574e0e1126e734049e2.patch)仅把 `ggml-metal.metal` 加入 SwiftPM 的 `llama` target 排除列表，源名单仍只有 `llama.cpp`；静态只证包归属修订，不证明 Metal kernel、加载或跨平台行为改变。本轮不单列，保留给触发源抽查。

## 机构切片补核

- **Qwen 补充准入。** [#922 公开合入](https://github.com/QwenLM/Qwen/pull/922) `mergedTime=2024-01-08T06:35:02Z`（北京 14:35:02），[69a7eeb 净 diff](https://github.com/QwenLM/Qwen/commit/69a7eebbf5cc898d64c04df7b224c2ed033b8f16.diff)不仅加 CUDA 12.1/PyTorch cu121 Docker 配方：`finetune.py` 默认 `device_map` 由自动变 `None`，显式限制 base 模型普通 LoRA 与 ZeRO-3 的不支持组合，并修正 shell 的空值默认展开。应按当期加载/并行配置判兼容性，不证明 DockerHub tag 在当窗已可拉、镜像确版含哪些硬件支持或吞吐改善。官方 RSS 当窗 0 与该公开合入并不矛盾；[Qwen-VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2024-01-07&until=2024-01-09)有有效分支对象、当窗 0、无续页。
- **Google/DeepMind、FAIR 与 Anthropic。** Google Research [01 月档](https://research.google/blog/2024/01/)的 01-08 UX 文章记录团队实践，无当窗新原始模型或通用对照；[DeepMind 目录 p7](https://deepmind.google/research/publications/page/7/)倒序在 01-10 后接 01-04，当前正式 Pubs 年过滤不代当日首公开原件。Meta [工程月档](https://engineering.fb.com/2024/01/)最近日期 01-11，[Jan 2 FAIR 归档](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/)只有早窗策展页。Anthropic Research/News 精确 CDX 在 01-01 至 01-16 未返回所需原样页；[01-19 Research 正文](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)的 12-07 和 01-14 为可见时间线的相邻研究项目，不是 01-08 的日级发布清单。逐家只在取得当天第一方索引或具名技术原件后重开。
- **DeepSeek、智谱、百度。** [DeepSeek-MoE main](https://github.com/deepseek-ai/DeepSeek-MoE/commits/main/?since=2024-01-07&until=2024-01-09)、[ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2024-01-07&until=2024-01-09)真实分支均 0、无续页，不外推机构全部。DeepSeek 另有已列 N216/#27。[智谱 Research 页 2](https://www.zhipuai.cn/zh/research?page=2)末页 `hasMore=false`、可见 `createAt` 最早到 2025 年 12 月；ChatGLM3 指定主线当窗无条。百度 [01-06 旧站](https://web.archive.org/web/20240106072353id_/https://yiyan.baidu.com/)为 1,812 字节 JS 壳；只在找到可定日的研发目录或具名原文时重开各机构缺口。
- **Seed。** 按[官方 2024 论文/博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=false)用 `x-tt-locale: US` 或 `CN` 到各协议 `has_more=false`。论文 US 页 0/20/40 实返 18/17/12，总声明 52；CN 同页 0/0/0、总 52；博客 US 页 0/20 返 1/1、总 31，CN 页 0/20/40 返 0/2/0、总 43。BJT 公开目录字段最早的可见论文是 01-19，两 locale 的可见博客也不属 01-08；不把计数差、空页或后窗字段当全覆盖。仅收到当窗官方未返实体、可重放日级清单或具名原文时复开。
- **Moonshot、MiniMax。** [Kimi 01-18 近档](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)仅 2,287 字节产品前端壳，[MiniMax 01-12 旧域](https://web.archive.org/web/20240112065154id_/http://minimaxi.com/)仅 379 字节占位。跨近档不作零发布推断；需要同期可定日官方技术目录、可重放历史接口或具名原文。混元继续暂停。
