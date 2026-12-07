# Daily Research — 2024-07-24

**规范：** V3
**窗口：** 2024-07-23 ～ 2024-07-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:47:22+08:00

## 1. 结论

- Llama 3.1 公开了 405B dense 模型及可下载权重。厂商报告的训练路径、单节点 FP8 配置和运行时的互连测量分别回答不同问题，不能将其合并为 128K 生产 SLO。同期 Llama Stack 首版 RFC 另提议连接模型生命周期与 Agent runtime；参考实现的交付面比提案窄，接口形状也不替代执行权限或跨 provider 一致性测试。
- BOND 改变了训练目标：把在线 Best-of-N 的**胜者分布**作为模仿对象，尝试将多次采样及评分成本转到训练。新增设计与回退边界已写入 [Ch31 `TRAIN-RLHF`](../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性)。vTensor 的虚拟/物理分配与算子解耦、离散流的 categorical 迁移分别与已有 [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#trade-off)、[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#continuous-与-discrete-flow-的等价是有条件的)对照，不另起 owner。
- 本窗审阅 47 个唯一家族（11 项深入、36 项标准，含 6 个重要修订而不重复评分），Books 1 处整合、3 项已有覆盖。arXiv 原榜含 608 New、76 Cross、509 Replacement，均为入口原始行，不是待审池。以下性能均为来源所述条件内的测量或预测，没有独立实验复现，也不将资料缺口记作零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)原 `pubDate` 转北京时间，检查 07-18 至 07-24 两个相邻技术发布段，本日无条目 | 已检查 | 只对已恢复 RSS 时间片成立 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及官网域定日；[Circuits Updates](https://www.anthropic.com/research/circuits-updates-july-2024)原详情 07-31，窗外 | 受阻 | 本日 Research 完整原切片未恢复 |
| SRC-GOOGLE-AI | [2024 七月 Blog](https://research.google/blog/2024/07/)日期切片到月末，07-22→25；[DeepMind ICML 公告](https://deepmind.google/blog/google-deepmind-at-icml-2024/)不把会期当首公开 | 已检查 | Blog/精选不等全部论文目录 |
| SRC-META-AI | [Llama 3.1](https://ai.meta.com/blog/meta-llama-3-1/)、[研究详情](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)及同日 RFC、[治理说明](https://ai.meta.com/blog/meta-llama-3-1-ai-responsibility/)；CyberSecEval 3 仅记发布范围 | 已检查 | 未还原首日技术 PDF 的逐字历史版本；不取后续版本新增句 |
| SRC-QWEN | [RSS](https://qwenlm.github.io/blog/index.xml)的 06-07 Qwen2 至 08-08 Qwen2-Math 相邻段，无本日条目 | 已检查 | 只对已恢复 Feed 成立 |
| SRC-DEEPSEEK | [官方日志](https://api-docs.deepseek.com/updates/#date-2024-07-24)、[组织项目](https://github.com/deepseek-ai)及日期主题，07-24 Coder 升级及 07-25 API 窗外 | 受阻 | 未恢复当日完整研究档 |
| SRC-MOONSHOT | [Kimi changelog](https://platform.kimi.com/blog/posts/changelog)、[作者组织](https://github.com/MoonshotAI)与当日机制定点 | 受阻 | 现存入口未给日级 2024 技术归档 |
| SRC-TENCENT-HUNYUAN | 整源及不可分割路径按用户指示暂停 | 受阻 | 不计覆盖或零命中；仅用户恢复才重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released)、[作者组织](https://github.com/THUDM)限定 07-23 与 GLM 机制 | 受阻 | 无原日目录切片 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers) US/CN 游标 0/20/40；[Blog](https://seed.bytedance.com/en/research) US/CN 至 20/40，按日期和语言/多模态机制 | 受阻 | 论文行数与总数有差，Blog 可见下界 10 月；见[原始记录](../_sources/daily-20240724/DISCOVERY.md#每日原始入口切片) |
| SRC-BAIDU-ERNIE | [ERNIE 技术 Blog](https://ernie.baidu.com/blog/zh/)、[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[作者仓库](https://github.com/PaddlePaddle/ERNIE)限本日与模型机制 | 受阻 | 现存服务目录不等日级研究原件 |
| SRC-XIAOMI-MIMO | 本窗早于 [MiMo 首代项目](https://github.com/XiaomiMiMo/MiMo)公开 | 不适用 | 无 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[作者组织](https://github.com/MiniMax-AI)限当日模型；Agent Tech Blog 不作 2024 数据 | 受阻 | 未恢复当日日级技术档 |
| SRC-ARXIV | [7 月 23 日官方 CS 原榜回放](https://web.archive.org/web/20240723034057id_/https://arxiv.org/list/cs/new)，三段至末；12 分类分主题、同义词和相关标题补检，精确版本与筛选见[原始记录](../_sources/daily-20240724/DISCOVERY.md) | 已检查 | 不宣称全学科、所有主题或所有历史版本均读完 |
| SRC-OPENREVIEW | ICML 举办日期触发出版身份定点核[PMLR 卷首](https://proceedings.mlr.press/v235/)，07-08 正式发布，不扫会议库；指定 OpenReview 对象及替代路径暂停 | 受阻 | 暂停对象不计覆盖，不依据会期归日 |
| 表外：[TII Falcon2](https://falcon-lm.github.io/blog/falcon2-11b/) | 具名作者旧公告只作首公开/增量归因，与本窗精确 v1 技术报告对照 | 已检查 | 5 月已公开的模型与分阶段长度不重列 |

没有触发其他按需批次。仅查 [vLLM 同日作者技术说明](https://vllm.ai/blog/2024-07-23-llama31)以校准 Meta 发布的部署断言，不扫描每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Llama 3.1 / The Llama 3 Herd of Models](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/) | 2024-07-23 | 把 405B dense 训练、对齐和公开权重拉到同一个实际交付实例；2 + 3 + 2 = 7 | 深入完成 | 仅报告：具名交付配置，非普遍 dense/MoE 优劣 |
| [Llama Stack RFC-0001](https://github.com/ogx-ai/ogx/issues/6) | 2024-07-23 | 把一次模型推理与运行期 step/turn/session、上游生命周期 API 分开；2 + 2 + 2 = 6 | 深入完成 | 仅报告：历史提案与参考实现的差距 |
| [NNsight and NDIF](https://arxiv.org/html/2407.14561v1) | 2024-07-23 | 将激活读写干预变为可远端调度的计算图，而非向研究端搬运大模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者远端实验框架，不证明安全隔离 |
| [Learning Visual Grounding from Generative Vision and Language Model](https://arxiv.org/html/2407.14563v1) | 2024-07-23 | 用有真值标注的区域引导 VLM 生成对象属性与相对关系描述，对比扩标后的 grounding；2 + 1 + 2 = 5 | 标准完成 | 仅报告：现成区域标签及 RefCOCO 对照 |
| [Adversarial Databases Improve Success in RAG](https://arxiv.org/html/2407.14609v1) | 2024-07-23 | 加无相关库也能局部提高答题分，提醒准确率不能归因到证据利用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定选择题协议，不作医疗判断 |
| [Evaluating language models as risk scores](https://arxiv.org/html/2407.14614v1) | 2024-07-23 | 将选择正确与概率校准分验，比较指令调优前后的信心偏移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 Census 任务和概率读出 |
| [BOND: Aligning LLMs with Best-of-N Distillation](https://arxiv.org/html/2407.14622v1) | 2024-07-23 | 以正反向 KL 拟合择优后分布，将在线排序折入训练及移动 anchor；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性) |
| [Performance Modeling for Distributed LLMs](https://arxiv.org/html/2407.14645v1) | 2024-07-23 | 模型容量之外联合建模计算、内存、通信及复算，区分经验证区间与节点外推；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定校验范围和预测模型 |
| [Compact Language Models via Pruning and Knowledge Distillation](https://arxiv.org/html/2407.14679v1) | 2024-07-23 | 对多尺寸模型族比较结构剪枝、搜结构与蒸馏恢复，把增量模型预算与全家族计账拆开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Nemotron 路径，非通用架构搜索与成本律 |
| [∞-Brush](https://arxiv.org/html/2407.14709v1) | 2024-07-23 | 以坐标采样和神经算子连接跨分辨率条件扩散；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者高分辨率图像测量 |
| [Differential Privacy of Cross-Attention](https://arxiv.org/html/2407.14717v1) | 2024-07-23 | 将有限范围的 attention 查询近似与隐私会计独立建模；2 + 1 + 2 = 5 | 标准完成 | 仅报告：算子定理不认证整应用隐私 |
| [DISCO](https://arxiv.org/html/2407.14758v1) | 2024-07-23 | 在线场景语义连接全局导航和局部可供性控制，允许局部执行校正；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ALFRED 模拟 |
| [I Need Help!](https://arxiv.org/html/2407.14767v1) | 2024-07-23 | 相同任务下同时计算求助负担与有无外部信息的增益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：SQL 澄清评价 |
| [A Tale of Two Scales / Themis](https://arxiv.org/html/2407.14843v1) | 2024-07-23 | 在短时升配与稳态加副本之间有显式接力，约束延迟与资源费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已画像 DNN 推理链，非 LLM 通用自动扩容 |
| [Adapt2Reward](https://arxiv.org/html/2407.14872v1) | 2024-07-23 | 将失败视频聚类作为奖励判别约束，补视觉语言对齐只见成功轨迹的缺口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定机器人环境和任务 |
| [Seal](https://arxiv.org/html/2407.14875v1) | 2024-07-23 | 不更新底座时用文本输出分布监督语音桥接，测语音/文本示例是否可迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测语音理解任务 |
| [Falcon2-11B Technical Report](https://arxiv.org/html/2407.14885v1) | 2024-07-23 | 既有模型之后公开 batch 变更时间、失稳曲线与恢复策略；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单次轨迹不拆出 batch/LR 因果 |
| [Improving Context-Aware Preference Modeling](https://arxiv.org/pdf/2407.14916v1) | 2024-07-23 | 将欠指定偏好拆成情境选择与条件偏好两种错误；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定情境不等系统已推断正确情境 |
| [Generalization v.s. Memorization](https://arxiv.org/html/2407.14985v1) | 2024-07-23 | 用输入与输出 n-gram 共同追踪训练数据，与复现整条样本区分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：相关性不代表数据归因已识别 |
| [Audio-visual training for grounding](https://arxiv.org/html/2407.15046v1) | 2024-07-23 | 把能接入音频与用成对视听训练分开，通过需听问题查实际 grounding；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者视频数据和问答协议 |
| [Token-Picker](https://arxiv.org/html/2407.15131v1) | 2024-07-23 | 先用部分分数近似剪枝，再访问选中 KV 的完整数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用模拟，不是通用 GPU 结果 |
| [LongCache](https://arxiv.org/html/2407.15176v1) | 2024-07-23 | 将保有历史与单步进入 attention 的范围拆开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保有/搜索全历史不是无限容量 |
| [Brittleness of Image-Text Retrieval Benchmarks](https://arxiv.org/html/2407.15239v1) | 2024-07-23 | 用细描述和局部概念扰动检验二元配对的区分力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 caption 与检索人口 |
| [MIBench](https://arxiv.org/html/2407.15272v1) | 2024-07-23 | 独立考跨图对象对应关系与多模态 in-context 示例使用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线选择题和扰动人口 |
| [vTensor / FlexInfer](https://arxiv.org/html/2407.15309v1) | 2024-07-23 | 通过 VMM 保持连续 kernel 指针，独立延迟映射物理页并移出 block table 接口；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#trade-off) |
| [Dissecting Multiplication in Transformers](https://arxiv.org/html/2407.15360v1) | 2024-07-23 | 用输出位顺序与中间位监督测试学习乘法的进位瓶颈；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控合成小模型 |
| [ALLaM](https://arxiv.org/html/2407.15390v1) | 2024-07-23 | 新语言词表、水位配比与旧任务保持须联合验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两种语言与作者训练轨迹 |
| [Two Stacks Are Better Than One](https://arxiv.org/html/2407.15489v1) | 2024-07-23 | 固定较相近语料和架构比较翻译与语言建模目标，显示最合适的目标依模型接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所选多语任务与模型规模 |
| [Fundamental Limits of Prompt Compression](https://arxiv.org/html/2407.15504v1) | 2024-07-23 | 按压缩时是否已知下游 query，分别定义黑盒短 prompt 的率失真下界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定源分布与 distortion 定义 |
| [Compensate Quantization Errors+](https://arxiv.org/html/2407.15508v1) | 2024-07-23 | 在低比特权重/激活设置扩展可学习奇异值补偿的可更新子空间；2 + 1 + 2 = 5 | 标准完成 | 仅报告：量化质量并非服务净收益 |
| [Attention Is All You Need But You Don't Need All Of It](https://arxiv.org/html/2407.15516v1) | 2024-07-23 | 分开删 attention、MLP 与整个 block，并逐深度检查质量与延迟；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Llama-v2 局部对照 |
| [Discrete Flow Matching](https://arxiv.org/html/2407.15595v1) | 2024-07-23 | 随路径/后验构造有限状态间的概率转移率，不在连续 embedding 上直接走 ODE；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#continuous-与-discrete-flow-的等价是有条件的) |
| [Psychometric Alignment](https://arxiv.org/html/2407.15645v1) | 2024-07-23 | 相同平均正确率也可能按题错在不同地方，按 item 比较受测人群；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可拟合 IRT 的人群模拟协议 |
| [HaloQuest](https://arxiv.org/html/2407.15680v1) | 2024-07-23 | 把错误前提、信息不足和视觉难题分别考查，区分答出与拒绝作无根据推断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测图像和评分器 |
| [AssistantBench](https://arxiv.org/html/2407.15711v1) | 2024-07-23 | 用有明确答案但需跨站交互的任务分离“答对”和“给错答案”两个行为；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当时的浏览与页面环境 |
| [Do Large Language Models Have Compositional Ability?](https://arxiv.org/html/2407.15720v1) | 2024-07-23 | 单任务示例相同，分别测试输入分区映射与串接推理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定合成和语言任务 |
| [LongVideoBench](https://arxiv.org/html/2407.15754v1) | 2024-07-23 | 先定位跨时间指称窗口再推理，在 frame budget 条件下区分输入覆盖与识别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有字幕网页视频和离线问答 |
| [Stretching Each Dollar](https://arxiv.org/html/2407.15811v1) | 2024-07-23 | 让轻量 mixer 先读全图 patch，再把子序列交给主要训练计算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定训练配方与计费 |
| [Chain-of-Sight](https://arxiv.org/html/2407.15819v1) | 2024-07-23 | 让预训练少 token，fine-tune 通过多尺度 resampler 扩展，而非各阶段同粒度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者两阶段墙钟与质量对照 |
| [dMel](https://arxiv.org/html/2407.15835v1) | 2024-07-23 | 用显式离散 mel bins 和同类 decoder 比较声学、语义保留；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英语语音与独立声码器边界 |
| [SlowFast-LLaVA](https://arxiv.org/html/2407.15841v1) | 2024-07-23 | 固定上下文预算下把空间细节与时间取样拆成两路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结模型的离线视觉对照 |
| [Jetfire v2](https://arxiv.org/html/2403.12422v2) | 2024-07-23 | 重要修订：低位训练的额外任务与 GPU 对照；不重复评分 | 深入完成 | 仅报告：新增作者对照，不替代同栈训练验收 |
| [LLMC v2](https://arxiv.org/html/2405.06001v2) | 2024-07-23 | 重要修订：补校准序列与离群值迁移的实验边界；不重复评分 | 深入完成 | 仅报告：量化模型、方法与数据的新对照 |
| [What Matters in Transformers? v3](https://arxiv.org/html/2406.15786v3) | 2024-07-23 | 重要修订：大模型及校准样本量的额外直接对照；不重复评分 | 深入完成 | 仅报告：不把裁 attention 的余量推广到 MLP |
| [KVMerger v2](https://arxiv.org/html/2407.08454v2) | 2024-07-23 | 重要修订：增加 Mistral GQA 下的缓存合并对照；不重复评分 | 深入完成 | 仅报告：原合并方法在新增人口的检验 |
| [Q-Sparse v2](https://arxiv.org/html/2407.10969v2) | 2024-07-23 | 重要修订：新增固定块内 top-k，给稀疏计算结构约束；不重复评分 | 深入完成 | 仅报告：块结构不等实际 GPU 加速 |
| [Ada-KV v2](https://arxiv.org/html/2407.11550v2) | 2024-07-23 | 重要修订：增不等 head 长度的执行费用对照；不重复评分 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算) |

## 4. 证据与知识整合

### [Llama 3.1 / The Llama 3 Herd of Models](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)

同日[公告](https://ai.meta.com/blog/meta-llama-3-1/)的 Model Architecture 与 Instruction and chat fine-tuning 是本日可定年的正文：405B dense decoder-only、128K 配置、逾 15T token、逾 16,000 H100，以及用生成/筛选样本迭代 SFT、拒绝采样和 DPO 的路径。发布可区分 base、instruct 与系统守护组件；研究中另有视觉、视频、语音实验，不是当日同范围开放权重。训练稳定性是作者选择 dense 的理由，没有同预算 dense/MoE 随机对照，不是优势定律。作者所称单节点 FP8 是可部署配置，不是单卡或完整上下文下的时延保证。作为实现侧反查，[vLLM 同日说明](https://vllm.ai/blog/2024-07-23-llama31)在 16×H100、合成请求平均输入/输出 1,024/128 tokens 比较 2PP×8TP 与 16TP；结果随节点互连改变，不能转用到 128K、不同并发、模型质量或 SLO。后来的 `2407.21783` 只是同家族发行面，PDF 修订差异未知，仅用能从同日发布交叉确认的内容。

### [Llama Stack RFC-0001](https://github.com/ogx-ai/ogx/issues/6)

以 [07-23 首提交](https://github.com/ogx-ai/ogx/blob/417ba2aea0e014683806c8dea4d2de65968d6405/rfcs/RFC-0001-llama-stack.md) 的 Model Lifecycle、Agentic System、Sample implementations、Limitations 为界。与逐个框架绑定不同，它把 dataset、训练、评估、合成、评分、推理列成可实现的契约；应用侧分 step、turn、session，工具仍由 executor 按实际配置查找并执行。RFC 明说 Stack API 参考实现当时只有 inference 示例，另有 agent 演示；多 provider distro 尚是构想，不承诺可移植的权限、持久化、一致性或生产互操作。没有成熟对照或平台验收，不在 Ch84 将历史接口固化为通用规范。

### [NNsight and NDIF](https://arxiv.org/html/2407.14561v1)

§4–5 和 Figs. 2–3：把对层输出的读写包装为 proxy 节点和其依赖图，可在 NDIF 执行后返回所请求的值；区别于只供 logits 的接口，也不要求对方下载大模型。工作流示例表明多步干预可表达，不等于任意 Python 都能远端正确运行，或已验资源隔离、相同延迟与生产稳定性。

### [Learning Visual Grounding from Generative Vision and Language Model](https://arxiv.org/html/2407.14563v1)

§3–4、Tables 1–2 以人工目标区域为锚，由 VLM 补属性、对象关系和指称表达，用构建集训练后迁移到 RefCOCO 系列。减少的是手标文字而不是目标位置监督；caption 生成质量、训练集合与任务指标共同变化，不称纯无监督定位或真实任意图的区域真值。

### [Adversarial Databases Improve Success in RAG](https://arxiv.org/html/2407.14609v1)

Methods 的数据库构造及 §3 Tables 1–3 比较相同问答设置下无检索、相关文本库、无关文本库的正确率；部分模型在无关文档下也有上升。可采用的是**正向总分不单独证明模型使用了正确来源**；数据、提示和答案解析范围局部，无检索证据正确性、临床有效性或任意噪声增益的推论。

### [Evaluating language models as risk scores](https://arxiv.org/html/2407.14614v1)

Table 1、Figs. 2–4 对 ACSIncome 用预定回答 token 的概率读出风险，与排序信号、分箱校准分别比较；该切片中 base 常偏低置信、若干 instruct 配对偏高。不同提示/选项和合成文本化输入都可影响读数，不能从单个概率读出口提供真实人口或其他领域校准保证。

### [BOND: Aligning LLMs with Best-of-N Distillation](https://arxiv.org/html/2407.14622v1)

§3.1–3.2 Theorem 1 / Eq. 6 直接定义固定参考与平局顺序下择优后分布；§4.1–4.3 估计同题参考分位，用 forward KL 覆盖目标、backward KL 抑制当前策略在目标低概率区过度分配的质量，移动 anchor 逐轮重建目标。“低概率”是按评分器定义，不等事实错误。§5 的实用 J-BOND 用两个 anchor 样本及近似反向信号，§6 用 Gemma 2B/7B 对比 REINFORCE 与 EMA/周期锚的 reward–KL；§4 的 XSum 消融用 T5 摘要与 NLI 评分。这些是作者所测任务和评分，不验证等真实成本或消除 reward hacking。只把分布目标、单向模仿基线、锚身份、失败回退写入 Ch31，位于 InfAlign（以选择规则调整训练 reward）之后、Q-sharp（token 级引导）之前，保留三者分工。

### [Performance Modeling for Distributed LLMs](https://arxiv.org/html/2407.14645v1)

§III 与 Tables 1–2 分别用公开 GPT 训练时间、A100/H100 TP 下的 Llama 推理延迟校验模型；推理验证 batch=1、摘要/生成采用 200-token 的配置。内存占用随复算策略改变，矩阵形状决定计算或带宽主导；之后的节点、B200、内存扩展是分析预测，不是同一硬件上的实测，更不能给生产并发 SLO。

### [Compact Language Models via Pruning and Knowledge Distillation](https://arxiv.org/html/2407.14679v1)

§2 重要性筛选后的宽/深候选需短重训才重新排序；§4 Tables 1、3–4、12 说明直接裁后损失不能代表蒸馏后表现。以已存在的 Nemotron-4 15B 派生 Minitron，作者把派生学生训练 tokens 与训练三个独立模型的家族 FLOPs 分算（后者仍付 15B 底座）。搜索、teacher forward、数据混合及独立模型口径限制归因；未以较小 checkpoint 推算真实请求净费。

### [∞-Brush](https://arxiv.org/html/2407.14709v1)

§4–5、Fig. 2 和 Table 1：随机取空间坐标，把图和条件视为函数采样，用跨注意力神经算子建模条件，再按所需网格解读生成。以所测图像集的细节/结构与直接有限分辨率方案对照；展示的高分辨率范围与图像条件固定，非任意网格精确恢复、无限分辨率容量或通用吞吐。

### [Differential Privacy of Cross-Attention](https://arxiv.org/html/2407.14717v1)

§3 的相邻关系与 §5 Theorem 5.1 同读：为 bounded 输入下的 softmax attention 近似输出提供可分析的误差、存储和查询约束，并在给定交互模型讨论隐私，而不是把完整服务当作匿名系统。未见部署质量、服务级组合与日志泄漏验收；不推广到任意状态、解码或应用隐私。

### [DISCO](https://arxiv.org/html/2407.14758v1)

§3 Figs. 2–4 把在线维护的语义/affordance 交给粗导航，由局部 RGB/深度/对象状态确定精动作；Tables 1–2 分未见场景与去模块。受测为 ALFRED 模拟，无法把感知质量与闭环物理执行和真实安全等同。

### [I Need Help!](https://arxiv.org/html/2407.14767v1)

§2 把可提供的帮助量与执行正确率增量配对成 Delta–Burden 曲线；Tables 1–2 说明“问了能改善”与“知道哪例值得问”是不同能力，若干自判方法未稳定好于随机。给定 SQL 任务、模拟支持项和数据库执行答案，不将请求澄清次数直接写成用户价值。

### [A Tale of Two Scales / Themis](https://arxiv.org/html/2407.14843v1)

§3.3、§4–6：实现前画像组件延迟和队列，来不及启动副本时先给现有实例原地升配，待容量可用/负载稳定时换加副本；也测试策略切换与拒绝请求。真实 trace 回放但服务对象是被画像的 DNN 链，依赖可在地重配和稳定画像；SLO 违约减少不能直接外推到 GPU 上无法即时升配或 prefill/decode 解耦的 LLM。

### [Adapt2Reward](https://arxiv.org/html/2407.14872v1)

Fig. 2 在少量机器人失败视频上聚类，给每类训练失败文本提示以改变奖励区分面；Table 1、Fig. 4 比较动作任务外推及失败数据用法。能支持作者设定下奖励代理改进，失败分布未覆盖时仍可能误奖；不让视频匹配结果承担物理 verifier 或安全认证。

### [Seal](https://arxiv.org/html/2407.14875v1)

方法段以文本侧输出作教师，用 KL 训练桥接冻结 speech encoder 和冻结 LM 的 projector；Tables 1–2 分别读语音示例、文本示例、FSC/SLURP 指标。广任务零样本、语音生成和混合输入鲁棒性没有由这两项 SLU 对照建立。

### [Falcon2-11B Technical Report](https://arxiv.org/html/2407.14885v1)

5 月 [Falcon 作者稿](https://falcon-lm.github.io/blog/falcon2-11b/)已写权重、VLM、2,048→4,096→8,192、最终高质数据和可变 batch；本窗 v1 新证据是 §2.3 Fig. 2：首次从 2K 样本 batch 加倍约在 470B 已训 tokens，以后再逐次加至 32K，图中同列 loss 与触发回滚的尖峰累计，随 LR 降低也看到尖峰较少。单条内生 schedule 还有数据跳过/回滚，不能分离因果或制定通用增 batch 规则。Table 4 的分阶段 GPU 拓扑/并行度也不同，不能以吞吐差全归序列变长。

### [Improving Context-Aware Preference Modeling](https://arxiv.org/pdf/2407.14916v1)

PDF Fig. 1 分解隐含 context 的选择与已知 context 的偏好排序；Fig. 2 将给定 context 对照无 context，另测 Mistral CARM。增加上下文有帮助但并不自动被正确消费；实验受情境定义、gold preference 标签和任务人口限定，给对情境的评价不等于在线已推断对用户偏好。

### [Generalization v.s. Memorization](https://arxiv.org/html/2407.14985v1)

Figs. 2–4 用题目/答案 n-gram 共现、梯度相似和规模趋势连到 Pile/Pythia 等设置的 WMT、TriviaQA、MMLU。可支持题相关训练文本的关联信号，比只查逐字重合更细；不是随机删除/替换训练语料的因果估计，也未把相关、复述与泛化压成单一效应。

### [Audio-visual training for grounding](https://arxiv.org/html/2407.15046v1)

Fig. 2 采用分别编码音频/视频的桥接，Tables 2–3 与 vision-only、其他多模态设定并列，并补人工音频相关 QA。受测任务支持增加音频训练有益于部分音频证据题，而不仅仅是接口接收音频；仍受提示、视频数据与两路表示的联动影响，不能推广到任意视听任务。

### [Token-Picker](https://arxiv.org/html/2407.15131v1)

§3–5 以部分 score 与 margin 估计低概率项，在剩余 KV 读入前做查询相关裁剪；精度评估与 §5.1/5.2 的专用硬件对照分开。后者是带 HBM2 与相应片内缓冲的设计/模型，对同构缺模块基线，不把剪掉 token 个数换算成商用 GPU 服务加速、等质量或 SLO。

### [LongCache](https://arxiv.org/html/2407.15176v1)

§2.1/2.2 让每步从全历史缓存选取内容，再与局部/固定段共同进入有限 attention；§3 Tables 1–3 与 Needle 测试比较 Llama 3/Mistral 等受测窗口。注意力进入范围有限不是**历史驻留或候选搜索成本**有限，作者亦把优化 GPU 路径留为后续；插针检索不是任意超长生成正确。

### [Brittleness of Image-Text Retrieval Benchmarks](https://arxiv.org/html/2407.15239v1)

Tables 1–3 用相同图像的更细文字与不同语言概念扰动，对比原/改的 COCO 和 Flickr30k 检索及 R@1。这揭示两种 caption 可定义不同成功条件；改写和扰动改变任务难度，既不是模型自身能力变化，也不等线上跨模态检索可靠。

### [MIBench](https://arxiv.org/html/2407.15272v1)

§3、Table 2、Fig. 4 把多图指令/知识查找与图文示例式 ICL 分开，测跨图细小差别或示例顺序下的波动。构造的 distractor 和多选对比支持细粒度失败诊断，不给开放图像推理、真实检索或单图总分推断。

### [vTensor / FlexInfer](https://arxiv.org/html/2407.15309v1)

§5.1 Fig. 5 和 §5.4/6：kernel 接收连续 GPU 虚拟地址；host 管 handle、映射和前缀复用，KV 实体留在设备，需在 consumer 读之前确保映射就绪。并非让 CPU 搬每个 KV 或让分页算子自行缺页；延迟映射、前缀引用及回收另有成本。§7 在带 NVLink 的 8×A100 80GB、Yi 模型、vLLM 0.4.2、集成 FlashAttention 2.5.8 上测 kernel/单轮/多轮；改了 allocator 与 kernel 的整栈，不能把收益单独归于 VMM，亦未与 vAttention 做同栈同 kernel 比较。Ch47 Trade-off 已阐明保连续 VA、延迟分配物理实体作为独立分支，§分页状态如何交给其它算子已处理 consumer 合同；不再追加这组实现数字。

### [Dissecting Multiplication in Transformers](https://arxiv.org/html/2407.15360v1)

Figs. 2–3、Table 3 用受控位数的小 Transformer 比较正序/逆序输出及不同注意头，观察各位学习曲线与进位依赖。改写标签处理顺序会改变任务，而可视化头的分工不等已证明真实大模型的通用乘法电路。

### [ALLaM](https://arxiv.org/html/2407.15390v1)

§3 Figs. 2–4 比较合并 tokenizer 的 fertility、加入翻译样本的梯度波动与不同阿英比例，须同时检查旧英语与新阿语。比例/翻译质量、前置英语模型与训练预算共同影响，而非输出均分证明没有任何遗忘，更不把双语配比作其他语言通用值。

### [Two Stacks Are Better Than One](https://arxiv.org/html/2407.15489v1)

Tables 1–2 通过可比训练语料分别在双栈、单栈下比较翻译和语言建模等目标，报告五次运行波动。目标在不同架构下排名不同，故不能以单个 encoder 退步否决翻译目标；抽样语言、文本/下游任务与模型规模限定结论。

### [Fundamental Limits of Prompt Compression](https://arxiv.org/html/2407.15504v1)

§3–4、Fig. 2 约定黑盒 LM 与失真定义，将 query 是否为 compressor 所见拆成两个线性规划；Fig. 4 对应合成 Markov 源的最优曲线与压缩方法对照。允许已知 query 移动可达到的边界，但有限 source/模型与距离函数不能推出任意协议的统一信息率、安全上下文等价或全任务最优。

### [Compensate Quantization Errors+](https://arxiv.org/html/2407.15508v1)

§3、Fig. 2 把已有奇异值补偿扩展为受约束的学习矩阵；Tables 1–3 区分 W/A quantization 与 weight-only，检查 OPT 在不同读取上的 PPL/任务分。量化效果依校准、激活尺度和侧矩阵开销，未用实际运行时证明吞吐或显存兑现。

### [Attention Is All You Need But You Don't Need All Of It](https://arxiv.org/html/2407.15516v1)

Fig. 2 固定基本 block 接口，Tables 1–3 分开跳过全层、attention、FFN；在 Llama-v2 的所测浅/深位置，删除不同部件有不同质量曲线。这个实验是运行时跳过而非训练一个等参数小模型；不能把局部平均分和离线速度当保证长程检索或线上 tail latency。

### [Discrete Flow Matching](https://arxiv.org/html/2407.15595v1)

§2.3–2.4、Eqs. 12–15、§3：概率路径明确 source/target coupling 与 schedule。将源状态写为转移率矩阵的行时，非对角项非负，含对角项的每整行求和为零；对条件速度取后验平均才得到边际方向。小步采样是在当前位置把概率质量挪给可能的类别，不是取连续向量位移再任意量化。§4.1 150M OpenWebText 对比固定基本采样设置；1.7B 条件生成另有训练人口，代码表还有 oracle length 口径；§4.2 CIFAR10 随 NFE 的表现并非低步数处总占优。Ch24 的 categorical 迁移、coupling/schedule 与 sampler 归属已区分，连续投影等价须额外假设；不把此框架写成可缓存 AR 替代，未复现实现。

### [Psychometric Alignment](https://arxiv.org/html/2407.15645v1)

Tables 1–2、Figs. 3–4 用 IRT 看参考人口和模型的 item function；固定各人总分、打乱题目答题向量便可产生“均分看似不变、题目难度结构不同”的反例。能诊断所测问卷，但不拟合时无法下结论，不证明模型样本能代表真实群体或替代人工。

### [HaloQuest](https://arxiv.org/html/2407.15680v1)

§数据构造和 Tables 2–3 把假设为假、上下文不足与视觉挑战分开，混合真/生成图；Fig. 3 对比评分与人评的相关。模型比较需注意一些闭源模型的受测子集不同；分类诊断和评分相关不证明“假前提全拒绝”或任意多模态幻觉降低。

### [AssistantBench](https://arxiv.org/html/2407.15711v1)

§2.1–2.4 限任务答案可核、常需跨网站查信息；§4 Table 1 分准确与回答精确性，SPA 设计划分计划/当前页面/记忆。闭卷模型答对一些却更常发出错误，VLM 浏览器也可能不找到正确页面；浏览、数据时效和结果判分只代表受测环境，不向任意网页交付承诺。

### [Do Large Language Models Have Compositional Ability?](https://arxiv.org/html/2407.15720v1)

Table 1 控制 few-shot 示例的组合性，Figs. 2–3 区分同时对不同位置的映射与需要依上一步结果的复合。模型变大对两类并非同向，解释依合成任务及简化设定；不能把特定格式失败写成不存在组合能力。

### [LongVideoBench](https://arxiv.org/html/2407.15754v1)

Tables 2–3 和评测 §4 将 referring query 指定的证据窗口与最终回答区分，设置多种允许输入帧数并比较长短片。受测模型对看得到更多帧可能改善，不表明架构保证全视频记忆；字幕、抽帧覆盖、选项构造和闭源模型上限共同影响跨模型对比。

### [Stretching Each Dollar](https://arxiv.org/html/2407.15811v1)

§2.3、Figs. 3–4 的核心对照是先全 patch 混合再遮蔽，保留主要 transformer 的短序列；§4 检查与普通 masking、缩小模型等取舍。Table 2 的 H100 和训练费用绑作者配方，合成图生成、搜索和生命周期计费不可文字互换；不从局部 FID 推断任意数据或生产成本。

### [Chain-of-Sight](https://arxiv.org/html/2407.15819v1)

§2.2–2.3 将全局/局部 resampler 与微调阶段的 token 扩展分开；Fig. 4、Tables 1–2 的预训练墙钟比较与多任务质量回归限定在作者流程。预训练提速不意味着微调/推理总时延下降；低帧/低分辨率可见细节仍可能丢失。

### [dMel](https://arxiv.org/html/2407.15835v1)

Fig. 2、Tables 1–3 用 mel-filterbank 强度离散、统一 decoder，分别验 ASR、TTS 与声学重建，对照 HuBERT-LM 和 SpeechTokenizer。音频输出还需独立声码器，固定英语语料、token/训练设置与重建目的，不推广为对所有语种或流式吞吐最优。

### [SlowFast-LLaVA](https://arxiv.org/html/2407.15841v1)

§3 双路低帧率/高空间分辨、高帧率/强空间池化拼在同 context 预算；Tables 1–3 与后续消融对比训练免微调视频接口。冻结模型得益于分配可见信息，不免去帧选择、编码/池化成本，也不承诺对镜头突变或预算外片段完整覆盖。

### [Jetfire v2](https://arxiv.org/html/2403.12422v2)

保留 v1 的 per-block INT8 数据流，首版不是本窗新论文。此版对线性与非线性算子低位流相对 per-token SwitchBack 的消耗给出补证，新增受测训练质量切片与 Appendix Table 11 的 RTX 3090 实现对照。比较对象、shape 与代价随 kernel 变化，原论文用 RTX 4090 的训练对照也不能和新的 3090 表格混作同一速度；不替代 FP8/Hopper 或真实分布式效率验收。

### [LLMC v2](https://arxiv.org/html/2405.06001v2)

5 月首版已有校准数据来源差异；本窗 v2 深读 Tables 1–3、6：在选定 W3/W6 方案下对实际文本及扰动比较顺序/内部逻辑，另以 Llama-3-8B 比 smoothing/rotation 从何处改变离群、PPL 与重建。离群代理较低不必然低 PPL，down-proj 的处理和 GPTQ 组合会改变排序；结果只给作者受测模型和算法组合的可比条件，不选择通用 calibration 或 deployment 方法。

### [What Matters in Transformers? v3](https://arxiv.org/html/2406.15786v3)

v3 新增 Llama-2-70B 的模块删除对照和较明确的 calibration 规模稳定性证据。对同一模型的 attention sublayer、FFN、整 block 不是等价预算：附录中的大模型 attention 相对稳，但 MLP/整 block 的退步不能由此消掉。样本量稳定性来自指定校准与相似度观察，不能推为任意数据/模型都无需校准或存在部署节省。

### [KVMerger v2](https://arxiv.org/html/2407.08454v2)

与 [v1](https://arxiv.org/html/2407.08454v1) 的 Llama2 相比，v2 §5.1–5.2 Table 1 将 Mistral-7B-Instruct-v1.0 纳入 50%/35% 保留实验。H2O 在这一 GQA 对照用同 KV group 内 query attention 平均图，基线语义不可省略。首版的 Llama2 插针测试不是本版新增；新增结果限局部任务与预算，未隔离 GQA 本身作用或硬件收益。

### [Q-Sparse v2](https://arxiv.org/html/2407.10969v2)

v2 的 Block Q-Sparse 把全向量 top-k 改为固定块内保留 `k`，在 §4.2 Fig. 7 比相同名义稀疏度的训练（300M/700M、16:32），§4.4 Table 4 补 SFT 任务对照。这使消费端有显式块结构，而不是承诺任意 GPU 的硬件快路径；mask 元数据、支持的 N:M 比例、精度与实际去稀疏化开销要单验。只采用训练/质量证据，不声称等质量 batch 吞吐。

### [Ada-KV v2](https://arxiv.org/html/2407.11550v2)

v1 已有 LWM 与 per-head 质量预算，v2 新增 Appendix A.4 Figs. 7–8 的等总预算原方法/自适应方法及 Full Cache 内存和 Decode latency 对照；在所测 needle workload，4 类裁剪相互的速度接近，对 Full Cache 的差额主要包含被裁的读取量，不是 adaptive budget 单独的加速。Ch45 已分固定总预算、head-aware 质量和执行成本（不保证压缩率兑现为吞吐）；不为该局部图再增 Books。

## 5. 缺口与下一步

### 本窗终态保留项

- **隔离的 2024 机构目录缺口：** §2 的 Anthropic、DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 曾尝试现存官方目录、邻日原件与限定日期的官网查询，仍缺可定位 07-23 的官方档案；其中 Seed 是可见条数少于目录总数。若恢复 07-23 的官方目录/公告或历史存档，按该源只重开当日语言、多模态、训练/推理机制切片。当前不用于候选、Books 或无遗漏断言。
- **首日 Llama 技术稿：** 可采用 07-23 作者公告和原研究详情共同证明的发布内容；未确认首日 PDF 的完整逐字正文和后版差异。只有当首日存档/精确 hash 可得且涉及关键论断时，重开 §4 的 Llama 段；不从后来 arXiv 版重建未知当日细节。
- **按用户暂停：** Hunyuan 全源及不可分割路径、指定 OpenReview 对象与替代路径不参与正面证据，不作抓取恢复任务；待用户明确解除才重开。AI for Science 不在本窗范围。CyberSecEval 3 仅记公开与防御治理，不复现攻击流程、不授权任何安全结论。

## 6. 复核

复核者：`/root`（非作者，首批准入两批及日级终审）
结论：通过

2026-12-03（UTC+08:00）独立核对主题查询的范围及停止点、47 项日期与证据位置、六项精确修订、Llama 发布/技术报告去重与 RFC 的独立提案边界、Falcon 5 月/7 月两次事件，以及 Ch31 的实际写入和三个已有覆盖处置。代表性负例跨行业应用、工具组合、普通修订、停用及安全边界；不是对三段宽榜的逐项验收。指定暂停对象最初请求只返回验证页，未取得稿件或元数据，未进入本日判断。终审指出 DFM 零和口径和终态保留标签，均已修正。`validate_research.py` V3、42 项日期窗口测试及 `git diff --check` 用于格式与一致性，不代替上述语义复核。
