# Daily Research — 2024-06-26

**规范：** V3
**窗口：** 2024-06-25 ～ 2024-06-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:15:20+08:00

## 1. 结论

- 长上下文校准把证据重排与生成注意的改动分开。用占位文档估计位置影响后，重排改变候选读取顺序，组内比例不变的非负缩放才改生成。Ch22 已纳入；作者实验限最后 16 层、10/20 文档与特定任务，额外前向成本保留。
- SampleAttention 让少量查询行提出稀疏阅读计划，SparseK 学训练中的可微选择，EAGLE-2 让草稿动态排列待验证路径。三者分别受列采样误差、缓存预算和接受深度约束，无法用一个稀疏率预测所有端到端收益。
- Anthropic Projects 出的是项目共享输入和明确选择的对话快照，Meta RCA 是首轮候选排序及内部回溯。百度两件 SDK 针对请求记录和评价回调类型；客户端包证据不替代服务生效或运行期效果。
- 原榜 675 New、85 Cross、466 Replacement，1226 个唯一身份。本日报 116 个家族完成作者审阅（95 New、6 Cross、11 Replacement、4 机构和工程），45 深入、71 标准；15 个本窗重要修订或后到证据不重复评分。Books 1 项整合、2 项已有覆盖、113 项仅报告。整份日报已独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[原 News/RSS](https://openai.com/news/rss.xml)、[API](https://developers.openai.com/api/docs/changelog)与[Python 包](https://pypi.org/pypi/openai/json)。 | 受阻 | 1.35.3 与 1.35.4 夹严格窗口，[Mac 扩放](https://x.com/OpenAI/status/1805679342439284831) 是 UTC25 19:07:57Z 后窗；未恢复当窗完整 Research 日切。 |
| SRC-ANTHROPIC | [Research 23:04Z](https://web.archive.org/web/20240624230403id_/https://www.anthropic.com/research)、[News 14:53Z](https://web.archive.org/web/20240625145336id_/https://www.anthropic.com/news)、[Projects 15:00Z](https://web.archive.org/web/20240625150029id_/https://www.anthropic.com/news/projects)、[API](https://platform.claude.com/docs/en/release-notes/overview)及 [SDK](https://pypi.org/pypi/anthropic/json)。 | 已检查 | 同期目录只用于已见范围。Projects 正文、复档及作者视频确认本窗，0.29.0 与 0.29.2 夹窗口。 |
| SRC-GOOGLE-AI | [Research Publications 2024](https://research.google/pubs/?category=2024)、[六月博客](https://research.google/blog/2024/06/)、[DeepMind 目录](https://deepmind.google/research/publications/page/4/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)及 [SDK](https://pypi.org/pypi/google-generativeai/json)。 | 受阻 | MISeD 当期目录日不含时区，后窗回放且技术稿早同核。0.7.0 与0.7.1夹窗。未得当期完整研究页，已停止的同一 Google/OpenReview 身份未访问。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[FAIR Blog 06:01Z](https://web.archive.org/web/20240625060153id_/https://ai.meta.com/blog/)、[June Engineering](https://engineering.fb.com/2024/06/)及 Llama3/Cookbook 主线。 | 受阻 | 工程 RCA 有原发布时间；Llama3 分支空，[Cookbook #573](https://github.com/meta-llama/llama-cookbook/pull/573) 为接入已有第三方笔记，细项见旁证。旧 Research 目标完整日切未获；所见范围限当期 FAIR Blog。 |
| SRC-QWEN | [官方 Blog p6](https://qwenlm.github.io/page/6/)、[p7](https://qwenlm.github.io/page/7/)、[p8](https://qwenlm.github.io/page/8/)与 Qwen1.5 repo ID 752925682 main 和 Qwen-VL master。 | 已检查 | 博客前后夹住 06-25，两个固定分支 HTTP200 空。无可证本窗新机制。 |
| SRC-DEEPSEEK | [Research 主页](https://www.deepseek.com/)、[服务更新](https://api-docs.deepseek.com/updates/)、V2、Coder、MoE 固定主线和 [V2 模型工件历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2/commits/main)。 | 受阻 | 三主线均 HTTP200 空。具名 V2、Coder-V2 已在早窗；未恢复当日完整研究目录。 |
| SRC-MOONSHOT | [平台文章](https://platform.kimi.com/blog)、[发布日志](https://platform.kimi.com/blog/posts/changelog)及 Cookbook/旧官网固定 master。 | 受阻 | 可见日志 05-29 到 06-28，窗口无发布条目，两个 master 200 空；缺当日研究目录切片。 |
| SRC-TENCENT-HUNYUAN | 用户指定的整个来源及明确相同身份保持停止。 | 受阻 | 无访问；用户重新授权指定范围或提供获准原件后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[Release](https://docs.z.ai/release-notes/new-released)及 ChatGLM3、GLM-4、CogVideo、CogVLM2 主线。 | 受阻 | [GLM-4 6c6d463](https://github.com/zai-org/GLM-4/commit/6c6d4637fb8b4ad8b4a59982355bb2a301c13769.patch)只变 Markdown 标题级别，其余三分支空。未得当日旧 Research 完整快照。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[目录](https://seed.bytedance.com/en/public_papers)及 type1/2 offsets 0/20/40/60、[发布清单](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)及 decoupleQ main。 | 受阻 | 实际47/52、2/31；可见页无本日，且 decoupleQ main 200 空。保缺行。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[2024-06 服务版本](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[ERNIE SDK](https://pypi.org/project/erniebot/0.5.7/)、[Qianfan SDK](https://pypi.org/project/qianfan/0.3.17.1/)及 ERNIE release/v1.5。 | 受阻 | 两包有实际差异；ERNIE 固定分支空。未恢复目标日技术博客正文目录全量。 |
| SRC-XIAOMI-MIMO | [技术主页](https://mimo.xiaomi.com/)及[首代精确预印本](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 实际初代公开日为2025，早于系列的窗口无需展开今日仓目录。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、两语 News p8–10、[Agent Tech](https://agent.minimax.io/docs/techblog)及[作者组织](https://github.com/MiniMax-AI)。 | 受阻 | 两语末页空且已见最早卡后于本日，无完整历史日切。 |
| SRC-ARXIV | [02:38Z 原榜](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new)、[15:47Z 原榜复核](https://web.archive.org/web/20240625154752id_/https://arxiv.org/list/cs/new)、[cs.CV 原榜](https://web.archive.org/web/20240625051712id_/https://arxiv.org/list/cs.CV/new)、DataCite/OAI。 | 已检查 | Tuesday 675 New、85 Cross、466 Replacement，1226唯一；各分类、逐版和候选见旁证。 |
| 表外：[Cambrian](https://github.com/cambrian-mllm/cambrian) | 仅按 arXiv 已具名身份定点核作者技术页、HF 对象和区间。 | 已检查 | Cambrian-1 精确同期作者正文，无全周工程扫描。 |
| 表外：[EAGLE-2](https://github.com/SafeAILab/EAGLE) | 只点查与精确 N670 相同的作者项目历史。 | 已检查 | 当日技术稿的新机制在动态树，早期 EAGLE 不重计。 |

[原始来源范围与证据](../_sources/daily-20240626/SOURCE_EVIDENCE.md) · [精确论文、版本和筛选](../_sources/daily-20240626/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [多语言视觉文字生成数据需分报图像语种和题目语种](https://arxiv.org/html/2406.15359v1) | 2024-06-25 | 多语言视觉文字生成数据需分报图像语种和题目语种。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MMLU-SR 换名检验答案对原符号的依赖](https://arxiv.org/html/2406.15468v1) | 2024-06-25 | MMLU-SR 换名检验答案对原符号的依赖。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DS+ 将小模型的过滤和输入变换分开计入大模型路径](https://arxiv.org/html/2406.15471v1) | 2024-06-25 | DS+ 将小模型的过滤和输入变换分开计入大模型路径。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Twin-Merging 在公共参数基上切换任务增量](https://arxiv.org/html/2406.15479v1) | 2024-06-25 | Twin-Merging 在公共参数基上切换任务增量。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [动态 logits 融合按任务估多模型知识转移权重](https://arxiv.org/html/2406.15480v1) | 2024-06-25 | 动态 logits 融合按任务估多模型知识转移权重。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SampleAttention 用查询行采样预选全局列并保局部窗](https://arxiv.org/html/2406.15486v1) | 2024-06-25 | SampleAttention 用查询行采样预选全局列并保局部窗。3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [KL-then-Steer 约束未加干预时和误触发时的漂移](https://arxiv.org/html/2406.15518v1) | 2024-06-25 | KL-then-Steer 约束未加干预时和误触发时的漂移。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [剪枝的层重建误差不足以决定任务泛化](https://arxiv.org/html/2406.15524v1) | 2024-06-25 | 剪枝的层重建误差不足以决定任务泛化。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [SubLIME 的代表性子集与高判别子集目标不同](https://arxiv.org/html/2406.15527v1) | 2024-06-25 | SubLIME 的代表性子集与高判别子集目标不同。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [预算租用 GPU 的在线策略以已知可并行加速曲线为前提](https://arxiv.org/html/2406.15560v1) | 2024-06-25 | 预算租用 GPU 的在线策略以已知可并行加速曲线为前提。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SAIL 将在线提示、响应和偏好构成分开](https://arxiv.org/html/2406.15567v1) | 2024-06-25 | SAIL 将在线提示、响应和偏好构成分开。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [R3M 把偏好异常作为稀疏变量显式估计](https://arxiv.org/html/2406.15568v1) | 2024-06-25 | R3M 把偏好异常作为稀疏变量显式估计。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [LM-Polygraph 将整答拒答和句内事实不确定性分开](https://arxiv.org/html/2406.15627v1) | 2024-06-25 | LM-Polygraph 将整答拒答和句内事实不确定性分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [低保真触觉可作预训监督而推理仅用视觉](https://arxiv.org/html/2406.15639v1) | 2024-06-25 | 低保真触觉可作预训监督而推理仅用视觉。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FIRST 从一个生成位置的候选标记 logits 得到初排](https://arxiv.org/html/2406.15657v1) | 2024-06-25 | FIRST 从一个生成位置的候选标记 logits 得到初排。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [自改对照需保真值未提示和正确初答损失](https://arxiv.org/html/2406.15673v1) | 2024-06-25 | 自改对照需保真值未提示和正确初答损失。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [video-SALMONN 用多分辨率因果汇聚对齐音画](https://arxiv.org/html/2406.15704v1) | 2024-06-25 | video-SALMONN 用多分辨率因果汇聚对齐音画。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [事实记忆容量受事实数和曝光轮数共同限制](https://arxiv.org/html/2406.15720v1) | 2024-06-25 | 事实记忆容量受事实数和曝光轮数共同限制。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [RankAdaptor 按剪后层形状与资源重新分配 rank](https://arxiv.org/html/2406.15734v1) | 2024-06-25 | RankAdaptor 按剪后层形状与资源重新分配 rank。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [I2V 的条件图过强能压低采样运动](https://arxiv.org/html/2406.15735v1) | 2024-06-25 | I2V 的条件图过强能压低采样运动。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [EDGE-LLM 分层压缩、适配层选择和聚合决策各计费](https://arxiv.org/html/2406.15758v1) | 2024-06-25 | EDGE-LLM 分层压缩、适配层选择和聚合决策各计费。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [表格补全区分条件不确定与不必要的多样化](https://arxiv.org/html/2406.15762v1) | 2024-06-25 | 表格补全区分条件不确定与不必要的多样化。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AllMatch 将低置信伪标记分为负类约束而非硬正例](https://arxiv.org/html/2406.15763v1) | 2024-06-25 | AllMatch 将低置信伪标记分为负类约束而非硬正例。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [隐性 attention sink 的贡献依头、位置和任务](https://arxiv.org/html/2406.15765v1) | 2024-06-25 | 隐性 attention sink 的贡献依头、位置和任务。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Attention 子层可按残差前后近似挑掉，需验任务退化](https://arxiv.org/html/2406.15786v1) | 2024-06-25 | Attention 子层可按残差前后近似挑掉，需验任务退化。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [鲁棒约束 RL 中最坏分布的回报和约束须联合验](https://arxiv.org/html/2406.15788v1) | 2024-06-25 | 鲁棒约束 RL 中最坏分布的回报和约束须联合验。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [非线性表示相关可用配对样本的内禀维数落差探查](https://arxiv.org/html/2406.15812v1) | 2024-06-25 | 非线性表示相关可用配对样本的内禀维数落差探查。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CaT-Bench 计划的时间先后与因果依赖分开评分](https://arxiv.org/html/2406.15823v1) | 2024-06-25 | CaT-Bench 计划的时间先后与因果依赖分开评分。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视频合成按对象反演，再在共享去噪中注入互依特征](https://arxiv.org/html/2406.15829v1) | 2024-06-25 | 视频合成按对象反演，再在共享去噪中注入互依特征。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [用动态保持的抽象学习多步 options 下的规划](https://arxiv.org/html/2406.15850v1) | 2024-06-25 | 用动态保持的抽象学习多步 options 下的规划。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [BigCodeBench 补同题测试和工具调用重合的分母](https://arxiv.org/html/2406.15877v1) | 2024-06-25 | BigCodeBench 补同题测试和工具调用重合的分母。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [树上的低位移秩积分与一般图的树近似误差分开](https://arxiv.org/html/2406.15881v1) | 2024-06-25 | 树上的低位移秩积分与一般图的树近似误差分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SimSMoE 分开处理 expert 使用均衡和表示相似](https://arxiv.org/html/2406.15883v1) | 2024-06-25 | SimSMoE 分开处理 expert 使用均衡和表示相似。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LANA 按当前策略构造不断调整的偏好对手](https://arxiv.org/html/2406.15890v1) | 2024-06-25 | LANA 按当前策略构造不断调整的偏好对手。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [概念漂移下用不变子空间限制观测数据的目标推断](https://arxiv.org/html/2406.15904v1) | 2024-06-25 | 概念漂移下用不变子空间限制观测数据的目标推断。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [固定题干只换选项顺序可识别短答案位置偏好](https://arxiv.org/html/2406.15981v1) | 2024-06-25 | 固定题干只换选项顺序可识别短答案位置偏好。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [图问答把语义、数字、结构和推理移位逐类别验](https://arxiv.org/html/2406.15992v1) | 2024-06-25 | 图问答把语义、数字、结构和推理移位逐类别验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [训练期间显式用文档表示选择可追踪记忆项](https://arxiv.org/html/2406.15996v1) | 2024-06-25 | 训练期间显式用文档表示选择可追踪记忆项。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RepNeXt 将训练多尺度卷积分块合并到部署算子](https://arxiv.org/html/2406.16004v1) | 2024-06-25 | RepNeXt 将训练多尺度卷积分块合并到部署算子。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [规则向量的干预效果可能分散在多个 token 位置](https://arxiv.org/html/2406.16007v1) | 2024-06-25 | 规则向量的干预效果可能分散在多个 token 位置。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [文档位置基线能分别校准重排与生成注意](https://arxiv.org/html/2406.16008v1) | 2024-06-25 | 文档位置基线能分别校准重排与生成注意。3 + 3 + 2 = 8 | 深入完成 | 整合 · MODEL-LONG-CONTEXT · [Ch22](../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用) |
| [关系数据库的多表字段可当检索查询的无序上下文](https://arxiv.org/html/2406.16013v1) | 2024-06-25 | 关系数据库的多表字段可当检索查询的无序上下文。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AudioBench 分轴考察语音内容、环境声和说话人特征](https://arxiv.org/html/2406.16020v1) | 2024-06-25 | AudioBench 分轴考察语音内容、环境声和说话人特征。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [规划解码探针以目标、历史和任务未来拆分条件](https://arxiv.org/html/2406.16033v1) | 2024-06-25 | 规划解码探针以目标、历史和任务未来拆分条件。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PORT 用可控数学反例和弱模型轨迹构造偏好对](https://arxiv.org/html/2406.16061v1) | 2024-06-25 | PORT 用可控数学反例和弱模型轨迹构造偏好对。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FastMem 在当前请求先优化末层 FFN 再生成](https://arxiv.org/html/2406.16069v1) | 2024-06-25 | FastMem 在当前请求先优化末层 FFN 再生成。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [算术多步推理在捷径与逐链解法之间可能随题变化](https://arxiv.org/html/2406.16078v1) | 2024-06-25 | 算术多步推理在捷径与逐链解法之间可能随题变化。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Diff-SR 以扩散学习转移表示但不在部署逐步采样](https://arxiv.org/html/2406.16121v1) | 2024-06-25 | Diff-SR 以扩散学习转移表示但不在部署逐步采样。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [跨语言知识迁移与基本翻译能力需要分别验](https://arxiv.org/html/2406.16135v1) | 2024-06-25 | 跨语言知识迁移与基本翻译能力需要分别验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Frame-semantic RAG 保检索候选与回复事实指标两重检验](https://arxiv.org/html/2406.16167v1) | 2024-06-25 | Frame-semantic RAG 保检索候选与回复事实指标两重检验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [图推理基准分组合成结构及求解通道](https://arxiv.org/html/2406.16176v1) | 2024-06-25 | 图推理基准分组合成结构及求解通道。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Consistency distillation 的统计率限定教师与离散网格](https://arxiv.org/html/2406.16213v1) | 2024-06-25 | Consistency distillation 的统计率限定教师与离散网格。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [将多个可计算语言控制指标同时用于训练](https://arxiv.org/html/2406.16229v1) | 2024-06-25 | 将多个可计算语言控制指标同时用于训练。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [熵调整神经元关联输出缩放而非新知识](https://arxiv.org/html/2406.16254v1) | 2024-06-25 | 熵调整神经元关联输出缩放而非新知识。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [S3T 隔离可删除的微调子集与共享基座](https://arxiv.org/html/2406.16257v1) | 2024-06-25 | S3T 隔离可删除的微调子集与共享基座。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Video-Infinity 以局部邻段和低量全局上下文换通信](https://arxiv.org/html/2406.16260v1) | 2024-06-25 | Video-Infinity 以局部邻段和低量全局上下文换通信。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [NoCha 用真人配对长篇陈述验长输入条件](https://arxiv.org/html/2406.16264v1) | 2024-06-25 | NoCha 用真人配对长篇陈述验长输入条件。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [生成缺物诊断与补语义特征需分开](https://arxiv.org/html/2406.16272v1) | 2024-06-25 | 生成缺物诊断与补语义特征需分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Approx-BP 和 MS-BP 分别近似梯度与共享激活存储](https://arxiv.org/html/2406.16282v1) | 2024-06-25 | Approx-BP 和 MS-BP 分别近似梯度与共享激活存储。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [模拟协同规划分别记录可见状态、通信与动作落实](https://arxiv.org/html/2406.16294v1) | 2024-06-25 | 模拟协同规划分别记录可见状态、通信与动作落实。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [量化时用可学习奇异值变化补档位误差](https://arxiv.org/html/2406.16299v1) | 2024-06-25 | 量化时用可学习奇异值变化补档位误差。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [级联生成在不确定边界切段并比较未完成文本](https://arxiv.org/html/2406.16306v1) | 2024-06-25 | 级联生成在不确定边界切段并比较未完成文本。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [MKA 用融合相似层代替直接删同等深度](https://arxiv.org/html/2406.16330v1) | 2024-06-25 | MKA 用融合相似层代替直接删同等深度。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DemoRank 为列表重排选示例而非原始检索项](https://arxiv.org/html/2406.16332v1) | 2024-06-25 | DemoRank 为列表重排选示例而非原始检索项。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VideoHallucer 区分输入内矛盾和输入外事实](https://arxiv.org/html/2406.16338v1) | 2024-06-25 | VideoHallucer 区分输入内矛盾和输入外事实。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AnnotatedTables 跨表推断前须区分关系标签和真实执行](https://arxiv.org/html/2406.16349v1) | 2024-06-25 | AnnotatedTables 跨表推断前须区分关系标签和真实执行。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [用知识尾部检测决定是否取额外检索上下文](https://arxiv.org/html/2406.16367v1) | 2024-06-25 | 用知识尾部检测决定是否取额外检索上下文。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [UNO-Arena 区分合法动作偏好与序列决策表现](https://arxiv.org/html/2406.16382v1) | 2024-06-25 | UNO-Arena 区分合法动作偏好与序列决策表现。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [通用代码中间表示作为多任务训练桥须单独验证](https://arxiv.org/html/2406.16441v1) | 2024-06-25 | 通用代码中间表示作为多任务训练桥须单独验证。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OTCE 分开稀疏专家职责、递归和末端注意位置](https://arxiv.org/html/2406.16495v1) | 2024-06-25 | OTCE 分开稀疏专家职责、递归和末端注意位置。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [词表增长改变文本码长也改变模型计算分配](https://arxiv.org/html/2406.16508v1) | 2024-06-25 | 词表增长改变文本码长也改变模型计算分配。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [多语蒸馏的初始化传递与蒸馏目标贡献分离](https://arxiv.org/html/2406.16524v1) | 2024-06-25 | 多语蒸馏的初始化传递与蒸馏目标贡献分离。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LLaMA-MoE 补固定 token 预算的切分和语料对照](https://arxiv.org/html/2406.16554v1) | 2024-06-25 | LLaMA-MoE 补固定 token 预算的切分和语料对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [EvalAlign 用明确的人标子目标训练图像评价器](https://arxiv.org/html/2406.16562v1) | 2024-06-25 | EvalAlign 用明确的人标子目标训练图像评价器。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CLEAR 把因果图命名、关系输入和稳健行为分开](https://arxiv.org/html/2406.16605v1) | 2024-06-25 | CLEAR 把因果图命名、关系输入和稳健行为分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MLAAN 保留局部反向，又用辅助路径把较深约束送回](https://arxiv.org/html/2406.16633v1) | 2024-06-25 | MLAAN 保留局部反向，又用辅助路径把较深约束送回。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ShadowLLM 用一个早期预测头近似后续层稀疏选择](https://arxiv.org/html/2406.16635v1) | 2024-06-25 | ShadowLLM 用一个早期预测头近似后续层稀疏选择。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [跨语推理中的知识输入强度需和推理路径分开](https://arxiv.org/html/2406.16655v1) | 2024-06-25 | 跨语推理中的知识输入强度需和推理路径分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Repulsive Score Distillation 通过粒子间相斥改变样本覆盖](https://arxiv.org/html/2406.16683v1) | 2024-06-25 | Repulsive Score Distillation 通过粒子间相斥改变样本覆盖。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [线性复杂度骨干的 scaling 拟合只对受测训练区](https://arxiv.org/html/2406.16690v1) | 2024-06-25 | 线性复杂度骨干的 scaling 拟合只对受测训练区。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [几何对应同时约束多视角噪声及梯度](https://arxiv.org/html/2406.16695v1) | 2024-06-25 | 几何对应同时约束多视角噪声及梯度。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [层级控制用子目标分布替代单点与逐步重选](https://arxiv.org/html/2406.16707v1) | 2024-06-25 | 层级控制用子目标分布替代单点与逐步重选。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SparseK 用可微近似选历史 KV，运行时用硬预算](https://arxiv.org/html/2406.16747v1) | 2024-06-25 | SparseK 用可微近似选历史 KV，运行时用硬预算。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [对象级奖励先核语义契合再看普通游戏中策略学习](https://arxiv.org/html/2406.16748v1) | 2024-06-25 | 对象级奖励先核语义契合再看普通游戏中策略学习。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [把大模型按目标语言装配轻量草稿，保固定验证者](https://arxiv.org/html/2406.16758v1) | 2024-06-25 | 把大模型按目标语言装配轻量草稿，保固定验证者。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Edge Pruning 在读连接上求稀疏电路并保忠实验](https://arxiv.org/html/2406.16778v1) | 2024-06-25 | Edge Pruning 在读连接上求稀疏电路并保忠实验。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [M2Lingual 分开种子覆盖和多轮扩展生成](https://arxiv.org/html/2406.16783v1) | 2024-06-25 | M2Lingual 分开种子覆盖和多轮扩展生成。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RES-Q 用仓版本固定后的正常维护任务评估代码编辑](https://arxiv.org/html/2406.16801v1) | 2024-06-25 | RES-Q 用仓版本固定后的正常维护任务评估代码编辑。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [按字符前缀分支求和校正最大匹配分词偏差](https://arxiv.org/html/2406.16829v1) | 2024-06-25 | 按字符前缀分支求和校正最大匹配分词偏差。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 · MODEL-TOKENIZER · [Ch11](../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事) |
| [长短视觉上下文中受控插图可压低证据读取](https://arxiv.org/html/2406.16851v1) | 2024-06-25 | 长短视觉上下文中受控插图可压低证据读取。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LongVA 从长文本上下文训练迁移到视觉序列](https://arxiv.org/html/2406.16852v1) | 2024-06-25 | LongVA 从长文本上下文训练迁移到视觉序列。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [EAGLE-2 按上下文的草稿置信扩展并重排树](https://arxiv.org/html/2406.16858v1) | 2024-06-25 | EAGLE-2 按上下文的草稿置信扩展并重排树。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 · INFER-SPECULATIVE-DECODING · [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) |
| [Cambrian-1 用空间多尺度汇聚多路视觉塔](https://arxiv.org/html/2406.16860v1) | 2024-06-25 | Cambrian-1 用空间多尺度汇聚多路视觉塔。3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [FreeTraj 在噪声与注意力两处提供有限轨迹约束](https://arxiv.org/html/2406.16863v1) | 2024-06-25 | FreeTraj 在噪声与注意力两处提供有限轨迹约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [StableNormal 分开确定性粗估计与语义引导细化](https://arxiv.org/html/2406.16864v1) | 2024-06-25 | StableNormal 分开确定性粗估计与语义引导细化。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TacoLM 分离文本对齐时钟和 codec 码流生成](https://arxiv.org/html/2406.15752v1) | 2024-06-25 | TacoLM 分离文本对齐时钟和 codec 码流生成。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [随机学习率的驻稳分布结论依 SGD 特定噪声过程](https://arxiv.org/html/2406.16032v1) | 2024-06-25 | 随机学习率的驻稳分布结论依 SGD 特定噪声过程。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Decoder-only 流式转写按块提示缓存并配训练遮罩](https://arxiv.org/html/2406.16107v1) | 2024-06-25 | Decoder-only 流式转写按块提示缓存并配训练遮罩。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [ASR 中间层 biasing loss 分开影响上下文短语与背景](https://arxiv.org/html/2406.16120v1) | 2024-06-25 | ASR 中间层 biasing loss 分开影响上下文短语与背景。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [缺失机制变化时须区分值风险与缺失本身提供的信息](https://arxiv.org/html/2406.16484v1) | 2024-06-25 | 缺失机制变化时须区分值风险与缺失本身提供的信息。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [OAML 用训练潜表示构造候选外样本但仍要保域内结果](https://arxiv.org/html/2406.16525v1) | 2024-06-25 | OAML 用训练潜表示构造候选外样本但仍要保域内结果。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FlowLens 补边缘半精度测时与视场外检测对照](https://arxiv.org/html/2211.11293v3) | 2024-06-25 | FlowLens 补边缘半精度测时与视场外检测对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ReConcile 增同样本下自提示和异模型分歧对照](https://arxiv.org/html/2309.13007v3) | 2024-06-25 | ReConcile 增同样本下自提示和异模型分歧对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [AlignProp 补仅两步更新的视觉受控比较](https://arxiv.org/html/2310.03739v2) | 2024-06-25 | AlignProp 补仅两步更新的视觉受控比较。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [AST-T5 新增更严的 EvalPlus 常规代码正确度](https://arxiv.org/html/2401.03003v4) | 2024-06-25 | AST-T5 新增更严的 EvalPlus 常规代码正确度。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Shortened LLaMA 加深度剪枝叠加 PTQ 的预算控制](https://arxiv.org/html/2402.02834v2) | 2024-06-25 | Shortened LLaMA 加深度剪枝叠加 PTQ 的预算控制。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PromptKD 将已有蒸馏方法扩到实际 LLaMA 比较](https://arxiv.org/html/2402.12842v2) | 2024-06-25 | PromptKD 将已有蒸馏方法扩到实际 LLaMA 比较。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Mirror 补诊断树深和方向同质性](https://arxiv.org/html/2402.14963v2) | 2024-06-25 | Mirror 补诊断树深和方向同质性。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LayerDiffuse 补错误 latent offset 和多层实测费用](https://arxiv.org/html/2402.17113v4) | 2024-06-25 | LayerDiffuse 补错误 latent offset 和多层实测费用。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LlamaFactory 补各种微调技术的可配合同](https://arxiv.org/html/2403.13372v3) | 2024-06-25 | LlamaFactory 补各种微调技术的可配合同。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [延伸计算 token 的论文增输入提示移除干预](https://arxiv.org/html/2403.14932v3) | 2024-06-25 | 延伸计算 token 的论文增输入提示移除干预。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [RBoN 公开开发集选择惩罚强度的评价边界](https://arxiv.org/html/2404.01054v3) | 2024-06-25 | RBoN 公开开发集选择惩罚强度的评价边界。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Anthropic Projects 将项目资料和可见分享快照分开](https://web.archive.org/web/20240625150029id_/https://www.anthropic.com/news/projects) | 2024-06-25 | Anthropic Projects 将项目资料和可见分享快照分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Meta RCA 先按变更候选召回，再按分组投票收窄](https://engineering.fb.com/2024/06/24/data-infrastructure/leveraging-ai-for-efficient-incident-response/) | 2024-06-25 | Meta RCA 先按变更候选召回，再按分组投票收窄。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [erniebot 0.5.7 新记录头为显式客户端 opt-in](https://pypi.org/project/erniebot/0.5.7/) | 2024-06-25 | erniebot 0.5.7 新记录头为显式客户端 opt-in。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Qianfan 0.3.17.1 评价 callback 的实际对象和覆盖时钟](https://pypi.org/project/qianfan/0.3.17.1/) | 2024-06-25 | Qianfan 0.3.17.1 评价 callback 的实际对象和覆盖时钟。重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [多语言视觉文字生成数据需分报图像语种和题目语种](https://arxiv.org/html/2406.15359v1)

[原榜 New #2](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item2)，精确 `2406.15359v1`。§§3–5 对比多语言图文构造与跨语种问答，评估分别改变图中文字、提示和答案的语言条件。所测文字可读性、文本理解和任务精度分开，不能用同一翻译质量或语言文化覆盖解释所有语言差。仅报告，保原文所测条件和反例。

### [MMLU-SR 换名检验答案对原符号的依赖](https://arxiv.org/html/2406.15468v1)

[原榜 New #30](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item30)，精确 `2406.15468v1`。§3.1–4.2/Figs1–3 固定题意，在题干、选项或两侧替换术语并提供定义。准确率下降支持候选模型依赖表面标签的诊断。定义可读性与格式变化也是干预的一部分，因此分差不能直接估计纯推理能力。仅报告，保原文所测条件和反例。

### [DS+ 将小模型的过滤和输入变换分开计入大模型路径](https://arxiv.org/html/2406.15471v1)

[原榜 New #32](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item32)，精确 `2406.15471v1`。§§III-A–C/IV/Fig2 保留小模型提出领域/类置信提示和剪类、输入转换作为两种干预；它们分别改变候选和大模型所见上下文，与只路由大小模型区分。精度、API 请求比例及置信校准需同时验，不推出错误类可安全删。仅报告，保原文所测条件和反例。

### [Twin-Merging 在公共参数基上切换任务增量](https://arxiv.org/html/2406.15479v1)

[原榜 New #38](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item38)，精确 `2406.15479v1`。§3.1–3.3/§4.1–4.5 把共享参数和任务偏差分开，使用输入条件控制要融合的增量。剪去私有残差和输入路由各有消融，不同任务互相干扰与多组驻留容量需分别验。仅报告，保原文所测条件和反例。

### [动态 logits 融合按任务估多模型知识转移权重](https://arxiv.org/html/2406.15480v1)

[原榜 New #39](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item39)，精确 `2406.15480v1`。§3.1–3.3/§4/Tables1–2 比对单任务与多任务，用学生/老师模型的输出级分布组合而非改隐藏共享或合参数。任务选择、重复前向及不可参照的模型分布都影响收益。仅报告，保原文所测条件和反例。

### [SampleAttention 用查询行采样预选全局列并保局部窗](https://arxiv.org/html/2406.15486v1)

[原榜 New #45](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item45)，精确 `2406.15486v1`。§§3.1–5.4 先用少量查询行估计重要 Key 列，再把所选列和滑窗并入块结构，每个头的需求按输入变化。保留注意质量时的近似界依赖值向量条件。消融里过低采样率恶化任务，短上下文不应套长输入对 FlashAttention2 的首 token 加速。仅报告，保原文所测条件和反例。

### [KL-then-Steer 约束未加干预时和误触发时的漂移](https://arxiv.org/html/2406.15518v1)

[原榜 New #57](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item57)，精确 `2406.15518v1`。§§3.1–3.4/Fig1/§5.3 保正常任务和误触发对照。先约束加干预的微调分支接近原模型无干预时的分布，再看选择性激活向量时能否保留对照行为。输入分类误差与目标效果、原任务分数、实际运行费用分别记，有限模型结果不推出安全保证。仅报告，保原文所测条件和反例。

### [剪枝的层重建误差不足以决定任务泛化](https://arxiv.org/html/2406.15524v1)

[原榜 New #61](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item61)，精确 `2406.15524v1`。§§2–4/Fig3/Tables1–2 在相同稀疏率和指定校准条件比较重建目标，低层输出误差与留出困惑度/任务精度排序可能不一致。逐层最优不等全网络目标，保住重建成本、数据来源与实测精度三个分母。仅报告，保原文所测条件和反例。

### [SubLIME 的代表性子集与高判别子集目标不同](https://arxiv.org/html/2406.15527v1)

[原榜 New #62](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item62)，精确 `2406.15527v1`。§3.1–3.2/§4 比较质量分布采样、聚类等子集策略，以尽量复现原得分和排名；另按难度提高模型区分度。代表性评价与强区分评价分开，既有评测矩阵与后续待测群体若变化，须重新验证成绩和排名。仅报告，保原文所测条件和反例。

### [预算租用 GPU 的在线策略以已知可并行加速曲线为前提](https://arxiv.org/html/2406.15560v1)

[原榜 New #69](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item69)，精确 `2406.15560v1`。§2.1–2.2/Fig1 把不同工作负载类型的并行速度、长期租用或按次补足及等待费用分开，明确实际到达序列在线决策与已知离线路径的差别。模型只覆盖设定的需求、计费及可拆任务。仅报告，保原文所测条件和反例。

### [SAIL 将在线提示、响应和偏好构成分开](https://arxiv.org/html/2406.15567v1)

[原榜 New #72](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item72)，精确 `2406.15567v1`。§§3.1–5/Figs1–3/Tables1–2 把策略更新和响应/标签采样写成双层问题，再利用奖励—策略关系做一阶近似。比较固定和在线响应、反馈配置及采样成本，混合分布仍可能有偏，代理不是独立人评。仅报告，保原文所测条件和反例。

### [R3M 把偏好异常作为稀疏变量显式估计](https://arxiv.org/html/2406.15568v1)

[原榜 New #73](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item73)，精确 `2406.15568v1`。§§3.1–4 以带 L1 正则的似然分开估计奖励和异常标签并交替更新；识别一致性依赖异常比例及可辨识条件。§5 的良性控制/普通文本实验保实际人工噪声与任务指标；群体合法偏好差不自动等同离群错误。仅报告，保原文所测条件和反例。

### [LM-Polygraph 将整答拒答和句内事实不确定性分开](https://arxiv.org/html/2406.15627v1)

[原榜 New #96](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item96)，精确 `2406.15627v1`。§§2–5 分别测抽样/白盒不确定性、选择性回答与声明级判断，分析校准前后指标及单位归一。事实标签的可靠性、采样费用和覆盖率影响解释，系统级拒答与局部断言排序不能互代。仅报告，保原文所测条件和反例。

### [低保真触觉可作预训监督而推理仅用视觉](https://arxiv.org/html/2406.15639v1)

[原榜 New #102](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item102)，精确 `2406.15639v1`。§§3.1–4 明确传感器只参与预训，最终用视觉执行；受测插接场景中作者的低保真方案较纯视觉基线有益，但最佳用触觉设置仍落后于 GelSight。仅普通台架，感知标定、夹持失败与泛化要单验。仅报告，保原文所测条件和反例。

### [FIRST 从一个生成位置的候选标记 logits 得到初排](https://arxiv.org/html/2406.15657v1)

[原榜 New #111](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item111)，精确 `2406.15657v1`。§3.2/§4.2–4.4/Figs1–2 用列表监督使首个输出位置区分不同候选编号，按得分构造顺序，免去逐项输出。原任务排序与实际延时均按窗口、初始召回、候选数和所测检索集理解。仅报告，保原文所测条件和反例。

### [自改对照需保真值未提示和正确初答损失](https://arxiv.org/html/2406.15673v1)

[原榜 New #116](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item116)，精确 `2406.15673v1`。§§2.2/4–5/T1 对比中性和带预设错误提示、温度及已有初答。从初始对/错拆分转移，观察局部配置下自改可有收益；提示与随机性不能提供外部真值认证，不推广到任意核验错误。仅报告，保原文所测条件和反例。

### [video-SALMONN 用多分辨率因果汇聚对齐音画](https://arxiv.org/html/2406.15704v1)

[原榜 New #129](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item129)，精确 `2406.15704v1`。§3.1–3.3/Fig1 将帧、语音等特征按细粒度时序联接，使用多分辨率 Q-Former 和训练多样性项。§5.2–5.4 分别测分辨率、音画混训和支路消融，算力和不同声轨任务分开，不能由特定测试推出通用同步理解。仅报告，保原文所测条件和反例。

### [事实记忆容量受事实数和曝光轮数共同限制](https://arxiv.org/html/2406.15720v1)

[原榜 New #136](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item136)，精确 `2406.15720v1`。§§2–5/Figs2–3 以 Wikidata 和受控表训练用问答指标估计可记事实，固定轮数再比模型，分开重复/同义关联样本与独立事实。重复曝光、任务词面、收敛阈值会移动拟合，不能外推普通语料的通用知识容量。仅报告，保原文所测条件和反例。

### [RankAdaptor 按剪后层形状与资源重新分配 rank](https://arxiv.org/html/2406.15734v1)

[原榜 New #140](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item140)，精确 `2406.15734v1`。§§2.3/3.1–3.2 与 §4.2–4.3，一次结构剪枝已改变层宽，训练代理分配各层的适配 rank 并作预算搜索。与固定 rank 的任务与资源各用同配置理解，未把控制器对另骨干的收益当通例。仅报告，保原文所测条件和反例。

### [I2V 的条件图过强能压低采样运动](https://arxiv.org/html/2406.15735v1)

[原榜 New #141](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item141)，精确 `2406.15735v1`。§3.1–4/Figs2–3 用已知干净视频构造扰动后观察去噪轨迹，区分条件画面复制与原视频运动。训练/采样更换条件影响时同时看静态对齐、身份稳定和运动；这里的泄漏是条件画面过度复制的生成现象。仅报告，保原文所测条件和反例。

### [EDGE-LLM 分层压缩、适配层选择和聚合决策各计费](https://arxiv.org/html/2406.15758v1)

[原榜 New #151](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item151)，精确 `2406.15758v1`。§§3.2–4.4/§5 按层安排压缩与更新，再按硬件块、搜索成本及投票读取验收。模型适配精度、估计资源和实际端侧训练费用需分开，结果依作者硬件和骨干。仅报告，保原文所测条件和反例。

### [表格补全区分条件不确定与不必要的多样化](https://arxiv.org/html/2406.15762v1)

[原榜 New #153](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item153)，精确 `2406.15762v1`。§§3.1–3.4/4.1–4.4 将扩散补全写成分布变化，减掉部分促多样项，以条件观测固定评估数据。作者不同缺失强度和表数据下的误差、参数敏感性与生成多样性分别计，不把补出的值等同观测。仅报告，保原文所测条件和反例。

### [AllMatch 将低置信伪标记分为负类约束而非硬正例](https://arxiv.org/html/2406.15763v1)

[原榜 New #154](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item154)，精确 `2406.15763v1`。§§3.2–3.4/Fig2/§4.1–4.4 学习状态按类调整阈值，剩余样本仍加入二元一致性约束；阈值、类别不平衡和训练额外负例分别做消融。不能用特定图像测试替代标签噪声与 OOD 控制。仅报告，保原文所测条件和反例。

### [隐性 attention sink 的贡献依头、位置和任务](https://arxiv.org/html/2406.15765v1)

[原榜 New #156](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item156)，精确 `2406.15765v1`。§4.1–4.3 与 §5.2–5.4 可视化并在解码干预非首 token 的集中注意，keep/shift 的比较揭示有用和无用情形。不能按单一 attention 阈值决定 token 可删除、任务准确或多查询下的缓存安全。仅报告，保原文所测条件和反例。

### [Attention 子层可按残差前后近似挑掉，需验任务退化](https://arxiv.org/html/2406.15786v1)

[原榜 New #169](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item169)，精确 `2406.15786v1`。§§3.1–3.3/§4/Figs1–2 对照按相似度删注意、删 MLP 和删整个块，分开吞吐、任务质量和同剪除量的表现。精度允许的比例受骨干、标定输入及任务影响。仅报告，保原文所测条件和反例。

### [鲁棒约束 RL 中最坏分布的回报和约束须联合验](https://arxiv.org/html/2406.15788v1)

[原榜 New #171](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item171)，精确 `2406.15788v1`。§§2–5 在作者强对偶和指定不确定集条件下讨论局部最坏响应与总约束，给出某些鲁棒约束情形贪婪策略不可计算问题。只保有限数学模型和成本，不采用自动驾控或外部控制方案。仅报告，保原文所测条件和反例。

### [非线性表示相关可用配对样本的内禀维数落差探查](https://arxiv.org/html/2406.15812v1)

[原榜 New #184](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item184)，精确 `2406.15812v1`。§3–4 用两个表示及其配对组合比较 intrinsic dimension，与线性对照和合成控制分开。观察依赖采样、维数估计及数据对齐，关联不能认证方向、模态共享的全部信息或可替换性。仅报告，保原文所测条件和反例。

### [CaT-Bench 计划的时间先后与因果依赖分开评分](https://arxiv.org/html/2406.15823v1)

[原榜 New #188](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item188)，精确 `2406.15823v1`。§§3–5/Fig1 把同一良性计划的步骤依赖标成人类核验的题，再分别验关系预测和解释，问答正确不代表解释被人认可。构造计划、少数结构和人工评价是范围。仅报告，保原文所测条件和反例。

### [视频合成按对象反演，再在共享去噪中注入互依特征](https://arxiv.org/html/2406.15829v1)

[原榜 New #189](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item189)，精确 `2406.15829v1`。§§4.1–4.3/§5 将对象各自 DDIM 倒推与共享合成分开，组合首帧后注入特征/attention 保持身份和运动，最后以遮挡、运动和多源控制对比。演示与作者合成预算不认证物理合理性。仅报告，保原文所测条件和反例。

### [用动态保持的抽象学习多步 options 下的规划](https://arxiv.org/html/2406.15850v1)

[原榜 New #197](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item197)，精确 `2406.15850v1`。§§3–5/Fig1 将低层执行和抽象状态区分，按 option 后的目标转移/折扣构造可规划表示。作者普通模拟的抽象动力学对照有有限假设，不是任意新环境的控制保证。仅报告，保原文所测条件和反例。

### [BigCodeBench 补同题测试和工具调用重合的分母](https://arxiv.org/html/2406.15877v1)

[原榜 New #209](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item209)，精确 `2406.15877v1`。[06-18T14:29:10Z 原作者看板](https://web.archive.org/web/20240618142910id_/https://bigcode-bench.github.io/)已公开 Complete/Instruct、greedy pass@1 及缺前缀补齐，不重复采用。新技稿 §4.2/Table2 区分 60 个模型中普通程序通过与未通过时的库/函数集合包含关系，完全通过的程序也可选不同函数；调用重合只是描述，作者测试未单独验证每次 API 调用质量。仅报告，保原文所测条件和反例。

### [树上的低位移秩积分与一般图的树近似误差分开](https://arxiv.org/html/2406.15881v1)

[原榜 New #211](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item211)，精确 `2406.15881v1`。§§3.1–3.2/4.1–4.4 对有限树权重结构作矩阵乘法化简，与暴力树积分的数值对齐、用树近似一般图的失配、应用到注意位置项的任务精度分别度量。复杂度与速度仅对给定规模和内核。仅报告，保原文所测条件和反例。

### [SimSMoE 分开处理 expert 使用均衡和表示相似](https://arxiv.org/html/2406.15883v1)

[原榜 New #213](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item213)，精确 `2406.15883v1`。§§2.2/3–4 先观测专家在稀疏训练中的相似表示，再对指定门控 pair 增加区分训练信号和实验。路由计数均衡不能证明功能多样，正则费用和所比模型训练量须另列。仅报告，保原文所测条件和反例。

### [LANA 按当前策略构造不断调整的偏好对手](https://arxiv.org/html/2406.15890v1)

[原榜 New #217](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item217)，精确 `2406.15890v1`。§2.1/§§3–5 以 mirror descent 组织当前与改良对手的行为样本，比较在线采样和静态配置。仍依赖可评估的反馈、训练与参照控制，固定实验的收敛假设不代表任何偏好模型的真实人口效用。仅报告，保原文所测条件和反例。

### [概念漂移下用不变子空间限制观测数据的目标推断](https://arxiv.org/html/2406.15904v1)

[原榜 New #222](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item222)，精确 `2406.15904v1`。§§2–4/Fig1 在给定线性结构、有源域标签/目标无标签协变量时拟合代理风险并优化子空间；变量混杂与协变量新支持分开。结论依作者特定不变条件，不当作无目标标签的分布移保证。仅报告，保原文所测条件和反例。

### [固定题干只换选项顺序可识别短答案位置偏好](https://arxiv.org/html/2406.15981v1)

[原榜 New #257](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item257)，精确 `2406.15981v1`。§§4.1–5/Figs2–3 对相同任务重排标签并保其含义，和摘要实验的位置取样分开。早末项偏好可能来自答案读取形式，不能由任务准确率单列长文本原因。仅报告，保原文所测条件和反例。

### [图问答把语义、数字、结构和推理移位逐类别验](https://arxiv.org/html/2406.15992v1)

[原榜 New #264](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item264)，精确 `2406.15992v1`。§§2–5/Tables1–4 分开同分布、来自简单模式的迁移和更困难结构/推理的泛化，报告固定模型与任务下弱或负迁移。合成图训练方式限制能把失败归到哪一层。仅报告，保原文所测条件和反例。

### [训练期间显式用文档表示选择可追踪记忆项](https://arxiv.org/html/2406.15996v1)

[原榜 New #265](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item265)，精确 `2406.15996v1`。§§3.1–4.2/§5 用文档向量软遮罩局部记忆项，正确文档与其他文档表示在损失分开；在 Pythia-1B WikiText 的有限训练做回忆和困惑度。对此需额外训练控制，评估不认证归因、遗忘或访问权限。仅报告，保原文所测条件和反例。

### [RepNeXt 将训练多尺度卷积分块合并到部署算子](https://arxiv.org/html/2406.16004v1)

[原榜 New #270](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item270)，精确 `2406.16004v1`。§3.2–3.3/§4.1–4.4 比较训练时的 chunk/copy 设计和端侧折叠后的工作点。实际 kernel、数据形状、模型参数和下游效果分别核，参数等价时也不能直接换算延迟。仅报告，保原文所测条件和反例。

### [规则向量的干预效果可能分散在多个 token 位置](https://arxiv.org/html/2406.16007v1)

[原榜 New #273](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item273)，精确 `2406.16007v1`。§§3–5/Figs2–7 比较单位置、不同层与多位置组合，分别用事实读出和分类规则测试。激活干预的证据只覆盖给定模板、层和任务，不能由这几个组件认证完整通用执行线路。仅报告，保原文所测条件和反例。

### [文档位置基线能分别校准重排与生成注意](https://arxiv.org/html/2406.16008v1)

[原榜 New #274](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item274)，精确 `2406.16008v1`。§§3.1–4.3 Eq.2–6/T3/Figs5–6 用占位文件估位置偏好，从内容平均注意中扣除；重排只改代理，生成先对差值作温度 Softmax，再按文档组非负缩放、保组内比例和文档区总质量。所测最后16层、NQ/SynthWiki 任务/10与20文档及额外前向各自成立；位置本身有信息时另验。整合见 [Ch22](../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用)。

### [关系数据库的多表字段可当检索查询的无序上下文](https://arxiv.org/html/2406.16013v1)

[原榜 New #275](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item275)，精确 `2406.16013v1`。§§3.2–5/Fig1 汇聚与短查询相关的多个关系字段，无须事先为每次请求固定字段次序。字段选择和关系结构是显式先验；效果限所测仓/文本检索，没有库权限或生产质量证据。仅报告，保原文所测条件和反例。

### [AudioBench 分轴考察语音内容、环境声和说话人特征](https://arxiv.org/html/2406.16020v1)

[原榜 New #277](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item277)，精确 `2406.16020v1`。§3–4/T1 等整理指标和训练来源，按音轨任务区分错误，保模型是否实际支持该输入；选择性有缺测、语种及模型覆盖的限制，结果不能代听感、实时性或一揽子音频能力。仅报告，保原文所测条件和反例。

### [规划解码探针以目标、历史和任务未来拆分条件](https://arxiv.org/html/2406.16033v1)

[原榜 New #281](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item281)，精确 `2406.16033v1`。§§2/4–5/Figs2–3 先在普通 Blocksworld 验释选择的中间层，再回看依赖的目标与已行动历史。表征可解码、替换干预和真实执行是不同证据，人工图规模不符真实规划领域。仅报告，保原文所测条件和反例。

### [PORT 用可控数学反例和弱模型轨迹构造偏好对](https://arxiv.org/html/2406.16061v1)

[原榜 New #293](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item293)，精确 `2406.16061v1`。§2.2/Fig1/§3.2–3.6 对比数字扰动、较弱采样答案与普通 SFT/DPO 变体。自动生成的负例范围及正确末答的规则同评估，不把数学增益认作任意轨迹的过程真值。仅报告，保原文所测条件和反例。

### [FastMem 在当前请求先优化末层 FFN 再生成](https://arxiv.org/html/2406.16069v1)

[原榜 New #298](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item298)，精确 `2406.16069v1`。§§3.3–3.5/4.2–4.4 用当前提示的条件做短步局部更新；控制哪些 token 参与及不同解码路径，在阅读/抽取格式任务各验。须单计 prompt 训练、请求间状态重置和可能的过拟合。仅报告，保原文所测条件和反例。

### [算术多步推理在捷径与逐链解法之间可能随题变化](https://arxiv.org/html/2406.16078v1)

[原榜 New #303](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item303)，精确 `2406.16078v1`。§§2–4/Figs1–2/T1 通过受控干扰项和剩余步距离，对照初期捷径与后期逐链选择。所测启发式和生成配置可推反例，不能断言所有模型都有统一的额外搜索过程。仅报告，保原文所测条件和反例。

### [Diff-SR 以扩散学习转移表示但不在部署逐步采样](https://arxiv.org/html/2406.16121v1)

[原榜 New #322](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item322)，精确 `2406.16121v1`。§§3.1–3.3/5.1–5.2 比较扩散转移向量参与策略优化与按扩散生成动作，说明表征训练、近似动力学和普通模拟任务的性能各计。理论分解条件不证明迁移一定生效。仅报告，保原文所测条件和反例。

### [跨语言知识迁移与基本翻译能力需要分别验](https://arxiv.org/html/2406.16135v1)

[原榜 New #326](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item326)，精确 `2406.16135v1`。§§2–4 以翻译、跨语表示与知识问答分行评估。作者比较混语输入和混语微调，目标语下的事实获取失配不会由较高翻译质量自动消失；模型接触的训练语言及知识领域限定转移结论。仅报告，保原文所测条件和反例。

### [Frame-semantic RAG 保检索候选与回复事实指标两重检验](https://arxiv.org/html/2406.16167v1)

[原榜 New #342](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item342)，精确 `2406.16167v1`。§§3–5 将框架语义及关系当检索索引信号，和纯词面/嵌入基线及定性错误比较。在作者题集上即便找对语义框架仍可能无足够证据；框架覆盖/关系标注费另计。仅报告，保原文所测条件和反例。

### [图推理基准分组合成结构及求解通道](https://arxiv.org/html/2406.16176v1)

[原榜 New #347](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item347)，精确 `2406.16176v1`。§§3–5 对各类图结构/来源构造固定问题，分别衡量直接文本求解和普通代码计算后的指标。工具可运行和产生正确图答案是两道判断，作用范围限明确定义而非任意现实图。仅报告，保原文所测条件和反例。

### [Consistency distillation 的统计率限定教师与离散网格](https://arxiv.org/html/2406.16213v1)

[原榜 New #364](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item364)，精确 `2406.16213v1`。§§3–5 Theorem1/证明草图把教师 score 近似、时间与采样误差分别放入上界。结论依目标分布光滑和给定函数族/网格，不能用理论 Wasserstein 率推断实际训练墙钟或视觉样本质量。仅报告，保原文所测条件和反例。

### [将多个可计算语言控制指标同时用于训练](https://arxiv.org/html/2406.16229v1)

[原榜 New #372](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item372)，精确 `2406.16229v1`。§§3–5 把词面/句法等指标量化，检验多目标训练和单目标偏差是否能同时达成。控制命中、生成有效性与同题回答质量分别验，自动指标需外部语义复核。仅报告，保原文所测条件和反例。

### [熵调整神经元关联输出缩放而非新知识](https://arxiv.org/html/2406.16254v1)

[原榜 New #382](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item382)，精确 `2406.16254v1`。§3.1–3.4/§4 与 Fig1 干预单元时区分 logit 分布熵、特定 token 频率和输出投影近零空间。能变置信但语义/正确性未相应变化的控制是关键，模型族观察未证明唯一因果或全局校准。仅报告，保原文所测条件和反例。

### [S3T 隔离可删除的微调子集与共享基座](https://arxiv.org/html/2406.16257v1)

[原榜 New #384](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item384)，精确 `2406.16257v1`。§§3.1–3.4/4.1–4.3 将任务样本按 shard/slice 隔离再按依赖装接 PEFT，在请求后仅处理影响支路。文中只假设删除作用于私有微调集，结果的目标模型、重训练预算和剩余质量须分别检查，不外推通用隐私。仅报告，保原文所测条件和反例。

### [Video-Infinity 以局部邻段和低量全局上下文换通信](https://arxiv.org/html/2406.16260v1)

[原榜 New #387](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item387)，精确 `2406.16260v1`。§§4.1–4.2/5/Figs2–3 将视频 latent 切成多 GPU 段，空间模块独立、时序段用双范围 attention 并周期通信，现场通信量和视频质量独立于段数。作者测试处理更长片段并非均可保跨段运动或相同各步确切上下文。仅报告，保原文所测条件和反例。

### [NoCha 用真人配对长篇陈述验长输入条件](https://arxiv.org/html/2406.16264v1)

[原榜 New #389](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item389)，精确 `2406.16264v1`。§§2–4 Fig1/T1–2 对古旧数据常被学到的风险，以读者写的新书真/假陈述配对，加入全篇可见与无文本控制；答案平衡、成对正确和可读文档另计，不能声称已排除训练接触。仅报告，保原文所测条件和反例。

### [生成缺物诊断与补语义特征需分开](https://arxiv.org/html/2406.16272v1)

[原榜 New #393](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item393)，精确 `2406.16272v1`。§§2.1–3.2 与 §4 实例先用注意和对象覆盖找被忽略词，再通过特征增强影响去噪，配对评简单多物体题。注意热区不等对象真出现，独立计内容忠实和构图漂移。仅报告，保原文所测条件和反例。

### [Approx-BP 和 MS-BP 分别近似梯度与共享激活存储](https://arxiv.org/html/2406.16282v1)

[原榜 New #398](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item398)，精确 `2406.16282v1`。§§4.1–5.2/6.1–6.3/T2–4 介于重计算和全缓存之间：受选激活函数用近似梯度，归一化与后续操作在条件满足时共享激活驻留。ViT、LLaMA 和 RoBERTa 的显存、训练误差和任务成绩分别比较，存在不降显存组合。仅报告，保原文所测条件和反例。

### [模拟协同规划分别记录可见状态、通信与动作落实](https://arxiv.org/html/2406.16294v1)

[原榜 New #404](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item404)，精确 `2406.16294v1`。§§3–5/Fig1 用对象互动的文本环境区分共同任务、局部观察及通信。EmMem 使用环境中可验证状态；动作参数错误和最终完成分开。只考察普通模拟任务，不采用外部操作链或物理可靠性。仅报告，保原文所测条件和反例。

### [量化时用可学习奇异值变化补档位误差](https://arxiv.org/html/2406.16299v1)

[原榜 New #407](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item407)，精确 `2406.16299v1`。§§3.1–3.3/4.1–4.3 对受控权重/激活量化分别测 LSI 层，训练平滑/裁剪和奇异值修正受量化法及底模范围。需要发放后变换/运行的实际工件才能把精度结果接成运行收益。仅报告，保原文所测条件和反例。

### [级联生成在不确定边界切段并比较未完成文本](https://arxiv.org/html/2406.16306v1)

[原榜 New #412](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item412)，精确 `2406.16306v1`。§§4.1–4.2/5.1 对语义较完整的前缀用奖励排序，对高不确定分段保继续采样与终答检查。普通任务的相关和解码成本分开；未完成奖励近似单调是经验条件，不能只保高分前缀即证明总目标。仅报告，保原文所测条件和反例。

### [MKA 用融合相似层代替直接删同等深度](https://arxiv.org/html/2406.16330v1)

[原榜 New #422](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item422)，精确 `2406.16330v1`。§§2.1–2.2/3.1–3.4 在校准输入的层几何关系上估相邻候选与融合规则，比较剪同等参数的任务精度以及加量化时的差。迁移质量依输入相关性，不许将层近似等同功能等价。仅报告，保原文所测条件和反例。

### [DemoRank 为列表重排选示例而非原始检索项](https://arxiv.org/html/2406.16332v1)

[原榜 New #423](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item423)，精确 `2406.16332v1`。§§3.1–4.4 和实验对比先估示例效用、再用 retriever 和 reranker 选上下文范例。在固定评语料和留出排序任务看示例匹配改进，额外候选预算与内容先验仍决定收益。仅报告，保原文所测条件和反例。

### [VideoHallucer 区分输入内矛盾和输入外事实](https://arxiv.org/html/2406.16338v1)

[原榜 New #425](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item425)，精确 `2406.16338v1`。§3.1–3.3/§4 分开时序、物体和动作等可见反例与需外部知识的陈述，保题生成方式及模型输入差；跨错误类型平均不能替代对输入可见证据的核验。仅报告，保原文所测条件和反例。

### [AnnotatedTables 跨表推断前须区分关系标签和真实执行](https://arxiv.org/html/2406.16349v1)

[原榜 New #432](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item432)，精确 `2406.16349v1`。§§3–5 公开带模型标注的表集合；SQL→Rel 与表格分类是不同评价，few-shot 转写及标注目标选择各影响结论。只采数据条件与良性离线评价，不推出新数据库接入能力。仅报告，保原文所测条件和反例。

### [用知识尾部检测决定是否取额外检索上下文](https://arxiv.org/html/2406.16367v1)

[原榜 New #440](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item440)，精确 `2406.16367v1`。§§3–5 分开内部模型估计的稀有度与检索实际帮助，同问题比较不同检索策略和条件。词频/置信代理与真实训练曝光并不等同，开放域题用途有限，检索成本与命中分别计。仅报告，保原文所测条件和反例。

### [UNO-Arena 区分合法动作偏好与序列决策表现](https://arxiv.org/html/2406.16382v1)

[原榜 New #448](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item448)，精确 `2406.16382v1`。§§3.3–5 在有限回合桌游用 Monte Carlo 模拟监控行为，分别衡量非法动作、正确选择与竞技结果。强对手与随机发牌改变分布；离线评分不证明通用顺序决策。仅报告，保原文所测条件和反例。

### [通用代码中间表示作为多任务训练桥须单独验证](https://arxiv.org/html/2406.16441v1)

[原榜 New #483](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item483)，精确 `2406.16441v1`。§§2–4 跨普通提交代码生成任务构造统一代码数据并作多任务 SFT，比较执行或静态结果和各子集。限定合法常规功能，样本覆盖与训练格式变化一起发生，不能将局部收益归于统一表示一个因素。仅报告，保原文所测条件和反例。

### [OTCE 分开稀疏专家职责、递归和末端注意位置](https://arxiv.org/html/2406.16495v1)

[原榜 New #507](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item507)，精确 `2406.16495v1`。§§3.1–3.3/4.1–4.2 比较选择性 SSM、注意力和跨域分配组合，末端注意力保留/放置有作者消融。单次配置的训练/预测与一般架构扩展、动态路由成本及长期状态分开。仅报告，保原文所测条件和反例。

### [词表增长改变文本码长也改变模型计算分配](https://arxiv.org/html/2406.16508v1)

[原榜 New #514](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item514)，精确 `2406.16508v1`。§§2–4 在受测多语料和模型尺寸分别比初训词表与继续训练换词表，对比训练损失和容量权衡。保非 embedding 计算、输入 token 变化及新词向量初始化，不能把单项困惑度当等数据等墙钟。仅报告，保原文所测条件和反例。

### [多语蒸馏的初始化传递与蒸馏目标贡献分离](https://arxiv.org/html/2406.16524v1)

[原榜 New #519](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item519)，精确 `2406.16524v1`。§§3.1–3.4/4.1–4.3 将复制多语教师部分权重、随机初始化、使用训练语数据及仅蒸馏损失变体作对照。低资源迁移依教师已有能力和语言标签，初始复制的效果不应全归蒸馏步骤。仅报告，保原文所测条件和反例。

### [LLaMA-MoE 补固定 token 预算的切分和语料对照](https://arxiv.org/html/2406.16554v1)

[原榜 New #531](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item531)，精确 `2406.16554v1`。[2024-02-06 原作者项目](https://web.archive.org/web/20240206022324id_/https://github.com/pjlab-sys4nlp/llama-moe)已公开在 LLaMA2 FFN 切专家并续训，含 random/clustering、优化的语料混合；[当日卡更新](https://huggingface.co/llama-moe/LLaMA-MoE-v1-3_5B-4_16/blob/a9d7c3dbcf76616240a40b03cc26c55d0af63195/README.md)对比 2023-12 固定版仅引文。当天预印本 §§5.5–5.7/Figs3–4 首见对照等 token 比多切分和混合方案，并测同活动参数与模型的边界。作者仅 LLaMA2-7B、数个 top-k/专家数组与有限 token 预算，不能复评首机制或断言更省运行。仅报告，保原文所测条件和反例。

### [EvalAlign 用明确的人标子目标训练图像评价器](https://arxiv.org/html/2406.16562v1)

[原榜 New #535](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item535)，精确 `2406.16562v1`。§§3–5 检查图像的指定对象/关系和其他标注标准的分项得分，固定标注可靠性与基线，模型人评一致性随数据和项目变化，不能当单一美观/真实质量授权。仅报告，保原文所测条件和反例。

### [CLEAR 把因果图命名、关系输入和稳健行为分开](https://arxiv.org/html/2406.16605v1)

[原榜 New #548](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item548)，精确 `2406.16605v1`。§§2.1–2.3/3.1/4.2–4.3 重新表述在受控图上的关系与任务，比较猜测基线和格式变化。测到符号任务稳定性依人工构造与图规模，不由正确标签推察现实因果识别。仅报告，保原文所测条件和反例。

### [MLAAN 保留局部反向，又用辅助路径把较深约束送回](https://arxiv.org/html/2406.16633v1)

[原榜 New #564](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item564)，精确 `2406.16633v1`。§§III–IV/Fig2 比较纯端到端和只有局部标签的已有分块学习，额外监督路径影响分块表征。给定图像分类的内存收益、额外辅助模块训练费和目标表现分别验，无任意并行/骨干保证。仅报告，保原文所测条件和反例。

### [ShadowLLM 用一个早期预测头近似后续层稀疏选择](https://arxiv.org/html/2406.16635v1)

[原榜 New #565](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item565)，精确 `2406.16635v1`。§§3–5/Figs1–2 以激活与梯度相关量估计移除误差，集中预测后续层实例化 mask，和独立多头与不同裁剪判据比较。预估开销、选择路径与端到端时钟/精度分开。仅报告，保原文所测条件和反例。

### [跨语推理中的知识输入强度需和推理路径分开](https://arxiv.org/html/2406.16655v1)

[原榜 New #569](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item569)，精确 `2406.16655v1`。§§2–4 划分无需外部知识的受控推理与含知识前提的题，观察隐藏表示/重合度并看答分。输出共享或局部神经元重合不能单独证明跨语共享了同一机制。仅报告，保原文所测条件和反例。

### [Repulsive Score Distillation 通过粒子间相斥改变样本覆盖](https://arxiv.org/html/2406.16683v1)

[原榜 New #582](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item582)，精确 `2406.16683v1`。§§4.1–4.3/5 用样本集合近似概率流，比较仅逐样本密度引导与额外排斥项在正常图像条件采样的多样性。代价含样本间计算，先验或参数变化使结果不等于从正确新分布直接采样。仅报告，保原文所测条件和反例。

### [线性复杂度骨干的 scaling 拟合只对受测训练区](https://arxiv.org/html/2406.16690v1)

[原榜 New #586](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item586)，精确 `2406.16690v1`。§§2.2–4 分别定义参数/FLOPs，在固定作者数据与损失按规模拟合，再对照已测骨干。有限区间 exponent 不证明计算分摊、长窗口、任务准确及部署实际吞吐。仅报告，保原文所测条件和反例。

### [几何对应同时约束多视角噪声及梯度](https://arxiv.org/html/2406.16695v1)

[原榜 New #588](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item588)，精确 `2406.16695v1`。§§4.1–4.4/5.1–5.3 用已有对应关系让邻视角共享相关噪声和梯度；精确对应失误、可见性与隐藏区域均影响。只采常规模型资产的作者对照与内部一致，非 3D 真值。仅报告，保原文所测条件和反例。

### [层级控制用子目标分布替代单点与逐步重选](https://arxiv.org/html/2406.16707v1)

[原榜 New #594](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item594)，精确 `2406.16707v1`。§§3.1–3.4/5.1–5.2/Fig1 高层在多个低层步上设一个可执行子目标，并定期更新；相比点估计在普通模拟中分报控制与 online 费用。低级失败、生效 horizon 和现实安全界不随模拟结果放宽。仅报告，保原文所测条件和反例。

### [SparseK 用可微近似选历史 KV，运行时用硬预算](https://arxiv.org/html/2406.16747v1)

[原榜 New #615](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item615)，精确 `2406.16747v1`。§§3.2–3.5/4.1–4.3 区分训练中的可微选择、运行时维护入选缓存及在长检索下的质量反侧。选项的近似与部署额外状态/真实访存各计，训练并行度不等服务峰值。仅报告，保原文所测条件和反例。

### [对象级奖励先核语义契合再看普通游戏中策略学习](https://arxiv.org/html/2406.16748v1)

[原榜 New #616](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item616)，精确 `2406.16748v1`。§§2–4/Figs2/4 用对象关系为给定目标建立可检查代理，和已知游戏奖励相关度、同训练预算策略表现分报。限普通模拟环境，相关不能给执行授权或验真每个奖励对象。仅报告，保原文所测条件和反例。

### [把大模型按目标语言装配轻量草稿，保固定验证者](https://arxiv.org/html/2406.16758v1)

[原榜 New #621](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item621)，精确 `2406.16758v1`。§§2.1–2.3/3/Fig2 针对语种训练较小草稿，大模型仍负责接受或重做歧义位置。WMT 测试的目标分布、接受率与端到端时钟分别说明，不能外推文件规模、任意 tokenizer 或长批。仅报告，保原文所测条件和反例。

### [Edge Pruning 在读连接上求稀疏电路并保忠实验](https://arxiv.org/html/2406.16778v1)

[原榜 New #628](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item628)，精确 `2406.16778v1`。§§2–5/Fig1 先展开残差读关系再优化连接 mask，按边数与保留输出行为比较节点/其他边干预；用留出语料和 13B 单案例限制方法。依 corrupt/clean 对照分布，忠实度与完整性需各验。仅报告，保原文所测条件和反例。

### [M2Lingual 分开种子覆盖和多轮扩展生成](https://arxiv.org/html/2406.16783v1)

[原榜 New #633](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item633)，精确 `2406.16783v1`。§§3.1–3.3/4–5/T1 多语数据按资源层级选种子，以受控扩展加入轮次，对照数据来源和训练基线。低资源群体与多轮一致性不共享分母，模型撰写样本仍需外部语义复核。仅报告，保原文所测条件和反例。

### [RES-Q 用仓版本固定后的正常维护任务评估代码编辑](https://arxiv.org/html/2406.16801v1)

[原榜 New #642](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item642)，精确 `2406.16801v1`。§§3.1–3.3/4.1–4.2/Fig1 分开任务来源、规定提交接口以及仓级离线验证。仅保良性代码维护、测试依赖和评判条件；部分测试通过不能证明修改完备或安全。仅报告，保原文所测条件和反例。

### [按字符前缀分支求和校正最大匹配分词偏差](https://arxiv.org/html/2406.16829v1)

[原榜 New #655](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item655)，精确 `2406.16829v1`。§§2.2/3.1–3.2/4/Fig1 保已稳定 token 区，将剩余字符前缀可达 token 化路径概率求和再条件化。WordPiece/MaxMatch 的假设、候选分支成本及留出集结果须同时标；Ch11 已有字符序列边缘化与精确边界。已有覆盖见 [Ch11](../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事)。

### [长短视觉上下文中受控插图可压低证据读取](https://arxiv.org/html/2406.16851v1)

[原榜 New #666](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item666)，精确 `2406.16851v1`。§§3.1–3.2/4–5/Fig2 同问题只插入受控干扰图片或增多原图实例，区分单图证据和多图对应。过滤碰巧也含答案的干扰物并不能排除模型位置偏好；质量限 LoCoVQA 的接受条件。仅报告，保原文所测条件和反例。

### [LongVA 从长文本上下文训练迁移到视觉序列](https://arxiv.org/html/2406.16852v1)

[原榜 New #667](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item667)，精确 `2406.16852v1`。§3.1–3.2/§§4–5/T1 先延伸语言上下文，再用较短视觉训练对齐；长视频 V-NIAH 与影像短任务分别验。更多可放帧数不等视觉因果推理，模型受 frame rate、视觉 token 数与任务生成条件限制。仅报告，保原文所测条件和反例。

### [EAGLE-2 按上下文的草稿置信扩展并重排树](https://arxiv.org/html/2406.16858v1)

[原榜 New #670](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item670)，精确 `2406.16858v1`。§§3.1–4.2/5 比较 token 接受率与上下文相关近似，扩展和 rerank 后仍由独立目标模型确认。速度取决于阈值、验证批次及实际接受深度，保目标采样语义与配置限制；Ch48 已有该动态树。已有覆盖见 [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact)。

### [Cambrian-1 用空间多尺度汇聚多路视觉塔](https://arxiv.org/html/2406.16860v1)

[原榜 New #671](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item671)，精确 `2406.16860v1`。§§3.2–5/§6 以 CV-Bench 分开 2D/3D、比较冻结骨干和多个视觉塔、以固定网格跨尺度取视觉 token。数据混合与连接器消融分开，视觉 token 预算与实际墙钟无直接换算。同期作者项目、预印本与可公开型号各保角色。仅报告，保原文所测条件和反例。

### [FreeTraj 在噪声与注意力两处提供有限轨迹约束](https://arxiv.org/html/2406.16863v1)

[原榜 New #673](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item673)，精确 `2406.16863v1`。§§3.2–3.4/4.1–4.2 把轨迹信号放在初始采样与生成中的条件路径，分别移除这些信号测作品位移和外观。限定离线正常视频；跨对象遮挡及延长窗口并非普适轨迹执行保证。仅报告，保原文所测条件和反例。

### [StableNormal 分开确定性粗估计与语义引导细化](https://arxiv.org/html/2406.16864v1)

[原榜 New #674](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item674)，精确 `2406.16864v1`。§§3.2–3.5/4 先用单步确定性法对法向初始化，再作少步扩散细化，比较跨步方差和原数据定量效果。图像法向质量和几何真值范围须分开，不能保证任意 3D 一致性或实时。仅报告，保原文所测条件和反例。

### [TacoLM 分离文本对齐时钟和 codec 码流生成](https://arxiv.org/html/2406.15752v1)

[原榜 Cross #703](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item703)，精确 `2406.15752v1`。§§2.1–2.3/3.1–3.3 用 gated attention 引导普通朗读的文本对齐，并分别测延迟、读词准确与音质；消融只限所给数据、骨干与测试形状。相似性评分不能替代内容精准、授权或端侧部署实测。仅报告，保原文所测条件和反例。

### [随机学习率的驻稳分布结论依 SGD 特定噪声过程](https://arxiv.org/html/2406.16032v1)

[原榜 Cross #717](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item717)，精确 `2406.16032v1`。§§2.2/3/4.1–4.2 将随机化步长融入指定 Poisson SGD，同确定步长对照并给非凸过渡条件和局部假设。稳定分布或可达结果不代表动态预训练的普遍收敛、收敛时钟或泛化。仅报告，保原文所测条件和反例。

### [Decoder-only 流式转写按块提示缓存并配训练遮罩](https://arxiv.org/html/2406.16107v1)

[原榜 Cross #722](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item722)，精确 `2406.16107v1`。§§2.2–2.4/3.1–3.2/Fig2/§4 保 CTC/块上下文生成、分数融合和缓存，训练遮罩模拟实际块内可见范围。若训练用全提示而部署只有块提示会偏移，实测要分别看 WER 与按块的时延。仅报告，保原文所测条件和反例。

### [ASR 中间层 biasing loss 分开影响上下文短语与背景](https://arxiv.org/html/2406.16120v1)

[原榜 Cross #724](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item724)，精确 `2406.16120v1`。§§3.1–3.5/4–5 在中间预测层监督合适的上下文条目，保 transducer 最终解码角色；词汇命中、普通背景变化和有/无上下文对照须分报，特定语料和候选字典不证通用效果。仅报告，保原文所测条件和反例。

### [缺失机制变化时须区分值风险与缺失本身提供的信息](https://arxiv.org/html/2406.16484v1)

[原榜 Cross #740](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item740)，精确 `2406.16484v1`。§§3–6 新 test 缺失模式不等于底层 X/Y 固定改变，NeuMISE 与独立观测对照在可忽略和依赖 Y 的缺失条件分开评，后一情形可破特定稳健论证。需要真正的标签/缺失机制假设，不能只看边际缺失率。仅报告，保原文所测条件和反例。

### [OAML 用训练潜表示构造候选外样本但仍要保域内结果](https://arxiv.org/html/2406.16525v1)

[原榜 Cross #742](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item742)，精确 `2406.16525v1`。§§4.1–4.2/§5 比较潜空间外点和只蒸馏/只外点、以及正常图像分类与 OOD 判别。训练生成的伪异常能作用于作者检测器，不能覆盖未知真实类群或度量运行安全。仅报告，保原文所测条件和反例。

### [FlowLens 补边缘半精度测时与视场外检测对照](https://arxiv.org/html/2211.11293v3)

[原榜 Replacement #785](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item785)，精确 `2211.11293v3`。对读 [前版 2211.11293v2](https://arxiv.org/html/2211.11293v2)。v2 已有 clip-recurrent hub、视场外分割以及针孔/球面。v3 §IV-D/Tables III、V 补固定边缘平台的半精度速度，以及与其他补全方案使用相同 detector 的检测对照。区分已有分割结果与补出内容的检测，保数据、缺口和实测设备，重建不能作为传感真值。仅报告，保原文所测条件和反例。

### [ReConcile 增同样本下自提示和异模型分歧对照](https://arxiv.org/html/2309.13007v3)

[原榜 Replacement #842](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item842)，精确 `2309.13007v3`。对读 [前版 2309.13007v2](https://arxiv.org/html/2309.13007v2)。v2 有多模型协同、示例条件及重校；v3 §4 与附录 B Tables9–13 扩完整测试与同一任务的加权/单模型额外采样，示例自提供与外提供也分开。只采通常问题，独立生成费用与选择方差不省，模型共识不验证真值。仅报告，保原文所测条件和反例。

### [AlignProp 补仅两步更新的视觉受控比较](https://arxiv.org/html/2310.03739v2)

[原榜 Replacement #851](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item851)，精确 `2310.03739v2`。对读 [前版 2310.03739v1](https://arxiv.org/html/2310.03739v1)。v1 已提出沿去噪链截断反传以及 LoRA/检查点；v2 §5.1–5.3/Figs8–10 加两次梯度更新时的视觉对比，并和原样本/训练成本框架对照。仅同底模与图像评价，展示不能证明相同运行时间或通用最优截断。仅报告，保原文所测条件和反例。

### [AST-T5 新增更严的 EvalPlus 常规代码正确度](https://arxiv.org/html/2401.03003v4)

[原榜 Replacement #899](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item899)，精确 `2401.03003v4`。对读 [前版 2401.03003v3](https://arxiv.org/html/2401.03003v3)。v3 AST 分段和 HumanEval/MBPP 决定的训练机制已公开；v4 App A.4/Table5 对相同普通代码题加入 HumanEval+/MBPP+ 扩展测试与固定模型参照。分开旧任务指标与更多测试的失败，不将测试通过解释为完整性或安全证明。仅报告，保原文所测条件和反例。

### [Shortened LLaMA 加深度剪枝叠加 PTQ 的预算控制](https://arxiv.org/html/2402.02834v2)

[原榜 Replacement #920](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item920)，精确 `2402.02834v2`。对读 [前版 2402.02834v1](https://arxiv.org/html/2402.02834v1)。v1 的深度/宽度剪枝与重训、H100 运行实验已在。v2 §§5.3–5.4/App D.1–D.2/Tables12–13 新测剪后重训与 PTQ 联合，另给零样本和显存变化。对照须保持选定骨干、剪除量和量化点，不能把某档恢复结论套任意精度或吞吐。仅报告，保原文所测条件和反例。

### [PromptKD 将已有蒸馏方法扩到实际 LLaMA 比较](https://arxiv.org/html/2402.12842v2)

[原榜 Replacement #946](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item946)，精确 `2402.12842v2`。对读 [前版 2402.12842v1](https://arxiv.org/html/2402.12842v1)。v1 已有学生生成轨迹、提示引导教师及 GPT-2 数据。v2 §§4–5/Table1及 App D/E 将 LLaMA、Dolly和额外指令数据、新读出的 teacher 是否加 prompt 纳入对照。ROUGE 与模型评分局限分开，学生只消费学生已生成的轨迹并不清除所有分布差。仅报告，保原文所测条件和反例。

### [Mirror 补诊断树深和方向同质性](https://arxiv.org/html/2402.14963v2)

[原榜 Replacement #949](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item949)，精确 `2402.14963v2`。对读 [前版 2402.14963v1](https://arxiv.org/html/2402.14963v1)。v1 已有动态方向、树宽与答案存在率控制。v2 §5/新 Table5 与 App Table A5 补实际平均深度及生成方向的语义相似度，定性判断须合并搜索消耗和正确答案排序。限 GPT-3.5 与作者任务，无自动搜索收敛保证。仅报告，保原文所测条件和反例。

### [LayerDiffuse 补错误 latent offset 和多层实测费用](https://arxiv.org/html/2402.17113v4)

[原榜 Replacement #953](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item953)，精确 `2402.17113v4`。对读 [前版 2402.17113v3](https://arxiv.org/html/2402.17113v3)。v3 已有透明潜表示、联合生成和社区模型适配；v4 §§4.9/4.11/Fig15/Table3 增稳健 decoder 数据增强对照及 3070/4090 上单层、联合和两阶段方案的时钟。每生成使用 30 步、64 次平均，两阶段每层单独生成；未把局部示例美感当评测。仅报告，保原文所测条件和反例。

### [LlamaFactory 补各种微调技术的可配合同](https://arxiv.org/html/2403.13372v3)

[原榜 Replacement #985](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item985)，精确 `2403.13372v3`。对读 [前版 2403.13372v2](https://arxiv.org/html/2403.13372v2)。v2 已有统一入口、实验和功能对照；v3 §3/Table2 新列优化/计算方法的组合兼容性，不能把表中全选项当对所有模型、硬件与方法都可同时启用。表是论文当时声明，当前可执行须按 pinned 代码与配置再验，本次无新仓运行。仅报告，保原文所测条件和反例。

### [延伸计算 token 的论文增输入提示移除干预](https://arxiv.org/html/2403.14932v3)

[原榜 Replacement #989](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item989)，精确 `2403.14932v3`。对读 [前版 2403.14932v2](https://arxiv.org/html/2403.14932v2)。v2 已有层间分配注意、响应长度和任务表；v3 §3/Figs2–4 新入图及中层交替遮去 prompt 区对照，明确额外生成 token 与普通题收益不一致。干预依特定微调后模型及输入，不推跨层因果恒等。仅报告，保原文所测条件和反例。

### [RBoN 公开开发集选择惩罚强度的评价边界](https://arxiv.org/html/2404.01054v3)

[原榜 Replacement #1000](https://web.archive.org/web/20240625023809id_/https://arxiv.org/list/cs/new#item1000)，精确 `2404.01054v3`。对读 [前版 2404.01054v2](https://arxiv.org/html/2404.01054v2)。v2 已有 KL/胜差两种正则与 DPO 数据对照；v3 §4.1/Tables1–2/App B 明确用独立开发集在 N=128 选 β，再在其余候选规模复用。惩罚点依模型、代理和数据，Eurus 亦是参照模型，不能签跨分布人评或更少采样。仅报告，保原文所测条件和反例。

### [Anthropic Projects 将项目资料和可见分享快照分开](https://web.archive.org/web/20240625150029id_/https://www.anthropic.com/news/projects)

SRC-ANTHROPIC。[15:00:29Z 原文](https://web.archive.org/web/20240625150029id_/https://www.anthropic.com/news/projects)及[作者 15:01:23Z 视频](https://www.youtube.com/watch?v=nbG2DO6Xsek)证实际可见；正文附 CMS 字段 18:19Z 是另一记录。Pro/Team 在项目里选择文件和指令供多轮使用，Team 可显式分享单次有价值对话的快照；Artifacts 已在上一发布角色，编辑视图不等持久工程环境。200K 上限是模型窗口，文章未披露选择检索、保存生命周期、隔离或通用召回。仅报告。

### [Meta RCA 先按变更候选召回，再按分组投票收窄](https://engineering.fb.com/2024/06/24/data-infrastructure/leveraging-ai-for-efficient-incident-response/)

SRC-META-AI。[原正文 JSON-LD](https://engineering.fb.com/2024/06/24/data-infrastructure/leveraging-ai-for-efficient-incident-response/)的 UTC 06-24 16:00:57 等于北京 06-25 00:00:57。启发式从大量历史变更筛到数百，再按最多20选5分组重排，配合已知 RCA 与当时信息训练。历史回放说 top 5 覆盖42%，真值和单机构 web mono repo 的条件需保；不当作线上平均恢复时间或自动执行权限。仅报告。

### [erniebot 0.5.7 新记录头为显式客户端 opt-in](https://pypi.org/project/erniebot/0.5.7/)

SRC-BAIDU-ERNIE。06-25T12:27:53.218351Z 首 wheel，对读 [0.5.6](https://pypi.org/project/erniebot/0.5.6/) 的 erniebot/backends/aistudio.py、版本和文件清单。仅在调用方设 EB_SDK_TRACE_APP_ID 时发送 X-EB-SDK-TRACE-APP-ID，普通已有 Authorization 分工维持；py.typed 移除是包接口变化。只说明发布静态包客户端与调用条件。

### [Qianfan 0.3.17.1 评价 callback 的实际对象和覆盖时钟](https://pypi.org/project/qianfan/0.3.17.1/)

SRC-BAIDU-ERNIE。06-25T15:45:36.069559Z 首 wheel，与 [0.3.17](https://pypi.org/project/qianfan/0.3.17/) 同 188 个运行文件，对照实际项目 evaluation_manager.py 及 transport 代码。每个 processor 读该行 input/output，但取得 reference 列对象；循环每个返回值覆盖该行引用，回调之间不消费上一返回。其余改变包括便捷导出、adapter 空白和覆盖另一层 access-token 追加。限真实包的静态调用关系，未证服务鉴权或兼容所有 evaluator。

## 5. 缺口与下一步

以下是**本窗终态保留项**，不用于正面证据、Books 或无遗漏断言。取得具体原件、恢复权限或新证据后只重开受影响事项。

- OpenAI、Google、DeepSeek、Moonshot、智谱、百度和 MiniMax 历史研究目录按 §2 可见范围验收，缺日切的材料需要能用域名、栏目、日窗和正文连回同期原件。MiniMax 两语末页不足以覆盖早期全部研究。Seed 目录仅 47/52 与 2/31，需要缺条的有时间原始列表；不扩到周级组织。
- 混元整个来源及已经明确停止的同一 Google/OpenReview 身份保持停止，已知事项只在用户恢复对应权限或提供获准的原件后继续。模型工件历史证据只按其实际角色，本日未用 Cambrian 对象钟声称最早公开。
- Google MISeD 作者页是否有精确本窗绝对发表时钟未证，早稿同核使此问题不进入候选。可用同期完整技术新版本、正式启用记录或独立新数据工件处理实际差额。

窗外交接。OpenAI macOS 对所有人扩放、1.35.4 与 Anthropic 0.29.2 的原件时钟交下一窗，MISeD 后到回放保有内容上界，Gemini 0.7.1 落更晚。均不计本日候选。

## 6. 复核

复核者：/root（独立于本日报作者）

结论：通过

- /root 已独立核首批机构与论文准入，并对 Ch22 N274（MODEL-LONG-CONTEXT、SF-2024-ARXIV-2406-16008）完成 PRE 和实际 POST。原稿 033a6ea8ff1f 至实盘 7694419cc5be，索引 15e61393dc98 未变。本段独立置于原复述约束后和容量小节前，前后内容保留；Eq.5–6 的非负 Softmax、同组比例、文档区总质量及成本和实际锚点已读回。
- 独立复算同 SHA 的两个实际 Tuesday 公告与窗外控制，核 675／85／466、1,226 个唯一身份。两份历史公告夹点、相关 cs.CV 切片及 1,515 个注册 DOI 与公告验证各保其日期作用。核 14 个到期来源和两个具名表外补检，尤其是 15 个正常恢复的 Git 入口、Seed 实际分页、Gemini 和 OpenAI 的越界工件，以及混元和已停止身份的授权。未恢复的部分按 §5 隔离。
- 正表、分项和出处的 116 项实际准入配对（95 New、6 Cross、11 Replacement、4 机构/工程）均查身份、版本、证据和处置。45 项深入、71 项标准，15 项按同族的独立新增差额。深入回读 SampleAttention 查询行与各任务退化、SubLIME 区分代表性与判别性、FIRST 的标签边界、ShadowLLM 的负载代价、EAGLE-2 的树及 verifier、Cambrian 的视觉读取和原始日期。EAGLE-2／最大匹配两项与 Ch48／Ch11 当前正文核对。Ch22 actual 与所记 SHA、原暂存和相邻段一致。
- 机构实读 Projects 原文与视频、Meta RCA 的时间及静态排序/回放限定、qianfan 与 erniebot 的 wheel 差分。无测试把文章、初发渠道或类型注解升级为服务端证明。早期 BigCodeBench／LLaMA-MoE 与当前可采用的独立论文增量分开。分层回查 N429/C734、N13/N159、N163/N271、N660、N192 和 R951/R1058/R1081/R1093/R1152 的排除边界，明确停止的风险项只核身份及停止范围。
- V3、原榜配对、Markdown 本地引用与 Git 双空白检查通过。
