# Daily Research — 2024-09-24

**规范：** V3
**窗口：** 2024-09-23 ～ 2024-09-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:33:15+08:00

## 1. 结论

RLHFuse 在同步更新的同一轮内，让一部分 GPU 从解码尾段提前转入已完成样本的前向打分。Ch36 已补入这一条阶段依赖及代价边界。Local SGD 分别有受不同假设约束的收敛分析与有限训练数据拟合，近万 GPU 属规划。CogVideoX #336 静态说明 V2V 调用与 Diffusers 底线版本的签名失配，当日是公开 PR，合并在下一日。

arXiv 原榜共 611 个不同身份，题名和分类初筛保留 183 个，进一步按题摘、同族和项目范围收敛。共 41 个候选家族，包括 32 个 arXiv 新家族、8 个 arXiv 修订家族及 1 个 CogVideoX 既有家族修订。完成 13 项深入和 28 项标准审阅，1 项写入 Books，2 项由现有章节承载。独立复核通过，历史目录与停止身份的保留范围见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-ARXIV | [原榜 01:47:57Z](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new) 338 New、48 Cross、225 Replacement，611 distinct；[01:21:22Z](https://web.archive.org/web/20240923012122id_/https://arxiv.org/list/cs/new) 尚为旧榜，10:01 和 15:47 的身份一致。按历史规则、DataCite 注册及具名原件对照。 | 已检查 | 窗口榜单正文没有日期标题，归属由相邻榜变换、历史时序和 DOI 样本支持。具体精确版本的已处理边界见附件。 |
| SRC-OPENAI | [Research](https://openai.com/research/)、[官方 News RSS](https://openai.com/news/rss.xml) 的 1434 项中定点 09-22～24，以及 [API September 条目](https://developers.openai.com/api/docs/changelog) 09-12→09-26。09-24T07:00Z Verdi 不属于本窗。 | 受阻 | RSS 和日志所覆盖的官方发布无本窗候选，现行 Research 专栏缺 2024 年逐日全档。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[旧 News 快照](https://web.archive.org/web/20240923001116id_/https://www.anthropic.com/news) 的 09-19 最新项及 [API 日志](https://platform.claude.com/docs/en/release-notes/overview)。 | 受阻 | 最邻旧快照至 BJT 08:11 左右；其余时段缺当期 News/Research 日期目录，不以现页无当天结果证明全日。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/) 走至 09-21→09-26，另核 [Research 2024](https://research.google/pubs/?category=2024)、[Research Blog 年筛](https://research.google/blog/?category=2024) 及 [Vertex AI 发布史](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 09-20→09-24。 | 受阻 | 可定日期的 DeepMind/API 切片未见本窗独立项，Google Research 年档没有可核的当日公开集合；既定验证停止不再访问。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[News p10](https://ai.meta.com/blog/?page=10) 所见日期 09-18→09-24、[Engineering September](https://engineering.fb.com/2024/09/) 及 arXiv 家族对照。 | 受阻 | 具体 September 新闻和工程档可查，FAIR 作品的当期日期列表未恢复。Nymeria 只以同家族 Replacement 段入本窗。 |
| SRC-QWEN | [博客 p6](https://qwenlm.github.io/page/6/) 定点 09-19 Qwen2.5 家族及 72B [VL](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)、[AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)、[Qwen2.5工件](https://huggingface.co/api/models/Qwen/Qwen2.5-72B-Instruct/commits/main) 和 QwenVL 当窗 commits。 | 已检查 | 已见 09-21 README→09-24 AWQ padding 的分界；AWQ 兼容修订交下一日。 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)、[API 版本史](https://api-docs.deepseek.com/updates/) 09-05→12-10 与 [V2.5 固化工件](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main) 的 8 次提交，核 09-05/06 条目；[V2 #89](https://github.com/deepseek-ai/DeepSeek-V2/pull/89)在本窗合入同一公开文档补丁。 | 已检查 | #89 补用法说明，旧实现及发布边界未变。其他结果限于已查正式版本及工件。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 09-02 条目、[平台历史日志](https://platform.kimi.com/blog/posts/changelog) 08-28→09-30、[官方组织仓](https://github.com/orgs/MoonshotAI/repositories) 和目录主题对照。 | 已检查 | 当前连贯日期日志在本窗两侧已经核对，未见独立技术发布。 |
| SRC-TENCENT-HUNYUAN | 按用户续跑停止约定保留来源行。 | 受阻 | 全源及同身份停止。仅按用户明确恢复的范围、并在原入口可用时重开。 |
| SRC-ZAI | [Research 首屏](https://www.zhipuai.cn/zh/research)、[请求第二页](https://www.zhipuai.cn/zh/research?page=2)、[当前 release](https://docs.z.ai/release-notes/new-released)，CogVideo/GLM 当窗提交定点。Cog #335 是链接，#336 是实参契约。 | 受阻 | 当日 Cog 固定 PR 证据完备；智谱 Research 的 2024-09-23 全档与旧平台版本时序缺失。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers) 和 2024 英文分页接口。论文首三页 19+18+10，20 段覆盖 05-02～10-02，博客实见 2、下一页空。 | 受阻 | 返回论文 47/total 52、博客 2/31，差额无标题。Seed-Music / LightningDrag 与后到产品不同。 |
| SRC-BAIDU-ERNIE | [ERNIE 现行技术博客](https://ernie.baidu.com/blog/zh/)、[官方仓 release](https://github.com/PaddlePaddle/ERNIE/releases)，针对当日最邻档接口未返回可用快照。 | 受阻 | 需可定本日的当期博客／版本说明原件。 |
| SRC-XIAOMI-MIMO | [MiMo 初始报告 v1](https://arxiv.org/abs/2505.07608v1) 和 [官方组织](https://github.com/XiaomiMiMo) 判断源谱系。 | 不适用 | MiMo 项目线在目标日尚未成立，2025 工件仅证日期界。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog) 与 [Tech Blog](https://agent.minimax.io/docs/techblog)。双语 news API 页 8、9 各 6、5 项，页 10 终止；最早英文 2025-02，中文 2024-10-23。 | 受阻 | 官方现行目录不覆盖本窗，最邻新闻快照在 2025-05，仅当拿到本窗的当期目录或定日原文时重开。 |
| 表外：[Diffusers](https://github.com/huggingface/diffusers) | #336 精确依赖的 [v0.30.3 V2V §__call__](https://github.com/huggingface/diffusers/blob/v0.30.3/src/diffusers/pipelines/cogvideo/pipeline_cogvideox_video2video.py#L550)，检查 V2V/T2V/I2V 分支区别。 | 已检查 | 定点静态代码阅读，非 Diffusers 全版本日扫。 |
| 表外：[NVIDIA 技术博客](https://developer.nvidia.com/blog/) | 51B 页面名义 Sep 23，日期结构字段 09-23T16:41:34Z，HF 卡预置与作者历史定点分离，2024-11 论文外。 | 已检查 | 本窗只作日期去重，NIM/架构与 TensorRT-LLM 具体证据交后窗。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVideoX CLI V2V 参数兼容修订 #336](https://github.com/zai-org/CogVideo/pull/336.patch) | 2024-09-23 | 从 V2V 调用移除 Diffusers 0.30.3 无法接收的 num_frames；公开 PR 属当窗，主支合入属次日。重要修订，不重复评分 | 深入完成 | 仅报告：限该 CLI 分支和已核底线依赖 |
| [Optical training with direct feedback alignment](https://arxiv.org/html/2409.12965v1) | 2024-09-23 | 末层误差经固定光学随机矩阵分别投到多个层，把反馈投影变成并行光学算子。2 + 2 + 2 = 6 | 标准完成 | 仅报告：光学设备和误差投影为专用路径 |
| [Seeing Through Their Eyes](https://arxiv.org/html/2409.12969v1) | 2024-09-23 | 控制任务与交换选项对照显示物体识别可行而视角切换仍不稳。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控静态图像的视角取样及模型快照 |
| [CraftRTL](https://arxiv.org/html/2409.12993v1) | 2024-09-23 | 用构造正确的合成逻辑及测试台提供非文本电路到代码的监督，再定向修复常见小错误。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Verilog 构造环境内验证 |
| [TACO-RL](https://arxiv.org/html/2409.13035v1) | 2024-09-23 | 用压缩长度和下游任务反馈训练 token 保留策略。2 + 2 + 2 = 6 | 标准完成 | 仅报告：效果绑定任务奖励和输入域 |
| [Dilutional Noise Initialization](https://arxiv.org/html/2409.13037v1) | 2024-09-23 | 把反演噪声中更贴近原视频的结构成分与噪声分量分开以控制改动强度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体扩散编辑配方与指标证据 |
| [UniTabNet](https://arxiv.org/html/2409.13148v1) | 2024-09-23 | 用结构、单元格位置和视觉／文本引导联合识别异形表格。2 + 2 + 2 = 6 | 标准完成 | 仅报告：表格输入和注释合同特定 |
| [Convergence of Distributed Adaptive Optimization with Local Updates](https://arxiv.org/html/2409.13155v1) | 2024-09-23 | 在限定假设下分别给出局部 SGDM 和局部 Adam 的通信与收敛界。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 局部更新与聚合](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合)。已有内外优化的共同步长、局部漂移、质量与同步成本比较。 |
| [SKIntern](https://arxiv.org/html/2409.13183v1) | 2024-09-23 | 逐步减少输入中的显式符号知识以训练小模型内部利用它。2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务专用知识和训练阶段评估 |
| [Exploring Scaling Laws for Local SGD in LLM Training](https://arxiv.org/html/2409.13198v1) | 2024-09-23 | 把模型大小与本地更新步数一起拟合，分别考察损失、带宽与运行成本。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 局部更新与聚合](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合)。已有内外优化的共同步长、局部漂移、质量与同步成本比较。 |
| [CFSP](https://arxiv.org/html/2409.13199v1) | 2024-09-23 | 用块级显著性配稀疏率，再沿结构依赖移除块内的维度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：校准样本和固定稀疏配置对照 |
| [CITI](https://arxiv.org/html/2409.13202v1) | 2024-09-23 | 按工具任务梯度重要性选择参数组件，再分别施以 adapter 和非关键参数约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告：API-Bank 的能力／效用隔离不延伸到执行授权 |
| [Neural-Symbolic Collaborative Distillation](https://arxiv.org/html/2409.13203v1) | 2024-09-23 | 把题型归纳成外部符号知识并在蒸馏时用检索供给小模型。2 + 2 + 2 = 6 | 标准完成 | 仅报告：知识库及候选检索在受测题型内成立 |
| [RLHFuse](https://arxiv.org/html/2409.13221v1) | 2024-09-23 | 同轮尾样本集中搬运让已完成样本提前评分，actor 与 critic 的训练流水线另按依赖融合。3 + 3 + 2 = 8 | 深入完成 | 整合 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 阶段 Dataflow](../../../../books/part-04-training-system/36-distributed-training.md#agent-rl-从-trainer-中心演进为版本化-dataflow) 的同轮前向提前与更新屏障分责。 |
| [Incremental Few-Shot Adaptation for Non-Prehensile Manipulation](https://arxiv.org/html/2409.13228v1) | 2024-09-23 | 把少量新交互用于更新并行物理模拟参数，供滚动预测控制重用。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限推物台架与模型参量 |
| [Pinyin-enhanced Chinese ASR Error Correction](https://arxiv.org/html/2409.13262v1) | 2024-09-23 | 把同音错误建模为带拼音的额外输入通道，并比较不同通道的答案融合。2 + 2 + 2 = 6 | 标准完成 | 仅报告：中文语音纠错、基础 ASR 和合成误差依赖强 |
| [Time Awareness in Large Language Models](https://arxiv.org/html/2409.13338v1) | 2024-09-23 | 同一事件按问题日期切片并用改写稳定性检验事实回忆。2 + 2 + 2 = 6 | 标准完成 | 仅报告：时间切片和标注分布固定的测试 |
| [Automatic Behavior Tree Expansion with LLMs](https://arxiv.org/html/2409.13356v1) | 2024-09-23 | 把普通操作任务中的有条件行为扩展为可执行和可观察的行为树候选。2 + 2 + 2 = 6 | 标准完成 | 仅报告：候选树和低层动作由台架约束 |
| [o1 on PlanBench](https://arxiv.org/html/2409.13373v1) | 2024-09-23 | 在保留规划结构的符号重命名与不可解对照中检验可执行计划。2 + 2 + 2 = 6 | 标准完成 | 仅报告：外部规划器验证受测基准，不证明模型内部规划 |
| [Adaptive Question Answering](https://arxiv.org/html/2409.13447v1) | 2024-09-23 | 把问题嵌入作为上下文，为候选问答图动态选择效果和延迟权衡。2 + 2 + 2 = 6 | 标准完成 | 仅报告：个别任务、图和延迟模型下的策略结果 |
| [Alternate Preference Optimization for Unlearning](https://arxiv.org/html/2409.13474v1) | 2024-09-23 | 用另一个不含目标细节的答案偏好做忘记，并把保留效用单独验收。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 TOFU 指标和保留效用，不认证信息删除 |
| [Multimodal Dense Retrieval for Spoken Questions](https://arxiv.org/html/2409.13483v1) | 2024-09-23 | 用语音表示直接匹配文本段落，与先 ASR 再文本检索拆开比较。2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练转写和语料决定代价与效果 |
| [Streaming Transducer Prototyping via Whisper Distillation](https://arxiv.org/html/2409.13499v1) | 2024-09-23 | 用离线语音教师的伪标签缩短流式 transducer 的训练准备。2 + 2 + 2 = 6 | 标准完成 | 仅报告：语种、标签质量及束搜索条件固定 |
| [Hadamard Updated Transformation](https://arxiv.org/html/2409.13501v1) | 2024-09-23 | 把参数适配写成元素依赖的乘积表示，并把参数量和 FLOPs 分开核验。2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定模型与任务的计算估算 |
| [Infini-Channel Mixer](https://arxiv.org/html/2409.13530v1) | 2024-09-23 | 把跨通道长期摘要状态接到短窗口时序模型。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限结构的预测结果，与一般长上下文缓存分开 |
| [YesBut](https://arxiv.org/html/2409.13592v1) | 2024-09-23 | 把讽刺检测、解释与缺半幅信息恢复分开，测不同信息组合。2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者标注与打分是任务专用测量 |
| [MaPPER](https://arxiv.org/html/2409.13609v1) | 2024-09-23 | 为图文指代表达接入局部视觉 adapter 与双模态交互，减少全主干改写。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定主干和公开定位基准 |
| [Fine-grained Hallucination Evaluation](https://arxiv.org/html/2409.13612v1) | 2024-09-23 | 以分层场景图提问覆盖对象、属性和关系并按依赖解释错因。2 + 2 + 2 = 6 | 标准完成 | 仅报告：自动生成问答的质量与人审边界 |
| [Transformers in Uniform TC0](https://arxiv.org/html/2409.13629v1) | 2024-09-23 | 为不同 attention 算术与精度分别给出 uniform TC0 的上界。2 + 2 + 3 = 7 | 深入完成 | 仅报告：形式算术模型限定，无法代入硬件成本 |
| [Beyond Accuracy Optimization](https://arxiv.org/html/2409.13641v1) | 2024-09-23 | 把区域与分布类损失改写为语言生成的辅助训练目标并分多个维度评估。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限开源模型和评估设计 |
| [OLiVia-Nav](https://arxiv.org/pdf/2409.13675v1) | 2024-09-23 | 把在线收集的社会导航轨迹筛选后纳入轻量 VLM 适配并由运动规划消费。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限室内导航，学习费和行为限制由部署另验 |
| [ReMEmbR](https://arxiv.org/html/2409.13682v1) | 2024-09-23 | 把历史图像、时间与定位组成并行录入的可查询记忆，给机器人回答提供坐标。2 + 2 + 2 = 6 | 标准完成 | 仅报告：回放定位和检索引用不等于运动可执行 |
| [PrefMMT](https://arxiv.org/html/2409.13683v1) | 2024-09-23 | 按两条轨迹分别对齐状态与动作并跨时间建模人类成对偏好。2 + 2 + 2 = 6 | 标准完成 | 仅报告：偏好数据与受限机器人任务 |
| [ContraSim v3](https://arxiv.org/html/2303.16992v3) | 2024-09-23 | 新增以独立 encoder 比较异宽度表征的对照，沿用早期 mean-pooling 测量。重要修订，不重复评分 | 深入完成 | 仅报告：度量探针的可比性随 encoder 与采样而变 |
| [Self-Cascade Diffusion v2](https://arxiv.org/html/2402.10491v2) | 2024-09-23 | 补同一高分辨率图像设置下 20k 步的全量微调与 LoRA 对比。重要修订，不重复评分 | 深入完成 | 仅报告：高分辨率图像和视频选型受对照条件制约 |
| [Efficient Algorithms for Empirical GDRO and Beyond v2](https://arxiv.org/html/2403.03562v2) | 2024-09-23 | 补最坏组超额经验风险的模型与测试梯度计数对照。重要修订，不重复评分 | 深入完成 | 仅报告：有限和凸问题的试验不直接改写大模型优化 |
| [Neural Slot Interpreters v2](https://arxiv.org/html/2403.07887v2) | 2024-09-23 | 补 COCO 下 slot 数和属性消融，检查混合槽与属性干扰。重要修订，不重复评分 | 深入完成 | 仅报告：对象分解依赖区域注释和受测对象体系 |
| [Latxa v2](https://arxiv.org/html/2403.20266v2) | 2024-09-23 | 加入按长度分位的训练语料与评测条目重叠审计。重要修订，不重复评分 | 深入完成 | 仅报告：局部语种与 tokenizer 的重叠界限 |
| [User-Reported Scenarios v3](https://arxiv.org/html/2404.13940v3) | 2024-09-23 | 在既有意图分项外补两两人类评价对照，约束 judge 和服务快照的可比性。重要修订，不重复评分 | 深入完成 | 仅报告：意图与服务评价是特定人群、提示和版本条件 |
| [RAEE v2](https://arxiv.org/html/2405.15198v2) | 2024-09-23 | 增补骨干分离的延迟与退出层资料及 T5-Large 上序列生成早退对手。重要修订，不重复评分 | 深入完成 | 仅报告：新证据界限为论文骨干与任务负载 |
| [Nymeria v2](https://arxiv.org/html/2406.09905v2) | 2024-09-23 | 补多粒度标注样例、对应片段长度与同步部件的可检查说明。重要修订，不重复评分 | 深入完成 | 仅报告：采集和标注条件归数据集 |

## 4. 证据与知识整合

### [CogVideoX CLI V2V 参数兼容修订 #336](https://github.com/zai-org/CogVideo/pull/336.patch)

[官方关联记录](https://api.github.com/repos/zai-org/CogVideo/commits/51162346b697fc4de3689aa91f62d8a484c3690e/pulls) 记录 09-23T08:45:20Z 创建、09-24T10:28:05Z 合并。四补丁 3e5841db→b459bd2b→f7f8c35d→51162346 先注释、删除、短暂还原、最终再注释同一 V2V 行，T2V/I2V 的 49 帧参数保留。[固定依赖](https://github.com/zai-org/CogVideo/blob/3e5841dbbbf52e21771d7e348b2fd0018d530b2a/requirements.txt) 下限是 0.30.3。[v0.30.3 V2V 定义](https://github.com/huggingface/diffusers/blob/v0.30.3/src/diffusers/pipelines/cogvideo/pipeline_cogvideox_video2video.py#L550) 的签名没有该参数，latent 长度由输入视频或已有 latent 读取。静态对照解释入参错误，不能充当所有 Diffusers 版本、输出帧数或实际运行兼容证明。前案见本月 [09-13 Daily](../13/README.md) 所查 CogVideoX 公开接口。

### [Optical training with direct feedback alignment](https://arxiv.org/html/2409.12965v1)

[当日原榜 New #2](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item2)。§2–3 和 Fig.1–2 对照 BP、电子 DFA 和光学反馈在 Cornell Movie-Dialogs 的 1.07B Transformer、24-token 上下文和约 120 万训练 token 下短程训练。该任务中光学支路约 20 小时，常规 BP 约 2 小时。固定反馈矩阵由散射介质承载，局部层仍需完成权重更新。§5/Fig.4 的合成 FCNN 在 96 层、每层 3080 隐层单元的机器配置出现按样本耗时交叉，比较固定 epoch 而非同收敛质量。不能合并两项实测声称一般 LLM 训练变快。

### [Seeing Through Their Eyes](https://arxiv.org/html/2409.12969v1)

[当日原榜 New #6](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item6)。§2 的手工 Isle-Bricks 和 Isle-Dots 区分识别物体与从图中另一人物视角计数。§2 与附录 D.1–D.2 对两套材料分别分配 100/130 的说法互换，单项样本量不参与结论。§3 Figs.2–4/Table 1 另外比较选项反序一致性、提示和人数，能定位特定测量盲区。缺少同物理场景的动作或记忆对照，不能按智力或社会理解归因。

### [CraftRTL](https://arxiv.org/html/2409.12993v1)

[当日原榜 New #22](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item22)。§3.1–3.2 由 Karnaugh 图、有限状态机及程序仿真波形生成配对样本，用测试台约束定义范围，并针对小错误做细粒度修复。§4 VerilogEval 的 pass@1 比较含仅用非文本子集等切片。测试台覆盖决定可验证行为，专用训练配方并不认证任意生成硬件。

### [TACO-RL](https://arxiv.org/html/2409.13035v1)

[当日原榜 New #32](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item32)。§4 把 LLMLingua-2 的逐 token 去留作为动作，以任务表现及压缩目标训练。Table 1 用 MeetingBank 多压缩率，Table 2 固定约两倍压缩分拆奖励，SQuAD 和任务生成反馈的偏差不能用统一信息保真来概括。训练额外调用下游任务，压缩率也不能直接换算整条服务的实测收益。

### [Dilutional Noise Initialization](https://arxiv.org/html/2409.13037v1)

[当日原榜 New #34](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item34)。§4 的输入是 DDIM 反演潜量，先按频域观察抽取结构信号，再用独立噪声稀释这部分影响。Table 1 与 Fig.8 在 DAVIS/TGVE 及给定主干上比较原视频保真、文本匹配和一致性，不把移动结构更明显等同细节普遍更准。去噪和反演仍是成本。

### [UniTabNet](https://arxiv.org/html/2409.13148v1)

[当日原榜 New #84](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item84)。§3–4 明确表格结构、位置与辅助训练任务。Table 3 移除视觉引导与不确定性损失加权，在 iFLYTAB 两个相应数据集分别看 TEDS-Struct，Table 1 给 PubTables1M 对照。结构指标不等价于文字和单元格业务含义都正确。

### [Convergence of Distributed Adaptive Optimization with Local Updates](https://arxiv.org/html/2409.13155v1)

[当日原榜 New #89](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item89)。§3.1 明列下界、光滑及有界 α 阶噪声矩条件。§4.1 Thm.1–2 另需凸性或强凸性，§4.2 Thm.3 的 Local Adam 在弱凸条件下通过 Moreau envelope 给出高概率结果。通信轮数收益相对于论文 mini-batch 对手及其参数设定，调参、梯度裁剪与噪声条件与结论一起读取；没有代入同日 LLM scaling 实验作收敛证明。

### [SKIntern](https://arxiv.org/html/2409.13183v1)

[当日原榜 New #106](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item106)。§3.1–3.3 根据任务生成符号知识，训练按既定 schedule 逐渐撤掉知识提示。Table 1 与 Table 2 比较 LLaMA2-7B／TinyLLaMA-1.1B、常规蒸馏及切换方案，Table 3 分拆组件。小模型能答对题不证其内部保留同一可访问的符号推理链。

### [Exploring Scaling Laws for Local SGD in LLM Training](https://arxiv.org/html/2409.13198v1)

[当日原榜 New #114](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item114)。§3.1–3.4 与 Figs.1–3 分开比较相同全局 token batch 下非 embedding 5M–800M 八档，SlimPajama 训练、SlimPajama/C4 验证。内层 AdamW，外层 Nesterov，本地步数增加减少同步频率也可能使固定质量条件所需算力增加。§4 近万张 GPU 的两个场景来自含带宽、算力和租价假定的规划模型，并无对应生产实测。最终质量同时取决于模型、训练预算、内外超参和分区。

### [CFSP](https://arxiv.org/html/2409.13199v1)

[当日原榜 New #115](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item115)。§2 分开 activation 差衡量块重排与中间维度剪枝，FFN 三矩阵联删保证形状一致。§3 Tables 1–3 报告若干 Llama 模型在 20% 和 50% 稀疏、部分设定恢复微调的零样本表现；§3.3 的吞吐条件需要实际压缩后的模型和运行配置，稀疏比例不直接等于速度增益。

### [CITI](https://arxiv.org/html/2409.13202v1)

[当日原榜 New #116](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item116)。§3 先在工具任务估计组件重要性，再用混合 LoRA 和针对非关键组件的优化。Table 2 比较重要性分组，Tables 3–4 在 API-Bank 与另一工具数据上对照调用得分和基本通用任务。作用是训练后分数分布的变化，接口能力、权限及工具执行成功不能用该分数接管。

### [Neural-Symbolic Collaborative Distillation](https://arxiv.org/html/2409.13203v1)

[当日原榜 New #117](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item117)。§3.1–3.4 先生成并整理知识库，再把检索候选接到小模型解题前。§4 Tables 1–3 分 ID/OOD 比较常规蒸馏、不同 retriever 和候选数。命中率、模型生成和最终分数仍不同，题型覆盖或错误符号随之影响成本和质量。

### [RLHFuse](https://arxiv.org/html/2409.13221v1)

[当日原榜 New #124](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item124)。§4/Fig.5 以剩余数阈值进入尾部，选已有最多剩余样本的实例降低迁移数，并受 decode 饱和与 KV 容量约束。受测高带宽 RDMA 直接传 KV，较慢链路可考虑只传 token 后重做 Prefill。空出的 GPU 为同轮已完成样本运行 reference/critic/reward 前向，更新仍等整轮样本后抽取。§5/Fig.6 融合 PP 深度可异的 actor/critic 微批，限制各自数据依赖和激活峰值，区别于 §4 的 GPU 改派。§7/Figs.7–10 和 Table 3 是 256 张 H100、HH-RLHF、13–65B、512–2048 最大输出和热身后 20 轮吞吐系列。较 DSChat 的合成收益含并行策略等组件，内部 RLHFuse-Base 分拆与时序受负载和互连约束，不能承担任意网络／训练质量的声明。

### [Incremental Few-Shot Adaptation for Non-Prehensile Manipulation](https://arxiv.org/html/2409.13228v1)

[当日原榜 New #126](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item126)。方法用 MuJoCo 预测候选动作轨迹，用最近交互估计物体动力学参数，再由 MPC 打分，实际控制仍单序列执行。正文真实平面推物试验与未适配模拟器相比检验定位精度，模拟批并行不等同真实机器人提高执行速率，硬件接触与物体参数影响迁移。

### [Pinyin-enhanced Chinese ASR Error Correction](https://arxiv.org/html/2409.13262v1)

[当日原榜 New #136](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item136)。架构分别训练文本、拼音和联合纠错输入，训练主要模拟替换错误，推理比较 ROVER、模型重排和直接用模型纠错；结果在 AISHELL 相应切片用 CER 对照。拼音粒度可减少同音歧义，合成失配和额外候选计算仍可能引入错误，不能外推任意口音或 ASR 方案。

### [Time Awareness in Large Language Models](https://arxiv.org/html/2409.13338v1)

[当日原榜 New #173](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item173)。§3–4 以事件、月份、改写和答案组成查询，Table 2 同时记 Top-k 与改写稳定性。附录 Table 3 的日期前缀对特定 Gemma-2 模型有效，不等于未来事实、未见新闻、新时间范围或联网查询的泛化。

### [Automatic Behavior Tree Expansion with LLMs](https://arxiv.org/html/2409.13356v1)

[当日原榜 New #180](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item180)。方法段把任务文本、已有行为/condition 和反馈映射到行为树扩展，实验对有限操作任务演示预设条件下的重规划。树的可读性便于人审，但组件动作、物理适用性和运行时控制权限仍由外部接口定义，不能从文本可由模型生成推导。

### [o1 on PlanBench](https://arxiv.org/html/2409.13373v1)

[当日原榜 New #188](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item188)。§2–3 Tables 1–3 在普通 Blocksworld、Mystery／Randomized Mystery 下，用相同目标和动作结构建立名字变化对照，并以外部 planner 校验；另分实际不可解／可解。限定到模型快照、prompt、预算和任务长度，答对及平均运行时间都不提供内部解码机制。

### [Adaptive Question Answering](https://arxiv.org/html/2409.13447v1)

[当日原榜 New #223](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item223)。§3/Alg.1 预枚举合约内图结构，基于选择臂的观测更新 contextual bandit。§4 定义奖励与试验协议。§5.3/Table 2 将不计耗时和计耗时的 AQA 与训练后固定协作图 GPTSwarm 对照，分别记录 F1 与对数耗时，Table 1 只是训练集上各个代理的表现。原有负载、问题分布或节点价格变化时策略须复核，尚非通用 Agent runtime 界面。

### [Alternate Preference Optimization for Unlearning](https://arxiv.org/html/2409.13474v1)

[当日原榜 New #238](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item238)。§3 把替代答复和应忘内容构成偏好，§4–5 用三种随机种子的 TOFU 切片评估 Forget Quality、保留效用和容易混淆的不同失败模式，Table 2 分拆正负项。相应行为变化不能充当信息从权重永久删除或未知提取途径失效的证明。

### [Multimodal Dense Retrieval for Spoken Questions](https://arxiv.org/html/2409.13483v1)

[当日原榜 New #243](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item243)。§2–4 Tables 1–3 在 Spoken-NQ／Spoken-MSMARCO 对比端到端检索、ASR 级联、传入训练时见过／未见过的误转写以及延迟。已见误转写支撑部分级联收益。语音 encoder 可能省掉文本转写，但要支付数据、模型和部署开销，检索命中不等于最终答案正确。

### [Streaming Transducer Prototyping via Whisper Distillation](https://arxiv.org/html/2409.13499v1)

[当日原榜 New #250](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item250)。§3.1–3.4 区分 Whisper 离线伪标注及 Zipformer 流式执行。§4 Table 2 对照四个 CommonVoice 语种的 WER 与带 n-gram/术语偏置的配置；Fig.4 另看低质标签混入少量人工标签。离线老师的边界与在线延迟分别记账，WER 改善不能推出所有实际口音或延迟改善。

### [Hadamard Updated Transformation](https://arxiv.org/html/2409.13501v1)

[当日原榜 New #251](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item251)。§3.1–3.3 构造直接更新及由 Hadamard 形式实现的更新分支。§4 Tables 1–3 在 RoBERTa-large／GLUE 与 GPT-2 medium／E2E NLG 比较 LoRA 等方法，FLOPs 表中也区分新增及基础计算。算法 FLOPs和可学习参数不代表设备上的实测训练或部署延迟。

### [Infini-Channel Mixer](https://arxiv.org/html/2409.13530v1)

[当日原榜 New #263](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item263)。§4 把 long-context 多变量信息通过有限压缩记忆补给短输入模型。§5 Tables 1–3 在固定三种预测步长和 MOMENT-Tiny 比较不同基本模型，26 个分类数据集上的收益较小；写入压缩记忆有状态碰撞和跨域拟合代价，对任意不规则采样没有结论。

### [YesBut](https://arxiv.org/html/2409.13592v1)

[当日原榜 New #293](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item293)。§3–5 依次说明选图、人工标注、2D/3D合成，再比较三个子任务；Table 1 对照有无文字、子图与风格覆盖，Table 3 是检测，不可代替解释或补图效果。语言文化条件与采样控制限制跨域。

### [MaPPER](https://arxiv.org/html/2409.13609v1)

[当日原榜 New #300](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item300)。§3.2–3.5 将语言先验、局部卷积 adapter 和跨模态交互区分训练。Tables 1–3 用 RefCOCO/+/g 比较定位及同 DINO-B 下的参数适配，再对局部分支消融。含预训练见过同域数据的行单列，参数占比不等任何端到端速度或数据泛化认证。

### [Fine-grained Hallucination Evaluation](https://arxiv.org/html/2409.13612v1)

[当日原榜 New #301](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item301)。§2 给 Davidson Scene Graph 的实体层级与问答生成，§3 Tables 2–3 给 MSCOCO／Foggy 下覆盖和结果，§4.2 消融场景图设计；生成的标注跟随输入图像或文字质量，无法把得分直接当任意实际可见物体的真值。

### [Transformers in Uniform TC0](https://arxiv.org/html/2409.13629v1)

[当日原榜 New #308](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item308)。§3 的 arbitrary-precision average-hard attention 结果和 §4 的 polynomial-precision softmax attention 不共用一条数值论证。§4 中表示宽度与有界电路深度共同限定结论，Table 1 汇总既有与本作界。§5 另外以近似误差和分类 margin 覆盖 exact-softmax 的子类，§6 讨论现实位宽界限。该复杂度类不是 GPU 块调度或自动增大深度的速度保证。

### [Beyond Accuracy Optimization](https://arxiv.org/html/2409.13641v1)

[当日原榜 New #311](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item311)。§3.1–3.5 定义分布/区域与混合项和语言目标接口；§4 Tables 1–3 区分训练基线、宏平均与数学错误切片。不同模型指令训练和 pretraining 来源混杂，单一对照有证据的损失差不能泛化到全模型或实际生成稳定性。

### [OLiVia-Nav](https://arxiv.org/pdf/2409.13675v1)

[当日原榜 New #328](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item328)。PDF v1 §§III–IV、Figs.3–4 与消融表比较预设普通室内人流场景下的社会距离、路径和在线设计。按数据条件区分真实人流采集与模拟训练基线，离线更新、在线经验和运动控制并非同一执行环。有限轨迹和人的运动分布只支持原实验，不能证明任意人群安全或适应全新机器人。

### [ReMEmbR](https://arxiv.org/html/2409.13682v1)

[当日原榜 New #331](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item331)。正文记忆构建以定位和时间配合视频描述及向量检索，问题发出后再工具化定位。NaVQA 是七段采集序列的 210 条问题，来源明确限定存在唯一答案的实验；开放部署可能多解或有新旧冲突。外部定位误差、时间语义、存储和调用成本必须另核。

### [PrefMMT](https://arxiv.org/html/2409.13683v1)

[当日原榜 New #332](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item332)。问题定义为两条轨迹的成对偏好，允许并列标签，模块将状态/动作及时间交互输入偏好模型。实验在论文控制环境及同人类／合成标注设置对归纳结果比较；单次人类偏好分布既不是可执行动作也不保证安全约束。不同评估者或轨迹长度要求重校准。

### [ContraSim v3](https://arxiv.org/html/2303.16992v3)

[当日原榜 Replacement #397](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item397)。v2 用同维表征为主，而 v3 §3 与 §6.3.3/Table 3 实际分开训练两个 encoder，把不同宽度映入同一比较空间，并保留 FAISS 负样本设置。mean-pooling 在 v2 Appendix A 已比较过，v3 的修订证据限于新加的异宽双 encoder 设置，表示比较由训练的 probe 给出，不能据分值认定未观察样本的表示语义相同。

### [Self-Cascade Diffusion v2](https://arxiv.org/html/2402.10491v2)

[当日原榜 Replacement #441](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item441)。v1 §§4.2–4.3 已分别定义无微调和训练时间感知特征上采样两条路径。v2 §5/Table 2 独立新增 20k 步全量微调与 LoRA-R4 对照，原上采样训练行仍为 10k 步，图像/视频主干和评测不同。模型复用的计算费用与少量训练参数分别计，不能由某高分辨率图推出任意视频或设备成本下降。

### [Efficient Algorithms for Empirical GDRO and Beyond v2](https://arxiv.org/html/2403.03562v2)

[当日原榜 Replacement #447](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item447)。v1 已含 empirical GDRO 的分组降方差及 MERO 的 ALEM 结构。v2 §§5、6.3/Fig.2 对加异质扰动的 CIFAR-100 比较 max excess empirical risk 对随机梯度计算量，训练与测试分报。最坏绝对风险与对各组最低可达风险求差使用不同目标，组最优值与二阶段估计的成本必须计入。此处量的是梯度调用次数，不能推得端到端墙钟或非凸神经网络保证。

### [Neural Slot Interpreters v2](https://arxiv.org/html/2403.07887v2)

[当日原榜 Replacement #450](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item450)。对照 v1 先把 slot 对 visXML 的多属性匹配作为既有机制。v2 §§4–5 与 Appendix D.1.2/D.1.3、D.2.4 细分 slot 数变化、COCO 属性和 retrieval 证据，Appendix E 的检测使用域在 v1 已有，不能归入新增。不能将 DINO 的共同改动、监督粒度和视觉场景一起归为单一 slot 机制，也无显式世界状态持久性证明。

### [Latxa v2](https://arxiv.org/html/2403.20266v2)

[当日原榜 Replacement #464](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item464)。v1 §5.3 已有 LM Evaluation Harness 和 GPT API 不同打分。v2 Appendix B/Table 8 新增 Elasticsearch n-gram 审计，按题长分位报告，手工复核 QNLI Wikipedia 语境等。一致的是有词段重叠，题干或答案可能没有一起出现，且释义泄漏不受同一检验保证。未发现 Harness 当日自身机制变动。

### [User-Reported Scenarios v3](https://arxiv.org/html/2404.13940v3)

[当日原榜 Replacement #473](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item473)。v2 的样本来源、主/次意图与服务结果继续作为背景。v3 §4.5 和附录 D.3 的新增是独立两两人工判断及注明所评服务模型快照。分开用户历史满意度和具体回复的两两判断；GPT-4 judge、原来源服务分布及语言覆盖影响评估，不用 Pearson 当跨模型长期排序。

### [RAEE v2](https://arxiv.org/html/2405.15198v2)

[当日原榜 Replacement #484](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item484)。v1 已有输入近邻近似退出层分布；v2 §4 Table 1 和 Fig.3 分列八个 GLUE 任务结果与其中四项延迟，另在 Appendix/Table 6 按编码器／解码器骨干给退出层，Tables 8–9 对 T5-Large 的 CALM/FREE 多一组可辨比较。检索本身和状态储存有成本，分类模板和固定短输出不能证明任意长自回归生成曲线。

### [Nymeria v2](https://arxiv.org/html/2406.09905v2)

[当日原榜 Replacement #495](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item495)。v1 已有多设备时空对齐、三类动作叙述、38.6/207/196 小时统计及 VQ-VAE 消融。v2 §§3–4/Fig.6 把不同粒度的层级叙述具体联到样本，报告三个任务的平均片段长度 5/5/30 秒。共用外部信号及可选无线接收在 v1 §3.1 已明示。新增标注证据与既有采集能力分开，不能由对齐推到新场所动作真值。

## 5. 缺口与下一步

[当期来源、筛选和版本记录](../_sources/daily-20240924/DISCOVERY.md)保留原榜时间界、首证、主要排除及已完成的版本对照。

**本窗终态保留项。** OpenAI Research、Anthropic、Google Research、FAIR、智谱旧 Research、Seed 未返回的分页差额、ERNIE、MiniMax 仍缺 §2 所列具体历史清单。只有同一官方入口可定位当期目录、带有可核公开日的具名原文或同一工件得到有日期的原始证据时，定点重开相应缺口。混元全源和同身份维持既有用户停止；已明确触发验证阻断的 Google/OpenReview 材料维持原身份停止。保留范围不用于正面证据、评分、Books 或无遗漏断言。

**跨日定位。** NVIDIA 51B 的原文页日期字段 09-23T16:41:34Z 对应北京时间翌日；[HF 主支](https://huggingface.co/api/models/nvidia/Llama-3_1-Nemotron-51B-Instruct/commits/main) 的预置时间不能代替公开日。CogVideoX #336 的合并 09-24T10:28:05Z 与 Qwen2-VL 72B AWQ 的 09-24T06:06:32Z padding 修订已交次日独立核验。OpenAI Verdi 也在次日起算，入口是一份用户案例，是否有机制增量另判断。

## 6. 复核

复核者：`/root/week_acceptance`（报告非作者，终审）。首批准入、Ch36 写前和实际写后复用非作者 `/root` 的检查。

结论：通过

- 独立读回 14 个固定来源及 2 个按需补检入口，重算相邻原榜的 317/61/243 → 338/48/225 与窗内复验的字节身份。按当期日程与具名注册记录确认日期，题名筛为主题入口，未把 611 个身份视为逐项审阅队列。核对 CogVideoX #336 的早分支补丁与次日合并、NVIDIA 51B 原文章的次日归属、DeepSeek #89 的同一公开文档补丁。
- 检查校准和全部 41 个保留家族的事件、原件和必要图表／实现范围。对读 9 个原拟 arXiv 修订的前后精确版本，JourneyBench 旧附录已有同一数字，移至具名排除。缩窄 ContraSim、Self-Cascade、Nymeria、Neural Slot Interpreters 和意图评估的新增证据，另校正两套视角样本量的不一致、AQA 实验位置和 PrefMMT 成对标签。
- 复核具名安全／修订／纠错排除及撤回原页，包括 R423、R435、R552 当日撤回，R497 只修订数据规模，以及 R396、R429、R457、R546、R550、R575、R578 的范围、差分或同家族证据。分层抽核至少 10 个普通排除，含 New #1/#60/#73/#77/#78/#182/#212 和 Cross #344 等，交叉检查固定机构日期邻接。宽表其余普通无关条目未逐篇复核；已停止身份按封存记录，不再访问。
- 复核唯一书稿差分及前后邻段。对照写前 SHA256 `e4f32d5bb9ce09ae1774cf608edfbe0191b47f1ceab619bfd27a0a2e3568a161`，Ch36 只新增一段，既有局部更新与聚合承载两项已有覆盖。Git index `76918289ed2c663b33dadd083e9b39e02bdd8ceb` 未变。V3 格式、相对链接、Git 工作区及暂存区空白校验通过。§5 外部保留已隔离，本窗无其他可执行事项。
