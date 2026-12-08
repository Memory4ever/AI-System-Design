# Weekly Research — 2024-W39

**规范：** V3
**窗口：** 2024-09-22 ～ 2024-09-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:57:40+08:00

## 1. 结论

复用七份已验 Daily。五项周级候选分别核组 rank、采集与派生标注、量化装载、显式优先级和 prefill 双预算。A 唯一正式对象 vLLM v0.6.2 已按原日期审阅；SGLang 是独立包事件。Books 判断无需写入，独立复核通过。

## 2. 来源覆盖

汇编日 2024-09-29。逐份核对报告标题、实际前一日窗口、完成状态与非作者 §6：[09-23](../../09/23/README.md)、[09-24](../../09/24/README.md)、[09-25](../../09/25/README.md)、[09-26](../../09/26/README.md)、[09-27](../../09/27/README.md)、[09-28](../../09/28/README.md)、[09-29](../../09/29/README.md)。只复用实际 §2/§4/§5/§6，不重扫 Daily。周级查阅[机构档](../_sources/INSTITUTIONS.md)、[工程 A 恢复清单（七源 9 页）](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B 官方实查](../_sources/RELEASES_B.md)、[PyPI 窗](../_sources/PYPI.md#2024-w39)和[触发索引](../_sources/DAILY_TRIGGERS.md)。仅复用实际周切片，未重发 A 查询；不访问暂停源、不用 Catchup。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-ANTHROPIC | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-GOOGLE-AI | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-META-AI | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-QWEN | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-DEEPSEEK | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-MOONSHOT | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：受阻 4 / 检查 3；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-TENCENT-HUNYUAN | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 维持用户暂停，不访问；仅明确恢复后定点重开 |
| SRC-ZAI | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-BYTEDANCE-SEED | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-BAIDU-ERNIE | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-XIAOMI-MIMO | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：不适用 7；逐日沿各报告 §2 与 §5 | 不适用 | 只限注册的 MiMo 公开发布线 |
| SRC-MINIMAX | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：受阻 7；逐日沿各报告 §2 与 §5 | 受阻 | 只补对应日期的同期版档、原榜或具名一手原件，非已证零命中 |
| SRC-ARXIV | [W39 日级实际切片](../_sources/DAILY_REUSE.md#2024-w39)：检查 7；逐日沿各报告 §2 与 §5 | 已检查 | 限日级原始主题及已登记停点 |
| SRC-MISTRAL | 官 News 旧段与 release notes；限机构账已实读目录 | 已检查 | 不将仓创建或晚出官卡改作首公开 |
| SRC-AI2 | 09-25 Molmo 原始官发，区分数据采集、制品及后出论文 | 已检查 | 只取同期可复核宣告和非操作性数据生产 |
| SRC-BLACK-FOREST-LABS | Blog/sitemap 取得的四条 2024 官稿，Research 最早可见 2025-05-29 | 已检查 | 非全部历史；日期冲突只在受影响候选打开 |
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
| SRC-VLLM | A p1–p2 末页，本窗仅 v0.6.2（09-26），确版已入选 §3；另有同日 PyPI | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-SGLANG | A p1 末页，本窗正式对象 0；另有 PyPI 0.3.2，见 §4 | 已检查 | 限正式对象与已核分发；确版审阅以 §4 为准 |
| SRC-TRITON-LANGUAGE | A p1 末页，无 2024 正式 Release；PyPI 本窗无 | 受阻 | 裸 tag 独立待证；只收同期官发时钟，不以目标 commit 替代 |
| SRC-FLASHINFER | B 4 页（100/100/100/91），最终无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-NCCL | B 第 1 页 20 条至底仅及 2025；旧 NVIDIA 说明档与实际 PyPI 时钟另账 | 受阻 | 恢复后八个具名 Release 对象均 404，需同期 NVIDIA 一手可定日公告或原对象 |
| SRC-HF-TRANSFORMERS | B 3 页（100/100/89），最终无 next；Transformers [v4.45.0](https://github.com/huggingface/transformers/releases/tag/v4.45.0) `2024-09-25T18:11:59Z`；Transformers [v4.45.1](https://github.com/huggingface/transformers/releases/tag/v4.45.1) `2024-09-26T18:07:17Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-KSERVE | B 1 页（64 条），无 next；本窗无已索引正式对象，沿列表停点 | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-RAY | B 2 页（100/39），最终无 next；Ray [ray-2.36.1](https://github.com/ray-project/ray/releases/tag/ray-2.36.1) `2024-09-23T18:47:25Z`；Ray [ray-2.37.0](https://github.com/ray-project/ray/releases/tag/ray-2.37.0) `2024-09-24T23:37:52Z` | 已检查 | 限所列正式对象；PyPI、旧实现与正式公布另分时钟 |
| SRC-MCP | B 规范 1 页、Python 1 页、TS 3 页，均至末页；最早 TS SDK 10-23 晚于本窗 | 不适用 | 历史通用工具 API 不是 MCP |
| SRC-OPENREVIEW | 两个 Daily 明确登记未触发 | 未触发 | 不打开暂停条目，不扫全入口 |

## 3. 候选与判断

以下五个家族已独立核证；不把 Daily 和同族次要补丁重复计入。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Ray 2.37.0](https://github.com/ray-project/ray/releases/tag/ray-2.37.0) | 2024-09-25 | 预编译图采用自定义 NCCL 组时，actor 到 rank 的映射不能假设图内次序；3+2+2=7 | 深入完成 | 仅报告 · 具体实现校验，不重写 collective |
| [Ai2 Molmo/PixMo 官发](https://allenai.org/blog/molmo) | 2024-09-25 | 口述采集与后续转写/改写分开，点标注保无对象样例；2+2+2=6 | 标准完成 | 已有覆盖 · `TRAIN-DATA` · [Ch27 数据采集](../../../../books/part-04-training-system/27-data.md#L149) |
| [SGLang 0.3.2 分发包](https://pypi.org/project/sglang/0.3.2/#files) | 2024-09-25 | Prefill 分别扣本轮 token 与预测留给生成的 token，保两类限制；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-SCHEDULING` · [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#L160) |
| [Transformers v4.45.0](https://github.com/huggingface/transformers/releases/tag/v4.45.0) | 2024-09-26 | TorchAO quantizer 走 loader 注册和重新量化，有独立的保存/加载适用边界；2+2+2=6 | 标准完成 | 仅报告 · 接入兼容，不宣新的量化数学 |
| [vLLM v0.6.2](https://github.com/vllm-project/vllm/releases/tag/v0.6.2) | 2024-09-26 | 显式 opt-in 优先级策略把排队次序与是否抢占的决定绑定；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-SCHEDULING` · [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#L94) |

## 4. 证据与知识整合

### [Ray 2.37.0](https://github.com/ray-project/ray/releases/tag/ray-2.37.0)

Release 09-24T23:37:52Z、首包 23:30:46.831160，均北京 09-25。正式说明 L188/L196 将自定义组的接入和 rank 顺序纠正拆开。[#47594](https://github.com/ray-project/ray/pull/47594.diff) 依 custom group 查 actor 的既有 rank 并按 actor 输入顺序产映射，不用调用次序覆盖通信组成员号；默认路径仍是其预订的 rank 序。#47141 是扩展点，不证明 arbitrary graph、group 或 all-reduce。只取防御性的配置校验边界，不复现；Ch36 通信组与执行语义不由某次版本变成新 collective。2.36.1 不搭入此差额。

### [Ai2 Molmo/PixMo 官发](https://allenai.org/blog/molmo)

当期官文 PixMo-Cap 和 PixMo-Points 段分别给 60–90 秒口述、转写及模型润色，以及带缺席和多点的监督。录音可核原始输入来源，不等目录全部只有人写、不证明转写准确或 caption 真值；不将图点直接当操作许可。采集、转写纠正、润色、人工抽核都有成本。回读 Ch27 实际相邻内容：既有观察/派生说明分层，已经要求绑定采集人、AI 提示与人工修订，并分别验位置、解释内容和下游效用。把口述设为第一证据是这一合同的确版实例，官文未提供等费的录入方式对照或逐条转写保真，撤回追加段建议。晚出技报、模型/数据仓可见事件不回灌 09-25。

### [SGLang 0.3.2 分发包](https://pypi.org/project/sglang/0.3.2/#files)

对照 0.3.1 与 0.3.2 的 PyPI wheels（SHA-256 分别以 `d67acff16667`、`c1960d2887e6` 起，均匹配）。`srt/managers/policy_scheduler.py` 的 `PrefillAdder` 在确版把 `cur_rem_tokens` 与 `rem_total_tokens` 分开：新请求输入占两账，预测新输出仅扣后账，已有 running batch 的未来 token 估计同样只扣后账；`no_remaining_tokens` 同时守两边。关闭通常 EOS 假设的请求另有容量检查，不用新计数推硬预留、无抢占或端到端性能。Ch56 已分已占 KV、今轮预算与预计占用，不为确版计数另写。包 UTC 09-25T06:17:36.273183Z；本窗没有同项目正式 Release 对象。

### [Transformers v4.45.0](https://github.com/huggingface/transformers/releases/tag/v4.45.0)

GitHub 09-25T18:11:59Z、包 18:10:28.929701Z 均北京 09-26。[#32306](https://github.com/huggingface/transformers/pull/32306.diff) 的 auto registry 将 torchao 配置接到 TorchAoHfQuantizer、加载处理委托 quantize_；当期文档保 tensor subclass 与 HF 序列化不兼容的限制。不能据 loader 认可断言所有离线制品可序列化/恢复，或 TorchAO 新发。Ch49 讨论 PTQ/QAT 和设备执行，版本支持矩阵留周稿，不重复写。

### [vLLM v0.6.2](https://github.com/vllm-project/vllm/releases/tag/v0.6.2)

GitHub 09-25T21:50:41Z、包 22:36:49.460921Z，北京 09-26。[#5958](https://github.com/vllm-project/vllm/pull/5958.diff) 新配置保 FCFS 默认，开启后 priority 再按到达时刻选序，并仅在观察到优先级倒挂时参与显式抢占。排队优先不是容量预留、无饥饿或 SLO；Ch56 的预算、抢占和回退约束保留。发布页 MQLLMEngine 的作者局部数据未用作该算法的因果或功能证据。

### 其余具名与复用

[HF 4.45.1](https://github.com/huggingface/transformers/releases/tag/v4.45.1) 的 09-27 小版本与 4.45.0 的 TorchAO 接入分开：[#33715](https://github.com/huggingface/transformers/pull/33715.diff)在 Mllama 输入图片数量或提示符不匹配时增加拒绝，未引入通用多图语义；[#33718](https://github.com/huggingface/transformers/pull/33718.diff)使生成能力检查递归走继承父类，不能当新生成机制；[#31938](https://github.com/huggingface/transformers/pull/31938.diff)的默认清理切换及具名 tokenizer 对旧行为的显式保留须分别比较，不另列独立技术家族或采“所有输出空格都变了”。七份 Daily 的 Qwen、DeepSeek、arXiv 等既有评判沿独立原件，不从晚出 Molmo 技报重开全部。

## 5. 缺口与下一步

**本窗终态保留项：** 逐日缺件依上述七份 Daily §5，按原机构、日期和必要材料定点恢复；不以当代站点零结果补足。NCCL 旧对象按 [B 对八个具名对象的 404 回执](../_sources/RELEASES_B.md#nccl-旧档与受阻)恢复；Triton 裸 tag 仅在取得具名同期官方公开时钟后重开，正式对象或包的零命中不作反证。混元/明确暂停身份需用户解禁。保留不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

核 09-23～09-29 七份 Daily 原归属及实际触发，A 单列 vLLM，B 的 Ray 与 Transformers 正式对象均按精确时钟。对读 Ray 原差分默认顺序与自定义组顺序、Molmo 口述与语言模型润色及 negative pointing、SGLang 确版 wheel SHA 和本轮/远期额度的消费者、HF TorchAO 加载与序列化反侧、vLLM 默认 FCFS 及开启优先级后仅在倒挂并分配不足时抢占。补复核 4.45.1 的三个具名消费者差额，保业务可见兼容、生成资格与数值机制的分工；晚出 Molmo 及 2.36.1 不为此周新机制背书。按现有覆盖或仅报告，不写 Books；未执行历史端到端服务。

