# 2023-02-04 Daily：原榜、每日机构与首批准入

唯一来源窗：北京时间 2023-02-03，UTC `[2023-02-02T16:00:00Z, 2023-02-03T16:00:00Z)`。收件戳、官方公告、抓取时刻分开。以下为作者记录，不是独立回执。

## arXiv 实物与范围

- [精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&output=json&filter=statuscode%3A200&from=20230202160000&to=20230203155959&limit=100)返回 84 条捕获行；只取正文能覆盖三段的两个实际原件 [09:06:18Z](https://web.archive.org/web/20230203090618id_/https://arxiv.org/list/cs/new)、[15:57:34Z](https://web.archive.org/web/20230203155734id_/https://arxiv.org/list/cs/new)，页头两次实为 Fri 3 Feb（Wed 1→Thu 2 收件），唯一 Abstract ID 都为 456。New #1–269、Cross #270–309、Replace #310–456，按主题选读而非全投审阅。末端与最近回放一致，不表示当天没有该清单外发布。
- [精确 DataCite 查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-02T16%3A00%3A00Z+TO+2023-02-03T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)三页实返 300/300/61，登记事件只作 arXiv 身份、修订差和交叉主题线索，不受理为独立发布证明。按训练目标、连续/离散扩散、注意力近似与推测执行、图文接口、跨轮记忆和 RL 数据/策略等主题找常见词与同义表达，再读完整题摘，榜内宽表中的领域应用与窄任务不默认逐项读全文。精确作者稿另见下表。

## 首批准入

| 本窗来源 | 问题、增量和后续证据边界 |
| --- | --- |
| #41 [FAVOR# v1](https://arxiv.org/abs/2302.00787v1) | 近似 softmax attention 的误差与方差不是线性计算次序的副产物；为正随机特征方差选可优化的参数。查有无偏差、参数/维度与真实质量、成本，避免把方差倍率当性能。 |
| #98 [LQAE v1](https://arxiv.org/abs/2302.00902v1) | 用预训练语言码本而非专门图像码本归并视觉表征，再通过掩码重建使无配对的图像接到语言模型。限 v1 的图像恢复及少样例消费者，不称代码本真翻译或没有任何预训练监督。 |
| #102 [HAHT v1](https://arxiv.org/abs/2302.00907v1) | 多会话的一般词表与历史特有词表承担不同生成角色；压缩和读取旧会话，罕见实例才用专有预测。检查层级编码、选择/复制约束及历史身份，不等通用持久 Agent 记忆。 |
| #109 [Multimodal-CoT v1](https://arxiv.org/abs/2302.00923v1) | 视觉输入补纯文本 rationale 缺信息，分开生成 rationale 与答案输出，能直接看本模型在哪一步改善或失败；不从后续版借新增 A-OKVQA/错误分析，不把解释可读当模型因果。 |
| #116 [Policy Expansion v1](https://arxiv.org/abs/2302.00935v1) | 冻结离线策略做可保留分支，另起可训练策略，选择性组合探索而不直接强改原策略；检查启动、真实行为/回报与数据分布限度，保留权重并不等行为保持。 |
| #211 [Saliency Prompt v1](https://arxiv.org/abs/2302.01171v1) | 少标注时 query 分割层缺对象定位支持，以伪显著性掩码匹配给 kernel 词位再约束学习。需区分 query/kernel 的监督与只加增强，泛化只到被测任务和数据量。 |
| #242 [Single Model + Lipschitz Value v1](https://arxiv.org/abs/2302.01244v1) | 动力学集成部分收益可能来自 value 局部正则；做单模型加正则的替代对照，检查 Bellman 差与 dynamics 误差、正则协议及任务漂移，不当作任意世界模型可去集成。 |
| #246 [ReLOAD v1](https://arxiv.org/abs/2302.01275v1) | 平均策略可收敛不等最终待部署 policy 收敛；按本窗精确版核有约束优化的最后迭代及验证假设，不外推 LLM-RL、真实控制安全或泛化。 |
| #260 [Speculative Sampling v1](https://arxiv.org/abs/2302.01318v1) | 同期独立论文工件，目标分布不变的 accept/residual 原理曾在 [Leviathan v1](https://arxiv.org/abs/2211.17192v1)公开；本稿具体增加 Chinchilla 的硬件、负载、draft 长度与接受率/延迟可用性证据，不声称最早发明该算法。 |
| #265 [Dreamix v1](https://arxiv.org/abs/2302.01329v1) | 编辑视频时把降质源预先保留的几何/时序与文本新细节分工，再设受限每视频混合微调补保真。只读普通视觉编辑文本及指标，不把展示作普适视频编辑质量。 |
| #281 [Diffusion-based Causal Models v1](https://arxiv.org/abs/2302.00860v1) | 已知结构图且因果充分时，观察后干预与同一单位的反事实需不同噪声耦合。单节点扩散映到候选外生噪声，核约束与统计证据，不称仅从相关性恢复真实因果。 |
| #302 [RePaint+ v1](https://arxiv.org/abs/2302.01217v1) | 从反向漂移/离散步的误配解释线性修复偏差，检查反例及线性恢复成立的图像模型和已知掩码，不把定理当自然图像通用保证。 |
| #304 [Model-free Robust MDP v1](https://arxiv.org/abs/2302.01248v1) | 避免显式保存完整转移表及强最优 oracle，移为等效随机梯度形式、需要能采样的生成或马尔可夫链接口。只审这条内存/采样资源交换与条件。 |
| #397 [Score-based Bounds v2](https://arxiv.org/html/2211.01916v2) | 重要修订拟进：摘要复杂度口径相对 v1 发生变化，并分 full-trajectory smooth、仅初始分布 smooth 和 early-stop。读实际定理和表格，不能把渐近摘要误归具体条件；不重复首发评分。 |
| #452 [Distillation Policy Optimization v2](https://arxiv.org/html/2302.00533v2) | 受影响的是不同 MuJoCo 版本跑出的 PPO 与其他基线能否直接比较，不是偏好优化。原表行未变而相关披露被删除，单独送重要修订复核；不重复评分。 |

## 明确排除及须定点核的修订

- 窄任务/范围：[#73 idT5](https://arxiv.org/abs/2302.00856v1)为现成 mT5 的印尼语适配，题摘未提供跨语机制的有效对照；[#16 GPU DB](https://arxiv.org/abs/2302.00734v1)加速数据库查询并非训练/推理图；#97 医学分类、#200 水下图像、#259 攻击方向、#179/#448 音乐类材料只做题名范围过滤，不打开受限细节、媒体或攻击正文。
- #358 [BridgeTower v4](https://arxiv.org/html/2206.08657v4)对比[直接父版 v3](https://arxiv.org/html/2206.08657v3)的 27 个小节和 189 个表行未变，不以更早 v1→v2 内容误判这次新增。#452 [Distillation Policy Optimization v2](https://arxiv.org/html/2302.00533v2)与 [v1](https://arxiv.org/html/2302.00533v1)的 142 个表行相同，须最后查摘要/备注中有无改收益解释；后来的 v3 撤回不自动套到 v2。#453 [TapFinger v2](https://arxiv.org/html/2302.00571v2)与 [v1](https://arxiv.org/html/2302.00571v1)的 42 个表行及小节名称相同，需最后查改善的预算有无文本更正。#443 [Shortcut Fine-Tuning v2](https://arxiv.org/html/2301.13362v2)与 [v1](https://arxiv.org/html/2301.13362v1)初读区别在 IPM 等价与实证表述；待定点核不将样本 10K/FID 或定理重排当结果变化。
- 其余宽榜标题只按科学范围与关键同义词定点筛选；完整题摘和关联版本已取到的边界项，待非作者准入后收敛。不得因 Books 有 owner 缩池。

## 机构来源

- OpenAI News RSS 实物 1,492 项，以各自原发布时间裁本窗 0；仅此切片。Anthropic 精确旧 Research CDX 200 空，最近 Research 在 03-09，按原页 [Moral Self-Correction](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models) 为 02-15，不补同期目录。
- Google [原 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-02T16%3A00%3A00Z&published-max=2023-02-03T16%3A00%3A00Z&max-results=50)实际两项，北京 02-03 01:56 与 05:13，未放宽日窗。[OSS Vizier 官方博文](https://research.google/blog/open-source-vizier-towards-reliable-and-flexible-hyperparameter-and-blackbox-optimization/)所述主从 API、有状态实验和可换算法用 [2022 白皮书](https://proceedings.mlr.press/v188/song22a.html)核核心身份，[包仓精确记录](https://pypi.org/pypi/google-vizier/json) 2022-05 即有 0.0.1a0，距窗口最近为 02-01 UTC 0.1.1 和 02-24 UTC 0.1.2；不把介绍当软件首次开放。[全年 ML Systems 回顾](https://research.google/blog/google-research-2022-beyond-ml-computer-systems/)中的维度相关分片和流水、并发 checkpoint/存储、编译框架等均以旧具名来源为主。XLA 生产部署的汇总性观察不披露精确部署日期/新版本/可比协议，先留具名线索，不从宣传数字采用新机制。Pubs、DeepMind 旧 Blog 精确 CDX 无同窗记录；最邻的 DeepMind 旧 Blog 已越到 02-04，不能替日级目录。
- Meta Newsroom UTC 明确切片原件空。[FAIR 同窗 10:36:33Z](https://web.archive.org/web/20230203103633id_/https://research.facebook.com/publications/)十个实物卡；Carbon Explorer/Avatars/MultiAct 早版及其卷会时间须逐主题分开，不据标签发文。其实际 [分页](https://web.archive.org/web/20230203103633/https://research.facebook.com/publications/page/1/?s)回放到 02-06；只确认窗口内首页，不覆盖同期下一页。
- Seed 的 2023 英语论文接口实返 11 项，最早题录 02-20，较本窗晚；不能证明完整历史。ERNIE develop、GLM-130B 日检实际 403 限额；Qwen 的 04-11 原发布、Kimi 的公开组织日期、MiMo 于 2025-04 的发端只限项目路线。DeepSeek/MiniMax 现行目录非同期；腾讯混元按用户暂停不访问。机构目录恢复仍需同窗可读原始题录或具名同版原发，不能用现行目录充零或补齐。

## 具名确版差分更新

- #358 BridgeTower v4/v3：27 个同序小节、189 个表行、81 段规范化正文对比没有新差，关闭此更版，不回报它先前修订的探针和消融。#453 TapFinger v2/v1：同 42 个表行、22 个小节和 91 段正文；有区别的任务编码句只删断裂的多余措辞，dummy 位和资源向量机制未变，关闭。
- #452 Distillation Policy Optimization v2/v1：142 个表行不变，但 v2 删去了 v1 的实际不可比说明：MuJoCo 主对照为 v3 环境，OpenAI Baselines PPO 用 v2，作者称实现未在 v3 学成。证据声明变窄而原结果未变，是应单独复核的影响性修订（仅报告，不把缺段解释成 PPO 已重跑）。v3 的撤回不套到该日的 v2。
- #443 Shortcut Fine-Tuning v2/v1：v2 §4.1 把偏导零项的论证从泛称 envelope theorem 改成明确指出关于最优 critic 选择器的项，仍依赖原最优 critic 及相应正则性；不能据此消除实践中代理偏差。§6.2 标成 gradient clipping、添加采样数量与数据说明，但 toy Wasserstein/FID 的核心受测行没有新增胜例；新版代码仓地址不等新增改进。送独立裁此更版是否只记证据口径，不当新 sampler。
- #397 Score-based Bounds v2/v1：v1 已有三类平滑假设下的 score 路径论证；v2 的实际增量包括 §2.2 组合界及带截断的纯 Wasserstein 路径。摘要的大 O 不当成 Theorem 2 的条件无关结论；显式保 early-stop 拟合的是平滑后分布、KL 的方向、误差度量及有限二阶矩与 score 估计误差分开。

## 首公开反证定点

- #116 PEX 已在 [ICLR 匿名送审原版 §4](https://openreview.net/references/pdf?id=4h60jNYT9y#page=4) 提出同一机制（冻结离线策略、可学习的在线候选、按 critic 抽样选择）。[ICLR 具名接收稿 §4](https://openreview.net/references/pdf?id=TkUAzw6Tmi#page=4)和 arXiv v1 的核心相同。[官方公开规则](https://iclr.cc/Conferences/2023/CallForPapers)将讨论、公开审稿及决定后去匿名与论文公开分开，[实际官方日程](https://iclr.cc/Conferences/2023/Dates)给出审稿公开 2022-11-05 01:00Z、决定 2023-01-21 02:00Z。规则和赛程不冒称单件精确发布时间，旧精确 CDX 传输失败、论坛挑战未绕过；在确有同核心旧稿且无具名新证据的情况下不把 arXiv 上榜当全球首发。若拿到具公开戳的单篇原稿或能指出会议稿与本窗精确版实质差，才重开本项，不改 arXiv 公告日期。
- #102 HAHT 已在 [ACL Anthology 的 2022 年 12 月 Findings 原卷](https://aclanthology.org/2022.findings-emnlp.247/) 出版；回读 [原稿 §3.3/Eq.4–7](https://aclanthology.org/2022.findings-emnlp.247.pdf#page=4) 与 arXiv v1，历史状态池化、双词表和逐 token 切换均已具备。这是同机制再归档，不把它列作首次公开，也不另开 2022 工作。
- #242 Single Model/Lipschitz：同作者及同标题已有 [NeurIPS Deep RL 官方工作坊 2022-12-09 报告](https://sites.google.com/view/deep-rl-workshop-neurips-2022) 并有可索引的[同核心工作坊稿](https://openreview.net/pdf?id=61XcDdGZclp#page=1)，该供稿平台当前直达正文有访问限制，不绕过。早期匿名审稿版本的正文也说明同一个 Bellman 差的论证，不能把冻结日单模型正则化当首发；未确认当日具名新增的对照，只有取得可比较的早期正文或能核证在本窗首度发布的重要对照才定点重开。作者现行项目页只能反查所指的实验机制，不能充当 2022 的页时间戳。
