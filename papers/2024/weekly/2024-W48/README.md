# Weekly Research — 2024-W48

**规范：** V3
**窗口：** 2024-11-24 ～ 2024-11-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:58:08+08:00

## 1. 结论

12-01 汇编。七份 Daily 已验收，复用原工件与时钟。DeepSpeed、SGLang、OLMo 2、INTELLECT-1 四家族均已完成审阅。前两项分别明确训练归约责任和 session 续接，SGLang 的重叠调度已在窗前存在；后两项的新证据是可复查的阶段训练与已完成的跨站交付，不重发晚期退火或 DiLoCo 的想法。DeepSpeed 的确版同步边界已整合 Ch41 并通过独立 POST。MCP 的已验协议不重报，SDK 与公告分别保留时钟。整周已通过独立验收。

## 2. 来源覆盖

按[真实日级窗口与触发](./_sources/EVIDENCE.md#日级复用)复用官方快照、独立证据和各自停止点。不重抓 Daily，不扩大检索到停止入口。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 7 日实际已查 | 已检查 | 限当期 News/Research 及具名材料 |
| SRC-ANTHROPIC | 7 日公告历史切片；MCP 同族精确日签 | 已检查 | 公告字段与规范、包时钟分责 |
| SRC-GOOGLE-AI | 4 日已查、3 日范围受限 | 受阻 | 日级一方目录与确版 |
| SRC-META-AI | 5 日已查、2 日保留 | 受阻 | 同期技术档或具名原件 |
| SRC-QWEN | 7 日可见官方切片和版本 | 已检查 | 不从当前发布倒填 |
| SRC-DEEPSEEK | 6 日已查、1 日历史保留 | 受阻 | 同期具名档 |
| SRC-MOONSHOT | 6 日已查、1 日保留 | 受阻 | 同期开发者/研究发布 |
| SRC-TENCENT-HUNYUAN | 7 日保持暂停 | 受阻 | 只按用户授权恢复 |
| SRC-ZAI | 2 日已查、5 日历史档保留 | 受阻 | 当期具名技术原件 |
| SRC-BYTEDANCE-SEED | 6 日已查、1 日实体缺口 | 受阻 | 缺当期日期/实体 |
| SRC-BAIDU-ERNIE | 6 日已查、1 日档案限制 | 受阻 | 同期原技术文档 |
| SRC-XIAOMI-MIMO | 7 日沿该项目公开起点 | 不适用 | 限此来源 |
| SRC-MINIMAX | 1 日已查、6 日档案限制 | 受阻 | 具名同版公开原件 |
| SRC-ARXIV | 7 日沿实际有界原榜，含感恩节边界 | 已检查 | 不吞并 DOI、原榜或其它公开事件 |
| SRC-MISTRAL | [共享官方档](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)，11 月可读切片 | 已检查 | 限可见事件和原件 |
| SRC-AI2 | 11-26 OLMo 2 原始博客、模型/数据链接 | 已检查 | 次年论文不回填 |
| SRC-BLACK-FOREST-LABS | 2024 官稿与 11 月可读公告范围 | 已检查 | Tools 日期争议保原边界；不从较新页面归周 |
| SRC-PHYSICAL-INTELLIGENCE | 官网 Research 的 10-31 与后续可见夹界 | 已检查 | 只闭注册项目可见目录 |
| SRC-WORLD-LABS | 09-20 后到 12-02 的可见官方线 | 受阻 | 本窗档不足；12-02 演示不提前 |
| SRC-SSI | 主站声明与 Updates 的具名边界 | 受阻 | 缺当期技术目录 |
| SRC-REFLECTION-AI | 官档可见到 2025，非 2024 历史分页 | 受阻 | 同期署名技术材料 |
| SRC-AMI-LABS | 2026-03-10 明示公开启动 | 不适用 | 不追团队前身 |
| SRC-THINKING-MACHINES | 官研列表最早可定位 2025 | 受阻 | 当期一手档或可定日起点 |
| SRC-PRIME-INTELLECT | 11-29 INTELLECT-1 完成公告及已有 10-11 开训 | 已检查 | OpenDiLoCo 已有机制不重报 |
| SRC-SAKANA-AI | 官博历史英日切片及近邻 | 已检查 | 暂缓 AI for Science 不读操作正文 |
| SRC-RECURSIVE | 2026 官方公开线 | 不适用 | 不裁定此前组织身份 |
| SRC-MIND-LAB | 2025-12-01 原始公开介绍 | 不适用 | 限本项目 |
| SRC-SAND-AI | 2025-04-21 研究页及具名 GitHub 项目 | 受阻 | 缺同期工件 |
| SRC-EVERMIND | 官博晚出边界为 2025-11 | 受阻 | 缺当期一手原件 |
| SRC-METR | 共享一般评价切片，11-22 RE-Bench 窗前 | 已检查 | 不重复旧材料或展开风险实施 |
| SRC-PYTORCH | [A 正式清单](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)，本窗无对象 | 已检查 | 只限发布脉络 |
| SRC-MEGATRON-LM | A p1，本窗无正式对象 | 已检查 | 不推 Git 活动 |
| SRC-DEEPSPEED | A p1–2，v0.16.0（11-26），核 #6675/#6658/#6649 | 已检查 | 不用 0.16.3 给旧实现背书 |
| SRC-VERL | A p1 的 11-01 RC 与 12-12 正式版夹界 | 已检查 | 不倒填代码合入或开发周 |
| SRC-VLLM | A 本窗无 Release 对象 | 已检查 | 只闭该清单 |
| SRC-SGLANG | 0.3.6 GitHub 11-22，post1/2/3 官方包见本窗 | 已检查 | 包内实际差分不声称 GitHub 正式时间 |
| SRC-TRITON-LANGUAGE | A 无当年正式对象，裸 tag 分开 | 受阻 | 需同版本同期公开时钟 |
| SRC-FLASHINFER | [B 的 11 月切片](../_sources/RELEASES_B.md#2024-11)本窗无正式对象 | 已检查 | 限实际清单 |
| SRC-NCCL | 旧精确 Release 404，厂商技术档仍有 | 受阻 | 只接受确版厂家同期时钟 |
| SRC-HF-TRANSFORMERS | B p1–3，本窗无正式对象 | 已检查 | 相邻版本不倒填 |
| SRC-KSERVE | B p1，本窗无正式对象 | 已检查 | RC/正式与 12 月版本身份分开 |
| SRC-RAY | B p1/2，本窗无正式对象 | 已检查 | 不扩到全 Git 活动 |
| SRC-MCP | 公告、Daily 规范、Python/TS SDK 及 1.0.1 实件分别核 | 已检查 | 不把 transport 支持解释成业务授权或统一互换 |
| SRC-OPENREVIEW | 报告日 11-26、28 已查，11-27 受阻 | 受阻 | 具名身份继续各日恢复条件，不重试暂停项 |
| 补检：[PyPI](https://pypi.org/) | [五个本窗分发](../_sources/PYPI.md#2024-w48) | 已检查 | 工件时钟不代公告或实现 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSpeed v0.16.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.0) | 2024-11-26 | 显式 `no_sync()` 的 ZeRO/GAS 限制与离线参数按需重建；3+2+2=7 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md) coalesced 段之前与 Review notes；独立 POST 通过，#6658 只留报告 |
| [SGLang 0.3.6.post1](https://pypi.org/project/sglang/0.3.6.post1/) | 2024-11-26 | Session ID 不再随续接轮换，未给父请求 ID 时重置请求链；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md) 的请求身份、状态与回收；仅保确版续接实例，不凭会话身份推授权 |
| [Ai2 OLMo 2](https://allenai.org/blog/olmo2) | 2024-11-26 | 两阶段语料与同基点多条末期退火、合并和可见训练资产；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题) 区分压力下稳定性、正常日程收敛及联合/单项对照；本窗只保交付实例 |
| [Prime Intellect INTELLECT-1](https://www.primeintellect.ai/blog/intellect-1-release) | 2024-11-29 | 10B/1T 完成发布与按地理范围报告的同步开销；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 的站内/站间同步与拓扑分责；仅保交付实证 |

## 4. 证据与知识整合

### [DeepSpeed v0.16.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.0)

确版 [`no_sync()`](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.0/deepspeed/runtime/engine.py#L1987-L2004)拒绝 ZeRO-2/3、嵌套及[窗口内 `step()`](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.0/deepspeed/runtime/engine.py#L2204-L2209)。[自动 GAS loss 缩放](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.0/deepspeed/runtime/engine.py#L2017-L2024)需同时满足 `do_gradient_reduction`、GAS 大于 1、`scale_wrt_gas`；该上下文关闭第一个条件。后来合并归约是另一条路径。[#6658](https://github.com/deepspeedai/DeepSpeed/pull/6658.diff)只把离线转换中的 ZeRO-3 参数按需重建并分片物化，不承诺输入分片不入内存或保存耐久性。

### [SGLang 0.3.6.post1](https://pypi.org/project/sglang/0.3.6.post1/)

窗前 0.3.6 已有 future-token 表和双队列，post1 的 overlap worker 只改版权注释。本补版真正改变的是 session：续接不再轮换 session ID 或重挂 scheduler 的会话表；未给父请求 ID 时重置该会话的请求链。post3 又分别传递含 padding 和无 padding 的输入，并继承相应图像上下文。不能据此推跨租户权限、路由迁移、KV 命中或修复所有终止时序。[wheel 差额](./_sources/EVIDENCE.md#精确候选)。

### [Ai2 OLMo 2](https://allenai.org/blog/olmo2)

Stage 1 用大规模基础混合语料；Stage 2 从同一基点改变末期语料和顺序，做多条退火后合并，7B 与 13B 的用量不同。官博和资产说明训练与交付结构，不能把稳定性归给 QK-Norm、流归一化或末期配方中的任一项。[Ch28 基础预训练与稳定性](../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题)已有压力稳定性、正常日程收敛及联合/单项对照的知识归属；其中后续论文的消融不作 11-26 交付的正面证据。

### [Prime Intellect INTELLECT-1](https://www.primeintellect.ai/blog/intellect-1-release)

本次确证是 10B/1T 的完成版及 checkpoint，以及同一代训练跨五国、三大洲的执行证据，而不是 10-11 开训新闻或 OpenDiLoCo 首发。站内 FSDP2 和站间 elastic group 的控制成本不同；全球 83%/469 秒、仅美国 96%/103 秒是各自的利用率和同步中位数，不是同一个运行范围。通信量下降不等固定拓扑下的墙钟收益，也不证明任意恢复都成功。

### 日级边界

MCP 已按 11-26 与 11-27 日报区分公告/npm 与可核规范公开，Ch83 已有明确归属。Python 的 stdio/SSE 稳定 SDK、TS 的子进程兼容 post 与规范机制不是一回事，不重复算分，也不据 SDK 版本证明所有方法都可跨 transport 或取得业务权限。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，整周独立验收见 §6。

**本窗终态保留项：** 已隔离的日级权限/同期稿缺口按各日报 §5 的原身份和必要材料定点重开，不请求暂停范围。Triton 裸 tag 与 NCCL 旧档只以确版同期公开时钟恢复，机构不足只等待具名一手稿；不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者、非写入者）
结论：通过

核 11-25～12-01 七份 Daily 窗口、三次 OpenReview 实际触发与 MCP 日级处置。对照正式 0.16.0 与包的北京日；独立实读 DeepSpeed no_sync / backward 缩放 / step 条件和 #6658 lazy 模型转换；原 SGLang base/post1/post3 wheel SHA 及 ID、父请求和输入状态；Ai2 11-26 当期双阶段资产与 INTELLECT-1 官稿的完成工件、地理范围及对照分母。抽检 SGLang 原 overlap 不重报，MCP SDK 迁移不作协议，OLMo 次年消融不回填。实际读回 Ch41 新段、梯度重复缩放和后版 coalesced 两侧及独立末注，独立写后通过；只保本版原义。V3 一致性校验通过；未运行历史训练。
