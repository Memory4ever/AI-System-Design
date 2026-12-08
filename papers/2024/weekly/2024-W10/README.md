# Weekly Research — 2024-W10

**规范：** V3
**窗口：** 2024-03-03 ～ 2024-03-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:31:34+08:00

## 1. 结论

03-10 周日汇编。训练分片在生产端发出拷贝不是消费端已可取参；部署端低比特产物已经交付也不是各阶段都消费同一种低比特表示。DeepSpeed 的二级分片正确性补丁与同周 FastGen 的 FP6 权重入口解决的是不同问题；FlashInfer 的 FP8 decode 和 prefill 回转 FP16 又是独立的缓存执行边界。

已复用七份完成且独立通过的 Daily。四个新增发布家族均通过独立首批准入；整周证据和来源终验仍待。Ch41 的 W10 窄段已通过独立 PRE 和 POST；Ch30 经独立确认仅报告。NCCL 2.20.5 的明确修复仅留版本边界，不把它解释为新的 collective。

## 2. 来源覆盖

[七日复用与首批证据](./_sources/EVIDENCE.md)、[工程 A 恢复后的 W10 切片](./_sources/EVIDENCE.md#正式-release-a-恢复后的-w10-切片)、[机构目录与历史缺口](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[工程周源 B](../_sources/RELEASES_B.md)、[PyPI 本周切片](../_sources/PYPI.md#2024-w10)。只采用成功取得并与本窗交集的范围；Release 对象不代替版本审阅。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日官方已验收记录 | 已检查 | 仅已验范围，未重抓 |
| SRC-ANTHROPIC | 03-05 日报 Claude 3 的精确官发与使用边界；其余日级覆盖复用 | 已检查 | 仅公开机制，不补未披露量化或训练 |
| SRC-GOOGLE-AI | 复用七日 DeepMind 与 Google Research 已验当期记录 | 已检查 | 逐日档案的证据权限仍以各日报为准 |
| SRC-META-AI | 复用七日 Blog/FAIR 的具名和相邻记录 | 已检查 | 不把实际日期夹界当无遗漏 |
| SRC-QWEN | 复用完整七日的日频检查 | 已检查 | 限日级实际入口 |
| SRC-DEEPSEEK | 复用七日已验的官发与具名材料 | 已检查 | 限实际所见切片，不用窗外 DeepSeek-VL 回填 |
| SRC-MOONSHOT | 复用七日平台与公开版本线，03-07/08 两份日报保留早期档差额 | 受阻 | 对应 03-06/07 来源窗缺同期技术档 |
| SRC-TENCENT-HUNYUAN | 七日均明确用户暂停 | 受阻 | 不访问等价材料，只有授权明确恢复才重开 |
| SRC-ZAI | 复用七日具名记录 | 受阻 | 原研究历史层按日报恢复条件 |
| SRC-BYTEDANCE-SEED | 七日实际目录；03-04 报告的 Seed 官页互补证据 | 受阻 | 补到的语言版本不代完整同期层 |
| SRC-BAIDU-ERNIE | 复用当期官页及具名项目 | 受阻 | 不由当前入口推历史为零 |
| SRC-XIAOMI-MIMO | 七份日报的公开启动边界 | 不适用 | 不以之后站点倒填 |
| SRC-MINIMAX | 复用日级具名与公开源边界 | 受阻 | 仅缺同期目录才定点恢复 |
| SRC-ARXIV | 复用日级公告 New/Cross/修订及周末依据；仅定点补 `2401.14112` 版本差 | 已检查 | 限已审主题与公告，不用 Catchup；具名缺件不能当零 |
| SRC-MISTRAL | News 02-26→04-17、Release notes 02-26→03-28；实际历史卡夹窗 | 已检查 | 可见官档无独立周内增量，不推仓库零变化 |
| SRC-AI2 | Research `o=99/108` 跨 02-23→03-20，加 Papers 2024 主题过滤；OLMo 家族不搬日 | 已检查 | Papers 是出版索引，不证明逐日完整；仅按窗口补具名后续 |
| SRC-BLACK-FOREST-LABS | 官方起点 08-01 与 FLUX.1 同发 | 不适用 | 仅这条公开发布线未启动 |
| SRC-PHYSICAL-INTELLIGENCE | Research 只到 10-31 π₀ 原型，未找到本周原目录 | 受阻 | 需要同期原目录或具名原件；不写未存在 |
| SRC-WORLD-LABS | Research 12-02、News 2024 年早侧外链按来源索引区分 | 受阻 | 未取同期机构技术目录，不以个人演讲补 |
| SRC-SSI | 官方主页和 Updates 的公开边界见索引 | 受阻 | 未得带日期的早期启动原件；不假定本窗不存在 |
| SRC-REFLECTION-AI | Blog/Newsroom 的早侧实际止点晚于本窗 | 受阻 | 无同期官方目录；不重开风险正文 |
| SRC-AMI-LABS | 官网明示 2026-03-10 official launch | 不适用 | 不拿成员前身项目补 |
| SRC-THINKING-MACHINES | Connectionism 与 News 只恢复到 2025 所见历史 | 受阻 | 缺可定日官方公开起点或同期原件 |
| SRC-PRIME-INTELLECT | 官方 Blog 最早可见 04-23 | 受阻 | 未找到 03 月可定日官方研究层，不以 04 月反推 |
| SRC-SAKANA-AI | 同页相邻 02-02 与 03-21 卡，英文/日文同族去重 | 已检查 | 可见目录无本周新技术卡，不等所有仓库无变化 |
| SRC-RECURSIVE | 官方公开起点在 2026 | 不适用 | 只限该公开发布线 |
| SRC-MIND-LAB | 官方研究线 2025-12-01 Introducing Mind Lab | 不适用 | 不倒填母机构制品 |
| SRC-SAND-AI | Research 最早 2025-04-21，所查官方组织和 release 未恢复本窗 | 受阻 | 不拿空目录或后续 MAGI 替同期层 |
| SRC-EVERMIND | Blogs 可定日早侧是 2025-11-18 | 受阻 | 无同期目录或原件，不推未存在 |
| SRC-METR | Research 可见 02-29 Task Standard→03-15 档，夹住本周 | 已检查 | 只比日期和良性主题；不访问风险任务 |
| SRC-PYTORCH | 恢复后的官方 A 分页验至末页，W10 无 Release 对象 | 已检查 | 限已返回正式对象，不概括源码、tag 或分发 |
| SRC-MEGATRON-LM | 恢复后的官方 A 分页验至末页，W10 无 Release 对象 | 已检查 | `core_v0.5.0` 属 W12，不移入 |
| SRC-DEEPSPEED | 两页均取得，W10 恰有 0.13.5、0.14.0；对象 ID 和 UTC 时钟已入账，均已有具名证据 | 已检查 | 只补时钟，原候选日期、证据与 Books 决定不变 |
| SRC-VERL | 恢复后的官方 A 分页验至末页，W10 无 Release 对象 | 已检查 | 正式对象起点 11-01 `v0.1rc`，不推仓库早期不存在 |
| SRC-VLLM | 恢复后的两页无 W10 Release 对象；0.3.3 属 W09，0.4.0 属 W13 | 已检查 | 不用提交或包时钟替换 Release |
| SRC-SGLANG | 恢复后的正式清单无 W10 对象，0.1.13 属 W11 | 已检查 | 仅限定正式对象，不扩主分支 |
| SRC-TRITON-LANGUAGE | 恢复后的正式清单无 2024 Release 对象；包当窗无对应 | 受阻 | 仅裸 tag 公开时钟仍缺，不把正式对象空当无源码 |
| SRC-FLASHINFER | 共享 B 成功完整分页，本周 v0.0.3；定点读 #156 与 tag | 已检查 | 限公开发行和确版路径，不出性能保证 |
| SRC-NCCL | 2.20.5 NVIDIA 档案及同日 cu11/cu12 PyPI 首件；官方 API 恢复后八个具名旧对象均 404，含 `v2.20.5-1` | 受阻 | 仅该旧 Release 对象当前不可取得；不影响独立厂商档及分发证据 |
| SRC-HF-TRANSFORMERS | 共享 B，4.38.2 03-01→4.39.0 03-21；PyPI 本窗无新件 | 已检查 | 限公开发行，不扩散到全部 PR |
| SRC-KSERVE | 共享 B 全年 Release 表本周无；0.12.0 稳定版 02-26，另核包表 | 已检查 | 不从 release 空推源码无变化 |
| SRC-RAY | 共享 B，2.9.3 02-23→2.10.0 03-22；本周无公开 Release/包 | 已检查 | 不推开发提交无变化 |
| SRC-MCP | 共享 B 显示注册协议及 SDK 可定日公开线从 2024-10 开始 | 不适用 | 限该正式公开线，不倒用后版规范 |
| SRC-OPENREVIEW | 复用 Daily 的具名 RT-Sketch／MaskDiT／R2I／ALOE 早稿边界 | 受阻 | 对已暂停或验证受限论坛不重试；只保日报已有恢复条件 |
| SRC-LLAMA-CPP | 复用七日实际触发和精确代码；03-09 Mamba 合入已获日级通过 | 已检查 | 不重列该 PR 或重跑全组；未读无关 PR |
| SRC-LM-EVAL-HARNESS | [03-08 日报](../../03/08/README.md#2-来源覆盖)实际触发 #1533/#1536，0.4.2 窗外 | 已检查 | 不把整理/校验说成已改变标准读数 |
| 表外：[Answer.AI](https://www.answer.ai/posts/2024-03-06-fsdp-qlora) | 03-06 官签初发与 [03-10 日报中 03-09 的纠错](../../03/10/README.md#answerai-fsdpqlora撤回-70b-主机-ram-估算) 分开；固定仓树查 loader，早期 bnb #970 不重报 | 已检查 | 撤回数字不用于容量、可行性或采购判断 |

其余按需源没有新一轮评测、独立正式发行、会议批次或候选依赖作为本周公开触发；不重扫。共享 A 的限流之后再取合法同一入口，只定点请求 W10 未核对象；不能把尚可做的恢复写成来源通过。

## 3. 候选与判断

四个家族均已通过[独立首批准入](./_sources/EVIDENCE.md#独立首批校准)。作者静态审阅范围见 §4；分批准入不等于周级终验。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSpeed v0.13.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.5) | 2024-03-06 | 次级分片尾部长度与后续取参读依赖分别验；3+1+2=6 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41 ZeRO++](../../../../books/part-04-training-system/41-deepspeed.md#zero-表明瓶颈会继续迁移)，[独立 POST 通过](./_sources/EVIDENCE.md#写后交接) |
| [Answer.AI FSDP+QLoRA 初发](https://www.answer.ai/posts/2024-03-06-fsdp-qlora) | 2024-03-06 | 每 rank 先补出不随 FSDP 参数广播的量化状态，再只保实际需同步的存储；3+2+2=7 | 深入完成 | 仅报告：具体加载集成与 03-09 容量纠错不改变 `TRAIN-LORA` [Ch30 QLoRA](../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储) 的权重表示、计算精度和 adapter 更新边界 |
| [DeepSpeed v0.14.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.0) | 2024-03-08 | FP6 权重 W2/W4 打包和 FP16 消费；另核同版 Top-2 容量；2+2+2=6 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已分开权重表示与算术；不以历史配置改通用边界 |
| [FlashInfer v0.0.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.3) | 2024-03-08 | FP8 decode 分派、FP16 输出和 prefill 转型不同；2+2+2=6 | 标准完成 | 仅报告：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的格式、读者与读出费用，保历史边界 |

## 4. 证据与知识整合

### [DeepSpeed v0.13.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.5)

[#5216](https://github.com/deepspeedai/DeepSpeed/pull/5216.diff) 在 `_partition_param_sec` 对尾部使用未补齐的 `ds_numel` 限定有效复制量；从 full tensor 写次级 buffer 之后，确版在 **当前** accelerator stream 执行 `synchronize()`。补丁注释限定原问题是二级 tensor 的 all-gather 可能发生在 partition 完成前，且把同步标为临时修补。它不改变分片 owner，也不是全局 barrier 或跨 rank 顺序约束；需要计入被等待的工作，不能宣称零性能成本或所有 race 已修。Ch41 仅整合这两个条件，独立 POST 已核实际正文、两侧及末注。

同版 [#5220](https://github.com/deepspeedai/DeepSpeed/pull/5220.diff) 只在 MoE expert 梯度 norm 的 CPU offload 分支把归约标量搬到 accelerator，归约后送回，不是整个 offload 切换；[#5217](https://github.com/deepspeedai/DeepSpeed/pull/5217.diff) 修转置选择器的模块名包含方向，不是全模型 QKV 布局升级。编译模块的 pipeline 断言修复、特定模型精度接入和 CI 各守具名范围；没有把其它发布行拆成新家族。

### [Answer.AI FSDP+QLoRA 初发](https://www.answer.ai/posts/2024-03-06-fsdp-qlora)

初发的 [Bringing FSDP and QLoRA together](https://www.answer.ai/posts/2024-03-06-fsdp-qlora#bringing-fsdp-and-qlora-together) 确认两层契约。1 月已合入的 [bitsandbytes #970](https://github.com/bitsandbytes-foundation/bitsandbytes/pull/970) 已给 `quant_storage` 选择：可用与 FSDP 参数 dtype 匹配的载体承接 4-bit 打包数据，并没有把 4-bit 数值改成该载体的浮点精度。[同周固定 loader `a920ad49` L189–215](https://github.com/AnswerDotAI/fsdp_qlora/blob/a920ad4942c968b8c5fc5b6b1b6456e5e1ae246f/train.py#L189-L215) 不是 03-06 首版 SHA；其 L193–196 明确 FSDP 参数和 buffer 同步不传 `quant_state`。`bnb` 路径先逐 rank 建立量化状态，再将非源 rank 的 data 换为 meta（源 rank 的低内存路径搬 CPU），[包装时](https://github.com/AnswerDotAI/fsdp_qlora/blob/a920ad4942c968b8c5fc5b6b1b6456e5e1ae246f/train.py#L692-L706) 才在相应 `low_memory` 模式使用 `sync_module_states`。HQQ 是独立分支，不能假定元数据相同。该接法改变的是加载时的分片/元数据准备，不改变 Ch30 的冻结基座、反量化计算与 adapter 更新。[03-09 撤回](../../03/10/README.md#answerai-fsdpqlora撤回-70b-主机-ram-估算)只撤销主机 RAM 规划依据，无替代实测，不否定集成，更不修改 QLoRA 的机制。

### [DeepSpeed v0.14.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.0)

[#5234](https://github.com/deepspeedai/DeepSpeed/pull/5234.diff) 把 `wf6af16` 接进 FastGen。确版 `supports_config` 限线性输入/输出同为 FP16；[权重转换与 forward](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.0/deepspeed/inference/v2/modules/implementations/linear/quantized_linear.py#L160-L198)先按通道缩放与舍入，得到以 FP16 张量承载的 fake FP6；L179 再预打包成 2-bit 和 4-bit 两部分，连同尺度交给 kernel。核内还原权重后执行 FP16 Tensor Core 计算，不是原生 FP6 算术。确版测试 [L86–L137](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.0/tests/unit/inference/v2/modules/test_quantized_linear_module.py#L86-L137) 只在实际 CUDA compute capability major=8 入口继续；对照同一个 quantize/dequantize 的 FP16 reference，另保输出/输入通道 256/64 的窄失败约束。未运行测试，不能据此推出未量化权重无损。03-05 既有博文 Figure 1 是 LLaMA-2-70B、2×A100-80G、TP2、32 客户端与 128 请求的服务对照；作者指出 compute-bound 大 batch 未必保延迟优势，该路径只支持 dense 模型及 FP16 输入。博文和论文只作对照来源，不另计发布或把单卡归一化吞吐与服务结果合并。

同版 [#5156](https://github.com/deepspeedai/DeepSpeed/pull/5156.diff) 的 Top-2 gate 增加第二专家是否采样的开关（默认仍采样）；只有 `drop_tokens=False` 分支按实际专家分配计数的最大值跨 world group 归约，并在相应 TP 分支做容量倍数对齐，不是把无限空间当默认。保底是将容量与通信/缓冲区一同验收，而非把关闭采样理解为训练整体确定性。训练 gate 不能作为 FP6 MoE 已支持证据。FP6 论文精确 v2 的 article 文字差仅是公开代码链接，另见 [同族账](./_sources/EVIDENCE.md#作者首批准入与代表排除)。

### [FlashInfer v0.0.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.3)

[#156](https://github.com/flashinfer-ai/flashinfer/commit/66ee066.patch) 的 PyTorch FP8 decode 路径识别 E4M3FN/E5M2。[paged wrapper L185–221](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.3/python/csrc/batch_decode.cu#L185-L221) 由 `q` dtype 分派，对 Q 与 paged KV 以同一个输入 `c_type` 读，输出 `nv_half`；可选的 LSE 单独为 FP32。这段既没有独立 Q/KV dtype 分派，也不能用来证明 FP16 Q + FP8 KV 支持或所有 kernel 的算术精度。代表性 [prefill](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.3/python/flashinfer/prefill.py#L253-L261) 看见 FP8 Q 则警告并转换成 FP16，与直接 decode 支持不是一回事；此版 `setup.py` 注释明确未用 FP8 Tensor Cores，测试涵盖有限 paged decode 形状，不证明全部 prefill、append、布局、GPU 或生产速度。#145 `sm_scale` 是 attention score 缩放接口而非 KV 校准尺度；同版 head dim 256、ALiBi 和 TVM 流参数不当作同一条普遍支持。

### 跨日复用

[DenseMamba 日级证据](../../03/06/README.md#densemamba-state-space-models-with-dense-hidden-connection-for-efficient-large-language-models)是训练/架构对照，[03-09 的 llama.cpp Mamba 合入](../../03/10/README.md#llamacpp-5328mamba-selective-ssm-主分支接入)是另一模型路径的执行与状态支持；不把 DenseMamba 论文当这份 runtime 的实现或性能实测。两者均不重列 §3。

## 5. 缺口与下一步

**本窗终态保留项：** 机构记录未恢复的同期层见 [16 家停点](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)，只接受对应 03-03～03-09 的有界官方目录或具名原件。NCCL 官方 API 已恢复，`v2.20.5-1` 与其余七个具名旧对象均为 [404](../_sources/RELEASES_B.md#nccl-旧档与受阻)；并非当前限流，也不否证旧版本、tag 或分发。只待同版可定日同期 NVIDIA 正式公告或原 Release 对象，不重复查询。本稿的一手文档与包证据不受影响。Triton 仅留裸 tag 首次公开时钟，需同版可定日官方公告或发布记录；对象零命中、PyPI 或 tag target commit 不代证。 对应同期原件、确版日期或授权齐备时才定点重开；不用于正面证据、Books 或无遗漏断言。
- **既有日级隔离。** 原日期歧义、不可访问论坛或早稿缺件仍在七日 §5，得到同版新证据才定点回开。混元保持暂停；不激活新的来源扫描、风险材料或窗外报告。

## 6. 复核

复核者：主协调者（非本周作者、非本周 Books 写入者）

结论：通过

03-04～03-10 七份 Daily 的来源窗、采用边界、结论和具名触发已核，A 的两个正式对象与正文候选匹配；核对 FlashInfer B 及 NCCL 同窗包原件，不混淆时间。四候选复核：次级分片有效尾长和当前 stream 等待，Answer.AI 的 4-bit 载体与加载状态，FastGen FP6 包装与 FP16 运算，FlashInfer FP8 decode 同 dtype 路径及 prefill 反侧。Ch41 实际窄段与相邻段独立 POST 通过，Ch30 仅报告。代表排除 NCCL 局部修复、FP6 论文链接增补及已由 Daily 处理的 Mamba 路径。
