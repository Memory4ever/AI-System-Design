# Daily Research — 2023-02-03

**规范：** V3
**窗口：** 2023-02-02 ～ 2023-02-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:01:04+08:00

## 1. 结论

已恢复当窗原榜 New/Cross/Replace 三段，宽榜 477 个唯一 ID，不是逐篇审阅队列。10 个家族（8 项首次公开、2 项重要修订）均完成证据和 Books 判断，并通过协调者的日级独立终审；本窗无须改书。通用视觉语言层并未改善所有任务；检索步幅、query 历史和 reader 权限要分别计费，PPL 改善不等服务收益。Flan 官方博客不重报前一日报的论文，Visual ICL v2 只更正图例；TAP 与 STF 的首公开边界留在 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1492 条按原 `pubDate` 转北京 02-02 为零 | 已检查 | 只限该官方 RSS |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 [News](https://www.anthropic.com/news)精确日 CDX 均空，旧研究目录的最近 Availability 只给 03-09 | 受阻 | 缺同期可核研究目录或具名原件；不以空 CDX 当零 |
| SRC-GOOGLE-AI | [本窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-01T16%3A00%3A00Z&published-max=2023-02-02T16%3A00%3A00Z&max-results=50)只有 [Flan](https://research.google/blog/the-flan-collection-advancing-open-source-methods-for-instruction-tuning/)，同族不重列；[同期 DeepMind Research 原页](https://web.archive.org/web/20230202060927id_/https://www.deepmind.com/research)已取，Google Publications 的最近 Availability 命中落到次日后的 02-03 19:46Z | 受阻 | Blog Atom 有边界，DeepMind 页面和邻近日 Publications 不能判本窗全部技术发布 |
| SRC-META-AI | [FAIR 同期目录首屏](https://web.archive.org/web/20230202091820id_/https://research.facebook.com/publications/)有可读卡片、标签日期并非首发，分页的最近回放在 02-06；[Newsroom 日窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-01T16%3A00%3A00Z&before=2023-02-02T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)仅一非研究项 | 受阻 | 缺同期可读的后续研究分页，首页不能代替整窗 |
| SRC-QWEN | [通义官方发布](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)落在 2023-04-11 | 不适用 | 只指 Qwen 这条具名公开路线 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)的同期 Availability 无捕获，不用后见仓替代 | 受阻 | 缺可核的具名项目公开时间边界或本窗原发布 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)的档案最近只给 2026，晚期[项目组织](https://github.com/MoonshotAI)非同期研究发布索引 | 受阻 | 缺本窗原生发布或能界定早年上线的项目原件 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅获用户恢复授权后重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)精确日 CDX 空，GLM-130B 日切片 API 本次限额 403 | 受阻 | 缺本窗原始研究目录或具名技术正文，不算零 |
| SRC-BYTEDANCE-SEED | [官方 2023 年题录](https://seed.bytedance.com/en/public_papers)英语/中文、论文/博客四份响应共 11/0/0/0，均无下一页；北京 02-02 切片四份皆零 | 已检查 | 只覆盖现存官方目录日期，不代当年完整发布史 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)精确日 CDX 空，ERNIE 日窗 API 返回限额 403 | 受阻 | 缺同期日级目录或具名发布，不能排除分支外活动 |
| SRC-XIAOMI-MIMO | [小米官方记录](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)指 MiMo 首款开源推理模型 2025-04 | 不适用 | 只指 MiMo 具名路线 |
| SRC-MINIMAX | [中文 Blog](https://www.minimaxi.com/blog)精确日 CDX 空；[英语 Blog](https://www.minimax.io/blog)的 Availability 只给 2026 | 受阻 | 缺当窗技术公告/日级题录，不能用当前博客称无活动 |
| SRC-ARXIV | [同期原榜](https://web.archive.org/web/20230202032300id_/https://arxiv.org/list/cs/new)页头 Thu 2 Feb；New 1–277 / Cross 278–316 / Replace 317–477；[题摘与受影响更版](../_sources/daily-20230203/DISCOVERY.md)已按相关主题和具名修订收口 | 已检查 | 477 是宽榜规模，不是逐项筛选数量；两条较早同核心/同题原稿的日期证据分别隔离 |
| SRC-OPENREVIEW | 由 STF 与 TAP 触发。STF 的[匿名参考稿实物](https://openreview.net/references/pdf?id=fN0F8cWG4#page=1)同核心；[TAP 论坛](https://openreview.net/forum?id=8-A6uV38KGX)挑战、API 1/2 和 PDF 403；两家的目标窗前精确 CDX 均无可用原件 | 受阻 | 缺具名早稿的公开日期原件，不能将当次上榜判首发 |
| 表外：[ACL Anthology](https://aclanthology.org/2022.emnlp-main.726/) | 定点核 #158 和 [#182](https://aclanthology.org/2022.findings-emnlp.464/) 同作者同核心的 2022-12 正文 | 已检查 | 只支持两个具名家族去重 |
| 补检：[DataCite](https://api.datacite.org/dois) | 本窗注册区间，五组题名组合，一页 1 条，精确 ID 与原榜 #22 相同 | 已检查 | 仅补身份与线索，非公告覆盖依据 |

## 3. 候选与判断

首批准入及分层排除已由[总协调独立校准](../_sources/daily-20230203/ADMISSION_COORDINATOR.md)，不是整日终审。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [In-Context Retrieval-Augmented Language Models v1](https://arxiv.org/html/2302.00083v1) | 2023-02-02 | 冻结 reader 内以输入条件消费检索，并比较读者感知重排；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 比较 reader 效用](../../../../books/part-07-agent/76-rag.md#效用监督必须绑定指定-reader-与反馈人口)；续写对照与步幅只留日报 |
| [Large Language Models Can Be Easily Distracted by Irrelevant Context v1](https://arxiv.org/html/2302.00093v1) | 2023-02-02 | 控制同题上下文干扰并比较缓解手段，考虑额外生成预算；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 同题保义变体](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分保义变体与普通调用噪声) |
| [mPLUG-2 v1](https://arxiv.org/html/2302.00402v1) | 2023-02-02 | 分开模态专属层和跨任务共享，再检验共享干扰；2+2+2=6 | 标准完成 | 仅报告：具体多任务优化与扩层对照，不增通用共享比例 |
| [Feed-Forward Blocks Control Contextualization v1](https://arxiv.org/html/2302.00456v1) | 2023-02-02 | 将 FFN、残差与归一化纳入上下文化度量；2+1+2=5 | 标准完成 | 仅报告：受测 post-norm masked LM 的归因探针，不重写通用层内数据流 |
| [Synthetic Prompting v1](https://arxiv.org/html/2302.00618v1) | 2023-02-02 | 反向造题和正向重写分开，示范须筛选；2+2+2=6 | 标准完成 | 仅报告：有限任务与小样本人核，不写出普遍自合成许可 |
| [Debiasing Vision-Language Models via Biased Prompts v1](https://arxiv.org/html/2302.00070v1) | 2023-02-02 | 重投影文字条件，比较不动视觉主干时的下游取舍；2+2+2=6 | 标准完成 | 仅报告：受测属性与尾组对照，代理反馈不等人工公平 |
| [The Power of External Memory in Increasing Predictive Model Capacity v1](https://arxiv.org/html/2302.00003v1) | 2023-02-02 | 同一额外参数预算下改变外部表查询，表规模和专家宽度不是一个旋钮；2+2+2=6 | 标准完成 | 仅报告：表查询的受测预训练比较，不重计 AltUp 或给 MoE 普遍排名 |
| [What Makes Good Examples for Visual In-Context Learning? v2](https://arxiv.org/pdf/2301.13670v2) | 2023-02-02 | 重要修订：更正示例图的个例 IoU 与预测图，汇总表未变；不重复评分 | 深入完成 | 仅报告：纠正两路单例差额，不重报同机制或改写 Ch75 |
| [Xenos v1](https://arxiv.org/html/2302.00282v1) | 2023-02-02 | 以消费者访问形态决定生产布局，再在 DSP 层分片；2+2+2=6 | 标准完成 | 仅报告：受测异构边缘设备的两种可分收益，不写成模型服务 SLO |
| [Fast Sampling of Diffusion Models via Operator Learning v2](https://arxiv.org/html/2211.13449v2) | 2023-02-02 | 重要修订：增加 ImageNet-64 条件生成的质量、单次求值和轨迹制备对照；不重复评分 | 深入完成 | 仅报告：保留新增受测反侧，不重报并行蒸馏机制 |

## 4. 证据与知识整合

### [In-Context Retrieval-Augmented Language Models v1](https://arxiv.org/html/2302.00083v1)

§3/§5–6 每隔一段生成从近期前缀构造检索 query，把选中的一篇文本前置给冻结 reader；与 RePlug 的逐文档前向、概率混合不是同一消费方式。Table 1 的 WikiText-103，GPT-2 110M 无检索／BM25／离线训练 predictive reranker 的 word PPL 为 37.5/29.6/26.8；GPT-2 1.5B 的 BM25→predictive 为 16.6→15.4。训练标签需要实际续文条件下的 LM 似然；预测版只在 WikiText-103 这一栏，不能填补其它测试集。Figs. 5–6 比较步幅和 query 长度，不过受测较短间隔会增加在线查询，32 token 的 BM25 工作点不是全任务默认。Ch76 已分别承载离线 reader 效用重排和逐块检索的间隔成本；本报告保留同一冻结 reader 的 LM 任务反侧，不用 PPL 认定事实或服务低时延。

### [Large Language Models Can Be Easily Distracted by Irrelevant Context v1](https://arxiv.org/html/2302.00093v1)

§3–5 GSM-IC-4K 在小组算术题维持参考答案不变、添加单句干扰；分清变体级 micro 与同一基础题所有变体都做对的 macro。Table 2 的贪心、原示范 CoT 是 72.4% micro 却只有 6.0% macro；用带干扰的示范是 76.8%/14.0%。指令、LtM 和 20 样本投票不是同一预算，Table 5 中较复杂的四示范虽升原 GSM8K dev，复杂子组的抗干扰未必升。限原模型与人工扰动，不能把选择后的基础题当自然分布错误率。Ch66 已按保义变体和调用噪声分开构造及评价，不为这组样本重写通用量尺。

### [mPLUG-2 v1](https://arxiv.org/html/2302.00402v1)

§3/Fig. 2 让视觉和文本各用专属 encoder，通过固定数目视觉读出进入共享 universal layers，再按任务使用融合和同一个文本 decoder；视频视觉侧另有局部时间建模。§4.3 Tables 14–17 中，BERT-base joint training 到加 universal layers 的 VQA test-dev 78.9→79.3；视觉任务表的 SUN 80.7→80.4，虽然平均上升。局部视觉主干、额外共享层、联合训练和指令分别有对照，不能凭整篇任务数或可视化归因「没有模态干扰」。报告保留这些实证；没有可外推的最优共享位置、参数配比或端到端成本。

### [Feed-Forward Blocks Control Contextualization v1](https://arxiv.org/html/2302.00456v1)

§3.1 将已经在 attention 混合的源 token 贡献穿过逐位置 FF 非线性，用零基线 integrated gradients 分解，再按残差和 LN2 的计算重新估计归因；不是 FF 自己新建跨位置边。§4 覆盖 11 个 masked LM 变体，主体结果是 BERT-base；§6.1–6.3 的多数层中残差稀释 FF 变化，10–11 层的输出范数有反侧，作者在所测维度看到 LN2 的补偿。Fig. 12 按层及样本平均的归因图 Spearman 相关 0.99 与局部词对变化并存，不能证明 FF 可以删掉、预测行为一样，或今日 decoder 的 pre-norm 也如此。Ch17 已讲位置间混合与逐 token 变换、残差和归一化的职责；具体探针的基线及结论限报。

### [Synthetic Prompting v1](https://arxiv.org/html/2302.00618v1)

§3 以少量人给的示范作种子，反向从推理约束构造题，再正向补链，按语义聚类和复杂度挑互补例，而非更新模型权重。§4.5–4.8 的 GSM8K 等任务上，与 PaL 及无复杂度控制的合成分支不同；Repeat Copy 的双种子设置中朴素合成有反退，且加种子未普遍改善。随机抽查的 25 个例子中，完整合成的错误率 8% 对朴素 24%，不能视为未见任务的校准率。合成、聚类、选例与生成/解码开销分计，只看原文普通算术与符号评价，不把自写链当可靠推理标签。

### [Debiasing Vision-Language Models via Biased Prompts v1](https://arxiv.org/html/2302.00070v1)

判别侧 §4–5 用成对提示约束类别不变的文本投影，与直接正交去方向对照；Table 4 的 CLIP ResNet-50 Waterbird 仅投影→投影并校准使最差组 48.1→74.0%，平均反而 83.6→78.7%。生成侧 §6–7 不只是套一次同样的投影：需生成样本后用分类代理反馈改文本条件权重。Table 8 跨到未见类时，受测人评的一类组差从 0.620 到 0.738，尽管自动评分改善。它不修改视觉主干，但需要已选属性、提示、重复生成和独立人工指标，不能保证全面公平或低代价。

### [The Power of External Memory in Increasing Predictive Model Capacity v1](https://arxiv.org/html/2302.00003v1)

只采用 §6.3–6.4，§6.2 的交替更新及训练吞吐不重复。Fig. 3 的 T5X Small 部分专家按表大小和宽度对照，性能不随表规模单调增；Table 5 在相近额外参数预算下各选最好配置，T5 Base 的基线／token-ID／Softmax／相似度桶预训准确率为 63.35/63.73/63.49/63.47。token-ID 设置和另两种查表的桶数/rank 不同，是预算内系统选择而非固定配置的单因素因果；没有同硬件而全服务峰值内存或延迟记录。只于报告记录局部反例，不给架构族作普遍排序。

### [What Makes Good Examples for Visual In-Context Learning? v2](https://arxiv.org/pdf/2301.13670v2)

同一家族的 [v1 PDF 图 3](https://arxiv.org/pdf/2301.13670v1#page=6)与 v2 的两路预测图和单例 IoU 不同。经精确 PDF 渲染独核，(a) 的 UnsupPR/SupPR 为 29.34/92.32→74.44/91.69，(k) 23.21/49.87→42.10/49.03；仍是监督检索单例较高，但优势幅度不能引用旧图。Tables 1–2 的聚合对照没改，不推测作者改标或重跑的原因，不重报机制、改首发日或改已有 Ch75。

### [Xenos v1](https://arxiv.org/html/2302.00282v1)

§4.1–4.2/Fig. 4 先约定上下游数据布局：由生产者按下一算子的访问方式存储，中间允许用少量冗余减回读；另一项设计按 DSP 单元切 feature map，再将参数分配到本地内存层级，作用不是同一块优化。§7/Fig. 7 的 TMS320C6678 与 ZCU102 各有 Vanilla、仅横向和完整方案，七个模型含 BERT。设备收益排序的两段文字互不支持，不采用跨设备归因；§7.6 的 PS 同步在部分配置可比单设备更慢，Fig. 11 还未纳入慢基线的 Bert-L/Bert-S。作者的一千次平均、布局和通信开销保留在原硬件条件，不把这些数当现代 LLM 或线上尾延迟。Ch49 已讨论异构位置和数据移动的共同决策，局部消融只留日报。

### [Fast Sampling of Diffusion Models via Operator Learning v2](https://arxiv.org/html/2211.13449v2)

Replace #421 的 [v1 §4/App. A.5](https://arxiv.org/html/2211.13449v1#S4)已证明这类近似模型可并行输出轨迹，并有 CIFAR-10 与实际单样本成本；不是 v2 的新机制。v2 §4.3/Tables 2–3 首次加 class-conditional ImageNet-64 对照：DSNO 1 次求值 FID 8.35，对蒸馏 1 次 17.5、2 次 7.2；V100 上 DSNO 单次 0.080 s、相应原 backbone 单次 0.066 s，NFE 不能直接换成速度。还需预制 230 万轨迹、最多 700 GB、64×V100 混合精度约七天。只在给定轨迹和模型配置说明质量、单次计算与制备三账，不从有限查询格外推任意时间步的连续解。

## 5. 缺口与下一步

- 无待执行的本窗工作。尾批及整日独立语义复核均已通过；作者逐项完成 Books 判断，没有 Books 写入。
- 本窗终态保留项不用于正面证据、Books 或无遗漏断言。Anthropic 还缺本窗的同期 Research/News 目录或具名原发；Google Publications/DeepMind 还缺带日字段的完整目录或本窗具名原件（已读 Blog Atom 不重开）；FAIR 只重开未恢复的本窗后续分页或相应具名技术发布；DeepSeek、Moonshot 只在取得可定位本窗的项目公开时间证据或确切原发时重开。Z.ai 和 ERNIE 须同窗可读的研究/技术博客原件或确切版本（仓库接口限额不记零）；MiniMax 须当窗官方技术目录或具名原公告。收到相应材料时只重开 §2 的对应来源及受影响项目。
- STF 有同机制较早匿名稿；本窗不能由 arXiv 登榜或 ICLR 会议整体日期判逐篇首次公开。仅取得带可核时点的公开同版稿、论坛档案或本窗有意义的确版差分时重开，不用于正面证据、Books 或覆盖。
- TAP [arXiv v1](https://arxiv.org/html/2302.00247v1)为当窗 New #108，登榜日期不变；同题的 [OpenReview 论坛](https://openreview.net/forum?id=8-A6uV38KGX)无法取得带日期的原件，暂不把本窗登榜判全球首发，也不采二手会议/日期猜测。仅取得带可核公开日期的论坛原件、同版早稿或可证明本窗实质新增的确切差分再重开，不计候选、证据或 Books。
- 混元用户暂停，未访问，不以替代入口恢复，只有用户授权时才重开本窗。

## 6. 复核

复核者：本对话协调者（非本日报作者）

结论：通过

[首批准入回执](../_sources/daily-20230203/ADMISSION_COORDINATOR.md)校正 Visual ICL 图 3(a) 并核具名早稿及排除；[实际日级独立终审](../_sources/daily-20230203/FINAL_INDEPENDENT.md)核定 10 个家族、来源停止范围、Xenos 与 DSNO 尾批和 Books 处置。边界未恢复的来源不算完整覆盖。V3 字段和一致性校验通过，不替代独立语义复核。
