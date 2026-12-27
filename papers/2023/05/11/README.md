# Daily Research — 2023-05-11

**规范：** V3
**窗口：** 2023-05-10 ～ 2023-05-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:18:45+08:00

## 1. 结论

本窗首先恢复到的是**条件计算应由谁、在何时决定**：FrugalGPT 先付费取一个候选答案，再决定是否继续向下一个端点购买计算；MoT 则把部分生成预算前移为可检索的候选推理记录，在线仍要做相关性与正确性判断。前者比较的是离线标价与质量，后者不更新模型权重，两者都不是生产延迟或净成本证明。

12 家族已完成独立复核，其中 2 项深入（包括 BloombergGPT v2 的重要修订）、10 项标准。FrugalGPT 已写入 Ch62；BloombergGPT v2 已写入 Ch28；两段的实际正文均通过独立 POST。未恢复的历史来源按 §5 隔离，不用于无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 共享原件 1,492 项，按带时区 `pubDate` 转北京时间筛目标自然日；邻近 Bills 等在 05-09，非本窗。 | 已检查 | 只覆盖官方当前保留的 News 订阅条目，不证明所有历史研究发布。 |
| SRC-ANTHROPIC | [Alignment Science 归档](https://alignment.anthropic.com/) 可见的最早 July 2023；[100K 原公告](https://www.anthropic.com/news/100k-context-windows) 标 May 11，不纳入本窗。 | 受阻 | 本窗历史 News/Research 的连续目录未恢复；现网页不是 2023-05-10 完整快照。 |
| SRC-GOOGLE-AI | [研究博客 Atom 本窗查询](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-09T16:00:00Z&published-max=2023-05-10T16:00:00Z&max-results=50) 唯一条目 pangenome，无续页，按范围只读标题；[PaLM 2](https://blog.google/innovation-and-ai/products/google-palm-2-ai-large-language-model/) 元数据 `2023-05-10T18:02:00Z` 为北京时间 05-11。 | 受阻 | 博客已查；同期 [Google Publications](https://research.google/pubs/) 与 [DeepMind Research](https://deepmind.google/research/) 的独立当窗目录未恢复。 |
| SRC-META-AI | [AI at Meta Blog 第 15 页](https://ai.meta.com/blog/?page=15) 与 [ImageBind 技术原文的同期回放](https://web.archive.org/web/20230509152101id_/https://ai.facebook.com/blog/imagebind-six-modalities-binding-ai/)；原文含图像枢纽机制，捕获时间为北京时间 05-09 23:21:01，早于本窗 arXiv New #313。 | 受阻 | 定点去重，不证明同期 Research 目录完整；未拿早期链接断言当天 PDF 可取。 |
| SRC-QWEN | [04-11 官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 证明公开产品已存在；后来 [Introducing Qwen](https://qwenlm.github.io/blog/qwen/) 不代表同期源不存在。 | 受阻 | 未获得本窗模型训练、推理或技报的精确原件。 |
| SRC-DEEPSEEK | [DeepSeek-Coder 官方版本库](https://github.com/deepseek-ai/DeepSeek-Coder) 晚于本窗；注册表的 DeepSeek 公共模型来源不作同期其他组织的代称。 | 不适用 | 无。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 当前页无同期日期，未恢复可复核的 May 2023 目录。 | 受阻 | 需产品/技术归档验证来源是否适用，不用现页无命中代替。 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停，不查官网、镜像、仓库或其他入口。 | 受阻 | 仅用户解除暂停后定点恢复，不计零。 |
| SRC-ZAI | [ChatGLM-6B 官方更新记录](https://github.com/zai-org/ChatGLM-6B/blob/main/UPDATE.md) 可见区间 04-16 → 05-15 → 05-17，本窗无版本条目。 | 受阻 | 更新记录不含同期研究目录的全部论文。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 论文/博客分别按 US/CN 为 11/0/0/0，各无续页；按 `PublishDate` 换算本窗，无条目。 | 已检查 | 限现存年档；不是同期历史全集。 |
| SRC-BAIDU-ERNIE | [ERNIE 项目仓](https://github.com/PaddlePaddle/ERNIE) 当前仓面向 4.5/ERNIEKit；[2023 Q1 官方公告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2023-results/) 仅作产品时期线索。 | 受阻 | 需本窗技术博客或同期版本页，不能把现在仓库作为历史完整记录。 |
| SRC-XIAOMI-MIMO | [MiMo 官方项目档](https://github.com/XiaomiMiMo/MiMo) 明示 2025 年模型，注册表 MiMo 技术源不适用于本窗。 | 不适用 | 无。 |
| SRC-MINIMAX | [MiniMax Blog](https://www.minimax.io/blog) 为现在入口；同期模型技术发布未从有界官方索引检索恢复。 | 受阻 | 需本窗原始公告、可达的近同期目录或版本记录。 |
| SRC-ARXIV | [官方合并目录的同期快照](https://web.archive.org/web/20230510012230id_/https://arxiv.org/list/cs/new)：`Wed, 10 May 23`；New 314、Cross 50、Replace 213 是全 CS 原始条目，不是已审家族。指定类别内按模型、训练、推理、Agent 与多模态限域题摘筛选至 item577；[登记辅助证据](../_sources/daily-20230511/AUTHOR.md)及[相关替换裁决](../_sources/daily-20230511/AUTHOR.md#replace-定点核对与第三批)。 | 已检查 | 只覆盖当窗原榜和所述主题；登记不作为 Replace 证据。 |

按需来源：Wiki Workshop 页眉是 v1 的身份线索，不是注册表已触发的会议来源；没有另行扫描 Weekly 或当前日。

## 3. 候选与判断

代表性去重：ImageBind 同一枢纽机制已有 [前窗作者技术正文](https://web.archive.org/web/20230509152101id_/https://ai.facebook.com/blog/imagebind-six-modalities-binding-ai/)，本窗 [arXiv v1](https://arxiv.org/abs/2305.05665v1) 的收录与编码模态清单不构成独立的本窗技术事件；整日回执复核了归属与具体版本边界。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance](https://arxiv.org/abs/2305.05176v1) | 2023-05-10 | 用已生成答复的可靠度分数逐级停止，在期望 API 费用约束下训练级联；2 + 3 + 2 = 7 | 深入完成 | 整合：`PLATFORM-GATEWAY` [Ch62 学习式路由](../../../../books/part-06-ai-infrastructure/62-gateway.md#学习式路由先限制候选再优化效用)，[独立 POST 通过](../_sources/daily-20230511/BOOKS_POST_INDEPENDENT.md)。 |
| [MoT: Pre-thinking and Recalling Enable ChatGPT to Self-Improve with Memory-of-Thoughts](https://arxiv.org/abs/2305.05181v1) | 2023-05-10 | 离线产生、筛选推理样本，在线检索及重排；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 构建、检索与授权](../../../../books/part-07-agent/77-memory.md#memory-的构建检索与授权不能相互替代)。 |
| [Comparing Foundation Models using Data Kernels](https://arxiv.org/abs/2305.05126v1) | 2023-05-10 | 固定探针分布后比较模型的近邻结构与嵌入差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：将有限的诊断结果和目标评价区分，不能据此替代任务指标或批准换模。 |
| [TidyBot: Personalized Robot Assistance with Large Language Models](https://arxiv.org/abs/2305.05658v1) | 2023-05-10 | 将偏好归纳、候选位置与动作原语分开，分验归纳和真实执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定收纳场景的历史实证，不替换 Ch26 的控制与安全验收。 |
| [Large Language Model Programs](https://arxiv.org/abs/2305.05364v1) | 2023-05-10 | 把证据上下文选择作为外部搜索动作而非只改 prompt；2 + 2 + 2 = 6 | 标准完成 | 仅报告：额外调用与证据曝光伴随流程变化，不能批准通用结构收益。 |
| [SUR-adapter: Enhancing Text-to-Image Pre-trained Diffusion Models with Large Language Models](https://arxiv.org/abs/2305.05189v1) | 2023-05-10 | 冻结文本编码器和去噪器，用两路蒸馏调整短 prompt 表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：传递语义条件的局部实现，不改变 Ch23 的通用对齐约束。 |
| [Distilling Script Knowledge from Large Language Models for Constrained Language Planning](https://arxiv.org/abs/2305.05252v1) | 2023-05-10 | 用对照目标对过生成脚本作约束筛选，再蒸馏给小模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：改进限定于文本计划忠实度，没有执行、效应或约束完整性的证据。 |
| [WikiWeb2M: A Page-Level Multimodal Wikipedia Dataset](https://arxiv.org/abs/2305.05432v1) | 2023-05-10 | 同一任务中比较目标段单独输入和整页多模态上下文；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两类网页生成任务的有限验证，未隔离结构字段独立收益。 |
| [Code Execution with Pre-trained Language Models](https://arxiv.org/abs/2305.05383v1) | 2023-05-10 | 将可观察的 Python 执行状态作为预训练目标并比较难度课程；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅验证有限轨迹预测，不改变运行时工具契约，不替代执行器。 |
| [Self-supervised Pre-training with Masked Shape Prediction for 3D Scene Understanding](https://arxiv.org/abs/2305.05026v1) | 2023-05-10 | 调整遮盖重建时 decoder 可见坐标的密度，缓解预训练的插值捷径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在点云与受测下游，不把密度选择移植为通用遮盖配方。 |
| [Style-A-Video: Agile Diffusion for Arbitrary Text-based Video Style Transfer](https://arxiv.org/abs/2305.05464v1) | 2023-05-10 | 用分别加权的输入、文字与结构条件，区分保真、风格和时序一致；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定输入视频的风格化，不证明动态建模或一般采样成本优势。 |
| [BloombergGPT: A Large Language Model for Finance](https://arxiv.org/abs/2303.17564v2) | 2023-05-10 | 重要修订 v2 新增 Appendix C；区分以严格未来数据选点、以近分布样本诊断、以能力基准交叉验证；不重复评分 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 信号诊断与续训 gate](../../../../books/part-04-training-system/28-pretraining.md#训练仍在运行与会得到好模型之间隔着多层证据)，[独立 POST 通过](../_sources/daily-20230511/BLOOMBERGGPT_BOOKS_INDEPENDENT.md)。 |

## 4. 证据与知识整合

### [FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance](https://arxiv.org/abs/2305.05176v1)

§3 先选长度至多 3 的 API 顺序及各级停止阈值；在线按 `query+candidate answer` 打分，不过阈值就支付下一次调用。§4 表 1 是当时的费率，表 2 给 HEADLINES、OVERRULING、COQA 和各任务的 8/5/2 个 in-context 示例，训练/测试随机切分。图 3 同一 HEADLINES 任务 GPT-J→J1-L→GPT-4 的总标价 6.5 美元、accuracy 0.872，对照单 GPT-4 为 33.1 美元、0.857；表 3 在匹配最强单模型质量处列出 HEADLINES 98.3%、OVERRULING 73.3%、COQA 59.2% 的各自成本差异，不把图 3 的质量与表 3 的价格拼成一组。分数依赖域内标注与答复分布，不是校准保证；序贯等待、scorer/训练和重试不等表中 API 账单。服务端硬件、精度、批量、并发与 SLO 未披露；API 费用差不是线上净节约。拟采用的只是期望预算与硬预算的层级、顺序/阈值和实际回复门控，不改写 Ch62 的 hard filter、回退或流式幂等条件。

### [MoT: Pre-thinking and Recalling Enable ChatGPT to Self-Improve with Memory-of-Thoughts](https://arxiv.org/abs/2305.05181v1)

§3 对无标签样本生成多条推理路径，按答案不确定性过滤，将较可信的推理保存在参数外；SBERT 先缩小候选，模型再选示例。§4 表 1 对 gpt-3.5-turbo-0301 使用同模板/答案解析，MoT 与 Few-Shot-CoT 的十组均值为 69.2/65.5；gold 筛选的 71.3 是有额外监督的参考，不是无标签成绩。图 5 的无过滤在 OBQA/FactCK 可退到 Few-Shot-CoT 以下；表 2 增加解码次数后相对收益收窄，未与总离线、检索、在线开销做等价核算。Ch77 已将派生经验写入资格、检索相关度与可使用证据分开，不需要以 ChatGPT 的固定 API 实验增加另一条原则。

### [Comparing Foundation Models using Data Kernels](https://arxiv.org/abs/2305.05126v1)

§2–3 用共同探针构造模型的数据核/近邻图并嵌入公共坐标，逐点发现训练删改影响；§4.1 的 32 模型来自同族、可控的数据混合，图 3 的两个诊断对照分别用 DPBedia14 分层 7,000 条和教育机构类 1,000 条，`k=64/16`；距离和下游度量的拟合 R² 均在 0.8 以上。这不证独立异构模型、不同探针或新任务上的排名，且推理所有候选模型并构造图有成本。适合拿来提出诊断假设，不替代业务评价。

### [TidyBot: Personalized Robot Assistance with Large Language Models](https://arxiv.org/abs/2305.05658v1)

§3 文本总结先从几条收纳示例提出可复用分类，选容器/原语后由预设机器人控制执行。§4.2 表 2 在 96 场景的未见物件上对比直接 few-shot 78.5% 与总结 91.2%；§4.4 的真实系统是 8 场景×3 次×10 物件，85.0% 放入正确容器，不是与表 2 同分母或机器人版对照。§4.5：总结可能复述训练对象或合并不该合并的容器；使用已知容器位置、手写原语及顶抓，未验证用户安全和开放环境持续适配。

### [Large Language Model Programs](https://arxiv.org/abs/2305.05364v1)

§3 分离证据段排序与跨证据树搜索，以段落是否支撑下一步、下一步是否仍贴题参与选择。表 2 只评 StrategyQA 918 个完整证据支持的子集，OPT-175B few-shot CoT 60.11%，树搜索 delta ranking 66.41%，提供 golden facts 的 81.27% 是不同证据供给条件。比较没有对齐总调用或候选探索 token，局部结果不足以把全部差归给外部控制流，更不证明支撑段落真实覆盖整套任务。

### [SUR-adapter: Enhancing Text-to-Image Pre-trained Diffusion Models with Large Language Models](https://arxiv.org/abs/2305.05189v1)

§3 和 §4.2 用 57,603 三元组（短叙述、复杂提示、筛过的图）训练 adapter，分别对齐 LLM 特征和复杂提示的文本条件，并保留噪声预测项。§5 表 2 的 DM 1.5 无控制方法下计数指标 14.67→36.67，但 Canny 条件下 96→94；§5–6 表 3/5 的质量代理与两路蒸馏消融不能替代更广泛的语义忠实度检验。CLIP 相对评分在两边都失败时仍能给出较高的相对值，§7 明确计数未被解决；不能声称普遍无质量损失或获得语言推理。

### [Distilling Script Knowledge from Large Language Models for Constrained Language Planning](https://arxiv.org/abs/2305.05252v1)

§4 过生成后，把一个脚本在目标约束和同一抽象目标的替代约束间比对，不只查关键词。表 3 的人工约束忠实度总体由 InstructGPT 175B 69% 到筛选版 95%，但同时增加样本搜索与模型过滤；纯词匹配对照 93%，不能把 26 个百分点全归给 embedding。§5 表 5 同测试集上的 T5-3B 忠实度分数是 wikiHow 77.90、CoScript 93.00；该表为训练分类器评价，不等表 3 的人工分，也不证明执行效果。§6 承认训练脏样本和没有验证物理执行。

### [WikiWeb2M: A Page-Level Multimodal Wikipedia Dataset](https://arxiv.org/abs/2305.05432v1)

v1 表 1 是同网页集合比覆盖，非同训练预算的模型实证。v1 表 2 对同一任务比较 target section only 与含额外章节的 WikiWeb2M，T5/ViT base 的摘要 ROUGE-L 27.82→29.43，contextual captioning CIDEr 148.53→158.19。新增章节同时改变输入文本、图像、组织与长度，未隔离单一结构字段。段落摘要使用首句伪标签；结果限制在维基网页与这些文字生成指标，不写入基础模型普遍数据规律。

### [Code Execution with Pre-trained Language Models](https://arxiv.org/abs/2305.05383v1)

v1 §3–4 以良性 Python 代码与运行轨迹作为监督，把仅看语法改成预测结果和中间状态；§6 表 3 的 CodeNetMut 去 curriculum 对照是输出 45.93→48.06、整轨迹 30.98→33.38（同任务准确率，其他行/标识指标不一致改善）。与 Codex 的表格缺轨迹格式的统一量尺，不能对其轨迹分数强行排行。§Limitations 指出仅 Python、长轨迹上限和不忠实；猜测的轨迹不是解释器结果或权限判断。

### [Self-supervised Pre-training with Masked Shape Prediction for 3D Scene Understanding](https://arxiv.org/abs/2305.05026v1)

v1 §3 把遮盖的目标改为局部几何特征，限制解码侧能互看坐标的 keypoints；§4.4 表 8 的 ScanNet mIoU 在 5k/10k/40k keypoints 为 75.16/75.57/74.49（scratch 73.64），较稀缺信号、过密有插值捷径是一种与结果一致的解释，并非泄漏量实测。表 10 固定 EQ-Net 与训练方案比较，PointContrast、CSC、MSP 是 74.28、74.88、75.57；不能把网络、重建目标及 keypoint 选择的变化全归单一因素。

### [Style-A-Video: Agile Diffusion for Arbitrary Text-based Video Style Transfer](https://arxiv.org/abs/2305.05464v1)

v1 §3.3–3.5 为源视频、文本与结构条件分别加 guidance；采样时再约束内容并另处理局部闪烁。§4 表 1 与 Text2LIVE 比，同组 CLIP proxy 的相邻帧一致为 0.987 对 0.969，提示一致 0.304 对 0.272，源帧保真 0.983 对 0.987；三种相似度量尺不同，不能合并为一个质量胜率。§4.5 用主观样例支持不同权重的取舍，未隔离全部模块的计时、设备配置与视频长度开销，不声明端到端速度优势。

### [BloombergGPT: A Large Language Model for Finance](https://arxiv.org/abs/2303.17564v2)

[同期原榜](https://web.archive.org/web/20230510012230id_/https://arxiv.org/list/cs/new#item502) `Replace #502`，与 v1 相比新增 Appendix C。C.0 的训练按月份排序，早期看到旧语料时，严格未来切片与训练 loss 的差距不能及时区分分布偏移与优化故障，作者停止该 curriculum。C.3 回查约 115,500 步附近的停滞，保留 2022 年 7 月约 105M tokens 的 `valfuture`，另加来自完全打乱训练语料、在被测 checkpoint 尚未消费的最后约 105M tokens 的 `valpast`，并运行 BBH 选择题子集及 MMLU 交叉核验。它不是全程监控；`valpast` 不等独立时间留出，也不以选择 checkpoint 的同一组信号独立终验。C.2 同时改多项 recipe，平台任务时长限制的重启也不是优化证据；C.3 的回滚、降低 LR 与重排不提供单因子归因。本日读取和采用的是该训练诊断的版本增量，不重评模型首发性能。批准的一个段落已写入信号对齐之后、续训 gate 之前，[独立读回通过](../_sources/daily-20230511/BLOOMBERGGPT_BOOKS_INDEPENDENT.md)。

## 5. 缺口与下一步

- 本窗终态保留：§2 未恢复的 Anthropic News/Research、Google Pubs/DeepMind、Meta Research 及 Qwen、Moonshot、Z.ai、ERNIE、MiniMax 同期目录，只在取得当窗原始目录、可归属的具名正文或同日重要修订时按来源行定点重开；不用于正面证据、Books 或无遗漏保证。Hunyuan 保持用户暂停，仅在重新授权后恢复。
- 窗外：PaLM 2 官方文章原始时间属于北京时间 05-11，进入 05-12 的来源复核，不计本窗。Anthropic 100K 官方页日期 May 11，次日定点核实，不据此认定当前窗口零机构事件。

## 6. 复核

复核者：主协调（非报告作者）
结论：通过

[整日独立回执](../_sources/daily-20230511/FINAL_INDEPENDENT.md)核对了 12 项窗口和证据、ImageBind 前窗去重、代表性 Replace 排除，以及 Ch62、Ch28 两段实际写入。§5 的外部限制保持有效。
