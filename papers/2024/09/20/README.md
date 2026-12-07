# Daily Research — 2024-09-20

**规范：** V3
**窗口：** 2024-09-19 ～ 2024-09-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:39:31+08:00

## 1. 结论

Contextual Retrieval 把同一段文档说明同时交给 dense 和 BM25。它补足独立 chunk 遗失的语境，也使两路检索共享同一派生文本的错误。Ch76 已补双索引、原文回读及费用边界。Qwen2.5 把不同通用规模及代码、数学训练分支一起公开；默认模型配置、长窗扩展和许可要各按具体工件核实。Qwen2-VL-72B 同日从早期 API 渠道增补权重，两个系列分开归并。

恢复 09-19 arXiv 原榜 377 New、51 Cross、230 Replacement。本文对 35 个独立家族完成作者证据审阅。来源保留项集中在 §5。独立复核已完成。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)当前精选；[API 日志](https://developers.openai.com/api/docs/changelog) 09-12 o1 → 09-26 moderation，中间无 API 条。 | 受阻 | 未恢复旧 Research 09-19 日级目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与 [News](https://www.anthropic.com/news)当前精选，定点读发布用 notebook 双索引和评价。原新闻正文在下一窗独立归档。 | 受阻 | [当日公开 PR #92](https://github.com/anthropics/claude-cookbooks/pull/92)已含同一前缀及双索引，主支于北京时间次日合入。旧 Research 全日可分页目录未恢复。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/) 09-21→19→07，[Research 2024](https://research.google/pubs/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog) 09-19 AI Studio 点赞与 API credits。 | 受阻 | [Michelangelo](https://deepmind.google/research/publications/117639/)是 09-19 摘要身份，当前全文外链指向 09-20 原榜公开。旧 Research 目录无日级总覆盖；OpenReview 停点保持。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)精选、[AI Blog p9](https://ai.meta.com/blog/?page=9) 与 [工程 2024-09](https://engineering.fb.com/2024/09/)，定点 [Bento](https://engineering.fb.com/2024/09/17/data-infrastructure/inside-bento-jupyter-notebooks-at-meta/)发布时刻。 | 受阻 | Bento 的 BJT 09-18 已按另一日派发，当前来源不足以完成 FAIR 原研究日窗。 |
| SRC-QWEN | [Blog p6](https://qwenlm.github.io/page/6/)定位 Qwen2-VL 与 Qwen2.5。读 09-19 公告分支、精确 arXiv 版本、HF commit/revision 和 72B 许可。 | 已检查 | 早期 HF 对象时刻不单独作为首公开；GitHub API 403 限流的辅助角色已由一方静态 README 和 HF exact 补齐。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)与 [API 更新](https://api-docs.deepseek.com/updates/) 09-05 V2.5 → 12-10，已有 09-05 双别名范围。 | 已检查 | 限可见产品和目标日定点范围，未以当前主页宣称历史绝无发布。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 09-02→2025-02-17、[GitHub](https://github.com/MoonshotAI)、[平台 changelog](https://platform.moonshot.cn/docs/changelog) 2024-09。 | 受阻 | 联网搜索仅月标，历史首次日和机制正文不可从现页判定，旧停点保持。 |
| SRC-TENCENT-HUNYUAN | 按用户全源与同身份停止，未发请求。 | 受阻 | 等用户明确恢复，再定位相同日窗。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3) 09-12→10-28、[旧工件的现官方组织](https://github.com/zai-org)及[发布说明](https://docs.z.ai/release-notes/new-released)。 | 受阻 | 找到相邻当年新闻，旧 Research 原始目录无日级可复查切片。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 按 2024、article_type 两组各查 0/20/40，并定点 [Seed-Music](https://seed.bytedance.com/en/seed-music)。 | 受阻 | 接口多个页声明非零 total 却无 items，当前无法证全日目录。Seed-Music exact v1 与项目页邻日角色已有记录。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)、[代码 Releases](https://github.com/PaddlePaddle/ERNIE/releases)、[sitemap](https://ernie.baidu.com/sitemap-0.xml)及适用日期字段。 | 受阻 | 当前条目没有可恢复的 09-19 研究日档。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)官方项目、[首期论文](https://arxiv.org/abs/2505.07608)与官方组织。 | 不适用 | 首次项目公开晚于本窗。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[Agent Blog](https://agent.minimax.io/docs/techblog)、[GitHub](https://github.com/MiniMax-AI)与中英文 news p9–10。 | 受阻 | 当前入口的旧新闻切片不足以回填 2024-09-19 技术目录。 |
| SRC-ARXIV | [09-19 原始 cs 当日榜](https://web.archive.org/web/20240919030940id_/https://arxiv.org/list/cs/new)，逐角色 377/51/230；[DataCite 补检](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-18T16%3A00%3A00Z+TO+2024-09-19T16%3A00%3A00Z%7D) 八页 787 唯一 DOI。 | 已检查 | DOI 和 v1 提交时间各保辅助角色。只审登记范围，非整库逐篇。 |
| SRC-OPENREVIEW | 本日候选证据由一方原文与 arXiv exact 支持，已停止精确身份不改用其他渠道。 | 未触发 | 原停点保持。 |

[来源记录](../_sources/daily-20240920/SOURCE_NOTES.md) · [原榜身份、版本与排除处置](../_sources/daily-20240920/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Contextual Retrieval：让同一 chunk 前缀进入两个索引](https://github.com/anthropics/claude-cookbooks/pull/92) | 2024-09-19 | 把文档范围内的局部实体与时间补充同时交给 dense 和 BM25，原证仍可独立回读。 3 + 2 + 2 = 7 | 深入完成 | 整合 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#词面扩展要说明发生在文档侧查询侧还是用户建议侧) |
| [Qwen2.5：通用模型与代码、数学派生的发布边界](https://qwenlm.github.io/blog/qwen2.5/) | 2024-09-19 | 将通用工件的运行配置与许可、代码续训的上下文阶段和数学后训练的自改进对照分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Qwen2-VL：72B 权重开放及动态分辨率的定点审阅](https://arxiv.org/html/2409.12191v1) | 2024-09-19 | 将 72B 由 API 转为可取得权重，并披露视觉 token 预算与位置设计消融。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [IMC 权重打包：空间并行换取驻留](https://arxiv.org/html/2409.11437v1) | 2024-09-19 | 将宏组容量和每周期并行冲突纳入权重复用布局。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Good Grasps Only：抓取后验证训练样本](https://arxiv.org/html/2409.11512v1) | 2024-09-19 | 抓取后用手内视角验证位姿，区分抓到与成功插入。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Fair RAG：排序曝光与生成效用分别测量](https://arxiv.org/html/2409.11598v1) | 2024-09-19 | 固定解码时改变检索排序随机性，分计期望曝光、排名质量和任务效用。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RUIE：离线已知答案与在线检索分工](https://arxiv.org/html/2409.11673v1) | 2024-09-19 | 把训练期有答案的示范效用评分蒸馏进可上线的输入侧检索。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [TART：把表处理算子和解释拆开](https://arxiv.org/html/2409.11724v1) | 2024-09-19 | 让结构整理、表内有限算子与人读解释承担不同证据职责。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [GEO：图像编辑提案与潜空间反演](https://arxiv.org/html/2409.11734v1) | 2024-09-19 | 把用户给定像素草案和保持扩散几何的反演目标分开。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [RoboMorph：把短轨迹作为动力学上下文](https://arxiv.org/html/2409.11815v1) | 2024-09-19 | 用观察到的输入输出过程条件化单一动力学预测器，区分惯见与变化形态。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [StableMamba：在双向 SSM 间插标准 attention 模块](https://arxiv.org/html/2409.11867v1) | 2024-09-19 | 在视觉识别中对照训练尺度、归一化、局部 attention 插入和腐蚀鲁棒。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [反传激活压缩：比较压缩级别和层敏感性](https://arxiv.org/html/2409.11902v1) | 2024-09-19 | 把反传保存的压缩状态、内存节约和层间误差分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [离线 MARL：相同回报分布仍可能缺联合覆盖](https://arxiv.org/html/2409.12001v1) | 2024-09-19 | 把回报分布、联合状态动作支持和算法测试表现作为不同检查项。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [世界模型的空间任务：分开坐标目标与视觉状态](https://arxiv.org/html/2409.12005v1) | 2024-09-19 | 用显式对象位置作条件接口，测试目标空间而非图像重建替代量。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [UI 元素排序：同一状态的顺序也影响离线评分](https://arxiv.org/html/2409.12089v1) | 2024-09-19 | 分开对象是否被检测、含哪些信息、如何排序及代理表现。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Linguini：测试按题面规则归纳而非只比语言背景](https://arxiv.org/html/2409.12126v1) | 2024-09-19 | 加入无题面语境、按字符替换与提示变化的控制。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [MAgICoRe：先分配数学推理预算再局部改写](https://arxiv.org/html/2409.12147v1) | 2024-09-19 | 用解答一致性与局部/整体分数区分纯聚合和较贵的复核。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Linguistic Uncertainty：把回答内容和回答把握分开](https://arxiv.org/html/2409.12180v1) | 2024-09-19 | 将模型自评概率映射为语言表达，以独立解析/质量量尺验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [长上下文扩展：分开训练窗、外推与近段兼容](https://arxiv.org/html/2409.12181v1) | 2024-09-19 | 固定基座和续训配方，比较不同位置和 attention 扩窗对内外在任务的影响。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoT 受控比较：收益随题型变化](https://arxiv.org/html/2409.12183v1) | 2024-09-19 | 把跨论文汇总与同一模型内的直接回答/CoT 实验分开，再按任务切片。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [低帧率语音 codec：压缩率、重建与生成分别对照](https://arxiv.org/html/2409.12117v1) | 2024-09-19 | 把学习编码的帧率与 codec 重建、下游 Speech LLM 生成开销各自验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [mLoRA v2：多适配器训练用流水填补空闲](https://arxiv.org/html/2312.02515v2) | 2024-09-19 | 在原批融合和调度之外补多 GPU 流水同步、通信与 P2P 拓扑的对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MiLoRA v2：把小奇异分量适配复查到视觉指令](https://arxiv.org/html/2406.09044v2) | 2024-09-19 | 在已公开的小奇异初始化上补 LLaVA 及独立 PEFT 预算对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Scaling laws v2：分开算量记账、规模区间与 loss offset](https://arxiv.org/html/2406.12907v2) | 2024-09-19 | 在总参数／非嵌入参数说明之上补 compute-loss 拟合的适用形状。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PFDiff v2：给复用 score 加可检验前提和墙钟](https://arxiv.org/html/2408.08822v2) | 2024-09-19 | 区分过去梯度近似、未来评估点与实际 ODE 求解费用。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Grapheme Pair Encoding：先核多语种的切分单位](https://arxiv.org/pdf/2409.11501v1) | 2024-09-19 | 在词表约束和同类语料下对照字素、Unicode 码点与 byte tokenization。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [多模态类别发现：对齐、同类监督与新原型分工](https://arxiv.org/html/2409.11624v1) | 2024-09-19 | 分别建立同样本视图、同标签样本、跨模态配对的约束，另据原型聚类未知类。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [动作扩散组合：在每个去噪步合并时间段](https://arxiv.org/html/2409.11920v1) | 2024-09-19 | 用已知子动作和时间范围条件化去噪，保背景动作与切换处的误差。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [定向控制：分开几何动作与状态表示](https://arxiv.org/pdf/2409.11935v1) | 2024-09-19 | 把旋转的状态输入、局部动作参数化和实际执行投影作为不同选择。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [多软提示：用图像与硬提示条件选择已有分支](https://arxiv.org/html/2409.12011v1) | 2024-09-19 | 把提示库容量、图像路由和多类语义监督作为可分别消融的组件。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [TaS：中间头写思考，末层头写回答](https://arxiv.org/html/2409.12059v1) | 2024-09-19 | 将中间语言头的 token 监督与带思考条件的末层回答拆成不同接口。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [MöbiusAttention：用复数分式变换查询特征](https://arxiv.org/html/2409.12175v1) | 2024-09-19 | 把 Q 的非线性过滤几何与线性的 K/V 接口拆开评价。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [LifeGPT：区分单步格点准确率与递推轨迹](https://arxiv.org/html/2409.12182v1) | 2024-09-19 | 用确定性数学格点检查初态人群、采样温度及误差累积。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [MMLU-Pro+ v2：更高总体准确率仍不能代替识别正确对](https://arxiv.org/html/2409.02257v2) | 2024-09-19 | 用新增 o1-preview 对照复核准确率与成对识别不同排序。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [AnySkin v2：披露触觉替换试验的留出位置](https://arxiv.org/html/2409.08276v2) | 2024-09-19 | 补工位位置分隔条件，并限制不同触觉材料上的可比性。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Contextual Retrieval：让同一 chunk 前缀进入两个索引](https://github.com/anthropics/claude-cookbooks/pull/92)

当窗 [公开 PR #92](https://github.com/anthropics/claude-cookbooks/pull/92)于 09-19T14:52:10Z 提交，发布用 notebook 已明确记同一前缀给 dense 和 BM25，并用独立代码集合与 248 个查询做 Pass@k 评价。notebook 的 Contextual Embeddings、Contextual BM25、Reranking 分阶段说明建索引、候选及排序，黄金 chunk 的 Pass@k 衡量检索，不覆盖回答事实性。两路会共享派生文本错误；派生文本生成、索引刷新和重排各自计费。主支 09-19T18:42:43Z 合入、原站 19:21:00Z 发技术文均属于后一北京时间窗口。Ch76 的双索引、独立回源与退回原块由本日 notebook 支持。另附的四域数值出自[次日独立审阅](../21/README.md)，不作本窗数字证据。

### [Qwen2.5：通用模型与代码、数学派生的发布边界](https://qwenlm.github.io/blog/qwen2.5/)

[LLM 原表](https://qwenlm.github.io/blog/qwen2.5-llm/)列 0.5B/1.5B/3B/7B/14B/32B/72B 七种 dense decoder，前三个 32K，后四个标称 128K，8K 为生成长度。3B 为 Qwen Research、72B 为 Qwen，其他对应 Apache 2.0；通用训练数据上限 18T。[精确 7B Instruct 配置](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/raw/acbd96531cda22292a3ceaa67e984955d3965282/config.json)的原生 max_position_embeddings 是 32768，sliding_window=131072 且 use_sliding_window=false，[同 revision README](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/raw/acbd96531cda22292a3ceaa67e984955d3965282/README.md)为长输入单列 YaRN。[Coder v1（N371）](https://arxiv.org/html/2409.12186v1) §3.3、§4 及长文本评估比较 data mixture、FIM 及长窗续训，1.5B/7B 当天作者发布，32B 标待发布，论文报告超过 5.5T 的续训 token 总量。[Math v1（N338）](https://arxiv.org/html/2409.12122v1) §2–4、T2–4 区分数学预训练、reward model 筛选与后训练，CoT 与良性数理 TIR 分栏，受提示、工具和解码预算约束。上述证据保留产品/工件、具体训练配方与作者评价，尚无同控制的因果证据改写长期知识。

### [Qwen2-VL：72B 权重开放及动态分辨率的定点审阅](https://arxiv.org/html/2409.12191v1)

N374 同 [08-29 首届公告](https://qwenlm.github.io/blog/qwen2-vl/)的系列；当时 2B/7B 开权重，72B 是 API。09-19 [模型仓库条目](https://huggingface.co/Qwen/Qwen2-VL-72B-Instruct)关联公开工件及 Qwen License，另有[作者 README 2024.09.19](https://github.com/QwenLM/Qwen2-VL#news)记权重及量化工件。v1 §2.1、§3.3 T7–8 分别看 Naive Dynamic Resolution 的图像预算、时空 M-RoPE 与尺寸。固定/动态分辨率及预设不同 token 上限的条件须保留；商业许可、形状支持、框架版本与实测速率各验。既有多模态对齐与视觉位置知识保持，其增量为一档工件及原文实验约束。

### [IMC 权重打包：空间并行换取驻留](https://arxiv.org/html/2409.11437v1)

N20 v1 §3–4、Fig.7–9 把三维放置拆成 2D 与 1D 约束，宏内驻留更多层权重减少重复读 DRAM；折叠也把部分空间循环变为时间循环。MLPerf Tiny 选定网络与 ZigZag-IMC 在数字/模拟宏基线下比较 EDP、面积和容量。该结果按硬件、权重重载带宽与拓扑成立，通用 GPU 或端到端实测速率另验。

### [Good Grasps Only：抓取后验证训练样本](https://arxiv.org/html/2409.11512v1)

N47 v1 §III–IV、Table III。对工作台良性圆柱件，单帧零样本位姿经抓取后重新估计，验证成功样本后才回流优化。Novo A 以 48 个候选时，抓取率约 96% 但插入 73.1%→86.7%（1,000 自监督样本）。成功筛选会偏向已可抓对象，手内观测误差、样本/工位、再训练开销与失败恢复分别约束迁移。

### [Fair RAG：排序曝光与生成效用分别测量](https://arxiv.org/html/2409.11598v1)

N88 v1 §3–5、Fig.3–6。用候选对目标响应的 utility 构造标签，在 LaMP 多个有用证据的人口中固定生成器束搜，按温度从 BM25、SPLADE 或 Contriever 的分数采样排序。某些稀疏/稠密组合降低曝光差仍保质量，整体仍可能出现权衡。效用标签及人口由受测 reader 与任务决定，偏差、召回和线上满意各需独立证据。Ch76 已有固定 reader 与群体级曝光度量，本文为局部验证。

### [RUIE：离线已知答案与在线检索分工](https://arxiv.org/html/2409.11673v1)

N130 v1 §3.2–3.4、§5.1/5.3。训练期让 LLM 评分并加入关键词约束，双编码器以 InfoNCE 和分数蒸馏学习；索引键含示范输入/输出，线上查询只有当前文本。按见过和留出抽取任务及消融评价，未测无答案段的评分效用。候选标记和离线 LLM 费用及索引更新仍需计。

### [TART：把表处理算子和解释拆开](https://arxiv.org/html/2409.11724v1)

N160 v1 §§3.1–3.4/4.1–4.4、Table 1。格式模型先规整原表，专用表任务的受限算子与调用序列供执行，解释层另行描述。作者在表问答、事实核验和域外表任务报告结果；整理丢列/跨度、出错的表算子和合理外观的说明须分验，三个模型与蒸馏数据亦付成本。保普通表处理范围，不从解释风格推执行正确率。

### [GEO：图像编辑提案与潜空间反演](https://arxiv.org/html/2409.11734v1)

N166 v1 §3.2、§5–6。先在像素空间形成局部/多区编辑提案，再用相邻步几何累计诊断约束反演方向。消融同时读保持结构和响应编辑两侧，改动强度及反演步增加计算，复杂变化仍依赖输入与提案质量。Ch24 的反演和编辑目标已承担通用机制，保局部对照。

### [RoboMorph：把短轨迹作为动力学上下文](https://arxiv.org/html/2409.11815v1)

N205 v1 §2.2/3.2/4–5。编码器读取先前控制与状态，因果解码器读取未来控制，预测观测轨迹；对机器人参数随机化，训练过滤饱和和奇异轨迹。作者模拟比较上下文长度、指令输入和变化的动态范围，结果不等真实台架验证或动力学因果识别。模型预算和随机化的覆盖缺口仍限制可用性。

### [StableMamba：在双向 SSM 间插标准 attention 模块](https://arxiv.org/html/2409.11867v1)

N229 v1 §3–5，Fig.2/4、T1–3 和 §5.4。若干双向 Mamba 块与普通 Transformer 块交替，Mamba 内也加归一化和 MLP。与 VideoMamba 等在 ImageNet/Kinetics/SSv2 的表按初始化和蒸馏条件阅读，受测腐蚀范围有限。更多组件共变，频谱诊断支持选型假说，不能外推单算子因果或时延。

### [反传激活压缩：比较压缩级别和层敏感性](https://arxiv.org/html/2409.11902v1)

N242 v1 §4–5、Fig.5、T1。针对保存的卷积激活，统一 4×4 压缩会使 ResNet18/ImageNet 的训练结果不可接受，2×2 保留较好收敛但仍需检查层敏感性。T1 给分项与总内存，压缩编解码时间、多个层的误差累积及其他模型不由该数决定。

### [离线 MARL：相同回报分布仍可能缺联合覆盖](https://arxiv.org/html/2409.12001v1)

N285 v1 §3 Fig.4/Table 2 与 §4 的分析工具。两个 SMAC 5m_vs6m 子样本近似同回报分布，IQL+CQL 十种子结果仍不同；近似 Joint-SACo 指示重复约 90% 与 17%。该指标受去重/概率估计与数据形成影响，多个差异共变，单测不识别覆盖的独立因果，也不给通用充分条件。

### [世界模型的空间任务：分开坐标目标与视觉状态](https://arxiv.org/html/2409.12005v1)

N287 v1 Methods、T1。基于对象中心表示，将对象位置及坐标目标与完整视觉潜变量目标区别评价，在良性模拟工作空间等距 100 个目标、三种子，所测任务的法向范围各自不同。目标向量已供给，因此不证明任意图像目标的识别或遮挡、接触条件下的实体可靠性。

### [UI 元素排序：同一状态的顺序也影响离线评分](https://arxiv.org/html/2409.12089v1)

N323 v1 §4.2、§5.3、T1–2/4。仅在 VisualWebArena 与 OmniACT 基准里比较随机、栅格和位置感知排序；按 DOM、人工标记与检测器分别读表，随机排序相对降低若干模型表现，而检测漏项本身也会改变分母。两任务分数和模型能力不互换，实验不授实际网页无监督操作或运行权限。

### [Linguini：测试按题面规则归纳而非只比语言背景](https://arxiv.org/html/2409.12126v1)

N339 v1 §3.2/§5.1–5.4、T2–3。894 问、160 个试题组，在无上下文和 16 个换字形问题上作局部对照。原任务解决所需信息从题面给出；字形差异也会改变 tokenizer 和音系损失，一些高资源语言反例不能排除训练暴露，固定任务不会证明从未泄漏。

### [MAgICoRe：先分配数学推理预算再局部改写](https://arxiv.org/html/2409.12147v1)

N347 v1 §2.1–2.3、T2/4、Fig.4。对可计算数学问题，较易分支聚合多份样本，较难分支才选择审阅和改写；被选择候选及整体分数决定保留。统一 refinement 更易过修，普通 self-consistency 在约 40 样本后没有改善并在 MATH 某点退步。样本 k 与实际 reviewer/refiner 调用、token/耗时、整体正确性不是同一分母。

### [Linguistic Uncertainty：把回答内容和回答把握分开](https://arxiv.org/html/2409.12180v1)

N366 v1 §3–4、Fig.2–6。训练把同一模型自评的真假概率经校准和离散短语映射，再生成前置、后置或交织措辞；测量另抽取内容与表述，与对真实答案的正确率对照。受固定 verbalizer、解析器、校准数据和 Gemini 配置影响，语言更犹豫不自动代表概率准确或内容更好。

### [长上下文扩展：分开训练窗、外推与近段兼容](https://arxiv.org/html/2409.12181v1)

N367 v1 §4–6/T2–4。主实验从同一 Llama2-7B 基础和同一 1B token mix 出发，比较冻结/继续训练的 RoPE 配方与近似 attention。NTK/CLEX 特定配置在 NIAH 和困惑度比部分替代方案外推更远；RULER 和 LongBench 另有任务与截断限制。标称窗口、短段回归、每层算量与有效检索皆需独立验。

### [CoT 受控比较：收益随题型变化](https://arxiv.org/html/2409.12183v1)

N369 v1 §3–5、Fig.3 和 Table 3。作者元分析与 20 数据集、14 模型上有配对的实验是两份证据。数学/符号推理往往更受益，一些复选/非符号任务的收益小，MMLU 的提升也集中在少数切片。直接与 CoT 的输出 token、评分、训练暴露以及少数开放评测的 judge 仍有区别，不能从类别均值给统一推理路由阈值。

### [低帧率语音 codec：压缩率、重建与生成分别对照](https://arxiv.org/html/2409.12117v1)

C425 v1 §II–III/TI–III。21.5 frames/s、1.89 kbps 的设定结合卷积/FSQ 和训练判别器，重建按 CER、SI-SDR、Squim MOS 拆量尺；较好的 WavLM 判别分支能改善 CER，同时下降时域 SI-SDR。固定 T5-TTS 的听测和生成速度属另一对照，采样带宽、说话人、硬件与 MOS 口径不得相混。低帧率减少下游 token 只是一部分成本。

### [mLoRA v2：多适配器训练用流水填补空闲](https://arxiv.org/html/2312.02515v2)

R469 [v1](https://arxiv.org/html/2312.02515v1) §4–6 是单卡 Batch Fusion、padding 及任务管理，v2 §§3.2–3.4/4.2–4.4、Figs.9–10 加 LoRAPP 的通信重叠与多任务填充。与 1F1B 同量通信，调度和 bubble 不同；低带宽多机的 OOM/不可完成对照与单机图分开。实际 storage、微批与适配器隔离决定性能，Ch30/训练并行知识已分别覆盖。

### [MiLoRA v2：把小奇异分量适配复查到视觉指令](https://arxiv.org/html/2406.09044v2)

R535 [v1](https://arxiv.org/html/2406.09044v1) 的小奇异分量适配和 LLM 任务已在。v2 §4.2/T4+附录 A.2 把同作者 LoRA 配置用于 LLaVA1.5-7B 的 7 项任务，§5.1/T5 加多种 PEFT、主要是引用基线，训练时长倍数区分计算口径。共用配置下本文均值较 LoRA/PiSSA 高 1.4/4.4，但其超参未为各方法优化，不表示初始子空间对任意好模型更优或未来更新一直正交。

### [Scaling laws v2：分开算量记账、规模区间与 loss offset](https://arxiv.org/html/2406.12907v2)

R538 [v1](https://arxiv.org/html/2406.12907v1) 已比较计算／参数最优前沿及优化方案。v2 §5、Figs.6–7、App.A 新推含不可约损失项与不含 offset 的近似在不同计数与规模下怎样拟合。模拟曲线用 Chinchilla/Epoch 参数化，§4 实验另与参数指标关联；没有证明所有数据族的指数一致，FLOPs/模型尺寸/数据/固定评价损失需一起声明。Ch28 已以确定目标损失与 token/FLOP 区分承载原则，保本次数学比较。

### [PFDiff v2：给复用 score 加可检验前提和墙钟](https://arxiv.org/html/2408.08822v2)

R573 [v1](https://arxiv.org/html/2408.08822v1) 已有过去/未来梯度与同 NFE 的评价。v2 Appendix B.1–B.3 明列高阶导连续、有限步距的输出相似及积分中间点假设，并谨慎指出向量函数与标量平均值定理的差异。D.6 T9 给单 3090 每千样本的推理秒数和只保留一路的对照，与 FID、NFE 分读；不授任意轨迹的精确等价、质量不降或生产测速保证。

### [Grapheme Pair Encoding：先核多语种的切分单位](https://arxiv.org/pdf/2409.11501v1)

N39 精确 PDF §3/5–6、T1–2、Fig.1。把 Unicode grapheme 当初始原子，再做合并，分开不同脚本从预分词和最终分词获得的 token parity。测试集、词表和合法字符串范围会改变结果，数字优惠也不能代签回答质量、计费公平或新语种覆盖；需要另验可逆性、旧模型词表迁移和资源预算。

### [多模态类别发现：对齐、同类监督与新原型分工](https://arxiv.org/html/2409.11624v1)

N102 v1 §§5.2–5.3/6、T3 及消融。CLIP 两端的表示学习使用三类正配对，原型分类用同样本其他视图的伪软标签并灌已知类标记。图文食品/新闻两数据集中按已见/新类核分，兼有已知标签与数据组身份；比较主要是改造的单模态基线，不能保证开放类别数量、缺失模态或任意聚类结果。

### [动作扩散组合：在每个去噪步合并时间段](https://arxiv.org/html/2409.11920v1)

N250 v1 §§3.2/4.3–4.5、T1–3。有限本体下把未见动作提示按时间区间拆成已知子动作，每步在对应区间加相对于无条件基础动作的残差。与单文本、STMC 及直接用多注释路线比较，STMC 的分解 prompt 不同；过强加权、复杂重叠或未知基础动作可退化，评估不代表真实机器人行为。

### [定向控制：分开几何动作与状态表示](https://arxiv.org/pdf/2409.11935v1)

N256 精确 PDF §§III–IV、Fig.4 和 TIII–IV，分别对照李代数、旋转矩阵、归一四元数、欧拉角等状态/动作组合，并在普通臂上作少量验证。几何表示避免某些坐标不连续，但实际训练差异依赖配置，控制噪声、执行换算和长轨迹反馈仍须独立核，真实少量试次不授跨平台泛化。

### [多软提示：用图像与硬提示条件选择已有分支](https://arxiv.org/html/2409.12011v1)

N291 v1 §§3.3–3.5/4.2、T1–2。冻结 CLIP，在图像条件下混合不同 soft prompt，硬提示提供路由线索，语义分组文本另入训练；新类、基类及调和均值须并读。开 MoE 后分量可能反退（表内含新类掉点），配置仍依赖 CLIP 与分组文本，无现成线上选型门槛。

### [TaS：中间头写思考，末层头写回答](https://arxiv.org/html/2409.12059v1)

N315 v1 §2.2 Eq.2–4、§3.4/T2。训练一次前向估计两个带 mask 的文字目标，中层头先拷贝原语义权重；推断先由中层头生成文字，再把问题和思考重新送入完整模型。实际有两次调用，新输出时钟需计费。特定 Qwen2-7B 和信念推断任务不是通用推理或低时延保证。

### [MöbiusAttention：用复数分式变换查询特征](https://arxiv.org/html/2409.12175v1)

N362 v1 §4 Eq.5–6、§5/T2，逐坐标以复数分式变换做 query，K/V 用复线性映射，模型还考察混合普通 attention。受测 GLUE 有改善及 STS-B 相反结果，分母奇异、复数成本及按尺度匹配仍限制解释。局部表达能力改动未比较长上下文、相同端到端吞吐或通用精度。

### [LifeGPT：区分单步格点准确率与递推轨迹](https://arxiv.org/html/2409.12182v1)

N368 v1 §2.2–2.4、Figs.2–4、§4.3/4.6。对规则固定的人工有限格点，用不同初态复杂度训练、采样下一状态，再递推；即使固定低温且单步准确较高，某个早期错格也会导致后续轨迹不合。高熵与混合数据配置还共变 FCM，不能归因单项；仅是数值玩具，未评价真实物理或生物应用。

### [MMLU-Pro+ v2：更高总体准确率仍不能代替识别正确对](https://arxiv.org/html/2409.02257v2)

R587，[09-06 Daily](../06/README.md)已审 v1 的构造、SSR 和 CPI。v2 §3.1–3.3/T1/Figs.2–4 补 o1-preview，整表准确率最高的一档不占 CPI 最高，Sonnet-3.5 的比为 10.26。CPI 是正确对相对于两类错对次数比，非识别概率；题变换、模型和解码预算都受本协议约束。新增反例用于复核评价口径，保持原 benchmark 家族和已审原则。

### [AnySkin v2：披露触觉替换试验的留出位置](https://arxiv.org/html/2409.08276v2)

R596，[09-14 Daily](../14/README.md)已审 v1 TIII 的表面替换，v2 §V-D Fig.6 新增保留位置与训练目标区域的图示，V-D4 与末尾披露商业标准 DIGIT gel，限制光学点阵材料比较。原有 96 示教、各任务皮肤对与 TIII 控制不重复。三类普通台架和所选未见位置对信号校准，不能泛化任意接触或证明某传感器家族普遍弱。

## 5. 缺口与下一步

**本窗终态保留项。** OpenAI、Anthropic、Google、Meta、Z.ai、Seed、ERNIE、MiniMax 旧 Research 切片的具体停点见 §2 与来源记录。已证的单篇原文可以采用，日级恢复需要机构可访问的旧清单或注明发布日及原文入口的快照；只有到达后才在上述来源对应条目定点重开。Kimi 2024-09 联网搜索需要旧官网可读的日级公告、首批文档或精确公开记录。腾讯混元整源与同身份维持用户停止，等待明确恢复。本窗保留项不用于正面证据、Books、无遗漏断言或性能、安全保证。

**窗外定点交接。** DeepMind Michelangelo 的 [09-19 官网](https://deepmind.google/research/publications/117639/)给同题摘要，原件链接目前仅指 [2409.12640v1](https://arxiv.org/html/2409.12640v1)。09-20 原榜精确全文由 09-21 Daily 独立处置，不能从目录标签提前取得本日正文证据。Seed-Music 的 09-17 v1 与 09-18 项目公开亦分别属邻日。

## 6. 复核

复核者：/root（非作者）

结论：通过

独立核对 09-19 原始榜 377/51/230、补检和历史目录实际停止位置。按精确原文复核全体 35 个家族，含两份 PDF 替代 HTML、六组前后版本，以及 Qwen2.5 与 Qwen2-VL 的归并和权重、API、许可边界。复核 QNCD、Adaptive KL、RetrievalAttention 等关键排除的旧证据和变化，并对题域、重复及无实验差分的普通排除分层抽检。Anthropic 官方 PR 时间及可见双索引工件支持当日机制；确认同期新闻的精确字段后，主支合入和技术正文量化证据均派发至下一窗。其余普通排除未重复逐项重读。

Ch76 写前 `5938d298b32b…` 与写后 `737cfce50836…` 比对只在 §词面扩展的 SIRA 与 QueStER 之间增加一段，绑定 `SF-2024-ANTHROPIC-CONTEXTUAL-RETRIEVAL`。双索引与回答正确性的边界由本窗原件支持，段内数值由次日同家族独立技术正文支持。实际书稿及相邻衔接已读回，index `3b3451584431fd00dd1f447303483e5b8c2af50e` 保持。V3、相对链接、范围与 Git 空白检查通过。
