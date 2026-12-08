# Weekly Research — 2024-W21

**规范：** V3
**窗口：** 2024-05-19 ～ 2024-05-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:52:30+08:00

## 1. 结论

复用七份已验 Daily。四项新增分别核部署更新策略、tokenizer 与权重身份、标签/可见性、分组函数执行时机。工程 A 当窗正式对象为零。四项证据、来源停点和 Books 处置经独立终验；原候选和日期不变，没有 Books 写入。

## 2. 来源覆盖

汇编日 2024-05-26。逐份核对报告标题、实际前一日窗口、完成状态与非作者 §6：[05-20](../../05/20/README.md)、[05-21](../../05/21/README.md)、[05-22](../../05/22/README.md)、[05-23](../../05/23/README.md)、[05-24](../../05/24/README.md)、[05-25](../../05/25/README.md)、[05-26](../../05/26/README.md)。只复用实际 §2/§4/§5/§6，不重扫 Daily。周级查阅[机构档](../_sources/INSTITUTIONS.md)、[工程 A 恢复清单（七源 9 页）](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B 官方实查](../_sources/RELEASES_B.md)、[PyPI 窗](../_sources/PYPI.md#2024-w21)和[触发索引](../_sources/DAILY_TRIGGERS.md)。仅复用实际周切片，未重发 A 查询；不访问暂停源、不用 Catchup。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：受阻 3 / 检查 4；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-ANTHROPIC | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：检查 5 / 受阻 2；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-GOOGLE-AI | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：受阻 5 / 检查 2；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-META-AI | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：受阻 5 / 检查 2；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-QWEN | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-DEEPSEEK | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-MOONSHOT | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：受阻 5 / 检查 2；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-TENCENT-HUNYUAN | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 维持用户暂停，不访问；仅明确恢复后定点重开 |
| SRC-ZAI | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：受阻 6 / 检查 1；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-BYTEDANCE-SEED | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-BAIDU-ERNIE | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：受阻 5 / 检查 2；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-XIAOMI-MIMO | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：不适用 7；逐日沿各报告 §2 与 §5 | 不适用 | 只限注册的 MiMo 公开发布线 |
| SRC-MINIMAX | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-ARXIV | [W21 日级实际切片](../_sources/DAILY_REUSE.md#2024-w21)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-MISTRAL | 05-22 完整提交树；05-23 托管 `tool_call_id` 要求独立筛除，见 §4 | 已检查 | 托管 API 不替代权重/分词身份或工具授权 |
| SRC-AI2 | Research offsets 81/90/99/108 跨界，Papers 的年页和实际主题过滤范围 | 已检查 | 收录年不是首公开时钟 |
| SRC-BLACK-FOREST-LABS | 08-01 官方公开启动和首模型在后 | 不适用 | 仅该公开发布线 |
| SRC-PHYSICAL-INTELLIGENCE | Research 最旧官稿 10-31 π₀ | 受阻 | 缺本窗可定日同期原件，不据晚稿推不存在 |
| SRC-WORLD-LABS | Research 最早可见 12-02 原型；前期个人外链不算机构技术 | 受阻 | 同期官方可枚举历史段 |
| SRC-SSI | 官网及 Updates 所见 09-04 融资等有限记录 | 受阻 | 缺本窗可定日的范围内技术资料；不扩风险主题 |
| SRC-REFLECTION-AI | Blog 实际卡片迄 2025-08，Newsroom 更晚 | 受阻 | 缺同期机构原始技术档 |
| SRC-AMI-LABS | 官方明确 2026-03-10 公开启动 | 不适用 | 限该机构发布线 |
| SRC-THINKING-MACHINES | Connectionism、News 最早实得 2025-09/10 | 受阻 | 缺可定日早档或自证起点 |
| SRC-PRIME-INTELLECT | 机构 Blog 04-23 至 11-29 等五项，2025-01-06 为翻年夹界 | 已检查 | 限可见目录及具体稿日期，不把路线或商业接入当技术事件 |
| SRC-SAKANA-AI | 官方 Blog 2023-07 至 2025-01 夹住 2024，英日归并 | 已检查 | 限机构账主题和具名差额 |
| SRC-RECURSIVE | 官方公开研究线在 2026 | 不适用 | 不以此前人员工作补档 |
| SRC-MIND-LAB | Updates 止于自报 2025-12-01 公开介绍 | 不适用 | 不套母机构作品 |
| SRC-SAND-AI | Research 三条 2025-04-21；两项目 Release 可见历史边界 | 受阻 | 缺可定日同期技术制品 |
| SRC-EVERMIND | Blogs 最旧可证卡片 2025-11-18 | 受阻 | 缺 2024 机构署名原件 |
| SRC-METR | Research 可见 2023-07-31 至 2025-01-31，消费普通评价切片 | 已检查 | 不打开或采用危险任务/实现 |
| SRC-PYTORCH | A p1 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-MEGATRON-LM | A p1 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-DEEPSPEED | A p1–p2 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-VERL | A p1 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-VLLM | A p1–p2 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-SGLANG | A p1 末页，本窗正式对象 0，年度 PyPI 本窗无件 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-TRITON-LANGUAGE | A p1 末页，无 2024 正式 Release；PyPI 本窗无 | 受阻 | 裸 tag 独立待证；只收同期官发时钟，不以目标 commit 替代 |
| SRC-FLASHINFER | B 4 页（100/100/100/91），最终无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-NCCL | B 第 1 页 20 条至底仅及 2025；正常窗口同一官方 API 的 8 个具名旧 Release 均 404，说明档与 PyPI 另账 | 受阻 | 正式对象当前不可得，已非限流，不据此否定发布；需具名同版的同期官方公开时钟 |
| SRC-HF-TRANSFORMERS | B 3 页（100/100/89），最终无 next；Transformers [v4.41.1](https://github.com/huggingface/transformers/releases/tag/v4.41.1) `2024-05-22T20:36:44Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-KSERVE | B 1 页（64 条），无 next；KServe [v0.13.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.13.0-rc1) (RC) `2024-05-21T09:58:39Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-RAY | B 2 页（100/39），最终无 next；Ray [ray-2.23.0](https://github.com/ray-project/ray/releases/tag/ray-2.23.0) `2024-05-22T23:37:00Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-MCP | B 规范 1 页、Python 1 页、TS 3 页，均至末页；最早 TS SDK 10-23 晚于本窗 | 不适用 | 历史通用工具 API 不是 MCP |

## 3. 候选与判断

下表已按独立复核纠正并通过落盘回读；不把 Daily 或同家族的小修计入周级候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [KServe 0.13.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.13.0-rc1) | 2024-05-21 | 组件更新策略给 Raw Deployment 的实际 spec，serverless 拒绝；2+2+2=6 | 深入完成 | 仅报告 · RC 的字段与部署模式边界，不改 rollout 机制 |
| [Mistral 7B Instruct v0.3](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3/tree/062d6296eacfb6b23f603635cbb5cfb0b05e85fb) | 2024-05-22 | V3 tokenizer 与扩大词表后的权重同版分发；2+2+2=6 | 标准完成 | 已有覆盖 · `MODEL-TOKENIZER` · [Ch11](../../../../books/part-02-model/11-tokenizer.md#L162) |
| [Transformers v4.41.1](https://github.com/huggingface/transformers/releases/tag/v4.41.1) | 2024-05-23 | PaliGemma 的 prefix/suffix 各自约束标签与 attention 可见性；3+2+2=7 | 深入完成 | 已有覆盖 · `TRAIN-SFT` · [Ch29](../../../../books/part-04-training-system/29-sft.md#L90) |
| [Ray 2.23.0](https://github.com/ray-project/ray/releases/tag/ray-2.23.0) | 2024-05-23 | 分组 callable 生命周期与 schema 探测触发执行分开；2+2+2=6 | 标准完成 | 仅报告 · 确版分组 UDF 接口 |

## 4. 证据与知识整合

### [KServe 0.13.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.13.0-rc1)

GitHub UTC 05-21 09:58:39，首包 09:59:04.295011。[#3603](https://github.com/kserve/kserve/pull/3603.diff) 的字段、验证、controller 和 Recreate 测试相互闭合：显式策略先写入 `Deployment.Spec.Strategy`，再由缺省逻辑填未指定的值；serverless 拒绝该部署策略字段。只报告这条 RC 配置路径，不用 Ch61 的 rollout/撤流原则替代控制器确版证据，也不把字段可设当已验证无中断。另核 [#3705](https://github.com/kserve/kserve/pull/3705.diff) 的 Knative 路径：若 ISVC 设置 `timeoutSeconds`，同值传给 RevisionSpec 的 `TimeoutSeconds` 和 `ResponseStartTimeoutSeconds`；未设置时两处传 nil，由 Knative 处理默认值。只是配置传递，不是响应开始实测、端到端 SLA 或 RawDeployment 的等价行为；不另计家族。RC0 的异步 predict 与 models endpoint 不混作 rollout。

### [Mistral 7B Instruct v0.3](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3/tree/062d6296eacfb6b23f603635cbb5cfb0b05e85fb)

05-22T10:16:08Z 的固定上传树已有 weights、params、tokenizer.model.v3，而非空壳。[官卡](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3)列 32,768 与本地工具调用，不能推出任意 tokenizer 可互换、effect 授权或同日托管能力。Ch11 已有 token id 与 embedding 行的共同版本身份。[官方发布档 05-23 的托管 API 记录](https://docs.mistral.ai/resources/release-notes)另要求 `tool` 角色消息带上对应调用的 `tool_call_id`，只改变已有结果关联字段的必填性。定点筛除：不改变本地模型制品，不证新工具运行时、调用执行或授权；不另入表、不入 Books。

### [Transformers v4.41.1](https://github.com/huggingface/transformers/releases/tag/v4.41.1)

Release UTC 05-22 20:36:44、包 20:36:40.891664，均北京 05-23。[#30967](https://github.com/huggingface/transformers/pull/30967.diff) 的 processor 生成段 id 并令 prefix label 为 -100；[确版模型 L327–339](https://github.com/huggingface/transformers/blob/v4.41.1/src/transformers/models/paligemma/modeling_paligemma.py#L327-L339) 先用原 causal mask 和 attention mask 计算 padding 中间量，再按段 id 放开 prefix key，最后用先前算出的 padding 判定回填。这里只确认训练段可见性与监督位置分属两层，不据此断言 padding 完整性，也未实测训练或质量回归。Ch29 L90–139 已分开 loss 位置和输入可见性；普通 tokenizer 类名修补不另列。

### [Ray 2.23.0](https://github.com/ray-project/ray/releases/tag/ray-2.23.0)

Release UTC 05-22 23:37:00、包 22:51:23.992127。[#45310](https://github.com/ray-project/ray/pull/45310.diff) 把 callable class 用于底层 actor 并区分构造/逐次函数参数；GPU 支持是同版 #45305。[#45314](https://github.com/ray-project/ray/pull/45314.diff) 把 `groupby` 的 schema 探测改为 `fetch_if_missing=False`：缺 schema 不为探测触发执行，[确版 `SortKey.validate_schema`](https://github.com/ray-project/ray/blob/ray-2.23.0/python/ray/data/_internal/planner/exchange/sort_task_spec.py#L71-L83) 收到 `None` 即返回，因此跳过当下的列名校验；已知非空列名仍按原规则校验。不能据此称后续必然校验、列有效或组数据可装载；不推吞吐，Serve 的日志级别排除。

### 跨日复用

七份 Daily 的原材料、Books 与独立复核继续有效；本周所列版本不逆改日级日期或候选。

## 5. 缺口与下一步

**本轮已处理：** 工程 A 七源 W21 正式对象为零；四项候选的日期、确版证据和 Books 处置已独立终验，无待写入项。其余只留外部保留，不重复查询已经处理的入口。

**终态保留项：** 不用于正面证据、Books 或无遗漏断言。逐日缺件按上述七份 Daily §5 的原机构、日期和必要材料定点重开，不以当代站点零结果补足。[NCCL 八个具名旧对象](../_sources/RELEASES_B.md#nccl-旧档与受阻)在原 API 恢复且仍有额度时均返回 404；不是当前限流，也不否定旧 tag、分发或版本发布。只在得到具名同版正式对象的公开时钟或同期 NVIDIA 可定日一手公告后重开，不重跑清单。Triton 裸 tag 同样只接受具名同期官方公开时钟。混元及明确暂停身份只在用户解禁后定点重开。

## 6. 复核

复核者：Erdos（非作者）

结论：通过

实际重核 05-20 至 05-26 七份 Daily 的路径、标题、前一日北京时间窗口、完成状态及日级独立 §6；核共享 A 七源九页中本窗正式对象为零，B 的三个正式对象与包时钟分别核对，外部保留未计入成功覆盖。只消费现有机构切片、实际按需登记和必要原件，不重抓 Daily、不打开暂停入口。

四个入选家族全部核读。回读已落实：KServe Raw/Knative 边界拆开且仅报告；Mistral 同版工件与 05-23 托管接口不合并；PaliGemma 不再为 padding 完整性背书；Ray 缺 schema 不触发 execution 且跳过当下列校验。代表性抽检包括 Mistral 托管必填字段、KServe 单独的 models endpoint 与起始超时、Transformers 普通 tokenizer 兼容修补，以及晚于本窗的 MCP SDK；不把其余变更列表逐条视为候选。Mistral 原细分链接已不可访问，改以可回查的官方发布总档支撑同一项判断。Ch11、Ch29 的现有论点足以承载采用范围，核无本周书稿写入或 POST 待办。V3 结构校验通过，不代替上述语义复核。
