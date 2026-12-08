# W29 作者首批、确版和停点

2024-07-21 周日汇编，07-14 ～ 07-20 BJT。[七日路径](../../_sources/DAILY_REUSE.md#2024-w29)已逐份核对报告题名、实际前一日窗口、状态和 §6；日级复核不重做。07-18、07-20 原稿的 OpenReview 和 07-20 的 Stanford CRFM 按[实际触发](../../_sources/DAILY_TRIGGERS.md)复用；不新增触发、不重访暂停入口。这里只记录作者提案和范围，无独立回执。

| 具名原件 | 确版判断、拟审阅和 Books 方向 |
| --- | --- |
| [SGLang v0.1.20](https://github.com/sgl-project/sglang/releases/tag/v0.1.20) 北京 07-14，正式 UTC `00:33:05Z`，首包 UTC `00:29:45.620366Z` | [#614](https://github.com/sgl-project/sglang/pull/614.diff) 与 [确版 memory pool L44–85](https://github.com/sgl-project/sglang/blob/v0.1.20/python/sglang/srt/memory_pool.py#L44-L85)把空闲索引分批选出并持有引用，补充目标取 `max(实际差额, 512)`，受真正可用槽数限制，不预取 K/V 内容；当实际新可用槽不足 `addition_size` 返回 `None`。确版是 512，不写 #614 原补丁的 256；#616 的 `size+1` 是独立保留行边界，不将其计为额外可用 token。拟标准核分配开销、保留索引及 Ch51/54 已有论点。 |
| [vLLM v0.5.2](https://github.com/vllm-project/vllm/releases/tag/v0.5.2) 北京 07-16，正式 UTC 07-15 18:01:34Z、首包稍后同日 | [#5765](https://github.com/vllm-project/vllm/pull/5765.diff)及[确版 worker L54–147](https://github.com/vllm-project/vllm/blob/v0.5.2/vllm/spec_decode/multi_step_worker.py#L54-L147)：标有上一轮 bonus 的序列增设一个不含末 bonus 的内部样本，扩展 batch，随后过滤辅助输出；目的是让 draft KV 赶上已接受序列，并非跳过 target 验证或新增未验证的输出。正确性路径按确版深入，暂不从内部测试推吞吐或任意 proposer，比较 Ch48 已有验证／提交。 |
| [FlashInfer v0.1.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.0) 07-17；[v0.1.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.1) 07-20 | [e14fa81](https://github.com/flashinfer-ai/flashinfer/commit/e14fa8194cfc09c271e6f2c102060698f18297a9.diff)非空 mask 为零的序列在原地 merge 前返回，不是通用 token attention mask；[457a0ae](https://github.com/flashinfer-ai/flashinfer/commit/457a0ae0c8a43bd95a803167e28be19555a2ebf8.diff)将单个联合缓冲区或两份 K/V 张量承接到相同页表描述，读确版 Python wrapper 与 C++ 路径。两个发布各有具名差额，不把分离 buffer 当跨设备分离部署或共享带宽收益；按 45/47 的逻辑页与物理容器分责比较。 |

## 已判断与恢复条件

- [Release A](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)中本周仅第一、二行两个正式对象；Release B 只有表内两个 FlashInfer 对象。[PyPI](../../_sources/PYPI.md#2024-w29)的 SGLang 0.1.21/.22 确有当窗分发，精确 GitHub tag 对应 Release API 均 404；不是两个已确认的官方 Release 对象，若要独立准入须绑定包内容的代码／机制差分。
- Triton 3.0.0 的北京 07-20 包首件和[当前固定 tag](https://github.com/triton-lang/triton/tree/v3.0.0)只能分别证明分发和确版树存在。未找到同期正式 Release 对象；只在更可比的旧版及候选机制已确时按包事件重新筛，不借当前编译手册补 2024 的差额或把轻 tag 当时钟。
- NeMo 已按 [07-19 Daily](../../../07/19/README.md#mistral-nemo)核 Tekken，不能重报。Mistral 官网 07-16 的 [MathΣtral](https://mistral.ai/news/mathstral/)是已知 majority vote/reward ranking 下的新 checkpoint 结果，不另立机制，不能把模型榜单当同预算系统对照。[Codestral Mamba](https://mistral.ai/news/codestral-mamba/)确有新模型/API 和使用既有参考 SSM 实现的 SDK 路径；256K 是作者检索口径，不是等负载延迟、任意长度质量或新 SSM 算法；当期可核实的独立接入差额不足前不升格。
- 上述三类候选已送准入。Daily 外部保留和机构目录历史下界按原账，不以受限入口零命中为证据，不重新下载包或获取已验日报。
