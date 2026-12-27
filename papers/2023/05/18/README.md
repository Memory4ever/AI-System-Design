# Daily Research — 2023-05-18

**规范：** V3
**窗口：** 2023-05-17 ～ 2023-05-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:55:00+08:00

## 1. 结论

扩散训练终点、推理起点与预测目标需要成套核对。同设置的 v1 对照支持成组修复，而非某一修改独立成立。结构化问答也有两种不同的分工：StructGPT 从只读工具逐轮取证，SatLM 让现成求解器处理模型提出的约束；接口成功、约束满足与答案真实须分别验收。VisualGLM-6B 以现有视觉桥接方案发布了新的双语模型工件，但未证实同协议收益或运行兼容。

本窗 13 个家族均经独立验收，5 项深入（含 VisualGLM 工件发布和 CREPE 重要修订）、8 项标准。CREPE 新增的解析器抽样核验表明，组合是否“未见”需要验划分工具的召回；Ch66 单段已写入并通过独立 POST。剩余机构日档按限域保留，不据此宣称无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,492 条按原始带时区 `pubDate` 核 05-17 BJT，无条。 | 已检查 | 仅当前可读官方 News RSS 的保存范围。 |
| SRC-ANTHROPIC | [官方 Research](https://www.anthropic.com/research)；已知 05-12 BJT 具名发布早于本窗，不以现目录证明其后无更新。 | 受阻 | 本窗同期 News/Research 索引、或可裁日期的具名技术材料。 |
| SRC-GOOGLE-AI | [Research Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-16T16:00:00Z&published-max=2023-05-17T16:00:00Z&max-results=50) 一条、无续页；对话规划文章指向 2022 旧稿。 | 受阻 | 博客已核，未恢复同期 Pubs / DeepMind 主题目录。 |
| SRC-META-AI | [官方 Research](https://ai.meta.com/research/) 现入口不能裁本窗同期模型、架构、训练。 | 受阻 | 需本窗同期索引或具名作者正文。 |
| SRC-QWEN | [04-11 作者发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 证明来源本窗已存在，但不证明 05-17 的变更。 | 受阻 | 同期论文、技术博客或可裁历史发布。 |
| SRC-DEEPSEEK | [官方 GitHub 组织](https://api.github.com/orgs/deepseek-ai) 的创建字段只界定该托管入口，不能裁组织、研究或模型在 05-17 BJT 的存在与否。 | 受阻 | 本窗同期官方模型、训练或推理技术目录未恢复；可用带日期的具名原件定点重开。 |
| SRC-MOONSHOT | [官方 Kimi Blog](https://platform.kimi.com/blog) 不能裁本窗的长上下文或 Agent 公开事实。 | 受阻 | 当窗日期索引或可裁发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未走备选。 | 受阻 | 仅用户重新授权恢复。 |
| SRC-ZAI | [作者 UPDATE](https://github.com/zai-org/ChatGLM-6B/blob/main/UPDATE.md) 给 VisualGLM 05-17；比对官方 HF 确卡与分片树，原字段及链接见[记录](../_sources/daily-20230518/AUTHOR.md#作者证据与补充判断)。 | 受阻 | 该具名机制已查；不能替代当时机构 Research 目录。 |
| SRC-BYTEDANCE-SEED | [2023 官方年度 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 论文/博客 × US/CN 11/0/0/0，均无续页，按 PublishDate 无当窗条目。 | 已检查 | 可见年档不是同期全量。 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/) 现入口不能恢复本窗；开源 repo 历史不可代替整套作者公示。 | 受阻 | 当窗技术博客或可裁原始历史。 |
| SRC-XIAOMI-MIMO | [小米 2025Q1 原披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)及其[港交所披露同稿](https://www.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记载，2025-04 推出首个开源推理模型 Xiaomi MiMo，晚于本窗。 | 不适用 | 仅限 MiMo 产品线，不裁小米全部研究。 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog) 现入口未恢复同期相关目录。 | 受阻 | 需要本窗具名模型/效率正文或同期发布目录。 |
| SRC-ARXIV | [合并原榜](https://web.archive.org/web/20230517010033id_/https://arxiv.org/list/cs/new) New/Cross/Replace 331/45/219 到 #595，三栏为 `Wed, 17 May 23`。聚焦模型、训练、局部推理效率、扩散、多模态、Agent/检索，重点 Replace 确版对比见[修订记录](../_sources/daily-20230518/AUTHOR.md#相关修订)。[DataCite 三页 812 登记](../_sources/daily-20230518/AUTHOR.md#日期证据)仅日期身份补查。 | 已检查 | 榜单不是 595 个主题命中，不覆盖全学科或各论文全球首发。 |

## 3. 候选与判断

[Google 动态对话规划博文](https://research.google/blog/using-reinforcement-learning-for-dynamic-planning-in-open-ended-conversations/) 的 Atom 原字段 `2023-05-16T12:22:00.001-07:00` 落在 05-17 BJT，原文链接 [2208.02294](https://arxiv.org/abs/2208.02294)，未见新发布或新评价协议。代表性范围排除及其题摘依据见[首批记录](../_sources/daily-20230518/AUTHOR.md#首批准入提案)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Common Diffusion Noise Schedules and Sample Steps are Flawed](https://arxiv.org/abs/2305.08891v1) | 2023-05-17 | 纠正训练末端与推理起点不匹配；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的 DDPM 终点](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标)。 |
| [AR-Diffusion: Auto-Regressive Diffusion Model for Text Generation](https://arxiv.org/abs/2305.09515v1) | 2023-05-17 | 用位置相关噪声时钟将先确定左侧上下文引入扩散；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限摘要评价，不改变线上延迟的验收标准。 |
| [StructGPT: A General Framework for Large Language Model to Reason over Structured Data](https://arxiv.org/abs/2305.09645v1) | 2023-05-17 | 把结构化读取、当前观测表示和下一步推理解耦；2 + 3 + 2 = 7 | 深入完成 | 仅报告：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#只读数据接口也有语义布局)已有可见接口与事实含义分别验收；本证据不单独识别迭代取证策略的收益，不能增加采用规则。 |
| [Satisfiability-Aided Language Models Using Declarative Prompting](https://arxiv.org/abs/2305.09656v1) | 2023-05-17 | 将模型提出约束和可信求解器检查拆开；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 的模型与求解器分工](../../../../books/part-07-agent/79-planning.md#把可行性检查交给明确的模型与求解器)。 |
| [Pre-Training to Learn in Context](https://arxiv.org/abs/2305.09137v1) | 2023-05-17 | 用相近内在任务的原始片段构造预训练示例条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未隔离上游语料及所有预算差。 |
| [Retentive or Forgetful? Diving into the Knowledge Memorizing Mechanism of Language Models](https://arxiv.org/abs/2305.09144v1) | 2023-05-17 | 将即时事实学习、相邻任务干扰与后续留存分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部事实关系探针，不是普遍记忆或隐私量尺。 |
| [Soft Prompt Decoding for Multilingual Dense Retrieval](https://arxiv.org/abs/2305.09025v1) | 2023-05-17 | 用平行文本从英文检索教师迁移多语表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语言与语料覆盖成本未消失。 |
| [Is a Video worth n×n Images? A Highly Efficient Approach to Transformer-based Video Question Answering](https://arxiv.org/abs/2305.09107v1) | 2023-05-17 | 将多帧打包至单画布改变编码成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测视频问答和计时不授等视觉保真。 |
| [Large Language Models are Built-in Autoregressive Search Engines](https://arxiv.org/abs/2305.09612v1) | 2023-05-17 | 检验生成 URL 何时能作为待验证的检索线索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：URL 生成、证据取回与索引时效不可等同。 |
| [SGP-TOD: Building Task Bots Effortlessly via Schema-Guided LLM Prompting](https://arxiv.org/abs/2305.09067v1) | 2023-05-17 | 以 schema 分离槽位、策略提示与话术生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：多指标反侧和领域外限制。 |
| [Prompt-Tuning Decision Transformer with Preference Ranking](https://arxiv.org/abs/2305.09648v1) | 2023-05-17 | 用偏好选择条件轨迹而不改底座权重；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟器人口和反馈预算，不迁移到实际安全。 |
| [VisualGLM-6B](https://github.com/zai-org/VisualGLM-6B) | 2023-05-17 | 发布已桥接的中英图文模型及相关工件；2 + 1 + 2 = 5，按发布深审 | 深入完成 | 仅报告：模型工件版本事实，不改变现有跨模态融合机制。 |
| [CREPE: Can Vision-Language Foundation Models Reason Compositionally?](https://arxiv.org/abs/2212.07796v3) | 2023-05-17 | 重要修订：新增划分解析器人工验证并按负样本族重读组合差，一家族不重复评分。 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 模板族划分后、MMStar 前](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据)，[独立 POST](../_sources/daily-20230518/CREPE_POST_INDEPENDENT.md)通过。 |

## 4. 证据与知识整合

### [Common Diffusion Noise Schedules and Sample Steps are Flawed](https://arxiv.org/abs/2305.08891v1)

v1 §2–3 表 1–3：常见调度在训练末端仍有信号，部分离散采样还不从末端起步。作者成组验证末端 SNR 重调、v-prediction、从末端起步及 CFG 重标定；同数据、DDIM 50 步、guidance 7.5 下，FID 22.96→21.66，IS 34.11→36.16。另列原版 SD v2.1 的训练数据不同，组结果也不分离四个改动的因果贡献。Ch24 已讲零末端 SNR 时从噪声预测换到可用的信号重建参数化；不把 Ch24 引用的 v2 推导倒填入 v1。

### [AR-Diffusion: Auto-Regressive Diffusion Model for Text Generation](https://arxiv.org/abs/2305.09515v1)

v1 §3、表 2–3及图 2：让靠左位置更早进入低噪声，给后续位置提供已经成形的条件。同迭代数比较可见 XSum / CNN-DailyMail 的局部质量取舍，GENIE 有作者重跑口径；MBR 需搜索额外候选，步数–ROUGE 曲线不证明同等端到端墙钟或任意生成任务成立。

### [StructGPT: A General Framework for Large Language Model to Reason over Structured Data](https://arxiv.org/abs/2305.09645v1)

v1 §3 图 1、表 1–2：只读 KB、表与数据库接口取回模型下一轮需要的原始观察，再以字符串形式交给模型作选择与推理。表 1 四个 KBQA 口径相对 ChatGPT-only 改善，但结构数据访问与提示都变了，未配平查询次数、上下文或 token；表 2 有专用基线仍较强。不能认定取证策略是唯一因子，更不涉及新增权限或数据真实性保证。

### [Satisfiability-Aided Language Models Using Declarative Prompting](https://arxiv.org/abs/2305.09656v1)

v1 §3–4 表 1–2：普通算术和逻辑题上，既有求解器处理模型提出的声明式规范，模型不自行执行所有推理步骤。贪心与多样本 self-consistency 分列；表 2 显示只换声明式表示后配不同求解路径也可能改善，不能把全部增量归给外部求解器。Ch79 已把建模、可满足性与现实执行拆开；输入约束漏项时，答案最多相对于表达出来的规范有效。

### [Pre-Training to Learn in Context](https://arxiv.org/abs/2305.09137v1)

v1 §2–4 表 1：从原始片段检索任务相似的上下文，预训练就见到可类比示例。七个数据集、8-shot、五个示例种子下，PICL 770M 平均 63.9±1.3，MetaICL 770M 60.0±2.2。后者的监督与预训练来源不同，语料匹配检索也有成本；局部低样本成绩不保证泛任务预算收益。

### [Retentive or Forgetful? Diving into the Knowledge Memorizing Mechanism of Language Models](https://arxiv.org/abs/2305.09144v1)

v1 §2、图 2–3：在受控关系事实的插入实验中分别观察重新学习和之后的遗忘；改变重复间隔和夹入的关系，使同一次测得的记忆率可由不同训练历史产生。只判受测关系与阶段，不推长期开放域知识，不据此推测个人信息留存。

### [Soft Prompt Decoding for Multilingual Dense Retrieval](https://arxiv.org/abs/2305.09025v1)

v1 §3、表 2：用英文教师与平行段落为多语学生对齐表示，CLEF、mTREC 和 LAReQA 的查询及语料不同，须各自看效果。部署可只用学生并不抹去平行文本和教师成本，不能外推到未评价语言。

### [Is a Video worth n×n Images? A Highly Efficient Approach to Transformer-based Video Question Answering](https://arxiv.org/abs/2305.09107v1)

v1 §2–3 表 1：把按序采样帧拼成固定画布，视觉编码器少做多次前向；MSRVTT-MC 的作者多帧与拼接行准确率为 92.1/92.2。§3.3 和表 1 图注注明 NVIDIA 3090（作者写作 Nvidia GTX 3090）；3.9× 是相对多帧行 1.0× 的单设置训练及推理速度平均，不是单独推理时延或跨硬件复验。帧顺序、空间分辨率和完整服务延迟未共同验收，不推线上视频吞吐或无损理解。

### [Large Language Models are Built-in Autoregressive Search Engines](https://arxiv.org/abs/2305.09612v1)

v1 §3–4、表 1：候选链接仍要实际取文并经 BM25 等处理；两个 LLM-URL 设置的该表首个数据集文档 Recall@1 为 76.8/79.7，Google API 61.1，高位比较有缺项。链接生成可提出候选，却不证训练人口外或新发布文档能被找到；文档命中也不等于支持最终答案。

### [SGP-TOD: Building Task Bots Effortlessly via Schema-Guided LLM Prompting](https://arxiv.org/abs/2305.09067v1)

v1 §3、表 2：schema 负责槽与输出格式，planner 提供状态条件、需要时读取数据库，generator 写话术。MultiWOZ 作者运行有任务侧改善，也有 BLEU 反侧；复制的其他系统结果不能视为同等输入协议。换领域仍要重审 schema、数据源语义与状态，不由该结果保证生产工作流。

### [Prompt-Tuning Decision Transformer with Preference Ranking](https://arxiv.org/abs/2305.09648v1)

v1 §3、表 1–3、图 2：冻结策略底座，比较以带反馈的轨迹提示选择作部署时条件，与未作相同排序及重新训练的路线。仅对受测仿真任务可见替代方案；偏好与上下文轨迹均是额外输入，基线不都等预算，不能推现实接地、权限或安全。

### [VisualGLM-6B](https://github.com/zai-org/VisualGLM-6B)

作者日志 05-17 的发布条目，加上[确权重树](https://huggingface.co/api/models/zai-org/visualglm-6b/tree/c132406ae6779c6a6befb37fb65ebf61f869e8a6)和[早期确版卡](https://huggingface.co/zai-org/visualglm-6b/raw/983f3fee6ba38c3f8948aa7e113c21f096e2872a/README.md)，均支持本窗工件。BLIP2 Q-Former 连接视觉编码与 ChatGLM；作者所述 30M 中文与 300M 英文配对采用等权，不是两份原始语料大小相同。没有同口径模型对照、推理运行配置或实际加载结果；不因代码与权重可见授予兼容性，Ch23 的跨模态读出不因该发布另立机制。

### [CREPE: Can Vision-Language Foundation Models Reason Compositionally?](https://arxiv.org/abs/2212.07796v3)

原榜 Replace #463；[v2](https://arxiv.org/pdf/2212.07796v2) 已按训练图注中的解析结果划分已见和未见组合，但没有 v3 附录 A.2/表 3 的解析器验证。v3 在三份语料各抽 20 条人工标注，LAION-400M 关系三元组精确率 87.00%、召回 39.55%，说明即使抓到的描写较可靠，也可能漏掉真实出现组合。§4/图 4 的差距随硬负例族变化，HN-COMP 有时仅 1–3% 或无明显差。小样本召回不是全语料错误率，不可反推完整曝光史，也不能把作者关于错分方向的解释当成无偏估计。Ch66 实际仅纳入「派生划分工具本身也要验收」，不替代训练血缘。

## 5. 缺口与下一步

- 本窗终态保留：同期 Anthropic/Google Pubs/DeepMind/Meta/Qwen/DeepSeek/Moonshot/Z.ai/ERNIE/MiniMax 的 §2 精确入口不能据现证裁清。DeepSeek 的托管组织字段不是当日供给或不存在的证明；只在可读同期定窗目录或具名日期/版本原件到达时定点重开相关项。不用于正面证据、Books 或无遗漏判断。Hunyuan 保持暂停，只在用户重新授权时恢复。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日报独立回执](../_sources/daily-20230518/FINAL_INDEPENDENT.md)复算当窗原榜三栏，核对全部 13 项确版及 VisualGLM 工件、版本差异、代表性排除和实际 Books 处置。DeepSeek 与 MiMo 的来源判断已限域，VideoQA 的 3090 单设置及计时口径已补全。[CREPE 写前](../_sources/daily-20230518/CREPE_PRE_INDEPENDENT.md)与[实际写后](../_sources/daily-20230518/CREPE_POST_INDEPENDENT.md)均通过。V3 格式与一致性校验通过，不代语义验收。
