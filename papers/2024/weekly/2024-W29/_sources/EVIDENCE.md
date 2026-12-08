# W29 确版证据和非作者局部准入

主协调先于正文实读 SGLang v0.1.20 L55/72–81、vLLM v0.5.2 worker L64–90/125–137、FlashInfer 两个精确补丁及同设备条件，准入三个家族。两个 FlashInfer 版本保留各自公开日。以下仅静态审阅，未运行历史测试。

## SGLang 空闲槽索引

[v0.1.20 L44–85](https://github.com/sgl-project/sglang/blob/v0.1.20/python/sglang/srt/memory_pool.py#L44-L85)先消费仍被 allocator 持有的预留索引；缺额才从零 refcount 筛候选，补充目标 `max(addition_size, 512)`，达不到实际新增需求直接返回 `None`，达到才加 ref 并把余额留给后续请求。它转移索引查找/选择工作，不改变 KV 内容、并发协议或总物理槽位。原 [#614](https://github.com/sgl-project/sglang/pull/614.diff) 使用 256 的早期行不代最终标签的 512；独立 [#616](https://github.com/sgl-project/sglang/pull/616.diff) 的附加 dummy 行不记真实容量。Ch54 的 allocator 容量和复用合同已覆盖，保版本例证，不写书。

## SGLang 两个后续包

用共享 [PyPI](../../_sources/PYPI.md#2024-w29)已核版本定点读取两个正式分发 wheel；均校验 ZIP 文件的 PyPI SHA256，内部 `METADATA` 的 Version 匹配，且实际提取的 `sglang/srt/memory_pool.py` 与同名 tag 源码逐字节相等。独立者另实核 0.1.20→0.1.21→0.1.22 官方 wheel，两个版本阶梯分别有 20／66 条 Python 路径变化，涉及 model runner 与 token pool；这是差分范围，不是全部机制复核或仓库与包完全等同。没有确认同名 GitHub Release 对象，只区分发布通道，不记作正文缺口。

- [0.1.21](https://pypi.org/project/sglang/0.1.21/#files) 北京 07-16，`sglang-0.1.21-py3-none-any.whl` SHA256 `070a73ad54f05b2d123790facc79898135f2fe938f3f4d8005db0a3f21a9d40e`。[确版 L48–103](https://github.com/sgl-project/sglang/blob/v0.1.21/python/sglang/srt/memory_pool.py#L48-L103)将这一路索引管理改为 bool 空闲表及 `can_use_mem_size`，`available_size()` 另加预留索引数量，分批补充仍是 512；`clear()` 复位空闲表和容量计数，但未把旧预留索引置空。它是同家族账目变化，不增加一个机制家族，不称实时运行更快。
- [0.1.22](https://pypi.org/project/sglang/0.1.22/#files) 北京 07-20，`sglang-0.1.22-py3-none-any.whl` SHA256 `2c3b448820441089d882ad8188d92a3eb6c0521d55e3b6b57fdc097798cdf9a1`。[#627](https://github.com/sgl-project/sglang/pull/627.diff)及[确版 L111–115](https://github.com/sgl-project/sglang/blob/v0.1.22/python/sglang/srt/memory_pool.py#L111-L115)在重置空闲表/计数前置空 `prefetch_buffer`，避免同一索引同时留在旧预留列表和新空闲集合；不从静态修复断言任何具体请求交错已实测。建议作为同家族重要修订、不重复评分（分发/精确包文件已闭合，尚待独立定点准入）。

## vLLM 的 draft 状态追赶

[#5765](https://github.com/vllm-project/vllm/pull/5765.diff)及[确版 L54–147](https://github.com/vllm-project/vllm/blob/v0.5.2/vllm/spec_decode/multi_step_worker.py#L54-L147)：以序列 ID 的上一轮 bonus 集合判定，加入一份移除对应末 bonus 的内部组，保留原组与索引；TP1 draft runner 本身执行多步，另一分支重复 execute 后更新临时组。过滤 `model_outputs` 只留下原组。不是用户可见额外候选或跳过 target 验证；辅助组、额外 forward/状态也付费。Ch48 已有提交与验证分责，保具体历史修订，不写 Books。

## FlashInfer 两次确版事件

- 07-17 [v0.1.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.0) 的 [e14fa81](https://github.com/flashinfer-ai/flashinfer/commit/e14fa8194cfc09c271e6f2c102060698f18297a9.diff)给现有原地 merge 一个可选布尔序列 mask，形状为序列维，非空且按序列项为零时在写回前退出，不能读成 attention mask。原件测试关联全 1、全 0 和局部 mask；未运行。此处不另从 release 栏目扩收 #374 的采样 kernel。
- 07-20 [v0.1.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.1) 的 [457a0ae](https://github.com/flashinfer-ai/flashinfer/commit/457a0ae0c8a43bd95a803167e28be19555a2ebf8.diff)同时保留有 K/V 合轴的 5D 和各 4D 的一对 tensor，经同一个页索引描述，独立者同时确认实际同设备检查。不是跨设备存放或独立页表、不是零复制和性能保证；只在已有 Ch47 页表/物理容器分责上留确版案例。

NeMo、MathΣtral、Codestral Mamba 的代表排除保留 [FIRST_PASS](FIRST_PASS.md#已判断与恢复条件)；SGLang 包与 Triton 裸 tag 的时钟不是 GitHub Release。
