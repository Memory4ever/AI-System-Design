# 2025-07-24 Daily：首批必要证据

窗口 2025-07-23 BJT。仅对[已获非作者准入校准的八项](CALIBRATION.md#独立校准已返回)读必要标准证据，局部原件冲突与发布差额按需加深。作者读证，不是独立证据验收。没有运行模型、实测、校验生产适配或修改 Books。

## 15882 · Document Haystack

[v1 §3、Tab. 1–2/4–6、Fig. 3](https://arxiv.org/html/2507.15882v1)：25 份真实 10-K 被裁成多种页数，再分别插文字和图文合成针；400 个文档变体并非 400 份独立公司材料。文本针可看渲染的页面图像，也可读 PDF 抽出的文本；图文针不能以抽取纯文本当同输入基线。图像路径中 Nova Lite 的文字针准确率从 5 页 100.0% 到 200 页 62.9%；Gemini Flash 同表 150 页 46.9% 到 200 页 51.8%，仅支持总体负担上升，不支持每一长度严格单调。GPT-4o-mini 的图像路径表 4、5 后几档为 dash；§4.1 提到的 200 页 127,200 token 不能当成功跑过 API 的实测。深度图只在支持全 200 页的两模型及所测任务上成立。不同模型每页 token、API 支持和答案规则均不能混作同上下文预算；合成针检出不是多页事实整合。仅报告，`PLATFORM-EVALUATION-SYSTEM`（Ch66）已有任务与输入合同分验，暂不加第三种通用长文量尺。

## 16083 · 组合 LoRA

[v1 §3–5、Tab. 2–4](https://arxiv.org/html/2507.16083v1)：先合单任务 LoRA，再以任务组合数据训练列 bias 或低秩校准；实验用每个组合随机抽样 10,000 条、LC++ 校准 rank 4。摘要+翻译任务的 LLM-J：线性合并 0.33、LC++ 65.15、两步 LoRA 72.92；回复+语气有较强简单基线，不能说 LC++ 所有读数胜过两步或不同策略。Tab. 3 的 LC++ 166K、0.32 MB 是额外参数/存储，调用数 1 vs 2 不是端侧实测首字、功耗或跨流并发。共享一套校准参数可省存储但有明显质量反侧；没有统一等预算训练或实机结论。`TRAIN-LORA`（Ch30）对照低秩容量与任务取得/迁移分验（约 L194/L432–438）；本次先仅报告组合目标的质量与调用约束，不写通用合并算法。

## 16274 · STWeaver

[v1 §§4–8、Fig. 7、Tab. 1–3](https://arxiv.org/html/2507.16274v1)：记录训练迭代内 allocation/free 的时间和大小，trace-derived plan 在同时存活张量之间避免重叠。整合域深入到 §6.2 式 (6)：动态复用地址不是看到空闲就可用，须取当前空闲区间与该动态层组的计划可复用区间之交，仍放不下交给 caching allocator。§7 用模块 hook 给 matcher 提供运行层信息，不是跨流 consumer 完成证明；切换微批顺序、重计算或 MoE shape 后不能默认旧计划安全。§8.4 Table 3 的 MoE None 列有无动态复用的 fallback 读数均 15.19 GB；R 列从 1.61 降到 1.12 GB，回退不是处处消除。§8.3 Table 2 单列 profiler（三次迭代）和 plan synthesis，不在同配置吞吐差里免费摊掉。

容量与速度分账：Fig. 7 效率以 `max allocated / max reserved` 定义，补数不是逐时碎片率或活张量减少。§8.2 Table 1 中 16 GPU Qwen2.5-14B 的原 VPP、TP=2 配置只有计划 allocator 可运行，作者 5.4–32.5% 对比的是停用 VPP、改变 TP 或加重算等可运行替代。§8.3 的同配置对照另用 Megatron-LM 三个测试模型、均启重算，STWeaver 对 PyTorch 2.3 的吞吐差小于 0.05%；不拼成同配置提速，也不授生产 SLO。只对采用范围局部加深，不核实现代码、全版本或复现。

Books：已整合至 `TRAIN-DISTRIBUTED-TRAINING`（Ch36）[Training Memory Contract](../../../../../books/part-04-training-system/36-distributed-training.md#training-memory-contract-必须覆盖组合峰值)。原有组合峰与 host swap 承载活对象和搬运时序；新增一段只补同池地址按训练分配序列规划、动态不适配时回退和独立验收容量分母。Ch54 不重复所有权。主会话[独立证据与窄写前](INDEPENDENT_EVIDENCE_20261123.md)及[实际写后](BOOKS_POST_20261123.md)已通过；只签本项，不签 DAY。

## 16725 · RAVine

[v1 §2.3、§§3–5、Tab. 1–3](https://arxiv.org/html/2507.16725v1)：参考信息单元自已有关联标注的短段制备并保留网页来源，给报告块独立算覆盖及引用匹配；再对 search/fetch、调用轮、失败、墙钟与估价分别记账。TREC RAG Track 的查询源自 Bing logs 经人筛，表 1 初有 86 条带 qrel，抽取阶段去两条为实际 84；不是自然请求的代表比例。128k dense 的同表，Qwen3-32B Thinking 完成率 98.8、内容完整 43.5、引用召回 11.7；普通模式对应 85.7、38.0、12.8，说明覆盖与引用可能反向；换索引或最大上下文不直接拼表。block 引用匹配依赖参考映射及抽取 judge，不等任意可用的替代证据无效。`PLATFORM-EVALUATION-SYSTEM`（Ch66）已有信息单元两分母和引用支持分验（约 L4473–4477/L6192–6194）；这里留固定语料和 search/fetch 反侧，仅报告。

## 16814 · SOPHIA

[v1 §§4.1–4.3/5–6、Tab. 1–2、App. A.3](https://arxiv.org/html/2507.16814v1)：视觉描述由目标 LVLM 生成，外部语言推理器只消费对应文本描述，避免把更强多模态教师的原像素读域直接传给目标；多条推理结果的平均得分给其描述信用，不是视觉真值。更新使用论文的条件近似，不是对任意外部行为分布无偏重要性修正；支持/误差要随可见输入及 reward 分布检查。38B 的 Tab. 1 有同底座 MPO/SFT/GRPO 多臂，SOPHIA 的 MathVision 49.08、OlympiadBench 49.95 是固定设置 pass@1；8B 的 Tab. 2 同底座 InternVL2.5 MathVista 64.30→61.10，平均 32.70→36.33 也低于 MPO 的 36.45，不能写每项或每种尺度都胜。私有视觉数据、warm-up、文本教师采样和随后 GRPO 都不同于只在线更新，计算预算不匹配不可作严格因果。`TRAIN-PPO`（Ch32 L54 附近）保行为身份和可验证更新；暂仅报告这一视觉到文本的实证支路，不以一个作者任务族推荐新的无偏训练公式。

## 16815 · ThinkAct

[v1 §§3.2–3.3/4.1–4.5、Tab. 1–3](https://arxiv.org/html/2507.16815v1)：高层视觉计划的 latent 有可读的 2D 轨迹代理，目标完成/一致性成奖励；保冻结 MLLM，低层 action model 加目标域训练与投影后读取 latent 和当前状态，不是同一序列直接产控制。训练可缓存高层 latent，不使线上重规划免费。Tab. 3 模拟 SimplerEnv 同表完整 60.1、去两个视觉回报 56.9、SFT cold start 56.4；EgoPlan/RoboVQA 是答题/文字指标，另一个层级，不能代任务成功。数据包含真实视频，所采行动对照不授实机安全或跨本体保证；有投影、冻结教师计算、目标适配与失败回退费用。`MULTIMODAL-EMBODIED-VLA`（Ch26 L64/L104 附近）已有目标 latent 与末端动作、后果分别认定，本稿可作条件实例，仅报告。

## Meta Engineering · 训练 SDC 的检测与恢复

[本窗原文](https://engineering.fb.com/2025/07/22/data-infrastructure/how-meta-keeps-its-ai-hardware-reliable/)的训练小节对比可传播的 NaN 和仍在数值范围内、直到多步后才表现为学习异常的 gradient variance 污染。故障能够在小规模重放时，缩小排查集合、隔离后由已知存档恢复；数据/温度等变动下无法保证重现。短确定性训练只覆盖受测输入；更频繁 checkpoint 降低定位粒度而非自动给可信恢复点。用相同 checkpoint 在 shadow/live 重放能暴露分歧，但非确定性本身也能分歧，且重复计算、设备和数据移动不可忽略。文章没有给这些 AI 分支同口径的命中率、误报率和恢复净费，不把措施清单当都在全训练部署。

较早 [2022 fleet 探测](https://arxiv.org/abs/2203.08989v1)、[Hardware Sentinel](https://dl.acm.org/doi/abs/10.1145/3676641.3716258) 在本篇被明列为已有方法；[Llama 3 v1 §3.3](https://arxiv.org/html/2407.21783v1) 的 466/419 分别为 54 天全中断/意外中断，不是静默损坏分母，不采用本篇机群比例预测 SDC 频率。只保训练故障分类及受限恢复选择，`PLATFORM-MONITORING`（Ch67 L466 实际已有硬件指纹和跨 rank 传播）与 Ch35 checkpoint 回退分责；目前仅报告，不写未经实测的保护处方。

## Qwen HF · 适配差额

比对[前窗 `7dd863c…` 固定树](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/tree/7dd863cfab5d9e28c4390dc7d8e47cdc7f9fc011)与[本窗 `de5f0dd4…` 固定树](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/tree/de5f0dd4579a4745aede110c41a4c329a2c00933)：241/241 权重分片的预期对象 ID 一致，未下载权重；`config` 的架构/类型切到 Qwen3 MoE，层窗口字段亦改，生成配置删部分默认项。首加 parser 的静态文件声明 vLLM `ToolParser`、`qwen3_xml` 注册和全量/增量分别的入口；[vLLM 0.9.2 文档](https://docs.vllm.ai/en/v0.9.2/features/tool_calling.html)只证明这类扩展消费方式存在，不证明具体文件与该 tag 或 SGLang 兼容。同日后续 tokenizer 配置上传对象未变，parser 改名对象未变，名称与加载后的注册名也不是一回事。未核 GPU、全量/流式结果相等、宿主内置合并或自动启用，不采可操作安全例。`INFER-VLLM`（Ch50 L246/L255–259 已分离 parser 和前置合同）仅报告发布差额，保持前窗模型归属。
