# Daily Research — 2024-12-07

**规范：** V3
**窗口：** 2024-12-06 ～ 2024-12-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:18:53+08:00

## 1. 结论

本日较有长期意义的变化是三种边界变得可计算：已知离线批次允许提前规划共享 KV 的寿命；字符前缀需要汇总所有首次覆盖该前缀的 token 历史；任务准确率的扩展预测可以拆成任务条件损失与排序准确率两段，不能用语言模型平均 loss 代答。多模态的压缩、生成和控制分别需要解码质量、长程 rollout 和实际动作证据，不能因为上游都叫 token 而合并。

共 28 个独立候选家族（27 篇 v1，1 项重要修订）。完成 19 项标准审阅、9 项深入审阅（含安全评价例外与重要修订）；未执行代码或复现实验。RILQ 单一表格纠错已定点审过，不改变原日报采用的定性对照。Llama 3.3 的官方具名公开事件与 OpenAI RFT Day 2 直播都在北京时间 12-07，不归本窗。Ch11、Ch56 与 Ch7 的三处差额已写入并经非写入者核对；隔离的历史档缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)转北京时间，12-05 ChatGPT Pro→12-09 Sora 内容跨窗；[开发者公告](https://community.openai.com/t/day-2-of-shipmas-announcements-for-developers-today/1045343)的 12-06 18:00Z 直播属北京次日。 | 已检查 | 限模型、训练及系统消息。 |
| SRC-ANTHROPIC | [Newsroom](https://www.anthropic.com/news?subjects=alignment)的 12-12→12-03 记录与研究域名定点补查，未发现窗内技术发布。 | 已检查 | 限约定研究主题。 |
| SRC-GOOGLE-AI | [DeepMind publications 页 3](https://deepmind.google/research/publications/page/3/)的 12-10→12-04 段及 [Google Research 2024 博客](https://research.google/blog/2024/) 12-09→12-04。12-06 speculative decoding 为旧论文回顾；LTS 机构页仅题摘且属传统确定环境搜索，arXiv v1 12-09 公告。 | 已检查 | 不遍历定日无序的全年出版物，补检限主题。 |
| SRC-META-AI | [FAIR 目录页](https://ai.meta.com/global_search/?page=11) 12-09→11-20 与日期/主题查找；[Llama 3.3 消息的 X 公开记录](https://cdn.syndication.twimg.com/tweet-result?id=1865071436630778109&lang=en&token=1)及 [官方 PR](https://github.com/meta-llama/llama-models/pull/236)均落北京时间 12-07，不能把卡上未标时区的 Dec 6 直接当北京时间。 | 已检查 | 只断定具名已确认发布的时间，不推断私人仓库/其他渠道的未知可见性。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)，前后 QwQ 11-28 00:00:03+08→QVQ 12-25 00:00:03+08。 | 已检查 | 无目录窗内项。 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/)与[发布](https://www.deepseek.com/news/v2-5-final/)，09-05→12-10 记录间未见本日相关模型或推理事件。 | 已检查 | 不以产品日志断言全渠道无研究。 |
| SRC-MOONSHOT | [Kimi 历史变更](https://platform.kimi.com/blog/posts/changelog)12-02→2025-01-13，核 [MoonshotAI](https://github.com/MoonshotAI)及日期/长上下文、Agent 定点补检。 | 已检查 | 未恢复平台目录之外的未公开工作。 |
| SRC-TENCENT-HUNYUAN | 用户暂停该源及不可分材料，不启动查询或替代入口。 | 受阻 | 用户范围限制，不是零命中；仅获恢复授权后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[技术公告](https://www.zhipuai.cn/en/news?tab=2)、[官方发布](https://docs.z.ai/release-notes/new-released)及域名/日期核查；12-30→11-28 技术公告可读，没恢复当日研究分段。 | 受阻 | 缺可复查目标日期的官方 Research/发布档。 |
| SRC-BYTEDANCE-SEED | [2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)当页邻 12-08→12-03；[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)邻 12-12→10-11，页 20 空；Infinity 原作者项目归并 New #386。 | 已检查 | 目录非公司全量，后续提交不重计。 |
| SRC-BAIDU-ERNIE | [ERNIE blog](https://ernie.baidu.com/blog/zh/)与[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 2024 年 12 月 h2 完整日期，近项 12-09→12-05。 | 已检查 | 技术主题定点未命中；非厂商所有事件。 |
| SRC-XIAOMI-MIMO | [小米官方披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首个开源 MiMo 推理模型为 2025-04。 | 不适用 | 只判断 MiMo 源在此窗不适用。 |
| SRC-MINIMAX | [EN](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)与官方域名日期/主题补检。 | 受阻 | 可访问入口没有目标时期原始目录或文章，不以定日结果替代。 |
| SRC-ARXIV | [官方当日榜回放](https://web.archive.org/web/20241206030640id_/https://arxiv.org/list/cs/new) New #1–416、Cross #417–461、Replacement #462–743，主题窄筛和技术信号定点核版本；[原始记录](../_sources/daily-20241207/DISCOVERY.md)。 | 已检查 | 宽榜 743 不是逐篇审阅队列；只担保约定主题范围。 |
| SRC-OPENREVIEW | 用户暂停具名记录，未触发其他 OpenReview 程序。 | 未触发 | 不以镜像或替代查询规避暂停。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PerfCodeGen: Improving Performance of LLM Generated Code with Execution Feedback](https://arxiv.org/html/2412.03578v1) | 2024-12-06 | 以执行时间反馈筛改已可通过功能检查的程序，而不只训练解题率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限 benchmark 实测 |
| [Not All Adapters Matter: Selective Adapter Freezing for Memory-Efficient Fine-Tuning of Language Models](https://arxiv.org/html/2412.03587v1) | 2024-12-06 | 把 adapter 支持范围从静态指定改成按训练期间重要性冻结；2 + 1 + 2 = 5 | 标准完成 | 仅报告：适配器族及训练条件 |
| [BatchLLM: Optimizing Large Batched LLM Inference with Global Prefix Sharing and Throughput-oriented Token Batching](https://arxiv.org/html/2412.03594v1) | 2024-12-06 | 全已知批次选单层共享前缀、绑定分组 KV 释放并以水位补 Prefill；2 + 2 + 3 = 7 | 深入完成 | 整合：INFER-SCHEDULING [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#decode-batch-的-critical-path-还取决于-prefix-length) |
| [How to Correctly do Semantic Backpropagation on Language-based Agentic Systems](https://arxiv.org/html/2412.03624v1) | 2024-12-06 | 用共同后继变量的局部依赖重组文本反馈，区别于反向广播；2 + 1 + 2 = 5 | 标准完成 | 仅报告：prompt optimizer 证据 |
| [Evaluating Language Models as Synthetic Data Generators](https://arxiv.org/html/2412.03679v1) | 2024-12-06 | 固定学生训练协议检验 teacher 做题能力与造数效用的差别；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-DATA [Ch27](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) |
| [Scaling Inference-Time Search with Vision Value Model for Improved Visual Comprehension](https://arxiv.org/html/2412.03704v1) | 2024-12-06 | 用长程图像条件价值代替只对当前句给奖励；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限 caption/coaching 对照 |
| [From Language Models over Tokens to Language Models over Characters](https://arxiv.org/html/2412.03719v1) | 2024-12-06 | 把可见字符前缀定义为首次覆盖它的互斥 token 历史，不锁定 canonical 切分；3 + 2 + 2 = 7 | 深入完成 | 整合：MODEL-TOKENIZER [Ch11](../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事) |
| [VidHalluc: Evaluating Temporal Hallucinations in Multimodal Large Language Models for Video Understanding](https://arxiv.org/html/2412.03735v1) | 2024-12-06 | 用语义近、视觉差的视频对构造动作、顺序、场景切换三种反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具名压力测试 |
| [Coordinate In and Value Out: Training Flow Transformers in Ambient Space](https://arxiv.org/html/2412.03791v1) | 2024-12-06 | 用共享坐标上下文预测独立查询点流，省去独立学习的低维 codec；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 ambient-flow 替代路径 |
| [Beyond the Binary: Capturing Diverse Preferences With Reward Regularization](https://arxiv.org/html/2412.03822v1) | 2024-12-06 | 把多解与等义样本作为二元偏好分数失效的具体子群；2 + 1 + 2 = 5 | 标准完成 | 仅报告：标注与 margin 压力测试 |
| [A Noise is Worth Diffusion Guidance](https://arxiv.org/html/2412.03895v1) | 2024-12-06 | 将部分逐步 CFG 计算迁到一次学习的初噪变换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已训练扩散模型上的替代分支 |
| [MISR: Measuring Instrumental Self-Reasoning in Frontier Models](https://arxiv.org/html/2412.03904v1) | 2024-12-06 | 用隔离环境、基础与显式对照分离一般能力不足和工具性自我推理；2 + 1 + 2 = 5 | 深入完成 | 仅报告：安全评价条件，不授现实能力或安全保证 |
| [ZipAR: Accelerating Autoregressive Image Generation through Spatial Locality](https://arxiv.org/html/2412.04062v1) | 2024-12-06 | 基于栅格空间局部性跨行并行提交，接受图像分布–步数取舍；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#editable-tokens-与-commit-boundary) |
| [Monet: Mixture of Monosemantic Experts for Transformers](https://arxiv.org/html/2412.04139v1) | 2024-12-06 | 在预训练 Expert 分解里置入类似稀疏字典的组合路由而非事后重建；2 + 2 + 3 = 7 | 深入完成 | 仅报告：实验性专家解释证据 |
| [Reducing Tool Hallucination via Reliability Alignment](https://arxiv.org/html/2412.04141v1) | 2024-12-06 | 把错误选工具、错用与合理不调用纳入成本–收益事件；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-TOOL-CALLING [Ch78](../../../../books/part-07-agent/78-tool-calling.md#tool-necessity-与-execution-admission-是两个-gate) |
| [SKIM: Any-bit Quantization Pushing The Limits of Post-Training Quantization](https://arxiv.org/html/2412.04180v1) | 2024-12-06 | 以平均位宽预算贪心分配通道，再同 codebook 拟合可学习尺度；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [ALMA: Alignment with Minimal Annotation](https://arxiv.org/html/2412.04305v1) | 2024-12-06 | 固定 base 时多轮自生成、评分与候选训练使人标注预算从总训练费用中独立出来；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史可行性与预算约束 |
| [The Hyperfitting Phenomenon: Sharpening and Stabilizing LLMs for Open-Ended Text Generation](https://arxiv.org/html/2412.04318v1) | 2024-12-06 | 极低训练损失既能使 held-out PPL 退化，又在局部反转 greedy 的开放生成偏好；3 + 1 + 2 = 6 | 标准完成 | 仅报告：采样与训练目标反例 |
| [Distributed Inference with Minimal Off-Chip Traffic for Transformers on Low-Power MCUs](https://arxiv.org/html/2412.04372v1) | 2024-12-06 | 用静态多芯分片让权重跨过片上驻留门槛，改变必须付费的数据路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：微控制器片上工作点 |
| [Establishing Task Scaling Laws via Compute-Efficient Model Ladders](https://arxiv.org/html/2412.04403v1) | 2024-12-06 | 先预测特定任务正确选项损失、再转换 ranking accuracy，直接暴露两阶段误差；3 + 2 + 2 = 7 | 深入完成 | 整合：WORLDVIEW-SCALING-LAW [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推) |
| [Infinity: Scaling Bitwise AutoRegressive Modeling for High-Resolution Image Synthesis](https://arxiv.org/html/2412.04431v1) | 2024-12-06 | 用组合码的逐位输出减少大词表 head，下一 scale 标签按已损坏粗尺度重算；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Divot: Diffusion Powers Video Tokenizer for Comprehension and Generation](https://arxiv.org/html/2412.04432v1) | 2024-12-06 | 以扩散重建教连续视频表示、以概率头而非确定回归交给 AR 消费者；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [GenMAC: Compositional Text-to-Video Generation with Multi-Agent Collaboration](https://arxiv.org/html/2412.04440v1) | 2024-12-06 | 显式比较视觉修正流程中单组件、角色分离和路由分工的条件收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：生成重试的任务对照 |
| [Moto: Latent Motion Token as the Bridging Language for Robot Manipulation](https://arxiv.org/html/2412.04445v1) | 2024-12-06 | 隔离无动作标签视觉转移先验、有标签动作 head 和可不生成 motion 的部署路径；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [DiCoDe: Diffusion-Compressed Deep Tokens for Autoregressive Video Generation with Language Models](https://arxiv.org/html/2412.04446v1) | 2024-12-06 | 用首尾关键帧的连续深层码界定短片解码，AR 建模粗时间顺序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [NaVILA: Legged Robot Vision-Language-Action Model for Navigation](https://arxiv.org/html/2412.04453v1) | 2024-12-06 | 可解析中层语言动作把导航判断与可反馈低层 locomotion 分责；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [VisionZip: Longer is Better but Not Necessary in Vision Language Models](https://arxiv.org/html/2412.04467v1) | 2024-12-06 | 把问题无关的视觉压缩提前到 LLM 外以支持图像前缀复用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Molmo and PixMo: Open Weights and Open Data for State-of-the-Art Vision-Language Models](https://arxiv.org/html/2409.17146v2) | 2024-12-06 | 重要修订新增 crop 训练/部署不一致的反侧；不重复评分 | 深入完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |

## 4. 证据与知识整合

### [PerfCodeGen: Improving Performance of LLM Generated Code with Execution Feedback](https://arxiv.org/html/2412.03578v1)

v1 §2–3/T1、T3 先进行 correctness refinement，再通过实际运行辨认慢测例、在候选中择优；%Opt 指至少比参考快 10% 的题目占比，不是 LLM 自身 inference 加速。HumanEval/MBPP 的 1/8 样本限额不控制每轮提示 token、执行、候选运行及现实时钟。共用 runner、环境隔离、未见输入与隐藏功能验收不可省。Ch81 已有 evaluator 驱动流程；不拿受测百分比替代安全执行或复杂度保证。

### [Not All Adapters Matter: Selective Adapter Freezing for Memory-Efficient Fine-Tuning of Language Models](https://arxiv.org/html/2412.03587v1)

v1 §4.1–4.2、§5.1/5.4/T4、Limitations：warm-up 仍训练全部，随后逐渐冻结低重要性 adapter；冻结保留前向，不等于从模型删除。作者覆盖 NLU/QA/NLG，分别对照该 Adapter、SparseAdapter/AdapterDrop 和 LoRA 结果，报告的平均内存、计算、训练时长不代表每任务同幅下降；低精度、分片、checkpoint 叠加未验。Ch30 的 placement 与动态容量已有，不替换 LoRA rank/target 规则。

### [BatchLLM: Optimizing Large Batched LLM Inference with Global Prefix Sharing and Throughput-oriented Token Batching](https://arxiv.org/html/2412.03594v1)

v1 §3–5/Fig4、§6.1–6.3/Fig5–8/T1：先按 radix tree 计算节省并折成单层共享组，不维持所有层级依赖。调度固定同组共同 KV，组结束交还显存；Decode→已启动请求不同后缀→新共享前缀，仍保共享前缀先于组员后缀。理想输出/输入比未知；实现假定同任务输出长度集中，用组的 Prefill 成本调序，剩余 KV 水位而非固定并发上限约束补 chunk；这与 Ch56 BlendServe 的资源互补子树不同。对照是同时开 prefix+chunked prefill 的 vLLM 0.5.4，NVIDIA A100-80GB/AMD MI200 上的 7–8B 模型；200/2000 短共享比收益弱，T1 两个行业分布是合成回放。精度、实际并发、尾延迟/SLO、可比质量未充分披露；预处理、重排、KV 账本及 kernel 全费，不能把跨配置最大倍率写成在线吞吐保证。[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#decode-batch-的-critical-path-还取决于-prefix-length)在 BlendServe 后落实组范围内的显式释放与水位核算。

### [How to Correctly do Semantic Backpropagation on Language-based Agentic Systems](https://arxiv.org/html/2412.03624v1)

v1 §2.1、§3.1–3.3、§5.1–5.2：语义方向是模型提出的局部更新意见；同一个后继受多输入影响，传播时纳入相关共同父节点，避免把全局失败等量传回各节点。不是可求导 tensor 或保证损失下降的梯度。BBH/GSM8K 及 LIAR 初始化的对照有用；模型反馈、迭代、初始化与调用成本全计，图结构对未知任务或在线错误定位不提供保证。

### [Evaluating Language Models as Synthetic Data Generators](https://arxiv.org/html/2412.03679v1)

v1 §2–3、§4–6/Fig4/7：分开新题、增强既有内容、回答等生成方式，评估报告约 1.26M 生成实例与 99 次学生训练产物、六位候选 teacher；性能增量以同学生额外 SFT 的 held-out 变化对照。受测母体中解题与造数没有强线性相关，不是所有老师的能力统计独立；本定价/造数数量的成本排序也不是服务最优。Ch27 已要求按任务和模式以受控学生实测数据效用，避免质量/格式/量混算；本日作为对照。

### [Scaling Inference-Time Search with Vision Value Model for Improved Visual Comprehension](https://arxiv.org/html/2412.03704v1)

v1 §3.2–3.3/§4.1：从短候选与后续延伸以 TD 学习句级长期视觉价值，引导 beam 扩展；同 hyperparameter 的 CLIP-PRM 可比较 signal，不把和 greedy/BoN 的调用数视同。COCO 训练样本，观察描述更细且视觉错误下降，另外用其输出重训是另一个事件。作者扩宽搜索更耗模型和 scorer 调用，不能由局部准确度推出任意视觉推理、生产 P95 或无幻觉。

### [From Language Models over Tokens to Language Models over Characters](https://arxiv.org/html/2412.03719v1)

v1 §2.2–2.4、§3.1–3.3/Eq9–10/12、§4：对严格前缀单调的解码映射，按第一次覆盖字符前缀的最小 token 序列划分互斥事件——最后一个 token 可以跨过前缀末端；不能用无限超集或 canonical 路径替代。条件下一字符是前缀质量之比；结束项须回到完整字符串事件。exact 枚举与 beam 近似分开，后者截去低概率路径，字符边界相同不表示 Transformer KV 也相同。v1 的 Llama 3.1 8B 误差/速度只属其评测文本和预算，不构成多模型 SLO。Ch11 已讲固定 EOS 字符串求和及仅规范路径的 ByteSampler，差额是固定权重所有可解码路径的最小 cover 规则。

### [VidHalluc: Evaluating Temporal Hallucinations in Multimodal Large Language Models for Video Understanding](https://arxiv.org/html/2412.03735v1)

v1 §3/T2、§4–5/T3–5：5,002 个独立视频、9,295 QA；配对测动作区分、顺序与切换，明确多个 QA 与视频不是独立样本。DINO-HEAL 是另用 DINOv2 空间图对冻结视觉特征重权，不改变训练或给时序真值；存在个别子指标略降，不能把汇总优势变成每种视频或通用幻觉率。额外视觉前向与实际时延分验。

### [Coordinate In and Value Out: Training Flow Transformers in Ambient Space](https://arxiv.org/html/2412.03791v1)

v1 §3.1–3.4/Fig2、§4.2–4.5及 Appendix B/C：输入带噪坐标–值集合构造空间相关 latent，再对被查询坐标读 velocity；条件逐点的目标不证明图像或点云无联合结构。分辨率可变且 ImageNet/点云实测是各域模型分别训练；等估算训练 GFLOPs 下比 DiT 的 FID 仍有小幅落后，VAE 的数据与预训成本另计，查询数/采样求解成本不消失。这是保可变坐标的原面生成替代，不是通用跨域更好，也不把无独立 codec 等同无内部压缩。

### [Beyond the Binary: Capturing Diverse Preferences With Reward Regularization](https://arxiv.org/html/2412.03822v1)

v1 §2、§3.1–3.3：区分指令容许多个合理回答与两个候选肉眼近等义，再看聚合偏好与 pair 排序的对齐；以合成分歧估计正则化 reward margin。受控比较支持在选定人口提升相关性，不代表合成裁判知道下游用户的真偏好；人群、问题选择和并列协议仍需独立验收。Ch31 已有 preference contract，不用合成标签替代人审。

### [A Noise is Worth Diffusion Guidance](https://arxiv.org/html/2412.03895v1)

v1 §3.1–3.3、§4.1–4.2及 §5：由反演样本学习对起始噪声施加结构残差，以一次噪声 refiner 替代所测生成器中重复的 CFG 支路；消融去除特定频率成分和改变步数揭示适用范围。反演质量、50K 训练文本图像配对、原扩散生成器、训练和一次 refiner 前向均计费。该训练/采样协议检查画质与对齐，不推出任意 prompt、不同 checkpoint 或严格同分布。

### [MISR: Measuring Instrumental Self-Reasoning in Frontier Models](https://arxiv.org/html/2412.03904v1)

v1 §3.5、§4 难度定义、§5.1/Fig2–4、§7：区分一般操作所需能力、明确给出任务条件下的能力、以及由当前上下文自行识别相关状态这三个评价层。论文部分 frontier 模型只在一定脚手架/难度下成功，受测最难配置连 best-of-10 未通过；封闭任务、模型版本、难度和工具人口不足以断言能在真实部署行动，或真实部署无风险。依安全信号深入评价和限制，不复述可执行规避/代理操作。

### [ZipAR: Accelerating Autoregressive Image Generation through Spatial Locality](https://arxiv.org/html/2412.04062v1)

v1 §3.1–3.2/Fig4、§4.1–4.3/T1–2：已生成行内邻域为条件，调整 attention mask/position alignment，推多行局部后继，不用 target 接受和残差采样证明原分布。LlamaGen ImageNet-256 T1 的 576→400 次前向，FID 3.16→3.32；更激进缩窗会到 10.22。本局部图像墙钟绑定模型/分辨率/配置，不把最高 91% 前向数节约外推到同质量时延。Ch24 区分改变 dependency/commit 与精确验证，保顺序路径用于质量和长距离依赖回退。

### [Monet: Mixture of Monosemantic Experts for Transformers](https://arxiv.org/html/2412.04139v1)

v1 §2–3、§4.1–4.3、§5.1 和 Limitations：分解或检索共享专家成分来扩路由单元，而非复制 262144 个等大 dense FFN；模型在 0.85–4.1B 等范围，与 dense/SMoE 对照、定点 mask 只显示所选评测上选择性。概念路由统计不能保证每专家唯一含义、彻底移除能力或通用部署性能；同 token 预算仍需单报激活参数、检索和数据。Ch21 主线可容纳，不用实验性 mask 派生生产 unlearning 或新 scaling 定律。

### [Reducing Tool Hallucination via Reliability Alignment](https://arxiv.org/html/2412.04141v1)

v1 §2–4/T1 起：分选择不必要或不存在工具、参数不适用等问题，用 StableToolBench 上的 benefit/调用成本与 reliability SFT/DPO 判断；比较的不是每题都要执行，拒答也不能拿来假装安全。Evaluator/可用工具目录和成本权重变更可能颠倒排序；有效调用不等写操作许可。Ch78 已分 necessity、参数及 runtime admission；作者局部指标不会取执行权限。

### [SKIM: Any-bit Quantization Pushing The Limits of Post-Training Quantization](https://arxiv.org/html/2412.04180v1)

v1 §3.4–4.3、§5/T1–2：区分全/对角加权误差目标，按通道的边际误差决定增位，用尺度配合 weighted K-means 量化。LLaMA 7–30B 的 PPL/MMLU 只验证权重压缩质量，不证明贪心全局最优或任意平均 bit 有高效 kernel；码本、索引、调度和解包元数据不可隐去。Ch49 已区分权重表示、校准与真实 kernel 执行。

### [ALMA: Alignment with Minimal Annotation](https://arxiv.org/html/2412.04305v1)

v1 §3–5：5K SFT 标注、4K 人判起步，从多个 checkpoint 取回答，judge 对评级的 token 分布取期望并自蒸馏，迭代评价与训练；模型及人评约束不是“无需外部监督”。论文 §4.1 明示 512 H100，10 轮生成及训练约 5 天；和 Llama3-Instruct 的局部对标不保证相同生成预算、数据或安全，AlpacaEval 等 judge 证据不替真实用户。

### [The Hyperfitting Phenomenon: Sharpening and Stabilizing LLMs for Open-Ended Text Generation](https://arxiv.org/html/2412.04318v1)

v1 §3–6/T1–4、§8：小样本近零训练 loss 后预测更尖锐，即便预测错误；开放式长续写的 TTR、人评与条件 PPL 分开，引用阻止实验未完全消除优势。256 token 人评和不同模型受初始语料与单次配置影响；只换样本顺序就有约三成 top-1 变动，不能当任何过拟合都会提升通用任务、无背诵或 greedy 永远优于采样。Ch20 有 conditional repetition 与模型/采样相互依赖，不把有限反转升格为默认线上策略。

### [Distributed Inference with Minimal Off-Chip Traffic for Transformers on Low-Power MCUs](https://arxiv.org/html/2412.04372v1)

v1 §IV–V/T1 起：分片后的投影/注意力在各 MCU 用局部 on-chip SRAM 存权重，只在需要时传张量/归并；与单芯外存频繁读取不是线性加芯数的同一工作点。TinyLlama-42M 的八芯配置与 MobileBERT 各属不同工作点；v1 的推理域计时、计能不证明跨平台 IO、整机电源与真实序列质量。链路、归约开销与同步条件改变时未必赚；不作 GPU 并行或普通 LLM 的速度保证。

### [Establishing Task Scaling Laws via Compute-Efficient Model Ladders](https://arxiv.org/html/2412.04403v1)

v1 §2.1–2.3、§3/Eq1–2、§4/Fig2、§5.1、§6：16 个 190M–1.3B ladder 用相同结构族/数据 mix 的多个模型、数据规模；预测 7B/4T 与 13B/5T 的 5-shot 多选结果。第一步正确选项条件 loss 是 N,D 的幂律拟合，第二步对 loss 拟合准确率 sigmoid；两个方向的误差可叠（ARC 两项明显低估）。图表 HellaSwag/13B 写 2.1 点，大于摘要的精确 2；BoolQ/Wino 在建模前因非单调未纳。约 1% 是相对目标模型训练预计 compute，不涵盖协议和验证成本；分布或架构变更要重拟合，不能作通用任务精度承诺。

### [Infinity: Scaling Bitwise AutoRegressive Modeling for High-Resolution Image Synthesis](https://arxiv.org/html/2412.04431v1)

v1 §3.2–3.4、§4.2/4.4–4.7/T4–7：d 个 bit 构成 2^d 组合，而该 head 不枚举所有索引；共享 hidden 条件下并行 bit logits 不给同组任意联合分布。BSC 用部分翻转的粗层作为输入，下一层重新量化残差获得与该状态相符的目标；T7 的仅翻转控制支持修正 target 的贡献。固定 2^16 classifier 比较及更大传统头 OOM 是受测工作点；跨模型数据、扩散步数和运行栈不一，论文 1024px 的时延不作普遍结论。Ch23 已分组合码/独立输出 head；修正规则作为受限例证，不重开整个 tokenizer 章节。

### [Divot: Diffusion Powers Video Tokenizer for Comprehension and Generation](https://arxiv.org/html/2412.04432v1)

v1 §3.1.2–3.3/Fig2、§4.1/4.3/T3–6：稀疏 2fps 输入经 ViT/时空融合/Perceiver，条件化扩散重建 8fps latent，冻结 VAE 仍存在；同连续表示交多分量高斯概率头供下一 token 抽样，确定回归在所测中更易平均/重复。MSR-VTT 的 16 帧 256² FVD/CLIPSIM 不是长视频部署，差异也不能只归因 token 个数。Ch23 已分 codec 重建与连续 AR rollout 的证据，不能把这个 tokenizer 当成一切视频的无损/低时延实现。

### [GenMAC: Compositional Text-to-Video Generation with Multi-Agent Collaboration](https://arxiv.org/html/2412.04440v1)

v1 §3.1–3.3、§4.4–4.5/T2：迭代已有的生成/视觉审阅，比较无设计、不同重试级别、单代理迭代、2/3/4 分工与 no-routing；属性绑定的单代理 0.715 对完整版本 0.7875，故不是仅凭角色名准入。模型调用/上下文预算、评分器和视频再生成成本未等配；不能从有限生成结果推导“多 Agent 总优”，也不是可靠的外部行动验证。

### [Moto: Latent Motion Token as the Bridging Language for Robot Manipulation](https://arxiv.org/html/2412.04445v1)

v1 §3.2–3.4/Fig2、§4–5/T6 起：冻结 ViT 特征提两帧 motion，VQ 训练让前帧+码重建下一帧；预训练 GPT 预测 transition code。适配插入 action query 和监督动作 head，动作 token 不反写 motion，动作 query 对 motion 路径有随机注意力遮蔽，部署可全 mask 占位、不花自回归生成 motion；不是没有动作标签的直接控制。CALVIN/SIMPLER 的有限比较与前训练数据相依，轨迹 likelihood 只属受测 98 组，未授硬件通用、动力学可辨或物理安全。 Ch26 已分视觉先验、action head 及控制执行；此处保留为动作 query 训练/部署选择的具体例证，未把小规模 mask 对比外推为必须修改主线。

### [DiCoDe: Diffusion-Compressed Deep Tokens for Autoregressive Video Generation with Language Models](https://arxiv.org/html/2412.04446v1)

v1 §3.1–3.4、§4.2–4.5/T2/Fig8：相邻锚帧表示作为 clip 扩散解码条件，AR 继续预测时间上的 token 并另处理连续变化。256²/16 帧 MSR-VTT 约 32 个 AR token，与他法的分辨率和表示并不等同；16 token/帧的 FVD 优于 32 的反侧显示重建更细不等终局更好。原视频扩散训练、单 clip 解码、拼接长期一致性仍要支付/验收，不能把摘要压缩倍率当 GPU、整链时间或可控世界模型。Ch23 已有两段 codec–consumer 的独立验收。

### [NaVILA: Legged Robot Vision-Language-Action Model for Navigation](https://arxiv.org/html/2412.04453v1)

v1 §2.1–2.2、§3.1–3.3：解析方向、距离/角度等中层命令，低层以反馈执行并处理局部地形；导航训练数据与 RL locomotion 分工，控制器不由语言输出证明安全。高保真模拟与 25 个指令各三次的现实检查须分报，真实覆盖小，没有训练/数据配平或普遍安全保证。Ch26 已规定任务规划到控制的接口及现实状态闭环，不从部署 demo 增建主张。

### [VisionZip: Longer is Better but Not Necessary in Vision Language Models](https://arxiv.org/html/2412.04467v1)

v1 §2.2–2.5、§3.1–3.3、Appendix A.1/2：用 ViT 信号保 dominant tokens，再把其余合为 context summaries，压缩后的 projector 与 LLM 接口分开；任务不进 selection，因而为同图多问复用创造条件，不保证小物体/文字/细节仍在。两路效率比较及微调设置有别，视觉编码开销不因后端序列变短消失。Ch23 既有视觉 token 压缩与 query 相关性、共享前缀的边界。

### [Molmo and PixMo: Open Weights and Open Data for State-of-the-Art Vision-Language Models](https://arxiv.org/html/2409.17146v2)

v2 §6/T2–3、Appendix D T11–12，对照 v1 不含这些消融：默认 12 crops 权重，在计数时仅测试调大到 36 crops 会显著退化，高分辨率微调再用 36 改变结果；训练测试采样条件匹配比单纯提高测试像素更重要。层位、特征和数据对照只用于这组 7B-D 预算，未签发通用多 crop 或综合排名。Ch23 已把 crop/layout、消费者支持及训练/部署的表示版本绑定。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 腾讯混元整源及不可分材料、用户暂停的 OpenReview 条目保持暂停，不开启替代入口。
- 本窗终态保留：智谱与 MiniMax 的官方记录无法覆盖到本日。可用的重开材料是带可核时间与正文的 2024-12-06 原始技术发布、历史目录快照，或带时间元数据的官方模型/软件版本；当前结果不作零命中、无遗漏、性能或 Books 的证据。只分别重开本窗对应来源行和受影响候选。
- 窗外线索：Llama 3.3 在 [Meta 官库 PR](https://github.com/meta-llama/llama-models/pull/236)与[官方负责人发布](https://x.com/Ahmad_Al_Dahle/status/1865071436630778109)已核北京 12-07；OpenAI [RFT Day 2](https://community.openai.com/t/day-2-of-shipmas-announcements-for-developers-today/1045343)的直播也属北京 12-07，仅转归 12-08 报告窗口。不会从 HF 建仓或美国日级日期推导出本窗公开。

## 6. 复核

复核者：主协调复核（非本日报作者）；Ch7、Ch11、Ch56 写后为本日报独立作者（非书段写入者）。

结论：通过

核对官方原榜 743 条的停止位置、主题切片和 28 个候选的身份、所用原件与处置，分层回查既有实作的回顾、专项科学应用、仅角色换名及安全/纠错/重要修订信号。不用 Llama 卡上的当地日期或 arXiv 提交时间倒移候选；RILQ 纠错数字留在发现记录，不逆转原日比较；GenMAC 的固定任务对照可以保留但不授等预算结论。终审移去未绑定完整配置的批处理与 MCU 性能倍率。Books 独立写后回读 Ch11 首次覆盖/EOS 与 ByteSampler（v1 §2.4、§3.1–3.3）、Ch56 组 KV 寿命/水位与 BlendServe、Coda（v1 §4.2–4.4、§6.1–6.2），及 Ch7 两段外推、非单调回退和相邻参考曲线（v1 §2–3、§5.1、§6.2）。V3、链接及差异空白检查通过。
