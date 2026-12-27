# Daily Research — 2023-04-29

**规范：** V3
**窗口：** 2023-04-28 ～ 2023-04-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:48:00+08:00

## 1. 结论

当窗六项首公开以及两项重要修订已审确版。核心取舍是固定曝光不等于固定训练子集、框架端到端回归检查不等于独立算子测速、减轻梯度抽样噪声不等于消除 Adam/SGD 差异。Ch27、Ch66、Ch28 的独立写后复核及本日整日独立复核均已通过。mPLUG-Owl 有同核心原论文在 04-27 已公开，本窗不重复；另外两项修订只保比较条件实际改变的部分。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)1492 条，转日窗零；[Research 02:45:26Z 实体](https://web.archive.org/web/20230428024526id_/https://openai.com/research)读 20 条去重正文链接，最新 03-17/03-14。 | 已检查 | 限 News 切片及快照首面。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)精确 CDX 两轮 200/空。 | 受阻 | 未恢复同期历史实体。 |
| SRC-GOOGLE-AI | [定日 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-27T16%3A00%3A00Z&published-max=2023-04-28T16%3A00%3A00Z&max-results=50)1 项、04-28 04:24 BJT，按范围排除；DeepMind/Google 论文目录精确档未得。 | 受阻 | Atom 切片完整，不代论文或旧 DeepMind 发布。 |
| SRC-META-AI | 旧 FAIR Publications 精确 CDX 200/空；复尝遇 TLS。 | 受阻 | 同期研究原档未恢复。 |
| SRC-QWEN | [官方项目](https://qwenlm.github.io/)精确 CDX 首轮 200/空。 | 受阻 | 缺具名历史正文。 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/)精确 CDX 首轮 200/空。 | 受阻 | 缺可读历史原件。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)精确 CDX 首轮 200/空。 | 受阻 | 不由无捕获断言机构活动。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查。 | 受阻 | 只在用户明确解除后重开。 |
| SRC-ZAI | [ChatGLM-6B 主支](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-27T16%3A00%3A00Z&until=2023-04-28T15%3A59%3A59Z&per_page=100)当窗三个补丁：演示截断、GIF、版本 pin；核 [HF 旧 revision](https://huggingface.co/api/models/THUDM/chatglm-6b/revision/v0.1.0) 04-19 原记录。 | 受阻 | 仅主支与具名模型版本，旧 Research 当窗原件未恢复。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)论文 US/CN 为 11/0、博客 US/CN 为 0/0，均无续页；原 PublishDate 裁本窗无项。 | 已检查 | 限可见目录。 |
| SRC-BAIDU-ERNIE | [ERNIE develop 定日 REST](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-27T16%3A00%3A00Z&until=2023-04-28T15%3A59%3A59Z&per_page=100)复尝 200/空；旧技术博客 CDX 未恢复。 | 受阻 | 缺博客原件或带日期具名报告。 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 原披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首代公开在 2025-04。 | 不适用 | 仅指 MiMo。 |
| SRC-MINIMAX | 技术博客精确 CDX 首轮 200/空，复尝 TLS。 | 受阻 | 欠当窗模型或系统原件。 |
| SRC-ARXIV | [04-28 03:02:19Z 原榜](https://web.archive.org/web/20230428030219id_/https://arxiv.org/list/cs/new)，New 284/Cross 48/Replacements 185；12 类的训练、推理、检索、评价和生成主题，v1 精确登记作旁证、具名比修订和早稿。 | 已检查 | 517 为原始主位置，非逐篇审阅。 |
| 表外：[mPLUG-Owl](https://github.com/X-PLUG/mPLUG-Owl) | 本窗 arXiv 触发；定点核 [04-27 作者链接补丁](https://github.com/X-PLUG/mPLUG-Owl/commit/0fc7f0942f23866346b76fec7d81bbc62ceae566.patch)及该链接的同核心 PDF。 | 已检查 | 仅该材料家族，不判断机构其他项目。 |
| 表外：[DataComp 项目站](https://www.datacomp.ai/) | [当窗 09:32:19Z 回放](https://web.archive.org/web/20230428093219id_/https://www.datacomp.ai/)实见规则和同一论文链接；配对作者仓确版与早期数据仓上传记录。 | 已检查 | 仅材料家族；不以数据提交或网站捕获时刻推论文/数据首公开时刻。 |

[当日真实归档、原件、限制和代表排除](../_sources/daily-20230429/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DataComp](https://arxiv.org/abs/2304.14108v1) | 2023-04-28 | 固定池/训练曝光预算与共用 harness 以比较筛选；3+3+3=9 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)，已通过[独立 POST](../_sources/daily-20230429/BOOKS_POST_TWO_INDEPENDENT.md)。 |
| [TorchBench](https://arxiv.org/abs/2304.14226v1) | 2023-04-28 | 完整模型路径找框架回退、nightly 后定点定位；2+3+2=7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#软件性能优化还要按输入验收)，已通过[独立 POST](../_sources/daily-20230429/BOOKS_POST_TWO_INDEPENDENT.md)。 |
| [Noise Is Not the Main Factor](https://arxiv.org/abs/2304.13960v1) | 2023-04-28 | 接近全批、关闭 dropout 的训练比较反驳抽样噪声为必要条件；3+2+3=8 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量)，已通过[独立 POST](../_sources/daily-20230429/BOOKS_POST_ADAM_INDEPENDENT.md)。 |
| [q2d](https://arxiv.org/abs/2304.14318v1) | 2023-04-28 |从问题造对话以监督下一检索 query，区分造回复和造检索动作；2+2+2=6 | 标准完成 | 仅报告：固定训练数据比较和多跳迁移切片，不作用户自然度、真值或端到端回答保证。 |
| [AmbiEnt](https://arxiv.org/abs/2304.14399v1) | 2023-04-28 | 多种真实可接受解释改变单标签 NLI 的误差定义；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已承载独立多解审校、群体参考及原标签/具体解释分开。 |
| [LameR](https://arxiv.org/abs/2304.14233v1) | 2023-04-28 | 初检候选影响生成扩展的域与语义，扩展再交相同词法检索器；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#词面扩展要说明发生在文档侧查询侧还是用户建议侧)区分初检、扩展及独立文档真值。 |
| [GrIPS v2](https://arxiv.org/abs/2203.07281v2) | 2023-04-28 | 增加有梯度可用的可选比较及更多模型；重要修订，不重复评分 | 深入完成 | 仅报告：提示搜索范围和训练资源不等价，保本版对照次序。 |
| [Pixelated Sheep v2](https://arxiv.org/abs/2301.12050v2) | 2023-04-28 | 真增加人工正确抽象世界图作有界 oracle；重要修订，不重复评分 | 深入完成 | 仅报告：模拟环境的目标先验和探索结果，未形成新的通用动力学或可达保证。 |

## 4. 证据与知识整合

### [DataComp](https://arxiv.org/abs/2304.14108v1)

v1 §§3.1/3.4：Filtering 固定 CommonPool、各档 OpenCLIP 预训模型/优化器和样本被见总次数，允许选择多少数据进子集；BYOD 可换源，结论不等同固定源。Table 3 的 small 同看 12.8M 次样本，CLIP 30% 子集 3.8M、38 项均值 0.172，叠 image filtering 1.4M 均值反降到 0.144。large 档同看 1.28B，组合 0.527、仅 CLIP 0.520，但该档是不同的 ViT-B/16 和算量；比较筛选方法要看复用和遗漏，而非仅看模型总体 ImageNet 倍率。模型/计算/池在跨档改变，选数/去重/数据许可费用未统包，不将最大档及跨来源结果写成筛选唯一因果。

### [TorchBench](https://arxiv.org/abs/2304.14226v1)

[PyTorch 2022 issue](https://github.com/pytorch/pytorch/issues/93767)已讨论既有 harness；本窗 v1 §§3–4 的增量是模型组合路径对定位与 CI 的证据。84 workloads，CPU/CPU+GPU 各做训练/推理、记录时间与内存；夜版超过 7% 触发报告，再在当日提交间二分，避免 >70 commits/日全部跑满。Table 4 列七例，冗余检查在 soft actor critic 约 11% 退步，另有 cuBLAS workspace 未回收的实际报告；跟单核性能不同。§4.1 的 1.34× 是有非平凡训练加速的 41/84 子集，重复 20 次并非全量平均，没验证现代硬件同收益。夜版会漏瞬时退化，二分不是非单调历史或不稳定测量的证明。这里只做防御性回归诊断，不复现漏洞。

### [Noise Is Not the Main Factor](https://arxiv.org/abs/2304.13960v1)

v1 §§2–4 的 PTB、WikiText-2 与 SQuAD 小规模比较按训练 loss 网格选常数步长，随 batch 放大抽样噪声下降；附录 B.4 关 dropout 后，受测文本全批差距仍存在，带动量的 sign 追近 Adam，小 batch 却可差于 SGD。全批用约 99.5% 以上数据/梯度累计；WikiText-2 在 Fig.3 接近步数截点也非相同（例如 320 对 815），更不是同计算，ResNet18 的 BatchNorm 分块梯度不是真全批。保文本训练目标与图像反侧，不否定随机噪声作用、不把方向猜想签为唯一机制或对大模型系统净速/泛化的事实。[Ch28](../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量)已在 batch 与优化器步数的预算段落后补反例，已通过[实际独立 POST](../_sources/daily-20230429/BOOKS_POST_ADAM_INDEPENDENT.md)。

### [q2d](https://arxiv.org/abs/2304.14318v1)

v1 §§2–5 由已有检索问题构造多轮对话，再让训练模型从对话重写/生成下一次搜索 query；逆向问题相似度用于筛查，未让生成答自动升级成金标。QReCC NQ 同 T5 和同尺寸，Table 1 人工→全合成的 ROUGE-1 recall 88.1→83.3，检索 R@10 68.5→61.5；仅把人写结构中的答案替换为生成内容，§5.2 仍有 86.6 的 ROUGE-1，不能把这组与全合成入口混读。Table 2 Bamboogle 的 T5 QReCC→T5 MuSiQue 检索 R@10 37→54，变的是训练数据支持和任务匹配。造数 API、过滤、搜索与最终回答均另计；不是人工标注无价值、自然问答真实性或端到端等成本证明。

### [AmbiEnt](https://arxiv.org/abs/2304.14399v1)

v1 §§2–5 由 37 名语言学学生参与注释，每样本两套后由作者聚合验证；1,645 例（100 dev），包括构造和生成后审核样本。§3 单标签时 Fleiss κ 0.12，显式改写消歧后 0.67；人对真解释可接受为 96.7%，干扰也有 46.7%，保留对照局限。Table 4 GPT-4 的生成改写人判 32%，识别题四模板平均 63% 但全都答对仅 2.5%；人群 89.7% 来自另一阶段的选择与复核联合定义，不能当同格式生成准确率。高一致不意谓列尽真实歧义；标注费用、群体和模板敏感性仍需另验。

### [LameR](https://arxiv.org/abs/2304.14233v1)

v1 §§3–4 先初检再将少量候选交给生成模型，多个生成答案加回原查询，用同类词法检索器第二次全文匹配。Table 4 在 DL19 的 M=1/5/10/20 时 nDCG@10 64.7/65.7/67.1/68.3；与作为 M=0 的 HyDE 比并非完全同检索表示，Recall@1k 从 88.0 到 M=1 的 87.0 也非全指标单调。Table 5 三到四到五份生成收益趋饱和，默认四份的正文与表标示有差异，不将单一 N 值写成最优配方。初检噪声、输入 tokens/生成和二次检索全付费；生成扩展不作为原始事实证据。

### [GrIPS v2](https://arxiv.org/abs/2203.07281v2)

相比 [v1 §5](https://arxiv.org/html/2203.07281v1#S5)，[v2 §5.3/Table 4 和 §5.5/Table 6](https://arxiv.org/html/2203.07281v2#S5.SS3)实际补入八个 N-I 分类任务中可用梯度的替代法和其他模型。GPT-2 XL 的测试准确率：greedy GrIPS 53.68、adapter 55.08、直接微调 55.88；beam=5 56.50 与 greedy 搜索预算不同。80:20 score set 折法使部分数据可比但有梯度法测试不读相同指令，亦未控制搜索调用与微调开销。只保模型、评价和预算差异，不宣传所有黑盒搜索都胜参数训练。

### [Pixelated Sheep v2](https://arxiv.org/abs/2301.12050v2)

[v2 Appendix C/Fig. 8](https://arxiv.org/html/2301.12050v2#A3)相对 [v1](https://arxiv.org/html/2301.12050v1)加第四个人工正确抽象先验的 oracle 运行；同 Minecraft 探索设定中比某些受测预测图更早发现 glass 并解锁后续玻璃瓶（其余方法未到）。展示的是真值抽象先验质量能改变可见探索端点，不等受测模型拥有该知识或完整地图，亦不能从单一图论证开放环境因果、达成率或任意规划成本；实际执行探索与 surrogate 仍分开。

代表性排除：mPLUG-Owl 早出同核心，LaMini-LM 缺配平的机制反例；DIN-SQL/Dater 改版没有可采复测增量，理论个案只记适用条件变化；ChatGLM 演示超过 40 个 history 元素时保 20 的预处理修复不同于模型上下文或 KV 管理，不把它当显存实测。见[原始记录](../_sources/daily-20230429/DISCOVERY.md)。

## 5. 缺口与下一步

- 本窗无可执行待办。[三项独立 PRE](../_sources/daily-20230429/BOOKS_PRE_INDEPENDENT.md)、[Ch27、Ch66 实际 POST](../_sources/daily-20230429/BOOKS_POST_TWO_INDEPENDENT.md)与 [Ch28 实际 POST](../_sources/daily-20230429/BOOKS_POST_ADAM_INDEPENDENT.md)均已通过，写入位置已释放。
- **本窗终态保留项：** §2 具名机构日档未恢复或复尝遇 TLS，只隔离受影响入口，不用于正面证据、Books 或无遗漏断言；可读当天目录、具名官方发布或版本化正文出现才定点重开。Hunyuan 仅用户明确解除暂停后定点重开。

## 6. 复核

复核者：主协调（非本日报作者及书稿写入者）

结论：通过

[整日独立回执](../_sources/daily-20230429/FINAL_INDEPENDENT.md)覆盖原榜限定主题与停止点、六项精确 v1、两项确版修订、早出和其他代表性排除，并读回 Ch27、Ch66、Ch28 的实际书稿和 §5 的隔离边界。不把原榜或未恢复目录当作无遗漏的依据。V3 报告校验通过。
