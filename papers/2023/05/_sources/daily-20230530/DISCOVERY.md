# 2023-05-30 日报首批准入与作者停点

## arXiv 原始公告

- 本窗北京 05-29 即 UTC `[2023-05-28T16:00:00Z, 2023-05-29T16:00:00Z)`。[日期 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230529&to=20230529&filter=statuscode%3A200&output=json&fl=timestamp,digest)后的两份真实 [01:02:51](https://web.archive.org/web/20230529010251id_/https://arxiv.org/list/cs/new)、[15:30:18](https://web.archive.org/web/20230529153018id_/http://arxiv.org/list/cs/new) UTC 原实体均 `announced Mon, 29 May 23`，两页有序 ID 同一序列，唯一 759，一页 1–759/759、上限 2000。New 1–421，Cross 422–471，Replace 472–759，原响应相同为 1,466,678 字节及 SHA-256 `9227bd79ce17c323ea27a505bfa810b9e00e8660e53f050da84e715eee976248`。节日推测不覆盖实际 dateline。
- [DataCite 定日检索](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-28T16%3A00%3A00Z%20TO%202023-05-29T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)共享原缓存 923 项 4 页，仅用于分类与恢复；其中若干 `2305.118xx` 可在早期 New 见，不能凭登记字段重复归窗。继续区分 Cross、Replace、同时列公告与隔日注册，而不是拿注册顶替当天活动。
- 本窗覆盖主题：CL/LG/AI 的语言模型结构、训练、生成与 Agent；DC/AR/PL/OS/PF 的压缩、编译、推理计划；CV/RO 的通用视觉与多模态动作；IR/MA 的索引、支持证据及协作。当前读过下列确版标题和全摘要，按实际增量进入首批，整榜未筛成逐篇队列。

## 首批独立准入请求

| 原榜及确版 | 机制/证据增量与下一步 | 初拟评分与唯一 owner |
| --- | --- | --- |
| #418 [Large Language Models as Tool Makers](https://arxiv.org/abs/2305.17126v1) | 给定善意小任务，昂贵制作阶段和廉价复用阶段可分开，工具正确性未必能从模型后续使用证明；核已验工具/样本、真实命中率与摊销界。仅核无副作用的普通算法例。 | 3+2+2=7；`AGENT-TOOL-CALLING` Ch78。 |
| #216 [AlignScore](https://arxiv.org/abs/2305.16739v1) | 将多种 supervised 对齐任务统一为小型独立文本 scorer，比较跨语料一致性与专用评价器；注意事实支持和事实真伪不是一件事。 | 2+2+2=6；`PLATFORM-EVALUATION-SYSTEM` Ch66。 |
| #232 [Backpack Language Models](https://arxiv.org/abs/2305.16765v1) | 将无上下文 sense vectors 和上下文系数分离，保留可编辑读出作为结构契约；核 170M 对照、词向量任务和可控 intervention 不能外推所有知识编辑。 | 3+2+2=7；`MODEL-EMBEDDING` Ch12。 |
| #203 [A Closer Look at In-Context Learning under Distribution Shifts](https://arxiv.org/abs/2305.16704v1) | 在位移强度上比较 Transformer、简单 set-MLP 与 OLS，拆 ICL 能发生和重分布后保持两件事，限合成线性回归。 | 2+2+2=6；`WORLDVIEW-WHY-MODELS-LEARN` Ch4。 |
| #273 [Randomized Positional Encodings](https://arxiv.org/abs/2305.16843v1) | 把较长位置支持在训练期用有序随机子集显式纳入，比较更长位置外推的失效；保持相同文本信息量后核适用任务。 | 3+2+2=7；`MODEL-POSITION-ENCODING` Ch13。 |
| #44 [DPOK](https://arxiv.org/abs/2305.16381v1) | 对扩散采样轨迹做 online policy gradient 与 KL 约束，区分输出筛选、离线模仿和真正在线训练；核 reward 与人类评价、离开基础图像分布及训练成本。 | 3+2+2=7；`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24。不是语言模型 DPO。 |
| #382 [A Mechanism for Sample-Efficient In-Context Learning for Sparse Retrieval Tasks](https://arxiv.org/abs/2305.17040v1) | 把能识别分隔符、稀疏任务拟合和读出组合为可实现的构造并给样本假设；不同于声称现实 LLM 内部必跑该算法。 | 2+2+2=6；`WORLDVIEW-WHY-MODELS-LEARN` Ch4。 |
| #25 [PandaGPT](https://arxiv.org/abs/2305.16355v1) | 共享嵌入空间可在只接入图文监督时转到其他模态输入，核 demo 选择、版本及实际泛化对照，不能以拍样证明通用音视推理。 | 2+2+2=6；`MULTIMODAL-REPRESENTATION` Ch23。 |
| #101 [On the Tool Manipulation Capability of Open-source LLMs](https://arxiv.org/abs/2305.16504v1) | 把开源模型的调用 schema 错误与语义选择分开，比较生成式训练数据、prompt 和演示检索；保任务人口、每工具人工投入和非副作用工具的范围。 | 2+2+2=6；`AGENT-TOOL-CALLING` Ch78。 |
| #322 [Few-shot Fine-tuning vs. In-context Learning](https://arxiv.org/abs/2305.16938v1) | 同底座、样本、规模的反事实改写「微调天然不如 ICL 外推」解释；先核数据任务、训练/提示费用和两个路径的目标。 | 3+2+2=7；`TRAIN-SFT` Ch29。 |
| #336 [MixCE](https://arxiv.org/abs/2305.16958v1) | 把前向 CE 与反向 CE 结合的目标改动研究覆盖度/逼真度，不是启发式后处理；需核模型或数据分布代理的实现，不能认估计目标等于真正人类评价。 | 2+2+2=6；`TRAIN-PRETRAINING` Ch28。 |
| #178 [AdaPlanner](https://arxiv.org/abs/2305.16653v1) | 计划内纠错与越界重规划分支保留环境反馈，比较状态轨迹和演示量，而不是有计划即有可靠执行；限普通 ALFWorld/MiniWoB。 | 2+2+2=6；`AGENT-PLANNING` Ch79。 |
| #399 [Learning and Leveraging Verifiers](https://arxiv.org/abs/2305.17077v1) | 保前置条件作为独立动作适用性判断；剪枝器和多采样共同改结果，须分开验证有效性、覆盖和余预算。 | 2+2+2=6；`AGENT-PLANNING` Ch79。 |

首批拟排/保留：#270 [ChatGPT on ubiquitous software engineering tasks](https://arxiv.org/abs/2305.16837v1)摘要是 15 类用例的初步观察，暂无受控工程方法差额；#19 Prompt Evolution 需定位 classifier score 是目标优化还是独立评价，未凭图片例做准入；#21 `2305.16349v1` 为边界排除，不进一步审读限定部分或记入候选。`2305.11841v1` 定点去重：早先北京 05-22 的实际公告 New #315，见 [05-23 当日已验收记录](../../23/README.md#4-证据与知识整合)，不因本窗批量注册再计；其他与本窗有关的 118xx 信号仍按具体身份和事件分离。

## InferLLM 的具名兼容性事件

- [官方 PR #22](https://github.com/MegEngine/InferLLM/pull/22)原 `createdTime=2023-05-29T07:55:21Z`、`mergedTime=2023-05-29T08:49:45Z`，换算北京 15:55/16:49 同窗。此是由前日观察的第三方工具线索触发的定点代码阅读，不启动每周例行扫描。
- [确版 166b02a](https://github.com/MegEngine/InferLLM/commit/166b02ad2fd6ebf9119cad2f87a845e557ceb190)的 [父版](https://raw.githubusercontent.com/MegEngine/InferLLM/166b02ad2fd6ebf9119cad2f87a845e557ceb190%5E/src/kern/optimized/x86/optimized_x86.h) 和 [当前版](https://raw.githubusercontent.com/MegEngine/InferLLM/166b02ad2fd6ebf9119cad2f87a845e557ceb190/src/kern/optimized/x86/optimized_x86.h)只在 int32 向 float 的两段 SIMD 向量拼接处加预处理器分支（另加文件末行换行）。原非 GCC 或 Intel 路径保留，特定 GCC 分支用低半 cast 和插入高半后再转换，拼接的 lane 顺序不变；不另改变 scale 和 accumulate。PR 处理该 intrinsic 拼接的构建兼容性，不给定通用 GCC 失败范围、执行性能或复现结论。作者建议作代表排除：未改变部署接口或已有的系统选择，仅限特定编译分支，等独立校准；不可用 `fix` 标签代替实际比较。

## 机构恢复

- [Google Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-28T16%3A00%3A00Z&published-max=2023-05-29T16%3A00%3A00Z&max-results=50)当窗 0；[OpenAI News RSS](https://openai.com/news/rss.xml) 1492 个 `item`，带时区 `pubDate` 筛得 0；[Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-28T00:00:00&before=2023-05-30T23:59:59&per_page=100&_fields=link,date,date_gmt,title) 1 条 Spark 产品新闻 `date_gmt=2023-05-30T12:41:22Z`，明确窗外，缺同期 FAIR 出版目录。
- 2026-12-25 北京约 11:58 的 CDX 复取，采用 `matchType=exact&from=20230528160000&to=20230529155959&filter=statuscode:200&output=json&fl=timestamp,original,digest`，八个 URL 的 HTTP 200 均是 `[]`。例：[Anthropic Research 原窗 CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20230528160000&to=20230529155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest)；其余 `url` 为 `research.google/pubs/`、`www.deepmind.com/blog`、`ai.meta.com/research/`、`qwenlm.github.io/`、`www.deepseek.com/`、`platform.kimi.com/blog`、`www.minimax.io/blog`。仅列精确目录缺口，不将 CDX 空当作文章级零。
- GitHub 日期页原先 429，本轮两个 200 的 HTML 与严格 UTC 时段 API 已恢复，见 [§2](../../30/README.md#2-来源覆盖)。ChatGLM 邻日日期组两项 `2023-05-28T11:57:42.000+08:00`、`11:57:00.000+08:00` 均早于本窗；ERNIE `develop` 嵌入 `commitGroups=[]`。两个 API 都是 `[]`，只限现分支。Seed 当窗 `PublishDate` 在 2023 年目录四组零，原响应总数 11/0/0/0、均 `has_more=false`。
- DataCite 重读 `20230529.datacite.json.gz` 的 `registered_beijing_day=2023-05-29` 和查询本身，实得 `total=data.length=unique DOI 923`，四页；登记原时刻最小 `2023-05-29T00:55:59Z`、最大 `14:53:53Z`，471 个唯一可与原榜 ID 机械相交（不代表所有相交都有新事件）。Bulk 记录不是独立 DOI 的 `relationships.client` 证据；不套用其它日期的元数据总数。

## 版本续点

原榜 Replace 给当前事件日期，精确 `abs` 版本史只给版本身份，不把上传日视为公告日。已取 8 对原 PDF。已纳入 B2T #511 v1→v2、NPM #587 v1→v2、Self-Instruct #608 v1→v2、ZeroQuant-V2 #660 v2→v3、Abstractors #666 v1→v2 的实质差额，[证据与 Books 处置](../../30/README.md#4-证据与知识整合)已写。Abstractors v1 §4.4 的机制/符号抗噪与 v2 Fig.2e/f 的新扰动实证分账；实际读了双图，未摘未标出的精确点值。

- #687 Plan-and-Solve [v2](https://arxiv.org/pdf/2305.04091v2)→[v3](https://arxiv.org/pdf/2305.04091v3)：抽取并对看两个阶段的提示职责、§4 主要定量和附录；§5.2 展开相关工作，措辞和案例编辑不构成新的规划条件。Tables 3/4 的 PS+ 主结果分别仍 71.9/65.4 和 75.2/99.6，表项编号因增列而移动；不把参考引用、展示案例当新对照。
- #717 Glot500 [v1](https://arxiv.org/pdf/2305.12182v1)→[v2](https://arxiv.org/pdf/2305.12182v2)：两版保留相同 XLM-R-B 继续预训练策略、401K 词表及语言脚本层级切片。Table 4 头/尾分类、检索、NER/POS 的结果不变；总 PPPL 11.64→11.6，roundtrip 若干项精度缩为一位；Table 5 头/尾胜负计数 37/420 与 69/8 未变。没有发现足以重计的结果或机制差额。
- #744 TS-DDPM [v1](https://arxiv.org/pdf/2305.15583v1)→[v2](https://arxiv.org/pdf/2305.15583v2)抽取正文只在通讯方式、版本印记不同，两版 §6、Table 1/2、采样及对比口径不变，不重计。
- #507、542、590、593、597、605、623、639、646、693、696、708、738 已定位版本记录但未闭实质差额。其余当窗按主线题摘筛选，不以这一列表当全集。

## 第二批原榜题摘

已读当窗 New/Cross 的 12 个具名原版全题摘。下列九个是作者拟准入，需要定点确版证据和独立校准；不按摘要自认结果已经成立。

| 原榜与精确身份 | 可核的增量和边界 | 初拟唯一 owner |
| --- | --- | --- |
| #13 [Segmented Recurrent Transformer](https://arxiv.org/abs/2305.16340v1) | 段内显式注意力以外用递归承载跨段 K/V 组合，需同窗口、同骨干和全注意力三方，分清摘要指标与计算估算、递归更新的串行成本。 | `MODEL-LONG-CONTEXT` Ch22 |
| #43 [Scan and Snap](https://arxiv.org/abs/2305.16380v1) | 小模型的注意力训练动态不是 winner-takes-all，训练快慢不同的两层可产生停在 token 组合的转折；限定无位置编码、长序列和读出学得更快的前提，检验真实数据只支持哪部分。 | `WORLDVIEW-WHY-MODELS-LEARN` Ch4 |
| #48 [Are Diffusion Models Vision-And-Language Reasoners?](https://arxiv.org/abs/2305.16397v1) | 用生成去噪接口给图文匹配打分，把关系/组合测试与图像质量分开；须核同题负例、额外去噪预算、反退子任务，不推广为任意视觉推理。 | `MULTIMODAL-REPRESENTATION` Ch23 |
| #147 [Bridging the Domain Gaps in Context Representations for k-Nearest Neighbor Machine Translation](https://arxiv.org/abs/2305.16599v1) | 修正跨域 datastore key 而非重新训练整个翻译模型，以原表示约束和新域配对共同选表示；核是否给了真实新域查询、重建库费用和同库检索上下游差额。 | `AGENT-RAG` Ch76 |
| #288 [CombLM](https://arxiv.org/abs/2305.16876v1) | 不更新黑盒权重而在概率接口混合小域模型和大模型；要确认同词表/目标分布可见性、校准人口、两路请求代价，不能宣传普通文本 API 即可。 | `MODEL-SAMPLING` Ch20 |
| #305 [Generalizing Adam To Manifolds](https://arxiv.org/abs/2305.16901v1) | 在全局切空间坐标共享 Adam 更新同时保持 Transformer 的正交约束；核与朴素投影/无约束不同目标及计时的可比性，不以局部运算推全训练加速。 | `TRAIN-PRETRAINING` Ch28 |
| #340 [Accelerating Diffusion Models for Inverse Problems through Shortcut Sampling](https://arxiv.org/abs/2305.16965v1) | 以测量约束估计中间状态后起采，不是单减迭代；核反演与回投影完整 NFE/费用，限良性图像修复和配平质量。 | `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 |
| #362 [Zero-shot Visual Question Answering with Language Model Feedback](https://arxiv.org/abs/2305.17006v1) | 用答案预测器的选择和反馈去训练更有用的图像文字，而不把文字自动当图像真值；核 caption 底座、任务监督的可见性、两阶段对照和遗漏视觉属性。 | `MULTIMODAL-REPRESENTATION` Ch23 |
| #377 [On the Computational Power of Decoder-Only Transformer Language Models](https://arxiv.org/abs/2305.17026v1) | 拟只审有限上下文、精度等现实边界与作者形式架构之间的差异；Turing 完备是计算模型的表达范围，不是训练可达、有限上下文可用或能力证明。 | `MODEL-DECODER-ONLY` Ch18 |

同批代表未列候选：#4 [Semantic Composition in Visually Grounded Language Models](https://arxiv.org/abs/2305.16328v1)是合并多个子项目的 thesis 摘要，待具名贡献的同根去重，不能把合篇当五个新事件；#145 [Neural Architecture Search for Parameter-Efficient Fine-tuning](https://arxiv.org/abs/2305.16597v1)摘要足以看出结构化/非结构化剪枝用于 PET 搜索，但未给同参数与搜索费用的可比性，保留定点读取的疑问而不把 GLUE 提升当已准入；Cross #440 [Tree-Based Diffusion Schrödinger Bridge](https://arxiv.org/abs/2305.16557v1)提出树代价的多边缘传输求解及插值/贝叶斯合并，题摘无训练或运行基础模型的设计差额，按本窗主题不入选，不追此前公开日。#19 classifier score 是否自证的旧问题仍待定点判定。

恢复顺序：首批及第二批新稿、InferLLM 代表排除等待非作者准入；作者可独立推进其余普通题摘及上述 Replace。五项重要修订已有报告证据和初步 Books 判断。整日报尚未验收。
