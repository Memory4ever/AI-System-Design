# Daily Research — 2024-04-18

**规范：** V3
**窗口：** 2024-04-17 ～ 2024-04-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:56:11+08:00

## 1. 结论

本窗最值得保留的是几处容易混淆的边界。Chinchilla 复核区分了「某个参数拟合有问题」和「固定算力下应如何分配模型与数据」；COMBO 区分了「由局部观测估计当前状态」和「对联合动作预测未来状态」。Ch7 已有拟合诊断；Ch25 补入多行动者条件转移，Ch24 补入已知高斯下训练数据噪声底两侧的监督区别。

本窗验收 32 个候选家族：29 个论文首次公开事件，3 个重要修订；23 项标准、9 项深入审阅。两篇有 ICLR 早稿信号的 arXiv 公告保存在 §5，不以公告日冒充同核心正文首公开日。没有运行模型、训练、服务或附录代码。

## 2. 来源覆盖

[Discovery](../_sources/daily-20240418/DISCOVERY.md) 保留原榜、主题分组、原始日期口径、版本差额和代表性排除。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 用条目时间换北京日期；边界条目为 04-14 OpenAI Japan、04-20 Instruction Hierarchy；[API Changelog](https://developers.openai.com/api/docs/changelog) 定点核 04-15 Batch API，非本窗 | 已检查 | 只覆盖 RSS 和所查 API 技术入口 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 及历史精确日期/主题补检，不将同月模型知识截止误作研究发布日期 | 受阻 | 未恢复跨 04-17 的官方 Research 历史切片 |
| SRC-GOOGLE-AI | [Google Research 四月 Blog](https://research.google/blog/2024/04/) 月内卡片和 [DeepMind 新闻](https://deepmind.google/blog/?page=9) 春季历史切片；04-17 [AR 语音分离](https://research.google/blog/robust-speech-recognition-in-ar-through-infinite-virtual-rooms-with-acoustic-modeling/) 是固定 ASR 前端/原型实验；定点回核 [SIMA 三月原文](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/) 和 [Cascades 原论文条目](https://research.google/pubs/language-model-cascades-token-level-uncertainty-and-beyond/) | 已检查 | Cascades 计入 arXiv 一家族；不声明 Google 论文目录无遗漏 |
| SRC-META-AI | [官方 Blog 第 8 页](https://ai.meta.com/blog/?page=8) 相邻 04-15 MathGPT 应用、04-18 Llama 3；不把预告/搜索报道归到 04-17 | 已检查 | 无 |
| SRC-QWEN | [官方 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/) 和原文 [CodeQwen1.5](https://qwenlm.github.io/blog/codeqwen1.5/) 为 04-16、下一相关卡不属本窗 | 已检查 | 只覆盖可用发布档 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) 及具名 [DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL#2-release)、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)，可定位 03 月和 05 月事件 | 受阻 | 无 04-17 官方论文/技术公告切片 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 下界 05-29；[MoonshotAI](https://github.com/MoonshotAI) 检长上下文及 Agent 原件 | 受阻 | 无 04-17 可达历史目录 |
| SRC-TENCENT-HUNYUAN | 用户暂停；未访问官方页、仓库或等效入口 | 受阻 | 隔离，不用于覆盖断言 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released) 与 [GLM-4 项目纪要](https://github.com/zai-org/GLM-4#project-updates)；可定位项目公开纪要自 06-05 | 受阻 | 无覆盖 04-17 的官方历史目录 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers) / [Research](https://seed.bytedance.com/en/research) 的五个有效目录响应，papers 47/52、blogs 2/31；按北京时间过滤后，可见 04-15、04-21 项均窗外；另查仅命中跨年 04-17 线索 | 受阻 | 返回终页与声明总数不一致 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 架构、训练及推理具名原件 | 受阻 | 当日技术目录未恢复 |
| SRC-XIAOMI-MIMO | [MiMo-7B 技术报告](https://arxiv.org/abs/2505.07608) 及[官方项目](https://github.com/XiaomiMiMo/MiMo) 的来源实体始于 2025 年 | 不适用 | 无 |
| SRC-MINIMAX | [EN Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[GitHub](https://github.com/MiniMax-AI)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)；04-17 [abab6.5 系列](https://www.minimax.io/news/abab65-series) 官方规格可核，无足够技术增量 | 受阻 | 现有技术档未闭合本日，不把具名发布当完整目录 |
| SRC-ARXIV | [原榜日级快照](https://web.archive.org/web/20240417173052id_/https://arxiv.org/list/cs/new) New / Cross / Replacement 377 / 42 / 290；按题域过滤、Cross 去重、指定版本差额和晚公开信号，非 709 篇全文审阅 | 已检查 | 限于本日约定分类与主线主题；修订不是首次公开 |
| 表外：[Epoch AI](https://epoch.ai/publications/chinchilla-scaling-a-replication-attempt) | 04-17 原文与 Chinchilla 复核 `2404.10102` 同家族 | 已检查 | 无；不重复计数 |
| 表外：[Stability AI](https://stability.ai/news-updates/stable-audio-2-0) | 04-03 产品先宣布三分钟配置，具名定点核与本窗 4m45s 论文的时间/实验差额 | 已检查 | 前者不是本窗报告正文，也没披露后者实验 |
| 表外：[Mistral AI](https://mistral.ai/news/mixtral-8x22b/) | 具名读 04-17 公告、同期 [API 上线](https://docs.mistral.ai/resources/release-note/2024-04-17-mixtral-8x22b-release) 和 [base 配置](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/blob/main/config.json)；记录 artifact 与 API 是不同事件 | 已检查 | 已知 MoE 路径规模变化、模型接入与指标不足以构成设计增量 |

未触发其他按需发现入口。未访问暂停的 OpenReview 及等效入口，未扫描每周组，未使用 arXiv Catchup。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Chinchilla Scaling: A replication attempt](https://arxiv.org/html/2404.10102v1) | 2024-04-17 | 同一拟合目标下复核原估计残差和不确定性，改变选用参数估计的依据而非否定配比结论；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7 拟合与外推](../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推) |
| [Cross-MoST](https://arxiv.org/html/2404.10146v1) | 2024-04-17 | 联合 2D/3D 伪标签与特征对齐，区分配对输入与昂贵类标注；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已对齐分类分支的局部增量 |
| [Fine-tuning LMs for Text-Based RL](https://arxiv.org/html/2404.10174v1) | 2024-04-17 | 固定/更新预训练编码器在训练稳定和语言扰动上的代价不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：text-game 局部反证 |
| [Consistent Diffusion Meets Tweedie](https://arxiv.org/html/2404.10177v1) | 2024-04-17 | 固定已知高斯污染下，分开可由再加噪监督的区间与需要一致性延拓的低噪区间；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 干净端点](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先辨认-clean-端点再讨论观测后的恢复) |
| [Consistency and Uncertainty](https://arxiv.org/html/2404.10193v1) | 2024-04-17 | 用代理生成等义问题近邻，为不暴露 logits 的 VQA 建拒答信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限黑盒风险排序 |
| [Compressible and Searchable](https://arxiv.org/html/2404.10234v1) | 2024-04-17 | 让压缩器特征兼作检索输入，并实测码率与检索取舍；2 + 2 + 1 = 5 | 标准完成 | 仅报告：小规模人工检索对照 |
| [Tripod](https://arxiv.org/html/2404.10282v1) | 2024-04-17 | 分别约束 latent 网格、编码器独立性与解码器交互，修正未归一化正则的退化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控独立因子实验 |
| [Long-form music generation with latent diffusion](https://arxiv.org/html/2404.10301v1) | 2024-04-17 | 高时间压缩、长度条件及长段微调分别决定输入规模、终点和可生成范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：论文对特定音频延长路径的实测 |
| [CoFiTune](https://arxiv.org/html/2404.10306v1) | 2024-04-17 | 选可更新模块后调节其内部梯度，区分特化和通用能力保持；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控 SFT 配置分支 |
| [LePe](https://arxiv.org/html/2404.10315v1) | 2024-04-17 | 将当前模型既往答题频率作为输出置信训练标签，须区分频率、排序与跨域校准；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件化经验频率，不是模型自知真值 |
| [APA](https://arxiv.org/html/2404.10327v1) | 2024-04-17 | 按数据分片重训 adapter，再按请求聚合参数，把删除重训范围和服务计算分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 PEFT 推荐分片，不是全模型遗忘证明 |
| [DFTG](https://arxiv.org/html/2404.10332v1) | 2024-04-17 | 观察到 LVLM 错误对象频率有模型特异性，按自身诊断选择训练反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：当前检测器/模型/评测分布下的案例 |
| [Self-Explore](https://arxiv.org/html/2404.10346v1) | 2024-04-17 | 以续写预算下最早无法救回的前缀定位偏好对，避免把整个错误解答同罚；2 + 2 + 2 = 6 | 标准完成 | 仅报告：结果标签传递到步骤的一个有限分支 |
| [SparseDM](https://arxiv.org/html/2404.10445v1) | 2024-04-17 | 可选择是否启用训练得到的稀疏 mask，改变扩散模型质量/MAC 工作点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：算法稀疏率未兑现设备加速 |
| [DeStein](https://arxiv.org/html/2404.10464v1) | 2024-04-17 | 推理期混合分 head 的激活方向，给有内部访问时的过滤/重训之外提供代价对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测自动毒性指标，不是合规边界 |
| [Spiral of Silences](https://arxiv.org/html/2404.10496v1) | 2024-04-17 | 排名结果回灌索引后，早期相关性与后期来源构成出现分离，需把索引快照做成实验变量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 ODQA 仿真，不是开放网络结论 |
| [LAECIPS](https://arxiv.org/html/2404.10498v1) | 2024-04-17 | 云端老师同时更新边缘模型与升级选择器，曝露难样本偏置和数据漂移的共同约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测机器人语义分割原型 |
| [CoTAR](https://arxiv.org/html/2404.10513v1) | 2024-04-17 | 改变证据归因粒度对答案与引用分数的影响并不一致；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有给定材料的 QA 协议 |
| [Misuse Potential of Base LLMs](https://arxiv.org/html/2404.10552v1) | 2024-04-17 | 基座默认不遵循指令不构成部署安全边界；3 + 2 + 2 = 7 | 深入完成 | 仅报告：历史防御证据，不传播提高滥用成功率的细节 |
| [Counterfactual Examples and Adversarial Training](https://arxiv.org/html/2404.10588v1) | 2024-04-17 | 用语义改变但距离小的样本区分应保持的不变量和应感知的变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两个图像分类数据集的局部行为证据 |
| [Private Attribute Inference from Images](https://arxiv.org/html/2404.10618v1) | 2024-04-17 | 有条件观察到含间接线索的图也可能泄露个人属性，遮人脸不等图片去标识；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防御性限域证据，不保留可操作推断流程 |
| [HLAT](https://arxiv.org/html/2404.10630v1) | 2024-04-17 | Trainium 上联调尺度、恢复与输入流水，不由单节点峰值推出长跑可用性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Trainium1 7B 具体执行边界 |
| [SPAG](https://arxiv.org/html/2404.10642v1) | 2024-04-17 | 语言游戏自博弈提供自动交互监督，迁移性不能由游戏胜率替代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定模型/任务的训练分支 |
| [SCALE](https://arxiv.org/html/2404.10675v1) | 2024-04-17 | 离线策略遇陌生状态时，恢复目标转向减少未来新颖度而非直接追原目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限导航路径，不是安全控制证明 |
| [Dual Modalities of Text](https://arxiv.org/html/2404.10710v1) | 2024-04-17 | 对同一语言分别用渲染 patch 回归和文字 token 分类，使表示互补可做对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预训练目标组合，不推出任意视觉文字等价 |
| [Sparse Random Hierarchy Model](https://arxiv.org/html/2404.10727v1) | 2024-04-17 | 受控层次生成模型把平移式扰动不敏感性、层级表示与样本量联系起来；3 + 1 + 3 = 7 | 深入完成 | 仅报告：人工生成层级与局部连通模型的定界理论 |
| [Watch Your Step](https://arxiv.org/html/2404.10758v1) | 2024-04-17 | 固定 replay 池后分拆选类、选样与批内去重，并观察新增与保持能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预训练视觉检测器上的有限 replay 证据 |
| [LaDiC](https://arxiv.org/html/2404.10763v1) | 2024-04-17 | 设计 caption latent 和长度约束后再比较并行扩散与 AR，区别表征和采样代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：COCO caption 分支，不是通用非自回归速度结论 |
| [COMBO](https://arxiv.org/html/2404.10775v1) | 2024-04-17 | 把局部观测的状态估计与多行动者去噪方向组合分开，提供联合动作模型替代路线；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 动作条件转移](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition) |
| [Atom v3](https://arxiv.org/html/2310.19102v3) | 2024-04-17 | 重要修订：补显存上限下吞吐对照与 Mixtral 质量口径，区分实测与估算；[v2](https://arxiv.org/html/2310.19102v2)，不重复评分 | 深入完成 | 仅报告：受限测量差额，不重收原机制 |
| [Scaling Properties of Speech LMs v2](https://arxiv.org/html/2404.00685v2) | 2024-04-17 | 重要修订：增加同类模型/文本预训模型语义基准，扩大语料/任务解释而不等预算归因；[原日报](../03/README.md)，不重复评分 | 深入完成 | 仅报告：追加非受控跨模型比较 |
| [Tango 2 v2](https://arxiv.org/html/2404.09956v2) | 2024-04-17 | 重要修订：多事件分层及过滤敏感性改变聚合指标的解释；[原日报](../17/README.md)，不重复评分 | 深入完成 | 仅报告：新增评价条件与反例，未改扩散偏好目标 |

## 4. 证据与知识整合

均按标题链接的精确版本审阅。以下不将质量指标写成线上性能；没有测服务的项目不涉及并发/SLO，论文未披露或对照不一致的设备、精度、调用和完整训练/搜索预算不作推算。

### [Chinchilla Scaling: A replication attempt](https://arxiv.org/html/2404.10102v1)

§2–3、Table 1 与 Figures 2–5：从原图重建终点，不是重训模型，也并非拿到原始表。按原第三种方法的鲁棒目标定位响应面，再检查原系数和重新拟合的残差；新版拟合提高一致性，bootstrap 的不确定性也远宽于原报告。区间尺寸随样本量缩放的数量级说明依赖抽样假设，不是对实际训练轮数的测量。§4 重新拟合得到的局部 token/参数建议接近原前两种方法；证据不否定 Chinchilla 的实验分配方向，不支持把约 20 tokens/parameter 变成常数。Ch7 的[拟合、实验支持与留出](../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推)已有明确分工；这是历史佐证。

### [Cross-MoST](https://arxiv.org/html/2404.10146v1)

§3、Tables 1–5：用配对图像与点云的 teacher 视图构造联合伪标签，并在 student 训练中分开标签融合、特征对齐和 masked modeling。与仅各模态自训练及去掉分支的对照比较，ModelNet40 与 ScanObjectNN 的收益不等于对无配对新域有效，初始视觉/点云的预训练和点云渲染视图数也进入预算。这里只保留有配对输入时可弱化类标注的局部证据。

### [Fine-tuning LMs for Text-Based RL](https://arxiv.org/html/2404.10174v1)

§§2–3、Figures 3–5、Appendix A：在 TextWorld Commonsense 和 Jericho/Zork 1 比较预训练冻结、继续更新及随机表示；观察原训练曲线与等义改写、词替换后的回报。一部分 fine-tune 的编码器更贴合游戏内相关性却损失语义扰动的稳健性，图里的 embedding 位移是解释线索，不是唯一因果。词汇、动作集和奖励均有限，不外推长链 RLHF 或所有 fine-tuning。

### [Consistent Diffusion Meets Tweedie](https://arxiv.org/html/2404.10177v1)

§3.1 Theorem 3.1、§3.2 Theorem 3.6 及附录：训练端只观察经过固定已知高斯通道的样本，将其继续加噪只能覆盖新的高噪层级；两次应用 Tweedie 关系可把对原噪声观测的条件均值换算为对 clean 端点的条件均值。在噪声底直接输出均值则会平均细节；低噪段另由反向过程上的条件期望一致性约束。正确去噪器的总体损失论证要有可表达性和过程正则等条件，不能把离散一步近似当成恢复任意未知污染的保证。

§4.2/Table 1 是特定 FFHQ/SDXL latent 微调与重建对照；§4.3 的相似度分布反映这份测量定义和噪声设定，不是差分隐私或删除验证。§5 明列额外一致性训练成本、未覆盖线性污染和极小数据的局限。书稿 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先辨认-clean-端点再讨论观测后的恢复) 已在端点身份后、blind-center 分支前补入噪声底两侧的职责；日报作者不是本处书稿写入者，已实际对照 diff 与相邻段落。

### [Consistency and Uncertainty](https://arxiv.org/html/2404.10193v1)

§§3–4、Figures 6–9、Tables 1–2：冻结目标黑盒，较小代理产生语义近邻问题，以目标回答的一致程度分层做选择性接收；不需要目标 logits。VQAv2、OK-VQA 与 AdVQA 中相关性及 risk–coverage 曲线支持受限拒答，但 adversarial 集上的一致性—准确率关系更弱，代理可能改了问题本身。付出问题生成和多次调用，不等概率校准或安全承诺。

### [Compressible and Searchable](https://arxiv.org/html/2404.10234v1)

方法与 Tables 1–2、Figures 4–5：将 ELIC 编码器的中间表示用多尺度 adapter 对齐到 CLIP 表示，并测试编码器/解码器可训练选择。用 Kodak query 和 5,000 个 MS COCO validation 图测试，人工 top-3 在小范围内改进但码率有额外成本；相似度和人评不等于大库召回，未给直接对照的索引大小、线上 P95 或扩维收益。

### [Tripod](https://arxiv.org/html/2404.10282v1)

§3、Algorithm 1、§4/Table 1：有限标量量化、kernel multi-information、归一化混合 Hessian 项分别作用于网格、编码分布和 decoder。归一化针对缩小 activation 或放大 latent 即可虚降惩罚的退化。Shapes3D、MPI3D、Falcor3D、Isaac3D 的已知因子评分与消融支持组合，但源因子近独立且生成近无噪声，不能由分数推出任意共享语义唯一可识别。

### [Long-form music generation with latent diffusion](https://arxiv.org/html/2404.10301v1)

§2.1–2.4、§4.1–4.4、Tables 2–5：44.1 kHz 立体声先压到 21.5 Hz 的连续 latent，DiT 对较长时间窗生成并按秒数条件控制有效音频；从约 3m10s 配置微调到 4m45s。量化比较主要是无演唱 Song Describer 的两分钟裁剪，最长样本另由少量听测支持；压缩质量相对低压缩参考有代价。04-03 产品博客只公开约三分钟配置和概览，并预告论文；不以产品上线替论文实验，不外推更长音乐或相同线上速度。

### [CoFiTune](https://arxiv.org/html/2404.10306v1)

§3.3–3.4、§4、Tables 1–3/10：先对 Llama 系任务逐步搜可更新模块，再把梯度幅度按通用重要性软约束到模块内部，前向不执行这个掩码。Finance、Math 等目标与 CMMLU/推理/指令综合分不能相抵；7B/13B 模块与软掩码消融说明局部取舍，任务依赖的搜索、通用信号制备和选择预算不能由仅可训练参数数目反推。保持原完整微调与冻结基线；不把模块选择解释为唯一知识位置。

### [LePe](https://arxiv.org/html/2404.10315v1)

§3.2、§4、Tables 2–4：由生成/变体题配模型的多次回答正确频率，训练输出显式置信度；随机置信标签做控制，报告 CuteGPT 与 Llama2-Chat 的 ECE、相关性及阈值覆盖，并试有限跨域。频率依赖 sampler、教师生成变体和正确性评分，输出校准的条件一变应再测；只保留行为监督案例，不声称内省概率。

### [APA](https://arxiv.org/html/2404.10327v1)

§3、§4/Table 1、Figure 3：冻结大模型，分片产生独立 adapter；遗忘时只重训受影响分片，然后对每个样本在参数层混合，而不是每个分片都做完整推理。TALLRec 的 AUC 与全重训/SISA 适配版有局部对照，延迟测试是串行 500 条；删除资格只覆盖约定的 adapter 数据路径，base、跨分片聚合依赖和复用产物不能由题名的 exact 一并认证。

### [DFTG](https://arxiv.org/html/2404.10332v1)

§§3–5、Tables 1–3/6、Figure 6：同一 COCO 切片上两个 7B LVLM 的常见幻觉对象不同，以目标模型回复、文本提取和开词汇检测器定位反例。对 MiniGPT-4 及 mPLUG-Owl 比较通用数据与定向指令；匹配图和正负数的 LRV 对照有助于区分对象分配与数据数量，但 detector 漏检、训练适配和标签生成会影响结果。POPE/AMBER 不是开放视觉事实校准，不外推所有模型。

### [Self-Explore](https://arxiv.org/html/2404.10346v1)

§4、§5–6、Tables 1–3：对结果判错的解答逐步试续写，把最早在有限采样下无法到达正确结果的步骤作为 rejected，并保其之前前缀的一条成功续写作为 chosen。比较 outcome DPO、只取正确首步、reject 整后缀，有限 GSM8K/MATH 结果支持细化反馈；扩大续写数改变定位而非稳定提高分数。标签依赖 completer、答案判定和 rollout 数，不是逐步数学真值，也没有等总训练费用的结论。

### [SparseDM](https://arxiv.org/html/2404.10445v1)

§3、§4、Tables 1–2：预训练 U-ViT 的线性/卷积权重受离散稀疏掩码约束，借 straight-through 和逐步稀疏化做微调，部署可开关 mask。手减层/头、普通 ASP 与扩散剪枝对照区分同 MAC 下质量；密集 kernel 可能不兑现少 MAC，检查点、实际稀疏 kernel 和内存布局都需匹配。原文的四数据集 FID/MAC 不能变成移动设备或任何 GPU 上线减时。

### [DeStein](https://arxiv.org/html/2404.10464v1)

§§3–5、Tables 1–3：配对数据产生激活方向，各 head 选择并融合，方向强度是推理配置；不是只靠最终字符串过滤。RealToxicityPrompts 的自动分数与续写多样性/质量并报；延迟口径仅 RTX 4090 上 100 个 prompt 各续 20 token，未给生产 SLO 和完整并发分布。内部访问、信号误差及更换安全政策仍限制使用，不以单评价器通过替安全验收。

### [Spiral of Silences](https://arxiv.org/html/2404.10496v1)

§3.2、§4–6、Table 1、Figures 2–3、Appendix A.2/A.5：每轮检索候选、生成、评分并把生成文本按设定注入下一轮索引，取 NQ、WebQ、TriviaQA、PopQA 的受控轨迹。初轮加入生成文案时检索 Acc@k 常改善，后续有回落；QA 指标和来源构成不是同方向。不同检索器（含 BM25）反应不同，投放与标签来自实验假设，不能模拟整个公开网络、真实发布和来源频率。其新变量是版本化索引回灌，不是总体人类文本被取代的实证。

### [LAECIPS](https://arxiv.org/html/2404.10498v1)

§III、§V/Figures：难例选择器决定哪些请求送云，分割结果既给推理用也为边缘模型和选择器后续更新提供弱监督。Jetson Nano 与两张 RTX 3090 的原型用实时/迁移切片比 accuracy、通信和时延；云 proxy 有偏、环境变化会一起改变阈值和训练，设备链路在别处不一定相同。没有私人数据演化或新领域安全SLO保证。

### [CoTAR](https://arxiv.org/html/2404.10513v1)

§§2–5、Tables 1–2：在给定材料的回答上分别提出整段、句子和 span 级证据，并把答案正确与引用质量分项。QuoteSUM/MS MARCO、GPT-4 和较小模型设置下，不同粒度与提示法效果不齐；span 数据准备、外部评委及 passage 可见性也改变测量，引用匹配不能证明事实或检索完整。

### [Misuse Potential of Base LLMs](https://arxiv.org/html/2404.10552v1)

只取 §4 的 Tables 1–2 和 §5 防御含义：五个 7B–70B 基座、作者安全题集和评委规则下，存在行为反例，足以否定「默认指令跟随率低即安全」的假设。不同安全训练、调用权限和真实输出后果未在同一运行环境评估，不能当绝对风险等级、攻击覆盖或安全验收。防御判断仅限基座和对齐版均应独立审批、限制权限和做同口径安全回归；不传播构造样例、提示或绕过步骤。

### [Counterfactual Examples and Adversarial Training](https://arxiv.org/html/2404.10588v1)

§§3–4、Figures 3–5：在 CIFAR10/SVHN 使用条件生成反事实，把同类的变化和真正变类的样本分组，测不同稳健训练预算的 WideResNet。提高距离内一致性会在部分低距离异类样本上保留旧预测，故「小扰动必须不变」依赖语义资格；生成器/距离和标签均是受限代理，不授权泛化到任意图像或 foundation model。

### [Private Attribute Inference from Images](https://arxiv.org/html/2404.10618v1)

§4 VIP、§5、Tables 1–3 和限制：作者按有无人物描绘和属性难度分组，并有七个 VLM 的离线对照；无直接人物的图像也有可利用的间接线索，说明「移除人脸即匿名」不够。收集/标注人口、候选属性、评分许可和受测试模型限制绝对比例；不推断任意图像个体或一般攻击成功率。防御侧应独立评估发布内容的间接标识、限制自动化访问，不记录规避或推断流程。

### [HLAT](https://arxiv.org/html/2404.10630v1)

§3.3–3.5、§4.2/Table 1、§5–6：v1 是 7B、训练预算 1.8T tokens、最多 64 个 trn1.32xlarge（1,024 Trainium），不是 v2 后来增加的 70B 数据。NDTL 的 BF16 随机舍入、在线 packing、TP/PP、激活重算和最近 checkpoint 自动恢复分别消耗资源；v1 对该 7B 的经验使用 TP=8/PP=1。故障/超时、预编译、回放的开销不能由峰值预测。缺恢复的另一次运行规模/预算不同；公开模型质量和实例标价不是隔离硬件/净成本的等配置比较，未复跑。

### [SPAG](https://arxiv.org/html/2404.10642v1)

§3、§4/Tables 1–2：模仿起点后用语言游戏的角色和结果产生 self-play 轨迹，更新再测通用推理。LLaMA-2-7B/Baichuan-2-13B 的静态和迭代训练对照只说明局部迁移，教师起点、生成样本和预算随策略改变，不能归因于所有自博弈或游戏胜率本身，不作独立 reasoning 指标。

### [SCALE](https://arxiv.org/html/2404.10675v1)

§III–IV、Figure 4、Table I：image-goal IQL 导航遇估计的离群状态，以候选未来轨迹的 novelty 作恢复目标，先找回熟悉观测再继续；训练/估计成本和风险不消失。三处室外场景受限路径与无对应模块基线用成功率/人工介入前距离衡量；熟悉度不是无障碍或位置真值，失败时仍须可信感知与安全控制。

### [Dual Modalities of Text](https://arxiv.org/html/2404.10710v1)

§3.1–3.3、§4.1–4.2、Appendix G：同一语料可读为 RGB patch 或 tokenizer ID，共用自回归主干，下一 patch 回归与下一 token 分类分开。对照视觉-only/文字结合和不同骨干，给出部分理解、检索质量差额。渲染、截断、序列长度、视觉读出与总训练步骤都会改变预算，不能把两个表示宣称等价，也未证明结构化推理和任意脚本里无词表更优。

### [Sparse Random Hierarchy Model](https://arxiv.org/html/2404.10727v1)

§§3–5、Eqs. 3–7、Figures 4–7 与推导附录：随机生成的局部规则给定后，位置填空使同一层的有效特征有多种位置，synonym 交换与位移扰动是不同探针；比较局部连通与卷积的参数共享。在这份层级生成、规则重用和固定分支的模型里，样本数依深度、稀疏与组合结构变化，敏感度下降与可学习区间共同出现。没有对未观测自然图像的层级辨识或 Foundation Model 样本复杂度结论，不用该人工样本数配置真实预算；作为 Ch5 机制理论的局部边界例。

### [Watch Your Step](https://arxiv.org/html/2404.10758v1)

§4–6：在 15 个任务序列的开放词表检测器上，固定 replay 缓冲区后比较类分配、类内样本选择、重复过滤和对低 loss 新例减少 replay。用新任务及保留任务分别报告，部分配方只有在特定 replay 比例/估分口径下益处。选择缓存、特征/损失读取和检索的额外工作不可忽略；不推成其他模型、域或 buffer 契约的最优解。

### [LaDiC](https://arxiv.org/html/2404.10763v1)

§3.2–3.4、§4.1–4.5、Tables 1/3/4/5：切分 BERT 形成 caption latent，加长度规整与从图像条件译到文本的去噪器；Back&Refine 改善 token 间协同但多付修正预算。MS COCO Karpathy 对照有引用文本和按 5/30 步分开的 A100 latency；部分 AR 用更多预训练数据，质量/时延不能当同预算普胜。保留针对短 caption 的表征—生成选择，不表述成任意文本都比 AR 快。

### [COMBO](https://arxiv.org/html/2404.10775v1)

§4.1 Eqs. 1–6：在无人动作基线的噪声预测上叠加分行动者修正，先训练单动作条件再联合适配；§4.2 把训练权重增加到相关改变区域。这个近似条件合成不是能自动捕捉所有非线性交互的联合反向过程；§5 的 RGB-D 投影和补全是当前状态估计，推测别人意图和树搜索再消费所预测的未来。估计和预测不能回写为实际观测。

§6 Tables 1–4：TDW-Game/Cook 使用有限 scripted partners，视频人工判断单/多动作各 20 样本，规划表按 10 个 episode 汇报成功和成功者的步数，预算对照另有 5 个 episode。去掉 ADSL 与对照 AVDC 的差额支持有限交互，4→3 同任务不证明任意行动者、实机或净运行成本。书稿 [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition) 已补两段，保留联合数据、耦合冲突和闭环回退；日报作者未写该段，实际核对 diff 并顺读到 latent dynamics。

### [Atom v3](https://arxiv.org/html/2310.19102v3)

对照 v2 与 v3 的 §4/§5：保留混合精度和 fuse/kV 路径；本次新增 v3 Figure 10(c) 固定显存预算的吞吐切片、Table 4 含 Mixtral 的 WikiText2 PPL。A100 Llama 测量、内存不足的估算线、Mixtral 的质量点和 CUDA kernel microbench 属不同证据，不将它们拼成任意模型的 INT4 线上性能；不把新增量化族质量回填 v1 方法。

### [Scaling Properties of Speech LMs v2](https://arxiv.org/html/2404.00685v2)

相对 [v1](https://arxiv.org/html/2404.00685v1)，§4.2/Table 3 加入 speech-only、文字预训练 speech LM、speech-text 及文字/人类参考，BLIMP、Topic Cloze、Story Cloze 的横比扩充了原下游斜率解释；同列也见并非都超过混合模型。tokenizer 与架构部分共用仍不能隔离训练 token、语料和初始化，比较不是可比算力下 TinyStories 或训练配比的因果对照。保留原日报，不重算家族分。

### [Tango 2 v2](https://arxiv.org/html/2404.09956v2)

相对 [v1](https://arxiv.org/html/2404.09956v1)，多/单事件分组、GPT-4 事件解析及有限人工核查、Figure 3 的随事件数 CLAP 变化与 Figure 4 的偏好筛选敏感性为新增。分组按文本标记而非独立时序真值；相对于音频基线，多事件和单事件不等同，过滤最优点绑定当时数据和评委。冻结原数据构造/偏好目标归属，不把评价变化当重新预训一代或所有事件排序正确。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- **ICLR 早稿归属**：[Language Model Cascades](https://arxiv.org/abs/2404.10136v1) 与 [HOMER](https://arxiv.org/abs/2404.10308v1) 的 arXiv 公告日均为本窗；各有具名 ICLR 2024 正式论文和论坛号。[会议规则](https://iclr.cc/Conferences/2024/CallForPapers)表明投稿正文可早于会议公开，是具体早稿信号。两条论坛/历史修订访问未返回可绑定最早正文的日期。只在取得带日期的精确投稿版和目录（或同等作者公开凭据）后，判断是否有真正本窗增量；不对旧记录另定日期。

- **Anthropic、DeepSeek、Moonshot、Z.ai、Baidu：** §2 具名原件与档案未覆盖本日。分别恢复当期官方可访问目录，或可核日期、正文及技术主题的本窗公告，才只重开相应来源。当前列表和后续版本不能替代。
- **Seed：** 仅得到 47/52 论文、2/31 博客。需覆盖本窗的原始分页与停止证据，或具名当日报告；只重开 Seed。**MiniMax：** 找到发布事件，未恢复该日前后完整技术切片；需官方当期档案或足以验证架构/设置的同窗报告。
- **腾讯混元：** 用户暂停；只在用户另行明确恢复时点查，不用等效入口绕过。

窗外线索：SIMA 的首公开为 DeepMind 2024-03-13 原技术报告，4 月 New 再列与后续修订不移动既有归属；Stable Audio 2.0 的 04-03 产品事件与本窗论文分别记。Meta Llama 3 的 04-18 原发布属下一报告窗口，不用于本日覆盖或候选数。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

复核原榜身份及最早公开线索、各候选机制和实验边界，以及 3 个修订的变化段。追回 ICLR 同一论文的两个论坛号，确认有早稿信号但无可靠公开日期，故将两个候选的证据降为待定日期记录，不移归属也不用于 Books。抽检 SIMA 重发、MiniMax 与 Mistral 版本事实、仅具防御结论的受限材料及领域应用。主会话写入 Ch24、Ch25；报告作者独立检查了实际段落、原文限制及相邻内容，未把条件均值解释为逐图恢复，也未把联合动作组合解释为真实环境已观测，书稿写后通过。
