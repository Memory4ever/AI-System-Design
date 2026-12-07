# Daily Research — 2024-08-10

**规范：** V3
**窗口：** 2024-08-09 ～ 2024-08-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:29:00+08:00

## 1. 结论

当天最值得留下的是 **长历史的存放方式与每一步的通信对象可以分别选择**。当 KV 已沿序列分片且 Decode 每步只有少量 Query，Tree Attention 让各卡读自己持有的历史，再合并局部归一统计；它没有少看历史，也没有改写模型的 Attention。已写入 Ch44，保留单卡分块、旧搬运路径和有限精度的比较边界。另一条系统线索是把不均衡定位到具体接口：MMScale 分开规划模态 stage 与重排不均匀样本；PEC 分开专家快照年龄、非专家状态的完整性和节点失效后仍可读的持久层；SCOOT 则把配置能否跑通与实际满足何种 SLO 分开。

本窗在 arXiv 当日榜的限定主题切片及机构入口收敛到 23 个材料家族：已完成 7 个深入审阅和 16 个标准审阅（含既有家族的三项重要修订、一项权重发布和一项补充技术论文，均不重算此前已公开的结论）。只更新 Ch44 一处；MMScale、PEC、裁判顺序偏差和合成数据/检索的证据分账已有对应机制，其余受限结果留作报告。所有数字均为对应原作者实验，未运行作者代码、复现模型或验证生产 SLO。独立复核已通过。

## 2. 来源覆盖

