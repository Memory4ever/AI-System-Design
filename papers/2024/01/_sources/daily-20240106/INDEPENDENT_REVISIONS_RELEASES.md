# 2024-01-06 Daily：具名修订与公开合入独立复核

复核者：本对话 Codex（非作者）。来源窗为北京时间 2024-01-05，UTC `[2024-01-04T16:00Z, 2024-01-05T16:00Z)`。接[发现记录的具名修订与工程来源](DISCOVERY.md#续跑具名修订与工程来源)，只核下列 12 项，不重读首批 v1、不重开 CALM、不作 Books 或整日 §6。结论：**R303 为重要修订；#4714 和 #4761 在各自的接口/调度边界准入；其余九项不单列候选。**

## arXiv 具名修订

在[常规 CS 原榜](https://web.archive.org/web/20240105050243id_/https://arxiv.org/list/cs/new)的共享回放复查六个 Replace 位置，实见 Fri, 5 Jan 24；原件 401 条、SHA-256 `21df367e5cba67a16bdcfcac84d00155c96c74711463fc241cb35f4046cbd937`。据官方历史绑定下列精确版本；六个新版都提交于 01-04 UTC，但公开日取原榜，不用提交钟或后版。比对关键段、表和图题，不从同页总量推无遗漏。

| 榜位与版本 | 变更与独立处置 |
| --- | --- |
| **R286 FISEdit [v2](https://arxiv.org/html/2305.17423v2) → [v3](https://arxiv.org/html/2305.17423v3#Sx4.T2)** | **不重收。** 两版方法都已有人工编辑样本平均编辑面积小于 30%、低分辨率特征稀疏性降低，以及不同分辨率处理的边界。T2 新版把 MB、ms 移到列头，A100 PCIe 标签不再列 40 GB；30% 的计算 108 ms、缓存 4192/987 MB、传输 232/67 ms 及 15%→5% 的缓存 1192→1348 MB、传输 72→76 ms 都已在 v2，不是新的资源反例或新硬件跑分。T1 ablation 路线也保留。 |
| **R303 InternVid [v1](https://arxiv.org/html/2307.06942v1) → [v2](https://arxiv.org/html/2307.06942v2#A6.T11)** | **重要修订，不重复评分。** v1 已有零样本动作识别及两种检索设置；v2 新增 T4 K400/SomethingSomethingV2 微调、T8 对话文本的多维评价，以及 App. F.1/T11 的同为 10M FLT clips、同 ViCLIP-B、替换 caption 来源对照。T11 VideoChat captions→作者 captions 的 MSR-VTT 零样本 T2V R@1 为 33.9→38.6，K400 零样本 top-1 为 54.68→58.52；不和 T4 的全微调读数或 T8 的评判器分数拼合。替换的是整个 caption 生成方案，未隔离文字长度、生成计算或数据清洗效果。另有精确反侧：[v2 §4.1/T6](https://arxiv.org/html/2307.06942v2#S4.T6)正文把 WebVid/InternVid 的一个切换方向写反；表中五个微调 T2V 列均是 InternVid-10M 较高，MSVD **V2T** 则是 WebVid 81.2 对 InternVid 80.0。用表值和列名，不泛称所有设置提升。 |
| **R339 TEAL [v2](https://arxiv.org/html/2311.04589v2) → [v3](https://arxiv.org/html/2311.04589v3#S2.SS1)** | **不重收。** 实见 §2.1 对既有多模态对齐路线的一个段落改写；统一离散化与嵌入路线、COCO2014 和 ScienceQA 的原表及图题不变。没有新增模态、接口或可独立的实验反证，不把重新措辞写成方法修订。 |
| **R363 Realistic Autonomous Tasks [v2 与版本史](https://arxiv.org/abs/2312.11671v2)** | **不重收，只核安全聚合。** 独立对照 v1/v2 的可用评估汇总表：表行去标签及归一空白后相同，未见新增聚合读数或支持新防御结论的实验分母变化。新版的披露说明不是新实验；不采用被删改的内容，不复述演示、操作、复现或能力扩展。仅在出现可单独核验的安全聚合分母、独立防御对照或结果更正时复开相应评价。 |
| **R365 Lookahead [v1](https://arxiv.org/html/2312.12728v1) → [v2](https://arxiv.org/html/2312.12728v2#S5)** | **不重收。** 两版主文段落、图题和表行归一比较无技术差分；§5 的重复运行速度、缓存容量和分支长度的条件并非新增，不能凭标题确认新版的等分布/等输出保证，也不能回填 v3。 |
| **R380 Video Understanding Survey [v1](https://arxiv.org/html/2312.17432v1) → [v2](https://arxiv.org/html/2312.17432v2#S3.T1.fig1)** | **不重收。** 图 1 加叙述，任务分节、引文和方法表整理了已有工作；表 1 的模型配置来自不同工作，无共同实验、控制变量或新测量。可以当查找入口，不当作当窗原始系统贡献。 |

## 工程公开合入

匿名 GitHub REST 此次返回 403；改用各官方 PR 的公开 **Merged** 状态、`mergedTime`、`mergeCommitSha` 与目标分支，并逐一对上精确提交和公开主线。不以 commit 对象日期单独定公开日。[llama.cpp master 切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-04&until=2024-01-06)结构化页 16 条、无下一页，北京日内四条，上下界邻接的前/后对象为 `a919280` 和 01-05 16:02:06Z 的一组同步；[ChatGLM3 main 切片](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-01-04&until=2024-01-06)11 条、无下一页，窗内七个提交对象不等于七个发布，以下两个合入各计一项。#4756、#4783、GLM #694 的提交者钟早合入钟一秒。日期不变，均未运行。

| PR / 合入 UTC → 北京 01-05 | 精确变更与独立处置 |
| --- | --- |
| **llama.cpp [#4714](https://github.com/ggml-org/llama.cpp/pull/4714)** · 01-04 17:56:33Z → 01:56:33 | **准入，响应正确性。** [012cf34 补丁](https://github.com/ggml-org/llama.cpp/commit/012cf349aec8ffb47c9def5dc018240fa3721e8b.patch)只改 server：开启概率返回时，最终响应中通用分支改用生成概率缓存的末尾，不再以流式已发送索引截断。精确 [server 最终分支](https://github.com/ggml-org/llama.cpp/blob/012cf349aec8ffb47c9def5dc018240fa3721e8b/examples/server/server.cpp#L1288-L1331)的**非流式且命中停止串**仍单独剪掉停止串 token；流式增量分包本身只调对齐空白，流式的最终消息也可走共用分支。因此不要写「所有最终响应都返回全部」或「只动非流式代码路径」。没有修改概率计算、停止/采样算法，亦未核客户端兼容或运行结果。 |
| **llama.cpp [#4761](https://github.com/ggml-org/llama.cpp/pull/4761)** · 01-05 13:18:21Z → 21:18:21 | **准入，CPU 图等待/分工边界。** [c1d7cb2 补丁](https://github.com/ggml-org/llama.cpp/commit/c1d7cb28d3fed97fbc95fc3c43f0c5e2113e546c.patch)把原只在 Accelerate/OpenBLAS 构建中等待时无条件 yield，改为不受该编译宏包住、仅当未进入节点（`last < 0`）或该节点是 `GGML_OP_MUL_MAT` 才 yield。并删除 CUDA/CLBlast/BLAS 资格分支原设 `n_tasks=1` 的调度提示；这不等于让 BLAS 内核改用所有 worker，确版计算支仍保留非首 worker 返回及实际 backend dispatch。架构后果是等待策略和线程竞争机会改变，不是标题字面的一律不 yield；无同负载、线程数、后端和 OS 的测量，不报加速或保序效果。 |
| **llama.cpp [#4756](https://github.com/ggml-org/llama.cpp/pull/4756)** · 01-04 19:45:38Z → 03:45:38 | **不收。** [b3a7c20](https://github.com/ggml-org/llama.cpp/commit/b3a7c20b5c035250257d2b62851c379b159c899a.patch)在 finetune 示例单文件删除六条未用 C++ include，无训练、构建接口或运行参数变更证据，不把依赖清理算实现功能。 |
| **llama.cpp [#4783](https://github.com/ggml-org/llama.cpp/pull/4783)** · 01-05 13:11:11Z → 21:11:11 | **不收。** [3681f22](https://github.com/ggml-org/llama.cpp/commit/3681f22443d917e7328456b69c276d6927dafeec.patch)只新增 base-model 的 few-shot 翻译 shell 示例，调用现有 CLI；不改模型、解码或服务端。01-06 UTC 的同号标题后续改进不计入。 |
| **ChatGLM3 [#694](https://github.com/zai-org/ChatGLM3/pull/694)** · 01-05 03:10:40Z → 11:10:40 | **不收，示例部署。** [0fc669b 精确净 diff](https://github.com/zai-org/ChatGLM3/commit/0fc669b17b32f72db185e9708fdca934d6b0b2eb.diff)对第一父版 `5e7ebff` 共五文件，增加本地模型挂载的 Compose 示例和无条件 HTTP 200 探针，并更新根依赖（包括 Gradio 最低版本、Sentence Transformers、tiktoken）与微调示例文档；中间 demo requirements 文件没有出现在最终树的净增量。子提交 `fix response` 只补 FastAPI Response 导入，不是聊天响应语义变化；探针不主动核模型推理就绪，不能视同生产治理。 |
| **ChatGLM3 [#701](https://github.com/zai-org/ChatGLM3/pull/701)** · 01-05 12:28:29Z → 20:28:29 | **不收，LangChain 示例适配。** [91598f4 精确净 diff](https://github.com/zai-org/ChatGLM3/commit/91598f4656b94c3e335b2566052ae8d7b8e0fc1c.diff)对第一父版 `0fc669b`，把示例的工具描述来源从各工具 YAML 转到适配器收到的框架描述，转换名称、描述和参数字段，并调整示例结果适配。根依赖加 `langchain>=0.0.354` 与 `arxiv>=2.1.0`，是最低版本约束，不是锁定；公用工具注册文件只有注释变化。不能由示例字段转换证明通用 schema 校验、执行可靠性或模型能力；不转述工具执行细节。 |

以上只结束这 12 项的独立判断。保留作者并行的 v1 审阅，不改变候选日期，不写主文、状态或 Books。
