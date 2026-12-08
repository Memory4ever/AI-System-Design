# Weekly Research — 2024-W11

**规范：** V3
**窗口：** 2024-03-10 ～ 2024-03-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:51:00+08:00

## 1. 结论

复用 03-11～03-17 的七份已验 Daily，不把日级候选相加。SGLang 0.1.13 把序列长度计量和常规输出路径计数分开，但没有实际采样的 Extend EOS 也进入后者。另从 03-16 已验日报定点核得 HAL 03-13 先公开的 Cyclic DP，同窗未入任何 Daily 候选；作为周级差额独立审阅，不移动日报日期。外部档案缺口保留在 §5。

## 2. 来源覆盖

[七份日报窗口与已查范围](../_sources/DAILY_REUSE.md#2024-w11)，[触发定位](../_sources/DAILY_TRIGGERS.md)，[机构原件](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)，[Release A](../_sources/RELEASES_A.md)、[Release B](../_sources/RELEASES_B.md#2024-03) 和 [PyPI 确版分发](../_sources/PYPI.md#2024-w11) 各自保持时钟和边界。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 7/7 日级官源按当期回执复用 | 已检查 | 限实际日稿目录与具名请求，不推其它渠道无遗漏 |
| SRC-ANTHROPIC | 6/7 检查有界，一日继承同期目录缺口 | 受阻 | 到对应 §5 定点获取当期原件 |
| SRC-GOOGLE-AI | 7/7 日级 Research/Blog 和具名核读 | 已检查 | 不从研究卡反推另一件制品首发 |
| SRC-META-AI | 6/7 可按日稿范围复用，一日仍缺 | 受阻 | 当时 FAIR/Engineering 的可定日入口 |
| SRC-QWEN | 7/7 日报博客及实际具名仓口径 | 已检查 | 不扩大仓库、镜像或主线范围 |
| SRC-DEEPSEEK | 4/7 进入实际查证，三日留档案缺口 | 受阻 | 日级可见缺口照对应原件恢复点 |
| SRC-MOONSHOT | 1/7 检查有界，其余沿实际历史入口 | 受阻 | 同期能读的带日期原件或目录 |
| SRC-TENCENT-HUNYUAN | 七日按用户授权暂停，不访问 | 受阻 | 等用户授权 |
| SRC-ZAI | 1/7 已查，其余继承目录不完整 | 受阻 | 同期 Research 或有日期的具名发布 |
| SRC-BYTEDANCE-SEED | 1/7 已查，其余保有真实实体缺口 | 受阻 | 不从声明计数补充未返回实体 |
| SRC-BAIDU-ERNIE | 2/7 实查，其余日窗仅有实际具名线索 | 受阻 | 同期技术目录，不以产品页代 |
| SRC-XIAOMI-MIMO | 7/7 MiMo 公开线起于次年 | 不适用 | 不外推其它小米研究 |
| SRC-MINIMAX | 1/7 已查，6 日原历史入口缺 | 受阻 | 同期可定日技术档或具名稿 |
| SRC-ARXIV | 7/7 原榜按真实窗口与主题范围复用 | 已检查 | 不使用 Catchup、不重抓已验主题或移日 |
| SRC-MISTRAL | 可见 News 与 release-notes 的 02-26／03-28 夹界 | 已检查 | 限两已见正式目录及 API 事件 |
| SRC-AI2 | 2024 Papers 的可见分组和机构目录已取得；下一具名 RewardBench 见后周 | 已检查 | 收录年份和卡片不能定所有原稿公开日 |
| SRC-BLACK-FOREST-LABS | 官宣此公开发布线于 08-01 启动 | 不适用 | 不代表创始团队所有早期研究 |
| SRC-PHYSICAL-INTELLIGENCE | 只恢复到 10-31 首个可见技术目录 | 受阻 | 同期公开 Research 或带日期原件 |
| SRC-WORLD-LABS | 可见最早技术成果为 12-02，个人演讲不归机构 | 受阻 | 待同期机构研究档 |
| SRC-SSI | 主页无当时日签、Updates 可见融资 | 受阻 | 同期带日期机构发布或研究目录 |
| SRC-REFLECTION-AI | 公开卡片从 2025 开始可读 | 受阻 | 历史目录不明，不写未存在 |
| SRC-AMI-LABS | 官方首次公开启动于 2026-03-10 | 不适用 | 限注册项目发布线 |
| SRC-THINKING-MACHINES | 可见连接栏目与 News 末条始于 2025 | 受阻 | 缺机构公开起点或当期稿 |
| SRC-PRIME-INTELLECT | 公开 blog 最早取到 04-23，五个当年事件 | 受阻 | 早期带日期档，不做零结果外推 |
| SRC-SAKANA-AI | 长页跨 2023 和 2025，有双语言同日卡 | 已检查 | 03-21 演进合并论文窗外，此窗不倒填 |
| SRC-RECURSIVE | 官方技术发布线 2026 公开 | 不适用 | 限本入口 |
| SRC-MIND-LAB | 官站 Updates 末项 2025-12-01 自我介绍 | 不适用 | 限本条公开研究线 |
| SRC-SAND-AI | 可见 Research 最旧 2025-04-21，并核两具名仓 | 受阻 | 需同期精确项目或可定日文章 |
| SRC-EVERMIND | 可见档止于 2025-11-18 | 受阻 | 当期机构证明／具名原件 |
| SRC-METR | 02-29 Task Standard 已归 W09，03-15 只核标题与主题范围 | 已检查 | 不取操作性任务内容、不以范围排除声称零公开 |
| SRC-PYTORCH | 2.2.1→2.2.2 正式已见夹界，包本窗没有 torch | 已检查 | 只看正式对象与分发，不扫开发活动 |
| SRC-MEGATRON-LM | 正式对象 `core_v0.4.0`（2023-12-15）至 `core_v0.5.0`（03-23）夹窗；02-26 包亦窗外 | 已检查 | 仅官方 Release 对象与官方包，不外推开发活动 |
| SRC-DEEPSPEED | 官档 03-08 `v0.14.0` 至 04-16 `v0.14.1` 夹窗，本窗无共享包事件 | 已检查 | 正式对象和分发分别检查 |
| SRC-VERL | p1 到底，最早公开 Release v0.1rc 为 11-01 | 已检查 | 不外推普通开发与内部试验 |
| SRC-VLLM | 正式对象 03-02 `v0.3.3` 至 03-30 `v0.4.0` 夹窗；包本窗无 vLLM | 已检查 | 不以 03-31 包重定正式 0.4.0 周次 |
| SRC-SGLANG | [正式 Release](https://github.com/sgl-project/sglang/releases/tag/v0.1.13)与[包首件](https://pypi.org/pypi/sglang/0.1.13/json)均为 03-11；确切 wheel 对比见 §4 | 已检查 | 正式对象与分发各计覆盖，同版同机制只计一族 |
| SRC-TRITON-LANGUAGE | 正式列表最旧对象晚于 2024；本窗无 PyPI | 受阻 | 限具名旧 tag 公开档，不能用指向提交的时钟替代 |
| SRC-FLASHINFER | 03-08 v0.0.3 已读，下一正式对象 05 月 | 已检查 | 限实际 p1–4 正式对象与项目具名技术文章 |
| SRC-NCCL | 厂商旧档与分发窗口；2.20.5 包及定点说明在上一周 | 受阻 | 具名正式对象原 API 返回 404，缺的是同期公开时钟 |
| SRC-HF-TRANSFORMERS | 03-01 v4.38.2→03-21 v4.39.0 的已读正式对象夹界 | 已检查 | 不代 ordinary PR |
| SRC-KSERVE | v0.12.0 为 02-26，下一正式对象 v0.12.1 为 04-23 | 已检查 | 仅 B 官方正式对象与分发 |
| SRC-RAY | 2.9.3→2.10.0 夹窗，正式对象与包层分别查 | 已检查 | 不外推主线零变化 |
| SRC-MCP | 注册协议与官方 Python/TS SDK 公开发行晚于本窗 | 不适用 | 不否认更早工具接口 |
| SRC-LLAMA-CPP | [03-11](../../03/11/README.md#2-来源覆盖)三件主线至末页、[03-17](../../03/17/README.md#2-来源覆盖)八件提交 | 已检查 | 只沿已确定发布与源码，不推运行 |
| SRC-OPENREVIEW | [03-13](../../03/13/README.md#2-来源覆盖)定点 NeurIPS workshop/MEND/ICEE；03-12 未触发 | 受阻 | 同族首公开原件，不重试已受限入口或整会扫描 |
| SRC-MLSYS | [03-16](../../03/16/README.md#2-来源覆盖) 仅 Keyformer 之后正式版的身份回读 | 已检查 | 后版不补首公开时钟 |
| 表外：[DriveDreamer-2](https://drivedreamer2.github.io/) | [03-12 Daily](../../03/12/README.md#5-缺口与下一步)复用可见与声称日期边界 | 受阻 | 03-11 没取到同版公开正证 |
| 表外：[Apple ML Research](https://machinelearning.apple.com/research/mm1-methods-analysis-insights) | [03-16](../../03/16/README.md#2-来源覆盖)实查 MM1 同族 | 已检查 | 月签不证单日 |
| 表外：[HAL](https://hal.science/hal-04500345v1) | [03-16](../../03/16/README.md#2-来源覆盖)定点 Cyclic DP，HAL v1 03-13 在本周 | 已检查 | arXiv 03-15 同族不报两次；同窗原 Daily 未收候选，周级独立准入 |
| 表外：[01.AI](https://github.com/01-ai/Yi) | [03-17](../../03/17/README.md#2-来源覆盖)复用 Yi 权重固定树与具体评价 | 已检查 | 不是全部长文质量验证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang 0.1.13](https://pypi.org/project/sglang/0.1.13/) | 2024-03-11 | 区分序列 completion 与常规输出路径计数，含 Extend EOS 反侧；2+1+2=5 | 标准完成 | 仅报告：历史字段差额不改 [Ch51](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) 的跳步/KV 机制或 [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#showbackchargeback-与公平) 的用量判据 |
| [Cyclic Data Parallelism](https://hal.science/hal-04500345v1) | 2024-03-13 | 错开 DP 微批启用时间，将通信排峰与参数版本/梯度延迟绑定；3+2+2=7 | 深入完成 | 整合：`TRAIN-ZERO` [Ch39](../../../../books/part-04-training-system/39-zero.md#shard-ownership-与同步粒度可以分别选择)，独立 PRE 与实际 POST 均通过 |

## 4. 证据与知识整合

### [SGLang 0.1.13](https://pypi.org/project/sglang/0.1.13/)

0.1.12 已把 `completion_tokens` 按「当前输入长度＋输出长度－原 prompt 长度」计算，以免 jump-forward 后重新分词让先前生成片段被误记为用户输入；W07 对这一处纠错单列，本周不重报。0.1.13 保留旧口径并新增 `completion_tokens_wo_jump_forward`，在 Extend 建立首输出和 Decode 追加处按请求递增。`extend_num_tokens == 0` 时由 L421–435 直接放入 EOS、不执行该次 forward 或 sample，却同样递增。因此它不是精确采样次数、最终保留 token 数、GPU 工作量或账单。两个官方 wheel 和证据见[首批记录](_sources/FIRST_PASS.md#sglang-0113首批拟入选)。

### [Cyclic Data Parallelism](https://hal.science/hal-04500345v1)

[HAL `releasedDate` 与同核证明](../../03/_sources/daily-20240316/DISCOVERY.md#实际排除与版本分责)保留 03-13；03-15 的 arXiv 是后到同族。[确版 §3.2](https://arxiv.org/html/2403.08837v1#S3.SS2)中错开微批后，部分梯度不再按本轮同一全量模型状态计算；v1 统一只读上一步、v2 允许可得组块使用当前代。两条都不是同步 DP 通信单方面变快。作者只在相关视觉任务和对照下测优化，Fig. 4 通过单步 profile 外推 activation，不是 LLM 多机峰值实测；ResNet 初期 v1 loss 较高。Ch38 已讲固定一步滞后，无需再写；[Ch39](../../../../books/part-04-training-system/39-zero.md#shard-ownership-与同步粒度可以分别选择)已在 ODC 段后据确版 §3.2、§4.4、§5 补入一个反例：ZeRO-DP 的错峰状态交接可以改变梯度所见参数版本，而 ODC 仍保留 minibatch 同步更新。正文及 Review notes 的 `SF-2024-ARXIV-2403-08837` 已独立读回。

## 5. 缺口与下一步

本窗无剩余可执行工作。原公开 API 恢复后的[正式对象清单](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)只见本窗 SGLang 0.1.13，与同日同版分发合并。零 Extend EOS 计数反侧已修并独立复核；HAL Cyclic DP 已独立核准，Ch39 的独立 POST 已通过，不改 Ch38。

**本窗终态保留项：** [MEND、ICEE](../../03/13/README.md#5-缺口与下一步)只在取得带日期的根帖、作者首次正文或同期正式记录后复核首公开及当窗增量；[DriveDreamer-2](../../03/12/README.md#5-缺口与下一步)仅缺 03-11 项目事件的同期页面或等价确版，不用后到论文回填。§2 所列机构目录缺口只以同期可定日官方目录或具名原件重开；[NCCL 具名正式对象](../_sources/RELEASES_B.md#nccl-旧档与受阻)和 [Triton 裸 tag](../_sources/RELEASES_A.md#限流与恢复)只在取得同版同期公开时钟后定点重开，不以包或目标提交时间代替。不恢复混元和明确暂停的 OpenReview 单项；这些缺口不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：Raman（非作者）

结论：通过

逐份核对 03-11～03-17 七份 Daily 的标题、北京时间窗口和 §6，复用 14 个每日源的实际覆盖；核 A/B 官方正式对象和分发的时间边界、机构档案边界及 llama.cpp、OpenReview、MLSys 的具名触发。定点核查两个 llama.cpp 未入选改动（#5950 局部校验、#5969 锁文件）、Keyformer 后版同族、DriveDreamer-2 项目日期边界及后到论文排除、MEND/ICEE 的首公开缺口；METR 只核题名和安全主题范围，不取操作内容。上述为分层样本，不是日源或机构全量重扫。

两项候选均复核：0.1.12/0.1.13 官方 wheel 的双计数与未采样 EOS 反侧已修，Ch51、Ch70 的仅报告处置通过；Cyclic DP 的 HAL 03-13 归属、七份 Daily 去重和确版 v1 的证据边界通过。Ch39 写后实读 ODC 相邻段、插入正文、FSDP 小节衔接及 Review notes，确认仅采用状态交接和参数版本的反例，未将视觉模拟或激活外推当作多机 LLM 实测。V3 单份结构和本报告空白检查通过；未运行实现或复现实验。
