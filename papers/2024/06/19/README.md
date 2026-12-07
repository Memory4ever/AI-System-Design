# Daily Research — 2024-06-19

**规范：** V3
**窗口：** 2024-06-18 ～ 2024-06-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:58:43+08:00

## 1. 结论

窗口官方 arXiv 原榜分三栏 872 / 84 / 604，合并共 1,560 个原始身份。经登记分类入口、题摘主题、家族去重和原件证据筛选，最终审阅 **104 个家族**，其中深入 52、标准 52。普通 arXiv New 77、Cross 2、原榜重要替换 16、New 的同家族晚到证据 1，其它有确定时钟的作者/工程材料 8。Quest 的页级极值上界改变每次读取集合，仍保留完整 KV；已在 Ch45 增补一段。数据筛选测量与 trellis 码两个主题核为已有覆盖。工程侧则分别闭合同一公开 SDK 的前缀资源寿命、模型间评测口径和 GLM 非流式响应差额。已通过独立验收。覆盖缺口及重开条件见第 5 节。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research 回放](https://web.archive.org/web/20240618110012id_/https://openai.com/research/)、[公告 RSS](https://openai.com/news/rss.xml)、[API 历史](https://developers.openai.com/api/docs/changelog)及[官方包时间](https://pypi.org/pypi/openai/json)。RSS 在窗内列 Paf 08:45Z、Clay 07:00Z，均已在原案例正文检查，包无当窗分发。 | 受阻 | 同期 Research 首页只呈现可见专题与入口。缺完整研究日切；明确识别到的两个案例已按实际证据判为应用自报，无可分离的方法/测量。 |
| SRC-ANTHROPIC | [06-18 12:24:16Z 官方 News 回放](https://web.archive.org/web/20240618122416id_/https://www.anthropic.com/news)，[Research](https://www.anthropic.com/research)、[API](https://platform.claude.com/docs/en/release-notes/overview)和[包时间](https://pypi.org/pypi/anthropic/json)。同期可见最近登记技术文章为 06-12；无当窗 SDK 上传。 | 受阻 | 当前 Research 卡片与同期 News 落地不能给完整目标日的论文清单。 |
| SRC-GOOGLE-AI | [DeepMind 博客 p8–p10](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)、[六月 Blog](https://research.google/blog/2024/06/)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)及 [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。另读 V2A 旧 slug 当期全文、Gemini context caching 正式标签与两个 wheel。India app 扩展 03:30Z 原件与同期回放同窗；Heisenberg 日期项题域不符。 | 受阻 | 完整的 Research/DeepMind 目标日论文切片仍不可见，指定 OpenReview 身份停止。 |
| SRC-META-AI | [同期 Newsroom](https://web.archive.org/web/20240618155025id_/https://about.fb.com/news/2024/06/releasing-new-ai-research-models-to-accelerate-innovation-at-scale/)和[FAIR 后续技页](https://web.archive.org/web/20240618172402id_/https://ai.meta.com/blog/meta-fair-research-new-releases/)，[工程月档](https://engineering.fb.com/2024/06/)及 Llama3、Cookbook main 的 7 个对象，逐核指向的当期工件。JASCO 合并 N392，四项版本/发放差额见正文。 | 受阻 | 研究目录无供检完整当日日档。MTP 受限历史/文件 401，分发声明可核，模型组合和训练匹配保留。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 的 06-07 Qwen2→08-08 Qwen2-Math，另核相邻 p8 和 [Qwen 主线](https://github.com/QwenLM/Qwen3/commits/main?since=2024-06-17&until=2024-06-19) 的 UTC 范围与标签页。 | 已检查 | 有限官方文章/主线切片无新增适用项，未外推旧分支或未在目录刊载的发布。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API changelog](https://api-docs.deepseek.com/updates/)和 DeepSeek-V2、DeepSeek-Coder-V2 目标日 main 与两 V2 模型可见历史。当前主线分别 0 和 1 对象，实际 [Coder V2 PDF](https://github.com/deepseek-ai/DeepSeek-Coder-V2/commit/b12b33c0d9.patch) 与真公共事件完成。 | 已检查 | 技术修订按本窗，arXiv 书面首见在下一天 #68，不重复计模型。 |
| SRC-MOONSHOT | [Kimi 官方更新日志](https://platform.kimi.com/blog/posts/changelog) 可见 05-29→06-28 交界；[官方 GitHub](https://github.com/MoonshotAI) 仅查该时段可确定的模型研究路径。 | 受阻 | 变更日志无本日模型说明，缺 2024-06-18 当期研究目录或具名原件。 |
| SRC-TENCENT-HUNYUAN | 用户停止整个来源及已识别的相同发布身份。 | 受阻 | 等待用户明确恢复范围或授权直接材料。 |
| SRC-ZAI | [智谱研究](https://www.zhipuai.cn/zh/research)、[旧闻 p4](https://www.zhipuai.cn/zh/news?page=4)、[官方版本说明](https://docs.z.ai/release-notes/new-released)；GLM-4/CogVideo/CogVLM2 date-bounded 公开 main 分别 3/0/0 对象，#204 非流式补丁已证。 | 受阻 | 当期全机构研究目录无法恢复；三条主线查到有限查询尾，不由目录现状宣称机构当天无别件。 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 与[作者主体](https://github.com/ByteDance-Seed)；官方 2024 API 论文页 19+18+10、博客 2+0 后 false。 | 受阻 | 回包计数论文 47/52、博客 2/31，公开字段只对实际返还项有证明力。缺失 5/29 需要对应当期原始索引或定点日期材料。 |
| SRC-BAIDU-ERNIE | [ERNIE 博客](https://ernie.baidu.com/blog/zh/)、[Paddle ERNIE](https://github.com/PaddlePaddle/ERNIE/releases)、[官方旧版千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 及 qianfan 包。06-18 日志只见实体标注/删/列表改为样本称谓，未证 schema 行为；公开 `develop` 与包无当窗新件。 | 受阻 | 当时文心研究条目的完整原始日切仍未可读。 |
| SRC-XIAOMI-MIMO | [MiMo 早期原件](https://arxiv.org/abs/2505.07608v1)与仓历史锚在 2025，超出目标年。 | 不适用 | 目标日该具名模型研究入口尚不存在。 |
| SRC-MINIMAX | MiniMax [英语技术博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimax.cn/blog)、[Agent 文章入口](https://code.minimax.io/docs/techblog)、[官方 GitHub](https://github.com/MiniMax-AI)。中英文 news p8–10 的当前返回未给 2024-06-18 日切。 | 受阻 | 缺当期原始研究归档，不用当前入口无条目倒推当天无研究。 |
| SRC-ARXIV | [早回放](https://web.archive.org/web/20240618050226id_/https://arxiv.org/list/cs/new)与[窗末前回放](https://web.archive.org/web/20240618154756id_/https://arxiv.org/list/cs/new) 同一 Tuesday 原榜，实际全三栏 872 / 84 / 604；DataCite 两页 1611 个 findable 首登记，OAI `cs` 845 条另核。按研究主题从三个原栏筛选。 | 已检查 | 原榜位次与精确版本合用；无独立日期证据的当前目录项不前移，未把发表月或 OAI datestamp 当首发日。 |
| SRC-LLAMA-CPP | 由 N307 精确论文中的 Qwen/Yitian 710 端侧替代和库分支定点触发。检查[上游历史](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-06-16&until=2024-06-19)和本论文 §§III–IV。 | 已检查 | 无作者补丁对应的上游发布证据，文章的优化是作者实验路径，不当作 llama.cpp 当日新发布。 |
| 表外：[HAL／HPDC](https://hal.science/hal-04614247v1) | N248 的 HAL 原文放行时间为 `06-17T13:44:35Z`，与本窗 arXiv 精确版逐段对读。出版方另有 06-03 印刷会期及 08-30 的线上角色。 | 已检查 | HAL 的同一技术正文已在上一北京日公开。当前 arXiv 的重排未提供新的方法或测量，故本窗不重复评分及 Books 判断。 |
| 表外：[CVF](https://openaccess.thecvf.com/content/CVPR2024/html/Chen_VideoLLM-online_Online_Video_Large_Language_Model_for_Streaming_Video_CVPR_2024_paper.html) | N852 的 camera-ready 说明触发，读取 CVF PDF 与[作者四月原回放](https://web.archive.org/web/20240414010305id_/https://showlab.github.io/videollm-online/)及 v1 Table 3。 | 已检查 | 仅按新版普通模型比较判修订，不扩大到会议其他论文。 |

[来源证据](../_sources/daily-20240619/SOURCE_EVIDENCE.md)保存实际范围、日期与有纠错意义的排除样本。[候选定位](../_sources/daily-20240619/PAPER_NOTES.md)保存三栏编号与版本角色。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [QCQA: Quality and Capacity-aware grouped Query Attention（按注意力头共享误差与 KV 容量搜索不等组）](https://arxiv.org/html/2406.10247v1) | 2024-06-18 | 按注意力头共享误差与 KV 容量搜索不等组；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Flextron: Many-in-One Flexible Large Language Model（用嵌套权重与延迟约束路由选子网）](https://arxiv.org/html/2406.10260v1) | 2024-06-18 | 用嵌套权重与延迟约束路由选子网；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [CoMM: A Coherent Interleaved Image-Text Dataset for Multimodal Understanding and Generation（用同源图文顺序测 interleaved 生成与上下文理解）](https://arxiv.org/html/2406.10462v1) | 2024-06-18 | 用同源图文顺序测 interleaved 生成与上下文理解；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Unlocking Large Language Model's Planning Capabilities with Maximum Diversity Fine-tuning（用任务图表示挑选结构分散的少量规划训练样本）](https://arxiv.org/html/2406.10479v1) | 2024-06-18 | 用任务图表示挑选结构分散的少量规划训练样本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FuseMax: Leveraging Extended Einsums to Optimize Attention Accelerator Design（以扩展 einsum 表示在线 softmax 与阵列的分块依赖）](https://arxiv.org/html/2406.10491v1) | 2024-06-18 | 以扩展 einsum 表示在线 softmax 与阵列的分块依赖；3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [Memory Faults in Activation-sparse Quantized Deep Neural Networks: Analysis and Mitigation using Sharpness-aware Training（在量化且激活稀疏模型上拆解正常与有读写错误时的质量）](https://arxiv.org/html/2406.10528v1) | 2024-06-18 | 在量化且激活稀疏模型上拆解正常与有读写错误时的质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Optimization-based Structural Pruning for Large Language Models without Back-Propagation（在冻结权重上以随机 mask 搜索结构剪枝）](https://arxiv.org/html/2406.10576v1) | 2024-06-18 | 在冻结权重上以随机 mask 搜索结构剪枝；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [BlockPruner: Fine-grained Pruning for Large Language Models（把注意力和 MLP residual 分支分开作为剪枝单位）](https://arxiv.org/html/2406.10594v1) | 2024-06-18 | 把注意力和 MLP residual 分支分开作为剪枝单位；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [On the Hardness of Faithful Chain-of-Thought Reasoning in Large Language Models（将早答下的过程敏感度与答案正确率并看）](https://arxiv.org/html/2406.10625v1) | 2024-06-18 | 将早答下的过程敏感度与答案正确率并看；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Seeing Clearly, Answering Incorrectly: A Multimodal Robustness Benchmark for Evaluating MLLMs on Leading Questions（对同图设计匹配与错配前提，区分识图和跟随问法）](https://arxiv.org/html/2406.10638v1) | 2024-06-18 | 对同图设计匹配与错配前提，区分识图和跟随问法；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [UniZero: Generalized and Efficient Planning with Scalable Latent World Models（分开潜在当前状态与世界模型的历史输入）](https://arxiv.org/html/2406.10667v1) | 2024-06-18 | 分开潜在当前状态与世界模型的历史输入；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [CoLoR-Filter: Conditional Loss Reduction Filtering for Targeted Language Model Pre-training（用两个辅助模型的文档损失差选择预训练样本）](https://arxiv.org/html/2406.10670v1) | 2024-06-18 | 用两个辅助模型的文档损失差选择预训练样本；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Breaking the Memory Wall: A Study of I/O Patterns and GPU Memory Utilization for Hybrid CPU-GPU Offloaded Optimizers（细测 ZeRO-3 混合卸载的训练阶段与 PCIe 竞争）](https://arxiv.org/html/2406.10728v1) | 2024-06-18 | 细测 ZeRO-3 混合卸载的训练阶段与 PCIe 竞争；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Quest: Query-Aware Sparsity for Efficient Long-Context LLM Inference（按当前 query 用逐维 Key 极值给 KV 页提出读取集合）](https://arxiv.org/html/2406.10774v1) | 2024-06-18 | 按当前 query 用逐维 Key 极值给 KV 页提出读取集合；3 + 3 + 3 = 9 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45 KV Cache](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [RoseLoRA: Row and Column-wise Sparse Low-rank Adaptation of Pre-trained Language Model for Knowledge Editing and Fine-tuning（同步选择 LoRA 因子的输入列和输出行）](https://arxiv.org/html/2406.10777v1) | 2024-06-18 | 同步选择 LoRA 因子的输入列和输出行；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ShareLoRA: Parameter Efficient and Robust Large Language Model Fine-tuning via Shared Low-Rank Adaptation（比较跨层共享 A、B 或两因子的迁移与容量）](https://arxiv.org/html/2406.10785v1) | 2024-06-18 | 比较跨层共享 A、B 或两因子的迁移与容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Physically Embodied Gaussian Splatting: A Realtime Correctable World Model for Robotics（用多视实际图像校正 Gaussian 表征在仿真里的滚动状态）](https://arxiv.org/html/2406.10788v1) | 2024-06-18 | 用多视实际图像校正 Gaussian 表征在仿真里的滚动状态；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Diffusion Model With Optimal Covariance Matching（把逆扩散协方差保真与采样网络调用分开）](https://arxiv.org/html/2406.10808v1) | 2024-06-18 | 把逆扩散协方差保真与采样网络调用分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Exposing the Achilles' Heel: Evaluating LLMs Ability to Handle Mistakes in Mathematical Reasoning（分辨中间数学推导错误、改正与最终答对）](https://arxiv.org/html/2406.10834v1) | 2024-06-18 | 分辨中间数学推导错误、改正与最终答对；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Leading Whitespaces of Language Models' Subword Vocabulary Poses a Confound for Calculating Word Probabilities（重算以空白开头的 subword 导致的词概率归属）](https://arxiv.org/html/2406.10851v1) | 2024-06-18 | 重算以空白开头的 subword 导致的词概率归属；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Joint Audio and Symbolic Conditioning for Temporally Controlled Text-to-Music Generation（以不同时间分辨率条件约束音乐 Flow Matching）](https://arxiv.org/html/2406.10970v1) | 2024-06-18 | 以不同时间分辨率条件约束音乐 Flow Matching；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [ViD-GPT: Introducing GPT-style Autoregressive Generation in Video Diffusion Models（视频扩散中让过去帧成为可缓存的自回归提示）](https://arxiv.org/html/2406.10981v1) | 2024-06-18 | 视频扩散中让过去帧成为可缓存的自回归提示；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Taking a Deep Breath: Enhancing Language Modeling of Large Language Models with Sentinel Tokens（增加可读归纳 sentinel 作为块语义通道）](https://arxiv.org/html/2406.10985v1) | 2024-06-18 | 增加可读归纳 sentinel 作为块语义通道；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Optimized Speculative Sampling for GPU Hardware Accelerators（在投机采样末段区分精确设备运算与近似路径）](https://arxiv.org/html/2406.11016v1) | 2024-06-18 | 在投机采样末段区分精确设备运算与近似路径；3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [An Analysis on Quantizing Diffusion Transformers（以首个高噪声采样步校准 DiT 激活并另行分组量化权重）](https://arxiv.org/html/2406.11100v1) | 2024-06-18 | 以首个高噪声采样步校准 DiT 激活并另行分组量化权重；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Watch Every Step! LLM Agent Learning via Iterative Step-Level Process Refinement（用步级过程反馈再训练 Agent 的正常执行策略）](https://arxiv.org/html/2406.11176v1) | 2024-06-18 | 用步级过程反馈再训练 Agent 的正常执行策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Learning Iterative Reasoning through Energy Diffusion（学习分阶段能量面来做逐步推断）](https://arxiv.org/html/2406.11179v1) | 2024-06-18 | 学习分阶段能量面来做逐步推断；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Save It All: Enabling Full Parameter Tuning for Federated Large Language Models via Cycle Black Gradient Descent（联邦训练循环全参子块，每轮仅传其中一块）](https://arxiv.org/html/2406.11187v1) | 2024-06-18 | 联邦训练循环全参子块，每轮仅传其中一块；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AvaTaR: Optimizing LLM Agents for Tool-Assisted Knowledge Retrieval（以一组成功失败检索轨迹修订工具调用指令）](https://arxiv.org/html/2406.11200v1) | 2024-06-18 | 以一组成功失败检索轨迹修订工具调用指令；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Multimodal Needle in a Haystack: Benchmarking Long-Context Capability of Multimodal Large Language Models（把多图检索判据分成子图索引、图号与拒答）](https://arxiv.org/html/2406.11230v1) | 2024-06-18 | 把多图检索判据分成子图索引、图号与拒答；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Probing the Decision Boundaries of In-context Learning in Large Language Models（可视化 ICL 分类的非平滑决策区域）](https://arxiv.org/html/2406.11233v1) | 2024-06-18 | 可视化 ICL 分类的非平滑决策区域；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [QTIP: Quantization with Trellises and Incoherence Processing（将权重码字的跨元素依赖限制在硬件友好的 trellis）](https://arxiv.org/html/2406.11235v1) | 2024-06-18 | 将权重码字的跨元素依赖限制在硬件友好的 trellis；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49 权重码的算术结构](../../../../books/part-05-inference-system/49-tensorrt-llm.md#重构水平与算术结构是另外的选择维度) |
| [What Kinds of Tokens Benefit from Distant Text? An Analysis on Long Context Language Modeling（从聚合 PPL 拆出不同 token 与位置的回报）](https://arxiv.org/html/2406.11238v1) | 2024-06-18 | 从聚合 PPL 拆出不同 token 与位置的回报；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Unifying Multimodal Retrieval via Document Screenshot Embedding（直接嵌入文档截图检索，而以 OCR/自然文本作对照）](https://arxiv.org/html/2406.11251v1) | 2024-06-18 | 直接嵌入文档截图检索，而以 OCR/自然文本作对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ExCP: Extreme LLM Checkpoint Compression via Weight-Momentum Joint Shrinking（边训边保存相邻残差，并联动压缩参数和动量）](https://arxiv.org/html/2406.11257v1) | 2024-06-18 | 边训边保存相邻残差，并联动压缩参数和动量；3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [The Fall of ROME: Understanding the Collapse of LLMs in Model Editing（用编辑和模型行为比较定位 ROME 的顺序失配）](https://arxiv.org/html/2406.11263v1) | 2024-06-18 | 用编辑和模型行为比较定位 ROME 的顺序失配；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Mitigating Large Language Model Hallucination with Faithful Finetuning（分开训练普通回答、证据提取及对证据条件回答）](https://arxiv.org/html/2406.11267v1) | 2024-06-18 | 分开训练普通回答、证据提取及对证据条件回答；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MINT-1T: Scaling Open-Source Multimodal Data by 10x: A Multimodal Dataset with One Trillion Tokens（以网页、普通文档等不同来源组成 interleaved 预训练流）](https://arxiv.org/html/2406.11271v1) | 2024-06-18 | 以网页、普通文档等不同来源组成 interleaved 预训练流；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Skip-Layer Attention: Bridging Abstract and Detailed Dependencies in Transformers（让部分注意力头直接访问前方层的状态）](https://arxiv.org/html/2406.11274v1) | 2024-06-18 | 让部分注意力头直接访问前方层的状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Self-training Large Language Models through Knowledge Detection（用模型自有知识可用性的代理筛自训练偏好）](https://arxiv.org/html/2406.11275v1) | 2024-06-18 | 用模型自有知识可用性的代理筛自训练偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Do Not Design, Learn: A Trainable Scoring Function for Uncertainty Estimation in Generative LLMs（以生成 token 与概率共同训练 response-level 不确定性评分器）](https://arxiv.org/html/2406.11278v1) | 2024-06-18 | 以生成 token 与概率共同训练 response-level 不确定性评分器；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [i-SRT: Aligning Large Multimodal Models for Videos by Iterative Self-Retrospective Judgment（从视频模型对自身输出的复审构造下一轮偏好）](https://arxiv.org/html/2406.11280v1) | 2024-06-18 | 从视频模型对自身输出的复审构造下一轮偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GUICourse: From General Vision Language Models to Versatile GUI Agents（拆分 GUI 的元素基础、动作轨迹与对话训练人口）](https://arxiv.org/html/2406.11317v1) | 2024-06-18 | 拆分 GUI 的元素基础、动作轨迹与对话训练人口；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Full-ECE: A Metric For Token-level Calibration on Large Language Models（以类别全分布替代只看 top-1 confidence 的校准度量）](https://arxiv.org/html/2406.11345v1) | 2024-06-18 | 以类别全分布替代只看 top-1 confidence 的校准度量；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [$\textit{Refiner}$: Restructure Retrieval Content Efficiently to Advance Question-Answering Capabilities（训练专门上下文提炼器先跨 chunk 组织证据）](https://arxiv.org/html/2406.11357v1) | 2024-06-18 | 训练专门上下文提炼器先跨 chunk 组织证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Fairer Preferences Elicit Improved Human-Aligned Large Language Model Judgments（按答案顺序变换测 judge 偏好不对称）](https://arxiv.org/html/2406.11370v1) | 2024-06-18 | 按答案顺序变换测 judge 偏好不对称；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A Simple and Effective $L_2$ Norm-Based Strategy for KV Cache Compression（以静态 Key 范数的经验分布设定淘汰候选）](https://arxiv.org/html/2406.11430v1) | 2024-06-18 | 以静态 Key 范数的经验分布设定淘汰候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TRACE the Evidence: Constructing Knowledge-Grounded Reasoning Chains for Retrieval-Augmented Generation（从检索文档提取并逐步拼接带来源的关系链）](https://arxiv.org/html/2406.11460v1) | 2024-06-18 | 从检索文档提取并逐步拼接带来源的关系链；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CrAM: Credibility-Aware Attention Modification in LLMs for Combating Misinformation in RAG（对给定外部来源可信度调节少数读者 attention head）](https://arxiv.org/html/2406.11497v1) | 2024-06-18 | 对给定外部来源可信度调节少数读者 attention head；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Can Many-Shot In-Context Learning Help Long-Context LLM Judges? See More, Judge Better!（把 judge 重复一致与人工评价质量分开）](https://arxiv.org/html/2406.11629v1) | 2024-06-18 | 把 judge 重复一致与人工评价质量分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Base-Rate Effect on LLM Benchmark Performance: Disambiguating Test-Taking Strategies from Benchmark Performance（把选择题的默认位置分布与题目知识分开）](https://arxiv.org/html/2406.11634v1) | 2024-06-18 | 把选择题的默认位置分布与题目知识分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Endor: Hardware-Friendly Sparse Format for Offloaded LLM Inference（根据 offload 瓶颈设计可直接用的稀疏权重格式）](https://arxiv.org/html/2406.11674v1) | 2024-06-18 | 根据 offload 瓶颈设计可直接用的稀疏权重格式；3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [BLoB: Bayesian Low-Rank Adaptation by Backpropagation for Large Language Models（对 LoRA 低秩因子做变分后验并实测不确定度）](https://arxiv.org/html/2406.11675v1) | 2024-06-18 | 对 LoRA 低秩因子做变分后验并实测不确定度；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [TourRank: Utilizing Large Language Models for Documents Ranking with a Tournament-Inspired Strategy（按局部锦标赛晋级做多次重排并统计点数）](https://arxiv.org/html/2406.11678v1) | 2024-06-18 | 按局部锦标赛晋级做多次重排并统计点数；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs（以整条程序的分数代理各模块的指令/示例选型）](https://arxiv.org/html/2406.11695v1) | 2024-06-18 | 以整条程序的分数代理各模块的指令/示例选型；3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [Instruct, Not Assist: LLM-based Multi-Turn Planning and Hierarchical Questioning for Socratic Code Debugging（把普通教学调试的追问状态与验证角色分开）](https://arxiv.org/html/2406.11709v1) | 2024-06-18 | 把普通教学调试的追问状态与验证角色分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Measuring memorization in RLHF for code completion（比较普通代码补全中再训练前后观察到的记忆）](https://arxiv.org/html/2406.11715v1) | 2024-06-18 | 比较普通代码补全中再训练前后观察到的记忆；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Interactive Evolution: A Neural-Symbolic Self-Training Framework For Large Language Models（用普通模拟环境的外部结果筛自训练轨迹）](https://arxiv.org/html/2406.11736v1) | 2024-06-18 | 用普通模拟环境的外部结果筛自训练轨迹；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A Semantic-based Layer Freezing Approach to Efficient Fine-Tuning of Language Models（以训练样本语义路径代理决定要更新的层）](https://arxiv.org/html/2406.11753v1) | 2024-06-18 | 以训练样本语义路径代理决定要更新的层；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DataComp-LM: In search of the next generation of training sets for language models（以固定训练配方和统一测试协议比较数据过滤器）](https://arxiv.org/html/2406.11794v1) | 2024-06-18 | 以固定训练配方和统一测试协议比较数据过滤器；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖 `TRAIN-DATA` [Ch27 数据清理、数据量与训练配比](../../../../books/part-04-training-system/27-data.md#数据质量不能只看-validation-loss) |
| [RepLiQA: A Question-Answering Dataset for Benchmarking LLMs on Unseen Reference Content（用另行委托文档评测是否读取给定参考）](https://arxiv.org/html/2406.11811v1) | 2024-06-18 | 用另行委托文档评测是否读取给定参考；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [How Do Large Language Models Acquire Factual Knowledge During Pretraining?（记录人为注入事实后连续训练中的获取与遗忘）](https://arxiv.org/html/2406.11813v1) | 2024-06-18 | 记录人为注入事实后连续训练中的获取与遗忘；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Iterative Length-Regularized Direct Preference Optimization: A Case Study on Improving 7B Language Models to GPT-4 Level（在多轮偏好训练中显式加入长度相关项）](https://arxiv.org/html/2406.11817v1) | 2024-06-18 | 在多轮偏好训练中显式加入长度相关项；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [WPO: Enhancing RLHF with Weighted Preference Optimization（按当前策略对已有离线 preference 对重权衡）](https://arxiv.org/html/2406.11827v1) | 2024-06-18 | 按当前策略对已有离线 preference 对重权衡；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Language Modeling with Editable External Knowledge（在外部显式知识中区分追加、冲突更新与检索）](https://arxiv.org/html/2406.11830v1) | 2024-06-18 | 在外部显式知识中区分追加、冲突更新与检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Exploring the Role of Large Language Models in Prompt Encoding for Diffusion Models（检查 decoder-only LLM 提取条件的位置偏差与图像适配）](https://arxiv.org/html/2406.11831v1) | 2024-06-18 | 检查 decoder-only LLM 提取条件的位置偏差与图像适配；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Autoregressive Image Generation without Vector Quantization（将自回归图像 token 改成连续条件去噪目标）](https://arxiv.org/html/2406.11838v1) | 2024-06-18 | 将自回归图像 token 改成连续条件去噪目标；3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [mDPO: Conditional Preference Optimization for Multimodal Large Language Models（用同回答换图的条件偏好和各自的增益锚点补 DPO）](https://arxiv.org/html/2406.11839v1) | 2024-06-18 | 用同回答换图的条件偏好和各自的增益锚点补 DPO；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [DiTTo-TTS: Efficient and Scalable Zero-Shot Text-to-Speech with Diffusion Transformer（扩散 Transformer 的语音条件与可复用推断结构）](https://arxiv.org/html/2406.11427v1) | 2024-06-18 | 扩散 Transformer 的语音条件与可复用推断结构；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Diffusion Generative Modelling for Divide-and-Conquer MCMC（用条件 score 合并分割数据的近似后验）](https://arxiv.org/html/2406.11664v1) | 2024-06-18 | 用条件 score 合并分割数据的近似后验；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Optimization of Armv9 architecture general large language model inference performance based on Llama.cpp（在同一 Yitian 710 对照里拆编译、低位和手写内核的影响）](https://arxiv.org/html/2406.10816v1) | 2024-06-18 | 在同一 Yitian 710 对照里拆编译、低位和手写内核的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Impact of Quantization on Retrieval-Augmented Generation: An Analysis of Small LLMs（交叉比较量化精度和检索条数）](https://arxiv.org/html/2406.10251v1) | 2024-06-18 | 交叉比较量化精度和检索条数；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DIEKAE: Difference Injection for Efficient Knowledge Augmentation and Editing of Large Language Models（用逐层编码器拟合有无同一外部知识的激活差）](https://arxiv.org/html/2406.10660v1) | 2024-06-18 | 用逐层编码器拟合有无同一外部知识的激活差；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Data Shapley in One Training Run（沿实际训练轨迹估算数据的边际贡献）](https://arxiv.org/html/2406.11011v1) | 2024-06-18 | 沿实际训练轨迹估算数据的边际贡献；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Dynamic Data Mixing Maximizes Instruction Tuning for Mixture-of-Experts（按各数据集的专家负载差异重设指令混合）](https://arxiv.org/html/2406.11256v1) | 2024-06-18 | 按各数据集的专家负载差异重设指令混合；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [An Empirical Investigation of Matrix Factorization Methods for Pre-trained Transformers（分阶段分解权重以减少微调失败）](https://arxiv.org/html/2406.11307v1) | 2024-06-18 | 分阶段分解权重以减少微调失败；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Tokenization Falling Short: The Curse of Tokenization（区分 token 内字符、跨 token 结构和排版扰动的评价）](https://arxiv.org/html/2406.11687v1) | 2024-06-18 | 区分 token 内字符、跨 token 结构和排版扰动的评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Unveiling Encoder-Free Vision-Language Models（把视觉教师用于训练对齐并移出在线编码路径）](https://arxiv.org/html/2406.11832v1) | 2024-06-18 | 轻量 patch 前端和共享语言主干保在线路径，深视觉编码器提供训练对齐目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Scaling the Codebook Size of VQGAN to 100,000 with a Utilization Rate of 99%（用固定视觉特征及共享投影扩展 VQ 码本）](https://arxiv.org/html/2406.11837v1) | 2024-06-18 | 用固定视觉特征及共享投影扩展 VQ 码本；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Tabula: Efficiently Computing Nonlinear Activation Functions for Secure Neural Network Inference v2（补离线预处理的通信与带宽测量）](https://arxiv.org/html/2203.02833v2) | 2024-06-18 | 补离线预处理的通信与带宽测量；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Large Language Models Suffer From Their Own Output: An Analysis of the Self-Consuming Training Loop v2（给自消费训练补独立的多样性和初始化条件）](https://arxiv.org/html/2311.16822v2) | 2024-06-18 | 给自消费训练补独立的多样性和初始化条件；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [EE-LLM: Large-Scale Training and Inference of Early-Exit Large Language Models with 3D Parallelism v3（为早退模型训练补不同形态的辅助损失轨迹）](https://arxiv.org/html/2312.04916v3) | 2024-06-18 | 为早退模型训练补不同形态的辅助损失轨迹；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Learning a Diffusion Model Policy from Rewards via Q-Score Matching v2（补动作条件分布与训练方式对照）](https://arxiv.org/html/2312.11752v2) | 2024-06-18 | 补动作条件分布与训练方式对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MADA: Meta-Adaptive Optimizers through hyper-gradient Descent v3（补相同初值下优化过程与 GPT-2 XL 适配对照）](https://arxiv.org/html/2401.08893v3) | 2024-06-18 | 补相同初值下优化过程与 GPT-2 XL 适配对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Set-Encoder: Permutation-Invariant Inter-Passage Attention for Listwise Passage Re-Ranking with Cross-Encoders v3（更换蒸馏教师和主要 listwise 对照并增可读测量说明）](https://arxiv.org/html/2404.06912v3) | 2024-06-18 | 更换蒸馏教师和主要 listwise 对照并增可读测量说明；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Unifying Demonstration Selection and Compression for In-Context Learning v2（补测缩短 ICL 前缀时可直接比较的显存和每次费用）](https://arxiv.org/html/2405.17062v2) | 2024-06-18 | 补测缩短 ICL 前缀时可直接比较的显存和每次费用；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Improving GFlowNets for Text-to-Image Diffusion Alignment v2（补奖励接近时的多样性与 forward-looking 消融）](https://arxiv.org/html/2406.00633v2) | 2024-06-18 | 补奖励接近时的多样性与 forward-looking 消融；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PyramidKV: Dynamic KV Cache Compression based on Pyramidal Information Funneling v2（增加模型、上下文与预算的跨配置针检对照）](https://arxiv.org/html/2406.02069v2) | 2024-06-18 | 增加模型、上下文与预算的跨配置针检对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Particle Denoising Diffusion Sampler v2（拆开 learned potential 与 SMC，补多维度成本及反例）](https://arxiv.org/html/2402.06320v2) | 2024-06-18 | 拆开 learned potential 与 SMC，补多维度成本及反例；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [How Much Context Does My Attention-Based ASR System Need? v2（补声学上下文在条件、位置编码和网络形状间的分项测量）](https://arxiv.org/html/2310.15672v2) | 2024-06-18 | 补声学上下文在条件、位置编码和网络形状间的分项测量；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Diffusion World Model: Future Modeling Beyond Step-by-Step Rollout for Offline Reinforcement Learning v3（增加相同环境的模拟回报和执行时长对照）](https://arxiv.org/html/2402.03570v3) | 2024-06-18 | 增加相同环境的模拟回报和执行时长对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [FIPO: Free-form Instruction-oriented Prompt Optimization with Preference Dataset and Modular Fine-tuning Schema v2（补本地离线提示优化与在线大模型的成本对照）](https://arxiv.org/html/2402.11811v2) | 2024-06-18 | 补本地离线提示优化与在线大模型的成本对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [A Comprehensive Study of Multilingual Confidence Estimation on Large Language Models v2（补 PaLM 540B 可见置信度方法的比较）](https://arxiv.org/html/2402.13606v2) | 2024-06-18 | 补 PaLM 540B 可见置信度方法的比较；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MindStar: Enhancing Math Reasoning in Pre-trained LLMs at Inference Time v2（用相同数学轨迹区分监督微调与过程评分搜索）](https://arxiv.org/html/2405.16265v2) | 2024-06-18 | 用相同数学轨迹区分监督微调与过程评分搜索；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Attention Meets Post-hoc Interpretability: A Mathematical Perspective v2（补多层多头分类器的注意力与局部解释对照）](https://arxiv.org/html/2402.03485v2) | 2024-06-18 | 补多层多头分类器的注意力与局部解释对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [VideoLLM-online: Online Video Large Language Model for Streaming Video v1（把早期在线视频框架的实验扩到 Llama-3 与不同视觉 token 密度）](https://arxiv.org/html/2406.11816v1) | 2024-06-18 | 把早期在线视频框架的实验扩到 Llama-3 与不同视觉 token 密度；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [GLM-4 #204：非流式工具分支匹配请求的工具列表](https://github.com/zai-org/GLM-4/pull/204.patch) | 2024-06-18 | 修正非流式响应中的工具列表和函数签名；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Meta Chameleon 研究发行：面向文本输出的许可工件](https://ai.meta.com/resources/models-and-libraries/chameleon-downloads/) | 2024-06-18 | 交付 7B/34B 中符合许可及输出条件的研究组件；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [FAIR Multi-token Prediction：代码补全预训模型发放公告](https://web.archive.org/web/20240618155025id_/https://about.fb.com/news/2024/06/releasing-new-ai-research-models-to-accelerate-innovation-at-scale/) | 2024-06-18 | 既有训练机制追加有明确使用限制的预训模型交付角色；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [AudioSeal #36：追加本地检测的训练工件](https://github.com/facebookresearch/audioseal/commit/3cff28be3a8f4606c735bde4f17ab89dbe00ff31) | 2024-06-18 | 在既有局部语音归属检测后补公开训练源码和文档；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Llama Cookbook #411：H2O 示例合入 main](https://github.com/meta-llama/llama-cookbook/commit/4e1466c5729de6a3b17a32720cbfb7a09165a2cb.diff) | 2024-06-18 | 核定 H2O 主线 XSUM/streaming 路径，早期 Needle 退出合并树；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DeepSeek-Coder-V2：作者 PDF 澄清 SWE-Bench Lite 的口径](https://github.com/deepseek-ai/DeepSeek-Coder-V2/commit/b12b33c0d9480873729143e474657ab3ca163159.patch) | 2024-06-18 | 明确结果是 Lite 300 普通缺陷以及不同模型的 harness 来源；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Gemini API：显式缓存由模型绑定并有自身存续期](https://github.com/google-gemini/deprecated-generative-ai-python/releases/tag/v0.7.0) | 2024-06-18 | 用命名资源复用绑定模型的前缀与创建时配置；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Google DeepMind V2A：为普通视频条件化生成配乐和音效](https://web.archive.org/web/20240617192202id_/https://deepmind.google/discover/blog/generating-audio-for-video/) | 2024-06-18 | 将视频像素压缩特征和可选文本条件交给音频去噪；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [QCQA: Quality and Capacity-aware grouped Query Attention（按注意力头共享误差与 KV 容量搜索不等组）](https://arxiv.org/html/2406.10247v1)

原榜 N11。§§3.1–3.3、§§4.1–4.3。以各层原始头到共享代表的权重平方误差作为代理，并在容量约束上搜索分组；报告不更新与继续微调两个对照。不同分组会给相同 KV 条目预算带来不同质量；代理相关性和所试重训练限定结论，非任意 checkpoint 可直接重排，也未验证不等组 kernel 的吞吐。 头不等组的搜索依赖额外继续训练，留作受限架构测点。

### [Flextron: Many-in-One Flexible Large Language Model（用嵌套权重与延迟约束路由选子网）](https://arxiv.org/html/2406.10260v1)

原榜 N23。§§3.1–3.2、§§5.2–5.5。先按校准重要性重新排列，从已有模型继续训练嵌套宽度；再优化给定目标预算的 routing，按输入选子网。训练 token 开销分别记 continued training 与 router tuning；表 1 和消融支持相同家族的质量/计算折衷，依赖训练和目标硬件测量。本文不把相同 FLOPs 当等延迟，也不授不同宽度在通用 runtime 下同一吞吐。 嵌套与输入路由组合是单家族测点，原硬件和宽度适配未闭，不改通用部署条件。

### [CoMM: A Coherent Interleaved Image-Text Dataset for Multimodal Understanding and Generation（用同源图文顺序测 interleaved 生成与上下文理解）](https://arxiv.org/html/2406.10462v1)

原榜 N132。§3、§§4.1–4.2、§§5.2–5.3 大小尺寸及输入组合对照。多图文步骤通过任务内故事连贯性和位置对齐筛选，构造逐步交织的输入和输出；评测把图片生成/检索与语言衔接分看。数据源及合成文字会改变难度，人工或相似度评分均未验证跨域视觉事实。

### [Unlocking Large Language Model's Planning Capabilities with Maximum Diversity Fine-tuning（用任务图表示挑选结构分散的少量规划训练样本）](https://arxiv.org/html/2406.10479v1)

原榜 N139。§§3.1–3.2、§5.1 的跨任务对照与 §5.2 样本筛选实验。把对象及初态/目标谓词构成图而以最大多样性挑训练样本；与同任务预算随机或文本相似调研分开。PDDL 验证只属固定小型任务和求解环境，跨域可能失配，既非模型内部可复用计划也非授权证据。

### [FuseMax: Leveraging Extended Einsums to Optimize Attention Accelerator Design（以扩展 einsum 表示在线 softmax 与阵列的分块依赖）](https://arxiv.org/html/2406.10491v1)

原榜 N144。原 §V/§VI 的映射和 Fusion 分析、Figs. 4–8。放置一维归一执行单元与二维矩阵阵列，通过跨分块交错的 score、最大值修正与输出累加降低片上保留和负载不平衡。比较绑定空间阵列的建模与算子规模，保带宽、片上容量和模型形状条件；未流片，也没有完整 LLM 服务测量。 延迟和利用率取决于论文阵列、SRAM 与 workload，留为现有硬件映射的定点对照。

### [Memory Faults in Activation-sparse Quantized Deep Neural Networks: Analysis and Mitigation using Sharpness-aware Training（在量化且激活稀疏模型上拆解正常与有读写错误时的质量）](https://arxiv.org/html/2406.10528v1)

原榜 N167。Fig. 1、Figs. 2–4 和实验段比较基线、稀疏和 sharpness-aware 训练。只采有限量化模型上的故障鲁棒性统计与模拟延时分界，始终把普通无故障兼容和控制条件单列；没有真实硬件现场故障样本或可靠性保证。与 Ch54 已有风险边界一致，局部数值留报告。

### [Optimization-based Structural Pruning for Large Language Models without Back-Propagation（在冻结权重上以随机 mask 搜索结构剪枝）](https://arxiv.org/html/2406.10576v1)

原榜 N191。§§3.1–3.2 Fig. 2、§§4.2–4.3 Tables 1–2。把可移除的结构对应 Bernoulli mask，借完整前向损失估计采样概率的梯度，分别测 channel/head 和层。模型权重不反传但仍支付多份候选前向与代理噪声；Wanda 初始化和校准语料影响，PPL 不能代替真实算子加速。

### [BlockPruner: Fine-grained Pruning for Large Language Models（把注意力和 MLP residual 分支分开作为剪枝单位）](https://arxiv.org/html/2406.10594v1)

原榜 N201。§§3.1–3.3 与 §§4.2/5.1–5.4。每步以 held-out 小样本 PPL 给可删分支评分并重算，和按整层、一次性排序相比可避免绑定两种分支。原实验多数限制在 30% 以下，参数比例、激活尺寸与内核排布开销不可交换；随机校准分布也会改排序。

### [On the Hardness of Faithful Chain-of-Thought Reasoning in Large Language Models（将早答下的过程敏感度与答案正确率并看）](https://arxiv.org/html/2406.10625v1)

原榜 N213。§§3.1–3.3、§4.2 与附录 Tables 1–4 对 ICL、再训练和受控表征干预，部分提示提升的代理在任务和基座之间不能保持。提前回答是否改变只暴露可观察行为，既不读出内部推理，也不能由生成解释或单一正确率断言忠实。

### [Seeing Clearly, Answering Incorrectly: A Multimodal Robustness Benchmark for Evaluating MLLMs on Leading Questions（对同图设计匹配与错配前提，区分识图和跟随问法）](https://arxiv.org/html/2406.10638v1)

原榜 N222。§§3–5、§6.2–6.3。普通图像中主体及属性不变，以中性/带误导前提的问题拆开回答误差，结合单独训练集的对照看是否能压低错误跟随。保问题构造、人审范围及模型版本，分数不能作为真实未知分布的视觉验证，也不授权自动纠正。

### [UniZero: Generalized and Efficient Planning with Scalable Latent World Models（分开潜在当前状态与世界模型的历史输入）](https://arxiv.org/html/2406.10667v1)

原榜 N232。§§3.2.1–3.3、§§4.2–4.4。Transformer 维护 latent history 以预测下一潜状态、reward 与 policy/value，树搜索按前缀滚动消费。四个代表性 Atari 场景见 Fig. 4，Atari100k 其余结果见附录 Table 8；有长延迟信号的普通 VisualMatch 在另一配置比较历史/上下文长度；树搜索成本与 representation drift 未由收益消除，结论限模拟任务。 主要增量在模拟环境的 history horizon 范围，现有世界模型与规划 owner 不新增运行契约。

### [CoLoR-Filter: Conditional Loss Reduction Filtering for Targeted Language Model Pre-training（用两个辅助模型的文档损失差选择预训练样本）](https://arxiv.org/html/2406.10670v1)

原榜 N233。§§2.1–2.3/4.2、§§5.2/6.2 与 Fig. 3/Table 1。分开辅助模型打分与目标模型的训练费用；用候选文档的目标条件 loss 相对先验 loss 排序，150M 辅助给 1.2B 目标模型选取不同语料。目标域、训练预算、候选池与去重影响增益，不能把 Books 目标语料 PPL 当所有下游质量。 以固定目标域的辅助打分代替现行训练选择仍需目标面验证，留该条件对照。

### [Breaking the Memory Wall: A Study of I/O Patterns and GPU Memory Utilization for Hybrid CPU-GPU Offloaded Optimizers（细测 ZeRO-3 混合卸载的训练阶段与 PCIe 竞争）](https://arxiv.org/html/2406.10728v1)

原榜 N259。原 Figs. 2–4、Table 2。把参数、梯度和优化器 subgroups 的 GPU/CPU 驻留与跨设备传输时段分解；单卡 13B 的 microbatch 1 与梯度积累 2 的 trace 只说明该配置。对比 offload 规模、PCIe 双向利用、主存的实际流量，以及不同 DP/TP 时的阶段变化，模拟预算不能替代实际配置测量。 本材料的新增属于已知卸载机制的诊断切片，章节不据 PCIe 曲线改总体判断。

### [Quest: Query-Aware Sparsity for Efficient Long-Context LLM Inference（按当前 query 用逐维 Key 极值给 KV 页提出读取集合）](https://arxiv.org/html/2406.10774v1)

原榜 N283。§§3.4–3.5/4.2–4.3、Alg. 1 和 Figs. 9–10。每页逐维取 min/max，再按当前 q 各坐标选乘积上界并求和。上界用于 Top-K 提议，选后按原 K/V 算选中集合，完整 KV 仍驻留。原实验首两层 dense。Llama2-7B RTX4090/CUDA12.2 的 32K/2048 token 配置，Fig. 9 自注意阶段为 7.03×；同 32K/2048 的 Fig. 10 是 4-bit 权重下单批 decode 每 token 2.23×，采样时间不计；另有 FP16 1.74×。同一 v1 摘要入口把两个倍率颠倒，HTML 正文摘要与 Figs. 9–10 一致，以图和实验定义为准。§3.5 的 64K/页大小16/所谓 Top 4K 页会选完整集合，不能借此例宣称 8× 少读。质量限所列长文任务，漏选、元数据扫描和 gather 费用须独立校验。 已把页极值上界、统计版本与未选页回退落入页级选择前后文。

### [RoseLoRA: Row and Column-wise Sparse Low-rank Adaptation of Pre-trained Language Model for Knowledge Editing and Fine-tuning（同步选择 LoRA 因子的输入列和输出行）](https://arxiv.org/html/2406.10777v1)

原榜 N286。§§4.1–4.2、§5.2 Tables 1–3 和 §5.3。用 sensitivity 代理筛低秩更新方向并构造行列掩码，区分因子零值与乘积更新稀疏性。语义/编辑实验有改善，原算术四组平均 LoRA 更好；需要保存 mask 形状与合并身份，不能凭稀疏度推实时。

### [ShareLoRA: Parameter Efficient and Robust Large Language Model Fine-tuning via Shared Low-Rank Adaptation（比较跨层共享 A、B 或两因子的迁移与容量）](https://arxiv.org/html/2406.10785v1)

原榜 N288。§3、§§5.1–5.5、§6.1。跨层只绑定部分低秩因子以保层间差异，任务与 checkpoint 共有的输入维和投影角色须对齐。表中不同基座/任务最优共享形式不同；保存参数变少与前向 FLOPs 无一一对应，也未证明复制到任意架构。

### [Physically Embodied Gaussian Splatting: A Realtime Correctable World Model for Robotics（用多视实际图像校正 Gaussian 表征在仿真里的滚动状态）](https://arxiv.org/html/2406.10788v1)

原榜 N291。§§3.1–3.2、§4 和 §6。先绑定渲染高斯与粒子物理，再用受测摄像头图像残差更新预测。把普通台架上的追踪/重建与模拟精度分离，目标部分不可见时状态会漂移；所报 30 Hz 依赖三相机、硬件与小场景，不能交给任意控制闭环。 Ch25 已把表征重建、状态更新与观测回放分开。本次校正幅度、频率和传感器布局只限作者台架。

### [Diffusion Model With Optimal Covariance Matching（把逆扩散协方差保真与采样网络调用分开）](https://arxiv.org/html/2406.10808v1)

原榜 N301。§§2.1–2.2、§3 Table 1 和 §4。用 Rademacher 方向的 Hessian 向量乘积构造逐维随机监督，在平方损失外对方向求期望训练协方差对角网络。固定/各向同性对照与从真实 score、学得 score 得来的误差分开；训练附加网络与采样额外调用计费。Thm. 2 只在指定期望目标上识别对角，二维高斯混合上 DDPM/DDIM 质量不能推任意数据分布或整个采样轨迹无偏。

### [Exposing the Achilles' Heel: Evaluating LLMs Ability to Handle Mistakes in Mathematical Reasoning（分辨中间数学推导错误、改正与最终答对）](https://arxiv.org/html/2406.10834v1)

原榜 N317。§§2.1–2.2、§§4.1–4.4。两种错误来源用于检测和恢复，保人工/规则生成与模型产生的错误分布差异。即使得出对答案，是否定位错误与是否沿正确步骤属不同评价；不能从题集或纠错模式读出内部过程。

### [Leading Whitespaces of Language Models' Subword Vocabulary Poses a Confound for Calculating Word Probabilities（重算以空白开头的 subword 导致的词概率归属）](https://arxiv.org/html/2406.10851v1)

原榜 N327。§§2.1–2.3、§3。先核分词是否把下一词开头空格并入其事件；为同样字符串序列改用 trailing-whitespace 事件的概率再算 surprisal。局部花园小径对照说明标点和空格改变估计，指标校正受 tokenizer 约束，不说明新模型读懂语法。

### [Joint Audio and Symbolic Conditioning for Temporally Controlled Text-to-Music Generation（以不同时间分辨率条件约束音乐 Flow Matching）](https://arxiv.org/html/2406.10970v1)

原榜 N392。§§3.1–3.3 Figs. 1–2、§§4–6 Tables 1–4。全局文本与时间对齐的鼓/和弦/旋律条件各进相同生成过程，源分离后的时间池化/带宽控制限制直接复制，兼顾可控性和生成质量。人评与离线尺度、内部与 MusicCaps 结果分开，同期新闻明确代码/权重后到，测试局部载体不证明作品一致或全面优于生成模型。 多路音频条件在当前原型的测量收益及工件角色留报告，现有可控生成职责不变。

### [ViD-GPT: Introducing GPT-style Autoregressive Generation in Video Diffusion Models（视频扩散中让过去帧成为可缓存的自回归提示）](https://arxiv.org/html/2406.10981v1)

原榜 N397。§§3.2–3.4、§§4.3–4.4 Table 4。用因果时序把已完成帧的注意力状态供后面帧块重用，训练含帧提示，空间和去噪阶段仍各自计算。A800 上的 256×256 FPS 与 MSR-VTT 指标分看，过去帧固定和 KV 增长、误差传播影响长序列，非任意 video diffusion 可直接改。 这份新增依赖训练配方和实际视频 FPS，先保该因果缓存配置的证据，现有时序依赖章节已解释原则。

### [Taking a Deep Breath: Enhancing Language Modeling of Large Language Models with Sentinel Tokens（增加可读归纳 sentinel 作为块语义通道）](https://arxiv.org/html/2406.10985v1)

原榜 N399。§§3.1–3.2、§4 Tables 1–2。修改可见关系，使学到的 sentinel 聚合前段普通 token，而普通 token 原本的历史通道仍在；有相同训练设置下可变块长和常见 OOD 对照。语言模型重新微调，增加的 token 和代价未消失，不能按此认定已做上下文压缩。

### [Optimized Speculative Sampling for GPU Hardware Accelerators（在投机采样末段区分精确设备运算与近似路径）](https://arxiv.org/html/2406.11016v1)

原榜 N416。§§3.2.1–3.2.2/4、附录 Table 4。精确分支保持已声明的 target 校正规则并简化设备计算，近似分支另改具体采样工作量和分布；剖析表支持特定 GPU 语音和摘要任务的局部差异，保被拒绝前缀回退及兼容，不能将两分支的倍率和一致性合写。 精确与失真路径的分布边界由 Ch48 现行规则承载，具体 kernel/任务读数留报告。

### [An Analysis on Quantizing Diffusion Transformers（以首个高噪声采样步校准 DiT 激活并另行分组量化权重）](https://arxiv.org/html/2406.11100v1)

原榜 N464。§§3.3.1–3.3.2、§4 Tables 1–2/Figs. 2–4。比较一次校准与跨 50 步合并尺度，在 PixArt-α 指定采样/数据下看 SQNR 与样图。动态分布及条件分支可能改变最利步，实验仅属初步模型/配置，算术低位支持与实际低 bit kernel 性能另验。 首步校准时钟有明显模型依赖，保局部 SQNR 与样图证据。

### [Watch Every Step! LLM Agent Learning via Iterative Step-Level Process Refinement（用步级过程反馈再训练 Agent 的正常执行策略）](https://arxiv.org/html/2406.11176v1)

原榜 N510。§§3.1–3.3、§§5.2–5.5。先从全轨迹得到局部奖惩估计，再以反馈重选经验迭代；在有限常规任务、步级数与最终结果分别测。不能把局部 reward 当独立授权或生产工具对象真实状态，保数据和部署差异。

### [Learning Iterative Reasoning through Energy Diffusion（学习分阶段能量面来做逐步推断）](https://arxiv.org/html/2406.11179v1)

原榜 N512。§§3.1–3.4、§§4.1–4.3。在连续与离散玩具推断中以未知输出状态初始化，通过多个噪声级能量学习和迭代求解；比直接输出/一层能量的对照限作者数据。停止规则与梯度代价和最终正确性须分开，不能当真实规划执行保证。

### [Save It All: Enabling Full Parameter Tuning for Federated Large Language Models via Cycle Black Gradient Descent（联邦训练循环全参子块，每轮仅传其中一块）](https://arxiv.org/html/2406.11187v1)

原榜 N514。§3.3 和 §4.2。客户端按确定周期在训练轮间换活动块，未轮到的参数冻结；全流程可访问全参数但单轮更新自由度受限。对照本地时步、轮数、客户端数据分布和通信 bytes，非同 wall-time 或对任意非 IID 的收敛保证。

### [AvaTaR: Optimizing LLM Agents for Tool-Assisted Knowledge Retrieval（以一组成功失败检索轨迹修订工具调用指令）](https://arxiv.org/html/2406.11200v1)

原榜 N522。§§4.1–4.3、§§5.1–5.2。Actor 的明确可选工具负责召回和排序；Comparator 比较多次正确/错误案例后给整个指令提修订，把新案例 Hit@1 与调用费分开。评估限文本/图片正常检索，不能当工具所有权限或一般 Agent 能力证据。

### [Multimodal Needle in a Haystack: Benchmarking Long-Context Capability of Multimodal Large Language Models（把多图检索判据分成子图索引、图号与拒答）](https://arxiv.org/html/2406.11230v1)

原榜 N538。§§3.2–3.5、§§4.2–4.3。把图像拼片及放置深度当可枚举因素，查已知图块与缺图设置分别记。自动采样尺度和视觉 token 分配变动会改变难度，不能从找图正确推跨多图的语义整合质量。

### [Probing the Decision Boundaries of In-context Learning in Large Language Models（可视化 ICL 分类的非平滑决策区域）](https://arxiv.org/html/2406.11233v1)

原榜 N541。§§3.1–3.2、§§4.1–4.3。固定模型与小规模二类输入，仅改变上下文样本的位置或数量，在流形网格上看局部预测与测试分布的区别。图形分隔可作诊断，但无法用有限二维网格证明任意任务中的平滑性或模型内算法。

### [QTIP: Quantization with Trellises and Incoherence Processing（将权重码字的跨元素依赖限制在硬件友好的 trellis）](https://arxiv.org/html/2406.11235v1)

原榜 N543。§§2.1–2.3/3、§4 及运行时附录。离线不相干变换后以路径代价选择高维码字，线上相邻状态移位共享 bits，并可用计算生成小状态的重构值减少查大表。保存位流和算子形状，区分 bits/weight、解码开销和生成质量；有些选择只有有限的模型和微测支持。 现章 trellis 的共享 bit 窗、常量运算生成码字与少查表代价已覆盖，2024 的特定模型测量留本报告。

### [What Kinds of Tokens Benefit from Distant Text? An Analysis on Long Context Language Modeling（从聚合 PPL 拆出不同 token 与位置的回报）](https://arxiv.org/html/2406.11238v1)

原榜 N546。§§3–6。把同一被测 token 在扩展前缀下的概率变化按词内、位置、频度和信息距离分组；少数平均贡献与多数 token 的单项偏差不同。tokenizer、模型可用长度及原语料人口限定结论，不能据此固定淘汰所有低收益 token。

### [Unifying Multimodal Retrieval via Document Screenshot Embedding（直接嵌入文档截图检索，而以 OCR/自然文本作对照）](https://arxiv.org/html/2406.11251v1)

原榜 N557。§§3.1–3.2、§§4.1–4.4 和 §5。用视觉语言模型把单页截图编码成可检索表示，保表格、样式和布局，不先串行 OCR。比较在特定网页/slide 测试的召回和质量；分辨率/缩放、截图生成及每页视觉计算都计费，不能据此忽略扫描清晰度或替代所有文本检索。

### [ExCP: Extreme LLM Checkpoint Compression via Weight-Momentum Joint Shrinking（边训边保存相邻残差，并联动压缩参数和动量）](https://arxiv.org/html/2406.11257v1)

原榜 N563。§§3.1–3.4、§§4.2–4.4 Tables 1–4。当前快照针对前一份可重建副本编码，分别处理 optimizer 状态和参数更新，依共同支撑修剪、量化和所选重置间隔。Pythia 对照只支持有限训练和任务下有损续训的质量，恢复仍需父身份、链完整、单独测误差/耗时，不是通用无损存档。 Ch35 已把增量链依赖和有界有损恢复分开，联合状态压缩的原模型阈值和成本不通用于训练器。

### [The Fall of ROME: Understanding the Collapse of LLMs in Model Editing（用编辑和模型行为比较定位 ROME 的顺序失配）](https://arxiv.org/html/2406.11263v1)

原榜 N568。§§3.1–3.3/4。对照用来计算编辑向量的 context key 和推理时占用同一位置的实际 key，明示首 token 状态分布异常。连续局部编辑与保留旧任务表现分开测；在该算法/模型出现崩塌并不判断其它权重编辑都是同一原因。

### [Mitigating Large Language Model Hallucination with Faithful Finetuning（分开训练普通回答、证据提取及对证据条件回答）](https://arxiv.org/html/2406.11267v1)

原榜 N571。§§3.1–3.2、§§4.1–4.4。按角色构造监督目标，以实体和 attention 代理定位需要重点训练的生成位置，对照向其它模块的训练范围。所报 TruthfulQA 与有限基座质量只能支持该任务上的不同归因，模型生成的事实链还需独立来源核验。

### [MINT-1T: Scaling Open-Source Multimodal Data by 10x: A Multimodal Dataset with One Trillion Tokens（以网页、普通文档等不同来源组成 interleaved 预训练流）](https://arxiv.org/html/2406.11271v1)

原榜 N573。§§2.1–2.5、§§4.2–4.4。同一 size 下对比组分混合、去重和文档质量，将文本训练量、图片数和任务不同读数分列；本文报告的是论文路径，作者在原稿将数据代码写成后到，不能用当前下载页证明同期全量数据或历史可复现。 本篇先给数据配方与受限消融，尚无可横移的全体数据/复现结论。

### [Skip-Layer Attention: Bridging Abstract and Detailed Dependencies in Transformers（让部分注意力头直接访问前方层的状态）](https://arxiv.org/html/2406.11274v1)

原榜 N575。§3、§§4.2/5.1–5.3。对同一序列让指定 heads 采用跨层来源的表征，比较 head 数、跨层距离和规模；保持当前层的其它路径参加对照。不同层激活、推理缓存载荷和训练适配影响代价，一组语言建模结果未证明可无损替换现有模型。

### [Self-training Large Language Models through Knowledge Detection（用模型自有知识可用性的代理筛自训练偏好）](https://arxiv.org/html/2406.11275v1)

原榜 N576。§§3.3–3.4、§§5.1–5.4。先以模型回答可用程度把偏好对分组，再只让合格样本继续训练；用不同阈值及全量 preference 对照一般任务保留。过滤人口依基座/评分者，不能把筛掉与模型真实知识边界等同。

### [Do Not Design, Learn: A Trainable Scoring Function for Uncertainty Estimation in Generative LLMs（以生成 token 与概率共同训练 response-level 不确定性评分器）](https://arxiv.org/html/2406.11278v1)

原榜 N579。§4、§§5.2–5.5 Tables 1/3/7。学习整段 token 序列及其概率信息的评分，比较手写概率合并、对照未见模型/语言与标签缺失情形。AUROC 判断所试题集的排序，分数可跨人口下降，不能当已校准的正确概率。

### [i-SRT: Aligning Large Multimodal Models for Videos by Iterative Self-Retrospective Judgment（从视频模型对自身输出的复审构造下一轮偏好）](https://arxiv.org/html/2406.11280v1)

原榜 N580。§§3.1–3.2、§§4.2–4.3。迭代生成并复看普通视频下多个答案，使用以视频为条件的判断与旧偏好对造法比较。教师、训练语料与帧数仍影响，作者指标及对视觉 context 的消融不能证反馈是正确事实。

### [GUICourse: From General Vision Language Models to Versatile GUI Agents（拆分 GUI 的元素基础、动作轨迹与对话训练人口）](https://arxiv.org/html/2406.11317v1)

原榜 N599。§§3.1–3.3、§§4.1–4.3。保网页坐标与文本、普通模拟执行与综述性对话的分工，比较训练组分去除后的导航分。只采良性任务、静态状态与授权已给条件；成功率非任意设备、任务或权限安全。

### [Full-ECE: A Metric For Token-level Calibration on Large Language Models（以类别全分布替代只看 top-1 confidence 的校准度量）](https://arxiv.org/html/2406.11345v1)

原榜 N616。§§2–5 的 Full-ECE 定义和训练轨迹。按词表上所有预测概率条件组合，和取最大类的 ECE 各自比较；对 bin 分配及尾部计数敏感，训练过程中趋势不能作为 response 级正确性或新分布校准保证。

### [$\textit{Refiner}$: Restructure Retrieval Content Efficiently to Advance Question-Answering Capabilities（训练专门上下文提炼器先跨 chunk 组织证据）](https://arxiv.org/html/2406.11357v1)

原榜 N622。§§4.1–4.2、§§5–6 与 Table 3。对于同一检索集合先抽取并重组支持句，读者在更短序列上做多跳问答，对比取不同 top-k 和读取器。教师合成标签、跨块漏掉的证据和附加提炼计算须明示；不能替代来源完整性或事实核对。

### [Fairer Preferences Elicit Improved Human-Aligned Large Language Model Judgments（按答案顺序变换测 judge 偏好不对称）](https://arxiv.org/html/2406.11370v1)

原榜 N629。§§3–4 与 §5 Table 1。用交换 pair 顺序的差异辅助选择评价指令，再以独立人类标签对齐度衡量。在同一元评价人口可能关联，不给判断正确、各类公平或跨 evaluator 的因果保证。

### [A Simple and Effective $L_2$ Norm-Based Strategy for KV Cache Compression（以静态 Key 范数的经验分布设定淘汰候选）](https://arxiv.org/html/2406.11430v1)

原榜 N656。§§2–3 与 §6。对模型层上的原始 Norm 与注意力代理做对照，再在给定预算丢弃条目；语言建模、needle 及 passkey的保留率来自不同任务和设定，归一、量化与位置变化需复验。与本日 Quest 的只少读不同，永久淘汰使后续无法重新访问。

### [TRACE the Evidence: Constructing Knowledge-Grounded Reasoning Chains for Retrieval-Augmented Generation（从检索文档提取并逐步拼接带来源的关系链）](https://arxiv.org/html/2406.11460v1)

原榜 N669。§§3.1–3.4、§4.2。将读者的证据序列从整篇文档换成较短链，保持完整检索、文句和抽取三元组对照；提取器及链筛选可能丢支持，分别算图构造与读者 overhead，不授模型引用正确或新事实可信。

### [CrAM: Credibility-Aware Attention Modification in LLMs for Combating Misinformation in RAG（对给定外部来源可信度调节少数读者 attention head）](https://arxiv.org/html/2406.11497v1)

原榜 N688。§§2–3、§4.2 Tables 1–3。把已有来源评分当条件，比较全部 heads 与归因挑选后的子集对最终问答影响。这里只采用检索器提供可信度且固定语料的防御性结果，不将注意力或单集展示作为来源真实性认证，也不移植构造有害材料的做法。

### [Can Many-Shot In-Context Learning Help Long-Context LLM Judges? See More, Judge Better!（把 judge 重复一致与人工评价质量分开）](https://arxiv.org/html/2406.11629v1)

原榜 N750。§§2.2–2.3/3.1–3.3 Figs. 1/6。固定 GPT-4o 评委，比较短提示与较多示例，按评分/成对评选分开计算一致性与人类比较。示例组成和标签符号影响分数，较一致本身不能当较真且迁移到别的 evaluator。

### [The Base-Rate Effect on LLM Benchmark Performance: Disambiguating Test-Taking Strategies from Benchmark Performance（把选择题的默认位置分布与题目知识分开）](https://arxiv.org/html/2406.11634v1)

原榜 N754。§§3.1–3.3 与 Table 2。cloze 比较各选项标签 token 的 likelihood，反事实提示把待选标签放进上下文而使用同一探测输出 token。四种 Nvr-X 重映射各去掉一个固定的正确标签位置，保留答案内容，按最弱分组计。反事实设置减弱但未消除标签基率相关，零样本小模型切片不能据此还原其它 benchmark 的真实能力。

### [Endor: Hardware-Friendly Sparse Format for Offloaded LLM Inference（根据 offload 瓶颈设计可直接用的稀疏权重格式）](https://arxiv.org/html/2406.11674v1)

原榜 N774。§§3.1–3.5/4.2/5.1–5.3。区分 SSD→CPU→GPU 的串联传输、设备直接 I/O、GPU 内格式读取，把分组/索引用于适合当前负载的核函数。模型、低比特或激活稀疏决定格式能否摊销；OPT-66B、Llama2-70B 的端到端报告不能与相同算法的计算核倍率互换，硬件支持与误差检查保留。 此处是不同硬件流量路径之一，Whose IO 依据在报告，不改 Ch54 已有 offload 与复用成本的论证。

### [BLoB: Bayesian Low-Rank Adaptation by Backpropagation for Large Language Models（对 LoRA 低秩因子做变分后验并实测不确定度）](https://arxiv.org/html/2406.11675v1)

原榜 N775。§§3.1–3.4、§§4.2–4.3 Tables 1–2。把后验随机性限制在低秩适配空间，比较参数化和多次预测样本，既看任务分亦看 OOD 校准。固定基座、先验及蒙特卡洛预算，不能把分布内结果当任意分布上可信区间。 在限定基座/数据的后验近似下有效，该校准对照不构成新的发布约束。

### [TourRank: Utilizing Large Language Models for Documents Ranking with a Tournament-Inspired Strategy（按局部锦标赛晋级做多次重排并统计点数）](https://arxiv.org/html/2406.11678v1)

原榜 N777。§§3.1–3.4/4.2–4.4。固定召回池拆小批，重复随机分组累加票数，降低初始位置影响并保留排名预算。TREC DL/BEIR 用特定 ranker 和候选，重复调用是额外支出，信息缺失无法由后段赛制恢复。

### [Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs（以整条程序的分数代理各模块的指令/示例选型）](https://arxiv.org/html/2406.11695v1)

原榜 N785。§§3.1–3.2/4.1–4.4/6。先从任务和程序运行提出候选指令与 demos，再用 Bayesian optimizer 对组合抽样；mini-batch 的 pipeline 分数给 credit 但不能唯一归因哪个模块。回读训练/开发/测试划分、调用次数及多任务反例，较好的组合不保证端到端约束或无开发集过拟合。 整 pipeline 奖励与组件 credit 已有长期原则，搜索器的消融和实际评估费留报告。

### [Instruct, Not Assist: LLM-based Multi-Turn Planning and Hierarchical Questioning for Socratic Code Debugging（把普通教学调试的追问状态与验证角色分开）](https://arxiv.org/html/2406.11709v1)

原榜 N794。§§3.2–3.4/4.2–4.4 Tables 1–2。用有依赖的教学问题树跟踪当前问题，并由 verifier 判断修复状态再更新相邻节点。保模拟学生及多 bug 环境的对照；没有学生真实长期学习、系统授权或安全性实验。

### [Measuring memorization in RLHF for code completion（比较普通代码补全中再训练前后观察到的记忆）](https://arxiv.org/html/2406.11715v1)

原榜 N798。§§3–4、§§5.1–5.2 Figs. 1–3。对有限受控代码样本以普通补全相似度量化记忆，区分监督阶段已有与仅 reward model 看过。只保测量条件和残留区间，不导出泄露操作、通用隐私保证或原训练数据访问。

### [Interactive Evolution: A Neural-Symbolic Self-Training Framework For Large Language Models（用普通模拟环境的外部结果筛自训练轨迹）](https://arxiv.org/html/2406.11736v1)

原榜 N809。§§3.2–3.3、§§4.1–4.4 Tables 1–2。分别记录外部求解器反馈、修订数据、是否在持出任务上真正通过；自动网页场景只用普通基准，附加交互计算和标注变化都影响分数，外部 checker 内容与真正执行授权不同。

### [A Semantic-based Layer Freezing Approach to Efficient Fine-Tuning of Language Models（以训练样本语义路径代理决定要更新的层）](https://arxiv.org/html/2406.11753v1)

原榜 N818。§§3.1–3.3、§§4.2–4.3。由 latent 语义变化估计候选位置，再在预算内固定要训练的层，与其它冻结选择对照。额外 profiling、不同测量人口和将节省的梯度存储变为 wall-time 的条件分开，v1 对照仅支持所测基座。

### [DataComp-LM: In search of the next generation of training sets for language models（以固定训练配方和统一测试协议比较数据过滤器）](https://arxiv.org/html/2406.11794v1)

原榜 N839。原 §2/§3.1–3.4/§4 及 baseline tables。固定公开爬取输入、训练配方/预算和评测除数据变量，分别查数据清理、全局去重、模型训练规模与留出题风险。baseline 与 Llama3 8B 的训练数据/recipe 不同，外部 headline 对比不能替代 framework 内消融；报告论文首见与之后数据发布阶段。 现章已有过滤、入训人口和独立下游评价原则，并将 DCLM 列为原始来源，榜单和当期预算切点保留报告。

### [RepLiQA: A Question-Answering Dataset for Benchmarking LLMs on Unseen Reference Content（用另行委托文档评测是否读取给定参考）](https://arxiv.org/html/2406.11811v1)

原榜 N848。§§2–3/4.1–4.4。原文档及题目在作者数据制作阶段向公开训练文本隔离，结合有/无上下文、无答案及主题检索评估自洽性。供应商工作流、后续公开可污染、不同模型拒答策略影响结果，不声称所有模型从未见任何同语义资料。

### [How Do Large Language Models Acquire Factual Knowledge During Pretraining?（记录人为注入事实后连续训练中的获取与遗忘）](https://arxiv.org/html/2406.11813v1)

原榜 N850。§3、§4 Figs. 2–3。从真实预训练阶段注入受控事实并按字面、同义与合成推理三种探针记录响应 logprob；模型规模、时点、重复次数区分。逻辑深度、语科形式与投入的暴露不同，外推自然数据分布前要复核。 保给定训练注入的归因边界，现有数据和可见事实诊断不从一次小人口改写。

### [Iterative Length-Regularized Direct Preference Optimization: A Case Study on Improving 7B Language Models to GPT-4 Level（在多轮偏好训练中显式加入长度相关项）](https://arxiv.org/html/2406.11817v1)

原榜 N853。§§2.1–2.3、§§3.3–3.4。每轮生成与重做 preference 反馈，调整目标对长/短的奖励趋势；榜单的 length-controlled 胜率与真实输出长度各记，训练模型、样本和 judge 受限，不能由一个综合分推出能力等价。

### [WPO: Enhancing RLHF with Weighted Preference Optimization（按当前策略对已有离线 preference 对重权衡）](https://arxiv.org/html/2406.11827v1)

原榜 N860。§§3.2–3.3/4.2–4.3 Tables 1–2。在固定的成对回答上估生成倾向的长度归一权重，并比较不同归一/clip 和实际 on-policy 采样；权重不是新 rollout，权重估计和可见支持无从补离线空白。旧 SFT/偏好数据的条件与评委口径决定结果。 离线再加权与新 rollout 生命周期应区分，固定参数和案例结果只对这份对照负责。

### [Language Modeling with Editable External Knowledge（在外部显式知识中区分追加、冲突更新与检索）](https://arxiv.org/html/2406.11830v1)

原榜 N863。§4、§§5.1–5.3/6。给定普通时序新闻/合成对话，用事实文本写入并在匹配时改正旧条目，再与同类 RAG 读取作对照；有外部时序标记和 source linking，冲突判据会出错，也不是模型权重编辑或可靠长期个人记忆。

### [Exploring the Role of Large Language Models in Prompt Encoding for Diffusion Models（检查 decoder-only LLM 提取条件的位置偏差与图像适配）](https://arxiv.org/html/2406.11831v1)

原榜 N864。§§2.1–2.2/3、§§4.2–4.3。先在普通文本内容上找条件保留不足，再借额外 token/bridge 取全提示状态交扩散；匹配模型大小、训练设置与基准的人评指标后才推其中的部分影响，产品样图或大模型整体成绩不能归功于某个组件。 变化与具体编码桥接/训练有因果混杂，原受控片段留报告。

### [Autoregressive Image Generation without Vector Quantization（将自回归图像 token 改成连续条件去噪目标）](https://arxiv.org/html/2406.11838v1)

原榜 N870。§§3.1–3.4、§4 和 §5.1 Table 1。让外层在已见 token 条件下输出状态，再用小去噪 MLP 建模下一个连续 latent；并行 masked 生成另改顺序和每轮提交数量。比较 KL latent 与 VQ 的控制因素及采样费用，向量不离散并不取消上层生成依赖；ImageNet 特定质量/速度不外推。 条件生成与连续表示支持已有 Ch24，当前采用同 tokenizer 对照与任务范围作报告证据。

### [mDPO: Conditional Preference Optimization for Multimodal Large Language Models（用同回答换图的条件偏好和各自的增益锚点补 DPO）](https://arxiv.org/html/2406.11839v1)

原榜 N871。§§2.2/3.1–3.2、§§4.2–4.5 Table 4。保文本问法/优选回答不变，另比较原图与受控较差视觉条件；anchor 项是目标里的软项，用参考模型校正优选回答本身过低的相对 reward。消融的图像、问法和评测场景同时限定结论，只有训练对构造的增量，不把降低 hallucination 当部署事实验证。 Ch34 已有控制模态、候选对身份与边界，保该双项 loss 的具体数据/评价条件在报告。

### [DiTTo-TTS: Efficient and Scalable Zero-Shot Text-to-Speech with Diffusion Transformer（扩散 Transformer 的语音条件与可复用推断结构）](https://arxiv.org/html/2406.11427v1)

原榜 C934。§§2–4 的普通语音生成架构、时长与质量对照。直接按作者不同采样预算和模块 ablation 解读 duration/conditioning 与推断步数，保固定数据、音色条件及离线场景范围。只以合法普通语音渲染及质量部署分析处理，不作伪造身份、绕检测、生产输出安全推断。 只采固定语音模型的时长及生成质量证据，不建立通用部署配方。

### [Diffusion Generative Modelling for Divide-and-Conquer MCMC（用条件 score 合并分割数据的近似后验）](https://arxiv.org/html/2406.11664v1)

原榜 C946。§§2–4。拆成可分别拟合的子后验，再把局部扩散 score 组合到全局采样，区分近似一致和已知小分布的对照。先验复用、独立性和 score 误差会累积，通信和多个采样器的花费依任务；不把小维度验证推广到一般大模型训练。

### [Optimization of Armv9 architecture general large language model inference performance based on Llama.cpp（在同一 Yitian 710 对照里拆编译、低位和手写内核的影响）](https://arxiv.org/html/2406.10816v1)

原榜 N307。§§III–IV Tables I–III，GCC 9.4/13.2、fp16/Int8、作者 NEON/scale 改造分别有对照。Table III 原 Transformers 4.38.2 的 decode 2.07 与改造 48.36 token/s 不能归单一 kernel；同 GCC 13.2 的旧 llama.cpp Int8 是 37.88，prefill 则 98.55 对 145.86。PIQA 精度和工作集内存同看，非 upstream 版本发布或其他 Arm 环境保证。

### [The Impact of Quantization on Retrieval-Augmented Generation: An Analysis of Small LLMs（交叉比较量化精度和检索条数）](https://arxiv.org/html/2406.10251v1)

原榜 N15。§§2–4、Fig. 2 与 Table 1。两个 LaMP 个性化任务中保持模型和提示格式，在 FP16、INT4 两种条件下改变检索条数，保留同模型的 `k=0` 与等检索条数两种对照。检索对一些小模型有帮助，条数增加也会放大某些模型 INT4 的质量损失。按各模型、检索器与指标比较，无法把结果推广为任意上下文或量化部署的兼容性。

### [DIEKAE: Difference Injection for Efficient Knowledge Augmentation and Editing of Large Language Models（用逐层编码器拟合有无同一外部知识的激活差）](https://arxiv.org/html/2406.10660v1)

原榜 N228。§§3.1–3.4、5.1–5.4 与 Tables 1–4。冻结语言解码器，用同输入有无外部资料的层激活差训练对应的侧编码器。推理时的知识补充和另训编码器权重的知识修订分别验证。FOLIO、ProofWriter 和 CounterFact 的正确性与作者归一化的软硬件耗时分开，部分常规比较仍弱于基线。保该注入工作点，无跨任务知识持久性或普适加速保证。

### [Data Shapley in One Training Run（沿实际训练轨迹估算数据的边际贡献）](https://arxiv.org/html/2406.11011v1)

原榜 N413。§§3–5、Figs. 1–3 与 Table 2。对每个实际更新点定义相对所选验证目标的局部效用，再沿同一轨迹累计。Taylor 近似与内积实现降低重训需求，但改变验证人口、训练轨迹或优化器就会改变解释。GPT-2 124M 实验说明阶段依赖与数据诊断的用法，二阶计算仍有额外成本，不能等同重新训练任意子集的真实贡献。仅报告该估计目标与原工作点。

### [Dynamic Data Mixing Maximizes Instruction Tuning for Mixture-of-Experts（按各数据集的专家负载差异重设指令混合）](https://arxiv.org/html/2406.11256v1)

原榜 N562。§§3–5、Algorithm 1 与 Tables 1–3。周期性统计最后一层各数据集去掉 padding 后的归一化 gate load，用与其他数据集的平均距离调整下一阶段采样权重。两个 MoE 的均匀、随机、参考损失及更新间隔对照能界定任务表现与更新成本。专家负载是局部代理；原 Fig. 3 把其图示的专家专长变化归于额外平衡损失，不能都归到动态混合。

### [An Empirical Investigation of Matrix Factorization Methods for Pre-trained Transformers（分阶段分解权重以减少微调失败）](https://arxiv.org/html/2406.11307v1)

原榜 N592。§§3–4、Figs. 2–3 与 Tables 3–4。相较同时分解所有层，每阶段只分解部分层并训练 500 步再推进，原 BERT 比较选择从高层向低层。GLUE 在限定初始学习率与分解预算下同时报告失败频率和成功运行均值；跨步训练费用与原 Monarch 实现推理计时另看（Table 7）。结果限给定监督微调设置，未覆盖少样本提示模型，也不授通用分解或时延承诺。

### [Tokenization Falling Short: The Curse of Tokenization（区分 token 内字符、跨 token 结构和排版扰动的评价）](https://arxiv.org/html/2406.11687v1)

原榜 N783。§§3–5、Figs. 2–6。拆开字符排序、token 内/间结构探针及相同任务下字符级与 token 级扰动，保留匹配无扰动输入。长度、提示样例和精确匹配或生成输出的测量方式会改变结论。题目回答只能说明相应模型和分词配置下的可观测表现，不能单独识别内部 embedding 的字符结构。

### [Unveiling Encoder-Free Vision-Language Models（把视觉教师用于训练对齐并移出在线编码路径）](https://arxiv.org/html/2406.11832v1)

原榜 N865。§§3.1–3.2、4.3–4.4，Figs. 2–4 和 Tables 4–6。轻量图像 patch 前端接到共享语言主干，训练时用额外视觉教师做分层 patch 对齐，推理时移除对齐头及外部教师。先固定语言主干对齐，再联合训练，所测低数据分支和去掉首阶段的较大数据分支结果不同。延迟表分开记录视觉前端与 LLM，标准模型与 HD 的训练量、图像尺度、形状和视觉内容都不能折成单纯替换 encoder 的对照。保作者特定训练稳定性与部署分工，未证明无需视觉前端或线上权重已交付。[同期作者仓回放](https://web.archive.org/web/20240618030617id_/https://github.com/baaivision/EVE)

### [Scaling the Codebook Size of VQGAN to 100,000 with a Utilization Rate of 99%（用固定视觉特征及共享投影扩展 VQ 码本）](https://arxiv.org/html/2406.11837v1)

原榜 N869。§§3.1–3.3、4，Tables 1–4、7 和附录 Table 9。冻结由视觉 backbone 提取的候选特征，再用共享投影形成实际量化码本，既能更新访问到的项目也能通过同一投影变换其他项目。码本覆盖按训练轮内用过的条目统计，不能解释为近均匀频率。重建、下游生成及上扩规模的收益饱和分开，存储和最近邻搜索成本随码本扩展；不从单套码本外推所有图像任务。

### [Tabula: Efficiently Computing Nonlinear Activation Functions for Secure Neural Network Inference v2（补离线预处理的通信与带宽测量）](https://arxiv.org/html/2203.02833v2)

原榜 R969。v1 已有安全推断的线性/非线性分工，v2 §§4.2–4.5 Tables 9–10 加入单非线性算子的离线通信以及 LeNet/ResNet/VGG 合计预处理对照。只保被动威胁模型与预计算/线上成本，容量随输入位宽变化不能推为真实服务低延迟。 仅报告本次有限证据及版本条件。

### [Large Language Models Suffer From Their Own Output: An Analysis of the Self-Consuming Training Loop v2（给自消费训练补独立的多样性和初始化条件）](https://arxiv.org/html/2311.16822v2)

原榜 R1104。v1 已有以同一小型语言模型逐代合成/训练、正确率和成对 edit distance。v2 Figs. 6–9 新增 expanding 保留量变化、去重后不同表达的数量及不同初始样本种类；各发散模式可分别看，逻辑表达与一次/多次运行有限，不导出对通用生成模型的退化速度。 仅报告本次有限证据及版本条件。

### [EE-LLM: Large-Scale Training and Inference of Early-Exit Large Language Models with 3D Parallelism v3（为早退模型训练补不同形态的辅助损失轨迹）](https://arxiv.org/html/2312.04916v3)

原榜 R1110。v2 已有 3D 并行与 early-exit 训练气泡部分计算、推理 KV 重算对照。v3 Appendix Fig. 11 追加两种训练配置下分支与末端 loss 收敛，不把 §5.2 改写和迁移图号当新系统。配置内 loss/训练成本分开，不能推任意退出阈值、7B 之外模型性能。 仅报告本次有限证据及版本条件。

### [Learning a Diffusion Model Policy from Rewards via Q-Score Matching v2（补动作条件分布与训练方式对照）](https://arxiv.org/html/2312.11752v2)

原榜 R1122。v1 Fig. 3 六个连续控制，以及 Cartpole 多峰已经存在。v2 §§4–5 Figs. 3/5–9 扩为八任务，加普通动作分布的对手、匹配超参、策略梯度对照与同负载采样步扫描。样本效率与实际工作量分开，理论必要条件也不证明真实控制。 仅报告本次有限证据及版本条件。

### [MADA: Meta-Adaptive Optimizers through hyper-gradient Descent v3（补相同初值下优化过程与 GPT-2 XL 适配对照）](https://arxiv.org/html/2401.08893v3)

原榜 R1150。v2 §5.3 有 125M/355M GPT-2 预训、不同初始化参数及小视觉模型；v3 §5.3 Fig. 4/T4 提供 125M 同 seed loss 轨迹，并以 1.5B GPT-2 XL 的两 epoch 小语料 fine-tuning 并排验 MADA/Adam/HyperAdam。训练 loss 的证据限该数据与短程预算，不作通用融合参数或收敛承诺。 仅报告本次有限证据及版本条件。

### [Set-Encoder: Permutation-Invariant Inter-Passage Attention for Listwise Passage Re-Ranking with Cross-Encoders v3（更换蒸馏教师和主要 listwise 对照并增可读测量说明）](https://arxiv.org/html/2404.06912v3)

原榜 R1322。v2 已有 permutation-invariant 注意力、旧 RankGPT-4 Turbo 蒸馏和 BM25 置换反例。v3 §§3.3–3.5/4.1–4.2 Tables 1–3 采用 RankZephyr 蒸馏，纳入 GPT-4o 对照，附录 Table 4 列 31 任务；主结论以固定候选和该教师版本为限，更换多因素不能分离单一改进。 仅报告本次有限证据及版本条件。

### [Unifying Demonstration Selection and Compression for In-Context Learning v2（补测缩短 ICL 前缀时可直接比较的显存和每次费用）](https://arxiv.org/html/2405.17062v2)

原榜 R1387。v1 §§3–4 已有选择与压缩共用向量、主效果和生成任务；v2 §5/App Table 4/Fig. 8 补 0–64 shots 的 CoLA 显存以及固定 1024 输入/128 生成的延迟、训练费用，1k/512 的对照不同。内存耗尽和不同上下文限额需分别看，不能作普遍吞吐保证。 仅报告本次有限证据及版本条件。

### [Improving GFlowNets for Text-to-Image Diffusion Alignment v2（补奖励接近时的多样性与 forward-looking 消融）](https://arxiv.org/html/2406.00633v2)

原榜 R1407。v1 已有 GFlowNet 途径和 reward 学习曲线。v2 §5 Table 1、App B.2 Figs. 7/9 分别给 reward/diversity 和 aesthetic 小例子中的前向估计关闭对照。把依 reward 阈值选的 checkpoint 与同 step 对照区别，固定普通图像生成指标，不支持所有任务和多样性必然改进。 仅报告本次有限证据及版本条件。

### [PyramidKV: Dynamic KV Cache Compression based on Pyramidal Information Funneling v2（增加模型、上下文与预算的跨配置针检对照）](https://arxiv.org/html/2406.02069v2)

原榜 R1411。v1 已有 PyramidKV 分层预算、LongBench 与 Llama 首组 needle。v2 §4 Figs. 5–6 及附录 Figs. 7–12 扩到 Mistral 32k 和分别 64/96/128 cache 的两组结果。现今用户的 KV 寿命/压缩按已有章节，有限检索分布不能证明长期记忆或生产质量。 仅报告本次有限证据及版本条件。

### [Particle Denoising Diffusion Sampler v2（拆开 learned potential 与 SMC，补多维度成本及反例）](https://arxiv.org/html/2402.06320v2)

原榜 R1539。v1 已有 PDDS 与 Sonar 归一常数/ESS 及迭代势函数。v2 §4.5/Figs. 8–11 拆有无 SMC 的 3-mode 路径，附录 Fig. 17 增维度扫描。模拟可为机制反例，不证实大模型后验、普遍更快采样或全任务分支完全收敛。 仅报告本次有限证据及版本条件。

### [How Much Context Does My Attention-Based ASR System Need? v2（补声学上下文在条件、位置编码和网络形状间的分项测量）](https://arxiv.org/html/2310.15672v2)

原榜 R1075。比较 v1→v2。v1 已测 WER 随上下文变化及一个 rotary 设置。v2 §§4.1–4.3、Figs. 2–5 增加人为加入不同信噪比背景音乐与原干净条件的切片，比较 rotary、正弦和无位置编码，再按层数、宽度和注意力头区分网络。Earnings-22 与 Rev16 分开；WER、输入时长和 GPU/读取成本不能直接互换。 仅报告修订中的有限对照。

### [Diffusion World Model: Future Modeling Beyond Step-by-Step Rollout for Offline Reinforcement Learning v3（增加相同环境的模拟回报和执行时长对照）](https://arxiv.org/html/2402.03570v3)

原榜 R1177。比较 v2→v3。v2 已有 Decision Diffuser 回报基线。v3 §5.2/Table 5.2 配对同模拟环境报告归一回报和单次 episode 推理时间。DWM 的扩散预测先产生供离线策略学习的数据，Decision Diffuser 在运行中做条件采样。平均回报接近而部分单项下降，推理耗时差不等训练费用或现实系统吞吐。 仅报告修订中的有限对照。

### [FIPO: Free-form Instruction-oriented Prompt Optimization with Preference Dataset and Modular Fine-tuning Schema v2（补本地离线提示优化与在线大模型的成本对照）](https://arxiv.org/html/2402.11811v2)

原榜 R1219。比较 v1→v2。v1 已有本地小模型的测点。v2 §3.3/Tables 3–5 增加独立 GPT-4 提示优化对照，按任务类别和难度分别报告质量，将一次性训练和每次优化费用拆开。成本依 Table 4 的调用和摊销假设，小优化器也有失效分组；不能外推到所有价格、预算或提示类型。 仅报告修订中的有限对照。

### [A Comprehensive Study of Multilingual Confidence Estimation on Large Language Models v2（补 PaLM 540B 可见置信度方法的比较）](https://arxiv.org/html/2402.13606v2)

原榜 R1226。比较 v1→v2。v2 §5.2/Table 2 将 PaLM 540B 纳入数值式自报和基于采样的置信度比较，v1 主要表只测 GPT-3.5/GPT-4。同模型接口未提供用于该对照的 likelihood，不能补成齐全的置信度方法矩阵。本次只保新增模型的测量差额，早版跨语分析和本次新增项分开。 仅报告修订中的有限对照。

### [MindStar: Enhancing Math Reasoning in Pre-trained LLMs at Inference Time v2（用相同数学轨迹区分监督微调与过程评分搜索）](https://arxiv.org/html/2405.16265v2)

原榜 R1384。比较 v1→v2。v1 已报告平均 token、访问节点与搜索扩展。v2 Appendix B.2/Fig. 6 对普通数学问题，用同一 PRM800K 分别做监督微调和训练过程评分器供在线搜索。解题准确率与搜索 token/调用预算必须同时读，不能把推理计算视为匹配；B.3/Table 5 的一般问答分数下降另作适用域诊断。 仅报告修订中的有限对照。

### [Attention Meets Post-hoc Interpretability: A Mathematical Perspective v2（补多层多头分类器的注意力与局部解释对照）](https://arxiv.org/html/2402.03485v2)

原榜 R1537。比较 v1→v2。v2 §6/Fig. 6 与 Appendix F 在 IMDb 上给出 6 层、6 头注意力分类器，把第一层跨头平均 attention 与 LIME 逐特征比较并记录重复估计。v1 的单层理论分析保持原假设，实测关系依此分类器和局部解释协议，不能外推到任意头或语言模型。 仅报告修订中的有限对照。

### [VideoLLM-online: Online Video Large Language Model for Streaming Video v1（把早期在线视频框架的实验扩到 Llama-3 与不同视觉 token 密度）](https://arxiv.org/html/2406.11816v1)

原榜 N852。作者项目 04-14 已公开 LIVE 框架示意，CVF 正文比较以 Llama-2-7B-Chat 为载体；本次 N852 v1 §4.1/§4.4 Table 3 追加 8B-v1 与 8B-v1+，后者一起改视觉编码器/图像尺度及每帧 token 数。Ego4D narration 的质量、显存与单 A100 FPS 分读；原实时流和训练方式不重评分，也不把 v1+ 与 7B 的全部增益归于语言基座。 仅报告本次有限证据及版本条件。

### [GLM-4 #204：非流式工具分支匹配请求的工具列表](https://github.com/zai-org/GLM-4/pull/204.patch)

[PR #204](https://github.com/zai-org/GLM-4/pull/204) 原页 `2024-06-18T13:10:08Z` 打开，15:03:43Z 合入。前版将 list 读作 dict，且 non-stream `process_response` 调用没有交 `tools`；此补丁改为遍历工具列表并实传 `request.tools`。`None` 可接受的签名并不保证所有分支对空列表及未声明工具都安全；未启动服务，工具传输也不授真实执行。06-16 日报已核流式分片 ID/时间和 finish，本次只收非流式补洞。仅报告，Ch62 的入口角色和失败退回不因具体示例修复重写。

### [Meta Chameleon 研究发行：面向文本输出的许可工件](https://ai.meta.com/resources/models-and-libraries/chameleon-downloads/)

[15:50:25Z 同期 Newsroom](https://web.archive.org/web/20240618155025id_/https://about.fb.com/news/2024/06/releasing-new-ai-research-models-to-accelerate-innovation-at-scale/) 支持官方宣布发布关键组件，许可原件给 June 18，当期后续 [FAIR 技术页回放](https://web.archive.org/web/20240618172402id_/https://ai.meta.com/blog/meta-fair-research-new-releases/) 将安全调后的混合输入、仅文本输出说清。05 月 [同家族论文](https://arxiv.org/html/2405.09818v1) 是文本/图像 joint token 架构，正式可请求下载与原架构论文分开。没有跨过同意许可或核权重运行，不能凭论文演示认定图像生成模型随此次工件发放。仅报告，Ch23 的混合表示条件保持。

### [FAIR Multi-token Prediction：代码补全预训模型发放公告](https://web.archive.org/web/20240618155025id_/https://about.fb.com/news/2024/06/releasing-new-ai-research-models-to-accelerate-innovation-at-scale/)

公开同期正文已说明面向代码补全的非商业研究许可发布。4 月 [v1](https://arxiv.org/html/2404.19737v1) 已有未来多个预测头的训练与推理证据。本窗只认正式发放公告；后续研究页链接的 [官方模型页](https://huggingface.co/facebook/multi-token-prediction) 可见卡片，受限历史/文件的 HTTP 401 已停止。没有核同一计算预算下 n=1/n=4 权重、数据和版本关系，不从公告补出速度、可用性或基线比较。仅报告。

### [AudioSeal #36：追加本地检测的训练工件](https://github.com/facebookresearch/audioseal/commit/3cff28be3a8f4606c735bde4f17ab89dbe00ff31)

[#36 原始时间](https://github.com/facebookresearch/audioseal/pull/36) 15:24:04Z 开、15:38:21Z 合入。此确切代码树首次可证有训练文档及训练源码；README 把可用写为 06-17，不能替代可复核公开 PR 时钟。旧 [2401.17264](https://arxiv.org/abs/2401.17264) 和早期包已有检测与推断。本次只核合法归属和训练/检测工件角色、部署仍需外部质量与误判校验，不采用规避或操作内容，也未运行模型。仅报告。

### [Llama Cookbook #411：H2O 示例合入 main](https://github.com/meta-llama/llama-cookbook/commit/4e1466c5729de6a3b17a32720cbfb7a09165a2cb.diff)

`a32e9198 → 4e1466c57` 净 diff 多出实验 H2O 目录。最终保留 XSUM/CNN 任务资源、摘要/streaming 入口与缓存策略，去除中间分支 Needle 演示。[06-05 日报](../05/README.md) 已按当日公开过的差分核 `window//2` 的默认高权预算，不能当此日首次机制。README 的 `transformers == 4.39.0`、XSUM 表和 128/64 对照仅作者工作点，128 不对每一模型等于 Full，未运行。仅报告主线交付与兼容范围与被移除路径。

### [DeepSeek-Coder-V2：作者 PDF 澄清 SWE-Bench Lite 的口径](https://github.com/deepseek-ai/DeepSeek-Coder-V2/commit/b12b33c0d9480873729143e474657ab3ca163159.patch)

当期公开 PushEvent `39383822264` (`03:46:30Z`) 固定 PDF `c84bfab8c9 → b12b33c0d9` 的 §4.4/Table 7 同一 12.7% 数值改成 SWE-Bench Lite，补 300 issues、作者 OpenDevin CodeACT v1.3 路径和外部取值的具体分工。原作者同期给 338 名称的语言清单，不等逐语言有准确率。只有普通修复证据与评估可比性判断，不取流程操作；训练工件和早 PDF 同家族已在 BJT 06-17，arXiv `2406.11931v1` 为 BJT 06-19 的后到学术角色。仅报告，不因口径纠正修改一般评估机制。

### [Gemini API：显式缓存由模型绑定并有自身存续期](https://github.com/google-gemini/deprecated-generative-ai-python/releases/tag/v0.7.0)

[官方 06-18 API 更改](https://ai.google.dev/gemini-api/docs/changelog#06-18-24)，[0.7.0 wheel](https://pypi.org/pypi/google-generativeai/0.7.0/json) `06-17T23:15:23.966230Z` 早于同窗 tag `23:17:43Z`。v0.6.0 wheel 无缓存 SDK 模块；0.7.0 `caching.py` 与 `generative_models.py` 均与 exact tag 逐字节相同。`CachedContent.create` 绑定 model、内容和可选系统提示/工具，指定 TTL 或到期时点，`from_cached_content` 读资源名及模型。构造请求路径拒绝另传 system instruction、tools 或 tool config，删除/过期需走独立生命周期。依据为客户端静态路径，不假定服务端 KV 格式、不做推理/计费或隔离承诺。Books 已有前缀身份和运行时 owner，一次 SDK 仍只提供该接口实证。

### [Google DeepMind V2A：为普通视频条件化生成配乐和音效](https://web.archive.org/web/20240617192202id_/https://deepmind.google/discover/blog/generating-audio-for-video/)

当期完整作者正文，而非仅演示。作者团队公告 [@GoogleDeepMind](https://x.com/GoogleDeepMind/status/1802733643992850760) 原嵌入对象时钟 `06-17T16:02:48.556Z`，正文旧 slug 19:22:02Z 同窗回放。迁移后 Google 现页标 06-17T00:00Z 且修改时钟到 2026，只保可回读的同期公开声明和当前日期差异。正文 How it works 的一般音效条件，视频先压缩，去噪音频潜表示后解码波形；文本可选，与 JASCO 面向音乐的符号控制两项。原文未披扩散比 AR 的匹配量化对照，受分布外视觉伪影和未匹配唇形影响；无同期权重、完整模型或运行保证。只取良性配乐和音效，报告保留原型证据。

## 5. 缺口与下一步

以下是本窗终态保留项及定点重开条件。缺失部分不用于正面证据、Books 或无遗漏断言。

- **本窗终态保留项。** OpenAI、Anthropic、Google、FAIR、Kimi、智谱、Seed、文心和 MiniMax 已达切片及缺口见 §2。若取得当期完整技术索引，或有能绑定同一身份和北京时间区间的原始作者正文/公告，再只打开相应来源切片。Seed 的 5 个论文和 29 个博客缺位须对应当年控制范围。现有可读原件与这些未覆盖范围分开使用。
- **MTP 工件与 PRISM / DIG In 的日期界限。** MTP 作者 public 公告已纳，需发放方提供允许读取的固定 model card/版本及 n=1/n=4 血缘才重开工件对比，401 保持停止。PRISM 与 DIG In 旧方法已有当期以前的候选证据，新可下载工件的首个 public 边界只在有早归档或作者公布的版本交付材料时定点重开。它们的缺口不支撑日期、性能或覆盖保证。详见[来源证据](../_sources/daily-20240619/SOURCE_EVIDENCE.md)。
- **用户停止。** 腾讯混元全源及已识别相同发布身份，还有已停的 Google OpenReview 具名身份，均以用户明确恢复的范围或授权直接材料为重开条件。
- **窗外手交。** [DataStates-LLM 的早期 HAL 原件](https://hal.science/hal-04614247v1) 是源日 06-17 的同核心正文，向该日报交接；本窗原榜 N248 保留后到 arXiv 身份。[DeepSeek-Coder-V2 arXiv v1](https://arxiv.org/html/2406.11931v1) 是次日原榜 N68，本窗仅记录独立仓库新 PDF 的评测口径；JASCO 之后的实现/权重单独以工件时钟处理。2024-06-19 北京日的材料交下一日报，未扩大本窗。

## 6. 复核

复核者：/root/week_acceptance（独立于本日报作者）

结论：通过

- 核对北京时间 06-18 半开窗口、14 个固定日源及具名表外来源。两份 Tuesday 原档各 4,599,887 B，872 New、84 Cross、604 Replacement；复算旧榜正确 SHA 与防重复边界。DataCite 首登记 1,611、OAI 845，各自不代替公开原榜。对照 GLM #204 的非流式入参和空值边界、Meta 15:50Z Newsroom 与后窗 FAIR 专文的工件角色、AudioSeal 的防御范围、H2O 早公共分支和主线差异、DeepSeek PDF 公开 Push 及 SWE-Bench Lite 窄修、Gemini wheel 与 tag 缓存配置、DeepMind V2A 原作者时钟。未启外部服务或申请受限模型文件。
- 对照定稿 104 个材料的证据段、公开时钟、原榜身份和 Books 处置，含 52 深入、52 标准，1 整合、2 已有覆盖、101 仅报告。实际逐项核对 77 个 New、2 Cross、16 重要 Replacement、1 同族晚到 New 与 8 官方/工程材料。关键对照包括 Quest Figs. 9–10 的 kernel 与 token latency、N754 的反事实提示仍有标签基率负侧、R969 的离线与在线成本分账，以及 8 个补入新材料和 6 对补入修订的原件。R1075 对应人工背景音乐而非另一说话人，R1177 的模拟 episode 推理时间单列。N248 两份原件和 HAL 精确公开字段将首个已证同正文归 06-17 北京日，已路由指定日报，本窗不重计。
- 对排除按来源、主题与理由抽检。独立核 OpenAI 两个案例、Google India、Meta PRISM／DIG In 及 MTP 工件边界、Meta #553、N244/N428/N469/N486/N619/N667/N832/N836 与 R1155/R1189/R1234/R1245/R1372/R1380/R1405/R1413，另核 CS 外候选五个及清单原件。典型含范围外、早同族、元数据/版面变化、未增加对照与停止范围。已确认的停止不重开；未逐篇重审广榜其余明确无关项、未复现代码。具名外部限制继续保留，验收范围内无尚可执行的工作。
- Quest 的 Ch45 写前机制/章节邻接和实盘写后由 `/root` 独立通过。写前 `7660e22ce4fc…`，写后实盘 `4643e4f6886e…`，仅一段；原已暂存对象 `bc8b61d6cc2aa49b42e8bc162303fe19cd09c763`。保元数据坐标/版本、宽松上界、局部重新归一与稠密回退。其后其它日期可在同章独立段落继续写入。
- V3、104 对主表/证据/旁证、内部路径与锚点、工作树及暂存区 whitespace 检查通过。
