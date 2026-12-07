# Daily Research — 2025-08-30

**规范：** V3
**窗口：** 2025-08-29 ～ 2025-08-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-24T09:36:40+08:00

## 1. 结论

已恢复 arXiv 当日 CS 官方原榜：439 New、45 Cross、256 Replacement，740 个唯一 ID，不是审阅分母。通过日级验收的 38 项包括 34 篇 New、3 次重要修订和 1 次官方公开披露：2 项整合 Books、9 项已有覆盖、27 项仅报告。两条值得保留的设计边界是：固定维数的单向量未必能表达目标相关集合；局部蒸馏、采样或校准收益必须与额外训练、评分及部署成本分开。外部证据缺口见 §5，不计作来源覆盖通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [08-31 Research Index](https://web.archive.org/web/20250831102221id_/https://openai.com/research/index/)、[08-15 Publication](https://web.archive.org/web/20250815020139id_/https://openai.com/research/index/publication/)、[09-10 Release](https://web.archive.org/web/20250910181618id_/https://openai.com/research/index/release/)及 [Realtime 官方公开活动](https://www.youtube.com/watch?v=nfBbmtMJhX0)均实际可读；直播 UTC 时间落本窗。 | 受阻 | 已核具名公开披露，缺目标日同期 Publication 切片；直播不证明正文首时或每租户服务可用。 |
| SRC-ANTHROPIC | [08-29 Research](https://web.archive.org/web/20250829073149id_/https://www.anthropic.com/research)及[窗后原页](https://web.archive.org/web/20250830201512id_/https://www.anthropic.com/research)实取，最新具时标条目仍是 08-27 教育观察；09-17 事后报告不算本窗。 | 已检查 | 只签可见的 Research 两帧和具名报告，不以事故时间补发布日期。 |
| SRC-GOOGLE-AI | [月度 Blog](https://research.google/blog/2025/08/)、[08-29 Pubs](https://web.archive.org/web/20250829044059id_/https://research.google/pubs/)与[09-01 DeepMind Blog](https://web.archive.org/web/20250901015551id_/https://deepmind.google/discover/blog/)均实取。 | 受阻 | Pubs 正式题—日对未恢复；已试当前年份参数和原域题名补检，不把博客日期当论文流。 |
| SRC-META-AI | [FAIR Publications 历史日期组](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=7)实见 08-22／09-02 夹窗，[Engineering 当窗过滤](https://engineering.fb.com/wp-json/wp/v2/posts?after=2025-08-28T16%3A00%3A00Z&before=2025-08-29T15%3A59%3A59Z&per_page=20&_fields=id%2Cdate_gmt%2Ctitle%2Clink)实取空。 | 已检查 | 范围是所见研究目录的日期组及工程站日期查询。 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/)日期所见 08-19 与 09-23，Qwen-Image 具名默认分支日期 API 实取空。 | 已检查 | 只签这两个子流，不能代别的托管产品和制品。 |
| SRC-DEEPSEEK | [官方研究目录](https://www.deepseek.com/en/news/)研究条目 05-14／10-21 夹窗，新闻有 08-21 V3.1 与 09-22 版差；[API 日志](https://api-docs.deepseek.com/updates/)复核 08-21 产品事件，DeepSeek-V3 具名默认分支日期 API 当窗空。 | 已检查 | 不把产品日志、论文目录或单个仓互相代签。 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog)的 08-22／09-05 夹窗，Kimi-K2 默认分支日期查询为空。 | 已检查 | 限官博及固定仓，不替其余公开子流。 |
| SRC-TENCENT-HUNYUAN | 用户明确停查，0 次请求。 | 受阻 | 不访问或替代，只在用户解停后重开。 |
| SRC-ZAI | GLM-4.5 具名默认分支当窗空，Research [第 2 页](https://www.zhipuai.cn/zh/research?page=2)／[第 3 页](https://www.zhipuai.cn/zh/research?page=3)可读，但最早同时停在 12-07。 | 受阻 | 08 月 Research 原始目录缺，只等目标日官方论文/历史目录。 |
| SRC-BYTEDANCE-SEED | 英文论文与 Blog 官网 API 首屏各 18 条、已夹窗；[独立抽核](../_sources/daily-20250830/INDEPENDENT_SOURCES_READBACK_20261124.md)按日期读至两个流的末页，可见 85／40 条，无目标日条目；Seed-OSS 具名默认分支日期查询为空。 | 已检查 | 只签实际返回的两个日期流和具名仓，不用服务总数差推未见条目的内容。 |
| SRC-BAIDU-ERNIE | [官网研究目录](https://ernie.baidu.com/research/)的 08-14／09-12 夹窗；旧日著录的 [commit](https://github.com/PaddlePaddle/ERNIE/commit/464faac9b46bdf41ba1e2bebffa41c1a1bf9c545)只见删除未消费参数等变化，关联 PR 为 09-01 合并。 | 已检查 | PR 详情 API 403 已停，不能从 commit 日期推分支公开、训练一致性或正式合并日。 |
| SRC-XIAOMI-MIMO | [官网 Paper 目录](https://mimo.xiaomi.com/#paper)实读八项，06-04／09-19 夹窗；MiMo-VL 具名默认分支当窗 API 空；官方旧 Blog 仅定位到 12 月。 | 受阻 | Paper 切片可复查，历史 Blog 需目标日技术原件，不由空仓推机构无公开。 |
| SRC-MINIMAX | English News 第 5、6 页各实取 6 条后停止，具名中英文产品公告只给接口选项不含方法；M1 具名默认分支实取空。 | 受阻 | 中文旧技术切片、Agent Tech 旧目录仍缺，不以英文消息代研究域。 |
| SRC-ARXIV | [官方原榜、独立原件校准](../_sources/daily-20250830/INDEPENDENT_ENTRY_20261123.md)、[具名尾批](../_sources/daily-20250830/INDEPENDENT_TAIL_20261123.md)和[分主题第二轮](../_sources/daily-20250830/TAIL_CALIBRATION.md#有界主题复查容易被第一轮漏掉的题摘)分别记录分母、版差及易漏题摘；三条重要修订与三个普通改版分开。 | 已检查 | 限原榜分层抽查、24 个具名题摘与候选版差；不声称逐篇审 740 项；不用 Catchup。 |

各入口、日期条件及精确快照指纹见[作者来源记录](../_sources/daily-20250830/SOURCES_FIRST_20261123.md)及[独立抽核](../_sources/daily-20250830/INDEPENDENT_SOURCES_READBACK_20261124.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Predictable LLM Serving v1](https://arxiv.org/html/2508.20274v1) | 2025-08-29 | 实例算力划分和共享 I/O 干扰须分责；2+2+2=6 | 标准完成 | 仅报告：局部尾延迟和吞吐对照不形成 Ch56/63 的新部署承诺 |
| [Incremental Learning v1](https://arxiv.org/html/2508.20344v1) | 2025-08-29 | 对称矩阵因子化下，小初始化可分离不同谱方向的学习时间尺度；2+1+2=5 | 标准完成 | 仅报告：不由受限连续梯度流写整语言模型的训练顺序 |
| [MCP-Bench v1](https://arxiv.org/pdf/2508.20453v1) | 2025-08-29 | 规则型工具接口计数与结果／规划判断有不同真值来源；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 真实任务结果](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#http-成功只是质量判断的第一道门)，限定良性评价 |
| [Pref-GRPO v1](https://arxiv.org/html/2508.20751v1) | 2025-08-29 | 将点分转排名与学习两两偏好 judge 分开对照；2+2+2=6 | 标准完成 | 仅报告：局部训练与评价口径不代 Ch33 的一般稳定性判据 |
| [OneReward v1](https://arxiv.org/html/2508.21066v1) | 2025-08-29 | 同对图按任务及质量维度分别选胜者；2+2+2=6 | 标准完成 | 仅报告：良性图像偏好对照不把统一评分器变成普适质量或授权机制 |
| [OpenAI Realtime GA 官方披露](https://www.youtube.com/watch?v=nfBbmtMJhX0) | 2025-08-29 | 实时会话增新的工具、图像和电话接入；异步工具结果与持续会话独立；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 权限与执行结果](../../../../books/part-07-agent/78-tool-calling.md#安全执行需要-preventive-gate-与-evidential-gate)，协议新增不改变该责任 |
| [Beacon v1](https://arxiv.org/html/2508.20293v1) | 2025-08-29 | 按通道共同求量化网格分配和 scale；2+2+2=6 | 标准完成 | 仅报告：DeiT 校准结果不能改写 LLM 量化与部署验收 |
| [Graph-R1 v1](https://arxiv.org/html/2508.20373v1) | 2025-08-29 | 合成图题把可验证示教、追加 RL 和规模泛化分开；2+2+2=6 | 标准完成 | 仅报告：题族和增加的 rollout 预算不支持一般迁移或推理复杂度结论 |
| [EAS v1](https://arxiv.org/html/2508.20384v1) | 2025-08-29 | 单轨迹 token 熵面积是候选样本选择指标；2+1+2=5 | 标准完成 | 仅报告：特定数据和最佳 checkpoint 的结果不证明难度或错误概率校准 |
| [EAGLE-PC v1](https://arxiv.org/html/2508.20443v1) | 2025-08-29 | 独立测保留集效用，不让重训参照替代保留质量；2+1+2=5 | 标准完成 | 仅报告：不采恢复结果、攻击细节、删除或安全保证 |
| [VarDiU v1](https://arxiv.org/html/2508.20646v1) | 2025-08-29 | 对可估计的变分上界蒸馏，显式保留真实后验失配；2+2+2=6 | 标准完成 | 仅报告：受限分布和图像，不以估计器性质批准分布等价 |
| [多语翻译量化 v1](https://arxiv.org/html/2508.20893v1) | 2025-08-29 | 不同语言方向可对相同校准替换作相反响应；2+2+2=6 | 深入完成 | 仅报告：正文与表项的方向冲突，无勘误不采用普遍收益 |
| [POSE v1](https://arxiv.org/html/2508.21019v1) | 2025-08-29 | 一步视频蒸馏需把预热稳定性、时间一致和生成时延分测；2+2+2=6 | 标准完成 | 仅报告：同底座台架不认证线上时延、部署容量或任意长度 |
| [CoMoE v2](https://arxiv.org/html/2505.17553v2) | 2025-08-29 | 重要修订；比 [v1](https://arxiv.org/html/2505.17553v1) 新增不同专家数的负采样配对，原家族不重复评分 | 深入完成 | 仅报告：局部训练/取样预算不能改写通用专家并行约束 |
| [DocMT v2](https://arxiv.org/html/2504.12140v2#A2) | 2025-08-29 | 重要修订；比 [v1](https://arxiv.org/html/2504.12140v1) 新增逐语言方向的结果，不重复评分 | 深入完成 | 仅报告：分项反侧收窄旧聚合，不由单模型 COMET 变动推普遍结论 |
| [OptiMUS v3](https://arxiv.org/html/2407.19633v3#S5.T2) | 2025-08-29 | 重要修订；比 [v2](https://arxiv.org/html/2407.19633v2) 添加 o1 的条件性整体对照，不重复评分 | 深入完成 | 仅报告：后端模型变化不能代框架机制的同预算归因 |
| [单向量检索的容量限制 v1](https://arxiv.org/html/2508.21038v1) | 2025-08-29 | 把单向量点积可表达的相关组合转为维数约束；3+2+2=7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 单向量的表示边界](../../../../books/part-07-agent/76-rag.md#表示内的可控分量仍需与真实治理目标分验)；写后通过 |
| [rStar2-Agent v1](https://arxiv.org/html/2508.20722v1) | 2025-08-29 | 保持终答 reward 不变，同时改变参与 GRPO 更新的轨迹人口；2+2+3=7 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33 同题轨迹抽样](../../../../books/part-04-training-system/33-grpo.md#dapo-把朴素-grpo-的运行失败拆成四处修补)；写后通过 |
| [AWorld v1](https://arxiv.org/html/2508.20404v1) | 2025-08-29 | 训练周期把交互采集与实际梯度阶段分开计时；2+2+2=6 | 标准完成 | 仅报告：同家族旧制品不重收；不采用没有良性独立分母的整组倍率 |
| [Fact or Facsimile v1](https://arxiv.org/html/2508.20408v1) | 2025-08-29 | 用同源配对对照检索与生成读出是否仍能区分细粒度事实；2+2+2=6 | 标准完成 | 仅报告：两个 scoring 接口不证明事实被权重遗忘 |
| [Droplet3D v1](https://arxiv.org/html/2508.20470v1) | 2025-08-29 | 把视频模型的连续视角先验迁移至普通多视角生成；2+2+2=6 | 标准完成 | 仅报告：受限合成与分项反退不足以改变几何验收 |
| [Video-MTR v1](https://arxiv.org/html/2508.20478v1) | 2025-08-29 | 按问题选时段并分开评价选段与终答；2+2+2=6 | 标准完成 | 仅报告：相同帧数不等相同在线成本或更好开放长视频能力 |
| [PEWM v1](https://arxiv.org/html/2508.20840v1) | 2025-08-29 | 用短段状态预测和高层目标交接替代整条未来长预测；2+2+2=6 | 标准完成 | 仅报告：仿真任务反退、旧基线引用与混合训练不支撑闭环部署 |
| [跨请求共享扩散 v1](https://arxiv.org/html/2508.21032v1) | 2025-08-29 | 成组相似 prompt 可共享早期去噪，但不同图像仍要独立验收；2+2+2=6 | 标准完成 | 仅报告：局部步数节省不构成通用 batch 策略 |
| [Mixture of Contexts v1](https://arxiv.org/html/2508.21058v1) | 2025-08-29 | 把固定视频条件与选择性历史上下文的职责分开；2+2+2=6 | 标准完成 | 仅报告：短场景更慢及长视频分项反退限制采用 |

| [CHAIR-DPO v1](https://arxiv.org/html/2508.20181v1) | 2025-08-29 | 把未由视觉类别表支持的对象提及作为偏好，再验覆盖下降；2+1+2=5 | 标准完成 | 仅报告：评价代理会奖励少提对象，不能代独立视觉接地 |
| [SwizzlePerf v1](https://arxiv.org/html/2508.20258v1) | 2025-08-29 | 用目标硬件访问局部性及结构化 profiler 反馈选择 tile 布置；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 硬件代理与真实测量](../../../../books/part-05-inference-system/49-tensorrt-llm.md#硬件行为代理可以选-kernel但不认证执行) |
| [视觉探针 v1](https://arxiv.org/html/2508.20279v1) | 2025-08-29 | 用配对提示将词面、概念和输出编码的层间可读性分开；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 探针与干预](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#表征审计必须先消除模板混淆再谈因果) |
| [DALI v1](https://arxiv.org/html/2508.20294v1) | 2025-08-29 | 从短历史预测辨别隐含环境条件，并和已知 context 分开比较；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 环境条件与支持集](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#policy-支持内的续写不等于任意干预下的动力学) |
| [DGPO v1](https://arxiv.org/html/2508.20324v1) | 2025-08-29 | 在示教后，把错误终答上的教师约束与普通 PPO 对照；2+2+2=6 | 标准完成 | 仅报告：单次训练、取点不同及静态 QA 的反侧不足以改变 Ch32 默认 |
| [CoFormer v1](https://arxiv.org/html/2508.20375v1) | 2025-08-29 | 异构边缘子模型并行后汇聚末层特征，和无损模型分片不同；2+2+2=6 | 标准完成 | 仅报告：分类台架和带宽扫点不足以决定 LLM Serving 布局 |

| [Languages Still Left Behind：FLORES+ 四语复核 v1](https://arxiv.org/html/2508.20511v1) | 2025-08-29 | 参考译文的直接错项与重算量尺须分开，模型的本域排名也可能与基准异向；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 保留旧参考与重标谱系](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#跨-query-的共同尺度与参考重标不能静默改写旧人口)，已区分量尺、参考及评价人口 |
| [TLinFormer v1](https://arxiv.org/pdf/2508.20407v1) | 2025-08-29 | 重新划分历史分支和生成窗，令 hit/miss 在固定窗下都有线性成本但斜率不同；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 历史压缩的信息交接](../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接)，已区分全历史贡献、保真和实际成本 |
| [A Graph Talks, But Who’s Listening? 图语言评价 v1](https://arxiv.org/html/2508.20583v1) | 2025-08-29 | 单通道已足够答的节点题不能验图文融合；结构已文本化时要测额外图编码的边际贡献；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 先确认模态是否必要](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要)，已有不同输入条件的对照及消融证据限权 |
| [Evaluating Compositional Generalisation in VLMs and Diffusion Models v1](https://arxiv.org/html/2508.20783v1) | 2025-08-29 | 把属性绑定、关系反向和已见候选的竞争拆开，暴露只在窄候选下成立的组合成绩；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 关系与组合难度切片](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#难度切片沿生成约束展开而不是只沿输入长度)，已要求保持输出协议与难度轴可比 |
| [Provable Benefits of In-Tool Learning for Large Language Models v1](https://arxiv.org/html/2508.20755v1) | 2025-08-29 | 用有限位宽的最坏事实族与理想只读表分别界定记表和读表的模型容量；2+2+2=6 | 标准完成 | 仅报告：`AGENT-RAG` [Ch76 外部知识的位置取舍](../../../../books/part-07-agent/76-rag.md#外部知识放在哪里是-workload-dependent-branch)不由正确检索预言机下的存在性构造改写 |
| [GUARD v1](https://arxiv.org/html/2508.20757v1) | 2025-08-29 | 用熵的长短时偏差调候选与重复惩罚；固定衰减的全局均值不具 v1 所称一致性；2+2+2=6 | 深入完成 | 仅报告：`MODEL-SAMPLING` [Ch20 截断熵与参考校准](../../../../books/part-02-model/20-sampling.md#截断熵与参考校准)不把熵当事实置信度；不引入有反例的一致性保证 |
| [MobileCLIP2 v1](https://arxiv.org/html/2508.20691v1) | 2025-08-29 | 固定学生消融教师集合、蒸馏尺度和生成图注，分类与检索收益不同步；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-DATA` [Ch27 派生记录的谱系](../../../../books/part-04-training-system/27-data.md#provenance-必须追踪到派生记录与-token而不只停在数据集版本)仍适用；未建立跨学生或设备的配方保证 |

## 4. 证据与知识整合

### [Predictable LLM Serving v1](https://arxiv.org/html/2508.20274v1)

§§2–4 分开 PCIe/主机资源、GPU slice 与调度控制；MIG 本身不隔离共享上游路径，可结合观测尾部和持续拥塞门决定 placement 与重配置，仍受 VM 可见性及换分区暂停限制。Table 2 是 vLLM/OLMo 2 7B Instruct streaming、固定 QPS、TTFT p99 目标 200 ms 的 T2/T3 干扰设置：静态 MIG 232 ms/归一吞吐 1.00，完整系统 199 ms/.96。Table 3 是另一工作负载的消融。§3.1 并写 p4d.24xlarge 和单卡 A100 80 GB，而 [AWS 规格](https://aws.amazon.com/ec2/instance-types/p4/#Product_details)列 p4d 为 40 GB、p4de 为 80 GB，不自行订正，也不能确定 Table 2 的准确硬件；完整 token 长度、实际 QPS、精度及线上争用另需原件。重配、预热、低并发吞吐和极端尾部都需另验。

### [Incremental Learning v1](https://arxiv.org/html/2508.20344v1)

Prop. 1/Thms. 3–4 分开特定谱对齐下的标量动态与受限的一般小初始化。对称 PSD 目标、连续梯度流、不同非零奇异值、且在完整谱基底中初始 Gram 矩阵可逆（初始因子满行秩、因子宽度不小于目标维数），并满足足够小的初始化与谱间隔时，才有非空时间区间近似对应秩的目标。不是每步必精确得到一个奇异分量，不覆盖离散优化、一般深网或同谱退化情况；实际多 seed 训练轨迹不能由该时间尺度代验，也不据此推大模型学习知识的顺序。

### [MCP-Bench v1](https://arxiv.org/pdf/2508.20453v1)

只取 §4.1 的资源数及 §5.1–5.2 的评测定义：名称有效表示它在可用集合内，不是选中了正确工具；schema 合规在有效名称子集上计算；运行成功率以所有已发出的调用为分母，要求无运行错误且返回有效。rubric 和模型 judge 另看任务完成与证据支持，不能由接口通过代签。28 servers／250 tools 是台架资源，不是各子测量人口；不采用聚合榜单、运行案例或安全保证。Ch66 已将接口、运行结果和真实任务质量分为独立验收。

### [Pref-GRPO v1](https://arxiv.org/html/2508.20751v1)

§3、Appendix A.2/Fig.7 与 Table 4：把同一标量 judge 的独立点分先转为组内胜率，与专训两两比较 judge 的胜率分成两个臂。FLUX 同表的两个语义代理分项在 score→转换胜率→pairwise 依次为 63.62/67.28、64.32/68.13、69.46/70.53；只有第一对保同 judge，不把另一个改进全归于排序。25 步不是每项都高于 20 步（同表一项 1.44 对 1.48）；偏好标注偏差、同 judge 对齐与人评不独立、全部候选生成及成对评分预算均应验证。只保良性图像与局部结果，不宣称消除 reward hacking。

### [OneReward v1](https://arxiv.org/html/2508.21066v1)

§§4.2–4.4、Fig.5、Table 1：每组四张候选在不同维度分别选最好、最差，同一张图可以在一个维度获胜却在另一维度失败；条件 judge 的训练分账不等模型输出已经满足全部维度。普通补图的对比判断准确率，文本对齐 83.77%，一致性 74.23%，审美 72.10%；扩图的文本对齐 80.36%、一致性 72.50%。它们是指定双样本任务的命中，不能平均作另一种质量指数，也不证明替代各任务专用评价或覆盖分布外实例。候选生成、逐维标注、评审训练和政策适配另付费，不采用身份类任务。

### [OpenAI Realtime GA 官方披露](https://www.youtube.com/watch?v=nfBbmtMJhX0)

[公开产品说明](https://openai.com/index/introducing-gpt-realtime/)与实际官方直播对应同一披露，不按索引日期、预告、直播和录像生成四个候选。直播元数据 08-28 16:52:41Z 是 08-29 00:52:41 BJT；不据此定正文首分或服务开放秒。[2024 Realtime Beta](https://openai.com/index/introducing-the-realtime-api/)已经有原生语音输入输出和函数调用。此次公开发版差额是会话支持新增图像 item、远端工具与电话接口，长工具等待允许会话继续；图像 item 不等持续视频，主动会话也不等工具已经产生结果。授权、外部数据、逾时和真实 effect 需由调用端单独确认；没有配平后端隔离、生产可靠性或 p99 的公共证据，不复刻配置和连接，不用厂商 benchmark 代真实验收。

### [Beacon v1](https://arxiv.org/html/2508.20293v1)

Proposition 2.1 只有在给定网格分配且投影非零时才给出唯一 scale 解；交替更新不能据此宣称达到联合全局最优。基础臂已用原始路径的校准激活，误差校正另读取量化路径的激活，增加前向。Table 1 在单张 A100 80 GB、ImageNet、DeiT-B 2 bit 测得基础 Beacon 75.54% Top-1，误差修正 76.10%。1.58 bit 的同一误差校正反从 67.69% 到 67.60%。运行时间一行是离线量化相对于 GPTQ 的成本，不是推理内核或 LLM Serving 延迟；校准、额外前向与可用 kernel 各需实测。

### [Graph-R1 v1](https://arxiv.org/html/2508.20373v1)

§§3–4 与 Table 9：对可检查的合成图题，从成功轨迹做 SFT，再加细分后训奖励；合成标签来自特定题族和求解器。7B high-SFT 的小图/大图均分 76.4%/14.4%，加中等体量 RL 为 85.7%/27.0%。这不是等总费对照，大图整体仍低；Table 2 的 AIME24 pass@64 还从 33.3% 到 30.0%。不能把增加的数据、采样、验证和模型调用代价排除后宣称训练策略单独造成跨题型增益，更不推出正确解法的时间复杂度。

### [EAS v1](https://arxiv.org/html/2508.20384v1)

§4/Table 3：固定量的已验答案中，按单条已有轨迹的 token 预测熵面积分组选样，再比较随机、长度与多次 rollout pass rate 策略。DS-R1-Distill-LLaMA-8B 最高验证排名 checkpoint 相对 56.8 的随机臂，熵选样 +2.1 点，长度 +1.4，pass rate −2.5，读数是 AIME24/25 平均 pass@1。等样本不是等 token 或等 judge 成本，前三 checkpoint 也不代表所有种子；不以信号替代单题正确性或校准。

### [EAGLE-PC v1](https://arxiv.org/html/2508.20443v1)

§6/Tables 1–2 只看良性保留侧：同底座、相同保留集和请求子集的通用效用及 Retain ROUGE-L 各自衡量不同的保留条件；分别与原模型和重训模型对照时也只能解释这些条件。接近重训参照不能证明删除充分或不可逆，保留 ROUGE-L 不等真实事实保持率。训练、重训和独立效用/隐私验收仍分开记账。本日报不采用恢复结果、流程或复现信息，也不据此改写 Books 的隐私或安全保证。

### [VarDiU v1](https://arxiv.org/html/2508.20646v1)

§3 的无偏梯度估计对象是变分上界，后验匹配时才与原目标紧合。§4/Table 1 在受限分布分开 true/empirical/learned score；精确 score 下的 log-density 与 MMD 改善不代学习 score，后者所有方法仍出现次优结果。一次学生采样与找教师 score、拟合变分后验、对齐生成器更新的训练成本不是同一量；对照用了不同 score 更新策略，不从此推等费速度或已匹配真实分布。

### [多语翻译量化 v1](https://arxiv.org/html/2508.20893v1)

仅对读 §6/Tables 7–8 与 §7 来处理冲突，不扩到全篇或后版。Llama-3.1-8B-Instruct、GGUF Q2_K 下，将校准英语换成孟加拉语，表 7 的 en→bn COMET 44.9→48.0，表 8 的 bn→en 却是 72.3→71.5；正文称两向都提高且后者 +0.8。以表的列标签记录实见方向，作者勘误或配对输出才能定哪处写反。Q4_K_M 的 bn→en 表也不能无条件接受正文的「0.2 内」。单次评价、方向、通用校准语料和实现版本共同限制结论，不把误差方向或大小写进 Books。

### [POSE v1](https://arxiv.org/html/2508.21019v1)

§3–4/Table 2 的稳定预热与后续一步蒸馏分工；Table 3 单列组件与显存，不与更新后的总体速度混用。Table 1 是 8×H20、5 秒、标为 720×1080 的 diffusion latency，不是线上端到端；Figure 1 的题注另标 720×1280，不能静默合并两者。对照须保 Wan-I2V-14B 基座、不同采样步数、运动和条件一致分项；额外预热、训练对照、VAE 和服务排队并未由单步 latency 消除。不推任意长度、部署 SLO 或无质量损失。

### [CoMoE v2](https://arxiv.org/html/2505.17553v2)

仅核新增局部比较：[v1](https://arxiv.org/html/2505.17553v1) 的原有主要机制不重收。v2 Tables 10–11 对 4–8 位专家新增负采样方案对照；8 专家 13.0→7.6 小时且均准确率 .7239→.7319，7 专家 12.0→7.6 小时却 .7381→.7305。局部负采样预算变化不能证明训练开销任意专家数恒定，不能转为 LLM EP、推理路由或通信收益。

### [DocMT v2](https://arxiv.org/html/2504.12140v2#A2)

只采新增附录 B Table 13。Tower 在 [v1](https://arxiv.org/html/2504.12140v1) FLORES Table 5 的 en→xx 聚合 COMET 88.96→88.54；v2 的 en→zh 具体是 88.56→87.01，en→de 则 88.25→88.52。是同模型的逐方向观测差，不是新算法、聚合重跑或统计显著性。不可用均值准入所有方向，也不可把此特定域与校准量化的结果合并。

### [OptiMUS v3](https://arxiv.org/html/2407.19633v3#S5.T2)

只读良性整体评价。[v2](https://arxiv.org/html/2407.19633v2) 已有结构化分工与困难例切片；v3 Table 2 的同一 0.3 框架从 GPT-4o 换至 o1，NLP4LP 73.7%→80.6%、IndustryOR 37.0%→46.0%，不能拿 0.2 的旧分充作同框架设置。NL4OPT 未报 o1 配对，标准提示的外部 o1 结果不保证同预算；成本、提示和不成功的跨域例仍不配平。只采具体两个数据集上的后端敏感性，不采工具运行或风险用例、不授因果或部署能力。

### [单向量检索的容量限制 v1](https://arxiv.org/html/2508.21038v1)

§3 假定每个 query、文档各一个固定维数向量、点积评分，并要求每个 query 的所有相关文档严格排在不相关文档前，不是近似召回。若二元相关矩阵的符号秩为 s，两个向量的维数至少 s−1：评分矩阵的秩不超过向量维数，每条 query 各减一个阈值只是再加入一个至多秩一的矩阵，却必须使符号恰好实现相关关系。§4 给自由向量直接拟合的控制对照，有限步拟合失败并不构成特定实例不可表示的数学证明。§5.4 的同 50K 文档、1K query、k=2 配置中，E5-Mistral 7B（4096 维）随机相关组合 Recall@100 为 40.4，密集组合为 4.8；具体题集、相关人口配置与训练域仍限定归因。多向量、词法检索或 cross-encoder 不能由这个界统一评价；重排也找不回从未被召回的文档。[Ch76 的实际书稿](../../../../books/part-07-agent/76-rag.md#表示内的可控分量仍需与真实治理目标分验)仅整合固定表示下的精确可表示性，不以实测例替 Recall@k 或部署结论。

### [rStar2-Agent v1](https://arxiv.org/html/2508.20722v1)

限良性数学，取 §2.2.3/Eq. (3) 与 §5.3/Fig. 9。GRPO 参照每题直接用一组轨迹，RoC 先抽两倍，再将等规模子组交给更新：成功样本按可用质量信号选择，失败样本均匀下采样，避免质量代理再次压窄失败分布。终答 reward 未换成中间过程真值，参与计算的样本选择分布已经变。同框架无筛选臂（16 条直接用、300 更新步、其余所报超参不变）比外部 DAPO 的 2,000 步更适合局部对照，后者非同任务环境或等费。更新组数相同不消除额外原始生成；所报平均训练回复较短，但原文未明确长度统计人口，不能折算为等预算 wall clock。只讨论采样、回报与保留失败的职责，不采用执行工具的流程、配置或风险用例。

### [AWorld v1](https://arxiv.org/html/2508.20404v1)

§2.3–2.4 与 §3.3/Table 2。把环境交互输出、供后训消费的轨迹与训练更新拆开，状态可追踪并不等更新已经完成。作者在一个周期内分列 rollout 和训练壁钟，训练栏相同，采集栏变动；对照是分布式与单节点串行，非等总资源。表未给可独立分离的良性离线子集，不采用聚合加速倍率、浏览或执行流程，也不从部署并行推训练 kernel 加速、故障隔离或 agent 成功率。旧制品已存在，当前只处理该报告公告，保留数据生产、验证和训练独立计费。

### [Fact or Facsimile v1](https://arxiv.org/html/2508.20408v1)

§§2–3 用同源基座和 12 个检索/重排变体，限 FACTOR 四选一事实辨别。基座依据拼接前缀及候选的 perplexity，检索器用表示相似度，ranker 的分值还不是同尺度。Fig. 1 的配对差支持核验「生成器知道的事实是否能从实际检索口读出」；Table 3 的正确人口已有较高相似度也不将相似度变为真实性标签。模型适配、候选措辞、分值归一及负例人口同时改变，不因同源就独立识别训练造成的权重遗忘。不采用风险构造、执行或生产保证。

### [Droplet3D v1](https://arxiv.org/html/2508.20470v1)

§3–4 只取普通物体，以连续视角视频先验接到有对应关系的多视角条件，不把每帧美观当三维一致。Table 3 同 5B 前身比较，Droplet3D 的 PSNR 为 28.36 对 20.51、LPIPS 为 0.03 对 0.12，但 SSIM 由 0.87 退至 0.76。训练/视角数据、相机约束与 Backbone 同时影响，不能把总差唯一归因视频先验，也不推任意遮挡或真实动态；尚须付数据制备、适配、生成及独立几何检查。

### [Video-MTR v1](https://arxiv.org/html/2508.20478v1)

§§3–4、Table 4：看题后分轮定位相关片段，维护已观察信息；终答准确率与局部选段奖励不是同一信号。单轮后训臂用相同训练数据与帧数、使用终答准确奖励，另一臂保多轮但移除中间奖励；两种干预不能相互代签。MLVU 移除中间奖励时见约 4 个点的局部反退。相同帧数不等相同可见时点、生成 token、回合、缓存或 wall clock；选择质量也不能保证答对。

### [PEWM v1](https://arxiv.org/html/2508.20840v1)

§3–4.2 只读短片段模型和长程目标之间的抽象接口及仿真表，不把生成的未来状态当真实观测。Table 1 的 RLBench 九任务、100 episode 口径中，普通抽屉任务为 84 对 4DWM 80，另一普通任务的 58 低于 62；对照数字引用自既有工作而非新同资源重跑。短片段可减负但引入跨段条件、漂移与验证成本；混合数据、时序和模型变化不证明短片段方案单独因果。保仿真约束，不取实际控制方案、安全或可达性承诺。

### [跨请求共享扩散 v1](https://arxiv.org/html/2508.21032v1)

§3–5 先按相似 prompt 聚类，使早去噪阶段共用，再在后段分枝；这不是单请求少走几步或跨 token 重用 KV。Tables 1–2 的 GenAI Bench 1,600 张条目报告 VQA 胜率 50.75%，步数节省 50.43%，随机分簇在相似质量读数下只省 5.43%。步数不是 GPU 时间或等吞吐；VQA 只测条件匹配，并不与构图或跨图独立多样性等价。聚类、状态驻留及分枝都付费，候选独立性重要时保无共享生成。

### [Mixture of Contexts v1](https://arxiv.org/html/2508.21058v1)

§3–4 把必要上下文和按内容选择的历史块区分，路由规则不能跳过真实读取、索引与聚合成本。Table 2 取 3B LCT 基座的八段 480p／12 fps、约 180K token、多镜头长序列，报告注意力计算量由 1.7e13 到 2.3e12，运动平滑有改善，Image Quality 却 .5140→.5003。短序列的端到端时间反受 pooling/gather 拖累；FLOPs 与语义一致、实际延迟和在线显存不通约。不以一组长样片认证稳定世界状态。

### [CHAIR-DPO v1](https://arxiv.org/html/2508.20181v1)

同 LLaVA-1.5-7B 和 AMBER，Table 1 的 HalRate 35.0→14.7 同时 Cover 51.7→46.6；§3.2–3.3 的偏好来自检测器和同义词匹配，评价标签虽不同，仍重用相关代理。只保普通物体；统计不能签更完整的视觉证据，需给检测、生成、训练和人工留出回归计费。

### [SwizzlePerf v1](https://arxiv.org/html/2508.20258v1)

§4/Fig. 2 的 MI300X 类目标中，GEMM 中等尺寸的 L2 命中改善没有成比例变成内核时间；特化工作组映射在其他算子和形状又有不同反侧。一次候选还要编译、核正确性和计时；相同轮数不等总模型 token 与测量成本，不取跨 GPU 部署或服务净收益。

### [视觉探针 v1](https://arxiv.org/html/2508.20279v1)

§2–3/Figs. 3–6 在冻结模型末 token 上用线性品种探针，测双条件答对人口中的读出差。LLaVA 和 Qwen2-VL 的纯格式曲线不同；这不是全量准确率或模型实际使用该信息的证据。不复述层号为通用架构职责，额外前向、探针和干预分别付费。

### [DALI v1](https://arxiv.org/html/2508.20294v1)

§§4、6/Fig. 1 仅取 CARL 仿真，比较带或不带已知条件的不同信息权限。Ball-in-Cup 结构化外推有局部改善，像素混合及 Walker 外推有反退；隐藏状态可读不等真实物理参数识别。额外上下文编码和训练目标并非免费，不采实机操作或安全承诺。

### [DGPO v1](https://arxiv.org/html/2508.20324v1)

§§4–5/Tables 2–5，Qwen2.5-0.5B 学生的七静态 QA 集均 EM：PPO .238、小模型单用 KD .298、组合 .329；各臂训练取点不配平。Table 3 同一 DGPO 行的 MuSiQue 两臂都先给 gold context，直接作答为 .312，另允许额外思考及后续检索为 .287，不能把差值单独归因于思考。Table 4 的 NQ 首跳也有反退，教师离线与持续前向仍要计费。只采静态良性测试，不按总分推断工具执行能力。

### [CoFormer v1](https://arxiv.org/html/2508.20375v1)

§III–IV 和 Tables III–IV，Jetson 组合、全精度、batch 1、50 次均值，不含加载。DeiT-B/CIFAR100 原版 91.3%/123.5 ms，分支融合 90.3%/51.8 ms，非同设备预算。固定三分支的 ImageNet 聚合也不总比投票快。设备画像、蒸馏、同步、带宽和融合头的账保留。

六项的完整配对、反侧和 Books 理由见[作者证据](../_sources/daily-20250830/AUTHOR_EVIDENCE_REMAINDER_01_06_20261124.md)。

### [Languages Still Left Behind：FLORES+ 四语复核 v1](https://arxiv.org/html/2508.20511v1)

New #180。仅深入参考质量纠错的受影响处：[FLORES-101 §3.3/§4.4](https://aclanthology.org/2022.tacl-1.30.pdf)的 90% 是评估供应商针对逐语 TQS 的流程阈值，各语评的是同一批全体 20% 抽样句；即使过阈值也不等每句正确。v1 §3.1–3.2 在 FLORES+ 2.0 对英语到 Asante Twi、日语、Jinghpaw、南阿塞拜疆语各查 dev 前 50 句，每语一位母语评阅者，不能估计评阅者间一致性或总体发生率。Table 2/Fig. 1 的直接证据有 Jinghpaw 仅 1/50 句判正确、13 句判严重错误，而 Twi 无严重错误。因旧文未披露 TQS 完整计算式，v1 自拟按句严重度加权的 TQS，并另算按词数归一的 TQS-MQM。Table 4 的四语重算 TQS 均低于 90%，但 Twi 的两列是 70.0% 和 94.07%；不能把任一列认作旧流程同口径未过关。

§4.2/Table 6(b) 另显示目标域反侧：英语到 Jinghpaw，NLLB-600M 加 PARADISEC 训练后，PARADISEC 测试 BLEU 3.67→10.99，而 FLORES+ devtest 9.68→1.65。该对照混合域和参考，并没在同样测试样本上只替换错译，不能把落差全归参考错误。人工核对与修订都付费。Ch66 的参考重标与人口保留已覆盖应做的选择：逐语向、按真实目标域另验参考，保原版和量尺，不按总分替全语种背书。

### [TLinFormer v1](https://arxiv.org/pdf/2508.20407v1)

New #127。以精确 PDF v1 §3/Figs. 3–5、§4/Eqs. 4–5、§6/Tables 1 和 Fig. 9 为准；[HTML v1](https://arxiv.org/html/2508.20407v1)题页日期不同但不构成新版或新公告。历史分支以较少 query 聚合全历史 K/V，中间层在压缩表示上计算，需要堆叠时最后一层再展开；生成窗保因果自注意力，并逐层读取对应历史表示（边界也能接原始历史）。所谓 exact 是对所选连接做 softmax，不是与全层全历史 dense Transformer 等价。固定历史观测窗 `Woh`、生成窗 `Wog`、宽度 `D` 和深度时，作者算式给 miss 的历史长度斜率 `D(2Woh+Wog)`，hit 为 `D`，不是常数状态或无历史读取。首 token／历史窗滑动后的首 token 都有重算费用。

约 41M 参数、WikiText-103 验证集同 1K 训练长度，Table 1 第 10 epoch：Base 1K PPL 22.5，TLinFormer 1K-512-0.5 为 23.0；同 2K 比 29.5 对 30.9。单 RTX 4090 的批 1 随机整数输入只生成 6 token，取第 1／3 token 区分 miss／hit；Fig. 9 对照还含基线 `torch.cat` 的缓存复制，不把近基线 OOM 的比值当与优化过的 dense serving 的净收益。精度、真实并发和生产 SLO：Not Disclosed；§6.1 明确未做长距离检索验证。Ch22 已要求压缩后重新验可读性、物理驻留与任务性能，本台架不改此门。

### [A Graph Talks, But Who’s Listening? 图语言评价 v1](https://arxiv.org/html/2508.20583v1)

New #218。v1 §§3.1–3.3/Table 1 的节点分类按五个 seed 报准确率。同为 Llama3-8B，Arxiv 上文本 soft prompt 76.03±0.45，对 G-Token 75.49±0.28；Cora 上文本臂跌至 28.69±2.70，而 G-Token 为 86.72±0.93、单独 GraphSAGE 87.31±0.81。二者给出相反的输入充分性证据；可支持单一通道在这些题上已足够，不证明联合模型从未用另一通道，图 token 的线性探针也不是行为干预。

§§4–5/Fig. 4 另在合成地铁图按图划分 3:1:1，分开节点／边属性查询与组合结构题，报告五个 seed、greedy 和作者的答案正确性量尺。CLeGR 的 soft-prompt 对照也能看到文本化的图，比较的是额外图编码的边际贡献，不是去除结构信息；作者观察到属性查询接近饱和，结构题下 GraphToken/TEA-GLM 没有明显超出 soft prompt。G-Retriever 的退分还可能来自子图没有取全，原文未隔离这个原因，因此不能由退分断定编码器无用。构造、文本化与检索成本不以准确率代签。Ch66 已有在可比输入下区分任务需要什么、模型是否从额外通道受益的判断，保此静态图对照，不采用网络场景或实现。

### [Evaluating Compositional Generalisation in VLMs and Diffusion Models v1](https://arxiv.org/html/2508.20783v1)

New #314。v1 §§3.2–3.3、§§4.2–4.5/Tables 3–6 用合成普通几何物体分测颜色／形状绑定和左右关系。ZSL 的正确类别与干扰项局限在给定切片；关系 GZSL 给五选一（随机 20%），把反向关系或对象顺序交换作为硬负例，并让已见标签与新组合竞争。对同一个关系微调模型，Table 5/6 的 CLIP-FT OOD test 从 94.08±3.86% 降为 34.75±16.33%，但 GZSL 的 ID test 仍 72.22±3.97%；同一个 GZSL OOD 人口中，CLIP-FT 又优于冻结 CLIP 的 23.75%。DC-FT 在该协议的 OOD test 38.25% 高于自己的 ID 34.72%，不是所有架构都呈相同下降方向。另一个两物体绑定任务 ViLT-FT 在 Table 4 的 GZSL OOD test 仍有 83.46%，不能用关系切片给属性绑定判死刑。

跨 ZSL/GZSL 的候选数、负例困难度与是否包含已见标签同时改变，因此差值不能唯一归因于对已见类的偏向；要诊断成因仍需在相同候选集合另控制信息。这里只测候选排序式分类，非生成图像质量或真实场景空间推理；精度/ latency 不在此比较。Ch66 已覆盖关系绑定、组合留出与候选协议的分账，不把有限几何失败写成内部成因或普遍能力结论。

### [Provable Benefits of In-Tool Learning for Large Language Models v1](https://arxiv.org/html/2508.20755v1)

New #301。v1 §§2–4 的 Theorem 3.2 是对最坏事实族的计数下界：若每参数 b 位，模型族必须区分所有名字×属性的任意赋值，所需参数至少为「名字数 × 各属性可选值数的以 2 为底对数之和 ÷ b」。相关事实可能压缩，不能拿这个式子估真实语料的统一每事实成本。Theorem 4.2（Appendix B 的假设）是存在性：固定词表和可解析问答边界、问答能放入窗口、属性集固定、只读表对合法键总返正确值，至多 8 个 Transformer block、参数随属性数平方级增长，而不随允许的人名／取值数直接增加。外部表保存事实的存储与读取费用仍在，非免费无限记忆，构造也不保证训练可达。

§5/Figs. 2–4 用四属性的合成静态事实、2 层约 2K–0.6M 参数模型，比较达到 95% recall 的最小模型规模（10 次运行）；作者台架约 1,000 facts 后读表臂趋平，小于转折点时仍会背原表，换未见表可比无输入依赖的参照还差。引入事实相关性也降低权重臂的最小容量。故只采固定接口的容量分责，不用转折点推开放文档检索、生产延迟、授权或真实工具执行。Ch76 已分开外部证据、参数化和实际消费，当前理想表无召回错配的结果只作边界实例，Ch79 不另立工作流 owner。

### [GUARD v1](https://arxiv.org/html/2508.20757v1)

New #302。§3.1–3.2 的窄采用是：把近窗与指数平滑的熵相对当作候选预算信号，同时调 top-k 宽度和基于已生成 token 计数的重复惩罚，避免 (A)CS 对候选 hidden state 的成对相似度比较；不把代理当模型真值置信。Prop. 1 只在平稳条件给平滑量期望等于该过程的固定均值，不给逐时点真实熵。针对 Prop. 2/Appendix A.2 深入点核：取符合其平稳、遍历、有界和协方差衰减假设的非退化 iid 熵序列；固定 `0<λ<1`，归一权重平方和是 `(1−λ)/(1+λ) × (1+λ^t)/(1−λ^t)`，方差趋正值而非 `O(1/t)`。有界下，若依概率收敛到常数均值则方差也须趋零；v1 的固定衰减一致性不成立。保平滑作为有限窗工程量，不以此否定实测或替换其数学结论。

§4 Tables 1–3、5 只采良性开放文本。Qwen2.5-7B 的 WikiText Divers. 为 92.86 对 ACS 的 81.57，但同列 MAUVE 90.82 仍低于温度采样 92.85；BookCorpus 的人工流畅偏好 47.5% 对 ACS 52.5%，GPT-4 事实性偏好胜／负／平是 4%／10%／86%。30 个测速样本的 GUARD／ACS(q=1) 为 4.42／15.7 s/story，255.9／255.7 token/story，表中另报 28.3／16.3 token/s；GUARD 的长度除墙钟与所列 token/s 不同，缺逐样本计时及计量区间，不合成统一端到端倍率。生成上限 256 token；§4.1 列 RTX 4090 与 H100，具体计时行的设备、精度、输入长度、batch／并发和 SLO 为 Not Disclosed。额外概率全表熵、计数与选择仍付费。Ch20 只保局部质量与成本取舍，不授长文本、事实性或安全保证。

### [MobileCLIP2 v1](https://arxiv.org/html/2508.20691v1)

New #271。[旧 MobileCLIP](https://machinelearning.apple.com/research/mobileclip)已把合成图注、多个 CLIP 教师与预制特征放进强化数据，v1 §§2.1–2.5 的增量是换 DFN 教师／数据、为蒸馏另选教师 logit scale、微调 CoCa 和比较多教师图注。§2.1/Tables 1、3–4、6 的消融量尺是同 MobileCLIP-B 学生、12.8M 图、30K 次更新。Table 1 保持 DFN-5B12M 和旧 CoCa 设定时，换教师组合的 IN-val 63.1→65.4、Avg.38 54.1→56.2；这是教师组合及其选定温度，不是单独温度的因果收益。Table 3 分教师选 logit scale，未联合优化 ensemble 的尺度。Table 6 固定 DFN 教师、CoCa 基座和学生，`5×2` 对 `10×1` 等图注数比较，Avg.38 为 56.3±0.2 对 56.5±0.3，不能宣称多教师越多越好；最终 MSCOCO-38k 单图注器配方也是 56.5±0.3，Flickr30k 75.4 对 `10×1` 的 75.1。Table 7 只对照从 5B 与 2B 底库各取 12.8M 的结果；大规模下未保留差距是 §2 末的作者观察，并非该表的配对证据。§4.1 明示检索并不总占优。

固定学生的步数／样本曲线不承担教师训练、图注生成、30 份图像增强特征的制备与驻留成本，也不是同质量、同设备的应用端到端延迟。Ch27 保数据、教师、增强和评价的谱系；Ch23 只接表示消费者，不能把特定分类增益当统一视觉表示改善。[Apple 页面](https://machinelearning.apple.com/research/mobileclip2)标 9 月，不搬移官方榜上的 v1 日期，不据此断言权重上线。仅保同学生的局部证据，不改书。

## 5. 缺口与下一步

- **本窗终态保留项（具名日期）：** [OLMoASR](https://arxiv.org/html/2508.20869v1) 的 arXiv New 属本窗；[Ai2 08-28T17:08:45Z 原文回放](https://web.archive.org/web/20250828170845id_/https://allenai.org/blog/olmoasr)实取 301,947 bytes，已在 08-29 01:08:45 BJT 链接同一 PDF。[独立版面对读](../_sources/daily-20250830/INDEPENDENT_ADMISSION_20261124.md)确认同核心；抓取只给最晚界，不能排除 08-28 16:00Z 前同一正文已公开。当前不放入候选，不用于正面证据、Books 或无遗漏断言。只按带时区的第一份公开正文原件、或把最早和最晚界同时限定在同一日的存档定点重开。
- **本窗终态保留项（历史子流）：** 本窗受阻的机构目录只在取得[具名官方原件或对应历史切片](../_sources/daily-20250830/INDEPENDENT_SOURCES_READBACK_20261124.md)时定点重开；Google Pubs 还需题名与可证日期。缺档不用于正面证据、Books 或无遗漏断言。海螺产品公告未提供机制或受控评估，贡献排除、不追归属时间。Realtime 只归已证的公开披露，不能代正文首时或内部模型部署。混元零访问，用户解停才重开；不用 Catchup。

## 6. 复核

复核者：Avicenna（原榜与首尾批校准）、Pascal（实际证据、Books 写后及独立终验）、Linnaeus（机构来源抽核）。

结论：通过

[独立日级验收](../_sources/daily-20250830/INDEPENDENT_DAY_20261124.md)确认 38 项日期和证据配对，读回 DGPO 的对照身份与 MobileCLIP2 的证据等级，核实所有 Books 处置、两处实际写后和来源停止范围。回执串联首尾批准入、四批证据及来源抽核，不把原榜、抽样和单项判定混作全量覆盖。OLMoASR 与历史缺档继续隔离；V3 的通过只表示结构与一致性。
