# 2023-03-14 Daily：首次发现与准入校准

本报告只处理北京时间 2023-03-13，UTC `[2023-03-12 16:00:00, 2023-03-13 16:00:00)`。十四个首版和四项修订已过[独立准入](./ADMISSION_COORDINATOR.md)，Alpaca 复用[原单项回执](./ALPACA_INDEPENDENT.md)；准入不替证据与整日终审。查询与原件缓存 `/tmp/asd-march14-writer/`，首轮检查时间 `2026-12-26T09:30:00+08:00`。Hunyuan 仍依用户暂停不访问。

## 来源窗与停止范围

- [arXiv CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230313000000&to=20230313155959&output=json&filter=statuscode:200&fl=timestamp,length&limit=12)实际 200。早期 [00:19:27 UTC 回放](https://web.archive.org/web/20230313001927id_/https://arxiv.org/list/cs/new)仍是 Fri 10 Mar，不能用抓取日判定。实际 [00:37:14](https://web.archive.org/web/20230313003714id_/https://arxiv.org/list/cs/new) 与 [01:03:49](https://web.archive.org/web/20230313010349id_/https://arxiv.org/list/cs/new)原表字节相同，均 `announced Mon, 13 Mar 23`；[右界邻近 16:07:13](https://web.archive.org/web/20230313160713id_/https://arxiv.org/list/cs/new)虽有不同正文哈希，结构化 (分段, 位置, arXiv ID, 标题) 都是同一批次和顺序。
- 一页显示 1–433：New #1–208（208）、Cross #209–267（59）、Replace #268–433（166）。从两份相同回放的条目 Abstract 链接去版本尾缀重算，433 条均为不同 ID；这是宽榜索引计数而非逐篇题摘/贡献数。按架构/序列训练、推理/调度/加速、视觉语言/声音表示、生成条件与采样、Agent 工具与迭代规划等主题及同义表达筛标题，再定点读完整题摘、版本信号和相关分类，不按分类全扫。普通 AI 输入或视觉测试只保留非操作性证据，风险材料不打开、不分派机制。版本关联仅定点追前版，没有导入别日候选。
- [DataCite 辅助分页](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-12T16%3A00%3A00Z+TO+2023-03-13T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)共实际 300/300/35 条，页 3 `next=null`。只作主题补漏和精确 v1 身份登记；`registered` 非实际发布时间、不证明修订。例：05601 `00:45:17Z`，05641 `00:46:14Z`，05657 `00:46:36Z`，05681 `00:47:10Z`，05916 `00:52:40Z`，06147 `00:58:04Z`；接受以实际原榜和 v1 为准。源档特别说明本日 EDT 时 US 周日 20:00 的名义批次为北京周一 08:00，不把推算当个体时刻。

## 拟入选：首次公开或原始工件发布

下列 arXiv 各项已读实际当时完整题摘，以链接 v1 作证据审阅，不采用现行后版增补。理由为拟核验的增量，不含性能承诺。

| 索引 / 原件 | 拟准入命题 | 知识定位 |
| --- | --- | --- |
| New #19 [GPU-enabled Function-as-a-Service v1](https://arxiv.org/html/2303.05601v1) | 短时函数 CPU→GPU 权重搬移可使纯负载均衡失效；把模型驻留与计算并发写进调度和缓存联合决策，核同平台及缓存命中人口 | `INFER-SCHEDULING`（不外推 LLM 服务） |
| New #33 [Efficient Real Time Recurrent Learning v1](https://arxiv.org/html/2303.05641v1) | RTRL 去时间历史存储但状态 Jacobian 昂贵；活动与参数稀疏联合改变在线梯度的成本条件，核对精确性及稀疏/实现假设 | `MODEL-LONG-CONTEXT`（仅 recurrent 训练取舍） |
| New #40 [Tag2Text v1](https://arxiv.org/html/2303.05657v1) | 手标或外部预训 detector 的物体 tag 受词库限制；用配对 caption 解析 tag 训图像 tagger，再在生成/对齐两类读口使用，核训练/推理标签权限 | `MULTIMODAL-REPRESENTATION` |
| New #48 [Text-aware Attention Pooling v1](https://arxiv.org/html/2303.05681v1) | 文本无关的全音频集合可能保留与 query 无关帧；在配对时按文字汇聚并处理双向排序不一致，核 pair-dependent 成本与检索分工 | `AGENT-RAG`（检索消费者，非音乐内容） |
| New #73 [Hardware Acceleration of Neural Graphics v1](https://arxiv.org/html/2303.05735v1) | 神经渲染流水线中编码与 MLP 吞掉主要预算，专用编码/MLP 与前后处理融合分别改变瓶颈；核硬件是实测/估计及端到端边界 | `INFER-GPU-MEMORY`（局限图形渲染） |
| New #77 [Fast Diffusion Sampler for Inverse Problems v1](https://arxiv.org/html/2303.05754v1) | 带可观测约束的去噪需要独立处理数据一致性；在作者切空间假设下用经典 CG 取代显式约束梯度，核仅数学接口和普通逆问题条件，不开展医疗应用采用 | `MULTIMODAL-GENERATIVE-PARADIGMS` |
| New #80 [GameFormer v1](https://arxiv.org/html/2303.05760v1) | 靠历史关系预测未来不能让多方预测彼此响应；用层间上轮各方未来作反馈约束，需核开放/闭环仿真与部署真相分开 | `MULTIMODAL-WORLD-MODELS` |
| New #105 [CLIP OOD v1](https://arxiv.org/html/2303.05828v1) | OOD 设计需区分可取得的标注、是否更新表示和测试 shift；固定 CLIP 近邻与监督读口有受限对照，不移植后版 PLP。只审正常分布外评估，不读或复述攻击方法 | `PLATFORM-EVALUATION-SYSTEM` |
| New #124 [OADP v1](https://arxiv.org/html/2303.05892v1) | 局部 proposal 裁剪可丢跨物体上下文；自适应保持原对象支持并用块/全局约束补单层蒸馏，核各解法消融与教师成本 | `MULTIMODAL-REPRESENTATION` |
| New #132 [GECCO v1](https://arxiv.org/html/2303.05916v1) | 以全局 latent 条件驱动点云去噪可损局部几何；将图像特征按当前点投影，在每次去噪读局部条件，核相机与逐步查询成本 | `MULTIMODAL-GENERATIVE-PARADIGMS` |
| New #145 [Latent Modality Structures v1](https://arxiv.org/html/2303.05952v1) | 全部模态只保严格对齐的公共量可能牺牲模态专属信号；有理论反例框架和三类正则，核假设及对齐/检索与下游任务分账 | `MULTIMODAL-REPRESENTATION` |
| New #189 [Communication-Critical Planning v1](https://arxiv.org/html/2303.06080v1) | 共享原感知规模随各 agent 和带宽增加；把占用/不确定性用于挑选、融合候选轨迹，核模拟和沟通成本及互相不可见边界 | `MULTIMODAL-EMBODIED-VLA`（受限协同规划） |
| New #208 [Exphormer v1](https://arxiv.org/html/2303.06147v1) | 图节点全局密集读昂贵；低度 expander + 虚拟全局点为局部边之外提供可达性，核图连接/边复杂度而非 LLM benchmark | `MODEL-SELF-ATTENTION` |
| Cross #218 [UnFuSeD v1](https://arxiv.org/html/2303.05668v1) | 低标注目标域不必直接微调源预训练模型；可用其在目标无标注集的聚类结构监督另一个小学生，再有标签微调，核各阶段收益和额外训练费 | `TRAIN-SFT` |
| `SRC-STANFORD-CRFM` [Stanford Alpaca 作者发布](https://crfm.stanford.edu/2023/03/13/alpaca.html) | 在初版 Self-Instruct 基础上公开低成本合成指令→小基座 SFT 的可查数据/训练工件；不把“新算法”、持有权重或通用模型等价算入。作者文署 03-13 且明确链接代码；[原始发布 commit](https://github.com/tatsu-lab/stanford_alpaca/commit/f13496211289def0ff88ae673389ae14a818b4b3)提交戳 `15:15:01Z`，实际文件树有 README、alpaca_data 与生成代码；[当日 15Z 公开事件流](https://data.gharchive.org/2023-03-13-15.json.gz) 的公开 Watch `27683530138` 为 `15:38:51Z`、即北京 23:38:51，验证仓在窗内可见，不把 Watch 写成精确 commit push 或作者博文时刻 | `TRAIN-SFT`（数据和训练配方发布，需核约束） |

## 拟入选：当窗重要修订，不重收旧机制

| Replace | 前后版定点所见的差额，待证据核验 |
| --- | --- |
| #343 [ReAct v3](https://arxiv.org/html/2210.03629v3) vs [v2](https://arxiv.org/html/2210.03629v2) | `camera ready` 备注不足裁决；v3 App A 新增 GPT-3、较新知识检索和有限人类介入示例，§4/B 增 ALFWorld 外部反馈对照。只复核 benign 检索、模拟环境中的新评价边界，不重复论文方法或覆盖现实工具执行。 |
| #347 [CAV-MAE v3](https://arxiv.org/html/2210.07839v3) vs [v2](https://arxiv.org/html/2210.07839v2) | v3 新增音画动作识别 Annex C 与进一步配置/容量证据；核互补目标在视觉偏重数据上的跨人口变化，不重收对比/MAE 组合。只研究非音乐的跨模态表征，不播放、提取或复制数据中可能存在的音乐。 |
| #363 [APE v2](https://arxiv.org/html/2211.01910v2) vs [v1](https://arxiv.org/html/2211.01910v1) | 新 §4.2/4.3、附录 C 比较 BigBench instruction induction、零样本推理提示；核数据筛选和寻找提示所用预算、模型与新迁移判断，不重复提议/打分算法。 |
| #374 [PTQ4DM v2](https://arxiv.org/html/2211.15736v2) vs [v1](https://arxiv.org/html/2211.15736v1) | 新 §6.1/6.2 加 timestep 非均匀分布说明与实际推理加速验证，这会改变“量化质量结果是否可执行”的判断；只读新增部署配置、对照与代价。 |

## 分层排除、受阻与下一步

| 层和样本 | 处理理由 |
| --- | --- |
| New #5 Dataset Engineering to Accelerate Science | 题名明确是暂缓的 AI for Science 议题，不从 Data owner 绕过；不读领域研究正文。 |
| New #79 [Overview on Language Models](https://arxiv.org/abs/2303.05759v1) | 完整摘要是 conventional vs. pretrained LM 术语、架构、训练、评价的梳理；未指出新的机制、对照或修正规则，主题相关不等贡献。 |
| New #51 [RVSE](https://arxiv.org/abs/2303.05692v1)、#201 [Single-branch Network](https://arxiv.org/abs/2303.06129v1) | 前者普通损坏增强目标不足以重判检索接口（作者摘要没有隔离机制）；后者只考察单一人脸—音色关联任务，参数共享并未给出通用的多模态消费/缺失条件证据。 |
| Cross #255 [3D Diffusion Segmentation](https://arxiv.org/abs/2303.06040v1) | 局部有意义：回收上一步预测减少 train/eval 输入错配；实际 Dice、五步 mask 与监督协议针对医学分割，未读领域正文、不把局部配置直接升级为通用生成 claim。不移植医学证据。 |
| Replace #420 [Diffusion Policy v2](https://arxiv.org/html/2303.04137v2)；#433 [Grounding DINO v2](https://arxiv.org/html/2303.05499v2) | 与各自 v1 点比原件：前者文章正文段落一致，有 Mug Flip、Real Spread 附表配置补录，无主结果变化；后者 v1/v2 原表数值文本一致，局部变动为命名、训练设置说明和图注等，未发现改变结论的证据。排除本次修订，不替旧事件确权。 |
| Meta Newsroom [Open Loop 公告](https://about.fb.com/news/2023/03/testing-the-eus-ai-acts-effectiveness-with-the-open-loop-initiative/) | [同窗 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-12T16:00:00&before=2023-03-13T15:59:59&per_page=100&_fields=link,date_gmt,title)唯一 UTC 08:00:22。官方核心文字是政策原型试点、可行性意见及六项建议，不是模型/训练/推理机制或工程对照，不入选，不作为法律建议；新闻源不能代 FAIR。 |
| `SRC-ZAI` ChatGLM-6B 具名时间线 | [官方 HF 模型](https://huggingface.co/api/models/THUDM/chatglm-6b/revision/main) `createdAt=2023-03-13T16:28:04Z` 在窗外；GitHub 版史 [当窗查询](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?until=2023-03-13T15%3A59%3A59Z&per_page=2)有 `a2f8bec` 15:38:20Z，精确 README 有模型加载线索，但作者戳不能代公开 GitHub。已查 12Z、15Z 公开事件流，未找到公开主支事件，暂不作为定窗候选；缺本窗带日期官方发布或同期已公开快照/事件与内容绑定，只恢复该工件。 |

## 机构有界覆盖原件

- OpenAI [官方 RSS](https://openai.com/news/rss.xml)实际 1,492 条按 `pubDate` UTC 裁窗为 0；[Research 原件邻近回放](https://web.archive.org/web/20230314085744id_/https://openai.com/research)无带日期的全历史索引，不能把零项推广到整个研究网。Anthropic 精确域名定点可用性空，实读 [2023-03-15 04:17 UTC](https://web.archive.org/web/20230315041757id_/https://www.anthropic.com/research)邻近原页；[Claude 原发](https://www.anthropic.com/news/introducing-claude)署 03-14，不能算 03-13 当前候选。两者均非目标日完整题录。
- Google [同期 Pubs](https://web.archive.org/web/20230312194614id_/https://research.google/pubs/)实际为 03-13 北京 03:46 的目录壳，标记的 [精确 JSON](https://web.archive.org/web/20230312194614id_/https://research.google/static/data/publications-61ae2f37b8f242b0aab95efbc1de0b178a9ca1143cc6db3cee6091a6f4873f5b.json)回放 404，且旧 Blog 精确日期 feed 404。[DeepMind Blog 近邻 03-15](https://web.archive.org/web/20230315022311id_/https://www.deepmind.com/blog)实取可见首组仍置顶 2022 年 12 月，不能直接拿无同期数据的内容判无命中。Meta [FAIR Research 邻近 03-14](https://web.archive.org/web/20230314135625id_/https://ai.facebook.com/research/)仅补索引路由，非同窗完整首发目录。
- Seed [当前英语站](https://seed.bytedance.com/en/public_papers)、[中文站](https://seed.bytedance.com/zh/public_papers)只核现行入口；[结构查询](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)同形 `article_type=1,2,3,4` 四页首尾均 `total=0,has_more=false,next_page_token=""`，限可见历史回填，不代表其他地域/语种或字节其他组。ERNIE [精确窗提交](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-12T16%3A00%3A00Z&until=2023-03-13T15%3A59%3A59Z&per_page=100) HTTP 200 `[]`，不能代 Blog 或证明无公开事件。
- [通义千问原始发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)署 04-11，[Moonshot 发行人稿](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)注明 2023 年 4 月才成立、[MiMo 项目路线](https://github.com/XiaomiMiMo/MiMo)是 2025 年；三条当时产品路线未到，不外推其母体。DeepSeek 现名 [GitHub 组织](https://api.github.com/orgs/deepseek-ai)时间为 2023-10，未证官网历史覆盖；MiniMax 现行[英](https://www.minimax.io/blog)、[中](https://www.minimaxi.com/blog)目录和 Z.ai [现行 Research](https://www.zhipuai.cn/zh/research)均不代替空缺的同期题录。无法恢复的源按报告 §5 单列可接受的同期目录/同窗第一方证据，不与已核具名材料混用。

## 定点补证：发布日期与未恢复目录

- [Stanford 原发页 CDX](https://web.archive.org/cdx/search/cdx?url=crfm.stanford.edu%2F2023%2F03%2F13%2Falpaca.html&from=20230313000000&to=20230314010000&output=json&filter=statuscode:200&fl=timestamp,original,length&limit=12)有当窗两份 200 原件。实际复读 [15:02:21 UTC](https://web.archive.org/web/20230313150221id_/https://crfm.stanford.edu/2023/03/13/alpaca.html) 和 [15:40:10 UTC](https://web.archive.org/web/20230313154010id_/https://crfm.stanford.edu/2023/03/13/alpaca.html) 均为作者 Alpaca 核心正文，含 52K 合成示范、LLaMA 7B、配方/数据发布而权重计划未释放；故北京 03-13 23:02/23:40 已可读。以作者署日和窗内近端原文为日期主证，不把捕获时刻当首公开时刻。Git/Watch 仅补工件身份。
- 对本窗所有 14 个 arXiv 首次公开拟入选家族，DataCite 三页内均出现同 ID `findable`、归属 `arxiv.content` 的 DOI；`registered` 最早 00:45:17Z、最晚 00:58:04Z，无边界矛盾。近端核心依据仍为同一官方批次，不能代替本次版本审阅。当前摘要落地页的轻量撤回/勘误标识检查未见将这些家族重排的信号。
- [DeepSeek 网址定点可用性](https://archive.org/wayback/available?url=www.deepseek.com%2F&timestamp=20230313)最近捕获 `20230201222427`，实取只见要求 JS/Cookies 的中间页，不执行脚本；[Z.ai](https://archive.org/wayback/available?url=www.zhipuai.cn%2Fzh%2Fresearch&timestamp=20230313)、[ERNIE](https://archive.org/wayback/available?url=ernie.baidu.com%2Fblog%2Fzh%2F&timestamp=20230313)、[MiniMax 英](https://archive.org/wayback/available?url=www.minimax.io%2Fblog&timestamp=20230313)/[中](https://archive.org/wayback/available?url=www.minimaxi.com%2Fblog&timestamp=20230313)的最接近可用捕获只在 2025/2026。Google Pubs 该[精确载荷的可用性](https://archive.org/wayback/available?url=research.google%2Fstatic%2Fdata%2Fpublications-61ae2f37b8f242b0aab95efbc1de0b178a9ca1143cc6db3cee6091a6f4873f5b.json&timestamp=20230313) API 200、无快照，不能把可重放目录壳视为已检查目录。
- [Google Research 作者 Blog 的现可读 Atom 路线](https://blog.research.google/feeds/posts/default?published-min=2023-03-12T16%3A00%3A00Z&published-max=2023-03-13T16%3A00%3A00Z&max-results=50)与此前 404 的旧 feed 不是同主机。实返 HTTP 200、符合 Atom 命名空间、OpenSearch `totalResults=0`、无 `entry` 和 `next`，到底即停；本窗仅该 Blog 已核零条，不能代 Google Pubs 专有 JSON、DeepMind Blog 或作者主页正文。
- [FAIR 旧 Publications 精确窗 CDX](https://web.archive.org/cdx/search/cdx?url=research.facebook.com%2Fpublications%2F&from=20230312160000&to=20230313155959&output=json&filter=statuscode%3A200&fl=timestamp,original,length&limit=16)实返 HTTP 200 空数组。[可用性原件](https://archive.org/wayback/available?url=research.facebook.com%2Fpublications%2F&timestamp=20230313)定位到 [2023-03-15 05:48:53Z](https://web.archive.org/web/20230315054853id_/https://research.facebook.com/publications/)；原页回放 200、有 Publications 与分页入口，但已越出本窗，停止于定位用途，不拿该页或分页充当 03-13 全量。重开仍需同窗可读 FAIR 题录或具名原始技术稿、确版与可校日期。
- ChatGLM-6B 后续定点：[GitHub 项目 CDX](https://web.archive.org/cdx/search/cdx?url=github.com%2FTHUDM%2FChatGLM-6B&from=20230312160000&to=20230313155959&output=json&filter=statuscode:200&fl=timestamp,original,length&limit=12)和 [raw README CDX](https://web.archive.org/cdx/search/cdx?url=raw.githubusercontent.com%2FTHUDM%2FChatGLM-6B%2Fmain%2FREADME.md&from=20230312160000&to=20230313155959&output=json&filter=statuscode:200&fl=timestamp,original,length&limit=12)均实返 HTTP 200 `[]`；[最接近窗末的捕获](https://archive.org/wayback/available?url=github.com%2FTHUDM%2FChatGLM-6B&timestamp=20230313155959)在次窗 `20230314092105`。[HF 历史较早页](https://huggingface.co/api/models/THUDM/chatglm-6b/commits/main?p=1) 最早作者记录 `2023-03-13T16:21:01Z` 也已越窗，不能用作 GitHub 当窗公开证明。GitHub 新的 Releases/仓元数据查询触发 403 rate limit，不当作没发布。现有条件只留下具名 GitHub 事件缺口，不跟踪无关 release。

十四个首版和四个修订的实际准入见[独立回执](./ADMISSION_COORDINATOR.md)，作者确版证据已写入[日报 §4](../../14/README.md#4-证据与知识整合)，保留项和待复核事项见日报 §5。本文件不是日报验收回执；只按具名证据重开受影响材料，不重扫宽榜。
