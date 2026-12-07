# Daily Research — 2024-09-26

**规范：** V3
**窗口：** 2024-09-25 ～ 2024-09-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:42:15+08:00

## 1. 结论

北京时间 09-25 的 08:03Z 原榜有 481 New、75 Cross、254 Replacement。晚镜将两个临床条目由 New 改列 Cross，810 个身份不变。按项目主题归并后审阅 58 个家族，其中 15 个是重要修订。40 个深入完成，17 个标准完成，1 个局部判断关闭。1 项整合进 Ch45，2 项已有具体章节承接，55 项只留报告。

检索段预先生成 KV 的关键条件是模型按同一段内 mask 微调和消费。已把直接换 mask 的退步及预载 TTFT 的使用条件补进 Ch45。端侧微调区分两种前向并行，芯粒仿真分开静态权重与热 KV 的位置，同步语音模型进一步把双轨时间和输出交付分开。CogVideo #358 的双帧补边已修路径仍存在高相似裁切边界。窗口内没有确证 Llama 3.2 正式公示，该发布和工具原件落下一窗口。外部目录缺口和终审待办见 §5–6。
## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[当期 News 回放](https://web.archive.org/web/20240924232352id_/https://openai.com/news/)、[官方 Feed](https://openai.com/news/rss.xml)、[SDK 1.48.0](https://github.com/openai/openai-python/releases/tag/v1.48.0)及首包时间。 | 受阻 | SDK 原变更已读，历史 Research 全日原目录未恢复。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[近邻原新闻](https://web.archive.org/web/20240923001116id_/https://www.anthropic.com/news)、[API 变更](https://platform.claude.com/docs/en/release-notes/overview)与 [SDK 历史](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 近邻新闻截至 Contextual Retrieval，目标近邻回放限流，缺同日完整研究目录。 |
| SRC-GOOGLE-AI | [DeepMind Publications 页 4](https://deepmind.google/research/publications/page/4/)、[Blog 页 9](https://deepmind.google/blog/page/9/)、[Google Research 年档](https://research.google/pubs/?category=2024)、Gemini 002 及 AlphaChip 具名时间。 | 受阻 | Gemini 具名发布此前已出现。AlphaChip 现 DeepMind 日期页为 09-26；同期日级 Google Research 列表未恢复。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[Blog 页 9–10](https://ai.meta.com/blog/?page=10)、[工程月档](https://engineering.fb.com/2024/09/)、Llama 3.2 当期软件 PR 与发布伙伴记录。 | 受阻 | 具名 Llama 3.2 首条已证公示在窗后，工件预置分开；FAIR 完整日级目录未恢复。 |
| SRC-QWEN | [博客第 6 页](https://qwenlm.github.io/page/6/)、[Qwen2.5 当期仓](https://github.com/QwenLM/Qwen3/commits/main/?since=2024-09-24&until=2024-09-26)与 [VL 历史](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-09-24&until=2024-09-26)，定点读 function call、量化调整。 | 已检查 | 本日所见是既有接口及量化文档，主干无新机理。 |
| SRC-DEEPSEEK | [官方 V2.5](https://www.deepseek.com/en/news/deepseek-v2-5/)、[API 历史](https://api-docs.deepseek.com/updates/)、[V2 主干](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-09-24&until=2024-09-26)与 [#91](https://github.com/deepseek-ai/DeepSeek-V2/pull/91)。 | 已检查 | README 接入说明与原 SGLang 能力分开，未见独立模型或运行时新增。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[API 变更](https://platform.kimi.com/blog/posts/changelog)的 08-28、09-30 邻段及[组织](https://github.com/MoonshotAI)。 | 受阻 | API 未列本日，不覆盖其它产品和历史研究目录。 |
| SRC-TENCENT-HUNYUAN | 延续整源停止，未访问源与已知同身份材料。 | 受阻 | 用户明确恢复且原件可访问后复核。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[变更说明](https://docs.z.ai/release-notes/new-released)、[GLM4 主干](https://github.com/zai-org/GLM-4/commits/main/?since=2024-09-24&until=2024-09-26)与 [CogVideo #358](https://github.com/zai-org/CogVideo/pull/358)公开差分。 | 受阻 | Research 旧目录缺失。CogVideo 同族窄修有确定公开事件，实际运行不由源码推断。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[研究博客](https://seed.bytedance.com/en/research)、[GitHub](https://github.com/ByteDance-Seed)，实际 2024 分两类型拉至游标停止。 | 受阻 | 可见 47/52 论文、2/31 博客。本窗未在已返回记录中出现。 |
| SRC-BAIDU-ERNIE | [旧技术入口](https://ernie.baidu.com/blog/zh/)、[千帆 2024 年 9 月记录](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)、[ERNIE 主干](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-09-24&until=2024-09-26)。 | 受阻 | 千帆当年九月只列 09-24 及 09-06；技术博客同日原目录缺失。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[组织](https://github.com/XiaomiMiMo)、[首篇技术原稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | MiMo 正式工件始于 2025。N421 角色视频 MIMO 是不同来源家族。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文主页](https://www.minimaxi.com/blog)、[Agent 技术页](https://agent.minimax.io/docs/techblog)、GitHub 及两个语种新闻末页。 | 受阻 | 英文、中文早界分别 2025-02-09Z、2024-10-23Z，不能覆盖目标日。 |
| SRC-ARXIV | [原榜早镜](https://web.archive.org/web/20240925033206id_/https://arxiv.org/list/cs/new)、[8 时镜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new)、[14 时镜](https://web.archive.org/web/20240925140302id_/https://arxiv.org/list/cs/new)与目标 DataCite。按项目主题命中及独立版本。 | 已检查 | 早两镜 481 New、75 Cross、254 Replacement，晚镜 479/77/254，两个临床身份换分类；三个镜的 810 个身份相同。1,008 条独立注册里 422 涉主题分类，421 在 cs 榜，独立核的 1 条属范围外。 |
| 补检：[HF Daily Papers](https://huggingface.co/api/daily_papers?date=2024-09-25) | 18 条推荐和具名作者工件，只作查漏。 | 已检查 | 推荐日和提交字段不当作首公开日，按原榜和版本附证。 |

[来源范围、确切停止和排除](../_sources/daily-20240926/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Sorbet 将两个归一化热点改成移位近似](https://arxiv.org/html/2409.15298v1) | 2024-09-25 | Sorbet 将两个归一化热点改成移位近似。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：BERT 派生脉冲模型的有限资源边界 |
| [加入被支配人选会改变模型给已有选项的排序](https://arxiv.org/html/2409.15299v1) | 2024-09-25 | 加入被支配人选会改变模型给已有选项的排序。 2 + 1 + 2 = 5 | 深入完成 | 仅报告：模拟筛选的顺序与评价边界 |
| [用同一问卷的因子结构检验人类心理量尺能否迁移](https://arxiv.org/html/2409.15324v1) | 2024-09-25 | 用同一问卷的因子结构检验人类心理量尺能否迁移。 2 + 1 + 2 = 5 | 深入完成 | 仅报告：固定量表与三种模型 |
| [Block-Attention 让段内 KV 在同 mask 合同下独立生成](https://arxiv.org/html/2409.15355v1) | 2024-09-25 | 微调和部署同段 mask 才能沿用各段独立状态。 3 + 2 + 2 = 7 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#非-prefix-复用先修位置再核上下文依赖) |
| [可观察程序轨迹区分步骤错误与步骤间拷贝错误](https://arxiv.org/html/2409.15359v1) | 2024-09-25 | 可观察程序轨迹区分步骤错误与步骤间拷贝错误。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：既有可验证步骤外的一组 BBH 反证 |
| [Reward-Robust RLHF 同时约束常规回报与奖励模型的低端](https://arxiv.org/html/2409.15360v1) | 2024-09-25 | Reward-Robust RLHF 同时约束常规回报与奖励模型的低端。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：奖励约束和不确定集合各自需验证 |
| [同一底座的普通微调后需重验 guard 与过拒绝](https://arxiv.org/html/2409.15361v1) | 2024-09-25 | 同一底座的普通微调后需重验 guard 与过拒绝。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：防护量尺及受测任务人口 |
| [Bone 按原权重块施加共享仿射残差](https://arxiv.org/html/2409.15371v1) | 2024-09-25 | Bone 按原权重块施加共享仿射残差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：与独立低秩加法并排的局部 PEFT |
| [Jagged Flash Attention 用实际序列边界做融合计算](https://arxiv.org/html/2409.15373v1) | 2024-09-25 | Jagged Flash Attention 用实际序列边界做融合计算。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：受测推荐负载的可迁移内核条件 |
| [ControlMath 以方程约束选择合成题、分数随配比变化](https://arxiv.org/html/2409.15376v1) | 2024-09-25 | ControlMath 以方程约束选择合成题、分数随配比变化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：可检查构造与课程分布 |
| [PartPrompt 在层级解析树上选择保留的原 token](https://arxiv.org/html/2409.15395v1) | 2024-09-25 | PartPrompt 在层级解析树上选择保留的原 token。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：解析质量、构树成本和长输入约束 |
| [Tag Map 用可读类名支撑大词表空间定位](https://arxiv.org/html/2409.15451v1) | 2024-09-25 | Tag Map 用可读类名支撑大词表空间定位。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测室内语义地图与定位 |
| [CUTE 将 token 拼写识别和真实字符操作拆开测](https://arxiv.org/html/2409.15452v1) | 2024-09-25 | CUTE 将 token 拼写识别和真实字符操作拆开测。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：分词器、多语言和题型依赖 |
| [例示形成的答题规则可能压过被改变的条件](https://arxiv.org/html/2409.15454v1) | 2024-09-25 | 例示形成的答题规则可能压过被改变的条件。 2 + 1 + 2 = 5 | 深入完成 | 仅报告：受控 ICL 反例 |
| [Eagle 分开全局和局部 ELO 的路由判断](https://arxiv.org/html/2409.15518v1) | 2024-09-25 | Eagle 分开全局和局部 ELO 的路由判断。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：配对偏好与模型选择约束 |
| [P-RGE 把零阶外层估计和成对 forward 的内层并行拆开](https://arxiv.org/html/2409.15520v1) | 2024-09-25 | 旧推理引擎只需算 forward，更新所有权仍留 optimizer。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#不保留反向图时更新仍须可复算) |
| [SEAL 分别评工具检索、响应代理及最终作答](https://arxiv.org/html/2409.15523v1) | 2024-09-25 | SEAL 分别评工具检索、响应代理及最终作答。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：只用可授权的普通工具模拟评估 |
| [扩散步区间分别选裁剪后的子网络宽度](https://arxiv.org/html/2409.15557v1) | 2024-09-25 | 扩散步区间分别选裁剪后的子网络宽度。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练和 FLOP 预算受配置约束 |
| [GEM-RAG 用可回答的问题形成检索图与多层摘要入口](https://arxiv.org/html/2409.15566v1) | 2024-09-25 | GEM-RAG 用可回答的问题形成检索图与多层摘要入口。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部图检索选择 |
| [同步语音模型保留双轨时间，轮次可重叠](https://arxiv.org/html/2409.15594v1) | 2024-09-25 | 将听与说的 token 绑定到同一时钟格。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [Ch23 双工多模态身份](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#streaming-multimodal-identity-不止是-token-type) |
| [Synatra 将间接任务说明转作可检查的轨迹监督](https://arxiv.org/html/2409.15637v1) | 2024-09-25 | Synatra 将间接任务说明转作可检查的轨迹监督。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：限定公开基准、离线数据与普通 UI 任务 |
| [Cambricon-LLM 把权重读和部分 GeMV 搬进 NAND die](https://arxiv.org/html/2409.15654v1) | 2024-09-25 | Cambricon-LLM 把权重读和部分 GeMV 搬进 NAND die。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：芯粒模拟配置与数据搬运边界 |
| [多模态 prompt tuning 调整输入侧和语言侧的适配位置](https://arxiv.org/html/2409.15657v1) | 2024-09-25 | 多模态 prompt tuning 调整输入侧和语言侧的适配位置。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测冻结组件与定位消融 |
| [FlexRAG 将可保留的原上下文与可压缩表示区别分配](https://arxiv.org/html/2409.15699v1) | 2024-09-25 | FlexRAG 将可保留的原上下文与可压缩表示区别分配。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：动态压缩的质量与开销 |
| [文本嵌入器把示例信号放到实际表示生产](https://arxiv.org/html/2409.15700v1) | 2024-09-25 | 文本嵌入器把示例信号放到实际表示生产。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限检索分布及任务示例预算 |
| [TFG 将不用重新训练的 diffusion guidance 拆成搜索维度](https://arxiv.org/html/2409.15761v1) | 2024-09-25 | TFG 将不用重新训练的 diffusion guidance 拆成搜索维度。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：视觉/音频条件有效性与 fidelity 取舍 |
| [同类小语言模型的占显存和延迟要分别量](https://arxiv.org/html/2409.15790v1) | 2024-09-25 | 同类小语言模型的占显存和延迟要分别量。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：受测设备、量化与任务 |
| [3D-JEPA 改点云预训练的块预测目标而非重建每点](https://arxiv.org/html/2409.15803v1) | 2024-09-25 | 3D-JEPA 改点云预训练的块预测目标而非重建每点。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：点云自监督受测空间 |
| [同时语音翻译对不同模块的冲突梯度各自判别](https://arxiv.org/html/2409.15911v1) | 2024-09-25 | 同时语音翻译对不同模块的冲突梯度各自判别。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测同时翻译层与排程 |
| [噪声奖励下为视觉进展加分会误计状态](https://arxiv.org/html/2409.15922v1) | 2024-09-25 | 噪声奖励下为视觉进展加分会误计状态。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：普通游戏/导航评测的奖励代理局限 |
| [ALMITA 将普通 API 意图拆成可核的对话步骤和预期调用](https://arxiv.org/html/2409.15934v1) | 2024-09-25 | ALMITA 将普通 API 意图拆成可核的对话步骤和预期调用。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成测试的 verifier 依赖 |
| [多视角先筛目标配置，再交目标条件策略](https://arxiv.org/html/2409.16024v1) | 2024-09-25 | 多视角先筛目标配置，再交目标条件策略。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真中的条件接口 |
| [Time-MoE 按预测 horizon 与激活量分开比较](https://arxiv.org/html/2409.16040v1) | 2024-09-25 | Time-MoE 按预测 horizon 与激活量分开比较。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：领域时间序列的泛化与等算力对照 |
| [稀有成功的估计要校对分道里程碑及专家接管](https://arxiv.org/html/2409.16125v1) | 2024-09-25 | 稀有成功的估计要校对分道里程碑及专家接管。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：概率估计及选择偏差 |
| [角色视频分层编码人物、遮挡与场景后合成](https://arxiv.org/html/2409.16160v1) | 2024-09-25 | 角色视频分层编码人物、遮挡与场景后合成。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频人物控制的表示证据 |
| [LoRA-LEGO 匹配 rank-one 更新单元后合并](https://arxiv.org/html/2409.16167v1) | 2024-09-25 | LoRA-LEGO 匹配 rank-one 更新单元后合并。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：有意降低干扰的比较和重建边界 |
| [HelloBench 分开长输入能力和持续长输出质量](https://arxiv.org/html/2409.16191v1) | 2024-09-25 | HelloBench 分开长输入能力和持续长输出质量。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：长度、质量和评委拟合的分账 |
| [MaskBit 让图像 token 的位结构直接参与预测](https://arxiv.org/html/2409.16211v1) | 2024-09-25 | MaskBit 让图像 token 的位结构直接参与预测。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测离散图像生成与 tokenizer |
| [旧类特征可分但新旧类 logit 尺度错配](https://arxiv.org/html/2409.16223v1) | 2024-09-25 | 旧类特征可分但新旧类 logit 尺度错配。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：保留分类层反证，未外推生成 |
| [按合成图像子区域补监督可改变蒸馏样本利用率](https://arxiv.org/html/2409.16239v1) | 2024-09-25 | 按合成图像子区域补监督可改变蒸馏样本利用率。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：蒸馏分类与训练费用 |
| [GFC 用因子图组合并行约束和技能动作而非仅线性技能链](https://arxiv.org/html/2409.16275v1) | 2024-09-25 | GFC 用因子图组合并行约束和技能动作而非仅线性技能链。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：限定普通操作台架和约束 |
| [Gen2Act 将生成视频作为闭环控制的中间条件](https://arxiv.org/html/2409.16283v1) | 2024-09-25 | Gen2Act 将生成视频作为闭环控制的中间条件。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：视频假设需经真实观测与低层策略核对 |
| [GUARD 增加约束严格度与普通仿真目标的对照](https://arxiv.org/html/2305.13681v4) | 2024-09-25 | GUARD 增加约束严格度与普通仿真目标的对照。 重要修订，不重复评分 | 深入完成 | 仅报告：仿真成本和奖励分别验 |
| [Mixture of Tokens 在同专家规模内试连续混合向稀疏路由过渡](https://arxiv.org/html/2310.15961v2) | 2024-09-25 | Mixture of Tokens 在同专家规模内试连续混合向稀疏路由过渡。 重要修订，不重复评分 | 深入完成 | 仅报告：训练可复用初始化与推理请求隔离条件 |
| [扩散特征组合补单样本前向次数与时间](https://arxiv.org/html/2311.17921v3) | 2024-09-25 | 扩散特征组合补单样本前向次数与时间。 重要修订，不重复评分 | 深入完成 | 仅报告：条件、骨干与推理资源界限 |
| [Apparate 为生成模型加入早返回与全路径核对的实证](https://arxiv.org/html/2312.05385v2) | 2024-09-25 | Apparate 为生成模型加入早返回与全路径核对的实证。 重要修订，不重复评分 | 深入完成 | 仅报告：带质量预算的受测 early-exit 版本 |
| [DreamDrone 分拆 DDPM forward 与高通成分复用的作用](https://arxiv.org/html/2312.08746v3) | 2024-09-25 | DreamDrone 分拆 DDPM forward 与高通成分复用的作用。 重要修订，不重复评分 | 深入完成 | 仅报告：场景、相机与视图一致性的特定对照 |
| [SceneVerse 加入不同 3D 骨干和对齐目标拆分](https://arxiv.org/html/2401.09340v3) | 2024-09-25 | SceneVerse 加入不同 3D 骨干和对齐目标拆分。 重要修订，不重复评分 | 深入完成 | 仅报告：受测 3D 文本配对和输出标签 |
| [BlockLLM 分开测共享固定块和频繁换块的输出误差](https://arxiv.org/html/2404.18322v2) | 2024-09-25 | BlockLLM 分开测共享固定块和频繁换块的输出误差。 重要修订，不重复评分 | 深入完成 | 仅报告：构件等价与在线选择各自验收 |
| [Quest 补齐离线构索引的资源账](https://arxiv.org/html/2405.19846v4) | 2024-09-25 | Quest 补齐离线构索引的资源账。 重要修订，不重复评分 | 深入完成 | 仅报告：数据合成的实际预算与受测设置 |
| [MINERS 验证文本对照检索具有方向差异](https://arxiv.org/html/2406.07424v3) | 2024-09-25 | MINERS 验证文本对照检索具有方向差异。 重要修订，不重复评分 | 深入完成 | 仅报告：受测语言对和 F1@1 |
| [过程级 Agent 监督补相同普通任务的训练时间](https://arxiv.org/html/2406.11176v2) | 2024-09-25 | 过程级 Agent 监督补相同普通任务的训练时间。 重要修订，不重复评分 | 深入完成 | 仅报告：WebShop 三轮迭代的代价 |
| [拒答评价把正确选项所在位置与 few-shot 条件分开](https://arxiv.org/html/2407.16221v2) | 2024-09-25 | 拒答评价把正确选项所在位置与 few-shot 条件分开。 重要修订，不重复评分 | 深入完成 | 仅报告：可答与不可答的混淆矩阵 |
| [KAG 补足图谱索引、推理检索组件的消融](https://arxiv.org/html/2409.13731v2) | 2024-09-25 | KAG 补足图谱索引、推理检索组件的消融。 重要修订，不重复评分 | 深入完成 | 仅报告：通用多跳切片的预算与召回分账 |
| [OmniBench 增加声学种类与推理任务的细分统计](https://arxiv.org/html/2409.15272v2) | 2024-09-25 | OmniBench 增加声学种类与推理任务的细分统计。 重要修订，不重复评分 | 深入完成 | 仅报告：分层诊断及代理条件 |
| [小波域语音模型新增多说话者的信号质量与速度分账](https://arxiv.org/html/2402.10642v2) | 2024-09-25 | 小波域语音模型新增多说话者的信号质量与速度分账。 重要修订，不重复评分 | 深入完成 | 仅报告：原 VCTK 的动态适配边界 |
| [CogVideoX RIFE 修复双帧补边但高相似裁切仍有边界错误](https://github.com/zai-org/CogVideo/pull/358) | 2024-09-25 | CogVideoX RIFE 修复双帧补边但高相似裁切仍有边界错误。 重要修订，不重复评分 | 深入完成 | 仅报告：版本静态反证，形状与恢复仍须配对验 |
| [OpenAI Python 将首次重试计数头和调用者显式设置分开](https://github.com/openai/openai-python/releases/tag/v1.48.0) | 2024-09-25 | OpenAI Python 将首次重试计数头和调用者显式设置分开。 1 + 1 + 1 = 3 | 已关闭 | 仅报告：小范围 Python SDK 兼容性 |

## 4. 证据与知识整合

### [Sorbet 将两个归一化热点改成移位近似](https://arxiv.org/html/2409.15298v1)

原 v1 模型和 Tables 2–5 将 PTsoftmax / BSPN、二值权重与蒸馏分别验在 GLUE。移位替代算子需要验证剪裁与精度，耗能比较按算子与假设计算，不表示通用 GPU 或所有端侧整机收益。 [New #12 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item12)

### [加入被支配人选会改变模型给已有选项的排序](https://arxiv.org/html/2409.15299v1)

§§3–4 的反事实固定主要候选，改变低质量附加项、排列和角色提示。不同职责、两代 GPT 与 decoy 属性造成变化；这是一组配对式选择反证，不能从合成招聘推出人类心理机制或实际用工结果。 [New #13 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item13)

### [用同一问卷的因子结构检验人类心理量尺能否迁移](https://arxiv.org/html/2409.15324v1)

§2.4 和 §3.1–3.2 用 HEXACO-60 和 Dark Side of Humanity Scale 检验人样本与 GPT 回答的因子结构和复合分数。三种 GPT 快照参加复合分数比较，GPT-4 Turbo 的多项回答缺足够变异，因子分析仅保另外两个 GPT 快照。验证式和探索式结果说明复合相关不足以认证同一潜构念，结论限这组量表和模型。 [New #31 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item31)

### [Block-Attention 让段内 KV 在同 mask 合同下独立生成](https://arxiv.org/html/2409.15355v1)

09-08 作者仓的薄 README 已有同核与优势声明，当前采用的是 exact v1 新披露的计算约束及反证。§§2.1–2.5/Figs.1–2 让检索段只读自身而末段 query 读前面各段，KV 用段内位置预制并请求时对齐坐标。同 Llama3-8B-base 直接切换 mask 在 Table 1 由 67.9% 到 48.0%，同任务数据换 mask 微调至 68.4%，不能恢复普通完整因果状态。§3.2 Table 2 32K、50 token query、预缓存段的 45ms 只限定该配置，冷段、预制或驻留搬运和 TTFT 以外的费用分别验收。Ch45 在 wrapper 蒸馏前落实 mask 联训这条分支。 [New #52 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item52)

### [可观察程序轨迹区分步骤错误与步骤间拷贝错误](https://arxiv.org/html/2409.15359v1)

§§2–4 Tables 2/4/5/7 以程序骨架约束可读轨迹并单步再测。调用和类型可解析时仍有传错参、复制前一步错误等非局部失误，单步 oracle 只覆盖作者可检查的 16 步。结构化轨迹不能认作实际内部因果推理。 [New #53 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item53)

### [Reward-Robust RLHF 同时约束常规回报与奖励模型的低端](https://arxiv.org/html/2409.15360v1)

§§3、5.1–5.2、6 的均值与不确定集合内最低回报组合，与样本上的多个 reward heads 联用。Toy 分析与作者对固定 heads 的对照不能证明目标集合覆盖人类偏好，过估/低估反侧和避免过度保守均依设定。 [New #54 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item54)

### [同一底座的普通微调后需重验 guard 与过拒绝](https://arxiv.org/html/2409.15361v1)

§§3.2–4.3 与 Tables 3、8 单看 judge 对人工、普通任务完成与误拒之间的差距。防护混合数据的收益依受测底座、任务和既有 moderator，没有开放应用安全保证。只采防御评估和复核接口。 [New #55 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item55)

### [Bone 按原权重块施加共享仿射残差](https://arxiv.org/html/2409.15371v1)

早 Git 有同族脚本。v1 §3 明确共享小矩阵的零初始化与分块作用条件，并比较行/列分组。§4 Tables 1–4 的 RWKV6、Llama2-7B 和 block size 具有各自的训练预算。连续性和现成 LoRA 的显存优势不能跨组搬用，通用训练内存须实测。 [New #64 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item64)

### [Jagged Flash Attention 用实际序列边界做融合计算](https://arxiv.org/html/2409.15373v1)

§2.1/2.2 Fig.1 与 §3 Fig.2、Table 1 把不等长 feature 更紧凑地送进 fused attention，受测 BF16 计时和稀疏形状对照区分 dense/Flash 路径。作者服务 QPS 另属推荐系统，不能将 padding 节省或 microbench 倍数当 LLM 线上 SLO。 [New #66 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item66)

### [ControlMath 以方程约束选择合成题、分数随配比变化](https://arxiv.org/html/2409.15376v1)

§§3–4 Tables 3–4 用可校验方程约束生成和筛选，改变基于样例直接自由扩写的题型覆盖。模型/预算固定时，有条件的重复、数据量与具体类型对照才支撑结果，不能把增样本和答案正确率等同真实数学能力。 [New #68 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item68)

### [PartPrompt 在层级解析树上选择保留的原 token](https://arxiv.org/html/2409.15395v1)

§方法 Figs.1–2、§VI 的局部和全局树聚合／裁剪与单点分数排序不同。固定压缩率对照仍依 parser、语料结构和对齐，压缩器在关键位丢失及额外前处理耗时应单验。 [New #78 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item78)

### [Tag Map 用可读类名支撑大词表空间定位](https://arxiv.org/html/2409.15451v1)

§§3.1–3.3、5.1–5.4 Tables 1–3 用识别标签合并成显式文字 map，比较嵌入地图的检索和储存，再把标签送给规划模型。稀有物体召回和标注集合受图像模型限制，实机少例条件不认证独立避障或部署安全。 [New #87 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item87)

### [CUTE 将 token 拼写识别和真实字符操作拆开测](https://arxiv.org/html/2409.15452v1)

§§3–5 的 composition、similarity、manipulation 以及俄语对照没有等价量尺；模型能从 subword 读出拼写仍会在受控的删除／改写失败。此差异限制用 probe 代替行为执行，不把俄语等例子推广至全部脚本或真实编辑工作流。 [New #88 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item88)

### [例示形成的答题规则可能压过被改变的条件](https://arxiv.org/html/2409.15454v1)

§3 数据构造、Table 1 与 §5 的不同 shots/N 项反证将保持示例固定下的条件变化与自解释分开。作者类比婴儿抑制能力不是机制证据，检查题目表述、答案候选和模型切片后才解释下降。 [New #89 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item89)

### [Eagle 分开全局和局部 ELO 的路由判断](https://arxiv.org/html/2409.15518v1)

§§2.1–2.2、3.1–3.2 从配对反馈构建全局和相似任务局部 ELO，独立比较冷启动、增量更新与受预算选择。相似度与 ELO 是代理，固定基准的 AUC 不能证明在线用户效用或模型间真实延迟。 [New #117 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item117)

### [P-RGE 把零阶外层估计和成对 forward 的内层并行拆开](https://arxiv.org/html/2409.15520v1)

§§3.1–3.3、4.2–4.3 Figs.3–4/Tables 3–4 将多方向并行、成对扰动批处理和 ExecuTorch 导出的 dual-forward LoRA-FA 区分。Android NPU 路 TinyLlama-1.1B 未量化，Jetson 与 server 的量化、内存和速度人口独立。无 backward activation 持久化不免多 forward、方差和更新校准。Ch28 的零阶估计与推理 executor 的状态分工已覆盖普遍边界。 [New #118 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item118)

### [SEAL 分别评工具检索、响应代理及最终作答](https://arxiv.org/html/2409.15523v1)

§§3–4 通过缓存的模拟响应区分模型选择和现实 API 波动，分阶段测检索、匹配及回答。模拟器本身会改语义及错误分布，同任务确定响应只支撑复评，不证明真实权限、外部执行安全或服务可靠。 [New #120 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item120)

### [扩散步区间分别选裁剪后的子网络宽度](https://arxiv.org/html/2409.15557v1)

§§3.3–3.6 的相邻时间步聚类与 elastic-width 微调保路由条件，§4.2 比较区间、宽度和配置搜索。去噪总步、局部宽度、峰值及训练/搜索成本各自核，不能把单路径 FLOPs 当端到端推理实测。 [New #128 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item128)

### [GEM-RAG 用可回答的问题形成检索图与多层摘要入口](https://arxiv.org/html/2409.15566v1)

§方法 Fig.1 让 chunk 的 LLM utility questions 参与建图，按谱分量摘要，§IV Fig.2 消融问题数与 eigencomponents。只限两 QA 数据、所列 embedding 和生成器；图谱与前处理质量代价另算，不能借认知类比证明记忆机制。 [New #135 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item135)

### [同步语音模型保留双轨时间，轮次可重叠](https://arxiv.org/html/2409.15594v1)

§§3.1–3.2、§4 Table 1 将两说话者相同时间单元对齐，显式静音／轮次信号对待可同时到达的输入与输出。212k 小时合成、2k 小时真实用于不同阶段，§5.4 是代理交谈和延迟模拟，非真人端到端播放测量。Ch23 已把双流时间、speaker 与 interrupt frontier 的表示合同和输出提交权分开，并有同序列微轮交错的相邻分支。 [New #146 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item146)

### [Synatra 将间接任务说明转作可检查的轨迹监督](https://arxiv.org/html/2409.15637v1)

§§2.2–3.4 将程序化轨迹、合成环境和过滤分开，§6 Tables 1–2 分步骤与错误类型。离线模拟和真实界面的关系须验证，同作者小模型超过若干对照，只支持受测 benign 环境，不能导出开放网页自主权限。 [New #166 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item166)

### [Cambricon-LLM 把权重读和部分 GeMV 搬进 NAND die](https://arxiv.org/html/2409.15654v1)

§§IV–VI/Figs.4–8 将稳定权重与热 KV 分开，flash die 做子块运算，NPU 做其余计算，ECC 与 tile 数据流决定实际容量和带宽。§VII–VIII 用 SSDsim 扩展和 NPU 周期模拟，3.44 token/s 属所建 70B 配置及单 batch，非成品端侧实测。校验热 KV、精度、读带宽和 decode 工作量需独立保持。 [New #173 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item173)

### [多模态 prompt tuning 调整输入侧和语言侧的适配位置](https://arxiv.org/html/2409.15657v1)

§3.2–3.3 构造视觉编码器和语言输入两组 prompt，§4 Table 2 与 Figs.6–7 拆位置、数据量和训练轮次。双塔都有参数预算及质量代价，零样本 benchmark 不证明两侧语义已经对齐到新模态。 [New #175 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item175)

### [FlexRAG 将可保留的原上下文与可压缩表示区别分配](https://arxiv.org/html/2409.15699v1)

§§3.2–3.5 的 compressive encoder 对上下文压入 embeddings，再按 token／句子估计分配压缩率；§4 多个问题集比较固定比率和选择保留。训练比率、检索候选质量以及 encoder/投影成本必须匹配，少 token 不是无损阅读。 [New #193 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item193)

### [文本嵌入器把示例信号放到实际表示生产](https://arxiv.org/html/2409.15700v1)

§§3.1–3.3 与 Tables 4–6 分开 ICL 指令训练、attention/pooling 及自然语言提示。测试时加例子的收益依人口、样例和输入预算，MTEB 与 AIR 的排序不能当执行同成本，普通无示例底座不具备该合同。 [New #194 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item194)

### [TFG 将不用重新训练的 diffusion guidance 拆成搜索维度](https://arxiv.org/html/2409.15761v1)

§3–4/Figs.2–3 将目标 predictor 的梯度步位置、迭代与噪声调度分开。§5 Tables 3–4 的条件命中与分布 fidelity 非同指标，递归多 pass 支付计算，选择有噪目标没有保证会纠正生成，也不推广超出获准的普通视觉／音频任务。 [New #230 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item230)

### [同类小语言模型的占显存和延迟要分别量](https://arxiv.org/html/2409.15790v1)

§§3–4 Tables 1、3 和 §4.3 固定所测 decoder-only 模型，对端侧硬件、低精度及 prefill/decode 分开报告。59 个模型是调查范围，设备运行实测限 20 个，准确与资源分布不能从参数量单变量推出。 [New #245 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item245)

### [3D-JEPA 改点云预训练的块预测目标而非重建每点](https://arxiv.org/html/2409.15803v1)

§方法 Fig.3 将 context blocks 映射到潜空间预测被遮挡的目标块，§IV 用下游分类和遮挡的任务对照。和 invariant / reconstruct 训练路线需比较采样与容量，受测点云不外推到全局物理或闭环能力。 [New #254 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item254)

### [同时语音翻译对不同模块的冲突梯度各自判别](https://arxiv.org/html/2409.15911v1)

Fig.1 与 §II-B–C/Fig.2 将 encoder/decoder 等组件间被整体梯度掩盖的冲突分开，再在组件内投影。§III 分报质量与延迟。夹角是批次诊断而非普遍原因，不能代替外语音时钟、首包等线上验收。 [New #314 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item314)

### [噪声奖励下为视觉进展加分会误计状态](https://arxiv.org/html/2409.15922v1)

§4.1–4.3 受控干扰拆表示纠缠和组合不敏感，§5–6 Fig.8/Table 2 比较二值进展与额外依赖量。VLM 的局部判断变化只有受测仿真支持，代理阈值/目标状态仍可能分错，不推闭环真实安全或任意奖励抗噪。 [New #321 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item321)

### [ALMITA 将普通 API 意图拆成可核的对话步骤和预期调用](https://arxiv.org/html/2409.15934v1)

§3.1–3.9 先建 procedure / flowgraph，再从允许路径造对话及预期输出，§4.2–4.4 对照自动生成与引导流程。测试覆盖随生成器和权限模拟器变化，仅保 benign 离线评测，不能用它执行授权或确认真实外部动作。 [New #328 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item328)

### [多视角先筛目标配置，再交目标条件策略](https://arxiv.org/html/2409.16024v1)

§§3.1–3.3 和 §§4.2–4.5 Tables 1–3 将文本到可渲染目标评分与已训策略到达分开，多个视角缓解单图歧义。取到视觉高分配置并不证明动态可达，需单独核控制器与真实环境，此处限受测 humanoid 环境。 [New #370 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item370)

### [Time-MoE 按预测 horizon 与激活量分开比较](https://arxiv.org/html/2409.16040v1)

§§3.1–3.2 受测 decoder 用稀疏专家和多个预测头，§§4.1–4.3 Tables 3–5 区分同激活参数／近似算力及多种时间序列。领域之外的 LLM 推理、容量及路由开销没有同条件支持。 [New #376 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item376)

### [稀有成功的估计要校对分道里程碑及专家接管](https://arxiv.org/html/2409.16125v1)

§§2–3/Fig.1 受控任务分别比较里程碑与 Expert Best-of-N，两者需要对各阶段事件及人类选择有不同依赖。不同路径或 checker 漏判时按段乘得的估计会变，工具仅用于授权行为的评测，不能当独立能力保证。 [New #407 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item407)

### [角色视频分层编码人物、遮挡与场景后合成](https://arxiv.org/html/2409.16160v1)

§§2.1–2.5 将人体、场景和遮挡推断分到空间层并分别编码，§3.1 各控制场景比较。证据限作者视频、估计骨架与遮挡；人物可编辑视觉结果不能推真实身份、三维或泛化行为。此 MIMO 与小米 MiMo 无同族关系。 [New #421 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item421)

### [LoRA-LEGO 匹配 rank-one 更新单元后合并](https://arxiv.org/html/2409.16167v1)

§§2.2–3.2 把 down/up 配对为秩一贡献，比较编号任意置换导致错配与按相似度聚类，Tables 1–4 给旧任务损失和不同合并 ranks。不能把排列不变误作独立 rank 知识、异基座互换或任意任务无损。 [New #424 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item424)

### [HelloBench 分开长输入能力和持续长输出质量](https://arxiv.org/html/2409.16191v1)

§§2–3 由人工 checklist 估权重后由 judge 对各项判分，§§4.3–4.5 Tables 3–6 另测规定字数、LC ablation 与人工相关。长度不是质量，相关和重复度均不能保证语义正确，汇总不能外推任意长生成。 [New #437 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item437)

### [MaskBit 让图像 token 的位结构直接参与预测](https://arxiv.org/html/2409.16211v1)

§§2–4 将 modern VQGAN+ 与 bit token 接口分开比较，§4.2 消融位分组与 tokenizer 改动。表示省 embedding 不证明训练计算或生成吞吐普适改善，固定 ImageNet 和采样步的生成质量应分账。 [New #446 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item446)

### [旧类特征可分但新旧类 logit 尺度错配](https://arxiv.org/html/2409.16223v1)

§§3–4.3 用 NCM 等共享特征的分类对照先核旧类区分，再把新/旧集合间 gating 的 logit 偏移独立处理。AUSUC 等量尺限定受测旧新划分，修一个校准偏置不证明没有遗忘、更不套到开放生成。 [New #453 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item453)

### [按合成图像子区域补监督可改变蒸馏样本利用率](https://arxiv.org/html/2409.16239v1)

§§3.1–3.3 将原合成图的 crop 在离线 labeler 下建立密集软标签，§4 Tables 1–4 比较 IPC 与跨架构。额外存储不是 labeler 或训练总代价，不推出任意增强或任意编解码任务。 [New #460 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item460)

### [GFC 用因子图组合并行约束和技能动作而非仅线性技能链](https://arxiv.org/html/2409.16275v1)

§§4.1–4.2 表示技能和状态约束，§5 Table 1/Fig.5 用并行或重叠目标作反证，§5.3 的真实操作范围有限。依赖学得的局部分布与约束一致性，不能把局部链的组合采样当交互安全或任意机器人行为。 [New #474 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item474)

### [Gen2Act 将生成视频作为闭环控制的中间条件](https://arxiv.org/html/2409.16283v1)

§III Figs.1–2 把冻结的预训练人视频生成与较少机器人轨迹训出的闭环执行分开，输入允许的新物体与新动作由 §IV 受测台架限定。生成视频能给动作参考，不保证动力学、定位、碰撞与长程完成。 [New #478 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item478)

### [GUARD 增加约束严格度与普通仿真目标的对照](https://arxiv.org/html/2305.13681v4)

v3 已有库、机器人/多种任务及核心安全评估。v4 §6.1 Fig.8 另改 Goal 环境的约束难度并分报收益及违约，Table 现有全任务汇总的角色不变。限制到普通仿真任务和受测策略，成本降不能签物理安全。 [Replacement #572 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item572)

### [Mixture of Tokens 在同专家规模内试连续混合向稀疏路由过渡](https://arxiv.org/html/2310.15961v2)

v1 已用位置对齐的跨样本组混合。v2 §§3.1、4.2–4.4 Figs.4–8 增每专家多 mixture / 规模对照和 continuous 权重初始化 Token Choice。跨请求组合的语义和隔离依 batch，转移不保证同质量或自由共享用户数据；作者固定训练 FLOPs 不能代替吞吐或线上 SLO。 [Replacement #592 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item592)

### [扩散特征组合补单样本前向次数与时间](https://arxiv.org/html/2311.17921v3)

v2 已含 CKA、U-Net 的时刻/层特征和 Transformer feature fusion Table 15。v3 Appendix §10.4/Table 16 新列 batch=1 的前向次数和样本时间，补足此前的组合质量比较。层特征可用性与附加多步读取成本各自计，不把分类/分割收益当完整生成网络加速。 [Replacement #598 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item598)

### [Apparate 为生成模型加入早返回与全路径核对的实证](https://arxiv.org/html/2312.05385v2)

v1 已有 ramp、在线退出率选择与分类负载的早返回。v2 §§4.3–4.4/Fig.18 加 T5/Llama 等生成对照，模型后续层仍用于全路径核对，ROUGE-L/F1 与分类一致率分开。T5 对 vanilla 受测条件下中位 TPT 降低，但 P95 因 ramp 和并行解码多付 2.6–8.4%，不会随早返回自动消失。 [Replacement #600 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item600)

### [DreamDrone 分拆 DDPM forward 与高通成分复用的作用](https://arxiv.org/html/2312.08746v3)

v2 已给深度 warp、DDIM inversion 和整体消融。v3 Figs.9–14 分开去掉前向加噪和高通的反例，比较同视图重建与长序列变化。几何误差、可见性和纹理补全仍是不同证据，长轨定性画幅不能签一致物理。 [Replacement #602 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item602)

### [SceneVerse 加入不同 3D 骨干和对齐目标拆分](https://arxiv.org/html/2401.09340v3)

v2 已有层级对齐和 real/synthetic transfer。v3 §5 Tables 5–6、9 补 3D QA / 语义分割迁移及 object/scene/MLM loss 组件关断，区分数据量和接口。标注、骨干和使用真实 proposal 时的评价条件需匹配。 [Replacement #610 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item610)

### [BlockLLM 分开测共享固定块和频繁换块的输出误差](https://arxiv.org/html/2404.18322v2)

v1 已有分块存放、选择链及整体 serving 工作量；v2 §4.2 Figs.10–11 对比固定共享与请求间切换，模型组合与剪枝率各有限。该评估不是任意层盒重组许可证，也不能把 output vocabulary 相似度当完整任务一致。 [Replacement #647 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item647)

### [Quest 补齐离线构索引的资源账](https://arxiv.org/html/2405.19846v4)

v3 的 500K 数字针和 Fig.9 的 split ratio 非单调结果均已存在。v4 Appendix B.2 新披露 16 张 H800 用 24 小时生成针对 300 亿文档 token 的查询，128 个 CPU 并行处理关键词约 0.5 小时和倒排索引约 3 小时。合成、索引与训练成本分账；B.4 延用的 10–30% 仅限受测子集及检索条件。 [Replacement #661 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item661)

### [MINERS 验证文本对照检索具有方向差异](https://arxiv.org/html/2406.07424v3)

v2 已用多语文本向量做检索和 downstream 比对，v3 新 §4.4 Table 5 在所测方向发现非英语→英语一般好于逆向。具体 corpus、语种组合与候选数会影响配对，不把局部双向不对称当所有低资源语言结论。 [Replacement #669 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item669)

### [过程级 Agent 监督补相同普通任务的训练时间](https://arxiv.org/html/2406.11176v2)

v1 已有分步奖励及终局监督对照。v2 Appendix C 报 WebShop 作者环境的 SFT 1h、ETO 2.5h、IPR 5.3h，另解释估计步骤信号的采样成本。这里记录质量与重新训练预算的反证，仿真任务不证现实购买或安全。 [Replacement #675 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item675)

### [拒答评价把正确选项所在位置与 few-shot 条件分开](https://arxiv.org/html/2407.16221v2)

v1 已有 AUCM 与三套 QA；v2 §§4–5 Tables 2–3 加 MMLU 可答项的位置对照与 five-shot。响应更保守会同时改变正确回答和拒绝，响应模式及人工构造的无答案项不能作为部署可靠率。 [Replacement #688 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item688)

### [KAG 补足图谱索引、推理检索组件的消融](https://arxiv.org/html/2409.13731v2)

v1 已有逻辑式和图文双向索引，v2 §3.3 Tables 10–11/Figs.8–9 分离三种多跳数据上的 graph connectivity、文档 recall、响应时间。仅取通用对照，不能把并发 20 与迭代上限 3 的运行时间解释为整体收益或外部领域验证。 [Replacement #736 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item736)

### [OmniBench 增加声学种类与推理任务的细分统计](https://arxiv.org/html/2409.15272v2)

相邻窗已审 v1 的模态剔除／文本替代，本窗 v2 §5.1 新 Breakdown Results/Table 3 拆言语、音效、音乐和任务类别。文字替代结果仍是不同输入条件，人工转写／图注差异不可混成真实音画能力，也不重评原 benchmark。 [Replacement #771 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item771)

### [小波域语音模型新增多说话者的信号质量与速度分账](https://arxiv.org/html/2402.10642v2)

v1 已有更紧凑频带、小波族和运行开销。v2 §6.6 Table 4 加 VCTK 多说话者并列 speech naturalness 与实时因子。较少采样或推理时间不是听感普适性，保重建质量、语料和设备角色。 [Replacement #788 原榜](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new#item788)

### [CogVideoX RIFE 修复双帧补边但高相似裁切仍有边界错误](https://github.com/zai-org/CogVideo/pull/358)

实际 public #358 在 08:52:42Z 提请，head 824feef38d110370df44b71e1af63007fd689b6f。精确补丁把 F.pad 的四项改成左零、右宽补量、顶零、底高补量并对 I0、I1 各做。原 09-16 的双帧输入不等高宽已改变，但高 SSIM 路径的 `: -padding[3]` 在底补量 0 时会切空，非零右补量也被用于裁左起点。普通路径插值回 h,w 不等于每条条件都成功，不认证整段插帧质量或合并时刻。 [当日公开事件](https://data.gharchive.org/2024-09-25-8.json.gz)、[精确补丁](https://github.com/zai-org/CogVideo/commit/824feef38d110370df44b71e1af63007fd689b6f.patch)、[前次开发版的形状反证](../16/README.md#4-证据与知识整合)

### [OpenAI Python 将首次重试计数头和调用者显式设置分开](https://github.com/openai/openai-python/releases/tag/v1.48.0)

GitHub 发布 15:33:37Z，PyPI 首上传 15:34:10Z。精确 compare #1745 的 _build_headers 启用默认首次请求计数 0，有重试时才反映计数，并保调用者显式头设置；新增同步和异步 mock 覆盖 0/2/4 次失败以及显式值，退避和真正请求次数未改。#1743 的 audio response_format 统一类型只证 SDK 表达，不推服务端新语义。 [精确 compare](https://github.com/openai/openai-python/compare/v1.47.1...v1.48.0.patch)、[PyPI](https://pypi.org/pypi/openai/1.48.0/json)

## 5. 缺口与下一步

**本窗终态保留项。** OpenAI Research、Anthropic、Google Research、FAIR、Kimi、Z.ai、Seed、ERNIE 与 MiniMax 的同日日期目录可见不全。具体缺失切片和入口见[机构原件](../_sources/daily-20240926/SOURCE_EVIDENCE.md#机构原件与取证边界)。获得可定日的同期原目录或具名正文后仅定点重开 §2 相应来源。本窗保留项不用于正面证据、Books 或无遗漏断言。腾讯混元整源及已明确停止的 OpenReview 身份只在用户授权且原件可读后恢复。

**窗外交接。** Meta Llama 3.2 原产品公示和官方补丁均落北京时间 09-26，在次日独立审模型架构、权重、治理协议和部署工件。Google AlphaChip 的 09-26 原始文章是其自身日期角色，旧技术论文及具名工程博客不以此重置首发。CogVideo 后邻 xDiT 合入和 GLM4 后邻 #569 均不纳入本日。

## 6. 复核

复核者：Codex 独立代理（非作者）。

结论：通过

独立核验三份原始榜、两个临床条目的 New→Cross 切换、11 页共 1,008 个 DataCite 注册，以及正本的 42 个 arXiv New 和 14 个 Replacement 原位与精确版本。逐项对照相关方法、图表、限制及版本差分，另核 CogVideo 公共事件与 824feef 固定补丁、OpenAI SDK tag 与包上传时刻。限制适用依赖图和 Python SDK 静态证据。抽查公开前置、列表排除、相邻时窗和未恢复的 Research 目录。

首批准入校准及 Ch45 PRE 和实际 POST 已由非作者通过。再对读 v1 §§2.1–2.5/Tables 1–2 和写前快照，实际仅增同 mask 微调与缓存失效段，两侧和索引 `bc8b61d6cc2aa49b42e8bc162303fe19cd09c763` 保持。Ch28 的 forward executor 和 Ch23 双工表示已有承载。复核订正旧版已有的 Transformer fusion、Quest split-ratio 图和心理量表参与人口，并保 Apparate 的 T5 P95 反证。58 个家族的处置闭合。V3、相对文件和锚点及本次工作树空白检查通过；§5 的外部保留按具名条件定点重开。
