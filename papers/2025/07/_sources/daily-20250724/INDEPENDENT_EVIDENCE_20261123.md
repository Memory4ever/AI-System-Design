# 2025-07-24 首批独立原证回读

复核者：主会话（非日报作者）。只核 2025-07-23 BJT 已校准首批八项的必要主张、比较与反侧，不把本回执当整日验收。未运行模型或代码。后批来源与具名修订由作者继续。

| 材料 | 独立核对与停止位置 |
| --- | --- |
| [Document Haystack v1](https://arxiv.org/html/2507.15882v1) | §3、Tab. 4–6/深度图。原文真实 10-K 的不同截取和插针不是独立新文档。Nova Lite 图像版文字针 5→200 页为 100.0→62.9，Gemini Flash 尾部可反向；dash 不当运行或失败分。接受有限文档诊断，仅报告，不写真实多页语义保证。 |
| [Compositional LoRA v1](https://arxiv.org/html/2507.16083v1) | §§3–5/Tables 2–4。字幕/翻译类同问的校准 65.15 仍落后多步 72.92 的分项；更少调用、额外 166K 和 0.32MB 不是同设备的真实墙钟、功耗或多租户吞吐。只作为组合任务的有限折中，仅报告。 |
| [STWeaver v1](https://arxiv.org/html/2507.16274v1) | §§4–5、7–8/Fig. 7/Tables 1–3。Trace 生存区间限制重叠地址，运行时预分配池与动态 fallback 分开；两个峰的比不是按时间取逐样本浪费率，更不是每时刻活张量减少。§8.3 同配置 <0.05%，区别于使原本 OOM 的另一配置可运行后的吞吐。证据通过，Ch36 窄写前通过见下。 |
| [RAVine v1](https://arxiv.org/html/2507.16725v1) | §§3–5/Table 2/3。同表 128K 的 98.8、43.5、11.7 分属完成、信息完整、引用召回；后表换索引的 100.0/45.2/8.4 不并账。保抽取与全量的筛选分母，固定参考不能证明开放环境所有有效支持都在已有集合。仅报告。 |
| [SOPHIA v1](https://arxiv.org/html/2507.16814v1) | §4、Tables 1–2 私有数据和不同阶段。InternVL2.5-8B 的 MathVista 64.30→61.10，整体 32.70→36.33 不是每项胜；视觉浏览与文本老师的上下文、外部采样、warm-up 和更新应分责，近似不等任意 off-policy 无偏。仅报告。 |
| [ThinkAct v1](https://arxiv.org/html/2507.16815v1) | §§3–4/Table 3，SimplerEnv 的 60.1 vs 去两回报的 56.9，不与多模态 QA 或实机安全混。高层 latent 提供低层条件但不接管动作执行，仍需目标域适配和外部终验。仅报告。 |
| [Meta 训练 SDC](https://engineering.fb.com/2025/07/22/data-infrastructure/how-meta-keeps-its-ai-hardware-reliable/) | 精确日期字段 07-22 18:45:16 UTC 对应本窗。配同 checkpoint 做影子比对只能提供分歧线索；非确定性、设备传播和受测负载保持限制。[Llama 3 原报告](https://arxiv.org/html/2407.21783v1) 466 训练中断与 419 意外中断不是静默错误分母；早期探测不是本窗机制。仅报告。 |
| [Qwen 首次适配制品](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/commit/de5f0dd4579a4745aede110c41a4c329a2c00933) | 正常取两个固定 revision 的 HF API tree，各筛 241 个权重文件，名称、LFS OID、大小三元组完全相同；未下载或加载权重。实际 commit 变 `model_type` 和 parser，可读文件身份不保证宿主支持、全量/流式对齐或能自动启用，不重收前窗模型。仅报告。 |

## STWeaver 写前窄范围

已读 [Ch36 训练组合峰值](../../../../../books/part-04-training-system/36-distributed-training.md#training-memory-contract-必须覆盖组合峰值)实际相邻段：同一时刻活对象之和、多相峰和 host swap 计划都已承载，尚未解释同一生存期计算下如何直接压掉 allocator 地址碎片。允许一段把训练 trace 的开始/释放与地址范围联合计划，运行时条件不符采用动态路径或旧 caching allocator；峰 reserved、同时活张量和兼容性/真实性分别验。保静态与动态条件的取舍，不采加速数字、通用碎片最优或跨流内存安全保证。只改本段，不改 Ch54 或其他训练路径；实际写后仍需非写入者回读。
