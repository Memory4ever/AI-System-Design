# Weekly Research — 2024-W23

**规范：** V3
**窗口：** 2024-06-02 ～ 2024-06-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T15:06:48+08:00

## 1. 结论

06-09 周日汇编。七份已验收 Daily 按前一北京时间自然日只读复用。五项经独立准入并完成作者审阅：Megatron 的 tracker 发布、PyTorch 的 FSDP root 预检查纠错、Ray 作业入口的阻塞上传迁移、SGLang 静态副本派发，以及 KServe stable 对 vLLM 入口模型参数优先级的 #3718 修订。三项标准、两项受影响深入；KServe #3558 是 RC0 已验机制，不重列。无 Books 写入，整周独立复核通过。

## 2. 来源覆盖

[本周七日](../_sources/DAILY_REUSE.md#2024-w23)及[触发回执](../_sources/DAILY_TRIGGERS.md)只读复用；周源使用[机构目录止点](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release A](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B](../_sources/RELEASES_B.md#2024-06)和 [PyPI](../_sources/PYPI.md#2024-w23)。三个 A 正式对象、两个 B 正式对象与首件各自对账，不重复扫网页或复拉包。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日 RSS、原件与回执，3 日已检查、4 日受阻 | 受阻 | 只按各日报指定的历史页或同期原件恢复 |
| SRC-ANTHROPIC | 七日 Research/News 查止 | 受阻 | 各目标日同期官方切片 |
| SRC-GOOGLE-AI | 七日 DeepMind/Google 档，3 日已检查、4 日受阻 | 受阻 | 原研究目录的受限点位 |
| SRC-META-AI | 七日 FAIR/工程查止与具名证据 | 受阻 | 具体日的历史目录，不以邻近条目代替 |
| SRC-QWEN | 七日具名证据与博客，5 日已检查、2 日受阻 | 受阻 | 06-03、06-08 日源窗的原档 |
| SRC-DEEPSEEK | 七日模型/训练原件，5 日已检查、2 日受阻 | 受阻 | 06-07、06-08 日源窗的原档 |
| SRC-MOONSHOT | 06-02 已查，其余日历史 Blog/具名停点 | 受阻 | 缺当期官方技术正文 |
| SRC-TENCENT-HUNYUAN | 明确暂停，未访问 | 受阻 | 仅用户明示恢复 |
| SRC-ZAI | 七日确版/旧 Research 具名记录 | 受阻 | 具体日的可定时旧目录 |
| SRC-BYTEDANCE-SEED | 七日目录回执与分页缺段 | 受阻 | 需可按时钟对账的官方条目，目录标称数量不代实得 |
| SRC-BAIDU-ERNIE | 06-02 原档已查，余日复用受阻记录 | 受阻 | 具体日的旧官方技术档 |
| SRC-XIAOMI-MIMO | 沿用日级注册公开线 2025 起点 | 不适用 | 限 MiMo |
| SRC-MINIMAX | 七日中英文与具名档停止 | 受阻 | 需带精确日的同期官网正文 |
| SRC-ARXIV | 七天均有原榜或官方排程回执，只复用 | 已检查 | 不用 Catchup，不重开已验收 7 日 |
| SRC-MISTRAL | 官方档与 06-05 customization 原文 | 已检查 | SDK、托管 API 与特约服务不混作新 LoRA 机制 |
| SRC-AI2 | 2024 Papers 与 Research 历史页，OLMES v1 是后窗线索 | 已检查 | 仅官方已筛主题，可定日原发另核 |
| SRC-BLACK-FOREST-LABS | 08-01 正式公开首个产品/模型族 | 不适用 | 限该发布线 |
| SRC-PHYSICAL-INTELLIGENCE | Research 下界 10-31 | 受阻 | 不能把目录底部当机构公开起点 |
| SRC-WORLD-LABS | Research 12-02 下界和晚日期 News | 受阻 | 需同期机构可定日原件 |
| SRC-SSI | 09-04 融资卡与无当期技术目录 | 受阻 | 不将融资当技术纳入或公开起点 |
| SRC-REFLECTION-AI | Blog/Newsroom 的晚可见卡 | 受阻 | 需同期官方具名材料 |
| SRC-AMI-LABS | 2026-03-10 官方启动 | 不适用 | 限该公开项目 |
| SRC-THINKING-MACHINES | 2025 后才取得技术卡 | 受阻 | 没有同期目录或可证正式起点 |
| SRC-PRIME-INTELLECT | 官签可见 04-23 路线与 07-01 后续之间夹窗 | 已检查 | 仅可见官方目录；OpenDiLoCo 后出 |
| SRC-SAKANA-AI | 官档 04-22、06-13 邻点 | 已检查 | 06-13 DiscoPOP 出窗，不作本周候选 |
| SRC-RECURSIVE | 2026 公开走出 stealth | 不适用 | 限注册研究线 |
| SRC-MIND-LAB | 2025-12-01 公开介绍 | 不适用 | 限注册研究线 |
| SRC-SAND-AI | 可见 Research 2025-04-21 三条 | 受阻 | 仍缺 2024 同期日期或确版原件 |
| SRC-EVERMIND | Blog 2025-11-18 可见下界 | 受阻 | 需当期自有档，不用母机构替代 |
| SRC-METR | 官方普通评价目录夹界 | 已检查 | 不开风险任务，限共有记录所列切片 |
| SRC-PYTORCH | 2.3.1 正式对象与包均北京 06-06；DCP/FSDP 具名修订 | 已检查 | 不从 guard 删除推所有 checkpoint 路径 |
| SRC-MEGATRON-LM | core_v0.7.0 正式对象与包均北京 06-06；确版 async checkpoint 路径 | 已检查 | 不由异步证明耐久或净收益 |
| SRC-DEEPSPEED | A 恢复无本窗正式对象，0.14.2→0.14.3 夹窗，包无本窗首件 | 已检查 | 限实际发布对象 |
| SRC-VERL | A 原列表下界 11-01 RC，包无本窗首件 | 已检查 | 只限正式渠道 |
| SRC-VLLM | A 恢复无本窗正式对象，0.4.3→0.5.0 夹窗；包无本窗首件 | 已检查 | 06-01 不能进本周；不重记作为其它工程版本的依赖 |
| SRC-SGLANG | 0.1.17 正式对象与包均北京 06-08，定位 #480 | 已检查 | 确版串行启动、队长不等于执行中工作量 |
| SRC-TRITON-LANGUAGE | 官方正式 Release 列表从 2025 起，包无本窗首件 | 已检查 | 旧裸 tag 另验，不从两个入口推出无其它发布 |
| SRC-FLASHINFER | B 原正式对象本窗无，后续 v0.0.5 在 06-20 | 已检查 | 不从有界对象列表推无代码 |
| SRC-NCCL | 年度旧具名对象查询按 B 账停点 | 受阻 | 须对应版本和公开日期的厂商原件 |
| SRC-HF-TRANSFORMERS | B 正式对象本窗无，包无本窗首件 | 已检查 | 仅可见正式渠道 |
| SRC-KSERVE | 06-02 NIM 日级触发；06-05 stable 正式对象；RC0、RC1、stable 的确版加载调用 | 已检查 | #3558 已验不重计；#3718 已审，仅 vLLM 分支模型来源；样例不代控制器 |
| SRC-RAY | 2.24.0 北京 06-07 正式对象和包、确版 #45282 | 已检查 | 不从 Serve 示例或上传 worker 推理调度变化 |
| SRC-MCP | 三个注册正式发布通道 10 月前无对象 | 不适用 | 限这条已注册协议公开线 |

## 3. 候选与判断

正式表只列实际获得[独立准入](_sources/FIRST_PASS.md#独立准入回执)的五项；精确 Release 与包时钟见[作者证据](_sources/EVIDENCE.md)。同族纠错不重复评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [KServe v0.13.0](https://github.com/kserve/kserve/releases/tag/v0.13.0) | 2024-06-05 | #3718 使 HF server 的 vLLM 分支优先把 `model_id` 交给 engine；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-KSERVE` [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#control-plane-与-data-plane)已有制品身份与执行分责；版本优先级仅留报告 |
| [Megatron Core v0.7.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.7.0) | 2024-06-06 | `torch_dist` 异步分片写以 finalize 回调更新 rank 0 tracker；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-应像事务一样提交)已分开异步写、完成与发布 latest；报告保留确版例证 |
| [PyTorch v2.3.1](https://github.com/pytorch/pytorch/releases/tag/v2.3.1) | 2024-06-06 | DCP state-dict 校验不再要求 FSDP root 已标记，在受测初始化路径由 FSDP state dict 触发；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#load-成功不等于-restore-正确)已有完整恢复验证；guard 改动不改变其条件 |
| [Ray 2.24.0](https://github.com/ray-project/ray/releases/tag/ray-2.24.0) | 2024-06-07 | Dashboard 将同步上传交专用线程池，handler 仍 await；2+2+1=5 | 标准完成 | 仅报告：局部执行位置纠正，不改变作业提交、Serving 调度或上传协议 |
| [SGLang v0.1.17](https://github.com/sgl-project/sglang/releases/tag/v0.1.17) | 2024-06-08 | 静态 GPU 分组的 DP 副本接受轮询或本地最短等待队列的派发；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#framework-到-engine-的配置适配不能静默丢弃参数)已有配置与执行分责，版本路由留报告 |

## 4. 证据与知识整合

### [Megatron Core v0.7.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.7.0)

异步只支持 distributed `torch_dist`。构造状态后才安排分片写；rank 0 迭代 tracker 作为 finalize 回调，待队首的跨 rank 完成检查后发布，而不是入队即推进恢复指针。同步路径另有 barrier 后更新。检查进程和回调位置不证明介质耐久或 tracker 原子替换；前台状态准备和 I/O 仍付费。[确版调用及 Ch35 对照](_sources/EVIDENCE.md#megatron-的-tracker)。

### [PyTorch v2.3.1](https://github.com/pytorch/pytorch/releases/tag/v2.3.1)

[#121544](https://github.com/pytorch/pytorch/pull/121544.diff)只删除 `_verify_state_dict` 预先找到 FSDP root 的门槛，仍检查 FSDP module 有 state。确版回归用 1D CUDA mesh，未跑常规 forward/backward 或优化器步进，先取 model state dict 再取 optimizer state dict。只验证这条调用顺序不抛错，不验证 optimizer getter 独立初始化、恢复值或任意拓扑。不能覆盖 W13 的另一条修订或从这次删除推出全 2D/FULL 支持。[旧、新版和测试](_sources/EVIDENCE.md#pytorch-的-fsdp-root-guard)。

### [Ray 2.24.0](https://github.com/ray-project/ray/releases/tag/ray-2.24.0)

[#45282](https://github.com/ray-project/ray/pull/45282.diff)将同步 GCS 上传移出 Dashboard 事件循环，但仍整体读完请求体，handler 仍等待线程池结果。不推流式传输、后台作业提交或实测尾延迟；同版 Serve vLLM 是示例，不是调度修订。[确版调用](_sources/EVIDENCE.md#ray-dashboard-上传)。

### [SGLang v0.1.17](https://github.com/sgl-project/sglang/releases/tag/v0.1.17)

历史 DP 按 TP 宽度固定划分 GPU，代码串行启动。轮询按副本分发，最短队列只查看接收端等待队列长度；已执行的 token、KV 热度及设备实时负载不计入。死 worker 只回收尚在本地队列的请求，不保证在途恢复、exactly once 或吞吐收益。[#480 和确版 router](_sources/EVIDENCE.md#sglang-静态-dp)。

### [KServe v0.13.0](https://github.com/kserve/kserve/releases/tag/v0.13.0)

05-07 RC0 已有 #3558，05-21 RC1 单独处理 RawDeployment 策略；06-05 stable 再列 #3558，不改变 revision 契约归属。[#3718 原 diff](https://github.com/kserve/kserve/pull/3718.diff)核准的 stable 差额是下游 engine 改用 `args.model_id or args.model_dir`，与上游架构探测的 ID 优先一致。只有已选 vLLM、两参数均非空且指向不同对象时，才改变模型来源；`args.revision` 仍取 `args.model_revision`，不外推到 HF loader 或 tokenizer 兼容。[三版源码、实际准入与 Ch61 判断](_sources/EVIDENCE.md#kserve-stable不重计-rc-机制)。

[06-03 Daily 正文](../../06/03/README.md#4-证据与知识整合)和[具名原件](../../06/_sources/daily-20240603/SOURCE_EVIDENCE.md#nvidia-本场发布的不同角色)已验收 06-02 NVIDIA NIM 样例镜像与缓存路径更新。这不改变 KServe 控制器；06-05 stable 是另一个事件。Mistral 06-05 只收进来源账：开放 SDK 和受限托管服务不是新的 LoRA 机制，内部归一化对照也不支撑此处的性能结论。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，详见 §6。

**本窗终态保留项：** 各日 §5 原因与重开条件随[七日真实路径](_sources/FIRST_PASS.md#七日实际复用)复用；只凭当日官方旧索引或具名原件定点重开。NCCL 需注明精确版本及公开日期的厂商原件，Triton 旧裸 tag 需能证明公开时钟的同期原件。腾讯混元仅用户明示恢复；未触发的 OpenReview 不打开。上述限制不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 06-03～06-09 七份日报窗口、06-03 确有 KServe 按需触发及原处置，A/B 确版与 PyPI 时钟只按实际事件。独立核 Megatron torch_dist tracker 的 rank0 finalize 与非持久性反例、PyTorch DCP 的 root 门槛与 1D 调用边界、Ray Dashboard 读完整报文再交专用线程、SGLang 静态组与仅待处理队列可搬；KServe #3718 diff 验两个模型参数均有值时生产端优先级确实变化、revision 不变。复核 #3558 RC 重复、日报 NIM 与后来控制器不同事件、Mistral API 不当新方法等代表排除。Ch35/51/61 等现有 owner 不需新增，未写 Books、未运行历史作业。V3 一致性校验通过。
