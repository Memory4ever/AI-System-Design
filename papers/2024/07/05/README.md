# Daily Research — 2024-07-05

**规范：** V3
**窗口：** 2024-07-04 ～ 2024-07-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:18:08+08:00

## 1. 结论

本批证据反复出现一个区别：评测能否运行，与它能否代表目标行为，不是同一个问题。Planetarium 把自然语言转规划的语法成立、可求解、语义忠实拆开；多语量化对照指出自动任务分数可能低估真实交互中的质量下降；工具学习对照则显示增加探索有成本，也会改变无效调用分母。

经独立复核保留 26 个材料家族（23 新、3 重要修订）；6 项深入审阅，包括 1 项安全相关、2 项 7 分和 3 项修订。原始 arXiv 公告的 406 新稿、41 交叉列载、269 替换是全计算机科学列表条目数，不是项目候选数。Ch30、Ch66 的相关结论已有明确正文，未修改 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 对应历史段，相邻 06-27 与 07-10；未见 07-04 窗内相关发布。 | 已检查 | 仅覆盖官方 feed 留存内容。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[07-01 评测资助](https://www.anthropic.com/news/a-new-initiative-for-developing-third-party-model-evaluations)与[07-09 控制台评估](https://www.anthropic.com/news/evaluate-prompts)；官方域定向查 07-04 模型、Agent、可靠性、可解释性，具名 [Circuits Updates](https://www.anthropic.com/research/circuits-updates-july-2024)是 07-31。 | 受阻 | Newsroom 的日期边界不等完整 Research 当日索引。 |
| SRC-GOOGLE-AI | [Google Research 2024-07 Blog](https://research.google/blog/2024/07/)可见 07-09 至 07-26；[DeepMind 论文精选第 4 页](https://deepmind.google/research/publications/page/4/)的 06-17 → 07-16 日期边界，另按官方域与公开日期定点查基础模型、训练/推理。 | 受阻 | 可检入口没有具名当窗事件；论文日期段未完整恢复。 |
| SRC-META-AI | [官方出版目录](https://ai.meta.com/research/publications/)没有可复查当日段；窄查找到的 [LLM Compiler](https://ai.meta.com/research/publications/meta-large-language-model-compiler-foundation-models-of-compiler-optimization/) 与 [Meta 3D Gen](https://ai.meta.com/research/publications/meta-3d-gen/)分别在 06-27 与 07-02 披露同一家族。 | 受阻 | 两条已核重复不证明 FAIR 其他当日发布为零。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 历史段 06-07 Qwen2 到 08-08 Qwen2-Math；未见窗内相关条目。 | 已检查 | 仅覆盖官方 feed 留存内容。 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/)相邻 06-28 V2 与 07-24 Coder-V2；核查这两份[作者项目](https://github.com/deepseek-ai)，未确认独立的 07-04 发布。 | 已检查 | 只覆盖有日期的版本和具名项目，不把普通提交当研究发布。 |
| SRC-MOONSHOT | [Kimi 官方更新](https://platform.kimi.com/blog/posts/changelog)相邻 07-01 与 07-10；[作者组织](https://github.com/MoonshotAI)及[Mooncake 原项目](https://github.com/kvcache-ai/Mooncake)只核当时独立公开机制。 | 已检查 | 限日期日志及具名材料，不断言未列出的公开事件为零。 |
| SRC-TENCENT-HUNYUAN | 整个来源及不可拆分材料按本次暂停，不访问或通过其他入口补查。 | 不适用 | 不作覆盖或零命中断言。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)历史段未恢复；[WAIC 作者回顾](https://www.zhipuai.cn/en/news/108)明确 07-04 是主论坛发言，CodeGeeX4 是 07-05 的另一场发布。 | 受阻 | 展位已有 All Tools API 不提供首发日期或新执行协议。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)和 Blog 2024 记录未见 07-04；API 论文游标 0、20、40，英/中文博客分别至 20、40，响应 `has_more=false`。 | 受阻 | 两语言实取条目不同，计数不能证明覆盖全部历史首发。 |
| SRC-BAIDU-ERNIE | [千帆官方更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)当日三类变更含 KTO 作业与数据导入、ERNIE Tiny LoRA 和配额/服务字段；[WAIC 回顾](https://cloud.baidu.com/news/news_bcd448b8-4739-47a4-8429-ab06eb40ba53)的企业开放属 07-05。 | 受阻 | 当日记录仅确认服务可用性，未恢复 [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)的历史日期段。 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/) 初代工作为 2025 年。 | 不适用 | 2024 窗内不把其他小米业务回填至此源。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)、[英](https://www.minimax.io/blog)技术目录均未回到目标时段；官网 07-03 展位预告列 07-04 论坛及随后展出；未找到当窗同版技术原件。 | 受阻 | 展示与预告不证明全新模型工件已公开。 |
| SRC-ARXIV | [当日原始公开列表存档](https://web.archive.org/web/20240704015357id_/https://arxiv.org/list/cs/new)的 New 406、Cross 41、Replacement 269 三段；按项目主题做题摘和定点精确版审阅，[停点](../_sources/daily-20240705/DISCOVERY.md)。 | 已检查 | 原始列表仅为当日 arXiv CS 公开面，不等作者站完整首发史。 |
| 表外：[KlingAIResearch/LivePortrait](https://github.com/KlingAIResearch/LivePortrait) | 同一家族的 arXiv v1 与作者仓初版推理代码/模型发行，发行日志标 07-04。 | 已检查 | 发行日志不证明本次运行过代码，当前仓也不等于当日快照。 |
| 表外：[InternLM XComposer](https://github.com/InternLM/InternLM-XComposer) | 07-03 公开的精确 release 已经实现窗口当初所考虑的视觉输入机制；07-04 技术正文补训练配置和基准，不把已在前日审过的家族增量再计一次。 | 已检查 | 日期及增量边界见[发现记录](../_sources/daily-20240705/DISCOVERY.md#日期处置与继续位置)。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [No Training, No Problem: Rethinking Classifier-Free Guidance for Diffusion Models](https://arxiv.org/html/2407.02687v1) | 2024-07-04 | 让同一模型用替代条件或错位时间步提供对照预测，改变不专门训练无条件分支时可选的引导路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定参考选择的可行性和质量／覆盖取舍，非无损 CFG 替代。 |
| [52B to 1T: Lessons Learned via Tele-FLM Series](https://arxiv.org/html/2407.02783v1) | 2024-07-04 | 在已有函数保持扩容方法上，新增超百亿级分段增长的实际训练轨迹与层复制选择，不用参数规模代替训练算力取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可行性个案而非同预算从零训练优势。 |
| [Efficient Training of Language Models with Compact and Consistent Next Token Distributions](https://arxiv.org/html/2407.02819v1) | 2024-07-04 | 把语料 n-gram 统计压成离线可读的小支撑辅助目标，改变逐次 one-hot 噪声与在线查询成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：短前缀正则与小模型预算条件。 |
| [Knowledge Composition using Task Vectors with Learned Anisotropic Scaling](https://arxiv.org/html/2407.02880v1) | 2024-07-04 | 按参数块学习任务向量系数，替代每任务一个全局尺度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)，同基座相加与尺度兼容的分责。 |
| [Control Flow Management in Modern GPUs](https://arxiv.org/html/2407.02944v1) | 2024-07-04 | 给出可用硬件轨迹检验的 warp 分歧／重汇合模型，让模拟不只重放固定路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Turing 受限建模，不是硬件公开规范或 LLM kernel 性能。 |
| [LoRA-Guard](https://arxiv.org/html/2407.02987v1) | 2024-07-04 | 区分只读共享基座的判别适配路径与原生成路径，改变端侧安全门的参数和发布预算；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限共享权重复用与跨域反侧，不替代独立准入及线上安全验收。 |
| [What Affects the Stability of Tool Learning?](https://arxiv.org/html/2407.03007v1) | 2024-07-04 | 按同一任务重复运行并分拆成功、无效工具选择与退出，量化探索预算的局部代价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#tool-与-skill-评测要把失败阶段拆开)。 |
| [Social Bias Evaluation for Large Language Models Requires Prompt Variations](https://arxiv.org/html/2407.03129v1) | 2024-07-04 | 用同例多提示比较准确率及偏差评分，给出排名与缓解方向不稳定的反例；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。 |
| [LivePortrait](https://arxiv.org/html/2407.03168v1) | 2024-07-04 | 冻结重绘主体后学习关键点空间的接缝和局部控制残差，改变实时条件功能需要重训或扩大生成器的选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定肖像分布上的条件控制分支。 |
| [How Does Quantization Affect Multilingual LLMs?](https://arxiv.org/html/2407.03211v1) | 2024-07-04 | 区分多语、位宽、任务及人工交互评价，反证英文自动分数可代表量化上线质量；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)，评估须绑定受影响人口与测量路径。 |
| [Planetarium](https://arxiv.org/html/2407.03321v1) | 2024-07-04 | 对同一规划问题分别验证结构、可解性与语义等价，并给出可解不等于任务正确的反例；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从成功层次定位输入接口与证明失败)。 |
| [LOGIC-LM++](https://arxiv.org/html/2407.02514v1) | 2024-07-04 | 把「修好后能跑」改为修前修后两份符号化结果的语义验收，再决定是否回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型判断不是语义证明，结果限两类逻辑题。 |
| [RLHF Can Speak Many Languages](https://arxiv.org/html/2407.02552v1) | 2024-07-04 | 用总样本数可比较的语言人口实验区分多语覆盖与样本规模对偏好优化迁移的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Aya 23 及模型裁判口径下的迁移实例。 |
| [Accelerating Distributed Optimization](https://arxiv.org/html/2407.02689v1) | 2024-07-04 | 把本地无通信步骤写成原变量内层求解，在可达对偶子空间得到通信轮数边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学边界不直接改变生产 LLM 并行配置。 |
| [ADFQ-ViT](https://arxiv.org/html/2407.02763v1) | 2024-07-04 | 按实际消费位置分别处理 LayerNorm 后的离群与 GELU 后的非对称分布，不用单一统一低比特格式；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 ViT 激活路径的漏斗与反侧。 |
| [GPTQT](https://arxiv.org/html/2407.02891v1) | 2024-07-04 | 用较高位宽中间目标隔离校准与低位二进制执行，反证权重 MSE 下降可独立承诺语言质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：位宽、矩阵形状和实现决定可迁移性。 |
| [Towards a Scalable Reference-Free Evaluation of Generative Models](https://arxiv.org/html/2407.02961v1) | 2024-07-04 | 以随机 Fourier 特征协方差代替大样本 Gram，把多样性代理的计算量与近似质量分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需固定嵌入、核和误差条件，不替代质量评估。 |
| [QDPO](https://arxiv.org/html/2407.03051v1) | 2024-07-04 | 让全精度/量化输出对提供量化感知偏好，改变只按语言损失验收量化的做法；2 + 2 + 2 = 6 | 标准完成 | 仅报告：回复对选择和评审条件限制纠偏范围。 |
| [Bunny-VisionPro](https://arxiv.org/html/2407.03162v1) | 2024-07-04 | 分开遥操控制、触觉反馈与示教质量，给出触觉并不自动增益下游策略的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定设备、示教任务与有限重复。 |
| [Divergent Chains of Thought](https://arxiv.org/html/2407.03181v1) | 2024-07-04 | 改变训练中候选推理轨迹的条件依赖，在一次生成内部消费前序轨迹；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分离序列组织、token 预算与自纠归因。 |
| [BACON](https://arxiv.org/html/2407.03314v1) | 2024-07-04 | 用对象、属性和关系的显式图作为多个下游视觉消费者的接口，分开语义覆盖与定位证明；2 + 2 + 2 = 6 | 标准完成 | 仅报告：结构化标注条件和有限跨任务结果。 |
| [Losing Visual Needles in Image Haystacks v2](https://arxiv.org/html/2406.16851v2) | 2024-07-04 | 重要修订：把视觉上下文性能退化的拟合从指数更正为对数，表值不变；不重复评分 | 深入完成 | 仅报告：退化现象保留，不把任一形状当通用 scaling law。 |
| [LACIE v2](https://arxiv.org/html/2405.21028v2) | 2024-07-04 | 重要修订：补人工信心评价按模拟听者分数分层取样及筛除规则，限制人评汇总所代表的样本；不重复评分 | 深入完成 | 仅报告：保受限抽样设计和未能核实的统计显著性，不将该人评外推部署。 |
| [When Benchmarks are Targets v2](https://arxiv.org/html/2402.01781v2) | 2024-07-04 | 重要修订：纠正 ARC-C 混合评分比较的基准和适用范围，不把局部低离散度解释成高准确率；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) 已要求把评分规则与完整比较对象绑定。 |
| [ObfuscaTune](https://arxiv.org/html/2407.02960v1) | 2024-07-04 | 将少量运算留在受信区，其余交给普通设备，区分容量、跨域通信和数值误差的代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两设备模拟及有限威胁模型，不据此采用实际隔离方案。 |
| [TheoremLlama](https://arxiv.org/html/2407.03203v1) | 2024-07-04 | 把自然语言证明引导嵌入形式训练数据，并将形式验证通过的证明作为下一轮上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：验证资格不等输入命题正确或等总预算优越，反例保留在报告。 |

## 4. 证据与知识整合

### [No Training, No Problem: Rethinking Classifier-Free Guidance for Diffusion Models](https://arxiv.org/html/2407.02687v1)

§4 的条件独立时边缘 score 恒等不是「把任意无关文本输入现有网络，就严格得到无条件 score」的证明；对已训练模型，随机条件、噪声等负支只是可测的代理。§5 以同一 noisy state 换一个时间步得到参考预测，插值解释有近邻近似条件。§6–7/Table 1–5 有 Stable Diffusion、DiT、EDM 等设置下 CFG、无引导、替代分支的 FID / precision / recall，TSG 的部分条件实验出现 precision 改善、recall 回落；两支前向成本不因免训练消失，也不从 FID 推导延时或所有语义条件等价。

### [52B to 1T: Lessons Learned via Tele-FLM Series](https://arxiv.org/html/2407.02783v1)

§3.1–3.3/Table 3–4 从 52.85B、102.3B 到 1083.74B，在已有 MSG 上对深度和宽度扩容使用接入 mask：初始不扰动旧函数，然后渐入新增结构；深度复制位置参照层输入/输出距离，但该指标只是作者用于选层的代理。§4 给出训练可行性而不是从零 1T 对照：两者训练预算与质量差不能据此归因，且作者明确未做完整 1T benchmark。§2 的样本精简结论属于 52B-Chat 的独立分支，较难推理没有随基本对话必然改善。原 52B 报告是 [2404.16645](https://arxiv.org/abs/2404.16645)，不是本稿；本稿 07-03 UTC 提交、本窗公开，后续权重上传不是本窗完成的发布。

### [Efficient Training of Language Models with Compact and Consistent Next Token Distributions](https://arxiv.org/html/2407.02819v1)

§3–4 区分原 next-token loss 与短前缀辅助 KL 项；相同前缀在语料中可有多个后继，CoCoNTs 存 top-r 统计，基于原观察到的 token 补长尾，期望匹配经验 n-gram 监督；不是对长上下文总体条件分布的无偏证明。§5.3/图 3 与 §5.4/表 2–3 分离在线 trie 查询、预处理、复杂度与质量，延长 WikiText-103 上的训练后，部分差距缩小。独立的 §5.6/Table 5 用 OPT-125M 跑 BabyLM，压缩相对 AllNTs 减少成本，仍比 NTL 花更多 wall clock。保留离线预计算与在线成本的取舍，不外推大规模 LLM 或训练最终最优点。

### [Knowledge Composition using Task Vectors with Learned Anisotropic Scaling](https://arxiv.org/html/2407.02880v1)

§2–3/Eq. 4 以同一预训练基座的参数差为坐标，每个向量按块学系数；相同大小的可训练系数并不代表所消费的全 task vector 也小。§4/表 1–2 在八套图像分类任务与 CLIP 的同验证设置内对照单尺度；§5–6 扩展至低数据、选块和 LoRA，§8 仍警告跨架构未解决、混合多向量增显存。Ch30 同基座坐标与尺度边界已承载这个决策，不把它推广成所有大模型的 checkpoint merge 默认值。

### [Control Flow Management in Modern GPUs](https://arxiv.org/html/2407.02944v1)

§V–VII 划开作者从可见轨迹拟定的指令语义和提出的 Hanoi 硬件模型；模拟能检验 warp 活跃线程与重新汇合，不等于读到了未公开内部实现。§VIII–IX/Tables II–III 用 Turing 配置和 Rodinia、图计算及 AlexNet/GRU/LSTM 等 workload 比较 trace 和仿真 IPC；Fig. 10 的 BFSD 明显偏差暴露了缺失的重汇合启发式，不能用总体平均掩盖。未观测大模型 kernel、实际端到端吞吐或 SLO，仿真差异不作为生产指标。

### [LoRA-Guard](https://arxiv.org/html/2407.02987v1)

§2/Fig. 1 复用 tokenizer、embedding 和冻结 backbone；生成禁用 guard adapter 并用原 LM head，判别启用 adapter 和独立分类 head。深审只限安全发布判断：§3/Table 1–2 在 TinyLlama、Llama2 与 Llama3 固定版本和两个 moderation 数据集上报告三次训练的 AUPRC 中位数／范围；独立 Table 3 的跨数据集迁移不对称，且两方向标签并合规则和样本基率不同。固定 taxonomy、需要权重访问、未做鲁棒训练，不支持通用风险防护。参数节约不等于判别不用前向、不会误拒或已在手机对比真实端到端预算。冻结原生成权重和最终系统仍可能拒答不矛盾。不摘录有害样本或绕过细节。

### [What Affects the Stability of Tool Learning?](https://arxiv.org/html/2407.03007v1)

§3–6/表 3–5 区分成功率、无效工具选择、退出率及步骤／温度预算；树式搜索在作者所测两套 benchmark 中可提高任务成功，同时近三倍 token，具体 DeepSeek 分支的无效选择还增加。§6 三次同配置重复可补出首轮失败任务；结论是一次试验不能定义部署稳定性，非应一律提高温度或重试。模型比较存在原生调用适配和解码设置差别，无真实副作用安全验收；Ch66 已分失败阶段及分母。

### [Social Bias Evaluation for Large Language Models Requires Prompt Variations](https://arxiv.org/html/2407.03129v1)

§3–4 在 BBQ 英文 gender 子集的 2016 道题及 12 个早期公开模型上，以同一用例分别改变指令、小幅格式、示例与去偏提示。表 5–7 的最大最小相关与逐题敏感性显示，few-shot 可减少部分逐题敏感，但不能抹平不同格式的比较波动；部分提示缓解的关联方向反转。它不度量全面群体公平，也不能把 benchmark 内提示关联当作个人行为因果。Ch66 已将提示、评分口径等作为完整评估对象的身份，而不是不可见默认值。

### [How Does Quantization Affect Multilingual LLMs?](https://arxiv.org/html/2407.03211v1)

§3–4 在 Command R 与 Aya 23 的各模型变体中用对应 FP16 作参照；W8、W4/GPTQ、W8A8 与不同模型的 NF4 不是同一干预，GPTQ/SmoothQuant 实验校准为 128 条英语样本。103B 的日语 W4-g 在内部提示的成对人评降幅较明显，但在 Dolly 切片并未同方向下降（表 7）；不能把某项自动分数和不同人评切片的下降相除当同一估计量。两组人评各按语言取 150 提示，限法、西、韩、日；§3.3 的模型裁判用同提示同生成对，有利于比较裁判协议，但并非自发请求样本。结论是部署验收要按目标语言、目标请求和量化配置分层，不是对所有非拉丁语言宣布同一等级风险。未用质量读数推导 kernel 延时。Ch66 的目标流量分布、测量路径与分层质量判定已覆盖这类验收边界。

### [LivePortrait](https://arxiv.org/html/2407.03168v1)

§3.2–3.3/§4 先训练源图重绘，再固定主体，仅训练隐式关键点上的少量接缝与局部控制参数；图 7–10 用有／无模块的观察示例说明其具体验收对象不是单个整体相似分。Table 2–3 在 TalkingHead-1KH 与 VFHQ 的自／跨主体重演比较，部分指标仍有反侧；RTX 4090 上论文数字是作者模型路径，不证明视频编解码、批量及交互延迟。作者[推理代码与模型发行记录](https://github.com/KlingAIResearch/LivePortrait)同为 07-04；合并一族，不声称已执行 artifact 或一般视频模型免费获得控制独立性。

### [Planetarium](https://arxiv.org/html/2407.03321v1)

§3–4/附录 A 给出共享 domain（动作集、转移函数）下的对象双射、初始/目标谓词图和目标补全规则，以区分语义结构相同和只存在一条计划；有占位对象时允许声明的目标置换，不替任意用户属性选择等价。§5 同一测试集上的三档指标是 parseable、solvable、semantically correct，GPT-4o 原稿分别 87.6%、82.2%、35.1%。验证器只涵盖作者的 Blocks World／Gripper、STRIPS 子集，不是一般 PDDL 的证明，更不能证明物理执行安全。Ch66 已分开协议成立、执行通过与需求满足的证据。

### [LOGIC-LM++](https://arxiv.org/html/2407.02514v1)

§3 以原题和新旧两个公式让模型比较，更差就弃修，不改 solver 的证明语义。§4/Table 1–2、Fig. 3 在 FOLIO 与 AR-LSAT 分开执行率与执行正确率；可执行但扭曲语义是要修的失败模式，不因另一个 LLM 同意就证明形式翻译正确。额外语义读与调用开销需要另计；不主张更长修复总更好。

### [RLHF Can Speak Many Languages](https://arxiv.org/html/2407.02552v1)

§2 先翻译 prompt，再让不同多语能力的模型在目标语言产生候选，避免所有回答仅逐字翻译；但奖励模型选出的劣答与翻译来源高度相关，不能把语言、多样性和风格胜率完全拆开。§3–4/Table 3–4 在 Aya 23 8B 把 EN-1、ML-5、ML-23 固定为 50K 后再做规模对照，未见训练偏好语言不等于预训练没见过；RLOO 与 DPO 还有在线 rollout、KL 及采样预算差。Dolly 翻译及模型裁判支持论文内迁移，§7 自述文化、方言和算力限制，不能替代对真实用户及低资源语言的上线验收。

### [Accelerating Distributed Optimization](https://arxiv.org/html/2407.02689v1)

§3–4/定理 5 与表 1–3：本地 primal SGD 更新本身不需与邻居交互，外层更新对偶变量；强凸光滑时对偶强凹只在耦合矩阵的 span（由初始化和更新保持，受非零奇异值控制），不是线性乘子在整个空间都强凹。通信轮数条件含内层求解精度和网络谱间隙；Catalyst 的结论仍有局部梯度样本量账，理论不说明比真实多 GPU AllReduce 更快，也不承诺深网非凸问题相同线性收敛。

### [ADFQ-ViT](https://arxiv.org/html/2407.02763v1)

§3.2–3.4 把 LayerNorm 后超阈值输入留高精度旁路，主体按 patch 量化；GELU 后改用移位 log2，并用 Attention 重建误差作模块校准。§4/Table 1–5 的 ViT、DeiT、Swin、SAM 对照衡量任务质量，表 5 支持所测模型上启用旁路的增益，不证明任何输入分布都必须用不同格式。不能把混合算术当成统一低比特执行，也不能以精度对照推出实际设备端到端吞吐。

### [GPTQT](https://arxiv.org/html/2407.02891v1)

§II、IV/Table V–VI 对照先线性保留中间位宽、再压成二进制编码与直接 GPTQ 变体，权重 MSE 更低的变体仍可能有更差 PPL；中间位宽与尺度搜索付预处理代价。§III/Table IV 的 A5000、batch 1、生成 128 token、3 bit 比较是特定 binary 执行路径，OPT-66B 质量与 OPT-30B 速度不能拼成同一收益；部分 fp16 基线还需 model parallel，不同设备/并发下重测。

### [Towards a Scalable Reference-Free Evaluation of Generative Models](https://arxiv.org/html/2407.02961v1)

§4–5/定理 2 以平移不变核的随机特征做样本协方差，而非直接对所有样本两两形成的 Gram 谱分解；固定特征维度时样本累积成本可线性扩展，维度与误差、样本数和低阶 Rényi 情形的有限维条件不能省。§6/Table 1 在 50K ImageNet 样本上比较核熵分数和随机特征近似，文本/视频还取决于选定嵌入；「无参考集」不等可评事实性、质量或真实分布覆盖。

### [QDPO](https://arxiv.org/html/2407.03051v1)

§3–4 分开权重误差、top-token 交换和生成质量；把同提示全精度与量化响应作为偏好对，用量化参照与 QAT 更新。理论条件对最优策略／序列选择有假设，不能认证实际采样到的 FP16 答案总更正确。§5/Table 1、4–5 以 W4A16 比较 RTN、AWQ、KD，与 MT-Bench PPL/裁判损失率及解码变体；质量修复有数据生成和再训练成本，不等免校准或实测系统加速。

### [Bunny-VisionPro](https://arxiv.org/html/2407.03162v1)

§3–4 区分手臂控制、重定向与给操作者的反馈，示教对照和触觉体验研究不在同一个采集条件。§5/Table 4–6 下游 ACT、Diffusion Policy、DP3 做空间和物体持出测试，小样本全任务成功低于子任务，新增触觉输入也不保证提升。§6 手指遮挡令控制更不稳定；不能将有限防碰撞控制与通用安全认证等同，不能把未参与原示教采集的触觉模块解释为其胜因。

### [Divergent Chains of Thought](https://arxiv.org/html/2407.03181v1)

§3–6/Table 2、6 让同一题多个链连续成序列而非当彼此独立训练样本，作者匹配题与链数量而非证实等 wall-time；第二条生成可见第一条，与独立多次采样不同。增加一条输出在若干原任务有效，手工只看已翻正的少量案例，不能把所有增益判成自纠、也不能授予相同输出预算下的优势。

### [BACON](https://arxiv.org/html/2407.03314v1)

§2–4/Table 3–5 把图像描述中的实体、属性、关系分到可消费的图结构，下游仍需外部定位模型来绑定真实区域。作者在 caption 取代图像的问答、有限人工图像生成对照以及 caption 人评观察覆盖差异；模型和人审共同生产的标注、接入检测/定位的增量费用都未消失。§6 并未实现可靠自动标注或普遍消除幻觉。此处只供多模态表示与证据接口理解，不把局部对象检测提升归因于图格式一项。

### [Losing Visual Needles in Image Haystacks v2](https://arxiv.org/html/2406.16851v2)

仅审更正影响的命题。相较 [v1](https://arxiv.org/html/2406.16851v1)，当窗 v2 摘要、§5、Fig. 4 与 Appendix D/Table 2–3 把 exponential 改作 logarithmic，所列拟合统计值未变；不能解释成新增数据。原试验在组合大图与多图交错两种输入中测无关图增多对 VQA 和字符识别的影响，部分所测模型/任务例外、另有拒答及采样形态混杂。保留不同格式下可出现干扰退化，不能把拟合优度当作对数规律在所有模型与序列长度成立的证据，也不援引 v1 指数描述。Books 不引入未验外推函数。

### [LACIE v2](https://arxiv.org/html/2405.21028v2)

仅审人评范围变化。相对 [v1](https://arxiv.org/html/2405.21028v1)，v2 §4.2、Appendix D.1 补充人工判断集合按模拟听者分数分 5 层抽样，以及注意力检查后的剔除；Table 2 此为 Mistral-7B-base 的配对子实验，错误接受数下降只是该实验观察，不是随机实际请求或多底座的人评总体因果。表注原文为 `p<0.5`，不可自动订正为 `p<0.05`，也不用星号支持常规显著性。§4 的模拟听者校准与 Appendix C 将弃答另分母的主体机制原已存在，不以本次修订重评初版。

### [When Benchmarks are Targets v2](https://arxiv.org/html/2402.01781v2)

只核修订影响的评价结论。相对 [v1](https://arxiv.org/html/2402.01781v1) Appendix A.16 笼统称准确率和稳定性优于 Symbols，v2 Appendix A.2、A.15、A.16 明确用原始 Cloze 作准确率差值基准，并限定只有部分模型超过该基准；Hybrid 相对于 Symbols 的离散度有升有降，所列 11 个模型中只有 4 个下降。A.16 数值两版相同，是同一零样本 ARC-C 对照的口径澄清，不是新的模型实验。MMLU 的 A.13–14 也显示降低逐科目相对离散度可伴随准确率下降，不能据此通用推荐一个 scorer。Ch66 已将评分风格、比较基线和稳定性测量纳入评价身份。

### [ObfuscaTune](https://arxiv.org/html/2407.02960v1)

§2 假定诚实但好奇的云方；把原始数据和部分层的运算留在受信区，普通加速器处理经变换的中间表示。不同分割改变受信容量、跨域传输与数值误差预算。§3 的两个 GPU 是受信区模拟，Table 1 比较 GPT-2 系列 LoRA 微调；OBQA 上 GPT2-Large 的测试准确率从普通微调的 35.0% 到受信分工方案的 32.2%，不是所有切片无损。Table 2 的矩阵条件数对照只在 GPT2-Small/WebQs；实测跨设备有额外运行成本，未验证实际硬件隔离、恶意宿主、侧信道或跨架构生产部署，也没有同配置密码学对照。只保留有条件的运算分工，不沿用作者的通用保密保证或跨论文耗时对比，不写入 Books。

### [TheoremLlama](https://arxiv.org/html/2407.03203v1)

§2 先把自然说明与可检查的 Lean4 文本配对、按证明长短和上下文分组训练；运行时将 Lean 验过的结果作为同一任务集下一轮的示例。§3.1 已给自然语言证明、Lean 命题和人工设定的 imports，不是自主发现或形式化定理；§3.4/Table 2 去除训练侧自然引导的对照仍在测试时提供自然证明，限首轮及默认示例。Table 1 的模型内迭代累计结果不等一次生成或相同端到端成本，摘要和表内 GPT-4 对照数字的 split 对应不一致，不引用排名差。形式系统只验证所给形式命题在已有环境下的证明，不能认证原自然问题和翻译等价；不改变 Books 的验证权限判断。

## 5. 缺口与下一步

本窗终态保留项不支持正面证据、Books 或无遗漏断言：Anthropic Research、Google Research/DeepMind 论文、Meta/FAIR、Z.ai、Seed、ERNIE 技术档和 MiniMax 的 07-04 历史档不齐。各主站、能夹住窗口的目录、具名原件和项目补检见 §2；没有恢复覆盖目标日的旧目录/API 或可直接定日的同版作品。得到带日期的原机构切片或具名原件后只重开相关源及材料。用户暂停的来源、材料与主题不在本次范围。

## 6. 复核

复核者：主智能体（初稿 23 项的非作者）；jul05_post（后补 3 项的非作者）

结论：通过

按 14 个每日来源核查落点和范围，并把目录缺口与真实无命中分开。两轮共核 26/26 候选与其 arXiv 新稿/替换身份、证据、评分和 Books 处置；定点复核 Meta 早期披露、XComposer 07-03 工件、ProSparse、Adam-mini、Jamba 和 DistiLLM 等重点排除。核出排行修订的精确反侧、TheoremLlama 早期 README 与技术正文并非同一事件、ObfuscaTune 受信区模拟的局限；纠正量化人评两个切片不共向、LoRA-Guard 表号及 Hanoi 的反例。Ch30 与 Ch66 已有具体内容承载所采命题，不因论文入选新增段落。未复现实验，也未浏览全部宽榜正文；§5 保留项仍隔离。

机器检查：V3 格式、一致性、本地引用及 `git diff --check` 通过；机械通过不授予语义验收。
