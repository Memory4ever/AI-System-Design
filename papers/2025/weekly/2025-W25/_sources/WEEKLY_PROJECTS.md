# 2025-W25 工程来源差额

北京时间 2025-06-15～06-21。公开 release、tag 提交、分发上传和独立作者实验分开核。[版本边界原始字段](RELEASE_RANGE.json)含实际分页、条数、日期及相邻 release；下述只审影响系统机制或配置正确性的变化。

## SGLang 06-16 部署报告与 06-17 post1

[GB200 NVL72 作者工程报告](https://lmsys.org/blog/2025-06-16-gb200-part-1/)署六月 16 日。Methods 列 Blackwell-specific DeepGEMM/DeepEP、FlashInfer/CUTLASS MLA 和 Mooncake 的不同职责。14 个 NVL72 节点为 12 decode＋2 prefill，DeepSeek 671B；端到端段重用先前的 H100 台架，并用 slowdown API 让 decode 饱和。黄色基线使用模拟 MTP，其余不启。大 NVLink 域可在现有配置里关闭 two-batch overlap，已非跨节点 RDMA 下同一等待账。Batch 消融固定 2,000/100 长度。作者的 per-GPU decode 服务率跨硬件、容量、batch、拓扑与 kernel 同时变化，不能归因某一个模块。小 batch、prefill、延迟和未饱和 kernel 是明确未闭问题。作者未披露可保证真实混合流量的共同尾延迟、真实 18 节点容量、能耗或花费。Ch55 的资源账与可消费状态约束仍成立。

[SGLang 0.4.7.post1](https://pypi.org/pypi/sglang/0.4.7.post1/json)首 wheel 2025-06-16T22:20:51.420248Z，即北京 06-17。常规 release 列表从 0.4.7 到 0.4.8；另核实际 [0.4.7/0.4.7.post1 wheel 定位与 SHA-256](SGLANG_WHEELS.json)。两个 ZIP 的包体有 82 同名文件字节变化、12 新增、1 删除，不把所有差额推为新机制。 `sglang/srt/disaggregation/decode.py` 的 `resume_retracted_reqs` 在 request slot 与 token pool 都有容量时先预占输入、已有输出、预留 decode token，再载回并释放 CPU KV 副本；`process_decode_queue` 在仍有 retract 队列时暂停接纳新请求。另在 `server_args.py::validate_disagg_tp_size` 核被支持的 prefill/decode TP 必须互为倍数。该静态工件只授指定包的生命周期和配置条件，没有在本仓执行 worker、异构拓扑或并发跑分。新增 rerank 入口、CUDA/DeepGEMM 及 idle 轮询等差异流程独立，本文采用 P/D 的兼容与队列约束。

## TensorRT-LLM 06-18 RC 与 06-19 稳定包

[0.21.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc2)的 GitHub 06-18T09:54:51Z 与 [PyPI](https://pypi.org/pypi/tensorrt-llm/0.21.0rc2/json)首制品 07:58:52Z 北京同日。对比 [W24 RC1](../../2025-W24/README.md)和 [RC1→RC2](https://github.com/NVIDIA/TensorRT-LLM/compare/v0.21.0rc1...v0.21.0rc2)，新 [#4802](https://github.com/NVIDIA/TensorRT-LLM/pull/4802)为 speculative draft forwards 之间的 overlap，[#4792](https://github.com/NVIDIA/TensorRT-LLM/pull/4792)引入大规模 EP 的 DeepEP 分支，[#4869](https://github.com/NVIDIA/TensorRT-LLM/pull/4869)与 [#4879](https://github.com/NVIDIA/TensorRT-LLM/pull/4879)分别对应 MLA 复用、草稿最大长度处理。各对应受支持的 RC 路径，不继承稳定版默认项或其部署资格。

[0.20.0 稳定发布](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0) GitHub 06-19T04:19:55Z，[PyPI](https://pypi.org/pypi/tensorrt-llm/0.20.0/json)首分发 02:38:47Z。公开 [0.20.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc3)已有部分请求执行与图捕获能力；本次保稳定交付合同，不能以稳定包这一日重记所有机制首现。API Changes 说明调度 overlap 改默认、旧 `GptSession/V1` 被移除，PyTorch workflow 支持每请求 stats/logprobs、TRT workflow 通过 executor 控制 overlap，不能混成一套后端。Infra Changes 的 PyTorch 2.7.0/CXX11 ABI、CUDA 12.9、TensorRT 10.10.0 与 NCCL 2.25.1 是依赖组合。仍有限制于 RTX Pro 6000 multi-GPU 的 Known Issues；需按实际模型、后端、cache 和精度组合验证。只核上述 release 责任，以及 Ch49/Ch55 的分界，未在本仓部署。

## Ray 2.47.1 和其余触发

[Ray 2.47.1 首 wheel](https://pypi.org/pypi/ray/2.47.1/json) 06-17T22:26:11.637158Z 即北京 06-18，后续 [release](https://github.com/ray-project/ray/releases/tag/ray-2.47.1) 是北京 06-19。[#53807](https://github.com/ray-project/ray/pull/53807/files)把 `GpuProfilingManager` 的 IP 身份从内部再取改为由 dashboard agent 注入；受测存在/缺少 GPU 或 dynolog 是分别构造的测试。作者报告修复 Mac 启动，未执行 GUI、验证所有 Mac 组合或证明 Linux/KubeRay 的调度变化。

[06-20 Daily 的 MCP 具名协议](../../../06/20/README.md)已核 2025-06-18 版本号对应北京 06-19 release，SDK 采用进度非协议发布时间。JAX 只因两个 Daily 已触发的定点编译线索比对 [0.6.2](https://docs.jax.dev/en/latest/changelog.html#jax-0-6-2-june-17-2025)正式公告，`jax.tree.broadcast` 是 pytree 前缀广播帮助方法，NumPy/SciPy 依赖提升未改变该候选的并行或训练语义，留版本记录。后两日 llama.cpp、JAX、TensorRT-LLM 具名合并仍用各自 [Daily 复用](DAILY_REUSE.md)，不从合并日推后续版本。
