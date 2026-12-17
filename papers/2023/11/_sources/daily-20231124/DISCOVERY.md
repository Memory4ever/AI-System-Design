# 2023-11-24 Daily｜来源发现与首批准入校准

- 来源窗：北京时间 2023-11-23，UTC [11-22 16:00, 11-23 16:00)。单独加载本日入口，开工时无当日报告或停点。
- [CDX 精确原榜索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231123&to=20231123&output=json&filter=statuscode%3A200&limit=15) 返回同日多个 200。[05:12:22Z 同期原榜](https://web.archive.org/web/20231123051222id_/https://arxiv.org/list/cs/new) HTTP 200、1,166,804 字节、SHA-256 `0562ef8e4959725d3b953020b8b7de572be3db7e42312ba5d719f87a89af5ab2`，html 闭合。榜头 Tue Nov 21–Wed Nov 22 来稿、Thu Nov 23 公告，按 [EST 公告钟](https://info.arxiv.org/help/availability.html) 对应 Wed 20:00 EST → Thu 09:00 BJT，不和稍后感恩节的名义晚间档混淆。#1–332 New，#333–392 Cross-list，#393–567 Replacements，#567=2311.12764。
- 对全部标题字段按语言基础模型、视觉多模态/生成/世界模型、GPU/量化/调度、后训练/稀疏适配、Agent/检索等同义词初步收窄。前 8 项精确题摘已读；其他语义筛选、分类补检与逐版本审阅未完成。

## 首批拟入｜完整精确题摘

| 榜位与原件 | 约束 → 设计变化与待校准证据 |
| --- | --- |
| #56 [LEO](https://arxiv.org/abs/2311.12871v1) | 三维感知与实际动作需要跨模态可消费接口；以先空间对齐再 vision-language-action instruction tuning 的共享模型做多任务消融 → 查两阶段各自影响与仿真/实物执行场景，不用多任务分数证明通用具身或安全。 |
| #73 [Diffusion-DPO](https://arxiv.org/abs/2311.12908v1) | 扩散模型不像语言模型直接取得样本对数似然；用 ELBO 路径给成对偏好一个可训练对照 → 核替代似然、参考 denoiser 和训练条件，分开人类比较与 AI 偏好代理。 |
| #84 [PRAG](https://arxiv.org/abs/2311.12955v1) | 语义检索同时暴露查询和库内容的风险；用 MPC 支撑精确/近似选择并改变通信结构 → 只作防御性审阅，核串谋、访问模式、结果释放与近似召回边界，不复述攻击路线、不称绝对隐私。 |
| #139 [Diffusion Dataset Limitation](https://arxiv.org/abs/2311.13090v1) | 生成逼真或从真实样本重建不足以保证分类监督覆盖；改变重建起点扰动量，测试分布外围的丢失 → 核对真实、合成、重建及同预算训练，保留数据覆盖的负结果，不泛化为合成数据均无效。 |
| #177 [ComPEFT](https://arxiv.org/abs/2311.13171v1) | 参数高效不自然等于可通信或可组合的低成本产物；对微调残差稀疏和三值编码 → 分开 wire/storage、还原和推理，核同 base、baseline、选参和组合失效。 |
| #202 [D3PO](https://arxiv.org/abs/2311.13231v1) | 直接在去噪轨迹跑偏好存在状态和显存约束；作者尝试分步的隐式奖励目标 → 与 Diffusion-DPO 同窗但机制/数据不同，不合并分数；精确比较 v1 与 11-23 提交的 v2 是否实质/真正同窗。 |
| #205 [Calibration and Alignment](https://arxiv.org/abs/2311.13240v1) | 成绩与置信度可靠性可能方向不同；跨预训练和后训练分阶段、按生成/事实/理解对照 → 核评分口径与阶段混杂；如果正文只有规模罗列再校准，不据摘要判结果。 |
| #226 [Hyft](https://arxiv.org/abs/2311.13290v1) | Softmax 特定非线性步骤的数值需求不同；中间值使用混合数值表示以降低硬件代价 → 核 ASIC/FPGA/实现工艺和算子对照、模型误差，不把作者局部 15/20 倍当端到端。 |

## 代表排除、机构与修订恢复点

- #59 医疗使用领域综述、#130 医疗/行为领域应用，保留范围排除；#49/#75/#93/#113/#253/#280 与 #382 等危险条目只核范围和非操作性防御信号，不收攻击、双用途细节、参数、样例。#147 White-Box Transformers、#53 TorchSparse++、#304 LM-Cocktail、#309 ADriver-I 和 #315 WildFusion 仍待完整题摘与贡献校准，非排除。
- 具名修订 #445 ProlificDreamer、#503 FreshLLMs、#511 recurrent LM、#529 JARVIS-1、#538 Agent-Driver、#544 Orca 2。原榜只证替换事件，下一步定位本次精确子版本，逐项核影响判断的差异。
- [DeepMind 出版页](https://deepmind.google/research/publications/34920/) 标 Nov 23 并链到 [2311.14125](https://arxiv.org/abs/2311.14125)。英语页未给日期时区，所链 v1 的 11-23T17:46:30Z **提交**折合 BJT 11-24 01:46:30，且不在本窗 CS 原榜。缺该机构同时提供当窗可读正文或同期官方发布的证据，不由现行目录日期确认本窗首公开；如取得原件只重开此家族。只核防御性理念与理论边界。
- [Qwen-Audio 官方时间线](https://github.com/QwenLM/Qwen-Audio#news-and-updates) 标 11-15 论文、11-30 权重，不能把两种事件归本窗；其他 Qwen 官方目录未闭。[OpenAI 发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 11 月语音更新只找到 11-21 日期，23 日社区问答/未披露研究传闻不作原始证据。其余机构历史入口尚待实查，腾讯混元不恢复。
- 窗外定点纠错：[飞书官方发布演讲](https://www.feishu.cn/content/wechat_post_6515) 写明 11-22 北京活动，而第三方 Nov 23 刊发不能移动家族归属。只给 11-23 日报留恢复线索；不进入本日报候选。

**停点：** 8 项已具备首批独立准入材料，未签发。继续具体题摘、指定修订与机构历史正文；完整 CS 原榜不重抓。

## 第二批题摘、具名筛选与恢复

- #53 [TorchSparse++](https://arxiv.org/abs/2311.12862v1)：完整题摘的稀疏卷积数据流与 A100 对照均已见于 [MIT 的 MICRO 正式版](https://dspace.mit.edu/entities/publication/98e23b9d-873d-4995-9e18-6c30a39e7595)，原版发行日 10-28，项目 README 确认当时也已开放源码。11-23 是 arXiv 入档，未见标题/题摘主张新增；不当作本窗首发。需要新差异证据才重开。
- #147 [CRATE 扩展论文](https://arxiv.org/abs/2311.13110v1) 拟窄准入：同团队 [2306.01129](https://arxiv.org/abs/2306.01129) 早已有稀疏率压缩、交替 Attention/MLP 架构和 ImageNet 验证；本窗只拟收由去噪/压缩联系导出的反向解码条件，及可比的文本/预测实验新证据。先核现版具体条件/规模后定位 owner，不重报架构首发。
- #304 [LM-Cocktail](https://arxiv.org/abs/2311.13534v1) 拟窄准入：已知参数加权并不是新算法；定点检验原基座与领域适配参数混合能否在固定验证人口缓和专域/通用冲突，以及评估是否复用选权数据。需要与线性参数插值的真实对照而非只看聚合均值。
- #309 [ADriver-I](https://arxiv.org/abs/2311.13549v1) 拟窄准入：图像观测/控制配对的预测路径改变未来观测为下一控制的输入；只核有限物理模拟/开放环误差，不能将重复生成自然语言描述外推为无限稳定 rollout 或实际驾驶安全。
- #315 [WildFusion](https://arxiv.org/abs/2311.13570v1) 拟入：从公共 canonical space 改为按观测视点建立三维感知 latent，核单目深度先验、几何质量和覆盖的代价，不能把无直接三维标注说成无几何监督。
- [精确版本](./REVISIONS.md)：FreshLLMs、RNN 理论与 ProlificDreamer 三项拟入当窗修订；Agent-Driver、Orca 2 已定点非实质。JARVIS-1 已实际渲染 v2 retrieval 图及 v1/v2 memory-size 图，发现铁镐消融两根柱的数值改变；具体停止/重开条件见版本文件，不取后版。
- Seed 本窗 [API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 用 `x-tt-locale: US` 实取 11/12，按 `[1700668800000,1700755200000)`（BJT 11-23）筛无目录日期；计数差额须有可识别数据或解释才重开。第 2 类当代返回不证明历史全量。DeepMind Debate 则用同期假日时钟及 [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2311.14125) `arxiv.content/findable` 的注册上界 11-27T02:51:48Z，排除该 arXiv 正文归本窗；只有可证当时机构另行发表的原件才可重开，现目录日期不能替代。

## 机构实际停止范围与代码变更

- **OpenAI：** [11-22 14:54:24Z](https://web.archive.org/web/20231122145424id_/https://openai.com/research) 和 [11-23 16:45:26Z](https://web.archive.org/web/20231123164526id_/https://openai.com/research) 分别在窗界两侧。两个回放均为 HTTP 200，后一份解 gzip 后与前一份同为 331,354 字节、SHA-256 `f86c2c1f627dc9576c8cd2228ffe6c3de7b5a28e82fd539d63b527746812fb07`。可见的研究索引没有新增，但它只显示若干研究入口及客户端数据路径，不能证明全部分页或独立发布。产品语音变更此前已宣布，传闻不是未披露模型的原始证据。
- **Anthropic：** [11-23 03:26:42Z 的 Research 原页](https://web.archive.org/web/20231123032642id_/https://www.anthropic.com/research) 解 gzip 后为 82,154 字节，首三篇可见卡片日期 10-24、10-23、10-17，此后向更早日期停止，未见当窗条目。[官方新闻索引](https://www.anthropic.com/news?subjects=alignment)的相邻产品发文为 Claude 2.1（11-21）与长文档提示实践（12-06）；[Claude 2.1 model card](https://www-cdn.anthropic.com/files/4zrzovbb/website/5c49cc247484cecf107c699baf29250302e5da70.pdf)也自标 11-21 更新。旧研究页抓到窗内一点，不证明此后任何未保存页面。
- **Meta：** [11-22 00:52:40Z 官网研究存档](https://web.archive.org/web/20231122005240id_/https://ai.meta.com/research/) HTTP 200、242,659 字节，为窗前研究导航，不能恢复当窗 dated publications。[Emu Video/Edit](https://ai.meta.com/blog/emu-text-to-video-generation-image-editing-research/)及 [Seamless 附许可](https://ai.meta.com/resources/models-and-libraries/seamless-license/)分别标 11-16 与 11-30；两项相邻家族不计本窗。
- **Google Research：** [同月论文目录 JSON](https://web.archive.org/web/20231128054533id_/https://research.google/static/data/publications-7bc6baf2a08de25e4dfecca1a8af3ac918c8225faec85810cb9c7375959c8e1d.json)，实际解析 15,115 条、年份 2023 有 522 条；对该年份用 `Debate|Attention|Memory|Diffusion|Language Model|Video|Transformer|Inference` 限缩为 72 条，只用作刊物发现。字段 `year`、标题、venue/作者和链接，没有逐日发布时间，[11 月官方博客](https://research.google/blog/2023/11/)没有 11-23 条目。恢复需可在当窗筛日的官方出版目录或具体论文的首公开原件。Debate 仍按上述单独恢复条件。
- **百度：** [千帆 2023 年 11 月更新原表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) HTTP 200、1,357,766 字节，在该月表 `11月24日` 两组后直接是 `11月21日` 各组。11-23 无行只适用于此表；未来只补查可核到本窗的文心技术博客或官方具体文章，不能将相邻 SDK 上传、AppBuilder 预置或接口文档当该日新模型。
- **DeepSeek-Coder：** [日窗提交查询](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-11-22T16:00:00Z&until=2023-11-23T15:59:59Z)五条、合并两项。[#45](https://github.com/deepseek-ai/DeepSeek-Coder/pull/45/files)（`74be1f7a86`）只更新 README，但提示 ByteLevel-BPE 预切分不是由 GGUF 格式转换自动保留；底层 [llama.cpp #4070](https://github.com/ggml-org/llama.cpp/pull/4070) 原 PR 与可读测试提案已于 11-14 公开，不能把 11-23 README 刷新登记为底层新实现或合并。[#46](https://github.com/deepseek-ai/DeepSeek-Coder/pull/46/files)（`0504740537`）新增 MBPP instruct 评价脚本：给模型聊天模板、三示例、500 道题和确定性解码，生成结果沿用同仓功能测试；读取脚本而未执行生成代码，不由新增入口推出 base 和 instruct 评分可互比、模型权重变化或新对照结论。两项为代表/高信号排除。
- **ChatGLM3：** [当窗主支](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2023-11-22T16:00:00Z&until=2023-11-23T15:59:59Z)14 条、合并 #417/#421/#422/#430。[#417](https://github.com/zai-org/ChatGLM3/pull/417/files) 是高信号排除：非流式 response 路径加入去首换行和 `strip()`，流式分支已经提前返回，不能把这个样例修补称全路径保留输出文本，且不是服务新语义承诺；按单样例兼容修正排除，独立复核查双路径范围。[#422](https://github.com/zai-org/ChatGLM3/pull/422/files)三份 README 的更新非算法。[#430](https://github.com/zai-org/ChatGLM3/pull/430/files)增加提示 cookbook notebook，无模型权重/训练目标变更，不用若干示例保证固定输出。[#421](https://github.com/zai-org/ChatGLM3/pull/421/files) 拟入，第一父 `0ae05196fd97ad85089a6b554805dd9ec570d18f` 对合并确版 `94a67a8543c55dc5324d29ae42096fa5b24ebb40`：AST 在活动调用发现原版 `[(157, ['resume_from_checkpoint'])]`、子版 `[(160, [])]`，两份 trainer 均无 train override。续点、反证和仅报告判断已入 §4，需独立校准 #417/#421。

## 第三批题摘与取证边界

再读原榜标题主题切片的完整摘要。以下拟准入不是已完成候选；先核准入与具名反侧，再给具体证据或定点改判。

| 榜位与原件 | 筛选及待核问题 |
| --- | --- |
| #77 [SPOT!](https://arxiv.org/abs/2311.12919v1) | 拟入：视频—文本粗标签无法证明事件级事实敏感性。评估在同视频下改一组受控事件字段，既查错误也用作 hard negatives；需区分语言不自然和视觉落地、训练评估是否共用模式。 |
| #104 [Transformer 组合外推](https://arxiv.org/abs/2311.12997v1) | 拟入：预设函数组合训练分别控制组合深度、训练组合分布及显式中间输出；不把合成函数泛化当现实 CoT 推理定律，需核监督 token/预算差异。 |
| #125 [MultiAPI](https://arxiv.org/abs/2311.13053v1) | 拟窄准入仅核新增上下文降低工具选择/参数质量的反侧；235 API、2,038 prompts 是数据规模，不是贡献本身。核 ChatGPT 构造、是否实际消费媒体、各错误分母和基线。 |
| #132 [FusionFrames](https://arxiv.org/abs/2311.13073v1) | 拟入同管线的时间块 vs 时间层及插帧预算取舍，把 keyframe/插帧与表观全管线排名分开；先核实际视频长度、训练阶段、采样成本和项目早稿。 |
| #143 [注意力拓扑 OOD](https://arxiv.org/abs/2311.13102v1) | 拟窄准入：BERT attention 拓扑特征相对 CLS 在远分布反而更好、近分布退化。只核同模型/基准和退化曲线，不推 OOD 判准通用；局部反例不因幅度或结论为负排除。 |
| #159 [LIMIT](https://arxiv.org/abs/2311.13133v1) | 拟入：用 MPT 7B/30B 将指令数据量及配比和两套评价口径分开；1k–6k 是所测区间而非一般样本量上界。核比较时训练步数、重复数据和裁判偏置。 |
| #210 [CoachLM](https://arxiv.org/abs/2311.13246v1) | 拟入：已有低质量样本可编辑而不只是过滤，需核人工编辑的监督成本、相同下游预算、测试是否见过修订器及 40K 企业使用的指标真实分母。 |
| #256 [LLM Policy Teacher](https://arxiv.org/abs/2311.13373v1) | 拟窄准入：在线动作转交较小本地策略后，继续用环境反馈；需核等环境步数、教师调用额外成本、MiniGrid 三环境是否同质，不能推开放世界安全。 |
| #260 [Confidant](https://arxiv.org/abs/2311.13381v1) | 入选作者证据见 §4：跨终端分片与单设备内 CPU/GPU head 调度分开。摘要写 inference，但 §4 Fig.7 与正文把 8.03× 的最大值归于受限训练批次相对一台手机，2.09× 才是相对三设备单后端流水线；不外推推理、整次训练或收敛。 |
| #276 [PG-Video-LLaVA](https://arxiv.org/abs/2311.13435v1) | 拟窄准入：用可跟踪分割接口把语言输出和时空对象证据对齐，音频为转写输入而非原生音频编码；不与 [Video-LLaVA](https://arxiv.org/abs/2311.10122) 按共用名字去重。核 tracker 对照及私有/开源裁判分歧。 |
| #296 [Bitformer](https://arxiv.org/abs/2311.13502v1) | 拟核：分清用时间步/位表示替代高精乘法的复杂度与整个模型的质量和端到端实测；若没有等质量任何工作负载或实质设计边界，不采绝对加速。 |
| #298 [Naturalness of Attention](https://arxiv.org/abs/2311.13508v1) | 拟窄准入：在同 CodeBERT 加入 value 变换范数改变层/语言对语法结构的解释；只作表征代理纠偏，不把 Java/Python 相关性当模型因果。 |
| #322 [扩散收敛界](https://arxiv.org/abs/2311.13584v1) | 拟核理论边界：强对数凹、Lipschitz score 类及 Gaussian 示例，区分逼近/优化/采样误差改善，不能用在真实多模态长尾训练。只在可辨新界及其约束确实改变解释时留。 |
| #21/#27/#33 | 完整摘要已读。按项目增量暂排：视频对话范围内堆叠局部/全局场景图与 pointer、Twitch 对话数据扩充、HPC 领域问答 SFT；不把任务结果或名称推广到通用多模态/运行时机制。#21 抽核有无归因对照可扩到主线，不判为全量无贡献。 |
| #155/#164/#173 | 完整摘要已读。分别为 PEFT 议题清单、以两个项目映射既有 Agent patterns 验证覆盖、跨模态模型及资料综述，无被验证的新适配、执行可靠性或设计反证；代表排除。 |

Replacement 下一批定点：#442 [Active Learning for ICL v2](https://arxiv.org/abs/2305.14264v2)、#462 [DNA-TEQ v2](https://arxiv.org/abs/2306.16430v2)、#479 [BLIVA v2](https://arxiv.org/abs/2308.09936v2)、#563 [ICL minima v2](https://arxiv.org/abs/2311.12538v2) 的公告位已识别。当前版本摘要不能代表当窗增量；先比前版的实验表和相应方法/局限，未核不排除也不改判。#443、#542 同为题目相关替换位，先确认确切替换版本与是否涉及新验证。#331 的完整摘要及核心机制尚待。

## 系统与多模态补检停止点

- 原榜按条目主体及交叉 subject 字段确认十二类均出现：AI 154、AR 4、CL 52、CV 171、DC 24、IR 11、LG 215、MA 3、OS 1、PF 3、PL 2、RO 30。这些类别计数可重叠，不是家族数。主题二次扫描沿 `pipeline / parallel / profiling / scheduling / memory / cache / compiler / quantization / acceleration / prompt / embodied` 及后训练、排序、视频的同义标题，到 #567；逐项查入选/高信号，不通读无关领域。第三批中的全部列举拟入置于正文，并补入 #331 DINOv；#442/#443/#462/#479/#542/#563 已据精确父子版校对，结果以[版本记录](./REVISIONS.md#第二组精确父子复查)为准。原停点保留为历史，不表示这些仍未开始。
- #320 [PaSS v1](https://arxiv.org/html/2311.13581v1) 全题摘和正文 §§2–3 实读，按原榜 11-23 公告，另找作者同家族 [ENLSP workshop 稿](https://neurips2023-enlsp.github.io/papers/paper_83.pdf)，不以会务年份或 arXiv 提交字段代替原榜。不把同模型两次前向写为一次；算法 1 的位置与提交歧义及“保证不慢”须独立核，见 §4。没有可复查作者实现，不主张已证明出版算法实际分布或端到端速度。
- #325 [User-guided Page Merging](https://arxiv.org/pdf/2311.13588v1) 实读 §VI-C/D、图 5–6：只对温态同函数实例下的整机内存证据窄准入，区分每容器 PSS 和系统统计、AlexNet 与 ResNet、样本外估计容器容量与真并发；不收高风险攻击细节或跨租户保证。
- #147 [CRATE](https://arxiv.org/pdf/2311.13110v1) 实取 124 页，另外实取[六月 33 页](https://arxiv.org/pdf/2306.01129v1)与[八月 22 页](https://arxiv.org/pdf/2308.16271v1)。当前官方 arXiv v1 自引的 [OpenReview 前稿](https://openreview.net/forum?id=PvyOYleymy)正文/接口有验证拦截，不能断为 Nov 23 首有解码；已知图像架构和分割不重报。只纳当窗扩展文本实验，解码部分需早期正文与公开时间才重开。
- #307 [LLN Attention](https://arxiv.org/pdf/2311.13541v1) 先隔离日期：原榜确定本次 arXiv 公告，v1 已称 ICLR 在审且有同核心 [OpenReview 家族](https://openreview.net/forum?id=5nM2AHzqUj)；其早版论坛/API 未得有日期原件，后来的 [正式论文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b57939005a3cbe40f49b66a0efd6fc8c-Abstract-Conference.html)不能作为首公开。v1 对照表已读：A100 40GB、RoBERTa-base batch 1，LLN/LLN+Diag 与 softmax 的 GLUE 均分分别 85.4/86.9/87.0，短序列并不更快；只为恢复留证，现不进入候选或 Books，也不借其它日覆盖。取得早期公开提交/版本和日期原件，才能分清首次公开或当窗实质增量。
- #65 [Synchronized Multi-View Diffusion](https://arxiv.org/pdf/2311.12891v1) 已实际恢复完整 PDF（27,892,370 字节），作者证据见 §4；#162 [Diffusion360](https://arxiv.org/pdf/2311.13141v1) 读 §1–4：在固定 360 投影两阶段做循环拼接，但新技术报告仅给该场景分阶段展示，未隔离对同期周期边界方案的机制改进，以及单图条件模型未发布；不把视觉示例当广义几何连续性证据，当前按窄场景变体排除。#199 [NeutronOrch](https://arxiv.org/pdf/2311.13225v1) 核完整题摘和 CPU/GPU 层间切分；确认变更依赖采样 GNN 训练的热点顶点与时效边界，不移植成基础模型或 LLM 训练结论，记录为相邻系统代表排除。#318 [COAT](https://arxiv.org/pdf/2311.13577v1) 的对象条件问答以静态符号属性及标注人偏好为准，不验证 Agent 在环境反馈下的执行机制，按范围排除。
