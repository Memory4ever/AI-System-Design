# Daily Research — 2023-07-16

**规范：** V3
**窗口：** 2023-07-15 ～ 2023-07-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T19:09:47+08:00

## 1. 结论

本窗确认三个具版本与公开制品的候选：低比特库改由 PyTorch 提供 CUDA 版本和设备能力、检索适配器只把部分工作移到异步 RPC、推理包把 Falcon 的 BPE merges 纳入可加载制品。三处分别改变二进制选择、调用方等待方式和模型文件的兼容合同，未改变模型训练结果，也未提供端到端性能测量。arXiv `cs/new` 旧榜的 394 个正式条目不计作本窗候选。三项均仅报告，无 Books 写入；整日已独立通过，机构外部缺口仍保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 条无窗内日期，且 [旧 Research 前后两次回放](../_sources/daily-20230716/DISCOVERY.md#机构原件停点)未显示新增链接。 | 已检查 | 限 RSS 与旧 Research 索引；不证明未索引内容。 |
| SRC-ANTHROPIC | [窗内 Research 回放](https://web.archive.org/web/20230714220622id_/https://www.anthropic.com/research)的显式 2023 日期最晚 06-29；[窗内首页](https://web.archive.org/web/20230715140652id_/https://www.anthropic.com/)及[官方 News 旧年份段](https://www.anthropic.com/news?subjects=alignment)未显示 07-15 条目，[Claude 2](https://www.anthropic.com/news/claude-2)为 07-11。 | 已检查 | 限当日可见研究索引与 News 的历史索引，不证明未列材料。 |
| SRC-GOOGLE-AI | [Google Research 07 月档](https://research.google/blog/2023/07/)9 卡无 07-15；[DeepMind 第 11 页](https://deepmind.google/blog/page/11/)5 张 7 月卡的原页日期为 07-11/17/20/21/28。[Google Publications 同窗书目后端](https://web.archive.org/web/20230714194320id_/https://research.google/static/data/publications-c73e64ba7277c2ba8d21d0a5e33b921f978bca67de8dd89a2bd7499a9388034c.json)实取 15,051 条，其中 2023 年 320 条，无可按日筛的出版字段。 | 受阻 | 保留按日论文目录或具日作者原件缺口；DeepMind 旧 Publications 同窗 CDX 空，后档不够。不把年目录或侧文案报成零发布。 |
| SRC-META-AI | [FAIR/Meta Research 窗前](https://web.archive.org/web/20230714141513id_/https://ai.meta.com/research/)和[窗后](https://web.archive.org/web/20230717124253id_/https://ai.meta.com/research/)回放均为精选页，非逐日目录；图像检索具名项为已有 [arXiv v1](https://arxiv.org/abs/2301.03767v1)，Llama 2 作者公告为 07-18。 | 受阻 | 恢复含窗内发布日期的旧 FAIR/Research 出版目录或带确日的原始发布；精选项无统一日期，不报零。 |
| SRC-QWEN | [通义千问官方公告](https://www.alibabacloud.com/blog/alibaba-cloud-unveils-new-ai-model-to-support-enterprises-intelligence-transformation_599877)为 04-11；[作者模型发布矩阵](https://qwenlm.github.io/zh/blog/qwen/#基础模型对齐的良好起点)与 HF 仓共同约束 7B/7B-Chat 到 08-03，未见 07-15 事件。 | 已检查 | 限早期公开技术发布及作者制品范围，不从模型仓推出全部产品变动。 |
| SRC-DEEPSEEK | [官方网站](https://www.deepseek.com/)未给 2023 日期目录；[作者制品 API](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=3&full=true)当前最早三仓自 2023-10-23 起。 | 受阻 | 需要能裁到 07-15 的旧 Research/公告或具日原始材料；仓创建时间不是机构首公开。 |
| SRC-MOONSHOT | [官方平台博客](https://platform.kimi.com/blog)首屏最旧日期 2024-05-29；[作者制品 API](https://huggingface.co/api/models?author=moonshotai&sort=createdAt&direction=1&limit=3&full=true)最早返回 2025-02。 | 受阻 | 需要旧平台发布档或可定日的早期作者制品；不能由两份晚目录推断机构当时无公开。 |
| SRC-TENCENT-HUNYUAN | 按暂停指令未访问，也未使用备用入口。 | 受阻 | 仅在用户解除暂停后恢复。 |
| SRC-ZAI | [Research 首屏](https://www.zhipuai.cn/zh/research)只到 2025-12；[ChatGLM](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-07-14&until=2023-07-16)与[ChatGLM2](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-07-14&until=2023-07-16)的网页原始提交集在 07-14～16（北京）分别有 2、6 个，07-15 无提交。 | 受阻 | 只关闭两仓主分支与旧授权转述；仍需覆盖 07-15 的官方 Research 旧索引或可定日技术原件。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)2023 英文 10+1，窗内无目录日期；[Research Blog](https://seed.bytedance.com/en/research)的官方 API 博客分支中英文各 `total=0`，无下一页。 | 已检查 | 限 Seed 已回填目录；目录日期不单证首公开，不代表字节其他团队。 |
| SRC-BAIDU-ERNIE | [发行人技术新闻](https://cloud.baidu.com/news/news_747c5551-1df7-40d8-be08-8d7910df2531)确认 ERNIE 3.5 于 2023-05 升级；技术博客 2023 归档无可定日条目，[作者仓 `develop` 的有界网页查询](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-14&until=2023-07-16)无提交，Releases feed 只返回 2025。 | 受阻 | 当前分支不代表历史分支或服务发布。需技术博客旧档、含确日的相关历史分支或作者原件；不用第三方 IDC 月报代本窗。 |
| SRC-XIAOMI-MIMO | [发行人报告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)称首个开放推理模型 MiMo 为 2025-04；[作者仓](https://huggingface.co/api/models?author=XiaomiMiMo&sort=createdAt&direction=1&limit=3&full=true)最早三项同月。 | 不适用 | 仅针对清单定义的 MiMo 公开技术线，不推及小米全部模型项目。 |
| SRC-MINIMAX | [发行人主要里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)显示 2023 年 abab5.5 为 05 月、Talkie 为 06 月、下一项为 09 月；现代 Research 首屏未回到 2023。 | 受阻 | 月级里程碑只排除具名事件；尚需 07-15 的同期技术发布档或可确日作者原件。 |
| SRC-ARXIV | [原榜与独核补证](../_sources/daily-20230716/INDEPENDENT_REVIEW.md#原榜与窗口)：窗内 186 条捕获索引的三个摘要均有实际代表，主 ID 225/39/130，同为 07-14 旧榜；补检 DOI 登记为零，窗后实取 07-17 换榜。 | 已检查 | 限正常公告、`cs/new` 原榜及指定发行方 DOI，不以登记空排除修订，不据此声称站外首发全集。 |
| 表外：[bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) | 对比 PyPI 三个确版 wheel 中的 CUDA 选择代码及二进制目录；本窗两个上传是同一项目家族。 | 已检查 | 未执行二进制或实测 H100。 |
| 表外：[LangChain](https://github.com/langchain-ai/langchain/releases/tag/v0.0.234) | 只核该版 Qdrant 适配变化，读取旧基类、确版实现和作者测试。 | 已检查 | 未运行集成测试；不将其余普通接入算作候选。 |
| 表外：[ctransformers](https://github.com/marella/ctransformers/releases/tag/v0.2.12) | 对比两版 Falcon 解析器、tokenize 调用及 PyPI 上传；一个格式兼容事件。 | 已检查 | 未执行模型、验证数值一致性或测吞吐。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [bitsandbytes 0.40.1](https://pypi.org/project/bitsandbytes/0.40.1/) | 2023-07-15 | CUDA 运行库版本探测改为以 PyTorch 构建版本与设备能力选预编译产物；同窗 `.post1` 给手动版本覆盖。2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史包的加载语义，不改变 Ch49 的量化表示或执行计划验收原则 |
| [LangChain v0.0.234：Qdrant 异步适配](https://github.com/langchain-ai/langchain/releases/tag/v0.0.234) | 2023-07-15 | 旧相似搜索在 executor 中跑同步调用，新版可 await Qdrant gRPC；query embedding 仍在同一调用中同步执行。2 + 2 + 1 = 5 | 标准完成 | 仅报告：适配器的版本边界，无新的索引算法或可采用的端到端测量 |
| [ctransformers v0.2.12：Falcon GGCC](https://github.com/marella/ctransformers/releases/tag/v0.2.12) | 2023-07-15 | GGCC 路径可从版本化 Falcon 文件本身装载 BPE merges；旧格式仍读取外部 tokenizer。2 + 1 + 2 = 5 | 标准完成 | 仅报告：历史 Falcon 装载合同；不改变长期的格式、目标实现和数值分别验收 |

## 4. 证据与知识整合

### [bitsandbytes 0.40.1](https://pypi.org/project/bitsandbytes/0.40.1/)

[PR #375](https://github.com/bitsandbytes-foundation/bitsandbytes/pull/375/files)与确版 wheel 的 `bitsandbytes/cuda_setup/main.py` 对照：0.40.0 的 `get_cuda_version(cuda, cudart_path)` 由 CUDA 动态库调用运行时版本；0.40.1 的 `get_cuda_version()` 直接读 `torch.version.cuda`，并以 `torch.cuda.get_device_capability` 枚举设备。旧版已打包名为 `libbitsandbytes_cuda118.so` 的文件，因此不能把作者 H100 发布说明写成“首次存在 CUDA 11.8 同名二进制”。0.40.1 GPU 分支仍调用 `determine_cuda_runtime_lib_path()`，指定目标二进制不等系统不再依赖可用 runtime。[`.post1`](https://pypi.org/project/bitsandbytes/0.40.1.post1/)在无 CUDA 路径修正返回字段数，并加入 `BNB_CUDA_VERSION`；覆盖不生成缺失二进制，也不能证明 ABI 相合。只是包的选择逻辑，不采速度、量化精度或通用 H100 支持。对照 [Ch49 的表示与 Kernel 区分](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)，仅保留版本事实。

### [LangChain v0.0.234：Qdrant 异步适配](https://github.com/langchain-ai/langchain/releases/tag/v0.0.234)

[v0.0.233 的 VectorStore 基类](https://github.com/langchain-ai/langchain/blob/v0.0.233/langchain/vectorstores/base.py#L263-L308)将同步相似搜索交给 `run_in_executor`；[v0.0.234 的 Qdrant 实现](https://github.com/langchain-ai/langchain/blob/v0.0.234/langchain/vectorstores/qdrant.py#L571-L660)通过 `async_grpc_points.Search` 等待服务端 RPC，写入路径也有 `await ...Upsert`。反例是同一确版 `asimilarity_search_with_score` 先直接调用 `_embed_query(query)`，不是全链异步。[作者测试](https://github.com/langchain-ai/langchain/blob/v0.0.234/tests/integration_tests/vectorstores/qdrant/async/test_similarity_search.py#L15-L98)在本机无 Qdrant 服务时跳过，只断言示例结果与分值边界，不给吞吐、尾延迟、背压或本地离线模式承诺。[Ch76 已把远端 I/O 与完整 RAG 成本区分](../../../../books/part-07-agent/76-rag.md#远端对象存储要分别预算往返请求与字节)，不增加框架 API 段。

### [ctransformers v0.2.12：Falcon GGCC](https://github.com/marella/ctransformers/releases/tag/v0.2.12)

[前版解析器](https://github.com/marella/ctransformers/blob/v0.2.11/models/ggml/libfalcon.cpp#L309-L345)没有 GGCC 分支。[确版 loader](https://github.com/marella/ctransformers/blob/v0.2.12/models/ggml/libfalcon.cpp#L630-L749)在 GGCC magic 下接受编号 `10`，读取文件中的 BPE merge count/pairs 并构建 BPE ranks；旧路径仍从 `tokenizer.json` 取 merges。[包装层变更](https://github.com/marella/ctransformers/commit/3c1572209235bf014a61939e9c378aca5659797a)也实际改变 Falcon 的 tokenizer 调用参数。准入只指这个推理包新增可受理的制品及 tokenizer 依赖，非 GGCC 在上游首次公开；“文件可读”也不保证旧 tokenizer、新 tokenizer 或 Hugging Face 每个输入逐 token 等价。没有匹配模型产物和真实输出/设备对照，不采任意格式兼容或推理提速。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)继续承担格式与目标实现的区分。

## 5. 缺口与下一步

- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** [当日原件停点](../_sources/daily-20230716/DISCOVERY.md#机构原件停点)的 Google Research 与 DeepMind 仍缺同期可按日裁切的论文记录；Meta、DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 仍缺覆盖本窗的相应历史索引或可确日的作者原件。取得其中一种时只重开受影响的来源与具名项；三项已签、不重跑。暂停源不恢复。运行复现及性能未被用于三项判断。
- 窗外：OpenLLaMA 3B 作者 README 的标日与所链接制品编号不一致，已找到的 3Bv2 实际作者仓和上传在北京时间 07-16；不将“07/15”标签或该制品计入本窗，不改其他日期。

## 6. 复核

复核者：Wegener（非作者；整日，复用主协调的首批回执）
结论：通过

[独立整日回执](../_sources/daily-20230716/INDEPENDENT_REVIEW.md)复算原榜、实际核 Google 书目后端及机构来源、抽核具名排除和恢复条件；[独立首批回执](../_sources/daily-20230716/INDEPENDENT_FIRST_BATCH.md)用于三项的制品日期、准入、确版证据、反例及仅报告处置。未改候选日期或 Books，§5 外部保留项不作完整覆盖断言。
