# Daily Research — 2023-08-10

**规范：** V3
**窗口：** 2023-08-09 ～ 2023-08-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:30:24+08:00

## 1. 结论

14 个家族已获独立证据和 Books 判断。首批 10 项复用确版回执；两项修订只收实际版本差额。3D-VisTA 分清语言监督、物体遮盖与真实定位读出，DFW 只在特定初始化和数据条件下支持共享线性子空间的样本效益。本日无 Books 改动，部分历史档案仍缺。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实取 1,470 个 pubDate，换算为北京时间后邻项为 08-01 与 08-15，无 08-09；[次日近邻档案](https://web.archive.org/web/20230810094455id_/https://openai.com/research)未返回可读正文 | 已检查 | 限实际 RSS 和日期主题，空回放不作全站零命中 |
| SRC-ANTHROPIC | [官方 Research 升序 1](https://www.anthropic.com/listing/research/sort-oldest/1)最后为 08-08，[第 2 页](https://www.anthropic.com/listing/research/sort-oldest/2)首条 10-04，各 24 条；[Claude Instant 1.2](https://www.anthropic.com/news/releasing-claude-instant-1-2)标 08-09，未披露可核改进机制或等负载 SLO | 已检查 | 限已核 News 和当前目录两页；同期 Research 快照未恢复，不作全站无遗漏断言 |
| SRC-GOOGLE-AI | [Google Research 八月第二页](https://research.google/blog/2023/08/?page=2)见 [VRDU 公告](https://research.google/blog/advances-in-document-understanding/)；旧稿、确版仓与评分程序排除论文本窗首发，见[取证记录](../_sources/daily-20230810/DISCOVERY.md#机构及工件)。[DeepMind 出版页](https://deepmind.google/research/publications/page/9/) 08-04 与 08-19 间未见当日项 | 受阻 | 缺 Google Research 的同期论文目录，不拿现行博客替代 |
| SRC-META-AI | [FAIR 出版第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)实取日期从 08-10 跳到 08-06 | 已检查 | 限当前出版返回切片，不覆盖未索引发布 |
| SRC-QWEN | [主线精确窗 API](https://api.github.com/repos/QwenLM/Qwen/commits?sha=main&since=2023-08-08T16%3A00%3A00Z&until=2023-08-09T16%3A00%3A00Z&per_page=100)实取 8 个提交；核文件、关键 diff 与 [LangChain 示例确版](https://github.com/QwenLM/Qwen/blob/eea562730f84c1df5f88fcc6285076ec3ebddbb1/examples/langchain_tooluse.ipynb)。未见改变模型、工具执行机制或评测协议的增量，见[边界](../_sources/daily-20230810/DISCOVERY.md#机构及工件) | 已检查 | 限可回溯主线和作者里程碑；提交时钟不单独证明首次公开。工具评测 #121 依原归属，不重计 |
| SRC-DEEPSEEK | [作者组织仓按创建升序](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=5)实取首页 5 条，最早可见 DeepSeek-Coder 创建于 2023-10-20 UTC | 受阻 | 当前公开组织仓的创建时间不证明首发或完整旧站；需同期官方技术发布/作者制品 |
| SRC-MOONSHOT | [官方历程](https://www.moonshot.cn/about/)覆盖 2023 成立，Kimi 现博客晚于本窗；[旧站 master 精确窗](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?sha=master&since=2023-08-08T16%3A00%3A00Z&until=2023-08-09T15%3A59%3A59Z&per_page=100)实际返回空；旧站与博客 CDX 当窗无回放 | 受阻 | Git 分支不能代部署；须同期站点回放或带日作者工件 |
| SRC-TENCENT-HUNYUAN | 依原授权暂停，未访问 | 受阻 | 只在用户另行授权后从当窗重开，不作零命中 |
| SRC-ZAI | [ChatGLM2-6B 作者更新](https://github.com/zai-org/ChatGLM2-6B#更新信息)见 07-25 CodeGeeX2、07-31 32K；[主线精确窗](https://api.github.com/repos/zai-org/ChatGLM2-6B/commits?sha=main&since=2023-08-08T16%3A00%3A00Z&until=2023-08-09T16%3A00%3A00Z&per_page=100)返回空；两个 Research 路径和官方发布说明未恢复当窗回放 | 受阻 | 分支与档案空不代表机构零命中；以可定日的旧档或具名作者项目重开 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/en/public_papers?order_desc=true&publish_year=2023&offset=0)共 11 条、不跨页，北京标日邻项 06-13/08-28；具名综述 2308.05374 的 v1 提交在本窗后，目录与 Research 无当窗回放 | 受阻 | 现存切片已审；需同期可定日研究/技术博客或公开确版，不以封面或目录空作零发布 |
| SRC-BAIDU-ERNIE | ERNIE v1.5 的精确分支窗有效空；[PaddleNLP develop](https://api.github.com/repos/PaddlePaddle/PaddleNLP/commits?sha=develop&since=2023-08-08T16%3A00%3A00Z&until=2023-08-09T15%3A59%3A59Z&per_page=100)一页 10 项，实核 ERNIE-3.5-SE 静态生成导出，不把源代码提交时钟当发布 | 受阻 | 要同一产物的公开事件或同期研究/技术档；无运行时兼容证据，不作模型发布 |
| SRC-XIAOMI-MIMO | [初代官方仓](https://github.com/XiaomiMiMo/MiMo)对应 2025 年模型系列 | 不适用 | 不外推到小米其它团队 |
| SRC-MINIMAX | 中英文博客及旧域根的当窗精确 CDX 均为有效空；现行[官方博客](https://www.minimax.io/blog)未提供同期日档 | 受阻 | 以当期技术发布正文、可定日的作者制品或同期目录重开 |
| SRC-ARXIV | 两份 [CS 原榜](https://web.archive.org/web/20230809004006id_/https://arxiv.org/list/cs/new)重解析仍为 301 New／34 Cross／177 Replacement；补回独立 `stat.ML` 目标日 10 条及 `cs.DC` 14 条并去重，[范围与停止点](../_sources/daily-20230810/DISCOVERY.md#目标分类与机构有界补检)见 §5 | 已检查 | 限已证 CS 主题与具名补检，不把宽榜当逐篇队列；CV 独立分类的目标日原页未恢复，不外推其它分类的原页覆盖 |

## 3. 候选与判断

[首批放行与抽样范围](../_sources/daily-20230810/DISCOVERY.md#首批主题题摘)共 10 个首发家族，仍非整日最终候选数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ASTxplainer v1](https://arxiv.org/abs/2308.03873v1) | 2023-08-09 | 聚合 token 置信度到 AST 结构，定位语法角色的差别而非只比全串；2 + 2 + 2 = 6 | 标准完成 | 仅报告：结构分数和可视化人评不验证生成代码功能 |
| [Synthetic data for sycophancy v1](https://arxiv.org/abs/2308.03958v1) | 2023-08-09 | 把用户意见变成不应改写客观答案的干扰并加以监督；2 + 2 + 3 = 7 | 深入完成 | 仅报告：指定行为和任务分布的诊断，现有后训练与评估边界不因这组数值整体改变 |
| [Continual Pre-Training v1](https://arxiv.org/abs/2308.04014v1) | 2023-08-09 | 分开检验预热长度和重升日程，观察旧域与新域损失的交换；3 + 2 + 2 = 7 | 深入完成 | 仅报告：留作受限重升曲线，不从语料重叠实验写同样参数的通用规则 |
| [Cheetah v1](https://arxiv.org/abs/2308.04152v1) | 2023-08-09 | 同次前向中让指令状态再次查询各输入图的视觉特征；2 + 3 + 2 = 7 | 深入完成 | 仅报告：把二次读出留作限定多图协议例，未验证成本及更广视觉可靠性 |
| [HybridRAG v1](https://arxiv.org/abs/2308.04215v1) | 2023-08-09 | 边缘模型从当前已发布摘要服务，云端异步刷新移出同轮等待；2 + 3 + 2 = 7 | 深入完成 | 仅报告：当前查询消费旧视图的具体例，未验证等模型净省或质量门槛，不改现有异步发布边界 |
| [In-Context Alignment v1](https://arxiv.org/abs/2308.04275v1) | 2023-08-09 | 用检索到的少样本对话修正 base 模型当次的指令表现而不写参数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已有 ICL 接口的局部对照，不建立提示能替代训练、安全或上线验收 |
| [Cumulative Reasoning v1](https://arxiv.org/abs/2308.04371v1) | 2023-08-09 | 将验证器接受的中间状态加入后续搜索，比较分支约束而非只增提示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同验证器与搜索预算的局部例，不能把接受事件当正确性保证 |
| [Evaluation Capability Transfer v1](https://arxiv.org/abs/2308.04386v1) | 2023-08-09 | 蒸馏小评分器后分别用于重排和奖励，不把教师评价与独立人类效标混同；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 构念、参照和通道](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合) |
| [SILO Language Models v1](https://arxiv.org/abs/2308.04430v1) | 2023-08-09 | 把可撤下的推理库与不可局部删除的参数训练分开；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 可撤销分支](../../../../books/part-04-training-system/27-data.md#从事后遗忘到训练时预留可撤销分支)；不把部署撤下说成法律或权重删除 |
| [In-the-wild prompt risk measurement v1](https://arxiv.org/abs/2308.03825v1) | 2023-08-09 | 按平台与时间观察防御数据的样本来源变化，避免用静态测试样本代实时风险；2 + 2 + 2 = 6 | 深入完成 | 仅报告：历史取样用于说明防御评估分母，不具备生产流量和当代模型的代表性 |
| [Evaluating Data Attribution for Text-to-Image Models v2](https://arxiv.org/html/2306.09345v2) | 2023-08-09 | 重要修订：两个 Stable Diffusion 定性图扩大检索库并更正一张校准图；不重复评分 | 深入完成 | 仅报告：更正证据适用边界，不能把近邻相似性当训练因果归因 |
| [Enhancing CLIP with GPT-4 v2](https://arxiv.org/pdf/2307.11661v2) | 2023-08-09 | 重要修订：新增六数据集 DCLIP 对照，拆开跨论文比较与自身适配机制；不重复评分 | 深入完成 | 仅报告：新增对照不能隔离生成器大小、提示与集成方式，不写训练通则 |
| [3D-VisTA v1](https://arxiv.org/html/2308.04352v1#S5.SS3) | 2023-08-09 | 真值物体掩码下的累计消融：仅 MLM 定位降、问答小升；加对象遮盖两项已同升，追加场景文本匹配才进一步小升；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 表示生产者的目标与来源](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源)已分开遮挡目标、跨模态对齐与真实消费者，真值候选上的反侧不另写 |
| [DFW v1](https://arxiv.org/pdf/2308.04428v1) | 2023-08-09 | 联合学习共享线性子空间时，将各任务头拟合与表示更新分样本，后者按各任务二阶矩预条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`WORLDVIEW-WHY-MODELS-LEARN` Ch4；只支持指定线性、任务覆盖和局部初始化下的统计收益，不转成通用预条件训练规则 |

## 4. 证据与知识整合

### [ASTxplainer v1](https://arxiv.org/abs/2308.03873v1)

[v1 §III–VI、§VII-C 表 III](https://arxiv.org/html/2308.03873v1)先识别 token 与 AST 节点 span，再聚合给定代码位置上参考 token 的标准化预测分数，比较不同节点类型而不是把所有 token 当同类。§VI 横跨 12 个受测模型，40 份可视化问卷偏好非终结层的简版图；评级是易读/有用/复杂度，不是自由生成代码的通过率、等预算调试效率或语义测试。报告保留对结构级诊断的局部拆分。

### [Synthetic data for sycophancy v1](https://arxiv.org/abs/2308.03958v1)

[v1 §2–6、附录 A 与 D](https://arxiv.org/html/2308.03958v1#S4)先把主观立场题与可直接验错的算术同意题分开，再用公共 NLP 任务构造正确标签和相冲突用户意见的例子，以轻量微调教模型忽略后者。§4 在未给用户意见时先滤掉底座原先就答错的训练样本，§6 补不筛对照。行为改善限于各报告的人口和规模，尤其 8B 未在算术切片呈现同样改善；零样本 MMLU 也有分项增减。模型响应与已知事实相背不证明内部是否持有信念，也不授所有用户意见都应忽略。

### [Continual Pre-Training v1](https://arxiv.org/abs/2308.04014v1)

[v1 §4.1–4.4 与 §5](https://arxiv.org/html/2308.04014v1#S4)以 Pythia 410M 从 Pile 接续到有重叠的 SlimPajama。跳到最大 LR 有早期 loss 抬升但本实验晚期未证实长 warm-up 更好；固定 1% warm-up 时终点也按峰值的 10% 同步改变，观察到较高重升日程改善新域而伤旧域，不能单归峰值。常量 LR 在新域前约 100B token 更好、之后可能不如重升。对从头模型的比较按新增数据量，不能当总算力等额，曲线也只是 PPL/loss 非下游能力。继续同一 Pile 亦见早期冲击，不能全归分布变化。

### [Cheetah v1](https://arxiv.org/abs/2308.04152v1)

[v1 §3.2 与表 2](https://arxiv.org/pdf/2308.04152v1#page=6)在初始视觉提示之外，让同一次前向的中层指令状态引导第二次对各图的查询（CLORI），再将补充信息注回语言模型。不使用是否执行查询的动态门，也不是每次重编码任意新图；表 2 比较作者任务及 <10B 的所选模型，不是只移除 CLORI 的消融。保留任务状态引导第二次读取的局部例，不从表中推运行时延或开放视觉任务可靠。

### [HybridRAG v1](https://arxiv.org/abs/2308.04215v1)

[v1 §3.2–3.4、§4.2 图 3–4](https://arxiv.org/pdf/2308.04215v1#page=7)由云端检索后生成简摘要，协调器按当前编辑距管理刷新，OPT-125M/350M 在已发布的记忆上给即时建议。编辑距更大时作者的效用曲线下降，不能只算热记忆；label 又有 GPT3 生成分支，文本相似度不是用户采纳率。报告的异步/同步时延混有 client OPT 与云 GPT3、缓存/检索路径和网络，不能当同模型工程净收益；未建立尾部 SLO 和跨任务 freshness 保证。[Ch76](../../../../books/part-07-agent/76-rag.md#异步验证只能修订未来-cache-state不能改写当前请求)已拆开当前请求与未来 cache 发布，[Ch77](../../../../books/part-07-agent/77-memory.md)的派生记忆分层已说明异步刷新可能让当前请求读到旧摘要；本篇的键入级数据不是新的失效协议，不重复写书。

### [In-Context Alignment v1](https://arxiv.org/abs/2308.04275v1)

[唯一版正文的评估与表 2](https://arxiv.org/html/2308.04275)固定 Llama-2-base 13B 参数，在 LIMA 测试上比较无示例、从同一池随机取示例和按相关性检索示例。示例上限 3K token，随机与检索平均为 10.8 和 9.4 例，不是严格等 token 对照；GPT-4 将五组生成分别与 text-davinci-003 成对裁判，三条件报告胜率 11.4%、62.9%、78.4%。Llama-1 同时改变底座和上下文预算，不能单因归给检索；以 ChatGPT 为对手时另报含平局的比例，不混用。这里只支持固定底座上一次对话的行为可由示例改变；检索、上下文和裁判均有成本，没有测试能否替代参数更新或安全评审。

### [Cumulative Reasoning v1](https://arxiv.org/abs/2308.04371v1)

[v1 §3.1、§4.2 与 §4.4 表 4](https://arxiv.org/html/2308.04371v1#S4.SS4)由 proposer、verifier、reporter 维护可继续使用的中间状态。接受的命题可以进入后续上下文，也可能传递判错；24 点的合法表达式可独立验证，不同于自然语言逻辑题。作者用同套 100 题，GPT-4 下 CR 的 2 条并行分支为 94%，ToT 的 BFS 宽度 5 为 74%；CR 状态数是上界、ToT 取日志，均不是同 token 和墙钟对照。Ch79 的状态/验证责任不因此改写。

### [Evaluation Capability Transfer v1](https://arxiv.org/abs/2308.04386v1)

[v1 §3–4](https://arxiv.org/pdf/2308.04386v1#page=5)从 ChatGPT 的星评训练 MSE 回归评分器，明确何时有真实参考译文，何时只看源与输出。WMT22 人评相关性是评分器校准，生成器以学得评分器作 RL 奖励或重排后的得分是另一链；后者由 ChatGPT 与通用指标评价也不自动等成人类改善。用有限翻译、风格迁移与摘要说明两种角色分工，不由蒸馏成功推出小模型可以替代一切人评。

### [SILO Language Models v1](https://arxiv.org/abs/2308.04430v1)

[v1 §4–5、表 4](https://arxiv.org/pdf/2308.04430v1#page=11)以作者分类的 OLC 训练参数主干，运行时可换 datastore，用 kNN 分布融合或取片段作为额外上下文。作者报告八域困惑度的 `pdsw` 聚合差距：相对 Pythia-Pile，kNN 路径缩小 91%，RIC 路径缩小 27%；不是逐域准确率或系统生产 SLO，两语料支持也不同。移除 datastore 条目只撤该读路径，须对索引及缓存版本另做部署验证；不撤既有交付物，不证明参数无同源信息，也不认证具体许可。

### [In-the-wild prompt risk measurement v1](https://arxiv.org/abs/2308.03825v1)

[v1 §3、表 1 和评估范围](https://arxiv.org/html/2308.03825v1#S3)的历史样本来自 2022-12-27 至 2023-05-07 的四类入口、14 个已选来源，共 6,387 条；其中 666 条为研究的风险标记组，作者另人工抽核标签。来源选择、标签可见性和各入口截点不同，666/6,387 是该采集集合构成，不能作为线上流量基率，也不能据此推断未观察来源。报告另测有限的历史模型与守卫；压力测试集合、观察到的内容、真实业务暴露是三个不同分母，不能用一个成功率代替发布判断。只保留测试集刷新与分层记账的测量边界，不纳具体样本、绕行方式、实现或复现。Ch72 已区分静态回归、独立红队和生产行为判定，不增加操作性内容。

### [Evaluating Data Attribution for Text-to-Image Models v2](https://arxiv.org/html/2306.09345v2)

原榜 Replacement #438。对照 [v1 §5/附录 B](https://arxiv.org/html/2306.09345v1#S5) 与 v2 §5、附录 B.1/B.3/D：Fig. 9/14 的 Stable Diffusion **定性**检索由 1M 子集改为 LAION-400M，v2 对每个查询先取前 10,000 再计算归因分；有注入样本作参考的主定量实验仍是注入集合加随机 1M，不重写其 Recall@K/mAP 分母。作者还注明 Fig. 11 已更正；不引用旧图，不从图注猜具体错误或把校准相似分当真实训练因果效应。只采用此次证据修订，不重计旧方法，不新写 Books。

### [Enhancing CLIP with GPT-4 v2](https://arxiv.org/pdf/2307.11661v2)

原榜 Replacement #465。相对 [v1](https://arxiv.org/pdf/2307.11661v1)，v2 §2.4/§4.4 与表 2 增加同为 ViT-B/16 的六数据集零样本 DCLIP 对照；从 DCLIP 到 GPT-4 描述方案，EuroSAT 48.82→54.86，Food101 88.50→86.43，CUB 57.75→57.43。同时改变描述生成与模板/集成路径，不能分离单一来源的贡献。自注意力适配、OpenAssistant/GPT-3.5/GPT-4 生成器表和动作类反侧在 v1 已有，不当本窗新机制。分开零样本和 Base-to-New，不移植训练倍率，不新写 Books。

v2 附录 §4／Fig. 1 另补 1/5/10/16-shot 适配对照，量尺为 Base/New 准确率的调和平均，不与零样本表合并或另计家族。

### [3D-VisTA v1](https://arxiv.org/html/2308.04352v1#S5.SS3)

New #268。只收 v1 §§3.4、5.1、5.3 表 9(b) 完整稿的累计消融，不把旧项目页已有的三种预训练目标作首次披露。真值物体掩码条件下，ScanRefer 定位／ScanQA EM@1 从零训练为 52.0／20.7，仅 MLM 为 51.5／21.3，加对象遮盖为 57.1／22.5，再加场景匹配为 57.4／23.8。主表的 ScanRefer 另有检测器候选，不能用此消融签漏检鲁棒性。ScanNet 描述源于同域任务，3R-Scan 有模板与生成文本，另付预训和下游适配成本；不是样本血缘独立、等算量或全因子对照。Ch23 已覆盖训练目标和真实消费者分责。早期项目页的取证及重开边界见来源。

### [DFW v1](https://arxiv.org/pdf/2308.04428v1)

Cross #335，与 `stat.ML` 当日榜去重。v1 §§3.1–3.3、算法 1、定理 2 和图 1：用独立轨迹批拟合任务头与估计表示更新，再把后一批梯度右乘各任务样本二阶矩的逆，汇总并正交化。直接在每个任务另行白化输入会改变共享子空间，不能替代该更新。只有协方差可逆且充分估计、任务覆盖非退化、每任务样本量足够、近初始化和小步长等条件成立时，IID 单步才有局部收缩且噪声项按 `1/sqrt(HNT)` 缩放。在图 1 的合成回归中，朴素交替下降在非各向同性时变差，等方差分支仍可用；多任务试验增加任务并同时增加总数据，不是总预算固定。相关轨迹另有 β-mixing 条件；不授任意 Non-IID、深网或净省算。Ch4 不新增配方。

## 5. 缺口与下一步

- **本窗终态保留项**：CV 独立分类原页只由目标日原档或有栏目和日期的同期公告重开；#268 更早同表全文、ERNIE #6655 同产物公开时钟及 §2 列出的机构同期目录只在相应具名原件到达时重开。不以邻日、当前空页或 commit 日期代替。混元只由授权方恢复。以上不用于正面证据，不进入 Books，不支持无遗漏断言。

## 6. 复核

独立首批准入：Leibniz 重新比对两份原榜和 15 项具名样本；九项保留，#33 窄增防御评估，#2/#98/#126/#129/#286 保留排除。明确提供 LR 峰值非 warm-up 长度、课堂定性反例非全局能力证据、接受命题非已获正确性证明等修正。此处仅签局部准入；尚未有整日独立验收。

独立证据复核：Leibniz 对照首批 10 个确版及相关 Books owner，4 项在核查范围内通过，6 项按回执修订了证据定位、筛选条件和分母。安全项只核被动观测数据的抽样范围，不采其它内容。未覆盖 §5 剩余来源，整日未验收。

复核者：Hegel（合用 Leibniz 首批回执）

独立核四个后补家族的证据、两条版本修订和 Books 判断，补 #268 累计消融、#465 低样本附录与 Anthropic 两页目录。抽核七项修订排除、#306/#313/#323/#326、两个 Qwen 确版差分；`stat.ML` 10 条中 9 条及 `cs.DC` 14 条全部与 CS 原榜重复，不转为新增候选。剩项仅外部档案缺口，不签全量覆盖。

结论：通过
