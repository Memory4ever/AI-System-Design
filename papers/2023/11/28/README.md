# Daily Research — 2023-11-28

**规范：** V3
**窗口：** 2023-11-27 ～ 2023-11-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T12:03:00+08:00

## 1. 结论

本窗实际恢复 CS 原榜 New 418、Cross 101、Replacement 284，共 803 条；原始条数不等于可采用贡献。独立复核后保留 57 个家族：本窗原榜 36 New、2 Cross，另有 18 个重要修订和 1 个表外发布（源 2.0）。每项对应一处 §4 确版证据（37 项标准、20 项深入）；另有三项论文日期保留，一项修订原采用理由不成立，均不计候选。

两项系统边界：源 2.0 用非均匀流水线重分配 stage 显存，不提供通用加速倍数；反归一化公式、解码模式与训练预算的版本变化会改变采用口径。Books 仍逐项判断，Ch38 已覆盖该分区原则；本日不写 Ch24 或 Ch66，无 Books 实际改动。部分机构只恢复有界切片，外部资料缺口不记作零。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 将完整 [RSS](https://openai.com/news/rss.xml)的 1457 条日期切到 BJT 11-27；[API 更新账](https://developers.openai.com/api/docs/changelog)11-06 与 11-30。 | 已检查 | 限实际 RSS/更新账切片，不外推所有发布。 |
| SRC-ANTHROPIC | [官方 News](https://www.anthropic.com/news?subjects=alignment)近邻报道的 11-21 Claude 2.1 与 12-06 提示文章，官方域名日期补检。 | 受阻 | 缺同期 Research 目录或具名新原件。 |
| SRC-GOOGLE-AI | [Google Research 11 月博客](https://research.google/blog/2023/11/)读完 12 条，最晚 11-22；[DeepMind 选择目录第 8 页](https://deepmind.google/research/publications/page/8/)跨过本日，11-29 与 11-23 之间唯一条为 Replay Across Experiments。 | 受阻 | Google Research 的论文目录仍缺同期条目；Replay 的首公开时序保留于 §5，不能算本窗新家族。 |
| SRC-META-AI | [11-27 04:23:53Z Research 正文](https://web.archive.org/web/20231127042353id_/https://ai.meta.com/research/)六条专题实读；11-30 FAIR 周年材料窗外。 | 受阻 | 主页不是日级清单，须同期带日期的叶页或列表。 |
| SRC-QWEN | Qwen-Audio 按窗 GitHub API 403；[Audio-Chat 履历](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/commits/main)实读 7 条，初始及上传 11-30；[官方主仓发布账](https://github.com/QwenLM/Qwen#news-and-updates)相邻 10-17 量化与 11-30 72B/1.8B。 | 受阻 | 缺同期研究目录，已恢复的单一模型和主仓发布账不代全源。 |
| SRC-DEEPSEEK | [主支定日网页](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-26&until=2023-11-27)成功替代 REST 403，三条中两条在 BJT 窗内；[PR #52](https://github.com/deepseek-ai/DeepSeek-Coder/pull/52)合并文件与先前提案一致，README 仅示例 dtype，均已独立核。 | 已检查 | 所见分支不代全机构发布。 |
| SRC-MOONSHOT | 官方域名限日主题补检。 | 受阻 | 缺早期官方文章或制品证据。 |
| SRC-TENCENT-HUNYUAN | 继续按用户意图暂停，未访问。 | 受阻 | 需明确恢复授权。 |
| SRC-ZAI | [ChatGLM3 主支网页](https://github.com/THUDM/ChatGLM3/commits/main/?since=2023-11-26&until=2023-11-27)HTTP 200、实读空分组，无更多页。 | 受阻 | 缺同期 Research 日级正文，不以单分支为空代机构零。 |
| SRC-BYTEDANCE-SEED | [2023 年目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)以 `x-tt-locale: US` 请求，实返 11 个实体／`total=12`，无后续页；BJT 11-27 仅 ID 27 MagicAnimate。 | 受阻 | MagicAnimate 的目录日期不等于同期首发；另 1 条未返回，无法判日期或主题。见 §5。 |
| SRC-BAIDU-ERNIE | [ERNIE `develop` 网页](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-11-26&until=2023-11-27)HTTP 200、实读空分组，无更多页。 | 受阻 | 单分支不足，需同期技术发布或历史正文。 |
| SRC-XIAOMI-MIMO | [项目首发](https://github.com/XiaomiMiMo/MiMo)为 2025-04，晚于目标窗。 | 不适用 | 限此来源。 |
| SRC-MINIMAX | 官方域名限日主题补检。 | 受阻 | 需当日官方技术正文或制品发布。 |
| SRC-ARXIV | [原榜和主题](../_sources/daily-20231128/DISCOVERY.md#原榜和实际主题入口)：418 New、101 Cross、284 Replacement，真源到 #803；[版本差分](../_sources/daily-20231128/REVISIONS.md)与[具名排除](../_sources/daily-20231128/DISCOVERY.md#终核入口与代表排除)。 | 已检查 | 仅合同主题／已触发范围，未用 Catchup，不承诺全学科召回；独立复核见 §6。 |
| 表外：[浪潮信息源 2.0](https://github.com/IEIT-Yuan/Yuan-2.0) | [同期公告转存](https://gwpst.cc/sys-nd/144.html)、[同日指向仓与技术 PDF](https://www.ithome.com/0/735/345.htm)、[仓版本史](https://api.github.com/repos/IEIT-Yuan/Yuan-2.0/commits?path=docs%2FYuan2.0_paper.pdf&per_page=100)。 | 已检查 | 已确认发布和技术正文。网盘原始权重的历史下载可用性未证；不影响报告提出的机制证据。 |

## 3. 候选与判断

下表是作者按[独立全表回执](../_sources/daily-20231128/CALIBRATION.md#交接状态)更正后的日内清单；变更及终态仍待独立复核。范围及高信号排除见[发现记录](../_sources/daily-20231128/DISCOVERY.md#终核入口与代表排除)和[修订交接](../_sources/daily-20231128/REVISIONS.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [HalluciDoctor v1](https://arxiv.org/html/2311.13614v1) | 2023-11-27 | 跨核标注与长尾补齐的同骨干对照；2+2+2=6 | 标准完成 | 仅报告 |
| [PrivateLoRA v1](https://arxiv.org/pdf/2311.14030v1) | 2023-11-27 | 端云通信维度与带宽上下行边界；2+2+2=6 | 标准完成 | 仅报告 |
| [CRISP v1](https://arxiv.org/html/2311.14272v1) | 2023-11-27 | 类别剪枝与粗细粒度稀疏执行格式；2+1+2=5 | 标准完成 | 仅报告 |
| [Natural-language Feedback v1](https://arxiv.org/html/2311.14543v1) | 2023-11-27 | 显式反馈与改写能力分开测；2+2+2=6 | 标准完成 | 仅报告 |
| [Calibrated LMs Must Hallucinate v1](https://arxiv.org/html/2311.14648v1) | 2023-11-27 | 稀疏任意事实的校准误差与生成下界；3+2+3=8 | 深入完成 | 仅报告：受限理论，与 Ch66 估计口径不等同 |
| [Entropy-Reweighted KD v1](https://arxiv.org/html/2311.13621v1) | 2023-11-27 | 用教师预测熵重配蒸馏损失；2+1+2=5 | 标准完成 | 仅报告 |
| [Efficient Transformer Distillation v1](https://arxiv.org/html/2311.13657v1) | 2023-11-27 | 分开编码器蒸馏与注意力切换的成本；2+2+2=6 | 标准完成 | 仅报告 |
| [NS-MAE v1](https://arxiv.org/html/2311.13750v1) | 2023-11-27 | 多投影重建对离线感知迁移的条件；2+2+2=6 | 标准完成 | 仅报告 |
| [Posterior Distillation Sampling v1](https://arxiv.org/html/2311.13831v1) | 2023-11-27 | 源轨迹校正与目标编辑的分指标取舍；2+2+2=6 | 标准完成 | 仅报告 |
| [Lego v1](https://arxiv.org/html/2311.13833v1) | 2023-11-27 | 分离主体后做多词概念反演；2+1+2=5 | 标准完成 | 仅报告 |
| [LLaMAC v1](https://arxiv.org/html/2311.13884v1) | 2023-11-27 | 反馈与计划分离的模拟任务成本；2+2+1=5 | 标准完成 | 仅报告 |
| [MLLM-Bench v1](https://arxiv.org/html/2311.13951v1) | 2023-11-27 | 评价锚点与打分协议不同口径；2+1+2=5 | 标准完成 | 仅报告 |
| [Generative Distillation v1](https://arxiv.org/html/2311.14028v1) | 2023-11-27 | 回放外另蒸馏历次去噪行为；2+2+2=6 | 标准完成 | 仅报告 |
| [CLIP 压缩敏感性 v1](https://arxiv.org/html/2311.14029v1) | 2023-11-27 | 输入压缩导致同模式标签漂移；2+1+2=5 | 标准完成 | 仅报告 |
| [MC-CoT v1](https://arxiv.org/html/2311.14109v1) | 2023-11-27 | 解释质量与答案聚合投票对照；2+2+2=6 | 标准完成 | 仅报告 |
| [Decoupled Content and Motion v1](https://arxiv.org/html/2311.14294v1) | 2023-11-27 | 分开首帧内容与运动表示；2+2+2=6 | 标准完成 | 仅报告 |
| [Synchronized Multi-Frame Diffusion v1](https://arxiv.org/html/2311.14343v1) | 2023-11-27 | 以原片流场决定时序共享区域；2+2+2=6 | 标准完成 | 仅报告 |
| [tinyCLAP v1](https://arxiv.org/html/2311.14517v1) | 2023-11-27 | 只蒸馏音频端并另验共享维度；2+1+2=5 | 标准完成 | 仅报告 |
| [ToddlerDiffusion v1](https://arxiv.org/html/2311.14542v1) | 2023-11-27 | 早期可编辑结构与后续阶段误差不同；2+2+2=6 | 标准完成 | 仅报告 |
| [Griffon v1](https://arxiv.org/html/2311.14552v1) | 2023-11-27 | 坐标和标签生成顺序影响统一检测接口；2+2+2=6 | 标准完成 | 仅报告 |
| [Auto-Bench v1](https://arxiv.org/html/2311.14580v1) | 2023-11-27 | 模型制题、字段人核和回答裁判分离；2+1+2=5 | 标准完成 | 仅报告 |
| [CatVersion v1](https://arxiv.org/html/2311.14631v1) | 2023-11-27 | 个体偏移进入文本编码器 K/V；2+2+2=6 | 标准完成 | 仅报告 |
| [SEGIC v1](https://arxiv.org/html/2311.14671v1) | 2023-11-27 | 冻结视觉对应与下游分割验证分离；2+2+2=6 | 标准完成 | 仅报告 |
| [Annotation Sensitivity v1](https://arxiv.org/html/2311.14212v1) | 2023-11-27 | 随机改变标注界面后对照下游同测试；2+2+2=6 | 标准完成 | 仅报告 |
| [Cultural Bias Audit v1](https://arxiv.org/pdf/2311.14096v1) | 2023-11-27 | 本地化 prompt 的总体和子群反向结果；2+2+2=6 | 标准完成 | 仅报告 |
| [无显式正则回归 v1](https://arxiv.org/pdf/2311.14609v1) | 2023-11-27 | 区别显式正则与按特定构造获得一致性；2+1+2=5 | 标准完成 | 仅报告 |
| [CrossGET v3](https://arxiv.org/html/2305.17455v3) | 2023-11-27 | 重要修订，新增 greedy 与 beam 独立分列及裁剪位置敏感性；不重复评分 | 深入完成 | 仅报告 |
| [污染测量 v2](https://arxiv.org/html/2310.17623v2) | 2023-11-27 | 重要修订，通用模型数和 Arc-Easy 的窄评价纠错；不重复评分 | 深入完成 | 仅报告 |
| [Think-on-Graph v5](https://arxiv.org/html/2307.07697v5) | 2023-11-27 | 重要修订，CWQ 数字更正但 ToG/ToG-R 行标签仍有冲突；不重复评分 | 深入完成 | 仅报告 |
| [MovieChat v2](https://arxiv.org/html/2307.16449v2) | 2023-11-27 | 重要修订，长视频评测和同模型记忆消融新增；不重复评分 | 深入完成 | 仅报告 |
| [Langevin Predictive Coding v1](https://arxiv.org/html/2311.13664v1) | 2023-11-27 | 噪声状态推断、编码器暖启动与轻量预条件的质量和计算边界；2+2+2=6 | 标准完成 | 仅报告 |
| [Exascale-Tensor v1](https://arxiv.org/html/2311.13693v1) | 2023-11-27 | 压缩、CP 分解和重构分阶段以改变分解中间张量资源上限；2+2+2=6 | 标准完成 | 仅报告 |
| [R2KD v1](https://arxiv.org/html/2311.13934v1) | 2023-11-27 | 相关距离蒸馏加剪枝辅助教师，改变学生侧的监督成本；2+1+2=5 | 标准完成 | 仅报告 |
| [ParaDiffusion v1](https://arxiv.org/html/2311.14284v1) | 2023-11-27 | 用长语义条件、适配器及长文本训练数据分解文生图瓶颈；2+1+2=5 | 标准完成 | 仅报告 |
| [Individual Class Cosine KD v1](https://arxiv.org/html/2311.14307v1) | 2023-11-27 | 同一类别沿 minibatch 样本轴对齐教师与学生，不等于每样本对齐类别向量；2+1+2=5 | 标准完成 | 仅报告 |
| [Energy KD v1](https://arxiv.org/html/2311.14334v1) | 2023-11-27 | 按样本能量分数调节蒸馏权重，和 ERKD 的类别信息/加权对象有别；2+1+2=5 | 标准完成 | 仅报告 |
| [Adaptive Gradient-Importance Sampling v1](https://arxiv.org/html/2311.14468v1) | 2023-11-27 | 以输出梯度代理和缓存更新控制逐样本分数计算成本；2+2+2=6 | 标准完成 | 仅报告 |
| [DDO v2](https://arxiv.org/html/2302.07400v2) | 2023-11-27 | 重要修订，函数值扩散新增多分辨率实测及对照；不重复评分 | 深入完成 | 仅报告 |
| [S5 Reinforcement Learning v3](https://arxiv.org/html/2303.03982v3) | 2023-11-27 | 重要修订，新增 POPGym 与随机投影 CartPole，把单任务记忆结论扩到多种部分可观测任务；不重复评分 | 深入完成 | 仅报告 |
| [Associative Transformer v2](https://arxiv.org/html/2309.12862v2) | 2023-11-27 | 重要修订，新增冻结存储与完全跳过 memory-forward 的消融，更新平滑公式的权重位置；不重复评分 | 深入完成 | 仅报告 |
| [Particle Guidance v2（非生物实验）](https://arxiv.org/html/2310.13102v2#A1.SS1) | 2023-11-27 | 重要修订，新增固定势形式与合成分布评估，区分组内差异与单样本边缘忠实度；不重复评分 | 深入完成 | 仅报告 |
| [Discrete Diffusion World Model v2](https://arxiv.org/html/2311.01017v2) | 2023-11-27 | 重要修订，新增点云 tokenizer 消融，补报另一误差指标对引导强度的反侧；不重复评分 | 深入完成 | 仅报告 |
| [GPT-4 Rust Proof Synthesis v2](https://arxiv.org/html/2311.03739v2) | 2023-11-27 | 重要修订，补形式证明自动完成重测，但模型与重试预算共同变化；不重复评分 | 深入完成 | 仅报告 |
| [Monkey v2](https://arxiv.org/html/2311.06607v2) | 2023-11-27 | 重要修订，新增分辨率、插值与适配器数量的分列消融；不重复评分 | 深入完成 | 仅报告 |
| [EdgeFM v3](https://arxiv.org/html/2311.10986v3) | 2023-11-27 | 重要修订，新增全云开集识别基线的网络延时范围；不重复评分 | 深入完成 | 仅报告 |
| [E2STR v2](https://arxiv.org/html/2311.13120v2) | 2023-11-27 | 重要修订，新增上下文长度、检索池规模与域偏移三种测量；不重复评分 | 深入完成 | 仅报告 |
| [源 2.0 首发技术报告](https://github.com/IEIT-Yuan/Yuan-2.0/blob/6c3044103/docs/Yuan2.0_paper.pdf) | 2023-11-27 | 将局部滤波的质量和计算边界、弱节点内互联下的训练并行取舍分开；2+3+2=7 | 深入完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要) |
| [Non-stationary Transformers v4](https://arxiv.org/html/2205.14415v4) | 2023-11-27 | 重要修订，反归一化公式括号改位，直接影响实现正确性；不重复评分 | 深入完成 | 仅报告 |
| [CdSprites+ Multimodal VAE v2](https://arxiv.org/html/2209.03048v2) | 2023-11-27 | 重要修订，五级及三类度量沿用 v1，新增跨模型对照并分列训练轮数；不重复评分 | 深入完成 | 仅报告 |
| [RECODE Visual Relation v3](https://arxiv.org/html/2305.12476v3) | 2023-11-27 | 重要修订，新增显式区分有训练和无训练的关系检测对照；不重复评分 | 深入完成 | 仅报告 |
| [OOD Model Selection & Calibration v2](https://arxiv.org/html/2307.08187v2) | 2023-11-27 | 重要修订，97 个跨预训练数据源的模型，比较 ID/OOD 排序及其与 ECE 的区别；不重复评分 | 深入完成 | 仅报告 |
| [Diffusion Data for VAE v2](https://arxiv.org/html/2310.19653v2) | 2023-11-27 | 重要修订，新增下游与逐图 ELBO 评价；鲁棒性差距沿用 v1；不重复评分 | 深入完成 | 仅报告 |
| [DeLL Continuous Evaluation v1](https://arxiv.org/html/2311.13648v1) | 2023-11-27 | 把部署冻结策略下的任务映射、增长缓存与回报单独计量；2+2+2=6 | 标准完成 | 仅报告 |
| [AdapterFL v1](https://arxiv.org/html/2311.14037v1) | 2023-11-27 | 同源特征模块跨异构模型聚合，其它模块按设备类分组；2+2+2=6 | 标准完成 | 仅报告 |
| [HGCLIP v1](https://arxiv.org/html/2311.14064v1) | 2023-11-27 | 图聚合利用类别层级，提示适配和层级先验可分列检查；2+1+2=5 | 标准完成 | 仅报告 |
| [MVControl v1](https://arxiv.org/html/2311.14494v1) | 2023-11-27 | 空间边缘与相对相机姿态共同约束多视图条件；2+1+2=5 | 标准完成 | 仅报告 |
| [MGS Stereotype Audit v1](https://arxiv.org/pdf/2311.14126v1) | 2023-11-27 | 审计的多类检测器和二分类对照不能替代对生成器的真值验证；2+1+2=5 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

下列为作者的确版证据和处置。 [原件与检查记录](../_sources/daily-20231128/DISCOVERY.md)保留了实际范围；[逐项证据和 Books 对照](../_sources/daily-20231128/EVIDENCE.md)供非作者复核。

### [HalluciDoctor v1](https://arxiv.org/html/2311.13614v1)

§4、表 2、§5 表 3–4：跨核对从已有指令中清理对象／关系／属性不符，LLaVA+ 是清理，LLaVA++ 再做反事实长尾补齐。MS-COCO 同 MiniGPT4-7B 的实例级对象 CHAIR 原始 12.0、清理 5.9、再补齐 5.7；关系则为 12.2、6.1、5.4，不能把两段收益相加后都归补齐。mPLUG-Owl-7B 同序对象 10.6、7.6、6.4，作用大小随骨干变；MME 感知/认知按子任务求和，不能当做开放式真实安全率。作者判别、分布和增广数据量仍可能影响结果；不宣称能发现全部视觉错误。拟 2+2+2=6，标准审阅，局部标注审核与长尾补齐对照，仅报告，不取代整章通用数据策略。



### [PrivateLoRA v1](https://arxiv.org/pdf/2311.14030v1)

确版 PDF §3.2–3.4、式 5/9、表 1–3。端管私有残差变换、云持冻结 decoder 并以投影传低秩残差，通信基数由隐藏宽度换成两个方向的 rank；独立上下行与边缘算力仍入账，且仅调 Q/K/V 的设置不同于一般逐层全投影。表 2 设 60 Mbps 上行、100 Mbps 下行；表 3 把单 A100 80GB/手机单侧速度实测与 D&C 的数值估算明确分列，表中 generation TPS 是单请求 decode，不能与文中 prefill 速度混，也不能写成实测 5G 端云 SLO。传 activation 改变数据驻留但不证明抗反演或隐私保证，不展开攻击。拟 2+2+2=6，标准审阅、仅报告；可作为端云通信成本例，不证明所有 PEFT 采用分拆更好。

### [CRISP v1](https://arxiv.org/html/2311.14272v1)

§III-A–E、Fig. 7–8、§IV-A/B：用类集合梯度做裁剪，粗粒度块直接灭零，小块保留便于执行的 N:M 格式；精度与稀疏模式是在 ImageNet/CIFAR-100 的图像分类约束下，Fig. 7 为 5 次均值、作者微调 50 epochs、batch 32、每类 256 样本，部分 OCAP/CAPNN 来源是引用结果而非等预算重跑。Fig. 8 ResNet-50 逐层周期/能耗来自 Sparseloop 与 CACTI 模型；不能写成真实 NVIDIA 卡端到端次数或 LLM 结论。拟 2+1+2=5，标准审阅、仅报告。


### [Natural-language Feedback v1](https://arxiv.org/html/2311.14543v1)

§3–4、§6 表 1／Fig. 4、§7 表 2–3：显式生成 critique 再修订给出比单独 preferred answer 更可审计的监督，但不同流程付出额外梯度数据和每轮模型调用。表 1 `原答→批评→修订` 对省去批评的管线，五位 AMT 评委给 54.0%，GPT-4 裁判 56.9%；不是跨数据普效，另见迭代提升不能无限外推。§7 的 551 条诊断问题由 GPT-4 生成、ChatGPT 评分；覆盖错误分与执行给定反馈的遵从分之间不得混用，也不能当独立人评。拟 2+2+2=6，标准审阅、仅报告，未证明在同总生成预算下必胜。

### [Calibrated LMs Must Hallucinate v1](https://arxiv.org/html/2311.14648v1)

§3–5 的 Thm 1 作用于 factoid 支持集和固定分区，Cor 1–3 另加世界稀疏性及 regular/arbitrary-fact 假设。Good–Turing 的样本单次出现比例估计未见质量，经过校准误差和有限样本惩罚后才产生特定生成模型的下界；已见、可验证系统事实、后训练机制和任意问答不在此全称陈述内。Fig. 1 只引用既有模型校准曲线，不是论文自行识别幻觉因果的实验。拟 3+2+3=8，待与 `PLATFORM-EVALUATION-SYSTEM` 的校准/事实判断边界比较；如果书稿输出只需“置信度不是事实真值”，本理论不宜硬塞为泛化部署结论。

### [Entropy-Reweighted KD v1](https://arxiv.org/html/2311.13621v1)

§3 表 2 与 §4 表 5：按教师软预测的熵，不按学生误差，对蒸馏损失分配样本权重；Tiny-ImageNet 的 ResNet32×4→ResNet8×4 普通 KD Top-1 56.00→59.93，既有 MLD 61.91→62.55，增益随已有蒸馏机制变化。温度是独立调参，教师表达不确定并不等于样本干净/有价值，不外推软标签大语言模型或无额外教师成本。拟 2+1+2=5，仅报告。

### [Efficient Transformer Distillation v1](https://arxiv.org/html/2311.13657v1)

§4 表 2、4、7：蒸馏小模型与替换注意力的成本贡献不能叠乘。统一单 80GB A100，作者分别以 512/4096 tokens 比时延与峰值显存；表 7 RoBERTa 单做 KD 的时延 −39.9%、GLUE −4.6%，单改 Longformer 注意力时延 +0.7%、显存 −15.8%，才得到另测长任务的分支。表 4 手工扩到 4096 的 DistilBERT 虽快于 Longformer（0.636 vs 1.110 秒），峰值显存更高（29,706 vs 11,881 MB），不能说更快且更省。仅为编码器 NER/QA 与作者设置，不是生成 LLM 的 TTFT 或线上吞吐。拟 2+2+2=6，仅报告。

### [NS-MAE v1](https://arxiv.org/html/2311.13750v1)

§III–IV 表 I、III、VI：空间渲染本身是重建监督，从被遮掩的相机/激光输入跨投影学习统一表征，检测和分割的下游网络仍独立。nuScenes val 的单 sweep、128×352、相机＋激光 BEVFusion mAP 50.5→51.5；相机 BEVDet 分支不是同传感器预算的横比。表 VI 的单独一种渲染目标方案 mAP 50.2，说明任一自监督子部件并非必然独立增益。离线感知不证交通闭环或安全。拟 2+2+2=6，仅报告。

### [Posterior Distillation Sampling v1](https://arxiv.org/html/2311.13831v1)

方法及表 1–2：以源轨迹与编辑轨迹的随机部分匹配，而非只将噪声回归成目标类别。NeRF 作者用户偏好是 PDS 49.33 vs IN2N 27.71%；SVG 的 PDS LPIPS 0.3121 好于 SDS 0.4855，但 CLIP 0.2504 低于 SDS 0.2606。编辑保真和文字匹配不一定一致，依赖源表示和优化步骤，不作为普通图像生成质量或实时性结论。拟 2+2+2=6，仅报告。

### [Lego v1](https://arxiv.org/html/2311.13833v1)

方法与表 2：给多词概念做嵌入反演，用主体分离和上下文损失限制将动作/属性学成原来主体；此处并不改扩散模型的参数。图集数量概念的 200 张人核例在目标 3 个主体时为 107 vs LDM 85，4 个时 63 vs 18；数量任务、用户偏好与 Flan-T5 裁判是不同评估，不用主观分数替跨对象泛化。拟 2+1+2=5，仅报告。

### [LLaMAC v1](https://arxiv.org/html/2311.13884v1)

§3–4 表 1–2：策略生成与内部/外部反馈校正有不同执行角色；对同场网格，easy 2×2 两法成功率均 100%，作者均值 token 从 HMAS-2 约 49,878 到 LLaMAC 23,921；hard 4×8 仍非全成功。支持受控模拟中循环反馈路由与计算预算的局部差异，不能将具名控制器等同可形式验证的 actor–critic 或物理行动能力。拟 2+2+1=5，仅报告。

### [MLLM-Bench v1](https://arxiv.org/html/2311.13951v1)

§3 表 5–8 对同一模型集换 GPT-4V 与 LLaVA-v1.5 的 anchor 后，胜/平/负与 score ratio 不可互换。GPT-4V 同时参与裁判或基准回答时，评估器偏好不可从输出质量分离；Qwen-VL-Chat 在 LLaVA anchor 的总胜数 116、平均比值 1.00 正说明两种报告方式回答不同问题。拟 2+1+2=5，只留评价口径与锚点敏感性，不收“封闭模型普遍强”榜单判断。

### [Generative Distillation v1](https://arxiv.org/html/2311.14028v1)

§3–4 表 1–2 与附录表 4：回放生成样本外另模仿旧模型各时刻去噪，而非把旧数据只当像素监督。Fashion-MNIST 五任务、共同两步 DDIM 旧样本支路，3 seeds 的末任务 FID 均值 replay 211.8、蒸馏 23.5、联合真实训练 15.5；KLD 和下游分类另报。把教师生成提高到 10/100 步并非 FID 单调，附录表 4 的 20.29/23.69 有较大标准误差。未验证真实大分辨率视频；每步教师成本要另算。拟 2+2+2=6，仅报告。

### [CLIP 压缩敏感性 v1](https://arxiv.org/html/2311.14029v1)

§4–5 Fig. 1–4 与附录：原图与不同压缩级别下同一分类和提示套表；在 CIFAR-10/STL-10 的 ResNet50/ViT-B32 上观察到精确率与个别标签漂移。定点反证是输入处理须随 zero-shot 质量记录；Integrated Gradients 的例示归因不证明压缩伪影是所有集的唯一机制。拟 2+1+2=5，仅报告。

### [MC-CoT v1](https://arxiv.org/html/2311.14109v1)

§5 表 3–4：比较逐任务采样多条解释并联合评分，对 ScienceQA 同设置均值 90.64，单均值聚合 90.03，单加权 89.79。解释文本 RougeL 接近仍可能有不同的答案准确度（base 对比 96.97→97.98 / 84.91→90.64），且多条采样/修订花额外预算。只用模态推理的通用评价边界，不展开不相干学科题；不证同算力替代更大模型。拟 2+2+2=6，仅报告。

### [Decoupled Content and Motion v1](https://arxiv.org/html/2311.14294v1)

Fig. 2、表 1–4：在条件首帧已提供外观时，生成负担转向运动向量与残差，重构模块负责把它们作用于首图。表 4 的一个 16×128×128×3 batch，D-VDM / ED-VDM FLOPs 8,611G / 78G、占用 11.49 / 3.47 GB；后者增加运动表示编码且不同模型构造，不能把单 batch FLOPs 差当整个训练预算。BAIR 64² 表 3 与有文本的 MHAD/NATOPS 表 1 不同。拟 2+2+2=6，仅报告。

### [Synchronized Multi-Frame Diffusion v1](https://arxiv.org/html/2311.14343v1)

§3–5 表 1、Fig. 2：让原视频光流及可见性掩膜决定多帧何处早期共享信息；此处已有真实源视频，不是从文字生成全新时序。DAVIS 512²、Stable Diffusion 1.5、20 DDPM steps，Fram-Acc 0.7891 vs 帧独立 SD 0.9104，而 Feat-Con 0.9785 vs 0.8545，局部一致性收益伴随画面指标取舍；FateZero 的 Mont-MSE 12.0448 也优于本文 20.0540。流估计与前后处理不是免费，原文硬件名按其披露、不认证型号。拟 2+2+2=6，仅报告。

### [tinyCLAP v1](https://arxiv.org/html/2311.14517v1)

§2.2–2.3、表 1 和 Fig. 2：共享文本编码器下可仅蒸馏音频端，再压共享潜空间维度；不等于任意单模态损失都保留跨模态几何。PhiNet_2 13M 在 TUT17/US8k/ESC50 差 2.5/2.7/5.0 pp，3.2M PhiNet_6 在 ESC50 差 40.6 pp，容量阈值明显依任务。参数和 FLOPs 不是端侧墙钟。拟 2+1+2=5，仅报告。

### [ToddlerDiffusion v1](https://arxiv.org/html/2311.14542v1)

§4 表 1–4：轮廓、调色及细化形成可干预中间监督。表 1 某类轮廓增强使第二阶段 FID 8.6→9.89 变差，整体反而 16.10→13.94；局部最优不能替都接起来验。LSUN-Churches 同单 V100 batch 1、50 步的表 4，FID 15.16→10.63，而采样 FPS 1.28→1.20 非加速；“提速”须在配对总质量且包含各阶段时比较。拟 2+2+2=6，仅报告。

### [Griffon v1](https://arxiv.org/html/2311.14552v1)

§3、§4 表 2–4：同坐标字符串表达使单/多区域可走同解码器，不受专门 detection head 的类型限制；标签先或坐标先不是等价训练格式。MSCOCO val2017 同输入和消融设置，17.8→22.2 mAP；表 2 448 输入下 Griffon 23.2 vs FRCNN-R50 26.3，不足以取代专家，跨表评分策略需要分开。只采用本 v1 的证据、不借后续 v2 的多框实验。拟 2+2+2=6，仅报告。

### [Auto-Bench v1](https://arxiv.org/html/2311.14580v1)

§3–4 表 2–3 和附录表 6：从图像符号场景生成案例，再用不同 LLM 作评估，须把数据核验、判断正确、定量准确与相对排序分开。人工审核在问句有效性、答案、推理分别 89.37%、84.5%、85.5%，不是同一条全字段皆正确、也不是完整数据集验证；附录有分类正确各字段的计数。拟 2+1+2=5，仅报告生成/裁判的测量边界，不收危险任务实例。

### [CatVersion v1](https://arxiv.org/html/2311.14631v1)

§3–5 表 1–3：把基类→个体偏移加在文本编码器选定层 K/V，和改词嵌入或 U-Net 权重不同。表 3 去掉 residual 的文本/图像/整体对齐是 0.2651/0.7327/0.4407，完整 0.2514/0.8048/0.4498，文本单项没有支配；对齐数据和遮罩协议影响数值。只作少样本可控生成，模型规模与采样成本不外推。拟 2+2+2=6，仅报告。

### [SEGIC v1](https://arxiv.org/html/2311.14671v1)

§3–4 表 1–2、Fig. 3：冻结 DINOv2 把参考条件用几何、视觉和元 prompt 明示；冻结骨干不等于没有下游训练，联合训练设置与 COCO 排除下文要分。表 2 的 COCO-20i 53.6 单 SegIC 与表中使用额外方案的 62.3 不可当一项，主表 open-vocab `#` 标明类别约束，不能把 label 约束模式当 unrestricted 泛化。拟 2+2+2=6，仅报告。

### [Annotation Sensitivity v1](https://arxiv.org/html/2311.14212v1)

§3–4 表 1–4：随机改变五种标注工具配置，除正标签分布变化外，用同合并测试集的十个 BERT 模型平均控制评测口径。以 A→B 配置举例，OL balanced accuracy 0.772→0.792，HS 0.690→0.704，但 HS ROC-AUC 0.806→0.803，标签及阈值变化不等于统一进步。适用限标注设计与两类判断，不存例句，不作部署安全保证。拟 2+2+2=6，仅报告。

### [Cultural Bias Audit v1](https://arxiv.org/pdf/2311.14096v1)

Fig. 1–2、pp. 3–6：只固定十道 IVS 英文题，比较通用与国家标签 prompt 在 107 国别层的二维文化图距离。GPT-4 平均 2.53→1.52，但只有 78.5% 的地域方向改善；人口平均的距离变化不代表任意成员意见，也不能用三代模型差异归因 RLHF，训练语料和英语提示均有混杂。拟 2+2+2=6，仅报告已有分层评价在这一反例下的应用，拒绝把国家标签当个人真值。

### [无显式正则回归 v1](https://arxiv.org/pdf/2311.14609v1)

§§2、3.1–3.3 定理 1–3，尤其定理 2 要求输入 `[0,1]^d`、响应有指数矩、Hölder `p∈[1/2,1]` 与特定 logistic 网络的初始化、步长和截断，给期望平方误差接近 `n^(-1/(1+d))`；作者 Remark 3 只给 `p=1/2` 近最优。低维交互速率须假定分量只依赖 `d*` 个坐标，并非训练自动发现稀疏结构；Remark 2 称内部表示主要来自预初始化候选。拟 2+1+2=5，仅报告，不给一般深网/LLM 的训练规则。

### [CrossGET v3](https://arxiv.org/html/2305.17455v3)

[父版及协议差分](../_sources/daily-20231128/DISCOVERY.md#定点版本比较与机构续查)。Table 6/C.13/C.14 从单 beam 结论扩展出不同生成路径和表示裁剪位置的敏感性；OPT2.7B 的 greedy 对照甚至 ToMe 86.7 高于 CrossGET 84.1。只按同模式和同任务报，资源约束不完整时不宣称实机收益。重要评价修订，不重复评分，仅报告。

### [污染测量 v2](https://arxiv.org/html/2310.17623v2)

[父版与两版正文对照](../_sources/daily-20231128/DISCOVERY.md#定点版本比较与机构续查)。摘要的通用模型数更正不等于删除表中第五栏，试验身份精确到 Arc-Easy，不泛至整 ARC；多重检验及未检出边界改变采用口径，不给污染的普遍保证。重要评价纠错，不重复评分，仅报告。

### [Think-on-Graph v5](https://arxiv.org/html/2307.07697v5)

[父版差分](../_sources/daily-20231128/DISCOVERY.md#追加父子核验)。表 1 更新的是 GPT-4 **ToG-R** 的 CWQ（69.5→72.5），同表 GPT-4 **ToG** 为 67.6；表 2 则把 72.5 写在 **ToG** 行。这个标签矛盾在 v5 仍存在，不能当作两个确定的可互换结果；不采用 72.5 去比较其他方法的优势。只留修订事实和未决归属，若取得作者勘误或确版运行记录只重开 CWQ 行。不重复评分，仅报告。

### [MovieChat v2](https://arxiv.org/html/2307.16449v2)

[父版差分](../_sources/daily-20231128/DISCOVERY.md#追加父子核验)。表 3 同一 MovieChat-1K 协议，MovieChat 处理 2,048 帧、Video-ChatGPT 100 帧全局准确 62.3 vs 47.6，故不能解释为同帧预算的算法因果。表 5 去掉记忆机制的本模型消融比前述跨系统表更直接，但仍绑作者的 GPT-3.5／Claude／人工均值。Fig. 5 的短期/长期缓存长度和 consolidation 是不同变量；不转成通用阈值。v1 已有缓冲合并机制，v2 新增评测和适用边界，重要修订、不重复评分、仅报告。

### [Langevin Predictive Coding v1](https://arxiv.org/html/2311.13664v1)

§3–4 表 1 区分每个数据点内部状态的重复更新与外层优化，预条件缓解步长/曲率敏感性，不是免费采样。CelebA 第 15 epoch，预条件 PC 的 FID 89.29 低于 VAE 的 104.97，但 FDD 2,144.65 高于 1,718.71、coverage 0.02 低于 0.06。epoch/更新数改善不能当作等时间加速，不能择一种指标宣告超越 VAE。暖启动与内层求解折中只作历史局部对照。

### [Exascale-Tensor v1](https://arxiv.org/html/2311.13693v1)

§4–5、表 I，仅核通用张量层：先形成低维分解问题，做 CP 后把因子映回原空间，和直接在稠密原张量上迭代的资源需求不同。CIFAR-10 ResNet-34 的 CP 行报准确率/用时 67.8%/91 s，对照 MATLAB 63.7%/133 s、TensorLy 59.2%/125 s；跨工具/实现比较不能把用时差独立归因给 Tensor Core 或分解算法。只支持作者分解实验，非未压缩模型推理或 LLM 实测，不整合。

### [R2KD v1](https://arxiv.org/html/2311.13934v1)

§III–IV、表 III：除原教师还要用剪枝教师和增强视图，相关性损失作用于增强样本的关系，不能把收益说成仅换距离。ImageNet ResNet50→MobileNetV1 的 top-1 73.47，DKD 72.05、ReviewKD 72.56；这不是等教师前向预算，不证明 LLM 蒸馏也有效。新增教师的计算成本随稀疏实施而变，不把参数剪枝量读成吞吐。

### [ParaDiffusion v1](https://arxiv.org/html/2311.14284v1)

§3–4 表 3–4：文本端的上下文容量与训练数据的叙述信息是不同变量。人评 400 个对比提示中，4.2M LoRA 对无 LoRA 为 50.6% 胜/45.1% 败，16.7M 为 51.1%/45.3%；留给平局的余量和有限样本不支持强适配器排序。表 4 长文本构造是另一对照，不能从长输入、FID 或人评单独反推出长事实逐一遵循。只留图文条件的历史局部试验。

### [Individual Class Cosine KD v1](https://arxiv.org/html/2311.14307v1)

§3、表 3：类别维分别计算教师/学生的批间余弦关系，再与其它训练项合用；有效样本分布和批大小会左右该方向。CIFAR-100 Res32×4→Res8×4 对照按组成列 73.33→75.86→77.97，只支持这个训练设置下逐步改善，不能把最后一段归给第一项或推出在线/小 batch 稳健性，仅报告。

### [Energy KD v1](https://arxiv.org/html/2311.14334v1)

§3–4，表 2 的 VGG13→VGG8 DKD 对照 74.68→75.21；表 4 的适用温度随教师/学生组合变化。能量分数是本配置的可靠性代理，不是概率校准或因果真值，增益不能从不同蒸馏行或不同模型跨算。该结果只保留为样本权重设计案例。

### [Adaptive Gradient-Importance Sampling v1](https://arxiv.org/html/2311.14468v1)

方法和 CIFAR-100 图 5：输出梯度用来近似全参数梯度的重要性，缓存并非每次重评，陈旧的优先级与代理误差是新增代价。图需分按 epoch 与按时间的曲线，采样分布变化让相同 epoch 不是相同 wall-clock；依赖样本可被再访问，不能推广到只读一次的数据流，局部训练采样对照。

### [DDO v2](https://arxiv.org/html/2302.07400v2)

[版本史](https://arxiv.org/abs/2302.07400v2)；[原父版](https://arxiv.org/html/2302.07400v1)，同日 Replacement #575。两版以官方版本页绑定；v2 HTML 作者行渲染成模板，不据 HTML 作者行识别。v2 MNIST-SDF 表 1 以 64² 学习后切换生成网格：64² 的 DDO/GANO FID 3.36/3.41，precision 0.72/0.75 不占优；256² FID 21.90/23.89、recall 0.35/0.32，两者绝对质量都随分辨率增高退化。图 8 的截断频率边界使输出圆滑，不能把可切换网格等同于凭空恢复细节；离散化理论不另记新家族。 不重复评分，仅报告。

### [S5 Reinforcement Learning v3](https://arxiv.org/html/2303.03982v3)

[版本史](https://arxiv.org/abs/2303.03982v3)；[原父版](https://arxiv.org/html/2303.03982v2)，同日 Replacement #584。v2 已允许训练轨迹内部状态重置；v3 §§4.2–4.4、图 1–2 和表 5 分开了 bsuite、POPGym 和上下文适应。图 2/表 5 在单 A40 全程 JAX 编译，取实现的 POPGym 子集，回报为按环境 MMER 归一、八种子，时间列是单种子；原 POPGym 不同平台的时间不是同机算法对照。并行扫描与边界 reset 是具体序列条件，不把 RL 环境回报写成通用长上下文能力。 不重复评分，仅报告。

### [Associative Transformer v2](https://arxiv.org/html/2309.12862v2)

[版本史](https://arxiv.org/abs/2309.12862v2)；[原父版](https://arxiv.org/html/2309.12862v1)，同日 Replacement #672。v2 附录 A.5 图 8、表 7–8：测试期都不写回显式记忆，正常路径仍做 memory-forward，完全跳过才是对照。AiT-Medium CIFAR-10 84.59→84.50、Pet 30.05→28.68，关系测试的 AiT-Small 76.82→75.17；不声称这是跨请求写记忆。两版公式将 α 在旧/新向量上的系数位置互换，不从文章更改推断代码历史或效果归因。只作视觉关系与开销的局部评价。 不重复评分，仅报告。

### [Particle Guidance v2（非生物实验）](https://arxiv.org/html/2310.13102v2#A1.SS1)

[版本史](https://arxiv.org/abs/2310.13102v2)；[原父版的对应安全小节](https://arxiv.org/html/2310.13102v1#S3)，同日 Replacement #706。只审 v2 §5 的通用性质和附录 A.1 合成混合分布；原版已提出样本耦合，修订并非新的采样家族。合成对照的模式覆盖计数不是单样本分布正确性的证据，且组大小、势函数、目标边缘与质量指标是不同变化轴；只保留评价边界，不采用或记录生物应用。 不重复评分，仅报告。

### [Discrete Diffusion World Model v2](https://arxiv.org/html/2311.01017v2)

[版本史](https://arxiv.org/abs/2311.01017v2)；[原父版](https://arxiv.org/html/2311.01017v1)，同日 Replacement #727。表 3 在 nuScenes 三秒预测，w=0→1 时 Chamfer 1.40→0.56，而 AbsRel Mean 8.34→9.32；v2 补充深度相对误差，不能泛称所有误差同步下降。表 7 删粗重构分支和 spatial skipping 后从头训练，同时变了监督和跳过过程，不能据此孤立出单个效率因果。附录反事实轨迹只是预测可视化，不是控制实车安全验证。 不重复评分，仅报告。

### [GPT-4 Rust Proof Synthesis v2](https://arxiv.org/html/2311.03739v2)

[版本史](https://arxiv.org/abs/2311.03739v2)；[原父版](https://arxiv.org/html/2311.03739v1)，同日 Replacement #737。新增 §5.4 的 20 个程序，无人工完成由早期 GPT-4 的 3/20 到新版加两次额外尝试的 14/20；未作等次数模型替换或等模型预算反事实。不引文中的代码或重现细节。对代理的可用结论只是在改评测协议时同时报告模型快照、失败重试和人工接管，不将 11 例差值归给版本更新。 不重复评分，仅报告。


### [Monkey v2](https://arxiv.org/html/2311.06607v2)

[版本史](https://arxiv.org/abs/2311.06607v2)；[原父版](https://arxiv.org/html/2311.06607v1)，同日 Replacement #752。v2 表 5 在 896×896 直接插值的同策略下，0→1 个适配器 TextVQA 44.7→41.7；672×672/4 个适配器为 67.3，但同时变了 patch 输入策略和适配器数。主张从「越大越好」收窄为输入分块与训练配置共同决定局部效果；不能当作对固定视觉编码器的普遍缩放定律。v1 已有较高分辨率方法，不重计。 不重复评分，仅报告。

### [EdgeFM v3](https://arxiv.org/html/2311.10986v3)

[版本史](https://arxiv.org/abs/2311.10986v3)；[原父版](https://arxiv.org/html/2311.10986v2)，同日 Replacement #774。v3 §3.1/图 2 在一套办公室流图、Jetson Nano 和云端 ImageBind 配置下观测 200–630 ms；v2 已有端云路由，旧的路由阈值和开集结果不能作为 v3 新算法。表 1 的模型/小模型分组标签重排不改变局部准确率。网络动态和测量设置决定该范围，不是延迟 SLO 或对其它 FM/设备的收益保证；候选保留新增基线，不据此更改共享 road map。 不重复评分，仅报告。

### [E2STR v2](https://arxiv.org/html/2311.13120v2)

[版本史](https://arxiv.org/abs/2311.13120v2)；[原父版](https://arxiv.org/html/2311.13120v1)，同日 Replacement #797。v2 表 7 的 0→16 prompts 从 0.071→0.196 s，表 8 的池 100→500 是 0.094→0.101 s，两者改变的是不同预算，不能相乘或相加估算部署。表 9 IAM 无上下文/同域/异域 MPSC 为 69.51/74.10/72.17，不能从多拿提示推出任意域皆改善。仅保留场景文本识别协议的修订，不外推 LLM 服务开销。 不重复评分，仅报告。

### [源 2.0 首发技术报告](https://github.com/IEIT-Yuan/Yuan-2.0/blob/6c3044103/docs/Yuan2.0_paper.pdf)

§3.1/表 1 在相同层数和隐层维度下，基础注意力是 160.3M、577 ms/步、测试 loss 1.251；两层因果局部滤波加 RMSNorm 是 167.4M、631 ms、1.2069。局部滤波先改 Q/K 一侧的输入构造，再作全局注意力匹配，不是把上下文截成滑窗；算力、参数与时间未配平。§3.4/图 3 用非均匀层分配和独立末段 loss 内存处理换取不用 TP 的可行性：24 层/8 stage 示例首段报告 78→56 GB；尾段分块 loss 是另一措施，不能把容量收益当作整步加速。表 6 的 96/256 芯片 P2P 扫描是模型预测，3.2% 只对应作者用于检验的一个实测对照，不担保任意拓扑等比例变化。首发报道和确版仓文件都在本窗，作者提交时钟及后来的 arXiv 公告不作为本窗依据；HF 上三条转换制品的最早历史在 12 月，不证明 11-27 的网盘文件当时可下载。`TRAIN-PIPELINE-PARALLEL` 的 [Ch38「Stage Balance 比平均 Layer 数更重要」](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要)已明确用 stage 显存峰值、最长步、首尾特殊模块和链路费用选分区；本项不增加可推广判据，不重复写书。

### [Non-stationary Transformers v4](https://arxiv.org/html/2205.14415v4)

同日 Replacement #539；[父版 v3](https://arxiv.org/html/2205.14415v3)、[官方版本履历](https://arxiv.org/abs/2205.14415v4)。v3 式 (2) 把均值放在与 σ 相乘的括号内，v4 变为 `σ⊙y′+μ`，与前向 `(x−μ)/σ` 正好求逆。`μ=10, σ=2, y′=3` 时，v3 原写法得到 26、v4 得 16；σ=1 或 μ=0 会掩盖差异。对应标题、图注与实验表未见关键指标改动，不断言代码实现随公式改或过去结果需重算。保留单点正确性纠错，不替 Ch17 增添通用归一化机制。 不重复评分。

### [CdSprites+ Multimodal VAE v2](https://arxiv.org/html/2209.03048v2)

同日 Replacement #546；[父版 v1](https://arxiv.org/html/2209.03048v1)、[官方版本履历](https://arxiv.org/abs/2209.03048v2)。 v1 §3.3、表 2 及附录已有 CdSprites+ 五级，以及 Strict（整样本全对）、Feats（按特征）和 Letters（字母）三类度量。v2 表 4 把比较扩至四种模型，附录表 12–15 增模型对照；表 6 分列 150/250 epochs，不能读成等训练预算。例如 Level 3 平均 1.2/3 个特征正确不等于 40% 样本全对；合成文字和图形不能替真实组合泛化。只把新增模型对照作为评价修订，不重复评分，仅报告。

### [RECODE Visual Relation v3](https://arxiv.org/html/2305.12476v3)

同日 Replacement #603；[父版 v2](https://arxiv.org/html/2305.12476v2)、[官方版本履历](https://arxiv.org/abs/2305.12476v3)。v3 附录新增表 5，主表 1/2 的设置延续 v2；比较在 Visual Genome 上的 zR@20/50/100 时，同时有是否训练、是否看过关系、是否借助图谱等列。不同训练数据来源的分数只能界定任务的不同预算，不是无训练方案真实打赢有训练系统。新列和对照改变评价采用边界，不把原来的视觉线索合成重计机制。 不重复评分。

### [OOD Model Selection & Calibration v2](https://arxiv.org/html/2307.08187v2)

同日 Replacement #633；[父版 v1](https://arxiv.org/html/2307.08187v1)、[官方版本履历](https://arxiv.org/abs/2307.08187v2)。 v2 §1、§4 实际覆盖 97 个预训练模型，既含 ImageNet 家族也含 JFT-300M；图 1 的简写不能当全体数据来源。§4–5 在四个 DomainBed 数据集上分开 ID/OOD 准确度排序和 ECE（期望校准误差）：图 2 仅在较高 ID 验证准确率区间才见相应排序关系，不能用 ID accuracy 代替校准。架构、参数量、预训练数据和微调策略并未统一控制，不外推为部署阈值。仅报告此版本的评价边界，不重复评分。

### [Diffusion Data for VAE v2](https://arxiv.org/html/2310.19653v2)

同日 Replacement #722；[父版 v1](https://arxiv.org/html/2310.19653v1)、[官方版本履历](https://arxiv.org/abs/2310.19653v2)。 v1 §5.4 已报告鲁棒性差距，v2 改标题不算首次纳入。真正新增的是附录 F 表 8 的 CIFAR-10 下游评估和附录 G 的逐图 ELBO（证据下界）分析：表示分类、重构及采样质量要分别看，33 个随机种子下多项差值小于标准差，逐图 ELBO 的改变不保证每项下游指标均改善。单独训练扩散生成器并生成数据另有成本。只收非操作性的评估反证，不重复评分，仅报告。

### [DeLL Continuous Evaluation v1](https://arxiv.org/html/2311.13648v1)

同日 New #20；§2、§4 表 2–3：冻结 encoder 后识别任务再选已训练策略。表 2 的 net-mean 是任务识别准确率乘单游戏回报的估算，不是动作与错误路由下完整联跑的实测。表 3 CEC 的 TNMR 0.71、E2E 0.48，同时 CEC 每任务增支持样本、E2E 不持缓冲；11 个 Atari 游戏、固定 α/β 与单套任务流不足以比较开放式代理长期适应，仅报告。

### [AdapterFL v1](https://arxiv.org/html/2311.14037v1)

同日 New #174；§IV 和 §§V-A/C、表 III：分块重组后不能聚合整模型，公共特征块跨类共享，下游模块维度/语义一致才可分组聚合。固定报告的 L-S 约 0.91M，在 CIFAR-100 β=0.6 下 AdapterFL 38.00 低于同重组 FedBase 的 38.84，而 β=0.3 为 36.60 vs 34.91。100 个设备资源档是在单 RTX 3090 Ti 工作站模拟的，不是移动端电量、传输、可用性实测，跨客户端同步也未可替换地消失。只留异构结构聚合对照。

### [HGCLIP v1](https://arxiv.org/html/2311.14064v1)

同日 New #184；用类别树结构聚合图文原型；表 4 在 CIFAR-100 两种层级上，双模 prompt 而无图为 90.67/85.81，加双图编码为 91.87/86.55。对照固定同层级定义，不代表没有标签树、图不准确或改变 prompt 后仍能保持层级一致。需要维护标签关系和提示，部分任务的层级还是作者生成；不把对固定图的特征增益写成通用 VLM 推理能力，仅报告。

### [MVControl v1](https://arxiv.org/html/2311.14494v1)

同日 New #347；§3、§4.2 图 3 固定给定边缘和视图，对照完整条件与去掉姿态成分，支持相对相机条件是对画面控制的一项变量；图 5 的 Zero123 参考图来自作者最终方案，不是完全独立的上游生成输入。训练报告是 8 张 A100、256²、50,000 步，另有下游 3D 优化成本；主要证据为定性图，不当作跨视角精确度、几何一致率或端到端效率证明。

### [MGS Stereotype Audit v1](https://arxiv.org/pdf/2311.14126v1)

同日 New #213；HTML 404，改取确版 PDF。§3–4、表 1 把多类与独立二分类的同类型结果分开，Race F1 为 0.882/0.821，Gender 为 0.698/0.661。多类实际是包含反刻板／无关类的句级闭集分类，不支持开放域多标签泛化。表 3 的 GPT-3.5/GPT-4 平均 0.6664/0.6652 只是同一检测器的代理，Race 项反而 0.7494→0.7560；不能当作总体偏见降低的显著或独立真值。只收测量设计和反侧，不复制标注例句。

## 5. 缺口与下一步

**本窗终态保留项**：下列隔离项不用于正面证据、不进入 Books、不支持无遗漏断言。只有各项列出的定点重开条件成立时才恢复相应条目。

### 日期或资格保留

以下三项见同期 CS New 榜，但论文级公开归属未证；不进入 §3／§4。#749 的原修订资格不成立，留在[父子台账](../_sources/daily-20231128/REVISIONS.md)，没有作为日期缺口保留。

- #17 [Prompt Risk Control v1](https://arxiv.org/html/2311.13628v1)：[ICLR 匿名原件](https://openreview.net/attachment?id=zrgqy65sQw&name=pdf#page=1) Def. 1、附录 C.2 表 2 已有相同的有限候选风险保证和三项对应值；[ICLR 统一讨论日程](https://iclr.cc/Conferences/2024/CallForPapers)不能证明这份确版当时对公众开放。仅在取得该附件或同内容初版的历史可见记录及公开时刻后重开；Ch66 本日不写。
- #56 [Sample-Efficient Training for Diffusion v1](https://arxiv.org/html/2311.13745v1)：[ICLR 匿名确版](https://openreview.net/pdf/9bc807a6bf90af1fbd33b3cdac989e3b0e728bee.pdf#page=1)已有定理 1.1／1.2 和推论 1.3 的限定结论；仍缺这份确版的公告或可见时钟。只在取得同内容确版带公开时间的记录后重开；Ch24 本日不写。
- #343 [Language Model Arithmetic v1](https://arxiv.org/html/2311.14479v1)：[同期公开事件档](https://data.gharchive.org/2023-11-26-11.json.gz)证明仓 721804431 在窗前公开（BJT 11-26 19:20:53，PublicEvent 33623657978），但无 ref/head，不能证明窗前论文确版或该时公开树。[ICLR 论坛](https://openreview.net/forum?id=SLw9fp4yI6)索引日期也可能只是投稿。仅在取得带公开时钟、可对到组合验证与表 7 的确版正文记录后重开论文；仓公开事件不替代正文归属。

**外部保留（不计候选、Books 或覆盖证明）：**

- [Replay Across Experiments](https://deepmind.google/research/publications/50575/) 的 DeepMind 选择目录标 11-27，但 [arXiv](https://arxiv.org/abs/2311.15951v1) 在本窗只有提交时钟，且同家族 [ICLR 2024 论坛](https://openreview.net/forum?id=Nf4Lm6fXN8) 的早期公开记录未能读取。网页挑战页与 API 403 不能确定首公开，也不以终稿 PDF 代首版。重开条件是公开的 OpenReview 版本、开放时间和可比父文，或官方 11-27 的确版首公开材料；仅重开这个家族。
- [Anthropic Research](https://www.anthropic.com/research)、[Meta Publications](https://ai.meta.com/research/publications/) 和 [Google Research Publications](https://research.google/pubs/) 缺足够的当窗叶页/历史日级实体。对于前两者，News/首页都不是研究档；Google 已保留博客与 DeepMind 选择目录的真实切片。重开只取带明确首公开日期及正文的目标叶页、或能证明分页范围的同期可读取目录。
- [Qwen](https://qwenlm.github.io/)、[Moonshot](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/) 与 [MiniMax](https://www.minimax.io/blog)：以 §2 列出的当日官方技术正文、模型提交/权重可见事件或同期目录为重开材料。Z.ai/ERNIE 不重复查已读的两个空分支切片。混元仅在另获恢复授权时打开。
- Seed 年目录 ID 27 [MagicAnimate](https://arxiv.org/abs/2311.16498v1) 标 BJT 11-27，但 arXiv v1 的 11-27 18:32:31 UTC 是 BJT 11-28 02:32:31 的**提交**；首轮同期 CS 公告在 BJT 11-29。[作者仓](https://github.com/magic-research/magic-animate#-news)后列 11-23，并有较早的 [PDF 文件提交](https://github.com/magic-research/magic-animate/commit/c0682319ff97)，却没有本窗 PDF 可见时刻；[实际回放的项目页](https://web.archive.org/web/20231129081448id_/https://showlab.github.io/magicanimate/)到 BJT 11-29 已同时链接预印 PDF 与 arXiv。只在取得 BJT 11-27 的带时钟公开正文或能对到确版的同期新增制品时重开此项。年目录另有 1 条未返回；仅以该条实体的题名、原件和公开日补查，不用 11 条替总量。
- [源 2.0 仓报告](https://github.com/IEIT-Yuan/Yuan-2.0/blob/6c3044103/docs/Yuan2.0_paper.pdf) 仅保留已证的技术发布。若源 2.0 出现 11-26 更早的公有仓事件或可用网盘快照，定点重核事件归属和当时权重可用性，不需重复当前 PDF 的证据。

## 6. 复核

复核者：主对话（非日报作者，合并独立复核 ASD-20231128-CAL 回执）

结论：通过

[独立全表回执](../_sources/daily-20231128/CALIBRATION.md)复取同期原榜，核作者原 61 项的首公开依据、采用命题、确版差异及 Books 判断，检查具名高信号排除并分层抽查 15 项普通排除，不将其余榜项表述为逐稿验证。主对话对照实际更新核 57 个候选与同数证据；三项论文日期独立隔离，#749 原主张在父版已有，新增定性例仍不改变采用，#546／#633／#722 范围已收窄，#631 保留表标签歧义而不采数作性能证据，#781 按综述范围排除。源 2.0 仅承认有同期见证的技术发布；Seed 实返 11/12，MagicAnimate 区分目录标签、仓时间、提交与公开。实际核 Ch24/66 无本日拟议写入，已有 Ch38 的 stage 约束继续有效。本窗未复现实验，§5 保留项不参与正面证据或 Books。

机器校验：V3 结构、窗口、候选和审阅标记通过，不替代上述独立复核。
