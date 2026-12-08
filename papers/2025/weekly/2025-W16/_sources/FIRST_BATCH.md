# W16 首批准入送审

窗口为北京时间 2025-04-13～04-19，04-20 汇编。已沿 [START](START.md) 回读七份 Daily 的 §2/§5/§6、确认完成和原日级独立通过；未重抓日源。旧稿 `2040758` 的分类、04-14～04-20 窗口和评分不继承。下表是实际送审的作者建议；后到独立准入另记，不改初筛证据。

## 拟准入

| 家族／事件 | 首轮已核证据 | 独立校准所需边界 |
| --- | --- | --- |
| DeepSpeed v0.16.6 / v0.16.7 | [v0.16.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.6)、[#7154 diff](https://github.com/deepspeedai/DeepSpeed/pull/7154.diff) 的 `compile/backend.py` 有注册 pass、按 global step 消费排期的实际路径，以及 ZeRO 编译扩展；[v0.16.7](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.7)、[#7225 diff](https://github.com/deepspeedai/DeepSpeed/pull/7225.diff)、[#7227 diff](https://github.com/deepspeedai/DeepSpeed/pull/7227.diff) 区分无 optimizer 与没有 contiguous gradient buffer 的守卫。发包和 Release 时钟见 START。 | 只审图/训练状态谁可拥有、运行期如何选择 pass 以及缺可选状态时的限制。不要将 #7115 的局部 async all-reduce 当 DeepCompile 同机制，或从 `async_op=True` 推整个训练步重叠；同 diff 明确有 `handle.wait()`。Ch41 有 v0.18.0 的另一个形状边界，不能替早版。 |
| Prime INTELLECT-2，04-15 启动公告 | [同期 Prime-RL 段落](https://www.primeintellect.ai/blog/intellect-2)明确拆开 rollout workers 与 GRPO learners，并在训练更新后向 rollout 端刷新 policy；异步对照段明确是 DeepScaleR 条件，不是 INTELLECT-2 正式模型的完整评估。 | 只审训练接口、版本落后与发布协议。不能从厂商叙述推通信成本为零、异构全支持或泛化安全；不读或转述绕过细节。05-11 [模型权重发布](https://www.primeintellect.ai/blog/intellect-2-release)窗外，不作为本周交付。 |
| SGLang 0.4.5.post1，04-16 | [0.4.5](https://pypi.org/pypi/sglang/0.4.5/json) 与 [0.4.5.post1](https://pypi.org/pypi/sglang/0.4.5.post1/json) 的 wheel 已做 SHA 校验与 `sglang/` 路径逐字节对比；见下面确版定位。 | 只审旧版单 `conn.py` 到 P/D scheduler 消费 base 角色并把 Mooncake 置于后端目录的交付差额。不采 P/D 或 Mooncake 首创，不从接口存在推多后端均可用、更高速或故障恢复已闭合。 |
| Ai2 DataDecide，04-15 官方发布 | [作者 04-15 公告](https://allenai.org/blog/datadecide)与 [arXiv v1 身份](https://arxiv.org/abs/2504.11393v1)分开；25 种语料、14 种模型尺度的配对实验，以小规模语料排序预测目标规模排序。摘要的八组 scaling 方法未打破同预算的单尺度基线是具体反侧。 | 只审语料决策需要给定目标、预算与读出指标；结论限作者到 1B 的实验及可比设置，连续似然测量不是通用准确率或任意大尺度选数规则。早刊的训练数据工件与论文公告时钟后续分开核；不改日报。 |

### SGLang 确版定位

从 PyPI JSON 选 wheel 读入内存，核 `digests.sha256`，用 zip 路径/字节而非 mtime 比较。未安装或执行。

| 历史包 | Wheel UTC | 实得 SHA-256 |
| --- | --- | --- |
| 0.4.5 | 2025-04-07T07:35:19.964435Z | `126391f156ea4df0a0b6158c52af134e853a968be7f537b2186a7a4caf93efd8` |
| 0.4.5.post1 | 2025-04-16T06:00:28.659671Z | `c9eca036f0e0988b37ac115907d11ff85debc1eb822b6429fb14bc9f49b440ce` |

117 个 `sglang/` 路径字节有变（含增删），没有将目录全量算贡献。具名：0.4.5 的 `srt/disaggregation/conn.py` 已有 `KVManager/Sender/Receiver` 与 preload/handshake；post1 迁移至 `base/conn.py` 的 `BaseKVManager/Sender/Receiver/BootstrapServer`，以及 `mooncake/conn.py`、`mooncake/transfer_engine.py`，且 `decode.py` 直接以 base receiver 类型持有 preallocation 请求。原 [04-07 发版讨论](https://github.com/sgl-project/sglang/discussions/5119)已公告 P/D，不能把本窗后端接口改造写成首发。

## 代表排除与待核

- [vLLM v0.8.4 的已审注意力差额](../../../04/15/README.md#vllm-v084)已独立验收和写入 Ch50。04-15 北京时的 PyPI 同版不再重复入选；只有确版中未被该日审过且改变原判断的具名差额另核。
- [SGLang 0.4.5](https://github.com/sgl-project/sglang/discussions/5119)的早期 EAGLE3/FA3/P/D 初发不倒填；post2 在后窗，不混包。
- [Megatron Core **v**0.12.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/v0.12.0rc3)实为官方 Releases 第 5 页的 RC 标签，发布 `2025-04-15T19:50:49Z`（北京 04-16）。不要误用 `core_v0.12.0rc3` 的孤立 tag 时间或 05 月正式版。当前仅锁 RC 身份，下一步以 rc2→rc3 的实际产物差分筛。
- [Transformers 4.51.3](https://github.com/huggingface/transformers/releases/tag/v4.51.3) Release 页面 `2025-04-14T15:51:52Z` 与同日 PyPI 各自成立。官方说非惯例地夹带 GLM-4，分开 [04-15 Daily 已处理的模型发布](../../../04/15/README.md)与未证明同一的库兼容差额，需 #37388 的具体 adapter 路径后判。
- [METR 04-16 初评](https://metr.org/evaluations/openai-o3-report/)与 [04-17 Daily 的官方正文时钟缺口](../../../04/17/README.md#5-缺口与下一步)不同。候选仅定点考虑更新后的测量人口与早期 checkpoint 不等正式版的防御/方法学边界。不能用独立早期评估给 OpenAI 同文定发布时间；不抓取高风险任务执行细节。待与后续报告和已验收记录核重叠后再送审。
- Sand.ai MAGI-1 与 MagiAttention 的 [项目首发](https://github.com/SandAI-org/MAGI-1)及[官方博客日期](https://github.com/SandAI-org/MagiAttention/blob/main/docs/source/blog/magi_attn.md)是 04-21，窗口外。Sakana 至少 [04-08 AI Scientist v2](https://pub.sakana.ai/ai-scientist-v2/paper/paper.pdf)窗外，不扩到暂停的 AI for Science。只做技术日期定界，不采用风险内容。

## 实际首批准入

2026-12-08 10:56 北京时间，主协调（非 W16 作者）在当前会话明确通过上列四项，发生在正式逐项审阅前。其实际复核边界：

- DeepSpeed：读 0.16.6 注册表和 `global_steps ==` 排期项；0.16.7 #7225 的实际断言拒 `DeepSpeedZeRoOffload` 这一具体表征，不外推至一切无 optimizer 组合；#7227 同时检查 hasattr 与 non-None。#7115 的 async/wait 不算整步重叠。
- SGLang：确认双 wheel SHA 和 post1 decode 的入口、持有类型及构造（L31/L57/L125–139）；只采用消费抽象这一差额，不展开后端、握手及 TP 假设。
- DataDecide：exact-v1 同预算比较的八法未超该实验单规模 frontier；连续 likelihood 是预测信号，不是下游 accuracy 目标。
- Prime：4-step 是 DeepScaleR 对照，不是 INTELLECT-2 成品，不支持普遍有效或全重叠。

RC/HF 留待 exact 差分；METR 只准定点核此测量人群和方法，先与当年 Daily 去重，不读高风险任务。此处不是整周、Books 或其写后验收。
