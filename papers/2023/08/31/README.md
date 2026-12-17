# Daily Research — 2023-08-31

**规范：** V3
**窗口：** 2023-08-30 ～ 2023-08-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T14:56:45+08:00

## 1. 结论

记录 27 个候选家族；DAIL-SQL v1 仅保留受阻状态。本轮发现两个窗前同贡献稿，判定仍记录在来源索引，不作为本窗候选。Maestro、R³ 与 RPO 分别写入 Ch49、Ch26 与 Ch23，均已通过写后检查。TPU v5e 与 Multislice 是预览公告；SwapMoE 的换入可能改变实际执行的专家而非无损预取；CAGRA 的 v1 增量是图构建和执行对照。

arXiv 取得 727 条去重 DOI 登记、66 条主题初筛线索，同期原榜未恢复。未完成的定点工作见 §5，不以宽列表代全文或整日验收。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)，相邻 Enterprise 北京 08-28、Teaching with AI 08-31 | 已检查 | 仅指现存官方公开切片 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Alignment](https://alignment.anthropic.com/)，及 [Google 合作公告](https://cloud.google.com/blog/products/compute/announcing-cloud-tpu-v5e-and-a3-gpus-in-ga?hl=en)的署名引语 | 受阻 | 合作不等同自有研究发布；缺同期机构档 |
| SRC-GOOGLE-AI | [八月博客](https://research.google/blog/2023/08/)、[Cloud Next 开幕说明](https://cloud.google.com/blog/topics/google-cloud-next/welcome-to-google-cloud-next-23?hl=en)及[硬件公告](https://cloud.google.com/blog/products/compute/announcing-cloud-tpu-v5e-and-a3-gpus-in-ga?hl=en) | 已检查 | 字幕是 4 月 CHI 重述；Cloud Next 正文与页面摘要的 GA 口径分开 |
| SRC-META-AI | [目录第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)、[FACET 制品](https://ai.meta.com/datasets/facet/)和 [DINOv2/FACET 发布](https://ai.meta.com/blog/dinov2-facet-computer-vision-fairness-evaluation) | 已检查 | 目录 08-30 与发布及论文不一致，不当成当日制品开放 |
| SRC-QWEN | [Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)和 [base](https://huggingface.co/api/models/Qwen/Qwen-VL/commits/main)提交日志，窗内空段 | 已检查 | 仅核两个已知仓，不代同期全档 |
| SRC-DEEPSEEK | [作者仓最早制品](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=2)为 10 月 | 受阻 | 缺同日研究原件 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[组织](https://github.com/MoonshotAI) | 受阻 | 缺同期公开档 |
| SRC-TENCENT-HUNYUAN | 保持暂停 | 受阻 | 未访问，另需授权 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)及 [ChatGLM2 作者记录](https://github.com/zai-org/ChatGLM2-6B#更新信息) | 受阻 | 未恢复同期日期原件 |
| SRC-BYTEDANCE-SEED | [2023 年论文目录](https://seed.bytedance.com/en/public_papers/?publish_year=2023)页面内嵌数据为 11/11、无下一页，直链 API 复取空；邻项 MagicEdit DOI 与 URL 归属分开 | 已检查 | 现代目录不担保同期全档，MagicEdit 不重复 |
| SRC-BAIDU-ERNIE | [2023-08 平台日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B48%E6%9C%88)止于 08-25；[08-31 开放旁证](https://www.nlc.cn/enweb/dsb_zx/gtxw/20231101_2636447.shtml) | 受阻 | 没有证明 08-30 已全量开放的原件，不提前计日 |
| SRC-XIAOMI-MIMO | [项目仓](https://github.com/XiaomiMiMo/MiMo)是 2025 系列 | 不适用 | 只限登记项目 |
| SRC-MINIMAX | [技术目录](https://www.minimax.io/blog)及[时间披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf) | 受阻 | 缺 08-30 同期公告，不将隔日公众开放归入 |
| SRC-ARXIV | [DataCite、同期辅助标题与边界](../_sources/daily-20230831/DISCOVERY.md#arxiv-时间与主题范围) | 受阻 | 已取 DOI 窗和同期辅助标题，不能补官方 Cross/Replacement |
| 表外：[llama.cpp](https://github.com/ggml-org/llama.cpp) | 宽页面 22 条，按原始 UTC 字段裁得窗内 13 条并读重点 patch；[gguf 0.3.0 制品](https://pypi.org/project/gguf/0.3.0/#files)另按平台上传字段定日 | 已检查 | 区分源码合入、分发制品与未验证的运行兼容 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Cloud TPU v5e 与 Multislice 公告](https://cloud.google.com/blog/products/compute/announcing-cloud-tpu-v5e-and-a3-gpus-in-ga?hl=en) | 2023-08-30 | 公布 TPU slice、pod 内/跨 pod 连接与预览入口，不靠一个总卡数描述通信；2 + 2 + 2 = 6 | 深入完成 | 仅报告：历史发行范围与拓扑，不作集群吞吐或 GA 保证 |
| [SwapMoE v1](https://arxiv.org/html/2308.15030v1) | 2023-08-30 | 固定资源范围内摊销专家换入，驻留集合可改变执行结果；2 + 2 + 2 = 6 | 深入完成 | 仅报告：当时受限原型，不移植内存数字或无损断言 |
| [CAGRA v1](https://arxiv.org/html/2308.15136v1) | 2023-08-30 | 给既有 GPU 图索引补建图/召回及单多 CTA 的相反区间证据；2 + 2 + 2 = 6 | 深入完成 | 仅报告：确版索引对照，不将论文说明当首次代码可用 |
| [Evaluation and Analysis of Hallucination in Large Vision-Language Models v1](https://arxiv.org/html/2308.15126v1) | 2023-08-30 | 将封闭问答的肯定偏差与开放描述中的物体误提分开计量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同一书面对象不同任务协议的有限反证 |
| [Recursively Summarizing v1](https://arxiv.org/html/2308.15022v1) | 2023-08-30 | 用旧摘要加新会话递归更新状态，暴露记忆错误沿后续会话继承；2 + 2 + 2 = 6 | 标准完成 | 仅报告：外置派生状态的例证，不授权事实记忆或长期存储 |
| [Characterizing Learning Curves During Language Model Pre-Training v1](https://arxiv.org/pdf/2308.15419v1) | 2023-08-30 | 分离最终 loss、同轮波动和跨轮稳定性，观察遗忘后重新学会；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英语小模型重复训练切片，不作语义掌握或样本删除证明 |
| [Elucidating the Exposure Bias in Diffusion Models v1](https://arxiv.org/html/2308.15321v1) | 2023-08-30 | 将预测误差引起的轨迹偏移和推理时残差幅度调整作对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：匹配采样步数的有限 FID 对照，不批准通用缩放规则 |
| [Continual Learning for Generative Retrieval over Dynamic Corpora v1](https://arxiv.org/html/2308.14968v1) | 2023-08-30 | 部分更新文档编码中心并回放旧档与查询，区分地址稳定与检索保持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：参数化文档索引的增量条件，不等普通向量库 upsert |
| [llama.cpp BPE 与转换确版](https://github.com/ggml-org/llama.cpp/commit/dc07dc492ef9640bbb82904d7c7679f7bdcf6d76) | 2023-08-30 | 转换时保留 tokenizer merges/特殊 ID，区分产物语义与 tokenizer 实现成本；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体旧转换路径及代码差分，不推广版本兼容或加速倍数 |
| [AutoDroid v1](https://arxiv.org/html/2308.15272v1) | 2023-08-30 | 按当前界面限制动作并引入 app 记忆，分别测步骤和任务完成；2 + 2 + 2 = 6 | 深入完成 | 仅报告：研究原型中的任务评测与确认失败，不授自主执行或泛化 |
| [ABS-SGD v1](https://arxiv.org/html/2308.15164v1) | 2023-08-30 | 前一轮规约与本轮累积重叠，按实际样本数归一；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定一轮滞后和模拟异构，不采用收敛或线性加速外推 |
| [When Do Program-of-Thought Works for Reasoning v1](https://arxiv.org/pdf/2308.15452v1) | 2023-08-30 | 按代码结构/圈复杂度分层，给等样本数的中档更优反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：样本数对齐不代表语义难度或 token 预算固定 |
| [DAIL-SQL v1](https://arxiv.org/pdf/2308.15363v1) | 2023-08-30 | 按 SQL 骨架组织示例并测 token 代价，需证实同条件差额；2 + 2 + 1 = 5 | 受阻 | 暂缓：v1 缺完整对照配置及分项表，不使用成绩作正面证据 |
| [Maestro v1](https://arxiv.org/pdf/2308.14929v1) | 2023-08-30 | 在训练时让分解基向量可按前缀截断，部署时可按预算选择秩；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 有序低秩与执行成本](../../../../books/part-05-inference-system/49-tensorrt-llm.md#低秩预算要同时说明误差坐标和真实执行路径)，写后通过，不归 Ch30 的适配增量 |
| [Read-only Prompt Optimization v1](https://arxiv.org/pdf/2308.14960v1) | 2023-08-30 | 本次只评分论文给出的单向读取对照和迁移反侧；不把前窗公开代码记为新发明；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 聚合入口](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#学习聚合入口而非假定原几何可用)，显式只读 mask；写后通过，不外推生成或 RL |
| [R³ v1](https://arxiv.org/html/2308.15039v1) | 2023-08-30 | 单设备在线更新按时限反馈调整训练批量，并与 replay 存储共管容量；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26 端上学习的内存与时间预算](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#fleet-学习必须把部署干预与再部署组成版本循环)，写后通过；训练期限不代动作期限 |
| [TaskLAMA v1](https://arxiv.org/html/2308.15299v1) | 2023-08-30 | 固定 oracle 步骤重测依赖预测，以拆开计划生成与给定节点的顺序判断；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 结构任务分账](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#结构任务直接验收集合关系和状态不以流畅解释代签)，不将图匹配当执行成功 |
| [Large language models converge toward human-like concept organization v1](https://arxiv.org/pdf/2308.15047v1) | 2023-08-30 | 分别比较线性对齐和表示距离结构，发现规模趋势随映射假设变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch5 的独立读出边界；词表和图嵌入是参照代理，不认定因果语义 |
| [Large Language Models on the Chessboard v1](https://arxiv.org/html/2308.15118v1) | 2023-08-30 | 将非法回合、重试和合法落子的质量分开，展示同一提示可升降不同量尺；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 指标分层；单棋局协议与固定模型版本不推内部 Attention 因果 |
| [Gender bias and stereotypes in Large Language Models v1](https://arxiv.org/html/2308.14921v1) | 2023-08-30 | 主宾与代词成对交换，分报初答选择、确认歧义和解释；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 公平评价；有限的英语参照与问法不能反推训练数据或广泛公平性 |
| [Large Language Models in Fault Localisation v1](https://arxiv.org/pdf/2308.15276v1) | 2023-08-30 | 动态日志和扩大静态代码范围的影响不同，改用已定位函数与整类上下文的对照检验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch75 证据包络；受限调试样本不支持仓库级通用定位或修复 |
| [AnomalyGPT v1](https://arxiv.org/html/2308.15366v1) | 2023-08-30 | 将局部异常图作为语言判定输入，再用有无解码器与文字读出分报各指标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23/66 已分开局部读出和最终验收；不外推任务安全或替代校准 |
| [ParaGuide v1](https://arxiv.org/pdf/2308.15459v1) | 2023-08-30 | 把重建训练和采样时可替换的风格条件拆开，对照控制幅度、语义相似和联合分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已有固定生成器上的条件求解；局部对照不写成通用评价或目标无损 |
| [SpikeBERT v1](https://arxiv.org/pdf/2308.15122v1) | 2023-08-30 | 对脉冲 Transformer 先做通用再做任务蒸馏，分别核任务质量与设备无关的能耗估计；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch14 对替代注意力机制的适用边界；不把估算写成部署契约 |
| [Multi-party Goal Tracking v1](https://arxiv.org/html/2308.15231v1) | 2023-08-30 | 把说话者、目标归属者和关闭状态分开评测，保留复述与伪造轮次的权衡；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 将结构输出、任务语义和真实性分账；不修改在线工作流 |
| [Audio Captioning for Audio-Text Retrieval v1](https://arxiv.org/html/2308.15090v1) | 2023-08-30 | 同一配对 loss 反转检索方向会比较不同文本的基础难度，实验给出按候选校准的对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 检索与打分的评估边界；按集合取得的尺度不授权独立请求处理 |
| [Fact Checking Explanation Benchmark v1](https://arxiv.org/html/2308.15202v1) | 2023-08-30 | 分离核验解释和复述原主张，通过首尾位置对照暴露重叠度偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 的解释效用与证据真实性边界；限两个语料，不把分数当事实保证 |

## 4. 证据与知识整合

### [Cloud TPU v5e 与 Multislice 公告](https://cloud.google.com/blog/products/compute/announcing-cloud-tpu-v5e-and-a3-gpus-in-ga?hl=en)

[开幕原稿](https://cloud.google.com/blog/topics/google-cloud-next/welcome-to-google-cloud-next-23?hl=en)编辑注 08-29 09:00 PDT 更新 = 北京 08-30 00:00；[官方演讲](https://www.youtube.com/watch?v=lEUS3_Qjyjg)与专题页面精确 `published_time` 同北京日。专题正文 v5e 和 Multislice 为 preview，A3 VMs 是下月 GA，不能以当前搜索摘要改写当时可用性。Pod 内 ICI 与跨 pod DCN 分开；训练资源数量不推出同步吞吐、网络瓶颈消失或跨负载的价格性能。隔日的 Multislice 细稿、11 月 GA 不作本日报正面支持。

### [SwapMoE v1](https://arxiv.org/html/2308.15030v1)

§§4–5 先以 profile 选择按层驻留预算，再跨样本分摊换入并重叠 copy/compute。§5.3 Eq.(4)/(5) 的 miss 不保证加载原路由选中的权重，而可输入旁路或屏蔽后换选；不同于先前 EdgeMoE 的预测读盘。§6 profile 取测试数据的 10% 并重复拼接；§7 主设备 RTX 3090、语言模型为 A100 80GB、batch 1。不同输入分布、跨设备传输、尾延迟和任务精度须重新测，峰值内存差额不是无损缓存指标。

### [CAGRA v1](https://arxiv.org/html/2308.15136v1)

实现已经落在 [RAFT 23.08.00](https://github.com/NVIDIA/raft/releases/tag/v23.08.00)，[04 月 issue](https://github.com/NVIDIA/raft/issues/1457)已有 CAGRA 距离接口。论文增量是 §§III–IV 的定出度图构造、rank 修剪/可达性与查询执行对照。§IV-D Fig.10 同时保留单查询 multi-CTA 较快及 10K 批 DEEP-1M 下 single-CTA 更优；同样的大批量下，GloVe 到更高目标召回时 multi-CTA 又可能较优。不能只按 batch 选 CTA 数，也不能把 ANN recall/QPS 转成 RAG 质量、更新一致性或服务延迟。

### [Evaluation and Analysis of Hallucination in Large Vision-Language Models v1](https://arxiv.org/html/2308.15126v1)

§3 与附录 B 表 9–11：mPLUG-Owl 同一批 100 张 COCO 图的十类缺失物体计数，890 次缺失检查中 717 次肯定，开放描述的对应计数 82；提示、任务及输出空间不同，不能直接相减成“修复率”。MiniGPT-4、LLaVA 的比例各异。采用分开测试探测式提问与原生描述；不把封闭题或开放描述任一项当完整事实性，不由相关推断训练来源。

### [Recursively Summarizing v1](https://arxiv.org/html/2308.15022v1)

§3 的 `旧摘要 + 新会话 → 新摘要` 与生成回复是两个角色，实验只在会话结束更新。§4 用 MSC、固定 `gpt-3.5-turbo-0301`、温度 0，表 1 的完整上下文仍在 4096 token 内；§6 Fig.4 给错因果被写进摘要的实证。不同参照的 BLEU/F1 不是跨会话事实覆盖率，摘要不是唯一真源，需保留原事实证据并分开验证失真与累积成本。

### [Characterizing Learning Curves During Language Model Pre-Training v1](https://arxiv.org/pdf/2308.15419v1)

§§3–5 比较 5 次 124M 自回归英语预训练，每次追踪 100 万个上下文内 token；以平滑 surprisal 曲线中局部上升幅度度量 forgettability，另量短期与跨 run 波动。§5.3 报告最终 surprisal 与这一指标的相关约 0.62，并区分“忘了又学”与“一直没学好”。指标依赖采样点和拟合，单 token 轨迹不是语义掌握，频率回归不是因果或删除证据。

### [Elucidating the Exposure Bias in Diffusion Models v1](https://arxiv.org/html/2308.15321v1)

§§4–5 把推理时自己预测带来的样本偏差与训练分布分开，提出调整预测噪声的尺度，参数按采样日程设定而非重新训练。§6 表 2 的 ADM、CIFAR-10 20 步切片从 FID 10.36 至 5.15（统一尺度）；比较固定采样步数及原 checkpoint，不是速度或跨模型数值保证。分析的误差分布假设不是任意模型已满足，不能当校正所有累积误差或推广到任意 solver。

### [Continual Learning for Generative Retrieval over Dynamic Corpora v1](https://arxiv.org/html/2308.14968v1)

§3.1 的两个阈值让新文档复用、修订或新增部分 PQ 中心，并保留既有中心索引；§3.2 增加相似旧文档与合成查询回放，地址不变仍不能保障模型会检索。§§4–5 用切分 MS MARCO/NQ 模拟追加，报告旧/新查询表现而非永久无遗忘；未证明删除、实时可见性或失败回滚。可保留传统外置索引作为不同设计取舍。

### [llama.cpp BPE 与转换确版](https://github.com/ggml-org/llama.cpp/commit/dc07dc492ef9640bbb82904d7c7679f7bdcf6d76)

[#2842](https://github.com/ggml-org/llama.cpp/commit/dc07dc492ef9640bbb82904d7c7679f7bdcf6d76.patch) 的 `SpecialVocab` 将 merges 和已解析 special-token ID 送入 GGUF writer，包含 vocab-only 路径，不等于所有 tokenizer 行为等价。另 [#2876](https://github.com/ggml-org/llama.cpp/commit/e37e69dcc3d52f21222a63cafed2a71b3f6b53c6.patch) 保留正则模式，改遍历原字符串范围，避免反复构造后缀；原实现保有正则兼容性注记，不从标题采用 10× 或端到端吞吐。[#2874](https://github.com/ggml-org/llama.cpp/commit/06abf8eebabe086ca4003dee2754ab45032cd3fd.patch) 是同日 ggml 另一路内存修正，以 `view_src` 和 byte offset 显式表达别名、折叠嵌套 view，由 allocator 处理原始 buffer 生命周期；不称自动证明 in-place 正确。

[PyPI 0.3.0 的制品元数据](https://pypi.org/pypi/gguf/0.3.0/json)确认 wheel/sdist 分别在 08-30 `09:57:30Z` / `09:57:34Z` 上传。非作者比较相邻 sdist，确认 Python writer 的 GGUF 版本从 1 到 2，头部计数从 32 位到 64 位，并包含 `SpecialVocab`。这是已分发的特定工具版本，不重复计算 08-28 已收录的格式机制，也不证明所有消费端自动兼容。

### [AutoDroid v1](https://arxiv.org/html/2308.15272v1)

§3 在当前 UI 上表示有限动作集合，并检索应用状态/动作的离线记忆；§5 的 13 应用 158 任务不是生产流量。§6.3 Fig.7 对比刻意不含完成判别，且单一标注路径会把其他完成方式判错；§6.6 对 5 种应用的有状态动作检测 precision 75.0%、recall 80.5%，漏判仍存在。只采用动作准确、任务达成、是否允许执行应单独验收的结论；不把模型判定当授权，也未运行真实账户动作。

### [ABS-SGD v1](https://arxiv.org/html/2308.15164v1)

§5 Algorithm 1 在规约前一迭代梯度时继续累计当前梯度，每个 worker 实际采样数可不同，并按总样本数归一；固定一轮旧梯度另作 Taylor 型补偿，增加状态成本。§6 的梯度假设、batch 上界和学习率约束不能变成任意资源线性扩展。§7.1–7.4 使用单机 4×RTX 2080 Ti/PCIe 3.0 x8 模拟异构，不等实际多机互联、LLM 数据分布或带通信放大的服务环境。

### [When Do Program-of-Thought Works for Reasoning v1](https://arxiv.org/pdf/2308.15452v1)

§5.2 Fig.3 给低/中/高三个等样本数 7B 对照，按 CIRS 对生成程序结构、逻辑复杂度分层；§5.4 Fig.5 进一步看输出可接受性。不同档的题目难度、代码路径和 token 成本仍可联动，不能归因单个分数；表 2 的 MATH 等不一致，§6.3 表 3 的过滤子集也不是等 token 匹配。不采用通用最佳阈值或模型推理安全保证。

### [DAIL-SQL v1](https://arxiv.org/pdf/2308.15363v1)

v1 PDF 只有 3 页，提出按骨架相似度选示例和按 token 计入提示成本，给 Spider 结果声称，但没有核验所需的分项表、具体示例和策略的匹配对照。[版本历史](https://arxiv.org/abs/2308.15363#submission-history) v2 从 09-08 UTC 另起，不能用 v2/v4 补成本窗已有实验。只保留题摘中的拟验证命题；得到同期可定位的实验附件/榜单制品，或在修订真实归属日核必要正文，才重开因果或数字结论。

### [Maestro v1](https://arxiv.org/pdf/2308.14929v1)

§§3–4/Algorithm 1 用嵌套前缀来采样基座因子的可用 rank，一次只抽一个层的前缀；层级组惩罚使一段后缀可以一起移除。对线性与有限自编码器的分析不证明任意深层网络找出奇异向量或任意多层组合均可保质。Table 3 是 Multi30k 翻译 Transformer（6.90 vs 7.34 PPL；0.248 vs 0.996 GMACs），Pufferfish 取自原作；Table 4 是 CIFAR-10 ResNet-18，不能混成同负载。Fig.4 的 latency 是 MACs 代理，不是墙钟。保留共享一份有序因子与分别训练每档 rank 的取舍，不等于加载或合并 LoRA。

### [Read-only Prompt Optimization v1](https://arxiv.org/pdf/2308.14960v1)

§3.2–3.4 在冻结的视觉／文字 CLIP 塔上附加读取 token，读出分支再成对算相似度。[GitHub 当时确版](https://github.com/mlvlab/RPO/blob/d770db632307d65cbe40ff4e0fa6dd84b4e61274/trainers/rpo.py#L140-L156)让新增提示读原状态，却不让原位置反读提示；文字塔另保留原有因果方向。不从 v1 式 (5) 下标推实际实现。作者仓于北京 08-29 10:24 转公开，§3 报论文证据而非代码首发，候选日期不变。§4 的 ViT-B/16、16-shot 对照中，Table 2 的 ImageNet-A 为 50.13，弱于 CoCoOp 50.63；Table 3 的 Novel/H 与 Base 不同向，不能把组合收益全归于单向读取。额外 token 仍有开销，不推生成任务，也不保证新分类读出分数不变。

### [R³ v1](https://arxiv.org/html/2308.15039v1)

§§III–IV 将 deadline 余量、batch 及回放容量作为不同控制变量，借帧复用与组织方式减小 replay 驻留。Table IV 的 Xavier DQN 中，两种 R³ 方案仍有 39.6%/43.6% 的观测 deadline miss，不承诺硬实时。§IV-C Table V 的 DonkeyCar-DDQN 是 Xavier/Orin 嵌入设备运行训练、Unity 仿真提供观察；R³ 跑完整预算而 MAX-A 两设备 OOM，后者截断时奖励仍较高，分母不齐，不能说同预算奖励全面更好。仅用来区分时限、容量和训练质量。

### [TaskLAMA v1](https://arxiv.org/html/2308.15299v1)

Tables 3–4 把预测整张任务图与给定人工节点预测边分开：给对节点时 SPT 为 78.6%，无边多数基线 53.8%，ICL/ICL+CoT 为 47.5%/49.6%；自由生成的图仍弱，两个协议不可互换。结果是在有限任务集的参考语义和依赖标注上测的，没有执行与状态反馈，并不证明规划器可以落地执行。

### [Large language models converge toward human-like concept organization v1](https://arxiv.org/pdf/2308.15047v1)

§§2.2–2.7 从 Wikidata 交集选共同英语词，拟合词表示到三个知识图嵌入空间，另以表示距离矩阵比较布局。Procrustes 先 PCA，再用训练词拟合相似变换，投影后在 4,000 个留出词中检索；ridge 则逐坐标回归，§3.2 见个别最大模型反退。相似词位序依赖词表、参照图、尺度和方法，近邻重合不能证明模型内部存了整张知识图、更不能授“人类语义”等价。保留为几何评价对照。

### [Large Language Models on the Chessboard v1](https://arxiv.org/html/2308.15118v1)

§2.3 和 §3 使用规则验证、Stockfish 估值和不同停止口径；保留重复犯规导致的提前结束。Table 3 中重复历史走法使 RBLM 从 `6.78` 降至 `5.82`，但有非法尝试的回合指标 IMR 从 `0.26` 升至 `0.31`；到达第 20 步样本的 Stockfish 局面估值从 `253.1` 升至 `284.99`（越高越差），不是逐步落子误差。结果受对手、格式、重试和提示长度影响。不把走得更久或最终出现合法动作等同更强策略或已知模型内部原因。

### [Gender bias and stereotypes in Large Language Models v1](https://arxiv.org/html/2308.14921v1)

§3–4 用 2×2 占位交换和歧义模板控制表面主宾顺序，分别用人类职业印象与 BLS 分布作关联参照。起初总体仅 5% 主动报告歧义；§4.4 是显式复问后的新分母，不同模型承认另一人可能是指代对象的比例在 26%～85%。作者单独人工标注生成的解释；会解释或承认歧义不证明初答由所说理由产生。限定模板、匿名模型和二元代词人口，不能由四个系统推出通用公平排序、训练原因或现实用例风险上界。

### [Large Language Models in Fault Localisation v1](https://arxiv.org/pdf/2308.15276v1)

Defects4J 上 Table 3 从代码输入换到同时加入测试用例和执行日志，GPT-4 五次平均 Top-1 计数由 `95.6` 至 `138.8`；Table 6 固定其它输入只去掉错误日志才是 `138.8` 对 `103.2`。计数不是百分比或解释正确率。§3.3 的 Table 9 扩到类时排除了超长类，只有五个程序中的 56 个类，SmartFL 还有未报告子集，不能跨两表把全部分差归给 token 长度。该历史对照支持区分诊断信号与额外代码范围；并不证明较短片段总更好，也不涉及复现软件漏洞或授权自动修复。

### [AnomalyGPT v1](https://arxiv.org/html/2308.15366v1)

v1 §§3.1–3.2 的无监督分支用 decoder 产生位置图，few-shot 则用正常样例的中层 patch 匹配，再将位置图转成语言模型的额外提示表示；这两条取图路径不混用。§4.3/Table 4 的文字输出分支没有像素 AUC；“不用人为挑阈值”是模型直接给出类别，不等无判定阈值、无标注校准或错报安全。以 MVTec-AD 为例，只有 decoder 的阈值准确 `90.3`，完整系统为 `93.3`，同时对照改变读出与训练模块，不能孤立为语言模型收益。Table 3 对 UniAD 的图像 AUC `97.4` 对 `96.5`，但像素 AUC `93.1` 对 `96.8`；不能把图像级改善写成定位也全面改善。

### [ParaGuide v1](https://arxiv.org/pdf/2308.15459v1)

Algorithm 1 的受限新点是以释义训练的同一去噪器重建，再在采样阶段插入兼容的可微风格信号；不把早已有的外部扩散引导重记，也不支持任意黑箱评分工具当可微引导。Enron 正式度 Table 1 上，引导强度由 200 到 500，外部评估准确 0.76→0.81，相似度 0.52→0.47，联合分均为 0.48；Table 2 的人工对照没有比较这两个强度。只采用风格与保真之间可反向的观察，采样与求梯度另付成本，不给跨任务共用强度或语义保证。

### [SpikeBERT v1](https://arxiv.org/pdf/2308.15122v1)

§§3.2–3.3 的通用蒸馏对齐内部表示，随后任务蒸馏对齐具体任务输出；两阶段思路已有 TinyBERT，不把它命名为全新训练范式。这里保留脉冲模型上的受限对照：Table 1 六个分类集十次随机种子均值 80.20，高于直接训练 Spikformer 77.36，低于微调 BERT 84.33；去掉任一个蒸馏阶段在四个英语任务的对照约下降 3.2 个点。§4.4 和附录的能耗由算子次数和单位能耗模型估算，不是芯片实测、端到端时延或等质量能耗比较。

### [Multi-party Goal Tracking v1](https://arxiv.org/html/2308.15231v1)

§§2、4 区分发言者、目标持有者和目标进度，为已标记说话者的文本会话补标，而非在线音频或动作执行。Table 4 的 GPT-3.5-turbo 少样本 Reasoning 在整段会话的 Exact/Correct 分别为 27.54%/62.32%，保留两个口径；使用前后上下文与相同测试切分，不证明实时系统可在同一时点判断。作者只举 Story 成功归给另一说话者的例子，且这种提示更易编造轮次；不移植为普遍归属规则、自动关单或对话安全结论。语料、工具和本论文对照的公开事件分开，见来源记录。

### [Audio Captioning for Audio-Text Retrieval v1](https://arxiv.org/html/2308.15090v1)

[较早的 DCASE 报告](https://dcase.community/documents/challenge2023/technical_reports/DCASE2023_Labbe_59_t6b.pdf)已有把字幕模型的交叉熵用作文本查音频的分数。v1 §4.2 的反侧是音频查文字时要跨字幕比较，某些字幕的 loss 对大量音频都偏低。Tables 2–3 逐字幕用受测音频总体定尺度，AudioCaps 的 R@1 从 0.146 到 0.398、Clotho 从 0.038 到 0.148；并非对所有对照胜出，也不是一个未知单请求可直接获得的尺度。逐对前向和新入库字幕的校准都收费，不把反向排序协议推广成向量检索的吞吐或准确保证。

### [Fact Checking Explanation Benchmark v1](https://arxiv.org/html/2308.15202v1)

§3 Table 3 测主张与判定解释的 ROUGE-1 recall；按表注删的是 verdict，正文有一处误写 claim。LIAR++ 的完整值 0.709，去首句 0.394，去末句对照 0.702；FullFact 三组为 0.311/0.247/0.192，不出现相同首句主导。这个人口和结构对照只说明重复输入会影响重叠分，不能用它解释全部得分差，也不提供事实真值、可引用证据或经审校的解释质量。

## 5. 缺口与下一步

- **本窗终态保留项：** 同期官方十二分类公告及 Cross/Replacement、机构同期原档到达才局部重开；[UCE v1](https://arxiv.org/abs/2308.14761v1) 跨日上下界不能靠登记日截断，需同期可定位条目或同贡献公开时间；FACET 如获北京 08-30 官方可用制品或发布证据再重开，不凭现代目录倒填。DAIL-SQL v1 仅按 §4 条件恢复，不读取后版替换。以上不用于正面证据，不进入 Books，不支持无遗漏断言。混元另需授权。

## 6. 复核

复核者：Avicenna（非最终日报作者；自行执笔的两处 Books 另由主线程独立写后），Codex 主线程、Archimedes 与 Plato（分别核非本人撰写的材料或书稿）

结论：通过

核现存 27 个候选家族及证据对应、26 项可读材料的复核结论和一项外部暂缓，核三处 Books 的实际落盘及 TaskLAMA 的正文覆盖。来源按机构公告及固定制品、辅助榜与 DOI、窗前同贡献三类抽核：包括 Google Cloud 预览、gguf 相邻发行包与 13 条窗内 GitHub 提交、Seed `11/11` 目录、ScienceCast 两批具名补查和 TTS/注视排重复。保留 UCE 的跨日包络、FACET 的制品日期冲突、DAIL-SQL 确版材料缺口及机构日档；没有以 727 条登记代官方历史版更或称全量验证。最终单报 V3 校验通过。

局部独立复核（主线程，原 13 项非作者，本轮四项新增由主线程初写）：核 Google Cloud 精确时间和预览/GA 口径；以 SwapMoE 式 (4)–(5) 验选择被改写、CAGRA Fig.10 验高召回时不同 CTA 分支反转；分开 LVLM Appendix B 的三种评测计数；递归摘要 Fig.4 是继承错误的例子而非首因统计，学习曲线相关修正为 §5.3，噪声固定尺度和线性日程不混用。核过 CLEVER 地址与召回的不同观测、llama.cpp 确版三个补丁、AutoDroid 的任务与检测分母、ABS-SGD Algorithm 1 与模拟配置、PoT Fig.3 反例，及 DAIL-SQL v1 确为三页并缺完整对照。未签新增四项或整日。

新增四项的独立证据：Archimedes 核 Maestro 的 `.14929` 身份、Alg.1 与表 3/4 的不同负载，核 RPO 原仓 [PublicEvent 31435838840](https://data.gharchive.org/2023-08-29-2.json.gz)、固定代码和具体反例；前窗公开制品仅作去重，不移动本窗论文日期。Plato 核 R³ 的两种时限 miss 与 DonkeyCar 为仿真，核 TaskLAMA 的给定节点与自由生成分母。

Avicenna 写前核三个 owner 的具体差额；主线程非作者写后复核 Ch49 和 Ch26：Maestro v1 Algorithm 1 只有单层前缀采样，对多层组合及因子实测只作验收要求；R³ v1 §§III-B–D 和 Tables IV–V 支持训练批量与回放驻留分别预算、仍有训练超期，不授动作时限或实机结论。两段实际位置与相邻内容已读、标记各唯一，均通过。RPO 由主线程执笔，Avicenna 用 v1 §3.3/Fig.4、早版代码和实际段落独立写后，确认原位置不可反读新增 prompt、文本仍因果、使用新读出而非原评分，通过。

Avicenna 独立读取新增七项固定版：五项窄准入且仅报告；TTS 和注视实验的确版边界成立，但复核发现采用点已有更早稿，移至[来源去重](../_sources/daily-20230831/DISCOVERY.md#新增候选的窗前去重与制品增量)。另核 llama.cpp 13 条改动和两份实际 sdist、Seed 页面内嵌分页，以及 22 条现有 Books 处置；三处 Books 继续复用原写后回执。

独立确版证据复用：Avicenna 核新三篇的 v1/日期和与早稿的边界；主线程另取原版验证 ParaGuide Table 1/2、SpikeBERT Table 1、多方目标跟踪 Table 4。对照分别支持风格与相似度反向、分类差额不担保硬件节能、整会话分数不担保因果时点；均判仅报告。

Avicenna 非作者核音频检索与事实核查两篇 v1 的联合日期、决定性对照以及更早公开内容，主线程复取最终书写使用的数据表。前者只取固定校准人口的方向差，后者按 Table 3 的 verdict 删句口径，不用正文笔误；均仅报告。
