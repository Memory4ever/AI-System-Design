# Daily Research — 2023-02-21

**规范：** V3
**窗口：** 2023-02-20 ～ 2023-02-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:23:07+08:00

## 1. 结论

本窗 17 个已校准材料家族（12 项首发、5 项重要修订），各有确版核心证据。数值压缩能把完整反量化移到归约之后，代码生成可在结构节点而非整题表达不确定性，扩散训练可在反向短段引入条件期望一致性。三者已分别写入 Ch36、Ch66、Ch24 且独立写后通过；不自动证明生产吞吐、程序语义或采样无漂移。整日独立复核通过；未恢复的机构目录与一个早稿日期分开保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research](https://web.archive.org/web/20230219232645id_/https://openai.com/research/) 解 gzip；[News RSS](https://openai.com/news/rss.xml) 1492 条按原 pubDate 过滤 UTC 窗，无入窗条目 | 已检查 | 只限实际可见 Research 和 RSS 切片 |
| SRC-ANTHROPIC | Research、News 同窗精确 CDX 无捕获；[2023-05-27 Research 旧回放](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)可见 02-15、03-16 等相邻研究日期，未定到本窗 | 受阻 | 近邻现存条目不是本窗完整发布索引 |
| SRC-GOOGLE-AI | [Google Research Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-02-19T16%3A00%3A00Z&published-max=2023-02-20T16%3A00%3A00Z&max-results=50) 窗口零；Google 署名的 GLaM/JEIT 以原作者 v1 去重；[Google Pubs 近邻原始 JSON](https://web.archive.org/web/20230222165357id_/https://research.google/static/data/publications-95dd7ba9d499c1ad903245d241eb1871a9ec30959f7755c46ea2866cf61c36b7.json)有 90 条 2023 记录，逐日字段缺失，只做主题定点 | 受阻 | 如需覆盖剩余目录，须本窗原发布记录、带日字段的 Google/DeepMind 索引或可绑定公开日期的具名材料；不影响已证作者家族 |
| SRC-META-AI | [Newsroom UTC 查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-19T16%3A00%3A00Z&before=2023-02-20T16%3A00%3A00Z&per_page=100&_fields=link%2Cdate_gmt%2Ctitle) 一条 Meta Verified，实际时区在窗，范围外。旧 FAIR 与 Blog 同窗 CDX 空，现行 Blog 邻页不足以定位 2023-02-20 | 受阻 | Newsroom 不能代替研究归档 |
| SRC-QWEN | 官方站同窗精确 CDX 空；[官方通义千问发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)为 2023-04-11 | 不适用 | 仅具名 Qwen 路线，不外推整个 Alibaba |
| SRC-DEEPSEEK | 官网同窗精确 CDX 空，[Transparency](https://www.deepseek.com/en/transparency/)不含完整历史，[具名 DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)为后见原始路线，同窗仓元数据接口 403 | 受阻 | 缺同期官方题录或带日期精确原发，不用晚期模型代替 |
| SRC-MOONSHOT | Kimi Blog 同窗精确 CDX 空；[交易对手公开披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)所指具名上海 Moonshot AI 设立在 2023 年 4 月 | 不适用 | 仅具名机构线路，不推断前身或所有个人研究 |
| SRC-TENCENT-HUNYUAN | 用户暂停 | 受阻 | 未主动查询；重启条件是用户授权 |
| SRC-ZAI | 官网 Research 同窗 CDX 空，GLM-130B 官方仓同窗提交接口 `[]` | 受阻 | 单仓不代替研究目录 |
| SRC-BYTEDANCE-SEED | [官方 2023 论文档](https://seed.bytedance.com/en/public_papers)：英语 API 200、11 条且无下一页；本窗 `PublishDate` 一条 ByteTransformer，原始链接与 02-01 已验收修订同一材料家族 | 已检查 | 目录日期不能证明新首发、新版或同窗工件；见 §5 的去重边界 |
| SRC-BAIDU-ERNIE | 技术博客同窗 CDX 空，ERNIE develop 同窗提交接口 `[]` | 受阻 | 分支日期不代替官方研究公开记录 |
| SRC-XIAOMI-MIMO | MiMo 主页同窗 CDX 空；[小米发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)确认首个开源 MiMo 推理模型 2025-04 发布 | 不适用 | 只覆盖 MiMo 具名线路，不外推集团研究 |
| SRC-MINIMAX | 两个官方 Blog 同窗 CDX 空，公开 org 元数据请求 403，现行 Blog 也非同期切片 | 受阻 | 缺同期研究目录、或具名且日期可核的原始发布 |
| SRC-ARXIV | [当窗同期原榜](https://web.archive.org/web/20230220213801id_/https://arxiv.org/list/cs/new)，页内公告 02-20，New #1–211、Cross #212–260、Replace #261–445；按主题收窄，具名更版核精确版本，并与 [DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-19T16%3A00%3A00Z+TO+2023-02-20T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 两页登记交叉核对 | 已检查 | 445 是原榜宽表，不是逐篇审阅数；CreamFL 的较早公开缺口另列 |
| SRC-OPENREVIEW | 由 CreamFL 的同名 ICLR 材料线索触发，对 [Hnk1WRMAYqg](https://openreview.net/forum?id=Hnk1WRMAYqg) 定点核原稿与公开日，不扩扫 ICLR | 受阻 | 验证屏阻断确版早稿的公开时间核验；只影响本家族日期/版本 |

查询参数、停止位置、分层排除及恢复材料见[当日侧记](../_sources/daily-20230221/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [THC v1](https://arxiv.org/html/2302.08545v1) | 2023-02-20 | 双向梯度压缩可在整数格聚合后再重建；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 压缩](../../../../books/part-04-training-system/36-distributed-training.md#通信压缩必须把编解码写进-critical-path) |
| [PAC Prediction Sets v1](https://arxiv.org/html/2302.08703v1) | 2023-02-20 | 以带洞 AST 表示和校准结构化覆盖；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 局部拒答](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从测量分数到回答或拒答需要显式效用合同) |
| [LayoutDiffuse v1](https://arxiv.org/html/2302.08908v1) | 2023-02-20 | 给预训练去噪器插入初始恒等的布局注意力，分离接入成本和条件一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定成像任务和接入消融；不由本窗形成全面适配原则 |
| [Massively Multilingual Shallow Fusion v1](https://arxiv.org/html/2302.08917v1) | 2023-02-20 | 以既有 top-2 路由在近似活跃计算下比较外部语言模型长尾收益；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21 总参数与激活参数](../../../../books/part-02-model/21-moe.md#total-parameters-与-active-parameters) |
| [A Simplistic Model of Neural Scaling Laws v1](https://arxiv.org/html/2302.09049v1) | 2023-02-20 | 已知周期与独立事实构造可兼容零熵率和幂律衰减；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7 外推与可识别性](../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推) |
| [Consistent Diffusion Models v1](https://arxiv.org/html/2302.09057v1) | 2023-02-20 | 联合前向加噪的 score 监督与反向短段一致性；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 DDPM](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) |
| [JEIT v1](https://arxiv.org/html/2302.08583v1) | 2023-02-20 | 单阶段在语音转写模型的内部语言分支接入非配对文本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体 ASR 训练接口与数据域比较，不把局部 WER 对照写成通用模态对齐质量 |
| [MSG2 v1](https://arxiv.org/html/2302.08672v1) | 2023-02-20 | 正例观察不能当完备前置标签，显式搜索稀疏布尔规则；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标注视频和离线下一步的受限比较，不把启发式当可执行的干预因果设计 |
| [GENIE v2](https://arxiv.org/pdf/2212.11685v2) | 2023-02-20 | 重要修订，不重复评分；连续段比例、时间抽样与外部评价的新对照 | 深入完成 | 仅报告：新时间步对照绑定 XSUM 和择优协议，不改通用生成时钟设计 |
| [Multimodal-CoT v4](https://arxiv.org/pdf/2302.00923v4) | 2023-02-20 | 重要修订，不重复评分；新增正确解释但错误选择的样本，并修订量尺文字 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 能力、可靠性和显式解释](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#capability-不等于-reliability) |
| [Explicit and Implicit KD v1](https://arxiv.org/html/2302.08771v1) | 2023-02-20 | 教师筛选、类别平衡和学生监督分责，过强过滤可损替代数据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 CIFAR 蒸馏，不把原数据不可用泛化为无数据或免查询 |
| [MixNeRF v1](https://arxiv.org/html/2302.08788v1) | 2023-02-20 | 稀疏视图下用混合读出及深度再加权处理射线歧义；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部静态视图，不当几何真值或通用 World Model |
| [Referential Communication v1](https://arxiv.org/html/2302.08913v1) | 2023-02-20 | 固定视觉特征，以共享读写投影测异构网络何时可加入既有通道；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控视觉匹配任务，不是开放式 Agent 协议 |
| [LaGoNN v1](https://arxiv.org/html/2302.08957v1) | 2023-02-20 | 用近邻样本调整分类器输入，再独立校正训练标签先验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部分类与已知训练人口，不作分布漂移或线上时延保证 |
| [FQ-ViT v4](https://arxiv.org/pdf/2111.13824v4) | 2023-02-20 | 重要修订，不重复评分；纠正共同标度的零点与带符号定点乘子的公式 | 深入完成 | 仅报告：现有 Ch49 没有这两个确版错式；不把论文纠错写成实现或性能更正 |
| [Kernel view v2](https://arxiv.org/html/2210.05643v2) | 2023-02-20 | 重要修订，不重复评分；区分核预测器可解与实际微调轨迹满足核行为 | 深入完成 | 仅报告：限定 RoBERTa 的诊断协议，不以人工阈值重写 Ch4 已有的局部轨迹条件 |
| [Sparse Upcycling v2](https://arxiv.org/html/2212.05055v2) | 2023-02-20 | 重要修订，不重复评分；改报 SuperGLUE 下游点值及重复均值口径 | 深入完成 | 仅报告：不重报复制路由机制，不推广为同总成本或稳定改进 |

## 4. 证据与知识整合

### [THC v1](https://arxiv.org/html/2302.08545v1)

§4.1–4.2、Algorithm 3 对比两个位置：共用等距格时可以直接加索引；非均匀码本的索引和不能识别值和，须先把小索引映到有共同尺度的较宽整数格，再在软件 PS 或交换机上归约，worker 统一反量化。前置范围协商、变换和截断、error feedback、整数宽度与协议依赖仍计成本；整数和并不恢复原始全精度值。§7–8.1 的四台单 A100、100G、4-bit 表示实验用批 32；Figure 4 的 SST-2 RoBERTa-base 在 95% 目标比较中，相对 Horovod-RDMA 为软件 PS 1.15×、Tofino 1.23×，不同 PS 和传输 backend 构成端到端对照，不能仅归因给压缩格。相同 DPDK 软件 PS 下 TopK/TernGrad 的额外处理和达标表现是另一组对照。Figure 4 图注称 VGG19，§8.1 对应处称 VGG16；不采用冲突的 ImageNet 模型及其倍率归因。Ch36 在已有逐跳解码重编码之后补共同整数格与非均匀索引反例，写后通过。

### [PAC Prediction Sets v1](https://arxiv.org/html/2302.08703v1)

§§3.1–3.3、4.1/4.4 用可解析的单次预测为基，在有限个 AST 子树处留洞；求一族嵌套补全集，以独立同分布的标注校准和二项尾限制阈值。保证是重复校准上以指定置信得到总体错误率界，不是某条预测、所有可能等价程序或执行正确性的证明。§5 Figs. 2–3 对同一 PICARD/Spider 与 Codex/APPS、HumanEval 分别比较贪心与优化：误差预算 0.15 时作者读出的删除节点比例约 SQL 45% 对 55%、Python 55% 对 65%，两者均达到该样本的覆盖目标。删节点是结构成本代理，求解、解析失败、人工补洞与运行验证未被覆盖率免除。Ch66 已有校准与整体拒答成本，本项是**局部交付对象**不同，已在整体答或拒阈值之后写入，保留独立运行验证，写后通过。

### [LayoutDiffuse v1](https://arxiv.org/html/2302.08908v1)

§§3.3–3.5、Fig. 3 的布局支路从零初始化残差输出；原 QKV 与卷积可沿用，同实例区域读入类别提示，背景走 null 分支、重叠实例聚合。该初始行为不等于全程冻结基座。§4.7.1 Fig. 6 用同 COCO 设定消融：区域注意力和任务提示主要改善早期，去文字可能改善 FID 而损失 YOLO 布局得分；§4.7.2 Fig. 7 对同初始 CelebA-Mask 的通道拼接比较，系统变化含条件参数化而非只改一项资源。低数据 Fig. 8 才冻结预训练权重；不按不同训练预算宣称端到端普遍快、首步恒等保最终分布，亦不将标注检测 proxy 当布局语义真值。

### [Massively Multilingual Shallow Fusion v1](https://arxiv.org/html/2302.08917v1)

§§2.1/3.2.2 的同一 E2E ASR beam 搜索把外部 LM 分数融合到 token 选择；64-expert GLaM 1.9B 总参数、约 145M 每 token 活跃，与 Conf-140M 只是活跃计算近似。§4.1 Table 1 的同文本来源下合成长尾 RPNM 10K 语句，WER 是 10.8 对 11.3；常规英语 Voice Search 是 4.2 对 4.3，不从正文 4.6% 与取整值不同推更精确。§4.2 Fig. 3 的 3.85% 是优于 Conf-140M 的 41/50 语言子集平均，部分语言退步；未披露可比部署端到端 latency、常驻内存或 SLO。Ch21 已将 total、active 与真实 serving cost 分开；本日保留 shallow fusion 这一局部对照，不把它当路由创新。

### [A Simplistic Model of Neural Scaling Laws v1](https://arxiv.org/html/2302.09049v1)

§4 Theorem 4、§5 Eq. (65)–(69) 与 Example 11 先假定平稳遍历的有限多周期 narration 且周期已知，独立公平比特为不随时间变的“事实”；记忆预测器把参数容量与有限样本可重建的类型数取较小者，再用幂律尾得到误差衰减。Eq. (67) 的积分含 `log A` 因子；这里只采用定性幂率尺度，不把缺该因子的式子当作严格渐近等价或真实数据的精确指数。推导不证明预算下最优，显式有限状态实现可产生组合级状态增长；§6.2 保持对真实语言熵率的不可判定判断。Ch7 已分开局部拟合、损失面与留出外推，并在研究参照中明确区分边际与状态预测；不用为本例复写同一边界。

### [Consistent Diffusion Models v1](https://arxiv.org/html/2302.09057v1)

Theorem 3.2 的唯一性依赖连续 denoiser、鞅一致性、保守场以及某时刻开集上的精确匹配；§7 指明训练并未检验保守性。§4–5 的实现从真实加噪分布取起点，以当前 model 的反向 SDE 走六个短步、对不同时间的 denoiser 条件期望加一致性损失，省略一项梯度。不等于完全从模型滚动所有训练状态，也不是同名少步模型。Table 1 的 35 NFE CIFAR-10 条件对照，VP 的 CDM 最终 1.77 对同设重训 EDM 1.82；中间 checkpoint 并非全胜。相同 DGX 8×80GB A100 的训练开销约 1.5×；Table 2 缩短实验中删去部分 DSM 使 FID 5.45 变 6.59，不用定理消去真实监督。Ch24 在 DDPM 有限步误差与零末端 SNR 之间加入反向短段训练支持，不改变求解器和现有零 SNR 修正，写后通过。

### [JEIT v1](https://arxiv.org/html/2302.08583v1)

§3 Eqs. (9)–(11)、Figs. 1–2：ILM 参数是端到端 ASR 的子集，非配对句子只给 ILM 的 next-token loss，成对语音/转录仍更新端到端目标；JOIST 走 encoder 支路，外置 LM 则到推理才融合。§4 Table 1 将 ILMA 与 JEIT 控制为同 650M paired 与 100B 文本，MHAT 的 Web 罕见词组 20.3 对 19.4 WER，Play 两者同 35.5，Voice Search JEIT 为 6.2，不能声称所有行严格占优。Table 3 的联合路径与外部融合有互补，但对比涉及 beam 和外部参数，罕见词材料为 TTS，不能替真实用户域迁移或计算节约验收。

### [MSG2 v1](https://arxiv.org/html/2302.08672v1)

§§4.1–4.2、Eqs. 5–8 从预训练视觉/字幕特征估计各子任务在标注边界的三态；进行中提供「前置已满足」的正例，未发生不提供「不满足」的负例。只比较观察到的正例，恒真规则可以得满分；作者改用精确率代理并惩罚布尔复杂度。§5 Tables 1–2 在 ProceL 比得人工图的 SPOC 89.91% 对 noSSP 88.35%，另一项离线下一步 55.38% 对 48.39%；CrossTask 的下一步 54.42% 对 53.39%。任务内划分、可用的子任务分段和人工图限制支持；不是在环境主动试验失败前置，不取得干预因果或执行权限。不改 Ch79 已有的「学习到的 Transition 只能验证候选，不能提交环境事实」。

### [GENIE v2](https://arxiv.org/pdf/2212.11685v2)

本窗是 Replace #386；原方法已有 [v1](https://arxiv.org/pdf/2212.11685v1)，不重收连续段去噪预训练。v2 §4.7 Tables 7–8 用两百万步比较连续段比例和时间抽样；XSUM 在 `γ=15%` 和 `30%` 的 ROUGE-L 分别是 uniform 32.30/32.58 对 loss-aware 32.17/32.24。每次按五个高斯初始样本择优，再按重复运行统计，不是单次抽样平均或相等推理开销。Table 3 新报告 CommonGen；Table 5 外部模型评价的摘要均值在三个数据集上均低于 BART，与 ROUGE、样本多样性是不同读数。新增结果允许质疑「先学困难时刻总更好」，不外推目标函数、采样安排或实测服务效率。

### [Multimodal-CoT v4](https://arxiv.org/pdf/2302.00923v4)

本窗是 Replace #404；对照 [v3](https://arxiv.org/pdf/2302.00923v3)，增量在 v4 §6.4 Table 8、App. C Fig. 12。样本分为 50 个答对和 50 个答错；新增的「解释正确但选择错误」是答错组 3/50，而不是总体错误率。Table 8 常识误差写 82%，相邻文字仍写 88%，不合并。结论改为百分点但导言仍有 16% 表述；端点 75.17/91.68 只作不同设置的报告差，不归因给 CoT。现有 Ch8 已分开答案、外显解释、实际计算；此处新增的是对照样本，不是普适推理或可靠性改进。只采用一般评价边界，不复用无关题例。

### [Explicit and Implicit KD v1](https://arxiv.org/html/2302.08771v1)

§2.1–2.3 从替代的无标签图像用教师信号选择，按类过滤伪标注，再比较显式/隐式学生目标。§3.2 Table 1 固定 300K 替代样本、200 epochs 和三次平均，CIFAR-100 下 0.5 的类过滤 76.96，对无类过滤的 76.44 只属局部收益；更强 0.9 时降到 67.25，且 Table 3 的 Tiny 条件仍输 DFND。原训练集不可用不等于没有代理语料、标签筛选或教师查询开销。

### [MixNeRF v1](https://arxiv.org/html/2302.08788v1)

§3.2–3.4 把沿 ray 的颜色建成混合分布，另估深度并改权重。§4.3/Fig. 5 用递进消融区分色彩混合、额外深度和重权，加入深度后仍见雾状伪影，不能把最后一档全算给深度。Table 1 的 ray 样本数不同不构成墙钟比较；静态少视图局部支持不认证真实几何或更一般的场景动力学。

### [Referential Communication v1](https://arxiv.org/html/2302.08913v1)

§3.2 和 §4.1/Table 2 冻结不同视觉骨干，只训练共享空间两侧的读写投影；§4.3 Fig. 2 的留一结果把可适配与成对最优分开。受测离散通道不是自然语言，群体协议未证更快，连续留一的部分方向还弱于成对参照。投影适配、配对数据和通道验证有成本，不将视觉合作任务推广到开放 Agent。

### [LaGoNN v1](https://arxiv.org/html/2302.08957v1)

§3–4.1 先检索带标注的近邻，把上下文提供给分类器，再按训练标签先验处理不平衡，不是邻居直接投票。§5 的不同任务效果有差异；Table 5 条件包括 1,000 个训练样本及 51,000 个推断例，新增编码、查找和输入长度计入，不能换算单请求时延。只用于普通分类的接口比较，不把受测标签分布当任意变动的人口。

### [FQ-ViT v4](https://arxiv.org/pdf/2111.13824v4)

本窗 Replace #279，对 [v3](https://arxiv.org/pdf/2111.13824v3)：§3.2 Eq. (10) 将 zero-point 分母由 `s` 修为 `2^K s`；App. A.1 Eqs. (31)–(34) 改以 `abs(A)` 取尺度并以 `b-1` 保留符号位，最终回乘 `sign(A)`；`A=0` 不由对数自动定义。只更正纸面规格，不声称旧实现跑过错误公式、新版重跑或所有量化后端都兼容。Ch49 已讲量化标度和整数执行，未收录这两个旧式。

### [Kernel view v2](https://arxiv.org/html/2210.05643v2)

本窗 Replace #344，对 [v1](https://arxiv.org/html/2210.05643v1)：v2 §6 Table 1、§6.2–6.3 新汇总核模型的替代效果、实际轨迹线性化及特征近似固定；在所测 RoBERTa-base 与手工提示、16/64-shot 条件下，14 个任务中 11 个可比较但仅 9 个达到作者的核行为判据（含边缘设置）。AG News 是可用代理不认证实际微调轨迹的反例；学习率解释不是独立控因果。v1 已有 SignGD 与 LoRA 路线，后来的 v3 更改数字和评判口径，不能倒填本窗。Ch4 已把核近似绑在局部轨迹与漂移，本表不新增全局阈值。

### [Sparse Upcycling v2](https://arxiv.org/html/2212.05055v2)

本窗 Replace #380；[v1 Fig. 3](https://arxiv.org/html/2212.05055v1#S4.F3) 与 [v2](https://arxiv.org/html/2212.05055v2#S4.F3) 实比，右图 SuperGLUE 点与 dense 参照线都改变。App. A.2.1 新披露每点平均三次微调，不提供新增方差或显著性；早期 Base upcycling 仍有低于 dense 参照的点。横轴是追加预训练 TPU-core-days，不含旧 dense 训练，且下游学习率与 dropout 不全同。Fig. 4 的 120% 追平和专家复制机制未变，因此只报告新版下游比较。

## 5. 缺口与下一步

- **去重而非待补：** Seed 的 ByteTransformer 目录标记 `1676822400000` 为北京 02-20 00:00。[v1](https://arxiv.org/abs/2210.03052v1) 是 2022 旧原发；[v2](https://arxiv.org/abs/2210.03052v2) 是北京 01-31 原榜 Replace，见[已验收 02-01](../01/README.md#bytetransformer-v2)。该目录项只链接既有 arXiv 和仓库，无独立本窗确版或工件变更证据；不重列、不移动日期。以后仅在取得该窗带日期的新正文差分或实际发布工件时重开对应事件。
- **已落实，不是待办：** [三处 Books 提案](../_sources/daily-20230221/BOOKS_PRE_PROPOSALS.md)都有[非作者 PRE](../_sources/daily-20230221/BOOKS_PRE_INDEPENDENT.md)与[实际写后 POST](../_sources/daily-20230221/BOOKS_POST_INDEPENDENT.md)。窄写权已释放。
- **本窗终态保留项：** Anthropic Research、Google Pubs 与 DeepMind、FAIR、DeepSeek、Z.ai、ERNIE、MiniMax 的同期带日期原始目录/必要公开时点未恢复；§2 和[具名查询](../_sources/daily-20230221/DISCOVERY.md#机构来源快照)列实际入口。仅在取得 02-20 原始研究公告、可按日切片的保存页/载荷，或具名原发且有可核落窗日期时重开对应来源。Hunyuan 按授权暂停未查询，仅用户重新启用才恢复。CreamFL 的同期 arXiv New 可以定位该次上榜，却不能完成相对同一 ICLR 早稿的首公开/新贡献裁决；需可核公开日期的 [ICLR 旧稿或修订史](https://openreview.net/forum?id=Hnk1WRMAYqg)，或带出稿时间的同家族正文差分才重开 #143。本段各保留项不用于正面证据、不进 Books、不支撑无遗漏或性能/安全保证；不是零命中。

## 6. 复核

复核者：Lagrange（非本日报及 Books 写入作者）

结论：通过

[最终独立回执](../_sources/daily-20230221/FINAL_INDEPENDENT.md)核了实际窗口、12 首发与 5 更版的证据、分层排除、Seed 去重、所需隔离及三处实际 Books 落点。沿用[首批](../_sources/daily-20230221/ADMISSION_INDEPENDENT.md)、[增量](../_sources/daily-20230221/ADMISSION_SUPPLEMENT_INDEPENDENT.md)、[尾批准入及更版](../_sources/daily-20230221/ADMISSION_TAIL_INDEPENDENT.md)和写前/实际写后回执。V3 校验另行通过，未替代语义复核。
