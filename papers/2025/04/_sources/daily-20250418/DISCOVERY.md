# 2025-04-18 Daily：发现与首批准入

仅处理北京 2025-04-17，UTC `[2025-04-16T16:00:00Z,2025-04-17T16:00:00Z)`。本记录为作者材料，尚无独立签字。

## 原榜

[Availability](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250417040800)仅用来定位。[04:04:55Z 原样回放](https://web.archive.org/web/20250417040455id_/https://arxiv.org/list/cs/new)和[同日 13:32:47Z 实档](https://web.archive.org/web/20250417133247id_/https://arxiv.org/list/cs/new)实际均取到相同 2,059,696 B 解包内容，SHA-256 `20c95a4d05235b82b95d52080ad6895e93e028dd7f0ca419a06b0b326e756ee8`，页头均 Thursday, 17 April 2025；364 New、39 Cross、283 Replacement，合 686 个榜位，不等候选数。依[当期日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)换日、实际日头确认，不按条目提交时间；未用 Catchup。

第一遍 CS 主题按训练/RL/SFT、图检索/Agent、CPU/GPU 耦合和推理瓶颈、KV 持久化、压缩/解包及 diffusion 文本/世界模型的具体同义标题，读以下具名 New 全题摘；Cross/重要版本第二轮再核，不把任何宽榜变成逐项阅读。

## 首批准入交接

| 榜位与精确稿 | 准入命题及必须保的反侧 |
| --- | --- |
| New #4 [SFT or RL? v1](https://arxiv.org/abs/2504.11468v1) | 拟 3+2+2=7。用同一数据家族的 SFT/RL 比较区分推理轨迹外观、可验证任务与不同初始化；不能由轨迹词风推出内部推理深度。控制数据难度、RL 混合监督及推理预算，看到有效 SFT 反侧再定边界。 |
| New #37 [ReTool v1](https://arxiv.org/abs/2504.11536v1) | 拟 3+3+2=8。让真实计算工具结果进入多步 rollout，结果奖励决定何时还需执行。保冷启动、执行器、结果/策略 token 权限及外部调用预算；400/1080 步不能算等环境全费，更不照搬工具访问授权。 |
| New #40 [NodeRAG v1](https://arxiv.org/abs/2504.11544v1) | 拟 2+2+2=6。把关系、属性、摘要等异质对象按明确消费角色组织到图，不仅调 graph 查询超参；对照是否同索引成本/检索 token、judge 来源和端到端任务。 |
| New #70 [DFloat11 v1](https://arxiv.org/abs/2504.11651v1) | 拟 3+3+2=8。BF16 位表示上的无损变长编码而非低位量化，GPU 解包的索引/同步与临时驻留另计；恢复位值等价不是 kernel 顺序/任意整请求速度。容量受限 offload 对照与已常驻模型分开。 |
| New #119 [Climbing the Ladder of Reasoning v1](https://arxiv.org/abs/2504.11741v1) | 拟 2+2+2=6。用题目难度切分及错误位置区分学到格式与改善后段能力；不将 AIME 题集的事后分箱或成功率平台当普适规律。 |
| New #123 [CPU–GPU Coupled Inference v1](https://arxiv.org/abs/2504.11750v1) | 拟 3+2+2=7。operator 到 kernel 的 launch/queue 时间与不同 batch 的控制瓶颈换位，不能从两平台硬件变更隔离 NVLink 或 CPU 因果；保小批反退、fusion 与端到端风险。 |
| New #128 [Shared RAG-DCache v1](https://arxiv.org/abs/2504.11765v1) | 拟 3+2+2=7。用排队窗口先写共享 disk KV，跨实例重用并依赖请求身份/文档语义；不能把磁盘序列可读、自由文档拼接或高缓存命中当语义和端到端保证。 |
| New #153 [InferSave v1](https://arxiv.org/abs/2504.11816v1) | 拟 2+2+2=6。按时限和 workload 把 KV offload 放进 VM 选择，保 online/offline 的相反选择、定价与 GPU 实测校准差额，不拼跨负载省钱数字。 |
| New #332 [d1 v1](https://arxiv.org/abs/2504.12216v1) | 拟 3+2+2=7。masked 文本生成的可见性与轨迹 logprob 不同于 AR，critic-free 更新和 masked SFT 分开；核 ratio/概率近似与推理步数，不由 GRPO 名称签等梯度。 |
| New #364 [Trajectory Following v1](https://arxiv.org/abs/2504.12299v1) | 拟 2+2+2=6。参考轨迹条件与 stochastic 出界后重对齐不是同一观测/执行条件，比较调整前瞻和逆动力学；限定仿真、数据充足/缺数据的模型差异。 |

**代表排除。** #87 [TurboFNO](https://arxiv.org/abs/2504.11681v1)是 Fourier Neural Operator 与科学计算的专用融合，没有 Transformer 或基础模型证据；#347 [FLIP](https://arxiv.org/abs/2504.12256v1)当前只作待校准排除：用图像时序选择补一项测试，摘要虽有 caption 反侧，仍须核是否在同视觉条件/预算揭示可移植缺口，不能光因「benchmark」就排。#303 的材料超出本次可核主动系统范围，只留榜位身份，不复现、提炼进攻或自动化做法。

## 具名日源恢复线索

- [OpenAI Codex CLI 官方 npm](https://registry.npmjs.org/@openai%2fcodex)的首个版本 `0.1.4160940` 明确落本窗，独立 artifact；不得用其发布日期回推产品、系统卡和图像推理文章。官方直播为窗口内，但文本的 RSS 时标与首次可核同文档有边界证据不齐，[仅核具体家庭的前日报外留](../daily-20250417/SOURCES.md#已取的近窗原件)；不借邻窗重跑或改日期。下一步读固定 tag/npm 载荷的真实防护与工具调用接口，先不算技术候选。
- [FAIR 04-17 五项公开原文](https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)实读：Perception Encoder、Perception Language Model、Locate 3D、Dynamic Byte Latent Transformer 的相关条目与 Collaborative Reasoner 分类分别核原文的具体作品和先行稿；联发博客不是所有子论文的首次公开证明。窗边的 Locate 3D 刊卡时间冲突由更明确的同工件/官文事实处理，优先判本窗**公告**是否有独立技术增加。
- [Seed 官方 UI-TARS-1.5](https://seed.bytedance.com/en/blog/%E5%AD%97%E8%8A%82-seed-%E6%99%BA%E8%83%BD%E4%BD%93%E6%A8%A1%E5%9E%8B-ui-tars-1-5-%E5%BC%80%E6%BA%90-%E5%A4%9A%E9%A1%B9-benchmark-%E5%8F%96%E5%BE%97-sota-%E8%A1%A8%E7%8E%B0)标 04-17，实读开源说明、模型行为和最大步骤实验图的描述；这里不是初代 [论文](https://arxiv.org/abs/2501.12326)的日期。需定点核同日模型卡、grounding/任务成功、RL 新增披露与可审配置；不从 benchmark 榜分推出具体后训练方法或真实动作授权。

## 有界补检：New、Cross 与具名早稿

实际用原样合并 CS 榜按 `New 1–364`、`Cross 365–403` 的分类、标题和邻近变体回查；筛查视觉／多模态表征、视频与世界模型、Agent 评估和可靠性、对齐训练、上下文使用和推理。用列表 `dt→dd` 读下一块的完整题摘，而不是从标题/关键词直接决定。arXiv 事件日期由同日原榜确认，不用提交日。以下只交作者准入建议，尚不计入候选已独立通过数量。

| 原榜或具名同族 | 准入理由与反侧 |
| --- | --- |
| New #39 [REAL](https://arxiv.org/abs/2504.11543v1) | 2+2+2=6。把终局状态断言与问答评分分开，在可复位模拟器重复验证同一人机任务。保仿真与现实域差、初始状态、费用和判分覆盖。 |
| New #92 [VLM Embedding SAE](https://arxiv.org/abs/2504.11695v1) | 3+2+2=7。几何邻近不能代表模型真实共读；结合配对激活与方向相关的双证据，核罕用特征跨种子不稳。不可从分解代理证明因果。 |
| New #98 [Progent](https://arxiv.org/abs/2504.11703v1) | 3+3+2=8。用独立的执行前 guard 区分模型提案、允许动作及不满足条件时的处理；只收防御概念、授权与评估边界，不能从策略名称或所测 ASR 推任何实际沙箱安全，不复现攻防。 |
| New #140 [Explicit Rollback](https://arxiv.org/abs/2504.11788v1) | 2+2+2=6。以分开判断「是否返回」和「返回哪里」处理失败后恢复；必须核实验复位是否只是导航位置，不照写真实副作用交易回滚。 |
| New #166 [Goal-Directedness](https://arxiv.org/abs/2504.11844v1) | 2+2+2=6。用窄子任务能力作参照，拆能否完成与是否主动用能力达成目标；相关性不是模型意图变量或因果的识别。 |
| New #252 [Video Diffusion Attention](https://arxiv.org/abs/2504.12027v1) | 3+2+2=7。以注意力空间/时间扰动定位生成不同形态信息的消费位置；扰动改变采样轨迹和质量代理，不直接读出 model concept 或其他实现可用头。 |
| New #276 [RRPO](https://arxiv.org/abs/2504.12083v1) | 3+2+2=7。视频偏好先构造针对错因的负支，再旋钮分开段级反馈与逐 token 参考约束；不把组合消融当单项因果，保数据及训练条件。 |
| New #300 [ECD](https://arxiv.org/abs/2504.12137v1) | 2+2+2=6。把评估和解码偏移拆开，体现基于视觉上下文的待校准扣分；需查对照、偏移是否误杀长尾真实词及推理支路成本。 |
| New #301 [DocBlocks](https://arxiv.org/abs/2504.12140v1) | 2+2+2=6。整文/带上下文分块用同一训练任务组织，针对跨块指代、成本和上下文泄漏作区分；保文档翻译约束，不把所有长任务替成单一方案。 |
| New #347 [FLIP](https://arxiv.org/abs/2504.12256v1) | 独立准入 2+1+2=5，严格仅看同一推理器面对不同视觉表示的离线评估。v1 §§3.3.3/3.5 的同 Gemini 1.5 Pro 两条观察表示的条件差可检；不提供人机验证操作或复现，数据本身不作决策授权。[作者 ETH](https://disco.ethz.ch/members/aplesner)只给会议和月，[会方](https://open-foundation-model.github.io/)明确 04-28 workshop，实读[机构所挂正文](https://tik-db.ee.ethz.ch/file/8a691d09d6a1346c6972d37f7d9195c7/#page=1)仅有会场版标识，无更早可定日的实际公开证据；HF 索引的 04-16 不取代 v1 提交与公告分离。按本窗 v1 官榜核归属。 |
| New #348 [VGDFR](https://arxiv.org/abs/2504.12259v1) | 3+2+2=7。按运动改变 latent 时间粒度和合并时点以省 DiT token，需细节回退与相同视频 workload 的成本反侧，区分算力节省与信息仍保留。 |
| Cross #398 [Transformer Approximation](https://arxiv.org/abs/2504.12175v1) | 2+2+2=6。固定深度的函数类表示上界和依赖样本回归界是两件事；有容量随精度和总输入维度走的反侧，不能作为模型可训练或泛化的通用证明。确认主分类路径若有早稿信号。 |
| 表外：FramePack [窗内实际公开作者稿](https://web.archive.org/web/20250417095920id_/https://lllyasviel.github.io/frame_pack_gitpage/pack.pdf) | 3+3+2=8。近端完整帧、较低优先级历史通过不同 patch kernel 分配有限上下文，区别于统一下采样、整段丢弃；必须保实际最小粒度、尾部取舍和采样方向的独立效应。作者 PDF SHA `e9a1d17075a71cfce89e20476ff9a57e88ebf5cbe47799fa109575c1312a6385`，04-17T09:59:20Z 实见在窗（不是首发分钟），与后续 [arXiv v1](https://arxiv.org/pdf/2504.12626v1) 同核（[精确后来公告去重证据](../daily-20250419/DISCOVERY.md#具名版本归属和官发)只用来去重）。不移已有候选。 |

**主分类日期旁证。** Cross #398 亦在 [stat/new 04-17 11:41:30Z 原样回放](https://web.archive.org/web/20250417114130id_/https://arxiv.org/list/stat/new) New #23（实际 208,891 B，SHA-256 `87203fa63c8e886469b7d15fc4990ef90779e1ff7f3a249cf0ffd76b89643c7f`）；按两个真实标题和 ID 匹配，一稿一计。已核的 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2504.12175)为 `arxiv.content / findable / registered=2025-04-17T02:04:23.000Z`，与 v1 当期公告时间的组合亦在同一北京日，不把它当实际首发钟点；不扩统计主类为日级全榜任务。

**分层排除及未完成项。** 对新 #124 读全题摘：主要增量落在特定无标签三维实例分割任务的 object prior 组合，不在当前 VLA、动力学、控制或通用多模态表示接口；#191 的受控合成情节漏洞测试当前只能推出叙事任务检测，不认证一般推理；#346 同模态分类的防御表确有评估者是否按实际有损压缩器重新测时结论改变，#101 图文联合检测则是原文防御评价而非 Agent 授权。二者均按安全信号定点复核，只留防御统计和比较约束，不复现、不提取规避方法。#104 的分布采样和推导可在人工数据上解释，学科应用不纳入；第二批证据见 [书面作者意见](NEW_EVIDENCE.md)，具名 Replacement 仍独立接续。不将明确已排条目扩成原榜遍历，不由本节先签整日。
