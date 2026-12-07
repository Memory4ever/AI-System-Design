# 2024-02-10 Daily：来源与筛选

来源窗：北京时间 2024-02-09（UTC 02-08 16:00 起至 02-09 16:00 前）。执行于 2026-12-03 +08:00；待非作者首批校准，未定整日候选或语义结论。

## 官榜发现

[当窗 CS 回放](https://web.archive.org/web/20240209050810id_/https://arxiv.org/list/cs/new)按共享 CDX 选取（`BR4WMAQJKUFIT5246ZNCIXGZZ4QG6AGD`）。HTTP 200、解压后 1,276,696 bytes，SHA-256 `c796f488015c0363724856bb361a0a9ad6124d519fb71bd1e513d6e53196954c`。H1 为 Computer Science，h3 如实标 Friday 9 Feb 24，页首和页尾均显示 1–642，h3/dl 逐段计 369 New（#1–369）、55 Cross（#370–424）、218 Replace（#425–642）。首轮以注册表 12 分类的主次分类交集及上下文、训练、结构压缩、世界模型、偏好、PEFT、推理、具身、Agent 和检索词群定位相关题摘。不是整榜逐条审计，不查暂停混元，不用 Catchup。

## 首批校准

本对话负责 02-10 作者文件，非作者校准另记。独立重读本日官榜保全副本 `/private/tmp/asd240102-boards/20240209-20240209020241.html`：SHA-256 与上文一致，H1 与三栏日期均核，642 个唯一 ID、实见末项 #642 `2402.05088`。下面的日期是**北京时间 2024-02-09 arXiv 公告**，来自当日原榜；版本以榜位完整题摘、官方确版和提交史相认，不把提交时钟或回放访问时间说成实际公布时刻。

| 确版／当窗事件（榜号） | 作者提议 | 可校准的增量与边界 |
| --- | --- | --- |
| [LV-Eval v1](https://arxiv.org/abs/2402.05136v1) New #20，02-09 | 拟入标准，`MODEL-LONG-CONTEXT` | 把能够接收的长度与可用信息区分；混淆证据、关键词替换及关键字召回分别测试虚假匹配、既记知识与评分偏差。是双语 QA 的有限对照，5 档以词记不当作所有模型的 token 窗；要核三种设计的消融，不借 2025 v3。 |
| [Do Transformer World Models Give Better Policy Gradients? v1](https://arxiv.org/abs/2402.05290v1) New #82，02-09 | 拟入深入，`MULTIMODAL-WORLD-MODELS` | 单步自注意力路径短不意味着递归 imagined rollout 的反传路径也短；动作历史直连的预测依赖改变策略梯度路径，得单独核抽象、simulator 对照和普通模拟控制，不外推到真实行动或声称梯度更接近真值。 |
| [Everybody Prune Now v1](https://arxiv.org/abs/2402.05406v1) New #142，02-09 | 拟入深入，`INFER-TENSORRT-LLM` 的离线权重产物备选 | 将结构重要性判断的反向传播内存换成多轮子网扰动前向及拟合，检验只能承载推理的设备是否仍能做剪枝。比较剪枝成本、事后微调、同稀疏率与实际硬件加速，不把 forward-only 签到整个生产流水。 |
| [Improving Token-Based World Models with Parallel Observation Prediction v1](https://arxiv.org/abs/2402.05643v1) New #248，02-09 | 补入拟深入，`MULTIMODAL-WORLD-MODELS` | 按观察 token 逐个 rollout 的计算瓶颈，拆成同一观察内的并行预测与跨环境步的递推，不等于未来步骤可并行执行。核 RetNet 执行、帧内条件与表示代价，限模拟环境及安全聚合结果，不采用伤害、武器或真实攻击场景。 |
| [Generalized Preference Optimization v1](https://arxiv.org/abs/2402.05749v1) New #289，02-09 | 拟入深入，`TRAIN-DPO` | 一族凸损失可用同一离线 pair 目标描述，但局部二阶的正则关系不是全域在线 KL 约束；比较损失尾部与 beta 对未覆盖区域的影响，核离线数据覆盖和实际在线评价。 |
| [Efficient Stagewise Pretraining via Progressive Subnetworks v1](https://arxiv.org/abs/2402.05913v1) New #355，02-09 | 拟入标准，`TRAIN-PRETRAINING` | 不改变 full model 部署形状，训练只路由采样子路径并逐期拉长，避免以阶段初期小模型替代完整评估。等训练量、FLOPs、非活动层更新和阶段边界分开，在 BERT/UL2 证据范围内判断是否替代逐层增长。 |
| [FaaSwap v2](https://arxiv.org/abs/2306.03622v2) Replace #485，02-09 | 拟入重要修订，深入且不重复评分，`INFER-SCHEDULING` | v2 新增空闲 GPU 内存回收与函数保活的对照，不回收 v1 已有 remoting、swapping 或 scheduling。以 [v1/v2 §7.2](#faaswap-v2新增对照的精确边界)核 160 函数上的支持数与 SLO 达标分母；INFless-KA 不是完整 INFless。 |
| [LLMs for Table Processing: A Survey v1](https://arxiv.org/abs/2402.05121v1) New #7，02-09 | 代表排除，完整题摘 | 已有表格任务与提示、微调、Agent 方法汇总，未提出决定通用系统机制或可靠性的新证据。 |
| [Textbook QA + RAG v1](https://arxiv.org/abs/2402.05128v1) New #13，02-09 | 代表排除，完整题摘 | 现有 SFT 与检索的领域适配，效果限定特定数据及非图表多选子集，未建立新检索失败边界、机制或服务决策。 |
| `2402.05723` New #277，02-09 | 安全范围排除 | 只保留有关安全评估范围的身份；不提取恢复被禁止能力的程序，也不将方法视作防御证据。 |

请非作者先校准此 7 家族、3 个表内排除及下方 Gemini/机构日期语义；重点防止把 FaaSwap 提交日当公开日、把 #248 观察内并行解释为跨步或真实执行。此交接不是锁定整日候选、不是正式证据审阅或 Books PRE；作者可独立继续主题和机构覆盖。

## 具名版本与机构线索

- [FaaSwap 精确 v2](https://arxiv.org/abs/2306.03622v2)为本窗 Replace #485，提交为 UTC 02-08 12:34:16。v1、v2 同名但摘要重写，[v2 正文 §4–5](https://arxiv.org/html/2306.03622v2#S4)可核异步 CUDA API 转发、模型页放置／交换和 SLO 排程的系统关系；当前 [v3](https://arxiv.org/abs/2306.03622v3)另改名 Torpor，不能拿来作为本次修订。下一步定位 v2 对照口径与实质改动，不因摘要换写就重新计首发。
- [Meta Audiobox grant](https://ai.meta.com/research/audiobox-responsible-generation-grant/)中的 02-09 是申请截止，不是论文、模型机制或代码发布；该项关闭为日期语义不符。
- OpenAI 官网 02-09 命中的一场神经科学论坛不是模型系统技术首发，范围排除，不延展生物内容；社区 API 帖为发现线索，不替代技术说明。
- **仅作跨日报去重和归属核对：** Gemini Advanced 产品公告为北京时间 02-08；[GCS 历史报告回放](https://web.archive.org/web/20240214232959id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf)的 PDF 内部创建戳 UTC 02-08 22:23:08 落入本窗，但只表示文件生成，不能把 02-15 北京影印的上界截进本窗。已核原件与版次见 [02-09 日报的具名档](../daily-20240209/DISCOVERY.md#google-当窗发布与技术版本)。如找到精确文件 generation 的当窗公开凭证，定点重开；不因 GCS 地址相同作两个候选，不改旧日期。

第一恢复点：非作者校准上表；作者继续机构切片、主线第二批及相关 Replace。#248 已按确版补入首批。任何 Books 共享写入须由主协调；本目录目前只记录作者发现证据。

### FaaSwap v2：新增对照的精确边界

比对 [v1 §7.2](https://arxiv.org/html/2306.03622v1#S7.SS2) 与 [v2 §7.2 / Fig. 8](https://arxiv.org/html/2306.03622v2#S7.SS2)，v2 新增单节点 Native、INFless-KA、FaaSwap 三方随函数规模的对照，不是仅重写摘要。两版均在节点实验用从生产 trace 抽样、每函数 5–30 次/分钟；v2 的 160 functions 切片显示 Native 最多运行 72、INFless-KA 可运行 112、仅 7/160 达 SLO，而作者报告 FaaSwap 160 个均达标。Native 和数值的分母不能混用，支持数不是达标数。GPU 细节按 v2 §7 原负载核；不迁移到 LLM streaming TTFT/TPOT 或跨节点。

INFless-KA 只是作者在 Native 上实现的 keep-alive 部件，未直接运行 INFless 的 early-binding 调度与动态资源分配；对照支持这一组节点、冷启动与负载条件下“释放空闲显存仍不等同消灭冷启动”的差异，不支持 FaaSwap 对完整 INFless 的全称优势。v1 已有请求队列排序、异步 API 转发与 model swapping，不作为 v2 新机制；拟作重要评价修订深入，不重复评分。未复现，不授性能保证。和 [Ch56 排程实文](../../../../../books/part-05-inference-system/56-inference-scheduling.md)区分本案例 model state 冷载与 LLM 活动态 KV/TP 切换，正式 Books 处置待非作者校准。

## 机构切片补核

- **OpenAI / Qwen。** [OpenAI 官方 RSS](https://openai.com/news/rss.xml) 1,441 条、[Qwen 官方 RSS](https://qwenlm.github.io/blog/index.xml) 44 条，全部 RSS 日期解析后转北京时间，02-09 各 0，仅约束当前所见订阅记录。Qwen 官方 [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2024-02-08&until=2024-02-10)和 [Qwen-VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2024-02-08&until=2024-02-10)日期包络均实见真实 branch、`commitGroups=[]`、`hasNextPage=false`，不给其它仓发版盖章。
- **Anthropic。** [02-09 05:27:41 UTC Research](https://web.archive.org/web/20240209052741id_/https://www.anthropic.com/research)及[末界后一档](https://web.archive.org/web/20240209161156id_/https://www.anthropic.com/research)均实见 32 个发布日期卡；[02-08 22:12:43 UTC News](https://web.archive.org/web/20240208221243id_/https://www.anthropic.com/news)及[末界后一档](https://web.archive.org/web/20240209161209id_/https://www.anthropic.com/news)均为 63 个带日期卡。两组前后首卡均 01-14、未见 02-09，页面未给下一页；只认所见官方公开目录，不外推未列项目。
- **Google / DeepMind。** [Research Blog 二月档](https://research.google/blog/2024/02/)日期线在 02-13 与 02-06 相邻；[Pubs 前页](https://web.archive.org/web/20240207043104id_/https://research.google/pubs/)与[后页](https://web.archive.org/web/20240210045957id_/https://research.google/pubs/)各实见 15 个详情链接，唯一新增链接为 [Learning from Label Proportions](https://research.google/pubs/learning-from-label-proportions-bootstrapping-supervised-learners-via-belief-propagation/)，首屏切换不能给日期、全分页或 Gemini 精确文件 generation 盖章；需带日期的同期目录或具名正文。Gemini 按上文和 §5 保留。
- **Meta。** [Engineering 二月档](https://engineering.fb.com/2024/02/)相关日期邻接 02-07/02-12；[02-05 FAIR 原页](https://web.archive.org/web/20240205082526id_/https://ai.meta.com/research/)是早窗策展页，精确 CDX 02-04–16 只返 02-05 的两条，不代同期完整研究清单。具名 SpiRit-LM [精确 v1](https://arxiv.org/abs/2402.05755v1)本窗 New #290；作者项目[模型卡](https://github.com/facebookresearch/spiritlm/blob/main/MODEL_CARD.md#release-date)仅给未标时区的论文 02-08、模型 10-18，不能拿 10 月交付证明 2 月权重公开。[论文所链示例站](https://speechbot.github.io/spiritlm/)的前缀 CDX 02-01–17 仅发现 02-13 的单个媒体件，不证早于原榜的论文可见性；此处只列可定位的 arXiv 公告，遇有可定日同正文时再比较。
- **DeepSeek / 智谱 / 百度。** GitHub REST 在本次返回 403 rate limit，回退官方 HTML 分支真实对象。日期包络 02-08–10 的 [DeepSeek-LLM main](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2024-02-08&until=2024-02-10)、[DeepSeek-MoE main](https://github.com/deepseek-ai/DeepSeek-MoE/commits/main/?since=2024-02-08&until=2024-02-10)、[ChatGLM3 main](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-02-08&until=2024-02-10)和 [ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2024-02-08&until=2024-02-10)均 `commitGroups=[]`、无续页，只约束对应分支。DeepSeek 首页及智谱 Research 精确 CDX 02-04–16 未返同期快照，[百度 02-08](https://web.archive.org/web/20240208125742id_/https://yiyan.baidu.com/)为旧产品壳（标题、脚本和无可用技术清单）；分别要同期研发清单、可重放接口或具名稿。
- **Seed。** [官方列表请求](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=false)配 `Accept: application/json`、`x-tt-locale: US` 或 `CN`，`article_type=1/2`，按 `next_page_token` 到 `has_more=false`。论文 US 18/17/12（声明 52），CN 0/0/0（声明 52）；博客 US 1/1（声明 31），CN 0/2/0（声明 43）。按 `ArticleMeta.PublishDate` 转北京，实返无 02-09，数量不符禁止断为零发布；只在恢复当窗未返实体、日级官方清单或具名稿时定点重开。
- **Moonshot / MiniMax。** [Kimi 02-15 北京近档](https://web.archive.org/web/20240214200505id_/https://kimi.moonshot.cn/)仅前端产品页，无可用研发索引；旧域 `minimaxi.com/` 精确 CDX 02-04–16 无 HTTP 200 记录。需要本窗第一方索引或具名技术稿；不能从产品壳或 CDX 空响应推断机构零发布。混元继续暂停。

## 第二批主题补核

按原榜注册分类游标和标题分主题补检：低比特/PEFT、评估与数据选择、音频和视觉表示、模拟控制与 Agent、硬件和执行。以下 New 榜位完整题摘已读并核 arXiv v1 身份，公告日期均为北京时间 02-09；是作者补充准入建议，不影响首批签收，不将动植物、医学或其它 AI for Science 应用拉入候选。

| 确版（New 榜号） | 作者建议与采用边界 |
| --- | --- |
| [ApiQ v1](https://arxiv.org/abs/2402.05147v1) #27 | 量化前同步初始化低秩支路，用对照激活而非孤立权重拟合减少误差传播；需要检查校准与后训成本、2-bit and 4-bit 的边界，不把激活动态范围保持称为信息无损。 |
| [InCoRo v1](https://arxiv.org/abs/2402.05188v1) #42 | 比较一次性计划和带状态反馈的受控工业任务成功，限普通工件操作的聚合对照；复核动态扰动、观测延迟和执行器边界，不输出伤害能力或开放场景控制配置。 |
| [Sampling Temperature v1](https://arxiv.org/abs/2402.05201v1) #45 | 多温度与多提示的具名负面结果值得核：未显著不等效果等价，限定多选任务与接口采样行为，不外推开放生成或算法全域。 |
| [Learning Complexity Data Pruning v1](https://arxiv.org/abs/2402.05356v1) #118 | 把需要更新参数的样本评分替换为同已训练模型的多容量子网置信度；核 LLM 指令切片、构造成本与是否配平训练 token。 |
| [Divide-and-Conquer Program Guidance v1](https://arxiv.org/abs/2402.05359v1) #120 | 拆开分解、子问题求解与合并，显式增加模型外的递归编排。[§4](https://arxiv.org/html/2402.05359v1#S4)是固定深度、对数精度及复杂性分离假设下的表示能力差额；[§5.1](https://arxiv.org/html/2402.05359v1#S5.SS1)的算术对照有消融，不代表等调用/总 token 的部署收益。 |
| [Noise Contrastive Alignment v1](https://arxiv.org/abs/2402.05369v1) #122 | 带标量 reward 与只有 pair 次序的目标分开；核 NCA 的绝对概率与 InfoNCA/DPO 的相对比较，以及归一化、评分误差与训练稳定性。 |
| [LEAP v1](https://arxiv.org/abs/2402.05403v1) #141 | 从同批示例的错误再提炼原则，独立于是否添加人类示例；核原则能否跨样本或验证切片复用、额外生成调用和无法复用时的回退，不采自动攻击循环。 |
| [IR-QLoRA v1](https://arxiv.org/abs/2402.05445v1) #159 | 分开低比特权重校准与训练时弹性表示接入，对照联合收益；与 #27 的同步初始化不是同家族，不把额外耗时宣传外推到部署。 |
| [UADF v1](https://arxiv.org/abs/2402.05457v1) #164 | 把语音信号保留到解码前，在语言输出不确定时进行晚融合；区别于只消费 N-best 文本，对照词错率、融合费用与校准反侧。 |
| [QA-ViT v1](https://arxiv.org/abs/2402.05472v1) #169 | 把问题条件前移进视觉 encoder，对照固定图像特征；需核模型复用、逐问题视觉重算与能力变化，不把它当通用视觉微调。 |
| [NoisyICL v1](https://arxiv.org/abs/2402.05515v1) #184 | 参数噪声与 ICL 置信/准确对照分验；核种子、噪声选择与置信指标，不宣称真实域通用校准或公平性。 |
| [RLNet v1](https://arxiv.org/abs/2402.05521v1) #186 | 只拟核私有图像推理中非线性代价与鲁棒性相抵的聚合防御证据、小图像人口；不采攻击配置、重现路径或大模型外推。 |
| [RepQuant v1](https://arxiv.org/abs/2402.05628v1) #241 | 校准用更细量化器、执行用硬件友好尺度；核 LayerNorm 与 Softmax 的变换假设、舍入与实际内核对照，不把代数变换叫作任意设备净加速。 |
| [MATRIX v1](https://arxiv.org/abs/2402.05699v1) #268 | 拟仅核离线多角色数据制备与运行时不加生成流程的分工、聚合安全与多方人评分证据；不得把代理评审、角色模拟或行为分数当真实安全保证，不读出对抗或伤害操作。 |
| [SpiRit-LM v1](https://arxiv.org/abs/2402.05755v1) #290 | 文本与语音单元交替的共同序列训练，语义和表现力走不同码，核交织量、码流与训练对照。仅论文机制，不计 10 月模型释放。 |
| [Algorithmic Learning Limits v1](https://arxiv.org/abs/2402.05785v1) #301 | 重组合成子程序与直接重学的样本对照提供组合泛化反例；理论证明针对指定记忆型前馈模型，不写为 Transformer 的普适下界。 |
| [Reverse Curriculum RL v1](https://arxiv.org/abs/2402.05808v1) #312 | 从正确演示末端向前移动 rollout 起点，仍用结果监督但改变探索分布；需核演示质量及费用，不把局部反馈等同逐步真值。 |
| [Robust Model Editing v1](https://arxiv.org/abs/2402.05827v1) #319 | 区分固定模板成功与正常改写的维护风险；只采用聚合可靠性差额，不提供安全规避操作。 |
| [MC-ViT v1](https://arxiv.org/abs/2402.05861v1) #330 | 从既有视频特征形成可读历史，核淘冗规则、关键帧丢失和重训、比较视觉时序表示而非 LLM 文本 KV。 |
| [CREMA v1](https://arxiv.org/abs/2402.05889v1) #346 | 分模态的可训练查询与统一查询压缩，将新增派生感知成本和 LLM token 成本区分；对照消融，不把少训练参数写成总资源下降。 |
| [Mamba-ND v1](https://arxiv.org/abs/2402.05892v1) #348 | 同一个一维 selective SSM 如何读多维输入：单层展开次序与跨层方向交替分开，核同容量、方向数与并行成本；只取通用视觉/视频表示，不采专域科学预测。 |
| [Interactive Agent Foundation Model v1](https://arxiv.org/abs/2402.05929v1) #363 | 共享视觉、文字和普通操作预训练作一个接口，非敏感采用范围只取普通模拟操作的[表 1](https://arxiv.org/html/2402.05929v1#S6.T1)中有/无预训练对照；不隔离源人口，不描述医疗、伤害或攻击任务及操作配置。 |
| [SPHINX-X v1](https://arxiv.org/abs/2402.05935v1) #368 | **限论文。** 官方 [README 路径历史](https://github.com/Alpha-VLLM/LLaMA2-Accessory/commits/main/SPHINX/README.md?since=2024-01-01&until=2024-02-11)取到末页；[Tiny 固定合入](https://github.com/Alpha-VLLM/LLaMA2-Accessory/commit/3349f96cfb6b7b6a8ad50740ea50753564bd4fae)为北京时间 01-12，[MoE 固定更新](https://github.com/Alpha-VLLM/LLaMA2-Accessory/commit/66f3a9c4c03ecd53fc2450e4f2e45ac15a3812ec)为 01-05，旧制品不重报。只核新增正文对删编码器、全 padding 跳过和一阶段训练的证据，不能拿整个模型族成绩证明单一归因。 |

定点排除：#9 `2402.05123` 为指令数据筛选的 taxonomy/评估综述，不新增受控机制；#14 `2402.05129` 是标注规范性建议，不当新对照；#101 `2402.05318` 是搜索到生成答案的演进综述，无新检索系统边界；#156 `2402.05440` 为既有 grounding/对话方法用于 Minecraft 搭建任务，题摘未隔离新的协作或状态机制；#286 `2402.05741` 为现有机器人组件应用综述；#336 `2402.05868` 的任务指标不能证明服务端不可读或密码学保密。#127 [EoT v1](https://arxiv.org/html/2402.05376v1#S5)虽消融重写与候选生成，未见把候选筛选额外调用配平到强搜索基线，拟不提升为稳定设计差额，不判实验错误。#39 [安全对齐稳健性 v1](https://arxiv.org/abs/2402.05162v1)仅保留安全发布边界：改权重后应独立回归，非安全任务保真不代防御验证；作者选择的实质方法不采，待有可分离的无操作防御对照才重开。

**Cross 定点补入。** [#382 NFA/empirical NTK](https://arxiv.org/abs/2402.05271v1) 的中心化对齐隔离了权重与特征学习的早期机制，限定于推导与给定训练人口；[#414 In-Context Autoregressive Learning](https://arxiv.org/abs/2402.05787v1) 的合成 AR 序列把上下文识别动力学与下一步预测分开，保正交条件、增广与单层的假设，不扩为真实 Transformer 必然求梯度。两者主类为 stat.ML，不能把 Cross 榜位单独当作首公开；确版提交 UTC 02-07 21:31:53 与 02-08 16:24:44，均落在当周周三 14:00–周四 14:00（美东）的同一公告批次。按[历史官方时钟](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L20-L28)的最早界是北京 02-09 日内，兼有原榜同日可见，限定 arXiv 公开日，不把名义时刻改写为实发时钟。

### 同窗版次差分

- **可交补充准入：** #583 [RoSA v4](https://arxiv.org/html/2401.04679v4)→[v5 表 2](https://arxiv.org/html/2401.04679v5#S5.T2)（提交 UTC 02-08 15:43:44，Replace 公告北京 02-09）新增长训练、冻结 4-bit 底座与 QRoSA 比较、专用 kernel 及附录，不重报 v4 已有低秩＋稀疏主机制。[v4 表 2](https://arxiv.org/html/2401.04679v4#S5.T2)本为 mask 估计消融，不能把两表按号互验。#596 [UALA v1 表 2](https://arxiv.org/html/2401.14016v1#S4.T2)→[v2 表 2](https://arxiv.org/html/2401.14016v2#S4.T2)（提交 UTC 02-08 03:53:34，公告北京 02-09），受影响的 EM/调用数成对变动，另有校准表标题重标；只拟审普通 QA 的测量更正和资源取舍，不重报工具方法、不从修表倒推重跑。
- **新增补充准入：** #480 [NeuralMatrix v2 §§3.2/5](https://arxiv.org/html/2305.14405v2#S3.SS2)→[v3 §3.2、§5.3 图 7](https://arxiv.org/html/2305.14405v3#S3.SS2)（UTC 提交 02-08 10:11:27，北京公告 02-09）。v2 是全网络固定粒度，v3 加输出偏移修正与变粒度以把参数留给陡变区，另测精度和参数额外占用；两版均为同型 Xilinx Virtex-7 FPGA GEMM，不把改表、原分段/GEMM 或 GPU 通用优势当增量。
- **新增补充准入：** #539 [Lag-Llama v2](https://arxiv.org/html/2310.08278v2#S5.T1)→[v3 表 1–2](https://arxiv.org/html/2310.08278v3#S5.T1)（UTC 提交 02-08 05:49:04，北京公告 02-09）：v2 只给两个未见集的 zero-shot 基线，v3 增加未见集总体、单集微调和按历史量的少样本适配；只收通用时序基础模型的迁移/适配边界，不采具体行业预测。#570 [Headless-AD v1](https://arxiv.org/html/2312.13327v1)→[v2 图 6–9](https://arxiv.org/html/2312.13327v2#S4)（UTC 提交 02-08 12:30:09，北京公告 02-09）：旧两图聚焦 bandit 后悔值，v2 增加普通模拟导航、动作集合提示和训练目标消融，及附录的耗时口径；只核接口对新动作集合的有限泛化，不采真实或伤害操作。直接版本变化均待补充独审，不重复算家族分。
- **拟关闭具名差分：** #494 TinT 的 [v1 表 2/3](https://arxiv.org/html/2307.01189v1#S3.T2) 与 [v2 表 1/2](https://arxiv.org/html/2307.01189v2#S4.T1)已实际对齐：WikiText-103 的 2 模型×4 切分三路值相同，七分类的未校准 0/32-shot 表主体相同，只把动态评价参照改标 fine-tuning；v1 §§2.3–2.6 已有 stacking、梯度近似与参数复用。当前不重报上述重复机制和评价；非作者若找到不同比较或成立条件的新增证据，只重开对应差额。
- **具名代表排除（按采用范围）：** #546 [Attention or Convolution v1](https://arxiv.org/html/2311.02772v1)→[v2](https://arxiv.org/html/2311.02772v2)，两版所见性能表行相同，v2 表注补配置说明，不当新方法或新受控收益；#569 [MoCLE v2](https://arxiv.org/html/2312.12379v2)→[v3](https://arxiv.org/html/2312.12379v3)可见评测模板行补 MSRVTT，主实验不因标签变动成为新增，若具名评测或结论受其影响再重开；#632 [Faithfulness v1](https://arxiv.org/html/2402.04614v1)→[v2](https://arxiv.org/html/2402.04614v2)正文可抽取段未变；#638 [SALAD-Bench v1](https://arxiv.org/html/2402.05044v1)→[v2](https://arxiv.org/html/2402.05044v2)只核确版身份和正文、表文本一致，未见新增防御证据；不取操作方法，不从文本比较判不存在图像或代码变更。

补充校准停点：上列 **23 New＋2 Cross＋5 Replace** 是独立于首批的作者提议，不是全日已准入总数。非作者请优先核 #368 早制品、Cross 两项日期联合界、五组重要差分和安全范围排除；发现共因只定点扩范围。作者正式证据从首批获准家族开始，未反馈时不将题摘稽核、差分或本节提前计为正式审阅。

## 日级来源与排除停止

**作者终验交接，非 §6。** 只核北京时间 2024-02-09。复算本日保全原榜 SHA-256 与上文一致；H1 为 Computer Science，三栏内页日均为 02-09；逐段 369/55/218，首尾均标 1–642，642 个唯一 ID，最后一项 #642 是 `2402.05088`。以[注册表 12 分类](../../../../../docs/RESEARCH_SOURCES.md#arxiv-查哪些分类)和上文两轮主线主题为路由，执行跨类去重、完整题摘、具名差分及反证补读；未将 642 条变为 642 个待验对象。首批、New A、New B 独立证据合计 7＋12＋18；已将 N312 精确表锚、R480 的原表标注差异写回报告，不另记候选。

**机构补核及停止边界（以下不会增加候选）。**

- Google：Pubs 同期前后首屏各 15 条，唯一新增链接是 [Learning from Label Proportions](https://research.google/pubs/learning-from-label-proportions-bootstrapping-supervised-learners-via-belief-propagation/)。[同题同作者 2023 工作坊稿](https://openreview.net/pdf?id=yx26gFIzY7#page=1)已经包含“袋级比例约束生成伪标签＋交替更新表示”的主机制；不能按目录首屏新增或 2024 会务信息重计首发，也未恢复能证明本窗实质新版的日志。另查 [DeepMind 跨日选集](https://deepmind.google/research/publications/page/6/)，日期顺序跨过 02-11、02-08、02-06；[02-08 无时区的 MC-ViT 卡](https://deepmind.google/research/publications/79057/)只向相同 arXiv 家族转链（现转无版号 PDF），没有可证明早于原榜首公开的独立确版正文。v1 提交 UTC 02-08 17:50:22 不作公开时刻；仍按原榜 #330 记北京 02-09，不用转链最新 PDF。Pubs 缺本窗可定日覆盖或具名增量，Gemini 缺具体 PDF 当窗公开证据，分别重开，互不代替。
- Moonshot、智谱、百度、MiniMax：分别读了 [Kimi 平台回溯](https://platform.kimi.com/blog/posts/kimi-latest)与[日志末项](https://platform.kimi.com/blog/posts/changelog)（moonshot-v1 公测 01-31，日志最早 04-30）、[智谱发布说明](https://docs.z.ai/release-notes/new-released)（当前页最早 2025-09-30）、[百度技术博客入口](https://ernie.baidu.com/blog/zh/)与[当前研究列表](https://ernie.baidu.com/research)，和 MiniMax [中](https://www.minimax.cn/blog)/[英](https://www.minimax.io/blog)/[Agent](https://code.minimax.io/docs/techblog)入口及[具名活动](https://www.minimax.io/news/3-billion-interactions)（2024-08-31）。这些入口不覆盖本窗。以 `20240209` 取 Wayback Availability 近点：Kimi 平台 2024-02-15 09:53:08 UTC、智谱说明 2025-09-01、百度路径 2025-06-30、MiniMax 中文博客路径 2026-06-03；最近快照字段是索引线索，不是成功重放或无其它捕获的证明。新 CDX 定点请求及 Kimi 平台、MC-ViT 两个近点重放在本次返回 TLS/工具访问错误，沿用上文确实读到的早档与仓库；需本窗官方技术目录、历史接口、可定日公开合入或具名原件才重开。
- Meta 的 FAIR 主路径仍只见 02-05 同期早档，补查 publications 路径的最近索引晚至 2026-10-06，不作历史覆盖。SpiRit-LM 同一本窗论文不与后来制品并计。DeepSeek 的两条已核 main 与 Seed 的双 locale 末页维持原结论：前者不是历史技术全目录，后者实体数差不作零发布；只用官方同窗目录、具名原件或 Seed 缺失实体重开。OpenAI、Anthropic、Qwen、MiMo 均复用上文已记录的切片与边界；混元保持用户暂停。

**具名排除停止。** 复用[首批代表排除](INDEPENDENT_FIRST.md)的 N7/N13/N277、[补批准入](INDEPENDENT_SUPPLEMENT.md)的安全范围 N39/N277/R638 与 SPHINX-X 早制品日期；不追加敏感正文。对独立终验仍应看上文其他主题／重要修订的实际抽样边界，不把作者排除自签为通过。重点复核 N127 [EoT v1 表 5](https://arxiv.org/html/2402.05376v1#S5.T5)和[表 6](https://arxiv.org/html/2402.05376v1#S5.T6)：主方法在有限算术中确有比较优势，表 6 有多种搜索基线配 self-consistency；表 5 SVAMP 在去 crossover 时 81.2→82.5，且表 6 没配平总模型调用或 token 来隔离额外候选工作。按当前证据保留有限结果，不采用为新的稳定推理取舍；若找到可归因于该机制而非搜索预算的对照，只重开 N127。R494 只去重可见同表及已有机制，R546/R569/R632/R638 只关闭上文列出的实际差分，不宣称未核附图和制品全同。其他主题代表排除见上节，不以未收录代替审阅结论。

终验停点：[报告 §5](../../10/README.md#5-缺口与下一步)。独立者复核来源、范围抽样、排除与整日报告后签 §6。上述外部保留项不入候选或 Books、不支撑零发布或完备性；不为封闭档案重复扩大检索。
