# W15 独立终验

复核者：Mencius（非 W15 作者、非 Ch27 写入者）。Raman 已在周报 §5 明确移交；仅复核本窗 2025-04-06～12（北京时间），04-13 汇编。结论：通过。未运行训练、模型、服务或 GPU；不访问暂停源、不绕过访问限制。

## 覆盖和八个家族

先前逐份实读 Daily 04-07～13 的路径、日期、前一日窗口与 §6，七份均完成且非作者通过；[日级复用](DAILY_REUSE.md) 不合计候选、不重扫日源。原 [周源停止点](WEEKLY_SOURCES.md)、[发布时钟](RELEASES.md)、[旧稿具名归并](LEGACY_SPOTS.md) 经独立检查；目录、候选早稿、制品绑定和权限缺口由周报 §5 隔离，不算覆盖无遗漏。

最终 §3 中有八个唯一家族（六项标准、两项深入），均与 §4 和原件吻合。复用已确认未变的七项证据复核：SGLang post4 的 A/B 包装未由实际调用点跨 batch 拆用；Transformers 保留 #37414 的首位 cache position/chunk 取下标，#37416 只移除 Llama 4 模型的 FA2 声明，同家族两个修订不重评分；Triton 区分 v3.2.0 已有 lowering 与 v3.3.0 架构分支；OLMoTrace 的逐字检索不证明训练消费或因果；Megatron 是实际 RC 的训练端 DeepEP 路径及配置限制，不借推理 hook 解释；VAPO 只采用 v1 actor 长度适配和移除对照；量化论文保质量域、输出长度及外部 TPOT 代理口径。精确位置见 [八项原件](EVIDENCE.md)。

代表性排除按理由保留独立抽检：日期界（vLLM 0.8.4 的 GitHub 04-14 和 PyPI 04-15，两钟皆窗外；GigaTok、Seaweed、MineWorld v1 的 arXiv 公告都是 04-14）；重复或无独立增量（已审 vLLM 0.8.3、Mistral RAG judge 复用 TruLens 三轴与已有结构化输出）；版本/撤回信号（VAPO v2 纯编辑，New #130/REBEL 不以猜测填早稿，日级 2D-Curri-DPO 与 Ring-Lite-Distill 已按官方撤回内容关闭报告证据）；构建/行为区分（独立用四个 PyPI x86_64 wheel 的 ZIP 目录核 NCCL 基础包与两组 post1：头文件的大小/CRC 未变、动态库大小/CRC 已变，但无同构建源码和行为说明）。安全排除复用作者/日报已有限定的处置，未展开原件。旧稿其余无信号条目不作全量语义重审；暂缓和外部缺口不计零。

## TTT 定点复核

[exact v1](https://arxiv.org/html/2504.05298v1) 的 [producer DOI](https://api.datacite.org/dois/10.48550/arXiv.2504.05298) 为 `arxiv.content`、`findable`：v1 提交 `04-07T17:56:31Z`，依当时日程名义最早 `04-08T00:00:00Z`，登记最晚 `04-08T03:45:38Z`。独立复算的区间完整落在北京时间 04-08，登记不是实际公告分钟。作者的 CS New #821 快照定位及散列留在 [来源记录](EVIDENCE.md#one-minute-video-generation-with-test-time-training)；本次对同快照定点复取返回 429，未重复请求或换路径绕过，不将作者快照算作独立复取成功。项目页、公告、论文和后来发表不另计已采家族。

重读 §3.1–3.5、§4、表 1/3、图 6、限制和有关附录。约三秒一段的 local attention 加双向 TTT 在已知整序列的扩散计算中跨段处理；64-token 更新后读出使用同一个更新态，不认证因果 streaming。63 秒同轮 TTT-MLP 1033、滑窗 999、Gated DeltaNet 991；18 秒淘汰轮 Gated DeltaNet 1032、TTT-MLP 1004。比较同轮相对排序，参测集合不同，不直接相减两轮分数、不推通用阈值。63 秒时 TTT-MLP 推理/微调约耗 Gated DeltaNet 的 1.4/2.1 倍，full attention 11/12 倍是作者估计；不把动画人评当物理真实性，不把成本倍率当生产吞吐。核过 [Ch22 可写记忆及生命周期](../../../../../books/part-02-model/22-long-context.md#将写入变成学习过程test-time-memory-的目标与生命周期)和 [Ch25 的可见/隐藏状态区分](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#视觉连贯不证明模型保存了不可见状态)，保留作为报告反例，不改 Books。

## Ch27 独立写后

实际回读 [TRAIN-DATA 正文与邻接](../../../../../books/part-04-training-system/27-data.md#provenance-必须追踪到派生记录与-token而不只停在数据集版本) 和 [Review notes](../../../../../books/part-04-training-system/27-data.md#review-notes)，与 [PRE 的逐字正文和末注](BOOKS_PRE.md)相符。段落位于原 `SF-2026-ARXIV-2606-12385` marker 之后、下一节之前；末注仅增加 OLMoTrace 来源，附近其他家族不属于本周写入。正/阴性证据、训练谱系、因果反事实、披露资格和成本均分开，未写受限摘录。实际 POST 通过。
