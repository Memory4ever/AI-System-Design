# Weekly Research — 2024-W17

**规范：** V3
**窗口：** 2024-04-21 ～ 2024-04-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:51:11+08:00

## 1. 结论

04-28 周日汇编。七件周级差额均已获独立准入并完成作者确版审阅：运行队列怎样占用 prefill 预算、编译器怎样保守处理未知写入、哪些梯度计入范数，以及 EOS、Pod 注入、模型状态导出各自的版本边界。EvoSDXL-JP 只收两次合并的局部质量与步数对照。七份已验 Daily 不重复立项。Ch49 已按独立 PRE 落一段正文和一条末注，作者已回读，非写入者 POST 及整周终验通过；未实跑历史回归。

## 2. 来源覆盖

[七日实际复用](_sources/DAILY_REUSE.md)连接 §2–6 和各日发现回执；周源建立在[机构 16 家](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[恢复后的 Release A](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B](../_sources/RELEASES_B.md#2024-04)和 [PyPI 本周切片](../_sources/PYPI.md#2024-w17)之上。Release A 原 API 9 页的 85 个全年目标对象中，W17 只有 DeepSpeed v0.14.2、vLLM v0.4.1、PyTorch v2.3.0 三个正式发布，均按具名机制处置；清单本身不替代审阅，不移包或官博日期。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日档与具名事件，复用 04-24 API 公告、相邻日限制 | 已检查 | 限逐日记录所核官方路径 |
| SRC-ANTHROPIC | 复用原档及 04-26 Circuits 实际证据 | 受阻 | 各日指定历史目录缺口不由具名命中覆盖 |
| SRC-GOOGLE-AI | 七日档、DeepMind/Google 具名技术与日报判断 | 已检查 | 限各日报实际归档切片和具名原件 |
| SRC-META-AI | FAIR／工程博客与 04-18 Llama 3 旧公告，复用各日证据 | 已检查 | 限已见的历史技术切片，不把相邻公告推成全覆盖 |
| SRC-QWEN | 110B 正式公告、AWQ 确版 payload 与历史可见性 | 受阻 | 仅 04-27 AWQ 权重首公开证据缺，不推其它资料未发布 |
| SRC-DEEPSEEK | 七日官网/API 及具名条目查止 | 受阻 | 对应来源日的官方档或具名原件 |
| SRC-MOONSHOT | 七日 Blog、具名原件与目录停止点 | 受阻 | 只恢复有正文的同期官方项 |
| SRC-TENCENT-HUNYUAN | 明确暂停，未访问 | 受阻 | 只有用户授权才恢复 |
| SRC-ZAI | 复用 Research／GLM 具名条目 | 受阻 | 对应日期旧档或版本化原件 |
| SRC-BYTEDANCE-SEED | 日级论文／博客分页实得量和具名材料 | 受阻 | 需可对账缺页，不把年度尾差当日级命中 |
| SRC-BAIDU-ERNIE | 日级项目、技术档与旧目录限制 | 受阻 | 相应历史日期技术正文或 release |
| SRC-XIAOMI-MIMO | 注册公开模型 2025 才起，沿用日报 | 不适用 | 限 MiMo 公开路径 |
| SRC-MINIMAX | 复用中英文与 Agent 披露 | 受阻 | 缺具名日期当前技术档，不重复 abab6.5 |
| SRC-ARXIV | 七日原榜及日级版本，04-27 无常规批次已复核 | 已检查 | 只承认档案所见类别与路径，不用 Catchup |
| SRC-MISTRAL | 官方历史 release notes、News 及 04-17 Mixtral 邻点 | 已检查 | 限可列入口；04-17 已出本窗 |
| SRC-AI2 | 2024 Papers 的主题筛与 Research 历史卡；04-17 OLMo 是窗前 | 已检查 | 年度收录不能取代精确日，不扩成论文队列 |
| SRC-BLACK-FOREST-LABS | 08-01 官稿明确公开启动和首模型 | 不适用 | 仅这条公开线，不推机构成立日 |
| SRC-PHYSICAL-INTELLIGENCE | Research 下界 10-31 π₀ | 受阻 | 需同期可定日机构原件 |
| SRC-WORLD-LABS | Research 下界 12-02；可见 News 外链已晚 | 受阻 | 无旧官方档，不用个人演讲代机构首发 |
| SRC-SSI | Updates 下界 09-04 融资，非技术公开 | 受阻 | 需同期官方技术正文或可证公开起点 |
| SRC-REFLECTION-AI | Blog 卡下界 2025-08、Newsroom 当前卡更晚 | 受阻 | 缺本窗官方目录，不用投资方资料代替 |
| SRC-AMI-LABS | 2026-03-10 明确公开启动 | 不适用 | 限该发布线 |
| SRC-THINKING-MACHINES | 2025-09/10 两档下界 | 受阻 | 无本窗档／正式起点 |
| SRC-PRIME-INTELLECT | 04-23 公开路线与前人方法，实读到未来计划 | 已检查 | 不把路线与后续实验混为一事 |
| SRC-SAKANA-AI | 定点读 04-22 EvoSDXL-JP、原图表、同期作者仓；独立准入仅收两次合并及质量/步数取舍 | 已检查 | 不把提交时钟当下载可见时刻；不把 4/40 步当实际测速 |
| SRC-RECURSIVE | 官方记录 2026 走出 stealth | 不适用 | 限注册公开线 |
| SRC-MIND-LAB | Updates 公开介绍 2025-12-01 | 不适用 | 限该研究线 |
| SRC-SAND-AI | 可见三卡均 2025-04-21 | 受阻 | 无当期目录，不能从三卡推无活动 |
| SRC-EVERMIND | Blog 下界 2025-11-18 | 受阻 | 缺同期该机构自有原件 |
| SRC-METR | Research 的良性评价目录及源说明 | 已检查 | 不打开风险任务，档案仅限已列项目 |
| SRC-PYTORCH | A 恢复：2.3.0 对象 `152456612`，UTC 04-24 16:12:17 → BJT 04-25；官博日期、包及确版 Triton wrapper 分记 | 已检查 | 官博日签和 PyPI 不改正式对象日期；不能代机制准入 |
| SRC-MEGATRON-LM | A 恢复无本窗对象，04-20 core_v0.6.0 → 06-06 core_v0.7.0 夹界；包本周无首件 | 已检查 | 只结算已列正式对象和包 |
| SRC-DEEPSPEED | A 恢复：v0.14.2 对象 `152495918`，UTC 04-23 23:25:20 → BJT 04-24；具名 #5411 | 已检查 | 日期确证不代梯度归约/范数正确性审阅 |
| SRC-VERL | Release 列表下界 11-01 RC，本窗无包首件 | 已检查 | 限正式发布渠道 |
| SRC-VLLM | A 恢复：v0.4.1 对象 `152510500`，UTC 04-24 02:28:08 → BJT 04-24；同日包与确版调度器 | 已检查 | 不从版本发布推出默认启用、延迟改善 |
| SRC-SGLANG | A 恢复无本窗正式对象；包索引本窗无首件 | 已检查 | 不等同无主线开发或无其它披露 |
| SRC-TRITON-LANGUAGE | A 恢复至末，正式对象列表起于 2025；包本周无首件 | 已检查 | 旧裸 tag 时钟未证；PyTorch 接口不能替代独立 Triton 发行 |
| SRC-FLASHINFER | Release B 旧对象 03-08 v0.0.3 到 05-02 v0.0.4 夹本窗 | 已检查 | 限公开 Release 对象，不推无主线提交 |
| SRC-NCCL | 官方 GitHub 对象从 2025 起；厂商旧档止点见 Release B | 受阻 | 无同期可定日同版厂商材料不判零 |
| SRC-HF-TRANSFORMERS | v4.40.1、上一版与确版 EOS 路径 | 已检查 | 限正式对象与所核 stopping criterion |
| SRC-KSERVE | v0.12.1 官方对象、首包与 #3612 | 已检查 | 两时钟分开；不以同名查重证明任意漂移可修正 |
| SRC-RAY | 2.12.0 正式对象、包与 #44569 | 已检查 | 只对 Lightning/FSDP 版本分支，不推 checkpoint 默认格式 |
| SRC-MCP | GitHub 规范及 SDK 正式对象最早 2024-10 | 不适用 | 限该注册协议 |
| SRC-OPENREVIEW | 复用 04-25 对 Hybrid LLM 的具名触发和替代出版方 | 受阻 | 精确首版可见性未获，不再访受限页或未授权路径 |
| SRC-LLAMA-CPP | 只复用 04-22 的 Metal #6777 和 ROCm #5021／#6773 | 已检查 | 不把用户试验当成最终上游版本 |

## 3. 候选与判断

[首批与独立回执](_sources/FIRST_PASS.md#实际独立回执)按真实发生顺序记录；确版反证不从发布日期推得。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [EvoSDXL-JP](https://sakana.ai/evosdxl-jp/) | 2024-04-22 | 两次合并后，低步数与图像质量的具体取舍；同家族重要修订，不重复评分 | 深入完成 | 仅报告：W12 已审合并方法，本次只是同族图像扩散对照，不把步数当真实延迟 |
| [KServe v0.12.1](https://github.com/kserve/kserve/releases/tag/v0.12.1) | 2024-04-23 | Modelcar 重入注入按名称抑制重复 append；同家族重要修订，不重复评分 | 深入完成 | 仅报告：Ch61 的 desired、applied、observed 分责不变；历史同名规则不是内容对账 |
| [DeepSpeed v0.14.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.2) | 2024-04-24 | 扁平化后计算非专家范数时排除相应 TP 副本区间；同家族重要修订，不重复评分 | 深入完成 | 仅报告：限 Fused FP16 optimizer 的 norm 路径，不用该例改写 Ch41 的归约、缩放或 ZeRO-3 边界 |
| [vLLM v0.4.1](https://github.com/vllm-project/vllm/releases/tag/v0.4.1) | 2024-04-24 | 显式开启后用已有请求、swap-in 和新 prefill 竞争共享预算；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md#chunked-prefill) 已分逐块计算、Decode 竞争及 TTFT/TPOT 权衡 |
| [Transformers v4.40.1](https://github.com/huggingface/transformers/releases/tag/v4.40.1) | 2024-04-24 | MPS 改变末 token 的多 EOS 成员检测，非 MPS 原路；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#eos停止条件和最大长度) 区分 token 终止、字符串终止和硬上限；版本运算子替换仅留报告 |
| [PyTorch v2.3.0](https://github.com/pytorch/pytorch/releases/tag/v2.3.0) | 2024-04-25 | 自定义 Triton kernel 的写入分析和保守 stride 克隆；3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 执行计划验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)已写未知写入的隔离成本，[实际写入回执](_sources/EVIDENCE.md#ch49-实际写入与待-post)；独立 POST 通过 |
| [Ray 2.12.0](https://github.com/ray-project/ray/releases/tag/ray-2.12.0) | 2024-04-26 | 只对 Lightning 2.0.x 保留 FSDP FULL rank0 CPU 兼容聚合；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#分布式-sharded-checkpoint) 区分集中状态与各 rank 独立写 shard；确版委托不改恢复合同 |

## 4. 证据与知识整合

### [EvoSDXL-JP](https://sakana.ai/evosdxl-jp/)

原表第 6 行先合日语模型与其它 SDXL 权重，第 7 行再合入第 5 行的 SDXL-Lightning。按作者 FID 和 HPS 测法，同为 4 步的第 5→7 行是 42.56→15.88 和 21.62→28.85，但两行不是单变量消融；相比 40 步第 6 行的 13.51 与 27.19，4 步第 7 行 FID 变差、HPS 变好。这是推理步数及两种图像指标的局部取舍，不是 wall-clock 或由合并单独带来的速比。[W12 同核方法](../2024-W12/README.md#sakana-模型合并-v1)、[双对照和制品限制](_sources/EVIDENCE.md#evosdxl-jp)。

### [KServe v0.12.1](https://github.com/kserve/kserve/releases/tag/v0.12.1)

[#3612](https://github.com/kserve/kserve/pull/3612.diff)给 volume、mount、sidecar 增加同名检查，避免同一 Pod 重入时追加重复字段。配套测试比较含 transformer 的相同初始 Pod 注入一次与两次；已有同名 mount 的路径不核等，不能确认引用对象匹配、漂移修正或不同 webhook 交错幂等。04-21 Python 包和 04-23 Release 分记；只收正式对象里这处行为，不重列 KServe 模型车方案。

### [DeepSpeed v0.14.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.2)

[#5411](https://github.com/deepspeedai/DeepSpeed/pull/5411.diff)保留被压平梯度的区间信息，计算非专家 norm 时掩去应排除的副本；专家组走单列 norm 处理，不把同一掩码套给专家。在确版，这份 mask 在初次成功 step 的阶段收集并复用，缺梯度元素在扁平布局中有零位；不能凭静态路径声称活动参数发生任意变化时仍正确。它服务的是非专家的 norm/clip 口径，不是 ZeRO-3 或重新缩放已归约梯度。[实际消费、限制与 owner](_sources/EVIDENCE.md#deepspeed-v0142)。

### [vLLM v0.4.1](https://github.com/vllm-project/vllm/releases/tag/v0.4.1)

[确版调度器](https://github.com/vllm-project/vllm/blob/v0.4.1/vllm/core/scheduler.py#L772-L821)只在显式开启 chunked prefill 时进入此路径。运行队列先占 token 和 sequence 预算；本轮没有抢占或换出才尝试 swap-in，然后等待队列的新 prefill 消费余额。这不是所有运行请求无条件完成，也不是总尾延迟改善。Ch43 已有 chunk 粒度与 KV reservation、TTFT/TPOT 的权衡，本版队列次序留周报。

### [Transformers v4.40.1](https://github.com/huggingface/transformers/releases/tag/v4.40.1)

[确版判据](https://github.com/huggingface/transformers/blob/v4.40.1/src/transformers/generation/stopping_criteria.py#L147-L160)仅在 MPS 对序列末 token 与各 EOS id 分别比较，再对 EOS 维判断任一命中；其它设备继续 `torch.isin`。旧版没有该分支。补丁不改变调用方 EOS 集合、stop string、生成预算或 Llama 3 协议；不从静态修正推所有 MPS 生成路径通过。

### [PyTorch v2.3.0](https://github.com/pytorch/pytorch/releases/tag/v2.3.0)

自定义 Triton 的 Beta 路径在写入分析失败时把所有 Tensor 实参列为可能变更；functionalization 将选出的参数送给 functional wrapper。确版 CompositeExplicitAutograd 确实执行 `clone_preserve_strides` 后再调用 mutation wrapper。源码注释希望 Inductor 消掉克隆，不是已无复制的保证；别名视图仍有明确 TODO。正式 Release UTC 04-24 16:12:17Z 是北京 04-25，首包是北京 04-24，官博只记日期 04-24。[实际调用与 Ch49 窄 PRE](_sources/EVIDENCE.md#pytorch-v230)。

### [Ray 2.12.0](https://github.com/ray-project/ray/releases/tag/ray-2.12.0)

[#44569](https://github.com/ray-project/ray/pull/44569.diff)把 Ray 的强制 FULL state dict 聚合限在确版有 FSDP 且 Lightning `>=2.0,<2.1` 的区间，聚合位置为 rank 0 CPU。2.1.0 已委托基类；发行文案的 `>2.1` 不能改写源码边界。只核模型状态导出，不保证新版默认写 sharded、完整训练恢复等价或 rank 0 CPU 峰值减少。

**跨日复用：** [04-25 Daily](../../04/25/README.md#4-证据与知识整合) 的 SnapKV 与 [04-27 Daily](../../04/27/README.md#4-证据与知识整合) 的 Andes 分别改变 KV 保留和输出体验量尺；本周 vLLM 版次只是改变同一调度周期的执行预算，不能用这两件的结果为其速度背书。

## 5. 缺口与下一步

**本窗终态保留项：** [七日报恢复条件](_sources/DAILY_REUSE.md)与上表按源区分。NCCL 的历史发行仍须对应版本、有日期的厂商原件；Triton 的旧裸 tag 只以能定位精确公开时刻的原件定点重开。无同期页面、公开性或有效技术差额时，不补日期、不纳入 Books 或全覆盖结论；已暂停入口不替代访问。 原件或授权到账才定点重开；不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周和 Ch49 该段作者）

结论：通过

核对 04-22～04-28 七份日级回执、实际触发、A/B 正式对象与分发日期，尤其 PyTorch 正式 04-25 与包钟 04-24 同窗不同事件。七项确版已按 §3 分类：固定 chunked prefill 启用/交换顺序、Triton 副作用推断失败回退、DeepSpeed 非专家范数、MPS EOS、KServe 同名查重、Ray 的 Lightning 2.1 API 以及 Sakana 同族有限对照。Ch49 实际 POST 对照确版 CompositeExplicitAutograd 真执行 stride clone、分析失败退路、旧别名 TODO、已落盘段两侧及末注，不能弱化为只签 kernel 已捕获。Prime 框架对比和已验 Phi-3/SnapKV 不重列；未运行历史回归。
