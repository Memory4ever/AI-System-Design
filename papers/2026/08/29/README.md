# Daily Research — 2026-08-29

**规范：** V3
**窗口：** 2026-08-28T09:00:00+08:00 ～ 2026-08-29T09:00:00+08:00
**窗口说明：** 按 2026-11-21 恢复授权，仅补查遗漏；原滚动窗、四项候选的日期／评分／链接和有效原证据保留。
**补充窗口：** 2026-08-28 ～ 2026-08-28
**冻结候选日期：** [补查前原报告](../_sources/daily-20260829/baseline-before-supplement-20260829.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T21:06:50+08:00

## 1. 结论

以下两段只保留 2026-09-07 的原滚动窗结论；不描述 08-28 补窗早段。

本窗从 14 个每日来源中确认四个材料家族：Anthropic 的自动化对齐研究闭环与主观研究评估方法、腾讯混元 Hy4 preview 模型/运行时 artifact，以及 OpenAI 对 Cursor 的供应合同变更。相邻日报的来源水位与官方日期将三个仅有日级日期的发布收窄到本窗内；Hy4 以初始 commit 的精确时间归属。arXiv 在本窗没有新的公告批次。

四项均已读到足以支撑采用命题的原始正文。前三项强化现有 Evaluation、MoE、长上下文与推理执行主线，Books 已有具体论点承载；OpenAI 事件只证明供应关系与未来可用性变化，不披露模型机制，故仅报告。独立复核确认来源归属、证据边界与 Books 处置一致，本日闭环。

自然日补窗新增 **19 个材料家族**：13 个 arXiv 首公告、3 个重要论文修订和 3 个机构制品事件；10 项标准、9 项深入。训练侧对照发现，合并专家能提高单样本正确率，却未测出解覆盖率随之提高。世界模型侧，回访帧像不等于记住了场景；R2M-Bench 的同段非回访对照已整合到 Ch25，将普通时序稳定性、回访增量与动作完成分开。Kimi 权限修订仅支持精确制品的会话状态隔离证据，不外推整套授权系统。机构历史目录的剩余外部限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,421 项中本日两条：原 Cursor 精确去重，泰国创业业务公告排除 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research?hsLang=en) 08-26／08-31 界；Alignment Science 的两个 08-28 家族沿用原审阅 | 已检查 | 只对可见 Research 切片和具名原件判断 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 100 条、Omni 1.1 原文精确日期；[Google Research RSS](https://research.google/blog/rss/) 两侧为 08-27 UTC（本窗地球科学应用）和 08-31 UTC | 已检查 | 精选条目不等全量科研目录 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)／[八月 Newsroom](https://about.fb.com/news/2026/08/)及官方域日期补检；Newsroom 日期过界不等 FAIR 论文公开日 | 受阻 | 无可枚举的 08-28 FAIR 历史正文索引 |
| SRC-QWEN | [官方目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) 08-26 20:30 +08:00 近界；[npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 唯一窗内 nightly，对照上一发行 0.22.2、仅核新的 standalone SDK 边界 | 已检查 | 不以 nightly changelog 证明所有条目和运行效果 |
| SRC-DEEPSEEK | [官方发布记录](https://api-docs.deepseek.com/updates/)八月 08-21 向上过窗到九月；本日精选切片没有具名机制信号 | 已检查 | 无可定位的独立材料，不宣称全渠道均无发布 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[正式日志](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)及[制品](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)；仅 0.39.1 补丁在本窗，0.39.0 的 08-27 条目不并入 | 已检查 | 局部权限设置更正不证明完整隔离 |
| SRC-TENCENT-HUNYUAN | 既有动态 Research 停止边界生效；未再访问或换路。原 Hy4 已审事实保留 | 受阻 | 未取得自然日“全部”历史目录 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)和[官方发布说明](https://docs.z.ai/release-notes/new-released)的 08-26 GLM-5.3-Flash 近界；另现 08-27 页面素材修改并非新发布 | 已检查 | 无具名本窗新技术发布 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 08-26／08-31 可读卡片跨窗，主题限基础模型、训练、推理、多模态和 Agent | 已检查 | 可见目录不是全量历史发布清单 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)返回入口但无当日日期档案，限定官方域补检无可判归属技术正文 | 受阻 | 缺按日可查技术目录 |
| SRC-XIAOMI-MIMO | [Paper / Blog](https://mimo.xiaomi.com/)可见公开页未给本窗日期切片，限定官方域补检无可判归属技术正文 | 受阻 | 缺可以盘点 08-28 的历史目录 |
| SRC-MINIMAX | [Research / Blog](https://www.minimax.io/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)和官方域补检未恢复本日技术档案截面 | 受阻 | 公开索引不足以按日期关闭该入口 |
| SRC-ARXIV | 12 个 [08-28 官方 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-28)到实际公告段尾；按主线查漏，13 个新刊、6 个 Replacement 定点，3 个实质修订入表 | 已检查 | 宽列表非逐项筛选分母；相邻报告仅精确去重 |

实际日期页、修订对照、机构止点与代表性排除见[补查原件记录](../_sources/daily-20260829/SUPPLEMENT_20261121.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Automated Researchers Can Mitigate Well-Characterized Alignment Failures](https://alignment.anthropic.com/2026/automated-alignment-researchers/) | 2026-08-28T09:20:00+08:00 ～ 2026-08-29T00:00:00+08:00 | 自动研究 Agent 的 proposal、experiment、evaluation 与 commit 权限分离；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的独立 evaluator、hidden evidence 与发布 Gate |
| [TASTE: Can AI Models Judge AI Safety Research Proposals?](https://alignment.anthropic.com/2026/taste/) | 2026-08-28T09:20:00+08:00 ～ 2026-08-29T00:00:00+08:00 | 无客观 oracle 时以专家讨论、置信与分歧构造可审计 evaluator；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的多证据 adjudication 与 abstention |
| [Hy4 preview](https://github.com/Tencent-Hunyuan/Hy4-preview/tree/72c695e1d35f031d6a1c6cc19b748b1c46222bf3) | 2026-08-28T14:58:08+08:00 | 770B/49B-active MoE、稀疏 attention、跨层索引复用与原生 MTP 的共同部署 artifact；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：MODEL-MOE，[Ch21](../../../../books/part-02-model/21-moe.md)；INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Our decision on Cursor following its acquisition by SpaceX](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/) | 2026-08-28T09:20:00+08:00 ～ 2026-08-29T00:00:00+08:00 | 模型供应终止改变 provider dependency 与迁移合同，但不披露技术机制；1 + 2 + 2 = 5 | 标准完成 | 仅报告：只保留版本/供应事实，不把未披露原因写入 PLATFORM-PRODUCTION |
| [Survival-Guided Length Control for Efficient Diffusion Language Models](https://arxiv.org/abs/2608.26374v1) | 2026-08-28 | 一次预估 EOS 生存曲线决定去噪长度，区分逐请求控制与数据集均长；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 masked DLM 解码配置 |
| [Preserving General Capabilities during Domain Specialization with Uncertainty-Calibrated MOPD](https://arxiv.org/abs/2608.26735v1) | 2026-08-28 | 把发现有学习价值的轨迹与验证 token 更新方向分开，并做预算匹配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两类受测专长恢复条件 |
| [Consolidating RLVR Capabilities Across Domains](https://arxiv.org/abs/2608.27409v1) | 2026-08-28 | 统一专家与数据对照三类融合，单样本精度改善未测得解覆盖增量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两模型、五领域的融合决策证据 |
| [Boosting LLM Exploration via Weak-Model Guidance in RLVR](https://arxiv.org/abs/2608.27420v1) | 2026-08-28 | 外部弱模型前缀改变训练时访问的推理状态，与无前缀训练混合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学任务探索及额外前缀预算 |
| [Distributed Training using an Intelligent Network](https://arxiv.org/abs/2608.26453v1) | 2026-08-28 | 将多播、网内聚合和轮换同步组作为共同调度变量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：九城拓扑模型下的设计边界 |
| [Predicting Consequences and Reinforcing Navigation Policies with Latent World Models](https://arxiv.org/abs/2608.26190v1) | 2026-08-28 | 预测动作与目标 latent 的兼容性而非重建下一帧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：导航的局部可规划表示 |
| [GraphMemix](https://arxiv.org/abs/2608.26983v1) | 2026-08-28 | 将节点直接证据与相对锚点的关系增益分账，在预算内组装证据森林；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md) 的检索范围与交付原证据分离 |
| [Self-OPD](https://arxiv.org/abs/2608.26872v1) | 2026-08-28 | 在同一学生的流采样中，用自参考与分支终局奖励构造逐步正负监督；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限图像奖励，与现有采样和 post-training 分工相容 |
| [Video-OPSD](https://arxiv.org/abs/2608.27065v1) | 2026-08-28 | 给自教师选时间局部证据帧，再针对依赖该视觉证据的 token 蒸馏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖证据标注与已测 rollout 配置 |
| [R2M-Bench](https://arxiv.org/abs/2608.27328v1) | 2026-08-28 | 同段 rollout 的等时隔非回访与短程对照分离泛时序相似与回访增量；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25 Evaluation](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#evaluation从画面质量到干预结果) |
| [Successive Capacity Growth](https://arxiv.org/abs/2608.27367v1) | 2026-08-28 | 函数保持地试扩宽／扩深，并对预测损失验收保留或回滚；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小型 JEPA encoder 的受限扩容 |
| [WALL-SS](https://arxiv.org/abs/2608.26239v1) | 2026-08-28 | 时间越远可降观察尺度但仍保动作对应和固定身份锚，按包提交流式状态；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 的近期精状态、长期有界历史与身份锚 |
| [CLAP](https://arxiv.org/abs/2608.27406v1) | 2026-08-28 | 跨本体视频学习的 latent 动作再用可执行末端动作落地，比较动作口径；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的可迁移参考与目标本体执行分验 |
| [When Top-K Misses the Decision v5](https://arxiv.org/abs/2607.07050v5) | 2026-08-28 | 重要修订：用同支持与梯度强度的对照收窄路由蒸馏的作用归因；不重复评分 | 深入完成 | 仅报告：修订增加证据限定，不新增工具权限机制 |
| [When Stale Constraints Go Unchecked v2](https://arxiv.org/abs/2608.25553v2) | 2026-08-28 | 重要修订：发现 held-out 时序矛盾并预先登记修正复跑；不重复评分 | 深入完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) 对来源可达、已替代状态和定额验证的区分 |
| [NestedKV v2](https://arxiv.org/abs/2605.26678v2) | 2026-08-28 | 重要修订：同预算保留证据、规模验证和 OOM 分账细化 KV 评价；不重复评分 | 深入完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的实际驻留、选择器与质量分验 |
| [Gemini Omni 1.1 Flash](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-omni-1-1-flash/) | 2026-08-28 | 视频延展可显式继承上次生成，并扩大可读前段约束；1 + 2 + 2 = 5 | 标准完成 | 仅报告：外部 API 合同，不推断服务内部记忆 |
| [Qwen Code v0.22.2-nightly.20260828.7357136dd1](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.2-nightly.20260828.7357136dd1) | 2026-08-28 | standalone SDK 入口把无托管工作区的会话创建与 daemon 已协商能力分开表达；2 + 2 + 2 = 6 | 标准完成 | 仅报告：nightly 固定代码，不认证端到端兼容 |
| [Kimi Code 0.39.1](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%400.39.1) | 2026-08-28 | Web 权限模式的状态归属收窄到单一会话；1 + 2 + 2 = 5 | 深入完成 | 仅报告：版本级防护更正，不认证所有执行面 |

## 4. 证据与知识整合

### [Automated Researchers Can Mitigate Well-Characterized Alignment Failures](https://alignment.anthropic.com/2026/automated-alignment-researchers/)

原始报告把研究循环拆为问题提出、实验执行、结果评估与研究方向选择，并通过受限工具、独立验证与人工/外部评价降低自证闭环。它证明在作者给定环境中，自动研究者能发现并缓解一组对齐失败；不能证明 evaluator 不会与 generator 共偏、hidden set 永不泄漏，或系统可以无人监管地提交长期结论。长期设计含义是 proposal authority 与 acceptance/commit authority 必须分离，这已由 Ch66 的 evidence object、独立 evaluator 与 release gate 承载。

### [TASTE: Can AI Models Judge AI Safety Research Proposals?](https://alignment.anthropic.com/2026/taste/)

TASTE 面对没有单一 ground truth 的研究问题，不把一次模型评分当作置信度，而是保留多位专家的理由、置信区间与分歧，再据此筛选可继续研究的命题。其证据支持“主观任务也需要显式评价合同与 abstention”，不支持把专家共识当作事实证明。Ch66 已区分 metric、judge、human adjudication 与 decision owner，因此无需重复追加。

### [Hy4 preview](https://github.com/Tencent-Hunyuan/Hy4-preview/tree/72c695e1d35f031d6a1c6cc19b748b1c46222bf3)

初始 commit 固定了模型卡、权重入口、部署与微调说明：backbone 为 770B 总参数、49B token-active 的 MoE，77 个 MoE 层各含 256 routed experts 与一个 shared expert；attention 采用 Gated DSA 与跨层 IndexCache，并提供一层原生 MTP 及 vLLM/SGLang 启动方式。模型卡只证明公开配置和作者 benchmark，未披露完整训练数据、算力、并发、SLO 或独立复现；这些数字不能外推为通用 MoE 或 speculative decoding 性能常数。现有 Ch21、Ch22 与 Ch48 已拥有条件计算、长上下文索引与 MTP 的机制和 trade-off，本项作为组合 artifact 不改变结论。

### [Our decision on Cursor following its acquisition by SpaceX](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/)

官方说明只证明供应关系将终止、未来模型不再继续提供这一合同事实。它没有公开内部安全判断、模型行为变化或基础设施机制，因此不能反推技术原因，也不足以修改长期章节；只作为 provider concentration、迁移与退出计划的窗口事实保留。

### [Survival-Guided Length Control for Efficient Diffusion Language Models](https://arxiv.org/abs/2608.26374v1)

[v1 §2–3、Table 1 与 Limitations](https://arxiv.org/html/2608.26374v1#S2)把初次前向所得 EOS 似然转成输出长度期望，再据此选择去噪缓冲；§3.3 固定均长对照显示不能只解释成普遍缩短上限。作者在 LLaDA-8B-Base、Dream-7B-Base 上用固定最大长度 AOAR 对照，比较单样本解码秒数和各任务的判分。可取是同模型把长度从固定配置变为逐请求预算；单次前向仍要付费，结果不覆盖长上下文、多轮或服务并发和 SLO。仅报告。

### [Preserving General Capabilities during Domain Specialization with Uncertainty-Calibrated MOPD](https://arxiv.org/abs/2608.26735v1)

[v1 §3.2–3.5、§4.1–4.4](https://arxiv.org/html/2608.26735v1#S3)分开改进机会与可信方向：较高温探索供候选、以正优势密度筛轨迹；再以教师自己的 centered log-likelihood 校验该 token 的更新符号。Table 4 的八样本/题匹配对照支持差额不只是增大 rollout 数，专长与通用均值仍依赖教师和路由。同属受测恢复任务，不认定 CLL 是校准真值或广泛消除遗忘；教师评分、筛选与无效采样也计费。

### [Consolidating RLVR Capabilities Across Domains](https://arxiv.org/abs/2608.27409v1)

[v1 §4–5、成本表与 App F](https://arxiv.org/html/2608.27409v1#S4)在 Qwen3-4B/8B、五种能力共享数据与专家设置下比较权重 Merge、Mix RL 与 MOPD。跨方法均值最大只差 1.4 点，单个 benchmark 可差 8.6 点；大样本下未见解覆盖提升，不能把单抽样重排当新解。已有专家且成本优先可试 Merge；无专家时混训需调数据配比；以保留专业行为优先时评估教师约束及完整制备成本。两个 held-out 指标不证明所有原有能力无损。

### [Boosting LLM Exploration via Weak-Model Guidance in RLVR](https://arxiv.org/abs/2608.27420v1)

[v1 §3–6 与 Limitations](https://arxiv.org/html/2608.27420v1#S3)以 Gemma-2-2B 或 Llama-3.2-1B 的部分推理作为 Qwen2.5-7B 或 Math-7B 的额外训练状态，再混进仅问题的训练支路，测试仍不需弱教师。大 `k` 的 pass 增益较稳定，pass@1 并非总提高；作者的数学题、生成协议与前缀采集预算限定结论。额外模型推理与筛选不免费，不把演示泛化成任意低质量前缀都能增探索。

### [Distributed Training using an Intelligent Network](https://arxiv.org/abs/2608.26453v1)

[v1 PDF §2–5](https://arxiv.org/pdf/2608.26453v1)使发送边复制、接收边聚合及不同轮的岛屿分组共同服从拓扑与带宽；更长的一轮同时买来混合并增大交换陈旧度。九城市 DoubleZero 样式拓扑对比的是仿真中的无／有网络能力与组网安排，不是完整模型真实 WAN 训练吞吐、收敛样本效率或生产 SLO。只有能够部署相应数据平面且硬件／链路预算成立时，才需要把网络能力纳入同步设计。

### [Predicting Consequences and Reinforcing Navigation Policies with Latent World Models](https://arxiv.org/abs/2608.26190v1)

[v1 §3.2–3.4、§4.1–4.5 与 App B/D](https://arxiv.org/html/2608.26190v1#S3.SS2)训练的是给定动作后的目标兼容度，而非像素未来；跨轨迹替代动作有离线反事实标签，移除该支路的消融支持所测导航选择的重要性。作者另在三套机器人导航数据及室内机器人测试；兼容度依赖视觉特征与空间接近的关系，不是任意场景动力学或无标注物理学习。现有真实观测反馈和完整模拟仍是迁移边界。

### [GraphMemix](https://arxiv.org/abs/2608.26983v1)

[v1 §3.2–3.5、§4.1–4.4、App A.3/A.6](https://arxiv.org/html/2608.26983v1#S3)先定界候选图，再把节点直接效用、锚点条件下的关系价值和开启独立证据链的费用拆开，以冻结 reader 测额外证据与成本。受限精确搜索只在预先圈定的候选集合内，既不等对全库补全，也不能由 judge 一致性证明真实事实；生命周期费用含关系验证和多模态阅读。Ch76 关于小粒度匹配与完整可引用证据交付分开的设计已承载长期约束，本项保留为有代价的具体查询期策略。

### [Self-OPD](https://arxiv.org/abs/2608.26872v1)

[v1 §3.2–3.4、§4.1–4.3 与 App A](https://arxiv.org/html/2608.26872v1#S3)在确定性 ODE 自参考之外，从同一时间步产生随机 SDE 分支，以终态奖励相对参考为逐步监督，且保留正负分支。作者将同奖励 Flow-GRPO 与 teacher-based DiffusionOPD 分开比较，混合奖励同时核同一图像、不可拼接独立题组的选择性高分；Fig. 7 也明确计入 warm-start，教师对照时钟来自原报告。随机分支和完整生成仍有训练费，奖励本身不穷尽画质，不把图像实验扩到其他模态或通用的教师替代。

### [Video-OPSD](https://arxiv.org/abs/2608.27065v1)

[v1 Method、RQ2/RQ4/RQ6、Tables 3–4](https://arxiv.org/html/2608.27065v1)对教师分开做证据帧／非证据帧、全段采样与是否看真值答案的对照。最终只训练学生从全视频作答；标过的证据窗口是训练特权，不是线上必有的 oracle。单 rollout 比所测 GRPO 省训练耗时，但比标准 OPSD 仍增加耗时、非证据帧会稀释监督；需另计证据制备、分布迁移和真实剪辑边界。

### [R2M-Bench](https://arxiv.org/abs/2608.27328v1)

[v1 §3–5、§7、App B/D](https://arxiv.org/html/2608.27328v1#S4)用 100 张参考图与三种离开/返回脚本，在同一条生成 rollout 内配回访、等时隔非回访和短程帧对。MG 为回访比普通长间隔帧对多出的相似度；NMR 再除短程相对基线的动态范围，小分母不能报告为正常归一化分。七个模型的作者分析显示，与生成运动量的模型内相关绝对值由原相似度的 0.207 降为 NMR 的 0.072；210 条抽样轨迹的人评相关是另一个观察，不声称 NMR 比原分数更贴近人评。配对依赖运动和位姿，短程参考、成功回访和归一化纳入人口分开；目测一致不能还原内部记忆。虽为 6 分，因 Ch25 确有同段时序基准的长期缺口，针对该评价命题深入，已写入 MIST 之后、策略比较之前，并通过实际写后核验。

### [Successive Capacity Growth](https://arxiv.org/abs/2608.27367v1)

[v1 §2.2–2.4、§3.1–3.4、§4](https://arxiv.org/html/2608.27367v1#S2)让现有可预测输出在插宽头或插深层的初始化瞬间尽量不变，再按验证预测损失判继续训练或回滚。表 4 的 bit-exact 是作者六个验证运行中的即时损失比与差，不是任意输入或模型训练轨迹等价；不同环境可选不同方向，尝试训练本身付费，扩展到大型视频模型的收益未证实。仅报告。

### [WALL-SS](https://arxiv.org/abs/2608.26239v1)

[v1 §3.2–3.3、§5.3、§6.2–6.6](https://arxiv.org/html/2608.26239v1#S3)把视觉记录按时间尺度降精度、与对应动作成对保留，身份锚仅源于首观测；连续流式生成按已完成包提交。受控监督 checkpoint 对 reward-aligned checkpoint 同初态/动作/采样作对照，支持边界与动作误差的局部变化；私有数据和所测闭环任务限定外推。固定活跃 bank 不是全过程恒定延迟或真实状态证书；Ch25 近期精确、远期降采样、有界 bank 和真实观察回正已给出长期边界。

### [CLAP](https://arxiv.org/abs/2608.27406v1)

[v1 §3.1–3.3、§4.1–4.4、§5、App §8.1](https://arxiv.org/html/2608.27406v1#S3)分开从无标注视频学习动作 latent、以末端执行器空间重新落地，以及用目标本体少量增量适配。报告的跨本体对照里，末端输入相对离散语言提供更细条件；“零样本”指其特定目标任务条件，不等于没用过机器人动作数据，更非无标定物理迁移。Ch26 已将迁移的参考/意图与具体本体的可执行动作分验，本项是该边界的受限证据。

### [When Top-K Misses the Decision v5](https://arxiv.org/abs/2607.07050v5)

[v5 §3.1–3.4、§5.4/5.7 及 App B](https://arxiv.org/html/2607.07050v5#S3)新增冻结 Qwen3.5-9B 路由审计、非工具 placebo 与仅幅度匹配的对照。受测行为可受稀疏监督漏掉决定性坐标影响，质量高的 retained mass 不是学生梯度方向或幅度的证书；恢复该坐标使过度调用下降，但漏掉必要调用的代价同时增加。Llama 的跨族实验只支持方向支持不对称，不证明普遍的任务改善；亦不由模型调用倾向推断工具已授权。只报告修订证据，不给原家族新分。

### [When Stale Constraints Go Unchecked v2](https://arxiv.org/abs/2608.25553v2)

[v2 精确正文](https://arxiv.org/html/2608.25553v2)披露旧 held-out 时间线存在矛盾，因此保留旧跑的适用边界，新跑用预先登记的一句修正保持验证预算为两条记录。强制一槽指向关键路径的修正对照达到作者所报 +73.3 点，五个受测模型为正；这仍是实验者知道关键路径，不是生产可自行发现或永不错用的验证器。Ch77 对不可变出处、当前事实和定额验证优先级的设计不变；不冒用 v3 补充实验。

### [NestedKV v2](https://arxiv.org/abs/2605.26678v2)

[v2 §3.2–3.5、App B.1–B.4](https://arxiv.org/html/2605.26678v2#S3)虽未改摘要，却补上 Qwen3-32B 的 4k/8k RULER、Qwen3-4B 同 top-k 下答案证据保留及 eager-attention 的 OOM 分账。Qwen3-4B 单 L20、bf16、32k、淘汰 75% 的同 retained-count 对照中压缩方法 decode 近似，相对 prefill 仍有选择器成本；证据跨度不保证所有 QA、OOM 不是零正确率，也不外推 paged 服务并发/SLO。Ch45 已要求缓存压缩分测实际占用、选择器可见量和质量，不需另改长期设计。

### [Gemini Omni 1.1 Flash](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-omni-1-1-flash/)

发布正文 “Extend scenes” 示范跨调用传入上次生成的 interaction。作者说此前模型只参考最后 1 秒，新版可参考最多 10 秒，因此可引用的前段条件扩大；这不是旧版不能延展，也不保证所有风格和人物都一致。首末帧控制和分辨率不额外凑机制；不推断后台 KV、视频存储时限或性能。网页显示 08-27、结构化 `datePublished` 折北京时间 08-28，见来源记录。

### [Qwen Code v0.22.2-nightly.20260828.7357136dd1](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.2-nightly.20260828.7357136dd1)

[PR #10294](https://github.com/QwenLM/qwen-code/pull/10294)和[发行树的 SDK 类型](https://raw.githubusercontent.com/QwenLM/qwen-code/27e3250147647e0eb805a7800df6957ce569eeb3/packages/sdk-typescript/src/daemon/standalone-sessions.ts)用 `standalone_sessions_v1` 标识能力、另声明 standalone 的 context、working directory 与 create/restore/list 类型。上一正式 tag 无同文件，精确 npm 只认证 CLI nightly 制品日期；新 TypeScript SDK 代码的存在不是独立 SDK 包已发行或所有 daemon 已支持。仅报告此接口版本，不合并 nightly 其它修复，不以代码和作者单测证明本地运行。

### [Kimi Code 0.39.1](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%400.39.1)

官方精确发布说明与 [Kimi Code 日志](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)一致：Web 权限模式由会话拥有，不是全局设置；可采用范围只到修正后的状态边界，不证明工具服务授权、其它客户端或多用户全路径全隔离。精确版本分开发行，08-27 的 0.39.0 研究/功能不计本日。仅报告该防护差分；未复现、未探测旧版本。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。Meta FAIR、百度 ERNIE、小米 MiMo、MiniMax 未取得有日期且可枚举的本日技术目录；§2 与[当日记录](../_sources/daily-20260829/SUPPLEMENT_20261121.md#日频机构实际止点)列出已经可见的官网、日期邻界和仍缺的入口。仅取得官方 08-28 历史日期索引或具名窗内原文时，按对应来源定点重开，其他暂无可执行待办。

腾讯混元动态 Research“全部”仍按明示停止：本轮没有恢复或换路绕行，原 Hy4 证据不变。只有平台恢复并允许访问官方当日列表，或用户提供具名带日期的官方目录原件，才定点重开本日切片。不根据其它来源推断混元遗漏或不遗漏。

## 6. 复核

原滚动窗复核者：`/root/aug01_08`；结论：通过。

14 个每日来源均有本窗检查结论，四个候选与本节标题一一对应。当前官方页面确认两篇 Anthropic 材料的日期、标题与采用命题；Hy4 使用固定初始 commit，OpenAI 事件只保留供应合同事实，没有反推内部机制。评分与审阅深度相符，未见 withdrawn 或漏掉的 Structural Candidate。Ch21、Ch48、Ch66 的具体机制可定位；OpenAI 项保持仅报告是安全边界。报告、Evidence 与 Books Decision 均已完成。

复核者：`/root`（独立于补查作者 `/root/aug29_author`）
结论：通过

独立对照 19/19 个新增家族，重新核 13 个官方 New 和 3 个实质修订的公告组；对同摘要但实质增补的 NestedKV、已修正时间线的 Stale Constraints、匹配对照的工具蒸馏分别校准。复查 Kimi 日期和发行声明、Google 原文表明增加的是可用前段视频而非首次支持续接、Qwen SDK 类型并非 SDK 独立发行。Ch25 实际正文及其左右论证与章尾已核，三种配对的人口和运动边界保留，结果不推内部记忆。抽核重复、非实质修订、产品域外和厂商日期限制；原 4 项候选、窗口及证据逐字保留。V3、链接与 `git diff --check` 通过。
