# Daily Research — 2025-07-16

**规范：** V3
**窗口：** 2025-07-15 ～ 2025-07-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T10:27:56+08:00

## 1. 结论

本窗验收 17 个材料家族：14 个 arXiv New（5 项标准、9 项定点深入），另有 3 个重要修订不重复评分。Books 为 6 项整合且实际写后通过、2 项已有覆盖、9 项仅报告。独立抽检纠正三个普通排除，已重新读证、写入并复核；arXiv 具名关闭余 16 项。DATE-LM 和 OpenCodeReasoning-II 仅按本次独立证据处理，旧 W28 索引不动；Pimba 冲突峰值不采用。

本批最值得复核的是三个成本或指标错位：LoRA 少参数不等于训练步时低；投机解码的 token 批量抵达会让中位指标与尾部体验反向；RAG 与多模态服务都可按阶段拆瓶颈，但前者还要守住检索语义，后者的倍率受归一化延迟和 SLO 定义约束。后训练评估亦有两条独立边界：新题复测不等于识别了旧题污染，验证器输入格式改变也不是模型能力提升。

跨日回执：Seed 英文 Blog 在本窗确有 [POLARIS 技术帖](../_sources/daily-20250716/HANDOFF_AUTHOR_20261122.md#polaris-具名回执)，不重计早发同核；LG [EXAONE 4.0](../_sources/daily-20250716/HANDOFF_AUTHOR_20261122.md#exaone-40-具名回执)确认模型发布日，不以旧链接推技术报告正文当日已公开。两者均未确认本窗有额外可独立采用的机制证据，不增候选。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [7/17 Research 存档](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/openai-research-20250717.html)，可见日期从 7/17 代理发布回到 6/18；7/15 修改时间不当作发布，[7/15 原文](https://openai.com/global-affairs/intellectual-freedom-by-design/)是政策说明 | 已检查 | 仅存档 Research 可见段及定点原文 |
| SRC-ANTHROPIC | [7/16 Research 存档](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/anthropic-research-20250716.html)及[7/15 金融原文](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/anthropic-finance.html)；后者为现有 Claude 与数据接入、合作与产品包装 | 已检查 | 只覆盖可见研究条目及具名消息 |
| SRC-GOOGLE-AI | [DeepMind 7/25 历史出版首页](../_sources/daily-20250716/deepmind-pubs-20250725.html)可见日期跨 7/16 → 7/1；[Google Research 7 月博客](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/google-blog-july.html)已跨窗，[7/17 Publications 原页](../_sources/daily-20250716/google-pubs-20250717.html)可见首 15 条，但学术条目多只给出版年 | 受阻 | 只余 Google Research 学术列表的具体日，不以粗粒度条目或 DeepMind 代证；需项目相关条目的带日原公告或历史日期目录 |
| SRC-META-AI | [FAIR 7/14](../_sources/daily-20250716/meta-fair-20250714.html)、[7/21](../_sources/daily-20250716/meta-fair-20250721.html)两份实际 Research 原页和[7/19 Blog](../_sources/daily-20250716/meta-blog-20250719.html)存档；[官方索引 p5](../_sources/daily-20250716/meta-search-page5.html)为 7/21 合作项目 → 6/27 技术帖，p4 均更晚 | 已检查 | 只签两份 Research 可见部分及官方 Blog/索引的跨窗段，不签 Research 全部论文的逐日公开 |
| SRC-QWEN | [官方博客第 2 页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/qwen-blog-page2.html)，已回读跨过窗口的 7/22 → 6/27、6/26；无当日技术帖 | 已检查 | 不以博客证据推断 GitHub 全仓 |
| SRC-DEEPSEEK | [7/17 官网实际存档](../_sources/daily-20250716/deepseek-home-20250717.html)首页指向 R1-0528；[官方更新完整列表](../_sources/daily-20250716/deepseek-api-updates-index.html)模型技术更新从 8/21 V3.1 跳回 5/28，窗口定点无具名新研究原文 | 已检查 | 签官网可见发布与 API 更新技术段，不代替不可见的全论文索引 |
| SRC-MOONSHOT | [Platform Blog](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/moonshot-blog.html) 7/17 → 7/11；[作者 K2 checkpoint 历史](../_sources/daily-20250716/moonshot-k2-card-history.json)跨 7/14→7/15→7/18，7/15 有 tokenizer 与多轮工具模板修订 | 已检查 | K2 正式发布链通过作者 artifact 原件核证；GitHub Releases API 403，不以它推断全仓无变化 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停；当窗未访问任何混元入口或替代路径 | 受阻 | 仅获明确恢复授权后重开 |
| SRC-ZAI | [Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/zai-research.html)、[发布说明](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/zai-official-notes.html)、[存档](../_sources/daily-20250716/zai-availability.json)不含可定界的目标历史 Research 序列；已定点核 [GLM-4.1V](../_sources/daily-20250716/zai-glm-41v-card.md)和[GLM-4.5](../_sources/daily-20250716/zai-glm-4.5-official-card.md)作者卡，不能替代历史目录 | 受阻 | 需目标日前后能定界的 Research/技术原件，不能由现代 release note 回推零 |
| SRC-BYTEDANCE-SEED | 英文 Blog 正常接口 [p0](../_sources/daily-20250716/seed-blog-en-2025-type2-p0.json) 15 条到 7/15，[p20](../_sources/daily-20250716/seed-blog-en-2025-type2-p20.json) 18 条从 7/14 开始。窗内 Blog 原件 [POLARIS](../_sources/daily-20250716/polaris-seed-20250715.html) 1 项；机构论文补入当窗 arXiv New 的 [MLPO](../_sources/daily-20250716/08960v1.pdf) | 受阻 | 只签 Blog 的实际分页和具名机构论文；[论文目录](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/seed-public-papers.html)与 en/zh API 无目标日可读列表，不能把 Blog 签成论文覆盖；不查 AI for Science |
| SRC-BAIDU-ERNIE | [中文研究实际日期列表](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/ernie-dated-research.html)从 8/14 跳到 6/30，无当日技术帖 | 已检查 | 限官方技术博客明示日期段，不替代 Paddle 全仓 |
| SRC-XIAOMI-MIMO | [MiMo Paper / Blog](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/mimo-research.html)可见的 2025 日期跨过 7/15：9/19 → 6/4；[机构仓首页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/mimo-github.html)不提供历史日期流 | 已检查 | 日期段限官方 Paper / Blog，不以组织首页证明全历史 |
| SRC-MINIMAX | [7/14 M1 官方原研讨](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/minimax-jul14.html)与[原模型卡](../_sources/daily-20250716/minimax-m1-card.md)；[中文技术博客](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/minimax-zh-blog.html)、[Agent 后续技术站](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/minimax-agent-tech.html)、[官方新闻列表](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250716/minimax-news-index.html)及存档定位均未给当窗可界定日序 | 受阻 | 需带日期的模型、Agent 技术列表或正文；不以窗前研讨替当天覆盖 |
| SRC-ARXIV | [7/15 官方 CS 通告存档](../_sources/daily-20250716/arxiv-cs-20250715-wayback.html)，New 796、Cross 108、Replacement 540，共 1,444 个不同 ID；本线主题、版本/撤回信号及当前事件页检查见[交接索引](../_sources/daily-20250716/HANDOFF_AUTHOR_20261122.md#arxiv-窗口与筛选) | 已检查 | 只签约定主题路由和具名处置；不以宽榜签全量证据或全球首发 |
| SRC-OPENREVIEW | 由 Cross 的 2507.09834 触发；[同核 PDF](https://openreview.net/pdf?id=SvrLHOF0V5)可读、论坛验证与 API 403；[ICML 具名海报原件](../_sources/daily-20250716/icml-09834-poster.html)另有确切标题/摘要及窗前 `datePublished`，非 arXiv 提交日 | 受阻 | 仅保留完整首稿公开日期/历史可见性缺口，原件呈现的早稿线索不支持本窗定首发；不绕过验证 |
| SRC-TENSORRT-LLM | EXAONE 4.0 首日模型卡触发；[NVIDIA PR #5696](../_sources/daily-20250716/exaone-trtllm-pr5696.html)合入 2025-07-14 13:28:10 UTC，仍为 7/14 BJT，7/15 官方发布的是 Day-0 支持通知 | 已检查 | 只证主干合入/模型兼容性，不签当日稳定发行、实测吞吐或独立新内核 |
| 表外：[ACM ASPLOS 论文](https://doi.org/10.1145/3676641.3716011) | 只因 2507.10150 触发，核同作者、同题及同一历史输出长度/资源峰值机制；出版社标明 2025-03-30 | 已检查 | 当日只是 arXiv 上榜，未见足以改变处置的新增贡献 |
| 表外：[LG AI Research](https://www.lgresearch.ai/blog/view?seq=576) | 只核 EXAONE 4.0：LG 署名公告可定 7/15 22:00 BJT，HF 初版两资产日期一致；发布日卡链接 LG 托管原报告，首份实际取得 PDF 的存档为 [7/16 BJT](../_sources/daily-20250716/exaone-lg-report-20250716.pdf) | 已检查 | 模型/卡发布已证，7/15 的 PDF 历史可访问性未证，不能用当前 arXiv 链接倒填；不扫 LG 全站 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LoRA Is Slower Than You Think](https://arxiv.org/html/2507.08833v1) | 2025-07-15 | 分开可训练参数量、适配器路径和冻结前缀的反向成本；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#L149) 冻结前缀的反向依赖，独立写后通过 |
| [On Evaluating Performance of LLM Inference Systems](https://arxiv.org/html/2507.09019v1) | 2025-07-15 | 同一投机解码结果在中心指标与尾部流畅性上可相反；3 + 1 + 2 = 6 | 深入完成 | 整合：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#L244) 分清请求/逐 token 与客户端口径，独立写后通过 |
| [HedraRAG](https://arxiv.org/html/2507.09138v1) | 2025-07-15 | 将检索和生成的交替依赖纳入统一资源调度；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-RAG` [Ch76 在线检索](../../../../books/part-07-agent/76-rag.md#online-retrieval-pipeline)细分执行与检索结果提交，独立写后通过 |
| [ElasticMM](https://arxiv.org/html/2507.10069v1) | 2025-07-15 | 解耦模态和执行阶段后，按需求分配并行规模；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 抢占与恢复](../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界)；特定 VLM 配置只作对照 |
| [Reasoning or Memorization?](https://arxiv.org/html/2507.10532v1) | 2025-07-15 | 把错误奖励结论放到新生成的多步题重新测量；3 + 1 + 2 = 6 | 深入完成 | 仅报告：以新题证伪普遍容忍错误奖励，不能诊断原基准污染 |
| [VerifyBench](https://arxiv.org/html/2507.09884v1) | 2025-07-15 | 同答卷配对检验验证器输入与预算敏感性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局限于同批数学答卷、两种输入和两个预算，不批准验证器或下游目标 |
| [wd1: Weighted Policy Optimization for Reasoning in Diffusion Language Models](https://arxiv.org/html/2507.08838v1) | 2025-07-15 | 以组内优势加权当前 log-likelihood 替代比率目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限替代目标，不能迁移为原概率比率或单调更新保证 |
| [DATE-LM](https://arxiv.org/html/2507.09424v1) | 2025-07-15 | 分开三种归因评价，证明没有一种方法在所测三任务上都优；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三种用途的既有方法无统一胜者；保留旧 W28，不重记采用 |
| [Pimba](https://arxiv.org/html/2507.10178v1) | 2025-07-15 | 状态更新与注意力在存内计算上的面积/带宽权衡；2 + 2 + 2 = 6 | 深入完成 | 仅报告：特定 bank/SPU 合用和仿真费用，不是部署对照；冲突峰值不采用 |
| [How to Train a Leader: Hierarchical Reasoning in Multi-Agent LLMs](https://arxiv.org/pdf/2507.08960v1) | 2025-07-15 | 固定队友、只更新领导者，部署时可在独立与协作间切换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定队友训练与独跑对照不隔离团队预算；保现有 Ch82 的单体基线和训练/执行分责 |
| [OpenCodeReasoning-II](https://arxiv.org/html/2507.09075v1) | 2025-07-15 | 区分候选包含正确解与自评可选中正确解，实测后者会随预算饱和；2 + 1 + 2 = 5 | 深入完成 | 仅报告：自评选择的局部反侧；不重计旧资产或改变原 W28 归属 |
| [MLoRQ: Bridging Low-Rank and Quantization for Transformer Compression](https://arxiv.org/html/2507.09616v1) | 2025-07-15 | 层内先筛存储／误差 Pareto 候选，再在总权重预算下联合选择跨层秩与位宽；2 + 1 + 2 = 5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#修正预算要同时绑定-rank位宽与校准顺序) 仅收层内候选与跨层权重预算，实际写后通过 |
| [Correcting the LogQ Correction: Revisiting Sampled Softmax for Large-Scale Retrieval](https://arxiv.org/html/2507.09331v1) | 2025-07-15 | 把必到正例与从提议分布抽到的负例分开，修正 sampled-softmax 梯度近似；3 + 1 + 2 = 6 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实) 仅补必到正例与采样负例的分责，实际写后通过 |
| [Mixture of LoRA Experts with Multi-Modal and Multi-Granularity LLM Generative Error Correction for Accented Speech Recognition](https://arxiv.org/html/2507.09116v1) | 2025-07-15 | 输入级领域路由与层内路由独立阈值化后合并冻结 adapter，区别于顺序粗筛或固定 Top-k；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#从静态-adapter-到输入相关容量与专家) 双路权重合成与任一路空选的界限，独立写后通过 |
| [2507.07586 v2 聚合范围纠错](https://arxiv.org/html/2507.07586v2#S4.SS1) | 2025-07-15 | 重要修订：把实际评估聚合限定在被遮位置；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 离散掩码采样](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验) |
| [FlowSpec v2 吞吐基线重报](https://arxiv.org/html/2507.02620v2#S4.T1) | 2025-07-15 | 重要修订：原部署矩阵重报基线与相对吞吐；不重复评分 | 深入完成 | 仅报告：测量数字变动，不改变 Ch48 采用的状态顺序或作用域 |
| [Kimi K2 Instruct 7/15 tokenizer 与工具模板修订](https://huggingface.co/moonshotai/Kimi-K2-Instruct/commit/d1e2b193ddeae7776463443e7a9aa3c3cdc51003) | 2025-07-15 | 重要修订：模型 checkpoint 的分词接口和多轮工具消息序列化有可见语义变化；不重复评分 | 深入完成 | 仅报告：版本绑定与兼容性事实，不改变原训练机制结论，不采安全保证 |

## 4. 证据与知识整合

### [LoRA Is Slower Than You Think](https://arxiv.org/html/2507.08833v1)

表 1 的 A100、batch 4、长度 512 切片中，GPT2-xl 的 LoRA vs Full-FT 前向 97.73 vs 61.89 ms，反向 124.34 vs 114.92 ms；可训练参数少，不等于这两项延迟低，也不是整轮墙钟。表 2 换成单 A6000、LLaMA2-7B、batch 8、累积 4、长度 512、一轮：LoRA 7:17:01.79、MMLU 52.15；上半网络 PaCA 4:19:17.76 / 47.10，上四分之三 5:15:44.61 / 52.02。冻结前缀仍要前向，且只有前缀无待更新的上游路径时才可少传播梯度；不从不同算法/配置推出等质量、显存或通用提速。主会话实际保存至 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#L149)；为实际书稿只补读 Table 1–3 的图依赖、训练步与整轮质量差额；Avicenna 已独立回读实际写入。

### [On Evaluating Performance of LLM Inference Systems](https://arxiv.org/html/2507.09019v1)

§2 定义 TBT（本报告对应 ITL）为每个后续 token 的间隔，TPOT 是单请求的解码时长 `T_d` 除以论文的 decode token 数 `N_d`。图 3 用 0.25 QPS、ShareGPT4、Llama‑3 70B、4×H100 对比普通 AR 与投机解码：(a) 约 75% 的 token 间隔近零，不是 75% 的请求；(b) 请求 TPOT 的中位约低 1.3 倍、P99 约高 1.16 倍；(c) 所测 prompt size 上 TTFT 也退，左图确实报告 Fluidity Index。图注/§4 未披露 draft 型号、精度、调度与并发配置细节（Not Disclosed）；不能由该切片冻结生产阈值。主会话实际保存至请求生命周期 owner `INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#L244)，取代拟 Ch66，不在评估章重复；按独立反馈，已分开论文内部计时和部署另采的客户端可见时间；Ch42 小修后写后通过。

### [HedraRAG](https://arxiv.org/html/2507.09138v1)

§3–6 把请求 DAG 的 decode 步和检索 cluster 分成可调度工作，在 Faiss 1.9.0 CPU 和 vLLM 0.6.6 GPU 上协调。64 核 EPYC 9534 与 H100 80 GB；图 16 的 1.09–1.77 倍是细粒度、非 batch 检索请求下相对粗粒度执行的搜索延迟，不是端到端；图 18 的部分 GPU 索引为 1.12–1.49 倍，受 CPU 压力与簇命中率制约。还需付索引驻留、检索排队、阶段交接和回归检查；不能用命中/性能替代完整性、新鲜度或相等证据。`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#online-retrieval-pipeline) 已补出可调度粒度及局部结果与最终结果的提交门槛，已通过独立写后。仅为该差额补读 §4.2–4.3；式 (1) 的开销符号与正文不一致，不移植参数式。

### [ElasticMM](https://arxiv.org/html/2507.10069v1)

§3.2–3.3 区分按模态路由与抢占实例扩 prefill；收益项是额外并行，成本项有 KV 搬移和被抢占 decode 的损失。附录分开 encoder→prefill 的视觉表示、prefill→decode 的状态以及弹性调整时的 KV 搬移；论文本身的精确复制约束不等于三段全链路搬移已单独计量或跨节点失败已实测。图 8 是动态/静态变体，图 9 是缓存/异步编码消融。§4.1 input/output latency 分别按输入/输出 token 归一化；吞吐比较使用轻载延迟乘 10 再调系数的 SLO，不是绝对 TTFT。单机 8×A800、vLLM 0.6.6、Qwen2.5-VL-7B 与 Llama 3.2 Vision 11B 的结果不外推到跨节点、音视频或生产阈值。拟核 `INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 的动态实例调整及搬移责任。

### [Reasoning or Memorization?](https://arxiv.org/html/2507.10532v1)

图 1 仅有 MATH-500 个案；§4.2 Table 2 的补全探针才给 MATH-500 与 LiveMathBench 的跨题集对照，但题型和模板也变了，不能定位训练数据来源。§4.3 图 7 的 5 步和 10 步新算术题各用 700 训练、300 验证；正确奖励在所测 Qwen2.5-Math-7B 更稳定，随机/错误奖励表现弱且不稳，反向奖励退化；Llama3.1-8B-Instruct 即使用正确奖励也未超过自己的 Max@16 参照。Max@16 取 16 次最高奖励，不是二元成功的 Pass@16。深入只采这个受控复测：它限制错误奖励有效性的主张，既不识别旧题污染，也不证明任务迁移。仅报告这个受控反例，`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)已要求按错误模式与独立 oracle 切片回归，不改训练规则。

### [VerifyBench](https://arxiv.org/html/2507.09884v1)

只采 §3–4 通用协议及数学对照：数学切片 1,000 题，每题配参答、QwQ-32B 答卷和人工标签；分别测只给答案与给完整回应，分开 8 和 4k 输出 token 预算。可见信息与格式同时变化，无效判决应另报，不能作普通错判或静默排除；错负/错正须分别看：精确率分母是判为正确的答卷，召回率分母是人工标为正确的答卷，不能互换。复用须计人工标注、全部验证推理与重复抽样。离线表不批准下游 RL 收敛或领域安全；不取双用途题例。仅报告为 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)中受测接口和输出预算的一组有限对照。

### [wd1: Weighted Policy Optimization for Reasoning in Diffusion Language Models](https://arxiv.org/html/2507.08838v1)

v1 §2.3、§3.1–3.2/Alg.1：在加权 log-likelihood 中拉高高优势 completion、压低低优势 completion，优化式只要对当前策略做一次似然近似；一般形式仍从旧/参考策略的混合 proposal 采样，作者实验才令参考系数为零。新增负权项改变了理想推导的目标，论文亦未保证其单调性；不是与 PPO/GRPO 等价的比率或同一梯度。§4 Table 1 的 LLaDA-8B-Instruct 在 Sudoku/Countdown 收益大，MATH500 的 256-token 切片与 d1 持平；同数据不等 SFT、梯度步数和最佳 checkpoint 选择同预算。Table 2/B.5 的四张 A100、batch 4、六个 global step 切片，作者平均报 103.50→82.16 秒/global step；10→8 只计似然前向（每 global step 八次内更新），不含 rollout 的 NFE，也不是端到端达到同质量的训练费。拟核唯一 owner `TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) 的替代目标；不回投 wd1++。

### [DATE-LM](https://arxiv.org/html/2507.09424v1)

v1 §3–5 与 E.6/E.8 的三任务没有共同赢家：训练数据选择看选后再训练的任务指标与选择 FLOPs，统一 Gumbel top-k 仍会随温度、阶段变排名，EDU/表示相似等简单基线有竞争力；过滤看含/不含安全对齐样本的 AUPRC（Table 4），混合分布下降与误删安全样本相关，只采用评估边界，不收操作案例；事实归因看标注支持文档的 Recall@50/MRR（Table 5），另以删除后重训核反事实率，不把检索命中或构造性干预等同真实训练因果溯源。保留参考集、排序、筛选、重训练和评分各自成本。拟核 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的任务接口；[旧 W28 年度索引](../../weekly/README.md)已有同 ID 行，但本地无该周正文/精确日期原证。本日只标实证 7/15 New，不移动旧归属、不重复计 Books。

### [Pimba](https://arxiv.org/html/2507.10178v1)

v1 §3.1/Fig.3 的 A100 workload profiling 显示批次变大时每请求状态反复读、更新、写回，即使状态不随序列长而扩张也可由带宽限速；§4/Fig.5 的逐 bank 算术对照显示流水化换面积，§5.1–5.3/Fig.8 改为两个 bank 共用一个 SPU，交叠对不同 bank 的读和写，MX8 的面积/精度取舍只在声明模型与格式成立。§6.1 的系统数字是 Ramulator2 周期级模拟（GPU/NVLink 也建模），面积是 RTL 45nm 综合再缩放到 10nm，不是 Pimba 芯片实测。精确 v1 abs 对 GPU 的生成吞吐上限写 3.2×，v1 HTML 摘要、引言和 §6.2/Fig.12 文字写 4.1×；同段 Fig.13 的另一处 3.2× 是 RetNet 特定 batch 的时延，不是吞吐，不能用来调和。两项上限都不作为正面采用；保留仿真基线精度差、状态搬移、转换及硬件面积边界。拟核 `INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)，只取状态访存、算术面积和 bank 调度的机制，不用后版消除本窗冲突。

### [How to Train a Leader: Hierarchical Reasoning in Multi-Agent LLMs](https://arxiv.org/pdf/2507.08960v1)

v1 §3–4/Fig.3–4：固定提供候选解的队友，只训练共享的 leader，测试可保留队友或独立运行。主配置为 Qwen2.5-7B-Instruct leader、三种冻结队友，BBH/MATH/MMLU；Fig.3 最多 40 次总生成，迭代基线只用末轮投票，是样本数对比而非 token、价格或完整墙钟相同。Fig.4 独跑与普通 GRPO 比对可检验训练分工；Appendix A 换 leader 后并非所有任务最佳，不能由“只训练 leader”省略训练期队友生成、SFT 或部署总成本，也不泛化到有外部副作用的任务。候核唯一 `AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)；第三批准入已过，正文证据待独核。

### [OpenCodeReasoning-II](https://arxiv.org/html/2507.09075v1)

v1 §3、§5.1/Fig.3：OCR-2-32B 的候选覆盖 `Pass@k` 随预算上升，但自评后只交一份的 `Pass@1|select@k` 较早趋平，单次 `Pass@1` 又是不同基准。**212/279（约 75.9%）是中、难题份额，不是全体自评误判率**；不沿用 §5.1 将其写成误判的句子。Table 4 是逐题是否把全部待判生成结果都判对，按所测语言及难度分报；OCR-2-32B 中/难题为 Python 53.9%/17.1%、C++ 44.9%/15.5%，不与 Appendix B 的单解外部评议混读。记录全部候选生成、自评与执行评分成本，不把 oracle 当可交付率、不收操作案例。数据与 279 题 C++ 评测已有 5 月固定卡；当前只取早卡未见的饱和消融，W28 旧条目不动，7/15 只证 arXiv New。拟核 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；第三批准入已过，定点纠错待独核。

### [MLoRQ: Bridging Low-Rank and Quantization for Transformer Compression](https://arxiv.org/html/2507.09616v1)

v1 §4.1–4.2 先用局部重构误差与权重占用去掉层内被支配的候选，再按总权重预算，以单层扰动的全模型输出 SQNR 为代理做跨层整数规划；每层可选直接量化或低秩因子方案，而非先全局决定两种手段各做多少。§4.2 的部分候选还用插值节省代理评估；预算内求解不等于端到端准确率最优。[Fig. 9](https://arxiv.org/html/2507.09616v1#A7.F9) 与附录 I 在 DeiT-B 等效 3-bit 权重占用下比较联合与顺序分配，作者记录顺序法随低秩承担份额增加而落后。这里只采用存储预算下的质量对照；权重估算不是实包或峰值显存，校准、分解、代理评估、搜索，以及因子执行、中间量和格式开销仍须计。Ch49 已分清 rank、位宽和修正开销，候选差额是先筛同层替代再跨层统一分配，而非又写一次“低秩不等于加速”。

### [Correcting the LogQ Correction: Revisiting Sampled Softmax for Large-Scale Retrieval](https://arxiv.org/html/2507.09331v1)

v1 §3.3：对于固定查询与唯一正例，正例确定进入训练项，不能当作来自负例提议分布的一次抽样。将全 softmax 的梯度拆开后，归一化的负例项只用排除当前正例的 `Q'`；正例仍提供分子信号，整项以停止梯度的 `1-Pθ(p|u)` 加权。其概率也从采样估计，自归一化的有限样本比值不保证无偏；作者用批内、均匀或混合负例并丢弃误抽正例，部署前仍须记录 `Q'`、支持集和估计开销。§4.3 Table 1 的混合负例下，Steam 全局时间切分的 Recall@20 从标准 logQ 的 0.1485 到 0.1609，但均匀负例的 0.1768 更高；同配置在 MovieLens-1M 时间切分由 0.2800 降到 0.2792。全局留未来与逐用户 leave-one-out 不混读。Ch76 现有正文管候选人口/标注和多正例目标，此处只补同一候选身份下的采样概率契约，不采用为 RAG 答案质量、普遍召回增益或多正例修正。

### [Mixture of LoRA Experts with Multi-Modal and Multi-Granularity LLM Generative Error Correction for Accented Speech Recognition](https://arxiv.org/html/2507.09116v1)

v1 §III-B–D：冻结的口音模型提供输入级领域先验，层内 router 根据隐状态打分；两路各按该层阈值过滤、再相加，在两路归一化均有定义时，两路都未过阈值的专家权重为零，不是全局先硬筛后交给局部。独立阈值从 `1/N` 初始化不能保证训练后非空；式 (17)–(18) 在某一路空选时分母为零；论文未交代运行时回退，不能从原式直接推出只余基座输出。§V-D [Table V](https://arxiv.org/html/2507.09116v1#S5.T5) 的多口音英语测试 WER：固定 Top-All 3.12%，仅局部 3.07%、仅全局 3.09%、两路共用一个阈值 2.73%、独立阈值 2.49%。这是同消融表的局部质量差额，不把下游多粒度纠错或 ASR 产品指标算给路由。§V-E 的弱全局先验还可反向损害只有层内路由的结果。仍要计领域路由、专家训练与驻留、层内打分、动态批处理及实际执行；非零权重少不证明延迟降低。Ch30 已覆盖序列候选后再选 token 分量等顺序两级路由，当前差额是独立门合并以及任一路空选时的语义。

### [2507.07586 v2 聚合范围纠错](https://arxiv.org/html/2507.07586v2#S4.SS1)

7/15 官方通告将 v2 列为 Replacement；v2 的提交日不是本次公开事件的日期。前次 [07-12 的独核](../_sources/daily-20250712/REVIEW_20261115.md)及 Ch24 已分辨 v1 与 v2：固定干净 token 为 1，独立于取值的遮挡概率为 `b`；全样本平均趋于 `1 - b/2`，只取被遮样本时有有效样本才得到 `1/2`。这区分两种估计目标，不承认 v2 解析主张已修复；两者都不是生成似然。Ch24 正文已用 v1/v2 各自原证覆盖这项反例，本次不改旧首发、不重写 Books；来源注见同章 `SF-2025-ARXIV-2507-07586`。

### [FlowSpec v2 吞吐基线重报](https://arxiv.org/html/2507.02620v2#S4.T1)

7/15 Replacement 的 §4.2 Table 1 改了多行吞吐，不是只改措辞。Vicuna-v1.3 13B、温度 0 的平均吞吐：Naive PP 从 0.98 到 1.33 token/s，FlowSpec 从 1.67 到 2.18 token/s，相对值从 1.70× 到 1.64×；v2 的数字不能与 v1 的分母合并。原 [07-05 记录](../05/README.md)只采用跨 stage 持续验证和全局修剪状态，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)已限定五台 Jetson 的局部实验且不承诺高并发 SLO。没有证据表明相同机制或设计边界被改写；重报原因与重复运行不从表格推断。本次仅报测量事件，不更动 v1 归属或把新倍率加进 Books。

### [Kimi K2 Instruct 7/15 tokenizer 与工具模板修订](https://huggingface.co/moonshotai/Kimi-K2-Instruct/commit/d1e2b193ddeae7776463443e7a9aa3c3cdc51003)

[官方 tokenizer 提交](https://huggingface.co/moonshotai/Kimi-K2-Instruct/commit/02de71ce2c7224c66f300d64f0ba33fa6123b8a3)改变特殊标记的编码接口；[模板提交](https://huggingface.co/moonshotai/Kimi-K2-Instruct/commit/37a95d86572ddbd940d06059c00b138b2098a5dc)改变工具实参序列化及多轮消息分隔。当天模型卡说明修复多轮工具调用；这是可定位的兼容性变化，不是新权重或新的工具编排机制。未做跨后端运行验证，不授任意内容的转义/隔离或回归保证。原 [07-12](../12/README.md) 的 7/11 首发及训练采纳不动，本日只报 checkpoint 版本事件。

## 5. 缺口与下一步


**本窗终态保留项**（以下各项不作为正面证据、不进入 Books，也不支持无遗漏断言）。

- 2507.09834 只确认当日 Cross 及 [ICML 原海报](../_sources/daily-20250716/icml-09834-poster.html)的同核窗前日期标记（`datePublished=2025-05-08`）；该字段与现行可读正文不能单独还原初版 PDF 的历史可见性。隔离，不进表；只在拿到带公开时点的同核原始记录时定点重开。
- POLARIS：原帖对动态难度、分阶段调温、长度外推和 24K→40K 的反例有技术内容，但现有早证已涵盖核心机制与主结果；7/15 的 235B 叙述未证实相同解码、长度或成本预算，不能由比对叙述推新机制。只在取得未重现于早证的具体图表或协议差额时再评本窗增量；6 月材料只留归属线索，不补改旧日。
- 外部隔离：混元须明确恢复许可；Google Research 学术原页需逐日标记，Seed 论文 API 需可读正文/带日索引，Z.ai、MiniMax 需能定界的历史正式目录。Meta 已取得窗前/窗后实际原件，只签可见列表。旧 W28 归属只在取得原日期/正文时核，Pimba 只在说明精确吞吐口径时重开冲突值；均不作为正面证据或全域覆盖断言。
- EXAONE 4.0：模型/卡公开已定界；LG 自托管 PDF 只有窗后现存快照可验，不能把发布时卡片上的链接当成当时可读正文。只在拿到带窗内时点、可验内容的同核 PDF 时定点重开技术报告。

**窗外待办（不属于本窗）：**

- 窗外材料：不迁移其他 Daily 的候选，07-12 仅点查同一纠错家族。旧代码或数据集发布不是新的技术结论。

## 6. 复核

复核者：Avicenna（非作者）；主会话另核首批准入及尾批证据
结论：通过

独立复核重解析历史通告 796 New／108 Cross／540 Replacement，覆盖 17 家族、实际 Books 写后、所有具名强信号排除及普通排除的分层样本；范围和未读项见[最终独立回执](../_sources/daily-20250716/REVIEW_AVICENNA.md#09116-复验与最终语义签收)。从抽检重开三条并逐项收窄，不把抽检称为全量验证。该窗只签证据可读范围，外部缺口按 §5 隔离。终稿另过 V3 结构校验和链接检查；结构校验不替代语义验收。
