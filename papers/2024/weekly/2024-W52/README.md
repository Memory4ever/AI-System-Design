# Weekly Research — 2024-W52

**规范：** V3
**窗口：** 2024-12-22 ～ 2024-12-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T15:03:50+08:00

## 1. 结论

七份已验 Daily 确认 DeepSeek-V3 首发、转换修订及 vLLM v0.6.6 原生支持各有真实时钟，本周不重列。四个周级家族分别处理 FlashInfer SM90 prefill 分派、KServe 节点缺目录重制备、vLLM post1 的量化 MoE 纠错及 V1 生命周期反侧，以及 SGLang post1 新交付的语法输入。SGLang 的 LPM 前缀降优先已在 W51；补丁的 DFS 尾附不在本周确版，不另报。Books 不改；§6 已通过独立终验。

## 2. 来源覆盖

逐份核对 [12-23](../../12/23/README.md)、[12-24](../../12/24/README.md)、[12-25](../../12/25/README.md)、[12-26](../../12/26/README.md)、[12-27](../../12/27/README.md)、[12-28](../../12/28/README.md)、[12-29](../../12/29/README.md) 为相邻前一北京时间自然日、完成且 §6 通过；复用[实际覆盖](../_sources/DAILY_REUSE.md#2024-w52)和[触发](../_sources/DAILY_TRIGGERS.md)，不重扫。周源来自[机构目录停点](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[恢复 A 九页 85 个对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[B 年底索引](../_sources/RELEASES_B.md#2024-12)和[分发账](../_sources/PYPI.md#2024-w52)，原件时钟见[证据](_sources/EVIDENCE.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 7/7 从各 Daily 已验记录复用 | 已检查 | 限所链原入口与日窗 |
| SRC-ANTHROPIC | 7/7 从各 Daily 已验记录复用 | 已检查 | 限所链原入口与日窗 |
| SRC-GOOGLE-AI | 7/7 从各 Daily 已验记录复用 | 已检查 | 限所链原入口与日窗 |
| SRC-META-AI | 7/7 从各 Daily 已验记录复用 | 已检查 | 限所链原入口与日窗 |
| SRC-QWEN | 7/7 从各 Daily 已验记录复用 | 已检查 | 限所链原入口与日窗 |
| SRC-DEEPSEEK | 7/7；12-26 首发、12-27 转换纠错、12-28 README 小修各复用对应日报 | 已检查 | 不由兼容说明或语法小修重复计家族 |
| SRC-MOONSHOT | 7/7 从各 Daily 已验记录复用 | 已检查 | 限所链原入口与日窗 |
| SRC-TENCENT-HUNYUAN | 七份均依授权未访问 | 受阻 | 只有用户明确恢复才可定点重开 |
| SRC-ZAI | 7/7 继承日级官档缺口，12-28 CogAgent 具名制品实读另见原 Daily | 受阻 | 同期机构目录；不否定已见个案 |
| SRC-BYTEDANCE-SEED | 7/7 从各 Daily 已验记录复用 | 已检查 | 限所链原入口与日窗 |
| SRC-BAIDU-ERNIE | 7/7 从各 Daily 已验记录复用 | 已检查 | 限所链原入口与日窗 |
| SRC-XIAOMI-MIMO | 7/7，这条公开发布线起于次年 | 不适用 | 不外推别的组织项目 |
| SRC-MINIMAX | 7/7 继承实际日级目录缺口 | 受阻 | 只接具名同期版本或带日签的机构目录 |
| SRC-ARXIV | 7/7 日级原公告与圣诞停刊时钟复用 | 已检查 | 不用 Catchup，不从无公告推机构无发布 |
| SRC-MISTRAL | News 可见年尾到 11-18，release-notes 连到 2025-01；复用现有跨度 | 已检查 | 不证明其余权重与产品档无事件 |
| SRC-AI2 | 2024 Papers 定向页及 Research 82–117 跨年 | 已检查 | 目录收录年份不是正文首公开 |
| SRC-BLACK-FOREST-LABS | 官站 sitemap 四条 2024 文章，最近具名 Tools 在 11 月 | 已检查 | 仅可恢复官稿，历史 Research 不是完整档 |
| SRC-PHYSICAL-INTELLIGENCE | 10-31 π₀ 与次年 01-16 FAST 夹可见窗口 | 已检查 | 不据两卡否定其它入口 |
| SRC-WORLD-LABS | 12-02 与次年 09-16 两可见 Research 卡夹界 | 已检查 | 仅当前可见机构 Research |
| SRC-SSI | Updates 09-04 与 2025-07-03 仅非技术线索 | 受阻 | 缺可定日的 2024 技术公开档 |
| SRC-REFLECTION-AI | Blog/News 可见卡自 2025/2026，2024 无可读官方技术档 | 受阻 | 需同期官方原稿，不按目录空缺判不适用 |
| SRC-AMI-LABS | 2026-03-10 才公开启动此项目 | 不适用 | 限该公开发布线 |
| SRC-THINKING-MACHINES | 现官网卡到 2025，不足 2024 | 受阻 | 同期原稿或可定日官方起点 |
| SRC-PRIME-INTELLECT | 11-29 与次年 01-06 的可见 blog 近邻 | 已检查 | 不外推全部项目 |
| SRC-SAKANA-AI | Blog 双语本窗 12-24 具名卡，限已读目录与发布工件 | 已检查 | 只按当期实质技术差额判断，不以招聘等目录卡充候选 |
| SRC-RECURSIVE | 2026 首次公开发布线 | 不适用 | 不外推成立或前身 |
| SRC-MIND-LAB | 自我介绍 2025-12-01 后的公开研究线 | 不适用 | 不外推前身 |
| SRC-SAND-AI | Research 可见最早 2025-04-21，具名仓无同期原件 | 受阻 | 只以同期研究工件重开 |
| SRC-EVERMIND | Blog 最早可定日卡是 2025-11-18 | 受阻 | 2024 自有原稿或目录 |
| SRC-METR | Research 可见 11-22 到 2025-01-31 夹界 | 已检查 | 仅通用评价，风险流程不打开、不采用 |
| SRC-PYTORCH | 恢复的 A 与分发账本窗无该源对象 | 已检查 | 限正式对象及分发 |
| SRC-MEGATRON-LM | 恢复的 A 与分发账本窗无该源对象 | 已检查 | 限正式对象及分发 |
| SRC-DEEPSPEED | 12-19 v0.16.2 窗前；本窗 A/包无对应条目 | 已检查 | 限正式对象及分发 |
| SRC-VERL | 12-12 v0.1 窗前；本窗 A/包无对应条目 | 已检查 | 不推主线 |
| SRC-VLLM | 12-27 v0.6.6、v0.6.6.post1，正式对象与首包分别记；Daily 定点触发只查 V3 兼容 | 已检查 | 兼容沿 12-28 Daily，另核 post1 纠错 |
| SRC-SGLANG | 12-26 v0.4.1 GitHub 与包；12-28 只有 0.4.1.post1 包记录，三枚相邻 wheel 与正式 tag 做确版对照 | 已检查 | #2442 的 DFS 收簇不在确版；只有 12-28 的新增语法差额入 §3 |
| SRC-TRITON-LANGUAGE | 正式 Release 到页底为 2025；本窗共享分发无对应条目 | 受阻 | 仅旧裸 tag 的同期公开时钟，不能用提交补 |
| SRC-FLASHINFER | B 12-23 v0.2.0.post1；与 W51 v0.2.0 做确版差分 | 已检查 | 不重报 JIT 与 graph 一般设计 |
| SRC-NCCL | [旧档具名恢复](../_sources/RELEASES_B.md#nccl-旧档与受阻)在原入口搜得 404 | 受阻 | 缺具名对象的同期公开时钟；不否定 tag 或其它事件 |
| SRC-HF-TRANSFORMERS | B 12-17 v4.47.1 窗前，A/B/PyPI 所分入口本窗未列 Transformers 正式对象或包 | 已检查 | 不推开发史 |
| SRC-KSERVE | B 12-25 v0.14.1、同日官方包；Node CR 与重下载定点 | 已检查 | 不把 0.14.1 当首个 LocalModel 控制面 |
| SRC-RAY | B 12-04 ray-2.40.0 窗前，正式对象及 PyPI 本窗未列 | 已检查 | 不推开发史 |
| SRC-MCP | B 12-24 Python v1.2.0rc1 与同日分发；FastMCP 集成确版 | 已检查 | SDK RC 不是协议发布 |
| SRC-OPENREVIEW | 七份 Daily 均未触发，无新增具名周级线索 | 未触发 | 不替代普通会议历史扫描；暂停项不访问 |

## 3. 候选与判断

四项已有独立准入记录；SGLang 与 vLLM 的新增确版反侧已定点回读，整周通过。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer v0.2.0.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post1) | 2024-12-23 | 重要修订：SM90 paged/ragged prefill 的计划形态传到 AOT/JIT 分派；[W51 原家族](../2024-W51/README.md#3-候选与判断)，不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L518) 已区分固定地址与轮次工作描述，保版本例 |
| [KServe v0.14.1](https://github.com/kserve/kserve/releases/tag/v0.14.1) | 2024-12-25 | 重要修订：节点本地目录与已成功 Job 不再互相代证，缺目录可重新制备；[W40 原家族](../2024-W40/README.md#3-候选与判断)，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-KSERVE` [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#发布流量与回滚) 的 readiness/放量边界与 Ch59 的制品验收 |
| [vLLM v0.6.6.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.6.post1) | 2024-12-27 | 修复 FusedMoE 与其它量化方法的路由参数接口；独立的 V1 取消差额只限请求收尾；2 + 2 + 2 = 6 | 深入完成 | 仅报告：两个版本局部纠错，不扩 Ch49 量化契约或 Ch42 生命周期 |
| [SGLang 0.4.1.post1](https://pypi.org/project/sglang/0.4.1.post1/#files) | 2024-12-28 | 重要修订：[W51 同项目分发家族](../2024-W51/README.md#3-候选与判断)，只计已交付的 EBNF 输入与互斥规则；LPM/DFS 不重列，不重复评分 | 深入完成 | 仅报告：版本接口和 XGrammar 的范围，不改 [Ch51 结构化 runtime](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) |

## 4. 证据与知识整合

### [FlashInfer v0.2.0.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post1)

[确版 plan L745–779、L834–838](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.0.post1/include/flashinfer/attention/scheduler.cuh#L745-L838)把 `same_schedule_for_all_heads` 序列化并从 `vec[7]` 读回；当 `max_num_works_per_head > 4096` 就只为一个 query head 迭代生成共享调度，非跳过其余 head 的 attention。[基版到 post1 差分](https://github.com/flashinfer-ai/flashinfer/compare/v0.2.0...v0.2.0.post1.diff)的 `csrc/batch_prefill_sm90.cu` 将该字段传到 ragged/paged 两种 SM90 分派，AOT 与 JIT 都实例化两支。工作区、布局、CUDA Graph 里的工作描述仍需分别核；不推任意 GPU、回放兼容或端到端速度，不重报 W51 基础机制。

### [KServe v0.14.1](https://github.com/kserve/kserve/releases/tag/v0.14.1)

原发布列 [#3978 节点 CR](https://github.com/kserve/kserve/pull/3978)与 [#4095 重下载](https://github.com/kserve/kserve/pull/4095.diff)等。后者的 `localmodelnode/controller.go` 按节点和模型定位 Job，按真实目录存在与历史状态分支；目录存在且历史成功可保 `ModelDownloaded`，缺目录不再仅沿用历史成功，可能重建 Job。目录存在不验证内容/digest，Job 成功不是 Predictor 确已载入，更不能签 ready、上传回滚或生产故障恢复。Ch61/Ch59 已拆消费与制品状态，不另建 owner。

### [vLLM v0.6.6.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.6.post1)

[v0.6.6 FusedMoE 调用方 L511–522](https://github.com/vllm-project/vllm/blob/v0.6.6/vllm/model_executor/layers/fused_moe/layer.py#L511-L522)统一传 `scoring_func` 和 `e_score_correction_bias`，[#11547](https://github.com/vllm-project/vllm/pull/11547.diff)令 AWQ/GPTQ Marlin、compressed-tensors 和 experts INT8 等受影响接口接收并传给 `select_experts`。只证受影响的签名和消费点，不证明新算法、全硬件兼容或数值一致。[12-28 已验 Daily](../../12/28/README.md#4-证据与知识整合)已处理 v0.6.6 支持 DeepSeek-V3 和外部转换器；此处仅补其它量化 MoE 的 post1 回归。

同版 [#11534](https://github.com/vllm-project/vllm/pull/11534.diff)只采 V1 的请求生命周期：原版在输出处理任务里批量处理 stream 回调留下的取消；post1 用每请求队列，`generate()` 遇 `asyncio.CancelledError` 调 `abort(request_id)`，向 core 传取消再清 detokenizer/本地队列，晚到输出只在队列仍登记时才投递。该静态路径不证明所有断开均触发取消、已派发计算即时停止或 KV 已回收；不另评分，不从 V1 预览扩到 V0。另一个 [#10192](https://github.com/vllm-project/vllm/pull/10192.diff)是可选 Run:ai safetensors loader 接入，固定制品与加载器接口在 Ch35/59 已覆盖，不另作新加载算法。

### [SGLang 0.4.1.post1](https://pypi.org/project/sglang/0.4.1.post1/#files)

[W51 0.4.0.post2](../2024-W51/README.md#4-证据与知识整合)已有真实/临时树分责、两个默认 32 阈值和 LPM 降权。[#2442](https://github.com/sgl-project/sglang/pull/2442.diff)的 DFS 过滤并尾附仅见于该差分；[v0.4.1 tag L144–171](https://github.com/sgl-project/sglang/blob/v0.4.1/python/sglang/srt/managers/schedule_policy.py#L144-L171)、0.4.1 及 0.4.1.post1 的实际 wheel 都没有让 DFS 读降权集合，递归后仍直接 `q.extend(last_node_to_reqs[cur_node])`。因此 12-26 只保发布覆盖，不主张 DFS 本周已交付。12-28 官方 post1 的实际差额是 `sampling_params.py` 增 EBNF 且与 regex/JSON schema 互斥，XGrammar 路径调用 `compile_grammar`；只取本地支持组合，不向其它后端或全链约束效果推广。见[工件与源码位置](_sources/EVIDENCE.md#sglang-确版及反侧)。

### 跨日复用

[12-27 Daily](../../12/27/README.md#3-候选与判断)的 V3 首发已就双向微批和 MTP 写入 Ch38/Ch18；[12-28 Daily](../../12/28/README.md#3-候选与判断)是跨分片 scale 修复与原生加载入口；[12-29 Daily](../../12/29/README.md#3-候选与判断)的 CogAgent 默认精度反复亦归原日。窗口截至 12-28，不把 12-29 以后的材料拿来补本周。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理；确版回查见 §6。

**本窗终态保留项：** 各日报已有具名缺口以原 §5 的当期可定日目录或确版定点重开；周级缺档只接 §2 所列的同期机构官档与 NCCL/Triton 具名公开时钟。混元及指定 OpenReview 只按原授权。外部保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 12-23～12-29 七份日报、原 V3 权重及修订的归属，A/B 与 PyPI 独立时钟；逐件检查 FlashInfer SM90 计划参数读写及两种 dispatch、KServe #4095 节点目录与重建 Job、vLLM #11547 量化方法参数与 #11534 V1 取消路径。取 0.4.1 与 post1 wheel 校验 SHA，DFS 确实直接扩展节点请求，不采用 #2442 未交付行为；post1 才见 EBNF 字段及编译，非第二次确认 LPM。抽检 MCP RC 是打包/集成而非新协议，原日报 V3 不重计。无 Books 修改；V3 校验通过，未跑历史 GPU 服务。
