# Daily Research — 2023-02-01

**规范：** V3
**窗口：** 2023-01-31 ～ 2023-01-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:19:23+08:00

## 1. 结论

本窗的共同问题是：接口变小或训练改动变少时，原系统的代价被移到哪里？学习数据—噪声配对不等于改求解器，固定视觉读口仍要学会被冻结的语言模型消费，冻结读者的检索训练则把成本移到文档评分和多次前向。量化质量也不能代真正低精度执行。按当窗公告、关键比对及第一方发布核证；具体历史目录缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 的 1,492 条按原时区定窗，1 项 [AI classifier](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/)；正文标 January 31 | 已检查 | 可见 RSS 切片，不代机构历史 Research 目录 |
| SRC-ANTHROPIC | [现行 Research](https://www.anthropic.com/research) 200、精确日历史 CDX 空，News RSS 路径 404；官方相邻具名 [Superposition](https://www.anthropic.com/research/superposition-memorization-and-double-descent) 为 01-05 | 受阻 | 缺同期有界发布题录，空索引不证无发布 |
| SRC-GOOGLE-AI | [定窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-01-30T16%3A00%3A00Z&published-max=2023-01-31T16%3A00%3A00Z&max-results=50) 实见 `totalResults=0`；[Google Publications 真回放](https://web.archive.org/web/20230131111850id_/https://research.google/pubs/) 的内嵌数据现址 404，精确 CDX 空；DeepMind 现行入口 200、同期历史精确入口未见捕获 | 受阻 | Atom 不代 Publications 或 DeepMind 研究目录 |
| SRC-META-AI | [Newsroom 日期切片](https://about.fb.com/wp-json/wp/v2/posts?after=2023-01-30T00:00:00&before=2023-02-01T23:59:59&per_page=100&_fields=link,date,date_gmt,title)唯一结果折算窗外；[FAIR 01-31 Publications 原回放](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/)首 10 张卡，最近夹窗标记 01-11 与 02-07；其分页同期存档未取回 | 受阻 | 后补记录和不完整分页不可用来证明逐日零发布 |
| SRC-QWEN | [阿里云通义千问具名发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 明示 2023-04-11；[官方 Qwen 仓](https://api.github.com/repos/QwenLM/Qwen) 2023-08-03 创建 | 不适用 | 仅目标 Qwen 发布线，不外推阿里既有研究 |
| SRC-DEEPSEEK | [现名官方 GitHub 组织](https://api.github.com/orgs/deepseek-ai) 2023-10-18 创建，后年内 [DeepSeek-Coder 发布线](https://github.com/deepseek-ai/DeepSeek-Coder#news) 窗外；旧官方站的目标窗未取得可读研究目录 | 受阻 | 公开仓和已知后发模型不能否定官网同期研究 |
| SRC-MOONSHOT | [官方仓组织元数据](https://api.github.com/orgs/MoonshotAI) 2023-03-28 创建；[Kimi Platform Blog](https://platform.kimi.com/blog)属于其后续发布线 | 不适用 | 不把组织建仓日当成立或全球首发日期 |
| SRC-TENCENT-HUNYUAN | 用户已暂停，未访问 | 受阻 | 用户解除暂停再定点检查 |
| SRC-ZAI | [Research 现档](https://www.zhipuai.cn/zh/research) HTTP 200 但非同期；[GLM-130B 定窗公开仓](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-01-30T16%3A00%3A00Z&until=2023-01-31T15%3A59%3A59Z&per_page=100) 及 ChatGLM-6B 定点均空 | 受阻 | 无同期研究目录，单仓记录不代机构首公开 |
| SRC-BYTEDANCE-SEED | [官方 2023 年 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 论文/博客×US/CN，11/0/0/0 至末页，核原日期本窗零 | 已检查 | 可见 2023 年档切片 |
| SRC-BAIDU-ERNIE | [官方现行技术 Blog](https://ernie.baidu.com/blog/zh/)可达，可见题录晚于本窗；[官方仓 develop 分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-01-30T16%3A00%3A00Z&until=2023-01-31T15%3A59%3A59Z&per_page=100) 历史日实返空 | 受阻 | 单分支不代同期文心研究目录 |
| SRC-XIAOMI-MIMO | [小米正式披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3) 首代 MiMo 于 2025 年 4 月开源，只判断 MiMo 模型线 | 不适用 | 不外推集团同期其它研究 |
| SRC-MINIMAX | [官方公司披露](https://ir.minimax.io/corporate-information/company-profile)成立于 2022；中英 Blog、Agent Tech Blog 实查现行切片，公开 GitHub 仓按创建升序首项为 2025 | 受阻 | 现档不覆盖目标日，不能按最早可见仓判断公司从未发布 |
| SRC-ARXIV | 两份[原公告实体](../_sources/daily-20230201/DISCOVERY.md#arxiv-原件)锁定 565 New、79 Cross、373 Replace，同序 1,017 个唯一 ID 至末页；按主题处理拟入和重要修订，DataCite 至第 5 页用于查漏 | 已检查 | 指向本窗可见榜单和已核材料，不从宽榜数推出全部符合主题或全网无遗漏 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Minimizing Trajectory Curvature v1](https://arxiv.org/html/2301.12003v1) | 2023-01-31 | 学习数据—噪声耦合以改变向量场与粗时间离散的可行性；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 配对论证](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向)，学习配对仍须验部署先验 |
| [Understanding Very Large Language Models on Dialog Evaluation v1](https://arxiv.org/html/2301.12004v1) | 2023-01-31 | 同评估模型在轮级和会话级随示例选法可反向变化；2+1+2=5 | 标准完成 | 仅报告：受测对话人口及人评相关性不定义通用评估器 |
| [EmbedDistill v1](https://arxiv.org/html/2301.12005v1) | 2023-01-31 | 让小查询端匹配教师几何并复用文档向量；联合教师的中间输出另验；2+2+2=6 | 深入完成 | 整合：`AGENT-RAG` [Ch76 检索表示](../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收) 区分成对监督与可独立建索引向量 |
| [Understanding INT4 Quantization for Transformer Models v1](https://arxiv.org/html/2301.12017v1) | 2023-01-31 | 质量可行与有加速核是双门槛，不同架构同 W4A4 的结果不等价；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化的执行门槛](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)分开质量、可用 kernel、形状和实际成本 |
| [BLIP-2 v1](https://arxiv.org/html/2301.12597v1) | 2023-01-31 | 用训练过的定长视觉读取接口连接冻结两端，分阶段对齐和接入生成；3+2+3=8 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 Cross-attention fusion](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion)，把槽位容量与读取接口的两阶段训练分开 |
| [RePlug v1](https://arxiv.org/html/2301.12652v1) | 2023-01-31 | 分文档运行冻结模型，在词表概率上融合；用似然而非层内梯度训练检索器；3+2+3=8 | 深入完成 | 整合：`AGENT-RAG` [Ch76 效用监督](../../../../books/part-07-agent/76-rag.md#效用监督必须绑定指定-reader-与反馈人口)，给出冻结 reader 的离线教师和部署混合两条接口 |
| [OpenAI AI classifier](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/) | 2023-01-31 | 文本来源单点判别同时有低召回和误报，不能当单一处置依据；2+2+2=6 | 标准完成 | 仅报告：作者英文挑战集及有限训练披露，非通用溯源或质量工具 |
| [DECKARD v1](https://arxiv.org/html/2301.12050v1) | 2023-01-31 | 把语言给出的子目标依赖与环境验证的边分开，对错误先验可回滚；2+2+2=6 | 标准完成 | 仅报告：Minecraft 库存与动作可观测假设很强，不取代环境反馈 |
| [Semantic Guidance v1](https://arxiv.org/html/2301.12247v1) | 2023-01-31 | 冻结图像扩散模型并分开多个概念的去噪导向与时间门控；2+2+2=6 | 标准完成 | 仅报告：局部属性证据不证明通用组合编辑或无额外推理 |
| [MQAG v1](https://arxiv.org/html/2301.12307v1) | 2023-01-31 | 用同一多选题的答案分布看摘要信息，而不是对齐答案片段；2+2+2=6 | 标准完成 | 仅报告：题目和选项决定可检测差异，和外部事实及流畅度分开 |
| [Pipe-BD v1](https://arxiv.org/html/2301.12443v1) | 2023-01-31 | 接力冻结教师激活，学生块因目标独立而能各自更新；3+2+2=7 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 局部目标分支](../../../../books/part-04-training-system/38-pipeline-parallel.md#改变精确求值与更新目标的替代分支)，补学生块何时解除互等 |
| [Attention Map Reuse v1](https://arxiv.org/html/2301.12444v1) | 2023-01-31 | 相邻块共享已算路由图但仍读取各层 value，不同于跨 token 缓存；2+2+2=6 | 标准完成 | 仅报告：这是适配模型的一条计算路径，不是通用无损推理优化 |
| [Vision-Language Relabeling for Embodied Agents v1](https://arxiv.org/html/2301.12507v1) | 2023-01-31 | 把已发生的轨迹按实际达成目标重新标记，标签准确率与精确率不互代；2+2+2=6 | 标准完成 | 仅报告：特定模拟任务和训练标注，不用 VLM 判定真实动作安全 |
| [Specializing Smaller Language Models v1](https://arxiv.org/html/2301.12726v1) | 2023-01-31 | 把微调目标、相邻算题泛化和通用推理退步作为并列读数；2+2+2=6 | 标准完成 | 仅报告：给定教师采样与提示评价，不能以分数变化判普遍推理上限 |
| [SMDP Dynamic Batching v1](https://arxiv.org/html/2301.12865v1) | 2023-01-31 | 独立选择继续等待还是派发批，显式联立延迟与能耗；2+2+2=6 | 标准完成 | 仅报告：同类请求、不可抢占批与均值目标，不等 LLM token 级调度 |
| [Quantifying Context Mixing v1](https://arxiv.org/html/2301.12971v1) | 2023-01-31 | 用固定 Q/K 下的 value 消融检查表示改变，分开 cue 对齐与输出忠实；2+2+2=6 | 标准完成 | 仅报告：文本 encoder 及有限语法、遮蔽代理，不认证通用因果解释 |
| [Slot Attention via Optimal Transport Costs v1](https://arxiv.org/html/2301.13197v1) | 2023-01-31 | 先扰动再优化匹配代价打破相同槽的平局，不只是调低分配温度；2+2+2=6 | 标准完成 | 仅报告：有限槽与普通视觉数据，不等通用世界状态跟踪 |
| [Minority Guidance v1](https://arxiv.org/html/2301.12334v1) | 2023-01-31 | 用扰动后重建差提出采样稀有度，以另训分类器改变采样；2+2+2=6 | 标准完成 | 仅报告：代理依赖生成器和感知度量，不是数据分布真实密度 |
| [AudioLDM v1](https://arxiv.org/html/2301.12503v1) | 2023-01-31 | 用对齐后的音频侧表示训练生成器，部署换到文字侧；2+2+2=6 | 标准完成 | 仅报告：固定音文表示下训练/消费分责的有限环境声对照 |
| [Tagging before Alignment v1](https://arxiv.org/html/2301.12644v1) | 2023-01-31 | 在不删原视频帧特征时加入辅助标签作跨模态对齐锚；2+1+2=5 | 标准完成 | 仅报告：检测器标签和检索分数都不升级为独立事实 |
| [Make-An-Audio v1](https://arxiv.org/html/2301.12661v1) | 2023-01-31 | 通过描述、召回和兼容性评分为未配文环境声补标签，再单独组合概念；2+2+2=6 | 标准完成 | 仅报告：用于训练数据扩充的局部对照，不确认声音内容或重现作品 |
| [Crawling the Internal Knowledge-Base of Language Models v1](https://arxiv.org/html/2301.12810v1) | 2023-01-31 | 可将关系提案、问法一致、未知和对象产出拆开；精度与输出事实数反向；2+1+2=5 | 标准完成 | 仅报告：输出探针不是参数知识的可逆列表，未赋外部事实权限 |
| [ERA-Solver v1](https://arxiv.org/html/2301.12935v1) | 2023-01-31 | 插值使用的历史预测可根据误差代理选择，不强制取最近几步；2+2+2=6 | 标准完成 | 仅报告：静态图像、指定 solver/NFE，代理和阶数不授误差证书 |
| [GALIP v1](https://arxiv.org/html/2301.12959v1) | 2023-01-31 | 冻结图文模型既能给判别器提供图像特征，也能消费生成侧桥接特征；2+2+2=6 | 标准完成 | 仅报告：训练数据和已预训练资产与比较对象不同，不是少标注通用替代 |
| [Looped Transformers v1](https://arxiv.org/html/2301.13196v1) | 2023-01-31 | 外层循环、显式状态和已构造权重可补计算步数，不能归作单前向能力；2+2+2=6 | 标准完成 | 仅报告：表达性构造不证明普通训练学出程序、其算力或可靠性 |
| [Learning to Speak from Text v1](https://arxiv.org/html/2301.12596v1) | 2023-01-31 | 目标语种无配对声音不等没有文本和说话人先验；2+2+2=6 | 标准完成 | 仅报告：语音接口的迁移边界，不外推真实身份或任意语言质量 |
| [Supervision Complexity and its Role in Knowledge Distillation v1](https://arxiv.org/html/2301.12245v1) | 2023-01-31 | 用学生核对教师监督可拟合性建模，再比较最终教师与逐步教师；2+2+2=6 | 标准完成 | 仅报告：核条件与有限分类对照，不证明所有学生都应消费更早教师 |
| [OPTICAL v1](https://arxiv.org/html/2301.12566v1) | 2023-01-31 | 用平行句训练跨语言表示对齐，把首次召回与低资源重排差分开；2+2+2=6 | 标准完成 | 仅报告：只在翻译查询及所用英语集合下核迁移，不改变索引兼容的要求 |
| [Schema-Guided Semantic Accuracy v1](https://arxiv.org/html/2301.12568v1) | 2023-01-31 | 将对话动作和槽定义组成评价断言，发现精确字符串指标的盲区；2+2+2=6 | 标准完成 | 仅报告：只验给定 schema 的语义覆盖，不判开放域事实或真实执行 |
| [Knowledge Distillation vs Label Smoothing v1](https://arxiv.org/html/2301.12609v1) | 2023-01-31 | 学习教师分布和用均匀软标签能反向改变学生平均预测熵；2+1+2=5 | 标准完成 | 仅报告：结果与教师容量、温度及数据有关，熵不等于校准 |
| [Facet-Constrained Clarifying Question Generation v1](https://arxiv.org/html/2301.12660v1) | 2023-01-31 | 先声明歧义的具体方面再生成和排名问题，和直接问泛问题分开；2+1+2=5 | 标准完成 | 仅报告：以已给 facet 为主要输入的离线评价，不是已解决意图识别 |
| [Student-Teacher Deviations v1](https://arxiv.org/html/2301.12923v1) | 2023-01-31 | 训练后段才切到蒸馏也可恢复部分收益，同时说明低置信点与任务反退；2+2+2=6 | 标准完成 | 仅报告：局部分类结论，不以低拟合程度证明通用抗噪或参数可解释 |
| [Exploration with Soft Commonsense Constraints v1](https://arxiv.org/html/2301.13166v1) | 2023-01-31 | 用语言先验为视觉地图的候选探索点打分，而非让语言模型直接给动作；2+2+2=6 | 标准完成 | 仅报告：受测室内仿真，路线、先验与实体检测不能证明真实行为 |
| [ByteTransformer v2](https://arxiv.org/html/2210.03052v2) | 2023-01-31 | 重要修订：新增变长优化从 BERT 迁移到三种 encoder 变体的支持和缺测边界；不重复评分 | 深入完成 | 仅报告：额外模型对照，不将 encoder 结果移作 decoder 性能 |
| [Complexity-Based Prompting v2](https://arxiv.org/html/2210.00720v2) | 2023-01-31 | 重要修订：新增小底座负对照及非数学评估，复杂示例无普遍收益；不重复评分 | 深入完成 | 仅报告：提示、模型和任务共变，不传播成涌现尺度阈值 |
| [OPT-IML v3](https://arxiv.org/html/2212.12017v3) | 2023-01-31 | 重要修订：补小尺度与任务细分读数，零样本和有示例及不同任务数不总同向；不重复评分 | 深入完成 | 仅报告：任务划分及目标变更须随配方记录，不重复旧指令微调知识 |
| [Discriminator Guidance v2](https://arxiv.org/html/2211.17091v2) | 2023-01-31 | 重要修订：补有限 NFE 反侧和跨 pixel/latent 的固定底座对照；不重复评分 | 深入完成 | 仅报告：需要另训判别器，且随采样有附加导数；不是免费改 solver |
| [Structured Diffusion Guidance v2](https://arxiv.org/html/2212.05032v2) | 2023-01-31 | 重要修订：补通用提示总体质量旁证与外部解析失败边界；不重复评分 | 深入完成 | 仅报告：总体生成质量和对象关系绑定不互相担保 |
| [Zero-shot-CoT v4](https://arxiv.org/html/2205.11916v4) | 2023-01-31 | 重要修订：纠正未披露 InstructGPT-3 参数量这一尺度前提；不重复评分 | 深入完成 | 仅报告：保留模型名称，不用系列别名拟合绝对参数阈值 |
| [Mega v3](https://arxiv.org/html/2209.10655v3) | 2023-01-31 | 重要修订：翻译数据标注和报告的双向对照更新；不重复评分 | 深入完成 | 仅报告：受测方向的质量边界不改变通用注意力或序列模型结论 |
| [SGD and Weight Decay Provably Induce a Low-Rank Bias v3](https://arxiv.org/html/2206.05794v3) | 2023-01-31 | 重要修订：改为有限迭代下近似秩与尾部历史的关系；不重复评分 | 深入完成 | 仅报告：特定 SGD 与权重衰减，不把近似秩等同 LoRA 宽度或泛化 |
| [Transformers Can Be Expressed In First-Order Logic with Majority v3](https://arxiv.org/html/2210.02671v3) | 2023-01-31 | 重要修订：细化重复有限子图的接线，明示因果掩码的方向条件；不重复评分 | 深入完成 | 仅报告：固定精度和深度的一次函数求值，不推整条自回归计算 |

## 4. 证据与知识整合

### [Minimizing Trajectory Curvature v1](https://arxiv.org/html/2301.12003v1)

§§3.1–3.3/Figs. 5–8 的曲率是速度相对端点直线的偏离代理，不是通常的微分几何量。用条件高斯训练数据—噪声映射，并以 KL 近似约束边缘；§5.2 中 `beta=1` 虽使轨迹近直，却因噪声边缘失配损害从部署先验起步的样本质量。§5.3/Table 1 的独立耦合和有学习耦合教师用 20/10 NFE，两个各用一次函数求值的学生 FID 为 6.25/4.41、误差 .0208/.0157。两套教师费和训练预算不等；曲率估计另外模拟 10,000 条 128 步轨迹。NFE 不是部署时延，不能独立归因给求解器或宣布同算力。已写入 [Ch24 Flow Matching](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向) 的端点配对论证并经写后复核。

### [Understanding Very Large Language Models on Dialog Evaluation v1](https://arxiv.org/html/2301.12004v1)

§3.3 与 §4/Tables 1–2 的 FED 同 TNLGv2 530B，轮级对平均人评的总体 Spearman：手选 .475、随机 .380、按上下文与回复检索示例 .514；会话级总体是手选 .688、随机 .570、只按上下文检索 .531。随机是三次均值，标准差分别 .01、.02；两种粒度的检索键不同，不是同一 BM25 变化的纯对照。底座间训练数据与规模共变，不据总体相关筛选全部维度或因果归给训练语料。

### [EmbedDistill v1](https://arxiv.org/html/2301.12005v1)

§§4、6/Tables 1、4、6：分数蒸馏上加可投影的嵌入对齐；从独立文档教师继承向量的方案只换查询端。MS MARCO dev 检索的 11.3M 查询端在继承文档向量后 MRR@10 为 30.3，配向量对齐 35.4，再加合成查询反为 34.8。重排 Table 6 的联合 CLS 直接匹配 33.0→32.4；另训包含双池化和 token 重建的教师才有 33.3→33.7 的对照，不是池化单变量消融。双池化输出仍来自同一 query–document 对，不是能独立调用或直接预编码的教师向量。离线训练、对齐和索引容量另付。

### [Understanding INT4 Quantization for Transformer Models v1](https://arxiv.org/html/2301.12017v1)

§2/Table 1 各自搜索 QAT 与蒸馏配方后，BERT-base 在 MNLI-m，FP32/对称 W4A4 分别 84.20/84.31；GPT2-base WikiText-2 的 PPL 为 21.02/27.28，非对称也只回到 25.99。§3 实测速是 BERT 特化路径，`(batch, seq)=(1,32)/(1,128)/(8,32)` 只量化 MLP 中间 GEMM 更好，较大形状才偏好四处同时量化；两条 attention 路径不同，也没有同口径 GPT 服务速度。§4 有单独训练的预/后归一化变体，小于无控制架构对比的歧义，仍不证明归一化位置是唯一或主要原因。限 W4A4，不外推 INT4 weight-only。

### [BLIP-2 v1](https://arxiv.org/html/2301.12597v1)

§§3.1–3.3/Figs. 2–3 用 32 个可学习 query 交叉读取冻结图像输出；第一阶段用不同 query/text mask 实现图文对比、匹配和图像条件文本生成；第二阶段把 query 输出投影为冻结语言模型的视觉 soft prompt。§4.2/Fig. 5 省略第一阶段时两个受测语言主干的零样本 VQA 较差，比 Table 1 跨架构/数据的 65.0 对 56.3 更接近阶段的消融。188M 与 10.2B 是表中可训练参数；不是总量或耗时。§4.3 的有监督 VQA 会解冻图像端，是另一协议；§5 未观察到上下文示例增益，不推出任何分辨率或长图文都可共用槽位数。

### [RePlug v1](https://arxiv.org/html/2301.12652v1)

§3.2 每篇检索文档独立拼上同一输入，按归一检索分加权各前向的**概率**，不是先拼所有文档或平均 logits。§4 从真实续写在各文档条件下的似然生成教师分布，只更新检索器，周期重编码并更新索引。Table 1 GPT-3 Davinci 175B 的 Pile 测试子集 BPB（bits per byte）为 0.80/0.77/0.75（原始/接检索/训练检索器）；Table 2 Codex 五示例 MMLU 68.3/71.4/71.8，另一口径。§7.1/Fig. 4 的 Curie 换成随机文档混合未改善 BPB。依赖同词表所需概率可取得，纯文本或截断 top-logprobs 不能当作精确接口；多前向、索引刷新及来源访问均付费，聚合得分不证明事实性。

### [OpenAI AI classifier](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/)

官方原文的 Training 与 Limitations：将同主题人写/模型写文本配对微调识别器，用置信等级而非可验证签名。英文挑战集在“可能 AI 写作”边界，正确标出的 AI 文本 26%，人写被错标 9%；两者分母不同，不是整个真实人群的 accuracy。低于 1,000 字符的文本、非英文与代码不可靠，不能单独用来决定来源或执行处置；数据细节和全线上费用未披露。官方网页后加的停用说明是窗外事件，不在这里作当日结果。

### [DECKARD v1](https://arxiv.org/html/2301.12050v1)

§§4–6/Table 2 用语言给出库存/子目标图猜测，再按游戏实际交互增删边并约束探索。作者的有/无语言先验配置学习同一游戏子目标报告 2.6M/32M 环境步；不能与其它观察、奖励或简化不同的游戏代理当公平算力排名。Table 1 全项目的配方 exact match 只有 55%，初始化不是事实；Fig. 6 注入错误有受控反馈，不证明任意错误可纠正。模型调用、先验、subpolicy 训练与验证均计费，仅为虚拟环境诊断。

### [Semantic Guidance v1](https://arxiv.org/html/2301.12247v1)

§§3.2、4、5：冻结扩散主干，额外概念文本产生对条件预测的差方向，按概念门控、尺度、分位稀疏和历史动量形成修正。只对作者示例的普通视觉属性看定性编辑和 Table 1–2 的汇总边界： success 仅在标注有共识的人口上计，多概念共存不等非目标内容保真；无新训练不消除条件预测、组合和步间状态成本。保留标准 CFG 作基线，不推出稳健的任意概念解耦。

### [MQAG v1](https://arxiv.org/html/2301.12307v1)

§§3–6/Table 1 用生成题目、共享选项和源/摘要两次答题分布来衡量信息差；一般检索不到的信息、问题质量和答案概率校准仍不同。XSum-Faith 中 MQAG-Sum 对 SpanQAG 的人评相关 .283/.200，但同表 QAG-CNNDM 上 BERTScore .584 高于 MQAG-Sum .461；Podcast 汇报还限定抽象摘要系统。源与摘要答题、人评和事实核验不能相互替代；50 题制备和多次打分要计入成本。

### [Pipe-BD v1](https://arxiv.org/html/2301.12443v1)

§IV/Fig. 3b–d：不同 worker 驻留成对教师/学生局部块，教师传播自己的激活给下一块；当前学生消费同一教师输入对齐该块输出，不需要其它学生块当前权重。局部反传完成即可更新，但新 step 仍等教师，epoch 边界须同步做整网验证。§VI/Table I、§VII/Table II 的单工作站 4×RTX A6000/PCIe 4.0 NAS ImageNet，作者列一轮 62m21s DP 对 14m15s Pipe-BD；§VII-C/Fig. 7 的 21.3% 是平均额外内存，不是逐 rank 峰值。不能证明等收敛时间、LLM 或跨机收益。与 [Ch38 局部更新分支](../../../../books/part-04-training-system/38-pipeline-parallel.md#改变精确求值与更新目标的替代分支) 的实际增量是老师激活替代上游学生状态，非新的等价端到端 PP。

### [Attention Map Reuse v1](https://arxiv.org/html/2301.12444v1)

§4/Eq. 8 让一组连续块共享第一个块的 QK/softmax 结果，但对各层自己生成的 V 仍分别聚合；不是同请求历史 token 的 KV 重用。16 层 Conformer-M、RTX Titan、1024 个 40ms stride 帧，原版与 4 层一组的作者推理时长 37.82/17.98ms；精度责任和组数不得从倍数反推。该模型的相邻层相似性及训练设置有限，存图/读图搬运与输出质量仍需单独评价。

### [Vision-Language Relabeling for Embodied Agents v1](https://arxiv.org/html/2301.12507v1)

§§3、5.5/Fig. 7 让冻结 Flamingo 从训练时已出现的最后观测描述轨迹实际达成的目标，然后重新提供学习目标；模型描述不是运行时物理事实。普通 Playhouse Lift 测试中筛去置信最低的半数标记，few-shot 路径任务成功率从 52.9% 到 78.6%，zero-shot 增益较小。准确性和当前任务标签精确性分母不同，筛选又减少数据；VLM 访问、收集、过滤和策略重训均付费，不外推执行可靠性。

### [Specializing Smaller Language Models v1](https://arxiv.org/html/2301.12726v1)

§§3–4/Table 1/Fig. 3 用 Codex 从每个问题采多份自回归解释并按最终正确性选用，再专门化同底座；分别量同题型、其它算术及通用题。3B FlanT5 在 GSM8K 13.5→22.4、MultiArith 24.0→42.3，但 BBH 直接答 39.9→3.2，CoT 35.8→0；11B 的 SVAMP 39.7→35.6 是另一个反侧。额外教师采样、选入偏差及两种提示读法独立付费，不把零分证明为内部能力已被完全删除。

### [SMDP Dynamic Batching v1](https://arxiv.org/html/2301.12865v1)

§§II、III、V/Figs. 5–7 在同类推理、不打断已发批和 Poisson 到达下，用队列状态选择发多大的批或等待，用平均响应时间及功耗形成取舍。数值比较中重能耗时总选最大当前可行批未必最优，低负载时固定攒最大批积压，部分中间静态策略仍接近最优。无限缓冲近似需要离线求解、实测服务时间/能耗参数和截尾校验，不含 KV/序列长度异质、尾时延或在线 LLM 验证。

### [Quantifying Context Mixing v1](https://arxiv.org/html/2301.12971v1)

§§3.2、5–7/Tables 2–3 在保持 Q/K 与归一化的条件下，把某源 token 的 V 清零，再与未干预表示比；这不同于删 token 导致其它权重重分配。受测 encoder 的预训练切片，Value Zeroing 与层级探针表现相关 .65，但与整个输入遮蔽的输出代理仅 .26；两者是不同评估人口和干预位置，不互相验证。额外前向及聚合另付，文本 encoder 局部结果不推 decoder 或通用因果地图。

### [Slot Attention via Optimal Transport Costs v1](https://arxiv.org/html/2301.13197v1)

§§3–5/Table 2 在 Sinkhorn 成本上加细小扰动并用降低熵的更新给相同初始槽分到不同计划，不能等同改温度使梯度硬化。CLEVR 同标记配置 SA/SA-SH/SA-MESH 的 AP@0.25 为 53.1/83.3/91.1，作者计训练时长 2.2/2.3/2.4h；这是五种子、特定对象任务和匹配口径。额外内循环、数值打破平局以及有限槽付费，不由二帧视觉一致性证明动态预测或任意新物体都有槽。

### [Minority Guidance v1](https://arxiv.org/html/2301.12334v1)

§§3.1–3.3 对图像扰动并用预训练扩散模型恢复，用重建与原输入的感知差作“模型认为不常见”的代理，再训练离散等级分类器，在采样时指导生成。高差也可能是度量或去噪错误；不直接估计训练集真实频数。§4/Table 1 同无条件 CIFAR-10，标准和偏稀有采样的 precision 0.8795/0.7581，是换取不同生成分布的反侧，不等质量全面改善。评分前向、另训分类器以及采样梯度都有费用。

### [AudioLDM v1](https://arxiv.org/html/2301.12503v1)

§§3.1–3.5：先以对比式音文 encoder 对齐条件空间，在 mel 谱潜空间做扩散；生成器训练消费音频 embedding，文本部署使用对齐的文字 embedding。“生成器少用配对文本”不等对齐 encoder 没使用过文本。§5.2/Tables 3–4 的 AudioLDM-S 对照，音文训练条件到只音频条件的 FD 31.26→29.48；同模型压缩因子 4→16，FD 29.48→34.32。压缩、对齐、解码与声码器须分别算，作者 AudioCaps 分布指标不代表时序细节、所有具体声音可靠复现或全链自动变快。只用论文环境声评估文字，不获取示范音频。

### [Tagging before Alignment v1](https://arxiv.org/html/2301.12644v1)

方法节和 Tables 5–6：检测器把对象、人、动作、场景、声音转成 tag；标签向量和原帧特征一起进融合层，描述端还做匹配与 masked-language 训练。MSR-VTT 的无标签到全标签，t2v R@1 45.2→46.8，但仅对象标签时 v2t R@1 45.4→45.3；同时加入辅助训练的比较又是另一条件。外部标签检测、编码、排序和任务训练计费，标签错漏会导错读取，不能用整体召回把标签视作真值或只用标签替换原观察。

### [Make-An-Audio v1](https://arxiv.org/html/2301.12661v1)

§3.2 用描述器和检索器提出候选，用音文对齐分数选伪提示；随后用带标签的声音概念合成配对，才交给 §3.4–3.5 的谱潜空间扩散。附录 Table 5 同环境声公共数据 FSD50K，原标签、仅描述、仅召回、两路再选的 CLAP 分 0.40/0.35/0.31/0.54；同系匹配器打分不能独立验证事件和时序，生成评价 Table 1 也有域外 FID 降而 KL 变大的反侧。要付描述、检索、筛选、训练与解码费，不能把伪配对质量归给数据规模或当未见概念证明。只用论文环境声评估文字。

### [Crawling the Internal Knowledge-Base of Language Models v1](https://arxiv.org/html/2301.12810v1)

§§3–5/Table 3：固定模型，从公共实体提议关系和对象，用问法变化和“不知道”筛答，再人工核出入边；不是检查参数里一条独立记录。主测试的一跳精度 Pure-Greedy 54.6%→83.3%，每实体输出数 6.2→5.4，二跳也有精度与数量取舍。高频实体与代表性人口均不同，没有可计全的知识分母。需要多次提示及独立核事实，不能把精度当模型内全域召回或结构知识真值。

### [ERA-Solver v1](https://arxiv.org/html/2301.12935v1)

§3/Tables 3–4：预测侧用历史噪声估计作 Lagrange 插值，再用 Adams 类更新；依代理挑时点，不要求最近几项全合格。LSUN-Church 四阶、15 NFE 固定/选择的 FID 8.72/7.41，但三阶、10 NFE 固定/选择为 9.83/10.2，非所有设置占优；CIFAR-10 的终止噪声设定也改变比较。缓存、选点和数值误差需另计，NFE 不是时延，也不是单条样本的误差证书。

### [GALIP v1](https://arxiv.org/html/2301.12959v1)

§3 把冻结 CLIP 图像层给判别器读取，生成侧先预测桥特征，再让固定视觉层和可训生成器一起判断如何构造像素。§4/Table 3 同 COCO 的全分支 FID 5.85，换另一组冻结层特征为 6.01；Table 2 的 CC3M/CC12M 零样本 FID 16.12/12.54，数据量变化且底座预训练不可抹去，不能和其它模型的公开榜作等预算因果对照。固定权重仍需计算、桥接器和对抗训练，低 FID 不确认复杂关系均服从提示。

### [Looped Transformers v1](https://arxiv.org/html/2301.13196v1)

§§3、5/Theorem 1 与 Table 1 区分输入缓冲中的程序、可写状态和外层把输出接回输入的循环。给定构造的常数层 Transformer 可分次执行指令；增加程序计算仍需要扩展循环步数和可用状态，不是一次固定深度就完成。关键资源是状态槽、数值误差及串行调用；不存在训练学得的实验、通用数学正确率或硬件净速证据。

### [Learning to Speak from Text v1](https://arxiv.org/html/2301.12596v1)

§§2–3/Tables 1、3：跨语言先学遮盖输入的文字表示，随后用有配对语种的语音训练，再推未配对的西班牙语。这里“unseen”指无成对语音训练，该语文本已用于预训练；表中的西语和法语 x-vector 是单列的说话人条件。西语 x-vector 下，字节方案 CER 64.07→18.27、音素 44.75→11.69；有配对的 oracle 与语音自然度是另一问题。需文字预训、配对语音训练、参考向量、解码和评估。#609 是 Cross，现以 [v1 提交](https://arxiv.org/abs/2301.12596v1)、[当期公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)与 [arXiv 直接 DOI 的 findable 登记](https://api.datacite.org/dois/10.48550/arXiv.2301.12596)联立：提交 `2023-01-30T00:53:50Z`，最早可能公告 `2023-01-31T01:00Z`，登记 `2023-01-31T02:31:22.000Z`，全范围属于北京 1 月 31 日；不是把登记当发布时刻。

### [Supervision Complexity and its Role in Knowledge Distillation v1](https://arxiv.org/html/2301.12245v1)

§§2–3 的核分类分析使用教师监督、学生 NTK 与 margin，条件涉及给定样本核和拟合；不等于任意可训练网络的因果学习曲线。§4/Table 1 同 CIFAR-100、ResNet-56 教师、温度 4，LeNet 离线/逐步教师为 59.9/66.1，同教师换 ResNet-20 则为 71.6/71.4；教师最终准确率不是唯一排序键，轻学生未必能拟合最终边界。逐步教师还要保训练轨迹和教师调用预算，拟合、上线表现与跨任务复杂度均需另验。

### [OPTICAL v1](https://arxiv.org/html/2301.12566v1)

§3 从英文教师用双语平行句构建表示对齐，代价由 token 表示相似决定；第一阶段的 BM25/翻译候选与其后的匹配器分别验。§5/Tables 2–3 的 Somali 机器翻译首次召回不是神经方案总胜，作者改用统计翻译作候选，MAP 的 Translate-Test/OPTICAL 是 .2126/.2477；法语同列为 .4418/.4228。少语种仍依赖翻译语料和有界人工查询，平行文本、教师、对齐与在线召回重排都付费；不能推到任意语言、跨索引同空间或跨语事实性。

### [Schema-Guided Semantic Accuracy v1](https://arxiv.org/html/2301.12568v1)

§§2、4–6/Table 1 先按对话行动、slot 值和描述构造断言，再把必要上一轮及 slot 语义交给 NLI 判定，避免只量能逐字复制的值。在 SGD 未见域 FT-T5 的 slot error 为 0.00，但用已验证断言的 SGSAcc 是 88.7；不能把升降当真实业务完成率，格式参照和 NLI 都可能错。Table 2 schema 写法测试仍依赖原标注，未覆盖所有错序、动作执行或人群；断言生成、额外 NLI 和阈值维护有费用。

### [Knowledge Distillation vs Label Smoothing v1](https://arxiv.org/html/2301.12609v1)

§§2–4/Table 1 同 DistilBERT 的 QNLI 上 ERM、均匀标签平滑、标准蒸馏的测试预测熵分别 .1419/.6752/.1210，直接否定“二者必以同方向平滑”。自蒸馏在 MNLI 可使 .2698 变 .2758，不能将反向也升成定律。保持教师分布、学生容量、温度与选择方式；平均熵不验真实频率校准，教师运行与调参也不会因同口径准确率而消失。

### [Facet-Constrained Clarifying Question Generation v1](https://arxiv.org/html/2301.12660v1)

§§3–5/Table 2 用 query 和给定意图 facet 做多样提示生成，再按候选问句打分。离线 BLEU-4 在 template-facet/AutoScore 分支为 17.61/21.61，但题面覆盖率 100/98.28，模板的 100 也是规则构造的代理。facet 是否真是用户想澄清的、问过以后能否找对材料，在这张表都没有检验；多次生成、重排和单次澄清打断也需独立验收。

### [Student-Teacher Deviations v1](https://arxiv.org/html/2301.12923v1)

§§3.1–3.2/Figs. 2、5 在冻结教师下比较不同阶段损失，以及逐样本教师和学生的概率。所测自蒸馏切回软分布时可恢复一部分早用软分布的收益，低置信样本还能重新欠拟合，而非学生总逼近教师。App. C.2.1/Table 2 的 QQP 小/中模型中有验证下降，AGNews 无稳定提高；这些条件、自然噪声和固定调参不能推广为按置信删样本。教师得分、重训与独立泛化回归仍计费。

### [Exploration with Soft Commonsense Constraints v1](https://arxiv.org/html/2301.13166v1)

§3.1–3.3 把可见对象/房间投影到环境地图，用语言相关性给未访问边界偏好，导航仍消费可达地图和当前观测。Table 2 同 GLIP 的 HM3D，无常识分支 SR 37.2、全配置 44.0；RoboTHOR 去掉对象条件 SR 39.3 高于全配置 38.1。读出、路径规划、检查和错误探索成本仍在，模拟里能找到目标也不等真实空间距离、机械动作和安全约束成立。

### [ByteTransformer v2](https://arxiv.org/html/2210.03052v2)

对读[父版 v1](https://arxiv.org/html/2210.03052v1)和 v2 §IV-F/Table IV/Fig.16：去 padding、fused MHA 的原机制已在父版；本次新增 ALBERT、DistilBERT、DeBERTa 的端到端前向检验，A100、平均长度设为最大长度的 60%。TurboTransformer 长于支持口径、FasterTransformer/TurboTransformer 对 DeBERTa 未列，不能将不支持的对手设为零，也不能把新平均比率挪成任意长度、dtype、部署栈或 decoder 的端到端 SLO。

### [Complexity-Based Prompting v2](https://arxiv.org/html/2210.00720v2)

与[父版 v1](https://arxiv.org/html/2210.00720v1)对读新增 Tables 2、5。Flan-T5 11B 的 MultiArith 手工/复杂提示 51.5/51.3，GSM8K 随机/复杂均 21.0；text-davinci-002 日期任务手工/复杂 82.8/82.4，而同表其它任务有不同方向。复杂的选样与长输出、多路投票和底座不是一个变量，需分别计提示长度及路径数，不能把某尺度出负增益当模型能力的临界证据。

### [OPT-IML v3](https://arxiv.org/html/2212.12017v3)

与[父版 v2](https://arxiv.org/html/2212.12017v2)对读，v3 附录 B.1/Table 16 明确新增 1.3B 同 14 项任务的零样本/32-shot。平均 OPT→OPT-IML 为 54.4→56.9、54.3→54.0；不是只有参数越大适配越好。B.2 表继续拆任务数量/聚类/预训练混合等人口。额外 instruction 训练预算、评估提示与任务交集并未消除；不以总分掩盖 32-shot 反侧。

### [Discriminator Guidance v2](https://arxiv.org/html/2211.17091v2)

[父版 v1](https://arxiv.org/html/2211.17091v1)已有附加判别器校正 score 的中心思想；v2 §5.2、Table 2/Fig. 8 将其隔离到冻结的 pixel EDM 和 latent LSGM 分支，CIFAR-10 LSGM 138 NFE 的无条件 FID 2.10→1.94（NLL 3.43→3.42）。EDM 表的随机种子与原报告固定不同，不混作严格同预算；低到一定 NFE 数值离散误差可能成为主导。判别器训练、每步读与梯度会增加开销，不宣称额外网络免费或更小墙钟。

### [Structured Diffusion Guidance v2](https://arxiv.org/html/2212.05032v2)

与[父版 v1](https://arxiv.org/html/2212.05032v1)对读，结构拆解和分离 attention 已有。v2 追加随机 10,000 条 MSCOCO caption 的普通生成对照（Stable Diffusion/作者分支 FID 18.0/17.9，R-Precision 72.2/72.3），另明确外部解析可能误把风格当可落地名词短语。不能从 FID 接近推出关系/绑定准确，也不能从数量证明成本相同；解析、分支计算和专门的绑定评价均另付。

### [Zero-shot-CoT v4](https://arxiv.org/html/2205.11916v4)

[父版 v3](https://arxiv.org/html/2205.11916v3)的 Table 8 与缩写把 InstructGPT-3 接到具体参数量；v4 改为 S/M/L/XL 等 API 型号顺序，明确没有官方参数量，Fig. 3 与 App. E/Table 26 相应改名。以 MultiArith 的同模型大小对照为例，原 GPT-3 175B 的 zero-shot/zero-shot-CoT 为 3.3/19.0，XL-2 同列为 17.7/78.7；不能因此把 XL-2 也归作已知 175B，或把训练方式、提示、示例和答案提取成本视作相同。这是规模归因的证据纠错，不是原打分更新或通用规模阈值。

### [Mega v3](https://arxiv.org/html/2209.10655v3)

与[父版 v2](https://arxiv.org/html/2209.10655v2)对读 Tables 1、6。总表翻译标注由 WMT14 改成 WMT16，温和的 BLEU 更新不能当模型架构改变。v3 同表的带扩大配置 XFM、Mega-softmax、Mega-laplace，EN→DE tokenized BLEU 为 27.97/29.18/28.95，DE→EN 为 31.92/32.90/32.81；laplace 与 softmax 的 DE→EN 在新版反转。SacreBLEU 与 tokenized BLEU 也须分账，重报未隔离为何改变；额外训练和指标口径不授任何注意力路径的全任务质量或系统收益。

### [SGD and Weight Decay Provably Induce a Low-Rank Bias v3](https://arxiv.org/html/2206.05794v3)

[父版 v2](https://arxiv.org/html/2206.05794v2) §3 把论证写成近收敛时的梯度范数；v3 §3/Theorem 3.3 把固定步长的衰减 SGD 从有限时刻往前拆成最近若干次的梯度和，与衰减后的早期权重。对这里的 ReLU 标量输出、卷积层、单样本梯度外积上界，保留最近的历史次数越多，近似可用的秩上限越高，丢弃项则按衰减因子缩小，并仍依赖当前与历史权重范数。这不是任意训练会收敛至精确低秩，也不包含 AdamW、语言模型或任意数据；CIFAR/ViT 的数值秩还依赖阈值与配方，不授普遍泛化、剪枝收益或 LoRA rank 选择规则。

### [Transformers Can Be Expressed In First-Order Logic with Majority v3](https://arxiv.org/html/2210.02671v3)

对读[父版 v2](https://arxiv.org/html/2210.02671v2)和 v3 §4.2、§5。父版已定义列一致性和逐位置展开，并说明规模随列和位置数增长。v3 的新增是把重复的有限子图与连边分类写入构造，对因果掩码单独要求来源位置不晚于目标位置，相应细化 §5 的规模推导。结论仍只限固定精度、固定深度和原文宽度条件下的一次函数求值，不主张所有多数逻辑函数能由给定 Transformer 表达；多 token 解码或外层循环另花计算，未给训练及运行时保证。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏声明）。[当日来源记录](../_sources/daily-20230201/DISCOVERY.md)保存了已核公告、版差和分层排除。

- [Progressive Prompts arXiv v1](https://arxiv.org/abs/2301.12314v1)在本窗公告，独立复核发现[共同作者早一个北京时间自然日的 OpenReview 记录](https://openreview.net/forum?id=ePMcmz8Enn)，当前可见权限与创建记录不证明当时全文公开，原附件不能取回。需有档案的旧原件及当时公开日期，或同版对读证明本次有实质增量；只重开该家族。之前列的当窗日期不移到别日，也不据未决日期继续当正式候选。
- [Google Publications 本窗回放](https://web.archive.org/web/20230131111850id_/https://research.google/pubs/)无同期索引载荷。需要同版静态题录或可定位的同期作者原文及公开日；到达时只重开 SRC-GOOGLE-AI 涉及的材料。DeepMind 的现页及同期 CDX 不代历史正文，使用相同恢复条件。
- [FAIR 原题录](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/)首屏夹窗空，但标记含晚于回放日的出版物，后继分页未取得。需可读取同期分页或具名作者版本与公布日，仅重开 SRC-META-AI 已知缺段。
- Anthropic Research、DeepSeek Research、Z.ai Research、ERNIE Blog、MiniMax Blog 只有当代/邻近或仓库切片，缺本窗可核对的同期研究目录。取得同期带日期的组织题录、具名公开技术发布或带同版日期原件时，只重开相应来源；不将 RSS 404、索引空、仓无提交当作没有论文。
- 腾讯混元未访问。仅用户解除明确暂停并提供可核本窗的第一方入口时重开 SRC-TENCENT-HUNYUAN。

## 6. 复核

复核者：Zeno（03-03～03-12 写作子任务，本日非作者）

结论：通过

[首批准入](../_sources/daily-20230201/ADMISSION_INDEPENDENT.md)、[分批证据一](../_sources/daily-20230201/SECOND_INDEPENDENT_LAGRANGE.md)、[分批证据二](../_sources/daily-20230201/SECOND_INDEPENDENT_PAULI.md)和 [Pipe-BD 写前](../_sources/daily-20230201/PIPE_BD_PRE_INDEPENDENT_LAGRANGE.md)保留原范围。[整日首轮](../_sources/daily-20230201/FINAL_INDEPENDENT.md)逐项覆盖原 43 项，另抽检普通排除并核重要更版及撤回边界；[修正后独立回读](../_sources/daily-20230201/CHANGES_FINAL_INDEPENDENT.md)确认 42 项、9 个重要修订、早公开线索隔离和版差/本地链接修正。五个实际书稿位置经 [Ch23/24/76](../_sources/daily-20230201/BOOKS_POST.md)、[Ch76 修正后](../_sources/daily-20230201/BOOKS_POST_CORRECTION_LAGRANGE.md)及 [Ch38](../_sources/daily-20230201/PIPE_BD_POST_INDEPENDENT_PAULI.md)非作者写后复核。V3 校验通过，不替代以上语义复核。
