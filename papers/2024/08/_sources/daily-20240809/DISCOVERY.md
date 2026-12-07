# 2024-08-09 Daily：来源恢复与筛选

目标：北京时间 `2024-08-08`，仅依当前每日组与实际触发的具名原件。候选论证、处置与验收见[本日正文](../../09/README.md)。

## 原始窗口与停止位置

- [官方 CS 三段原榜重放](https://web.archive.org/web/20240808013120id_/https://arxiv.org/list/cs/new)正文 Thursday, 8 August 2024，261 New / 38 Cross / 217 Replacement，CDX digest `2NZGKVCIFUFUPXVZXPTD2N7BCX45ASAE`。恢复原件 `/private/tmp/asd-julaug24.Wfv7wY/20240808.html`，使用同目录 `browse.rb` 从原榜取 `kind/id/categories/title/abstract`，以 ID 归并同族；三段均到段末，未将超范围原榜逐篇审阅。`New` 和 `Cross` 是公告分组，可能存在不同站点的更早独立公开，按有具体信号的家族再定点判断。
- 检索切片：`CL/LG/AI` 下 language/foundation/transformer、pretraining、fine-tun、DPO、packing、reasoning、test/benchmark；`DC/AR/PL/OS/PF` 下 accelerate/accelerator、kernel、bubble/pipeline、parallel、state/cache、MPC/private inference、scheduling；`CV/RO` 下 VLM、multimodal、vision-language、closed-loop/robot、sim-to-real、diffusion；`IR/MA` 下 retrieval/RAG、memory、tool/agent、repository。相关者读原榜完整题摘，按相邻标题补检 Mamba、MoExtend、NACL、CodexGraph、机器人乒乓球等新名。Replacement 只对有机制、结果、风险披露或早稿信号者查版本；不查暂停的入口/材料，也不以范围外论文数量当缺口。
- [OpenAI 原 RSS](https://openai.com/news/rss.xml)：Structured Outputs `06 Aug 10:00 GMT`、GPT‑4o System Card `08 Aug 00:00 GMT`、SWE-bench Verified `13 Aug 10:00 GMT` 为夹口；`07 Aug 16:00 GMT` 换算北京同窗为商业客户稿，另同窗的董事稿和 webinar 不具研究增量。[原网页](https://openai.com/index/gpt-4o-system-card/)标题日期与 feed 一致，采用官网的发布事件（非后来 arXiv）。[Qwen 原 RSS](https://qwenlm.github.io/blog/index.xml)：Math `08 Aug 00:00 +0800`；Audio `09 Aug 16:18:19 +0800`；原稿只看实际前/后训练和数据污染说明。临时原件同目录 `openai.source`/`qwen.source`。
- [Google Research 八月](https://research.google/blog/2024/08/)最早可见条目为 08-09 HALVA；[DeepMind 论文项](https://deepmind.google/research/publications/107741/)08-07 无时区，View/Download 都跳到 arXiv；该稿 v1 提交 `07 Aug 17:10:55 UTC`（北京时间 08-08），以直接原榜作为具有公开依据的该正文日期，不用索引重发。可见 [FAIR p13](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13) 2024-08-08 密码分析基准是主线外；8 月 10–11 文献排除，不拿 FAIR 索引标题当方法证据。Anthropic 07-31 Circuits 原稿只形成夹口。
- ByteDance Seed 英语论文接口 `article_type=1&publish_year=2024&count=20` 游标 `0→20→40` 返回 19+18+10，响应 52、末页 `has_more=false`；英语技术博客 `0→20` 为 2/0，中文论文同组无子项、博客 `0→20→40` 为 2/0/0。联合 Optimus 从 arXiv 取回，不重复计。DeepSeek、Kimi、Z.ai、Baidu 和 MiniMax 本窗实际可见夹口、公开目录与覆盖状态见正文 §2；共同 `*.source` 原响应仅按本日和项目主题查询。MiMo 第一代为 2025 时关窗。只以这组实际入口为覆盖声明，不查每周组。

## 准入与排除

首批准入围绕 GPT‑4o Card、Optimus、DPO、MoExtend、PackMamba、Marill、视频 RAG、RepoMasterEval、AcTracer、Optimus-1 的具体主张，由独立主线程先核过窄边界。后续再校准 miniCTX、In2Core、Child-Directed Speech、FISTAPruner/QSLAW、Table Tennis、CodexGraph 和视觉细节诊断，分别限定任务、预算、数学假设、外测或可比性。约束：攻防材料只留安全/防御结论与风险披露，不采用步骤、实例或攻击强度论证。所有保留的初发论文以正文链接所示 v1 读核心方法、关键图表与限制；提交时间只用来核版本，不直接作公开时间。原榜内候选当时正文与新闻转述不混合。

| 定点样本 | 处置与理由 |
| --- | --- |
| `2408.03397` HeTraX | Transformer 硬件配合存内计算/热约束可能直接影响架构；官方 ISLPED 日程是较早公开线索，先隔离首公开，不凭缺正文日期替论文入选。见正文 §5。 |
| `2408.03408` LLM 编译 Gemmini、`2408.03349` Tapis | 前者论证通用低层代码翻译原型与 pass rate，定位对象主要是面向普通张量/非深度学习的 accelerator 工作流，未给本项目 LLM kernel/执行的比较新边界；后者调度通用科学工作流，未给模型运行时/状态机制。 |
| `2408.03402` ULLME、`2408.03544` NatLan、`2408.03414` 小模型嵌入分类 | ULLME 的题摘确认多模型启用双向注意力、以生成相关分数辅助嵌入，未从统一框架与 MTEB 汇总建立较新机制边界；NatLan 的多模型翻译式上下文重写仅支持 C-Eval 端点，题摘的“已知但提不出”因果未隔离；逻辑回归的收益来自小样本闭域分类已有读出方式，不支持通用生成模型选择。 |
| `2408.03506` 1.5-Pints、`2408.03541` EXAONE‑3.0 | 前者 v1 §§2–4 是配方、裁剪数据和不同模型/阶段的比较，无法把 MT‑Bench 结果单独归给文本风格/筛选；后者[原厂发布日期标 08-05](https://www.lgresearch.ai/news/view?seq=462)，arXiv 后列不证明基座首次公开，摘要披露双语评测及权重许可但无新增可复用机制。 |
| `2408.03360` PAD、`2408.03733` 二次激活宽网、`2408.03915` 解释复杂度 | PAD 的摘要与实验集中在图像匹配蒸馏，不给 LLM 数据筛选或模型学习的新增可迁移边界；单隐层二次随机模型的独立渐近标度、分布限制改变特定解释问题复杂度均有独立价值，但未建立当前架构/控制面的直接设计决策。 |
| `2408.03533` RecLoRA、`2408.03886` 用户兴趣聚类 | 局限推荐场景，前者的推荐目标/稀疏行为样本与后者的兴趣建立、检索结果未证任意请求/模型运行时的资源、删除或跨用户状态契约。 |
| `2408.03632` Concept Conductor、`2408.03637` TALE、`2408.03855` Transformer 语言观点 | 前两项以特定图片编辑与语义/布局指标验收，已知遮罩、注意力和特征融合应用，不把局部多概念质量上升当生成范式变化；后一项语言学解释以架构类比和已有成功作证，未新增可验证系统命题。 |
| `2408.03400`、`2408.03489`、`2408.03515`、`2408.03554`、`2408.03603` | 相关览题：攻击综述/攻击研究、对模型做安全检测的应用和有实体执行影响的测试，只按公开题摘要旨筛门；不恢复攻击流程、测试构造和实例，不作为 Books 成立依据。META-08-08 密码分析类按相同边界处理。 |
| `2408.03413`、`2408.03508`、`2408.03732`、`2408.03592` | 科学、量子材料、分子与临床任务，当前 AI for Science 暂停。只做分类，不评估实验与流程。 |

## 具名版本和早稿信号

- [RULER v2→v3](https://arxiv.org/html/2404.06654v3)与 [Nemotron v1→v2](https://arxiv.org/html/2406.11704v2)按原榜 Replacement 处理重要修订。独立复核指出 RULER v2 本已有 Table 3 两种样本长度权重、任务和阈值；v3 只以新增模型（表中 10→17）、跨越实测阈值与新的排名敏感对照为增量。Nemotron 只保测试范围/披露边界。两条官页记录 v3/v2 提交 `2024-08-06 21:48:58/22:37:06 UTC`，公告取 08-08 CS 原榜；不对整个家族及发布重新评分。
- [FiCT v1→v2](https://arxiv.org/html/2405.15750v2)：`2024-08-06 22:29:11 UTC` 是 v2 提交，08-08 原榜是公告。v1 §5.1 只有留出自然语料 PPL，v2 Fig. 3 增目标 BLiMP 正反句各自 PPL，模型排序与已存在的留出语料方向相反；§5.2 最小对准确率不从较低的绝对 PPL 推出。仅保新增反侧，不把原始过滤语料方法重算，也不把小规模结果转写为全模型能力。
- [Optimus v1](https://arxiv.org/html/2408.03505v1#S5.SS2.SSS2) 的 3072 卡取 Table 5 与摘要，§5.2.2 正文的 `3172` 与表冲突。5.91/5.87 s 与 4.87 s 的比值减一约 21.4%/20.5%，按原表时长作分母的下降则约 17.6%/17.0%；不沿用正文将约 21% 称迭代时间降幅的说法。
- `2408.03281` StructEval v1/v2 的 article 去标记文本相同 SHA‑256 `b0a5628ec40af61681d65f6d3866318b114e230c2dad092270559c34b45acf84`，不重列已公告稿；`2407.13218` LiNR v2→v3 只加致谢；`2407.15838` MMInstruct v1→v2 仅调整已有训练设置段表达；`2408.00655` SentenceVAE v3→v4 是署名/重排与表述，未改需要重新采用的主结论；`2403.18742` 理解对齐训练动态 v4→v5 的既有对照图/初始化机制延续，主要增加引用、谢辞与影响说明。`2310.05707` Planning Tokens v3→v4 标题与文章精简不等于新机制；既有潜计划 token 和两阶段训练沿用。不为全部 Replacement 建版本栈。
- [NACL 07-31（北京时间）同源 artifact](https://github.com/PaddlePaddle/Research/commit/e29497ecb9e84a70c6874b109de37b8c00040712)有方法说明；[08-05 历史 README](https://github.com/PaddlePaddle/Research/blob/13aabd2bf49f691ad207d203a22ea8396c7892e4/NLP/ACL2024-NACL/README.md)已经链接[同名作者正文](https://chenyilong.cn/assets/nacl.pdf)；当前该 URL 返回 200，Tables 1–3 与 arXiv v1 的对照同（如 20% budget 的 63.8、30.8），`Last-Modified=2026-05-29` 不能回签历史字节。[ACL 论文](https://aclanthology.org/2024.acl-long.428/)会议在 08-11–16，不能否定更早渠道。历史链路不是 PDF 的同期快照；精确恢复条件见正文 §5。
