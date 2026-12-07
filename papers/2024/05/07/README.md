# Daily Research — 2024-05-07

**规范：** V3
**窗口：** 2024-05-06 ～ 2024-05-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:55:13+08:00

## 1. 结论

- DeepSeek-V2 开源了 Base／Chat 与联合 K/V 投影。模型允许用低秩内容表示配位置旁路，首批 Transformers 实现实际缓存展开态。检查压缩收益必须读到后端写入和消费路径。
- Lamina 给独立 Attention／KV 池提供固定和轮转两种错峰方法。SVDR 让词表二元倒排索引继续服务训练及查询，把全库神经编码变成可选成本。Ch55 和 Ch76 分别接入这两项边界。
- Monday 原榜共 572 个独立 ID，保留 55 个家族。13 项深入、42 项标准，其中 9 项重要修订不重复评分。Books 整合 2 项、已有覆盖 1 项、其余 52 项仅报告。整日独立复核已通过，外部保留项限 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API](https://developers.openai.com/api/docs/changelog)、[Python 1.25.2](https://pypi.org/pypi/openai/1.25.2/json)及[精确变更](https://github.com/openai/openai-python/compare/v1.25.1...v1.25.2.patch)。 | 受阻 | 核得当日合作者公告与 SDK 包。旧研究目录仅限 RSS 可见日段。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview)、[PyPI](https://pypi.org/pypi/anthropic/json) 0.25.7→0.25.8，并读 [05-13 新闻回放](https://web.archive.org/web/20240513032545id_/https://www.anthropic.com/news)的相邻 05-01 / 05-10 公告。 | 受阻 | SDK 无落窗；同期新闻切片已回读，研究日目录仍缺。 |
| SRC-GOOGLE-AI | [Publications p4](https://deepmind.google/research/publications/page/4/)、[p5](https://deepmind.google/research/publications/page/5/)至[p6](https://deepmind.google/research/publications/page/6/)、[Blog p10](https://deepmind.google/blog/page/10/)／[p11](https://deepmind.google/blog/page/11/)、[Google Research](https://research.google/pubs/?category=2024)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)与四个具名日期页。 | 受阻 | ExeDec 有早正文，ProsePose 的目录日期未落实当日技术正文。另两项分别属领域应用与方向议程。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog p13](https://ai.meta.com/blog/?page=13)／[p14](https://ai.meta.com/blog/?page=14)、[工程 5 月](https://engineering.fb.com/2024/05/)及 [Llama 3 主线](https://github.com/meta-llama/llama3/commits/main/?since=2024-05-05&until=2024-05-07)；[Cookbook #487](https://github.com/meta-llama/llama-cookbook/pull/487) 的 FSDP 回调纠错；同期博客两截。 | 受阻 | 已找到本日可用回调差分。博客与具名主线仍不足以证明机构研究日榜完整。 |
| SRC-QWEN | [博客 p7](https://qwenlm.github.io/page/7/) 的 04-25→05-11 夹口、[p8](https://qwenlm.github.io/page/8/)及 [Qwen 主线](https://github.com/QwenLM/Qwen/commits/main/?since=2024-05-05&until=2024-05-07)。 | 已检查 | 所查发布历史在目标日无可定位的新机制，范围限这些页和分支。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API updates](https://api-docs.deepseek.com/updates/)、[V2 固定公开 README](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-V2/e23eeb51a8eaef96601f4074a0008c20c926d762/README.md)和 Base/Chat 固定工件。 | 受阻 | V2 发布证实。现历史 API 早界 05-17，猜测的 05-06 页 404 和 Releases API 403 已停，早期 API 变更留待原件。 |
| SRC-MOONSHOT | [Kimi 平台](https://platform.kimi.com/blog)、[Changelog](https://platform.kimi.com/blog/posts/changelog)和[作者 GitHub](https://github.com/MoonshotAI)。 | 受阻 | 官方 changelog 04-30 Tool Calling 与 05-29 Blog 上线夹住本日，无当日明示条，早期研究与组织仓历史仍有缺口。 |
| SRC-TENCENT-HUNYUAN | 整源和已识别同一身份执行用户停止。 | 受阻 | 未访问。只有用户明确重开或交付获授权的确切原件才继续。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p4](https://www.zhipuai.cn/zh/news?page=4)、[发布说明](https://docs.z.ai/release-notes/new-released)，GLM-4/CogVideo/CogVLM 日期过滤。 | 受阻 | 三主支查询无本窗具名变化，现机构研究页未恢复早期全量日证。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[公开论文](https://seed.bytedance.com/en/public_papers)、[组织](https://github.com/ByteDance-Seed)及官网语言字段的 2024 两类 0/20/40/60。 | 受阻 | 论文实见 47/52，博客 2/31；目标日不在可见条目，实际末页仍缺约定条目。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[sitemap](https://ernie.baidu.com/sitemap-0.xml)、[Releases](https://github.com/PaddlePaddle/ERNIE/releases)、[develop 当段](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2024-05-05&until=2024-05-07)及[五月 API 更新原件](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)。 | 受阻 | 当日 SDK 接入条目可读，历史机构技术目录仍不全。 |
| SRC-XIAOMI-MIMO | [站点](https://mimo.xiaomi.com/)、[项目仓](https://github.com/XiaomiMiMo/MiMo)及[初期 exact v1](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 目标日早于登记的 MiMo 公开系列。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog)技术页、[Agent 技术](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/MiniMax-AI)与双语新闻 p8–10。 | 受阻 | p8–10 返回动态壳，无可确认的目标日原研究段。 |
| SRC-ARXIV | [Monday 原榜](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new)及同日多捕获，读主题候选、相关 Cross 与修订，OAI/DataCite 做定点身份辅助。 | 已检查 | 原榜 341 New、39 Cross、192 Replacement，共 572 个不同 ID。相邻 Friday 原榜另归前一窗。 |
| SRC-OPENREVIEW | Google 05-06 ICLR 目录触发 ExeDec 身份比较，读 arXiv 早期定本。 | 受阻 | 沿用已识别论坛停止，未读取 OpenReview。早年论文复用结论仅来自已取得 arXiv。 |
| SRC-MLSYS | [2024 会期](https://mlsys.org/Conferences/2024)对本日系统线索点查。 | 已检查 | 原页是 05-13～16，未据会期推论文日期，无本日正式批增量进入。 |

[原始来源与停点](../_sources/daily-20240507/SOURCE_EVIDENCE.md) · [精确版本与筛选](../_sources/daily-20240507/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek-V2 发布模型与联合 K/V 低秩结构](https://github.com/deepseek-ai/DeepSeek-V2/blob/e23eeb51a8eaef96601f4074a0008c20c926d762/README.md) | 2024-05-06 | 联合压缩与位置旁路改变可持久化状态，工件路径决定实际写入。3+3+3=9 | 深入完成 | 已有覆盖 `MODEL-MULTI-HEAD-ATTENTION` · [Ch15](../../../../books/part-02-model/15-multi-head-attention.md#联合分解与窄表示必须一起保留位置接口) |
| [Llama Cookbook 修正 FSDP 初始化回调选择](https://github.com/meta-llama/llama-cookbook/pull/487.patch) | 2024-05-06 | 只在 low_cpu_fsdp 的非零 rank 注册 materialization 回调，其他路径传 None。2+2+1=5 | 深入完成 | 仅报告 |
| [表格洞察把问题和可执行代码配对生成](https://arxiv.org/html/2405.01556v1) | 2024-05-06 | 表格洞察把问题和可执行代码配对生成。 2+1+2=5 | 标准完成 | 仅报告 |
| [语义自一致拒答与匹配阈值分别校准](https://arxiv.org/html/2405.01563v1) | 2024-05-06 | 语义自一致拒答与匹配阈值分别校准。 2+2+2=6 | 标准完成 | 仅报告 |
| [CodeFort 用成对的等义代码对照训练稳健性](https://arxiv.org/html/2405.01567v1) | 2024-05-06 | CodeFort 用成对的等义代码对照训练稳健性。 2+1+2=5 | 标准完成 | 仅报告 |
| [RepoClassBench 将类生成置于真实依赖和测试中](https://arxiv.org/html/2405.01573v1) | 2024-05-06 | RepoClassBench 将类生成置于真实依赖和测试中。 2+2+2=6 | 标准完成 | 仅报告 |
| [代码嵌入相似度与功能测试分开验收](https://arxiv.org/html/2405.01580v1) | 2024-05-06 | 代码嵌入相似度与功能测试分开验收。 2+2+2=6 | 标准完成 | 仅报告 |
| [质量筛数据需同时核语料和规模](https://arxiv.org/html/2405.01582v1) | 2024-05-06 | 质量筛数据需同时核语料和规模。 2+1+2=5 | 标准完成 | 仅报告 |
| [TEM 通过角色式查询监督表检索](https://arxiv.org/html/2405.01585v1) | 2024-05-06 | TEM 通过角色式查询监督表检索。 2+1+2=5 | 标准完成 | 仅报告 |
| [冻结生成器时用可微代理修正单样本 encoder 输出](https://arxiv.org/html/2405.01601v1) | 2024-05-06 | 冻结生成器时用可微代理修正单样本 encoder 输出。 2+2+2=6 | 标准完成 | 仅报告 |
| [生成模型比较保留完整精确率—召回率曲线](https://arxiv.org/html/2405.01611v1) | 2024-05-06 | 生成模型比较保留完整精确率—召回率曲线。 2+2+2=6 | 标准完成 | 仅报告 |
| [复杂知识图问答按子查询树组织训练课程](https://arxiv.org/html/2405.01649v1) | 2024-05-06 | 复杂知识图问答按子查询树组织训练课程。 2+1+2=5 | 标准完成 | 仅报告 |
| [约束强化学习用软切换协调奖励和成本梯度](https://arxiv.org/html/2405.01677v1) | 2024-05-06 | 约束强化学习用软切换协调奖励和成本梯度。 2+1+2=5 | 标准完成 | 仅报告 |
| [缺显式 reset 时学习正反向策略交接](https://arxiv.org/html/2405.01684v1) | 2024-05-06 | 缺显式 reset 时学习正反向策略交接。 2+2+2=6 | 标准完成 | 仅报告 |
| [随机约束下用 landing 而非每步精确投影](https://arxiv.org/html/2405.01702v1) | 2024-05-06 | 随机约束下用 landing 而非每步精确投影。 2+1+2=5 | 标准完成 | 仅报告 |
| [多任务总排名需要检查分项尺度敏感性](https://arxiv.org/html/2405.01719v1) | 2024-05-06 | 多任务总排名需要检查分项尺度敏感性。 2+2+2=6 | 标准完成 | 仅报告 |
| [同一模型多维判卷时检查锚定和采样不一致](https://arxiv.org/html/2405.01724v1) | 2024-05-06 | 同一模型多维判卷时检查锚定和采样不一致。 2+2+2=6 | 标准完成 | 仅报告 |
| [PipeOrgan 按生产者与消费者的 tile 位置安排硬件流水](https://arxiv.org/html/2405.01736v1) | 2024-05-06 | PipeOrgan 按生产者与消费者的 tile 位置安排硬件流水。 2+2+2=6 | 标准完成 | 仅报告 |
| [端侧早退与正样本特征压缩由同门控承担](https://arxiv.org/html/2405.01739v1) | 2024-05-06 | 端侧早退与正样本特征压缩由同门控承担。 2+1+2=5 | 标准完成 | 仅报告 |
| [小规模半监督把伪标签是否采用交给反馈策略](https://arxiv.org/html/2405.01760v1) | 2024-05-06 | 小规模半监督把伪标签是否采用交给反馈策略。 2+1+2=5 | 标准完成 | 仅报告 |
| [Context Steering 对比有无上下文的同模型预测](https://arxiv.org/html/2405.01768v1) | 2024-05-06 | Context Steering 对比有无上下文的同模型预测。 2+2+2=6 | 标准完成 | 仅报告 |
| [Torch2Chip 同一量化图交付不同消费工件](https://arxiv.org/html/2405.01775v1) | 2024-05-06 | Torch2Chip 同一量化图交付不同消费工件。 2+2+2=6 | 标准完成 | 仅报告 |
| [类型规格与独立编译器给程序合成划定通过条件](https://arxiv.org/html/2405.01787v1) | 2024-05-06 | 类型规格与独立编译器给程序合成划定通过条件。 2+2+2=6 | 标准完成 | 仅报告 |
| [Lamina 将 Attention 和 KV 留在分立内存设备池](https://arxiv.org/html/2405.01814v1) | 2024-05-06 | Lamina 将 Attention 和 KV 留在分立内存设备池。 2+3+2=7 | 深入完成 | 整合 `INFER-PD-DISAGGREGATION` · [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#阶段专用硬件与可改派余量) |
| [概念瓶颈同时验语义对齐与分类](https://arxiv.org/html/2405.01825v1) | 2024-05-06 | 概念瓶颈同时验语义对齐与分类。 2+1+2=5 | 标准完成 | 仅报告 |
| [移动异构推理的并行要分量化和数据搬运](https://arxiv.org/html/2405.01851v1) | 2024-05-06 | 移动异构推理的并行要分量化和数据搬运。 2+2+2=6 | 标准完成 | 仅报告 |
| [组合求解器对实例规模和几何条件作双侧适配](https://arxiv.org/html/2405.01906v1) | 2024-05-06 | 组合求解器对实例规模和几何条件作双侧适配。 2+1+2=5 | 标准完成 | 仅报告 |
| [SVDR 用保持词表的二元文档索引配合受训 query](https://arxiv.org/html/2405.01924v1) | 2024-05-06 | SVDR 用保持词表的二元文档索引配合受训 query。 2+3+2=7 | 深入完成 | 整合 `AGENT-RAG` · [Ch76](../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收) |
| [Morph-Tokens 分开视觉理解的摘要与生成的补全](https://arxiv.org/html/2405.01926v1) | 2024-05-06 | Morph-Tokens 分开视觉理解的摘要与生成的补全。 2+2+2=6 | 标准完成 | 仅报告 |
| [DaSS 用 SwiGLU 中间通道的重要性选 N:M 权重](https://arxiv.org/html/2405.01943v1) | 2024-05-06 | DaSS 用 SwiGLU 中间通道的重要性选 N:M 权重。 2+2+2=6 | 标准完成 | 仅报告 |
| [适配器的均值效果与群组差异不能合并](https://arxiv.org/html/2405.02010v1) | 2024-05-06 | 适配器的均值效果与群组差异不能合并。 2+1+2=5 | 标准完成 | 仅报告 |
| [顺序操作先求更易子问题再求终目标](https://arxiv.org/html/2405.02053v1) | 2024-05-06 | 顺序操作先求更易子问题再求终目标。 2+2+2=6 | 标准完成 | 仅报告 |
| [可争辩的判定单列论证项、强度和聚合](https://arxiv.org/html/2405.02079v1) | 2024-05-06 | 可争辩的判定单列论证项、强度和聚合。 2+1+2=5 | 标准完成 | 仅报告 |
| [语音语言模型的 projector 与两侧 backbone 分开量](https://arxiv.org/html/2405.02132v1) | 2024-05-06 | 语音语言模型的 projector 与两侧 backbone 分开量。 2+1+2=5 | 标准完成 | 仅报告 |
| [小模型首 token 置信度决定是否级联](https://arxiv.org/html/2405.02134v1) | 2024-05-06 | 小模型首 token 置信度决定是否级联。 2+2+2=6 | 标准完成 | 仅报告 |
| [可提示地图分开空间对象与动态开放词标签](https://arxiv.org/html/2405.02162v1) | 2024-05-06 | 可提示地图分开空间对象与动态开放词标签。 2+2+2=6 | 标准完成 | 仅报告 |
| [AgentEval 分开生成验收标准与给真实结果判分](https://arxiv.org/html/2405.02178v1) | 2024-05-06 | AgentEval 分开生成验收标准与给真实结果判分。 2+2+2=6 | 标准完成 | 仅报告 |
| [线性 MDP 模仿的样本条件与探索承诺分开](https://arxiv.org/html/2405.02181v1) | 2024-05-06 | 线性 MDP 模仿的样本条件与探索承诺分开。 2+1+2=5 | 标准完成 | 仅报告 |
| [GTA 将精度切分映到可重构张量阵列](https://arxiv.org/html/2405.02196v1) | 2024-05-06 | GTA 将精度切分映到可重构张量阵列。 2+1+2=5 | 标准完成 | 仅报告 |
| [引文推测要分引用定位、来源匹配与措辞](https://arxiv.org/html/2405.02228v1) | 2024-05-06 | 引文推测要分引用定位、来源匹配与措辞。 2+2+2=6 | 标准完成 | 仅报告 |
| [外部意图预测另保协作者可见性边界](https://arxiv.org/html/2405.02229v1) | 2024-05-06 | 外部意图预测另保协作者可见性边界。 2+2+2=6 | 标准完成 | 仅报告 |
| [Idefics2 技术稿补冻结策略改变融合结构排序的对照](https://arxiv.org/html/2405.02246v1) | 2024-05-06 | Idefics2 技术稿补冻结策略改变融合结构排序的对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [零样本视觉分类用鲁棒聚合剔除不一致增强](https://arxiv.org/html/2405.02266v1) | 2024-05-06 | 零样本视觉分类用鲁棒聚合剔除不一致增强。 2+1+2=5 | 标准完成 | 仅报告 |
| [共享权重搜索与独立子网实测分别做剪枝选择](https://arxiv.org/html/2405.02267v1) | 2024-05-06 | 共享权重搜索与独立子网实测分别做剪枝选择。 2+2+2=6 | 标准完成 | 仅报告 |
| [DreamScene4D 分解对象形变、相机与世界运动](https://arxiv.org/html/2405.02280v1) | 2024-05-06 | DreamScene4D 分解对象形变、相机与世界运动。 2+2+2=6 | 标准完成 | 仅报告 |
| [分布内最优损失仍可能留有域外续写分歧](https://arxiv.org/html/2405.01964v1) | 2024-05-06 | 分布内最优损失仍可能留有域外续写分歧。 2+2+2=6 | 标准完成 | 仅报告 |
| [多输出校准要显式保存分组和误差定义](https://arxiv.org/html/2405.02225v1) | 2024-05-06 | 多输出校准要显式保存分组和误差定义。 2+2+2=6 | 标准完成 | 仅报告 |
| [LTM 补较大代码模型参与测试套件最小化的对照](https://arxiv.org/html/2304.01397v3) | 2024-05-06 | LTM 补较大代码模型参与测试套件最小化的对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DORSal 补编辑场景重绘输入视角的对照](https://arxiv.org/html/2306.08068v3) | 2024-05-06 | DORSal 补编辑场景重绘输入视角的对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MetaMath 补数值答案 DROP 迁移对照](https://arxiv.org/html/2309.12284v4) | 2024-05-06 | MetaMath 补数值答案 DROP 迁移对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [AdaRefiner 补指令文本和执行行为分开计数](https://arxiv.org/html/2309.17176v3) | 2024-05-06 | AdaRefiner 补指令文本和执行行为分开计数。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [BTR 补不同 passage 数的读者成本与精度对照](https://arxiv.org/html/2310.01329v2) | 2024-05-06 | BTR 补不同 passage 数的读者成本与精度对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Fisher Mask Nodes 补局部与全参数对角 Fisher 的制备比较](https://arxiv.org/html/2403.09891v3) | 2024-05-06 | Fisher Mask Nodes 补局部与全参数对角 Fisher 的制备比较。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [文本变量拆分新增人工改写的对照](https://arxiv.org/html/2403.16584v2) | 2024-05-06 | 文本变量拆分新增人工改写的对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [GSM1k 新版报告标准与替代提示下的统计检验](https://arxiv.org/html/2405.00332v3) | 2024-05-06 | GSM1k 新版报告标准与替代提示下的统计检验。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [DeepSeek-V2 发布模型与联合 K/V 低秩结构](https://github.com/deepseek-ai/DeepSeek-V2/blob/e23eeb51a8eaef96601f4074a0008c20c926d762/README.md)

[公开 main 固定树中的 50 页技术稿](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-V2/e23eeb51a8eaef96601f4074a0008c20c926d762/deepseek-v2-tech-report.pdf) §§2.1.2–2.1.3/Eqs.9–19 给 K/V 联合内容低秩表征及共享位置 Key，并解释如何通过矩阵吸收避免先展开完整历史。§2.2 将始终执行的共享专家和路由专家分开，并以可访问设备组约束分发。后到 arXiv v1 只在版面、图号与致谢等有差额，论文角色不重复计。
[当天固定 Base config](https://huggingface.co/deepseek-ai/DeepSeek-V2/resolve/4c2b2d14d44c19274c99545cb5d64b5e2642e62e/config.json) 的 Q/KV rank 为 1536/512，位置 Key 宽为 64；共同上游投影产生内容 latent 与位置分量。该版 [eager/FlashAttention 实现](https://huggingface.co/deepseek-ai/DeepSeek-V2/blob/4c2b2d14d44c19274c99545cb5d64b5e2642e62e/modeling_deepseek.py#L846)会在进入缓存前按 head 展开 K/V，并将展开态传给 `past_key_value.update`，FlashAttention 路径还补齐 Value 宽度。因此模型参数支持窄状态，实际显存取决于选择的算子和 cache 布局。原技术稿 §3.2.3 是厂商在单节点 8×H800、FP8 权重、平均约 6 bit KV、基于既有服务长度分布的最大吞吐比较；不能独归 MLA 或搬到公开 BF16 路径、相同并发与 SLO。Ch15 已推导内容与 RoPE 两路，Ch45 已要求验证执行时的 producer/consumer；本日保留有明确版本的原始实现反例。发布 README 另明示 Chat、OpenAI 兼容 API 与当时链接，未测服务行为。

### [Llama Cookbook 修正 FSDP 初始化回调选择](https://github.com/meta-llama/llama-cookbook/pull/487.patch)

[PR #487](https://github.com/meta-llama/llama-cookbook/pull/487) 于 05-05T19:34:45Z 公开，属北京时间 05-06。精确头 `fb2e802cefe4658e0a5dcaa1ea9b8f5ec63d2769` 把 if 从 lambda 的计算体移到 `param_init_fn` 参数值。旧代码总把可调用对象交给 FSDP，该函数在其他 rank 或配置可返回 None 而不执行 materialization。新代码仅当 `low_cpu_fsdp and rank != 0` 时给非递归 `to_empty` 回调，其余直接传 None，原 `sync_module_states`、device 和 rank 判定未变。差分只是显式回调身份和边界，不能由源码推所有框架版本或显存实测。05-08T18:25:21Z（北京时间 05-09）是同差分合入，按阶段另记。仅报告该示例纠错。

### [表格洞察把问题和可执行代码配对生成](https://arxiv.org/html/2405.01556v1)

[原榜 New #10](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item10)，`2405.01556v1`。§3 同时生成面向表格的问题和分析代码，按列及输出语义过滤无意义或重复候选，再与常规独立生成对照。§§4–5 在 Open-WikiTable 的用户判断和自动语义度量下支持组合设计的局部价值，代码可跑仍不代表洞察正确相关。留作表格数据的评价断面。

### [语义自一致拒答与匹配阈值分别校准](https://arxiv.org/html/2405.01563v1)

[原榜 New #17](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item17)，`2405.01563v1`。§§2–3 先从同题生成之间的语义匹配估计接受分数，再用独立标定集选择控制单调损失的拒答阈值。§5 对回答匹配函数另校准，§7 长答案 Temporal Sequences 相比 log-probability 命中收益更明显，TriviaQA 短答案较接近。风险界依交换性、标定与匹配口径，不把接受率或回答后条件幻觉率与总体损失等同。

### [CodeFort 用成对的等义代码对照训练稳健性](https://arxiv.org/html/2405.01567v1)

[原榜 New #21](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item21)，`2405.01567v1`。§4 为同一良性编程目标保留原与语义保持变体，组合配对数据、输出分布对齐和中间表征的训练约束。§5/Tables1–3 用 CodeGen 与 HumanEval/MBPP 的受限扰动观察鲁棒通过率，普通样本 pass@1 和细分类别需分读。受测变化不是对任意重写、回归或对外安全的保证。

### [RepoClassBench 将类生成置于真实依赖和测试中](https://arxiv.org/html/2405.01573v1)

[原榜 New #25](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item25)，`2405.01573v1`。§§3–4 在有跨类依赖的 Python/C#/Java 原项目中移除目标类，用既有通过测试定位类，再让迭代 RRR 取依赖信息并消化编译／测试反馈。§5 的详细和简略说明分别评 pass 与测试覆盖，工具信息可得性和预算属于比较条件。成功只限受测项目；没有通用自主修改权限。

### [代码嵌入相似度与功能测试分开验收](https://arxiv.org/html/2405.01580v1)

[原榜 New #32](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item32)，`2405.01580v1`。§§4–5 在 HumanEval、MBPP 和 10 个模型下同时读 CodeBERTScore、编辑相似度与测试 pass@1。论文相应汇报点二列相关约 0.16、编辑相似度 Kendall τ 约 0.72，口径不能横比为同种相关；源码相像可作编辑难度代理，功能正确仍由测试/规格给出。无安全任务外推。

### [质量筛数据需同时核语料和规模](https://arxiv.org/html/2405.01582v1)

[原榜 New #34](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item34)，`2405.01582v1`。§§2–4 对 OpenWebText 与 Wikipedia 用词、长度、重复度等行级启发式打分并剪数据，以未剪以及不同保留率对照语言模型任务。语料、模型尺寸与剪比例改变收益；质量标签是本方法的代理，不能用一次保留率结论代替新语料的分布、质量和全成本验证。

### [TEM 通过角色式查询监督表检索](https://arxiv.org/html/2405.01585v1)

[原榜 New #37](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item37)，`2405.01585v1`。§3 用表格和问句的半自动配对适配嵌入，流程分表级搜索、回答与用户请求，§4/Table1 对比通用嵌入在作者表格检索任务。表被检索与正确完成表内数值操作是两级结果，合成任务分布和数据源限制迁移。只报告领域化嵌入证据。

### [冻结生成器时用可微代理修正单样本 encoder 输出](https://arxiv.org/html/2405.01601v1)

[原榜 New #48](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item48)，`2405.01601v1`。§3 附着训练非自回归代理近似目标序列质量，推理按代理梯度只调该输入对应的 encoder state，再用原冻结 decoder 解码。§4 的 MT/ASR、beam 和步长对照依验证选点，实际度量与代理误差分开；多一次梯度计算和真实输出重验不能免。

### [生成模型比较保留完整精确率—召回率曲线](https://arxiv.org/html/2405.01611v1)

[原榜 New #54](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item54)，`2405.01611v1`。§3 把多类指标的端点放入结合分类风险的 PR 曲线，说明 hypothesis family 和经验估计的各自偏差，给样本分割与一致性条件。§4/Figs.2–4 用可控分布漂移和图像特征显示不同曲线的行为，有限样本近邻/特征选择左右解释，曲线不代替真人语义或生成任务验收。

### [复杂知识图问答按子查询树组织训练课程](https://arxiv.org/html/2405.01649v1)

[原榜 New #63](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item63)，`2405.01649v1`。§4 将复合逻辑查询拆成二叉树子任务，保留结构条件并依难度组织指令训练；§5/Fig.2/Tables2–3 对几种查询类型分别做结构和课程消融。图知识完整性、标签构造及新查询类型限制结论，未将该训练解释成通用符号或外部事实验证。

### [约束强化学习用软切换协调奖励和成本梯度](https://arxiv.org/html/2405.01677v1)

[原榜 New #75](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item75)，`2405.01677v1`。§4 按测得的约束余量调和奖励与成本方向，并分别分析冲突和阈值附近更新；§5 Safety-MuJoCo 的有限配置及松弛消融只支持训练导向和成本的局部权衡。仿真累计成本/约束目标均不能认证实际动作安全，没有生产控制建议。

### [缺显式 reset 时学习正反向策略交接](https://arxiv.org/html/2405.01684v1)

[原榜 New #80](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item80)，`2405.01684v1`。§4 在 reset-free 目标任务中用正向与回返策略的价值把切换与学习难度联系，二者仍有不同任务目标。§5/EARL 具体环境和消融表明可减少无效滞留，固定回退、准确状态以及代价依环境，不是一般物理复位许可。

### [随机约束下用 landing 而非每步精确投影](https://arxiv.org/html/2405.01702v1)

[原榜 New #92](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item92)，`2405.01702v1`。§§2–3 把约束违背的修正与等值面优化方向放进乘法更新，容许可行集邻域内的迭代；收敛需要原论文平滑性、采样与矩阵条件。§4 的 GEVP、CCA、ICA 对照限这些目标和矩阵，不授权一般深网约束或无误差单步投影。

### [多任务总排名需要检查分项尺度敏感性](https://arxiv.org/html/2405.01719v1)

[原榜 New #103](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item103)，`2405.01719v1`。§§3–5 将只比较次序和利用各任务数值的聚合分开，构造保持局部次序的一个评分改变，观察整体排名和多样性取舍。证明依各自聚合公理，Figs.3–5 对公开基准只说明人口和变换边界，应保留分项指标以避免单一排名误读。

### [同一模型多维判卷时检查锚定和采样不一致](https://arxiv.org/html/2405.01724v1)

[原榜 New #105](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item105)，`2405.01724v1`。§3 在 SummEval 分析熟悉度、评价量表和多维顺序的锚定，将同标签的重复一致性与人类相关分别读。§4/RoSE 的改进只支持实测评价设置，温度和理由提示有交互，不把合并多个样本当去偏保证。

### [PipeOrgan 按生产者与消费者的 tile 位置安排硬件流水](https://arxiv.org/html/2405.01736v1)

[原榜 New #111](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item111)，`2405.01736v1`。§§III–V/Figs.1–4、12–16 区分层间流水深度与 tile 粒度，细 tile 可缩短 PE 间路径、较粗跨区则另用拓扑；局部层的权重／激活比与残差约束会改变映射。XRBench 原加速器数据流对照不证 GPU、多节点 LLM 或全模型吞吐。

### [端侧早退与正样本特征压缩由同门控承担](https://arxiv.org/html/2405.01739v1)

[原榜 New #113](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item113)，`2405.01739v1`。§2 负输入可提前停止，正输入保后续子网并按通道变稀疏，cut point 影响常驻前缀和实际工作。§3/Table2 的端侧语音/图像门控需按误停、识别和压缩分别读，特征零值比例依后端能否跳过而兑现功耗，不把 proxy 当设备普适。

### [小规模半监督把伪标签是否采用交给反馈策略](https://arxiv.org/html/2405.01760v1)

[原榜 New #123](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item123)，`2405.01760v1`。§3/Fig.1 将伪标签选择作由师生流程反馈的序列决定，§4/Tables1–4 用 CNN-13 和 WRN-28 下的标注数与消融观察分类误差。回报、额外训练和各任务标签预算仍需计入，大模型伪标签或真实交付未被验证。

### [Context Steering 对比有无上下文的同模型预测](https://arxiv.org/html/2405.01768v1)

[原榜 New #126](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item126)，`2405.01768v1`。§3 对同模型条件与非条件分布作有限强度的逐 token 对比读出，另用贝叶斯推断分析给定文本而非改模型参数。§4 的自然解释和小规模偏好对照只支持设置内变化；需要可取得两路概率并计入两路成本，不将更强上下文依赖当正确原意。

### [Torch2Chip 同一量化图交付不同消费工件](https://arxiv.org/html/2405.01775v1)

[原榜 New #131](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item131)，`2405.01775v1`。§3/Figs.2–5 将可自定义训练量化、整数推理融合与导出给 RTL/原生量化的产物分开；数据布局、码制与融合顺序须相符。§4 是受测图像模型及原型验证，未授任意部署库兼容或生产芯片达标。

### [类型规格与独立编译器给程序合成划定通过条件](https://arxiv.org/html/2405.01787v1)

[原榜 New #136](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item136)，`2405.01787v1`。§§III–V 把普通生成、依赖类型和完整规格分层，F⋆ 编译器判定是否满足给定目标，比较无检索和检索适配及模型微调。类型检查只认写明的目标，较弱类型不表示完整功能正确；保留检索库和评测规格的差别。

### [Lamina 将 Attention 和 KV 留在分立内存设备池](https://arxiv.org/html/2405.01814v1)

[原榜 New #153](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item153)，`2405.01814v1`。§§4–5/Figs.7–11 拆 Attention/KV 与其余算子，固定错峰绑定计算副本，旋转错峰在权重副本间迁 batch 上下文使内存池交错消费，而请求 KV 仍由自己的内存设备持有。§6 用同型 A100-40GB/200Gbps InfiniBand 划分角色模拟异构，RTX 3090 是硬件价格估计；小 batch 旋转反慢、长序列和网络拥塞改变分工价值。原文模型段写 65B、Table4/Fig.12 的相应标签是 33B，不跨数字口径外推。

### [概念瓶颈同时验语义对齐与分类](https://arxiv.org/html/2405.01825v1)

[原榜 New #159](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item159)，`2405.01825v1`。§3/Fig.1 用少量标注概念与无标注图像的对比监督校准投影，§4/Tables1–3 将概念激活可信度和最终分类分数分开，比较原 CLIP 概念分数。概念集、样本和标注语义依受测数据，不把可解释名称当因果真值。

### [移动异构推理的并行要分量化和数据搬运](https://arxiv.org/html/2405.01851v1)

[原榜 New #171](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item171)，`2405.01851v1`。§§II–III 比较模型切分、并发与不同手机软件栈下的 CPU/GPU/DSP 等路径，实际动态可用资源、复制及算子支持可抵消局部并行。几个模型与设备反例能用于选择部署对照，未测大模型或所有端侧环境。

### [组合求解器对实例规模和几何条件作双侧适配](https://arxiv.org/html/2405.01906v1)

[原榜 New #193](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item193)，`2405.01906v1`。§3/Fig.3 在 encode/decode 同时送进实例条件，使候选边特征与变化规模下的空间选择相关，训练覆盖多尺度。§§4–5 的合成 TSP/CVRP 与固定规模对照支持受测域泛化，非一般语言任务、最优求解或任意几何分布。

### [SVDR 用保持词表的二元文档索引配合受训 query](https://arxiv.org/html/2405.01924v1)

[原榜 New #201](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item201)，`2405.01924v1`。§4/Eqs.2–4 联训 E(query)·E(doc) 和一端二元词项的匹配，使固定 tokenizer 的文档索引可复用到动态负例与 β 查询。§6/Tables1–3 对 2GB/31GB、CPU/GPU 时间、三组开放问答检索各有口径；只重排已找到候选，build 下降不保证召回、端到端回答或无目录更新。

### [Morph-Tokens 分开视觉理解的摘要与生成的补全](https://arxiv.org/html/2405.01926v1)

[原榜 New #203](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item203)，`2405.01926v1`。§3/Figs.3–4 按三阶段训压缩图像条件与自回归主干，理解用输入 morph-token，生成则让主干给另一组 morph-token，再交独立 decoder 展开为 VQGAN 的底层视觉 token。§4 有理解和生成两组对照，但训练分布和基模型不同，不能把条件 token 的较窄表示当自然图像无损或所有模型共同收益。

### [DaSS 用 SwiGLU 中间通道的重要性选 N:M 权重](https://arxiv.org/html/2405.01943v1)

[原榜 New #213](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item213)，`2405.01943v1`。§3 重用同一 gated MLP 中间激活范数，为 gate/up 的相应输出行和 down 的相应输入列乘权，但各 N:M 分组按自身布局选择权重，不等删整条通道。§4 WikiText/下游 MMLU 与剪枝耗时在 Llama2/Mistral 等给受限对照，部分 2:4/4:8 退步，原文无生产 kernel 或端到端 decode 计时。

### [适配器的均值效果与群组差异不能合并](https://arxiv.org/html/2405.02010v1)

[原榜 New #234](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item234)，`2405.02010v1`。§3/Figs.1–2 在同 BERT/RoBERTa 配置分别比较 LoRA/Adapters 与组内 TPR、准确率或不同数据的偏差统计。中性组和已偏组不保证同方向，少训练参数也不授公平；仅限报告原检测条件。

### [顺序操作先求更易子问题再求终目标](https://arxiv.org/html/2405.02053v1)

[原榜 New #253](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item253)，`2405.02053v1`。作者 III–V 用可行性与短路径辅助普通桌面序列操作，逐步找到能满足最终约束的中间态。与直接计划和基线的具体几何约束对比支持搜索分工，额外规划成本不等控制周期变短，没有真实多场景安全泛化。

### [可争辩的判定单列论证项、强度和聚合](https://arxiv.org/html/2405.02079v1)

[原榜 New #265](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item265)，`2405.02079v1`。§4 让语言模型提出结构化支持／反对项、单独给其强度，再用指定论证图聚合；§§5–6/Table1 只比较原 claim verification 与可改写的解释路径。图可展示和调整不等证明论据正确，检索事实和拒答仍独立。

### [语音语言模型的 projector 与两侧 backbone 分开量](https://arxiv.org/html/2405.02132v1)

[原榜 New #281](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item281)，`2405.02132v1`。§§2–4/Tables3–5 在中文 ASR 固定另两组件分别比较语音 encoder、projector 和文本 LLM，分查联合序列和 CER。训练长度及数据系属原条件，模块好坏不能按单个组合外推多模态理解。

### [小模型首 token 置信度决定是否级联](https://arxiv.org/html/2405.02134v1)

[原榜 New #283](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item283)，`2405.02134v1`。§3 用小模型第一个预测位置前两项概率差触发更大模型，并随前序请求分布动态调阈。§4–5/Tables1–3 在三模型配对与九任务中比较不同预算下准确度，多数实验用 1:10 简化费用模型；首 token 信号依可读 logits、顺序与任务，不能用成本曲线代真实并发或 SLA。

### [可提示地图分开空间对象与动态开放词标签](https://arxiv.org/html/2405.02162v1)

[原榜 New #297](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item297)，`2405.02162v1`。§§III–IV 将带姿态 RGB-D 的空间对象以子图维护，查询时生成或更新标签并融合重复观测。受测场景地图评估依输入定位与识别边界，标签可灵活改变仍须保留场景几何与观测来源，未证明稳定自由世界状态。

### [AgentEval 分开生成验收标准与给真实结果判分](https://arxiv.org/html/2405.02178v1)

[原榜 New #304](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item304)，`2405.02178v1`。§3/Fig.1 的 Critic 提出任务标准，Quantifier 对输出量化，再用可辨标准比较任务级与单个方案级口径。§§4–5 的 MATH/ALFWorld 可分部分成功和最终通过，但目标标准的合适性还需独立验证，不把模型自拟准则当人类授权或实际完成。

### [线性 MDP 模仿的样本条件与探索承诺分开](https://arxiv.org/html/2405.02181v1)

[原榜 New #307](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item307)，`2405.02181v1`。§§2–5/Table1 给有限假设下和专家策略竞争的保证，将专家轨迹、特征线性及额外访问模型分列；Fig.1 的 gridworld 是机制支持而非开放机器人。超出已知特征和相关访问条件不能保任意真实环境的策略质量。

### [GTA 将精度切分映到可重构张量阵列](https://arxiv.org/html/2405.02196v1)

[原榜 New #314](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item314)，`2405.02196v1`。§§III–V 用基础 p-GEMM 及向量类操作组织多精度映射，并利用权重／数据复用降低面积和搬运。原综合/模拟配置与软件模型只能支持这条布局取舍，不能用吞吐设计口径证明实芯的产品级大模型能力。

### [引文推测要分引用定位、来源匹配与措辞](https://arxiv.org/html/2405.02228v1)

[原榜 New #323](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item323)，`2405.02228v1`。§§III–IV 在固定学术语料设置提出真引文和省略引文的检索/生成对照，将引用定位和具体措辞分别评分，正文仅采用普通计算机文献口径。精确引文、生成文字相似与支持证据不得混成一项；该集合及搜索访问边界虽可比较，未证明引文关系真值普适。

### [外部意图预测另保协作者可见性边界](https://arxiv.org/html/2405.02229v1)

[原榜 New #324](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item324)，`2405.02229v1`。§§III–V 由匿名游戏轨迹训练预测器，用 UI 给在 Overcooked 各布局行动的人提示协作者未来动作；分准确度与协作结果。离线动作预测可能随参与者对提示的响应而漂移，所测五场景不授真实物理双人协作。

### [Idefics2 技术稿补冻结策略改变融合结构排序的对照](https://arxiv.org/html/2405.02246v1)

[原榜 New #332](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item332)，`2405.02246v1`。04-15 发布的作者文／04-26 固定文本已有池化、拼接、图片拆分与发布指标。本窗只收 §3.2/Table3：同选定数据下全冻结时 cross-attention 高，LoRA 适配两类 backbone 后全 AR 反超；作者此前尝试全量更新全 AR 发生发散。参数预算、训练设定与 VQA 均分变化要保留，不能授权连接器普遍优胜。

### [零样本视觉分类用鲁棒聚合剔除不一致增强](https://arxiv.org/html/2405.02266v1)

[原榜 New #337](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item337)，`2405.02266v1`。§3 交替更新增强视图的 inlier 权重与测试期特征聚合，用同模型比较普通提示和 test-time prompt 方法。§§4–5/Tables1–3 与 Figure2 依 CLIP backbone、增强及域偏移，更多增强和优化增加成本，标签置信并不证明遇到任意新域可用。

### [共享权重搜索与独立子网实测分别做剪枝选择](https://arxiv.org/html/2405.02267v1)

[原榜 New #338](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item338)，`2405.02267v1`。§3/Fig.1 在 BERT/RoBERTa 用 head 与 FFN 单元掩码训练共享 supernet，按任务质量、大小/延迟求候选 Pareto，再核真正子网络。§4 的任务和机器配置使代理排名可能失配，不把 mask 稀疏等同物理 kernel 加速。

### [DreamScene4D 分解对象形变、相机与世界运动](https://arxiv.org/html/2405.02280v1)

[原榜 New #339](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item339)，`2405.02280v1`。§3/Figs.2–3 由单目视频对象/背景追踪与补全，分别优化物体局部 Gaussians 形变、相机和世界框转换，再用相对尺度重组。§4 的 Kubric/DAVIS、渲染和 2D 点轨迹只验特定数据，缺观测的补全是先验，常见遮挡/运动错误不能当可观测 4D 真值。

### [分布内最优损失仍可能留有域外续写分歧](https://arxiv.org/html/2405.01964v1)

[原榜 Cross #365](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item365)，`2405.01964v1`。§3 比较功能与参数不可辨识性，有限序列模型在零概率前缀处可给不同续写而不改原分布联合概率；近似定义另容许小 KL。受限 PCFG 的规则外推和 ICL 个例说明测法为何要变，不能从这些例子推出大型模型已达到全局最优或学习到唯一规则。

### [多输出校准要显式保存分组和误差定义](https://arxiv.org/html/2405.02225v1)

[原榜 Cross #378](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item378)，`2405.02225v1`。§2 把向量输出、组及有界偏差条件联进相应的后处理更新和有限样本论证。§4 的语言分布和层级分类对照关注不同组和预测集条件的风险，校准集能识别哪些组、目标可行性和部署分布仍限制适用。不能以单一该误差替其他公平指标或真实使用。

### [LTM 补较大代码模型参与测试套件最小化的对照](https://arxiv.org/html/2304.01397v3)

[原榜 Replacement #412](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item412)，`2304.01397v3`。[前一精确版](https://arxiv.org/html/2304.01397v2) 对读。v2 Fig.3 已拆准备与搜索。v3 §§IV–V/TablesII–IV 增加 StarEncoder、CodeLlama-7B 等配置，较重模型的加载时间和故障检出代理可劣于较小 UniXcoder。故障指标为杀变异覆盖，结论限普通 Java 项目和版本，不能外推真实故障发现率或运行成本。

### [DORSal 补编辑场景重绘输入视角的对照](https://arxiv.org/html/2306.08068v3)

[原榜 Replacement #425](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item425)，`2306.08068v3`。[前一精确版](https://arxiv.org/html/2306.08068v2) 对读。v2 已讨论对象 slot、场景编辑和 novel-view，对比 v3 App C.4/Table5 新测试原有输入视角的再现，在 16 个 MultiShapeNet 场景量画质。重现已观察与生成未观察视角是不同条件；不能用这一对照替真实几何或早版已含的新增视角基线。

### [MetaMath 补数值答案 DROP 迁移对照](https://arxiv.org/html/2309.12284v4)

[原榜 Replacement #442](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item442)，`2309.12284v4`。[前一精确版](https://arxiv.org/html/2309.12284v3) 对读。v3 已含双向问题增广和 GSM8K、MATH。v4 后部 Table10 用本来并非数学专项的 DROP 中数值答案子集作零样本测试。只接这一迁移工作点，数据、筛选和答案输出格式不代表全 DROP 或通用数学泛化。

### [AdaRefiner 补指令文本和执行行为分开计数](https://arxiv.org/html/2309.17176v3)

[原榜 Replacement #445](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item445)，`2309.17176v3`。[前一精确版](https://arxiv.org/html/2309.17176v2) 对读。v2 已有游戏代理和奖励/学习曲线；v3 §4.7/Table4 对 500 次采样分别归类建议与执行动作的可行性或合理性。主观游戏判定不能当真实任务准确率，也不改变训练或工具权限。不引用原文任务的危险行为描述。

### [BTR 补不同 passage 数的读者成本与精度对照](https://arxiv.org/html/2310.01329v2)

[原榜 Replacement #446](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item446)，`2310.01329v2`。[前一精确版](https://arxiv.org/html/2310.01329v1) 对读。v1 已二值化 reader 的上下文 token，非 SVDR 的词表 document 索引。v2 新 Appendix Tables7–8 增五次运行的方差与不同 retrieved passages 数的 Atlas/BTR-Atlas 比较；此处只收前后真实有差额的测量，核速度与准确率同上下文，旧两阶段压缩图不当新版机制。

### [Fisher Mask Nodes 补局部与全参数对角 Fisher 的制备比较](https://arxiv.org/html/2403.09891v3)

[原榜 Replacement #514](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item514)，`2403.09891v3`。[前一精确版](https://arxiv.org/html/2403.09891v2) 对读。v2 已有任务合并、质量表和 BERT-Large 的 57.4× 单点。v3 附录 Compute and Efficiency/Tables 2–4 增同 NVIDIA T4 与固定 128 样本下多个模型／任务的时间及单独 FLOPs。原文 Table 3 的 full 指全参数覆盖，§3 的 Fisher 仍是对角近似，和方法只估计局部参数的成本相比较。该差分只量制备，不证明相同合并质量或通用微调净速。

### [文本变量拆分新增人工改写的对照](https://arxiv.org/html/2403.16584v2)

[原榜 Replacement #519](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item519)，`2403.16584v2`。[前一精确版](https://arxiv.org/html/2403.16584v1) 对读。v1 Table1 已用评论主题与情感诊断自动改写。v2 §§4.2–6 把三人两阶段标注／改写与空间投影基线加入同类统计，残留情感的分类器信号也能出现在人工文本。只采用评论、样本和现有分类器这些口径，不据可分类否定每条人工编辑或推出一般去偏能力。

### [GSM1k 新版报告标准与替代提示下的统计检验](https://arxiv.org/html/2405.00332v3)

[原榜 Replacement #555](https://web.archive.org/web/20240506040942id_/https://arxiv.org/list/cs/new#item555)，`2405.00332v3`。[前一精确版](https://arxiv.org/html/2405.00332v2) 对读。v2 已有人辨、人解、早模型及两套提示的结果；v3 附录 D Tables1–2 新增逐模型的 Z-score、p-value，而样本/提示并不首次出现。只作报告透明度的边界变化，逐模型名义 p 值不替多重比较与配对口径，也不识别训练数据污染。

## 5. 缺口与下一步

以下为本窗终态保留项，取得对应原件或解除原停止后，仅定点重开受影响项。

- 腾讯混元整源与已识别同一身份，以及已停止的会议论坛保持未访问。明确授权重开或取得获授权原件时才定点查。
- 现代机构目录所缺的历史日级正文、DeepSeek 早期 API 变更及 SRC 清单中受限分支，继续条件为同期官方发布或能绑定到目标日的版本正文。已取得的 DeepSeek 模型发布工件与 API 宣传分别处理。
- DeepMind 当前 `2405.03689v1` 同族日期页缺 05-06 BJT 可校核的全文。提交落在下一自然日，当前目录日期不代正文，只有该日官方全文、可证日期的归档或同一身份另一原书可重开。
- 外部保留项与范围排除不支持正面证据、Books 采用或无遗漏判断。原榜具名说明和已恢复原件的证据在[侧记](../_sources/daily-20240507/PAPER_NOTES.md)与[来源记录](../_sources/daily-20240507/SOURCE_EVIDENCE.md)。

## 6. 复核

复核者：`/root/weekly_org`，非本日报作者。

结论：通过

独立比对了本窗两份原榜、572 个原始身份的三栏位置、53 篇采用的 arXiv 精确版本及 2 个软件/模型家族，核对 §3、§4 全部 55 对。复核了核心方法、实验条件、相邻版本和代表性排除，含早期 Vibe-Eval、Idefics2 当窗控制、BTR 检索口径、GSM1k 表列、R514 对角 Fisher 范围及 #487 公开先后。实际发现并由作者补入 #487，校正了 R514 基线表述。DeepSeek 固定五月模型工件与主线公开推送、后到论文及 API 兼容自述分开，结论绑定公开 BF16 实现与厂商量化测量各自角色。重新检查固定日源及实际触发的 MLSys 与 Google OpenReview 停点；早目录、用户停止及具名缺原件只在 §5 隔离。

复读 Ch55 和 Ch76 的实际存盘段落、相邻论点、各自精确方法、Git index 及 /root 的写前与写后复核记录。V3、本地 Markdown/锚点、暂存区和工作树空白检查通过。当前约定窗内无剩余可执行工作。

作者校验通过 V3、53 个 arXiv 采用 ID 的原榜位置、13 个本地链接、254 项仓库测试、42 项脚本测试与 Git 空白检查。已逐一检查 53 个采用 ID 当下 arXiv 页面中题目、摘要、注释的撤回／勘误信号。DeepSeek 使用在窗的固定树、推送、文件和实现证据。

两项 Books 的写前和实际写后复核均由 `/root` 通过。Lamina Ch55 在 `阶段专用硬件与可改派余量` 末新增固定错峰、跨副本的旋转错峰和独立 KV 池条件，源标 `SF-2024-ARXIV-2405-01814`。SVDR Ch76 在词表稀疏检索段新增固定文档倒排、联训与候选重排，源标 `SF-2024-ARXIV-2405-01924`。复核覆盖两处实际段落、原证据及相邻论证，Git 索引对象 `7fe9a639c…` 和 `3b3451584…` 核同。Ch55 另有其他任务的并行改动，和本次 Lamina 段均保全。
