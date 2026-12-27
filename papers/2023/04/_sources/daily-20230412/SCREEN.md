# 2023-04-12 Daily：2023-04-11 北京时间首批筛选

当前阶段：首批准入交给非作者校准，未签验收。AGENTS、Research/Report 合同、Daily 来源与 ROADMAP 已独立重载。04-11 来源窗只处理此日；此前事件只定点核首发/修订差值。

## 日期与入口

- [arXiv 同期 CS new 历史快照](https://web.archive.org/web/20230411010618id_/https://arxiv.org/list/cs/new) 实读三段头均 `Tue, 11 Apr 23`，442 New / 56 Cross / 249 Replace，页首尾 1–747，无下一页；按 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230411000000&to=20230411110000&output=json&filter=statuscode:200)快照选择，不把捕获时间当首公开。同期 2023 日程的纽约周一晚公告对应北京周二。[官方日历和发号规则](https://github.com/arXiv/arxiv-docs/blob/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)。
- 主题限 CL/LG/DC/AI + CV/RO、AR/PL、OS/PF、IR/MA；按模型机制、训练/并行、精度与运行时、多模态生成与表征、闭环动作、推理与检索评价检索并对相关标题补查。这不是逐份读取 747 篇。New 与 Cross 内的首批准入均读完同期榜全文摘要；后续再核精确 v1 和早版。
- [Google Research 日期窗 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-10T16:00:00Z&published-max=2023-04-11T16:00:00Z&max-results=50)返回 `totalResults=0`，博客官网标 04-11 的医疗应用页不可据日期标签向北京时间窗挪；不当作 Google Publications / DeepMind 目录。OpenAI News RSS 1492 项，04-11 BJT 一条 [Bug Bounty Program](https://openai.com/index/bug-bounty-program)（`Tue, 11 Apr 2023 07:00:00 GMT`）；只读 RSS 防御性治理说明，非模型机制、训练或系统报告，不查询利用细节。RSS 不覆盖所有 Research。
- [阿里北京 2023-04-11 具名公告](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)读了正文。通义千问对企业进入 beta、开放 API beta 申请，钉钉和天猫精灵是部署规划，多模态新增是将来时；未提供模型架构、训练、可比推理或后训练机制。排除作为研究贡献，不用 2023-08 Qwen-7B 开放权重反推 4 月不存在产品线，也不把 8 月技术报告回填到 4 月。

## 拟准入

| arXiv | 必须核实的边界 | 唯一 Books 候选 owner |
| --- | --- | --- |
| [2304.03946](https://arxiv.org/abs/2304.03946v1) FlexMoE | 固定专家映射与数据热点失配时，以运行时观察改变专家放置；核训练同步、迁移/复制和组织流量是否收益抵成本，不把作者 headline 速度泛化。 | `TRAIN-DISTRIBUTED-TRAINING` Ch36 的同步训练执行；Ch21 只保模型路由，不复制 runtime。 |
| [2304.03843](https://arxiv.org/abs/2304.03843v1) Why think step-by-step? | 从训练样本观察局部变量组的架构，控制局部依赖与中间变量相关性；改变「多步骤天然有效」的判断，但 Bayesian network 分布不是开放世界 CoT。 | `WORLDVIEW-LLM-INTELLIGENCE` Ch8 |
| [2304.04052](https://arxiv.org/abs/2304.04052v1) Decoder-Only or Encoder-Decoder? | 用共享结构重表述，检查因果生成步数和源注意力竞争、局部 mask 方案是否真正改变下游选择。 | `MODEL-DECODER-ONLY` Ch18 |
| [2304.04171](https://arxiv.org/abs/2304.04171v1) GenRet | 固定标题/聚类 ID 换成训练得到的短离散 ID，重构文档与输出 ID 的联合目标；核未见文档的落点、ID 词表与增量更新条件。 | `AGENT-RAG` Ch76 |
| [2304.04321](https://arxiv.org/abs/2304.04321v1) ARNOLD | 离散开关目标掩盖连续目标容差；控制目标状态、对象和场景不同切分，检验语言条件策略失效。 | `MULTIMODAL-EMBODIED-VLA` Ch26 |
| [2304.03869](https://arxiv.org/abs/2304.03869v1) Spatial-Temporal Attention | 区域混合及其随去噪步变化，不微调原生成模型；需读布局预测、步级优化与等条件对照。 | `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 |
| [2304.04746](https://arxiv.org/abs/2304.04746v1) Masked-Diffuse LM | soft-mask 连续污染改写离散语料扰动分配，每步词表 CE 连接训练；核是否控制长度、条件模板和实际步数。 | `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 的生成范式，非 serving 框架 |
| [2304.04740](https://arxiv.org/abs/2304.04740v1) Reflected Diffusion Models | 样本投影与无约束正向扩散的错配改由带边界的反射过程解释；核反射概率空间、阈值等价假设和高 guidance 的质量/成本。 | `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 |

已读同期全摘要代表性排除：[2304.04262](https://arxiv.org/abs/2304.04262)扩散蒸馏综述没有可保留的新受控实证；[2304.04276](https://arxiv.org/abs/2304.04276)对照 OpenMP、科学 mini-app，不能当训练/推理执行路径的选型证据；[2304.04576](https://arxiv.org/abs/2304.04576)是数据集成给增强 LLM 的研究类比，摘要未给改变系统实现的证据；[2304.04339](https://arxiv.org/abs/2304.04339)只见既有情感任务上 API 结果的评估，没有描述可辨识的机制或新通用盲点；[2304.03879](https://arxiv.org/abs/2304.03879)以语言查询做推荐的场景结果和多查询解释不等于 RAG 证据正确性或检索格式通用结论。保留上面阿里官方排除供跨源抽检。

续点：初筛后仍须核其他明确机制的题摘，包括 SwiftTron、WebBrain 和可解释注意力近似；CAPOT v2、训练语言反馈、G-Eval 等不能误作本窗新论文，当前 04-11 榜具名 Replace 按版本处理（G-Eval 若未列此榜不得作为本窗事件）。未处理的第三方机构目录与按需触发，不能写成零命中。

## 确版补读

- SwiftTron 和 WebBrain 已核确版放入 [报告 §4](../../12/README.md#4-证据与知识整合)，分别保留综合估算与事实支持代理的边界。InCoder v3 的 ordinary infill 新 baseline 和 SVDiff v3 Appendix D.1 的单主体注意力正则为榜内新差额，各只记家族一次。
- [CAPOT v1→v2](https://arxiv.org/html/2304.03401v2)的 57 个正文段落/图表说明与 30 表的文字和值成对相同，不重复采用，Ch76 仍绑定原首版。训练语言反馈 [v1→v2](https://arxiv.org/html/2303.16755v2)169 个段落/图表标题及 11 表文字对照未见新结果。G-Eval 不列此实际榜，不挪到本窗。
- Seed 年档按 `x-tt-locale` US/CN × 两 article types 实读 11/0/0/0，`PublishDate` 换北京后本窗零，不是同期全档。FlexMoE 和反射扩散经相邻实际书稿按已有覆盖；唯一写入 [GenRet](BOOKS_SAVE.md) 的[独立 POST](BOOKS_POST_INDEPENDENT.md)通过，未替代本日其余证据与来源复核。

## 第二批作者交接

- 同窗北京 UTC 窗 `[2023-04-10T16:00:00Z,2023-04-11T16:00:00Z)`，精确 CDX 11 键复查为 OpenAI 两捕获、其余固定入口 200 空（MiniMax 英文由超时恢复）。OpenAI [晚 15:17:08Z](https://web.archive.org/web/20230411151708id_/https://openai.com/research)解压 [实际原件](OPENAI_RESEARCH_20230411151708.html.gz)和早版同为 Research index，Research Papers 最新可见为 03-17；不推同期绝对完整。[现行 Kimi 公司主页](https://www.moonshot.cn/)仅能看到后续产品，无本窗正文；不能推早期不存在。ERNIE `develop` 同窗 200 空。
- [ChatGLM](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-10T16%3A00%3A00Z&until=2023-04-11T15%3A59%3A59Z&per_page=100)四补丁复看：[166a6e7](https://github.com/zai-org/ChatGLM-6B/commit/166a6e70f13d462305fcae91beee8998b2c49028.patch)在原评测表补 LoRA 文本分数，[75aa887](https://github.com/zai-org/ChatGLM-6B/commit/75aa887c2044e2ca4e8313076db8d011d870b29d.patch)处理表精度，[0c2806f](https://github.com/zai-org/ChatGLM-6B/commit/0c2806fea82683349194e21996dd6b3acc3c265b.patch)文档把 1×16 记成 16×1 并在脚本删除固定端口覆盖，[1d87dac](https://github.com/zai-org/ChatGLM-6B/commit/1d87dac585c8fafd708db16860b628928ec5a821.patch)更新项目列表。没有受控新增机制或独立评测协议；排除项目，不把 Git 时间当公开日。
- 已读完整同期题摘和确版文本补三项：#5 [AutoQNN v1](https://arxiv.org/html/2304.03782v1) Tables 4/6 保混合精度非匹配与 PPL 反侧，[同名期刊 DOI](https://api.crossref.org/works/10.1007/s11390-022-1632-9)刊载字段在 2024；#85 [EMP-SSL v1](https://arxiv.org/html/2304.03977v1) Table 3 的目标分数相同而 epoch 与分钟方向不同；#431 [RESPECT v1](https://arxiv.org/html/2304.04716v1)主图按设备流水级、实测推理、求解时间、参数缓存差距分列，[DAC 作者场排期](https://60dac.conference-program.com/presentation/?id=RESEARCH1000&sess=sess122)为当年 7 月。#633 [On the Interpretability of Attention Networks v1](https://arxiv.org/html/2212.14776v1)与[v2](https://arxiv.org/html/2212.14776v2)正文段落、标题、表与图表说明成对一致；不重计，不说附件字节相同。
