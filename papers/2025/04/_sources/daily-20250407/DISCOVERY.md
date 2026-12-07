# 04-07 Daily：首批准入校准

报告日 2025-04-07；只覆盖北京时间 2025-04-06，自 `2025-04-05T16:00Z`（含）至 `2025-04-06T16:00Z`（不含）。本日作者重新加载 AGENTS、Prompt、研究/来源/报告合同、ROADMAP 和 3–4 月恢复游标。只查当日及直接决定归属的原件，不用 Catchup，不跑 Weekly，不请求混元。

## 周末公告

实际重读 [2025 版 arXiv 公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)。北京 04-06 对应纽约 EDT 周六 04-05 12:00 至周日 04-06 12:00；周六无公告，周日 20:00 已是北京 04-07 08:00。前一常规批次是纽约周四 20:00（北京 04-04 08:00），所以本窗没有常规 New/Cross/Replacement 公告。不扫描相邻榜，也不从周末提交日或周一榜推导本日论文发布。这个停点不适用于 arXiv 以外的官方发布。

## 拟入选：三条发布、三个家族

| 原始事件 | 日期原件与家族归并 | 贡献准入与拟核边界 |
| --- | --- | --- |
| [AI at Meta：Llama 4 Scout / Maverick](https://www.linkedin.com/posts/aiatmeta_today-is-the-start-of-a-new-era-of-natively-activity-7314365947975217152-bDKM) | [上一日独立交接](../../06/README.md#5-缺口与下一步)绑定原 HTML `SocialMediaPosting.datePublished=2025-04-05T19:18:56.322Z`、`author.name=AI at Meta`，即北京 04-06 03:18:56.322。本次正文复读确认正式介绍 Scout/Maverick 与官方细节链接；直接取 HTML 再请求返回 429，不重试绕过，使用交接中已实际核验字段。另重取 [英文历史实页](https://web.archive.org/web/20250405185132id_/https://ai.meta.com/blog/llama-4-multimodal-intelligence/) 191,239 bytes 作同族正文；该捕获只给可见上界，此日报认定的是本窗官发而非英文原文此前不存在。英、西、社媒、卡与配套证据不拆计；Behemoth 是未发的教师预告。 | **拟 3+2+2=7，校准后深入。** 激活计算不等权重驻留；同为 17B active 的 Scout/Maverick 有不同总量和上下文上限。原文给 Maverick 交错 dense/MoE、每 token 共享 expert 加一个 routed expert，以及 early fusion；Scout 的位置处理和注意力范围需精确配置复核，不能拿额定 10M、码 NLL 或单卡 INT4 装载宣称服务 SLO。拟看 Ch21 路由与驻留、Ch22 注意力/上下文、Ch23 表示责任，后续仅对实际差额做 Books 判断。 |
| [vLLM v0.8.3](https://github.com/vllm-project/vllm/releases/tag/v0.8.3) | 正式页 `relative-time=2025-04-06T04:11:42Z`（北京 12:11:42），[PyPI 首个文件](https://pypi.org/pypi/vllm/0.8.3/json) 06:47:12.378621Z。 [rc1 原发布](https://github.com/vllm-project/vllm/releases/tag/v0.8.3rc1) 为 04-05 19:46:14Z（北京 04-06 03:46:14），不是页中目标提交时间。rc1 已列 MooncakeStore #12957 和 MLA 修复 #15492；正式版增加 Llama 4 V1-only 支持说明（#16104 未见于 rc1 notes）。只算 vLLM 一个发布家族；Llama 4 兼容性不另计家族。 | **拟 2+2+2=6，具名运行时/正确性部分定点加深。** 从单一 KV 分配与交接扩展到 V1 hybrid allocator 的窗口注意力（#14097）和具名 XpYd 交接（#12957），不假设两个功能可同时启用。#15492 明示 FA2 + MLA + chunked prefill 曾产生错误结果，必须核实际正确性边界，不从一句变更标题宣布所有 backend 已正确。后续比较 exact tag、实现与已知限制/费用，Ch50/55 候选归属，不扫全 release 260 commits。 |
| [Transformers v4.51.0](https://github.com/huggingface/transformers/releases/tag/v4.51.0) | Release `relative-time=2025-04-05T20:07:09Z`（北京 04-06 04:07:09）；[PyPI 首个文件](https://pypi.org/pypi/transformers/4.51.0/json) 为 20:08:47.475628Z。 [v4.51.1](https://github.com/huggingface/transformers/releases/tag/v4.51.1) 04-08，窗外。以正式 Release 为事件，不把 3 月 PR 或 Qwen3 代码兼容当本日模型首发。 | **拟 2+2+2=6，正确性定点深入。** [#37014](https://github.com/huggingface/transformers/pull/37014) 显示原按末尾数字识别层，会把视觉塔与生成 decoder 混在同一静态 KV 设备映射。已点核 [v4.50.3](https://github.com/huggingface/transformers/blob/v4.50.3/src/transformers/generation/utils.py) 与 [v4.51.0](https://github.com/huggingface/transformers/blob/v4.51.0/src/transformers/generation/utils.py) 的 `_get_layer_device_map_for_cache_init` 是否实际有 `get_decoder()`，后者确有。校准后核无 `get_decoder()` 时的旧分支、实际调用范围和 offload/映射成本；Ch45/Ch23 定点比较。另查 [#36991](https://github.com/huggingface/transformers/pull/36991) 的防御性加载差额只到指定调用点，旧 tag 已有 RNG 限定对象作用域，不声称本版首次提供训练恢复或全部安全；[#36828](https://github.com/huggingface/transformers/pull/36828) 只增 safetensors FP8 dtype 解码映射及未知类型报错，不是 FP8 kernel 收益。 |

## 代表排除和限域

- [NVIDIA 配套官文](https://developer.nvidia.com/blog/nvidia-accelerates-inference-on-meta-llama-4-scout-and-maverick/)实际发布字段 `2025-04-06T02:18:34Z`（北京 10:18:34），确在本窗，触发 `SRC-TENSORRT-LLM` 定点检查。官文给 Scout FP8 Blackwell 与 H200 的图示吞吐，但未给可复查的配对负载、精度对照、SLO 与精确软件版本，不能把倍率归给部署机制。NIM 试用不等稳定 release；当前未准入独立技术家族，若找到同窗精确产物和差额再定点改判。
- [llama.cpp #12767](https://github.com/ggml-org/llama.cpp/pull/12767)的本窗事件是合入 `2025-04-05T16:04:04Z`（北京 00:04:04），提案首公开在前一窗，去重只认合入身份。不复录设备跑分为框架收益；精确 patch 仍是旧 Vulkan DP4A warp tile 和预热调整。同一 PR 的结果随设备不同，不是早先 [#12722](https://github.com/ggml-org/llama.cpp/pull/12722) 的 NaN 正确性修复，也未见可独立采用的长期增量。触发 `SRC-LLAMA-CPP` 仅此临界合入和 Llama 4 具名兼容线，不扫全事件。
- [Behemoth 同次说明](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)明确是仍在训练的预告；不当已发布 checkpoint。官方自己把 Maverick Arena 数字限定为实验 chat 版，不借它给可下载版本做质量签证。
- [Meta 防护工具官发](https://ai.meta.com/blog/ai-defenders-program-llama-protection-tools)与 [HF 配套页](https://huggingface.co/blog/llama-guard-4)均标 04-29；本次英文原文只谈既有防护入口，不将后续 Llama Guard 4/Prompt Guard 2 或许可证有效日算本日发布。仅防御性身份判断。
- [Google 在 ICASSP 的官方活动页](https://research.google/conferences-and-events/google-at-icassp-2025/)给 04-06～11 的会议安排，不是 04-06 一揽子论文首公开证据。仅此窗口/主题线索处理，不扩展为整会扫描。

## 交给非作者

请先校准：北京周末没有常规 arXiv 批次；Meta 以 LinkedIn 官发入窗但不强改 04-06 英文首发判断；vLLM rc1/正式版同族、模型与运行时发布各自有贡献；NVIDIA 吞吐、Vulkan 局部调参和 Behemoth 保代表排除。续补一项 Transformers v4.51.0，凭静态 KV 映射正确性差额进入，非重复收录同一个模型。上述三项仍是拟入选，未开始受影响核心的正式审阅，不开 Books PRE；其余日源可继续独立发现。分项反馈只重开受影响材料。
