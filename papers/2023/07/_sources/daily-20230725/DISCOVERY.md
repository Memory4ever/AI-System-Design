# 2023-07-25 Daily：同期原榜与首次题摘筛选

报告日 2023-07-25，唯一窗口北京时间 2023-07-24，UTC `[2023-07-23T16:00:00Z, 2023-07-24T16:00:00Z)`。当前线程只负责本日日稿及 `_sources`；未改共享 Books、索引或 Learning State。暂停源未访问，不用 Catchup。

## 官方公告

读取 `/tmp/asd-0725-29-historical/25` 的 `cs/eess/stat.cdx` 只选回放指针。对原官方 `arxiv.org/list/{cs,eess,stat}/new` 的 CDX digest 分组，取窗口内 UTC 00:00 后各组首份 `id_` 回放，逐份核页面 `<h3>` 的原始公告日期、`<dt>/<dd>` 三段和页面首尾区间。ID 摘要为按原榜顺序的裸 ID（LF 拼接、末尾无 LF）的 SHA-256，只用于复算名单，不证明语义审阅或原文内容。共有 17 份回放读回；不得用存档时刻代替页面公告日期。

| 官榜与复对 | 同期区段及停止点 | ID 顺序 SHA-256 |
| --- | --- | --- |
| [CS 00:48:11Z](https://web.archive.org/web/20230724004811id_/https://arxiv.org/list/cs/new)，复对 [01:02:36Z](https://web.archive.org/web/20230724010236id_/https://arxiv.org/list/cs/new)、[13:55:42Z](https://web.archive.org/web/20230724135542id_/https://arxiv.org/list/cs/new)等五份 | `Mon, 24 Jul 23`，New #1–227，Cross-list #228–265，Replacement #266–433；首 `2307.11094`，末 `2307.11060`。[00:17:41Z](https://web.archive.org/web/20230724001741id_/https://arxiv.org/list/cs/new)和 00:32:33Z 都仍是 `Fri, 21 Jul 23` 的 678 条，本窗不计。 | `82022e77813f9b91b842a23104334f6ca16757c100e6fb551f6fd1faad0c1cb3` |
| [eess 00:49:34Z](https://web.archive.org/web/20230724004934id_/https://arxiv.org/list/eess/new)，复对 [01:04:42Z](https://web.archive.org/web/20230724010442id_/https://arxiv.org/list/eess/new)、02:49:58Z | `Mon, 24 Jul 23`，25 / 24 / 24，共 73；首 `2307.11093`、末 `2307.10926`。00:19:27/00:25:29Z 两份仍是 07-21 的 97 条，不计。 | `b19a12e453ab9e9d63a8bf908db8575d005d53f781781bfed9badd31266add2a` |
| [stat 00:45:41Z](https://web.archive.org/web/20230724004541id_/https://arxiv.org/list/stat/new)，复对 [01:16:00Z](https://web.archive.org/web/20230724011600id_/https://arxiv.org/list/stat/new)、01:45:32Z | `Mon, 24 Jul 23`，18 / 19 / 36，共 73；首 `2307.11126`、末 `2307.10991`。00:30:52Z 仍是 07-21 的 92 条，不计。 | `07e10623695dfc7a09dd499f33e82e1354c32bff19fc4f83b7d0e86c9458258c` |

三份当窗榜按裸 ID 求并集 483 个；不同分类不重复计，CS 序号采用该榜三段的连续序位。首次首轮主题筛选：在 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 同查三个区段，按标题检索 foundation/language/vision-language model、multimodal、diffusion、prompt、tokenization、attention/long context、batching、GPU/parallelism、optimization/quantization、reasoning/agent/retrieval 等同义表达。实际查看命中中的相关标题、及下列首批和后续信号的完整题摘；eess 只定点看语音/表示/评价，stat 看与训练、生成和注意机制有关的条目，并确认 stat Cross-list #29 与 CS #86 重复。未把整个宽榜变成待审队列。仍需无典型词的分分类补检与替换差异核查。

## 首批校准

以下是作者基于 v1 精确原件初读的准入命题，不是证据审阅完成；请非作者核同期原榜、原件、日期和实际改变的设计选择，并抽查代表排除。首批覆盖只限以下行，不能当成全日覆盖或 §6。

| 公告 | 精确锚点与作者拟判 | 请独立反查 |
| --- | --- | --- |
| New #31 [UP-DP v1](https://arxiv.org/abs/2307.11227v1) | 2+2+2=6。§3.1–3.2 把改写预标注选择空间与下游分类分开，§4/Table 1 看计数一致的选池和冻结 CLIP 的 probe。 | 是否真实 control 选择方法、编码器和标注预算；“无监督”限选池，不延伸到使用这些标签的评估。 |
| New #77 [Chrion v1](https://arxiv.org/abs/2307.11339v1) | 2+2+2=6。§§3–5 定点比 CPU/GPU 跨设备执行依赖，图区分延迟和显存目标。 | 核传输、profile 与硬件，显存最优与延迟最优不是同一配置；验收只限所测 RNN，尤其不能上推在线多请求 SLO。 |
| New #79 [Moment Probing v1](https://arxiv.org/abs/2307.11342v1) | 2+1+2=5。v1 §3、Tables 2/4：把一、二阶矩的读出同 MP+ 改适配参数分开。 | 固定主干的 MP 对真正相近的 CLS/GAP 控制；不能用架构全配方差替二阶矩独立贡献。 |
| New #86 [Single Attention Layer v1](https://arxiv.org/abs/2307.11353v1) | 2+1+3=6。§2 Eqs. 1–3、§3 Theorems 1–2、§4 Theorem 3：单位范数、ReLU 加权均值、随机冻结 Q/K 和可训 value。另在 stat #29，合并为一。 | 核精确函数类、偏置特征的条件和有限 head/sample 界；数学针对受限层，不是软最大归一、任意层堆叠或一般模型优化定律。 |
| New #107 [Subject-Diffusion v1](https://arxiv.org/abs/2307.11410v1) | 2+2+2=6。§§3–5：显式训练识别参考条件，推理时分开消费定位条件与参考表示。 | 核作者自动标注和外部评价口径，单参考输入、单/多目标、无需逐件微调各自成立的范围；保留用于普通物体/一般图文生成的边界。 |

| 分层样本或保留 | 具体处置 |
| --- | --- |
| New #194 [Defect explanation](https://arxiv.org/abs/2307.11643v1) | 读完整摘要后作领域应用排除：特定工业标注/缺陷描述的可视化与解释链，未给基础模型推理新的执行或评价条件。 |
| New #66 [LM-TOAST](https://arxiv.org/abs/2307.11316v1) | 日期/重合信号，不是判断校准主题不重要。[ACL Anthology 正文](https://aclanthology.org/2023.findings-acl.624/)是同作者同名早期会议材料；本次先保留复比发表日期与论文差额，不把榜单声称为首次公开，不收与攻击有关的方法。 |
| Replacement #414 [ZeroQuant-FP v2](https://arxiv.org/abs/2307.09782v2) | 有旧版信号，绝不按当前默认摘要当新。版本历史显示 v1 为 07-19 提交、v2 为 07-20 18:47:20Z 提交；以公告日期为事件日期。待比 v1→v2 对照或量化条件是否变化，提交时间不能代替此判断。 |
| Replacement #326 [Invariant Slot Attention v2](https://arxiv.org/abs/2302.04973v2) | 较早 v1/ICML 正文待定点比较；本批不重收对象发现及参考系原机制，只有明确差额才入选。 |
| Replacement #429 [Exact Diffusion Inversion v2](https://arxiv.org/abs/2307.10829v2) | 官方公告有重叠备注，文件体积变化不等机制改变；后续仅核确版、被指对应的公开前作与版本差，不先判原创、撤回或贡献成立。 |

首批当时游标：上述拟判后来由 [首批非作者](FIRST_BATCH_INDEPENDENT.md)逐项校准；后批与机构实际读回见下。系统边界内不采用可用于攻击、密码分析、危险生物或暴力活动的方法。

## 后批版差与停点

按同一批三份当窗官方 HTML，依次从模型/训练与数据、系统与编译、多模态与控制、推理评价四个视角过三段的相关标题和补查完整题摘；不按正则单独决策。第二轮包括 opt/gradient/schedule、adapt/probe/distill、placement/device/split/async、grounding/critic/reconstruction/descriptor、dataset/shift/control，以及无典型词的 #65 GIST、#127 时间加权误差、#143 边端残差、#168 场景知识、#184 异步训练、#206 batch×optimizer。CS 读至 #433；eess 针对语音表示、ASR 度量与 #13 同 CS #252，至 #73；stat 定点看 #5 随机投影不确定性、#7 选择事件与注意区域统计、#18 Langevin 积分估计、#29/#31，至 #73。项目候选与 [逐篇证据](../../25/README.md#4-证据与知识整合)以主稿为准。

| 原榜位置 | 实际复查及处置 |
| --- | --- |
| #66 LM-TOAST、#168 SK-VG | #66 [正式 Anthology](https://aclanthology.org/2023.findings-acl.624/) 同名同作者，ACL 会期 07-09～14，早于本榜；不重收发表，不采用攻击方法。#168 本榜注 CVPR 2023，与[作者托管的会议正文](https://guanbinli.com/papers/Advancing_Visual_Grounding_With_Scene_Knowledge_Benchmark_and_Method_CVPR_2023_paper.pdf)及 [DOI](https://doi.org/10.1109/CVPR52729.2023.01444)同作者同核心三输入评价，不因换 arXiv 入口重收。 |
| #143 Adaptive ResNet | [同期 IWCMC 官方节目](https://iwcmc.org/2023/wp-content/uploads/2023/06/IWCMC_2023_Program_Final_19.pdf#page=20)和 [作者机构出版记录](https://researchportal.hkust.edu.hk/en/publications/adaptive-resnet-architecture-for-distributed-inference-in-resourc/)明确同题同作者、2023-06-19～23；分布推理 drop path 和延迟/质量核心此前会期已具名，不把后榜作为首发。 |
| #190 joint skill discovery | 当榜已注明 NeurIPS 2022 及与 [2201.08227](https://arxiv.org/abs/2201.08227)实质重合；与同日 #274 的旧家族并看，Kronecker 选项构造不是本次首发。 |
| #326 Invariant Slot Attention | 精确 [v1](https://arxiv.org/pdf/2302.04973v1)、[v2](https://arxiv.org/pdf/2302.04973v2)与 [PMLR 正文入口](https://proceedings.mlr.press/v202/biza23a.html)。空间平移/缩放/旋转、slot 局部坐标、基线及 Waymo 主结果不是当前修订首次；v2 明列代码/checkpoint/demo，附录表号迁移，不拿发布链接当新可验证机制或已复现。 |
| #329 SPD 动量自然梯度 | [历史](https://arxiv.org/abs/2302.09738)指本榜 v5，精确比 [v4](https://arxiv.org/pdf/2302.09738v4)→[v5](https://arxiv.org/pdf/2302.09738v5) 的 §5.2、Tables 3–4；Lion、新架构与基线训练配方变化可改变结果解读，收实质对照差额，不重写旧的局部坐标/无逆更新。 |
| #402 Provably Faster GD | 本榜是 [v4](https://arxiv.org/pdf/2307.06324v4)，不是 v2。与 [v3](https://arxiv.org/pdf/2307.06324v3)比读 Theorems 2.1/3.1、Table 1 和相关工作；核心步长证书与实验对象未变，主要是新增 Altschuler Chapter 8 的先行归因及论述精度，不当作新的优化保证。 |
| #414 ZeroQuant-FP | [v1](https://arxiv.org/pdf/2307.09782v1#page=10) 和 [v2](https://arxiv.org/pdf/2307.09782v2#page=10) 确认 Appendix A.1 在 v2 只剩 v1 上面的一对 E3M0/E2M1 行（如 OPT-1.3B 为 16.96/16.23），删去下面一对（16.95/16.29）；保留对照仍同方向，主文 W4A8/E4M3、E2M1 方案未改。只记录附录证据缩减，不重新收 07-20 v1，不拿删掉的对照支撑 v2 或吞吐。 |
| #428 AdjointDPM | 比 [v1](https://arxiv.org/pdf/2307.10711v1) 与 [v2](https://arxiv.org/pdf/2307.10711v2) 全 20 页提取文本，忽略空白后相同；PDF 容器不同，解码的页面内容流仅首页不同。必要段、式、表没有经本次可观察的实质变更，不结论两比特文件相同或已核复现。 |
| #429 BDIA | [v1](https://arxiv.org/pdf/2307.10829v1) 已在早窗；[v2](https://arxiv.org/pdf/2307.10829v2) 将已有的权重为 1 之特例提升为默认定义、加显式 Lemma，带权式移至 App.A；Table 2 同 NFE 的 EDM 结果也从 1.82 改印为 1.79，实验参数陈述并不完全对齐。采用版本约束与证据改变，不重复计家族；[2304.11328](https://arxiv.org/abs/2304.11328v1)是同一方向的早稿而非今日全文。 |
| #206 Minibatching / SODS | 官方榜确收 v1；[官方 SODS 日程](https://sods-icml2023.github.io/schedule/)实际读为 07-29 而非早于本窗，未找到该训练比较的更早公开同稿，PDF 的 05-26 提交标不是此前公开证明。定点读 v1 §§4–6 的去异常值与时间比，不由 Workshop 字样排除。 |
| eess #52, #54 | #52 实取 [v2](https://arxiv.org/pdf/2210.11723v2)→[v3](https://arxiv.org/pdf/2210.11723v3)，八人单发音者线性 probe 和 HuBERT 5/10 分钟/全集 Table 1 没变，结构改写和补说明不重新收。#54 [v1](https://arxiv.org/pdf/2211.16112v1#page=3)→[v2](https://arxiv.org/pdf/2211.16112v2#page=3)渲染核 Fig.1c MIMO 由 1/5 更正为 2/5，Table 1 加 SURT，属于修正评测证据，收当窗实质差额。 |
| #4、#13、#57、#134、#182、stat #5/#7/#18/#31 | #4 是既有游戏 QA 脚本与实验政策接入案例，#13 两个手选购物场景的模型行为不足以签长期委托人结论；#57 是流体感知标注及单任务闭环，无基础/VLA 控制消费者差额。#134 虽补现有 VQA 工具比较，未找到足以重新定义其评估合同的对照；#182 泛用表格特征解释与训练/推理主线未建立。stat #5 是普通最小二乘投影置信度、#18 是给定观测量的积分估计、#31 的 attention 是通讯注意力而非模型；#7 的阈值内条件显著性有意义，但有限选择事件下的区域显著性不支持当前模型的解释或可靠性验收，本窗不采。 |

## 机构实际读回

对注册日期入口实际取回内容；历史索引回放查询以 07-20～29 UTC 括住本窗，只使用真实可读捕获判断页面。精确 CDX 空数组仅说明该路由未回收，不替代查当时该机构的全部技术产出。

- **OpenAI**：[官方 RSS](https://openai.com/news/rss.xml) 解析 1,487 项，本窗 0；相邻 07-21 07:00Z、07-26 07:00Z。实读 [07-22 Research](https://web.archive.org/web/20230722084958id_/https://openai.com/research/) 和 [07-26 Research](https://web.archive.org/web/20230726164651id_/https://openai.com/research)，所见策展头部仍为 07-06 监管、05-31 过程监督、05-09 neuron research；不是逐日论文目录。无条件写全机构零命中仍缺本窗 Research 原索引或具名原件。
- **Anthropic**：[Research](https://www.anthropic.com/research)为现行页，Research/News 精确 CDX 均为空。实际核 [Claude 2](https://www.anthropic.com/news/claude-2) 日期标 07-11，[具名 07-26 邻界](https://www.anthropic.com/news/frontier-threats-red-teaming-for-ai-safety)仅取公开日期，不读操作细节；两者均不在当窗。缺可裁同期 Research 历史目录。
- **Google**：[Google Research 七月](https://research.google/blog/2023/07/)相邻为 07-23 的 [ICML 汇总](https://research.google/blog/google-at-icml-2023/)和 07-26 的语音域适配。07-23 汇总没精确时钟且是会议链接，不证本窗口首次技术正文。[DeepMind 七月所在页](https://deepmind.google/blog/page/11/)另读作者 ICML 原页，页头机读 published time 07-20T00:00Z；[RT-2 原文](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/)标 07-28，不拿周会期替原件首发。Google Pubs 有 07-22/28 指针，不能拿 blog 补全 Pubs。
- **Meta**：[当窗 FAIR 06:34:19Z](https://web.archive.org/web/20230724063419id_/https://ai.meta.com/research/)和[窗后 19:46:23Z](https://web.archive.org/web/20230724194623id_/https://ai.meta.com/research/)实际取得，解压后是同序六张 Curated Publications（NLLB、初代 LLaMA、Casual Conversations v2、ArchRepair、Navigation Agents、Online Backfilling），没有日期或日分页。[Newsroom 查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-07-23T16:00:00&before=2023-07-24T15:59:59&per_page=100&_fields=link,date_gmt,title)返回 200 空数组，只证此检索接口，不代 FAIR。缺本窗的技术发表列表或具名作者全文。
- **Qwen、DeepSeek、Moonshot**：分别取 [Qwen 博客](https://qwenlm.github.io/blog/)与 [原仓发布记录](https://github.com/QwenLM/Qwen)（Qwen-7B/Chat 发布标 08-03）、[DeepSeek 主站](https://www.deepseek.com/)和 [Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)、[Kimi 平台博客](https://platform.kimi.com/blog)与 [MoonshotAI 现存仓目录](https://github.com/orgs/MoonshotAI/repositories)。这些现行入口/已知后续制品不能覆盖机构 07-24，历史精确路由无快照，GitHub API 此次 403 不转作 0；以具名同期作者稿或旧发布列表恢复。
- **Z.ai**：[旧 CodeGeeX README](https://github.com/zai-org/CodeGeeX/blob/main/README_zh.md)回填“07-24 已推出”；但 [CodeGeeX2 最早仓提交](https://github.com/zai-org/CodeGeeX2/commit/5adbc5d64c5edcc63550526d121c2fcf36d88c0e)明确 author/committer 都是 07-25 02:12:53+08:00，模型仓 [07-19 修订](https://huggingface.co/zai-org/codegeex2-6b/tree/23975c11eed1dc5fa86dd17a2b3bd2e48772deb4)只有属性文件和 28 字节许可，首批实际后续提交 2023-07-24T16:16:50Z 起已是北京时间 07-25。现行 [Research](https://www.zhipuai.cn/zh/research)并非同期日索引。只有取得北京时间 07-24 的有内容公告或配套完整制品可把这个具名候选重开，不由网页显示的美国日期或仓创建时间改归属。
- **Seed**：取回 [Research](https://seed.bytedance.com/en/research)和[Public Papers](https://seed.bytedance.com/en/public_papers)现行页；对同一 2023 年的官方 US 年筛返回实物复裁当前日期，论文 11、博客 0 且无下一页，当前列表最邻近 06-13 PolyVoice / 08-28 MagicEdit；本窗无记录只说明回填索引。同期目录精确 CDX 空；缺当时的目录/具名技术正文，不把腾讯早期 SEED 项目归到此注册源。
- **Baidu ERNIE、MiMo、MiniMax**：[ERNIE 博客](https://ernie.baidu.com/blog/zh/)与 [ERNIE develop 日期查询](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-23&until=2023-07-26)实际读到当前主页和无提交的筛选页，不据仓和空 CDX 宣称 ERNIE 全面零命中。[MiMo 首代团队报告](https://arxiv.org/abs/2505.07608)和[官方公司披露](https://xiaomi.gcs-web.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)分别实际对应 2025-05 和 2025-04，注册 MiMo 产品线不适用 2023，不扩至小米其他研究。[MiniMax 英](https://www.minimax.io/blog)、[中](https://www.minimax.cn/blog)、[Agent Tech](https://code.minimax.io/docs/techblog)与[官方仓目录](https://github.com/orgs/MiniMax-AI/repositories)当前页没有给出同期技术正文；仅在该历史索引或具名同期作者材料到达时恢复。
