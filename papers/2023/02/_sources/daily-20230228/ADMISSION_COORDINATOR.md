# 2023-02-28 Daily：独立首批与重要排除

复核者：主线程，非本报告作者。实际回读[公告原件](https://web.archive.org/web/20230227231226/https://arxiv.org/list/cs/new) Mon 27 Feb 及 [有界发现](DISCOVERY.md)，按 422 条原榜分段、完整题摘、同 ID、具体版本核验。抓取发生在北京时间次日，不改变实际公告日。

| 原件 | 独立准入及证据边界 |
| --- | --- |
| [#1 Cross-modal retrieval](https://arxiv.org/abs/2302.12258v1) | 准入为纠错：组内近重复与类似采集来源可污染随机拆分；核新旧拆分、模型与指标、是否可外推不同数据集，不获取音频。 |
| [#6 Temporal MLM](https://arxiv.org/abs/2302.12297v1) | 准入把变化、原事实、新事实和读出方法拆开；核 corpus 时间与 Wikidata 版本，不能凭一个均值写长期知识衰退。 |
| [#64 MUX-PLM](https://arxiv.org/abs/2302.12441v1) | 准入：联合前向与普通 batch 不同；核码、预训练和消费端拆分，须同时报告受测模型、质量反侧和吞吐，非 LLM Decode 证据。 |
| [#81 Latent Directions](https://arxiv.org/abs/2302.12469v1) | 窄准入：普通图像 latent 与中间输出几何的局部方向干预，核时步和局部/样本迁移，不能宣布全局真解耦，不取样例素材。 |
| [#137 Joint VLA](https://arxiv.org/abs/2302.12610v1) | 仅报普通台架视觉/语言与候选共享表示及对照，不读实体实施，不能从减少错误传递推出环境许可或安全。 |
| [#182 Modulating Diffusion](https://arxiv.org/abs/2302.12764v1) | 准入小模块改变先前去噪预测，保持基座参数不意味输出无偏；分别验条件与开放基座、额外采样工作量。 |
| [#199 LLM-Augmenter](https://arxiv.org/abs/2302.12813v1) | 准入事实读取和评价反馈分工，限原 v1 普通 QA/对话，跟踪返回重试和错误源，不搬后版新增模板、工具或社会影响。 |
| [#201 Automate-CoT](https://arxiv.org/abs/2302.12822v1) | 准入标签过滤候选链与自动选例分开，普通 QA 上计额外采样、外部已有标签及非忠实解释的反侧。 |
| [#328 F-VLM](https://arxiv.org/abs/2209.15639v2) | 准入实际 Replace：v2 新 Table 10 五次平均短日程、小批和增强联动对照；新 Table 11 给名称/近重复标准下词表覆盖，不能称跨数据集已经全新类。v1 Table 10 是超参，不混淆。 |
| [#336 Knowledge-in-Context](https://arxiv.org/abs/2210.16433v2) | 准入实际 Replace：v2 Table 12 新的 w/o knowledge / plain text / selector 等拆项（CB plain text 可反优），v1 Table 12 是围绕其他基座的对照。不得重复评分原机制。 |
| [#352 Dynamic ViT](https://arxiv.org/abs/2212.02687v2) | 准入实际 Replace：v2 Table II 与 Figs.10–11 的 batch 和资源折衷为实质差额，同时旧终端 TITAN V 改 RTX A5000；分别核作者实测及设计空间模型，不跨设备相除。 |

排除断点：#326 同逻辑证据不纳，#384 为撤回不采用，#393 综述表和重画不证明更新；已核编号与对应确版。抽样领域检测、情感/主领域不符及通用综述排除不等全榜读完。F-VLM 的正式会版站点不是当前证据的公开时钟，不以会议年份调整旧观察。待作者标准／深入证据、Books 和非作者日终。
