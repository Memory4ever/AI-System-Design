# Daily Research — 2024-06-15

**规范：** V3
**窗口：** 2024-06-14 ～ 2024-06-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:25:43+08:00

## 1. 结论

- MLKV 在同一模型的读层数之外，可分别选择实际生产 KV 的层数和每个生产层的 KV heads。Pythia 同总 heads 的质量对照不能由仅计缓存大小替代。Ch45 已实际补入这条选择边界并通过独立读回。
- 当日训练/执行机制按同一台架的反侧记录。Lynx 把显存就绪与通信空档放进重算调度，DiTFastAttn 则把三个复用轴分别校准。Depth Anything V2 使用合成真标签和真实伪标签承担不同阶段。OpenVLA 的资源、动作离散化以及换台架适配各有实际受测范围。
- 托管 DeepSeek alias 和后到权重稿的时间分别保留；Qianfan `.16` 公开包实际更换默认模型并扩充客户控制面。Nemotron-4 340B Base/Reward 具有当日 NGC 工件时间，生成与打分角色另见一方实验。
- 原榜 440 New、60 Cross、285 Replacement，共 785 个身份；主题筛选后保 71 个唯一候选家族，22 深入、49 标准。实际为 64 个 New、1 个 Cross、3 个 Replacement 与 3 项工程/机构，5 项重要修订或后到证据不重复评分。Books 整合 1 处，确认已有覆盖 1 处，其余仅报告。整日独立复核通过，保留原件范围见第 5 节。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) · [当时 News 17:57:34Z 原页](https://web.archive.org/web/20240613175734id_/https://openai.com/news/) · [API](https://developers.openai.com/api/docs/changelog) · [Python](https://pypi.org/pypi/openai/json)。 | 受阻 | 同日可见 News 版块及 16:22Z RSC 片段内未见新的技术角色；董事任命 06-13 14:00Z 又不在窗。SDK 1.34.0→1.35.0 夹住目标窗。缺历史 Research 当日切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) · [06-15 新闻当时目录](https://web.archive.org/web/20240615035045id_/https://www.anthropic.com/news) · [作者 roundtable](https://www.youtube.com/watch?v=sQar5NNGbw4) 与[配套工程文章](https://www.anthropic.com/research/engineering-challenges-interpretability) · [版本](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 影片发布 `06-13T16:06:20Z` 在本窗，所见章节不足独立确认技术细节，官方字幕返回空正文，原始完整跨时区文章日期未确证。SDK 0.28.1 的首次上传 06-14T18:07Z 已在后窗。 |
| SRC-GOOGLE-AI | [DeepMind publications p4](https://deepmind.google/research/publications/page/4/) · [Blog p9](https://deepmind.google/blog/page/9/) · [Google 2024 Research](https://research.google/pubs/?category=2024) · [六月博客](https://research.google/blog/2024/06/) · [Gemini](https://ai.google.dev/gemini-api/docs/changelog) 与 [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | 只收在 CS 当时原榜找到的具名原稿和可见接口范围，SDK 0.7.0 首包在后日；缺同期完整目录，明确停止的材料无访问。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) · [2024-06-14 原回放](https://web.archive.org/web/20240614081616id_/https://ai.meta.com/blog/) · [六月工程存档](https://engineering.fb.com/2024/06/)和限定的 Llama 主线。 | 受阻 | 当时 Blog 视窗和工程最新进展的相邻日期可见。Llama3 与 Cookbook 固定主线均无窗内对象，FAIR 原完整研究切片未获。 |
| SRC-QWEN | [官方 Blog p7](https://qwenlm.github.io/page/7/)→[p8](https://qwenlm.github.io/page/8/)，Qwen1.5 和 Qwen-VL 主线在指定 UTC 范围。 | 已检查 | 原配额恢复。Qwen3 同一仓库 ID 旧主线 PR #557/TGI 实差仅运维文档澄清及本地化，Qwen-VL 固定分支空。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/) · [托管服务日期](https://api-docs.deepseek.com/updates/#date-2024-06-14) · [Coder V2 仓](https://github.com/deepseek-ai/DeepSeek-Coder-V2)与作者指定 HF commits/discussions。 | 受阻 | API 正向角色见 §4；HF 上传对象可核，未以提交日期宣称同日公开。精确研究目录日期和公开权重早期时钟仍有保留。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) · [历史 Changelog](https://platform.kimi.com/blog/posts/changelog) 05-29→06-28 可见段 · [作者组织](https://github.com/MoonshotAI)。 | 受阻 | 接口日志本窗无条目，Cookbook/旧站 master 均为空，专属历史研究目录未获。 |
| SRC-TENCENT-HUNYUAN | 按用户决定保持整个来源及明确相同身份停止。 | 受阻 | 本窗未访问，用户恢复指定范围或提供获准的当期原件即定点重开。 |
| SRC-ZAI | [正式 Research](https://www.zhipuai.cn/zh/research) · [News p3](https://www.zhipuai.cn/zh/news?page=3) · [作者公告](https://docs.z.ai/release-notes/new-released) · GLM-4、ChatGLM3、CogVideo、CogVLM2 具名主线。 | 受阻 | 旧发布切片未复原；GLM-4 #161/#180 仅文档，#164 上窗同一公开示例合入不重计；GLM3 仅 tokenizer 注释，CogVLM2、CogVideo 固定主线为空。 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research) · [论文目录](https://seed.bytedance.com/en/public_papers) 2024 年 type1/2 offsets 0/20/40/60 · [模型发布](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh) · [作者组织](https://github.com/ByteDance-Seed)。 | 受阻 | 47/52 篇论文和 2/31 篇博客实际可见。ID154 Depth Anything V2 目录日标 06-13，原作者同期原页、榜内稿与提交绝对时钟在本窗，同一研究仅计一次。不可用的历史页仍隔离。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) · [六月官方日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) · ERNIE release/v1.5 · [Qianfan SDK](https://pypi.org/pypi/qianfan/0.3.16/json)。 | 受阻 | 真实 PyPI 包与前版逐文件差异已读，本日查到有界 SDK 技术变化；独立模型研究日切未获。 |
| SRC-XIAOMI-MIMO | [官方研究入口](https://mimo.xiaomi.com/)及[初代原稿](https://arxiv.org/abs/2505.07608v1)核历史存在期。 | 不适用 | 初代公开落 2025 年，本窗不适用。 |
| SRC-MINIMAX | [EN](https://www.minimax.io/blog) · [CN](https://www.minimaxi.com/blog) · 两语言 News p8/p9/p10 · [Agent Tech](https://agent.minimax.io/docs/techblog) · [组织](https://github.com/MiniMax-AI)。 | 受阻 | 两语 p10 空。可见最旧的卡片约 2024 年 10 月/2025 年 2 月；目标月不可见。Agent Tech 跳转后普通请求未恢复，非目标日具名首发的正负证据。 |
| SRC-ARXIV | [当时 03:14Z 原榜](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new) · [15:32Z 停点](https://web.archive.org/web/20240614153232id_/https://arxiv.org/list/cs/new) · 旧榜、OAI、DataCite 交叉定位。 | 已检查 | 实际星期五 440 New、60 Cross、285 Replacement 共 785 个不重复身份。围绕项目主题查看，未把宽榜全学科逐条审阅。受安全或合同停止的同一身份保持原边界。 |
| 表外：[NVIDIA Nemotron-4 340B](https://research.nvidia.com/publication/2024-06_nemotron-4-340b) | 由 HelpSteer2 当日原榜与源出工件具名触发，核第一方作者报告、博客、[Base](https://catalog.ngc.nvidia.com/orgs/nvidia/nemo/models/nemotron-4-340b-base/1.2/version-history) 及 [Reward](https://catalog.ngc.nvidia.com/orgs/nvidia/nemo/models/nemotron-4-340b-reward/1.1/version-history)。 | 已检查 | Base 1.1 与 Reward 1.1 在窗，Instruct 的当日声明和可下载版本证据分别记录，后到 arXiv 技术稿保同族做精确增量。 |

[原始来源、时间和停点](../_sources/daily-20240615/SOURCE_EVIDENCE.md) · [精确版和筛选证据](../_sources/daily-20240615/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek Coder V2：托管 deepseek-coder alias 开始指向新快照](https://api-docs.deepseek.com/updates/#date-2024-06-14) | 2024-06-14 | 同一 API 模型名的底层版本更替有直接回归意义。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Qianfan Python 0.3.16：默认模型与新控制面字段分别核](https://pypi.org/project/qianfan/0.3.16/) | 2024-06-14 | 默认语义变更和控制面绑定由精确车轮包验证。 重要修订，不重复评分。 | 深入完成 | 仅报告 |
| [NVIDIA Nemotron-4 340B：把生成器、奖励头和最终训练角色分开](https://research.nvidia.com/publication/2024-06_nemotron-4-340b) | 2024-06-14 | 区分合成数据筛选的条件与基础、指令、奖励工件的使命。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [ATSC：教师与学生共享分类头时保留不同梯度路径](https://arxiv.org/html/2406.08528v1) | 2024-06-14 | 把共享分类头的读写与特征蒸馏损失分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RVT-2：粗定位后重新渲染高分辨率局部观察](https://arxiv.org/html/2406.08545v1) | 2024-06-14 | 把全局位置筛选与局部高精度重看分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DiTFastAttn：按空间、去噪时钟和 CFG 分开压缩注意力](https://arxiv.org/html/2406.08552v1) | 2024-06-14 | 用各自误差与工作点区分三类复用时钟。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [自动神经元解释：候选概念还需困难反样本筛查](https://arxiv.org/html/2406.08572v1) | 2024-06-14 | 校验概念对困难非例的区分，保解释与因果边界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Language Model Council：分别核主观评审的一致性与评委增量](https://arxiv.org/html/2406.08598v1) | 2024-06-14 | 评委组成的改变在固定回答人口上重新比较。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ULD：把保留任务和受控遗忘分别度量](https://arxiv.org/html/2406.08607v1) | 2024-06-14 | 隔离遗忘的读出干预、总体任务与额外开销。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [自监督语音表征：谐音和同义词要独立控制](https://arxiv.org/html/2406.08619v1) | 2024-06-14 | 用音形和语义对照避免把词级相似全归语义。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TC-Bench：组合关系需要随视频时序转换](https://arxiv.org/html/2406.08656v1) | 2024-06-14 | 分离时序组合断言和单帧/首帧质量。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [小分类器与零样本生成服务比较须同时算标注量](https://arxiv.org/html/2406.08660v1) | 2024-06-14 | 在同数据切分下核部署性能与得到监督的成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HelpSteer2 原稿：属性一致性与奖励对照各有分母](https://arxiv.org/html/2406.08673v1) | 2024-06-14 | 保原数据后的当日详细量表和有限对照，同族统计不重计数据。 重要修订，不重复评分。 | 深入完成 | 仅报告 |
| [VLind-Bench：反常视觉证据与语言先验独立验](https://arxiv.org/html/2406.08702v1) | 2024-06-14 | 反事实图像与语言常识用相匹配的题组判定。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [mOSCAR：保文档级图文顺序的多语语料](https://arxiv.org/html/2406.08707v1) | 2024-06-14 | 多语文档学习要同时保序、覆盖与去污染。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [StreamBench：反馈之后的变化是独立评价轴](https://arxiv.org/html/2406.08747v1) | 2024-06-14 | 区分系统本来答得对与面对反馈逐步学得对。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Lynx：激活重算的依赖与通信空档共同排程](https://arxiv.org/html/2406.08756v1) | 2024-06-14 | 用重算就绪、通信及内存约束限定可重叠区间。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [SRFUND：表单结构重建分开表级和单元格关系](https://arxiv.org/html/2406.08757v1) | 2024-06-14 | 对单实体识别和实体间层级分别评价。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Gaussian-Forest：共享粗实体与细局部参数的场景压缩](https://arxiv.org/html/2406.08759v1) | 2024-06-14 | 利用分层共享可改变场景表示的存储和质量取舍。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [跨语言指令调优：提示模板与目标语言分别控制](https://arxiv.org/html/2406.08796v1) | 2024-06-14 | 通过交叉比较区分传输语言和指令格式造成的差异。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FouRA：在频率坐标内调低秩支路激活份额](https://arxiv.org/html/2406.08798v1) | 2024-06-14 | 区分输入表示坐标、低秩门和风格保真/多样性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DILO：以相邻观察分布学习缺动作标注的示范](https://arxiv.org/html/2406.08805v1) | 2024-06-14 | 把无动作示范的分布约束和可执行策略抽取分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MoS：根据技能训练反馈调采样配比](https://arxiv.org/html/2406.08811v1) | 2024-06-14 | 技能混合随训练信号变化，通用质量仍需单测。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ToSA：下一层的 token 选择由前层注意力预测](https://arxiv.org/html/2406.08816v1) | 2024-06-14 | 把动态 token 选择与不同任务的工作点分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [方言评估把真人标注和提示模仿分别测量](https://arxiv.org/html/2406.08818v1) | 2024-06-14 | 分别检验形式保留和被服务人群评审。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ContraSolver：训练前定位循环偏好冲突](https://arxiv.org/html/2406.08842v1) | 2024-06-14 | 训练标签的相互不一致要与模型能力单独验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [T2V 人评：动态片段与静态观感分开计](https://arxiv.org/html/2406.08845v1) | 2024-06-14 | 以具体动态失败而非一个总体印象比较视频。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [COVE：视频编辑沿去噪特征的跨帧对应传播](https://arxiv.org/html/2406.08850v1) | 2024-06-14 | 帧间一致性依赖可估计、可能丢失的局部对应。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Delta-CoMe：基座差量按奇异方向分配量化精度](https://arxiv.org/html/2406.08903v1) | 2024-06-14 | 拆开低秩截断和各谱分量量化的影响。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AdaPTwin：成对投影按算子组合做低秩近似](https://arxiv.org/html/2406.08904v1) | 2024-06-14 | 将 Q/K 与 V/O 的成对依赖纳入压缩误差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LaCoOT：块输入输出分布接近仍须独立验证删块](https://arxiv.org/html/2406.08933v1) | 2024-06-14 | 分布级接近可挑选待删块，实际逐样本与任务还要另测。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [XLand-100B：上下文学习应按序列而非独立转移评价](https://arxiv.org/html/2406.08973v1) | 2024-06-14 | 批量轨迹样本保上下文和学习阶段，评价仍分数据来源。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ME-Switch：把专家适配的差量容量与请求路由分开](https://arxiv.org/html/2406.09041v1) | 2024-06-14 | 用两层不同条件解释差量压缩与专家激活。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [MiLoRA：弱奇异分量定义初始化而非一直固定子空间](https://arxiv.org/html/2406.09044v1) | 2024-06-14 | 初始方向、原权重保持和后续可动方向分别验。 2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 `TRAIN-LORA` · [Ch30](../../../../books/part-04-training-system/30-lora.md#初始化缩放与因子优化的几何) |
| [视觉编码的多对象结构需用多个读出检查](https://arxiv.org/html/2406.09067v1) | 2024-06-14 | 语义、对象绑定及读出选择避免混为一项能力。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoTempQA 对同时段推理分开看时间关系与给定答案集](https://arxiv.org/html/2406.09072v1) | 2024-06-14 | 让事件关系类型和答案完整性分别进入评测。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PC-LoRA：在蒸馏中逐步撤除冻结基座](https://arxiv.org/html/2406.09117v1) | 2024-06-14 | 以衰减时钟和蒸馏对齐可独立验证撤基座的代价。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MMRel 用受控反常关系校验视觉证据和常识冲突](https://arxiv.org/html/2406.09121v1) | 2024-06-14 | 反常关系与同任务普通关系建立可比较的难例。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CPO 用同一搜索节点的中途分支建立逐步偏好](https://arxiv.org/html/2406.09136v1) | 2024-06-14 | 从搜索中的兄弟分支提取训练反馈并明确谁承担搜树预算。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Test of Time：用合成时间结构拆出排序和运算失败](https://arxiv.org/html/2406.09170v1) | 2024-06-14 | 按关系图和提问类型切开时序推理指标。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Unlearning with Control：忘掉目标之外要保正常行为](https://arxiv.org/html/2406.09179v1) | 2024-06-14 | 用保留和去除两套指标识别过度遗忘。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GuardAgent 局部验证把策略判定和工具执行权限分开](https://arxiv.org/html/2406.09187v1) | 2024-06-14 | 在固定策略与普通流程下评审守卫，执行权限和副作用另验。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [RTD：按真实检索的参照、修改和目标重建训练关系](https://arxiv.org/html/2406.09188v1) | 2024-06-14 | 把检索目标而非参照本身作为训练与相似度判断的锚。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MGRQ：以层间全局和块内局部共同监督 ViT PTQ](https://arxiv.org/html/2406.09229v1) | 2024-06-14 | 让量化重建同时对齐不同粒度，检查校准范围。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CaD-VI：比较两图的相同点和差异后再测开放回答](https://arxiv.org/html/2406.09240v1) | 2024-06-14 | 把比较数据来源、两阶段训练和评估独立性分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OpenVLA：动作 token 路径的移植与低位推理分开核](https://arxiv.org/html/2406.09246v1) | 2024-06-14 | 参考表征/动作输出、适配费用和控制预算独立验。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [MirrorCheck：输入与模型描述的一致性只构成检测信号](https://arxiv.org/html/2406.09250v1) | 2024-06-14 | 只用与视觉内容一致性的防御评价边界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [跨语言神经元：共享性须分语言与任务两轴](https://arxiv.org/html/2406.09265v1) | 2024-06-14 | 避免把同任务跨语言的相似误读为跨任务共享。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MLKV：生产层数与层内 KV heads 可分别约束](https://arxiv.org/html/2406.09297v1) | 2024-06-14 | 同 KV 容量的层内与跨层分配并不等价。 3 + 3 + 2 = 8 | 深入完成 | 整合 `INFER-KV-CACHE` · [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一跨层共享到-token--depth-自适应残差) |
| [TransNAR：用独立算法执行器中间表示支援序列读出](https://arxiv.org/html/2406.09308v1) | 2024-06-14 | 将算法图计算与语言输入输出的验证职责分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ProxyLM 的跨语言目标与随机拆分测的是不同预测难度](https://arxiv.org/html/2406.09334v1) | 2024-06-14 | 用留一语言和跨语料而非仅随机样本验预测。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [离散语音输入分看同 encoder 各层与任务训练迁移](https://arxiv.org/html/2406.09345v1) | 2024-06-14 | 用同前端不同层对照离散码与下游训练路径。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [有限精度分离：随机索引读与有界括号不是同一种需求](https://arxiv.org/html/2406.09347v1) | 2024-06-14 | 状态瓶颈与输入的不同访问方式产生双向分离。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [模式插值：扩散中间地带的输出要和原数据支持集对读](https://arxiv.org/html/2406.09358v1) | 2024-06-14 | 近模态中间输出可能源自学习的 score 偏差。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [VideoNIAH：视频内的位置、数目、顺序要分开扫](https://arxiv.org/html/2406.09367v1) | 2024-06-14 | 把时钟位置变化、计数及顺序反证放入可控组。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LRM-Zero：以合成形状内容覆盖独立测试重建条件](https://arxiv.org/html/2406.09371v1) | 2024-06-14 | 独立比较合成对象生成选择与重建泛化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [动态 oracle：让错过的前缀仍按整体任务量尺给后缀](https://arxiv.org/html/2406.09393v1) | 2024-06-14 | 前缀已错时仍可据任务指标重新定义监督。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [长视频问答：关键帧选择和分段读出各自评估](https://arxiv.org/html/2406.09396v1) | 2024-06-14 | 低帧预算要保问题相关事件，不能只测整体帧数。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OmniTokenizer：用分离时空路径共享图像与视频词表](https://arxiv.org/html/2406.09399v1) | 2024-06-14 | 分开共享量化坐标、时间因果窗口与两阶段训练。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Visual Sketchpad：临时视觉状态回读是可测的工具贡献](https://arxiv.org/html/2406.09403v1) | 2024-06-14 | 保受控视觉草图相对于单纯文字思考的增量。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视觉状态空间模型：自然扰动的退化须按变动类型读](https://arxiv.org/html/2406.09407v1) | 2024-06-14 | 以不同扰动和任务的反退比较架构，不合并为单一指标。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MuirBench：多图片问题要能识别缺失证据](https://arxiv.org/html/2406.09411v1) | 2024-06-14 | 配对多图问题和最小变化，避免只测可答项。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MiCo：跨模态训练需要单独比较序列组织和数据量](https://arxiv.org/html/2406.09412v1) | 2024-06-14 | 多模态统一上下文承载输入，评估仍拆不同训练条件。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Depth Anything V2：合成真标注与真实伪标注承担不同工作](https://arxiv.org/html/2406.09414v1) | 2024-06-14 | 把合成监督精度、真实覆盖与教师迁移分开验。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [PiT：逐像素 token 为局部 patch 先验提供反例](https://arxiv.org/html/2406.09415v1) | 2024-06-14 | 像素级 token 也能工作，但预算与局部先验的价值要分开验。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [SDS：源分布失配有别于目标引导是否给足](https://arxiv.org/html/2406.09417v1) | 2024-06-14 | 对源分布与目标引导的失配分别定位。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [VideoGPT+：空间图像和时间视频编码并列输入](https://arxiv.org/html/2406.09418v1) | 2024-06-14 | 双编码的增量取决于分离的空间和时序需求。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [训练稳定相位：大步长可延迟进入，却在稳定段加快下降](https://arxiv.org/html/2406.08654v1) | 2024-06-14 | 大步长的稳定段收益必须连同初始等待和任务假设一起验。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [Dodo v2：前向保留选中 token 的普通注意力，后向才注入选择分数](https://arxiv.org/html/2310.02409v2) | 2024-06-14 | 只收评分器梯度路径的真实版本变化。 重要修订，不重复评分。 | 深入完成 | 仅报告 |
| [Flora v2：跨模态优化器状态的真实显存与准确率对照](https://arxiv.org/html/2402.03293v2) | 2024-06-14 | 新增视觉控制和同语料优化器基线，旧机制不重评。 重要修订，不重复评分。 | 深入完成 | 仅报告 |
| [DAC v3：未见类别上的校准收益有置信区间分层](https://arxiv.org/html/2402.04655v3) | 2024-06-14 | 额外报告区间分母以定位总体 ECE 平均的遮蔽。 重要修订，不重复评分。 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [DeepSeek Coder V2：托管 deepseek-coder alias 开始指向新快照](https://api-docs.deepseek.com/updates/#date-2024-06-14)

作者日期日志的 06-14 行把接口中的 `deepseek-coder` 切到 `DeepSeek-Coder-V2-0614`，后续 `-0724` 另日。当前请求模型名与后端版本可独立变化，据此保升级后质量回归与快照记录分离。6 月 14 日 HF 对象的初始和上传提交只支撑对象史，最早可核公共实质正文和下载角色在 06-17；本记录只采用作者托管 alias 说明，不把现行为、上线小时或对照模型强度倒填，也无实际运行验证。

### [Qianfan Python 0.3.16：默认模型与新控制面字段分别核](https://pypi.org/project/qianfan/0.3.16/)

[官方包 JSON](https://pypi.org/pypi/qianfan/0.3.16/json) 首 wheel 为 2024-06-14T11:05:17.329144Z，源码包晚约 2 秒。对读 .15 与 .16 wheels 的静态代码，普通 Completion/ChatCompletion 的默认由 `ERNIE-Bot-turbo` 改为 `ERNIE-Lite-8K`，v2 预设由 `ernie-speed-8k` 切至 `ernie-lite-8k`。新增受支持模型的 `min_output_tokens`，Memory CRUD 及选择性的 `enable_system_memory`/`system_memory_id` 仅是 client 绑定；`Service.modify_service` 将 model id 和 version id 独立。6 月 14 日日志提到的 Preview-0518 endpoint 在旧 wheel 已有。服务旧日志的 Memory 不重计，显式模型、后端读权、容量、实际可用性均未在本次验证。

### [NVIDIA Nemotron-4 340B：把生成器、奖励头和最终训练角色分开](https://research.nvidia.com/publication/2024-06_nemotron-4-340b)

[作者技术报告](https://d1qx31qr3h6wln.cloudfront.net/publications/Nemotron_4_340B_8T.pdf) §§2.2–2.4/3.1–3.4，T1–6/图4；[Base 1.1 NGC](https://catalog.ngc.nvidia.com/orgs/nvidia/nemo/models/nemotron-4-340b-base/1.2/version-history) 与[Reward 1.1 NGC](https://catalog.ngc.nvidia.com/orgs/nvidia/nemo/models/nemotron-4-340b-reward/1.1/version-history) 分别为 06-14 15:44Z、15:45Z。用人类属性标准训练终止位置上的五输出奖励头，按任务区分可核真值和奖励代理，再将多代模型与数据逐段比较；Table 6 观察多个阶段而非单因素，合成数据份额不推出任意数据替代。Instruct 角色由同日发布说明给证；当前目录未给同时间的 exact Instruct 版本，DGX H100 8 卡 FP8 为特定可部署目标，非实测吞吐。另一 N66 是早已有 HelpSteer2 数据的补充标注与基准原稿，不再计奖励头机制。

### [ATSC：教师与学生共享分类头时保留不同梯度路径](https://arxiv.org/html/2406.08528v1)

[原榜 New #19](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item19)，精确 `2406.08528v1`。§§3.1–3.3/4.2–4.4，Fig.2、T1–3。每批交替两步：向学生投影对齐同时约束教师 encoder 偏离原权重，再冻结教师 encoder，用教师表示的分类损失更新共享头；学生推理复用共享头。共同训练和固定教师、投影成本分开。CIFAR-100/ImageNet 的架构组合、额外投影和训练开销限制迁移。

### [RVT-2：粗定位后重新渲染高分辨率局部观察](https://arxiv.org/html/2406.08545v1)

[原榜 New #22](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item22)，精确 `2406.08545v1`。§§III–V、Fig.2/T.I–III 及[当时项目](https://web.archive.org/web/20240614030526id_/https://robotic-view-transformer-2.github.io/)。在全场粗提议后围绕候选局部重新渲染并精调，训练与推理均保虚拟相机；另比较旋转以位置为条件、视图数和实际时间。普通台架、RLBench 和示范分布限原工作空间，不推出目标在局部视野外时仍可靠或物理安全。

### [DiTFastAttn：按空间、去噪时钟和 CFG 分开压缩注意力](https://arxiv.org/html/2406.08552v1)

[原榜 New #23](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item23)，精确 `2406.08552v1`。§§3.2–3.5/4，Fig.2/T1 与消融。WA-RS 将最近完整注意力输出的空间残差和本步局部注意力组合，AST 才跨去噪步共享，ASC 才在 CFG 两分支共享。近似选择由校准控制。A100 40GB 的时延、理论 FLOPs 及 PixArt/DiT/Open-Sora 生成质量分记；高分辨率空间冗余不能推出每步或每分支都可复用。现阶段报告这三个材料自身的条件组合。

### [自动神经元解释：候选概念还需困难反样本筛查](https://arxiv.org/html/2406.08572v1)

[原榜 New #28](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item28)，精确 `2406.08572v1`。§§3.2–3.4/4.1–4.4/5.2，Fig.1。提取高激活示例并让多模态模型提议概念，用同上位类的难负例独立复测文本解释能否预测激活。生成器、概念可见性和原始表征取样会影响结论；解释预测不能证明该神经元对模型决策的因果作用。

### [Language Model Council：分别核主观评审的一致性与评委增量](https://arxiv.org/html/2406.08598v1)

[原榜 New #34](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item34)，精确 `2406.08598v1`。§§3.1–3.4/4.1–4.3/5.1–5.3，Fig.1。在作者主观评测的同一响应集改变裁判组合，区分总体排序、评委自偏与单独增加一席。问题/被测回答/评判可同源，和观察到的人类排序不同口径，聚合不保证是人类偏好或每题一致。

### [ULD：把保留任务和受控遗忘分别度量](https://arxiv.org/html/2406.08607v1)

[原榜 New #39](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item39)，精确 `2406.08607v1`。§§2.2–2.5/3.1–3.3/4.1–4.3。用训练的小辅助分支在读出端修改原预测，与直接更新目标模型分开；作者 TOFU 与小说数据分别测目标遗忘、无关保留和稳定性。本材料只作良性遗忘质量和服务额外计算证据，不采隐私恢复操作，也无法证明权重已删除或隐私得到保证。

### [自监督语音表征：谐音和同义词要独立控制](https://arxiv.org/html/2406.08619v1)

[原榜 New #42](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item42)，精确 `2406.08619v1`。§§2.1–2.4/3.1–3.5/4，T1。按近谐音、同义和基线词分别比较嵌入，单说话人、跨语言、裁剪与 pooling 分开；近谐音更接近的观察用于审语音前端探针。词对和覆盖语种有限，不能把相似度直接等同模型理解不足。

### [TC-Bench：组合关系需要随视频时序转换](https://arxiv.org/html/2406.08656v1)

[原榜 New #60](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item60)，精确 `2406.08656v1`。§§3–4/6.1–6.5，Figs.2–3。把提示分成可检查的对象、状态与关系随时间断言，另测参考图到视频的外观一致性，落实自动/人工对照。断言检查器的训练和帧选择另限，单帧保真或识别正确不足以证明动态关系被实现。

### [小分类器与零样本生成服务比较须同时算标注量](https://arxiv.org/html/2406.08660v1)

[原榜 New #63](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item63)，精确 `2406.08660v1`。§§4/5.1–5.5，T1 等；同标注分类任务及固定切分分报微调与提示生成，另扫监督数据子集。跨度含不同语言与标签粒度，专属领域与提示差异影响排名；不外推为在所有生成任务都胜，也不能用选定任务算普遍推理成本。

### [HelpSteer2 原稿：属性一致性与奖励对照各有分母](https://arxiv.org/html/2406.08673v1)

[原榜 New #66](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item66)，精确 `2406.08673v1`。§§2.2–2.4/3.1–3.2/4，T1 及 RewardBench/MT-Bench 不同人群。[数据早期原仓历史](https://huggingface.co/api/datasets/nvidia/HelpSteer2/commits/main) 与[平台转换线程](https://huggingface.co/datasets/nvidia/HelpSteer2/discussions/1)见 06-02/03，不能把新论文视为数据首次发布。当窗保五属性标注一致性与线性奖励头的受控比较；作者偏好输出、评分器排序和 chat evaluator 各属不同身份，未证明奖励泛化。

### [VLind-Bench：反常视觉证据与语言先验独立验](https://arxiv.org/html/2406.08702v1)

[原榜 New #75](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item75)，精确 `2406.08702v1`。§§3.1–3.4/4/5.1–5.3，T1。把常识、普通视觉、常识偏差和语言先验逐个设为对照，使同一概念在无图和图像反常的语境可比较。原自动生成样例和选项措辞限制概括；视觉表现反差需在实际图像受控时判断，不能认成实体世界的不变事实。

### [mOSCAR：保文档级图文顺序的多语语料](https://arxiv.org/html/2406.08707v1)

[原榜 New #77](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item77)，精确 `2406.08707v1`。§§3.1–3.6/4.1/5，Fig.1 和语言分布/效果实证。语种判定、文字过滤、图片过滤及文档/图文联合过滤是不同阶段，保同一文档内交错顺序供模型学习。训练比较仍有语种配额与网页来源差异，检索/去重漏差及权利仅限实际披露。

### [StreamBench：反馈之后的变化是独立评价轴](https://arxiv.org/html/2406.08747v1)

[原榜 New #97](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item97)，精确 `2406.08747v1`。§§2/3.1/4.1–4.3/5.1–5.4，T1/Figs.1–2。按固定序列给结果后观察后续改进，分开先验水平、反馈正确性、检索记忆成本及样本顺序。只取普通编程/问答片段，医疗和真实权限执行不采；评价顺序或可得反馈改变时不承诺长期适应。

### [Lynx：激活重算的依赖与通信空档共同排程](https://arxiv.org/html/2406.08756v1)

[原榜 New #104](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item104)，精确 `2406.08756v1`。§§3–6/7.1–7.6。显存寿命与反向消费边界不变，在执行表里找能让重算覆盖通信等待的位置，并联合寻找各 stage 层位置；逐项优化和重复层启发式的搜索代价不同。作者 1.3B–20B GPT 与原并行配置限定收益，网络争用或重算重新占关键路径须复测。Ch38 已分开讨论激活寿命和通信调度，本稿把该特定调度/搜索收益留在报告。

### [SRFUND：表单结构重建分开表级和单元格关系](https://arxiv.org/html/2406.08757v1)

[原榜 New #105](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item105)，精确 `2406.08757v1`。§§3.1–3.2/4.1–4.2，T1–2/Figs.2–3。用物理布局、逻辑归属及关系层级分别评价；文字识别准确并不保证恢复表头或分组，标注重用与新增的不同群体分开。主要为固定表单与语种，不推广任意文档结构。

### [Gaussian-Forest：共享粗实体与细局部参数的场景压缩](https://arxiv.org/html/2406.08759v1)

[原榜 New #107](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item107)，精确 `2406.08759v1`。§§3.2–3.3/4.3–4.5，T1。分层共享表示后按学习统计生长与剪枝，原独立 Gaussians 对照分开渲染质量与存储；效果受视角覆盖与场景分布约束，不导出固定渲染时延或几何真值。

### [跨语言指令调优：提示模板与目标语言分别控制](https://arxiv.org/html/2406.08796v1)

[原榜 New #122](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item122)，精确 `2406.08796v1`。§§3.1–3.2/4–6、T1/Fig.2。以韩英任务和模板对齐对照区分任务文本、格式与语言迁移，双语配方另测。作者同时面对不同预训语言和样本组成，观察范围限既有语言/模型与任务，不视为通用翻译能力。

### [FouRA：在频率坐标内调低秩支路激活份额](https://arxiv.org/html/2406.08798v1)

[原榜 New #123](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item123)，精确 `2406.08798v1`。§§3.2–3.5/4.2/5.2–5.5，Figs.1–2/T1。先变换中间特征，再用学习的秩选择和低秩映射重返空间，分别比 adapter 强度、数据少时的复制外观和两支合并。频域映射与可变门的代价不由参数个数推出，原 T2I 取样与语言小组各自只支持相应任务。

### [DILO：以相邻观察分布学习缺动作标注的示范](https://arxiv.org/html/2406.08805v1)

[原榜 New #128](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item128)，精确 `2406.08805v1`。§§4.1–4.3/5.1–5.3，Fig.1/T1。专家观察只给相邻状态，先用离线交互数据拟合占用差，再从可用的离线轨迹抽策略，避免逐次给专家片段硬填动作。状态分布覆盖与回报、像素实验、普通桌面操作分开；不能靠离线覆盖代替真实安全验证。

### [MoS：根据技能训练反馈调采样配比](https://arxiv.org/html/2406.08811v1)

[原榜 New #132](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item132)，精确 `2406.08811v1`。§§3.1–3.2/4.1–4.2及泛化、专长实验，T1–3。技能分桶后，使用观测训练信号调混合与刻度，区分初始异质数据和连续转配额。领域间方向并不一致，需要固定样本/训练预算分别测受益与其他任务反侧。

### [ToSA：下一层的 token 选择由前层注意力预测](https://arxiv.org/html/2406.08816v1)

[原榜 New #136](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item136)，精确 `2406.08816v1`。§§2.1–2.3/3.1–3.3。选择器读上一层注意力预测下层需要处理的 token，被跳过 token 走 bypass；原分类与深度分别控制可见图谱。选择器、动态 gather/scatter、层间状态搬运都要计入，不能由省注意力判定 GPU 必省时。

### [方言评估把真人标注和提示模仿分别测量](https://arxiv.org/html/2406.08818v1)

[原榜 New #138](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item138)，精确 `2406.08818v1`。§§3–5、Table 1/Figs. 3–4。真人书写的十种英语变体进入固定受测模型，先量语言特点是否保留，再以母语使用者判回应并比较有无模仿提示。要求模仿时有些群体观察到更多刻板表述，特征保留、理解与评审伤害并非同一信号。结论限所取样本、评审者和 GPT-3.5/GPT-4 快照；后到 [BAIR 作者文章](https://bair.berkeley.edu/blog/2024/09/20/linguistic-bias/)不当作本窗首件。

### [ContraSolver：训练前定位循环偏好冲突](https://arxiv.org/html/2406.08842v1)

[原榜 New #152](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item152)，精确 `2406.08842v1`。§§3.1–3.4/4。对同一提示的候选关系建图，以树与置信度筛出冲突，再用于普通偏好学习。连接和置信来源影响能改哪条边；在作者封闭偏好样本上的改善不证明真值或不同标注群体共有一排序。

### [T2V 人评：动态片段与静态观感分开计](https://arxiv.org/html/2406.08845v1)

[原榜 New #155](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item155)，精确 `2406.08845v1`。§§3–5，动态评价模块和作者重复协议。按主要视觉与动态问题分别给题、设评分锚和评读过程，兼顾访视时间与跨组可重做。原样本人评重现与自动度量是不同证据，受模型和短素材约束。

### [COVE：视频编辑沿去噪特征的跨帧对应传播](https://arxiv.org/html/2406.08850v1)

[原榜 New #158](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item158)，精确 `2406.08850v1`。§§3.2–3.3/4.1–4.3。利用既有图像扩散模型的特征寻找跨帧空间对应，在编辑中聚合对齐特征；选择遮挡或快速变化时须独立检查对应置信。原任务区分文本一致性、跨帧一致性和原图保留，没有真实运动真值保证。

### [Delta-CoMe：基座差量按奇异方向分配量化精度](https://arxiv.org/html/2406.08903v1)

[原榜 New #181](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item181)，精确 `2406.08903v1`。§§3.2–3.3/4.3/5，Fig.2 与混合位宽表。对固定微调差量做谱分解，将幅度/重要度不同分量安排到不同精度；与模型级请求路由的 ME-Switch 是不同机制。基座保留、差量驻留与恢复计算分账，无端到端内核证明则不以字节称时延。任务和测试位宽限原样本。

### [AdaPTwin：成对投影按算子组合做低秩近似](https://arxiv.org/html/2406.08904v1)

[原榜 New #182](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item182)，精确 `2406.08904v1`。§§3.1–3.4/4.1–4.2。对 attention 的成对因子近似乘积而不分别计权重误差，feed-forward 和逐层恢复有独立选项。作者 target-speaker ASR 对照要另报识别、压缩及估算计算，换到带 mask 或位置旋转的其他注意力须检查位置相关性与算子兼容。

### [LaCoOT：块输入输出分布接近仍须独立验证删块](https://arxiv.org/html/2406.08933v1)

[原榜 New #200](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item200)，精确 `2406.08933v1`。§§3.1–3.2/4.1–4.4，Eq.7–8 / Alg.1。训练时惩罚等维块输入/输出的 Max-Sliced Wasserstein 距离，训练后按阈值和可容忍质量退化执行删块。Eq.8 的同分布本身不推出逐样本恒等，例如对称输入上的符号翻转可保分布但改变每点。保 ResNet/Swin 有界剪块和实际受测准确率；不将减深泛化或直接给章内结构修改。

### [XLand-100B：上下文学习应按序列而非独立转移评价](https://arxiv.org/html/2406.08973v1)

[原榜 New #211](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item211)，精确 `2406.08973v1`。§§4.1–4.3/5，原记录格式和分布对照。按任务、训练轨迹及在线学习状态组织可重放序列，作者以截取历史训练策略对照不同数据质量；本次只看封闭网格安全任务。优化历史、测试任务和行为策略范围变化不外推物理环境。

### [ME-Switch：把专家适配的差量容量与请求路由分开](https://arxiv.org/html/2406.09041v1)

[原榜 New #242](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item242)，精确 `2406.09041v1`。§§4.1–4.2/5.1–5.2。按量化重构误差识别需高精度恢复的通道，与请求分派给哪个模型级专家分别决策。任务分布和路由失败、差量加载/准备和活跃基座均有成本。只用原多个适配任务和比较，不给任意 multi-tenant backend 吞吐或安全承诺。

### [MiLoRA：弱奇异分量定义初始化而非一直固定子空间](https://arxiv.org/html/2406.09044v1)

[原榜 New #245](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item245)，精确 `2406.09044v1`。§3/§4.1–4.3/§5。用原矩阵的小奇异分量同时初始化两个因子，并在冻结基座中扣除等尺度低秩项，使起点函数保持。随后训练因子可离开该子空间；原任务/秩分布评估有限。现 Ch30 已说明尾部奇异方向、补偿基座与真正锁定更新空间的差别。

### [视觉编码的多对象结构需用多个读出检查](https://arxiv.org/html/2406.09067v1)

[原榜 New #256](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item256)，精确 `2406.09067v1`。§§4.1–4.4/5。作者用不同图像 token 与以槽为单位的探针检查对象、交互和重要性；全局和局部表征、预训练任务与视觉编码器对照分开。线性/指定读出成功只支持该探针，不能证明变换器真正使用相同结构完成任意推理。

### [CoTempQA 对同时段推理分开看时间关系与给定答案集](https://arxiv.org/html/2406.09072v1)

[原榜 New #261](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item261)，精确 `2406.09072v1`。§§2–4。由已标事件关系区分 equal、overlap、during、mix，再分 open/closed 和直接生成/CoT；逐答案 F1 与是否给全 gold 集相互校验。所测模型仍在部分模式损失明显，题目构造、标准化和时段粒度限定对照，不能把某一 F1 宣为开放时间知识正确率。

### [PC-LoRA：在蒸馏中逐步撤除冻结基座](https://arxiv.org/html/2406.09117v1)

[原榜 New #281](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item281)，精确 `2406.09117v1`。§§2.1–2.2/3.1–3.2，Fig.1。按时钟衰减预训练矩阵及偏置，同时训练低秩支路和模型蒸馏，使最终移除基座成为显式训练条件。与合并标准 LoRA 和压缩后恢复不同。评估中的低秩质量与训练期仍读旧权重的成本分开。

### [MMRel 用受控反常关系校验视觉证据和常识冲突](https://arxiv.org/html/2406.09121v1)

[原榜 New #283](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item283)，精确 `2406.09121v1`。§§2–4、Tables 1–3。真实图像关系与人工验证的合成少见关系作为不同来源，后者减少仅按常识猜的机会，构造负项仍要检验图像中目标实体和关系确实互斥。正常和反常子集及各源占比分列，不能由选定模型估计视觉因果或把合成分布当开放图像。

### [CPO 用同一搜索节点的中途分支建立逐步偏好](https://arxiv.org/html/2406.09136v1)

[原榜 New #292](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item292)，精确 `2406.09136v1`。§§4.1–4.2、5.1–5.3、Fig. 3/T1。保存 ToT 已生成的同父节点分支及选优，把局部偏好用于训练，区别只拟合赢家整条路径和推理期再次展开树。受测普通问答、事实核验及算术的 TS-SFT/ToT 分别对照；训练仍承担原搜索、评判与标注预算，局部选优可能无法校验全途，不能由本实验推广任意推理。

### [Test of Time：用合成时间结构拆出排序和运算失败](https://arxiv.org/html/2406.09170v1)

[原榜 New #312](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item312)，精确 `2406.09170v1`。§§3.1–3.3/4.1–4.2。用合成关系图独立变动结构、题型和上下文，另设时间算术控制。可靠答案框架避免把可能的真实旧知识与结构推理混计，仍无法证明完全无内容记忆，合成问题和评估协议限测。

### [Unlearning with Control：忘掉目标之外要保正常行为](https://arxiv.org/html/2406.09179v1)

[原榜 New #316](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item316)，精确 `2406.09179v1`。§§3–6。作者比较同一去除目标下目标项、人群保留以及语言/任务表现，明确反向损失优化可能产生超范围效应。此处只采良性模型评估的反证，不采绕过或恢复细节，也不把选定输出协议当法律删除证明。

### [GuardAgent 局部验证把策略判定和工具执行权限分开](https://arxiv.org/html/2406.09187v1)

[原榜 New #320](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item320)，精确 `2406.09187v1`。仅取作者普通模拟台架 Mind2Web-SC 在 Tables 1–3 的防守评价。独立审查者按给定策略做同任务判定，读回策略是否允许和正常流程覆盖。基线之间的判定/调用成本与模型、任务和标注条件绑定。判定输出仍需真实工具边界在运行期执行，不能用审查者结果替代权限或证明隔离。医疗路径、操作实现和外部执行均不在证据范围。

### [RTD：按真实检索的参照、修改和目标重建训练关系](https://arxiv.org/html/2406.09188v1)

[原榜 New #321](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item321)，精确 `2406.09188v1`。§§3.1–3.3/4.1–4.2。先造带共同目标的文本三元组，再以目标为锚给文本编码器训练，区别单一图像词投影和真实目标匹配。任务定点消融固化 encoder 和原检索集，模板与合成词不代替真实用户意图的多样性。

### [MGRQ：以层间全局和块内局部共同监督 ViT PTQ](https://arxiv.org/html/2406.09229v1)

[原榜 New #337](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item337)，精确 `2406.09229v1`。§§3.1–3.4/4。重建保持块级主路径，同时设置额外块的全局监督和块内局部量尺；校准数据、注意力可近似及最终精度独立。原 ViT 家族/量尺足以证明局部恢复差额，不能把离线额外重建换算线上速度。

### [CaD-VI：比较两图的相同点和差异后再测开放回答](https://arxiv.org/html/2406.09240v1)

[原榜 New #341](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item341)，精确 `2406.09240v1`。§§3.1–3.3/4–6。先形成比较指令训练，第二段利用更具视觉依据的比较数据作指令调优，质量比较另看常规 VQA。两图表述相似和真实细节分开，不由 LLM 参考答案确认世界事实。保同集的去阶段消融与两阶段训练预算。

### [OpenVLA：动作 token 路径的移植与低位推理分开核](https://arxiv.org/html/2406.09246v1)

[原榜 New #343](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item343)，精确 `2406.09246v1`。§§3.2–3.5/4/5.1–5.4，Figs.3–5/T1–2 与[当时项目](https://web.archive.org/web/20240614021755id_/https://openvla.github.io/)。组合 SigLIP/DINOv2 表征，边训练边把离散动作输出映射到现成词表，动作标定、示范来源与设备周期独立。固定普通操作任务的从头/LoRA、量化及控制频率为不同对照，桥接台架与 Google 两任务群结果不能作为物理安全。HF 初始对象已更早建立，作者项目的已证可读和 v1 榜均在本窗。Ch26 的长短控制时钟不需由该发布改写。

### [MirrorCheck：输入与模型描述的一致性只构成检测信号](https://arxiv.org/html/2406.09250v1)

[原榜 New #344](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item344)，精确 `2406.09250v1`。§§3.1–3.3/4，限定为防御检测比较。作者检查输出语义能否与输入形成视觉一致，与仅看生成回答不同。测集、生成前端选择、阈值和正常误判单验；不纳规避路径、不把异常信号授予策略执行权限。

### [跨语言神经元：共享性须分语言与任务两轴](https://arxiv.org/html/2406.09265v1)

[原榜 New #350](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item350)，精确 `2406.09265v1`。§§3.1–3.3/4–5，分析不同语言/任务组合下的 FFN 单元贡献或消融。分类坐标来自预设任务和激活/输出量尺，共享者在固定模型中可有热点效应。不是语言中立知识的单元标识，不从该分类跨架构迁移。

### [MLKV：生产层数与层内 KV heads 可分别约束](https://arxiv.org/html/2406.09297v1)

[原榜 New #364](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item364)，精确 `2406.09297v1`。§§2.5/3/4.1–4.4，T1–3/Figs.3–5。固定生产层与每层 KV 组数，容量维度是实际产物 m×g，可低于读层数；比较相同总 heads 时，Pythia 对照中在层维度分享存在相比 MQA/GQA 的质量反侧。Pythia-160M、约 2k dummy token、原 batch8 吞吐曲线只做实验观察。Ch45 新段放在 CLA 衔接后，分开空间共享和质量/访问代价。

### [TransNAR：用独立算法执行器中间表示支援序列读出](https://arxiv.org/html/2406.09308v1)

[原榜 New #369](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item369)，精确 `2406.09308v1`。§§3/4.1–4.2、Figs.2–5。把已训练图推理器的状态经 gated cross-attention 供语言模型读，输出格式正确和求得正确值各自评价；CLRS-Text 的任务、图构造及外推长短限作者固定控制。未证明真实世界规划或任意题可转图。

### [ProxyLM 的跨语言目标与随机拆分测的是不同预测难度](https://arxiv.org/html/2406.09334v1)

[原榜 New #386](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item386)，精确 `2406.09334v1`。§3.3/§4 Tables 1–5。以成本较低的代理模型评估作为模型/数据选择的预测输入，分随机样本与留一语言对测预测，MT560/Nusa 不同人口与代理耗费分别核。跨语言目标误差与真实目标微调/上线分数是两件事，低误差的局部结果不能替代检验目标模型。

### [离散语音输入分看同 encoder 各层与任务训练迁移](https://arxiv.org/html/2406.09345v1)

[原榜 New #389](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item389)，精确 `2406.09345v1`。§§3–4 Tables 2–5。相同 SSL encoder 选不同层，用 k-means 量化为离散语音单元，接适配器，CTC或ASR目标的前端为独立参照。分别看任务训练和未见任务零样本，Fleurs 等具体测试和序列长度影响限制结论。不能仅凭一类转写把改善归于离散码或声称跨域可靠。

### [有限精度分离：随机索引读与有界括号不是同一种需求](https://arxiv.org/html/2406.09347v1)

[原榜 New #391](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item391)，精确 `2406.09347v1`。§§2–5、Theorems 1–6/Fig.2，分别比较单层、双层注意力和固定精度递归宽度。按查询位置索引的一层构造、递归所需传递状态，与固定深度括号上一层不足但递归可做的任务结论并存；度量带宽、层宽、精度和输入分割绑定。Ch22 现有特定非负对角 SSM 只盖另一族，原理论不替代其 production 取舍，暂保报告。

### [模式插值：扩散中间地带的输出要和原数据支持集对读](https://arxiv.org/html/2406.09358v1)

[原榜 New #397](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item397)，精确 `2406.09358v1`。§§4.1–4.3/5.1–5.2，Figs.2–6。合成一二维模式已知时，先比真实 score 和 learned score，再观察不同去噪阶段穿越密度低处及轨迹波动指示；质量诊断在真实数据需代理概念标签，不能用单阈值认定任意图片为幻觉。现 Ch24 没由这一代理获得普遍停止条件，保局部反例。

### [VideoNIAH：视频内的位置、数目、顺序要分开扫](https://arxiv.org/html/2406.09367v1)

[原榜 New #400](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item400)，精确 `2406.09367v1`。§§3.1–3.3/4，T2–4/Figs.2–5。在背景中插入有真值的可追踪目标，按出现深度、数量、顺序和时间长短划分，同一任务切片再比较 sampler。合成标记易被看见，未覆盖普通视频物体遮挡或事件相关性。独立于真实长视频问答的读取机制。

### [LRM-Zero：以合成形状内容覆盖独立测试重建条件](https://arxiv.org/html/2406.09371v1)

[原榜 New #403](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item403)，精确 `2406.09371v1`。§§3.1–3.2/4.1–4.2/5.1–5.3，Fig.2/T1–4。合成原语、纹理和形变组合被用于全部训练，再按遮挡和复杂度对真实/合成对象验证稀疏视图重建，消融各生成变化。合成速度、表示精度和材质/长尾覆盖分开评价；不能从选定数据合成成功推真实三维效度。

### [动态 oracle：让错过的前缀仍按整体任务量尺给后缀](https://arxiv.org/html/2406.09393v1)

[原榜 New #415](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item415)，精确 `2406.09393v1`。§§2.2–2.4/3.1–3.3。针对指定 F1、BLEU、ROUGE，在模型已偏离金序列后寻找对终值仍有效的参考后缀或近似；不同量尺的可计算 oracle、候选搜索及推理成本分开。作者 NER/翻译/摘要的表现不证明任意文本目标有全局精确 oracle 或推理必然自纠。

### [长视频问答：关键帧选择和分段读出各自评估](https://arxiv.org/html/2406.09396v1)

[原榜 New #418](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item418)，精确 `2406.09396v1`。§§3.2–3.4/4.1–4.3。先从视频片段逐级提出帧，再由顺序视觉 LM 处理，消融比较均匀或固定选帧。省视觉 token 与漏关键证据、问题条件、保留次序分别核验。只保原短/长人工问答与具体视频集合的取舍。

### [OmniTokenizer：用分离时空路径共享图像与视频词表](https://arxiv.org/html/2406.09399v1)

[原榜 New #421](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item421)，精确 `2406.09399v1`。§§3.1–3.2/4.1–4.2 与[当日作者仓](https://web.archive.org/web/20240614030125id_/https://github.com/FoundationVision/OmniTokenizer)。先训练固定分辨率图像，再混多分辨率图像/视频，使编码采用空间窗口注意力和因果时间注意力；AR/VAE/扩散的后端与 tokenizer 实证分开。报告重建和视觉生成指标及序列长度成本，不称对所有视频质量指标都占优。

### [Visual Sketchpad：临时视觉状态回读是可测的工具贡献](https://arxiv.org/html/2406.09403v1)

[原榜 New #425](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item425)，精确 `2406.09403v1`。§§3.1–3.2/4–5。只保离线几何和固定视觉题：获得临时图后交回多模态模型读，再与无图或文字提示比较。工具生成、回读和实际能力成本不同，图的中间特征不能授真实环境执行权限；图误读和无图仍能做的任务分记。

### [视觉状态空间模型：自然扰动的退化须按变动类型读](https://arxiv.org/html/2406.09407v1)

[原榜 New #429](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item429)，精确 `2406.09407v1`。只采 §3.1/T1–4 自然遮挡、类型可辨认的图像 corruption 和独立域泛化，干净数据精度和干扰强度互为分母；按分类、检测和分割的不同条件评价。排除操作性攻击分析，不将有限自然扰动推成普遍稳健或安全保障。

### [MuirBench：多图片问题要能识别缺失证据](https://arxiv.org/html/2406.09411v1)

[原榜 New #433](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item433)，精确 `2406.09411v1`。§§3.1–3.2/4，Figs.3–5。给能答题做最小变动形成缺证据的成对题，再按关系和图序测；回答两个题的准确性与 abstain 总率不同。题组变体、数据来源和评估限制决定该对照只能作为多图模型盲点。

### [MiCo：跨模态训练需要单独比较序列组织和数据量](https://arxiv.org/html/2406.09412v1)

[原榜 New #434](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item434)，精确 `2406.09412v1`。§§3.1–3.4/4。用专门编码器及共同上下文将输入组织到文本序列，先分输入类型、再测可用的跨模态条件组合。模态数、数据规模和参数同时变化的主实验不能当单因，保作者局部比较，不引通用构建规模收益。

### [Depth Anything V2：合成真标注与真实伪标注承担不同工作](https://arxiv.org/html/2406.09414v1)

[原榜 New #436](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item436)，精确 `2406.09414v1`。§§2–5/T2–5 核 V1→V2 机制、DA-2K 与真实伪标对照；[当期项目完整原件](https://web.archive.org/web/20240614012602id_/https://depth-anything-v2.github.io/)及[作者 README 日期行](https://github.com/DepthAnything/Depth-Anything-V2)。先以合成且精确标注训练大教师，再从真实图产生伪标让学生跨域，小/大部署、metric 版本和复测评估分别有作用。三项共同改动不以总体收益归一项，模型公开范围不超当期原件，未实测新设备。书中既有伪标和蒸馏边界，只留此深度版数据分担。

### [PiT：逐像素 token 为局部 patch 先验提供反例](https://arxiv.org/html/2406.09415v1)

[原榜 New #437](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item437)，精确 `2406.09415v1`。§§4/5.1–5.3/6，T2–4/Figs.2–5。用 size-1 像素 token 与 patch 基线比较，再以像素置换测试局部关联。原低分辨率图像分类、自监督和生成是不同设置；token 长度和注意力代价随划分变化，不能从存在可行点否定任何现实 patch 划分或宣称高分辨率可无损转用。

### [SDS：源分布失配有别于目标引导是否给足](https://arxiv.org/html/2406.09417v1)

[原榜 New #439](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item439)，精确 `2406.09417v1`。§§2.2–2.4/3.1–3.3。作者用 dual Schrödinger bridge 近似解释评分差，指出源分布与文本条件不合是单独偏差，原 NeRF 和图画反事实是实验，非证明任意优化路径会到目标。既有 Ch24 已分辨生成与重建路径，稿中只保与源近似相关的实证和推断限界。

### [VideoGPT+：空间图像和时间视频编码并列输入](https://arxiv.org/html/2406.09418v1)

[原榜 New #440](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item440)，精确 `2406.09418v1`。§§3–6，Figs.2–3。图像编码给精细空间表征，视频编码给临近时段，投影与数据对齐分阶段；[同日 GitHub 当时仓](https://web.archive.org/web/20240614020224id_/https://github.com/mbzuai-oryx/videogpt-plus)提供同家族旁证，旧标记 Jun13 未给时区。测试控制不同编码组合，题集和训练来源与原基线存在限制。把 encoder 开销、视频问题类别与 benchmark 代表性分开。

### [训练稳定相位：大步长可延迟进入，却在稳定段加快下降](https://arxiv.org/html/2406.08654v1)

[原榜 Cross #454](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item454)，精确 `2406.08654v1`。§§2–5，Assumptions 2–3/Theorem 4.1/Corollary 4.2/Fig.1。在可线性分、近齐次的指定两层模型和全量 GD/logistic loss 内，震荡期的平均风险下降与进入稳定后的逐步单调是两个命题。按预算 T 配较大步长时，原推导权衡等待和稳定期，可得训练风险 O(1/T²)；固定步长、随机梯度或测试误差均不随该界承诺。混合激活/子集实验单列，Ch28 通用学习率边界保持。

### [Dodo v2：前向保留选中 token 的普通注意力，后向才注入选择分数](https://arxiv.org/html/2310.02409v2)

[原榜 Replacement #548](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item548)，精确 `2310.02409v2`。对读[前版 2310.02409v1](https://arxiv.org/html/2310.02409v1)。v1 Nugget2D 已有按比例选择跨层 hidden states、词间界标及压缩下游测量，训练时用选择分数当 logits 的实际加性残差。v2 §2.4/§7.3 用 straight-through 的零前值构造，保打分梯度而去掉 score 对前向 attention 的附加偏置；不能由此推出硬选择决策能精确微分，也不把相近实验当针对新梯度的等预算消融。

### [Flora v2：跨模态优化器状态的真实显存与准确率对照](https://arxiv.org/html/2402.03293v2)

[原榜 Replacement #590](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item590)，精确 `2402.03293v2`。对读[前版 2402.03293v1](https://arxiv.org/html/2402.03293v1)。v1 已有随机投影重采样、累积/momentum 与文本学习。v2 App.C.1/T5 新增 CIFAR-100 上 ViT Base/Large 相对 Adam 的准确率与测得内存，App.C.2/T6 新添 GaLore 的 C4 perplexity/内存对照，随配置方向不同。新表按活跃状态、模型尺寸和配置阅读，不能外推全训练峰值或吞吐。

### [DAC v3：未见类别上的校准收益有置信区间分层](https://arxiv.org/html/2402.04655v3)

[原榜 Replacement #593](https://web.archive.org/web/20240614031420id_/https://arxiv.org/list/cs/new#item593)，精确 `2402.04655v3`。对读[前版 2402.04655v2](https://arxiv.org/html/2402.04655v2)。v2 已有基础与新类的温度选择、视觉骨干压力、速度与 ECE 总体对照。v3 §5.2/T3 将固定宽度置信区间的有符号置信与准确率差按组给出，MaPLe 的 0.4 组由 3.90 到 5.72，可与总体 ECE 改善并存；表未列足以单独估计组误差的不确定性。只采信度量分层，不重计方法，不把同 ECE 当成正确率/拒答校准已一致。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言。仅在指定材料或授权到达后定点重开。

- OpenAI、Anthropic、Google、Meta、DeepSeek、Moonshot、智谱、百度、MiniMax 的独立研究当期整日切片缺，Seed 的 47/52、2/31 只覆盖实际可见。相关当期作者目录、精确原件或有技术范围的当窗发布可定点恢复。
- Anthropic 的工程短讲有准确官方钟，缺当期可用的字幕/同期正文时间。网页版视频章节只证主题可见。NVIDIA Instruct 精确工件下载角色和 DeepSeek 权重同窗首次可见仍分别需实际原始记录。具名材料的有限结果已经保留完成，不把日期缺口当技术结论。
- Git 固定公开主线普通限额已完成原入口恢复，实际差额和范围见[旁证](../_sources/daily-20240615/SOURCE_EVIDENCE.md)。混元整源和 Google/OpenReview 已停止同身份继续无访问，定点重开须用户恢复授权或提供原件。

窗外交接。Anthropic Python 0.28.1 的实际包时间已过北京时间右界，DeepSeek Coder V2 的作者仓/公共权重讨论以及 Nemotron-4 340B 的 [arXiv 2406.11704v1](https://arxiv.org/abs/2406.11704v1) 在后日；只对有意义且确切的差额接续。

## 6. 复核

复核者：/root（独立于本日报作者）
结论：通过

- 两份 Friday 原榜同 SHA256 `79cfcf1e2ae4…`，三栏 440/60/285，共 785 个唯一身份。范围、入口和停点逐条回对，71 项正文与证据对应，64 New、1 Cross、3 Replacement、3 工程，22 深入、49 标准。补读作者精确 v1 的方言人评、并发时间问题、图文关系负例、链式偏好、独立守卫、跨语言代理和离散 speech units，保持匹配条件及报告边界。C454 同原榜和目标日 findable 登记，非前日文章跨列重复。
- 对未入选按来源和理由抽核。样本覆盖 N11、N32、N36、N103、N141、N165、N197、N216、N220、N253、N264、N274、N278、N322、N357、N375、N378、N385、N410；对照 R553/R636/R657/R663/R694/R696/R726/R731 与同族边界，未逐篇复读宽榜其余非项目条目。厂商查 Qianfan 两轮包、DeepSeek 托管别名与后续论文、Anthropic 时钟、Nemotron NGC 各角色及 §5 缺口。只采用到窗真实证据。
- /root 已独立核首批准入、实际 Ch45 PRE 与 POST。`INFER-KV-CACHE` 的 `SF-2024-ARXIV-2406-09297` 一段位于 CLA 后临近混合共享段，未改邻居；以精确 §3–4 / Tables 1–3 和 Figure 5 对照更新，实际 SHA `3f2cb794a25b` → `7660e22ce4fc`，暂存 `bc8b61d6cc2a` 原样，Git 两项空白检查通过。只采用 m×g 的结构约束和相同总头量的质量反侧，不复现实验。N391 书中已有状态容量与显式读的对照，精确有限精度及任务反例留报告。
- V3 格式、Markdown 文件链接、配对、工作树和暂存区 whitespace 验证通过。
