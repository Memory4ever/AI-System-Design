# Daily Research — 2025-05-26

**规范：** V3
**窗口：** 2025-05-25 ～ 2025-05-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T14:19:48+08:00

## 1. 结论

本窗确认七个候选家族：六组代码变更和一项模型权重产物。没有本窗 arXiv 例行公告，但这不是无进展：llama.cpp 将已生成的文本前缀解析成消息后再交付结构化 delta，后续修复也说明客户端不能把收到 delta 当成调用已完整；同项目集中管理 KV cell 的占用、位置和序列归属，代价之一是该实现限定最多 64 条并行序列。

BAGEL 的 DF11 产物给出一个显存下降、生成变慢的具体对照，不支持普遍加速或输出逐位相等。七个家族已按各自证据边界处理并通过独立复核；四项的长期判断已有覆盖，其余仅报告，本日不改 Books。停查来源不进入覆盖或知识结论。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与官方发布域 05-23～27 模型、训练、推理和 Agent 定向检索；[Codex 公告](https://openai.com/index/introducing-codex/)为 05-16 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及官方域同期模型、Agent 与评估补检；[Claude 4](https://www.anthropic.com/news/claude-4)为 05-22 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)与 [Google Research 出版目录](https://research.google/pubs/)定向检索；[Gemini I/O 公告](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-updates-io-2025/)为 05-20，未查用户停查原件 | 已检查 | 指定原件的限制单列于 SRC-OPENREVIEW |
| SRC-META-AI | [Research](https://ai.meta.com/research/)与同期官方研究/新闻域 Llama、架构和训练切片；[Llama 4 原公告](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)为 04-05 | 已检查 | 无 |
| SRC-QWEN | [博客日期目录](https://qwenlm.github.io/blog/)与 [Qwen3](https://qwenlm.github.io/blog/qwen3/)至 [Qwen3 Embedding](https://qwenlm.github.io/blog/qwen3-embedding/)；Qwen3/Qwen-Agent 窗内公开合并补检 | 已检查 | 无 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)和 API 公告，V3-0324 至 [R1-0528](https://api-docs.deepseek.com/news/news250528/)；DeepSeek-V3 与具名系统仓库窗口补检 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)及 [Kimi-Audio 新闻](https://github.com/MoonshotAI/Kimi-Audio#-news)；04-25 推理与评估至 05-29 微调示例，加窗内合并和同域补检 | 已检查 | 平台 changelog 旧路径未返回历史正文；检查范围以可见博客、检索和作者仓库为限 |
| SRC-TENCENT-HUNYUAN | 用户要求停止整源；未打开、搜索或用替代入口取材 | 受阻 | 无新授权不重开，不声明覆盖 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首屏止于 2025-12；以 [发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4 作者仓库](https://github.com/zai-org/GLM-4)及目标日期官域检索补查 GLM 主线 | 已检查 | 不把研究目录首屏当作 2025-05 档案 |
| SRC-BYTEDANCE-SEED | [Foundation 日期表](https://seed.bytedance.com/en/blog_list/foundation)、[论文目录](https://seed.bytedance.com/en/public_papers)与 [BAGEL 官方 News](https://github.com/ByteDance-Seed/Bagel#-news)；05-25 的两条压缩权重分别核版本历史 | 已检查 | DF11 收为产物事件；INT8 上传早于本窗 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 4.5 开源原件](https://ernie.baidu.com/blog/zh/posts/ernie4.5/)及仓库窗内合并；开源公告为 06-30 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [研究目录](https://mimo.xiaomi.com/)、[MiMo-7B 官方仓库](https://github.com/XiaomiMiMo/MiMo)的新闻与当窗合并；05-30 RL 更新窗外 | 已检查 | 无 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)、[Agent Tech Blog](https://code.minimax.io/docs/techblog)及 [MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)；范围内未见具名原件，[MiniMax Agent](https://www.minimax.io/news/minimax-agent)为 06-19 | 已检查 | 无 |
| SRC-ARXIV | [公告规则与日期边界](../_sources/daily-20250526/SOURCES.md#arxiv-公告与登记)：本窗无例行公告、0 条 v1 DOI 登记；核相邻批次、具体补检线索和后一版本信号 | 已检查 | 旧日列表 HTTP 400；不把失败或登记缺失当成全球首公开证明 |
| SRC-LLAMA-CPP | GitHub 一页窗内合并 12 条；定点读关键改动，五组入选，其中流式与同日模板纠错是一家族 | 已检查 | 不把合并记成版本发布 |
| SRC-JAX | 公开合并事件 [#28999](https://github.com/jax-ml/jax/pull/28999)触发，核精确 DCE 差异 | 已检查 | 无 |
| SRC-TENSORRT-LLM | 窗内合并 4 条：核 Llama 4 文档引用、流水线扫描及 LoRA 绑定；未发现新增模型执行或数值证据 | 已检查 | 无 |
| SRC-MLSYS | [2025 会期](https://mlsys.org/Conferences/2025/Dates)与[卷期入口](https://proceedings.mlsys.org/)有界检查，未见 05-25 正式批次信号 | 未触发 | 无 |
| SRC-OPENREVIEW | 用户指定停查的 Google 单一原件不访问、不补查，不扩扫 OpenReview | 受阻 | 无新授权不重开，不用于候选、Books 或覆盖 |
| 表外：[simonw/llm](https://github.com/simonw/llm/releases/tag/0.26a1) | 查 0.26a1 的 GitHub release 实际日期和 PyPI 上传 | 已检查 | 二者均落北京 05-26；changelog 中 05-25 并非该产物的公开日期 |

主题、查询、停止点与明确排除项见[来源记录](../_sources/daily-20250526/SOURCES.md)。未扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：流式工具调用及模板回归](https://github.com/ggml-org/llama.cpp/pull/12379) | 2025-05-25 | 增量解析的输出语义必须跨模型模板、服务端 parser 与客户端 delta 对齐，并处理部分消息；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 批次准入](../../../../books/part-07-agent/78-tool-calling.md#执行前修订与批次准入) |
| [llama.cpp：统一 KV cell 编辑](https://github.com/ggml-org/llama.cpp/pull/13706) | 2025-05-25 | 将占用和位移维护绑定到 cell 操作，固定宽度序列集合换布局与更新简化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47 引用与回收](../../../../books/part-05-inference-system/47-pagedattention.md#prefix-sharing-与-copy-on-write) |
| [llama.cpp：Qwen3 MoE 的 tied embeddings](https://github.com/ggml-org/llama.cpp/pull/13768) | 2025-05-25 | loader 将独立输出矩阵及复用词嵌入视为同架构的两种权重布局；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-EMBEDDING` [Ch12 输入与输出权重](../../../../books/part-02-model/12-embedding.md#输入与输出权重是否共享) |
| [llama.cpp：Qwen2-Audio 与 SeaLLM-Audio 转换](https://github.com/ggml-org/llama.cpp/pull/13760) | 2025-05-25 | 音频投影和占位边界跨转换、运行时与 decoder 一致后，新后端才能接受该输入；但 encoder 对齐不担保整条生成质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：此模型与 `mtmd` 版本的实现和定性反例不改长期机制 |
| [llama.cpp：SYCL 二元广播回退](https://github.com/ggml-org/llama.cpp/pull/13752) | 2025-05-25 | 一次统一二元广播路径的重构因 FP16 DIV 失败而撤回，正确性先于布局简化；2 + 1 + 2 = 5 | 深入完成 | 仅报告：未定位失败根因，不采用特定 SYCL 优化禁则 |
| [JAX：shard_map 消除死代码时的 mesh 上下文](https://github.com/jax-ml/jax/pull/28999) | 2025-05-25 | 进入子 Jaxpr 的变换除了作用域还需恢复其抽象 manual mesh；2 + 2 + 2 = 6 | 深入完成 | 仅报告：绑定具体变换路径，不把单一修正外推所有编译 pass |
| [DFloat11：BAGEL-7B-MoT 压缩产物](https://huggingface.co/DFloat11/BAGEL-7B-MoT-DF11/blob/4dc3e3e18612ba690126a73adcdd2137b95e0ac6/README.md) | 2025-05-25 | 同一个多模态生成采用可逆压缩后给出容量下降、时延反退的局部对照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 可逆权重压缩](../../../../books/part-05-inference-system/49-tensorrt-llm.md#可逆权重压缩与低精度近似要分别验收) |

## 4. 证据与知识整合

### [llama.cpp：流式工具调用及模板回归](https://github.com/ggml-org/llama.cpp/pull/12379)

合并 [`f5cd27b`](https://github.com/ggml-org/llama.cpp/commit/f5cd27b71da3ac375a04a41643d14fc779a8057b) 中，`common/chat-parser.cpp` 支持部分前缀，`common/chat.cpp` 计算前后结构化消息的差异，服务端按消息内容、工具调用索引及参数增量交付，而不是把 raw token chunk 直接当成调用。模板预填 reasoning 标记与截断会影响解析；作者列出混合内容/调用的崩溃修复 [#13786](https://github.com/ggml-org/llama.cpp/pull/13786) 和 delta 字段修正 [#13800](https://github.com/ggml-org/llama.cpp/pull/13800)，不能把本窗合并的格式宣称全面兼容。同窗 [#13770](https://github.com/ggml-org/llama.cpp/commit/4032ca406632212b075e3c61c2a4476128321410) 将 `add_generation_prompt` 恢复到模板输入，缺省 `true`；回归文件为 `tools/server/tests/unit/test_template.py`，比较 Llama 3.3 模板开关下 assistant 边界。只确认测试代码与静态行为，未复现端到端客户端、运行开销或调用语义。Ch78 已区分 partial/finish/真实执行；这里的 producer 例子没有改变该判断。

### [llama.cpp：统一 KV cell 编辑](https://github.com/ggml-org/llama.cpp/pull/13706)

合并 [`de2ef53`](https://github.com/ggml-org/llama.cpp/commit/de2ef53a4b2c0d703749a309d19fe68fd8f1b9ac) 的 `src/llama-kv-cells.h` 将 `pos`、`shift` 和 sequence bitset 分开存储，由编辑操作维护 `used` 与 `has_shift`。普通移除序列只有在最后一个归属清除时才释放该 cell；占用标记由 `pos != -1` 表达，包含短暂尚未设置归属的状态。位置累积位移与浮点 KV 内容更新不是同一动作。`src/llama-context.cpp` 明确拒绝超过该精确版本上限 64 的 `n_seq_max`。这是统一 cell 实现，不是分页机制、被限的不是任意后端的全局并发。维护者未在普通构建看到可测收益，仅在 Debug 观察到改善；这里不采用加速数字。Ch47 已说明引用未归零不可回收；bitset 是此有界实例，不另增一份 allocator 原理。

### [llama.cpp：Qwen3 MoE 的 tied embeddings](https://github.com/ggml-org/llama.cpp/pull/13768)

合并 [`d785f9c`](https://github.com/ggml-org/llama.cpp/commit/d785f9c1fd1a1929c6d0e2a0b12cae5db867908b) 在 `src/llama-model.cpp` 的 Qwen3 MoE 分支将 `output.weight` 标为可选；存在时仍用它，不存在时以输入 embedding 权重构造同形状输出投影（`TENSOR_DUPLICATED`）。报告者原来的自训 tied 变体加载报缺矩阵；没有质量、显存或性能对照，不能由语义权重共享推出同一物理 buffer 或其他 tensor 缺失都可忽略。Ch12 已要求以配置与实际布局判断 `W_out = E^T`，无需扩充。

### [llama.cpp：Qwen2-Audio 与 SeaLLM-Audio 转换](https://github.com/ggml-org/llama.cpp/pull/13760)

合并 [`40aaa8a`](https://github.com/ggml-org/llama.cpp/commit/40aaa8a403df5dcfb515eb2fd7a817fd99779526) 的 `convert_hf_to_gguf.py` 把 audio tower 从文本导出路径分离，音频产物保留 projector 类型和 stack factor；`tools/mtmd/clip.cpp` 用 Whisper 风格 encoder、下采样/投影，`tools/mtmd/mtmd.cpp` 把投影 embedding 插在音频起止标记之间。作者报告与 Transformers 检查了 encoder 的局部结果，但在 Qwen2-Audio 与 SeaLLM-Audio 的 F16 试用仍见语言混杂或不可靠描述；官方 demo 对单样本也有异常。没有同配置的数据集量化、完整模型数值逐层对齐或生产质量对照，所以只能说后端补齐了输入音频的转换链，不能把现象确定归因到 decoder，也不能外推音频生成。

### [llama.cpp：SYCL 二元广播回退](https://github.com/ggml-org/llama.cpp/pull/13752)

合并 [`515fdbf`](https://github.com/ggml-org/llama.cpp/commit/515fdbf7ed839dfe6a24aeb6225936609a7f6d6d) 反转 `ggml/src/ggml-sycl/binbcast.cpp` 的 [#13383](https://github.com/ggml-org/llama.cpp/pull/13383) 简化，恢复旧的索引及 kernel 分流。记录的触发是 FP16 除法失败，维护者明确为暂时回退，并未确认哪一项布局、索引或精度路径致错。证明的是这个版本不能只凭重构简化接收该路径，不证明通用广播不可融合或恢复后所有硬件正确。

### [JAX：shard_map 消除死代码时的 mesh 上下文](https://github.com/jax-ml/jax/pull/28999)

合并 [`f6b8cb6`](https://github.com/jax-ml/jax/commit/f6b8cb61cb4eddb663d2ae6de246fa25419d11ca) 的 `jax/_src/shard_map.py::_shard_map_dce` 保留 axis env 和 VMA 检查，并将该方程的 mesh、manual axes 与 mesh 已有 manual axes 用 `use_abstract_mesh` 恢复后再调用子 Jaxpr 的 `dce_jaxpr`。原来维护其中一层上下文不等价于恢复另一层；补丁没有改变已用输入、输出和 effect 的 DCE 条件。无单独测试补丁、测得性能或物理分片结果，因此不从静态差异外推编译或训练收益。

### [DFloat11：BAGEL-7B-MoT 压缩产物](https://huggingface.co/DFloat11/BAGEL-7B-MoT-DF11/blob/4dc3e3e18612ba690126a73adcdd2137b95e0ac6/README.md)

核版本 `4dc3e3e` 的性能对照、机制及此前当窗权重提交 `97e2fbf`。[原 DFloat11 方法](https://arxiv.org/abs/2504.11651)已早于本窗；这里是把 BF16 权重指数做 Huffman 编码并在 GPU 消费前解码的 BAGEL 部署产物，不是首次发明压缩或把值量化到新网格。作者在 1024×1024 图像生成报告模型大小 29.21→19.89 GB、峰值 GPU 内存 30.07→21.76 GB，A100 生成用时 54→58 秒。prompt/长度、采样步数、batch、并发、重复次数、逐位输出比较协议及 SLO 均未披露；卡片的逐位相同表述不当作独立证据，权重可逆也不自动证明整条生成链等值。Ch49 已把可逆存储、运行解压峰值和端到端成本分开验收，本窗仅增加具体反退对照。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、覆盖完整性或 Books。

- 腾讯混元整源与用户指定的 Google OpenReview 原件隔离；不访问或检索替代渠道。仅用户明确解除停查后重开受影响来源。
- Kimi 平台 changelog 旧路径未能恢复到历史正文；当前独立检查限可见博客、目标域补检和作者仓库。不用这条空结果推出无发布；可获得带日期的旧档时只重开该入口。

窗外：UniR 的 v1 公告为 05-27；TRAVER 的 v3 于 05-25 提交，不能据此计作本窗公开修订；simonw/llm 0.26a1 的 release 与 PyPI 上传均属北京 05-26。BAGEL INT8 05-25 的感谢条目不替换先前权重上传日期，不接管其归属日。

## 6. 复核

复核者：root（非本日作者）

结论：通过

复算本窗常规公告边界，按 GitHub 官方查询和 HF 精确版本历史核对全部七个家族的公开日期（六组代码、含合并同家族回归修复，及一项权重产物）。定点回读关键差异、作者限制及四个已有 Books 对应论点；抽检 TensorRT-LLM 发布检查和 LoRA 绑定的语义，不把局部行为当成全局发布 gate。纠偏：KV cell 重构与音频转换是 6 分标准审阅，未发现需要扩大深度的反证或发布约束；其余四项深入仅因明确回归、兼容纠错或编译语义修正。无 Books 写入。未重复整个仓库或机构年度目录，未执行构建、生成或性能复现；机械校验另核结构。
