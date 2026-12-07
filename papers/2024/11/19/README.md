# Daily Research — 2024-11-19

**规范：** V3
**窗口：** 2024-11-18 ～ 2024-11-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:19:53+08:00

## 1. 结论

本窗最有用的增量是把两个容易混淆的选择拆开：**低比特表示改变什么，和设备如何执行这种表示**；**增加推理搜索预算，和让同一预算落在何种状态边界上**。AMXFP4 对比表明正负偏态不能只靠一个 block scale 概括，但不证明 GPU 端到端加速；LLaVA-o1 的阶段搜索提供局部对照，后续 AI2D 评价 split 纠错限制了 v1 的跨模型比较。

arXiv 当日宽榜有 563 条记录，不是全学科审阅队列。本窗按主题收窄和家族去重，保留 19 个候选家族，其中 15 个首次论文事件、4 个重要修订/技术扩展事件，均完成相应证据审阅。已识别更早公开的视觉世界模型反证、BAdam 70B、Q-VLM 跨架构结果、FiPS 和 Memory Proxy Maps，不重复入选。无新增 Books 修改：可迁移的逐层视觉省算及长上下文评价边界已有正文；特定格式、模型或威胁实验仅保留可支持的报告结论。授权与可分性限制见 §5。

## 2. 来源覆盖

