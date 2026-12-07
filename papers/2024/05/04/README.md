# Daily Research — 2024-05-04

**规范：** V3
**窗口：** 2024-05-03 ～ 2024-05-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:58:31+08:00

## 1. 结论

- DiffusionPipe 在同步训练中提前准备同作业下一轮的冻结编码。重排真正成立的条件包括依赖不变、输出齐备并按训练配置重分微批，空档不够时仍须运行剩余部分。Ch38 增加这一断面，与独立副任务的两项原做法相邻。
- DynaMo 的置信缩短可改变一次发出几个 token，HLSTransform 的 FPGA 通路则受数据布局和实际位宽限制。两者的论文对照都应随模型、选择或后端保留，服务质量不能由一个计时推完。
- Friday 原榜共 710 项。本报保留 67 个家族，17 深入、50 标准，其中 10 项重要修订不重评分。Books 整合 1 项、已有覆盖 2 项、64 项仅报告，当窗已验收。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API](https://developers.openai.com/api/docs/changelog) 和 [Python 上传](https://pypi.org/pypi/openai/json)，核 1.25.1、1.25.2 相邻边界。 | 受阻 | 可见发布及包没有同日正面信号，早年研究目录缺完整日页。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview)、[Python 历史上传](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 可读 SDK 历史无本窗上传，旧研究日目录未证。 |
| SRC-GOOGLE-AI | [DeepMind Publications p6](https://deepmind.google/research/publications/page/6/)、[Blog p9](https://deepmind.google/blog/page/9/) 到 p11、[Google Research 2024](https://research.google/pubs/?category=2024)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog) / [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 已检查 | [ICLR May3 目录](https://deepmind.google/blog/google-deepmind-at-iclr-2024/)为既有材料和后续会期入口，不以该日补发其指向的论文，不重触已停论坛。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog p13](https://ai.meta.com/blog/?page=13)–[p14](https://ai.meta.com/blog/?page=14)、[工程五月档](https://engineering.fb.com/2024/05/)及 [Llama 3 主线](https://github.com/meta-llama/llama3/commits/main/?since=2024-05-02&until=2024-05-04)。 | 受阻 | 主线日期切片无提交，工程与博客只限现可见目录。共同作者的新论文依 arXiv 原榜证日期。 |
| SRC-QWEN | [原博客 p7](https://qwenlm.github.io/page/7/) 至 p8，Qwen 原 [Git 主线](https://github.com/QwenLM/Qwen/commits/main/?since=2024-05-02&until=2024-05-04)及后续历史仓当前分支。 | 已检查 | 04-25 到 05-11 的作者目录夹住本日，所查分支窗口无可见提交，不扩及未列仓。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)、[V2 发布记](https://github.com/deepseek-ai/DeepSeek-V2)与 [旧 LLM 主线](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2024-05-02&until=2024-05-04)。 | 受阻 | V2 开源记为 05-06，现 API 历史早界 05-17，不能据其倒推当前日的早期 API 或其它提交。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[Changelog](https://platform.kimi.com/blog/posts/changelog)和[官方 GitHub](https://github.com/MoonshotAI)。 | 受阻 | 官方 changelog 04-30 Tool Calling 和 05-29 Blog 上线夹住本日，无当日明示条；未恢复早年研究目录及完整仓史。 |
| SRC-TENCENT-HUNYUAN | 用户停止整个来源，以及已识别相同身份。 | 受阻 | 本日未访问，只有明确授权重开时继续。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p4](https://www.zhipuai.cn/zh/news?page=4)、[发布](https://docs.z.ai/release-notes/new-released)、GLM-4、CogVideo、CogVLM 的 05-02–04 主支日期查询。 | 受阻 | 三个可读现主支当段均无提交；现代 Research 不能证明旧目录完整。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers)及带官网语言字段的 2024 双类 0/20/40/60。 | 受阻 | 论文实见 47/52，博客 2/31。两类都已回到实际末页，缺约定条目内容，不扩推历史全覆盖。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[站点索引](https://ernie.baidu.com/sitemap-0.xml)、[原 Releases](https://github.com/PaddlePaddle/ERNIE/releases) 与 develop 日期过滤。 | 受阻 | 当前时间切片无提交，旧机构博客及修订历史仍缺日档。 |
| SRC-XIAOMI-MIMO | [网站](https://mimo.xiaomi.com/)、[作者仓](https://github.com/XiaomiMiMo/MiMo)和 [初期确切论文](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 本窗早于登记中的 MiMo 公开研究系列。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog)技术目录、[Agent 技术博客](https://agent.minimax.io/docs/techblog)、组织仓及双语新闻 p8–10。 | 受阻 | 对应新闻页内容没有可用的本日日级区间，技术目录未覆盖 2024-05。 |
| SRC-ARXIV | [Friday 05-03 原榜](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new)，3 次更晚原榜同位置及 3 份前榜，同步核 OAI 与 DataCite。 | 已检查 | 实见 414 New、59 Cross、237 Replacement。按主题筛选，只将实际用项绑定确切正文与版本。 |
| SRC-MLSYS | arXiv DiffusionPipe 正文定点触发 [会稿](https://proceedings.mlsys.org/paper_files/paper/2024/hash/45c1f6a8cbf2da59ebf2c802b4f742cd-Abstract-Conference.html) 与 [会期](https://mlsys.org/Conferences/2024)。 | 已检查 | 只查同族角色和可证日期，会议 05-13–16，不当本日的又一次发布。 |
| SRC-OPENREVIEW | ICLR 议程中的已知论坛入口只为识别链接角色。 | 未触发 | 已知 Google 论坛停点沿用，议程无独立新方法，不请求链接。 |

[原始来源与停点](../_sources/daily-20240504/SOURCE_EVIDENCE.md) · [精确版本和筛选](../_sources/daily-20240504/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SHED 用单独效用估计挑选 SFT 数据](https://arxiv.org/html/2405.00705v1) | 2024-05-03 | §3.2 的数据子集价值用 Shapley 式边际贡献和近似计算决定，§4 对比数据量、采样策略及所用任务。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [交互反事实分开可查案例与聚合归因](https://arxiv.org/html/2405.00708v1) | 2024-05-03 | §3.1–3.3 以某一输出的改写前后行为连接单例和聚集词项，后文的用户访问和人工评价约束工具读法。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [文本反事实的生产与判卷分开验收](https://arxiv.org/html/2405.00722v1) | 2024-05-03 | §§3–4 把生成与判别按最小改动、目标标签和自然度测试；人工／自动意见分歧及持有的分类器会改变赢家。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LoRA Land 补充共享基座的实际请求测量](https://arxiv.org/html/2405.00732v1) | 2024-05-03 | 2–3 月作者活动已公开同家族的适配和单卡共享路径，3 月演示亦给多基座得分。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [HLSTransform 将 Llama 型推理映射到 FPGA 数据通路](https://arxiv.org/html/2405.00738v1) | 2024-05-03 | §3.1–3.3 与 §4 把 INT8 分组、tile/内存阵列分割、流水与 AXI burst 同状态和访问路径一起按器件约束分配。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [蒸馏的注意力多样性与 logits 忠实度分别测](https://arxiv.org/html/2405.00739v1) | 2024-05-03 | §§4.1–4.3/6.1–6.3 用注意图 IoU、模型依赖及扰动强度比较 ensemble，避免把单个拟合指标当解释。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Llip 为多种可配字幕保留条件嵌入](https://arxiv.org/html/2405.00740v1) | 2024-05-03 | §3 将图像表示的若干方式与字幕相关混合，§§5–7 用同一预训练配置调整图像／文字对分布，再测零样本和不同检索模式。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [把次优行为纳入奖励学习但保守解释](https://arxiv.org/html/2405.00746v1) | 2024-05-03 | §§3–5 在有限训练场景给未充分支持的行为加悲观先验，比较有无人评分及次优示范的学习。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SPO 用软偏好对照二元 DPO](https://arxiv.org/html/2405.00747v1) | 2024-05-03 | §§3–6 把软偏好作为目标并比较加权版本及所列基线。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CLIPArTT 用测试批结构生成软监督](https://arxiv.org/html/2405.00754v1) | 2024-05-03 | §3.2–3.3 与 §5 在 CLIP 上构造批内软目标和轻量适配，比较表征、温度及分类偏移。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [扩散奖励监督插到多个噪声阶段](https://arxiv.org/html/2405.00760v1) | 2024-05-03 | §3.2 将某些中间去噪状态引入奖励训练，§4.1–4.3 同作者比较不同阶段、基座和奖励。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SCAR 联合排多模型与异构芯粒的数据流](https://arxiv.org/html/2405.00790v1) | 2024-05-03 | §IV–V 比较预排窗、芯粒可选映射与跨芯粒中间量，调度对硬件拓扑和负载先验敏感。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [多对象布局独立评价空间条件和生成](https://arxiv.org/html/2405.00791v1) | 2024-05-03 | §4.2–4.6 将布局来源、位置关系及生成指标分开，对比更简单布局器。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SonicDiffusion 的音频条件通过门控交叉注意力进入图像模型](https://arxiv.org/html/2405.00878v1) | 2024-05-03 | §§3.2–3.5 将音频投影、冻结图像先验和音频引导编辑分开，§4 做图像与音频配对实验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DynaMo 的联合概率近似与动态退回](https://arxiv.org/html/2405.00888v1) | 2024-05-03 | §3.1–3.2 将 AR 基座扩成多 token 预测头，以独立位置分布构造候选后再由共现统计约束近似联合分数，置信不足时缩短为较短 span。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` · [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-verification-是分布契约) |
| [LOTUS 的数据 patch 选择和权重剪枝不能一同归功](https://arxiv.org/html/2405.00906v1) | 2024-05-03 | §3–4/Figs.2–5 在所用 ViT/CIFAR10 分开测试注意力 patch 选择、单次幅值删权重及后续稀疏组合。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [EchoScene 在图结构上交换局部生成条件](https://arxiv.org/html/2405.00915v1) | 2024-05-03 | §4.2–4.5 的 graph echo 让关系信息在 layout 和形状扩散分支间参与计算；§5 分别验布局、形状和关系。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LLaVA 视频扩展把人类行为数据与内容测量分开](https://arxiv.org/html/2405.00942v1) | 2024-05-03 | §§2.1–2.2 和 §3.1–3.2 以 BLIFT 人类行为描述增强所测 LLaMA-Vid，控训练输入及目标视频集合。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [流式稠密检索需要定期检验语料质心](https://arxiv.org/html/2405.00975v1) | 2024-05-03 | PLAID SHIRTTT 正文系统及 Tables 1–3 比固定质心、流中训练和 oracle；索引预处理、候选召回与相关度随历史采样漂移。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [自然语言偏好对约束代理做贝叶斯更新](https://arxiv.org/html/2405.00981v1) | 2024-05-03 | §4 的 utility beliefs 和选问把文本解释、采集与采集函数分开，受控作者样本比较问题预算。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [图像生成局部干预只定位特定概念作用](https://arxiv.org/html/2405.01008v1) | 2024-05-03 | §5.1–5.2 在交叉注意力干预后同时查目标概念和其他内容，实验属所用扩散模型和概念。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [少样本视觉增类分开新类吸收与旧类保持](https://arxiv.org/html/2405.01040v1) | 2024-05-03 | §§4.1–4.4 与 §5 在固定视觉语言骨干条件下比较初始训练、新类样本和旧类准确率。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DiPac 把可微粒子状态接到受限接触规划](https://arxiv.org/html/2405.01044v1) | 2024-05-03 | §IV 与实体/仿真实验比较从观测构造可变形粒子状态、可微滚动和候选树更新。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [从动作文本提取对象状态再交视觉模型](https://arxiv.org/html/2405.01090v1) | 2024-05-03 | §§3.1–3.2 和实证分离状态概念标签的模型提取、视频帧监督和识别测试。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CoViS-Net 用跨相机条件推共享空间表示](https://arxiv.org/html/2405.01107v1) | 2024-05-03 | 原方法与受测实体/仿真比较相机位置及多机观测覆盖，保持有限台架中的共享表征、相对空间预测与控制效果分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [学得稀疏表示用块上界跳过无效访问](https://arxiv.org/html/2405.01117v1) | 2024-05-03 | 原系统与 Tables 1–3 比 SPLADE 倒排空间、精确与近似候选处理延迟。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [多轮文档问答把对话生成和证据验收分开](https://arxiv.org/html/2405.01121v1) | 2024-05-03 | §§4.1–4.2、5.1–5.2 先生成会议记录上的多轮问答和出处，再人工核内容。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GroupedMixer 把图像熵编码的上下文拆分成组](https://arxiv.org/html/2405.01170v1) | 2024-05-03 | 原设计与率失真实验给组内与跨组 token mixer，不同解码次序改变可见条件和串行量。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Imagine2touch 把触觉预测和机器人反馈分别核验](https://arxiv.org/html/2405.01192v1) | 2024-05-03 | 原文方法和小型普通台架用视觉推低维触觉表征，实际触碰/抓取的监督和控制效果另测。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TRAMBA 用频率和硬件预算检查语音增强](https://arxiv.org/html/2405.01242v1) | 2024-05-03 | §§3.1–3.3 与 §4 区分骨传导语音的输入约束、混合网络和模型代价，按任一测试硬件和声学分布测误差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DiffusionPipe 把下一轮的冻结编码放进训练气泡](https://arxiv.org/html/2405.01248v1) | 2024-05-03 | §3.2/Fig.9 的预热及跨迭代数据流与 §5/Alg.1/Fig.12 的分样本执行相交，训练骨干的 optimizer 边界仍同步，冻结产物需跨轮保留并按微批重分。 3 + 3 + 3 = 9 | 深入完成 | 整合 `TRAIN-PIPELINE-PARALLEL` · [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#bubble-从哪里来) |
| [LLM 作标注器先验人与数据量尺应配对](https://arxiv.org/html/2405.01299v1) | 2024-05-03 | §§3.1–3.4 区分标注群体、问法、任务和聚合；与人工参考比较的相符性不等标签真值或替代所有采集，各基准保可用范围。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [提问翻译与单语言监督并非同一训练分布](https://arxiv.org/html/2405.01345v1) | 2024-05-03 | §§3.1–3.3 比较两阶段训练、不同推理数据的多语言译写与规模，保训练语言、原测试语言及翻译器混淆。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [主体生成把通用引导同身份条件拆开](https://arxiv.org/html/2405.01356v1) | 2024-05-03 | §3.2 与 §4.1–4.4 对 ELITE、文本反演和所用主体适配配方分别比较；原基座和引导改动会改变主体相似及可编辑性，不能由单项视觉相似度授权面向真实个体的行为。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ATOM 在像素训练前保合成样本的注意混合](https://arxiv.org/html/2405.01373v1) | 2024-05-03 | 原设计与 §§4.1–4.3 比较小型蒸馏样本的结构、训练预算和模型转移。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [自然语言解释经形式化后仍要验对应命题](https://arxiv.org/html/2405.01379v1) | 2024-05-03 | §§3.1–3.3、4.1–4.6 分别验转换、构造证明和检查修订，包含结果以及平凡证明的混杂；符号验证只读已经形式化的命题，形式化是否忠实、前提是否正确仍须单独确认。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [有接触的末端力命令与本体估计分工](https://arxiv.org/html/2405.01402v1) | 2024-05-03 | §§III–V 将策略中的位置/力条件、依赖本体感知的力估计及训练随机化分开；原仿真力误差与有限普通实体操作分项验证。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MiniGPT-3D 以 2D 先验分阶段对齐点云](https://arxiv.org/html/2405.01413v1) | 2024-05-03 | §§3.1–3.3 结合冻结视觉先验与点特征接入语言模型，分阶段训练和专家混合的局部作用由原评测限定。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [StoryDiffusion 补两条生成路径的受控对照](https://arxiv.org/html/2405.01434v1) | 2024-05-03 | 05-01 北京日已有一致性注意力与语义运动两张作者原图，本窗只采用确切技术稿的比较、消融和盲评。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [视觉语言适配同时依赖检索方法与消费方式](https://arxiv.org/html/2405.01468v1) | 2024-05-03 | §§2.2–2.3、3.2–3.3 对照检索得来的特征 cache、数据混合和适配方式。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [IntervenGen 用干预生成有限机器人训练分布](https://arxiv.org/html/2405.01472v1) | 2024-05-03 | 原方法与实证分开预设编辑和带物理约束的数据产出，原普通操作任务用于比较有限数据及失败。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视觉修辞的题目类型与解释指标应分开](https://arxiv.org/html/2405.01474v1) | 2024-05-03 | §§3–4 分别构造比喻、惯用表达、反讽与幽默的图文样本并测作者模型，保任务分组和解释评价。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [NeMo-Aligner 补 PPO 执行组件的分步计时](https://arxiv.org/html/2405.01481v1) | 2024-05-03 | v0.1、v0.2 及更早厂商文已公开框架与 TRT-LLM rollout，本窗按 exact v1 Table 3 补逐一去掉四组件的训练步计时。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MANTIS 把多图交错指令对照到单图与多图双任务](https://arxiv.org/html/2405.01483v1) | 2024-05-03 | §2.1–2.3 的交错 SFT 数据允许在训练中监督多图关系，§3.3–3.5 区分多图、单图分数及长视频条件。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LocInv 将属性词对齐到反演区域](https://arxiv.org/html/2405.01496v1) | 2024-05-03 | §§3.2–3.4 和 §4 用反演时文本/空间约束控制编辑区域，对照图像保留和改动。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [D2PO 在策略产生新样本时重新训练评价器](https://arxiv.org/html/2405.01511v1) | 2024-05-03 | §3 与 §§5–6 对照固定及适应判别器、DPO/PPO 及奖励在变化输出分布的准确度。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [FLAME 的事实监督进入 SFT 和偏好训练两阶段](https://arxiv.org/html/2405.01525v1) | 2024-05-03 | §3 诊断作者传记和帮助性奖励下的事实竞争，§4–5 用模型可支持的数据和较事实敏感的偏好对照。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Track2Act 区分粗点轨迹与闭环残差](https://arxiv.org/html/2405.01527v1) | 2024-05-03 | §§3.2–3.4 以视频训练预测点运动，然后据轨迹提议和闭环策略校正完成有效普通台架；§§4–5.3 把已有知识、控制成功率和域转移分开，轨迹预测不证生成真实动力学。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Plan-Seq-Learn 将子目标排序、视觉进度和局部控制分开](https://arxiv.org/html/2405.01534v1) | 2024-05-03 | §§3.3–3.5 与 §§4–5 在原普通机器人控制及模拟任务中分开计划依赖、弱进度判断与低层 RL。长任务成功率不能把生成计划自动当动作授权或真实控制证据。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Prometheus 2 把量表直接分与成对判卷分开](https://arxiv.org/html/2405.01535v1) | 2024-05-03 | §3.1–3.4 归并不同判卷模型及数据，§§5.1–5.3 比直接有尺度评分和 pair 排序、固定 rubric 与人评 / 商业 judge 的一致性。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` · [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的误差会传入总体比例和下游统计) |
| [单对图片风格提取与生成时引导分开验收](https://arxiv.org/html/2405.01536v1) | 2024-05-03 | §§3.2–3.3、4.2–4.3 比单 image pair 的部分内容/风格和进一步生成，自带配对与预训练模型决定可转移边界；不能从局部示范推任意参照风格和输入。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [C-LoRA 补长序列生成对照](https://arxiv.org/html/2304.06027v2) | 2024-05-03 | v2 §5/Fig.7 把同一序列扩到 50 个概念并报告后段失效，ImageNet-R 在 v1 已有。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CLIP4STR 补自回归预训练基线对照](https://arxiv.org/html/2305.14014v3) | 2024-05-03 | v3 附录 C/Table XI 新加不同预训练路线的结果对照，v2 已有计时和清理后数据。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [翻译自改写补双语译文整体质量对照](https://arxiv.org/html/2306.03856v2) | 2024-05-03 | v2 §4.2/Fig.1 右将双语整体偏好另测，v1 已有人工作译文自然度对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [边缘联邦微调补多优化器与到目标损失的通信对照](https://arxiv.org/html/2310.03150v2) | 2024-05-03 | v1 已含 Orin/A100、FLAN-T5/SAMSum。v2 §§5.2–5.3 另加 100 客户端中采 10 的优化器和累计通信对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [语义索引器追加码字碰撞和冷启动分析](https://arxiv.org/html/2310.07815v2) | 2024-05-03 | v2 §4 和附录 Tables 12–15 有码字人验、时延、零样本及 commitment loss，v1 已有索引器主体。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SIFT 新增稀疏更新的条件化 PAC-Bayes 解释](https://arxiv.org/html/2312.11875v2) | 2024-05-03 | v1 已有初始化与梯度谱对照，v2 §3.1 和附录 A 加 PAC-Bayes 框架，所印归一仍有问题。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [代词一致性补推理提示与最终回答对照](https://arxiv.org/html/2404.03134v2) | 2024-05-03 | v1 已有无关句与标准 prompting，v2 附录 I.2/Figs.10–11 另测两个零样本推理提示。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [WorkBench 分开查阅输出、变更后状态和副作用](https://arxiv.org/html/2405.00823v1) | 2024-05-03 | WorkBench 分开查阅输出、变更后状态和副作用。 2+2+2=6 | 标准完成 | 仅报告 |
| [ComDML 按设备与链路共同分配去中心化训练](https://arxiv.org/html/2405.00839v1) | 2024-05-03 | ComDML 按设备与链路共同分配去中心化训练。 2+2+2=6 | 标准完成 | 仅报告 |
| [MTD 把跨语言训练与同语相关性教师拆开](https://arxiv.org/html/2405.00977v1) | 2024-05-03 | MTD 把跨语言训练与同语相关性教师拆开。 2+2+2=6 | 标准完成 | 仅报告 |
| [PEER 把相关文档曝光与普通排名效用分开](https://arxiv.org/html/2405.00978v1) | 2024-05-03 | PEER 把相关文档曝光与普通排名效用分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [零件感知的 3D 解码与渲染梯度代理分工](https://arxiv.org/html/2405.00998v1) | 2024-05-03 | 零件感知的 3D 解码与渲染梯度代理分工。 2+2+2=6 | 标准完成 | 仅报告 |
| [AB-Training 分组更新低秩因子后重建原形状](https://arxiv.org/html/2405.01067v1) | 2024-05-03 | AB-Training 分组更新低秩因子后重建原形状。 3+3+2=8 | 深入完成 | 仅报告 |
| [FedSGC 按局部梯度与全局一致性共同生长掩码](https://arxiv.org/html/2405.01189v1) | 2024-05-03 | FedSGC 按局部梯度与全局一致性共同生长掩码。 2+2+2=6 | 标准完成 | 仅报告 |
| [FedDiff 的客户端合成与服务端训练分账](https://arxiv.org/html/2405.01494v1) | 2024-05-03 | FedDiff 的客户端合成与服务端训练分账。 2+2+2=6 | 标准完成 | 仅报告 |
| [AmrCoT 测显式语义图是否真能改善生成](https://arxiv.org/html/2405.01502v1) | 2024-05-03 | AmrCoT 测显式语义图是否真能改善生成。 2+2+2=6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [SHED 用单独效用估计挑选 SFT 数据](https://arxiv.org/html/2405.00705v1)

[原榜 New #18](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item18)，`2405.00705v1`。§3.2 的数据子集价值用 Shapley 式边际贡献和近似计算决定，§4 对比数据量、采样策略及所用任务。价值依参考模型和评价集而非单样本永恒属性，打分与复训成本另算。

### [交互反事实分开可查案例与聚合归因](https://arxiv.org/html/2405.00708v1)

[原榜 New #20](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item20)，`2405.00708v1`。§3.1–3.3 以某一输出的改写前后行为连接单例和聚集词项，后文的用户访问和人工评价约束工具读法。可控文本改写不足以识别权重中的因果机制，反事实质量与可读性要另核。

### [文本反事实的生产与判卷分开验收](https://arxiv.org/html/2405.00722v1)

[原榜 New #28](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item28)，`2405.00722v1`。§§3–4 把生成与判别按最小改动、目标标签和自然度测试；人工／自动意见分歧及持有的分类器会改变赢家。保固定文本任务及其量尺，不能当普适因果标注或质量保证。

### [LoRA Land 补充共享基座的实际请求测量](https://arxiv.org/html/2405.00732v1)

[原榜 New #30](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item30)，`2405.00732v1`。2–3 月作者活动已公开同家族的适配和单卡共享路径，3 月演示亦给多基座得分。此项只保 exact v1 §6.2–6.3/Tables 9–11 的 base-only、25 adapter 及副本/并发对照，带宽、TTFT、生成间隔与排队应分别计。作者测 80GB A100、指定模型与两分钟样本，不认证全部请求零切换开销。Ch30/Ch56 的适配器常驻和调度边界已有，留版本测量。

### [HLSTransform 将 Llama 型推理映射到 FPGA 数据通路](https://arxiv.org/html/2405.00738v1)

[原榜 New #31](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item31)，`2405.00738v1`。§3.1–3.3 与 §4 把 INT8 分组、tile/内存阵列分割、流水与 AXI burst 同状态和访问路径一起按器件约束分配。§4.1–4.3 是 110M Llama 型模型的量化 PPL、单设备时延和功耗测量。GPU 不具相同定制 INT8 路径，因此节能、吞吐各以原对照为限，不能折算大模型或成熟 GPU 内核。

### [蒸馏的注意力多样性与 logits 忠实度分别测](https://arxiv.org/html/2405.00739v1)

[原榜 New #32](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item32)，`2405.00739v1`。§§4.1–4.3/6.1–6.3 用注意图 IoU、模型依赖及扰动强度比较 ensemble，避免把单个拟合指标当解释。特定 ImageNet 与增强配对可支持所观察差异，注意图相似不能证明唯一迁移原因。

### [Llip 为多种可配字幕保留条件嵌入](https://arxiv.org/html/2405.00740v1)

[原榜 New #33](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item33)，`2405.00740v1`。§3 将图像表示的若干方式与字幕相关混合，§§5–7 用同一预训练配置调整图像／文字对分布，再测零样本和不同检索模式。不同图文采样改变难度，不能把改进归成纯规模或任意歧义都能保留。

### [把次优行为纳入奖励学习但保守解释](https://arxiv.org/html/2405.00746v1)

[原榜 New #36](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item36)，`2405.00746v1`。§§3–5 在有限训练场景给未充分支持的行为加悲观先验，比较有无人评分及次优示范的学习。反馈样本与状态分布改变收益，此项只说明所用仿真任务，不授现场操作或安全判断。

### [SPO 用软偏好对照二元 DPO](https://arxiv.org/html/2405.00747v1)

[原榜 New #37](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item37)，`2405.00747v1`。§§3–6 把软偏好作为目标并比较加权版本及所列基线。对话胜率、评价模型和 pair 数据生成条件共同影响结果，软权不自动成为人类真实偏好概率。

### [CLIPArTT 用测试批结构生成软监督](https://arxiv.org/html/2405.00754v1)

[原榜 New #42](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item42)，`2405.00754v1`。§3.2–3.3 与 §5 在 CLIP 上构造批内软目标和轻量适配，比较表征、温度及分类偏移。依赖测试批组成与近邻，实例不稳定或流式单样本时不能继承同样收益。

### [扩散奖励监督插到多个噪声阶段](https://arxiv.org/html/2405.00760v1)

[原榜 New #44](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item44)，`2405.00760v1`。§3.2 将某些中间去噪状态引入奖励训练，§4.1–4.3 同作者比较不同阶段、基座和奖励。中间代理与最终图像、人类偏好和附加计算分开验，限制在原图像模型。

### [SCAR 联合排多模型与异构芯粒的数据流](https://arxiv.org/html/2405.00790v1)

[原榜 New #46](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item46)，`2405.00790v1`。§IV–V 比较预排窗、芯粒可选映射与跨芯粒中间量，调度对硬件拓扑和负载先验敏感。作者使用建模／模拟，未把模型端批次、并发和真实硅上延迟单独闭合。

### [多对象布局独立评价空间条件和生成](https://arxiv.org/html/2405.00791v1)

[原榜 New #47](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item47)，`2405.00791v1`。§4.2–4.6 将布局来源、位置关系及生成指标分开，对比更简单布局器。有限位置组合的成绩不能推出任意物体或遮挡边界已解，分类和合成偏差另计。

### [SonicDiffusion 的音频条件通过门控交叉注意力进入图像模型](https://arxiv.org/html/2405.00878v1)

[原榜 New #90](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item90)，`2405.00878v1`。§§3.2–3.5 将音频投影、冻结图像先验和音频引导编辑分开，§4 做图像与音频配对实验。任务受声音与物体的配对分布、监督和引导强度约束，单指标不证明跨域可控或音视频同步。

### [DynaMo 的联合概率近似与动态退回](https://arxiv.org/html/2405.00888v1)

[原榜 New #94](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item94)，`2405.00888v1`。§3.1–3.2 将 AR 基座扩成多 token 预测头，以独立位置分布构造候选后再由共现统计约束近似联合分数，置信不足时缩短为较短 span。§4 按 Pythia 系列与 7B 变体比较生成长度、PPL 指标和质量；移动阈值改变输出策略。没有独立 target verifier 按位置提交的分布等价证书，固定基准也不能推生产解码吞吐。Ch48 已区分 proposal 置信与提交权。

### [LOTUS 的数据 patch 选择和权重剪枝不能一同归功](https://arxiv.org/html/2405.00906v1)

[原榜 New #102](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item102)，`2405.00906v1`。§3–4/Figs.2–5 在所用 ViT/CIFAR10 分开测试注意力 patch 选择、单次幅值删权重及后续稀疏组合。组合明显退步，因此不能从单项准入推出剪枝路径仍有效，单模型、训练步和 FLOPs 等需单列。

### [EchoScene 在图结构上交换局部生成条件](https://arxiv.org/html/2405.00915v1)

[原榜 New #107](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item107)，`2405.00915v1`。§4.2–4.5 的 graph echo 让关系信息在 layout 和形状扩散分支间参与计算；§5 分别验布局、形状和关系。不能由改一节点后输出一致推全局不漂移或高精度闭环物理。

### [LLaVA 视频扩展把人类行为数据与内容测量分开](https://arxiv.org/html/2405.00942v1)

[原榜 New #116](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item116)，`2405.00942v1`。§§2.1–2.2 和 §3.1–3.2 以 BLIFT 人类行为描述增强所测 LLaMA-Vid，控训练输入及目标视频集合。数据混合与表示共同改变结果，行为语句覆盖不等普遍物理理解。

### [流式稠密检索需要定期检验语料质心](https://arxiv.org/html/2405.00975v1)

[原榜 New #136](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item136)，`2405.00975v1`。PLAID SHIRTTT 正文系统及 Tables 1–3 比固定质心、流中训练和 oracle；索引预处理、候选召回与相关度随历史采样漂移。仅为受测检索流的维护决策，延迟不能直接套到 RAG 生成链。

### [自然语言偏好对约束代理做贝叶斯更新](https://arxiv.org/html/2405.00981v1)

[原榜 New #141](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item141)，`2405.00981v1`。§4 的 utility beliefs 和选问把文本解释、采集与采集函数分开，受控作者样本比较问题预算。已观测偏好与真实稳定权重不是单一量，语义映射、重复提问与校验成本仍在。

### [图像生成局部干预只定位特定概念作用](https://arxiv.org/html/2405.01008v1)

[原榜 New #158](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item158)，`2405.01008v1`。§5.1–5.2 在交叉注意力干预后同时查目标概念和其他内容，实验属所用扩散模型和概念。局部因果响应不证明全权重中唯一知识位置或开放语义无损编辑。

### [少样本视觉增类分开新类吸收与旧类保持](https://arxiv.org/html/2405.01040v1)

[原榜 New #175](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item175)，`2405.01040v1`。§§4.1–4.4 与 §5 在固定视觉语言骨干条件下比较初始训练、新类样本和旧类准确率。任务顺序、类分布和旧类回归指标须随种子验，不能把增类成绩推广为长期无忘却。

### [DiPac 把可微粒子状态接到受限接触规划](https://arxiv.org/html/2405.01044v1)

[原榜 New #178](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item178)，`2405.01044v1`。§IV 与实体/仿真实验比较从观测构造可变形粒子状态、可微滚动和候选树更新。少量普通物体台架只支持原接触和材料域，自匹配粒子、摩擦及真实控制鲁棒仍要另验。

### [从动作文本提取对象状态再交视觉模型](https://arxiv.org/html/2405.01090v1)

[原榜 New #203](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item203)，`2405.01090v1`。§§3.1–3.2 和实证分离状态概念标签的模型提取、视频帧监督和识别测试。叙述与实际画面时序不同步时应复核标签，所测正确率不是事实或状态转移的全量保证。

### [CoViS-Net 用跨相机条件推共享空间表示](https://arxiv.org/html/2405.01107v1)

[原榜 New #214](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item214)，`2405.01107v1`。原方法与受测实体/仿真比较相机位置及多机观测覆盖，保持有限台架中的共享表征、相对空间预测与控制效果分开。只讨论普通机器人空间任务，时钟、视角分布与验证资产不可省。

### [学得稀疏表示用块上界跳过无效访问](https://arxiv.org/html/2405.01117v1)

[原榜 New #223](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item223)，`2405.01117v1`。原系统与 Tables 1–3 比 SPLADE 倒排空间、精确与近似候选处理延迟。剪枝减少排序资源的同时要比较相关度与索引容量；保精确方法假设和所测语料，不能由查询毫秒推出 RAG 总账。

### [多轮文档问答把对话生成和证据验收分开](https://arxiv.org/html/2405.01121v1)

[原榜 New #226](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item226)，`2405.01121v1`。§§4.1–4.2、5.1–5.2 先生成会议记录上的多轮问答和出处，再人工核内容。跨会议、事实覆盖、答复流畅与校验成本分别看，生成问答不替代来源。

### [GroupedMixer 把图像熵编码的上下文拆分成组](https://arxiv.org/html/2405.01170v1)

[原榜 New #249](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item249)，`2405.01170v1`。原设计与率失真实验给组内与跨组 token mixer，不同解码次序改变可见条件和串行量。模型码率、重建分数、实际编码解码时延依形状和平台分别验收。

### [Imagine2touch 把触觉预测和机器人反馈分别核验](https://arxiv.org/html/2405.01192v1)

[原榜 New #261](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item261)，`2405.01192v1`。原文方法和小型普通台架用视觉推低维触觉表征，实际触碰/抓取的监督和控制效果另测。接触与材料标签代理不能推出任意真实物体或操作的安全性。

### [TRAMBA 用频率和硬件预算检查语音增强](https://arxiv.org/html/2405.01242v1)

[原榜 New #280](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item280)，`2405.01242v1`。§§3.1–3.3 与 §4 区分骨传导语音的输入约束、混合网络和模型代价，按任一测试硬件和声学分布测误差。不能从窄带复原比率推出普通直播、外场降噪或真实体验。

### [DiffusionPipe 把下一轮的冻结编码放进训练气泡](https://arxiv.org/html/2405.01248v1)

[原榜 New #283](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item283)，`2405.01248v1`。§3.2/Fig.9 的预热及跨迭代数据流与 §5/Alg.1/Fig.12 的分样本执行相交，训练骨干的 optimizer 边界仍同步，冻结产物需跨轮保留并按微批重分。§6 的 AWS A100 比较用 Stable Diffusion v2.1、ControlNet 与指定级联配置；有接近 DeepSpeed-P 的级联结果，部分填空消融有明确形状，不能外推任意通信或重算调度。Ch38 已整合。

### [LLM 作标注器先验人与数据量尺应配对](https://arxiv.org/html/2405.01299v1)

[原榜 New #305](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item305)，`2405.01299v1`。§§3.1–3.4 区分标注群体、问法、任务和聚合；与人工参考比较的相符性不等标签真值或替代所有采集，各基准保可用范围。

### [提问翻译与单语言监督并非同一训练分布](https://arxiv.org/html/2405.01345v1)

[原榜 New #326](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item326)，`2405.01345v1`。§§3.1–3.3 比较两阶段训练、不同推理数据的多语言译写与规模，保训练语言、原测试语言及翻译器混淆。不会由选定语言和数学结果推出其它文化或域上的收益。

### [主体生成把通用引导同身份条件拆开](https://arxiv.org/html/2405.01356v1)

[原榜 New #333](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item333)，`2405.01356v1`。§3.2 与 §4.1–4.4 对 ELITE、文本反演和所用主体适配配方分别比较；原基座和引导改动会改变主体相似及可编辑性，不能由单项视觉相似度授权面向真实个体的行为。

### [ATOM 在像素训练前保合成样本的注意混合](https://arxiv.org/html/2405.01373v1)

[原榜 New #339](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item339)，`2405.01373v1`。原设计与 §§4.1–4.3 比较小型蒸馏样本的结构、训练预算和模型转移。缓解局部合成瓶颈仍依受测数据模型，不能从小数据集速度推通用生成与检索效率。

### [自然语言解释经形式化后仍要验对应命题](https://arxiv.org/html/2405.01379v1)

[原榜 New #342](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item342)，`2405.01379v1`。§§3.1–3.3、4.1–4.6 分别验转换、构造证明和检查修订，包含结果以及平凡证明的混杂；符号验证只读已经形式化的命题，形式化是否忠实、前提是否正确仍须单独确认。只采合成普通逻辑题。

### [有接触的末端力命令与本体估计分工](https://arxiv.org/html/2405.01402v1)

[原榜 New #348](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item348)，`2405.01402v1`。§§III–V 将策略中的位置/力条件、依赖本体感知的力估计及训练随机化分开；原仿真力误差与有限普通实体操作分项验证。控制界限与状态估计不能由任务成功率替代。

### [MiniGPT-3D 以 2D 先验分阶段对齐点云](https://arxiv.org/html/2405.01413v1)

[原榜 New #354](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item354)，`2405.01413v1`。§§3.1–3.3 结合冻结视觉先验与点特征接入语言模型，分阶段训练和专家混合的局部作用由原评测限定。点密度、尺度及语言输出质量分别看，3D 生成或实际几何保证未验证。

### [StoryDiffusion 补两条生成路径的受控对照](https://arxiv.org/html/2405.01434v1)

[原榜 New #361](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item361)，`2405.01434v1`。05-01 BJT 已有[作者原图 2（CSA）](https://web.archive.org/web/20240501090616id_/https://storydiffusion.github.io/MagicStory_files/structure0.jpg)及[原图 3（语义运动）](https://web.archive.org/web/20240501120348id_/https://storydiffusion.github.io/MagicStory_files/structure1.jpg)，两机制均见[05-02 Daily](../02/README.md)。v1 §§4.1–4.5/Tables1–3/Fig.6 补同 50 步 DDIM 下的图片 SDXL 与过渡 SD1.5 独立对照，视频约千条以相同端帧与 SEINE/SparseCtrl 比较，另有改 CSA 采样率／外部参考和 30 人每人 50 题的随机顺序盲评。据这些指标只能讨论一致性和受测视觉过渡，不把端帧条件或偏好当真实物理约束。

### [视觉语言适配同时依赖检索方法与消费方式](https://arxiv.org/html/2405.01468v1)

[原榜 New #379](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item379)，`2405.01468v1`。§§2.2–2.3、3.2–3.3 对照检索得来的特征 cache、数据混合和适配方式。取回样本数量不等监督质量，所选任务与估计的检索成本界定效果。

### [IntervenGen 用干预生成有限机器人训练分布](https://arxiv.org/html/2405.01472v1)

[原榜 New #382](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item382)，`2405.01472v1`。原方法与实证分开预设编辑和带物理约束的数据产出，原普通操作任务用于比较有限数据及失败。合成反事实不能替代真实干预或越出控制器允许域。

### [视觉修辞的题目类型与解释指标应分开](https://arxiv.org/html/2405.01474v1)

[原榜 New #383](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item383)，`2405.01474v1`。§§3–4 分别构造比喻、惯用表达、反讽与幽默的图文样本并测作者模型，保任务分组和解释评价。语言文化及合成模板改变题面，不能据综合分判断全部视觉理解。

### [NeMo-Aligner 补 PPO 执行组件的分步计时](https://arxiv.org/html/2405.01481v1)

[原榜 New #387](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item387)，`2405.01481v1`。v0.1、v0.2 和早期厂商文已有框架、分布式角色与 TRT-LLM rollout。exact v1 §3.5/Table 3 在 Llama 2 70B actor、13B critic、512 条 rollout、8+2 个 H100 节点下，各自去掉 TRT-LLM 集成、引擎 refit、异步 actor–critic 请求或生成工作池。Table 3 取首步引擎构建后的五个 PPO 步，refit 避免重编译仍有同步及模型副本成本。Ch31 已承载权重与执行同步，表中单项计时也不用于累加预测其它集群。

### [MANTIS 把多图交错指令对照到单图与多图双任务](https://arxiv.org/html/2405.01483v1)

[原榜 New #388](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item388)，`2405.01483v1`。§2.1–2.3 的交错 SFT 数据允许在训练中监督多图关系，§3.3–3.5 区分多图、单图分数及长视频条件。额外数据和底座会影响比较，不能外推任意图数、交换顺序或跨图证据可追。

### [LocInv 将属性词对齐到反演区域](https://arxiv.org/html/2405.01496v1)

[原榜 New #395](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item395)，`2405.01496v1`。§§3.2–3.4 和 §4 用反演时文本/空间约束控制编辑区域，对照图像保留和改动。区域注意力指标只是代理，属性组合、失败及新增反演时间需分别验收。

### [D2PO 在策略产生新样本时重新训练评价器](https://arxiv.org/html/2405.01511v1)

[原榜 New #402](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item402)，`2405.01511v1`。§3 与 §§5–6 对照固定及适应判别器、DPO/PPO 及奖励在变化输出分布的准确度。只用作者限定的良性评价任务，判别器噪声和高质量样本预算不能归为普适收敛。

### [FLAME 的事实监督进入 SFT 和偏好训练两阶段](https://arxiv.org/html/2405.01525v1)

[原榜 New #407](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item407)，`2405.01525v1`。§3 诊断作者传记和帮助性奖励下的事实竞争，§4–5 用模型可支持的数据和较事实敏感的偏好对照。自动事实断言分数、回答长短及指令遵从不是同一保护；有限受测传记与 TruthfulQA 不授通用事实或真实检索正确性。训练信号取舍由 Ch31/Ch34 既有层承载。

### [Track2Act 区分粗点轨迹与闭环残差](https://arxiv.org/html/2405.01527v1)

[原榜 New #408](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item408)，`2405.01527v1`。§§3.2–3.4 以视频训练预测点运动，然后据轨迹提议和闭环策略校正完成有效普通台架；§§4–5.3 把已有知识、控制成功率和域转移分开，轨迹预测不证生成真实动力学。

### [Plan-Seq-Learn 将子目标排序、视觉进度和局部控制分开](https://arxiv.org/html/2405.01534v1)

[原榜 New #411](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item411)，`2405.01534v1`。§§3.3–3.5 与 §§4–5 在原普通机器人控制及模拟任务中分开计划依赖、弱进度判断与低层 RL。长任务成功率不能把生成计划自动当动作授权或真实控制证据。

### [Prometheus 2 把量表直接分与成对判卷分开](https://arxiv.org/html/2405.01535v1)

[原榜 New #412](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item412)，`2405.01535v1`。§3.1–3.4 归并不同判卷模型及数据，§§5.1–5.3 比直接有尺度评分和 pair 排序、固定 rubric 与人评 / 商业 judge 的一致性。评价者、预置参考和任务决定外推；相关不替所需校准或真实人工评分。Ch66 已将量表和参考人群分账。

### [单对图片风格提取与生成时引导分开验收](https://arxiv.org/html/2405.01536v1)

[原榜 New #413](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item413)，`2405.01536v1`。§§3.2–3.3、4.2–4.3 比单 image pair 的部分内容/风格和进一步生成，自带配对与预训练模型决定可转移边界；不能从局部示范推任意参照风格和输入。

### [C-LoRA 补长序列生成对照](https://arxiv.org/html/2304.06027v2)

[原榜 Replacement #512](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item512)，`2304.06027v2`。[前一精确版](https://arxiv.org/html/2304.06027v1) 对读。v2 §5/Fig.7 用 CelebA-HQ 和 Google Landmarks v2 做 50 概念顺序学习，报告长序列后段可落后于 Textual Inversion。ImageNet-R 分类在 v1 已有；当前生成对照的长度和概念混合均有约束，不能给通用遗忘率。

### [CLIP4STR 补自回归预训练基线对照](https://arxiv.org/html/2305.14014v3)

[原榜 Replacement #516](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item516)，`2305.14014v3`。[前一精确版](https://arxiv.org/html/2305.14014v2) 对读。v2 已有推理计时和清理后基准。v3 附录 C/Table XI 将 CLIP4STR 与 DTrOCR 等自回归预训练路线并列，各数据集优势不同。预训练数据规模和公开重现条件不同，表只回答这些据报识别分数的取舍，未隔离架构或数据和成本的因果效应。

### [翻译自改写补双语译文整体质量对照](https://arxiv.org/html/2306.03856v2)

[原榜 Replacement #522](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item522)，`2306.03856v2`。[前一精确版](https://arxiv.org/html/2306.03856v1) 对读。v1 §3.3 已让评者比较译文自然度。v2 §4.2/Fig.1 右另给中英双向整体质量对照，让双语评者同时看原句和两份译文或判平，分别比较 Refine Contrast 与直接译文、人类参考。它限制以自然度替代整体偏好的判断，未测其它方向或多轮生成开销。

### [边缘联邦微调补多优化器与到目标损失的通信对照](https://arxiv.org/html/2310.03150v2)

[原榜 Replacement #558](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item558)，`2310.03150v2`。[前一精确版](https://arxiv.org/html/2310.03150v1) 对读。v1 已有 10 台 Jetson AGX Orin 64GB、FLAN-T5/SAMSum 的 A100/Orin 单步测试及局部 FedAvg。v2 §5.2/Fig.5 对比四类联邦优化器、100 客户端每轮 10，§5.3/Table1 另比较全参数与 PEFT 达所测最低验证损失的累计通信。目标损失、更新频率、拓扑和服务器成本应分开，不能由单步台架外推全局节能。

### [语义索引器追加码字碰撞和冷启动分析](https://arxiv.org/html/2310.07815v2)

[原榜 Replacement #561](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item561)，`2310.07815v2`。[前一精确版](https://arxiv.org/html/2310.07815v1) 对读。v2 §4 和附录 Tables 12–15 有码字人验、时延、零样本及 commitment loss，v1 已有索引器主体。可读码字与检索/生成时延、公开相关性和召回条件分账。

### [SIFT 新增稀疏更新的条件化 PAC-Bayes 解释](https://arxiv.org/html/2312.11875v2)

[原榜 Replacement #587](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item587)，`2312.11875v2`。[前一精确版](https://arxiv.org/html/2312.11875v1) 对读。v1 §§3.1–3.2/Figs.1–3 已含预训练与随机初始化的投影、梯度稀疏观测。v2 §3.1/Eqs.1–3 与附录 A 试用先验与后验解释预训练可能集中假设空间。所印有限假设集的均匀先验写法未归一，且总体和经验量记号混杂，现有文字不足以采用为经验泛化、稳定秩或性能保证，只保留新增解释与局限。

### [代词一致性补推理提示与最终回答对照](https://arxiv.org/html/2404.03134v2)

[原榜 Replacement #654](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item654)，`2404.03134v2`。[前一精确版](https://arxiv.org/html/2404.03134v1) 对读。v1 §§7–9 已有干扰和标准提示。v2 附录 I.2/Figs.10–11 用 FLAN-T5-xxl 的同组模板比较标准提示与两个零样本推理提示，把最终答案和推理文本内可提取答案分开读；含无关句时两种读出都较弱。证据限作者合成模板与模型，未量定模型内部求解或真实群体表现。

### [WorkBench 分开查阅输出、变更后状态和副作用](https://arxiv.org/html/2405.00823v1)

[原榜 New #66](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item66)，`2405.00823v1`。§§3.1–3.4、4.1–4.2/Fig.2/Table5 用五个模拟业务库组织 69 个任务模板和 690 个实例，读任务以预期结果判，写任务检查预定结束状态，额外/有害变化另计。候选工具仅必需项和全部 26 项使实验结果不同，受测模拟不验证线上权限或真实业务。

### [ComDML 按设备与链路共同分配去中心化训练](https://arxiv.org/html/2405.00839v1)

[原榜 New #74](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item74)，`2405.00839v1`。§§III–V/Fig.2/Tables I–II 按算力和传输配对，让快设备处理慢设备的一些层，两端通过局部损失和中间激活衔接；较深卸载会增加快端和通信等待。目标准确率和计时依 CIFAR 设定、设备配对及链接，不能推一般异构任务的等价训练或比例节省。

### [MTD 把跨语言训练与同语相关性教师拆开](https://arxiv.org/html/2405.00977v1)

[原榜 New #137](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item137)，`2405.00977v1`。§§3–5/Table2–3 由单语教师给翻译得到的同语言样本打分，再比较三种 mini-batch 的语言配比。原 MAP 与 Recall 接近的同时 nDCG@20 可变，增加语言也出现退步。只支持原多语检索语料，对代码混用和线上切片未验证。

### [PEER 把相关文档曝光与普通排名效用分开](https://arxiv.org/html/2405.00978v1)

[原榜 New #138](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item138)，`2405.00978v1`。§§3–4/Fig.1/Table1 在同排序上检查跨语言曝光、相关文档的理想比较基准与常规相关性。PEER 和 AWRF 可随 cutoff 或列表变动发生相对变化，α-nDCG 在原 CLEF/NeuCLIR 样本较随相关性。该标签和曝光模型是评价条件，不能授其他人口公平。

### [零件感知的 3D 解码与渲染梯度代理分工](https://arxiv.org/html/2405.00998v1)

[原榜 New #152](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item152)，`2405.00998v1`。§§3.2–3.4/Eqs.9–11、§4.3/Figs.2/5/Tables2–3 联用 3D latent diffusion 和 part-aware decoder；渲染信号回传用省略 3D AE decoder Jacobian 的代理。ShapeNet 四种类别和有限模块消融只在作者设置对照质量，不能认证精确反向或真实几何。

### [AB-Training 分组更新低秩因子后重建原形状](https://arxiv.org/html/2405.01067v1)

[原榜 New #191](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item191)，`2405.01067v1`。§3/Alg.1/Fig.2 先全形状 DP 热身，SVD 丢小奇异值，再让一半组训 A、另一半训 B，组内保另一因子固定。跨进程分别平均 A/B（包括各自冻结副本）再重建原形状并做传统 DP 回弹；A/B 平均后的乘积不保证等于完整权重平均。形状切换需要重新处理 optimizer 状态和学习率。§4/Figs.1/3/6 测 ViT/ResNet/VGG 与相应图像集的通信量和质量，不能外推 LLM 等价更新；已有 Ch36 的通信与局部更新不变量保留，特定视觉配方只报告。

### [FedSGC 按局部梯度与全局一致性共同生长掩码](https://arxiv.org/html/2405.01189v1)

[原榜 New #259](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item259)，`2405.01189v1`。§§3.1–3.3、§4/Tables1–2 把设备端候选稀疏更新与服务端聚合时的梯度一致性分工，报告固定稀疏和传输约束下对 non-IID MNIST/CIFAR 的收益。分布、空间与额外元数据影响总费用，不把符号一致性当任意分布下的可靠方向。

### [FedDiff 的客户端合成与服务端训练分账](https://arxiv.org/html/2405.01494v1)

[原榜 New #393](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item393)，`2405.01494v1`。§§3–5/Fig.5/Tables1–4 先由各客户端训练局部条件生成器，再从生成样本训练服务器分类器。过滤、受测客户端分布与固定隐私预算限制效用差额；质量和隐私预算分别检验，不由样本是合成的推单个客户端隐私已经获得保证。只采受限学习和评估的结果。

### [AmrCoT 测显式语义图是否真能改善生成](https://arxiv.org/html/2405.01502v1)

[原榜 New #397](https://web.archive.org/web/20240503011728id_/https://arxiv.org/list/cs/new#item397)，`2405.01502v1`。§§2.4、3.2、4.1–4.3/Tables3–4 在同模型与任务设定加入 AMR 中间表达，保留逐题帮助和伤害及 GPT-4 多数任务均分降低。解析器质量、额外文本预算和任务目标相关，显式中间结构不是模型真实推理的证明。

## 5. 缺口与下一步

### 本窗终态保留项

- 混元整源及同一身份遵守已停止授权，未访问。Google 会页中已停止的论坛不打开。只有用户明确重开或交付获授权的确切原文件，才定点查对应身份。
- OpenAI、Anthropic、Meta、DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 的早期日页受限于当前目录及各原件范围。§2 和[源侧记](../_sources/daily-20240504/SOURCE_EVIDENCE.md)分列实际终止位置。可得同期官方日页、具体发布版本或原实验才定点重开，现代索引及阴性分支不得代答。
- LoRA Land 博客原入口 403 后停止。只采用已取得的 3 月作者活动、讲义和 5 月所列实测，博客正文日期和精确差额留等获授权原件。NeMo-Aligner 给既有系统的原文实验证据，0.3.0 现有发布页 404 不推实际发布时钟；只有到达原发布或制品可认定此独立角色。
- 上述终态保留项不用于正面证据、Books 或无遗漏断言。普通领域和安全范围排除、修订对照及日期去重由[侧记](../_sources/daily-20240504/PAPER_NOTES.md)留查。

## 6. 复核

复核者：/root/weekly_org（非作者）
结论：通过

按北京时间 05-03 单日复算原公告 710 个 ID 和 414/59/237 榜位。67 项写入逐一绑定实际原榜，含 60 个 New 与 7 个 Replacement，三个已知家族只收当日主要证据差额。独立把各候选的正文方法、对照和限制同报告核对。改正了 StoryDiffusion 的早项目两机制和当日新对照的边界，并按原件明确 30 人各 50 题。R558 保留新增多优化器和累计通信对照，R587 保留新分析与未闭合的公式表述，均将旧版共同实验剥离。补入九项通过范围与证据检验，包括普通沙盒读写量尺、分层设备传输、低秩因子分组和可复查的负面例。

对纠错和重要修订线索定点复核 11 个排除版本 #546/550/605/616/646/664/674/694/702/705/706。另抽查榜上题域与理由，含 N53 原企业应用、N156 端侧语音测量、N67 与 N148 任务/教师局限、N99 与 N210 纯游戏或图节点分布、N27/N211 安全范围和 C418/C422 医疗范围，不扩读操作细节。其他明确排除仍按原主题边界处理。来源现行 14 行与实际按需入口已查到明确停止位置。机构早期档案、具名版本 403/404 和用户全源停止只作终态保留。

作者校验通过 V3 格式与一致性、67 个采用 ID 到原榜位置匹配、12 个本地链接、254 项仓库测试、42 项脚本测试和 Git 空白检查。

DiffusionPipe Ch38 写前对照 v1 §3.2/Fig.9 与 §5/Alg.1/Fig.12，并由 `/root` 核 `Bubble 从哪里来` 对前后相邻 FreeRide 与 PipeFill 的 owner。写后 `/root` 核 `e5e3b62ec4a032ad…` → `3d2367af55f4eb7…` 只新增一段与源标记 `SF-2024-ARXIV-2405-01248`，原暂存对象 `a39a9070bad9b5ee5644a70f60faf33e868d3f6b` 保全。实际段明确剩余同步与重分微批、随机语义与成本，写后通过。
