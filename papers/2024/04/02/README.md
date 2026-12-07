# Daily Research — 2024-04-02

**规范：** V3
**窗口：** 2024-04-01 ～ 2024-04-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:36:30+08:00

## 1. 结论

这一天有三个值得分开的设计问题：**多轮 KV 保存能否少做 Prefill，取决于缓存能否及时搬回；屏幕指代可以读结构化的可见实体，但消解结果不能授权动作；多模态评测要先分清答对是因为看到了图，还是无图也能答对。** AttentionStore 用重复计算作基线，不能证明总比热驻留更优；ReALM 的受限实验证据已经进入 Ch75，MMStar 的三臂对照进入 Ch66。无图表现是诊断信号，不是训练污染审计。

arXiv CS 原始公告的 New/Cross/Replacement 共 287/36/210 行，不是当窗贡献数；只对约定主题切片筛选。有早期披露的 Jamba 单列本次论文新实验，不重计权重/模型发布；Qwen1.5-32B 官方技术发布在后窗。44 个材料家族（41 个 New 家族、3 个重要修订）已完成证据审阅、Books 处置与独立复核；作者结果不是本次复现。§5 列未恢复的目录证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [历史发布入口](https://openai.com/news/rss.xml) 的近窗线索；回读 [04-01 免注册公告](https://openai.com/index/start-using-chatgpt-instantly/)：产品启用与附加内容保障，未披露模型、系统实现或可靠性评价增量。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news?subjects=alignment) 的 03-25 第三方测试与 04-02 Alignment 公告之间；04-26 Circuits 亦为窗外。 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind 历史页](https://deepmind.google/blog/?page=9)、[Google Research 4 月归档](https://research.google/blog/2024/04/) 与具名论文 [Gecko 作者索引](https://deepmind.google/research/publications/85521/)；原稿指向 arXiv，同一事件归并。 | 已检查 | 索引署 03-29，本身没有该日公开独立正文 |
| SRC-META-AI | [Meta AI 历史归档](https://ai.meta.com/blog/?page=8) 近窗与 `site:ai.meta.com` 大模型／多模态技术日期线索；[Llama 3](https://ai.meta.com/blog/meta-llama-3/) 04-18 在窗外。 | 已检查 | 无 |
| SRC-QWEN | [官方历史页第 8 页](https://qwenlm.github.io/blog/page/8/) 查 03-28 MoE 与 [04-02 32B](https://qwenlm.github.io/blog/qwen1.5-32b/) 间；分别核 `+0800` 技术说明及两模型仓的实际提交树。 | 已检查 | 当窗初始提交不是两仓完整发布，后窗线索见 §5 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)、[DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL)、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2) 项目公告与 [API 日志](https://api-docs.deepseek.com/updates/) 的历史早端；近窗原件未见。 | 已检查 | 仅限可回溯项目/日志，不声称全站无事件 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 历史早端及 [官方组织](https://github.com/MoonshotAI) 定点查 04-01 长上下文/Agent 原始发布。 | 受阻 | 博客可见段未达 04-01；所缺历史目录见 §5 |
| SRC-TENCENT-HUNYUAN | 本批保持来源暂停，不访问或补跑。 | 受阻 | 用户授权限制，见 §5 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方组织](https://github.com/zai-org) 与 [发布说明](https://docs.z.ai/release-notes/new-released)，仅定点查 04-01 GLM 训练/推理及多模态家族。 | 受阻 | 现行历史索引未覆盖目标日，见 §5 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)、[Research](https://seed.bytedance.com/en/research) 以及 2024 年论文/博客 API 到末游标；可见记录未定位 04-01。 | 受阻 | API 实返与声明计数不合，见 §5 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与 [ERNIE 官方仓](https://github.com/PaddlePaddle/ERNIE) 到可见早端；只查文心技术报告/训练推理，不用 Q1 商业披露代替。 | 受阻 | 未恢复覆盖 04-01 的技术目录，见 §5 |
| SRC-XIAOMI-MIMO | [MiMo 主项目](https://github.com/XiaomiMiMo/MiMo) 2025 年 4 月才建仓，和 [MiMo 官网](https://mimo.xiaomi.com/) 同家族。 | 不适用 | 目标窗前尚无该来源 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)博客及 [组织仓](https://github.com/MiniMax-AI)；[abab6.5 近窗原件](https://www.minimax.io/news/abab65-series) 日期为 04-17，不反证 04-01 的目录缺口。 | 受阻 | 见 §5 |
| SRC-ARXIV | [原公告快照](https://web.archive.org/web/20240402020025id_/https://arxiv.org/list/cs/new) New/Cross/Replacement 全组三个界标至页尾；按 CL/LG、DC/AR/PL/OS/PF、AI/IR/MA、CV/RO 的主题切片，标题补检后核对原身份、题摘及必要版本。筛选边界见[发现记录](../_sources/daily-20240402/DISCOVERY.md)。 | 已检查 | 不是全学科召回；不以抓取的宽榜充作逐项队列 |
| SRC-MLCOMMONS | 04-01 二次报道触发 [MLPerf Inference v4.0 原公告](https://mlcommons.org/2024/03/mlperf-inference-v4/) 定点核验；原件 03-27。 | 已检查 | 无当窗新增轮次 |
| 表外：[AI21](https://www.ai21.com/blog/announcing-jamba/) | 03-28 官方发布、原模型卡及当窗 exact-v1；区分已发布架构及本次新增小模型消融。 | 已检查 | 未搬动既有发布归属 |
| 表外：[Apple ML Research](https://machinelearning.apple.com/research/realm-reference) | 定点核 ReALM 作者页（2024-08 正式发表）和当窗 arXiv v1，不扫 Apple 全年。 | 已检查 | 不是 08 月版本的评价 |
| 补检：[Glasgow 机构库](https://eprints.gla.ac.uk/312856/) | 凭标题补核 Shallow Cross-Encoders，回到 [Springer](https://doi.org/10.1007/978-3-031-56063-7_10) 03-22 出版正文；不按 arXiv New 重计。 | 已检查 | 无 |

未扫每周组；除表列触发外未扩大按需组。OpenReview 指定暂停项及其不可分等价材料不恢复。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Analyzing the Roles of Language and Vision in Learning from Limited Data](https://arxiv.org/html/2403.19669v1) | 2024-04-01 | 拆 prior/reasoning/examples/vision，防止把少样本分类的文字旁路误归给视觉；2+1+2=5 | 标准完成 | 仅报告：所测任务反证 |
| [AttentionStore](https://arxiv.org/html/2403.19708v1) | 2024-04-01 | 空闲会话 KV 分层保存、按队列和层消费时钟搬回；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#object-store-kv-reuse-需要-layerwise-object-identity) |
| [STRUM-LLM: Attributed and Structured Contrastive Summarization](https://arxiv.org/html/2403.19710v1) | 2024-04-01 | 对照摘要先对齐同一属性再列双方有来源的值，区别可比性与文本流畅；2+1+2=5 | 标准完成 | 仅报告：成对查询的局部结构化评价 |
| [Capability-aware Prompt Reformulation Learning](https://arxiv.org/html/2403.19716v1) | 2024-04-01 | 混杂质量的交互日志改用质量变化条件，推理时指定目标改写强度；2+1+2=5 | 标准完成 | 仅报告：图像评分器和改写实验 |
| [MIST](https://arxiv.org/html/2403.19738v1) | 2024-04-01 | 针对交叉属性的条件映射局部修正，分别评价目标与非目标概念；2+1+2=5 | 标准完成 | 仅报告：限定偏差指标、底模与概念 |
| [GOLD](https://arxiv.org/html/2403.19754v1) | 2024-04-01 | 合成蒸馏样本不只采中心；用学生 OOD 信号找新的训练样本；2+2+2=6 | 标准完成 | 仅报告：特定合成闭环 |
| [CLoRA](https://arxiv.org/html/2403.19776v1) | 2024-04-01 | 独立概念适配器注意区域相交时，按空间区域合成 latent 而非只平均权重；2+1+2=5 | 标准完成 | 仅报告：特定扩散适配器合成 |
| [Language Models Learn Rare Phenomena from Less Rare Phenomena](https://arxiv.org/html/2403.19827v1) | 2024-04-01 | 删除被测罕见构式仍能学到区分，相关构式干预分开记忆与泛化；2+1+2=5 | 标准完成 | 仅报告：反事实小语料与单构式 |
| [Localizing Paragraph Memorization in Language Models](https://arxiv.org/html/2403.19851v1) | 2024-04-01 | 局部指标能区分部分训练续写行为，但参数干预不等于删去所有保留信息；2+1+2=5 | 标准完成 | 仅报告：限定为受限模型的防御性记忆诊断 |
| [Jamba](https://arxiv.org/html/2403.19887v1) | 2024-04-01 | 首版技术报告追加混合比例与 ICL 对照，非模型/权重首发；2+2+2=6 | 标准完成 | 仅报告：具体比例和小规模消融不作通用规则 |
| [MambaMixer](https://arxiv.org/html/2403.19888v1) | 2024-04-01 | 多轴信号的条件选择不只沿 token，也能沿 channel 建状态；2+1+2=5 | 标准完成 | 仅报告：特定二维和时序验证 |
| [Towards a Robust Retrieval-Based Summarization System](https://arxiv.org/html/2403.19889v1) | 2024-04-01 | 固定摘要任务，系统改变检索集相关性及已有/外部冲突，分开评分；2+1+2=5 | 标准完成 | 仅报告：人工构成的检索摘要切片 |
| [MANGO](https://arxiv.org/html/2403.19913v1) | 2024-04-01 | 路线示例覆盖所有顶点不覆盖所有边，区别路径复述与重建；2+1+2=5 | 标准完成 | 仅报告：文字图导航的受控反例 |
| [CtRL-Sim](https://arxiv.org/html/2403.19918v1) | 2024-04-01 | 从固定日志回放改为条件化反应交通体，改变车辆测试时环境是否响应；2+2+2=6 | 标准完成 | 仅报告：民用场景仿真证据，不作安全保证 |
| [DiJiang](https://arxiv.org/html/2403.19928v1) | 2024-04-01 | 将预训练全注意力转成近似读出后短程适配，呈现重训与转换的取舍；2+2+2=6 | 标准完成 | 仅报告：作者核化和继承预算的局部比较 |
| [FairRAG](https://arxiv.org/html/2403.19964v1) | 2024-04-01 | 改生成条件的外部参考人口而非只改模型参数，分测多样性与保真；2+1+2=5 | 标准完成 | 仅报告：特定生成模型、参考库与指标 |
| [On Large Language Models' Hallucination with Regard to Known Facts](https://arxiv.org/html/2403.20009v1) | 2024-04-01 | 同事实三元组更换问法配对正误，再看层间读出演进；2+1+2=5 | 标准完成 | 仅报告：局部相关性，不写知识归因 |
| [Transformer-Lite](https://arxiv.org/pdf/2403.20041v1) | 2024-04-01 | 端侧动态形状、原位 KV 与低比特解码给出实测反侧：同 FP4 方案不同 GPU 无同等收益；2+2+2=6 | 标准完成 | 仅报告：端侧具体设备的运行时个案 |
| [Can LLMs Learn from Previous Mistakes?](https://arxiv.org/html/2403.20046v1) | 2024-04-01 | 把错误例子用在推理自检和训练两条路，分别测收益代价；2+1+2=5 | 标准完成 | 仅报告：特定推理任务，不替 LeMa 的等训练 token 证据 |
| [Mixed-precision Supernet Training](https://arxiv.org/html/2403.20080v1) | 2024-04-01 | 以低秩和分阶段训练支撑一个可取多预算子网的混精超网；2+1+2=5 | 标准完成 | 仅报告：SAM/分割及 BitOPs 代理 |
| [An Efficient Approach for Studying Cross-Lingual Transfer](https://arxiv.org/html/2403.20088v1) | 2024-04-01 | 分离语言与任务 adapter 来检查负迁移，源语言排序不是全目标通用；2+1+2=5 | 标准完成 | 仅报告：多语言 encoder 的实证边界 |
| [LeGo-Drive](https://arxiv.org/html/2403.20116v1) | 2024-04-01 | 显式将语言目标和执行可达性耦合训练，区别目标选错和轨迹不可行；2+1+2=5 | 标准完成 | 仅报告：民用导航仿真，不作道路验收 |
| [Accurate Block Quantization in LLMs with Outliers](https://arxiv.org/html/2403.20137v1) | 2024-04-01 | 共享指数块的误差取决于通道分组；可重排 K 但 Q 与位置配对须一致；2+2+2=6 | 标准完成 | 仅报告：单模型困惑度及原型布局 |
| [Motion Inversion for Video Customization](https://arxiv.org/html/2403.20193v1) | 2024-04-01 | 时序层与空间层功能不同，以视频局部条件表示而非重训整段时序权重；2+1+2=5 | 标准完成 | 仅报告：短视频生成的受限可控性 |
| [ConvBench](https://arxiv.org/html/2403.20194v1) | 2024-04-01 | 把逐轮感知/推理/生成与整段依赖分别评，暴露仅看最终答案的遮蔽；2+1+2=5 | 标准完成 | 仅报告：分层 judge 协议未识别一般因果 |
| [Relation Rectification in Diffusion Model](https://arxiv.org/html/2403.20249v1) | 2024-04-01 | 用主客体互换的关系对检验提示表示是否保留方向；2+1+2=5 | 标准完成 | 仅报告：指定方向关系的局部修正 |
| [ELITR-Bench](https://arxiv.org/html/2403.20262v1) | 2024-04-01 | 相同 ASR 会议原文比较单轮/连续追问，并测 judge 分辨率；2+1+2=5 | 标准完成 | 仅报告：有限转录数据和 judge 刻度 |
| [Latxa](https://arxiv.org/html/2403.20266v1) | 2024-04-01 | 新报告把低资源语言能力与知识密集能力分测，并给扩充语料与型号的比较；2+1+2=5 | 标准完成 | 仅报告：不重计一月首次权重发布 |
| [Draw-and-Understand](https://arxiv.org/html/2403.20271v1) | 2024-04-01 | 点、框、任意标记作独立视觉条件，区分目标定位与整图问答；2+1+2=5 | 标准完成 | 仅报告：特定训练与评测表示 |
| [LUQ](https://arxiv.org/html/2403.20279v1) | 2024-04-01 | 长输出不能用短答一致率直接代理；按声明与多样本支持关系估不确定性；2+1+2=5 | 标准完成 | 仅报告：一致度不是外部事实校准 |
| [LayerNorm: A key component in parameter-efficient fine-tuning](https://arxiv.org/html/2403.20284v1) | 2024-04-01 | 小参数预算不一定只能改低秩路径，也可选择输出归一化仿射量；2+1+2=5 | 标准完成 | 仅报告：BERT/GLUE 的子集适配 |
| [Balanced Data Placement for GEMV Acceleration with Processing-In-Memory](https://arxiv.org/html/2403.20297v1) | 2024-04-01 | 银行对称执行的 PIM 中，把 tile 放置和 SIMD 归约一起优化；2+2+2=6 | 标准完成 | 仅报告：解析模型非硬件实测 |
| [Towards Greener LLMs](https://arxiv.org/html/2403.20306v1) | 2024-04-01 | 同时扫描频率、TP、batch 和请求组成，看功率、每请求能量与延迟相互反转；2+2+2=6 | 标准完成 | 仅报告：硬件、workload 与控制策略局部 |
| [Learn "No" to Say "Yes" Better](https://arxiv.org/html/2403.20312v1) | 2024-04-01 | 图文训练加入流畅否定反事实，区分词匹配与否定语义；2+1+2=5 | 标准完成 | 仅报告：固定合成否定与 CLIP 对照 |
| [Convolutional Prompting meets Language Models for Continual Learning](https://arxiv.org/html/2403.20317v1) | 2024-04-01 | 连续适配不必为每任务保存独立提示池，用 layer-wise 共享基及相似度控制增长；2+1+2=5 | 标准完成 | 仅报告：视觉分类持续学习协议 |
| [MTLoRA](https://arxiv.org/html/2403.20320v1) | 2024-04-01 | 同一 backbone 的低秩更新按共享和任务专用双路径分工；2+1+2=5 | 标准完成 | 仅报告：视觉 dense prediction 个案 |
| [Gecko](https://arxiv.org/html/2403.20327v1) | 2024-04-01 | 教师不仅挖 hard negative，也能替换生成查询的原正例，解耦查询种子与相关性标签；2+2+2=6 | 标准完成 | 仅报告：FRet 配方与向量维度的局部对照 |
| [Learning Visual Quadrupedal Loco-Manipulation from Demonstrations](https://arxiv.org/html/2403.20328v1) | 2024-04-01 | 以参数化轨迹连接从视觉示教学到的高层规划与平衡/接触控制；2+1+2=5 | 标准完成 | 仅报告：家务样例和具身接口，不作通用自主性能保证 |
| [ReALM](https://arxiv.org/html/2403.20329v1) | 2024-04-01 | 在已识别屏幕实体的前提下，用保留相对布局的文本视图做候选消解；2+2+3=7 | 深入完成 | 整合：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md#视觉-artifact持久存在不等于进入本次可见上下文) |
| [MMStar](https://arxiv.org/html/2403.20330v1) | 2024-04-01 | 同题有图/无图/文本 base 三臂分开，避免把训练后文本得分差归因视觉；3+2+2=7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [Unsolvable Problem Detection](https://arxiv.org/html/2403.20331v1) | 2024-04-01 | 成对检查可答时答对与不可答时拒答，不以整体拒答率代表能力；2+1+2=5 | 标准完成 | 仅报告：限定多选 VQA 协议 |
| [HallE-Control: Controlling Object Hallucination in Large Multimodal Models](https://arxiv.org/html/2310.01779v3) | 2024-04-01 | 重要修订 v3（[v2](https://arxiv.org/html/2310.01779v2)）：加 LLaVA 1.5 对照；不重复评分 | 深入完成 | 仅报告：新增单族/固定 CCEval 切片 |
| [Learning From Mistakes Makes LLM Better Reasoner](https://arxiv.org/html/2310.20689v4) | 2024-04-01 | 重要修订 v4（[v3](https://arxiv.org/html/2310.20689v3)）：控制训练 token 数，区别多样本与纠错监督；不重复评分 | 深入完成 | 仅报告：相同 token 的局部反事实，不等同预算全控制 |
| [NeuPIMs: NPU-PIM Heterogeneous Acceleration for Batched LLM Inferencing](https://arxiv.org/html/2403.00579v3) | 2024-04-01 | 重要修订 v3（[v2](https://arxiv.org/html/2403.00579v2)）：新 GPU-only 基线、功率表及 TransPIM 条件；不重复评分 | 深入完成 | 仅报告：真 GPU 基线与模拟项不混报，未改变架构 owner |

## 4. 证据与知识整合

### [Analyzing the Roles of Language and Vision in Learning from Limited Data](https://arxiv.org/html/2403.19669v1)

首版 Methods／Figs. 3–4 操纵输出任务可见的图、语义描述、先验和示例，在有限样本分类中，文本路径可回收不少完整路径分数。文字所含描述与模型既有知识都构成信息，不是删除视觉后没有替代输入；不推出识别任务天然可省视觉。

### [AttentionStore](https://arxiv.org/html/2403.19708v1)

首版 §3.2–3.4：空闲会话的 KV 进入主存/SSD，GPU 计算当前层时预取后层，保存走异步路径；调度队列给主存预取与淘汰有限前视。§4.1–4.3/Fig. 16 在 4×A100 80GB、128GB DRAM、10TB SSD、PCIe Gen4 上以 ShareGPT 9k 会话合成到达时间，约 10k 轮热身后评约 22k 轮；所列 LLaMA/Falcon 采用 FP16、部分中间状态 FP32。对照只存历史 token 并重算（非等容量常驻/先进分层对照）。LLaMA-65B TTFT 约降 50%、prefill 约 2.0×；其他模型较高倍数不能代换，说明容量与命中影响结论。按层搬运、冷存取以及请求排队必须合算；不是生产尾延迟或净降成本保证。裁剪从保存的 key 分离位置再编码，§4.3.5 Tables 1–2 的困惑度/任务准确率没有认证保留 KV 等于对截后前缀 fresh prefill。Ch45 已覆盖按会话寿命定位层级与 transfer fence、按层流水、位置校正不能重造已经参与过的因果上下文三点，不重复扩写。

### [STRUM-LLM: Attributed and Structured Contrastive Summarization](https://arxiv.org/html/2403.19710v1)

首版 §§3–5/Tables 1–4：比较两个对象时，先从页面抽属性与来源，再跨对象匹配有用的属性对，按属性并排；评 250 个查询的行级比较帮助、来源一致和摘要层覆盖，并核自动评分与人评。蒸馏/多步审改同时改变模型与处理效率，未将吞吐倍率或评分器推广到其他 retrieval；成对证据有各自来源，也未证明真实世界陈述必真。

### [Capability-aware Prompt Reformulation Learning](https://arxiv.org/html/2403.19716v1)

首版 §5–6，Tables 2–3、Fig. 6：以日志中改写前后的评分差构造可调条件；分别对 SD1.4 与未见 SDXL 测 ImageReward/HPSv2。它支持从混合质量日志学习可调改写，而不是用户能力的因果测量；评分器与输入意图保真不互证，仍须支付额外改写调用和验证。

### [MIST](https://arxiv.org/html/2403.19738v1)

首版 §4–6/Figs. 2–4/Tables 1–2：只对目标条件相关的交叉注意映射做修改，在 Stable Diffusion 上分开报目标概念偏差分和未修改职业的像素差。后者在同种子比较有意义，不能证明任意语义或分布都保持；职业、属性分类器及关联偏差范围限定采用。

### [GOLD](https://arxiv.org/html/2403.19754v1)

首版 §3–4、Tables 2–3/10：T5-base 220M 学生和 LLaMA2-7B 教师；按学生检测到的分布外困难样本反馈生成并作过滤，和不同合成式蒸馏在分类/seq2seq 任务比较。增量是反馈驱动选数据，而非把教师当全任务上界；教师反复调用、学生再训练、OOD 代理错判与具体任务协议均实际有成本。

### [CLoRA](https://arxiv.org/html/2403.19776v1)

首版 §3–4/6，Fig. 3/10、Table 1：各已有概念 LoRA 的区域由注意图得到，抑制区域重叠再按语义 mask 融合各自 latent；和 Mix-of-Show、ZipLoRA 等以 DINO 相似度和用户比较评价。并非单个合成权重的常规一次前向；额外分支与更新付费，注意 mask 不保证多概念数量或绑定必正确。

### [Language Models Learn Rare Phenomena from Less Rare Phenomena](https://arxiv.org/html/2403.19827v1)

首版 §2–4/7，Figs. 2–4：以约 100M 词 BabyLM 训练，删除 AANN 本例、扰动相关语法，再与 4-gram/替换对照比较。本构式仍可偏好合法形式且随相关构式条件变动，反驳「只能背诵该表面模式」的强命题；难排尽所有线索，不能外推到任意语法、分布或人类习得。

### [Localizing Paragraph Memorization in Language Models](https://arxiv.org/html/2403.19851v1)

首版 Figs. 2/4、§7/Limitations：用 GPT-Neo 125M 对 Pile 切分逐字复现与非复现的两种续写人口，比较层间梯度/干预；结果显示分布式现象可以有更可区分的局部读数。exact match 只指该评测切片，不代表全训练成员、完整删除或隐私保障；仅采用防御性诊断边界，不复述提取步骤或样本。

### [Jamba](https://arxiv.org/html/2403.19887v1)

AI21 03-28 公告已展示混合解码架构、Attention 占 1/8、MoE 与发布权重；这里只收 exact-v1 §6.1 Table 4/Fig. 5 及 §6.2 的新对照。约 1.3B、250B 训练 token、无 MoE 的配置里，混合相对纯 Mamba/Attention 有收益，而 1:3 与 1:7 近似，作者选择较少 Attention 以节省计算。ICL 部分不能由单示例注意可视化确认因果；全模型参数容量、推理硬件和长上下文配置又不同，不宣布 1:7 为通用最优。

### [MambaMixer](https://arxiv.org/html/2403.19888v1)

首版 Fig. 1、Tables 1–5：token/channel 各做输入相关的选择并以跨层加权重用早期特征。ViM2 的同尺度视觉基线和 TSM2 的各预测时距表分开；后者部分基线引用外部报告，不能由这些结果保证任意语言序列适合以 channel mixer 替换注意或 MLP。

### [Towards a Robust Retrieval-Based Summarization System](https://arxiv.org/html/2403.19889v1)

首版 LogicSumm §3/Fig. 1 和 §5/Tables 2–4：七个预设场景分别操纵相关性、冲突及多文档干扰，比较仅要求忽略干扰的提示和对检索 context 有专门监督的 Mistral-7B Instruct。逻辑准确度与摘要评分不互换；训练数据与评估场景同设计，不能推断任意权威冲突均被正确处理或已验证生成代价不变。

### [MANGO](https://arxiv.org/html/2403.19913v1)

首版 §2–3/Fig. 2/Table 1：53 个文字迷宫中，walkthrough 走遍地点却未展示所有路线，用规则核验路径/目标推断，并把难度和是否作答分列；交集条件的 paired 比较不能同全样本成功率混报。不把游戏叙述结果当真实地图定位或机器人规划能力。

### [CtRL-Sim](https://arxiv.org/html/2403.19918v1)

首版 §3–4/Table 1：把固定交通回放换成基于 Nocturne 和离线数据的条件化反应体；在 1000 个测试场景、三个 seed，比对回放分布与反应式基线。可按条件测试交互，不等于分布真实或车辆实路安全；覆盖仍受模拟物理、训练数据、可控变量与成本限制。仅记录民用仿真评价机制。

### [DiJiang](https://arxiv.org/html/2403.19928v1)

首版 §3–4、Tables 1–3：用 DCT 实现的随机特征核近似转为线性读出，并从既有 Transformer 继续适配，比较 Pythia-410M 线性变体及 LLaMA2-7B 任务成绩。训练时间用 A800、吞吐系 2048 tokens 的设置；所谓新增训练开销小并未扣回原权重预训练，局部基准也不认证原 softmax 等价、长距回忆及同输入质量下生产吞吐。

### [FairRAG](https://arxiv.org/html/2403.19964v1)

首版 §§3–5/Tables 1–4 借可重采样的外部参考图像与轻量投影调整冻结生成模型的条件，消融查询修正、平衡采样、文字指令。所测 SDv2.1 的交叉人口多样性和图文保真是不同指标；参考库代表性、分类器和额外检索决定边界，不由生成中分布改善断言全平台公平或零成本。

### [On Large Language Models' Hallucination with Regard to Known Facts](https://arxiv.org/html/2403.20009v1)

首版 §3–5/Tables 1–3：取相同关系三元组的多问法中一对正误读数，比较 residual stream 投向词表后的目标轨迹。分类器在该人口可区分模式，不代表模型有已验证的知识状态；选择有同事实正确回答的子集并依赖有权读取层状态，不能直接用作外部事实判定或无权重 API 保证。

### [Transformer-Lite](https://arxiv.org/pdf/2403.20041v1)

首版 §§2.2–2.5/3.1–3.4，Figs. 4–6/Tables 1–2：符号 shape、sub-tensor 避免复制 KV，再分评 GPU 算子、M0E4。Snapdragon 8 Gen 3、prompt 128 的 Gemma 2B 在该引擎测 330/30 token/s（prefill/decode），对应 MLC-LLM 25/11；ChatGLM2 6B 对的是 CPU FastLLM，不合并。FP4 对 INT4 的三个矩阵在同 Adreno 上持平、同 Dimensity 9300 上约 1.33–1.56×，跨 GPU profiler 时间不可直接比。权重反量化 MAE 不是生成质量；连续热运行、并发与 SLO 为 `Not Disclosed`，不外推。

### [Can LLMs Learn from Previous Mistakes?](https://arxiv.org/html/2403.20046v1)

首版 §§4–6/Tables 2–5 将直接提示检查典型错误和正确/错误推理的联合训练分开。前者在所测 PaLM2/GPT-4 任务比基础 CoT 或 self-consistency，后者比仅正确 rationale 的训练；额外模型调用和 supervision 构造要计费。错误分类多由同模型生成，不能作独立原因标注；此证据不含 LeMa v4 那组成对训练 token 对照。

### [Mixed-precision Supernet Training](https://arxiv.org/html/2403.20080v1)

首版 §§3–4、Tables 2–3：基于 SAM 对分割约束试输入尺寸、宽深和位宽，使用 LoRA/渐进训练控制超网训练内存。作者给出计算与分割质量的局部 Pareto；BitOPs 是预算代理，不能直接转成端侧墙钟、温度或不同量化 kernel 的可部署性。

### [An Efficient Approach for Studying Cross-Lingual Transfer](https://arxiv.org/html/2403.20088v1)

首版 §§3–5/Limitations 与零样本结果：把 language adapter 与 task adapter 分开，对 mBERT/XLM-R 检查不同来源语言给多目标带来的干扰。部分预训练未见语言有进益，但没有一个来源对所有目标正向；具体任务、adapter 训练步数和多语言表征容量不可替一般语言相似度或 LLM 预训练配比政策。

### [LeGo-Drive](https://arxiv.org/html/2403.20116v1)

首版 §IV–V/Table II/IV 在驾驶仿真中，把语言预测的目标位置送入可微规划，让轨迹可行性反馈到目标表示，和目标/轨迹解耦及组合基线对比。所报到达与轨迹指标不认证全天候道路、碰撞风险或真实车规；场景、语言指令、感知准确性和实时延迟仍需另证。只采用民用测试中的接口取舍。

### [Accurate Block Quantization in LLMs with Outliers](https://arxiv.org/html/2403.20137v1)

首版 §§II-B–IV/Fig. 1/Table I：BFP block 共指数使小量在 outlier 同块时损精；按 K 投影的量级组织通道，需维持 Q 的配对及 RoPE 分组。只用 LLaMA2-7B WikiText-2 perplexity 比对所列位宽与布局；作者的静态重排与理想 footprint 不是完整模型低比特正确性、在线延迟或吞吐的证据。

### [Motion Inversion for Video Customization](https://arxiv.org/html/2403.20193v1)

首版 §§3–4/Table 1–2/Fig. 6：只向视频扩散模型的时间模块注入紧凑运动条件，比较基线、改 QKV 参数和只注中间层。文本与运动相似度可反向变化；视频短、源运动和外观并非可识别的独立因素，额外 inversion/训练也不等免费，不把向量操作称为物理控制。

### [ConvBench](https://arxiv.org/html/2403.20194v1)

首版 §§3–5/Tables 1–2 与附录 C：577 对话、215 任务中，同图沿感知/推理/创造递进，并由 ChatGPT-3.5 分轮/整体打分和与人工答案配对。逐轮报告可定位失败，但评分器、提示与样本同时决定读数；附录中给充分描述后仍可能推错，不能将所有后期错误归因于感知。

### [Relation Rectification in Diffusion Model](https://arxiv.org/html/2403.20249v1)

首版 §§3–4/Tables 1–3、Appendix E：主客体换位时保持关系词不变，用局部学习模块调整文字条件但不重新训练文本与扩散 backbone，用多模态 judge/FID/人评各测方向和画质。能修指定关系不代表普通描述或复合关系无退化；正文的表示分析不足以排除扩散采样本身对失败的贡献。

### [ELITR-Bench](https://arxiv.org/html/2403.20262v1)

首版 §§5–6、Tables 2/4、Figs. 1–2：271 道人工问答，原输入为有噪声 ASR 转录；形似追问和真正依赖历史问题另切片。GPT-4 的分数与人评有相关，却难支持细分 10 档；切片样本、seed 和 evaluator 不同，不从长 context 最大长度推断实际连续追问可靠性。

### [Latxa](https://arxiv.org/html/2403.20266v1)

首版 §§2–5/Tables 1–4，比较 7B–70B 持续预训练及新的低资源评价；4.3M 文档、4.2B token 的预处理/预算，与 [01-26 官方发布介绍的 1.72M 文档](https://www.hitz.eus/en/node/340) 不等同。Basque 多项选择中语言熟练与知识、阅读效果不齐，不能由本域分数推断一般对齐或新语种的持续训练配比。本窗仅收技术分析，不把家族首次发布往后搬。

### [Draw-and-Understand](https://arxiv.org/html/2403.20271v1)

首版 §§3–5、数据和 benchmark 表：SPHINX-V 由图像／视觉提示／LM 分别处理点框和自由形状，MDVP-Data/Bench 算法与采集覆盖多种界面。它不是直接由模型自由生成目标位置的同一任务；监督、标记分布和评测同时变化，细粒度问答改善不等真实界面操作、像素保真或安全保证。

### [LUQ](https://arxiv.org/html/2403.20279v1)

首版 方法和 Tables 1–4：用取样输出评价回答里的原子声明是否获其他取样支持，比较原 FactScore 相关与 select/ensemble 的答率。Gemini Pro 的约 −0.85 是特定基准上的相关而非置信校准；多输出共犯错、取样/NLI 费用及拒答改变人口，使得一致不能作事实证据。

### [LayerNorm: A key component in parameter-efficient fine-tuning](https://arxiv.org/html/2403.20284v1)

首版 Tables 1–3：用 Fisher 统计识别归一化分量，BERT-large GLUE 对照中只训 LayerNorm 也可接近若干完整/PEFT 分支。Fisher 是选择信号；可训练参数下降也不等整个反向图或服务显存同倍下降，不能外推到 RMSNorm/decoder、大模型生成或异任务训练。

### [Balanced Data Placement for GEMV Acceleration with Processing-In-Memory](https://arxiv.org/html/2403.20297v1)

首版 §§III–VI：按跨 bank 并行、同 bank row reuse、SIMD lane 归约决定 tile 形状和轮转；上界由可用局部内存带宽决定。GEMV 与单 token 代价来自特定原型参数上的解析比较，非 GPU/PIM 端到端实测，不能按报告峰值估计服务收益。某些窄/宽 tile 的跨 lane 归约抵消收益；新容量组织和图外开销必须重计。

### [Towards Greener LLMs](https://arxiv.org/html/2403.20306v1)

首版 §§III–IV，Figs. 1–15：DGX-H100/vLLM/Llama2-70B，按工作负载、程度、GPU 频率、TP、batch 分拆功率、TTFT、TBT 和总能量；较低功率可能因完成时间更长收益变小，降频在某些输入与负载下受延迟限。本文未建立 cross-GPU 策略、生产 P99 或固定 SLO 的统一最优，不将归一化结果写作绝对 kWh 或成本。

### [Learn "No" to Say "Yes" Better](https://arxiv.org/html/2403.20312v1)

首版 §3–4：配对原 caption 与保有词面的否定 caption、修改 CLIP 对比训练，再分报 CC-Neg 与所列零样本/组合性任务。支持在该数据与任务中削弱词重合捷径；语言模型生成的负例不保证每个关系真值，人、视觉分布和开放世界否定不能从平均值直接外推。

### [Convolutional Prompting meets Language Models for Continual Learning](https://arxiv.org/html/2403.20317v1)

首版 §§4–5/Tables 1–4/8：从 layer-specific 共享特征卷积生成任务提示，用类描述相似度决定多少新提示；在 ImageNet-21k 预训的 ViT 上分拆最后阶段平均准确率、遗忘及可训练参数。数据划分、视觉分类任务标识与先验类描述改变效果，不推出在线未知任务、长期生成服务或无遗忘。

### [MTLoRA](https://arxiv.org/html/2403.20320v1)

首版 方法与 PASCAL dense prediction 实验：共享低秩部分做多任务迁移，任务特定分支保留单任务自由度，在同套任务评价多目标质量/可训练参数。约 3.6× 的分母是可训练参数，不是 optimizer 内存、端到端时长或 decoder 线上 adapter 多租户收益。

### [Gecko](https://arxiv.org/html/2403.20327v1)

首版 §3.2/4.1/4.3：教师用种子段落生成任务与查询，再在取回的相邻段落中重选正例和 hard negative；§4.3 直接对照保留种子和由教师重标，不应把 FRet 与其他训练混合合并作孤立因果。1.2B Gecko 在 MTEB 的 256d/768d 平均 64.37/66.31；短向量意味着较少原始向量字节，不等索引延迟/最终 RAG 质量。教师标注、候选生成召回及假负例仍需校验。本次只保作者局部配方。

### [Learning Visual Quadrupedal Loco-Manipulation from Demonstrations](https://arxiv.org/html/2403.20328v1)

首版方法、Tables III–IV 与 Fig. 5：低频视觉 planner 消费点云与本体状态，输出世界坐标下的目标末端轨迹；快环将其映射至当前机身坐标跟踪。两环 cadence 不同，用世界坐标隔离机身运动与尚未更新的计划，而非直接反复发机身相对动作。用分层 RL、端到端 BC/视觉 RL 做模拟和少数实物家务比较；局部受扰回退不能证明通用障碍、不同接触动力学、安全范围及语言理解。

### [ReALM](https://arxiv.org/html/2403.20329v1)

首版 §5.3.2、§6 Table 3、App. A/Fig. 3：候选来自上游屏幕 detector，已有类型、边框与附近文字；按位置序列化给语言模型猜所指集合。Screen exact match（涉及的实体须全部正确）MARRS 83.5、ReALM-80M 88.9、3B 93.0、GPT-4 90.1；对照输入和训练条件异质，Unseen 数据 3B 97.8 比 GPT-4 98.4 低，不能据此宣布轻量模型普遍优于 GPT-4。训练／屏幕数据、向下游动作的覆盖率与同硬件端到端 latency 不由结果表证明。Ch75 在已有像素工作集后补充 typed 候选文本视图；快照绑定、行动资格、缺项时退回像素或请用户确认是工程推导。已独立核写后实际段落。

### [MMStar](https://arxiv.org/html/2403.20330v1)

首版 §4.1/4.3、§5/Tables 4–6：先以八个 text-only 模型排一批可走文字捷径样本，再由三位专家筛选 1500 题；因此筛选器人口会塑造结果。把同一题的图文 LVLM、无图 LVLM、原文本 base 分开做差：前两者比较图片提供后的分数变化，后两者比较在无图时跨训练阶段/模型的行为差；后者为启发式，通用知识、提示、训练差异和样本泄漏都可能混入。04-02 发布数据/代码不计本日。Ch66 在训练污染章节的 provenance 与行为探针首段之后补三臂协议。无图高分不等训练语料命中；无可比文本基座时不补第三臂。已独立核写后实际衔接；只采用通用评估方法，不纳入领域科学任务。

### [Unsolvable Problem Detection](https://arxiv.org/html/2403.20331v1)

首版 §§3–5/Fig. 3/Tables 1–3：按缺正确选项、图问不合和选项集合不合分设反例，Dual accuracy 配对要求原题答对、改题恰当拒答；只升拒答率会丢原题分。提示额外选项/说明和模型大小能改变结果；所测选项扰动不是开放生成、线上安全或人群校准。

### [HallE-Control: Controlling Object Hallucination in Large Multimodal Models](https://arxiv.org/html/2310.01779v3)

与 [v2](https://arxiv.org/html/2310.01779v2) 的相应 §3.2/Appendix 对读；名称变化不计机制，v3 Appendix A.8/Table 16 的 **LLaVA 1.5** 是新比较。在 LLaVA-13B 336x 同组有/无 indicator 对照，CHAIRi 11.24→8.91，coverage 34.00→35.94，CHAIRs 均为 54.00。区分每对象与每句层面，不能从其中一个指标下降推一般事实性或无幻觉，也不能从 v1.3 正文结果改判同一基线。仅报告这项增量，不重复采用旧控制机制。

### [Learning From Mistakes Makes LLM Better Reasoner](https://arxiv.org/html/2310.20689v4)

[v3](https://arxiv.org/html/2310.20689v3) 已有匹配样本数量的对照；v4 §4.1 新加 GSM8K 等训练 token 检验。5.8M token，LLaMA-2-70B CoT 82.1→LeMa 83.5，13B 64.2→65.7；匹配时通过补采 CoT 路径，训练 token 不等于样本、数据制备/教师费用或问题分布匹配。70B 加到 CoT 6.8M 作者只报 82.2；仍不推断所有任务、推理方式或生产训练预算都能收益。原文叙述引用的表号与标题不齐，数字以标题 `Performances with the same size of training tokens (5.8M) on GSM8K` 的表为准。

### [NeuPIMs: NPU-PIM Heterogeneous Acceleration for Batched LLM Inferencing](https://arxiv.org/html/2403.00579v3)

[v2](https://arxiv.org/html/2403.00579v2) §6/§8 已有 sub-batch 交错和两套数据；v3 的 §8.1–8.2/Fig. 12、Table 5、Fig. 15 增 GPU-only、功耗项与 TransPIM 对照。吞吐图覆盖作者的 GPT-3 配置、Alpaca/ShareGPT 长度分布与 batch 64–512。A100 40GB/PyTorch 为实测基线，NeuPIMs 是 cycle-level，功耗为模型估算，TransPIM 由作者另建模型且本来针对单 batch，不把这些读数全称硬件实测。采用范围是基线可比性与硬件假设，不另立 NPU-PIM 原理或引用宣传倍率。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。没有尚可执行的窗内待办。

- 外部隔离：Moonshot、智谱、百度、MiniMax 的当日官方完整技术目录、以及 Seed API 实返差额。表 §2/附 [发现记录](../_sources/daily-20240402/DISCOVERY.md) 已列现有入口及停止点，不支持零事件或 Books 断言。恢复材料为覆盖 04-01 的日期明确的官方历史列表、完整 API 分页，或具名的原始技术正文连同可靠发布日期；只重开对应来源及材料。
- 腾讯混元保持授权暂停；只在用户明确解除后回接 §2。未触发、不访问暂停的具名 OpenReview 来源。

后窗线索（不阻塞本窗）：Qwen1.5-32B 的 base/Chat 两仓当日 initial tree 都仅有 `.gitattributes`，可见 `Upload files` 提交在 04-03 UTC；官方技术说明明确标 04-02 +0800。该说明不搬日，也不由它反推其他变体或其他分发渠道的首公开。如果后来取得具名变体的同期公开完整工件，只重开相应 artifact 的日期判断。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

按原榜逐项对账 44 个候选及对应证据段，41 New / 3 Replacement 无重复；核 14 个每日入口、触发边界、贡献和 Books 处置。查漏补入 STRUM（同属性的来源对照）与 LogicSumm（检索冲突/权威和摘要得分分开）；按层抽检传统机器人控制、推荐、专用硬件、领域材料、早期正式发表和安全信号，不把宽榜当逐条队列。对读 Qwen 权重日期、Jamba 后补实验、Gecko 与 ReALM 公告、三项实质修订。PIM 模型估算不冒端到端实测。`apr02_v3` 以原文和相邻正文独立核对 Ch75 ReALM 与 Ch66 MMStar 的实际落盘；AttentionStore 的现有覆盖有对应层对象、状态寿命和位置段。V3、链接和空白检查通过，不将受阻目录计作已覆盖。
