# Daily Research — 2023-11-30

**规范：** V3
**窗口：** 2023-11-29 ～ 2023-11-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T12:58:58+08:00

## 1. 结论

两次完整 CS 回放均为 711 原始条（New 411、Cross 61、Replacement 239）。独立复核后采用 65 个不重复家族：44 个 arXiv 新证据家族、18 个重要修订、3 个表外发布/接口事件。MagicAnimate 的同证据正文已在窗前公开；语言初始化用于自回归文生图的试验保留首公开疑点。ADD 的厂方正文与论文合并；Falcon 只采用已有权重发布之后新增的训练条件；DeepSeek 的四个 Base/Chat 工件与次年技术稿分开。Fast 2-bit 的权衡已由 Ch49 承载，没有改共享 Books。来源覆盖边界见 §2、§5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,457 条折算 BJT，当窗唯一官宣为治理人事。 | 已检查 | 此项非研究；限 RSS 范围。 |
| SRC-ANTHROPIC | 11-29 Research exact CDX 空；[Bedrock Claude 2.1](https://aws.amazon.com/blogs/aws/amazon-bedrock-now-provides-access-to-anthropics-latest-model-claude-2-1/)原时区换算为 BJT 11-30。 | 受阻 | 需要同期 Research 正文或目录；不把次日云分发当本窗。 |
| SRC-GOOGLE-AI | [DeepMind 选择档第 8 页](https://deepmind.google/research/publications/page/8/)实读 11-29 四条；USC/SODA 与 Soft Mining/Keypoints 的 arXiv 履历、DOI 和时间另核。GNoME 材料应用排除。 | 受阻 | 当日研究卡日期不证明四个正文同时上线，Google Publications 历史目录未恢复。 |
| SRC-META-AI | Research exact CDX 空；[Ego-Exo4D](https://ai.meta.com/blog/ego-exo4d-video-learning-perception)和[Audiobox](https://ai.meta.com/blog/audiobox-generating-audio-voice-natural-language-prompts/)原公告均显示 11-30。 | 受阻 | 当日 Research 实档缺失；不移动近邻发布。 |
| SRC-QWEN | [72B Chat 履历](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main)有在窗上传，[首发时间线](https://qwenlm.github.io/blog/qwen/)为 11-30；Audio 分发亦见 11-30。由 [官方提交页](https://github.com/QwenLM/Qwen/commits/?since=2023-11-28T16%3A00%3A00Z&until=2023-11-29T15%3A59%3A59Z)恢复 `main`，当窗零条、无下一页。 | 受阻 | 默认支不代机构日档，只有同日对外发布证据才重开提前公开判断。 |
| SRC-DEEPSEEK | 四套官方 HF 履历、67B Chat 原版卡、作者公开公告日界见[来源记录](../_sources/daily-20231130/DISCOVERY.md#首批准入校准)。 | 已检查 | 只限这组首发与已见发布切片，次年技术稿不能作为 11 月训练证据。 |
| SRC-MOONSHOT | 当前 Kimi Platform Blog 200，未见当窗历史技术资料。 | 受阻 | 早期模型或作者制品。 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，未访问。 | 受阻 | 需明确恢复授权。 |
| SRC-ZAI | #313 CharacterGLM 已实核同期原榜与 v1 实验；[ChatGLM3 官方提交页](https://github.com/THUDM/ChatGLM3/commits/?since=2023-11-28T16%3A00%3A00Z&until=2023-11-29T15%3A59%3A59Z)恢复 `main` 当窗五条且无下一页，实际为教程、训练示例维护及合入，不重收。 | 受阻 | 论文与项目仓切片不是机构完整历史目录。 |
| SRC-BYTEDANCE-SEED | [2023 年目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)以 `x-tt-locale: US` 请求，实返 11 个实体／`total=12`，无下一页；BJT 11-29 标签仅 ID 13 Diffusion Glancing Transformer。 | 受阻 | 旧家族；v2 在次日 CS Replacement 榜，目录标签不证本窗正文。另缺 1 条实体。见 §5。 |
| SRC-BAIDU-ERNIE | [官方提交页](https://github.com/PaddlePaddle/ERNIE/commits/?since=2023-11-28T16%3A00%3A00Z&until=2023-11-29T15%3A59%3A59Z)实返当前默认 `release/v1.5` 当窗零条、无下一页。 | 受阻 | 此分支不代当时分支；需在窗的原仓事件或同期作者技术正文。 |
| SRC-XIAOMI-MIMO | [官方项目](https://github.com/XiaomiMiMo/MiMo)首版为 2025-04。 | 不适用 | 限此来源。 |
| SRC-MINIMAX | 当前官方 Blog 200，未见可定窗条目。 | 受阻 | 需要当日目录或具名作者原件。 |
| SRC-ARXIV | [当日两份 CS 完整回放](../_sources/daily-20231130/DISCOVERY.md#cs-发现范围)，New/Cross/Replacement 到 #711，定点修订见 [REVISIONS](../_sources/daily-20231130/REVISIONS.md)。 | 已检查 | 仅合同主题/触发入口，不把全榜当全文队列；风险材料仅作非操作性排除。 |
| 表外：[Stability](https://stability.ai/news-updates/stability-ai-sdxl-turbo) | 发布正文、带时区原字段、对应 ADD 论文。 | 已检查 | 不重复计入家族；性能以论文具体配置为限。 |
| 表外：[AWS](https://press.aboutamazon.com/2023/11/aws-unveils-next-generation-aws-designed-chips) | Trainium2、[Knowledge Bases GA](https://aws.amazon.com/blogs/aws/knowledge-bases-now-delivers-fully-managed-rag-experience-in-amazon-bedrock/)与[Amazon Q 预览](https://aws.amazon.com/blogs/aws/introducing-amazon-q-a-new-generative-ai-powered-assistant-preview/)原字段均落窗。 | 已检查 | 前两项保留技术边界；Q 为产品预览，不用演示替机制或效果。 |

## 3. 候选与判断

只计当窗新证据，Replacement 仅收本次确版差额。按候选范围与 Books 处置列示，独立复核见 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Continual Instruction Tuning v1](https://arxiv.org/html/2311.16206v1) | 2023-11-29 | 把相似性正则和按任务扩展投影分开，观察新旧任务的权衡；2+2+2=6 | 标准完成 | 仅报告 |
| [Influence Scores at Scale v1](https://arxiv.org/html/2311.16298v1) | 2023-11-29 | 相同比例剪样本时，得分归一人群决定排序能否迁移；2+2+2=6 | 标准完成 | 仅报告 |
| [Fast 2-bit LLM on GPUs v1](https://arxiv.org/html/2311.16442v1) | 2023-11-29 | 把混合位宽的误差、打包流量与异步反量化作为不同路径；2+2+3=7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) |
| [MMMU v1](https://arxiv.org/html/2311.16502v1) | 2023-11-29 | 多学科图像类型、难度和纯文本基线分层揭示能力差异；2+2+2=6 | 标准完成 | 仅报告 |
| [TFMQ-DM v1](https://arxiv.org/html/2311.16503v1) | 2023-11-29 | 把可由时步离线枚举的去噪条件与一般激活校准拆开；2+2+2=6 | 标准完成 | 仅报告 |
| [MobileDiffusion v1](https://arxiv.org/html/2311.16567v1) | 2023-11-29 | 分开端侧架构省算子、解码器重训、少步蒸馏和单步微调；2+2+3=7 | 深入完成 | 仅报告 |
| [Long Range Abilities of Transformers v1](https://arxiv.org/html/2311.16620v1) | 2023-11-29 | 平滑与局部偏置分别消融，限制长程比较的协议；2+2+2=6 | 标准完成 | 仅报告 |
| [Self-Consuming Training Loop v1](https://arxiv.org/html/2311.16822v1) | 2023-11-29 | 区分合成重采样造成的正确率变化和生成分布长期收缩；2+2+2=6 | 标准完成 | 仅报告 |
| [Falcon training report v1](https://arxiv.org/html/2311.16867v1) | 2023-11-29 | 已有权重之后新增低互联吞吐与非均匀微批阶段的训练边界；2+2+3=7 | 深入完成 | 仅报告 |
| [Visual Contrastive Decoding v1](https://arxiv.org/html/2311.16922v1) | 2023-11-29 | 在推理期分别测正常与弱视觉输入，改生成分布而不是重新训练；2+2+2=6 | 标准完成 | 仅报告 |
| [ADD / SDXL Turbo v1](https://arxiv.org/html/2311.17042v1) | 2023-11-29 | 蒸馏和对抗监督分工决定少步生成的质量/速度适用区间；2+2+3=7 | 深入完成 | 仅报告 |
| [LLaMA-VID v1](https://arxiv.org/html/2311.17043v1) | 2023-11-29 | 帧级上下文与低密度视觉内容分别压缩，长视频配套训练有额外条件；2+2+2=6 | 标准完成 | 仅报告 |
| [MobileCLIP v1](https://arxiv.org/html/2311.17049v1) | 2023-11-29 | 把教师反馈与增强缓存从循环前移，在存储与端侧执行之间分账；2+2+3=7 | 深入完成 | 仅报告 |
| [DeepSeek LLM 7B/67B release](https://huggingface.co/deepseek-ai/deepseek-llm-67b-chat/raw/79648bef7658bb824e4630740f6e1484c1b0620b/README.md) | 2023-11-29 | 两档 Base/Chat 的可复核制品边界与指令微调关系；2+2+1=5 | 标准完成 | 仅报告 |
| [AWS Trainium2 announcement](https://press.aboutamazon.com/2023/11/aws-unveils-next-generation-aws-designed-chips) | 2023-11-29 | 披露芯片—实例—集群的扩展层级和目标，不把规格转成训练实测；2+2+1=5 | 标准完成 | 仅报告 |
| [Bedrock Knowledge Bases GA](https://aws.amazon.com/blogs/aws/knowledge-bases-now-delivers-fully-managed-rag-experience-in-amazon-bedrock/) | 2023-11-29 | 将可观察的检索输出与托管生成拆成两个公共 API；2+2+2=6 | 标准完成 | 仅报告 |
| [DSI++ v2](https://arxiv.org/html/2212.09744v2) | 2023-11-29 | 重要修订：索引写入成功与查询找回新文档不再混为一个指标；不重复评分 | 深入完成 | 仅报告 |
| [Cross Entropy Difference for Demo Selection v2](https://arxiv.org/html/2305.14726v2) | 2023-11-29 | 重要修订：增加聚类扩容对照，固定小模型数不等于总筛选成本固定；不重复评分 | 深入完成 | 仅报告 |
| [DINO + Diffusion Correspondence v2](https://arxiv.org/html/2305.15347v2) | 2023-11-29 | 重要修订：从纯零训练特征融合区分另训 bottleneck 的对照；不重复评分 | 深入完成 | 仅报告 |
| [E3VA v2](https://arxiv.org/html/2306.09729v2) | 2023-11-29 | 重要修订：新增训练内存与推理内存／速度的反向对照；不重复评分 | 深入完成 | 仅报告 |
| [Masked Diffusion v4](https://arxiv.org/html/2306.11363v4) | 2023-11-29 | 重要修订：分列训练资源及估算／实跑口径；不重复评分 | 深入完成 | 仅报告 |
| [FELM v2](https://arxiv.org/html/2310.00741v2) | 2023-11-29 | 重要修订：修订部分事实评价的精度、召回与 F1 结果；不重复评分 | 深入完成 | 仅报告 |
| [Reward SAE v2](https://arxiv.org/html/2310.08164v2) | 2023-11-29 | 重要修订：加模型及重构／稀疏对照，并明确两组效用测量人口；不重复评分 | 深入完成 | 仅报告 |
| [LoftQ v4](https://arxiv.org/html/2310.08659v4) | 2023-11-29 | 重要修订：补资源计量和二维卷积低秩构造，不重复混合位宽主结果；不重复评分 | 深入完成 | 仅报告 |
| [ShareGPT4V v2](https://arxiv.org/html/2311.12793v2) | 2023-11-29 | 重要修订：补语料谱系和词法审计，主表冲突并未纠正；不重复评分 | 深入完成 | 仅报告 |
| [Griffon v2](https://arxiv.org/html/2311.14552v2) | 2023-11-29 | 重要修订：补数据，新增短语定位中的 ANY/MERGED 协议；不重复评分 | 深入完成 | 仅报告 |
| [Video-Bench v2](https://arxiv.org/html/2311.16103v2) | 2023-11-29 | 重要修订：校正可改变部分名次的评价表，和前日首发分开；不重复评分 | 深入完成 | 仅报告 |
| [CPU Stable Diffusion Quantization v1](https://arxiv.org/html/2311.16133v1) | 2023-11-29 | 相同 50 步下分别看混合精度定位和端到端质量；2+2+2=6 | 标准完成 | 仅报告 |
| [Sparsified VideoQA Inputs v1](https://arxiv.org/html/2311.16311v1) | 2023-11-29 | 分别学习图像片段与词摘要选择，避免把两种模态替代关系当同预算；2+2+2=6 | 标准完成 | 仅报告 |
| [Manifold Preserving Guided Diffusion v1](https://arxiv.org/html/2311.16424v1) | 2023-11-29 | 区分沿生成流形的近似与满足观测指导的推理费用；2+2+2=6 | 标准完成 | 仅报告 |
| [TextDiffuser-2 v1](https://arxiv.org/html/2311.16465v1) | 2023-11-29 | 显式文字布局与字符粒度分别影响最后的排印控制；2+2+2=6 | 标准完成 | 仅报告 |
| [Visual Supervision for LVLM v1](https://arxiv.org/html/2311.16479v1) | 2023-11-29 | 分离实例级数据与辅助掩模损失，按误报和总体评分各记；2+1+2=5 | 标准完成 | 仅报告 |
| [Partially Shared U-Net v1](https://arxiv.org/html/2311.16488v1) | 2023-11-29 | 高分辨率私有通路与共享多模态表示分工，并对 infilling 条件显式设掩膜；2+2+2=6 | 标准完成 | 仅报告 |
| [StraightFM v1](https://arxiv.org/html/2311.16507v1) | 2023-11-29 | 以教师分布定义双向训练配对，分别考查固定步与自适应求解；2+2+2=6 | 标准完成 | 仅报告 |
| [RTLFixer v1](https://arxiv.org/html/2311.16543v1) | 2023-11-29 | 把普通 HDL 语法反馈当局部纠错，不以编译成功替代功能正确；2+2+2=6 | 标准完成 | 仅报告 |
| [Accelerator Monitor Placement v1](https://arxiv.org/html/2311.16594v1) | 2023-11-29 | 把硬件阵列的故障定位和可观测预算分开，区分单故障和多故障；2+1+2=5 | 标准完成 | 仅报告 |
| [EMMA v1](https://arxiv.org/html/2311.16714v1) | 2023-11-29 | 通过并行文本教师学习视觉模拟行动，将学习成本和部署环境区分；2+2+2=6 | 标准完成 | 仅报告 |
| [CharacterGLM v1](https://arxiv.org/html/2311.16832v1) | 2023-11-29 | 角色行为监督及用户定点更正需要按维度、按协议复核；2+1+2=5 | 标准完成 | 仅报告 |
| [SparseCtrl v1](https://arxiv.org/html/2311.16933v1) | 2023-11-29 | 将部分时间点控制作为缺失观测，让控制强度和跨帧一致性分别验；2+2+2=6 | 标准完成 | 仅报告 |
| [Ranni v1](https://arxiv.org/html/2311.17002v1) | 2023-11-29 | 在生成/修改之间显式传递语义面板，观察分解错误及训练接口；2+1+2=5 | 标准完成 | 仅报告 |
| [MVBench v1](https://arxiv.org/html/2311.17005v1) | 2023-11-29 | 以时间线索和无图文本对照区分视频任务的先验猜中；2+2+2=6 | 标准完成 | 仅报告 |
| [EILEV v1](https://arxiv.org/html/2311.17041v1) | 2023-11-29 | 把示例簇和跨模态交错作为视频上下文增益的训练变量；2+2+2=6 | 标准完成 | 仅报告 |
| [Adaptive Steps for Preconditioned SGD v1](https://arxiv.org/html/2311.16956v1) | 2023-11-29 | 将局部曲率和方差对步长的贡献分别估计，限定理论目标；2+1+2=5 | 标准完成 | 仅报告 |
| [Predicated Diffusion v1](https://arxiv.org/html/2311.16117v1) | 2023-11-29 | 在生成端显式表示同时出现、对应关系及属性约束；2+1+2=5 | 标准完成 | 仅报告 |
| [ERASER v1](https://arxiv.org/html/2311.16136v1) | 2023-11-29 | 服务侧删数请求的等待和批量重训是不同资源口径；2+2+2=6 | 标准完成 | 仅报告 |
| [Diffusion Ensembles for Shortcut Bias v1](https://arxiv.org/html/2311.16176v1) | 2023-11-29 | 以生成分布改变队员分歧，分别检查鲁棒指标和原分布损失；2+1+2=5 | 标准完成 | 仅报告 |
| [Learning-Speed Aware Sampling v1](https://arxiv.org/html/2311.16361v1) | 2023-11-29 | 使用学习速度而不是标签直接识别训练中偏离参考相关性的样本；2+2+2=6 | 标准完成 | 仅报告 |
| [CDEval v1](https://arxiv.org/html/2311.16421v1) | 2023-11-29 | 领域与语言选择影响文化量表，平均分不足以解释模型表现；2+1+2=5 | 标准完成 | 仅报告 |
| [CLAP Prompt Robustness v1](https://arxiv.org/html/2311.16445v1) | 2023-11-29 | 分别比较 prompt 变化方差和各域均值，避免把稳定当更准确；2+2+2=6 | 标准完成 | 仅报告 |
| [ChartLlama v1](https://arxiv.org/html/2311.16483v1) | 2023-11-29 | 用数据到渲染的成对来源分离图表阅读与编辑评估；2+1+2=5 | 标准完成 | 仅报告 |
| [ArGue v1](https://arxiv.org/html/2311.16494v1) | 2023-11-29 | 以文本属性求导向并在基类/新类间折中；2+1+2=5 | 标准完成 | 仅报告 |
| [LLMGA v1](https://arxiv.org/html/2311.16500v1) | 2023-11-29 | 文本规划与扩散骨干微调能独立改变图像生成指标；2+1+2=5 | 标准完成 | 仅报告 |
| [RankingGPT v1](https://arxiv.org/html/2311.16720v1) | 2023-11-29 | 对排序继续训练后区分新域迁移与保留预训收益；2+1+2=5 | 标准完成 | 仅报告 |
| [RELIC v1](https://arxiv.org/html/2311.16842v1) | 2023-11-29 | 把生成一致性当人工核查线索而非事实证明；2+2+2=6 | 标准完成 | 仅报告 |
| [RichDreamer v1](https://arxiv.org/html/2311.16918v1) | 2023-11-29 | 把深度／法线生成侧和外观侧分开估计，限制指标许可；2+1+2=5 | 标准完成 | 仅报告 |
| [Causal Information Minimization v1](https://arxiv.org/html/2311.16941v1) | 2023-11-29 | 从特征的必要、充分与协变量估计分别定义偏差诊断；2+1+2=5 | 标准完成 | 仅报告 |
| [Diff3F v1](https://arxiv.org/html/2311.17024v1) | 2023-11-29 | 利用多视图生成与特征投影做表面匹配，仍须量化几何容差；2+2+2=6 | 标准完成 | 仅报告 |
| [Comparative Reasoning v4](https://arxiv.org/html/2305.14457v4) | 2023-11-29 | 重要修订：修正 ChatGPT 的 EM/F1 列位，不重新解释为跑分变化；不重复评分 | 深入完成 | 仅报告 |
| [Negative Feedback Training v2](https://arxiv.org/html/2305.14561v2) | 2023-11-29 | 重要修订：新增先预训再可靠性适配与从头训练的分组条件；不重复评分 | 深入完成 | 仅报告 |
| [HiFA v3](https://arxiv.org/html/2305.18766v3) | 2023-11-29 | 重要修订：增潜空间/图像空间完全拆分以及替代深度正则的消融；不重复评分 | 深入完成 | 仅报告 |
| [CLIP-DIY v2](https://arxiv.org/html/2309.14289v2) | 2023-11-29 | 重要修订：补逐类别开放词汇分割结果，曝光遮挡类失败而总体表不动；不重复评分 | 深入完成 | 仅报告 |
| [Hypothesis Refinement v2](https://arxiv.org/html/2310.08559v2) | 2023-11-29 | 重要修订：新增规则归纳的人工对照、外推及调用账；不重复评分 | 深入完成 | 仅报告 |
| [CORE-MM v2](https://arxiv.org/html/2311.11567v2) | 2023-11-29 | 重要修订：新增多图拼接与分别供图的独立子集对照；不重复评分 | 深入完成 | 仅报告 |
| [MVControl v2](https://arxiv.org/html/2311.14494v2) | 2023-11-29 | 重要修订：新增单独训练的深度条件示例及 3D 处理说明；不重复评分 | 深入完成 | 仅报告 |
| [Panacea v1](https://arxiv.org/html/2311.16813v1) | 2023-11-29 | 空间/多视角时序生成与下游检测训练分别验收；2+2+2=6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [Continual Instruction Tuning v1](https://arxiv.org/html/2311.16206v1)

原榜 #69；基准 2 的表 2 末阶段顺序微调 A4/F4 为 59.25/21.09，EWC+TIR 71.48/5.75，EProj 72.98/2.71。任务驱动的扩展要检索任务身份并增参数，重放/不重放是不同成本；只支持作者任务序列、初始模型和观测口径，不推开域遗忘消失。

### [Influence Scores at Scale v1](https://arxiv.org/html/2311.16298v1)

原榜 #85；表 2 私有多域逐个减少训练集 52%，随机／class-norm VoG／dataset-norm VoG 的相对 DCER 变化为 6.04%／5.48%／2.94%，都不是优于全量的负差；图 3 的 SNLI 人工标签噪声也不能代私有域评估。额外训练轨迹求梯度与留存开销在筛前，样本减少不等于端到端成本同降。

### [Fast 2-bit LLM on GPUs v1](https://arxiv.org/html/2311.16442v1)

原榜 #129；图 4–7 用通道范围和离群模型决定混合位宽，分阶段搬运反量化；表 1 的 Llama2-7B 2.85 bit/weight 四任务 65.1%，16-bit 68.0%。表 2 同一张 3090 的 PyTorch/GPTQ/本法为 25.9/37.5/45.2 token/s，同时功耗指示不同；跨卡配置和峰值 kernel 不能写成相等端到端收益。多位宽元数据、解包与层覆盖要计。《Ch49》已将读权重节省与反量化交通分开，不重复写历史实现。

### [MMMU v1](https://arxiv.org/html/2311.16502v1)

原榜 #171；仅审通用评价。表 3 的 10,500 题切片中 GPT-4V 易/中/难 76.1/55.6/31.2、总体 55.7；11.5K 是整套数据规模，不能作同一分母。表 2 纯文本仅用于探测问题信息泄漏/先验，不是视觉系统同条件答题。150 例错误归因的图 6 不替全体误差统计；不保存危险领域例题。

### [TFMQ-DM v1](https://arxiv.org/html/2311.16503v1)

原榜 #172；表 1 LSUN-Bedrooms 256²、50,000 张的隔离实验，4/8 的 BRECQ FID/sFID 9.36/22.73，冻结时间条件分支 7.08/16.82，仍不及 FP 2.98/7.09。表 1 不是整套量化或生产测速；每步校准表、查表或额外注意的代价另计。

### [MobileDiffusion v1](https://arxiv.org/html/2311.16567v1)

原榜 #209；表 4 MS-COCO 的 MD 50/8/1 步 FID 8.65/9.01/11.67，MD-Lite 是另一模型。表 5 本文 iPhone 15 Pro 路径中，MD 8→1 步全程 1,232→238 ms，MD-Lite 1 步 219 ms；SnapFusion 数来自引用的 iPhone 14 Pro，不在同设备对照。不能用本文单步结果承诺所有手机/分辨率或同画质；训练蒸馏、设备加速和质量预算均计。手机架构与采样目标分账，是局部案例，不建议给 Ch24 固定手机阈值。

### [Long Range Abilities of Transformers v1](https://arxiv.org/html/2311.16620v1)

原榜 #238；表 3 同四 LRA 子任务的平均 cT+ALiBi 56.47、ELD 63.16、Smooth 66.00、Smooth+ELD 68.52，Smooth+ALiBi 为 59.92。不是任意位置偏置都和基底正交，图 5 的语言模型实验与 LRA 分类不是一件事；不以合成/分类长度推真实长文质量和生成复杂度。

### [Self-Consuming Training Loop v1](https://arxiv.org/html/2311.16822v1)

原榜 #307；§3–4、图 3–5 都从逻辑表达式生成核验，比较只用自生成、固定真实数据混合及追加新数据方式；早代正确性可改善而 Levenshtein 多样性在长期退化，补新数据比例改变趋势。谱系、筛选、采样覆盖和每轮从头训练与续训不同，不能外推互联网数据、规模或某个通用阈值。

### [Falcon training report v1](https://arxiv.org/html/2311.16867v1)

原榜 #332；九月公开权重、3.5T 和 4K A100 不重计；v1 §5.3 增 p4d 每节点 8×A100 40 GB 与 50 Gbps/GPU 的部署和 TP/PP 分工。作者在每 replica 低于约 64 个 microbatch 的情形认为交错 1F1B 较有用，后续 batch ramp-up 未见收益；通信链路、显存和额外调度费一起验，不用晚出的 v2 或读为任意 64 的部署阈值。 与 [Ch38 异构 stage balance](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要)比较，只新增历史受限数字，不改变应按拓扑、在途微批和实际测量决定的原则。

### [Visual Contrastive Decoding v1](https://arxiv.org/html/2311.16922v1)

原榜 #352；§3、表 1–3 划分 POPE 短答与 GPT-4V 打分长答；表 3 表头为 Accuracy 及 Detailedness，LLaVA-1.5 的相应分数 3.23→4.15、3.54→3.85，不代表逐句事实核验。第二个条件分支和两路 logits 需要额外前向；对照强度、模型、评价者和测试图集限定效果。只采视觉一致性的防御性评估。

### [ADD / SDXL Turbo v1](https://arxiv.org/html/2311.17042v1)

原榜 #399；表 1 的 SD2.1 学生/老师与问卷 ADD-XL 是两套配置；表 1 默认学生一步 FID 20.6、CLIP .319，四步 20.3/.317，不可与图 5/6 人评合成一个最优步数。多步人评、512² 速度计时和教师前向额外训练成本分开。以本窗厂方 03:07 公共公告和同日 CS 首轮原稿为同家族，不把前一日可见性未证的 HF commit 记首公开。 Ch24 已把老师目标、有限步采样和质量／延迟对照分离；本项不从一个版本修订一般机制。

### [LLaMA-VID v1](https://arxiv.org/html/2311.17043v1)

原榜 #400；表 4 在 GQA，只有 content/context/两者为 53.3/54.3/55.5；只看两 token 不是已证明任意帧分辨率/采样率。表 1 短视频零样本对照只用前两阶段，后续长视频还追加长长度训练和字幕等信息；不把视觉 token 减少直接换算到端到端设备速度。

### [MobileCLIP v1](https://arxiv.org/html/2311.17049v1)

原榜 #402；表 1 固定 ViT-B/16、30k iterations，合成 captions 从 IN-val/Flickr 44.5/41.8→51.9/69.3；加入 loss、强增强与 ensemble 是另外几步，不能全归教师，先加 loss 时 Flickr 还降至 66.1。表 3(d) 是 8×A100 80GB、12.8M 样本的每轮训练：实时造描述/嵌入为 21.1 h，预存后 1.3 h，不含造数据、文件与存储开销。iPhone 12 Pro Max、batch=1 是另一项端侧配置，不替预处理或服务器吞吐。Ch27 已按造数、筛选、来源和版本治理分账；只保留设备与数据集局部收益，不把教师组合写成必要配方。

### [DeepSeek LLM 7B/67B release](https://huggingface.co/deepseek-ai/deepseek-llm-67b-chat/raw/79648bef7658bb824e4630740f6e1484c1b0620b/README.md)

四套 HF 权重履历加同日 [官方发布标识](https://twitter.com/deepseek_ai/status/1729881611234431456)约束北京时间。卡说明 Chat 从同规模 Base 做额外指令微调，提到中英 2T tokens；这是发布者声明，不把次年公开配方提前，也不宣称公开数据、训练成本或跨模型同预算性能。

### [AWS Trainium2 announcement](https://press.aboutamazon.com/2023/11/aws-unveils-next-generation-aws-designed-chips)

官网 JSON-LD 把公告定位在 BJT 11-29 00:25。同一份文稿的 up-to 指标、每实例芯片与 UltraCluster 目标属于三个口径，未来可用声明不是当日可购/已跑。没有可比训练步、模型、精度与实测功效，不应据规格作吞吐、成本或采购结论。

### [Bedrock Knowledge Bases GA](https://aws.amazon.com/blogs/aws/knowledge-bases-now-delivers-fully-managed-rag-experience-in-amazon-bedrock/)

从九月预览到本日 GA，原文带时区时间为 BJT 11-29 01:01:11。`Retrieve` 返回片段、来源和检索分，调用方可组合；`RetrieveAndGenerate` 再交给模型并返回引用与短期会话，首次向量库创建、索引更新仍是独立步骤。API 的可观察引用不认证答案、数据新鲜度或 ACL 正确，演示不是量化评测；仅采用接口历史事实。

### [DSI++ v2](https://arxiv.org/html/2212.09744v2)

Replacement #512；[精确父版](https://arxiv.org/html/2212.09744v1)。v2 表 1 的联合样本 U1、只更新 doc ID 时，旧库索引 78.9/查找 Hits@1 32.7，新库 94.6/10.8；全部参数更新的对应新库是 91.8/34.0。v1 已有 replay 和 SAM；v2 新的是这一反证，不移用于任意 RAG 索引。

### [Cross Entropy Difference for Demo Selection v2](https://arxiv.org/html/2305.14726v2)

Replacement #555；[精确父版](https://arxiv.org/html/2305.14726v1)。表 2 同为 256 个小模型训练单位，加入 clusters 先扩大至 2,048 个样本再筛，Davinci 八任务宏平均在 NN/CED/Clusters 为 .629/.648/.645。扩容不保证质量，新增预打分和聚类也不免费；v1 的主方法不重复纳入。

### [DINO + Diffusion Correspondence v2](https://arxiv.org/html/2305.15347v2)

Replacement #557；[精确父版](https://arxiv.org/html/2305.15347v1)。v2 表 3 SPair-71k PCK@.10，训练 bottleneck 上 DINOv2/SD/融合为 69.9/66.3/74.6；无 bottleneck 为 55.6/57.2/64.0。表 6 的错误互补和 per-point/per-image 不同来源说明评价边界。父版已有特征融合，不能把 74.6 说成免训练强度。

### [E3VA v2](https://arxiv.org/html/2306.09729v2)

Replacement #569；[精确父版](https://arxiv.org/html/2306.09729v1)。v2 表 8 Pascal VOC，E3VA／LoRA 训练峰值 4,819／10,127 MB，推理 3,623／3,617 MB、8.5／8.9 batch/s。父版已有绕过骨干反传机制；本次证据不转述为推理变快或参数数直接决定内存。

### [Masked Diffusion v4](https://arxiv.org/html/2306.11363v4)

Replacement #570；[精确父版](https://arxiv.org/html/2306.11363v3)。[v4 表 2](https://arxiv.org/html/2306.11363v4#S4.T2)是 CelebA 64²：U-ViT 与 MaskDM-S 的 FID 为 2.87／2.27，成本为 2.08（估算）／2.09（作者运行）V100-days。[表 3](https://arxiv.org/html/2306.11363v4#S4.T3)是 LSUN Church 64²，§4.3 将 MaskDM-S 的训练预算分为 1.63 预训练和 0.17 微调 V100-days。两阶段机制及 CelebA 的 MaskDM-S 2.09 已见 v3；本次只取新增预算对照，不把估算、换卡折算或额外模型费用当成同卡同条件测速。

### [FELM v2](https://arxiv.org/html/2310.00741v2)

Replacement #619；[精确父版](https://arxiv.org/html/2310.00741v1)。v2 表 4 Vicuna-33B 的 All / segment / vanilla 从 28.7/17.6/79.0 到 28.9/18.0/73.3；All / response / Link 的另一行 F1 40.7→46.4。表 2 分母不动、改动原因未披露；不混 claim 旁列，不推重跑、模型进步或显著性，不看危险例题。

### [Reward SAE v2](https://arxiv.org/html/2310.08164v2)

Replacement #634；[精确父版](https://arxiv.org/html/2310.08164v1)。v2 表 3 是 top-30 特征按模型三次采样、表 4 是 30-token 前缀上 100 个续写的另一模式；Pythia-70m 的 61.2/94.3 与 68.8/137.6 不可互换。新增 GPT-Neo-125m 小模型，不将解释探针当因果、安全或可部署的奖励保证。

### [LoftQ v4](https://arxiv.org/html/2310.08659v4)

Replacement #637；[精确父版](https://arxiv.org/html/2310.08659v3)。v4 表 8 GSM8K、序列 384、batch 1 報 7B/13B 15/24 GB，缺同设置下可比设备与对照，不能改成节省倍数。附录 H 给卷积展开与回折叠，只支持形状构造，不授生产量化 kernel；v3 已有混合层表和关键 2-bit 数值。

### [ShareGPT4V v2](https://arxiv.org/html/2311.12793v2)

Replacement #687；[精确父版](https://arxiv.org/html/2311.12793v1)。v2 Appendix A–D/Table 7 扩展来源和流程，GPT4-Vision／Share-Captioner 名词 27.3%/27.4%、形容词 9.5%/8.8%；不等语义、真实性或模型效果一致。两版 §5.4 的同一 ShareGPT4V-PT-558K 行，表 5 报 MME Perception 1539.8，正文写 1549.8，冲突未修；不择值、不重算相对增益、不把它列为效果证据。44 A100 GPU-days 和 558K 对照已在父版。

### [Griffon v2](https://arxiv.org/html/2311.14552v2)

Replacement #696；[精确父版](https://arxiv.org/html/2311.14552v1)。v2 表 5 7M 综合模型与 4M 特化模型 RefCOCO val 为 89.4/90.1；不能以数据多推同任务更准。表 6 的 24.8 mAP 限 MSCOCO val2017、448 输入，表 7 框匹配协议分开。坐标输出机制在 v1 已有。

### [Video-Bench v2](https://arxiv.org/html/2311.16103v2)

Replacement #711；[精确父版](https://arxiv.org/html/2311.16103v1)。表 2 C-UniVi 平均 33.05→35.31，MSVD-QA 38.15→48.60、TGIF-QA 33.48→41.30；Video-ChatGPT 均值不变，不能认为模型质量无条件改变。表 3 的 D 面板 33.61→35.10、E 面板 33.05→35.31 各有自己的评分器，不混统计口径。

### [CPU Stable Diffusion Quantization v1](https://arxiv.org/html/2311.16133v1)

本日原榜 #26；表 1–2 的 BF16／前十步 BF16 余 INT8／全 INT8 在作者配置下为 6.32／5.5／5.2 s，FID 30.58／30.63／35.46。全 INT8 更快但质量损失更大；位宽切换、ISA 实现和固定分辨率是成本前提，不能推出服务器通用 CPU 加速。

### [Sparsified VideoQA Inputs v1](https://arxiv.org/html/2311.16311v1)

本日原榜 #90；表 4 iVQA 无文本时一/二十片段为 28.65/35.43；一片段再加十词为 29.87，二十片段加十词为 36.01，不能把字幕收益读成视频等价。训练的选择器也要读原观察/训练，有生产成本；固定任务内的片段稀疏不是所有视频语义都可省。

### [Manifold Preserving Guided Diffusion v1](https://arxiv.org/html/2311.16424v1)

本日原榜 #124；图 3–5 只核非敏感 FFHQ 超分输出的 KID、LPIPS 与耗时随 NFE 约束，采样步相同并不由此外推同自动编码器/网络总调用。投影由一套有重构误差的近似支撑，误差修正和额外调用不免费。只采逆问题的图像质量反侧，不采身份指导场景。

### [TextDiffuser-2 v1](https://arxiv.org/html/2311.16465v1)

本日原榜 #141；表 2 相同 LT+RB 方框表示用 Subword/Char 时 Accuracy 15.48/57.58 与 F 分 42.13/75.06；中心点与边界是另一个变量。特定超参、OCR 评分和老师布局与视觉清晰度不同，布局错误可传入图像，不授任意字体或其它域排印能力。

### [Visual Supervision for LVLM v1](https://arxiv.org/html/2311.16479v1)

本日原榜 #151；表 3 同一 epoch 加掩模预测后，Random POPE F1 83.7→84.7、RAH F1 78.7→80.2；某一 POPE 切片为 75.4→75.3。三/五 epoch 同时改变训练量，不能把全差归掩模。仅通用区域依据和视觉事实的防御核证。

### [Partially Shared U-Net v1](https://arxiv.org/html/2311.16488v1)

本日原榜 #159；§3、表 2 的联合补全区别自带图/文与要生成的内容；图 4–6 的相同采样法下训练步收敛比较不等于同设备 wall-clock 或在线吞吐，不同 CFG/条件对评价有影响。共享位置是当前配置的设计选择，不推出模态干扰彻底解除。

### [StraightFM v1](https://arxiv.org/html/2311.16507v1)

本日原榜 #174；§3–4、§5.2 表 2 的 CIFAR-10 FID-50K 中，StraightFM-II 为 2.82，fast-ode 配置 B 为 2.47；少步比较见图 3–4，不能从表 2 单独反推等时、等步或等训练预算。额外教师造配对和学生训练费用需和减少的求解步一起计，真实图像与合成路径不是同一个配对预算。

### [RTLFixer v1](https://arxiv.org/html/2311.16543v1)

本日原榜 #200；表 3 RTLLM 同 GPT-3.5 加反馈/检索，语法成功 73%→93%，仿真 Pass@1 11%→16%；两条指标有巨大差距。工具链、检索库、修订轮次及测试覆盖限制外推，不重现利用、侵入或危险硬件步骤。

### [Accelerator Monitor Placement v1](https://arxiv.org/html/2311.16594v1)

本日原榜 #226；只核防御性的可靠性假设。论文对 N×N 规则阵列的 2N−1 数量结论依赖其故障传播和单 PE 假设；预算不足只能在较大的隔离区域报告，故障同时发生时不能认定有唯一位置。不是实片检测率、自动恢复或全可靠性担保，不记录攻击或规避布点。

### [EMMA v1](https://arxiv.org/html/2311.16714v1)

本日原榜 #274；[v1 PDF 表 2](https://arxiv.org/pdf/2311.16714v1#page=8) 的 ALFWorld 自由表述任务，视觉 EMMA 平均结果 .68（22.0 步），文本 Reflexion 的 .78（17.0）不是同输入；正文还将训练时的视觉/文字行为绑定为同一模拟状态。改善局部模拟成功不能作为真实机器人鲁棒或安全证据。

### [CharacterGLM v1](https://arxiv.org/html/2311.16832v1)

本日原榜 #313；§3–4 点评、人预设角色和交互回馈分开。表 4 CharacterGLM-66B 与 GPT-4 七列有赢有输；§4.2 逐轮选择轨迹不等于各模型独立完整对话。用户反馈和人工口语修订没有等预算端到端消融，不授泛化人设、训练机制首发之外的部署或安全保证。

### [SparseCtrl v1](https://arxiv.org/html/2311.16933v1)

本日原榜 #355；表 1 不缺帧时本法误差 8.92 高于 AD 8.37，掩掉 7/8 时变为 7.40 比 14.84；一致性一列仍需单独看，数值写作原表放大 100 的口径。冻结的底座、可用帧和条件类型不等于开放域严格控制或真实动态模型。

### [Ranni v1](https://arxiv.org/html/2311.17002v1)

本日原榜 #378；表 1 按列读取，与 base 在所测空间/颜色等评价不都是同指标；面板来自另一语言流程，还需对齐图像生成，不能把受控对象渲染的改进直接写成任意指令理解或跳过编辑质量验证。其语义属性/位置不同于 TextDiffuser-2 的逐词排印位置。

### [MVBench v1](https://arxiv.org/html/2311.17005v1)

本日原榜 #379；§3 任务从静态能力转向时间顺序、动作和变化；表 2 同 VideoChat2 文本/视频总体 34.7/51.1，VideoChatGPT 采 100 而大多模型为 16 帧，不是等观测预算。题型与选项形成的语言先验仍可能残留，不当跨域视频能力总榜。

### [EILEV v1](https://arxiv.org/html/2311.17041v1)

本日原榜 #398；§3–5 表 1、图 4–7 分开 shot 数、动词/名词新颖性与训练集大小，按语义与字面指标分别评价；高频动作和稀有动作依赖构造的数据划分。公开视觉语言模型和不同交错训练预算不可直接归因为单一推理示例，限第一人称动作描述。

### [Adaptive Steps for Preconditioned SGD v1](https://arxiv.org/html/2311.16956v1)

本日原榜 #467；§3–7 的保证需要论文给定二次目标、方差或插值假设，带噪情形的期望结果允许停在邻域而非全轨零误差。图 7.5 经典图像任务只是实验，不能将效果挪至任意预训练或证明相同设置下一定优于当前优化器。估计量的记录和额外计算也需入账。

### [Predicated Diffusion v1](https://arxiv.org/html/2311.16117v1)

同日原榜 #13；表 2 区分可表达的约束，表 3–4 仅列对象和属性配对的定性示例；图中更符合条件不能当作整体成功率、光照/遮挡的泛化或用户任务成本。额外的注意力指导影响采样过程，不能信任生成图作为逻辑校验器。

### [ERASER v1](https://arxiv.org/html/2311.16136v1)

同日原榜 #27；只核非操作性的保留/删除服务评估。表 3 在 PURCHASE 和三个视觉集上分列 AWT 与 NoR；固定 20 个分片、5,000 请求且删除请求占 10%。Imagenette 的 DIMP 为 AWT 14.76、NoR 500，DTTP 则为 521.77、405。少重训可能付出更长等待，服务等待和单次重训时间不互换；不证明数据已从权重可验证移除或服务合规。

### [Diffusion Ensembles for Shortcut Bias v1](https://arxiv.org/html/2311.16176v1)

同日原榜 #54；图 3–6 与表 1 将生成反例难度、真实 OOD、分歧函数和平均性能分开；增加分歧并不稳定等价于提高验证准确率。合成生成器质量和覆盖是额外条件，领域/合成任务不授真实群体无偏与上线可靠性。

### [Learning-Speed Aware Sampling v1](https://arxiv.org/html/2311.16361v1)

同日原榜 #104；表 4 corrupted CIFAR-10 的 DINO 四列前一项 52.79→54.73、最右 30.33→32.85，说明局部变化非只对一种 SSL。采样依赖增广相似性和训练速度的代理，不能按代理宣告去掉全部捷径或把被排除的领域实例当成证据。

### [CDEval v1](https://arxiv.org/html/2311.16421v1)

同日原榜 #123；表 4 GPT-4 同一 UAI 代理量在 Family 与 Wellness 为 .2658/.5932；图 4 的英文、德文、中文条件另有变化。likelihood 是该量表的模型响应，不是人群民调或文化真值；量表构造与翻译影响外推。

### [CLAP Prompt Robustness v1](https://arxiv.org/html/2311.16445v1)

同日原榜 #131；表 2 SUN09 CLIP→CLAP 三提示均值 72.4→66.2，标准差 1.57→0.81；VOC2007 均值 81.5→83.1，方差也下降。训练加入增广与特征投影的费用不同，稳不代表域间平均变强。

### [ChartLlama v1](https://arxiv.org/html/2311.16483v1)

同日原榜 #155；表 2 的 ChartQA 本模型 Human/Augmented 为 48.96/90.36，两种问题集差异不应被平均掩盖。表 3 的图表生成/编辑评价采用另一套打分协议；自造数据、渲染错误、评审开销要算，不承诺任意真实图表的数值正确。

### [ArGue v1](https://arxiv.org/html/2311.16494v1)

同日原榜 #163；表 3 逐项去除属性相关设计，表 1 基础与新类别依赖各自对照；只保留同任务内属性引导对提示适配的选择，不把语言模型生成的属性当作真实因果因素或跨类无成本迁移。术语和对照不与 CLAP 方差汇总。

### [LLMGA v1](https://arxiv.org/html/2311.16500v1)

同日原榜 #169；同表 1 SD1.5 的原/微调 FID 142.86/141.99，LLMGA-13B 接未微调/微调为 145.97/136.23；部分收益依赖扩散训练而非加文本规划就有。短描述扩写改变任务与计算预算，不能与严格遵循原约束的编辑等同。

### [RankingGPT v1](https://arxiv.org/html/2311.16720v1)

同日原榜 #277；表 4 的领域内/外分列，不同 BLOOM 规模别混；560M 的 LoRA 对完整在两列为 63.9/53.7 vs 64.3/53.7，基本同域改不保证外域。排序评分和继续训设置不是在线 RAG 检索 SLO，计算与标注预算随设置改变。

### [RELIC v1](https://arxiv.org/html/2311.16842v1)

同日原榜 #321；表 1 InstructGPT／ChatGPT 的标注数据上 AUROC .856/.764，图 6 显示追加采样后边际收益下降；十人用户研究的可用性评分和句子真假判别非同一证据。只保留调查接口，不能让同模型多次一致替代独立来源。

### [RichDreamer v1](https://arxiv.org/html/2311.16918v1)

同日原榜 #350；表 2 ND-only 几何 CLIP 24.1070、外观 29.5379；ND+SD 为 25.8820/31.7099，两项是渲染后指标，不直接验证真实网格精度、遮挡或者纹理复原。加数据和不同先验要另计，不把结果合成通用 3D 表现。

### [Causal Information Minimization v1](https://arxiv.org/html/2311.16941v1)

同日原榜 #358；§3–5 图 5–7 比较两类 VQA 阶段解释，并在表 1 锁定 VQA-CP / IVQA-CP 测试与额外 MFLOPs 口径。自动生成偏差特征是代理，构造的因果解释不是已验证真实世界因素消除。只采受限评价和反侧。

### [Diff3F v1](https://arxiv.org/html/2311.17024v1)

同日原榜 #389；表 4 的 SHREC’19/20 在 1% 容差下，完整为 26.41/72.60，去 ball query 为 25.72/74.10；某分支不在每个数据集同向。渲染、生成、视角融合和几何距离都计；不把纹理图像嵌入直接当同胚或精确语义匹配。

### [Comparative Reasoning v4](https://arxiv.org/html/2305.14457v4)

Replacement #553；[确版父版](https://arxiv.org/html/2305.14457v3)。父版 ChatGPT 行 HotpotQA 是 EM/F1 73.45/62.68，2WikiQA 82.95/74.33；v4 分别写 62.68/73.45、74.33/82.95，平均 35.85、其它后续列不动。这是两对评价列的数值交换，不足以认定作者重跑或任何准确率改进。

### [Negative Feedback Training v2](https://arxiv.org/html/2305.14561v2)

Replacement #554；[确版父版](https://arxiv.org/html/2305.14561v1)。v2 表 2 的 OVF 预训后未适配／加 50 epoch／加 100 epoch 为 10.75/55.97/57.15；从头 200 epoch 为 63.50，不能当相同训练预算；IRS 是独立方法。只支持模拟器件变异下的稳健性评价，不是芯片量产、物理攻击或防御保证。

### [HiFA v3](https://arxiv.org/html/2305.18766v3)

Replacement #563；[确版父版](https://arxiv.org/html/2305.18766v2)。v2 已比较删除 image-space loss；v3 图 5 改列 latent-only/image-only 与完整对照，图 6–7 增替代 distortion 和不同退火曲线。新的是证据边界，非整套 3D 机制重发；图像和深度图为定性样本，不用它们证明真实几何误差或总耗时普遍改善。

### [CLIP-DIY v2](https://arxiv.org/html/2309.14289v2)

Replacement #616；[确版父版](https://arxiv.org/html/2309.14289v1)。v2 新增 A.3.4/表 5，针对 PASCAL VOC 的 21 类拆整体 mIoU；椅、桌等常部分可见的类别被作者列为低表现，敏感的是前置 objectness。v1/v2 ViT-B/32 的 59.9/31.0 主表一致；保留失败诊断，不从附录重写主结果。

### [Hypothesis Refinement v2](https://arxiv.org/html/2310.08559v2)

Replacement #636；[确版父版](https://arxiv.org/html/2310.08559v1)。子版表 12 在 MiniARC 的 GPT-4 IO/修订流程平均调用 3.0/27.2，所报费用 6.4/36.5 美分，只是作者当时配置，非当前价格建议。表 2/13 规则可读偏好不等执行正确率；噪声、示例提示和额外调用一起改变，不能把新分析写成通用推理机制首发。

### [CORE-MM v2](https://arxiv.org/html/2311.11567v2)

Replacement #680；[确版父版](https://arxiv.org/html/2311.11567v1)。v2 附录表 6 只在 47 个多图样本，GPT-4V 拼图/分别供图为 57.61/71.19；Fuyu-8B 为 8.21/7.16，方向相反。测试人口、输入能力与提示差异决定是否可比，不能这组子集替全榜或推广全部视觉模型。

### [MVControl v2](https://arxiv.org/html/2311.14494v2)

Replacement #695；[确版父版](https://arxiv.org/html/2311.14494v1)。v1 已有相对视图与边缘条件；v2 [附录 D](https://arxiv.org/html/2311.14494v2#A4)明确按同类训练设置另训深度条件版，[图 6](https://arxiv.org/html/2311.14494v2#A2.F6)在 HTML 中排于附录 B.1。新增证据只支持另训后得到的定性多视图结果，不证明原边缘 checkpoint 零样本接收深度，也没有 3D 几何误差、等耗时或相同质量的对照。本日仅采用条件扩展。

### [Panacea v1](https://arxiv.org/html/2311.16813v1)

New #305；§3–4 的训练/推理分单帧多视图与后续时序，表 1 只报告生成质量。表 3 的检测 mAP 仅真数据/仅生成/混合为 34.5/22.5/37.1；混合增益不支持直接换掉真实数据，训练量、场景、可用标注是费用。只采离线生成/检测用途，不证明实车闭环或物理安全。

## 5. 缺口与下一步

**本窗终态保留项：** 下列日期、机构档案、来源权限及未决主张不用于正面证据、不进入 Books，也不支撑无遗漏、性能或安全保证。仅按所列条件重开对应材料。

- #67 [AR 文生图预训练反例 v1](https://arxiv.org/html/2311.16201v1)：[NeurIPS workshop 同家族稿](https://openreview.net/pdf?id=PxiuaUKf8y#page=1)已经有 Fig.3 的 HQITP-134M 与等模型初始化、表 1 的 5B token 文本能力衰退、Fig.6 的对齐反证，未建立本窗可独用的新对照。PMLR 后来[因双投政策撤回 workshop 版](https://proceedings.mlr.press/v239/zhang23a/zhang23a.pdf)，不等于撤回 arXiv 稿或证实实验错。论坛挑战、公开 API 403、同期回放索引空；接受通知日不等公开日。只在取得这份 workshop 正文范围和可见时钟、或能识别当窗 arXiv 独有实质新增时重开；不收为当窗 Books 或正面证据。

- Google DeepMind 选择档当日四条的机构卡，均不足以证明当日已发技术正文。USC/SODA 的 arXiv 归 BJT 11-30，Soft Mining/Keypoints 的公开元数据更晚。只在带原始时间字段的 11-29 作者叶页或明确可见的确版附件出现时，重开对应家族；不领下一窗。
- Qwen 72B 的上传仅是 commit 时钟；官方发布链为 11-30，须以 11-29 同期公有可见性证据重开。Stability 早期权重对象同样不以 commit 时间提前，已证 11-29 发布时点见源记录。
- [Anthropic](https://www.anthropic.com/research)、[Google Research](https://research.google/pubs/)、[Meta](https://ai.meta.com/research/publications/)、[Moonshot](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/)及[MiniMax](https://www.minimax.io/blog)需 §2 列明的同期实体、原文或公开材料版本。混元保持暂停，只有新增授权可恢复。
- Seed ID 13 [Diffusion Glancing Transformer](https://arxiv.org/abs/2212.10240v2) 不计本窗候选。v1 已有同一方法，v2 确有新评价但在 [BJT 11-30 的 CS Replacement #430](https://web.archive.org/web/20231130040911id_/https://arxiv.org/list/cs/new) 公告，不把 11-29 提交或 CMS 标签当公开时钟。仅在取得 BJT 11-29 已公开 v2 同等增量的确版原件才重开该项；另 1 条目录实体须带题名、原件和公开日补查。#167 MagicAnimate 的早期确版与判重见[来源台账](../_sources/daily-20231130/DISCOVERY.md#机构补查与首公开反证)，只在发现 arXiv v1 相对 11-23 正文的具体采用增量时重核。
- ShareGPT4V v2 的总表与正文存在 1539.8/1549.8 冲突，本窗只采谱系披露，不采用该结果。仅凭作者更正或能确定同一指标、数据和计算规则的原始可比结果定点重开。

## 6. 复核

复核者：本会话与 Dirac（均非本日报作者 Nash）

结论：通过

- 对照 [原榜、首发、机构和抽核回执](../_sources/daily-20231130/CALIBRATION.md)及 [独立确版回执](../_sources/daily-20231130/REVISIONS-CALIBRATION.md)复核全部拟入选项；逐项核 44 个新证据、3 个表外事件和原拟 19 个版本差额，保留 18 个。#626 补注不改变评价，移出；#570、#695 定位已改；#687 性能冲突隔离。具名反证、安全、设计与重要修订排除另查，其他排除按来源和主题抽核，不将抽核写成原榜全文或全版本审阅。
- 复核 #67 的 workshop 同证据及 PMLR 撤回范围、#167 的旧确版、Seed 的次日原榜，未挪动其他候选日期。平台与机构档案终态缺口保留在 §5。
- [Books 比对](../_sources/daily-20231130/DISCOVERY.md#books-具体比对)核到实际落点：Ch49 分开读带宽、反量化和端到端测量，Ch38 已独立算 stage 及跨节点代价，Ch24 已区分求值成本与轨迹长度，Ch27 已分列谱系和效果，Ch76 已分检索证据及生成。因此不写固定性能系数，不新增共享改动，无 Books 写后项。
- V3 窗口、结构和本地相对链接校验通过。
