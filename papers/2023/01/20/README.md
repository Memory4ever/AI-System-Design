# Daily Research — 2023-01-20

**规范：** V3
**窗口：** 2023-01-19 ～ 2023-01-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:52:54+08:00

## 1. 结论

导航模仿阶段达到相同训练成功率，不代表后续强化学习能追平；生成检测从整篇换成单句，结论也可能反转。对照要匹配实际交付的阶段和粒度。

CS 公告 341 条是原始查漏表。按主题筛选和日期去重后入选 11 个家族，均完成标准审阅、仅报告，未改书。另核清两份期刊稿均在本窗前上线，未重复计入。文中指标为作者离线评估，未对比线上吞吐、并发或 SLO。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；无匹配条目 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，语言、视觉及生成模型年度回顾，按原论文去重；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；未定位当日主线发布 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [官方 CS 公告](https://web.archive.org/web/20230119103247id_/https://arxiv.org/list/cs/new)；Thu, 19 Jan，新 188、交叉 33、替换 120，十二分类定向检查至 341/341，见[筛选](../_sources/daily-20230120/SCREEN.md) | 已检查 | 限清单主题 |
| 表外：[IEEE](https://ieeexplore.ieee.org/abstract/document/10018437) | CXL 原刊 01-17 上线，另核 [TMM 原刊](https://web.archive.org/web/20250322032001id_/https://ieeexplore.ieee.org/abstract/document/10017364/) 的题摘、DOI 和 01-18 在线日期 | 已检查 | 仅核两稿的提前发表 |
| 表外：[Elsevier](https://web.archive.org/web/20240415220642id_/https://www.sciencedirect.com/science/article/abs/pii/S0306457322002497) | 按 PII S0306457322002497 核 07295 题名、DOI、上线与卷期字段 | 已检查 | 仅核此稿 |
| 补检：[Crossref](https://api.crossref.org/) | 按两条 DOI 查登记与上线字段，见 §5 | 已检查 | created 不等于发表 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [The moral authority of ChatGPT](https://arxiv.org/pdf/2301.07098v1) | 2023-01-19 | 标明建议来自模型未必消除行为影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：假设情境，不是行为改变保证 |
| [Curriculum Script Distillation for Multilingual Visual Question Answering](https://arxiv.org/pdf/2301.07227v1) | 2023-01-19 | 多语视觉问答对文字系统和混写方式敏感；2 + 1 + 2 = 5 | 标准完成 | 仅报告：翻译质量与词汇暴露未隔离 |
| [PIRLNav: Pretraining with Imitation and RL Finetuning for ObjectNav](https://arxiv.org/pdf/2301.07302v1) | 2023-01-19 | 示范来源改变后续强化学习可达表现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ObjectNav 中人类轨迹与自动轨迹并不等价 |
| [Face Recognition in the age of CLIP & Billion image datasets](https://arxiv.org/pdf/2301.07315v1) | 2023-01-19 | 通用图像向量可能携带身份信息，规模并非单调指标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：封闭图库结果不等于真实检索隐私保证 |
| [Towards Models that Can See and Read](https://arxiv.org/pdf/2301.07389v1) | 2023-01-19 | 外部文字能以独立模态接入通用视觉问答；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖 OCR 质量和混合训练 |
| [Temporal Perceiving Video-Language Pre-training](https://arxiv.org/pdf/2301.07463v1) | 2023-01-19 | 合成长视频边界让图文预训练得到局部时序监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不同读出并不都受益于双目标 |
| [Image Embedding for Denoising Generative Models](https://arxiv.org/pdf/2301.07485v1) | 2023-01-19 | 确定性扩散反演的重建误差随输入来源变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同种子跨网络一致仅有示例 |
| [Graphix-T5: Mixing Pre-Trained Transformers with Graph-Aware Layers for Text-to-SQL Parsing](https://arxiv.org/pdf/2301.07507v1) | 2023-01-19 | 图关系注入的连接方式会反转结构先验收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖数据库模式及链接规则 |
| [Joint Representation Learning for Text and 3D Point Cloud](https://arxiv.org/pdf/2301.07584v1) | 2023-01-19 | 可借图像桥接缺失的点云与文本对齐监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仍依赖配准和类别语义 |
| [How Close is ChatGPT to Human Experts? Comparison Corpus, Evaluation, and Detection](https://arxiv.org/pdf/2301.07597v1) | 2023-01-19 | 生成检测结果依赖训练和评估的文本粒度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一语料内测试，不可据此裁定作者身份 |
| [Human-Timescale Adaptation in an Open-Ended Task Space](https://arxiv.org/pdf/2301.07608v1) | 2023-01-19 | 跨试次记忆与任务课程共同影响在线适应；2 + 2 + 2 = 6 | 标准完成 | 仅报告：XLand 内的表现不能推出通用人类水平 |

## 4. 证据与知识整合

### [The moral authority of ChatGPT](https://arxiv.org/pdf/2301.07098v1)

v1 图 2。比较两道电车困境下支持与反对建议，再分是否披露 ChatGPT。仅保留能正确识别来源的 767 人（41%），披露后建议方向仍对应判断差异（两项 p<0.001）；披露交互不显著不证明完全等效。受理解筛选和固定文本限制，不能用透明标签独自担保安全。

### [Curriculum Script Distillation for Multilingual Visual Question Answering](https://arxiv.org/pdf/2301.07227v1)

v1 图 2 与实验段。以机翻和混写构造问题，跨编码器和双编码器每语种各跑五次后汇总。拉丁字母组优于其他组，保留英语概念的混写也常更高。课程选择另需源、目标合并问句表现；未固定语言仅替换书写系统，不能把语言差距全归给文字。

### [PIRLNav: Pretraining with Imitation and RL Finetuning for ObjectNav](https://arxiv.org/pdf/2301.07302v1)

v1 图 5、表 4–5。先模仿导航再用 critic 预热等步骤转到 RL。HM3D 训练集模仿成功率配到约 48% 时，后续验证成功率人类示范 66.1%、前沿探索 51.3%、最短路 43.6%；偏向自动轨迹的验证子集也做了反查。成功率配平不等于采集代价或状态覆盖配平，不能替代真机验证。

### [Face Recognition in the age of CLIP & Billion image datasets](https://arxiv.org/pdf/2301.07315v1)

v1 §2.1、§3。约 20.2 万张 CelebA 图的闭集近邻评价排除查询本身。CLIP L/14 的 Top-1 80.95%，专用库 87.61%，CLIP 的 Top-5 最优却是 H/14。索引构建和图库组成影响结果，不能据此估算开放集误认率；未专训身份不代表可忽略向量外发风险。

### [Towards Models that Can See and Read](https://arxiv.org/pdf/2301.07389v1)

v1 表 5、7。UniTNT 用专用编码器接文字及框坐标，残差融合到 BLIP。仅接 OCR 时通用 VQA/TextVQA 77.66/43.02，完整方案 79.90/55.21；不冻结视觉侧则 78.77/52.45。两类任务同看才能检查新增读字能力是否牺牲普通问答，不能把模块和监督的合并收益都记到 OCR。

### [Temporal Perceiving Video-Language Pre-training](https://arxiv.org/pdf/2301.07463v1)

v1 §4.4、表 6–7。合并帧序列后预测片段起止及对应文本。WebVid1M 消融中，对比学习加掩码语言基线的零样本检索 R@1 为 20.8，联合定位为 22.4；问答准确率 43.0 反略低于只做时段定位的 43.1。需额外组帧、负例和定位计算，合成边界不能保证真实长视频定位。

### [Image Embedding for Denoising Generative Models](https://arxiv.org/pdf/2301.07485v1)

v1 图 10、表 1–2。用嵌入网络近似求出可被 DDIM 去噪回原图的潜变量。作者在 CelebA 上据 1,000 个例子报告数据图重建 MSE 0.00147，模型生成图 0.00074；增大嵌入网络也有成本。图 10 的几组同种子相似图不能证明映射唯一或跨模型逐像素相同。

### [Graphix-T5: Mixing Pre-Trained Transformers with Graph-Aware Layers for Text-to-SQL Parsing](https://arxiv.org/pdf/2301.07507v1)

v1 表 1、5。Spider 开发集不加 PICARD，T5-large 执行准确率 69.3%，简单 GNN-T5 54.5%，Graphix 的关系层与原编码混合、桥接模式为 75.9%，无匹配模式 74.2%。额外构图和边筛选并非免费；这组消融反驳简单叠层就够，未证明任意形式推理都改善。

### [Joint Representation Learning for Text and 3D Point Cloud](https://arxiv.org/pdf/2301.07584v1)

v1 表 5–6。用 RGB-D 建立点与图像对应，再借 CLIP 共享空间以点特征查类别文本。S3DIS 分割 mIoU 从零训练 66.7，仅加查询 67.0，配预训练 69.3，完整方案 70.4；换随机可学向量降 1.8 点。能说明文本不只是多几个参数，不能证明跨模态对齐天然传递。

### [How Close is ChatGPT to Human Experts? Comparison Corpus, Evaluation, and Detection](https://arxiv.org/pdf/2301.07597v1)

v1 §5.4、表 4。HC3 上用未过滤整篇训练 RoBERTa，英文整篇与句级测试 F1 为 99.82 与 81.89；改为句级训练，句级 F1 回到 98.43。切句会改变样本数和上下文，同域适配不证明跨代模型稳健。[项目时间线](https://github.com/Hello-SimpleAI/chatgpt-comparison-detection)先发检测演示和数据，区别于本文实验。

### [Human-Timescale Adaptation in an Open-Ended Task Space](https://arxiv.org/pdf/2301.07608v1)

v1 图 4、6、10。AdA 经跨任务元强化学习，用注意力记忆复用先前试次反馈。同参数量比较中，GRU 补注意力后追回大部分差距；优先回放、过滤简单任务都优于均匀采样，前者尤其利于较多试次。30 个手制探测任务上人机都随尝试改善，但人类报告延迟，归一化口径也有影响。额外记忆和课程筛选是代价。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外：[2301.07236v1](https://arxiv.org/abs/2301.07236v1) 与 IEEE 原刊同为 DOI `10.1109/TMM.2023.3237166`，摘要均研究三种辅助视觉损失。原刊 `displayPublicationDate` 为 18 January 2023，已在 [1 月 19 日 Daily](../19/README.md) 审阅。[2301.07295v1](https://arxiv.org/abs/2301.07295v1) 与多语种语音续训的期刊稿同为 DOI `10.1016/j.ipm.2022.103148`。出版方的 `Available online` 和 `Version of Record` 均为 23 November 2022，2023 年 3 月是卷期。若恢复 2022 年原窗，先查是否有更早公开稿。两项均不以 Crossref 的创建时间定日，本次公告未见需独立处理的实质修订。

窗外：[07492](https://arxiv.org/abs/2301.07492) 训练容错的 IEEE 早稿按 1 月 17 日出版日归入 [1 月 18 日 Daily](../18/README.md)，不按本窗 arXiv 重复纳入。

## 6. 复核

复核者：主协调者（非作者）

结论：通过

核三栏日期、Google 年度回顾、11 项机制和证据限制及仅报告判断；定点查示范匹配、OCR、CLIP、检测粒度与生成反演，核 IEEE 早发去重及两项日期隔离。抽查 07150、07464、07557、修订纠错范围，未重新遍历宽表或复现实验。 V3 单份校验通过。

补核（2026-12-27T22:40:33+08:00）：mid_recovery 核对两份原刊的 DOI、上线与卷期字段及作者稿，确认原先隔离的 07236、07295 均早于本窗。核对 1 月 18、19 日的对应候选，未重复计入。原 11 项候选及仅报告处置不变，独立复核和 V3 校验通过。
