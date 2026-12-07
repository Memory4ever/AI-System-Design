# 2024-04-04 Daily 来源发现

检查时间：2026-12-03T10:34:04+08:00；只处理北京 2024-04-03，即 UTC `[2024-04-02 16:00, 2024-04-03 16:00)`。本日未用 arXiv Catchup；没有重开已入选的窗外日期、暂停腾讯混元或 OpenReview 路径。Weekly 来源不扫描。

## 公告原件与停止点

[arXiv CS 原始列表归档](https://web.archive.org/web/20240403154441id_/https://arxiv.org/list/cs/new)捕获时为 UTC 2024-04-03 15:44:41／北京 23:44:41；三个组标题均标 Wed, 3 Apr 24，计数 New 405、Cross-list 43、Replacement 343；归档有效 HTML 的 SHA-256 为 `a83c3c34c1a85e60f356505795d89ae57bd620460a29a3b7c7202d35953d73cb`。捕获时刻不是逐篇首次公开时刻。[官方公告日程](https://info.arxiv.org/help/availability.html)所述纽约周二 20:00 折算北京周三 08:00，与当前原榜日相容；论文 v1 提交和后来的期刊出版不是同一事件。目录行的日期权重高于推荐/搜索时间。

从原榜三个组定界到页尾，以实际 subjects 为轴，使用 title 加有限语义补检，而非逐项关闭 791 条。范围包括：

- `cs.CL/LG/AI`：language/foundation model、Transformer、FF activation、MoE、稀疏训练、scaling、synthetic feedback、alignment、context/ICL、agent 可靠性、校准及 OOD；
- `cs.DC/AR/PL/OS/PF`：multi-LLM serving、multiplexing、GPU/GEMM、compiler、并行、显存与调度，额外看硬件和 profiling 的相关名称；
- `cs.CV/RO`：vision-language、latent diffusion、video/camera、世界模型与 VLA；按基础机制而不是应用领域扩池；
- `cs.IR/MA`：retrieval augmentation、跨模态/语种检索、context 编码、函数调用、协作与回读。

命中按 arXiv ID、家族身份、精确修订及原始发布分离；相关条目读完整题摘，标题含糊时追加读题摘，不靠名字自动准入。补检针对具体机制名（如 MuxServe、ImageNot、ViTamin、Octopus、IsoBench）及可能漏掉的硬件/机器人小类；安全信号只处理高层防御边界。关键对照用正式 arXiv 精确 HTML/PDF，不拿 HTML 渲染差异当正文差分。

另查拟入选家族的现行 abs 版本记录，不将后次修订的描述倒灌。具体而言，[NeuroPrune](https://arxiv.org/abs/2404.01306) v1 提交为 02-28 22:21 UTC、[LLaVA-Gemma](https://arxiv.org/abs/2404.01331) v1 提交为 03-29 21:32 UTC，都是原榜 New 组，不以早提交日强改归档；[IBM 论文目录](https://research.ibm.com/publications/neuroprune-a-neuro-inspired-topological-sparse-training-algorithm-for-large-language-models)指 08-11 后续会议发表。没有找到同核心更早作者全文；该有界结论不是排除所有假想渠道。

## 首批校准及筛选边界

非作者先校准 `01365/01367/01413/01542/02015/02060` 与代表排除。保留 FFN 支持集粒度、推理预算的尺寸/步数折衷、累积与替换、OOD 代理可识别性、同卡多模型共享以及极端标签 ICL 的具体证据；不采单批延迟普适性、科学应用、“人类语料从未参与”等额外推论。独立补批校准通过 2:4 实际训练、Eurus、ViTamin、CameraCtrl、Best-of-N 有界理论、TextNorm、Octopus 家族与短标准候选；看证据再确认以后读到哪里。

| 分层样本 | 决定与理由 |
| --- | --- |
| 通用综述 `2404.01322/01349/01869/02039/02062` | 主题相关但主要整理模型、风险或既有方法，没有新因果证据/实现条件。 |
| 领域应用 `2404.01334/01343/01558/01589/01620/01855` | NER 标注、客服、软件用户故事、医疗或推荐任务迁移；未见能改变基础模型机制/系统合同的事实。 |
| AI for Science `2404.01475`；`2404.01595` 的实验处理型细胞测量对照 | 阶段暂缓。后者有统计比拟，但需明确干预 treatment 与采集假设，基于该领域数据的结果不重写通用、无法配对的表示学习主线。 |
| 工程应用 `2404.01473/01593/01908` | GPU profiling 工具、查询改写和异构设备 offload 的主体不是本窗大模型训练/推理机制；不把 GPU/分布式分类等同项目贡献。 |
| `2404.01317/01342/01453/01569/01663/01799` | 层级 LR 搜索、专门 API 路由训练、时间问答、单任务近义词对照、协同微调、单科测量各有价值；可见设计差分没有把通用决策从已知基线改到新的机制。对照来源、反馈隔离或自调规模未明显建立足够的主线增量。 |
| `2404.01932/02018/02082` | 模拟的 VAE 轨迹映射、双臂 LLM orchestration 或道路轨迹生成；目前的分析是特定模拟任务中的组件效果，缺可迁移 action/state 闭环或真实安全边界。CameraCtrl 则隔离了生成控制入口，未写成 VLA。 |
| `2404.02112` ImageNot | 作为不含 LLM 关键词的补检；主张 ImageNet 替代数据保留图像排名，未核得能改变本项目多模态基础系统评估的结论，不将传统视觉榜单全部扩池。 |
| 安全信号 `2404.01318/01833/02056/02151`；Replacement `2311.09447/2312.00057/2401.03729/2401.10375` | 只记录评估范围、模型所处测试条件不能直接外推既有保证。未扩到攻击数据、复现、反制规避或步骤；本稿没有可分离、需用于新增设计的防御命题。 |
| 文本水印 `2404.02138` | 只审防御侧检测可行性的题摘，面对开放分布和被编辑输出的稳定证据不足以作为上线证据，未展开攻击评估。 |

## Replacement 精确核验

| 事件 | 定点核验与处置 |
| --- | --- |
| [2306.06189v2](https://arxiv.org/pdf/2306.06189v2) | 对 [v1](https://arxiv.org/pdf/2306.06189v1) 查正文和附表：检测/分割早已有；v2 新增另一 FPN 比较及 V100/TITAN RTX/A6000/Intel CPU/Jetson 的吞吐反侧，按重要评测增量纳入，不重复讲 HAT。 |
| [2308.08747v3](https://arxiv.org/html/2308.08747v3) / [2311.09615v2](https://arxiv.org/html/2311.09615v2) / [2311.09782v2](https://arxiv.org/html/2311.09782v2) | 头部指标与正文版本都变；分别查 bias 和 mixed instructions、新 GPT-3.5/Macondo-Conv 对照、ICS 跨基座反例，报告 §4 仅记差分。 |
| [2404.01266v2](https://arxiv.org/pdf/2404.01266v2) | v2 HTML 无正文，直接比 [v1 PDF](https://arxiv.org/pdf/2404.01266v1) 与 v2 精确表格：Mixtral-8x7B 文本列四领域与平均、附表对应行改变。不能用 v1 数字称当前 v2；原版日归属不改。 |
| [2403.18802v2](https://arxiv.org/pdf/2403.18802v2) | PDF vs [v1](https://arxiv.org/pdf/2403.18802v1) 第 1/4/5 节在显著位置补「众包」限定、同意率及争议子样本指标未变。此前 [v1 日报](../../../03/29/README.md)已有这个证据边界；没有落到新的实际 evaluator、监督或采用变化，不重复收录。 |
| [2310.12558v2](https://arxiv.org/html/2310.12558v2) | 核 [v1](https://arxiv.org/html/2310.12558v1) 原件的 RQ1/RQ2 与 retrieval+explanation 试验：关于依赖与对照的关键 cohort、数值与反侧已有，没有把标题整形当成新增。 |
| [2311.09060v2](https://arxiv.org/html/2311.09060v2) | 标题加副题、正文重排；[v1](https://arxiv.org/html/2311.09060v1) 已有 INJ 与 DEL 且已比较定位法，未将两 benchmark 的并列当作新设计。 |
| [2311.09336v3](https://arxiv.org/html/2311.09336v3)；[2312.17044v4](https://arxiv.org/html/2312.17044v4) | 核 v2/v3、v3/v4 可读方法与标题/图表；前者无新的精炼机制，后者正文未添位置外推反例；转换说明不是提交者论文。 |
| [2402.10962v2](https://arxiv.org/html/2402.10962v2) | 旧 [v1](https://arxiv.org/html/2402.10962v1) 用 persona 术语已含 16-turn 同一协议、split-softmax 与以 MMLU 下降校准的对照，v2 改 instruction 的表述和结构；不作新防御或模型权限保证。 |
| [2403.18760v2](https://arxiv.org/html/2403.18760v2)；[2404.01258v2](https://arxiv.org/html/2404.01258v2) | v2 对前次同窗外首版的目标分解或视频 reward 代理没有新的实测边界，报告归属不搬移。 |
| [2404.00462v2](https://arxiv.org/html/2404.00462v2) | v1 已有图像状态恢复与两模拟器的 FPR/F1，对 v2 Tables I–VI 的重排与 exposition 不冒认新的真实闭环安全实验。 |
| [2312.02139v2](https://arxiv.org/pdf/2312.02139v2) | v1 HTML 无可用全文，最终重传并提取 [v1 PDF](https://arxiv.org/pdf/2312.02139v1) 与 v2 PDF。FIDs 和主机制已有，新增 §5.7/Table 9 固定 NFE/window 算量对照及 §5.8 指导尺度讨论，纳入重要修订。 |

## 每日来源不可混同的原始字段

| 来源 | 入口、结果与停止点 |
| --- | --- |
| OpenAI | [RSS](https://openai.com/news/rss.xml)把 04-02～04-05 的 `pubDate` 转成北京日，返回 04-02 [Harvey](https://openai.com/index/harvey)、04-04 [fine-tuning API](https://openai.com/index/introducing-improvements-to-the-fine-tuning-api-and-expanding-our-custom-models-program)、04-05 [Klarna](https://openai.com/index/klarna)，目标日无条目；不要以页面索引后来推荐替代该日发布。 |
| Anthropic | [Research](https://www.anthropic.com/research)及 [News Alignment](https://www.anthropic.com/news?subjects=alignment)用 03-25 测试政策、04-02 可靠性发布的原帖日期定界；不把窗外安全研究复现或等价暂停来源扫入。 |
| Google | [DeepMind p9](https://deepmind.google/blog/page/9/)覆盖至 02 月，p8 作邻界，3/4 月 [Google Research Blog](https://research.google/blog/)分别以 03-29 最后一条、04-09 最早一条定界；[Pub](https://research.google/pubs/)只按本窗题目及研究线索定点。Google Research 跨语音检索由 arXiv New 组入窗，同家族[后期会议原文](https://aclanthology.org/2024.iwslt-1.4/)仅核身份。另核 SAFE v2 的确切日期和差分。 |
| Meta | [Blog p8](https://ai.meta.com/blog/?page=8)及 [FAIR](https://ai.meta.com/research/)以 [SceneScript](https://ai.meta.com/research/publications/scenescript-reconstructing-scenes-with-an-autoregressive-structured-language-model/) 和 [OpenEQA](https://ai.meta.com/blog/openeqa-embodied-question-answering-robotics-ar-glasses/)夹边，限定日期的原站技术标题检索未返回目标日相关发布；未将其当全站证明。 |
| Qwen | [p8](https://qwenlm.github.io/blog/page/8/)列出的 [32B 技术文](https://qwenlm.github.io/blog/qwen1.5-32b/)保留原 `2024-04-02T13:33:00+08:00`。精确 [base commits](https://huggingface.co/api/models/Qwen/Qwen1.5-32B/commits/main)中 04-01T06:19:21Z 的 [初树](https://huggingface.co/Qwen/Qwen1.5-32B/tree/cc39bee3cac5afabfbdcb43b0d1a98c87b409c33)只有属性，[本窗树](https://huggingface.co/Qwen/Qwen1.5-32B/tree/56dd2290e7e0b79e7348bd8cf66af4f855418936) 04-03T09:03:04Z 附 17 分片、索引与 config；随后 README 04-03T20:06:06Z 已是下一北京日。[chat history](https://huggingface.co/api/models/Qwen/Qwen1.5-32B-Chat/commits/main)对应附件 04-03T20:10:45Z 也在北京 04-04。只证明可回查的提交快照，不推断仓库权限变更时刻；base 附件没有另披露新架构或评测，旧技术文不重跑。 |
| DeepSeek | [站点](https://www.deepseek.com/)、[更新日志](https://api-docs.deepseek.com/updates/)、[DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math)与[V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)只能查具名窗外边界：V2 is 05-06。缺旧日原始公告索引。 |
| Moonshot | [Blog](https://platform.kimi.com/blog)及 [Kimi Blog](https://www.kimi.com/blog/)的相关旧端是 05-29 API / 06-26 Mooncake；[组织搜索](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A%3C%3D2024-04-03&per_page=8)一页共 6，定点切换 `awesome-moonshot-api`、`MoonshotAI-Cookbook` 及两 Koishi 仓 commits，`since=2024-04-02T16:00:00Z&until=2024-04-03T15:59:59Z&per_page=10` 均空；不等研究站历史。 |
| Z.ai | [研究目录](https://www.zhipuai.cn/zh/research)、[官方更新](https://docs.z.ai/release-notes/new-released)旧段不足；[GLM-4](https://github.com/zai-org/GLM-4)与 [CogView3](https://arxiv.org/abs/2403.05121)只辅助日期边界，没有本窗技术发布可交叉证实。 |
| Seed | [论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)原始回包 `x-tt-locale: US` 为 token 0/20/40、19/18/10 条、API total 52、40 后 `next_page_token=""`；末页 03-20 Magic-Me / 04-09 Magic-Boost 夹目标日。[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) token 0/20，2/0 条、total 31，第二页终止。逐页以 `ArticleMeta.PublishDate` 转到北京 04-03 无卡片，不把 5/29 条差额当已查，也不把目录卡片当正文首发。 |
| ERNIE | [技术入口](https://ernie.baidu.com/blog/zh/)与[可见研究目录](https://ernie.baidu.com/zh/research/)旧端 2025 代际；[Paddle 旧项目](https://github.com/PaddlePaddle/ERNIE)及[百度 2024 Q1 原件](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)只提供模型/季度线索，无法解析目标日。 |
| MiMo | [MiMo](https://mimo.xiaomi.com/)、[首代仓](https://github.com/XiaomiMiMo/MiMo)与 [2505.07608](https://arxiv.org/abs/2505.07608)定界到 2025 年 5 月，不推断小米其他研究。 |
| MiniMax | [英](https://www.minimax.io/blog)、[中](https://www.minimax.cn/blog)、[Agent Tech Blog](https://code.minimax.io/docs/techblog)的相关历史末端未到 2024-04。定点按目标日查询官方技术条目、验证 [MiniMax-AI](https://github.com/MiniMax-AI)官网公开仓入口；以未恢复旧目录收口。 |
| Stability AI（表外） | [官方原帖](https://stability.ai/news-updates/stable-audio-2-0)和[该帖原 JSON](https://stability.ai/news-updates/stable-audio-2-0?format=json) `item.publishOn=1712145935611`，UTC 04-03 12:05:35、北京 20:05:35； `updatedOn` 2024-10-14，不当成首发。与 [Stable Audio Open 研究原帖](https://stability.ai/news-updates/stable-audio-open-research-paper)区分：后者另一训练人口与条件，不能代替 2.0。 |
| 补检 | 按目标日及前后一天定点查有明显讯号的官方域、作者 Hub 提交与项目页；Octopus [早期模型仓](https://huggingface.co/NexaAI/Octopus-v2/commits/main)有 3 月上传与 4 月 1 日卡片，不能给同核心正文提前改期。OpenAI 状态条 [首次事故时刻](https://status.openai.com/incidents/g7k3xb8xx9s2)为 UTC 04-03 晚、北京 04-04，不展开。 |

原始切片已定界，未据机构回包缺失构造零命中。重开条件与作者完成状态见 [日报](../../04/README.md)。
