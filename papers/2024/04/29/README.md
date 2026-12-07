# Daily Research — 2024-04-29

**规范：** V3
**窗口：** 2024-04-28 ～ 2024-04-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:43:16+08:00

## 1. 结论

低比特权重不决定矩阵乘用什么精度，也不决定转换有多贵。Candle／mistral.rs 的当日开发证据在固定 GGUF 量化权重下比较了原量化乘法与先反量化、转 F16 再做 GEMM 的 Prefill 分支。换路径在受测设备上可能有利，但中间 cast 仍占一部分 GPU 时间，且不能借次日直接转 F16 的补丁和后续结果加强本日结论。

本窗 1 个工程证据家族通过标准审阅，已有对应 Books 论点，无需改稿。周日没有常规 arXiv 公告，不等于机构或工程项目没有发布；历史档案限制保留在 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与 [RSS](https://openai.com/news/rss.xml)的 04-24～05-02 `pubDate` 转北京；04-24 的旧文更新/案例后是 04-29 Financial Times 内容合作，无 04-28 RSS 条目。 | 已检查 | 限现有 RSS；整点不作首公开时刻。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[对齐主题目录](https://www.anthropic.com/news?subjects=alignment)，按模型机制、Agent 和可靠性定点查；[Circuits Updates](https://www.anthropic.com/research/circuits-updates-april-2024)原页 04-26。 | 已检查 | 现代切片不证明 2024 全历史目录已复原。 |
| SRC-GOOGLE-AI | [DeepMind p8](https://deepmind.google/blog/page/8/)／[p9](https://deepmind.google/blog/page/9/)到四月卡，[Google Research 四月博客](https://research.google/blog/2024/04/)止于 04-23，并定点查[论文索引](https://research.google/pubs/)模型/训练/多模态。 | 已检查 | 未见本窗原始技术发布；博客不代理所有论文。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)与[博客 p8](https://ai.meta.com/blog/?page=8)的 04-18～04-25 技术段，补核具名 AdvPrompter 日期只到 04-29 原榜。 | 已检查 | 不重列 04-18 Llama 3，不把二手列表的 04-28 当作论文公布。 |
| SRC-QWEN | [官方博客 p7](https://qwenlm.github.io/blog/page/7/)夹核 04-25 110B／05-11 [Qwen-Max-0428](https://qwenlm.github.io/blog/qwen-max-0428/)，再查[官方 API 版本史](https://help.aliyun.com/en/model-studio/newly-released-models)。 | 已检查 | 未获可证明 04-28 对外开放的同时代原件，也无单独可采用技术机制；后缀不作发表日期。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API 日志](https://api-docs.deepseek.com/updates/)、[官方 VL](https://github.com/deepseek-ai/DeepSeek-VL)与 [V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)按模型和推理机制定点查。 | 受阻 | 当日官方技术目录未恢复。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)历史可见最早 05-29；[官方组织](https://github.com/MoonshotAI)定点查本窗长上下文、Agent。 | 受阻 | 公开目录不覆盖本窗。 |
| SRC-TENCENT-HUNYUAN | 按本轮授权保持暂停，未访问。 | 受阻 | 不以暂停入口支持覆盖结论。 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)和[组织仓](https://github.com/zai-org)按 GLM、训练和多模态具名查。 | 受阻 | 当日官方历史目录未恢复。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)／[研究博客](https://seed.bytedance.com/en/research) 2024 API 分别实返 47/52、2/31、停止标记明确；实返目录无 04-28。另定点核原 [Hyper-SD 作者发布](https://huggingface.co/ByteDance/Hyper-SD/discussions/21)确有本窗 ComfyUI workflow 工件。 | 受阻 | 缺 5 条论文、29 条博客。Workflow 是已公开 LoRA／TCD 的新接入样例；非新训练/采样机制。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与 [ERNIE 项目](https://github.com/PaddlePaddle/ERNIE)按文心架构、多模态和部署定点查。 | 受阻 | 当日官方历史目录未恢复。 |
| SRC-XIAOMI-MIMO | [首代仓](https://github.com/XiaomiMiMo/MiMo)与 [2025 作者报告](https://arxiv.org/abs/2505.07608v1)核历史边界。 | 不适用 | 本窗早于 MiMo 来源。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)补查技术发布；[abab6.5](https://www.minimax.io/news/abab65-series)原件为 04-17。 | 受阻 | 未恢复 04-28 历史技术目录。 |
| SRC-ARXIV | [官方排程](https://info.arxiv.org/help/availability.html#announcement-schedule)与 [Fri 04-26 榜](https://web.archive.org/web/20240426024426id_/https://arxiv.org/list/cs/new)／[Mon 04-29 榜](https://web.archive.org/web/20240429020235id_/https://arxiv.org/list/cs/new)核周日无常规批；邻日只查边界和两个具名身份。 | 已检查 | 不是通用零发布证据、不扩扫两侧或使用 Catchup。 |
| SRC-TENSORRT-LLM | 定点查 [Llama 2 #1510](https://github.com/NVIDIA/TensorRT-LLM/issues/1510) 及 [Llama 3 技术教程官方日期](https://developer.nvidia.com/blog/wp-json/wp/v2/posts/81223)。 | 已检查 | 本窗是用户未归因症状；教程官方 UTC 字段落北京 04-29，内容亦未确立新机制或性能。 |
| SRC-LLAMA-CPP | 定点核 [#6955](https://github.com/ggml-org/llama.cpp/issues/6955) 原帖和本窗回复；回到 Candle 报告引用的对照边界。 | 已检查 | 不同请求/采样与不同入口的输出不一致，非已确认缺陷或本窗修复。 |
| 表外：[Candle / mistral.rs](https://github.com/huggingface/candle/issues/2136) | 具名检查当时 [mistral.rs #238](https://github.com/EricLBuehler/mistral.rs/pull/238) 从开帖、初始 patch 到同日开发对照和次日链接。 | 已检查 | 只采用当日限定的比较；Candle 直接反量化至 F16 的 PR 和加强观测均落北京时间 04-29。 |
| 表外：[Ollama](https://github.com/ollama/ollama/releases/tag/v0.1.33) | 按 Llama 3 runtime 定点核 v0.1.33 正式发布与精确源码。 | 已检查 | 发布字段 04-28T17:51:17Z，落北京时间 04-29，非本日。 |
| 表外：[Chinese-LLaMA-Alpaca-3](https://github.com/ymcui/Chinese-LLaMA-Alpaca-3/releases/tag/v1.0) | 只核 04-28 的[模型分仓工件](https://huggingface.co/hfl/llama-3-chinese-8b/tree/45418dec4493e8a6826bf68e3b5996320135f57a)与作者正式发布。 | 已检查 | 提交不是公开事件；作者标注 04-30 发布。 |

未扫描每周来源，未使用 Catchup，未恢复暂停的 OpenReview。实际定点筛选与原字段见[发现记录](../_sources/daily-20240429/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Candle／mistral.rs 的 Prefill 反量化与计算类型对照](https://github.com/huggingface/candle/issues/2136#issuecomment-2081524426) | 2024-04-28 | 同一 GGUF 权重下对照原量化矩阵乘与拆出的 F16 GEMM，显示硬件路径和附加 dtype 转换都要纳入 Prefill 选型；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 从表示压缩到可执行路径](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) |

## 4. 证据与知识整合

### [Candle／mistral.rs 的 Prefill 反量化与计算类型对照](https://github.com/huggingface/candle/issues/2136#issuecomment-2081524426)

在 [mistral.rs #238](https://github.com/EricLBuehler/mistral.rs/pull/238) 当日开帖的[首个可读 patch `58fe2bc`](https://github.com/EricLBuehler/mistral.rs/commit/58fe2bcfb57a15643f047a83e28fe4327ba62cb8.patch)，`quantized_llama.rs::lt_mul` 在 `is_prompt` 分支把权重反量化并转 F16，输入也转 F16，做 matmul 后输出转回 F32；非 prompt 保留原 `QMatMul::forward`。因此从该版本可确认的是**运行期的两条计算路径**，不是权重量化格式改变或 F16 accumulator。首帖使用 Mistral-7B-Instruct-v0.1 Q4_K_M GGUF，CUDA，列出 512 prompt、128 生成及多个并发档；配对的[补充报告](https://github.com/huggingface/candle/issues/2136#issuecomment-2081524426)描述 RTX 2070 的 512-token Prefill，拆开 F16 GEMM 后报告较快，但 F32→F16 转换仍占可见时间。

这是局部开发对照，不比较等质量端到端服务；对应的驱动/完整构建、两臂误差、部署 SLO 和重复置信区间未披露完整，亦不能从 kernel 名称猜测把差额全归给某代 Tensor Core。 [Candle #2137](https://github.com/huggingface/candle/pull/2137) 的直接反量化路径和 [直接 F16 的补报](https://github.com/EricLBuehler/mistral.rs/pull/238#issuecomment-2081624082)都晚于北京时间 04-28，本窗不采用其收益。Ch49 明确分别核对量化格式、实际 GEMM 路径、转换／launch 与中间搬运；本项为这一论点的历史实例，不改书。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- [Seed 论文末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)与[博客末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true)缺行身份不明；恢复官方缺页或带本窗日期的精确原件，才重开当天对应条目。
- [DeepSeek](https://api-docs.deepseek.com/updates/)、[Moonshot](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/)和 [MiniMax](https://www.minimax.io/blog)须有覆盖 04-28 的独立日期目录快照或带日期的官方技术原件，才重开该源当日覆盖；混元和暂停的 OpenReview 路径仅按新授权恢复。

窗外线索，不阻塞本窗：04-29 的 Ollama v0.1.33、Candle #2137 和两个在 [04-29 原榜](https://web.archive.org/web/20240429020235id_/https://arxiv.org/list/cs/new)确认的具名论文条目交其真实窗口；NVIDIA 教程日期字段落北京 04-29，同源存在较早讨论，不以当前页面日期证明全球首发。PLLaVA 机构目录 04-29 与作者原仓标注的 04-24 工件事件分别处理，不移动既有候选。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。

结论：通过

核实 1 项工程材料当日首发讨论与补充对照、首个公开 patch 的分支和转换，及 Ch49 的现有执行成本论点；验证结果只支持 5 分标准审阅，不采用次日直接转换补丁的结果。抽查边界样本：前后 arXiv 原始板与官方排程夹定周末、Hyper-SD 的同权重 workflow、不同参数的 llama.cpp 症状、HFL 作者发布与提交日期、NVIDIA 教程和 Ollama release 的日界。更正 Ollama 邻日线索中未生效的局部 context 赋值，不影响本窗计数。历史档案限制明确，V3 结构、链接和空白检查通过。
