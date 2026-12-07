# Daily Research — 2024-01-02

**规范：** V3
**窗口：** 2024-01-01 ～ 2024-01-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T14:40:00+08:00

## 1. 结论

已恢复北京时间 01-01 的 arXiv CS 公告：01:13:47 UTC 回放仍署 12-29，01:34:29 UTC 起已见 Mon 1 Jan，三栏 196 New、21 Cross、131 Replace，共 348 个唯一身份，不是候选数。有界筛选后 18 个首次公开研究家族与 8 个重要修订家族完成独立复核。条件记忆不全面替代完整历史；流式编码器能以受控未来读域换取激活复用，但声学算法延迟不代表服务延迟；评测修订能改变证据口径而不改变模型机制。Books 无改动，现有章节与版本事实的边界见 §4，未恢复的外部证据见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 12-31 21:04:22Z 原榜](https://web.archive.org/web/20231231210422id_/https://openai.com/research/)位于本窗 BJT 01-01 05:04:22，另以 [News RSS](https://openai.com/news/rss.xml) 逐项转 BJT。见[同期目录核验](../_sources/daily-20240102/DISCOVERY.md#openai-同期目录)。 | 已检查 | 可见靠前的两篇主线正文均署 12-14；RSS 本窗 0。只覆盖实际见到的 Research 页面和 RSS，不把一次晨间快照当全天及另行工件的完整性证明。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)/[News](https://www.anthropic.com/news) 定点核日期；12-19 公告的 01-01 生效对象是条款，01-14 研究稿窗外；两入口近窗 CDX 无记录。见[续核](../_sources/daily-20240102/CONTINUATION.md#每日机构入口和停止位置)。 | 受阻 | 当期研究目录不可恢复，已核具名事项不支持本窗技术新增；不声称该来源零发布。 |
| SRC-GOOGLE-AI | [Google Research 一月博客](https://research.google/blog/2024/01/) 到最早 01-08；[DeepMind 论文 p7](https://deepmind.google/research/publications/page/7/) 跨 01-04/12-25 至 12-10；具名 [AutoRT 等博客](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics/) 署 01-04。 | 受阻 | 实际可读博客及选集无 01-01 事件，非精选的普通论文库日切片未恢复。 |
| SRC-META-AI | [实际 01-02 Research 存档](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/) 精选六项；[Blog p8](https://ai.meta.com/blog/?page=8) 的对应标签过 12-07/02-15；工程月刊三项均晚于窗。 | 受阻 | Research 存档为窗后精选页，不是当期逐日 FAIR 论文索引。 |
| SRC-QWEN | [官方博客 p8](https://qwenlm.github.io/page/8/) 到 01-25，末页 [p9](https://qwenlm.github.io/page/9/) 四项跨 01-23/2022；Qwen/Qwen-VL 默认分支同窗 API 200、各 0。 | 已检查 | 无匹配候选；不推其他分支或所有工件。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API 变更](https://api-docs.deepseek.com/updates/)最早可见 05-17；DeepSeek-LLM 与 Coder 默认分支同窗 API 200、各 0；[LLM v1](https://arxiv.org/abs/2401.02954v1) 提交晚于本窗。 | 已检查 | 无匹配候选；不推未归档发布。 |
| SRC-MOONSHOT | [平台日志](https://platform.kimi.com/blog/posts/changelog)最早条 04-30，[官方回顾](https://platform.kimi.com/blog/posts/kimi-latest)定开放平台公测 01-31；近窗 CDX 唯一匹配 12-28 首页。 | 受阻 | 01-01 早期 Kimi 研究/技术索引无同期原件。 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停整个来源，本日未访问。 | 受阻 | 仅用户明确恢复授权或提供可处理原件时定点重开。 |
| SRC-ZAI | 现行目录加 ChatGLM3 默认分支，窗内 1 项 [PR #677](https://api.github.com/repos/zai-org/ChatGLM3/pulls/677)，直接核到北京时间 00:00:04 合入与精确差分。 | 已检查 | 属示例/依赖修复，未改变模型或训练机制；当前 Research 不当作旧原榜。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers) 2024 筛选带 US locale，读取 token 0/20/40 到 `has_more=false`，可见 47 篇最早 01-19；同查两语言博客及 [2024 模型变更](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 可见正文无本窗匹配；52 条声明与 47 条实际实体有差，博客返回也非完整。 |
| SRC-BAIDU-ERNIE | [官方千帆产品变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 2024 年 1 月节首项 01-04；[技术博客](https://ernie.baidu.com/blog/zh/)近窗原址 CDX 空，ERNIE 默认分支 200 空数组。 | 受阻 | 已核产品变更表，未恢复当期逐日技术公告或工件。 |
| SRC-XIAOMI-MIMO | [项目首页](https://mimo.xiaomi.com/) 与 [小米 2025 Q1 披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 确认其首个开源推理模型发布于 2025-04。 | 不适用 | 注册来源 MiMo 家族不在历史窗口。 |
| SRC-MINIMAX | [中文 p9](https://www.minimaxi.com/api/news?page=9&locale=zh) 余 5 条，最老 10-23；p10 空；近窗原址 CDX 空，[官方回顾](https://www.minimax.io/news/3-billion-interactions)署 08-31。 | 受阻 | 现行分页与日期记录不及本窗。 |
| SRC-ARXIV | [同期 CS 原榜](https://web.archive.org/web/20240101052107id_/https://arxiv.org/list/cs/new) 三栏完整（196/21/131），相关题目、日期和修订差分见[续核](../_sources/daily-20240102/CONTINUATION.md#arxiv-主题补检及外部去重)及[版本记录](../_sources/daily-20240102/REPLACEMENTS.md)。 | 已检查 | 不宣称全学科召回；一项另宿主归属缺口见 §5，不负计为覆盖。 |
| SRC-OPENREVIEW | 定点查 [SPLiCe 的 ICLR 投稿](https://openreview.net/forum?id=PN0SuVRMxa) forum、元数据和同期回放；[当前索引 PDF](https://openreview.net/pdf?id=PN0SuVRMxa#page=1)可核同名稿片段。 | 受阻 | forum 和历史记录访问受限，当前 PDF 索引未证明旧稿可读日期或对应版本；不扩查会议。 |

以上机构入口的查询约束和末页在[续核账本](../_sources/daily-20240102/CONTINUATION.md#每日机构入口和停止位置)。会议出版原件只核对具体家族身份、旧公开或修订，不视为本窗另一个会议发布批次。未扫描每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Long-Term Conditional Memory v1](https://arxiv.org/pdf/2312.17257v1) | 2024-01-01 | 将可复用知识与该知识成立的对话背景分别提取，分任务比较与原历史的取舍。2+2+2=6 | 标准完成 | 仅报告 |
| [PanGu-π v1](https://arxiv.org/pdf/2312.17276v1) | 2024-01-01 | 并联非线性 shortcut 与 FFN 多分支激活的深宽成本取舍，局部组件消融。3+2+2=7 | 深入完成 | 仅报告 |
| [GitAgent v1](https://arxiv.org/pdf/2312.17294v1) | 2024-01-01 | 在正常任务中把动态工具获取与实际使用分阶段计失败和调用费用。2+2+2=6 | 标准完成 | 仅报告 |
| [Optimizing watermarks v1](https://arxiv.org/pdf/2312.17295v1) | 2024-01-01 | 给定水印族和检测检验，用 Pareto 前沿比较检出和生成代理质量。2+2+2=6 | 标准完成 | 仅报告 |
| [SentinelLMs v1](https://arxiv.org/pdf/2312.17342v1) | 2024-01-01 | 同步改变输入标识和 embedding 后可保住部分判别效用，效用证据与隐私契约分开。2+2+2=6 | 深入完成 | 仅报告 |
| [3VL v1](https://arxiv.org/pdf/2312.17345v1) | 2024-01-01 | caption 树的局部对照与 anchor 推理共同改善部分组合对照，需分离二者。2+2+2=6 | 标准完成 | 仅报告 |
| [Truth Forest v1](https://arxiv.org/pdf/2312.17484v1) | 2024-01-01 | 正交多探针与多位置干预改善局部 benchmark，需分真值/信息性与 probe 指标。2+1+2=5 | 标准完成 | 仅报告 |
| [DP-LoRA v1](https://arxiv.org/pdf/2312.17493v1) | 2024-01-01 | 联邦场景的低秩发送对象和记录级噪声口径是两项约束。2+2+2=6 | 深入完成 | 仅报告 |
| [AvalonPlay / CodeAct v1](https://arxiv.org/pdf/2312.17515v1) | 2024-01-01 | 在固定不完全信息游戏中按队长历史证据和显式规则选搭档，报告交流反侧。1+2+2=5 | 标准完成 | 仅报告 |
| [DimEval v1](https://arxiv.org/pdf/2312.17532v1) | 2024-01-01 | 把单位识别、量纲和尺度变换拆成可分别诊断的测试。2+1+2=5 | 标准完成 | 仅报告 |
| [Sparse Cross-Encoders v1](https://arxiv.org/html/2312.17649v1) | 2024-01-01 | 分开验证 query 单向读域、文档局部窗和稀疏 kernel 对重排的边界。2+2+2=6 | 标准完成 | 仅报告 |
| [Gemini in Reasoning v1](https://arxiv.org/pdf/2312.17661v1) | 2024-01-01 | 改提示协议后，文本常识题聚合错误样本中的失败类别配比变化。1+2+2=5 | 标准完成 | 仅报告 |
| [Jatmo v1](https://arxiv.org/pdf/2312.17673v1) | 2024-01-01 | 固定任务模型的任务效用与通用指令服从可分开比较，聚合防御不作部署保证。2+2+2=6 | 深入完成 | 仅报告 |
| [PixArt-α v3](https://arxiv.org/pdf/2310.00426v3) | 2024-01-01 | 本次公告的 v3 更正 FID、训练规模估算和排除项。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Stateful FastConformer v1](https://arxiv.org/pdf/2312.17279v1) | 2024-01-01 | 约束未来读域以复用编码器中间激活，测算法延迟和识别误差而非服务耗时。2+2+2=6 | 标准完成 | 仅报告 |
| [AI Content Self-Detection v1](https://arxiv.org/pdf/2312.17289v1) | 2024-01-01 | 组成生成者×判别者矩阵，检验自归因准确率如何依赖人口和判别边界。2+1+2=5 | 标准完成 | 仅报告 |
| [DB-GPT v1](https://arxiv.org/pdf/2312.17449v1) | 2024-01-01 | 固定任务模型和输入输出上限，在多后端接口下分别测首 token、端到端与吞吐；不是文档中旧项目的首发布。2+2+2=6 | 标准完成 | 仅报告 |
| [Olapa-MCoT v1](https://arxiv.org/pdf/2312.17535v1) | 2024-01-01 | 排序/SFT 加语义相似项与错误重采样有独立局部对照，需分超参和选择偏差。1+2+2=5 | 标准完成 | 仅报告 |
| [K-PERM v1](https://arxiv.org/pdf/2312.17748v1) | 2024-01-01 | 分离人物画像选择与外部事实检索，观察发送全部画像与错误选择的两类损失。2+2+2=6 | 标准完成 | 仅报告 |
| [SOLAR v2](https://arxiv.org/pdf/2312.15166v2) | 2024-01-01 | 新增硬件和目标规模如何限定扩层配置，以及未验最优裁剪、继续预训练费用等采用边界；退化和恢复 v1 已述。重要修订，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [成长训练](../../../../books/part-04-training-system/28-pretraining.md#adaptive-depth计算量也可以成为训练出的状态) |
| [RAG Survey v2](https://arxiv.org/pdf/2312.10997v2) | 2024-01-01 | 删除无指标限定的 ARES 优劣判断，区分 RAG 的对象、维度与工具。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LLM Factoscope v2](https://arxiv.org/pdf/2312.16374v2) | 2024-01-01 | 更正探针的训练目标及距离最近邻口径，未报告新实验证据。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LLM-based Smart Reply v3](https://arxiv.org/pdf/2306.11980v3) | 2024-01-01 | 区分 pilot 与正式样本并报告固定顺序的组内比较，不作助手效果的因果估计。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Good Guesser v2](https://arxiv.org/pdf/2307.06166v2) | 2024-01-01 | 扩图像变换条件，分看识别与生成接口对图像线索的敏感性。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DiffusionVG v2](https://arxiv.org/pdf/2310.17189v2) | 2024-01-01 | 新增第三视频测试及迭代步数对照，限定证据为定位质量与工作量。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Multi-Agent Behavior Retrieval v2](https://arxiv.org/pdf/2312.02008v2) | 2024-01-01 | 从仅描述真机转到展示目标轨迹-only 对照，显式暴露仿真接触失配。重要修订，不重复评分 | 深入完成 | 仅报告 |

首批发现、校准与补检分别见[发现记录](../_sources/daily-20240102/DISCOVERY.md)与[作者续核](../_sources/daily-20240102/CONTINUATION.md)。四个额外 New 和七个额外 Replace 的新增判断由全日独立复核覆盖。

## 4. 证据与知识整合

### [Long-Term Conditional Memory v1](https://arxiv.org/pdf/2312.17257v1)

Fig. 3 和 pp. 3–4：选择记忆与回复可在同一次调用做决定，另用不同提示生成 `context`（邻近话轮背景）和 `knowledge`（高层提取）；读时密集检索，可再做一次自反思检索。它是派生记录，不是更新参数，也没有验证背景仍有效。Tables 1–2：聊天源样本上的生成/写入平均调用次数为 history 1、summary 1.2、conditional 1.5；三个构造测试集分别为新知识 300、反馈 200、续聊 200。不能据此估实机 latency；输入输出长度、并发、底层硬件与精度、计费版本及线上 SLO 未披露或不适用。

Tables 3–6/Fig. 5：GPT-4 作助手、数据构造和评估，history/conditional 取 top-3、summary top-1，不是等 token 预算。学新知识的 GPT-score 分别为无记忆 0.15、原历史 0.56、summary 0.57、conditional 0.63（定序 0–2 打分，不是正确率）。在续聊里完整历史反而最好，后续实验最多一次反思重检；合并来源与两次换序评委也不构成真实长时间、多用户记忆验证。仅报告；[Ch77 的派生 memory 与保留原事件](../../../../books/part-07-agent/77-memory.md#memory-粒度必须分层不能用一个-summary-同时承担证据与画像)已分开，有限样本仅补配方的反侧证据，不写规则要求全部对话转成条件记录。

### [PanGu-π v1](https://arxiv.org/pdf/2312.17276v1)

§4.1–4.3、Eqs. 4–11：在 attention 原恒等残差旁并联低宽的非线性投影，不让新支路代替 token mixing；FFN 用并联激活与投影的累加，`n=1` 退化为单支，`n=2` 取局部成本折中。作者给的是向退化子空间距离的上界；上界较松不能推出表示必然不塌缩。§5.1 Tables 2–4 的 1B 消融中，vanilla/SIAF/AS/二者同时的 C-Eval 为 35.0/36.9/36.3/37.9，相应表列时延 7.56/7.76/7.66/7.86 ms；这组组件增加均有代价，不能用 7B 公开模型表证明每个模块净提速。§5.2 Fig. 4 用累计解释方差 80% 的 PCA 维数只是表征代理。

§5、Tables 1/5：训练叙述给自家 1.6T token、AdamW、Ascend 910A，7B 版本 29 层并主动减深来抵消额外参数。跨公开模型训练条件不等同，Table 5 还在 BoolQ/PIQA 上非最好；同家族 QoS、长度分布、batch、并发、实际推理精度、重复方差均未能从比较表统一确认。作者项目页直链同名 PDF 未给更早可定日正文的证据。仅报告：`MODEL-FFN` [非线性放置与参数化](../../../../books/part-02-model/16-feed-forward-mlp.md#非线性放在哪里与采用什么参数化)已经区分逐 token 变换的函数族、宽度与额外训练/执行预算。PanGu 的具体差异是并联窄非线性支路与 FFN 激活分支共同消耗参数预算，但没有独立配平的同深/同参数据证成它优于调整普通 FFN 的普遍选择。`MODEL-TRANSFORMER-LAYER` [恒等路径](../../../../books/part-02-model/17-transformer-layer.md#residual-connection-保留恒等路径)解释 `X+F(X)` 的直接项及其不保证稳定；PanGu 保留 `X` 并改变 `F` 的构成，不纠正该论点。两节点 no change，供非作者按这两条具体边界核对。

### [Gemini in Reasoning v1](https://arxiv.org/pdf/2312.17661v1)

§3.1–3.3 给 11 个文本常识集，每个验证集随机抽 200 个，四模型为 Llama-2-70B-chat、Gemini Pro、GPT-3.5 Turbo、GPT-4 Turbo；VCR 视觉实验是另一人口，本结论不取其中内容。§4.5/Table 4 的人工分类以答错或不当回答为分析人口、结果对四模型聚合：zero-shot SP → few-shot CoT 后，context misinterpretation 占比 28.6% → 23.4%，knowledge errors 19.5% → 29.3%。这不是 200×11×4 个题答的错误发生率；该节未给出分模型的错误样本数、加权细节、标注一致性或区间，不能重建无条件发生率或证明知识错误次数增加。对照同时改示例数和推理提示，不能分别归因。仅报告，[Ch66 的声明绑定及分布约束](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)已有此基本要求，案例不替代完整统计。

### [GitAgent v1](https://arxiv.org/pdf/2312.17294v1)

Fig. 2 将工具发现、准备、使用和存储分开。仅取 §3 Tables 1/2/4 的 Qlib 与旧照片修复两个合法工作负载：8 和 12 条作者依现有项目功能编写的查询，每条 5 次。Qlib 的 search 与 apply 成功率为 77.5% 和 67.5%，照片修复 100% 和 63.3%；§3.5 同两组平均 API 次数 32.8 和 28.9。查到项目不等于安全、可重复地完成任务。不是开放世界随机任务样本，不以论文全域汇总替代合法子组，也无隔离授权对照或本地执行验证；外部 API 的硬件、精度、batch、并发、长度分布及 SLO 未披露。仅报告：[Ch78](../../../../books/part-07-agent/78-tool-calling.md) 已把通过 schema、执行语义、真实 principal 授权分开；原研究的功能成功不是批准直接执行不可信工具的许可。不采用其余领域用例，不提供执行步骤。

### [Optimizing watermarks v1](https://arxiv.org/pdf/2312.17295v1)

§3 将指定检测阈下的检验 power（命中水印概率）与生成 log-perplexity 组成双目标；固定目标族探查前沿，比单比较一个强度值多保留可检测性与语言代理质量的取舍。§4/Figs. 1–3：OPT-350m，随机抽 500 条 C4 文章，至多取 200 个提示 token，每提示 64 个长 30 的序列；在相似检测 power 下，作者优化的水印可降低相对 KGW 的平均 log-perplexity 代价。这里的质量代理不是人评；§4.2 显示观测并不严格独立，强水印下依赖更明显，故不能把理论阈值的假阳性或局部功效当实地认证。硬件、精度、服务并发与 SLO 不参与比较。仅报告，保留此比较协议而不改通用水印/来源证明规则，也不采用规避内容。

### [SentinelLMs v1](https://arxiv.org/pdf/2312.17342v1)

§§4–6 将输入标识和模型 embedding 对齐变换，再在变换后的任务数据上微调；模型执行的仍是普通判别网络，不是在形式安全协议下对任意密文完成同态求值。Tables 2–4 验 BERT、RoBERTa、mBERT 的 GLUE、CoNLL2003 和 XNLI，主要是分类/标注。Table 2 的一条 adapted BERT 对照 MNLI matched accuracy 84.43、原版 83.9；RoBERTa 有适配后 RTE 70.04 对原版 78.7 的退化，指标必须逐项配对。§6.1 的有限 recoverability 试验既不是威胁模型下的不可区分性证明，也未覆盖任意服务端/观测者能力，不支持把明文隔离直接叫端到端保密。§4.3 本身仍假设 HTTPS；客户端成本、端到端时延、硬件/精度/并发及 SLO 未量证。仅报告：[Ch72 的独立安全边界](../../../../books/part-06-ai-infrastructure/72-security.md)不由任务精度签发，原证据不足以替换安全设计或提出部署保证。

### [3VL v1](https://arxiv.org/pdf/2312.17345v1)

§III/Figs. 1–2 把每条 caption 由粗到细拆为多层，每层按词类构造单点变化的硬负例，在原图对应层内评分，另保原 COCO 对比损失；自动负例可能不合语法，不能把全部收益归给真实视觉关系。训练为冻 ViT-B/32，rank-1 LoRA、MS-COCO 12 epochs、batch 64、单 RTX 2080 Ti。§IV 的 Anchor 是对正负文本差异生成统一相关图、用于推理期 token removal，并非同一树损失。Tables I/II 对照原 CLIP、负例扩增、3VL 以及有无推理移除或无树损失的变体；Table III 的 VSR top-1 给 3VL 51.98、原 CLIP 50.07，Appendix G/Table IX 的 21 项平均 zero-shot 有反退。训练/推理精度、端到端部署成本和不确定性未完备披露。仅报告：Ch23 拥有模态对齐；受限扩增、LoRA 和推理局部移除未得到足以改写其表示原则的全面归因。

### [PixArt-α v3](https://arxiv.org/pdf/2310.00426v3)

当日原榜为同家族 Replace，作者 [abs 版本史](https://arxiv.org/abs/2310.00426v3) 将 v3 提交记为 12-29 16:42:08 UTC，实际入榜为 01-01，而非初稿首发。v3 §4.1/Table 2 的 zero-shot COCO FID-30K 从 [v2](https://arxiv.org/pdf/2310.00426v2) 的 10.65 更正为 7.32，v3 致谢明确为 FID 纠错；不能将分差归给新的生成机制。Table 2 的同列 Imagen、RAPHAEL 分别为 7.27、6.61，不支持称 PixArt 在该表 FID 最优。

v2、v3 的 Appendix A.5/Table 4 五阶段均为 88、672、416、320、160 V100 GPU-days，合计 1656。v2 §4.1 脚注却以 1485 折成约 675 A100 GPU-days，与 v2 自己的阶段合计冲突；v3 将分子改 1656，按 2.2 倍假设为约 753，取另一 5 倍假设为约 332。都是口径折算，并非两次实测耗时差。精确版 v3 PDF 摘要及正文为 753，arXiv abs 元数据仍为 675。v3 新说清 VAE/T5 预训练和 LLaVA 自动标注不在所报模型训练口径，另报告 64 V100 上约 25 小时的 VAE 试训和约 24 小时的 SAM 标注，不能当作完整上游历史费用。跨团队比较未统一实现、硬件计量和数据；Table 4 的 batch、步数也有修订，不由不变的 GPU-days 断言实际配置相同。硬件对比的精确精度、统计不确定性与端到端 SLO 未披露或不适用于训练对照。

仅报告。`MULTIMODAL-GENERATIVE-PARADIGMS` 的[成本口径](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)已有把上游 encoder、teacher 与目标模型同账而不混同阶段的原则。这里改变的是历史材料的 FID 与费用分子，不更换 Books 机制或追加普遍倍率。原件 SHA、SOLAR 版本差分和 Can It Edit 实质排除见[精确版本差分](../_sources/daily-20240102/REPLACEMENTS.md)。

### [Truth Forest v1](https://arxiv.org/pdf/2312.17484v1)

§3.2–3.4：用多个序列位置训练区分真假，再取多个带正交约束的方向干预推理时内部激活；probe 分类不等可控生成。Table 2 的 7B 模型两折、四独立运行，Llama 2 的 40.8 → 74.5 是 TruthfulQA 生成的 True (%)，而不是同时真实且有信息的 37.5 → 56.0。Table 3 另一 LLaMA-7B 的两组件消融中 True×Info 从 29.6 到 36.7（仅正交方向）或 49.7（仅 Random Peek），组合 50.2，不能把成组提升直接称单个方向发现真实知识。§5.6 的干预幅度和 head 数要联合权衡信息性；内部状态获取与拟合预算仍付费，未用作者测量证明服务时延、任意域或长期准确性。仅报告：局部激活约束与基准解释不取代外部证据或在线事实审核。

### [DP-LoRA v1](https://arxiv.org/pdf/2312.17493v1)

§4.2–4.4/Alg. 1 冻结公共权重，传较小的 adapter；本地训练以采样、裁剪和噪声作隐私设计。论文概述还另写上传前向权重加扰，详细算法则在梯度上处理，不能合并成一个已证协议。§4.3 给单步 Gaussian 条件并援引放大与组合，未可核对逐轮 accountant、参与/采样率、邻接和服务端观察对应的完整训练输出；不将给定 epsilon 当客户端级或整个部署保证。§4.4 通信是理想链路下按参数量推导，模型中出现逐层计数与简写示例的口径差；不采用成品压缩比。§5.2/Table 2 为五节点、50 次上限、等权、batch 8，§5.5 方向性比较 rank 与任务效用；没有测链路字节、时延或开销计量同步。不采领域医疗任务的外推。仅报告：在[Ch30](../../../../books/part-04-training-system/30-lora.md) 的参数状态、更新/传输成本框架下记录局部例，因账户细节缺失不写隐私保证。

### [AvalonPlay / CodeAct v1](https://arxiv.org/pdf/2312.17515v1)

§3.2–3.3 将有限游戏中队长相关历史观察聚拢，再用规则推断组合候选队伍。§4.4/Table 3 是同一 GPT-4 self-play、每策略 30 局内 150 次任务，组合方法队伍判定 0.830，CoT 参照 0.707；总体未分别消融查历史与规则推断，也无独立人类搭档协议。Table 2 中去掉交流的队伍准确度 0.693 高于交流基线 0.640，但两种局级胜率方向相反（0.466 vs 0.500）；不能只挑提升项目。局数而非 150 段独立人口，性能测时、分布和误差不完整。仅报告：游戏样本说明历史归属与指标分层的取舍，不给予一般多 Agent 协同、委派权限或真实任务的结论。

### [DimEval v1](https://arxiv.org/pdf/2312.17532v1)

§III–IV/Table II/Fig. 5 从知识库中把单位字面、量纲关系和同量纲尺度分开，七项诊断覆盖抽取、相容性和换算，不以会算数字直接判单位正确。§V–VI/Table IX 给有限 Q-MWP 实验：表内纳入 `+ WolframAlpha` 的 GPT-4 比较列末项求解准确率 43.55%，DimPerc 为 50.67%；这是不同底模型/外部量纲信息/训练方式的对比，非同模型加知识单变量。破坏量纲可令原题词法/长度一起变动，解析正确和最终求值也不是同一分母；不将 7.12 个百分点迁移为通用数学能力。仅报告，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)按可独立定义的能力原语和评价对象分层，本结果限构造样本与单位表覆盖。

### [Sparse Cross-Encoders v1](https://arxiv.org/html/2312.17649v1)

§3.4/Eqs. 1–3 保留 `[CLS]` 全局读取，query token 在自己段内上下文化，document token 仍可看 query 和 CLS，只有文档内部改局部窗，故不是双塔独立索引。§3.5/TREC DL 2019–22 先 BM25 前 100，再测 nDCG@10；Table 1 以绝对 0.02 双单侧等效检验，`w=4` 不是所有切片均证等效。短段以 full attention 为参照，长文以 Longformer `w=64` 为参照，不能跨列相除。

§4.2/Table 2 效率用模拟序列、query 10、段 164 或文 4086、各配置尽可能填 batch 至 100；`w=4` 短段 364 vs 368 µs、7 vs 9 MB，换掉自定义 kernel 为 404 µs；长文 8 vs 14 ms、66 vs 160 MB。§3.5 明载单 A100 40GB 用于微调；不把该句补作服务计量的全配置，计时精度、并发和 SLO 未统一披露。仅报告：[Ch76](../../../../books/part-07-agent/76-rag.md)已区分候选交互和纯索引、局部节约与完整重排链路；无跨负载部署证据批准固定窗或全链加速。

### [Jatmo v1](https://arxiv.org/pdf/2312.17673v1)

§4–5 调整的是固定任务能力与任意指令解释的耦合：由教师产生任务标签，给非通用指令基座做任务微调。只审聚合公平对照，不采用输入攻击构造或复现。Table 2 同教师对照六项，有三项任务效用表列持平，另三项低 1% 或 2%；生成质量使用同教师自动评分，分类与生成分母不同。有限安全测试并非全为零，至少有一格 2%；不把摘要里的汇总比率套到每项或独立外部任务。固定任务假设和有限样本不代表对有工具、远程数据或真实授权动作的保障，未验证完整系统的身份隔离、最小权限和审计。[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 的权限隔离独立于模型提示行为；仅报告防御取舍，没有 Books 安全保证。

### [Stateful FastConformer v1](https://arxiv.org/pdf/2312.17279v1)

采用[非作者首公开恢复](../_sources/daily-20240102/INDEPENDENT_FIRST.md#fastconformer-首公开定点恢复)：旧榜没有该 ID，01-01 原榜有一次 New，[同日论文页](https://web.archive.org/web/20240101031016id_/https://arxiv.org/abs/2312.17279)提供 v1，NVIDIA 唯一 Paper 链接指同一 arXiv 对象。12-27 提交/目录日期不证明已有更早正文，按首次可验证的公开稿归 01-01，不作站外完备性承诺。

§3/Fig.1 控制编码器各层未来读域，已确定的 attention/卷积激活才能跨 chunk 复用，不是自回归 decoder KV。§4/Tables 2–4 比较约 114M 的混合编码器和 CTC/RNNT 两类解码器；NeMo ASRSET 3.0 训练组的 CTC 在 LibriSpeech test-other cache 520 ms/6.2% WER 对 buffered 2000 ms/7.7%，不是等右域或时延设置。EIL 不含网络前向耗时；训练 FP16 不等部署精度，硬件、batch、并发、SLO 未由此表证实。仅报告：`MULTIMODAL-REPRESENTATION` [音频可见范围](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#音频时钟空间通道与可见范围)已有按时间窗决定状态可用性；这一局部编码器不改通用打断或端到端成本规则。

### [AI Content Self-Detection v1](https://arxiv.org/pdf/2312.17289v1)

§III–IV/Tables I–II 与附录在当时三个服务生成人口及人类对照上区分生成者与检测者。原始样本 Bard、ChatGPT、Claude 自归因为 0.94/0.83/0.45，Bard 改判另两模型的输出为 0.63；每类由 50 个文本构成，非线上基率或开放人口。产品版本/文本体裁和长度分布不足以证明判别读出了作者身份；不是 provenance 工件或处罚依据，不采用规避内容。仅报告；`PLATFORM-EVALUATION-SYSTEM` [来源真值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#model-self-report-不能拥有输入来源真值)不由模型自报授予。

### [DB-GPT v1](https://arxiv.org/pdf/2312.17449v1)

§2.2/§4.3/Tables 5–6 新报告固定 Qwen/Baichuan 7B 上的 FastChat/TGI 服务测量，不等于既有项目/代码首发。RTX 4090 24 GB、90 GB 主机 RAM、输入 8 token、输出长度设 256、并发 4/16/32；Qwen 7B 并发 4 表列首 token 22/765 ms、整体 4/97 s、总吞吐 258/10 token/s。后端版本、完整计量实现、精度/量化、真实生成长度、重复方差和 SLO 未统一披露；巨大差异只能归属于该测量配置，不能证明整个框架必然快。§4.1 Spider SFT 是另一任务，不作后端对照。仅报告：`INFER-SCHEDULING` 已有真实工作负载和分段延时的选型要求，没有可迁移增量。

### [Olapa-MCoT v1](https://arxiv.org/pdf/2312.17535v1)

§3.2/Eqs.1–6 在 RRHF 的归一化 token 排序与顶项 SFT 上加生成对顶项的平均表示相似度；这不等于约束完整参考策略的 KL，论文不足以证明采用了相同的梯度路径。§4.2/Table 5 原 RRHF、改权 RRHF、SimRRHF 中文数学最高点为 43/44/46%，选取步数不同；Table 6 是围绕最佳点的五个 checkpoint，不是五次独立运行，SimRRHF 方差低于改权 RRHF 但高于原 RRHF。Table 7 错误重采样为 697 旧错题加 303 新样本，50% 对替代数据 D3 的 45%，数据与选择偏差未全控。QLoRA、该中文样本与未统一披露的成本不能外推。仅报告：`TRAIN-RLHF` [奖励与策略目标](../../../../books/part-04-training-system/31-rlhf.md#从-reward-到-policy-objective)已区分这些约束，不引入等价替代。

### [K-PERM v1](https://arxiv.org/pdf/2312.17748v1)

§3.1–3.5 分开外部事实检索、persona 选择与奖励调节，不以 persona 作事实证据。§4/Table 1 在 FoCus 地标对话同生成器的全/预测/真值画像加检索，ROUGE-L 为 31.18/33.47/37.95，真值行暴露选择误差，不是可部署条件。作者的 90 query 盲评与 GPT-3.5 增强同时换输入或生成方式，不是纵向用户效果或等预算增量。线上硬件、精度、完整长度、并发及 SLO 未披露。仅报告：`AGENT-MEMORY` [画像与证据分离](../../../../books/part-07-agent/77-memory.md#memory-粒度必须分层不能用一个-summary-同时承担证据与画像)已有两种记忆状态，局部选择器不改身份和权限语义。

### [SOLAR v2](https://arxiv.org/pdf/2312.15166v2)

[v1 §3 Pretraining](https://arxiv.org/pdf/2312.15166v1#page=3)已说明扩层拼接后的初始化低于原基座，继续预训练才恢复；这不是 v2 首次报告。v2 §2/Fig.1 实增的是按硬件约束和目标规模选 `s=48`，由 32 层基座得到裁剪量 `m=8`；Limitations 说明未确定最优值，继续训练费用限制比较。两版 Table 2 均没有中间 checkpoint、纯层重复或不同裁剪的同预算对照，也无可比部署时延，不能由最终表把收益归给拼接。已有覆盖：`TRAIN-PRETRAINING` [成长训练](../../../../books/part-04-training-system/28-pretraining.md#adaptive-depth计算量也可以成为训练出的状态)已分开扩层初始化、剩余数据/学习率、最终 untied 深度和推理成本，不另在 Ch17 重写层算子职责。

### [RAG Survey v2](https://arxiv.org/pdf/2312.10997v2)

v2 §7.1–7.3/Table 2 整理评价对象、维度和工具，删除 v1 §7.3 对 ARES 无指标限定的劣势判断。核 [ARES v1 §5.1/Table 1](https://arxiv.org/html/2311.09476v1#S5.SS1)，在用已知标签构造的模拟系统排名上，相对 RAGAS 的平均 Kendall τ 差为上下文相关性 +0.065、答案相关性 +0.132；该组任务未覆盖答案忠实度，合成微调 judge、提示式 judge 与人工校准预算也不同。这只是纠正旧综述的参照，不是 v2 新实验或通用 judge 胜率。仅报告：`PLATFORM-EVALUATION-SYSTEM` [按阶段归因](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因)已覆盖不同评价分母。

### [LLM Factoscope v2](https://arxiv.org/pdf/2312.16374v2)

精确比较 §3.4，v1 的 similarity 和 hinge 优化方向表述冲突；v2 改为同类距离小于异类距离一个 margin 的最小化及按距离取最近邻。没有证据说明作者曾按 v1 文本跑错，表值未变。§4.1–4.3/Tables 2–3 对六个 1.5B–13B 模型作按 relation 平衡的分类，四类读出合并较指定单层基线好，但留出 Book-Author 时 Llama2-7B 97.7%、StableLM-7B 69.0%。四张 A100 是实验环境，不是线上延时、精度或并发证明。仅报告：`PLATFORM-EVALUATION-SYSTEM` [sensor 与独立真值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值)已有读出边界；不能据文档纠错认可任意事实检测。

### [LLM-based Smart Reply v3](https://arxiv.org/pdf/2306.11980v3)

v2 §3.1 的八人叙述与 3+6 性别计数不符，v3 §3.2/Table 1 明列 3 pilot 与 15 full。§4.1/Fig.3 有/无起草助手的 N-back 正确率为 79.37%/73.79%；5.58 个百分点（配对 `p=0.025`）是组内观察。v3 §3 的实验总是先无辅助、后有辅助，未随机对换，因而不能拆分助手、练习和顺序效应。消息/分钟和自评负担另计，不能把模拟实验中的产量当成果正确率。§4.3 的过量回复与误导案例反对直接自动发送；没有真实工作绩效、权限或投递审计的长期验证。仅报告：`AGENT-WORKFLOW` 的用户批准与外部写动作仍独立于起草效率。

### [Good Guesser v2](https://arxiv.org/pdf/2307.06166v2)

§6.3/Fig.9 在 WikiTiLo 上增加低质与 sketch，v1 附录已经有灰度。部分判别协议对视觉风格更敏感，生成协议下变化较弱；草图可能抹掉必要视觉信息，且生成较平亦可能来自原模型靠近较低工作点。对比不是冻结同一骨干只改变一段输入，识别与生成还有不同提示/答案格式，不能定位哪层丢失证据，也不建立来源地真值。仅报告：`PLATFORM-EVALUATION-SYSTEM` [完整评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)已有这类模态与读出协议分离。

### [DiffusionVG v2](https://arxiv.org/pdf/2310.17189v2)

v1 已含条件去噪与 proposal 对照，v2 §4/Table 1 新加 TACoS，在同 C3D 特征的 R@1、IoU=0.5 下，1 步 37.05、5 步 38.02。读出还受候选数、特征提取与投票影响；跨方法主表混用视频特征，步数不是总耗时，也未给真实并发/SLO 的配平测量。仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` [迭代状态](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态)已有迭代成本与修正自由度的区别；这是有限的另一定位工作负载，而非新采样器。

### [Multi-Agent Behavior Retrieval v2](https://arxiv.org/pdf/2312.02008v2)

v1 §V.H 已述真实平台，v2 §V.H/Figs.6–7 新展示三个真机演示作检索 query，使用选取的 sim 轨迹加目标演示训练，例中优于仅目标轨迹。没有真机成功率人口或重复数；数据量也改变，不能把差异全归检索。仿真 Tables I–II 不是同一个实物碰撞系统，作者仍观察到相向施力失败，未能验证人工时间、接触稳定性或安全。仅报告：`MULTIMODAL-EMBODIED-VLA` [多来源对齐](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#数据演进从专用演示到多来源对齐)不以单次真机演示批准通用控制。

## 5. 缺口与下一步

- 已解决的归属：FastConformer 采用[独立原件恢复](../_sources/daily-20240102/INDEPENDENT_FIRST.md#fastconformer-首公开定点恢复)，入 §3–4。将来若有早于本窗的独立且实际可读正文，只重开该家族；不据目录标签搬日。`2312.17476` 的同一完整研究已见于 [ACL 2023 原文](https://aclanthology.org/2023.findings-emnlp.241/)，按窗外旧贡献去重。
- 本窗终态保留项：SPLiCe [arXiv v1](https://arxiv.org/html/2312.17296v1) 的 New 对象已见，但 [OpenReview 同名投稿](https://openreview.net/forum?id=PN0SuVRMxa) 缺旧稿的可读时间和可比的日期化正文。取得具公开访问状态与日期的原始 forum/notes、同期 PDF 回放或主办方可定日同稿后，定点重开 `2312.17296` 在 §2–4 的日期、差分和 `TRAIN-DATA` [跨文档 packing](../../../../books/part-04-training-system/27-data.md#tokenizer切分与-packing-的边界) 对比。现章已覆盖按依赖成组、mask 与预算验收；待确认的是检索改变训练长序列的证据。
- 本窗终态保留项：§2 受阻机构缺当期技术索引/具名正文，包含 Seed 未返回的论文和博客实体、Google 普通论文库日切片。[当日账本](../_sources/daily-20240102/CONTINUATION.md#每日机构入口和停止位置)与[来源复核](../_sources/daily-20240102/INDEPENDENT_CONTINUATION.md#来源与代表排除)保存实际入口、可见末项和尝试边界。只有取得可读当日原档、可核日期的官方正文或缺失的明确发布对象时定点重开对应来源行与受影响候选。以上两类外部保留不用于正面证据、Books 或无遗漏断言。
- [NLI Universal Classifiers v1](https://arxiv.org/html/2312.17543v1#S3.SS5) 按[旧模型卡及同期回放](../_sources/daily-20240102/INDEPENDENT_SECOND.md#日期与准入)作同一实验的去重。v1 §3.4–3.5/Fig. 3 的 28 个留一和 64.1/73.4/85.2 组均值与旧卡同命题；逐任务负迁移属于同一实验的呈现/解释，§5 每增加类都需额外前向由既有 NLI 接口导出，未给新的与生成模型可比计时证据，未见足以另计的增量。不改旧归属，不使用精确 commit 日期冒充首次公开。
- 按授权隔离：腾讯混元未访问，不用于候选、Books 或覆盖断言。只有用户授权恢复或提供有权处理的原件时重开。攻击生成相关结果不纳入本次审阅；防御项只做合法聚合，不提供攻击流程或复现细节。

## 6. 复核

复核者：主协调者与 Aquinas（均非日报作者）

结论：通过

[首批及精确证据](../_sources/daily-20240102/INDEPENDENT_FIRST.md)、[四个新增 New 与机构来源](../_sources/daily-20240102/INDEPENDENT_CONTINUATION.md)与[第二批及八个 Replace 回执](../_sources/daily-20240102/INDEPENDENT_SECOND_FINAL.md)合计覆盖 §3–4 的 26 个家族，核对原榜、14 个每日来源、1 个定点来源、具名修订判断及分层排除。落实 SOLAR 的旧版反证、ARES 的正确章节和 Smart Reply 的固定顺序混杂；复算 §3–4 的标题与链接一一对应。余下明确排除项只按列出的样本与信号复核，不称全榜全文阅读。检查 Books 处置，无实际写入。V3 结构与一致性校验通过。
