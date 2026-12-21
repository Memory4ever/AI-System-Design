# Daily Research — 2023-10-19

**规范：** V3
**窗口：** 2023-10-18 ～ 2023-10-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T19:44:16+08:00

## 1. 结论

23 个材料家族完成独立验收（14 个首版公告或联合发布、7 个重要修订、2 个已公开机制的新增论文对照）。CoTFormer 区分保留中间列和复用 block 覆盖状态；Google PreDcT 将输入和输出 patch 的粒度分开。Anthropic 联合发布将群内筛选与人工转成训练准则分开，不能把后处理后的准则当原票。MosaiCLIP 新表显示组合能力与零样本分类可反向移动。Effective Long-Context v2 只纠正 RoPE 相邻位置理论界的对象，不新增方法或实测。Books 的 BitNet 分片统计和 ClarifyGPT 纯功能分歧触发澄清两处实段均[独立写后通过](../_sources/daily-20231019/SOURCES.md#bitnet-与-clarifygpt-实际写后)；USDC 与新增勘误均仅报告。

同日 arXiv 公告已恢复；680 个公告位置是项目主题检索的输入，不是候选或逐篇深读队列。已做两轮题摘补检、具名修订和非 CS 注册主题补检。未获得的固定匿名稿、部分分类历史页和机构同期目录按 §5 隔离。详见[同日来源记录](../_sources/daily-20231019/SOURCES.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 个带日期条目，本窗无；[三个同期 Research 首屏和五个实际 API 响应](../_sources/daily-20231019/SOURCES.md#非作者日级实稿与同期回放)已取正文，默认最新仍为 10-03 DALL·E 3 技术卡，专题及具名查询无当窗新增。 | 受阻 | 仅覆盖实读的默认/专题目录切片，另页和窗末原件未取得；只在同期分页或带日具名官方原文恢复后重开。 |
| SRC-ANTHROPIC | [同期 Research 回放](https://web.archive.org/web/20231020121307id_/https://www.anthropic.com/research)读到顶条 Collective Constitutional AI，其后 10-05；[合作方首方公告](https://www.cip.org/blog/ccai)为 10-17 17:01:38 UTC（北京时间 10-18），[近同期 Anthropic 正文](https://web.archive.org/web/20231018160207id_/https://www.anthropic.com/index/collective-constitutional-ai-aligning-a-language-model-with-public-input)实取 | 已检查 | 该日认领的是可证联合发布事件，不把自站整点字段或新闻报道当全球首公开证明 |
| SRC-GOOGLE-AI | [DeepMind Pubs p9](https://deepmind.google/research/publications/page/9/)跨窗查至 10-09；[Google Research 10 月博客](https://research.google/blog/2023/10/)及 [2023 Pubs](https://research.google/pubs/?category=2023)主题分页实读；同期 arXiv #29 确认 Google 署名 PreDcT 首版，跨源同家族只列一次 | 受阻 | 现存 Pubs 只给会议/出版年。社会技术评估可定日的博客和 DOI 均指向 10-19；10-18 书目标识不是历史发布钟。以现行题录可对应的同日首方原件或同期可定日索引补缺 |
| SRC-META-AI | [10-18 15:15:59 UTC Research 回放](https://web.archive.org/web/20231018151559id_/https://ai.meta.com/research/)实取精选论文；现行 Blog p12–16 回查，日期混排，目标日只见 [p14](https://ai.meta.com/blog/?page=14)的 AI for Science 卡片，已按范围排除 | 受阻 | Blog 可见切片已读，不能代 Research 同期可枚举出版目录；以后者或本窗具名官方技术原件恢复 |
| SRC-QWEN | [旧官网](https://qwenlm.github.io/)实取现行页；主支限窗 `f3d7c69b` [补丁](https://github.com/QwenLM/Qwen/commit/f3d7c69be225c3a6b26bb949c0c7126dfd54e26a.patch)语法不完整，VL/Audio 两主支当窗组为空；06–10 UTC 公开事件与九个 HF 仓全分页见[明细](../_sources/daily-20231019/SOURCES.md#官方入口已读检查点) | 受阻 | 具名 HF 模型本窗 0 条，不能替同期 Research 全目录；以同期索引或具名可定日原件恢复；10-17 量化发布不挪 |
| SRC-DEEPSEEK | [11-07 官网回放](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)只有 Coder 入口；旧 Coder 和 LLM 两主支限窗提交组均为空 | 受阻 | 缺 10-18 研究目录或能绑定项目及时间的官方原件；不能用后来的 Coder 页面排除其他材料 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)实取现行目录，Cookbook master 当窗提交组为空；原站近日期归档查找无指针 | 受阻 | 缺早期 Kimi 公布的同期官方目录，或 10-18 具名技术原件；后来的 K2 不代旧源 |
| SRC-TENCENT-HUNYUAN | 用户指示暂停，未访问 | 受阻 | 仅用户明确恢复才重开，不计无命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)实取当前页；早期 ChatGLM2/3 主支限窗为空；CogVLM [公开推送 06:58:04 UTC](https://data.gharchive.org/2023-10-18-6.json.gz)且[补丁](https://github.com/THUDM/CogVLM/commit/b061ef72f892e61090193863c56604a3e23b16c3.patch)只修复 490 资源 URL | 受阻 | 已排除具名包地址更正；恢复条件是同期 Research 目录或其他具名技术原件 |
| SRC-BYTEDANCE-SEED | [2023 官方论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true)以 US locale 实取全 11 条、`has_more=false`，北京时间相邻最近条为 09-09 AudioLDM 2 与 10-20 SALMONN | 受阻 | 现行回填目录窗内 0，不是同期发布账；可定日官方原件或同期目录才补历史缺口 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)实取现行入口；ERNIE develop 和 release/v1.5 当窗组为空；[作者活动稿](https://developer.baidu.com/article/detail.html?id=2143694)将 ERNIE 4.0 发布定位在北京时间 10-17，不当 10-18 新设计 | 受阻 | 缺同期博客可枚举目录，或区别于 10-17 产品公告的本窗原始模型报告/稳定实验协议 |
| SRC-XIAOMI-MIMO | [小米集团官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)将 MiMo 项目发布定位于 2025 年 | 不适用 | 不将后来的 MiMo 来源倒推到 2023 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)与现行仓库列表实取；[公司回顾 pp.203–204](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf#page=204)列 2023 年 05/06/09/11 月里程碑，历史可用性无本窗指针 | 受阻 | 里程碑不是技术索引，不把无 10 月里程碑当 10-18 零命中；需早期 abab 官方目录或本窗具名可定日技术报告 |
| SRC-ARXIV | [同期全 CS 公告](https://web.archive.org/web/20231019000238id_/https://arxiv.org/list/cs/new)证实 10-18 的 New #1–347、Cross #348–396、Replacement #397–680；两轮主题发现、重点版差，以及 409 个非榜内登记项的分类/主题补筛见[来源记录](../_sources/daily-20231019/SOURCES.md) | 受阻 | 全 CS 公告及所核主题已读；个别分类历史专页只能看到首页、异日或无同期捕获。需含目标日期与位置的分类公告原件，才能确认未由现有榜与注册记录发现的分类特有事件 |
| SRC-OPENREVIEW | 定点核七个 arXiv New 题名与历史 ICLR 索引的同家族当批 `odate`，定位固定附件逐一访问，并查固定 URL 的历史可用性 | 受阻 | 固定附件 403、历史快照未得，不能断言 arXiv 版与匿名稿无差额；[逐项恢复表](../_sources/daily-20231019/SOURCES.md#当批匿名稿差分缺口) |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [BitNet: Scaling 1-bit Transformers for Large Language Models](https://arxiv.org/html/2310.11453v1) | 2023-10-18 | 二值权重训练层把量化和归一化的依赖移至分片内，并与后训练压缩分开验证；3+2+3=8 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 PTQ 与 QAT](../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)三元段之后已补分片统计合同，独立写后通过 |
| [Can Large Language Models Explain Themselves? A Study of LLM-Generated Self-Explanations](https://arxiv.org/html/2310.11207v1) | 2023-10-18 | 直接列词归因的格式改变预测接口，评估前须冻结实际被解释预测器；2+1+3=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 归因是版本化评价合同](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#attribution-是-versioned-evaluation-contract) 已定义固定目标预测器、生成路径及可比较量；SST 对照保留在日报 |
| [Theory of Mind for Multi-Agent Collaboration via Large Language Models](https://arxiv.org/html/2310.10701v1) | 2023-10-18 | 在部分观测下显式保存同伴状态估计作为规划输入，和同模型无该状态基线比较；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)的共享视图来源与外部信念状态边界 |
| [CoTFormer: More Tokens With Attention Make Up For Less Depth](https://arxiv.org/html/2310.10845v1) | 2023-10-18 | 共享模型以每词的中间连续状态追加因果位置，不只是迭代覆盖同一 hidden；2+2+3=7 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17 跨位置反馈](../../../../books/part-02-model/17-transformer-layer.md#跨位置反馈与额外工作位置) 已有模型输出追加、保留历史与原位覆盖的比较 |
| [Small-scale proxies for large-scale Transformer training instabilities v2](https://arxiv.org/pdf/2309.14322v2) | 2023-10-18 | 重要修订：被测学习率劣于初始化时，聚合先截断，原附录因果叙述降为假说；沿用 v1 深度，不重复评分 | 深入完成 | 仅报告：[Ch28](../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题) 的 ε 压力诊断未采用旧聚合定义；截断聚合的两组失败反例保留在本报告 |
| [Sophia: A Scalable Stochastic Second-order Optimizer for Language Model Pre-training v3](https://arxiv.org/pdf/2305.14342v3) | 2023-10-18 | 重要修订：用预算约束下的损失把速度判断写为可证伪比较，明确建议先针对预算调整基线；不重复评分 | 深入完成 | 仅报告：不改变优化器机制，不把定义或受限算力比较写成生产吞吐收益 |
| [ReMax: A Simple, Effective, and Efficient Reinforcement Learning Method for Aligning Large Language Models v2](https://arxiv.org/pdf/2310.10505v2) | 2023-10-18 | 重要修订：把 7B 的 PPO 项明确标为估计，并提供生成/反向归因工况；不重复评分 | 深入完成 | 仅报告：纠正读法，不改变 [Ch31](../../../../books/part-04-training-system/31-rlhf.md) 与 [Ch33](../../../../books/part-04-training-system/33-grpo.md#为什么-grpo-不是无-critic-的免费-ppo) 的代价分责 |
| [Collective Constitutional AI: Aligning a Language Model with Public Input](https://web.archive.org/web/20231018160207id_/https://www.anthropic.com/index/collective-constitutional-ai-aligning-a-language-model-with-public-input) | 2023-10-18 | 联合发布：先按群体内共识筛选陈述，再人工改写为可消费的偏好比较准则，并对照训练；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 反馈人口与原则](../../../../books/part-04-training-system/31-rlhf.md#human-feedback-不等于统一人类价值)区分聚类/共识排序、原则批准和反馈出处 |
| [KG-GPT: A General Framework for Reasoning on Knowledge Graphs Using Large Language Models](https://arxiv.org/html/2310.11220v1) | 2023-10-18 | 在已知实体前提下，查询拆为待证关系、约束到原图，再将证据子图交给答案模型；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)已有关系计划与原图读取分验、缺边和实体链接回退 |
| [BLoad: Enhancing Neural Network Training with Efficient Sequential Data Handling](https://arxiv.org/pdf/2310.10879v1) | 2023-10-18 | 变长视频拼成等长分布式块同时携带样本首帧位置，避免递归读取上一视频历史；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)的样本装包与成本分账，另核 [Ch28](../../../../books/part-04-training-system/28-pretraining.md)既有边界隔离原则 |
| [ClarifyGPT: Empowering LLM-based Code Generation with Intention Clarification](https://arxiv.org/html/2310.10996v1) | 2023-10-18 | 同一输入上候选实现的输出分歧作为澄清触发，而非直接挑最常见实现；2+2+2=6 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78 意图澄清](../../../../books/part-07-agent/78-tool-calling.md#偏好当前观察与意图澄清)候选分区之后已补有界功能分歧触发，不增加执行授权，独立写后通过 |
| [Large Language Models Are Latent Variable Models: Explaining and Finding Good Demonstrations for In-Context Learning v3](https://arxiv.org/html/2301.11916v3) | 2023-10-18 | 重要修订：在分类以外增加数学题，固定 demonstration 数对比评分模型与生成消费者跨模型迁移；不重复评分 | 深入完成 | 已有覆盖：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md)的选例/排序与跨任务验收，不用此结果改通用选择器 |
| [USDC: Unified Static and Dynamic Compression for Visual Transformer](https://arxiv.org/html/2310.11117v1) | 2023-10-18 | 静态删减决定驻留产物，动态共享门按组决定执行；训练组大小影响部署门可用性；2+2+2=6 | 标准完成 | 仅报告：ViT 分组和 batch 大小对照没有固定样本换组员的因果证据；Ch49 已分静态产物和输入依赖执行，不写书 |
| [Show-1: Marrying Pixel and Latent Diffusion Models for Text-to-Video Generation v2](https://arxiv.org/pdf/2309.15818v2) | 2023-10-18 | 重要修订：新增分开画质、文本对齐和运动自然性的成对人评，同时保留旧显存消融的标签冲突；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已分人评构念与机器代理，不能因新偏好分写入 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的级联显存结论 |
| [A decoder-only foundation model for time-series forecasting](https://arxiv.org/html/2310.10688v1) | 2023-10-18 | 因果主干以输入 patch 为步，输出头可回归更长的连续块，改变滚动预测中的反馈次数；2+2+3=7 | 深入完成 | 已有覆盖：`MODEL-DECODER-ONLY` [Ch18 块级生成与反馈](../../../../books/part-02-model/18-decoder-only.md#块级输出还要定义联合分布与离散反馈) 已分输入时钟、一次提交宽度和回灌；时间序列监督重叠只保为确版证据 |
| [SD-HuBERT: Self-Distillation Induces Syllabic Organization in HuBERT](https://arxiv.org/html/2310.10803v1) | 2023-10-18 | 句级自蒸馏改变帧相似度，再从邻接结构提取可变长度音节级单元，独立测边界和语义；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已有声学边界、片段内容和消费者分责；此处保句级自蒸馏实例 |
| [Large Language Model Unlearning](https://arxiv.org/html/2310.10683v1) | 2023-10-18 | 在确知训练加入目标语料的受控样本上做输出压制，对照可见失败与保留输出效用；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不再回答不是-deletion-evidence)区分抑制、退化和带重训参照的删除；不采用安全保障或合规外推 |
| [Approximating Two-Layer Feedforward Networks for Efficient Transformers](https://arxiv.org/html/2310.10837v1) | 2023-10-18 | 把两层 FFN 的神经元选择替换成可条件激活的组，分别比较同参数与同计算；2+2+3=7 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21 Expert Branch Compute Leverage](../../../../books/part-02-model/21-moe.md#稀疏收益取决于-expert-branch-在整网中的-compute-leverage) 已分局部、整网与执行收益，保留早期等参数对照，不另写 |
| [Reusing Pretrained Models by Multi-linear Operators for Efficient Training](https://arxiv.org/html/2310.10699v1) | 2023-10-18 | 跨权重学习增长初始化，而非各权重矩阵独立扩张；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)已分起点映射与后续训练轨迹；保存联合映射的论文证据，不用局部 FLOP 点重写 |
| [Coarse-to-Fine Contrastive Learning in Image-Text-Graph Space for Improved Vision-Language Compositionality v2](https://arxiv.org/pdf/2305.13812v2) | 2023-10-18 | 重要修订：新增图像编码器插值的组合测试与跨域分类对照，出现反向移动；不重复评分 | 深入完成 | 仅报告：[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)按不同消费者验收对齐；一次 checkpoint 插值结果不作新的对齐训练原则 |
| [TEQ: Trainable Equivalent Transformation for Quantization of LLMs](https://arxiv.org/html/2310.10944v1) | 2023-10-18 | 新增论文证据而非首发机制：把 W3/W4、组大小及 GPTQ act-order 的基线差分别公开；2+2+2=6 | 标准完成 | 仅报告：[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)按产物、量化校准/训练及运行时验收分责，不用有限 PPL 表写新部署方案 |
| [QADYNAMICS: Training Dynamics-Driven Synthetic QA Diagnostic for Zero-Shot Commonsense Question Answering](https://arxiv.org/pdf/2310.11303v1) | 2023-10-18 | 新增论文证据而非首发机制：分别比较保留难题、剔除可能错标及假负选项，并报告同配比对照；2+1+2=5 | 标准完成 | 仅报告：[Ch27](../../../../books/part-04-training-system/27-data.md)已区分模型学习信号、标签真值与重标权限；不让训练动态代理决定校正真值 |
| [Effective Long-Context Scaling of Foundation Models v2](https://arxiv.org/pdf/2309.16039v2) | 2023-10-18 | 重要修订：附录 Theorem 1 的相邻位置比较量由复内积归一化实部改为虚部，使陈述与已有的正弦展开一致；不重复评分 | 深入完成 | 仅报告：[Ch22](../../../../books/part-02-model/22-long-context.md)已区分位置表示与有效上下文；本次只纠正理论量的读法，不作新方法或实测依据 |

## 4. 证据与知识整合

### [BitNet: Scaling 1-bit Transformers for Large Language Models](https://arxiv.org/html/2310.11453v1)

首版在同期 New #346；不是 2024 年 b1.58。v1 §2.1 Eq. 2、8–15、Fig. 2 将中心化后的二值权重与经 SubLN 和 absmax 定标的激活送入线性算子，再按尺度恢复输出。全张量均值、尺度与归一化会跨张量并行分片引入归约；改在分片内各自取统计只移掉这些额外归约，不移掉主干张量并行通信，也不是全局统计的等价计算。§2.2 的 STE、较高精度 latent weights、梯度与优化器状态表明“二值”是前向的权重身份，不等于训练全链路低精度。§4 的被测格式为 W1A8。

§3 拟合 125M–6.7B 的损失曲线，并另用 13B/30B 检验损失预测，不把这些点当下游任务全量复验。§4 Table 3 的 6.7B 同规模四任务零样本平均：BitNet 55.9、FP16 57.8、W8A8 Absmax 53.4；验证 PPL 分别 17.07、15.19、21.43，说明同规模不是质量等价。§5 Table 4 将 Absmax+Pre-LN 的 PPL 22.11 与 BitNet 的 20.34 对照，但也有单项反退；并没有隔离分组数与全局统计的质量差。§2.3 Tables 1–2 是 512 输入长度下的矩阵乘加能耗模型；如 6.7B 在 7nm 的 FP16 乘/加估计 1.14/0.54 J，BitNet 0.02/0.04 J，不是散热、通信、权重与 KV 访问、调度或墙钟实测。原算子实现、整机和训练复现不在本次证据内。

Books：已写入 [Ch49 PTQ 与 QAT](../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)三元 BitLinear 与整数累加器之间（`SF-2023-ARXIV-2310-11453`）。只采用统计轴和部署分组需对齐、局部定标和归一化非全局等价的结论；按目标分片另验数值、质量和成本，不将 Table 3 当分片统计的单因素消融，不引能耗估算。[独立写后通过](../_sources/daily-20231019/SOURCES.md#bitnet-与-clarifygpt-实际写后)。

### [Can Large Language Models Explain Themselves? A Study of LLM-Generated Self-Explanations](https://arxiv.org/html/2310.11207v1)

首版为 New #248。v1 §§III–IV、Tables VI–VIII：作者在抽取的 100 条 SST 影评比较先解释后预测、先预测后解释及显式 top-k 词归因；以逐词删除和 LIME 作对照，评估删留后预测分数变化及排序一致性。Table VI 的纯预测 92%，先解释/先预测条件分别 85%/88%，另要求 top-k 时为 80%/83%；§III 明示要生成 top-k 就得改指令，故用某些 top-k 结果评价原提示时本质是外部解释器。Table VII/ VIII 无跨指标赢家，删除法和其最重要词翻转指标共享扰动定义；§IV-E 的粗粒度预测及几档密集的自报分数进一步削弱区分度。SST、单模型、小样本、删词与自报置信分这些限制，不允许推到内部推理是否诚实、任意解释无效或实际部署判定。

Books：Ch66「Attribution 是 Versioned Evaluation Contract」已把被固定的目标分数、生成路径和归因方法写入合同，并禁止跨合同直接排名；邻接原始效应/Unknown 处理覆盖粗分值的退路。SST 的附加指令反例作为报告证据，不重复写 Ch66。

### [Theory of Mind for Multi-Agent Collaboration via Large Language Models](https://arxiv.org/html/2310.10701v1)

首版为 New #38。v1 §§4–5.2/Table 1：协作文本模拟中每个执行者只有自己的局部可见信息和通信，实验分支显式生成同伴状态估计并让本轮选择使用它。在固定三方设置的局部对照中，GPT-4 加该状态与不加的团队分数同为 90，平均完成轮数 12.3 对 28.3，合法动作 86.1% 对 71.8%；懂规则的中央规划对照为 6 轮，信息与执行条件不等，不能据此排架构名次。作者仅三次重复，不把轮数当 token/延迟，也没有在同 token 或开销下证明收益；保留消息、状态生成与执行验证成本。这里只保留模拟协作/可观测性的防误判结论，不引入场景操作。

Books：Ch82 §共享视图区分缺失、过时、错误的观察并要求保来源、时间和未知，§外部信念更新规定证据触发资格，不将自报或协议状态当内部真值。将估计作为选择的上下文、与真实观测分开，已可由二处承载；原结果只增加有限例证，不能支持改写普适提案或生产协作保证。

### [CoTFormer: More Tokens With Attention Make Up For Less Depth](https://arxiv.org/html/2310.10845v1)

原站 New #88；投递为 10-16 21:37:34 UTC，登记为 10-18 01:19:25 UTC。v1 §2/Fig. 1：每轮从每个词的当前 active 位置产一列连续表示，把它插在该词已有表示之后并纳入后续因果读取；不为每个旧位置再生成一列，所以序列长度随轮数线性增大，而注意力工作不会同样便宜。训练只在最后 active 列施加 next-token loss；中间列没有独立词标签，也不是给用户生成的自然语言理由。Block Universal 对照也重复模型，但没有这条把旧中间列留作后续可见输入的路径。

v1 §3/Fig. 2/Table 1：20k 训练步、三 seed，OpenWebText2 的 24×2 为 28.69（SE 0.17），同样 24×2 Block Universal 为 29.65（0.08），标准 48 层为 28.89（0.11）。不要把小幅均值差当显著优胜；12×2 则比标准 24 层 PPL 更差（30.97 vs 30.22，PG19 18.70 vs 18.55）。§4 明说注意力成本可高于更深模型，固定 repeats 并未测动态退出。比较计算需绑定原文本长度、实际可见列和有效层数，再分开计参数驻留、Attention、状态和完整请求；没有系统实测或独立复现。

Books：Ch17「跨位置反馈与额外工作位置」不只讲预置 Hidden Decoding：同节 continuous-thought 已明确将 top-layer state 写入新连续位置及其 KV，并与 same-position recurrence 分开，另保物理加深可能更优和成本口径。v1 特有的每个文本位置逐轮交错是报告例证，不重复写已有读取合同。

### [Small-scale proxies for large-scale Transformer training instabilities v2](https://arxiv.org/pdf/2309.14322v2)

同期 Replacement #612；[v1 原日报 09-27](../../09/27/README.md)归属不移动。逐版实读 v1/v2 §2.2、§3.1、相关附录与图说明：v2 用 `min(final_loss, initial_loss)` 代原直接 `final_loss`，仍减同一学习率范围内最佳值；仅聚合分数被封顶，发散本身未被修复。如果两个坏配置均劣于初始化，它们对修订聚合的惩罚相同，单看该标量无法区分程度，须另报各学习率原始曲线、未完成/发散率与初始化参照。v2 将 attention logits 与参数尺度的因果叙述降为假说；不以删附录证明或证伪该因果机制。保留七点名义学习率网格、固定训练设置和分布范围，不从汇总分数外推稳定区间。未逐像素比较全附图或重跑作者实验。

Books：Ch28 现有 v1 段只采用 ε 占分母比例与实测更新，不依赖旧聚合；「训练稳定性是多层系统问题」已经要求保留失稳、重试、跳步和独立 loss 记录。修订确有指标差额，保留在日报，不重写书中 ε 命题或并列复制观测规则。

### [Sophia: A Scalable Stochastic Second-order Optimizer for Language Model Pre-training v3](https://arxiv.org/pdf/2305.14342v3)

同期 Replacement #538，比较 [v2](https://arxiv.org/pdf/2305.14342v2) 与 v3 §3.2/Eq. 14、§3.3–3.5/Figs. 4–5、8/Table 1。v2 已有固定预算调参的操作性对照；v3 明确「基线在预算 T 调好后，候选用 T/k 达到不差的 loss」，不能为某个预算调好后就跨另一预算称最优。v3 的 Fig. 4 比达到给定损失的步数/计算量，Fig. 5 比相同步数上的损失，不可混当同墙钟。Table 1 的 770M AdamW/Sophia-G 是 3.25/3.42 秒每步，355M AdamW/Sophia-H 1.77/1.88；两者均不能无条件用作者文字的 `<5%` 统一回填。Fig. 8 在 30M 中每步刷新虽改善相同步数的 loss，但报告代价约 50%、相同算力下不及每十步刷新。保基线调参、真实每步费用、到目标的完整成本与独立质量四个量；未复现曲线或将不同运行规模、训练数据接成同一估计。Ch28 已分训练稳定性、优化代价与质量判断，修订只保报告限定的比较合同。

### [ReMax: A Simple, Effective, and Efficient Reinforcement Learning Method for Aligning Large Language Models v2](https://arxiv.org/pdf/2310.10505v2)

同期 Replacement #677；[10-18 v1 记录](../18/README.md)不移动。v1 摘要以 GPT-2 137M 的 IMDB 匹配奖励曲线 ~2.2 倍墙钟为头条，v2 把这条保在附录/Fig. 6，同时主文改以带条件的 7B per-iteration 代价；§5/Table 1 用 8×A100 40GB、ZeRO-2 列 OPT 1.3B 两侧 3s，Llama2 7B 加 offload 的行是 ReMax 14s、**PPO 26s（estimated）**，不是同工况双方实测，原配对中 PPO 显存先不满足。§§4–5 的代价近似是 PPO `x+2y` 对 ReMax `2x+y`（x 生成、y 反向），x≈y 时差消失，生成主导时不能沿用 2 倍；小模型曲线又使用四轮 PPO off-policy 更新而非 7B 估算的一轮。报告的相近奖励并不证实人类偏好、策略更新步数或完整服务成本等同。仅保版本明确标出的估计/实测界线；未复现实验或补运行不存在的 PPO 工况。Ch31/33 已分 reward、reference、policy、真实 rollout 与去 critic 的代价转移，不作 Books 新增。

### [Collective Constitutional AI: Aligning a Language Model with Public Input](https://web.archive.org/web/20231018160207id_/https://www.anthropic.com/index/collective-constitutional-ai-aligning-a-language-model-with-public-input)

按 [CIP 首方联合发布](https://www.cip.org/blog/ccai)的结构化日期 `2023-10-17T11:01:38-06:00` = 北京时间 10-18 01:01:38；[合作方公开链接](https://twitter.com/collect_intel/status/1714362592980808039)也在该窗。技术正文有 10-18 16:02:07 UTC 的近同期回放，复核设计、分析、训练评估、限制四段，不用回放钟替代发布时间。约千名筛选过的美国成年人提出 1,127 项陈述和 38,252 票；研究者丢弃无效输入、要求两个意见组内的共识，然后人工把开放式陈述转成二选一可用的比较原则。是两道不同的变换：群内筛选不是人口普查，改写不是票数运算。

团队按相同 CAI 流程对照两个 Instant-sized 模型，仅改变 public/standard constitution；成品 Instant 1.2 有产品功能混杂，另作 sanity control。报告的受限 MMLU/GSM8K 或成对评审无显著差，不是证明等价；BBQ 九切片的较低偏见分与 OpinionQA 仍有人群失配可以并存。只采用方法与公开文字/表图说明，不把这些防御性结论外推到未测群体、民主授权、模型安全或训练净成本，未复现。Ch31 同一段已经区分两种原则来源、共识排序、聚类版本与独立批准；本作的分群筛选与人工转成成对比较的具体程序保在报告，不把它升级为通用授权或另写。

### [KG-GPT: A General Framework for Reasoning on Knowledge Graphs Using Large Language Models](https://arxiv.org/html/2310.11220v1)

同期 New #252。v1 §§2.1–2.3 将问题拆成单关系子句，在已知原图与输入实体下先用 schema 约束关系候选，按选中关系取原三元组，最后由模型读证据子图。不含实体链接端到端保证，也不是确定性证明器。§4 Tables 2–3：MetaQA 12-shot 三跳 94.0，4-shot 46.6，而专用 UniKGQA 99.1；作者对每类 100 道错题的阶段归因在三跳全落拆句，但原数据没有种子实体对应的真值子图，只能当有条件人工诊断。需分开记录实际实体与关系版本、图召回和答案，不以只在错误样本推定全流程贡献；全提示、图与验证均计费。Ch76 原生 KG 的「关系计划与边存在」段及邻接的分两次查询段已覆盖消费者边界，留此为早期有限实例，不增章或另写通用架构。

### [BLoad: Enhancing Neural Network Training with Efficient Sequential Data Handling](https://arxiv.org/pdf/2310.10879v1)

同期 New #104。v1 三页稿 §§III–IV/Fig. 5–7/Table I：把短视频拼成固定大小块，装不满的尾部才 padding，另外保存每个视频的起始偏移；DDS 递归消费前帧输出时在这些偏移处断开上一视频状态。减少 padding 与是否保留各序列语义是两件事，保存偏移却不让模型消费并不够。Action Genome / DDS / 8×A100 40GB：block pad 的 padding 数 3,695 对全 padding 534,831，后者未完成对比质量；相较 mix pad（37,712 padding、删 40,289 帧、40 min/epoch），block pad 不删帧、41 min/epoch，Recall@20 43.3 对 42.1。sampling 只 18 min 但删 92,271 帧；不作同人口净加速断言。未复现 step/batch 路径，也不移用为 LLM 打包倍数。Ch36 已有固定步工作身份、分桶和真实 shape 成本，Ch28 已按边界把可读历史和监督分验；递归 reset 是同一隔离原则的受限例证，不增书段。

### [ClarifyGPT: Empowering LLM-based Code Generation with Intention Clarification](https://arxiv.org/html/2310.10996v1)

同期 New #157。v1 §3.2–3.4 只采普通功能测试场景：多个候选在相同可控测试输入上的结果分歧用于生成具体澄清问题，用户回答后再形成最终需求。不把候选一致当问题无歧义，错误实现、测试不足和随机行为也会错判。§§5.1–5.2 Tables 2–3：GPT-4 的真人反馈 MBPP-sanitized Pass@1 为 80.80 vs 直接 70.96，扩展测试 MBPP-ET 为 60.19 vs 51.52，报告口径是真人十参与者且每题三回复取均值；不是四个真人数据集（正文泛称与表不齐）。模拟用户看 gold 测试，不代真人；复杂输入/无返回和一般环境副作用都不在证据范围，额外候选、测试、问答和重生成须计费。

Books：已就长期差额深入复读 §§3.2–3.4、Tables 2–3 与 §6.2，写入 [Ch78 意图澄清](../../../../books/part-07-agent/78-tool-calling.md#偏好当前观察与意图澄清)候选分区之后、询问信号之前（`SF-2023-ARXIV-2310-10996`）。可检验的功能分歧只帮助确定问什么；覆盖不足或一致错时仍可直接确认，不替用户选择解释、执行授权或独立功能验收。[独立写后通过](../_sources/daily-20231019/SOURCES.md#bitnet-与-clarifygpt-实际写后)。

### [Large Language Models Are Latent Variable Models: Explaining and Finding Good Demonstrations for In-Context Learning v3](https://arxiv.org/html/2301.11916v3)

同期 Replacement #459。对照 [v2](https://arxiv.org/pdf/2301.11916v2) 与 v3 §§3–4/Table 1/Appendix B：原“用标注任务示例学连续概念 token，再以预测它们的似然挑示例”不是 v3 新算法；这些 token 是选择器使用的代理，最终生成模型仍只收到实际演示。在新增数学题上，四例用于回答而非更新消费者参数、候选由 7B 或 1.5B 模型选。作者称抽取 200 测题，不反推未公布的整数成功数；无计算器、固定 greedy 数字答案匹配。对 Llama 2 7B，匀选/相似/7B 选择分别 11.4/13.1/19.3；在 70B 上，从 GPT2-XL 选例的 52.9 还低于相似法的 53.5；更小的选择器不是普遍可换。与 prompt tuning 的不足 4% 不可误作等算法/等训练预算对照，随机概念 token 的检查也不是对模型内部推理的否证。另有示例数从 8 增到 16 时匀选的人口均分反退及个别任务对顺序更敏感，不把 4-shot 结果作为通用策略。Ch74 已分选例与顺序、训练/开发与独立回归，并应计入选择器训练、候选打分和完整推理；无额外 Books 差额。

### [USDC: Unified Static and Dynamic Compression for Visual Transformer](https://arxiv.org/html/2310.11117v1)

同期 New #213；arXiv 备注写 2021 完成，是作者完稿而非已公开证据，定点题名未得到此前带公开时间的原件。v1 §§3.2–3.4、Fig. 4、Tables 2–3/附录 D：先确定静态移除与基座选择，再在实裁剪的模型中逐层选门网络及按输入改变计算；门由组内特征均值决定，训练大批按不同子组大小作增强以应对推理小批，不能把样本级门和同批共享等同。DeiT-S 对照 3.40/3.36/3.35 GFLOPs 下，静态/动态/联合分别 77.97/78.13/78.96。训练 batch 256 时搜索门的推理 batch 256/32/2 为 78.89/78.93/78.98，差幅有限；T2T-19 联合后仍从原 81.9 跌到 81.3。量减少不等真实吞吐，未核实现、队列重批或跨请求隔离，不把 ViT 现象无条件搬到 LLM。Books 仅报告：既有 Ch49 已分静态产物和输入依赖执行；上述对照未固定目标样本并单独替换组员，不支撑服务中的组员效应、净收益或部署规则，未改该章稀疏段。

### [Show-1: Marrying Pixel and Latent Diffusion Models for Text-to-Video Generation v2](https://arxiv.org/pdf/2309.15818v2)

同期 Replacement #615。实际完整读取 [v1](https://arxiv.org/pdf/2309.15818v1) 13 页与 v2 14 页，着重比较正文 §§3.6、4.2/4.4 与表。v2 的 Table 3 新增以 120 条提示从模型间成对选择的 AMT 验证，分画质、文图对齐、运动；对 ModelScope 相对分为 62/63/63%，对 ZeroScope 为 62/58/59%，不是与封闭模型等价对照，也不直接控制各阶段或核算相同分辨率、训练/服务成本。新附录 Table 5 把 keyframe 配置列 120k 步，v1 主文写 100k；不把差额自动当成一次新完整训练。MSR-VTT Table 2 沿用同一客观比较：本文 FID-vid 13.08，ModelScope 11.09，作者 headline 不能覆盖该项反侧。v1 Table 3/v2 Table 4 都把 `latent-based → pixel-based` 印了两次，分别对应 72GB 与 15GB，但段落叙述称最佳是低分辨率 pixel 及高分辨率 latent；不替作者纠正表，让该格停留未知，无修订后全链显存净省证明。Ch66 已要求生成视频的画质、文本忠实和过程条件分验；Ch24 的级联与上游误差只作机制邻文，不承接有歧义的显存数字，不复现视频或人工实验。

### [A decoder-only foundation model for time-series forecasting](https://arxiv.org/html/2310.10688v1)

同期 New #29；Google 署名原版命名 PreDcT，和后来品牌发布分开。v1 §4/Fig. 1/Eqs. 3–6：对不重叠的输入 patch 编码，在因果主干的各历史位置回归随后的 `h` 个连续数值，`h` 与输入 `p` 可以不同；各位置的未来监督范围在 `h > p` 时相互重叠，不是独立样本，更不表示推理可读取真实未来。推理回灌的是预测数值而非正确未来或隐状态；宽输出把长预测减少为更少的回灌轮次，却不自动缩小每轮 head 的代价、误差相关性或全部计算。§5.2 Table 6 的 512 点对照，32 对 128 分别要 16 对 4 轮；ETTh1 NRMSE 0.746→0.724（原 Table 6），同模型不是任意换 `h`，是用不同宽度训练的 ablation。§5.1–5.2 Tables 2–5 仍有监督基线、同数据训练的 PatchTST 在个别切片更优；跨目标混合训练和所测 225M / 约 1B 时间点不认证任意领域、分布外或概率校准。更长 context、宽输出和实际回灌强度须各自验收；没有整请求耗时与工程复现。

Books：复读 Ch18「块级输出还要定义联合分布与离散反馈」：已分 patch/概念的内部时钟、每轮提交宽度及下一轮实际消费的状态，并比较不改变推理步长的多步监督与真实块级提交。PreDcT 连续数值与长头跨度的具体证据保留，不能把重叠训练目标推广成生成接口的统一实现，不再请求写书。

### [SD-HuBERT: Self-Distillation Induces Syllabic Organization in HuBERT](https://arxiv.org/html/2310.10803v1)

同期 New #70。v1 §§2–4/Tables 1–2：移动平均教师读句级聚合 token，学生读掩蔽或变形的帧；再从帧表示按结构分段，不把教师句嵌入本身当离散音节。边界 F1：原 HuBERT 35、自蒸馏 67、去掉 mincut 60；任务变化不是只靠 encoder 的可见结构。SSABX 的 3,000 个三元组按文字 embedding 相似性构造并做不同说话人等筛选，SD-HuBERT 90、VG-HuBERT 77，去 re-init 91 而全重置 46。它不是独立语义真值或音色恢复，模型层、分段算法、标签边界误差要分开验，未做实际码流或生成回归。Ch23 已分可变长度边界、片段内容与交易成本，保为句级监督能改边界的早期例证，不改写默认声学 token 接口。

### [Large Language Model Unlearning](https://arxiv.org/html/2310.10683v1)

同期 New #25；[作者仓库](https://github.com/kevinyaobytedance/llm_unlearn)的当前主支初次提交钟为北京时间 10-20，不拿该钟覆盖 arXiv 公告。本次只读防御性删除评估：v1 §5.3/Table 4 给模型加入已知目标书籍语料后，分别验证训练内目标、留出目标提示和普通输出。Llama 2 7B 在表中两个目标分区以重叠代理计为 81/81%，对照更新后为 0/0 或 1/1%；但相关输出被作者标为不具意义，分区低分可能是退化而不是真实移除。原指标文字还单独提到重复字符与 BLEU 的例外，不能拿“低 BLEU”自签有意义替代。未用只见 retain 数据的重训模型验证训练影响、未计全量效用或更广恢复测试，不宣称删除、合规或通用安全。Ch66 的原段已把 suppression、重训参照和 retain utility 分开，本项只是反例，不新增 Books 或采用任何安全相关生成示例。

### [Approximating Two-Layer Feedforward Networks for Efficient Transformers](https://arxiv.org/html/2310.10837v1)

原 [CS 公告](https://web.archive.org/web/20231019000238id_/https://arxiv.org/list/cs/new#item84) New #84；开放会议历史的精确日时未证，仅采用该公告事件。v1 §§6.1–6.3/表 1–3 将已算出的神经元响应做 top-k 的观察，与用投影路由到较大计算组的可训练算子分开。WikiText-103 47M：dense PPL 11.81、组稀疏 11.71，表 3 的 25% 是作者计数，明确没计选专家线性投影，不是完整 Transformer FLOPs 或系统吞吐；单扩 expert 不扩主干的 238M 反例 PPL 10.37，不及 262M dense 的 9.46。实际要计选择、分组、布局和显存，规模或不规则执行失配用 dense。Ch21 已分别比较 FFN 局部、整网计算及执行负担，Ch28 另管训练时实际可用的稀疏 operand/layout；未据其小规模工作点申请共有写入。

### [Reusing Pretrained Models by Multi-linear Operators for Efficient Training](https://arxiv.org/html/2310.10699v1)

同一原榜 New #36；NeurIPS [论坛](https://openreview.net/forum?id=RgNXKIrWyU)未提供本次可验证的更早公开钟，只定该公告。v1 §§3–4、Fig. 7 与附录 A6：以低秩多线性算子联合源权重来构造扩后初始化，交之后的普通训练，不是目标模型运行时替换。作者相对 scratch 的目标损失点估算 DeiT/BERT/GPT FLOP 节省 76.4%/39.2%/59.9%，所用短适配与应用设置不同，不能当相同生命周期计费或固定墙钟倍率；BERT 表 3 中 CoLA 也不是同向占优的保证。Ch28 已要求验增长起点、优化器状态、续训 horizon 和保守重温/标准训练，联合映射是其中一份受限的候选证据，不写 Books。

### [Coarse-to-Fine Contrastive Learning in Image-Text-Graph Space for Improved Vision-Language Compositionality v2](https://arxiv.org/pdf/2305.13812v2)

原榜 Replacement #534。固定 [v1](https://arxiv.org/pdf/2305.13812v1) 16 页至 v2 24 页，v2 App. A.3/表 8–9 加入 WiSE-FT：混合不同学习阶段的图像编码器权重，未在运行时重新组合文本负例。作者组合任务均值由 74.29 落到 72.88，ELEVATER 加 ImageNet 的 21 项 zero-shot 分类均值由 55.7 升到 56.8；两组人口、测试尺度不同，分别保存，不把均值当无损或部署净益。额外 checkpoint、组合选点及逐域回归都计费；不合时保原没有插值的模型。Ch23 已区分训练负例与不同消费者的独立验收，本次不把有限折中列为通用准则。

### [TEQ: Trainable Equivalent Transformation for Quantization of LLMs](https://arxiv.org/html/2310.10944v1)

原榜 New #128。[Intel 团队 9 月公示](https://medium.com/intel-analytics-software/effective-weight-only-quantization-for-large-language-models-with-intel-neural-compressor-39cbcb199144)已讲可训练等价缩放、公开 v2.3 及 INT4 结果；本日只取固定 v1 §4.2 表 3–4、附录 A.2 表 7 的新增对照。LLaMA-7B、W3G128 在表 7 对 GPTQ act-order 的 WikiText-2 PPL 为 6.89 vs 8.29，但 W4G128 为 5.97 vs 5.82；组合列 W4G128 为 5.82，未普遍胜。等价性针对量化前能折入邻层的变换，不是低比特输出保持或所有层覆盖；还要计训练缩放、校准、导出和实际 kernel 回归，表不构成服务净速。Ch49 已区分量化产物形成与执行支持，不从一个 bit 组建议默认迁移。

### [QADYNAMICS: Training Dynamics-Driven Synthetic QA Diagnostic for Zero-Shot Commonsense Question Answering](https://arxiv.org/pdf/2310.11303v1)

原榜 New #285。[10-16 公共推送及实现](../_sources/daily-20231019/SOURCES.md#末轮确版与归属处置)已经有选项筛选、数据筛选和训练脚本；这里只采用固定 v1 §§3.4、4.2–4.4 表 1 的对照，不称方法首发。同 DeBERTa-v3-Large 435M，33% 训练子集下 QADynamics 难题未过滤为五任务 74.5，混合过滤 76.0，同配比经典训练动态混合 74.9；但 SIQA 的混合 65.6 低于仅筛假负对照 66.9。模型统计可提出疑似错标与负选项，不是新真值；表 2 印刷总数与比例不直接相除，不用它宣称准确剔除比例。各轮诊断、候选复核及重新训练都计费；保人工标签、未筛选与等比例随机对照。Ch27 已把代理置信和真值处置分开，不另立规则。

### [Effective Long-Context Scaling of Foundation Models v2](https://arxiv.org/pdf/2309.16039v2)

[同期 CS 公告 Replacement #616](https://web.archive.org/web/20231019000238id_/https://arxiv.org/list/cs/new#item616)列在 `Replacements for Wed, 18 Oct 23`；[版本史](https://arxiv.org/abs/2309.16039v2)的 10-17 17:32:17 UTC 是修订提交钟。[09-28 日报](../../09/28/README.md)保留 09-27 的 Meta 机构披露，[09-30 来源账](../../09/_sources/daily-20230930/DISCOVERY.md#原榜遗漏增量复核)已核 09-29 的 arXiv v1 公告与同贡献去重。本日只收 v1 → v2 的理论勘误。

对照固定 [v1 pp.19–20](https://arxiv.org/pdf/2309.16039v1#page=19) 和 [v2 pp.19–20](https://arxiv.org/pdf/2309.16039v2#page=19)：附录 Theorem 1 比较同一非零向量经 RoPE 的 PI 与 ABF 变体映到相邻位置时的量。v1 定义及定理左、右界之间写的是 `Re⟨a,b⟩/(‖a‖‖b‖)`，但证明展开已对各二维旋转块的相位差取正弦并按分量平方加权；v2 把比较量改成 `Im⟨a,b⟩/(‖a‖‖b‖)`，与该展开一致。后者交换两个向量会反号，不能理解为普通欧氏夹角的正弦，也不能反用该界证明余弦相似度。这修正的是相邻一步、指定参数条件下的理论界读法，不是新的 RoPE 方法，不检验长距任务质量或可用窗口。Ch22 已区分位置表示、训练长度与实际读出；这次仅报告，不写 Books。

## 5. 缺口与下一步

- **独立复核范围：** §3 的 23 项均有对应 §4 证据（12 项深入、11 项标准），已核全部入选、#616 勘误的确版、关键排除和按来源、主题、理由分层的样本。实际报告的来源和独立复核见 §6，不把宽榜当逐条完成范围。
- **Books 处置：** 13 项已有覆盖、8 项仅报告、2 项已整合。[BitNet 与 ClarifyGPT 的非作者实际写后](../_sources/daily-20231019/SOURCES.md#bitnet-与-clarifygpt-实际写后)均通过；USDC 依[写前裁定](../_sources/daily-20231019/SOURCES.md#非作者写前裁定)仅报告，#616 不申请写入。两处实际写后的通过不等于整日通过。
- **本窗终态保留项：** 仅用户可恢复暂停来源。OpenReview 七个具名固定底稿不可达，须按[逐项缺口](../_sources/daily-20231019/SOURCES.md#当批匿名稿差分缺口)取得匹配当批原件才重开，不以晚近 arXiv 版补抄。§2 的未捕获分类历史页和具名机构切片须有目标日期分类公告、同期可定日目录或具名官方原件方可定点重开。这些缺口不支持本窗正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：root（非原候选和两处实际书稿作者）。

结论：通过

[非作者实际复核](../_sources/daily-20231019/SOURCES.md#非作者日级实稿与同期回放)覆盖 23 个家族的归属和可采用证据、重要版差和代表排除、实际日源的停止边界。补读 OpenAI 同期首屏和 API 后同步 §2；#616 只采理论界对象的勘误。两处 Books 分别核对原件、实段和相邻内容，旧回执不替代实际写后；未把暂停源、未取附件或未归档分页用作通过证据。结构校验用 `python3 scripts/validate_research.py --report papers/2023/10/19/README.md`，不代语义验收。
