# Weekly Research — 2024-W46

**规范：** V3
**窗口：** 2024-11-10 ～ 2024-11-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T06:02:49Z

## 1. 结论

Ray 编译图 collective 与 vLLM 并行采样/LoRA 纠错已通过独立准入；SGLang 两个分发 post 作为 W45 同族修订，明确区分语法对象与调度失败。本窗 MCP TS 0.4.0/0.5.0 已逐版对照，只有 0.5.0 的能力检查作为新修订，不把取消代码当端到端交付。Books 只作现有覆盖或版本实例，不改书稿。

## 2. 来源覆盖

逐份核验 [11-11](../../11/11/README.md)、[11-12](../../11/12/README.md)、[11-13](../../11/13/README.md)、[11-14](../../11/14/README.md)、[11-15](../../11/15/README.md)、[11-16](../../11/16/README.md)、[11-17](../../11/17/README.md) 的日期、前一北京时间自然日、完成与 §6 通过。复用 [Daily 源记录](../_sources/DAILY_REUSE.md#2024-w46)及 [实触发索引](../_sources/DAILY_TRIGGERS.md)；[本周证据](_sources/EVIDENCE.md)区分发布、分发和去重，不重跑日源。

A 组统一复用[恢复后的九个实际分页及 85 个正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)；本窗 2 个。与 [PyPI 分发](../_sources/PYPI.md#2024-w46)分别记时钟，不外推裸 tag、普通提交或未存档事件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 7 个日级目录及具名判断（[11-10](../../11/11/README.md#2-来源覆盖) 至 [11-16](../../11/17/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-ANTHROPIC | 复用 7 份来源记录（4 日已检查）；实际停点见 [11-10](../../11/11/README.md#2-来源覆盖)、[11-16](../../11/17/README.md#2-来源覆盖) | 受阻 | 11-10、11-11、11-16：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-GOOGLE-AI | 复用 7 份来源记录（3 日已检查）；实际停点见 [11-10](../../11/11/README.md#2-来源覆盖)、[11-16](../../11/17/README.md#2-来源覆盖) | 受阻 | 11-10、11-13、11-15、11-16：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-META-AI | 复用 7 份来源记录（5 日已检查）；实际停点见 [11-11](../../11/12/README.md#2-来源覆盖)、[11-13](../../11/14/README.md#2-来源覆盖) | 受阻 | 11-11、11-13：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-QWEN | 复用 7 个日级目录及具名判断（[11-10](../../11/11/README.md#2-来源覆盖) 至 [11-16](../../11/17/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-DEEPSEEK | 复用 7 份来源记录（6 日已检查）；实际停点见 [11-11](../../11/12/README.md#2-来源覆盖) | 受阻 | 11-11：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-MOONSHOT | 复用 7 份来源记录（6 日已检查）；实际停点见 [11-11](../../11/12/README.md#2-来源覆盖) | 受阻 | 11-11：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-TENCENT-HUNYUAN | 原 Daily 按暂停或授权范围外处置，本周未访问 | 受阻 | 仅用户明确恢复授权后重开 |
| SRC-ZAI | 复用 7 份来源记录（3 日已检查）；实际停点见 [11-10](../../11/11/README.md#2-来源覆盖)、[11-16](../../11/17/README.md#2-来源覆盖) | 受阻 | 11-10、11-11、11-13、11-16：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-BYTEDANCE-SEED | 复用 7 个日级目录及具名判断（[11-10](../../11/11/README.md#2-来源覆盖) 至 [11-16](../../11/17/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-BAIDU-ERNIE | 复用 7 份来源记录（5 日已检查）；实际停点见 [11-10](../../11/11/README.md#2-来源覆盖)、[11-16](../../11/17/README.md#2-来源覆盖) | 受阻 | 11-10、11-16：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-XIAOMI-MIMO | 复用原 Daily 的来源适用性边界（[11-10](../../11/11/README.md#2-来源覆盖) 至 [11-16](../../11/17/README.md#2-来源覆盖)） | 不适用 | 仅限所注册公开研究线，不否定其他研究 |
| SRC-MINIMAX | 复用 7 份来源记录（3 日已检查）；实际停点见 [11-10](../../11/11/README.md#2-来源覆盖)、[11-16](../../11/17/README.md#2-来源覆盖) | 受阻 | 11-10、11-11、11-13、11-16：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-ARXIV | 复用 7 份来源记录（6 日已检查）；实际停点见 [11-15](../../11/16/README.md#2-来源覆盖) | 受阻 | 11-15：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-MISTRAL | 复用机构账公开 News 及已夹界 release notes | 已检查 | 限官方可见技术／API 档，标签与工件分别定日 |
| SRC-AI2 | 复用 2024 Papers 主题切片与 Research 81→108；只核当窗有据入口 | 已检查 | 收录年份不等首次公开，查询限定主题 |
| SRC-BLACK-FOREST-LABS | 机构账：Research 底在 2025，官方 sitemap 恢复四篇 2024 官稿 | 受阻 | 现有四篇可定点复用，仍缺同期逐日完整档 |
| SRC-PHYSICAL-INTELLIGENCE | 官网 Research 到底 10-31 π₀，右邻 2025-01-16 FAST | 已检查 | 限此公开技术目录，不证项目所有公开渠道 |
| SRC-WORLD-LABS | 研究档最早官方技术 12-02，News 自 09-20 见外链 | 受阻 | 无本窗官方研究切片或明确起点 |
| SRC-SSI | 机构账可见融资/人事，未见对应的原始技术档 | 受阻 | 缺本窗官方技术条目或公开起点 |
| SRC-REFLECTION-AI | 机构账仅见可定日后期卡片，2024 成立旁证非技术公开 | 受阻 | 缺本窗同期一手技术档 |
| SRC-AMI-LABS | Updates 2026-03-10 Official launch | 不适用 | 限注册研究公开线 |
| SRC-THINKING-MACHINES | 共享 Blog/News 最早所见为 2025 | 受阻 | 缺可定日官方起点或本窗原档 |
| SRC-PRIME-INTELLECT | 机构账 Blog 04-23→年末→2025-01-06 的可见技术段 | 已检查 | 只覆实见档，不从当前目录排除未保留条目 |
| SRC-SAKANA-AI | 复用机构账 Blog 的 2024 条目及隔年夹界；合并同日英日文 | 已检查 | 限公开技术切片，不取范围外风险主体 |
| SRC-RECURSIVE | 官方研究公开线始于 2026 | 不适用 | 限注册公开研究线 |
| SRC-MIND-LAB | Updates 到最早 2025-12-01 Introducing Mind Lab | 不适用 | 不以母机构早期作品代替 |
| SRC-SAND-AI | Research 只见 2025-04-21 后原件 | 受阻 | 缺本窗原档或官方起点 |
| SRC-EVERMIND | Blog 所见最早定点 2025-11-18 | 受阻 | 缺本窗自有研究档或官方公开起点 |
| SRC-METR | 复用机构账的普通评估目录和日期；风险邻项只作边界 | 已检查 | 只记录测试规范或良性评估；不取攻防内容 |
| SRC-PYTORCH | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-MEGATRON-LM | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-DEEPSPEED | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-VERL | 正式对象 11-01 v0.1rc 与 12-12 v0.1 夹窗；分发账本窗无 verl | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-VLLM | v0.6.4 正式 `2024-11-15T07:32:45Z`／首包 `07:49:05.081144Z`，均北京 11-15；post1 正式 `17:50:06Z`／首包 `18:43:28.287308Z`，均北京 11-16 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-SGLANG | 正式对象本窗无；PyPI 0.3.5.post1（11-14）和 post2（11-15），与 0.3.5 三件官方 wheel 核 SHA 后静态对照 | 已检查 | post1 后端接口与 post2 诊断分开，不授通用 fail-closed |
| SRC-TRITON-LANGUAGE | 正式 Release 页到 2025，无 2024 对象；本窗分发账无 Triton | 受阻 | 旧裸 tag 的同期公开时钟仍缺，不以提交日期或 PyPI 代替 |
| SRC-FLASHINFER | [Release B 2024-11](../_sources/RELEASES_B.md#2024-11)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-NCCL | [B 旧档停点](../_sources/RELEASES_B.md#nccl-旧档与受阻)；已见文档与二进制时钟分别记 | 受阻 | 原 API 恢复后具名旧正式对象返回 404；缺同期可定日发行原件，不否定历史 tag 或分发 |
| SRC-HF-TRANSFORMERS | [Release B 2024-11](../_sources/RELEASES_B.md#2024-11)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-KSERVE | [Release B 2024-11](../_sources/RELEASES_B.md#2024-11)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-RAY | [Release B 2024-11](../_sources/RELEASES_B.md#2024-11)（已达相应项目列表底）： Ray [ray-2.39.0](https://github.com/ray-project/ray/releases/tag/ray-2.39.0) | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-MCP | B 11-11 TS SDK 0.4.0、11-15 0.5.0；对读固定 tags 的 schema、能力判断及取消分支 | 已检查 | 0.4.0 生成结果类型收窄；0.5.0 本地校验不等协议升级、业务授权或端到端取消 |
| 表外：[ACL Anthology](https://aclanthology.org/2024.emnlp-main.0/) | 复用 [11-10](../../11/11/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| SRC-OPENREVIEW | 复用 [11-11](../../11/12/README.md#2-来源覆盖)、[11-12](../../11/13/README.md#2-来源覆盖)、[11-14](../../11/15/README.md#2-来源覆盖)、[11-15](../../11/16/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[Zyphra](https://www.zyphra.com/our-work/building-zyda-2) | 复用 [11-12](../../11/13/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[ContextEval 作者工件](https://huggingface.co/datasets/allenai/ContextEval/blob/0f7e5a9ff48af137a17f51c4029f485bdd03c422/README.md) | 复用 [11-12](../../11/13/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[ACL Anthology](https://aclanthology.org/events/emnlp-2024/) | 复用 [11-14](../../11/15/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[TREC 2024 RAG](https://pages.nist.gov/trec-browser/trec33/proceedings/) | 复用 [11-15](../../11/16/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[Apple ML Research 代码](https://github.com/apple/ml-cross-entropy) | 复用 [11-15](../../11/16/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |

## 3. 候选与判断

Ray、vLLM 已独立准入；SGLang 三件 wheel 和受影响的两版后端已独立核读，新增调度反例待定点确认；MCP TS 0.5.0 的修订由作者实读，交非作者校准后整周签署。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Ray 2.39.0：CompiledGraph NCCL AllReduce](https://github.com/ray-project/ray/releases/tag/ray-2.39.0) | 2024-11-14 | 在编译图中用显式 collective 节点绑定参与 actor、通信组和输出；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-TENSOR-PARALLEL` [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#forward-与-backward-的-collective) 的算子消费边界，以及 Ch36 的 collective 公共语义 |
| [SGLang 0.3.5.post1/post2](https://pypi.org/project/sglang/0.3.5.post1/#files) | 2024-11-14 | 重要修订：把已有约束机制接入可选后端与编译 future；11-15 post2 区分缺依赖和无可用 grammar 的调度结果；[W45 同家族](../2024-W45/README.md#3-候选与判断)，不重复评分 | 深入完成 | 仅报告：历史失败语义，Ch51 已区分参数交付与实际 grammar 消费；不抽象为默认降级策略 |
| [vLLM v0.6.4：并行采样组织与 post1 分片纠错](https://github.com/vllm-project/vllm/releases/tag/v0.6.4) | 2024-11-15 | 并行采样以子序列组提交并按父请求归并输出；post1 对 fully sharded merged/QKV 的现有 LoRA 分量单独切片；2 + 2 + 2 = 6 | 深入完成 | 仅报告：该代 engine 的多样本边界和版本局部 LoRA 反例，不追加部署保证 |
| [MCP TypeScript SDK 0.5.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.5.0) | 2024-11-15 | 重要修订：既有协商 revision 下在请求、通知与注册处分开校验能力，取消发送/接收不同名；[W45 同族](../2024-W45/README.md#3-候选与判断)，不重复评分 | 深入完成 | 仅报告：SDK 的窄边界与确版不一致，不能证明权限或业务执行 |

## 4. 证据与知识整合

### [Ray 2.39.0：CompiledGraph NCCL AllReduce](https://github.com/ray-project/ray/releases/tag/ray-2.39.0)

[#47621](https://github.com/ray-project/ray/pull/47621.diff)要求唯一输入与 actor，解析或初始化 NCCL 组，`CollectiveOutputNode` 在 compiled task 的 `_compute` 调用 collective execute，再由该组 `allreduce`。这是图依赖、组成员、输出此三者的 binding，不是任意动态成员或故障安全入口；需要 shape/dtype、groups/order、GPU 资源与实际执行验证。Ch37 说明算子如何消费 collective，要求核对类型、shape、process group 及关键路径；[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)承载组和通信顺序的公共约束，Ray 只留作集成实例。

### [vLLM v0.6.4：并行采样组织与 post1 分片纠错](https://github.com/vllm-project/vllm/releases/tag/v0.6.4)

[#9302](https://github.com/vllm-project/vllm/pull/9302.diff)的 ParallelSampleSequenceGroup 管理子组、完成记录和输出重组：流式尚未全部结束也可交付父组增量，非流式须等所有子组。它是输出组织，不改变目标分布或认证多样本吞吐。北京 11-16 的 [post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.4.post1)在 [#10352](https://github.com/vllm-project/vllm/pull/10352.diff)将 fully sharded merged/QKV 的现有 LoRA 分量分别按 rank slice，None 保留；不推其它 LoRA 或 TP 路径。回归应核每个实际分量的 shape/归属和父请求的可见输出；未运行历史实现。

### [SGLang 0.3.5.post1/post2](https://pypi.org/project/sglang/0.3.5.post1/#files)

[W45 0.3.5](../2024-W45/README.md#4-证据与知识整合)已有 XGrammar matcher 与重分词状态处理。11-14 post1 的独立差额是 `BaseGrammarBackend` 接线与 scheduler 先查 cache，未命中以 future 编译并进入 grammar queue；XGrammar backend 有 JSON 语法编译及 matcher，不宣首次支持 grammar。11-15 post2 中，缺模块时构造保留错误状态，到实际 `init_value_impl` 重抛；JSON compile 的 RuntimeError 和未支持的 regex 则告警并返回 `None`。确版 scheduler L1150–1169 将成功返回的 future（包括 `None`）移入常规 waiting queue，`sampling_batch_info.py` L145–148 只给非空 grammar 填 mask：该分支可以继续生成，不等拒绝请求，也无自动换 backend 的证据。缺模块异常不是 `None`，调度处只捕 timeout，不推全服务异常如何呈现。仅静态读回，[工件与位置](_sources/EVIDENCE.md#sglang-两枚-post-的确版路由)保留可核链路；不做运行复现。

### [MCP TypeScript SDK 0.5.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.5.0)

11-11 的 [0.4.0 #41](https://github.com/modelcontextprotocol/typescript-sdk/pull/41.diff)只把 legacy `CompatibilityCallToolResultSchema` 从 server result 联合类型去掉，兼容 schema 仍在，不能宣旧 client 一律不可消费。11-15 的 [#51](https://github.com/modelcontextprotocol/typescript-sdk/pull/51.diff)在已有 revision 协商下按方法检查能力：请求检查有 `enforceStrictCapabilities` 条件，通知和后台注册走各自断言，类型检查不等于远端授权。0.5.0 的 [发送路径](https://github.com/modelcontextprotocol/typescript-sdk/blob/0.5.0/src/shared/protocol.ts#L401-L415)和[接收 schema](https://github.com/modelcontextprotocol/typescript-sdk/blob/0.5.0/src/types.ts#L154-L179)的取消通知名不同，不能只凭接收端 `AbortController` 与晚回包抑制宣完整互操作，也不等已经执行的业务动作可撤销。两版仍列 2024-11-05/2024-10-07，Ch83 已有版本、capability 与业务授权分责；只留历史 SDK 边界。

### 跨日复用

[11-14 Daily](../../11/14/README.md#4-证据与知识整合)检验请求到达、调度与抢占下的服务效率；本周 vLLM 改的是 `n` 个序列的提交/回收单位，不能把请求组织方式和日稿的真实负载收益拼成一条性能结论。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，详见 §6。

**本窗终态保留项：** 各日报具名早稿、访问挑战与机构日期档按 §2 所链原日期和同期原件定点重开；旧 NCCL 与 Triton 只接明确绑定版本和时钟的同期官方原件；混元仅按原授权。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 11-11～11-17 七份日报、四个实际 OpenReview 触发、A/B/PyPI 分开。实读 Ray #47621 对 actor 成员、绑定及 collective 的约束；vLLM #9302 父/子组交付及 #10352 部分 LoRA 确版范围；独立对照 SGLang 三枚官方轮件及 post2 调度/grammar 分支，成功 future 返回 None 可进入等待队列但缺模块重抛，不推全服务行为。MCP 0.5.0 确版独立查请求严格开关、通知/注册断言及发送 `cancelled` 与接收 `notifications/cancelled` 不同名；抽检 0.4.0 SDK 类型联合与 W45 已验原分发，无新协议。未改 Books，V3 通过；未运行历史服务。
