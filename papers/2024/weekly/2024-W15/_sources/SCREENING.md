# 2024-W15 来源与代表性排除

窗口北京时间 2024-04-07～2024-04-13，UTC 半开区间 `[2024-04-06T16:00:00Z, 2024-04-13T16:00:00Z)`，周日 04-14 汇编。七个报告日为 04-08～04-14；全部逐份核窗、完成状态和非作者 root 的 §6。复用原 Daily 证据与处理判断；不回溯重做日报，不使用 Catchup。先行送独立校准的是「已核范围零新增、保留工程 A」及下面具名排除；独立回执尚未收到。

## 机构具名线索

- **Mixtral 8x22B：** [HF 仓日期记录](https://huggingface.co/api/models/mistral-community/Mixtral-8x22B-v0.1/commits/main)中社区仓初见 `42a1ba7ede3e491b47fc3fdc4a61b7ebff9442e1`，UTC `2024-04-10T13:00:16Z`，北京 04-10；[确版文件树](https://huggingface.co/mistral-community/Mixtral-8x22B-v0.1/tree/42a1ba7ede3e491b47fc3fdc4a61b7ebff9442e1)有 config、转换脚本、权重 shards，非空仓，不下载块。另一社区 `-original` 仓先有空/README 提交，后有分批权重上传，不从这两个时间推同一首官方发布。[官方仓](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/tree/76fa59362cd95eb633a4e419c24364c90674966c) Release 240417 为 `2024-04-17T13:45:38Z`，与[官文](https://mistral.ai/news/mixtral-8x22b/)相同北京日期。两固定 config 都有 MixtralForCausalLM、56 层、6144 hidden、8/2 expert、48/8 Q/KV heads、声明 65,536 position；不以字段相同证明 tensor/tokenizer 二进制等价、等质量或已验证长窗。旧 [Mixtral 论文 v1](https://arxiv.org/abs/2401.04088v1)已说明 Top-2 MoE；[04-11 Daily 发现记录](../../../04/_sources/daily-20240411/DISCOVERY.md)已审定社区镜像仅作制品线索。未得能把 04-17 的成本/质量对照和 Instruct/API 倒回 W15 的证据，且尺寸本身不是新路由。保持原去处，不写 Ch21 或 Ch59。
- **Ai2 The Illusion of State in State-Space Models：** [v1](https://arxiv.org/abs/2404.08819v1)提交 `2024-04-12T21:30:06Z`（周五 17:30 EDT，晚于 14:00 截止），[公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)给最早名义批次纽约 04-15 20:00 = 北京 04-16 08:00。[精确 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2404.08819)实返 `client=arxiv.content`、`state=findable`、`registered=2024-04-16T03:53:05.000Z`，最晚北京时间 04-16 11:53:05；单日夹定的 arXiv 公告日期不是具体发布时间，也不排除较早演讲。[作者 04-01 演讲页](https://www.youtube.com/watch?v=4-VXe1yPDjk)明示正文将稍后上 arXiv，演讲不替代 W15 的公开正文。只交接 04-16 所在周路由，不重开其他 Daily，也不转为本周候选。
- **Google Cloud / Intel：** [04-10 Daily](../../../04/10/README.md#4-证据与知识整合)已收 GKE 多 host serving group、RecurrentGemma 与 Gaudi 3 的各自原件和边界，[04-11 Daily](../../../04/11/README.md#4-证据与知识整合)已收 Gemma 部署组合实测。不是把机械重复公告加成新家族。[04-12 Daily](../../../04/12/README.md#4-证据与知识整合)的 Gemma v2 是新评价而非重新公开旧权重；本周不改变原 Books 决定。

## 工程时间边界及停点

| 项目 | 取得的具名边界 | 结论限度 |
| --- | --- | --- |
| PyTorch | [v2.2.2](https://github.com/pytorch/pytorch/releases/tag/v2.2.2) `2024-03-27T22:27:02Z`；[v2.3.0](https://github.com/pytorch/pytorch/releases/tag/v2.3.0) `2024-04-24T16:12:17Z` | 北京 03-28、04-25，非 W15；不是正式对象逐项提取 |
| Megatron | [core_v0.5.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.5.0) `2024-03-22T16:44:29Z`；[core_v0.6.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.6.0) `2024-04-19T23:46:30Z` | 03-23、04-20；不把旧 wheel 重报为本周 |
| DeepSpeed | [v0.14.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.0) `2024-03-08T01:10:38Z`；[v0.14.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.1) `2024-04-15T19:51:26Z` | 03-08、04-16；近邻对象本身不证明本周全表 |
| vLLM | [v0.4.0.post1](https://github.com/vllm-project/vllm/releases/tag/v0.4.0.post1) `2024-04-02T20:01:54Z`；[v0.4.1](https://github.com/vllm-project/vllm/releases/tag/v0.4.1) `2024-04-24T02:28:08Z` | 04-03 与 04-24，前者的首包在 04-04；不拼两种时钟 |
| SGLang / Triton | [PyPI 年度账](../../_sources/PYPI.md)的 SGLang 03-23 与 05-13 相邻包、Triton 04-05 2.3.0 | 无 W15 包事件或正式 GitHub 对象；Triton 裸 tag 日期层仍独立保留 |
| FlashInfer | [B 的正式对象](../../_sources/RELEASES_B.md) 03-08 v0.0.3、05-02 v0.0.4 | 官方 Release 档夹窗，非主支 commit 检查 |
| Transformers / Ray / KServe | [B 的 3–4 月行](../../_sources/RELEASES_B.md#2024-04)：4.39.3→4.40、2.10→2.11、0.12.0→0.12.1 | 三对均夹住窗口，没有把邻周 release 搬入本周 |

[工程 A 恢复后的共享实际对象清单](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)已有七源 9 页，本窗在逐周路由无正式对象；PyPI W14 后直接到 W16 的结果独立，不用它替代 A。未重发 A 请求。Triton 裸 tag 与 B 的 NCCL 旧 Release 403 仍按原条件恢复，不用这一零命中推断它们。

## 按需来源与 Books

- llama.cpp 三日的实际触发和合入 patch 沿 [04-08](../../../04/08/README.md#4-证据与知识整合)、[04-09](../../../04/09/README.md#4-证据与知识整合)、[04-14](../../../04/14/README.md#4-证据与知识整合)；包括原 Ch44 整合和 Ch49 已有覆盖，Books 与独立记录不重置。
- OpenReview 只复用 [04-09 Daily](../../../04/09/README.md#2-来源覆盖)的 DPFM 精确短版；暂停身份不访问。JAX 复用 [04-10](../../../04/10/README.md#2-来源覆盖)已核无当窗版本的条件；TensorRT-LLM 复用 [04-08](../../../04/08/README.md#2-来源覆盖)对 #1413 的用户报告处置，正式 0.9 的发布在下周。
- MLCommons、CRFM/HELM、LM Evaluation Harness、MLSys、USENIX、TorchTitan、Kubeflow、llm-d、Gateway Inference Extension、Kueue、DeepEP、DeepGEMM、A2A 未从本轮具名材料发现新触发，不为规则存在而重扫。04-10 GKE 多 host 不触发其他同类平台全站。
- 无 W15 新写书。Ch21 已将 Top-K、参数容量与执行分账，旧路由放在更大权重的事实不是新规则；Ch44 的语法/接口区分实际由 04-14 Daily 写入并有独立回执，W15 不重复写；JetStream 实验与发布按 Daily 原处置。其余外部缺件只限 README §5 的定点恢复。
