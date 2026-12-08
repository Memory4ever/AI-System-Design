# 2024-W05：日窗和首批原件

北京时间 2024-01-28～2024-02-03，02-04 周日汇编；独占目录内推进。不替并行作者重抓全年入口，不改日报候选、Books 或共享文件。

## 七日窗口与回执

| 来源日 | 实际 Daily §2–6 与独立依据 | 具名复用、实际触发与边界 |
| --- | --- | --- |
| 01-28 | [01-29](../../../01/29/README.md#2-来源覆盖)；[Aquinas 独立回执](../../../01/_sources/daily-20240129/INDEPENDENT.md) | 同期仅见 01-26 旧 CS 榜，后续榜与当窗登记交叉；0 个确认候选，补检只有受限首屏，未触发会议或发行入口。 |
| 01-29 | [01-30](../../../01/30/README.md#2-来源覆盖)；[十二项必要证据](../../../01/_sources/daily-20240130/INDEPENDENT_EVIDENCE.md)、[Ch37／Ch76 POST](../../../01/_sources/daily-20240130/INDEPENDENT_BOOKS_POST.md) | 复用 EAGLE 限定新对照、Code Llama 70B 官发及 DeepSeek-Coder 纠错；SliceGPT 触发 OpenReview，通用预测器窗口日期隔离。 |
| 01-30 | [01-31](../../../01/31/README.md#2-来源覆盖)；[独立覆盖复查](../../../01/_sources/daily-20240131/INDEPENDENT_COVERAGE_PARTIAL.md)、[IDS Ch31 POST](../../../01/_sources/daily-20240131/INDEPENDENT_BOOKS_POST.md) | 登记主题至 #1052，CO2/OGEN OpenReview 导出只有早期评审和同核心摘要；完整首版未获。IDS 差额复用不重写。 |
| 01-31 | [02-01](../../../02/01/README.md#2-来源覆盖)；[发现](../../../02/_sources/daily-20240201/DISCOVERY.md)、[主会话 §6 与实际 POST](../../../02/01/README.md#6-复核) | 原榜 #654；Dally/Ch63 和 Qwen 输出停止/Ch42 的原边界及写后复用。ShapeIt、SwapNet 等保留外部日期口径，Research 卡片与旧 OpenReview 线索非正式新查会议。 |
| 02-01 | [02-02](../../../02/02/README.md#2-来源覆盖)；[有界回执](../../../02/_sources/daily-20240202/BOUNDARIES.md)、[主会话 §6／Ch45 POST](../../../02/02/README.md#6-复核) | 原榜 #530；具名 OLMo 官发与明示时间已有证，KVQuant 已写后，不采未验长程质量；OpenReview 只核 RAPTOR／Robust Agents，历史正文未获。 |
| 02-02 | [02-03](../../../02/03/README.md#2-来源覆盖)；[发现](../../../02/_sources/daily-20240203/DISCOVERY.md)、[主会话 §6／Ch38、Ch31 POST](../../../02/03/README.md#6-复核) | 原榜 #643；OLMo 论文、Dolma v1 消融与旧制品分开；冻结主干的 stage-local exit、保序奖励的限定采用复用写后；REVEAL／Robust Agents 为 OpenReview 真实触发。 |
| 02-03 | [02-04](../../../02/04/README.md#2-来源覆盖)；[Aquinas 日级终审](../../../02/_sources/daily-20240204/INDEPENDENT.md) | arXiv 仍为 02-02 旧榜，不能推其它渠道零。llama.cpp 只读当窗四合入的两项入选两项排除；SYCL 输出 dtype 与内部半精度分开，YaRN 字段不等新算法。Neural Magic 现正文已证属 2025-02-04。 |

四次列出的 OpenReview 与一次 llama.cpp 的状态对照[共用状态投影](../../_sources/DAILY_REUSE.md#2024-w05)，不以候选原件访问扩大为会议或全仓发现。按 ID/题名和精确版本查七份日报及其具名来源：OLMo `2402.00838`、Dolma `2402.00159` 命中实际处置；本周五个工程家族未见同事件的日级有效审阅。无搜索整组 arXiv、无 Catchup、未恢复混元。

## 首批准入原件与必要反侧

**独立准入通过，非终验。** 主协调 2026-12-08 实读 HF #27599/#28669，确认 Flax 无 torch 的历史限定和保存格式透传；核 PyTorch 2.2 官方 L198–206 的 Windows 反侧，要求引入 AOTInductor 必须实际对导出与装载；核 vLLM 整块／LoRA、FP8 设备条件与投机分件限域；核 FlashInfer v0.0.1 的确版 Cascade 和 02-02 技术原件 L48–65，保两设备/形状及非端到端；核 SGLang #103 的受理与空闲门，只做防御性一致性，不扩服务路径。分层排除复核 OLMo／Dolma 已验、vLLM 部分投机、FlashInfer 旧址重定向和普通模型注册。原评分全部维持。正文 §4 为此后的作者证据与 Books 处置。

| 暂定 | 时间与实际入口 | 非作者首批需核；后续审阅停止条件 |
| --- | --- | --- |
| Transformers 4.37.2，7 | [Release](https://github.com/huggingface/transformers/releases/tag/v4.37.2) `01-29T16:11:49Z`，PyPI `01-29T16:11:13.625425Z`，均北京 01-30。 | [#27599](https://github.com/huggingface/transformers/pull/27599.diff)中 Flax 读 PT safetensors 不经 torch、传统 .bin 分支仍要；[#28669](https://github.com/huggingface/transformers/pull/28669.diff)只是 XLA 保存格式开关透传，不推 checkpoint 成功即 durable。深审对照 tag、实际依赖/测试与两个保存调用。 |
| PyTorch 2.2.0，7 | [Release](https://github.com/pytorch/pytorch/releases/tag/v2.2.0) `01-30T17:58:51Z`，PyPI `01-30T17:28:30.325206Z`，均北京 01-31。 | 先核 notes 的 SDPA FA2 和 Windows 反侧，再读精确 v2.2.0 下的 dispatch、兼容分支与 AOTInductor export/运行时加载产物，不套后来 ABI 或任意输入形状。 |
| vLLM v0.3.0，6 | [Release](https://github.com/vllm-project/vllm/releases/tag/v0.3.0) `01-31T08:07:57Z`，PyPI `01-31T10:02:47.312416Z`，均北京 01-31。 | [#1669](https://github.com/vllm-project/vllm/pull/1669.diff)、[确版 PrefixPool](https://github.com/vllm-project/vllm/blob/v0.3.0/vllm/prefix.py#L65-L87)可直接复查。标准审阅补 scheduler/计算完成后的读分支、同前缀测试边界；[#2279](https://github.com/vllm-project/vllm/pull/2279)若采用 FP8，必须核 exact 支持与误差，不能从当周 KVQuant 补实现。 |
| FlashInfer v0.0.1，6 | [Release](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.1) `01-31T19:03:35Z`，北京 02-01；[作者 02-02 说明](https://flashinfer.ai/2024/02/02/cascade-inference.html)同家族，单独保留原日期。 | [确版 Cascade 实现的共享/独有合并](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.1/python/flashinfer/cascade.py#L256-L289)、说明 Fig.4/5 的硬件/形状/固定 16 token 分页及同库无 Cascade 对照；核两级合并的支持和局部反侧，不冒端到端。 |
| SGLang 0.1.10 / v0.1.11，7 | 最早已验带此路径的是 [0.1.10 wheel](https://pypi.org/project/sglang/0.1.10/#files) `01-30T15:40:10.973100Z`，北京 01-30；[v0.1.11 Release](https://github.com/sgl-project/sglang/releases/tag/v0.1.11) `02-03T10:57:53Z`、同版 wheel `02-03T10:53:15.471710Z`，北京 02-03。 | [#103](https://github.com/sgl-project/sglang/pull/103.diff)连接 HTTP 响应、tokenizer 发给 router、worker 的空闲门；[#119](https://github.com/sgl-project/sglang/pull/119.diff)仅分离度量口径，不由一个数判定全缓存。后续核 exact reset 对象及 worker 扇出；不重收 W04 0.1.9 的 logprobs。 |

**代表排除。** OLMo 官博/合作者公开与随后技术报告均有实际独立日报处置，不搬日或重列。Dolma 旧资产首次公开在 2023；已验的同窗 v1 是过滤消融而非数据首发。FlashInfer 旧 01-03 URL 的重定向不是更早同文证明。vLLM 分件和测量不合条件不送完整投机机制；发行中普通模型注册、文档/版本升级不是独立研究。SGLang 的包时钟、大于零的 logprob 值、HTTP 200 均不直接证明正确分布、批隔离或执行完成；拟入选限已有实际判据的命题。Clocks 复用[公共 A](../../_sources/RELEASES_A.md)、[B](../../_sources/RELEASES_B.md)和 [PyPI](../../_sources/PYPI.md#2024-w05)，不把包上传当官方发布。

## SGLang 分发纠错

只读三件 wheel 的 Python 文件，不安装或执行，三件 SHA-256 均与 PyPI 一致。用包分发日定位最早**本次已证**的公制品，不推更早提交的可见日。

| wheel | SHA-256 | 具名读取 |
| --- | --- | --- |
| [0.1.9](https://pypi.org/project/sglang/0.1.9/#files) | `6e16689a9ec1961c8d47361e4a35efa6b7c55cfeb757b3c10a80add4639862d4` | 已有一个客户端清理辅助脚本文件，不代服务器实现；W04 的 return_logprob / logprob_start_len 不回填本周。 |
| [0.1.10](https://pypi.org/project/sglang/0.1.10/#files) | `09d8bcca8c3dffb094ff605ca1ecb86e2e30c6f51caa767da1751a4355043376` | `sglang/srt/server.py` 新增路由并返回 200，`tokenizer_manager.py` 只把 FlushCacheReq 发入 router，`router/model_rpc.py` 空队列/无活动批才重置树、请求 token pool、KV pool，并调用 PyTorch empty_cache。忙时记录警告，不执行；尚无 API 完成确认。 |
| [0.1.11](https://pypi.org/project/sglang/0.1.11/#files) | `4c23cec72b8ccf41725f5b5e8224fe4be3242a530e60f78aeb2c5712c843cbd9` | 保留异步受理边界；#119 增树 token 命中/总量与 FSM、fast-forward 对象命中/初始化计时；不同计量对象不互换。 |

0.1.10 另有两条确版线索，均不并入 flush 主张。服务端 `constrained/fast_forward.py` L11–46 建有限确定转移映射；`router/infer_batch.py` L61–90/L317–355 只尝试长度大于 1 的跳过串，与已生成文字合并后重新 tokenize，再返回队列；不能用「少一次采样」忽略重分词和重新调度。前端 `lang/interpreter.py` L353–427 的可选 `speculated_text` 按字符串前缀命中续用、不匹配清空，以 Python 字符串长度消费名义 token 预算，非 draft/target 验收。只作具名范围排除，不据此签精确停止或采样等价，不扩服务路径。

## 具名恢复条件

- [01-28](../../../01/29/README.md#5-缺口与下一步)：MiniMax abab6 只在同版原公告或可定日版本链补齐时重开。Google 普通目录、FAIR、Seed 等的同期可枚举档沿各日 §5；现代索引不填历史。
- [01-29](../../../01/30/README.md#5-缺口与下一步)：SliceGPT 缺可定日同文早稿；Universal Predictors 缺绑定 01-26 机构记录的正文/原版本；EAGLE 的 7B/13B 独立速度等作者勘误或确定配置，不撤已验 Fig.10 局部对照。
- [01-30](../../../01/31/README.md#5-缺口与下一步)：CO2、OGEN 只等同论坛首版可读日期及正文，或可定位差额的同核作者材料。
- [01-31](../../../02/01/README.md#5-缺口与下一步)：ShapeIt、Learning model uncertainty、SwapNet 各等原日期／公告或正式可读的精确版本；不绕过验证。
- [02-01](../../../02/02/README.md#5-缺口与下一步)、[02-02](../../../02/03/README.md#5-缺口与下一步)：RAPTOR／Robust Agents／REVEAL 及 W4A16/Cocco/Fractal 只接各登记的历史可读版本与差额；不用后来会议正文倒填。
- [02-03](../../../02/04/README.md#5-缺口与下一步)：非例行 arXiv 公告须归属本窗原件，已是 2025 的量化文不再等；混元只待用户授权，风险正文不取。

未执行硬件、构建或历史服务验证。首批准入已记录；作者证据、已有 Books 覆盖及整周终验仍由非作者核。
