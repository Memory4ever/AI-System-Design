# Weekly Research — 2024-W19

**规范：** V3
**窗口：** 2024-05-05 ～ 2024-05-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:45:56+08:00

## 1. 结论

05-12 周日汇编。KServe RC 分开传递模型与 tokenizer 修订，不自动验配对；Ray Serve 把 checkpoint 的目标副本数交回 autoscaling 注册，不拿观测到的 actor 数作目标。Transformers 修的是 FX 可跟踪性；vLLM 启用可选的 FlashInfer paged decode，不代表同一后端也实现 prefill 或混批。

七份完成 Daily 已按来源窗复用。四个发布家族已有确版作者判断，唯一 A 对象 vLLM v0.4.2 的两项增量已经独立准入；其余三件交 Lagrange 定点核。没有 Books 写入；Triton 裸 tag 与 NCCL 旧对象等外部保留不作覆盖证明。未签整周终验。

## 2. 来源覆盖

[逐日窗口与首批](./_sources/FIRST_PASS.md)、[机构目录](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release A 恢复收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B](../_sources/RELEASES_B.md#2024-05)、[本周 PyPI](../_sources/PYPI.md#2024-w19)。本表结果只指实际可读并与本窗相交的范围。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 六份 Daily 的可见官方切片 | 受阻 | 一日同期入口留原日报恢复条件 |
| SRC-ANTHROPIC | 五份日级已核具名及目录 | 受阻 | 两日原目录/可定日技术材料 |
| SRC-GOOGLE-AI | 三份可见日级范围，含具名 ExeDec 对照 | 受阻 | 四日同期目录 |
| SRC-META-AI | 四份日级具名或目录实际范围 | 受阻 | 三日 FAIR 当期材料 |
| SRC-QWEN | 七日已核博客/具名工件 | 已检查 | 限日级记录 |
| SRC-DEEPSEEK | 两份已核，五份保留目录缺口 | 受阻 | 只定点恢复对应官方档 |
| SRC-MOONSHOT | 四份已核，三份保留原层缺口 | 受阻 | 不推早期技术未公开 |
| SRC-TENCENT-HUNYUAN | 七日均按授权暂停 | 受阻 | 不打开同源或等价入口 |
| SRC-ZAI | 一份已核，六份保留原档缺口 | 受阻 | 需同期原始研究档 |
| SRC-BYTEDANCE-SEED | 七份保留各自官方入口差额 | 受阻 | 不补不存在的日期字段 |
| SRC-BAIDU-ERNIE | 四份已核；05-11 千帆导入 Transformers 4.40.2 只作消费端兼容 | 受阻 | 三日同期技术档；不由官网后版推旧接口 |
| SRC-XIAOMI-MIMO | 七日均判不适用 | 不适用 | 仅该公开项目尚未启动 |
| SRC-MINIMAX | 七日已有同期入口差额 | 受阻 | 依各日 §5 定点恢复 |
| SRC-ARXIV | 七日主题范围与原榜/窗口复用 | 已检查 | 未重扫，不从范围内读取推出全学科召回 |
| SRC-MISTRAL | 官档 04-17→05-23/05-29 夹界 | 已检查 | 仅消息/版本档切片 |
| SRC-AI2 | Research `o=99` 04-23→05-16 夹界，Papers 按既有主题 | 已检查 | 2024 Papers 不是逐日公布档 |
| SRC-BLACK-FOREST-LABS | 08-01 官发起点 | 不适用 | 限本机构公开发布线 |
| SRC-PHYSICAL-INTELLIGENCE | 官档早侧只有 10-31 π₀ | 受阻 | 缺同期技术档，不据缺页判未存在 |
| SRC-WORLD-LABS | 官档旧侧见 12-02 原型及公司外链 | 受阻 | 缺可定日同期机构技术原件 |
| SRC-SSI | 官网及 Updates 的旧侧止于后出 09-04 | 受阻 | 缺同期机构起点或技术档 |
| SRC-REFLECTION-AI | 公开 Blog/Newsroom 后出页夹界 | 受阻 | 缺本周原件，不读风险正文 |
| SRC-AMI-LABS | 2026 官发起点 | 不适用 | 不取前身项目 |
| SRC-THINKING-MACHINES | Connectionism/News 所获均为窗后 | 受阻 | 缺可定日同期官方原件 |
| SRC-PRIME-INTELLECT | 官档 04-23→07-01/07-11 | 已检查 | 限所见历史目录 |
| SRC-SAKANA-AI | Blog 04-22→06-13 夹界 | 已检查 | 不推全仓无变 |
| SRC-RECURSIVE | 2026 才公开启动 | 不适用 | 限该公开发布线 |
| SRC-MIND-LAB | 2025-12-01 公开介绍 | 不适用 | 不取母机构作品 |
| SRC-SAND-AI | Research 与具名原件只到 2025-04-21 | 受阻 | 缺本周同期档/版本 |
| SRC-EVERMIND | Blogs 早侧为 2025-11 | 受阻 | 缺本周具名官方材料 |
| SRC-METR | Research 03-15→08 月可见历史夹界 | 已检查 | 仅普通评价范围，不打开风险任务或流程 |
| SRC-PYTORCH | A 恢复后末页已取，W19 无正式对象 | 已检查 | 限正式对象 |
| SRC-MEGATRON-LM | A 恢复后末页已取，W19 无正式对象 | 已检查 | 限正式对象 |
| SRC-DEEPSPEED | A 恢复后两页已取，W19 无正式对象 | 已检查 | 不据邻周推出源码无变 |
| SRC-VERL | A 末页最早 11-01 RC | 已检查 | 只证正式对象线，不推早期仓库 |
| SRC-VLLM | A 当窗唯一对象 `v0.4.2`，`2024-05-05T04:31:08Z`，ID 154286641；首包亦为 BJT 05-05 | 已检查 | [两项具名增量](./_sources/FIRST_PASS.md#a-恢复后新候选vllm-v042)已通过独立首批准入，同一发布家族；包时钟不代替对象 |
| SRC-SGLANG | A 恢复后 W19 无正式对象，包 0.1.15 属 W20 | 已检查 | 包与对象分开 |
| SRC-TRITON-LANGUAGE | 恢复后全表确认 2024 无正式 Release 对象 | 受阻 | 只保裸 tag 历史，需同版同期公告，不由空 Release 否证 |
| SRC-FLASHINFER | B 05-02 v0.0.4→06-20 v0.0.5 夹窗 | 已检查 | 限正式对象，无本周新件不推全仓 |
| SRC-NCCL | 共享 B 的厂商旧档与 PyPI 本周切片；原 API 恢复后八个具名旧 Release 对象均 404 | 受阻 | 只证所查对象当前不可取得，不否定旧版本、文档或分发 |
| SRC-HF-TRANSFORMERS | B 的 4.40.2 / PyPI 首件、具名补丁 | 已检查 | 只取两类 FX 修补，不把模型家族重发 |
| SRC-KSERVE | B 0.13.0-rc0 / PyPI 同版、两个具名补丁 | 已检查 | RC 不代表 stable；后续项不回填 |
| SRC-RAY | B 2.21.0 / PyPI 同版、Serve 恢复补丁 | 已检查 | 限该版恢复条件，不推完整状态或所有工作负载 |
| SRC-MCP | 正式 SDK/规范公开线从后出 10 月起 | 不适用 | 只限已核公开发布线 |
| SRC-OPENREVIEW | 复用 Daily 中 ICLR 具名身份和已读早稿 | 受阻 | 不重试原验证/暂停论坛，不以会期代正文首次公开 |
| SRC-MLSYS | 复用 05-07/11 具名会期与 Vidur 正式 PDF 的原判断 | 已检查 | 不从会期推 PDF 日期，不遍历整届 |

## 3. 候选与判断

四个发布家族；vLLM 已通过独立首批准入，其余三项的独立校准与整周终验待记录。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [KServe 0.13.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.13.0-rc0) | 2024-05-07 | tokenizer 与模型身份分开传递，异步输出是另一接口；2+2+2=6 | 标准完成 | 仅报告：`PLATFORM-KSERVE` [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#control-plane-与-data-plane) 已把 tokenizer/config、artifact 与运行验证分开；此处是 RC 级具体实现 |
| [Ray 2.21.0](https://github.com/ray-project/ray/releases/tag/ray-2.21.0) | 2024-05-09 | checkpoint 的目标副本数传回 autoscaling 注册，恢复 caller 不消费返回值；3+2+2=7 | 深入完成 | 仅报告：`PLATFORM-PRODUCTION` [Ch73](../../../../books/part-06-ai-infrastructure/73-production-best-practice.md#capacityfailure-与-recovery) 已分别验容量、控制面和恢复；特定注册修补不改变通用恢复状态合同 |
| [Transformers 4.40.2](https://github.com/huggingface/transformers/releases/tag/v4.40.2) | 2024-05-07 | 把可跟踪的张量构造与 mask 算术修补分开，限定 Neuron/FX；2+1+2=5 | 深入完成 | 仅报告：固定追踪兼容修补，不改 `INFER-TENSORRT-LLM` 的图与执行制品区分 |
| [vLLM v0.4.2](https://github.com/vllm-project/vllm/releases/tag/v0.4.2) | 2024-05-05 | 可选 FlashInfer paged decode 与可选 fully sharded LoRA 的确版执行边界；2+2+2=6 | 标准完成 | 仅报告：`INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md#dynamic-lora-进入-runtime-后改变了什么) 已讲 runtime 与 kernel 职责；两条旧版路径不证明通用组合或适合写入长期知识 |

## 4. 证据与知识整合

### [KServe 0.13.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.13.0-rc0)

[#3558](https://github.com/kserve/kserve/pull/3558.diff) 的 HF server 将 `model_revision` 分别交给 `AutoConfig` 与对应权重加载器，`tokenizer_revision` 交给 tokenizer loader；测试传入相同的 commit，不证明独立给任意 ref 都能成功，也不保证两件制品原子加载或兼容。`--model_revision` 在 vLLM 参数分支另传为 `args.revision`；不将上述 HF 两路加载工件证明自动推广到不同后端。[#3475](https://github.com/kserve/kserve/pull/3475.diff) 另在 v1 predict 的 response 为 `AsyncIterator` 时走 `StreamingResponse`，测试有限字节流；不证明 SSE、取消、背压或启动 readiness。Ch61 仍要求检查制品 digest/tokenizer/config 和实际行为；不拿单一模型名或 HTTP 返回作发布门禁。W21 的 RC1 或 stable 不回填。

### [Ray 2.21.0](https://github.com/ray-project/ray/releases/tag/ray-2.21.0)

[#45118](https://github.com/ray-project/ray/pull/45118.diff) 的 [checkpoint 恢复 caller](https://github.com/ray-project/ray/blob/ray-2.21.0/python/ray/serve/_private/deployment_state.py#L1294-L1309) 先设置保存的目标状态，再把 `target_num_replicas` 交还 autoscaling 注册；不消费 `register_deployment` 的返回值，不以该返回值重写恢复目标。用 actor 名恢复 starting/current replica 是另一条路径。[register L103–124](https://github.com/ray-project/ray/blob/ray-2.21.0/python/ray/serve/_private/autoscaling_state.py#L103-L124) 的配置分支、返回限幅、重新构造 policy 和清空 `_policy_state`，不是恢复策略历史。测试分别用固定两个副本与 `min_replicas=max_replicas=2`；未运行，不外推变负载曲线或不中断。Ch73 已区分容量、恢复与上线验收，修补仅报告。

### [Transformers 4.40.2](https://github.com/huggingface/transformers/releases/tag/v4.40.2)

[#30259](https://github.com/huggingface/transformers/pull/30259.diff) 把追踪中的特定张量构造封成可接代理的调用，确版 [fx.py](https://github.com/huggingface/transformers/blob/v4.40.2/src/transformers/utils/fx.py#L1154-L1189) 在进入追踪时安装包装、正常退出时还原；没有把所有 Python 运算变成可捕获。模型侧的具名 mask 路径改用 causal slice 与 attention mask 的算术组合、比较零再 `masked_fill`，[#30610](https://github.com/huggingface/transformers/pull/30610.diff) 扩展同类修正到 DBRX。只采用所示 FX/Neuron 修补，不推其它 backend、动态形状全可导出或数值等价已复现。[05-11 千帆](../../05/12/README.md#4-证据与知识整合) 的导入版本是同版在一个消费端的兼容入口，不是源代码测试，也不重报该消费者发布。

### [vLLM v0.4.2](https://github.com/vllm-project/vllm/releases/tag/v0.4.2)

[#4353](https://github.com/vllm-project/vllm/pull/4353.diff) 接入 FlashInfer；[确版 forward](https://github.com/vllm-project/vllm/blob/v0.4.2/vllm/attention/backends/flashinfer.py#L146-L219) 让 paged decode 消费 worker 的 decode wrapper，普通 prefill 仍是 FlashAttention，明确不支持 sliding window、prefill/decode 混批或该路径的 prefix caching。[#3524](https://github.com/vllm-project/vllm/pull/3524.diff) 的可选 fully sharded LoRA 在[列并行](https://github.com/vllm-project/vllm/blob/v0.4.2/vllm/lora/fully_sharded_layers.py#L54-L71)先 gather 低秩中间量再算本地输出；[行并行](https://github.com/vllm-project/vllm/blob/v0.4.2/vllm/lora/fully_sharded_layers.py#L230-L245)做 reduce、把 LoRA 结果加到输出片段，下游仍须归约后才能消费。不能把两条子路径相加宣称无通信或已实测组合速度。上一版已有 [chunked prefill 开关](https://github.com/vllm-project/vllm/blob/v0.4.1/vllm/engine/arg_utils.py#L415-L420)，本版发布不重置首次支持。窗外的 FlashInfer 自身发布也不挪日期。

## 5. 缺口与下一步

**本窗终态保留项：**机构同期目录按 [原停点](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)。NCCL 老对象的 [八次 404](../_sources/RELEASES_B.md#nccl-旧档与受阻) 发生在 API 恢复且有余额时，不是当前限流；只待具名同版同期公开时钟，不重复查询。Triton 只等同版裸 tag 可定日官方公开原件；不重拉已恢复的 A 对象表。既有 Daily 隔离材料仍受各日 §5 限制。 有可查的同期同版原件才定点重开上述缺项，不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者；Lagrange 独立核前三项，主协调复核来源与第四项）

结论：通过

实际核 05-06～05-12 的七份日级回执、原归属与会刊按需触发。A 唯一 vLLM 正式对象与同日分发不双计；B 的 KServe RC、Ray、Transformers 及相邻 FlashInfer 已据原时钟区分。四家族复核保 RC 与异步接口分开、Ray 恢复目标而不恢复策略历史、Transformers FX 两类修补与实际 backend 范围、vLLM FlashInfer/LoRA 确版正反路径及两种通信分支。代表排除是 RC 依赖与 API 示例、日稿 Vidur/千帆同族、前版已存在的 chunked prefill；不从否定推整个项目无变化。仅报告、不更新 Books，外部缺口按 §5 待新原件。
