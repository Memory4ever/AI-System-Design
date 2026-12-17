# 2023-12-20｜作者首批准入

BJT 来源日 2023-12-19，UTC `[2023-12-18T16:00Z,2023-12-19T16:00Z)`。检查时间 2026-12-09 22:11～22:20 +08:00；本日独立核项目入口及空停点。

- [CDX exact](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231219&to=20231219&output=json&filter=statuscode%3A200) 99 条；[04:53:54Z](https://web.archive.org/web/20231219045354id_/https://arxiv.org/list/cs/new) 及 curl 重试 [15:52:25Z](https://web.archive.org/web/20231219155225id_/https://arxiv.org/list/cs/new) 真榜，逐项序号及 ID 相等；Tue 19 Dec，1–1154：New 1–671、Cross 672–741、Replace 742–1154。中间部分 urllib 重放 EOF，不等于官方源不可达。只以 12 类主题切片处理，宽榜不全审。
- [同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)周一 20:00 EST = 12-19 01:00Z；[DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-12-19%20TO%202023-12-19%5D&page%5Bsize%5D=1000) 1,430 个全学科登记（第一页 1,000，第二页 430）。阳性 [Cascade DOI](https://api.datacite.org/dois/10.48550/arxiv.2312.11462) v1 12-18 18:59:46Z、findable 登记 12-19 06:27:01Z，双界同日。相反，N31 Look Before You Leap v1 12-13 18:36:43Z、[登记](https://api.datacite.org/dois/10.48550/arxiv.2312.10091) 12-19 05:53:41Z 横跨数日，依 Tue 新榜确认 arXiv 公告；不能用等注册日的偷换推断。替换版本依榜+父子原稿。

| 精确来源 | 初筛；设计取舍与证据边界 |
| --- | --- |
| N31 [Look Before You Leap v1](https://arxiv.org/abs/2312.10091v1) | 拟入 2+2+2=6，Ch5；对请求分解与后层检索做干预，不等于每个模型都用同一电路。只审 normal retrieval 分解及局部干预证据，不访问、提取或复现攻击细节。 |
| N70 [UINav v1](https://arxiv.org/abs/2312.10170v1) | 拟入 2+2+2=6，Ch81。宏动作约束和失败 referee 帮采示教做轻量 UI 执行器；按每任务示例数与跨 UI 变化的实际成功分母核证，不能只引用演示。 |
| N155 [ProTIP v1](https://arxiv.org/abs/2312.10332v1) | 拟入 2+2+2=6，Ch78。隐式逐步工具检索避免给动态工具库预划原子子任务；拆 ToolBench 检索 recall、计划工具准确和真正执行成功，不把前两项代后者。 |
| N163 [Opara v1](https://arxiv.org/abs/2312.10351v1) | 拟入 2+2+3=7，Ch49。DAG 可并行不等收益；操作者资源类型及干扰影响发射顺序，核 CUDA Graph/stream、工作负载与硬件对照；不是请求级 scheduler。 |
| N368 [Instruction Mixture v1](https://arxiv.org/abs/2312.10793v1) | 拟入 2+1+2=5，Ch29。核 NLP、代码与对话 mixture 的跨能力失配，而不是指令越多越好；需要 T 表中的份额、训练预算、模型与测试口径。 |
| N532 [Linear Attention via Orthogonal Memory v1](https://arxiv.org/abs/2312.11135v1) | 拟入 2+2+3=7，Ch22。固定大小压缩状态与局部保真/位置外推拆分；核记忆维数、状态更新与长窗指标，128K 不等任意长历史精确寻址。 |
| N570 [MAC-SQL v1](https://arxiv.org/abs/2312.11242v1) | 近邻待定；Selector/Decomposer/Refiner 既有分工名不能作贡献，只需补哪个 schema 压缩或执行反馈机制在明确的失败类型上有受控差额。 |
| N623 [NoMIRACL v1](https://arxiv.org/abs/2312.11361v1) | 拟入 2+2+3=7，Ch76。独立测没有相关证据时乱答和存在证据时误拒，两分母受 18 语言评价边界约束；不把语言聚合外推防御能力。 |
| N655 [LayerNorm Tuning v1](https://arxiv.org/abs/2312.11420v1) | 拟入 2+2+2=6，Ch29。模态适配可只改 attention 的 LN 参量；与同基座/数据 LoRA、全参数对照资源和质量，不从训练参数数目代总时延。 |
| N670 [Cascade Speculative Drafting v1](https://arxiv.org/abs/2312.11462v1) | 拟入 2+2+3=7，Ch48。改变 draft 本身的逐 token 费用（纵向）和逐位置算量（横向）；要分布等价条件、acceptance/验证及硬件 baseline，局部最大速度不是线上保证。 |
| N470 [RAG Survey v1](https://arxiv.org/abs/2312.10997v1)；N110 [MARL Survey v1](https://arxiv.org/abs/2312.10256v1) | 代表贡献排除。两者组织已知阶段、方法和研究方向；未见可验证新增可靠性机制或比较纠错。RAG 与主题相关也不能因知名综述而入选。 |
| N228 [RIGHT v1](https://arxiv.org/abs/2312.10466v1)；R1074 [Wargame AI](https://arxiv.org/abs/2312.01090) | 前者主题是社交 hashtag 推荐，非已有证据支撑的 RAG 生命周期增量，近邻仅核题摘；后者仅记录范围边界，不进入真实攻击或武器规划细节。 |

机构定点：[DeepMind 12-19 Equivariant MuZero](https://deepmind.google/research/publications/26234/) 为目录，核心机制 [2302.04798 v1](https://arxiv.org/abs/2302.04798v1) 早已公开，只查有无当日实质新增。12-15 批已出现 PolyGRAD 和 ZeroQuant v1；本日分别 R1122/R1125 只比较精确父子版本，不重新计 v1。R1152 LoRAMoE 尚需比 v1 的具体差额。同日其余主题切片、重要修订以及机构目录仍未闭合。

追加拟入：表外 [PowerInfer：IPADS 2023-12-19 原稿](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf) 与 [作者仓公开发行记录](https://github.com/Tiiny-AI/PowerInfer#news) 同指 12-19，原稿首页脚注明确早版身份，不用 arXiv [2312.12456](https://arxiv.org/abs/2312.12456v1) 的 12-16 提交时钟或后日公告替代。2+3+2=7，Ch54。GPU 无法放完整权重时，用可预测跨样本的 hot 激活与动态 cold 访问拆 CPU/GPU 路径；核激活稀疏模型、CPU 回退、显存和显卡基线的量化与任务质量是否配平。初筛依据同期作者原件；只有该版数字可用，后来的 arXiv 和 SOSP 版不倒填。已通知另一作者不重算后日 arXiv 上架的同一机制。

追加拟入：OpenAI Preparedness Framework Beta，只审高层发布治理。找回 [OpenAI 原发布](https://twitter.com/OpenAI/status/1736809603311280489)；同文嵌引附有指向官方原框架的短链；该公开事件 ID 对应 `2023-12-18T18:04:12.448Z`，早约四分钟的 [同源正文同期见证](https://www.axios.com/2023/12/18/openai-ai-safety-risk-catastrophic-preparedness)也在窗内。精确 [PDF 回放](https://web.archive.org/web/20231218195930id_/https://cdn.openai.com/openai-preparedness-framework-beta.pdf)实取 HTTP 200、27,448,530 B、27 页；[exact CDX](https://web.archive.org/cdx/search/cdx?url=cdn.openai.com%2Fopenai-preparedness-framework-beta.pdf&matchType=exact&from=20231218&to=20231219&output=json&filter=statuscode%3A200)首条 19:59:30Z，后三条同 digest。各时钟均是 BJT 12-19，封面美方 12-18 不拿作 BJT 日。拟取 Ch66、2+2+2=6；发布和后续开发使用不同门槛、正式评估保留决策链；原文是声明的治理约束，不证明实施或有效性。回避风险复现及双用细节。若发现 16:00Z 前同版公开，只重开日期归属。

机构归属修正：[Google Research VideoPoet](https://research.google/blog/videopoet-a-large-language-model-for-zero-shot-video-generation/)是作者技术正文。现行迁移页只保 12-19 标签；[原 Blogger 23:57:08Z 回放](https://web.archive.org/web/20231219235708id_/https://blog.research.google/2023/12/videopoet-large-language-model-for-zero.html) HTTP 200，gzip 解码后 339,303 字符，标题为原技术博客，署名旁 `time datetime='2023-12-19T13:08:00-08:00'`，即 UTC 21:08、BJT 12-20 05:08，明确博客发布不属本窗。[原项目页 23:30:48Z 回放](https://web.archive.org/web/20231219233048id_/https://sites.research.google/videopoet/) HTTP 200、82,456 字符、标题同项目；最早 CDX 23:30:48Z 未见文章时间字段。[同期报道](https://www.maginative.com/article/google-ai-unveils-videopoet-a-zero-shot-video-generation-large-language-model/)元数据 20:15Z 比博客早、[同项目公开链接](https://hacker-news.firebaseio.com/v0/item/38702141.json) 21:47:57Z，但都属下一 BJT 日，不能从博客时间反推所有渠道的全球首发。只有精确同核心项目/原稿在 16:00Z 前已有公开的正证才重开本窗；后日 arXiv/年度汇编不重计。

### 二次补批：重要修订与智谱官方日切

- R1122 [PolyGRAD v1](https://arxiv.org/pdf/2312.08533v1)→[v2](https://arxiv.org/pdf/2312.08533v2)（22→23 页）：摘要、开篇与叙述收窄了误差宣传，明确中程不能笼统算胜过 autoregressive diffusion，短程只报可比及成本；RL 数据限 MuJoCo。待校准是否作为修正，不重计重评分，续核 §5 同对照表/曲线与附录是否改了实验而不只是措辞。影响 12-16 Ch25 的原版边界，应记录反侧。
- R1125 [ZeroQuant 4+2 v1](https://arxiv.org/pdf/2312.08583v1)→[v2](https://arxiv.org/pdf/2312.08583v2)（均 17 页）：图/正文新增 FP5=E3M1、FP6=E3M2 标签和定义；删除了把 Tables 5/6 一般化的 FP6/CGQ 与 FP5 精度措辞，另有 activation token 文字精简。拟作为重要修订独立校准，核 Tables 5/6 分项变化及是否只做保守改写；保 exact-v1 和 v2 各自数字，不移日期不重复评分。
- R1152 [LoRAMoE v1](https://arxiv.org/pdf/2312.09979v1)→[v2](https://arxiv.org/pdf/2312.09979v2)（均 17 页）：标题和对冻结主干的引言整理已证，仍需核表 2 分项与附录是否仅排版，不能由 124 段文字差额判断机制变化。
- [ChatGLM3](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-12-18T16%3A00%3A00Z&until=2023-12-19T15%3A59%3A59Z)与 [CogVLM](https://github.com/zai-org/CogVLM/commits/main/?since=2023-12-18T16%3A00%3A00Z&until=2023-12-19T15%3A59%3A59Z)默认主支 HTTP 200、JSON `hasNextPage:false`。页面仍夹窗外值，逐 `committedDate` 转 BJT，余 6/12。ChatGLM3 [#617](https://github.com/zai-org/ChatGLM3/pull/617#event-11286271426) 08:21:19Z 和 [#620](https://github.com/zai-org/ChatGLM3/pull/620#event-11286832248) 09:11:45Z 的公共 merge 都在窗内。拟按一个局部兼容家族校准：[#617 子提交](https://github.com/zai-org/ChatGLM3/commit/f1852ec467b5f28f5fe1899c250f99e0f3b42733)恢复 `device_map="auto"` 加载路径及依赖，[#620 相关代码](https://github.com/zai-org/ChatGLM3/commit/9594024bc611f282b1dade21c09f32da3e4ee9d9)在主 CLI 移除并改用统一的 `.eval()`，不再显式为非 CUDA 走 `.float().to(DEVICE)`。这是放置与 dtype 的示例合约差额，不称 TP/PP、所有设备等价、GPU 加速或安全保证。CogVLM [e359876](https://github.com/zai-org/CogVLM/commit/e3598765f44d345d2eb7a503ce69aefb9db49e59)新增现有权重的纯文本 CLI/模板分支，其他具名提交为示例/文档/许可文本；不由许可标题推整体部署权限，也不称添加新模型能力。仅本日实际差分，不重计更早论文。

### 三次补批：限定主题和新稿

在同一 Tue 榜到第 1,154 项做主题浏览及以下具名近邻摘要。系统切片 cs.AR/DC/OS/PF/PL：GPU 发射、编译、放置/批、通信、稀疏化；cs.CL/LG/AI：指令与数据、蒸馏、上下文、可靠性；cs.CV/RO/IR/MA：视觉指令/动作生成、工具/检索、跨模态评估。只关闭已读的边界和回执命中，不把宽榜、榜条或旧版逐个深查。下列拟入须独立校准，已落稿十二项不重做。

| arXiv New 位 | 准入或限定 |
| --- | --- |
| N17 [Embodied agent planning auxiliaries v1](https://arxiv.org/abs/2312.10069v1) | 拟入 2+2+2=6，Ch26；冻结同视觉/状态表示，比较探索轨迹模仿与辅助目标的任务迁移。核等数据、维数、冻结后的两个任务和反侧，不能把观察推成探索一律足够。 |
| N42 [ICD-LM v1](https://arxiv.org/abs/2312.10104v1) | 拟入 2+2+2=6，Ch75；对视觉 ICL 同时选择和排序示范，评价目标模型的可迁移性和成本，不能把标注源模型给分等同独立泛化。 |
| N133 [Nuggets v1](https://arxiv.org/abs/2312.10302v1) | 拟入 2+2+2=6，Ch27/29 拟取唯一 owner；用 one-shot 示范对多锚任务 PPL 的变化筛 SFT 数据，需核 anchor 与目标泄漏、打分全费及同 token 训练比较，不采“1% 全面优胜”。 |
| N170 [SPT v1](https://arxiv.org/abs/2312.10365v1) | 拟入 2+2+3=7，Ch29；按训练 attention/FFN 瓶颈分别做稀疏注意力与 token→FFN 路由，聚类/PQ、索引、重排及稀疏 kernel 必须入账，核比较训练步/质量/显存而非推理，区别低秩/小参数训练。 |
| N246 [Paloma v1](https://arxiv.org/abs/2312.10523v1) | 拟入 2+2+2=6，Ch66，按域评估 PPL、tokenizer 与训练去污染合约；已见作者数据/模型卡存在早期工件，另核同核心解释的真正公开，不用卡的更新时间、论文提交或现行 546 域替原版摘要的 585。可入的是可比协议与按域反证，不是多一张榜。 |
| N322 [Silkie v1](https://arxiv.org/abs/2312.10665v1) | 拟入 2+2+2=6，Ch30；多源 LVLM 答案加多维反馈扩展视觉偏好，核生成器/评委同源、一轮 DPO 对照与工作量，不能把 GPT-4V 评分当视觉事实独立标签。现行项目展示后版，不倒填。 |
| N349 [Mixed Distillation v1](https://arxiv.org/abs/2312.10730v1) | 拟入 2+1+2=5，Ch29；混 Program/Chain 分别承接计算与解释，核混合量、推理执行器和多路采样预算；不把特定数学准确度推成全面超过教师。 |
| N391 [Adaptive Teacher–Student Collaboration v1](https://arxiv.org/abs/2312.10835v1) | 拟入 2+2+2=6，Ch24；不默认蒸馏学生样本都较差，选择性用教师修订；须区分 oracle 与实际 scorer 可达上界，两次成本、成对人评和错误回退。 |
| N639 [SCEdit v1](https://arxiv.org/abs/2312.11392v1) | 拟入 2+2+2=6，Ch24；调 U-Net skip 特征而非全 encoder，核梯度通路、各类控制条件和图像质量分项，不能从参数少推运行普遍快。 |
| N653 [PolyDiff v1](https://arxiv.org/abs/2312.11417v1) | 拟入 2+2+2=6，Ch23；对量化 triangle soup 直接离散扩散，核顶点一致/拓扑约束和隐式表示的不同比较条件，不能用 FID/JSD 保证可用 mesh。 |
| N109 [Catwalk](https://arxiv.org/abs/2312.10253v1)、N305 [Graft](https://arxiv.org/abs/2312.10636v1) | Catwalk 的同名错包已排，作者 [ai2-catwalk 0.2.2](https://pypi.org/project/ai2-catwalk/0.2.2/) 1 月已有正式产物；论文描述的多料比较还需当日具体方法增量才纳，不能写 12 月首个框架。Graft 有真实系统增量，现只证 Tue 实榜；[IEEE Crossref](https://api.crossref.org/works/10.1109/TPDS.2023.3340518)记录 12-07 `created`、正式刊期 2024-02，[作者 TPDS 精确同核心稿](https://fangmingliu.github.io/files/TPDS23-Graft.pdf)现可读却不能定站点公开。需具体 IEEE 早期访问上线日期和版本对照，暂不把出版商建档等同先公开。 |
| 抽核排除与继续 | N248 Metaplan 为既有 PDDL/机器人体系联调，未给基础模型/推理增量；N52 遥感森林 N139 乳腺任务只记录领域边界。N494 UniGen、N571 GraspLDM、N627 真实机器人迭代 RL、N660 Social Learning、N667 VolumeDiffusion 的可采用命题需再作有界区分；R878 FISEdit、R1011 Open X、R1013 ReMax、R1035 污染报告、R1037 ControlLLM、R1089 Structured KFAC 只检查精确修订差，不以原领域标题加候选。 |

### 终段补筛：五条主题近邻

早侧 [04:53:54Z 实榜](https://web.archive.org/web/20231219045354id_/https://arxiv.org/list/cs/new)本轮 HTTP 200、2,317,185 字节，重新解析 1,154 条并确认下列位置与身份；右缘本轮重放 429，不撤销前次已成功比对的两份原榜。归 BJT 12-19 看挂牌，精确 v1 提交日不当公告日。仅送下列具体命题校准，尚未在日报标审阅完成。

| 当窗位置与原件 | 拟采用命题与关键反侧 |
| --- | --- |
| N494 [UniGen v1](https://arxiv.org/html/2312.11036v1) | 拟 2+2+2=6，Ch76。共享 T5 编码器、各自检索/回答解码器；合成 Q/D connector 连接到 docid 与回答，迭代用已有回答/检索文档改善下一轮。T3 的 MS MARCO Base 移除 Q connector，R@1 38.75→36.14、BLEU-1 17.02→12.32；移除共享编码器的差额更小。不是同一解码器，不能从 BLEU 推论事实正确性。核生成器、训练解码和静态分库的成本，不从同参数的迭代结果断言每轮不付费。 |
| N571 [GraspLDM v1](https://arxiv.org/html/2312.11243v1) | 拟 2+1+2=5，Ch26，仅受限的合成到真实动作解码。比较在同类潜空间和 GraspClassifier 下换生成先验；v1 §IV-E/TII 的同夹具 16 物体 × 各 5 姿态，80% 对 76.25%，差 3 次成功，不取正文另报的百分比，也不移用后来双设备设置。静态分割、每姿态采候选、运动学和碰撞判断是整条链路的依赖；不称新末端执行器或任意遮挡已证。 |
| N627 [Mastering Stacking v1](https://arxiv.org/html/2312.11374v1) | 拟 2+1+2=5，Ch26，只取真实接触任务中「收集/学习」交替：先在线取广覆盖，离线搜架构，再部署收较高质量数据，最后用所有经验离线训练。与旧 RGB Stacking 的 sim-to-real 基准不同，不是新平台首发，也不与 12-19 Mava 的存储兼容示例混用。续核 §III、VI 的任务/采集和对照，不能从全组合结果为 replay 或某单一阶段赋因果，更非无真实交互。 |
| N660 [Social Learning v1](https://arxiv.org/html/2312.11441v1) | 拟 2+1+2=5，Ch66，仅合成示例或指导文字传递下的可测泄漏反侧：不更新接收者权重；§5/T7–8 在 LAMBADA/GSM8K 的合成 canary 中比较已注入项与 999 个未注入项的重建排序，跨 100 次重复可见首位事件。只采这种聚合、受控的隐私评价，不当成真实 PII 提取、形式化隐私或生产保证；T8 随机基线的表注与正文不一致（1/1000 单次，100 次预期 0.1），不重复引用表注。 |
| N667 [VolumeDiffusion v1](https://arxiv.org/html/2312.11459v1) | 拟 2+2+2=6，Ch24；§6.3–6.4/T4 把高分辨率体积从纯噪声采样的训练/推理差异，与低频混合和 beta 调度分开。5K 子集同 beta=.03 下低频混合让 R-Precision 50.7%→56.5%，但 beta=.02 下仅 11.3%→11.7%，低频不是充分条件。T5 的编码器 PSNR/LPIPS 与 T4 的文本条件不是同一目标；不拿 CLIP 量尺签 3D 几何、资产或吞吐保证。 |

### Meta 官方恢复：编码器工件，与旧论文分开

源站专题 [Seamless Nov 30 公告](https://ai.meta.com/blog/seamless-communication/)与 [原论文 §3.2.1](https://arxiv.org/abs/2312.05187v1)先于本窗，不重计语音翻译/流式机制。官方主支历史实得两个相邻活动：[PR #286 的公开 merge](https://github.com/facebookresearch/seamless_communication/pull/286#event-11281134737) `2023-12-18T20:10:18Z`（BJT 12-19 04:10），[精确提交](https://github.com/facebookresearch/seamless_communication/commit/85b3e0c1ec665092e52c9e38029e672f3366a7e4)第一次在此树新增 600M W2v-BERT 2.0 的组件级 checkpoint 指针、fairseq2 asset card 和独立 Conformer-Shaw builder/loader，UniTY 也按相容配置接入该 builder。拟作为可复用组件发布校准，不再评分旧架构。核 checkpoint key/layout 变换和具体 builder/loader 组合；原 repo 公开地址不等已下载、已跑、商用许可或支持所有 encoder。第二个提交 [#288](https://github.com/facebookresearch/seamless_communication/pull/288)页面时钟 UTC 12-19 22:04:59 为 BJT 12-20，HF Hub 卡/检查点是后窗事件，不搭入本日。官方许可页自身「Updated Dec 18」无时区，仅保与权重文档分离，不推许可效力变化或技术发布时间。
