# Weekly Research — 2024-W49

**规范：** V3
**窗口：** 2024-12-01 ～ 2024-12-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:25:41+08:00

## 1. 结论

12-08 汇编。SGLang 的路由器只预测 worker 前缀命中，不把代理树当缓存真值；DeepSpeed 把已有 FPDT 论文机制交付为受限代码路径。Ray 的排队取消、MCP 可枚举模板与取消通知、Transformers 的草稿停机分别保留完成语义和接口边界。

逐份复用了七份已验收 Daily。上述家族已独立复核，本周未写 Books。

## 2. 来源覆盖

[七日路径、窗口与实际复用](../_sources/DAILY_REUSE.md#2024-w49)、[机构实查及停止](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[工程 A 正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B 正式对象](../_sources/RELEASES_B.md#全年-github-release-时钟索引)、[同期 PyPI](../_sources/PYPI.md#2024-w49)、[实际触发](../_sources/DAILY_TRIGGERS.md)、[本周证据与排除](_sources/START.md)。日级只复用路径、窗口、来源、证据及 Books 决定，不重抓。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-ANTHROPIC | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-GOOGLE-AI | 检查 5 / 受阻 2，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-META-AI | 检查 6 / 受阻 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-QWEN | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-DEEPSEEK | 检查 6 / 受阻 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-MOONSHOT | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-TENCENT-HUNYUAN | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 受阻 | 原授权暂停，不访问 |
| SRC-ZAI | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-BYTEDANCE-SEED | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-BAIDU-ERNIE | 检查 6 / 受阻 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-XIAOMI-MIMO | 不适用 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 不适用 | 限该公开发布线 |
| SRC-MINIMAX | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-ARXIV | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w49) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-MISTRAL | 复用官方 News 混合旧切片和发布档至 2024-01-11 | 已检查 | 只限可见档；已审工件不按后出官博挪日 |
| SRC-AI2 | Research offsets 81/90/99/108 跨年夹界，Papers 按可见主题抽取 | 已检查 | 发表年不代公开日，Papers 宽列表不全扫 |
| SRC-BLACK-FOREST-LABS | 官方 sitemap 的四个可见 2024 官稿；Research 最早 2025-05-29 | 已检查 | 只限已取得的旧页，日期冲突的后出 Tools 不当本周证据 |
| SRC-PHYSICAL-INTELLIGENCE | 官方 Research 实读旧端 10-31 π₀ | 受阻 | 只保本窗缺可定日同期技术档，不从早端推此前不存在 |
| SRC-WORLD-LABS | 12-02 原型官稿 | 已检查 | 只证可导航演示；不补后续训练或系统实现 |
| SRC-SSI | 官网使命与 Updates 最早 09-04 融资 | 受阻 | 不能据融资、下界或当前目录写历史零；不读风险正文 |
| SRC-REFLECTION-AI | Blog/Newsroom 实读早端在 2025/2026 | 受阻 | 需要同期官方公开资料 |
| SRC-AMI-LABS | 2026-03-10 Official launch | 不适用 | 不拿前身项目填 2024 |
| SRC-THINKING-MACHINES | Connectionism 与 News 实读旧端 2025-09/10 | 受阻 | 只能补同期技术档或正式公开起点 |
| SRC-PRIME-INTELLECT | 官方 Blog 04-23→07-01/07-11→10-11→11-29，2025-01-06 夹界 | 已检查 | 商业入口、开训和完成分别记 |
| SRC-SAKANA-AI | 12-03 CycleQD 官稿与 10-23 Daily 的同核 v1 对照 | 已检查 | 已审机制不重列 |
| SRC-RECURSIVE | 官方 2026 公开启动 | 不适用 | 不以个人先前活动倒签 |
| SRC-MIND-LAB | Updates 早端 2025-12-01 机构公开研究线 | 不适用 | 不套母机构材料 |
| SRC-SAND-AI | Research 三条具名原件止于 2025-04-21 | 受阻 | 缺可定日同期原件，不推机构未存在 |
| SRC-EVERMIND | Blogs 实得最早 2025-11-18 | 受阻 | 缺同期署名材料 |
| SRC-METR | Research 可见 2023-07→2025-01，复用普通评估切片 | 已检查 | 范围外材料不打开，不作目录命中为零 |
| SRC-PYTORCH | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-MEGATRON-LM | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-DEEPSPEED | v0.16.1 12-06（12-05T21:46:05Z，ID 189283746）；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 确版审阅和 Books 另见 §3–5；对象时钟不代包时钟 |
| SRC-VERL | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-VLLM | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-SGLANG | v0.4.0 12-04（02:14:48Z，ID 188835152）；.post1 仅另有包时钟；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 确版审阅和 Books 另见 §3–5；对象时钟不代包时钟 |
| SRC-TRITON-LANGUAGE | 已验末页，2024 没有正式 Release 对象 | 受阻 | 仅裸 tag 首发时钟待有日期的同期原件，不由对象空推无源码 |
| SRC-FLASHINFER | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-NCCL | 厂商归档与 PyPI 已见范围；[原 API 恢复后 8 个具名旧对象均 404](../_sources/RELEASES_B.md#nccl-旧档与受阻) | 受阻 | 仅旧正式对象不可取得；不是当前限流、不是未发版本 |
| SRC-HF-TRANSFORMERS | 4.47.0 12-06，PyPI 同日但不代正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-KSERVE | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-RAY | 2.40.0 12-04，核未分配副本的取消修正；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-MCP | Python v1.1.0 12-04 与 TypeScript 1.0.3 12-05 的两个独立 SDK 发布事件；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-OPENREVIEW | Daily 原记录未触发，不续暂停身份 | 未触发 | 只复用日报实查，不打开无关入口 |

## 3. 候选与判断

以下五项已独立核证；已验收 Daily 的同一事件不另计。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang 0.4.0](https://github.com/sgl-project/sglang/releases/tag/v0.4.0) | 2024-12-04 | 代理前缀树预测 worker cache 命中；与实际完成及负载分账；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) 已解释路由目录是可过期的提示、最终须由端点验收；版内近似树和 benchmark 仅报告 |
| [DeepSpeed 0.16.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.1) | 2024-12-06 | 既有 FPDT 发布为可调用代码；分块、all-to-all 与 CPU 驻留条件明确；2+2+2=6 | 标准完成 | 已有覆盖 · `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 的 FPDT 小节已有 sequence/head 换位和 CPU/GPU 容量取舍；只补确版制品 |
| [Ray 2.40.0](https://github.com/ray-project/ray/releases/tag/ray-2.40.0) | 2024-12-04 | 调用方应能观察副本未分配时的取消；2+2+2=6 | 标准完成 | 仅报告：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机) 已分排队、执行与终止，精确异常不泛化 |
| [Transformers 4.47.0](https://github.com/huggingface/transformers/releases/tag/v4.47.0) | 2024-12-06 | 候选置信度决定草稿何时停，并受实际匹配证据更新；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#acceptance-不是独立常数在线决策必须结算系统状态) 已分草稿预算与目标验证；版本阈值不当标准推荐 |
| [MCP SDK Python 1.1.0 / TypeScript 1.0.3](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.1.0) | 2024-12-04 | 模板发现处理器与取消通知分别是可核的 SDK 合同；2+2+2=6 | 标准完成 | 仅报告：`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md#跨协议组合需要检查状态转换而不只是字段兼容) 已区分发现、执行以及状态转换，不追加旧 SDK 字段表 |

## 4. 证据与知识整合

### [SGLang 0.4.0](https://github.com/sgl-project/sglang/releases/tag/v0.4.0)

[同期官博](https://lmsys.org/blog/2024-12-04-sglang-v0-4/#cache-aware-load-balancer) 的 router 以惰性维护的近似 radix tree 匹配，不从各 worker 同步实际每一页；其流量对照是多个均衡长前缀组，82665→158596 token/s、20%→75% 只成立于该工作负载。CPU/GPU overlap 控制继承 W43，不首次重列；同文的默认启用、五步 Triton trace 和作者明确 FlashInfer 仍有间隙，仅为本版对照。不把 DeepSeek DP Attention 或 XGrammar 合作的作者数字合成统一吞吐。

### [DeepSpeed 0.16.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.1)

这是 [FPDT 早稿](https://arxiv.org/abs/2408.16978v1) 的工程发布，不重置论文日期。[#6462](https://github.com/deepspeedai/DeepSpeed/pull/6462.diff) 和[确版层](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.1/deepspeed/sequence/fpdt_layer.py#L152-L208) 对本地序列按块整除、不给额外 attention mask，逐块投影并 all-to-all；CPU 路径[用 pinned buffer](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.1/deepspeed/sequence/fpdt_layer.py#L469-L491)。不称全掩码兼容或廉价拷贝，也不实际跑历史 GPU。checkpoint 修补是同版另一主题，不能作为可恢复训练的证据。

### [Ray 2.40.0](https://github.com/ray-project/ray/releases/tag/ray-2.40.0)

[#48496](https://github.com/ray-project/ray/pull/48496.diff) 对还在等 replica result 的 future 区分取消，保请求元数据并在边界使用 RequestCancelledError；该版测试具名 handle 排队取消。W43 #47847 是调度循环不再为已取消项找副本，二者为不同层。未证明 GPU 立即停止、资源全释放或端到端回执。

### [Transformers 4.47.0](https://github.com/huggingface/transformers/releases/tag/v4.47.0)

[#34156](https://github.com/huggingface/transformers/pull/34156.diff) 在确版 [candidate generator](https://github.com/huggingface/transformers/blob/v4.47.0/src/transformers/generation/candidate_generator.py#L291-L319) 收集已接受和拒绝的有限标签；ROC 调节仅在指定 generator、阈值启用且 sklearn 可用，样本数量与两类标签达标才更新。不是替换目标验证、不保证任意模型配对净加速，也不把 LayerSkip 模型介绍作此实现的证明。

### [MCP SDK Python 1.1.0 / TypeScript 1.0.3](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.1.0)

Python [#77](https://github.com/modelcontextprotocol/python-sdk/pull/77.diff) 将注册的 list resource templates handler 包装成 ResourceTemplate 列表结果，发现不是读取、调用或授权。[TS 1.0.3](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.0.3) 在 12-05 的 [#76](https://github.com/modelcontextprotocol/typescript-sdk/pull/76.diff) 则修取消通知方法名；通知不是对端接收、清理或终止的证明。同一协议 SDK 家族的两个独立事件，不当作 MCP 新协议首发。

## 5. 缺口与下一步

**本窗终态保留项：**机构与每日来源的同期缺件沿上述实际日期、原入口和原 §5，只接有日期的同版资料。混元及原暂停身份不打开，不使用 Catchup。NCCL 原 API 已恢复、具名旧对象 404；只待同版同期发布原件。Triton 裸 tag 只待同期官方可定日原件。其余 A 来源不再作为限流待办。 仅以原日期对应的材料或授权定点重开，不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

核 12-02～12-08 七份 Daily、原日期及实际跨源触发；A 两个正式对象，B 的工具 SDK 两件、Ray、Transformers 和包钟分别对应。实读 SGLang 官方同期对照的近似树/实际缓存/负载区别，DeepSpeed 确版 FPDT 整除与无 mask、Ray 获得 replica 引用前的取消传播、HF 限定样本与两类标签的 ROC 路径，MCP Python 注册结果与 TS 规范取消方法名不等于握手成功。原 FPDT 论文和 W43 overlap 不重计；World Labs 演示和 CycleQD 同族按真实官稿和日窗排除。保持现有 Ch56、36、42、48、83 的职责，不写 Books，未运行历史服务。

