# W41 正式周报独立复核

复核者：Carver。主协调写正式周报。Carver 曾准备首批发现和作者可复用的证据定位，本轮按主协调委派独立核正式稿，直接复取确版、重算 wheel，不把原线索附件当第二份独立证明。

## 三项确版与 Books

| 候选 | 实际核查、反侧及处置 |
| --- | --- |
| Transformers v4.45.2（10-08） | 对读 [v4.45.1 DynamicCache](https://github.com/huggingface/transformers/blob/v4.45.1/src/transformers/cache_utils.py#L363-L445)与 [v4.45.2](https://github.com/huggingface/transformers/blob/v4.45.2/src/transformers/cache_utils.py#L365-L450)。原按可选层数预建空列表，新版保过时入口而不预建，只有写入越过层时补空项，未写长度为 0。0 长度不等有真实缓存，未外推到 StaticCache 或节约 KV 字节。[Ch45 读取前不变量](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#每次读取前必须满足的状态不变量)已有有效状态/消费者分责，无写入。 |
| DeepSpeed v0.15.2（10-10） | 复核 [engine](https://github.com/deepspeedai/DeepSpeed/blob/v0.15.2/deepspeed/runtime/engine.py#L3689-L3724)与 [Stage3](https://github.com/deepspeedai/DeepSpeed/blob/v0.15.2/deepspeed/runtime/zero/stage3.py#L2787-L2928)：ZeRO-3、未启现有 parameter offload、搬出不支持 NVMe，实际精确 FusedAdam 类；`lp_grads` 有值搬移而 `contiguous_grad_buffer` 仅保 meta 布局，回载后者的 `empty_like` 不是旧值恢复。non-blocking reload 末仍同步。亲读 [Ch41 Offload](../../../../../books/part-04-training-system/41-deepspeed.md#offload-的工作集问题)及相邻 10Cache/ReFlow：缺确版手动 API 例证，不缺 buffer 与传输/消费完成的通用检查；该静态例证未支持新的通用调度、持久化或 checkpoint 保证。仅报告成立，无 Books 要写。 |
| SGLang 0.3.3.post1（10-11） | 实取两枚官方 wheel，计算 SHA-256 与 PyPI 相等，按新增、删除或字节变化复算合计 14 个 `.py` 路径；controller、server、server_args、schedule_batch、sampling_batch_info 的 wheel 内容均与 tag 对应文件字节相等。[controller L79–154](https://github.com/sgl-project/sglang/blob/v0.3.3.post1/python/sglang/srt/managers/data_parallel_controller.py#L79-L154)固定每 DP rank 的 TP 组、各组 scheduler IPC 与共用 detokenizer，启动 pipe 等待就绪。默认 RR，最短队列函数直接抛 `NotImplementedError`，参数定义不等可执行策略；单机限制保留。[Ch51](../../../../../books/part-05-inference-system/51-sglang.md#framework-到-engine-的配置适配不能静默丢弃参数)已有配置传递与执行边界，W23 已评旧静态 DP，不重复评分。 |

SGLang 两枚 wheel SHA-256：0.3.3 `983f90f9a81482d976eb27e03e8b309383e2b765e58ff43199db6ac6d849af3c`；0.3.3.post1 `5bbfbf36c556b1215cb5bc444b3b614eb08e82bba8494e75549c84221698cd43`。只复算路径与定点机制，未逐项审完 14 个文件的所有变更。

## 来源与分层复核

- 七份日报逐日核标头、北京前一自然日、完成和 §6；定点读回 10-08 的 OpenReview 四项旧线索与 10-12 未触发条目，不开暂停入口或重跑日报。A 的 DeepSpeed、B 的 Transformers 与 PyPI 的两枚 SGLang 时钟分账；阅读 A/B 已复得列表的页末条件，不把 Release 空窗当整仓零。
- 技术纠错/反例：核 #1634 实际只清已无约束的当前批 FSM 列表，后续 mask 消费有该列表门槛；并存但不是 DP 机制。定点抽查 #1607 device 配置传入 runner、#1579 图像输入适配，只接受局部接线事实，不据此增列通用设备支持或多图能力。
- 机构/复用四例：Mistral 10-09 产品档与 10-16 技术正文另计；Prime 10-11 开训已入 10-12 Daily，11-29 不回填；π₀ 10-31 与 World Labs 12-02 均在窗后，较晚目录底部不证明本窗无材料。未重新遍历全机构历史页，风险材料未开正文。
- 已验的终态保留仅包括日报指定原件、OpenReview 的当期公开材料、NCCL 对应版本和公开日期、Triton 裸 tag 同期公开时钟及另外隔离的暂停入口；这些不承担候选/Books 或无遗漏断言。
