# 2023-12-30 Daily：发现与首批准入

窗口：2023-12-29 BJT（UTC `[12-28 16:00,12-29 16:00)`）；检查 2026-12-09T22:38:07+08:00。

## 公告与日期

- [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231229&to=20231229&output=json&filter=statuscode:200)、[05:06:06Z](https://web.archive.org/web/20231229050606id_/https://arxiv.org/list/cs/new)、[15:33:01Z](https://web.archive.org/web/20231229153301id_/https://arxiv.org/list/cs/new)均实取 200。后两份 ID/序号完全相同，正文标 Fri, 29 Dec 23，#1–413 新稿、#414–483 交叉列、#484–754 替换，无下一页。仅供清单约定的 12 类主题切片，不把 754 当入选数。
- [DataCite 登记查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-28T16%3A00%3A00Z%20TO%202023-12-29T16%3A00%3A00Z%7D&page%5Bsize%5D=1000) 2 页 1000+78 个独立 DOI，无第三页，登记不是公开时刻。[同期 12-19 官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)列 ET 12-27 延期、ET 12-28 20:00 的常规槽落本窗 09:00。具名 DOI 阳性：SuperServe（12-27T22:24:11Z v1 / 12-29T03:06:20Z registered）、Spike No More（12-28T08:53:27Z / 03:10:16Z）、MoE offload（12-28T18:58:13Z / 03:18:03Z）、Non-Vacuous Bounds（12-28T17:58:42Z / 03:16:31Z），均 `arxiv.content/findable` 且最早界 12-29T01:00Z 至各自最晚界全在本窗。交叉列的 bounds #478 不把交叉列本身当首发，另核 v1 身份及注册，后续查有无站外早稿。
- 分类切片以模型/基础模型、低比特/并行/推理/训练、扩散/视频/视觉、Agent/检索以及 world model/规划主题，浏览 New、Cross、Replace；下表只注明实际首批定点读取，对漏题同义词和具名替换继续查。

## 拟入选

| 本窗事件 | 约束与实质增量（待校准） |
| --- | --- |
| #22 [ManipLLM](https://arxiv.org/abs/2312.16217v1) | 只回归触点不足以闭环操作；将多模态条件动作表示与接触后适配分开；审仿真/真机与适应成本，不采通用安全保证（Ch26）。 |
| #44 [Spatial representations](https://arxiv.org/abs/2312.16257v1) | 可读地理特征不代表模型实际使用；做表征干预看语言行为是否改变；需检查干预保真及局部任务，不从地理 probe 推出通用世界模型（Ch5）。 |
| #57 [Cloud-device continual adaptation](https://arxiv.org/abs/2312.16279v1) | 边端压缩后质量与上/下行费用相冲突；按不确定度选择 token、在云侧蒸馏小模型并压缩增量更新；须验三个方向的匹配预算和用户数据边界（Ch73）。 |
| #69 [Task Contamination](https://arxiv.org/abs/2312.16337v1) | 按训练截止和数据集发布时间、难度及多数类基线分层，测试高分是否可泛化；仅采受控年代比较和评价盲区，不保存数据提取或推断攻击流程（Ch66）。 |
| #98 [BOSS](https://arxiv.org/abs/2312.16414v1) | 给定少步预算，区分轨迹上何处离散与训练后路径是否更直；优化 step schedule 再调速度网络，分别计教师成本和新采样步（Ch24）。 |
| #129 [PanGu-Draw](https://arxiv.org/abs/2312.16486v1) | 结构和纹理的噪声阶段用途不同，解耦训练并提出复用不同 latent/分辨率生成器；证据需切开训练节省与端到端约束（Ch24）。 |
| #159 [In-Context Majority Label Bias](https://arxiv.org/abs/2312.16549v1) | 演示类标不均衡不必在所有模型、任务上同样有害；比较标签分布变化下的稳定性边界，绑定样本、措辞和模型（Ch75）。 |
| #207 [I2V-Adapter](https://arxiv.org/abs/2312.16693v1) | 冻结 T2I 及其 motion module，把图片条件接入自注意力；在共享 base 参数的前提比较新 adapter 训练和一致性（Ch24）。 |
| #224 [SuperServe](https://arxiv.org/abs/2312.16733v1) | 突发请求下装载多模型或静态档位昂贵；权重共享的动态子网及按松弛量选择；核精度/延时/显存竞争，不把分类 serving 图表写成 LLM SLO（Ch56）。 |
| #294 [Spike No More](https://arxiv.org/abs/2312.16903v1) | 将预训练 loss spike 和梯度传播条件分责，使用初始化与 embedding 改动；核训练规模、优化器及两个可控条件，不把经验当通用消除证明（Ch28）。 |
| #398 [Gradient-based Planning with World Models](https://arxiv.org/abs/2312.17227v1) | 学到的动力学可微时，梯度迭代可替代或并入样本式 MPC；需绑定同预算、轨迹和环境，不声称闭环执行无误（Ch25）。 |
| #404 [MoE Inference with Offloading](https://arxiv.org/abs/2312.17238v1) | 条件激活改变活跃专家工作集，置换/加载可利用该结构；验消费 GPU、跨内存搬运及混合量化与质量，不由 MoE 参数大小推出吞吐（Ch54）。 |
| #409 [The LLM Surgeon](https://arxiv.org/abs/2312.17244v1) | 独立权重重要性忽略移除后的补偿；将成组曲率估计与剩余权重更新结合，比较结构化稀疏/质量与实施费（Ch54）。 |
| #478 [Non-Vacuous Generalization Bounds](https://arxiv.org/abs/2312.17173v1) | 无界 NLL 不能直接借有界压缩界，平滑与 SubLoRA 压缩给受限非空界；明确假设与训练语料采样限制，不能证明输出泛化（Ch4）。 |
| [ChatGLM3 #669](https://github.com/zai-org/ChatGLM3/commit/26fd71412dbb9630268cb2f95080b1ea4b28b812) / [#670](https://github.com/zai-org/ChatGLM3/commit/6428a0754be6b6b5444675ea7128e136caa04e87) | 同一 demo 版本变更：主支 12-29 15:24/15:35 +08:00；原 patch HTTP 200。向 OpenAI 风格 tools schema 转接会影响模型输出和客户端的动作意图解析，不能由同名字段保证完整兼容或实际执行（Ch78）；不复现不可信输出的攻击行为。 |
| [千帆 12-29 API 变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) | ERNIE 3.5/4.0 增加 `response_format` 入参；消费方可以显式声明期望格式，但公告不证明完整 schema、强保证生成或输出授权（Ch62）。与移动端测试作为同发布家族，后者独立不产生模型机制增量。 |

## 代表排除、来源与后续

- #15 [TTP](https://arxiv.org/abs/2312.16202v1) 以遥感影像变化检测为目标，不因用 SAM 把 AI for Science 场景放回主线；#269 [西语入学考试比较](https://arxiv.org/abs/2312.16845v1) 局部领域少量模型分数，题摘未建立新的评价混杂或系统机制。#334 [GPT-4V 地理与行业评估](https://arxiv.org/abs/2312.17016v1) 同为明确的下游应用，不能由个案泛化。
- 替换段 #611 SwapMoE、#707 Math-Shepherd、#721 LatestEval、#729 InternVL：仅定点核版本是否重要，不重列既有首次稿。需另外核带安全信号的排除项；不提取攻击操作。
- [Seed 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) US locale 读取 11/12 条，止点 `has_more=false`，最新 BJT 12-12；type=2 US 返回空，仅该路由数据，不支持 12-29 博客零命中。缺差额一条及 CN 同期条目。
- Qwen、DeepSeek-LLM、PaddlePaddle/ERNIE 的 GitHub HTML 分支日期过滤 `since=2023-12-29&until=2023-12-30` HTTP 200 返回 No commits，覆盖限定对应分支，不代 release、模型卡和研究站。Z.ai 已定点核本窗 ChatGLM3 demo。
- OpenAI/Anthropic/Google/Meta、Kimi、MiniMax、MiMo 的本窗独立机构切片尚未收口，混元维持暂停未查。

## 日窗机构与原件停止点

- OpenAI [12-27T09:15:43Z](https://web.archive.org/web/20231227091543id_/https://openai.com/research/) 与 [12-31T21:04:22Z](https://web.archive.org/web/20231231210422id_/https://openai.com/research/) 真回放均 HTTP 200、标题 Research index，解析文章路由各 21 个且集合相同。UTC 12-28～31 的 [exact CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F&matchType=exact&from=20231228&to=20231231&output=json&filter=statuscode:200) 只有后一个。官方 [RSS](https://openai.com/news/rss.xml) 1,450 项按绝对时钟未见本窗，以可见两个索引夹界、不证明中间没有移除条目或独立路径发布。
- [Anthropic Research](https://www.anthropic.com/research) 与 Meta [官方 Blog 第 9 页](https://ai.meta.com/blog/?page=9) 实取当前页面。Anthropic Research、Meta Research 与 Blog 的 UTC 12-28～31 exact CDX 都复取 HTTP 200 空；两家均未恢复历史全量日档。[Meta Audiobox 原发布](https://ai.meta.com/blog/audiobox-generating-audio-voice-natural-language-prompts/) 的技术追加为 12-11，不在窗。
- [Google 2023-12 博客](https://research.google/blog/2023/12/)完整读 12 篇（12-22 到 12-01）；[DeepMind Publications 第 7 页](https://deepmind.google/research/publications/page/7/)跨 01-04 AutoRT／12-25 GenCast，GenCast 是天气预测范围外，不用两项充日档。Google Publications 和 DeepMind Research exact CDX 的 UTC 12-28～31 均 200 空；缺实际研究日档。
- Qwen、Qwen-VL 默认分支日切无本窗项；[Qwen 72B Chat](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main) 有到案日期而无本窗条目。只证当前可复算的具名主线与模型卡，不是历史博客完整覆盖。
- DeepSeek-Coder [相邻日期加宽的主支查询](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-12-28&until=2023-12-30)实取六项、无下一页；日历参数 12-29 单查会漏 BJT 零点附近提交。以逐条时区换算，BJT 12-29 的五项中，[3963f91](https://github.com/deepseek-ai/DeepSeek-Coder/commit/3963f912c0e2f09e226aaea21a3f5029d0a30edf.patch)只替换 PAL-Math README 比较表中十行，而后四个是图片上传/删除或空 diff。紧邻但窗外的 [a1874c8](https://github.com/deepseek-ai/DeepSeek-Coder/commit/a1874c8784fffb543be6dfcf2ccb01aa311ab077.patch)（12-28 23:18 BJT）修正以循环 rank 逐份读聚合文件；它提供一个可说明的评测修正反侧，不证明 12-29 所有表值均由此重新运行。保留本窗文档订正和前一日纠错线索，不授模型改进或归因。具名 LLM 分支和 67B-Chat 卡没有窗内变更。
- Moonshot 旧公司根路径的 12-28～31 exact CDX 只有 [12-28T09:10:42Z](https://web.archive.org/web/20231228091042id_/https://www.moonshot.cn/)；HTTP 200、1,088 bytes，早于本窗左界，且正文仅 JS 壳。现 [平台博客](https://platform.kimi.com/blog)与 GitHub 组织不能取代早期研究目录。混元未访问。
- Z.ai 两个 ChatGLM3 PR 和百度同日平台事件沿用 [RELEASE_REVIEW](RELEASE_REVIEW.md)。加宽日切里 [ChatGLM3 #665](https://github.com/zai-org/ChatGLM3/commit/d3ae8b236a2b5bca8578e238cf1fec19b089432b.patch)合并及原提交只修 `PROMPT_en.md` 一处英文拼写，不是 tokenizer 变化；[CogVLM 分支日切](https://github.com/zai-org/CogVLM/commits/main/?since=2023-12-28&until=2023-12-30)无项。百度 [历史技术博客路径](https://ernie.baidu.com/blog/zh/)支撑不了同期 Research，exact CDX 复取 200 空；[ERNIE 分支日切](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-12-28&until=2023-12-30)无项且不等平台目录。Seed [2023 官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 的 US 回 11/12，CN 本轮 200、无对象，博客探参不能证全量。MiniMax 当前中英文博客无 2023 可读切片，旧中文 Blog exact CDX 空；[发行人历史里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)的 abab6 为 2024-01 月级近邻。MiMo 不适用：[小米官方开源历程](https://tech.mi.com/opensource)首个 MiMo 推理模型为 2025-04。

## Cross 早发与四个 Replace

- **#478：同核心早稿已证，非本日首发。** [会方站](https://sslneurips23.github.io/)的 [PDF 逐文件历史](https://github.com/sslneurips23/sslneurips23.github.io/commits/main/paper_pdfs/paper_40.pdf)首条上传 `023af89f`，在 [2023-12-05 14 UTC GH Archive](https://data.gharchive.org/2023-12-05-14.json.gz) 实得公开 main PushEvent `33906420939`（14:39:07Z，head 同一 SHA）。[确版首档 PDF](https://raw.githubusercontent.com/sslneurips23/sslneurips23.github.io/023af89ff94bbda72eb87a232c43201a0b92ca8b/paper_pdfs/paper_40.pdf)和[次日更新 PDF](https://raw.githubusercontent.com/sslneurips23/sslneurips23.github.io/5122cf7b36645a6a6f91a7f421bd9b349a817f36/paper_pdfs/paper_40.pdf)各 14 页、同题同六位作者；前档已有 SubLoRA、无界 NLL 的预测平滑、子采样，另核会方稿内乱序反侧（Fig. A.2），不是 arXiv Fig. 4 才开始公开。OpenReview 的论坛及公开 API 访问挑战不影响这条更早的实际公开锚。现有证据只给最晚已知 12-05 公开，不用会期或 PDF 元数据冒精确全球首发。若另有足以改判断的确版差额，需作报告修订而不是再收首发。
- **#611 SwapMoE 考察重要修订。** [v1](https://arxiv.org/html/2308.15030v1) 到 [v2](https://arxiv.org/html/2308.15030v2) 正文、图注和表都有差异。v1 §5.3 比较跳过、替换与加载请求，v2 §3.2 以显式 mask 将门控支持集限制在驻留专家，并在 §§3.3–3.5 各自建模加载和计算。旧版已有专家重要度代理、遗传搜索和异步思想，不重计这些旧机制。拟审的是允许改路由而非仅移动存储的可退化边界、实际 Switch Transformer/GPT-SAN/Swin 工作负载互不混用；不以此代同窗 Mixtral 路由保持的 offload 对照。
- **#707 Math-Shepherd 考察重要修订。** [v1](https://arxiv.org/html/2312.08935v1) 核心是自动步骤标签和 best-of-N verifier；[v2](https://arxiv.org/html/2312.08935v2) §3.5 新增按步骤给 reward 的 PPO，Tables 2–3 新加单次 greedy 与结合 verifier 的独立对照。只核何时使用步骤信号、额外训练／几何预算和评价分母；不把后来 v3 数字回填。
- **#721 LatestEval 关闭重列。** [v1](https://arxiv.org/html/2312.12343v1)→[v2](https://arxiv.org/html/2312.12343v2) 的表单元完全相同，标题、语法及人评阐述有改，仍为同七月周切片、同 PPL／judge／人评设计；未见新增可归因协议或结果。防御只保数据污染测量边界。
- **#729 InternVL 关闭再计。** [v1](https://arxiv.org/html/2312.14238v1)→[v2](https://arxiv.org/html/2312.14238v2) 在正文和图注抽取中只见 Table 9 图注「12 benchmarks」更正为「9 benchmarks」，表单元完全相同，不认作新增评测人口或模型改动。

## 右界榜第二批候审

沿 [15:33:01Z](https://web.archive.org/web/20231229153301id_/https://arxiv.org/list/cs/new) 实榜，在约定 12 类中复看 New 1–413、Cross 414–483 的模型/多模态/检索/评价/Agent 标题，通过术语及同义题名查漏，而非将 483 条入候选。下列与后面的排除样本已取精准 v1 题摘；与纳入原稿的 13 New、两个 Replace 和已处置 Cross 分开。先送独立准入，不用题摘代证据、Books 或 §6。

| 榜位、确版 | 受限拟审命题 |
| --- | --- |
| N17 [IP-RLDF](https://arxiv.org/abs/2312.16204v1) | 图文错配时改标签再训练，而不是只提高 scalar 奖励；核分类器反馈、重标后数据分布、等预算对照及失败场景。 |
| N82 [LLM Polygraph](https://arxiv.org/abs/2312.16374v1) | 将内部动态交给判别器作为事实性代理；须解开数据、基座和 scorer 内源标签，不能把 >96% 写成现实事实、医疗/法律准确率或跨模型校准。 |
| N211 [Tabular Understanding](https://arxiv.org/abs/2312.16702v1) | 同一内容的表结构变化可改变符号/文本路径；核结构归一、同一表的对照、错误归因及多路径汇总成本。 |
| N275 [TinyGPT-V](https://arxiv.org/abs/2312.16862v1) | 将小语言骨干、视觉投影和低比特产物串起，在具体内存边界上审可部署资格；需区分 24 GB 训练、8 GB GPU/CPU 推理及精度/实测条件。 |
| N286 [MobileVLM](https://arxiv.org/abs/2312.16886v1) | 小语言骨干配低开销投影，在端侧可比较视觉 token、质量与板端测试；Snapdragon CPU 与 Jetson GPU 不作同负载倍率，核输入长度、预填充/生成。 |
| N337 [Experiential Co-Learning](https://arxiv.org/abs/2312.17025v1) | 把历史成功与失败经验从单任务轨迹提炼为下一任务输入；只审固定软件任务中的复用、失败保留与独立验收，不含自动漏洞利用或执行不可信代码步骤。 |
| N354 [Reason About Reasoning](https://arxiv.org/abs/2312.17080v1) | 直接判中间推理而非终答饱和；核题源、换目标后同题比较、判分者独立性，摘要倍率不作认知能力普遍保证。 |
| N364 [SimulateBench](https://arxiv.org/abs/2312.17115v1) | 将长画像下的一致性与受控扰动的稳健性分开；限定为模拟行为的观测量，与其他日因果的处理/背景混杂去重，不代现实受试者。 |
| N366 [Grounding-Prompter](https://arxiv.org/abs/2312.17117v1) | 长视频先将多模态表示压成定位证据，再比较局部/全局片段边界恢复；明确量尺、压缩损失和只看文本的基线。 |
| N385 [Unified-IO 2](https://arxiv.org/abs/2312.17172v1) | 统一 token I/O 但各模态编码和噪声目标不等价；围绕多模态目标、训练稳定性和 120 数据集的监督分责，核 artifact、项目与全文公开的日期差。 |
| N402 [LLoVi](https://arxiv.org/abs/2312.17235v1) | 密集短 clip caption 与长程聚合分开、比较不同 captioner 和聚合提示；不把只消费字幕等于直接视频事实、也不把片段密集视作等推理预算。 |
| N405 [LISA++](https://arxiv.org/abs/2312.17240v1) | 不改主架构，用监督和输出约定把掩码接入多轮对话/实例消歧；需对读 LISA 的既有掩码接口和同条件评估，分 artifact、技术报告与首次机制。 |

代表排除：N19 [因果图审核原型](https://arxiv.org/abs/2312.16211v1) 未建立 LLM 提议替代识别/人类验证的依据；N30 [丰富角色提示](https://arxiv.org/abs/2312.16233v1) 的条件扩写和主观逼真没有分工对照；N73 [数据算子提议](https://arxiv.org/abs/2312.16351v1) 以提示替代实现的主张未体现错误/回滚合同，不按「低代码」名收。N93 [对抗贴片](https://arxiv.org/abs/2312.16401v1) 是高风险代表排除：摘要主项不属于本项目防御采用，不转录生成、测试复现或部署细节。此样本不是完整排除表。

### 四个具名发布的身份反侧

- 四篇在真实 New 栏。v1 原提交 N275/N286/N385/N405 依次为 12-28 UTC 07:11:41 / 08:21:24 / 17:57:06 / 18:58:33；精确 DOI 的 arxiv.content/findable 登记分别是 12-29 03:09:19 / 03:09:52 / 03:16:29 / 03:18:06Z。ET 12-28 的 20:00 公告槽（本窗 01:00Z）是共同下界；至各登记时间均在 BJT 12-29。实榜确定 arXiv 日，不证明站外首正文或权重发布时间。
- **TinyGPT-V N275。** [官方工件历史](https://huggingface.co/api/models/Tyrannosaurus/TinyGPT-V/commits/main)初见 12-28T06:43:23Z，Stage 1–4 至 08:03:12Z；[确版早卡](https://huggingface.co/Tyrannosaurus/TinyGPT-V/raw/77efdbe0dbd1445a5807189bc1aaa5b8101d5a16/README.md)与[确版旧仓说明](https://raw.githubusercontent.com/DLYuanGod/TinyGPT-V/d73a09f758484097b1d4aa6b2b6c87f5afa2788c/README.md)已有配置、架构/结果图链接、权重用法、8 GB 表述，论文按钮只指占位地址；不是当窗代码/工件首发。
- **N275 的评估增量复判。** 实取上述确版仓的 [result.png](https://raw.githubusercontent.com/DLYuanGod/TinyGPT-V/d73a09f758484097b1d4aa6b2b6c87f5afa2788c/examples/result.png) 200，图为 1732×965，实际看见 GQA、VSR、IconVQ、VizWiz、HM 五轴及六家比较（旧图标签 TinyGPT-4）。[v1 §4/T2](https://arxiv.org/html/2312.16862v1#S4.T2)细化确切未归一分数和单 RTX 3090 24 GB 的训练配置；GQA 33.6 对 InstructBLIP 49.5 是窄质量反侧。未据图像反推每格相同，也未见把量化级别、平台和统一负载交叉的独立部署对照。不把报告中更细的同任务呈现或孤立配置认成另一个机制/家族；待非作者确认此反侧及关闭。
- **MobileVLM N286。** 当前[仓说明](https://github.com/Meituan-AutoML/MobileVLM)回顾 12-28 且明言 arXiv，未给早发正文。主支 [初始提交](https://github.com/Meituan-AutoML/MobileVLM/commit/3b2b87a792d5274fd6c697db4ef041d6b6d5f916)换算 12-29 03:35:49Z；[当天 README](https://raw.githubusercontent.com/Meituan-AutoML/MobileVLM/31b923ad1a16de98e47c348f58765e39f46e4971/README.md)的论文按钮一度误指 [Lenna](https://arxiv.org/abs/2312.02433)。不以误链和未说明时区的 README 回顾搬日期；不与 2024 的同名 XiaoMi 仓混用。
- **Unified-IO 2 N385。** [12-13 仓确版](https://raw.githubusercontent.com/allenai/unified-io-2/664ed2d94128091a1d882648050dac1d79574b3a/README.md)列代码与 XL/Large 路径、XXL 待上传，不由 commit clock 断定真实公开。窗内 [03:32:28Z 的 XXL 补丁](https://github.com/allenai/unified-io-2/commit/21ca55088a7244fc30c34369fd26fe36a32eaaf6.patch)加具体路径，不验权重可下载或能运行。项目 [04:53:54Z](https://web.archive.org/web/20231229045354id_/https://unified-io-2.allenai.org/)及 [10:30:47Z](https://web.archive.org/web/20231229103047id_/https://unified-io-2.allenai.org/) 实回放 200，各 5,285 bytes、同标题且指向精确论文；12 月 exact CDX 无更早捕获，不等网站此前不存在。只作具名定点，不启动 AllenAI 的每周清单。
- **LISA++ N405。** [官方 LISA 仓](https://github.com/JIA-Lab-research/LISA)的 2023 年 8 月新闻指第一代；12-27～31 主支返回无项，不能证明无其他工件分发。论文旧的分割 token 与多轮接口不重计，只看新实例消歧和正文内联掩码；现 HF 数据集不能回填到当日。

### 其他具名身份与制品时钟

- **N17 IP-RLDF。** [作者现仓元数据](https://api.github.com/repos/xinyan-cxy/IPR-RLDF) 的 `created_at` 为 2024-09-29T07:38:30Z，[截至本窗的主支](https://github.com/xinyan-cxy/IPR-RLDF/commits/main/?until=2023-12-29)实际 200、空提交组。只判此仓不是本窗制品证据，不否定 v1 论文或断言当时没有其他发布途径。
- **N82 Factoscope / Polygraph。** [v1 摘要页](https://arxiv.org/abs/2312.16374v1)元数据名为 LLM Polygraph；独立取 [v1 PDF](https://arxiv.org/pdf/2312.16374v1) HTTP 200，10 页，页边明示 `2312.16374v1` 且纸面标题为 LLM Factoscope。以同一个 ID 和六位作者绑定，不与其他同名工作合并；[匿名 ACL 附件](https://openreview.net/pdf/fe785b30618168bde0f6c76f6cf3ecfdcc4bc312.pdf)含相同中心主张，但未获得比本窗更早的公开时钟，不拿匿名投稿或搜索时间当发布。正式评估只用本窗 v1，而非后来出版值。
- **N211 TableLLM。** [主支旧记录](https://github.com/Leolty/tablellm/commits/main/?until=2023-12-29)有 12-19（−08:00）脚本和数据工具提交，非公开时钟。实解 [GH Archive 12-29 12Z](https://data.gharchive.org/2023-12-29-12.json.gz)，同仓 `PublicEvent 34467707254` 发生 12:23:26Z，`PushEvent 34467720860` 于 12:24:07Z 推 exact `aef85050...` 到 main；[确版 README](https://raw.githubusercontent.com/Leolty/tablellm/aef85050f522900fd70920c2b7427a383e3066ab/README.md)明确链接同 arXiv。该证据支持当窗具名代码公开，不倒填为 12-19 公开，不另计一篇、不称实现复现。
- **N337 Experiential Co-Learning。** [作者旧主线](https://github.com/OpenBMB/ChatDev/commits/chatdev1.0/?since=2023-12-27&until=2023-12-30)实际 HTTP 200；提交 `0d730db399888d2817df0cc1460972822afd3a02` 的 author/committer 均为 12-29 12:47:52 BJT，[确版 README](https://raw.githubusercontent.com/OpenBMB/ChatDev/0d730db399888d2817df0cc1460972822afd3a02/README.md)回顾未给时区的 Dec 28，连同一篇 arXiv 并注明将来才集成。现行[作者中文历史](https://github.com/OpenBMB/ChatDev/blob/main/README-zh.md#-新闻)另列 2024-01-25 集成。Git 时钟不代实际发布时钟；只核本窗实榜论文事件，不把日期标签认成早公开正文，不把首日实验认成当日仓库交付。
- **N354 MR-GSM8K。** [作者仓元数据](https://api.github.com/repos/JIA-Lab-research/MR-GSM8K)的创建时钟为 12-28 02:41:03Z，[原有提交](https://github.com/JIA-Lab-research/MR-GSM8K/commits/main/?until=2023-12-29)同日增数据与结果，不能证明创建时或提交时已公开。定点查询 GH Archive 12-28 的 02/06/07Z 未恢复该仓公开事件，仅作有限查重，不迁论文日期、不把近年数据/实现回填 v1。
- **N364 SimulateBench。** 精确 v1 所列 [GPTMan 入口](https://github.com/GAIR-NLP/GPTMan)实取 HTTP 404，不能由同名较新制品或索引宣称当窗可下载或可复现；不阻塞论文内受限评价。恢复只需该作者组织的原始公开制品或当年归档，不扩大至全仓搜索。
- **N402 LLoVi。** [作者主支历史](https://github.com/CeeZh/LLoVi/commits/main/?until=2024-01-05)实取 200；可定位的[12-23 初始 README](https://raw.githubusercontent.com/CeeZh/LLoVi/04167647162c44b405c83d0b3c6dac4665307bba/README.md)只有同题及代码待发布，没有技术正文、数表、实现和论文链接。提交原始时钟 12-23 16:25:23 −05:00（12-24 BJT），不判公开时间；早期同题占位不否定本窗论文方法及评价事件，当前主支的代码和分数不回填。

### 右界其余八项的 DOI 阳性复算

原榜 New 与精确 v1 ID 一一对应。按 [同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)，12-25 和 12-27 ET 停批，12-26 ET 仍是较早名义槽；以下提交/登记均为 UTC，八个 DOI 实返 `arxiv.content / findable`。已经单列的日期或身份反侧不计新命中。

| New | v1 提交 UTC | `registered`（2023-12-29 UTC） | 用途 |
| --- | --- | --- | --- |
| #17 [2312.16204](https://api.datacite.org/dois/10.48550/arXiv.2312.16204) | 12-23 11:10:43 | 02:53:57 | 下界可在 12-27 BJT；区间跨日，实际 New 榜定本窗 |
| #82 [2312.16374](https://api.datacite.org/dois/10.48550/arXiv.2312.16374) | 12-27 01:44:47 | 02:57:51 | Tue 20:44 ET 已过周二槽，原周三槽会落 12-28 BJT，但逢假；无逐篇延期记录，用实际 New 榜 |
| #211 [2312.16702](https://api.datacite.org/dois/10.48550/arXiv.2312.16702) | 12-27 19:58:52 | 03:05:37 | 提交在 Wed 14:00 ET 后；下界 12-29 01:00Z，与登记均在窗 |
| #337 [2312.17025](https://api.datacite.org/dois/10.48550/arXiv.2312.17025) | 12-28 13:50:42 | 03:13:05 | 同一名义下界与登记都在窗 |
| #354 [2312.17080](https://api.datacite.org/dois/10.48550/arXiv.2312.17080) | 12-28 15:49:43 | 03:14:23 | 同上 |
| #364 [2312.17115](https://api.datacite.org/dois/10.48550/arXiv.2312.17115) | 12-28 16:51:11 | 03:15:11 | 同上 |
| #366 [2312.17117](https://api.datacite.org/dois/10.48550/arXiv.2312.17117) | 12-28 16:54:21 | 03:15:14 | 同上 |
| #402 [2312.17235](https://api.datacite.org/dois/10.48550/arXiv.2312.17235) | 12-28 18:58:01 | 03:17:59 | 尚早于 Thu 14:00 ET 截止；同上 |

联合约束只用于公告日，不称实际公告的分秒或跨站首次公开；早期原件线索仍单独处理。

## 右界 Replace 代表反侧续点

沿同一右界榜 #484–754，仅对扩散、安全／评价、视觉语言及世界模型关键词的具名信号做精确相邻版本比较；下列 HTML 实取均 200，唯 A-SDM v2 为官方撤回、HTML 404。范围不等整栏逐篇证据审阅，未重跑 #611/707/721/729。

| 榜位 | 原件与作者判断 |
| --- | --- |
| #531 Conformal Risk Control | [v2](https://arxiv.org/html/2302.03791v2) 与 [v3 Appendix F](https://arxiv.org/html/2302.03791v3#A6)；两条定理排版直接核公式。旧刊的 argmin 写为全域 `Λ^d`，更正限制起点和固定非负方向生成的一条线，mean interval length 最优也只在线上；并非对任意方向或全域共同获最优。作者注明 KK-RCPS 实际算法和既刊结果未改，附录 20 次校准不证明新领域保证。**拟重要勘误**，非新算法/新家族，不迁历史归属；待独立处置。 |
| #552 ImageReward | [v3](https://arxiv.org/html/2304.05977v3#S4.T2)→[v4](https://arxiv.org/html/2304.05977v4#S4.T2)：两侧正文已有 40 prompts/778 pairs，T2 单元不变，Fig. 7 新增长图注、附伦理/复现与评价文字，未见可归因的新对照。保评价限制，不经长图注把旧实验记作本窗首做。 |
| #642 多模态模型编辑 | [v3](https://arxiv.org/html/2310.08475v3)→[v4](https://arxiv.org/html/2310.08475v4)：可读段仅改数据构造描述；表单元未变。当前较晚版本元数据提示新增 Exact Match/Accuracy，不归到这对确版；不据本次对读给可改写所有视觉模型结论。 |
| #699 CWM | [v1](https://arxiv.org/html/2312.06721v1)→[v2](https://arxiv.org/html/2312.06721v2)：可读表差限引文编号，补充材料层级、表述和引用重编；Physion、GPT4-V 对照在旧稿已有，未发现新可归因结果。未逐像素审图；不重计现有训练/查询方法。 |
| #701 SocialStigmaQA | [v3](https://arxiv.org/html/2312.07492v3)→[v4](https://arxiv.org/html/2312.07492v4) 可读表单元一致；局部措辞澄清不同基座的 CoT 方向可相反，保为评价反侧样本，不授人群或安全能力结论，不新增实证。 |
| #727 LLM4VG、#749 Robust Multimodal Prompting | [LLM4VG v1](https://arxiv.org/html/2312.14206v1)→[v2](https://arxiv.org/html/2312.14206v2) 与 [Multimodal Prompting v1](https://arxiv.org/html/2312.15890v1)→[v2](https://arxiv.org/html/2312.15890v2) 的可读段、表单元及 captions 各对一致；不由后版标题、接受状态或 HTML 一致性证明 PDF 逐像素相同。后者是前窗已记录的根稿，不重计。 |
| #738 A-SDM | [精确 v2](https://arxiv.org/abs/2312.15516v2) 官方撤回，理由为实验部分未加入、拟待验证后再提交；不入选、不评分、不入 Books，不替换 12-28 v1 中已有的受限机制说明。较晚 [v3](https://arxiv.org/abs/2312.15516v3) 提供可访问正文且沿用评论，版本史只把 v2 标 withdrawn，不能由此确认性能已复核。下一步独立核对版本边界，并确认上一日结论是否依赖其试验承诺，不靠后版恢复本窗证据。 |
| #751 Discrete Messages | [v1](https://arxiv.org/html/2312.15985v1)→[v2](https://arxiv.org/html/2312.15985v2) 可读正文仅增利益冲突与数据说明，18 条图注相同，两份 HTML 均无表格可比；不认新 Agent 机制。 |
