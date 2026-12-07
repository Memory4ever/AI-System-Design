# Daily Research — 2024-04-04

**规范：** V3
**窗口：** 2024-04-03 ～ 2024-04-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:34:04+08:00

## 1. 结论

本窗最值得保留的是三种**选择粒度**：FFN 可以按请求选一次解码子网，不必在全局剪枝和逐 token 选择之间二选一；递归生成数据可以保留跨代 corpus，不必让旧样本随 checkpoint 一起换掉；多模型 serving 可联合安排驻留与阶段运行，不必为每个模型固定独占一套 GPU。以上三点已落到 Ch16、Ch27、Ch56，均保留效果反侧和可回退基线。

本窗 30 个候选家族已完成证据审阅与独立复核（三处整合、其余仅报告），包括 23 个论文首版家族、6 个重要修订家族和 1 项表外发布。原榜是发现输入而非候选数。其余证据主要补充预算、评估与版本边界：固定 denoiser 预算不等部署成本；有效长上下文不等声明容量；IsoBench 的 v2 表值不能倒写成 v1。网站缺口与未证明的技术主张见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及[官方 RSS](https://openai.com/news/rss.xml)切北京 04-02～04-05；目标日无 feed 条目，Harvey 与 fine-tuning API 原文分列前后 | 已检查 | 无；RSS 不视作全站历史备份 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及 [Alignment News](https://www.anthropic.com/news?subjects=alignment)；核 04-02 可靠性原帖及前后公开卡片 | 已检查 | 无；未展开窗外操作性材料 |
| SRC-GOOGLE-AI | [DeepMind Blog p9](https://deepmind.google/blog/page/9/)、[p8](https://deepmind.google/blog/page/8/)及 [Google Research Blog](https://research.google/blog/)的 3/4 月边界，另由公告精确回核同窗 Google Research 作者稿及 SAFE 修订 | 已检查 | 发现范围限技术条目与本窗有界主线，不把机构论文索引当历史日历 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)与 [Blog p8](https://ai.meta.com/blog/?page=8)的 SceneScript/OpenEQA 邻界，另查限定日期的模型、训练、系统技术帖 | 已检查 | 无其他具名窗内主线原帖；不声称全年目录完整 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/)及 32B 官方正文，精确检查 [base](https://huggingface.co/Qwen/Qwen1.5-32B/commits/main) 和 [chat](https://huggingface.co/Qwen/Qwen1.5-32B-Chat/commits/main) 的附权重树与时间 | 已检查 | 技术文北京 04-02；本窗只见 base 文件提交，chat 文件提交归北京 04-04 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新日志](https://api-docs.deepseek.com/updates/)旧端、DeepSeekMath 至 V2 的具名官方入口 | 受阻 | 不能重建 04-03 的技术目录 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)旧端、[GitHub 官方组织](https://github.com/MoonshotAI)截止 04-03 的仓目录及当日提交定点查询 | 受阻 | 可回的代码路径不代表当日平台和研究公告，见 §5 |
| SRC-TENCENT-HUNYUAN | 本批明确暂停；未查询 Research、GitHub 或等价入口 | 受阻 | 未获恢复授权，不计为已覆盖 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、“全部”列表、[发布说明](https://docs.z.ai/release-notes/new-released)，以已知 GLM-4 / CogView3 原件核边界 | 受阻 | 目录没有可逐日恢复的历史段 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)与 [Publications](https://seed.bytedance.com/en/public_papers)原 API：2024 论文页 token 0/20/40、博客 0/20 至无下一页；实返无 04-03 | 受阻 | 实返 47/52 与 2/31，缺失记录不列为已排除 |
| SRC-BAIDU-ERNIE | [ERNIE 技术入口](https://ernie.baidu.com/blog/zh/)与 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)，季度原件只核历史边界 | 受阻 | 可见目录不覆盖，季度说明不能定位到日 |
| SRC-XIAOMI-MIMO | [MiMo Paper](https://mimo.xiaomi.com/)与[首代仓](https://github.com/XiaomiMiMo/MiMo)、2025-05 技术报告 | 不适用 | 此来源世代尚未在目标时点公开 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimax.cn/blog)、[Agent Tech Blog](https://code.minimax.io/docs/techblog)和组织旧仓定位 | 受阻 | 当前公开入口未恢复目标日历史档 |
| SRC-ARXIV | [04-03 官方 CS 公告原榜归档](https://web.archive.org/web/20240403154441id_/https://arxiv.org/list/cs/new)三组至页底；按主线限域、跨组去重、处理修订，停止和分层排除见 [DISCOVERY](../_sources/daily-20240404/DISCOVERY.md) | 已检查 | 不作全学科召回声明 |
| 表外：[Stability AI](https://stability.ai/news-updates/stable-audio-2-0) | 只核 Stable Audio 2.0 的技术发布、原始序列化日期及后出的 Audio Open 边界 | 已检查 | 未公布决定性归因试验 |

按需检查未出现本窗需启动的会议/套件/重大框架 release；[MLPerf Inference v4.0](https://mlcommons.org/2024/03/mlperf-inference-v4/) 仅核 03-27 边界。未扫每周来源，未打开暂停的 OpenReview 路径。不把补检搜索及论文提交日期升级成首发证据。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [NeuroPrune](https://arxiv.org/html/2404.01306v1) | 2024-04-03 | 用拓扑冗余而非只按单头强度找可删注意力头；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不同模型/硬件未证可普用 |
| [LLaVA-Gemma](https://arxiv.org/html/2404.01331v1) | 2024-04-03 | 小模型组合中消融连接器预训、视觉塔和语言塔，检验升级部件不必然增益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部塔组合 |
| [MLFS：Efficiently Distilling LLMs for Edge Applications](https://arxiv.org/html/2404.01353v1) | 2024-04-03 | 共享 supernet 切多个宽度，验证 encoder、decoder 可裁剪性不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限子网选择 |
| [GRIFFIN：Prompt-prompted Mixture of Experts](https://arxiv.org/html/2404.01365v1) | 2024-04-03 | 用 prompt 激活为单请求选定 FFN 子网，折中全局剪枝与逐 token 路由；3 + 2 + 2 = 7 | 深入完成 | 整合 · MODEL-FFN · [Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md) |
| [Bigger is not Always Better](https://arxiv.org/html/2404.01367v1) | 2024-04-03 | 把 denoiser 大小与采样步数按有限推理预算共同选型；3 + 2 + 2 = 7 | 深入完成 | 仅报告：归一化成本曲线未替代实际服务边界 |
| [Is Model Collapse Inevitable?](https://arxiv.org/html/2404.01413v1) | 2024-04-03 | 区分累计历史与全量替换两种 corpus recurrence；3 + 2 + 2 = 7 | 深入完成 | 整合 · TRAIN-DATA · [Ch27](../../../../books/part-04-training-system/27-data.md#递归合成语料要先分清-corpus-recursion-与-parameter-recursion) |
| [PAPEFT](https://arxiv.org/html/2404.01430v1) | 2024-04-03 | 将证据位置作为训练干预，而不只是推理时把它移到开头；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据任务上的有限位置干预 |
| [TraveLER](https://arxiv.org/html/2404.01476v1) | 2024-04-03 | 从一次性抽关键帧变成按已收集证据重选时刻与追问；2 + 1 + 2 = 5 | 标准完成 | 仅报告：冻结模型的局部 QA 证据循环 |
| [Agreement-on-the-Line](https://arxiv.org/html/2404.01542v1) | 2024-04-03 | 随机性来源影响一致性代理能否估计无标签 OOD 性能；3 + 2 + 2 = 7 | 深入完成 | 仅报告：具域条件的聚合估计器，不作无标签验收 |
| [Transformer Depth on Sequence Learning Tasks](https://arxiv.org/html/2404.01601v1) | 2024-04-03 | 将单层读出和跨层组合在构造任务中区分；2 + 1 + 3 = 6 | 标准完成 | 仅报告：不能外推任意推理最低层数 |
| [Cross-modal and Cross-lingual Retrieval Systems](https://arxiv.org/html/2404.01616v1) | 2024-04-03 | 用文本多语预训迁移到语音/文本双塔，测试跨语监督缺失边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：词表/骨干与音频配对共同作用 |
| [Asymptotics of Language Model Alignment](https://arxiv.org/html/2404.01730v1) | 2024-04-03 | 约束条件下比较推理期选择与显式 KL 对齐的渐近代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论受限于独立 token 与可加奖励 |
| [Octopus 家族：v2](https://arxiv.org/html/2404.01744v1) | 2024-04-03 | 从固定输出格式约束推进到固定工具集合的词元绑定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：闭集工具版本耦合，不等开放发现或授权 |
| [Accelerating Transformer Pre-Training with 2:4 Sparsity](https://arxiv.org/html/2404.01847v1) | 2024-04-03 | 将可转置 mask、稳定性和实际训练 kernel 合同一起测量；3 + 2 + 2 = 7 | 深入完成 | 仅报告：GPU 稀疏流水与有限训练配方 |
| [TextNorm](https://arxiv.org/html/2404.01863v1) | 2024-04-03 | 以语义反例校准图文 reward，检验代理过优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该奖励/训练组合的人评取舍 |
| [MuxServe](https://arxiv.org/html/2404.02015v1) | 2024-04-03 | 对资源冷热不均的多个模型联合选共置组、分阶段给算力、共享 KV 容量；3 + 3 + 2 = 8 | 深入完成 | 整合 · INFER-SCHEDULING · [Ch56 Routing、Placement 与 Autoscaling](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) |
| [Vectorized Contexts](https://arxiv.org/html/2404.02022v1) | 2024-04-03 | 用独立编码器与 cross-attention 扩大可消费检索上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：新增编码和读入不是免费窗口 |
| [Transformers as Transducers](https://arxiv.org/html/2404.02040v1) | 2024-04-03 | 用可组合 string transduction 表达力区分位置与前缀运算；2 + 1 + 3 = 6 | 标准完成 | 仅报告：理论实现不等一般模型习得 |
| [Long-context LLMs Struggle with Long In-context Learning](https://arxiv.org/html/2404.02060v1) | 2024-04-03 | 增加示例覆盖与标签空间后检验真正利用能力，分开容量和效果；2 + 2 + 3 = 7 | 深入完成 | 仅报告：部署窗长不从一套极端标签任务设阈值 |
| [Eurus / UltraInteract](https://arxiv.org/html/2404.02078v1) | 2024-04-03 | 在同题内记录多条轨迹和偏好树，区分 margin 与所选样本奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练语料、基础模型及 evaluator 有界 |
| [CameraCtrl](https://arxiv.org/html/2404.02101v1) | 2024-04-03 | 将相机轨迹与文本/视觉条件拆开，冻结生成基座作受限对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相机控制非动作条件世界模型 |
| [ViTamin](https://arxiv.org/html/2404.02132v1) | 2024-04-03 | 相同图文训练协议比较 CNN–Transformer 混合与纯 ViT 图像塔；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同协议结果和跨配置 headline 分开 |
| [Iterated Learning / IL-CLIP](https://arxiv.org/html/2404.02145v1) | 2024-04-03 | 通过交替重置训练检验组合性是否能由信号协议的可学性改善；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定负例与检索口径 |
| [FasterViT v2](https://arxiv.org/pdf/2306.06189v2) | 2024-04-03 | 重要修订：扩至其他硬件和下游读出，测试吞吐折衷的适用面；不重复评分 | 深入完成 | 仅报告：分类吞吐不是部署承诺 |
| [Continual Fine-tuning and Forgetting v3](https://arxiv.org/html/2308.08747v3) | 2024-04-03 | 重要修订：扩展遗忘的测量端点及旧指令数据混入对照；不重复评分 | 深入完成 | 仅报告：未隔离所有配方/架构混杂 |
| [On Retrieval Augmentation v2](https://arxiv.org/html/2311.09615v2) | 2024-04-03 | 重要修订：把过规格前缀反例扩到 GPT-3.5，并收窄末层解释；不重复评分 | 深入完成 | 仅报告：附加边界不扩成通用 RAG 优势 |
| [In-Context Sampling v2](https://arxiv.org/html/2311.09782v2) | 2024-04-03 | 重要修订：扩大 ICS 的模型和任务对照，补足何时重复提示不划算；不重复评分 | 深入完成 | 仅报告：所测任务和 prompt 投票策略 |
| [DiffiT v2](https://arxiv.org/pdf/2312.02139v2) | 2024-04-03 | 重要修订：在固定评估次数下补 denoiser 算量与质量比较；不重复评分 | 深入完成 | 仅报告：对照不等实际系统加速 |
| [IsoBench v2](https://arxiv.org/pdf/2404.01266v2) | 2024-04-03 | 重要修订：文本模型比较表值发生变化，不能用 v1 数字计算表示差；不重复评分 | 深入完成 | 仅报告：[原版](../03/README.md)归档不动 |
| [Stable Audio 2.0](https://stability.ai/news-updates/stable-audio-2-0) | 2024-04-03 | 以较强音频压缩和 DiT 支持更长生成的新设计披露；2 + 1 + 2 = 5 | 标准完成 | 仅报告：没有独立质量和组件归因证据 |

## 4. 证据与知识整合

### [NeuroPrune](https://arxiv.org/html/2404.01306v1)

v1 方法与 Figs. 4–6：先通过稀疏化再按头间冗余决定删除，区别于只按头自身强度排序。对 BERT/T5/OPT 的 GLUE 与翻译等报告了不同稀疏度下的时间和质量；某些任务只持平或变差，训练时间比较是达到所测稀疏配置的代价，不是从零预训练大型 LM 的可比倍率。参数稀疏也不自动让现有 dense kernel 跳算，因此仅保局部 baseline 选择。

### [LLaVA-Gemma](https://arxiv.org/html/2404.01331v1)

v1 Table 1/Fig. 1：Gemma 2B/7B 和 CLIP/DINOv2 对照中，略过 connector 预训练在 GQA/POPE 有明显反侧，在其他读出中有不显著或例外；换视觉塔、加大语言塔都不是统一正收益。外部同规模模型是自报表值，不能由框架配方和中等任务分数认证端侧延迟或判定某塔普遍优越。

### [MLFS：Efficiently Distilling LLMs for Edge Applications](https://arxiv.org/html/2404.01353v1)

v1 supernet 方法和 encoder/decoder 实验：多阶段低秩微调支持从共享权重切出多个宽度，避免对每个目标尺寸从头独立制备。CodeLlama 7B-Python 的 4.5/5.3/6B 子网与 encoder 的减幅/任务不同，Table 2 的 HumanEval 随训练样本增多可改善不代表可按同率裁剪 decoder。共享制备费用与设备延迟应分评。

### [GRIFFIN：Prompt-prompted Mixture of Experts](https://arxiv.org/html/2404.01365v1)

v1 §§4.1–4.2 将 prompt 中每层 FFN 的相对激活沿 token 汇聚，用一次选择决定后续 decode 取哪些通道；同序列复用，不改 prefill 为 sparse，FFN 通道不是独立训练专家。§5/Tables 1–3 用固定宽度的 magnitude 剪枝作对照。作者单 L40、HF、FP16、batch 1，在合成固定 P/G 的 **生成段**以 50% FF 稀疏度测得 Llama 2 13B 最多 1.25×，不可外推到端到端 SLO、多个不同子网请求的合批或常驻显存。Ch16 已写入“每个请求只选一次”及切换主题、合批失败时回退 dense 的权衡；实际段前接稀疏执行、后接静态/动态分责。

### [Bigger is not Always Better](https://arxiv.org/html/2404.01367v1)

v1 Table 1、§§3.3–3.6：39M～5B 是同族 U-Net denoiser；比较同归一化单次 GFLOPs × 采样预算的 COCO FID/CLIP 曲线，小网在低预算内可以做更多步，但充裕预算、高频细节和部分下游读出较大网占优。FP32、64×64×4 是单步计 FLOPs 口径，不计文本塔和 VAE；没有可用于线上承诺的实际并发、分位时延或 SLO。不同 sampler、下游和蒸馏只扩作者比较范围，[后继 v2](../../12/12/README.md)另有 CFG 控制，本日不倒灌那份结果。Ch24 已区分模型容量、采样误差和步数，本稿 v1 只保同族有限操作点，不作为新的部署规则。

### [Is Model Collapse Inevitable?](https://arxiv.org/html/2404.01413v1)

v1 §2.2/Fig. 2：在线性回归、精确拟合和指定生成噪声下，仅保上一代的训练池与全量累积得到不同误差递推；后者有界不等于误差为零或一致估计。§3.1/Figs. 3–4 在 9M GPT-2、12/42/125M Llama2 类小模型/TinyStories 重初始化时复现两方案方向差，初始 TinyStories 本身由较强模型生成，不是新鲜的人类数据，且累计方案每 epoch 梯度步更多；有限验证损失不等尾部、真实来源或等预算保证。Ch27 实际补到 corpus/parameter 分责之后，保持 anchor、历史样本和预算三项可分验收，不处理暂缓的科学应用。

### [PAPEFT](https://arxiv.org/html/2404.01430v1)

v1 Tables 2–4：将相关文档换位置采样，联合 prompt tuning、位置编码或 LoRA 变体，在 LongChat/Vicuna 13B 的 recommendation/link prediction 上比较准确率和位置波动。迁移到任意上下文长度、领域任务或更稳健检索还缺对照；不能把较平坦的 attention 解释为因果贡献。

### [TraveLER](https://arxiv.org/html/2404.01476v1)

v1 方法与 NExT-QA、STAR、Perception Test 对照：帧问答结果积累为证据，控制器判断是否已足够，缺信息再选帧，与固定均匀抽帧不同。报告收益包含多轮外部模型调用，不能由准确率单独决定时延；证据够不够仍是模型判断，不能当真实时间定位或视频完整性证明。

### [Agreement-on-the-Line](https://arxiv.org/html/2404.01542v1)

v1 §§2–5，Figs. 1–3、Table 2：指标不是“多数同意即正确”，而是在试验分布上比较模型间 agreement 与 ID/OOD accuracy 的拟合斜率、截距，再用此规律估计聚合 OOD 表现。相同基础模型轻量适配时，随机分类/跨度 head 比样本顺序与子集变化更常产生能匹配的趋势；跨基座也是另一组能产生差异的受限对照。存在连基本 accuracy 线性趋势都缺失的 shift；即便较可靠的 head 分支上误差仍明显，训练多个评估模型和校验目标域需要预算。无 schema、目标域标签或外部校准不批准用这一读口接管既有部署 Gate。

### [Transformer Depth on Sequence Learning Tasks](https://arxiv.org/html/2404.01601v1)

v1 §§5–6/Figs. 2–3：刻意构造的取值、模板泛化与 contextual generalization 测试，在特定输入编码与受限模型中给单层反例和两层权重存在性；更深模型在部分组可组合中间操作。存在构造不证明训练必得该权重，更不说明现实语言任务至少需要固定层数。

### [Cross-modal and Cross-lingual Retrieval Systems](https://arxiv.org/html/2404.01616v1)

v1 Tables 1–2：用 PaLM 2 初始化语音/文本两侧，在 CoVoST-2 的 21 种语言做配对训练、FLEURS 的 102 种语言做语音转录检索；R@1 好于 mSLAM 的比较不只改变语言覆盖，还改变模型、预训和任务条件。检索选对候选转录与任意音频生成可靠转录不同，不能用总语种数作通用覆盖承诺。

### [Asymptotics of Language Model Alignment](https://arxiv.org/html/2404.01730v1)

v1 最优 KL 分支用指数倾斜构造，Best-of-N 用原分布采样再选最高奖励；其等价论证使用 memoryless token、线性可加 reward、长度增长和配套选择规模，比较的是相应归一的期望 reward/相对熵行为。它不认证有限 N 的延迟/等效果，不能省略多次生成和 reward 调用去替换实际 RLHF。

### [Octopus 家族：v2](https://arxiv.org/html/2404.01744v1)

[01549v1](https://arxiv.org/html/2404.01549v1)做端侧 API 数据微调及 conditional masking 保持格式；[01744v1](https://arxiv.org/html/2404.01744v1)方法、Figs. 2/4/5 把有限已知 API 身份映成特有 token，使工具描述的读入成本部分搬到微调和部署期词表/映射管理，仍必须验证参数、未知请求与执行权限。2B 与 Llama 7B+RAG/远程模型榜同时换上下文和框架，不按 headline 延迟推生产 SLO。HF 有早期权重/卡片 commit，不是同核心论文；本条是两件同窗论文事件、一份候选家族。

### [Accelerating Transformer Pre-Training with 2:4 Sparsity](https://arxiv.org/html/2404.01847v1)

v1 §§3–6/Tables 7–8：前向与输入梯度都要可转置 2:4 mask；权重梯度另用稀疏估计，对 mask flip rate、对被 mask 的梯度衰减和末段 dense 恢复分别做评价。单 RTX3090 的 FP16 混精 GPT-2 训练表最多约 1.2×，小于单个 FFN 或 sparse tensor core 峰值；加大 batch 时内存瓶颈可压低收益。结论是同时计 mask search、转置、反向和恢复段，不能由 sparse GEMM 峰值替代参照；配方与硬件有界，不另写一般训练章。

### [TextNorm](https://arxiv.org/html/2404.01863v1)

v1 Figs. 2–6/Tables 1–3：用同一图像与语义对比 prompt 的评分响应修正原奖励，再测同一基础 Stable Diffusion v2.1 的 SFT/RL 路径；部分人评图文对齐胜出，RL 的图像质量有反向代价。胜率、排序相关及奖励幅值不同，LLM 产生的 contrast 和多评估器可一同引入偏差与成本，不能从较好的代理直接批准更强优化。

### [MuxServe](https://arxiv.org/html/2404.02015v1)

v1 §3/Fig. 4：按模型流量和并行约束放置，组内按 prefill/decode 分批分 SM；同模型共置阶段共享其那套权重，多模型共享统一的 KV block 空间（按 head 粒度分配），不是共用 KV 值。§4 在 4×8 A100 80GB、合成 skew/rate 与重放缩放的 ChatLMSYS workload 对照 vLLM 空间隔离与自建时分基线。Fig. 5 的吞吐、99% SLO 可接纳流量是不同指标，严格 SLO 下共置干扰有反侧；绝对尾延迟不从相对 SLO scale 推得。Ch56 实际落在 placement/模型模板之后、chain capacity 之前，明确同卡共享资源的代价与专用副本 fallback。

### [Vectorized Contexts](https://arxiv.org/html/2404.02022v1)

v1 §§2–3：小编码器产生支持向量，decoder 对压缩表示作 cross-attention；用 held-in/held-out 问答和 ICL 对照检验覆盖更多检索内容，不能等同把所有原 token 放进原模型窗口。编码、额外 cross-attention、丢失精确引用及域外适配仍需独立验收。

### [Transformers as Transducers](https://arxiv.org/html/2404.02040v1)

v1 三层 RASP 结果区分布尔序列操作、位置读写、前缀求和，证明的是带掩码 average-hard attention 与形式语言模型的模拟关系。表征中允许的算子、长度/精度和逐步生成是边界，既非普通 softmax 神经网络学得该算法，亦不表示上线模型拥有对应任务可靠性。

### [Long-context LLMs Struggle with Long In-context Learning](https://arxiv.org/html/2404.02060v1)

v1 §§3–4/Figs. 1–4、Table 7：六套极端标签分类（28–174 类），将输入样例、类别难度与上下文长度分段分析。难任务 Discovery 接近零，TacRED 按类聚集 vs 散布示例改变模型的尾部标签倾向。由于 shots、标签集合及难度和 token 数联动，且部分模型的上下文支持不等，不能照录发现渠道早期摘要的“20K 崖”作因果阈值；这是长 ICL 读出设计的局部负证据，不另代 Ch22 部署窗口说明。

### [Eurus / UltraInteract](https://arxiv.org/html/2404.02078v1)

v1 Figs. 2–5/Tables 3–5：同题可有不同推理链，环境读出和 critique 给局部分支信号，偏好对可进入 SFT/排序训练。比较中某些 preference 损失即使拉开 chosen–rejected margin，chosen 的绝对隐式 reward 仍下滑；算法、外部验证、数据与基座联动，不能授通用替代 DPO，也不能由端点榜分证明每一步真实正确。

### [CameraCtrl](https://arxiv.org/html/2404.02101v1)

v1 Fig. 2、Tables 1–3：把相机轨迹表示经独立 encoder 注入冻结视频扩散底座的时间层，比较 camera error 和训练数据姿态/外观分布；不同数据的多样性和近目标外观同时变化，不能把差异全归一项。可控视角的短片不是持久 3D 状态或能响应物理动作的模拟。

### [ViTamin](https://arxiv.org/html/2404.02132v1)

v1 §3/Fig. 3、Tables 2–4：图像塔前两段 MBConv、后一段 Transformer，按同 OpenCLIP/DataComp、相同网格 token 比较 ViT-L/14；这一对照只支持混合方案在该评估中的可行性。更高分辨率、不同尺寸/训练条件的 EVA 等横比没有同一总成本，不能由 ImageNet 零样本分数推通用上线延迟。

### [Iterated Learning / IL-CLIP](https://arxiv.org/html/2404.02145v1)

v1 §§3–4/Tables 1–2：通过迭代重置配合共享 codebook 改变两塔继续对齐的难度，按 CC3M/CC12M 的组合性检索与零样本分类分评。IL-CLIP 和 Codebook-CLIP 的比较有助拆出重置分支，但不是证明文化传递天然产生组合语法；人工负例、重训次数、零样本分类和跨域下游不共用结论。

### [FasterViT v2](https://arxiv.org/pdf/2306.06189v2)

[v1](https://arxiv.org/pdf/2306.06189v1) 已有局部特征与全局 carrier token、分类及检测/分割；v2 对本窗有效增量在补充材料 Table S.6/Figs. S.5–S.9 的 FPN 下游比较及 V100、TITAN RTX、A6000、Intel CPU 和 Jetson Nano 工作点。分别绑定图中的设备、分辨率和实现条件，不能拿 A100 batch 128 折衷线代表 CPU 或 edge，更不能把目标检测和分类吞吐共算。机制未改，不改 Books。

### [Continual Fine-tuning and Forgetting v3](https://arxiv.org/html/2308.08747v3)

只比与 [v2](https://arxiv.org/html/2308.08747v2) 有关的 §§4–5、Tables 3–5/Figs. 6–7：v3 新列 Bias 的 forgotten gap 并补报告从通用 instruction-tuned 与非 instruction-tuned 起点、混入旧指令数据的反侧。Bias 端点在旧能力下降时不必同向，历史任务改善也不保证新任务获益。配方与基座历史不可视为相同，未证明参数越大普遍遗忘更严重，不改著作中的数据回放与独立旧能力检验。

### [On Retrieval Augmentation v2](https://arxiv.org/html/2311.09615v2)

[v1](https://arxiv.org/html/2311.09615v1) 把部分 kNN 增益与末层 MLP hurdle 相联系；v2 §§3–4 将 softmax 投影检查和过规格前缀分开，附 Macondo-Conv/GPT-3.5-turbo 反例，移除把最后 MLP 写成独立瓶颈的强解释。图 2 是有限合成人名/多属性构造与闭源 API 训练，去掉限定词能改变泛化也不说明所有检索对知识有同一因果效应；不改 Books 在库候选和新知识权限。

### [In-Context Sampling v2](https://arxiv.org/html/2311.09782v2)

比较 [v1](https://arxiv.org/html/2311.09782v1) 与 v2 §4/ Fig. 2/Table 1：保持“从同一 demo 候选构造多个提示并投票”的核心，扩大基座/题库对照，新增 Mixtral，并保留 Flan-T5 的有限效果，说明增加 prompt 次数并不单调改善。不同策略的候选检索、额外调用与 prompt 边际贡献不等算力；只采用相较首版的评估边界。

### [DiffiT v2](https://arxiv.org/pdf/2312.02139v2)

[v1](https://arxiv.org/pdf/2312.02139v1) 已有 time-conditioned attention、ImageNet FID 和 CIFAR/FFHQ 对照；v2 新 §5.7/Table 9 给同 ImageNet-256、同 NFE 与 global window 下的参数/FLOPs/FID 对照，另补 §5.8 的 guidance 敏感性。该表并未做同数据、同训练预算只换单一模块的实测成本控制；静态 FLOPs 与硬件、批次、端到端时延各异，采用为评估边界，不改 Books。

### [IsoBench v2](https://arxiv.org/pdf/2404.01266v2)

逐页匹配 [v1 PDF](https://arxiv.org/pdf/2404.01266v1) 与 v2 PDF：Table 1 的 Mixtral-8x7B 文本基线总平均由 39.8 改为 57.2，四个细分文本条目及附表一行亦改；Mixtral 没有对应图像成绩，其他模型的图像列未变。该表补正不重新定义任务，不撤回同题跨表示对照；原文未说明为何改值，不将差值归因于新的训练或重测。

### [Stable Audio 2.0](https://stability.ai/news-updates/stable-audio-2-0)

4 月 3 日发布 Research 小节披露：原始立体声先经更强波形压缩，再以 DiT 代替 1.0 的去噪 U-Net，面向更长时间组织；44.1 kHz、最长三分钟和配套输入是厂商能力说明，不是独立质量对比。没有 codec/DiT 各自贡献、冲突反例或端到端可重复成本，GPU、精度、batch、并发、SLO、评价人群均未披露。许可范围和上传匹配机制只作为产品边界，不证明完整性或对权利风险的覆盖；后来的 Audio Open 训练集/条件不同，不能拿它的指标补齐 2.0。仅处理长音频表示与技术披露。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。没有尚可执行的窗内待办。

- **本窗隔离的机构目录缺口**：[DeepSeek](https://api-docs.deepseek.com/updates/)、[Moonshot](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[百度 ERNIE](https://ernie.baidu.com/blog/zh/)、[MiniMax](https://www.minimax.io/blog)现存入口未提供 2024-04-03 当日的完整相关技术目录；已做具名原件和可用仓的定点恢复，不能由当前空结果认证零命中。只在取得历史同日目录/公告、带日期的作者正文或可定位的新原件时重开相关源切片。
- **Seed 原 API 计数差额**：论文返回 47/52、博客 2/31，无法确认未返卡片的日期和技术范围；只在拿到缺页或可枚举旧目录时重开未返部分，不重跑已返回页。
- **授权暂停**：SRC-TENCENT-HUNYUAN 与具名 OpenReview 对象须获明确恢复授权才重新打开，未使用其不可分等价入口。

窗外转接（不阻塞本窗）：[Qwen 32B-Chat 权重](https://huggingface.co/Qwen/Qwen1.5-32B-Chat/tree/9f2b78193847576fcc141d3dc839232b7cdf235b)提交为北京 04-04，和 04-02 技术文不是同一事件，不把它改到本窗。OpenAI fine-tuning API 的官方日期亦为 04-04。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

核 14 项每日入口、表外发布和实触发边界，复核 30 个家族通往 §4 的精确证据与处置；Octopus 同日材料只算一个家族，Qwen 权重上传与早先技术文分开。对读 IsoBench 表值修正、DiffiT 两版 PDF 的固定推理预算对照、SAFE v2 旧限定未变；按层抽检传统非模型领域、专用控制、视觉基准及授权/安全信号，不把宽榜计为全部审阅。Stable Audio 只采用厂商的长音频机制披露，不从产品时长或权利说明认定质量或安全保证。`apr04_v3` 已将 Ch16、Ch27、Ch56 的实体书稿逐段与原版论文及相邻约束核对，三处实际写入可查。V3、链接与空白检查通过，§5 保留项不授正面结论。
