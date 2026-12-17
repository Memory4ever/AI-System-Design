# Daily Research — 2023-08-25

**规范：** V3
**窗口：** 2023-08-24 ～ 2023-08-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:43:29+08:00

## 1. 结论

14 个家族通过独立复核。Code Llama 只采用当窗首方披露，FIM 的基础机制归 2022 年原件，Ch28 改动已写后验收。llama.cpp 的 Q8_0 Metal、Falcon 与词表投影导入分别核确版，不混成新量化规范。新增材料保留采样器反退、伪标过滤、语言消融、多跳预算与分群指标反例；VisCPM 不重计 7 月发布。Qwen-VL 不迁日。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 个 pubDate 转北京；[与 Scale 合作公告](https://openai.com/index/openai-partners-with-scale-to-provide-support-for-enterprises-fine-tuning-models/)落窗，未披露新增训练方法或控制对照 | 已检查 | 限带日期的 RSS 与这份首方公告 |
| SRC-ANTHROPIC | [Research 升序](https://www.anthropic.com/research?sort=oldest)实提取首批 24 条及加载后新增 24 条；08-08 两条影响函数研究之后首条为 10-04 评测研究，夹窗无 08-24 条目。[新闻切片](https://www.anthropic.com/news?subjects=alignment)另有窗外 [08-15 SKT](https://www.anthropic.com/news/skt-partnership-announcement) | 已检查 | 仅签可恢复的带日研究目录及所查新闻切片，不作全站撤下内容的无遗漏声明 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/08/)与[末页](https://research.google/blog/2023/08/?page=2)、[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)；[Teaching language models to reason algorithmically](https://research.google/blog/teaching-language-models-to-reason-algorithmically/)确在 08-24，但指向较早 [2211.09066](https://arxiv.org/abs/2211.09066)；同日另有量子非主线内容。Research Publications 同期精确 CDX 无捕获 | 受阻 | 博客和所读出版切片已筛；完整研究日档未恢复，凭同期目录快照或具名原件重开，不把博客当全档 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)；[Code Llama 发布](https://ai.meta.com/blog/code-llama-large-language-model-coding/)和[技术报告](https://ai.meta.com/research/publications/code-llama-open-foundation-models-for-code/)同日；网页后来增加的 70B 不在本窗 | 已检查 | 限实际返回的日期切片；再版若出现实质变化须定点重开 |
| SRC-QWEN | [主分支日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-23T16%3A00%3A00Z&until=2023-08-24T16%3A00%3A00Z)显示 5 条、窗内 3 条；[#235](https://github.com/QwenLM/Qwen/pull/235.patch)让 Web Demo 选择现成 AutoGPTQ checkpoint；其余是项目链接及文档。Qwen-VL 仓作者记 08-22，本窗不列早稿首发 | 已检查 | 主线和已见发布路径，不代替全组织档 |
| SRC-DEEPSEEK | [组织早期仓库接口](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=5) 403；[DeepSeek-Coder main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-08-23T16%3A00%3A00Z&until=2023-08-24T16%3A00%3A00Z)有效 ref、窗内空、无续页；官网同期精确 CDX 无捕获 | 受阻 | 只闭合该仓分支；同期官网、组织日档或具名正式制品可定点重开 |
| SRC-MOONSHOT | [早期网站仓 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-23T16%3A00%3A00Z&until=2023-08-24T16%3A00%3A00Z)有效 ref、窗内空、无续页；组织 REST 403，早期站与平台博客同期精确 CDX 无捕获 | 受阻 | 提交档不代替部署及研究博客；待同期部署/博客快照或具名发布 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)可访问、同期精确 CDX 无捕获；[ChatGLM2 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-23T16%3A00%3A00Z&until=2023-08-24T16%3A00%3A00Z)有效 ref、窗内空、无续页 | 受阻 | 现行页面和单仓分支不代替历史研究档；凭同窗目录快照或具名发布原件重开 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11/11、无续页，窗跨 06-13 PolyVoice 与 08-28 MagicEdit 之间 | 受阻 | 同期技术博客未恢复；不能从目前论文档推断无发布 |
| SRC-BAIDU-ERNIE | [千帆变更记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)仅作平台补检；[默认分支 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-08-23T16%3A00%3A00Z&until=2023-08-24T16%3A00%3A00Z)有效 ref、窗内空、无续页；技术博客同期精确 CDX 无捕获 | 受阻 | 缺技术博客快照或作者同期具名原件，不由平台日志或分支推出机构零命中 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [现行英文博客](https://www.minimax.io/blog)可读、同期精确 CDX 无捕获；[Agent 技术博客](https://agent.minimax.io/docs/techblog)也可读，但所取带日记录为 2026 年 | 受阻 | 当前页面不覆盖本窗；凭 2023-08-24 博客切片或具名研究原件重开 |
| SRC-ARXIV | [同期 CS recent](https://web.archive.org/web/20230825111637id_/https://arxiv.org/list/cs/recent)页可见 08-24 的边界（偏移 324 至 662，339 条），正文只展示 08-25 首 25 条；08-24 的精确分页回放 404、CDX 空。同期 new、RSS 实为下一批。十二分类三组 DataCite 23、17、4 条各一页，去重 38；本轮三项取得 exact v1 与 DOI 登记 | 受阻 | 具名题摘与原榜缺段分开。New/Cross/Replacement 窗内正文未恢复，凭同期原榜、邮件或具名替换记录重开相应部分；不以 339 或 38 代已筛数量 |
| SRC-LLAMA-CPP | [主线日切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-23T16%3A00%3A00Z&until=2023-08-24T16%3A00%3A00Z)显示 28 项、窗内 11 项；已核 #2717/#2756/#2763/#2768 实际补丁及 #2750/#2685/#2732 分项；#2717 固定发行 SHA 与时间另验 | 已检查 | 确版支持分后端判断，不签使用、安装或数值回归 |

[发现和本日恢复记录](../_sources/daily-20230825/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Code Llama 2023 首发](https://ai.meta.com/research/publications/code-llama-open-foundation-models-for-code/) | 2023-08-24 | 在同家族中区分 fill-in-the-middle、续训上下文和指令版本，改变产物/评价验收粒度；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING`，[Ch28 目标扩展与训练计算路径](../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径)；2022 年原件支持因果 FIM 分解，Code Llama 只作采用例；已独立写后复核 |
| [Diffusion Language Models v1](https://arxiv.org/abs/2308.12219v1) | 2023-08-24 | 将预训练 masked LM 适配为扩散语言模型再做任务/指令微调，是非自回归语言建模的另一条训练与生成路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 masked generation](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#masked-generation未知位置与已知位置)和 Ch29 的 corruption / loss mask 已承接 |
| [Aligning Language Models with Offline Learning from Human Feedback v1](https://arxiv.org/abs/2308.12050v1) | 2023-08-24 | 预生成样本可让训练不必在线 rollout，但同时把覆盖与策略更新约束移至历史样本，改变对齐系统循环；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF`，[Ch31 Policy 实际访问的状态](../../../../books/part-04-training-system/31-rlhf.md#监督也要覆盖-policy-实际访问的状态)覆盖静态样本支持与 rollout 成本边界 |
| [llama.cpp #2763：Metal 承接 Q8_0](https://github.com/ggml-org/llama.cpp/commit/d67777c20.patch) | 2023-08-24 | 区分模型产物可读和后端实际具有量化执行路径，增补 Metal 的取行与矩阵乘法 dispatch；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 低比特表示和 Kernel](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)；非作者已核静态补丁，不签时延 |
| [EVE v1](https://arxiv.org/pdf/2308.11971v1) | 2023-08-24 | 在跨模态预训中分别改变可见信号与按层路由，验证哪些变量需要成对控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23/28 已分可见域与训练目标，局部消融不足以指定通用联合配方。 |
| [Maintaining Plasticity via Regenerative Regularization v1](https://arxiv.org/html/2308.11958v1) | 2023-08-24 | 持续学习时把参数约束到固定初始化而不是零或每步随机重采锚，以适应性而非只当前损失验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch28 已区分初始化与持续训练选择，简单非平稳任务不足以形成 LLM 配方。 |
| [InstructionGPT-4 v1](https://arxiv.org/html/2308.12067v1) | 2023-08-24 | 用比例分层和代理评分选择同预算视觉指令样本，衡量代表性和标签质量的边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27 与 Ch29 已分数据选择和监督，不能由该表推通用样本数。 |
| [LAMP v1](https://arxiv.org/html/2308.12270v1) | 2023-08-24 | 把冻结 VLM 的噪声分数用于探索预训而不是最终任务奖励，对照从头与无语义探索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26/31 的控制与奖励证据仍独立验收。 |
| [Adaptive Momentum Sampler v1](https://arxiv.org/html/2308.11941v1) | 2023-08-24 | 不重训去噪器，给逆采样更新引入跨步动量和逐坐标二阶缩放；同采样步预算并不总有收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 目标、条件与数值修正](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)已分 solver、历史状态与求值预算；不以该图像对照推荐通用默认值 |
| [FlexKBQA v1](https://arxiv.org/html/2308.12060v1) | 2023-08-24 | 从可执行程序反向合成问题，再对真实无标注问题的伪程序做执行与语义过滤；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-SFT`，[Ch29 执行反馈与恢复监督](../../../../books/part-04-training-system/29-sft.md#恢复训练可看见失败历史但不模仿失败动作)和 [Ch76 检查器分责](../../../../books/part-07-agent/76-rag.md#checker-reward-不能同时充当训练信号和独立证据)已分过滤与独立验收；KBQA 切片不推出一般训练配方 |
| [VisCPM 论文 v1](https://arxiv.org/html/2308.12038v1) | 2023-08-24 | 仅计论文新增的分阶段语言消融：英语图文对齐、目标语输出监督、加中文配对的数据质量分别验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION`，[Ch23 文字锚与跨语映射](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#文字-anchor跨语映射与尺度)已要求分语言、模态与输出验收；不重记 7 月制品或给英文单语配对立默认 |
| [Knowledge Graph Prompting for Multi-Document QA v1](https://arxiv.org/html/2308.11730v1) | 2023-08-24 | 段落关系限定下一跳；初始召回与追踪深度争用固定的段落数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76 多跳依赖、剪枝与原文支持](../../../../books/part-07-agent/76-rag.md#多跳计划必须保留依赖被剪分支与原文支持)；图边不证实事实 |
| [Compressed Models Decompress Race Biases v1](https://arxiv.org/html/2308.11840v1) | 2023-08-24 | 同架构的量化配方可改变分群表现，平均准确率和组间误差比的方向可能不一致；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 人口与行为维度重验](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义) |
| [Towards CausalGPT v1](https://arxiv.org/html/2308.11914v1) | 2023-08-24 | 把候选生成与评审分角色，以替代答法的合理性作排序信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`AGENT-REFLECTION` Ch80；提示角色比较不是外部因果证据，未证等推理预算 |

## 4. 证据与知识整合

### [Code Llama 2023 首发](https://ai.meta.com/research/publications/code-llama-open-foundation-models-for-code/)

[当窗作者研究页](https://web.archive.org/web/20230824152447id_/https://ai.meta.com/research/publications/code-llama-open-foundation-models-for-code/)及 [Meta Newsroom](https://about.fb.com/news/2023/08/code-llama-ai-for-coding/) 均列 7B、13B、34B 三种规模，当窗公开说明中的填充只明确覆盖 7B/13B 普通版和 Instruct。16K 是该系列长上下文训练配置，作者所称可在至多约 100K 的输入上看到改善不等测试通过所有长度、任务或服务 SLO。随后上传的 [arXiv v1 §3.2–3.3](https://arxiv.org/html/2308.12950v1#S3)仅作后续版本核查：FIM 后短代码基准可退，长上下文对照的非 LCFT 基线截至 4K，部分测试数据还在训练语料中；不把未证同日可得的这些表算作首发新增，也不混入后来的 70B。[Ch28](../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径)已经以 [2022 年原始工作 §3](https://arxiv.org/html/2207.14255v1#S3)为机制来源补入重排、因果概率与 packing 限制；独立写后只签这一差额，不以发布规格改写 Ch22 的有效上下文。

Books PRE：Ch28「目标扩展与训练计算路径」已按可见条件和预测位置分责，也涵盖双向遮蔽，但尚未明确因果 LM 可通过变换可见次序给中段目标同时呈现前缀和后缀，仍按因果顺序生成缺段；不能将此分支与双向去噪合并。若采用，分验中段补全与普通续写；以可核的后续 v1 为机制证据而非倒填首发。待 Books owner 确认，不写书。

### [Diffusion Language Models v1](https://arxiv.org/abs/2308.12219v1)

[v1 §3.1–3.2](https://arxiv.org/html/2308.12219v1#S3)区分固定掩码率的编码器预训练与从全遮蔽逐步恢复回复的生成过程。作者让训练只在回答部分按多档噪声做扩散监督；推理另预测目标长度，重复解码，不是把现成 MLM 不经适配直接当生成器。[§4.2 表 1](https://arxiv.org/html/2308.12219v1#S4.SS2)的翻译与摘要用 50 步采样，有相同 XLM-R 结构的随机初始对照；不同 AR 系统并未对齐预训练预算、可见输入与推理时延。采用掩码目标与生成状态的连接，不由多项任务可跑证明更便宜或更通用。[Ch24 masked generation](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#masked-generation未知位置与已知位置)负责生成状态；[Ch29](../../../../books/part-04-training-system/29-sft.md)明确 loss mask 控制监督位置，不能替代输入破坏策略。

### [Aligning Language Models with Offline Learning from Human Feedback v1](https://arxiv.org/abs/2308.12050v1)

[v1 的 Offline RLHF 与 Mixed Alignment Datasets](https://arxiv.org/html/2308.12050v1)用约 100K 固定样本：约三分之一是 SFT 模型贪心生成，其余取自 SFT 或奖励训练数据后再用 RM 打分。过滤 MLE、奖励加权和按奖励条件训练分别改变样本准入、权重、输入接口，不是一种算法。PPO 使用同来源提示，但重新采样；两边 TP、显存分工和生成量不同。人评的 100 题去掉代码与数学且只评帮助性，不验事实性；GPT-4 表 2 的 MT-Bench 切片 PPO 更好，离线分支也并非都赢 SFT。表 3 计固定样本制备在内的作者 GPU 小时对照，不能把不同硬件用法下的差归为纯算法，也不证明节省在其它质量目标仍成立。[Ch31「监督也要覆盖 Policy 实际访问的状态」](../../../../books/part-04-training-system/31-rlhf.md#监督也要覆盖-policy-实际访问的状态)已说明静态样本的状态覆盖边界及额外 rollout 成本。

### [llama.cpp #2763：Metal 承接 Q8_0](https://github.com/ggml-org/llama.cpp/commit/d67777c20.patch)

窗内主线提交 13:19:57Z。确版同时在主机侧选择 pipeline，在 Metal 侧实现 Q8_0 取行、单行矩阵向量路径和矩阵乘法的块解码；增加的是既有表示可运行的路径，不是新的量化格式或校准法。补丁没有同设备/形状的精度、预填充与生成成本对照，也不证明后端其他算子都有支持。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)已把表示、Kernel 与有效吞吐分开。作者侧新材料，独立复核限补丁的三条 dispatch 及 Books 段落。

同家族还有多项不同的产物/接口事件。[#2717 固定补丁](https://github.com/ggml-org/llama.cpp/commit/cf658adc832badaaa2ca119fe86070e5a830f8f6.patch)引入 Falcon 的 GGUF arch、权重加载和计算图；[确版 release](https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/master-cf658ad)绑定该 SHA，于 08-23 20:46:14Z（北京时间 08-24）发布。设计涉及 7B/40B 的差异，Metal 有分支而 CUDA NeoX RoPE 的确版分支仍明确拒绝，不能按同一 GGUF tag 给所有后端盖章。[#2685 固定补丁](https://github.com/ggml-org/llama.cpp/commit/95385241a91a616788a3bb76d12c9b7b2379ca2d.patch)让旧 llama2.c 导入按共享标记决定词表投影从独立 `wcls` 还是 embedding 取值；这是导入保持权重身份，未验证装载等价或测速度。[#2750](https://github.com/ggml-org/llama.cpp/commit/c3e53b421a9910548be0345f85712c535f467a98.patch)处理字符串里多个 U+2581 的反转义，是可见文本正确性修复；[#2732](https://github.com/ggml-org/llama.cpp/pull/2732)只改发行名规则，不把构建号当模型机制。合入已定日；实际安装、跨设备推理和数值回归均另需实证。

### [EVE v1](https://arxiv.org/pdf/2308.11971v1)

§§3–4/Fig. 5/Tables 5–7 将共享模型的视觉预测与文本预测分开遮蔽输入，另在不同层选择模态特定、共享或软路由 FFN。Table 5 双模态同时遮蔽的比例也改变，不可把结果差唯一归遮蔽位置；Table 7 软路由的 Flickr30K 文本检索 R@1 94.4，高于硬路由 93.2，但共享层另加一块的变体 93.9，也不同算量。Fig. 5 的 top-1 中更多专家未必更好；Table 6 按预训 GPU 小时对照，不能拿它单独把 MoE 或去除某个损失归因成通用提速。需同时计数据、专家激活和路由，不授推理吞吐保证。

### [Maintaining Plasticity via Regenerative Regularization v1](https://arxiv.org/html/2308.11958v1)

§§3–4 令当前参数靠近同一初始化锚，而不是罚权重到零；固定锚和每步从同分布重取随机锚不是同一个优化问题。Fig. 2 的 Random Label MNIST 在各自力度扫描下，固定锚好于重采锚；Fig. 1 的 Random Label CIFAR 在 SGD 下仍损失部分可塑性。在线任务准确率、高 feature rank 与参数幅度只一起观察，不证明后两者是普适因果，也不等于之前任务无遗忘。需要额外保存锚定参数及用新旧状态验证，不把简单非平稳基准或单一力度变成继续预训默认。

### [InstructionGPT-4 v1](https://arxiv.org/html/2308.12067v1)

§§4、5/Tables 4–5：先按图像嵌入做聚类与分层，再用图文匹配、答案长度、奖励分和 GPT 评分选 200 个三元组。Table 5 去掉聚类的七项均分 35.84，合用为 36.77，但 VSR 从 40.62 降到 39.85，低于随机取样的 40.72。等条数并非等 token，长度与模型打分也不是证据真值；60 题 GPT-4 换序成对评估与真正独立人评不同。计选择器、打分与训练，保留随机和完整数据对照，不把 200 条当规模定律。

### [LAMP v1](https://arxiv.org/html/2308.12270v1)

§§3–6、式 1–2、Fig. 5：冻结 R3M 根据任务文字、初始图像与当前图像给相对进展打分，不是静态图文相似度；这个噪声分数与状态模型分歧产生的新颖度共同引导预训练。下游仿真改用基于模拟器状态的任务奖励，VLM 不审批成功。对照从头与 Plan2Explore、三训练 seed，受限任务可以更快到一定成功率，部分与纯探索接近。训练固定末端旋转且只选可用四维动作空间满足的任务，不推出真实传感和执行可靠；须计预训练交互、语言任务构造、视觉前向、再适配和真实任务回归。

### [Adaptive Momentum Sampler v1](https://arxiv.org/html/2308.11941v1)

[方法与算法 1](https://arxiv.org/html/2308.11941v1#Sx4)在原 DDPM/DDIM 逆向更新上维护去噪增量的动量与平方增量的指数均值，前者改变更新方向，后者按坐标缩放步幅；推理仍对当前状态求值，不是跳过网络求值的缓存，也不更新去噪器权重。表 3 的 CIFAR-10 同预训练模型、同 100 步对照，DDPM 的 FID 从 5.82 到 3.61，但 DDIM 从 4.25 到 4.38，表 4 的动量/缩放参数也不呈单调收益。状态维护、系数选择和完整采样须分开计费；同采样步数下改善的 FID 不是实测墙钟或更少求值的保证，也不能把作者模拟图的平滑解释成通用正确性。Ch24 的 solver 选择边界不变，保留为同算步预算的反例。

### [FlexKBQA v1](https://arxiv.org/html/2308.12060v1)

[方法、算法 1 与附录 C](https://arxiv.org/html/2308.12060v1#Sx3)先在 KB 中实例化程序模板，再让大模型把程序转成自然语言问题，训练轻量解析器；随后以真实无标注问题为输入，拿当轮解析器的伪程序反复自训练。执行报错/空结果、问题与谓词的语义相似度、大模型直接给出的答案一致性是三个筛选代理，非空或同答仍可留下错谓词。表 2 的 GrailQA 25-shot 条件下 F1 为 69.4，去 IR 为 68.0，去 EGST 的表列配置为 57.7；不要把首尾差额全归单一过滤器。附录 F 表 6 的 WebQSP 数据来源对照中，真实数据、全合成、真实程序配合成问句的 F1 分别为 68.2、35.5、56.3，说明代码可执行、问句流畅都不修复程序分布。须计 KB 模板、造数调用、端点执行、无标注人口和反复训练；Ch29/76 已分训练信号与独立验证，这组对照不批准免标注、通用 KB 迁移或部署节省。

### [VisCPM 论文 v1](https://arxiv.org/html/2308.12038v1)

[OpenBMB 7 月公告](https://medium.com/@openbmb/speak-and-draw-viscpm-sota-open-source-chinese-multimodal-large-model-76eb0829089d)已发布 Chat/Paint、英语图文配对迁移，以及 Chat 在纯英语指令监督下能读中文问句却常回英语的现象，均不重计。本窗只收 [v1 §§3.2–3.3、4.2–4.3、5.3](https://arxiv.org/html/2308.12038v1#S5.SS3)的表 3 消融：固定英语配对预训，改用双语而非纯中文指令监督，Chat 中文均分由 86.3 到 88.0；换入中文预训配对后并非所有切片都升。Paint 的英语配对配置中文 FID 为 10.9，追加未过滤中文配对微调反退到 12.8，过滤后为 10.7。中文 FID 使用翻译的 MSCOCO 提示与作者的 guidance 搜索，不能作原生中文文化域、所有语言或等训练预算的保证。保留双语预训、翻译、过滤、两任务各自训练和评测代价；Ch23 已分跨语转接与实际消费者验收，不由这个差额改默认配比。

### [Knowledge Graph Prompting for Multi-Document QA v1](https://arxiv.org/html/2308.11730v1)

§4 式 1 用已读路径产生查询，由图邻接限制下一跳；不是把外部图谱的事实直接注入答案。表 1 KGP-T5 在 IIRC 的 F1 低于 MDR（41.54 对 43.47），在 HotpotQA 高于 MDR（66.77 对 65.16）。图 7 固定可取段数，扩大分支挤占初始种子，收益反转；图制备、读出与墙钟没有配平。不能以可达性代替原文核验。

### [Compressed Models Decompress Race Biases v1](https://arxiv.org/html/2308.11840v1)

§3–4、式 1、表 1 的 RFW 为限定分群的人脸验证；SER 是最差与最好组错误率之比。MobileFaceNet 从 FP32 到 6-bit 实数据量化时，平均准确率 91.83%→85.66%、最差组 89.93%→82.88%，SER 却从 2.09 到 1.72；比值下降不是最差组改善。表 2 又改变训练人口，不将差额全归量化标定；保绝对误差、组内样本与压缩配方的分账，不外推其他模型或实际部署。

### [Towards CausalGPT v1](https://arxiv.org/html/2308.11914v1)

§3–4、表 1–3：生成端拆题并提出候选，另一提示角色比较备选答法或要求重议，仍使用语言模型判断。GPT-3.5 zero-shot 的 Com2sense 对照里，最终系统 73.5、普通 CoT 63.6、无额外提示 70.1；基线决定增益幅度。表 3 去掉替代答案评审后为 72.0；表 2 分列单／多采样，未匹配墙钟。让模型解释假设中的反事实不是环境干预，也不能替代独立任务验收。

## 5. 缺口与下一步

- **本窗终态保留项：** arXiv 08-24 榜体需带日期的原榜、邮件或具名替换记录才重开；当前只签确版与实际恢复的源范围。机构档只凭同窗目录、部署快照或具名原件定点重开 §2 相应行；有效空分支不是机构阴性。缺件不用于正面证据、不进入 Books、不支持无遗漏断言；混元按授权暂停。Qwen-VL 留窗外线索，不改候选日期。

## 6. 复核

复核者：Codex（首批材料、三条追加及来源分层），Plato（此前四篇、运行时、FIM 写后及尾部三项）；不复签各自执笔材料。

结论：通过

- 首批确版区分 Code Llama 首方范围、Diffusion 50 步和 Offline RLHF 的人评与成本；Ch28 的实际文章只采用 2022 年 FIM 目标与 2023 年采用示例。LAMP 更正为以初始/当前观察估相对进展。运行时 #2717 发行和其余合入分开，未声称构建或运行。Adaptive Momentum、FlexKBQA、VisCPM 的确版证据通过，保留负向切片。
- KGP 已改为 §3 构图、§4 遍历；量化公平性保留绝对误差和 SER 反向，CausalGPT 分开提示角色、替代答法消融及无外部因果验收。来源以 Anthropic 实际可见日期、四个项目分支和归档页边界抽核；排除涵盖 Google 的较早算法推理、OpenAI 合作披露和项目文档。没有把 339 条导航或 38 个登记身份当逐篇审阅。V3 结构校验通过。
