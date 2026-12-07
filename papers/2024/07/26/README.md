# Daily Research — 2024-07-26

**规范：** V3
**窗口：** 2024-07-25 ～ 2024-07-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:16:16+08:00

## 1. 结论

今天最有迁移价值的差额是**先验表示资格，再选执行路径**：SPLAT 将同一 Attention mask 的行列规律变成可复原的索引，已整合到 Ch49；这既不是发明一种新的 Attention，也不证明换成稀疏 kernel 就会省下真实请求成本。另一条条件分支 Self-Route 先尝试局部证据，只在模型判断不可答时读全文；相近的平均分与较少输入 tokens 不等于更低尾延迟或回答已被证据支持。多模态、事实性、训练数据配比和部署回归的工作，分别反驳了“单向评分够用”“一个总分足够”“单一数据比例最优”“不显著就等价”。

arXiv 原榜 331 New / 50 Cross / 245 Replacement 是窗口原始条目计数，未按项目范围筛选，也不等价于候选数。以下 21 个材料家族已逐项达到相应审阅深度，3 项是已有论文的有实质证据变化的修订，其中 MINT-1T 同窗的 artifact 发布归同家族。Books 1 处写入已独立核对，其余为已有覆盖或只保留本次受限证据。未运行论文代码或复现实验；硬件、精度、并发、长度或 SLO 未由相应来源披露时为 Not Disclosed，不能把作者的端点/局部资源数字换算成生产吞吐、排队或质量保证。日级终审和外部保留项见 §5–6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 只取 07-24～07-26 date 字段并读当日原型发布。RBR 公告为北京时间 07-24，SearchGPT 本窗。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及官网限日定点查模型、Agent、可靠性记录；可证 [Circuits Updates](https://www.anthropic.com/research/circuits-updates-july-2024) 为 07-31，未发现本窗相关新稿。 | 受阻 | 现目录与定点原文不证明 2024-07-25 档完整。 |
| SRC-GOOGLE-AI | [Research July 2024](https://research.google/blog/2024/07/) 单月列表止于月末；[DeepMind 对应月份新闻](https://deepmind.google/blog/page/9/)及官方发布只检查 07-25，医疗与比赛领域发布不入；DeepMind 合作者 Self-Route 以 arXiv 原榜记首次论文。 | 已检查 | 无 |
| SRC-META-AI | [官方研究目录](https://ai.meta.com/research/)与[按日期夹住窗口的官方发布列表](https://ai.meta.com/blog/?page=9)；Llama 3.1 官网模型 release 与作者研究页标 07-23，而 [2407.21783v1](https://arxiv.org/abs/2407.21783v1) 07-31 提交、列在 08-01 官榜，都不是本窗新增。 | 已检查 | 无 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 的早期顺序跨过 06-07 至 08-08/09，未命中 07-25 技术条目。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方 changelog](https://api-docs.deepseek.com/updates/#date-2024-07-25) 的 07-24/25、08-02 邻接段；只取 07-25 API。 | 已检查 | 无 |
| SRC-MOONSHOT | [官方 changelog](https://platform.kimi.com/blog/posts/changelog) 07-10、07-31 之间及 [MoonshotAI 项目入口](https://github.com/MoonshotAI) 检查 cache/模型/Agent 具名历史线索，无本窗增量。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停本来源及不可分割材料，未访问、不恢复、不采用。 | 受阻 | 授权边界；不请求材料或替代路径。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)先检相应切片；[GLM-4 当期项目档](https://github.com/zai-org/GLM-4/blob/main/README_20240605.md#update)和[作者 RSS](https://medium.com/feed/@ChatGLM)核 GLM Long `07-24 03:50:55 GMT`，下一个 CogVideoX `07-26 10:46:28 GMT`，均窗外。 | 受阻 | fragment 可确认这两个日期；原站当前研究目录不闭合本窗。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 的 2024 过滤接口；论文页 token 0/20/40 越过本窗，英文可读 47/52、中文 0/52；博客英文 `0/20` 为 2/31、中文 `0/20/40` 为 2/43；都复查到 `has_more=false`，count=60 仍按 20 返回。[过程](../_sources/daily-20240726/DISCOVERY.md) | 受阻 | 实收与总数不一致，不能确认其余记录与本窗关系。 |
| SRC-BAIDU-ERNIE | [文心研究目录](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 相关模型、[千帆官方变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 定点读 2024-07 表 07-25。训练样本轮数、特定模型/算法 token 参数属托管接口，不是训练机制。 | 受阻 | 当日千帆记录有依据，文心技术旧档未恢复完整。 |
| SRC-XIAOMI-MIMO | [MiMo 论文/博客](https://mimo.xiaomi.com/)与[首代官方仓元数据](https://api.github.com/repos/XiaomiMiMo/MiMo)创建于 2025-04-26，明确晚于本窗。 | 不适用 | 无 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英文](https://www.minimax.io/blog)技术档、[官方项目](https://github.com/MiniMax-AI)和具名 2024-07 切片；现有可定位 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 2025-01-15，不把它回填。 | 受阻 | 2024-07-25 早期技术博客/项目档案未恢复。 |
| SRC-ARXIV | [正式 CS 日榜回放](https://web.archive.org/web/20240725015411id_/https://arxiv.org/list/cs/new)，按本项目主题对三段和 relevant taxonomy 同义补检；单页各段完整止点，候选按 ID/首公开/精确版本去重。[题摘、排除与修订记录](../_sources/daily-20240726/DISCOVERY.md)。 | 已检查 | 无 |
| SRC-OPENREVIEW | ICML 周际及 ICLR 已发布家族触发：ALT、Scalify 论坛验证页及 API 403，已有 arXiv 原件与官方会期；[ICLR Tree-Planner Table 7](https://proceedings.iclr.cc/paper_files/paper/2024/file/d53538ba21c05fa361d2b21704172753-Paper-Conference.pdf#page=18) 已公开相同对照。PMLR 正式卷先于窗口，不按现场日期批量入选。按用户要求跳过指定条目及替代路径。 | 已检查 | 无 |
| SRC-STANFORD-CRFM | 由 AIR-Bench 触发；只核 [官方版本页](https://crfm.stanford.edu/helm/air-bench/v1.0.0/)、作者当日论文与关联公开元数据，不扫描其它轮次、下载或读取样本。 | 已检查 | 无 |
| 表外：[Salesforce Research](https://www.salesforce.com/blog/mint-1t/) | MINT-1T 原榜 v2 触发核 artifact 作者发布及固定 commit：文章机器字段为北京时间 07-25，精确到 §4 意义的 v2 对照，不用博客作为可比实验的替代。 | 已检查 | 无 |

其余按需来源未出现触发；未扫描每周来源、未生成 Weekly。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SearchGPT prototype](https://openai.com/index/searchgpt-prototype/) | 2024-07-25 | 搜索参与不必随训练许可走同一控制面，答案具名行内链接和来源视图；1+2+2=5 | 标准完成 | 仅报告：原型界面与发布者控制，非检索机制。 |
| [DeepSeek API Upgrade](https://api-docs.deepseek.com/news/news0725/) | 2024-07-25 | JSON 格式、外部调用提案、前缀续写与带 suffix 补中分开；2+2+1=5 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING [Ch78](../../../../books/part-07-agent/78-tool-calling.md#tool-contract)，端点变更留在报告。 |
| [PyBench](https://arxiv.org/html/2407.16732v1) | 2024-07-25 | 同类样本与多轮环境反馈训练互补，单函数分数不是交互成功；2+2+2=6 | 标准完成 | 仅报告：有限训练人口的对照，不写特定任务配方。 |
| [OpenDevin](https://arxiv.org/html/2407.16741v1) | 2024-07-25 | 以动作/观察日志分离 agent、环境及测量，比较需要固定执行边界；2+2+2=6 | 标准完成 | 已有覆盖：AGENT-PLATFORM [Ch84](../../../../books/part-07-agent/84-agent-platform.md#长任务恢复依赖-event-log而不是-transcript)。 |
| [VisMin](https://arxiv.org/html/2407.16772v1) | 2024-07-25 | 只改变一个语义属性时同看图向、文向及双向通过，暴露不对称；2+2+2=6 | 标准完成 | 仅报告：评价切片的有限实证，不推广训练收益。 |
| [Self-Route](https://arxiv.org/html/2407.16833v1) | 2024-07-25 | 自判可答性选择局部检索或昂贵全文，与固定两端比较 token/品质；2+2+2=6 | 标准完成 | 仅报告：有条件的原始对照，未证校准和真实 serving 成本。 |
| [SPLAT](https://arxiv.org/html/2407.16847v1) | 2024-07-25 | 给定规则 mask 的精确索引压缩把可表达性和执行优化分开；2+2+3=7 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先证明候选等价再选择执行方式)。 |
| [Train-Attention](https://arxiv.org/html/2407.16920v1) | 2024-07-25 | 用后继任务学习连续预训的逐 token loss 权重，保留与学习分测；2+1+2=5 | 标准完成 | 仅报告：本地语料与更新器条件，非通用 token 重要性。 |
| [ALT](https://arxiv.org/html/2407.16970v1) | 2024-07-25 | 把反馈作为监督条件，且有自由评语替代受控反馈的失败反例；2+1+2=5 | 标准完成 | 仅报告：例示反馈、数据与 judge 的局部工作点。 |
| [ICL Coordinate System](https://arxiv.org/html/2407.17011v1) | 2024-07-25 | 分开任务可识别性与近邻标签的作用，反证标签一律无关；2+1+2=5 | 标准完成 | 仅报告：语言探针和极端例子是诊断条件，不是 ICL 因果分解。 |
| [From Internal Conflict to Contextual Adaptation of Language Models](https://arxiv.org/html/2407.17023v1) | 2024-07-25 | 区分静态、时效、争议事实，按答案语义分布观测上下文冲突；2+2+2=6 | 标准完成 | 仅报告：指标不是事实真值或权重内因果识别。 |
| [Q-BaRA / QA-HiRA](https://arxiv.org/html/2407.17029v1) | 2024-07-25 | 固定 adapter 参数预算改分组和秩，低比特交付单独约束块级更新；2+2+2=6 | 标准完成 | 仅报告：有限 LLaMA 代际按该量化格式的精度差额。 |
| [SimCT](https://arxiv.org/html/2407.17150v1) | 2024-07-25 | 黑盒回归分开逐答差异和模型级偏移，以上游自身波动作参照；2+2+2=6 | 标准完成 | 仅报告：受测扰动检出，不作为等价性发布条件。 |
| [Scalify](https://arxiv.org/html/2407.17353v1) | 2024-07-25 | 将数值表示拆为数据和尺度，并让尺度跨算子和优化器图传播；2+2+2=6 | 标准完成 | 仅报告：受限小模型精度路径，不作训练净速。 |
| [AIR-Bench 2024](https://arxiv.org/html/2407.17436v1) | 2024-07-25 | 把政策/监管条目映到分层评价，再用分项 rubric 替代单一口径；2+2+2=6 | 标准完成 | 仅报告：有版本的评价切片，不等合规或部署批准。 |
| [VILA²](https://arxiv.org/html/2407.17453v1) | 2024-07-25 | 保留原 caption 信息，迭代重训到饱和后切换专家标注；2+2+2=6 | 标准完成 | 仅报告：一种受限数据生产流程，外推预算和数据条件未闭。 |
| [CMR Scaling Law](https://arxiv.org/html/2407.17467v1) | 2024-07-25 | 用阶段末损失容差、趋势与预算定义最大可行领域占比；2+1+2=5 | 标准完成 | 仅报告：局部经验拟合的具体配比不作为通用定律。 |
| [WildHallucinations](https://arxiv.org/html/2407.17468v1) | 2024-07-25 | 长尾实体与证据覆盖分层，原子支持率和弃答惩罚分母不同；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#缺失重复评分与目标统计量共同决定分母)。 |
| [MINT-1T v2](https://arxiv.org/html/2406.11271v2) | 2024-07-25 | 重要修订：新增同 token 预算的三臂/架构条件对照，同窗公开 artifact；不重复评分 | 深入完成 | 已有覆盖：TRAIN-DATA [Ch27](../../../../books/part-04-training-system/27-data.md#data-mixture-应先被当作交互实验而不是比例预测)。 |
| [MELT v3](https://arxiv.org/html/2403.12844v3) | 2024-07-25 | 重要修订：分设备、框架与功耗档给出速度/电量或能量的配置测量；不重复评分 | 深入完成 | 已有覆盖：PLATFORM-COST [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#推理成本)。 |
| [Safe-CLIP v3](https://arxiv.org/html/2311.16254v3) | 2024-07-25 | 重要修订：补清洁输入保真和下游失败证据；不重复评分 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#从数据批准到产物发布安全资格不能沿转换自动继承)。 |

## 4. 证据与知识整合

### [SearchGPT prototype](https://openai.com/index/searchgpt-prototype/)

作者原文 Follow-up / Partnering with publishers：界面提供在回答中具名归因、链接、来源侧栏与承接前问；独立地声明已选择退出模型训练的站点仍可出现在搜索结果。两类许可消费者不同，不推断搜索索引、排名算法、逐声明 citation 对齐正确率或实际生产效果。只保存 2024 原型事实。

### [DeepSeek API Upgrade](https://api-docs.deepseek.com/news/news0725/)

按原发布 §Update API、§New API、§Update Statements 核旧契约：JSON Mode 要求提示配合并避免输出截断；Function Calling 可同批给出调用提案，但执行及批准在外部；`/chat/completions` 的 Beta 是续最后 assistant 前缀且输出上限可设 8192，而 `/completions` 的 Beta FIM 消费前缀及可选后缀。仅两个当时的服务别名和当时 Beta；语法有效不等任意 schema 或语义验证，厂商没有发布约束解码实现和端到端评价。Ch78 `Tool Contract` 和 `Tool Necessity 与 Execution Admission` 已分别定义 typed I/O、意图、授权及外部效果的检查，不加入一组版本常数。

### [PyBench](https://arxiv.org/html/2407.16732v1)

v1 §5.1–5.2/Table 4 与 Appendix E 的 60 条人工对照：同 Llama3-8B 只训练约 3K 同类轨迹，并不能复现加多轮执行反馈的数据组合结果；只用反馈数据又使图表和文本切片退步。10 回合上限的设定中，模型评分与单元测试多数同意，但一些能执行却未完成要求的产物会被判错，也不能把单元测试当覆盖所有合法成品。样本数量、组成与各阶段预训练同时影响结果，不能分离单一反馈因果，更非通用执行或安全保证。

### [OpenDevin](https://arxiv.org/html/2407.16741v1)

v1 §2.1–2.4、§4.1、Appendix A：运行状态将事件流和累计成本/委派元数据分开，事件按历史记录动作与观察，环境负责真实效果；使用相同环境的 adapter 可换 agent 或接入各自评价。15 个基准任务是覆盖证据，不是独立安全审计，同名模型换环境或评分也未必可比。论文自己区分当前默认 sandbox 通信限制与拟议的 sandbox-agnostic event bridge。4 月已有公开项目，今天记作者技术报告而非首次软件交付；Ch84 已把事件流、运行状态、snapshot 和真正外部 effect 分责。

### [VisMin](https://arxiv.org/html/2407.16772v1)

v1 §3–5、Table 3/A.3–4：在 COCO 图像上合成最小图文改变再进行人工验证，用文向、图向及两者都对的 group score 区分只看文与确实比较图。参考人测、GPT-4o/Gemini 和 CLIP 系在计数/空间关系的 group 表现不同；生成式模型的图像拼接及提示不是适用于所有原生多图模型的公平金标准。§6–7 的 Idefics2 空间关系微调有增益，CLIP 未同等改善，Idefics2 的 MMMU 有退步；训练增益不能从编辑数据直接迁移。

### [Self-Route](https://arxiv.org/html/2407.16833v1)

v1 §3–5/Tables 1–2：使用约 300 词 chunks、默认 top-5，同模型先在候选片段上回答或报不可答，后者才再读全文。逐行按 exact-v1 Table 1 的 Contriever 口径，Gemini-1.5-Pro 的 LC/RAG/路由是 49.70/37.33/46.41，路由输入 token 为 LC 的 38.39%；GPT-4o 是 48.67/32.60/48.89、61.40%。正文的部分方向/比例（如 Gemini 81.74%）与 v1 表格不符，不混读或引用摘要中的总成本百分比。九个筛选任务和输入 token 口径不能替代 embed/index、二次模型调用、首 token、SLO 或语料长期维护账；错认为可答不会自动转到全文，全文也受可见域、窗口截断与权限限制。

### [SPLAT](https://arxiv.org/html/2407.16847v1)

v1 §4.1–5、§7–10：逐行的非零列须能仿射到连续编号，才可由 `(a,b,nnz)` 逆映射地址，省的是列索引，不是 Q/K/V、非零值或 KV Cache。§9 分开决定 R-SDDMM tiling、R-SpMM span/layout 与各 primitive 间转换；不能从少索引直接推出片上空间、occupancy 或净速。作者 A100/CUDA 11.6 下的 Fig.10 与 §10.4 只对所测 blocked/window/strided 以及其 Triton/TVM/JAX baselines 有效；高密时 span 的额外整数运算可反退，未核源码、线上 batch/concurrency、实际尾延迟或现代 fused dense 对照。Ch49 唯一新增 `SF-2024-ARXIV-2407-16847`，在格式联合搜索与通用间接索引 lowering 之间；表达失配则保同 mask 的成熟 CSR/块稀疏或 dense，已独立写后核验。

### [Train-Attention](https://arxiv.org/html/2407.16920v1)

v1 §3.1–3.2 用后继任务作为外层目标学习权重生成器，内层模型在文档 token 预测上加权；更新到新文档时冻结这份权重生成器，区别于普通自注意力。§4 Table 1 在 LAMA-ckl 与 Llama2-7B/QLoRA 下相对均匀训练、RHO-1 等同时改善 to-learn/not-to-forget 的所报工作点；不同 K-Adapter 并不是公平同预算替代且保留得更多。best checkpoint 经训练过程选择，元训练/后继任务和模型写入仍付费，少 epoch 不等更少墙时，也不授权自动修改长期记忆。

### [ALT](https://arxiv.org/html/2407.16970v1)

v1 §2–4 用样本、反馈、条件语言建模和 exemplar 构成迭代，而非学习策略梯度；摘要实验用 SFT GPT-J 6B 和 GPT-4 judge。Table 2 的 reward-model 导出的分类文本条件在 TL;DR 与 PPO 的 win-rate 为 0.50，19K 对 116K 训练 prompt 不是总样本/生成次数或总算力比；自由生成反馈相对 PPO 显著低、相对 SFT 无明显区别，保留受控词汇与自然反馈不能互换的反侧。没有证成通用自由文本能替代 PPO，也不把不显著当成等价。ICML 同稿时间边界见来源记录。

### [ICL Coordinate System](https://arxiv.org/html/2407.17011v1)

v1 §2–4 对相关标签词的内部读出使用 Peak Inverse Rank，再把相似示例和任务可识别性分开比较。§3.2 同一测试样本用正确/错误标签插入是受控的最高相似度干预，不可解释为真实无泄漏任务收益；§3.4 无相似也不识别任务的切片可劣于零样本。有限 GPT2-XL/GPT-J/Llama-2/Falcon 的分类及少量生成例支持“标签作用依人群和示例而异”，不支持 PIR 独立恢复内部因果机制。

### [From Internal Conflict to Contextual Adaptation of Language Models](https://arxiv.org/html/2407.17023v1)

v1 §3.3–5/Table 2 从有、无上下文各抽样、按语义归组再对分布差异打分，区别于只看首 token。Mistral-7B、Llama2-7B 和 Qwen2-7B 的零样本对照中，静态/时效/争议事实对 context 的反应不同；原文不给无上下文争议人口定义唯一 accuracy。CP 度量响应被改变，不是事实转真、冲突已经被解决或直接读到权重中两个信念；依赖 10 次抽样及语义分组质量。

### [Q-BaRA / QA-HiRA](https://arxiv.org/html/2407.17029v1)

v1 §3.2–3.3/Tables 1–4：Q-BaRA 以输入组平均和输出复制省掉部分坐标自由度，用同量级可训练参换较宽中间秩；QA-HiRA 将每量化块的更新对齐到可合并表示，目标是保存可部署的低比特产物。Alpaca 微调、LLaMA-7B、5-shot MMLU，Table 1 的 Q-BaRA 41.4 与 QLoRA 38.4 属对应 4+16/16 产物；真正四位部署的 QA-HiRA 40.7 与 QA-LoRA 39.4 才是相同位宽的比较。秩不是可用自由度或请求速率保证，不倒用 2025 v2 改名与结果，当前不把有限 format 方向写成通用 LoRA 规则。

### [SimCT](https://arxiv.org/html/2407.17150v1)

v1 §3–4/Tables 1–2：对同题的上游两次生成与上游/下游生成，由 LightGBM 对齐逐回复差异，再比较 A–A 与 A–B 统计量。作者凑成的已知扰动/配对评价里，t 检验双阶段的 93.10% 高于该文阈值双阶段 79.31%，不是线上形态任意变更都能检出；同题依赖、噪声及偏移代表性限制解释。差异未拒绝不等带容差与检验功效的等价测量，不能独立签发布。

### [Scalify](https://arxiv.org/html/2407.17353v1)

v1 §2–4/Table 3 用 `X=data×scale` 作为计算图中的值，而非在所有 matmul 内再算动态尺度；不同算子需要各自尺度传播规则，LayerNorm 反向、梯度有时仍需显式重估。WikiText-103 的 168M GPT-2-like 训练中，FP8 matmul/梯度及 FP16 状态的组合随保留/改变的精度而不同，几种配置的验证损失相近不证明更大模型、所有算子、硬件或净训练时间等价。早期 JAX artifact 与本次论文对照分开。

### [AIR-Bench 2024](https://arxiv.org/html/2407.17436v1)

v1 §2、§3.3、§4.1、Appendix B：依冻结的政策/监管文档类别，比对已有 benchmark 覆盖盲区，并对不同的类别使用对应三档评分规则。作者在 78 题 × 22 模型响应上由五名作者按同样规则做人评，judge 一致性 κ=0.86；文中另引固定 rubric 的 κ=0.69 来自别的研究，不是本试验同样本、同 judge 的对照消融。拒绝率观察的是所选题目、rubric 和风险侧人群，不评所有良性请求的误拒、真实伤害、当前法条效力或部署合规。只采测量设计和结论边界；正式原榜、提交时间和旧数据仓 commit 见[来源](../_sources/daily-20240726/DISCOVERY.md)，不读或引用题目、生成样本和攻防内容。

### [VILA²](https://arxiv.org/html/2407.17453v1)

v1 §2–3/Tables 1–3 先用现有 VLM 给 COYO 样本重写 caption，并保留原人类文字中的信息，每轮回到同一训练流程；通用重写出现平台期后，让空间、grounding、OCR 的专家输出进下一轮预训练。受测 Llama2-7B 探索设置里简短泛提示不改善，保原信息及任务专长是实验条件，不是“任意自产数据都会更好”。训练来源和 backbone 在较大模型比较中不同，反复标注、推理和重训的成本不能略去。

### [CMR Scaling Law](https://arxiv.org/html/2407.17467v1)

v1 §3–5、§8/Appendix B：固定底模与目标 token 预算，原作者给通用验证 loss 末值相对旧模型的容差及末段趋势约束，在满足这两项的可行集合里取最大的领域比例，在预训过的约 460M～3.1B 配置上用短程损失拟合外推。验证损失是能力 proxy，不是实际任务保持或分布外泛化；最大可行比例还依赖目标、基座和收敛预算，有限尺度与领域不足以推广拟合系数，不在 Books 固化配方。

### [WildHallucinations](https://arxiv.org/html/2407.17468v1)

v1 §2.3–5/Table 4–5/Fig.3–4：真实会话抽出的实体按有无 Wikipedia 等分层，同一事实拆解器与检索式核验器密集打分。常规得分忽略弃答且容易被简单正确事实稀释；Strict 将有一项未支持、或弃答计零，结果又受每答声明数量和不同模型的拒答比例影响。固定模型开关 retrieval 并非每个都受益，Sonar-Large 有反向案例；搜索支持不等世界真值。Ch66 已强调缺失、重复与所选分母决定目标统计量，不把 Strict 作为通用发布指标。

### [MINT-1T v2](https://arxiv.org/html/2406.11271v2)

只读 v1→v2 §4 增量及同窗 [artifact 发布](https://www.salesforce.com/blog/mint-1t/)。4.6B XGen-MM 路径在 10B multimodal tokens 上比 OBELICS、MINT HTML 和混合源；50/45/5 是 interleaved **文档抽样占比**，不是所有 token 的占比。Tables 2–3 中混合常资源配置多数 in-context 任务改善、MMMU 有利但 Mantis-Eval 退步；§4.5/Table 4 的 Idefics2 HTML 比较沿不同架构、权重更新路径有可能换方向。三次评估不是三次独立训练，不由更多来源断言泛化或所有类型数据有净效用。Ch27 已把数据配比写成交互实验，保持训练预算、表示 consumer 和最差切片，增加个案不会改变论证。

### [MELT v3](https://arxiv.org/html/2403.12844v3)

只取 v3 相对 v2 的 §5 与 Appendix A/Tables 5–6；之后的 v4 不算当日本文。Jetson Orin AGX、llama.cpp/CUDA、`q4_k` 的增补见同配置对照：50W 与 30W 对 Mistral-7B 约 2.22 vs 1.74 tokens/s、0.0201 vs 0.0181 mWh/token，而 TinyLlama-1.1B 的每 token 能耗方向相反；功率档额定值不是实测平均功率。原协议 grid 将 context 512/1024/2048、生成上限 64/128/256 与 token batch 区分，报告未逐表列出可供移植的服务请求参数。设备电池和功耗档不是服务器电表或完整 QPS/SLO。Ch70 已要求端侧/服务端按相同设备、工作量、精度、质量和费用分母验收。

### [Safe-CLIP v3](https://arxiv.org/html/2311.16254v3)

定点 v2→v3 §4 和 Supplement C/D：替代文本编码器的正常输入保真另报告 FID/图文相似与 LLaVA 的验证；作者也报告生成失败而不保证移除风险。对照只绑定所测 CLIP/Stable Diffusion v1.4 配置、正常图像数据及所选分类代理；更安全的检索对照或近似 FID 不认证所有下游生成、其它 encoder 或发布权限。仅取防御评估边界，不纳实验样本/攻防流程。Ch72 已将资产改写与下游资格、效用和失败分开；不增加一条以 embedding 清洗代替外层 policy 的规则。

## 5. 缺口与下一步

本窗的终态保留项是**覆盖缺口**，不用于正面证据、Books 或无遗漏断言。以下同窗精确入口已经检查到可复查的公开停点，旧目录档案尚不可得；恢复材料到达后只重开对应行及新识别的材料：

- `SRC-ANTHROPIC`：[Research](https://www.anthropic.com/research) 的当日模型、可靠性与系统旧索引；现有官网限日检索与具名原文不足以确认早期切片。可替代为 `2024-07-25` 的官方 RSS/索引快照或带日期的遗漏原文。
- `SRC-ZAI`：[Research](https://www.zhipuai.cn/zh/research) 当日历史目录；官方 GLM-4 项目档和 RSS 仅能确认窗外相邻条目。可替代为当日官方列表导出或带发布日期的论文/公告链接。
- `SRC-BYTEDANCE-SEED`：[官方论文/博客目录](https://seed.bytedance.com/en/public_papers) 的 2024 分页总数与实收不闭合；中英 locale、token 到终止、更大 count 已对照，不能判遗漏条目日期与相关性。可替代为带 ArticleID/日期并能解释缺行的同窗 JSON、正式目录快照或具名首发正文。
- `SRC-BAIDU-ERNIE`：[技术博客](https://ernie.baidu.com/blog/zh/) 当日研究页/原站归档；千帆 07-25 changelog 只替代接口发现，不能代替旧技术文章。可替代为当日技术档、并带日期的 ERNIE 方法/系统原文。
- `SRC-MINIMAX`：[中](https://www.minimaxi.com/blog)/[英文](https://www.minimax.io/blog) 早期模型系统技术档；现页止于后期，07-25 的官方说明或版本化项目 changelog 未可得。可替代为当日官方模型技术条目或带日期的当期目录/RSS。
- 腾讯混元及不可分割材料、用户指定 OpenReview 条目及其替代路径保持暂停；无请求、无待执行恢复。上述授权限制只在用户明确解暂停后才重开，不作为本窗证据。

## 6. 复核

复核者：Codex 根任务 `/root`（独立于本日报作者 `/root/jul26`）

结论：通过

复核者先做分批准入校准，再逐项复核冻结后的 21 个候选：窗口、原榜成员、首发/版本身份、3 项重要修订、表与核心证据对应、取舍边界，以及 Ch49 实际 1 处改动和前后衔接。分层抽查 CompBench 的排除、PyBench 由拟排改入的直接对照、Tree-Planner 先刊同表、Arrows 表格纠错与 NTK-CL 的适用边界；未遍历原榜无关材料、未复现实验。终审确认 AIR-Bench 的 Lapis 同 ID 日期不构成早稿、只取防御评价，及五个机构历史覆盖保留与用户暂停均未用于候选、Books 或覆盖保证。机器校验 `validate_research.py`、本地相对链接及限定范围 whitespace 检查通过；机器结果不代替上述语义复核。
