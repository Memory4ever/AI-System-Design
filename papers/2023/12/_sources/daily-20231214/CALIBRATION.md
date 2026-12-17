# 2023-12-14 Daily：独立首批校准

非本日作者：12-06～12-10 日期隔离作者。2026-12-09（北京时间）。核 [首批发现](DISCOVERY.md) 的拟入选、代表排除、边界和后补千帆条目，不是 §6 或 Books 写前/写后验收。

来源窗为 BJT 12-13（UTC `[12-12 16:00Z, 12-13 16:00Z)`）。独立重放 [05:02:44Z](https://web.archive.org/web/20231213050244id_/https://arxiv.org/list/cs/new)与 [15:55:56Z](https://web.archive.org/web/20231213155556id_/https://arxiv.org/list/cs/new)，均 HTTP 200；三栏实际日期均 Wed, 13 Dec 23。逐条保留栏目、顺序、ID、题名、题摘、分类和备注后，两份解析的 SHA-256 相同：`036fdeda75bbb6abc11022c3ebe2761987e3ca2afc8ee6354566fb7c93703410`。384/31/229 是栏位数，不是独立评审数。N198 原榜、[SGLang v1](https://arxiv.org/abs/2312.07104v1)及同 [arXiv DOI](https://api.datacite.org/dois/10.48550/arxiv.2312.07104)相合，登记机构 `arxiv.content`、状态 `findable`、registered `02:32:39Z`；登记上界不冒充发布秒，DOI 当前题名不覆盖原榜题名。

| 归档样本 | 独立准入判断与证据要求 |
| --- | --- |
| N34 Counterfactual World Modeling | 留，深入。时序遮罩约束表示，再以局部 patch 改动读出预测结构；干预的是表示，不是物理对象或真实环境。核分解、零样本结构读出和 Physion 各自任务。 |
| N35 EgoPlan-Bench | 留。把任务进度和视角输入纳入离线规划评估；离线选动作和模拟器执行须分列，失败不外推所有具身策略。 |
| N51 Honeybee | 留。视觉 token 预算与空间信息是明确取舍；需用固定 encoder、预算和训练配方下的 projector 证据，不以端到端组间分数作单组件归因。 |
| N132 Hallucination Augmented Contrastive Learning | 留。生成臆造的难负例用于表征约束，不能以空间分离直接推导真实使用的错误率；分别核负例来源、baseline 和评委。 |
| N161 HyperRouter | 窄留。冻结生成路由参数的 hypernetwork，学习条件 embedding；“少训练参数”不是“少路由总成本”。先核实际路由分工及分解成本，不能拿作者摘要的宽泛效率断言进书。 |
| N198 SGLang | 留，深入，Ch51。独立核 [v1 §4–6](https://arxiv.org/html/2312.07104v1)：异步 prompt stream 和可 trace 编译路径与 radix-tree 缓存分开；同 prefix KV 命中并非跳过新 token 解码。v1 有缓存调度、复用条件和自身对照；[v2](https://arxiv.org/html/2312.07104v2)才有作为独立贡献的压缩 FSM、JSON 解码对照与 6.4× headline，不能倒灌。v1 的最高 5× 也必须回到实际 workload、backend/baseline 和指标，不得用作通用吞吐。 |
| N327 On Diverse Preferences | 留。五份偏好数据和 Pythia-1.4B 下证明简单混合可能损害奖励建模，不能把跨源目标权重方法推成价值共识；分开 reward accuracy、校准和最终 policy。 |
| N353 MP5 | 留。目标条件主动感知与步骤执行构成反馈；Minecraft 的 contextual 与 process-dependent 成功率分母和难度不同，不能合并或声称真实世界控制证据。 |
| N377 VILA | 留，深入。三种对照分别涉及冻结、数据交错和 SFT 纯文本回混。跨模态结果不证明视觉 encoder、预训练文本和指令数据均可互换；核逐步控制及实际 ICL 评法。 |
| N380 FreeInit | 留，深入。推理的时空频谱初始化与训练不同，低频重整换取时序连贯；不仅核质量变化，也核迭代/额外去噪成本与起点条件。 |
| Gemini Pro API | 窄留，唯一 owner 优先 Ch62：读取的对象是对外模型和 API 能力边界，不是 Ch78 的工具执行机制。[Google 原页](https://blog.google/innovation-and-ai/products/gemini-api-developers-cloud/)原字段 `2023-12-13T15:00:00+00:00` 属本窗。[开发者同文](https://developers.googleblog.com/its-time-for-developers-and-enterprises-to-build-with-gemini-pro/)正文明确区分当时文本 Gemini Pro 与图文输入/文本输出 Gemini Pro Vision，区分 AI Studio/Vertex 上的发布形态；不可用 Gemini 12-06 基座宣传、未来 Ultra 或当前 API 能力填补历史文档。 |
| 千帆 ERNIE 3.5/4.0 `flag` | 只准入为窄的接口可观测性候选，优先 Ch62。[官方 changelog](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)的 2023-12-13 项确有新增响应字段；“安全相关”不是可执行安全契约。若不能恢复同期 schema/样例，只能报告这项披露；字段类型、取值、是否拒绝/截断、默认或保障不采、不写书。 |

- **排除/去重：** N5 LLMPA 有 Alipay 场景及组成模块，但题摘无可跨系统采用的独特机制或可比错误处理证据，代表排除合理；C3 遗传关联属于暂停领域。N4 Llama Guard 只复核防护分类与评估边界；[当前 Meta 首发页](https://ai.meta.com/blog/purple-llama-open-trust-safety-generative-ai/)和 [v1](https://arxiv.org/abs/2312.06674v1)不能直接证明同日/不同日技术增量。须对照 12-07 可确认的内容与 v1 首次披露的体系迁移或对照，才判断实质新增，不重计权重事件。
- **时区排除：** [Google Cloud Imagen 2](https://cloud.google.com/blog/products/ai-machine-learning/imagen-2-on-vertex-ai-is-now-generally-available?hl=en)原 HTML 的 `published_time=2023-12-13T15:00:02-0800` 折为 BJT 12-14 07:00:02；不属于 BJT 12-13，即使页面只显示 December 13。
- **查漏抽样：** N55 [Model Breadcrumbs](https://arxiv.org/abs/2312.06795v1)用同底座训练差分同时去小量和异常量再组合，不是仅“模型融合”；N168 [Rethinking Compression](https://arxiv.org/abs/2312.07046v1)将 feature-space 低秩与 weight-space 重参数化区分，明确涉及构建资源；两项都有清楚系统/训练增量，应进本日剩余筛选并核精确稿。N176 [MaxQ](https://arxiv.org/abs/2312.07061v1)有多轴权重与渐进 N:M 分块，至少核掩码是否折入原权重、适用硬件和是否实测延迟，不因实证为 CNN 直接排除基础方法，也不用精度/理论静态模式冒充 LLM 加速。Replacement R626 FP8-BERT 是值得定点比对的修订，不按当日新文；未闭合实质增量和版本归属。无需扩大为重审全部栏位。
- Seed 记录明示 US 结果少一项、CN 无实体、博客端点空；校准不把这些变成全网零。以上抽样、机构、重要修订和候选证据仍须后续完成才可签 §6。
