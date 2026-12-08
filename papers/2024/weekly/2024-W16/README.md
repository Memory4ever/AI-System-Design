# Weekly Research — 2024-W16

**规范：** V3
**窗口：** 2024-04-14 ～ 2024-04-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:24:48+08:00

## 1. 结论

本周有五个经主协调者独立准入的工程和训练家族：训练末段同时换数据和学习率；BF16 优化器按参数组选择专家 DP；Megatron 将可映射的模型分片描述交给 PyTorch DCP；Serve 声明式更新只回收自己管理的应用；Flax Llama 让 K/V 投影与查询头数解耦。四项标准、一项深入，Books 已有覆盖四项、仅报告一项，无书稿写入。A 源恢复后确认本窗正式对象仅 DeepSpeed v0.14.1 与 Megatron Core v0.6.0，均已入选，未新增或移动候选。已验的 Llama 3 首发和 Mixtral 8×22B 不重报；本稿可交独立终验。

## 2. 来源覆盖

复用 [04-15](../../04/15/README.md)、[04-16](../../04/16/README.md)、[04-17](../../04/17/README.md)、[04-18](../../04/18/README.md)、[04-19](../../04/19/README.md)、[04-20](../../04/20/README.md)、[04-21](../../04/21/README.md) 七份已验 Daily，逐份对窗，不重抓。周源入口见 [机构账](../_sources/INSTITUTIONS.md)、[Release A 恢复清单](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B](../_sources/RELEASES_B.md#2024-04)、[PyPI W16](../_sources/PYPI.md#2024-w16)；精确时间、近邻与排除见 [W16 证据](_sources/EVIDENCE.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七日日级 Research/RSS 与 04-20 官网 Instruction Hierarchy 摘要处置 | 已检查 | 04-23 arXiv 全文不回填；公告只证在窗摘要 |
| SRC-ANTHROPIC | 日级公开目录与具名稿；04-14/15/18/20 已检查 | 受阻 | 缺 04-16/17/19 日级完整 Research 旧档 |
| SRC-GOOGLE-AI | 七日 DeepMind/Research 实见目录、具名报告和去重 | 已检查 | 限各日报已验的可见切片 |
| SRC-META-AI | 七日 FAIR/Blog；Llama 3 04-18 已审 | 已检查 | 04-20 MPS 提案未合入，不当官方交付 |
| SRC-QWEN | 七日日级 Blog、可见日级触发及同族处置 | 已检查 | 限原档范围，Transformers 注册不重计 |
| SRC-DEEPSEEK | 04-15 已检查，其余六日原目录缺，保留官仓定点记录 | 受阻 | 缺同日带日期技术目录 |
| SRC-MOONSHOT | 04-15 日级已检查，其余继承平台与官仓已见具名线索 | 受阻 | 缺 04-14/16–20 技术目录 |
| SRC-TENCENT-HUNYUAN | 按日稿保暂停/授权范围外，不访问 | 受阻 | 仅明确恢复授权时重新检查 |
| SRC-ZAI | 04-15 已检查，复用其他日官仓与官网实际可见段 | 受阻 | 缺 04-14/16–20 同期 Research |
| SRC-BYTEDANCE-SEED | 七日复用论文 47/52 和博客 2/31 的返回边界及具名记录 | 受阻 | 缺未返回原条目；日期不由目录字段替代 |
| SRC-BAIDU-ERNIE | 04-15 已检查；原官档与可见千帆近邻复用 | 受阻 | 其余六日技术目录缺，产品记录不代 |
| SRC-XIAOMI-MIMO | 日稿限 MiMo 官方发布线，公开起点晚于本窗 | 不适用 | 不推其他研究不存在 |
| SRC-MINIMAX | 04-15 已检查；其他六日复用现存具名原文 | 受阻 | 缺同期技术目录 |
| SRC-ARXIV | 复用七份验收与原榜、版本和止点 | 已检查 | 不用 Catchup，不重抓 |
| SRC-MISTRAL | 机构账和 04-18 Daily 的 04-17 Mixtral 8×22B 原件 | 已检查 | 只沿实际资产与 API 近邻，不重列 |
| SRC-AI2 | Papers/Research 实查切片，04-15 Dolma ODC-BY、04-17 OLMo 1.7 官网正文 | 已检查 | 作者对照未分离数据与日程的因果 |
| SRC-BLACK-FOREST-LABS | 官方 08-01 公开启动 | 不适用 | 仅注册研究线 |
| SRC-PHYSICAL-INTELLIGENCE | 官网 Research 底 10-31 π₀ | 受阻 | 本窗技术档缺，坐实起点再改判 |
| SRC-WORLD-LABS | 官网研究最早可见 12-02 | 受阻 | 不能从后出卡否证本窗 |
| SRC-SSI | 机构账见 09-04 融资、后期人事邻接 | 受阻 | 缺本窗技术档或官方起点 |
| SRC-REFLECTION-AI | 共享可见 Blog/Newsroom 后期切片 | 受阻 | 缺本窗一手日期与正文 |
| SRC-AMI-LABS | 2026-03-10 官方启动 | 不适用 | 不拿成员前史填入 |
| SRC-THINKING-MACHINES | Blog/News 实见 2025 切片 | 受阻 | 缺明确公开起点或本窗原档 |
| SRC-PRIME-INTELLECT | 机构账 Blog 可见最早 04-23 | 受阻 | 04-23 窗外；不反证本窗，若得同期公开档定点重开 |
| SRC-SAKANA-AI | 机构账 Blog 旧范围覆盖 01–12 月，03-21 合并是窗前 | 已检查 | 限公开 Blog，双语按同族 |
| SRC-RECURSIVE | 该研究线 2026 才公开 | 不适用 | 不推法人注册日 |
| SRC-MIND-LAB | 2025-12-01 官方自我介绍 | 不适用 | 限注册公开线 |
| SRC-SAND-AI | Research 到 2025-04-21 三卡 | 受阻 | 缺本窗历史目录 |
| SRC-EVERMIND | Blogs 历史可见最早定点 2025-11-18 | 受阻 | 缺可定日起点或本窗原档 |
| SRC-METR | 机构原目录的普通评价范围，03-15 的风险记录不取操作内容 | 已检查 | 不把安全隔离改写为历史零 |
| SRC-PYTORCH | 恢复表 03-28 v2.2.2 → 04-25 v2.3.0，本窗正式对象为 0；共享 PyPI W16 无列项 | 已检查 | 限可见正式对象与分发，不外推开发历史 |
| SRC-MEGATRON-LM | 恢复表 03-23 Core 0.5.0 → 04-20 Core 0.6.0 → 06-06 Core 0.7.0；本窗仅 0.6.0，确版与分发已核 | 已检查 | 限可见正式对象、分发和具名机制 |
| SRC-DEEPSPEED | 恢复表 03-08 v0.14.0 → 04-16 v0.14.1 → 04-24 v0.14.2；本窗仅 v0.14.1，确版与分发已核 | 已检查 | 不拿 PR、包或厂商文档时间替正式对象时钟 |
| SRC-VERL | A p1 触底于 11-01 v0.1rc；共享 PyPI 无本窗包 | 已检查 | 限可见 Release 对象与分发，非开发历史 |
| SRC-VLLM | 恢复表 04-03 v0.4.0.post1 → 04-24 v0.4.1，本窗正式对象为 0；共享 PyPI W16 无列项 | 已检查 | 限可见正式对象与分发，不外推裸 tag 或开发历史 |
| SRC-SGLANG | 恢复表 03-11 v0.1.13 → 05-14 v0.1.16，本窗正式对象为 0；共享 PyPI W16 无列项 | 已检查 | 限可见正式对象与分发，不外推裸 tag、主线或其他渠道 |
| SRC-TRITON-LANGUAGE | GitHub 正式列表底在 2025；同期裸 tag 时点未核 | 受阻 | 需要明确关联本窗的原始 tag／公开记录，不补 commit 时钟 |
| SRC-FLASHINFER | B 列表已读到底；03-08 v0.0.3 与后续 0.0.4 夹界 | 已检查 | 限可见对象及分发 |
| SRC-NCCL | [B 旧档](../_sources/RELEASES_B.md#nccl-旧档与受阻)在正常窗口查八个具名旧版 Release 对象均为 404；厂商文档与分发另核 | 受阻 | 需具名同版的同期公开时钟；404 不否证发行或 tag |
| SRC-HF-TRANSFORMERS | B 的 4.39.3 → 04-18 v4.40.0 → 04-24 v4.40.1；确版与包钟 | 已检查 | 限所核实现与正式对象 |
| SRC-KSERVE | B 的 02-26 v0.12.0 → 04-23 v0.12.1 近邻 | 已检查 | 两个正式对象均窗外，不推 commit 史 |
| SRC-RAY | B 的 2.10.0 → 04-18 2.11.0 → 04-26 2.12.0；确版及首包 | 已检查 | 限正式对象及所读 Serve 分支 |
| SRC-MCP | 共享协议及两个 SDK 列表触底，最早可见公开线晚于本窗 | 不适用 | 不外推早期工具接口 |
| SRC-JAX | [04-15 Daily](../../04/15/README.md#2-来源覆盖)只核实际触发的 04-15 首帖 | 已检查 | 不当 JAX Release 或稳定性修复 |
| SRC-LLAMA-CPP | 04-15、04-21 Daily 的具名切片、早版 PR 与主线固定补丁 | 受阻 | #6646 早版差分未恢复，不能拿后续 SHA 回填 |
| SRC-OPENREVIEW | 04-16 日级已触发，04-19 未触发；复用具名论坛及日期证据 | 受阻 | 继承访问挑战与早期 TMLR 时钟限制，不重试验证页 |
| 表外：[Hugging Face M4](https://huggingface.co/blog/idefics2) | [04-15/16 Daily](../../04/16/README.md#2-来源覆盖)首次时点与已验官文；04-16 新相关制品定点 | 受阻 | 早侧 card 可见性按日级原限，不把库支持当新模型首发 |
| 表外：[Epoch AI](https://epoch.ai/publications/chinchilla-scaling-a-replication-attempt) | 复用 04-18 Daily 的 Chinchilla 重跑报告 | 已检查 | 限原具名范围，不当整站覆盖 |
| 表外：[Stability AI](https://stability.ai/news-updates/stable-audio-2-0) | 复用 04-18 Daily 的制品与技术稿去重 | 已检查 | 04-03 产品事件不移动 |
| 表外：[Reka](https://reka.ai/news/reka-core-our-frontier-class-multimodal-language-model) | 复用 04-20 Daily 的 Reka Core 具名处置 | 已检查 | 限原具名范围 |

## 3. 候选与判断

五项已按非作者主协调者的独立首批校准通过，保留原分。作者按其确版限制完成必要审阅，并逐项比对 Books；这不代替周级 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSpeed 0.14.1：BF16 专家并行](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.1) | 2024-04-16 | 优化器按参数组使用 expert DP 分片，并分别形成 expert/non-expert 梯度范数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#mixed-precision-是状态策略)与 Ch40 参数分组 |
| [OLMo 1.7–7B：两阶段数据和学习率](https://allenai.org/blog/olmo-1-7-7b-a-24-point-improvement-on-mmlu-92b43f7d269d) | 2024-04-17 | 从原配比中途转到精选子集并改用末段退火，阶段数据与 LR 同时改变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型配方、联合而非可拆因果，Ch27/28 的验证合同未变 |
| [Ray 2.11.0：Serve 声明式配置归属](https://github.com/ray-project/ray/releases/tag/ray-2.11.0) | 2024-04-18 | 配置更新只将缺席且由声明式接口管理的应用列为删除对象；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-KSERVE` [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#desiredapplied-与-observed-不能压成一个-ready) 的生命周期与操作权限 |
| [Transformers 4.40.0：Flax Llama 分组 K/V](https://github.com/huggingface/transformers/releases/tag/v4.40.0) | 2024-04-18 | Flax 投影和 cache 按较少 K/V heads，供 attention 时才按组展开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [Ch15](../../../../books/part-02-model/15-multi-head-attention.md#mhamqagqa-为什么出现) |
| [Megatron Core 0.6.0：PyTorch DCP 后端](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.6.0) | 2024-04-20 | 把可映射的 MCore 规则分片交给可选 `torch_dist` 保存/加载策略，按目标分片恢复；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md#distributed-checkpoint-是并行组合的反向映射) |

## 4. 证据与知识整合

### [DeepSpeed 0.14.1：BF16 专家并行](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.1)

[0.14.0](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.0/deepspeed/runtime/bf16_optimizer.py#L55-L72)初始化时各优化器组用同一 DP 组；[#5259](https://github.com/deepspeedai/DeepSpeed/pull/5259)在 [0.14.1](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.1/deepspeed/runtime/bf16_optimizer.py#L95-L123)要求存在显式标为 `moe` 的参数组，断言该组成员同为 MoE 参数，再按组 `name` 取 expert DP；分片数和 rank 也用各自组。另在 [step](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.1/deepspeed/runtime/bf16_optimizer.py#L277-L308)按 expert/non-expert 汇总范数后为 clipping 提供尺度。只收此 BF16 optimizer 分支，和 W04 的 ZeRO-1/2 重复除法是不同代码与责任；不推所有 optimizer、EP leaf 配置或吞吐。Ch41 已分清精度与更新责任，Ch40 已有按参数选并行组；版本实现和 group/rank 配置要求留报告。

### [OLMo 1.7–7B：两阶段数据和学习率](https://allenai.org/blog/olmo-1-7-7b-a-24-point-improvement-on-mmlu-92b43f7d269d)

官文 “Staged training data and learning rate” 明记从零以 Dolma 1.7 起训、原 cosine 计划到 3T、实际在 2T 截到第二阶段；在重配的 Dolma 子集上再训 50B token，同时线性把 LR 降至零。总语料池 2.3T、推荐混合 1.7T 与实际训练消耗不是同一分母。作者报告 MMLU 52；标题的 24 点是版本比较，同期还改了架构、把上下文从 2048 拉到 4096，并更换数据混合和退火配方。不能把总差额归给 50B、某一数据源或学习率单项，也不把参数×token 的算力代理当实际墙钟。仅报告：复用 [Ch27](../../../../books/part-04-training-system/27-data.md) 同 checkpoint、等长度与等目标 replay 才可评来源净差额的验收条件。

### [Ray 2.11.0：Serve 声明式配置归属](https://github.com/ray-project/ray/releases/tag/ray-2.11.0)

[2.10.0 controller](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/serve/_private/controller.py#L785-L818)用所有 live apps 与新配置取差集；[#44476](https://github.com/ray-project/ray/pull/44476)在 [2.11.0 application state](https://github.com/ray-project/ray/blob/ray-2.11.0/python/ray/serve/_private/application_state.py#L868-L902)只从 `APIType.DECLARATIVE` 这一组取已有应用，再与新配置取差删。代码按部署接口记录 target state，未把 config 中缺席变成对 imperative apps 的删除授权。同名重新部署、旧 checkpoint 的升级行为、应用健康及流量不等同差集范围；未运行集群。Ch61 已按对象自己控制的 route 和 revision 分开清理、状态传播与实际收敛，留本版 API 反例不增重复原则。

### [Transformers 4.40.0：Flax Llama 分组 K/V](https://github.com/huggingface/transformers/releases/tag/v4.40.0)

[4.39.3 Flax Llama](https://github.com/huggingface/transformers/blob/v4.39.3/src/transformers/models/llama/modeling_flax_llama.py#L190-L223)的 Q/K/V 共用全宽 Dense；[#29557](https://github.com/huggingface/transformers/pull/29557)在 [4.40.0 setup](https://github.com/huggingface/transformers/blob/v4.40.0/src/transformers/models/llama/modeling_flax_llama.py#L190-L228)按 `num_key_value_heads` 改 K/V width，在 [attention](https://github.com/huggingface/transformers/blob/v4.40.0/src/transformers/models/llama/modeling_flax_llama.py#L284-L320)先更新小头数 cache 再 `jnp.repeat` 至 query 组。它验证 GQA 配置可落到这个 Flax 实现，不是所有 kernel 都共享读流量或更快，未加载制品。另读 [#29663](https://github.com/huggingface/transformers/pull/29663)：是特定 SDPA 显式 mask 路径对全遮挡行的处理，不是全后端、更不是所有情况下都物化显式 mask。Ch15 已解释 Q、K/V 头组及读取资格，不因库接入增写。

### [Megatron Core 0.6.0：PyTorch DCP 后端](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.6.0)

[Core 0.5.0 serialization](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.5.0/megatron/core/dist_checkpointing/serialization.py#L55-L105)早已有由目标分片字典驱动的 load 策略。0.6.0 [注册](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.6.0/megatron/core/dist_checkpointing/strategies/base.py#L24-L40)区分 `zarr` 与 `torch_dist`；[分片转换](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.6.0/megatron/core/dist_checkpointing/strategies/torch.py#L78-L116)按规则网格映射，`flattened_range` 限一维且不与 `prepend_axis_num` 共用。[保存/加载实现](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.6.0/megatron/core/dist_checkpointing/strategies/torch.py#L399-L489)分开计划/写入与 finalize，恢复时依目标分片模板及形状检查重建。异步基础设施不等端到端异步，形状校核不保证任意 layout、容错、持久提交正确或旧格式无损恢复；未做重分片回归或 I/O 基准。Ch40 和 [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难)已分开分片映射、真实恢复与事务，保留这一版后端落地实例即可。

### 跨日复用

[Llama 3 首发](../../04/19/README.md#introducing-meta-llama-3)与 [Mixtral 8×22B 的 Daily 处置](../../04/18/README.md#2-来源覆盖)说明模型制品、库消费和服务可用是不同证据层。W16 Flax source 只回答 K/V 的消费者形状，不从新模型或配置的名字推导经过实测的 GPU 执行；同理，Megatron 分片格式不等于真实 resume，Ray 控制面配置也不等于现网业务 ready。

## 5. 缺口与下一步

**本窗终态保留项：** NCCL 老版正式日期与 Triton 裸 tag 日期仍需上游同期可定日原件；机构早档与 Daily 缺口只接实际记录所需的原始材料，#6646 必须能绑定早版差分而非晚 SHA，OpenReview 要原始附件可见性，混元仅在明确授权后恢复。04-20 Instruction Hierarchy 摘要不代必要全文；后来独立事件按 04-23 的日级档，不据此补本窗。 有可查的同期同版原件才定点重开上述缺项，不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

实际核 04-15～04-21 的七份 Daily、各自原时间归属、按需触发及日级同族；A 两个正式对象、B 的 Ray/Transformers 及各自周内制品均对读。五候选核验包括 DeepSpeed 专家 DP 参数组与范数分账、OLMo 同时换数据和学习率导致的不可拆归因、Serve 只删除声明式拥有且缺席的应用、Flax Llama 的 K/V 头独立存储与读取时扩展、Megatron `torch_dist` 的固定策略与目标分片契约。反查既有 Llama 3、Mixtral 和近邻旧输入，Ray/KServe 生命周期只比较原则不互换实现。四项已有覆盖、一项仅报告，无 Books POST；未运行 GPU 或训练测试。
