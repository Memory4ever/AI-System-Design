# Daily Research — 2023-01-07

**规范：** V3
**窗口：** 2023-01-06 ～ 2023-01-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:02:25+08:00

## 1. 结论

语音生成的时间步与码层不是同一条串行链，转写正确也不能代替说话人相似。Ch24 补入全段逐码本细化与提示消融。arXiv 宽表 302 条经主题筛选，12 个家族完成审阅，1 项深入并整合，11 项标准且仅报告。机构目录仍有限制。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；无匹配条目 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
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
| SRC-ARXIV | [发现与筛选](../_sources/daily-20230107/DISCOVERY.md)：三栏至 #302，主题、标题补查与早稿核对 | 已检查 | 限上述范围 |
| SRC-OPENREVIEW | [#17 的 ICLR 公开稿与讨论期](../_sources/daily-20230107/DISCOVERY.md)，对照分组与分配设计 | 已检查 | 仅核早稿 |
| 表外：[SSRN 4316084](https://ssrn.com/abstract=4316084) | #1 公开及修订记录 | 已检查 | 仅核这一问卷研究 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [InPars-v2: Large Language Models as Efficient Dataset Generators for Information Retrieval](https://arxiv.org/pdf/2301.01820v1) | 2023-01-06 | 合成检索数据时，问题容易生成不等于与文档相关；2 + 1 + 2 = 5 | 标准完成 | 仅报告：生成器与筛选器同时变动 |
| [GIVL: Improving Geographical Inclusivity of Vision-Language Models with Pre-Training Methods](https://arxiv.org/pdf/2301.01893v1) | 2023-01-06 | 视觉近似与类别相近应构造不同的图文负例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：区域数据覆盖与预训练目标共同变化 |
| [StitchNet: Composing Neural Networks from Pre-Trained Fragments](https://arxiv.org/pdf/2301.01947v1) | 2023-01-06 | 混用不同预训练骨干的层段前，先测表示兼容性再拟合接缝；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型分类挑选结果，参数量代替时延 |
| [SPRING: Situated Conversation Agent Pretrained with Multimodal Questions from Incremental Layout Graph](https://arxiv.org/pdf/2301.01949v1) | 2023-01-06 | 空间关系与外观两种监督可从同一场景对话逐步生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖物品标识、布局和受控问句模板 |
| [Learning Trajectory-Word Alignments for Video-Language Tasks](https://arxiv.org/pdf/2301.01953v1) | 2023-01-06 | 视频中的词可先匹配每帧显著区域，再聚合跨帧表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：软对应不等于持续追踪同一物体 |
| [MS-DINO: Efficient Distributed Training of Vision Transformer Foundation Model in Medical Domain through Masked Sampling](https://arxiv.org/pdf/2301.02064v1) | 2023-01-06 | 反复平均参数与预先传输特征，是两种不同的训练通信边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定数据规模下的通信量比较，不评价隐私 |
| [Test of Time: Instilling Video-Language Models with a Sense of Time](https://arxiv.org/pdf/2301.02074v1) | 2023-01-06 | 检索到正确动作不证明能区分先后顺序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成对调与自然视频的时序判断仍有距离 |
| [Neural Codec Language Models are Zero-Shot Text to Speech Synthesizers](https://arxiv.org/pdf/2301.02111v1) | 2023-01-06 | 按帧推进首码与按码本细化全段决定不同等待边界，提示也承担不同责任；2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)「音频把时间推进、帧内细化和播放提交分成三层」 |
| [ANNA: Abstractive Text-to-Image Synthesis with Filtered News Captions](https://arxiv.org/pdf/2301.02160v1) | 2023-01-06 | 新闻图注中的背景名词可能被生成器误当成画面主体；2 + 1 + 2 = 5 | 标准完成 | 仅报告：定性反例，不估计普遍频率 |
| [All in Tokens: Unifying Output Space of Visual Tasks via Soft Token](https://arxiv.org/pdf/2301.02229v1) | 2023-01-06 | 预测分布既可反馈给下一步，也能单独用于输出重建；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局限于特定视觉码本，不能替代离散采样 |
| [Skip-Attention: Improving Vision Transformers by Paying Less Attention](https://arxiv.org/pdf/2301.02240v1) | 2023-01-06 | 相邻注意力输出相似时，可学映射复用表示并保留逐层前馈更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：二维视觉局部映射不能直接用于因果解码 |
| [CiT: Curation in Training for Effective Vision-Language Data](https://arxiv.org/pdf/2301.02241v1) | 2023-01-06 | 训练中的文本表示可反复筛图文对，但任务元数据会改变泛化方向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务类别可预知，筛选与初始化预算不能忽略 |

## 4. 证据与知识整合

### [InPars-v2: Large Language Models as Efficient Dataset Generators for Information Retrieval](https://arxiv.org/pdf/2301.01820v1)

v1 §2、表 1。GPT-J 按三条示例为文档提问，用已有 monoT5 按相关性选正例，另从 BM25 高位结果抽负例，逐数据集再微调重排器。相比按生成概率筛选的旧方案，BEIR 平均 nDCG@10 提高，Quora 却回落。生成、教师打分与再训练都要计算，随机负例还可能包含真相关项。

### [GIVL: Improving Geographical Inclusivity of Vision-Language Models with Pre-Training Methods](https://arxiv.org/pdf/2301.01893v1)

v1 图 3、表 2–4。为同类物品替换背景知识，另用外观相似的概念替换图像中的对象表示，分别训练知识匹配和编辑识别。MaRVL 上去掉编辑检查后下降，WIT 图片检索却未同向下降。近邻概念挖掘与合成编辑都有成本，区域差距缩小不代表消除了偏差。

### [StitchNet: Composing Neural Networks from Pre-Trained Fragments](https://arxiv.org/pdf/2301.01947v1)

v1 §2、图 4、6。用相同输入的激活计算中心化核对齐分数，筛选层段后拟合线性映射，能合并时吸收进后继权重。五个 ImageNet 骨干组成的池中，猫狗任务选出的组合可用少量样本达到微调对照的准确率。兼容分数不是正确性判据，还要计算激活、搜索与适配，个别优胜组合不保证全池或大模型收益。

### [SPRING: Situated Conversation Agent Pretrained with Multimodal Questions from Incremental Layout Graph](https://arxiv.org/pdf/2301.01949v1)

v1 图 2–3、表 1、3。将同场景新增对话里的物品、背景和方位接入图，遍历图生成位置与外观问题，按难度组织训练。SIMMC 2.0 上空间问答对方位子集更有利，合并问答再加课程后 BLEU-4 继续提高。构图与生成额外数据并非免费，文本重合也不独立验证空间推理。

### [Learning Trajectory-Word Alignments for Video-Language Tasks](https://arxiv.org/pdf/2301.01953v1)

v1 §3、图 3–4、表 1。词引导帧内聚合得到轨迹，反向仍用图块，还在融合前对齐局部表示。相对基础模型，单加轨迹注意力提高 MSRVTT 和 DiDeMo 零样本首位召回；完整模型的 DiDeMo 前五召回却未胜过仅加轨迹。额外时序聚合与对齐损失需单独计费。

### [MS-DINO: Efficient Distributed Training of Vision Transformer Foundation Model in Medical Domain through Masked Sampling](https://arxiv.org/pdf/2301.02064v1)

v1 图 1–2、表 4、7、9。客户端交付图块特征，服务端对学生和动量教师抽取不同数量图块做自蒸馏，免去每轮参数平均。文中设定下特征传输量更低，数据充足时分割均值仍略低于集中式 DINO。上传和保存特征的费用随样本量增加，不能推成总耗时下降或提供隐私保证。

### [Test of Time: Instilling Video-Language Models with a Sense of Time](https://arxiv.org/pdf/2301.02074v1)

v1 图 2–3、表 1、5。六个模型中五个在单事件控制题至少一个方向表现较好，换为仅顺序不同的匹配题接近随机。TACT 用颠倒视频或文字顺序造负例，两边同时颠倒再建立正对应。按 TEMPO 数据继续适配 VideoCLIP，比常规适配改善 AGQA，却降低 YouCookII 检索首位召回；多做变换和对比不保证普通检索受益。

### [Neural Codec Language Models are Zero-Shot Text to Speech Synthesizers](https://arxiv.org/pdf/2301.02111v1)

v1 §4、图 3、式 1–5。常规设置需要同说话人另一段录音及其转写，把参考与目标音素接起来，参考首层声学码作前缀。先自回归到结束符，随后共享细化器按层别读取参考的全部码本和目标低层码的嵌入和，每次对全段预测一个新码本。首层之后仍有七次顺序调用和波形解码。Ch24 在错位生成之前增加按整列细化的对照：它不等于逐帧产出，首包不能只算首层首码。

§5 LibriSpeech test-clean 英语实验取三秒提示，不能与同句延续混算。表 4 的细化器比较用真实码作输入，双提示相对仅音素提高说话人相似度，不检验上游错误；表 5 固定细化器双提示，从自回归阶段去掉声学提示后词错率不变，相似度却下降。不能认为高层足以恢复音色，也不支持无参考条件、身份验证或实时服务保证。

### [ANNA: Abstractive Text-to-Image Synthesis with Filtered News Captions](https://arxiv.org/pdf/2301.02160v1)

v1 表 2、图 9 及第 6–7 页。ANNA 上由 CC3M 迁移的 Lafite 比从头训练有更高 CLIPScore，却没有更低 LPIPS。作者展示追踪器被动物主体取代的失败例，图文相近不等于区分了背景与画面。预训练与后续轮数不同，也缺乏大规模人工评价。

### [All in Tokens: Unifying Output Space of Visual Tasks via Soft Token](https://arxiv.org/pdf/2301.02229v1)

v1 §3.3、表 7。按预测概率求码本向量加权平均，不必先取一个硬索引。仅改预测器或仅改解码器都使深度误差下降，两处同时改进一步下降，实例分割的掩码指标也提高，框指标却没有同样变化。加权需访问多个向量；不能据此说混合向量总落在合法离散码上。

### [Skip-Attention: Improving Vision Transformers by Paying Less Attention](https://arxiv.org/pdf/2301.02240v1)

v1 图 3–4、式 7–8、表 1、3。将早一层多头注意力的表示经线性层和逐通道卷积变换后加到残差上，跳过指定注意力计算，前馈块仍执行。ImageNet-1K 对照下小型 ViT 的准确率未下降，Galaxy S22 两个分辨率上 ViT-T/16 时延降低；仍有新映射的训练与运行成本，不是无损复用注意力矩阵。

### [CiT: Curation in Training for Effective Vision-Language Data](https://arxiv.org/pdf/2301.02241v1)

v1 算法 2、式 1–2、表 1 和 7。外层以文本和目标类别描述的最高余弦相似度筛样本，过阈值者不足时按排序补足最低比例，内层更新后再筛。YFCC15M 上在线选择优于离线的 ImageNet-1K 结果；把元数据扩大到 21K 类使 26 项平均提高，却降低 ImageNet 单项成绩。需要编码待选文本并维护候选池，不能把少看图片等同于全程训练同比节省。

## 5. 缺口与下一步

本窗无普通待办。

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外：§2 筛选记录中的 #1、17、37、108、146 均有更早公开依据，应在原事件归属日按需核对，不在本窗重复收录。

## 6. 复核

复核者：主协调者（非作者）

结论：通过

核公告三栏、12 项机制、对照、局限和 Books 处置。抽查 #16、17、37、67、108、121、139、146、274 及有关早稿，核原件表 4、5 与 Ch24 写后分工，区分真实低层条件、首层生成提示与全段等待。未复查所有非候选或复现实验。 V3 单份校验通过。
