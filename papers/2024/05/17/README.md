# Daily Research — 2024-05-17

**规范：** V3
**窗口：** 2024-05-16 ～ 2024-05-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:36:23+08:00

## 1. 结论

- 长上下文服务必须把重读缓存、实际能同时驻留的会话和转移到主机后的成本分账。理论峰值模型给出约束，具体可调负载仍要运行验证。ALPINE 的定图对照则把局部可达学习和跨已见子路径的组合分开。
- Anthropic Python SDK 0.26.0 的增量 JSON 快照在 block 结束之前就可见，调用仍需自己的执行验收。百度同一天更新 ERNIE3.5 的服务长度、另一 Lite 工件管理和 Speed 的计费角色三类事实。
- Thursday 原榜 504 个唯一 ID，主题初筛和固定／触发来源合计保留 43 个家族，22 项深入、21 项标准，含 16 项重要修订不重复评分。Ch79 增加一处定图路径训练的可达关系断面。其余条目保留报告中的证据边界。整日报已独立验收，外部保留项见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API](https://developers.openai.com/api/docs/changelog)、[SDK 文件记录](https://pypi.org/pypi/openai/json)及[日标关联的 Reddit 原告](https://openai.com/index/openai-and-reddit-partnership/)。 | 已检查 | 窗口内无 SDK 新文件。合作公告仅数据接入和合作范围，未披露新训练/工具机制；页面只有 May 16 日期，不据此确定北京时间首公开。 |
| SRC-ANTHROPIC | [05-16 06:34Z Research 原榜](https://web.archive.org/web/20240516063408id_/https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview) 与 [SDK v0.26.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.26.0) 精确对照。 | 已检查 | 可核同期门户与版本中，入选 SDK Beta 工具流和请求/响应类型。 |
| SRC-GOOGLE-AI | [DeepMind publications p4](https://deepmind.google/research/publications/page/4/)/[p5](https://deepmind.google/research/publications/page/5/)、[Blog p9](https://deepmind.google/blog/page/9/)～p11、[Google Research 2024](https://research.google/pubs/?category=2024) 及[官方五月 Blog](https://research.google/blog/2024/05/)，另核 [Gemini API](https://ai.google.dev/gemini-api/docs/changelog)／[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | 有 May 16 日标的 DP 合成训练数据技术正文，原字段无时区，最早实得原站回放在北京时间 05-17。缺足以裁定发布日的同期一手证据及 Research 历史日级完整目录。 |
| SRC-META-AI | [05-15 02:35Z Research 邻近回放](https://web.archive.org/web/20240515023555id_/https://ai.meta.com/research/)、[Blog p13](https://ai.meta.com/blog/?page=13)/[p14](https://ai.meta.com/blog/?page=14)、[工程五月归档](https://engineering.fb.com/2024/05/)。Llama3/Cookbook 附近提交与具名 [#513](https://github.com/meta-llama/llama-cookbook/pull/513) 对照。 | 受阻 | #513 初开北京时间 05-15，05-16 合并是同一 recipe；晚期 README/图片/路径无新执行机制。当前与窗前可读入口未补完整 FAIR 05-16 目录。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 05-11 Qwen-Max-0428 至 06-06 1M Agent 上下文，p8 早侧和 [Qwen1.5 路由](https://github.com/QwenLM/Qwen1.5) 目标 Git 时段。 | 已检查 | 实际目录日期段未见目标日事件。仓迁后当前无可见命中不代替不可见历史分支。 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/) 05-17 邻日条、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-05-15&until=2024-05-17) 及 HF [Lite](https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite/commits/main)/[Chat](https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat/commits/main) 精确对象、公开回放和社区活动。 | 受阻 | Lite 工件和 README 确有 BJT 05-16 对象时刻，但原始可见性的下限不明确，最早可复查公共证据在 BJT 05-17。分公开日期与工件对象日期留证。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog)、[组织仓](https://github.com/MoonshotAI)、[同期旧主页 05-15 18:52Z](https://web.archive.org/web/20240515185252id_/https://www.moonshot.cn/)。CDX 查 05-15～17。 | 受阻 | 旧站同 digest 快照是脚本壳，现代 Kimi 日志 04-30 Tool Calling→05-29 Blog 只证相邻具名事件。缺 05-16 研究/产品原目录。 |
| SRC-TENCENT-HUNYUAN | 整组与已识别同身份维持用户停止。 | 受阻 | 用户恢复该精确来源的授权或提供允许处理的原件后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p4](https://www.zhipuai.cn/zh/news?page=4)、[发布说明](https://docs.z.ai/release-notes/new-released)及 GLM-4/CogVideo/CogVLM 日期切片。 | 受阻 | Research 历史 CDX 查询 05-15～17 返回空阵列；现代入口和仓历史切片不能闭实际当日日录。CogVLM2 当前官方明示 05-20 公开。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)／[论文目录](https://seed.bytedance.com/en/public_papers) API 注册年 2024，article_type=1、2，page_token=0/20/40。 | 受阻 | 研究实际 19+18+10、总数 52；Blog 2+0、总数 31。has_more false 时停止，未返回记录没有证据。 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/) 和[千帆时序 2024 年 5 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)，并查 ERNIE develop 与发布。 | 受阻 | 当日 ERNIE3.5-128K 接口、Lite 导入和 Speed 新计费可核；博客原目录同站 CDX 无有效回放。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)和[首代论文 2505.07608v1](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 本次自然日早于已建立的 MiMo 项目。 |
| SRC-MINIMAX | [英文研究](https://www.minimax.io/blog)／[中文博客](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[GitHub](https://github.com/MiniMax-AI)及双语 News p9。 | 受阻 | 现代目录及页参数未得到 2024-05-16 技术窗口，旧域 05-15～17 CDX 无对应原文。 |
| SRC-ARXIV | [Thursday 05-16 原榜](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new)，[窗尾同版](https://web.archive.org/web/20240516154900id_/https://arxiv.org/list/cs/new) 与前后榜互校。使用日级 DataCite/OAI 辅助及具名原件。 | 已检查 | New 252、Cross 50、Replacement 202 条，共 504 个独立 ID；按主题定点判断，宽原榜作为发现范围。 |
| SRC-MLSYS | 实际 [2024 会议本窗日程](https://mlsys.org/virtual/2024/day/5/15)为 Santa Clara 当地 05-15 09:00–17:30 PDT，对应本窗北京时间 05-16 00:00–08:30。取四个 Session 2782–2785 的具名原件及 [Proceedings](https://proceedings.mlsys.org/paper_files/paper/2024)。 | 已检查 | 会场时段与已具公开稿的论文分别记录；仅会场/现出版目录未证另一个首发日期。 |

[实际来源与停点](../_sources/daily-20240517/SOURCE_EVIDENCE.md) · [精确版本与筛选](../_sources/daily-20240517/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Anthropic Python SDK v0.26.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.26.0) | 2024-05-16 | Beta 工具接口新增选择方式和按 block 的增量输入，显示消费时点与执行验收须分开。 2+2+1=5 | 深入完成 | 仅报告 |
| [ERNIE 3.5 128K / Lite 工件边界](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月) | 2024-05-16 | 千帆新增 ERNIE 3.5 128K 模型 ID 和上下文服务边界，Lite 的 INT8 导入需独立判断。 1+2+1=4 | 深入完成 | 仅报告 |
| [CLIP with Quality Captions](https://arxiv.org/html/2405.08911v1) | 2024-05-16 | 换描述质量会改变对比视觉预训练的密集迁移能力，并须与样本预算分离。 3+2+2=7 | 深入完成 | 仅报告 |
| [Neural Collapse Meets Differential Privacy](https://arxiv.org/html/2405.08920v1) | 2024-05-16 | 冻结特征的类内集中及偏移大小改变噪声下的下游分类边界。 2+2+2=6 | 标准完成 | 仅报告 |
| [长上下文推理的理论峰值模型](https://arxiv.org/html/2405.08944v1) | 2024-05-16 | 会话交互的预填、逐轮解码、缓存容量和换出是不同瓶颈。 2+3+2=7 | 深入完成 | 仅报告 |
| [循环网络的局部扰动学习](https://arxiv.org/html/2405.08967v1) | 2024-05-16 | 把准确的反向梯度和通过时间的局部扰动估计分开，在合成记忆任务中直接对照。 2+2+2=6 | 标准完成 | 仅报告 |
| [基于冻结特征传输的联邦迁移](https://arxiv.org/html/2405.09014v1) | 2024-05-16 | 在客户端可冻结同一前缀时，把迭代参数通信换成一次上传特征后的中央后半训练。 2+2+2=6 | 标准完成 | 仅报告 |
| [SSFL](https://arxiv.org/html/2405.09037v1) | 2024-05-16 | 用各客户端局部显著性决定同一可复用稀疏结构，再使每轮交换量跟活跃权重绑定。 2+2+2=6 | 标准完成 | 仅报告 |
| [下游适配后的安全重对齐](https://arxiv.org/html/2405.09055v1) | 2024-05-16 | 把下游效用恢复和防护目标分别检查，保留两者性能可能互相影响的反证。 2+2+2=6 | 标准完成 | 仅报告 |
| [SOEDiff](https://arxiv.org/html/2405.09114v1) | 2024-05-16 | 小掩码被低分辨率特征冲淡时，先让 teacher 看到放大的局部再训练原视图学生。 2+2+2=6 | 标准完成 | 仅报告 |
| [Curriculum Dataset Distillation](https://arxiv.org/html/2405.09150v1) | 2024-05-16 | 从适配学习阶段的合成样本而非一份静态最难集合出发，单验规模和跨架构迁移。 2+2+2=6 | 标准完成 | 仅报告 |
| [层级情绪可控合成](https://arxiv.org/html/2405.09171v1) | 2024-05-16 | 同一语句的 phoneme、word 与 utterance 情绪强度应能分开控制和测量。 2+2+2=6 | 标准完成 | 仅报告 |
| [HumanRankEval](https://arxiv.org/html/2405.09186v1) | 2024-05-16 | 用同问题的答案似然顺序与多条人类排序比较，不把一次自由生成看成唯一评估。 2+2+2=6 | 标准完成 | 仅报告 |
| [ALPINE](https://arxiv.org/html/2405.09220v1) | 2024-05-16 | 自回归路径数据学到的邻接和已见可达性可能不足以重构未见的传递闭包。 3+2+2=7 | 深入完成 | 整合 · AGENT-PLANNING · [Planning 能力](../../../../books/part-07-agent/79-planning.md#planning-能力要区分-acquisitionshaping-与-integration) |
| [Word Alignment as Preference](https://arxiv.org/html/2405.09223v1) | 2024-05-16 | 把机器翻译中覆盖和信息错漏变成同行候选比较，同时留词对齐代理误差。 2+2+2=6 | 标准完成 | 仅报告 |
| [DabFusion](https://arxiv.org/html/2405.09266v1) | 2024-05-16 | 用声节奏驱动帧间运动表示，并区分节拍、视觉质量和参考视角。 2+2+2=6 | 标准完成 | 仅报告 |
| [GrainGrasp](https://arxiv.org/html/2405.09310v1) | 2024-05-16 | 把普通桌面物体的总抓取姿态和具体各指接触约束分开验证。 2+2+2=6 | 标准完成 | 仅报告 |
| [ReconBoost](https://arxiv.org/html/2405.09321v1) | 2024-05-16 | 轮流更新单个模态并看最终融合行为，可以诊断联合更新时弱模态被覆盖。 2+2+2=6 | 标准完成 | 仅报告 |
| [少样本问答的合成数据](https://arxiv.org/html/2405.09335v1) | 2024-05-16 | 先选答案再造问题，以单题可回答性检验区分标注产量和训练有效性。 2+2+2=6 | 标准完成 | 仅报告 |
| [BiasKE 与 FAST](https://arxiv.org/html/2405.09341v1) | 2024-05-16 | 编辑归类偏好须同时测既有事实是否被改坏，以及跨表达测试是否保持原意。 2+2+2=6 | 标准完成 | 仅报告 |
| [PolygloToxicityPrompts](https://arxiv.org/html/2405.09373v1) | 2024-05-16 | 跨语言同主题的防护测量需配对输入，并单验评审覆盖与阈值。 2+2+2=6 | 标准完成 | 仅报告 |
| [SA-FedLoRA](https://arxiv.org/html/2405.09394v1) | 2024-05-16 | 在固定冻结底座下观察逐层 LoRA rank 何时有可削减的冗余，不能只按最终 rank 估账。 2+2+2=6 | 标准完成 | 仅报告 |
| [身份去重与评估偏差](https://arxiv.org/html/2405.09403v1) | 2024-05-16 | 训练/测试人群的实体重合能在没有逐文件相同的情况下造成评估乐观。 2+2+2=6 | 标准完成 | 仅报告 |
| [GLIPS](https://arxiv.org/html/2405.09426v1) | 2024-05-16 | 图像评估应区分集合分布和局部对应，单个合成指标仍须与人评的选择关联验证。 2+2+2=6 | 标准完成 | 仅报告 |
| [MGSER-SAM](https://arxiv.org/html/2405.09492v1) | 2024-05-16 | 持续训练的回放与当前任务的梯度方向冲突会改变 sharpness 调整的可比性。 2+2+2=6 | 标准完成 | 仅报告 |
| [BEHAVIOR Vision Suite](https://arxiv.org/html/2405.09546v1) | 2024-05-16 | 生成可控视知觉检验人口时，将场景、物体与相机因素分别变化并保真值。 2+3+2=7 | 深入完成 | 仅报告 |
| [多任务视觉特征压缩](https://arxiv.org/html/2405.09077v1) | 2024-05-16 | 同一个中间表征对不同远端头的信息价值不同，不能用单一留存分数替代多项任务回归。 2+2+2=6 | 标准完成 | 仅报告 |
| [VQ-MAE-AV](https://arxiv.org/html/2305.03568v2) | 2024-05-16 | 同族以新的固定 Query2Emo 读出重复联合损失对照，考察收益对消费者的依赖。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Tangent Attention Fine-Tuning](https://arxiv.org/html/2307.08122v3) | 2024-05-16 | 同族新增线性化 ViT 的模型类别、计时和样本分片比较。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Generative Image Dynamics](https://arxiv.org/html/2309.07906v3) | 2024-05-16 | 同族新的人评与大视频模型对照区分参考图一致、颜色漂移和运动外推。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Implicit meta-learning](https://arxiv.org/html/2310.15047v3) | 2024-05-16 | 同族用新的受控事实条件检验来源标签是否长期改变更新和记忆。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [FedKSeed](https://arxiv.org/html/2312.06353v4) | 2024-05-16 | 同族补 FedMeZO 对照、有限种子池的扰动均值及其收敛分析，原流量分账继续适用。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [多语图像生成偏差审阅](https://arxiv.org/html/2401.16092v3) | 2024-05-16 | 同族新受控明确属性提示切片检验隐式描述是否足以操作公平性指标。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [BiLLM](https://arxiv.org/html/2402.04291v2) | 2024-05-16 | 同族的新权重压缩和驻留对照区分名义位宽、所测模型内存及质量。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [3D Diffusion Policy](https://arxiv.org/html/2403.03954v4) | 2024-05-16 | 同族增加良性有杂物台架，展示对象、颜色变化时原点云策略的边界。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Chinchilla Scaling 复核](https://arxiv.org/html/2404.10102v2) | 2024-05-16 | 同族分别修正公开参数取整与重新拟合所得诊断，保剩余偏离。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MileBench](https://arxiv.org/html/2404.18532v2) | 2024-05-16 | 同状态基准的新 GPT-4o 实测，不以 API 长度声明替代多图结果。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Unified Sequence Parallelism](https://arxiv.org/html/2405.07719v3) | 2024-05-16 | 把 SP/TP 传输账从单 KV 头限定改为 GQA 的可用头分组条件。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MINDE 拆分扩散时钟和估计口径](https://arxiv.org/html/2310.09031v2) | 2024-05-16 | 加测固定模型反向时间的图文条件互信息，并用高斯可算值保估计边界。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ChatQA 增加缺答案和直接适配的对照](https://arxiv.org/html/2401.10225v3) | 2024-05-16 | 将 ChatQA 1.5 的整体表现与缺答案准确率、Stage 2 单独适配对照分开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [多类别梯度归因的输出空间比较](https://arxiv.org/html/2401.14434v2) | 2024-05-16 | 在既有二分类归因上加 one-vs-all 和拆组两种多类别对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [分类约束下编码与观测恢复的差异](https://arxiv.org/html/2405.04144v2) | 2024-05-16 | 补外生观测噪声反例及共享随机数的可达条件，分类与失真各有约束。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Adaptive proximal gradient v2](https://arxiv.org/html/2311.18431v2) | 2024-05-16 | 更新步长可选域、局部曲率门和非退化步长的证明条件。重要修订，不重复评分 | 深入完成 | 仅报告 · 凸复合优化的可证范围 |

## 4. 证据与知识整合

### [Anthropic Python SDK v0.26.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.26.0)

原 tag 页面是 05-16T15:23:02Z，PyPI 首文件 15:23:43.595468Z，即北京时间 23:23。对读 [0.25.9→0.26.0 精确三补丁](https://github.com/anthropics/anthropic-sdk-python/compare/v0.25.9...v0.26.0.patch)及 [#502](https://github.com/anthropics/anthropic-sdk-python/pull/502)，beta 增 auto/any/固定工具选择，结果内容可携图片；在 `_tools.py` 分 block 累积原始 JSON 片段，用 pydantic-core 的 partial 解析更新快照，block_stop 和 message_stop 是独立回调。该代码不是强完整 schema 验证或动作权限。早期 beta 已有工具调用；本次只是受测 SDK 静态兼容，Ch78 已明确 partial record 不授执行，直接保版本证据。

### [ERNIE 3.5 128K / Lite 工件边界](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)

当期自述「模型管理」「计费管理」「API相关」三行分别确认 3.5-128K 端点、Lite-128K-0419 INT8-PTQ 导入和 Speed-128k 计费。不能混称同一模型、同一费用或端到端长上下文能力，甚至输入与输出总 token 分配仍需按当期端点文书。版本兼容需要深审，限用户可见发布契约，不改 Books。

### [CLIP with Quality Captions](https://arxiv.org/html/2405.08911v1)

[原榜 New #22](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item22)，精确 `2405.08911v1`。§3.1/Table 2 按固定 12M 数据规模、约 0.4B seen samples 比较原 alt text、生成和混合描述，并保 DataComp 图像与 WIT 来源的区别。§3.2/Table 3 保 ViT-B/16 并按 seen samples 对比 MAE，近 2.05B seen samples 下 MAE 检测仍略占优，部分分割和深度由 DataCompDR-CLIP 占优。任务头、预训练先验、生成描述开销和图文筛选均影响部署结论。Ch23 现有配对来源与稠密读出段已分别覆盖该约束；保原有限交叉点，仅报告。

### [Neural Collapse Meets Differential Privacy](https://arxiv.org/html/2405.08920v1)

[原榜 New #24](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item24)，精确 `2405.08920v1`。§§3.1–3.2 在 layer-peeled 与近类中心的假设下分解误分类和加噪影响。§4 区分随机扰动的投影降维和偏置的归一化，§5.2/5.3 分合成和真实特征验证。理论不适用于任意域迁移，误差界也不增加隐私预算。只报告近类中心条件。

### [长上下文推理的理论峰值模型](https://arxiv.org/html/2405.08944v1)

[原榜 New #31](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item31)，精确 `2405.08944v1`。§§2.1–2.3/Fig.1 构造 50K 上下文和五轮会话、Yi-34B 200K 配置的 A100 BF16 NVLink 模型，分别估 A100 FLOP、HBM 和回到主机的搬运。§3.1 的 GQA/MHA 对比与缩小缓存的推断基于固定元素宽度、head 数与工作负载，Eq.13 的 9.8s 是理想带宽算式，后文 12s 是作者加开销的估计。按会话吞吐也别套成 token 吞吐。Ch56 已给驻留工作集和会话容量互相制约的执行边界；只报告明示算例和假设。

### [循环网络的局部扰动学习](https://arxiv.org/html/2405.08967v1)

[原榜 New #37](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item37)，精确 `2405.08967v1`。§§2.2–2.5 以每时间步的 activation／weight perturbation 构造信用信号，独立对照相关输入的去相关。§§3.1–3.2/Figs.4–5 用 Mackey–Glass 与 copy task 比误差，短合成序列中的估计稳定性不能外推到 LLM、多层梯度或更长时序。仅报告方差及任务约束。

### [基于冻结特征传输的联邦迁移](https://arxiv.org/html/2405.09014v1)

[原榜 New #58](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item58)，精确 `2405.09014v1`。正文 Figs.1–2 与训练过程明确只在共享 prefix 冻结、统一表示接口时通信一次，后续只更新中央后段。§实验 Figs.4–5 为 ImageNet→CIFAR-VGG，比较字节和训练结果而非完整网络互操作；客户端预计算、特征体量和明文表征的隐私风险另付。保通信与保密不同目标，仅报告。

### [SSFL](https://arxiv.org/html/2405.09037v1)

[原榜 New #64](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item64)，精确 `2405.09037v1`。§§4.1–4.3/Fig.1 在非 IID 客户端聚合 connection saliency，训练前固定全局 mask。§5 Tables 1–3 匹配 ResNet18 和所述稀疏率、分组比较 CIFAR10/100、TinyImageNet；实际节约依 mask 编码和网络，实现未给任意稀疏 GPU 吞吐。仅报告有限 FL 证据。

### [下游适配后的安全重对齐](https://arxiv.org/html/2405.09055v1)

[原榜 New #73](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item73)，精确 `2405.09055v1`。§§3.2–3.4 的子空间融合与 §4 的受限模型/任务评价分开，关注良性配置、受控安全评价和原能力保持。结果依赖基座、目标任务及安全数据，无法推出任意下游适配都保安全或替代权限检查；只采用防护聚合，不保绕过或攻击细节。

### [SOEDiff](https://arxiv.org/html/2405.09114v1)

[原榜 New #93](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item93)，精确 `2405.09114v1`。§4/Figs.3–5 的 cropped / resized 实例定点 teacher 输出来约束小掩码的 student，另做低秩适配。Tables 1–3 区分小对象子集、全图集和模块消融；放大 teacher 不等提高 native-resolution 生成的真实细节，扩散预算与伪对照质量仍重要。仅报告。

### [Curriculum Dataset Distillation](https://arxiv.org/html/2405.09150v1)

[原榜 New #104](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item104)，精确 `2405.09150v1`。§2.2/Fig.2 按课程选择并蒸馏，然后以得到的合成样本更新训练阶段。§§3.2–3.4/T1–T2 按每类样本量、教师架构和实际数据对照。合成集跨 CNN 有限迁移，难度依先验模型和训练计划而非样本固定属性，另计追踪和合成成本。仅报告。

### [层级情绪可控合成](https://arxiv.org/html/2405.09171v1)

[原榜 New #110](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item110)，精确 `2405.09171v1`。§§3.1–3.3/Fig.1 用原音频提取层级分布监督预测器并对强度插值。§4.3/Tables 1–3 分开人评与各层韵律变化。有限语料、受测情绪标签和声音不等情绪真实或跨语种识别，播放器清晰度和主观一致性分别判断。仅报告良性合成。

### [HumanRankEval](https://arxiv.org/html/2405.09186v1)

[原榜 New #118](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item118)，精确 `2405.09186v1`。§§3–4 以 StackExchange／StackOverflow 多答案、基座模型按字符长度归一，主要报告 Pearson 关联，并与其他基准及 Arena 比较。社区投票不是通用人偏好，数据暴露、题型与长度、建模终止符及多轮能力另检。仅报告评分接口与适用人口。

### [ALPINE](https://arxiv.org/html/2405.09220v1)

[原榜 New #132](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item132)，精确 `2405.09220v1`。精确 §3 Theorem 2 手工构成定图上一层一头的可表达解，§4 Theorem 4 才是在简化输入和更新下的学习结论。§5.4–5.6/Figs.5–6 对读 FFN 相关项、attention value 相关项和按拼接度的回退；§6 BlocksWorld 无 degree≥2 测试对，不能补高阶可达性或任意模型。这分开“能实现”“由该分布学到”和“求解器已验证”三件事。

### [Word Alignment as Preference](https://arxiv.org/html/2405.09223v1)

[原榜 New #134](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item134)，精确 `2405.09223v1`。§3/Fig.2 用同源文本多翻译的外部对齐，构造配对偏好并过滤；§4/Figs.4、6 显示来源不同与困难切片的工作点。高覆盖不保证忠实的词义与组合，低资源对齐器及参考来源可能引入偏置。只报告该训练数据构造和反测条件。

### [DabFusion](https://arxiv.org/html/2405.09266v1)

[原榜 New #147](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item147)，精确 `2405.09266v1`。§§3.1–3.3/Figs.3–4 先学习 latent flow 与遮挡，再用音频条件生成时序运动。§4/Tables 1–2 比同基架有无 beat 输入和多个固定相机切片。只采用原任务的通用艺术运动证据，不泛化到姿态、真实身份或任意音频。仅报告。

### [GrainGrasp](https://arxiv.org/html/2405.09310v1)

[原榜 New #168](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item168)，精确 `2405.09310v1`。§IV 的手指接触区域与 §V/Tables I–II 的物理模拟、能量项消融对应不同证据。保良性抓取、指定物体与手模型，模拟稳定性不能推出完整真实多步作业、可操作性或可靠性。仅报告。

### [ReconBoost](https://arxiv.org/html/2405.09321v1)

[原榜 New #173](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item173)，精确 `2405.09321v1`。§3.1–3.3/Fig.3 冻结其他模态、以协同目标更新本模态，保最新 learner，不是无限追加经典 boosting ensemble。§4 的 CREMA-D 等对照把单模态探针与融合任务分开，结论依学习器容量、训练调度和指标。仅报告有限模态争用。

### [少样本问答的合成数据](https://arxiv.org/html/2405.09335v1)

[原榜 New #179](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item179)，精确 `2405.09335v1`。§§3.1–3.2、4.2/Tables 1–3 对候选答案、问题生成和 MRQA 端任务作有限对照。模型知识、prompt 与标签过滤仍会偏移样本；质量来自特定少样本评估和生成预算，不泛化为读取任意域闭集。仅报告。

### [BiasKE 与 FAST](https://arxiv.org/html/2405.09341v1)

[原榜 New #182](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item182)，精确 `2405.09341v1`。正文 §§3–5/Figs.2–3/Tables 1–3 在可观察成对表达上分开 specificity、泛化和局部公平，有限 BERT/GPT 系列对照显示指标不同步。保群体模板与语义审阅，自动指标不代价值判断或实际安全。仅报告。

### [PolygloToxicityPrompts](https://arxiv.org/html/2405.09373v1)

[原榜 New #194](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item194)，精确 `2405.09373v1`。§§3.1–3.4、4 的翻译与原生样本、模型尺寸及对齐配方分层，对照 scorer 可见度及语言切面。只采用防护测试聚合，翻译失真、解码样本数和评审器的语言偏差不能做普遍模型安全证明，不保有害样例或规避路径。仅报告。

### [SA-FedLoRA](https://arxiv.org/html/2405.09394v1)

[原榜 New #198](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item198)，精确 `2405.09394v1`。§§3.1–3.3/Figs.1–2 区分起始共同 rank 和后续 anneal 的逐层分配，§4/Tables 1–2 的 CIFAR-10／Swin-T 等设置独立给通信收敛成本。rank 搜索、客户端同步、训练波动和适配目标均另算，无通用 LLM 增益。仅报告。

### [身份去重与评估偏差](https://arxiv.org/html/2405.09403v1)

[原榜 New #202](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item202)，精确 `2405.09403v1`。§§4–5.1/Table 2–3 分别检查图像重复、实体重合和同架构清理后再训练，由各测试库切分测差额。仅报告去重和基线人口诊断，保持原标识准确性盲区，不提供身份识别或监视落地方向。

### [GLIPS](https://arxiv.org/html/2405.09426v1)

[原榜 New #214](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item214)，精确 `2405.09426v1`。正文的全局 MMD／局部相似及 Tables II–III 在当前人评素材与生成模型上比较。局部配对与模型特征会改变排序，真人评分人口与美学判定不能外推到文字遵从、几何或所有生成数据。仅报告口径。

### [MGSER-SAM](https://arxiv.org/html/2405.09492v1)

[原榜 New #235](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item235)，精确 `2405.09492v1`。正文方法将 replay 约束与 SAM 两次更新的目标分开，§实验 Table II/Fig.2 绑定相同预算下的图像 class/domain/task-incremental 参数。额外前后向和记忆费用以及固定任务边界须计入，小模型图像结果不授 LLM 遗忘保证。仅报告。

### [BEHAVIOR Vision Suite](https://arxiv.org/html/2405.09546v1)

[原榜 New #252](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item252)，精确 `2405.09546v1`。§§3.1–3.2 与 §4.1/Table 2 给可变背景、放置、状态和视角，§§4.2–4.3/Tables 3–5 分有意扰动、分类/检测等静态任务与部分真实集合。实际相关性低及合成偏差仍存在，现有 Ch26 区分可参数化仿真观测与原始真环境验收，此处仅保静态场景分布；不能据此推实际动作或普遍替代数据采集。只报告可控评价接口及本证据。

### [多任务视觉特征压缩](https://arxiv.org/html/2405.09077v1)

[原榜 Cross #266](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item266)，精确 `2405.09077v1`。同一 ID 的 [findable DOI](https://api.datacite.org/dois/10.48550/arXiv.2405.09077) 登记在 05-16T01:27:00Z，v1 05-15T04:02:56Z 早于当期周三 14:00 EDT 截点；最早规则界 05-16T00:00Z 至登记均落北京时间 05-16。 §§3.1–3.2/Figs.1–4 用任务输出与中间块间 MI proxy 排序，§4 Figs.5–7 分 hard 移除和 soft 按文件大小比较三种输出。MI 估计误差、所选任务头、码率度量和传输链路均影响结论；只报告受控 split inference 对照。

### [VQ-MAE-AV](https://arxiv.org/html/2305.03568v2)

[原榜 Replacement #317](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item317)，精确 `2305.03568v2`。对读 [前版 2305.03568v1](https://arxiv.org/html/2305.03568v1)。v1 已在 Joint-Encoder/Decoder 与原读出用三个损失条件对照，token 尺寸和音画融合均非新。v2 §4.4.3/Table 4 的基线明确 SAF-SAF 和 Query2Emo，同一配置里生成损失 84.3、叠对比损失 84.8、纯对比 75.2；v1 生成 81.5、叠对比 82.8。可保持原各自 RAVDESS 口径，不能把不同读出/实验配置之间的数值差独立归因给某个训练损失，更无情绪真实性保证。只报告新增的一组受控设定。

### [Tangent Attention Fine-Tuning](https://arxiv.org/html/2307.08122v3)

[原榜 Replacement #331](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item331)，精确 `2307.08122v3`。对读 [前版 2307.08122v2](https://arxiv.org/html/2307.08122v2)。v2 已给切线注意力和独立参数增量的组合。v3 附录 Tables 7–11 把线性化 ResNet 与 ViT、不同初始化和样本分片，及 batch 1 前后向计时分开；一次组合的推理仍有切线计算，局部分片再训练也不构成任意数据遗忘或隐私认证。Ch30 已分开融合数学与端到端训练成本，保本版条件，仅报告。

### [Generative Image Dynamics](https://arxiv.org/html/2309.07906v3)

[原榜 Replacement #346](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item346)，精确 `2309.07906v3`。对读 [前版 2309.07906v2](https://arxiv.org/html/2309.07906v2)。v2 已有频率体和分频协同去噪、VAE 误差及频带消融；v3 §7.4/Fig.7 新增 AnimateDiff/ModelScope/Gen-2 对手的人评与例图，限先有静帧、原样本和配置。§8 明示低频模型对非周期或高频运动、薄物体和新可见区域会失败。只报告有限的评价差额，不重复采用旧模型主张。

### [Implicit meta-learning](https://arxiv.org/html/2310.15047v3)

[原榜 Replacement #358](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item358)，精确 `2310.15047v3`。对读 [前版 2310.15047v2](https://arxiv.org/html/2310.15047v2)。v2 已有训练标签与定义一致性的主结构。v3 后附 §§E–G/Figs.19–25 加入多种子条件、不同变量-实体对数量与梯度关系；某些梯度距离无效甚至反向，文中区分了梯度范数放大与方向。合成标签、容纳量和观察的输出属性限制，不认为模型天然会判真实来源。仅报告反证。

### [FedKSeed](https://arxiv.org/html/2312.06353v4)

[原榜 Replacement #369](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item369)，精确 `2312.06353v4`。对读 [前版 2312.06353v3](https://arxiv.org/html/2312.06353v3)。v3 已有随机种子＋标量编码、本地重放和与 FedZO 路径比较。v4 §4.1/Figs.4–5 与附录 E 加 FedMeZO 与有限池扰动均值的对照及证明。固定已采样种子池后重复抽取的条件分布与重新抽池不同，不把边缘上的正态同分布当全局独立。现 v4 §5/Figs.7–10 和 App. I 的同口径流量与主要端侧开销在 v3 Figs.5–8 和 App. G 已有。不能把单种子编码大小等同实际总链路，也不由种子随机性推出隐私；保原两个模型、客户端分布和任务。只报告版本新增测量及分析。

### [多语图像生成偏差审阅](https://arxiv.org/html/2401.16092v3)

[原榜 Replacement #386](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item386)，精确 `2401.16092v3`。对读 [前版 2401.16092v2](https://arxiv.org/html/2401.16092v2)。v2 已有直接／间接描述比较与个别明确性别例。v3 §结果/Fig.8 和附录 Fig.11 进一步把明确女性标识与职业中性或间接词对照到多个语言，不把提示改写等同模型分布矫正。保持词义、候选模型、评审分类器和抽样限制。只报告审计聚合，不沿人群断言部署结果。

### [BiLLM](https://arxiv.org/html/2402.04291v2)

[原榜 Replacement #395](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item395)，精确 `2402.04291v2`。对读 [前版 2402.04291v1](https://arxiv.org/html/2402.04291v1)。v1 已给 salient 权重量化与困惑度；v2 Tables 5–7 新增不同模型的权重大小和与 2-bit GPTQ 的内存对读。权重接近十倍压缩只按作者表口径，不能推出相同倍率峰值显存或 decode 吞吐；基线工作量、色散编码和硬件量另验。仅报告新增资源证据。

### [3D Diffusion Policy](https://arxiv.org/html/2403.03954v4)

[原榜 Replacement #407](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item407)，精确 `2403.03954v4`。对读 [前版 2403.03954v3](https://arxiv.org/html/2403.03954v3)。v3 已有 Simple DP3 加速、短/长动作 horizon、72 个仿真任务和若干实物对照。v4 Table XIII 新加 cluttered scenes：训练色多次试验，域外颜色及对象仅单次。原主体、相机、桌面物体域和测试人口保留，不能支持任意杂乱场景或安全保证。只报告新的受控台架。

### [Chinchilla Scaling 复核](https://arxiv.org/html/2404.10102v2)

[原榜 Replacement #422](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item422)，精确 `2404.10102v2`。对读 [前版 2404.10102v1](https://arxiv.org/html/2404.10102v1)。v1 已复建样点、排除明显异常及 bootstrap 比例区间。v2 §§2–4/Fig.4/Table 2 用未取整的 Hoffmann 参数重新计算残差和 log-likelihood，纠正原“所有点同侧”印象，保留拟合与停止条件的不同及参数不确定性。作者 digitization、Huber 规格与预算假定不支持所有规模的固定数据参数比。Ch28 与 Ch7 已区分训练数据量、优化拟合与预算推断；仅报告本次纠错。

### [MileBench](https://arxiv.org/html/2404.18532v2)

[原榜 Replacement #428](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item428)，精确 `2404.18532v2`。对读 [前版 2404.18532v1](https://arxiv.org/html/2404.18532v1)。v1 先有真实多图和长上下文诊断协议；v2 §4/Tables 2–4 和附录模型版本补 GPT-4o 2024-05-13 在指定用例上的对照。模型快照日期、诊断和真实评测分母、不同图组和可能 API 截断需绑定。保条件化新模型比较，不授公开服务时钟、单图部署或跨版本通用排序。

### [Unified Sequence Parallelism](https://arxiv.org/html/2405.07719v3)

[原榜 Replacement #459](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item459)，精确 `2405.07719v3`。对读 [前版 2405.07719v2](https://arxiv.org/html/2405.07719v2)。v2/v3 Tip 4 明确由 MQA 改为 GQA，其条件是通信中可按实际 KV 头压缩或交换，而不能从牌面分片度推 GPU 端总搬运减少。Tables 3–7 与 Fig.5 的节点、工作负载和 FLOPS 对照大体已在 v2，比较作为照读背景，未把已有数字当修订增量。Ch36 已写出超过 KV 头数时的复制与配账，此处仅报告语义纠正。

### [MINDE 拆分扩散时钟和估计口径](https://arxiv.org/html/2310.09031v2)

[原榜 Replacement #357](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item357)，精确 `2310.09031v2`。对读 [前版 2310.09031v1](https://arxiv.org/html/2310.09031v1)。v1 §5.1 已有合成估计对照。v2 附录 E/Figs.9–10 用指定 Stable Diffusion 测图文条件互信息随反向时间的变化，并在同一模型用分时换文本作定性对照。附录 F/Fig.11 另给三变量高斯条件的可算真值与估计结果。换词观察与统计代理都只校验给定设置，不能据少量例子定通用的时间阈值或实际加速。 仅报告。

### [ChatQA 增加缺答案和直接适配的对照](https://arxiv.org/html/2401.10225v3)

[原榜 Replacement #381](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item381)，精确 `2401.10225v3`。对读 [前版 2401.10225v2](https://arxiv.org/html/2401.10225v2)。v2 已有缺答案任务，ChatQA 1.5 的[作者工件历史](https://huggingface.co/nvidia/Llama3-ChatQA-1.5-8B/commits/main)早在 04-28～29 已有提交，五月初已有可见发布，不重复模型角色。v3 §6.5/Table 8 及 App.H/Tables 12–13 给 1.5 的答得出／答不出与完整汇总，直接给 Llama3-Instruct 做第二阶段与作者两阶段路线各自量测。平均分高并不能保证缺答案识别；不同模型、训练过程和取回条件未控制时，不采用 headline 百分比作为独立因果效果。 仅报告。

### [多类别梯度归因的输出空间比较](https://arxiv.org/html/2401.14434v2)

[原榜 Replacement #384](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item384)，精确 `2401.14434v2`。对读 [前版 2401.14434v1](https://arxiv.org/html/2401.14434v1)。v1 梯度归因的主体限二分类。v2 §§4.4、6.5–6.6/Fig.7 在同 VGG16 以 Integrated Gradients 对比 one-vs-all 与把输出空间分半，展示 CIFAR-10 四类样例。显著区域变小只表明归因输出形态不同，不能单独认证分类依据或解释忠实。 仅报告。

### [分类约束下编码与观测恢复的差异](https://arxiv.org/html/2405.04144v2)

[原榜 Replacement #439](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item439)，精确 `2405.04144v2`。对读 [前版 2405.04144v1](https://arxiv.org/html/2405.04144v1)。v1 已定义码率、失真、感知、分类取舍。v2 §III-C/Figs.4–5 用受控例子区分可设计的编码器与从已有外生噪声的观测恢复。App.F/Theorems 6–7 的操作可达性以共享随机数和原约束为前提。MNIST Figs.13–14 是作者测试口径的码率/指标比较，不推出通用恢复质量或产品压缩率。 仅报告。

### [Adaptive proximal gradient v2](https://arxiv.org/html/2311.18431v2)

[原榜 Replacement #486](https://web.archive.org/web/20240516040333id_/https://arxiv.org/list/cs/new#item486)，精确 `2311.18431v2`。对读[原 v1](https://arxiv.org/html/2311.18431v1)和 v2 Algorithm 2.1 的 2.1.4–2.1.5。旧三个时变参数改为 `q`、`ξ` 两个后，允许增长的判据由 `γ·c ≥ 1` 变为 `γ·ℓ ≥ 1`，新分母区分两种局部曲率。只改写平方项的代数形式与这个判据更新分开。定理和附录证明仍限定凸复合、局部光滑、有最小元及正的阈值下界。证据关乎允许步长和不退化的条件，不推广到任意非凸模型、浮点训练或任意学习率策略。

## 5. 缺口与下一步

以下来源外部缺口为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。具名原件或具日公开目录送达后只定点重开对应项。

- 腾讯混元整组和已识别同身份维持用户停点。明示恢复授权或提供允许处理的精确原件时才定点重开。
- [Google Research](https://research.google/blog/protecting-users-with-differentially-private-synthetic-training-data/) 的 DP 合成文章只具无时区 May 16 日标，首个可读回放 UTC 05-17T09:01Z，缺足以确定北京时间自然日的原作者日标时区、同期公开事件或更早回放。Google Research / Meta FAIR / 智谱 / Moonshot / Seed / 百度 Blog / MiniMax 均仅已查明表中范围；缺当期可读且能证明实际发布日期的原站日目录和本体。Seed 可由 2024 源 API 实际补齐未返回记录。
- [DeepSeek-V2-Lite](https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite/commits/main) 的两仓上传和卡片对象先于可独立核实的公开活动。工作树对象日期本身不发放 public 资格。有 05-16 已可读且能绑定精确 tree 的公开回放、原作者公告或平台发布日志时才重开本窗。北京时间 05-17 的可读证据已定点交接下一日报。

当前无未完成的本窗可执行工作。

## 6. 复核

复核者：`/root/week_acceptance`（日稿及 Ch79 非作者）；`/root` 独立执行首批准入校准，以及 Ch79 实际写入前后核验。

结论：通过

- 独立按北京时间 2024-05-16 核对 14 个日源及 MLSys 触发项。复算两份目标 Thursday 三栏、前后日期正控与 504 个榜单独立身份，核对 arXiv 40 项加后补 R486 的原位置、版本、§3–§4 配对和文章范围。Cross #266 另由公告最早界和精确 DOI 登记在同一北京时间日校正。Meta、DeepSeek Lite 和 Google DP 技术页的版本或公开时点分账，未用外部保留补覆盖。
- 逐项复核最终 43 项（22 深入、21 标准），含 16 个重要修订。回读 Anthropic 增量输入和类型边界、ERNIE 三类服务条件、N22/31/132/173/194/214/252 的实测、对照与限制。读 arXiv exact 原件及其前版的修订。补入和回读 R357、R381、R384、R439、R486；收窄 R369 的版本增量。没有把模型首发、理论界、名义字节、评审代理、公开物料和同工作点性能混用。
- 代表性排除检了可读的 N77 旧正文复述、N131 缩尺迁移、N90 台架有限、N157 医域限界，N6/N7/N229/R338 只查可接受的主题范围，R388 v1 附录已含相同扩面；另抽核 R342/R406/R442/R449/R458/R462/R476/R481/R502 的具体变更。范围外宽榜和不可见文献未逐篇全文复审，停止路径未重开。补查的两侧板、版本与机构原件记录见相邻来源。
- 对照 Ch79 的实际 ALPINE 落盘、相邻解释与现有 source marker。精确 v1 §§3–6 支持单层可表达构造、受训机制和未见组合误差分别入章；根记录的写前和写后通过可复核，索引对象仍为 `3b5c78db26a1c3876a54e2efa57926af0c574392`。其余仅报告的理由在各证据段，未发现另一处需要改动的长期机制。
- V3、43 个候选配对和 41 个原榜位置、本地相对链接与锚点、日期及窗口回归和 Git 工作树／暂存区的空白检查通过。§5 的精确材料保留在原作用范围，可得后仅重开对应项。
