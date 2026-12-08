# Weekly Research — 2024-W08

**规范：** V3
**窗口：** 2024-02-18 ～ 2024-02-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:14:11+08:00

## 1. 结论

本周工程差额集中在一个问题：状态什么时候可以交给下一步。固定形状的 KV 仍要按有效位置消费；checkpoint 的 DTensor 本地视图不等于 collective 已在消费者流上可读；Serve 的 actor 已分配不等于副本启动成功。另有两条可配置路径分别改变 BF16 梯度归入累积缓冲与推理请求随机数的消费位置，不改变 optimizer step 语义，也不承诺跨后端可复现。

作者在官方档中核对 6 条具名 Release 对象、6 个首包时钟，归并为 5 个通过独立准入的家族。3 项深入、2 项标准，均已核对确版及必要反侧；独立周审未签。Gemma 模型、GGUF 实现等复用已验 Daily，不重复计数。Books 已有覆盖 3 项、仅报告 2 项，无书稿写入。覆盖不完整的来源见 §2、§5，不从这些具名结果推整周无遗漏。

## 2. 来源覆盖

实核 [02-19](../../02/19/README.md)、[02-20](../../02/20/README.md)、[02-21](../../02/21/README.md)、[02-22](../../02/22/README.md)、[02-23](../../02/23/README.md)、[02-24](../../02/24/README.md)、[02-25](../../02/25/README.md) 的标题、窗口、完成状态和 §6；七份各覆盖前一北京时间自然日。所引缺口按 Daily 源日计，见 [本周复用索引](../_sources/DAILY_REUSE.md#2024-w08)。每周来源复用 [机构档](../_sources/INSTITUTIONS.md)、[GitHub A 恢复后的正式对象清单](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[GitHub B](../_sources/RELEASES_B.md) 与 [分发档](../_sources/PYPI.md#2024-w08)，精确时钟与代表性排除见 [W08 证据](_sources/EVIDENCE.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 6 日实际 Research/RSS 记录；[02-23 Daily](../../02/23/README.md#openai-生成异常事后说明)已审 02-22 事后说明 | 受阻 | 02-19 研究日缺该日或覆盖它的初发目录；事故归因不扩成实现核验 |
| SRC-ANTHROPIC | 02-10/03-02 Research 与 02-14/02-29 News 的具名回放；末两日检查 | 受阻 | 02-18～02-22 缺独立技术发布连续切片 |
| SRC-GOOGLE-AI | 复用月档、DeepMind 目录及 Gemma、VideoPrism 具名记录；[Gemma 首发技术报告](../../02/22/README.md#gemma-首发技术报告)已审 | 受阻 | 仅 02-20 日级记录为已检查；普通 Publications 的其余同期日切片未恢复 |
| SRC-META-AI | 复用 FAIR 公开页、已见博客和具名材料，02-20 有完整日级处置 | 受阻 | 其余六日缺对应 FAIR/工程技术目录，不推训练活动为零 |
| SRC-QWEN | 七日历史 Blog 切片；第 8 页所见相邻 02-04/03-28 | 已检查 | 仅博客及具名回源；继承 02-22 的 GitHub Releases 403，不以博客覆盖权重发布 |
| SRC-DEEPSEEK | 复用各日官仓、具名论文核验 | 受阻 | 缺 02-18～02-24 官网可定日技术目录 |
| SRC-MOONSHOT | 复用平台日志及官仓具名日窗 | 受阻 | 缺同期可定日原始技术发布档 |
| SRC-TENCENT-HUNYUAN | 七日继承暂停，未访问 | 受阻 | 只等用户明确恢复 |
| SRC-ZAI | 复用 Research/平台日志与官仓的各日历史切片 | 受阻 | 缺同期旧研究目录及具名未决原件 |
| SRC-BYTEDANCE-SEED | 复用官方 Research/目录和各日实际返回 | 受阻 | 可见文目非完整同期原档，不将未返回实体写成零 |
| SRC-BAIDU-ERNIE | 复用 ERNIE 技术入口、官仓和千帆相邻记录 | 受阻 | 千帆产品变更不代文心同期研究目录 |
| SRC-XIAOMI-MIMO | 七份 Daily 均按 MiMo 官方公开研究线晚出处理 | 不适用 | 不据此否证其他小米研究 |
| SRC-MINIMAX | 复用官网及中文/技术档、具名模型处置 | 受阻 | 缺同周有效旧技术档 |
| SRC-ARXIV | 复用七份 Daily 的常规原榜与当日证据。02-24 是已验的 02-23 旧榜回放 | 已检查 | 限约定主题与原榜证据，不重抓、不用 Catchup |
| SRC-MISTRAL | 复用 News 旧切片和官方 release notes，01-16→02-26 的接口近邻 | 已检查 | 限可见官方档；02-26 的 API/模型不提前 |
| SRC-AI2 | 复用 2024 Papers 主题查询、Research 页 81→108；具名 OLMo 02-01 是窗前 | 已检查 | Papers 收录年份不提供首公开日，未扫宽主题剩余页 |
| SRC-BLACK-FOREST-LABS | 共享原件明确 08-01 公开启动 | 不适用 | 限注册研究公开线 |
| SRC-PHYSICAL-INTELLIGENCE | Research 列表到底 10-31 π₀；不拿创始人前序活动填档 | 受阻 | 缺覆盖本窗的同期研究目录或公开起点证据 |
| SRC-WORLD-LABS | Research 最早技术卡 12-02，查共享 News/身份邻接 | 受阻 | 本窗官方技术档未恢复 |
| SRC-SSI | Updates 可见 09-04 融资及后续人事 | 受阻 | 缺原始启动时钟或本窗技术档 |
| SRC-REFLECTION-AI | 共享 Blog/Newsroom 可见为后期，投资方只支持年份 | 受阻 | 缺同窗官方日期和一手原件，未扩大到风险材料 |
| SRC-AMI-LABS | Updates 明确 2026-03-10 官方启动 | 不适用 | 限已注册公开线 |
| SRC-THINKING-MACHINES | Connectionism 可见最早 2025-09-10，News 最早可见 2025-10-01 | 受阻 | 缺可定日的官方公开起点或同窗原档 |
| SRC-PRIME-INTELLECT | 共享 Blog 最早实见 04-23 | 受阻 | 不能据当前页否证本窗，缺同期官档 |
| SRC-SAKANA-AI | 共享 Blog 分别见 01-16 融资及 03-21 模型合并，已筛英日重复 | 已检查 | 限可见公开切片，排除融资，技术稿不回填 |
| SRC-RECURSIVE | 官方公开走出 stealth 和初期技术线均为 2026 | 不适用 | 不用回顾报道的日期推注册日 |
| SRC-MIND-LAB | Updates 到 2025-12-01 官方自我介绍 | 不适用 | 仅注册研究线，不归入母机构前史 |
| SRC-SAND-AI | Research 触底至 2025-04-21 三张原卡 | 受阻 | 不足以否证本窗，缺同期发布原件或官方起点 |
| SRC-EVERMIND | Blogs 最早定点实见 2025-11-18，后有 11-24/26 | 受阻 | 缺本窗 EverMind 自有档或公开起点 |
| SRC-METR | 复用 Research 的 2023-07-31→2024-02-29 官方可见近邻 | 已检查 | 仅评价接口类；02-29 不入本窗，不取进攻/自主操作材料 |
| SRC-PYTORCH | 恢复表 01-31 v2.2.0→02-23 v2.2.1→03-28 v2.2.2；本窗仅 v2.2.1，确版 gather 和首包另核 | 已检查 | 限可见 Release 对象、分发与具名补丁，不代表全部提交 |
| SRC-MEGATRON-LM | 恢复表 12-15 core_v0.4.0→03-23 core_v0.5.0，本窗无正式对象；0.5.0 首包 02-26 | 已检查 | 只结算可见正式对象与包，不把两时钟合并 |
| SRC-DEEPSPEED | 恢复表 v0.13.2 02-13→v0.13.3 02-24→v0.13.4 02-27；本窗仅 v0.13.3，确版与首包已核 | 已检查 | 限可见正式对象与分发，不以 PR 合入时间替发布 |
| SRC-VERL | 恢复表 p1 17 条已触底，首个可见 Release v0.1rc 是 11-01；共享分发切片无本窗列项 | 已检查 | 限正式对象与分发，不据最早对象否证同期研发 |
| SRC-VLLM | 恢复表 v0.3.1 02-17→v0.3.2 02-22→v0.3.3 03-02；本窗仅 v0.3.2，确版采样路径与首包已核 | 已检查 | 限可见正式对象与分发，不据包时钟推 GitHub 时钟 |
| SRC-SGLANG | 恢复表 v0.1.12 02-11→v0.1.13 03-11 夹界，p1 已触底，本窗正式 Release 对象为 0；共享分发 W08 无列项 | 已检查 | 仅限可见正式对象与分发，不否证裸 tag、主线或其他分发渠道 |
| SRC-TRITON-LANGUAGE | GitHub Release 列表底 2025-07-31；分发切片；继承 2.2.0 精确 ref 404 | 受阻 | 裸 tag 的同期发布时钟缺，不能把对象零写为历史零 |
| SRC-FLASHINFER | [GitHub B 2 月](../_sources/RELEASES_B.md#2024-02)的 02-16 v0.0.2→03-08 v0.0.3 前后夹界 | 已检查 | 限可见 Release/分发，02-16 的 RoPE 参数不挪入 |
| SRC-NCCL | [GitHub B 旧档](../_sources/RELEASES_B.md#nccl-旧档与受阻)与共享分发；恢复后具名正式对象 404 | 受阻 | 缺可定日的同期 Release/tag，文档页日期不代制品 |
| SRC-HF-TRANSFORMERS | [GitHub B 2 月](../_sources/RELEASES_B.md#2024-02)与分发：4.38.0/.1，精确代码分别核 | 已检查 | 限当时缓存/模型路径；晚出的 4.38.2、4.44 不回填 |
| SRC-KSERVE | GitHub B v0.12.0-rc1 01-27→v0.12.0 稳定 02-26，后者分发也在 W09 | 已检查 | 限可见对象与包 |
| SRC-RAY | GitHub B、PyPI、Ray Serve 2.9.3 差分；相邻 2.9.2 02-06 与后续 2.10.0 | 已检查 | 不将部署状态机修补概括为全栈可用或生产指标 |
| SRC-MCP | GitHub B 已到协议与两个官方 SDK 列表底，最早可见 SDK 和协议发布均晚于本窗 | 不适用 | 限 MCP 注册公开发布线，不否证较早通用工具机制 |
| SRC-OPENREVIEW | 只复用 [02-20](../../02/20/README.md#2-来源覆盖)、[02-22](../../02/22/README.md#2-来源覆盖)、[02-23](../../02/23/README.md#2-来源覆盖) 三日触发的具名论坛／作者稿 | 受阻 | 缺对应早稿附件或逐版时间与正文；不以现稿回推，不扩扫会议 |
| SRC-LLAMA-CPP | 复用 02-19、20、21、22、25 五日日级主线切片、固定补丁和独立处置 | 已检查 | 只复用实际命中的触发切片，未声称日外主线、编译或运行覆盖 |

## 3. 候选与判断

下列五项均经非作者首批准入，Books 处置见 §4；该阶段不代替独立周审。已验 Daily 材料不进此表。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Transformers v4.38.0：StaticCache](https://github.com/huggingface/transformers/releases/tag/v4.38.0) | 2024-02-21 | 按固定最大形状分配 KV，改为位置索引写入，把储存容量与有效位置分开；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#kv-cache-为什么会碎片化)，编译边界只留报告 |
| [vLLM v0.3.2：请求级 seed](https://github.com/vllm-project/vllm/releases/tag/v0.3.2) | 2024-02-22 | 随序列组留存 seeded generator，把请求随机流与普通批采样分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期 CUDA 实现及请求语义，不追加通用可复现保证 |
| [PyTorch v2.2.1：DTensor checkpoint gather](https://github.com/pytorch/pytorch/releases/tag/v2.2.1) | 2024-02-23 | DTensor 收集后的本地异步结果在交给 checkpoint 消费者前按类型等待；2 + 2 + 2 = 6 | 深入完成 | 仅报告：精确版本的物化等待，Ch35 的一致 staging／commit 分责不变 |
| [Ray 2.9.3：Serve 副本启动状态](https://github.com/ray-project/ray/releases/tag/ray-2.9.3) | 2024-02-23 | 移除初始化未完成时的 running 通知，保留缩容先处理非 running 的条件；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-KSERVE` [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#readiness-不是进程存活) 已把阶段就绪与流量资格分开 |
| [DeepSpeed v0.13.3：BF16 梯度归入累积](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.3) | 2024-02-24 | 可选将低精度参数的梯度在 autograd hook 中加到高精度累积缓冲，而非等整次 backward 完成后遍历；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#mixed-precision-是状态策略)，版本内 hook 代价只留报告 |

## 4. 证据与知识整合

### [Transformers v4.38.0：StaticCache](https://github.com/huggingface/transformers/releases/tag/v4.38.0)

[4.37.2 Llama](https://github.com/huggingface/transformers/blob/v4.37.2/src/transformers/models/llama/modeling_llama.py#L1009-L1020)仍走 DynamicCache；[4.38.0 StaticCache](https://github.com/huggingface/transformers/blob/v4.38.0/src/transformers/cache_utils.py#L329-L410)第 361 行按 max batch、KV heads、max length 和 head dim 建零缓冲，第 395–396 行按 `k_out[:, :, new_cache_positions] = key_states` 及对应的 V 赋值原位写，不靠增长 key/value 张量，也不是晚版的 `index_copy_`。预先稳定形状给 `forward` 编译提供条件，但要付按上限驻留、无效位置遮挡与回归费用，不能把 capacity 当有效历史。该版 [generation 入口](https://github.com/huggingface/transformers/blob/v4.38.0/src/transformers/generation/utils.py#L1454-L1464)只在模型实现 `_setup_cache` 的条件下接入；release 的实验性 `forward` 编译不等于编译 `generate` 整个循环。另核 [4.38.1](https://github.com/huggingface/transformers/releases/tag/v4.38.1) 只列 [#29187](https://github.com/huggingface/transformers/pull/29187) 的 Gemma eager attention：定点修输出展平与对应回归，不是另一次 StaticCache 设计。Ch47 已解释预留换连续、长短请求无法复用空槽和动态扩容可能要复制；Ch45 另有有效位置约束。这里不新增通用规则，也不宣称吞吐、Graph 或所有 backend 的支持。

### [vLLM v0.3.2：请求级 seed](https://github.com/vllm-project/vllm/releases/tag/v0.3.2)

[0.3.1 sampling params](https://github.com/vllm-project/vllm/blob/v0.3.1/vllm/sampling_params.py#L226-L232)只区分原采样类型。[#2514](https://github.com/vllm-project/vllm/pull/2514)把请求 seed 接到参数；[0.3.2 runner](https://github.com/vllm-project/vllm/blob/v0.3.2/vllm/worker/model_runner.py#L417-L465)在 prompt 路径为给定 seed 创建 CUDA Generator，存入序列组 state，供后续组元数据消费；[sampler](https://github.com/vllm-project/vllm/blob/v0.3.2/vllm/model_executor/layers/sampler.py#L342-L429)区分 seeded 和普通分支，分组消费噪声。请求拥有 RNG 状态不认证 batching/backend 改变时 logits、随机数消费次数、抢占恢复或生成结果逐位相同；额外状态及分组随机数操作不是免费。仅报告：这是 0.3.2 的 API 与执行路径，沿用 [Ch50](../../../../books/part-05-inference-system/50-vllm.md#异步执行提前准备不提前提交)的采样状态与提交分责，不借此新增复现承诺。

### [PyTorch v2.2.1：DTensor checkpoint gather](https://github.com/pytorch/pytorch/releases/tag/v2.2.1)

[2.2.0 gather](https://github.com/pytorch/pytorch/blob/v2.2.0/torch/distributed/checkpoint/_state_dict_utils.py#L156-L183)把 placements 变为 Replicate 后直接返回本地视图；[2.2.1](https://github.com/pytorch/pytorch/blob/v2.2.1/torch/distributed/checkpoint/_state_dict_utils.py#L163-L192)在 `to_local()` 之后，仅当结果是 `AsyncCollectiveTensor` 才 `wait()`，普通 tensor 路径不等。调用链是 [DCP state_dict 入口](https://github.com/pytorch/pytorch/blob/v2.2.1/torch/distributed/checkpoint/state_dict.py#L372-L393)，发布说明列 [#118197](https://github.com/pytorch/pytorch/pull/118197) 和 [#119716](https://github.com/pytorch/pytorch/pull/119716)。这是针对该 gather 与主流消费顺序的修补，有等待开销；不是每个 collective 都同步、全设备同步或落盘已提交。发布说明所述 OOM 是目标回归，未复测内存或恢复。仅报告：[Ch35](../../../../books/part-04-training-system/35-checkpoint.md#异步保存移动了-pause而没有删除-io)已要求一致 snapshot 后才交给后台，并独立验最终提交。保留这一版视图物化的实例，不把它写成普遍 DCP 回归。

### [Ray 2.9.3：Serve 副本启动状态](https://github.com/ray-project/ray/releases/tag/ray-2.9.3)

[2.9.2](https://github.com/ray-project/ray/blob/ray-2.9.2/python/ray/serve/_private/deployment_state.py#L1984-L2017)在启动成功和 `PENDING_INITIALIZATION` 两处都通知 scheduler running，却只在成功时加入 controller 的 RUNNING 集合。[2.9.3](https://github.com/ray-project/ray/blob/ray-2.9.3/python/ray/serve/_private/deployment_state.py#L1985-L2015)去掉 pending 的提前通知；[缩容选择](https://github.com/ray-project/ray/blob/ray-2.9.3/python/ray/serve/_private/deployment_scheduler.py#L284-L346)先考虑 pending、launching、recovering，再考虑 running，[#43075](https://github.com/ray-project/ray/pull/43075)含这一反例的回归。启动未完成仍占资源和启动时间；判为 RUNNING 不证明模型行为、流量切换或 SLO。Ch61 有 readiness 与分版本对账的长期原则，Ray 这里只作状态分类修补的历史实例，不把两框架的状态字段互换。

### [DeepSpeed v0.13.3：BF16 梯度归入累积](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.3)

[0.13.2](https://github.com/deepspeedai/DeepSpeed/blob/v0.13.2/deepspeed/runtime/bf16_optimizer.py#L278-L315)的 optimizer 路径在 backward 后集中更新累积梯度。[0.13.3 engine](https://github.com/deepspeedai/DeepSpeed/blob/v0.13.3/deepspeed/runtime/engine.py#L1472-L1482)把配置传给 [BF16 optimizer](https://github.com/deepspeedai/DeepSpeed/blob/v0.13.3/deepspeed/runtime/bf16_optimizer.py#L283-L329)；开启时由 [参数 autograd hooks](https://github.com/deepspeedai/DeepSpeed/blob/v0.13.3/deepspeed/runtime/bf16_optimizer.py#L467-L487)按参数可用时转到累积缓冲的 dtype 并原位加，批量更新入口在该模式下回避重复更新。不开启仍保旧遍历，这是 [#4975](https://github.com/deepspeedai/DeepSpeed/pull/4975) 的窄路径，不是改梯度归约频率、训练目标分母或 optimizer step。hook 调度、类型转换和累积缓冲依然付费；无等负载设备利用率、显存或逐步数值回归实测。Ch41 的 Mixed Precision 与 Batch Invariant 已分开累积 dtype、backward 和全局更新，不为单版 hook 加书。

### 跨日复用

1. **模型适配不是同一种缓存契约。** [02-22 Daily](../../02/22/README.md#gemma-首发技术报告)给出 Gemma 2B/7B 不同 Q:KV 头组及 GGUF 消费图，[02-25 Daily](../../02/25/README.md#llamacpp-5690gemma-gguf)另核文件级类型元数据。两者都不能证明 4.38 的静态 cache、eager 后端与 vLLM 接入自动兼容；同一模型无需重报，只比较实际消费者。
2. **请求提交、随机状态和运行资格分层。** [02-21 Daily](../../02/21/README.md#llamacpp-5594健康探针不代表槽位准入)与 [02-25 Daily](../../02/25/README.md#llamacpp-5566启动与-slot-统计)分别核对探针、启动与 slot 观察；本周 Ray 证据属于副本状态，vLLM 是采样 RNG，而 [02-23 Daily 的 ProPD](../../02/23/README.md#propd)处理由 target verifier 提交 token 的责任。不能相互代签，也不新增 Books 重复例子。

## 5. 缺口与下一步

**本窗终态保留项：** NCCL 需具名旧版正式对象或同期带可核日期的发布原件；Triton 需明确将确版 tag 与本窗公开时钟绑定的上游记录，两者都不能用包上传或 commit 时间代替。机构历史与 Daily 继承的缺口只接受 §2 对应同期官方档、具名正文或可核早稿版本，不用合并后的新页面倒填；OpenReview 只重开对应论坛附件，混元只等授权。 对应同期原件、确版日期或授权齐备时才定点重开；不用于正面证据、Books 或无遗漏断言。

**窗外不阻塞：** FlashInfer v0.0.2 归 W07；KServe v0.12.0 和 Megatron Core 0.5.0 的 02-26 包事件归 W09；METR Task Standard 是 02-29。仅以相邻事件确认边界。

## 6. 复核

复核者：主协调者（非本周作者、非本周 Books 写入者）

结论：通过

02-19～02-25 七份 Daily 的窗口与确认回执、实际 OpenReview 与 llama.cpp 触发、工程对象与分发边界均已核，A 恰有三个正式对象。五候选实际对读：StaticCache 位置索引的原地赋值、请求级 RNG、DCP 等待类型、Serve 未就绪不占 running 分类、DeepSpeed BF16 梯度 hook；各自不外推到通用后端及性能。代表排除 Gemma 重复、FlashInfer 周外、模型注册/依赖和 OpenMP 包装。复核已覆盖与仅报告处置，无 Books 写入或 POST 待办。
