# Daily Research — 2023-06-01

**规范：** V3
**窗口：** 2023-05-31 ～ 2023-05-31
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-12T11:09:46+08:00

## 1. 结论

已恢复 5 月 31 日的 arXiv 公告。独立复核已覆盖 19 个首次公开家族和 6 项重要修订，6 项 Books 写入已过写后复核。后批新证据包括量化敏感性对预训练配方的依赖、文本扩散的训练和采样预算，以及工具调用和可靠性评价的代理边界。修订补查还纠正了模型自知评价的指标名称，并核出隐私审计的实际访问边界。DIDACT 与 PRM800K 首份可核正文移交下一窗。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 实取 1,459 条，检查 05-27～06-04 日期字段；05–06 月的 9 条统一为 PDT 午夜。定点恢复过程监督原稿与原站回放，两份可核正文在北京 06-01 | 已检查 | 本检查限上述日切片和具名原件；更早同内容原件尚未见 |
| SRC-ANTHROPIC | 实取 [Research](https://www.anthropic.com/research) 和 [News](https://www.anthropic.com/news)，[05-27 旧研究列表](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)已取到，最近具名解释研究 [Circuits Updates](https://www.anthropic.com/research/circuits-updates-may-2023)为 05-24 | 未完成 | 核另一侧同期目录，05-27 前的列表不能覆盖 05-31 |
| SRC-GOOGLE-AI | [Research 5 月博客档](https://research.google/blog/2023/05/)的 DIDACT 归北京 06-01；[DeepMind 新闻第 11 页](https://deepmind.google/blog/page/11/)跨过本窗。PaLI-X 和 Gboard 与 arXiv 去重。已恢复历史出版索引壳，见[入口记录](../_sources/daily-20230601/DISCOVERY.md#机构历史入口) | 未完成 | 当期 Google Publications 索引所需 JSON 在原站及归档重放均为 404；补查可定位的同期论文索引 |
| SRC-META-AI | 实取 [Research](https://ai.meta.com/research/) 首页及 [06-02 FAIR 研究入口回放](https://web.archive.org/web/20230602181045id_/https://ai.facebook.com/research/) | 未完成 | 回放是机构入口，仍需同期带日期的结果页或具名原件 |
| SRC-QWEN | 实取 [Qwen Blog](https://qwenlm.github.io/)和[近窗通义产品页](https://web.archive.org/web/20230601002105id_/https://tongyi.aliyun.com/)；[阿里 FY2023 说明](https://data.alibabagroup.com/ecms-files/1508695866/50b1971e-51f6-47ca-b85e-7fce03620298/EN%20March%202023%20Q%20-%20Alibaba%20Earnings%20Call.pdf#page=15)证实 4 月已有同系列发布 | 未完成 | 近窗只取到页面壳，待核详情及技术发布 |
| SRC-DEEPSEEK | 实取 [官网](https://www.deepseek.com/)，定点核 [DeepSeek-Coder 发布仓](https://github.com/deepseek-ai/DeepSeek-Coder) | 未完成 | 补项目成立或历史发布边界的原件 |
| SRC-MOONSHOT | 实取 [Kimi Platform Blog](https://platform.kimi.com/blog)，查看[产品变更说明](https://platform.kimi.com/blog/posts/changelog) | 未完成 | 补 2023-05 历史发布和目录边界 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)“全部”列表已从官方动态接口取完中文 16/16，最早仅到 2026-02-03。[2022 年报公开研发说明](https://static.www.tencent.com/uploads/2023/04/06/2efdae398c746523320cbb7660e5fafa.pdf#page=53)早于 [09-07 对客发布](https://www.tencent.com/tencent-unveils-hunyuan-its-proprietary-large-foundation-model-on-tencent-cloud/) | 未完成 | 当前列表无历史项目；继续查具日期的 2023 机构原件 |
| SRC-ZAI | 实取 [Research](https://www.zhipuai.cn/zh/research)，查看 [ChatGLM-6B 原仓](https://github.com/zai-org/ChatGLM-6B) | 未完成 | 定点核 05-31 邻近日原仓更新和历史目录 |
| SRC-BYTEDANCE-SEED | [2023 目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 英文 11/12，按 token 0→10 到末页仍是相同 11 项。中文两页无实体但总量为 12；博客接口为 0。相邻可见项是 05-25 Efficient Neural Music Generation、06-13 PolyVoice | 未完成 | 需从同期原件恢复遗漏身份；可见目录不足以界定完整覆盖 |
| SRC-BAIDU-ERNIE | 实取 [技术博客](https://ernie.baidu.com/blog/zh/)；[百度二季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results)将 ERNIE 3.5 标为 5 月发布，[06-26 技术演讲](https://cloud.baidu.com/news/news_a0af97bc-e5c3-4503-907e-a73b3e26a4eb)为另一公开事件 | 未完成 | 05-31 归属须有当时具日原件；核早期原仓 |
| SRC-XIAOMI-MIMO | [MiMo 发布仓](https://github.com/XiaomiMiMo/MiMo)和[小米一季度披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将该模型线的公开起点放在 2025 年 | 不适用 | 此判断限 MiMo 来源 |
| SRC-MINIMAX | 实取 [官网 Blog](https://www.minimax.io/blog)，核 [abab 备案线索](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=356) | 未完成 | 补同期有日期的技术发布材料 |
| SRC-ARXIV | [官方 CS 日榜原响应回放](https://web.archive.org/web/20230531010324id_/https://arxiv.org/list/cs/new)明记 05-31，单页 868 条（New 518、Cross 68、Replace 282）。已与靠近窗尾的回放逐段比对条目 ID | 未完成 | [主题筛选与修订续点](../_sources/daily-20230601/DISCOVERY.md#待续) |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ReWOO](https://arxiv.org/html/2305.18323v1) | 2023-05-31 | 计划写出待填的证据引用，执行器依次解析依赖，最后统一消费观测。2 + 2 + 3 = 7 | 深入完成 | 整合 `AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#replanning-的触发条件) |
| [Tuning Models of Code with Compiler-Generated Reinforcement Learning Feedback](https://arxiv.org/pdf/2305.18341v1) | 2023-05-31 | 用诊断位置近似限制反馈所及的生成轨迹，并以参考程序相似度约束分布。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定独立 Java 程序和编译条件 |
| [SlimFit](https://arxiv.org/html/2305.18513v1) | 2023-05-31 | 冻结计划与剩余激活的压缩、调度联合决定微调峰值。2 + 2 + 2 = 6 | 标准完成 | 仅报告：BERT/ViT 的配置展示工程取舍 |
| [PaLI-X](https://arxiv.org/html/2305.18565v1) | 2023-05-31 | OCR 与图像分类的协同预训练增强视觉编码所保留的细粒度信息。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部视觉问答消融按原评测范围保留 |
| [Diff-Instruct](https://arxiv.org/html/2305.18455v1) | 2023-05-31 | 共同加噪后比较教师与学生的边缘分布，以学生自产样本估计其 score 并蒸馏。2 + 2 + 3 = 7 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收) |
| [Federated Learning of Gboard Language Models with Differential Privacy](https://arxiv.org/html/2305.18465v1) | 2023-05-31 | 将设备参与上限和轮距落到实际出勤及会计，暴露规模、吞吐和隐私的依赖。2 + 2 + 3 = 7 | 深入完成 | 整合 `PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#differential-privacy-先定义被保护对象再选择机制) |
| [Test-Time Training on Nearest Neighbors](https://arxiv.org/pdf/2305.18466v1) | 2023-05-31 | 检索结果用作本次参数更新的样本，下一实例开始前还原模型状态。2 + 2 + 3 = 7 | 深入完成 | 整合 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#外部知识放在哪里是-workload-dependent-branch) |
| [Contextualized World Models](https://arxiv.org/html/2305.18499v1) | 2023-05-31 | 无动作视频的上下文与动态走不同解码路径，迁移时再接入下游动作。2 + 2 + 3 = 7 | 深入完成 | 整合 `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition) |
| [Grammar Prompting](https://arxiv.org/html/2305.19234v1) | 2023-05-31 | 先预测任务使用的子语法，再生成程序，约束执行与子语法选择单独比较。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留指定 DSL 及 API 协议下的结果 |
| [Intriguing Properties of Quantization at Scale](https://arxiv.org/html/2305.19268v1) | 2023-05-31 | 量化方式固定后，未量化得分接近的模型仍可因预训练配方不同而产生不同退化。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#量化前可以训练-gauge而不改写原-objective) |
| [Likelihood-Based Diffusion Language Models](https://arxiv.org/html/2305.18619v1) | 2023-05-31 | 在可学词向量上做连续扩散，用变分界和末端词表解码比较文本似然，训练与采样预算随之分开。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验) |
| [GPT4Tools](https://arxiv.org/html/2305.18752v1) | 2023-05-31 | 用合成指令训练工具选择及参数生成，保留按工具划分的泛化对照和指标代理边界。2 + 2 + 2 = 6 | 标准完成 | 仅报告：工具选择、参数匹配与实际执行分别验收 |
| [Emergent Modularity in Pre-trained Transformers](https://arxiv.org/html/2305.18390v1) | 2023-05-31 | 对已训练的稠密层划分功能组，实证检验组级行为及其随 checkpoint 的稳定性。2 + 1 + 3 = 6 | 标准完成 | 仅报告：保留表征观察及与原生路由的比较边界 |
| [Efficient Storage of Fine-Tuned Models via Low-Rank Approximation of Weight Residuals](https://arxiv.org/html/2305.18425v1) | 2023-05-31 | 先全量微调再压缩权重增量，成本从训练时的低秩约束转到产物压缩和恢复。2 + 2 + 3 = 7 | 深入完成 | 整合 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#merge-与动态-adapter-是两种资产策略) |
| [CrypTransformer](https://arxiv.org/html/2305.18396v1) | 2023-05-31 | 用隐私计算的非线性开销反向决定模型算子，在同一后端核通信和质量。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测两方协议、连接和模型的设计对照 |
| [Baselines for Identifying Watermarked Large Language Models](https://arxiv.org/html/2305.18456v1) | 2023-05-31 | 评价模型级水印存在性时，分别声明可见输出、置信度和非水印版本变化。2 + 2 + 2 = 6 | 深入完成 | 仅报告：按单一水印机制和原观测权限限定 |
| [Membership Inference Attacks against Language Models via Neighbourhood Comparison](https://arxiv.org/html/2305.18462v1) | 2023-05-31 | 将参考分布匹配与低误报评价显式纳入语言模型隐私审计。2 + 2 + 2 = 6 | 深入完成 | 仅报告：低误报结果与 DP 对照限指定模型和人群 |
| [RobTest](https://arxiv.org/html/2305.18503v1) | 2023-05-31 | 在共享测试构造下按能力比较，并分开样本有效性、平均表现和最差表现。2 + 2 + 2 = 6 | 深入完成 | 仅报告：分类器和受测扰动制度下的稳健性 |
| [MiniSUPERB](https://arxiv.org/pdf/2305.19011v1) | 2023-05-31 | 用预先计算的表征和任务子集加快比较，并同全榜验证模型排名保留程度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部任务的排名近似和额外表征存储 |
| [UniDiffuser v2](https://arxiv.org/html/2303.06555v2) | 2023-05-31 | 重要修订，新增跨范式效率对照和条件；不重复评分 | 深入完成 | 仅报告：不同任务范围且训练硬件有差异，保留局部成本对照 |
| [NaturalSpeech 2 v3](https://arxiv.org/html/2304.09116v3) | 2023-05-31 | 重要修订，新增语音转换、增强分支和 TTS 消融；不重复评分 | 深入完成 | 仅报告：新增任务限演示，量化仍限 TTS |
| [Few-shot Fine-tuning vs. In-context Learning v2](https://arxiv.org/html/2305.16938v2) | 2023-05-31 | 重要修订，正文将 Pythia 微调 checkpoint 的选择条件从域外改为域内，两种结果已在 v1；不重复评分 | 深入完成 | 仅报告：记录原有证据的正文口径调整 |
| [Do Large Language Models Know What They Don't Know? v2](https://arxiv.org/html/2305.18153v2) | 2023-05-31 | 重要修订，纠正正文中 GPT-4 结果的指标名称；不重复评分 | 深入完成 | 仅报告：本次增量限图 3 对应说明 |
| [Are Diffusion Models Vulnerable to Membership Inference Attacks? v2](https://arxiv.org/html/2302.01316v2) | 2023-05-31 | 重要修订，增加扩散模型审计对照，明确实际 API 访问限制；不重复评分 | 深入完成 | 仅报告：保留评估权限和防御测量的边界 |
| [Are You Copying My Model? v2](https://arxiv.org/html/2305.10036v2) | 2023-05-31 | 重要修订，纠正水印检验统计量的范围；不重复评分 | 深入完成 | 仅报告：范围影响解释，报告的实验数值未改 |

## 4. 证据与知识整合

### [ReWOO](https://arxiv.org/html/2305.18323v1)

[05-29 作者 GitHub 原响应](https://web.archive.org/web/20230529054706id_/https://github.com/billxbf/ReWOO)已公布实现和摘要。05-31 是本次查到的首份论文正文，本窗采用的是正文提供的实验与局限。v1 §2 的 Planner 写出结果引用，Worker 按依赖代入回执，Solver 汇总。表 2 的 1,000 道 HotpotQA 用 gpt-3.5-turbo、相同两个工具和同为六个提示示例。ReAct → ReWOO 的平均 token 为 9,795.1 → 1,986.2，Accuracy 为 40.8 → 42.4（+1.6 个百分点），Exact Match 为 32.2 → 30.4。调用时延、硬件、精度及并发在该对照中未披露。§4 用 ALFWorld 的未知物体位置说明，新观测改变可选动作时，预先枚举路径会触及边界。Ch79 据此补入依赖预排与事件触发重规划之间的条件。

### [Tuning Models of Code with Compiler-Generated Reinforcement Learning Feedback](https://arxiv.org/pdf/2305.18341v1)

v1 §3 用编译诊断近似定位受罚部分，判别器读生成和参考程序。§4–5 在 CodeGen/CodeT5 的 Java MBJP 和 MathQA 分别看编译、运行和测试通过。Fig. 6–8 中固定和联合训练判别器的差距随任务变化。训练程序无自定义依赖，静态分析耗时，编译通过后的语义正确性仍依赖执行测试。当前证据作为编译诊断进入训练的局部实现保留。

### [SlimFit](https://arxiv.org/html/2305.18513v1)

v1 §4–6 按更新幅度安排动态冻结，仍传递输入梯度，部分激活要继续保留或压缩。§7 表 3 的 SQuAD 2.0、BERT、batch 128 中，报告总显存从基线两张 V100 32 GB 上的 58.5 GB 降至 19.1 GB，指标均为 74.0。§9 表 5 的 CoLA 耗时从 251 秒变为 281 秒。显存收益和运行时间分别验收，证据限所列 BERT/ViT 设置。

### [PaLI-X](https://arxiv.org/html/2305.18565v1)

v1 §3.3 先冻结视觉编码器，在 224×224 训练，然后收窄目标并逐级提高输入分辨率。附录 B.8 表 22 的 mT5-base + ViT-22B OCR 对照中，在两侧均无 task indicator 的验证集上，ST-VQA 42.6 → 47.0，TextVQA 36.1 → 38.9。这里采用 224×224 预训练和 448×448 微调。局部消融可定位该配方的 OCR 条件，55B 主模型的整套收益仍需专门控制。

### [Diff-Instruct](https://arxiv.org/html/2305.18455v1)

v1 §3 的算法 1 交替拟合学生加噪分布的 score，并根据它和冻结教师 score 的差异更新可微生成器。两侧经同一扩散后比较各噪声时刻的边缘 KL。§4 在 CIFAR-10 的无条件 FID 仍逊于使用真实数据的 consistency distillation；表 4 的 GAN/ADA 分支 FID 改善，IS 轻微退步。Ch24 原先已有两个 score 的分工，本次补入共同加噪和积分目标的原因，以及辅助估计、最终质量和使用可用训练数据的边界。

### [Federated Learning of Gboard Language Models with Differential Privacy](https://arxiv.org/html/2305.18465v1)

v1 §2.2 图 4 和附录 A 将客户端冷却时间映射为实际观察到的最小轮距，并限制设备参与总次数。地区可用设备和达到报告目标的速度改变实际轮距，所以配置的计时器不能直接充当隐私会计量。§3 表 1 的设备级 zCDP 和线上效用绑定对应语言、基线与配置，SecAgg 只用于两项。保证覆盖遵守参与约束的客户端和单次训练，超参调试另计。Ch72 原先已解释记录和用户邻接，本次补入设备参与调度怎样进入这一会计条件。

### [Test-Time Training on Nearest Neighbors](https://arxiv.org/pdf/2305.18466v1)

v1 §3 对每个测试实例用近邻文本临时更新基座，评价后复位。原方案需要检索、梯度计算与状态隔离。§4.1 和附录用测试序列前半检索、后半评价，以减少目标信息进入检索；作者报告相对各自基线的 bits-per-byte 由未分割协议约 82% 变为拆分约 83%。§4.2 中动态评价在部分任务更好。Ch76 已有上下文、预计算 KV 和逐文权重，本次补入临时在线更新、恢复与可见性对照，效果停在似然评估。

### [Contextualized World Models](https://arxiv.org/html/2305.18499v1)

v1 §4 图 2–3 将参考帧的上下文提供给重建解码器，变化部分留给 dynamics。下游迁移加入动作标签，直接证据来自仿真控制。§5.2 图 5 比较预训练、拼接替代 cross-attention 和双奖励预测变化。Meta-world 六项中五项样本效率优于 vanilla 对照，dial-turn 两路均未解，SSv2 小子集已有接近全量的表现。Ch25 原先已有无动作视频与动作条件的阶段交接，本次补入解码侧参考帧旁路，以及迁移效果的实证边界。

### [Grammar Prompting](https://arxiv.org/html/2305.19234v1)

v1 §3 区分模型选择最小 BNF 子语法、用 Earley 限制生成与程序语义检查。§4.1 表 1 的 Codex GeoQuery 32-shot 执行为 81.5（普通提示）、87.5（语法提示）、88.9（施加约束）、96.1（真值子语法）。附录 A.1 表 7 的受限生成在作者 API 协议下增加成本；合法程序依旧可能使用不合需求的函数。结果限语义解析和该对照，保留于日报。

### [Intriguing Properties of Quantization at Scale](https://arxiv.org/html/2305.19268v1)

v1 §3–4、图 2–3 和附录表 4–5 将从头训练的配方变化与固定量化方式配对。6B、无梯度裁剪的表 5 中，weight decay 为 0.1 与 0.001 的实验在作者 W8A8 协议下分别退化 0.09% 和 1.36%。Dropout、裁剪和训练数值格式也影响结果。52B 用选出的联合配方训练，附录表 4 八项任务的平均为 FP16 77.31、W8A8 77.39、W4 73.72。引言与 §4 对 52B W8A8 的差额表述不一致，采用上述表格单元定位原指标，且 52B 未对各超参做全因子对照。训练和评测分别使用 TPU v4 与 A100，质量表不能推出运行加速。Ch28 已将预训练中的分布形成、只更换量化表示和实际低位执行分别验收，本次作为该界面的早期配方证据保留。

### [Likelihood-Based Diffusion Language Models](https://arxiv.org/html/2305.18619v1)

v1 §2–5 在学习出的词向量上施加高斯噪声，以变分下界和末端离散词表解码闭合文本似然，学习噪声日程以降低估计噪声。§6.1 表 2 使用作者重跑的滑窗与可逆反词元化流程，1B Plaid 在六个集合的报告值均优于 GPT-2 124M，但均落后于 GPT-2 345M。§5.2 的约 64 倍是等损失拟合下排除 embedding 和 projection 的训练计算比值；§6.2 展示样本采用长度 1,024 与 4,096 个采样步。Ch24 已在连续与离散文本扩散的规模对照中区分历史计算拟合、训练预算和样本质量，本次提供历史原口径，不能推出相同采样计算下的排序。

### [GPT4Tools](https://arxiv.org/html/2305.18752v1)

v1 §§3.3–4 以 gpt-3.5-turbo 为监督数据的生成器，对 Vicuna-13B 做 LoRA 微调，工具划分为 23 个已见和 8 个未见。§4 表 2 的未见工具 SR 从 26.2% 到 90.6%。判据要求工具决策和名称一致、参数匹配分数大于 0.5；参数可用路径后缀或 BLEU 打分，双步骤两次都须通过。指标是结构化调用与参考的匹配率，缺少实际工具产出、权限或交付的对照，保留于该合成监督协议。

### [Emergent Modularity in Pre-trained Transformers](https://arxiv.org/html/2305.18390v1)

v1 §§4–6、表 1 和图 4 比较 Switch 的原生稀疏专家、T5 稠密前向中的事后功能组与相关对照。T5 并未用这些组改写前向。作者以相邻 checkpoint 的可预测性分数分布之间的 Spearman 相关达到 0.9 衡量稳定时间，所测功能组约在总步数的 15% 过阈值，按神经元看约为 75%。这是特定组定义、语料及步数下的表征证据。对照没有从稠密模型取得路由、负载均衡或真实省算证据。

### [Efficient Storage of Fine-Tuned Models via Low-Rank Approximation of Weight Residuals](https://arxiv.org/html/2305.18425v1)

v1 §§4–5 从完整微调得出的 `ΔW` 分离共享基座，对残差截断分解，用低位存因子并保留高精度奇异值。表 1 的 RoBERTa-Large、GLUE 重实现中，完整微调为 1.36 GB、综合指标 89.4；rank 256 的 4-bit ERE 资产为 84 MB、89.2；rank 8 同位宽为 3.9 MB、80.3，其中 MNLI 从 90.1 降至 47.7。容量是增量文件，需要同一基座，综合指标混合不同任务度量。矩阵重构预算及文件容量不直接约束任务误差、训练峰值或在线时延。Ch30 已把这条一次付全量微调成本的路径放入基座与变体的发布比较，说明恢复所需的版本条件及逐任务质量验收。

### [CrypTransformer](https://arxiv.org/html/2305.18396v1)

v1 §2.3 给出两方私有推理的威胁假设，§3–4 把高代价的非线性算子放到训练和推理联合选择。§4.3 表 2 对 RoBERTa-base 的私有推理报告，相对同一 Iron 后端原模型，选定修改下时间约下降至原来的 1/4.8、通信量下降至约 1/5.6。图 3 的完整私有推理准确率对照使用 BERT-Tiny 和三组分类数据。模型、后端和网络条件绑定该结果，尤其不能用小模型的效用结果给其他语言模型或主动攻击者假设背书。

### [Baselines for Identifying Watermarked Large Language Models](https://arxiv.org/html/2305.18456v1)

v1 §4–5 和图 4 的实测限 Kirchenbauer 类水印，任务是审计一个模型是否表现出水印信号。支持的观察权限从概率分数到较完整 logits 不等。§4 同时观察到普通模型版本或后训练也会改变输出分布，因此应在同版本、同数据与同可见字段下校准误报。模型级信号、单条文本归属和是否获得相应许可需要不同证据。

### [Membership Inference Attacks against Language Models via Neighbourhood Comparison](https://arxiv.org/html/2305.18462v1)

v1 §4 的表 2 按低误报工作点报审计检测率，图 2 把参考模型和目标模型的分布接近程度单独变化。参考错配会显著影响对照，整体 AUC 无法代替上线所用工作点。表 6 的 DP-SGD 对照只覆盖所测 GPT-2 和有限数据与训练设置。报告只保留参考人口、可见性、低误报评估和正式隐私约束需要分别说明的防御结论。

### [RobTest](https://arxiv.org/html/2305.18503v1)

v1 §2–4 先定义能力与扰动强度，对变动后是否仍保持原任务标签进行检查，再分开汇报平均和最差表现。图 4、8、9 对受测 RoBERTa-base/large 在 SST-2、AG News、Jigsaw 做配对比较。模型排序可随能力或平均/最差口径改变。有效性仍依赖选定规则、评分器和题群，效果限分类任务。

### [MiniSUPERB](https://arxiv.org/pdf/2305.19011v1)

CS Cross 第 568 项。首公开依据由 eess.AS 精确 v1 的提交、同 DOI 的登记上界与日榜交叉印证，见[发现记录](../_sources/daily-20230601/DISCOVERY.md#待续)。v1 §5 表 2–4 把预计算的自监督表示与任务子集一起用于候选排序。两任务与 Paper 榜的排序相关是 0.954，与 Challenge 榜为 0.918，四任务与 Challenge 榜为 0.982。约 97% MAC 降幅仅适用所选任务，表征存储在较大 ASR 配置上可达 354 GB。低成本筛选适合减少尝试，最终决策仍须根据目标任务验证排名并计表征计算和保存。

### [UniDiffuser v2](https://arxiv.org/html/2303.06555v2)

对照 [v1](https://arxiv.org/html/2303.06555v1) 和 v2，后者增加附录 H 表 4。按表注的单张 A100 80 GB、10 样本、25 去噪步，UniDiffuser 为 19.77 秒和 48.30 GB，Stable Diffusion 为 25.43 秒和 67.83 GB，Versatile Diffusion 为 23.89 秒和 76.53 GB。对照来源含官方实现或论文，完整执行图、批处理和精度口径披露有限。v2 §6.1 的主质量实验使用 50 步，不能直接和 25 步延迟绑定。报告的训练小时也分别使用 A100 80 GB 和 40 GB。修订增量是资源评价，同一 Transformer 拟合边缘、条件和联合分布的机制 v1 已有。

### [NaturalSpeech 2 v3](https://arxiv.org/html/2304.09116v3)

对照 [v2](https://arxiv.org/pdf/2304.09116v2#page=13)，v3 §5.7 新增用来源信号提供初始 latent 和用目标条件重建的两类扩展。增强演示有相同背景噪声的来源与参考，并另需干净参考。这两类证据是作者演示，表 8 的新增相似度结果仍属原 16 条 TTS 样本。v3 §5.5 表 9／附录 E 新增消融，删 duration/pitch prompt 后，合成语音与提示语音的音高均值差从 10.11 增至 21.69。删除 diffusion prompt 则未收敛。附近正文混写两者，本次以表格释义为准。现有对照不足以把原 TTS 质量或可迁移性推到新增任务，因此保留于日报。

### [Few-shot Fine-tuning vs. In-context Learning v2](https://arxiv.org/html/2305.16938v2)

在 [v1 的 §4.3 与附录 C](https://arxiv.org/html/2305.16938v1#S4.SS3)，Pythia 的 RTE 16 样本、十个数据 seed 以及域内和域外两种选择协议已经存在。独立对读确认 v2 将原附录的域内选择 25 项逐格移作表 2，把原正文的域外选择移到附录。以相同规模 FT 减 ICL 的 HANS 差额为例，2.8B 的主表由 +0.08 变为四舍五入后的 −0.00，12B 由 +0.09 变为 +0.06。该修订影响读者采用的主要评价口径。两套测量与受限任务仍属于原研究。

### [Do Large Language Models Know What They Don't Know? v2](https://arxiv.org/html/2305.18153v2)

[v1](https://arxiv.org/html/2305.18153v1) 与 v2 的 §5.3 图 3 都保留 GPT-4 的 75.47% 和人的 84.93% 两个值。v2 将无补充样本条件下的 75.47% 明确为 F1，v1 的同一段误写 accuracy。本次采用修订后的指标，结论仍限作者的自知问答构造。

### [Are Diffusion Models Vulnerable to Membership Inference Attacks? v2](https://arxiv.org/html/2302.01316v2)

对照 [v1](https://arxiv.org/html/2302.01316v1) 与 v2，后者 §5 表 6 加入 Stable Diffusion v1.4/v1.5 的 LAION 审计。新写明审计依赖推理中的中间输出，而通常的黑盒 API 只提供最终生成物。表中测量限所用中间访问权限及数据人群，不能直接用作终端 API 的风险级别或形式隐私保证。

### [Are You Copying My Model? v2](https://arxiv.org/html/2305.10036v2)

[v1](https://arxiv.org/html/2305.10036v1) 和 v2 的 §3 对照显示，归一向量的余弦差与平方距离差的理论端点均调整。原文表中报告的比较数值不变。该修订约束检验统计量的读法，实际阈值仍需用对应模型与评价数据校准。

## 5. 缺口与下一步

- arXiv 从[具名 New 和 Replace](../_sources/daily-20230601/DISCOVERY.md#待续)续筛。六项重要修订已审，剩余安全信号与 Cross 需核首公开、确版和贡献。
- 按 §2 续办机构历史目录。ERNIE 3.5 需当时带日发布原件才能确定归属，Seed 需核缺失条目及同期发布原件。
- 后续候选、信号项与排除抽样均需独立复核，再判断整日状态。

窗外线索。DIDACT 由原时区时间定位到北京 06-01 01:13。PRM800K 相关论文的最早可核正文也落在北京 06-01。两项由 06-02 日报独立处理，证据范围见[发现记录](../_sources/daily-20230601/DISCOVERY.md)。

## 6. 复核

复核者：Codex 独立复核会话 `june_review`
结论：未通过

首批复核覆盖两个机构家族、四个 New 家族、三个代表性 New 排除及关联机构窗外发布。使用同期原件纠正 DIDACT 和 PRM800K 的北京日期。Ch79 已通过写后复核。第二批独立复核覆盖新增五个 New 家族的准入、方法和主要对照。独立复核会话 `july_review` 对 Ch24、Ch25、Ch72、Ch76 的实际落稿复核通过，收紧设备邻接和测试序列切分的用语。该会话复核六个重要修订、LMQL 及 GPT-2 greater-than 的排除和后批新增九个 New 与 1 个 Cross 的关键依据，确认新写入的 Ch30 及 Ch24、Ch28 的已有覆盖依据。核对表格口径纠正了将 Pythia 结果重排误作新实验的初判，并限制了 52B 量化和工具参数匹配的外推。整日的 Cross、其余 Replace、其他主题和机构来源尚待复核。
