# 2025-04-15 发现与准入停点

报告窗：北京 2025-04-14；UTC 区间 `[2025-04-13T16:00:00Z, 2025-04-14T16:00:00Z)`。查于 2026-12-02 晚，北京时间。仅本窗，未用 Catchup 或 Weekly。

## 原榜与实际查询

- [arXiv CS 官方 20250414020300 原榜](https://web.archive.org/web/20250414020300id_/https://arxiv.org/list/cs/new)，榜头 Monday, 14 April 2025，New 335 / Cross 51 / Replacement 261。原回放 HTML 1,906,769 bytes，SHA-256 `1ccb44e7d822f9187d58a686662692cf30ba71418cdeb1a7d12b2469eac5dee3`；本轮从同一原始文件重算 hash 并用 DOM 重取榜头、栏位与条目。辅助镜像/推荐不用于候选；榜头日期来自官方内容，不是抓取时间。单篇的 Submitted 字段仅用于版次身份，不作公开日。
- 第一次标题查询在 New/Cross 检查系统与基础模型主题：KV cache、prefill、speculative、serving、MoE、GPU kernel/cluster、all-to-all、training、quantization、token/memory、reasoning/test-time、agent、vision-language/diffusion/generative、benchmark。按 cs.CL/LG/DC/AI 与 CV/RO/AR/PL/OS/PF/IR/MA 作标题线索的分类归口；源是原榜汇总，不把所有 647 项送逐篇队列。实际首批只收下表已读完整摘要的四篇，未把未读摘要或标题命中计入候选。替换栏对 #412 和 Seed 官方目录回指的 #583 做具名差分。

## 首批独立校准

评分顺序 Design Delta + System Reach + Durability。请定点核七项落窗、是否有具名早稿及实际准入增量，兼核两项代表排除；不是正式证据或 Books/全日验收。正式研读等校准；同时继续其他日源。

| 事件 | 原始身份与本窗证据 | 改变的判断与预评分 |
| --- | --- | --- |
| GPT-4.1 API 三模型首次发布 | [原公告](https://openai.com/index/gpt-4-1/) + [官方 RSS](https://openai.com/news/rss.xml) `2025-04-14T10:00:00Z`；公告 Long Context、Vision、Appendix 有任务条件。 | 不只是发布更长参数上限，作者另测长输入不同任务、位置和变体；区分可接收 token、可检索和可理解，2+2+2=6。不收裸榜和训练架构推断。 |
| GLM-4-0414 官方系列发布 | [原项目](https://github.com/zai-org/GLM-4#project-updates)标 04-14，含基础/对话/推理/沉思的训练分支与模型链接；[Z.ai 英文通稿](https://www.prnewswire.com/news-releases/zai-unveils-new-glm-open-source-models-with-world-class-reasoning-performance-302429306.html)标 04-15，独立载体，不把次日稿作首次公开或第一小时证据。 | 同族反馈与任务的分支关系值得比较，不因模型规格或宣称比肩更大模型而收入；2+2+2=6，先核发布版实际证据。 |
| vLLM v0.8.4 正式 GitHub release | [release](https://github.com/vllm-project/vllm/releases/tag/v0.8.4) 原始 `relative-time` 04-14 06:14:20Z，与[PyPI](https://pypi.org/pypi/vllm/0.8.4/json)首上传 04-15 00:30:02.293100Z 分开。 | 重点核 Llama 4 Q/K norm 归约粒度和 NoPE 温度配置缺省；局部 iRoPE 的后端支持单列边界，不当成 NoPE 温度一部分；3+2+2=7，不为同版其余条目重复计数。 |
| ActiveFlow | New #177，[2504.08378v1](https://arxiv.org/abs/2504.08378v1)；新版 9 月，不并入。 | 静态分配无法解决预测遗漏和 DRAM/Flash 读带宽的共同约束；跨层预取、活跃子集自蒸馏、动态内存分配联动，2+3+2=7。 |
| MixDiT | New #186，[2504.08398v1](https://arxiv.org/abs/2504.08398v1)。 | 离群值高精度本身不保证加速；混合 MX 激活和执行端格式转换配合，检验质量/吞吐的共设计边界，2+2+2=6。 |
| Genius | New #306，[2504.08672v1](https://arxiv.org/abs/2504.08672v1)。 | 未来续写估计单步价值，再用优势校准降低估计不一致的更新影响；不同于拿高终分直接训练所有步骤，2+2+2=6。 |
| GigaTok | New #335，[2504.08736v1](https://arxiv.org/abs/2504.08736v1) + [作者发布记录](https://github.com/silentview/gigatok)均支持当日；8 月 v2 不并入。 | 预训练视觉语义约束扩大 latent 时的复杂度，同时检查 tokenizer 重建和下游 AR 生成，避免把前者作后者代理，2+2+2=6。 |

- 代表排除（评测域与归因）：榜 New #28 [Can Reasoning LLMs Enhance Clinical Document Classification? v1](https://arxiv.org/abs/2504.08040v1)，完整摘要是 MIMIC-IV 出院文本 ICD-10 对照，用 cTAKES 和多数投票聚合 8 个不同模型的三次运行；有域内精度/稳定性权衡，但未把推理预算与模型尺寸、身份分离，也未提出新的可迁移推理或评价控制，不收。未借用后续 v2。
- 代表排除（领域应用）：[DolphinGemma 原公告](https://blog.google/innovation-and-ai/products/dolphingemma/)的 JSON-LD `datePublished=2025-04-14T13:00:00+00:00`，当窗北京 21:00；草案不以页面后来的 `dateModified` 作事件。原件核心是将音频 tokenizer 与 Gemma 派生模型应用于海豚发声研究，并讨论在手机现场运行；没有对通用基础模型机制或端侧部署取舍的新受控证据，当前 AI for Science 阶段暂停，明确排除贡献，不是日期受阻。

## 后续具名入口

- #117 Jupiter：早期 accepted 不证明有同一机制的公开正文，现存仓库提交也不早于本窗，限流接口不重试。按原榜绑定 [v1](https://arxiv.org/html/2504.08242v1)，正式证据已落 [必要域](EVIDENCE_2.md#jupiter-v1)；等独立验收而非再查仓库。
- #3 ScreenSpot-Pro：定点实读[作者 01-08 捕获的 01-03 稿](https://web.archive.org/web/20250108125949id_/https://likaixin2000.github.io/papers/ScreenSpot_Pro.pdf) 11,710,619 B、14 页，已含中文指令及 Table 4；[作者 03-14 捕获的 02-25 稿](https://web.archive.org/web/20250314124146id_/https://likaixin2000.github.io/papers/ScreenSpot_Pro.pdf) 11,804,905 B、17 页，已经有 ScreenSeekeR §4.2、主表 48.1 与中文附录。与[当窗 arXiv v1 §4.2/5.3、Table 4、App. A](https://arxiv.org/html/2504.07981v1#S4.SS2)对读，同核心搜索和各列结果，同中文反例；不按当窗摘要换版重报，也不把早期论文标题当唯一证据。
- #318 SWE-PolyBench：原榜 New + [v1 历史](https://arxiv.org/abs/2504.08703v1)给当窗 arXiv 正文；v2 提交 04-14 20:52:04Z 已在次窗，AWS [技术博文](https://aws.amazon.com/blogs/devops/amazon-introduces-swe-polybench-a-multi-lingual-benchmark-for-ai-coding-agents/) 04-23 是另一发布，[作者数据仓](https://huggingface.co/api/datasets/AmazonScience/SWE-PolyBench)建档 04-07 17:50:55Z、不等首次公开，不用后来榜上行的日期早移论文。v1 [§5.2](https://arxiv.org/html/2504.08703v1#S5.SS2)把通过测试和相对参考补丁的文件/CST 位置分开；不是同 Seed Multi-SWE-Bench。作者标准审阅已落[正式证据](EVIDENCE_2.md#swe-polybench-v1)，交独立核身份和范围：位置重合不验证功能正确，也不是因果导航轨迹。
- #310 Seaweed-7B：[v1](https://arxiv.org/abs/2504.08685v1)、项目页历史实页及其技术 PDF 已核为同族；PDF 回放给公开最迟界，不当作精确发布时间。训练约束见[正式证据](EVIDENCE_2.md#seaweed-7b-v1)，项目演示不另计。
- #412 Block Verification 局部差分：[v2](https://arxiv.org/html/2403.10444v2) → [v3](https://arxiv.org/html/2403.10444v3)，原榜 Replacement 和[官方版本史](https://arxiv.org/abs/2403.10444)定位实际本次修订。v3 §§5–6 加单 H100、batch=1 的 Vicuna/Spec-Bench 三温度实证；Appendix D Table 5 加 batch=8、PALM-2-XXS、固定草稿长度下与 SpecTr/SpecInfer 的 wall clock 对照；Appendix C Table 4 的 greedy 变体在作者所测设置不及普通 block verification。已完成[必要证据与 Ch48 对照](EVIDENCE_2.md#block-verification-v3-重要修订)，交独立核实**实质修订**，不重评分、不重审旧主机制。
- #583 VAPO 局部差分：[v2](https://arxiv.org/html/2504.05118v2) → [v3](https://arxiv.org/html/2504.05118v3)，原榜 Replacement，Seed 目录另外回指同 arXiv ID。共对齐主文/摘要 116 个段落、表和方程文本节点，§§2–3、§5 无文字差分，§4 仅改命名；方程、图表内容未见变化。两版正文区别为 value-based/free 与 value-model-based/free 的命名收窄及 §6 的对应措辞（value-model approach → value-model-based approach），无新机制或实证，不重列，等独立抽核此具名排除。
- #577 MCP Safety Audit：[官方版本史](https://arxiv.org/abs/2504.03767)标 v2 “Cleans up the TeX source”。[v1 PDF](https://arxiv.org/pdf/2504.03767v1)实取 7,732,755 B、27 页，[v2 HTML](https://arxiv.org/html/2504.03767v2#S5)实取 144,589 B。定点对读 v1 pp.6–9 与 v2 §§5–7 / Tables 1–2 的防守结论：同一类审计产物、同一批被列的服务器与修复建议，不把模型拒绝当权限系统，这些已见 v1；没有新增独立误报/漏报验收、强制授权或修复后保证。按具名防守范围排除重报，不运行或复写攻击、自动探测流程。

## 后批定点准入与排除

用同一 386 条 New/Cross 标题索引做两轮主题检索：运行时 `KV cache|speculat|prefill|serving|memory|quantiz|GPU|kernel|offload|parallel|batching|inference`；训练、表示与 Agent `RoPE|attention|transformer|distill|reasoning|reinforcement|reward|long horizon|checkpoints|workflow|tool use|SWE|video generation|agent`；并查显式 `MCP` 安全信号。结合既有分类范围，只展开下列可能改变设计或评估的具名原件；Replacement 不转成审阅队列，定点核 #3 的先公开版本、#412/#577/#583 的精确差分。首批七项及日期不变。

| 具名来源 | 拟准入和非作者应核的差额 |
| --- | --- |
| New #7 [SEAL v1](https://arxiv.org/abs/2504.07986v1) | 2+2+2=6，标准；识别推理阶段过多与失败的关系后，实际施行隐藏状态干预，要求分开线性可分、因果干预、生成 token 与整次费用，不接受 “for free”。 |
| New #13 [CDM-QTA v1](https://arxiv.org/html/2504.07998v1#S2) | 2+2+2=6，标准；低位训练与不规则瘦矩阵在可重构训练加速器上共同映射，不是单把权重改低位。绑定 LoRA 微调而非全参、梯度/数值合同和硬件评估方法。 |
| New #57 [Reasoning LLMs as MT / Summarization Evaluators v1](https://arxiv.org/abs/2504.08120v1) | 1+2+2=5，标准；同 o3-mini 推理级差异与不同模型的结果反向，为“加评审思考就变好”提供反例；不把跨模型对比算作推理量的单变量。 |
| New #94 [Harnessing the Unseen v1](https://arxiv.org/html/2504.08202v1#S4) | 2+2+2=6，标准；Hybrid NIAH 用上下文外响应和合成文档片段共同答题，区分已学知识调用与文本检索及两者相互干扰，不将合成题外推为知识溯源保证。 |
| New #117 [Jupiter v1](https://arxiv.org/html/2504.08242v1#S4) | 2+3+2=7，深入；prefill 用序列内分块与设备流水，decode 用生成提纲拆独立回合并结合 speculative 验证，后者不与前者共享语义。公开 [GitHub commits](https://github.com/ysyisyourbrother/Jupiter/commits/main/) 可见两个现存提交最早 2025-11-07；不能把 README 的 accepted 或页面建档线索当正文，API 已限流不重试；以原榜绑定 v1 技术正文。 |
| New #310 [Seaweed-7B v1](https://arxiv.org/html/2504.08685v1#S3) | 2+2+2=6，标准；图/视频混训异构形状与首帧条件处理是可审增量。实取[工程页原始回放](https://web.archive.org/web/20250414025617id_/https://seaweed.video/)与所链[技术报告 PDF 03:01:50Z 回放](https://web.archive.org/web/20250414030150id_/https://seaweed.video/seaweed.pdf)，两者均为北京时间 04-14 上午，精确 v1 同族。不骑跨论文/演示另计。 |
| New #318 [SWE-PolyBench v1](https://arxiv.org/html/2504.08703v1#S5.SS2) | 2+2+2=6，标准；把通过测试与实际修改位置的文件/CST 节点分开评价，不把 gold diff 或参考位置相似当唯一正确补丁、不当导航日志。次数与版次见上。 |
| New #325 [ModernBERT vs DeBERTaV3 v1](https://arxiv.org/abs/2504.08716v1) | 1+2+2=5，标准；共享法语预训练数据后的样本效率与吞吐排名分离，是控制训练数据后的反例，不泛化为 BERT 各架构的普遍顺序。 |
| New #327 [SWAN-GPT v1](https://arxiv.org/html/2504.08719v1#S2) | 2+2+2=6，标准；保全局 NoPE 与局部 SWA-RoPE 的放置和推理期温度两轴；同 token 对照与单针消融分开，不以最大位置代有效容量。 |
| New #329 [DocAgent v1](https://arxiv.org/html/2504.08725v1#S2) | 2+2+2=6，标准；按依赖顺序把刚生成的注释回填给 fwd consumer，入选因有打乱顺序的消融，不是角色更多。核存在性评价、judge 与顺序独立贡献的边界。 |
| New #332 [Steering CLIP's ViT with SAEs v1](https://arxiv.org/abs/2504.08729v1) | 2+2+2=6，标准，只评表征干预和鲁棒性；区分被挑中的有效干预与跨层概念归因，不转述攻击细节。 |
| Meta [ARD 04-14 官方技术卡](https://ai.meta.com/research/publications/autoregressive-distillation-of-diffusion-transformers/) | 官方页直接给日级日期及同条论文下载；以官方技术公开入窗，不把较后的 arXiv v1 提交当窗口。候选 2+2+2=6，核历史 ODE 状态、block-causal 路径与只给前段的成本，并把回归训练和加判别器口径拆开。 |
| #412 [Block Verification v3](https://arxiv.org/html/2403.10444v3#S6.SS2) | 重要修订，不重复评分。单 H100/Vicuna 新对照、batch 8 多草稿反侧与 greedy 变体的跨步差异，分别定点验收。 |

代表排除（待非作者抽核）：#40 [AI Scientist-v2](https://sakana.ai/ai-scientist-first-publication/) 作者 04-07 更新已链接技术报告/开源，且本阶段暂缓 AI for Science，非 04-14 首次；#68 [Compound AI Blueprint](https://arxiv.org/abs/2504.08148v1) 摘要的 stream、registry 和 planner 是架构/HR 示例，未显示比现有计划/数据职责多一条经验证机制；#233 [Task Memory Engine](https://arxiv.org/html/2504.08525v1#S5) §5 六轮表单任务只有结构提示相对线性提示的 174 tokens 差，不验证责任、恢复与一般 DAG；#334 [Context Utilization in Code Intelligence](https://arxiv.org/abs/2504.08734v1) 汇总 146 篇及分类，未给新受控证据。#283 [MCP Mitigation Framework](https://arxiv.org/html/2504.08623v1#S3) 只对读 §III 防守分责与 §V 限制，按既有权限/验证/监控工程建议处理，无新增实证、具体协议弥补或规范更改，不复现攻击。

## 交给非作者

1. [首批七项正式证据](EVIDENCE.md)：不重作已有准入。优先核 vLLM 两版归约轴、NoPE（缺省/显式 false、引擎 32768/32769）和同 tag 的局部分页/后端边界；ActiveFlow 核 Eq.5–7 的暴露补读、Fig.14 内存与 Fig.15 稀疏率的不同分母及 Fig.16(b) 八层消融。Ch50/Ch54 可分别签精确一段 PRE（含两个原段、唯一 marker），再协调唯一写权；实际插入后另签 POST。实读 Ch50 拟位 28/30 行，整章 hash 同原拟案；Ch54 拟位 447/449 行的 Pie 与 flash 窄读，整章 SHA-256 `919a5deb99989649acdc5a2125fef43703abb7afdbbb9bdcc84e3687f5f7c8f6`（文件其它部分有变化），以 PRE 当时盘面为准。作者未写两章。
2. [后批必要证据](EVIDENCE_2.md)：十一篇 New、一项 Meta 官方原件，按其标准/深入范围验身份、机制、对照、限制、Books；Jupiter 重点核 §IV/V 和 Table V 相对于完整 E2E，ARD 重点核官方日级与论文证据分工。另单核 Block Verification v3 的新 Table 2/4/5，其它旧版论证不重读。
3. 具名修订排除核本页 #3 早稿、#577 防守段、#583 实质性；代表排除按来源和理由抽取 #40（先发/阶段范围）、#233（证据薄）、Meta 政策（不披露机制）、MiniMax MCP（已公开实现）。首批 #28 和 DolphinGemma 的真实独立准入回执可继承。不重扫 647 项。
4. [来源停点](SOURCES.md)核恢复后的 Google Research 两首屏/Blog、Meta 日级目录、MiniMax 历史 News 和前版 wheel，以及 Z.ai / Moonshot / ERNIE / 混元明确外部边界；其余按已记实际窗口抽核。作者验证 §3/4 对应 20、两处 PRE 尚未改书。全部独立/实际写后闭合才能签 DAY，不要求无边界地扩大来源和候选。
