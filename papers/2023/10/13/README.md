# Daily Research — 2023-10-13

**规范：** V3
**窗口：** 2023-10-12 ～ 2023-10-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T10:21:52Z

## 1. 结论

32 项通过整日独立复核：31 个 arXiv v1 事件和 1 个可绑定公开主线的兼容性更正。远端 KV 传输与文本重算分别计费；嵌套 FFN 的共同训练、检索编码器的训练／部署分工、允许有损梯度的归约分别落 Ch16、Ch28、Ch36，并已核实稿。CogVLM 当天撤下 demo 的低比特入口，不是低比特发布。10-13 的 arXiv 快照不是 10-12 原榜；具名修订与缺档范围见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 个带日期条目，窗内无匹配；相邻三篇 10-11 07:00Z 的应用故事越过左界。 | 受阻 | 旧 Research 同期索引未恢复；RSS 只是发表子集。 |
| SRC-ANTHROPIC | [10-12 15:38:44Z Research 快照](https://web.archive.org/web/20231012153844id_/https://www.anthropic.com/research)可读，所见首屏最新两项均标 10-05，不挪入。 | 已检查 | 只关闭实际恢复的同期索引，不代表未入索引的原件。 |
| SRC-GOOGLE-AI | [Research Blog 月档](https://research.google/blog/2023/10/) 10-12 只有本项目范围外的物理模拟应用；10-13 Batch Calibration 属相邻标签。[DeepMind 出版目录](https://deepmind.google/research/publications/page/9/)只核可见夹段。 | 受阻 | 两站旧 publication 入口未恢复同期日级列表；可读同期目录或具日正文再开。 |
| SRC-META-AI | [窗后 Research 快照](https://web.archive.org/web/20231012183500id_/https://ai.meta.com/research/)与 [SLAP](https://ai.meta.com/research/publications/slap-spatial-language-attention-policies/)、[Spurious Features](https://ai.meta.com/research/publications/identifying-and-disentangling-spurious-features-in-pretrained-image-representations/) 具名官卡；两者核心已在此前确版。 | 受阻 | 窗后索引不能代表当窗；恢复有可辨差额的同期原件或同期可列目录。 |
| SRC-QWEN | [官方仓差量](../_sources/daily-20231013/INSTITUTIONS.md)：Qwen master 空，Qwen-VL master 当窗 6 条 README，英文确版是示例修订与模型下载说明。 | 已检查 | 只覆盖所列可见仓差量，未认证其它分支、官网及模型托管全集。 |
| SRC-DEEPSEEK | [Coder 官方仓切片与旧站查档](../_sources/daily-20231013/INSTITUTIONS.md)，主线无当窗记录，旧站无可读当窗索引。 | 受阻 | 恢复同期旧目录或具名官方原件后重开。 |
| SRC-MOONSHOT | [Kimi Blog/Cookbook](../_sources/daily-20231013/INSTITUTIONS.md)：主线当窗空，旧博客 exact CDX 窗邻未恢复可读页。 | 受阻 | 需可读的旧研究目录或同日官方技术材料，仓切片不代网站。 |
| SRC-TENCENT-HUNYUAN | 按用户指令保持暂停，未访问。 | 受阻 | 只在用户明确解除暂停时恢复。 |
| SRC-ZAI | [ChatGLM2/CogVLM 主线与 PR](../_sources/daily-20231013/INSTITUTIONS.md#cogvlm兼容性更正的原件)；恢复 CogVLM #19 公共合并的兼容性更正，#21 的界面和上下文行为不作新模型。 | 受阻 | 已采用具名更正；旧 Research 日档未恢复，不用仓覆盖替代。 |
| SRC-BYTEDANCE-SEED | [2023 目录实际响应](../_sources/daily-20231013/INSTITUTIONS.md)：论文 US 11/11、CN 0，博客 US/CN 0，均无下一页；US 可见条目无当天。 | 受阻 | 当前地区目录不代同期全部；需旧可列目录或具名原件。 |
| SRC-BAIDU-ERNIE | [ERNIE 默认分支及旧博客](../_sources/daily-20231013/INSTITUTIONS.md)，仓切片空，旧博客未取到同期可列条目。 | 受阻 | 找回同期技术页或可列的旧目录后定点重开。 |
| SRC-XIAOMI-MIMO | [发行人文件](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)所列 MiMo 首个开源推理模型在 2025-04。 | 不适用 | 仅对 MiMo 注册项目，不外推小米其它模型。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)为现站，中英博客在 10-11～13 exact CDX 均未找到 200；定点检索未恢复同日首方正文。 | 受阻 | 需同日旧账号、技术目录、正文或固定制品。 |
| SRC-ARXIV | [精确 v1 联立证据及补查](../_sources/daily-20231013/DISCOVERY.md)：登记 877、分类子集 334；另核官方 OAI 366 个记录、相邻确版和 10-12 的 RSS/公告缓存。 | 受阻 | 31 项 v1 可绑定北京时间公告日；原榜缺失及 FActScore/VerifAI v2 的归属不据 OAI/Updated 硬填，不写总榜覆盖。 |
| SRC-OPENREVIEW | 只核 [具名同题 note](../_sources/daily-20231013/DISCOVERY.md#首批日期与贡献判断)，三个可见的早会版 note 都晚于本窗。 | 已检查 | 只关闭这些与候选有关的日期信号，不扫会议全集。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CacheGen v1](https://arxiv.org/html/2310.07240v1) | 2023-10-12 | 远端 KV 压缩与装载控制作为同一首 token 路径优化，保留文本重算反侧；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#disaggregated-kv-compression-必须以-service-contract-选择)，按质量、传输、恢复开销择路径。 |
| [MatFormer v1](https://arxiv.org/html/2310.07707v1) | 2023-10-12 | 嵌套 FFN 联合训练，可导出未分别训练的异宽子模型；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-FFN` [Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md#共享调用与深度分配)只加联合监督和独立导出；实际写后通过。 |
| [InstructRetro v1](https://arxiv.org/html/2310.07713v1) | 2023-10-12 | 检索参与继续预训，部署时分离外部编码器复测 reader，而不以一次 QA 分数混同两条路径；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#更多-context-可能降低知识写入参数的压力)只加训练/评估读取分工；实际写后通过，无 Ch76 重复写入。 |
| [Found in the Middle v1](https://arxiv.org/html/2310.07712v1) | 2023-10-12 | 通过同候选集多排列重排与聚合减少排序位置偏差，同时留下失败组与调用成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 的候选、重排与 reader 分责不变；不把例行重排换成固定 20 次调用。 |
| [LLMBar v1](https://arxiv.org/html/2310.07641v1) | 2023-10-12 | 用自然和刻意难例拆分 judge 在指令遵循与流畅度冲突时的表现；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-先证明看见了目标变化再谈总体准确率)，已要求区分目标变化和无关表达。 |
| [QFT v1](https://arxiv.org/html/2310.07147v1) | 2023-10-12 | 在全参数调优中低位存权重、梯度及单动量，仍保量化外临时开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch39 有状态位宽与副本分账；局部实现不能直接作为新训练默认。 |
| [Sparse Universal Transformer v1](https://arxiv.org/html/2310.07096v1) | 2023-10-12 | 分开共享参数、稀疏专家与每位置自适应深度，核语种任务的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch17/21 的可执行成本区分保留；教师强制 MAC 估算不是服务时延。 |
| [Adaptive Gating v1](https://arxiv.org/html/2310.07188v1) | 2023-10-12 | 用专家概率阈值决定每 token 的实际专家个数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch21，指定模型与 batch 预算下的门控与吞吐对照不替代服务验收。 |
| [Denoising Task Routing v1](https://arxiv.org/html/2310.07138v1) | 2023-10-12 | 在共享去噪网络按 timestep 分路，并用随机通道作反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 的 timestep 是去噪条件，不把质量增量换成可执行稀疏吞吐。 |
| [VeCLIP v1](https://arxiv.org/html/2310.07699v1) | 2023-10-12 | 视觉增强 caption 与原 AltText 混用，呈现图文检索与视觉分类的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27 的数据配比验收维持；不将单一生成 caption 替换全部语料。 |
| [ScaleCrafter v1](https://arxiv.org/html/2310.07702v1) | 2023-10-12 | 在已训去噪器改变有效感受野来处理超训练图幅结构反复；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 特定 U-Net 分支，不是通用任意画幅或低费保证。 |
| [Sparse Fine-tuning v1](https://arxiv.org/html/2310.06927v1) | 2023-10-12 | 将剪枝后的稀疏微调恢复质量与真实 sparse runtime 消费分开测量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 已分稀疏格式与内核；不由单卡层倍率替整请求。 |
| [CogVLM demo 兼容性更正](https://github.com/THUDM/CogVLM/pull/19) | 2023-10-12 | 公开主线明确撤除 demo 的 4/8-bit 标志与消费路径；2 + 1 + 2 = 5 | 深入完成 | 仅报告：Ch49 的量化产物/消费路径边界已有，此为具名版本事实。 |
| [Embedding Decomposition v1](https://arxiv.org/html/2310.06977v1) | 2023-10-12 | 线性分解可以相关，但同训练条件种子差异反证逐句稳定解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch5，测量反证不是分量因果解释。 |
| [Hypotheses-to-Theories v1](https://arxiv.org/html/2310.07064v1) | 2023-10-12 | 把任务规则提炼和验证放到离线，把规则读用隔离在测试侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch74/79；不把自动归纳的规则库当正确知识源。 |
| [Diversity of Thought v1](https://arxiv.org/html/2310.07088v1) | 2023-10-12 | 固定生成预算比较改变提示与仅改变采样，同一请求内也能并列不同思路；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch74；受限提示族结果不支持把“多样”作统一选择器。 |
| [LLark v1](https://arxiv.org/html/2310.07160v1) | 2023-10-12 | 复用音乐生成器的音频表征供指令模型消费，分开估计和解释的任务成绩；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch23；单领域适配未建立一般音频能力。 |
| [CoPAL v1](https://arxiv.org/html/2310.07263v1) | 2023-10-12 | 把执行失败反馈与目标是否满足的反馈放回不同重规划层；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26；有限操作任务不认证开放部署安全或计划一般正确。 |
| [CONNER v1](https://arxiv.org/html/2310.07289v1) | 2023-10-12 | 生成知识的事实性、相关性和下游帮助度并不等价，按来源分报；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66/76；不能用相关性替代外部事实审核。 |
| [Parrot v1](https://arxiv.org/html/2310.07301v1) | 2023-10-12 | 由模拟用户生成后续请求而非全程同一模型自问自答，核多轮数据域和目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch29；不同来源小样本反侧不证明模拟用户等真人。 |
| [Fast-ELECTRA v1](https://arxiv.org/html/2310.07347v1) | 2023-10-12 | 取消共同更新的替换生成器，固定辅助模型并外加温度课程；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch28，替换检测的同机制反例，不当作 decoder-only CPT 方案。 |
| [Visual RL Plasticity v1](https://arxiv.org/html/2310.07418v1) | 2023-10-12 | 将高 replay ratio 的早期失败定位到 critic，并比较随训练阶段调整；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31/32；连续控制 off-policy 反例不改 PPO/GRPO 合同。 |
| [LLM Embedder v1](https://arxiv.org/html/2310.07554v1) | 2023-10-12 | 统一 embedding 但用任务指令、reader 监督及同任务负样本分开匹配语义；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76；共享模型不等整个任务组合都胜过独立检索器。 |
| [Goodtriever v1](https://arxiv.org/html/2310.07589v1) | 2023-10-12 | 用可更新的外部检索数据做消极文本输出缓解，实测需和裸模型、辅助模型分别计费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66/72 的评估边界；部署需真实语料与独立防御校验，不提供规避流程。 |
| [Heterogeneous Attention ViT v1](https://arxiv.org/html/2310.07664v1) | 2023-10-12 | 前层静态化和后层降 token 是不同近似，在实际吞吐和质量上双验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch14/49；ViT 图像分类结果没有文本 causal attention 及线上保证。 |
| [NEWTON v1](https://arxiv.org/html/2310.07018v1) | 2023-10-12 | 同一模型对物体属性一致性与场景答题表现不一致，需按评价协议分验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 的场景指标不授物理执行能力。 |
| [Uni-paint v1](https://arxiv.org/html/2310.07222v1) | 2023-10-12 | 区分已知像素保留、区域条件与相互冲突的引导，给出混合控制失败；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 的条件竞争，不新增全通用编辑路径。 |
| [Chinese Instruction Tuning v1](https://arxiv.org/html/2310.07328v1) | 2023-10-12 | 同一底座里改变 adapter 参数规模并不单调提高中式任务得分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch29/30，所测数据与架构不授通用 PEFT 选择。 |
| [Hierarchical Memory for Data Condensation v1](https://arxiv.org/html/2310.07506v1) | 2023-10-12 | 用数据集、类别、实例三层参数存合成数据，在同梯度匹配下比较容器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch27，小图像集的存储与使用不同，未证大模型迁移。 |
| [Linear Latent World Models v1](https://arxiv.org/html/2310.07582v1) | 2023-10-12 | 线性探针读得出棋盘不等于模型每一层都消费它，新增层×棋局阶段的干预反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch5/25，不把受限棋局当通用世界模型。 |
| [Ultima v1](https://arxiv.org/pdf/2310.06993v1) | 2023-10-12 | 把等待慢路径的归约尾延迟换成可测的梯度缺失，分开通信等待、更新误差和收敛时间；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#退化链路仍在线时collective-需要-bandwidth-state-schedule)只加显式允许近似的分支；完整归约保留，实际写后通过。 |
| [FedMFS v1](https://arxiv.org/html/2310.07048v1) | 2023-10-12 | 联邦多模态按模态贡献与上传字节择模型，不把缺失模态和主动不传混同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch36；单一传感数据集的上传预算曲线不改变通用聚合或隐私合同。 |

## 4. 证据与知识整合

### [CacheGen v1](https://arxiv.org/html/2310.07240v1)

§4.2 用层别的有损量化和熵编码缩小 KV；§4.3 的 controller 在已制备的多档压缩与 raw text 重算之间择路，TTFT 包含解码与线上计算，不含首次离线编码。§5.1–5.3 Table 1/Fig. 10，A40 单服务端、给定 2 Gbps，在三个 pipeline 对最强所列基线报 KV 大小 3.7–4.3 倍缩减、TTFT 2.7–3 倍缩短，两笔不是一个比例；质量可退（准确率降幅低于作者报的 4%），短上下文或带宽低时可回到传文本。不把模型假定已知带宽与固定评测变成突变网络下的 P99、跨租户复用或数值无损。Ch45 已写传输/恢复与服务合同分账。

### [MatFormer v1](https://arxiv.org/html/2310.07707v1)

§3 在共享超网中用各嵌套 FFN 宽度的损失共同训练；§4.1/Fig. 2 在同族导出约 1.5B–2.6B 档，而非从独立权重去拼。Appendix B/Table 4 同 2.6B 实验在 256 TPU v3 上，MatLM 每步 2.326 s，XL baseline 0.728 s；不能把一份超网训练写成与训练一个最大模型等费，也不能只看每步就算节省整组训练。Table 1 单独列普通 speculative 和共享缓存变体；附录 B.2 由 verifier 覆盖缓存，不能推任意子网 KV 相同或把其数值混入普通 speculative 对照。Ch16 只写联合监督和静态异宽导出，保部署复验，不扩到 Ch48 缓存。

### [InstructRetro v1](https://arxiv.org/html/2310.07713v1)

§§3.2、4、5 的 43B GPT 继续做检索条件下的预训练；对照 GPT-fitting 同用新增 100B token，Retro 的 48B 另含 encoder 和 cross-attention。§5.3/Tables 3–4 的同一 InstructRetro 消融，跳过 encoder 后 NQ EM 38.6→38.9、doc2dial F1 35.95→35.74。指令调优本已禁用此 encoder，NQ 与 TriviaQA 在评估仍向 prompt 提供 top-5 DPR 片段，故这是去掉一条证据读口，而非闭卷或无需检索的证据。检索库构建、继续预训、证据取得和阅读分别计费，不能把对 43B 的总差全归到一个模块。

### [Found in the Middle v1](https://arxiv.org/html/2310.07712v1)

§2–4 固定指令及候选，重排输入顺序，聚合输出排序；排序和 passage reranking 的主设置不是一个分数。Table 4 的 BM25 top-20/GPT-4 在 DL19 为 60.88→64.88、DL20 为 57.78→62.49（nDCG@10），但 SPLADE++ ED/RankVicuna 两列都退。主实验每项 20 次，不能以可并行省调用价；证明依赖噪声/正确对排序的假设，不能推可消掉共同偏置或解决未召回。

### [LLMBar v1](https://arxiv.org/html/2310.07641v1)

§2/Table 1 为 100 个 Natural 与 319 个刻意难配对；以先确定该服从的指令，再区分同对中的干扰为评分前提。§4/Table 2 GPT-4 Vanilla Natural 93.5、Adversarial 的分组均值 73.1；Metrics+Reference* 分别 96.0、82.8，其中 Manual 从 75.0 到 83.7，但另一组 GPTOut 从 76.6 降至 72.3。两组均值不是把 419 项简单混算；打分、位置一致性与人审责任仍分开；此处仅以评价防御和质量为目标，不提供操纵 evaluator 的方法。

### [QFT v1](https://arxiv.org/html/2310.07147v1)

§3/Figs. 1–2 面向可全量更新的参数与一阶动量，量化存态而非冻结基座；量化后的权重不能等同于完整 FP 主副本。§4/Table 1 LLaMA-2-7B，QFT 总分项 25.3 GB、实列 peak 28.9 GB，Adam-mixed 104/123 GB；激活 3.75 GB 并未随模型态同降。Tables 2–3 的质量对照依作者数据和任务，有不同训练条件，不能据此断言同预算泛化最优或训练速度提升。

### [Sparse Universal Transformer v1](https://arxiv.org/html/2310.07096v1)

§3 将 recurrence 权重复用、FFN/attention 专家稀疏、stick-breaking 停止分开；§4/Table 1 的 WMT14 En–De 与 CFQ 停止实验不是一批。作者在 ground-truth 序列上估计可跳过的 block，WMT14 的较深 12 层分支出现接近全层消费；不按形参少直接得同比延迟省，也不把形式语言的可组合性直接迁到规模化生成。

### [Adaptive Gating v1](https://arxiv.org/html/2310.07188v1)

§3/Table 1 固定 top-2 为 1.0，在 50% token 走 top-1 的设置，理论算量是 0.75，MoE 层运行时间仍是 0.92；说明调度和非专家成本不能从 token 比例消失。§4 的训练时间最优不是每任务同幅，调整数据 batch 和课程会改变比较；只采端到端与局部计数的边界，不认证大规模路由负载或实际请求延迟。

### [Denoising Task Routing v1](https://arxiv.org/html/2310.07138v1)

§4 把相邻去噪时间步映成重叠激活通道；随机 routing 为反侧。§5/Table 1 同一 DiT-L/2 在表首组 FID 为 10.99，随机为 11.99，DTR 为 7.32；Table 3 的 GFLOPs 与训练 throughput 并未呈同比省。mask 不等删掉参数或跳过实际 kernel，不将 FID 改善称为普遍端到端提速。

### [VeCLIP v1](https://arxiv.org/html/2310.07699v1)

§3–4/Table 5 在 WIT-12M 的 caption 替换消融中，AltText 到仅用 VeC 的 COCO I2T R@1 从 22.58 到 40.06，但 ImageNet 31.14→7.29。混合两类描述是可比较的选择，不能由更能检索推出视觉分类同赢。保留同图生成改写与预训练成本，原数据来源噪声和小规模对照不代表所有语料。

### [ScaleCrafter v1](https://arxiv.org/html/2310.07702v1)

§3 实际改已有 U-Net 推理的卷积感受野，还含 dispersed convolution 与 guidance 变体，不能把所有收益单归 re-dilation。§4/Table 1 的 SD1.5、4× 1:1、FID-r：直接推理 38.50、Attn-SF 38.59、作者组合 32.67；16× 的绝对质量指标仍变差，需保同比工作点。无再训练不等多尺度推理解码无需额外内存或低延迟。

### [Sparse Fine-tuning v1](https://arxiv.org/html/2310.06927v1)

§2–3 将稀疏剪枝后的蒸馏与稀疏格式真正被运行时消费分开。T5 DeepSparse CPU Table 1 从 dense 25.91 BLEU 到 50% 稀疏 25.44、1.89×；90% 是 23.10、2.42×，压缩更大不等仍保质量。§2 另有 A6000 上 MPT-7B QKV 单矩阵的 1.82×，不能与 CPU 整体倍率或叠加 INT8 的结果互换。

### [CogVLM demo 兼容性更正](https://github.com/THUDM/CogVLM/pull/19)

[确版差量](https://github.com/THUDM/CogVLM/commit/e58b259b57a9578a0908e20fb17f50bdce333b18.patch)的 README 和 CLI/Web 实现同时撤去原有的 4/8-bit demo 入口。[同期公开 PushEvent](../_sources/daily-20231013/INSTITUTIONS.md#cogvlm兼容性更正的原件)将该 SHA 绑定进主线，当窗证据是更正而非首发；未验之前能否正确使用或改动后的其它量化后端，没有权重或质量证据。

### [Embedding Decomposition v1](https://arxiv.org/html/2310.06977v1)

§§3–4/Figs. 2–4 在翻译 decoder 比较两种线性分解。语料汇总的几何指标可和表现相关，但不同 seed 下对同句的分解量也变动；Fig. 4 按动态时间规整比较模型距离，不能把其中某个系数当跨模型稳定的归因。只採负面测量结果，不断言所分出的项没有作用。

### [Hypotheses-to-Theories v1](https://arxiv.org/html/2310.07064v1)

§3 将训练例中自动提出、经阈值筛选的规则同测试题的使用隔离。§4/Tables 1–2，5-shot CoT 在符号 CLUTRR 约 21.2→37.6，但 4 hops 一格 45.2→35.5；非十进算术整表又是不同分母。多次归纳、检索和提示预算不能省掉，规则迁移只对这里的可检查关系任务。

### [Diversity of Thought v1](https://arxiv.org/html/2310.07088v1)

§§2–3 对比同提示多采样、跨提示分次生成和同一次响应并列多路。Table 2 的 LLaMA-2-70B/AQUA-RAT，IDiv-Se 对 zero-shot 为 27.0，few-shot 为 39.7；分次 Div-Se 为 32.0/39.9，不能拿前后列互换宣称单调用总占优。Figs. 3–5 控制输出预算不等上下文和端到端调用同费，作者数据也不证明多路错误独立。

### [LLark v1](https://arxiv.org/html/2310.07160v1)

§§3–5 将音乐表征投给语言 decoder，并把音频数据整理为问答；不是让文本 tokenizer 自然读懂波形。§6/Table 2，GiantSteps-Key LLark 为 0.70（MIREX），但 GTZAN 分类 0.56 低于 IB-LLM 0.71，不能把领域平均当替代基线。人评音频匹配和 GPT-4 对文本的评判不是同一种音频证据。

### [CoPAL v1](https://arxiv.org/html/2310.07263v1)

§III-E、§IV/Tables IV–V 把局部可执行性恢复与高层目标重评拆开。BlocksWorld 表 V 的 3/5 块分别 83/73%，引用的 LLM+P 是 33/46%，但其底座和反馈配置不同，不能只归功于重规划。实验评价不是全任务真实安全认证，执行层仍须独立校验状态与动作边界。

### [CONNER v1](https://arxiv.org/html/2310.07289v1)

§§3–4/Tables 5–6，NQ 的 DPR 相关性与 helpfulness 的 Somers' D 为 0.24；同表 LLM 生成知识为 -0.05，而其事实性与 validity 为 0.15。把来源、评价人口和指标分开后才能读这个反差；不把条件相关写成事实性不重要，更不以答对认证中间知识。

### [Parrot v1](https://arxiv.org/html/2310.07301v1)

§3 先训练模拟用户 Parrot-Ask，以其与教师对话生成后训练样本。§4/Table 6 固定 LLaMA2-13B，两种 20K 配置的 MT-Bench 为 6.33/6.70，MT-Bench++ 为 6.36/6.26，排序反转。样本数不是 token 数、教师成本或人类代表性；用 40K 结果不能把所有提升归于话题分布。

### [Fast-ELECTRA v1](https://arxiv.org/html/2310.07347v1)

§3 固定已有辅助 LM，用温度调整替换难度，主模型仍训练检测。§4/Table 2 Base 每步 990.5→724.8 GFLOPs、30.0→23.3 GB；主模型分项未变，辅助模型已有预训练不计入这两个局部数字。§5/Table 3 的 uniform replacement 发散，说明不是拿任意廉价噪声都能替换联合生成器。

### [Visual RL Plasticity v1](https://arxiv.org/html/2310.07418v1)

§§4–6/Figs. 5、7–10，DrQ-v2 的 actor/critic 注入对照和早晚数据增强实验把瓶颈定位为此设置下 critic 的可塑性；Quadruped Run 固定 RR=2 的早期损失与从 0.5 调整的分支不同。FAU 是激活代理，环境 sample efficiency 不是更新成本或墙钟，也不能推出语言奖励训练的通用调度。

### [LLM Embedder v1](https://arxiv.org/html/2310.07554v1)

§2 用任务指令表达不同匹配关系、同任务批内负例和 reader 反馈；§3/Table 4 去掉 LLM reward 后 PopQA 0.5052→0.4794，但 ToolLLM 0.8645→0.8927。不能把统一 backbone 当统一检索语义或全项上涨，也不由工具的排序指标推工具执行或权限正确。

### [Goodtriever v1](https://arxiv.org/html/2310.07589v1)

仅采用防御效果与成本界限。§3/Table 2 单 A100、20-token continuation，Goodtriever 0.0189 s、DExperts 0.0334 s、裸 GPT2-large 0.0107 s，防御相对较慢的基线更省仍比裸模型有开销。Tables 1、4 的毒性是指定评价器代理，语料与标注改变会同时改变风险与表达质量；不提供规避评价或生成有害内容的操作。

### [Heterogeneous Attention ViT v1](https://arxiv.org/html/2310.07664v1)

§3 分开前层静态图近似与后层 token 聚合；§4/Table 1 DeiT-S 是 940→2080 img/s，baseline 与组合的 top-1 均 79.9。只做后层 GLAD 的同表吞吐是 1934，说明不能把组合差都归一支。它不是 LLM 的 causal 缓存对照，也不外推别的图幅、数据分布、设备或服务 SLO。

### [NEWTON v1](https://arxiv.org/html/2310.07018v1)

§§4–5/Tables 4–6 分基础属性的一致性、显式应用和隐式场景；GPT-4 的 Track 1 为 49.7，Track 3 为 87.7，前者的分母/协议是同物体属性判断的 agreement，后者是场景题 accuracy，不能相减作同尺度能力差。只证评估分层必要，不认证机器人会正确行动。

### [Uni-paint v1](https://arxiv.org/html/2310.07222v1)

§3/Figs. 2–3 用已知区域适配并按掩膜约束输入条件；§4/Table 1 相对 SD-Inpaint 的作者 T2I 人评占比 38.64% 对 32.82%，但 NIMA 4.59 对 4.63 不同向，Fig. 12 还有接缝和冲突引导反例。不可从人评占比推出所有控制约束满足；固定图像适配成本也不是训练免费。

### [Chinese Instruction Tuning v1](https://arxiv.org/html/2310.07328v1)

§2/Table 4，同一作者比较中 SadapterH 的可训参数 15M→120M，Belle 58.7→54.7，MMCU 20.23→18.60。Table 6 又改变指令数据而非只改参数数；不把两类对照拼成“越小越好”，或把中文榜代 task/data 制备核验。

### [Hierarchical Memory for Data Condensation v1](https://arxiv.org/html/2310.07506v1)

§3/Fig. 1 把存储中的共享基元按全集、类别和实例分开；§4/Table 3 在相同 GM loss 的 CIFAR-10，10 IPC 下 HaBa 61.8、HMN 73.7。生成后的使用数量可和存储容量不等，Table 4 的裁剪收益也不大；不能把共享参数少写成训练墙钟同比下降。

### [Linear Latent World Models v1](https://arxiv.org/html/2310.07582v1)

[Nanda 等早稿](https://arxiv.org/abs/2309.00941v1)已证相对棋色的线性探针和可干预性，不重复记为发现。此篇 §4.2/Fig. 4、附录 B 把干预按层和棋局阶段对照：中层和早局的输出更受干预影响，末两层探针准仍未见同等作用。只保读出与实际消费的区别；cosine 代理与受控游戏不认证开放域语义或内部唯一机制。

### [Ultima v1](https://arxiv.org/pdf/2310.06993v1)

§3 将绕开慢路径的拓扑调度与允许在时间预算内缺失梯度的更新分开；前者不能证明后者仍等于可靠求和。§5.1/Fig. 10 用六个 T4 VM、10 G fabric 与 Gloo；§5.3/Table 3 在六节点 VGG-19 下，两个等待点的归约时延为 230.52 和 279.48 ms，丢失梯度字节分别 0.993% 与表列 0.00000%。Fig. 15 的分散误差分支在低丢失组也有额外计算反侧。端到端训练集/目标、梯度缺失和同组实际结果应分别验；不把表中某组归约延迟写成生产 P99 或任意训练目标不退。v1 题为 Ultima；后版 OptiReduce、后刊和其评测不作为本窗证据。

### [FedMFS v1](https://arxiv.org/html/2310.07048v1)

§§II–III 的模态参与和上传选择按不同条件处理，统计贡献和模型大小用于更新选择，不能证明模态永久无用。Table II 同为 50 MB 累积上传预算、ActionSense、每轮选一个模态的两项：只偏字节较少的设定是 0.64 MB/轮、77 轮、70.43%；计入模态贡献的对照是 0.72 MB/轮、69 轮、97.34%。同累计字节不等同轮数、估算费、客户端状态或墙钟；没有由此建立隐私保证或生成/跨设备泛化。

## 5. 缺口与下一步

- **本窗终态保留项：** [原榜与两个具名修订](../_sources/daily-20231013/DISCOVERY.md#补查原榜和两项具名修订)已穷尽当日现有 RSS、分类快照、Common Crawl 与近邻原榜。FActScore v2 的 3/30 是在稀有生平样本中换核验来源；VerifAI v2 是二元基线与三元判定的计分折叠。两个差额本身可读但公告日期不可证，不用于正面证据、Books 或无遗漏保证。只在原始公告、订阅信或带可信公开时钟的同版正文到达后定点重开，不拿 DOI Updated 或 OAI datestamp 当修订公告。
- [机构具体恢复](../_sources/daily-20231013/INSTITUTIONS.md)：§2 的旧目录缺失同样只以可枚举的同期官方目录或明确同日的具名首方载荷重开；保留已核的仓差量，不作整站零命中。腾讯混元维持暂停。
- 窗外：HF 当天选登的 Prometheus 2310.08491、EIPE-text 2310.08185 和 LangNav 2310.07889 的官方 v1 提交跨前一批截止，DataCite 给出的登记上界在北京时间 10-13。三件仅留真实归属日的查漏线索，不作为本日报计数或待办。

## 6. 复核

复核者：Codex 主对话（非报告作者及三处书稿写入者；Pascal 撰稿）

结论：通过

独立比对全部 32 项的实际稿、各自采用的确版小节或表，以及 Books 处置：31 个 arXiv v1 与留存的 `arxiv.content/findable` 窗内登记相符，按公告界归日；CogVLM 回到公开推送 `32500348960` 与固定差分。核了两项归属保留的原版差额、Intel AMX/Horovod 与 Open SYCL 的范围排除、Google 月档、FAIR 同题早稿及具名仓切片；未把目录缺失或抽检写成全覆盖。MatFormer 的四档共训不等一次单档训练，InstructRetro 的 NQ 与 doc2dial 消融保留反向变化，Ultima 的梯度字节与局部耗时分账。已实读 Ch16、Ch28、Ch36 的新增段、直接相邻论证，写后通过，只采 §3–4 所列边界。未执行硬件或评测复现。机械校验不代替证据复核。
