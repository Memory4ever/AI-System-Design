# 2025-03-28 Daily：第二批准入提案

只复核本批的具体日期、完整题摘/发行原件、增量闸、以下代表排除；不重做第一批或签整日。New 事件下列精确 v1 均由 [03-27 CS 原榜](DISCOVERY.md#官方原榜)定位，UTC 时间只标提交。

| 原榜 / 精确版本 | v1 提交 UTC | 实际候选增量和作者拟分 |
| --- | --- | --- |
| #41 [Adaptive Orchestration v1](https://arxiv.org/abs/2503.20074v1) | 03-25 21:20:11 | 单一加速器优化无法应对容量短缺；在异构加速器间以实时成本、容量切换状态，检验 Stable Diffusion 实际压测是否用匹配的 SLO 与故障/短缺负载。2+2+2=6。不是 v2（在 03-27 17:16Z 提交）。 |
| #121 [Unconditional Priors Matter v1](https://arxiv.org/abs/2503.20240v1) | 03-26 05:11:38 | CFG 的无条件一支在少 dropout 的微调中可能劣化；只替换这一支，不替换条件模型，实际比较微调前/其他模型的先验；需核噪声参数化、额外算力与失败反侧。2+2+2=6。 |
| #137 [ViLBench v1](https://arxiv.org/abs/2503.20271v1) | 03-26 06:38:31 | 同一基础 VLM 好不代表其奖励评估好；明确区分 PRM 与 ORM，观察优势依任务反转，另将 judge 质量与生成准确率分开。2+2+2=6。 |
| #167 [Dynamic Pyramid Network v1](https://arxiv.org/abs/2503.20322v1) | 03-26 08:44:11 | 先压缩图像 token 可能丢难样本语义；把逐层压缩和按样本分配池化档位组合，需核动态控制带来的质量、FLOPs 与时延差别。2+2+2=6。 |
| #186 [UB-Mesh v1](https://arxiv.org/abs/2503.20377v1) | 03-26 09:56:07 | 以训练通信局部性替代均匀 Clos 带宽，分别看层级直连、pod、统一总线、路由和故障/代价的系统约束。3+2+2=7。该 v1 独立于 05 月扩版，硬件部署、模型与模拟证据不能混。 |
| #245 [Parallel Decoding within One Sequence v1](https://arxiv.org/abs/2503.20533v1) | 03-26 13:28:57 | 对确可并行的推理分支，用一条序列的特殊掩码并行推进，不等无依赖单链可辨或投机等价；需核分支形成代价、延迟和所测推理任务。2+2+2=6。 |
| #323 [RAPM v1](https://arxiv.org/abs/2503.20744v1) | 03-26 17:29:08 | 学生兼顾相对/绝对轨迹位置而适配单卡 batch 1；要区分单卡训练可行与 4 步推理并不直接等价于 1 步算力。2+2+2=6。 |
| #324 [MATHGLANCE v1](https://arxiv.org/abs/2503.20745v1) | 03-26 17:30:41 | 几何题中推理分数混入图形感知错误；拆出对象/关系/定位读出，再用结构数据验证针对感知训练是否有益；不把感知任务集当因果证明。2+2+2=6。 |
| [OpenAI Agents SDK v0.0.7](https://github.com/openai/openai-agents-python/releases/tag/v0.0.7) | release 03-26 16:08:19Z；[PyPI](https://pypi.org/pypi/openai-agents/0.0.7/json) wheel 16:08:46.416385Z，均为 BJT 03-27 | 从 Runner 的 MCP 工具发现、刷新代价与时机，到同一版本中 `tool_choice` 复位打破反复调用约束，各是一个可核执行契约，不分拆 PR，不借后版 remote MCP、产品支持或授权机制。2+2+2=6；实际循环纠错按受影响内容深入，不凭评分降一级。 |
| #472 [Medha v2](https://arxiv.org/html/2409.17264v2) [对 v1](https://arxiv.org/html/2409.17264v1) | v2 提交 03-26 01:58:40；03-27 Replacement | Mnemosyne v1 已有 SPP/KVP/TP，~40% 的 decode-only 局部点也在先。v2 §5.3 Figs. 16–17 增加 Llama-3 70B、64 H100 的等资源 2D/3D 比较；按 §5.3 正文，混合负载中 5% 是由 Medha-SWE 缩放至 2M token 的长请求。Fig. 16 图注提到 ShareGPT4，不替代长请求来源，也不与 §5.2 的 Llama-3 8B 容量实验或新增调度基线混用。增量是混合负载端点，不重复评分。 |
| #585 [Draft Distillation v2](https://arxiv.org/html/2503.07807v2#S4) [对 v1](https://arxiv.org/html/2503.07807v1#S4) | 03-27 Replacement | v1 §4 没有 v2 Table 3 的 70B、32B 推理目标与草稿接受率实测。仅核新增 reasoning 的样本预算、acceptance 不等端到端、规模限制；不重复原全域结论或评分，不纳入其他领域的专门应用。 |

**定点上游。** [v0.0.7 tag 的 MCP docs](https://github.com/openai/openai-agents-python/blob/v0.0.7/docs/mcp.md) 实取，仅 stdio 与 HTTP/SSE；每次 run 默认 `list_tools`，可选缓存须工具列表稳定。[Agent](https://github.com/openai/openai-agents-python/blob/v0.0.7/src/agents/agent.py) 定义 `reset_tool_choice=True`，[Runner](https://github.com/openai/openai-agents-python/blob/v0.0.7/src/agents/run.py) 经 `maybe_reset_tool_choice` 处理。待正式核 [#263 当次纠错](https://github.com/openai/openai-agents-python/pull/263) 的准确条件（以及何时不 reset），不是取消 MCP 调用。

**代表排除。** #523 [MCU v1](https://arxiv.org/html/2412.04372v1)→[v2](https://arxiv.org/html/2412.04372v2)：两版比较 §3.2 图 3、§5.1 编译器与实验标题均已实读，增补图释、引用与致谢，核心 stationary weights 和端点未变；#575 [SpecInF v2](https://arxiv.org/html/2503.02550v2)→[v3](https://arxiv.org/html/2503.02550v3)：§3 机制、§5.2 Figures 4–6 原模型和离线方向已存在，Thunder→SpecInF 和用语整理本身无新对照；#640 [SynthLLM v1](https://arxiv.org/html/2503.19551v1)→[v2](https://arxiv.org/html/2503.19551v2)：§4.2 措辞整理、§5.4 Fig. 7 图例 black/blue 更正，未变拟合比较或 Table 2；#459 [BRIGHT v3](https://arxiv.org/html/2407.12883v3)→[v4](https://arxiv.org/html/2407.12883v4)：Table 5 文档暴露实验前版在先；新 App I 是 RAR-b 协议文字比较，未有同组模型、两协议实验，暂排除重要修订，抽检新 App B/F 是否实改使用条件。

**仍定点，不给结论。** #635 [Flow v1](https://arxiv.org/html/2503.19385v1)→[v2](https://arxiv.org/html/2503.19385v2) App A5 增 ESS 触发、identity fallback 和 reset；核是否改变其使用的基线或只是补说明，以及 App A2 的等边际推导是否有实质更正。#241 Wayve 原发布 03-26；当前两份 PDF 均取到但图 13 分母不同，未用现 PDF 反推在先具体数值，待固定回放。#97 ODS 作者原仓与 v1 题摘已取，但需要定位初发可见性、同模型同搜索预算的增量；不按综合成绩过闸。
