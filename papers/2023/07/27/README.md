# Daily Research — 2023-07-27

**规范：** V3
**窗口：** 2023-07-26 ～ 2023-07-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T14:34:16+08:00

## 1. 结论

本窗验收 8 个候选家族：6 项新稿、2 项重要修订。QuIP 的有限网格反例与 RetNet 的跨块读写纠错已分别整合 Ch49/Ch22 并通过独立实际写后。语音码量、超分 BitOPs 与固定模拟控制下的回报各保适用条件；机构历史目录和两项公开日期缺口按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,487 条按北京时间筛选，仅 [Frontier Model Forum](https://openai.com/index/frontier-model-forum/) 07-26 15:00 +08；[Research](https://openai.com/sitemap.xml/research/) 70 列、[Publication](https://openai.com/sitemap.xml/publication/) 217 列与 RSS 逐路径对照 | 已检查 | 唯一未在 RSS 的正文为窗外 DALL·E 3；本窗联合声明不披露技术机制。结果仅限可见目录及 RSS |
| SRC-ANTHROPIC | [Alignment 目录](https://alignment.anthropic.com/) 7 月原件标 07-18；[News 相邻日期](https://www.anthropic.com/news?subjects=alignment)和[本窗联合声明](https://www-cdn.anthropic.com/1095a748082bb69e714d1d550713e203b7114166/frontier-model-forum.pdf#page=1)已对照；同期 Research 精确 CDX 空 | 受阻 | 协作声明同一事件；另一本窗 News 条目按元数据越出授权范围，不审方法；同期 Research 目录不可恢复 |
| SRC-GOOGLE-AI | [Google Research 7 月月档](https://research.google/blog/2023/07/)9 张日期卡且无下一页；[DeepMind 7 月卡](https://deepmind.google/blog/page/11/)逐一核原页 11/17/20/21/28 日；两个研究目录精确 CDX 空 | 受阻 | 07-26 [NOTELA 官博](https://research.google/blog/in-search-of-a-generalizable-method-for-source-free-domain-adaptation/)回引 [02 月确版](https://arxiv.org/abs/2302.06658)及 [ICML 正式版](https://proceedings.mlr.press/v202/boudiaf23a.html)，本次无新机制；博客不替同期论文目录 |
| SRC-META-AI | [Newsroom 日期 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-07-24T00%3A00%3A00&before=2023-07-28T00%3A00%3A00&per_page=100)垫宽取 3 条，按 `date_gmt` 入窗 0；[AI at Meta 策展](https://ai.meta.com/global_search/?page=9)与 [FAIR Llama 2 原件](https://ai.meta.com/research/publications/llama-2-open-foundation-and-fine-tuned-chat-models)核相邻发布；FAIR 两域精确 CDX 空 | 受阻 | 07-18 首发、07-28 进展稿均窗外；未获逐日 FAIR 研究目录 |
| SRC-QWEN | [阿里云首发原件](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)钉定 04-11，研究线当时适用；[Qwen 官网](https://qwenlm.github.io/)当窗精确 CDX 空 | 受阻 | 无可按日读取的 07-26 项目源，不以开源仓后发推断不存在 |
| SRC-DEEPSEEK | [官方 Coder 仓库](https://github.com/deepseek-ai/DeepSeek-Coder)可见模型时间线最早 10-20；[官网](https://www.deepseek.com/) 精确 CDX 空 | 受阻 | 晚发模型不能证明此前没有机构级技术发布 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.moonshot.cn/blog)实际可见日期最早 2024-05-29；当窗精确 CDX 空 | 受阻 | 可见目录无 2023 不等于机构不存在、当日无发布 |
| SRC-TENCENT-HUNYUAN | 延续用户暂停指令，未访问 | 受阻 | 仅授权解除暂停后重开 |
| SRC-ZAI | GLM-6B 与 GLM2-6B 公仓提交窗分别 1、3，实读所有 patch；CodeGeeX2 补链去重、12B base/chat 仅结果表；[Research](https://www.zhipuai.cn/zh/research) 精确 CDX 空 | 受阻 | 四个变更已判；没有同期研究目录或 12B 权重制品公开凭证 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers?offset=0&limit=20)至 [offset 260 尾页](https://seed.bytedance.com/en/public_papers?offset=260&limit=20)，266 个唯一 ArticleID 按北京时间入窗 0；[英文 Blog 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&page_token=0&count=20&order_desc=true)0/无下一页，历史 Research CDX 空 | 受阻 | 现存两个目录走到终点，不代表同期独立技术发布覆盖 |
| SRC-BAIDU-ERNIE | [千帆官档 2023 年 7 月小节](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023年7月)明确标 25/27/28 日，无单列 26 日；历史 Research Blog 精确 CDX 空 | 受阻 | 整月项不能推为 26 日首发；未获可定日同期研究原件 |
| SRC-XIAOMI-MIMO | 小米 [2025 中期报告 p.11](https://www.hkexnews.hk/listedco/listconews/sehk/2025/0925/2025092500431.pdf#page=11)与[公司里程碑](https://www.mi.com/global/about/)均将 MiMo 首开源发布落在 2025 年（中报明确 4 月） | 不适用 | 仅就清单中 MiMo 研究线，不外推整个小米研发 |
| SRC-MINIMAX | [2023 里程碑原披露实体 p.212](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100026_c.pdf#page=212)列 5/6/9/11 月节点；[中文官博](https://www.minimaxi.com/blog)同期精确 CDX 空 | 受阻 | 月级产品里程碑不替日级技术公告 |
| SRC-ARXIV | [CS](https://web.archive.org/web/20230726011815id_/https://arxiv.org/list/cs/new) 233 New / 46 Cross / 184 Replace；[eess](https://web.archive.org/web/20230726012241id_/https://arxiv.org/list/eess/new) 21 / 20 / 25；[stat](https://web.archive.org/web/20230726021313id_/https://arxiv.org/list/stat/new) 14 / 17 / 46。六份有效回放及主题筛选边界见[来源记录](../_sources/daily-20230727/DISCOVERY.md) | 已检查 | 三榜用于有界主题发现，非全分类全文审计；原榜不能补 §5 的跨来源首公开问题 |
| SRC-OPENREVIEW | #112 [Workshop 原件](https://openreview.net/pdf/6f39f5931f61e9c42c7b70c07c8b098ea2692995.pdf)、[主办方日期](https://deployinggenerativeai.github.io/call_for_papers)与 [正式组页](https://openreview.net/group?id=ICML.cc%2F2023%2FWorkshop%2FDeployableGenerativeAI)；两种 note API 403 | 受阻 | 无同一正文的公开读权限切换或可证日同期回放 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GraspGPT: Leveraging Semantic Knowledge from a Large Language Model for Task-Oriented Grasping](https://arxiv.org/abs/2307.13204v1) | 2023-07-26 | 用开放物类与任务描述代替封闭概念图条目来辅助候选抓取评分；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，语义提议、候选约束与执行反馈分责，不重收特定抓取流水线 |
| [CQNV: A combination of coarsely quantized bitstream and neural vocoder for low rate speech coding](https://arxiv.org/abs/2307.13295v1) | 2023-07-26 | 将粗量化传统参数的传输与神经声码器重建分开，主观和客观指标限定工作点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证明特定语音编码的局部取舍，不改 Ch23 表示合同或生成链选择，不作部署速率或可懂度保证 |
| [QuIP: 2-Bit Quantization of Large Language Models With Guarantees](https://arxiv.org/abs/2307.13304v1) | 2023-07-26 | 非相干预处理与二次代理舍入分工，区分有限网格的理论与实验；3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#未来补偿能力决定当前舍入的代价)已通过[实际写后复核](../_sources/daily-20230727/FOLLOW_ON_INDEPENDENT.md) |
| [Overcoming Distribution Mismatch in Quantizing Image Super-Resolution Networks](https://arxiv.org/abs/2307.13337v1) | 2023-07-26 | 用训练期协同正则和选择性分布偏移替代逐图动态定范围，测出超分局部质量与代理开销；2 + 1 + 2 = 5 | 标准完成 | 仅报告：与 Ch49 静态/动态范围取舍相容，但证据局限于受测超分模型与 BitOPs，不够外推推理执行路径 |
| [XDLM: Cross-lingual Diffusion Language Model for Machine Translation](https://arxiv.org/abs/2307.13560v1) | 2023-07-26 | 将双语句对纳入扩散预训练，改变离散扩散从单语目标迁移到翻译的接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用目标的区别及表 2 反证，不以分词差额或迭代步数改写 Ch24 通用选择 |
| [ARB: Advanced Reasoning Benchmark for Large Language Models](https://arxiv.org/abs/2307.13692v1) | 2023-07-26 | 将参考解和逐步 rubric 评分与 final-answer 分开，人审揭示自动给分过宽；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，检查 rubric 本身及 grader 如何使用，两者不合并验收 |
| [Tensor and Matrix Low-Rank Value-Function Approximation in Reinforcement Learning](https://arxiv.org/abs/2201.09736v2) | 2023-07-26 | 重要修订：§V-D 加入高维离散化下张量值函数对不同 replay batch 的 DQN 对照，另新增条件误差界但公式符号/引用需保留；不重复评分 | 深入完成 | 仅报告：采用新的离散状态工作点，不写成神经 critic、开放工具 Agent 或普遍样本效率的比较 |
| [Retentive Network: A Successor to Transformer for Large Language Models](https://arxiv.org/abs/2307.08621v3) | 2023-07-26 | 重要修订：Eq. (7) 跨块项改读上一块状态，本块有单独的因果项；不重复评分 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)已通过[实际写后复核](../_sources/daily-20230727/FOLLOW_ON_INDEPENDENT.md) |

## 4. 证据与知识整合

### [GraspGPT: Leveraging Semantic Knowledge from a Large Language Model for Task-Oriented Grasping](https://arxiv.org/abs/2307.13204v1)

v1 §III–IV 仍使用感知与现有抓取候选，语言描述协助对候选排序，并非语言模型直接发动作。表 II 的隐去类与隐去任务要拆开，部分指标未超过闭集强基线；表 III 的两组各 100 次，感知→规划→执行由 91→85→77 和 86→77→71 逐段损失。表 IV 的受限任务演示不能外推跨场景可靠性；Ch26 开篇已有真实执行和反馈独立于提议的边界。

### [CQNV: A combination of coarsely quantized bitstream and neural vocoder for low rate speech coding](https://arxiv.org/abs/2307.13295v1)

v1 §§2–4/Fig. 1 将传统参数的粗量化比特流交给有专用条件处理的 HiFi-GAN，Table 1 的 40 ms 窗每包 44/40 bits 对应名义 1.1/1.0 kbps，不是网络开销或端到端延迟。Fig. 3 在 VCTK 的 20 条听测、10 位听者条件下给 MUSHRA；Table 2 则显示同码率两种 CQNV 位分配的 ViSQOL 分别 3.123/3.030，只有前者超过受测 3 kbps Encodec 的 3.083，1 kbps 版本为 2.957。Table 3 去掉条件处理也退化。采用“码分配和重建评价须联动”的窄反例，不将主观排序当客观全面领先，也不将传统参数架构等同于比特流兼容。

### [QuIP: 2-Bit Quantization of Large Language Models With Guarantees](https://arxiv.org/abs/2307.13304v1)

v1 §3 Thm.1 仅对校准输入二阶矩定义的代理，及由该矩阵决定线性反馈的无界整数舍入类。§5.2 Fig. 2 的构造反例里，夹紧到有限 4-bit 网格后，反馈甚至可劣于独立最近舍入；Thm.7 是额外解约束问题加随机舍入的概率界，不转借给 §6 默认实现。Table 1 同为 OPT-30B 的 W2 WikiText2 PPL，普通 OPTQ 71.70、QuIP 11.48、FP16 9.56；这是受测质量，不替代格式、设备或端到端执行验收。确版证据和 Ch49 的具体差额见 PRE。

### [Overcoming Distribution Mismatch in Quantizing Image Super-Resolution Networks](https://arxiv.org/abs/2307.13337v1)

v1 §§3.3–3.4/Eq. (5) 只在方差正则与重建梯度方向不冲突时加入该正则，并对统计错位大的少量层加入训练所得的通道平移/缩放；后者不是免费执行。§4 Tables 4/5 的 EDSR ×4 2-bit 对照，计算量代理同为 215.1T BitOPs 时，DDTB 与 ODM 的 PSNR 是 30.97 与 31.49，FP32 是 32.10；表 5 单加普通或协同方差正则分别 31.08/31.31。BitOPs 按 1920×1080 输出估算，不能替代设备延迟、吞吐或能耗；论文也保留带 BN 的网络收益有限这一限制。只采用受测超分场景，不写成 LLM 上的普适量化路径。

### [XDLM: Cross-lingual Diffusion Language Model for Machine Translation](https://arxiv.org/abs/2307.13560v1)

v1 §2/Fig. 1 用源/目标句对作为跨语种扩散预训练对象，区别于只做单语去噪再迁移。§3 Table 2 报 XDLM 23.78/20.30，表内 Transformer 33.91/27.37，均低于后者，与摘要的广泛胜出不符；Table 3 同系统词级与 BPE 评价不同，不能互代。§4 迭代曲线也不是等质量端到端速度。保留窄目标差额，仅报告。

### [ARB: Advanced Reasoning Benchmark for Large Language Models](https://arxiv.org/abs/2307.13692v1)

v1 §5 Tables 4–5 把评估分成参考解生成规则、规则覆盖/权重检查和实际评分。表 4 的数学符号子集有 18% 额外给分、15% 引用不存在的条款，是两种错误记录，不是合计准确率；表 5 的相关性不能替代规则质量与人工裁决。Ch66「条款可追溯之后，还要验证把条款变成评分的过程」已分责。只采用通用评价与允许的数学子集证据。

### [Tensor and Matrix Low-Rank Value-Function Approximation in Reinforcement Learning](https://arxiv.org/abs/2201.09736v2)

对照 [v1 §V](https://arxiv.org/pdf/2201.09736v1) 与 [v2 §V-D/Fig. 6](https://arxiv.org/pdf/2201.09736v2#page=12)。新实验在 9 个连续状态维、1 个离散动作维的模拟任务中先离散化状态；逐维网格的矩阵式 Q 表会膨胀，张量路线把分辨率和秩作为两个容量轴。Fig. 6 对照同参数量 DQN 的 replay batch 1/32，图读回报随训练推进，不是输入样本数、墙钟或等部署成本的同分母比较。§V-A Table I 移承旧 SVD 策略检查的同时，仍有 10.05%/5.75% 两个 NCRE 例，不把压缩误差当策略不变。v2 §III-A/IV-B 新列模型已知、固定策略且逐步误差有界的误差界；Eq. (6)/(26) 的负号与 Bellman Eq. (4)/(7) 口径不一致，Corollary 1 还回引 (6)，不采作原文完整一致的推导或 model-free 收敛保证。

### [Retentive Network: A Successor to Transformer for Large Language Models](https://arxiv.org/abs/2307.08621v3)

实际比对 [v2](https://arxiv.org/pdf/2307.08621v2) 与 [v3](https://arxiv.org/pdf/2307.08621v3) 的 §2.1 Eq. (7) 及 Fig. 4：v2 写本块更新后的状态 `R_i`，v3 改为只读进入本块前的 `R_(i-1)`。否则本块的贡献会从跨块项再次进入读出，从而绕过本块独立的因果遮罩。两版伪代码都分别读 `past_kv` 与返回 `current_kv`，是纸面公式修正，不是实现、测量或低精度逐位一致的证据。[07-19 的 v1 审阅](../19/README.md)不重跑。

## 5. 缺口与下一步

- 本窗终态保留项：CS #112 workshop 原件可定位但具体公开日期未钉，隔离不入候选。接受确版带公开时间的 OpenReview 原记录或同期主办方公开正文，不用投稿时间或会期代替。 不用于本窗正面证据、Books 或无遗漏断言。
- 本窗终态保留项：CS #176 FacTool 的作者公仓主页自记 07-25，当前有窗前提交和当窗官方 New，但未取得窗前公开事件与具体全文/实现同版的联合证据；不把提交时刻当公开时刻。接受可定位 SHA 的公开仓事件、确版原文回放或有时区的作者首公开原件，定点重开 #176。 不用于本窗正面证据、Books 或无遗漏断言。
- 本窗终态保留项：§2 标受阻的机构，已执行的补查、最后可取原件及复查边界见[机构续查](../_sources/daily-20230727/DISCOVERY.md#机构续查原件范围与恢复)；各自仅在恢复当窗带日期官方目录、技术原件或可定日发布制品时重开。混元仍暂停，需明确授权才访问。 不用于本窗正面证据、Books 或无遗漏断言。
- #233 GenBench 的前日公仓已公开相同核心实现与相关性图；Replace #380 DataComp、#446 Question Decomposition 等无本次可采机制或实验差额，[版本与范围](../_sources/daily-20230727/DISCOVERY.md#后批确版与有界排除)记录实际处理；不重跑历史正项。

## 6. 复核

复核者：主协调者（非本日报作者）。

结论：通过

[首批五项](../_sources/daily-20230727/FIRST_BATCH_INDEPENDENT.md)与[后批三项、实际书稿、来源和排除](../_sources/daily-20230727/FOLLOW_ON_INDEPENDENT.md)通过。复核仅限约定主题、已知版差和分层排除，不宣称全原榜或所有机构无遗漏。结构校验通过。
