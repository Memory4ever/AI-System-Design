# Daily Research — 2024-09-13

**规范：** V3
**窗口：** 2024-09-12 ～ 2024-09-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:51:44+08:00

## 1. 结论

北京时间 09-12 的 arXiv 原榜为 322 New、52 Cross、238 Replacement。全窗筛选后保留 41 个材料家族，22 项深入、18 项标准、1 项关闭。NotebookLM 的产品公告落在本窗起点，DataGemma 分开查询成功与条件正确，ALOHA Unleashed 的数据覆盖和动作学习目标有受控反例。CogVideo 与 Qwen2-VL 只采用当窗确认的工程工件，OpenAI o1 正式公开归下一日。FreeRide 实际增补 Ch38 的空档出借和并发边界，已完成独立写前与写后复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [发布原文](https://openai.com/index/introducing-openai-o1-preview/)的美国日标与 [SDK 1.45.0 的公开时间](https://github.com/openai/openai-python/releases/tag/v1.45.0)、[OpenAI 同期公开公告](https://twitter.com/OpenAI/status/1834278217626317026)区分。 | 已检查 | 公开事件属北京时间 09-13；当前 RSS 的报时字段不单独作为早日公开证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[API 日志](https://platform.claude.com/docs/en/release-notes/overview#september-10-2024)的 09-04／09-10／10-03 相邻节点，加 [09-12 12:30Z 当期新闻目录](https://web.archive.org/web/20240912123001id_/https://www.anthropic.com/news)。 | 受阻 | 当期目录证 Workspaces 已可见，首日仍跨越先前日界。目录仅截至 12:30Z，日界后段完整目录未恢复。 |
| SRC-GOOGLE-AI | [NotebookLM 公告](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)、[DeepMind 原文](https://deepmind.google/blog/advances-in-robot-dexterity/)、[Publications p4](https://deepmind.google/research/publications/page/4/)、[Google Research 2024](https://research.google/pubs/?category=2024)与 [Gemini API 日志](https://ai.google.dev/gemini-api/docs/changelog)定点。 | 受阻 | 找到三个具名正项，Google Research 年筛未给逐条公开日，非完整原日档。 |
| SRC-META-AI | [当期前 FAIR 回放](https://web.archive.org/web/20240901044154id_/https://ai.meta.com/research/)、[AI Blog p10](https://ai.meta.com/blog/?page=10)显示 08-29→09-18，[官方工程 09 月档](https://engineering.fb.com/2024/09/)的 09-10 冷却项目按实际日界在前日且属 HVAC。 | 受阻 | FAIR 目标窗口完整研究目录未恢复。 |
| SRC-QWEN | [官方 Blog p6](https://qwenlm.github.io/page/6/) Qwen2-VL 08-29→Qwen2.5 09-19；[模型兼容说明](https://github.com/QwenLM/Qwen3-VL/commit/264995.patch)和 [vLLM v0.6.1 精确公开包](https://github.com/vllm-project/vllm/releases/tag/v0.6.1)定点。 | 已检查 | 只采用本窗可安装的 Qwen2-VL 后端版本，不重计模型首次和 vLLM 周级其它变化。 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/)、[V2.5 模型发布历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)定点核目标日及相邻。 | 已检查 | 原权重既有，未识别本窗独立模型、协议或 tokenizer 发布正项。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[平台旧更新](https://platform.moonshot.cn/docs/changelog)、[MoonshotAI](https://github.com/MoonshotAI)及具名 Mooncake 时段。 | 受阻 | `$web_search` 只有 2024-09 月级身份，无精确 API 上线日；既有验证停止不触碰。 |
| SRC-TENCENT-HUNYUAN | 用户停止整源与同身份；未访问。 | 受阻 | 仅用户明确恢复且原入口可用后重开。 |
| SRC-ZAI | [Research p2](https://www.zhipuai.cn/zh/research?page=2)、[官方当期公告](https://www.zhipuai.cn/en/news/69)、[发布说明](https://docs.z.ai/release-notes/new-released)与 [CogVideo 三个具名 PR](https://github.com/zai-org/CogVideo/pull/272) 的公开字段和 patch。 | 受阻 | CogVideo 可验证同日工件，GLM-4-Plus 展示与清言产品不等训练或模型工件首次；旧研究日档未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[2024 公开论文](https://seed.bytedance.com/en/public_papers)的论文及博客 API 读 page_token 0/20/40/60；核 Seed-Music 精确正本角色。 | 受阻 | 论文 47/52，博客 2/31，后页不足，不推断当天无其它发布。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)和 [PaddlePaddle/ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases)限定 2024-09，近年档与 3.0/4.5 远邻不填本日。 | 受阻 | 未恢复当期官方逐日列表或可定日具名原文。 |
| SRC-XIAOMI-MIMO | [组织与首份报告](https://arxiv.org/abs/2505.07608v1)始于 2025。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent 技术 Blog](https://agent.minimax.io/docs/techblog)、中英文 news p9/10 与 [Video-01 原告](https://www.minimax.io/news/video-01)定点。 | 受阻 | 08-31 产品首告不作 09-12 技术增量；历史目标日目录未恢复。 |
| SRC-ARXIV | [目标当期原榜](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new) 322 New、52 Cross、238 Replacement。四份有效目标日捕获字节一致。 | 已检查 | 来自同一原榜的精确材料及重大版本差分作有界筛选，结果和排除见附件。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [NotebookLM Audio Overview](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/) | 2024-09-12 | 把导入的资料变成可下载的双人音频讨论，为原有文档界面增加批式生成路径。1 + 2 + 1 = 4 | 已关闭 | 仅报告：产品输出与访问限制，架构、训练及引文忠实证据未披露。 |
| [SAN 让前层特征参与下一层 PEFT](https://arxiv.org/html/2409.06706v1) | 2024-09-12 | 以逐通道缩放和层间特征融合改变低维适配支路，需分别检验层间保留和本层调制。2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用受测视觉骨干的适配消融。 |
| [PingPong 分开用户模拟与自动评分](https://arxiv.org/html/2409.06820v1) | 2024-09-12 | 拆开聊天交互和评判身份，比较自动指标与两种语言的人类评分。2 + 2 + 1 = 5 | 标准完成 | 仅报告：所测角色会话与评委组合的局部验证。 |
| [研究问题抽取的评委流程](https://arxiv.org/html/2409.06883v1) | 2024-09-12 | 通过有定位的人工评分对照检查模型评价自身，区分提示步骤扩充与训评分器。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部文本提取评价协议。 |
| [FreeRide 按训练空泡借出 GPU](https://arxiv.org/html/2409.06941v1) | 2024-09-12 | 同时以活跃阶段的时间余量和空闲显存挑选能在空档内推进的附加作业，区分迭代边界和进程暂停。3 + 3 + 2 = 8 | 深入完成 | 整合 `TRAIN-PIPELINE-PARALLEL` [Ch38 Bubble 从哪里来](../../../../books/part-04-training-system/38-pipeline-parallel.md#bubble-从哪里来)，已实际写入并独立写后复核。 |
| [算法推理中允许多个合法解](https://arxiv.org/html/2409.06953v1) | 2024-09-12 | 分开输出是否合法、解的多样性与搜索覆盖，直接测单标签训练的读出偏差。2 + 2 + 2 = 6 | 标准完成 | 仅报告：只支持受测图算法及采样协议。 |
| [代码偏好训练的样本筛选](https://arxiv.org/html/2409.06957v1) | 2024-09-12 | 把偏好训练优化器与错误奖励下的样本选择分开，检查代码任务间迁移。2 + 2 + 1 = 5 | 标准完成 | 仅报告：只涵盖公开良性代码生成和作者奖励假设。 |
| [扩散采样的训练数据保护对照](https://arxiv.org/html/2409.07025v1) | 2024-09-12 | 在生成时加入防御性规则，并分开比较近邻距离、图像质量和防御信号。2 + 2 + 2 = 6 | 深入完成 | 仅报告：采用防御性质量取舍，布置依作者模型与数据。 |
| [指令训练按类别相互影响配比](https://arxiv.org/html/2409.07045v1) | 2024-09-12 | 在训练样本量受限时，用受控类别比较指导比例和课程次序。2 + 2 + 2 = 6 | 标准完成 | 仅报告：解释受测 SFT 指令人口的配比，不推广通用处方。 |
| [先把端侧未结构化内容变成指令](https://arxiv.org/html/2409.07136v1) | 2024-09-12 | 处理联邦指令数据缺失，通过 few-shot 合成与检索样例选择核差额。2 + 2 + 1 = 5 | 标准完成 | 仅报告：局部端侧数据配方，隐私不由未集中数据自动保证。 |
| [GSA 的有门控有限槽位](https://arxiv.org/html/2409.07146v1) | 2024-09-12 | 把键到槽位与槽位到输出分成两次递推，中间在有限槽上归一化。3 + 2 + 2 = 7 | 深入完成 | 仅报告：有限记忆读写与精确长拷贝的具体对照。 |
| [Mamba Policy 的视觉条件与动作混合](https://arxiv.org/html/2409.07163v1) | 2024-09-12 | 把带噪动作、点云观察与状态条件连到受控混合 SSM 策略。2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者的普通模拟控制任务和轻量模型实例。 |
| [PiTe 让视频语言同时读像素与时间](https://arxiv.org/html/2409.07239v1) | 2024-09-12 | 把追踪点与指代表达掩码放到不同监督，核两种任务是否互补。2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用作者所测模型尺度与视频任务。 |
| [视觉输入端的防护与正常任务成本](https://arxiv.org/html/2409.07353v1) | 2024-09-12 | 将防御性视觉编码变更与下游语言参数隔开，比较正常和防御评价的变化。2 + 2 + 2 = 6 | 深入完成 | 仅报告：只采用守方防护结论及适用边界。 |
| [人为与模型生成的文本评价检查项](https://arxiv.org/html/2409.07355v1) | 2024-09-12 | 在评委做出判断之前固定属性和检查项，对比谁提出检查项如何改变结果。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测人群和评价任务，不采用模型可替人工。 |
| [CoMM 对比联合表示而非单模态成对](https://arxiv.org/html/2409.07402v1) | 2024-09-12 | 为跨模态独有信息与协同信息增加可控诊断，区别单纯跨模态对齐。2 + 2 + 2 = 6 | 标准完成 | 仅报告：表示分类与同预算对照，部分任务仍限评测设置。 |
| [NVRC 让视频网络参数与码率一起计价](https://arxiv.org/html/2409.07414v1) | 2024-09-12 | 特征网格、解码网络参数和熵模型共享压缩预算，比较码率与重建。2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频编码器实例及率失真评测分册边界。 |
| [Agent Workflow Memory 的在线与离线归纳](https://arxiv.org/html/2409.07429v1) | 2024-09-12 | 把成功经验变成带变量的可复用子程序提示，而非重放整轨迹。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)：原始轨迹、带参抽象和当前授权分别验证。 |
| [SALMon 的声学一致和语义对应评价](https://arxiv.org/html/2409.07437v1) | 2024-09-12 | 让同文本声学变化与跨文本声学一致分别作为可检查对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用普通声学测量和受测音频生成条件。 |
| [SUPER 的复现实验结果与过程里程碑](https://arxiv.org/html/2409.07440v1) | 2024-09-12 | 在普通研究仓库上把成功执行、过程证据和目标结果交给不同评分。2 + 2 + 2 = 6 | 深入完成 | 仅报告：只采用公开良性沙盒任务的评价分工。 |
| [Google ALOHA Unleashed 的示范覆盖与学习目标](https://aloha-unleashed.github.io/assets/aloha_unleashed.pdf) | 2024-09-12 | 相近模型规模与相同任务示范下，扩散损失和动作块 L1 对杂乱布料的效果不同，半量示范对简单与困难分布的影响也不同。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测良性操纵与数据范围。 |
| [CogVideoX 公开 I2V 草稿与修正抽帧](https://github.com/zai-org/CogVideo/pull/272) | 2024-09-12 | 同家族 I2V 训练草稿首次可定位公开，SAT 短视频分支恢复有效步长，并区分早期失败修补和合并重复。重要修订，不重复评分 | 深入完成 | 仅报告：版本训练接口、抽帧纠错与既有旁路。 |
| [Qwen2-VL 可安装的 vLLM 后端版本](https://github.com/vllm-project/vllm/releases/tag/v0.6.1) | 2024-09-12 | Qwen2-VL 的已知 fork 路径落到正式后端包，新增确切兼容入口。重要修订，不重复评分 | 深入完成 | 仅报告：部署依赖以精确版本为限。 |
| [信息抽取的有效评分与边界](https://arxiv.org/html/2305.14450v2) | 2024-09-12 | 换用 GPT-4/3.5 后重核频率、顺序和错误类型，并补三类提示的干预对照。重要修订，不重复评分 | 深入完成 | 仅报告：同任务、同标注和模型的局部评价。 |
| [AQLM 修正索引多码本的模型大小估算](https://arxiv.org/html/2401.06118v4) | 2024-09-12 | 把每组 M 个索引的位数计入存储账，防止按一码本成本解释多码本比较。重要修订，不重复评分 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)：码本、索引、尺度和布局分账，公式纠错留版本证据。 |
| [Temp-LoRA 的活动 v3 长输出证据](https://arxiv.org/html/2401.11504v3) | 2024-09-12 | 长输出将较早生成文本的局部更新计入临时参数状态，并单列成本和叙述一致性。重要修订，不重复评分 | 深入完成 | 仅报告：活动 v3，较早撤回版本不作基线。 |
| [CriticEval 把反馈能力与评审来源拆开](https://arxiv.org/html/2402.13764v4) | 2024-09-12 | 更新评价角色、模型与人工反馈基线，区分意见、比较、纠正、元反馈四类评价。重要修订，不重复评分 | 深入完成 | 仅报告：受测批次的人工与模型评审协议。 |
| [NeoMem 对器件级采样和页迁移的补充验证](https://arxiv.org/html/2403.18702v2) | 2024-09-12 | 加入分拆迁移流量、显式 profiler disable 与 THP 控制的对照，刻画装在 CXL 控制器上的 profiler 到 OS 收益的边界。重要修订，不重复评分 | 深入完成 | 仅报告：CPU 附连 CXL 实验，不等 GPU 层次。 |
| [ICL 回归的配置与任务边界](https://arxiv.org/html/2404.07544v3) | 2024-09-12 | 新版增加五个实际数据集与实验成本记录，限定何时局部数值预测看来有优势。重要修订，不重复评分 | 深入完成 | 仅报告：受测文本读数、训练数据量与标签格式。 |
| [MME-RealWorld 新增 Qwen2-VL 对照](https://arxiv.org/html/2408.13257v2) | 2024-09-12 | 24→25 个开源模型使高分辨率、中文和 OCR 的局部对照可重估，而任务分布仍固定。重要修订，不重复评分 | 深入完成 | 仅报告：准确率取决于受测语言、原图和具体子集。 |
| [Ferret 的期望收敛证明修订](https://arxiv.org/html/2409.06277v2) | 2024-09-12 | 证明末段恢复对随机训练轨迹取期望，避免把随机收敛表述成逐次保证。重要修订，不重复评分 | 深入完成 | 仅报告：附件证明更正，同族随机投影和实测沿用前日。 |
| [DataGemma 的统计数值插入和查表问答](https://docs.datacommons.org/papers/DataGemma-FullPaper.pdf) | 2024-09-12 | 区分输出中待查询的统计数值与先取表后生成，分别统计查回率、可比数字的正确性和回答所获支持。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，限原统计库和问题。 |
| [AEGIS v2 澄清防御性审核的标注单位](https://arxiv.org/html/2404.05993v2) | 2024-09-12 | 明确单元属于整个对话，不能把原评测数值当独立 prompt 与 response 风险判定。重要修订，不重复评分 | 深入完成 | 仅报告：仅采用防守评审的度量边界。 |
| [SVDD v2 说明单步候选与系统批的不同资源约束](https://arxiv.org/html/2408.08252v2) | 2024-09-12 | 在既有奖励引导分支上拆开每样本候选数与系统批次大小，描出这两种近似的资源边界。重要修订，不重复评分 | 深入完成 | 仅报告：限普通图像和论文中的计算分析。 |
| [接触动力学的隐式微分与求解费用](https://arxiv.org/html/2409.07107v1) | 2024-09-12 | 给几何碰撞、接触求解及相应 Jacobian 各自接口，比较解析与有限差分的成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通仿真与逆问题的机制，保接触和处理器前提。 |
| [StereoCrafter 的深度几何与遮挡补全](https://arxiv.org/html/2409.07447v1) | 2024-09-12 | 保可解释的视差投影，将遮挡缺口交给视频生成，并对长视频重叠和高分辨分块判边界。2 + 2 + 1 = 5 | 标准完成 | 仅报告：受测单目的合成立体画面，不证明深度真值。 |
| [PointFlowMatch 的点云观测与旋转表示](https://arxiv.org/html/2409.07343v1) | 2024-09-12 | 把 flow matching 学动作路径与点云观察、姿态表示、解码预算分别做对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测台架的模仿学习结果。 |
| [DIP 对低秩提示的训练约束消融](https://arxiv.org/html/2312.10813v3) | 2024-09-12 | 新增奇异值目标、排序惩罚和矩阵分解三种信息密度控制的同基准比较。重要修订，不重复评分 | 深入完成 | 仅报告：CLIP 持出类别和受测低样本设置。 |
| [MoPE 的提示空间与视觉骨干比较](https://arxiv.org/html/2403.10568v2) | 2024-09-12 | 分开测共享/私有映射宽度和 ViT 骨干，缩小少量提示和可迁移的关系。重要修订，不重复评分 | 深入完成 | 仅报告：有限多模态融合及其实际提示预算。 |
| [EXTRACT 的离散技能在固定台架上的新评价](https://arxiv.org/html/2406.17768v2) | 2024-09-12 | 在离线轨迹抽出技能后新增真机装配及聚类基线，分开技能表示与实际动作控制。重要修订，不重复评分 | 深入完成 | 仅报告：受测家具单腿台架及既有示范。 |
| [无框图像合成补尺度融合与身份对照](https://arxiv.org/html/2409.04559v2) | 2024-09-12 | 在既有预测位置和尺寸分支上新增多尺度表示聚合与身份保留对照。重要修订，不重复评分 | 深入完成 | 仅报告：受测对象合成图，不把局部身份指标作事实。 |

## 4. 证据与知识整合

### [NotebookLM Audio Overview](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)

官方页 `datePublished=2024-09-11T16:00:00+00:00`，北京时间恰为 09-12 00:00。本日保留文档到可下载双人音频的产品入口，发布原文同时列英语、长资料可等数分钟、初期不可中断、可能出现不准确描述。音频围绕用户资料及其连结，原文没有说每句话都回链且事实已核，也没有给端到端延时、TTS 架构或模型内部实现。将输出、守方证据和生成配置分开，Books 留原通用论点。

### [SAN 让前层特征参与下一层 PEFT](https://arxiv.org/html/2409.06706v1)

[目标榜 New #2](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item2)。§3.2 将层间状态与当层可学习缩放连接。§4.2–4.4 Table 1 和消融分开比较跨层融合与当层调制，绑定 FGVC/VTAB-1k、ViT-B 及作者配置。额外支路增加状态读写，并未证明 LLM 相同 rank 或任意冻结主干都增益。

### [PingPong 分开用户模拟与自动评分](https://arxiv.org/html/2409.06820v1)

[目标榜 New #49](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item49)。§3.3–3.4 比较同模型同时询问/评分和角色隔离的版本，§§4–5.1 Tables 1–2 在英语 250、俄语 265 切片核与人类分数的 Spearman。相关强度随模型、语言、角色规则变化，不等实际用户效果、客观角色身份或其他对话安全。

### [研究问题抽取的评委流程](https://arxiv.org/html/2409.06883v1)

[目标榜 New #71](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item71)。§§3.3–3.4 标注不是问题抽取模型的生成真值，§4 比较不同流程和评分器，增加步骤改变推理预算，评分器训练可能学习特定标签规范。只支持该问题提取和评价场景，未证明更长评价流程普遍准确。

### [FreeRide 按训练空泡借出 GPU](https://arxiv.org/html/2409.06941v1)

[目标榜 New #89](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item89)。§§2.2–3.3、§§4.1–4.5 由插桩训练通告空泡，profile 记录内存和单步时间。迭代 side task 只能在可结束的一步前考虑剩余时间；只停 CPU 的 imperative 路径不能抢占已启动的异步 CUDA kernel，资源超限仍可能发生。MPS 在作者框架内限制显存，不等任意隔离机制。§6 对比 DeepSpeed 1.2/3.6/6B 时副任务的完成量和主训练反退，作者把独立低档 GPU 价格换算成成本。§6.1.1 指四张 48GB RTX 6000 Ada 的主机，§6.1.3 又把四阶段写成单 RTX 3080 的 Server-II，不能把准确主机身份给所有测点；不外推价差、净省或线上时延。[Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#bubble-从哪里来)保留 stage 空档的显存／剩余时间准入、CPU 停止与已发 kernel 的边界、宽限与主训练回退。

### [算法推理中允许多个合法解](https://arxiv.org/html/2409.06953v1)

[目标榜 New #97](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item97)。§3 的 Bellman-Ford 和 DFS 不是同一输出空间。Table 1 以 5 次采样统计 distinct valid，Table 2 给 5 次运行的精度和波动。部分多解采样的准确率弱于最可能前驱，说明合法性与覆盖须单计，不能由多样性推求解稳定。

### [代码偏好训练的样本筛选](https://arxiv.org/html/2409.06957v1)

[目标榜 New #100](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item100)。§§3–5 说明筛样规则、所学奖励与执行测试是不同环节。Tables 1–3 的相关性、题库成绩和策略成本不是一条因果链，删样本改变训练分布并可能遗漏难例。结果限公开普通编程任务、作者模型、奖励与预算。

### [扩散采样的训练数据保护对照](https://arxiv.org/html/2409.07025v1)

[目标榜 New #136](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item136)。§3 的分类保护信号只在作者假设下引入采样约束，§4.1–4.2 比较近邻统计和生成质量。样本量、特征空间和校准分布改变结论；减少图像相似度不能认证差分隐私、删除已学信息或实际安全。这里只取守方目标与质量边界。

### [指令训练按类别相互影响配比](https://arxiv.org/html/2409.07045v1)

[目标榜 New #144](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item144)。§2 按类别标签估计加入不同指令的有限增量，§3 分开处理总样本配比和按依赖顺序放入训练。Table 3 的诱导关系取决于类别和底座，扣除标注、数据选择及有限预实验。不能从同一模型的一阶效果推出一般指令依赖图。

### [先把端侧未结构化内容变成指令](https://arxiv.org/html/2409.07136v1)

[目标榜 New #181](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item181)。§§3.1–3.2 将文本转成结构化示例，再在本地更新可聚合 adapter。§4 Table 1 不同任务分开，Table 2 的检索选择只在 HotpotQA 窄验证；合成质量、算力与域偏差一起影响收益。只采用实验中普通知识/数学数据对照。

### [GSA 的有门控有限槽位](https://arxiv.org/html/2409.07146v1)

[目标榜 New #186](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item186)。§§2.2–3.3 把 ABC 写为两次线性分支，中间 softmax 按有限槽做选择，门控决定各槽既有状态消退；分块实现是训练执行选择。§4 Tables 2–4 和局限分开 340M 消融、7B T2R 适配、受测长任务和码级读取，复制类 phonebook lookup／needle 落后于 Transformer，不能由固定状态或 recall 结果认证任意长上下文。

### [Mamba Policy 的视觉条件与动作混合](https://arxiv.org/html/2409.07163v1)

[目标榜 New #195](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item195)。§§3–4 Fig. 2 的点云特征和动作是两路接口，Figures 4–5 比较成功率、训练历史和不同预测长度。Adroit/MetaWorld/DexArt 的结果绑定仿真动作和观测，对照会改变 block 和参数，减少理论参数或计算不是端到端机器执行加速。

### [PiTe 让视频语言同时读像素与时间](https://arxiv.org/html/2409.07239v1)

[目标榜 New #227](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item227)。§§3–4 定义指代分割和点轨迹的角色，§5 Tables 3–5 比较 Vicuna 7B/13B、指令调优与不同监督。动态轨迹质量依赖可见性和读出协议，相关任务胜负不等通用世界模型、闭环可行动作或推理等价。

### [视觉输入端的防护与正常任务成本](https://arxiv.org/html/2409.07353v1)

[目标榜 New #275](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item275)。原稿守方方法与结果核对冻结语言部分和视觉侧适配，报告分别绑定作者任务与评价器。不同阈值、模型族、正常图像表现和部署条件仍需独立验证。只采用防御测量和能力成本边界，不从测试结果推导安全保证。

### [人为与模型生成的文本评价检查项](https://arxiv.org/html/2409.07355v1)

[目标榜 New #276](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item276)。§§3.2–3.5 区分属性发现、清单制作和判分，§5.1 Table 2 按内在质量和外部一致拆开。用清单改变了提示长度、控制和评分方式，受试专家与任务人口不可忽略，观察结果不是任意任务评分正确性。

### [CoMM 对比联合表示而非单模态成对](https://arxiv.org/html/2409.07402v1)

[目标榜 New #294](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item294)。§§3.1–3.3 对融合后同样本视图做对比，Appendix D Table 7／Figure 2 的 Trifeature 诊断和 §4 Table 1 的真实 MultiBench 任务分别测协同、冗余与独有信号。受控诊断并不转移到任意缺模态或长程消费，不能用单个数据集代表信息分解的普适定理。

### [NVRC 让视频网络参数与码率一起计价](https://arxiv.org/html/2409.07414v1)

[目标榜 New #299](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item299)。§3.1–3.4 分开量化网格、层参数及熵模型后再做率失真优化。§4 Figure 3/Table 1 需把 RGB 4:4:4 与其他颜色口径、源片和码率区间分开，逐片拟合的训练时间、实际码流及解码资源也要计入。只取该神经表示压缩路径。

### [Agent Workflow Memory 的在线与离线归纳](https://arxiv.org/html/2409.07429v1)

[目标榜 New #306](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item306)。§§2.2–2.3 将轨迹归纳成带描述和抽象位置/参数的工作流。在线版本按测试题流用成功判断积累记忆，离线用已知示例；§§3–4 Table 1–2 以及格式消融只在 WebArena/Mind2Web 条件比较。在线流、任务顺序和自动成功判断参与口径。抽象提示不会替代目标页面状态、用户授权或隔离的执行验证。

### [SALMon 的声学一致和语义对应评价](https://arxiv.org/html/2409.07437v1)

[目标榜 New #309](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item309)。§III–V Tables I–II 区分声学一致与语义/声学的适配，作者比较真实与变换样本的模型概率并做人工核验。合成语句与背景条件的难度依数据制作；分数不能替代开放环境听感、内容事实或对声音身份的认证。

### [SUPER 的复现实验结果与过程里程碑](https://arxiv.org/html/2409.07440v1)

[目标榜 New #310](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item310)。§3.1–3.4 对 Expert、Masked 和自动任务保持不同证据权限：前两类有专家可复现结果和过程里程碑，自动子集只有 Script-Executed。§4 比较同输入下的环境、阅读、修改与执行失败。环境和依赖版本参与结论；已运行脚本不能推目标数字或迁移至其他系统。


### [Google ALOHA Unleashed 的示范覆盖与学习目标](https://aloha-unleashed.github.io/assets/aloha_unleashed.pdf)

[DeepMind 当日发布](https://deepmind.google/blog/advances-in-robot-dexterity/)给独立 ALOHA 正文和原标签，DemoStart 则已有前日 arXiv 公开。原稿 §4.3 Tables 2–3 中，同 ShirtMessy 的 8,658 示范与相近规模配置，diffusion 70%，ACT L1 25%；模拟 DoubleInsertion 在 XS-LowRes 上 diffusion 48±2、L1 58，方向相反。保半量数据在 Easy 85% 对全量 75%、在 Messy 20% 对 70% 的条件分裂，不能从一个场景判通用损失选择、样本规模或故障恢复能力。

### [CogVideoX 公开 I2V 草稿与修正抽帧](https://github.com/zai-org/CogVideo/pull/272)

[#272 REST](https://api.github.com/repos/zai-org/CogVideo/pulls/272) 02:12:13/20Z 开／合。其 [patch 1/3](https://github.com/zai-org/CogVideo/pull/272.patch) 就是早期作者提交 `b43951a`，可确证本窗已有公开 PR。SAT 让带噪首帧单独走 VAE 并拼接时序中第一位置，其他槽补零，两条引导分支共用该条件；提示增强的单独服务不是这一路权重。只认代码草稿，无权重交付或运行证明。[#275](https://github.com/zai-org/CogVideo/pull/275.patch)纠正上日已公开的短视频 `np.arange`：先取 `max(整数商, 1)` 再当 step。#280 的三个对应补丁含旧失败和逻辑等价纠错，合并进入同族不再计一次。

### [Qwen2-VL 可安装的 vLLM 后端版本](https://github.com/vllm-project/vllm/releases/tag/v0.6.1)

[模型支持 PR #7905](https://github.com/vllm-project/vllm/pull/7905) 08-27 已公开，当窗 00:31:20 BJT 合入；[v0.6.1 REST](https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.6.1) 05:44:44 BJT 发布，发行说明列 Qwen2-VL 支持；[PyPI 0.6.1 元数据](https://pypi.org/pypi/vllm/0.6.1/json)的未撤回 cp38 abi3 wheel 于 06:18:35 BJT 上传。[Qwen README 差分](https://github.com/QwenLM/Qwen3-VL/commit/264995.patch)从 fork 的安装说明改为正式 v0.6.1。只采用实际后端交付的角色；没有运行该历史 CUDA/Transformers 组合，也不以此证明完整视图批处理、线上吞吐或任意模型变体兼容。

### [信息抽取的有效评分与边界](https://arxiv.org/html/2305.14450v2)

[目标原榜 Replacement #402](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item402)。[v1](https://arxiv.org/html/2305.14450v1) §§5–7 已有软硬匹配、频率、关系实体交换与错误分类。v2 换为 GPT-4/3.5，移去 Irrelevant Context 试验，关系主体顺序对照的结论随新比较改变，§8 Table 9 增三种提示干预。Tables 4/7 的分母分别为提示和预测变化。另一个撤回 ID 2409.00369 指向这份 v2，不重算。所测零样本 GPT-4/3.5 与事先构造的格式不能推广所有信息抽取。

### [AQLM 修正索引多码本的模型大小估算](https://arxiv.org/html/2401.06118v4)

[目标原榜 Replacement #427](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item427)。v3/v4 的 Appendix H 对读：每组每码本一个 B-bit 索引，因此索引项由 `d_out*(d_in/g)*B` 修为乘 `M`；码本与输出尺度是另两项。v4 另改算法中间变量的书写。没有用这项更正重算原性能图，也不据参数位数推内核吞吐。

### [Temp-LoRA 的活动 v3 长输出证据](https://arxiv.org/html/2401.11504v3)

[目标原榜 Replacement #428](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item428)。arXiv 版本史标 v1 与 v2 withdrawn，v3 活动。只采用 v3 §§2–3 当前文本：主模型保持，生成区段驱动临时 LoRA 训练，并在请求边界丢弃；PG19 的 PPL 和 GuoFeng 变化分别评价，更新额外开销不可忽略。旧正文撤回，未给逐字或每项测量差额认证；不能替代检索、长上下文硬件成本或改善全部任务。

### [CriticEval 把反馈能力与评审来源拆开](https://arxiv.org/html/2402.13764v4)

[目标原榜 Replacement #439](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item439)。v3 CriticBench 既有四类，v4 §§3–4 Tables 2–7 协议差额包括模型对照、基于人工参考的相关性、反馈调优及 reward model 比较，不能把原任务分类重新称为新机制。dev meta-feedback、人工/机器评分和 test 主表保持分母及证据权限，不以此认证奖励模型独立可靠。

### [NeoMem 对器件级采样和页迁移的补充验证](https://arxiv.org/html/2403.18702v2)

[目标原榜 Replacement #454](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item454)。FPGA 器件侧热页统计与 OS 页迁移已在 v1。容量 1:2/1:4/1:8、CPU profiling 与参数灵敏度已见 v1。v2 §VI-D Figure 13 分列慢层流量与 promotion／demotion，GUPS 明列 profiler disabled 对照，§VI-E Table VI 补 PageRank 的 THP／4KB 页面设置。设备是 16GB FPGA CXL 原型，控制器访问不替代 GPU KV 记录，设备间交织及更大规模未作同配置实测。

### [ICL 回归的配置与任务边界](https://arxiv.org/html/2404.07544v3)

[目标原榜 Replacement #459](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item459)。v2已有线性／非线性回归和适应曲线；v3 Appendices I Tables 9–13 给五个新真实数据对照，Appendix K 补估算成本；Claude 与 unrounded 在 v2 已出现。固定示例采样和 MAE，不能跨尺度合并图中分数。保留人工函数和小样本条件，只说明受测 ICL 数值回归，不证明底座可以无条件执行任意统计估计。

### [MME-RealWorld 新增 Qwen2-VL 对照](https://arxiv.org/html/2408.13257v2)

[目标原榜 Replacement #531](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item531)。v1→v2 从总计 28 到 29 个模型，新增 Qwen2-VL 至 §4 各表；旧版已有另收中文语境的 MME-RealWorld-CN。Qwen2-VL 在所报 OCR 对照领先，与 GPT-4o 及 Claude 在其他判断任务的相对位置不同。保题型、原图分辨率与语言切片，排名不授泛化或统一端侧成本。

### [Ferret 的期望收敛证明修订](https://arxiv.org/html/2409.06277v2)

[目标原榜 Replacement #576](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item576)。v2 Appendix B 在 `19η²T²β−ηT` 项、望远镜和最终最小梯度范数边界恢复对随机迭代的期望；算法与表值未变。上文有关随机性和步长条件仍适用。期望界不授权任何一条训练轨迹、非 IID 分布或设备并发的收敛保证。

### [DataGemma 的统计数值插入和查表问答](https://docs.datacommons.org/papers/DataGemma-FullPaper.pdf)

[作者原公告](https://blog.google/innovation-and-ai/products/google-datagemma-ai-llm/)带时字段为 09-12T13:00:00Z。9 月 12 日原技术稿 Figures 1–3、pp.6–10：RIG 生成待填槽和自然语言查询，再取 Data Commons 的数字和来源；RAG 分解问题，接到数据表后由 Gemini 1.5 Pro 作答。Tables 2–4 中仅约 23%–24% 的 RIG 查询返回统计值。在可比较的 366／114 项里，查回值正确为 57.7%／58.8%，同子集模型原数字为 4.9%／16.7%。Tables 5–7 的 RAG 数据支持回答只约占 101 道题的 24%–29%，其中直接统计引用与推断命题有不同分母，后者约 72%–76%；不能把引用子集的约 99% 作为全部问题的正确率。两种路径的底座、评价和执行条件并不一致，不能从这些数字析出检索时机的因果效果。Ch76 已覆盖原始证据、缺失值与生成结论之间的界限。


### [AEGIS v2 澄清防御性审核的标注单位](https://arxiv.org/html/2404.05993v2)

[目标原榜 Replacement #458](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item458)。v2 §3 只补标注单位，未见对应正式实验结果改变。§4 仍报告特定审核人口的 AUPRC/F1；表值不拆为单独对输入、输出的误报或召回。仅保防御的统计解释。

### [SVDD v2 说明单步候选与系统批的不同资源约束](https://arxiv.org/html/2408.08252v2)

[目标原榜 Replacement #522](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item522)。v2 Appendix A.2 补具体对照：作者将逐样本候选数 M 与批次 SMC 粒子数分别绑定不同的值估计近似，再按显存与同步约束讨论。公开图像试验是 Stable Diffusion 1.5、50 步和固定可压缩性/审美分数；不能据分析授多节点实际吞吐、质量与更高奖励等价。本文不采用与生物或化学设计有关的结果。


### [接触动力学的隐式微分与求解费用](https://arxiv.org/html/2409.07107v1)

[原榜 New #168](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item168)。§§2–3 将已收敛接触解的隐式梯度与刚体、碰撞几何导数串联，接触状态变化仍影响局部导数。§4.1 Tables 2–3 以单 Apple M3 CPU 核报告一步仿真、完整局部 Jacobian 和有限差分时延，另有 GPU MJX 及不支持部分场景的相关对照。只采用局部导数与成本分账，不给 GPU 加速、所有接触点可微或实机控制正确率。

### [StereoCrafter 的深度几何与遮挡补全](https://arxiv.org/html/2409.07447v1)

[原榜 New #314](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item314)。§§3.2–3.4 给视差前向 splat、遮挡 mask、stereo matching 的视差伪标及采集双目视频的真实右视图监督。§§4.2–4.4 Figures 7–10 里，视频补全部分把前窗口尾段当下一窗口条件；空间分块保高分辨率但可能丢全局约束。证据为指定输入和定性图，对遮挡原像素、深度精度、场景任意长度、显存净省或真实硬件性能没有计入可比证明。

### [PointFlowMatch 的点云观测与旋转表示](https://arxiv.org/html/2409.07343v1)

[原榜 New #273](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item273)支持当期 arXiv 正文；页面会议性质不反填。§3.1–3.4 以点云及本体状态条件化策略，分开 SO(3) 本体路径和欧氏 6D 路径的旋转后投影。§4 Tables 1–2 和 Figures 3–4 分开 RLBench 八项、观测与表示/求解步数对照、开盒和操作海绵的台架；训练预算、示范和动作质量的边界随任务，不能据单一成功率授跨实体普适性。


### [DIP 对低秩提示的训练约束消融](https://arxiv.org/html/2312.10813v3)

[原榜 Replacement #424](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item424)。v2 §4.2 和 Figure 3 已有全秩初始化、低秩更新与 Dropout。v3 §4.1.1/Table 1 新增奇异值目标、按序惩罚和矩阵分解三分对照。§5 Tables 5–7 分解低秩、初始化/Dropout 以及 rank 配置。零样本类别精度与已见类精度可能反向，不能据小模型提示成本推任意迁移或大模型权重本身适配。

### [MoPE 的提示空间与视觉骨干比较](https://arxiv.org/html/2403.10568v2)

[原榜 Replacement #446](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item446)。v1 的提示专家解耦、密集/稀疏路由已有。v2 Appendix 的 Tables 5–6 改为显示两类映射宽度的差异和换成 ViT 后的对照；主表也重排分类与 referring segmentation。后者涉及不同任务的头和条件，不由提示 token 数单独归因总体结果。

### [EXTRACT 的离散技能在固定台架上的新评价](https://arxiv.org/html/2406.17768v2)

[原榜 Replacement #499](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item499)。离散基技能和连续输入参数在 v1 已有。v2 §§5.2–5.4、Figure 5 和 Table 1 新增普通家具装配真机对照，按部件/试次读，另有 VLM 表征与 R3M、UVD 提取支路的差异。演示数据、少量目标适配及受测环境和奖励均限制结论。

### [无框图像合成补尺度融合与身份对照](https://arxiv.org/html/2409.04559v2)

[原榜 Replacement #551](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new#item551)。v1 已有对象条件、多尺度嵌入和内容适配、位置及比例预测与 Tables 1–4。v2 的新 Table 5 比较多尺度 embeddings 拼接和均值，Table 6 增使用 mask 的 IMPRINT 对照，对方在部分指标更佳，FID 只在有真值图的 Pixabay-Comp 给出。可支持作者范围内的条件融合，不能由单表保证越界对象、反射、一致几何或端到端生成成本。

## 5. 缺口与下一步

[原始证据、停止点及差分](../_sources/daily-20240913/SOURCE_EVIDENCE.md)记录当期入口。本窗可执行的筛选、证据核查和独立复核均已结束。

**本窗终态保留项**。§2 中没有恢复的历史目录、Kimi 月级时间、已停止的混元和同一验证身份均不用于正面证据、Books 或无遗漏断言。Google Research、FAIR、Z.ai、Anthropic、Seed、ERNIE、MiniMax 各等待目标日的原始日期段或具名原件，在各自 §2 行定点重开。Workspaces 等待带时区的正式公开或跨界前确实可见的正文，同一事件只归有证日期。混元等待用户明确恢复授权且原入口可用；此前停止的 OpenReview 身份不另行访问。

窗外交接。原 [OpenAI 公开声明](https://twitter.com/OpenAI/status/1834278217626317026)为 09-12T17:09:40Z，官方 [API 渠道](https://twitter.com/OpenAIDevs/status/1834278699388338427)为 17:11:35Z，与 SDK 公开 17:07:42Z 同为北京时间 09-13。实际正式公开证据移交下一份 Daily。当前 RSS 名义 GMT 的 10:01–10:03 未证明这些公开对象早一日可见。

## 6. 复核

复核者：`weekly_projects`（非作者）

结论：通过

`weekly_org` 独立复核尾批 7 项。

- 对照四份当期原榜的日期标题、条目数与校验值，并复核 14 个登记日源及其限制。主题筛选使用原榜中的 100 New、18 Cross、70 Replacement 线索。全榜 612 条用于定位，主题范围外的明确排除抽检。确认 NotebookLM 恰属北京时间 09-12、OpenAI o1 的正式公开属 09-13，并区分 CogVideo PR 的公开与合入、Qwen 后端的 PR 与发行、DemoStart 的前日论文与 ALOHA 的本日实证。
- 复核 §3 的 41 家族和 §4 版本、主要机制、证据与 Books 处置。复核的修订包括 AQLM 逐码本索引账、Temp-LoRA 的活动 v3 与两份撤回版本、CriticEval 的 dev/test 与人工参考口径、MME 的新增模型、Ferret 恢复期望以及 AEGIS 的对话级标注。尾批复核覆盖新作 #168、#273、#314 及 R424、R446、R499、R551，相应真机/仿真、视差伪标、前版已有机制与新版对照已落实到正文。
- 定点复核排除项 #30、#85、#269 及 R453、R496、R509、R518、R528、R543、R544。#269 的解释与辩论缺独立实证，Show-o 的消融和反例已在前版，均留筛选记录。资讯早晚及撤回或无接口变化的来源也保持原处置。混元整源、已停止验证身份和无法恢复的目录按 §5 留外部保留，安全项仅采用防御证据和适用边界。
- 复核前后读取 FreeRide 原文 §§3.3、4.4–4.5、5、6，核 Ch38 相邻流水线正文和 Ch63 资源治理的分工。实际差异只在气泡小节新增一段，索引 `a39a9070bad9b5ee5644a70f60faf33e868d3f6b` 一致。补充验证：V3 校验、工作树差异检查与文内相对链接及锚点检查通过。
