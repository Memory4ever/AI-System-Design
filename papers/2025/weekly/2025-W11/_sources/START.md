# 2025-W11：来源入口与首批校准

作者范围仅本周，窗口为北京时间 2025-03-09～15，03-16 汇编。2026-12-08 检查。此文件保留第一批的核验与当时的待办，不是完整 Weekly 或独立复核；后续实写仅限主线批准的 [Ch20/Ch36](ENGINEERING.md#books-写前与实写)，其余覆盖/证据看 [DISCOVERY](DISCOVERY.md) 和正文。未写索引、Learning State，不恢复暂停项，不使用 arXiv Catchup，不改 Daily。

## 七日复用与范围

| 原报告（均 V3 完成、§6 通过） | 实际来源日（BJT） |
| --- | --- |
| [03-10](../../../03/10/README.md) | 03-09 |
| [03-11](../../../03/11/README.md) | 03-10 |
| [03-12](../../../03/12/README.md) | 03-11 |
| [03-13](../../../03/13/README.md) | 03-12 |
| [03-14](../../../03/14/README.md) | 03-13 |
| [03-15](../../../03/15/README.md) | 03-14 |
| [03-16](../../../03/16/README.md) | 03-15 |

查 `git show 2040758:papers/2025/weekly/2025-W11/README.md`。旧窗 03-10～16、117 项的旧计数、分数和完成声明不复用，只定位具名差额。已定点查同家族：OpenAI Responses API/Agents SDK 复用 [03-12](../../../03/12/README.md) 的平台接口判断；Gemma 3/Gemini Robotics/Gemini Embedding/Seedream 2.0 复用 [03-13](../../../03/13/README.md) 及其 Books/独立记录；ERNIE 4.5/X1 03-16 放在窗外。旧稿按推荐日归属的 AudioX/Atlas/CapArena 与声称找不到全文的 CINEMA/PerCoV2/Personalize Anything，要重新按当周、现有日级身份和精确版本核，不转移旧处置。暂停混元整源与报告中保留的特定对象；对有风险的材料不复现漏洞或攻击，不采双用生物和暴力细节，项目暂缓 AI for Science。

## 首批来源与准入校准

日期：Release 页读发布 `<relative-time datetime>` 原始 UTC，PyPI 用对应版本 JSON 首个非空制品上传；两个时点只合并一次。以下按北京时间给结论。

| 项目 / 源 | 实取 UTC 与本窗归属 | 最小候选命题、反侧及精确下步 |
| --- | --- | --- |
| SRC-SGLANG [v0.4.4](https://github.com/sgl-project/sglang/releases/tag/v0.4.4) / [PyPI](https://pypi.org/pypi/sglang/0.4.4/json) | 03-13 09:50:20Z 包先到（BJT 03-13 17:50），正式 Release 18:21:23Z（BJT 03-14 02:21）。 | [v0.4.3.post3→v0.4.4](https://github.com/sgl-project/sglang/compare/v0.4.3.post3...v0.4.4.patch) 149 patches 的相关标题已看：FlashInfer MLA + NextN [#4218](https://github.com/sgl-project/sglang/pull/4218)、修 nextn MLA 测试 [#4237](https://github.com/sgl-project/sglang/pull/4237)；机制要从实际 draft/verify/分页 metadata 及限定测试切开。#3643 prefix cache 在 W08 同机制，不能为 stable 再计；fast decode #3987 被 #4008 回退，但其后另有修订 #4012，须看最终 tag 的生效分支，不能把首次回退或发布文案当完整结果。FlashMLA 和 FlashInfer MLA 不混作同一后端。 |
| SRC-FLASHINFER [v0.2.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.3) / [PyPI](https://pypi.org/pypi/flashinfer-python/0.2.3/json) | Release 03-11 02:22:25Z（BJT 03-11 10:22）；包 06:38:51Z。 | [#869](https://github.com/flashinfer-ai/flashinfer/pull/869.diff) 是 Hopper prefill 的 per-head 量化，不是通用 FP8 KV。[#912](https://github.com/flashinfer-ai/flashinfer/pull/912) 已进入该稳定发行：取消若干抽样接口的 `success`，uniform tensor 改为可选 `torch.Generator`，调用方的回退/重放责任随之实际改变。二者在同一个稳定发行家族里分开审。#928 是更窄的 CUDA 符号兼容变化，不证明任意工具链。 |
| SRC-MEGATRON-LM [Core 0.11.0 tag](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.11.0/CHANGELOG.md) / [PyPI](https://pypi.org/pypi/megatron-core/0.11.0/json) | 包 03-14 21:15:28Z（BJT 03-15 05:15），同名 GitHub Release 05-07 才建。 | [tag 的 DDP 源码](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.11.0/megatron/core/distributed/distributed_data_parallel.py#L148-L259) 对 `average_in_collective` 及 dense/expert bucket 区分梯度缩放。从 W08 的双 rank generator 进到两个归约域如何保物理梯度单位；要与 0.10 和 0.11 rc0 的实际 `buffer` 消费做差分，不把 W08 折叠重算。Changelog 反侧：dense+MoE 的某 PP rank 无 expert params 时有 hang 已知限制，MTP TP/PP 是后续，不分别当已交付。 |
| SRC-MCP [1.4.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.4.0) 与 [1.4.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.4.1) | 03-13 13:46:08Z、03-14 09:51:12Z；包分别 13:49:47Z、09:52:13Z。 | [1.3.0→1.4.0](https://github.com/modelcontextprotocol/python-sdk/compare/v1.3.0...v1.4.0.patch) 与 [1.4.0→1.4.1](https://github.com/modelcontextprotocol/python-sdk/compare/v1.4.0...v1.4.1.patch) 的确有新的可选 WebSocket client transport，`websocket_client` 使用 `mcp` 子协议，并与消息流生命周期交接。下一天实际回退 `MessageFrame` 重构并保留 websocket；要限于应用适配/消息容器，不将回退解释为权限、取消、事务回滚或新 spec，也不重报 W08 callbacks。待读两版依赖、同协议正/反测试和回退对适配者的具体影响。 |
| SRC-NCCL [2.26.2](https://github.com/NVIDIA/nccl/releases/tag/v2.26.2-1) / [官方 release notes](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2262/release-notes/rel_2-26-2.html) / [PyPI](https://pypi.org/pypi/nvidia-nccl-cu12/2.26.2/json) | Release 03-12 20:46:21Z（BJT 03-13 04:46），包 03-13 00:29:55Z；文档 03-13 标记。 | 候选是同设备多 communicator 的启动顺序合同：可选择开启隐式顺序，并有 host launch race 的独立诊断开关。顺序须仍跨 ranks 一致，不宣称库自动修正程序、解除 collective 语义或可避免所有死锁。用冻结版实际机制/环境变量说明核启动有序与是否真的并行，区分 QoS traffic class、日志/abort 与吞吐。 |
| SRC-AI2 [OLMo 2 32B](https://allenai.org/blog/olmo2-32B) / [发行日](https://docs.allenai.org/release_notes/olmo-release-notes/index.html) | Ai2 明确 03-13，未找到与七份 Daily 的已审同事件。 | 四路 anneal/soup 是 13B 和 32B 共用（3 路同 100B 数据不同顺序、1 路 300B），不是本周 32B 首创。只留可跟读的 32B 中间/RL 制品与异步写入的实证成本。训练吞吐/跨模型榜不归给某个单因子。 |

代表排除：Mistral Small 3.1 是 [03-17](https://docs.mistral.ai/resources/release-notes/2025-03-17-mistral-small-3-1-release)，ERNIE 4.5/X1 是 03-16；Gemma 3 与 OpenAI Agents SDK 同窗已有日报证据；Sakana 的 [Blog 03-12/13 列表](https://sakana.ai/blog/) 是 AI Scientist 论文验收事件，暂缓主题，不展开工作流。旧稿中的攻击论文不提取操作方法，Kubernetes 具名修正也不复现漏洞。

主执行者独立首批准入（对话回传）：NCCL 正式 notes L121–129 的 opt-in / default-on / separate QoS，批准深审且不授全局 order/parallelism；SGLang 核 exact release #4218/#4237，只审新增 MLA NextN；FlashInfer 要同时深审 #869/#912；MCP 核 #179/#282、仅容器返修非协议；Ai2 四路非首创，用 32B 资产与实际写入成本；Megatron 为条件准入，须核实际 cp311 wheel/tag 与归约消费。该记录不等 §6 最终审阅。

## 独立周源查漏已到的位置

- [BFL Research](https://bfl.ai/research) 现存技术目录第一条为 2025-05-29 Kontext，另有 [01-16 Pro Finetuning](https://bfl.ai/blog/25-01-16-finetuning) 夹住窗口；两公开入口的有限边界，不证明所有机构文档不存在。[World Labs](https://www.worldlabs.ai/blog) 历史相邻现存的 2024-12-02 → 2025-09-16。AMI [Updates](https://amilabs.xyz/updates) 2026 成立，历史不适用；[Connectionism](https://thinkingmachines.ai/blog/) 的所见目录最早 2025-09-10，不足以从全机构断言零个发现。
- [SSI Updates](https://ssi.inc/updates) 和 [Mind Lab](https://macaron.im/mindlab) 当前 HTML 可读，目标日期字段未命中，仍需原文历史上下界。PI 首页 HTTP 429；Reflection Blog、Recursive Updates、EverMind 当前尝试超时，未以这些响应记零；只按正当官方资料等可用入口恢复，不绕过。
- [Prime](https://www.primeintellect.ai/blog) 当前首屏未抽到 2025-03 的日期边界；继续查官方 archive/组织周级事件。[Sand Research](https://sand.ai/research/) MAGI-1/MagiAttention 当页的最早技术卡均 2025-04-21（不是其他 2026 的 03 月卡），待以注册仓入口核补边界。[METR 03-11 原文](https://metr.org/blog/2025-03-11-good-for-ai-to-reason-legibly-and-faithfully/) 已从语言译名路由识别：作者区分可读性与对实际决策过程的忠实性，讨论监控用途，不发布可用于本周新候选的对照实证。Cohere 原 [Command A 发布](https://cohere.com/blog/command-a) 已可读，作为旧稿具名表外项，下一位继续核当时模型卡与后续技术报告的先后和实际设计差，不把产品排名写成模型机制。Ai2/Mistral/Sakana 已到具名原件，继续补各自来源停止范围。
- 此启动记录不替代正文和最终 §6。分批取证、归并与 Books 处置看本目录其他文件。
