# Daily Research — 2023-10-28

**规范：** V3
**窗口：** 2023-10-27 ～ 2023-10-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T20:06:56+08:00

## 1. 结论

本窗 25 个家族已验收。MCUFormer 共同约束架构和运行工作集；ZipLM 的新增对照说明吞吐和单请求时延要独立测量；SEEDS 同 NFE 的耗时对照不证明普遍提速。双层数据重加权的步速失配、A/B 日志通过重训跨桶产生干扰，分别整合至 Ch27 和 Ch66，实稿通过独立写后。659 条是同期原榜索引，不是候选队列；MathVista 的同确版结果已在窗前公开，原登记日见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)解出 1,481 个日期条目、本窗为零；[10-25 Research 快照](https://web.archive.org/web/20231025165641id_/https://openai.com/research)有可读研究卡。 | 受阻 | RSS 切片已检查；仅以同期 Research 日目录或当窗具名技术正文重开该覆盖缺口。 |
| SRC-ANTHROPIC | [10-23 07:22:07Z Research 回放](https://web.archive.org/web/20231023072207id_/https://www.anthropic.com/research)实取 78,132 bytes，可读具体研究条目。 | 受阻 | 窗前快照不证 10-27；需本窗研究目录或已公开的具名技术正文。 |
| SRC-GOOGLE-AI | [Google Research 月档](https://research.google/blog/2023/10/)当日唯一博客为范围外的可穿戴心脏监测；[DeepMind 出版精选第 9 页](https://deepmind.google/research/publications/page/9/)最近的条目日期为 10-26、10-30。DeepMind 合作稿 #371 已作早发隔离。 | 受阻 | 两个实际现存切片已闭；仍缺两机构当时学术出版名录或具名首发，不把精选目录当全量。 |
| SRC-META-AI | [10-22 Research 快照](https://web.archive.org/web/20231022094403id_/https://ai.meta.com/research/)实有六项精选；[10-27 EpiK-Eval](https://ai.meta.com/research/publications/epik-eval-evaluation-for-language-models-as-epistemic-models/)是较早 arXiv v1 的同题入口。 | 受阻 | 具名收录已排除为首发；需当时全目录或独立的当窗新增技术正文。 |
| SRC-QWEN | 复用两个 GitHub 具名分支切片；[六个官方 HF 模型仓](../_sources/daily-20231028/AUTHOR-RESUME.md#机构与旧附件停点)的现存 main 历史跨过目标窗，均无窗内提交。 | 受阻 | 仅缺当日旧发布目录或其它标时官方技术制品，不再扫已查分支。 |
| SRC-DEEPSEEK | GitHub Coder main 目标切片空，[Coder-6.7B-Base 官方 HF 主干](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-6.7b-base/commits/main)返回 10 条，历史跨窗但无窗内提交。官网 exact CDX 无窗内回放；11-07 Coder 壳不补本窗。 | 受阻 | 在同期官网技术正文或独立标时制品出现时重开，不推断机构零发布。 |
| SRC-MOONSHOT | 现 Kimi 平台和组织仓实取；Kimi Blog exact CDX 无窗内档，已知 12-09 回放只有应用壳。 | 受阻 | 需标时的旧站研究正文或官方技术制品，非现首页或应用壳。 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停，本次未访问。 | 受阻 | 只在用户明确恢复后重开。 |
| SRC-ZAI | [ChatGLM3 主干](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-10-26&until=2023-10-28)、[PR #13](https://github.com/zai-org/ChatGLM3/pull/13)、[固定差分](https://github.com/zai-org/ChatGLM3/pull/13/files)和 [HF 权重史](https://huggingface.co/THUDM/chatglm3-6b/commits/main)。ChatGLM3 当窗制品见 §4；CogVLM [固定变更](https://github.com/zai-org/CogVLM/commit/e39f18652.patch)通告双语 demo 上线，不当成新机制。 | 受阻 | 具名制品切片已完成；官方 Research 当日目录未恢复，CogVLM 不把 demo 扩展为权重或新增对照。 |
| SRC-BYTEDANCE-SEED | [官方 2023 论文切片](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 11 项，5+5+1 页完全一致，转北京时间本窗无条目。 | 受阻 | 只关闭现行公开论文切片；当时的论文权限及技术博客全集未恢复。 |
| SRC-BAIDU-ERNIE | 两条具名仓分支目标切片空；[发行方平台文档](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)定明 ERNIE 4.0 邀请发布是 10-17。所查旧博客 exact CDX 请求超时。 | 受阻 | 只恢复 10-27 旧博客或其它标时技术正文，不重收 4.0。 |
| SRC-XIAOMI-MIMO | [发行人 2025 年一季度公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)把首个开源 MiMo 推理模型列于 2025-04。 | 不适用 | 不外推非 MiMo 的小米项目。 |
| SRC-MINIMAX | 中英文现站有正文；中文旧博客 exact CDX 无窗内档，现代页面不能回填。 | 受阻 | 本窗旧发布正文或可定位日期的官方模型产物。 |
| SRC-ARXIV | [同期原榜与主题筛](../_sources/daily-20231028/DISCOVERY.md) 346 New、38 Cross、275 Replace；续审按原号完成 5 条 Cross 与 6 对 Replace。 | 已检查 | 只覆盖本窗总榜及已记录主题；具名旧附件仍按 §5 隔离。 |
| SRC-OPENREVIEW | [具名公开字段及附件回查](../_sources/daily-20231028/AUTHOR-RESUME.md#机构与旧附件停点)；#371 查到北京 10-14 公开的同题 note，#565 现 CoRL PDF 可确定 Table 1 的内容。 | 受阻 | 需要带公开时钟的确版旧附件，不能以当前 PDF 反推原稿载荷。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MCUFormer v1](https://arxiv.org/html/2310.16898v1) | 2023-10-27 | 把内存上限同时施加在架构搜索与算子工作集，而非只检查模型文件大小；2 + 1 + 2 = 5 | 标准完成 | 仅报告：绑定 MCU 器件与 int8 图像分类，不给 GPU/LLM 内存或吞吐承诺。 |
| [Zephyr v1](https://arxiv.org/html/2310.16944v1) | 2023-10-27 | 不重收旧制品；采用论文中同基座拆分 dSFT、dDPO 的对照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34 的 SFT/DPO 分责](../../../../books/part-04-training-system/34-dpo.md#与-sftppogrpo-的统一比较)。 |
| [GEMM Micro-kernels with Exo v1](https://arxiv.org/html/2310.17408v1) | 2023-10-27 | 用按尾部尺寸特化的微核对照通用边缘路径，并展示完整库预取仍能改写排序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ARM 局部算子与编译计划实例，不证明完整模型速度。 |
| [ChatGLM3 10-27 发布](https://github.com/zai-org/ChatGLM3/blob/40c6dc126e50311c86cc33d4adf0102a2cad72d3/README.md) | 2023-10-27 | 公开分开的基础／对话／长文制品及区分助手输出和外部观测的对话格式；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 提案和环境观测分责](../../../../books/part-07-agent/78-tool-calling.md#从生成文本到环境转移)，不把运行时权限写回模型。 |
| [Masked Fine-tuning for Token Pruning v1](https://arxiv.org/html/2310.17177v1) | 2023-10-27 | 初始化时显式适应输入缺失，并分开验证基座质量与低保留率分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ImageNet 图像 token 剪枝，不改通用视觉语言压缩。 |
| [Joint Image and Noise Prediction v1](https://arxiv.org/html/2310.17167v1) | 2023-10-27 | 分离同时预测两项与更换噪声日程的效应，并保留低步数反退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定两套小图像生成对照，不改采样通则。 |
| [ACT-SQL v1](https://arxiv.org/html/2310.17342v1) | 2023-10-27 | 将示例推导移到离线并对照单次与分阶段请求成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只读基准和执行准确率，不是数据库授权或生产安全。 |
| [Compositionality Benchmark Concurrence v1](https://arxiv.org/html/2310.17514v1) | 2023-10-27 | 提供同名能力的并列排序和换词对照，不重复收可能先行 README 的定性主张；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 构念与生态噪声](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#benchmark-相关性应分解共同构念与生态噪声)。 |
| [ZipLM v2](https://arxiv.org/html/2302.04089v2) | 2023-10-27 | 重要修订：新增 GPT2 单请求延迟工作点及跨设备响应对照，不重复旧吞吐或剪枝机制；不重复评分 | 深入完成 | 仅报告：绑定 BERT/GPT2 及测量配置，不将结构大小视为统一速度。 |
| [Self-Evaluation Guided Beam Search v3](https://arxiv.org/html/2305.00633v3) | 2023-10-27 | 重要修订：新增可公开骨干的 token 成本与相反任务结果；不重复评分 | 深入完成 | 仅报告：有限搜索对照，不当作正确性证书。 |
| [POPE v3](https://arxiv.org/html/2305.10355v3) | 2023-10-27 | 重要修订：新增 LLaVA 跨措辞的 caption 对照与人工真值参照列；不重复评分 | 深入完成 | 仅报告：输入扰动检验限对象存在，不改成开放描述真值。 |
| [SEEDS v2](https://arxiv.org/html/2305.14267v2) | 2023-10-27 | 重要修订：新增等 NFE 的实际运行时间，区分求解次数和墙钟；不重复评分 | 深入完成 | 仅报告：单 V100、固定分辨率和 batch。 |
| [Pre-RMSNorm / Pre-CRMSNorm v2](https://arxiv.org/html/2305.14858v2) | 2023-10-27 | 重要修订：新增从头训练的闭环验证及有限精度说明；不重复评分 | 深入完成 | 仅报告：重参数化的证据范围，不把数学等价写成一般 checkpoint 迁移。 |
| [Coverage-based Example Selection v2](https://arxiv.org/html/2305.14907v2) | 2023-10-27 | 重要修订：新增非语义解析 IID 组，暴露集合覆盖的反侧；不重复评分 | 深入完成 | 仅报告：有限任务内的检索覆盖与相关性取舍。 |
| [Scaling Data-Constrained LMs v4](https://arxiv.org/html/2305.16264v4) | 2023-10-27 | 重要修订：同一批运行重拟合衰减形式，区分拟合改善和新训练实验；不重复评分 | 深入完成 | 仅报告：拟合修订不改预算规划所有条件。 |
| [Improving Multimodal Datasets with Image Captioning v2](https://arxiv.org/html/2307.10350v2) | 2023-10-27 | 重要修订：加入总体平均可能掩盖一侧退步的分组评测；不重复评分 | 深入完成 | 仅报告：固定数据人口的小范围反侧，非现实公平认证。 |
| [DDCoT v2](https://arxiv.org/html/2310.16436v2) | 2023-10-27 | 重要修订：更正两骨干辅助 rationale 表中与随机对照重复的数值；不重复评分 | 深入完成 | 仅报告：勘误和所测分组反退，非普遍推理机制。 |
| [Smoothed Gradient Clipping v1](https://arxiv.org/html/2310.16920v1#S3) | 2023-10-27 | #353：异构节点先裁剪相对本地估计的创新量，再聚合；分开只有一阶矩的定理和截断噪声实测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)现有去中心化重尾分支；本稿是强凸中央聚合反侧，不移植到深网或 gossip。 |
| [A Challenge in Reweighting Data v1](https://arxiv.org/html/2310.17386v1#S3) | 2023-10-27 | #373：缩短两层间等待并不一定更省，外层过快可能把本可用的样本权重压到近零；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 双层步速、权重支撑及欠收敛](../../../../books/part-04-training-system/27-data.md#data-mixture-可以随模型状态更新但-proposal-不能冒充最优配方)，独立写后通过。 |
| [Tackling Interference in A/B Tests v1](https://arxiv.org/html/2310.17496v1#S4) | 2023-10-27 | #377：随机分流仍可能经下一轮重训相互影响，比较分桶隔离与按曝光分布加权的取舍；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 随机分流与重训反馈干扰](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从可观测结果到可发布结论还需要识别与证明边界)，独立写后通过。 |
| [Convergence of JKO Flow v1](https://arxiv.org/pdf/2310.17582v1#page=17) | 2023-10-27 | #380：把每步一阶残差、正向分布接近和逆映射误差分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已有学得场与数值误差分责；本稿是有条件的 JKO 定理，不改生成部署原则。 |
| [Dynamic MDETR v2](https://arxiv.org/html/2209.13959v2#S4) | 2023-10-27 | #423：重要修订，补同解码路径的渐减采样与定点、FLOPs 与实测延迟比较；不重复评分 | 深入完成 | 仅报告：单卡、单视觉定位集的工作点，不把少取点签为单调加速。 |
| [A Video Is Worth 4096 Tokens v3](https://arxiv.org/html/2305.09758v3#S4) | 2023-10-27 | #497：重要修订，长视频外测补出了同一文本中介的任务与分类器差异；不重复评分 | 深入完成 | 仅报告：引用所测标签与 mAP，不将生成故事当原视频的无损载荷。 |
| [Dynosaur v2](https://arxiv.org/html/2305.14327v2#S3.T3) | 2023-10-27 | #513：重要修订，新增 LongForm 中同骨干不同指令数据的迁移测试；不重复评分 | 深入完成 | 仅报告：词面指标及数据来源/训练配方对照，不重复收 continual replay 或认定唯一机制。 |
| [Estimating LLM Capabilities v2](https://arxiv.org/html/2305.14802v2#S5.T1) | 2023-10-27 | #516：重要修订，加入温度校准基线及提示变动的离散程度，收窄昂贵元模型必要性；不重复评分 | 深入完成 | 仅报告：有限 ICL 数据集级 MAE，不适用于逐题放行或无标签能力认证。 |

## 4. 证据与知识整合

### [MCUFormer v1](https://arxiv.org/html/2310.16898v1)

New #14。[§3.2、§4.1–4.3 Tables 1/3](https://arxiv.org/html/2310.16898v1#S4.T3)：把大 patch embedding 分段累计，允许小 buffer 多次计算；算子集用 int8，安排重用的空间不是 Flash 文件大小。在 ImageNet 240×240 中心裁剪的 STM32F746，容量 320 kB，实报 MCUFormer 319 kB 工作内存、0.90 MB Flash、73.6% top-1；EMQ 308 kB／0.71 MB／68.2%，更低内存且不同结构。Table 1 固定两种搜索结果均为 218 kB 工作内存而 Flash 及准确率不同。分段太细会增加 forward 调用；不能把全部结果归给内存重用或 int8 单项，未复现，也没有通用服务延迟。早期固定项目 README 只含题名，不能代替这两表。

### [Zephyr v1](https://arxiv.org/html/2310.16944v1)

New #25。[10-26 13:38Z 固定模型卡](https://huggingface.co/HuggingFaceH4/zephyr-7b-beta/raw/8d4f1f77bafcd8660a9dc6e7f25bbe24527845d7/README.md)已有 Mistral 基座、UltraChat/UltraFeedback、DPO 配方和最终模型榜单，不计本日权重首发。[v1 §5 Table 3/Fig. 3](https://arxiv.org/html/2310.16944v1#S5.T3)增加实际配对：同 Mistral 7B 直接 dDPO 为 MT-Bench 4.76／AlpacaEval 30.76%，一轮 dSFT 为 6.64／85.65%，dSFT 后再 dDPO 为 7.00／86.07%；从同一 dSFT checkpoint 改用偏好最高答案作 SFT 为 6.19／78.54%。表中是一个后续 epoch 的口径，不能和旧卡最终 7.34／90.60% 混成一个数字。教师偏好、评审评分与真实用户安全不等价；更长 SFT 后延长 DPO 也可能反退。`TRAIN-DPO` 的 SFT 起点和离线偏好分责已有，不改书。

### [GEMM Micro-kernels with Exo v1](https://arxiv.org/html/2310.17408v1)

New #236。[§III-B/IV-A–C Figs. 13–18](https://arxiv.org/html/2310.17408v1#S4)把直接 5 秒的 8×12 测试（Kc=512）和含 packing 的 GEMM 拆开：生成核可为边缘尺寸专门出核，直接比较时 BLIS/NEON 通用路径仍处理边界；完整方阵 GEMM 的库 BLIS 有内核预取，胜过不带它的 ALG 版本。批量 1、ResNet50 v1.5 的 im2row 矩形维度中，ALG+Exo 在 20 个独立尺寸中 9 个最佳，带预取 BLIS 有 6 个最佳。不是完整模型执行图或服务基准，不从单核 GFLOPS 推生产吞吐、编译正确性或任意 CPU 收益；[CGO 正式程序](https://conf.researchr.org/details/cgo-2024/cgo-2024-main-conference/11/Tackling-the-Matrix-Multiplication-Micro-kernel-Generation-with-Exo)是后来的会议事件。

### [ChatGLM3 10-27 发布](https://github.com/zai-org/ChatGLM3/blob/40c6dc126e50311c86cc33d4adf0102a2cad72d3/README.md)

[清华 KEG 发布时间线](https://keg.cs.tsinghua.edu.cn/yuxiao/papers/slides-2023-chatglm-agent.pdf#page=3)标 10-27；当日 [固定 README 与格式文档](https://github.com/zai-org/ChatGLM3/blob/40c6dc126e50311c86cc33d4adf0102a2cad72d3/PROMPT.md)列 8K 的 Base／Chat 和单独 32K 对话权重，区分助手提议和外部观测。[公开 PR #13](https://github.com/zai-org/ChatGLM3/pull/13)于 10:19:30Z 开帖、12:53:55Z 合并，仅是演示交互，不是工具协议来源。HF 10-26 有上传时钟，不倒推公众权限；演示滑杆扩到 32768 不证明默认权重的有效长度。作者 LongBench 同名 32K 比较平均 41.5／50.2，不隔离数据、训练和模型变化，也不保证输入预算内每项能力。这里只用角色/观测分责；可信执行、权限、数据处理与安全隔离仍由 Ch78 的运行时合同验收。

### [Masked Fine-tuning for Token Pruning v1](https://arxiv.org/html/2310.17177v1)

#135 [§III、§IV Tables VI/VIII](https://arxiv.org/html/2310.17177v1#S4.T6)用缺 patch 的输入预测类别，从完整图像教师取 soft 监督（不是 MAE 重建像素），再让动态剪枝模型用该初始化。ImageNet 固定 Dynamic ViT/0.3，训练 mask 0→0.75 时是 64.1→66.4，但未剪的基座 83.3→81.5；混合 mask 配置分别是 66.1 与 83.4。另表在同 0.7 设置中 soft 83.0、无蒸馏 82.4，说明不能把整个收益单归 mask。训练额外教师和调节成本存在；作者 FLOPs 不代实测部署延迟。

### [Joint Image and Noise Prediction v1](https://arxiv.org/html/2310.17167v1)

#128 [v1 §5.1/Table 2](https://arxiv.org/pdf/2310.17167v1#page=14)在 DDIM 对照中拆分改动。CIFAR-10 10 步，DDIM／只加图像和噪声联合预测为 FID 18.67／15.03；完整方案 9.50 同时改变其它条件，不作单因归属。CelebA 10 步完整方案 22.70，反比原 DDIM 的 16.92 差，16 步就已经领先（8.80 对 15.68），20 步为 11.00 对 13.38。相同步数不证明等墙钟或等算力；限受测小图数据和模型。

### [ACT-SQL v1](https://arxiv.org/html/2310.17342v1)

#205 [§3、§4 Table 2](https://arxiv.org/html/2310.17342v1#S4.T2)把训练样例的 schema 对齐解释预先制备，评测时单次生成 SQL。Spider dev 上同为 GPT-4 时，ACT-SQL 一次 API 的执行准确率 82.9，DIN-SQL 四次 82.8；这不是相同 prompt、token 数、调用计费或选择预算下的纯算法效果。GPT-3.5-turbo 条件为 80.4，不能和 GPT-4 合并。只采用离线/运行分责与冻结读基准证据；未在真实数据库执行，不由评测作权限、数据安全或成本保证。

### [Compositionality Benchmark Concurrence v1](https://arxiv.org/html/2310.17514v1)

#281 [§§3.5、4.4–4.5 Tables 4–5](https://arxiv.org/html/2310.17514v1#S4.T4)以六种建模方法、四个数据集、18 个组合切分比较 Kendall τ。都做长度外推时 COGS/GeoQuery 为 0.54、COGS/SCAN 0.01、GeoQuery/SCAN -0.09；GeoQuery 的同划分换词对照 Std 对替换是 0.69／0.54，SCAN TurnLeft 对替换是 0.29／0.23。训练 seed 会影响自身一致度；不能从低相关反推出每个 benchmark 无效或一般 LLM 不能组合。早期固定仓只含定性结论，这里只收论文量化反侧；Ch66 已明示模型族与生态混杂造成相关/分歧。

### [ZipLM v2](https://arxiv.org/html/2302.04089v2)

#452 [v1 Table 1](https://arxiv.org/html/2302.04089v1#S4.T1)已有按设备计时的剪枝，以及 GPT2 WikiText-103 吞吐约 2.1×、26.5M decoder、PPL 41.5。[v2 Tables 1/3、App. F Table 8](https://arxiv.org/html/2302.04089v2#A6.T8)新增的时延档约 2.0×、39.2M／41.2，不把两种速度倍率交叉比较。BERT-base SQuAD 的目标 8×、实测 8.25×；同 FFN 宽度 302 在两张卡的相对结果不同（V100 6.9×、A100 3.1×，相对于各自宽 3072）。不以跨设备倍率申报会话时延。

### [Self-Evaluation Guided Beam Search v3](https://arxiv.org/html/2305.00633v3)

#489 [v2](https://arxiv.org/html/2305.00633v2)已把自评加入多步搜索。v3 新 [§3.3 Table 3](https://arxiv.org/html/2305.00633v3#S3.T3)用 Llama-2 13B 在多链下对 token 成本和准确率一起测：GSM8K PAL 基线 13.9k／41.8、作者搜索 12.6k／46.1；StrategyQA CoT 2.7k／71.0 对 2.6k／70.6，CommonsenseQA 同 1.2k 而 74.4→74.0。不同任务用不同提示协议，token 数不代完整运行开销或正确性，不能从算术增益直接推广到常识。

### [POPE v3](https://arxiv.org/html/2305.10355v3)

#498 [v2 Tables 5–6](https://arxiv.org/html/2305.10355v2#S4.T5)已有 InstructBLIP 提示变化、自动分割器参考和 LLaVA 接近全答 Yes 的响应分布。[v3 Tables 4–5](https://arxiv.org/html/2305.10355v3#S5.T4)新增 LLaVA 四种问法的 POPE F1 66.67–68.65，与四种描述提示的 CHAIR_I 10.50–18.80 并列，以及 Table 5 的人工真值参照列。两任务输出和分母不同，不直接比较绝对波动或当作通用开放描述质量；要保存提示、参考、正负类及实际响应分布。

### [SEEDS v2](https://arxiv.org/html/2305.14267v2)

#512 [v1](https://arxiv.org/html/2305.14267v1#A5.T6)已有随机求解器和 FID、硬件清单；v2 增 [Appendix F Table 11](https://arxiv.org/html/2305.14267v2#A6.T11)实际每 batch 耗时。在单 V100，batch=128、CIFAR-10 32×32 连续训练模型的 21 NFE，SEEDS 4.867s、DPM-Solver 4.871s、EDM 4.891s；51 NFE 时 SEEDS 11.817s 反慢于 EDM 的 11.592s。把 NFE、相等质量时的步数与吞吐分开，不从一档毫秒差推出显著或生产普遍提速。

### [Pre-RMSNorm / Pre-CRMSNorm v2](https://arxiv.org/html/2305.14858v2)

#517 [v1](https://arxiv.org/html/2305.14858v1#S4.F5)已有 GPT-3 推理规模曲线和专用重参数化映射，不把图 5 重列当新。v2 新 [Appendix D.2–D.4 Figs. 6–7](https://arxiv.org/html/2305.14858v2#A4.F7)对 ViT-S/16 和 GPT-2 Small 做从头训练的损失/准确率回读，并讨论浮点归约差异；相近曲线不等逐步 bitwise 一致，等价也依赖权重和残差路径一同转换，不是把标准 LayerNorm 直接换成现成 LLaMA RMSNorm。v2 未证明旧 optimizer state 的无损通用迁移。

### [Coverage-based Example Selection v2](https://arxiv.org/html/2305.14907v2)

#518 [v1](https://arxiv.org/html/2305.14907v1#A4.T9)已有语义解析的 BSR/Set-BSR 与组合切分。[v2 主表 3](https://arxiv.org/html/2305.14907v2#S7.T3)与[附录表 12](https://arxiv.org/html/2305.14907v2#A6.T12)在 GPT-Neo-2.7B 8-shot 的 MNLI 和 SST2 的 Set-BSR 格冲突，不选一张覆盖另一张。保留两表一致的 PAWS 75.0→74.9；Codex 8-shot 的 [附录表 13](https://arxiv.org/html/2305.14907v2#A6.T13)验证 GSM8K 68.1→67.4、DROP 68.1→66.4。不同模型拆开，EPR/CEIL 的部分 50-shot 表值不作等预算证据。不由有限 IID 反例支持集合覆盖总是更差。

### [Scaling Data-Constrained LMs v4](https://arxiv.org/html/2305.16264v4)

#527 [v3](https://arxiv.org/html/2305.16264v3)已有重复 token 与参数的价值衰减。v4 新 [Appendix A.1 Table 1](https://arxiv.org/html/2305.16264v4#A1.T1)在同一 182 个样本再比较：不衰减的拟合 R² 0.1430，仅 D 衰减 0.7395，Eq.14 两项都衰减 0.7810，Eq.10 与 Eq.18 为 0.8062／0.8061。没有新的训练运行或窗外验证；拟合误差不证明新曲线足以替当前数据配比或训练预算。

### [Improving Multimodal Datasets with Image Captioning v2](https://arxiv.org/html/2307.10350v2)

#572 [v1](https://arxiv.org/html/2307.10350v1)已有图文重标和检索提升；v2 新 [App H Table 6](https://arxiv.org/html/2307.10350v2#A8.T6)同一 FairFace 分组比较原始 top30% 与 BLIP2 top30%。例如 East Asian 分组总体 69.1→71.2，但男性 81.3→64.0、女性 56.8→78.4；不能用整体数遮掉反侧。数据筛选与标题来源同时改变，标签分组是作者协议，不是跨人口公平、归因或上线保证。

### [DDCoT v2](https://arxiv.org/html/2310.16436v2)

#651 [v1 Table 9](https://arxiv.org/html/2310.16436v1#A1.T9)四行都重复随机参照 39.83。v2 [App Table 9](https://arxiv.org/html/2310.16436v2#A1.T9)把 Flamingo 的原始／加 rationale 均值更正为 27.87／39.01，MiniGPT-4 为 44.71／55.67；Flamingo 的 SOC 却为 52.41→48.93。主表 Table 1 的核心 Ours 87.34 未变。只纠正对扩展骨干的读法，不以 v1 伪对照或 v2 单表授因果，未核更正的重跑日志。

### [Smoothed Gradient Clipping v1](https://arxiv.org/html/2310.16920v1#S3)

#353 §3 Eqs.8–11 的裁剪输入是本轮随机梯度与该节点旧估计的差，不是直接截断本地梯度；中央更新平均的是各节点的新估计。Theorem 1 限局部目标强凸光滑、噪声分量对称、有界一阶绝对矩及给定序列条件；所得 MSE 收敛指数在 0 与 0.4 之间，不是固定 0.4 或任意重尾均成立。§5 Fig.2 比三法的 100 次运行，但噪声截在 [-20,20] 后各阶矩均有限，图量尺是 log 参数距离，不实证无二阶矩下的 MSE 率。本地向量、逐步聚合、裁剪/步长选参与恢复都要付费；不外推到 Ch36 的 gossip 或代替实际通信、深网质量验证。

### [A Challenge in Reweighting Data v1](https://arxiv.org/html/2310.17386v1#S3)

#373 §3.2 Prop.8 与 §3.3 先区分冻结内态的权重动力学和两者共同更新：低秩条件下若收敛，可偏向过稀固定点，不证明所有轨迹收敛；源文也见振荡。§4 Figs.5–6 在 8,000 个样本、仅 800 个标签干净的强凸线性 MNIST 问题上，外层过慢在固定步数未学好，过快时权重熵收缩、验证准确率下降；终态熵约零也不等整个历史只学一例。要同时保存内外步速、训练轨迹中的权重支撑与独立验证表现；HVP、调参与较慢内外跟踪都计费。不迁移示例比率到 LLM。Ch27 协调只限这条失败诊断。

### [Tackling Interference in A/B Tests v1](https://arxiv.org/html/2310.17496v1#S4)

#377 §§3–4 处理的是先随机分流、后由分流产生不同曝光分布、再用反馈训练下一版的干扰；不是单纯校准当前读到的指标。作者估计由曝光特征预测组别的概率，在两组训练中分别归一化，拟合复用两组日志；依赖观测特征足以隔离结果与分配/模型状态，精确权重的最小二阶矩不等估计权重后所有指标方差最小。§5 Table 3 的 20% treatment 推荐模拟中，停留时长 bias/STD：加权 −0.008/0.014、分开训练 0.021/0.052、直接合池 −0.056/0.012；合池标准差更小却偏差更大。先保曝光、版本、日志去向与重训时钟；权重估计、两模型重训和独立检验都计费。无真实服务试验，特征支持不全时保分桶、冻结模型或独立实验，不将模拟当发布证明。

### [Convergence of JKO Flow v1](https://arxiv.org/pdf/2310.17582v1#page=17)

#380 §4 Thm.4.3、§5 Cor.5.2–5.5：在目标势与参数受限、逐步运输满足一阶残差界、前向映射和逆向满足相应条件时，`O(log(1/ε))` 个 JKO 层的精确逆向给出 KL `O(ε²)` 与 TV `O(ε)`。有限二阶矩但无密度的原分布须先扩散平滑，KL/TV 对平滑分布，原分布只由 Wasserstein 距离连接；数值反演误差另给与精确反演间的 `W₂` 约束。不把层数当训练步/墙钟，或把学习及反演残差视为免费已知；不据此决定更换自然图像 sampler。

### [Dynamic MDETR v2](https://arxiv.org/html/2209.13959v2#S4)

#423 [v1](https://arxiv.org/html/2209.13959v1)已有 2D 取点、文本引导解码及 2.23 GFLOPs/69.20。v2 Tables V/VII 新增逐层减少点数的反侧和单 Titan Xp 的延迟：RefCOCOg-umd val 上默认 36–36–36 为 2.23/14 ms/69.20，逐层减至 128–64–36 为 2.38/15 ms/69.38，36–16–9 则 2.16/67.99（该表无延迟）。相同文本引导分支无采样为 4.10/21 ms/69.12；不把渐减排程一概称更快，不补 batch/精度/并发（Not Disclosed）。IEEE 10-27 收录同家族，不另计。

### [A Video Is Worth 4096 Tokens v3](https://arxiv.org/html/2305.09758v3#S4)

#497 [v2](https://arxiv.org/html/2305.09758v2)已有视觉/声音转文本、故事生成与模态消融。v3 §4 才把该中介用于 LVU 与 HVU；只引用 HVU 验证集 mAP 的具名列：同 GPT-3.5 生成故事，Flan-T5-XXL 与 GPT-3.5 分类在 Event 为 38.42/40.79，外部 HATNet-Multitask 为 39.8。不能由整体均值说所有类都胜，也不把摘录的外部基线视为配平视频、描述长度与费用。关键帧编码、OCR、转录、故事生成和分类均有成本，证据不证明文本回读可恢复漏掉的原始运动或事件。

### [Dynosaur v2](https://arxiv.org/html/2305.14327v2#S3.T3)

#513 [v1](https://arxiv.org/html/2305.14327v1)已有数据构造、Super-NI 和 replay。v2 §3.1/Table 3 的 LongForm 外测中，T5-3B 用 Dynosaur 与 Flan 两支的 METEOR 为 9.5/6.7，同 LLaMA-7B 为 19.0/11.5；与带原论文上标的 11B 结果不是同骨干。只说受测训练数据与长文本参考匹配有差异，不由 METEOR 认证指令、事实或实际任务；数据组成、去重、制备、微调及更多目标域评价都要付费，不归为某一个 replay 策略。

### [Estimating LLM Capabilities v2](https://arxiv.org/html/2305.14802v2#S5.T1)

#516 [v1 §5.4/Fig.3](https://arxiv.org/html/2305.14802v1#S5.SS4)已报 OPT-13B/MCQA 的无标签样本量 200→1,000 时 MAE 3.92→2.56，不算新增。v2 Table 1 新补温度缩放和提示变动的 SD；OPT-13B/MCQA 的 XGBoost MAE/SD 为 2.54/1.16，温度缩放 2.72/1.03，温度缩放在另一个切片 LLaMA-13B/MMLU 为 14.06/1.53（AvgConf 为 5.10/0.86）。不以近分认证等效，不以旧校准图推荐复杂估计器必需；标注过的源任务、目标无标签推理、提示及校准都要付费，不把数据集准确率预测当逐题真值或免标注上线。

## 5. 缺口与下一步

- 已排除重复证据，不更改原候选登记日：[MathVista v2](https://arxiv.org/html/2310.02255v2)原登记为 `2023-10-27`。原 §4 所据表、诊断和协议已见[作者站的固定 PDF 及窗前公开事件](../_sources/daily-20231028/CALIBRATION.md#122-早稿差额与-489518614-修订)，同期 arXiv Replacement 不作为新贡献，也不改其他日报；只在另得当窗可定日的实质增量时重开。#122 Deja Vu 的两 40 页确版由独立复核对照，不重收旧会议材料。
- **本窗终态保留项，不用于正面证据、Books 或无遗漏断言。** #371 的 10-14 公共同题 note 缺当时附稿，#565 需确定早期 CoRL 附稿是否已含 GPT-4 ARC 行；只以带可核公开钟的确版旧附件或当窗新增载荷重开，不把当前附件、论文名或投稿时钟当早期载荷。其他具名 OpenReview 差额、机构旧目录与目标分类原榜的[重开条件](../_sources/daily-20231028/AUTHOR-RESUME.md#机构与旧附件停点)同样按具体来源隔离。

## 6. 复核

复核者：主对话首批准入与后八项（非对应实稿作者）；Heisenberg 原批实稿；Boyle 两处 Books 写后

[分批独立回执](../_sources/daily-20231028/CALIBRATION.md)覆盖 25 个最终候选的原窗身份、必要证据、Books 处置及高信号排除。#14/#25/#236 的首批判断保留，#128 修正 16 步反转，#452/#498 拆新旧证据，#518 仅用一致表格，#614 的原候选日期保留但不重收先行公开。续批实核原榜位置、父子版差和机构检查边界，没有把 659 条正文逐项当必读。Ch27 和 Ch66 的[独立写后](../_sources/daily-20231028/CALIBRATION.md#独立-books-post373--377)核过实际段和衔接；Ch66 补明只匹配曝光不保证恢复反馈联合分布。外部缺档按 §5 留定点重开条件。

结论：通过
