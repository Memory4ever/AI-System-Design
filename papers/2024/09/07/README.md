# Daily Research — 2024-09-07

**规范：** V3
**窗口：** 2024-09-06 ～ 2024-09-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:26:30+08:00

## 1. 结论

DPO 相对参考策略的隐式分数在受控分布内与独立奖励模型竞争，但在换输入、换候选响应来源的偏移中更常失利。Ch34 已落一处验收约束，分别查两种偏移、固定参考版本与记入打分费用。其他材料给出局部模型、测量和接口证据，代表性例子包括图像字幕的可区分性和事实忠实性分开、占用和动作读出分开，以及先扩展计划带来的高预算代码候选收益。

当日可恢复的 arXiv 官方 CS 公告有 318 New、42 Cross、205 Replacement。按登记主题定点筛选后的候选为 27 个唯一材料家族，已写入其原版本证据和 Books 处置，涉及既有家族的重要修订另标。机构历史入口与少数版本公开日的保留范围见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 当前精选、[Research News](https://openai.com/news/research/) 动态首页及 [API 更新](https://developers.openai.com/api/docs/changelog) 可读的 08-29→09-12 2024 日期段。 | 受阻 | API 日期段无 09-06 条，精选和动态页没有提供可验证的当天研究全量段。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news?subjects=alignment)、[09-03 Salesforce](https://www.anthropic.com/news/salesforce-partnership) 和 [09-04 Enterprise](https://www.anthropic.com/news/claude-for-enterprise) 可读。企业公告明确 09-04，未搬入本窗。 | 受阻 | 当前研究与新闻可见范围未给 2024-09-06 可验证日级序列。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/) 可见 Vizier 08-21 至 Model Arrows 09-07；[Google Research 年筛](https://research.google/pubs/?category=2024) 显示 730 条、49 页而卡片无公开日。Google Gemini 平台日志定点读到相邻发布，详 [来源细目](../_sources/daily-20240907/SOURCE_NOTES.md)。 | 受阻 | 精选及年筛不能给全部 09-06 公开日。已明确停止的 Google OpenReview 身份未请求。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 当前精选、[AI Blog p10](https://ai.meta.com/blog/?page=10) 08-29→09-18，定点查看 [Llama 评测资助](https://dev.meta.ai/llm-evaluation-research-grant) 截止口径。 | 受阻 | 资助截止时间非机制，Blog 可见段未见当窗条，研究历史日级目录未恢复。 |
| SRC-QWEN | [Blog p6](https://qwenlm.github.io/page/6/) 08-29 Qwen2-VL→09-19 Qwen2.5，可见段没有 09-06 发布。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/)、[09-05 发布公告](https://api-docs.deepseek.com/news/news0905)、[09-06 作者动态](https://x.com/deepseek_ai/status/1832026579180163260) 和 [当日 tokenizer 对象](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/commit/cb6425f69260afb743849293efaa2095e5749bc9) 同家族。 | 受阻 | 发布重复已关闭；公开分支首次指向确切 tokenizer 字节的时间未证实。静态差分见 §5。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 可见 09-02 Unreal5 到 2025-02-17；[官方更新](https://platform.moonshot.cn/docs/changelog) 给联网搜索 2024 年 9 月，[组织](https://github.com/MoonshotAI) 当前列表。 | 受阻 | 精确上线日和当时接口原件未得。上一份相关报告的一方介绍曾触发站点验证，沿停点。 |
| SRC-TENCENT-HUNYUAN | 用户要求全源及已识别同身份停止，未请求。 | 受阻 | 用户明确恢复且原入口可读后只重开本行。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3) 跨 08-19 和 09-10；[GLM-4 #550](https://github.com/zai-org/GLM-4/pull/550) 09-06 公开贡献者方案，另查随后 main。 | 受阻 | PR 代码事件已具体处置；现有 Research 只呈较新精选，历史日级目录未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[作者论文目录](https://seed.bytedance.com/en/public_papers) 2024 论文年筛实际 47/52 行，09-03 天体测量与 09-13 相邻详情；博客 API 2024 仅两条 10-11、12-12。 | 受阻 | 2024 列表未返回余下 5 行，现有段无 09-06 主题内发布。 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/) 现代入口、[Releases](https://github.com/PaddlePaddle/ERNIE/releases) 无发布记录、[当日向量数据库作者介绍](https://cloud.baidu.com/news/news_3f534172-2ae4-4feb-9a5d-f36db86e2c56) 和 [智能家居 H5](https://cloud.baidu.com/doc/SHC/s/4lyqznzp2) 文档修订。 | 受阻 | 两个具名条已定点处置。2024 ERNIE 技术博客未恢复可验证当天段。 |
| SRC-XIAOMI-MIMO | [MiMo 项目](https://mimo.xiaomi.com/)、[首代作者项目](https://github.com/XiaomiMiMo/MiMo) 及 [MiMo-7B v1](https://arxiv.org/abs/2505.07608v1) 定位该来源在本窗之后。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[组织](https://github.com/MiniMax-AI) 与 [Agent Blog](https://agent.minimax.io/docs/techblog) 当前可见入口，定点 [Video-01](https://www.minimax.io/news/video-01) 作者首告与后续 API 日期角色。 | 受阻 | 08-31 作者同族 Video-01 未重列；历史日期段未覆盖 09-06。 |
| SRC-ARXIV | [Friday 2024-09-06 CS 原榜回放](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new) 内三栏已完整回读；按登记主题和身份筛选，候选正文有精确 v1 或修订对照。 | 已检查 | 可见文献列表用于约定范围初筛；不声称补齐所有其他发布渠道。 |
| SRC-OPENREVIEW | 无本窗候选须由评审记录证明主张；具名会议旧稿用组织者或作者明示原件。已有停止身份未访问。 | 未触发 | 无本窗新请求。 |
| 表外：[Salesforce AI Research](https://www.salesforce.com/blog/large-action-model-ai-agent/) | 09-06 作者博文、arXiv New #99、旧技术稿及 Hugging Face 版史针对同家族。 | 已检查 | 08 月工件与 09-06 技术报告分别定角色。 |
| 表外：[KDD GenAI Evaluation 原稿](https://genai-evaluation-kdd2024.github.io/genai-evalution-kdd2024/assets/papers/GenAI_Evaluation_KDD2024_paper_18.pdf) | 08-25 workshop 同核原稿，定位 09-06 arXiv New #246。 | 已检查 | 会议早稿与 preprint 日期不同。 |

[来源入口、指定版本和停点](../_sources/daily-20240907/SOURCE_NOTES.md) · [主题筛选、精确身份与排除](../_sources/daily-20240907/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CLUE：概念级不确定度](https://arxiv.org/html/2409.03021v1) | 2024-09-06 | 从整段风险转到可审的概念得分，能定位局部矛盾。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [No Detail Left Behind：图像字幕的辨别性与忠实性](https://arxiv.org/html/2409.03025v1) | 2024-09-06 | 相似图候选及难负样本课程暴露字幕指标间的取舍。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RoboKoop：可控的视觉潜状态](https://arxiv.org/html/2409.03107v1) | 2024-09-06 | 把动作条件潜状态的线性推进与谱约束交给明确的控制接口。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [对话中持续学习新技能的 ACT-LoRA](https://arxiv.org/html/2409.03166v1) | 2024-09-06 | 把判断缺技能、请求示范与条件低秩更新接在同一交互中。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [E2CL：用环境反馈训练行动纠错](https://arxiv.org/html/2409.03256v1) | 2024-09-06 | 把执行失败及教师引导后的纠错纳入行动轨迹监督。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [OccLLaMA：占用预测与动作预测共享序列接口](https://arxiv.org/html/2409.03272v1) | 2024-09-06 | 让稀疏空间状态和动作分别量化后进入自回归运动模型。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RT-1-X 向 UMI RTX 的窄任务迁移](https://arxiv.org/html/2409.03299v1) | 2024-09-06 | 用原模型零样本失败与少量演示结果检验跨本体适配。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [RoVi-Aug：分开改变训练中的机器人与视点](https://arxiv.org/html/2409.03403v1) | 2024-09-06 | 把换本体外观与换观察相机作为两种有不同误差源的数据变换。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Attend First：上下层历史交互的干预测量](https://arxiv.org/html/2409.03621v1) | 2024-09-06 | 把阻断历史键值贡献与阻断当前位置计算分开测量。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DPO 隐式奖励的分布偏移边界](https://arxiv.org/html/2409.03650v1) | 2024-09-06 | 独立评分器与隐式评分器在候选来源偏移后的可迁移排序存在受控反证。 3 + 2 + 2 = 7 | 深入完成 | 整合 `TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#online-discovery-与-offline-preference-update-可以分权) |
| [ICL 与 SFT 的中间表示几何](https://arxiv.org/html/2409.03662v1) | 2024-09-06 | 同题不同适配条件可取得不同的表示转变轨迹。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LAST：冻住文本模型监督语音单元](https://arxiv.org/html/2409.03701v1) | 2024-09-06 | 把未配对的文本模型先验接到语音量化学习。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [PlanSearch：先扩展计划再生成代码](https://arxiv.org/html/2409.03733v1) | 2024-09-06 | 将高预算候选覆盖的变化与单样本性能分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LLM-CI：隐私情境判断的成对扰动](https://arxiv.org/html/2409.03735v1) | 2024-09-06 | 在同一情境中分离表述、信息角色与模型判断稳定性。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [DC-Solver：少步采样中的局部补偿](https://arxiv.org/html/2409.03755v1) | 2024-09-06 | 单列步骤对齐参数的拟合成本及跨步数变更的验证责任。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Lexicon3D：统一 3D 表示的任务探针](https://arxiv.org/html/2409.03757v1) | 2024-09-06 | 在统一读出路线下比较不同预训练特征的四种局部可读性。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [DKDM：从教师去噪轨迹蒸馏较小扩散模型](https://arxiv.org/html/2409.03550v1) | 2024-09-06 | 让教师提供中间状态与后验，不必先合成完整训练图像再给学生加噪。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FIM 增量语法约束：Python 切片与开销修订](https://arxiv.org/html/2402.17988v2) | 2024-09-06 | 重要修订。补足右语境的两种切片实测、失败归因和解析开销对照。 不重复评分 | 深入完成 | 已有覆盖 `MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#prefix-feasibility-不等于能在-token-budget-内完成) |
| [Prompt 敏感度：随机与扰动对照修订](https://arxiv.org/html/2406.12334v2) | 2024-09-06 | 重要修订。加了随机、部分扰动的对照，给有限样本估计的分辨边界。 不重复评分 | 深入完成 | 仅报告 |
| [xLAM：新增模型家族的联合评测与清洗对照](https://arxiv.org/html/2409.03215v1) | 2024-09-06 | 重要修订。第一次精确技术报告补上扩大家族的任务读出及清洗对照。 不重复评分 | 深入完成 | 仅报告 |
| [GLM-4V 微调冻结视觉塔的公开 PR](https://github.com/zai-org/GLM-4/pull/550) | 2024-09-06 | 把视觉塔是否更新变为配置契约，旧自备配置缺少新字段时有兼容变化。 1 + 2 + 2 = 5 | 深入完成 | 已有覆盖 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#为什么会节省训练显存) |
| [知识冲突评测补充了参数答案与两套数据对照](https://arxiv.org/pdf/2310.00935v2) | 2024-09-06 | 重要修订。COLM 版本新列同题多次采样和外部数据集的稳健性检验。 不重复评分 | 深入完成 | 仅报告 |
| [AEKT 去掉任务串行化的对照修订](https://arxiv.org/html/2409.01679v2) | 2024-09-06 | 重要修订。追加逐损失组合的无串行化结果，使损失效果可与训练顺序部分拆开。 不重复评分 | 深入完成 | 仅报告 |
| [LinFusion 的 MLLA 因果分类纠错](https://arxiv.org/html/2409.02097v2) | 2024-09-06 | 重要修订。token mixer 比较表里将 MLLA 从 causal 改为 non-causal。 不重复评分 | 深入完成 | 仅报告 |
| [线性循环记忆与噪声频谱](https://arxiv.org/html/2409.03187v1) | 2024-09-06 | 区分相同功率、不同时间结构的噪声对可读记忆的影响。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LowFormer：从卷积形状实测反推视觉主干](https://arxiv.org/html/2409.03460v1) | 2024-09-06 | 将同等算术量无法预测的卷积和内核形状代价实测，再回到网络选型。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [SESD：用高噪声权重改善文字对齐](https://arxiv.org/html/2409.03717v1) | 2024-09-06 | 在语音 latent 生成里专门为更依赖文本的去噪阶段调损失。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [CLUE：概念级不确定度](https://arxiv.org/html/2409.03021v1)

§4.1–4.2 从同一输入多样本抽取概念，用 NLI 对各样本的蕴涵得分取平均负 log；不确定度单位随概念抽取而变。§5 Tables 3–5 分开回答相关性、QA 概念检测 AUROC 与人工判断，无法把 AUROC 或 NLI 得分当成事实准确率、真实概率或已经校准的拒答阈值。方法按输出重复采样并增加提取者与 NLI 计算，小众概念也可能因遗漏、概念粒度或表达差异得高不确定度。现有可靠性评测的通用问题未被这一有限验证改变，保留报告中的诊断实例。

### [No Detail Left Behind：图像字幕的辨别性与忠实性](https://arxiv.org/html/2409.03025v1)

§3 的 TrueMatch 用相似图候选测试同图找回。§4.4 与 §4.6 Table 5 比较冻结 CLIP 的检索奖励及 BagCurri 课程，改善候选图可区分性；§4.5/C.5 的 CLIP 共适配对照显示检索增强可伴随字幕忠实性下降。检索分数依赖候选袋和视觉编码器，图内细节的真实存在须由单独度量或人工验证。单一指标不能选择 caption 的上线版本，现保留其模型及候选集的实验反证。

### [RoboKoop：可控的视觉潜状态](https://arxiv.org/html/2409.03107v1)

§3.1–3.2 用任务条件视觉表示学习复数 Koopman 线性潜动力学，动作控制在潜空间推进；§4 的 Theorems 2–4 约束模型学习和控制；§5 Table 2 定位作者的 100k 与部分基线 500k 步比较。受测 DeepMind Control 任务只在作者设定中支持策略表现，特征动力学模型的谱条件不覆盖真实接触、传感误差或设备安全。保留数学对象与实证边界；暂无对应物理部署反证可扩展到长期章节主张。

### [对话中持续学习新技能的 ACT-LoRA](https://arxiv.org/html/2409.03166v1)

§3.1–3.4 的可查询技能库先为语言请求找已有技能，匹配不足才询问、要求示范，再更新动作策略的低秩部分。§4 的 RLBench 与真实三明治实验分开，后者只比较给定部件和使用者；§6 的陌生位置与示范来源变动会损害成功。没有独立权限或通用持续学习验证，技能匹配阈值不能当失败概率。对话门槛和作者硬件结果留在报告示例。

### [E2CL：用环境反馈训练行动纠错](https://arxiv.org/html/2409.03256v1)

§2.2 的教师引导和自由探索产生有限动作的真实模拟器反馈，再由 LLM 生成解释文本；轨迹里的环境观测与解释的证据角色不同。§3.1 的 VirtualHome 任务分割（筛选后 235/50）、Tables 1–3 对照轨迹训练和 speculative inference，后者会改变调用成本与成功率。局限是有限 DSL/模拟器、任务和错因覆盖，执行失败能观察到但解释未被独立证明，无法外推到开放环境。

### [OccLLaMA：占用预测与动作预测共享序列接口](https://arxiv.org/html/2409.03272v1)

§3 将车辆时序占用与动作分别量化并组合进序列，读取动作 token 与预测可检验的场景不是同一项指标。Tables 1/2/4–6 将未来占用质量、规划误差、预测有无及 action tokenizer 的比较拆开。nuScenes 录制场景和固定任务支持这种实验接口，但覆盖不了实际闭环动作、罕见事件或安全。该数据集方案留报告，现有章节中的通用世界模型与动作控制边界无需改写。

### [RT-1-X 向 UMI RTX 的窄任务迁移](https://arxiv.org/html/2409.03299v1)

§3–4 Tables 1–3 以初始 RT-1-X 对新 SCARA 手臂的零样本失败作对照，通过适配可恢复部分已规定拿取技能。表中的罐子与香蕉干扰、视角、目标物和展示轨迹条件不可互换，且训练 checkpoint 随实验配置选择。结果只支持作者测试任务，没有证明一个演示即可迁移一般新物体、环境或动作权限。

### [RoVi-Aug：分开改变训练中的机器人与视点](https://arxiv.org/html/2409.03403v1)

§4.1–4.2 的 Ro-Aug 先定位源机器人生成替换外观，Vi-Aug 用 ZeroNVS 合成指定扰动视点，并比较逐帧独立扰动和轨迹共享同一变换。Tables 1–6 对照指定 Franka/UR5 方向、有限任务和演示量。遮挡、遮罩和合成视点误差会随处理传播，报告中的指定配置得益不能归因于合成图的普遍保真，或证明更换到任意机器人免部署验证。作为良性任务的数据增强路径保留。

### [Attend First：上下层历史交互的干预测量](https://arxiv.org/html/2409.03621v1)

§2 用噪声或冻结历史相关网络路径做插入干预，Figures 2–5 分层、分任务比较输出差异。作者若干自回归任务中，高层历史信息的局部干预影响较小；测的是给定任务和模型的干预结果，当前位置交互仍可能参与，层和任务对干预类型的敏感性有异。不能仅据此上线省 KV、宣布各层不用历史或保证数学等题型质量。

### [DPO 隐式奖励的分布偏移边界](https://arxiv.org/html/2409.03650v1)

§2 将固定 reference 上的政策 log-ratio 用作 DPORM，与单独 EXRM 区分。两种用途分别改变 scorer 模型数、固定参考前向和候选分布。§§3.1–3.2、Fig. 2 与 Table 1 按三模型/三 seeds 和特定训练配方检查验证集、Reddit TL;DR→CNN/Daily Mail 的 prompt shift，以及同 prompt 换生成器、复用 GPT-4 偏好标注的 response shift。混合设置 EXRM 的分布内胜负约各半，偏移设置更常占优。结果无法剥除所有模型、训练量与标注者依赖。§3.3 Table 2 在作者 Gemma 2B 两轮固定生成/评价中，两路都改进，EXRM 终轮 LC AlpacaEval 13.86、DPORM 11.13；这里只使用该局部对照。Ch34 在原在线发现/离线更新一节追加一段，写明分开验收候选范围与保持参考版本，保留评分开销、退回可信独立评分器或重标的条件。未写入所有 DPO 目标都应使用独立 reward 等更大主张。

### [ICL 与 SFT 的中间表示几何](https://arxiv.org/html/2409.03662v1)

§3 用密度峰值聚类及无监督几何量在 MMLU 的模型表示上作跨层检查，§4 及补充实验区分 MMLU 主题、最终选项、在上下文学习与监督微调。聚类相关和出现层位是测量结果，未直接证明两种适配的因果计算算法，也未覆盖更长输入、任务或不同训练实现。现保留测量协议，不扩展为可互相替代/不可替代假设。

### [LAST：冻住文本模型监督语音单元](https://arxiv.org/html/2409.03701v1)

§3 用冻结的文本 LM 提供损失梯度回传至声学单元映射，不通过重新训练 LM 把语音和文本目标混在一起。§5 的相同任务参照覆盖零资源语音指标和 ASR，收益限作者训练的声学与文本分布；§6 明确未评估单元到波形生成。语音重建、话者或韵律保真等主张不能由识别指标继承，保留为一种有限跨模态监督。

### [PlanSearch：先扩展计划再生成代码](https://arxiv.org/html/2409.03733v1)

§§3–4 先生成问题观察和多组观察组合，再从候选计划产出代码。作者在 LiveCodeBench 用同一 Claude 3.5 Sonnet 报告 pass@200 77.0%，重复采样 60.6%。原文另列 pass@1 41.4%。同一候选数量没有控制总 token、请求数和运行代价。§7 记录额外步骤代价，结果不说明低延迟、单次成功或开放任务外推。只保留既有公开的良性 benchmark 和测试控制，不执行外部程序或服务。

### [LLM-CI：隐私情境判断的成对扰动](https://arxiv.org/html/2409.03735v1)

§4–5 通过假设情境的授权角色、信息类型等组合测试模型的规范匹配，另比较语义相近表述下的判断一致性。模型得分须看 §5.2 的聚合准则和答复覆盖，不把 majority、all agreement 或人类先验一致混算。人工情境、标签和题目措辞主导任务，不能据此认定真实数据流遵守权限或发生泄漏。只采用守方评测范围，没有复现泄漏或绕过操作。

### [DC-Solver：少步采样中的局部补偿](https://arxiv.org/html/2409.03755v1)

§3.2–3.3 用细步 DDIM 轨迹作为参考拟合动态补偿，并在另一些 NFE、CFG 组合评估可迁移性。Tables 1/3/5 区分拟合样本、质量和实际计时机器，报告的同 NFE 局部质量改善需要另计准备和缓存开销；只以作者所选模型、网格和采样设置为准。近似轨迹对齐不证明所有求解器保分布，已有章节求解器机制不随这组模型跑分改写。

### [Lexicon3D：统一 3D 表示的任务探针](https://arxiv.org/html/2409.03757v1)

§3.1–3.5 将多视图特征按共同探针接口用于 3D 语言推理、视觉定位、语义分割和点云配准。主表分任务列不同家族、宽度和预训练特征；某一任务的强结果不随冻结特征自动迁移至其他探针，因模型前史、输入和计算量并未完全固定。结论只落在作者任务读出上的差异，未立统一 3D 表示排名。

### [DKDM：从教师去噪轨迹蒸馏较小扩散模型](https://arxiv.org/html/2409.03550v1)

§§3.2–3.3 和 Algorithm 1 由冻结教师按步产生状态、预测噪声或一步后验，再以不同噪声阶段的样本池动态抽取，训练尺寸或结构不同的学生。§4 Tables 1–2 及 §5 分开核同结构训练、较快架构及与原教师的差距。结果限 CIFAR10、CelebA-HQ 和 ImageNet 作者分辨率/网络条件；较快学生对局部参考可比，仍可能落后于原教师，学生训练也要付教师生成成本。没有以输出质量的单一指标验证任意架构或无训练数据依赖。

### [FIM 增量语法约束：Python 切片与开销修订](https://arxiv.org/html/2402.17988v2)

New 方法在 02 月 v1 已用同一个 Earley quotient 与右语境括号分支，09-06 原榜 Replacement #423 的 [v2 对照](https://arxiv.org/html/2402.17988v2#S7) 新实测分别使用 Stack-Boundary、Stack-RandSpan，分开随机切片与 token 边界，并对照生成后重新解析的 checked unconstrained 路线。§VII-C1 给出 Stack-Boundary 4,725 次失败；其中 29 项内部 parser 接受但 Python parser 拒绝，其余 4,696 在预算前未接上右语境。§VII-D Fig. 11 将前置右语境准备与逐 token 解析分别量了，结果来自 Python/Rust 原型；这些不是语言全集、所有模型组合或语义正确率。Ch20 已讲固定片段可行性、有限填充预算、前置处理和后置验证；实现及失败切片留在日报。

### [Prompt 敏感度：随机与扰动对照修订](https://arxiv.org/html/2406.12334v2)

09-06 原榜 Replacement #469。与 [6 月 v1](https://arxiv.org/html/2406.12334v1) 对照，原有 sensitivity / consistency 分别看同任务内容下跨 prompt 重述的类别分布波动、同类样本间一致性。v2 Appendix A Figure 6 明确对 Llama3/TREC 引入随机和 50% 随机替换预测的负对照，且 Q=30 仍无法在小类可靠区分随机与模型一致性。Appendix B 展示定位若干疑难题，既非无标签真值也非概率校准；§4 的 F1 是另外一轴。特定采样预算和模型留下诊断注记，无须把 Q 变成长久阈值。

### [xLAM：新增模型家族的联合评测与清洗对照](https://arxiv.org/html/2409.03215v1)

[2 月 AgentOhana v1](https://arxiv.org/html/2402.15506v1) 已给多环境轨迹的统一格式和 WebShop，[6 月 APIGen v1](https://arxiv.org/html/2406.18518v1) 已给格式、执行、语义验证的合成 benchmark 数据；小型 FC 权重见 [7 月已有条](https://github.com/SalesforceAIResearch/xLAM)。公开权重的当前版本表回填 09-05，而 [8x7b-r 文件历史](https://huggingface.co/Salesforce/xLAM-8x7b-r/commits/main) 与 [8x22b-r 文件历史](https://huggingface.co/Salesforce/xLAM-8x22b-r/commits/main) 含 08-28 上传对象，08-29 已有公开讨论指向相同权重仓。只把 09-06 正文 §5.2–5.3 的比较作为新增技术证据：WebShop 与 ToolQuery、BFCL v2 和人工可检查的训练数据清洗对照。大型版本在 ToolBench 服务器不可用的时段缺该项结果；BFCL 对照有 09-03 固定 cutoff，成绩依请求格式和任务人口。只引用公开的良性评测协议，不推断开放工具权限、成功率或新训练配方的因果优势。

### [GLM-4V 微调冻结视觉塔的公开 PR](https://github.com/zai-org/GLM-4/pull/550)

GitHub 原 PR 09-06T09:38:36Z 公开。`finetune_demo/finetune_vision.py` 从无开关变为无默认的 `freezeV: bool`。True 分支在模型加载后将 vision 参数设为 `requires_grad=False`，配套 `finetune_demo/configs/lora.yaml` 在同一 PR 设置 `freezeV: True`，旧自备配置若沿用旧字段集会因直传构造缺键。脚本只支持显式冻结参数选择。此前 PEFT 参数范围、视觉前向、激活显存和任务质量需单独验证。随后 main 的脚本和样例内容与公开 PR 一致，下一份报告保留主干合入时间。Ch30 已区分冻结参数与实际梯度/前向依赖及训练资源。

### [知识冲突评测补充了参数答案与两套数据对照](https://arxiv.org/pdf/2310.00935v2)

09-06 Replacement #389。跨 [旧 v1](https://arxiv.org/pdf/2310.00935v1) 和精确 v2，受支持的新内容是 v2 Tables 20–22。Table 20 对 600 个问题重抽 GPT-3.5-Turbo 参数侧答案，148 个精确一致、391 个归同义、61 个无效/错误，故单次参数答案为模型版本与取样条件的一次标签。Tables 21–22 为 Compositional Celebrities 和 PrimeValue 的 Task 1 冲突存在检测对照，连同有效样本数和 FN 等分项使用。v1 的冲突框架、分步检测和内容生成已存在；新表不证明能识别真实证据权威、在所有类型上可靠解决冲突，或将一致性当成真值。只保留新控制与局部反例。

### [AEKT 去掉任务串行化的对照修订](https://arxiv.org/html/2409.01679v2)

09-06 Replacement #514。精确 [v1](https://arxiv.org/html/2409.01679v1) 与 v2 的 §4.4 Table 6 比较，v2 新列 `AEKT(w/o Ser.)`，对应同一 CIFAR-100 ResNet32x4→ResNet8x4、八种目标项组合与相同列位。个别设置差逾五点、纯 CE 基线同为 72.50，不能把 loss 设计与串行化效应相加或在所有组合下同倍率外推。其他不同主干号的原始主表已在 v1，不能把新增行当模型族已被重新验证。

### [LinFusion 的 MLLA 因果分类纠错](https://arxiv.org/html/2409.02097v2)

09-06 Replacement #522，精确 [v1](https://arxiv.org/html/2409.02097v1) 与 v2 §3.4 Table 2 的正文差异。v1 将 MLLA 标作 `A_i=1 / Causal Yes`；v2 改 `A_ij=1 / Causal No`，影响这张比较表的读法，不是 LinFusion 训练架构或加速结果被改写。原 v1 已见 [09-05 日报](../05/README.md#linfusion-1-gpu-1-minute-16k-image)。该行仅描述作者比较中的视觉 MLLA 分支，不推断所有线性注意力或 MLLA 后续实例的掩码。现有 Books 不依赖错误的 v1 分类，只在版本报告留下纠错。

### [线性循环记忆与噪声频谱](https://arxiv.org/html/2409.03187v1)

Methods 与 Eq. 3–6 用固定线性 echo-state 网络、输入和噪声不相关且走同一输入方向，度量线性读出重建过去输入的累积得分。在满秩且节点/时间长度同时取大极限的推导中，噪声协方差谱在固定噪声比下仍改变得分，白噪声给该式的下界；Eq. 8–10 再根据有限秩时间结构给专门结论。Figure 1–2 的人工噪声对照说明比只看功率多一项控制。这个记忆是线性读出性能，有限网络秩、不同输入方向、非线性特征和实际长上下文能力不能继承极限式。

### [LowFormer：从卷积形状实测反推视觉主干](https://arxiv.org/html/2409.03460v1)

§3 Table 1 与 Figs. 2–3 将 depthwise 和普通卷积、融合与非融合 MBConv、高分辨率与高通道分别做 toy 对照；减少 MACs 可伴随不理想的访存或运行形状。§5 用 A40 batch 200 吞吐、Titan RTX TorchScript batch 16 时延、Arm 移动端 batch 1 逐条件报可比结果，三组不作为同一 runtime 或因果分项相加。任务准确率另按同数据表核对。保留测量反证与状态，不写任意设备/模型的加速比例。

### [SESD：用高噪声权重改善文字对齐](https://arxiv.org/html/2409.03717v1)

§4 Figure 2 将不对称损失权重放在高噪声区，训练以真实长度、推理另用长度预测器，免去中间音素时长标注。§5 Table 1 及 Figure 4 用 LibriSpeech 在文本语音条件对比错误率，权重变化的对照与整体模型缩放、采样步数、ASR 评价偏差须分开。作者训练规模及 250 步生成仍有资源付费。这里只采用文字对齐及良性合成质量的局部对照，不比较声纹克隆或授权。

## 5. 缺口与下一步

**本窗终态保留项。** 以下材料不支持正面证据、Books、无遗漏断言或产品性能与安全保证。

- **机构历史目录。** OpenAI、Anthropic、Google、Meta、智谱、Seed、ERNIE、MiniMax 的可见段和缺失字段列于 §2。若得到各方 2024-09-06 官方日级目录、当期有界快照或具名工件，只重开对应来源行。已读原文与能够关闭的非机制材料保持实际判断。
- **Kimi `$web_search`。** 官方更新只给 2024 年 9 月。前次已验证 [一方历史介绍](https://mp.weixin.qq.com/s/BWVAAvqnGum3iIg93pJhuA) 出现站点环境验证，本窗没有再次请求。后到当期线索约在 09-12，不用作本窗的准确首发证据。需要同期原公告日期与接口版本，得到后只重开该来源事件。
- **DeepSeek-V2.5 tokenizer。** [精确变更](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/commit/cb6425f69260afb743849293efaa2095e5749bc9) 的时间对象为 09-06 05:04:45 UTC（13:04:45 北京时间）。父版本与新版本的 `tokenizer_config.json` 字节保持一致，`tokenizer.json` 中的核心词表/merges、normalizer、前后处理器和 decoder 也相同；`added_tokens` 从 2 增至 18，涉及 FIM、轮次/用户/助手和工具边界。其中新增的 `<|EOT|>` 标为 special，其他新增项的 generic 旗标并不等同权限或 runtime 特殊行为。需要当日一方精确 revision 链接、日期化日快照或可信发布事件证明这些字节何时经公开引用可取得。得到后只重开该兼容事件。现有 [09-05 发布](https://api-docs.deepseek.com/news/news0905) 与 [09-06 动态](https://x.com/deepseek_ai/status/1832026579180163260) 仅证已知 V2.5 权重/接口家族，动态未锁 tokenizer revision。
- **用户停止。** 腾讯混元全源与已识别同身份、既停 Google OpenReview 身份没有请求。仅由用户明确恢复且原入口可读后定点重开。

窗外续件不影响本窗。[GLM-4 main 合入](https://github.com/zai-org/GLM-4/commit/5fe70a075b2eb3013103a724630b6ee32dd87904) 北京时间 09-07，需在 09-08 日报核维护者渠道及样例实际选择；相同 PR 行为不作为另一机制。较早 xLAM 工件与 KDD 旧稿见来源记录，只在真实日期处恢复，不移动本窗。

## 6. 复核

复核者：`/root`（非作者）

结论：通过

首批独立样本覆盖 CLUE、视觉字幕自检索、RoboKoop、ACT-LoRA、E2CL、OccLLaMA、RT-1-X 迁移和 xLAM。终审回到榜上 26 个 arXiv 位点以及 GLM 精确 PR，复读必要版本、方法、实验和局限，修正 GLM 文件名以及 PR 与主干合入的重复边界。复核 5 个 Replacement 的前后实质差分、xLAM 早工件与后到技术报告，以及旧榜的 KDD 复发、LogicGame、SELCC、撤回状态与主题范围的分层样本。`TRAIN-DPO` 的实际段落在 Ch34 Online Discovery 小节的 Primal-Dual 段后、Sequential DPO 前。独立写前核对 `2409.03650v1` §§3.1–3.3、Figure 2、Tables 1–2，写后比对实际保存稿、相邻段和唯一来源标记，原暂存对象 `4dd2a590e9640ca0158a19149c313b2d8a1a4d17` 保持。

本轮机械验证中，三份 Markdown 的本地链接和锚点均指向实际文件或段落，`validate_research.py --report` 通过 V3，新增文件及 Ch34 的工作树/暂存区 whitespace 检查通过。
