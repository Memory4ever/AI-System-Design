# 2024-W44 首批确版与归属

此周作者由本对话接权；只写 W44。历史时间窗为 2024-10-27～11-02 北京时间，11-03 汇编。实际实查源账为共用 [Daily 切片](../../_sources/DAILY_REUSE.md#2024-w44)、[机构历史目录](../../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release A](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B](../../_sources/RELEASES_B.md#全年-github-release-时钟索引)和[包时钟](../../_sources/PYPI.md#2024-w44)。不重新抓一遍日级来源。

## 日级复用与归属

| Daily 路径 | 实际北京时间窗 | 读回结果 |
| --- | --- | --- |
| [10-28](../../../10/28/README.md#6-复核) | 10-27 | 正确标题，V3，完成，独立通过 |
| [10-29](../../../10/29/README.md#6-复核) | 10-28 | 正确标题，V3，完成，独立通过；Ai2 Hybrid Preferences 已处理 |
| [10-30](../../../10/30/README.md#6-复核) | 10-29 | 正确标题，V3，完成，独立通过；OpenReview 没有新触发 |
| [10-31](../../../10/31/README.md#6-复核) | 10-30 | 正确标题，V3，完成，独立通过；ImageNet-RIB 定点归属受验证阻止 |
| [11-01](../../../11/01/README.md#6-复核) | 10-31 | 正确标题，V3，完成，独立通过；TokenFormer/COMAL 具名 403，停 |
| [11-02](../../../11/02/README.md#6-复核) | 11-01 | 正确标题，V3，完成，独立通过；LongPPL 等已按具名旧稿核；π₀ 只定首发日 |
| [11-03](../../../11/03/README.md#6-复核) | 11-02 | 正确标题，V3，完成，独立通过；日级触发以原表/§5 为准 |

[触发账](../../_sources/DAILY_TRIGGERS.md)与实际 §2 对核；原始论坛受挑战不换入口，不访问暂停源。同篇的后出 arXiv 公告、机构博客与证据完整版可链接，不挪日期。

| 材料 | 确版事件与时间 | 相邻事实 |
| --- | --- | --- |
| Transformers [v4.46.1](https://github.com/huggingface/transformers/releases/tag/v4.46.1) | GH `2024-10-29T15:50:03Z`、[首包](https://pypi.org/pypi/transformers/4.46.1/json) `2024-10-29T15:50:00.119544Z`，均 BJT 10-29；tag commit `bc598c0` | W43 4.46.0 已验，W45 4.46.2 token 数归约不是本窗。正文小标题误排 `v4.4.61` 不覆盖实际 tag。 [10-31 Daily 的分发注](../../../10/31/README.md#4-证据与知识整合)只证识别，没有本版补丁审阅。 |
| PyTorch [v2.5.1](https://github.com/pytorch/pytorch/releases/tag/v2.5.1) | GH `2024-10-29T17:58:24Z`、[首包](https://pypi.org/pypi/torch/2.5.1/json) `2024-10-29T17:32:34.081220Z`，均 BJT 10-30；tag commit `a8d6afb` | [v2.5.0→v2.5.1 比较](https://github.com/pytorch/pytorch/compare/v2.5.0...v2.5.1)实检 #138587、#138659；原版 FlexAttention 在 W42。 |
| π₀ [10-31 官发](https://www.pi.website/blog/pi0) | 日期级官稿；原作者链接与 [arXiv v1](https://arxiv.org/abs/2410.24164v1)核心相同；[已验 Daily 查到的原榜 #390](../../../11/_sources/daily-20241102/DISCOVERY.md)的公告属于 11-01 | 次年 openpi 才是新代码/权重事件；当前作者 PDF 链不冒充冻结 v1。 |
| verl [v0.1rc](https://github.com/verl-project/verl/releases/tag/v0.1rc) | GH `2024-11-01T05:10:23Z`，tag commit `53bb5d2`；[0.1rc0 首包](https://pypi.org/pypi/verl/0.1rc0/json) `2024-11-01T04:48:15.041966Z`；均 BJT 11-01 | 正式对象可见，但 tag/title 即 RC；API 的 prerelease=false 不是产品稳定性。 [10-02 Daily](../../../10/02/README.md#4-证据与知识整合)已验 HybridFlow；只取 RC 实装。 |

## 代表排除与恢复

- Ai2 [Hybrid Preferences 10-28 官博](https://allenai.org/blog/hybrid-preferences-learning-to-route-instances-for-human-vs-ai-feedback-6bed4b68c0a2)明确链接同篇 2410.19133；[10-29 Daily §4](../../../10/29/README.md#4-证据与知识整合)已审固定预算人标分派、预测器和下游 reward model。博文重述同一机制及已具名资源，当前未见本窗新增可分验证。周级不重复入池。
- [FLUX.1 Tools](https://bfl.ai/blog/24-11-21-tools)当前页字面显示 11-01、URL 含 11-21，且现页已有 Depth/Canny 的后来弃用提示，不是当时逐字公告。机构账保有 Fill/Redux 等四库最早 creation 11-20 19:45～19:47 UTC（北京 11-21）及提交入口 401；creation 也不证明当时公开。内容确有不同条件模式，但不能证明与 W44 同窗；只有 BFL 同期原始公告、可核当时公开的同版工件或带明确日界的发布原件才重开。无重试或旁路。
- Torch 安装/cpuinfo 与 PyTorch 2.5.1 内部兜底包修只是相邻修复，不并作 SDPA/AMP 新机制；MPS sliced API 是同版不同后端纠错，不外推 CUDA 或端到端性能。Transformers patch 标题、LLaVA latency 宣称及 Pix2Struct 具名修复不单列家族。Mistral 11-06 发布档、BFL 11-06 Ultra/Raw 和 MCP 11-06 对象不向本周前移。

## 首批复核请求

已向非作者请求四项首批和上述代表排除校准。CUDA SDPA 的必保反侧是顺序降级，而非删掉或禁止默认可达；PyTorch/Transformers 点版按重要修订不重复评分。π₀ 与 RC 的实证及 owner 对照在 README §4 与后续必要证据，不在此预签。未改 Books。

## Books 初步对照

- **π₀。** [Ch26 动作块](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk)已解释 `H`、实际执行 `E` 和低层控制；[时钟小节](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#latency-与-control-frequency)已讲摊销不是反馈；已有少步 corrector 例直接消费同一观测的 prefix KV，但该例不解释其可缓存条件。可考虑在本章现有的动作生成/部署段仅补 v1 Appendix B 的三块依赖：图像/语言不读状态或动作；proprioception 不读随积分改变的 action block；action 读整个 prefix，且 action block 内双向。仅固定本次观测的积分内复用，下一次观测改变就重建；并列实际 chunk 重推与低层执行时钟，而不另立章节或把 4090 均值当 deadline。未送写权，不改章。
- **verl。** [Ch36 Phase 依赖](../../../../../books/part-04-training-system/36-distributed-training.md#从-phase-串行到依赖驱动的跨-phase-重排)已有 rollout 快照、reader 和显存生命周期；[10-02 已验 HybridFlow](../../../10/02/README.md#4-证据与知识整合)已有角色边界与跨布局。RC 的 `hf/dtensor`、同步/退出 offload 是该发布的执行证据，不是不同训练算法，初判仅报告。仍须回读 worker 真实调用次序和例外：sharding manager 确保证据只限 FSDP+vLLM 路径，不能替代 Megatron、独立 HF 或 arbitrary DP。
- **PyTorch / Transformers。** [Ch49 导出的数值身份](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#训练恢复与导出必须保留同一数值身份)已有训练与实际 consumer 分账。具体 dtype 遍历、ONNX 运算表示和 CUDA 算法次序不适合作长期默认，初判仅报告；独立确定编译期 autocast 与已物化图的边界是否有独立 owner 差额前，不预写章。
