# 08-24 Daily 首批准入校准

- 唯一作者初判，2026-11-22 21:20 +08:00；只覆盖 2025-08-23 BJT（`[2025-08-22T16:00Z, 2025-08-23T16:00Z)`）。待主会话独立核验；本页不是独立复核签收。
- 本日纳入 Books 判断；只写本日目录。不得访问或绕过 SRC-TENCENT-HUNYUAN 停点，不用 Catchup。

| 初判 | 正本、日期与改变的判断 | 请独立校准 |
| --- | --- | --- |
| 拟入选，[llama.cpp #15524](https://github.com/ggml-org/llama.cpp/pull/15524#issue-3348111826) | 首条 PR 说明的 `relative-time=2025-08-23T11:55:32Z`（BJT 19:55:32）；从依赖 cooperative-matrix 路径改为在支持 subgroup ballot 的非 coopmat GPU 上也复用 MoE `MUL_MAT_ID` 索引优化，改变低能力设备是否能采用该执行路径。窗内是提案及作者测试，不把窗外合并改称窗内 release。拟 2+1+2=5，标准审阅。 | 核实际约束变化，而非照抄速度倍数；首帖有编辑标记，区分窗内证据与后续修正。 |
| 代表排除，[b6252 CI / #15393](https://github.com/ggml-org/llama.cpp/actions/runs/17172357629) | 作者项目构建记录显示 Vulkan 补 `ggml_mean` 算子，算子覆盖本身不证明新的归约分解、适用边界或端侧取舍；CI 产物不当正式公开 release。 | 与同批的 subgroup 优化区分；不能用「都是小 PR」一刀切。 |
| 日期排除，[llama.cpp b6258](https://github.com/ggml-org/llama.cpp/releases/tag/b6258) | release `relative-time=2025-08-23T18:46:39Z`，BJT 08-24 02:46:39，不在窗内；不搬到本日、不重审别日。 | 检查 UTC/BJT 日期倒置，不能把 tag 所在 UTC 日当目标日。 |
| 入口边界，[arXiv 2025 版规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) | 周四 20:00 EDT → 08-22 BJT 08:00，周日 20:00 EDT → 08-25 BJT 08:00；08-23 BJT 不含常规批次。分日列表 HTTP 400 不是空公告；DataCite 窗内发号登记为零只作旁证；后续独立记录两侧具名正控、例外和缺口。 | 不据提交日期列候选、不扩大两侧扫描、不替非 arXiv 来源。 |

## 已收到的首批独立反馈

主会话读取 #15524 首帖与后续合并、b6258、#15393 CI：接受 #15524 的窗内公开提案进入标准审阅，差额仅为 `MUL_MAT_ID` 可选 subgroup 路径不必同时依赖 cooperative matrix；不采通用加速。须按日期切分已编辑首帖、后续完整 subgroup/size 门槛及 b6264。#15393 仅扶正为窄算子兼容事实，非新并行机制或独立 release；确认 b6258 归 08-24 BJT，排除。本反馈不延伸到 arXiv 覆盖、其余来源、后续证据或 Books，也不是整日报独立通过。

首批校准提交后尝试通过 Codex 线程工具通知主会话，工具拒绝向当前任务的 native ancestor 发送；上面的独立反馈随后从本会话收到。首批之外的来源扫描不等待整日复核。

## 已收到的两处 Books 独立反馈

主会话已独立实读四份精确 patch 与 Ch49/Ch51，准写两处窄差额并由主会话写。#15524 精确初始 patch 在 shader flags/选路区分 coopmat 与 subgroup；不推论能力记录不足也能运行，已编辑首帖速度不系于初始版本。#15494 精确 patch 支持可选 analysis 包络与 final payload schema；tools 非空的另分支可能替换 grammar，不采通用组合。#15526 不能因为只是一份 proposal 或后续才合并就排除；须据实际上游能力、开关范围和未给新的对照/机制来判断，已改列在 [SOURCES](SOURCES.md#实际触发src-llama-cpp)。此反馈不等于整日报 DAY、任一 Books 实际落盘或 POST。
