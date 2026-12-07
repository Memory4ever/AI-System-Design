# Daily Research — 2024-06-20

**规范：** V3
**窗口：** 2024-06-19 ～ 2024-06-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:47:03+08:00

## 1. 结论

- ArmoRM 把属性打分与挑选当题目标权重拆开。冻结属性读出后，候选共享问题权重，分项得分仍随回答而变，冗长度校正的去相关条件限于给定参照分布。Ch31 已补该读出机制并通过独立写后复核。
- 缓存的三条路径各有限制。CushionCache 改的是低精度模型收到的固定先缀，CItruS 使用已知问题来挑历史状态，Value-Aware pruning 则补上单靠注意质量会漏掉的 Value 范数。这些实验的 W8A8、编码期 cache、单步近似误差和最后任务质量分开。
- τ-bench 的同题多次全部成功按另一分母计，终点状态和副作用另做验收。GLM-4 的论文、原公开模型以及本日训练 demo 是同一家族的不同证据角色。
- 原榜共 536 New、58 Cross、363 Replacement，957 个唯一身份。最终 135 个家族到证据判断（123 New，3 Cross，9 Replacement），38 深入、97 标准；11 个重要修订或后到材料不重复评分。Books 1 项整合、5 项已有覆盖、129 项仅报告。整日已独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) · [当期 News 17:54Z](https://web.archive.org/web/20240618175438id_/https://openai.com/news/) 与 [23:57Z](https://web.archive.org/web/20240618235750id_/https://openai.com/news/) · [API](https://developers.openai.com/api/docs/changelog) · [SDK](https://pypi.org/pypi/openai/json)。 | 受阻 | 两份可读新闻段所见模型/API角色已在早期窗口，1.35.0 首包晚于右界 49 分；没拿到当日 Research 全量切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) · [News](https://www.anthropic.com/news) · [API 版本](https://platform.claude.com/docs/en/release-notes/overview) · [SDK](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 0.28.1 与 0.29.0 夹窗均在窗外。Claude 3.5 Sonnet [06-20T14:03:57Z 原文](https://web.archive.org/web/20240620140357id_/https://www.anthropic.com/news/claude-3-5-sonnet) 已交接。未恢复本日独立技术目录快照。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/page/4/) · [2024 Research](https://research.google/pubs/?category=2024) · [六月博客](https://research.google/blog/2024/06/) · [Gemini](https://ai.google.dev/gemini-api/docs/changelog) · [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | Gemini caching 日记标 06-18、实际 0.7.0 首 wheel 已于北京时间 06-18 分发，窗内无同一 SDK 新工件。磁化正文范围外；无当期完整研究索引。已停同身份 Google / OpenReview 未访问。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) · [当时 Blog 18:30Z](https://web.archive.org/web/20240618183003id_/https://ai.meta.com/blog/) 与 [03:46Z](https://web.archive.org/web/20240619034629id_/https://ai.meta.com/blog/) · [六月工程](https://engineering.fb.com/2024/06/) · Llama3/Cookbook 固定主线。 | 受阻 | FAIR 同期回放实见 Chameleon 等同一研究包，原正式发布在左界之前，当前未见增量。两个固定分支为空，FAIR 当日研究专录未获。 |
| SRC-QWEN | [官方 Blog p7](https://qwenlm.github.io/page/7/) 和 [p8](https://qwenlm.github.io/page/8/)、Qwen1.5 旧仓 ID 与 Qwen-VL 固定主线。 | 已检查 | 两分支当期返回 HTTP200 空，Qwen2 首发等博客记录归前窗，未因现目录回填。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/) · [服务更新](https://api-docs.deepseek.com/updates/) · 作者 V2/Coder/MoE 固定分支、[原 V2 报告公开更改](https://github.com/deepseek-ai/DeepSeek-V2/commit/c15bff20d971ef3c1bc23ba44800fe5a74f3a4ba)。 | 受阻 | V2 PDF 新旧对读仅有权重吸收的改字及分页，没有新机制。Coder-V2 N68 已有更早正文，arXiv 同核不重复。缺历史 Research 当日完整切片。 |
| SRC-MOONSHOT | [平台文章](https://platform.kimi.com/blog) · [版本日志](https://platform.kimi.com/blog/posts/changelog) 05-29 至 06-28 · [组织源](https://github.com/MoonshotAI)，Cookbook 和旧 GitHub 主线。 | 受阻 | 两分支 200 空与可见日志目标窗无条目，历史研究完整当日页缺。 |
| SRC-TENCENT-HUNYUAN | 用户指定整个来源及明确相同身份停止。 | 受阻 | 无访问。用户恢复指定范围或提供可读获准原件后打开对应事项。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) · [News p3](https://www.zhipuai.cn/zh/news?page=3) · [Release](https://docs.z.ai/release-notes/new-released)，GLM-4/ChatGLM3/CogVideo/CogVLM2 固定分支。 | 受阻 | GLM-4 报告后到证据与本日 demo patch 分开，#155 同旧公开 PR 的 main 合入；ChatGLM3 checkpoint 先证 fork，两个 Cog 固定主线为空。旧 Research 日切未得。 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research) · [论文目录](https://seed.bytedance.com/en/public_papers) 与 type1/2 offsets 0/20/40/60 · [发布文档](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh) · [组织](https://github.com/ByteDance-Seed)。 | 受阻 | 47/52 篇论文、2/31 篇博客。ID153 SD-Eval 本日编目标签，首实际正文/工件另一时钟；DecoupleQ 当日只配置文档。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) · [六月 Qianfan 官方日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) · [Qianfan SDK](https://pypi.org/pypi/qianfan/json) · [ERNIE SDK](https://pypi.org/pypi/erniebot/json) 与 ERNIE 固定分支。 | 受阻 | 无窗内 PyPI 新包，ERNIE 固定分支 200 空。维护页可见段无新机制，缺技术研究目录当日快照。 |
| SRC-XIAOMI-MIMO | [研究](https://mimo.xiaomi.com/)及[原版本](https://arxiv.org/abs/2505.07608v1)的时间。 | 不适用 | 初代公开落 2025 年，本窗早于该系列。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog) · [中文](https://www.minimaxi.com/blog) 及两语 News p8–10 · [Agent Tech](https://agent.minimax.io/docs/techblog) · [作者组织](https://github.com/MiniMax-AI)。 | 受阻 | 两种第 10 页无条目，已见最早卡片比目标晚，未得本日完整研究历史。 |
| SRC-ARXIV | [02:02:26Z 实际原榜](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new) · [15:11:14Z 同榜](https://web.archive.org/web/20240619151114id_/https://arxiv.org/list/cs/new) · DataCite、OAI、旧榜查询止点见旁证。 | 已检查 | 536 New、58 Cross、363 Replacement，共 957 个身份。Juneteenth 按美国东部日期安排与本北京时间窗口边界不同。 |
| 表外：[NVIDIA Nemotron-4](https://research.nvidia.com/publication/2024-06_nemotron-4-340b) | 只追本轮具名家族，分 06-14 官方工件及对应 .11704v1 报告角色。 | 已检查 | 当前无该身份后到的可证机制。未展开周级软件范围。 |

[原始来源范围与证据](../_sources/daily-20240620/SOURCE_EVIDENCE.md) · [精确论文、版本和筛选](../_sources/daily-20240620/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [示例选择需把输入语言层级与输出相似度分开](https://arxiv.org/html/2406.11890v1) | 2024-06-19 | 示例选择需把输入语言层级与输出相似度分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MoSLoRA 在低秩因子之间学习坐标混合](https://arxiv.org/html/2406.11909v1) | 2024-06-19 | MoSLoRA 在低秩因子之间学习坐标混合。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [REPOEXEC 分看可运行性、依赖使用和测试覆盖](https://arxiv.org/html/2406.11927v1) | 2024-06-19 | REPOEXEC 分看可运行性、依赖使用和测试覆盖。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [代码模型的注意与表征不能互相替代](https://arxiv.org/html/2406.11930v1) | 2024-06-19 | 代码模型的注意与表征不能互相替代。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [代码优化比较保留输入实现及反复搜索预算](https://arxiv.org/html/2406.11935v1) | 2024-06-19 | 代码优化比较保留输入实现及反复搜索预算。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Arena-Hard 后到稿补相近人群、随机采样与裁判组合对照](https://arxiv.org/html/2406.11939v1) | 2024-06-19 | Arena-Hard 后到稿补相近人群、随机采样与裁判组合对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Transcoder 将状态激活与固定读写方向分开归因](https://arxiv.org/html/2406.11944v1) | 2024-06-19 | Transcoder 将状态激活与固定读写方向分开归因。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 · WORLDVIEW-REPRESENTATION · [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#解释模型也有自己的-faithfulness-budget) |
| [对话 planner 的每轮动作可与逐 token 文本读出拆分](https://arxiv.org/html/2406.11978v1) | 2024-06-19 | 对话 planner 的每轮动作可与逐 token 文本读出拆分。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [延迟嵌入衡量模型状态是否保留足够的动力学信息](https://arxiv.org/html/2406.11993v1) | 2024-06-19 | 延迟嵌入衡量模型状态是否保留足够的动力学信息。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CushionCache 使用可训练先缀缓和量化激活异常值](https://arxiv.org/html/2406.12016v1) | 2024-06-19 | CushionCache 使用可训练先缀缓和量化激活异常值。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [CItruS 在长文分块读写时保问题相关缓存](https://arxiv.org/html/2406.12018v1) | 2024-06-19 | CItruS 在长文分块读写时保问题相关缓存。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Self-MoE 将自造专业数据与采样后路由分开](https://arxiv.org/html/2406.12034v1) | 2024-06-19 | Self-MoE 将自造专业数据与采样后路由分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [选项重排拆出能力与位置敏感性](https://arxiv.org/html/2406.12043v1) | 2024-06-19 | 选项重排拆出能力与位置敏感性。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ARTIST 分开生成文字字形结构和图像外观](https://arxiv.org/html/2406.12044v1) | 2024-06-19 | ARTIST 分开生成文字字形结构和图像外观。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [τ-bench 把重复全部成功和数据库最终条件分别验证](https://arxiv.org/html/2406.12045v1) | 2024-06-19 | τ-bench 把重复全部成功和数据库最终条件分别验证。3 + 3 + 2 = 8 | 深入完成 | 已有覆盖 · PLATFORM-EVALUATION-SYSTEM · [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-passk-到-passk能力覆盖与重复可靠性不是同一问题) |
| [反思数据分别训练先验答题和检查修正](https://arxiv.org/html/2406.12050v1) | 2024-06-19 | 反思数据分别训练先验答题和检查修正。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [内部置信预测需要检查跨分布与不同真值定义](https://arxiv.org/html/2406.12053v1) | 2024-06-19 | 内部置信预测需要检查跨分布与不同真值定义。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [后置控制专家组合而不抹掉潜在快捷特征](https://arxiv.org/html/2406.12060v1) | 2024-06-19 | 后置控制专家组合而不抹掉潜在快捷特征。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [联合通道、层和块剪枝须保实测延迟约束](https://arxiv.org/html/2406.12079v1) | 2024-06-19 | 联合通道、层和块剪枝须保实测延迟约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DistillNeRF 分开稀疏几何重建和冻结语义特征](https://arxiv.org/html/2406.12095v1) | 2024-06-19 | DistillNeRF 分开稀疏几何重建和冻结语义特征。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [扩散附加条件的离线奖励要区分基础模型与条件学习](https://arxiv.org/html/2406.12120v1) | 2024-06-19 | 扩散附加条件的离线奖励要区分基础模型与条件学习。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [可逆 3D 变形由受限二维变形按约束组合](https://arxiv.org/html/2406.12121v1) | 2024-06-19 | 可逆 3D 变形由受限二维变形按约束组合。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [序贯决策将生成候选、有限搜索和价值测量分开](https://arxiv.org/html/2406.12125v1) | 2024-06-19 | 序贯决策将生成候选、有限搜索和价值测量分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [由有限匹配得到对照端点再训练生成与编辑](https://arxiv.org/html/2406.12140v1) | 2024-06-19 | 由有限匹配得到对照端点再训练生成与编辑。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [局部归因要和可调低信噪比的反证并测](https://arxiv.org/html/2406.12150v1) | 2024-06-19 | 局部归因要和可调低信噪比的反证并测。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [因果推断的受控数据须拆开语句位置捷径](https://arxiv.org/html/2406.12158v1) | 2024-06-19 | 因果推断的受控数据须拆开语句位置捷径。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [表示几何扰动与下游预测变化要独立测读](https://arxiv.org/html/2406.12159v1) | 2024-06-19 | 表示几何扰动与下游预测变化要独立测读。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [BPO 把更新策略与刚取得标签的行为模型绑定](https://arxiv.org/html/2406.12168v1) | 2024-06-19 | BPO 把更新策略与刚取得标签的行为模型绑定。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [先蒸馏到排序器再监督大候选检索](https://arxiv.org/html/2406.12169v1) | 2024-06-19 | 先蒸馏到排序器再监督大候选检索。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [离线偏好 RL 的难度依实例覆盖而不是平均分](https://arxiv.org/html/2406.12205v1) | 2024-06-19 | 离线偏好 RL 的难度依实例覆盖而不是平均分。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [演化式模型合并评价整套权重候选而非训练均衡自动得](https://arxiv.org/html/2406.12208v1) | 2024-06-19 | 演化式模型合并评价整套权重候选而非训练均衡自动得。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [语音接口保持同 encoder 后再核读出与聚合](https://arxiv.org/html/2406.12209v1) | 2024-06-19 | 语音接口保持同 encoder 后再核读出与聚合。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [并行混合层能用两层关联结构描述但受能量假设](https://arxiv.org/html/2406.12220v1) | 2024-06-19 | 并行混合层能用两层关联结构描述但受能量假设。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [知识反馈的事实跨度与 on-policy token 权重分别验](https://arxiv.org/html/2406.12221v1) | 2024-06-19 | 知识反馈的事实跨度与 on-policy token 权重分别验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [微调的指令向量诊断区分保留指令与保留任务表现](https://arxiv.org/html/2406.12227v1) | 2024-06-19 | 微调的指令向量诊断区分保留指令与保留任务表现。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MCSD 的融合块与缓存执行条件各自测量](https://arxiv.org/html/2406.12230v1) | 2024-06-19 | MCSD 的融合块与缓存执行条件各自测量。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视听语音监督同步时间轴但最终读口保持视觉](https://arxiv.org/html/2406.12233v1) | 2024-06-19 | 视听语音监督同步时间轴但最终读口保持视觉。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [近似采样误差进入随机探索的 regret 界](https://arxiv.org/html/2406.12241v1) | 2024-06-19 | 近似采样误差进入随机探索的 regret 界。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [TroL 重读中层表示的路由需要独立计算预算](https://arxiv.org/html/2406.12246v1) | 2024-06-19 | TroL 重读中层表示的路由需要独立计算预算。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Lifelong prompt 迁移先比较相似性与负迁移条件](https://arxiv.org/html/2406.12251v1) | 2024-06-19 | Lifelong prompt 迁移先比较相似性与负迁移条件。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [表格推理先挖候选关系再核是否定位到支持](https://arxiv.org/html/2406.12269v1) | 2024-06-19 | 表格推理先挖候选关系再核是否定位到支持。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SlotSSM 固定槽数量和槽内时钟分别承载历史](https://arxiv.org/html/2406.12272v1) | 2024-06-19 | SlotSSM 固定槽数量和槽内时钟分别承载历史。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 · MODEL-LONG-CONTEXT · [Ch22](../../../../books/part-02-model/22-long-context.md#固定预算查询时点与训练信用) |
| [VoCo-LLaMA 将视觉 token 压缩到指定语言读口](https://arxiv.org/html/2406.12275v1) | 2024-06-19 | VoCo-LLaMA 将视觉 token 压缩到指定语言读口。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [事实探针分开问法敏感性、一致性与准确率](https://arxiv.org/html/2406.12277v1) | 2024-06-19 | 事实探针分开问法敏感性、一致性与准确率。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TD 的新近样本解释依 return 估计器和更新路径](https://arxiv.org/html/2406.12284v1) | 2024-06-19 | TD 的新近样本解释依 return 估计器和更新路径。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [CoT 神经元干预需和普通位置/随机改动匹配](https://arxiv.org/html/2406.12288v1) | 2024-06-19 | CoT 神经元干预需和普通位置/随机改动匹配。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [快慢协作生成须在同一分工预算比较](https://arxiv.org/html/2406.12295v1) | 2024-06-19 | 快慢协作生成须在同一分工预算比较。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Immiscible Diffusion 训练期重配同一批噪声和数据](https://arxiv.org/html/2406.12303v1) | 2024-06-19 | Immiscible Diffusion 训练期重配同一批噪声和数据。3 + 3 + 2 = 8 | 深入完成 | 已有覆盖 · MULTIMODAL-GENERATIVE-PARADIGMS · [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正) |
| [不完整条件的判定应与工具成功率拆开](https://arxiv.org/html/2406.12307v1) | 2024-06-19 | 不完整条件的判定应与工具成功率拆开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Mixture of Scales 把动态尺度开销带回二值化推理](https://arxiv.org/html/2406.12311v1) | 2024-06-19 | Mixture of Scales 把动态尺度开销带回二值化推理。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [结构剪枝比较要保前置训练与设备峰值约束](https://arxiv.org/html/2406.12315v1) | 2024-06-19 | 结构剪枝比较要保前置训练与设备峰值约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PRePair 先做逐答推理再进入配对评判](https://arxiv.org/html/2406.12319v1) | 2024-06-19 | PRePair 先做逐答推理再进入配对评判。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [多模态自动试题生成还要独立核评价是否有效](https://arxiv.org/html/2406.12321v1) | 2024-06-19 | 多模态自动试题生成还要独立核评价是否有效。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [代码理解测量需区分复述、输出和跨行状态跟踪](https://arxiv.org/html/2406.12326v1) | 2024-06-19 | 代码理解测量需区分复述、输出和跨行状态跟踪。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [长文内动态证据替换需保读到证据与推断链](https://arxiv.org/html/2406.12331v1) | 2024-06-19 | 长文内动态证据替换需保读到证据与推断链。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [同义提示的一致性和总质量分别度量](https://arxiv.org/html/2406.12334v1) | 2024-06-19 | 同义提示的一致性和总质量分别度量。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [KV 裁剪融合 attention 强度与 Value 规模代理](https://arxiv.org/html/2406.12335v1) | 2024-06-19 | KV 裁剪融合 attention 强度与 Value 规模代理。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 · INFER-KV-CACHE · [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-不能只看-attention-mass) |
| [Dense retriever 的梯度累积与负样本任务分母需同时固定](https://arxiv.org/html/2406.12356v1) | 2024-06-19 | Dense retriever 的梯度累积与负样本任务分母需同时固定。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [元强化学习区分采样轨迹长度和适应历史可用性](https://arxiv.org/html/2406.12359v1) | 2024-06-19 | 元强化学习区分采样轨迹长度和适应历史可用性。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [合成图像的像素质量不能代替自监督表征质量](https://arxiv.org/html/2406.12368v1) | 2024-06-19 | 合成图像的像素质量不能代替自监督表征质量。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GW-MoE 对专家路由不确定性另取受限共享读口](https://arxiv.org/html/2406.12375v1) | 2024-06-19 | GW-MoE 对专家路由不确定性另取受限共享读口。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [从任务说明生成适配器需保留新任务和既知任务对照](https://arxiv.org/html/2406.12382v1) | 2024-06-19 | 从任务说明生成适配器需保留新任务和既知任务对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Falcon 图索引放宽候选扩展后的同步边界](https://arxiv.org/html/2406.12385v1) | 2024-06-19 | Falcon 图索引放宽候选扩展后的同步边界。3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [合成数据质量需要分离缺陷类型与学习结果](https://arxiv.org/html/2406.12397v1) | 2024-06-19 | 合成数据质量需要分离缺陷类型与学习结果。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [把相对事实偏好拆成更小的独立验证单位](https://arxiv.org/html/2406.12416v1) | 2024-06-19 | 把相对事实偏好拆成更小的独立验证单位。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PSLM 让文本与多股语音 token 流按不同节奏生成](https://arxiv.org/html/2406.12428v1) | 2024-06-19 | PSLM 让文本与多股语音 token 流按不同节奏生成。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [同质检索工具选择须计选择器成本和任务标签](https://arxiv.org/html/2406.12429v1) | 2024-06-19 | 同质检索工具选择须计选择器成本和任务标签。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PlanRAG 在检索前规划所需的证据类型](https://arxiv.org/html/2406.12430v1) | 2024-06-19 | PlanRAG 在检索前规划所需的证据类型。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视觉对照借跨视角循环一致性限制匹配](https://arxiv.org/html/2406.12441v1) | 2024-06-19 | 视觉对照借跨视角循环一致性限制匹配。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AoT 将推理中间题表示重述为更短的普通问题](https://arxiv.org/html/2406.12442v1) | 2024-06-19 | AoT 将推理中间题表示重述为更短的普通问题。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Schrödinger bridge 规划区分条件路径和可执行约束](https://arxiv.org/html/2406.12458v1) | 2024-06-19 | Schrödinger bridge 规划区分条件路径和可执行约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [知识编辑需区分命题触发、局部性和改写泛化](https://arxiv.org/html/2406.12468v1) | 2024-06-19 | 知识编辑需区分命题触发、局部性和改写泛化。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DENI 区分初始化噪声、延迟 ensemble 和真实后验差异](https://arxiv.org/html/2406.12471v1) | 2024-06-19 | DENI 区分初始化噪声、延迟 ensemble 和真实后验差异。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [轻量段落检索按固定检索预算复核多文档摘要](https://arxiv.org/html/2406.12494v1) | 2024-06-19 | 轻量段落检索按固定检索预算复核多文档摘要。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [生成代码偏好需分别验证正确性和效率](https://arxiv.org/html/2406.12502v1) | 2024-06-19 | 生成代码偏好需分别验证正确性和效率。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [可解释时间序列评价需检验解释能否辅助给出有意义的改动](https://arxiv.org/html/2406.12507v1) | 2024-06-19 | 可解释时间序列评价需检验解释能否辅助给出有意义的改动。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [执行高效的树近似需要另计模型及可解释损失](https://arxiv.org/html/2406.12531v1) | 2024-06-19 | 执行高效的树近似需要另计模型及可解释损失。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [主动检索比较须固定生成控制与相同证据库](https://arxiv.org/html/2406.12534v1) | 2024-06-19 | 主动检索比较须固定生成控制与相同证据库。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [动作蒸馏用多专家近似扩散策略的多模态输出](https://arxiv.org/html/2406.12538v1) | 2024-06-19 | 动作蒸馏用多专家近似扩散策略的多模态输出。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [P-Tailor 用专长 LoRA 组合而不把人格标签当真实心理](https://arxiv.org/html/2406.12548v1) | 2024-06-19 | P-Tailor 用专长 LoRA 组合而不把人格标签当真实心理。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [逆向动力模型的增强只在可信状态分布内使用](https://arxiv.org/html/2406.12550v1) | 2024-06-19 | 逆向动力模型的增强只在可信状态分布内使用。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [RichRAG 将问题拆解和可用片段覆盖分别优化](https://arxiv.org/html/2406.12566v1) | 2024-06-19 | RichRAG 将问题拆解和可用片段覆盖分别优化。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MOYU 将极端激活的形成机制与功能证据分开](https://arxiv.org/html/2406.12569v1) | 2024-06-19 | MOYU 将极端激活的形成机制与功能证据分开。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [动态数学集把生成题可核验和泄露标签分开](https://arxiv.org/html/2406.12572v1) | 2024-06-19 | 动态数学集把生成题可核验和泄露标签分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [联邦扩散要区分客户端偏移和训练信息交换](https://arxiv.org/html/2406.12575v1) | 2024-06-19 | 联邦扩散要区分客户端偏移和训练信息交换。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [token ensemble 将候选词视作读取联合信号的分类](https://arxiv.org/html/2406.12585v1) | 2024-06-19 | token ensemble 将候选词视作读取联合信号的分类。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Restorer 的统一参数需要保不同退化条件的独立回归](https://arxiv.org/html/2406.12587v1) | 2024-06-19 | Restorer 的统一参数需要保不同退化条件的独立回归。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PromptDSI 新文档学习区分可读索引和旧 ID 保留](https://arxiv.org/html/2406.12593v1) | 2024-06-19 | PromptDSI 新文档学习区分可读索引和旧 ID 保留。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [低冗余后训练需要把采样训练量和最终偏好分开核](https://arxiv.org/html/2406.12606v1) | 2024-06-19 | 低冗余后训练需要把采样训练量和最终偏好分开核。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [无偏置 ReLU 网络可在线性极限中出现特殊条件](https://arxiv.org/html/2406.12615v1) | 2024-06-19 | 无偏置 ReLU 网络可在线性极限中出现特殊条件。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [以人口快照反推扩散能量需要固定计算和可辨识假设](https://arxiv.org/pdf/2406.12616v1) | 2024-06-19 | 以人口快照反推扩散能量需要固定计算和可辨识假设。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [模型相似度依所选内部读出和外部行为](https://arxiv.org/html/2406.12620v1) | 2024-06-19 | 模型相似度依所选内部读出和外部行为。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SeTAR 的低秩近似用在 OOD 检测的受限位置](https://arxiv.org/html/2406.12629v1) | 2024-06-19 | SeTAR 的低秩近似用在 OOD 检测的受限位置。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [按场景约束评价代码时应同时保程序可执行性](https://arxiv.org/html/2406.12635v1) | 2024-06-19 | 按场景约束评价代码时应同时保程序可执行性。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [规划先消解欠定请求再比较普通方案正确](https://arxiv.org/html/2406.12639v1) | 2024-06-19 | 规划先消解欠定请求再比较普通方案正确。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [隐含证据基准分找出线索与组成正确结论](https://arxiv.org/html/2406.12641v1) | 2024-06-19 | 隐含证据基准分找出线索与组成正确结论。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [概念解释的概率需要和有标签或人工对照校准](https://arxiv.org/html/2406.12649v1) | 2024-06-19 | 概念解释的概率需要和有标签或人工对照校准。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [图像 caption 的细节量和幻觉比例不应合并](https://arxiv.org/html/2406.12663v1) | 2024-06-19 | 图像 caption 的细节量和幻觉比例不应合并。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [生成前估计知识需区分已知事实与是否会按条件给出](https://arxiv.org/html/2406.12673v1) | 2024-06-19 | 生成前估计知识需区分已知事实与是否会按条件给出。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MAGIC 将生成式校正规则作为受限候选辅助](https://arxiv.org/html/2406.12692v1) | 2024-06-19 | MAGIC 将生成式校正规则作为受限候选辅助。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AGLA 分看全局画面读取与相关区域注意](https://arxiv.org/html/2406.12718v1) | 2024-06-19 | AGLA 分看全局画面读取与相关区域注意。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [表格问答的行列变化和真实语义正确分别对账](https://arxiv.org/html/2406.12719v1) | 2024-06-19 | 表格问答的行列变化和真实语义正确分别对账。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [模型堆叠的自蒸馏受语种和教师可用性约束](https://arxiv.org/html/2406.12739v1) | 2024-06-19 | 模型堆叠的自蒸馏受语种和教师可用性约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [多图理解区分纯感知、物体关系与跨图多跳](https://arxiv.org/html/2406.12742v1) | 2024-06-19 | 多图理解区分纯感知、物体关系与跨图多跳。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OlympicArena 将跨学科总分按证据读口拆开](https://arxiv.org/html/2406.12753v1) | 2024-06-19 | OlympicArena 将跨学科总分按证据读口拆开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [组合识别需要分别检验属性、对象和组合](https://arxiv.org/html/2406.12757v1) | 2024-06-19 | 组合识别需要分别检验属性、对象和组合。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [模拟存算梯度的偏置与硬件写入非对称性相关](https://arxiv.org/html/2406.12774v1) | 2024-06-19 | 模拟存算梯度的偏置与硬件写入非对称性相关。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [多跳问答要定位延迟使用中间事实而非只看最终错](https://arxiv.org/html/2406.12775v1) | 2024-06-19 | 多跳问答要定位延迟使用中间事实而非只看最终错。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [UBENCH 分离题目不确定和回答模型的过度自信](https://arxiv.org/html/2406.12784v1) | 2024-06-19 | UBENCH 分离题目不确定和回答模型的过度自信。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [学习能量函数区分样例内推断和参数长期学习](https://arxiv.org/html/2406.12785v1) | 2024-06-19 | 学习能量函数区分样例内推断和参数长期学习。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GLM-4 后到技报把长上下文、对齐与工具测量分开](https://arxiv.org/html/2406.12793v1) | 2024-06-19 | GLM-4 后到技报把长上下文、对齐与工具测量分开。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [纯探索在 POMDP 中的观测熵效果受可观察性约束](https://arxiv.org/html/2406.12795v1) | 2024-06-19 | 纯探索在 POMDP 中的观测熵效果受可观察性约束。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [同任务难易关系需在同模型和真值条件下复核](https://arxiv.org/html/2406.12809v1) | 2024-06-19 | 同任务难易关系需在同模型和真值条件下复核。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [受约束扩散的训练坐标与最终投影成本分开](https://arxiv.org/html/2406.12816v1) | 2024-06-19 | 受约束扩散的训练坐标与最终投影成本分开。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [多语指令数据对比先校验评价集本身](https://arxiv.org/html/2406.12822v1) | 2024-06-19 | 多语指令数据对比先校验评价集本身。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [给出检索文档时要区分外部事实和参数知识矛盾](https://arxiv.org/html/2406.12824v1) | 2024-06-19 | 给出检索文档时要区分外部事实和参数知识矛盾。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [概率推理题区分正确计算与可重复抽样](https://arxiv.org/html/2406.12830v1) | 2024-06-19 | 概率推理题区分正确计算与可重复抽样。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VIA 将视频编辑的时空内容与局部修改分别控制](https://arxiv.org/html/2406.12831v1) | 2024-06-19 | VIA 将视频编辑的时空内容与局部修改分别控制。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LaMDA 以谱分解选低维适配坐标](https://arxiv.org/html/2406.12832v1) | 2024-06-19 | LaMDA 以谱分解选低维适配坐标。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LayerMerge 的剪深需要和跨层融合误差分别评价](https://arxiv.org/html/2406.12837v1) | 2024-06-19 | LayerMerge 的剪深需要和跨层融合误差分别评价。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [扩散设计比较需要固定学习和抽样变量](https://arxiv.org/html/2406.12839v1) | 2024-06-19 | 扩散设计比较需要固定学习和抽样变量。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [ArmoRM 先拟合属性再以问题条件给共同权重](https://arxiv.org/html/2406.12845v1) | 2024-06-19 | ArmoRM 先拟合属性再以问题条件给共同权重。3 + 3 + 2 = 8 | 深入完成 | 整合 · TRAIN-RLHF · [Ch31](../../../../books/part-04-training-system/31-rlhf.md#标量读出与胜率识别) |
| [长视频证据读口比较原帧和检索文档的双遗漏](https://arxiv.org/html/2406.12846v1) | 2024-06-19 | 长视频证据读口比较原帧和检索文档的双遗漏。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [翻译等变的 Transformer NP 仍受核与边界条件影响](https://arxiv.org/html/2406.12409v1) | 2024-06-19 | 翻译等变的 Transformer NP 仍受核与边界条件影响。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [贝叶斯数据选择将信息增益与下游任务分布绑定](https://arxiv.org/html/2406.12560v1) | 2024-06-19 | 贝叶斯数据选择将信息增益与下游任务分布绑定。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [镜像流偏置依可分数据、参数几何和时间极限](https://arxiv.org/html/2406.12763v1) | 2024-06-19 | 镜像流偏置依可分数据、参数几何和时间极限。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Critical momenta 修订补二次收敛及非自适应对照](https://arxiv.org/html/2307.09638v2) | 2024-06-19 | Critical momenta 修订补二次收敛及非自适应对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ML-Bench 补固定代码任务的人群与失败分析](https://arxiv.org/html/2311.09835v4) | 2024-06-19 | ML-Bench 补固定代码任务的人群与失败分析。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [TOVA 修订量化压缩、可接 batch 与总吞吐的分离](https://arxiv.org/html/2401.06104v2) | 2024-06-19 | TOVA 修订量化压缩、可接 batch 与总吞吐的分离。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [浅层 ICL 修订分解位置、输入嵌入及 attention mask](https://arxiv.org/html/2402.00743v2) | 2024-06-19 | 浅层 ICL 修订分解位置、输入嵌入及 attention mask。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LoRA-drop 修订新增同种子重要性顺序的直接对照](https://arxiv.org/html/2402.07721v2) | 2024-06-19 | LoRA-drop 修订新增同种子重要性顺序的直接对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [复合指令修订将同量数据选择与范围外评测分离](https://arxiv.org/html/2404.15846v2) | 2024-06-19 | 复合指令修订将同量数据选择与范围外评测分离。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [OccamLLM 修订更正相对误差读法和普通数学对照](https://arxiv.org/html/2406.06576v2) | 2024-06-19 | OccamLLM 修订更正相对误差读法和普通数学对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DCLM 更正 RefinedWeb 实际文档计数单位](https://arxiv.org/html/2406.11794v2) | 2024-06-19 | DCLM 更正 RefinedWeb 实际文档计数单位。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Score Matching 修订加入有限宽度、维度和图像的反侧比较](https://arxiv.org/html/2305.09605v2) | 2024-06-19 | Score Matching 修订加入有限宽度、维度和图像的反侧比较。重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [示例选择需把输入语言层级与输出相似度分开](https://arxiv.org/html/2406.11890v1)

[原榜 New #40](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item40)，精确 `2406.11890v1`。§§3.1–3.4/4–5。用 BERT 不同层的相似度代理调用自学选择，另用输出相似度与示例训练基线对照。词面/结构/高阶语义是解释性标签，层读口不认证真实因果；作者固定模型与部分任务不能推广所有提示。仅报告，保原文所测条件和反例。

### [MoSLoRA 在低秩因子之间学习坐标混合](https://arxiv.org/html/2406.11909v1)

[原榜 New #51](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item51)，精确 `2406.11909v1`。§§2.1–3.3/4.1–4.3、Fig.1/Tables 1–3。两组子空间之间增加小型可学 mixer，部署在线性乘法里可并入一侧；乘积仍受秩 r 约束。混合器初始化、相同 rank 下实际训练及跨任务质量要分别核，已有 adapter 之间的混合是另一机制。仅报告，保原文所测条件和反例。

### [REPOEXEC 分看可运行性、依赖使用和测试覆盖](https://arxiv.org/html/2406.11927v1)

[原榜 New #64](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item64)，精确 `2406.11927v1`。§§3.2–3.3/5.1–5.3。以仓库可见依赖和可运行测试评价普通补全，区分独立代码是否输出正确、是否沿允许依赖、测试是否覆盖边缘情形。测试与项目抽取会影响能力观察，限固定维护任务，不作任意仓库执行或安全结论。仅报告，保原文所测条件和反例。

### [代码模型的注意与表征不能互相替代](https://arxiv.org/html/2406.11930v1)

[原榜 New #67](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item67)，精确 `2406.11930v1`。§§3.1–3.3/4.1–4.2。对受控 code tokenizer、依赖与数据，分别读 head attention 和 hidden-state probe，按变量结构和代码要素看预测差。被线性读到的关系与模型是否在生成时使用分开，审计限受测代码/模型。仅报告，保原文所测条件和反例。

### [代码优化比较保留输入实现及反复搜索预算](https://arxiv.org/html/2406.11935v1)

[原榜 New #71](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item71)，精确 `2406.11935v1`。§§3–5、T1。比较固定测试上的迭代改写与从题意另提实现。分别检查编译、测试通过、速度以及可用样例预算；不同编译器选项和正确性覆盖不等同真实长尾输入，不外推生产运行。仅报告，保原文所测条件和反例。

### [Arena-Hard 后到稿补相近人群、随机采样与裁判组合对照](https://arxiv.org/html/2406.11939v1)

[原榜 New #73](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item73)，精确 `2406.11939v1`。[作者 04-19 公告](https://web.archive.org/web/20240422123103id_/https://lmsys.org/blog/2024-04-19-arena-hard/)已披露 BenchBuilder 聚类、过滤、500 prompts 和基线裁判。v1 §§6.3–6.5/Tables 3–5 专取相近英文 Hard 票、两组同样大小随机样本和组合裁判的新增对照。候选提示的人群选择与单、双位置裁决是两个独立对照；固定 snapshot 的一致不能认证广泛人类偏好。只在已证增量使用当前稿。仅报告，保原文所测条件和反例。

### [Transcoder 将状态激活与固定读写方向分开归因](https://arxiv.org/html/2406.11944v1)

[原榜 New #76](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item76)，精确 `2406.11944v1`。§§3.1–3.2、4.1–4.3、Fig.1。用宽稀疏 MLP 预测原 MLP 输出，把源 feature 的输入相关激活与固定 encoder/decoder 方向的读写关系分开，原模型中可独立检验。盲解释及 GPT2 small 的 greater-than 是局部案例；重构误差和裁剪后的弱路径不能由解释可读抹掉。Ch5 已有 replacement model 和 faithfulness 定量契约。已有覆盖见 [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#解释模型也有自己的-faithfulness-budget)。

### [对话 planner 的每轮动作可与逐 token 文本读出拆分](https://arxiv.org/html/2406.11978v1)

[原榜 New #80](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item80)，精确 `2406.11978v1`。§§3–5/Fig.1/T1。先学每轮有限动作隐码及映射，原语言模型负责该轮文字，planner 另接受普通对话互动回报。Sotopia 配对任务和评估采样有限，不能授真实用户意图或权限。仅报告，保原文所测条件和反例。

### [延迟嵌入衡量模型状态是否保留足够的动力学信息](https://arxiv.org/html/2406.11993v1)

[原榜 New #84](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item84)，精确 `2406.11993v1`。§§2.1/3–4。以原作者非线性系统和生成的观测序列检验延迟表示的可重建性，单步预测与可建立状态表示并列。有限噪声、样本与流形坐标影响测量，不能推广任意序列模型。仅报告，保原文所测条件和反例。

### [CushionCache 使用可训练先缀缓和量化激活异常值](https://arxiv.org/html/2406.12016v1)

[原榜 New #90](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item90)，精确 `2406.12016v1`。§§4.1–4.2/5–6、Table 1。以 greedy 搜固定离散先缀并可做量化感知微调，初始额外 KV 供模型读。在作者 W8A8 配置则比较误差、质量和搜索成本。它改运行输入/注意分布，不是无信息损失量化；prefix 身份/cache 负担和域外校准另验。仅报告，保原文所测条件和反例。

### [CItruS 在长文分块读写时保问题相关缓存](https://arxiv.org/html/2406.12018v1)

[原榜 New #91](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item91)，精确 `2406.12018v1`。§§4.1–4.3/5–6、Fig.5/Tables 1–3。逐块编码，按已知最终问题取舍独立或共享 cache；标准 CSE 用当前上下文，问题未知时不能照搬。独立 cache 的编码期容量大致 doubled，不等固定 final cap 两个阶段均相等；QA、needle、困惑度和实际延迟分开。仅报告，保原文所测条件和反例。

### [Self-MoE 将自造专业数据与采样后路由分开](https://arxiv.org/html/2406.12034v1)

[原榜 New #102](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item102)，精确 `2406.12034v1`。§§3.1–3.2/4.1–4.7、Tables 2–4。同基座由种子域合成专业数据并小幅适配，后训练 routing 区分领域，检验源域和未目标域以及增加专家。合成质量、常驻专家和调用成本分别估，局部收益不等通用学习生成。仅报告，保原文所测条件和反例。

### [选项重排拆出能力与位置敏感性](https://arxiv.org/html/2406.12043v1)

[原榜 New #108](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item108)，精确 `2406.12043v1`。§§3.1–3.3/4 表。保选项内容相同，改变位置并计算等级型得分与现有准确率，比较显式推理或简单转序。内容/位置联合偏差与次序规则限制读数；不是人类偏好的替代。仅报告，保原文所测条件和反例。

### [ARTIST 分开生成文字字形结构和图像外观](https://arxiv.org/html/2406.12044v1)

[原榜 New #109](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item109)，精确 `2406.12044v1`。§§3.1–3.3/4。先表示表达的字形和布局，再让图像扩散补风格和场景；在普通文字图像用 OCR/外观相似等各自指标评价。字体、提示词和脚本覆盖有限，识别正确不能替代视觉一致或排版。仅报告，保原文所测条件和反例。

### [τ-bench 把重复全部成功和数据库最终条件分别验证](https://arxiv.org/html/2406.12045v1)

[原榜 New #110](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item110)，精确 `2406.12045v1`。§§3–5、Eq.1/Figs.3–4/T3。只取零外部权限的普通模拟。工具/用户模型和数据库每轮按任务重置，验证目标状态及指定输出；用相同题不同运行的全成功组合量与至少一次成功分开。侧效应、受限执行器与真实用户不由最终状态证明。Ch66 已有两套分母和状态/重复读口。已有覆盖见 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-passk-到-passk能力覆盖与重复可靠性不是同一问题)。

### [反思数据分别训练先验答题和检查修正](https://arxiv.org/html/2406.12050v1)

[原榜 New #114](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item114)，精确 `2406.12050v1`。§§3–4.3/Figs/Tables。对数学和普通程序样例构造多类反思及改进监督。按初答、带反思答案和是否能校正错误分组；额外输出长度、合成反馈以及真值独立性限制跨任务推断。仅报告，保原文所测条件和反例。

### [内部置信预测需要检查跨分布与不同真值定义](https://arxiv.org/html/2406.12053v1)

[原榜 New #116](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item116)，精确 `2406.12053v1`。§§3.2–3.3/4.1–4.3/Tables。把可读 hidden state 训练成答对分数，比生成概率和现有代理；校准/预测误差和质量指标分开。语料和机制 probe 已标任务，不能从可分离信号授知识证明或普适置信校准。仅报告，保原文所测条件和反例。

### [后置控制专家组合而不抹掉潜在快捷特征](https://arxiv.org/html/2406.12060v1)

[原榜 New #121](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item121)，精确 `2406.12060v1`。§§2.1–3.3/4。先以 mixture 表示未显式模板的多种标签条件信号，再用目标人群的受控验证调整组装。捷径变化与普通 ID 受测结果分列，估到的组件未必唯一、也非因果标签。仅报告，保原文所测条件和反例。

### [联合通道、层和块剪枝须保实测延迟约束](https://arxiv.org/html/2406.12079v1)

[原榜 New #128](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item128)，精确 `2406.12079v1`。§3.1/§4.1–4.4、T1–3。多维候选共享精细结构搜索，在固定目标设备/批次选择架构并区分 FLOPs 与实际 FPS。ResNet/TITAN V 和既有参照的训练成本另算，不可按参数比例预测线上性能。仅报告，保原文所测条件和反例。

### [DistillNeRF 分开稀疏几何重建和冻结语义特征](https://arxiv.org/html/2406.12095v1)

[原榜 New #137](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item137)，精确 `2406.12095v1`。§§3.1–3.2/4.1–4.3、Figs.2–4。多层稀疏 voxel 渲染可见图和预训练视觉特征，在新视角、深度和语义量表分别看对照。只取普通静态场景和作者已知传感器条件，RGB/特征/几何不能相互认证。仅报告，保原文所测条件和反例。

### [扩散附加条件的离线奖励要区分基础模型与条件学习](https://arxiv.org/html/2406.12120v1)

[原榜 New #146](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item146)，精确 `2406.12120v1`。§§3.1–4.3/5。把新的条件学习叠加至已有生成模型，分离可获得带标输入、对离线目标的奖励近似和基础生成质量。只看普通图像条件任务，原支持与失配范围限定，不可由奖励高推出粒度或条件保证。仅报告，保原文所测条件和反例。

### [可逆 3D 变形由受限二维变形按约束组合](https://arxiv.org/html/2406.12121v1)

[原榜 New #147](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item147)，精确 `2406.12121v1`。§§3.1–3.3/4.1–4.3、Fig.2。按投影组合满足条件且可注入的二维网格映射，构造三维变形并用常规 NeRF 编辑验证。不证任意离散重采样、导数条件未满足或未观测结构的物理正确。仅报告，保原文所测条件和反例。

### [序贯决策将生成候选、有限搜索和价值测量分开](https://arxiv.org/html/2406.12125v1)

[原榜 New #149](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item149)，精确 `2406.12125v1`。§§3.1–3.2/4.1–4.3。普通模拟任务以 LLM 给先验分布，预算转向选候选，分测试初提议、采样数量、回报与推理费用。模拟奖励不认证现实控制或外部执行。仅报告，保原文所测条件和反例。

### [由有限匹配得到对照端点再训练生成与编辑](https://arxiv.org/html/2406.12140v1)

[原榜 New #154](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item154)，精确 `2406.12140v1`。§§3.1–3.3/§4。COT pairs 和一致性目标共享的是配对设计，而不是任意噪声独立。生成、修改约束、距离代理、批大小与实际质量应分别看。作者所测图像与短轨迹不能覆盖任意编辑。仅报告，保原文所测条件和反例。

### [局部归因要和可调低信噪比的反证并测](https://arxiv.org/html/2406.12150v1)

[原榜 New #161](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item161)，精确 `2406.12150v1`。§§2.1–2.2/3.1–3.3。先构造有明示解释坐标及噪声的函数、图、音频，再比较多个局部归因。只有合成真值有可计算命中，真实高维特征和因果必要性另需独立校准。仅报告，保原文所测条件和反例。

### [因果推断的受控数据须拆开语句位置捷径](https://arxiv.org/html/2406.12158v1)

[原榜 New #163](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item163)，精确 `2406.12158v1`。§§3.1–3.2/§§5.1–5.3/Figs.2–4。同事实支持关系换顺序和提示，在数据支持及不支持位置启发时分别测，避免只看语言猜得到。限人工任务、所测模型及因果数据的条件定义。仅报告，保原文所测条件和反例。

### [表示几何扰动与下游预测变化要独立测读](https://arxiv.org/html/2406.12159v1)

[原榜 New #164](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item164)，精确 `2406.12159v1`。§§3.1–3.4/4.1–4.3。在 BERT 及其受控噪声变体上匹配样本和读口，区分局部密度、表示坐标和实际预测。施加噪声和换模型不是同一干预，诊断不认某个几何量是普适因果。仅报告，保原文所测条件和反例。

### [BPO 把更新策略与刚取得标签的行为模型绑定](https://arxiv.org/html/2406.12168v1)

[原榜 New #171](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item171)，精确 `2406.12168v1`。§§3.2–4/5.1–5.2。区分固定离线参考、同步近似在线和固定一轮 behavior 参考，比较收集频率、训练费用、评判性能。模型需保日志身份、偏移和实际支持；几个普通任务上有限提升不能断定小样本一般最优。仅报告，保原文所测条件和反例。

### [先蒸馏到排序器再监督大候选检索](https://arxiv.org/html/2406.12169v1)

[原榜 New #172](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item172)，精确 `2406.12169v1`。§§3.1–3.3/4、Tables。黑盒生成老师先教小的候选排序，再由排序质量传给独立检索器；候选域、标签量及是否迁移到最终 QA 分别核。训练/老师费用保留，无法恢复未入库证据。仅报告，保原文所测条件和反例。

### [离线偏好 RL 的难度依实例覆盖而不是平均分](https://arxiv.org/html/2406.12205v1)

[原榜 New #189](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item189)，精确 `2406.12205v1`。§§2–4、定理及附录。给特定离线比较设计和可达性条件下与实例依赖的界，分上下界对象、样本和所知规则。只对作者定义的 MDP/偏好接口，不能当现实 rollout 阶段的通用 regret。仅报告，保原文所测条件和反例。

### [演化式模型合并评价整套权重候选而非训练均衡自动得](https://arxiv.org/html/2406.12208v1)

[原榜 New #190](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item190)，精确 `2406.12208v1`。§§3.1–3.3/4。对固定可合并基座的多权重候选在测试前划分任务，分父参数、池和选择的代价，和不额外拟合数据的基线对照。候选计算不可漏，结构/尺度不对齐不说明可直接合并。仅报告，保原文所测条件和反例。

### [语音接口保持同 encoder 后再核读出与聚合](https://arxiv.org/html/2406.12209v1)

[原榜 New #191](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item191)，精确 `2406.12209v1`。§§2.1–2.2/3.1–3.3。多个 SSL 层、语音任务对比接口，分统一层混合、下采样及性能。HuBERT Base 与 SUPERB 的测试、标签和按语言指标有限，不能从同 encoder 的输出形式推一套统一最佳读口。仅报告，保原文所测条件和反例。

### [并行混合层能用两层关联结构描述但受能量假设](https://arxiv.org/html/2406.12220v1)

[原榜 New #199](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item199)，精确 `2406.12220v1`。§§3.1–5.1。区别混合读出和局部域内更新，以能量形式及有限仿真比较。能量下降的条件、网络参数和实际按批并行须分别确认，不由 Hopfield 类比推出全部 MLP 表征。仅报告，保原文所测条件和反例。

### [知识反馈的事实跨度与 on-policy token 权重分别验](https://arxiv.org/html/2406.12221v1)

[原榜 New #200](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item200)，精确 `2406.12221v1`。§§3.1–3.2/4。把普通问答序列中事实相关跨度交给反馈器分配，策略消费 on-policy 样本。独立事实量表与训练评分器输出并非同一评价，生成协同和估值预算仍支出；不评敏感任务。仅报告，保原文所测条件和反例。

### [微调的指令向量诊断区分保留指令与保留任务表现](https://arxiv.org/html/2406.12227v1)

[原榜 New #206](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item206)，精确 `2406.12227v1`。§§3.1–3.3/4–5。用固定投影与不同训练时点估测指令可能出现的方向，并与原任务学习或遗忘一起对照。方向接近是测量代理，有些任务/参数路径仍不一致，不能证明最低因果解释。仅报告，保原文所测条件和反例。

### [MCSD 的融合块与缓存执行条件各自测量](https://arxiv.org/html/2406.12230v1)

[原榜 New #208](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item208)，精确 `2406.12230v1`。§§2.1–2.3/3.1–3.2。对循环/局部融合块拆成训练时序列计算和推理状态更新，比较固定预算的困惑度、速度、长窗。作者硬件及实现阶段决定绝对延迟，局部不授权泛化或无代价全局访问。仅报告，保原文所测条件和反例。

### [视听语音监督同步时间轴但最终读口保持视觉](https://arxiv.org/html/2406.12233v1)

[原榜 New #210](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item210)，精确 `2406.12233v1`。§§3–5/Tables 1–4。把音频 token 作为视觉语音训练的额外同步信号，分别与 CTC/音频目标、landmark 和原视频比较。推理可见模态、任务份数/训练数据和英语样本决定对照边界。仅报告，保原文所测条件和反例。

### [近似采样误差进入随机探索的 regret 界](https://arxiv.org/html/2406.12241v1)

[原榜 New #213](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item213)，精确 `2406.12241v1`。§§3.1–4.2。对 posterior-like 采样给运行更可用的近似器，定理把采样误差加到给定价值函数类的分析内。样本、运行时间和普通环境训练分开，不能由近似界推出深网真实最优。仅报告，保原文所测条件和反例。

### [TroL 重读中层表示的路由需要独立计算预算](https://arxiv.org/html/2406.12246v1)

[原榜 New #217](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item217)，精确 `2406.12246v1`。§§3–5、Tables 1–4。视觉 token 与冻结/复用的语言分支按作者拓扑反复消费中间层，比较扩展层、融合和尺寸。基座、冻结程度和实际执行次数变化必须分账，不推为等资源效率。仅报告，保原文所测条件和反例。

### [Lifelong prompt 迁移先比较相似性与负迁移条件](https://arxiv.org/html/2406.12251v1)

[原榜 New #218](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item218)，精确 `2406.12251v1`。§§3.3、4.1–4.2/5。用 attention proxy 跨任务匹配已有 prompt，减轻某些旧任务退步，独立看顺序和回放条件。弱相似度不认证方向正确，多个任务共享通道也可能冲突。仅报告，保原文所测条件和反例。

### [表格推理先挖候选关系再核是否定位到支持](https://arxiv.org/html/2406.12269v1)

[原榜 New #231](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item231)，精确 `2406.12269v1`。§§3.1–3.3/4、Tables。问法由粗标题和细粒度行列观察提出，独立筛证据后才总结。表内容和标题中难例定义不同，指标若只量表述而非单元格正确，不可替代实际信息抽取。仅报告，保原文所测条件和反例。

### [SlotSSM 固定槽数量和槽内时钟分别承载历史](https://arxiv.org/html/2406.12272v1)

[原榜 New #234](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item234)，精确 `2406.12272v1`。§§3–5/7.1–7.3。各槽递推保状态，槽输入选择与跨槽 mixer 是不同步骤，合成物体视频和长上下文/MQAR 分开评价。Slot 不保证真实实体身份，也不能推出足够状态覆盖任意长文。Ch22 已有有限状态与显式读的边界。已有覆盖见 [Ch22](../../../../books/part-02-model/22-long-context.md#固定预算查询时点与训练信用)。

### [VoCo-LLaMA 将视觉 token 压缩到指定语言读口](https://arxiv.org/html/2406.12275v1)

[原榜 New #236](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item236)，精确 `2406.12275v1`。§§3.1–3.4/4 表。用语言骨干学习压缩视觉上下文 token 并保稠密标签对照；静态问答和附加时间序列分别量质量。压缩倍率不直接对应实际每层调用或视频时间成本。仅报告，保原文所测条件和反例。

### [事实探针分开问法敏感性、一致性与准确率](https://arxiv.org/html/2406.12277v1)

[原榜 New #238](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item238)，精确 `2406.12277v1`。§§2.1–2.4/3–5。固定知识事实但改变问题提示，逐项画准确差、是否给同一答案和可见正确率，再区别训练频度。相关人群、拒答和同义判断限制结论；稳定一致仍可能一直错。仅报告，保原文所测条件和反例。

### [TD 的新近样本解释依 return 估计器和更新路径](https://arxiv.org/html/2406.12284v1)

[原榜 New #240](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item240)，精确 `2406.12284v1`。§§2–5、Table 1/Fig.3。区分 bootstrap、实际取样年龄和不同 return estimator 的影响，对照人造序列/表格更新。计时钟的近因不能当深模型任务普适衰减。更新/采样与提取统计成本分别核。仅报告，保原文所测条件和反例。

### [CoT 神经元干预需和普通位置/随机改动匹配](https://arxiv.org/html/2406.12288v1)

[原榜 New #243](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item243)，精确 `2406.12288v1`。§§3–5.2、Tables 1–2。对普通算术在反应不同的神经元组做有限定的干预，和随机、位置及是否生成解释比较。特定层和上界能解释所测变化，不能据此认证所有推理能力或唯一回路。仅报告，保原文所测条件和反例。

### [快慢协作生成须在同一分工预算比较](https://arxiv.org/html/2406.12295v1)

[原榜 New #246](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item246)，精确 `2406.12295v1`。§§2.2–2.3/3.1–3.2/4。用大/小模型分配不同生成步骤，另控制协作频次和普通生成评价；额外大模型回读、同步和分布区别要计。非 target-law 等价 speculative sampling。仅报告，保原文所测条件和反例。

### [Immiscible Diffusion 训练期重配同一批噪声和数据](https://arxiv.org/html/2406.12303v1)

[原榜 New #252](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item252)，精确 `2406.12303v1`。§§3.2–3.3 Eqs.5–9、§4/T1、Fig.3。对 batch 已抽样噪声做一一距离分配，集合/边际与条件噪声分布分开，后者依数据。迭代收敛和计算匹配的墙钟代价分别核；Hungarian 复杂度与高维近似使原小图、DDIM/Consistency/Stable Diffusion 结果不可泛化。Ch24 已有端点耦合区别，正文留报告。已有覆盖见 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)。

### [不完整条件的判定应与工具成功率拆开](https://arxiv.org/html/2406.12307v1)

[原榜 New #254](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item254)，精确 `2406.12307v1`。§§3–5，普通工具模拟。给齐条件和缺参各设控制，先测能否明确告知不确定/需澄清，再测对给定参数的常规调用。输入有疑问时拒绝与动作权限是不同层，模拟准确并不授真实执行权。仅报告，保原文所测条件和反例。

### [Mixture of Scales 把动态尺度开销带回二值化推理](https://arxiv.org/html/2406.12311v1)

[原榜 New #256](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item256)，精确 `2406.12311v1`。§§3–5、Tables。把 token 选择、多尺度复用和低位权重存储分开，在有限工作点比较比特数、解码形状/延迟与质量。不同尺度访存和核支持会抵销容量收益，不能由模型 bits 直接预言吞吐。仅报告，保原文所测条件和反例。

### [结构剪枝比较要保前置训练与设备峰值约束](https://arxiv.org/html/2406.12315v1)

[原榜 New #258](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item258)，精确 `2406.12315v1`。§§3–5、Tables。固定模型、候选结构和调优预算，分参数/理论 FLOPs、精度、计时形状与部署实现。实际选择不同层会改变对某类结构的偏好，原标准不授跨设备优胜。仅报告，保原文所测条件和反例。

### [PRePair 先做逐答推理再进入配对评判](https://arxiv.org/html/2406.12319v1)

[原榜 New #261](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item261)，精确 `2406.12319v1`。§§3–5、Tables。使用两份候选时先各自评价再做成对决定，并与直接 pair judge/单路推理在固定输出池比较。理由的可读性及位置偏差降低不保证裁判真实和每题胜率，需计额外 forward。仅报告，保原文所测条件和反例。

### [多模态自动试题生成还要独立核评价是否有效](https://arxiv.org/html/2406.12321v1)

[原榜 New #263](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item263)，精确 `2406.12321v1`。§§3.1–3.3/4、Fig.1。按条件提议正常视觉小实验，迭代完善测试及证据，另检查程序生成的真值与人标。仅取离线良性样本生成、明确运行受限，实验编排及正确性非真实自主运行或任意安全许可。仅报告，保原文所测条件和反例。

### [代码理解测量需区分复述、输出和跨行状态跟踪](https://arxiv.org/html/2406.12326v1)

[原榜 New #265](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item265)，精确 `2406.12326v1`。§§3–5、Tables。用普通短代码对照给标识符、语义和执行状态的读取负担。语言/模型与测试覆盖固定，理解 probe 与能修复代码并不等价；不涉及漏洞或外部执行。仅报告，保原文所测条件和反例。

### [长文内动态证据替换需保读到证据与推断链](https://arxiv.org/html/2406.12331v1)

[原榜 New #268](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item268)，精确 `2406.12331v1`。§§3–5。将 retrieval 结果或编辑线索按当前中间读回纳入后续上下文。在固定长文与问题人群衡量证据命中和推断正确，选错证据时可能继续偏离；调度额外调用和窗口需计。仅报告，保原文所测条件和反例。

### [同义提示的一致性和总质量分别度量](https://arxiv.org/html/2406.12334v1)

[原榜 New #269](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item269)，精确 `2406.12334v1`。§§3–5。固定任务答案并改变表述、几个明确提示对象，比较准确和变化方差。一致性改善仍可保持错误，样本规模、生成改写与标签规则约束检验范围。仅报告，保原文所测条件和反例。

### [KV 裁剪融合 attention 强度与 Value 规模代理](https://arxiv.org/html/2406.12335v1)

[原榜 New #270](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item270)，精确 `2406.12335v1`。§§3.1–3.2/4.1–4.2、Fig.1/Tables 1–2。用 attention 概率与 Value 向量范数共同决定条目重要性，按普通长文 QA、固定 cache 配额及 L1/L2 选择校验。误差分析说明单步近似与重归一化，跨 token 抵消、多步状态和通用正确性不由此继承。Ch45 已有注意质量与 V 范数的分工、永久驱逐风险。已有覆盖见 [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-不能只看-attention-mass)。

### [Dense retriever 的梯度累积与负样本任务分母需同时固定](https://arxiv.org/html/2406.12356v1)

[原榜 New #282](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item282)，精确 `2406.12356v1`。§§3–5、算法/表。按小 micro-batch 处理 embedding 和累积，其中大候选对比目标另保读口/梯度复算，区分常规累积看不到其他候选的条件。模型、固定负样本工作负载及计算换显存决定效果，不把训练正确等同精确 wall time。仅报告，保原文所测条件和反例。

### [元强化学习区分采样轨迹长度和适应历史可用性](https://arxiv.org/html/2406.12359v1)

[原榜 New #283](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item283)，精确 `2406.12359v1`。§§3–5。普通模拟任务按任务和轨迹切分记忆历史，用等采样或不同序列长度核适应与方差。离线采样改变训练人口，真实系统的任务重置、记忆与不可见转换另验。仅报告，保原文所测条件和反例。

### [合成图像的像素质量不能代替自监督表征质量](https://arxiv.org/html/2406.12368v1)

[原榜 New #289](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item289)，精确 `2406.12368v1`。§§3–5。真实/合成样本比例和已有增强分开，在固定模型/下游读出记录简单和鲁棒表现；原生成器、训练量与普通图像数据有限。不能以更漂亮的合成图提升抵御任意 shift。仅报告，保原文所测条件和反例。

### [GW-MoE 对专家路由不确定性另取受限共享读口](https://arxiv.org/html/2406.12375v1)

[原榜 New #294](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item294)，精确 `2406.12375v1`。§§3–4/实验。把门分数的证据质量与共享上下文的回馈拆开核；容量、工作负载和改变训练同时改变效果。限定作者固定任务和多专家对照，不用认知类比证明内部拓扑。仅报告，保原文所测条件和反例。

### [从任务说明生成适配器需保留新任务和既知任务对照](https://arxiv.org/html/2406.12382v1)

[原榜 New #297](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item297)，精确 `2406.12382v1`。§§3–5。用任务描述产生低维更新并同实例训练的基线对照，按未见任务、模板和训练样本分割。生成器和每任务 adapter 保持不同状态，条件描述不保证足够识别任务。仅报告，保原文所测条件和反例。

### [Falcon 图索引放宽候选扩展后的同步边界](https://arxiv.org/html/2406.12385v1)

[原榜 New #300](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item300)，精确 `2406.12385v1`。§§3–5、Fig.5 及延迟/召回各表。优先队列和处理器可先并行扩多项，再按规则合并结果；与 naïve MCS 及串行 best-first 对照。正常 ANN 召回、工作量、AMD Alveo U250 实测和设备整机网络条件各计。作者小批的低延迟与无延迟约束下 GPU 可凭带宽更快兼容，未证任意图/批次。仅报告，保原文所测条件和反例。

### [合成数据质量需要分离缺陷类型与学习结果](https://arxiv.org/html/2406.12397v1)

[原榜 New #306](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item306)，精确 `2406.12397v1`。§§3–5。普通语言监督人群中分别测样本重叠、内容正确、可疑模式和固定下游性能，并对清除某一类作比较。采样条件与评价可能同源，不能把可过滤当语料没有缺陷。仅报告，保原文所测条件和反例。

### [把相对事实偏好拆成更小的独立验证单位](https://arxiv.org/html/2406.12416v1)

[原榜 New #319](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item319)，精确 `2406.12416v1`。§§3–5。固定原任务，分别评价细小事实的偏好信号及合成后总答；上游标注者的漏项、事实来源和细粒度 reweight 都有限。仅普通事实一致性，不推绝对真值或危险领域。仅报告，保原文所测条件和反例。

### [PSLM 让文本与多股语音 token 流按不同节奏生成](https://arxiv.org/html/2406.12428v1)

[原榜 New #327](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item327)，精确 `2406.12428v1`。§§2.1–2.5/3.3–4、Fig.1。并行预测文本/离散语音并按通道分组提速，HiFi-GAN 分块播放另计首个可听输出时间。原单语言数据和前端、教师强制与实际流式质量分开，不宣任意听感或对话低延迟。仅报告，保原文所测条件和反例。

### [同质检索工具选择须计选择器成本和任务标签](https://arxiv.org/html/2406.12429v1)

[原榜 New #328](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item328)，精确 `2406.12429v1`。§§3–5。把同接口的检索器在固定测试人群作按题分配，单模型、全池和策略选择分预算。选择质量的可预估分数不自动发现未知语料且不可视作工具权限；普通问答。仅报告，保原文所测条件和反例。

### [PlanRAG 在检索前规划所需的证据类型](https://arxiv.org/html/2406.12430v1)

[原榜 New #329](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item329)，精确 `2406.12430v1`。§§3–5。先按任务/约束推导检索计划，再对普通结构化数据判断是否足够，比较无规划、单一 retrieval 和实际决策。有限已知表结构、预算不同和缺真实开放权限要隔开。仅报告，保原文所测条件和反例。

### [视觉对照借跨视角循环一致性限制匹配](https://arxiv.org/html/2406.12441v1)

[原榜 New #336](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item336)，精确 `2406.12441v1`。§§III–IV、Figs。以无序图像产生视角配对，循环对应的几何软约束为代理；固定编码器、人群和真实映射误差分别评，不保证未观测表面或唯一匹配。仅报告，保原文所测条件和反例。

### [AoT 将推理中间题表示重述为更短的普通问题](https://arxiv.org/html/2406.12442v1)

[原榜 New #337](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item337)，精确 `2406.12442v1`。§§3–5。构造抽象状态与原问题上下文的映射，再用有限数学/问答验证。抽象减少表面长度未认证不丢决定性信息，额外生成/评判与真实质量分别计。仅报告，保原文所测条件和反例。

### [Schrödinger bridge 规划区分条件路径和可执行约束](https://arxiv.org/html/2406.12458v1)

[原榜 New #345](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item345)，精确 `2406.12458v1`。§§2–4 的 I2SB 方法与同 NFE/多 NFE及三种先验对照。把已知端点的辅助计划生成引入普通仿真轨迹，比较随机、解析或习得先验的样本效率。所测布局与任务回报限制结果，不授真实控制有效性或开放部署。仅报告，保原文所测条件和反例。

### [知识编辑需区分命题触发、局部性和改写泛化](https://arxiv.org/html/2406.12468v1)

[原榜 New #350](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item350)，精确 `2406.12468v1`。§§3–5、正常知识任务。生成时对关键实体 token 的偏置随上下文匹配调度，对普通 paraphrase、同名实体与无关请求保持分别检验。输出改了不证明原参数事实删除；只取善意正确性及额外匹配成本。仅报告，保原文所测条件和反例。

### [DENI 区分初始化噪声、延迟 ensemble 和真实后验差异](https://arxiv.org/html/2406.12471v1)

[原榜 New #352](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item352)，精确 `2406.12471v1`。§§3–4/Alg.1/Figs.1–2。只在指定微调窗口做加噪、模型分支及参数合并，比较均值和跨种子波动。有限 few-shot 数据和基线资源另计；参数平均不能解释任意非凸路径或便宜推理。仅报告，保原文所测条件和反例。

### [轻量段落检索按固定检索预算复核多文档摘要](https://arxiv.org/html/2406.12494v1)

[原榜 New #359](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item359)，精确 `2406.12494v1`。§§3–5。以小段落为检索和混合单元，从外部文本按相关性取不同覆盖，再让摘要模型读取。少取段落可能丢失跨文证据，外部检索和生成质量要分别跟踪。仅报告，保原文所测条件和反例。

### [生成代码偏好需分别验证正确性和效率](https://arxiv.org/html/2406.12502v1)

[原榜 New #364](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item364)，精确 `2406.12502v1`。§§3–5。普通算法任务用独立测试验证候选，只有正确时评价效率，按差异构造训练对。保计时噪声、程序族/测试分布和判定成本；不把此过程当绕过检查或上线代码安全。仅报告，保原文所测条件和反例。

### [可解释时间序列评价需检验解释能否辅助给出有意义的改动](https://arxiv.org/html/2406.12507v1)

[原榜 New #366](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item366)，精确 `2406.12507v1`。§§3–5。使用受控正常分类序列，分测局部归因可视及变更后的类别或近邻。干预操作改变了输入人口，类别与真实机制不可混同。仅报告，保原文所测条件和反例。

### [执行高效的树近似需要另计模型及可解释损失](https://arxiv.org/html/2406.12531v1)

[原榜 New #374](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item374)，精确 `2406.12531v1`。§§3–5。把模型行为约束向有限深度或叶子的树状执行表示，保代理的拟合和任务性能、计算预算对照。原树支持与原模型行为/逻辑不必一致。仅报告，保原文所测条件和反例。

### [主动检索比较须固定生成控制与相同证据库](https://arxiv.org/html/2406.12534v1)

[原榜 New #375](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item375)，精确 `2406.12534v1`。§§3–5。统一在同一生成策略中安排首次检索或后续重检，分报告不同频次、无检索、答题以及开销。触发阈值、分段和所用语料可能共同改变结果，不能授固定节省或普适正确。仅报告，保原文所测条件和反例。

### [动作蒸馏用多专家近似扩散策略的多模态输出](https://arxiv.org/html/2406.12538v1)

[原榜 New #378](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item378)，精确 `2406.12538v1`。§§3–5。在良性机器人模拟/台架中把扩散教师行为蒸馏到有限 mixture，按模态覆盖、策略成功与生成决策成本分别核。蒸馏目标、交互分布和原教师的不足会占据误差，不认证开放环境动作。仅报告，保原文所测条件和反例。

### [P-Tailor 用专长 LoRA 组合而不把人格标签当真实心理](https://arxiv.org/html/2406.12548v1)

[原榜 New #384](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item384)，精确 `2406.12548v1`。§§3–5。以软属性生成/路由小 adapter，核人工指定属性和文本行为对照。标签、描述模板和未见组合覆盖限制解释，评价不等人本征属性。仅报告，保原文所测条件和反例。

### [逆向动力模型的增强只在可信状态分布内使用](https://arxiv.org/html/2406.12550v1)

[原榜 New #386](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item386)，精确 `2406.12550v1`。§§3.1–3.3/4、Tables。以普通仿真用的逆 dynamics 产生可用的先前状态片段，自步长或筛选避免一开始扩大到不可信状态。真实示范覆盖、模型误差与下游模仿分开，反向可生成不授真实控制。仅报告，保原文所测条件和反例。

### [RichRAG 将问题拆解和可用片段覆盖分别优化](https://arxiv.org/html/2406.12566v1)

[原榜 New #392](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item392)，精确 `2406.12566v1`。§§3–4、T1–3。多侧面普通问答中先求具名子问题，再对文档重新排序/覆盖，比较直接检索以及数量对照。每个子问的证据可能漏于初始候选，增加片段与生成评价成本分别核。仅报告，保原文所测条件和反例。

### [MOYU 将极端激活的形成机制与功能证据分开](https://arxiv.org/html/2406.12569v1)

[原榜 New #395](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item395)，精确 `2406.12569v1`。§§2–5、受限数学及干预。先定义该激活事件，再由条件模型和早期检查分析幅值、粒度与模型行为；固定层/模型上的局部干预不支持普遍幅值阈值或因果唯一。仅报告，保原文所测条件和反例。

### [动态数学集把生成题可核验和泄露标签分开](https://arxiv.org/html/2406.12572v1)

[原榜 New #398](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item398)，精确 `2406.12572v1`。§§2–4。由参数生成器建立原题变体并核精确答案，在有限数学行为上跟踪难度、可解及模型稳定性。动态换题不证明不存在模板记忆或训练泄露，生成器质量和评审分开。仅报告，保原文所测条件和反例。

### [联邦扩散要区分客户端偏移和训练信息交换](https://arxiv.org/html/2406.12575v1)

[原榜 New #401](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item401)，精确 `2406.12575v1`。§§3–5。比较分布不齐时的生成/聚合方法，另测客户端数量、局部 sample distribution 和通信轮数。常规图像实验的生成结果、用户隔离与隐私并非同一证据。仅报告，保原文所测条件和反例。

### [token ensemble 将候选词视作读取联合信号的分类](https://arxiv.org/html/2406.12585v1)

[原榜 New #404](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item404)，精确 `2406.12585v1`。§§3–5。比较不同模型的候选 logits，按作者对齐的候选词表拟合/组合，不同基础模型的在线代价仍在。模型同向错误、tokenizer 映射和候选截断必须独立复核。仅报告，保原文所测条件和反例。

### [Restorer 的统一参数需要保不同退化条件的独立回归](https://arxiv.org/html/2406.12587v1)

[原榜 New #406](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item406)，精确 `2406.12587v1`。§§3–5、Tables。共享同一参数处理若干恢复任务，比较输入条件、原图空间与单任务/混合退化对照。统一 checkpoint 不能由平均 PSNR 推复合退化和任意跨域都改善。仅报告，保原文所测条件和反例。

### [PromptDSI 新文档学习区分可读索引和旧 ID 保留](https://arxiv.org/html/2406.12593v1)

[原榜 New #410](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item410)，精确 `2406.12593v1`。§§3–5、Tables。按增量加入文档，仅调部分 prompt 表示，并核旧文档/新文档和跨时间检索的效果；通过近似记忆替代完全回放时无全量保持保证。仅报告，保原文所测条件和反例。

### [低冗余后训练需要把采样训练量和最终偏好分开核](https://arxiv.org/html/2406.12606v1)

[原榜 New #417](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item417)，精确 `2406.12606v1`。§§3–5。比较筛选/多样性与重复样本作为同预算偏好训练，按受测模型及源任务核。反退与监督覆盖、采样判定和训练开销仍独立。仅报告，保原文所测条件和反例。

### [无偏置 ReLU 网络可在线性极限中出现特殊条件](https://arxiv.org/html/2406.12615v1)

[原榜 New #421](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item421)，精确 `2406.12615v1`。§§2–5 定理及原小模型实验。比较对称性、分解假设和数据，以及这些假设不足时的反例。本文有限状态/激活条件不支持一般深 ReLU 线性，经验拟合和理论结构分开。仅报告，保原文所测条件和反例。

### [以人口快照反推扩散能量需要固定计算和可辨识假设](https://arxiv.org/pdf/2406.12616v1)

[原榜 New #422](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item422)，精确 `2406.12616v1`。§§2–5/Figs.2–4，PDF 原稿。根据序列人口边际比较 JKOnet 系的能量估计，利用算子一阶条件换掉重复前向求解，区分逐粒子与总复杂度。模拟势函数和 NaN 反例保护，不推到真实材料、任意扩散采样和唯一逆问题。仅报告，保原文所测条件和反例。

### [模型相似度依所选内部读出和外部行为](https://arxiv.org/html/2406.12620v1)

[原榜 New #424](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item424)，精确 `2406.12620v1`。§§3–5。对受测模型的表征和输出分别做相似度，比较不同层、任务和训练关系。尺度、归一化和共享数据可同时影响多个 proxy，不能由某一指标认机制或身份相同。仅报告，保原文所测条件和反例。

### [SeTAR 的低秩近似用在 OOD 检测的受限位置](https://arxiv.org/html/2406.12629v1)

[原榜 New #428](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item428)，精确 `2406.12629v1`。§§3–5/T1等。先定哪些层/方向可作低秩替代，保训练内准确率与固定 OOD 评价的分别对照。样本来源、任务类与选择阈值限定泛化，结果不授服务风险识别。仅报告，保原文所测条件和反例。

### [按场景约束评价代码时应同时保程序可执行性](https://arxiv.org/html/2406.12635v1)

[原榜 New #430](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item430)，精确 `2406.12635v1`。§§III–V。只看正常程序生成，区分题意满足、测试覆盖和场景限制，以固定问题和评判器供比较。代码文本规则不推出完全运行正确，未涉及安全攻击或外部执行。仅报告，保原文所测条件和反例。

### [规划先消解欠定请求再比较普通方案正确](https://arxiv.org/html/2406.12639v1)

[原榜 New #432](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item432)，精确 `2406.12639v1`。§§3–5。对目标范围未知的普通计划，让系统先提必要问题，测澄清前后正确和交互成本。用户回复模拟及目标标注决定适用范围，模型提问不替代授权或真实操作。仅报告，保原文所测条件和反例。

### [隐含证据基准分找出线索与组成正确结论](https://arxiv.org/html/2406.12641v1)

[原榜 New #434](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item434)，精确 `2406.12641v1`。§§3–5。固定待用文本与结论支持，分离候选证据覆盖、对关系的读出与最终正确。生成的线索清晰度和未显式知识可影响困难，不能用总答对证明逐段可靠。仅报告，保原文所测条件和反例。

### [概念解释的概率需要和有标签或人工对照校准](https://arxiv.org/html/2406.12649v1)

[原榜 New #438](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item438)，精确 `2406.12649v1`。§§3–5。对普通视觉分类保概念定义、解释概率和下游判定作为独立读数；可建不确定区间但概念模型/样本并非因果真值，跨域需要重验。仅报告，保原文所测条件和反例。

### [图像 caption 的细节量和幻觉比例不应合并](https://arxiv.org/html/2406.12663v1)

[原榜 New #446](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item446)，精确 `2406.12663v1`。§§3–5。以同图的 caption 细节及实体错误为两个输出，比较各生成设定。真值覆盖、详细指示和评分模型有偏，长描述的错误率/错误总数分别检查。仅报告，保原文所测条件和反例。

### [生成前估计知识需区分已知事实与是否会按条件给出](https://arxiv.org/html/2406.12673v1)

[原榜 New #454](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item454)，精确 `2406.12673v1`。§§3–5。对同一模型从输入/预生成 hidden states 预测给定问答是否成功，与实际生成和基础不确定性比较。探针及已标人群限制迁移，可读信号不证明所有答复必对。仅报告，保原文所测条件和反例。

### [MAGIC 将生成式校正规则作为受限候选辅助](https://arxiv.org/html/2406.12692v1)

[原榜 New #460](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item460)，精确 `2406.12692v1`。§§3–5。仅普通离线数据库问答，用已有错误和标准答案形成可选自纠指南，再测相同测试中的结果。并不等真实数据库访问权限、生产安全或未知 schema 的一致性。仅报告，保原文所测条件和反例。

### [AGLA 分看全局画面读取与相关区域注意](https://arxiv.org/html/2406.12718v1)

[原榜 New #474](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item474)，精确 `2406.12718v1`。§§3–5、T1–3。用受控局部视图补全局读口，比较普通目标幻觉/视觉 token 变化。选区漏证据、区域身份与模型分布需另验，不能保证所有对象或完整输出。仅报告，保原文所测条件和反例。

### [表格问答的行列变化和真实语义正确分别对账](https://arxiv.org/html/2406.12719v1)

[原榜 New #475](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item475)，精确 `2406.12719v1`。§§3–5。保持单个任务答案或明确改变内容，改变同表的排布、顺序或格式，分别比较结果与结构识别。选定表格和样本的差异并不证明模型运行 SQL 或能抵抗开放异常。仅报告，保原文所测条件和反例。

### [模型堆叠的自蒸馏受语种和教师可用性约束](https://arxiv.org/html/2406.12739v1)

[原榜 New #484](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item484)，精确 `2406.12739v1`。§§3–5、Tables。对已学语言和小样本语言分开传递教师分布，各轮模型组合及推理预算独立。多语言覆盖数字不认证所有任务与精度，语种标注交叉仍需核查。仅报告，保原文所测条件和反例。

### [多图理解区分纯感知、物体关系与跨图多跳](https://arxiv.org/html/2406.12742v1)

[原榜 New #485](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item485)，精确 `2406.12742v1`。§§3–5/Tables。比较混合视觉输入中单图先验、多图联合和不同顺序。作者集合的图对、假线索及评分方式决定差异，不能由平均结果抽取任意视觉推理能力。仅报告，保原文所测条件和反例。

### [OlympicArena 将跨学科总分按证据读口拆开](https://arxiv.org/html/2406.12753v1)

[原榜 New #490](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item490)，精确 `2406.12753v1`。§§3–5、Tables。仅看普通数学、文本和非敏感多模态题对照，学科题型、是否多模态和评分器分别记录。既有竞赛筛选与格式会改变难度，不把聚合称通才资格。仅报告，保原文所测条件和反例。

### [组合识别需要分别检验属性、对象和组合](https://arxiv.org/html/2406.12757v1)

[原榜 New #494](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item494)，精确 `2406.12757v1`。§§3.1–3.3/4、Table 1。普通图像零样本先跨属性/对象组合，再看单因子与整体可识别。有限图像来源、同义和 prompt 模板影响有效种类，组合正确比例不等开集泛化。仅报告，保原文所测条件和反例。

### [模拟存算梯度的偏置与硬件写入非对称性相关](https://arxiv.org/html/2406.12774v1)

[原榜 New #498](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item498)，精确 `2406.12774v1`。§§3–5、数值模拟和收敛对照。电导与离散随机梯度的噪声相互作用，不同脉冲方向会引入稳态偏移；Tiki-Taka 的结果需满足指定辅助动态、损失与尺度。AIHWKIT/最小二乘模拟分开真实硅测量；精确收敛限定理。仅报告，保原文所测条件和反例。

### [多跳问答要定位延迟使用中间事实而非只看最终错](https://arxiv.org/html/2406.12775v1)

[原榜 New #499](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item499)，精确 `2406.12775v1`。§§3–5。用给定和不给中间可用线索及位置变化对照普通多跳，分析是否缺中继或组成。提示干预会改变上下文，不能独识模型参数中的算法。仅报告，保原文所测条件和反例。

### [UBENCH 分离题目不确定和回答模型的过度自信](https://arxiv.org/html/2406.12784v1)

[原榜 New #502](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item502)，精确 `2406.12784v1`。§§3–5、Tables。对普通多选设置已知/未知/有歧义的条件，以不同量表和抽样检验声明置信。标签人群、提示与评估对象有限，量表改善不等真实部署。仅报告，保原文所测条件和反例。

### [学习能量函数区分样例内推断和参数长期学习](https://arxiv.org/html/2406.12785v1)

[原榜 New #503](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item503)，精确 `2406.12785v1`。§§2.1–2.3/3、实验图。由样例条件预测能量相关信息，再从这一条件目标采样；将样例内推断与参数在训练期间学到的知识分开。原任务与模型很有限，能量值和可辨识、样本量与模型规模各需另验。仅报告，保原文所测条件和反例。

### [GLM-4 后到技报把长上下文、对齐与工具测量分开](https://arxiv.org/html/2406.12793v1)

[原榜 New #505](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item505)，精确 `2406.12793v1`。06-05 已证公开主仓模型工件；本窗后到 report v1 §2、§§3.2–3.7/Tables 保 BPE 词表合成与上下文训练及对齐职责、真实常规独立 benchmark 的 128K/1M 分辨口径。报告包含旧 GLM-4 公开结构、已有 LongAlign 独立工作及选定比较，不能把长度压力测试当作长文所有任务质量的保证，训练吞吐和工件首公开另取实证。工具仅归评测普通数据，不采实际权限/自动运行。与报告同日的 [GLM-4 demo commit](https://github.com/zai-org/GLM-4/commit/b475ebe8aeb73480ef904962fd8e8e4d5ed1cd9e) 是同一发布家族的工程角色。UTC 03:22:35Z 公开，训练示例覆盖 training_step，以累积步数缩放 loss 再直接 backward，显式尝试释放 caching allocator；预测 no_grad、无工具时的流式 guard 分开。静态代码不证明 Trainer 其他路径保持不变、实际峰值降低或所有模型兼容。仅报告，保原文所测条件和反例。

### [纯探索在 POMDP 中的观测熵效果受可观察性约束](https://arxiv.org/html/2406.12795v1)

[原榜 New #506](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item506)，精确 `2406.12795v1`。§§2–5 定理及合成对照。将有限观测/状态占用的探索目标分别定义，列充分条件和反例，不由高观测熵断言状态覆盖；有限模型、时间及采样费用保留。仅报告，保原文所测条件和反例。

### [同任务难易关系需在同模型和真值条件下复核](https://arxiv.org/html/2406.12809v1)

[原榜 New #516](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item516)，精确 `2406.12809v1`。§§3–5。对受测模型用成对接近题和原定义难度划分考查反例，分判断、提示及标准答案。难题正确不能保证简单邻题正确，样本标序与混合题难以作为统一复杂度。仅报告，保原文所测条件和反例。

### [受约束扩散的训练坐标与最终投影成本分开](https://arxiv.org/html/2406.12816v1)

[原榜 New #519](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item519)，精确 `2406.12816v1`。§§3–5，普通图像/人工集合。学近似 mirror map 做约束空间内的可处理扩散，另验输出是否满足约束、近似坐标和推理质量。有限距离或数值代理不授精确不可违反约束。仅报告，保原文所测条件和反例。

### [多语指令数据对比先校验评价集本身](https://arxiv.org/html/2406.12822v1)

[原榜 New #520](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item520)，精确 `2406.12822v1`。§§3–5。比较训练语言、测试翻译和标注是否提供相同任务，分别计生成质量和不同语种评分。原模型/任务局限，译成其他语种不会自动冻结难度。仅报告，保原文所测条件和反例。

### [给出检索文档时要区分外部事实和参数知识矛盾](https://arxiv.org/html/2406.12824v1)

[原榜 New #521](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item521)，精确 `2406.12824v1`。§§3–5。固定普通事实并做匹配、冲突、缺证据对照，查看模型偏向外部内容的条件。受控生成和固定关键词覆盖不表明知识永久重写。仅报告，保原文所测条件和反例。

### [概率推理题区分正确计算与可重复抽样](https://arxiv.org/html/2406.12830v1)

[原榜 New #522](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item522)，精确 `2406.12830v1`。§§3–5。用指定分布任务分别测文字给出概率与抽样输出群体，记录不同模型和提问，避免用单一频率证明模型可认识任意真实分布。仅报告，保原文所测条件和反例。

### [VIA 将视频编辑的时空内容与局部修改分别控制](https://arxiv.org/html/2406.12831v1)

[原榜 New #523](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item523)，精确 `2406.12831v1`。§§3–5、Figs。在受测普通视频中独立选择全局上下文与局部目标，区分跨帧结构和逐帧质量。编辑 mask、运动或原模型各带成本，非任意时空编辑兼容。仅报告，保原文所测条件和反例。

### [LaMDA 以谱分解选低维适配坐标](https://arxiv.org/html/2406.12832v1)

[原榜 New #524](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item524)，精确 `2406.12832v1`。§§3.1–3.3/4.1–4.5。将冻结主干某个谱空间与可训练适配端分开，和标准 LoRA 在多个骨干核显存及指标。权重重建、SVD 开销、rank 和任务范围决定，不由相似成本推质量普遍改善。仅报告，保原文所测条件和反例。

### [LayerMerge 的剪深需要和跨层融合误差分别评价](https://arxiv.org/html/2406.12837v1)

[原榜 New #527](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item527)，精确 `2406.12837v1`。§§3–5。对固定网络选层与代数融合，保非线性处理和同 workload 结果。训练代价、层接口以及部署延迟依模型，不按少几层推等价或速度。仅报告，保原文所测条件和反例。

### [扩散设计比较需要固定学习和抽样变量](https://arxiv.org/html/2406.12839v1)

[原榜 New #528](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item528)，精确 `2406.12839v1`。§§2–4、附录 C–F。分别度量训练、score 估计、初始化和步进离散误差，理论给训练权重与采样日程关联；比较现有直觉与该数学条件，而非端到端普适量产矩阵。误差上界、离散分辨率以及初态支持分别核。仅报告，保原文所测条件和反例。

### [ArmoRM 先拟合属性再以问题条件给共同权重](https://arxiv.org/html/2406.12845v1)

[原榜 New #533](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item533)，精确 `2406.12845v1`。§§3.1–3.2 Eqs.1–5、§4/T1。标注训练共享向量后冻结 backbone 与回归，pairwise 单训 prompt-conditioned 非负门控；同一问题比较两候选时用同门，候选各自评分。另在参考分布用冗长度 proxy 校正并在原 RewardBench 分开类群；参照去相关不保证迁移或真正识别人类效用，训练/标注成本和验证分开。Ch31 只取读口机制。整合见 [Ch31](../../../../books/part-04-training-system/31-rlhf.md#标量读出与胜率识别)。

### [长视频证据读口比较原帧和检索文档的双遗漏](https://arxiv.org/html/2406.12846v1)

[原榜 New #534](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item534)，精确 `2406.12846v1`。§§3–5。先转有时间定位的视频片段文档，再检索并回答，保所用证据和可见帧/类别。只听写或视频摘要遗漏原视觉信号，按普通视频QA受测模型，不外推动作或真实事件。仅报告，保原文所测条件和反例。

### [翻译等变的 Transformer NP 仍受核与边界条件影响](https://arxiv.org/html/2406.12409v1)

[原榜 Cross #572](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item572)，精确 `2406.12409v1`。§§3–5。用相对位置及聚合保证作者指定条件下的平移一致，再和普通不规则输入回归比较。时间/空间任务人群、采样和噪声各异，不把等变性推任意精度。仅报告，保原文所测条件和反例。

### [贝叶斯数据选择将信息增益与下游任务分布绑定](https://arxiv.org/html/2406.12560v1)

[原榜 Cross #579](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item579)，精确 `2406.12560v1`。§§2–5。以预测 posterior 或近似度量决定普通训练选样，分策略工作量、任务标签与实际测试。模型族/估计和先验限制外推，选样不是免费知道全部信息。仅报告，保原文所测条件和反例。

### [镜像流偏置依可分数据、参数几何和时间极限](https://arxiv.org/html/2406.12763v1)

[原榜 Cross #590](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item590)，精确 `2406.12763v1`。§§2–4 定理。跟踪可分模型的趋向方向与指定高阶几何的极限；连续时间假设、初始条件和目标可比较性决定结果。有限离散 SGD、噪声和延迟均不继承隐偏置的同一保证。仅报告，保原文所测条件和反例。

### [Critical momenta 修订补二次收敛及非自适应对照](https://arxiv.org/html/2307.09638v2)

[原榜 Replacement #649](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item649)，精确 `2307.09638v2`。对读 [前版 2307.09638v1](https://arxiv.org/html/2307.09638v1)。3.2/Fig.3 与 §5.3。v1 已讨论用梯度历史的指数平滑值保存 critical momenta 和观察简单损失面，v2 增指定二次条件的收敛率比较和非自适应优化分支。固定 learning rate、平滑与 replay 预算，理论参数限制同原图形结果分开。仅报告，保原文所测条件和反例。

### [ML-Bench 补固定代码任务的人群与失败分析](https://arxiv.org/html/2311.09835v4)

[原榜 Replacement #682](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item682)，精确 `2311.09835v4`。对读 [前版 2311.09835v3](https://arxiv.org/html/2311.09835v3)。v1 至 v3 已有普通 ML 仓库工作负载与 readback 比较。v3 已在 Appendix C.6 跨仓库分列，本次 v4 新增 Appendix B.6/Fig.7 的 agent 任务错误类别，明确区分执行阶段与代码题已经使用的 oracle 诊断，原测试环境、提示、是否含 README 与人群分母都保留。只取良性维护对照，不用外部执行或复现漏洞。仅报告，保原文所测条件和反例。

### [TOVA 修订量化压缩、可接 batch 与总吞吐的分离](https://arxiv.org/html/2401.06104v2)

[原榜 Replacement #701](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item701)，精确 `2401.06104v2`。对读 [前版 2401.06104v1](https://arxiv.org/html/2401.06104v1)。v1 已有有界 MSRNN、选择最近注意值的驱逐和定性增 batch。v2 §7.1/T1 补单 V100 在相同解码输出量且改变可用最大 batch 的总吞吐，batch1 显存与最大批次分别报。大小强压还需独立质量与时延检查，非单请求加速或保存全部旧状态。仅报告，保原文所测条件和反例。

### [浅层 ICL 修订分解位置、输入嵌入及 attention mask](https://arxiv.org/html/2402.00743v2)

[原榜 Replacement #726](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item726)，精确 `2402.00743v2`。对读 [前版 2402.00743v1](https://arxiv.org/html/2402.00743v1)。v1 已有一层失败、两层及位置编码的经验对照。v2 §§5.2–5.4、Theorems 3–6 增对位置编码和输入 embedding 及 mask 的组合条件，显式匹配的构造只在给定线性回归任务和位置参数。无条件的 in-context 机制或任意数据未证明。仅报告，保原文所测条件和反例。

### [LoRA-drop 修订新增同种子重要性顺序的直接对照](https://arxiv.org/html/2402.07721v2)

[原榜 Replacement #744](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item744)，精确 `2402.07721v2`。对读 [前版 2402.07721v1](https://arxiv.org/html/2402.07721v1)。v1 已有以输出驱动打分、组内共享适配和原 GLUE/生成实验。v2 §4.3/T3 加相同 seed 的层重要性顺序验证，和 Table 4 预算选择分别看；输出幅度只是特定分布的量尺，单次还需独立改层/任务回归。仅报告，保原文所测条件和反例。

### [复合指令修订将同量数据选择与范围外评测分离](https://arxiv.org/html/2404.15846v2)

[原榜 Replacement #809](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item809)，精确 `2404.15846v2`。对读 [前版 2404.15846v1](https://arxiv.org/html/2404.15846v1)。v1 已有 atomic/comp、teacher correction 和 IFEval。v2 §§5.3–5.4/Tables 5–7 & Appendix A.3 增全量含噪、质量筛选、同样本数随机以及通用任务和两种外部普通 instruction 数据。数据减少与质量筛选的在界效果可比，真实使用意图、不可验证条件和全部模型不受认证。仅报告，保原文所测条件和反例。

### [OccamLLM 修订更正相对误差读法和普通数学对照](https://arxiv.org/html/2406.06576v2)

[原榜 Replacement #861](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item861)，精确 `2406.06576v2`。对读 [前版 2406.06576v1](https://arxiv.org/html/2406.06576v1)。v1 已含单步/多步、相同数据与 T3。v2 Appendix A.5 Table 5 把 OccamLlama 的 MultiArith Float 96.0→97.5，平均项 85.7→85.8，T6 图注将相对误差方向从 higher 更正为 lower。附常见代码解释器预算差异，不将变更读成新算法／所有算子精度。仅报告，保原文所测条件和反例。

### [DCLM 更正 RefinedWeb 实际文档计数单位](https://arxiv.org/html/2406.11794v2)

[原榜 Replacement #917](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item917)，精确 `2406.11794v2`。对读 [前版 2406.11794v1](https://arxiv.org/html/2406.11794v1)。v1 的 Appendix K.2.4 对 RefinedWeb (official) 同一行印 968B，v2 Table 24 修为 968M；MinHash+SA、分片口径、去除率和主实验不重算。若拿文档数估算 hash、重复比例基数和流水线预算，以新单位为准，不将其说成新增数据集或训练收益。仅报告，保原文所测条件和反例。

### [Score Matching 修订加入有限宽度、维度和图像的反侧比较](https://arxiv.org/html/2305.09605v2)

[原榜 Replacement #923](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item923)，精确 `2305.09605v2`。对读 [前版 2305.09605v1](https://arxiv.org/html/2305.09605v1)。v1 已有 VP 与 OU 关系及 score 的正则讨论。v2 §§3.3.3–3.4 新覆盖界及 §§4.1–4.2/Figs.2–4/T1 的扩散类型对照。PBM 与 VP 在理论正则和有限计算预算图像质量的排序不一致，三选定数据与共同简化骨干，不能凭定理把结果移到其他分布。仅报告，保原文所测条件和反例。

## 5. 缺口与下一步

以下为**本窗终态保留项**。不用于正面证据、Books 或无遗漏判断。只有对应必要原件或授权到达才定点重开。

- OpenAI、Anthropic、Google、Meta、DeepSeek、Moonshot、智谱、Baidu 和 MiniMax 的当期研究目录均只达到 §2 所列范围。Seed 当期目录实际见 47/52 与 2/31，未以返回空页推定没有漏条。若有目标日完整可查目录、带明确时间与正文的发现，优先重开其受影响的日期及身份。
- SD-Eval ID153 的 Seed 日期标记和提交记录不足以定位本窗首公开。需补具同内容的同期官方可见页面、正式文章时钟或实际公开工件事件。初始 HF 对象、目标规范事件和当前目录时间各按实际角色保留。ChatGLM3 恢复示例仅证当期公共 fork，精确主线同日采用角色须见同期 upstream 公共事件、或真正 main merge/发布。
- 混元整个来源及明确已停止的同一 Google/OpenReview 身份按原范围停止。只可在用户重新授权或提供获准原件后定点继续。Git 补充元数据普通限额的影响限特定项目身份；固定主线首轮已实际收得，各项范围见旁证。

窗外交接。OpenAI 1.35.0、Anthropic 0.29.0 首包和 Claude 3.5 Sonnet 的已见正式同期原文晚于右界，交下一日报。Meta 起始公告比左界早，重复回放留作日期控制。Seed SD-Eval 的后到档案及最初正文仍按实际公开证据归窗。

## 6. 复核

复核者：/root（独立于本日报作者）

结论：通过

- 对读两份 Wednesday 公告和一份窗外同榜控制，核 536／58／363、957 唯一身份及 BJT 日期，DataCite 本窗实得 1,011 登记，覆盖原榜 594 个 New／Cross 身份。确认上一公告仍为 Tuesday 和下一窗 Juneteenth 日期差，分类与内容只限定研究主题。按全部十四个每日入口及一个具名表外补检复核原始边界、旧档和不可达部分。工程静态、实际可见 API／模型工件、先前首公开分开。DeepSeek 补字说明与 Coder V2 旧正文、Meta 同族和 GLM-4 demo／论文、Seed SD-Eval 的角色未重复当作首次贡献。
- 核对正表、逐项证据及旁证 135 个精确版本，123 New、3 Cross、9 Replacement，38 深入／97 标准，11 个重要修订或已公开家族的新增证据。检查相应原文的位置和每条结论的范围，集中回读 MoSLoRA 的低秩融合、Transcoder 的替代读出、CushionCache 的 W8A8 受测对象、CItruS 的已知问题条件、τ-bench 的重复分母、SlotSSM 的槽状态、噪声配对的训练代价、Value-Aware 的一步误差、Falcon 的同步削减及 GLM-4 的后到测量。代表性排除核 Inria 05-01 同核心原稿、DocCGen 的具体范围、DeepSeek Coder V2 的更早报告、R848 之前已有的设计与 R832 原对读；已停来源和安全范围保明示理由。
- 对读九个 Replacement 的对应前版。TOVA 限 LLaMA-2-7B、单 V100 和最大批吞吐，ML-Bench 只取新增错误分层，DCLM 验出 RefinedWeb 文档单位 968B→968M，对量级影响和原训练结果分开。修正正稿的少数表述以免把参照分布、长度或裁决口径读成更广结论。
- 实际回读 Ch31 ArmoRM（TRAIN-RLHF、SF-2024-ARXIV-2406-12845）的写前 6936c56c53d2 与实盘写后 fbdd71afcc27，暂存 1253f77fc4d3。实际仅一段插入，保前后 SMORM 与胜率分解。原 §§3.1–3.2 Eq. 1–5 支持共享训练后冻结分项读出、按问题共享非负权重以及分布限定的冗长度校正。五项已有覆盖回读其具体章节，129 项仅报告均保相应实验或证据边界。
- V3 结构验证、原榜与 135 项的身份对应、三个 Markdown 文件内链及工作树与暂存区空白检查通过。§5 保留项的隔离与重开条件已核。
