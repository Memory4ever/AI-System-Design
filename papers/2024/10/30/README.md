# Daily Research — 2024-10-30

**规范：** V3
**窗口：** 2024-10-29 ～ 2024-10-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:29:54+08:00

## 1. 结论

本窗较有价值的增量是把程序的保存对象与运行对象分开。NeuZip 编码 BF16 权重的指数，用到该层时才恢复数值，更新后写回压缩表示。Ch54 补了峰值暂存及与梯度/优化器资源的分账。FIRP 与多候选解码修订进一步表明，草稿产生、目标验证和采样条件需要独立计量。BLAST 与 EoRA 保留为不同压缩条件的实验证据。

多模态结果中，MarDini 区分低分辨率时序规划与高分辨率去噪，SD3.5 Medium 主分支更新是可证交付，前者的论文实验和后者的开源推理分支不互相代签。长答、检索与 Agent 实验只保存可复核的局部对照，外部行动和上线性能均未验证。

同期 cs 榜为 New 748、Cross 109、Replacement 565。共 86 项候选与修订，其中 66 个 exact v1、15 个旧版的重要修订、5 个机构及工程事件。证据 51 深入、35 标准。Books 1 整合、4 已有覆盖、81 仅报告。[来源原证](../_sources/daily-20241030/SOURCE_EVIDENCE.md)、[精确版本与原榜位置](../_sources/daily-20241030/PAPER_NOTES.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[10-29 同期公开索引](https://web.archive.org/web/20241029061957id_/https://openai.com/news/research/)、[RSS](https://openai.com/news/rss.xml)、[API 历史](https://developers.openai.com/api/docs/changelog)及 Python uploads。 | 受阻 | 实读可见研究条、当日案例及发布接口，未见目标机制；仅覆盖存有的历史页面范围。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[API changes](https://platform.claude.com/docs/en/release-notes/overview)、[PyPI](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 10-22 与 11-01～02 可见夹界，无该日 SDK 发布，独立历史研究日档未恢复。 |
| SRC-GOOGLE-AI | [DeepMind 研究 p4](https://deepmind.google/research/publications/page/4/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)，Gemini／Vertex 官方日志。 | 受阻 | 现代站点和专题目录不能复原满日研究集合。原 Vertex 10-25 和已延期公告不移至本日。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)、[Blog p9–10](https://ai.meta.com/blog/?page=10)、[工程月目录](https://engineering.fb.com/2024/10/)、公开包和主线，原 MarDini 作者页／论文。 | 受阻 | MarDini 原榜证据已纳一族，日目录缺失。不重开先前量化权重 401。 |
| SRC-QWEN | [Blog p5–6](https://qwenlm.github.io/page/5/)、旧 Qwen2.5 仓主线、Qwen2-VL/AWQ 模型历史、[归档前后](https://qwenlm.github.io/page/6/)。 | 已检查 | Qwen 主线的具名 #996 只改 OpenLLM 文档；旧发布及同构模型不重计。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)、V2 与 [Janus 官方主线](https://github.com/deepseek-ai/Janus/commits/main/?since=2024-10-28&until=2024-10-30)。 | 已检查 | 主题内的日志和指名仓页未支持新工程事实，API 限流见旁证。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[更新日志](https://platform.kimi.com/blog/posts/changelog)和[官方仓](https://github.com/MoonshotAI)。 | 受阻 | 可见更新 09-30→11-04，已公开旧工件不重计，历史技术日目录缺。 |
| SRC-TENCENT-HUNYUAN | 用户停止整源及已识别同身份。 | 受阻 | 未访问，待用户明确解除或给已授权对应原件。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) p1–2、News p3、[官方 Release](https://docs.z.ai/release-notes/new-released)、GLM-4/CogVideo 真实分支。 | 受阻 | GLM-4 三个公开变更聚为一族，GLM-4-Voice 独立 #46 提案已核，当前目录不能替代当日目录；AutoGLM 原入口既有停止保持。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)、2024 双类别分页 0/20/40/60 和原组织仓。 | 受阻 | AutoKaggle 只计有本日原榜的技术稿；现代动态目录不提供历史覆盖/首次时钟。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[作者 Releases](https://github.com/PaddlePaddle/ERNIE/releases)、[默认 release/v1.5 主线](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2024-10-28&until=2024-10-30)。 | 受阻 | 公开网页窗口未见主分支更新，REST 限流，旧技术目录未恢复。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[官方仓](https://github.com/XiaomiMiMo)、[早期模型技术稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 该源当时尚未发布。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术页](https://agent.minimax.io/docs/techblog)及双语 News 8–10。 | 受阻 | 现代资料有 10-23→30 邻近条，未恢复当年技术目录；早视频及 API 角色不重计。 |
| SRC-ARXIV | [当期 10-29 官方榜](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new)、前榜、同日四捕获与原 New/Cross/Replacement。 | 已检查 | 748/109/565；指定相关类 597/85/459 从中定位主题，不将全榜作证据队列。 |
| SRC-OPENREVIEW | 只识别已知论坛/发布角色及停止范围。 | 未触发 | 既有 Google OpenReview 及已见验证限制不重试；同名早稿不拿没有原件的日期冒充首发。 |
| 补检：[DataCite](https://api.datacite.org/dois) | arxiv.content 时间窗 16 页及官方 OAI 单页，与原榜按 ID 验证。 | 已检查 | 1,541 登记；679 个主题类注册 ID 与官方榜同榜；注册和 OAI 不定首发。 |
| 表外：[Stability](https://github.com/Stability-AI/sd3.5) | SD3.5 Medium #10、#11 及同日公开事件。 | 受阻 | 代码分支和受限 guidance 已实核，HF 款专属历史 401 后停止。 |
| 表外：[GitHub](https://github.blog/changelog/) | 现场前的 Models 对比入口及 VS Code v0.22 的编辑边界，按官方 JSON-LD 两时钟。 | 已检查 | 两个本窗发布；模型选择、多供应商交付文章晚于本窗，隔离。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [形式命题与反应式程序合成分工](https://arxiv.org/html/2410.19736v1) | 2024-10-29 | 形式命题与反应式程序合成分工。2+2+2 = 6 | 标准完成 | 仅报告 |
| [LocateBench 定位考核](https://arxiv.org/html/2410.19808v1) | 2024-10-29 | LocateBench 定位考核。2+1+2 = 5 | 标准完成 | 仅报告 |
| [交互 RL 后提示改写敏感性](https://arxiv.org/html/2410.19920v1) | 2024-10-29 | 交互 RL 后提示改写敏感性。2+2+2 = 6 | 深入完成 | 仅报告 |
| [语言接口外接因果世界模型](https://arxiv.org/html/2410.19923v1) | 2024-10-29 | 语言接口外接因果世界模型。2+2+2 = 6 | 标准完成 | 仅报告 |
| [加视觉能力时的语言遗忘](https://arxiv.org/html/2410.19925v1) | 2024-10-29 | 加视觉能力时的语言遗忘。2+2+2 = 6 | 深入完成 | 仅报告 |
| [基于缓存重要度的防御适用边界](https://arxiv.org/html/2410.19937v1) | 2024-10-29 | 基于缓存重要度的防御适用边界。2+2+2 = 6 | 深入完成 | 仅报告 |
| [随机行为下的状态动作蒸馏](https://arxiv.org/html/2410.19982v1) | 2024-10-29 | 随机行为下的状态动作蒸馏。2+2+2 = 6 | 标准完成 | 仅报告 |
| [按层区分多任务表示与指令微调](https://arxiv.org/html/2410.20008v1) | 2024-10-29 | 按层区分多任务表示与指令微调。2+2+2 = 6 | 深入完成 | 仅报告 |
| [局部视频风格的对应与平滑](https://arxiv.org/html/2410.20084v1) | 2024-10-29 | 局部视频风格的对应与平滑。2+1+2 = 5 | 标准完成 | 仅报告 |
| [RARe 示例进入检索嵌入的条件](https://arxiv.org/html/2410.20088v1) | 2024-10-29 | RARe 示例进入检索嵌入的条件。2+2+2 = 6 | 深入完成 | 仅报告 |
| [小初始化网络的训练平台期](https://arxiv.org/html/2410.20119v1) | 2024-10-29 | 小初始化网络的训练平台期。2+2+2 = 6 | 深入完成 | 仅报告 |
| [GFlowNet 保留同题不同正确路径](https://arxiv.org/html/2410.20147v1) | 2024-10-29 | GFlowNet 保留同题不同正确路径。2+2+2 = 6 | 标准完成 | 仅报告 |
| [测试分布中的自适应负类原型](https://arxiv.org/html/2410.20149v1) | 2024-10-29 | 测试分布中的自适应负类原型。2+2+1 = 5 | 标准完成 | 仅报告 |
| [逐样本 prompt 的扩散生成](https://arxiv.org/html/2410.20164v1) | 2024-10-29 | 逐样本 prompt 的扩散生成。2+2+1 = 5 | 标准完成 | 仅报告 |
| [PathWeave 增加模态时复用跨模态路径](https://arxiv.org/html/2410.20178v1) | 2024-10-29 | PathWeave 增加模态时复用跨模态路径。2+2+2 = 6 | 标准完成 | 仅报告 |
| [传递推理与词语关联对照](https://arxiv.org/html/2410.20200v1) | 2024-10-29 | 传递推理与词语关联对照。2+2+2 = 6 | 深入完成 | 仅报告 |
| [有示例依赖的策略规划](https://arxiv.org/html/2410.20215v1) | 2024-10-29 | 有示例依赖的策略规划。2+2+1 = 5 | 标准完成 | 仅报告 |
| [多轮长视频的自适应取帧](https://arxiv.org/html/2410.20252v1) | 2024-10-29 | 多轮长视频的自适应取帧。2+2+1 = 5 | 标准完成 | 仅报告 |
| [量化令视觉模型偏移方向不一致](https://arxiv.org/html/2410.20265v1) | 2024-10-29 | 量化令视觉模型偏移方向不一致。2+2+2 = 6 | 深入完成 | 仅报告 |
| [MarDini 分离时间规划与高分辨率生成](https://arxiv.org/html/2410.20280v1) | 2024-10-29 | MarDini 分离时间规划与高分辨率生成。2+2+2 = 6 | 深入完成 | 仅报告 |
| [非配对输出下的有害响应抑制](https://arxiv.org/html/2410.20298v1) | 2024-10-29 | 非配对输出下的有害响应抑制。2+2+1 = 5 | 深入完成 | 仅报告 |
| [WindTunnel 的语料社群抽样](https://arxiv.org/html/2410.20301v1) | 2024-10-29 | WindTunnel 的语料社群抽样。2+2+1 = 5 | 标准完成 | 仅报告 |
| [语言模型后接晚融合语音生成](https://arxiv.org/html/2410.20336v1) | 2024-10-29 | 语言模型后接晚融合语音生成。2+2+2 = 6 | 标准完成 | 仅报告 |
| [历史表示约束测试时 prompt 更新](https://arxiv.org/html/2410.20346v1) | 2024-10-29 | 历史表示约束测试时 prompt 更新。2+2+1 = 5 | 标准完成 | 仅报告 |
| [把少量交互轨迹作为动力学条件](https://arxiv.org/html/2410.20357v1) | 2024-10-29 | 把少量交互轨迹作为动力学条件。2+2+1 = 5 | 标准完成 | 仅报告 |
| [长舞蹈局部生成服从跨段节拍](https://arxiv.org/html/2410.20389v1) | 2024-10-29 | 长舞蹈局部生成服从跨段节拍。2+1+2 = 5 | 标准完成 | 仅报告 |
| [ThunderKittens 的正式内核比较与异步分工](https://arxiv.org/html/2410.20399v1) | 2024-10-29 | ThunderKittens 的正式内核比较与异步分工。2+2+2 = 6 | 深入完成 | 仅报告 |
| [水印强度与猜测验收效率的约束](https://arxiv.org/html/2410.20418v1) | 2024-10-29 | 水印强度与猜测验收效率的约束。2+2+2 = 6 | 深入完成 | 仅报告 |
| [AutoKaggle 用测试分开合成步骤与评分](https://arxiv.org/html/2410.20424v1) | 2024-10-29 | AutoKaggle 用测试分开合成步骤与评分。2+2+1 = 5 | 标准完成 | 仅报告 |
| [GrounDiT 局部条件与全局上下文](https://arxiv.org/html/2410.20474v1) | 2024-10-29 | GrounDiT 局部条件与全局上下文。2+2+2 = 6 | 标准完成 | 仅报告 |
| [多模态 ICL 的检索、顺序和提示分别验证](https://arxiv.org/html/2410.20482v1) | 2024-10-29 | 多模态 ICL 的检索、顺序和提示分别验证。2+2+2 = 6 | 深入完成 | 仅报告 |
| [FIRP 用未来中间表示构造草稿](https://arxiv.org/html/2410.20488v1) | 2024-10-29 | FIRP 用未来中间表示构造草稿。2+2+2 = 6 | 深入完成 | 已有覆盖 · INFER-SPECULATIVE-DECODING · [Ch48 的草稿产生与验证分工](../../../../books/part-05-inference-system/48-speculative-decoding.md#draft-capacity-可以借用-target-feature但不能借走-commit-authority) |
| [ARLON 时序信号引导长视频 DiT](https://arxiv.org/html/2410.20502v1) | 2024-10-29 | ARLON 时序信号引导长视频 DiT。2+2+1 = 5 | 标准完成 | 仅报告 |
| [CodeRosetta 用结构信号比较良性翻译](https://arxiv.org/html/2410.20527v1) | 2024-10-29 | CodeRosetta 用结构信号比较良性翻译。2+2+1 = 5 | 标准完成 | 仅报告 |
| [困难推理的监督源与错误强度](https://arxiv.org/html/2410.20533v1) | 2024-10-29 | 困难推理的监督源与错误强度。2+2+2 = 6 | 深入完成 | 仅报告 |
| [TabDiff 按字段类型学习带条件噪声](https://arxiv.org/html/2410.20626v1) | 2024-10-29 | TabDiff 按字段类型学习带条件噪声。2+2+1 = 5 | 标准完成 | 仅报告 |
| [NeuZip 在训练层边界保存压缩权重](https://arxiv.org/html/2410.20650v1) | 2024-10-29 | NeuZip 在训练层边界保存压缩权重。3+2+2 = 7 | 深入完成 | 整合 · INFER-GPU-MEMORY · [Ch54 的逻辑表示与实际驻留](../../../../books/part-05-inference-system/54-gpu-memory.md#先分清逻辑表示与真正驻留的对象) |
| [SubgraphRAG 将可扩展子图检索同推理解耦](https://arxiv.org/html/2410.20724v1) | 2024-10-29 | SubgraphRAG 将可扩展子图检索同推理解耦。2+2+2 = 6 | 标准完成 | 仅报告 |
| [Faster WIND 改变迭代偏好蒸馏的更新量](https://arxiv.org/html/2410.20727v1) | 2024-10-29 | Faster WIND 改变迭代偏好蒸馏的更新量。2+2+2 = 6 | 深入完成 | 仅报告 |
| [Matryoshka 训练外置控制器引导固定 LLM](https://arxiv.org/html/2410.20749v1) | 2024-10-29 | Matryoshka 训练外置控制器引导固定 LLM。2+2+2 = 6 | 标准完成 | 仅报告 |
| [Plan×RAG 分解查询成带依赖关系的任务](https://arxiv.org/html/2410.20753v1) | 2024-10-29 | Plan×RAG 分解查询成带依赖关系的任务。2+2+2 = 6 | 标准完成 | 仅报告 |
| [MrT5 在字节模型内部学习何时删 token](https://arxiv.org/html/2410.20771v1) | 2024-10-29 | MrT5 在字节模型内部学习何时删 token。2+2+2 = 6 | 深入完成 | 仅报告 |
| [EMBER 区分答对与措辞确定性](https://arxiv.org/html/2410.20774v1) | 2024-10-29 | EMBER 区分答对与措辞确定性。2+2+2 = 6 | 深入完成 | 已有覆盖 · PLATFORM-EVALUATION-SYSTEM · [Ch66 的评分测量边界](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的误差会传入总体比例和下游统计) |
| [语义蕴含图评估长答案各断言不确定性](https://arxiv.org/html/2410.20783v1) | 2024-10-29 | 语义蕴含图评估长答案各断言不确定性。2+2+2 = 6 | 标准完成 | 仅报告 |
| [改写语料对内容质量和语言的影响](https://arxiv.org/html/2410.20796v1) | 2024-10-29 | 改写语料对内容质量和语言的影响。2+2+2 = 6 | 深入完成 | 仅报告 |
| [NewTerm 滚动新术语评测](https://arxiv.org/html/2410.20814v1) | 2024-10-29 | NewTerm 滚动新术语评测。2+1+2 = 5 | 标准完成 | 仅报告 |
| [相同来源倾向在 judge 与检索生成不同](https://arxiv.org/html/2410.20833v1) | 2024-10-29 | 相同来源倾向在 judge 与检索生成不同。2+2+2 = 6 | 深入完成 | 仅报告 |
| [弱监督奖励把投票依赖与阈值分开](https://arxiv.org/html/2410.20869v1) | 2024-10-29 | 弱监督奖励把投票依赖与阈值分开。2+2+2 = 6 | 标准完成 | 仅报告 |
| [FACTS 用可组合的状态因子表示变化](https://arxiv.org/html/2410.20922v1) | 2024-10-29 | FACTS 用可组合的状态因子表示变化。2+2+2 = 6 | 标准完成 | 仅报告 |
| [张量化注意力把长跳连接拆成多跳](https://arxiv.org/html/2410.20926v1) | 2024-10-29 | 张量化注意力把长跳连接拆成多跳。2+2+2 = 6 | 深入完成 | 仅报告 |
| [VLMimic 用层级动作约束表达演示](https://arxiv.org/html/2410.20927v1) | 2024-10-29 | VLMimic 用层级动作约束表达演示。2+2+1 = 5 | 标准完成 | 仅报告 |
| [实体缺失对注意力重叠的反证](https://arxiv.org/html/2410.20972v1) | 2024-10-29 | 实体缺失对注意力重叠的反证。2+2+2 = 6 | 深入完成 | 仅报告 |
| [FACT 在多事实测试中逐轮重写上下文](https://arxiv.org/html/2410.21012v1) | 2024-10-29 | FACT 在多事实测试中逐轮重写上下文。2+2+2 = 6 | 深入完成 | 仅报告 |
| [扩散语言模型沿时间自蒸馏少步解码](https://arxiv.org/html/2410.21035v1) | 2024-10-29 | 扩散语言模型沿时间自蒸馏少步解码。2+2+2 = 6 | 深入完成 | 仅报告 |
| [FusedInf 把边缘函数切换的装载与图复用分开](https://arxiv.org/html/2410.21120v1) | 2024-10-29 | FusedInf 把边缘函数切换的装载与图复用分开。2+2+2 = 6 | 标准完成 | 仅报告 |
| [HoPE 区分位置无关项和旋转项](https://arxiv.org/html/2410.21216v1) | 2024-10-29 | HoPE 区分位置无关项和旋转项。2+2+2 = 6 | 深入完成 | 仅报告 |
| [仅在生成部分位置提高采样多样性](https://arxiv.org/html/2410.21236v1) | 2024-10-29 | 仅在生成部分位置提高采样多样性。2+2+1 = 5 | 标准完成 | 仅报告 |
| [LongReward 长输入的四项响应证据](https://arxiv.org/html/2410.21252v1) | 2024-10-29 | LongReward 长输入的四项响应证据。2+2+2 = 6 | 深入完成 | 已有覆盖 · TRAIN-DPO · [Ch34 的偏好数据与 DPO](../../../../books/part-04-training-system/34-dpo.md#数据质量不仅是过滤低分回答) |
| [OneDP 把扩散策略蒸成一步的运动生成](https://arxiv.org/html/2410.21257v1) | 2024-10-29 | OneDP 把扩散策略蒸成一步的运动生成。2+2+2 = 6 | 标准完成 | 仅报告 |
| [AutoBench-V 将合成题目与题目验收分开](https://arxiv.org/html/2410.21259v1) | 2024-10-29 | AutoBench-V 将合成题目与题目验收分开。2+2+2 = 6 | 深入完成 | 仅报告 |
| [BLAST 让块共享基同时保各块系数](https://arxiv.org/html/2410.21262v1) | 2024-10-29 | BLAST 让块共享基同时保各块系数。2+2+2 = 6 | 深入完成 | 仅报告 |
| [EoRA 按输入协方差补偿压缩误差](https://arxiv.org/html/2410.21271v1) | 2024-10-29 | EoRA 按输入协方差补偿压缩误差。2+2+2 = 6 | 深入完成 | 仅报告 |
| [简单算术电路的局部启发式组合](https://arxiv.org/html/2410.21272v1) | 2024-10-29 | 简单算术电路的局部启发式组合。2+2+2 = 6 | 深入完成 | 仅报告 |
| [DiT 与 UNet 的局部性偏置比较](https://arxiv.org/html/2410.21273v1) | 2024-10-29 | DiT 与 UNet 的局部性偏置比较。2+2+2 = 6 | 深入完成 | 仅报告 |
| [SAE 语义几何分三个尺度验证](https://arxiv.org/html/2410.19750v1) | 2024-10-29 | SAE 语义几何分三个尺度验证。2+2+2 = 6 | 深入完成 | 仅报告 |
| [GAN 的数据缩放与加噪不是同一正则](https://arxiv.org/html/2410.20780v1) | 2024-10-29 | GAN 的数据缩放与加噪不是同一正则。2+2+1 = 5 | 标准完成 | 仅报告 |
| [扩散目标学习增加顺逆轨迹的对照](https://arxiv.org/html/2310.02505v3) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [体积保持 Transformer 明确有效结构和开销](https://arxiv.org/html/2312.11166v3) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [推理扰动新增已知原题的对照](https://arxiv.org/html/2401.09395v5) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [KVQuant 增加跨标定域质量对照](https://arxiv.org/html/2401.18079v5) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [L4Q 给低比特路径的初始化与暖启反证](https://arxiv.org/html/2402.04902v4) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [长答置信校准增加任务和参考文档控制](https://arxiv.org/html/2402.06544v2) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [StreamingDialogue 补不再训练与长序列驻留对照](https://arxiv.org/html/2403.08312v2) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CATS 扩展稀疏门限的质量资源对照](https://arxiv.org/html/2404.08763v3) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [逆向知识应用补嵌入维度和显式上下文的反证](https://arxiv.org/html/2405.04669v2) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [4-bit Shampoo 补调度与起始维度的对照](https://arxiv.org/html/2405.18144v2) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ME-Switch 分开路由与共享基础权重的压缩差值](https://arxiv.org/html/2406.09041v2) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [GraphPipe 新增并行机会和较大微批的消融](https://arxiv.org/html/2406.17145v2) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [不均匀层精度补相同预算的比较](https://arxiv.org/html/2406.17415v3) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [缩放拟合补验证点和超参最优假设](https://arxiv.org/html/2406.19146v3) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [多候选早停补小草稿与非贪心收益反证](https://arxiv.org/html/2409.10644v2) | 2024-10-29 | 重要修订，不重复评分 | 深入完成 | 已有覆盖 · INFER-SPECULATIVE-DECODING · [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#draft-capacity-可以借用-target-feature但不能借走-commit-authority) |
| [Stable Diffusion 3.5 Medium 的可用模型分支](https://github.com/Stability-AI/sd3.5/commit/64131bb6216723e26f124e8aae6f11212a487367) | 2024-10-29 | Stable Diffusion 3.5 Medium 的可用模型分支。2+2+2 = 6 | 深入完成 | 仅报告 |
| [GLM-4 聊天示例切换到 Transformers 原生加载](https://github.com/zai-org/GLM-4/commit/94776fb8415ebccd6d7d4fba24cff240c061700f) | 2024-10-29 | GLM-4 聊天示例切换到 Transformers 原生加载。1+2+1 = 4 | 深入完成 | 仅报告 |
| [GitHub Models 预览固定对照的参数身份](https://github.blog/changelog/2024-10-29-github-models-is-now-available-in-public-preview/) | 2024-10-29 | GitHub Models 预览固定对照的参数身份。2+2+1 = 5 | 标准完成 | 仅报告 |
| [Copilot VS Code 0.22 的可审范围与应用边界](https://github.blog/changelog/2024-10-29-multi-file-editing-code-review-custom-instructions-and-more-for-github-copilot-in-vs-code-october-release-v0-22/) | 2024-10-29 | Copilot VS Code 0.22 的可审范围与应用边界。2+2+1 = 5 | 标准完成 | 仅报告 |
| [GLM-4-Voice #46：将 INT4 设为显式选项](https://github.com/zai-org/GLM-4-Voice/pull/46) | 2024-10-29 | 上一版强制 NF4 已回滚，这次公开提案把量化改为显式选择，但设备映射仍需验。重要修订，不重复评分 | 深入完成 | 仅报告 · 具名分支的公开接口与适配限制 |

## 4. 证据与知识整合

### [形式命题与反应式程序合成分工](https://arxiv.org/html/2410.19736v1)

[原榜 New #1](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item1)。v1 方法的分解单元是 LLM 起草可读规范与形式合成器在给定环境假设下生成反应逻辑。实验和失败样例比较直接生成，形式正确性取决于输入规范，不能保证规范真能代表需求；证据限作者合成任务和可表达性质。

### [LocateBench 定位考核](https://arxiv.org/html/2410.19808v1)

[原榜 New #46](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item46)。v1 §§2.1–3.2 用自然指令和明确几何目标分开测模型定位，通过不同回答格式核单一模型的画点误差，§4 将会定位与会指出关系区分。GPT-4o 人机差距以该抽样、人类基线和容差为限。

### [交互 RL 后提示改写敏感性](https://arxiv.org/html/2410.19920v1)

[原榜 New #106](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item106)。v1 §§3.3、4–6 比较同环境 RL 前后、不同同义提示以及带对比损失的处理方式。训练策略在未见改写下降，提示含信息量、环境状态编码和实质任务变化要分开；表示分析辅助诊断，收益仅属文章文字游戏而非开放环境。

### [语言接口外接因果世界模型](https://arxiv.org/html/2410.19923v1)

[原榜 New #108](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item108)。v1 §§3.3、4.1–4.2 将学习到的因果状态/动作通过 grounding 接给 LLM，使模型查询反事实和时间展开；§6 的文本动作到环境真实干预还依赖受控域和可识别假设，不能外推开放世界真实因果。

### [加视觉能力时的语言遗忘](https://arxiv.org/html/2410.19925v1)

[原榜 New #110](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item110)。v1 §2.2 和 §§3.1–3.3 在同一 LLaVA 设定分别看语言基线、视觉训练和五种持续学习处理，再看任务序列。视觉效果可保同时减少部分语言退化，但缺口随语言任务不同；15% 结果是选定测量，保持算力和训练数据才有直接比较。

### [基于缓存重要度的防御适用边界](https://arxiv.org/html/2410.19937v1)

[原榜 New #116](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item116)。v1 §§4.2–4.3、5.2–5.3 只核原作者防御与正常任务。重要度阈值能改变测试中的安全和可用性，保留正常指令/长输入的代价要分项验收；作者设定不能推出实时鲁棒、通用适用或免另层验证。

### [随机行为下的状态动作蒸馏](https://arxiv.org/html/2410.19982v1)

[原榜 New #133](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item133)。v1 任务设计和比较把决策模型的蒸馏目标与生成预训练轨迹的行为分开：随机采集不用为每个环境先得到已学好的行为策略，但仍需要状态、动作和蒸馏所需任务信号。实验只支持任务族的 zero-shot，不能读成无训练信息。

### [按层区分多任务表示与指令微调](https://arxiv.org/html/2410.20008v1)

[原榜 New #145](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item145)。v1 §§2、4.1–4.5 比较约 60 任务在基础/IT 模型的逐层可读性、聚类和未见任务。能线性读出只证明观测，不给因果控制或模型各层普遍分工；各簇和深度归属受模型、数据与探针约束。

### [局部视频风格的对应与平滑](https://arxiv.org/html/2410.20084v1)

[原榜 New #181](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item181)。v1 §§4.1–4.3 用反演特征对区域 mask 逐帧传播，再按 latent 与 attention 做局部风格变换、光流窗口平滑；§5.4 消融分别评价内容和时间连贯，错误对应会污染保留区，低运动例上成效不能代替长片段。

### [RARe 示例进入检索嵌入的条件](https://arxiv.org/html/2410.20088v1)

[原榜 New #182](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item182)。v1 §3、§§5–6：给原编码器只提示 query–document 示范无稳定收益，训练阶段就配语义相关查询的示例才支持推理时同用途。对 BEIR/RAR-b 同模型微调、随机/相关示例、样本数与 query 编码开销分账，增益不等于任意检索都会改善。

### [小初始化网络的训练平台期](https://arxiv.org/html/2410.20119v1)

[原榜 New #199](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item199)。v1 §§3.2–4.3 对初始平台、首次下降和次平台给不同解释，后段转出平台有实验与启发推导而不给同等级定理；区分宏观 loss 阶段和局部参数能动程度。模型与初始化假设不能拿作大规模训练停更条件。

### [GFlowNet 保留同题不同正确路径](https://arxiv.org/html/2410.20147v1)

[原榜 New #210](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item210)。v1 §§3–4 将目标从最大化单个奖励改为按奖励分配轨迹概率，对数学数据分别测最终正确率及不同中间步的多样性。计算同题多条推导还依赖可接受的终局信号，正确答案不证明每条推导有效。

### [测试分布中的自适应负类原型](https://arxiv.org/html/2410.20149v1)

[原榜 New #211](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item211)。v1 §§3.2、4.2–4.3 比较固定文本负标签与从测试流估出的任务级、样本级视觉代理；负类缓冲是否取得带代表性的特征是额外输入依赖。OOD 台架和固定 backbone 可验，持续流分布变化与初始空缓冲的行为另待。

### [逐样本 prompt 的扩散生成](https://arxiv.org/html/2410.20164v1)

[原榜 New #221](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item221)。v1 §§4.1–5.3 训练时可用标签制造逐样本优化目标，推理只根据样本从随机初始化生成提示。拆出 prompt 与标签分布偏移、样本条件和生成成本，结果仅支持列出的文本/视觉分类管线。

### [PathWeave 增加模态时复用跨模态路径](https://arxiv.org/html/2410.20178v1)

[原榜 New #230](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item230)。v1 §§3.2–5.3 将新模态和已学共享路径分别接入 adapter-in-adapter，再以门控选分支，训练按单模态逐步进行。比较含联合预训练和去门控条件；只证明作者测试的模态序列/组合，未涵盖任意后加入模态。

### [传递推理与词语关联对照](https://arxiv.org/html/2410.20200v1)

[原榜 New #239](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item239)。v1 §§3–6 在 QASC 及构造对照中分别改组成前提、词序、词语关联与重叠，表面正确可接近启发式条件。合成对照有独立价值，不能说明只靠关联或能恢复完整内部推理算法。

### [有示例依赖的策略规划](https://arxiv.org/html/2410.20215v1)

[原榜 New #245](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item245)。v1 §§3.2–3.3 按示范条件学习 Q 值，再以策略分配推理路径；§4.3 把重排序与规划表现分开。零样本指目标问题推理时的设置，Q 训练数据和算力不能从账上消失，结果限作者所测分布。

### [多轮长视频的自适应取帧](https://arxiv.org/html/2410.20252v1)

[原榜 New #264](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item264)。v1 §§3–5 用初次答题信号决定是否追加时段和更细帧，而非统一拉长所有上下文；逐轮质量与处理帧数需分账。模型自产反馈可能漏掉未观察的细事件，固定采样基线和数据集决定收益。

### [量化令视觉模型偏移方向不一致](https://arxiv.org/html/2410.20265v1)

[原榜 New #272](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item272)。v1 §§2–3 逐量化位宽和视觉语言模型对应比较基线与量化版；不同群体/任务的偏移方向甚至不一致，不能从平均性能或位宽推断风险单调。限样本群体定义与评测协议，保持质量和分组验收独立。

### [MarDini 分离时间规划与高分辨率生成](https://arxiv.org/html/2410.20280v1)

[原榜 New #283](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item283)。v1 §§2.1–2.4、3.1–3.3 将较重的低分辨率 masked 时间 encoder 与较轻的高分辨率生成分开，已知参考帧和噪声目标的注意力角色不同；插帧与 I2V 的约束/指标分记，最大分辨率不证明任何时延。

### [非配对输出下的有害响应抑制](https://arxiv.org/html/2410.20298v1)

[原榜 New #295](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item295)。v1 §§4、5.4–5.6 只核防御目标：预先分开的两类响应建约束，由评分器给可比条件而非逐例偏好；消融才支持新的目标，作者的自动评分、良性生成质量与基准各自限界。不从中推出线上安全保证。

### [WindTunnel 的语料社群抽样](https://arxiv.org/html/2410.20301v1)

[原榜 New #298](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item298)。v1 实验将来源社群的预算与文档语义分布分开控制，和统一随机抽样在相同配额比较。采集所得社群是代理、去重/许可另验，系统增量是来源覆盖可追踪而非扩大文本抓取。

### [语言模型后接晚融合语音生成](https://arxiv.org/html/2410.20336v1)

[原榜 New #321](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item321)。v1 方法和语音实验保留基础 LLM 的文本语义预测，并用独立语音模块接收模型状态，分离声学建模与保持原语言能力的目标。MOS、延迟和文本准确度是不同测量，不能把接口发布当运行生产质保。

### [历史表示约束测试时 prompt 更新](https://arxiv.org/html/2410.20346v1)

[原榜 New #325](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item325)。v1 §3.2 和 §§4.3–4.5 使用历史测试表示作为当前更新参考；对照一次即弃的自适应、不同样本历史以及误引导。收益受历史流中置信度和分布稳定性制约，部署不能默认为跨流混用。

### [把少量交互轨迹作为动力学条件](https://arxiv.org/html/2410.20357v1)

[原榜 New #334](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item334)。v1 方法及实物识别实验用状态—控制对作前缀改变同一预测器的动力学推断，区分参数辨识与控制器验证。作者的有限系统与参考动作范围是证据，对未施加的干预不能直接保证。

### [长舞蹈局部生成服从跨段节拍](https://arxiv.org/html/2410.20389v1)

[原榜 New #348](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item348)。v1 I、III-B、IV-D 与早 CVPR Lodge 同族；只计以 VQ-VAE+GPT 替代早期全局扩散、由固定数量关键动作换可变数量原语及与局部并行 diffusion 的新对照，保节拍、接触与风格评估各有范围。

### [ThunderKittens 的正式内核比较与异步分工](https://arxiv.org/html/2410.20399v1)

[原榜 New #352](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item352)。5 月作者已经公开 tile DSL 和早期 FA 实作，[同期作者回顾](https://hazyresearch.stanford.edu/blog/2024-10-29-tk2)也明列新旧。v1 §§3.1–3.3、4.1–4.2 本日只计新的系统证据：warp tile、块异步 staging 和 grid 调度对应不同瓶颈，实测比较新注意力及多类型 kernel。实测形状、GPU 与 kernel 类型不同，不据简短代码或饱和率承诺生产吞吐。

### [水印强度与猜测验收效率的约束](https://arxiv.org/html/2410.20418v1)

[原榜 New #359](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item359)。v1 §§2–4 比较给定 reweight 族的随机输出约束、保有水印的检测效果和猜测验收概率。不可同时保持的结论由该数学族和耦合假设限界；只存防护设计条件及正常文本效率，未根据论文扩展到对水印的操作性绕过。 只记录数学折中与防护方法的输出约束。未获得跨配置等价输出和第三方正常质量验证。

### [AutoKaggle 用测试分开合成步骤与评分](https://arxiv.org/html/2410.20424v1)

[原榜 New #362](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item362)。v1 §§3.1–3.3、4.2–4.4 在正常数据科学台架分阶段编写、用强类型输入工具和单元检查决定是否进入后续步骤；单元检查、提交成功、比赛分数分开。限论文作者评测与已有数据，公开 arXiv 10-29；机构目录 10-27 及 Next-day 项目变动各有独立日期角色。

### [GrounDiT 局部条件与全局上下文](https://arxiv.org/html/2410.20474v1)

[原榜 New #380](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item380)。v1 §§5.1–5.3、6.1–6.3 先全局步骤建立语义，再以独立局部 patch 引导实体范围并与全局路共享条件；读区域定位和文字一致两个指标。局部改动不能修复任意冲突、模型和步数另有开销。

### [多模态 ICL 的检索、顺序和提示分别验证](https://arxiv.org/html/2410.20482v1)

[原榜 New #383](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item383)。v1 §§3.1–3.3、5.1–5.3 分别评估文本/图像/多模态示例相似度、排列和提示构造；最佳策略在模型、任务类型间不固定。控示例数与检索量及图文来源，不能只凭一个合并得分预设全域处理。

### [FIRP 用未来中间表示构造草稿](https://arxiv.org/html/2410.20488v1)

[原榜 New #388](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item388)。v1 §§3.2–3.4、4.2–4.3 中间层提前预测未来位置的 hidden，由模型上部共享路径作词分布，目标前向再验接受；收益受预测层与跨度、拒绝成本制约。仅用原文相同解码条件对照，不据此断任何采样实现精确。 [Ch48 的草稿产生与验证分工](../../../../books/part-05-inference-system/48-speculative-decoding.md#draft-capacity-可以借用-target-feature但不能借走-commit-authority)承接目标验证和草稿可信边界。此处保隐藏层展开的实验变体，未形成已支持的常规运行边界。

### [ARLON 时序信号引导长视频 DiT](https://arxiv.org/html/2410.20502v1)

[原榜 New #394](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item394)。v1 §§2.1–2.3、4.3 分开自回归低复杂度语义进度和视频 diffusion 的噪声去除，motion semantic injection消融控制跨帧动作。长输出案例和帧一致性不起自动推论到可长期预测的物理世界。

### [CodeRosetta 用结构信号比较良性翻译](https://arxiv.org/html/2410.20527v1)

[原榜 New #406](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item406)。v1 §§3.1–3.5 和 §§5.1–5.2 用 AST 类别、无配对的重构和回译分工，在正常并行程序比较可编译、算得对、实测速度；无监督不排除训练文本及可选合成对。只讨论可信台架的语义与编译测量。

### [困难推理的监督源与错误强度](https://arxiv.org/html/2410.20533v1)

[原榜 New #407](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item407)。v1 §§3.2–4.4、5–6 调整相近结果错误率后，区分全题、子题和监督的难度/质量，单步简单样本有效不保证复杂题可组合迁移。保各数据合成轴与后续推理预算，不能概括所有难题由同一配方解决。

### [TabDiff 按字段类型学习带条件噪声](https://arxiv.org/html/2410.20626v1)

[原榜 New #451](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item451)。v1 §§2.2–2.5、4.2–4.4 联合处理连续、类别字段，分别校准可学习的噪声时程和后向采样；数据保真、下游指标及作者隐私代理互不等价。取样分布覆盖或正式隐私保证需要额外验收。

### [NeuZip 在训练层边界保存压缩权重](https://arxiv.org/html/2410.20650v1)

[原榜 New #465](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item465)。v1 §§2.1–2.3、3.1–3.4、Fig.2 与 App.B 区分训练无损指数编码和推理额外截尾：训练在层的计算/更新时恢复工作权重，写回后重新编码；常驻量与工作暂存峰值分账。§3.1/Table 1 的 Llama-3 8B 训练峰值是 vanilla 30.97 GiB、LOMO 19.47 GiB、LOMO 加 NeuZip 15.25 GiB。在 WikiText-2、序长 1024、同随机初始化、SGD 和 activation checkpointing 的一轮实验中比较，不能将 vanilla 到 15.25 GiB 的全差归给权重编码。NeuZip 增量同时伴随每秒迭代由 0.78 到 0.45；Adam 状态和端到端训练期另验。 唯一 owner 为 [Ch54 的逻辑表示与实际驻留](../../../../books/part-05-inference-system/54-gpu-memory.md#先分清逻辑表示与真正驻留的对象)。按层解码、更新、重编码补了训练权重跨阶段的容量约束。推理低精度仍由 Ch49 承接，不复制推理分支。

### [SubgraphRAG 将可扩展子图检索同推理解耦](https://arxiv.org/html/2410.20724v1)

[原榜 New #497](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item497)。v1 §§3.1–3.2、4.1–4.2 先低成本评分相关三元组形成子图，再让模型依此推理，比较 retrieval recall 和最终 KGQA；多召回的事实可能提高输入开销或误导，不能把回答准确率解释成闭环检索覆盖。

### [Faster WIND 改变迭代偏好蒸馏的更新量](https://arxiv.org/html/2410.20727v1)

[原榜 New #498](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item498)。v1 §§3–4 区分最大化标量奖励、直接胜率博弈和对应迭代 BoN 蒸馏，给精确更新的末次收敛及带采样条件的算法。§5 bandit 和有限 LLM 上的排序只支持已列对手/偏好数据，理论速率依赖训练和设置假设。

### [Matryoshka 训练外置控制器引导固定 LLM](https://arxiv.org/html/2410.20749v1)

[原榜 New #509](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item509)。v1 §§3.1–3.3 单独训练可访问参数的外置模型，固定被引导的黑盒模型并借任务反馈更新；§§4.2–4.4 的任务可比性依赖黑盒版本、调用预算及能观测的反馈。ALFWorld 为模拟，不把引导成功当真实副作用许可。

### [Plan×RAG 分解查询成带依赖关系的任务](https://arxiv.org/html/2410.20753v1)

[原榜 New #512](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item512)。v1 §§3.1–3.3 先出依赖 DAG，再由专家检索并执行依赖已满足的子任务；§4.2 分离拓扑与检索的作用。计划遗漏证据与前节点错误会向下游传播，需保聚合和检索开销，并行只限无依赖分支。

### [MrT5 在字节模型内部学习何时删 token](https://arxiv.org/html/2410.20771v1)

[原榜 New #518](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item518)。v1 §§3.1–3.2、5–6 所有输入先沿用字节粒度，在 encoder 的指定位置用训练时的软删除门控、推理时的硬删除缩短后续计算。删除率、任务准确度、字节语言/形态分组分开验，不能用平均压缩代替质量。

### [EMBER 区分答对与措辞确定性](https://arxiv.org/html/2410.20774v1)

[原榜 New #521](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item521)。v1 §§3.1–3.4、4.2 用不同 epistemic markers 改写保持原答案/指令，分别看 QA 和指令遵循 judge。弱化措辞改分只适用于该配对与模型，含语用变化的回答不能默认同义，更不能据此重排全域人工偏好。 [Ch66 的评分测量边界](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的误差会传入总体比例和下游统计)已经区分 judge score 与真实任务信号；措辞实验保在报告，避免把偏差当混合评测的一般权重。

### [语义蕴含图评估长答案各断言不确定性](https://arxiv.org/html/2410.20783v1)

[原榜 New #526](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item526)。v1 §§4.1–4.2 把采样回答拆成断言，以语义蕴含关系构图，不确定性不由整篇 token 概率直接给出；§6 分比较断言识别和不确定感知解码。图的连边依赖外部语义判别，增加采样/评估成本。

### [改写语料对内容质量和语言的影响](https://arxiv.org/html/2410.20796v1)

[原榜 New #534](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item534)。v1 §§3.1–3.2、4.1–4.5 对自然文本和不同语言、语料质量、改写模型的分组做训练对照；若下游仅部分改善，不能归于提升所有原知识。改写模型带入的分布、总量和采样暴露需独立记录。

### [NewTerm 滚动新术语评测](https://arxiv.org/html/2410.20814v1)

[原榜 New #543](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item543)。v1 §§3.2–3.5、4.3 按收录年份和术语类别建对照，并把基础模型截止时间与任务设计分开。年度标记只能帮助检查新旧知识、无法确定原训练语料真未混入，也不能外推到全域事实更新。

### [相同来源倾向在 judge 与检索生成不同](https://arxiv.org/html/2410.20833v1)

[原榜 New #554](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item554)。v1 §§3.2–4.2 在编排相关度的相同来源文档后分别做 pointwise rerank 与生成，比较同源偏置是否仍可观测。作者的模型/相关性定义不能推出取消来源鉴别，生成时的引用与回答覆盖另验。

### [弱监督奖励把投票依赖与阈值分开](https://arxiv.org/html/2410.20869v1)

[原榜 New #566](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item566)。v1 §§3.3–3.7 用若干启发函数标偏好，由 label model 汇总并以置信阈值取数据；§§4.1–4.4 的覆盖、排序吻合和生成质量不是同一个量。多个函数共享同一偏置时，多票不能当真实标注。

### [FACTS 用可组合的状态因子表示变化](https://arxiv.org/html/2410.20922v1)

[原榜 New #590](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item590)。v1 §§3.1–3.2、4.1–4.3 将状态从单体表示拆为因子并考查交互，分别在多变量预测和对象世界建模做消融；分解能够学习与其理论条件有关，不能拿隐表示解释真实独立因果。

### [张量化注意力把长跳连接拆成多跳](https://arxiv.org/html/2410.20926v1)

[原榜 New #591](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item591)。v1 §§3.1–3.3 将输入重排成张量后按不同轴走 attention，满足结构条件的依赖表述可写 Kronecker；原 dense attention 任意矩阵并无该约束。§4 适配与外推要按原精度/吞吐对照，布局代价和近似误差另计。

### [VLMimic 用层级动作约束表达演示](https://arxiv.org/html/2410.20927v1)

[原榜 New #592](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item592)。v1 §§3.1–3.3 通过人类视频抽取对象交互，再把高低层动作约束分开，迭代比较纠偏；§§4.1–4.4 分模拟和实体操作。真实台架的有限物体、运动和进程不足以授权未知操作。

### [实体缺失对注意力重叠的反证](https://arxiv.org/html/2410.20972v1)

[原榜 New #614](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item614)。v1 §§4.1–4.4 对相同实体比较注意力幅度、扩散和互相重叠，减轻重叠时该样本范围实体缺失下降。作者章节的根因措辞只支持其基线/替换与固定提示集合，生成模型的一般因果未确定。

### [FACT 在多事实测试中逐轮重写上下文](https://arxiv.org/html/2410.21012v1)

[原榜 New #629](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item629)。v1 §§2–3.1、4.2–4.3 将一次性提取与迭代保留已发现事实比较，多事实提取收益与一般 QA 结果分开。上下文模型可能在重写时丢失或自生事实，需保原证据关联和反例，不能把提取率当普遍回答质量。

### [扩散语言模型沿时间自蒸馏少步解码](https://arxiv.org/html/2410.21035v1)

[原榜 New #638](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item638)。v1 §3.1、§§4.1–4.4 跨时间匹配教师输出，学生以较少扩散步同时更新多个位置；同设计 ablation、860M 扩展和无缓存作者解码对照分别成立。相对自回归速度依赖序长、缓存、批量与质量目标，不能套给所有硬件。

### [FusedInf 把边缘函数切换的装载与图复用分开](https://arxiv.org/html/2410.21120v1)

[原榜 New #674](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item674)。v1 系统和实验依靠在给定模型组中构成可复用 DAG，评估按需驻留/卸载时的计算和内存好处；不同模型相容层、共享容量、图构造及更换代价都有限。隔离的无关模型或迭代发布不能默认融合。

### [HoPE 区分位置无关项和旋转项](https://arxiv.org/html/2410.21216v1)

[原榜 New #714](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item714)。v1 §§4.1–4.2、5.1–5.2、6 将长距注意力 U 形观察与位置表达的改变分开，替换某些旋转分量保位置无关信息。观测相关不是一种全域位置规律；任务长度与训练外推的质量须单独验证。

### [仅在生成部分位置提高采样多样性](https://arxiv.org/html/2410.21236v1)

[原榜 New #724](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item724)。v1 §§3.1–3.2 分离开头高随机性和后续常规采样，衡量同预算正确候选与候选重复；有终局验证的数学/正常代码实验才可评质量。热起步响应更散不能推广通用单次采样或无验证质量。

### [LongReward 长输入的四项响应证据](https://arxiv.org/html/2410.21252v1)

[原榜 New #730](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item730)。v1 §§3.2–3.3 将帮助性、逻辑、忠实性、完整性分项打分再用于离线 DPO；§§4.4–4.7 拆长短输入与人工偏好一致性。评分模型、上下文预算与标注独立性均影响结论。早期语料/模型工件已在[10-23 日报](../23/README.md)分角色记录，本日只记演算与评测证据。 [Ch34 的偏好数据与 DPO](../../../../books/part-04-training-system/34-dpo.md#数据质量不仅是过滤低分回答)区分奖励/偏好数据和效果评估；四项模板的正向验证属特定评审系统，不导出新通用训练链。

### [OneDP 把扩散策略蒸成一步的运动生成](https://arxiv.org/html/2410.21257v1)

[原榜 New #733](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item733)。v1 §§2.2–2.3、3.1–3.2 比较逐步去噪老师与一步动作学生，在扩散链上对齐原策略分布，并报告模拟和实体操作。控制频率、任务成功及原训练/追加计算分账；局部任务成绩不能授权其它实物动作。

### [AutoBench-V 将合成题目与题目验收分开](https://arxiv.org/html/2410.21259v1)

[原榜 New #734](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item734)。v1 §§3.1–3.4、4.2–4.6 使用指定能力生成视觉任务，题图先经历检验，再对答案/模型排位，另做人验与位置偏差。由同类模型自验仍可能有相关盲区，不能拿排名当普遍能力真值。

### [BLAST 让块共享基同时保各块系数](https://arxiv.org/html/2410.21262v1)

[原榜 New #736](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item736)。v1 §§2–3.2、4.1–4.2 用小块结构分离行/列共享基与块系数；从零训练和直接分解后再训练是两种部署身份。作者的 FLOPs/质量与固定实现的运行成绩各自成立，不能从参数量得出普遍尾延迟。

### [EoRA 按输入协方差补偿压缩误差](https://arxiv.org/html/2410.21271v1)

[原榜 New #743](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item743)。v1 §3、§§4.2–4.5 用输入激活的特征空间权重选择残差低秩近似，比较朴素 SVD、补偿秩及量化后的成本。训练免梯度仍需要校准样本；不把所选样本权重、无需再训练和任意场景无损视为等价。

### [简单算术电路的局部启发式组合](https://arxiv.org/html/2410.21272v1)

[原榜 New #744](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item744)。v1 §§2.1–4.3、§5 先用消融查找贡献电路，再把 MLP 中单个神经元按可复核算术触发归类，照任务/训练点检查反例。有限运算与模型上能解释大部分结果，只削弱通用算法推断，不等于证明全模型全算术同一机制。

### [DiT 与 UNet 的局部性偏置比较](https://arxiv.org/html/2410.21273v1)

[原榜 New #745](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item745)。v1 §§2.1–2.3、3.1–3.3 用固定预算的 DiT、UNet 和不同局部窗口实验对照，谐波结构表述仅在研究设定成立；改局部窗口和位置虽能改善部分外推，不推出各尺度/条件模型共享该结论。

### [SAE 语义几何分三个尺度验证](https://arxiv.org/html/2410.19750v1)

[原榜 Cross #755](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item755)。v1 §§3–5 以字词关系四元组、激活共现簇与整体点云形状分开验证，含 LDA 投影、对比亲和度和特征频率的混淆。Gemma 2 / SAE 中的解码器向量几何不能直接推为可交换机制或跨模型稳定语义。

### [GAN 的数据缩放与加噪不是同一正则](https://arxiv.org/html/2410.20780v1)

[原榜 Cross #833](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item833)。v1 §§3.1–4.2、5.1–5.2 分开选择数据缩放、加噪与生成器训练方式，检查图像精度/召回和梯度一致性；证明依赖理想判别器及正则模型，CIFAR 等不能外推到所有生成分布。

### [扩散目标学习增加顺逆轨迹的对照](https://arxiv.org/html/2310.02505v3)

[原榜 Replacement #916](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item916)。[前一精确版](https://arxiv.org/html/2310.02505v2) → `2310.02505v3`。v2 已有目标条件的扩散策略、轨迹拼接和模拟 benchmark；v3 §5.2、App.G/Table 5 新把从初态向前生成或拼接的 MB/TS，与从目标向后构造的 Merlin-P/NP 对照；同一模型的部分差额才有解释力。App.H/Tables 6–7 的 GCSL 辅助资料从前版同实验移位。步长、训练分布和目标集决定结论，不把生成可达轨迹当真实控制保证。

### [体积保持 Transformer 明确有效结构和开销](https://arxiv.org/html/2312.11166v3)

[原榜 Replacement #949](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item949)。[前一精确版](https://arxiv.org/html/2312.11166v2) → `2312.11166v3`。v2 已有保体积结构与时间序列案例；v3 §§1、3.1–3.2、Fig.3 与实验的重述把保体积层和无散度动力学及降阶在线路径绑定，另加刚体积分的一组 CPU 时间对照，VPT 比该表的普通 Transformer 慢，与较小轨迹误差分开。只沿新可复核的结构适用条件，外部场及数值误差下不能从形式守恒推出精确模拟或加速。

### [推理扰动新增已知原题的对照](https://arxiv.org/html/2401.09395v5)

[原榜 Replacement #959](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item959)。[前一精确版](https://arxiv.org/html/2401.09395v4) → `2401.09395v5`。v4 已有 GSMore 与 HumanEval-Core 扰动体系；v5 §5 与 Tables 4–6 把改题后正确率、模型知道原题答案、逻辑结构变化和自动判分分别展示。原题提供减少一类错误并不普适，少量种子问题和 GPT-4o 评审的代理性质保留。

### [KVQuant 增加跨标定域质量对照](https://arxiv.org/html/2401.18079v5)

[原榜 Replacement #965](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item965)。[前一精确版](https://arxiv.org/html/2401.18079v4) → `2401.18079v5`。v4 已有 Llama-3/Mistral、预 RoPE 量化、回收和内核计时，不能从表号迁移重数；v5 App.Q/Table 21 的 Wikitext-2/C4 校准/测量交叉格新增，有限固定规模下 PPL 相近。它既非任意域的校准证明，也非 10M 请求质量、单项 kernel 计时或容量 SLA。

### [L4Q 给低比特路径的初始化与暖启反证](https://arxiv.org/html/2402.04902v4)

[原榜 Replacement #970](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item970)。[前一精确版](https://arxiv.org/html/2402.04902v3) → `2402.04902v4`。v3 已有联合训练和部署合并；v4 §§3.1–3.4、Fig.3、Tables 2–5 补拆初始裁剪/量化误差、暖启消融，并分别记带 16-bit adapter 与真正低比特推理的模型。新证据随位宽、模型和训练步数变化，不能拿 MMLU 外推通用服务速度。

### [长答置信校准增加任务和参考文档控制](https://arxiv.org/html/2402.06544v2)

[原榜 Replacement #973](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item973)。[前一精确版](https://arxiv.org/html/2402.06544v1) → `2402.06544v2`。v1 已有按等级的正确性分布和 CSE/PSC；v2 §4、App.D.2、E.2/Tables 4–5 补比较人工、模型评分与任务指标并对随机文档、oracle 文档分层。带真实 oracle 的校准不能用作普通线上测量，分布估计仍依赖评审和任务。

### [StreamingDialogue 补不再训练与长序列驻留对照](https://arxiv.org/html/2403.08312v2)

[原榜 Replacement #995](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item995)。[前一精确版](https://arxiv.org/html/2403.08312v1) → `2403.08312v2`。v1 已有短长记忆的连续对话学习和人评；v2 Tables 2–3、Figs.4–5 增加取消一项学习策略、不继续训练几个骨干、不同话轮数下 token 时延及净可变空间对照。不同曲线不能混成全额显存，MSC 与 A100 的话轮/长度适用范围严格独立。

### [CATS 扩展稀疏门限的质量资源对照](https://arxiv.org/html/2404.08763v3)

[原榜 Replacement #1017](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item1017)。[前一精确版](https://arxiv.org/html/2404.08763v2) → `2404.08763v3`。v2 已有激活门限与自定义 kernel；v3 §§5.1–5.3、Tables 1、3、5 补新 sparsity 档、生成困惑度和 13B checkpoint 的零样本比较。阈值误差随层/数据变化，只有原形状和硬件验证了墙钟，不能把激活非零数换算为所有负载吞吐。

### [逆向知识应用补嵌入维度和显式上下文的反证](https://arxiv.org/html/2405.04669v2)

[原榜 Replacement #1034](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item1034)。[前一精确版](https://arxiv.org/html/2405.04669v1) → `2405.04669v2`。v1 §§3–4 与附录已给双线性和单层模型的逆向损失边界。v2 App.E.2.1–E.2.3/Figs.10–12 新给小嵌入维数、近正交诊断和显式给正向事实作上下文的合成对照。后者比较规定的七 token 任务及末 token 损失，不能归为模型参数已写入逆向关系或普遍不再失败。

### [4-bit Shampoo 补调度与起始维度的对照](https://arxiv.org/html/2405.18144v2)

[原榜 Replacement #1080](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item1080)。[前一精确版](https://arxiv.org/html/2405.18144v1) → `2405.18144v2`。v1 已有预条件器量化；v2 App.D、G–H、Tables 6–9 扩增对对角/非对角误差和不同训练日程/优化器的对照。正交修正的收益按位宽分别，模型峰值和训练步时间仍会受临时分解和运算影响。

### [ME-Switch 分开路由与共享基础权重的压缩差值](https://arxiv.org/html/2406.09041v2)

[原榜 Replacement #1120](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item1120)。[前一精确版](https://arxiv.org/html/2406.09041v1) → `2406.09041v2`。v1 已有模型级专家路由及稀疏高精度保留；v2 §4.3、Fig.4、App.B–C 新固定基座比较精度分配、保留通道数、低秩差值与多量化路径。路由质量、差值大小和实际切换载入延迟并不共变；原代码任务测量不能解释任意 adapter 路径。

### [GraphPipe 新增并行机会和较大微批的消融](https://arxiv.org/html/2406.17145v2)

[原榜 Replacement #1144](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item1144)。[前一精确版](https://arxiv.org/html/2406.17145v1) → `2406.17145v2`。v1 已有非链状依赖和调度；v2 §7.4/Fig.9 切分同微批并行与显存减少允许加微批的两个收益，App.A.1 给按阶段在途量。形状及图上可独立分支均是必要条件，不能从新图调度替换集群配置或直接估 SLO。

### [不均匀层精度补相同预算的比较](https://arxiv.org/html/2406.17415v3)

[原榜 Replacement #1146](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item1146)。[前一精确版](https://arxiv.org/html/2406.17415v2) → `2406.17415v3`。v2 已有层重要度和 Quanto/GPT-Q；v3 §3.2、Table 4 增加同平均 bit/内存下的 SpQR 组合比较，另附若干任务。混合布局下实际元数据、核支持、层间量化误差各算，按排序选层不能仅由总 bit 保证结果。

### [缩放拟合补验证点和超参最优假设](https://arxiv.org/html/2406.19146v3)

[原榜 Replacement #1150](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item1150)。[前一精确版](https://arxiv.org/html/2406.19146v2) → `2406.19146v3`。v2 已有算力口径、warmup、不同 β2/批量的主解释；v3 §§3.5、4.2 及 App.G.4–G.5 加入离散超参有限 sweep 的最优误差补验和 901M 的验证点，拟合只测预训练 loss，不能直接拿幂次作下游能力或超出计算网格的保证。

### [多候选早停补小草稿与非贪心收益反证](https://arxiv.org/html/2409.10644v2)

[原榜 Replacement #1233](https://web.archive.org/web/20241029151231id_/https://arxiv.org/list/cs/new#item1233)。[前一精确版](https://arxiv.org/html/2409.10644v1) → `2409.10644v2`。v1 已有目标初始化和带决策器的早停；v2 T1–2/Figs.3–5 分开 MT-Bench 输出质量、0.7 温度下 Llama-68M 接受率、静态和动态树的墙钟。大接受率不能推产品 SLO 或外部采样分布正确；不重复 9 月旧机制。 [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#draft-capacity-可以借用-target-feature但不能借走-commit-authority) 已承载接受、拒绝和验证预算。v2 的固定用户分布、模型组合与采样温度仅增原实验适用范围。


### [Stable Diffusion 3.5 Medium 的可用模型分支](https://github.com/Stability-AI/sd3.5/commit/64131bb6216723e26f124e8aae6f11212a487367)

公开主分支 13:58:14Z 确认原 `mmditx.py` 和 `sd3_infer.py`：特定 Medium checkpoint 的第二组图像注意力与模型尺寸推导绑定。随后 [#11 差分](https://github.com/Stability-AI/sd3.5/pull/11/files) 只在启用的步区间额外跑跳过所选层的变体，以正常条件结果与该分支之差给 guidance，仍有额外模型调用。与前日族的 Large/Turbo 取样/参数及 8B 安全 guard 分开。原发布静态码未验证权重可下载及 wall-clock；专属历史入口 401 后停止。

### [GLM-4 聊天示例切换到 Transformers 原生加载](https://github.com/zai-org/GLM-4/commit/94776fb8415ebccd6d7d4fba24cff240c061700f)

同窗三个主支公共事件。第一版 CLI 采用新的模型类与结构化 chat-template 输入；最终 CLI 和 batch 均走 `AutoModelForCausalLM`，以兼容的 `-hf` 配置无需原 remote-code 开关，但 CLI head 示范仍硬编码本机路径，vLLM 示例另有 tokenizer 类型/写法差异，不能以这一个 diff 保所有入口可跑。无新权重或架构角色，限静态接口变更。

### [GitHub Models 预览固定对照的参数身份](https://github.blog/changelog/2024-10-29-github-models-is-now-available-in-public-preview/)

官方 14:00:47Z 文附 same-prompt 并排比较与预设消息、参数保存，分试玩和使用服务凭证两入口。实验配置可重用但底层模型版本、工具支持、参数处理、API 配额及数据角色仍需各自锁定。同日预览无法验证兼容或实际吞吐。

### [Copilot VS Code 0.22 的可审范围与应用边界](https://github.blog/changelog/2024-10-29-multi-file-editing-code-review-custom-instructions-and-more-for-github-copilot-in-vs-code-october-release-v0-22/)

官方 14:00:05Z 版本文将显式 working set、多文件拟议改动、逐文件接受和代码审阅的选择区/未提交更改分开；后者深层审阅为候补预览。候选选择文件步骤或审阅界面不等同已验证权限隔离、实际合并或全面自动修复。

### [GLM-4-Voice #46：将 INT4 设为显式选项](https://github.com/zai-org/GLM-4-Voice/pull/46)

[原始 GitHub 公共事件](https://data.gharchive.org/2024-10-28-16.json.gz) 43277230343 在 10-28T16:01:37Z 打开 #46，绑定 [053118d](https://github.com/zai-org/GLM-4-Voice/commit/053118d4f45d311a4f2a0f5408a2783736002592.patch)。同一个小时 dev 随后发生 43277508723，属于公开提案和分支活动。本窗只取这一身份及原 patch。CLI 的 `--dtype` 默认标签为 `bfloat16`，仅传 `int4` 才构造 NF4 配置。其他值传给加载器的是空量化配置，补丁未显式设定 `torch_dtype`。新增 `--device` 影响输入所送设备，模型仍固定映射到 GPU 0。`--model-path` 同时改成 `--model_path`。对比[前窗已经回滚的强制 NF4](../29/README.md)，可选行为已在精确代码中分出，GPU 设备落点及多卡、其他位宽和迁移兼容仍要单独验证。未运行模型或检查目标分支在窗口内的受支持发行。只记提案过程，不给量化效果与部署保证。

## 5. 缺口与下一步

- [原榜版本与具名排除](../_sources/daily-20241030/PAPER_NOTES.md)保留了旧版重排、合并／撤回、跨日及主题错误命中的处置。本日 5 份原榜回放均按站内日期阅读；登记、提交页和作者更新日期不可替换内页。
- MarDini 作者站同期文档带 10-23 写作日期，尚缺可证当天公开的外部时钟，只认 10-29 arXiv 技术稿。AutoKaggle 同族的 10-27 目录日与 10-30 项目角色分别记录，未当作 10-29 工件。ThunderKittens 的 5 月公开原设计不重复计；10-29 作者自己比较新旧，原榜技术稿只新增确证差额。[时序旁证](../_sources/daily-20241030/SOURCE_EVIDENCE.md)
- Cross #801 `2410.20250` 可证 arXiv v1 本日公告，但具名同题 [早论坛条目](https://openreview.net/forum?id=eOE2g28eX9)落真实浏览器验证，已停止。不能比较早稿的风险 CDF／跨网络测量内容，隔离本日差额，不评分。仅获授权早稿或验证恢复时重开。
- New #40 `2410.19798v1` 属 10-29 arXiv 公告。2023 CNNA 有同作者、同题会议原记录，2024 ISCAS 有同作者早期变体。早论文未取得可读正文，不能确认今次 CellNN/M-CellNN 模拟及 Table I 的独立差额。取到获授权的同期原件后，只对该实验和模型条件重开，见论文侧记。
- 历史机构入口覆盖见表。目标窗口内的精确原件、同时期存档或有标识的作者目录恢复后，只重开相应项目。混元全源、已知 Google OpenReview/验证身份、SD3.5 Medium HF 历史 401 和前窗量化权重停点，须按用户放行或恢复获授权原件；本节终态保留项不用于正面证据、Books 或无遗漏断言。只在上述原始材料到达或获授权条件恢复时定点重开。
- 表外的 [Copilot 模型选择公告](https://github.blog/news-insights/product-news/bringing-developer-choice-to-copilot/)官方时钟 UTC 10-29 16:08:30 是北京时间 10-30，本日报不合并；已交 10-31 报告。Apple M4 mini 窄处置是硬件规格/产品线，缺对本项目模型运行结构或可比工作负载的机制增量，无须为产品宣传追日期。OpenAI 当日客户案例只保应用角色。

## 6. 复核

复核者：`/root/weekly_projects`（整日报告及原始证据），`/root`（首批准入与排除样本校准、Ch54 写前和实际写后）。

结论：通过

独立重解析 5 份原始榜单：前榜是星期一，4 份周二捕获的 1,422 个位置与分类一致。逐项复核报告的 64 New、2 Cross、15 项重要修订及 4 项机构／工程事件，分别对照 v1 方法和适用条件、相邻修订、公开事件时钟和 Books 现文。分层核前期同核、撤回、实验纠错与主题排除。样本及终态保留见 §5 与旁证，普通排除没有重复全文。复核修正 NeuZip 峰值和变化归因、扩散轨迹新旧表、逆向关系实证，核 TreeBoN 两个评分器已在前版且数值无差额，降为同核记录。连续时间去噪的早期同题原件需要可访问的同期版本才能判断真实差额。Ch54 现文与写前只差单段及标记，原暂存对象核同。

Ch54 实写前，复核者 `/root` 对照 [原 §2.2 与 App.B](https://arxiv.org/html/2410.20650v1#S2.SS2)、现有按阶段物化问题和相邻表示，批准最小一段。写后 `/root` 独立对比了实际段落、源标记和两侧原文，确认原稿 `058408c60255d01f348e2fbe11d22fd8b3af01b57046b7710659bbcdefa3e830` 变为 `919a5deb99989649acdc5a2125fef43703abb7afdbbb9bdcc84e3687f5f7c8f6`，现有 staged blob `a9db98d3bbf476a0d082ae65ba53090ae77e9291` 未改变。核实解码权重、训练步骤和暂存范围，无全运行逐位相同推断，写后通过。

V3、3 份 Markdown、21 个本地链接及锚点、254 项仓库测试和 42 项窗口测试通过。工作树、Git 索引及当日新报告路径空白检查通过。

后到 #46 由 `/root` 补录，`/root/weekly_projects` 独立重新抓取并解析该小时 260,538 条原始事件，压缩档案哈希与旁证一致。核定北京时间 10-29 00:01:37 的公开提案以 `main` 为目标，打开事件未合入。00:08:55 的公开推送属于 `dev`。对读精确 `053118d` 补丁和前日强制 NF4 的撤销范围，核同显式 NF4、CLI 参数、固定模型设备和输入设备的边界。本轮只加一项仅报告的重要修订，沿用既有 85 项和 Ch54 的复核。重跑 V3、22 条本地链接及锚点、工作树与索引和新路径空白检查通过。
