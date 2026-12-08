# 2024-W31 首批准入与停点

北京时间 2024-07-28～08-03，08-04 汇编。直接逐份核对 [07-29～08-04 七份 Daily](../../_sources/DAILY_REUSE.md#2024-w31) 的路径、标题、前一日窗口、完成和 §6 通过，7/7。精确名定位未见下述 FlashInfer/KServe/FLUX.1 项已审；没有重扫或重判日级材料。

## 送首批独立校准

| 家族与事件 | 初筛 | 原件中的边界和 Books 判定 |
| --- | --- | --- |
| FlashInfer [0.1.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.2) BJT 07-29（`12:11:27Z`）；[0.1.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.3) BJT 07-31（`10:47:48Z`） | 2+2+2=6，标准，一族含两个增量 | [#404](https://github.com/flashinfer-ai/flashinfer/pull/404.diff) 把 packed prefill 的 Q 和 KV stride 带到指针偏移，Q 的读 stride 与 O 的写 stride 明确分开；不声称任意 strides、布局自动转换或 decode 同范围。[#412](https://github.com/flashinfer-ai/flashinfer/pull/412.diff) 则是 ragged prefill CUDA Graph wrapper 的边界错误，`qo_indptr` 有批尾端点、固定 batch 应为 len-1，`kv_indptr` 校验应为 batch+1；不扩大动态图 replay 约束。已有 [INFER-PAGED-ATTENTION · Ch47](../../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) 的布局与 sequence 边界区分；具体 Python shape 算式和路径差异仅报告。 |
| [KServe 0.13.1](https://github.com/kserve/kserve/releases/tag/v0.13.1)，`07-28T17:22:03Z` → BJT 07-29，[PyPI](https://pypi.org/pypi/kserve/0.13.1/json) 同日 | 2+2+1=5，标准，仅这一模板边界 | [#3775](https://github.com/kserve/kserve/pull/3775.diff) 在 HF 及 vLLM completions 的指定 chat-template 调用传 `add_generation_prompt=True`，模板才决定实际渲染；不叫生成算法或权重变化，不把每个模板都当有同一种 assistant marker。vLLM 升级、依赖列表不提供额外机制。与 W19 模型/tokenizer revision 分流是不同变化，但归 [PLATFORM-KSERVE · Ch61](../../../../../books/part-06-ai-infrastructure/61-kserve.md#control-plane-与-data-plane) 接口验收；具体 flag 仅报告。 |
| BFL [FLUX.1 同日发布原件](https://bfl.ai/blog/24-08-01-bfl)，08-01 | 2+2+1=5，标准，采用可检查的架构/分发边界 | 官方只披露 12B 公开模型组合 multimodal 与 parallel diffusion transformer blocks、用 flow matching；dev 是公开权重、从 pro 做 guidance distillation，schnell 是另一发行件，pro 公告给的是 API/合作方而非可下载权重。模型库创建时钟不代首公开权重；本窗不引用后到技报，不以官方排行榜推受控同算量因果。定位 [MULTIMODAL-GENERATIVE-PARADIGMS · Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，已有 flow/diffusion 范式，报告这一变体分层而非补一条榜单。 |

## 代表暂缓与停止

- [Ray 2.34.0](https://github.com/ray-project/ray/releases/tag/ray-2.34.0)：[PyPI 首件](https://pypi.org/pypi/ray/2.34.0/json) BJT 07-31（`07-30T19:55:37.356535Z`），GitHub Release BJT 08-01（`07-31T18:02:13Z`）；一族两钟。原页普通 Ray Data 主要为 datetime 列表 UDF 支持和元数据提示，Train 的 worker 排序从 IP 改 node ID，Core 列 GcsClient Python binding 重构；不将这些写成调度或伸缩新机制，不扫本周 Release 之外的仓库。
- Sakana [08-02 EvoVLM-JP](https://sakana.ai/evovlm-jp/) 确实新增多图日语的制品与 JA-Multi-Image-VQA 对照，但图文任意交错的输入能力来自 Mantis 基座，并非合并发明；作者另混入 ELYZA 日语模型和 Bunny 的语言部分。GPT-4o 按每题满分 5 分评分，也在表中作模型对照；相关任务得分不能隔离哪部分 donor 的贡献。保留为既有合并路线的新应用和评价线索，未找到独立机制差额，不因新 checkpoint 抬进首批。
- Mistral [发布档](https://docs.mistral.ai/resources/release-notes)的确分列两条 07-29、另列 2025-05-27 新内置工具/会话 API；但原 [Python v1.0.0 正式 Release](https://github.com/mistralai/client-python/releases/tag/v1.0.0) 为 08-07 16:59 UTC（BJT 08-08），[PyPI 首件](https://pypi.org/pypi/mistralai/1.0.0/json) 08-07T17:00:44.754143Z 同样已跨 W32。作为日期角色冲突保留公告条目，不将确版 Python SDK 搬进 W31；JS 与早期 Agents API 未有同期确版接口证明，不借当前文档反证或补史。
- [PyPI 的 SGLang 0.2.6/0.2.7/0.2.8/0.2.9/.post1](../../_sources/PYPI.md#2024-w31) 另证各包的首件；[A 恢复表](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) 唯一当窗命中为 0.2.9（`2024-08-02T08:55:00Z`，ID 168404687）。定点读 [#811](https://github.com/sgl-project/sglang/pull/811.diff)，请求内 chunk cache 不等跨请求 RadixCache，已写 [正文 §4](../README.md#4-证据与知识整合)。其它包不由 0.2.9 的内容代证，不开全仓。相邻 [Release B](../../_sources/RELEASES_B.md#2024-07) 与 [机构目录](../../_sources/INSTITUTIONS.md) 都不代独立周验。不访问已暂停输入。
