# 2023-04-20 Daily：04-19 北京时间首批校准

## 原件与窗口

- 独立来源窗 `[2023-04-18T16:00:00Z,2023-04-19T16:00:00Z)`；[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230419&to=20230419&output=json&filter=statuscode:200) 实际两次成功重放： [00:22:07Z](https://web.archive.org/web/20230419002207id_/https://arxiv.org/list/cs/new) 仍为 `Tue, 18 Apr 23` 882 条，不使用；[00:31:05Z](https://web.archive.org/web/20230419003105id_/https://arxiv.org/list/cs/new)才是 `Wed, 19 Apr 23` 三栏，共 264 New / 30 Cross / 214 Replace，首尾 1–508，[此版原件](20230419.arxiv.20230419003105.html.gz)。另两个真实后续 timestamp 回放 TLS 错，不改变成功回执。以榜头而不是捕获日期证明当日公告。按 12 类训练、执行、模型、工具、评价、跨模态主题限筛，安全边界之外或暂缓领域不下钻。
- DataCite 共享日期查询 `client.id:arxiv.content`、同窗 registered 3 页 681 DOI。只是发现与单条时间候选线索，不能当公告全集，也不据 bulk partial client 成员资格补全 exact identity。
- [Google Blog Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-18T16:00:00Z&published-max=2023-04-19T16:00:00Z&max-results=50)仅一条[差分隐私热图](https://research.google/blog/differentially-private-heatmaps/)，原 `2023-04-18T13:19:00.000-07:00` 即北京 04-19 04:19。读博客至评估限制，作者明示源自 AAAI 2023 的 [Differentially Private Heatmaps](https://arxiv.org/abs/2211.13454)，[DOI 原件](https://api.datacite.org/dois/10.48550/arXiv.2211.13454) `arxiv.content`、`findable`、`registered=2022-11-28T02:05:43.000Z`，所以不重计它已经发表的稀疏分布私有化机制。OpenAI 官方 RSS 1492 条按 BJT 当窗无。
- 同窗 CDX 限定 `from=20230418160000 & to=20230419155959`、200、每源 limit=12；[Anthropic Research 20230419064337](https://web.archive.org/web/20230419064337id_/https://www.anthropic.com/research) 与 [Meta Publications 20230419081907](https://web.archive.org/web/20230419081907id_/https://research.facebook.com/publications/)读到索引但重放 TLS 失败。OpenAI、Anthropic News、Google Publications、DeepMind Research、Meta 新 Research、Qwen、DeepSeek、Kimi、智谱、Seed、文心目录响应空；DeepMind Blog 超时，MiniMax 中英文 TLS 失败。不能从当前清单零命中外推历史完整。

上行 TLS 失败是早期旧状态；重试已恢复两处原件：[Anthropic](anthropic-research.20230419064337.html.gz)解压 60,619 字节，实际 Research 列表最新 2023-03-16，页首 `Apr 12, 2022` 不属本窗；[Meta 旧 Publications](meta-publications.20230419081907.html.gz)解压 118,198 字节，首屏卡标 June 18–22 且继续分页，不据预排卡片定首发或关闭该机构。

## 首批拟准入

已读当窗公告完整题摘。以下是供非作者核的具体命题，不是整日验收或最终篇数。

| ID | 限定机制与要验证的增量 | Books 对照 |
| --- | --- | --- |
| [2304.09145](https://arxiv.org/abs/2304.09145v1) Outlier Suppression+ | 仅用对称缩放遇到非对称激活离群值；逐通道平移与缩放折叠进相邻模块，浮点等价与量化误差分验。 | `INFER-TENSORRT-LLM` Ch49 |
| [2304.09151](https://arxiv.org/abs/2304.09151v1) UniMax | 单一温度采样可能既偏头部又把尾部重复用过头；显式重复上限再分配预算，核模型尺度、相同 FLOPs 及性能受损语言。 | `TRAIN-DATA` Ch27 |
| [2304.09049](https://arxiv.org/abs/2304.09049v1) 2023 CPU DeepGEMM | SIMD 原生不支持 subbyte MAC 时预计算乘积表，将乘法换成 table lookup；绑定 CPU 架构、位宽、算子形状、表局部性和量化训练，不能同现代同名 GPU 库混为一谈。 | `INFER-TENSORRT-LLM` Ch49 的表示/硬件合同 |
| [2304.08925](https://arxiv.org/abs/2304.08925v1) 训练预处理证据 | 加速输入管线仍可能饿住训练端；在原图与 record file、DALI 路径下分辨网络/存储、变换和加速器等待，核瓶颈何时切换。 | `TRAIN-PRETRAINING` Ch28 |
| [2304.08818](https://arxiv.org/abs/2304.08818v1) Video LDM | 图像生成器不产生跨帧一致性，训练时序层并让高分辨率上采样也保持时间条件；核训练数据、图像预付成本、清晰度和时序指标。 | `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 |
| [2304.08809](https://arxiv.org/abs/2304.08809v1) SViTT | 只延长视频 token 序列代价高且时间语义边际弱；把边稀疏与节点剪裁交给不同机制，并随 clip 长度调整训练，核等预算可比性。 | `MULTIMODAL-REPRESENTATION` Ch23 |
| [2304.08742](https://arxiv.org/abs/2304.08742v1) Behavior Retrieval | 少量目标示范不只作监督，还用于找离线相关轨迹；逆例是朴素混入次优行为。核检索偏差、真实/仿真任务及控制条件。 | `MULTIMODAL-EMBODIED-VLA` Ch26 |
| [2304.08653](https://arxiv.org/abs/2304.08653v1) 摘要校准与拒答 | 生成质量和置信度不一致，选择性生成要看 coverage–risk、基架模型与采样预算，保 ensemble/MC-dropout 的失败人口。 | `PLATFORM-EVALUATION-SYSTEM` Ch66 |
| [2304.08865](https://arxiv.org/abs/2304.08865v1) 罗马化适配 | 词表不足的未见书写系统用变换降低 token/missing 压力，但可能碰撞/损失正字法，核同语言/预算和是否扩表。 | `MODEL-TOKENIZER` Ch11 |
| [2304.09102](https://arxiv.org/abs/2304.09102v1) 符号数学求解 | 将 LLM 交给求解器的输入从程序步骤换为增量变量/方程，隔离求解正确和自然语言形式化正确。仅普通代数应用。 | `AGENT-TOOL-CALLING` Ch78 |
| [2304.09116](https://arxiv.org/abs/2304.09116v1) NaturalSpeech 2 | 用 codec 离散量化后的连续向量做扩散、分开持续时间/音高条件；审核只限文本和图表的语音技术证据，不打开音频样例或生成音频。 | `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 |

代表性排除：已读 [2304.09103](https://arxiv.org/abs/2304.09103)全题摘，模型通用用途和总体闭源强弱不构成机制或已造成可辨识的评估修订；差分隐私热图博客以更早原作去重。另需评估 [2304.09161](https://arxiv.org/abs/2304.09161v1) IR relevance judgement 的小样本对照是否超过观点文章、[2304.08589](https://arxiv.org/abs/2304.08589v1) 适配 straggler 与通信模型的训练相似性、[2304.08587](https://arxiv.org/abs/2304.08587v1) 视觉基础 planner 的模型与闭环边界，以及其余主题内候选。修订核对 GeLaTo、Canvas、AttMEMO、KALE 的确版差额与跨日对应原稿，不重计名字。机构同期日档、独立题摘校准、精确技术证据、Books 取舍均未关闭。

作者已实际补读前 11 项 exact v1 的必要机制/对照，并录入 [04-20 §4](../../20/README.md#4-证据与知识整合)；新增 relevance judgment 确版 §5–6 的有限 TREC 对照，不按观点综述排除，亦不转化为通用替代人标。候选准入和 Books 处置尚无非作者回执。

## 版本与机构定点补读

- Replace #414 [AttMemo v1](https://arxiv.org/html/2301.09262v1)已具近邻检索、映射、按层选择和 GPT-2。 [v2 §6.8、Table 8](https://arxiv.org/html/2301.09262v2#S6.SS8)加三种高稀疏模型的组合对照，保守档报告约 19% 加速、准确率 90.31→89.69，激进档 82.97；§6.9 的 7B 只取两层 APM 相似性，65B 表是异硬件比较，没有启用 memoization 的配对。按确版新工作点接纳，不新记缓存机制本身。[Ch45 PRE](BOOKS_PRE_PROPOSAL.md)只是作者提案。
- Replace #458 [KALE v1](https://arxiv.org/html/2304.01016v1)→[v2](https://arxiv.org/html/2304.01016v2)标题小改与格式变化，所读方法、指标及实验表未增加；#487 [GeLaTo v1](https://arxiv.org/html/2304.07438v1)→[v2](https://arxiv.org/html/2304.07438v2) Table 1 的组合方法行标签缩短或重排，数值对照不变，与 [04-19 报告](../../19/README.md#4-证据与知识整合)原首版分开，不重记。#494 [Canvas v1](https://arxiv.org/html/2304.07741v1)→[v2](https://arxiv.org/html/2304.07741v2)只为摘要补代码仓链接，实读原方法、表未增；[仓 API](https://api.github.com/repos/tsinghua-ideal/Canvas)创建于 2022，[最早返回的 fork](https://api.github.com/repos/tsinghua-ideal/Canvas/forks?sort=oldest&per_page=6)字段为 04-18 05:52:35Z，不将 v2 的链接写成首次公开实现，也不从 fork 的日期肯定实际首公开时刻。
- New #31 [TPVQA v1](https://arxiv.org/html/2304.08587v1)实读前置与结果检查、普通洗碟 Table II 及真实部署示例；New #33 [distributed SGD v1](https://arxiv.org/html/2304.08589v1)实读时延模型、联合选择和 communication-dominant 反侧。两项已按限定代价纳入，无网络攻击、现实武器或其他受限实施内容。
- 机构：十一固定键 CDX 复核有 Anthropic 与 DeepMind Publications 精确捕获、其余九入口 200 空。新增 [DeepMind 04-18 17:12:26Z](https://web.archive.org/web/20230418171226id_/https://www.deepmind.com/research/publications)实际 200 的[首屏原件](20230418171226.deepmind-publications.html.gz)有 12 个 2303 或更早 ID 与 Next 页，不代同期目录。Seed US/CN × 论文/博客共 11/0/0/0、无续页，北京 `PublishDate` 本窗 0，邻界 02-20/05-25；限现行年档。文心指定 `develop` 分支本窗 200 空。通义具名作者公告明示北京 04-11，本窗只去重；英文 MiniMax 定点 200 空，中文和同期档缺失单列。
- 智谱：同窗主支 7 个历史对象，实际公开 [PR #707](https://api.github.com/repos/zai-org/ChatGLM-6B/pulls/707)建立 13:36:21Z、主支合并 14:54:09Z，merge `44c9b8b8d1d56e7c7500bfa8598cdc5571a0db74`；实读 [patch](https://github.com/zai-org/ChatGLM-6B/pull/707.patch)只增 `ptuning/web_demo.py/.sh`，父版 `1ce0b767…` 的评测入口同样使用基座、prefix 配置、子权重加载与可选量化。不按新 adapter 方法计分。 [#685](https://github.com/zai-org/ChatGLM-6B/pull/685.patch)和 [#704](https://github.com/zai-org/ChatGLM-6B/pull/704.patch)均为 `PROJECT.md` 链接；[8e83083](https://github.com/zai-org/ChatGLM-6B/commit/8e83083d7fe0dd1a6b7f828b1332bab0d9412ae8.patch)说明既有 demo 入口，与 #707 合为一个交付，不算单独发布。两个其他 `PROJECT.md` 更新只按索引界定，不冒称逐个代码排除。
