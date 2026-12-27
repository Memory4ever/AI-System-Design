# Daily Research — 2023-04-05

**规范：** V3
**窗口：** 2023-04-04 ～ 2023-04-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:36:22+08:00

## 1. 结论

北京 04-04 官方 arXiv 日榜有 890 条原始标记，不等于 890 项相关研究。28 个家族均已完成证据、Books 处置及整日独立复核。在线查询塔单独压缩后须重新对齐旧索引；分片稀疏通信须记中途裁掉的累计更新；激活范围分簇须与算子实际读写次序共同交付。三处 Books 的实际写入均已独立核验。Baize 同期公共推送只补论文链接，未改配方，确版也未提供可补足的受控多轮持出对照，不入表。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [当窗 Research index](https://web.archive.org/web/20230404114916id_/https://openai.com/research)实际 20 项带日卡片，最新 03-17；[News RSS](https://openai.com/news/rss.xml) 1,492 项转北京时本日 0。 | 已检查 | 仅限同期可见索引与 News。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)同窗精确 CDX 空。 | 受阻 | 缺同窗目录或具名发布原件。 |
| SRC-GOOGLE-AI | [日窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-04-03T16%3A00%3A00Z&published-max=2023-04-04T16%3A00%3A00Z&max-results=50) 0；现行 Google Pubs JSON 152 项 2023 条目仅有年份，同期 Google Pubs、DeepMind Research 精确 CDX 空。 | 受阻 | 现行题录和博客不代两家同期论文目录。 |
| SRC-META-AI | [Newsroom 日期查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-03T00:00:00&before=2023-04-05T23:59:59&per_page=100&_fields=link,date_gmt,title)两项，本窗唯一为 Meta Spark 主题外应用；旧 FAIR 精确 CDX 空。 | 受阻 | Newsroom 不代 FAIR；ASC 单独按家族及版本去重。 |
| SRC-QWEN | [官方博客](https://qwenlm.github.io/)当窗精确 CDX 空。 | 受阻 | 缺同期技术入口；较后具名公开不代本窗。 |
| SRC-DEEPSEEK | 官方主页精确 CDX 空；[后期具名项目仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)不代此前技术工作。 | 受阻 | 缺本窗第一方原件。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)精确 CDX 空。 | 受阻 | 缺同期目录。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，不访问原站或替代入口。 | 受阻 | 仅用户恢复后重开。 |
| SRC-ZAI | Research 精确 CDX 空，官方捕获 Git 图本窗 4 条；[#373](https://github.com/zai-org/ChatGLM-6B/pull/373/files)改演示 Markdown，另 [#378](https://github.com/zai-org/ChatGLM-6B/pull/378/files)新增第三方工具链链接。 | 受阻 | Git 具名证据不代 Research，不用 README 验第三方运行性能。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四分组 11/0/0/0 均无续页，按 PublishDate 转北京日本窗 0。 | 已检查 | 只限现行档案切片。 |
| SRC-BAIDU-ERNIE | ERNIE 旧 Blog 精确 CDX 空，捕获的 legacy Git 图本窗 0。 | 受阻 | 不以仓图作完整机构发布记录。 |
| SRC-XIAOMI-MIMO | [正式技术线时间](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)于 2025-04。 | 不适用 | 只限 MiMo，不外推其他小米技术。 |
| SRC-MINIMAX | 公开中英 Blog 同窗精确 CDX 均空。 | 受阻 | 缺同期具名技术发布。 |
| SRC-ARXIV | [官方当窗快照](https://web.archive.org/web/20230404010338id_/https://arxiv.org/list/cs/new)实际 486/55/349；保留[榜单原件](../_sources/daily-20230405/20230404.arxiv.20230404010338.html.gz)，DataCite 3 页 796 条仅补检。 | 已检查 | 限[有界主题与定点更版](../_sources/daily-20230405/DISCOVERY.md)，不把宽榜原位当成候选或全文覆盖。 |

没有触发按需技术来源，不扫描周频来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Dense Sparse Retrieval](https://arxiv.org/html/2304.00114v1) | 2023-04-04 | 稀疏 encoder 保持稠密相似度检索，实证依赖稀疏执行后端；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不改稠密向量索引，限定后端和单条查询编码的部署证据 |
| [Vision Transformers with Mixed-Resolution Tokenization](https://arxiv.org/html/2304.00287v1) | 2023-04-04 | 以语义重要度分配进入 ViT 的非均匀空间格及位置；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [自适应空间采样](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#任务条件边界与自适应空间采样)，只留当前比较条件 |
| [Contrasting Behaviour Summaries](https://arxiv.org/html/2304.00367v1) | 2023-04-04 | 在共用外部场景下选能区别两个策略的行为轨迹，分开检验局部人评与完整排序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模仿真轨迹的可视评价，不改真实闭环 release gate |
| [Querying Large Language Models with SQL](https://arxiv.org/html/2304.00472v1) | 2023-04-04 | 将 LLM 生成/补全事实与传统关系运算分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只有单键、指定只读查询的原型，未改变可验证数据源的取证门槛 |
| [Reference-free Text Quality Evaluation](https://arxiv.org/html/2304.00723v1) | 2023-04-04 | 相同生成质量的人类参照下，单样本打分与成对偏好不具同等可靠性；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [相关性比较的参照与人口](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口) |
| [SparDL](https://arxiv.org/html/2304.00737v1) | 2023-04-04 | 在稀疏分片规约中重新限额并按实际丢弃点保存残差；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36 中途裁剪](../../../../books/part-04-training-system/36-distributed-training.md#通信压缩必须把编解码写进-critical-path)，独立 POST 通过 |
| [Measuring and Manipulating Knowledge Representations](https://arxiv.org/html/2304.00740v1) | 2023-04-04 | 将事实可读性和局部隐状态对续写的因果效果分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定 GPT-J 隐状态干预的行为测量，不把激活写入等同全网知识编辑 |
| [KALE](https://arxiv.org/html/2304.01016v1) | 2023-04-04 | 在原文档空间中重新对齐裁剪过的线上查询塔；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-RAG`，[Ch76 查询塔](../../../../books/part-07-agent/76-rag.md#条件表示随消费者变化旧对象向量不自动兼容)，独立 POST 通过 |
| [RPTQ](https://arxiv.org/html/2304.01089v1) | 2023-04-04 | 对齐量化组的范围差异并将布局置换并入生产者/消费者算子；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49 分组与布局](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算)，独立 POST 通过 |
| [LLMMaps](https://arxiv.org/html/2304.00457v1) | 2023-04-04 | 用固定叶类统计空白与不均衡覆盖，区分总体答题率和子域分母；2 + 1 + 2 = 5 | 标准完成 | 仅报告：少量受访者及自动分派标签只证诊断方式，不新增长期标签验收规则 |
| [Abstractors](https://arxiv.org/html/2304.00195v1) | 2023-04-04 | 用对象产生 Q/K、独立符号载荷作 V，让关系而非对象内容经该头读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控合成任务证据，不据此改通用注意力设计或推理预算 |
| [Adaptive Skill Coordination](https://arxiv.org/html/2304.00410v1#S6.SS2) | 2023-04-04 | 相同模拟任务比较改原技能与保原技能后加纠偏的反侧；2 + 2 + 2 = 6 | 深入完成 | 仅报告：不重复先行官方实机说明；这一模拟差额不新增实际部署结论 |
| [LASP v2](https://arxiv.org/html/2210.01115v2#S4.T2) | 2023-04-04 | 重要修订：模板分组与共享偏移新增同协议分项；不重复评分 | 深入完成 | 仅报告：词表可见性不同，不重列初版也不主张广泛零样本收益 |
| [Q-DETR](https://arxiv.org/html/2304.00253v1) | 2023-04-04 | 分开低位检测的 query 分布修正与教师前景监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定 DETR 量化与检测协议，计算量不是实机加速 |
| [Supertoken Video Transformer](https://arxiv.org/html/2304.00325v1) | 2023-04-04 | 在视频骨干中按局部语义汇池并保留部分原 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定识别工作点，不能把汇池理论量当墙钟 |
| [SAVC](https://arxiv.org/html/2304.00426v1) | 2023-04-04 | 预设变换产生虚拟类，使冻结增量课表保留新类表示空间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分项不改通用重放与训练费用判断 |
| [DropMAE](https://arxiv.org/html/2304.00571v1) | 2023-04-04 | 用选择性同帧 attention dropout 改变跨帧预训读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测视频和对象追踪，不给真时序对应保证 |
| [Scene Graph Similarity](https://arxiv.org/html/2304.00590v1) | 2023-04-04 | 比较结构关系与带坐标查询的图像检索，分开 triplet 和图库评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依图节点、框与所测图库，不改任务无关的检索验收 |
| [Constructive Assimilation](https://arxiv.org/html/2304.00601v1) | 2023-04-04 | 生成视图替换专家视图和作第三视图的相反效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练视图、数量与生成费用不相同，保反侧 |
| [AUDIT](https://arxiv.org/html/2304.00830v1) | 2023-04-04 | 联合消费源音频与编辑意图，监督编辑及未编辑区域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通非音乐声音的论文文本与合成协议，不给无损或跨任务保证 |
| [RePAST](https://arxiv.org/html/2304.00947v1) | 2023-04-04 | 在 attention 内用成对相对姿态替固定参考坐标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定姿态与合成场景，不推广到真实几何或未知标定 |
| [RegionPLC](https://arxiv.org/html/2304.00962v1) | 2023-04-04 | 把图像区域派生文字投向三维点级而非整场景；2 + 2 + 2 = 6 | 标准完成 | 仅报告：教师、校准与前景人口不可省略，不用作线上总成本结论 |
| [QUADRo](https://arxiv.org/html/2304.01003v1) | 2023-04-04 | 让存量答案参与索引检索与重排序，区别于仅匹配问题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限问答库、固定候选与标签，不把命中率当事实正确 |
| [ReMoDiffuse](https://arxiv.org/html/2304.01116v1) | 2023-04-04 | 将文本和时长近邻选择与去噪读取检索资料分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通运动片段生成，无真实动作可执行或预算保证 |
| [Iterative Diffusion Bridge Mixture](https://arxiv.org/pdf/2304.00917v1) | 2023-04-04 | 用桥混合改参考动态，并对较粗离散化单独实测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：高斯理论、近似训练及 CIFAR-10 各自成立域不混并 |
| [Self-Guided Diffusion v2](https://arxiv.org/html/2210.06462v2#S4.SS1) | 2023-04-04 | 重要修订：增加条件簇扰动和 256² latent 对照；不重复评分 | 深入完成 | 仅报告：所测簇和潜空间配置，不把旧生成机制重新采用 |
| [ReVeaL v2](https://arxiv.org/html/2212.05221v2#S4.T3) | 2023-04-04 | 重要修订：将可训练、冻结设备权重与 CPU/磁盘检索状态分账；不重复评分 | 深入完成 | 仅报告：按位宽估算，不当作线上驻留或访问成本实测 |
| [RVT v2](https://arxiv.org/html/2212.05598v2#S4.T6) | 2023-04-04 | 重要修订：区分旧 backbone-only 括号值和新版完整 forward 的 eager/JIT；不重复评分 | 深入完成 | 仅报告：指定 T4 模型及分辨率，非冷启动或端到端传感时延 |

## 4. 证据与知识整合

### [Dense Sparse Retrieval](https://arxiv.org/html/2304.00114v1)

[§3.2–3.4、§4 与 App. B](https://arxiv.org/html/2304.00114v1#S3)比较预先剪好的 oBERT 90% 非结构化 / 80% 块稀疏与稠密 BERT 编码器，仍用 Tevatron 稠密向量检索。局部检索精度因数据、稀疏结构和量化而变；单纯换 PyTorch 到 DeepSparse 已有显著时差，不能归给稀疏。实测是 Xeon 6238R、6500 条查询、batch 1、最大 32 token 的编码时间，5 次均值，不是索引搜索、网络服务或端到端延迟。

### [Vision Transformers with Mixed-Resolution Tokenization](https://arxiv.org/html/2304.00287v1)

[§3.1–3.2、§4.2–4.4](https://arxiv.org/html/2304.00287v1#S4)以四叉树将全图作为不同大小的非重叠 patch，统一 resize/共享投影并取中心 2D 位置；特征差异评分优于像素模糊分数。ViT-Base/Large 从同一骨干适配，对比分别控制 patch 数、GMAC 或论文实测时延，闭合的是 ImageNet 分类附近的质量–成本切片。特征 scorer 本身要推理和处理图像，知道真实类别的 Grad-CAM 属 oracle；不能选 oracle 当部署默认，更不保证检测、分割或小数据全胜。

### [Contrasting Behaviour Summaries](https://arxiv.org/html/2304.00367v1)

[§III–V](https://arxiv.org/html/2304.00367v1#S3)以耦合仿真给两策略施加同一外部场景变化，结合逐步动作差与最终状态差选择视频；和按固定顺序取样的 N-first 对照。40 名参与者在两个模拟人群导航场景的两两优选和三策略完整排序任务中，二者难度和正确率不同；意见打分不证明策略本身提高，搜索出的反差样本也不是运行人口分布或真实安全结果。每对策略均需仿真搜索和人工查看。

### [Querying Large Language Models with SQL](https://arxiv.org/html/2304.00472v1)

[§3–5](https://arxiv.org/html/2304.00472v1#S4)用 LLM 专用叶节点取得键与缺失属性，再用传统运算处理已物化数据。原型要求有意义的 schema 标签和单属性键；46 条适合常识提取的 Spider 子查询对照中，手工值正确性仅核 ChatGPT。生成行缺失、歧义及跨格式 join 仍失真，型别吻合不认证事实或全集，调用预算也随元组数量增长。只采用正常只读查询的角色分离，不读或使用攻击流程。

### [Reference-free Text Quality Evaluation](https://arxiv.org/html/2304.00723v1)

[§2–5](https://arxiv.org/html/2304.00723v1#S4)分别以显式分数、yes/no 置信和成对直接比较对照标注。SummEval 抽 20 篇、成对各来源抽 200 对，Spearman/Pearson、Kendall tau-b 对应不同对象，分母不可互当。指定模型的显式分数在许多切片更贴近人类，但直接两两比较受次序与解码影响，文本改写等有强参考型基线；不推广为所有模型、提示、解码均同向或稳定人评替代。

### [SparDL](https://arxiv.org/html/2304.00737v1)

[§3.1–3.3、§4.1.1–4.1.3](https://arxiv.org/html/2304.00737v1#S3)将每层分片后的 top-k 移到下一次发送前，限制多节点相加后的支持集增长；本地残差与汇总过程中产生的残差区分，后者可由执行裁剪的 worker 保存，不需要发回原生成者。非二次幂 Bruck 分支不能直接逐步 top-k，否则相同块因压缩顺序不同而不一致。实测是 6 台各 RTX 2080 Ti/GbE、1% 密度的单 batch 更新与选定任务最终精度；额外 COO 索引、重复筛选、残差驻留与到同质量的时间都必须算，不给高带宽 LLM 集群净速或等价更新结论。

### [Measuring and Manipulating Knowledge Representations](https://arxiv.org/html/2304.00740v1)

[§2、§4.1–4.2、§5](https://arxiv.org/html/2304.00740v1#S4)用 GPT-J 的单层单实体 token 上训练仿射变换；目标由变换后实际续写概率决定，不是读出线性 probe 的参数。职业先验与文本提示冲突及关系更改的对照检验了目标概率和附近分布；保留项、选层、已知位置和目标语料限制效果，不证明任意语境泛化、全模型知识持久编辑或见到正确输出即找到唯一解释。

### [KALE](https://arxiv.org/html/2304.01016v1)

[§3.1–3.2、§4.1–4.3](https://arxiv.org/html/2304.01016v1#S4)冻结训练好的文档塔及原索引，只裁线上查询侧再对齐旧空间；五个 passage 数据集同原索引对照原查询、直接剪枝和 KALE。浅模型和小 recall set 的差距可被缩小，却不等于重新联合训练的同尺寸双塔；SQuAD 比 SciFact 更难压。硬件口径是 Xeon/ONNX 和 T4/PyTorch 的单条 query 编码，不含索引查询；训练校准和版本回归仍计费。

### [RPTQ](https://arxiv.org/html/2304.01089v1)

[§4.1–4.2、§5.1–5.4](https://arxiv.org/html/2304.01089v1#S4)按校准的每通道 min/max 聚类，配置组内 scale 和零点，令 LayerNorm 按新布局输出并重排相邻权重轴。Q/K 点积必须同一置换，残差相加恢复原次序；不把物理重排代价当自动消除。精确 OPT 对照分开全激活和仅低比特 KV，GPTQ 管权重，LayerNorm/Softmax 等仍用更高位。§5 的内存估算、模型质量与服务瓶颈分报，不能从某个 KV 3-bit 切片推出通用 3-bit GPU 算子或端到端速度。

### [LLMMaps](https://arxiv.org/html/2304.00457v1)

v1 §§3.1–3.2、6–7 将固定领域树的叶类分派到现有 QA，保留子域题数、空叶和准确率。三位领域使用者辨出若干相关分支题集不足或未覆盖，四位开发者的访谈另问可理解与使用性；这些不是自动标签准确率，也不是下游错误减少。只采用总体分数掩盖样本构成这个诊断，不用自评难度权重作已校准幻觉度量。

### [Abstractors](https://arxiv.org/html/2304.00195v1)

v1 §§2.1、3.2、5.1–5.2：Q/K 读取对象，V 来自独立的可训练符号，不随该对象内容直接变化；关系权重聚合符号，下游再读取。固定 8D 对象的排序实验按训练集大小做十次比较，Transformer 对照同隐宽与头数；附另一个受控关系任务。额外层和人工关系人口不等同算力，不能据此认证一般推理或唯一关系表示。

### [Adaptive Skill Coordination](https://arxiv.org/html/2304.00410v1#S6.SS2)

v1 §VI-B 的 1,500 次模拟整理 episode 中，完整 ASC、去纠偏与直接按相同奖励微调技能分别 94.9%、92.3%、43.9%。该组未出现在已核 03-31 Meta 公开博客，后者的实机 59/60 不重列；同奖励不等同训练预算。只支持在这组模拟环境中保留原技能并隔离纠偏这一设计判断，不外推实机或安全性。

### [LASP v2](https://arxiv.org/html/2210.01115v2#S4.T2)

[v1](https://arxiv.org/html/2210.01115v1#S3)已有文字到文字监督与虚拟类，v2 §§3.3–3.5/Table 2 另给出按模板分组及 LayerNorm 适配后的共享偏移对照，不重复计原机制。大词表 distractor 评价中 LASP-V 训练已看到对照名称，不能当作同可见性的新类泛化对比。

### [Q-DETR](https://arxiv.org/html/2304.00253v1)

v1 §§4–5/Tables 2–3 将量化后的 learned query 分布及教师前景 query 匹配分别核。PASCAL VOC 的 4-4-8 配置 baseline/DA/FQM/合用 AP50 78.0/78.8/81.5/82.7；COCO DETR-R50 同位宽 AP 34.1→39.4，但 FP32 仍 42.0。全量模仿在 Fig. 5a 也可退。OPs 和储存量是协议估算，不是指定设备检测墙钟。

### [Supertoken Video Transformer](https://arxiv.org/html/2304.00325v1)

v1 §§III-B、IV-A/C：在骨干层之间按原型匹配与局部分组重聚合，必要时保留原 token；不是改输入 patch 尺度。MAE-ViT-L 与 SPM16 的 top-1 为 72.1/71.7，表报 `598×3×1`／`473×3×1` GFLOPs，视图因子相同。轻量工作点会跌点，额外排序、汇池与执行布局均要计费。

### [SAVC](https://arxiv.org/html/2304.00426v1)

v1 §§3.2–3.4、4.3/Table 3 以语义变换构造虚拟类别，并在冻结增量协议里区分 CE、监督式对比、虚拟类、多裁剪、微调的步进对照。miniImageNet 的逐会话比较只支持这组旧/新类别划分，合用项同时改变增强、课表和训练投入；不作普遍避免遗忘或优于任何回放承诺。

### [DropMAE](https://arxiv.org/html/2304.00571v1)

v1 §6/App. L 的 ViT-B/16、K400 400 epoch 消融中，同 0.1 dropout 比随机与自适应同帧抑制，GOT-10k 的 Appendix Table 13 分数为 71.7/73.2，列名 AUC 与正文采用的 AO 标法有歧义，不径改口径。静态取 K400 帧是 Appendix Table 12 的另一对照（70.4）。保留预训练/微调的数据域差，不能把额外预训练与时间对应对照混用。

### [Scene Graph Similarity](https://arxiv.org/html/2304.00590v1)

v1 §§5.3–5.5/Tables 2–4：有框和无框的图查询共享部分语义，但约束不同。Open Images 的真值图检索 R-Precision@100 为 55.4/73.4（无框/有框）；模型生成图的 triplet/检测评价不是同一分母，空间提示本身附加输入权限。Transformer 去结构编码变差，保图结构有效的局部对照，不把检索分数视为每条边正确。

### [Constructive Assimilation](https://arxiv.org/html/2304.00601v1)

v1 §§3–5/Table 1：合成视图替换一个专家视图时，W-search 的 CIFAR10 91.86 低于两个专家视图 92.04，但 TinyImageNet 为 51.08 对 47.48；保留双专家再加视图则另报 92.90/51.05。训练目标、视图数与离线生成、搜索费用共同变化，同一模型名称不代表等算力。

### [AUDIT](https://arxiv.org/html/2304.00830v1)

v1 §§3、4/Tables 4–5：以源音频、编辑说明和成对目标训练，普通声音补全可用编辑指令而不必给完整文字描述。补全对照保 FD、KL、LSD 的定义，作者模型只给任务指令仍接近带完整 caption 的变体；整体距离及人评不独立验证未编辑段逐样本一致，合成编辑也可能改变背景。这段只作普通非音乐声音的文本证据，不读取或生成媒体、不纳入其他用途。

### [RePAST](https://arxiv.org/html/2304.00947v1)

v1 §§3–4 以相机/射线的成对相对关系约束 self/cross attention，不靠指定第一个参考相机设全局原点。相同合成场景对照 SRT/RePAST 的 PSNR 24.61/24.89，SSIM .784/.794，LPIPS .223/.202；证明已知姿态给定条件下的比较，不等模型能从像素恢复正确姿态、尺度或真实遮挡面。

### [RegionPLC](https://arxiv.org/html/2304.00962v1)

v1 §§3–4/Tables 5、7 将局部 2D 文字监督通过点与像素的对应供 3D 对比。OpenScene-3D 同行基线 57.9 mIoU、24.8 训练小时，补短区域 caption 为 60.0、25.5 小时；前景协议与含基类标注协议不可合并。投影校准、区域教师、额外训练及存储仍要计费，分割改善不认证真实位置。

### [QUADRo](https://arxiv.org/html/2304.01003v1)

v1 §§3、5.7/Table 4 分查 question-only 与编码已有问答对，再由候选选择器判断。使用同端到端评价移除答案相关监督时，Quora/NQ/TriviaQA 从 58.0/50.5/29.3 到 50.0/45.0/25.3；并非真值答案都正确，人工标注也偏问题相似。全库 6.3M 不可能逐项跑此重排器，库覆盖与拒答仍单独验。

### [ReMoDiffuse](https://arxiv.org/html/2304.01116v1)

v1 §§3、4.4/Fig. 6/Table 4 让文本相似与目标序列长度分别影响近邻，再用 cross-attention 读入去噪。Fig. 6 把检索出的片段直接拿来算 FID，是近邻质量，不是生成输出；Table 4 才对读入分项。保普通动作库、时长代理与指导系数，不能据 FID 认证物理可执行或快捷。

### [Iterative Diffusion Bridge Mixture](https://arxiv.org/pdf/2304.00917v1)

v1 Table 1 的高斯理想迭代与[确版 PDF p.26](https://arxiv.org/pdf/2304.00917v1#page=26) §5.3/Figs. 6–7 邻段的 CIFAR-10 实验分开。布朗扩散桥混合与 SGM 在 `Δt=1/25、1/100` 下的 FID 分别为 `93.7/14.0` 对 `420.3/18.3`，最细网格为 `12.1/12.0`（正文印作 `1/000`，图示网格为 `10^-3`）。粗步优势到细步消失；不拿理想迭代、近似神经网络或离散步数证明端到端速度。只采用确版方法和数值。

### [Self-Guided Diffusion v2](https://arxiv.org/html/2210.06462v2#S4.SS1)

[v1](https://arxiv.org/html/2210.06462v1)已有簇、框和掩码条件。v2 Fig. 3 在 CIFAR100 固定 400 个簇并扰动归属，Table 3 的 256² latent ImageNet-100 为自标簇 16.1、真实类 21.2、无条件 42.1 FID；LSUN-Churches 15.2/19.2 没有真实类分支。条件粒度带来的信息与扰乱标签不能互推；外部特征、聚类、tokenizer 仍付费。低分辨率的存量表数值另有改报，不拿跨版数值归因。

### [ReVeaL v2](https://arxiv.org/html/2212.05221v2#S4.T3)

[v1 OK-VQA](https://arxiv.org/html/2212.05221v1)已报 59.1 与 2.1B 可训练参数；v2 Table 3 保该分数，将数字改作 bf16 假设的设备可训练 4.2 GB、设备冻结 10 GB、CPU/磁盘 993 GB。最后一项不是 GPU 参数显存；表未测峰值、访问费用、检索延迟或吞吐，不能拿小可训练参数排整套部署预算。

### [RVT v2](https://arxiv.org/html/2212.05598v2#S4.T6)

[v1 Table 6](https://arxiv.org/html/2212.05598v1#S4.T6)括号给 backbone-only、无检测头，不能和 v2 的 `torch.compile` 完整 forward 对减。v2 同 T4、batch 1 RVT-B 的 Gen1 eager/JIT 10.2/3.7 ms，1 Mpx 11.9/6.1 ms；保模型规模和分辨率，该值既不含冷编译，也不是帧事件到产出或实际控制的实测。

## 5. 缺口与下一步

**本窗终态保留项。** §2 受阻的机构档案不用于正面证据、Books 或无遗漏断言；取得按北京 04-04 裁切的第一方目录或具名发布后定点重开对应源，混元仍限用户授权恢复。若取得带日期可读的早期 ASC 全文，只定点重开该模拟对照是否已披露；不以当前 FAIR 下载 403 或卡片日期判断历史全文。

## 6. 复核

复核者：主协调，非本日报及书稿作者

结论：通过

[整日独立复核](../_sources/daily-20230405/FINAL_INDEPENDENT.md)核实际原榜、28 个家族及处置、四项确版差额、Baize/ASC 的发布边界和代表性排除。按回执修正 DropMAE、IDBM 的定位，并明确 Supertoken 的视图因子。[三处 Books 实际写后](../_sources/daily-20230405/BOOKS_POST_INDEPENDENT.md)均通过，未重扫已核正文或把抽检当作全榜全文。
