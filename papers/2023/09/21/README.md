# Daily Research — 2023-09-21

**规范：** V3
**窗口：** 2023-09-20 ～ 2023-09-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:43:00+08:00

## 1. 结论

当前 12 个唯一候选：7 项原稿复用确版回执，新增 5 项已独立核对。Flash-LLM 的稀疏存储／稠密计算分账已由 Ch49 覆盖；Q-Transformer 的单动作内价值查询已写入 Ch26，已由非作者对落盘正文复核通过。百川 2 不重计归档与换链，DALL·E 3 具名预告落在北京时间次日。同期 arXiv 三栏与部分机构确版仍隔离为外部保留。

## 2. 来源覆盖

[查询、日期原字段和筛选记录](../_sources/daily-20230921/DISCOVERY.md)保留本窗实际停止位置。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [OpenAI RSS](https://openai.com/news/rss.xml)：1,470 条 RSS 按北京时间本日无；另核 DALL·E 3 的具名作者帖，嵌入时钟换 BJT 已越窗。 | 已检查 | 只限发行档与具名公告，不对其它渠道归零。 |
| SRC-ANTHROPIC | [Anthropic News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)：后补历史新闻按 publishedOn 换 BJT，当日两侧为 09-19 与 09-24。 | 已检查 | 限作者新闻档，旧 Research 的日粒度不足。 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/09/)及[DeepMind 刊目](https://deepmind.google/research/publications/page/9/)未列 09-20；定点核 Q-Transformer v1/v2 项目路由及 Pages 仓库时钟，按同一 arXiv 家族计。 | 已检查 | Research Publications 同窗 CDX 空；现存项目仓库有较早继承提交，但未发现带日期的更早公开正文。 |
| SRC-META-AI | [Meta 刊目第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)在 09-19 与 09-21 间无 09-20 日期；补检从 [FoleyGen v1](https://arxiv.org/html/2309.10537v1)和作者页恢复同窗 Meta 联署论文。 | 已检查 | 限该页和具名恢复；不从目录无日期推零发布。 |
| SRC-QWEN | [Qwen](https://github.com/QwenLM/Qwen#news) / [Qwen-VL](https://github.com/QwenLM/Qwen-VL#news) 日期日切片均有效空、无续页；HF 四个具名仓未见窗内变更。 | 已检查 | 两文本模型 HF 可见提交从 09-24 起，仅限实际已查分支和档案。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)同窗官网 CDX 空。 | 受阻 | 缺同期研究目录或带日期的具名制品，不计零命中。 |
| SRC-MOONSHOT | [早期官网仓](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-19T16%3A00%3A00Z&until=2023-09-20T16%3A00%3A00Z) 有效空、无续页；Kimi 入口同期 CDX 空。 | 受阻 | 缺研究博客/部署同期档，不以 git 替部署。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 只由授权方恢复。 |
| SRC-ZAI | [ChatGLM2 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-19T16%3A00%3A00Z&until=2023-09-20T16%3A00%3A00Z) 有效空、无续页；Research 同期 CDX 空。 | 受阻 | 缺同期研究目录或带时点的具名发布。 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)可核 11/11，日期段邻 09-09/10-20；Research 同期 CDX 空。 | 受阻 | 已核论文切片，缺旧技术博客或作者制品。 |
| SRC-BAIDU-ERNIE | [release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-19T16%3A00%3A00Z&until=2023-09-20T16%3A00%3A00Z)和 [develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-09-19T16%3A00%3A00Z&until=2023-09-20T16%3A00%3A00Z)均有效空、无续页；技术博客同期 CDX 空。 | 受阻 | 需同期技术博客或同窗正式发布，分支空不覆盖机构。 |
| SRC-XIAOMI-MIMO | [厂商披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 MiMo 于 2025-04 推出。 | 不适用 | 仅限此项目。 |
| SRC-MINIMAX | [MiniMax 官方英文博客](https://www.minimax.io/blog)的同期精确 CDX 实取空。 | 受阻 | 需当时日期切片或可定日的具名技术发布。 |
| SRC-ARXIV | Atom 名义提交段 89/89；DataCite 当窗登记 839/839 唯一 DOI，仅筛 `cs.OS/PF/MA/MM` 的 17 条去重标题补查；表内候选和百川排除的 13 个 v1 DOI 组合可限定 09-20。同期 CS 及 CL/LG/AI/CV/DC 精确 CDX 实取空。 | 受阻 | 补检不等于 Wed 20 Sep 完整 New/Cross/Replace，公开日期组合不能还原分栏。 |
| SRC-OPENREVIEW | 定点查 [Q-Transformer CoRL 记录](https://openreview.net/forum?id=0I3su3mkuL)，网页和两个 API 都未给可用的公开时钟；[PMLR 会议确版](https://proceedings.mlr.press/v229/chebotar23a.html)同族。 | 受阻 | 只隔离该会议记录的更早公开时钟，不阻塞已有 arXiv v1 证据。 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers?date=2023-09-20) | 当日推荐页 6/6：3 条与原候选同族，2 条补入作者侧候选，1 条范围排除。 | 已检查 | 推荐与抓取日期不用于论文归属，也不代 arXiv 原榜。 |

## 3. 候选与判断

原 7 项复用 §6 所列确版局部回执；新增 5 项由非作者独立核对公开窗口、原版证据、准入与 Books 判断。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Flash-LLM v1](https://arxiv.org/html/2309.10285v1) | 2023-09-20 | 在带宽受限的瘦矩阵乘中压缩权重传输、在片上展开为稠密 Tensor Core 计算；2 + 3 + 2 = 7。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 稀疏地址与 kernel](../../../../books/part-05-inference-system/49-tensorrt-llm.md#两种稀疏性必须共享地址合同却不必共享-kernel)已有压缩存储、解包和含零值的稠密乘法分账；GPU 数据点留本日报，原论证已含压缩与执行分账，不新增该工作点。 |
| [PoSE v1](https://arxiv.org/html/2309.10400v1) | 2023-09-20 | 短训练样本保留块内连续位置，在块间随机跳号覆盖大相对距离；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`MODEL-LONG-CONTEXT` Ch22；不由长位置训练推等预算长事实组合。 |
| [MINT v1](https://arxiv.org/html/2309.10691v1) | 2023-09-20 | 把调用工具与追加语言反馈拆成多轮条件，测量模型在相同轮数界中的利用程度；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`AGENT-TOOL-CALLING` Ch78；结果受限定工具、任务与反馈来源约束。 |
| [Language Modeling Is Compression v1](https://arxiv.org/html/2309.10668v1) | 2023-09-20 | 把预测分布映成无损码长，并显式比较发送端与接收端是否已共享模型的账本；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`WORLDVIEW-REPRESENTATION` Ch5，实验账本不等现成通用压缩部署。 |
| [Estimating Contamination via Perplexity v1](https://arxiv.org/html/2309.10677v1) | 2023-09-20 | 缺全训练集时用同源、长度和格式的历史与新文本 PPL 作风险筛查；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27；相似 PPL 触发复查，不证明具体样本进入训练。 |
| [Q-Transformer v1](https://arxiv.org/html/2309.10150v1) | 2023-09-20 | 动作分量离散为序列，以离线时序差分消费好坏轨迹，不只模仿成功示范；2 + 2 + 2 = 6。 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的单步内分量价值查询；写后复核通过。 |
| [SlimPajama-DC v1](https://arxiv.org/html/2309.10818v1) | 2023-09-20 | 在固定 token/模型尺寸下比较配比，隔离分项反退与总均值；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27；不能由此确定通用比例或全局去重独立收益。 |
| [OpenBA v1](https://arxiv.org/html/2309.10706v1) | 2023-09-20 | 比较 encoder/decoder 深度分配，发现不同去噪目标对非对称模型的偏好不一致；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch18 的输入输出分工已有，局部去噪排序不能改成通用架构或推理速度规则。 |
| [FoleyGen v1](https://arxiv.org/html/2309.10537v1) | 2023-09-20 | 保持音频生成自回归，独立更换视觉可见范围，用主观对齐验证更紧的帧掩码不一定更同步；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch24 分开条件时钟与提交；离线全帧胜出无权限改实时可见性要求。 |
| [Sound Source Localization v1](https://arxiv.org/html/2309.10724v1) | 2023-09-20 | 联训定位与语义配对，在含不可见／静音／错配样本的协议下拆开虚报与定位；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch23 的配对语义与定位分责不变；此处只添具体基准反侧。 |
| [ConsistencyTTA v1](https://arxiv.org/html/2309.10740v1) | 2023-09-20 | 将条件引导并入一致性蒸馏，单次 U-Net 求值后仍能经可微音频路径对齐，代价由质量分项及额外训练衡量；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch24 少步路径仍要验消费者质量，支持局部音频例，不引入新的通用速度规律。 |
| [AV-SUPERB v1](https://arxiv.org/html/2309.10787v1) | 2023-09-20 | 冻结上游分别测音频、视觉与融合读出，用同家族的语音辨识反退约束融合收益；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch23 分开容量、融合和下游任务；固定读出下的退步不判定视觉信息普遍无益。 |

## 4. 证据与知识整合

### [Flash-LLM v1](https://arxiv.org/html/2309.10285v1)

§§3–4/6、Figs. 3/10/13：把非结构化权重值及位置作为压缩数据搬入，在片上还原含零位置的稠密 tile；标准 Tensor Core 仍执行稠密计算。§6.2 的 OPT-66B 所测形状、N=16/32、90% 权重稀疏的 kernel 对比将瓶颈从 L2/显存带宽移到 L1/shared memory；此处的 cuBLAS 是 0% 稀疏参照，不是已配平模型质量的系统实验。Fig. 13 的 OPT-30B、A100、输入 64/生成 512 比较中，单卡峰值的各自最大可容纳 batch 不同；同 batch 的 1 卡对 2 卡是单位 GPU 时间的系统对照，也未隔离通信。§6.3.1 的 RTE `85.55→84.11` 是独立的剪枝质量反侧，不证明生成等价。Ch49 同节已经有 CSC 压缩供含零稠密阵列的分支，并相邻对照只展开非零值的 N:M GPU 分支；不把两者写成同一种执行。该论文补了实测工作点，但不改变按目标 shape、片内解包流量与完整模型开销择路的判断。

### [PoSE v1](https://arxiv.org/html/2309.10400v1)

§3、Table 1：2k 训练模拟长位置，16k 的 GovReport PPL 相对于 16k full 4.79 vs 4.59，32k 比较没有满窗对照。Fig. 2 是每长度 50 次随机位置的 5 位 passkey；§5.1 是 8 V100 上同 1000 步但实 tokens 不等。不能将位置范围、长文检索和跨段推理混同，也不从训练费用推理显存。

### [MINT v1](https://arxiv.org/html/2309.10691v1)

原 v1 的无反馈、有 GPT-4 反馈表含反侧，如 Vicuna 13B 的代码、行动子项可降；不能把总体差值当每域进步。区分工具执行结果和文字老师，评测反馈不等生产环境的无标签观测，也不认证工具权限或安全自动执行。

### [Language Modeling Is Compression v1](https://arxiv.org/html/2309.10668v1)

Table 1 的每份数据 1GB；raw rate 不算模型，adjusted 把模型参数计入。Chinchilla 的未计参数结果与实际传输或两端驻留预算不同；enwik9 是域内且训练集的网络文本可能含编码的其它数据。长串条件化得益不证明大模型全部学到了通用语义。

### [Estimating Contamination via Perplexity v1](https://arxiv.org/html/2309.10677v1)

§3–4 将旧网页作为可能已见基线、发布后页面为新基线，比较相近来源／格式／长度。阅读理解只包含 passage 而不含问答，不能据低 PPL 宣告答案泄漏；域、体裁、tokenizer 和历史文本分布变动仍混杂。保持语料重合、分层评测与风险代理三种证据分开。

### [Q-Transformer v1](https://arxiv.org/html/2309.10150v1)

§§4–6：把一时刻动作的各维按顺序离散化，价值估计以已选分量为条件；Eq. (1) 的维内 Bellman target 只跨到下一分量，不推进环境、不取奖励、折扣为 1；末分量才消费环境转移、奖励和原环境折扣。附录 A/B 的理想分解／表格论证不保证近似网络或离线覆盖。§5.1 的实机对照控制成功示范规模（约 3.8 万成功示范，另加约 2 万失败轨迹），不是全部方法训练数据等量；§5.3 的保守项、返回长度消融主要在模拟，较长备份在所列两个子任务并非同向占优。有限稀疏二元奖励操控任务、分桶和串行分量步数限制迁移；不推出在线学习或机器人安全性。Ch26 的 Q-chunking 跨多个真实动作，本项只拆一个环境动作，已写入差额仅为单动作内的价值查询，写后复核见 §5。[作者项目页](https://qtransformer.github.io/)不另计，不作为首次公开日期。

### [SlimPajama-DC v1](https://arxiv.org/html/2309.10818v1)

§§3–5、Tables 3/5/6：六种配比使用相同 1.3B 架构与 330B token 匹配，CommonCrawl-only 在某些分项强、在 TruthfulQA 反退；混合榜单均值掩盖分项，且 Harness 该项即使设置零样本仍预置示例。数据源与构成共变、与 RedPajama 比较不是只改变跨源去重；不把实验扩大到大模型最优数据配比，也不把 §6 的 7B 大 batch 实验当配比消融。

### [OpenBA v1](https://arxiv.org/html/2309.10706v1)

§5.1/Fig. 5 的三种深度为 encoder/decoder 6/18、12/12、18/6；作者为保持可比参数规模设计，批量 128、输入／输出 570/380、15k 步，测的是 UL2 的验证损失与 token 准确率。浅 encoder/深 decoder 在 S-denoising 更好，组合目标并不全面超过平衡深度。这个局部对照不等于 15B 主模型的同 FLOPs 实验；Table 2 的三阶段共 380B tokens，训练目标和上下文一起改，不能把后段收益都归给深度。把多轮可变历史放 decoder 以便缓存是设计动机，不是延迟对照结果。相异结构和训练配置须各测，不为 [Ch18 的分工论点](../../../../books/part-02-model/18-decoder-only.md#encoder-decoder-的输入输出分工仍有设计空间)指定普适比例。

### [FoleyGen v1](https://arxiv.org/html/2309.10537v1)

§§2.4、3.1–3.4/Table 3：三种掩码只比较音频 token 可读整个视频、截至当前帧或只读当前帧；全帧不是对未来音频 token 开放。VGGSound 10 秒片段用每秒 1 个视觉帧、50 Hz 音频 codec、固定 CLIP 编码器，全帧/因果/同帧的主观对齐偏好是 55.6%/13.3%/31.1%，FAD 1.65/2.18/2.49；这不是毫秒级同步误差。因果遮罩较紧在此离线协议反而不占优，不能因此在流式系统提前读取未到帧，或把稀疏取帧的结果当任意帧率规律。[Ch24 的音频时钟与提交](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#音频把时间推进帧内细化和播放提交分成三层)的限制不变。

### [Sound Source Localization v1](https://arxiv.org/html/2309.10724v1)

§§3–4/Tables 6–7：以空间响应做定位，另用语义配对和近邻补充跨模态一致性，不用最强空间响应代语义匹配。原始有声对象切片不反映空目标虚报；扩展 Flickr-SoundNet Table 7 在同为 144K VGG-Sound 训练样本的报告条件下，预训练监督编码器用于近邻检索的分支对比 SLAVC，AP 是 64.43 vs 51.63，LocAcc 却是 79.60 vs 83.60。近邻和其他设计不全配平，不能把全部差值归单损失；不冒称首次提出含静音和不可见对象的评估协议。[Ch23 的对齐分责](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单)本来就不能用语义相似替位置对应；这里只添一个虚报与定位排序分离的实证。

### [ConsistencyTTA v1](https://arxiv.org/html/2309.10740v1)

§§3–4/Tables 1–3：把可变 CFG 引导交给蒸馏后的学生，使一轮生成可只查询一次 U-Net；对照是 200 步、每步两次噪声估计的扩散，不是整条音频链实测 400 倍。AudioCaps 的 Table 2，1 查询加 CLAP 微调较未微调使 FAD `3.202→2.182`、文本 CLAP `21.00→24.44`，相对 557M 扩散教师 FAD 仍退于 1.908；Table 3 的另一人评点加 CLAP 的人评音质 `3.902→3.830`、对应性 `4.010→4.064`，表内引导设置也不同，不作单因子或与 Table 2 的同工作点对照。文本编码、VAE/vocoder、蒸馏和额外 10 epochs 微调均需计费。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#理解能力可以监督生成表示但不能兼任生成真值)已区分辅助语义梯度与独立生成质量评价，此处不从单次求值、CLAP 或少量种子外推实时性、整体音质或多样性。

### [AV-SUPERB v1](https://arxiv.org/html/2309.10787v1)

§§3–5/Tables 1–2：冻结预训练上游，以轻量下游头及分层加权读出评估 5 任务、7 数据集，分别给音频、视觉和融合 tracks。Table 1 的 MAViL 音频读出到融合读出，VGGSound 准确率 `39.91→47.22`，但 LRS3-TED CER `24.43→30.18`；这里同时改变读取层和可用模态，不是只把视频开关翻转。Table 2 的中间监督也依赖任务，不能从一个总体分或音频事件增益推出通用融合正迁移。[Ch23 的容量交换](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享表示的收益来自可控的容量交换而不是越早融合越好)本来就保留单模态路径；不用此固定探测协议代全量微调、真实部署或因果比较。

## 5. 缺口与下一步

- **Q-Transformer Books：** [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 在 Q-chunking 段后已写入单环境动作的分量价值查询。明确分量间不推进环境、不领取新奖励且折扣为 1，只在整动作边界接真实转移、奖励和环境折扣；保留分桶、串行查询、离线覆盖、控制时限及退回整动作策略／独立控制器。边界按 exact v1 Eq. (1)；由 Plato 查 §4.1 Eq. (1)、实际段落及上下 Q-chunking/EXPO 的不同价值查询对象，独立写后通过。
- **本窗终态保留项：** 标 Wed 20 Sep 的官方当期榜、带分栏的同期邮件/导出或具名修订公告到达时，定点复开相应 New/Cross/Replace；Atom 和 DOI 发现集不等整日公告覆盖。机构只按 §2 的缺口复开：DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 需要当窗官方日档或能定日的原作者/厂商确版，不拿分支、月档或 CDX 空报零；混元保持用户暂停，只有授权才重开。Q-Transformer 的评审接口无有效公开时钟；只有取得带早于 09-20 的公开时点且能核正文的资料才重开首发，不当作另一个候选。以上保留项不用于正面证据、不进入 Books、不支持无遗漏断言。

## 6. 复核

复核者：Codex 主线程（非日报作者）；Plato 核 Ch26 实际写后及整日闭合条件

结论：通过

独立局部回执（Codex，非 Hegel 原稿作者）：7 项 exact v1 的机制与实验边界可保留，Flash-LLM 核到稀疏编码存储与稠密执行是不同阶段、相同 workload 与受容量约束的峰值统计不能混用；Q-Transformer 的同成功示范定额不是全训练数据等量。抽核百川 CDN 早稿对照和 DALL·E 3 具名预告的归属，不把近邻或后版拿来代签。仅为旧七项确版的局部回执。

新增证据回执（Codex 主线程，非新增段作者）：实读 HF 六项到翻页，POP3D 仅单对象形状补全，SYCL 为 OPS/OP2 科学计算负载，LP-CLIP 用同源伪标签训练探针而无可转移的新失效边界，保留排除。五篇 original v1 各核 DOI 的登记上界、名义公告下界、原始表项、反侧和仅报告处置；未据 DataCite 窄补检宣告 arXiv 整日覆盖。Flash-LLM 的含零 dense tile 和 N:M 执行不是同一 kernel；Ch49 原文已分开压缩／解包／密集乘加与真实跳零。Q-Transformer 的可读项目路径同族，祖先提交不能证明当时可公开取正文。
