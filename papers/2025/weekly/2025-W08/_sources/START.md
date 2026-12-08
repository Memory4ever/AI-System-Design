# 2025-W08：复用依据与增量停点

北京时间 2025-02-16～2025-02-22；汇编日 02-23。2026-12-08 检查。本文件是续跑入口，不是本周候选、完整来源覆盖或独立验收。

## 可复用的日级证据

| 已验收 Daily | 原始窗口（北京时间） |
| --- | --- |
| [02-17](../../../02/17/README.md) | 02-16 |
| [02-18](../../../02/18/README.md) | 02-17 |
| [02-19](../../../02/19/README.md) | 02-18 |
| [02-20](../../../02/20/README.md) | 02-19 |
| [02-21](../../../02/21/README.md) | 02-20 |
| [02-22](../../../02/22/README.md) | 02-21 |
| [02-23](../../../02/23/README.md) | 02-22 |

七条路径、原窗、完成状态及 §6 通过均已核对。此登记不改日级候选。原稿 `git show 2040758:papers/2025/weekly/2025-W08/README.md` 只用于具名查漏：其提交日期、旧评分和完成声明不能移植。已确认 Qwen2.5-VL 技报、MLGym、LoRA Knowledge Capacity、S*、Magma、Multimodal Mamba、Craw4LLM、Selective QA、SafeRoute、RelaCtrl、LongPO、LongWriter-V、Autellix、Thinking Preference Optimization、LServe、From RAG to Memory、LoRAM、Text2World、HeadInfer、MUDDFormer 的身份证据已在对应 Daily §3。MMTEB 在 02-21 的 §5 是未决线索，不作已审复用。其余逐主题/原证差额待筛；不把当前 grep 未命中当作对未见条目的准入结论。

## 工程分发范围和首批待独立校准的线索

在公开 PyPI 版本 JSON 的 `releases` 取各非空文件版本最早 `upload_time_iso_8601`，换为北京时间；以下是分发而非 GitHub 发布/论文日期。有具名入窗信号的才展开该版本。

| 注册来源 | 当前已核的窗内分发和实际 Release 线索 |
| --- | --- |
| SRC-DEEPSPEED | [包分发](https://pypi.org/pypi/deepspeed/json) 02-20 的 0.16.4。[Release](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.4)变更说明有 #6963 NVMe optimizer offload 观测、#6974 不再假定 padding 仅最后 rank；优先核哪项真正改变排障或分片正确性，并保留该版 CUDA/Blackwell 兼容声明与吞吐证据的区别。 |
| SRC-VERL | [包分发](https://pypi.org/pypi/verl/json) 02-16 的 0.2、02-17 的 0.2.0.post1、02-21 的 0.2.0.post2。[v0.2 Release](https://github.com/verl-project/verl/releases/tag/v0.2) 标注 02-15 15:18，直接核原时区和 PyPI 的分发才可确定各事件日期；不混写。核心说明有 FSDP checkpoint manager、各 role 的 token 预算、packing/动态 batch/sequence parallel 和 vLLM 0.7+ preview，需核 post1/post2 的真实差别。不会把所支持的算法名当理论首创，不采公开受限内容或把数个 rollout 数字混作全链收益。 |
| SRC-VLLM | [包分发](https://pypi.org/pypi/vllm/json) 02-21 的 0.7.3 与 [02-22 Daily 证据](../../../02/22/README.md#vllm-v073)同家族、同本窗发布；已有并行部分 prefill、限 DeepSeek/k=1 的 MTP 分支审阅，不再计入候选。 |
| SRC-SGLANG | [包分发](https://pypi.org/pypi/sglang/json) 02-17 的 0.4.3.post1、02-18 的 0.4.3.post2，已经发现分发，本轮仍须核相邻官方 diff/artifacts，不从具体版本名断定机制。 |
| SRC-TRITON-LANGUAGE | [包分发](https://pypi.org/pypi/triton/json)在 02-16 至 04-26 的非空版本只见 04-10 的 3.3.0；待加相邻边界与官方发布渠道，不以分发独证编译器全目录。 |
| SRC-FLASHINFER | [包分发](https://pypi.org/pypi/flashinfer-python/json) 02-19 的 0.2.1.post2；[同版 Release](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.1.post2)显示 02-17 18:05，并列 #844 SM80 MLA decode、#847 RoPE 修正、#854 caller-owned output buffers、#863 MLA dynamic split-k。#808 紧随 #864 回退，不能当最终版生效的变更。先核正确性和布局/分配实际边界，不整页采入或从发布版推 benchmark。 |
| SRC-NCCL | [正式包分发](https://pypi.org/pypi/nvidia-nccl-cu12/json)的此次多周范围首条是 03-13 的 2.26.2；仍需 W08 官方发布说明及相邻版本，不把分发当整源。 |
| SRC-HF-TRANSFORMERS | [分发](https://pypi.org/pypi/transformers/json) 02-17 的 4.49.0；[Release](https://github.com/huggingface/transformers/releases/tag/v4.49.0)的模型接入名单本身不准入。定点留意机制变化、兼容、纠错，不重列 Qwen2.5-VL 技报。 |
| SRC-RAY | [分发](https://pypi.org/pypi/ray/json)多周范围最早 02-28 的 2.43.0；W08 仍待官方 release 索引和最早支持证据。 |
| SRC-MCP | [包分发](https://pypi.org/pypi/mcp/json) 02-21 的 1.3.0；[GitHub 历史 Release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.3.0) 原展示为 02-20 21:44。核心变化是 SDK 同时引入服务 lifespan、并发处理与会话取消；用户业务回滚、已完成外部 effect 和取消 task 不等同，需精确文件确认，候选并非新 MCP spec。 |

表外 [当年 Grok 3 Beta 公告](https://x.ai/news/grok-3)现在由官网跳到原日期页，显 02-19、强调早期 preview/rollout 与测试时计算；尚无足以把闭源收益归因到某个训练/编排实现的证据，不复述跨模型营销排名。Google 的 AI co-scientist 按项目守住 AI for Science 暂缓范围。不访问暂停源、不用 Catchup。

恢复：给 W08 周级机构与剩余工程组补上实际停止位置；独立校准 verl 角色预算和 MCP lifecycle/cancellation 等拟入、以及新模型清单和该范围排除。然后对眼前确版/反证审阅，核真实 owner，不改原日报日期，不将无写入授权当作 Books 处置。此处记录不等 §6。
