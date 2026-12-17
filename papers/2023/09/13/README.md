# Daily Research — 2023-09-13

**规范：** V3
**窗口：** 2023-09-12 ～ 2023-09-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T16:57:20+08:00

## 1. 结论

23 个家族通过独立复核，原 16 项日期不变；从 cs.SD 09-12 榜组可见的 17/24 条中采用七项确版证据。语音与视频材料区分评分词表、域外校准、下游听感、时序画质与情绪表现；不重计早期原件、演示或权重。LaVIT 连续输入与离散监督分开，Hypothesis Search 的 ARC 结果保留人工门槛。无 Books 写入；未恢复的榜页和修订归属分别记录。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 的相邻 pubDate 为 09-06 DevDay 与 09-13 Dublin，无当窗条 | 已检查 | RSS 限域，不外推未入 RSS 的制品 |
| SRC-ANTHROPIC | 实读同期 [Research](https://web.archive.org/web/20230913014243id_/https://www.anthropic.com/research) 与 [总索引](https://web.archive.org/web/20230913014253id_/https://www.anthropic.com/index) 可见日期列表；最新分别为 08-08 Influence Functions、09-07 Claude Pro，未见 09-12 | 已检查 | 只覆盖保存下来的两个官方目录，均为窗后相邻快照；不外推未入目录的制品 |
| SRC-GOOGLE-AI | [Research 月档](https://research.google/blog/2023/09/)逐日核，09-12 仅 Maps IRL（同一方法五月已公开）；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)从 09-19 跨到 09-11，无标日 09-12 条；具名作者稿 MADLAD-400/FIAT 各并入 §3 一次 | 受阻 | 已检查上述两个目录的可见切片；Research Publications 当期历史切片未恢复，具名稿不代替目录 |
| SRC-META-AI | [FAIR 出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24) 09-12 两个可见题名为广告拍卖长期价值、广告 contextual bandit | 已检查 | 按本项目主题排除；仅限带日期目录 |
| SRC-QWEN | [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-09-11T16%3A00%3A00Z&until=2023-09-12T16%3A00%3A00Z) 与 [Qwen-VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-11T16%3A00%3A00Z&until=2023-09-12T16%3A00%3A00Z)分别显示 15、3 条；换算后 12、1 条在窗，补丁已核；HF 四模型可见修订 30/36/50/25 条，当窗无修订 | 已检查 | 限两主分支与四可见模型修订记录 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)及较晚 [DeepSeek-Coder 仓](https://github.com/deepseek-ai/DeepSeek-Coder)定界；官网根路径在 09-11～13 的成功快照索引为空 | 受阻 | 缺当窗带日官方制品、历史技术页或其他可验证原件；空快照不计阴性 |
| SRC-MOONSHOT | [有效默认 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-11T16%3A00%3A00Z&until=2023-09-12T16%3A00%3A00Z) 的 `currentOid=4501715…`、`commitGroups=[]` | 受阻 | 当前 [Kimi Blog](https://platform.kimi.com/blog)与站点仓不能代替当期部署目录 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [ChatGLM2 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-11T16%3A00%3A00Z&until=2023-09-12T16%3A00%3A00Z) ref 有效，唯一行换算为北京 09-11 15:40:36；[现行官方发布说明](https://docs.z.ai/release-notes/new-released)无当期目录 | 受阻 | 项目主线和现行说明不是当窗机构 Research；缺同期技术发布原件 |
| SRC-BYTEDANCE-SEED | [2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)带前端实际 `x-tt-locale: US` 返回 11 条、无续页，标日 09-09 至 10-20 之间无 09-12；type 2 两地区为空 | 受阻 | 缺同期博客日档；AudioLDM 2 v2 按 arXiv 修订单独跟踪 |
| SRC-BAIDU-ERNIE | [有效默认 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-11T16%3A00%3A00Z&until=2023-09-12T16%3A00%3A00Z)与[有效 develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-09-11T16%3A00%3A00Z&until=2023-09-12T16%3A00%3A00Z)当窗均无提交行，develop 无续页 | 受阻 | 同一后期项目的分支切片不代替当时技术博客或发布原件 |
| SRC-XIAOMI-MIMO | [MiMo 作者项目](https://github.com/XiaomiMiMo/MiMo)是 2025 才开始的系列 | 不适用 | 不外推其他小米研究 |
| SRC-MINIMAX | 英文[官方博客](https://www.minimax.io/blog)与中文[官方博客](https://www.minimax.cn/blog)均为现行档，中文可见最早条为 2025-01-15；旧中文路径 09-11～13 无成功快照索引 | 受阻 | 缺 2023 当期作者技术页或快照 |
| SRC-ARXIV | [同期日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[DataCite 登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-09-11T16:00:00Z%20TO%202023-09-12T15:59:59Z%5D&page%5Bsize%5D=1000)两页 1,000+194；[cs.SD/recent 实取回放](https://web.archive.org/web/20230913185622id_/https://arxiv.org/list/cs.SD/recent)同页前 8 条属 09-13，随后 09-12 可见首 17/24，三个具名项已审阅 | 受阻 | cs.SD 当批余 7 条未恢复；此页不是 Replacement。其他目标分类的未恢复部分和 AudioLDM 2 v2 公告不拿登记池或邻日填补 |
| 补检：[Hugging Face Papers](https://huggingface.co/api/daily_papers?date=2023-09-12) | 首屏 11 条，按响应 Link 实取 [p=1](https://huggingface.co/api/daily_papers?date=2023-09-12&p=1) 返回 0 条且无下一页；4 条合并既有家族、3 条用 arXiv v1 与 DOI 共同定日新增，2 条按贡献排除、2 条确定窗外 | 已检查 | 仅此日期 API 返回范围，不以 HF 日期或条数证明 arXiv 覆盖 |

实际边界、版本原字段和排除见[本日发现记录](../_sources/daily-20230913/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [NExT-GPT](https://arxiv.org/abs/2309.05519v1) | 2023-09-12 | 用 LLM 模态信号与跨模态投影控制模态专用扩散解码，将理解和媒体合成分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 从 Specialist Head 到 Typed Unified Generation](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从-specialist-head-到-typed-unified-generation) |
| [LaVIT](https://arxiv.org/abs/2309.04669v1) | 2023-09-12 | 动态选择保留项并聚合视觉语义，生成预训练用连续视觉输入与可变长离散视觉监督；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 连续与离散表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续表示离散表示与混合表示) |
| [SignRound](https://arxiv.org/abs/2309.05516v1) | 2023-09-12 | 用轻量块级签名梯度调节低位落在哪个舍入桶；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 离线权重重建](../../../../books/part-05-inference-system/49-tensorrt-llm.md#离线权重重建是量化的一条条件分支) |
| [SA-Solver](https://arxiv.org/abs/2309.05019v1) | 2023-09-12 | 带可控噪声的扩散 SDE 加多步 Adams 求解，比较低步数质量与采样路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 预测参数化与采样时钟](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先对齐预测参数化再对齐离散事件与采样时钟) |
| [phi-1.5 技术报告](https://arxiv.org/abs/2309.05463v1) | 2023-09-12 | 将 phi-1 的精选与合成数据路线扩到自然语言/common sense 的小模型，对照暴露数据分布和参数规模非等价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27 数据分布](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重) |
| [When Less is More](https://arxiv.org/abs/2309.04564v1) | 2023-09-12 | 同一语料比较 perplexity、误差范数和记忆度筛选，检验数据排序成本是否换到预训练质量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27 数据质量](../../../../books/part-04-training-system/27-data.md#数据质量不能只看-validation-loss) |
| [DePT](https://arxiv.org/abs/2309.05173v1) | 2023-09-12 | 在同级可训练参数预算中把部分长软提示替换为低秩更新，减少必须进入注意力的 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：短软提示与 embedding 更新的替换成本限受测配方，不将其并作线性层 LoRA 或普适 serving 提速 |
| [参数高效 MoE](https://arxiv.org/abs/2309.05444v1) | 2023-09-12 | 以轻量专家替代完整专家，借路由在 PEFT 预算下分配容量，并测未见任务；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE`，[Ch21 专家函数和预算](../../../../books/part-02-model/21-moe.md#专家函数也可改变但输入输出与预算仍须闭合) |
| [MAmmoTH](https://arxiv.org/abs/2309.05653v1) | 2023-09-12 | 在统一数学训练集提供自然语言推导和可执行程序推导，比较混合 supervision；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29 demonstration](../../../../books/part-04-training-system/29-sft.md#demonstration-数据定义了什么) |
| [Hypothesis Search](https://arxiv.org/abs/2309.05660v1) | 2023-09-12 | 用文字抽象假设缩小代码搜索，再执行代码筛掉不一致假设；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING`，[Ch79 规划预算](../../../../books/part-07-agent/79-planning.md#预算是规划状态不是事后统计) |
| [SeaEval](https://arxiv.org/abs/2309.04766v1) | 2023-09-12 | 把语义等价和语言切换的同题一致性作为准确率之外的验收轴；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 保义变体和调用噪声](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分保义变体与普通调用噪声) |
| [Memory Injections](https://arxiv.org/abs/2309.05605v1) | 2023-09-12 | 固定模型，在 attention 输出直接干预由外部给定的中间实体，测试多跳提示的下一 token 概率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：干预位置、幅度随模型和样本变化，尚无可采纳为运行时记忆机制的无 oracle 实验 |
| [Qwen-VL 微调制品](https://github.com/QwenLM/Qwen-VL/commit/ed5195eeaf3ea20dab43dbdcd34fe60f294002c4) | 2023-09-12 | 新增多模态训练制品；全参分支保留视觉池化投影更新，低位 adapter 分支选择实际 GPTQ runtime 与保存路径；1 + 2 + 2 = 5 | 深入完成 | 已有覆盖：`TRAIN-LORA`，[Ch30 低位冻结底座与适配器](../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)；制品边界见 [Ch42 执行身份](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份) |
| [MADLAD-400](https://arxiv.org/abs/2309.04662v1) | 2023-09-12 | 文档级 LangID 与自动过滤后，以逐语种抽样发现误标、文字系统错误和分布偏置，驱动重标、过滤或剔除；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分语种审计案例，不提供可移植的质量阈值或污染保证 |
| [Neurons in Large Language Models](https://arxiv.org/abs/2309.04827v1) | 2023-09-12 | 用大样本二值激活观测定位 OPT 不同层的 ReLU 非激活差异，给统计稀疏与执行稀疏的分离提供反侧；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-FFN`，[Ch16 条件 gate 与可执行稀疏](../../../../books/part-02-model/16-feed-forward-mlp.md#从条件-gate-到可执行稀疏) |
| [FIAT](https://arxiv.org/abs/2309.04663v1) | 2023-09-12 | 小模型微调后仍消费大模型当次生成的文本条件，与去除特定训练条件的分支和纯蒸馏分别对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分支收益随任务和模型大小变化，未证明同一端到端预算优于离线蒸馏 |
| [SlideSpeech](https://arxiv.org/abs/2309.05396v1) | 2023-09-12 | 确版区分解码的提示词预算与三种评分词集，揭示按音频基线错误选词会改变 B-WER 分母；2 + 1 + 2 = 5 | 标准完成 | 仅报告：本语料的诊断分母；[Ch23 跨模态侧信息](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#方向性压缩先声明谁依赖谁)已覆盖 OCR、词匹配与分域验收 |
| [TPoS](https://arxiv.org/abs/2309.04509v1) | 2023-09-12 | 量化既有演示中时序音频调制的同系统消融，并区分视频 FVD 与经类别文本桥接的视听一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Landscape 的局部证据；[Ch24 条件与目标身份](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#恢复与编辑先要区分目标身份)不缺另一套通用控制机制 |
| [LeBenchmark 2.0](https://arxiv.org/abs/2309.05472v1) | 2023-09-12 | 在已存在的法语 SSL 系列上增加规模、训练账和分任务消费的证据；更多数据未令同参数 ASR 切片单调改善；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预训练分布和预算同时变化；[Ch27 数据分布](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)已覆盖决策，不增配方结论 |
| [FEABASE v1](https://arxiv.org/html/2309.05287v1) | 2023-09-12 | 音源分离中，空间线索可压过仍有用的音色；弱化易线索后再加权训练，比较两个受控切片的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` Ch28；保留回归任务中的捷径反证，不把分离数据制备写成通用训练策略。 |
| [EAT v1](https://arxiv.org/html/2309.04946v1) | 2023-09-12 | 分开验收冻住底座后的情绪适配与音画同步；在同一模块序列里，画质改善不保证情绪指标改善；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；只计确版消融，不重计早期演示和制品。 |
| [SSWP 韵律标注 v1](https://arxiv.org/pdf/2309.05423v1) | 2023-09-12 | 把词后标点与对应语音后的停顿保留在对比单元中，再分别验收边界标注和消费标注的 TTS；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；保留边界粒度与消费者的人评差额，不选通用分词或标注器。 |
| [合成语音检测与校准 v1](https://arxiv.org/pdf/2309.05384v1) | 2023-09-12 | 冻结同一语音表示后换分类头，域内辨别力相近但域外错误率和校准明显分化，须单验拒判覆盖；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 排序、校准与放行](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)；只保防御性评价。 |

## 4. 证据与知识整合

### [NExT-GPT](https://arxiv.org/abs/2309.05519v1)

[v1 §§3–6](https://arxiv.org/html/2309.05519v1#S3)：输入 projector 用媒体-描述对把已冻结 encoder 的表示交给 Vicuna；LLM 输出文本和模态信号，输出 projector 用生成器原有的文本条件空间对齐，才由图像、音频和视频专用扩散模型合成。MosIT 加的是模式切换监督，不能把各生成器继承的能力都归给 LLM。“约 1%”是作者所述可更新参数口径，不是算力、延迟或显存只用 1%；§6 的分模态评测和示例也不是同一难度下的路由隔离实验。对应 Ch24 的 specialist head 一侧，不是把媒体离散码写入同一自回归序列；[Ch23 理解到生成的接口](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#把理解表示交给生成消费者)也要求分别验收表示和生成消费者。

### [LaVIT](https://arxiv.org/abs/2309.04669v1)

[v1 §3、Fig.2、§4.3/T3](https://arxiv.org/html/2309.04669v1#S4.SS3)：冻结 CLIP ViT-L/14，selector 保留 patch，merger 将弃选 patch 的语义聚合到保留项。生成预训练把连续 merger 输出作为视觉输入，量化得到的可变长离散 ID 则用作视觉 next-token 监督；两者不是同一个接口。T3(a) 把输入也量化时，Flickr、VQAv2、OKVQA 分别从 72.7、56.4、46.2 降到 70.3、53.0、44.8；冻结 LLM 是另一条消融。消融只用部分预训练数据，测零样本理解，不推线上吞吐或视觉信息无损。Ch23 已分开表示、码本与消费者，不增书。

### [SignRound](https://arxiv.org/abs/2309.05516v1)

[v1 §§3–4/T1–2、App.A](https://arxiv.org/html/2309.05516v1#S3)：优化块级输出重建，signed gradient 改变落到相邻量化桶的选择，不重设部署端算子；只量化 Transformer 块的线性层，勿写成全模型 W3/W4。作者报告 39 个设置中 37 胜 RTN、30 胜 GPTQ；GPTQ 对照未开 act-order，大模型困惑度也有不占优切片。与 AWQ 的跨报告比较不匹配校准数据，不用于方法胜负。Ch49 已将离线联合选 rounding 与运行时格式/本地质量验收分开。

### [SA-Solver](https://arxiv.org/abs/2309.05019v1)

[v1 §§4–6、Algo.1、T1–2](https://arxiv.org/html/2309.05019v1#S4)：用 τ(t) 控方差，多步缓冲复用网络评估；τ=0 的特例回到相应的 ODE predictor/corrector，随机强收敛式仍有随 τ 和步长变化的项。T1 固定 ImageNet-256 latent checkpoint 对比 data/noise 参数化；T2 则使用 CIFAR-10 的 EDM VE checkpoint 对比 predictor 阶与 corrector，不能相互拼成同模型消融。以同 NFE/FID 的少步切片作证，不折算 wall-clock，不推随机 solver 总优；Ch24 已分开参数化、噪声与采样时间。

### [phi-1.5 技术报告](https://arxiv.org/abs/2309.05463v1)

[v1 §§2–4](https://arxiv.org/html/2309.05463v1#S2)：1.3B 模型、150B 训练 token；作者给主配方约 80% 新合成语言数据、20% phi-1 数据，又给 filtered-web-only 与 web/code/synthetic 混合两条支线。它们同时改变数据来源、风格和构成，不是单因子干预或无污染保证。HF 提交列表实读两页；[09-10](https://huggingface.co/api/models/microsoft/phi-1_5/tree/16982066f0b1b2ee4ffe5d895e348c31477ee1db)与[09-11 UTC](https://huggingface.co/api/models/microsoft/phi-1_5/tree/d655135ca1783378b889f3b52d5281c2119e85ed)固定树含不同 LFS 权重对象，[北京 09-12 的 Transformers #26110](https://github.com/huggingface/transformers/issues/26110)现存正文指向模型仓。提交内文件存在、卡片活动和公开提及均不能把某个权重对象确认为首公开制品。此处只计技术报告，不另记权重发布。Ch27 已把语料配方看作训练分布与优化权重，不将该比例扩作配方常数。

### [When Less is More](https://arxiv.org/abs/2309.04564v1)

[v1 §§2–4](https://arxiv.org/html/2309.04564v1#S2)：等上下文长序列在训练前一次打分，分别保留分布低/中/高段和 10/30/50/70%，有随机筛及原数据对照。保难易不是一条全局规则：不同 scorer 和参考模型改变排序，保留 50% 的若干点及 1.5B 扩展仍限其语料和评估。perplexity 在这组对比胜更贵的 EL2N/记忆度，不证明任何语料裁成一半更优；参考模型训练、打分和持出功能验收都要计。Ch27 已禁止只凭 validation loss 判断整体数据质量。

### [DePT](https://arxiv.org/abs/2309.05173v1)

[v1 §2.2 Eq.2–3、§3.1、§3.3/Fig.3–4](https://arxiv.org/pdf/2309.05173v1)：短提示仍占 token；低秩乘积按输入位置加到冻结词 embedding 的读值，不更新全词表，也不是线性层 LoRA。§3.1 的 T5-Base 例是 100 个虚拟 token 的 vanilla PT，对 40 个虚拟 token 加 rank 45（最大输入长度 256），两边各 76,800 个可训练参数，不是计算配平。Fig.4 另以单张 RTX 3090 的 GLUE 平均评估样本/秒计，T5-Large 的 20-token 配置为 24.8 对 21.0（作者报 18.1%），不是该 T5-Base 例，也不是并发服务延迟。[Ch30 Prompt 与虚拟 K/V](../../../../books/part-04-training-system/30-lora.md#prompt像素输入与虚拟-kv)已有输入提示的序列成本；留作案例，不增加书稿。

### [参数高效 MoE](https://arxiv.org/abs/2309.05444v1)

[v1 §2、T1 与 held-out 设置](https://arxiv.org/html/2309.05444v1#S2)：用 IA³ 向量或小 LoRA 作 experts，先按路由权重合成线性 expert 再应用变换；它不等于完整 FFN expert 的 dispatch。T5-3B 表同时给原 T0 和更强的复现 T0，后者平均 60.06 而非 51.91；比较 MoV/MoLoRA 宜用复现版本和同参数 PEFT、并保留 8 个未见数据集的范围。“更新少”不代表少驻留、少算或路由免费。Ch21 已要求变专家函数时同时验收任务和预算。

### [MAmmoTH](https://arxiv.org/abs/2309.05653v1)

[v1 §2.2/T1、§3.4](https://arxiv.org/pdf/2309.05653v1)：MathInstruct 来自 13 个数学数据源，共约 26 万条指令-回答；其中 6 个来源的新整理对象是推理过程，不是 6 批从零新造的问题。CoT 与 PoT 有不同可验证信号。论文分 in-domain（含 GSM8K/MATH）和 out-of-domain，再对数据子集及推理格式消融；程序推理解码把运行器引入比较，不能把混合路径分数全部记到 SFT 配方，也不能由覆盖更多题型推出同数据量的格式因果。Ch29 已把 demonstration 的监督能力与执行消费者分开。

### [Hypothesis Search](https://arxiv.org/abs/2309.05660v1)

[v1 §3.2.1/T1、§3.4](https://arxiv.org/html/2309.05660v1#S3.SS2.SSS1)：GPT-4 直接、直接候选程序、先摘要假设再生成程序在 40 道 ARC 训练题子样本分别为 12.5%、17.5%、27.5%。第三支的 27.5% 是 11/40；只有人工确认含正确假设的 21 题进入程序生成，其余 19 题计错。37.5%（15/40）则是由人工主动从候选中选择假设的分支，不能与前者混作同一种人工介入。另在 SyGuS 相同 8 个候选预算下，直接程序 94.3%、语言引导 93.2%，并非多一步必有收益。已知样例执行可筛不一致，不证明新输入正确；Ch79 已分开可验证候选与搜索预算。

### [SeaEval](https://arxiv.org/abs/2309.04766v1)

[v1 §3、T1/T3 与 AC3](https://arxiv.org/html/2309.04766v1#S3)：Cross-MMLU/Cross-LogiQA 对英、中、印尼语编组，consistency 统计三语答项相同，无论是否答对；AC3 用一致性和准确率的调和均值，不能用一致错误换安全或知识证明。另有文化题和重述偏差，不能当逐题翻译不变量，也不把选项/多数标签效应归为语言本身。Ch66 的保义变体段已要求先检验变体是否保义，再分别统计稳定性与正确性。

### [Memory Injections](https://arxiv.org/abs/2309.05605v1)

[v1 §4.2–5、图 3–5、表 2](https://arxiv.org/html/2309.05605v1)：用已知中间实体词的 embedding 构造注入向量，在 GPT-2 指定层的 attention 输出上按幅度叠加，不改权重。人工或模板构造的单跳/多跳配对使真实中间实体已知；比较不干预及非针对性单词干预时，针对性注入能提高预期下一 token 的相对概率。表 2 按模型与数据集取有利层/幅度，且排除离群值；弱基线上的概率相对提升不等于自由生成正确率，外部实体选择、错注入风险和部署开销未验。

### [Qwen-VL 微调制品](https://github.com/QwenLM/Qwen-VL/commit/ed5195eeaf3ea20dab43dbdcd34fe60f294002c4)

[固定补丁](https://github.com/QwenLM/Qwen-VL/commit/ed5195eeaf3ea20dab43dbdcd34fe60f294002c4.patch)的 `finetune.py` 只有非 LoRA 且 `fix_vit` 时冻结 visual 再解冻 `attn_pool`；LoRA+QLoRA 才加载 4-bit GPTQ 并禁用 ExLlama。保存先判 ZeRO-3 consolidated、否则 PEFT state 或全模型 state，并由 rank/should_save 控制；不能把 README 的只存 adapter 或不兼容提示当全部分支的实测。不运行训练。Ch30 已分别建模适配器和低位冻结底座；本提交的 GPTQ 格式不是 Ch30 的 NF4 参考配方。[Ch42 执行身份](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份)要求加载时共同验证。

### [MADLAD-400](https://arxiv.org/abs/2309.04662v1)

[v1 §§2.3–2.6/T2–3、§4](https://arxiv.org/html/2309.04662v1#S2.SS4)：文档标签与句级异常信号分开；自动清理后按语种抽看 20 份文档，按误标、集中噪声、来源偏置或文字系统问题分别处理。作者报告初始 498 种最终保留 419 种（T3 的「建议移除 77」不是最终剔除数），noisy/clean 分区为 5.0T/2.8T tokens。作者不通晓多数语种，部分带噪分区仍保留；这些小样本不证明清洗后的纯度，§4 的机器翻译结果也非同预算 clean/noisy 单因子实验。对照 [Ch27 quality filtering](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)，只保实证案例，不把筛选阈值写成通则。

### [Neurons in Large Language Models](https://arxiv.org/abs/2309.04827v1)

[v1 §§2–3/Fig.1](https://arxiv.org/html/2309.04827v1#S3)：以 OPT 125M–66B 的 FFN ReLU 输出是否为零为观测量，统计从未激活时用逾 20M 多域 tokens（不是其他分析用的约 5M）；66B 某些早层逾 70% 从未激活，后层反侧接近全激活。逐层搬上单 GPU 是测量手段，不是整模型已能单卡服务。零比例受观测人口和层位限制，既不能据此安全删除通道，也不能证明 dense kernel 自动跳算；Ch16 已把统计支持集、可执行的提前选路和回归预算分开。

### [FIAT](https://arxiv.org/abs/2309.04663v1)

[v1 §2.3/Alg.1–2、§4/T3](https://arxiv.org/html/2309.04663v1#S2.SS3)：冻结大 PaLM 2 提供文本条件；小 Flan-PaLM 2 在训练时学习怎样消费这些条件，推理时仍需大模型先生成当次文本，不是只在训练付教师费的蒸馏。T3 的 XS+L 在 Xtreme-Up Indic 为 73.6 vs 去掉 CoT-augmented tuning 的 70.7 F1，S+L 的 Full 切片却由 79.3 升至 79.8；后续消融逐级叠加移除，不是各自独立效应。比较必须同时计两段推理和训练；实验不证明无教师部署、普遍提分或等预算胜出。[Ch29 条件接口](../../../../books/part-04-training-system/29-sft.md#训练与-serving-的接口一致性)已容纳训练与推理条件要对应的原则，本案仅报告。

### [SlideSpeech](https://arxiv.org/abs/2309.05396v1)

[v1 §§2、4.1–4.2、5.2/T2](https://arxiv.org/pdf/2309.05396v1)：从对齐的演示画面取 OCR 词作上下文提示；有提示的推理分支用 50 个关键词，评分另用 OCR、R1 或 Keyword 三种词集。R1 只选幻灯片上出现但原音频基线未正确识别的词，所以这条基线在 R1 上的 100% B-WER 和零召回不是独立测出的总体难度。跨系统比较须锁定同一词集，并同时读非偏置词和整体 WER。固定旧站已给 S95-test 的结果：同组 w/oK→wK 在 Keyword 口径 B-WER 28.50→21.98，整体 WER 22.42→21.93；不把旧表再作新成绩，只计确版新增的分母定义。该结果不证明 OCR 无噪、在线可得同样提示或跨域普适。Ch23 已覆盖 OCR 侧信息及其错配成本，体现在本报告即可。

### [TPoS](https://arxiv.org/abs/2309.04509v1)

[v1 §§3.2–4/T2、Figs.8–11](https://arxiv.org/pdf/2309.04509v1)：将局部音频特征经时序模块调制预训练视觉扩散模型，另用音频引导项并结合潜变量插值；模块和演示已见七月固定项目页。本窗只计确版量化的差额：Landscape 的 no-TAM→TAM 对照中 FVD 483.76→421.23，音频与图像的 CLIP 分数 0.1342→0.1964。FVD 特征模型在 Landscape 上微调；视听相似度经类别文本桥接，不是逐帧同步真值。Fig.9 去掉音频引导同时改变起始步，不能单归因到引导项；插值仍逐帧运行扩散，评测的 20 fps 不是实时生成实测。Ch24 已区分目标、条件和采样边界，保留局部消融即可。

### [LeBenchmark 2.0](https://arxiv.org/abs/2309.05472v1)

[v1 §§3–5/T2–3、T5](https://arxiv.org/pdf/2309.05472v1)：已有 2021 法语 SSL 基准和窗前权重，本窗只计扩展实验。T3 的 7K-large 与 14K-large 均为 330M，在微调 ASR 中 Common Voice test WER 分别 9.39/9.83，ETAPE test 23.46/26.03；T2 对应 7,739→14,000 小时、50 万→100 万次更新及约 13,500→28,800 V100 GPU 小时，不是同数据构成或同训练预算。T5 则是另一种消费者：冻结表征的法语到葡语语音翻译 test 为 10.98→10.11 BLEU（越高越好），不能和微调 ASR 合成总胜负。不据此断言规模有负因果或差别显著；Ch27 已要求共同追踪配方、预算和任务分布，本案仅报告。

原候选 [Mask-CTC Encoder Pre-training v1](https://arxiv.org/html/2309.04654v1)保留 **2023-09-12** 的 arXiv 归属及[去重依据](../_sources/daily-20230913/DISCOVERY.md#mask-ctc-早会同证核对)；相同会议材料不作为本窗新增，不计分、不入 Books。

### [FEABASE v1](https://arxiv.org/html/2309.05287v1)

§§2.3、3.1–3.2、4.2–4.3／Tables 1–2、Figs. 2、5：合成双声道分离用空间或音色各自可辨的切片测捷径。Table 1 同为 5,000 条训练样本，混合训练集在仅靠音色的测试切片得 0.16 dB SI-SDRi，只用困难切片训练得 11.32 dB，却在全切片从 19.74 降到 10.52 dB。FEABASE 用受限数据学习弱化空间线索，生成补样后再与原样本加权训练。Fig. 5 的调参曲线上，音色切片的最高值为 10.65 dB，对比只重加权的 7.14 dB；不是在同一空间分数或等训练成本下的差，偏重空间的工作点也不普遍占优。补样器训练、样本制备和权重搜索另计；只用该回归反证说明整体均值会遮蔽弱线索，不从合成混音外推真实房间或通用表示收益。

### [EAT v1](https://arxiv.org/html/2309.04946v1)

§3.2、§§4.3–4.6／Tables 4–5、Fig. 6：情绪适配在原底座边上分开提供深层情绪提示、形变与局部适配；附加参数为作者底座的 6.85%，不是总显存、训练成本或部署耗时。MEAD 上单加深提示时，相对无提示情绪分类读数 25→84，SyncNet 8.12→7.83；表 5 加齐形变与适配后，相对仅深提示 PSNR 21.23→21.79，但情绪分类 84→67。SyncNet 只在中性说话画面上训练，不能用它代情绪人口的唇同步人评；也不能用画质代情绪是否达成。早期项目树已展示方案与示例，本窗只保确版消融，不推任意人物、音轨或场景可迁移。

### [SSWP 韵律标注 v1](https://arxiv.org/pdf/2309.05423v1)

§§2.2–2.3、3.1、4.2–4.3／Tables 4–5：在 LibriSpeech 词级对齐中，文本端保留紧随其后的标点、语音端保留紧随其后的静音（有则保留），将成对表示用于对比预训，再用带人工边界标注的专有英语语料微调两端编码器与序列分类器；停顿和标点是支持信号，不是 gold 边界。表 4 中等资源、未见说话者的 PW F1 为 0.66，去掉该对比预训而保留 BERT 初始化为 0.58；低资源已见说话者的 PPH F1 则为 0.91 对 0.92。表 5 换整个标注器后的独立 LJSpeech TTS 听评为 3.99 ± 0.09 对 4.06 ± 0.10（10 人、每系统 20 句，95% 区间），不是对比预训单独带来的 MOS 改善。对齐、自动补标点、人工标签与下游 TTS 训练均计费，不能用边界 F1 批准跨语种或听感全胜。

### [合成语音检测与校准 v1](https://arxiv.org/pdf/2309.05384v1)

§§2、4.1–4.3／Table 1、Fig. 2：固定冻结的 wav2vec 2.0 XLS-R 2B 表示，比域内辨别、域外校准与拒判取舍。逻辑回归与 MLP 在 ASVspoof'19 的 EER 为 0.6% 与 0.8%，MLP 的域内 ECE 还更低（0.5% 对 1.8%）；在 In-the-Wild，EER/ECE 却由逻辑回归的 7.9%/16.1% 升到 MLP 的 13.2%/39.1%。Fig. 2 同时报告保留率及保留人口的准确率；这不是既定工作点的目标域放行证明。小分类头不免 2B 编码器与整段音频处理开销，域外有效性也不能由某个 ECE 推至其他人口、阈值或来源认证；不提供规避方式。Ch66 已明确排序、概率校准、目标人口风险与处理覆盖各自验收，不加检测器默认配置。

## 5. 缺口与下一步

- 本窗终态保留项：[AudioLDM 2 v2](../_sources/daily-20230913/DISCOVERY.md#次轮精确停点)与 [Maps IRL v3](https://arxiv.org/pdf/2305.11290v3)各缺绑定具体版本的当窗公开证据；Maps 博文只链根 ID，不足以证该修订内容当时公开。只有恢复带版本的 09-12 修订榜、当期邮件或带日作者原件才定点重开这两项。不用于正面证据、不进入 Books、不支持无遗漏断言。
- 本窗终态保留项：cs.SD 09-12 当批不可见的 7 条需同一分组续页或可对日期和身份的完整快照；`recent` 不代 Replacement。其余分类榜及机构历史目录仅保 §2 的可见边界，取得同期官方目录、可验证历史快照或具名作者原件时，只重开对应来源。不给正面证据、Books 或无遗漏结论；混元按授权暂停。

## 6. 复核

复核者：Hegel（原 16 项），Codex（作者修改及两批共七项的实际正文），Euler（可见切片独立补检、两项去重与修订缺件）；各自不复签自己撰写的证据。

结论：通过

- 首批重点准入未见需撤项：NExT-GPT 的信号到专用解码器、SignRound 的块级舍入与受限 GPTQ 对照、phi-1.5 的配方比较、Memory Injections 的已知中间实体干预，以及 Qwen-VL 的训练制品都是不同的局部增量。核对了对应 v1 或固定提交；没有运行制品。补检 Google Research 月档当前可见 09-12 条目仅 Maps IRL，不把月档或可读相邻榜当全源。
- 复核实际改文：LaVIT 将连续输入、离散监督与量化对照分开；Hypothesis Search 的 27.5% 仍按 40 题但有 21 题人审门槛，不与主动选假设分支混算。MAmmoTH 的 13 源与约 26 万条、DePT 的 76,800 参数对照和另做评估算速均核确版；没有从数据量、参数配平或榜分外推执行成本。
- 新七项逐项核：SlideSpeech 的 R1 定义、TPoS 的同系统 TAM、LeBenchmark 的资源与下游，及 FEABASE 的困难切片反退、EAT 的画质与情绪反向、SSWP 的标注和听感分账、检测的域外 EER/ECE。早会 Mask-CTC 和 Co-speech gesture 既有证据不重计。可见语音切片剩余八条的分层取样包括 Foley、EDAC、U-FFIA；均不提升为通用机制。§2 的 17/24、机构边界及定点修订缺件仍保留，不称全量覆盖。V3 结构校验通过。
