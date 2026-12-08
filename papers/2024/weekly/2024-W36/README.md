# Weekly Research — 2024-W36

**规范：** V3
**窗口：** 2024-09-01 ～ 2024-09-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:39:49+08:00

## 1. 结论

09-08 汇编，复用七份已验 Daily。A 三个正式版本和 SGLang 一条实证分发线共四个家族，精确机制均已由非作者定点复核。PyTorch 布局与写入身份的反例已按 PRE 写入 Ch49，已通过独立写后复核；其余保报告版本实例。SGLang 的 FP8 MLA 在 09-02 wheel 已见，09-04 博客不重置日期。不作运行或性能结论。

## 2. 来源覆盖

[日报、实际具名触发及停点](./_sources/EVIDENCE.md#日级复用)逐份对齐[共享日期映射](../_sources/DAILY_REUSE.md#2024-w36)。不重抓七日，不以录用页代公开原件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 5 日已查、2 日档案保留 | 受阻 | 同期按日 Research/News |
| SRC-ANTHROPIC | 5 日已查、2 日近档边界 | 受阻 | 同期带日技术档 |
| SRC-GOOGLE-AI | 7 日具名与可见目录定点 | 受阻 | 缺当期日档，不访停止身份 |
| SRC-META-AI | 7 日 FAIR 旧档及已审个案 | 受阻 | 同期日期目录或具名原件 |
| SRC-QWEN | 7 日官方博客和作者版本 | 已检查 | 限列出范围 |
| SRC-DEEPSEEK | 5 日已查、2 日档案保留 | 受阻 | 需同日期切片，不从 SGLang 继承源覆盖 |
| SRC-MOONSHOT | 3 日已查、4 日历史切片不足 | 受阻 | 同期一方开发者/研究档 |
| SRC-TENCENT-HUNYUAN | 保持用户暂停 | 受阻 | 仅获授权定点重开 |
| SRC-ZAI | 7 日已有定点和可见入口 | 受阻 | 当日 Research 目录 |
| SRC-BYTEDANCE-SEED | 7 日分页实体与限制 | 受阻 | 补当期缺失实体 |
| SRC-BAIDU-ERNIE | 7 日具名与目录边界 | 受阻 | 同期技术稿，不用产品表替代 |
| SRC-XIAOMI-MIMO | 按 2025 公开起点 | 不适用 | 限注册项目 |
| SRC-MINIMAX | 7 日可见接口已复用 | 受阻 | 同期具名一方原件 |
| SRC-ARXIV | 7 日复用历史榜、邻榜及日期处理 | 已检查 | 不用 Catchup，不作全站断言 |
| SRC-MISTRAL | [共享机构档](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)及近期原始公告切片 | 已检查 | 限可见入口 |
| SRC-AI2 | OLMoE 官博与产品记录、论文同族已定点 | 已检查 | 保 09-03 产品与 09-04 论文/博文的分别角色 |
| SRC-BLACK-FOREST-LABS | 08-01 起的可见 2024 官稿，邻项不归本窗 | 已检查 | 只闭已列官网公开线 |
| SRC-PHYSICAL-INTELLIGENCE | 官研可见止于 10-31 | 受阻 | 同期研究原件 |
| SRC-WORLD-LABS | 09-20 可见 News 与 12-02 Research | 受阻 | 缺本窗可定日技术档 |
| SRC-SSI | 09-04 Updates 是融资，非技术证据 | 受阻 | 缺当期研究目录，不据组织活动判无研究 |
| SRC-REFLECTION-AI | 官方卡片最早 2025-08-09 | 受阻 | 同期技术原件 |
| SRC-AMI-LABS | 2026-03-10 官方公开启动 | 不适用 | 限注册项目角色 |
| SRC-THINKING-MACHINES | 官方 Research/News 可见档止于 2025 | 受阻 | 同期原件或可定日公开起点 |
| SRC-PRIME-INTELLECT | 07-11 至 10-11 可见技术卡片夹界 | 已检查 | 限当时公开 Blog |
| SRC-SAKANA-AI | 英日同族归并的官方可见切片 | 已检查 | 不扩到暂缓 AI for Science 正文 |
| SRC-RECURSIVE | 2026 公开启动和初期技术线 | 不适用 | 不倒推组织历史 |
| SRC-MIND-LAB | 2025-12-01 官方公开介绍 | 不适用 | 不代查母机构 |
| SRC-SAND-AI | Research 最早 2025-04-21、具名官方仓 | 受阻 | 需同期科研发布证据 |
| SRC-EVERMIND | 官博最早可定位 2025-11-18 | 受阻 | 同期自己署名的研究稿或 release |
| SRC-METR | 共享 Research 的普通评测切片 | 已检查 | 风险条目不读操作或作候选 |
| SRC-PYTORCH | [恢复 A](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) p1；2.4.1 确版检 #133452 | 已检查 | 修复范围限具体 Inductor 分支 |
| SRC-MEGATRON-LM | A p1；本窗无正式对象 | 已检查 | 限已获发行清单，非全开发活动 |
| SRC-DEEPSPEED | A p1–2；0.15.1，核 #6485 和 #5352 | 已检查 | 参数组迁移与 optimizer 入参各自归类 |
| SRC-VERL | A p1 末页最早 11-01 | 已检查 | 只闭官方 Release 列表 |
| SRC-VLLM | A p1–2；0.6.0，核同步、异步与多步的区别 | 已检查 | 不按发布倍率评估单功能 |
| SRC-SGLANG | A 本窗无正式对象；09-02/04 wheel 与 09-04 官博可核 | 已检查 | 包与 GitHub 对象不混，旧版已有 MLA 基础 |
| SRC-TRITON-LANGUAGE | A 末页无 2024 正式对象；裸 tag 与分发另立 | 受阻 | 同版当时可定日的正式/官方记录 |
| SRC-FLASHINFER | [B 的 09 月清单](../_sources/RELEASES_B.md#2024-09)本窗正式对象为零 | 已检查 | 下游消费者不重报成 FlashInfer 正式发行 |
| SRC-NCCL | B 正常恢复的八个旧正式对象为 404 | 受阻 | 缺同期同版厂商时钟，不属限流待办 |
| SRC-HF-TRANSFORMERS | B p1–3；本窗正式对象为零 | 已检查 | 限公开 Release，勿补晚出的模型注册 |
| SRC-KSERVE | B p1；RC0 正式 08-27，09-01 只是分发 | 已检查 | 保较早同名事件，不进 W36 |
| SRC-RAY | 2.35.0（08-28）→2.36.0（09-18） | 已检查 | 限正式对象 |
| SRC-MCP | B 注册协议与 SDK 的公开对象至少晚至 10 月 | 不适用 | 限协议公开线 |
| SRC-OPENREVIEW | 报告日 09-03、06 实触发；04、07 未触发 | 受阻 | MoRe 已查、COLM 验证止点隔离 |
| SRC-LLAMA-CPP | 报告日 09-05 单次具名 b3631 | 已检查 | 既有量化格式，不重作新版本 |
| 补检：[PyPI](https://pypi.org/) | [六个当窗分发](../_sources/PYPI.md#2024-w36) | 已检查 | 分发不能替正式时钟 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PyTorch v2.4.1](https://github.com/pytorch/pytorch/releases/tag/v2.4.1) | 2024-09-05 | 固定 stride 的可写参数不再强制布局物化；3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#layout-plan-必须跨算子优化并单独验证-cost-model) 独立写前、保存与写后复核通过 |
| [vLLM v0.6.0](https://github.com/vllm-project/vllm/releases/tag/v0.6.0) | 2024-09-05 | 异步输出队列让已采样状态推进与主机后处理分工；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md) 与 Ch50 分开已采样状态、后处理和输出交付；只留确版实例 |
| [DeepSpeed v0.15.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.1) | 2024-09-05 | 每次真实 optimizer step 的梯度 dtype 及解除临时绑定；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md) 的累积、master 与 optimizer 状态 dtype 分责；#6485 仅报告 |
| [SGLang 0.2.15](https://pypi.org/project/sglang/0.2.15/) | 2024-09-02 | MLA 用 FP8 权重的 BMM 分支及加载语义；09-04 同族 0.3.0 官博和分发另记；3+2+2=7 | 深入完成 | 已有覆盖：`MODEL-KV-CACHE` [Ch19](../../../../books/part-02-model/19-kv-cache.md) 与 Ch45/51 的低秩状态和执行分责；两个 FP8 分支与 BF16 回退保确版 |

## 4. 证据与知识整合

### [PyTorch v2.4.1](https://github.com/pytorch/pytorch/releases/tag/v2.4.1)

[#133452](https://github.com/pytorch/pytorch/pull/133452.diff)不是放宽所有布局约束，而是保留实际变更对后续消费者可见：旧路径可能为了 stride 约束先物化副本；现在该固定布局分支跳过 schema 声明会写的参数，不把原地修改丢给临时张量。附回归源码未执行。Docker 打包方式和不同 GPU/OS 的其它修补不支撑整体兼容。

### [vLLM v0.6.0](https://github.com/vllm-project/vllm/releases/tag/v0.6.0)

合格路径把模型输出及其调度元数据入队，并推进已采样 token 的内部状态，后处理由 callback 消费；退回同步或结束时清空队列。对照 [确版 engine](https://github.com/vllm-project/vllm/blob/v0.6.0/vllm/engine/llm_engine.py#L1490-L1610)可见，多步未用完时缓存原调度的控制是另一处分支。设备、PP、eager 等仍限制 async。输出构造重叠不等采样相互脱依赖，也不保证客户端先收到。

### [DeepSpeed v0.15.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.1)

[#6485](https://github.com/deepspeedai/DeepSpeed/pull/6485.diff)在每次真实 optimizer step 前按 master partition dtype 绑定累积梯度，非 FP32 累积时 step 后清除临时绑定。不把累积、消费和 moment 的 dtype 合并。#5352 仅统一分片组实参名字，仍区分兼容旧选项与冲突；不是新分片策略。仅按受影响路径谈正确性，不推收敛或跨版本 checkpoint。

### [SGLang 0.2.15](https://pypi.org/project/sglang/0.2.15/)

三份官方 wheel 已以摘要和代码对照：窗前已有 MLA 权重拆分与常规 BMM，09-02 包加入按权重 dtype 选择 FlashInfer FP8 BMM、加载后材料化投影；[09-04 同族公告](https://www.lmsys.org/blog/2024-09-04-sglang-v0-3/)对应的模型文件逐字不变。编译的基础入口亦早已存在，后续有 graph 输入/产出的改动，不等重发整条编译路线。模型权重精度、KV cache 精度和 Radix 资格分别验，保作者 H100/ShareGPT/TP 与关闭 Radix 的配置，不将整体倍率归一个 kernel。

### 跨日与排除

OLMoE 的 09-04 精确论文和评测证据沿 [09-05 日报](../../09/05/README.md#4-证据与知识整合)，其产品记录与技术稿不互换。KServe 同名 RC 的 PyPI 分发不重列；MoRe、ViewCrafter、Yi-Coder、LAM 和已触发的会议只沿[实际日级处置](./_sources/EVIDENCE.md#日级复用)。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理；Books 写后与整周独立复核见 §6。

**本窗终态保留项：** 七份 Daily §5 及其具名论坛/机构停止点仍有效，收到同身份同期材料时仅重开该条，不恢复暂停项。Triton 需同版可定日公开记录、NCCL 需厂家同期时钟，机构缺档需当期具名原件；这些不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者、非写入者）
结论：通过

核 09-02～09-08 七份日报窗口及 llama.cpp、OpenReview 实际触发，A 三件正式对象与 B/PyPI 分开。独立实读 #133452、#6485、vLLM engine/config；重取三份 SGLang wheel 验 SHA，并核 DeepSeek 模型文件 0.2.15 和 0.3.0 一致、窗前 post2 不含 FP8 BMM。代表排除 KServe 同名 RC 的分发、OLMoE 已验同族和无独立差额的 #5352。实际回读 Ch49 新段、Layout Plan 首段、完整 Elk 后段、对应末注，并与 W17 功能化的显式克隆和返回对照；独立写后通过，不推广任意 alias 或忽略布局。未运行历史回归；V3 一致性校验通过。
