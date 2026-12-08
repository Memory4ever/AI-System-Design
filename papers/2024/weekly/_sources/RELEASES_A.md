# 2024 Weekly 工程周源 A：GitHub Release / Tag

本表是周作者的来源导引，不是候选清单、逐版审阅或验收。范围为 PyTorch、Megatron-LM、DeepSpeed、verl、vLLM、SGLang、Triton language 的官方 GitHub。PyPI 原始事件由主协调另核；不重抓 Daily，不从此表推定某项尚未被 Daily 处理。

## 口径

- Release 对象按 [GitHub REST Releases 的 `published_at`](https://docs.github.com/en/rest/releases/releases#list-releases)，不拿 `created_at`、target commit、PR 合并、构建上传时间替代。先定北京时间自然日、周窗，再与 Daily 和同家族的其他时钟去重。裸 tag 与 Release 对象分开；ref 只证固定版本存在，轻量 tag 本身无可用的创建时钟。
- 全年 BJT 日历窗为 2024-01-01 至 2024-12-31，UTC 半开区间 `[2023-12-31T16:00:00Z, 2024-12-31T16:00:00Z)`。按 [Report 合同](../../../../docs/REPORT_CONTRACTS.md)，用汇编周日的 ISO 周编号：2024-W01 的材料窗从 2023-12-31 BJT 开始，2024-W52 结束于 2024-12-28 BJT；12-29 至 12-31 归 2025-01-05 汇编的 2025-W01，若有事件仍记日历年事实，不派发下一周。

## 1 月先行核查

UTC 为 API 原值，方括号是 BJT 日。无对象不等于无 tag、无 PR 或无其他渠道发布。W01 窗含 2023-12-31；W05 窗含 2 月 1–3 日。

| 周源 | 1 月对象（UTC → BJT） | 窗前 / 窗后最近对象（UTC → BJT） |
| --- | --- | --- |
| PyTorch | [v2.2.0](https://github.com/pytorch/pytorch/releases/tag/v2.2.0) `2024-01-30T17:58:51Z` [01-31, W05] | v2.1.2 `2023-12-15T01:59:57Z` [12-15] / v2.2.1 `2024-02-22T21:15:00Z` [02-23] |
| Megatron-LM | 无 Release 对象 | core_v0.4.0 `2023-12-14T23:18:34Z` [12-15] / core_v0.5.0 `2024-03-22T16:44:29Z` [03-23] |
| DeepSpeed | [v0.13.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.0) `2024-01-19T23:25:35Z` [01-20, W03]；[v0.13.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.1) `2024-01-23T23:01:37Z` [01-24, W04] | v0.12.6 `2023-12-21T00:46:35Z` [12-21] / v0.13.2 `2024-02-12T17:19:27Z` [02-13] |
| verl | 无 Release 对象 | 已到列表底，无较早对象 / v0.1rc `2024-11-01T05:10:23Z` [11-01] |
| vLLM | [v0.2.7](https://github.com/vllm-project/vllm/releases/tag/v0.2.7) `2024-01-04T01:36:53Z` [01-04, W01]；[v0.3.0](https://github.com/vllm-project/vllm/releases/tag/v0.3.0) `2024-01-31T08:07:57Z` [01-31, W05] | v0.2.6 `2023-12-17T18:35:42Z` [12-18] / v0.3.1 `2024-02-16T23:06:09Z` [02-17] |
| SGLang | [v0.1.5](https://github.com/sgl-project/sglang/releases/tag/v0.1.5) `2024-01-18T02:40:44Z` [01-18, W03]；[v0.1.6](https://github.com/sgl-project/sglang/releases/tag/v0.1.6) `2024-01-21T10:09:46Z` [01-21, W04] | 已到列表底，无较早对象 / [v0.1.11](https://github.com/sgl-project/sglang/releases/tag/v0.1.11) `2024-02-03T10:57:53Z` [02-03，仍属 W05] |
| Triton language | 无 Release 对象；下述 tag 有缺口 | Release 列表底为 v3.4.0 `2025-07-30T20:47:15Z` [07-31] |

- PyTorch v2.2.0 的 Highlights / Backwards Incompatible Changes 可定位 SDPA 的 FlashAttention-2 路径更新与 Windows 强制此后端的兼容边界、AOTInductor，以及 DeviceMesh/DTensor API 变更；不要把发布摘要的加速数字当服务端保证。
- DeepSpeed v0.13.0 的 release notes 具名列出 ZeRO-3 leaf module hook [#4966](https://github.com/deepspeedai/DeepSpeed/pull/4966)、MiCS 的 sequence data-parallel 路径 [#4926](https://github.com/deepspeedai/DeepSpeed/pull/4926)；v0.13.1 的独立补丁入口是 MoE 参数梯度缩放 [#4957](https://github.com/deepspeedai/DeepSpeed/pull/4957)，不是重报 FastGen。
- vLLM v0.2.7 的 Major Changes 指向分布式推理序列化开销变更及 Mixtral 量化的 TP 兼容；如核边界，KV cache 容量不足的启动检查见 [#2163](https://github.com/vllm-project/vllm/pull/2163)。v0.3.0 记 experimental prefix caching [#1669](https://github.com/vllm-project/vllm/pull/1669)；同一版本列出的 speculative decoding 第 1、2 部分只是分件，不能据此声称完整机制已可用。
- SGLang v0.1.5 指向调度参数 [#32](https://github.com/sgl-project/sglang/pull/32)；v0.1.6 指向 OpenAI 兼容服务接口 [#50](https://github.com/sgl-project/sglang/pull/50) 与选择/归一化 logprobs 修补 [#67](https://github.com/sgl-project/sglang/pull/67)。v0.1.5 notes 的比较基点是 v0.1.3；未将它和返回 404 的精确 refs `v0.1.0`、`v0.1.4`推成完整旧 tag 史。
- Triton [v2.1.0 ref](https://api.github.com/repos/triton-lang/triton/git/ref/tags/v2.1.0) 返回轻量 tag 指向 `da40a1e984bf57c4708daf603eb427442025f99b`；[v2.2.0 ref](https://api.github.com/repos/triton-lang/triton/git/ref/tags/v2.2.0) 返回 HTTP 404；官方仓库 [#3535](https://github.com/triton-lang/triton/issues/3535) 后来追问缺失的 GitHub release。二者都不提供 1 月 v2.2.0 的 GitHub 发布时刻。

## 全年分页覆盖与停止位置

2026-12-08 首次读取成功；表中是各页已发布非草稿对象数和按 `published_at` 实算的最早/最晚，不用页面显示顺序推时间。除 DeepSpeed、vLLM 外 p1 均无 `rel=next`；这两源的 p1 声明 next/last 都是 p2，实查 p2 无 next，且所有 p2 时间早于本批窗口。因此 2024 Release 对象只需从已探到的各源 p1 提取；分页已跨界或触底，不等于全年近邻/机制记录均已落盘。无额外页可用来替代裸 tag 检查。

| 官方 API（每页 100） | 实查页数与 UTC 最早 / 最晚 | 停位 |
| --- | --- | --- |
| [PyTorch p1](https://api.github.com/repos/pytorch/pytorch/releases?per_page=100&page=1) | 71：v0.1.1 `2016-09-01T05:01:36Z` / v2.15.0 `2026-10-28T17:09:49Z` | p1，跨前后界、无 next |
| [Megatron-LM p1](https://api.github.com/repos/NVIDIA/Megatron-LM/releases?per_page=100&page=1) | 53：v2.5 `2021-08-11T17:52:41Z` / core_v0.20.1 `2026-11-19T21:26:28Z` | p1，跨前后界、无 next |
| [DeepSpeed p1](https://api.github.com/repos/deepspeedai/DeepSpeed/releases?per_page=100&page=1) / [p2](https://api.github.com/repos/deepspeedai/DeepSpeed/releases?per_page=100&page=2) | p1 100：v0.5.7 `2021-12-01T01:16:33Z` / v0.20.2 `2026-11-28T22:22:02Z`；p2 22：v0.1.0 `2020-05-19T06:41:13Z` / v0.5.6 `2021-11-11T17:14:38Z` | p1 已跨前后界，p2 只验列表底 |
| [verl p1](https://api.github.com/repos/verl-project/verl/releases?per_page=100&page=1) | 17：v0.1rc `2024-11-01T05:10:23Z` / v0.10.0 `2026-12-03T05:41:04Z` | p1 触底于窗内，无更早 Release 对象 |
| [vLLM p1](https://api.github.com/repos/vllm-project/vllm/releases?per_page=100&page=1) / [p2](https://api.github.com/repos/vllm-project/vllm/releases?per_page=100&page=2) | p1 100：v0.2.1.post1 `2023-10-17T16:31:52Z` / v0.34.0 `2026-11-16T23:22:00Z`；p2 10：v0.1.0 `2023-06-20T06:28:07Z` / v0.2.1 `2023-10-16T20:01:21Z` | p1 已跨前后界，p2 只验列表底 |
| [SGLang p1](https://api.github.com/repos/sgl-project/sglang/releases?per_page=100&page=1) | 65：v0.1.5 `2024-01-18T02:40:44Z` / v1.0.0 `2026-12-04T22:25:32Z` | p1 触底于窗内，无更早 Release 对象 |
| [Triton p1](https://api.github.com/repos/triton-lang/triton/releases?per_page=100&page=1) | 8：v3.4.0 `2025-07-30T20:47:15Z` / v3.9.0 `2026-10-27T18:56:21Z` | p1 触底于窗后，2024 无公开 Release 对象；裸 tag 另核 |

### 已核的后续具名入口

| BJT 日（汇编周） | UTC / 官方 Release | 入口与边界 |
| --- | --- | --- |
| 2024-03-23 (W12) | `2024-03-22T16:44:29Z` / [Megatron core_v0.5.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.5.0) | Key Features: EP 与其他并行组合、dropless Top-K，以及多本地专家时的 GroupedGEMM；上一版 core_v0.4.0 已列 GPT MoE，不可宣称此版首次支持 MoE。 |
| 2024-11-01 (W44) | `2024-11-01T05:10:23Z` / [verl v0.1rc](https://github.com/verl-project/verl/releases/tag/v0.1rc) | 官方 tag/title 是 RC；API `prerelease=false` 不等于稳定承诺。此 Release note 不足以单独证明训练/rollout 机制。 |
| 2024-12-12 (W50) | `2024-12-11T16:14:55Z` / [verl v0.1](https://github.com/verl-project/verl/releases/tag/v0.1) | 从 RC 差分定位 vLLM v0.6.3 rollout 适配 [#33](https://github.com/verl-project/verl/pull/33)、单卡 executor 修补 [#9](https://github.com/verl-project/verl/pull/9) 与控制器路径移动 [#45](https://github.com/verl-project/verl/pull/45)；不据支持声明推 GPU 性能。 |

### 限流与恢复

- 全年逐事件提取重读首个 [PyTorch p1](https://api.github.com/repos/pytorch/pytorch/releases?per_page=100&page=1) 时返回 HTTP 403，`API rate limit exceeded`，`X-RateLimit-Remaining: 0`，`X-RateLimit-Reset: 1796710199`（2026-12-08 06:09:59 UTC / 14:09:59 BJT）。当次在第一源即停止，未换凭证、镜像或其他通道重试；此前成功的分页边界仍保留。
- 恢复条件：官方限流窗口结束后，同一公开入口从 p1 开始，按 `published_at` 先提取 2024 每源事件及年末最近邻（包含归 2025-W01 的年尾交界），再只为具名机制点读 release notes / 精确 tag 与相关 patch。除上述实查入口外，2–12 月的逐周事件和具体年末邻接尚不能据本表判为已核；Triton 仍需定点核 v2.3.x、v3.0.0、v3.1.0 及其相邻 tag，不能把项目 [RELEASE.md](https://github.com/triton-lang/triton/blob/main/RELEASE.md) 的 PyPI 表或 tag 目标 commit 日期当 GitHub 发布时钟。
- 周作者拿到确版后按自己周窗和对应已验收 Daily 定点去重，再按技术机制选读。常规点版不自动准入；同机制因不同渠道而有不同时间，不复制成多个家族。

## 正常窗口恢复：正式 Release 对象清单

2026-12-08 14:10 后使用此前受限的同一官方公开 API，未更换入口、凭证或服务。实取七个项目的所有可见发布分页（9 页）；下表只保留目标周窗日期及最近外界。条目是正式对象（原 `prerelease` 另标），不是正文审阅或当期所有软件分发。Triton 没有当年公开 Release 对象，裸 tag 与包分别处置；尚未做任何受限 old NCCL 的旁路查询。

北京时间来源窗口内实取 **85** 个命名 Release 对象。归 2025-W01 的 12-29～31 或其它窗外条目只用于确认相邻边界。

| 来源 | 实取页数 / 边界 | 原响应 SHA-256 |
| --- | --- | --- |
| PyTorch | [p1](https://api.github.com/repos/pytorch/pytorch/releases?per_page=100&page=1) 71 对象，3307202 bytes，末页 | `550c5cd811eecc2bf46616d07701ce8cca0b3890c31c6e70cf86a3781cd53d55` |
| Megatron-LM | [p1](https://api.github.com/repos/NVIDIA/Megatron-LM/releases?per_page=100&page=1) 53 对象，503612 bytes，末页 | `942f150dd6553f28ffc46b6e3360983c4737670ccca2dac4a3834defedb8ca14` |
| DeepSpeed | [p1](https://api.github.com/repos/deepspeedai/DeepSpeed/releases?per_page=100&page=1) 100 对象，567280 bytes，有后页；[p2](https://api.github.com/repos/deepspeedai/DeepSpeed/releases?per_page=100&page=2) 22 对象，46069 bytes，末页 | `faf0b580618c28c9fd612c3cd255bcfb66c402407548080f1f6bbc02978be6cd`；`fa9309f69dd8c729f3bcafe23529f2c0c496cc50bb6856aa0b00336971c4bfdc` |
| verl | [p1](https://api.github.com/repos/verl-project/verl/releases?per_page=100&page=1) 17 对象，536249 bytes，末页 | `e6a21666e837defa7ab62ebcd70e53920690e590b113ac1b0ddd381c116d33cc` |
| vLLM | [p1](https://api.github.com/repos/vllm-project/vllm/releases?per_page=100&page=1) 100 对象，3612120 bytes，有后页；[p2](https://api.github.com/repos/vllm-project/vllm/releases?per_page=100&page=2) 10 对象，89349 bytes，末页 | `77c7867d24abd5fe548f9c732b547ccf6ce744fea5faa4dcbd133704c88f3b4f`；`e24972cac973d70650b171ac3ff92951b97a9f8a659654c9037f416592ff99ee` |
| SGLang | [p1](https://api.github.com/repos/sgl-project/sglang/releases?per_page=100&page=1) 65 对象，2376297 bytes，末页 | `80d7d8cb2075342771d214c81ba04b7bf1b69984261f49e352502cb4dfc84f6d` |
| Triton | [p1](https://api.github.com/repos/triton-lang/triton/releases?per_page=100&page=1) 8 对象，190776 bytes，末页 | `503f58021ddef560b29ccfb23bfdaba1a803e669b4c3c97e0fc025fd22227cff` |

### 本窗逐周路由

| 汇编周 | 北京日 | 来源与版本 | `published_at` UTC | Release ID |
| --- | --- | --- | --- | --- |
| 2024-W01 | 2024-01-04 | vLLM [v0.2.7](https://github.com/vllm-project/vllm/releases/tag/v0.2.7) | `2024-01-04T01:36:53Z` | 135762759 |
| 2024-W03 | 2024-01-18 | SGLang [v0.1.5](https://github.com/sgl-project/sglang/releases/tag/v0.1.5) | `2024-01-18T02:40:44Z` | 137482922 |
| 2024-W03 | 2024-01-20 | DeepSpeed [v0.13.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.0) | `2024-01-19T23:25:35Z` | 137817752 |
| 2024-W04 | 2024-01-21 | SGLang [v0.1.6](https://github.com/sgl-project/sglang/releases/tag/v0.1.6) | `2024-01-21T10:09:46Z` | 137878977 |
| 2024-W04 | 2024-01-24 | DeepSpeed [v0.13.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.1) | `2024-01-23T23:01:37Z` | 138243967 |
| 2024-W05 | 2024-01-31 | PyTorch [v2.2.0](https://github.com/pytorch/pytorch/releases/tag/v2.2.0) | `2024-01-30T17:58:51Z` | 139160052 |
| 2024-W05 | 2024-01-31 | vLLM [v0.3.0](https://github.com/vllm-project/vllm/releases/tag/v0.3.0) | `2024-01-31T08:07:57Z` | 139270982 |
| 2024-W05 | 2024-02-03 | SGLang [v0.1.11](https://github.com/sgl-project/sglang/releases/tag/v0.1.11) | `2024-02-03T10:57:53Z` | 139763909 |
| 2024-W07 | 2024-02-11 | SGLang [v0.1.12](https://github.com/sgl-project/sglang/releases/tag/v0.1.12) | `2024-02-11T14:49:18Z` | 141536159 |
| 2024-W07 | 2024-02-13 | DeepSpeed [v0.13.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.2) | `2024-02-12T17:19:27Z` | 141658681 |
| 2024-W07 | 2024-02-17 | vLLM [v0.3.1](https://github.com/vllm-project/vllm/releases/tag/v0.3.1) | `2024-02-16T23:06:09Z` | 142422160 |
| 2024-W08 | 2024-02-22 | vLLM [v0.3.2](https://github.com/vllm-project/vllm/releases/tag/v0.3.2) | `2024-02-21T19:50:54Z` | 143050145 |
| 2024-W08 | 2024-02-23 | PyTorch [v2.2.1](https://github.com/pytorch/pytorch/releases/tag/v2.2.1) | `2024-02-22T21:15:00Z` | 143208965 |
| 2024-W08 | 2024-02-24 | DeepSpeed [v0.13.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.3) | `2024-02-23T22:58:03Z` | 143451988 |
| 2024-W09 | 2024-02-27 | DeepSpeed [v0.13.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.4) | `2024-02-26T23:52:05Z` | 143720493 |
| 2024-W09 | 2024-03-02 | vLLM [v0.3.3](https://github.com/vllm-project/vllm/releases/tag/v0.3.3) | `2024-03-01T20:58:44Z` | 144459643 |
| 2024-W10 | 2024-03-06 | DeepSpeed [v0.13.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.5) | `2024-03-06T01:16:25Z` | 144970607 |
| 2024-W10 | 2024-03-08 | DeepSpeed [v0.14.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.0) | `2024-03-08T01:10:38Z` | 145388109 |
| 2024-W11 | 2024-03-11 | SGLang [v0.1.13](https://github.com/sgl-project/sglang/releases/tag/v0.1.13) | `2024-03-11T12:52:58Z` | 145826359 |
| 2024-W12 | 2024-03-23 | Megatron-LM [core_v0.5.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.5.0) | `2024-03-22T16:44:29Z` | 147949118 |
| 2024-W13 | 2024-03-28 | PyTorch [v2.2.2](https://github.com/pytorch/pytorch/releases/tag/v2.2.2) | `2024-03-27T22:27:02Z` | 148742991 |
| 2024-W13 | 2024-03-30 | vLLM [v0.4.0](https://github.com/vllm-project/vllm/releases/tag/v0.4.0) | `2024-03-30T01:54:27Z` | 149072342 |
| 2024-W14 | 2024-04-03 | vLLM [v0.4.0.post1](https://github.com/vllm-project/vllm/releases/tag/v0.4.0.post1) | `2024-04-02T20:01:54Z` | 149464084 |
| 2024-W16 | 2024-04-16 | DeepSpeed [v0.14.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.1) | `2024-04-15T19:51:26Z` | 151242398 |
| 2024-W16 | 2024-04-20 | Megatron-LM [core_v0.6.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.6.0) | `2024-04-19T23:46:30Z` | 152021295 |
| 2024-W17 | 2024-04-24 | DeepSpeed [v0.14.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.2) | `2024-04-23T23:25:20Z` | 152495918 |
| 2024-W17 | 2024-04-24 | vLLM [v0.4.1](https://github.com/vllm-project/vllm/releases/tag/v0.4.1) | `2024-04-24T02:28:08Z` | 152510500 |
| 2024-W17 | 2024-04-25 | PyTorch [v2.3.0](https://github.com/pytorch/pytorch/releases/tag/v2.3.0) | `2024-04-24T16:12:17Z` | 152456612 |
| 2024-W19 | 2024-05-05 | vLLM [v0.4.2](https://github.com/vllm-project/vllm/releases/tag/v0.4.2) | `2024-05-05T04:31:08Z` | 154286641 |
| 2024-W20 | 2024-05-14 | SGLang [v0.1.16](https://github.com/sgl-project/sglang/releases/tag/v0.1.16) | `2024-05-14T00:36:05Z` | 155598260 |
| 2024-W22 | 2024-06-01 | vLLM [v0.4.3](https://github.com/vllm-project/vllm/releases/tag/v0.4.3) | `2024-06-01T00:25:13Z` | 158429210 |
| 2024-W23 | 2024-06-06 | PyTorch [v2.3.1](https://github.com/pytorch/pytorch/releases/tag/v2.3.1) | `2024-06-05T19:16:07Z` | 159004021 |
| 2024-W23 | 2024-06-06 | Megatron-LM [core_v0.7.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.7.0) | `2024-06-05T23:12:47Z` | 159091497 |
| 2024-W23 | 2024-06-08 | SGLang [v0.1.17](https://github.com/sgl-project/sglang/releases/tag/v0.1.17) | `2024-06-08T02:58:55Z` | 159462924 |
| 2024-W24 | 2024-06-12 | vLLM [v0.5.0](https://github.com/vllm-project/vllm/releases/tag/v0.5.0) | `2024-06-11T18:16:12Z` | 159947407 |
| 2024-W24 | 2024-06-13 | DeepSpeed [v0.14.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.3) | `2024-06-12T18:14:16Z` | 160148995 |
| 2024-W24 | 2024-06-14 | vLLM [v0.5.0.post1](https://github.com/vllm-project/vllm/releases/tag/v0.5.0.post1) | `2024-06-14T02:43:10Z` | 160406131 |
| 2024-W25 | 2024-06-22 | DeepSpeed [v0.14.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.4) | `2024-06-21T17:33:01Z` | 161715802 |
| 2024-W27 | 2024-07-04 | SGLang [v0.1.18](https://github.com/sgl-project/sglang/releases/tag/v0.1.18) | `2024-07-04T06:35:42Z` | 163944704 |
| 2024-W27 | 2024-07-06 | vLLM [v0.5.1](https://github.com/vllm-project/vllm/releases/tag/v0.5.1) | `2024-07-05T19:47:01Z` | 164206654 |
| 2024-W29 | 2024-07-14 | SGLang [v0.1.20](https://github.com/sgl-project/sglang/releases/tag/v0.1.20) | `2024-07-14T00:33:05Z` | 165324326 |
| 2024-W29 | 2024-07-16 | vLLM [v0.5.2](https://github.com/vllm-project/vllm/releases/tag/v0.5.2) | `2024-07-15T18:01:34Z` | 165504515 |
| 2024-W30 | 2024-07-23 | vLLM [v0.5.3](https://github.com/vllm-project/vllm/releases/tag/v0.5.3) | `2024-07-23T07:01:03Z` | 166642100 |
| 2024-W30 | 2024-07-24 | vLLM [v0.5.3.post1](https://github.com/vllm-project/vllm/releases/tag/v0.5.3.post1) | `2024-07-23T17:09:40Z` | 166753164 |
| 2024-W30 | 2024-07-25 | PyTorch [v2.4.0](https://github.com/pytorch/pytorch/releases/tag/v2.4.0) | `2024-07-24T18:39:28Z` | 166980913 |
| 2024-W30 | 2024-07-25 | SGLang [v0.2.0](https://github.com/sgl-project/sglang/releases/tag/v0.2.0) | `2024-07-25T15:58:24Z` | 167166014 |
| 2024-W30 | 2024-07-27 | SGLang [v0.2.5](https://github.com/sgl-project/sglang/releases/tag/v0.2.5) | `2024-07-26T19:56:44Z` | 167424165 |
| 2024-W31 | 2024-08-02 | SGLang [v0.2.9](https://github.com/sgl-project/sglang/releases/tag/v0.2.9) | `2024-08-02T08:55:00Z` | 168404687 |
| 2024-W32 | 2024-08-06 | vLLM [v0.5.4](https://github.com/vllm-project/vllm/releases/tag/v0.5.4) | `2024-08-05T22:38:28Z` | 168798361 |
| 2024-W33 | 2024-08-13 | Megatron-LM [core_r0.8.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_r0.8.0) | `2024-08-13T12:12:40Z` | 169954408 |
| 2024-W33 | 2024-08-16 | DeepSpeed [v0.14.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.5) | `2024-08-15T18:04:31Z` | 170410597 |
| 2024-W34 | 2024-08-23 | DeepSpeed [v0.15.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.0) | `2024-08-22T22:46:51Z` | 171572364 |
| 2024-W34 | 2024-08-24 | vLLM [v0.5.5](https://github.com/vllm-project/vllm/releases/tag/v0.5.5) | `2024-08-23T18:37:46Z` | 171724480 |
| 2024-W36 | 2024-09-05 | PyTorch [v2.4.1](https://github.com/pytorch/pytorch/releases/tag/v2.4.1) | `2024-09-04T19:59:29Z` | 173502660 |
| 2024-W36 | 2024-09-05 | vLLM [v0.6.0](https://github.com/vllm-project/vllm/releases/tag/v0.6.0) | `2024-09-04T23:35:42Z` | 173526855 |
| 2024-W36 | 2024-09-05 | DeepSpeed [v0.15.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.1) | `2024-09-05T01:30:51Z` | 173534019 |
| 2024-W37 | 2024-09-12 | vLLM [v0.6.1](https://github.com/vllm-project/vllm/releases/tag/v0.6.1) | `2024-09-11T21:44:44Z` | 174646306 |
| 2024-W37 | 2024-09-13 | vLLM [v0.6.1.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.1.post1) | `2024-09-13T04:40:28Z` | 174885040 |
| 2024-W37 | 2024-09-14 | vLLM [v0.6.1.post2](https://github.com/vllm-project/vllm/releases/tag/v0.6.1.post2) | `2024-09-13T18:35:43Z` | 175018870 |
| 2024-W38 | 2024-09-19 | SGLang [v0.2.13](https://github.com/sgl-project/sglang/releases/tag/v0.2.13) | `2024-09-19T10:08:50Z` | 170477363 |
| 2024-W38 | 2024-09-19 | SGLang [v0.3.0](https://github.com/sgl-project/sglang/releases/tag/v0.3.0) | `2024-09-19T10:09:00Z` | 173404672 |
| 2024-W39 | 2024-09-26 | vLLM [v0.6.2](https://github.com/vllm-project/vllm/releases/tag/v0.6.2) | `2024-09-25T21:50:41Z` | 176943356 |
| 2024-W40 | 2024-10-03 | SGLang [v0.3.2](https://github.com/sgl-project/sglang/releases/tag/v0.3.2) | `2024-10-02T17:19:13Z` | 178059312 |
| 2024-W41 | 2024-10-10 | DeepSpeed [v0.15.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.2) | `2024-10-09T17:46:05Z` | 179166120 |
| 2024-W42 | 2024-10-15 | vLLM [v0.6.3](https://github.com/vllm-project/vllm/releases/tag/v0.6.3) | `2024-10-14T20:20:28Z` | 179889527 |
| 2024-W42 | 2024-10-18 | PyTorch [v2.5.0](https://github.com/pytorch/pytorch/releases/tag/v2.5.0) | `2024-10-17T16:26:53Z` | 179392892 |
| 2024-W42 | 2024-10-18 | vLLM [v0.6.3.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.3.post1) | `2024-10-17T17:26:12Z` | 180506198 |
| 2024-W43 | 2024-10-22 | SGLang [v0.3.4.post1](https://github.com/sgl-project/sglang/releases/tag/v0.3.4.post1) | `2024-10-22T04:30:03Z` | 181136099 |
| 2024-W43 | 2024-10-23 | DeepSpeed [v0.15.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.3) | `2024-10-22T21:12:28Z` | 181318910 |
| 2024-W43 | 2024-10-24 | Megatron-LM [core_r0.9.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_r0.9.0) | `2024-10-24T10:30:36Z` | 181691272 |
| 2024-W44 | 2024-10-30 | PyTorch [v2.5.1](https://github.com/pytorch/pytorch/releases/tag/v2.5.1) | `2024-10-29T17:58:24Z` | 182364274 |
| 2024-W44 | 2024-11-01 | verl [v0.1rc](https://github.com/verl-project/verl/releases/tag/v0.1rc) | `2024-11-01T05:10:23Z` | 183051632 |
| 2024-W45 | 2024-11-09 | DeepSpeed [v0.15.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.4) | `2024-11-08T16:26:20Z` | 184401290 |
| 2024-W46 | 2024-11-15 | vLLM [v0.6.4](https://github.com/vllm-project/vllm/releases/tag/v0.6.4) | `2024-11-15T07:32:45Z` | 185580353 |
| 2024-W46 | 2024-11-16 | vLLM [v0.6.4.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.4.post1) | `2024-11-15T17:50:06Z` | 185679675 |
| 2024-W47 | 2024-11-22 | SGLang [v0.3.6](https://github.com/sgl-project/sglang/releases/tag/v0.3.6) | `2024-11-22T11:36:16Z` | 186858799 |
| 2024-W48 | 2024-11-26 | DeepSpeed [v0.16.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.0) | `2024-11-25T20:10:44Z` | 187397816 |
| 2024-W49 | 2024-12-04 | SGLang [v0.4.0](https://github.com/sgl-project/sglang/releases/tag/v0.4.0) | `2024-12-04T02:14:48Z` | 188835152 |
| 2024-W49 | 2024-12-06 | DeepSpeed [v0.16.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.1) | `2024-12-05T21:46:05Z` | 189283746 |
| 2024-W50 | 2024-12-12 | verl [v0.1](https://github.com/verl-project/verl/releases/tag/v0.1) | `2024-12-11T16:14:55Z` | 190245692 |
| 2024-W51 | 2024-12-18 | vLLM [v0.6.5](https://github.com/vllm-project/vllm/releases/tag/v0.6.5) | `2024-12-17T23:10:37Z` | 191294648 |
| 2024-W51 | 2024-12-19 | DeepSpeed [v0.16.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.2) | `2024-12-18T17:51:35Z` | 191502303 |
| 2024-W52 | 2024-12-26 | SGLang [v0.4.1](https://github.com/sgl-project/sglang/releases/tag/v0.4.1) | `2024-12-25T23:27:01Z` | 192321537 |
| 2024-W52 | 2024-12-27 | vLLM [v0.6.6](https://github.com/vllm-project/vllm/releases/tag/v0.6.6) | `2024-12-27T00:12:05Z` | 192424384 |
| 2024-W52 | 2024-12-27 | vLLM [v0.6.6.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.6.post1) | `2024-12-27T06:24:26Z` | 192444604 |

### 相邻窗外对象

| 北京日 | 汇编周 | 来源与具名版本 | `published_at` UTC |
| --- | --- | --- | --- |
| 2023-12-15 | 2023-W50 | Megatron-LM [core_v0.4.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.4.0) | `2023-12-14T23:18:34Z` |
| 2023-12-15 | 2023-W50 | PyTorch [v2.1.2](https://github.com/pytorch/pytorch/releases/tag/v2.1.2) | `2023-12-15T01:59:57Z` |
| 2023-12-18 | 2023-W51 | vLLM [v0.2.6](https://github.com/vllm-project/vllm/releases/tag/v0.2.6) | `2023-12-17T18:35:42Z` |
| 2023-12-21 | 2023-W51 | DeepSpeed [v0.12.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.12.6) | `2023-12-21T00:46:35Z` |
| 2025-01-22 | 2025-W04 | DeepSpeed [v0.16.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.3) | `2025-01-21T22:30:14Z` |
| 2025-01-27 | 2025-W05 | vLLM [v0.7.0](https://github.com/vllm-project/vllm/releases/tag/v0.7.0) | `2025-01-27T05:50:13Z` |
| 2025-01-30 | 2025-W05 | PyTorch [v2.6.0](https://github.com/pytorch/pytorch/releases/tag/v2.6.0) | `2025-01-29T17:18:54Z` |
| 2025-02-14 | 2025-W07 | SGLang [v0.4.3](https://github.com/sgl-project/sglang/releases/tag/v0.4.3) | `2025-02-14T02:50:47Z` |
| 2025-02-15 | 2025-W07 | verl [v0.2](https://github.com/verl-project/verl/releases/tag/v0.2) | `2025-02-15T15:18:59Z` |
| 2025-02-18 | 2025-W08 | Megatron-LM [core_r0.10.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_r0.10.0) | `2025-02-17T17:31:57Z` |
| 2025-07-31 | 2025-W31 | Triton [v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) | `2025-07-30T20:47:15Z` |

本清单释放的是正式对象的时间筛选。每周仍须核实际版本机制、同族与 Daily 去重，以及 Books 决定。
