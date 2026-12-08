# Weekly Research — 2025-W16

**规范：** V3
**窗口：** 2025-04-13 ～ 2025-04-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T11:31:16+08:00

## 1. 结论

按北京时间 04-20 汇编窗口核验。七份 Daily 的实际窗口与各自独立签收均已确认，周增量不重列已处理材料。两批独立准入九项之外，具名差额保留 WorldMem、SAIL、InstructRAG 三项。十二项中十项标准、两项深入，均有冻结版本、证据边界和 Books 处置；整周独立复核通过。筛选止点和外部恢复条件见[来源记录](_sources/SOURCE_RECONCILIATION.md)。

本周能确定三个不同的接口：DeepSpeed 按训练步选择编译 pass，不因此保证所需状态存在；SGLang 让 P/D 调度器消费传输抽象，不等后端都可互换；异步 rollout 的四步对照来自 DeepScaleR，不是 INTELLECT-2 成品。[Ch27](../../../../books/part-04-training-system/27-data.md#一个三域配比小例子)已整合同预算的单尺度排序基线与代理/目标指标分离，[主协调独立 POST](_sources/BOOKS_PROPOSAL.md#pre实际写入与-post)已通过，仅覆盖该章实际写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七日 §2/§5/§6 实际复用](_sources/SOURCE_RECONCILIATION.md#日级窗口与原停止位置)；Preparedness v2、CLI 已验 | 受阻 | 三篇正文首可读时钟彼此独立，不能用预告或 METR 补 |
| SRC-ANTHROPIC | [七日 Daily](_sources/START.md) | 已检查 | 仅原已验来源切片 |
| SRC-GOOGLE-AI | [七日 Daily](_sources/START.md)；Gemini Flash / Veo 原处置 | 受阻 | Google Research Pubs 旧目录不齐 |
| SRC-META-AI | [七日 Daily](_sources/START.md)，FAIR 合发正文及单件证据分开 | 受阻 | 子项精确首发、Locate 3D 同稿与独立历史目录 |
| SRC-QWEN | [七日 Daily](_sources/START.md) | 已检查 | 保留原博客和具名项目范围 |
| SRC-DEEPSEEK | [七日 Daily](_sources/START.md)，具名 API 和 repo | 受阻 | 04-16/17 具名查询停点及 Research 旧档 |
| SRC-MOONSHOT | [七日 Daily](_sources/START.md)平台及具名仓 | 受阻 | 原组织 API 限制、Kimi-VL Base |
| SRC-TENCENT-HUNYUAN | [日级暂停](_sources/SOURCE_RECONCILIATION.md#日级窗口与原停止位置) | 受阻 | 只在用户恢复后查，不访问或替代 |
| SRC-ZAI | [04-15 模型事件](../../04/15/README.md)与 Transformers 确版差额分开 | 受阻 | Research 同期目录缺 |
| SRC-BYTEDANCE-SEED | [七日 Daily](_sources/START.md)；Seedream 卡/正文及 UI-TARS 原处理 | 受阻 | 04-15 Seedream 当时机制/反侧原件缺 |
| SRC-BAIDU-ERNIE | [七日 Daily](_sources/START.md)具名博客和代码 | 受阻 | 缺当期带日旧目录 |
| SRC-XIAOMI-MIMO | [七日 Daily](_sources/START.md)首代来源核验 | 受阻 | 原始资产晚出，早期可定日披露未恢复 |
| SRC-MINIMAX | [七日 Daily](_sources/START.md)，中文 MCP 公告与具名包 | 受阻 | 历史中文技术和 Agent 页面不齐 |
| SRC-ARXIV | [旧稿具名差额及逐日来源](_sources/SOURCE_RECONCILIATION.md#旧稿论文的具名划界) | 受阻 | 具名筛选已留痕；同期早稿及缺失分类原页仍按 §5 保留。不用 Catchup |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 04-09→05-07 | 已检查 | 仅公开日期切片 |
| SRC-AI2 | [Research 73–81](https://allenai.org/research?o=72) 04-09→04-15→04-28 | 已检查 | DataDecide 机构发布和 arXiv 归档分开 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)末尾 05-29 Kontext | 受阻 | 缺本窗技术历史切片 |
| SRC-PHYSICAL-INTELLIGENCE | [研究列表](https://www.pi.website/) 02-26 HiRobot→04-22 π0.5 | 已检查 | 仅实读公开列表 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 2024-12-02→2025-09-16 | 已检查 | 不推断未公开研究 |
| SRC-SSI | [Updates](https://ssi.inc/updates)最早 07-03 | 受阻 | 缺同期技术目录 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)、[Newsroom](https://reflection.ai/newsroom) | 受阻 | 当前页不提供同期可定日科研目录 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 2026-03-10 正式启动 | 不适用 | 公开入口晚于本窗 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)最早 09-10 技术帖 | 已检查 | 不外推未列早稿 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 02-28→04-15→04-28→05-11 | 已检查 | 启动方案、对照与成品独立 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)历史 4 月切片及 04-08 原稿边界 | 已检查 | 不扩暂停的 AI for Science |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) | 受阻 | 当前公开技术面较晚，缺同期目录 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/zh/updates) 2025-12-01 Introducing | 不适用 | 公开来源晚于窗口 |
| SRC-SAND-AI | [MAGI-1](https://github.com/SandAI-org/MAGI-1)和 [MagiAttention](https://github.com/SandAI-org/MagiAttention/blob/main/docs/source/blog/magi_attn.md) 04-21 | 已检查 | 两项均窗外 |
| SRC-EVERMIND | [官方研究汇总](https://evermind.ai/ai-info-page) | 受阻 | 后期档不代本窗旧档 |
| SRC-METR | [Research](https://metr.org/research/)及[04-16 初评](https://metr.org/evaluations/openai-o3-report/)的摘要/对象，定点与七日记录去重 | 已检查 | 早期 checkpoint、更新测量人口与旧分数不同，不读风险任务 |
| SRC-PYTORCH | [PyPI、2.7.0 与 `shard` 主线切片](_sources/SOURCE_RECONCILIATION.md#主线定点补查) | 已检查 | 无窗内正式包或该切片命中，不推全库 |
| SRC-MEGATRON-LM | [rc2→rc3 确版 wheel](_sources/SOURCE_RECONCILIATION.md#新确版差额与第二批判断) | 已检查 | 只确立 dynamic serving 差额，不能借正式版 |
| SRC-DEEPSPEED | [0.16.6/7 与 exact diff](_sources/FIRST_BATCH.md#实际首批准入) | 已检查 | 只采编译排期与具体状态守卫 |
| SRC-VERL | [包时钟及 `rollout` 两条合并](_sources/SOURCE_RECONCILIATION.md#主线定点补查) | 已检查 | 既有配置转发和 CI，不当新 offload 策略 |
| SRC-VLLM | [0.8.4 注意力已验](../../04/15/README.md#vllm-v084)、[同版三项定点](_sources/SOURCE_RECONCILIATION.md#主线定点补查) | 已检查 | formatter 的分帧不证明传输零拷贝，报错提示不改变配置 |
| SRC-SGLANG | [确版 wheel 差分](_sources/FIRST_BATCH.md#sglang-确版定位) | 已检查 | post2 窗外；本轮只采用 P/D 抽象 |
| SRC-TRITON-LANGUAGE | [包时钟及 `pipeline` 主线 #6437](_sources/SOURCE_RECONCILIATION.md#主线定点补查) | 已检查 | 属性/测试迁移不足以证明执行机制变化 |
| SRC-FLASHINFER | [包时钟及 `attention` 主线 #1007](_sources/SOURCE_RECONCILIATION.md#主线定点补查) | 已检查 | `return_lse` 仅局部兼容说明，不等于首次支持 LSE 或新 kernel |
| SRC-NCCL | [PyPI、2.26.2→2.26.3](_sources/SOURCE_RECONCILIATION.md#周源与触发实际检查) | 已检查 | 只涵盖发包和正式版本面 |
| SRC-HF-TRANSFORMERS | [确版 wheel 与 #37388](_sources/SOURCE_RECONCILIATION.md#新确版差额与第二批判断) | 已检查 | 库兼容与模型质量/实测分开 |
| SRC-KSERVE | [正式版边界及 `inference` 主线 #4325](_sources/SOURCE_RECONCILIATION.md#主线定点补查) | 已检查 | 显式元数据选择只按合并计，不写成稳定发行或权限保证 |
| SRC-RAY | [相邻发布、PyPI 与 `serve` 题名切片](_sources/SOURCE_RECONCILIATION.md#主线定点补查) | 受阻 | 正式包已查；官方主线切片 403，按 §5 恢复 |
| SRC-MCP | [协议及 Python SDK 主线定点](_sources/SOURCE_RECONCILIATION.md#主线定点补查) | 已检查 | 三条文档/示例，Python `transport` 切片零；不当协议变化 |
| SRC-OPENREVIEW | [日级具名触发与停止点](_sources/SOURCE_RECONCILIATION.md#日级窗口与原停止位置) | 受阻 | FLIP 早稿及 04-18 #74/#108，不重试验证 |
| SRC-JAX | [0.6.0/#27873](_sources/SOURCE_RECONCILIATION.md#新确版差额与第二批判断) | 已检查 | 暂限 AOT wrapper 正确性 |
| SRC-TENSORRT-LLM | [0.18.2 稳定版及 0.19.0rc0](_sources/SOURCE_RECONCILIATION.md#新确版差额与第二批判断) | 已检查 | 0.18.2 仅维护公告；RC 不代稳定版 |
| SRC-GATEWAY-INFERENCE | [0.3.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.3.0) 04-02 | 未触发 | 日期参照，不扫常规 PR |
| SRC-A2A | [官方初发](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/) 04-09 | 未触发 | 初发窗外 |
| SRC-MLCOMMONS | [v5.0](https://mlcommons.org/2025/04/llm-inference-v5/) 04-02 | 未触发 | 该轮次窗外 |
| SRC-USENIX | [NSDI 技术议程](https://www.usenix.org/conference/nsdi25/technical-sessions) 04-28 正式向公众公开 | 未触发 | 须具名会前公开原件才能定点重开 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSpeed v0.16.6/7](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.6) | 2025-04-16 | 同族 04-16 包、04-17 Release、04-18 守卫：区分编译 pass 排期与可选状态消费；3 + 2 + 2 = 7 | 深入完成 | 仅报告：`TRAIN-DEEPSPEED` Ch41 已有工作集和状态消费主线，早版断言不推广 |
| [INTELLECT-2 启动公告](https://www.primeintellect.ai/blog/intellect-2) | 2025-04-15 | 分离 rollout 与 learner，发布更新权重供后续采样；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PPO` [Ch32 rollout 与更新顺序](../../../../books/part-04-training-system/32-ppo.md#ppo-的一次训练迭代) |
| [SGLang 0.4.5.post1](https://pypi.org/pypi/sglang/0.4.5.post1/json) | 2025-04-16 | Decode 请求队列改持 KV 传输抽象；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 Handoff 状态机](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机) |
| [Ai2 DataDecide](https://allenai.org/blog/datadecide) | 2025-04-15 | 同预算单尺度与多尺度语料排序；分开小规模 likelihood 与目标 accuracy；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 配比基线](../../../../books/part-04-training-system/27-data.md#一个三域配比小例子)，[独立 POST 通过](_sources/BOOKS_PROPOSAL.md#pre实际写入与-post) |
| [Megatron Core v0.12.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/v0.12.0rc3) | 2025-04-16 | 为每条 decode 请求按长度上限和终止 token 联合决定活跃状态；3 + 1 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md)区分模型停止与实际清理 |
| [Transformers 4.51.3](https://github.com/huggingface/transformers/releases/tag/v4.51.3) | 2025-04-14 | 版内新增 GLM-4 的 AutoClass 配置/模型分派；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md)已把 runtime compatibility 与质量分开 |
| [JAX 0.6.0](https://docs.jax.dev/en/latest/changelog.html#jax-0-6-0-april-16-2025) | 2025-04-17 | 受测 `wraps` 路径不再把对内层 callable 的 AOT 入口静默复制到外层；3 + 1 + 2 = 6 | 标准完成 | 仅报告：确版 Python wrapper 的拒绝路径，不改 Books 的跨框架执行契约 |
| [TensorRT-LLM v0.19.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.19.0rc0) | 2025-04-19 | executor 层附加输出声明、按 `gatherContext` 分组的拷贝索引；3 + 2 + 1 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)已有执行接口与状态验证；RC 游标仅为实例 |
| [METR o3/o4-mini 初评](https://metr.org/evaluations/openai-o3-report/) | 2025-04-16 | 更新题集与早期 checkpoint 分别限制纵向和正式版本可比性；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)已有完整被测对象、测量人口和量尺身份 |
| [WorldMem v1](https://arxiv.org/html/2504.12369v1) | 2025-04-18 | 将历史帧留存与按位姿/时间限定读入分开，增大读入数在受测任务可反退；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#memory-架构为何从静态-cache-演进)已分开历史表示、状态与生成读入，局部帧数只留周报 |
| [SAIL v1](https://arxiv.org/html/2504.10462v1) | 2025-04-15 | 在共同语言初始化和 32M–512M 图文对实验下，对照统一主干与有预训视觉编码器的取舍；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#多模态联合训练)已保留联合训练与专用视觉模块的适用条件 |
| [InstructRAG v1](https://arxiv.org/html/2504.13032v1) | 2025-04-18 | 图上组合历史指令路径，相对直接召回单条旧路径有局部消融依据；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#状态表示的充分性与经验适用条件)已有经验复用与当前状态/实际执行分责；图组合保为局部实例 |

## 4. 证据与知识整合

### [DeepSpeed v0.16.6/7](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.6)

[0.16.6 确版源码](https://raw.githubusercontent.com/deepspeedai/DeepSpeed/v0.16.6/deepspeed/compile/backend.py)按名字注册 pass，只在 global_steps 等于当前排期项时弹出该项；它证明启用时点选择，不证明任何序列都合法或所需状态自动存在。[#7225](https://github.com/deepspeedai/DeepSpeed/pull/7225.diff)守卫拒 DeepSpeedZeRoOffload 这一具体 optimizer-less 表征，不泛化为一切无 optimizer 组合；[#7227](https://github.com/deepspeedai/DeepSpeed/pull/7227.diff)要求连续梯度缓冲属性存在且非空才 offload。[#7115](https://github.com/deepspeedai/DeepSpeed/pull/7115.diff)的局部 async all-reduce 成对有 wait，不代表整训练步重叠。Ch41 已分普通 ZeRO 消费视图、实际状态存在与 offload 工作集，保留早版契约实例，不把 v0.18.0 形状例回填。未执行或压测。

### [INTELLECT-2 启动公告](https://www.primeintellect.ai/blog/intellect-2)

同期 Prime-RL 和 Asynchronous Reinforcement Learning 段支持 rollout worker 用其持有的 policy 产生轨迹、learner 更新后发布新权重给后续取样。四步滞后是 DeepScaleR 对照；不是 05-11 成品评估、不是普遍滞后阈值，不能由该图批准全通信重叠。Ch32 已分行为策略版本、由谁刷新和旧 rollout 滞后的约束；不采用通用安全或异构兼容结论。未运行当时训练。

### [SGLang 0.4.5.post1](https://pypi.org/pypi/sglang/0.4.5.post1/json)

[双方确版 wheel 与 SHA](_sources/FIRST_BATCH.md#sglang-确版定位)。0.4.5 已有 P/D，post1 的 decode.py L31、L57、L125–139 显示依赖、持有类型及构造改为消费 base Receiver 与选定实现；从确版只确认分责，不外推后端互换、握手、TP、恢复或吞吐。Ch55 已解释发送状态、接收完备后才消费和回收责任，此包是局部实例。

### [Ai2 DataDecide](https://allenai.org/blog/datadecide)

04-15 公告与 [exact-v1](https://arxiv.org/html/2504.11393v1) 北京 04-16 arXiv 公告为同族。§2 以两份语料在目标 1B 模型下游评价的排序为答案；§3.2/Fig. 3 将参加拟合的训练规模成本求和，八种外推不超过该实验的单尺度排序前沿。外推只用默认 seed，不是相同重复协议；噪声与真实跨规模反序不能靠一张图区分。§3.3–3.4/Figs. 4–6 保留连续 likelihood 为一些小规模任务提供排序分辨率、接近目标规模离散 Accuracy 有反超，以及数学任务不获同样改善的反侧；改用目标 likelihood 不是修复 Accuracy 预测。没有复现。[Ch27 实际写入](_sources/BOOKS_PROPOSAL.md#pre实际写入与-post)只补同预算基线和代理/目标分离，不采用速比。

### [Megatron Core v0.12.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/v0.12.0rc3)

[rc2→rc3 两份确版](_sources/SOURCE_RECONCILIATION.md#新确版差额与第二批判断)和 [RC3 controller](https://github.com/NVIDIA/Megatron-LM/blob/v0.12.0rc3/megatron/core/inference/text_generation_controllers/text_generation_controller.py#L337)一致：先为刚生成的 token 执行 `+= 1`，再只保留非终止 token 且新长度小于该请求上限的活跃项，因此达到上限也会进入 finished IDs。它关闭的是调度活跃条件，不是证明 KV 已回收、stream 已关闭或性能提升。Ch42 已分别管理停止和释放，不写 RC 实现到通用正文。

### [Transformers 4.51.3](https://github.com/huggingface/transformers/releases/tag/v4.51.3)

[确版 wheel 与 #37388](_sources/SOURCE_RECONCILIATION.md#新确版差额与第二批判断)的配置表把 `glm4` 解析到 `Glm4Config`，模型表把它分派到相应的 CausalLM、序列分类和 token 分类实现。它解决的是指定包版本能否识别并分派工件；没有运行这些模型，不据映射批准权重、任务效果或任意安装组合。[04-15 Daily](../../04/15/README.md)的权重公告不是这个库级事件，保留原结论不扩大。

### [JAX 0.6.0](https://docs.jax.dev/en/latest/changelog.html#jax-0-6-0-april-16-2025)

[#27873](https://github.com/jax-ml/jax/pull/27873.diff)把 `trace/lower` 放到实际 jit/pmap 对象的类型上；以前 `functools.wraps` 会复制内层的实例 `__dict__`，将其 AOT 方法带到外层，调用这个 AOT 入口会绕过外层语义。补丁的测试覆盖直接对象仍可 lower、所测 `wraps` 外层没有 `lower` 的对照；不是所有包装都报错，也不外推所有接口或版本。未复跑，作为确版接口历史，不重复写跨栈一般规则。

### [TensorRT-LLM v0.19.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.19.0rc0)

PyPI 与 GitHub 正式 RC 有不同的公开日。[0.18.2](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.18.2/cpp/include/tensorrt_llm/executor/executor.h#L193)已有请求级 `OutputConfig::AdditionalModelOutput`，不能写成首创。[RC 确版拷贝](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.19.0rc0/cpp/tensorrt_llm/batch_manager/utils/inflightBatchingUtils.cpp#L127)依 executor 声明查找字段，以 `gatherContext` 选择两套游标之一，最后核对应张量首维是否吻合。检查没有证明可迁移、吞吐或端到端正确，亦不从同 RC 名的 PyPI 上传日推二进制实现。Ch49 已分开接口与状态验证，本条只保 RC 反例。

### [METR o3/o4-mini 初评](https://metr.org/evaluations/openai-o3-report/)

只采用初评开头的两条方法学确认：测试对象是正式发布前三周取得的较早 checkpoint；题集已更新，作者明确说不能直接与他们的旧测量结果相比。Ch66 已要求同时绑定模型与评测人口，不以成品名称串联旧量尺。[04-16 Daily](../../04/16/README.md)处理的是 OpenAI Preparedness v2；[04-17 Daily](../../04/17/README.md)仍保留模型家族三件正文的原停点。METR 不是三件原文的日期证据，不改任何已验 Daily 结论；不采用效果数字或风险任务。

### [WorldMem v1](https://arxiv.org/html/2504.12369v1)

§§3.3–3.4 把历史画面、位姿、时间戳存为外部记忆，当前生成只读取按视野重叠和时间筛选的有限帧，再用交叉注意力消费。Table 5 将随机抽取与置信度筛选、去冗余区分；§6.2 Table 7 在其 Minecraft 设置中读入 8 帧优于 16 帧，PSNR、LPIPS 和 rFID 三项同向反退。这支持分别定留存与读入预算，不是默认读 8 帧。§6.1 明示库随历史增长且遮挡可能使重叠不足；重访图像不是可提交的真实世界状态。Ch25 已承载这项分责，未复现或改书。

### [SAIL v1](https://arxiv.org/html/2504.10462v1)

§4.3.1/Fig. 1A 用同一语言主干架构及初始化、相同输入 token 量级和共同微调集，对照一体主干与带 SigLIP-SO 模块的版本；两边全参可训，但 SigLIP 此前的昂贵预训并未消失。低至 32M 图文对模块化对照领先，到 512M 只在受测评价子集接近。§4.3.3/Table 6 中空间和部分知识分项方向不同，不能从图文样本规模推出总算力胜负或去掉视觉模块总更好。Ch23 保留数据不足时的专用分支，本件提供可扫描数据预算的历史对照，不把现有 attention 或位置编码写成首创。

### [InstructRAG v1](https://arxiv.org/html/2504.13032v1)

§4.2 将历史指令分解成可组合节点；§5.2 Table 5 去图对照改为从原存储中直接召回整条路径，不能与单独移除 RL-Agent 或 ML-Agent 的效果合并。只采用 HotpotQA 的这一消融来说明，复用经验时值得并列检查可组合路径和整条旧路径。Tables 6–7 的节点阈值与候选路径数在同任务上选择，另有图构建、训练、适应和测试开销，不批准普遍迁移或净提速。历史经验只提候选，仍由 Ch79 的当前条件与执行结果决定是否采用；不写 Books 新规则。

## 5. 缺口与下一步

**本窗终态保留项：** [日级独立停点](_sources/SOURCE_RECONCILIATION.md#日级窗口与原停止位置)含 Google/FAIR/Z.ai/ERNIE/MiniMax 等带日官方目录、OpenAI 三篇同文、Seedream 早稿、AdaVid、访问受限论坛、分类原页及 FourierNAT 指标、曲线勘误。须对应的同期官方目录、带准确日期的同版正文、原运行记录或勘误才定点重开；用户暂停的入口只待其解除，受访问约束的入口不绕过、不以旁源代签。[Ray](_sources/SOURCE_RECONCILIATION.md#主线定点补查)须取得可合法读取的官方时间窗查询结果或具名合并记录。上述保留项不用于正面证据，不进入 Books，不支撑无遗漏断言。

**窗外。** 04-21 Sand.ai、05-11 Prime 成品、已证窗外的旧稿论文不倒填或改其他日期。

## 6. 复核

复核者：主协调（本周报告非作者、Ch27 实际写入非作者；区别于报告作者 Lagrange）。

结论：通过

已对照七日窗口与 §6、周源查询和停止范围、全 12 项确版证据与 Books 处置、关键排除和分层样本。更正 M1 耗时与题集口径及 xVerify 扩增前后计数；Ch27 正文、邻接与末注从磁盘单独回读通过。[独立复核](_sources/INDEPENDENT.md)与 V3 结构校验分开，外部保留仍按 §5 隔离。
