# 2025-03-28：Adrenaline / Ch55 窄写前提案

原提案仅申请评估一段；不改目录、末注、其它章节。owner `INFER-PD-DISAGGREGATION`，[Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md) 写前 SHA-256 `65179018e727b0a31dafdc41e135d7539641dab2ff4fa3355afd0e878f04b23f`。实际授权与保存见末段。

**差额。** 「从固定角色边界到 SLO-bounded Prefill Deflection」已有 Prefill→Decode 的余量借用原则；「阶段专用硬件与可改派余量」最后两段已有在 Prefill 保留 KV 副本、空闲时接手不同请求的完整 Decode。「从 P/D 到 P/D/A/F」已有固定算子池的跨池条件。Adrenaline 不是任一上述拓扑再命名：在既有 P/D 和同一请求的执行中，只将选中请求每层的 attention 交给共驻的远端 executor，Decode 保持非 attention 计算，故新增逐层同步而非角色移交时的一次 owner 切换。

**两肩。** 左直接肩为已有配对副本段的收束「它用额外驻留和持续同步换去角色切换时的大块搬运；状态落后、显存紧张或网络不能吸收增量时，宁可少复制、固定 Decode owner 或按原交接重建」及其 `SF-2024-ARXIV-2411-05555` 注记；右直接肩为 `### Precision、布局与参数身份分别验收` 及首段「阶段差异也可能进入 precision policy。统一高精度最易验证……」。新段置于左肩正文及末标记之后、右肩标题之前。不挪配对副本，不改 Precision 叙述。

**完整拟段：**

同一对 Prefill/Decode worker 也可保持请求角色不变，只把一部分请求的 **Decode Attention** 交给与 Prefill 共卡的执行器。[Adrenaline v1 §3–4](https://arxiv.org/html/2503.20552v1#S3)将这些请求的 KV 放在远端执行器，Decode 仍负责其 projection/FFN，每层发送本步 Q/K/V、等待远端 Attention 输出回到本地批次；所以这既不是拿着最新 KV 副本改派整请求，也不是固定建第三个算子池。能否回借取决于远端 HBM 容量与带宽、Prefill 首 token 的 SM 余量，以及 Decode 侧非 Attention 可承受的 batch；通信或远端 Attention 超过本地可重叠窗口会逐层停等。原作者只在单机 A100/NVLink、Llama-2 FP16 与所测请求混合上比较：低载吞吐近似，ShareGPT 的高卸载比例反退（§4.3、Fig. 15 题注），不保证跨机或尾延迟。计入 KV 驻留、通信、共驻竞争和排队后，余量不可靠时仍保原 PD 的本地 Decode Attention，不因 Prefill 表面空闲自动卸载。<!-- source-family:SF-2025-ARXIV-2503-20552 -->

**反侧和请求。** §4.3 文内把比例图错指为 Fig. 16；题注 Fig. 15 才是 ratio，Fig. 16 是 HBM。只保方向与作者比较范围，不采有歧义的 vLLM 版本标签或峰值。请非作者结合实际相邻文件核必要性、整段叙述和负载反侧。若已有等价逐层共享覆盖则处置为已有覆盖，不写段；通过也应先由主协调专授排他的这一位置。

**实际保存及独立 POST。** 独立 PRE 在 [INDEPENDENT §Adrenaline](INDEPENDENT.md#adrenaline-的必要证据与-ch55-精确-pre)，并授排他一段；实际按原拟文只替换「为 Prefill 达成 TTFT 留出的 SM 余量」。写后第 462 行，SHA-256 `07949ca954639db826885c4f1408e3a69b4fe43472708e287f2e702c1429fe69`。左直接肩仍以 `SF-2024-ARXIV-2411-05555` 结束，右直接肩仍是 `### Precision、布局与参数身份分别验收` 和原段。沿唯一 `SF-2025-ARXIV-2503-20552` 减去该段和后随空行，逐字恢复写前 SHA。[独立 POST 已通过](INDEPENDENT.md#adrenaline-实际-ch55-post)，正式整合、写位释放；没有修改末注或其他章。