[发现、首公开和原始筛选记录](../_sources/daily-20241119/DISCOVERY.md)保留查询、分页停止点、原始字段、代表性排除与修订依据。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)，11-15 GMT 到 11-19 GMT 的相邻条目转换后夹住窗口 | 已检查 | 无窗内技术原件 |
| SRC-ANTHROPIC | [11-18 Research 原存档](https://web.archive.org/web/20241118071816id_/https://www.anthropic.com/research) 与 [11-20 UTC 原存档](https://web.archive.org/web/20241120012651id_/https://www.anthropic.com/research)夹住当日，新增记录 `publishedOn` 不在窗；[API 变更](https://platform.claude.com/docs/en/release-notes/overview) 11-13 → 11-20 | 已检查 | 只判可见原索引与接口合同，不推广到整个网站。 |
| SRC-GOOGLE-AI | [DeepMind Blog 第 8 页](https://deepmind.google/blog/page/8/)、[Publications 第 3 页](https://deepmind.google/research/publications/page/3/)、[Google 2024 目录](https://research.google/pubs/?category=2024) 日窗定点，Gemini API 11-14 → 11-21；本窗非暂停条目做有界补检 | 受阻 | 历史日索引不完整；特定暂停项与两条可分性未定线索见 §5 |
| SRC-META-AI | [Publication 目录相邻页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=12) 11-14 到 11-20；Guard Vision 独立论文采用 11-18 公告，权重事件不重计 | 已检查 | 无 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)，11-15 1M 和 11-28 QwQ 夹段 | 已检查 | 无窗内技术原件 |
| SRC-DEEPSEEK | [官方动态](https://www.deepseek.com/news/)及 [API 更新](https://api-docs.deepseek.com/updates/)，11-18 查询；R1-Lite 11-20 不纳入 | 已检查 | 无窗内技术原件 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[变更日志](https://platform.kimi.com/docs/changelog) 11-04 → 12-02、[MoonshotAI](https://github.com/MoonshotAI) 日窗项目补检 | 已检查 | 日志无本日条目；项目补检未确认其他当日发布 |
| SRC-TENCENT-HUNYUAN | 用户暂停整个来源及不可分材料；未查询 | 受阻 | 恢复须获用户明确解除，见 §5 |
| SRC-ZAI | [GLM 官方 Research](https://www.zhipuai.cn/zh/research) 已展示目录，GitHub/发布说明定位 GLM-4 时段 | 受阻 | 未确认本日；原站未恢复可完整核验的 2024 日目录 |
| SRC-BYTEDANCE-SEED | [论文/博客 API](../_sources/daily-20241119/DISCOVERY.md#每日机构入口) 2024 英文页码 0、20；定点核 [MARS 项目](https://seed.bytedance.com/en/public_papers/mars-unleashing-the-power-of-variance-reduction-for-training-large-models) | 已检查 | 目录页夹段无本日；MARS 以当日 arXiv 公告入选，同核后收录不重计 |
| SRC-BAIDU-ERNIE | 技术博客/代码当日补检；[千帆 2024-11 原档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月) 11-14 → 11-20 | 已检查 | 原档无本日 |
| SRC-XIAOMI-MIMO | [初代 MiMo](https://github.com/XiaomiMiMo/MiMo) 技术项目起于 2025-04 | 不适用 | 2024-11 源项目尚不存在 |
| SRC-MINIMAX | 英文/中文博客、GitHub、Agent Tech Blog 对 2024-11-18 的有界主题补检；确认了 2024-08、2025-01 的官方材料 | 受阻 | 无可用完整当日目录；不声称无遗漏 |
| SRC-ARXIV | [完整 11-18 公告](https://web.archive.org/web/20241118023455id_/https://arxiv.org/list/cs/new)，New 332 / Cross 37 / Replacement 194 到页尾；合同分类、主题题摘及修订信号 | 已检查 | Google 可分性未决两稿不支撑覆盖结论，见 §5 |
| SRC-OPENREVIEW | 明示会议/同名会稿线索定点，精确标题限制前 8，核 `everyone`、`odate` 和正文同核；不扫描 OpenReview 历史库 | 已检查 | 单个用户暂停项不查询；空 `odate` 未作日期证据 |
| 表外：[InternVL 作者项目](https://internvl.github.io/blog/2024-11-14-InternVL-2.0-MPO/) | arXiv 正文直接链接的首发证据，具体算法与 MMPR 数据对照一致 | 已检查 | 同核 11-14，非本窗 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Real-time Adapting Routing (RAR)](https://arxiv.org/html/2411.09837v1) | 2024-11-18 | 让强模型的影子调用生成小模型上下文指南，并把能力变化反馈到路由；2+2+2=6 | 标准完成 | 仅报告：过滤后的离线难题不证线上路由成本曲线 |
| [MiCL：Masked Image Contrastive Learning](https://arxiv.org/html/2411.09858v1) | 2024-11-18 | 用不交叠可见 patch 组成对比视图，比较重建/多网络路径的表示成本；2+1+2=5 | 标准完成 | 仅报告：受测 ViT 分类表示，不外推联合生成 |
| [AMXFP4](https://arxiv.org/html/2411.09909v1) | 2024-11-18 | 正/负共享尺度分治以减小小组偏态量化误差，比较旋转校准与格式代价；2+2+2=6 | 标准完成 | 仅报告：质量对照与硬件估计不是部署执行合同 |
| [TEESlice 扩展：2411.09945v1](https://arxiv.org/pdf/2411.09945v1) | 2024-11-18 | 在早公开的分割前训练设计上增加低秩适配器切片/attention 放置说明；重要修订，不重复评分 | 深入完成 | 仅报告：实证是 ViT 分类，不能提升为 LLM 安全性能 |
| [EAH：Seeing Clearly by Layer Two](https://arxiv.org/html/2411.09968v1) | 2024-11-18 | 在浅层以特定 vision sink head 的 attention map 干预别的头，不等于另训或删输入；2+1+2=5 | 标准完成 | 仅报告：窄模型/层位对照不是因果规模规律 |
| [Adaptive Non-uniform Timestep Sampling](https://arxiv.org/html/2411.09998v1) | 2024-11-18 | 以跨 timestep 的更新影响替代只追单步梯度方差，付在线估计成本；2+2+2=6 | 标准完成 | 仅报告：受测扩散训练切片，非通用最优采样 |
| [Pro-Prophet](https://arxiv.org/html/2411.10003v1) | 2024-11-18 | MoE 路由不改，用迭代局部性共同规划专家副份额与通信重叠；2+2+2=6 | 标准完成 | 仅报告：自定义训练切片，不作为新集群速度承诺 |
| [Memorization in Attention-only Transformers](https://arxiv.org/html/2411.10115v1) | 2024-11-18 | 从关联记忆扩为条件分布记忆，区分 attention-only 构造上界与序列编码秩约束；2+1+2=5 | 标准完成 | 仅报告：简化理论不量化实际训练数据复现 |
| [CART：Compositional Auto-Regressive Transformer](https://arxiv.org/html/2411.10180v1) | 2024-11-18 | 下一视觉细节替代下一 token/尺度，将低分辨基础与逐级细节因子交给不同阶段；2+2+2=6 | 标准完成 | 仅报告：ImageNet 分解与指标限定，不替代通用视觉 AR |
| [The Unreasonable Effectiveness of Guidance for Diffusion Models](https://arxiv.org/html/2411.10257v1) | 2024-11-18 | 以弱相关误差或受限感受野构造 guidance 参照，比较空间一致性和额外计算；2+2+2=6 | 标准完成 | 仅报告：实验评估尺度与额外局部前向限定 |
| [Scaling Law for Post-training after Model Pruning](https://arxiv.org/html/2411.10272v1) | 2024-11-18 | 剪枝率、原模型规模与恢复 token 的经验关系，用于估计剪后继续训练；2+2+2=6 | 标准完成 | 仅报告：拟合的是作者设置的 loss，不是全成本最优 |
| [Llama Guard 3 Vision](https://arxiv.org/html/2411.10414v1) | 2024-11-18 | 同一图文安全分类器区分 prompt/response 两种对象及各自错误控制点；2+2+2=6 | 深入完成 | 仅报告：内部单图安全集，未建立跨域验收 |
| [MARS：Variance Reduction for Training Large Models](https://arxiv.org/html/2411.10438v1) | 2024-11-18 | 将递归方差修正和预条件更新结合，并与近似单梯度版本分账；2+2+2=6 | 标准完成 | 仅报告：GPT-2 尺度与实现预算限定 |
| [LLaVA-o1：Let Vision Language Models Reason Step-by-Step](https://arxiv.org/html/2411.10440v1) | 2024-11-18 | 让标注阶段既是监督单元也是推理分支选择单元，对比句级与完整答卷搜索；2+2+2=6 | 深入完成 | 仅报告：搜索开销不齐，AI2D 纠错使跨模型排行不保 |
| [HDPO：Hallucination-targeted Direct Preference Optimization](https://arxiv.org/html/2411.10436v1) | 2024-11-18 | 以视觉分心、长描述、图文冲突三类配对改变偏好监督，不只增加同质样本；2+1+2=5 | 标准完成 | 仅报告：特定数据混合的消融不足以证明三种独立因果 |
| [VeriGraph：Scene Graphs for Execution Verifiable Robot Planning](https://arxiv.org/html/2411.10446v1) | 2024-11-18 | 让候选计划可由场景关系预/后条件重放，再依据失败反馈重提；2+2+2=6 | 标准完成 | 仅报告：关系检查不是感知完备或硬件安全 |
| [Treat Visual Tokens as Text? v2](https://arxiv.org/html/2410.06169v2) | 2024-11-18 | 新头裁剪/分粒度，Qwen2-VL/InternVL-2.0 免微调切片外验；重要修订，不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [网格读出与直接像素接口](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#网格读出与直接像素接口) |
| [How Does Vision-Language Adaptation Impact Safety? v2](https://arxiv.org/html/2410.07571v2) | 2024-11-18 | 新增安全偏好调优对照，区分图文/文字安全和效用；重要修订，不重复评分 | 深入完成 | 仅报告：目标与训练数据联动，非普适防御结论 |
| [Hyper-multi-step v5](https://arxiv.org/html/2410.04422v5) | 2024-11-18 | 在逐条检查上加显式累积列表，修订“无法提取全部匹配”的结论；重要修订，不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 长上下文](../../../../books/part-02-model/22-long-context.md)，区别单针与多证据及显式检索状态 |

## 4. 证据与知识整合

### [Real-time Adapting Routing (RAR)](https://arxiv.org/html/2411.09837v1)

§III-D–F、§IV-A/B 与效度讨论：小模型先试，影子强模型和语义比较用于更新指南/技能存储；未来相似请求只有足够能力证据才转回便宜路径。图 3 刻意从小模型原先答错的 MMLU 分题构成流，改变了统计分母。减少强模型请求是这套顺序和评价下的观察，不等于同质量、总调用费用或 SLO 均优；影子调用、指南存储、误匹配和漂移需另计。

### [MiCL：Masked Image Contrastive Learning](https://arxiv.org/html/2411.09858v1)

§3.2–3.4、§4 图 3 及 masking/batch 消融：随机可见位置分成不交叠两组，同图构正例、跨图构负例，以对比代替像素重建。ImageNet-1K 224² 下，线性探针/A100 小时和微调 top-1 是不同终点；ViT-L/16 4 A100 约 133 小时与 85.8% 为作者训练设置，仍依赖大有效 batch 和后续微调。没有同费的语言/视觉联合训练结论。

### [AMXFP4](https://arxiv.org/html/2411.09909v1)

§3.2–4.3 先验证小组内异常值与偏态，再把正/负范围交不同 shared scale；表示本身除了 FP4 code 还多一份 scale/选择与处理成本。§5 表 1–10 逐项核 Wikitext-2、MMLU、图文和长上下文 cut，不将转引的其他方法配置视作统一运行。Group size 小时旋转不一定继续增益；模拟量化任务和逻辑代价不证 Tensor Core、显存带宽或端到端时间，硬件实际部署参数缺失。

### [TEESlice 扩展：2411.09945v1](https://arxiv.org/pdf/2411.09945v1)

作者标明是 [2310.07152](https://arxiv.org/html/2310.07152v1) 扩展；旧 §V 与 §VI-D 已有先划信任边界/后训练、冻结公开底座和 BART 任务验证。本版只看可分的防御差额：§6.3 将私有低秩适配器安在声明的线性算子旁，以规模/效用代理裁剪再训；§6.4 说明常驻与受信计算划分仍取决于 attention 数据边界，不将基座公开当私有数据均被保护。尤其 §7.4 **虽然标题是 LLM scalability，原实验用 ViT 图像分类**，剩余私有 FLOPs 只是复杂度 proxy。未取得新 decoder-only 部署、端到端 LLM 延迟或更强威胁保证，因此不移入书稿、不评述可操作攻击流程。

### [EAH：Seeing Clearly by Layer Two](https://arxiv.org/html/2411.09968v1)

§3 指标描述浅层图像子矩阵的注意力集中，随后把选定 head 的注意力映射传给其余 heads；不是只调生成温度，也不是强化任何 sink 都有效。§4 表 1–4 的 LLaVA 1.5、其他受测 LVLM、POPE/CHAIR/MME 比较限于生成任务和层位；与普通视觉能力试验分开读。图像检测/行为归因不得只用 attention 作代理，运行时改头的成本和原核适配未验证。

### [Adaptive Non-uniform Timestep Sampling](https://arxiv.org/html/2411.09998v1)

§4 图 2/4 看到不同噪声步方差和梯度相互影响，不能只挑方差最大的步；§5 用候选 timesteps 对共享参数更新的目标影响近似训练 sampler。§6 的 CIFAR-10 DDPM、CelebA-HQ 256² LDM 等按相对墙钟/FID 比较常见启发式，作者在起步阶段亦较慢；梯度/队列估计与搜索本身付费。结论只到这些噪声日程和模型，不把更低 FID 称每步训练目标保持或无开销。

### [Pro-Prophet](https://arxiv.org/html/2411.10003v1)

§III–V 的 planner 用邻迭代路由统计为热专家安排短驻设备份额，计入参数与梯度同步；scheduler 再在数据依赖允许的 block 间藏通信。§VI 图 10 是五个变体 MoE-GPT、4/8 个每机 4×3090 的 HPWNV 节点、100 Gb/s InfiniBand、top-1/2、每迭代 16,384/32,768 token、前 100 步。对 FasterMoE 是 1.01–1.48×、对 DeepSpeed-MoE 是 1.36–2.66×，不能混读；不是完整收敛时间，精度与跨拓扑同效益不由此成立。路由变动快、复制/同步压过等待时原部署仍合理。

### [Memorization in Attention-only Transformers](https://arxiv.org/html/2411.10115v1)

§2–5 将序列映射到 next-token 分布，用条件分布误差区别“只记一条对应”，在序列编码器秩受限的前提下给下界与一层 attention-only 的构造可达结果；§4.2/Appendix B 的合成尺度扫描不是一般训练动态。不能将构造的容量、训练可达性、现实数据逐字曝光混为同一件事。

### [CART：Compositional Auto-Regressive Transformer](https://arxiv.org/html/2411.10180v1)

§3 将图像拆成粗基底与不同分辨率细节、分阶段 token 化并做 next-detail 预测；终端重组成图不是逐 token 序列直接读出。§4 表 1–4 比 ImageNet 256/512、已有 VAR 以及分解顺序；从低分辨模型延长生成与完整高分辨训练、rejection sampling 分别读。额外 tokenizer、细节步和重建成本不由同一 FID 计入，不能作为通用高分辨外推。

### [The Unreasonable Effectiveness of Guidance for Diffusion Models](https://arxiv.org/html/2411.10257v1)

§3–4 将正模型和误差方向相似但更弱的参照作外推；SWG 用同权重、局部重叠窗口构成参照，全图分支仍计算。§5 表 1–3 比 CIFAR/FFHQ/ImageNet、FID/FDD 和部分快照人评；弱参照在小尺寸数据的 FDD 更稳，EDM2-XXL 的 SWG FID 未呈一致改善。4×A100 40GB 是作者质量实验环境；局部分支的额外前向/窗口重组不由视觉偏好代付，特定模型的鲁棒性不外推。

### [Scaling Law for Post-training after Model Pruning](https://arxiv.org/html/2411.10272v1)

§3–4 分三种稀疏结构，用剪前/剪后参数和恢复 token 的联合拟合预测 loss；深度/宽度剪枝及 2:4 是不同消费接口。图 1–2、表 1、§4.4 的 Llama-3/ Qwen-2.5 小中尺寸及跨尺度检验支持本切片趋势，但未对相同总 compute 下从头训练的所有替代物给全局比较。剪枝、恢复前向/反向、task 回归和目标 sparse kernel 分账；loss 恢复不保证任务、延迟或长期收益。

### [Llama Guard 3 Vision](https://arxiv.org/html/2411.10414v1)

只采 §3.1–3.3、§4.1 表 1 和 §6 的防御证据。图文 prompt 与结合对话和答复的 response 是不同分类单元；同一模型在作者内部 MLCommons taxonomy 集的 recall/FPR 分别为 0.623/0.052、0.916/0.016，不能相乘推断串联系统拦截率，也不能把答复条件直接用于输入侧等价比较。训练限每条一图；未复现、未授权真实部署，不能扩到多图、多语言、其他 taxonomy 或未知对抗。只保官方技术稿的评价事实，不展开攻击设置。

### [MARS：Variance Reduction for Training Large Models](https://arxiv.org/html/2411.10438v1)

§3 将同一批数据在当前与上一次参数位置的梯度差用于递归修正，再交 AdamW、Lion 或 Shampoo 风格预条件；full 版的第二次梯度求值不能混入单梯度近似。§4 图 1–5 在 nanoGPT 125M/355M/770M、OpenWebText，分别用 16×A100、32×A100、32×H100 比较训练与验证损失随 token/墙钟的曲线、零样本 HellaSwag 与近似更新。近似性能不从理论全版继承；不同超参、精度/优化器状态以及多节点开销需相同协议复验，不能宣称对现代大模型算最优。

### [LLaVA-o1：Let Vision Language Models Reason Step-by-Step](https://arxiv.org/html/2411.10440v1)

§3–5 把总结、图像描述、推理和结论做成有标签的训练及搜索边界，prompt 并不是全部增量。表 2 对 tag 和原 QA 对比；表 5–6 在 MMVet 等任务比较 stage、sentence 和 best-of-N，beam 数/语义边界不同、token 与真正延迟未统一预算。表 4 不把总体差额只归搜索或索引最大宽度。[作者 2025-01-02 勘误](https://github.com/PKU-YuanGroup/LLaVA-CoT)指出 AI2D_TEST_NO_MASK 与 VLMEvalKit 的 AI2D_TEST 混用；不采受影响跨模型均分或由它反推全面提升。11-18 论文不附会到 11-20 权重。

### [HDPO：Hallucination-targeted Direct Preference Optimization](https://arxiv.org/html/2411.10436v1)

§3.3–3.5 以不同条件构造三类偏好对，新增的是数据取样/决策边界，不是 DPO 损失。§4 表 1/2/5 的 LLaVA-1.5 7B/13B、CHAIR/AMBER 结果与逐类移除对照支持局部收益，但 mixture 数量和难度共同变动，不能把改变量分摊为三种已识别成因。项目正文的基座与可查训练/评估为 LLaVA 家族，虽有 Tencent 其他团队合著，不采用其混元引用，也无混元技术依赖。

### [VeriGraph：Scene Graphs for Execution Verifiable Robot Planning](https://arxiv.org/html/2411.10446v1)

§III 场景图给动作的前提与更新关系一个可检验对象，VLM 产生的关系由约束验证器重放，失败后再规划。§IV 表 I–III 分出关系估计、stacking 和图/文字指令等任务；验证循环在语言指令一项反低于同模型 Direct（0.65 vs 0.73），错关系仍是主要失败来源。离散谓词检查不替代连续运动、碰撞/传感检查、执行后真实状态回读，也不授现场安全。

### [Treat Visual Tokens as Text? v2](https://arxiv.org/html/2410.06169v2)

相对 v1 已有的局部 attention 与层跳过原型，v2 的采用差额是 §3.3 的 head 粒度及 §4.3–4.5/图 7–8 的外架构与粒度对照：Qwen2-VL-7B、InternVL-2.0 4B/8B/26B 不微调试验只有 GQA/POPE 均分，不能以 LLaVA 的 88% 计算量降幅冒充这批模型的吞吐或视觉质量对照。[Ch23 的算子跳过段](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#网格读出与直接像素接口) 已具体交代视觉位置保留、逐层选 attention/FFN、细粒度/OCR 好坏各验，以及 FLOPs 和实际 prefill/TTFT 不同；本对照提供早期验证，不改正文。

### [How Does Vision-Language Adaptation Impact Safety? v2](https://arxiv.org/html/2410.07571v2)

仅核 v1→v2 新 §4.3 对防御选择的影响。表 1–2 的 Tulu-2-VL：文本安全偏好数据的 DPO 没改善图文安全切片，图文偏好数据改善所测安全但并不是所有行为切片均恢复；同安全 SFT 相比，帮助性损失不同。数据模态与目标/参考设置相互关联，不仅能归因于 DPO。只保安全效果、误拒和正常任务应分开验的证据；不包含操作性攻击手法，不作普适安全/融合保证。

### [Hyper-multi-step v5](https://arxiv.org/html/2410.04422v5)

定点对完整 v4→v5 的 §4.3.3、表 4 与 Appendix A.3：GPT-4o 在逐条检查外维护已命中的列表，在 KV、学生简历合成例中形成新一列结果；简历任务达到 90%，表中输出 1,700 token。这改变的是“逐项判完仍找不全”的条件，不是窗口变大或训练能力提升；逐条扫描和累积状态付解码费用，结构化人口本来可用模板/SQL，所以也不是内在计算困难的通用证明。两个版本的 B/C 附录均在；不把 rank probe 当因果证明。[Ch22](../../../../books/part-02-model/22-long-context.md) 已明确单针不代表多证据、读取规则和候选集决定容量测试，结构化数据可由可验证检索及显式状态消费；本窗的 prompt 小样本对照不改这条验收边界。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在相关授权、可分性或历史原件实际变化时定点重开。
- 本窗隔离的用户暂停项：`SRC-TENCENT-HUNYUAN` 及不可分工作；Google/OpenReview 特定暂停材料 `FDruZlKWUb`。未主动查询该来源或 ID，也不找标题/镜像；只有用户明确解除才重开对应入口。
- 本窗隔离的可分性：独立公告条目 `arXiv:2411.10242`、`arXiv:2411.10433` 均含 Google 合著，当前没有用户允许的、能排除与特定暂停家族重合的公开身份绑定；不作精确 OpenReview 题名反查，不采用其发现、Books 或补证覆盖。用户确认可分，或从授权原件取得不同家族的可核标识后，只重开这两个 ID。
- Google 部分 2024 日期目录、Z.ai 与 MiniMax 的历史日原档未恢复为可验完整切片；有界检索不是零命中。若获得当日官方目录/快照或具名原始发布，只定点复查相应源，不重跑每日组。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）。

结论：通过

核对 563 条原始日榜的主题截点及 19 个保留家的贡献、证据和处置。抽查同题公开原件，确认 FiPS、Memory Proxy Maps 早在 10-04 公共正文已有同核结果，纠正初稿的日榜首次计数；检查 BAdam、Q-VLM 的正式早稿及代表性领域/无控制排除。重新打开两份 Anthropic 历史 Research 索引并检查原始日期字段，补上此前缺口。抽检格式与设备执行不互换、LLaVA-o1 被纠正的评价条件、hyper-multi-step v5 的累积列表真实差分和防御应用的局限；书稿具体已有覆盖与仅报告均有理由，无应改未落实项。V3 结构、日期、空白检查与上述语义复核分别判定。
