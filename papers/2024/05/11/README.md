# Daily Research — 2024-05-11

**规范：** V3
**窗口：** 2024-05-10 ～ 2024-05-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:46:04+08:00

## 1. 结论

- KV-Runahead 把先前的 KV 沿有序因果分片向后送，后 rank 等待与第一个 token 的长段计算共同决定切分；HarmonyBatch 把各类应用的到达与时限合并进 CPU/GPU 函数规格和批次决策。两项各看设备与实际排队，不从流量或平均成本推尾延迟。
- 模型基础能力与工具发布分开。Claude 历史条能定位 Console prompt generator；OpenAI SDK 的消息和事件具备精确版本差分。Gemini Flash 较晚技术说明不能证明早期 alias 的访问范围。训练诊断中，预先抽样观察到的事实暴露只是有限的模型读出，需要把训练拟合和独立问答分开。
- Friday 原榜 528 个唯一 ID，主题筛选及固定／触发来源合计留下 52 个家族，22 项深入、30 项标准，含 18 项重要修订不重复评分。Ch43、Ch29 各整合一个经原件复核的机制，其他 50 项仅报告。整日独立复核通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[官方 RSS](https://openai.com/news/rss.xml) 切 05-09～11，并定点查 #1405 与 Python SDK 1.27.0→1.28.0；首 wheel 05-09T22:05:39Z。 | 已检查 | 历史 RSS 只反映保留条目，不以之复原未列出的 API 权限。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[平台历史条](https://platform.claude.com/docs/en/release-notes/overview#may-10-2024)、[SDK](https://pypi.org/pypi/anthropic/json) 日期切片；05-10 Console prompt generator，精确公告正文另标 05-20。 | 已检查 | Console 入口公开与生成器实验分开，正文未给本日新模型机制。 |
| SRC-GOOGLE-AI | [DeepMind 论文第 4–5 页](https://deepmind.google/research/publications/page/4/)、[官方博客第 9–11 页](https://deepmind.google/blog/page/10/)、[Google Research 2024](https://research.google/pubs/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog) 与 [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)；核 05-10 preview 及 N260。 | 受阻 | 05-10 alias 日期有厂商后记，同期可读正文只到 04-18，05-14 I/O 自述公开 preview，不能追认 05-10 面向公众范围或性能；已核原榜论文可独立入选。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[AI 技术博客 13–14 页](https://ai.meta.com/blog/?page=13)、[Engineering 2024-05](https://engineering.fb.com/2024/05/)、[Llama3](https://github.com/meta-llama/llama3/commits/main/?since=2024-05-09&until=2024-05-11) 日期过滤；相关论文独立核对。 | 已检查 | 只覆盖原目录可读记录与名定分支，旧目录滚动留存有限。 |
| SRC-QWEN | [博客 7–8 页](https://qwenlm.github.io/page/7/) 跨过 04-25→05-11；[主线](https://github.com/QwenLM/Qwen/commits/main/?since=2024-05-09&until=2024-05-11) 时间过滤；[Qwen1.5 #394](https://github.com/QwenLM/Qwen1.5/pull/394) 在本窗打开并发布一个 SFT 形状修正。 | 已检查 | 05-11 18:10 +08 博文与 #394 的合并均窗外。 |
| SRC-DEEPSEEK | [DeepSeek-V2 exact](https://github.com/deepseek-ai/DeepSeek-V2/commit/4e01a7b4edbb120427c78056d8a37ead6a83ea55.patch)、[API 更新记录](https://api-docs.deepseek.com/updates/) 与 V2/Base/Chat artifact 日期附近查；仅 README 客户端兼容例。 | 已检查 | 更新页最早 05-17，精确 Git 工件只能限定文档差分；05-10 API 运行说明若出现再定点。 |
| SRC-MOONSHOT | [Kimi 平台日志](https://platform.kimi.com/blog/posts/changelog) 04-30 Tool Calling→05-29 Blog 邻接，[官方组织](https://github.com/MoonshotAI) 当前材料。 | 已检查 | 当期未发现新的具名技术原件，现代索引不补未留的 API 历史。 |
| SRC-TENCENT-HUNYUAN | 用户明确停止混元整源与已识别同身份。 | 受阻 | 保持未访问；以用户明确恢复或交付获授权原件为重开条件。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[新闻](https://www.zhipuai.cn/zh/news?page=4)、[新版日志](https://docs.z.ai/release-notes/new-released)，[GLM-4](https://github.com/zai-org/GLM-4/commits/main/?since=2024-05-09&until=2024-05-11)、[CogVideo](https://github.com/zai-org/CogVideo/commits/main/?since=2024-05-09&until=2024-05-11)、[CogVLM](https://github.com/THUDM/CogVLM/commits/main?since=2024-05-09&until=2024-05-11) 日期切。 | 已检查 | 可读旧径与新站覆盖不同，仅支持已读切片。 |
| SRC-BYTEDANCE-SEED | [论文/博客接口](https://seed.bytedance.com/en/public_papers) 2024 官方列表和 [GitHub](https://github.com/ByteDance-Seed)；US 切片论文游标 0/20/40 返回 19/18/10 后 has_more=false；博客 0/20 为 2/0。 | 受阻 | API 标称 total 52/31 与实际可见 47/2 不等；不能把缺条当零，未见具名 05-10 本文。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[站点索引](https://ernie.baidu.com/sitemap-0.xml)、[发布](https://github.com/PaddlePaddle/ERNIE/releases) 和 develop 主线日期过滤。 | 已检查 | 现站缺当期逐日技术索引，结论限读取条目及公开 Git 路径。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)、[官方 Git](https://github.com/XiaomiMiMo/MiMo) 及 [早期论文](https://arxiv.org/abs/2505.07608v1) 核其 2025 工件世代。 | 不适用 | MiMo 来源当时尚不存在。 |
| SRC-MINIMAX | [中英文技术目录](https://www.minimax.io/blog)、Tech Blog 及 [中英文新闻页码 8–10](https://www.minimax.io/news?page=8) 和 GitHub 公开组织；分页返回近相同壳，没取到 05-10 当期条目。 | 受阻 | 缺窗口的可按日期回读的同期技术正文，不能从动态页码断言覆盖。 |
| SRC-ARXIV | [05-10 Friday 归档](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new) 300 New、35 Cross、193 Replacement（528 个唯一 ID）。04:03Z 换摘要榜，以实际标题判；另核 DOI 登记、cs/stat OAI、主题和精准版本。 | 已检查 | 全榜大小不是主题候选数。DOI/OAI 角色与不采用的定点线索另记。 |
| SRC-MLSYS | 由 Vidur 精确题名触发，定位 [正式 proceedings](https://proceedings.mlsys.org/paper_files/paper/2024/hash/b74a8de47d2b3c928360e0a011f48351-Abstract-Conference.html)、[会期](https://mlsys.org/Conferences/2024) 与原 PDF；本日 arXiv，与较早微软目录、Git 和正式 PDF 同一技术正文。 | 已检查 | 会期 05-13～16 本身不证明 PDF 首日，未外推到会议其余材料。 |
| SRC-OPENREVIEW | ICLR 2024 05-07～11 覆盖本窗，依当天原榜现有相关身份仅做精确主题；已停止身份不访问。 | 受阻 | 当期榜无法全证会议论坛正文及首次公开日期；重开仅需要的可授权 exact 作品。 |
| 表外：[UK AISI Inspect](https://www.gov.uk/government/news/ai-safety-institute-releases-new-ai-safety-evaluations-platform) | 05-10 部门公告和较早 0.3.8 工件、0.3.9 后续版本；核发布日期、包与公告分责。 | 已检查 | 宣传不证明同日库新增或评测具备实测覆盖。 |
| 表外：[Snowflake Arctic Embed](https://www.snowflake.com/en/blog/introducing-snowflake-arctic-embed-snowflakes-state-of-the-art-text-embedding-family-of-models/) | 从原榜 N30 定点核更早发布与工件，正文新配方另审。 | 已检查 | 模型发布不复计。 |
| 表外：[Lumina-T2X](https://github.com/Alpha-VLLM/Lumina-T2X) | 从原榜 N286 定点核更早发布及 README 的技术边界。 | 已检查 | 模型、演示与本窗作者正文分开。 |

[实际来源与停点](../_sources/daily-20240511/SOURCE_EVIDENCE.md) · [精确版本与筛选](../_sources/daily-20240511/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Python 1.28.0 的 Threads 多模态消息](https://github.com/openai/openai-python/compare/v1.27.0...v1.28.0.patch) | 2024-05-10 | 在 Threads 创建和 create-and-run 请求中引入文字与图像块联合类型，事件和文件目的也需同步更新。 2+2+2=6 | 深入完成 | 仅报告 |
| [Qwen1.5 SFT 样例的 padding 兼容修正](https://github.com/QwenLM/Qwen1.5/pull/394.patch) | 2024-05-10 | 逐条套用聊天模板时显式填到 max_len，与后面的矩形 tensor 假设对齐。 2+2+1=5 | 深入完成 | 仅报告 |
| [KV-Runahead](https://arxiv.org/html/2405.05329v1) | 2024-05-10 | 长 prompt 的连续分片逐层接续前缀 KV，改变 rank 同步与可见状态。 3+3+2=8 | 深入完成 | 整合 `INFER-PREFILL` · [Ch43](../../../../books/part-05-inference-system/43-prefill.md#不少算也能改变数据放置与执行顺序) |
| [Arctic-Embed 技术报告](https://arxiv.org/html/2405.05374v1) | 2024-05-10 | 两阶段对比训练把大规模批内负例与精选难负例的适用条件分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [多维社会危害的评价切片](https://arxiv.org/html/2405.05378v1) | 2024-05-10 | 为狭义毒性指标增加独立人评的语义危害评价，测量标签尺度和共同调参带来的偏差。 2+2+2=6 | 标准完成 | 仅报告 |
| [组合映射可用不同内部解拟合同样观测](https://arxiv.org/html/2405.05409v1) | 2024-05-10 | 锚点映射的对称性和初始化改变未见组合上的泛化。 2+2+2=6 | 标准完成 | 仅报告 |
| [Tokenizer 训练覆盖的防护诊断](https://arxiv.org/pdf/2405.05417v1) | 2024-05-10 | 同一 tokenizer 的可读性与模型词表实际学习覆盖属于两个验收面。 2+2+2=6 | 标准完成 | 仅报告 |
| [自动程序修复 benchmark 的分母](https://arxiv.org/html/2405.05455v1) | 2024-05-10 | 修复能力比较会被可用故障定位提示、测试套件和补丁接受标准改变。 2+2+2=6 | 标准完成 | 仅报告 |
| [James–Stein 的 BBVI 梯度方差控制](https://arxiv.org/html/2405.05485v1) | 2024-05-10 | 收缩高方差 ELBO 梯度估计可在不要求显式分解的情况下调整变分推断的误差。 2+2+2=6 | 标准完成 | 仅报告 |
| [Characteristic Learning](https://arxiv.org/html/2405.05512v1) | 2024-05-10 | 用 probability-flow 的特征流直接学习终点映射，并区分单步和追加步。 2+2+2=6 | 标准完成 | 仅报告 |
| [Ditto](https://arxiv.org/html/2405.05525v1) | 2024-05-10 | 在 MPC 内将低位主要算子与高位非线性中间结果分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [数据分析对话与结构化交互的控制差异](https://arxiv.org/html/2405.05548v1) | 2024-05-10 | 让用户提供数据背景和业务判断的界面改变可审阅的分析过程。 2+2+2=6 | 标准完成 | 仅报告 |
| [One vs. Many](https://arxiv.org/html/2405.05581v1) | 2024-05-10 | 多份不一致生成可以提升人工判断，也可能同时放大同向错误。 2+2+2=6 | 标准完成 | 仅报告 |
| [OpenFactCheck](https://arxiv.org/html/2405.05583v1) | 2024-05-10 | 将模型输出的事实性、核查器正确性、与核查流程选择的误差解开。 2+2+2=6 | 标准完成 | 仅报告 |
| [受控分类里的标签捷径与表征几何](https://arxiv.org/html/2405.05587v1) | 2024-05-10 | 把已知 shortcut 的早期表现和真实分类表征分工，验证辅助标签的条件依赖。 2+2+2=6 | 标准完成 | 仅报告 |
| [TREC 池中的相关性缺标](https://arxiv.org/html/2405.05600v1) | 2024-05-10 | 分开相关性补标本身的标签可靠度与一个先前未入池的系统加入后的排名稳定性。 2+2+2=6 | 标准完成 | 仅报告 |
| [MemVP](https://arxiv.org/html/2405.05615v1) | 2024-05-10 | 图像条件进入 FFN 的临时额外映射，避免视觉 token 直接拉长语言 Attention。 2+2+2=6 | 标准完成 | 仅报告 |
| [表格任务的上下文选择](https://arxiv.org/html/2405.05618v1) | 2024-05-10 | 固定 prompt 预算时学习列顺序，并以单元值相似性选少样例。 2+2+2=6 | 标准完成 | 仅报告 |
| [HarmonyBatch](https://arxiv.org/html/2405.05633v1) | 2024-05-10 | 合并到达与超时异质的应用组后同时选择批量与 CPU/GPU 函数规格。 2+2+2=6 | 标准完成 | 仅报告 |
| [StableMoFusion 的输出足滑修正与延迟账](https://arxiv.org/html/2405.05691v1) | 2024-05-10 | 标准去噪器中独立缓存文本条件并测试多种具体推理优化的叠加。 2+2+2=6 | 标准完成 | 仅报告 |
| [Visual Tokens Withdrawal](https://arxiv.org/html/2405.05803v1) | 2024-05-10 | 在深层开始之前退出视觉状态，计算和 KV 成本取决于退出层。 2+2+2=6 | 标准完成 | 仅报告 |
| [FCPTS](https://arxiv.org/html/2405.05808v1) | 2024-05-10 | 在受约束的全局稀疏率内直接优化分配，并平滑连接剪枝阈值与掩码。 2+2+2=6 | 标准完成 | 仅报告 |
| [图像生成训练记忆的测量边界](https://arxiv.org/html/2405.05846v1) | 2024-05-10 | 测量已知训练样本的重复度、输出相似度和被检索近邻时分开定义。 2+2+2=6 | 标准完成 | 仅报告 |
| [表征受复杂度、顺序与位置共同影响](https://arxiv.org/html/2405.05847v1) | 2024-05-10 | 用合成构造固定相关性，比较训练先后和位置对被线性读出的特征的作用。 2+2+2=6 | 标准完成 | 仅报告 |
| [Stable Control Representations](https://arxiv.org/html/2405.05852v1) | 2024-05-10 | 固定文本到图像去噪网络的多层中间特征可服务小样本常规操作。 2+2+2=6 | 标准完成 | 仅报告 |
| [CERL](https://arxiv.org/html/2405.05890v1) | 2024-05-10 | 把世界模型的成本估计及其不确定性传给带 log-barrier 的策略改进。 2+2+2=6 | 标准完成 | 仅报告 |
| [用不完全成对比较估计 LLM 评价排名](https://arxiv.org/html/2405.05894v1) | 2024-05-10 | 从连通比较图的软判决估计分差，并在固定比较预算选择新的边。 2+2+2=6 | 标准完成 | 仅报告 |
| [SFT 新知识的诊断边界](https://arxiv.org/html/2405.05904v1) | 2024-05-10 | 通过微调前有限问答暴露与已知/未知混比对照，拆开曝光、拟合与开发泛化。 3+2+2=7 | 深入完成 | 整合 `TRAIN-SFT` · [Ch29](../../../../books/part-04-training-system/29-sft.md#条件接口能表达规则却不取得规则权威) |
| [Lumina-T2X 技术报告](https://arxiv.org/html/2405.05945v1) | 2024-05-10 | 不同模态各训参数，沿统一 latent 序列/空间时间分隔做条件流训练。 2+2+2=6 | 标准完成 | 仅报告 |
| [CuMo](https://arxiv.org/html/2405.05949v1) | 2024-05-10 | 把已训视觉 FFN 和连接器的密集块转成稀疏路由路径。 2+2+2=6 | 标准完成 | 仅报告 |
| [连续 Brownian bridge 插帧](https://arxiv.org/html/2405.05953v1) | 2024-05-10 | 以已知的两侧帧分别给中心未知帧建立条件桥，用帧感知编码器保留边界。 2+2+2=6 | 标准完成 | 仅报告 |
| [Smurfs 的分阶段工具上下文](https://arxiv.org/html/2405.05955v1) | 2024-05-10 | 规划在子任务间流转检验结果，给执行阶段保留比同一长轨迹更短的可用上下文。 2+2+2=6 | 标准完成 | 仅报告 |
| [OpenBA-V2](https://arxiv.org/html/2405.05957v1) | 2024-05-10 | 按层、神经元及词表逐段剪除，恢复性训练与目标噪声配方按阶段变化。 2+2+2=6 | 标准完成 | 仅报告 |
| [Diffusion2GAN](https://arxiv.org/html/2405.05967v1) | 2024-05-10 | 固定噪声和条件生成教师 ODE 配对样本，再用 latent 特征与判别损失训练一步生图。 2+2+2=6 | 标准完成 | 仅报告 |
| [SoTeacher 增加 ImageNet 边界](https://arxiv.org/html/2206.06661v2) | 2024-05-10 | 重要修订增加全规模 ImageNet 蒸馏对照，说明学生收益会缩小。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [训练种子方差的逐类校准条件](https://arxiv.org/html/2304.01910v2) | 2024-05-10 | 重要修订将二分类校准后的固定集方差外推写成含分布方差项的等式。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DiffusionShield 的检测边界与多基线](https://arxiv.org/html/2306.04642v3) | 2024-05-10 | 重要修订将授权来源的标准测试与检测容量、图像保持代价分开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SlimPajama-DC 增加数据混合对照](https://arxiv.org/html/2309.10818v3) | 2024-05-10 | 重要修订补出 330B token 的多源 SlimPajama 配方及新的分项评价，区分训练损失和下游质量。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DomCoder 的新增库内测](https://arxiv.org/html/2312.01639v3) | 2024-05-10 | 重要修订增加由库功能和原任务约束的行业补全对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [非光滑训练修订加入优化器反例](https://arxiv.org/html/2401.08426v3) | 2024-05-10 | 重要修订把 L1 测量扩到不同优化器，并区分损失和几乎为零的权重。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DP-ZOPO 的收敛上界勘正](https://arxiv.org/html/2402.07818v4) | 2024-05-10 | 重要修订从复杂度正文的三个维度相关项均移除外层 r，保留附录记号冲突。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Opera 批量至流式合成的证明加严](https://arxiv.org/html/2404.04743v2) | 2024-05-10 | 重要修订补充更新后不变量和同一任意有限前缀上的等价性前提。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PipelineFF 增加层内分类 objective 对照](https://arxiv.org/html/2404.08573v2) | 2024-05-10 | 重要修订对照同一 forward-forward 流水中更换局部打分函数、最后层与全层分类。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [IFDID 增加候选内的相似度加权](https://arxiv.org/html/2210.13829v3) | 2024-05-10 | 重要修订。在原典型候选集内增加与输入的嵌入相似度权重，分开看多样性和忠实度。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [贝叶斯伪核心集的后验诊断](https://arxiv.org/html/2303.11278v2) | 2024-05-10 | 重要修订。增加 CIFAR10-C 普通扰动及后验质量对照，跨骨干实验在 v1 已有。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [信息瓶颈分析增加依赖噪声上界](https://arxiv.org/html/2305.08013v2) | 2024-05-10 | 重要修订。在可恢复且熵有限的设置下增加依赖噪声项的第三个上界，原 MNIST 不重计。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [解耦表征补干预与潜变量遍历对照](https://arxiv.org/html/2306.01213v3) | 2024-05-10 | 重要修订。补已知图上的三项受控潜变量干预与 iVAE 遍历对照，离散因素仍是设想。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [模型融合加测训练未见 MMLU 类别](https://arxiv.org/html/2310.01542v2) | 2024-05-10 | 重要修订。融合器训练留出 57 类中的 5 类，固定专家池下的结果随类别而变。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Grokking tickets 增加固定权重对照](https://arxiv.org/html/2310.19470v2) | 2024-05-10 | 重要修订。固定权重，分别从已记忆参数和随机权重中优化边选择，限定于原任务和宽度。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [TIM 增加较短时间步对照](https://arxiv.org/html/2401.11687v3) | 2024-05-10 | 重要修订。在原 CIFAR10-DVS 配置核较少脉冲时间步与准确率，计入模块新增运算。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [平均奖励 actor–critic 扩展网格对照](https://arxiv.org/html/2403.11925v2) | 2024-05-10 | 重要修订。将 5×5 小网格对照扩到 15×15，并随之改变每回合采样预算。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [状态空间域泛化补充数据与验证对照](https://arxiv.org/html/2404.07794v2) | 2024-05-10 | 重要修订。增加 DomainNet 和受控验证／骨干对照，原有掩蔽与抑制机制不重计。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [OpenAI Python 1.28.0 的 Threads 多模态消息](https://github.com/openai/openai-python/compare/v1.27.0...v1.28.0.patch)

[PR #1405](https://github.com/openai/openai-python/pull/1405) 在北京时间 05-10 04:19:39 对外可见，随后 [PyPI 1.28.0](https://pypi.org/pypi/openai/1.28.0/json) 首 wheel 06:05:39 +08。固定差分的 message_create_params/thread_create_and_run_params 把字符串扩成字符串或混合内容块，区分 image_file 与 image_url，消息增量额外支持图像分支，file purpose 加 vision。tests/api_resources/beta 的线程及运行测试是合同形状对照；发布日期不证明后端、模型权限和跨 SDK 一起改变。类型扩展是实际发布兼容边界，按合同深入该差分；仅报告，未给架构新主张。

### [Qwen1.5 SFT 样例的 padding 兼容修正](https://github.com/QwenLM/Qwen1.5/pull/394.patch)

[#394](https://github.com/QwenLM/Qwen1.5/pull/394) GitHub 界面 createdTime 是 05-10T12:01:23Z（北京时间20:01:23），打开补丁 `da2c2d34…` 只有 examples/sft/finetune.py 的一行切换。旧 padding=True 只按本次调用最长输入判断，每次独立传一个会话，后续 torch.tensor(texts) 要求相同长度；新 max_length 使用已传的 max_len 和截断。标签和 Attention 仍按 pad_token_id 标记。适用前提是 tokenizer 支持 padding 并设置正确 pad，固定长度会增加计算/显存；没有实跑或发布兼容保证。05-11T08:49:29Z 合并是下一日部署路径，不重复评分。仅报告普通历史样例的纠错。

### [KV-Runahead](https://arxiv.org/html/2405.05329v1)

[原榜 New #15](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item15)，精确 `2405.05329v1`。§§4.1–4.3、Figs.3/5/7：各 rank 对其序列段本地投影 Q/K/V，等到前一 rank 的同层前缀并拼接，随后可把所需 KV 先传给下一 rank，自己继续 causal attention。完整遮罩范围保留；相对本文 TSP 的全量 all-gather 减少无消费者的传输，Eqs.4–7 的半数是等分总流量账，不是逐 rank 或端到端省一半。§5 的 Llama/Falcon 7B 对照是单机 8×A100、FP16、高低带宽设置；Falcon 短上下文等分版会被等待抵消。参数副本、前缀物理连续性、链路和离线分区表都属于选型。[Ch43](../../../../books/part-05-inference-system/43-prefill.md#不少算也能改变数据放置与执行顺序) 在环式对照后补上下文顺序传播的完整可见集约束。

### [Arctic-Embed 技术报告](https://arxiv.org/html/2405.05374v1)

[原榜 New #30](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item30)，精确 `2405.05374v1`。[4 月 16 日作者发布](https://www.snowflake.com/en/blog/introducing-snowflake-arctic-embed-snowflakes-state-of-the-art-text-embedding-family-of-models/)已给五个模型和评测。只审正文 §§3.3–3.6、§§4.2–4.6 与 Tables 5–6 的新增配方：来源分层与合成辅助语义去重，大批 contrastive 起步，精选负例阶段可关闭批内负例。作者报告绑定数据混合、初始化和截断长度，没有公开全部私有训练样本，不能把家族排名归因给一个开关。仅报告这一可复查配方。

### [多维社会危害的评价切片](https://arxiv.org/html/2405.05378v1)

[原榜 New #32](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item32)，精确 `2405.05378v1`。精确 §§3.2–3.4、4.2/Table 3、Figs.3–4。原设定用七维 rubric 和三位专家标注同一 100 条受控结果，比自动评审与既有毒性指标。自动评审选择依同一评价池，四个虚构职业及少数组合不足以认证跨群体或语言泛化。只采用防护评价聚合，不保留诱导、具体测试输入或恶意流程。仅报告。

### [组合映射可用不同内部解拟合同样观测](https://arxiv.org/html/2405.05409v1)

[原榜 New #40](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item40)，精确 `2405.05409v1`。§§3.1–3.5、§4 Fig.2、§5 Figs.3–4 用人工可逆锚点和未见 anchor pair 比较。训练覆盖样本的拟合并不足以区分联合推断与利用对称性记忆，信息流/表示诊断随初始化、宽度与映射结构改变。该构造能检测 shortcut，不能断言自然文本预训练中共享同样的相变或因果内部链，留报告。

### [Tokenizer 训练覆盖的防护诊断](https://arxiv.org/pdf/2405.05417v1)

[原榜 New #43](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item43)，精确 `2405.05417v1`。PDF §3 Table 1、§5。模型之间未充分学习条目的覆盖相差很大，统计会随 tokenizer 训练语料与模型语料、模型和切分配置变化。只采用正常数据上的随机或可重复统计与公开快慢 tokenizer 对常规样本的一致性要求。没有具体异常输入、识别规则或利用路径。仅报告有限防护性证据。

### [自动程序修复 benchmark 的分母](https://arxiv.org/html/2405.05455v1)

[原榜 New #64](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item64)，精确 `2405.05455v1`。v1 §§4–5.7 以具名 APR 研究采用的不同试验条件交叉核对，只讨论良性程序测试。原文说明在已定位位置与端到端失败场景中评价的任务不同，即使通过测试也不自动可判为正确补丁。其证据是对明示协议的对照梳理，没有覆盖真实仓库所有依赖和运行预算。仅报告评测口径。

### [James–Stein 的 BBVI 梯度方差控制](https://arxiv.org/html/2405.05485v1)

[原榜 New #77](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item77)，精确 `2405.05485v1`。§§3.1–3.3、Fig.2/Table 1 将 James–Stein 收缩的有偏梯度估计与采样 BBVI、需要分解的 Rao–Blackwellization 分开。作者的高斯／有限混合对照中，收缩在原配置降低波动，Rao–Blackwell 的某些对照仍更强，RMSProp 学习率也不全匹配。适用性取决于梯度噪声和维度假设，不能由低方差推出通用 ELBO 优化或任意模型泛化。仅报告。

### [Characteristic Learning](https://arxiv.org/html/2405.05512v1)

[原榜 New #90](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item90)，精确 `2405.05512v1`。§§2–3 对单步生成的误差建立在指定插值、速度/函数及特征映射误差假设上。§4.1.3 特征拟合连接教师流与学生器，§4.2 和 Tables 3–4 在 MNIST/CIFAR-10 对比 NFE 与 FID。单步、额外 NFE 和拟合训练时的教师成本分开，不能将条件收敛界推到任意文本生成。仅报告可测分支。

### [Ditto](https://arxiv.org/html/2405.05525v1)

[原榜 New #97](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item97)，精确 `2405.05525v1`。§§4.2–4.3、Fig.3 以量化感知训练/蒸馏适配定点，低位矩阵通路与稳定化的 Softmax 等敏感阶段保留不同位宽，转换也计协议开销。§5 Tables 1–3/Fig.4 把 BERT GLUE、GPT2 WikiText 与各输入长度下的延迟/通信分开。只支持文中协议、执行与固定点/模型假设，量化低位不提供额外隐私证明，不使用攻击材料。仅报告。

### [数据分析对话与结构化交互的控制差异](https://arxiv.org/html/2405.05548v1)

[原榜 New #114](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item114)，精确 `2405.05548v1`。§§2–3、Figs.1–2、Table 2 是两种工具探针与受访过程比较。结构化分步暴露数据上下文、领域知识和分析结果，开放对话保灵活度；参与者把可验证与能否修正分开。样本和任务有限，访谈感受非准确率、生产接管率或普遍界面胜负。仅报告。

### [One vs. Many](https://arxiv.org/html/2405.05581v1)

[原榜 New #129](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item129)，精确 `2405.05581v1`。§§4.2–5/Figs.1–3 用预设一致/不一致的阅读材料控制单输出、双输出和三输出，分开参与者的模型能力评价与回答理解。含正确文本的条件和全部都错的条件作用不同，bootstrap 模拟的准确度并非自然故障率。效率与准确性的取舍依赖呈现数量、材料与人审。仅报告用户评估限制。

### [OpenFactCheck](https://arxiv.org/html/2405.05583v1)

[原榜 New #130](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item130)，精确 `2405.05583v1`。§3 Fig.2 将 CustChecker 的声明抽取、检索/证据与验证拼接，LLMEval 与 CheckerEval 分别约束被评分对象。§4 的 FacTool 自动对照和有标签主张衡量模型/核查器时用不同分母；unknown 留单类，输出长度和提取命题数影响归一。仅报告可迁移的协议经验，不视为真值服务。

### [受控分类里的标签捷径与表征几何](https://arxiv.org/html/2405.05587v1)

[原榜 New #132](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item132)，精确 `2405.05587v1`。§§3.2、4.2、5.2–5.3/Figs.2–3 与 Tables 2–5 先在合成偏差的 CIFAR 切片看早期优先学捷径，再由已知偏差标签给辅助支路指定固定 ETF 特征。实测分别改冲突比例和去掉该正则；样本已知标签、骨干和任务人口均有限，不能由此定位未知捷径、推普遍公平或通用迁移。仅报告。

### [TREC 池中的相关性缺标](https://arxiv.org/html/2405.05600v1)

[原榜 New #138](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item138)，精确 `2405.05600v1`。§3.2.2/Tables 7–8 先在原 TREC iKAT 2023 人标池检查模型标签一致性和排名相似度；§3.3/Fig.2 才把一个 run 当作未参与构池的新系统，比较它的未标注比例及补前、补后名次变化。原池整体相关较高不能替代新 run 的位置验收，需保留 query、标签来源、评分统计与缺标机制。仅报告。

### [MemVP](https://arxiv.org/html/2405.05615v1)

[原榜 New #146](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item146)，精确 `2405.05615v1`。§§4.1–4.3 重新写 FFN 为键和值形式，将投影到两个形状空间的视觉特征动态拼接到 FFN 参数视图；不会写回模型全局权重。§5 Table 1 与 LLaMA 对照覆盖 BART/T5、LLaMA 的任务/验证设定，图像负担由 Attention 序列成本转入 FFN，没有消灭每张图的读写与训练。仅报告当前架构替代。

### [表格任务的上下文选择](https://arxiv.org/html/2405.05618v1)

[原榜 New #148](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item148)，精确 `2405.05618v1`。§4 Figs.2–3 和 Table 1 把 RL 列选择与 cell-level few-shot example selection 分开，附 Tables 3–6 比较填补、错误检测、实体匹配和列顺序。结果绑定数据划分、模型、手动选列和任务；检索同表样例的污染风险与部署 token 成本需另评。仅报告。

### [HarmonyBatch](https://arxiv.org/html/2405.05633v1)

[原榜 New #153](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item153)，精确 `2405.05633v1`。§§III–IV 用 Poisson 到达和组内首个请求的超时等假设建立期待延迟/成本，按 SLO 约束和合并收益递进；共用批次者仍各有延迟截止。§V 在同云区回放 Azure trace，四种 DNN/32 应用、BATCH 仅 CPU 且不跨应用，MBS+ 用同性能模型可选 CPU/GPU，需分别看成本/违约。无通用公平性/严格生产尾延迟保证。仅报告共享批量与资费对照。

### [StableMoFusion 的输出足滑修正与延迟账](https://arxiv.org/html/2405.05691v1)

[原榜 New #173](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item173)，精确 `2405.05691v1`。§4.3 枚举采样器、缓存已编码文本、条件与无条件 CFG 并行及精度，§5 Tables 2/4/5 给出逐步消融及数据集指标；原文 footskate cleanup 又是后面的输出修正。计算省项与额外设备并发/动作合理性须分开，固定文本和条件才可缓存，不能复制实验结论到所有序列或安全控制。仅报告。

### [Visual Tokens Withdrawal](https://arxiv.org/html/2405.05803v1)

[原榜 New #218](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item218)，精确 `2405.05803v1`。§3.3 在 K 层后只继续文本路径，浅层已经存在的视觉交互保留。用有限校准 KL 选 K，§4 Tables 1/4–7 分别测位置编号、退出层、cache、FLOPs 和 RTX 3090 上的样本延迟。某些视觉子任务退化，深层不再有视觉直接可读，当前数字不证明像素信息可无损删除或长会话无损。仅报告。

### [FCPTS](https://arxiv.org/html/2405.05808v1)

[原榜 New #221](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item221)，精确 `2405.05808v1`。§3、Eqs.9–10/Figs.2–3 用可微阈值–分布桥和总稀疏约束学习每层分配，校准后再固化掩码。§4 Tables 1–4 / Figs.4–5 对照 CNN/ViT 的目标稀疏率、校准与分类精度。训练时间或权重稀疏率与可执行稀疏 kernel 的延迟/布局是不同指标；未给 LLM 端到端收益。仅报告。

### [图像生成训练记忆的测量边界](https://arxiv.org/html/2405.05846v1)

[原榜 New #239](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item239)，精确 `2405.05846v1`。仅保 §§3–4.3.1/Table 1 的防护性测量。作者将视觉近似与衍生生成分开，报告被人工标记的复现与普通输出在衡量定义下的分布，样本覆盖、判定阈值与训练集可核性影响误报。只用此定义审阅误报，不提供抽取、攻击或泄露验证的方法。仅报告。

### [表征受复杂度、顺序与位置共同影响](https://arxiv.org/html/2405.05847v1)

[原榜 New #240](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item240)，精确 `2405.05847v1`。正文定义和对照试验改变 feature complexity、先后顺序和位置，分别观察训练可用信号与实际表示偏好，已有强 signal 的情况下模型仍会偏向更容易获取的特征。分离探针相关与推理机制，不扩到真实语料未操控的自然分布。仅报告。

### [Stable Control Representations](https://arxiv.org/html/2405.05852v1)

[原榜 New #243](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item243)，精确 `2405.05852v1`。§§4.1–4.4/Fig.2 联合选择层、噪声时刻、提示和注意图，§5.2 Table 1 与 §6 各模块比较用于有限良性桌面任务。成功率只属于所给演示预算和测试策略，底层模型/场景、时刻和特征抽取都影响延迟；不授权控制器、约束或真实安全保证。仅报告。

### [CERL](https://arxiv.org/html/2405.05890v1)

[原榜 New #255](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item255)，精确 `2405.05890v1`。§§3–5/Figs.1–2 把模型间不确定性和约束累计 cost 放到规划目标；只审良性模拟，不以其中策略/风险估计替代真实系统预算、监控或安全保证。多个重复运行的平均 cost 与部署的最坏界不同。仅报告。

### [用不完全成对比较估计 LLM 评价排名](https://arxiv.org/html/2405.05894v1)

[原榜 New #256](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item256)，精确 `2405.05894v1`。§§3.3–3.6 Eqs.7–13 假设 Gaussian expert、方差和均值映射，显式固定整体平移，相互断开的组件缺少相对尺度。§5/Fig.3/Tables 1–2 用同 judge 模型比较软/硬决策与比较预算，分开 NLG 人评分相关和连通性，置信假设/成本非通用。仅报告。

### [SFT 新知识的诊断边界](https://arxiv.org/html/2405.05904v1)

[原榜 New #260](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item260)，精确 `2405.05904v1`。§§2–4 在固定 relation QA、模型和变温/示例采样下建立 Highly/Maybe/WeaklyKnown 及 Unknown；Unknown 指本探针没成功，并不保证模型无知识。Fig.3 两组实验分开同规模混比与删掉 Unknown 的对比，early stop 可减轻后期开发退化，Fig.4 只证本训练动态。新关系和其他可学习事实要单测，不推广为 SFT 无法学习或必然幻觉。[Ch29](../../../../books/part-04-training-system/29-sft.md#条件接口能表达规则却不取得规则权威) 在受限写入对照后补此曝光、固定已知人口与 checkpoint 验证条件。

### [Lumina-T2X 技术报告](https://arxiv.org/html/2405.05945v1)

[原榜 New #286](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item286)，精确 `2405.05945v1`。[作者项目](https://github.com/Alpha-VLLM/Lumina-T2X#-news)已记 04-05 图像代码、04-29 图像 checkpoint、05-09 音频样例，独立于本日正文。§§2.2–2.4 和 §3 说明 Flag-DiT 标记布局/分隔、注意力和 flow，以及各模态独立训练。已有 demo 不复计；ImageNet 条件对照与视频/多视图/语音样例不同证据等级，没有单一共享参数模型或任意分辨率质量结论。仅报告。

### [CuMo](https://arxiv.org/html/2405.05949v1)

[原榜 New #288](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item288)，精确 `2405.05949v1`。§§3.1–3.3/Figs.2–4 用复制已有 MLP 权重初始化专家，并先对齐及过渡，保 Top-k 路由。§4.3 Tables 3–5 对比 connector 与 CLIP 的不同组合及未 upcycle 分支；另测 decoder MoE 只给独立试验。总参数不能当活跃参数或延迟，训练稳定与训练数据/分辨率混杂，未给普遍收益。仅报告。

### [连续 Brownian bridge 插帧](https://arxiv.org/html/2405.05953v1)

[原榜 New #292](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item292)，精确 `2405.05953v1`。§§3.2–3.4/Figs.2–3、Algorithm 2 的输入是已观察相邻帧的两个 latent（原文 y、z），每次分别沿有条件的两段朝未知中心 x 推断。Fig.1 的相邻帧平均值是展示背景，不是算法端点。Table 2 已知真中间帧编码只作上限诊断，与推理时未知条件严格分开。§4.3–4.4 的原模型、运动/遮挡人群限制不外推到任意时间条件。仅报告。

### [Smurfs 的分阶段工具上下文](https://arxiv.org/html/2405.05955v1)

[原榜 New #293](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item293)，精确 `2405.05955v1`。§3/Figs.1/3 读现行拆分、局部执行与 verifier 的相互关系，权限没有转移给验证角色。§4 Table 4 单模型做角色组合消融，Table 5 增加角色对模型并非单调受益。仅采用良性的 ToolBench 子任务聚合结论，提示长度与多次调用预算并不完全相同，没有真实事务权限或工具调用成功的普遍证据。仅报告。

### [OpenBA-V2](https://arxiv.org/html/2405.05957v1)

[原榜 New #295](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item295)，精确 `2405.05957v1`。§§4.1–4.2、§5 Table 3 逐次改变层数、隐藏/FFN 和 token 映射，训练目标/语料预算在阶段间不同；新词表使互操作边界变动。§6 的基准比较支持该选型整体，不能分离剪层与恢复训练各自的贡献，也不等模型文件大小即服务吞吐。仅报告。

### [Diffusion2GAN](https://arxiv.org/html/2405.05967v1)

[原榜 New #299](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item299)，精确 `2405.05967v1`。§§3.1–3.3/Fig.4 把拟合 paired teacher trajectory endpoint 与 conditional adversarial refinement 分开；§4 Tables 1–3 属于固定的 SD1.5/SDXL teacher、CFG 设定及分辨率，§4.4 单列训练速度。测试一步不抹去教师生成配对数据和训练判别器的成本，不外推其他语义覆盖。仅报告。

### [SoTeacher 增加 ImageNet 边界](https://arxiv.org/html/2206.06661v2)

[原榜 Replacement #342](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item342)，精确 `2206.06661v2`。对读 [前版 2206.06661v1](https://arxiv.org/html/2206.06661v1)。v1 已有 CIFAR-100/Tiny-ImageNet 下的一致性与 Lipschitz 约束，并有相同蒸馏框架。v2 §§3/5.1–5.2，Table 2 新列 ImageNet 教师/学生，学生的收益比部分小数据对照小。说明规模会改变 distillation headroom；不是全部理论重发，也不外推到 LLM 教师标注，留报告。

### [训练种子方差的逐类校准条件](https://arxiv.org/html/2304.01910v2)

[原榜 Replacement #354](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item354)，精确 `2304.01910v2`。对读 [前版 2304.01910v1](https://arxiv.org/html/2304.01910v1)。v1 §§4.4/5.2 已有 ensemble calibration 下的方差界和 ImageNet 配置，v2 §3.4 Def.2/Theorem 3 Eq.5 和 App.B.3 取消旧精确等式的零分布方差前提，改显式保留它对应的一项。ImageNet-V2 在 v1 已有，v2 §4.4/Fig.9 作证据边界不算新实验。训练到收敛时不相关不够证明每条误差完全独立，换成分布移位可增加额外方差。仅报告修订条件和对已有主张的边界。

### [DiffusionShield 的检测边界与多基线](https://arxiv.org/html/2306.04642v3)

[原榜 Replacement #360](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item360)，精确 `2306.04642v3`。对读 [前版 2306.04642v2](https://arxiv.org/html/2306.04642v2)。v3 §3.5 补统一度解释和 Fig.3 的受控曲线，§§4.5–4.6 与比较附录补容量/基线及低覆盖反例；仅记版权保护的检测指标与对应数据条件，不搬入训练输入设计或其他操作。作者在 CIFAR 系列等特定训练环境测 bit accuracy，要求区分是否见过标记、样本覆盖与生成指标。既非现实来源证明，也不保证训练数据或产物合法，留报告。

### [SlimPajama-DC 增加数据混合对照](https://arxiv.org/html/2309.10818v3)

[原榜 Replacement #376](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item376)，精确 `2309.10818v3`。对读 [前版 2309.10818v2](https://arxiv.org/html/2309.10818v2)。v2 的 RefinedWeb CC 配方为 DC-6，Table 5 中 41.0/35.1/64.7/26.2、均值 37.9 已在旧版，v3 仅改名 DC-7；较高训练损失与下游结果的旧现象也已见 v2 Fig.3。v3 Tables 3/5/6 新的 DC-6 是较多数据源的 330B token 组合，在 1.3B 模型的 Table 5 得均值 40.0；附加 MMLU 分项及随机猜测参考可另检。数据源、混合比例、去重与任务指标存在混杂，不由一次平均值推出多样性因果或全任务受益。仅报告新增对照。

### [DomCoder 的新增库内测](https://arxiv.org/html/2312.01639v3)

[原榜 Replacement #398](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item398)，精确 `2312.01639v3`。对读 [前版 2312.01639v2](https://arxiv.org/html/2312.01639v2)。v2 已有 API 知识和 CoT 引入代码生成，不重复收。v3 §5 评估与 Table 8 加入特定内部库函数补全测量，区分通用基准、库 API 与内部任务。没有逐仓库独立复现、训练污染证明或真实自动修复权限；只读普通代码生成比较，不涉及攻击性任务。仅报告。

### [非光滑训练修订加入优化器反例](https://arxiv.org/html/2401.08426v3)

[原榜 Replacement #413](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item413)，精确 `2401.08426v3`。对读 [前版 2401.08426v2](https://arxiv.org/html/2401.08426v2)。v2 原来已有 ReLU/Smooth CNN、梯度与 LASSO 反例。v3 App.C–F 与 Fig.5/Table 1 对固定 VGG16 L1 微调比较 RMSProp/SGD/Adam，近零重量比例不同于严格稀疏与收敛保证。局部反例足以要求验算，不能推断所有优化器或构造都不能优化非光滑程序。仅报告。

### [DP-ZOPO 的收敛上界勘正](https://arxiv.org/html/2402.07818v4)

[原榜 Replacement #424](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item424)，精确 `2402.07818v4`。对读 [前版 2402.07818v3](https://arxiv.org/html/2402.07818v3)。v3→v4 §4.4.2 Theorem 4.6 Eq.19 中三个原 `r·d·r_S` 项均移除最外层 `r`；v4 附录 Theorem A.5 的重述仍带旧因子，证明末公式则与正文一致。该版排版冲突仍需核条件和记号，不能在书中照拷通式或把文字修改视为新收敛证明。原有受测 DP 参数和 Tables 5/9 未形成新性能或隐私结论。仅报告。

### [Opera 批量至流式合成的证明加严](https://arxiv.org/html/2404.04743v2)

[原榜 Replacement #444](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item444)，精确 `2404.04743v2`。对读 [前版 2404.04743v1](https://arxiv.org/html/2404.04743v1)。v1 主体已有关系函数签名、合成和 51 程序试验。v2 App.A.1–A.4 对 Theorem 4.7/4.8/5.7/5.8 给基础状态和追加元素归纳，并公开模板求解的限制。仅保指定语义、状态字段、原函数可表达和条件成立时的终值对等；浮点数值、库调用、分布式故障和延迟未被该证明担保。仅报告。

### [PipelineFF 增加层内分类 objective 对照](https://arxiv.org/html/2404.08573v2)

[原榜 Replacement #448](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item448)，精确 `2404.08573v2`。对读 [前版 2404.08573v1](https://arxiv.org/html/2404.08573v1)。v1 已有 Single/All-Layers/Federated 流水与 MNIST 对照。v2 §§4.4/5.5–5.6/Figs.7–8、Tables 4–5 新加每层带小分类器的局部反传分支，不把它称为完全不用反传；CIFAR-10 新对照中一些 MNIST 分支不迁移。层间 pipeline、梯度覆盖、准确率及 wall time 分开，规模较小且没有大模型训练或跨机结论。仅报告。

### [IFDID 增加候选内的相似度加权](https://arxiv.org/html/2210.13829v3)

[原榜 Replacement #347](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item347)，精确 `2210.13829v3`。对读 [前版 2210.13829v1](https://arxiv.org/html/2210.13829v1)。v1 已有 IFDID 的典型候选约束，v2 已撤回。v3 §3.5 Eq.10/Fig.3 的 IFDID-SIMI 先用输入片段的近义项构造主题候选，再在该集合内用嵌入余弦相似度调整概率。CommonGEN、ROCStories、AdGen 中的多样性和质量各按原指标检查。相似度依赖表征，对候选的偏好会变，无法由此保证事实忠实或通用解码收益。 仅报告。

### [贝叶斯伪核心集的后验诊断](https://arxiv.org/html/2303.11278v2)

[原榜 Replacement #353](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item353)，精确 `2303.11278v2`。对读 [前版 2303.11278v1](https://arxiv.org/html/2303.11278v1)。v1 已有用对比散度优化贝叶斯伪核心集，§5.4/Table 3 也已测 ConvNet→ResNet/VGG。v2 §§4.4、4.8 新增 CIFAR10-C 常规扰动对照（Table 2）及后验质量诊断，§4.5 的跨骨干结果是此前对照的延续。结论依赖小规模图像任务和有限采样设置，未验证通用后验近似、隐私或安全特性。 仅报告。

### [信息瓶颈分析增加依赖噪声上界](https://arxiv.org/html/2305.08013v2)

[原榜 Replacement #356](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item356)，精确 `2305.08013v2`。对读 [前版 2305.08013v1](https://arxiv.org/html/2305.08013v1)。v1 已有两条信息不等式与独立噪声时的等式。v2 §3.2 Statement 3 加上 `I((X,Z);Y) ≤ I(X;Y)+h(Z)−h(Z|X,Y)`。解释到压缩表征时须保留精确恢复 `X=g(f(X,Z))`，且熵项有定义并有限。App.B 给协方差对应的高斯熵上界及加性独立条件下的下界；合成对照与 MNIST 是估计解释，已有旧实验不重计。结果不支撑通用精确互信息估计或确定性网络的因果归因。 仅报告。

### [解耦表征补干预与潜变量遍历对照](https://arxiv.org/html/2306.01213v3)

[原榜 Replacement #357](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item357)，精确 `2306.01213v3`。对读 [前版 2306.01213v2](https://arxiv.org/html/2306.01213v2)。v2 已有连续可辨识性主张、CausalCircuit 的 z1 干预及汇总 DCI。v3 App.B.3/Figs.6–8 给出其余三个 CausalCircuit 潜变量的干预示例，并以 iVAE 对照 CausalCircuit、Pendulum 和 Water Flow 的潜变量遍历。结果限给定因果图、已知监督标签及连续合成数据。App.B.4 仅提出离散流的扩展思路，无对应实测。 仅报告。

### [模型融合加测训练未见 MMLU 类别](https://arxiv.org/html/2310.01542v2)

[原榜 Replacement #382](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item382)，精确 `2310.01542v2`。对读 [前版 2310.01542v1](https://arxiv.org/html/2310.01542v1)。v1 已有专家输出融合。v2 App.B.1/Table 12 在融合器训练留出 57 类中的 5 类，并列专家平均及事后最优对照。表中结果并非各类同向，专家本身与这些类别的训练/能力覆盖未由此排除，结论限融合器和给定专家池的留类试验。 仅报告。

### [Grokking tickets 增加固定权重对照](https://arxiv.org/html/2310.19470v2)

[原榜 Replacement #389](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item389)，精确 `2310.19470v2`。对读 [前版 2310.19470v1](https://arxiv.org/html/2310.19470v1)。v1 已有稀疏 ticket、剪枝和权重范数对照。v2 §5.3/Fig.8/App.G 固定权重，对不同宽度的 MLP 比较从已记忆阶段或随机初始化中优化边选择。边本身仍经优化，模型及模运算任务固定；这组对照只支持给定设置下的权重与选择诊断。 仅报告。

### [TIM 增加较短时间步对照](https://arxiv.org/html/2401.11687v3)

[原榜 Replacement #415](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item415)，精确 `2401.11687v3`。对读 [前版 2401.11687v2](https://arxiv.org/html/2401.11687v2)。时序交互模块早已出现。v3 §6.3/Fig.4 单列模块新增运算，比较 CIFAR10-DVS 中加 TIM 的 6 个时间步与基线 10 步的准确率，并补 SDSA 骨干对照。这里的步数是配置中的 SNN 时间步，与训练轮数、优化器步数分开。时间步比例不能当作端到端耗时，算子开销、能耗估算和设备实测须分别核对。 仅报告。

### [平均奖励 actor–critic 扩展网格对照](https://arxiv.org/html/2403.11925v2)

[原榜 Replacement #439](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item439)，精确 `2403.11925v2`。对读 [前版 2403.11925v1](https://arxiv.org/html/2403.11925v1)。v1 §4.3/Fig.2 使用 5×5 受控网格，每回合 25 个样本，v2 改为 15×15、每回合 200 个样本。两版均为 300 回合。几何和采样预算都变了，不能用跨版曲线识别单因素效果。有限网格试验与有前提的收敛主张分别成立，不扩展到训练调度或任意环境的混合性质。 仅报告。

### [状态空间域泛化补充数据与验证对照](https://arxiv.org/html/2404.07794v2)

[原榜 Replacement #447](https://web.archive.org/web/20240510041406id_/https://arxiv.org/list/cs/new#item447)，精确 `2404.07794v2`。对读 [前版 2404.07794v1](https://arxiv.org/html/2404.07794v1)。v1 已有状态空间表示的抑制与掩蔽比较，PACS 结果早已出现。v2 §4/Tables 5、8 和 App.A.2/Tables 11–12 增加 DomainNet 结果，并扩充只用训练域选择/验证及骨干对照。数据、验证规则和骨干限制了范围，不能由此将收益泛化为架构本身的普遍因果。 仅报告。

## 5. 缺口与下一步

**本窗终态保留项。** 以下缺口不用于正面证据、Books 或无遗漏断言。新材料到达时按具体来源和角色定点重开。

- 腾讯混元整源、识别到的同身份及用户已停止的会议和论坛材料保持隔离。只在用户明确恢复或提供已授权的精确官方原件后重开相应条目；不以其他通道补停。
- [Gemini Flash alias](https://ai.google.dev/gemini-api/docs/changelog#05-10-24) 缺 05-10 生效与访问范围的同期公告或有日期的当时测试/发布说明。当前记录只保 alias 日期，受影响内容隔离在来源覆盖；取得同期授权材料才重开，05-14 公告另属其本窗。
- [MiniMax](https://www.minimax.io/blog)、[Seed](https://seed.bytedance.com/en/public_papers)、[OpenReview](https://openreview.net/) 的不完整日级内容只能支持实际可读切片。若提供同期可读一手材料、带独立日级日期的旧索引或可确认具体作品版本，定点重开相应来源；维持已停止的具名身份。
- 有限来源缺口不参与准入、Books 或完整覆盖声明。现无可执行余项。

## 6. 复核

复核者：/root/week_acceptance（非本报告作者）

结论：通过

- 独立核对 14 个每日来源、MLSys 与会议停点及三个表外候选来源的实际日期与身份。三份目标批次原榜字节相等，包含 528 个不同 ID；凌晨窗内的旧快照仍是 Thursday 一轮。DOI、OAI 只作日期交叉定位。对全部 52 个候选核原榜或官方工程工件、证据采用范围、Books 判断与 §3/§4 的一一对应。50 个精确 arXiv 对照和两个工程改动成立，其中 22 项深入、30 项标准、18 项重要修订不重计。
- 从全部 193 个 Replacement 的题名和信号分层复核，追加 26 组精确前后正文对读。原作者按复核恢复 N32、N77、N132 以及 R347、R353、R356、R357、R382、R389、R415、R439、R447，修正 R376 的旧 RefinedWeb 编号与新 DC-6、R424 的三项外因子和附录冲突、N138 的标签与补洞分责及 N292 的两路径端点。R363 旧版已有同一课程顺序实验，R471 保指标字幕纠正，N174 仅保 02-24 可见的作者身份。终验核 IFDID-SIMI 的新候选构造及 MAC 每回合样本口径。代表抽查另含 N1、N4、N17、N24、N67、N96、N108、N117、N188、N204、N248、N294、C301、C305、C306、C322、C330、R338、R340、R366、R394、R418、R435、R468、R482、R488、R489、R497、R502、R503。题录仅能说明范围，未把整张宽榜当作逐项深审。暂停与原件不全均留在 §5。
- 复用 `/root` 的 Books 写前和实际写后独立核对，并从当前 Ch43、Ch29 实际文件核源标记 `SF-2024-ARXIV-2405-05329` 和 `SF-2024-ARXIV-2405-05904` 及各自相邻完整论证。Runahead 的因果前缀、等待与回退，SliCK 的有限抽样、已观测示例固定和早停边界同各自原始证据；Ch43 另一节的 YOCO 段按其独立工件角色保留。两章暂存对象 `9ebd6fc19…`、`978858342…` 核同。其余 50 项仅报告。
- V3、3 份 Markdown 的 10 个本地链接与锚点检查、工作区及暂存区的聚焦空白检查均通过。
