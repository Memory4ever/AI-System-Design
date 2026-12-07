# Daily Research — 2025-08-18

**规范：** V3
**窗口：** 2025-08-17 ～ 2025-08-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T20:17+08:00

## 1. 结论

确认 **1 个当窗候选家族**：llama.cpp 当窗发布/合入中，GGUF 多模态转换修正暴露了制品存储类型如何传播到算子输出类型的兼容性边界；同窗还有 Vulkan 加法融合、排序专门化及 LFM2-VL 接入。候选证据及归属独立复核通过，Ch49 **1 处整合**通过独立写后复核。没有把上游 PR 的初次讨论日期或模型的早期原作者发布改为本窗。

arXiv 为正常公告空档，依据当期规则、窗内回放的官方列表及前后具名正控，而不是按星期推断其他来源。Qwen-Image-Edit 的窗内上传不等于公开，另有历史目录缺口，均不计作零命中或入选。完整入口、停止点及准入排除见[本日来源证据](../_sources/daily-20250818/SOURCES.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 当期索引](https://web.archive.org/web/20250815021039id_/https://openai.com/news/research/)及[后界](https://web.archive.org/web/20250829020942id_/https://openai.com/news/research/)；首屏十项跨过目标窗，另核[版本公告](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) | 已检查 | 无窗内合格研究事件；不以产品日志替代研究索引 |
| SRC-ANTHROPIC | [2025-08-20 Research 快照](https://web.archive.org/web/20250820030918id_/https://www.anthropic.com/research)的最新日期切片，核原始 `publishedOn`；最晚相关项换算为 08-16 | 已检查 | 无 |
| SRC-GOOGLE-AI | Google Research Blog [窗内](https://web.archive.org/web/20250817144227id_/https://research.google/blog/)与[窗后](https://web.archive.org/web/20250818041336id_/https://research.google/blog/)页面一致；[DeepMind 新闻第 6 页](https://deepmind.google/blog/page/6/)八月相关项核日；另查 [Google 论文存档](https://web.archive.org/web/20250820084958id_/https://research.google/pubs/)与 DeepMind Publications | 受阻 | 新闻切片已查；论文目录未能用首公开日期结束分页，需当期有日期的出版索引或作者公开代证 |
| SRC-META-AI | [当期 Blog 回放](https://web.archive.org/web/20250821063950id_/https://ai.meta.com/blog/)及[不限制主题的官方论文目录第 7 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=7)在 DINOv3（08-14）和 Deep Think with Confidence（08-22）间跨窗，第 8 页已到七月；定点核了 CWM | 已检查 | 该切片无窗内首次公开；CWM 许可更新不等于投放 |
| SRC-QWEN | [当期 Blog](https://web.archive.org/web/20250818030125id_/https://qwenlm.github.io/blog/)及[后界公告](https://qwenlm.github.io/blog/qwen-image-edit/)，对 Image-Edit 与 30B-A3B-2507 定点核 HF 精确版本 | 受阻 | 只剩 Image-Edit 权重是否在当窗公开的必要日期证据，见 §5 |
| SRC-DEEPSEEK | [官方 changelog](https://api-docs.deepseek.com/updates/)跨 R1-0528 至 V3.1；[V3.1 官网公告](https://deepseek.com/en/news/deepseek-v3-1/)及 Base 原始 commits 日期均在后界 | 已检查 | 无 |
| SRC-MOONSHOT | [当期平台 Blog](https://web.archive.org/web/20250914015706id_/https://platform.moonshot.cn/blog)及[changelog](https://platform.kimi.com/blog/posts/changelog)夹住目标窗；[Kimi-K2](https://github.com/MoonshotAI/Kimi-K2)及作者模型清单交叉核对 | 已检查 | 在该技术发布切片未核得当窗事件；不把 08-21 日志更新时间视作其中各事件日期 |
| SRC-TENCENT-HUNYUAN | 延续已记录的访问停止，不请求、不过限；独立 Arena 只核模型身份 | 受阻 | 需用户或主会话提供获准的当期研究新增目录；Large-Vision 榜单报道不补首公开或机制 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 对照 [GLM-V 日期流](https://github.com/zai-org/GLM-V)及作者 HF 记录；核[发布说明](https://docs.z.ai/release-notes/new-released) | 受阻 | 具名 GLM-4.5V 不落窗；需当期 Research 完整相关主题日期切片，现目录不能代替 |
| SRC-BYTEDANCE-SEED | [窗后不久的当期论文目录](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers)回读至早于目标日；基础模型及 Frontier Blog 日期切片含前后界，定点对照 M3-Agent / Seed-OSS | 已检查 | 无当窗技术事件；未扫描 AI for Science |
| SRC-BAIDU-ERNIE | 旧入口未取到当期列表；恢复[作者研究目录](https://ernie.baidu.com/research/)、[FastDeploy 2.0](https://ernie.baidu.com/research/posts/fastdeploy2.0/)与 [ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)，并核作者模型日期流 | 受阻 | FastDeploy 2.0 与 ERNIE 4.5 已定点排窗；缺旧专栏 08-17 相关技术帖的新增/修订切片 |
| SRC-XIAOMI-MIMO | [MiMo](https://github.com/XiaomiMiMo/MiMo)、[MiMo-VL](https://github.com/XiaomiMiMo/MiMo-VL) 作者时间线及 HF 目录；定点核 VL-2508 权重、正文提交 | 已检查 | 未核得窗内发布或重要修订；未以现站首页证明覆盖 |
| SRC-MINIMAX | 官网英文/中文与 Agent Tech Blog，核 [MiniMax-M1](https://github.com/MiniMax-AI/MiniMax-M1)及作者 HF 时间流 | 受阻 | 现有目录未覆盖目标日的非权重技术报告；需当期中英文技术目录/Agent 变更归档 |
| SRC-ARXIV | 12 个约定分类共用 [2025-01-06 当期公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)；[08-17 窗内 CL 回放](https://web.archive.org/web/20250817082819id_/https://arxiv.org/list/cs.CL/new)仍报道 08-15 批；官方假日/状态与前后正控见来源证据 | 已检查 | 目标日没有常规公告批。仅 CL/MA 取到邻近原榜，其他分类未取到历史回放；不将 CDX 或 DOI 的零条数作单独证明 |
| SRC-LLAMA-CPP | 已触发：[发布 b6181 至 b6188 边界对比](https://github.com/ggml-org/llama.cpp/compare/b6181...b6187)，逐 tag/合入定日，并定点核边界 issue | 已检查 | b6186 release 页 404，以 #15367 合入与 b6187 包含它代证，不声称取得 b6186 二进制 |
| SRC-JAX | 定点触发核验：[官方 changelog](https://docs.jax.dev/en/latest/changelog.html) 0.7.0 与 0.7.1 跨本窗 | 未触发 | 查到的编译/并行语义发布为 08-20，未触发本日审阅 |
| 表外：[PhilPapers](https://philpapers.org/rec/MICSLA) | 定点查到一篇以 08-17 索引日期出现的理论稿，读摘要和安全论断证据类型 | 已检查 | 不以索引日期代首公开；没有满足贡献准入的独立机制证据 |

其余按需范围未发现触发信号：会议批次、评估协议及其他编译、调度和互操作发布，不作常规全站扫描。每周组不纳入本次。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：Vulkan 执行计划及 GGUF 多模态制品兼容性](https://github.com/ggml-org/llama.cpp/compare/b6181...b6187) | 2025-08-17 | 整包精度策略原可默认传到各张量；patch embedding 在卷积 lowering 中还决定中间结果 dtype，纠正了仅验 GGUF 格式与整包标签的兼容性判断；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 Quantized Artifact 的 Portability](../../../../books/part-05-inference-system/49-tensorrt-llm.md#quantized-artifact-的-portability-必须包含-scale-semantics-与-kernel-path)，写后复核通过；其余为已有覆盖或仅报告 |

## 4. 证据与知识整合

### [llama.cpp：Vulkan 执行计划及 GGUF 多模态制品兼容性](https://github.com/ggml-org/llama.cpp/compare/b6181...b6187)

- **制品纠错（#15367，`4d19698`）**：[最终 diff](https://github.com/ggml-org/llama.cpp/commit/4d196981d4db79e0105b939eaa7ecd40385b721c)把视觉 `.patch_embd.weight` 的例外下沉至 `MmprojModel.tensor_force_quant`；`MOSTLY_F16` 取 F16，其余取 F32。不是因为 IM2COL 读取了卷积权重的数值：[卷积 lowering](https://github.com/ggml-org/llama.cpp/blob/4d196981d4db79e0105b939eaa7ecd40385b721c/ggml/src/ggml.c#L4338)将权重 dtype 传为 IM2COL **输出** dtype，[该版 CUDA 实现](https://github.com/ggml-org/llama.cpp/blob/4d196981d4db79e0105b939eaa7ecd40385b721c/ggml/src/ggml-cuda/im2col.cu#L83)只接收 F16/F32 输出。改的是转换约束，不是内核新增 BF16 支持；未复跑 GPU、未验证所有 mmproj/后端。主会话已将“权重类型经 lowering 决定临时张量合法域”的反例补到 Ch49 既有制品与实际 kernel 联合验证的论证。
- **加法融合与排序（b6182 / b6184）**：前者只对通过依赖、同形、F32 与对齐检查的 ADD 链消除中间物化；支持不同 stride，descriptor/push constant 与驱动条件不符回退原路径。后者把固定 1024 invocation 的 bitonic 路径换成按列宽取上整二次幂的 pipeline，并区分边界检查、用 shared memory 缓存比较数据；该版支持上界仍为 1024。作者固定短负载对照显示部分 decode 改善，prefill 不同模型方向不一。不将两组 PR 的 Qwen 量化设置混合，不推出服务 SLO 或通用 Vulkan 收益。Ch49 [三类基础优化](../../../../books/part-05-inference-system/49-tensorrt-llm.md#三类基础优化)已解释“合法依赖与资源合格才以融合减少物化、实际算力必须实测”，这两项保留为版本性例证。
- **LFM2-VL 接入（b6183）**：本窗是目标 runtime 的支持发布，非 [Liquid AI 08-12 模型首发](https://www.liquid.ai/blog/lfm2-vl-efficient-vision-language-models)。代码将动态 resize/pad、位置插值、pixel unshuffle 与 projector token 计数接在一起；测试只到作者在有限 CPU/CUDA、图像尺寸与转换设置下的可运行示例。Ch23 [Representation Artifact](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#representation-artifact-必须携带分辨率与下游容量合同)已要求区分输入尺寸、实际网格、处理策略与下游预算；这次接入没有针对官方图块/缩略图流程的等价性或质量增量证据，仅报告版本事实。

方法、精确发布日期、排除样本、对照及 owner 建议措辞均见[作者审阅与交接](../_sources/daily-20250818/AUTHOR_HANDOFF.md)。

## 5. 缺口与下一步

以下为**本窗终态保留项**，不支持正面证据、Books 或无遗漏断言：

1. [Qwen-Image-Edit](https://huggingface.co/Qwen/Qwen-Image-Edit/commits/main) 窗内版本树证实权重已上传，不能证明当时公开。仅接受当日匿名可见原档、平台可见性日志或带日期且明确已开放该版本的作者记录。若核实再定点重开 SRC-QWEN 的 artifact 事件，不把 08-19 官方博客归回本窗。
2. 腾讯混元保持停止；在取得用户提供的可引用当期资料或获准访问后才重开。Google 论文、智谱 Research、百度旧专栏和 MiniMax 技术历史的未覆盖切片见 §2 及来源证据；收到对应的 2025-08-17 可公开历史目录、可证明日期的原始分页或同等当期原证后，只定点重开该来源与主题。

**不属于本窗：** [Qwen-Image-Edit 作者说明](https://qwenlm.github.io/blog/qwen-image-edit/)为北京时间 08-19 公开事件；DeepSeek-V3.1、Seed-OSS 的公告均为 08-21。不同 artifact 的上传或日后发布不是此日报补录对象。

## 6. 复核

复核者：主会话（独立于日报作者 Noether）；Zeno（Ch49 实际写后复核）。

结论：通过

- 核对 14 个每日源及按需触发的入口、停止范围和缺口；独立抽核 arXiv 当窗 CL 原榜及具名后侧 DOI，核到仍是 08-15 批、并非有一批 08-17 论文被跳过。机构目录以来源笔记限定范围，未重读机构全库或把恢复不了的历史片记成已检查。
- 复核全部 1/1 候选的 release 时间、#15367 原始合入时间与精确源码，以及 b6182/b6184 两份不同 Vulkan 对照和 b6183 模型接入范围。不把未取到的 b6186 release、上游模型公告或测试数据当成本窗额外候选。对应版本的修正不是 GPU 实测结果。
- 定点复核日期与排除边界：Qwen-Image-Edit 官方 08-19 与 08-17 权重操作分开；Qwen3 README 安装路径不是新 Attention 机制；Vulkan SQRT 仅单算子，OpenCL 编译失败与 Vulkan 分配讨论没有本窗通用修复。对另外的构建和刊物索引代表样本只核已披露范围，不宣称全主题无遗漏。
- Zeno 独立读回 [Ch49 实际段落](../../../../books/part-05-inference-system/49-tensorrt-llm.md#quantized-artifact-的-portability-必须包含-scale-semantics-与-kernel-path)、章末来源与两侧论证，以相同 commit 的类型创建链及 CUDA 支持范围校对通过。其余两个 Vulkan 与 LFM2-VL 不产生第二处 Books 差额。
- V3 结构与一致性校验、本地文件链接和锚点检查通过。
