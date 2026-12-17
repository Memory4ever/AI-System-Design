# 2023-08-02 Daily：来源恢复与筛选停点

报告日 2023-08-02；来源窗为北京时间 2023-08-01 自然日（UTC 2023-07-31 16:00 至 2023-08-01 16:00，右端不含）。本日由当前对话负责；相邻日及共享文件由主对话协调。本目录不是验收回执。

## arXiv 同期公告

- [exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230801&to=20230801&output=json&filter=statuscode%3A200) 找到多份同期抓取；实取 [2023-08-01 08:08:29Z 回放](https://web.archive.org/web/20230801080829id_/https://arxiv.org/list/cs/new)，HTTP 成功，解压 1,637,510 字节、SHA-256 `ec42ce6937814e5e677e97bdf97b7067553201446c85be58974aec3af9052d7e`，页尾有 `</html>`。榜头为 `Submissions received from Fri 28 Jul 23 to Mon 31 Jul 23, announced Tue, 1 Aug 23`。一页 1–849，New #1–457、Cross-list #458–529、Replacement #530–849；三段均标 8 月 1 日。849 是宽榜榜位数，不是相关候选数。
- [同期 arXiv 公开日程及发号规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)中周一美东晚间 20:00 对应本窗周二 00:00 UTC / 08:00 BJT。日榜实播证明实际批次；名义时间和 Wayback 抓取时刻不当作逐篇精确公开时间，不把 Cross-list 当首公开或把 Replacement 当重要修订。月号不是北京时间日期。
- 继续执行：仅在 12 个约定分类中搜索 ROADMAP 主线，不把 849 条转成逐项题摘任务；以同期榜位置作为补检和事件依据。下一步保存主题切片、停止点及首批准入/排除样本并交独立校准。尚未完成机构历史原件检查、证据审阅或 Books 判断。未查 Catchup，未恢复混元。

## 首批准入校准（作者提请，未签）

解析上方实播的一页 HTML，按 `dt` 榜位、`list-title`、`list-subjects`、`list-comments` 提取；遇 12 个合同分类交叉时按 arXiv ID 归并。首遍标题导航以 language model/LLM/foundation/Transformer/in-context、multimodal/diffusion/world model、prompt/alignment/Agent/retrieval、GPU/compiler/quantization/sparsity/accelerator 和 scaling/optimization 等词族找线索，实际覆盖 #1–849 的三段标题和分类；关键词不作入选依据。New 先定点读下列原始摘要；替换项尚未对读父子正文。

| 位置与精确原件 | 拟判及关键原文依据 |
| --- | --- |
| #15 New [Hydra Effect v1](https://arxiv.org/abs/2307.15771v1) | 拟入，2 + 1 + 2 = 5，`WORLDVIEW-REPRESENTATION`（Ch5）。把单层消融读成原本贡献会忽略补偿：factual recall 的因果干预下后续 attention 层可以补上被去掉的作用，late MLP 另有反向调节；无 dropout 的模型上也能看到。标准审阅应区分干预后适应、正常前向归因与任务外泛化。 |
| #79 New [Complex Skills v1](https://arxiv.org/abs/2307.15936v1) | 拟入，3 + 1 + 3 = 7，`WORLDVIEW-SCALING-LAW`（Ch7）。作者不分析 SGD 产生技能的机制，而引入语言片段与技能的统计关系，尝试在假设下用交叉熵的缩放推导组合技能何时可学；值得核对假设定出解释边界。不能当作真实模型的通用涌现定律。 |
| #277 New [MovieChat v1](https://arxiv.org/abs/2307.16449v1) | 拟入，2 + 2 + 2 = 6，`MULTIMODAL-REPRESENTATION`（Ch23）。视觉帧 token 不能无限累积，作者把快速更新短期记忆和紧凑长期记忆分开；应核查保留预算、失真和长视频问答评价，不能借用后版结果。 |
| #415 New [ToolLLM v1](https://arxiv.org/abs/2307.16789v1) | 拟入，2 + 2 + 2 = 6，`AGENT-TOOL-CALLING`（Ch78）。固定单轨迹标注有探索盲区；多轨迹搜索产生监督并将检索、训练和评估拆开。拟核搜索预算与比较协议，不以工具数量准入。[作者仓日志](https://github.com/OpenBMB/ToolBench#-news)分别列 7 月 27 日 ToolBench 更新和 8 月 1 日论文公开，后者与同期原榜一致；7 月 27 日不得记成此稿日期，仍有实际早期制品内容核对点（见下）。 |
| #20 New [LLM-Rec v1](https://arxiv.org/abs/2307.15780v1) | 拟排除（贡献）。四种提示以 LLM 增强推荐输入，证据只支持推荐指标改进；未建立通用生成式检索、证据约束或推理系统边界。 |
| #34 New [RT-2 v1](https://arxiv.org/abs/2307.15818v1) | 拟排除（日期，不是贡献）。[DeepMind 7 月 28 日原始文章](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/)已公开动作 token、视觉语言与机器人数据共训练，以及泛化评价，早于本窗；本榜事件不是首次公开。 |
| #151 New [SEED-Bench v1](https://arxiv.org/abs/2307.16125v1) | 拟排除（日期）。[作者项目公告](https://ailab-cvc.github.io/seed/index.html)写明 7 月 30 日已发布 SEED-Bench，并链接同一项目。不是 ByteDance Seed，也不是恢复混元。若声称本窗论文有超出早期发布的独立实证，仍需早期发布内容与 v1 的具体对读；不能仅从 PDF 再出现推定。 |
| #1 New [Improving Primary Healthcare Workflow](https://arxiv.org/abs/2307.15715) | 拟排除（范围）。一期同期原始摘要已给随机 3 组学生的摘要使用研究，回到临床文献阅读效率及理解结果；不新增模型或其系统机制。本日报不转述领域操作。 |
| #450 New [Virtual Prompt Injection v1](https://arxiv.org/abs/2307.16888v1) | 安全信号单列送复核：仅交待训练数据来源与完整性的防御启示，暂不作为本批正面证据。未复制攻击构造、触发条件、效果数字或复现步骤。 |

续跑收到本对话独立协调者的**首批准入**回执：按上表限定论点通过 #15/#79/#277/#415，ToolBench 7 月 27 日制品不作论文首发；确认 #20 贡献排除及 #34/#409 日期排除。回执未涵盖证据复核、其他候选或全日报签署。两项重要修订由作者继续核时间和证据，再提交独立检查。

## 同期机构与制品

以下为实际核到的切片，不沿用其他日期的覆盖。历史目录尝试统一查询 UTC 2023-07-31～08-02 的 exact CDX、HTTP 200 过滤。OpenAI `openai.com/research/`、Anthropic `www.anthropic.com/research` 返回空结果；OpenAI `/research/_payload.js`、Google Research `research.google/pubs/`、旧 DeepMind `www.deepmind.com/research`、旧新 Meta Research、智谱、ByteDance Seed、ERNIE、MiniMax 和 Kimi 的请求返回 TLS 连接错误；后者不是空索引。用以下独立原件推进，不用索引失败代替逐源检查。

| 来源 | 原件、范围和可支持的判断 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml)实取且 XML 可解析，1,459 项。当窗找到 [Confidence-Building Measures](https://openai.com/index/confidence-building-measures-for-artificial-intelligence/)，RSS 原字段 `Tue, 01 Aug 2023 07:00:00 GMT` 落本窗，仅作机构发布日期口径。读原页 Abstract：以跨组织的事故共享、卡片、评估共享等为 workshop 建议，没有展示新机制的运行证据，也不作安全保证；[同名 arXiv](https://arxiv.org/abs/2308.00862v1)不是独立家族。本项治理材料/安全信号提交独立排除复核；历史 Research 目录另留恢复点。 |
| Anthropic | [News 历史切片](https://www.anthropic.com/news?subjects=alignment)邻界为 07-25/26 和 08-09；[Alignment Science 2023 月档](https://alignment.anthropic.com/) 8 月两条是同研究的[论文](https://www.anthropic.com/research/studying-large-language-model-generalization-with-influence-functions)和[说明](https://www.anthropic.com/research/influence-functions)，原页均标 08-08；[Claude 2](https://www.anthropic.com/news/claude-2)是 07-11。上述切片无本窗记录，不代表 2023 Research 全部团队均已覆盖。 |
| Google AI | [Research Blog](https://research.google/blog/2023/08/)实查两页，第一页 08-31～08-15，第二页 [`?page=2`](https://research.google/blog/2023/08/?page=2)仅 08-09、08-08、08-03；本月档无 08-01。DeepMind [Dramatron](https://deepmind.google/research/publications/13609/)目录显示 08-01，但[2022 年同核心稿](https://arxiv.org/abs/2209.14958v1)已有分层提示链和同一项 15 人研究，不重复采用。[Line Search](https://deepmind.google/research/publications/37648/)对应 [2307.16560v1](https://arxiv.org/abs/2307.16560v1)，实读题摘说明其是一般一维凸优化，没有将新查询复杂度用于模型训练/推理的证据，拟不入；不因是优化理论或来自 DeepMind 直接纳入/排除。RT-2 与 #34 同家庭。DeepMind Papers p11/p12 404；不能把叶页与 Blog 代整体论文目录。 |
| Meta / FAIR | [AudioCraft 博文原页](https://ai.meta.com/blog/audiocraft-musicgen-audiogen-encodec-generative-ai-audio)标 08-02；[官方 Git 版本提交](https://github.com/facebookresearch/audiocraft/commit/207888c76af1ed8ccbae0939b59ace6e69b14803)的 commit 时钟 `2023-08-01T20:20:15+02:00` 与 [PyPI](https://pypi.org/pypi/audiocraft/json) 公共上载 `2023-08-01T18:22:49.860975Z` 都落 BJT 08-02。旧 changelog 的美欧日期标签不作北京时间首发；可核的两种 v0.0.2 事件不纳入本窗。缺同期 FAIR 全目录，不能由这项日期关闭全源。 |
| Qwen | [官方旧 Blog](https://qwenlm.github.io/blog/)已迁移，核作者的 [Qwen 系列发布表](https://qwenlm.github.io/blog/qwen/)与 [Qwen-7B 原技术 memo](https://github.com/QwenLM/Qwen/blob/main/tech_memo.md)：作者将 7B 权重首发列 08-03，不回填本窗；技术 memo 与权重并非所有 Qwen 历史事件，保留历史发布目录限制。 |
| DeepSeek / Kimi | [DeepSeek](https://www.deepseek.com/)现主页不是历史目录；[DeepSeek-Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)回溯到后续产品，不足以证明 08-01 无发布。[Moonshot 官方历程](https://www.moonshot.ai/about)明确公司 2023 春成立，故不标不适用；[Kimi 官方 Blog](https://platform.kimi.com/blog)实读至页尾 2024-05-29，无 2023 当窗档。两者缺同期公开技术目录或具名发布。 |
| 智谱 | [正式 Research 入口](https://www.zhipuai.cn/zh/research)未恢复；[ChatGLM2-6B 官方仓公告](https://github.com/zai-org/ChatGLM2-6B#更新信息)将 [32K 权重](https://huggingface.co/zai-org/chatglm2-6b-32k)列 07-31、CodeGeeX2 列 07-25。[HF 模型提交原件](https://huggingface.co/api/models/zai-org/chatglm2-6b-32k/commits/main)中 32K 权重上载 `bc4efa0` 为 07-30 15:06:16Z，后续 07-31 02:34:25Z README `2990a09`，两者皆早于 BJT 窗，且未查到本窗提交；Git 时间不代公开证明，官方发布日志单独支持 07-31。GitHub API 限窗查询 403；仍缺当窗 Research 历史目录。 |
| ByteDance Seed | [2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)带 `x-tt-locale: US` 成功，解析 `sub_article_list=11`, `total=12`, `has_more=false`, `next_page_token=""`；实际 ArticleID 52/51/13/27/24/16/17/29/15/18/22，`PublishDate` 按北京时间由 2023-02-20 到 12-12，窗邻 06-13/08-28，无 08-01。改 `count=1` 逐槽实查：降序 token 0 报游标 1 但不返回实体，1–11 可读；升序 token 10 为 ID 52、token 11 不返回实体且停止，token 12/13 降序也空。US 的 `count=12` 仍 11，CN 一次查询不返回实体。异常可定位到降序 0 / 升序 11，不由位置给缺项补日期。需该槽可解析记录或载明同期范围的旧目录，不报整源零。 |
| ERNIE | [当前官方技术博客](https://ernie.baidu.com/blog/zh/)返回新目录；百度 [2023 年 Form 20-F](https://ir.baidu.com/static-files/5692fb22-e554-4760-9a3c-00619f34e120#page=92)说明 ERNIE 3.5 已在 7 月评价，不是本窗首次公开。待以同期技术目录或具体公告解决覆盖。 |
| MiMo / MiniMax | [MiMo 官方首代仓](https://github.com/XiaomiMiMo/MiMo)和 [2025-05 技术报告](https://arxiv.org/abs/2505.07608)属于后起 MiMo 系列，源不适用于 2023-08，不把早期小米其他项目混作 MiMo。[MiniMax 官方公司财务原件](https://file.cdn.minimax.io/public/ba6ecddc-7a0f-434a-b340-96576f676b3c.pdf#page=16)确认 2021 已成立，现有[研究中文档](https://www.minimax.cn/blog)、[英文档](https://www.minimax.io/blog)和 [Agent 技术档](https://code.minimax.io/docs/techblog)不能覆盖 2023，本窗需旧开放平台技术发布或同期索引。 |

## 替换区定点对读（待独立校准）

以同期 #530–849 原榜作事件依据；回到当前版本历史确认本窗子版，精确 PDF 对读相邻父版。只对会改判断的差分送审；未确认者不是已关闭。

- [同期 #790](https://web.archive.org/web/20230801080829id_/https://arxiv.org/list/cs/new#item790) 与 [确版历史](https://arxiv.org/abs/2307.03172v2) 对读，v2 提交 `2023-07-31 17:48:48 UTC`（周一美东 13:48:48，未过截止）；下一版提交 11-20，不能混作本窗。同期替换榜不是 v1 的首次公开。
- [同期 #685](https://web.archive.org/web/20230801080829id_/https://arxiv.org/list/cs/new#item685) 与 [确版历史](https://arxiv.org/abs/2303.00848v4) 对读，v4 提交 `2023-07-29 00:06:37 UTC`（周五美东 20:06:37，已过周五截止）；v5 提交 `2023-08-01 17:57:55 UTC`，在本窗右端之后。本窗替换对应 v4。两项均以同期实际榜认定 08-01 BJT，只保留提交字段原口径，不补造单篇公告时刻。

| 榜位及父子原件 | 实际差分与证据边界 |
| --- | --- |
| #790 [Lost in the Middle v1](https://arxiv.org/pdf/2307.03172v1) → [v2](https://arxiv.org/pdf/2307.03172v2) | **拟收重要修订**。v1 Appendix B/C 已有对干扰文档排序的打乱与 GPT-4 子集，不能重算。v2 Appendix B / Fig. 16 新把检索来的困难干扰文档**换成**随机 Wikipedia 文档：所测模型绝对准确率上升，位置弱点仍在；有较容易的 lexical overlap 等线索，不能证明模型内部机制或通用最佳排序。现 [Ch75 的 Lost in the Middle 正文](../../../../../books/part-07-agent/75-context.md#为什么全塞进去会失败)讲位置和证据间隔；拟补的具体差额是把干扰物难度与金标位置拆作两验收轴。 |
| #685 [扩散目标 v3](https://arxiv.org/pdf/2303.00848v3) → [v4](https://arxiv.org/pdf/2303.00848v4) | **拟收重要修订**。单调权重与增噪 ELBO、正向 log-SNR 日程作为重要性抽样在父版已有。新增 §6.2 / Table 3 的 ImageNet 128×128 对照：相对 cosine-shifted 的 v-pred 基线，Adaptive + shifted sigmoid 的 eval FID 3.23→3.41、IS 171.9→183.1；Adaptive + EDM-monotonic-shifted 的 eval FID 2.88、IS 171.1。作者同时改变训练 schedule 和 weighting，不归因单一因素；这些是作者图像测量，不是吞吐/SLO。现 [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核训练权重与采样支持的局部改写)已讲“目标权重与抽样密度分开”；若补充，只补两种质量信号可背离与两因素需要分开控制。 |
| #819 [L-Eval v1](https://arxiv.org/pdf/2307.11088v1) → [v2](https://arxiv.org/pdf/2307.11088v2) | 父版已经比较检索与长上下文，也有粒度/长度和自动评估问题；不以改标题或多页准入。v2 §6.1 / Table 2 新增 Llama 2 和不同 16K/32K 配置，§6.2 重新比较开放题评估。继续查能否形成同配置的独立设计反证；先不写通用结论。 |
| #704 [SPDF v1](https://arxiv.org/pdf/2303.10464v1) → [v2](https://arxiv.org/pdf/2303.10464v2) | 父版已有 sparse-pretraining/dense-finetuning、理论 FLOPs 表与基于旧源单层 CS-2 速度图。v2 用新分组表呈现，并细化硬件/任务；不能将 FLOPs 或单层图说成全训墙钟。待核新测量/模型×稀疏配置是否改变质量边界。 |
| #791 [Transformer RL v1](https://arxiv.org/pdf/2307.03864v1) → [v2](https://arxiv.org/pdf/2307.03864v2) | FAQ/脚注、作者 affiliation 和代码链接等差分可见；记忆长度/credit assignment 定义与实验不是仅凭子版新代码链接获得的新贡献。暂不入，不假定 artifact 首次公开；如提交具体不同执行/障碍或公开版本，按该独立事件查。 |
| #787 [GPT4-Style Multimodal v1](https://export.arxiv.org/pdf/2307.02469v1) → [v2](https://arxiv.org/pdf/2307.02469v2) | 父版最初截断，备用 arXiv PDF 恢复，两版各 32 页。两版 p.9–10 都有同一 backbone/提示/数据/adapter 的消融；p.23 Table 7 的 Lynx Position 45.00→90.00、Perception 68.66→1373.23，但 Table 8 两行排名仍为 1，且子版主文删除归一至 0–100 的说明。它至少是计分口径变化，不支持模型有新性能。送独立核换算源及其他尺度；目前不采用为新训练设计。 |
| #711 [Genuine CXL Memory v2](https://arxiv.org/pdf/2303.15375v2) → [v3](https://arxiv.org/pdf/2303.15375v3) | 拟不作重要修订。两份精确 PDF 各 12 页，v3 第一页新增 MICRO 接收脚注；实际对照 v2/v3 均有 §4.2 pointer chasing、Fig. 4 DSA 拷贝、Fig. 8 DLRM 和 §6 内存放置讨论，文字变化多为排版。不是本窗新增真实 CXL 实验，不把后来 MICRO 版的 Caption 动态分配回填。 |

Books 差额已在当前对话抄送；以上均无写前授权或写后结果，未改书。

## 主题补检：下一批未签

对当日同页补做系统标题浏览（cs.DC/AR/PL/OS/PF）及训练、表示、评估和检索的边缘项。下面是实际读到本窗同期完整题摘的定点处置，不把剩余宽榜变成逐篇待办，亦不称完成全主题。正面候选径由当日 New 锚点支撑，早稿有具体线索才另查，正式候选表待本批日期与独立校准。

- #244 [UniAP v1](https://arxiv.org/abs/2307.16375v1)：拟入 `TRAIN-DISTRIBUTED-TRAINING`（Ch36）。层间和层内策略分开搜索会漏掉相互依赖的配置；作者把两者放入同一混合整数二次优化。应检查约束、候选空间和求解器预算后再谈“全局”，不取摘要最高倍数。检到 OpenReview 同作品，不能用后版倒读；定点核公开时间及 v1。
- #351 [Scaling Sentence Embeddings v1](https://arxiv.org/abs/2307.16645v1)：拟入 `MODEL-EMBEDDING`（Ch12）。题摘实报不微调提示方案中 STS 随规模到了数十亿以上未必更好，而最大模型在迁移任务更好；足以反查“同一个规模排序可决定表征选型”。须分离 prompt/demonstrations、架构与 pooling，以及另行监督微调的证据。
- #117 [Okapi v1](https://arxiv.org/abs/2307.16039v1)：拟入 `TRAIN-RLHF`（Ch31）。跨语言对照若真能区分 SFT 与多语言偏好优化，将改变后训预算的选择；26 语言覆盖本身不够。下一步先核语言分层/翻译方式及同模型预算，若不可区分则收窄。
- #232 [Rating-Based RL v1](https://arxiv.org/abs/2307.16348v1)：逐条评级而非成对偏好，引入不同标注成本和校准风险，不因实验小直接出局；论文注明 ICML workshop 接收，先查当时同稿可见性再决定。
- #153 [User-Controlled Knowledge Fusion](https://arxiv.org/abs/2307.16139v1)：训练引用一致性标签给推理提供可调控制，不等于可调真值保证；后续只查标签代理与独立事实评价是否区分。#240 [AntGPT](https://arxiv.org/abs/2307.16368v1)从观察动作出发，分别测试自动后续预测与目标条件规划；纯视频动作标签预测不等闭环控制，待核是否论证可复用的目标条件边界。
- #409 [LADR v1](https://arxiv.org/abs/2307.16779v1)：**日期排除**，院校作者档给同题同作者 [SIGIR 正式论文](https://eprints.gla.ac.uk/296333/)首次上线 07-18，摘要已有词法种子加稠密图遍历的共同机制与对照，不把当窗 arXiv 入榜重算；ACM DOI 入口没成功打开，院校已有正式出版元数据和接受稿。
- #25 meeting recap 可用性研究显示个性相关性和归属误差，但仅领域用户研究，无通用上下文机制反证；#60 UniBriVL 给共享空间和定性生成，尚不能分离新的跨模态表示机制和单任务收益；#107 RoCar 用随机关系网出题，随机性不等训练污染证明，未见足以改变评估协议的对照；#448 LEONARDO 是 HPC 设备盘点，题摘无特定模型资源边界；#528 GPU optimal power flow 是非线性电力优化领域，题摘无大模型同核心执行设计。#150 是与 ML 生命周期无直接联系的设备安全研究，记录身份及范围排除，不保存攻击细节。#297 Deception Abilities 仅保留防御性评价边界待核，不能由受控题目推出线上隐蔽行为；不保存诱导或规避方法。
- #44 硬件噪声与 tail quantile、#49 split FL 监督/无标签更新调度、#131 nelli 的可显式访问 MLIR 降级、#265 子空间蒸馏、#335 开放数据替代合成蒸馏、#447 HAGRID 的人工核引证继续做边界筛选，不以题摘缺失实证细节直接排除。#243 音频伪描述监督、#182 CLIP 开集域适配仅在受控对照能改数据或表示取舍时才提请准入。#275 机密计算综述没有把安全分类本身当成新机制。

### Cross 定点首发核验

在 #458–529 的 12 类切片中补查理论、评估、硬件和语音生成标题。Cross 只证明本窗在 CS 被交叉展示；以下用精确 v1 提交和同 DOI 联合定界。五个 DOI 的 `relationships.client.data.id=arxiv.content`，`state=findable`，均用 `registered`，不用 `created`。v1 均赶上美东周一 14:00 截止，最早常规公告为 08-01 00:00Z。各最晚上界如下，所有包络落在 BJT 08-01；未据此排除其他机构早稿。#501 DOI 目录题名是后版题名，精确身份以 DOI ID 和版本历史核对，正文仍按当日 `v1`。

| 榜位 / v1 | v1 提交 UTC | arXiv 同 DOI 最晚界 UTC | 题摘与当前处置 |
| --- | --- | --- | --- |
| #464 [Algorithm Portfolio IRT](https://arxiv.org/abs/2307.15850v1) | 07-29 00:48:29 | [08-01 01:44:12](https://api.datacite.org/dois/10.48550/arxiv.2307.15850) | 将 IRT 从单数据集实例扩到跨数据集算法比较，显式估计一致性等维度。待核是否能区分数据集难度/辨别度与平均榜，对 Ch66 有潜在方法增量；不能由可解释参数宣称跨任务能力。 |
| #501 [Generative Modeling and Empirical Deviation](https://arxiv.org/abs/2307.16422v1) | 07-31 06:11:57 | [08-01 01:57:41](https://api.datacite.org/dois/10.48550/arxiv.2307.16422) | 拟继续核：生成分布逼近真实分布与远离复制训练样本是两个目标；文中给有限样本风险界，待定点核假设、距离和 Ch24 的适用范围，不写成扩散隐私保证。 |
| #518 [TTS Flow / Diffusion](https://arxiv.org/abs/2307.16679v1) | 07-31 13:57:04 | [08-01 02:03:46](https://api.datacite.org/dois/10.48550/arxiv.2307.16679) | 同一 TTS 链路分韵律和 mel 预测，两者不一定选同目标。作者的 [Amazon Science 同核心稿](https://www.amazon.science/publications/comparing-normalizing-flows-and-diffusion-models-for-prosody-and-acoustic-modelling-in-text-to-speech)与 [ISCA 正式页](https://www.isca-archive.org/interspeech_2023/zhang23o_interspeech.html)已找到；当前作者页不列确切公开日，定点看早稿时间，勿从会名直接判首发。 |
| #519 [Data Variability](https://arxiv.org/abs/2307.16695v1) | 07-31 14:11:32 | [08-01 02:04:10](https://api.datacite.org/dois/10.48550/arxiv.2307.16695) | 拟继续核 Ch4：无限宽网络的核矩阵异质性给学习曲线加变异修正；非领域物理任务，严格限定在无限宽/输入统计假设，不外推到 LLM。 |
| #524 [DNN Logistic Loss](https://arxiv.org/abs/2307.16792v1) | 07-31 15:58:46 | [08-01 02:06:29](https://api.datacite.org/dois/10.48550/arxiv.2307.16792) | 拟继续核 Ch4：针对 logistic 目标无界做误差界，在低输入依赖的组合假设下获得与输入维数无关的速率；区分该假设与模型或数据一般性质。 |

#458 是单层光学调权和分类演示，未见主线需求上的可比较执行边界；#494 是小网络嵌入 CFD 求解器的 Fortran 转换，题摘的性能在该集成与窄网络上，不能当通用推理部署增量；#512 与 Google AI 同家族，仅本窗交叉出现一次。领域高风险内容不采操作细节。

## 作者送审范围与原筛选续结

此处收束前面的拟判，不重复列日报已入选表。作者扫描以同一 contemporaneous CS 报为起点和停止点：New #1–457、Cross #458–529、Replacement #530–849。12 个预定分类先用 LLM/attention/token/embedding/retrieval/tool/agent、image/video/audio/world/action、training/optimizer/distributed/memory/MLIR/GPU、evaluation/provenance 等路线导航，再做替代词标题补检与有相关理由的题摘/定点父子对照。按唯一 arXiv 家族 ID 去重；Cross 应另证原主类 v1 日期，Replacement 另证确版及增量。宽榜未逐项审阅；不查 Catchup，不扩大到科学应用或周查入口。机构近窗索引按上表切片，不以补检站点替代官方稿。

**日期与不同事件。**

- #151 [SEED-Bench 作者公开日志](https://github.com/AILab-CVC/SEED-Bench)与 07-30 [仓中确切技术 PDF](https://raw.githubusercontent.com/AILab-CVC/SEED-Bench/f85997016e3034a1869c3a50ba01eeccc42fc3ff/SEED_Bench_TechReport.pdf)相互支持：已实开 15 页技术稿，题名/作者、19K 问题和 12 维度、18 模型的原核心已在，不只是一张数据卡。Git 时间不是单独的公开时钟；作者项目公告提供公开事件。本窗的相同核心不重算。#211 [zkDL 的 IACR 原件](https://eprint.iacr.org/2023/1174)实际 HTTP 200，列 07-30 received、marked published time `2023-07-30T18:22:49+00:00`，在 BJT 07-31，早于 CS 公告；同名同核心训练证明，不计当日新报。
- #232 作者[确认 ICML 早期报告](https://dev1nw.github.io/research.html)，[院校访谈](https://news.utsa.edu/2023/12/devin-white-among-first-graduates-of-utsas-ai-masters-program/)确认实际作场报告，[预印 workshop 正文](https://openreview.net/pdf?id=uJrMgRbFXQ)与 [ICML 活动 07-23 至 07-29](https://www.microsoft.com/en-us/research/event/icml-2023/sessions/)支持核心 direct-rating 机制已经公开，不用 OpenReview 元数据 403 当日期证据。未识别 arXiv 稿相对 workshop 的本窗独立实证增量；若后续发现，按具体新增实证而非整家族重开。
- #172 [近窗仓历史的固定 README](https://raw.githubusercontent.com/mshukor/UnIVAL/480da97a7dad871674bceb9acc40177723bb9e51/README.md)写明代码/权重于 07-25 释放，且已讲模型合并；不在本窗重计这两项。本窗论文仅采 README 未载的 task balancing / curriculum 的确版 Table 2–4 证据。#244 的 [后续 OpenReview 正文](https://openreview.net/pdf?id=vMNpv5OBGb)是 ICLR 2024 稿；没有早于同期 arXiv New 的公开实证，正文仍限 v1，勿读 CVPR 后版倍数。#518 核作者页及 ISCA 原页，仅年份和后续会议日期；无独立早于当日实播/登记包络的明确时钟，按前表的 arXiv 公告日采用该 v1，不对其他渠道作绝对首发声明。
- #819 [版本历史](https://arxiv.org/abs/2307.11088v2) v2 提交 `2023-07-31 17:19:52Z`；#787 [版本历史](https://arxiv.org/abs/2307.02469v2) v2 提交 `2023-07-30 13:20:39Z`，分别对应同期榜 #819/#787；一项只收同 4K cap 新对照，一项只收计分尺度纠正。#704 SPDF 的 v1/v2 Table 1 的 75% 稀疏质量代价/主数值相同，单层速度图亦已见于 v1；表格分组没有增加端到端墙钟测例，不作重要修订。

**有界排除与保留。** #153 精确 PDF §5 明写未给具体实验结果，现有标签法只能视为普通条件化设计，不支持可靠的事实性旋钮，也不采临床/法律示例。#131 nelli 说明显式 MLIR lowering 的 Python 接口，但展示的是已有 passes 与手写 kernel 的使用，未验证新 pass、调度策略或可比的执行选择。#182 渠道为已知 CLIP 伪标签/熵引导在开集视觉分类的应用，题摘未支持可辨识的表示或模型系统边界；#219/#235 针对窄的凸求解/分布优化问题，未把优化条件绑定项目的训练机制或可验输出；#251 的活化函数曲线性质不能替代可归因、与主线相关的训练证据。#80 的回放实证在流量预测及回放容量，不提供 AI 服务的端到端排程或 SLA 对照；#352 列本体提取任务，没有新增 LLM 检索、状态或训练设计；#367 是部分信息符号 planning 中的归责，不给模型决策或执行接口实证；#445 属 API 评论分类，不是工具调用验证。#275/#436 的安全分类与综述不作为新机制。#90/#150/#297 不收可操作细节；本日只把 #450 中能支持防御布点的子命题入候选，#297 的语言行为测试不用于认定运行时自主欺骗、规避监控或生产防护充分。#151/#211/#232 的窗外发现不等相邻日报已验收。

**外部缺口复试。** exact CDX 重试中 Google Research Publications、两个 FAIR 旧入口、Z.ai Research 和 ERNIE 技术目录返回空数组；Seed 目录超时，MiniMax/Kimi/DeepSeek/Qwen 目录连接失败。结合已可用的官方替代切片、Seed API 单槽诊断及企业发布/版本原件，未取得更强本窗目录。所缺分别是同期同源目录、等价官方发布或该个缺失 API 实体；不将失败或空索引写成源零新增。AudioCraft 具名 v0.0.2 已解决，不再保留版本时间待办。混元仍依授权不恢复。

**收尾定点。** #243 LP-MusicCaps 由 v1 §5 的同架构/同量数据对照准入；[ISMIR 正式稿](https://archives.ismir.net/ismir2023/paper/000048.pdf)为后续，不用数据包更新日或正式会期代替 arXiv 论文日。#256 SelfSeg 精确版页脚的 January 2023 属模板，所列 [精确 ACM DOI 登记](https://api.crossref.org/works/10.1145/3610611)实际 published-online 为 08-24，created 为 07-26，不能以后者把已核当窗论文提前。#291 的 [机构后稿](https://www.ais.uni-bonn.de/papers/CASE_2023_Mosbach.pdf)当前 Last-Modified 是 08-29，本身不证明首发，只作已核的后稿线索；[作者项目](https://maltemosbach.github.io/generalizable_tool_use/)链接同 arXiv。#383 只收 v1 低层经典/神经可复用选择和真机小样本，不借后续 IROS 正式发表补当时配置。四项都以当窗 New 原榜及确版对照，不与 ToolLLM 的软件 API 工具合并。到此停止相关主题发现，排除决定及新家族由协调者独立抽查/复核。

## Curie 一审后定点修订

只重开下列榜位，不重扫宽榜。同期快照用于核榜位及事件；首发、撤回和重要修订分别对原件判断。

| 同期榜位与原件 | 处置与依据 |
| --- | --- |
| [#95 New](https://web.archive.org/web/20230801080829id_/https://arxiv.org/list/cs/new#item95) [Initial State Interventions v1](https://arxiv.org/abs/2307.15980v1) | **窗外。** 作者站 [WordPress 媒体记录 584](https://sam.pfrommer.us/wp-json/wp/v2/media/584) 给出的 `date_gmt` 为 `2023-03-30T02:57:23`，`source_url` 直接指向[同题同作者的完整稿](https://sam.pfrommer.us/wp-content/uploads/2023/03/main.pdf)。初态干预、保守遮蔽和 Fig. 3 的 CartPole/Reacher rollout 对照已经在，未识别本窗实质差额；移出表和证据正文。只有找到独立机制或实证增量才重开。 |
| [#422 New](https://web.archive.org/web/20230801080829id_/https://arxiv.org/list/cs/new#item422) [检索排序防御 v1](https://arxiv.org/html/2307.16816v1#S3.SS2) | **窄准入，Ch76。** Tables 2–3 支持把逐文档检测与整榜相关性损失分开；保留误报和误删证据，不采攻击操作。 |
| [#442 New](https://web.archive.org/web/20230801080829id_/https://arxiv.org/list/cs/new#item442) [低精度 Adapter v1](https://arxiv.org/html/2307.16867v1) | **准入，Ch30。** Table 2 固定目标存储预算，联合改变位宽与 adapter 维数；Table 1 的固定维数对照不能替代该取舍。仅限所测 adapter、视觉骨干与任务。 |
| [#824 Replacement](https://web.archive.org/web/20230801080829id_/https://arxiv.org/list/cs/new#item824) [2307.11868v2](https://arxiv.org/abs/2307.11868v2) | **官方撤回。** arXiv 注明 withdrawn；仅留身份和排除依据，不计候选、不评分、不入 Books。 |

### 四项定点补检结论

重开仅限这四项。实际回放同期榜定位三个 New 与一个 Replacement，确版 v1/v2 对读后作者侧处理完毕。日期采用北京 2023-08-01 公告批次，不把 arXiv 提交时间当成公开时间。

| 同期榜位与确版 | 处置、原件与证据界限 |
| --- | --- |
| [#316 New](https://web.archive.org/web/20230801080829id_/https://arxiv.org/list/cs/new#item316) [DiffProsody v1](https://arxiv.org/pdf/2307.16549v1#page=9) | **准入，Ch24。** §IV-G/H、Tables III–IV 分别验证去噪步与训练侧韵律判别器，不与 #518 的韵律／声学模块 flow vs diffusion 合并。只取 VCTK 所测阶段质量和费用；[2024 期刊版](https://doi.org/10.1109/TASLP.2024.3395994)不回填。 |
| [#378 New](https://web.archive.org/web/20230801080829id_/https://arxiv.org/list/cs/new#item378) [Lookbehind v1](https://arxiv.org/pdf/2307.16704v1) | **窄准入，Ch28。** §2.2–2.3、Fig. 2 对照更新机制；§3.1/3.4 的 Figs. 4/7 与 Appendix A.1 支持同内步数或所列训练配置的有限取舍，不是同反传或墙钟预算胜出。[ICML 2024](https://proceedings.mlr.press/v235/mordido24a.html)不是本次证据版本。 |
| [#346 New](https://web.archive.org/web/20230801080829id_/https://arxiv.org/list/cs/new#item346) [Text-CRS v1](https://arxiv.org/html/2307.16630v1#S6) | **窄准入，Ch72。** 位置与嵌入坐标下的分类证书、认证覆盖和干净效用分开验；保留 Tables VI/IX、Figs. 6–9/11 的防御边界。早有[可编程文本变换的分类证书](https://aclanthology.org/2021.emnlp-main.82/)及 [RS-Del v1](https://arxiv.org/abs/2302.01757v1) 的字节序列编辑距离证书，故不采「首个非替换认证」或跨范式领先，不采攻击实例与操作。 |
| [#683 Replacement](https://web.archive.org/web/20230801080829id_/https://arxiv.org/list/cs/new#item683) [CALM v1](https://arxiv.org/pdf/2303.00333v1) → [v2](https://arxiv.org/pdf/2303.00333v2) | **关闭，不构成重要修订。** [版本历史](https://arxiv.org/abs/2303.00333v2)列 v2 提交为 `2023-07-31 17:49:44 UTC`，v3 提交在 11 月；与同期替换榜绑定的是 v2。父版已有限制性解释和非目标干预对照；对读结论见下，不计候选、不评分、不改 Ch5。 |

**#683 父子版对读。** [v1 TeX](https://arxiv.org/src/2303.00333v1) 与 [v2 TeX](https://arxiv.org/src/2303.00333v2) 的 `__main.tex` 显示：v1 §2–3.1 已将干预不完备与非目标损伤分开，并在需要更强保证时保留 INLP；v2 §2.2/§3 明写未观测混杂、干预不专一与模型本身不满足能力假设是不同解释，以及梯度干预没有非目标损伤的理论上界。这个显化没有给出新的界、干预方案或负控。两版均使用 BERT/RoBERTa、HyperLex/IsA 加 13 个 LAMA 对照，附录同样记 10 次不同初始化/切分；v2 §5 把前十名平均命中的记法写清，合并热图、删除父版行列汇总表，仍报告同一个非对称结果（例如 RoBERTa 上 12/15 其他来源对 HyperLex 的影响超过 IsA）。不从这些呈现改动推断重跑或新因果证据；[Ch5「从可读出到机制」](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强) 不改。只有找到确版新增反证、负控或改变测量的结果才重开。
