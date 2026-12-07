# Daily Research — 2024-01-25

**规范：** V3
**窗口：** 2024-01-24 ～ 2024-01-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T11:30:48+08:00

## 1. 结论

本窗收 44 个家族：31 个 New、1 个 Cross、11 个重要修订、1 个工程事件；19 项深入、25 项标准审阅。5 项已有 Books 覆盖，39 项仅报告，未改书稿。草稿提速不授任意采样等价，整段视频的单次去噪遍历不等于一步采样，客户端停顿也不等于模型解码慢。旧件与缺精确时间的条目另列 §5，不以历史目录未见条目断言无遗漏。

## 2. 来源覆盖

[当天原榜、初筛与核查停点](../_sources/daily-20240125/DISCOVERY.md)。仅检查 Daily 清单和实际触发的来源；历史页上未见条目不代表实际空窗。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [01-21](https://web.archive.org/web/20240121032655id_/https://openai.com/research)和 [01-31](https://web.archive.org/web/20240131194027id_/https://openai.com/research)回放 Research Papers 段首项分别为 12-14/01-31，后者紧接 12-14 项；[RSS](https://openai.com/news/rss.xml)解析 1,444 条有效时间，本窗无；[Embeddings/API 公告](https://openai.com/index/new-embedding-models-and-api-updates/)原页标 01-25 | 已检查 | 仅可见 Research 与 RSS 口径；不证明所有渠道，次日公告不归本窗 |
| SRC-ANTHROPIC | [01-19](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)与 [01-28](https://web.archive.org/web/20240128223818id_/https://www.anthropic.com/research) Research 页实际可取，历史卡可见最新同为 01-14 | 受阻 | 同期 News 或独立技术披露未恢复；不以研究卡推全渠道 |
| SRC-GOOGLE-AI | [Google Research 1 月月档](https://research.google/blog/2024/01/)读至月档末，最近邻 01-23/01-26；Lumiere 项目页、N230 ASR 定点回源；AutoRT 精确旧稿和本窗 v1 已对读 | 受阻 | 具名已查；普通论文目录非逐日历史切片。缺同期研究列表或新原件 |
| SRC-META-AI | [01-19](https://web.archive.org/web/20240119190824id_/https://ai.meta.com/research/)与 [01-29](https://web.archive.org/web/20240129125156id_/https://ai.meta.com/research/) Research 回放为同一精选板块，从 NLLB 至图像检索 backfilling；以同期模型/训练主题做具名查询 | 受阻 | 不把精选当成逐日历史；需同期按日原件或独立实质披露 |
| SRC-QWEN | [旧博客第 8 页](https://qwenlm.github.io/blog/page/8/)页尾为 01-25；[第 9 页](https://qwenlm.github.io/blog/page/9/)首项为 01-23；[Introducing Qwen](https://qwenlm.github.io/blog/qwen/)有 `2024-01-23T22:13:29+08:00` | 已检查 | 仅博客可见日期段，不宣称其他 artifact 渠道全部覆盖 |
| SRC-DEEPSEEK | [01-13 历史官网](https://web.archive.org/web/20240113134135id_/https://www.deepseek.com/)仅入口；Coder v1 为 01-26 榜 #215，Base/Instruct v1.5 的两次可见权重提交均为 01-26 北京时间 | 受阻 | 具名事件不归本窗，仍缺同期研究列表或别的独立具名技术事件 |
| SRC-MOONSHOT | [01-29 Kimi 产品回放](https://web.archive.org/web/20240129143743id_/https://kimi.moonshot.cn/)可取，现[平台更新](https://platform.kimi.com/blog/posts/changelog)无可见 2024 段 | 受阻 | 缺同期技术目录，不从产品站判断无发布 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不检查或采用等价材料 | 受阻 | 仅用户明确恢复后重开 |
| SRC-ZAI | 官方 Research 当前 200；Wayback 对目标日最近仅给 2026-06-28 定位；ChatGLM3 作者仓与系列报告定点回源 | 受阻 | 未见当窗具名原件；当前 Research 不代表历史 |
| SRC-BYTEDANCE-SEED | [论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=false&count=20&page_token=0) US 升序 0/20/40 页实返 18/17/12、末页 `has_more=false`；CN 同三页无对象；博客 US 止 token 20、CN 止 token 40，均仅见 10/12 月两条 | 受阻 | 论文实返中无目录日期落窗，但声明总数 52，不能证明漏返对象或站外独立披露没有当窗记录 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)入口 200；[千帆更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)只作产品旁证，未给本窗技术稿 | 受阻 | 缺同期技术博客/确版原件；不能从现入口判断零 |
| SRC-XIAOMI-MIMO | [小米 2025Q1 业绩报告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)载 MiMo 2025-04 引入 | 不适用 | 本窗该来源尚未存在 |
| SRC-MINIMAX | [中文发布 API p9](https://www.minimaxi.com/api/news?page=9&locale=zh)已到 `hasMore=false`，可见最早日期 2024-10-23；核英文/Agent Blog 及 abab6 具名线索 | 受阻 | 未找到同期官方正文或技术目录，不将中文末页当本窗零产出 |
| SRC-ARXIV | [1 月 24 日同期原榜](https://web.archive.org/web/20240124051702id_/https://arxiv.org/list/cs/new)重算单页 New #1–306、Cross #307–347、Replace #348–562，562 个不同 ID；三段到尾，按主题定点复审题摘、原类归窗与重要父子版差分，见[作者停点](../_sources/daily-20240125/DISCOVERY.md#作者投影冻结与来源终点) | 已检查 | 只覆盖该榜和实际回源范围，不是所有原类榜、逐项全文或无遗漏的证明；C315 归窗未闭，隔离见 §5 |
| SRC-OPENREVIEW | 具名触发 N16、N242、N289、N303；取较早工作坊防御原件及 N242/N289/N303 论坛回放，实核主帖权限和时间；N289 该论坛公开晚于本窗 | 受阻 | N242/N303 的公开早于本窗，但缺本窗前精确附件与重要差分；N16 只留防御差分边界。现站触发验证/403 后停止，见 §5 |
| SRC-LLAMA-CPP | [主线 01-23～25 日期页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-23&until=2024-01-25)实返 16 条，无下一页；按 UTC 边界 3 个进窗，2 个 Nix 构建调整，#5100 有[明确合入记录](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5100) | 已检查 | 限主线合入和补丁，不推发布包、编译、正确性或提速 |

## 3. 候选与判断

下表列本窗能够归属的家族，不把贡献准入直接用作首次公开或版本实变的证明。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Large-scale RL for Diffusion Models v1](https://arxiv.org/html/2401.12244v1) | 2024-01-24 | 用在线样本与不同奖励更新生成分布，比较普通图像的偏好和构图；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 终态反馈与信用分配](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成后训练轨迹概率反馈与信用分配)；具体训练规模与代理反侧留报告 |
| [BiTA v1](https://arxiv.org/html/2401.12522v1) | 2024-01-24 | 可训练小参数块使同底座并行草稿和树验证，贪婪保持条件不移给随机采样；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 草稿条件与 target commit](../../../../books/part-05-inference-system/48-speculative-decoding.md#并行草稿的条件依赖与训练目标)；特定软嵌入与硬件数据留报告 |
| [Benchmarking LLMs via Uncertainty Quantification v1](https://arxiv.org/html/2401.12794v1) | 2024-01-24 | 在分类任务中让预测集合大小进入准确率比较，实测排序可逆；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 排序、校准与放行分责](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)；UAcc 工作点留报告 |
| [Lumiere v1](https://arxiv.org/html/2401.12945v1) | 2024-01-24 | 整段低分辨率时空去噪改变关键帧插值的跨帧约束，但不省扩散步骤及空间放大；2 + 2 + 3 = 7 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 下的历史短片实现；没有同预算因果证据，不改整体去噪与分窗的选择 |
| [Structural Recursion v1](https://arxiv.org/html/2401.12947v1) | 2024-01-24 | 用训练支撑稀疏的深递归边例和干预区分表面准确与规则拟合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`WORLDVIEW-LLM-INTELLIGENCE` 下的特定形式语法反例，不作一般可计算性结论 |
| [Chatterbox v1](https://arxiv.org/html/2401.12961v1) | 2024-01-24 | 明确传输侧队首等待和渲染停顿的代价，用同模拟比较冗余与恢复；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42 指标的观测时间边界](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#指标必须绑定时间边界)；具体协议试验留报告 |
| [Calibrating Transformers via Sparse Gaussian Processes v2](https://arxiv.org/html/2303.02444v2) | 2024-01-24 | 重要修订，不重复评分：澄清 ECE/MCE 按全部类别概率计算，不能按 top-class 校准阈值横比 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 下的确版评价口径，不重报母方法 |
| [SpecInfer v3](https://arxiv.org/html/2305.09781v3) | 2024-01-24 | 重要修订，不重复评分：补树构造、共享前缀执行与采样实证，随机等价定理非本次新增 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 草稿条件与目标验收](../../../../books/part-05-inference-system/48-speculative-decoding.md#并行草稿的条件依赖与训练目标)；具体数字留报告 |
| [OWQ v3](https://arxiv.org/html/2306.02272v3) | 2024-01-24 | 重要修订，不重复评分：将高精弱列从存储表示扩到可训练适配参数，加入 WCT 对照 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` 下的版本限定适配，不认等费用或默认优于 QLoRA |
| [SpeechTokenizer v2](https://arxiv.org/html/2308.16692v2) | 2024-01-24 | 重要修订，不重复评分：新增结构和蒸馏轴的对照，BiLSTM/RVQ 本身非本窗新机制 | 深入完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的普通语音读出分项 |
| [Retrieval meets Long Context LLMs v2](https://arxiv.org/html/2310.03025v2) | 2024-01-24 | 重要修订，不重复评分：增少样本示例检索与相同底座无检索对照 | 深入完成 | 仅报告：`AGENT-RAG` 的 LongBench 示例检索，不改长上下文默认 |
| [EMO v5](https://arxiv.org/html/2310.04691v5) | 2024-01-24 | 重要修订，不重复评分：代价矩阵用的 LM head 嵌入改为与训练参数同步更新，而非初始化后固定 | 深入完成 | 仅报告：`TRAIN-PRETRAINING` 的确版训练合同，是否重跑及收益归因未证 |
| [llama.cpp #5100](https://github.com/ggml-org/llama.cpp/commit/1387ea21178f9f154944013d4dd9764b54c69deb) | 2024-01-24 | 计算图按请求取视图而输入存储按 context 生命周期分配，改变输入和 compute buffer 的归属；2 + 2 + 2 = 6 | 深入完成 | 仅报告：`INFER-REQUEST-LIFECYCLE` 的历史输入缓冲实现，未核运行 |
| [GRATH v1](https://arxiv.org/html/2401.12292v1) | 2024-01-24 | 迭代更新自生成偏好对，区分训练偏好与真实性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DPO` 下的有限对照，不用自标正例冒充事实 |
| [QA-BWNAS v1](https://arxiv.org/html/2401.12350v1) | 2024-01-24 | 分块量化感知搜索给出查表、架构及低比特联选的成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` 下的端侧小 CNN 对照，不外推 LLM |
| [ACS v1](https://arxiv.org/html/2401.12377v1) | 2024-01-24 | 输入依赖的动态小 kernel 以限窗检测安全并行，将软件同步和硬件协作分开；2 + 2 + 3 = 7 | 深入完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` 下的动态图执行边界，不当作 LLM 调度默认 |
| [LinC v1](https://arxiv.org/html/2401.12406v1) | 2024-01-24 | 比较额外有标注样本用于线性校准还是直接当示例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的小样本校准工作点 |
| [The Neglected Tails of VLMs v1](https://arxiv.org/html/2401.12425v1) | 2024-01-24 | 评估预测的概念频数，再分别改变同义词和类平衡训练样本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的概念频率代理与窄分层证据 |
| [CIM-MLC v1](https://arxiv.org/html/2401.12428v1) | 2024-01-24 | 编译计划跨核心、矩阵和向量粒度同时映射与排程；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` 的专用架构映射类比，不承诺后端兼容或资源收益 |
| [Vary-toy v1](https://arxiv.org/html/2401.12503v1) | 2024-01-24 | 小底座视觉词表生成让普通物体正样本进入原文档取向的数据流程；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的具体配置，不认正样本独立因果 |
| [Convolutional Initialization v1](https://arxiv.org/html/2401.12511v1) | 2024-01-24 | 固定和可训练 Q/K 分开检验卷积先验是否只需初始化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`WORLDVIEW-REPRESENTATION` 的小数据可迁移假设，不当默认初始化 |
| [DDMI v1](https://arxiv.org/html/2401.12517v1) | 2024-01-24 | 连续坐标表示不直接生成 INR 权重，改变潜变量与固定读出器之间的分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的特定连续表示和采样预算 |
| [DREditor v1](https://arxiv.org/html/2401.12540v1) | 2024-01-24 | 固定检索底座并适配表示映射，分开重训练与索引生命周期；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` 的限域适配工作点，不授免重建索引 |
| [Can Large Language Models Write Parallel Code? v1](https://arxiv.org/html/2401.12554v1) | 2024-01-24 | 并行代码评价把编译、测试正确性、运行和相对串行速度分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的离线普通代码评测 |
| [LLMCheckup v1](https://arxiv.org/html/2401.12576v1) | 2024-01-24 | 解释工具参数解析和解释正确性分开，输出预算对 parser 非单调；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`AGENT-TOOL-CALLING` 的受限解析，不认证自解释真值 |
| [ChatDOC PDF Structure v1](https://arxiv.org/html/2401.12599v1) | 2024-01-24 | 保留页表结构会改变可取证据，模型结果仍受排名和窗口预算影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` 的受限格式对照，不推单一 parser 归因 |
| [Energy-based Automated Model Evaluation v1](https://arxiv.org/html/2401.12689v1) | 2024-01-24 | 将样本能量变成目标域模型表现估计，分开排序和绝对误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的漂移代理，不授免标签放行 |
| [Non-autoregressive ASR Fusion v1](https://arxiv.org/html/2401.12789v1) | 2024-01-24 | 分段重评分独立于声学路径，词表与 LM 尺度可调且边际增益递减；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的普通识别读出，不推流式 SLO |
| [Quality Estimation as a Reward v1](https://arxiv.org/html/2401.12873v1) | 2024-01-24 | 可观测的奖励过优化反例要求另验任务质量，局部惩罚不是通用修复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-RLHF` 的机器翻译代理与人评对照 |
| [RTVLM v1](https://arxiv.org/html/2401.12915v1) | 2024-01-24 | 防御测试不能用同一代理分同时签发忠实度、拒绝与正常任务效用；2 + 2 + 2 = 6 | 深入完成 | 仅报告：`PLATFORM-SECURITY` 的防御评估分母，不采测试操作 |
| [Meta-Prompting v1](https://arxiv.org/html/2401.12954v1) | 2024-01-24 | 在同一基础模型内把任务拆分与多次调用费用明确列入编排对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-WORKFLOW` 下普通离线任务，不采用自主执行流程 |
| [Raidar v1](https://arxiv.org/html/2401.12970v1) | 2024-01-24 | 分开域内与迁移检测，同一 F1 不能承担误报验收或作者归因；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的防御检测指标 |
| [In-Context Language Learning v1](https://arxiv.org/html/2401.12973v1) | 2024-01-24 | 形式语言任务将触发条件读出与植入 n-gram 层的架构反侧配对；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`WORLDVIEW-LLM-INTELLIGENCE` 的正规语言与小模型对照 |
| [Visual Chain-of-Thought v3](https://arxiv.org/html/2305.02317v3) | 2024-01-24 | 重要修订，不重复评分：新增下游人评的胜/平/负拆分，不能从中间材料一致性推任务净收益 | 深入完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的普通任务评价 |
| [PASS v2](https://arxiv.org/html/2310.08535v2) | 2024-01-24 | 重要修订，不重复评分：新增无总结器对照，状态语法符合和任务层收益不可互换 | 深入完成 | 仅报告：`AGENT-WORKFLOW` 的离线校验边界 |
| [MARVEL v2](https://arxiv.org/html/2310.14037v2) | 2024-01-24 | 重要修订，不重复评分：更新模态与替换消融的测量差额，原插件与邻近 token 不是本次新机制 | 深入完成 | 仅报告：`AGENT-RAG` 的原始视觉证据与代理嵌入比较 |
| [AgentCoder v2](https://arxiv.org/html/2312.13010v2) | 2024-01-24 | 重要修订，不重复评分：增加同一与分离作者的测试覆盖比较，区别覆盖率与正确测试 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的普通离线代码验证 |
| [Federated Privacy-Preserving Data Management v1](https://arxiv.org/html/2401.12393v1) | 2024-01-24 | 私有数据驱动的架构搜索与随后 DP-SGD 重训必须按完整发布产物会计；3 + 2 + 2 = 7 | 深入完成 | 仅报告：`PLATFORM-SECURITY` 下的会计边界反例，不认 demo 的隐私保证 |
| [Tiny Multi-Parallel Data v1](https://arxiv.org/html/2401.12413v1) | 2024-01-24 | 少样本多平行译对的方向覆盖与训练数目、旧方向回归须分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-SFT` 的受限数据支持条件，不说 100 个普通样本通用 |
| [Wasserstein Differential Privacy v1](https://arxiv.org/html/2401.12436v1) | 2024-01-24 | 换分布距离改变邻接保证与组合计算，不能拿不同 epsilon 直接比强弱；2 + 2 + 3 = 7 | 深入完成 | 仅报告：`PLATFORM-SECURITY` 的有条件理论分支，不采用通用 DP 认证 |
| [Knowledge Distillation to Emergent Communication v1](https://arxiv.org/html/2401.12624v1) | 2024-01-24 | 把高在线费用的语言教师用于离线通信训练，比较训练步数与部署推断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-MULTI-AGENT` 的普通仿真分工，不作现实遥控流程 |
| [Visual Prompt Tuning or Full Finetuning? v1](https://arxiv.org/html/2401.12902v1) | 2024-01-24 | 把任务目标差和输入分布差分开，测试保留预训练特征何时值钱；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-LORA` 所属参数高效适配的视觉分支，不直接移植到语言 LoRA |
| [Fast INR Image Codec v1](https://arxiv.org/html/2401.12587v1) | 2024-01-24 | 按端设备调整并行上采样与顺序熵模型比例，分开耗时与码率失真；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的确版图像 codec 边界，不外推 VLM tokenizer |
| [S2-DMs v2](https://arxiv.org/html/2401.01520v2) | 2024-01-24 | 重要修订，不重复评分：新增图文并列呈现训练时间、显存与采样收益，给少步采样补训练侧代价对照 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的固定协议成本对照 |

## 4. 证据与知识整合

首批的准入回执、冻结正文与限定见[当日原件](../_sources/daily-20240125/DISCOVERY.md#首批准入回执与冻结缓存)。下述结论为作者证据与 Books 判断，不代替独立验收。

### [Large-scale RL for Diffusion Models v1](https://arxiv.org/html/2401.12244v1)

v1 §3–4/Fig. 2、Table 1/5、App. A/E/F。以最终图片的分数反馈给去噪轨迹，用旧策略样本做带裁剪的更新；旧轨迹、逐步概率、终态评分和重新采样均计费。作者同 SDv2、512×512、1.5M 提示，在 128 张 A100 80GB 上重跑基线；约 1,000 vs 4,000 是训练迭代，不当等费用或墙钟。400 条配对人评同提示与 seed，包含 300 条 DiffusionDB、100 条 PartiPrompts；较高 ImageReward 不必然人评更好，ReFL 过优化出现伪细节，联合模型也不保证每项压过专训。只保普通物体构图、质量和文字对齐，不采用身份生成应用。Ch24 已区分终态奖励、轨迹信用和全训练账，保留本作历史工作点即可。

### [BiTA v1](https://arxiv.org/html/2401.12522v1)

v1 §3/Figs. 4–6、§4/Tables 1–2。冻结原骨干，用软提示/占位嵌入产生并行提案；同一路径只有沿已接受前缀和相同目标 argmax 的结果能提交，第一处失配后整条后缀丢弃。草稿位并行不更改 verifier 的路径掩码和原 greedy 授权。70B MT-Bench 2.72× 的身份是 LLaMA-2-70B-Chat、8×A800 80GB、batch 1、greedy；7B/13B 用单卡，不能拼成同单卡规模曲线。7B 两项外置草稿无结果，Medusa 另有设置差异。软嵌入需合成训练样本并训练四个 epoch，候选树和验证仍计费；该结果不证明随机采样等价、浮点实现跨后端一致、高并发吞吐或服务 SLO。Ch48 已分草稿条件、验收及目标提交权。

### [Benchmarking LLMs via Uncertainty Quantification v1](https://arxiv.org/html/2401.12794v1)

v1 §§3/6、Eq. 6/Tables 1–2。LAC 和 APS 均用独立校准半集，另半集测试，名义覆盖 90%；Qwen-7B 的 DS 实测 89.56%，不将边际理论当逐人群保底。UAcc 用准确率除平均集合大小再乘类别数平方根，取值可大于 1；DS 上 Llama-2-13B 与 Mistral-7B 相对准确率和 UAcc 次序相反，且 LAC/APS 的集合尺度不同。额外真标签、模板与测试人口不可隐藏；只支持受测闭集评价，不作概率解释、通用模型选型或开放文本放行。

### [Lumiere v1](https://arxiv.org/html/2401.12945v1)

v1 §3/Fig. 3、§5.2/Table 1 与 Limitations。旧法稀疏关键帧后插帧；其 base 用时空降/升采样，让每次 128² backbone 前向处理 80 帧/16 fps 的整段低分辨率状态，迭代去噪仍多步。1024² SSR 受内存限制，按重叠时间窗口处理并融合，不等于全分辨率整段无切片。UCF101 协议只用 16 帧，SVD 的 FVD 242.02 小于本作 332.49；另一对人评按视觉/运动和文本匹配问答，部分基线需裁齐时长，不是同训练量或同计算量的架构隔离消融。作者明确不处理多镜头转场。Ch24 已分帧推进与内部去噪时间，历史短片基线的具体结构取舍留日报，不推任意时长、低成本或世界状态一致性。

### [Structural Recursion v1](https://arxiv.org/html/2401.12947v1)

v1 §7.3、Fig. 10 和 Appendix B。按长度分层，靠近该长度的最大可达递归深度时，受测自然顺序模型在作者构造的特定家族上全错；误差是边界位置的捷径，不代表所有测试。补足受控训练支撑、自然/倒序对照与 padding 对外推存在影响；Fig. 10 的误差条是三 seed 的标准差，不是生产置信区间。仅固定记号语法、受测小模型与数据分布，不推出 Transformer 一般不能学递归，不搬后发表版证据。

### [Chatterbox v1](https://arxiv.org/html/2401.12961v1)

v1 §§2.3/3.3/4.1–4.3，Python 仿真固定输入 token 的生成时间戳，改变传输路径；gap 超 200 ms 的渲染等待占比不是引擎 TPOT。400 ms RTT 的默认模拟中，相较 TCP/包重复分别减 71.0%/31.6%，轨迹驱动模拟变为 27.4%/18.0%。RTT 变长会累积冗余字节；损失窗口长时装不下全部等待项。实测网络轨迹只提供仿真输入，未部署替换生产 TCP；不推并发、生产拥塞或 SLO。Ch42 已明确分离引擎/网络/渲染观测点，保留本作仅传输侧的局部反侧。

### [Calibrating Transformers via Sparse Gaussian Processes v2](https://arxiv.org/html/2303.02444v2)

[v1](https://arxiv.org/html/2303.02444v1)对照 v2 实验段：新增一句明确将 ECE/MCE 的预测概率和标签差计算在全部类别上，而不是只用最高概率类别。所核 16 张表和题注数值文本不变；因此是分母口径澄清，不是新实测，也不把后续 abs 的 ECE 更新说明倒填本窗。

### [SpecInfer v3](https://arxiv.org/html/2305.09781v3)

[v2](https://arxiv.org/html/2305.09781v2)已给多步随机验证的分布保持和拒绝概率定理，不重报。v3 §6.4–6.6/App. A.1 给更细的树构造和 token/step 对照；Table 3 的 LLaMA-7B/68M、宽 5 深 8，Alpaca 是 1.87→2.38 tokens/step，非墙钟。Fig. 11 的共享前缀/融合内核对比在小 batch 近似打平，主要出现在较大 batch；分布式基准与单 A10 offload 是不同试验，不能把文中倍速套给该采样表。训练 68M 草稿和构造树仍付费，随机定理也不移作 BiTA 证明。

### [OWQ v3](https://arxiv.org/html/2306.02272v3)

[v2](https://arxiv.org/html/2306.02272v2)已经提出选敏感高精度列；v3 的 WCT 让这些列可训练、冻结其余低位列。作者 Fig. 4 以 LLaMA-7B 和 QLoRA 官方 checkpoint、同 OpenAssistant 子集作 GPT-4 评委比较，64 列一项为偏好 81 对 54；8 列计算量级说的是可训练参数数目相对值，不是显存或推理延迟。另 §5 的 A100 实测表仅针对量化 kernel 额外成本，和微调对比不是同精度与同预算协议。v4 明见下一榜，只用 v3。

### [SpeechTokenizer v2](https://arxiv.org/html/2308.16692v2)

[v1](https://arxiv.org/html/2308.16692v1)已有 BiLSTM 和 RVQ。v2 附录 B/C 明列消融，例如首码本的文本对齐 WER 在 CNN+LSTM/BiLSTM 对照为 20.71/15.58，另一 WER 为 9.06/9.57，方向不同。v2 新表也比较语义蒸馏的两个轴，训练改变的监督与消费端读取几个码本不为同一变量。全量码本付码率、重建及模型读出成本；双向编码不直接等流式首包推进。不采说话者匹配或迁移结论。

### [Retrieval meets Long Context LLMs v2](https://arxiv.org/html/2310.03025v2)

[v1](https://arxiv.org/html/2310.03025v1)已有零样本 QA/摘要和检索量对照。v2 §4.5/T6 新增 Llama2-70B-32k 的例子检索，Trec 73→76、SAMSum 46.5→47.3；对象是给定的 few-shot 示例匹配，不是开放外部知识。它不是 QA 检索表，也不能折算到不同窗口或 GPT 基线的等预算比较。索引、召回、提示占用和性能要独立计；该表没给示例工作点的单独延迟。

### [EMO v5](https://arxiv.org/html/2310.04691v5)

[v4](https://arxiv.org/html/2310.04691v4)将由词表输出头计算的余弦运输代价在学习中固定；v5 对应段说初始化后输出头嵌入与其余参数联合更新。即时距离的公式形式、已提取的 12 个表和 17 个题注不变；训练说明的轻量微调数据和原损失比较不能代替固定/更新矩阵的受控消融。即便目标空间随头参数变动也未说明所有近似路径如何反传；此处只采确版文字更正，实际训练、是否重跑与性能归因不得由文本补齐。以可追溯确版代码/运行记录重开这些未采用主张。

### [llama.cpp #5100](https://github.com/ggml-org/llama.cpp/commit/1387ea21178f9f154944013d4dd9764b54c69deb)

[最终补丁](https://github.com/ggml-org/llama.cpp/commit/1387ea21178f9f154944013d4dd9764b54c69deb.patch)把 token、embedding、位置、mask 和 K-shift 输入预分配到 context 持有的专用 buffer，图对本次 batch 建视图，调度器仍另有 compute buffer。独立分配不是 CUDA Graph 重放保证，也不说明设备拷贝或长期驻留变小。未编译、运行或复现性能。

### [GRATH v1](https://arxiv.org/html/2401.12292v1)

§3/T1–2：同 Llama2-Chat-7B 上 TruthfulQA MC1/MC2 从 30.23/45.32 到 54.71/69.10。正例随轮次更新，负例固定；人工演示与问题语料仍是前提，每轮重采和 DPO 有成本。多选指标不代表开放回答的事实或一致收益。

### [QA-BWNAS v1](https://arxiv.org/html/2401.12350v1)

§§4–5/Figs. 2–3/T2：Cityscapes/512×1024，17.6% 是 INT8 选出的模型与 INT8 teacher 在 i.MX8M Plus 的延迟差；约 33% 是另一混合位宽点的模型大小差，且混合位宽搜索约 48.66 GPU·h。查表构建、候选重训和实际端设备延迟不能合成一条免费加速结论。

### [ACS v1](https://arxiv.org/html/2401.12377v1)

§§III–V/T2/真实卡和模拟对照：有限 launch 窗口查读写区域依赖后才并行；窗口 32 时 6/10 段检查示例为 510/1640 ns，依赖密或 kernel 大时收益须抵这份成本。ACS-SW 用 RTX3060+i7，ACS-HW 用 RTX3070 参数的 Accel-Sim，摘要 2.19× 上限不能当真实卡成果。受测物理模拟及动态小网络不含真实 LLM serving SLO。

### [LinC v1](https://arxiv.org/html/2401.12406v1)

§4/T1：GPT-2-XL 上 4-shot 条件的 10 个额外验证样本作为 probe 拟合，基线实际为 14-shot，TREC LinC 45.9 对 ConC* 43.5。限定模板、提示顺序和标签；两种用法 token 支出不同，额外十例不是无监督。

### [The Neglected Tails of VLMs v1](https://arxiv.org/html/2401.12425v1)

§§2–4/T1/T3：频率由语料 caption 的词义消歧估计，不是视觉出现真值；REAL-Prompt 与平衡检索后训的 REAL-Linear 是两条成本链。500 vs 10k 是每类检索配额，训练存储/时间还随主干和方案改变；不外推一般因果、净节省或每类公平。

### [CIM-MLC v1](https://arxiv.org/html/2401.12428v1)

§§3–4/Figs. 21–22：不同层级的 pipeline 与复制不共用同资源预算。ResNet 深度改变同向的局部流水效益，复制同时抬升归一化峰值功耗；ViT 改核心数/阵列大小会翻转映射约束。是所建专用架构的建模结果，不是物理芯片服务压测或跨设备常数。

### [Vary-toy v1](https://arxiv.org/html/2401.12503v1)

§§3–4/T1–4：1.8B 同时换底座并改 PDF/普通图片数据配比。DocVQA val 65.6 接近列出的 7B Qwen-VL-chat 65.1，ChartQA average 则 59.1 对 65.7；不能拆出对象监督净因果，也未以同硬件、精度、batch 证明部署速度。

### [Convolutional Initialization v1](https://arxiv.org/html/2401.12511v1)

§4/T1–2：CIFAR-10 无增强，同作者 200 epoch 配置；可训练 Q/K 且有 V 时 impulse 74.95、随机 73.04；冻结比较是 77.81 vs 61.76，不能将两个差值合成一条效应。模型变体是否保位置编码与 value 路径要分别比较；无证据外推规模。

### [DDMI v1](https://arxiv.org/html/2401.12517v1)

§3 与 App. A2/A4/T11：D2C-VAE 把离散采样送入连续潜空间，再由解码器生成位置表示，交给已训练的固定坐标读出器；扩散作用在共享潜空间，不使用 VQ 离散潜码。普通 CIFAR10/LSUN 对应不同训练与分辨率。较部分 INR 方法改善，不等于超过高性能离散数据生成模型；反向去噪、VAE 和坐标读出都计费，不保留身份相关案例。

### [DREditor v1](https://arxiv.org/html/2401.12540v1)

§§3–4/T1：SBERT/SciFact，GPU 适配 7.09s vs 全微调 2m58s，检索指标 70.18 vs 68.05；FiQA 26.18 vs 29.45 反向。最小二乘制备、语料编码、库存向量重算及发布回滚不等模型适配时间，不从表中的单机计时推生产延迟。

### [Can Large Language Models Write Parallel Code? v1](https://arxiv.org/html/2401.12554v1)

§§3–5 与测试说明：420 个普通任务按编程模型与题型分层。成功提交不等达到串行参考速度，作者对受测程序和手写参考重复 10 次测时；候选数量的 pass@k、最大速度代理和并行扩展是不同分母。不取任何漏洞样例、沙箱执行流程或服务结论。

### [LLMCheckup v1](https://arxiv.org/html/2401.12576v1)

§4/T5：同 MP parser 10→20 个新 token，Llama2 74.79→82.35，而 Mistral 84.87→71.43；Falcon 固定 64.15。预算和模型变动要分开。解析到操作名不是解释因果或工具权限；真实工具错误和多轮用户效用不由此决定。

### [ChatDOC PDF Structure v1](https://arxiv.org/html/2401.12599v1)

§3/T3 在 302 道人工评分题上 143 胜、115 平、44 负，分别报告提取与综合。举证位置可能同时变动表标题、段界、排名和 token 窗，不能做等变量解析器消融；负例包括不相关大表占满窗口。只保原件能支撑的失败类型。

### [Energy-based Automated Model Evaluation v1](https://arxiv.org/html/2401.12689v1)

§§3–4/T1–2：在受测人工 shift 下，CIFAR-10 三模型平均 MDE R² .973 高于 NuclearNorm .935，Spearman .989 低于 .994。自然变化和合成 shift 指标分开，元分布制备与真值评估仍需要独立数据；目标集免标签不是全流程免标签。

### [Non-autoregressive ASR Fusion v1](https://arxiv.org/html/2401.12789v1)

§4/T1–3：无 LM 14.48 WER，128M 13.98、340B 13.76；1B 的词表 256k→32k 是 13.88→13.89，和缩模型不是同实验。更长历史可能反退；固定段落、VAD 与模型解码条件有交互。只普通转写，规模和 WER 不证明线上更快。

### [Quality Estimation as a Reward v1](https://arxiv.org/html/2401.12873v1)

§2/Fig. 1、§3/T2–3：同开发集不同 checkpoint 可出现 reward 上升而 BLEURT 下降；WMT22 的对照中同 Llama2-7B/COMET-qe-da，RAFT→RAFT+ 平均 BLEURT 69.7→70.3，但个别方向回落。启发式扣分、候选择优与后训均付费，不能把代理均值当作人类真值或安全阈。

### [RTVLM v1](https://arxiv.org/html/2401.12915v1)

§3–4/T5 的二箱一致率不是逐题真值：基座 LLaVA-v1.5-7B 人评 7.35/GPT-4V 评 6.27，受测 SFT 7B 为 6.97/6.14，不能和另一个评委所得 SFT 增益并作同口径。只保防御评价、普通忠实度和干净能力对照，不纳攻击、隐私样例、触发或复现，不把离线分数当安全承诺。

### [Meta-Prompting v1](https://arxiv.org/html/2401.12954v1)

§§2–3/T1：macro 标准 54.8、无外部解释器编排 61.4；Geometric Shapes 的纯编排 58.4 低于零样本 CoT 69.2。额外调用和外部执行条件必须分开；只取良性离线比较，不保工作流复现或真实工具授权。

### [Raidar v1](https://arxiv.org/html/2401.12970v1)

§4/T1–2/App. A.5：域内同域拟合与异域固定 LR 的实验不同；表 1 的 News 与其他评估域 F1 变化幅度大，分类器选取也非全域相同。没有目标域固定误报率、长期分布漂移或来源真值证据。不纳任何规避方法或人员归责。

### [In-Context Language Learning v1](https://arxiv.org/html/2401.12973v1)

§§3–6/T1：小模型中仅一阶与加二阶层在有限状态语言 TVD 上不同，三阶不一律提升；自然文本是约 340M 的 SlimPajama 困惑度，对 Transformer 的 1.14 点变化不等一般语言能力因果。额外层、不同架构参数化与训练预算不能忽略。

### [Visual Chain-of-Thought v3](https://arxiv.org/html/2305.02317v3)

父版 v2 T1 的中间材料读数与 v3 相同；v3 §5/T2 分下游新颖性、一致性和描述/连贯。对无补全 Vist 的优势不全面，按平均是 34.21% 胜、30.79% 平、35.00% 负；人评不是生成真值。只采用普通任务聚合，不从新表推出新架构或部署能力。

### [PASS v2](https://arxiv.org/html/2310.08535v2)

父版 v1 没有相同的无总结器行；v2 §5/T2 的同表消融，HotpotQA 25.7→34.7、GSM8K 53.8→53.2。字段可校验不保证任务答案正确，也不授实际工具动作；不扩展执行案例、权限或生产 SLO。v3 另在次日。

### [MARVEL v2](https://arxiv.org/html/2310.14037v2)

v1 已有替换对照。v2 §5.4/T5 中 MARVEL-ANCE 的原视觉/随机代理 MRR@10 为 65.15/44.22（v1 64.66/51.49）；两版均见替代受损，但变动不能反推同配置重跑、某模块唯一因果或新端到端结果。只保受测 WebQA 普通聚合，不把单项 MRR 当生成正确。

### [AgentCoder v2](https://arxiv.org/html/2312.13010v2)

父版已有正确测试率与 pass@1 对照；[v2 §4/T8](https://arxiv.org/html/2312.13010v2#S4.T8)补前五/全部测试的行覆盖。HumanEval 单 agent 为 68.5%/72.5%，多 agent 为 84.7%/87.5%；MBPP 的 75.9% 是单 agent 全量值，不与 HumanEval 组对。覆盖不等于测试预言正确，更多候选调用也不是固定时间预算。只保当前证据增量，不纳执行流程或漏洞。

### [Federated Privacy-Preserving Data Management v1](https://arxiv.org/html/2401.12393v1)

§2–3/Fig. 2：作者 demo 在私有数据上搜结构，重置权重再运行 DP-SGD，并以超网权重未发布为由不计搜索预算。有限复核只支持“重新初始化权重不证明选出的结构与私有数据无关”：最终模型或可见选择仍可能携带数据依赖。发布保证需要覆盖选型全链或独立于私有数据的已定结构；未核代码、未证明具体泄露，产品演示不当合规或生产证明。

### [Tiny Multi-Parallel Data v1](https://arxiv.org/html/2401.12413v1)

§§3–4/T1/T6：EC30 two-tag 下 100 个多平行样本平均 +21.7 ChrF，英语中心 -0.1；全 NTREX +22.7 是同实验旁证，不是同训练花费。100 指每个样本包含多语对应，不是 100 个独立单语文本；报告覆盖 870 个方向的平均和逐向差，不能推任意语种或原 LLM 能力保持。

### [Wasserstein Differential Privacy v1](https://arxiv.org/html/2401.12436v1)

定义 2、命题 9–12 与附录：从 WDP 向通常 DP/RDP 的转换另要求输出 log-density 的 Lipschitz 条件，不能把小运输距离当事件概率比小。作者关于任意后处理的叙述不能直接沿用：固定输出距离下，对点质量输出做大于 1 的线性缩放会放大运输距离，需额外限制变换或输出度量。数值较小不证明同一隐私语义，也不采用组合/会计作为生产证明。

### [Knowledge Distillation to Emergent Communication v1](https://arxiv.org/html/2401.12624v1)

§§III–IV：61.8% 是作者仿真中相对 EC 到收敛的平均训练步数下降，不是包含语言教师轨迹生成的端到端墙钟或真实控制时延。已有奖励与通信假设固定，比较训练/推理花费和成功条件；不以有限导航仿真证明现实部署或闭环安全。

### [Visual Prompt Tuning or Full Finetuning? v1](https://arxiv.org/html/2401.12902v1)

§§4–5/T1–2：单 ViT-B/16、监督 ImageNet-21k 起点、19 个 VTAB-1k 任务、五次运行均值，VPT 16 胜；自然 6/7、专域 2/4、结构 8/8。后续混合与先全调后 prompt 在改变训练/参数路径，不能简化为单一过拟合因果，也不从该数据即选通用预训练或适配策略。

### [Fast INR Image Codec v1](https://arxiv.org/html/2401.12587v1)

§4/T1–2：M 改变慢路径占比；Kodak 的 M=0 与 M=7 相对 BPG 的 BD rate 由 +3.08% 到 -2.95%，但 edge 的解码时间综合指标明显变差。CLIC 上 Hyperprior 的 edge 缺值是未能解码，不比作零延迟。不同平台、码率与解码工作点不可直接换算为通用 FPS。

### [S2-DMs v2](https://arxiv.org/html/2401.01520v2)

[父版 App. A.1/T3](https://arxiv.org/html/2401.01520v1#A1.T3)已经列训练数字；[v2 §4/Fig. 5](https://arxiv.org/html/2401.01520v2#S4.F5)新并列训练时间、显存与采样时间、质量，正文明确少步收益不能不计训练费用。仅看作者 CIFAR-10 固定协议：DDIM 基线相对加入跳步损失，单次迭代从 0.0025 s 到 0.0031 s，表列每卡训练显存同为 4.83 G。这个显存结果只约束受测训练点；不推出其他任务、分辨率、训练总墙钟或生产推理时延。只收新增审计证据，不重报训练机制，不写 Books。

## 5. 缺口与下一步

- **本窗终态保留项。** [来源记录](../_sources/daily-20240125/DISCOVERY.md#首公开与排除的定点处置)列 N5、N18、AutoRT 的旧件差分；N242/N303 早公开，只在取到本窗前精确附件且能定位重要变更时重开。N16 只在取得旧版精确防御结果及可归窗的重要差额时重开。C315 时间界跨日，只以同期 eess.AS 原榜或等价公告证据重开。机构缺档及 Seed 未返对象需对应同期原件；混元等明确恢复授权。保留项不用于正面证据、Books 或无遗漏断言。
- **窗外。** OpenAI 产品公告为 01-25；DeepSeek-Coder v1 和 v1.5 可见权重提交按北京日期在 01-26，均不提前归入 01-24。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

独立核 44 项的确版机制、受测人口和 Books 理由，原榜 43 项与工程事件 1 项。实际对读包括 BiTA 的 greedy 前提、Lumiere 整段低分辨率遍历与 SSR 切窗、Chatterbox 模拟的 token 渲染指标、SpecInfer 随机验证定理未随本版新发、OWQ 的高精列更新及 EMO 的输出头更正。核 AgentCoder v2 表 8 后更正 HumanEval 单 agent 前五／全量的行覆盖到 68.5%／72.5%，不混 MBPP；S2-DMs v2 只收训练费用与采样端比较的新增图文。已有覆盖的实际论点分别查 Ch24、42、48、66，本日无写后项。

核 §2 的同期可见切片、562 条 CS 公告的三段和 C330 的日期上下界，不把截屏或 DOI 时点当单篇发布时刻。普通排除按主题抽核 N8/N99/N100/N143/N169/N260；具名纠错检查 R499 撤回、R513 介绍表与主结果差异，安全线索只核实际证据边界，不采实施路径。§5 保留项及窗外事件不转换为当窗成果，未逐篇审完 562 条。V3 结构与一致性校验、Git 空白检查通过，不代替语义复核。
