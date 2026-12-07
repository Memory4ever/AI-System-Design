# 2025-W20 周级工程来源

范围为北京时间 2025-05-11～05-17。GitHub 列表采用 released this 的 datetime，PyPI 采用各版本最早文件上传时刻。Tag、PR、preview、轮子与正式 release 分账。以下复用的[上周已核工程页](../../2025-W19/_sources/WEEKLY_PROJECTS.md)及[本周 Release 日期切片](./RELEASE_RANGE.json)都实际跨越本窗，发现相关项时核本周精确原件。

| 来源 | 实际入口和停止位置 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-PYTORCH | [Releases 第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，05 月相邻 v2.7.1（06-05）与 v2.7.0（04-24），继承已核整页。 | 已检查 | 公开 release 事件。 |
| SRC-MEGATRON-LM | [第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 和[第 5 页](https://github.com/NVIDIA/Megatron-LM/releases?page=5)各 10 条，05-23 core_v0.12.1 → 05-07 core_v0.12.0 → 04-16 rc3，本窗无新 release。 | 已检查 | 编译选项或恢复矩阵未经实测。 |
| SRC-DEEPSPEED | [第 4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4) 10 条，v0.16.8 05-20 与 v0.16.7 04-18 跨窗。 | 已检查 | 公开 release 事件。 |
| SRC-VERL | [Releases 第 2 页](https://github.com/verl-project/verl/releases?page=2) 连前页共 16 条到末项，最近 v0.4.0 06-07 与 v0.3.0.post1 04-03。 | 已检查 | 公开 release 事件，不以普通提交替代。 |
| SRC-VLLM | [Releases 第 5 页](https://github.com/vllm-project/vllm/releases?page=5)与[第 6 页](https://github.com/vllm-project/vllm/releases?page=6)各 10 条。当前 0.9.0 实际工件与 05-15 页面时间相冲突，精确工件为 05-28；[NIXL #17751](https://github.com/vllm-project/vllm/pull/17751)本窗 05-12 合入。 | 已检查 | 详见日期冲突，不作 05-15 GA 采用。 |
| SRC-SGLANG | [第 5 页](https://github.com/sgl-project/sglang/releases?page=5) 10 条，04-28 v0.4.6 到 06-12 v0.4.7。核 [PyPI 项目 JSON](https://pypi.org/pypi/sglang/json) 的 post2 05-01、post3 05-10 → post4 05-13 → post5 05-24；[post3→post4 52 个提交](https://github.com/sgl-project/sglang/compare/v0.4.6.post3...v0.4.6.post4)。 | 已检查 | 版本只授权所核路径与显式配置。 |
| SRC-TRITON-LANGUAGE | [官方 Releases](https://github.com/triton-lang/triton/releases) 首页八条最早 v3.4.0 07-31，第 2 页无结果；[PyPI 发布史](https://pypi.org/project/triton/#history) 3.3.0（04-09）与 3.3.1（05-30）跨窗。 | 已检查 | 编译器项目及其官方 wheel。 |
| SRC-FLASHINFER | [第 37 页](https://github.com/flashinfer-ai/flashinfer/releases?page=37)与相邻各 10 条；[PyPI JSON](https://pypi.org/pypi/flashinfer-python/json) 123 个版本有文件，两入口均以 06-07 v0.2.6 → 04-04 v0.2.5 跨窗。 | 已检查 | SGLang/TensorRT 依赖集成各归其宿主。 |
| SRC-NCCL | GitHub 末页 v2.28.3-1，早期分发重用 [2.26.5 release notes](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-26-5.html)及 [NVIDIA PyPI JSON](https://pypi.org/pypi/nvidia-nccl-cu12/json)，2.26.5 05-03 到 2.27.3 06-04 无新 wheel。 | 已检查 | 分发时刻不能归因于普通 tag。 |
| SRC-HF-TRANSFORMERS | [第 9 页](https://github.com/huggingface/transformers/releases?page=9) 10 条，五月较早 preview 全在 05-08；PyPI 4.51.3 04-14 → 4.52.0 BJT 05-21。 | 已检查 | 05-08 已在 W19 复核，当前只涵盖实际 release 与官方分发事件。 |
| SRC-KSERVE | [第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条，与第 2 页交接，v0.15.1 05-15 与 v0.15.0 03-31 跨窗。 | 已检查 | 限实际 release 列表。 |
| SRC-RAY | [第 4 页](https://github.com/ray-project/ray/releases?page=4) 10 条，06-13 2.47.0、05-08 2.46.0、04-30 2.45.0。本窗无新 release。 | 已检查 | 公开 release 事件。 |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 首 9 条，2025-06-18 规范（BJT 06-19 发布）及 03-26 跨窗，下一页为空。 | 已检查 | Mistral 将来支持 MCP 属公告路线；不当新规范。 |

## 触发的专项入口

- [MLSys 日期页](https://mlsys.org/Conferences/2025/Dates)的会议在当地 05-12～15，2 月 10 日是作者通知，4 月 7 日是 camera-ready 截止。官方[接受列表](https://mlsys.org/Conferences/2025/AcceptedPapers)与[第 7 卷](https://proceedings.mlsys.org/paper_files/paper/2025)复用 05-13 Daily 的 61 篇题名范围，补核训练运行、KV 和推理调度。卷页给年份、摘要、原件和补充材料，缺正式稿首公开的逐项日期或整卷上架时间。FlashInfer [01 月 v1](https://arxiv.org/abs/2501.01005v1)是同家族早发原件。不能按会期重新给所有早稿打分。 另核 [Marconi v3](https://arxiv.org/abs/2411.19379v3)明确标注 camera-ready，保有近似复用/存量价值机制；[NEO v1](https://arxiv.org/abs/2411.01142v1)已披露 CPU/GPU 非对称 pipeline。两者与正式卷同族，未发现把它们改记为 05-12 首发的依据。[FastTree](https://proceedings.mlsys.org/paper_files/paper/2025/hash/96894468eb44631a32d7ebd56f9892c7-Abstract-Conference.html)和 [SOLA](https://proceedings.mlsys.org/paper_files/paper/2025/hash/bc82dbfbfa43232be85b8d9838f49c3e-Abstract-Conference.html)具备核查价值，但前者作者仓不定稿的上架日，后者[作者机构 PDF](https://nicsefc.ee.tsinghua.edu.cn/nics_file/pdf/ce55a1f2-ff0d-45f6-8985-f4f251b2a0d4.pdf)只有卷期信息。两者需要可核具日正文或同届整卷具日官方开放记录。
- TensorRT-LLM 按 [v0.20.0rc2 变更](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc2)触发，原第 8 页跨 05-09 0.19.0、05-13 rc2 和 05-20 rc3。首源归类为 RC。[PyPI 0.20.0rc2](https://pypi.org/project/tensorrt-llm/0.20.0rc2/)首个 sdist 的 UTC 日期同样为 05-13。与 0.19.0 的 C++ logits 接口改动区别记录。
- [NVIDIA Dynamo 第 8 页](https://github.com/ai-dynamo/dynamo/releases?page=8)公开发布 05-01 v0.2.0 → 05-23 v0.2.1 跨窗。W20 新事实是 vLLM 主分支合入原项目 [#17751](https://github.com/vllm-project/vllm/pull/17751)，它兼容独立 P/D 运行时握手和异步远端接收；Dynamo 的宿主发布无证据在这周。
- llama.cpp 的精确 #13386（host placement）和 #13577（见 05-18 Daily 精确合并）与 ik_llama.cpp #429 按两份日报复用。错误／改进限到实际合并及评价路径，不把 fork 模型和官方主干重复计数。
- MAGI-1 release 页没有正式对象。作者 [仓库 README](https://github.com/SandAI-org/MAGI-1)的 05-14 Dify 更新连到宿主工作流入口，信息足够区分其是集成说明而非模型训练/流式机制新版本。MagiAttention v1.0.1 正式 release 的原件另行审阅。

## vLLM 0.9.0 的时间冲突

[GitHub v0.9.0](https://github.com/vllm-project/vllm/releases/tag/v0.9.0)的页面 released-this datetime 给出 2025-05-15T03:38:25Z；它无法对应目前同页面的完整资产和内容。该页面目标 [58738772410c5e0d60b61db39538a9b313d2d7ad](https://github.com/vllm-project/vllm/commit/58738772410c5e0d60b61db39538a9b313d2d7ad)的 authored/committed 字段均对应 2025-05-27T16:05:37Z，北京已经 05-28。正文引用的 [#18741](https://github.com/vllm-project/vllm/pull/18741)也直到 05-27 才合并。官方 [资产列表](https://github.com/vllm-project/vllm/releases/expanded_assets/v0.9.0)中的首件时间是 05-28T01:15:50Z，[PyPI 精确版本](https://pypi.org/pypi/vllm/0.9.0/json)是 05-28T01:30:28Z，[项目里程碑](https://github.com/vllm-project/vllm/milestone/4?closed=1)同日关闭。以现有精确工件 05-28 交接 W22；05-15 页面字段不授权本窗采用现在的 GA 内容。当前未找到 05-15 同标签的早期完整专属工件，正常主分支合并则验其真实事件。
