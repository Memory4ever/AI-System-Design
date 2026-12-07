# Daily Research — 2024-02-25

**规范：** V3
**窗口：** 2024-02-24 ～ 2024-02-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T14:47:00+08:00

## 1. 结论

本窗 arXiv 的早晚存档都是 02-23 的旧榜。实际进入 llama.cpp 主线的变化有三项达到准入门槛：IQ3_S 权重表示和消费路径、服务启动及 slot 统计语义、Gemma 导出元数据更正。另有 K/V 缓存参数接到 server，未发明量化机制，不单列候选。三个家族的证据与 Books 判断已独立复核，均仅报告，未改 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [02-24 Research 回放](https://web.archive.org/web/20240224095556id_/https://openai.com/research)首项 02-15；[News RSS](https://openai.com/news/rss.xml) 1,441 有效日期按窗口取 0 | 已检查 | 限当日可见研究索引与 RSS；社区拒答帖不是官方发布 |
| SRC-ANTHROPIC | [02-14 News](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news)及 [03-02 Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)实读，最晚可见研究正文仍为 01-14 | 已检查 | 限可见两目录，不外推其他渠道 |
| SRC-GOOGLE-AI | [二月博客](https://research.google/blog/2024/02/) 7 条，最晚 02-22；[DeepMind 第 6 页](https://deepmind.google/research/publications/page/6/) 02-24 目录所列 Transformer 正文实际 02-14 已在原榜；[02-27 普通论文库回放](https://web.archive.org/web/20240227074426id_/https://research.google/pubs/)首屏 15 个论文条目，无可定日字段 | 受阻 | 未恢复 Google 非博客论文库的同期独立日切片；不由目录重登推首发 |
| SRC-META-AI | [02-23 研究回放](https://web.archive.org/web/20240223003648id_/https://ai.meta.com/research/)是旧作精选；同期旧域论文总表近邻仅 2023-06，V-JEPA 官稿 02-15 | 受阻 | 缺有日期的同期出版物目录或具名原件 |
| SRC-QWEN | [02-20](https://web.archive.org/web/20240220050852id_/https://qwenlm.github.io/blog/)与 [03-06](https://web.archive.org/web/20240306134117id_/https://qwenlm.github.io/blog/)官方 Blog 首项都是 02-04 Qwen1.5 | 已检查 | 限可见官方历史 Blog |
| SRC-DEEPSEEK | [02-22 主站](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)为产品索引；[API 更新](https://api-docs.deepseek.com/updates/)与具名 DeepSeekMath 原文不支持本窗新项 | 受阻 | 缺同期正式研究目录或具名当日正文 |
| SRC-MOONSHOT | [02-24 产品站](https://web.archive.org/web/20240224122826id_/https://kimi.moonshot.cn/)可读但无论文或变更目录；现平台 Blog 无本期可查条 | 受阻 | 缺同期公告、技术 Blog 或有日期的作者稿 |
| SRC-TENCENT-HUNYUAN | 用户授权暂停，未查询 | 受阻 | 非外部归档缺口；仅用户明确恢复后重开 |
| SRC-ZAI | 窗内[主站近档](https://web.archive.org/web/20240223164144id_/https://www.zhipuai.cn/)仅应用容器；现研究页与日期域检无当日可确认项 | 受阻 | 缺同期研究日期目录或具名版本 |
| SRC-BYTEDANCE-SEED | [2024 locale 目录补查](../_sources/daily-20240225/DISCOVERY.md#seed-locale-补查)：US 论文实际可读 47/52，按日期复算 0；两 locale 的博客可见项均窗外 | 受阻 | 未返回的论文和博客实体仍缺，目录日期不代论文首公开 |
| SRC-BAIDU-ERNIE | [官方模型更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 2024 年 2 月小节，邻接 02-05/27；网页中的另一条 02-24 属 2025 | 受阻 | 产品更新表可核；另缺早期技术博客/论文归档 |
| SRC-XIAOMI-MIMO | [公司披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首个 MiMo 家族的开源模型 2025-04 | 不适用 | 只限项目特定来源 |
| SRC-MINIMAX | [中文末页 p9](https://www.minimaxi.com/api/news?page=9&locale=zh) `hasMore=false`，5 条最早 2024-10-23 | 受阻 | 现目录、后期回放不能支持该期；需同期原件 |
| SRC-ARXIV | [早档](https://web.archive.org/web/20240224033026id_/https://arxiv.org/list/cs/new)与[右缘](https://web.archive.org/web/20240224154538id_/https://arxiv.org/list/cs/new)仍是 02-23 榜、单页 378/40/244；DataCite 辅助登记 0 | 已检查 | 限常规 CS 榜实读与可见登记，不把旧榜或异宿主首发算作空覆盖 |
| SRC-LLAMA-CPP | [合入切片](../_sources/daily-20240225/DISCOVERY.md#按需触发llamacpp-首批)检查 3 日期分组 18 条，按本窗保留四个主线对象，逐一核合入及补丁 | 已检查 | 不扫描普通分支操作；未在本地构建或测 SLO |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #5676：IQ3_S](https://github.com/ggml-org/llama.cpp/commit/4c4cb30736582cacb1a164a9d4bc8e17b1014be7.patch) | 2024-02-24 | 量化块、张量配方与后端消费必须相互匹配；局部质量对照。2 + 2 + 2 = 6 | 深入完成 | 仅报告：有历史版本的权重/格式证据，不改变执行计划的通用验收 |
| [llama.cpp #5566：启动与 slot 统计](https://github.com/ggml-org/llama.cpp/commit/525213d2f5da1eaf4b922b6b792cb52b2c613368.patch) | 2024-02-24 | 改变 HTTP 处理开始时点，统计按报告状态汇总而非按分配器可接单计算。2 + 2 + 1 = 5 | 深入完成 | 仅报告：局部纠错与接口版本边界，不改已有就绪和实际容量契约 |
| [llama.cpp #5690：Gemma GGUF](https://github.com/ggml-org/llama.cpp/commit/54fbcd2ce6c48c9e22eca6fbf9e53fb68c3e72ea.patch) | 2024-02-24 | 既有 Gemma 转换器补齐文件级类型元数据；重要修订，不重复评分 | 深入完成 | 仅报告：一行明确的架构导出兼容性修复，不能替代目标消费者验收 |

## 4. 证据与知识整合

### [llama.cpp #5676：IQ3_S](https://github.com/ggml-org/llama.cpp/commit/4c4cb30736582cacb1a164a9d4bc8e17b1014be7.patch)

固定合入版中，`ggml-quants.h` 的 `block_iq3_s` 在 `QK_K=256` 时由 2 B 整块比例、64 B 索引低位、8 B 高位、32 B 符号与 4 B 分组比例组成，合计 110 B/256 权重即 3.4375 bpw。`QK_K=64` 分支的比例字节组织不同，不能照搬这个比率。`ggml-quants.c` 中同一表示需要生产/反量化/点乘相配，CUDA 及 Metal 差分提供各自的消费路径，与是否有通用可用内核分开；`llama.cpp:get_k_quant_type` 的 `IQ3_M` 对敏感张量可选 `Q4_K` 或 `Q5_K`，对块大小不对齐情况也有回退。文件级配方的 bpw 不是每个 tensor 均以一个固定格式保存。

[作者 PR](https://github.com/ggml-org/llama.cpp/pull/5676)用 LLaMA-1/2 与 Mistral-7B 的 `PPL(量化)/PPL(fp16)` 对比 Q3_K_S 和 IQ3_S；作者称局部超额 PPL 降低，横轴不计较高位的 `output.weight`，不是整个模型文件存储或任务质量的配平对照。作者也报告 Arm NEON 的不利结果，仅作为后端差异的线索；开发中间版本测时不当作最终合入版实测。缺统一量化校准、设备、长度、并发和 SLO 的全链复现。仅报告：[Ch49 的量化比较](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)已要求存储格式、硬件消费、质量与执行时延分别验收；一次 PR 没有改变该选择。

### [llama.cpp #5566：启动与 slot 统计](https://github.com/ggml-org/llama.cpp/commit/525213d2f5da1eaf4b922b6b792cb52b2c613368.patch)

本版 `server.cpp` 仍先执行 `bind_to_port()`，同版本 `httplib.h` 的底层绑定路径可先 `listen()`；变化是将 `listen_after_bind()` 的 HTTP accept/处理线程移到加载模型和初始化之后。它不是 TCP readiness 的普遍修复。slot 汇总由 `available()`（`IDLE && command == NONE`）改成与输出视图同一 `state == IDLE`，故它不再等价于调度器眼里的可立即接单 slot 数；`IDLE` 但已有待装载任务就是反例。`/health` 的无 slot 分支用汇总值，不能把 HTTP 状态或对外计数直接换成吞吐余量。本窗未运行测试，下一天的 #5699 不倒推成此版已改好的调度逻辑。

仅报告：[Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md)的运行轨迹区分接收、准入与后续执行，[Ch73 的就绪验收](../../../../books/part-06-ai-infrastructure/73-production-best-practice.md#readiness-gates)也不由制品或单探针代签流量资格；这个有限版本帮助解释为何需要分层，不是新的长效发布机制。

### [llama.cpp #5690：Gemma GGUF](https://github.com/ggml-org/llama.cpp/commit/54fbcd2ce6c48c9e22eca6fbf9e53fb68c3e72ea.patch)

Gemma 的 `set_gguf_parameters()` 新写 `general.file_type` 的文件级类型声明；未改 tensor 数值与 dtype、`write_tensors()` 或任何量化核。确切 [loader](https://github.com/ggml-org/llama.cpp/blob/54fbcd2ce6c48c9e22eca6fbf9e53fb68c3e72ea/llama.cpp#L2506-L2562) 会按实际张量类型推断并置 `GUESSED`；存在该键才用明确的 u32 值。旧制品可能仍可用，不将“以前必失败”或“全部后端兼容”写成结论。仅报告：[Ch35](../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-转换与发布)已有实际 artifact 独立验收约束；不依据静态一行修复写通用转档规则，未重新导出或比较 logits。

K/V server 参数、窗外 #5699 与 DeepMind 目录重登见[首批准入回执](../_sources/daily-20240225/INDEPENDENT_FIRST.md)；四个 commit 与合入的相应证据保留在那里。没有用版本号替代实质内容审阅。

## 5. 缺口与下一步

本窗终态保留项：以下来源限制不用于正面证据、Books 或无遗漏断言。仅在取得相应原件后定点重开对应 §2 行。

- Google Research 正式论文子库、Meta/FAIR：取得 02-24 有分页和日期的同期论文目录，或能核定身份与公开事件的具名原始正文。
- DeepSeek、Moonshot、智谱：取得各家同期可读的研究/版本目录，或附可定日证据的作者稿；不重复访问已确认的产品壳。
- Seed：取得接口未返回的 5 篇论文及未返回的博客实体（含可定日字段），或取得具名同日原件；不重扫已读 47 篇。ERNIE：产品更新表已覆盖，另需同期技术博客/正式论文原件才重开。MiniMax：取得可到该日的技术历史目录或原始版本公告，不继续当前 RSS 空分页。
- 腾讯混元不纳入上述外部缺口，只按用户明确授权恢复。

窗口外单列：[#5699](https://github.com/ggml-org/llama.cpp/commit/9e359a4f47c1b2dceb99e29706c9f7403d32ab5e)合入本地时间为北京时间 02-25 02:16:04，不用其后续调度变化倒推本窗。

## 6. 复核

复核者：Aquinas（非本日报作者）。

结论：通过

[首批独立准入校准](../_sources/daily-20240225/INDEPENDENT_FIRST.md)已计入作者处置。[独立日级复核](../_sources/daily-20240225/INDEPENDENT.md)实查前三项精确版本、代表排除、Books 仅报告判断及 14 个每日源与实际触发的 llama.cpp；补核 Seed locale 和 Google 论文库边界，分开用户暂停与外部缺口，不作无遗漏结论。
