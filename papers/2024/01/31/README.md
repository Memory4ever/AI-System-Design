# Daily Research — 2024-01-31

**规范：** V3
**窗口：** 2024-01-30 ～ 2024-01-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T19:08:04+08:00

## 1. 结论

从 01-30 官方公告恢复 1,052 个原始位置，按登记主题处理候选、修订和具名排除。36 项候选已独立验收（22 项深入、14 项标准）；Books 为 4 项已有覆盖、31 项仅报告、1 项整合（IDS [独立写后通过](../_sources/daily-20240131/INDEPENDENT_BOOKS_POST.md)）。多跳 Hits@K 不等证据全覆盖；多面板题需区分邻图干扰、目标像素预算与带答案信息的提示；工件修订不改原权重发布日期。CO2、OGEN 的早稿差分和机构缺档均列为外部保留，不计入候选或覆盖证明。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml)，解析发布日期并换算北京时间；01-30 无索引记录，相邻记录在 01-25 与 01-31 | 已检查 | 结论限官方公开 feed |
| SRC-ANTHROPIC | [当窗 Research](https://web.archive.org/web/20240130071148id_/https://www.anthropic.com/research)及[紧邻回放](https://web.archive.org/web/20240130182654id_/https://www.anthropic.com/research)，可见文章最近日期均为 01-14 | 已检查 | 限当时可读 Research 索引 |
| SRC-GOOGLE-AI | [Google Research 一月博客](https://research.google/blog/2024/01/)无 01-30；[DeepMind 精选目录](https://deepmind.google/research/publications/page/6/)邻期日期不能代完整出版目录 | 受阻 | 缺按日期可核的同期论文档或 01-30 作者原件 |
| SRC-META-AI | [Code Llama 70B Instruct 工件的当窗修订](https://huggingface.co/codellama/CodeLlama-70b-Instruct-hf/commit/d1ff2ed5069019bccd91ca07932547a0ff7888c2)见 §4；原权重发布为窗外 | 受阻 | 兼容性变更已核，缺本窗机构技术档 |
| SRC-QWEN | [01-30 官方 Blog 归档](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)，五篇有日期，最新 01-25 13:33 +08:00 | 已检查 | 仅当次所见档；不推断抓取后更新 |
| SRC-DEEPSEEK | Coder 与 DeepSeek-LLM 两个作者仓库的当窗 GitHub API 日期切片均失败 | 受阻 | 403 不作空结果，需当窗定版作者目录或发布原件 |
| SRC-MOONSHOT | [同期主页回放](https://web.archive.org/web/20240129143743id_/https://kimi.moonshot.cn/)只有应用壳；[平台回顾](https://platform.kimi.com/blog/posts/kimi-latest)明确公开公测为 01-31 | 受阻 | 缺 01-30 作者技术稿或定日开发者公告 |
| SRC-TENCENT-HUNYUAN | 用户暂停 | 不适用 | 未查询 |
| SRC-ZAI | [官方纪要](https://www.zhipuai.cn/zh/news/8)为 01-16 GLM-4，日期补检未得 01-30 技术原件 | 受阻 | 需有同期日时标的 Research/GLM 档或具名稿 |
| SRC-BYTEDANCE-SEED | [官方 2024 分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)读到末页，可见论文和博客实体没有 01-30 条目 | 受阻 | 实体数与声明总数不符，CN 论文为空 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)和同日官方域主题补检未恢复技术索引，后来的文章不能回填 | 受阻 | 需同期文心目录或 01-30 作者原稿 |
| SRC-XIAOMI-MIMO | [公司报告 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)：MiMo 首发 2025-04 | 不适用 | 仅 MiMo |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)未恢复同期切片，[发行人公司历史 p.2](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100318.pdf#page=2)只有 abab6 月级记录 | 受阻 | 需 01-30 官方技术稿或当时日级索引 |
| SRC-ARXIV | [三段实档](https://web.archive.org/web/20240130060316id_/https://arxiv.org/list/cs/new)，三段至 #1052，登记类别的主题、版本和代表排除见[发现记录](../_sources/daily-20240131/DISCOVERY.md#作者收束) | 已检查 | 主题筛选，不称逐篇全文；CO2/OGEN 的早稿差分见 §5 |
| SRC-OPENREVIEW | CO2 [同论坛历史导出](../_sources/daily-20240131/DISCOVERY.md#co2-同一-forum-的早期摘要线索)和 OGEN [同论坛同期导出](../_sources/daily-20240131/DISCOVERY.md#b-批作者更正)均有 2023-11 的评审及同核心摘要；论坛原件未恢复 | 受阻 | 导出不是官方首版全文；需可验公开日期的同论坛正文、同期作者原件或能定位所需差分的等价原证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MultiHop-RAG v1](https://arxiv.org/html/2401.15391v1) | 2024-01-30 | 用带多段支持标签的查询，分开衡量检索与给定参考证据后的回答；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因) |
| [CRAG v1](https://arxiv.org/html/2401.15884v1) | 2024-01-30 | 给返回证据显式评分并以失败等级路由不同后续证据路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#缺证据受干扰与前提未知需要不同恢复路径) |
| [Iterative Data Smoothing v1](https://arxiv.org/html/2401.16335v1) | 2024-01-30 | 用迭代软标签改变有限训练中稀观察对的更新，分验偏好拟合与后续策略优化；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#reward-model-怎样学习相对判断)，[独立写后通过](../_sources/daily-20240131/INDEPENDENT_BOOKS_POST.md) |
| [WRAP v1](https://arxiv.org/html/2401.16380v1) | 2024-01-30 | 把同源平行改写作为可控制的预训分布，独立计教师生成与学生训练；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 合成数据](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) |
| [FastGen v3](https://arxiv.org/html/2310.01801v3) | 2024-01-30 | 重要修订：新增端到端时延与 profiling 成本；原显存对照未变；不重复评分 | 深入完成 | 仅报告：历史 kernel 配置的有限佐证，不引入新状态机制 |
| [An Open Source Data Contamination Report for Large Language Models v3](https://arxiv.org/html/2310.17589v3) | 2024-01-30 | 重要修订：收窄 exact match 的误检陈述，不再由本文评价支持旧说法；不重复评分 | 深入完成 | 仅报告：措辞与证据边界纠正，无新测量或协议 |
| [WebVoyager v2](https://arxiv.org/html/2401.13919v2) | 2024-01-30 | 重要修订：纠正与 SeeAct 的动态网站评估差异；不重复评分 | 深入完成 | 仅报告：撤销原排他性说法，非新 Agent 或评测实现 |
| [Code Llama 70B Instruct 工件修订](https://huggingface.co/codellama/CodeLlama-70b-Instruct-hf/commit/d1ff2ed5069019bccd91ca07932547a0ff7888c2) | 2024-01-30 | 重要修订：固定输入序列化和导出配置的差额；不重复评分 | 深入完成 | 已有覆盖：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md#从字符串到结构化接口) |
| [Unlearning Reveals the Influential Training Data v1](https://arxiv.org/html/2401.15241v1) | 2024-01-30 | 用有限扰动近似剔除数据组重训，比较归因次序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不认作删除证明或真实来源审计 |
| [SkipViT v1](https://arxiv.org/html/2401.15293v1) | 2024-01-30 | 保存跳过中间块的 token，后层放回原位，比较训练吞吐与精度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像分类，不外推到语言推理 KV |
| [DreamCatcher / RLKF v1](https://arxiv.org/html/2401.15449v1) | 2024-01-30 | 分开可探测的知识状态、表达可信度和问答结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：探针标签不是事实或安全保证 |
| [ENGINE v1](https://arxiv.org/pdf/2401.15569v1) | 2024-01-30 | 冻结 LLM 语义层并用图侧路径训练与提前退出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图节点分类计时与通用生成无关 |
| [Peer Review Evaluator v1](https://arxiv.org/html/2401.15641v1) | 2024-01-30 | 先按资格题选评审再聚合，与人评相关性分报；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评审同源误差与成本未消除 |
| [YODA v1](https://arxiv.org/html/2401.15670v1) | 2024-01-30 | 以反馈后再作答的轨迹替代只训练标准答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：算术任务与有限教师/课程对照 |
| [CompAgent v1](https://arxiv.org/html/2401.15688v1) | 2024-01-30 | 用规划、合成、验后反馈分担组合生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分榜得分不代表每个局部都保真 |
| [MoE-LLaVA v1](https://arxiv.org/html/2401.15947v1) | 2024-01-30 | 先对齐模态再稀疏化，用训练阶段消融区分两个问题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：激活参数不等驻留、通信或成本 |
| [HEQuant v1](https://arxiv.org/html/2401.15970v1) | 2024-01-30 | 隐私推理按可解码表示和实际通信测量，而非只看量化位宽；2 + 2 + 2 = 6 | 深入完成 | 仅报告：限定威胁模型和视觉负载 |
| [Mobile-Agent v1](https://arxiv.org/html/2401.16158v1) | 2024-01-30 | 用设备截图感知，分别评任务成功和人机步数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：授权实验场景，不推广自主操作 |
| [Tradeoffs Between Alignment and Helpfulness v1](https://arxiv.org/html/2401.16332v1) | 2024-01-30 | 受控防御干预必须并验目标行为与一般能力；2 + 2 + 2 = 6 | 深入完成 | 仅报告：无跨模型安全保证，仅聚合结果 |
| [Scaling Sparse Fine-Tuning v1](https://arxiv.org/html/2401.16405v1) | 2024-01-30 | 分计稀疏更新的选址、优化状态、激活与时延；2 + 2 + 2 = 6 | 标准完成 | 仅报告：微调显存结论受 checkpoint 配置影响 |
| [MiniDisc v3](https://arxiv.org/html/2205.14570v3) | 2024-01-30 | 重要修订：新增 LLaMA2-7B/Alpaca 的任务特定蒸馏和 MMLU 对照；§4 补母事件审阅，不重复评分 | 深入完成 | 仅报告：局部压缩和蒸馏耗时不代线上吞吐 |
| [Seer v3](https://arxiv.org/html/2303.14897v3) | 2024-01-30 | 重要修订：新增 EPIC-Kitchens-100 切片和局部窗口时间注意力行；§4 补母事件审阅，不重复评分 | 深入完成 | 仅报告：视频质量不是控制器可靠性 |
| [AdaStop v2](https://arxiv.org/pdf/2306.10882v2) | 2024-01-30 | 重要修订：补 Atari 描述性区间的统计目标、跨游戏异质性与多重性辨析；§4 补母事件审阅，不重复评分 | 深入完成 | 仅报告：按交换性与预算解释，不采用为任意 seed 的提前停止 |
| [REX v2](https://arxiv.org/html/2307.08962v2) | 2024-01-30 | 重要修订：新增 Reflexion 准确率与调用量对照；§4 补母事件审阅，不重复评分 | 深入完成 | 仅报告：符号规划与算术，不导出一般自治能力 |
| [Bayesian Low-rank Adaptation v4](https://arxiv.org/html/2308.13111v4) | 2024-01-30 | 重要修订：补强独立 LoRA ensemble 基线和运行代价；§4 补母事件审阅，不重复评分 | 深入完成 | 仅报告：校准、准确率与成本分开比较 |
| [Breaking Through ICL Learning Plateaus v2](https://arxiv.org/html/2309.06054v2) | 2024-01-30 | 重要修订：补受控语言标签映射试验与分层探针对照；§4 补母事件审阅，不重复评分 | 深入完成 | 仅报告：有限重标任务，不称一般涌现定律 |
| [Time-LLM v2](https://arxiv.org/html/2310.01728v2) | 2024-01-30 | 重要修订：明确预测跨度，新增 QLoRA 质量对照与附加基线/任务，未重跑成本；§4 补母事件审阅，不重复评分 | 深入完成 | 仅报告：冻结语言模型的时间序列任务 |
| [Hallucinations in Pruned LLMs v2](https://arxiv.org/html/2311.09335v2) | 2024-01-30 | 重要修订：新增配对人评检查自动忠实度指标反例；§4 补母事件审阅，不重复评分 | 深入完成 | 仅报告：经选择的小样本人评不可推广 |
| [Differentially Private Few-Shot Generation v2](https://arxiv.org/html/2309.11765v2) | 2024-01-30 | 重要修订：补经验隐私聚合对照及离线生成费用估算，无新形式保证；§4 补母事件审阅，不重复评分 | 深入完成 | 仅报告：单模型 1-shot 对照和历史费用估计 |
| [Zero-Shot Recognition Granularity v2](https://arxiv.org/html/2306.16048v2) | 2024-01-30 | 重要修订：给 image/text 检索加真实描述人口对照；§4 补母事件审阅，不重复评分 | 深入完成 | 仅报告：类别层级与图文匹配不互签 |
| [Give Me More Details v2](https://arxiv.org/html/2305.16128v2) | 2024-01-30 | 重要修订：对源文档和摘要证据补 DAR 基线，分开归因和分类判分；§4 补母事件审阅，不重复评分 | 深入完成 | 仅报告：同 XFact/EFact 评价条件，不能代真实证据审计 |
| [Neural Network-Based Score Estimation v1](https://arxiv.org/html/2401.15604v1) | 2024-01-30 | 分解得分估计的逼近、优化和早停误差；2 + 2 + 2 = 6 | 深入完成 | 仅报告：两层网络与理论假设，不推真实扩散模型 |
| [DrBERT v1](https://arxiv.org/html/2401.15861v1) | 2024-01-30 | 用训练期预测头容量换取主编码器表现，分计训练与迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未隔离主计算预算与各修改 |
| [MAGBIG v1](https://arxiv.org/html/2401.16092v1) | 2024-01-30 | 用提示等价性、样本可检率与分组差异共同审计多语生成；2 + 2 + 2 = 6 | 深入完成 | 仅报告：聚合公平审计，不作总体人口推断 |
| [Security Code Review by LLMs v1](https://arxiv.org/html/2401.16310v1) | 2024-01-30 | 将人工确认的防御告警与一般代码意见分开计；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只用防御聚合，不授权替换代码安全复核 |
| [MultipanelVQA v1](https://arxiv.org/html/2401.15847v1) | 2024-01-30 | 固定问题，分别比较完整面板、只留目标的原画布和单图裁剪，并对背景、布局和目标大小分报；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知目标的受控视觉交付诊断，不验证线上裁剪选择 |

## 4. 证据与知识整合

### [MultiHop-RAG v1](https://arxiv.org/html/2401.15391v1)

v1 §§2.3、3、4/Table 5–6：从 609 篇英文新闻构造支持证据，检索实验排除 null、256-token chunk、先取 20 个再重排。voyage-02 的 Hits@10 由 0.6506 至 0.7467，Hits@4 由 0.4619 至 0.6625；[作者可读评估脚本固定版本](https://github.com/yixuantt/MultiHop-RAG/blob/c1c1287aa60a94acf9c4d20c891c9cd611a0f6e8/retrieval_evaluate.py#L13)用任一参考证据的包含条件置 hit，不能称全部支持齐备；未核脚本就是论文当时运行版本，未复现。生成侧 GPT-4 用 top-6、至多 2048 tokens 得 0.56，参考证据条件得 0.89，但后者排除 301 个 null，差值不归因于检索。应另报同一有答案人口的 paired 对照和全部必要支持交付率。硬件与 API 费用：Not Disclosed。[Ch66 阶段级归因](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因)不把独立检索与生成指标拼成系统能力；[Ch76 证据交付/消费人口](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口)已有固定题目/reader 对照，保留本次指标误用反例即可。

### [CRAG v1](https://arxiv.org/html/2401.15884v1)

v1 §§4–5：T5-large 对 question-document 逐一估相关性，任一超过上阈触发内部 refine，所有低于下阈转外部补检，其余混合。相关性门槛不是证据充分性、真实性或信任边界；不能以一份高分替代多跳完整性。Table 1 同 SelfRAG-LLaMA2-7B 的 PopQA RAG 40.3、CRAG 59.3；ARC 上附加 CRAG 后 Self-RAG 67.3→67.2。Table 2 去掉一个动作后改变分流，不是固定人口的模块效应；普通 LLaMA2-hf-7b 的 CRAG 主表 39.8、消融表 47.3，不能合并取差。未验证线上搜索的权限、漂移、时延与总查证成本。[AGENT-RAG「缺证据、受干扰与前提未知需要不同恢复路径」](../../../../books/part-07-agent/76-rag.md#缺证据受干扰与前提未知需要不同恢复路径)已有 classifier 只选过滤/重检索、不签 claim 真值的同一设计限制；CRAG 的三档具体阈值不替换现文。

### [Iterative Data Smoothing v1](https://arxiv.org/html/2401.16335v1)

v1 §§2–3：稀少比较可能使无界 MLE 的差值发散。Algorithm 1 先用现有标签更新 RM，再将更新后的预测按比例混回标签，下一轮使用。[§3.2.2 的两臂分析](https://arxiv.org/html/2401.16335v1#S3.SS2.SSS2)将该对比较的有效 RM 步幅与标签更新步幅分开；若前者小且训练有限，差值可能仍近初始化，并不是把已偏离的差值拉回，也可能保留初始偏差。Theorem 3.3 的有限时结论另设标签累计更新慢、该对 RM 累计更新快，讨论接近经验比例，不证明稀观察、小样本真实偏好或共享参数下的逐对保证。且 Eq. (5) 在经验偏好全为同一方向（原式的 `μ=1`）时，任意有限差值和与其预测一致的软标签都是稳态（作者侧代入核验），不采用无条件唯一稳态说法。

Fig. 2 为 60 samples、10/20 arms、单随机种子，作者保留 bounded reward 下 pessimistic MLE 的适用性。Figs. 3–4 用同源训练的 6B RM 按 BTL 重标 HH；Pythia 125M policy 用 PPO 对比 125M/1B/3B RM，评估奖励仍是代理，每轮用验证集回选 checkpoint，不是独立人评。

按[独立 PRE](../_sources/daily-20240131/INDEPENDENT_BOOKS_PRE.md)，已在 [TRAIN-RLHF「Reward Model 怎样学习相对判断」](../../../../books/part-04-training-system/31-rlhf.md#reward-model-怎样学习相对判断)的同图比较之后、分数算例之前写入一段：低频对的有效奖励拟合步幅若远小于标签更新步幅，有限训练中可能保留初始差值和初始错误；以未参与回写的独立偏好按频次分层，与可信固定标签对照，不达标则保留固定标签。只整合奖励拟合边界，不采用普遍收敛、真实偏好或策略质量保证。[独立 POST 已通过](../_sources/daily-20240131/INDEPENDENT_BOOKS_POST.md)，只覆盖该段实际正文和前后衔接。

### [WRAP v1](https://arxiv.org/html/2401.16380v1)

v1 §§3–7/Table 1–2：冻结 Mistral-7B，最多以 300 tokens 片段做平行改写；1:1 原文/改写并非所有表行。约 1.3B decoder 的 Table 1，Half C4（85B 原 tokens）平均 47.4，Synthetic+C4（85B 原 tokens）49.4；按作者报告 WRAP 三次平均。Real Tok 数原始语料来源，不代替等消耗量；TruthfulQA 中 Synthetic-only 44.0、混合 40.6，平均改善不表示逐任务单调。XL 默认 1M tokens/step、300k steps、序列最长 1024，不套到所有表行。§7.1 单 A100/Mistral 约 3M gen tokens/h；作者给 85B 约 25k GPU-hours、一次学生训练约 6k，按段落给的吞吐与 token 数简单复算量级分别约 28k 和 10.7k GPU-hours，口径不完全闭合，不作为实测或盈亏平衡点。[TRAIN-DATA 合成数据节](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) 中「生成器的大小也不能脱离生成要求单独选择」两段已绑定生成器、来源切片、原文/合成配比，分验语义保真和训练效用，并把训练 token、去重后的数据量与生成总成本分开；本次留历史对照和成本冲突，不把改写称为独立新内容或净节省。

### [FastGen v3](https://arxiv.org/html/2310.01801v3)

[母事件 v1 §§3–5/Figs. 2、4–5、Table 1](https://arxiv.org/html/2310.01801v1)用 prompt 期各 head 的注意力保留代理，在全缓存与固定策略之间选择；对照任务质量和缓存量，而不把注意力累计或模型提出的配置当真实长期语义。母事件首次评分 2 + 2 + 2 = 6，不移日期。[v2 §5.2/Table 1](https://arxiv.org/html/2310.01801v2#S5.SS2)与 v3 Table 1 的显存数值相同；v3 新增 §§5.3–5.4、Tables 2–3，核端到端时延与 profiling 代价而非另发机制。同 NVIDIA V100、Llama 1-7B，batch=1，prompt/gen=32/512，HF、DeepSpeed、FastGen 分别 13.35/11.58/11.21s；同 batch 且生成 16,384 时为 799.14/435.74/359.83s；batch=16、512/512 三者均 OOM。只计 prompt encoding 到生成结束、非在线队列；FastGen 另改 DeepSpeed kernel，不能把整个差额只归 KV 保留数。v3 §5.4 的 Llama 1-65B profiling 0.11s 是另一组测量，不能从 7B 时间表扣除；线上并发/SLO 和 Table 2 精度未单独确认。仅记录压缩需要配对运行证据的历史版本增量，既不迁移倍率也不改 Books。

### [WebVoyager v2](https://arxiv.org/html/2401.13919v2)

[v1 原证据判断](../27/README.md#webvoyager-v1)已区分 v1 的终态人评、自动判分与一致率。对读 [v1](https://arxiv.org/html/2401.13919v1) 与 v2 Related Work，删去将 SeeAct 说成主要是离线快照的对比；[SeeAct v1 §§3.4、4.2](https://arxiv.org/html/2401.01614v1#S3.SS4) 已分别声明离线和在线评价，人工 grounding 只是 oracle 条件。不能把两篇论文的动态环境、人类参与、任务集及评分口径混成直接胜负。此次改动修正对比范围，不是新的结果、人类操作授权或实现。

### [An Open Source Data Contamination Report for Large Language Models v3](https://arxiv.org/html/2310.17589v3)

[母事件 v1 Tables 1–3/Fig. 3](https://arxiv.org/html/2310.17589v1)把六个选择题任务中输入/标签重合的代理信号与按切片重算性能分开；切片难度和规模不同，未知实际训练集，不能从组间差归因污染。以评估人口和训练摄入的隔离为贡献首次评分 2 + 2 + 2 = 6，不移母事件。对读 [v2](https://arxiv.org/html/2310.17589v2) 与 v3 的匹配方法段。v2 把 exact match 在该流程下的误报和漏报并提；v3 收窄为可能漏报，保留后面用于限制近似检索误报的条件。段落与表格比较未见量化指标或控制改变，不推出 exact match 不会误报。只记防御性审计边界纠正，不采用为新规则、污染率或因果结论。

### [Code Llama 70B Instruct 工件修订](https://huggingface.co/codellama/CodeLlama-70b-Instruct-hf/commit/d1ff2ed5069019bccd91ca07932547a0ff7888c2)

原 [01-29 固定发布卡及具名筛选](../_sources/daily-20240130/DISCOVERY.md#当窗机构与早稿定点)已核作为三种规模工件的实际发布，不含受控的新机制，未准入评分；元数据编辑不是对母事件再给分。取[提交时间字段](https://huggingface.co/api/models/codellama/CodeLlama-70b-Instruct-hf/commits/main)：模板更新是 01-29 20:37:56Z（01-30 04:37:56 BJT）；后继[配置提交](https://huggingface.co/codellama/CodeLlama-70b-Instruct-hf/commit/80509039a782cc64ad437e054074324032d754e8)为 22:55:30Z（01-30 06:55:30 BJT）。前者在三个 tokenizer 文件中把回合分隔符改为按添加 token 配置识别，并加入角色序列化和合法次序条件，不是扩权或语言模型更新；后者只把 `max_position_embeddings` 从 2048 改为 4096。未见权重改动，未核各运行时截断策略、吞吐或长上下文质量；不要把字段解释成上下文翻倍的实测。核 [Meta 原仓库同一 release 的实现差分](https://github.com/meta-llama/codellama/commit/1af62e1f43db1fa5140fa43cb828465a603a48f3.patch)可见原生序列化也处理角色和回合，但各框架的可选系统消息、结束标记与模板并非由名字保证等价。[Ch74「从字符串到结构化接口」](../../../../books/part-07-agent/74-prompt.md#从字符串到结构化接口)已有对实际上送序列化和回归条件定版的原则；仅留工件修订证据，不重复新增章节。

### [Unlearning Reveals the Influential Training Data v1](https://arxiv.org/html/2401.15241v1)

New #59。§§3–4 用训练后局部扰动近似逐数据组剔除重训；§5.1/Fig. 2、Tables 1–2 用 T5-XL 3B，合成设置 A/B 各含四组训练和一组测试，每套 256 条，四次重复。Table 2 按方法分别标准化，A 中 UnTrac 与重训前两位相同、末两位互换。近似相对排序不等同因果量值，梯度和多步更新有成本，合成置信区间不代表现实语料；不能当作删除证明、成员审计或实际遗忘完成。

### [SkipViT v1](https://arxiv.org/html/2401.15293v1)

New #84。Method 把跳过中间块的补丁 token 保留并在后层原位接回，不是删除后重建。Table 1 在 8×Ascend 910A 32GB 上从头训练 ImageNet1K ViT-small，选定行的训练吞吐由 4,503 到 5,098 samples/s，Top-1 70.17% 到 70.16%；更快的 5,227 行为 69.4%。Table 3 同两层各 30% 条件下，0/15 warm-up epochs 对应 67.18%/69.73%。这些是训练吞吐与精度折中，不是推理时延、普遍无损或语言 KV 结论。

### [DreamCatcher / RLKF v1](https://arxiv.org/html/2401.15449v1)

New #145。§§3–5/Fig. 2、Tables 1–4 分测探针、自动判分与人工、以及训练后的任务结果；Table 1 的正类是正确，不可把 precision 读成捕获幻觉的比例。探针有十次重复，不等于奖励优化多随机种子。Table 4 的 zero-shot greedy TruthfulQA 下 Qwen-chat-14B 为 43.7→49.1，Llama2-chat-13B 为 21.5→20.9；代理结果不保证新知识识别或未知问题上的安全回答。

### [ENGINE v1](https://arxiv.org/pdf/2401.15569v1)

New #207。PDF §§3.2–3.3、4.5 以各层语言表示接图侧模块，提前退出时不算后续深层。Tables 2、4 的 Cora 完整/Early 为 91.48%/90.41%，90/15 秒是全部测试样本的耗时，不是单请求延迟。Table 3 OGBN-ArXiv 的缓存训练另计，不用该硬件和 batch 解释测试计时。只证节点分类的条件计算，不把预计算、图存储和在线生成吞吐混同。

### [Peer Review Evaluator v1](https://arxiv.org/html/2401.15641v1)

New #237。§§3.2、4.1–4.5 以人标资格题选评审并定聚合权重，再评测试摘要。Table 2 的 100 条 XSum 上，完整 PRE、去 GPT-4、GPT-4 单评的 pairwise precision 分别为 0.7443/0.7328/0.7369；五级 pointwise Kendall 为 0.3452/0.3271/0.3098。去 GPT-4 仍有相关，但不在所有指标上胜过单评。资格人标与评审调用另计，判断条数不是 API 账单；不证误差独立、无偏或换任务稳定性。

### [YODA v1](https://arxiv.org/html/2401.15670v1)

New #251。§§3–4/Fig. 2、Tables 1–2 用 GPT-4 担任两个合成角色，生成原答、反馈和再作答轨迹后微调 LLaMA2-7B；不是测试时调用教师。同一批种子题下，AI-SFT→YODA 的 zero-shot CoT 最终答案准确率在 GSM8K 为 43.06%→60.07%、MATH 为 7.12%→17.10%；GT-filter 另列。消融改变课程内容及训练条数，不配平总 token、教师调用或有效样本质量，不证普适课程或等成本收益。

### [CompAgent v1](https://arxiv.org/html/2401.15688v1)

New #261。§§3–4 在生成前分解对象与关系，选工具合成，再按局部核验反馈。Table 2 的 Complex 分数从 layout-to-image 的 0.4387 到加 planning 的 0.4642、再加 verification 的 0.4863，后两者 Texture 同为 0.7916。人工反馈是可选路径，Fig. 7 仅给定性示例，无 Tables 1–2 的全样本使用或单独配平收益证据。工具、外部资源及反馈均有成本，自动属性分不代完整语义或身份保真。

### [MoE-LLaVA v1](https://arxiv.org/html/2401.15947v1)

New #378。§3.3/Fig. 2 先桥接视觉，再作多模态指令微调，最后训练稀疏专家与路由。Table 5 的并做、分阶段和 dense 路径在 GQA 上为 58.4/61.5/60.9，但同时改变冻结、训练阶段和数据配方，不单独归因给路由或顺序。Table 6(a) 的 FFN-only/All 为 20h/27h（8×V100-32G）、POPE 同为 87.0，只限该行；Fig. 3 的两阶段示意不替代整套训练。激活参数不代驻留、通信、线上时延或通用幻觉率。

### [HEQuant v1](https://arxiv.org/html/2401.15970v1)

New #393。§§3–5 分别核两方私有视觉推理的可恢复表示和密文通信，不能从普通量化位宽同比换算。Table 5 同 ResNet50/ImageNet 的 Cheetah/HEQuant Strategy 3 通信量为 2,454/654 MB；不拿 Fig. 11 的另一配置补同等时延倍率。协议评价用 2.2 GHz Xeon 和限速模拟 LAN/WAN；准确率、通信和协议耗时分读，不扩展到恶意环境安全保证、加密 LLM 或实时 SLA。

### [Mobile-Agent v1](https://arxiv.org/html/2401.16158v1)

New #454。§3/Table 2 在作者 Mobile-Eval 授权场景以截图为输入。三组整题成功（Su）为 0.91/0.82/0.82，完成比例（CR）为 98.2%/90.9%/91.3%；超过九成的是 CR，不是三组整题成功率。RE 首组为 agent/人工 4.9/4.2 步，不是端到端时延，也不证明人工路径最优。只采聚合评估，不将实例当设备权限、操作建议或部署保证。

### [Tradeoffs Between Alignment and Helpfulness v1](https://arxiv.org/html/2401.16332v1)

New #541。§§3–6/Thms. 1–2 把目标行为代理和正确答案概率分开，后者是依论文指定分布和初始条件的上界，不是有用性下界或实测下降曲线。Figs. 5/8 的 Llama 2 13B 防御聚合显示目标行为读数改善可伴随问答效用下降；MMLU 的选项子集归一化和完整词表概率不能互换。只留聚合结论，不据此给生产风险率或跨模型保证。

### [Scaling Sparse Fine-Tuning v1](https://arxiv.org/html/2401.16405v1)

New #576。§§3–4/Figs. 1–3 稀疏增量更新保留基础权重，另有索引、选址估算及优化状态的代价。Table 3 的 A100/Flan v2 Llama 2 7B，无 checkpoint 的 LoRA/SFT-AG 为 40/34 GB、30.5/33.4 s/step；启用后为 18/20 GB、42.5/44.8 s/step，SFT-AG 的显存优势反转。7B 的 SFT-MA 启用后为 17 GB、41.7 s/step；13B 启用后 LoRA/SFT-MA 同为 31 GB、耗时 64.0/70.9 s/step，不能跨变体和规模外推。Tables 1–2 的精度和任务混合不能用单一平均替代，不据训练表证明推理稀疏执行。

以下修订家族没有找到可复用的母事件评审，各按本节给出的原命题首次计设计 2、触达 2、持久 2，共 6 分；保留母事件日期，不为修订再计一次。

### [MiniDisc v3](https://arxiv.org/html/2205.14570v3)

Replacement #694。[v2 PDF §§3–4、App. K](https://arxiv.org/pdf/2205.14570v2) 已有共享中间教师、规模与效用权衡，以及 BERT/EncT5-xl 的 GLUE 对照，并非 v3 首次跨进十亿参数。v3 Table 3 新增 LLaMA2-7B/Alpaca 的任务特定蒸馏，15% 档 KD/TA/MaxiDisc/MiniDisc 的 MMLU 为 25.6/26.1/26.8/26.9，未压缩底座 46.0；0.1 分不是统计优势。Table 4 的任务无关 BERT 及教师 GPU-hours 相对估计属另一设置，不能补成 7B 同成本或线上时延证据。

### [Seer v3](https://arxiv.org/html/2303.14897v3)

Replacement #747。[v2 §§3–5、Tables 1/7](https://arxiv.org/html/2303.14897v2) 已有逐帧文本条件、SSv2/Bridge 对照和三条时间注意力旧行。v3 Table 1 新增 EPIC-Kitchens-100，Seer FVD/KVD 为 271.4/1.40；SimVP 的 KVD 1.34，但输入分辨率及文本条件不同。v3 §5.5/Table 2 保留三条旧行，新增局部窗口自回归时间注意力 112.9/0.12（SSv2）。不同参考帧、预训练、输入条件和计算不配平；该消融和 Fig. 7 的 SSv2 人评都是视频证据，不验证物理状态或闭环安全。

### [AdaStop v2](https://arxiv.org/pdf/2306.10882v2)

Replacement #798。[v1 PDF §6.3/Fig. 2、Apps. G–H](https://arxiv.org/pdf/2306.10882v1) 已有组序贯置换、最大预算、MuJoCo 决策和预算，以及 Walker2d 提前接受示例。v2 Figs. 3/5 与 App. H.3 是 MuJoCo；Fig. 6/App. G 复用 Agarwal 的 Atari 数据，两列原 IQM 描述区间与一列多重比较校正区间讨论统计目标及跨游戏异质性，不是同预算头对头试验或加入新早停算法。组序贯 FWER 依赖独立运行、零假设下可交换及既定预算和比较集合；未拒绝不等效，提前接受也不由这一保证背书。历史用量和区间宽度不代表现有负载可节省多少运行。

### [REX v2](https://arxiv.org/html/2307.08962v2)

Replacement #810。[v1 §§3–4/Tables 1–2、4](https://arxiv.org/html/2307.08962v1) 已把历史反馈带回候选搜索，并报告简单奖励、两类任务的 REX 数值和行动多样性。v2 §5/Table 1 新列 Reflexion：Blocksworld 6 步 29.82%，高于所列 REX 变体的 14.91%/25.43%/20.17%；GSM8K 的 88.85% 低于 REX-UCL 的 90.44%。表中调用量阶数分别为 `3n` 和 `n×d`，不是等 token 预算或实测墙钟；RAP 只列调用阶数，不补算准确率。符号状态的可验证反馈不代表现实工具权限或通用搜索速度。

### [Bayesian Low-rank Adaptation v4](https://arxiv.org/html/2308.13111v4)

Replacement #829。[v3 Fig. 1 / Tables 1–3](https://arxiv.org/html/2308.13111v3)已有对 LoRA 参数后验作 Laplace 近似、读准确率/ECE/NLL 与早停；分类分布可信不等生成可信。v4 §5/Fig. 1 纳入 3 个独立微调 LoRA 的集成，不混同已有的一次训练取 3 个 checkpoint；作者在部分任务准确度见改善但 ECE/NLL 的改善有限。v4 §5.3/Table 4 单列 Llama2-7B、10K steps 的拟合成本，未同样验证多副本推理总价；不推出通用不确定性保证。

### [Breaking Through ICL Learning Plateaus v2](https://arxiv.org/html/2309.06054v2)

Replacement #839。[v1 Figs. 5–8](https://arxiv.org/html/2309.06054v1) 在合成图像标签任务上区分固定标签映射的参数学习和随机重标的上下文学习，训练混合可改平台期。v2 §§4–5/Figs. 5–8 加 SST 重标及 WordSelection 的受控语言试验；采用随上下文变动的标签映射并不是标准情感分类，也未证明任意文本任务由容量门槛触发同一机制。探针是可读信号，不直接授内部因果。

### [Time-LLM v2](https://arxiv.org/html/2310.01728v2)

Replacement #862。[v1 §§3–4、Tables 6–7、App. F/Table 12](https://arxiv.org/html/2310.01728v1) 已有冻结骨干、patch 重编程、ETTh1 的长度费用对照和 QLoRA 成本。v2 Table 1 明确 ILI 的预测步长为 24/36/48/60，其余为 96/192/336/720；Tables 6–7 数值未变，原 QLoRA 费用表移至 App. G/Table 18，不是重跑。实际增量是 App. F/Table 17 的质量对照和 App. D 的附加基线与任务：同 32 层 Llama，重编程/QLoRA 的常规 ETTh1-96 MSE 为 0.362/0.391，few-shot ETTm1-96 为 0.346/0.578。只按该设置比较预测质量，不由训练参数数推出总计算、时延或部署成本。

### [Hallucinations in Pruned LLMs v2](https://arxiv.org/html/2311.09335v2)

Replacement #915。[v1](https://arxiv.org/html/2311.09335v1) 已分别测摘要重合、通用困惑度与 HaRiM/SummaC 自动忠实度，不把重合当事实。v2 §3.7/Table 6 在自动指标最受益/最不受益的两个底座上新增人评，Mistral 7B 的语义贴近偏好原版 20、剪枝 12，Llama 2 7B 则 6 对 7，选择人口、人数与寡样本不支持整体排序。自动指标只作候选信号，不推剪枝能普遍减少幻觉或给部署授权。

### [Differentially Private Few-Shot Generation v2](https://arxiv.org/html/2309.11765v2)

Replacement #846。[母事件 v1 §4.2/Theorem 4.2、§5](https://arxiv.org/html/2309.11765v1) 已分别给出发布合成示例的形式隐私预算和下游任务质量，质量读数不能认证隐私；首次评分 2 + 2 + 2 = 6，不移日期。v2 保留该形式保证，新增 App. F/Table 15 的单一 Babbage、1-shot 防御聚合对照：表列四档预算的 AUC 为 50.53–50.58（按表的百分尺度），非私有参照为 81.84。只反映该评估设置，不代替形式隐私预算，也不推出跨任务或部署保护。App. G/Table 16 新增 DBPedia 单样本离线生成估价，按文中历史计价 Babbage $0.45、Davinci $18.09；不是线上请求实测、当前价格或总账单。仅报告两种新增证据及其边界，不采用攻击方法、复现细节或新增隐私保证。

### [Zero-Shot Recognition Granularity v2](https://arxiv.org/html/2306.16048v2)

Replacement #803。[v1 Tables 1–3](https://arxiv.org/html/2306.16048v1) 已分 ImageNet 叶类与祖先类、开放图文检索与层级传播，传播使用额外分类层次，不是无条件自然识别能力。v2 Table 3/Fig. 5 加 Localized Narratives 与原 COCO caption 独立列；单向图到文检索中，同 CLIP-B 的分数随正/负样本定义显著变化，不跨随机与诊断负例比较，也不合并成细粒度优越性。Table 2 仍是有固定层次的 ImageNet 标签人口，修订增量不代现实长尾类别的人评。

### [Give Me More Details v2](https://arxiv.org/html/2305.16128v2)

Replacement #784。[v1 Fig. 2/Tables 2–6](https://arxiv.org/html/2305.16128v1) 已在 XFact/EFact 区分搜索摘要、邻句和源文档；同一事实标签下证据冗余、可判性和分类分数不能合并。v2 Tables 4–5 补 DAR 等基线，不跨证据视图、数据分割或指标拼排名。§5.4/Table 8 对 XFact 一支 100 个译英样本做证据人评；取 5/10/15 句时，Semantic F1 为 14.36/21.94/17.83，Surface F1 为 12.18/23.17/15.27，而 Surface 召回为 7.89/28.55/48.77。证据召回随长度上升不代表 F1 或判决质量也上升；不外推到其它抽取器、任务或事实真值。

### [Neural Network-Based Score Estimation v1](https://arxiv.org/html/2401.15604v1)

New #220。§3/Lemma 3.1、Assumptions 3.2/3.4 等在指定的扩散和时间权重下把经验去噪目标写为回归，对受限参数化、核逼近和有限迭代分别约束。证明依赖两层网络、数据界及核回归条件；早停控制其中一项不是取任意 SGD 停点的保证。这里是估计误差链，不是大规模 denoiser 的训练成功、端到端生成或数据隐私证明。

### [DrBERT v1](https://arxiv.org/html/2401.15861v1)

New #330。§§2–4/Table 1 给 MLM 训练端额外预测层，主 encoder 与训练后迁移使用的结构分开。Table 2 是作者同设定重训的 8 项 GLUE，base 平均 BERT/DrBERT 86.04/86.36，部分单项持平或退；新增预测层和随机组合及可见关系一起改，不能全归于某一项。训练额外计算未由相同下游参数数抵消。

### [MAGBIG v1](https://arxiv.org/html/2401.16092v1)

New #428。§§3–4 定义语言内比较和可检脸人口；§6/Figs. 5–6、Table 2 分别报告两种多语图像模型的聚合偏差、文本图像对齐和达到固定可检测脸数的尝试量。间接表述可能让分组偏差汇总下降，却常让对齐下滑并生成更少可检样本；不能把筛余人口变化当公平必然改善。只保留聚合审计，不采用具体刺激或个体敏感归因。

### [Security Code Review by LLMs v1](https://arxiv.org/html/2401.16310v1)

New #530。§§3.1–3.2、§4/Table 3 的 549 个样本文件是三个模型实验的输入池，不是每列分母；返回并计分的响应数按条件变化，表中按发现与人工分级汇总，区分漏报和无关反馈。未证实文件级生产误报率、补丁质量或安全保证。只采用防御性报告质量与人工确认的汇总，不记录具体漏洞、提示、复现或有效利用。

### [MultipanelVQA v1](https://arxiv.org/html/2401.15847v1)

New #322。v1 §§3.2、4.1、4.3/Fig. 4 在合成题中固定同一问题，依次比较完整多面板、保留原尺寸画布及目标子图但移除邻图、裁成仅目标的单图。第一步主要改变邻图干扰，第二步还改变目标的像素分配与全局画布；作者观察多数受测模型在第一步改善更大，不把第二步当纯分辨率因果，也不外推到必须同时比较多个子图的问题。合成构造已用可单独答对的素材筛选；裁后答对不等于线上能定位正确目标。

Table 3 对目标大小、布局、背景及提示分别报告精度。GPT-4V 的有/无棋盘背景为 54.1%/59.7%；另一组同一合成人口的无/有 visual hint 为 59.7%/66.6%，该提示含真实答案相关信息，不是无特权的定位提示。两组是各自对照，不能拼为一次干预；移除背景对 MiniGPT-v2 则是 54.6%→51.4%，不能当通用增益。§4.4/Table 4 的编号及问题引用是另一个实验。§4.1/§6 使用脚本判分，必要时由 GPT-4 补判；未证明生产布局、多图关系、自动选区或端到端成本。工程上可用三路对照定位交付问题，真值未给定时保留整图和局部回读；[Ch75 视觉 Artifact 节](../../../../books/part-07-agent/75-context.md#视觉-artifact持久存在不等于进入本次可见上下文)已有全图保留、局部裁剪失配和额外调用成本判断，本次仅保留受控诊断证据，不新增 Books 守则。

## 5. 缺口与下一步

**本窗终态保留项。** 以下缺口不用于正面证据、Books 或无遗漏断言；取得指定原件后只定点重开对应项，不调整登记日期。其余本窗可做项均已处理。
- 外部保留：CO2 [arXiv v1](https://arxiv.org/html/2401.16265v1) 在本窗榜 #506，§3/Fig. 1 可确认外部同步与本地步重叠，不能由重叠推出通用收敛或吞吐。[同 ID 的历史评审及摘要导出](../_sources/daily-20240131/DISCOVERY.md#co2-同一-forum-的早期摘要线索)补强了 2023-11 已有同一核心机制的证据，但不提供官方首版正文或精确公开日；不重计为本窗机制首发，也不以当前会议正式稿代早稿。只在取得同 ID、可核公开日期及实际正文的首版或同期作者原件后，重开「本窗论文是否新增实质证据」；目前不纳本窗候选与 Books。
- 外部保留：OGEN [arXiv v1 PDF](https://arxiv.org/pdf/2401.15914v1) 的 01-30 公告位置仍为 New #361，技术正文可读；[同论坛历史证据](../_sources/daily-20240131/DISCOVERY.md#b-批作者更正)已见类条件特征合成和自蒸馏，不能把 arXiv 公告当新机制首发。缺同一 `PKICZXVY9M` 可定日的早期全文、同期作者原件或可定位相关图表与正文的版本差分；拿到后只重开 v1 是否新增实质机制或评价证据。不移原登记日期，不计本窗评分、候选及 Books，不把 OGEN 的实验作为本窗正面证据。
- Google/Meta 缺可日级复查的研究目录，DeepSeek/Kimi 缺当日作者技术稿或发布切片，Seed 需补足实体或同期论文/博客原件，智谱/文心/MiniMax 需有日时标的档或具名稿。只从 §2 对应行局部重开，不用产品壳、月级记事或当前列表声称无遗漏，不重开既定工件日期。

## 6. 复核

复核者：本对话主协调者（非日报作者），汇总 A/B/C 分批复核与 Books 写后复核。

结论：通过

- [A 批](../_sources/daily-20240131/INDEPENDENT_BATCH_A.md)、[B 批](../_sources/daily-20240131/INDEPENDENT_BATCH_B.md)、[C 批](../_sources/daily-20240131/INDEPENDENT_BATCH_C.md)核候选准入、证据和 Books 处置；按原回执时点的编号复用未变化结论。新增 #322、#846，移出 #361、#988，并回查其余改项；当前 36 项均有对应证据及处置。
- [来源、排除及正文改动的复查](../_sources/daily-20240131/INDEPENDENT_COVERAGE_PARTIAL.md#定点回查与日级结论)确认原榜三栏、登记来源与停止范围、具名高风险排除及其余分层样本。外部缺口按 §5 隔离，不以样本或邻档声称全量。
- IDS 的 [Books 写前](../_sources/daily-20240131/INDEPENDENT_BOOKS_PRE.md)和[独立写后](../_sources/daily-20240131/INDEPENDENT_BOOKS_POST.md)均通过，仅覆盖 Ch31 的实际新增段落及前后衔接。