原始列表、主题切片、版本变化及抽检入口见[当日记录](../_sources/daily-20240810/DISCOVERY.md)。结果表示完成所述历史切片，不等于其他未归档入口没有材料。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)北京时间 08-08—08-13 两侧夹口；另核[模型变更日志](https://help-lb.openai.com/en/articles/9624314-model-release-notes) 08-12 与更早版本。 | 已检查 | System Card 08-08、SWE-bench Verified 08-13 不归窗；未见当日新机制。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Newsroom](https://www.anthropic.com/news?subjects=alignment) 定点检索 2024-08-08—08-12；查到[厂商 08-08 项目公告](https://www.anthropic.com/news/model-safety-bug-bounty)。 | 已检查 | 公告不提供新的模型或评估执行机制；无当前候选正文缺口。 |
| SRC-GOOGLE-AI | [Research 2024-08 归档](https://research.google/blog/2024/08/)可见 08-09 至 08-22；[Research 论文](https://research.google/pubs/)／[DeepMind](https://deepmind.google/research/) 定点查 08-09 两侧模型系统，按 arXiv Replacement 交叉核 Gemini 1.5 v4。 | 已检查 | HALVA 08-09 Blog 解释 5 月原稿；Gemini v4 未见实质同窗机制增量。 |
| SRC-META-AI | FAIR [页 13](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)至[页 14](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14) 的 2024-08/07 夹口；[08-09 Zoom](https://ai.meta.com/blog/llama-zoom-ai-companion/)和当日作者材料。 | 已检查 | Zoom 文是应用背景，Meta 的 Self-Taught Evaluators 修订由 arXiv 当日榜归属。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 08-08 Qwen2-Math 后到 08-09 Qwen2-Audio，核[作者公告](https://qwenlm.github.io/blog/qwen2-audio/)、7 月技术报告和两套权重历史。 | 已检查 | 仅收本次开放权重/可调用输入输出约定，不重算 7 月模型机制。 |
| SRC-DEEPSEEK | [官方更新日志](https://api-docs.deepseek.com/updates/)的 08-02—09-05 夹口，[DeepSeek GitHub](https://github.com/deepseek-ai)与当日 arXiv 定点交叉。 | 已检查 | 可见维护日志无 08-09 在范围内的机制事件。 |
| SRC-MOONSHOT | [Kimi 技术更新](https://platform.kimi.com/blog/posts/changelog)、[MoonshotAI](https://github.com/MoonshotAI)按 08-09 长上下文/推理/模型机制定点对照；仅回到 Mooncake 等可见原始项目。 | 已检查 | 现站没有可遍历的完整旧公告归档；未见具名 08-09 正文，不能证明历史公告无遗漏。 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停该来源及不可分割材料。 | 受阻 | 未检索或采用，不作无遗漏声明；只随用户恢复授权重开。 |
| SRC-ZAI | [首查 Research](https://www.zhipuai.cn/zh/research)、[zai-org](https://github.com/zai-org)和[发布说明](https://docs.z.ai/release-notes/new-released)，定向查 2024-08-09 GLM 架构、多模态与推理家族。 | 已检查 | 现站不能恢复完整旧动态页；未见具名落窗正文。 |
| SRC-BYTEDANCE-SEED | [官方论文查询](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)按 PublishDate 看 0/20/40 到 `has_more=false`，英文实返 47/声明 52；[技术 Blog](https://seed.bytedance.com/en/research)实返英 2/31、中文 2/43，游标见原始记录。 | 已检查 | 可见条目 08-09 无命中，声明总数与实返不符；不据此宣称完整，重开条件见 §5。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方文心更新说明](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)与 [ERNIE 作者仓库](https://github.com/PaddlePaddle/ERNIE)按 2024-08-09 文心模型机制定点交叉核。 | 已检查 | 现有页面不是逐日历史公告索引；未见有待恢复的具名正文。 |
| SRC-XIAOMI-MIMO | [MiMo 作者仓库](https://github.com/XiaomiMiMo/MiMo)、[官方研究入口](https://mimo.xiaomi.com/)的首代模型均在 2025 年。 | 不适用 | 该来源尚未存在。 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)/[中](https://www.minimaxi.com/blog)技术目录，定点定位 2024-08 前后 abab 技术发布与[当期官方新闻](https://www.minimax.io/news/3-billion-interactions)。 | 已检查 | 现站无法证明旧目录全量；现有材料未给出具名 08-09 新机制。 |
| SRC-ARXIV | [Friday 9 August 官方 CS 列表快照](https://web.archive.org/web/20240809013953id_/https://arxiv.org/list/cs/new)，读当天 New/Cross/Replacement 的限定题摘切片及相关修订信号；按论文 ID 联合分类，不按提交日。 | 已检查 | 该榜不覆盖全学科；官方来源与本窗实际查询止点见原始记录。 |
| SRC-OPENREVIEW | 遵守用户指定暂停边界；无须为当前候选使用被暂停的材料或替代路径。 | 未触发 | 未恢复暂停材料，不作覆盖声明。 |
| 表外：[Snowflake](https://www.snowflake.com/en/blog/arctic-tilt-compact-llm-advanced-document-ai/) | 反查 Arctic-TILT 是否与 05-02 原正文或 08-06 产品说明同事件，保留 2024-08-09 技术论文的新增实验，不重计首次产品曝光。 | 已检查 | 只核具名家族，不扫描机构其他研究。 |

未触发其余按需来源：采用旧基准、旧软件或已发表训练框架不构成对应的新轮次、版本或协议事件。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen2-Audio 发布](https://qwenlm.github.io/blog/qwen2-audio/) | 2024-08-09 | 新开放 7B/Base 与 Instruct 权重，将既披露的音频理解接口变成可独立核验的交付物；1 + 2 + 2 = 5 | 深入完成 | 仅报告：发布与 I/O 合同，不将既有架构重记为增量 |
| [Tree Attention](https://arxiv.org/html/2408.04093v1) | 2024-08-09 | 长历史 Decode 从转运 KV 改为汇总分块 softmax；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-DECODE` [Ch44 题下第 4 段](../../../../books/part-05-inference-system/44-decode.md#为什么单请求难以喂满-gpu) |
| [MMScale](https://arxiv.org/html/2408.04275v1) | 2024-08-09 | 独立设置模态 stage 布局，再处理跨 DP 和流水线内两种微批不均；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md)，受限 heuristic 留在报告 |
| [Partial Experts Checkpoint](https://arxiv.org/html/2408.04307v1) | 2024-08-09 | 稀疏专家按更新损失预算可分龄保存，主状态完整，重启可读不同层副本；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md)，分层试验留在报告 |
| [Zero-Delay QKV Compression](https://arxiv.org/html/2408.04107v1) | 2024-08-09 | 离线旋转乘入投影，在线计算与通信同时消费裁剪低维状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：校准和质量口径绑定实施路径 |
| [SCOOT](https://arxiv.org/html/2408.04323v1) | 2024-08-09 | 引擎配置按 workload 搜索，分开估计目标与隐藏可行性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定引擎与 trace 下的配置校准 |
| [Deeploy](https://arxiv.org/html/2408.04413v1) | 2024-08-09 | MCU 在编译时联合安排 tile 与驻留，分开 prefill 与自回归的内存压力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体芯片／小模型的可行性实例 |
| [TCloud](https://arxiv.org/html/2408.04104v1) | 2024-08-09 | 空间隔离基础上允许按细粒度微操作借闲置矩阵／向量单元；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟 ISA 验证不扩为硬件保证 |
| [Self-Taught Evaluators v2](https://arxiv.org/html/2408.02666v2) | 2024-08-09 | 重要修订：同对回答的呈现顺序对照及合成人类标签组合；不重复评分（[v1 原记录](../07/README.md#self-taught-evaluators)） | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的成对顺序控制 |
| [DocMath-Eval v2](https://arxiv.org/html/2311.09805v2) | 2024-08-09 | 重要修订：在同模型、同文档题集拆开全文输入、固定检索与 oracle 证据对照；不重复评分（[v1](https://arxiv.org/html/2311.09805v1)） | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) 区分实际检索与参考证据 |
| [TarGEN v3](https://arxiv.org/html/2310.17876v3) | 2024-08-09 | 重要修订：固定任务/流程跨生成器，比较语义上下文预算并加人工质检；不重复评分（[v2](https://arxiv.org/html/2310.17876v2)） | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) 区分合成数据支持、标签和独立评价 |
| [EfficientRAG](https://arxiv.org/html/2408.04259v1) | 2024-08-09 | 逐跳取出证据及终止分支改用小型 token classifier，最终回答仍由 LLM；2 + 2 + 2 = 6 | 标准完成 | 仅报告：开放域 FAQ 的迭代检索成本实例 |
| [Trans-Tokenization](https://arxiv.org/html/2408.04303v1) | 2024-08-09 | 用跨语 token 映射初始化新输入表／输出头，区分可共用的 backbone；2 + 2 + 2 = 6 | 标准完成 | 仅报告：翻译资源和低资源语言实例 |
| [Sparse Linear Regression 的多头 ICL](https://arxiv.org/pdf/2408.04532v1) | 2024-08-09 | 以训练后遮蔽和层探针区分前层预处理与后层迭代拟合；2 + 1 + 3 = 6 | 标准完成 | 仅报告：有限合成任务，不推广 LLM 电路 |
| [FRONT](https://arxiv.org/html/2408.04568v1) | 2024-08-09 | 先抽证据 span 再生成带标注回答，单独对齐 span—声明一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：引用与正确性拆评的受限验证 |
| [Img-Diff](https://arxiv.org/html/2408.04594v1) | 2024-08-09 | 用背景相近、对象局部替换的成对样本提供差异监督，新增过滤权衡；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体合成引擎、过滤和视觉 QA 实例 |
| [Diffusion Guided Language Modeling](https://arxiv.org/html/2408.04220v1) | 2024-08-09 | 用扩散提案承担属性引导，AR 解码器承担逐 token 实现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双模型、短续写的局部结果 |
| [Instruction Back-and-Forth Translation](https://arxiv.org/html/2408.04614v1) | 2024-08-09 | 同窗的 SFT 合成把动作拆为反向写指令与前向重写真实响应原料；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练数据、改写器与评价条件绑定 |
| [LaDiMo](https://arxiv.org/html/2408.04278v1) | 2024-08-09 | 先局部 FFN 蒸馏再决定哪些层和 token 值得稀疏化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部迁移与 GSM8K 退化并存 |
| [SeismicWave](https://arxiv.org/html/2408.04443v1) | 2024-08-09 | 调整稀疏检索早期扫块顺序后用文档邻接图找回近邻；2 + 1 + 2 = 5 | 标准完成 | 仅报告：索引级延迟—候选召回，不是端到端 RAG 收益 |
| [Puppet-Master](https://arxiv.org/html/2408.04631v1) | 2024-08-09 | 拖拽条件与持续读初始图分别限制目标运动与外观漂移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频生成运动先验，不入真实闭环动力学 |
| [UNLEARN](https://arxiv.org/html/2408.04140v1) | 2024-08-09 | 比较目标与保留任务子空间的交叠如何限制局部参数移除；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务分数变化不是数据删除或隐私证明 |
| [Arctic-TILT 技术论文](https://arxiv.org/html/2408.04632v1) | 2024-08-09 | 新披露 blockwise 编码如何将内存压力转移到 decoder cross-attention，并分项报告适配上限；2 + 2 + 2 = 6 | 标准完成 | 仅报告：文档 VQA／字段抽取分支，非通用长上下文 |

## 4. 证据与知识整合

### [Qwen2-Audio 发布](https://qwenlm.github.io/blog/qwen2-audio/)

[7 月技术报告 v1](https://arxiv.org/abs/2407.10759v1)已公开统一理解训练、Voice Chat 与 Audio Analysis，故不在此重算 architecture、训练或既有基准。08-09 作者公告正式开放 [7B](https://huggingface.co/Qwen/Qwen2-Audio-7B) 和 [7B-Instruct](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct)，对应 [Base](https://huggingface.co/Qwen/Qwen2-Audio-7B/commits/main)／[Instruct](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct/commits/main)版本历史仅支持工件存在和变更，不把早期 Git 提交时间当公开时间。发布事实是接受音频与文本、返回**文本**；Voice Chat 的输入可直接用语音，并非语音输出、实时双工或部署延迟承诺。未下载运行权重，不外推支持的设备、授权场景或线上 SLA。

### [Tree Attention](https://arxiv.org/html/2408.04093v1)

§5.1–5.3、Theorem 1、Alg. 3、Appendix §8–10：各卡持有同一 Query 和各自分区的历史 K/V。令 `O_i` 是第 `i` 分片的局部 Attention 输出，`L_i` 是该分片的 log-sum-exp，则以全局 `m=max_i L_i` 合并 `sum_i O_i exp(L_i−m) / sum_i exp(L_i−m)`。前提是对同一 Query 恰好覆盖所有有效 Key，mask 和缩放一致；无有效 Key 的分片贡献必须按所用后端的空块合同处理。Alg. 3 印式把已经指数化的量用于 max，§8 示例虽改用 `pmax(L_i)`，但仍先形成 `O_i exp(L_i)` 后再缩放；这不能签发未平移指数在实际 dtype 中稳定。这里采用的是先在指数内减 `m` 的代数分解，不是宣称照抄 v1 伪码能逐位等价。

§6 图 2–4 和 §7：延迟对照是 BF16、两侧单卡都用 FlashAttention-2、16 heads×128 的单 Attention block；128 H100、5.12M 历史是极长上下文端点，batch／并发和模型端到端 SLO 不作为结果。峰值内存另在两张 RTX4090 上用 JAX profiler 测单 block，不是同一 H100 实验。小消息 collective 的启动与同步仍在，训练／Prefill 的大量 Query 有其他重叠方式，单卡也不是该跨卡优势的证据。已有 [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)讲训练时的分片和归约，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)讲长期 KV 的容量和生命周期；本次只在 [Ch44](../../../../books/part-05-inference-system/44-decode.md#为什么单请求难以喂满-gpu)卡内分块下接入 Decode 的通信对象选择，由独立协调者核对写前证据与实际写后衔接。

### [MMScale](https://arxiv.org/html/2408.04275v1)

§2.2–2.3、§4–6：统一 Megatron 式布局简单，但视觉 encoder／语言 backbone／生成模块不具有同等 FLOPs 或传输形状。独立分配各模块的卡、TP/PP/DP 后，还要做 activation/gradient layout remap；同一 global batch 内先按视觉工作估计减轻对应 DP 组的最慢者，再按 1F1B 的气泡重排微批（将较短的 `p−1` 个留在尾部，并用前面的合适长度填相应间隔，§5.2、图 12）。第二步不是再改 GPU 布局，也不是简单交替长短。论文的贪心算法描述与近似比引用不足以证明实际部署计划全局最优。

§7 图 15–18、表 2–3：LAION-400M 处理后最长 8192 tokens；全量对照 batch 1920，是作者改造的 Megatron 基线，卡数相近但不总相同，72B/1172 卡的 54.7% MFU 与 9B/15B 的最高吞吐倍率不是一个结果。固定布局、只用随机器替换 data-aware 重排的小规模 A800 消融约 `1.03%–1.11%`，不能将全系统提速归给重排；没有验证跨任务同一训练轨迹或按 token 加权边角。现有 [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md)已经分别解释 stage partition 与样本成本偏斜、固定有效人口／loss 分母与 1F1B 依赖；[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)保留异构模态布局 owner。特定 1F1B interval 规则作为受限实例，不另写书。

### [Partial Experts Checkpoint](https://arxiv.org/html/2408.04307v1)

§3.1–3.2：每层只保存所选的 `K_pec` 个专家，但非专家状态须完整，可由 DP 分片收集；未保存专家从最近可用的旧状态恢复，不是同一步全局 snapshot。PLT 以丢失已路由 token 更新的份额为代理，归一量使用名义 `T×TopK`，容量限制会使实处理量低于名义值；不是单个任务或模型质量的保证。按累计未保存负载挑选需要额外 AllReduce；动态 K 在累积故障后提高覆盖，最多恢复到全专家保存。易失 CPU 快照和持久层可分别调 `K_snapshot` 与 `K_persist`，依赖节点故障域；故障节点不能使用已经失去的本地副本。ADPS 的按本轮负载重新分配不兼容既定 ZeRO/FSDP 分片。

§4、附录 A 与图 2、5–7：单节点 8×A30、DDP/Tutel、8 专家 GPT2-MoE/WikiText 和 SwinV2-MoE/ImageNet-1K。`K=1` 的 54.2% 是去 DP 重复后的体积；同配置相对每 rank 各写完整状态只少约 15%，不能把 ADPS 和 partial snapshot 的收益混为一项。双节点恢复是单节点模拟；被测验证损失与准确率并不能推出混龄轨迹等效，负载感知相对轮换也只有局部小优势。[Ch35](../../../../books/part-04-training-system/35-checkpoint.md) 的异步稳定快照和混龄链接已明确覆盖未提交状态、保存 token 代理与 MoEtion 恢复退路；双层 K 和消融是补充历史实例。

### [Zero-Delay QKV Compression](https://arxiv.org/html/2408.04107v1)

§3–6、图 11、18–21：先用校准序列离线估计 SVD 基，压缩坐标并入 `W_Q/W_K`，另一对并入 `W_V/W_O`；在线按层、token 和 QK/V 选保留维度，使计算和 Ulysses 式 sequence-to-head All-to-All 同时消费窄状态，而非先算全宽，再单独压缩已经完成的 cache。代价移到离线矩阵制备、质量回归、在线重要性分类和后端形状约束，裁剪不是无损旋转。两台 AWS p4de 各 8×A100 80 GiB、16 个客户端、多模型 The Pile/ShareGPT trace、2K 分片与 FastGen/定制 SP；用 H2O/GEAR 和 Oracle 对照显示长 prompt 的 JCT 空间，短 prompt 的额外操作可反过来吃掉收益；perplexity 限制不能泛化到任务质量或真实调度。保留为受限校准案例。

### [SCOOT](https://arxiv.org/html/2408.04323v1)

§III–V：把网格和手工参数表替换为昂贵黑盒试跑，GP 估计目标，随机森林以已试配置学习未知可行约束，另以并行建议换搜索时间。vLLM v0.4.2、Llama2 7B/13B、2/4 张 A10 或 A100、四类 trace，每次约 100 秒以 Poisson 到达重放；互动任务有 TTFT–TPOT 多目标，分类看 P95，离线推荐看请求吞吐。精度和全服务部署条件没有签收，图 8 有单目标 HEBO 更好而合成前沿 SCOOT 更好的例子，§V-D 并行过高也退化；§V-B 推荐吞吐方向文字与摘要不一致，不采 68.3% 笼统数字。它优化的是所测负载上的候选，不证明新服务一定可行或在线 SLO。

### [Deeploy](https://arxiv.org/html/2408.04413v1)

§III–VI：编译器把异构算子绑定、tile 与 buffer 生命期一起规划，再发出 C 和 L2↔L1 搬运；线性层可变成 NPU 支持的点卷积，固定权重可放 NMS，活跃 KV 仍由 L2/L1 数据路径付费。实板为 Siracusa 八核 RV32＋N-Eureka/NMS（0.8 V）；模型为 8 层、hidden 64、16 heads 的 TinyStories Llama，矩阵乘权重/激活 INT8、RMSNorm 的除法 INT32（§IV-C）。表 II 是 256 步自回归合计 0.75 s、125 mJ，换算约 340 token/s、490 µJ/token，输入长度、batch/并发和服务 SLO 未披露或非该 MCU 实验对象。23× 比的是每一步并行重算与有 KV 的累计生成，不是 prompt 并行 prefill 对照；自回归用 NPU 的额外收益仅 19%，搬运约占时间四成。没有不受上下文、RAM、算子支持或质量限制的 MCU 部署结论。

### [TCloud](https://arxiv.org/html/2408.04104v1)

§III–V：固定空间份额可隔离资源，却无法回收某一类空闲算力；分开 Matrix Engines 和 Vector Engines 的资源/指令，允许可回收的微操作借用，保留静态隔离 TCloud-NH 和两个时间复用基线。作者使用 cycle-level production-style NPU 模拟，不是实际租户板卡；图 19–23、表 III 有 BERT+DNN 混配的尾延迟和借用阻塞反侧，§V-F 图 27 的 Llama2-13B（batch 8、输入 512）与 BERT 等共置是另一切片，不是通用优先级或物理隔离保证。实际请求形状、混部资源和仲裁频率改变时需要重建可行性。

### [Self-Taught Evaluators v2](https://arxiv.org/html/2408.02666v2)

同榜 Replacement。从 [v1](https://arxiv.org/html/2408.02666v1) 的训练随机化与 HelpSteer2 对照出发，只审新差额：v2 §6.4–6.6 测人类标签初始化以生成合成 judgment、合成人类混合和选择后的指令分布，不能把“最优组合在某测集表现”推广为人类标注无用。Appendix A.3/Table 9 在同一 RewardBench 对比 winner 固定在首位/末位得 85.5%/91.1%，随机顺序的多个 seed 为 88.3%–88.9%；均值稳定并不消除成对偏差。A.4 更换合成训练生成器也是独立条件，不与原 v1 混成同一评估。已有 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)在 LLM-as-Judge 条目要求随机交换候选顺序、校准及独立参考；不将基准标签或作者 judge 视为世界真值。

### [DocMath-Eval v2](https://arxiv.org/html/2311.09805v2)

同榜 Replacement。[v1](https://arxiv.org/html/2311.09805v1) 已有金融文档问答数据、RAG 与 CoT/PoT 评测；只采 v2 §5.2、Table 3–4 和限制的新增证据。例如同一复杂长文档测试切片、相同 CoT，GPT-4o 从 RAG 切到全文时准确率 36.7%→40.3%，Mistral-Nemo 则 16.7%→4.7%；oracle 切片另改变证据信息条件，不能把某模型全文略强、输入上下文长或检索覆盖高写成一般优劣。作者的答案抽取会漏读，且未在本文调优各模型的领域训练；不作财务决策能力或成本比较。现有 [Ch76](../../../../books/part-07-agent/76-rag.md) 已分开实际检索、直接参考上下文和最终回答评价，保留本次受限性能对照而不另改书。

### [TarGEN v3](https://arxiv.org/html/2310.17876v3)

同榜 Replacement。[v2](https://arxiv.org/html/2310.17876v2) 已有任务条件生成、自纠标签与 SuperGLUE 下游对照；只采 v3 §5、Appendix A.2–A.3/H。Table 10 将可供生成的语义上下文降为 100%/50%/25%，全量条目表现较好，这同改样本数与覆盖，不能证明孤立的多样性因果；这里的 seed 是生成语义条件，不是拿原标注示例作训练种子。Table 11 固定任务、prompt 和流程替换生成器并训练同一 Llama2-7B，仅证本设置可迁。六位作者抽检约 2,700 条；不是外部评估、盲于标签的独立真值，也不等数据流水线无人工任务设计成本。[Ch27](../../../../books/part-04-training-system/27-data.md) 已把数据支持、监督资格与下游评价分账，不凭本地 SuperGLUE 消融改写普遍设计。

### [EfficientRAG](https://arxiv.org/html/2408.04259v1)

§3–5：小型 Labeler 提取 chunk 的桥接 token 并发继续／停止标记，Filter 从当前 query 和证据 token 构成下一跳 query；训练仍依赖 LLM 合成分解与 hard negatives，最后仍由 LLM 回答。HotpotQA、MuSiQue、2WikiMQA 中 Table 4 在相近迭代数下减少大模型调用和延迟，但其准确率列低于 Iter-RetGen 一行，不能把跳过调用说成无质量差。作者训练用 A100，表中延迟不是所有生产硬件或并发下的替换收益；错标终止不能后补中间证据，需保留多跳召回对照。

### [Trans-Tokenization](https://arxiv.org/html/2408.04303v1)

§3–5：用少量对照语言文本和 SMT 对齐，按软词汇映射把旧 embedding 的信息投到新表；Hydra 把目标 tokenizer、输入 embedding 及输出头配对，backbone 可共用（部分实验还微调相邻层或全部模型）。Tatar/Armenian 与 Dutch 资源量和训练范围不同，Tatar 低资源比较含共享词表 token、随机初始化等对照；表 1–4 的 native-token PPL 与翻译 ChrF 不是相同测量，作者标注 Google Translate 的社会媒体参照有潜在污染。依赖翻译覆盖和新 vocab 质量；不能当任意语言切头即服务的合同。

### [Sparse Linear Regression 的多头 ICL](https://arxiv.org/pdf/2408.04532v1)

v1 PDF §3–7、Figure 1：用合成稀疏线性回归训练后逐 head 遮蔽，首层多个 head 的损失作用较均匀；保留首层全部、后层仅保各层最高影响 head，在作者探针中仍接近原模型。线性 Attention-only 的构造和 probe 支持先预处理后优化的解释；它不是从真实 softmax LLM 权重证明唯一算法，更不能把后层 head 裁成通用拓扑。解释和干预的分工是这项受限实验的价值。

### [FRONT](https://arxiv.org/html/2408.04568v1)

§3、§5.1–5.2 和 §8：先监督生成支持性短引文，再让长回答消费引文，随后以引文—声明一致性构造第二阶段偏好；相对直接给文档 ID 的 Vanilla-SFT，以及 ChatGPT 先选 span 的 Prompt-Guide，Table 2/Fig. 5 在 ALCE/ELI5 等看 citation precision/recall。7B/13B、一次检索与有限人工核证下，引用 F1 改善不能替长回答正确性，作者亦报告正确率改善较小。引文不是独立事实源，检索无证据或引文不蕴涵声明时仍须单独失败。

### [Img-Diff](https://arxiv.org/html/2408.04594v1)

§3–5：从局部重绘对象的双图提取差异区域，按全图相似、区域与文字匹配、字幕差异等筛选精调样本。Table 4 改变阈值的 LLaVA-1.5-7B 消融显示过弱过滤反而较差，阈值也同时改变样本数，不能完全把变化归于因果视觉判断；MGM-7B 的多集合增益小于 LLaVA，移除对象扩展的结果也有波动。训练成本包含重绘、定位与标注，合成双图不能证明无背景伪迹或模型脱离字幕捷径。

### [Diffusion Guided Language Modeling](https://arxiv.org/html/2408.04220v1)

§3–5、表 1、4 与 §8：扩散从 prefix 生成句子级 latent proposal，属性引导作用于提案，预训练 AR 解码器继续逐 token 把提案变为文字。C4/OpenWebText 的固定 32-token prefix/续写与属性数据上的 PPL、MAUVE 和 Dist-3 各测不同对象；引导更强可降低文本多样性，附加扩散采样让短续写比若干基线更慢。它是对现成属性可控性的一条分工路线，不是扩散替代 AR 的整体速度或任意准确约束保证。

### [Instruction Back-and-Forth Translation](https://arxiv.org/html/2408.04614v1)

§2–5、表 1–2：先从 Dolma 的真实片段逆生成指令，再前向改写原片段使响应更贴合指令，同时保留直接蒸馏与旧 ClueWeb backtranslation。12.8K 的部分匹配数量对照和统一生成器的指令质量分析，支持有用数据在改写后松动原始网页质量门槛；不同改写器、过滤与 teacher 也改变分布，并非重写动作单因素的无限规模提升。7B/70B 与 AlpacaEval 的比较限所用 judge、基准与训练切片；不导出一般对齐或知识真实性。

### [LaDiMo](https://arxiv.org/html/2408.04278v1)

§4–5：把 dense FFN 切成候选专家，用原层 hidden input 和 FFN 输出监督小范围局部蒸馏，以路由置信度和层敏感性决定被替换层与激活数；没有从头训练 MoE。作者 8×A100 上用 DeepSpeed 和 vLLM 量部分 Llama2-7B 转换的吞吐与五样本 MMLU；图 4–7 随替换层增加可能掉质量，GSM8K 降得更快，语料针对性也会改变回归。较少激活参数不等少相同比例显存、跨卡通信或任意任务同质量。

### [SeismicWave](https://arxiv.org/html/2408.04443v1)

§2–3：先按查询权重决定倒排块处理顺序，再从中心候选查文档稀疏向量的 kNN 图。MS MARCO 的 SPLADE/SPLADE-v3 在给定索引内存比下测延迟与检索准确率，NQ 更密且分布不同，需要更大的索引预算。图 4 中块顺序本身帮助较低召回档却降低最高召回，邻接图补回部分遗漏，以构建时间和索引内存换查询收益；不是将 1.5× 预算和 2.0× 预算的结果混用，更不能把微秒级索引结果写为生成正确率。

### [Puppet-Master](https://arxiv.org/html/2408.04631v1)

§3.2–3.3、§5.2 表 2/3：把 drag 轨迹条件用于运动，让各帧可持续读第一帧作为外观锚点；与重复原图作为独立 cross-attention 分支和不同 drag conditioning 做 ablation。Drag-a-Move 的 100 视频、固定训练轮数／batch、关闭 classifier-free guidance 的对照支持对局部运动方向和生成质量的作用；数据筛选改变效果，作者解释分布偏移仍是假说。它生成外观一致的可控运动，不保证能推导物理交互或控制器能闭环纠错。

### [UNLEARN](https://arxiv.org/html/2408.04140v1)

§3–5、Table 1–2：比较目标任务与保留任务权重更新子空间，再选择性应用逆向扰动；和 Gradient Ascent、KGA 等比较时，神经网络的任务榜下降不能验证存储信息已不可恢复。GSM8K 与 arithmetic 的非对称结果尤其重要：一边可降低指定集分数并保留邻近任务，反过来区分失败；模型也可能继续有同样的底层能力。原评价只支持局部功能变化，无法建立可证明删除或隐私保障。

### [Arctic-TILT 技术论文](https://arxiv.org/html/2408.04632v1)

[5 月作者稿](https://www.snowflake.com/en/blog/arctic-tilt-compact-llm-advanced-document-ai/)已有 0.8B、单 A10、375K 输入与 DocVQA 宣布，[08-06 产品说明](https://docs.snowflake.com/en/release-notes/2024/other/2024-08-06-document-ai)也不是 08-09。v1 §3、Table 2 和 Fig. 4、8 新披露文本/版式/视觉融合及分块 encoder 如何把最长序列的下一处成本转移到 decoder cross-attention；训练用 checkpoint/随机保块，推理可重算 K/V projections。24GB 单 GPU、390K/128 是作者容量测试的特定输入／输出条件；不能推出所有页仍有等价证据召回或密集跨全文交互，短目标 VQA 的 TFLOPs 也不等服务墙钟。只收技术披露与分项对照。

## 5. 缺口与下一步

本窗报告与 Ch44 已落实并复核。已入选材料无须向用户请求正文。

本窗终态保留项，不用于“无遗漏”、候选或 Books 证据：

- [Seed 官方查询](https://seed.bytedance.com/en/public_papers)：当前论文及 Blog 可返记录少于声明总数，需要能覆盖 08-09 的冻结 API/目录、完整可核的分页响应或带同日日期的具名作者发布；得到后只复本日缺失条目，不重扫全年。
- [Moonshot](https://platform.kimi.com/blog/posts/changelog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/) 与 [MiniMax](https://www.minimax.io/blog) 仅有当前目录/日志及定点结果，不代表 2024 当时全部记录可恢复；若取得当日归档或具名原始发布，只重开该来源的同窗主题切片。
- Hunyuan 与指定 OpenReview 材料保持暂停，只有用户改变授权才重开；不能用替代入口填覆盖。

## 6. 复核

复核者：`root`（非报告作者 `aug10`）。
结论：通过

对读全部 23 项证据与 Books 决定和 14 个必检入口；定点复核 Qwen2-Audio 官方发布与 7 月论文、Arctic-TILT 前述作者披露与 v1 正文、Tree Attention 的分片归并及 v1 公式和实际 dtype 限制。重核 Self-Taught、DocMath-Eval、TarGEN 的真正修订差额；按主题抽查未入选的旧机构稿、窄应用、普通版本变化与安全信号，未把全部宽榜当队列。检查 Ch44 实际已写段落及前后段，原单卡分块与跨卡方案仍有各自适用区间。定点补齐暂停与 Seed 档案缺口后，V3 与空白检查通过。
