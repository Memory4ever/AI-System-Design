# Weekly Research — 2024-W41

**规范：** V3
**窗口：** 2024-10-06 ～ 2024-10-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T15:26:56+08:00

## 1. 结论

三个确版差额聚焦于状态和执行资格：DeepSpeed 允许受限的阶段性训练状态搬出与重载，Transformers 区分层对象不存在和真实 KV，SGLang 的 DP 控制器重新接通单机 TP 进程组但最短队列分支尚不可用。机构公告中的开训和完成不可合并。独立终验通过，未改书稿。

## 2. 来源覆盖

汇编日 2024-10-13。确认以下 Daily 各自前一日窗口及完成/§6：[10-07](../../10/07/README.md)、[10-08](../../10/08/README.md)、[10-09](../../10/09/README.md)、[10-10](../../10/10/README.md)、[10-11](../../10/11/README.md)、[10-12](../../10/12/README.md)、[10-13](../../10/13/README.md)。不重新发现已验材料。周级使用[机构原件目录](../_sources/INSTITUTIONS.md)、[A 正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[B 正式对象](../_sources/RELEASES_B.md#2024-10)及[PyPI](../_sources/PYPI.md#2024-w41)，实际触发见[索引](../_sources/DAILY_TRIGGERS.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：已查 1／受阻 6 | 受阻 | 仅按原日报历史限制恢复 |
| SRC-ANTHROPIC | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：受阻 7 | 受阻 | 仅按原日报历史限制恢复 |
| SRC-GOOGLE-AI | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：受阻 7 | 受阻 | 仅按原日报历史限制恢复 |
| SRC-META-AI | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：已查 1／受阻 6 | 受阻 | 仅按原日报历史限制恢复 |
| SRC-QWEN | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：已查 5／受阻 2 | 受阻 | 仅按原日报历史限制恢复 |
| SRC-DEEPSEEK | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：已查 5／受阻 2 | 受阻 | 仅按原日报历史限制恢复 |
| SRC-MOONSHOT | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：已查 7 | 已检查 | 保留实际日级覆盖 |
| SRC-TENCENT-HUNYUAN | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：受阻 7 | 受阻 | 用户暂停不访问 |
| SRC-ZAI | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：受阻 7 | 受阻 | 仅按原日报历史限制恢复 |
| SRC-BYTEDANCE-SEED | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：受阻 7 | 受阻 | 仅按原日报历史限制恢复 |
| SRC-BAIDU-ERNIE | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：受阻 7 | 受阻 | 仅按原日报历史限制恢复 |
| SRC-XIAOMI-MIMO | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：不适用 7 | 不适用 | 仅限定项目公开期 |
| SRC-MINIMAX | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：受阻 7 | 受阻 | 仅按原日报历史限制恢复 |
| SRC-ARXIV | [日级真实切片](../_sources/DAILY_REUSE.md#2024-w41)：已查 5／受阻 2 | 受阻 | 仅按原日报历史限制恢复 |
| SRC-MISTRAL | 10-09 Release Notes 与 10-16 官博分开查 | 已检查 | 不以后出的 Ministral 机制倒填本窗 |
| SRC-AI2 | Research offsets 81/90/99/108 跨年；Papers 2024 年页和限定主题 | 已检查 | 年页年份不能确定首公开 |
| SRC-BLACK-FOREST-LABS | 官 sitemap 四件 2024 原稿及 08-01 机构公开起点 | 已检查 | Research 末尾 2025，未以此断言 2024 零材料 |
| SRC-PHYSICAL-INTELLIGENCE | 官方研究最早可见 10-31 π₀、后续为次年 FAST | 受阻 | π₀ 在窗后；只接可定日的更早机构原件 |
| SRC-WORLD-LABS | 官 Research 最早可见 12-02 原型，下一卡次年 09-16 | 受阻 | 12-02 在窗后；只接本窗同期官方技术档 |
| SRC-SSI | Updates 09-04 融资与次年更新夹界 | 受阻 | 缺本窗具名技术原件及实际公开时钟 |
| SRC-REFLECTION-AI | Blog 实际公开卡止于 2025-08，Newsroom 更晚 | 受阻 | 缺同期官方技术归档 |
| SRC-AMI-LABS | 官方公开启动为 2026-03-10 | 不适用 | 限本项目 |
| SRC-THINKING-MACHINES | Connectionism 到 2025-09、News 到 2025-10 | 受阻 | 缺同期技术条目或明确的更晚官方起点 |
| SRC-PRIME-INTELLECT | 官 10-11 开训公告及注明的 11-29 完成事件 | 已检查 | 已验 10-12 Daily，不倒填完成规格或性能 |
| SRC-SAKANA-AI | 官网跨年英日目录，按同稿去重 | 已检查 | 不把晚于本窗的技术材料回填 |
| SRC-RECURSIVE | 官网走出 stealth、首批技术记录都是 2026 年 | 不适用 | 限该公开研究线 |
| SRC-MIND-LAB | 具名 Updates 2025-12-01 公开介绍 | 不适用 | 不套母机构研究 |
| SRC-SAND-AI | Research 末尾三条到 2025-04-21，两个具名仓 release 档 | 受阻 | 缺可定日的当期机构原件 |
| SRC-EVERMIND | 官方 Blogs 2025-11-18 最早实际可见 | 受阻 | 缺本窗自有研究制品 |
| SRC-METR | 官方 Research 2023-07-31～2025-01-31 夹界，读普通评价主题 | 已检查 | 不读风险任务操作或实现 |
| SRC-PYTORCH | A 两页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-MEGATRON-LM | A 一页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-DEEPSPEED | A 两页至末，本窗唯一 v0.15.2（10-10），同版包另计 | 已检查 | 见 §4 确版，而非整仓 |
| SRC-VERL | A 一页末，正式 v0.1rc 仍窗后；PyPI 当窗无件 | 已检查 | 不推主线无变化 |
| SRC-VLLM | A 两页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-SGLANG | A 一页末，无本周正式对象；0.3.3、0.3.3.post1 的 10-09/10-11 包首件 | 已检查 | 两个 wheel 逐文件比对，详 §4 |
| SRC-TRITON-LANGUAGE | A 一页至末；未见当窗正式对象，PyPI 无本窗具名件 | 受阻 | 只接同期可定日的旧 tag 发布原件，不用提交时钟 |
| SRC-FLASHINFER | B 四页 100/100/100/91 至末，本窗无正式对象 | 已检查 | 限官方 Release 层 |
| SRC-NCCL | B 首末一页 20 条，历史档与分发另记；具名旧对象 404 | 受阻 | 同期原始发行时钟才重开 |
| SRC-HF-TRANSFORMERS | B 100/100/89 至末；本窗 v4.45.2（10-08，ID 178742735）和同日首包 | 已检查 | 同族重要修订，不重评分 |
| SRC-KSERVE | B 一页 64 条到底及本窗分发无件 | 已检查 | 限这两条发行渠道 |
| SRC-RAY | B 两页 100/39 至末，本窗正式/包无件 | 已检查 | 限这两个发行渠道 |
| SRC-MCP | B 规范/Python 各 1 页、TS 3 页至末，本窗无已索引正式对象或包 | 已检查 | 不写 broader 零活动 |
| SRC-OPENREVIEW | [10-08 实际触发](../../10/08/README.md#2-来源覆盖)及另一日未触发记录 | 受阻 | 按同期具名原件定点重开，不重试暂停条目 |

## 3. 候选与判断

三项确版已通过独立复核；同族修订不因跨包装而重复评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Transformers v4.45.2](https://github.com/huggingface/transformers/releases/tag/v4.45.2) | 2024-10-08 | 重要修订：省预建层数，仅在实际跳层时建占位，不把未写层当已物化；[W39 的 4.45 家族](../2024-W39/README.md#3-候选与判断)，不重复评分 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#每次读取前必须满足的状态不变量) 的消费者与有效状态 |
| [DeepSpeed v0.15.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.2) | 2024-10-10 | 明确 ZeRO-3 阶段性状态搬出/回载边界，按种类决定保真实值或仅重建计算缓冲；3+2+2=7 | 深入完成 | 仅报告：窄 API、FusedAdam 及同步条件；`TRAIN-DEEPSPEED` Ch41 已分状态工作集和恢复检查 |
| [SGLang 0.3.3.post1](https://pypi.org/project/sglang/0.3.3.post1/#files) | 2024-10-11 | 重要修订：进程版单机 DP 的请求通道、TP 分组与 load-ready 门；[W23 的静态副本 family](../2024-W23/README.md#sglang-v0117)，不重复评分 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md) 区分进程、全局配置和本地状态，不以计划选项当已实现 |

## 4. 证据与知识整合

### [Transformers v4.45.2](https://github.com/huggingface/transformers/releases/tag/v4.45.2)

正式 UTC 10-07T17:42:52，PyPI 同一北京日。[确版构造](https://github.com/huggingface/transformers/blob/v4.45.2/src/transformers/cache_utils.py#L365-L370)保弃用参数通道，开始不再按声明层数建列表；[#33861](https://github.com/huggingface/transformers/pull/33861.diff)及[实际两级读写](https://github.com/huggingface/transformers/blob/v4.45.2/src/transformers/cache_utils.py#L421-L450)仅在写入跨过中间层时填空位；未写或空层的长度按 0。初始化少建 Python 容器不等省同量 KV payload，也不能把这套语义套到 StaticCache 或跨层缓存身份。沿 Ch45 的真实内容与读取资格，只保本版本示例。

### [DeepSpeed v0.15.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.2)

A/首包 UTC 10-09T17:46:05 / 17:47:57.730742，同为北京 10-10。[#6011](https://github.com/deepspeedai/DeepSpeed/pull/6011.diff)、[engine](https://github.com/deepspeedai/DeepSpeed/blob/v0.15.2/deepspeed/runtime/engine.py#L3689-L3724)限定 ZeRO-3、未启 parameter offload、非 NVMe；[Stage3 原件](https://github.com/deepspeedai/DeepSpeed/blob/v0.15.2/deepspeed/runtime/zero/stage3.py#L2787-L2928)再要求实际 FusedAdam 类。按 `include` 与当前已搬出集合处理状态；`lp_grads` 搬实际值，另一个连续梯度工作缓冲只存 meta 布局并释放，回载 `empty_like`，不恢复该缓冲的旧值。选择 non-blocking reload 时分支末仍同步，不代表无阻塞交还或 checkpoint 耐久。[Ch41 Offload](../../../../books/part-04-training-system/41-deepspeed.md#offload-的工作集问题)未逐项讲这套手动 API，但已区分状态搬运、工作缓冲寿命和消费前完成；不因这个局部版本例证另写 Books。

### [SGLang 0.3.3.post1](https://pypi.org/project/sglang/0.3.3.post1/#files)

官网下载 0.3.3 与 0.3.3.post1 两枚 wheel、核 SHA-256，Python 路径差分 14 个；当轮不安装执行。[确版 data parallel controller](https://github.com/sgl-project/sglang/blob/v0.3.3.post1/python/sglang/srt/managers/data_parallel_controller.py#L79-L154)对每个 DP rank 起固定 TP 组、为各组分配 IPC 端口而共享 detokenizer 地址，等待启动 pipe 得到模型载入回执后才继续。默认 round-robin 真正向 worker 送请求；`shortest_queue_scheduler` 直接抛 `NotImplementedError`，不能用 enum 推断队列观测、KV-aware 负载平衡或多节点 DP。wheel 的拆分接线不改变 W23 轮询是静态派发的核心；只采该代控制器的接入及负面边界。另核同包 [#1634](https://github.com/sgl-project/sglang/pull/1634.diff)：全无约束时清当前 sampling 的 FSM 列表，下游不再消费该列表生成掩码；不是 DP 修复，不是新 grammar 后端或任意 grammar 正确性，不重复立项。未运行状态恢复或效能验证。

### 跨日复用及排除

[10-12 Daily](../../10/12/README.md#4-证据与知识整合)已经处理 Prime INTELLECT-1 跨站开训、加入资格与状态搬运；11-29 已完成交付是窗外，不能写成现在完成。Mistral 10-09 发布档与 10-16 Ministral 官博不换日，后面 [10-17 Daily](../../10/17/README.md)另述模型与许可。Ch41 的 DeepSpeed 状态搬运也不证明多站点训练的持久化或恢复故事。

## 5. 缺口与下一步

**本窗可执行事项：** 无。三项确版、Books 处置和到期来源已终验；外部限制只按下列条件重开。

**本窗终态保留项：** 日级机构、早稿日期与 arXiv 档缺口仅按对应日报 §5 的日期、身份和原件要求定点重开；OpenReview 沿原触发结果和公开访问限制，不开启暂停项。NCCL 旧对象、Triton 裸 tag 只接同版同期可定日原件，对已取正式列表的空窗不作泛化；混元只在用户明确恢复时重开。上述不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：Carver（非正式周报作者；曾准备首批来源附件，本轮重新核原件）

结论：通过

逐份核 10-07～10-13 的七份已验 Daily、实际 OpenReview 触发和 A/B/PyPI 对账；独立复核三项确版与 Books 处置，抽查机构跨窗、日报复用及同包修订的排除和保留范围。修正 π₀、World Labs 为窗后，并明确 SGLang 同包 FSM 清理与 DP 安装路径不能混作一件。[独立回执](_sources/INDEPENDENT.md)含实际 wheel 复算、核查边界和 Ch41 不写判断。未改 Books、未运行历史 GPU 测试。

V3、38 个本地相对链接与锚点、空白检查通过；格式校验不替代上述语义复核。
