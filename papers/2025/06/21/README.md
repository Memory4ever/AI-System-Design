# Daily Research — 2025-06-21

**规范：** V3
**窗口：** 2025-06-20 ～ 2025-06-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T14:35:00+08:00

## 1. 结论

本窗遇到 arXiv 假日延迟；6 月 20 和 21 日可恢复的官方 CS 列表仍显示 6 月 19 日批次，不重复计入。六项工程候选中，四项因确切兼容或正确性修复深入核对受影响路径，两项标准审阅。最直接的设计提醒是：同一公共导入可切到不同后端，MTP 必须保持位置与 token、hidden 对齐，capture 对另一线程的资源销毁有独立生命周期约束。以上均是合并事件，不声明某个发行包已经具备相同行为；没有新增 Books 写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)官域窄检 06-19～21 的模型、推理、训练和 Agent；[API Changelog](https://developers.openai.com/api/docs/changelog)的 2025 年 6 月条目从 06-24 跨至 06-13 | 已检查 | 只覆盖精确主题及可复核日志，不声称没有任何站外/内部事件 |
| SRC-ANTHROPIC | [Engineering 历史条带](https://www.anthropic.com/engineering)从 06-18 Confidential Inference 至 06-26 近邻；Research 与官域模型、Agent、安全及训练主题核查 | 已检查 | 只对可见条带及定向检索作判断 |
| SRC-GOOGLE-AI | [Google Research 06 月目录](https://research.google/blog/2025/06/)从 06-23 跨至 06-06；[DeepMind News](https://deepmind.google/blog/page/6/)及公司域查 Gemini／模型系统发布 | 已检查 | 指定停查单件及替代路线隔离；出版列表不是按日全集 |
| SRC-META-AI | [Research 搜索第 5 页](https://ai.meta.com/global_search/?page=5)核 06-17/18 与 06-27 近邻；[V-JEPA 2](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/)原载 06-11 | 已检查 | 只查模型、训练与多模态主题 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/)与 [Qwen3 Embedding](https://qwenlm.github.io/blog/qwen3-embedding/)06-05 的原件；同期官域查 Qwen3 架构、训练、发布 | 已检查 | 当前目录首屏不作历史全集 |
| SRC-DEEPSEEK | [官方 API 公告相邻段](https://api-docs.deepseek.com/news/news250528/)从 05-28 R1 到 08-21 V3.1；官方 changelog、模型架构与相关系统主题窄检 | 已检查 | 限可见官方历史范围 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)从 07-11 跨至 05-06；[Kimi-Audio](https://github.com/MoonshotAI/Kimi-Audio#news)作者新闻和同期模型/Agent 具名补检 | 已检查 | 平台隐藏的历史条目不列为已覆盖 |
| SRC-TENCENT-HUNYUAN | 遵照用户指令停止整源与替代入口 | 受阻 | 未恢复授权，不访问、不作零命中判断 |
| SRC-ZAI | [Research 第 2 页](https://www.zhipuai.cn/zh/research?page=2)服务器返回 hasMore=false，最早 2025-12-07；发布说明、GLM-4 作者仓库和当窗官域查找 | 受阻 | 历史论文目录未到 06-20；不从 GitHub 合并或搜索空结果推导目录零命中 |
| SRC-BYTEDANCE-SEED | [Foundation](https://seed.bytedance.com/en/blog_list/foundation)从 06-25 跨至 05-19；[Seedance 作者页](https://seed.bytedance.com/en/public_papers/seedance-1-0-exploring-the-boundaries-of-video-generation-models)标 06-11，不从索引收录日期重计 | 受阻 | 博客及具名原件已查；论文列表未恢复 06-20 批次 |
| SRC-BAIDU-ERNIE | [旧技术博客](https://ernie.baidu.com/blog/zh/)无可用的 06-20 日期条带，[接近快照](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)是 06-30；官域限定主题与 ERNIE 仓库合并补检 | 受阻 | 缺同窗历史技术博客或可确定日期的具名原件 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)近邻 MiMo-VL 06-04；[公开作者仓库](https://github.com/XiaomiMiMo/MiMo-VL)发行说明、同窗合并和官域窄检 | 已检查 | 只对已有发布、公开仓库和查询结果判断 |
| SRC-MINIMAX | [Hailuo Video Agent](https://www.minimax.io/news/video-agent)原载 06-20，只开放第一阶段模板；[MiniMax Agent](https://www.minimax.io/news/minimax-agent)是另一项 06-19 窗外发布 | 已检查 | Hailuo 公告有 LLM 工具调用及可视工作流概述，未给可检验的执行机制或评估条件 |
| SRC-ARXIV | [近邻官方列表快照](../_sources/daily-20250621/DISCOVERY.md#arxiv)和当年假日规则 | 已检查 | 日期直链返回 400；不据此判断零命中 |
| SRC-LLAMA-CPP | 当窗 microbatch 拆分、CUDA Graph 生命周期和正确性信号 | 已检查 | 只展开相关变更，不逐篇审查普通 PR |
| SRC-JAX | 当窗 Mosaic GPU 编译及 Format 的回滚/重新合入 | 已检查 | 不重复早已公开的 API 改名 |
| SRC-TENSORRT-LLM | 当窗默认后端、MTP 正确性和 expert parallel 调优 | 已检查 | 合并的静态行为不等于包已发布 |
| SRC-LLM-D | 同次限定合并查询查分布式推理状态与路由，返回的 30 条中无该仓库事件 | 未触发 | 本窗没有具名信号，不反推历史仓库全量 |

见[本窗原始线索](../_sources/daily-20250621/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp 合并 #14217](https://github.com/ggml-org/llama.cpp/pull/14217) | 2025-06-20 | microbatch 切分需要同时保持共享 token 的序列集合、位置和输出映射；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-CONTINUOUS-BATCHING` [Ch46 合批资格与状态](../../../../books/part-05-inference-system/46-continuous-batching.md#合批资格还取决于计算深度与状态效果)；具体序列集合和检查是本实现条件 |
| [llama.cpp 合并 #14288](https://github.com/ggml-org/llama.cpp/pull/14288) | 2025-06-20 | CUDA Graph capture 与另一线程释放库 handle 的生命周期不独立；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体 CUDA backend 修复，不改变长期的 capture 资源生命周期原则 |
| [Mosaic GPU 合并 #29585](https://github.com/jax-ml/jax/pull/29585) | 2025-06-20 | 从标注 layout 到实际 relayout，无法转换应失败而非透传输入；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 执行计划校验](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)；JAX 的具体转换错误仅报告 |
| [TensorRT-LLM 合并 #5312](https://github.com/NVIDIA/TensorRT-LLM/pull/5312) | 2025-06-20 | 同一公共导入选择的执行后端变化，影响原默认配置；2 + 2 + 1 = 5 | 深入完成 | 仅报告：确切版本兼容事实，不能改写 PyTorch 与 TensorRT 的机制分工 |
| [TensorRT-LLM 合并 #5374](https://github.com/NVIDIA/TensorRT-LLM/pull/5374) | 2025-06-20 | expert 计数聚合、量化物理布局与统计任务重叠分别改变不同成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：联合合并的实现分支，不给通用 EP 选择公式 |
| [TensorRT-LLM 合并 #4762](https://github.com/NVIDIA/TensorRT-LLM/pull/4762) | 2025-06-20 | MTP draft 保存的 token 历史与层输入 hidden 是不同状态；2 + 2 + 2 = 6 | 深入完成 | 仅报告：固定现有 MTP 修正；Ch48 的 proposal／verify 责任未改变 |

## 4. 证据与知识整合

### [llama.cpp 合并 #14217](https://github.com/ggml-org/llama.cpp/pull/14217)

[差异](https://github.com/ggml-org/llama.cpp/pull/14217.diff)预计算 token 的序列集合、位置与耦合关系，将原有三类 microbatch 切分改由新 allocator 处理。输入验证区分纯 token 与可能共位置的视觉 embedding；recurrent 路线仍有序列耦合约束，不许任意重排。Ch46 已说明 row identity、请求 KV owner 及先于资源预算的执行兼容性；本次特定 seq-set 校验只留报告，不从新分配器推定吞吐。

### [llama.cpp 合并 #14288](https://github.com/ggml-org/llama.cpp/pull/14288)

[差异](https://github.com/ggml-org/llama.cpp/pull/14288.diff)让 context 析构与 capture 在途计数通过共享同步协调。这里只核静态防护与资源边界，不复现故障或外推通用 CUDA 驱动保证。

### [Mosaic GPU 合并 #29585](https://github.com/jax-ml/jax/pull/29585)

[差异](https://github.com/jax-ml/jax/pull/29585.diff)将 layout cast lowering 从返回原 operand 改为按输入布局重建 fragment、实际转换到输出布局再重编码；新增测试要求特定不支持的 tiled 转换失败。Ch49 已要求形状合法、布局语义及硬件性能分开验，不保证某个 Mosaic 转换行为；这个具体修正不进书。

### [TensorRT-LLM 合并 #5312](https://github.com/NVIDIA/TensorRT-LLM/pull/5312)

公共导入 LLM 的默认 PyTorch 路径与显式 TensorRT Engine 原路径在[差异](https://github.com/NVIDIA/TensorRT-LLM/pull/5312.diff)中分别列出。公共 LlmArgs 改指 TorchLlmArgs，原 TLLM_USE_TRT_ENGINE 选择开关被移除，两个路径的参数接口已经分化，不能把旧调用视为透明切换或默认复用构建产物。合并是本窗代码契约事件，不能据此认定某发行包已经生效。

### [TensorRT-LLM 合并 #5374](https://github.com/NVIDIA/TensorRT-LLM/pull/5374)

[差异](https://github.com/NVIDIA/TensorRT-LLM/pull/5374.diff)先按本地 expert ID 聚合，allgather 各 rank 的计数后求和，再更新衰减负载因子；计数通信不是 token 传输。兼容量化派发才跳过中间布局转换；capture 路径仍用 event 协调统计 stream。不因重叠而免同步，没有匹配模型、设备、输入并发的独立消融，不录性能倍率。

### [TensorRT-LLM 合并 #4762](https://github.com/NVIDIA/TensorRT-LLM/pull/4762)

[差异](https://github.com/NVIDIA/TensorRT-LLM/pull/4762.diff)中 vanilla MTP 的一次更新涉及已接受长度、位置、过去 token 与对应 hidden。内层 draft 更新对齐 token 和 hidden 视图并换入新值，复用已有 position_ids；不要求每个内部子步重算位置。固定此合并实现；仅有 patch 不证明所有 MTP 变体的分布、缓存复用或性能。

## 5. 缺口与下一步

本窗终态保留项：腾讯混元整源和指定 Google 单件及替代路径继续停止，仅在有明确授权后恢复。Z.ai 历史 Research、Seed 历史论文目录、ERNIE 旧技术博客缺可核 06-20 条带；只接受带实际日期的厂商原始目录快照、同内容发布或历史制品可见记录，并只重开对应入口。以上不用于正面证据或 Books，不支持无遗漏断言。

## 6. 复核

复核者：audit_20250621（独立首批及日级复核）

结论：通过

逐一核对六件合并的日期与影响路径：两项标准、四项仅因兼容或纠错而深入；确认 Ch46／Ch49 的既有论证及四项仅报告理由。重开并核对当年的官方假日通知与三个列表快照，按机构与工程风险抽查相邻发布、局部 TPU 验证、JAX Format 重新合入和 tokenizer 防护的具名处置。不复现故障、不访问停查来源、不断言全量机构目录已恢复。独立验收及 V3 校验均通过。
