# W16：复用入口与具名发行查漏

北京时间 2025-04-13～04-19、周日 04-20 汇编。已逐份核对 [04-14](../../../04/14/README.md)、[04-15](../../../04/15/README.md)、[04-16](../../../04/16/README.md)、[04-17](../../../04/17/README.md)、[04-18](../../../04/18/README.md)、[04-19](../../../04/19/README.md)、[04-20](../../../04/20/README.md) 的路径、标题、前日窗口、§6 通过及完成状态。此处只保存起点，不替代逐源复用、首批准入、证据或整周验收。

`2040758` 旧周稿用 04-14～04-20。日期、候选评分和旧结论不能继承。几个代表旧稿已被报过的事件：[04-15 vLLM](../../../04/15/README.md#vllm-v084)已复核注意力正确性和 Ch50 实稿；[04-16 Preparedness v2](../../../04/16/README.md#openai-preparedness-framework-v2)已有版本治理证据；[04-19 MIRAS](../../../04/19/README.md#395-miras-v1)已对读四轴与原表。04-17 Daily 隔离 OpenAI RSS 预告与实际技术正文；按窗口去重，先看 04-18 独立分流，不取预告时刻覆盖原日报。未重跑 Daily。

| 来源 | 已取入口、实际日期及下一步 |
| --- | --- |
| vLLM | [v0.8.4 正式 Release](https://github.com/vllm-project/vllm/releases/tag/v0.8.4)所载注意力差额已经由 04-15 Daily 处理；[0.8.4 PyPI](https://pypi.org/pypi/vllm/0.8.4/json)最早实际 wheel `2025-04-15T00:30:02.293100Z`（北京时间 04-15），不为同核心再次申报。待核未处理的同版具名设计差额。 |
| DeepSpeed | [v0.16.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.6) GitHub `04-17T00:44:03Z`，包 `04-16T05:59:50.676688Z`；[v0.16.7](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.7) GitHub `04-18T15:36:24Z`，包 `04-18T15:37:44.929509Z`，均本周。确版 release 有 DeepCompile 引入、TP 异步归约以及无 optimizer 和梯度缓冲的后续守卫；只视为具名初筛，进一步核实现和已覆盖范围，不从 PR 标题推可重叠性或总体性能。 |
| Megatron-LM | [0.12.0rc3 PyPI](https://pypi.org/pypi/megatron-core/0.12.0rc3/json)首 wheel `04-15T19:49:32.973001Z`（北京时间 04-16），[正式目录第 5 页](https://github.com/NVIDIA/Megatron-LM/releases?page=5) rc3 卡 `04-15T19:50:49Z`；与 rc2、已验 Daily 的具名主线机制比实际差额后再判，不按件数凑候选。 |
| SGLang / Transformers | [0.4.5.post1](https://pypi.org/pypi/sglang/0.4.5.post1/json)实际 04-16 BJT，post2 首包在 W17；[Transformers 4.51.3](https://pypi.org/pypi/transformers/4.51.3/json) `04-14T08:13:43.023193Z`。待核确版差分、已审变化及发布页，不能借制品名推出机制。 |

恢复：读七份 Daily 的 §2/§5 与触发范围、正式周源入口、旧稿具名缺口；分批首批准入后审阅，不能把这份初始证据计作报告完成。不恢复暂停来源，不使用 Catchup，不改候选旧日期。
