# W51 工程原件与确切停止

北京时间 2025-12-14～20。[17 个 GitHub 和 12 个 PyPI 入口日期与止点](./RELEASE_RANGE.json)。按需限实际版本和机制，累计清单不自动等于当前技术差额。

- [Dynamo v0.7.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.1)，发布明载 [release/0.7.0.post1→v0.7.1](https://github.com/ai-dynamo/dynamo/compare/release/0.7.0.post1...v0.7.1) 12 commits/104 files，宽段 v0.7.0 比较 18。精确 #4860、#4862、#4858、#4908；回滚 #4903 后不把原依赖升级当进入正式版。
- [Megatron Core v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0) BJT 12-18 和 [GA 工件](https://pypi.org/pypi/megatron-core/0.15.0/json)。对 [最后 rc7](https://pypi.org/pypi/megatron-core/0.15.0rc7/json) 与 GA 同 ABI CP311/x86 wheel 确切 bytes，读 416→424 文件名与相同路径 40 个变更。实际 dispatcher 同字节，公告 HybridEP 未见该 wheel 的配套执行。增量限 block allocator、备留块和 Flash MLA 限定。
- [vLLM v0.13.0](https://github.com/vllm-project/vllm/releases/tag/v0.13.0) GH/PyPI 12-19，公告 442 commits；定点 #29503/29013/29805。其余 model、tool 和硬件项只按原目录。Ch50 接现有分层数据面。
- TensorRT-LLM [1.1 GA](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0)／[PyPI](https://pypi.org/pypi/tensorrt-llm/1.1.0/json) BJT 12-19。 [rc5→GA](https://github.com/NVIDIA/TensorRT-LLM/compare/v1.1.0rc5...v1.1.0) 报 429 commits/3146 files，但页面过大无法全展；锁定实际原发布标注的 [#9437](https://github.com/NVIDIA/TensorRT-LLM/pull/9437) 原修复，保 1.2 和旧 RC 的版本角色。
- FlashInfer [rc1 12-18](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.0rc1)、[rc2 12-20](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.0rc2) 对应安装工件；rc2 精确差异十项，#2134（rc1）、#2125 与 #2244 是本次读取路径。六个 nightly 为时间证据。
- [Ray 2.53.0](https://github.com/ray-project/ray/releases/tag/ray-2.53.0) 稳定 GitHub 12-20，首 wheel 12-21 BJT，#58592、#59335、#59366 仅各自具体功能和条件。
- NCCL、Triton、PyTorch、verl、Sand.ai、KServe、DeepSpeed、SGLang、Transformers、MCP 等按原窗口邻接和版本分类处理。版本目录不等同仓库无变更。
