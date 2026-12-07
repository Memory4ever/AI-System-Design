# Daily Research — 2025-04-29

**规范：** V3
**窗口：** 2025-04-28 ～ 2025-04-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:56:05+08:00

## 1. 结论

实取北京时间 04-28 arXiv CS 周一原榜，357 New／39 Cross／252 Replacement，不是候选数。33 个家族已独立验收（19 标准、14 深入；7 项重要修订不重复评分）。Books 整合 1 项、已有覆盖 1 项、仅报告 31 项。Ch29 补齐多轮单次前向中历史、标签和逻辑前驱的区别；EcoServe 复用现有章节，Streaming 只测模拟阅读节拍。Kimi-Audio Cross 与窗前技术正文同核；MiniMax 本日提交不是经过核实的发行。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS 与 05-05 Research 历史档](../_sources/daily-20250429/SOURCES.md#openai-与-anthropic) | 已检查 | RSS 北京 04-24→04-30；Research 档最上卡 04-16，不把后来复盘倒填 |
| SRC-ANTHROPIC | [Research／News／Engineering 三件历史实档与两篇当窗正文](../_sources/daily-20250429/SOURCES.md#openai-与-anthropic) | 已检查 | 软件使用观察／顾问任命均作范围排除，待独立抽读 |
| SRC-GOOGLE-AI | [DeepMind Blog 档、05-04 Pubs 历史卡与两代模型卡](../_sources/daily-20250429/SOURCES.md#google-与-meta) | 受阻 | Pubs 有 15 张真实旧档卡，但无日粒度，筛选区仅有占位；窗内模型卡为旧版，所取扩展稿不能证窗内首公开 |
| SRC-META-AI | [05-01 Blog 档与 FAIR／LlamaFirewall 正文对读](../_sources/daily-20250429/SOURCES.md#google-与-meta) | 已检查 | Blog 04-23→04-29；FAIR 卡与正文日期冲突，不列窗内且不代替 FAIR 全档 |
| SRC-QWEN | [Qwen3 官文与两组托管资产 metadata](../_sources/daily-20250429/SOURCES.md#国内每日来源) | 已检查 | 官文北京 04-29 04:00；库 `createdAt` 不证明本日资产公开 |
| SRC-DEEPSEEK | [官方新闻与 API Change Log](../_sources/daily-20250429/SOURCES.md#国内每日来源) | 已检查 | API 03-24→05-28；非全部权重；V3 单条 429 不重试 |
| SRC-MOONSHOT | [平台与研究入口](../_sources/daily-20250429/SOURCES.md#国内每日来源)；[Kimi-Audio 精确同核](../_sources/daily-20250429/DISCOVERY.md#具名同核与未决) | 已检查 | 平台 04-07→05-06；Cross 与窗前稿仅头标和 `Hz` 字形不同 |
| SRC-TENCENT-HUNYUAN | 用户停查，不访问、不重试 | 受阻 | 不用作正面证据或覆盖断言，仅授权恢复后重开 |
| SRC-ZAI | [Research／版本日志与 Wayback 实际落点](../_sources/daily-20250429/SOURCES.md#国内每日来源) | 受阻 | 历史请求只到 2026 档；待真实当期日档或官方稿 |
| SRC-BYTEDANCE-SEED | [论文／博客官方四页与北京日复算](../_sources/daily-20250429/SOURCES.md#国内每日来源) | 已检查 | 实取范围内无本窗条目，不把 `UpdateTime` 当公告日 |
| SRC-BAIDU-ERNIE | [技术博客历史壳及 Create2025 官文](../_sources/daily-20250429/SOURCES.md#国内每日来源) | 受阻 | 仅确认 04-25 官文；待本窗可读日档或具名官方稿 |
| SRC-XIAOMI-MIMO | [官方季报、两仓托管时间与技术报告](../_sources/daily-20250429/SOURCES.md#国内每日来源) | 已检查 | 首代官方披露为月级；所核 Base/RL 两仓创建已在北京 04-30，非本窗发布证据 |
| SRC-MINIMAX | [News 历史档和 MCP 发行切片](../_sources/daily-20250429/SOURCES.md#国内每日来源) | 已检查 | 04-14 原发布、04-28 提交、04-30 对应 PyPI 发行分开；News 档非可复算全列表 |
| SRC-ARXIV | [周一原榜及周日时界](../_sources/daily-20250429/DISCOVERY.md#arxiv-原榜与时界)；[主题补检](../_sources/daily-20250429/DISCOVERY.md#同一原榜的具名补检)；[具名替换](../_sources/daily-20250429/REVISIONS.md) | 已检查 | 按约定主题、十一组具体版本筛查；交分层抽检，不把全榜列审阅队列 |
| SRC-OPENREVIEW | [#434 v3 直接给出的原 note](../_sources/daily-20250429/SOURCES.md#按需触发停点) | 受阻 | 原 note 返回验证页，未继续尝试；arXiv 精确版本对已实取，不用未读审稿意见 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Token Sequence Compression](https://arxiv.org/html/2504.17892v1) | 2025-04-28 | 固定视觉 token 预算下，聚类取均值与按显著度删 token 的保真差不同；2+2+2=6 | 标准完成 | 仅报告：Ch23 已区分代表选择与信息聚合，保留同 token 数下的任务反侧，不补通用工程判据。 |
| [Streaming, Fast and Slow](https://arxiv.org/html/2504.17999v1) | 2025-04-28 | 以内容难度调展示节拍，分开读者偏好与服务供给；2+2+2=6 | 标准完成 | 仅报告：模拟界面没有后端状态、成本或暂停试验。 |
| [EcoServe](https://arxiv.org/html/2504.18154v1) | 2025-04-28 | 实例内沿时间隔开 P/D，多个实例错峰发放 prefill 接入机会；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 同源段](../../../../books/part-05-inference-system/55-pd-disaggregation.md#L544)。 |
| [Efficient Single-Pass Training](https://arxiv.org/pdf/2504.18246v1) | 2025-04-28 | 复制 response、分开历史与监督可见性，单次前向比较逐轮基线；3+2+2=7 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 实段](../../../../books/part-04-training-system/29-sft.md#L494)，独立 POST 通过。 |
| [BitNet v2](https://arxiv.org/html/2504.18415v1) | 2025-04-28 | 三值权重未去掉激活异常；对指定投影在线旋转再进行原生 INT4 激活训练；3+2+2=7 | 深入完成 | 仅报告：保稳定性及质量对照，不以这一训练配方给 Ch49 执行合同加未验证的 kernel 结论。 |
| [FAST](https://arxiv.org/html/2504.18458v1) | 2025-04-28 | 按问题条件分别调训练长度奖励与 KL，而不是部署时统一截断；2+2+2=6 | 标准完成 | 仅报告：Ch33 已有动态难度、长度与 KL 的独立控制点，保局部消融和生成预算。 |
| [HALO v2](https://arxiv.org/pdf/2502.19662v2) | 2025-04-28 | 重要修订 / 不重复评分：把同频 tile 成组执行作为摊薄重配成本的条件，非新硬件测量。 | 深入完成 | 仅报告：现有证据不授权一般 tile 重排或设备增益。 |
| [Skywork R1V2 v2](https://arxiv.org/html/2504.16656v2) | 2025-04-28 | 重要修订 / 不重复评分：明确分阶段训练目标、修正 SSB 有效样本口径，并补训练对照。 | 深入完成 | 仅报告：不以单一幻觉率或推理分数批准整套训练顺序。 |
| [Subject-driven Video Generation](https://arxiv.org/html/2504.17816v1) | 2025-04-28 | 分开学主体与保留运动，观察显式阶段和随机切换的取舍；2+2+2=6 | 标准完成 | 仅报告：身份与动态指标非同向。 |
| [Task and Skill Planning](https://arxiv.org/html/2504.17901v1) | 2025-04-28 | 用运动学入口与退出条件包住闭环技能并组合规划；2+2+2=6 | 标准完成 | 仅报告：有接口方案，无受控机器人结果。 |
| [HRScene](https://arxiv.org/html/2504.18406v1) | 2025-04-28 | 固定答案图块并变换其位置、分开空间诊断与真实图问答；2+2+2=6 | 标准完成 | 仅报告：输入预算与区域分母不统一。 |
| [NoiseController](https://arxiv.org/html/2504.18448v1) | 2025-04-28 | 分开跨视图共享噪声和局部残差，联合验时空一致与变化；2+2+2=6 | 标准完成 | 仅报告：画质及邻帧相关性不认证世界状态。 |
| [Action Flow Matching](https://arxiv.org/html/2504.18471v1) | 2025-04-28 | 动力学模型失配时改采集侧动作提案，区别于只改回放；2+2+2=6 | 标准完成 | 仅报告：仿真有反退，不批准真实闭环。 |
| [RAG LLMs are Not Safer](https://arxiv.org/html/2504.18041v1) | 2025-04-28 | 单独评估模型和文档不能替代组合安全验收；3+2+2=7 | 深入完成 | 仅报告：只采用有条件的防御评估，不写攻击流程或真实安全保证。 |
| [DREAM](https://arxiv.org/html/2504.18053v1) | 2025-04-28 | 多模态风险识别与有效回答、过拒分开验收；2+2+2=6（只就防御边界定点加深） | 深入完成 | 仅报告：安全综合分上涨不等同效用无损。 |
| [PropRAG](https://arxiv.org/html/2504.18070v1) | 2025-04-28 | 离线抽取命题，在线多跳检索用图搜索而不反复调用生成器；3+2+2=7 | 深入完成 | 仅报告：Ch76 已有离线桥接与有界 beam，保特定命题搜索的质量反侧。 |
| [Mirage of Hallucination Detection](https://arxiv.org/html/2504.18114v1) | 2025-04-28 | 指出判分器、人评与模型/解码排序不能互换；2+2+2=6 | 标准完成 | 仅报告：不把单个评价器固化为真值。 |
| [Pleias-RAG](https://arxiv.org/html/2504.18225v1) | 2025-04-28 | 小模型训练输出可回查字面引用，不只来源标签；2+2+2=6 | 标准完成 | 仅报告：判过最终答案不等逐条引用有效。 |
| [DualRAG](https://arxiv.org/html/2504.18243v1) | 2025-04-28 | 多跳检索的查询与证据状态汇聚分别建模；2+2+2=6 | 标准完成 | 仅报告：检索机会与迭代预算不同，保同底座消融。 |
| [Think, Prune, Train, Improve](https://arxiv.org/html/2504.18116v1) | 2025-04-28 | 自采轨迹数与筛选对 pass@k 反侧并非单调；2+2+2=6 | 标准完成 | 仅报告：现有训练选择不必因一组数据改变。 |
| [Gradient Descent as Shrinkage](https://arxiv.org/html/2504.18207v1) | 2025-04-28 | 在固定设计的最小二乘中建模 GD 时间预算对谱分量的选择；2+2+2=6 | 标准完成 | 仅报告：不将该理论外推为深模型停止阈值。 |
| [Pseudo-Asynchronous Local SGD](https://arxiv.org/html/2504.18454v1) | 2025-04-28 | 用存于本地的上轮全局状态纠偏，减少全量同步频率；3+2+2=7 | 深入完成 | 仅报告：概率纠偏、强凸证明和实测小模型不构成跨拓扑恢复或性能规则。 |
| [Multi-View Representation Generalization](https://arxiv.org/html/2504.18455v1) | 2025-04-28 | 联合先验与独立编码可使共享信息有利于特定泛化界；2+2+2=6 | 标准完成 | 仅报告：重复扰动视图的证据不外推到异模态默认冗余。 |
| [CaRL](https://arxiv.org/html/2504.17838v1) | 2025-04-28 | 特权模拟下改变奖励结构，会翻转大 mini-batch 的 PPO 表现；2+2+2=6 | 标准完成 | 仅报告：不外推真实驾驶或通用 reward 配方。 |
| [From Mapping to Composing](https://arxiv.org/html/2504.17990v1) | 2025-04-28 | 把图像映射成 pseudo-word 与使用编辑文本组合检索分开训练；2+2+2=6 | 标准完成 | 仅报告：合成三元组条件不可换成通用零样本组合。 |
| [Memory Reviving, Continuing Learning and Beyond](https://arxiv.org/html/2504.18012v1) | 2025-04-28 | 独立换预训练组件、对照有图无图，区分译文流畅度和视觉消歧；2+2+2=6 | 标准完成 | 仅报告：不把两个语向的结果改写成通用融合规则。 |
| [Leveraging Decoder Architectures for Learned Sparse Retrieval](https://arxiv.org/html/2504.18151v1) | 2025-04-28 | 检索词项扩展与训练/输出 head 是独立选择，大生成底座不能代适配；2+2+2=6 | 标准完成 | 仅报告：局部 MS MARCO 与 TREC 对照不认证通用 sparse retriever。 |
| [Seeing Soundscapes](https://arxiv.org/html/2504.18283v1) | 2025-04-28 | 在表示层拆分混合声，分别检查联合场景图与分源图；2+2+2=6 | 标准完成 | 仅报告：分类可见性不是忠实复原场景。 |
| [Neural Collapse v3](https://arxiv.org/html/2406.02105v3) | 2025-04-28 | 重要修订 / 不重复评分：核对照补同图有限宽 FCN，不改写解析假设。 | 深入完成 | 仅报告：实网参照不让极限核成为一般替代。 |
| [ConCCL v2](https://arxiv.org/html/2412.14335v2) | 2025-04-28 | 重要修订 / 不重复评分：澄清 MI300X 完成边界的 cache write-back，并限定小传输控制成本。 | 深入完成 | 仅报告：Ch36 已区分 DMA 与 producer-ready／cache 可见性；此处是硬件局部条件。 |
| [FAIL-Detect v2](https://arxiv.org/html/2503.08558v2) | 2025-04-28 | 重要修订 / 不重复评分：更新仿真与真机评价对照、最佳排名及标定切片；检测机制和 balanced accuracy 公式已在 v1。 | 深入完成 | 仅报告：不把汇总差当新算法收益，不省掉成功轨迹的场景标定。 |
| [GranQ v2](https://arxiv.org/html/2503.18339v2) | 2025-04-28 | 重要修订 / 不重复评分：新增具体层失真诊断和算法说明，不重计向量化机制。 | 深入完成 | 仅报告：ResNet 的误差并非 LLM kernel 证明。 |
| [Adaptive Uncertainty Quantification v2](https://arxiv.org/html/2408.08990v2) | 2025-04-28 | 重要修订 / 不重复评分：新增树／森林比较和实验协议，逐查询构造已在 v1。 | 深入完成 | 仅报告：同口径保宽度与覆盖反侧，不保任意分布或单点。 |

## 4. 证据与知识整合

下列为作者证据；原件细节、条件反侧和 Books 比差见[首批原件笔记](../_sources/daily-20250429/EVIDENCE.md)。

### [Token Sequence Compression](https://arxiv.org/html/2504.17892v1)

§3 按视觉编码器和 projector **之后**的 embedding 做 K-means++，簇内平均成一个 token 后交 LLM，不是在高分辨率像素上分区，也不是按文本 attention 选原 token。Table 3 同为 LLaVA1.5-7B、128 个保留视觉 token，簇均值相对 VisionZip：POPE 83.2→86.14，但 TextVQA 56.8→55.25、MMVet 32.6→30.9。此表不证明保住空间定位，也不含聚类净成本。Ch23 已有分组聚合与代表选择，局部质量对照仅报告。

### [Streaming, Fast and Slow](https://arxiv.org/html/2504.17999v1)

§4–5 用预生成文本和模拟 streaming 界面让参与者调选舒适速度。Table 1 的 95% 满意率是拟合阅读速度分布上的目标，均匀 13.16 WPS 对比 LLM 代理的 10.95 WPS，16.79% 是所需平均展示速率的估算差。没有运行真实 scheduler、测后台释放 GPU/KV 或计暂停恢复成本。Ch56 已要求把生成和发布分账；本篇只为读者节拍提供测量，不写后台控制。

### [EcoServe](https://arxiv.org/html/2504.18154v1)

§3 把同实例的 P/D 排成窗口，错开多个实例的 prefill，相位不合会增加等待；在途请求和 KV 不因该调度迁往另一阶段池。作者计入切换等待的 TTFT 与其后起算的 TPOT；§4 在 32 L20、8 节点、10GbE 配置和指定模型/负载下，P90 SLO 口径平均吞吐相对 NoDG／FuDG 为 +84.33%／+124.86%，不与拓扑不同的 A800 对照混算。短输入有共批占优；小模型共置与严 SLO、强互联下考虑全分离是 §6 的讨论，不是新增实验。Ch55 同源已经保留相位、状态时效、余量及回退，无新增长期段落。

### [Efficient Single-Pass Training](https://arxiv.org/pdf/2504.18246v1)

§3 Fig. 2–3 / Eq. (4) 将同一答复复制为只走历史的副本和可读本轮私有 reasoning 的监督副本，未来轮只可看前者；这同时切断后一层经历史表示泄漏的路径。两份副本位置分别按自己的可见前缀对齐，监督只落在本轮 reasoning 和输出副本；作者的总 loss 与逐轮和式在同一规约下比较，不能推任意 token/turn 平均或逐 bit 等价。首个监督副本 token 要配到推理末位或模板中随后分隔符的 logits；按物理布局整体移一格会错配给历史副本末位。这是实现需另验的反例，不是对作者未查代码的指控。§4 是复杂度对照，印式长度与图的复制对象不一致，不据式 (8) 声称实际长度或 GPU 加速。[Ch29 实段](../../../../books/part-04-training-system/29-sft.md#L494)补上两份状态各自的职责、逻辑前驱配对和逐轮回退，已过 [Harvey 实际 POST](../_sources/daily-20250429/INDEPENDENT_FIRST_EVIDENCE.md#ch29-实稿独立-post-通过)。

### [BitNet v2](https://arxiv.org/html/2504.18415v1)

§2 在 attention 输出投影和 FFN down projection 的激活量化之前在线做 Hadamard。Table 1 的 1.3B b1.58、v2 A8、v2 A4 的 PPL 11.02、11.14、11.33；端任务平均 51.01、51.17、50.41。Appendix Table 7 去旋转的 A4 在 1.3B 和 3B 发散，仅激活旋转的对照可训练。这个稳定性结论非 PTQ 可替代性证据；真实部署还要核在线旋转、位宽和硬件路径，不把质量或运算量换算成 serving 吞吐。

### [FAST](https://arxiv.org/html/2504.18458v1)

§3 用生成成功率估动态难度，分别控制 KL、以复杂度约束长度 reward。Table 1 同一测试中困难档相对 R1-OneVision 更准确且更短（10.2→12.3、835→304 tokens），FAST 使用了 Geometry 3K 的训练分割，不能称跨数据泛化。Table 6 去掉 Thinking Reward 后 MathVision 反而 30.6→31.5，三项平均长度 175.5→302.2，MathVerse 50.6→45.9；去掉难度感知分支略短但三项准确率都退。不从联合训练宣称单项普遍有效。

### [HALO v2](https://arxiv.org/pdf/2502.19662v2)

Replacement #529，[v1 原记录](../../03/01/README.md#halo-v1)已审码值时序与 DVFS；本次只保 v2 §III p.5 的部署假设：在不破坏数据流的条件下，同频 tile 连续执行，把切换成本摊到一组。Table II 未提供新的主质量对照；从少量档位和总推理时长估算开销，不能变成实卡切换、跨流并行或任意重排正确性。仅报告。

### [Skywork R1V2 v2](https://arxiv.org/html/2504.16656v2)

Replacement #603 相对 [v1](https://arxiv.org/html/2504.16656v1)的 MPO/GRPO 与 SSB 不重复入选。v2 §3.2–3.3 明列先 MPO 再强化微调及 MPO 三项；正文无缓存晚期有效量由低于 10% 改为低于 40%，Table 2 两档未变。Table 3 增 SFT 行，幻觉率 SFT／MPO／混合 12.1%／8.7%／9.1%，而混合 OlympiadBench 高于 MPO（62.6／60.6），混合 AIME 79.2 更正为 78.9。保反向证据，只报告修订，不以表格固化一般训练优先级。

完整的[十一组具名替换差分](../_sources/daily-20250429/REVISIONS.md)另存；[Kimi-Audio 同核、MiniMax 发布对照](../_sources/daily-20250429/DISCOVERY.md#具名同核与未决)不作为本窗新候选。Books 实际写入仅 Ch29 一处。

第二批的详细证据、任务反侧和 Books 比差见 [十五项精确原件](../_sources/daily-20250429/SECOND.md)。以下为逐项独立回读的最小命题。

### [Subject-driven Video Generation](https://arxiv.org/html/2504.17816v1)

§3 切换图像身份训练和视频任务；Table 2 比两阶段更平顺却弱于对照的动态度和 DINO-I，不称两种因素彻底解耦。

### [Task and Skill Planning](https://arxiv.org/html/2504.17901v1)

§II 用 motion planning 处理技能前后条件，保留闭环技能本体；§III–IV 验证进行中、只定义确定性设置，不签实际成功率或故障恢复。

### [HRScene](https://arxiv.org/html/2504.18406v1)

§3.4 合成同证据换位置；§4 Fig. 4 汇总跨 18 个模型的区域表现，不是 Table 3 的真实图类别均值。后者 GPT-4o 的末列 Avg. 是 52.91，Avg. testmini 单列为 51.24。跨模型的分辨率和输入缩放不可互换。

### [NoiseController](https://arxiv.org/html/2504.18448v1)

§4/5 Table 1 同一消融的 joint-only FVD 173.6、加协作 137.2、完整 122.9；双去噪不等算量，视频质量不等世界状态一致。

### [Action Flow Matching](https://arxiv.org/html/2504.18471v1)

§IV–V 是采集侧换提案与模型学习分开；两种平台都是仿真，Table I/III 对 Physics 或 Online PE 有反退。不外推真实安全。

### [RAG LLMs are Not Safer](https://arxiv.org/html/2504.18041v1)

§3–5 Table 2 比无检索与有检索，安全文档子集也有相反方向的模型；Table 4 说明任务做不成或普遍拒答会让安全读数虚高。只保组合系统单独验收，排除所有攻击实施与样例。

### [DREAM](https://arxiv.org/html/2504.18053v1)

§4–5 Table 4 同 LLaVA1.5-7B 的 Safe & Effective 10.18→28.74，单列 Effective 82.63→79.04。只保这一防御评价的正反，不摄取攻击构造。

### [PropRAG](https://arxiv.org/html/2504.18070v1)

§5/6 线上命题子图搜索不反复调用生成器，但离线建库和最终生成仍收费。Table 1 3→4 跳在 MuSiQue 的 Recall@5 反退，Table 2 平均改善不意味着每个语料同向。

### [Mirage of Hallucination Detection](https://arxiv.org/html/2504.18114v1)

§2–3 的 Table 1、Fig. 1 给出人评一致度及指标间的弱相关；两者不能互相证明，单一评估器也不能批准通用解码策略。

### [Pleias-RAG](https://arxiv.org/html/2504.18225v1)

§2 字面引用是生成对象；§4 主判分检查答案，问题集集中在作者的简单模式，多语基于翻译，不能替代引用支持和原生语料检验。

### [DualRAG](https://arxiv.org/html/2504.18243v1)

§3–4 Table 3 去知识组织有明显下跌，但 Table 4 的 7B 在 HotpotQA 去实体识别微调略升。迭代及召回预算不同，不宣布一般都要两套策略。

### [Think, Prune, Train, Improve](https://arxiv.org/html/2504.18116v1)

§4 Table 2 Gemma-2-2B 自采 4k→6k 时 GSM8K Pass@1 54.8→51.6；无筛选增量还能伤 Pass@20。不从更多生成算力推更高性价比。

### [Gradient Descent as Shrinkage](https://arxiv.org/html/2504.18207v1)

§4 Prop. 4.1–4.2 为固定设计 least-squares；学习率和迭代数改变奇异值响应，梯度流软近似不是有限步硬截断。频率解释还依赖激活和基函数，不能照搬到全参深网。

### [Pseudo-Asynchronous Local SGD](https://arxiv.org/html/2504.18454v1)

§5/6 固定的前次全局副本允许本地回靠，定理则限强凸与 SGD；§7.3 的 93.75% 是全同步次数理论差，不是实测时间或网络节省，更不是故障容错。

### [Multi-View Representation Generalization](https://arxiv.org/html/2504.18455v1)

§3/4.2 的泛化边界随联合 prior 和独立读出而变；§5 用同图独立扰动，不证明真实多传感器都该重复编码共享信息。

### [CaRL](https://arxiv.org/html/2504.17838v1)

§3/Table 3，CARLA 特权模拟中将 mini-batch 从 256 提到 1024，旧 shaped reward 的 DS 34→2，完成度方案 21→38，支持联验奖励与更新批量；Table 4 同时换了数据量，不能把跨规模收益单归奖励或移植到真车。

### [From Mapping to Composing](https://arxiv.org/html/2504.17990v1)

§III、§IV-D/Table IV，CIRR R@1 仅映射 26.10、仅组合 25.22、依次做两阶段 29.16。第二阶段使用合成三元组，仍有数据准备和训练开销。

### [Memory Reviving, Continuing Learning and Beyond](https://arxiv.org/html/2504.18012v1)

§4.3/Table 3 比较固定标准 Transformer encoder 或 decoder 时替换另一侧；尺寸、架构和预训练并非一个变量。§4.4/Table 4 的英德 Qwen2.5-0.5B 去图后，Test2016 BLEU 98.7→98.9，视觉消歧 CoMMuTE BLEU 30.0→29.8；总体译文分数不能替代消歧证据。

### [Leveraging Decoder Architectures for Learned Sparse Retrieval](https://arxiv.org/html/2504.18151v1)

§4/Table 1 同一未微调 FlanT5 表示去扩词 RR@10 1.30→3.67，仍低于文献 BM25 18.8。§5/Table 4 的 DistilBERT 和 FlanT5-base 同训 600k 步，RR@10 都是 36.8；FLOPs 列的 4.0／2.8 实指查询与文档的平均词项重叠数，是排序效率代理，不是训练开销、实测 FLOPs 或线上时延。

### [Seeing Soundscapes](https://arxiv.org/html/2504.18283v1)

§3–4 在表示层拆分混合声，不恢复波形；联合场景图与分源图是两个目标。Table 1 在所测混音上叠 A2V 后 CRS 0.11±0.12→0.09±0.11。指标方差和合成输入限制场景复原的强结论；CVPR 提交注记不作更早公开。

### [Neural Collapse v3](https://arxiv.org/html/2406.02105v3)

Replacement #434：v3 §5.4 Figs. 2–3 给两种激活的极限核同图加宽度 500 的双层 FCN 参照；Theorem 5.1 仍是指定 ReLU/一维双类高斯设置的解析论断，非任意有限宽度定理。只报告新增控制，不用未能打开的外部审稿记录。

### [ConCCL v2](https://arxiv.org/html/2412.14335v2)

Replacement #502：§VII.B 澄清 MI300X 上 kernel 完成已把私有 XCD L2 写回共享 Infinity Cache，所测边界不另付写回。不适用于 producer 尚未完成；CPU 发起的小 transfer 控制成本仍在。§VI 的节点内原型不是新 all-reduce 或生产集群测量。

### [FAIL-Detect v2](https://arxiv.org/html/2503.08558v2)

Replacement #538：[v1](https://arxiv.org/html/2503.08558v1) §V 的 (TPR+TNR)/2 已是 balanced accuracy，v2 改名称而未改公式。§VI-A 的平均最佳值仿真约 75%→76%、真机仍约 74%；§VI-B 仿真 RND 最佳次数从 4/16 改为 2/16，真机 logpZO 的 top-3 从 10/12 改为 9/12。v2 Table III 还分列 CleanUpSpill 的 DP/FM 标定；保评价修订，不当成新检测算法或同协议性能涨幅。“无失败数据”仍需目标场景的成功轨迹和标定。

### [GranQ v2](https://arxiv.org/html/2503.18339v2)

Replacement #549：v2 App. C 补算法，App. D.1/Fig. 6 给 ResNet-20 逐层误差（含第 18 层）；v1 已有层/通道量化和向量化。合成数据与微调不是零成本，不从标量/向量化差估 LLM 端到端加速。

### [Adaptive Uncertainty Quantification v2](https://arxiv.org/html/2408.08990v2)

Replacement #631：[v1](https://arxiv.org/html/2408.08990v1) App. B.1 Alg. 3 已有逐查询的协变量、保持分裂判据不变的代用分数及校准阶数；v2 的实质差额是 §4 Tables 1–2 树／森林评价和协议。合成 Data 1 全局宽度／覆盖率 v1 4.43／0.91、v2 4.29／0.92，不同协议不作直接涨跌。v2 同表树为 3.50／0.86，区间更窄但覆盖更低，不外推任意分布或单点。

## 5. 缺口与下一步

**本窗终态保留项（不支持正面证据、Books 或无遗漏断言）；按下列证据定点重开。**

- [Google／Meta](../_sources/daily-20250429/SOURCES.md#google-与-meta)：05-04 Google Research Pubs 有 15 张实卡但无日级，已定点核到窗前版本，不作本窗新发依据；只在有当期日级结果或具名卡可定位到本窗的官方新正文时重开。Gemini 2.5 Pro 扩展卡要有本窗可信副本或带 UTC 的官方发布；FAIR 的 LlamaFirewall 要有早于作者页面的可核官方公开正文。所核 DeepMind／Meta Blog 历史档仍承担各自有限覆盖。
- [国内来源](../_sources/daily-20250429/SOURCES.md#国内每日来源)：Z.ai 与 ERNIE 要可读且有日粒度的官方历史条目；Qwen3、MiMo、MiniMax 只由有时间的正式 release、公开资产或窗内官方原件重开具名事件，不由仓创建或提交时间重开。DeepSeek V3 单条所遇 429 不重试，已核 API 日志不代替所有历史权重。MiniMax News 历史壳不填成全列表。
- [OpenReview #434 原 note](../_sources/daily-20250429/SOURCES.md#按需触发停点)：只在官方原 note 合法可读、且其中内容改变具体对照或首次公开界时补核；不要求审稿附件来代替实取 arXiv 版本对。
- 混元按用户停查，受阻、不访问、不重试；仅明确恢复授权才重开。

## 6. 复核

复核者：主线程 Codex（非作者，综合各独立分段回执）。
结论：通过

[整日独立验收](../_sources/daily-20250429/INDEPENDENT_REVISIONS.md#整日独立验收)覆盖实际来源和停止范围、33 项证据与 Books 处置、Ch29 写后复核和代表排除，含 #84、#153、#204、#396 和当日 Anthropic 两条。修点核对生产者与消费者的条件、同口径评价和旧版已知机制；外部保留不充当完成证据。
