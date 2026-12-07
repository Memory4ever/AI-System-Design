# Daily Research — 2024-11-01

**规范：** V3
**窗口：** 2024-10-31 ～ 2024-10-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T17:25:00+08:00

## 1. 结论

19 个确定落窗的候选家族（17 个 arXiv、两个机构发布）已完成相应证据审阅与独立复核。COMAL 补入 Ch31：可以用正则稳定每轮求解，却不必把带固定正则的博弈当成最终目标。TOMATO 和联邦低秩聚合的核心判断已由现有章节承载。OSCA 与 Anthropic 的结果分别提醒：存在一个可通过 verifier 的候选不等于系统会正确选择；整个模型、工具与环境的评估不能归功于底模。具名早件和实际首发缺口另列，未计入候选。没有将作者实验写成独立复现。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 目标日期与邻项，ChatGPT Search 发布入选 | 已检查 | RSS 是本次公告日期的依据，不支持未披露的检索实现 |
| SRC-ANTHROPIC | [同期 News 序列](https://web.archive.org/web/20241102224151id_/https://www.anthropic.com/news)、Research/Interpretability 窗口附近卡片；恢复 [SWE-bench 原文](https://web.archive.org/web/20241030190919id_/https://www.anthropic.com/research/swe-bench-sonnet) 入选 | 已检查 | 当前同路径标 2025-01-06，不用它反推 2024 年正文；官方研究邻界及缺段见台账 |
| SRC-GOOGLE-AI | [Google Research 10 月博客](https://research.google/blog/2024/10/)末条 10-28，DeepMind/Research 官方域名近窗检索；定点 Waymo EMMA | 受阻 | EMMA 日期受限，旧 Publications 日档未恢复；仅指定 OpenReview 项暂停 |
| SRC-META-AI | [FAIR 10-31 机器人公告](https://ai.meta.com/blog/fair-robotics-open-source/)与 [publication 历史切片](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=12&sort_by=relevance)，同批旧制品和最早可查公开事件 | 受阻 | 视频和可核官仓活动均已跨北京午夜，Blog/原件没有可核实的当窗界；详 §5 |
| SRC-QWEN | [旧 Qwen Blog p5](https://qwenlm.github.io/blog/page/5/) 2024 近窗连续段，09-19 Qwen2.5 与 11-12 Coder 是可见相邻项 | 已检查 | 该归档页与相关具名发布范围内未确认本窗新增事件 |
| SRC-DEEPSEEK | [API 更新历史](https://api-docs.deepseek.com/updates/) 2024 年底日期段，09-05 v2.5 与 12-10 v2.5-1210 为可见相邻条目 | 已检查 | 仅该版本与主线入口，不将索引未列等同于所有渠道无事件 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 和 [官方 GitHub](https://github.com/MoonshotAI) 近窗线索，所见新站历史页从 2024-09 跳到 2025-02 | 受阻 | 目标日期旧技术研究目录未恢复；不是零命中结论 |
| SRC-TENCENT-HUNYUAN | 用户暂停全源及相关不可分方法、资料；未访问、未使用替代入口 | 受阻 | 用户解除暂停才重开 |
| SRC-ZAI | [Research p2](https://www.zhipuai.cn/zh/research?page=2)最早到 2025-12-07，及 [官方 GLM-4 旧历史](https://github.com/zai-org/GLM-4/blob/main/README_20240605.md)显示 Voice 10-25 已开放 | 受阻 | 目标日期历史 Research/News 原档未恢复 |
| SRC-BYTEDANCE-SEED | [官方 2024 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)与 Blog 后端分页；可见近界 10-27/11-04 论文、10-11/12-12 Blog（北京） | 已检查 | 这是可见目录的日期切片，后台标总数大于返回条目数，不外推未见渠道 |
| SRC-BAIDU-ERNIE | [文心 Research](https://ernie.baidu.com/zh/research/)最早到 2025-06-30；本窗具名的 [千帆搜索计费说明](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Ym1908cg6)不披露新模型机制 | 受阻 | 旧论文/技术公告 2024 日档未恢复；计费变更不等新增检索策略 |
| SRC-XIAOMI-MIMO | [小米 MiMo 官仓](https://github.com/XiaomiMiMo/MiMo/blob/main/README.md)；注册清单里的 MiMo-7B 公开发布于 2025 年 4 月 | 不适用 | 仅指 MiMo 公开项目，不判断小米所有模型研究 |
| SRC-MINIMAX | [英文 News](https://www.minimax.io/news)、[中文 News](https://www.minimaxi.com/news)与 [2024-12-07 中文站快照](https://web.archive.org/web/20241207232637id_/https://www.minimaxi.com/news)，定点 Video-01 原发布 | 受阻 | 旧快照未给可核的 10 月研究目录；Video-01 原发布标 08-31 |
| SRC-ARXIV | [10-31 官方 CS 榜回放](https://web.archive.org/web/20241031161237id_/https://arxiv.org/list/cs/new)，同页 395 New、69 Cross、418 Replacement；[主题路由、停点与日期日志](../_sources/daily-20241101/DISCOVERY.md#arxiv-公告与停止位置) | 已检查 | 882 是检索边界，不是全文队列；既知日期冲突按 §5 隔离，未用 Catchup |
| SRC-OPENREVIEW | 仅具名恢复 [TokenFormer](https://openreview.net/forum?id=oQ4igHyh3N)、[COMAL](https://openreview.net/forum?id=ZPPLKEnrPf)的公开历史，不扫投稿档 | 受阻 | 403 verification challenge，无可用较早正文证明；不进入用户暂停的指定材料 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [RuleRAG v1](https://arxiv.org/html/2410.22353v1) | 2024-10-31 | 同一关系规则分别约束检索方向和生成解释，按单规则检索再合并；2+2+2=6 | 标准完成 | 仅报告：关系规则可用的特定评估，非开放检索原则保证 |
| [Boundary Conditional Diffusion v1](https://arxiv.org/html/2410.22380v1) | 2024-10-31 | 让离散 readout 的决策区边界参与连续扩散轨迹，前后过程不能各自选噪声表；2+2+3=7 | 深入完成 | 仅报告：离散表示与采样轨迹耦合的受限实例 |
| [LRAM v1](https://arxiv.org/html/2410.22391v1) | 2024-10-31 | Action backbone 的持久递归状态换掉每步历史访问，在不同角色的计算与交互预算下验证；2+2+2=6 | 标准完成 | 仅报告：受限模拟动作负载，不是机器人部署证明 |
| [Image2Struct v1](https://arxiv.org/html/2410.22456v1) | 2024-10-31 | 图转结构可有多个正确表示，重渲染作为可运行的评价读口，结构真值单独保留；2+1+2=5 | 标准完成 | 仅报告：具体渲染协议下可比，非通用结构等价 |
| [OSCA v1](https://arxiv.org/html/2410.22480v1) | 2024-10-31 | 多配置样本覆盖能补纯配置盲点，需要分别比较均匀配额、学得配额和选择器；2+2+3=7 | 深入完成 | 仅报告：样本配额，不证明端到端资源或最终选择收益 |
| [Consistency Diffusion Bridge v1](https://arxiv.org/html/2410.22637v1) | 2024-10-31 | 对耦合端点学习同一概率流轨迹的首状态，分离蒸馏与从配对数据直接训练；2+2+2=6 | 标准完成 | 仅报告：固定桥与图像负载的单/少步设计实例 |
| [Sirius-Fleet v1](https://arxiv.org/html/2410.22689v1) | 2024-10-31 | 冻结未来预测器、滚动更新异常读口和控制策略；人类接管另有权限；2+2+2=6 | 标准完成 | 仅报告：有限真实与模拟结果，不改变控制安全边界 |
| [In-context vs In-weight Learning v1](https://arxiv.org/html/2410.23042v1) | 2024-10-31 | 将上下文可靠性与权重所见频次作交叉干预，区分理想门控和训练实际选择；2+1+2=5 | 标准完成 | 仅报告：显式二路模型及小型语言模型记忆设定 |
| [BUZZ v1](https://arxiv.org/html/2410.23079v1) | 2024-10-31 | 用分段代表替代跨长历史的全局竞争，区分新旧两批所用淘汰步幅；2+2+2=6 | 标准完成 | 仅报告：特定缓存容量和长文负载的压缩策略 |
| [Federated LoRA Bottlenecks v1](https://arxiv.org/html/2410.23111v1) | 2024-10-31 | 将服务器聚合量恢复为实际权重后再选客户端梯度低秩表示；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 聚合对象与通信](../../../../books/part-04-training-system/30-lora.md#联邦与个性化先定义聚合对象再核通信) |
| [Kinetix v1](https://arxiv.org/html/2410.23208v1) | 2024-10-31 | 以可批处理、可组合的物理任务发生器给 online RL 供多任务预训练，再分开测目标适配；2+2+2=6 | 标准完成 | 仅报告：2D 合成环境覆盖和有限任务反侧 |
| [OS-ATLAS v1](https://arxiv.org/html/2410.23218v1) | 2024-10-31 | 把跨平台屏幕定位监督和语义相容的动作类型作为两个可独立消融的接口；2+2+2=6 | 标准完成 | 仅报告：GUI 评价与数据覆盖，非可执行权限或开放域安全 |
| [COMAL v1](https://arxiv.org/html/2410.23223v1) | 2024-10-31 | 用当前策略重定心的正则子博弈迭代，区分局部稳定工具与最终原始博弈目标；3+2+3=8 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 移动锚点与原偏好均衡](../../../../books/part-04-training-system/31-rlhf.md#reverse-kl-会把找到高奖励收缩成单一路径) |
| [$100K or 100 Days v1](https://arxiv.org/html/2410.23261v1) | 2024-10-31 | 更少设备可在所测小规模下减少总 GPU-days 却延长工期，省显存也可经更大 microbatch 提高吞吐；2+2+2=6 | 标准完成 | 仅报告：单节点短步测量与外推，不修正通用训练预算 |
| [TOMATO v1](https://arxiv.org/html/2410.23266v1) | 2024-10-31 | 将单帧可答、同批帧的顺序、挑帧带来的信息泄漏分别测量；3+1+3=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 时序输入消融](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要) |
| [SlowFast-VGen v1](https://arxiv.org/html/2410.23277v1) | 2024-10-31 | per-episode 临时适配状态和跨 episode 慢更新分开，替代单靠近邻视频条件；2+2+2=6 | 标准完成 | 仅报告：生成视频与几何代理的有限证据，非环境真值或可执行控制 |
| [Provable Diffusion Acceleration v1](https://arxiv.org/pdf/2410.23285v1) | 2024-10-31 | 对指定二阶随机 reverse sampler 分开限制离散和 score 估计误差，改变 TV 精度所需步数关系；2+1+3=6 | 标准完成 | 仅报告：有限二阶矩及 L² score 误差下的迭代界，不是 GPU 性能 |
| [ChatGPT Search 首发](https://openai.com/index/introducing-chatgpt-search/) | 2024-10-31 | 从单独搜索原型推进到可由模型选择或用户显式发起的 ChatGPT 搜索路径和来源读口；2+2+2=6 | 标准完成 | 仅报告：可见交互和发布声明不揭示排名或生产性能 |
| [Claude 3.5 Sonnet SWE-bench 原发布](https://web.archive.org/web/20241030190919id_/https://www.anthropic.com/research/swe-bench-sonnet) | 2024-10-31 | 评分必须同时识别底模、scaffold 与 runner，具体区分自报完成、hidden-test 失败及 grader 环境事故；2+2+2=6 | 标准完成 | 仅报告：原发布场景和口径，不以 49% 单独归因底模或接口 |

## 4. 证据与知识整合

### [RuleRAG v1](https://arxiv.org/html/2410.22353v1)

§§2–5、7、附录 A.8：将问题中的关系与规则首部匹配，每条规则单独与原问题引导检索，再汇合文档；生成器也拿到相关规则和引用文档。DPR/Llama2-7B 的五个规则感知任务比较无检索、标准 RAG、规则 ICL 和微调分支，检索 Recall@10 与答案 EM 分报。错误分析显示规则例外之外还有检索和生成失效，规则与命中不等于可验证的逻辑链；任务从已知关系构造且需维护规则目录、额外检索与上下文成本。

### [Boundary Conditional Diffusion v1](https://arxiv.org/html/2410.22380v1)

§3 先用 readout 判定连续点属于哪个 token/categorical region，用两类分数相等定义边界并估计噪声轨迹的交点；再按交点重参数化前向路径，逆向与该噪声过程对齐。§4 Table 2 在 IWSLT14 的 Difformer 基线、只调前向、前后均调是 31.58/33.02/33.42 BLEU；WMT16 上同一表的 optimal transport 分支反而更高（33.65 对 33.15）。§5 的离散图像对照对编码方式敏感，带 AR 重排的语言对照还另付候选代价。可保留的是类别边界和路径联合设计，不是任意连续生成优于 AR 或零开销的结论；未核生产 wall time。

### [LRAM v1](https://arxiv.org/html/2410.22391v1)

§3.2、§4.2–4.4 比较离线行为序列的 Transformer、xLSTM 等骨架。递归路径留固定尺寸状态；带 KV cache 的完整注意力每新步仍读随历史增长的 KV。432 个训练任务与 37 个留出任务的能力读口、以及运行时比较是不同证据。后者只在 A100 40 GiB、约 206M 且匹配块数及参数量、torch.compile、FlashAttention 对自定义递归 kernel 的 Atari Freeway 测量；报告稳态交互（含模拟器但弃首 episode），非真实执行器 P99、传感链或长历史内容无损。

### [Image2Struct v1](https://arxiv.org/html/2410.22456v1)

§2、3.2、4.2–4.3、6.1：网页、公式和乐谱分别用固定 renderer，生成结构经过抽取、补头及部分修复，分别观察编译成功率、像素或感知分与已知结构上的 edit distance。作者在小规模错配基材样本上观察到文本保留而位置、颜色、对齐出错。渲染输出与源图相似不等结构或声音语义相同，持续更新也不能证明训练污染为零；任何实现采用都仍需隔离执行、固定 renderer/后处理版本和时点分母。

### [OSCA v1](https://arxiv.org/html/2410.22480v1)

§3–4.4 由同分布训练题估计各配置在每题的通过率，在给定总采样数下求离散配额；比较默认纯配置、挑过的最优纯配置、均匀混合和学习混合。LiveBench 上均匀混合未必优于选好的纯配置，Table 3 的高预算语言子集最优纯仍高于学习混合；低样本拟合也会伤大预算泛化。`pass@C` 测至少一条被二值 verifier 判对，不等可部署 selector 在无 oracle 时选对；各配置一条样本并非同 token、费用或墙钟。保留配额思路、验证器可用性和费用边界，不扩展到其他任务复现。

### [Consistency Diffusion Bridge v1](https://arxiv.org/html/2410.22637v1)

§3.1–3.4 与 §4.1–4.2 用参考扩散的端点条件 ODE，训练跨时间点的一致映射；蒸馏消费冻结 score 网络，直接训练用配对端点形成条件 score 估计。Tables 2–3 同噪声表和网络，对照第一阶桥 ODE，在图像翻译与修补对等 FID 比较 NFE；两者是函数调用数和分布指标，另付训练及每次执行成本。原文承认优化数值稳定性和更大复杂负载未核，不把一步/两步定义本身视为输出保真或已测时延。

### [Sirius-Fleet v1](https://arxiv.org/html/2410.22689v1)

§3.2、§4 Figs. 6–7、附录 §6.2：未来 latent predictor 冻结，部署中按最近接管标签更新 failure predictor，OOD 聚类用新样本拓宽覆盖，同时单独训练策略。以预测异常发出接管请求，不让预测拥有动作执行权。RoboCasa/Mutex 的组合表现和监控/干预读口有受限比较，但包含人类执行回合，不是自主成功率；采样预算、阈值校准、真人在线与错误报警仍须验收。

### [In-context vs In-weight Learning v1](https://arxiv.org/html/2410.23042v1)

§2.2–2.3 理论先构造按测试误差选分支的 oracle，再比较只能见训练 loss 的可学门控；权重所见类别频次与上下文相关样本可用性分开变化。§3 合成/Omniglot 与 §4 Gemini Nano 1 约 1.8B 的少数受控记忆问答，只说明语境证据与已记住关联的竞争会改变读出；不从显式两路代理反推所有 Transformer 内部都实现同一 gate，也不把小样本覆盖作为可靠性认证。

### [BUZZ v1](https://arxiv.org/html/2410.23079v1)

§3.3 的固定头 sink、近端窗口和中段 hive 分责；每个 hive 只留局部重磅项，新旧条目在缓存到阈值时用两份步幅。§4 以 Llama2-7B 为主，在摘要、10-doc QA 与困惑度上同 H2O、StreamingLLM、窗口和完整注意力比较；任务各有调参。§B.2 明确没有实证兑现其理论逐历史淘汰复杂度的实际 latency。中段稀疏和阈值越界的元数据、gather、位置及可见历史都需核，A100/L4 上的任务结果不签发 TTFT/TPOT 或多租户承诺。

### [Federated LoRA Bottlenecks v1](https://arxiv.org/html/2410.23111v1)

§3.2–3.5、§4.3–4.5：局部低秩参数化限制单客户端学习方向，独立因子的平均也不等各权重增量的平均。FedFTG 在本地低秩化梯度/optimizer 表示，但服务器对实际模型权重聚合。TinyLlama/Gemma-2B 的 Dolly-15K 和有限人为 non-IID 客户端对照提供 BLEU/ROUGE 证据，不独立控制全部字节/调参预算，不证明隐私、真实端设备总时延或异构目标的全局收敛。Ch30 已明确逐因子统计、有效更新聚合与通信不是同一接口，不从这组小尺度数据增加一般性能规则。

### [Kinetix v1](https://arxiv.org/html/2410.23208v1)

§§3–6、8：可组合 Jax2D 任务描述与并行模拟为 PPO 提供可用 step 吞吐；按可学习性抽取训练 level 再对未见手工关卡测 zero-shot/finetune。Fig. 3 多 seed 与 §6 的从零训练对照表明部分稀疏/欺骗性目标可以从已有策略受益；也是预训练环境分布、探索 warm start 与预算共同影响，有限 2D symbolic state 结果不能代替真实接触、视觉或安全控制。

### [OS-ATLAS v1](https://arxiv.org/html/2410.23218v1)

§§3.1–3.3 将截图 grounding 预训练与动作数据适配分开，先规范各平台动作类别再混合，避免把名称不一致当成新语义。§4 Table 2/Fig. 4 的 ScreenSpot 比较及 Web-only 消融显示跨设备数据本身影响定位泛化；目标定位不等任务完成，像素坐标和类型输出不拥有执行权限或环境状态真实性。不复现行动流程或推断开放环境里可自动安全操作。

### [COMAL v1](https://arxiv.org/html/2410.23223v1)

§2.2–3.3 与附录 B 将非传递偏好写为固定上下文分布上的对称零和博弈。用当前策略为参考解正则子博弈，到下一轮才重定心。Theorem 1 的原博弈 last-iterate 结论要求相应支持集一致、偏好关系及精确子问题条件；不能将固定参考的正则均衡当作同一结果。§5/App H 的 Qwen2-1.5B 与最多 42 轮 UltraFeedback 指令实验用同一个 Llama-3-OffsetBias-8B 生产偏好和在 AlpacaEval 格式上评判；有限轮近似 INPO、偏好代理选择和在该 evaluator 上最后一轮改善都不等人类偏好全域收敛、安全或赢任意策略。

Ch31 实际写入在原固定参考和两种一般偏好分支之间；非写入者核了两段及相邻 GBPM、HRC 论点，确认没有把受限收敛移给有限轮训练。

### [$100K or 100 Days v1](https://arxiv.org/html/2410.23261v1)

§3.2、§4/Table 1、§Limitations：单节点分别测三次 forward/backward 与 optimizer step，用合成输入、最大可行 microbatch、梯度累积，线性外推完整训练步数。作者在 Pythia-1B 上比较小单节点 A100 配置的外推与原训练配置，工期和总设备时间反向排序；不是在同一机器重跑完整 Pythia。省显存可扩大 microbatch，但单 GPU 试验中的这些省内存方法反而降低吞吐。没有完整数据面、I/O、故障和跨节点通信成本，不能作复现排期承诺。

### [TOMATO v1](https://arxiv.org/html/2410.23266v1)

§§3、5/Table 5、6/Table 7 分别比较多帧与单帧、同一 16 帧打乱与保持顺序、手选单帧与随机单帧。TOMATO 单个协议下 `gpt-4o-2024-08-06` 对同一帧集从 25.8%（乱序）升到 37.7%（有序）；总表中人类全视频 95.2%、人类帧输入 79.7%、最佳受测 `Qwen/Qwen2-VL-72B-Instruct-AWQ` 37.9%（checkpoint 仓名见 Appendix A.1/Table 9，不能替原文补 revision SHA）。不能把人看全片与模型看 sampled frames 的 57.3 个百分点全归于“时序推理”。Ch66 已将同题单帧、乱序、可见证据和原分母列为验收条件；不用新 benchmark 名称覆盖原度量。

### [SlowFast-VGen v1](https://arxiv.org/html/2410.23277v1)

§§3.1–3.4、4.1–4.2、5：预训练的条件扩散学习通用视频先验，生成各段过程中给当前 episode 单独拟合 temporal LoRA 以保留远端信息；跨 episode 的慢更新另有选择与训练。Table 2 比较无临时 adapter、无 loop 和完整路径，在 RLBench/Minecraft 以轨迹代理距离与视频 FVD 计，不是环境真值或真实任务控制。推理中增加训练与状态清理开销，输出回写还可能固化幻觉；Ch25 已区分 test-time 适配与真观察，无需用两任务结果改这条取舍。

### [Provable Diffusion Acceleration v1](https://arxiv.org/pdf/2410.23285v1)

精确 PDF §§2.2–3.2、§5：指定 reverse 随机核使用二阶近似修正与特定噪声/步长；把 TV 上界分成离散项及学习到 score 的误差项。有限二阶矩、全步平均 L² score 误差足够小且按该调度执行时，离散项可导出约 `\~O(d^{5/4}/√ε)` 的步数而非同类基本界 `\~O(d/ε)`。结论以正文的 `p(X₁)` 与实际采样器条件为准；不是任意近似 score、固定真实 ε 或 wall clock/等质量模型对比。PDF 首页标 2024-10-31，与归属公告一致；HTML 重编页的后日期不是再次公开原件。

### [ChatGPT Search 首发](https://openai.com/index/introducing-chatgpt-search/)

官方 RSS 把发布锁定在 `Thu, 31 Oct 2024 10:00:00 GMT`。当时的公告分别披露模型按问题决定是否搜索、用户可显式启动、结果附链接与 Sources 入口，并称搜索模型为 GPT-4o 微调变体，后训练使用包括 o1-preview 输出蒸馏的合成数据。它没有写来源排序/改写策略、召回失败条件或成本，且标于正文顶部的 2024-12 和 2025-02 开放范围更新不是本次首发证据；不以出处链接保证事实或版权。

### [Claude 3.5 Sonnet SWE-bench 原发布](https://web.archive.org/web/20241030190919id_/https://www.anthropic.com/research/swe-bench-sonnet)

取 2024-10-30 19:09 UTC 已可见的原文 §Results/Challenges，而不是现行 2025-01-06 页面。受测系统是模型、工具 scaffold、隔离任务环境和 hidden tests 的组合；49% 对其列出的旧 33% 与此前 45% 只作文章中的协议数字。原文指出安装补丁重复应用等 runner 事故和 agent 自报成功未通过判分的差异，部分成功运行达数百轮、超过 100k tokens；未获得等预算单变量消融或测试环境重放，不将提升数写成底模收益、服务成本或漏洞修复指南。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；仅取得指定原件或权限时重开对应切片。

- 本窗不采用的日期/原件：Tokenformer 的作者技术页、现代 Hopfield 容量研究的同机制及实验工件早于本窗；若要重开，只核正式正文的可证增量与日期。EMMA 主站回放和 careers 时间字段不一致；需更早确切 Waymo 正文/PDF 发布记录。Meta 同批 Sparsh、PARTNR、Digit 360/Plexus 需可锁定到北京时间自然日的已公开官档、精确数据/权重发布或作者制品；不以跨窗视频倒推。见[日期日志](../_sources/daily-20241101/DISCOVERY.md#机构日期与邻界)。
- 旧历史目录缺段：Google Research Publications、Kimi、Z.ai、百度 ERNIE、MiniMax 当期公开目录欠缺。找到全日/近窗官方列表或留存回放时只重开对应来源，不以当前网页和站内检索的未命中支持无遗漏。
- 用户暂停腾讯混元全源及不可分材料；Google/OpenReview 的指定单项也暂停，不查正文或镜像。AI for Science 不在本窗范围。

## 6. 复核

复核者：主任务日级复核（与 `nov01_author` 分离）；Ch31 实际改动由非写入者 `nov01_author` 写后复核。

结论：通过

核对 19 个家族的贡献、证据条件及处置，重查公开榜三段与确切版本，抽检 #1、#2、#16、#36、#38、#101、#369、#397、#402、#882 的主题和准入，安全信号 #124/#198/#551/#706 不展开操作，#764/#828 的撤回不入选。查明 #450 的同核心实验工件早于本窗，未以正式发表重计；修正初稿总数与 Pythia 工期外推表述，区分 TOMATO 的同帧乱序和人类全视频分母。核 Ch30、Ch66 已有命题和 Ch31 实际段落，不把作者实验泛化为生产能力。未逐一审阅非项目相关身份或全部版次；覆盖以 §2、§5 的边界为准。V3、Markdown 与差异检查通过。
