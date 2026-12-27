# Daily Research — 2023-06-15

**规范：** V3
**窗口：** 2023-06-14 ～ 2023-06-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T20:51:10+08:00

## 1. 结论

恢复了北京时间 06-14 公告的 `cs/new` 原榜，四份实际回放的 520 个条目顺序一致；另隔离了窗内回放但属于早一公告批的 1,022 条。520 是原榜唯一 ID 数，不是相关论文数，也不表示同期专题榜均已恢复。两批实读覆盖原 10 个家族：9 个保留（6 个标准、3 个深入），#406 原日期保留为排除记录，不计本日新贡献。SqueezeLLM 的校准质量与稀疏路径延迟必须分开读：分离重输出行优于同稀疏量的标准 CSR，但仍慢于纯 dense。#37 的匹配负控已融入 Ch8，其余不改书；当窗可执行工作已验收，外部缺档单列。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | `Research` 两份当窗归档的 20 张文章卡片同序；旧 Blog 两份回放亦 21 个文章路径同序，函数调用居第 2。官方 RSS 日期筛出零条，但旧版函数调用公告在 17:10:39Z 已可读取，[官方发布帖](https://x.com/OpenAI/status/1668668732347129856)为 17:16:42Z，两者均属北京时间 06-14。 | 已检查 | 只确定这次公开公告所属日，不把 RSS 的 07:00Z 或最早档案捕获当作后台原始上线钟。 |
| SRC-ANTHROPIC | 同期 Research/News 精确路径 CDX 无 200；两份当窗官方首页各有 38 个链接实例，抽取文章叶均只同一条 `/index/` 链；[官方 News 历史目录](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)含 58 个有日期条目，06-13 与 06-29 间无本窗条目。 | 受阻 | 首页路由和后取 News 都不替代同期 Research 清单。 |
| SRC-GOOGLE-AI | 旧 DeepMind 两次当窗首页取出的 18 个研究/博客路径同序；Google Research 两次当窗首页的 10 个论文卡同序。另核 [6 月博客目录](https://research.google/blog/2023/06/)及 06-14 室内 NeRF，保留固定轨迹视频的部署取舍，不列新学习机制。 | 受阻 | 当前和旧 Publications 精确路径当窗无 200；首页和博客不能覆盖独立论文目录。 |
| SRC-META-AI | 旧 FAIR 根入口五次当窗回放，第一份 7 条文章链接，其后四份同序 8 条。官方 I-JEPA 开放公告在北京时间 06-14，排除为新架构；原论文早于本窗。 | 受阻 | 旧/现行独立 Publications 目录与旧 Blog 不可同期重放；不从首页文章样本推全量。 |
| SRC-QWEN | Qwen 博客精确 CDX 当窗无 200；`QwenLM/Qwen` 与 `QwenLM/Qwen-VL` 的 GitHub 指定窗口提交查询均零。 | 受阻 | 只排除这两个仓库的默认分支命中；缺同期研究目录或具名技术原件。 |
| SRC-DEEPSEEK | 官方 Research 精确 CDX 当窗无 200；`DeepSeek-Coder` 与 `DeepSeek-LLM` GitHub 指定窗口提交查询均零。 | 受阻 | 不能由仓库零命中推断当窗全组无发表。 |
| SRC-MOONSHOT | Kimi Blog 精确入口当窗 CDX 无 200，现行入口提取最早日期为 2024-05-29；官方 GitHub 当时已创建的两个最早可见仓库默认分支指定窗口提交均为零。 | 受阻 | 后设产品目录不复原早期机构技术发布；以同期 dated 目录或精确作者原件重开。 |
| SRC-TENCENT-HUNYUAN | 延续已暂停的日级槽，未访问入口、未启动替代检索。 | 受阻 | 仅获授权恢复后才定点查当窗。 |
| SRC-ZAI | 官方 Research 当窗精确 CDX 无 200；两份 README 的当次实际 diff 都是 WebGLM 引用，第三个提交只加配图。 [作者发布记录](https://github.com/THUDM/WebGLM/blob/main/README.md#features)和 arXiv 原榜 #258 支持当窗同一家族。 | 受阻 | 具名 WebGLM 事件已经核实；两仓库不是完整官方 Research 目录，提交钟不是 public push。 |
| SRC-BYTEDANCE-SEED | Research 与论文目录的同窗精确路径无 200；官方英文列表 API 的论文类型有 11 条，博客类型零条、无下一页。 | 受阻 | 当前 API 不是 2023 同期出版索引；不可用页面为空推断零贡献。 |
| SRC-BAIDU-ERNIE | ERNIE 技术博客当窗精确 CDX 无 200；现行博客取到最早日期 2026-04-15；`PaddlePaddle/ERNIE` 默认分支及 `develop` 的指定窗口提交查询均为零，官方服务版本页为补充定界。 | 受阻 | 服务版本表不证历史研究目录，两分支结果也不外推整库。 |
| SRC-XIAOMI-MIMO | [小米在港交所的官方披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将 MiMo 首个开源推理大模型日期定在 2025 年 4 月。 | 不适用 | 只说明此 MiMo 来源在本窗尚不适用，不外推整个小米。 |
| SRC-MINIMAX | 英文和中文博客的当窗精确 CDX 都无 200；实取的现行中文入口最早日期为 2025-01-15。 | 受阻 | 缺同期技术目录或具体的官方论文/发布原件。 |
| SRC-ARXIV | [当窗原榜](https://web.archive.org/web/20230614010934id_/https://arxiv.org/list/cs/new)为 291 New、36 Cross、193 Replace；十二个专题榜精确 `/new` 与 `/recent` CDX 均无可读 200；[实际主题及位置](../_sources/daily-20230615/DISCOVERY.md#arxiv-原榜与筛选边界)。 | 受阻 | 宽榜本窗主题、相关具名排除和 #287 早代码与 v1 新证据分界已独核。专题榜的同期原件在 §5 隔离，不把宽榜当逐项任务。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Paste, Inpaint and Harmonize via Denoising v1](https://arxiv.org/html/2306.07596v1) | 2023-06-14 | 普通物件编辑中，把可见像素作为软合成条件，训练旁路协调物件与上下文，不重新训练扩散基座；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch24 已区分参考软条件与观测保真；聚合 FID 不同向不新增生成范式。 |
| [SqueezeLLM v1](https://arxiv.org/html/2306.07629v1) | 2023-06-14 | 用重要性加权的非均匀码本和稀疏旁路拆开量化误差预算，作者单独量出旁路 kernel 开销；2 + 2 + 2 = 6。 | 深入完成 | 仅报告：Ch49 已覆盖低位主体与例外成本、按输出行分责及按负载实测；本作同卡反证不要求另写通用规则。 |
| [Generalized LoRA v1](https://arxiv.org/html/2306.07967v1) | 2023-06-14 | v1 论文把较早已公开的、可折叠支持项搜索形式化，并在受限视觉对照中检验质量取舍；2 + 1 + 2 = 5（不把早公开代码重算为机制首发）。 | 标准完成 | 仅报告：Ch30 已区分层级容量和固定 merge；非匹配视觉样例不改变在线交付边界。 |
| [WebGLM v1](https://arxiv.org/html/2306.07906v1) | 2023-06-14 | 将生成侧的引用采用信号蒸馏入细检索器，把生成模型作为离线标签来源而不是逐段在线判分者；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch76 已分开离线生成监督、在线检索成本与原文支持，特定代理标签不新增通用规则。 |
| [OpenAI 原始函数调用公告](https://web.archive.org/web/20230613171039id_/https://openai.com/blog/function-calling-and-other-api-updates) | 2023-06-14 | 把声明的函数签名和模型生成的实参对象放进通用 API，明确区分结构化提案与应用执行；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch78 已分开模型提案与应用校验、授权和执行；保留历史接口，不另立机制。 |
| [Probing Quantifier Comprehension v1](https://arxiv.org/html/2306.07384v1) | 2023-06-14 | 以无量词的同句框作对照，将关键续词的模型基线偏好与量词移入后的变化分开；2 + 1 + 2 = 5。 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 Emergence](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#emergence现象指标与解释必须分开)增加保持评分、移除目标线索的匹配负控，写前和写后均已独核。 |
| [REMEMBERER v1](https://arxiv.org/pdf/2306.07929v1) | 2023-06-14 | 用环境回报更新外部经验的价值估计，在线检索作为冻结 LLM 的行动建议；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch77 已分开经验读取与当次环境结果；只保留普通购物模拟的受限对照。 |
| [Speech-to-Text Adapter and Speech-to-Entity Retriever v1](https://arxiv.org/html/2306.07944v1) | 2023-06-14 | 把语音特征映射到文本嵌入，实体检索改作有待下游筛选的文本前缀，而非输出约束；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch23 已覆盖 CTC 候选和音频共同交给消费端，联合任务与 ASR-only 数字取作历史反证。 |
| [OWQ v2](https://arxiv.org/pdf/2306.02272v2) | 2023-06-14 | 重要修订：[v1](https://arxiv.org/pdf/2306.02272v1#page=9) 已有 OWQ 自身数字；本次只收 v2 §6.1/Table 8 新增同表的未分组与 g128 OPTQ 对照，不重复评分。 | 深入完成 | 仅报告：Ch49 已分开 group metadata 与整列例外；新增对照保留在本日报，不写章。 |

**保留原候选行（已排除，不计入正面候选）：**

> | 材料 | 原记录日期 | 更正后处置 | Books |
> | --- | --- | --- | --- |
> | #406 [Large Language Models Are Reasoning Teachers v2](https://arxiv.org/pdf/2212.10071v2) | 2023-06-14 | 原日期不变；重复证据／修订排除，表中截断实验及目标数值不是本窗新增。 | 不采用 |

## 4. 证据与知识整合

### [Paste, Inpaint and Harmonize via Denoising v1](https://arxiv.org/html/2306.07596v1)

§4 Eq.4 与附录 §7.1/Fig.8：先把参考图中抽出的物件像素贴进目标区域，作为合成条件。训练复制 SD v1.5 U-Net encoder 的条件旁路，在冻结扩散基座的 decoder 对应层加特征；原文条件模块训练 24 小时、512×512、batch 8，未在此核实设备。Table 2 用 3,500 个 COCO 源图的作者协议，PhD 的 scene FID 为 1.711，PbE 为 2.074；reference FID 12.285 反而不及 DCCF 的 11.206（越低越好）。这不是保证像素不改的硬约束，原文 §6 也保留不可见区域不一致的限制。只用聚合指标说明不同目标可相互拉扯，不称普通物件子集经过单测。与 [`MULTIMODAL-GENERATIVE-PARADIGMS`](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态) 的对照见来源账。

### [SqueezeLLM v1](https://arxiv.org/html/2306.07629v1)

§4.1 Eq.3–5 用有限样本梯度平方估计对角 Fisher，再作加权聚类，不在运行时求全 Hessian；§4.2 另用高精度保留选定的敏感值/离群值。Table 5 的 LLaMA-7B、3-bit dense-only、C4 PPL 为 18.08（无敏感度）、7.75（加权）、7.08（FP16 对照）。§8.1/Fig.7 与 Table 4 是另一组实验：A6000、LLaMA-7B、3-bit、128 生成 token；同为 0.05% 旁路，标准 CSR 3.4 s，混合 kernel 把非零最多的十个输出通道另走 dense 矩阵向量操作后是 1.8 s；去掉旁路为 1.5 s。不能把码本质量和 CSR 改动合成同质量净加速，也不推批吞吐、通用十行阈值或无损。 [`INFER-TENSORRT-LLM`](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算) 的 SpQR/OWQ 对照负责量化例外保护单位与两路成本，同章 LOOPS 段另覆盖按输出行分工及按 shape/非零分布实测；后者是 CPU 对照，不是本作 GPU 数值证据。本作的历史反证只留日报。

### [Generalized LoRA v1](https://arxiv.org/html/2306.07967v1)

[较早公开代码](../_sources/daily-20230615/DISCOVERY.md#首批确版与较早制品)已经有五类支持项、预选路径的 `eval_config` 及等效权重/偏置计算。它在 `forward` 中计算等效项，不是验证已导出合并模型。v1 §2.2/§2.4 给折叠的形式化，§2.5 的候选搜索留在训练端；§3 的 500 epochs、batch 64 只绑定主 ViT-B supernet 设置，不外推到 Swin-B。Appendix Table 5 单列 Swin-B 结果，与 RepAdapter 比，Natural 83.7 对 83.1，Structured 61.9 对 62.1，不能说每类都升或不同骨干训练预算相同。后续 README 的 06-24 LLM 对照不回填；可折叠也不授换适配器或多租户零成本。 [`TRAIN-LORA`](../../../../books/part-04-training-system/30-lora.md#merge-与动态-adapter-是两种资产策略)已有固定合并与动态服务分界，论文形式化与局部视觉差额只留日报。

### [WebGLM v1](https://arxiv.org/html/2306.07906v1)

原榜 #258 与两处智谱官方公告只计一族。§3.1.2/Table 1 的人工标注在 200 个查询、每题五条 Contriever 候选上比较整体候选 68.6% 与 GPT-3 采用子集 90.2% 的相关度，分母不同，不等召回提升。实现以生成答案引用和 ROUGE-1 precision 匹配作弱监督，用两个 Contriever 的内积回归该代理。§5.4.2/Table 7 的 2,000 条内部测试样例中，配对排序准确率 69.36%，TF-IDF 46.85%，原 Contriever 18.54%，不与 Table 1 合并。Table 4 的 TriviaQA `No overlap` 子集，BigBird 二次抽取 + WebGLM 为 49.30%，低于 WebGPT 175B BC 的 52.40%，虽总计 70.80% 对 69.50%。§3.1.3/Fig.4 的 ELI5 子集页获取仍是检索瓶颈，不由细检索替换推全请求净速或来源真实性。 [`AGENT-RAG`](../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实) 已区分离线生成监督、在线检索与证据权威；WebGLM 的实际新增只是具体的引用采用代理协议。

### [OpenAI 原始函数调用公告](https://web.archive.org/web/20230613171039id_/https://openai.com/blog/function-calling-and-other-api-updates)

06-13 17:10:39Z 公告原页、17:16:42Z 厂商公告均在北京时间 06-14；`0613` 是型号后缀，不是报告归属。原页 Function calling 段为两个 `0613` 模型声明 `functions`/`function_call`，模型可以生成函数参数 JSON 并返回给应用；这不是现在的严格结构输出契约。发布公告未给出的调用成功率、跨工具可靠性和运行许可不推断。Ch78 开头与“从生成文本到环境转移”现有规则明确由可信执行器接收提案，再校验、授权、执行并观察；历史 API 有报告价值但不必另改 owner。

### [Probing Quantifier Comprehension v1](https://arxiv.org/html/2306.07384v1)

§2 的语料有 120 个基本句框与 960 个带量词/续词变体。§3.2.2 用无量词的同句框重跑（Fig.1/2），原趋势近似仍在，不能把它唯一归因于量词；并非直接测训练语料词频。§4.1 的 most/few 对比与 §4.2 Eq.7–10 加量词前后的方向检验不是同一能力：前者在 175B GPT-3 约 61%，后者在所测协议才出现 most 型反向。精确 v1 不回填 v3；不把同一批选词分数当成通用理解。 [`WORLDVIEW-LLM-INTELLIGENCE`](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#emergence现象指标与解释必须分开) 已有指标和横轴控制；独核确认此文的具体差额是维持评分、移除假定必需的刺激线索。仅[提交拟文](../_sources/daily-20230615/DISCOVERY.md#ch8-写前复核草案37)，未写 Books。

### [REMEMBERER v1](https://arxiv.org/pdf/2306.07929v1)

§3.1/Fig.2 用环境回报更新外部动作价值估计，读时取相似经验作为上下文建议，不改 LLM 权重。仅限 §4.1–4.2 的 WebShop 普通模拟购物：text-davinci-003、2-shot、人工一条示教中四个决策初始化，10 个训练任务，100 个测试任务切片；超过 15 步判失败。Table 1 的平均成功率 .38 对 ReAct .36，Table 3 的 E0+S0 反为 .37 对 .42。§4.4/Table 7 的 0.02 对 0.22 是训练奖励的估计误差，不是测试成功率，基础比较不单独归因于价值更新。种子、检索、重复 LLM 调用和环境轨迹均付费。Ch77 已把回报代理与事实、检索建议与当前执行分开；这组模拟结果不批准现实自动行动。

### [Speech-to-Text Adapter and Speech-to-Entity Retriever v1](https://arxiv.org/html/2306.07944v1)

原榜 #324 为同日交叉公告；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2306.07944) 的 Submitted 为 06-08 22:33:22Z，Registered 为 06-14 01:02:04Z，前者不证明较早公开。§3.2 的 CTC blank 过滤及嵌入投影与 §3.4 实体前缀是两个阶段。Table 2 预训练 adapter、全 T5 同行的联合任务 JGA 28.4→34.6，WER 9.2→8.5；Table 3 ASR-only 同类 `encoder+emb` 反为 9.4→9.5，Table 1 的 top-1 precision 为 13.3%。不接受“信息无损”、检索实体必真或将联合效果外推到单独识别任务。Ch23 已覆盖先以 CTC 找候选再把候选和音频交给语言模型，历史反证留日报。

### [OWQ v2](https://arxiv.org/pdf/2306.02272v2)

原榜 #486 的修订只收 [v2 §6.1/Table 8](https://arxiv.org/pdf/2306.02272v2#page=9) 新增的两条 OPTQ 同表实测行。在 OPT-6.7B、WikiText-2 上，3-bit OPTQ 不分组为 15.09，g128 为 11.28；3.01-bit 不分组 OWQ 的 11.22 是 **[v1 已有的数据](https://arxiv.org/pdf/2306.02272v1#page=9)**。同为 v1 已有的还有 OWQ 加 g128 后 PPL 11.22→11.16、LAMBADA 69.94%→68.61% 的反向结果，不计作本日增量。v2 对照不证明同位宽、同元数据或端到端同成本；文中 8% 是两方案的额外存储比，不是总大小或 GPU 时间。Ch49 已区分分组尺度与高精度例外的成本，新增对照只入日报。

### [Large Language Models Are Reasoning Teachers v2](https://arxiv.org/pdf/2212.10071v2)

**#406 重复证据／修订排除。** 逐行核 [v1 Table 9](https://arxiv.org/pdf/2212.10071v1) 与 v2 Table 5：175B 教师和 0.3B、1.3B、6.7B 学生及各两种上限在 v1 已全；GSM8K 教师原完成率 69.85→99.34%、准确率 42.42→47.73%，6.7B 学生原完成率 76.19→99.92%、准确率 7.20→6.75%，两版完全相同。v2 重编号、添加模型名、注明两类上限作用位置并加粗低完成率，随机参照行有变化；这些编辑不构成所拟截断命题的新实验支持。`2023-06-14` 保留为原记录日期，不作当窗新证据，不入 Books。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** §2 中历史目录缺口仅按影响行定点恢复。Anthropic、Google/DeepMind、Meta 的同期首页或后取列表已取到各自行所述范围，重开只需各自当窗独立目录或能核版本和公开日的相关原件。Qwen、DeepSeek、Kimi、Z.ai、Seed、ERNIE、MiniMax 的旧入口、有限官方仓库/日期替代不证明全组覆盖；重开同样限定于具名当日材料，停止在[来源账的实测范围](../_sources/daily-20230615/DISCOVERY.md#机构入口与实际止点)。arXiv 专题榜恢复条件是本窗分类有序列表实际回放而非现代 API 提交日期过滤。腾讯仅经授权解除暂停后重开。

## 6. 复核

复核者：主协调（非本日证据和 Ch8 新段的作者）
结论：通过

[首批](../_sources/daily-20230615/FIRST_BATCH_REVIEW.md)与[第二批](../_sources/daily-20230615/NEXT_BATCH_REVIEW.md)覆盖全部保留候选及 #149/#406。另有[来源与排除回执](../_sources/daily-20230615/COVERAGE_REVIEW.md)覆盖 14 行、真实榜边界、具名机构和修订，读回 #406/#486 并验证 [Ch8 实际新增及两侧](../_sources/daily-20230615/COVERAGE_REVIEW.md#ch8-实际写后复核)。外部缺档或暂停源不是通过覆盖；不声称无遗漏。V3 校验随整日验收执行。
