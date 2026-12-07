# Daily Research — 2024-07-18

**规范：** V3
**窗口：** 2024-07-17 ～ 2024-07-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:12:21+08:00

## 1. 结论

分词逐条可逆与文本分布还原是两个层次：在 token 侧已经得到一致估计时，解码能否还原目标分布取决于编解码复合是否保持它；已将这条边界补进 Ch11。其余证据同样提醒不要拿代理量代替目标：固定总 KV 预算可通过跨 attention head 重新分配收紧局部删失界，但仍须验下游质量；单针回读不能替代多证据推理；答案正确率也不能代替人能否核验答案。PipeInfer 则把草稿未就绪和错误草稿的成本从主路径中分开，在单请求流水线给出受限证据。

原榜为 515 New、54 Cross、295 Replacement（原始发现条目，不是有效研究数）。本窗有界筛选后有 26 个唯一家族：21 篇当日 arXiv 首稿、1 篇 OpenAI 作者首发、4 项既有家族的重要修订。26 个家族均完成证据审阅（19 项标准、7 项深入），1 处 Books 整合已独立写后复核，2 项已有覆盖，其余保留为受限报告证据；无实验复现、生产验收或原代码兼容性核验。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)查 7 月 10/17/18 日近邻；7 月 17 日唯一技术事件为 Prover-Verifier Games。 | 已检查 | RSS 不保证覆盖作者的其他渠道。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)按 16–17 日日期近邻及相关主题查找；Anthology Fund 不含技术机制。 | 已检查 | 无本窗入选；不由新闻列表推出版物全集。 |
| SRC-GOOGLE-AI | [Google Research 七月档](https://research.google/blog/2024/07/)至月末、[DeepMind 七月新闻](https://deepmind.google/blog/page/9/)及目标日官方域定点；7 月 18 日代码迁移另窗。 | 已检查 | Blog 不等于完整期刊及会议索引。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)按训练/模型/推理主题定点，核到 6 月 FAIR 研究模型和 7 月 Llama 3 报告。 | 受阻 | 未恢复本窗原始历史出版目录；独立 arXiv 合作论文不代替此入口。 |
| SRC-QWEN | [Qwen RSS](https://qwenlm.github.io/blog/index.xml)读目标日前后 6 月 7 日、8 月 8 日；另核 arXiv 当日 Qwen2 报告 v2。 | 已检查 | v2 修正重要公式，按同家族修订审阅，不算新论文。 |
| SRC-DEEPSEEK | [官方更新列表](https://api-docs.deepseek.com/updates/)下至 7 月 24–25 日、[组织项目](https://github.com/deepseek-ai)和目标日主题定点。 | 受阻 | 尚无本窗同期技术目录。 |
| SRC-MOONSHOT | [Kimi 更新](https://platform.kimi.com/blog/posts/changelog)七月近邻、[MoonshotAI](https://github.com/MoonshotAI)及目标日主题定点。 | 受阻 | changelog 不是本窗完整研究索引。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，含不可拆分替代路径。 | 受阻 | 未访问，不记零命中；只在用户恢复时重开。 |
| SRC-ZAI | [智谱 Research](https://www.zhipuai.cn/zh/research)与 7 月 17 日 GLM/训练/推理定点。 | 受阻 | 未恢复本窗可核历史目录。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)2024 页 `0/20/40` 至末页；[研究/Blog](https://seed.bytedance.com/en/research)对应接口美区 `0/20`、中文 `0/20/40` 至末页。 | 受阻 | 论文入口未有目标日条目，技术 Blog 七月切片未恢复。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[版本档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)及目标日/主题定点。 | 受阻 | 现有版本档不能替代同期技术 Blog。 |
| SRC-XIAOMI-MIMO | [官方首代 MiMo](https://github.com/XiaomiMiMo/MiMo)晚于本窗。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)技术入口及 8 月近邻定点。 | 受阻 | 现存索引未恢复七月同期技术档。 |
| SRC-ARXIV | [7 月 17 日三段 CS 原公告](https://web.archive.org/web/20240717015747id_/https://arxiv.org/list/cs/new)按主线做有界筛选并去重；详见[关键词、停点和排除](../_sources/daily-20240718/DISCOVERY.md)。 | 已检查 | 属主题检查，不是对宽榜全文逐项审阅。 |
| SRC-OPENREVIEW | CharED 同题备选日期：[Workshop](https://fm-wild-community.github.io/index_2024.html)与[同题页面](https://openreview.net/forum?id=HOjEOnuwAR)定点；仅此前稿日期线索，不扫会议目录。 | 受阻 | Forum 和 API 需要额外验证，没有可核的更早公开日期；用户暂停的其他指定 ID 未访问。 |
| 表外：[H2O.ai](https://h2o.ai/company/press-media/2024/h2o-announces-the-launch-of-danube3-series/) | 目标日新闻、研究索引及已独立处理的技术报告家族对照。 | 已检查 | 新闻不带独立的新机制或可考证的 artifact 首公开条件。 |
| 表外：[Hugging Face](https://huggingface.co/blog/smollm) | [作者 PR](https://github.com/huggingface/blog/pull/2217)公开与合入两个时间点，比较先期同机制和公开文章。 | 已检查 | 本窗合入不重复收录窗外已经公开的受控结论。 |

未加载周频站点。其他按需入口未见本窗新会议出版批次或影响机制/正确性的独立发布；ICML 主会议为 7 月 21–27 日，未把 later workshop 发文倒计本日。机构原始检查细节见[证据记录](../_sources/daily-20240718/DISCOVERY.md#原始机构入口与窄补检)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Prover-Verifier Games](https://cdn.openai.com/prover-verifier-games-improve-legibility-of-llm-outputs/legibility.pdf) | 2024-07-17 | 分开优化数学答案正确与人能快速核查；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有真值的单任务、受试人评边界 |
| [Discrete Diffusion Language Model](https://arxiv.org/html/2407.10998v1) | 2024-07-17 | 条件摘要的加噪策略需匹配 encoder/decoder 信息流；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少步高速度与质量下降同测 |
| [CharED](https://arxiv.org/html/2407.11009v1) | 2024-07-17 | 把局部融合单位从模型私有 token 换成共享字符候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两模型的近似决策接口 |
| [DLO](https://arxiv.org/html/2407.11030v1) | 2024-07-17 | 密集增深与按 token 跳 MLP 可分开选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控模型 FLOPs，不给服务 SLO |
| [EfficientQAT](https://arxiv.org/html/2407.11062v1) | 2024-07-17 | 分开 block 参数训练与全模型仅训练 scale 的预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定分组/模型及量化 kernel |
| [WeLore](https://arxiv.org/html/2407.11239v1) | 2024-07-17 | 按矩阵谱分配秩比等秩压缩更可控；2 + 2 + 2 = 6 | 标准完成 | 仅报告：结构相关性及模型切片 |
| [PADRe](https://arxiv.org/html/2407.11306v1) | 2024-07-17 | 结构化线性与逐元素乘积的多项式算子替换特定视觉注意力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相关线性算子假设和视觉实验 |
| [SPINACH](https://arxiv.org/html/2407.11417v1) | 2024-07-17 | schema 不完整时按观察结果发现关系再查询；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Wikidata 与有限工具轨迹 |
| [LOTUS](https://arxiv.org/html/2407.11418v1) | 2024-07-17 | 语义操作接口可交换执行计划，但不能免验漏召回；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限工作负载，不声称通用代数等价 |
| [States Hidden in Hidden States](https://arxiv.org/html/2407.11421v1) | 2024-07-17 | 合成加法可探测到中间和，但可解码与计算因果要分开；2 + 1 + 2 = 5 | 深入完成 | 仅报告：复核更正边界，不采用有歧义的桥接描述 |
| [LRQ](https://arxiv.org/html/2407.11534v1) | 2024-07-17 | PTQ 中用低秩 scale 参数限制少样本重建的自由度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实验口径非普遍泛化保证 |
| [Understanding Counting in Small Transformers](https://arxiv.org/html/2407.11542v1) | 2024-07-17 | 同一计数任务有关系式与清单式解，约束决定由谁实现计数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：人工词表与单层受限模型 |
| [Adaptive KV Eviction](https://arxiv.org/html/2407.11550v1) | 2024-07-17 | 固定总预算下允许不同 head 保留不同数量的 KV；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45：从统一额度到随 Workload 变化的保留预算](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算) |
| [QVD](https://arxiv.org/html/2407.11585v1) | 2024-07-17 | 视频去噪时间特征和 per-channel 范围分布需要不同量化控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三类视频生成任务的 PTQ |
| [The Foundations of Tokenization](https://arxiv.org/html/2407.11606v1) | 2024-07-17 | 原文分布还原的充要条件不同于逐条往返；3 + 1 + 3 = 7 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11：Normalization 与可逆性](../../../../books/part-02-model/11-tokenizer.md#normalization-与可逆性) |
| [DiT-MoE](https://arxiv.org/html/2407.11633v1) | 2024-07-17 | 对扩散 sparse routing 单独量测 step、空间、类别；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像条件扩散实验与 FLOPs |
| [MINI-LLM](https://arxiv.org/html/2407.11681v1) | 2024-07-17 | 用前向估梯度参与裁剪，换回传播内存为评估次数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：测试模型、剪枝率及恢复训练 |
| [Exploring Quantization for Efficient Pre-Training](https://arxiv.org/html/2407.11722v1) | 2024-07-17 | 同位宽下梯度和 Adam 二阶状态比权重更脆弱；2 + 2 + 2 = 6 | 标准完成 | 仅报告：线性 fake quant 对照，不是生产配方 |
| [SwitchCIT](https://arxiv.org/html/2407.11780v1) | 2024-07-17 | 用任务路由加独立 PEFT 参数隔离遗忘和路由错误；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已有任务集合，不证明新任务迁移 |
| [PipeInfer](https://arxiv.org/html/2407.11798v1) | 2024-07-17 | 主路径不等草稿，区分可取消计算与已提交 KV；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少量节点配置、单请求和 greedy 输出 |
| [InferAct](https://arxiv.org/html/2407.11843v1) | 2024-07-17 | 在高影响动作前检验轨迹是否仍指向原任务；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防守评价，不把分数当授权 |
| [NeedleBench](https://arxiv.org/html/2407.11963v1) | 2024-07-17 | 分开单条提取、多条提取与依赖多条证据的推理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成及百科资料，非真实百万窗验收 |
| [MeanCache v3](https://arxiv.org/html/2403.02694v3) | 2024-07-17 | 重要修订：增加对话链检查和上下文误命中对照；不重复评分 | 深入完成 | 仅报告：有限构造数据，非隐私/隔离保证 |
| [UltraFeedback v2](https://arxiv.org/html/2310.01377v2) | 2024-07-17 | 重要修订：加入第二模型判官与独立真值复判；不重复评分 | 深入完成 | 仅报告：聚合一致率会掩盖推理裁判差异 |
| [The Importance of Online Data v2](https://arxiv.org/html/2406.01462v2) | 2024-07-17 | 重要修订：补普通聊天及一项 held-out reverse KL 对照；不重复评分 | 深入完成 | 仅报告：局部正则漂移，不声称 online 全面更优 |
| [Qwen2 Technical Report v2](https://arxiv.org/html/2407.10671v2) | 2024-07-17 | 重要修订：Eq. 2 为被选专家的输出补上路由系数；不重复评分 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21：Router 的 tensor shape](../../../../books/part-02-model/21-moe.md#router-的-tensor-shape) |

## 4. 证据与知识整合

### [OpenAI Prover-Verifier Games](https://cdn.openai.com/prover-verifier-games-improve-legibility-of-llm-outputs/legibility.pdf)

官方 7 月 17 日研究页与 RSS 确定首公开，后来的 `2407.13692v1` 是同一家族。作者 PDF §4.2、Fig. 4 与 §4.3.3、Fig. 8：同一类有真值的基础数学题，只奖励答案正确可降低限时人评辨错表现；加入单独的核查性目标与较弱的判别模型，训练到末轮的人评大致回到初始化水平，而解题准确率高于初始化、低于只训正确率的基线。§4.3/Fig. 5 与 §6：判别方太弱训练会不稳；题目真值与人评可获得，是协议前提，不是任意大模型内部推理忠实、跨域或可靠性的认证。额外训练和独立人评的成本不可忽略，未见可泛用的吞吐证据。

### [Discrete Diffusion Language Model](https://arxiv.org/html/2407.10998v1)

§3.1 不是逐步 AR 输出：使近似源-目标语义对齐参与遮蔽分配；另一分支 §3.2 的 CrossMamba 允许在随机吸收噪声下做 encoder-decoder 条件建模。§4.2.1 Table 2 的 CNN/DailyMail 实验中，2 步 semantic-aware 与 CrossMamba 的采样速度都高于 BART，但 ROUGE-L 分别降为 27.5、19.7（BART 40.1）；不能把少步的速度和另一步数的质量合成。采样设备报告为单 RTX 3090，具体该表的 batch、实际长度分布和精度未披露，不引用吞吐倍率。§5 组件互换仅支持在这些任务上的组合相容性。

### [CharED](https://arxiv.org/html/2407.11009v1)

§2 Alg. 1 将各模型当前 token 候选按下一字符聚合，字符被选中后丢掉不相容路径；各路处在自己的 token 边界时刷新分布。不同 tokenizer 可共用同一输出决策单位，但不能把这当成完整 token 路径的无损边缘化、一次调用或任意模型对都提升。§3–4 固定三类历史任务比较两路组合和各本体，数学与代码型组合在部分混合权重保留各自优势，另一组改善较弱；必须能取得候选分布并分别驱动两模型，没计真实服务 SLO。

### [DLO](https://arxiv.org/html/2407.11030v1)

§3.1–3.4 从增插后保持原函数的近似初始化起步，在 SFT 中以层输入和输出相近程度形成路由目标，运行时逐 token 决定是否走 MLP；attention 不随之跳过。§4.2–4.3 对比密集扩张、不同剪跳率和已有模型，FLOPs 可下调但密集分支通常仍有更好精度；附录列注意力随意跳过造成解码不稳定的反例。决策为质量预算富余时可尝试稀疏深度，不把理论节省、稀疏路由或容量扩充等同真实批处理提速。

### [EfficientQAT](https://arxiv.org/html/2407.11062v1)

§3 Eq. 1/2 先按 block 重建同时更新权重/量化参数，接着固定整网整数权重端到端只更新 step size；是将局部自由度和整网训练状态成本拆开，不是无训练 PTQ。§4 Tables 1、8：Llama-2-70B W2G64 指定 zero-shot 评价平均准确率 69.48 对 FP16 72.41（相差 2.93 个百分点）；两阶段各取 4096 个 RedPajama 样本，长度 2048/4096、训练 batch 2/32，作者共 40.9h/单 A100-80GB，不是请求基准。Table 9 为 BitBLAS 线性 GEMV 微基准，不等端到端方案；后续激活、KV、请求长度和并发仍须核算。

### [WeLore](https://arxiv.org/html/2407.11239v1)

§3 按每个矩阵归一化的奇异值谱阈值得到异质 rank；§4 将易压缩矩阵的因子作为可训部分。§5.2/Figs. 5–7 在 Llama-2 和指定语料、相近压缩率上对比等秩等分配及不同可训子集；扫描/分解和当前任务重训仍付费。由谱和梯度结构的关联不能推出普遍因果或在不同 checkpoint 上相同 rank；保留受测矩阵结构改变的设计线索，不采购报告中未验证的线上收益。

### [PADRe](https://arxiv.org/html/2407.11306v1)

§3.4–3.6 把多次线性变换、逐元素乘法和不同多项式阶数组成算子；没有全 `N×N` attention 矩阵仅对指定结构的线性变换成立，任意密集混合不自动线性。§4 Tables 2–5 对比 DeiT、检测和受测硬件实现；设备速度依实现与算子，不能把近似视觉效果、板上局部结果或某种代数包含关系推出生成模型的因果 cache 正确性。

### [SPINACH](https://arxiv.org/html/2407.11417v1)

§4 将可读实体/属性发现、结果回看和查询分开，Agent 根据迭代观察补未知 schema。§5 将旧数据集、复杂新问题及返回集合的 F1 对比，并区分任务理解、图谱检索和查询构造错误；不是与所有基线等调用预算的 Agent 架构证明。查询反复、返回剪裁与 KB 缺事实仍会失败，留为只读结构化检索的受限证据。

### [LOTUS](https://arxiv.org/html/2407.11418v1)

§2.2/§3 以 `sem_filter/topk/join` 组合谓词，把语言模型调用、pairwise 比较和索引候选缩减留给执行计划；向量候选节省调用，却会漏掉真匹配，不自动等价于原谓词全检。§4.1/4.2 对照的事实检查、标签查询分别报告质量和执行时间：naive join 成本因 600 万量级调用无法执行，是按批处理线性外推，不是实际 800× 墙钟对照。索引准备、模型评测偏差和未召回项随用途计费，未证明跨模型/数据源等价，也不给生产查询语义保证。

### [States Hidden in Hidden States](https://arxiv.org/html/2407.11421v1)

§4–6 的合成两位数加法，分探测表示是否携带中间和、进位相关信息以及改动注意力路径后输出是否变；不是探针能读就证明模型实际依赖。官方 [v2](https://arxiv.org/html/2407.11421v2#S6.SS4) 更正图标、chance baseline 与桥接描述且不新增实验；比较 v1/v2 §5.1–5.3 和 §6.4 后仅保留多位置、多层探针可读到部分加法状态且难度提高时退化，不采 v1 桥接解释、精确相同的随机基线阈值或一般符号推理因果路线。后续版本不是本次新事件。

### [LRQ](https://arxiv.org/html/2407.11534v1)

§2.2–2.4 先固定 block reconstruction 比较 FlexRound，将每个权重独立 scale 的高自由度改为低秩共享参数。Fig. 3 对同源校准/未见样本比较重建误差，§3 做 rank、校准条目和不同量化粒度消融；在受测 Llama 上支持有意义的外样本权衡，不证明更低校准损失或改变位宽就普遍泛化，也未复测部署 kernel。

### [Understanding Counting in Small Transformers](https://arxiv.org/html/2407.11542v1)

§4–5 的已知词表直方图任务，展示 BOS 可以承担计数读出方向，另一路由 feature transformation 储存清单；同一正确率不识别内部解。作者比较 softmax、BOS、embedding/FFN 尺寸并迁移到非正交 token，说明某些受限配置会换机制。例子中的当层归一化限制不外推到多层 autoregressive Transformer，§6 明确不覆盖这类模型。

### [Adaptive KV Eviction](https://arxiv.org/html/2407.11550v1)

§3.3–3.6 用注意力权重估计淘汰损失：先在 head 间比较候选重要度再分固定总容量，随后带入 SnapKV/Pyramid；允许不同 head 保不同数量，优化集合包含平均分配，因而所定义的局部注意力输出误差上界不更差，不等于真实生成错误也一定减少。§4 的 16 数据集与针测试用指定 LLM、预算和池化，显示受测相同总量的质量差；变长 head 布局、选择、拷贝和 kernel 适配须另算，不能把 token 留存当实测内存与吞吐结论。Ch45 已将统一额度、按层/头分配与代理量的非因果边界放在同一段，本文保留特定上界与对照，不重复写入。

### [QVD](https://arxiv.org/html/2407.11585v1)

§3.3/§4 将影响整帧去噪的共享时间步 embedding 与普通激活分开；temporal bins 通过区分度目标校准，跨通道离散区间另做尺度变换保量化等级覆盖。§5 Tables 1–3/ablation 是不同视频条件/位宽下的 FVD 等图像质量、规模和 TBOPs，不是设备延迟。保留 W8A8 受测结果，低位宽及其他模型不能继承；v2 对比未见方法或表格的实质变化。

### [The Foundations of Tokenization](https://arxiv.org/html/2407.11606v1)

§3 Def. 3.1 / Lemmas 3.1–3.2 / Theorem 3.1 / Prop. 3.1：可数空间上的固定随机映射保持已有一致估计的极限，故 `q_n → E p*` 时，解码候选逼近 `D E p*`，只有它恰等于 `p*` 才能一致还原目标文本分布。对给定 distribution 可由概率抵消，而对所有 distribution 包括 Dirac 输入，等价于逐条往返无变化。不是有关样本复杂度、模型训练收敛、归一化偏好或语言能力的保证。在原先仅说明 `decode(encode(text)) == text` 及大小写损失之后，已补入 [Ch11 唯一 owner](../../../../books/part-02-model/11-tokenizer.md#normalization-与可逆性)，保留旧单样本与 checkpoint 绑定主线。

### [DiT-MoE](https://arxiv.org/html/2407.11633v1)

§2.2 替换部分 DiT 的 FFN，使用共享专家与专家层面的负载约束。§3.2 固定 ImageNet 256 分辨率做设计消融，§3.3 Figs. 5–7 在指定采样器和条件标签统计空间位置/时间步/类别：前两者更有模式，类别较弱；作者的频域解释不是因果证明。§3.4–3.5 对照的活跃算量与 16.5B 合成数据条件不能等成实测端到端 latency、跨网络专家通信成本或任意生成任务结论。

### [MINI-LLM](https://arxiv.org/html/2407.11681v1)

§3.1–3.3 在结构化依赖组上比较权重、激活和无需反传的前向斜率估计，裁剪后另用低秩适配恢复。§4 同剪枝率与若干 one-shot 方法对比，LLaMA/BLOOM/OPT 与任务规模有限，高剪枝率仍退化。节省峰值剪枝显存换来多次前向与高方差，恢复阶段和线上 kernel 不能从表内裁剪 GPU 内存推得。

### [Exploring Quantization for Efficient Pre-Training](https://arxiv.org/html/2407.11722v1)

§3–4 历史 Transformer 条件下逐项隔离权重、激活、梯度、Adam 状态的线性模拟量化；Fig. 9 的 per-tensor 梯度不收敛而 8-bit per-token 接近一部分基线；Fig. 12 的二阶矩在低精度大量进入零值，呈发散，不能从同位宽权重成功推出优化器可这样量化。§4.5 混合低位分支不是所有组件一起替换的通用配方；算法、数据规模、累加和硬件支持须各自固定。

### [SwitchCIT](https://arxiv.org/html/2407.11780v1)

§3/§5–7 将任务分类门与每个任务的独立增量权重分开，旧参数冻结可隔离覆盖但并未消除分类错路。Fig. 2 和 Table 2 比较持续 SFT、rehearsal 与新路由；较小基础模型和已知任务下部分任务持有率更好，代价是每添任务多一套参数、门控调用和训练/分类数据。未证跨任务知识共享、未知任务扩展或任意 adapter 的混搭。

### [PipeInfer](https://arxiv.org/html/2407.11798v1)

§IV 在生成草稿树同时运行 target 的单 token 迭代，以分区 KV 把 canonical seq 与并行推测隔离；head 按 target 产物提交，收到已知不相容前缀后让后续流水层取消失效的事务，不能把取消当确认。§V Fig. 7/8 只支持作者受测集群和单请求（CPU 节点、互联与模型配对变更），取消消融和 shallow pipeline 较小收益均有；greedy 对齐不证非 greedy 联合分布，额外节点、分区内存与 prefill/不同并发 SLO 未获生产验证。

### [InferAct](https://arxiv.org/html/2407.11843v1)

§3 先从已发生的轨迹独立推断它朝什么目标，再比较是否对原意仍有支持，可让显式检查/人工反馈跑在不可逆动作前。§4–5 的 WebShop、HotPotQA、ALFWorld 作者评测与 baseline prompt 比较显示部分判别收益，不把阈值分数解释成真实风险、用户授权或自动执行凭证。检查多一轮模型调用且依赖环境定义、各任务评测与反馈，不记录使防线失效的操作性方法。

### [NeedleBench](https://arxiv.org/html/2407.11963v1)

§2 把单针查找、多针查找和依赖组合的推理分开；ATC 的难度来自依赖链长度，不要求堆到百万上下文才显现。§3 Fig. 9 的许多开放模型在更长关系链迅速退化，而单针占用长度不足以解释；§6 承认部分维基来源内容可能由参数记忆取得、百万档结果对提示敏感。固定 prompt 语言、位置、每个模型 tokenizer/留量和数据构造，不把报告标题或成功一列当适用于个人工作负载的上下文保证。

### [MeanCache v3](https://arxiv.org/html/2403.02694v3)

与 [v2](https://arxiv.org/html/2403.02694v2) 对比，federated embedding / local cache / PCA 并非新增；§4.2/§5.5 的新差额是同样的 follow-up 需要匹配之前一条语境链。作者 450 条构造集上先填 200 项，再送 250 个测试 query；其中 100 个负例 GPTCache 错命中 54，MeanCache 错命中 3（Fig. 13）。不是等语境能力的完整线上对照，无法证明跨用户隔离、隐私保护或工具状态不变；计上下文向量存储/匹配和网络回源。

### [UltraFeedback v2](https://arxiv.org/html/2310.01377v2)

与 [v1](https://arxiv.org/html/2310.01377v1) 对比，GPT-4 标注、UltraRM 和 PPO 等不是新增。§4.2/Table 5 新增 Claude-3 Sonnet 同提示词与人评对照；三人没有多数的项目过滤后剩 266 对，平均趋势相近但 reasoning/coding 的平票和误判分布有差异，再用额外专家核验部分争议。分歧样本、排除规则、小样本和判官版本决定解释范围；不能把高聚合一致率当长尾正确性保证。

### [The Importance of Online Data v2](https://arxiv.org/html/2406.01462v2)

与 [v1](https://arxiv.org/html/2406.01462v1) 对比，coverage 思路与用在线无标签样本估算 KL 的 HyPO 已在首稿。v2 §5.1.2–5.1.3 新增通用聊天及 Pythia-2.8B/TL;DR held-out 评测：固定五轮训练、三个随机种子，验证反向 KL 在 HyPO 的漂移较小（Fig. 1）；不是相同采样费用下总体通用优势或所有离线数据分布都会过拟合。证据拆分为已知支持集条件与受测正则效果，不重算家族分数。

### [Qwen2 Technical Report v2](https://arxiv.org/html/2407.10671v2)

当日 Replacement 对应 v2；[v1](https://arxiv.org/html/2407.10671v1#S2.E2) Eq. 2 对 Top-K 中专家直接求和，v2 同一位置为每个输出乘其 `p_i`，即便选中专家相同也通常改变结果。[Transformers v4.42.0 参考实现](https://github.com/huggingface/transformers/blob/v4.42.0/src/transformers/models/qwen2_moe/modeling_qwen2_moe.py#L698-L747)另可选 Top-K 内再归一化，并单独计算共享专家，不能用简式宣称复刻了所有配置。此次是论文公式对齐已有机制，不是新运行行为或权重更换；[Ch21](../../../../books/part-02-model/21-moe.md#router-的-tensor-shape)已有按选中权重混合及归一化边界，不改书。

## 5. 缺口与下一步

- 本窗终态保留项：Meta、DeepSeek、Moonshot、Z.ai、Seed 技术 Blog、ERNIE、MiniMax 的历史目录分别缺本窗原始入口；接受有日期可界定的同期官方索引、完整发布正文或公开 artifact 版本，而非同机构转载。材料到达后仅重开受影响来源，精确入口见[发现记录](../_sources/daily-20240718/DISCOVERY.md#原始机构入口与窄补检)；不用于正面证据、Books 或无遗漏判断。未运行原实现或复现性能。
- 已暂停：Hunyuan/不可拆分替代、OpenReview `FDruZlKWUb` 和 AI for Science，非零候选断言，只有用户恢复并按本窗定点重开。独立的 CharED workshop 原件仍可用于更早公开日校正：若取得有 `everyone` 可见性的 dated forum/root 或同时代作者正文再比较同核心，不用录取通知或 AOE deadline 取代具体发布日期。

## 6. 复核

复核者：主协调智能体（非作者，准入校准与写后复核）

结论：通过

逐项核对 26 个家族的当窗身份、证据及处置；21 个新稿与 4 个修订分别在 07-17 原榜 New、Replacement，OpenAI 作者原文独立定日。分层抽核代理目标、窄视觉任务、同机制重发、无实质差分修订和撤回/安全信号；不把未恢复机构目录当零命中，不遍历榜内无关题目。特别检查 Qwen2 公式更正、EfficientQAT 训练条件、PipeInfer 单请求、Ada-KV 上界与 Ch45 已有论点；Ch11 单条可逆与给定分布一致性的区分已写入且未移除原文。V3、局部链接和变更范围检查。
