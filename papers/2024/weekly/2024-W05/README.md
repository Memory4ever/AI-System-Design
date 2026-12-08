# Weekly Research — 2024-W05

**规范：** V3
**窗口：** 2024-01-28 ～ 2024-02-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:33:46+08:00

## 1. 结论

2024-02-04（周日）汇编，七份已验收 Daily 与来源窗逐一吻合。模型发布、软件、数据资产和技术报告不能按机构目录合并，OLMo 与 Dolma 不作新周候选。横向看，显式前缀缓存减少重算，批内前缀读复用减少带宽费用，清理 API 则要单独验证谁实际完成清理。三者不共用性能或完成账。

五个新增家族均已审阅和独立验收（4 深入、1 标准）；Books 逐项核对，已有章节承载相关机制，未改书稿。FlashInfer 保留自定义缩放反侧；SGLang 的行为仅从最早已核的 0.1.10 wheel 起能证实。

## 2. 来源覆盖

[本周逐日窗口、具名回执及实际触发](./_sources/FIRST_PASS.md#七日窗口与回执)与[公共投影](../_sources/DAILY_REUSE.md#2024-w05)互证。日级已有证据仅复用，不重取整组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日已验可见 RSS／Research 各日切片 | 已检查 | 限日报 §2 原边界 |
| SRC-ANTHROPIC | 七日已验官档和相邻界 | 已检查 | 限日报 §2 实际目录 |
| SRC-GOOGLE-AI | 博客、精选与具名正文已有处理，非精选历史目录未闭 | 受阻 | 日级 Research Pubs 和具名早稿 |
| SRC-META-AI | 六日目录保留；01-29 Code Llama 70B 同期公告已证 | 受阻 | FAIR 日级连续档，不重报已验公告 |
| SRC-QWEN | 七日已验可见博客及具名主仓；01-31 停止条件修订已写 Ch42 | 已检查 | 不推全历史或新模型发布日期 |
| SRC-DEEPSEEK | 六日机构目录缺，具名 Coder v2 已验 | 受阻 | 缺当期研究目录，不重跑主仓 |
| SRC-MOONSHOT | 复用当前可见日志和具名日窗证据 | 受阻 | 六日早期技术档 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户授权恢复，不替查 |
| SRC-ZAI | 七日复用主仓／版本差分已查边界 | 受阻 | 历史 Research 目录 |
| SRC-BYTEDANCE-SEED | 未返实体及实际返回列表都沿各日回执 | 受阻 | 补精确论文/博客对象才重开 |
| SRC-BAIDU-ERNIE | 枚举产品发布记录和具名变更 | 受阻 | 同期技术文档而非产品壳 |
| SRC-XIAOMI-MIMO | 日级首个公开模型日期为 2025-04 | 不适用 | 限该项目 |
| SRC-MINIMAX | 复用当期邻档和可见博客分页 | 受阻 | 同期技术目录；abab6 缺同版日期 |
| SRC-ARXIV | 复用 01-29～02-02 同期五份三栏 CS 榜、两端旧榜、日级分层抽查 | 已检查 | 非例行与异宿主历史稿按日稿 §5，不用 Catchup |
| SRC-MISTRAL | [公共机构止点](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)，News 12-11／02-26 夹界，Release notes 至 01-11 | 已检查 | 限可见切片 |
| SRC-AI2 | Papers 2024 年过滤及 Research 81/90/99/108 夹日；02-01 OLMo 与 02-02 两篇材料按 Daily 名与 ID 复用 | 已检查 | 收录年不代首公开，旧 Dolma 资产不迁日 |
| SRC-BLACK-FOREST-LABS | 官方公开研究发布线 08-01 启动 | 不适用 | 不推公司精确成立日 |
| SRC-PHYSICAL-INTELLIGENCE | Research 底部 10-31 π₀，本窗无具名原件 | 受阻 | 更早同期机构公开目录 |
| SRC-WORLD-LABS | Research 最早 12-02，News 近邻 09-20 | 受阻 | 不从成员演讲倒推出机构技术稿 |
| SRC-SSI | 官网公开使命和 09-04 更新，未取得历史起点 | 受阻 | 同期技术或启动原件 |
| SRC-REFLECTION-AI | Blog/News 最早可提取卡在 2025/2026 | 受阻 | 同期官方目录或确版稿 |
| SRC-AMI-LABS | 官方研究公开线 2026-03-10 launch | 不适用 | 不代前身 |
| SRC-THINKING-MACHINES | 技术和新闻目录到 2025-09/10 | 受阻 | 无该历史时段可定日原件 |
| SRC-PRIME-INTELLECT | Blog 最早可见 04-23 | 受阻 | 缺一季度可定日档 |
| SRC-SAKANA-AI | 2024 博客正文切片近邻 01-16/后续具名项 | 已检查 | 只限主题切片和具名制品 |
| SRC-RECURSIVE | 2026 才公开离开 stealth | 不适用 | 限该公共研究线 |
| SRC-MIND-LAB | Updates 创始对外介绍 2025-12-01 | 不适用 | 限该公共研究线 |
| SRC-SAND-AI | Research 底三卡 2025-04-21，具名仓发布不达本窗 | 受阻 | 同期可定日研究/发布 |
| SRC-EVERMIND | 官方 Blogs 最早 2025-11-18 | 受阻 | 本窗同期论文／原 release |
| SRC-METR | 普通评价切片夹 2023-07-31 与 02-29 | 已检查 | 不审风险任务或攻防 |
| SRC-PYTORCH | [公共 A](../_sources/RELEASES_A.md#1-月先行核查) p1 无 next、v2.2.0 01-31，同日 PyPI；确版 dispatch、导出和测试装载 | 已检查 | 未执行历史编译、装载或数值回归 |
| SRC-MEGATRON-LM | A p1 末页，core_v0.4.0（12-15）／core_v0.5.0（03-23） | 已检查 | 只限 Release 对象 |
| SRC-DEEPSPEED | A p1/2，v0.13.1（01-24）／v0.13.2（02-13） | 已检查 | 不搬 W04 纠错 |
| SRC-VERL | A p1 触底于 11-01 | 已检查 | 不推无代码历史 |
| SRC-VLLM | A p1/2，v0.3.0（01-31）；#1669 和确版路径 | 已检查 | 不据清单分件签完整 speculative decoding |
| SRC-SGLANG | A p1/本周 02-03 v0.1.11；实核 01-30 v0.1.10 和两个相邻 wheel，flush 已在 0.1.10 分发 | 已检查 | wheel 不证明某 tag 或 PR 的首次公众可见时刻 |
| SRC-TRITON-LANGUAGE | A p1 触底到 2025 v3.4.0；2.2.0 的包时钟前窗，不修旧日 | 受阻 | 旧 bare tag 可定日同期公告；不以当前空对象否定历史 |
| SRC-FLASHINFER | [公共 B](../_sources/RELEASES_B.md#1-月交接) p1–4 至 02-01 v0.0.1；02-02 解释和确版 cascade 源码同家族 | 已检查 | 旧 01-03 URL 重定向，只在有同期可读正文时独立重开首公开；不改发行日期 |
| SRC-NCCL | B p1 无 next，已查最早 GitHub 对象 2025；旧档另有历史版本 | 受阻 | 旧历史版本精确 Release 或同期厂商原件，遵循限流停点 |
| SRC-HF-TRANSFORMERS | B p1–3；v4.37.2（01-30），核 #27599/#28669 | 已检查 | 仅确版格式与保存路径，非通用安全/持久化 |
| SRC-KSERVE | B p1，01-27 RC1／02-26 stable | 已检查 | W04 RC 不重报 |
| SRC-RAY | B p1/2，2.9.1 01-19／2.9.2 02-06 | 已检查 | 不以包索引之外推普通 PR |
| SRC-MCP | B 协议和两 SDK 实查至末页，最早所见 TS SDK 10-23 | 已检查 | 限正式对象 |
| SRC-OPENREVIEW | 四日具名早稿（SliceGPT、CO2/OGEN、RAPTOR/Robust Agents、REVEAL/Robust Agents 等），沿原证止点 | 受阻 | 历史公开正文/版本，只定点，不绕过，不扫会议榜 |
| SRC-LLAMA-CPP | 02-03 主线触发，首批 19 跨界，4 个当窗合入，2 项有据处置 | 已检查 | 无构建、数值或目标设备复现 |
| 表外：[Red Hat Developer](https://developers.redhat.com/articles/2024/02/03/how-well-do-quantized-models-handle-long-context-tasks) | [02-04 日报](../../02/04/README.md#2-来源覆盖)定点对照 Neural Magic 同一正文与回放 | 已检查 | 实际北京日期为 2025-02-04，不从转载页误标年份倒填 |
| 补检：[PyPI](https://pypi.org/) | [公共 W05 切片](../_sources/PYPI.md#2024-w05)仅核五件精确分发及可能差额 | 已检查 | 包时钟不代正式 Release 或源码 |

其他按需入口无具名触发，不启动常规扫描。日报原件里的会议正式稿和 2025 Neural Magic 量化文只用于日期/身份裁决。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Transformers 4.37.2](https://github.com/huggingface/transformers/releases/tag/v4.37.2) | 2024-01-30 | 目标 Flax 读取 PT safetensors 不再依赖 torch；XLA 的两个保存分支透传格式开关；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 格式转换与在线交接](../../../../books/part-04-training-system/35-checkpoint.md#格式转换与在线交接让目标消费者接收到同一候选) |
| [PyTorch 2.2.0](https://github.com/pytorch/pytorch/releases/tag/v2.2.0) | 2024-01-31 | SDPA 切换 FlashAttention-2，有 Windows 显式强制 flash 反侧；AOTInductor 独立交付路径；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 冷启动、加载和解包](../../../../books/part-05-inference-system/49-tensorrt-llm.md#冷启动的执行计划要包含加载和解包) |
| [vLLM v0.3.0](https://github.com/vllm-project/vllm/releases/tag/v0.3.0) | 2024-01-31 | 显式整块前缀缓存；同版 FP8 E5M2 KV 是独立条件路径，不拿分件称完整投机解码；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-VLLM` [Ch50 Prefix 语义](../../../../books/part-05-inference-system/50-vllm.md#可复用-kv-首先是一份语义契约)；早期 FP8 支持条件仅报告 |
| [FlashInfer v0.0.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.1) | 2024-02-01 | 共享前缀与后缀分算、再合并，padded 路径自定义缩放需保留反侧；2+2+2=6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 共享读与 Adapter 边界](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#先固定状态身份再扩大复用范围)，旧 wrapper 限制仅报告 |
| [SGLang 0.1.10 / v0.1.11](https://pypi.org/project/sglang/0.1.10/#files) | 2024-01-30 | 0.1.10 已分发空闲才清缓存、HTTP 回执不等于完成；02-03 正式 v0.1.11 同族，另增分项观测；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51 清理、在途引用与释放边界](../../../../books/part-05-inference-system/51-sglang.md#cache-tree-统一的是-identity不是所有状态的物理语义) |

## 4. 证据与知识整合

### [Transformers 4.37.2](https://github.com/huggingface/transformers/releases/tag/v4.37.2)

[#27599](https://github.com/huggingface/transformers/pull/27599.diff)把 Flax 目标路径的 `safe_open` 从 PyTorch tensor reader 改为 Flax，版本依赖 safetensors ≥0.4.1。[确版 L50–85](https://github.com/huggingface/transformers/blob/v4.37.2/src/transformers/modeling_flax_pytorch_utils.py#L50-L85)中非分片 safetensors 由 Flax 取张量后仍调用名称和形状转换；传统 PyTorch `.bin` 路径仍显式 import torch。原 PR 测试包括小型 BERT 的本地／Hub 同名张量和 BF16 加载，不是全部模型、分片或 dtype 的无损转换。另 [#28669](https://github.com/huggingface/transformers/pull/28669.diff)将 XLA 上两个 [`save_pretrained` 分支](https://github.com/huggingface/transformers/blob/v4.37.2/src/transformers/trainer.py#L2899-L2924)透传 `save_safetensors`；直接 `xm.save` 的剩余分支不由此改写。这是格式选择，不是 durable commit 或额外恢复状态；Ch35 已把候选、转换和目标消费者分账，不重写或重报 W04 4-bit。

### [PyTorch 2.2.0](https://github.com/pytorch/pytorch/releases/tag/v2.2.0)

正式 notes L198–206 明确旧 v1 Flash 有 Windows 实现，换 v2 后不能在 Windows 禁掉其余后端还声称可运行。[CUDA dispatch L261–291/L370–420](https://github.com/pytorch/pytorch/blob/v2.2.0/aten/src/ATen/native/transformers/cuda/sdp_utils.cpp#L370-L420)分别核构建标志、实际硬件、shape/mask 等资格与上下文开关；不合时只在兼容后端仍可用才回退，不保证 memory-efficient 在所有输入上可用。AOTInductor 的 [`torch._export.aot_compile`](https://github.com/pytorch/pytorch/blob/v2.2.0/torch/_export/__init__.py#L1089-L1155)接 callable/样本/shape 约束，导出 Torch IR 给 Inductor，返回生成的共享库；[同版装载测试](https://github.com/pytorch/pytorch/blob/v2.2.0/test/inductor/test_aot_inductor.py#L62-L120)绑定设备，用 C++ launcher 加载并按 call spec 展平/重组。同环境下[参考执行对照](https://github.com/pytorch/pytorch/blob/v2.2.0/test/inductor/test_aot_inductor.py#L164-L191)不能证明跨版本 ABI，测试里的 `abi_compatible` 选项也不能代后来版本的公开兼容承诺。Ch49 已说明剩余 shape guard、可装载运行库与目标输出须分别核，Windows 历史反侧留本周。

### [vLLM v0.3.0](https://github.com/vllm-project/vllm/releases/tag/v0.3.0)

[#1669](https://github.com/vllm-project/vllm/pull/1669.diff)从调用方 `prefix_pos` 取 token，[PrefixPool](https://github.com/vllm-project/vllm/blob/v0.3.0/vllm/prefix.py#L65-L87)再截整块、合 LoRA ID；不足一块不复用，池容量上限仍有 TODO。分配和算完不同：[引擎](https://github.com/vllm-project/vllm/blob/v0.3.0/vllm/engine/llm_engine.py#L724-L736)在输出处理后标 computed，[runner](https://github.com/vllm-project/vllm/blob/v0.3.0/vllm/worker/model_runner.py#L116-L139)只在此状态跳过对应已算位置。[测试](https://github.com/vllm-project/vllm/blob/v0.3.0/tests/prefix_caching/test_prefix_caching.py#L25-L41)比较 temperature 0 的选定输出 token 与池对象数，不验证所有 LoRA、自动驱逐、提示词配对或端到端提速。Ch50 已分身份和消费条件，Ch45 已有 Adapter 身份；不由分件称完整投机解码。

[#2279](https://github.com/vllm-project/vllm/pull/2279.diff)的独立路径是将写入 K/V 转为无独立 scale 的 E5M2 存储、PagedAttention 读出时转换。[确版配置](https://github.com/vllm-project/vllm/blob/v0.3.0/vllm/config.py#L308-L320)拒绝编译工具链报告的 CUDA 低于 11.8 和当时 AMD 路径，不按代际名宣称任意 CUDA/GPU 兼容。[原版示例](https://github.com/vllm-project/vllm/blob/v0.3.0/docs/source/quantization/fp8_e5m2_kv_cache.rst)只是数条 OPT-125M 提示，量化对照属具名内核级测试，不能从存储格式推 FP8 attention 算术、长程质量、KVQuant 实现或净端到端收益，仅报告。

### [FlashInfer v0.0.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.1)

[v0.0.1 padded](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.1/python/flashinfer/cascade.py#L265-L289)与[分页 wrapper](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.1/python/flashinfer/cascade.py#L500-L520)确有共享前缀 prefill、独有后缀 decode、再按各 query 的 LSE 合并，而不是直接加两个已归一的输出。[02-02 作者 Fig.4/5](https://flashinfer.ai/2024/02/02/cascade-inference.html)比较 H100 SXM 80GB 和 A100 PCIe 80GB，LLaMA2-7B 类形状（32 heads、head dim 128）、各实现 16-token 页，控制共享／私有长度和 batch。31× 仅是 H100、32K 共享、batch ≥128、私有长度 ≤256 时对 vLLM 0.2.6 PagedAttention 的 kernel 读数；同库无 Cascade 另算，长私有后缀收益下降，不能转授服务 SLO，完整服务、重复方差和测试精度未作统一披露。

**确版反侧：** padded wrapper 的自定义 `sm_scale` 只传给独有后缀 kernel（L277–286），不传给共享前缀（L266–276）；不把同尺度数学合并外推到本版任意非默认缩放。未执行数值回归，不据此否定作者图表的默认可比条件。Ch45 Hydragen 段已解释共享读取、独立后缀、LSE 及工作点正反侧，这个版本限制留本报告。

### [SGLang 0.1.10 / v0.1.11](https://pypi.org/project/sglang/0.1.10/#files)

[0.1.10 wheel 相邻差分](./_sources/FIRST_PASS.md#sglang-分发纠错)实见清理路径；[v0.1.11 HTTP 层](https://github.com/sgl-project/sglang/blob/v0.1.11/python/sglang/srt/server.py#L74-L80)调用 [tokenizer](https://github.com/sgl-project/sglang/blob/v0.1.11/python/sglang/srt/managers/tokenizer_manager.py#L237-L239)向 router 发送消息即回 200，无执行结果回传。[worker L135–151](https://github.com/sgl-project/sglang/blob/v0.1.11/python/sglang/srt/managers/router/model_rpc.py#L135-L151)独立检查等待与运行状态；空闲才重置树、计数、regex FSM 与 token pools，忙时仅警告，不能从回执推所有 worker 已清。调用方须在停止接入并确认资源无旧引用之后，再核缓存状态，不能把重试或提示文字当全局屏障。[#119](https://github.com/sgl-project/sglang/pull/119.diff)的树 token 命中与 FSM 对象命中分母不互换。Ch51 的清理门与 release 返回不等完成已有覆盖，版本例留报告；不扩服务路径或重报 W04 磁盘 FSM、logprobs、retraction。

### 跨日机制小结（复用，不入 §3）

1. [01-31 Qwen 修订](../../02/01/README.md#4-证据与知识整合)与 [02-03 llama.cpp](../../02/04/README.md#4-证据与知识整合)分别暴露流式停止和前端开关契约：调用方读到状态/类型并不证明 token 写出、计算精度或实际执行一致。
2. [02-01 KVQuant](../../02/02/README.md#kvquant-v1)是在精确版上比较 K 的量化轴、RoPE 顺序与长文反侧；不能因表示省字节就认定 vLLM 同版 FP8 或 FlashInfer 相同质量。复用已验的 Ch45 写后。
3. [02-01 OLMo 发布](../../02/02/README.md#ai2-olmo-模型与资产发布)是模型与训练资产可观察性；[02-02 OLMo/Dolma 论文](../../02/03/README.md#olmo-v1)分别是完整技术报告和同预算过滤对照，不以一份发布公告证明全量复现或重发旧 Dolma 制品。

## 5. 缺口与下一步

**本窗终态保留项：** [各日原件停点](./_sources/FIRST_PASS.md#具名恢复条件)仅在取得所列同期正文、精确制品或勘误时定点重开。旧 FlashInfer 地址只有同期公开同文才能证明更早的 W01 事件；NCCL/旧 Triton 仅接日期可核的确版原件，不重复受限请求。混元保持暂停。上述缺口不用于正面证据、Books 或无遗漏断言。Neural Magic 现文属 2025-02-04，不是本窗待办。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

核七日窗口、已验回执、到期来源和具名触发范围；独立复看五项日期、确切机制和 Books 处置。重点确认 HF 的 Flax/safetensors 和仍依赖 torch 的 .bin 区别，PyTorch Windows SDPA 反侧与 AOTInductor 装载不等 ABI，vLLM 整块与 computed 边界，FlashInfer 确版 padded wrapper L266–286 的两个分支只向后缀传定制缩放，及 SGLang 官方 0.1.10 wheel 的首件时刻、实算 SHA-256 和异步受理/worker 空闲清理之别。核 Ch35/49/50/45/51 的实际承接，无 Books 实写或待 POST。

代表排除实查 8 组：OLMo 公告与技报已日审、Dolma 旧制品已发行、vLLM 投机分件不组成完整机制、FlashInfer 旧址仅重定向、SGLang 字符前端线索不冒充精确验证、KServe RC 落在前周、NCCL 老档及限流、Neural Magic 同文实际晚一年。其余日报已审与具名受限按各自原回执复用，不再读取所有附件。V3 结构一致性校验通过。
