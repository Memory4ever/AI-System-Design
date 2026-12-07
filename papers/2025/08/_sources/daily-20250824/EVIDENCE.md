# 08-24 Daily 作者证据与 Books 判断

只核 08-23 BJT 窗内事件。本页链到 PR 原说明、不可变 commit patch、发布产物；未执行构建、设备正确性测试或性能复现。[CALIBRATION](CALIBRATION.md) 记录主会话的首批准入校准、四份 patch 与两处 Books 差额复核，不是整日报验收。

## 同一项目家族：llama.cpp

四个证据单元对应五个窗内事件：`#15427` 主线/产物与 `#15524` 公开提案为同一机制的两段；`#15489`、`#15440`、`#15494` 各为其独立主线/产物事件。合并及同 SHA 发布合计一次，不重计旧 PR 首公开，也不因此审查窗口外 release。

### #15427 → #15524：把 MoE 索引并行与矩阵指令能力拆开

- [#15427 作者说明](https://github.com/ggml-org/llama.cpp/pull/15427)、[b6251](https://github.com/ggml-org/llama.cpp/releases/tag/b6251)、[精确合并 patch](https://github.com/ggml-org/llama.cpp/commit/330c3d2d21b55bca5517db7d2eea2ea8f131df4a.patch) 的 `mul_mm.comp`、`mul_mm_cm2.comp`：将按 expert 收集 row ID 的工作分摊到整个 workgroup；各 subgroup 投票，前面 subgroup 的命中数与本 subgroup 内 exclusive count 决定共享表写入位置，之后再同步消费。以更多并行减逐行收集开销，支付 subgroup/workgroup 同步和共享空间；不是新的模型路由，也不减少专家权重本身。作者同 RTX 5090 / Vulkan / NV_coopmat2 / FA on / `ngl=99` 的单 `llama-bench` `pp512` 前后比较，模型为 Qwen3-30B-A3B Q2_K、DeepSeek-V2-Lite Q4_K_M、gpt-oss-20b MXFP4；不与下一提案的不同机器与量化口径拼接。作者示例为单运行器 prompt 吞吐，不具备 serving batch、并发和 SLO，不证明质量、bitwise 或其他形状。输出长度为 0。
- [#15524 原帖](https://github.com/ggml-org/llama.cpp/pull/15524#issue-3348111826) 11:55:32Z 公开；[其 commits](https://github.com/ggml-org/llama.cpp/pull/15524/commits) 中 [170a0ae 精确初始 patch](https://github.com/ggml-org/llama.cpp/commit/170a0ae4ac8c6e83f6cb5434a20fb002a40e2540.patch) 与 `fe591d2` 编译告警修正都在原帖前，能证提案的窄增量：在非 coopmat 路径可有独立 subgroup ballot 能力分支，旧分支仍存在；不证明只要设备报告 ballot 任意形状都能走。首帖当前有编辑标记，所列作者 before/after（如 Radeon Pro VII、Vulkan/FA off、Qwen3-30B-A3B Q2_K、pp512）没有把测量认领到精确初始 patch，故不采用其速度数字为窗内结果，不以此证明 ROCm 等价。
- **有具体反证才加读：** `0c822f0`（08-24 08:17:03Z）与 `034da0a`（08-24 08:39:21Z）才补完整 subgroup/control 和最小 size 限制；[随后 #15565](https://github.com/ggml-org/llama.cpp/pull/15565) 又修选择条件。它们只用于限制窗内说法，不计作本窗事件、不采 b6264 或最终门槛。窗内提案与首个已发布 coopmat 分支分别保留。
- **Books：待写。** `INFER-TENSORRT-LLM` [Ch49 可移植语义和闭环验证](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#执行计划的下一阶段可移植语义局部精度与闭环验证) 已讲后端/kernel legality 与性能分开，但没有这一组「路由索引原语与矩阵指令可独立择路」的明确反例。主会话准写形状/能力受限的短例；只限可选执行路径，不写厂商排名和最终支持矩阵。

### #15489：按别名和临时区约束同步

- [PR 原说明](https://github.com/ggml-org/llama.cpp/pull/15489)、[b6254](https://github.com/ggml-org/llama.cpp/releases/tag/b6254)、[精确 patch](https://github.com/ggml-org/llama.cpp/commit/289bf4113ef5c02d8f5eb0cf2d86683d8b8bc4d9.patch) 中 `ggml_vk_sync_buffers`、图节点提交前 `overlaps_unsynced` 和 `prealloc_*_need_sync`：前态有多处同步，即便后继不依赖旧工作也可能被串行化；本版保未同步读/写列表，同一 device buffer 的 tensor/view 区间冲突时才插入相关同步，另检查 split-K、解量化等复用临时区。仍保必要屏障；是允许可重叠，不是分队列也不是保证重叠。视图与融合节点、保守区间和临时区追踪的正确性是额外责任。
- 对照为作者 PR 的 RTX 5090/Vulkan、FA on、`ngl=99`、`-p 0 -n 128 -r 20` 单 `tg128` 吞吐表；含 DeepSeek-R1-Distill-Llama-8B Q4_K_M、Qwen3-30B-A3B Q2_K 等量化配置。不能从 aggregate 吞吐识别实际 overlap、队列行为或单项改动因果；无 trace/数值回归证据可支持全算子、全驱动正确性，服务并发、batch/SLO 不适用，完整版本锁定和 evaluator 为 `Not Disclosed`。不采用局部速度数字。
- **Books：已有覆盖。** `INFER-TENSORRT-LLM` [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 中以「要在运行前比较这些 schedule」开头、标记为 `SF-2026-ARXIV-2607-11262` 的 tile graph 段已明确：没有数据依赖也不得覆盖仍有读者的有限 buffer；同步/生命周期正确与可重叠成本分开。本件提供动态图运行时的具体版本实现，不改变该约束，报告留例。

### #15440：WebGPU 量化可执行域

- [PR 核心说明](https://github.com/ggml-org/llama.cpp/pull/15440)、[b6249](https://github.com/ggml-org/llama.cpp/releases/tag/b6249)、[精确 patch](https://github.com/ggml-org/llama.cpp/commit/45363632cbd593537d541e81b600242e0b3d47fc.patch) 中 `ggml_webgpu_tensor_misalignment`、`ggml_webgpu_tensor_align_offset`、`ggml_backend_webgpu_device_supports_op` 的 `GGML_OP_MUL_MAT` 分支与 WGSL 模板：在满足 storage buffer offset 的 base 上绑定，另外把 logical tensor/view 在其中的偏移传给 shader，按已支持格式选择解包。作者将 MXFP4 缺口归于 buffer alignment，并指出无原生 BF16、Q8_1 未获该测试入口覆盖；不能由文件能加载推合法执行，也不把尚未实现当 WebGPU 永远不可能。
- 旧版本作为运算覆盖基线，PR 的 `test-backend-ops` 及评论只支撑已宣布的 case/限制；作者报告 Metal CI 有与此改动归因不明的 NaN，不作本增量正确或错误的证明。没有同设备、同精度的完整模型质量/端到端对照；硬件/模型、输入输出长度、batch、并发、SLO 不作推定。
- **Books：已有覆盖。** `INFER-TENSORRT-LLM` [Ch49 从表示压缩到可执行路径](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) 已把设备、格式、实际加载/解包以及可运行 kernel 分成资格条件；版本化 dtype 清单只留日报。

### #15494：结构化输出必须嵌在模型消息协议中

- [PR 原例](https://github.com/ggml-org/llama.cpp/pull/15494)、[b6248](https://github.com/ggml-org/llama.cpp/releases/tag/b6248)、[精确 patch](https://github.com/ggml-org/llama.cpp/commit/32732f2459a598606055f0403f0e4ec148d06d68.patch) 的 `common_chat_params_init_gpt_oss` 与 Jinja dispatch：之前 schema 存在时绕过 Harmony 特化，generic grammar 示例的数组元素畸形；补丁允许可选 analysis 包装，再在 final channel 的 payload 上施加 schema，外层消息协议和内部 schema 一起进入语法。这不是让所有 token 服从 JSON，也不是把解析合法当任务正确。
- 作者仅给相同提示单例前后输出，没有统计、等待开销或 schema 覆盖。补丁内后续 tool 分支仍能改写 grammar，不把 JSON+tool 任意组合的优先级视为已验。模型尺寸/权重精度、硬件、固定长度、batch/concurrency 和线上 SLO 均 `Not Disclosed` 或不适用单例。
- **Books：待写。** `INFER-SGLANG` [Ch51](../../../../../books/part-05-inference-system/51-sglang.md) 已讲 grammar/tokenizer 与 lexer/span state；主会话准补「同一序列中协议包络与 payload 的约束作用域分离」的短例和 tools 组合限制，不改 Ch49 或重复讲 grammar 编译。

## 交给主人安排的具体拟稿

- Ch49：**硬件能力不是一个布尔值。** MoE 的索引压紧用 subgroup vote/prefix，专家矩阵计算可用或不用 cooperative matrix；部署资格要分别测两部分及 tile/参与者条件，不具备时保留原索引及矩阵路径。#15427/b6251 是已发布的局部优化，#15524 是后端覆盖扩展的初稿，不拿后续修订填补初稿的合法域。仅由 owner 在独立核对差额后写入。
- Ch51：**输出 schema 只约束其拥有的载荷。** 生成流包含模型原生角色/通道标志时，先明确外层 message 协议，再将 schema 约束施加给 final payload；analysis 与 tool event 有独立语法。工具并用、模型协议版本和 stop/parse 仍须单测。这是模型消息包络与用户请求 schema 的组合边界，不把 JSON 示例当线上普适验收。
