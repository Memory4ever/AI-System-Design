# Daily Research — 2024-02-16

**规范：** V3
**窗口：** 2024-02-15 ～ 2024-02-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T12:15:04+08:00

## 1. 结论

验收 31 个家族：22 个 New、1 个 Cross、7 个重要修订、1 个机构家族。Gemini 1.5 的当窗早版技术报告与公告归并。代码测试可用于回译验收但不是形式等价；稀疏精确 KV 加近似残余能减轻纯驱逐的质量损失，却换来额外计算；百万 token 预览、针检索与通用长上下文推理不是同一保证。RTC 的无信息对照已融入 Ch66，写后复核通过。

## 2. 来源覆盖

见[当日原榜、批次与原件](../_sources/daily-20240216/DISCOVERY.md)，北京时间日窗结束于 02-15 16:00Z。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实读 1,444 个日期项；Sora 技术文条目为 02-15 08:00Z。已取[同期旧路径技术文](https://web.archive.org/web/20240216004954id_/https://openai.com/research/video-generation-models-as-world-simulators)、[预览落地页](https://web.archive.org/web/20240215181732id_/https://openai.com/sora)，核可定时的公开链 | 受阻 | 当时可定时的公开链均晚于截止；现 RSS 日期字段未得到同期技术正文交叉证实，技术文当日首公开仍隔离 |
| SRC-ANTHROPIC | 实取 [02-10 Research](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research)、[02-14 News](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news)、[03-02 Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)；两侧 Research 可见精选最新仍 01-14；[Claude 3 发布](https://www.anthropic.com/news/claude-3-family)为 03-04 | 受阻 | 精选非日目录，缺同期完整 News/研究列表或具名原件 |
| SRC-GOOGLE-AI | [Research Blog 二月档](https://research.google/blog/2024/02/)可见近邻 02-14/21；Gemini 1.5 [官方公告](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/) `datePublished=2024-02-15T15:00:00+00:00`；同家族[早版技术报告](https://web.archive.org/web/20240215153430id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)原站响应日期 15:00:44Z、当窗实取回放 15:34:30Z | 受阻 | Gemini 公告和早报告均已确证，后续 PDF 不作当窗证据；其余 Google Publications 仍缺日级同期索引，不用博客包办 |
| SRC-META-AI | [02-17 Research](https://web.archive.org/web/20240217053129id_/https://ai.meta.com/research/)为精选；核 [V-JEPA 同期论文说明回放](https://web.archive.org/web/20240216220845id_/https://ai.meta.com/research/publications/revisiting-feature-prediction-for-learning-visual-representations-from-video/)、公开帖子与代码起始记录；TestGen-LLM 按同期 CS 原榜同家族一次 | 受阻 | V-JEPA 可定时披露晚于截止，官网正文只有日期，不能确定更早当窗独立正文；缺 Research 日级入口 |
| SRC-QWEN | [官方博客 p8](https://qwenlm.github.io/blog/page/8/)实取，近邻 Qwen1.5 02-04、MoE 03-28；p7 实取为较新项 | 已检查 | 限博客可见日期段，不推其他 artifact 渠道 |
| SRC-DEEPSEEK | [02-22 官网回放](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)读到产品入口；[DeepSeekMath 作者仓](https://github.com/deepseek-ai/DeepSeek-Math)作具名回源 | 受阻 | 官网非同期研究目录，需同期报告或独立发布材料 |
| SRC-MOONSHOT | [02-14 官网回放](https://web.archive.org/web/20240214200505id_/https://kimi.moonshot.cn/)是 Kimi 产品页；[现平台更新](https://platform.kimi.com/blog/posts/changelog)未见同期条目，官方仓最早建库排序首批仅作具名研发线索 | 受阻 | 代码仓建立时间不证论文公开，缺同期平台研究列表/确版原件 |
| SRC-TENCENT-HUNYUAN | 仍暂停，未访问，不用替代源 | 受阻 | 只等明确恢复授权 |
| SRC-ZAI | 官方 [Research](https://www.zhipuai.cn/zh/research)现页实取；Wayback 最接近仅 2026-06-28 | 受阻 | 没有可用的同期技术列表或具名当窗正文 |
| SRC-BYTEDANCE-SEED | [2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=false&count=20&page_token=0)按 0/20/40 实返分页信息，声明 52，但本次未返回对象；最接近 [Research 回放](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)为 2025-04 | 受阻 | 空对象响应不是零，需同期对象/技术目录 |
| SRC-BAIDU-ERNIE | [技术博客现页](https://ernie.baidu.com/blog/zh/)实取；最近 [回放](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)为 2025-06 | 受阻 | 缺同期技术正文，不能从现页判断空窗 |
| SRC-XIAOMI-MIMO | 小米 [2025Q1 业绩报告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)记录 MiMo 2025-04 引入 | 不适用 | 本窗该来源尚未建立 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/api/news?page=9&locale=zh)及[英文](https://www.minimax.io/api/news?page=9&locale=en)第 9 页各 5 条且 `hasMore=false`，可见末条日期分别 2024-10-23 与 2025-02-09 UTC；另见现 Agent 技术博客 | 受阻 | 无日级同期技术原件，尾页只限定当前目录可见范围 |
| SRC-ARXIV | [02-15 同期原榜](https://web.archive.org/web/20240215022106id_/https://arxiv.org/list/cs/new)实际读至 #619；New 326、Cross 63、Replace 230，619 个不同 ID。按主题读原榜题摘、确版和具名差分；原类 C355 另行定日 | 已检查 | 界定在约定主题与实取原件，不是逐项全文、所有原类或无遗漏证明 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Round-Trip Correctness v1](https://arxiv.org/html/2402.08699v1) | 2024-02-15 | 用无信息提示估计回译消费者的基线，从往返分差估计正向中间表示对该消费者的可用增益；2 + 2 + 3 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 观测保真与消费者](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#表示可执行消费者可用与原观测保真是三份义务)，只加 forward lift 负对照，写后通过 |
| [PRDP v1](https://arxiv.org/html/2402.08714v1) | 2024-02-15 | 把轨迹 KL 正则奖励目标改用成对奖励差回归，分清理论最优与近端在线训练；3 + 2 + 2 = 7 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，现有 Ch24 轨迹 KL 边界之外的具体优化协议与代理结果 |
| [SLAM-ASR v1](https://arxiv.org/html/2402.08846v1) | 2024-02-15 | 对固定语音和语言骨干，只训练线性投影即可达到所测任务工作点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的线性投影和声学骨干受测比较 |
| [MaxMin-RLHF v1](https://arxiv.org/html/2402.08925v1) | 2024-02-15 | 单奖励对混合偏好有表示限制，分开学习群体信号与求最差组效用；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 群体聚合](../../../../books/part-04-training-system/31-rlhf.md#从人群差异到多目标聚合)，不写代理胜率为公平结论 |
| [SLEB v1](https://arxiv.org/html/2402.09025v1) | 2024-02-15 | 删除整块 Transformer 改实际执行深度，和不总能落到快 kernel 的稀疏化形成对照；2 + 2 + 3 = 7 | 深入完成 | 仅报告：`MODEL-TRANSFORMER-LAYER` 下的整块静态删除与受测运行条件 |
| [Transformers and logarithmic depth v1](https://arxiv.org/html/2402.09268v1) | 2024-02-15 | 双向联系注意力深度和 MPC 轮数，给图连通等任务划定表示与计算边界；3 + 1 + 3 = 7 | 深入完成 | 仅报告：`MODEL-SELF-ATTENTION` 的受限定理，不采用为运行时通信分析 |
| [HiRE v1](https://arxiv.org/html/2402.09360v1) | 2024-02-15 | 先以低成本候选定位动态稀疏支持，再在候选内精确计算，减少无用权重搬运；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-FFN` [Ch16 可执行稀疏](../../../../books/part-02-model/16-feed-forward-mlp.md#从条件-gate-到可执行稀疏)，具体实验留报告 |
| [LESS v1](https://arxiv.org/html/2402.09398v1) | 2024-02-15 | 保留近期/高价值精确 KV，再用固定大小递归残余近似被驱逐历史；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 精确主路径与近似残余](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从保留或删除到-exact-main-与-approximate-residual) |
| [Gemini 1.5 Pro 官方预览](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/) | 2024-02-15 | 把多模态上下文从短规模移到百万 token 私测，证明容量、needle 读出与任务有效利用须分开；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 带预算的长上下文能力](../../../../books/part-02-model/22-long-context.md#先拆开四种能力) |
| [CyclePrompt v1](https://arxiv.org/html/2402.08756v1) | 2024-02-15 | 用跨模态回译差异改提示，避免把下游问答成功等同原观测完整；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-PROMPT`，Ch74 提示作为接口，循环是额外监督代理而非独立真值 |
| [RanDumb v1](https://arxiv.org/html/2402.08823v1) | 2024-02-15 | 固定随机特征在同一受限 continual 协议中打破必须在线重学表征的假设；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`WORLDVIEW-WHY-MODELS-LEARN`，Ch4 区分可学习表示的收益与固定随机映射/统计基线 |
| [Premise Order Matters v1](https://arxiv.org/html/2402.08939v1) | 2024-02-15 | 保持事实集合不变重排前提，识别推理评分中的序列支持偏倚；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，Ch66 固定题目身份和选项/证据披露协议 |
| [Counterfactual Analogies v1](https://arxiv.org/html/2402.08955v1) | 2024-02-15 | 在保抽象关系时改变熟悉符号外观，区分模型模板吻合与反事实泛化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，Ch66 有共同构念不代表原题与反事实同难度 |
| [aespa v1](https://arxiv.org/html/2402.08958v1) | 2024-02-15 | 逐层权重量化仍让介入项考虑 attention score 的乘积依赖，折中校准精度与成本；2 + 2 + 3 = 7 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM`，Ch49 区分离线量化目标、产物与真实低比特执行 |
| [BlindTuner v1](https://arxiv.org/html/2402.09059v1) | 2024-02-15 | 加密训练与明文精调结果和耗费联合比较，展示能算不等可低成本部署；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-SECURITY`，Ch72 明确密码学威胁模型与运行开销，不从原型授部署保证 |
| [When Representations Align v1](https://arxiv.org/html/2402.09142v1) | 2024-02-15 | 把架构特定参数动力学与足够灵活映射下的表征交互分开，给 rich/lazy 反例条件；2 + 1 + 3 = 6 | 标准完成 | 仅报告：`WORLDVIEW-REPRESENTATION`，Ch5 学到的距离和训练路径必须在给定数据及初始化下验收 |
| [TestGen-LLM at Meta v1](https://arxiv.org/html/2402.09171v1) | 2024-02-15 | 上线前分开能构建、稳定通过、增加覆盖和工程师接受，给生成测试可用性分层；2 + 2 + 3 = 7 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，Ch66 已拆测试意图、实际执行和缺陷判决，增加覆盖不增加真值授权 |
| [IN3 / Mistral-Interact v1](https://arxiv.org/html/2402.09205v1) | 2024-02-15 | 把澄清用户未说出的需求作为执行前可评估接口，而不是以工具结果倒推意图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-CONTEXT`，Ch75 区分隐藏需求、已披露事实和可执行任务状态 |
| [Spectral Filters and Attention Sinks v1](https://arxiv.org/html/2402.09221v1) | 2024-02-15 | 通过谱尾方向干预而非只看 attention map，给 sink 在组件传播中的表征证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-SELF-ATTENTION`，Ch14 读取权重、值传递和被读内容不同，谱抑制读数不直接解释任意模型 |
| [Self-Alignment for Factuality v1](https://arxiv.org/html/2402.09267v1) | 2024-02-15 | 先校准自评再将自产偏好用于 DPO，分开信号选择与推理时集成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DPO`，Ch34 成对偏好不保证来自独立真值，代理改进留情境 |
| [Transformers Can Achieve Length Generalization v1](https://arxiv.org/html/2402.09371v1) | 2024-02-15 | 同一加法任务分开训练长度、数据格式、位置编码与随机种子，给外推脆弱性的反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-POSITION-ENCODING`，Ch13 位置外推不等有效推理，不能只看最好 seed |
| [Long-form Evaluation of Model Editing v1](https://arxiv.org/html/2402.09394v1) | 2024-02-15 | 把单步编辑成功和后续段落里的事实漂移/局部性分开，纠正短答案总分替代；2 + 2 + 3 = 7 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，Ch66 保持证据角色、多阶段验收与原能力回归分账 |
| [AQA-Bench v1](https://arxiv.org/html/2402.09404v1) | 2024-02-15 | 环境只按查询逐步披露信息，分开交互策略、状态记忆与终答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，Ch66 交互任务要保隐藏需求与披露时点，不只比终答 |
| [Extreme Video Compression v1](https://arxiv.org/html/2402.08934v1) | 2024-02-15 | 按质量门补发关键帧与生成中间帧，分开感知质量和重建保真；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION`，Ch23 区分可合成和忠实恢复，受限视频码率不证明 codec 等价 |
| [LongForm v2](https://arxiv.org/html/2304.08460v2) | 2024-02-15 | 重要修订，不重复评分：新增同 7B 底座的 FLAN/LongForm-C/混合指令对照，揭示输出任务与通识退化并存 | 深入完成 | 仅报告：`TRAIN-SFT`，Ch29 区分指令数据配方与能力回归 |
| [cuSync v3](https://arxiv.org/html/2305.13450v3) | 2024-02-15 | 重要修订，不重复评分：纠正 StreamSync/TileSync 的执行配置，有约束的等待开销解释随之收窄 | 深入完成 | 仅报告：`INFER-GPU-MEMORY`，Ch54 要分清 launch grid、wave 占用与实测时间 |
| [David helps Goliath v2](https://arxiv.org/html/2305.14771v2) | 2024-02-15 | 重要修订，不重复评分：新增 Ssd-2 对并行自回归协作的人工判断，非旧机制首报 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，Ch24 非 AR 语言生成和外部侧路的有限对照 |
| [DPZero v2](https://arxiv.org/html/2310.09639v2) | 2024-02-15 | 重要修订，不重复评分：补维度/有效秩条件及真实 DP 微调精度、内存与时间对照 | 深入完成 | 仅报告：`PLATFORM-SECURITY`，Ch72 的形式保证和实测成本是不同审计口径 |
| [diff History v2](https://arxiv.org/html/2312.07540v2) | 2024-02-15 | 重要修订，不重复评分：报告更多示范数据下的差分历史、表现与方差，分开表示和数据规模变化 | 深入完成 | 仅报告：`AGENT-CONTEXT`，Ch75 差分历史消费仍需基线快照、时间和恢复边界 |
| [Compartmentalized Diffusion Models v3](https://arxiv.org/html/2308.01937v3) | 2024-02-15 | 重要修订，不重复评分：补组合生成与完整训练比较的图文对齐评价，不由分片推出通用隐私 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，Ch24 的受限多模型组合，分片维护与隐私担保分开 |
| [Large Language Models are Null-Shot Learners v2](https://arxiv.org/html/2401.08273v2) | 2024-02-15 | 重要修订，不重复评分：新增模型切片里的任务退化，支持审计缺证据提示的失效而非部署 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，Ch66 记录相对指标、缺证据失败与无法作答，不采用提示方案 |

## 4. 证据与知识整合

首批准入和确版独立回执在[原件记录](../_sources/daily-20240216/DISCOVERY.md#首批确版回执与缓存)。回执范围不包含其余候选和日级验收，不是人工用户签发。

### [Round-Trip Correctness v1](https://arxiv.org/html/2402.08699v1)

[§2 Eq. 1 与 forward lift](https://arxiv.org/html/2402.08699v1#S2.SS0.SSS0.Px3)、[§3–4/T2](https://arxiv.org/html/2402.08699v1#S4.T2)：Synthesis 以执行 tests 判定，Editing 的受测 round trip 用 exact match，且未做同样的无信息对照。固定回译者、可见代码上下文、判定器和采样协议，只把正向消息换成无信息提示；差值只估计该消费者可用的描述增益。HumanEval 的五个模型行中，Gemini Pro pass@1/RTC/lift 为 67.7/28.5/12.0%，PaLM 2-S lift 为 -0.2%；跨模型关联不是因果，测试太弱或基线近饱和会压平差值，正差值也不是描述独立正确或语义等价。负对照与额外回译/判分成本已融入 Ch66 的 RTL 往返段，原规范、人工或确定性核验退路保持不变。

### [PRDP v1](https://arxiv.org/html/2402.08714v1)

[§3/Eq.14–15、§3.3 与 App. A.3](https://arxiv.org/html/2402.08714v1#S3)：模型针对采样去噪轨迹的对数比预测成对奖励差；等价命题约束带参考轨迹分布 KL 的目标、可完美拟合的差分以及相关轨迹支持，不是说任意奖励回归和 RL 优化轨迹相同。目标 reference 不等于同一 epoch 采样/近端更新的 snapshot。[T1–2](https://arxiv.org/html/2402.08714v1#S4.T2)的 SD v1.4 对照中，大规模 HPD v2 的 HPSv2 在同一 Pick-a-Pic 测试列为基线 .2665、DDPO .2501、PRDP .3050；这些是特定奖励代理、prompt 与采样预算下的作者结果，不批准人评、通用稳定或更低端到端训练成本。Ch24 已有轨迹信用与 KL 的长期解释。

### [SLAM-ASR v1](https://arxiv.org/html/2402.08846v1)

[§2.3、T3–5](https://arxiv.org/html/2402.08846v1#S4.T4)：线性 projector 容量小，声学 encoder 与语言骨干冻结；同线性 projector 的 T3/T4 仍随骨干选型明显变动。T5 以 HuBERT X-Large、Vicuna-7B、LibriSpeech 960h 得 clean/other WER 1.9/3.8，不能和更广声学任务、配对数据量不同的 Qwen-Audio/SALMONN 比出通用跨模态定律。推理不因 projector 一层就不支付音频帧与 decoder tokens。

### [MaxMin-RLHF v1](https://arxiv.org/html/2402.08925v1)

[§3–5、T1–3](https://arxiv.org/html/2402.08925v1#S5.T3)：单奖励不能同时拟合异质偏好是特定偏好模型内的结论。潜在 mixture 的估计与选择最差组目标是两个接口；最差代理效用不等最差真实用户。Tulu2-7B 证据为 Koala 50 条及 GPT-4 标签/配对评价等条件；P2A MaxMin 54.50 低于同表 2:1 的 55.55，P2B 为 56.00 对 51.72，不能从均值和最差代理改善承诺所有多数群体不退。Ch31 已明确 group state、聚合规则和代表性失败分开。

### [SLEB v1](https://arxiv.org/html/2402.09025v1)

[§3、§4/T3–4](https://arxiv.org/html/2402.09025v1#S4.T3)：相邻激活相似仅是线索，实际删块候选按校准 loss/perplexity 验证，静态减少执行层，不是每 token 早退。2×A100、LLaMA-2-70B 的表从 dense 1718.4 ms 到 1364.1 ms、生成 299 到 381 token/s；SLEB 删 20% 块，channel 对照 25%，不是同裁剪比例。另有模型/任务质量回落，不以 PPL 或一个吞吐点审批通用加速和并发 SLO。

### [Transformers and logarithmic depth v1](https://arxiv.org/html/2402.09268v1)

[Thm 3.1、3.4 与 Cor. 3.5](https://arxiv.org/html/2402.09268v1#S3)：确定性受限 MPC 轮可由构造的注意力层模拟，反向模拟在分析中可用 O(N²) machines；不能把模拟层数当物理通信量。图连通给对数深度上界，后续条件性近最优/下界依赖 MPC conjecture；模型宽度、头数、精度和内存模型是定理前提，玩具多跳学习不是普通预训练保证。

### [HiRE v1](https://arxiv.org/html/2402.09360v1)

[§3–4/T2–4](https://arxiv.org/html/2402.09360v1#S4.T2)：量化/低秩候选预测后只在子集做原精度重算，漏召回无法靠重算修复。1B 工作点、单 TPUv5e 的 FFN+softmax 1.47× 相对 dense（预训练 Top-1 57.15%→56.93%）；2×2 TPU 的 DA-TOP-k 2.27× 对照 vanilla HiRE-FFN，不是多机端到端相对 dense 提升。批次活跃索引并集、实际 gather/通信、稀疏适配与精度回归仍计费。Ch16 已把发现支持集和跳过密集计算分开。

### [LESS v1](https://arxiv.org/html/2402.09398v1)

[§3、T4–6](https://arxiv.org/html/2402.09398v1#S4.T6)：固定大小的可学习核递归摘要补 evicted history，剩余保留项走精确 KV，合并 attention 的未归一化贡献后归一。摘要不等于任意旧 token 可精确恢复；5% 是所用 sparse-cache 容量口径，不是总显存。Llama 2 7B/A100 80GB/FP16、batch 24、合成等长 2048 入+2048 出的表为 516.9/421.2/627.7 token/s（LESS/full/sparse+）；相对 full 较快，相对纯稀疏较慢。摘要训练、更新、读出和归一化误差不能省略；Ch45 已有 exact main 与 approximate residual，无需重写。

### [Gemini 1.5 Pro 官方预览](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/)

官方公告缓存 `gemini-blog.html` 的 JSON-LD `datePublished` 与 `meta name="published_time"` 均为 02-15 15:00:00Z（北京时间 23:00）；旧路径的日期标签和捕获时间不是定时依据。公告把 128K 标准规格、1M 有限私测与 10M 研究测试分开。[当窗 58 页早版技术报告](https://web.archive.org/web/20240215153430id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)原站响应 15:00:44Z、归档 15:34:30Z（北京 23:34:30），与公告是同一家族，不另计候选。后一次快照中创建于 17:34:21Z 的 PDF 是不同字节版本，不作为当窗证据。

早版 [p.3 §2](https://web.archive.org/web/20240215153430id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=3)确认稀疏 MoE Transformer，学习路由只选部分参数；没有足够披露证明该路由是长上下文收益的原因，也不能还原服务成本或 SLO。[p.9 Fig. 7](https://web.archive.org/web/20240215153430id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=9)的单文本针截至 1M 超过 99.7%，到 10M 为 99.2%；[p.12 Fig. 10](https://web.archive.org/web/20240215153430id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=12)换 100 针后，到 1M 的作者报告仅为超过 60% 召回，不是每题找齐的比例。[p.16 T4](https://web.archive.org/web/20240215153430id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=16)中同一模型用 4K 检索片段与读 710K 全书的人评 AIS 分别为 78.2 和 80.0，答案平均句数也从 4.9 到 5.8；输入构造、长度和输出不同，不能推出长上下文替代检索。Ch22 已分容量、检索、实际利用与生产预算。

### [CyclePrompt v1](https://arxiv.org/html/2402.08756v1)

[§4/T2、§5/T3](https://arxiv.org/html/2402.08756v1#S5.T3)：无需外部执行环境不等零调用；HumanEval GPT-4 80.5→87.2 是被测设置。VQA 同表 image .820、循环 caption .652、零样本 caption .632，改进并不消除图像信息损失。换回译消费者或相同模型共错都会影响结果，不推广到身份或高风险工作流。

### [RanDumb v1](https://arxiv.org/html/2402.08823v1)

[T1–4](https://arxiv.org/html/2402.08823v1#S1.T1)比较固定随机 Fourier 映射和单遍在线更新读出，与同题下持续更新表征的方法分开；单遍、无样本存储不是零状态，仍需高维投影与分类读出统计。另有冻结 ImageNet21K 特征的不同参照，不能和随机映射合并归因；不推出任意任务都不必表征学习。

### [Premise Order Matters v1](https://arxiv.org/html/2402.08939v1)

[§3/T1–3](https://arxiv.org/html/2402.08939v1#S3.T2)：R-GSM 同一 GPT-4-turbo 的原序 94.1%、重排 85.0%；先前答对的条件子集 100%→89.9% 不能与全量混算。原证明拓扑序是有利输入，不是推理能力不变量；不由换序给所有模型固定降幅。

### [Counterfactual Analogies v1](https://arxiv.org/html/2402.08955v1)

[T1–2](https://arxiv.org/html/2402.08955v1#Sx7.T2)把反事实字母规则理解与类比成绩分开；联合设定 GPT-4 .452、受测人类 .753，样本和分母不同，.452 不是仅反事实子任务的准确率。不能从表现差直接判断是否见过训练样本、真实人类认知机制或所有类比。

### [aespa v1](https://arxiv.org/html/2402.08958v1)

[§3/T2–4](https://arxiv.org/html/2402.08958v1#S3.T3)：按 Q/K/V 分解选重建 proxy，不等于多层联合最优。OPT-125M/Z-Fold、W3A16 WikiText-2 的常规 Hessian 38.74 PPL 对 attention-weighted Hessian 35.26；T4 是估算校准 FLOPs，13B 41→20 GFLOPs 不是 GPU 墙钟或端侧推理 kernel 的收益。

### [BlindTuner v1](https://arxiv.org/html/2402.09059v1)

[T1–2、T4](https://arxiv.org/html/2402.09059v1#Sx4.T2)：CIFAR-10 的同表加密/明文均 95.20%，训练 31.3342 分钟对 61.26 秒，不是加密提速。表 4 的其他方案跨工作量、基线与密码设定，不拼出一条普遍速度曲线；只核普通图像分类及加密边界，不把一类训练成功解释为隐私发布完备。

### [When Representations Align v1](https://arxiv.org/html/2402.09142v1)

[Figs.1–4 与 App. A](https://arxiv.org/html/2402.09142v1#S2)比较两点间距离、有效学习速率和初始化，另取 MNIST 的两点观测作拟合。encoder/decoder 以足够自由的光滑映射近似，成组拟合不是证明所有深度网络或语言模型都同一动力学；玩具正交特征和分类训练不能外推真实模型容量曲线。

### [TestGen-LLM at Meta v1](https://arxiv.org/html/2402.09171v1)

[§3–4/T3](https://arxiv.org/html/2402.09171v1#S4.T3)：Instagram 受测生成案例的 75% 构建、57% 稳定通过、25% 增覆盖，不等于建议接受率。摘要的 test-a-thon 组写类级 11.5%，贡献段和结果正文另写约 10%；原文未完全对齐两处口径，不拼作全量应用类的统一估计。73% 是作者报告的改进建议接受率；T3 另按平台数成功 trial，不能用来复算上述百分比。只取普通单元测试证据。

### [IN3 / Mistral-Interact v1](https://arxiv.org/html/2402.09205v1)

[§5/T3](https://arxiv.org/html/2402.09205v1#S5.T3)的模糊性判断 85.19% 对 GPT-4 82.41%，高级缺失细节恢复 72.28% 对 75.22%，平均轮数 4.15 对 2.69。观察到的意图指标和轮数交换不能证明用户满意或获得工具授权；不采可执行代理工具链。

### [Spectral Filters and Attention Sinks v1](https://arxiv.org/html/2402.09221v1)

[Figs.6–9](https://arxiv.org/html/2402.09221v1#S6)：在指定层输出/残差流施加过滤，对比随机方向、词表矩阵低奇异值区与保留 sink，观测 13B 的 NLL 和位置注意力变动；词表投影弱不等没有功能信号。干预依赖介入位置及模型，不能从局部效果导出结构删除或任意权重复用。

### [Self-Alignment for Factuality v1](https://arxiv.org/html/2402.09267v1)

[§4/T1–2](https://arxiv.org/html/2402.09267v1#S4.T2)：普通 TruthfulQA 中 Llama-7B 多选 25.60% 与加 Self-Eval 37.26% 是推理自评对照，不是完整 DPO 的因果效果；生成 True、Info、乘积各自有不同分母和评分风险。不采用传记/个人内容，不把自评分当外部核实。

### [Transformers Can Achieve Length Generalization v1](https://arxiv.org/html/2402.09371v1)

[Figs.3、10–11](https://arxiv.org/html/2402.09371v1#S4)将训练 1–40 digits 后少数设置到 100 位的最佳次结果与 10 次重训分布、初始化/数据先后对照分报。2.5× 是整数字符串长度工作点而非任意长上下文模型；带索引提示和反向输出改变题的表示。

### [Long-form Evaluation of Model Editing v1](https://arxiv.org/html/2402.09394v1)

[§5/T1、Figs.3–6](https://arxiv.org/html/2402.09394v1#S5.T1)：普通编辑评价中，短答指标与长文 factual/locality 并不稳定同向；ROME/MEMIT 的一致性收益伴随相关段落可见矛盾。作者用人评对照分类器及关联，不能审批长文事实、数据擦除或个体事实改写。

### [AQA-Bench v1](https://arxiv.org/html/2402.09404v1)

[Figs.1–3/T3–4](https://arxiv.org/html/2402.09404v1#S4.T3)：算法玩具环境用同样查询权限比较三类搜索；optimal predecessor/teacher-guiding 是受控替换之前步骤，不能并入开放运行准确率。示例并非总有利，不能由在固定算法玩具上的交互收益保证普通 Agent 或现实权限。

### [Extreme Video Compression v1](https://arxiv.org/html/2402.08934v1)

[§§3–4/T1–2](https://arxiv.org/html/2402.08934v1#S4.T1)：条件生成推到质量阈值后由编码端另发实际帧。0.06 bpp Ours 与 DCVC-DC 的 PSNR 24.37 对 34.68、LPIPS .10 对 .04，FVD 737.96 对 745.86 且离散大，不宣布全面胜出。编码端比较使用真实输入，解码端依赖已发参考；额外生成成本、遗失细节及不支持配置不能作零，非无损恢复。

### [LongForm v2](https://arxiv.org/html/2304.08460v2)

[v2 §5/T4](https://arxiv.org/html/2304.08460v2#S5.T4)较[v1](https://arxiv.org/html/2304.08460v1)新增同 LLaMA-7B 的 FLAN、LongForm-C 与混合。NLG METEOR 分别 9.1/19.7/16.5，NLU MMLU 36.6/35.2/38.9，说明更高 NLG 分不能代表通识没有退步；语料和目标同时变，不归因给逆生成这一步。保既有旧版已有的多语言结果，不算首次。

### [cuSync v3](https://arxiv.org/html/2305.13450v3)

[父版 T4](https://arxiv.org/html/2305.13450v2#S5.T4)与[v3 T4](https://arxiv.org/html/2305.13450v3#S5.T4)的 batch 1–64 行，StreamSync 的 grid 从 1×24×6 校正为 1×24×4、waves 第一项从 0.9 到 0.6；同一行 StreamSync/TileSync 378/355 µs 保持，T5 的所核数值主体相同。只修比较资源配置，不能叫新增端到端 speedup。v3 列 artifact 指南，但没有编译运行，不替其背书。

### [David helps Goliath v2](https://arxiv.org/html/2305.14771v2)

[v1](https://arxiv.org/html/2305.14771v1)已有扩散侧路协作；[v2 T1–2](https://arxiv.org/html/2305.14771v2#S5.T2)新增普通任务人工偏好，Ssd-2/平/OPT 为 43/26/25 共 94；目标权重下部分 relevance 上升、其他点下降，不推任意权重优，也不推全域安全或实际推理加速。Ssd-2 自身预训练变化与协作代价须分账。

### [DPZero v2](https://arxiv.org/html/2310.09639v2)

[v1](https://arxiv.org/html/2310.09639v1)已有无反向差分隐私的理论设计；[v2 T2–3](https://arxiv.org/html/2310.09639v2#S5.T3)新增 RoBERTa 355M 三 seed 精度，以及 SST-2 的受测 step 费用：在 ε=2、δ=10⁻⁵，DPZero 91.8%、0.347 s/step、2668 MiB，对非 DP MeZO 92.5%、0.345 s、2668 MiB。不是相同保证下的稳定精度等价，DP-AdamW 有不同费用与准确率。条件依赖邻接、会计和数据支持，不向全训练/产品外推。

### [diff History v2](https://arxiv.org/html/2312.07540v2)

[父版 T1](https://arxiv.org/html/2312.07540v1#S4.T1)已有 32M 示范、GPT-2 预训 no world-model、diff history 工作点 1885；[v2 T1](https://arxiv.org/html/2312.07540v2#S4.T1)给同工作点 1885±213，并列新增 64M 示范 2766±481、median 1802。它不是‘仅换压缩器’的控制，也不让玩具环境的 state deltas 认证真实命令可重放或任意历史保真。

### [Compartmentalized Diffusion Models v3](https://arxiv.org/html/2308.01937v3)

[v2](https://arxiv.org/html/2308.01937v2)已有分仓训练、推理组合与类条件 FID；[v3 §3/T2](https://arxiv.org/html/2308.01937v3#S3.T2)新增普通图文对齐 TIFA。报告中未适配 SD2.1 81.7，最佳 CDM 83.81；MSCOCO 三个审美切片各 1k，与整集/未适配基线的训练样本、组成不同，不归因给组合本身。每分仓的适配训练和读取成本未消失；分仓和删一个子模型不证明差分隐私、擦除证书或原图无记忆。

### [Large Language Models are Null-Shot Learners v2](https://arxiv.org/html/2401.08273v2)

[v1 T1](https://arxiv.org/html/2401.08273v1#S4.T1)四个模型行在 [v2 T1](https://arxiv.org/html/2401.08273v2#S4.T1)保持；新增 Gemini Pro/Chat 的反侧，同一模型无证据输入比较中 Pro 的 AQuA +38.46%、StrategyQA −24.43%、TriviaQA −63.96% 都是相对其各自零样本基线，不是百分点、任务认证或模型行为保证。仅留缺证据输入的防御性负结果，不提供提示、规避或复现，也不将没有作答和答案错误相混。

## 5. 缺口与下一步

- **本窗终态保留项。** 以下限制不支持正面证据、Books 或无遗漏断言；仅在对应原始资料可获得时定点复开。
- **外部保留。** Gemini 当窗早报告缺口已关闭，同公告归并；后版不计新候选。其余 [机构历史缺口和恢复条件](../_sources/daily-20240216/DISCOVERY.md#机构来源与跨日归属)保持：Sora 技术文的 RSS 字段与当时公开链不能互相替代；V-JEPA 可定时公开记录晚于本窗，日期级官网条目不能证更早正文。仅以能明确北京时间边界的同期官方正文或同一事件公开记录重开。混元依旧暂停；所有保留项不算正面证据、Books 或覆盖证明。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

核到 02-15 原榜实际头尾 1–619 和三段公告日，独立检查 31 个候选的日期/准入、确版证据、条件和 Books 处置。Cross #355 使用日程下界与同一 DOI 登记上界；重核 7 项重要修订的真实差额，R482 仅采用新增图文对齐 TIFA，R563 仅采用新增模型任务反侧，cuSync 区分配置纠错与不变时延。核原榜代表性排除 N40、N276、及 [定点筛选的修订和安全边界](../_sources/daily-20240216/DISCOVERY.md#作者冻结原榜与收口)；不称全部宽表逐篇读。对 Gemini 公告、58 页早版 PDF 的响应头/字节身份与原页独立复读，区分晚版、单针和多针口径。Ch66 对照 PRE 通过，独立重读实际改动及两侧，未改变现有 RTL 与多模块验收责任；未审书中无关段落。V3 结构与一致性校验通过；历史机构缺口仍在本窗 §5。
