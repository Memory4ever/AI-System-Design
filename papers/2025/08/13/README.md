# Daily Research — 2025-08-13

**规范：** V3
**窗口：** 2025-08-12 ～ 2025-08-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T15:14:24+08:00

## 1. 结论

恢复 08-12 官方 CS 公告原页：922 New、78 Cross、567 Replacement，合计 1,567 个不同 ID。11 项已过非作者准入及作者标准审阅：原 6 项沿用，后批新增 06533、06753、06974、07375、07675。Books 合计 3 项已有覆盖、5 项仅报告、3 项整合且实际 POST 已通过；独立日级验收通过。外部保留项与旧家族修订不计入正选。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index 8/9](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/openai-before.html)、[8/18](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/openai-after.html) 的可见 GPT‑5/安全说明卡归 8/7；对照 [Model Release Notes](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/openai-model-release-notes.html)及 [ChatGPT Help 历史原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/openai-notes-after.html) | 已检查 | 限 Research 可见切片。Help 的 8/12 手动选档/配额是产品说明，不是新的模型技术披露；该存档只界定 8/13 07:13 UTC 已可见，不声称已定位其 BJT 首时分；SEO 编辑时点不当研究新稿 |
| SRC-ANTHROPIC | [8/12 Research 原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/anthropic-window.html)和[当窗安全说明实际存档](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/anthropic-post-window.html)；后者 8/12 15:15:52 UTC 已可读 | 已检查 | 确认是分层防护公开说明；只取策略、评估、运行监测与人工复核的分工，不采操作或把流程介绍当新防护效果 |
| SRC-GOOGLE-AI | [官方 2025-08 月博客](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/google-research-2025-08-blog.html) 8/14 → 8/12 AMIE → 8/7；[AMIE](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/google-amie-oversight.html)引用[七月正文](https://arxiv.org/abs/2507.15743v1)。学术原件：[DeepMind 8/8](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/deepmind-before.html)、[8/21](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/deepmind-after.html)；[Google Research 8/8](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/google-pubs-before.html)、[8/20](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/google-pubs-after.html)及[年份查询原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/google-pubs-year2025.html) | 受阻 | AMIE 同核不重计；公开年度筛选未给 BJT 逐日序列，缺日期化学术列表或具名首发证据 |
| SRC-META-AI | [8/11 Blog 原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/meta-blog-before.html)、[8/13 FAIR 原件](../_sources/daily-20250813/meta-fair-after.html)及 [Meta EAGLE 官方作品页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/meta-llama-spec.html)标 8/12 | 已检查 | `08192` 同一作品，不双计；Blog/FAIR 只签各自可见切片，不替发表全历史 |
| SRC-QWEN | [官方旧 Blog](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/qwen-home.html)可见 Qwen-Image Edit 8/19 → Qwen-Image 8/4 | 已检查 | 只签官网日期跨窗段，不替全仓的普通提交 |
| SRC-DEEPSEEK | [8/12 官方主页原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/deepseek-window.html)可见 R1 横幅和研究导航，[官方 API 更新](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/deepseek-api.html)为 8/21 → 5/28 | 已检查 | 只签实际首页与 API 段，旧横幅不作为本窗发布 |
| SRC-MOONSHOT | [官方 Blog](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/moonshot-blog.html)日期序为 8/22 K2 提速 → 8/1 K2 高速版 | 已检查 | 仅日期博客可见段；独立具名 checkpoint 变更才另开 |
| SRC-TENCENT-HUNYUAN | 用户完全暂停；未请求任何入口或替代渠道 | 受阻 | 仅在明确解除限制后重开 |
| SRC-ZAI | [Research 存档定位](../_sources/daily-20250813/zai-research-availability.json)仅到 2026；定点恢复 [GLM‑4.5V 窗前作者仓快照](../_sources/daily-20250813/zai-glm45v-aug11-repo.md)、[当日模型卡差分](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/zai-glm45v-hf-aug12-commit.html)及[所链固定 PDF](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/zai-glm45v-aug11-report.pdf) | 受阻 | 8/12 BF16 卡换论文链接，所链报告与仓内 8/11 公告同快照，不重计首发；学术历史列表仍缺，不由浮动链接回推技术报告版本 |
| SRC-BYTEDANCE-SEED | 英文 Blog [2025 p0](../_sources/daily-20250813/seed-type2-p0.json) 8/14 → 8/1；[8/17 官方论文目录存档](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/seed-pubs-20250817.html) 首屏从 8/13 M3-Agent 到 8/4 Seed Diffusion。8/14 [VeOmni 博客](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/seed-veomni-20250814.html)回链[已归属 8/5 的报告](../06/README.md#L653) | 已检查 | 限英文 Blog 和历史论文列表可见切片，均跨窗无当日条目；不把现代无条目的接口或未来博客当当日首发 |
| SRC-BAIDU-ERNIE | 中文 Blog 旧入口转到现代站，从[官网 Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/ernie-official-research.html)实际日期卡确认 ERNIE 4.5 技术报告 8/14 → 开源发布 6/30 | 已检查 | 限官方可见技术区间；[旧中文 Blog 历史定位](../_sources/daily-20250813/ernie-blog-availability.json)仅到 6/30，不替全仓 |
| SRC-XIAOMI-MIMO | [官方 Paper / Blog](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/mimo-research.html) MiMo-Audio 9/19 → MiMo-VL 6/4 | 已检查 | 只签日期化官网作品列表，不从目录推全仓 |
| SRC-MINIMAX | [英文 News 正常接口第 6 页](../_sources/daily-20250813/minimax-news-en-p6.json)可见 8/22 → 8/11 → 8/5；[8/11 原帖](../_sources/daily-20250813/minimax-agent-challenge-20250811.html)为活动，[Speech 2.5 官方原帖](../_sources/daily-20250813/minimax-speech25-20250807.html)为 8/7。技术索引另见 [Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/minimax-research.html)和 [Agent Tech](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/minimax-agent-tech.html) | 受阻 | 已查 News 跨窗切片；它不含全部技术博客或产品公告，Research/Agent Tech 历史日序仍缺，不记全域无命中 |
| SRC-ARXIV | [08-12 官方 CS 公告原件](../_sources/daily-20250813/arxiv-cs-20250812-official.html) 922 New、78 Cross、567 Replacement；[三栏停止范围](../_sources/daily-20250813/HANDOFF_AUTHOR_20261123.md#原榜停止范围与后批) | 已检查 | 作者已处理具名后批及有界的三栏目标主题；既有版本隔离原样保留，正文、后批及重要修订已独立复核。按主线分类路由，不替代各分类独立历史列表。不作全榜逐篇、无限召回或 Catchup 声明 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [BrowseComp-Plus](https://arxiv.org/abs/2508.06600v1) | 2025-08-12 | 固定语料、人工支持文档和难负例，拆开检索器与研究 Agent 的评估；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 的语料冻结及阶段归因](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因) |
| [Train It and Forget It](https://arxiv.org/abs/2508.06621v1) | 2025-08-12 | 保训练词表但替换推理的分段选择，测试 merge list 是否为模型运行必需；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单 checkpoint 的任务兼容性取舍，不能形成通用替换准则 |
| [Kairos](https://arxiv.org/abs/2508.06948v1) | 2025-08-12 | 在共享 LLM 池内分开工作流感知的请求优先级与显存感知的实例选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 的任务排序与实际 KV 状态分责](../../../../books/part-05-inference-system/56-inference-scheduling.md#agent-serving-把调度单位从单次-query-扩展为-conversation-与-task-dag) |
| [Efficient Speculative Decoding for Llama at Scale](https://arxiv.org/abs/2508.08192v1) | 2025-08-12 | 分开 EAGLE 训练、树注意力和多轮 GPU 执行，在批量场景看端到端收益；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 的按批决策、图驻留和全费验收](../../../../books/part-05-inference-system/48-speculative-decoding.md#L652) |
| [Grouped Speculative Decoding for Autoregressive Image Generation](https://arxiv.org/abs/2508.07747v1) | 2025-08-12 | 目标模型按上下文分组验证图像 token，以修改验收契约换速度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前图像工作点不新增可迁移的验收规则 |
| [Iterative refinement, not training objective, makes HuBERT behave differently from wav2vec 2.0](https://arxiv.org/abs/2508.08110v1) | 2025-08-12 | 同骨架分离损失与伪标签迭代实验，观察末层语言/说话人 CCA；2 + 1 + 2 = 5 | 标准完成 | 仅报告：标签来源与簇数一起变，仅为局部表征证据 |
| [The Art of Breaking Words: Rethinking Multilingual Tokenizer Design](https://arxiv.org/abs/2508.06533v1) | 2025-08-12 | 固定分词配置及语料量，以逐语种切分缺口反馈下一轮采样；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11 采样反馈](../../../../books/part-02-model/11-tokenizer.md#L359)，实际 POST 通过 |
| [Pushing the Envelope of LLM Inference on AI-PC](https://arxiv.org/abs/2508.06753v1) | 2025-08-12 | 按 CPU 矩阵指令排布低位权重，使解包直接喂给向量乘加；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch44 已有消费者布局与端到端验收；本项是受限 CPU 实例 |
| [Rethinking 1-bit Optimization Leveraging Pre-trained Large Language Models](https://arxiv.org/abs/2508.06974v1) | 2025-08-12 | 从浮点 checkpoint 改用近线性到近符号的软变换，并让反向跟随同一变换；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 前后向过渡](../../../../books/part-04-training-system/28-pretraining.md#L687)，实际 POST 通过 |
| [Think Before You Talk: Enhancing Meaningful Dialogue Generation in Full-Duplex Speech Language Models with Planning-Inspired Text Guidance](https://arxiv.org/abs/2508.07375v1) | 2025-08-12 | 从回合首块插入文本指导，与逐音素时间对齐式交错对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线续段只支持指定表示和评价，不能形成新的全双工服务结论 |
| [Semantic Caching for Low-Cost LLM Serving: From Offline Learning to Online Adaptation](https://arxiv.org/abs/2508.07675v1) | 2025-08-12 | 同时处理代答失配、部分可观测的重算费用及替换后重填；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 观测与重填](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L213)，实际 POST 通过 |

## 4. 证据与知识整合

### [BrowseComp-Plus](https://arxiv.org/abs/2508.06600v1)

[精确 v1 §3–4、Tables 1–3](../_sources/daily-20250813/06600v1.html)从 BrowseComp 原 1,266 题得到可标注的 830 题和去重后 100,195 文档；找不到支撑或抓不到所引文档会筛掉题目。证据文档可提供中间线索，gold 文档直接或隐含给最终答案，不以字符串出现为定义。同 GPT-5 Agent、固定语料，Table 1 换 BM25 为 Qwen3-Embed-8B，按 GPT-4.1 judge 的答案正确率 55.90%→70.12%，每题平均检索调用 23.23→21.74。Table 2 固定完整问题作检索查询，Table 3 单列引用质量；答案、调用、召回和引用分母应分开。标注与语料快照需维护，不外推至全部原题或开放网。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因)已写冻结语料/查询和保留检索、组装、生成各阶段收据；双层标注是此基准的具体协议，不断言所有检索库必须如此。

### [Train It and Forget It](https://arxiv.org/abs/2508.06621v1)

[精确 v1 §2.3、§3.1/3.3、Tables 2–3](https://arxiv.org/pdf/2508.06621v1)固定 Qwen-2-7B-Instruct 与 BPE 全词表，只改提示输入的 token 分段，不重训练模型，也不保 token 序列。相对标准分段，左到右替代的 ARC 指标 0.869→0.903，开放生成 MAUVE 0.904→0.985；但 WMT 捷英 COMET 0.685→0.633，两种替代编码在所测开放生成提示均不同于标准且 perplexity 更高。仅支持被测模型/任务的兼容性有条件成立；改切分后应另测 token 预算和质量，不能签同输出、同延迟或隐私保证。[Ch11 的分词路径](../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事)已有同文本不等同模型输入的理由；单模型对照不能支持常规替换 merge 列表，故仅报告，不采提取、攻击或复现。

### [Kairos](https://arxiv.org/abs/2508.06948v1)

[精确 v1 §4–7、Figs. 14–18](../_sources/daily-20250813/06948v1.html)用依赖与历史剩余执行时延分布排队，派发另按未来 0.5 秒槽估算实例显存，容量不合则保留排队；不是拿最短单请求选最快工作流。四张 A40 的单应用实验相对拓扑感知 Ayo，P90 降 13.4%–20.2%，但分母是整次程序响应时间除以生成 token 数，不是任务完成秒数或单请求 TPOT。线性工作流上 Ayo 的优先级已接近，剩余收益主要出自放置；Fig. 18 两种消融分开，§7.7 另报排序约 3.6 ms、时间槽计算约 4.1 ms。[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#agent-serving-把调度单位从单次-query-扩展为-conversation-与-task-dag)已写应用级成本、队列优先级与实际 KV 驻留分责；0.5 秒是作者控制参数，不用该单一设置改长期调度机制。

### [Efficient Speculative Decoding for Llama at Scale](https://arxiv.org/abs/2508.08192v1)

[精确 v1 §3、Figs. 11、21、26](../_sources/daily-20250813/08192v1.html)在批次选静态树，用树掩码一次验证候选，共同承担 draft、验证、采样和接受后 KV/隐藏状态回退。完整 CUDA Graph 覆盖 draft 与验证的模型执行，压启动开销但牺牲形状灵活性。Fig. 21 的拓扑对比在 H100、batch=1 下计每 token 时延，不按每次接受数定最优；Fig. 26 中 Llama3.1 8B 较大批加速更强，Maverick 较大批加速减弱。Maverick 8 张 H100 单请求约 4 ms/token 和生产大批 1.4–2.0 倍各属不同人口；不把汇总归于单一 kernel，也不外推到引导解码或其它后端。[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#L652)已写按实批选择策略、capture 与常驻开销、用完整时间验证，本文的相反趋势是实例而非第二套执行机制。

### [Grouped Speculative Decoding for Autoregressive Image Generation](https://arxiv.org/abs/2508.07747v1)

[精确 v1 §4–5、Tables 1–2](../_sources/daily-20250813/07747v1.html#S4)：Lumina-mGPT 7B、768×768、非 greedy；分别汇总同组 token 的 target 与 draft 概率作验收，不另训练。MS-COCO 上 SJD 为 55.26 秒、1058.6 NFE、FID 30.78，GSD G=10 为 33.79 秒、701.35 NFE、FID 33.12，低延迟伴随 FID 反退。Parti 消融另表只报 NFE/CLIP：静态嵌入有较小 NFE 下降，draft 分组损失 CLIP，均不能从这张表推出秒级收益。[原表对照](../_sources/daily-20250813/AUTHOR_EVIDENCE_20261123.md#07747-gsd)只支撑有限工作点，不签原 token 分布或任意模型等质量；[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#L257)已有修改采样契约后同策略、速度和质量验收要求。

### [Iterative refinement, not training objective, makes HuBERT behave differently from wav2vec 2.0](https://arxiv.org/abs/2508.08110v1)

[精确 v1 §4–5](../_sources/daily-20250813/08110v1.html#S4)和[固定 Fig. 1 原图](../_sources/daily-20250813/08110v1-fig1.png)：同 HuBERT-base 做两种损失与一、二轮交叉对照，每轮新初始化、各 250k 更新；wav2vec 2.0 的 500k 更新只控制累计步数，不控制架构或 FLOPs。在 LibriSpeech dev-clean 上，两种损失下第二轮末层词/音素 CCA 都较一轮高、说话人较低；第三轮词继续增、音素无明显再增。首轮 MFCC 100 簇变为前轮隐层 500 簇，不能把重聚类与重新训练的效果单独归于簇数或标签来源。CCA 不是最终 ASR 或隐私指标，聚类与额外训练需付费；只作表征对照，不改 Books。

### [The Art of Breaking Words: Rethinking Multilingual Tokenizer Design](https://arxiv.org/abs/2508.06533v1)

[v1 §3.4、§4.3 与 Tables 5–6](../_sources/daily-20250813/06533v1.html#S3.SS4)：固定 128K BPE、总训练字符量与 code/math 增补，按语种实测每词 token 相对固定参照的缺口调整下轮采样，平滑混入旧份额；20 轮各完整训练 tokenizer。四语种先导里把本轮最优值当移动参照反而过度压低了高效语种份额。相对 UniMix，Table 5 的 Malayalam 2.83→2.60、Punjabi 1.50→1.61，宏平均均为 1.97；Table 6 报平均 perplexity 103.39→104.28，不能把本文“总体最低”写成该对照事实。每词单位不是跨语种同语义长度，固定单轮数据也不等固定总探索成本。[Ch11](../../../../books/part-02-model/11-tokenizer.md#L359)保留训练曝光与评估权重分责，只补从实际切分观测到下轮采样的反馈、重拟合成本与逐语种反侧。

### [Pushing the Envelope of LLM Inference on AI-PC](https://arxiv.org/abs/2508.06753v1)

[v1 §III-B/C、§IV-C](../_sources/daily-20250813/06753v1.html#S3.SS2) 的 INT2 权重按消费顺序离线打包，寄存器内扩到 INT8，配 INT8 激活直接进入 AVX2 VNNI 乘加和 INT32 累加；否则节约的权重读流量可能花在解包、重排和低吞吐算术上。[Fig. 8](../_sources/daily-20250813/06753v1-fig8.svg) 的 Arrow Lake、batch=1、128 输出 token 下，2-bit PyTorch-TPP 相对 bitnet.cpp 1.58-bit 的 1B/8B 分别为作者报告的 2.2×/1.7×；基线选测试过的最佳核配置，但格式和运行时都变了。Falcon3/Llama3 的该低位测例用 dummy 权重，MobileLLM 有实际 QAT；两类吞吐均不证明与 BF16 等质量，也不把跨模型 CPU/A100 比较当同模型实验。计入激活量化、解包、线程调度和全链后再选。仅报告：[Ch44](../../../../books/part-05-inference-system/44-decode.md#端侧融合必须围绕真实-tile--dataflow-contract)已有打包布局按真实算子消费者约束及完整 decode 验收，保此具体 CPU 对照，不为 VNNI 专开通用规则。

### [Rethinking 1-bit Optimization Leveraging Pre-trained Large Language Models](https://arxiv.org/abs/2508.06974v1)

[v1 §3.2–3.4、§4.3/Tables 4–5](../_sources/daily-20250813/06974v1.html#S3.SS2)：用归一化 tanh 让预训练浮点权重的前向由近线性逐渐接近符号函数，后向使用同一软变换的导数，不是从首轮硬符号配直通梯度；推理再导出硬符号和尺度。保 binary-aware 初始化与固定分析尺度加可训练补偿，不能把全配方归因于一项。Table 4 的 SmolLM 135M 平均零样本准确率，直接 1-bit 为 41.0、IR-Net 41.1、BinaryLLM 42.3，原 FP16 49.1；Table 5 的 Pythia 尺度实验是另一人口。位宽不含 embedding/head，预训练和适配、尺度及真实内核分账；不签无损、免训练或端上加速。[Ch28](../../../../books/part-04-training-system/28-pretraining.md#L687)按离散逐级降位与连续软变换分开，只补训练前后向共同过渡及部署另行导出。

### [Think Before You Talk: Enhancing Meaningful Dialogue Generation in Full-Duplex Speech Language Models with Planning-Inspired Text Guidance](https://arxiv.org/abs/2508.07375v1)

[v1 §3.1–3.2、§4.1–4.2](../_sources/daily-20250813/07375v1.html#S3.SS2)：先离线切回合，从助手回合首个声学块开始交错插入文本块，双通道每五个 12.5 Hz 音频 token 为一块（400 ms），不是等整回合文本完毕才生成全部音频。用同 GLM-4-Voice/Fisher 训练的 Moshi 时间对齐式对照，而非与原版 Moshi 混比。30 秒提示加 90 秒续段；Table 3 的转录 GPT-4o 总体分从 Moshi TS 1.84 到文本/音频损失权重 2:1 的 TurnGuide 2.54，不把同时变化的损失权重归于插入位置。Table 4 另计提示与续段 turn-taking 的相关，不等真实打断响应、首包、成品音质或人评；切回合、ASR、双通道采样和附加文字均付费。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4155)已有文字领先与实际播放/取消分责；只报告本次离线对照。

### [Semantic Caching for Low-Cost LLM Serving: From Offline Learning to Online Adaptation](https://arxiv.org/abs/2508.07675v1)

[v1 §§II、IV–VI](../_sources/daily-20250813/07675v1.html#S2)：在有限查询集，全部到达可计数，只有请求真的送给 LLM 才观察该次生成成本；近邻回答的向量距离是失配代理，不是业务正确性。离线用选择性日志和保守成本估计，在线为获得反馈会付重算费，并按反馈阶段更新，给新缓存项生成回答另付重填。比较的是固定近似最优 cache 的 regret，不是随流量变化的生产最优。[官方 v1 Fig. 2](https://arxiv.org/html/2508.07675v1#S6.F2) 基于 20 个合成查询、均匀到达、长度加噪成本、10 个种子；离线两变体最终 gap 接近，在线 CLCB-SC-LS 平均切换 15.5 次，CLCB-SC 为 29.2 次，前者 regret 曲线接近但略高。图中运行时间不是 LLM 服务墙钟。[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L213)仅在作者的成本模型中分开重算才可观测的生成成本与重填费用，不改版本、授权或业务质量门。

## 5. 缺口与下一步

- 本窗终态保留项与正选隔离，不用于正面证据，不进入 Books，不支持无遗漏断言或质量保证；以下为定点重开条件。
- 状态隔离：08204 保留榜单 New 的历史事实，因正式撤回及作者说明的归一化熵关键错误排除，不作为任何正面证据或 Books 输入。07227 的 [v2](../_sources/daily-20250813/07227v2-abs.html) 撤回指向 §III 数据；v1/v3 必要文字对照未定位哪组数据被改，故不采 v1 §III 的数字或依赖它的命题，v3 不倒填。07976 只保窗前同核线索，不移动日期或计正选。另有 07252（v2 指向不同的 §V）、07629（作者 8/11 早披露线索）、06526（窗前 Workshop/压缩库披露）、07970（原榜明示旧 ID 重合）和 06978（DOI 已有七月出版线索）均隔离。07227/07252 仅在获得明确涉及该节的原作者勘误和可核的当窗数据时重开；其余仅有独立确认的当窗机制或发布差额才重开，见[交接](../_sources/daily-20250813/HANDOFF_AUTHOR_20261123.md#第二组筛选与重要版本)。
- 重要版本（仅报告，不重复评分）：2502.19918v4 的实测与 v3 的 token proxy 不可作跨版加速对比。同 GPT-4o-mini，原图的 Meta-Reasoner/ToT/zero-shot 为 43.8/64.1/4.2 秒（Game of 24）及 18.6/27.1/1.9 秒（TheoremQA）；没有同题等质量/等调用预算控制，图中也无 o1-preview 或 Reflexion，详见[成对核验](../_sources/daily-20250813/HANDOFF_AUTHOR_20261123.md#第二组筛选与重要版本)。同栏 2501.05179v5 新增跨帧预算、2502.14617v2 新增负载与队列对照、2504.14051v4 新增多 token 近似和 FLOPs 账，均保留旧家族，不当新机制首发重算。
- 撤回与勘误：2411.12703v3 明示 Table 2 及其相关结论失效；2505.24407v3 为未完稿撤回；2506.00964v2 的 Table 2 在精确版本间不变，官方只说明 Fig.3 已对齐表格。后者图文件无法直取，本次只保纠错状态，不引用图值、操作或防御有效性。证据及精确重开条件见[交接](../_sources/daily-20250813/HANDOFF_AUTHOR_20261123.md#继续执行)。
- 外部缺口：Google 学术日期列表、Z.ai Research 历史列表、MiniMax Research/Agent Tech 历史日序仍不足；只保已证的具名或跨窗切片，不视为零命中。OpenAI 未定位的产品时间不触发研究候选；Seed 只签跨窗论文列表首屏。重开条件见[机构回执](../_sources/daily-20250813/AUTHOR_EVIDENCE_20261123.md#机构补查)。
- 独立隔离：混元完全不访问；平台拒绝不绕过，安全只保非操作性防御或纯测量，不取攻击、危险生物或暴力复现。

## 6. 复核

复核者：主会话独立复核（非 08-13 作者，未写三处书稿段落）
结论：通过

三项整合的深入审阅仅覆盖 Books 实际采用的命题、对照、反侧和邻段，不改变原评分，不延伸到无关实验或附件。

非作者[准入与状态回查](../_sources/daily-20250813/INDEPENDENT_ENTRY_20261123.md)保持原范围；后批五项及三处 Books [必要证据/PRE](../_sources/daily-20250813/INDEPENDENT_BOOKS_PRE_20261123.md)已过。三处实际正文及相邻边界均获 [POST](../_sources/daily-20250813/INDEPENDENT_BOOKS_POST_20261123.md)，故 §3 计整合。未决版本按 §5 隔离。逐项处置、重要状态信号、分层抽检与来源范围见[实际整日报验收](../_sources/daily-20250813/INDEPENDENT_DAY_20261123.md)。
