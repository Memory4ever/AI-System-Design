# W23 版本证据与 Books 处置

[独立准入回执](FIRST_PASS.md#独立准入回执)先于本页作者落稿。日期取 [Release A](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B](../../_sources/RELEASES_B.md#2024-06) 的正式对象；[PyPI 首件](../../_sources/PYPI.md#2024-w23)只旁证分发，未重复拉取。未实跑历史测试或 benchmark。

| 项目 | 正式对象 UTC | PyPI 首件 UTC | 两者各转 BJT |
| --- | --- | --- | --- |
| KServe v0.13.0 | 06-05 13:38:29Z | 06-05 13:38:55.765039Z | 06-05 |
| Megatron core_v0.7.0 | 06-05 23:12:47Z | 06-05 23:09:03.912120Z | 06-06 |
| PyTorch v2.3.1 | 06-05 19:16:07Z | 06-05 16:39:11.615367Z | 06-06 |
| Ray 2.24.0 | 06-06 18:16:36Z | 06-06 18:13:49.463921Z | 06-07 |
| SGLang v0.1.17 | 06-08 02:58:55Z | 06-08 02:54:30.413242Z | 06-08 |

## Megatron 的 tracker

[训练侧确版 L301–374](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.7.0/megatron/training/checkpointing.py#L301-L374)的 async 开关显式拒绝 legacy 和非 `torch_dist` 格式，仍先构造状态字典并调用分片保存；异步时登记 rank 0 的迭代 tracker 写入作为 finalize 回调，非异步路径在分布式 barrier 后直接更新。[确版队列 L97–119](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.7.0/megatron/core/dist_checkpointing/strategies/async_utils.py#L97-L119)跨 rank 检查 writer 进程是否仍活着；[L179–205](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.7.0/megatron/core/dist_checkpointing/strategies/async_utils.py#L179-L205)按队首轮询、出队后依序跑 finalize，再核对 call index。进程完成/回调顺序不是介质 durability 证明；tracker 直接打开写入，也不授原子替换、多 writer 或失败恢复保证。前台状态生成、末尾 barrier 和写盘费用仍存在。

`TRAIN-CHECKPOINT` 的 [Ch35 提交顺序](../../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-应像事务一样提交)及[异步保存](../../../../../books/part-04-training-system/35-checkpoint.md#异步保存移动了-pause而没有删除-io)已区分快照、在途写、完成与更新 latest；只报道这版 callback 如何落实时序，不写书。

## PyTorch 的 FSDP root guard

[v2.3.0 `_verify_state_dict`](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/distributed/checkpoint/state_dict.py#L277-L291)要求发现至少一个已标记的 FSDP root；[#121544](https://github.com/pytorch/pytorch/pull/121544.diff)与 [v2.3.1 同函数](https://github.com/pytorch/pytorch/blob/v2.3.1/torch/distributed/checkpoint/state_dict.py#L320-L332)显示删除的是预先存在的 `_is_root` 门槛，每个 FSDP module 的 state 对象断言仍在。[确版测试](https://github.com/pytorch/pytorch/blob/v2.3.1/test/distributed/checkpoint/test_state_dict.py#L570-L583)（[#127069](https://github.com/pytorch/pytorch/pull/127069.diff)）在至少两 GPU、1D CUDA mesh、未做训练 forward/backward 或优化器步进时对 model/optimizer 两个 getter 做不抛异常测试；注释明确 FSDP state dict 会触发初始化。它不比较张量数值或完整恢复，不证明任意 mesh、2D FULL 或 optimizer step 后的正确性。同属 checkpoint 资格纠错，不合并 [W13 的另一个 guard](../../2024-W13/README.md#4-证据与知识整合)或重复评分。

`TRAIN-CHECKPOINT` 的 [Ch35 实际恢复验收](../../../../../books/part-04-training-system/35-checkpoint.md#load-成功不等于-restore-正确)已区分装载 API 成功与可继续训练；局部门槛删除不改变完整性合同，不写书。

## Ray Dashboard 上传

[#45282](https://github.com/ray-project/ray/pull/45282.diff)在 [确版 `JobHead`](https://github.com/ray-project/ray/blob/ray-2.24.0/dashboard/modules/job/job_head.py#L262-L276)先 await 完整读取报文，再将同步 GCS 包上传交给该类的[专用线程池](https://github.com/ray-project/ray/blob/ray-2.24.0/dashboard/modules/job/job_head.py#L159-L168)，handler 仍等待上传结果。它改变阻塞调用的执行位置，未取消读取缓冲、排队或对上传结果的等待；不证明流式上传、作业提交变成后台、吞吐或尾延迟改善。正式发行所列 [#45430](https://github.com/ray-project/ray/pull/45430)是 Serve vLLM 示例，不替该入口背书。5 分标准，仅报告作业入口局部边界。

## SGLang 静态 DP

[#480](https://github.com/sgl-project/sglang/pull/480.diff)和 [v0.1.17 `manager_multi.py`](https://github.com/sgl-project/sglang/blob/v0.1.17/python/sglang/srt/managers/controller/manager_multi.py#L73-L128)是静态拓扑：各 DP worker 获得一段按 TP 宽度划分的连续 GPU ID，启动循环实际串行；并行启动较慢只是源码注释，不是本周测得。轮询是分布基线；最短队列仅观察 Python request queue 的 `qsize()`，不计已取出的生成工作、prefix locality 或实时 GPU 余量。移除死 worker 时只把还在其队列内的请求移回候选队列，无法证明已经开始或返回的请求无丢失、无重复。没有本周等负载吞吐、延迟或故障注入数据。

`INFER-SGLANG` 的 [Ch51 配置与执行职责](../../../../../books/part-05-inference-system/51-sglang.md#framework-到-engine-的配置适配不能静默丢弃参数)和[本地 prefix 调度](../../../../../books/part-05-inference-system/51-sglang.md#prefix-tree-怎样节省-work)已分开运行时配置、同步组和缓存调度；此处只是早期副本入口排队，不是 DP attention、RadixAttention 变化或通用实时负载调度，不写书。

## KServe stable：不重计 RC 机制

- **排除已处理 #3558。** [W19 RC0](../../2024-W19/README.md#kserve-0130-rc0)已审模型与 tokenizer revision 分开传递，且区分 #3475。作者对照 RC0 [生成模型](https://github.com/kserve/kserve/blob/v0.13.0-rc0/python/huggingfaceserver/huggingfaceserver/generative_model.py#L199-L226)、RC1 [同路径](https://github.com/kserve/kserve/blob/v0.13.0-rc1/python/huggingfaceserver/huggingfaceserver/generative_model.py#L205-L229)和 stable [同路径](https://github.com/kserve/kserve/blob/v0.13.0/python/huggingfaceserver/huggingfaceserver/generative_model.py#L207-L234)：分开的 revision 参数三版都有。[stable 测试](https://github.com/kserve/kserve/blob/v0.13.0/python/huggingfaceserver/huggingfaceserver/test_model.py#L204-L216)仍用同一个 commit，不是任意配对或原子绑定验证。stable [正式说明](https://github.com/kserve/kserve/releases/tag/v0.13.0)再列 #3558，不是 stable 新机制。[W21 RC1](../../2024-W21/README.md#kserve-0130-rc1)已审另一个 #3603 RawDeployment 策略；#3517 查重同核见 [W17 backport](../../2024-W17/README.md#4-证据与知识整合)，不叠计。
- **已独立准入的确版重要修订。** [#3718 精确 diff](https://github.com/kserve/kserve/pull/3718.diff)显示 RC1 [L135–159](https://github.com/kserve/kserve/blob/v0.13.0-rc1/python/huggingfaceserver/huggingfaceserver/__main__.py#L135-L159)的上游架构探测在给定 ID 时已用 `model_id`，进入 vLLM 后却向 engine 给 `model_dir or model_id`；stable [L140–164](https://github.com/kserve/kserve/blob/v0.13.0/python/huggingfaceserver/huggingfaceserver/__main__.py#L140-L164)把后者换成 `model_id or model_dir`，保留 `args.revision = args.model_revision`。主协调后来实读原 diff L9–12，通过同家族重要修订、不重复评分。只有进该分支、两个参数均非空且指向不同对象时才改变来源；不扩到 HF loader、tokenizer 匹配、后端兼容或已有模板都受益。[Ch61](../../../../../books/part-06-ai-infrastructure/61-kserve.md#control-plane-与-data-plane)已有制品身份分责，覆盖成立，不写 Books。#3718 已完成受影响审阅，不重计 #3558。
- **保留已验收 Daily 的公开时钟。** 06-02 官文及镜像由 `24.05.rc11` 到 `1.0.0`、缓存路径改为 `/mnt/models/cache` 的实际样例差分，归 [06-03 Daily](../../../06/03/README.md#4-证据与知识整合)的 NIM 家族，非 KServe 控制器变更；日报仅用 06-05 stable 作日期边界，未把样例重计为控制器或本周 #3718。
