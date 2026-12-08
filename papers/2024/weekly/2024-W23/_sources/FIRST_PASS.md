# W23 作者准入申请和确版定位

窗口 2024-06-02 ～ 06-08 BJT，06-09 周日汇编。下表保留实际发送的作者申请，之后收到的处置见[独立准入回执](#独立准入回执)，不是整周终验。正式 Release 取共享 A/B 原对象；PyPI 首件单独记，不重拉。

| 具名入口 | 确版增量和反侧 | 首批建议 |
| --- | --- | --- |
| [Megatron Core v0.7.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.7.0) 06-06；UTC 06-05 23:12:47Z | [checkpointing.py L301–374](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.7.0/megatron/training/checkpointing.py#L301-L374)仅 distributed `torch_dist` 允许异步，其它格式显式拒绝，rank 0 最新迭代指针的更新作为 finalize 回调；[异步队列](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.7.0/megatron/core/dist_checkpointing/strategies/async_utils.py#L179-L206)依队首及跨 rank 完成信号处理回调。入队不等于可恢复或介质本身耐久，不能省掉 I/O 或隐藏全部前置准备。 | 2+2+2=6；先收明确的 tracker 发布边界，拟在 Ch35 现有异步快照与提交主线上判断是否仅作历史例证。 |
| [PyTorch v2.3.1](https://github.com/pytorch/pytorch/releases/tag/v2.3.1) 06-06；UTC 06-05 19:16:07Z | [#121544](https://github.com/pytorch/pytorch/pull/121544.diff)移除针对 FSDP root 的一般初始校验；[#127069](https://github.com/pytorch/pytorch/pull/127069.diff)是测试差额不是第二份机制。只收未发生常规训练 forward/backward 时的 checkpoint API 资格，不证明任意拓扑、optimizer 步进或全部 checkpoint 行为；别替代 W13 的 mesh/full state 审阅。 | 同族进一步正确性修订，不重复评分；受影响路径深入，拟判断 Ch35 的完整状态和版本条件是否已覆盖。 |
| [SGLang v0.1.17](https://github.com/sgl-project/sglang/releases/tag/v0.1.17) 06-08 02:58:55Z | [#480](https://github.com/sgl-project/sglang/pull/480.diff)新增静态 DP 控制器，[确版 L73–128](https://github.com/sgl-project/sglang/blob/v0.1.17/python/sglang/srt/managers/controller/manager_multi.py#L73-L128)实际按固定 GPU ID 区间串行起 worker，轮询或按 Python 等待队列长度选点，非按生成 token、缓存前缀亲和或设备实时压力选点。死 worker 队列重排不证明在途或已输出请求 exactly once。 | 2+2+2=6，标准。Ch51 分层解释，版本实现不写成新增 RadixAttention 或 vLLM 依赖的量化机制。 |
| [KServe v0.13.0](https://github.com/kserve/kserve/releases/tag/v0.13.0) 06-05 13:38:29Z | [#3558](https://github.com/kserve/kserve/pull/3558.diff)将 `model_revision`、`tokenizer_revision` 送入实际安装／加载路径；测试传同一 commit，未验证不同 revision 的任意拼接。已处理的 06-02 NIM 样例不重收；#3517 的以名查重与 W17 0.12.1 backport 同核，不重记。 | 2+2+2=6，只收资产绑定接口；对 Ch61 发布身份和 Ch11 tokenizer 契约的区分另判。 |
| [Ray 2.24.0](https://github.com/ray-project/ray/releases/tag/ray-2.24.0) 06-07；UTC 06-06 18:16:36Z | [#45282](https://github.com/ray-project/ray/pull/45282.diff)把同步 `upload_package_to_gcs` 送专用线程池并 `await`，请求体仍由 `await req.read()` 完整取得；不称异步提交、流式写入、上传吞吐或端到端延迟实测。仅是 Dashboard 作业入口，不从 Serve vLLM 示例另推服务调度。 | 2+2+1=5，标准；拟只留历史调用与执行边界，不写通用 Ray 调度设计。 |

代表排除： [Mistral 06-05 官稿](https://mistral.ai/news/customization/)确有开源 SDK、托管 API 和特约训练三个入口，托管首发仅列 Mistral 7B/Small；并无新 LoRA 机制。Figure 1 是作者归一化内部近似 MTBench 对照，缺匹配的外部、可复现评测与完整成本资料，不能靠更便宜或少遗忘的说法过筛。NIM 06-02 处置留已验日报。Ray Serve 示例只证明示例，KServe 的已早发模型车幂等方案不重复评分；Megatron 发布摘要的其它模型兼容和性能词条没有扩大为新家族。

## 独立准入回执

主协调先于正式正文实读 Megatron `checkpointing.py` L301–374、PyTorch #121544、SGLang 确版 router、Ray #45282 以及 KServe stable 正式发行。确认五个公开日期及前四个技术命题：Megatron 的 tracker 是具体版本例证，Ch35 已有状态写后提交合同；PyTorch 只处理受影响 FSDP guard；SGLang 的静态 DP 是副本职责，不能作为通用实时负载估计；Ray 5 分标准，仅报告。KServe 日期通过不等于 #3558 技术准入，要求对照 W19 RC0、W21 RC1、本周 stable 并保留已验 Daily 的独立事件。随后作者对照三标签证实 [#3558 继承与另一个确版差额](EVIDENCE.md#kserve-stable不重计-rc-机制)；原申请的 #3558 不进正式候选、不重新评分，#3718 另待非作者定点判断。

正式四项落盘后，主协调独立实读 #3718 原 diff L9–12，通过 stable 下游参数优先级纠错的精确命题：仅在已选 vLLM 且两参数指向不同对象时影响来源，revision 不变。同 KServe 家族不重复评分，Ch61 既有制品身份覆盖成立。作者随后将该项写入正式表并完成受影响审阅；此为第二次局部准入，不是 §6。

## 七日实际复用

各 Daily 题名、前一北京时间自然日窗口、完成状态、§6 均在实盘通过；§2～5 只读，含实际 Books 决定与外部恢复条件。

| 来源日 | 日报 §2／§5／非作者 §6 |
| --- | --- |
| 06-02 | [06-03](../../../06/03/README.md#2-来源覆盖)／[停点](../../../06/03/README.md#5-缺口与下一步)／[回执](../../../06/03/README.md#6-复核) |
| 06-03 | [06-04](../../../06/04/README.md#2-来源覆盖)／[停点](../../../06/04/README.md#5-缺口与下一步)／[回执](../../../06/04/README.md#6-复核) |
| 06-04 | [06-05](../../../06/05/README.md#2-来源覆盖)／[停点](../../../06/05/README.md#5-缺口与下一步)／[回执](../../../06/05/README.md#6-复核) |
| 06-05 | [06-06](../../../06/06/README.md#2-来源覆盖)／[停点](../../../06/06/README.md#5-缺口与下一步)／[回执](../../../06/06/README.md#6-复核) |
| 06-06 | [06-07](../../../06/07/README.md#2-来源覆盖)／[停点](../../../06/07/README.md#5-缺口与下一步)／[回执](../../../06/07/README.md#6-复核) |
| 06-07 | [06-08](../../../06/08/README.md#2-来源覆盖)／[停点](../../../06/08/README.md#5-缺口与下一步)／[回执](../../../06/08/README.md#6-复核) |
| 06-08 | [06-09](../../../06/09/README.md#2-来源覆盖)／[停点](../../../06/09/README.md#5-缺口与下一步)／[回执](../../../06/09/README.md#6-复核) |
