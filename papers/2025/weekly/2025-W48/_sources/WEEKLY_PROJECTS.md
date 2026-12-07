# W48 工程源与版本证据

北京时间 2025-11-23～29。[RELEASE_RANGE](./RELEASE_RANGE.json) 保留 17 个 GitHub 原库和 12 个 PyPI 历史的分页、窗前／后邻接、原 GMT 及 BJT。按需限本周独立工件或非重复机制，未建立每个普通 PR 的逐读队列。

- MCP 公开规范 2025-11-25 与 [GitHub 发布](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25) 21:17:42Z 转北京时间 11-26 分角色。[changelog](https://modelcontextprotocol.io/specification/2025-11-25/changelog) 与 [Tasks 固定版](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks) 作为机制，Ch83 只增任务接受/保留/取消与真实完成的交界。
- [Transformers 4.57.2](https://github.com/huggingface/transformers/releases/tag/v4.57.2) 和 [4.57.3](https://github.com/huggingface/transformers/releases/tag/v4.57.3) GitHub/PyPI 都是 BJT 11-25，分别六和两个补丁；4.57.3 其中 #42389 是离线读取和模型识别关键。
- [Dynamo 0.7.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.0) BJT 11-27。实际读取 #4307、#4136、#4179、#3725；SGLang 0.5.3.post4 和 TRT rc2 是 Dynamo 的依赖，不作为独立本窗项目工件。
- [Ray 2.52.1](https://github.com/ray-project/ray/releases/tag/ray-2.52.1) 与 [2.51.2](https://github.com/ray-project/ray/releases/tag/ray-2.51.2) 原公告、原 compare 六与三 patch，及 PyPI 仅支持防御处置和分支。
- TensorRT-LLM rc4 的 [PyPI metadata](https://pypi.org/pypi/tensorrt-llm/1.2.0rc4/json) 仅有 8,983 byte sdist，2025-11-25T09:53:13.134668Z；原归档 pyproject 为 wheel_stub.buildapi，指向 [NVIDIA 索引](https://pypi.nvidia.com/tensorrt-llm/)。官方索引含三个 rc4 Linux wheel 的 SHA256，对应 [原 HEAD](./TRT_WHEEL_HEADERS.json) 分别 11-25 12:46:15Z、12:00:55Z、09:53:37Z，字段为各工件 Last-Modified。工件 1.45～2.27 GB，未安装。 [同名 GitHub Release](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc4) 实发 2026-01-15，原 compare 六十项；目前未绑定 11 月二进制的源 commit，不用 1 月发布倒填。只有官方 build provenance 或可绑定原源的工件元数据到达才重开执行机制。
- FlashInfer [日构建](https://github.com/flashinfer-ai/flashinfer/releases?page=29) 七个 nightly，版本后缀 20251123 到 20251129；未见具名新增稳定边界证据。
- Megatron Core 仅见 0.16.0rc0.dev* 多架构开发工件。NCCL/Triton/PyTorch/verl/SandAI/vLLM/KServe/DeepSpeed/SGLang 等窗内无独立稳定 release 事件，见原清单。
