# Daily Research — 2024-06-27

**规范：** V3
**窗口：** 2024-06-26 ～ 2024-06-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:33:00+08:00

## 1. 结论

- 图流水保留原算子的并行分支和合流边界，投机解码在固定节点预算上用草稿概率决定分配，Shampoo 的特定曲率分解对应从单位阵出发的一步近似。分别增补 Ch38、Ch48、Ch28，保静态调度、验证采样与真实梯度统计的边界。
- 时序预测反例将语言预训练从原预测流程拆开。MemServe 的独立索引和迁移、Grass 的同步坐标与子梯度归约、JEST 的批内联合选样各保自己的代价和证据层次。
- 原榜有 373 New、85 Cross、238 Replacement，共 696 个唯一身份。证据保 84 个家族，CS 原榜 New 66、重要 Replacement 13，具名 eess.AS 1、机构／工程 4。46 深入、38 标准。3 整合、1 已有覆盖、80 仅报告。已通过非作者整日复核。历史来源限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[窗内 News](https://web.archive.org/web/20240625172355id_/https://openai.com/news/)、[RSS](https://openai.com/news/rss.xml)、API 和 PyPI。1.35.3→1.35.4 wheel。 | 受阻 | 包澄清服务层口径，macOS 原公告仅扩大用户可用性。旧 Research 目标日全切未恢复。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[左侧 News](https://web.archive.org/web/20240625145336id_/https://www.anthropic.com/news)、[右侧 News](https://web.archive.org/web/20240626213237id_/https://www.anthropic.com/news)、API 与 PyPI。 | 受阻 | 0.29.2 本窗首发、Projects 技术公告早一窗。未获完整研究日清单。 |
| SRC-GOOGLE-AI | [Google Research June](https://research.google/blog/2024/06/)、[DeepMind p4](https://deepmind.google/research/publications/page/4/)、博客 p10–11、Gemini 和 [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | 窗内 MISeD 博客核心已在五月论文，SDK 0.7.1 后窗。缺完整旧研究清单，已停具名身份保持边界。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[早 Blog 原档](https://web.archive.org/web/20240625060153id_/https://ai.meta.com/blog/)和 [六月 Engineering](https://engineering.fb.com/2024/06/)，Llama3、Cookbook main 及老 raft 分支。 | 受阻 | 有窗外或早 PR 的对象，按实际公开和差分复核。本日未得 FAIR 完整技术目录。 |
| SRC-QWEN | [博客 p7](https://qwenlm.github.io/page/7/)、p8、Qwen2 历史主线和 Qwen-VL master。 | 已检查 | 可见日界内没有新的主线技术事件。 |
| SRC-DEEPSEEK | [机构旧入口](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)、V2／LLM／Coder-V2 固定主线和 V2 模型已知公开史。 | 受阻 | 固定主线目标窗空，服务版本夹窗。缺历史技术目录完整日切。 |
| SRC-MOONSHOT | [技术博客](https://platform.kimi.com/blog)、[缓存示例](https://platform.kimi.com/blog/posts/enhance-kimi-api-bot-with-context-caching)、[更新](https://platform.kimi.com/blog/posts/changelog)、Cookbook master。 | 受阻 | 新增一个具名客户端示例，其余旧研究日目录未获。 |
| SRC-TENCENT-HUNYUAN | 用户停止整源及明确同身份。 | 受阻 | 须用户恢复具名权限或提供可授权处理的原件方能定点打开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News](https://www.zhipuai.cn/zh/news?page=4)、GLM-4、ChatGLM3、CogVLM2、CogVideo 和原 [#242](https://github.com/zai-org/GLM-4/pull/242)。 | 受阻 | #242 精确补丁在本窗首见，同窗友链改动不改变机制。旧研究目录未复原。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、2024 两类实际分页和[火山 2024](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 论文 47/52，博客 2/31，已读页无本窗公开。历史缺页继续隔离。 |
| SRC-BAIDU-ERNIE | [千帆官方更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[文心技术](https://ernie.baidu.com/blog/zh/)、Paddle ERNIE 固定分支和 qianfan／erniebot 文件。 | 受阻 | 本窗固定包首件 0，缺完整当日研究目录。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)及[初代精确论文](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 具名研究家族 2025 才出现。 |
| SRC-MINIMAX | [英文 p9](https://www.minimax.io/api/news?page=9&locale=en)、[中文 p9](https://www.minimax.io/api/news?page=9&locale=zh)，两语 p8–10，[技术](https://www.minimax.io/blog)和 [Agent 技术](https://agent.minimax.io/docs/techblog)。 | 受阻 | 两语末页均明显晚于目标。旧目录与原文有缺。 |
| SRC-ARXIV | [首见 Wednesday](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new)、[03:48:05Z](https://web.archive.org/web/20240626034805id_/https://arxiv.org/list/cs/new)、[15:50:25Z](https://web.archive.org/web/20240626155025id_/https://arxiv.org/list/cs/new) 原榜，CDX、DataCite 及 OAI。 | 已检查 | 696 个原榜唯一身份，登记 911 覆盖全部 458 个 New/Cross。表外类只点查具名论文。 |
| 表外：[Hugging Face](https://huggingface.co/HuggingFaceFW) | 仅 FineWeb 原件与后到精确正文。 | 已检查 | 限具名同一家族回读，不扩为完整机构扫描。 |
| 表外：[NerfBaselines](https://nerfbaselines.github.io/) | 仅匹配原工具 PyPI 和 v1 论文角色。 | 已检查 | 旧工具的可见日期与新增评价分开。 |

[来源、时间与恢复](../_sources/daily-20240627/SOURCE_EVIDENCE.md) · [论文原位和筛选](../_sources/daily-20240627/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [三种时序预测对照拆出预训练语言主干的实际贡献](https://arxiv.org/html/2406.16964v1) | 2024-06-26 | 三种时序预测对照拆出预训练语言主干的实际贡献。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [候选 LoRA 的检索与推理时组合各有独立误差](https://arxiv.org/html/2406.16989v1) | 2024-06-26 | 候选 LoRA 的检索与推理时组合各有独立误差。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [音频神经元解释须交代高响应片段和验证读口](https://arxiv.org/html/2406.16990v1) | 2024-06-26 | 音频神经元解释须交代高响应片段和验证读口。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [长文提示对相对位置和明确文档标识的作用不同](https://arxiv.org/html/2406.17095v1) | 2024-06-26 | 长文提示对相对位置和明确文档标识的作用不同。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [时序距离用可检验的准度量支持目标组合](https://arxiv.org/html/2406.17098v1) | 2024-06-26 | 时序距离用可检验的准度量支持目标组合。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [幻觉基准先验可重复性与题目本身有效性](https://arxiv.org/html/2406.17115v1) | 2024-06-26 | 幻觉基准先验可重复性与题目本身有效性。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [小模型只处理简单样本时需要测流量与重跑](https://arxiv.org/html/2406.17117v1) | 2024-06-26 | 小模型只处理简单样本时需要测流量与重跑。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [多模态偏置需要跨不同干预核验](https://arxiv.org/html/2406.17126v1) | 2024-06-26 | 多模态偏置需要跨不同干预核验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [保留模型计算图的分叉可以缩短流水关键链](https://arxiv.org/html/2406.17145v1) | 2024-06-26 | 保留模型计算图的分叉可以缩短流水关键链。3 + 3 + 2 = 8 | 深入完成 | 整合 · TRAIN-PIPELINE-PARALLEL · [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要) |
| [单层 Transformer 的低秩稀疏结论依赖数据和优化假设](https://arxiv.org/html/2406.17167v1) | 2024-06-26 | 单层 Transformer 的低秩稀疏结论依赖数据和优化假设。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [修剪前的几何中位数改变污染条件下的选样](https://arxiv.org/html/2406.17188v1) | 2024-06-26 | 修剪前的几何中位数改变污染条件下的选样。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [用可读程序表征不够证明预测因果](https://arxiv.org/html/2406.17224v1) | 2024-06-26 | 用可读程序表征不够证明预测因果。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [连续学习可在当前梯度上约束参数更新](https://arxiv.org/html/2406.17245v1) | 2024-06-26 | 连续学习可在当前梯度上约束参数更新。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [知识编辑成功率依赖模型原来掌握的程度](https://arxiv.org/html/2406.17253v1) | 2024-06-26 | 知识编辑成功率依赖模型原来掌握的程度。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视频插帧可分离运动估计和外观解码](https://arxiv.org/html/2406.17256v1) | 2024-06-26 | 视频插帧可分离运动估计和外观解码。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [权重张量分解的收益依操作位置而变](https://arxiv.org/html/2406.17261v1) | 2024-06-26 | 权重张量分解的收益依操作位置而变。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [语义检索蒸馏可分解学生读出和老师标签](https://arxiv.org/html/2406.17262v1) | 2024-06-26 | 语义检索蒸馏可分解学生读出和老师标签。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [动态评价可控制题目图的组合层数](https://arxiv.org/html/2406.17271v1) | 2024-06-26 | 动态评价可控制题目图的组合层数。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [融合语音 encoder 的收益要分清改哪一侧](https://arxiv.org/html/2406.17272v1) | 2024-06-26 | 融合语音 encoder 的收益要分清改哪一侧。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [摘要置信度算法排名会被质量标签定义改写](https://arxiv.org/html/2406.17274v1) | 2024-06-26 | 摘要置信度算法排名会被质量标签定义改写。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [固定候选节点预算时按草稿路径概率分配树形](https://arxiv.org/html/2406.17276v1) | 2024-06-26 | 固定候选节点预算时按草稿路径概率分配树形。3 + 3 + 2 = 8 | 深入完成 | 整合 · INFER-SPECULATIVE-DECODING · [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#动态候选树必须编译为-accelerator-safe-commit-plan) |
| [更新参数块的选择和优化器状态驻留可分离](https://arxiv.org/html/2406.17296v1) | 2024-06-26 | 更新参数块的选择和优化器状态驻留可分离。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [私有 SGD 的代价应在可比采样和梯度口径下实测](https://arxiv.org/html/2406.17298v1) | 2024-06-26 | 私有 SGD 的代价应在可比采样和梯度口径下实测。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [视频转屏幕剧本时区分场景边界和音视证据](https://arxiv.org/html/2406.17309v1) | 2024-06-26 | 视频转屏幕剧本时区分场景边界和音视证据。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [偏好对标注可以在同等预算内按估计边际选择](https://arxiv.org/html/2406.17312v1) | 2024-06-26 | 偏好对标注可以在同等预算内按估计边际选择。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [跨词表蒸馏可在教师和学生两个空间分别对齐](https://arxiv.org/html/2406.17328v1) | 2024-06-26 | 跨词表蒸馏可在教师和学生两个空间分别对齐。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 · TRAIN-SFT · [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [DiT 量化同时受通道组尺度和去噪步激活范围约束](https://arxiv.org/html/2406.17343v1) | 2024-06-26 | DiT 量化同时受通道组尺度和去噪步激活范围约束。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [新视图综合的复现要冻结实际评估协议](https://arxiv.org/html/2406.17345v1) | 2024-06-26 | 新视图综合的复现要冻结实际评估协议。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [句向量与关键 token 相关并不代表充分解释](https://arxiv.org/html/2406.17378v1) | 2024-06-26 | 句向量与关键 token 相关并不代表充分解释。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [连续视觉表征的校正要分清旧类与增量学习](https://arxiv.org/html/2406.17381v1) | 2024-06-26 | 连续视觉表征的校正要分清旧类与增量学习。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [分类器引导的梯度稳定要保生成质量对照](https://arxiv.org/html/2406.17399v1) | 2024-06-26 | 分类器引导的梯度稳定要保生成质量对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [自模型噪声训练改变的是候选生成条件](https://arxiv.org/html/2406.17404v1) | 2024-06-26 | 自模型噪声训练改变的是候选生成条件。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [按层量化需要把精度和权重驻留分开验](https://arxiv.org/html/2406.17415v1) | 2024-06-26 | 按层量化需要把精度和权重驻留分开验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [长文问答应让比较与聚合确实跨所需文档](https://arxiv.org/html/2406.17419v1) | 2024-06-26 | 长文问答应让比较与聚合确实跨所需文档。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [提问时的信息价值要区分后验估计和问后结果](https://arxiv.org/html/2406.17453v1) | 2024-06-26 | 提问时的信息价值要区分后验估计和问后结果。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [工具检索反馈收益和调用开销要用同分母](https://arxiv.org/html/2406.17465v1) | 2024-06-26 | 工具检索反馈收益和调用开销要用同分母。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [联邦不同 rank 的适配器要声明表示兼容接口](https://arxiv.org/html/2406.17477v1) | 2024-06-26 | 联邦不同 rank 的适配器要声明表示兼容接口。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [初始化可从模板学习但保尺度和重训练成本](https://arxiv.org/html/2406.17503v1) | 2024-06-26 | 初始化可从模板学习但保尺度和重训练成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RAG 读入冲突资料时要核熵和答对的区别](https://arxiv.org/html/2406.17519v1) | 2024-06-26 | RAG 读入冲突资料时要核熵和答对的区别。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [长叙事的分段取舍应让检索找到完整语义单元](https://arxiv.org/html/2406.17526v1) | 2024-06-26 | 长叙事的分段取舍应让检索找到完整语义单元。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [权重量化可在离散坐标上逐步纠偏](https://arxiv.org/html/2406.17542v1) | 2024-06-26 | 权重量化可在离散坐标上逐步纠偏。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [FineWeb 后到稿补同规模切片上的分布与共现检查](https://arxiv.org/html/2406.17557v1) | 2024-06-26 | FineWeb 后到稿补同规模切片上的分布与共现检查。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [多属性激活控制需验证相互干扰](https://arxiv.org/html/2406.17563v1) | 2024-06-26 | 多属性激活控制需验证相互干扰。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [跨实例 KV 池把复用索引和内存转移接到两阶段服务](https://arxiv.org/pdf/2406.17565v1) | 2024-06-26 | 跨实例 KV 池把复用索引和内存转移接到两阶段服务。3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [长指令任务需要让修饰条件与答对独立评分](https://arxiv.org/html/2406.17588v1) | 2024-06-26 | 长指令任务需要让修饰条件与答对独立评分。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [3D 摄像轨迹与外观的生成可有各自负责的阶段](https://arxiv.org/html/2406.17601v1) | 2024-06-26 | 3D 摄像轨迹与外观的生成可有各自负责的阶段。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [分布式图训练可随训练时序改变跨切分通信强度](https://arxiv.org/html/2406.17611v1) | 2024-06-26 | 分布式图训练可随训练时序改变跨切分通信强度。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [稀疏训练从头启动时还要控制剪枝时刻](https://arxiv.org/html/2406.17614v1) | 2024-06-26 | 稀疏训练从头启动时还要控制剪枝时刻。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [图像偏好优化可改变噪声空间的误差衡量](https://arxiv.org/html/2406.17636v1) | 2024-06-26 | 图像偏好优化可改变噪声空间的误差衡量。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [结构化稀疏梯度允许同步子空间后只归约活动梯度](https://arxiv.org/html/2406.17660v1) | 2024-06-26 | 结构化稀疏梯度允许同步子空间后只归约活动梯度。3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [普通形式推理可分别验证公式可编译及语义](https://arxiv.org/html/2406.17663v1) | 2024-06-26 | 普通形式推理可分别验证公式可编译及语义。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [变量改写让污染诊断超出对原题准确率的依赖](https://arxiv.org/html/2406.17681v1) | 2024-06-26 | 变量改写让污染诊断超出对原题准确率的依赖。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [统一自编码器仍需分开看表征、重建与生成](https://arxiv.org/html/2406.17688v1) | 2024-06-26 | 统一自编码器仍需分开看表征、重建与生成。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [开放回答多样性不能只由人群偏好总分代替](https://arxiv.org/html/2406.17692v1) | 2024-06-26 | 开放回答多样性不能只由人群偏好总分代替。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [联邦微调可让客户端承担代理而服务端校正](https://arxiv.org/html/2406.17706v1) | 2024-06-26 | 联邦微调可让客户端承担代理而服务端校正。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [对比学习的选样要考虑样本合在一起时的梯度](https://arxiv.org/html/2406.17711v1) | 2024-06-26 | 对比学习的选样要考虑样本合在一起时的梯度。3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [辅助自预测可保动力学状态也可能学到干扰](https://arxiv.org/html/2406.17718v1) | 2024-06-26 | 辅助自预测可保动力学状态也可能学到干扰。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [少参数结构可以得到满秩却仍受结构集合限制](https://arxiv.org/html/2406.17740v1) | 2024-06-26 | 少参数结构可以得到满秩却仍受结构集合限制。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [输出长短偏好与遵循明确长度指令需分别测](https://arxiv.org/html/2406.17744v1) | 2024-06-26 | 输出长短偏好与遵循明确长度指令需分别测。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [记忆测量要分复述、重构和内容回忆](https://arxiv.org/html/2406.17746v1) | 2024-06-26 | 记忆测量要分复述、重构和内容回忆。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Shampoo 可写成在特定代理上从单位阵出发的一轮近似](https://arxiv.org/html/2406.17748v1) | 2024-06-26 | Shampoo 可写成在特定代理上从单位阵出发的一轮近似。3 + 3 + 2 = 8 | 深入完成 | 整合 · TRAIN-PRETRAINING · [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [注意输出字典解释要保原模型行为的回放对照](https://arxiv.org/html/2406.17759v1) | 2024-06-26 | 注意输出字典解释要保原模型行为的回放对照。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [跨语知识编辑要验同事实与不同语言的各自外溢](https://arxiv.org/html/2406.17764v1) | 2024-06-26 | 跨语知识编辑要验同事实与不同语言的各自外溢。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [离线技能转移依赖层级调度和轨迹支持](https://arxiv.org/html/2406.17768v1) | 2024-06-26 | 离线技能转移依赖层级调度和轨迹支持。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [多粒度视觉输入在全局图与对象 crop 之间分证据](https://arxiv.org/html/2406.17770v1) | 2024-06-26 | 多粒度视觉输入在全局图与对象 crop 之间分证据。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [视频中文字的内容、几何位置和跨帧连续性要分验](https://arxiv.org/html/2406.17777v1) | 2024-06-26 | 视频中文字的内容、几何位置和跨帧连续性要分验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [协作训练流水修订增加更大模型及网络适配对照](https://arxiv.org/html/2302.12803v2) | 2024-06-26 | 协作训练流水修订增加更大模型及网络适配对照。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [图分层强化学习新增合成图聚类对照](https://arxiv.org/html/2304.05099v4) | 2024-06-26 | 图分层强化学习新增合成图聚类对照。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [排序修订改变低标签的预训练方法对照工作点](https://arxiv.org/html/2308.00177v4) | 2024-06-26 | 排序修订改变低标签的预训练方法对照工作点。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [多模态编解码修订补细化路径和局部消融](https://arxiv.org/html/2309.05519v3) | 2024-06-26 | 多模态编解码修订补细化路径和局部消融。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [小型 FPGA 模型修订补模块组合量化对照](https://arxiv.org/html/2401.02721v2) | 2024-06-26 | 小型 FPGA 模型修订补模块组合量化对照。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [主动选样修订单测 DropQuery 的 dropout 比例](https://arxiv.org/html/2401.14555v2) | 2024-06-26 | 主动选样修订单测 DropQuery 的 dropout 比例。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [自评判偏好修订补模型尺度和裁决角色的对照](https://arxiv.org/html/2402.11253v3) | 2024-06-26 | 自评判偏好修订补模型尺度和裁决角色的对照。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [组合指令修订增加对未见更长组合的测试](https://arxiv.org/html/2402.11532v2) | 2024-06-26 | 组合指令修订增加对未见更长组合的测试。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [后置校正修订补两个通用文本数据的受限对照](https://arxiv.org/html/2402.13414v2) | 2024-06-26 | 后置校正修订补两个通用文本数据的受限对照。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [遗忘修订把反复删除请求下的质量单测](https://arxiv.org/html/2404.18239v4) | 2024-06-26 | 遗忘修订把反复删除请求下的质量单测。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [整流流模型的三维生成补 Stable Diffusion 3 对照](https://arxiv.org/html/2406.03293v2) | 2024-06-26 | 整流流模型的三维生成补 Stable Diffusion 3 对照。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [具身问答修订补独立场景的中央读出对照](https://arxiv.org/html/2406.10918v3) | 2024-06-26 | 具身问答修订补独立场景的中央读出对照。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [n-gram 新颖性修订检查位置混杂](https://arxiv.org/html/2406.13069v2) | 2024-06-26 | n-gram 新颖性修订检查位置混杂。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [语义到声学 token 的对齐和音频读出分别验收](https://arxiv.org/html/2406.17310v1) | 2024-06-26 | 语义到声学 token 的对齐和音频读出分别验收。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [OpenAI 1.35.4 澄清 default 服务层的保证边界](https://github.com/openai/openai-python/releases/tag/v1.35.4) | 2024-06-26 | OpenAI 1.35.4 澄清 default 服务层的保证边界。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [Anthropic 0.29.2 显式扩展 Python tool result 内容类型](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.29.2) | 2024-06-26 | Anthropic 0.29.2 显式扩展 Python tool result 内容类型。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [GLM-4 #242 修复普通 demo 的 system 消息渲染](https://github.com/zai-org/GLM-4/pull/242) | 2024-06-26 | GLM-4 #242 修复普通 demo 的 system 消息渲染。重要修订或同家族新增的精确证据，不重复评分 | 深入完成 | 仅报告 |
| [Kimi 客户端缓存示例分开业务键和缓存句柄](https://platform.kimi.com/blog/posts/enhance-kimi-api-bot-with-context-caching) | 2024-06-26 | Kimi 客户端缓存示例分开业务键和缓存句柄。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [三种时序预测对照拆出预训练语言主干的实际贡献](https://arxiv.org/html/2406.16964v1)

[原榜 New #22](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item22)。 精确来源 2406.16964v1。§§3.1–3.3、4.1–4.4，Fig.1/Tables 2–5。对三个现有预测架构分别移除主干、替为随机单层注意力或单层 Transformer，保各自归一、分块与读出。另以重新初始化或相同架构的对照判断是否来自语言预训练。所测统计集上不少结果持平或改善，预训练主干额外计算不能当成可归因收益。观察限给定数据、人群和实现，保不同工作负载须另验的边界。 采用范围以这里的精确版本和对照为界。

### [候选 LoRA 的检索与推理时组合各有独立误差](https://arxiv.org/html/2406.16989v1)

[原榜 New #37](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item37)。 精确来源 2406.16989v1。§§3.3、4.1–4.2、5.2–5.4。先用输入相关检索在上传的适配器集合选小候选，再用动态权重组合低秩输出，对比固定合并、静态 gate 和检索加动态组合作测。适配器共享底座和目标覆盖是条件。检索未命中和在线混合成本会各自损害效果，小任务集不证明跨版本热组合。 采用范围以这里的精确版本和对照为界。

### [音频神经元解释须交代高响应片段和验证读口](https://arxiv.org/html/2406.16990v1)

[原榜 New #38](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item38)。 精确来源 2406.16990v1。§§3–5。以高响应的真实音频样本作描述证据，按局部信号、语义命名和独立测试拆开，比较音频模型和描述器。响应片段受样本组成、叙述长度与描述器覆盖影响，相关响应不能作为单单元必要性。 采用范围以这里的精确版本和对照为界。

### [长文提示对相对位置和明确文档标识的作用不同](https://arxiv.org/html/2406.17095v1)

[原榜 New #61](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item61)。 精确来源 2406.17095v1。§§2.2–5、§8。区分相对位置指令、明确标识与标识是否独立于真实位置。同一长文任务保持证据内容看命中。绝对位置改善依模型与可识别标识，注意归因和实际作答分别回归。少量模板不能当成全局注意力校准。 采用范围以这里的精确版本和对照为界。

### [时序距离用可检验的准度量支持目标组合](https://arxiv.org/html/2406.17098v1)

[原榜 New #64](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item64)。 精确来源 2406.17098v1。§§3.1–4.3、§5。把折扣可达性定义映入方向相关的距离，明列随机动力学下保路径组合的条件，比较一步和两步蒸馏到准度量的实现。折扣、可识别的行为转移与离线覆盖约束结论。学得的表征还需独立目标导航实测。 采用范围以这里的精确版本和对照为界。

### [幻觉基准先验可重复性与题目本身有效性](https://arxiv.org/html/2406.17115v1)

[原榜 New #74](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item74)。 精确来源 2406.17115v1。§§3–5。将相同模型的输出稳定、题目判据合理、人工一致和跨现有基准差异分别检验。通过识别歧义和样本条件给新对照。审阅只取普通图像任务，标签定义、样本挑选和模型范围限定结果，单一基准胜率不能替代真实视觉取证。 采用范围以这里的精确版本和对照为界。

### [小模型只处理简单样本时需要测流量与重跑](https://arxiv.org/html/2406.17117v1)

[原榜 New #75](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item75)。 精确来源 2406.17117v1。§§3–4.4。先用小模型阈值接管部分分类，其余路由到大模型。在固定任务分别计精度、MAC 和原文执行条件。门值移动会改变大模型实际负担，错分与重试、入流分布和批处理可抵消节省。 采用范围以这里的精确版本和对照为界。

### [多模态偏置需要跨不同干预核验](https://arxiv.org/html/2406.17126v1)

[原榜 New #80](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item80)。 精确来源 2406.17126v1。§§2–4。使用配对普通任务，控制伴随视觉或语言特征，在底层模型和指令微调后的配置检查差别。人工合成的对照人口、评分器和刻意选取的组合不同，不能从相关观测断言普遍捷径。 采用范围以这里的精确版本和对照为界。

### [保留模型计算图的分叉可以缩短流水关键链](https://arxiv.org/html/2406.17145v1)

[原榜 New #86](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item86)。 精确来源 2406.17145v1。§§2–7、Fig.2–3。流水阶段本身为 DAG，对不相依分支分配设备并并行做前反向。静态调度共同考虑各 stage 的微批、数据/设备依赖和内存，分叉合流仍验证。测试多模态/推荐等图和特定 GPU/NIC，原图没有可用分支、通信或搜索过大时保留现行线性方案。 Ch38 的 Stage Balance 补入原模型依赖中并行分支、合流和传输的可区分成本。 [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要)。

### [单层 Transformer 的低秩稀疏结论依赖数据和优化假设](https://arxiv.org/html/2406.17167v1)

[原榜 New #97](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item97)。 精确来源 2406.17167v1。精确 v1 §§II–IV 的理论模型、数据生成与主定理。取受限的一层模型训练轨迹，分别识别参数谱、梯度选择及监督标签结构，避免由局部定理推出深层已有模型。随机初始化和可分方向的设计条件不等任意预训练语料。 采用范围以这里的精确版本和对照为界。

### [修剪前的几何中位数改变污染条件下的选样](https://arxiv.org/html/2406.17188v1)

[原榜 New #110](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item110)。 精确来源 2406.17188v1。§§3–5.4。比较均值原型与鲁棒 centroid，分别在无污染、噪声标签和普通图像缺损上测保留子集。代理表征若被污染、抽取本身花费大、目标域无覆盖，样本更少并不保证同等泛化。不取攻击条件。 采用范围以这里的精确版本和对照为界。

### [用可读程序表征不够证明预测因果](https://arxiv.org/html/2406.17224v1)

[原榜 New #123](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item123)。 精确来源 2406.17224v1。§§2.2、3、5–6。组合提示式局部算子与显式程序接口，以同标签任务比较程序学习和单次 prompt 优化。语言算子仍可失配、固定例题的可解释度和决策忠实度需要各自实验。 采用范围以这里的精确版本和对照为界。

### [连续学习可在当前梯度上约束参数更新](https://arxiv.org/html/2406.17245v1)

[原榜 New #133](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item133)。 精确来源 2406.17245v1。§§3.1–3.3、4.1–4.3、5.1–5.2。MIGU 对当前梯度的相对幅度生成参数掩码，区别完整更新与重放旧数据。回读任务顺序、阈值和模型，分别计遗忘与新任务学习。阈值改变可塑性，梯度幅值不是旧任务责任的因果标签。 采用范围以这里的精确版本和对照为界。

### [知识编辑成功率依赖模型原来掌握的程度](https://arxiv.org/html/2406.17253v1)

[原榜 New #137](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item137)。 精确来源 2406.17253v1。§§3–6。以编辑前难度对知识三元组分层，分别看注入、同关系迁移和邻近事实影响。原难度代理、模型范围和有限事实分组限制外推，原编辑器只为比较基础。 采用范围以这里的精确版本和对照为界。

### [视频插帧可分离运动估计和外观解码](https://arxiv.org/html/2406.17256v1)

[原榜 New #140](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item140)。 精确来源 2406.17256v1。§§3–5。对普通插帧用紧凑双向运动表征承载采样不确定性，帧合成另消费原端点。遮挡、时距和 motion 模块误差会传播，生成感知评估和像素误差各自保留。 采用范围以这里的精确版本和对照为界。

### [权重张量分解的收益依操作位置而变](https://arxiv.org/html/2406.17261v1)

[原榜 New #143](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item143)。 精确来源 2406.17261v1。§§3–4.5。拆分降维覆盖全模型、分组和单层条件，分别在测定语言模型上看测试与成本。实际 factor rank、硬件实现和校正会改变质量，存储改善并非净推理加速。 采用范围以这里的精确版本和对照为界。

### [语义检索蒸馏可分解学生读出和老师标签](https://arxiv.org/html/2406.17262v1)

[原榜 New #144](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item144)。 精确来源 2406.17262v1。§§3.1–4.4。两侧可预算向量再以小读头混合表达交叉交互、对学生分别蒸馏对比、排序和特征信号。训练代价、候选库大小、预编码及在线读出都计。单项增量按消融范围限用。 采用范围以这里的精确版本和对照为界。

### [动态评价可控制题目图的组合层数](https://arxiv.org/html/2406.17271v1)

[原榜 New #148](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item148)。 精确来源 2406.17271v1。§§3–5。以已知事实关系构造可控推理图来形成人工问题，并改变路径及干扰条件。生成器、答案真值、所用关系类型有限，困难变化需和原任务真正难度分别验证。 采用范围以这里的精确版本和对照为界。

### [融合语音 encoder 的收益要分清改哪一侧](https://arxiv.org/html/2406.17272v1)

[原榜 New #149](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item149)。 精确来源 2406.17272v1。§§2–4。分别对照音频到词表桥、对齐损失与可微修改部分，在普通 ASR 里对比插入、删除等错误与推理预算。特定域报告仅绑定任务，不从融合方式推得语音真值。 采用范围以这里的精确版本和对照为界。

### [摘要置信度算法排名会被质量标签定义改写](https://arxiv.org/html/2406.17274v1)

[原榜 New #150](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item150)。 精确来源 2406.17274v1。§§3.1–4.4、§5。分别比较多种 PRR 计算、NLG 质量指标和人类评估工作点。参考真值变时降风险排序也改变。不能只据某个自动指标的相关性选择部署阈值，跨任务需重新确认判据。 采用范围以这里的精确版本和对照为界。

### [固定候选节点预算时按草稿路径概率分配树形](https://arxiv.org/html/2406.17276v1)

[原榜 New #151](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item151)。 精确来源 2406.17276v1。§3 Eqs.2–3、Theorem 3.1–3.2/Alg.1–2、§§4.1–4.5/Fig.6。草稿条件概率乘积沿路径不增，在已展开候选里取前 n 节点（等值祖先先）可优化代理目标。用代理增量停止继续加深。代理是草稿估计，目标实际接受和验证正确性仍独立。报告给 MT-Bench 与代表模型。多草稿深度增加 forward，均值接受更高未必更快。 Ch48 补入已展开候选的树节点选择和代理停止，保后文的位置与提交计划。 [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#动态候选树必须编译为-accelerator-safe-commit-plan)。

### [更新参数块的选择和优化器状态驻留可分离](https://arxiv.org/html/2406.17296v1)

[原榜 New #163](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item163)。 精确来源 2406.17296v1。§§2.1–3.3。对等尺寸切片以层更新的幅度、频度和图接口轮换，使某时刻只保存活动块的更新状态，和固定 adapter 或随机挑块分开测。完整前向、选择和未活动块梯度路径要计费，样本外以及长训的最优切片并不成立。 采用范围以这里的精确版本和对照为界。

### [私有 SGD 的代价应在可比采样和梯度口径下实测](https://arxiv.org/html/2406.17298v1)

[原榜 New #165](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item165)。 精确来源 2406.17298v1。§§2.1–4 与评估表。逐样本梯度剪切、向量化／ghost clipping、计算重用和不同模型规模分别核对。比较保 batch、裁剪与会计约束。实测吞吐、隐私预算与实际任务准确各自验，不能由少内存推更强保护。 采用范围以这里的精确版本和对照为界。

### [视频转屏幕剧本时区分场景边界和音视证据](https://arxiv.org/html/2406.17309v1)

[原榜 New #170](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item170)。 精确来源 2406.17309v1。§§3–5。在普通长视频问答以场景组织视觉和音频线索，比较逐镜头和剧本结构。文本化丢失的短时动作、重叠话语与时间对齐需从原数据回查，读出改善不保任意多模态证据。 采用范围以这里的精确版本和对照为界。

### [偏好对标注可以在同等预算内按估计边际选择](https://arxiv.org/html/2406.17312v1)

[原榜 New #172](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item172)。 精确来源 2406.17312v1。§§2.3–4、§5。固定 online DPO 循环，对当前策略的候选按预估 implicit reward margin 选题，区分轮内与跨轮及随机基线。合成 oracle、margin 方向、策略漂移及偏好覆盖限制外推，节省标注不等同真实人评或训练可省。 采用范围以这里的精确版本和对照为界。

### [跨词表蒸馏可在教师和学生两个空间分别对齐](https://arxiv.org/html/2406.17328v1)

[原榜 New #180](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item180)。 精确来源 2406.17328v1。§§2.2、3.1–3.2、4–5。以两端隐藏态的跨模型注意力和独立输出头生成投影，不要求直接逐 token 判断两份词表 logit。分离两边 CE/蒸馏约束与教师信号。样本切分和映射误差是成本，实验不证明跨词表完全可逆。 Ch29 已说明跨 tokenizer 需要由两端隐藏状态学习到各自的输出空间，而逐 token 概率比较需要对齐坐标。本稿有自身特定匹配和蒸馏对照。 [Ch29](../../../../books/part-04-training-system/29-sft.md)。

### [DiT 量化同时受通道组尺度和去噪步激活范围约束](https://arxiv.org/html/2406.17343v1)

[原榜 New #188](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item188)。 精确来源 2406.17343v1。§§3.2–3.4、4.1–4.3。搜索权重和激活的组粒度，单步动态估计激活校准，按 W4A8 等条件比较参数开销和生成质量。标尺、搜索样本数和真正内核执行各算。不能由 FID 或位宽推出端到端吞吐。 采用范围以这里的精确版本和对照为界。

### [新视图综合的复现要冻结实际评估协议](https://arxiv.org/html/2406.17345v1)

[原榜 New #189](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item189)。 精确来源 2406.17345v1。早期 PyPI 已提供工具，正本只审 §§3–4.5 的后到比较。统一数据入口、外观和有效区域的默认规则，检查 Mip-NeRF 360 / Tanks & Temples 的画质、评估协议与成本。测试视角和度量实现的小差异能改变排序，未支持所有新轨迹和实时预算。 采用范围以这里的精确版本和对照为界。

### [句向量与关键 token 相关并不代表充分解释](https://arxiv.org/html/2406.17378v1)

[原榜 New #201](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item201)。 精确来源 2406.17378v1。§§2.3–4。用已固定的文本和模型比较 embedding 与候选 token 的投影、剂量和谱结构，按标签或模型分组。关键 token 发现受启发式和维度影响，在语义组合与否定上需独立回归。 采用范围以这里的精确版本和对照为界。

### [连续视觉表征的校正要分清旧类与增量学习](https://arxiv.org/html/2406.17381v1)

[原榜 New #203](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item203)。 精确来源 2406.17381v1。§§3.1–4。分别评估 latent rectifier 的学习、增量对齐及当前分类状态，和完全冻结、常见增量更新相比。数据可访问或被允许的标签不同，既有概念保留不能由对齐误差代替。 采用范围以这里的精确版本和对照为界。

### [分类器引导的梯度稳定要保生成质量对照](https://arxiv.org/html/2406.17399v1)

[原榜 New #208](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item208)。 精确来源 2406.17399v1。§§3.2–4，以普通图像提取分类器引导每步梯度统计，与归一、动量或更新相比，比较识别目标和分布质量。不由某个梯度方差统计证明采样保持相同目标分布。 采用范围以这里的精确版本和对照为界。

### [自模型噪声训练改变的是候选生成条件](https://arxiv.org/html/2406.17404v1)

[原榜 New #209](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item209)。 精确来源 2406.17404v1。§§2–4、§5.1。以含噪并行段训练同一模型的预测，再通过受定义的 Jacobi 重估或提交条件核验。草稿提速的受测范围取决于噪声长度、迭代和目标解码接口，不能把少一个草稿模型称为零训练或无损随机采样。 采用范围以这里的精确版本和对照为界。

### [按层量化需要把精度和权重驻留分开验](https://arxiv.org/html/2406.17415v1)

[原榜 New #213](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item213)。 精确来源 2406.17415v1。§§3–4.2、6。以层/组敏感界选择混合位数，保相同局部校准，分别和定宽量化及剪枝比较。低 bit 存储和执行路径不同，层代理有域漂移，不能由参数精度数字估算实际吞吐。 采用范围以这里的精确版本和对照为界。

### [长文问答应让比较与聚合确实跨所需文档](https://arxiv.org/html/2406.17419v1)

[原榜 New #215](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item215)。 精确来源 2406.17419v1。§§3–4。固定证据文档数量和问题左右界，分单点定位、比较、聚合、多跳评估。在生成数据和有限语言人群的检索对照中，reader 和 retriever 各自可丢证据。命中不代理最终答对。 采用范围以这里的精确版本和对照为界。

### [提问时的信息价值要区分后验估计和问后结果](https://arxiv.org/html/2406.17453v1)

[原榜 New #228](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item228)。 精确来源 2406.17453v1。§§3–5。以查询前后的不确定性差提出普通问题候选，为对齐训练形成偏好标注，再测可用信息收益。依赖交互模拟和标注答案，较高代理不能认证真实提问或外部行为。 采用范围以这里的精确版本和对照为界。

### [工具检索反馈收益和调用开销要用同分母](https://arxiv.org/html/2406.17465v1)

[原榜 New #235](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item235)。 精确来源 2406.17465v1。§§3–5。将反馈用于更新下一轮工具描述检索，而最终调用读取固定清单。对照是否保定位、候选数以及模型调用轮次，区分谁回答和真实可用工具。只取无外部副作用的模拟，不授权限及任意自动运行。 采用范围以这里的精确版本和对照为界。

### [联邦不同 rank 的适配器要声明表示兼容接口](https://arxiv.org/html/2406.17477v1)

[原榜 New #244](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item244)。 精确来源 2406.17477v1。§§3–4。比较 client 的低秩适配表示在相异 rank 下怎样对齐并聚合，额度和下行／上行分别核。客户分布变化、基础矩阵和本地预算决定质量。选择 ranks 与通信压缩不会普遍等价。 采用范围以这里的精确版本和对照为界。

### [初始化可从模板学习但保尺度和重训练成本](https://arxiv.org/html/2406.17503v1)

[原榜 New #249](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item249)。 精确来源 2406.17503v1。§§3–5。使用共享 weight template 给不同目标维度模型构造初始参数，和单独随机初始化及同结构比。跨规模匹配、模板准备以及预训练重新优化定边界，快达到局部分数不证明总成本更低。 采用范围以这里的精确版本和对照为界。

### [RAG 读入冲突资料时要核熵和答对的区别](https://arxiv.org/html/2406.17519v1)

[原榜 New #257](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item257)。 精确来源 2406.17519v1。§§3–5。用受检索和无检索分布的置信变化调整普通生成，分别核无用、冲突和准确资料在不同检索集合的结果。置信量依输入、temperature 和模型假设，高置信不是证据正确。 采用范围以这里的精确版本和对照为界。

### [长叙事的分段取舍应让检索找到完整语义单元](https://arxiv.org/html/2406.17526v1)

[原榜 New #260](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item260)。 精确来源 2406.17526v1。§§3–5。维护有限窗口提出候选切点，并把按规则和定长的对照放在同一检索任务。文本结构、LLM 调用次数和下游窗口大小会改变实用性，分段指标和最终 RAG 结果不能互代。 采用范围以这里的精确版本和对照为界。

### [权重量化可在离散坐标上逐步纠偏](https://arxiv.org/html/2406.17542v1)

[原榜 New #269](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item269)。 精确来源 2406.17542v1。§§3–5。固定校准信息，以离散变量的贪心坐标更新减少层输出误差，和只做初始四舍五入及其他近似比较。原矩阵、Hessian 近似和每层配置限制收益，量化搜索成本、可执行格式和目标吞吐独立。 采用范围以这里的精确版本和对照为界。

### [FineWeb 后到稿补同规模切片上的分布与共现检查](https://arxiv.org/html/2406.17557v1)

[原榜 New #275](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item275)。 精确来源 2406.17557v1。[早期公开作者原文](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/raw/d06e14e505cd/src/index.html)已有采集、逐 dump 去重、阈值及教育切片，[06-02 同期官方 Space](https://web.archive.org/web/20240602074749id_/https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1)有该接口。当前 v1 §5/Appendix F 对约 10B GPT-2 token 级别的 FineWeb 与 Edu 随机片段分词频与文档共现，额外检查教育过滤前后数据分布。英文词表代理与共现限定结论，缺依据连接到下游模型行为，保早稿和后到实验角色。 采用范围以这里的精确版本和对照为界。

### [多属性激活控制需验证相互干扰](https://arxiv.org/html/2406.17563v1)

[原榜 New #277](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item277)。 精确来源 2406.17563v1。§§3–5。以独立属性方向组成动态干预，并分别测单属性、联合属性和原本任务质量。标记器置信及文本形式可能形成干扰。受测普通文字的程度条件保留，不由选定评判证明任意表达可控。 采用范围以这里的精确版本和对照为界。

### [跨实例 KV 池把复用索引和内存转移接到两阶段服务](https://arxiv.org/pdf/2406.17565v1)

[原榜 New #278](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item278)。 精确来源 2406.17565v1。精确 v1 §§3–7、Figs.3–5。实例仍有各自的内存块，index API 将 prompt token 连到可用 KV 地址，传输层另处理设备/主存及目的分配。全局 prompt tree 给两阶段排队增加 locality 依据。分别对照 colocated/disaggregated 与有无 cache，ShareGPT 分布、存储层级、回传占用及路由错配限制结果。原稿 v2 后到，未用其增补覆盖 v1。 采用范围以这里的精确版本和对照为界。

### [长指令任务需要让修饰条件与答对独立评分](https://arxiv.org/html/2406.17588v1)

[原榜 New #288](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item288)。 精确来源 2406.17588v1。§§3–5。对长上下文中的具体局部约束组合分题，再比较原任务正确和指令遵循。上下文长度、题目条件和评分判据共同影响测量，不能由固定输入长度推任意复杂度成功。 采用范围以这里的精确版本和对照为界。

### [3D 摄像轨迹与外观的生成可有各自负责的阶段](https://arxiv.org/html/2406.17601v1)

[原榜 New #293](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item293)。 精确来源 2406.17601v1。§§4.1–5.5。先用轨迹表示约束相机路径，再生成场景 Gaussian 表示，另以冻结生成先验细化。不同视角质量、轨迹覆盖及时间成本分别看。普通场景实验不保证真实几何或可控全部相机运动。 采用范围以这里的精确版本和对照为界。

### [分布式图训练可随训练时序改变跨切分通信强度](https://arxiv.org/html/2406.17611v1)

[原榜 New #299](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item299)。 精确来源 2406.17611v1。§§III–V，Alg.1/Figs.3–5/App Tables II–III。VARCO 只压缩跨切分边的特征和激活，训练后段逐步提高通信强度。比较固定、全量和无通信及不同切图方法，以原文的浮点项统计约束开销，不作为压缩后的线速或端到端时延。理论结果限邻接与通信日程的声明假设。 采用范围以这里的精确版本和对照为界。

### [稀疏训练从头启动时还要控制剪枝时刻](https://arxiv.org/html/2406.17614v1)

[原榜 New #300](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item300)。 精确来源 2406.17614v1。§§2–4.3。对视觉语音模型将随机初始化、训练早期选择掩码、后续稀疏率及数据量分开，与稠密初始化和完整预训练比较。模型、语料和实际硬件未对应任意训练加速，删参数前后数据预算保同口径。 采用范围以这里的精确版本和对照为界。

### [图像偏好优化可改变噪声空间的误差衡量](https://arxiv.org/html/2406.17636v1)

[原榜 New #309](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item309)。 精确来源 2406.17636v1。§3 Alg.1、§§4–5 Figs.3–4/Tables 1–2。以冻结 U-Net 的下采样特征比较预测和参照的下一含噪 latent，给 DPO/CPO/SFT 下的误差替代信号。区分特定配对及 PartiPrompts 的人工偏好、同训练条件对照和原模型。PickScore 只是测试代理，文中计算式的奖励索引疑义不上升为实现规范。 采用范围以这里的精确版本和对照为界。

### [结构化稀疏梯度允许同步子空间后只归约活动梯度](https://arxiv.org/html/2406.17660v1)

[原榜 New #322](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item322)。 精确来源 2406.17660v1。§§2–4.5、Table1、Appendix G/Alg.6。用少量原始坐标行列构成稀疏投影，保明确的 selected identities，轮换后重置原坐标的 moment 状态。DDP 先对齐索引再归约同形子梯度，可避免持久全梯度 buffer。选择阶段可仍产生完整瞬时梯度，索引通信、访问和重置代价须保留。作者 C4/指令微调到所测模型、硬件和形状。 采用范围以这里的精确版本和对照为界。

### [普通形式推理可分别验证公式可编译及语义](https://arxiv.org/html/2406.17663v1)

[原榜 New #324](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item324)。 精确来源 2406.17663v1。§§3–5 Fig.1/5、Tables 1–2。求解器检查编译与语义测试并反馈失败，语言模型再修正程序和测试。以同一求解器回答受限 FOLIO v2 问题，实验最多四轮，通过自产测试仍可能未捕捉题意。旧版题和新版单列，限普通逻辑基准。 采用范围以这里的精确版本和对照为界。

### [变量改写让污染诊断超出对原题准确率的依赖](https://arxiv.org/html/2406.17681v1)

[原榜 New #332](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item332)。 精确来源 2406.17681v1。§§4–8。以同解题规则改数字或选项，比原题与生成题的相对结果及难度。改写也可能改难度与模型熟悉度，性能差不能单独证明训练泄露。 采用范围以这里的精确版本和对照为界。

### [统一自编码器仍需分开看表征、重建与生成](https://arxiv.org/html/2406.17688v1)

[原榜 New #333](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item333)。 精确来源 2406.17688v1。§§3–5.4、§6。用 masked diffusion 型目标在同编码框架下联合比较表征和生成，保不同 mask、latent 与重建条件。局部重建与下游线性读出有各自证据，抽样时间和图像分布不由统一目标免除。 采用范围以这里的精确版本和对照为界。

### [开放回答多样性不能只由人群偏好总分代替](https://arxiv.org/html/2406.17692v1)

[原榜 New #335](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item335)。 精确来源 2406.17692v1。§§2.2–4.3。控制模型与提示检验对齐前后观点分布、多答案覆盖及蒸馏提示复现。受限题库和评判器定义会改变评判。prompt 可仿效局部输出分布，不证明复制训练流程或人类偏好。 采用范围以这里的精确版本和对照为界。

### [联邦微调可让客户端承担代理而服务端校正](https://arxiv.org/html/2406.17706v1)

[原榜 New #339](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item339)。 精确来源 2406.17706v1。§§3.1–4.4。以可下发的小模型代理更新，服务端通过双层优化和更新聚合对齐全模型接口。客户端设备、异质数据和代理误差共同决定结果，服务器额外计算与通信不消失。 采用范围以这里的精确版本和对照为界。

### [对比学习的选样要考虑样本合在一起时的梯度](https://arxiv.org/html/2406.17711v1)

[原榜 New #342](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item342)。 精确来源 2406.17711v1。§§3.1–4.6、Appendix A.6。用在线 learner 对同一候选批的 loss 减参考模型 loss 衡量可学性，按候选参与的批损失联合选训练子批，和独立打分分开。低分辨率先评分是一种成本折中。参考质量、super-batch 费、分布和通用泛化各验，迭代倍数与 FLOPs 不混算。 采用范围以这里的精确版本和对照为界。

### [辅助自预测可保动力学状态也可能学到干扰](https://arxiv.org/html/2406.17718v1)

[原榜 New #346](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item346)。 精确来源 2406.17718v1。§§3–6。分别推导线性近似下，观测依赖和动态干扰改变重建/自预测目标。另在普通 RL 任务对比价值读出、数据和训练深度。理论条件与实证桥接有限，不证多任务复用都能提升。 采用范围以这里的精确版本和对照为界。

### [少参数结构可以得到满秩却仍受结构集合限制](https://arxiv.org/html/2406.17740v1)

[原榜 New #353](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item353)。 精确来源 2406.17740v1。§§3–6.1。用低位移秩矩阵对照低秩增量，在采样矩阵与视觉微调核表达／精度和结构执行。可满秩不表示覆盖任意矩阵，没有优化核和端到端测量时不承诺吞吐。 采用范围以这里的精确版本和对照为界。

### [输出长短偏好与遵循明确长度指令需分别测](https://arxiv.org/html/2406.17744v1)

[原榜 New #355](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item355)。 精确来源 2406.17744v1。§§3–5。把可验证的长度条件补到普通指令，分条件满足和原回答质量，再比较专用微调与基本提示。长度单位、目标范围、标签和评判偏好共同影响，长度拟合并不表示所有任务质量提升。 采用范围以这里的精确版本和对照为界。

### [记忆测量要分复述、重构和内容回忆](https://arxiv.org/html/2406.17746v1)

[原榜 New #357](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item357)。 精确来源 2406.17746v1。§§2–6。按已提供多少前缀、命中字符串以及恢复语义来分层，回读语料重复、大小与训练阶段。prompt 条件与数据访问可变，任何一项命中都不能决定部署用户的具体事实或实际训练来源。 采用范围以这里的精确版本和对照为界。

### [Shampoo 可写成在特定代理上从单位阵出发的一轮近似](https://arxiv.org/html/2406.17748v1)

[原榜 New #358](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item358)。 精确来源 2406.17748v1。§§2.2、3.1–3.2、4.1–4.2、6。单次幂迭代产生与 Shampoo 对应的 Kronecker 因子关系，准确对象是相应构造的平方而非无条件等于最优 GN。按模型分布独立抽样标签时，给定输入的梯度为零均值，合批结果按批大小换算后的期望可保同一二阶矩。使用真实标签则会引入均值梯度的贡献。比较相似度、模型与来自目标的实际损失，计统计积累和求根成本。 Ch28 的曲率近似部分补入单次单位阵初始化与合批条件，再衔接追踪因子的节。 [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。

### [注意输出字典解释要保原模型行为的回放对照](https://arxiv.org/html/2406.17759v1)

[原榜 New #364](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item364)。 精确来源 2406.17759v1。§§2–4.3/6.1，Fig.1/Table1。对多头输出拼接且尚未 output projection 的状态训练 SAE，把重建导致的 CE 损失、稀疏性和标记解释分开，选定的 head 消融可做局部反证。受测小模型、有限抽样及特征间影响不授权可读描述为完备机制。 采用范围以这里的精确版本和对照为界。

### [跨语知识编辑要验同事实与不同语言的各自外溢](https://arxiv.org/html/2406.17764v1)

[原榜 New #368](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item368)。 精确来源 2406.17764v1。§§2–6。保同一可读事实与目标语言的 pairing，分编辑直接成功、近邻和跨语泛化。语言标签、翻译同义以及未知事实分母限制比较，不由个别结果认语言通用改写。 采用范围以这里的精确版本和对照为界。

### [离线技能转移依赖层级调度和轨迹支持](https://arxiv.org/html/2406.17768v1)

[原榜 New #370](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item370)。 精确来源 2406.17768v1。§§4–6。对良性机械臂任务先从轨迹中提取一段受支持的可复用行为，再在线选用动作或子技能，对新任务学习付费。分提取覆盖、在线预算和不可用技能，不据基准推任意控制或实机安全。 采用范围以这里的精确版本和对照为界。

### [多粒度视觉输入在全局图与对象 crop 之间分证据](https://arxiv.org/html/2406.17770v1)

[原榜 New #371](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item371)。 精确来源 2406.17770v1。§§3–4.3。分低分辨率全局、局部高分辨率和对象级特征，再比较去掉各输入和算子成本。检测/分块可能漏证据、模态拼接增加 token 和前向，目标准确受语料和评价集定义。 采用范围以这里的精确版本和对照为界。

### [视频中文字的内容、几何位置和跨帧连续性要分验](https://arxiv.org/html/2406.17777v1)

[原榜 New #373](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item373)。 精确来源 2406.17777v1。§§3.2–4.3。用独立字形和位置条件在生成时辅助可读文字，再用姿态和时间维约束摄像/运动。OCR 字符结果与原背景保真独立，局部受测语言、字体及动作条件不外推。 采用范围以这里的精确版本和对照为界。

### [协作训练流水修订增加更大模型及网络适配对照](https://arxiv.org/html/2302.12803v2)

[原榜 Replacement #471](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item471)。 精确来源 2302.12803v2。[前版](https://arxiv.org/html/2302.12803v1)的 PipeLearn 已有分割、微批重叠和测试床。v2 Figs.5/7/9/11 与 Tables II–VIII 增 VGG16、ResNet101、MobileNetV3-Large。完整模型放不进设备的点没有 FL 对照。Fig.12 的异构设备和 Fig.14 的带宽变化后重规划，是两个新条件，保实际批量、网络测量、重算计划开销及有限规模。 采用范围以这里的精确版本和对照为界。

### [图分层强化学习新增合成图聚类对照](https://arxiv.org/html/2304.05099v4)

[原榜 Replacement #480](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item480)。 精确来源 2304.05099v4。[前版](https://arxiv.org/html/2304.05099v3)已有两层图组织和 MuJoCo 连续控制。v4 §5.2/Fig.4 新增普通合成图聚类，在原拓扑和给定图阶段比较 NMI。原控制任务与新聚类协议分开，只采用受测结构和目标。 采用范围以这里的精确版本和对照为界。

### [排序修订改变低标签的预训练方法对照工作点](https://arxiv.org/html/2308.00177v4)

[原榜 Replacement #491](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item491)。 精确来源 2308.00177v4。[前版](https://arxiv.org/html/2308.00177v3)的 Table 1 已比较无监督预训练选择，标注组比率为 0.2%。v4 Table 1 改用 0.1% 标注组，§4.3 另按数据集比较预训练配方，对受测 trials 比较 NDCG。按实际标签密度、全体与长尾和额外训练计算读回，不能把改工作点写成新算法。 采用范围以这里的精确版本和对照为界。

### [多模态编解码修订补细化路径和局部消融](https://arxiv.org/html/2309.05519v3)

[原榜 Replacement #497](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item497)。 精确来源 2309.05519v3。[前版](https://arxiv.org/html/2309.05519v2)已给具模态 encoder／projector／decoder 的架构。v3 §§6.1–6.2、Appendix C 加读出消融和输入投影、训练接口细化。在受测数据和冻结组件对照上分辨生成输出与读入成功，保协议与生成空间。示例不是所有方向的质量度量。 采用范围以这里的精确版本和对照为界。

### [小型 FPGA 模型修订补模块组合量化对照](https://arxiv.org/html/2401.02721v2)

[原榜 Replacement #523](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item523)。 精确来源 2401.02721v2。[前版](https://arxiv.org/html/2401.02721v1)已有整体量化和小型模型。v2 Table 5 分模块量化和组合，Table 7 在同一 STL10 设置比较 Cortex-A53 与 FPGA 的计时及 GOPS。Table 8 比较软件模拟和 FPGA 的分类准确率，部分模块数值格式也不同。原硬件、位宽和单个视觉任务限制结论。 采用范围以这里的精确版本和对照为界。

### [主动选样修订单测 DropQuery 的 dropout 比例](https://arxiv.org/html/2401.14555v2)

[原榜 Replacement #533](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item533)。 精确来源 2401.14555v2。[前版](https://arxiv.org/html/2401.14555v1)已有冻结视觉基础特征与低标注预算的基础选样。v2 §§5.4–5.4.1 把 dropout 率消融和表示、分数来源拆开，同预算图像类比较排名。固定可抽池、模型与标注预算时才可采用，要求跨新领域重新验收。 采用范围以这里的精确版本和对照为界。

### [自评判偏好修订补模型尺度和裁决角色的对照](https://arxiv.org/html/2402.11253v3)

[原榜 Replacement #547](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item547)。 精确来源 2402.11253v3。[前版](https://arxiv.org/html/2402.11253v2)已有 HH-Helpful、UltraFeedback 模板和 JM/RM 的核心实证。v3 §7 Table 8 在选定 Llama 尺度下分列 HH 评判准确和 AlpacaEval 作答胜率。固定优化目标、所用判分者、模型和样本，评判得分不识别真实偏好。 采用范围以这里的精确版本和对照为界。

### [组合指令修订增加对未见更长组合的测试](https://arxiv.org/html/2402.11532v2)

[原榜 Replacement #548](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item548)。 精确来源 2402.11532v2。[前版](https://arxiv.org/html/2402.11532v1)已测组合任务和未见单任务。v2 §4.3/Fig.6/App Table 11 明确分训练的组合长度与测试 CoI 4、5，包含额外基座对照。合成组合、评判打分和对照数据质量有依赖，较长链结果限该人口。 采用范围以这里的精确版本和对照为界。

### [后置校正修订补两个通用文本数据的受限对照](https://arxiv.org/html/2402.13414v2)

[原榜 Replacement #551](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item551)。 精确来源 2402.13414v2。[前版](https://arxiv.org/html/2402.13414v1)已含直接用 LLM 当 predictor 的 Appendix E。v2 的 Appendix F 不是新机制。新 Appendix G/Table 6 增 Twitter 和 Cora 普通文本，比较 DeBERTa、GPT-3.5 直接或少样本预测和对应后置校正，限所列数据切分、普通标签与有限准确率，不延伸至其它领域。 采用范围以这里的精确版本和对照为界。

### [遗忘修订把反复删除请求下的质量单测](https://arxiv.org/html/2404.18239v4)

[原榜 Replacement #590](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item590)。 精确来源 2404.18239v4。[前版](https://arxiv.org/html/2404.18239v3)已有二阶近似和一次删除实验。v4 §5.4 扩展不同次序或轮数的删除请求，按保留集质量、指定目标输出与额外步骤读对照。只取虚构数据或受控公开评测，不能从输出变化确认训练数据已物理移除。 采用范围以这里的精确版本和对照为界。

### [整流流模型的三维生成补 Stable Diffusion 3 对照](https://arxiv.org/html/2406.03293v2)

[原榜 Replacement #610](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item610)。 精确来源 2406.03293v2。[前版](https://arxiv.org/html/2406.03293v1)已有 RFDS／RFDS-Rev 及旧 T2I 先验。v2 §4.4/Fig.8 以新先验增加普通文本到三维的可视化证据，模型结构与文字 encoder 同时变化。对照未独立判定各项影响，不从样图推出一般几何质量或吞吐。 采用范围以这里的精确版本和对照为界。

### [具身问答修订补独立场景的中央读出对照](https://arxiv.org/html/2406.10918v3)

[原榜 Replacement #629](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item629)。 精确来源 2406.10918v3。[前版](https://arxiv.org/html/2406.10918v2)的 Fig.5 已含 215 与 53 节点图和 PFI 对照。v3 Appendix A Figs.6–12 新增七个约 20–145 节点的 Matterport 场景，仍按不同场景数据分别读中央答案。Appendix B 仅作可视化。评价限良性模拟、不推真实设备控制或普遍规模关系。 采用范围以这里的精确版本和对照为界。

### [n-gram 新颖性修订检查位置混杂](https://arxiv.org/html/2406.13069v2)

[原榜 Replacement #633](https://web.archive.org/web/20240626014822id_/https://arxiv.org/list/cs/new#item633)。 精确来源 2406.13069v2。[前版](https://arxiv.org/html/2406.13069v1)已有索引和语料出现性警告。v2 Appendix E/Fig.7 将验证文本与模型生成按文档 token 位置分别测，新颖性随位置变化，影响原先按整段量表比较。索引语料、前缀长短和标量汇总各作限定，出现不能证明原训练使用。 采用范围以这里的精确版本和对照为界。

### [语义到声学 token 的对齐和音频读出分别验收](https://arxiv.org/html/2406.17310v1)

精确来源 2406.17310v1。精确 v1 §§2.1–2.3、3.1–3.4/Tables 1–3。单调 transducer 给文本到语义 token 的对齐，后续对离散声学组作 masked decoding，codec 决定重建表示。固定合成后端的消融只分辨前级语义与音频质量，读出受受测语料、分组码本和预算约束。该证据限普通可授权语音研究，对自然度、字符错率与说话风格分开。 采用范围以这里的精确版本和对照为界。

### [OpenAI 1.35.4 澄清 default 服务层的保证边界](https://github.com/openai/openai-python/releases/tag/v1.35.4)

精确来源 1.35.4。[原轮包时钟](https://pypi.org/pypi/openai/1.35.4/json)为 06-26T01:26:46.707529Z。较 1.35.3 的两个 Python 文件仅在 chat completion 同步／异步和参数类型内明确 default 的 uptime SLA 较低且无延迟保证。客户端转发逻辑同版前已存在。静态说明只支持当期接口合同，未提供区域、真实服务时延和实际可用率的测量。 采用范围以这里的精确版本和对照为界。

### [Anthropic 0.29.2 显式扩展 Python tool result 内容类型](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.29.2)

精确来源 0.29.2。[原轮包](https://pypi.org/pypi/anthropic/0.29.2/json)于 06-26T15:54:52.629164Z 首分发。0.29.0 的 ToolResultBlockParam.content 标为 iterable，现一个 type 文件改为 str 或 text/image blocks 的 iterable。tool_use_id 与结果 block 类型规则保持原义。这里只采用 Python 静态注解消歧结论，客户端或服务端的权限、兼容行为和运行吞吐另取原证据。 采用范围以这里的精确版本和对照为界。

### [GLM-4 #242 修复普通 demo 的 system 消息渲染](https://github.com/zai-org/GLM-4/pull/242)

精确来源 bee81e673c4。公共 fork 03:22:01Z 及原仓公开 PR 03:39:03Z 给出同 SHA bee81e673c4… 的本窗可证时点。[三文件精确差分](https://github.com/zai-org/GLM-4/pull/242.patch)让普通历史也带构造出的 system 消息，工具的段标题仅在相应信息确有内容时追加。基础模型未变。只采用随示例处理的静态消息合同，未执行应用、工具或服务。六月 29 的主线纳入为后到交付角色。 采用范围以这里的精确版本和对照为界。

### [Kimi 客户端缓存示例分开业务键和缓存句柄](https://platform.kimi.com/blog/posts/enhance-kimi-api-bot-with-context-caching)

精确来源 Kimi 技术示例。原网页 time 与可见日期为 06-26。作者以稳定业务键保存可更换的 cache_id，使用前远端读状态，仅把已就绪的句柄交给对话路径。旧 06-19 预告未给这个客户端接口，07-01 正式公测是另一交付角色。正文摘要和实际示例对非 ready 时何时重建写法有差异，本次仅采用标识与状态的分责。并发去重、幂等、租户隔离和真实时延缺实证。 采用范围以这里的精确版本和对照为界。

## 5. 缺口与下一步

- **本窗终态保留项。** 当前 Research 索引、窗内 News 回放和邻近目录无法重建所有官方 2024 日切。Seed 两类实际缺 5／29 条，MiniMax 两站分页止点明确晚于目标。收到目标日的原始全目录、带可证日期的具名原文，或缺失的原分页时重开相应来源。缺失部分不用于正面证据、Books 或无遗漏断言。
- 混元全源与明确已暂停的具名 Google OpenReview 保持停止，只有对应授权或可授权且原始的材料才能重开。eess.AS 历史目录未载，本日仅根据已证具名论文的窗口组合收录。
- 06-27 后到 Gemma 2、Anthropic 0.30.0、Gemini 0.7.1 按实际具名交付和源日另审。GLM-4 #242 于 06-29 合入的是既在本窗公开的同一补丁。

## 6. 复核

复核者：/root/week_acceptance（非本日作者）
结论：通过

- 重新解析三份 Wednesday 原榜及前四后一个日界控制。原榜 373/85/238，共 696 个唯一身份。911 个 DataCite 注册中包含全部 458 个 New/Cross，OAI 382 条无翻页。复核 14 固定来源、两项具名表外来源及 eess.AS 文章的同日联合界。分别对读 GLM 前后精确补丁与完整小时公开事件、OpenAI 和 Anthropic 的前后轮包、Kimi 早稿与后到公测，以及 FineWeb 后到证据和早稿。
- 逐项比对 84 个候选的原件定位、准入、证据段及 Books 决定。13 条重要修订读回前后版本。对 PiPar、FGRL、Self-Judge、LlmCorr、EQA 等只保本版的具体增量。被撤下的 GLAD 通用图比较和两项消融已有原版，另保限定领域。其余代表排除分层核对较早同核项目、无实质修订、范围外项目、停止的风险线索与工程重复角色，不把宽榜其他材料描述为全篇复核。
- 三处书稿按当前实盘和写前快照复核，各一段。稳定 owner、具体锚点、实际索引和独立写后结论见下。V3、相对链接、当期配对及两侧 Git 空白均通过。§5 的外部限制维持隔离，无当期可继续执行事项。

- 首批准入由 /root/weekly_projects 回读原榜与九份精确稿，核对时序反例不是整套超参数等同、草稿概率是树选择代理、DiT 位组和步间量尺、DDP 活动坐标的刷新成本、Shampoo 的近似对象。原榜范围、安全排除、工程差额和首次角色按记录各自回读。
- 三处写前及写后均由 /root/week_acceptance 独立对原文、前档、实盘和索引。Ch38 23ce0f9abec8，保分支原依赖和不同设备组。Ch48 0bdd24fe2717，保祖先优先和 verifier 的提交责任。Ch28 78fe1f47f13b，修订处明确模型标签抽样与给定输入的零均值。三者暂存身份依次 a39a9070bad9、95a8d6abf087、14e46c374ca4，原 Book 段落保留。
