# Daily Research — 2023-11-08

**规范：** V3
**窗口：** 2023-11-07 ～ 2023-11-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T18:53:36+08:00

## 1. 结论

S-LoRA 与 LSS 的既有 Books 回执保留。AutoCompressors v2 在相同 6,144 原 token 下仍弱于延长全 attention；IdleViT v2 补真实重选的分母。ChatCoT v3 将按题的正确用工具比例与按调用的成功比例分列；音乐表征 #538 显示训练窗口与编码帧率应按下游任务分别选择。CogVLM 已有 10 月同证据 PDF，本日不重复；PILL 也有窗前代码，本日只收门控消融。早稿归属和复核范围见 §5–6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [DevDay](https://openai.com/index/new-models-and-developer-products-announced-at-devday/)、[社区公开时钟](https://community.openai.com/t/475322.json)、[API 更新账](https://developers.openai.com/api/docs/changelog.md#november-2023)、[Whisper 相邻 tag](https://github.com/openai/whisper/compare/v20231105...v20231106)；Research [归档索引](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F&from=20231105&to=20231109&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal&collapse=timestamp%3A8&limit=20)定到当窗两点。 | 受阻 | 具名发布已验；两点的 Research 原档回放 429，重开实际列表正文，不据 API 账覆盖 Research。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 的近窗 exact CDX 只有窗外 11-08T16:40:30Z，回放 429；[长上下文研究](https://www.anthropic.com/news/prompting-long-context)与 [Claude 2.1](https://www.anthropic.com/news/claude-2-1)位于窗外。 | 受阻 | 重开需同窗研究目录或带原始日期的具名模型/Agent/可靠性发布；回顾和近窗两端不证明当日为零。 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/11/)、[AltUp](https://research.google/blog/alternating-updates-for-efficient-transformers/)及 [DeepMind Publications 第 8 页](https://deepmind.google/research/publications/page/8/)；AltUp 的 predict/correct、recycle 和同组 T5 对照均见 [10 月 v2](https://arxiv.org/html/2301.13310v2)。 | 受阻 | 具名博客重复；Research Publications 和 DeepMind 同期可检索历史视图未恢复，不用博客名义日期给其它条目定时。 |
| SRC-META-AI | [FAIR Framework Tax](https://ai.meta.com/research/publications/the-framework-tax-disparities-between-inference-efficiency-in-nlp-research-and-deployment/)日标 11-07；实际比到链接 PDF 的 §4.1.3/Fig. 5/§5，相对 [2 月稿](https://arxiv.org/pdf/2302.06117v1)增加变长 BERT 对照；另见 [ES-FoMO 稿](https://openreview.net/pdf?id=1baxTA145p#page=5)的同一 B128 结果。 | 受阻 | 旧核心排除。早会同题不是该附件字节的公开日期；仅重开有公开时点的 B128 确版及 FAIR 历史目录。 |
| SRC-QWEN | [Qwen 当窗默认分支](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-11-06T16:00:00Z&until=2023-11-07T15:59:59Z)、[Qwen-VL 当窗默认分支](https://api.github.com/repos/QwenLM/Qwen-VL/commits?since=2023-11-06T16:00:00Z&until=2023-11-07T15:59:59Z)原查均为空；现行 [官方博客](https://qwenlm.github.io/blog/page/8/)与 [Qwen 发布记录](https://github.com/QwenLM/Qwen#news-and-updates)仅确认回顾及外窗节点。 | 受阻 | 11-05 至 11-09 官方站主页、博客 exact 200 CDX 空；恢复同窗官方历史正文或有原始时间的具名发布。默认分支与回顾不能证明同期官网为零。 |
| SRC-DEEPSEEK | [同期官网原件](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)实见 Coder 发布入口，[同窗 Coder patch](https://github.com/deepseek-ai/DeepSeek-Coder/compare/21aacd3e4b35%5E...d31ad8e67fdf.patch)只有 README 文案与资源链接；LLM 同参数默认分支为空。 | 已检查 | 仅关闭这三个查见范围；入口为已发布 Coder，不记新权重或训练机制。 |
| SRC-MOONSHOT | [Cookbook 当窗分支](https://api.github.com/repos/MoonshotAI/MoonshotAI-Cookbook/commits?since=2023-11-06T16:00:00Z&until=2023-11-07T15:59:59Z)返回空，Kimi Blog exact CDX 200 空。 | 受阻 | 尚缺当时官方网页和具名制品，不能由当前 repo 无提交断言该日零。 |
| SRC-TENCENT-HUNYUAN | 按用户指令保持暂停，本次不访问。 | 受阻 | 用户授权边界；明确解除暂停才恢复。 |
| SRC-ZAI | CogVLM 当窗 patch 为加链接/引文；10-10 公开 commit 的[固定 PDF](https://raw.githubusercontent.com/zai-org/CogVLM/d246b79ebb4fe92a1bbd2b8ee8ef977ff5d7ba0f/assets/cogvlm-paper.pdf)已有 11-07 v1 的主机制、对照和消融。[ChatGLM3 patch](https://github.com/zai-org/ChatGLM3/compare/b4cc778cae02%5E...4ff9ea4e8ff8.patch)所见为兼容与文档。 | 受阻 | #444 重复判断已做到早期确版；不代 GLM Research 历史目录。 |
| SRC-BYTEDANCE-SEED | [2023 官方论文端点](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) US 返回宣称 12 项、实得 11、无续页。 | 受阻 | 缺项及同期博客/正文历史视图未补齐。 |
| SRC-BAIDU-ERNIE | [ERNIE 默认分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-11-06T16:00:00Z&until=2023-11-07T15:59:59Z)与技术博客 exact CDX 空；官网 [EB4 订阅](https://ir.baidu.com/baidu-general-business)是 11-01，[千帆预置](https://qianfan.cloud.baidu.com/qianfandev/model/77)是 11-21。 | 受阻 | 两次只是可证的外窗具体事件；重开技术博客、同期研发稿或明确的新发布。 |
| SRC-XIAOMI-MIMO | [发行人 2025 第一季业绩公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源 MiMo 推理模型为 2025-04。 | 不适用 | 不外推至小米其它模型。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)近窗 exact CDX 无回执；定点找 ABAB、正常通用模型与长上下文，未取到当窗具名技术原件。 | 受阻 | 重开同期正文或历史目录/发布记录；不据当前博客或后来公司沿革判零。 |
| SRC-ARXIV | [同期原榜与主题筛选](../_sources/daily-20231108/DISCOVERY.md)：558 New、80 Cross、430 Replace；保留独立首批，续核同义标题、具名早稿及[父子版差](../_sources/daily-20231108/REVISION_REVIEW.md#续轮确版对照)。 | 已检查 | 指该 CS 原榜的有界主题查，不是 1,068 项全文或全学科覆盖。具名确版公开缺口单列 §5，不用它们作正面证据。 |
| SRC-OPENREVIEW | 定点 [PASTA](https://openreview.net/forum?id=YA56eOURrG)、[xCodeEval](https://openreview.net/forum?id=wpTitXWGNO)、[Framework Tax](https://openreview.net/forum?id=sfkpJxeDzk)、[CLIP 基线](https://openreview.net/forum?id=a7nvXxNmdV)，forum／直接日期元数据端点挑战或 403；部分 PDF 已公开索引，不能给其历史版本定日。 | 受阻 | 重开具体稿件历史确版及可见时钟；不绕过，不判全站覆盖。 |

## 3. 候选与判断

共记录 37 个家族，保留原 36 项的日期，新增 #538。其中 32 项作本窗正面证据，5 项只保留 arXiv 事件、不计入本窗新增或 Books。[分批校准](../_sources/daily-20231108/CALIBRATION.md)不代替整日复核。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [S-LoRA v1](https://arxiv.org/html/2311.03285v1) | 2023-11-07 | adapter 权重与 KV 用同池按页竞争但保留对象身份，3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#多类-cache-共享-hbm-时allocator-与-router-必须共用一个-contract) 已分共池容量与各自回收门。 |
| [LSS Transformer v1](https://arxiv.org/pdf/2311.02382v1) | 2023-11-07 | 本地 query 和 loss 留序列分片、聚合共享梯度，3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-TENSOR-PARALLEL` [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界) 补位置表与普通权重的归约域反例，独立写后通过。 |
| [OpenAI DevDay](https://openai.com/index/new-models-and-developer-products-announced-at-devday/) | 2023-11-07 | 将工具提议批量化及线程状态改为可托管资源，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Whisper large-v3](https://github.com/openai/whisper/releases/tag/v20231106) | 2023-11-07 | 更换同系列权重时须匹配输入特征维度及 tokenizer 语言表，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ChEF v1](https://arxiv.org/html/2311.02692v1) | 2023-11-07 | 用可重组 recipe 分离推断策略与测试题/eval，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GLEN v1](https://arxiv.org/html/2311.03057v1) | 2023-11-07 | 学习词法文档 ID 并在相同 ID 下另排文档，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DARE v1](https://arxiv.org/html/2311.03099v1) | 2023-11-07 | 同源差分稀疏前处理与权重裁剪的反例，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoVLM v1](https://arxiv.org/html/2311.03354v1) | 2023-11-07 | 文本解码过程触发视觉证据回读，2 + 1 + 2 = 5 | 标准完成 | 仅报告：只以原榜确认 arXiv v1，不认项目网站首公。 |
| [GLaMM v1](https://arxiv.org/html/2311.03356v1) | 2023-11-07 | 只收更新的确版 GCG 评测结果与可复查任务定义；早期已有提及到像素掩码，保留原作者评分 2 + 2 + 2 = 6 | 深入完成 | 仅报告：两表差额不是单变量因果，也不把机制记为本窗首发。 |
| [EAR/EARnest v1](https://arxiv.org/html/2311.02616v1) | 2023-11-07 | 用不同相关信号选小池，联合评价互补证据组合，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Attention or Convolution v1](https://arxiv.org/pdf/2311.02772v1) | 2023-11-07 | 用 W1A1 下的质量和计算对照修正音频 encoder 组合选择，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Self-Correction and Trust v1](https://arxiv.org/html/2311.02801v1) | 2023-11-07 | 分列事实自纠的错转对与对转错，不靠平均分判断是否重试，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RA-DIT v3](https://arxiv.org/html/2310.01352v3#S4) | 2023-11-07 | 重要修订：给同一 65B 增加检索开关实测，保留分任务反例；不重复评分 | 深入完成 | 仅报告：该对照不决定其他检索器或工作负载开关。 |
| [COSMIC v1](https://arxiv.org/pdf/2311.02248v1) | 2023-11-07 | 音频条件训练里把 ASR 与用转录生产的 SQA 监督分开测试，2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成理解监督与外域 ASR 不是相同 oracle。 |
| [CAME v1](https://arxiv.org/pdf/2311.02834v1) | 2023-11-07 | 训练期竞争分工不等推理只调用单一检索器，2 + 2 + 2 = 6 | 标准完成 | 仅报告：多检索分数融合的具体训练和读取成本。 |
| [CTCD v1](https://arxiv.org/pdf/2311.02849v1) | 2023-11-07 | 教师从固定工件改成双模型共同训练，增加全训练费用，2 + 2 + 2 = 6 | 标准完成 | 仅报告：BERT 和 GLUE 的范围，不把 student 胜出转成通用蒸馏保证。 |
| [Asymmetric Masked Distillation v1](https://arxiv.org/pdf/2311.03149v1) | 2023-11-07 | 让 teacher 看见更多位置，但区分共有位直接对齐和额外位置预测，2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 VideoMAE 训练工作点，不用大教师或新表代相同算力对照。 |
| [Adaptive ViT Scaling v1](https://arxiv.org/pdf/2311.03233v1) | 2023-11-07 | 按阶段变更 patch 和模型宽度，不要求同一分辨率/形状训练到底，2 + 2 + 2 = 6 | 标准完成 | 仅报告：验证是受测 ImageNet 计算量曲线，不是通用换形调度策略。 |
| [AutoCompressors v2](https://arxiv.org/pdf/2305.14788v2) | 2023-11-07 | 重要修订：上移到 Llama-2 7B 后补同来源长前文与 full attention 反侧；不重复评分 | 深入完成 | 仅报告：Ch75 已有内容保真与净成本分界，不外推新码倍率。 |
| [ChatCoT v3](https://arxiv.org/pdf/2305.14323v3) | 2023-11-07 | 重要修订：按题的正确用工具比例与按调用的成功比例分列；不重复评分 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 工具必要性与执行分权](../../../../books/part-07-agent/78-tool-calling.md#tool-necessity-与-execution-admission-是两个-gate)。 |
| [IdleViT v2](https://arxiv.org/pdf/2310.05654v2) | 2023-11-07 | 重要修订：确版附录量化重新参与计算的位置比例且补大 backbone 吞吐反侧；不重复评分 | 深入完成 | 仅报告：v2 不另写书；v1 视觉 encoder 差额另交 [Ch23 窄段比较](../_sources/daily-20231108/REVISION_REVIEW.md#idlevit-owner-比较与待审窄段)。 |
| [Transduce and Speak v1](https://arxiv.org/pdf/2311.02898v1) | 2023-11-07 | 以离散语音码的单调对齐约束衔接自回归转导与并行声学生成，2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限语料/比较实现的质量与吞吐，不引入声音身份推断。 |
| [What Knowledge Gets Distilled v3](https://arxiv.org/pdf/2205.16004v3) | 2023-11-07 | 重要修订：补教师/学生在诊断平面的分类重合对照及线性拟合说明；不重复评分 | 深入完成 | 仅报告：同一任务之外的边界近似不等完整行为、无偏差或有限数据能恢复所有 teacher。 |
| [Planning Abilities v2](https://arxiv.org/pdf/2305.15771v2) | 2023-11-07 | 重要修订：人类使用 LLM 计划建议的附加对照和错误接受样本；不重复评分 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 计划可行性检查](../../../../books/part-07-agent/79-planning.md#把可行性检查交给明确的模型与求解器)。 |
| [SeqBoat v4](https://arxiv.org/pdf/2306.11197v4) | 2023-11-07 | 重要修订：新增异构模块与路由实现反侧，不把稀疏激活等同实测更快；不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 路由和执行粒度](../../../../books/part-02-model/22-long-context.md#conditional-attention-的路由粒度必须匹配执行粒度)。 |
| [PILL v1](https://arxiv.org/pdf/2311.02126v1#page=8) | 2023-11-07 | 窗前已有门控代码；新增同 adapter 模态门控开关的确版独立实证，2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch23 的消费者按模态有条件读取范围不变，受测差值小且分切片反向。 |
| [LLM-Guided Exploration v2](https://arxiv.org/pdf/2303.03480v2) | 2023-11-07 | 重要修订：只取目标检测阈值与终止行为的双向反例；不重复评分 | 深入完成 | 仅报告：Ch26 已区分感知假设与实际验证，没有可迁移的阈值或安全证据。 |
| [Evaluating LMs for Mathematics v2](https://arxiv.org/pdf/2306.01694v2) | 2023-11-07 | 重要修订：从首句/后续 query 的定性描述推进到交互步和用户经历的分切片；不重复评分 | 深入完成 | 仅报告：Ch66 已将交互轨迹、用户偏好与正确性分开，这批自选数学用户只限定试验人口。 |
| [Energy-Based Cross Attention v3](https://arxiv.org/pdf/2306.09869v3) | 2023-11-07 | 重要修订：新增编辑达成度与原图结构保持可能反向的配对测试；不重复评分 | 深入完成 | 仅报告：Ch24 已要求分开验目标效果及非编辑结构，CLIP/DINO 代理不认证像素或身份保持。 |
| [SQLPrompt v1](https://arxiv.org/pdf/2311.02883v1) | 2023-11-07 | 普通查询综合的多提示对照分列同实例执行与测试套件语义，2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 只读接口](../../../../books/part-07-agent/78-tool-calling.md#只读数据接口也有语义布局)已区分候选选择、重复结果与数据责任。 |
| [Abstract State in Embodied Sequence Modeling v1](https://arxiv.org/pdf/2311.02171v1#page=6) | 2023-11-07 | 控制是否给中间观测，分测全局位置与局部状态读出，2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25 的状态探针与行为验收边界不变，不能把不同层最优的读出当作规划器可控状态。 |
| [A Foundation Model for Music Informatics v1](https://arxiv.org/pdf/2311.03318v1#page=4) | 2023-11-07 | 分别改变预训练音频窗口与表示帧率，对比需要不同时间跨度的任务，2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch23 音频时钟及窗口已有分验原则；不把音乐探针上单个工作点变成通用配置。 |

## 4. 证据与知识整合

### [S-LoRA v1](https://arxiv.org/html/2311.03285v1)

[v1 §§3–6](https://arxiv.org/html/2311.03285v1#S5.SS1)：不同 adapter rank 和不同序列长度都在生成迭代中引入动态分配，且单个片段都可用 hidden size 为共同页维度。保基座和 activation 之外的一块池，给二类对象同时分配页，而不让对象身份互通；CPU 保完整 adapter 集，活跃 adapter 传至 GPU，预取付 H2D/驻留成本，异构矩阵运算需容纳 rank 变化和非连续页；TP 另需通信，不从统一分页自动得到。§7 表 3 的 A100 80 GB S1、5 adapters 为 8.05 vs 2.04 req/s（比较 naive vLLM-packed），2000 adapters 时该基线 OOM，不能在虚构分母上给倍数。Fig 9 在单 adapter 下预合并反而胜出，提示稳定 workload 不必支付逐 token adapter 运算。§8 认可已有 Punica 的分解思想和 kernel 来源，不把统一分页外的所有子机制称首创。未运行 kernel 或生产 trace。

§7.2 的 `no-unify-mem` 对照更接近单独考察池策略；`bmm` 同时取消共池与定制 kernel，不能用此配置拆出独立的 paging 收益。Books 判为已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#多类-cache-共享-hbm-时allocator-与-router-必须共用一个-contract) 已说明共池对象各自依赖与回收；`INFER-PAGED-ATTENTION` Ch47 的模型/adapter 身份只约束 KV 内容共享，不是物理容量的 owner。[独立决定](../_sources/daily-20231108/BOOKS-REVIEW.md#527-s-lora已有覆盖不新增书段)不另改书。

### [LSS Transformer v1](https://arxiv.org/pdf/2311.02382v1)

[v1 §§3–5 Figs 2–4](https://arxiv.org/pdf/2311.02382v1)：融合路径先 gather attention 输入片段，再投影得到所需 K/V；Q、输出和 token loss 留在本地，输入 gather 的反向为 reduce-scatter。Fig 3 同序列不同位置的参数切片不按复制参数同步，跨不同数据、相同全局位置行的分组仍归并。Tables 3–4 的小模型 enwik8/Summit V100 是弱扩展，24→3456 GPU 时 348→50,112 token，161% 随矩阵大小和利用率变化，不能与固定形状强扩展互换。Fig 4(a) 864 GPU 的 151/147/118% 分别是两项均开、只剩梯度平均、两项均关，没有只开融合的一格。通信占比随规模也会上升；不外推其它网络或模型。

Books 写前核对发现 `TRAIN-TENSOR-PARALLEL` [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界) 已有序列和计算的布局，但没有同层异构的参数复制范围例子。已补按全局位置行分组和局部 loss 归约约定的反例，[实际写后核对通过](../_sources/daily-20231108/BOOKS-REVIEW.md#139-lss独立-post-通过)；不改变现代 Context Parallel 或 Ch40 的默认组拓扑。

### [OpenAI DevDay](https://openai.com/index/new-models-and-developer-products-announced-at-devday/)

[官方原公告](https://openai.com/index/new-models-and-developer-products-announced-at-devday/)比原需多轮提议的接口多了同一消息返回多个函数提议，未证明工具可安全并行、已执行、已授权或部分失败自动补偿。JSON mode 约束 JSON 语法，不是业务 schema；preview 标 128K，未提供长文任务能力对照；seed 是尽力复现。Assistants beta 让 Thread 持久状态和托管知识/工具由服务持有，但可保留的会话历史不等于模型每次可访问的上下文，更不等于托管方公开了调度算法。只作 Ch78/84 已有接口分责的历史例，不从厂商公告推因果数值。

### [Whisper large-v3](https://github.com/openai/whisper/releases/tag/v20231106)

[精确相邻 tag](https://api.github.com/repos/openai/whisper/compare/v20231105...v20231106)显示 `audio.py` 由只接受 80 个 Mel 频带改为可接受 80 或 128；`transcribe.py` 把权重配置的 `model.dims.n_mels` 传给特征提取，语言 token 的边界也随模型词表规模确定，新加粤语 `yue`。`large` 别名从 `large-v2` 切到 `large-v3`；固定旧版仍可选，固定 80 的外部消费者则不能仅换权重。作者的 [Common Voice 15 / Fleurs 对照](https://github.com/openai/whisper/discussions/1762)同时变了训练数据、特征、语言 token，且图只列新版错误率低于 60% 的语言，并混有按语言区分的 WER/CER；不从图归因于频带数，也不证明实时、同吞吐或全语言改善。仅报告 Ch23 的制品兼容例，不改书、不声称复现。

### [ChEF v1](https://arxiv.org/html/2311.02692v1)

[§2/3.4 Fig 6](https://arxiv.org/html/2311.02692v1#S3.SS4) 固定 CIFAR10 或 ScienceQA 与一组模型，改 recipe 及问法；PPL 形式在所示任务较直接生成方差小，加入 CoT 单独并未改善稳定性。PPL 需候选概率等接口；两个协议分数不同不等于模型自身能力变了。只报告 evaluation protocol。

### [GLEN v1](https://arxiv.org/html/2311.03057v1)

[§§3.3–3.4/5.2 Tables 4–5](https://arxiv.org/html/2311.03057v1#S5.SS2) 用词法 ID refinement，推理路径仅在同 ID 内打破平局。NQ320k collision 子集 R@1 41.5 vs 随机 31.9，全体只有 69.1 vs 68.6；零样本两个 BEIR 子集平均 nDCG@10 16.8，不及 BM25 32.0。保映射维护与自回归成本，不称消灭索引或一般优于 lexical retrieval。

### [DARE v1](https://arxiv.org/html/2311.03099v1)

[§§3.2、4.3–4.7](https://arxiv.org/html/2311.03099v1#S4.SS4) 在匹配的父权重上作用于 SFT 差分，drop 后重缩放区别于直接删权重；Fig 6–7 的 DropOnly 比较支持残值 rescale，不推出所有稀疏比例及任务均稳定。Fig 5 在 encoder 上对 RegMean 略负，且合并通常未超单任务模型；持续预训练差分不能继承同一条件。原摘要/引言数学分数口径不一致，本稿不采未经消解的分数。

### [CoVLM v1](https://arxiv.org/html/2311.03354v1)

[§§3.3/4.1](https://arxiv.org/html/2311.03354v1#S3.SS3) 解码发出实体/关系边界标记后回读相关候选视觉区域；HICO-DET Table 3 的零样本与训练过任务的 baseline 不能混为一组。未找到同数据/骨干只关闭视觉回读的能量化单点归因的对照，额外检测与往返成本未复现。

### [GLaMM v1](https://arxiv.org/html/2311.03356v1)

[11-05 窗前公开分支固定图](https://github.com/mbzuai-oryx/groundingLMM/blob/fbdbbd66f5725a38813101cd54a659cdd99af97f/images/tables/GCG_Table.png)已给 GCG、提及到像素、GLaMM/LISA* 的测试 AP50 28.8/28.4、mIoU 67.1/66.3、CIDEr 49.0/48.9；不是同结果。原榜 [v1 §§3.1/4.5/5.1、Table 3](https://arxiv.org/html/2311.03356v1#S5.SS1)给 AP50 26.0/25.1、mIoU 62.0/61.6、CIDEr 34.8/33.0；旧回执把 AP50 写为 mIoU，本稿按原表纠正。只收新版确版及文中 benchmark/test 定义，不将两个制品的绝对数差归因算法迭代。GranD 的 810M 是作者计量的区域数，非人工审核；与 CoVLM 分属视觉回读与像素输出，不并案。

### [EAR/EARnest v1](https://arxiv.org/html/2311.02616v1)

§3.3 让词法/语义与 QNLI 分别给小候选池，对两池笛卡尔积做 cross-encoder 联合评分；EARnest 另加共有实体线索。§4 的 5,918 个 HotpotQA dev 桥接题是 distractor 而非开放检索；Table 2 的 MAP：单 MSMARCO 0.64、线性融合 0.68、EAR 0.71、EARnest 0.74，而 EAR 的 R@10 与线性融合同为 0.86。配对带来额外评分，排好支持句不等生成答案正确、查全或形式蕴含，仅 report Ch76 分开召回与组合的例子。

### [Attention or Convolution v1](https://arxiv.org/pdf/2311.02772v1)

§§3–4 在 HuBERT 训练设置比较卷积融合型 Conformer 和稀疏注意力型 Sparseformer。Tables 1–2 的 W1A1 下，Sparseformer-DN-S 与 Conformer-S 的 ASR WER 为 19.33 vs 20.52，BOP 为 10.70 vs 15.94，但语音识别仍不及同表 FP32 vanilla 6.89，也没有匹配模型宽度。A100 的时间列是理论估算，作者关于量化模块误差传播是解释假设，不能写成异构模块一定有害或同端到端延迟；未复现，只报告特定位宽条件下的取舍。

### [Self-Correction and Trust v1](https://arxiv.org/html/2311.02801v1)

§4/[§5.2 Figure 5](https://arxiv.org/html/2311.02801v1#S5.SS2) 在 `gpt-3.5-turbo-0613`、TruthfulQA 选项题、两种温度与最多七次自纠的设置，首轮有更多对转错而非错转对，比较随机改答参照和实际准确率；回答停止翻动并不保证已对。额外生成和上下文都是代价，证据只来自这一个模型和任务协议，不代表带独立检索反馈的自修。只报告 Ch80 的复核条件，不采用有害示例或提示。

### [RA-DIT v3](https://arxiv.org/html/2310.01352v3#S4)

[v2](https://arxiv.org/html/2310.01352v2#S4) Table 3 只有 RA-DIT 65B 关闭检索的零样本常识对照。v3 保留该行并新增启用检索的一行：平均 74.5→74.9，BoolQ 86.7→85.6，OpenBookQA 58.8 不变。旧 caption 仍写无检索，以新行标签和正文区分两设定。冻结 context encoder 的设计在 v2 已有，v3 新注释也不是重建索引的成本实测。只保留在同一模型下检索效果可能分化的历史对照，不给其它任务推荐统一开关，不改 Ch76。

### [COSMIC v1](https://arxiv.org/pdf/2311.02248v1)

§3–5、Tables 2–3/7：从转录生成监督 QA 并配原音频/ASR，在在训任务和未训练的语言/领域切片分别测。Table 7 的有/无 bias 列不是训练消融；LibriSpeech test-clean 的第一组总体 WER 21.15→16.90、词表命中人口 B-WER 38.76→19.58，不能与 GPT 生成的 SQA 评分混成同一个质量轴。训练约 450 h、50K 段/856K 合成问答；合成生成器与测试参考在部分任务同源，需保真实标注和音频支撑。Ch23 消费者合同不从单工作点改写，微软 2024 正式页为后版，不替 v1。

### [CAME v1](https://arxiv.org/pdf/2311.02834v1)

§3.2–3.4、§5 Tables 2–3：共享底层，三专家分别做 lexical/local/global matching，先共同训练再竞争；线上仍合并多专家分数，而不是 router 只调用一个。MS MARCO 全法 MRR@10 41.3，去 hard negative 39.0，在该已去 hard negative 设置上另去专门阶段 36.5、去标准阶段 37.9；不能把梯度分配对比和额外负样本混在一项。共享与融合有实际在线成本，缺同生产负载延迟。Ch76 保召回、路由与分数融合的既有边界。

### [CTCD v1](https://arxiv.org/pdf/2311.02849v1)

§3/Fig. 2、§5.1/Table 1：6-layer 与 4-layer BERT 在同一任务无关预训练阶段接收真实标签和对方软分布；学生反向提供的是监督，不是修改真实标签。GLUE dev mean 的 20 epoch CTCD 79.12 对同代际一向蒸馏 78.39、独训大基线 78.06；10 epoch 两者仍都低于大基线。§5.1 的 10 epoch 资源例为 AMP、3 GPU-day 对总 2.3（1 预训+1.3 蒸馏），不是相同训练费；具体单模型先后训练、重映射和任务人群不同。Ch29 保单向/共同学习的适用区间，无本窗普遍“小教师更好”结论。

### [Asymmetric Masked Distillation v1](https://arxiv.org/pdf/2311.03149v1)

§3.2–3.3/Fig. 3、§4.2 Table 1：同见位置以投影直接对齐，teacher 多见位置交生成支路，学生仍保像素重建；不是少看 token 即免费。SSV2 对照用 16-frame ViT-B、学生 90% mask、每组 200 epoch，教师是已训练 2,400 epoch 的 ViT-L。mask 比和 generator 深度影响结果；Table 2 的训练延长版及主文 73.3 不作仅切换信息可见性的因果。Ch23/29 的表示/监督边界不因旧受测 recipe 另加规则。

### [Adaptive ViT Scaling v1](https://arxiv.org/pdf/2311.03233v1)

§3–5/Figs. 3–8 在 120² ImageNet-21k 预训练族上拟合不同 patch 形状的 compute–error 曲线，再通过可转换的 patch projection/位置参数逐阶段改尺度。Fig. 4 V640-12 的约 2.5 倍是特定 ImageNet 10-shot 目标附近的训练 FLOPs 差，非同 GPU 墙钟；宽度转换有不同初始化损失，拟合也用了已测曲线，不能直接外推推理、任意 tokenizer 或无换形开销。只报告 Ch28 预算分配的实验反例。

### [AutoCompressors v2](https://arxiv.org/pdf/2305.14788v2)

v1 已有 OPT 的软摘要循环；v2 §4.3/Table 3 才新增 Llama-2 7B，冻结本体、LoRA 优化 attention 并学摘要 embeddings，15B RedPajama、6,144 训练段。最后 2,048 token 的评价里，以同 6,144 来源长度比较，summary PPL 5.07、延长 full attention 4.76；与较短强基线近似不是等长度无损。§5/Table 4 的 11 个 ICL 任务多项得益，但随任务/设置变化，且有微调后零样本退步。Ch75 [净成本门槛](../../../../books/part-07-agent/75-context.md#容量准入与延迟-break-even-要同时成立)已要求预处理和在线都结账，不用压缩比签实时收益。

### [ChatCoT v3](https://arxiv.org/pdf/2305.14323v3)

只采 v3 §5.3 新增 Table 6 的 MATH Number Theory。正文将 Frequency 定义为正确使用工具的题目数占所测题目数，Success 为成功使用次数占全部工具调用次数。ChatCoT 两列为 70.0%／92.0%，无 tool knowledge 为 56.0%／93.0%，CoT w/ Tool 为 3.0%／85.7%。前项不是未过滤的发起率，分母也与后项不同；两列均不是最终解题率，不能相乘补出解题率、总调用数或费用。v2 的生成 token 数表只是从 Table 6 移到 v3 Table 7；不以此证明授权、服务执行或真实业务效果。

### [IdleViT v2](https://arxiv.org/pdf/2310.05654v2)

只采附录新增记录：App. C/Table 4 的 ImageNet validation、`k=0.7`，所有图像位置中曾重选 22.1%，最后层活跃位置占所有位置 34.3%，其中曾 idle 后重选的占该层活跃分母 32.9%（不是全部位置约三分一）。App. B.1/Table 1 的 DeiT-B `k=0.7` 从 278.8 到 424.0 img/s、81.8→81.1 Top-1，单 V100 batch 128，与 LV-ViT-M 的 46% 不是同模型。恢复参与不能认证已找回的语义或已跳过层的原状态，前版机制只作前提。Ch23 若后续落实该分支仅将该统计作为有分母的旁证。

### [Transduce and Speak v1](https://arxiv.org/pdf/2311.02898v1)

原榜 Cross #606，源分类 eess.AS、交叉 cs.LG；确版 v1 §2、§3.3/§4 Tables 1–2：将文本到中间码的单调对齐交给轻量转导，波形由另一段并行生成，声学合成与序列对齐分责。LibriTTS 实验中实测 RTX8000 上方案为 10.28× 实时，完全非自回归的 VITS 是 96.40×；质量指标并非相同操作点，VALL-E 是较小数据的非官方实现，不据其延迟当普遍优势。只给正常 TTS 生成范式、质量与算力的反侧，不扩展身份仿冒或复现。

### [What Knowledge Gets Distilled v3](https://arxiv.org/pdf/2205.16004v3)

只取新增 §6/Fig. 7/Table 1：[v2](https://arxiv.org/pdf/2205.16004v2)已有只给学生 MNIST 原域而比较教师外域的试验，新增的是决策边界测量。定点对照为选同域三个数据点建平面、在平面比较预测 IoU，共 50 组；MNIST-Color 对独训 0.4156 和 KL 0.6711，原域 CRD 0.9062 一格反低于独训 0.9107。只能说这些空间切面上更像；玩具线性解的唯一性需 `[x,1]` 设计矩阵满列秩、精确 teacher logit 拟合，不能把印式原向量“至少 m+1 个线性无关”照搬到非线性模型。保 Ch29 的 teacher 代理和外域不保真边界，不采攻击对照。

### [Planning Abilities v2](https://arxiv.org/pdf/2305.15771v2)

[v1](https://arxiv.org/pdf/2305.15771v1)已有 VAL backprompting 和 15 轮上限，v2 §5.3/App. A.12 新增 Blocksworld 人类对照：独做 49 人、有 GPT-4 建议 48 人；正确率、用时和认知负担未检出显著差异，3/48 误接受错误建议，其中 2 人提交。不能把未显著当作等效或把受助错误分母换总参与者；模型建议无法自签约束、目标和执行结果，Ch79 已分离候选、求解器和环境验收。

### [SeqBoat v4](https://arxiv.org/pdf/2306.11197v4)

[v3](https://arxiv.org/pdf/2306.11197v3)已有 SSM 便宜状态、选择性 GAU 和宽基准的省算结果；v4 App. E/Table 8 新加异构模块、scatter 意义下的反例。Image 验证同列：单 SeqBoat 90.36 / 1.33×、并行可选 GAU/FFN 89.74 / 1.20×、附加 FFN 89.60 / 1.13×；速度分母分别是该任务的 MEGA，不是 GPU 在线吞吐。作者明确现实现未用 fused kernel，搬拷可能吞掉稀疏收益；不是理论复杂度导致的必然结论。Ch22 已要求路由与执行粒度、实际活跃与搬运同账，不补共享正文。

### [PILL v1](https://arxiv.org/pdf/2311.02126v1#page=8)

窗前 [11-02 固定树](https://github.com/DSaltYfish/PILL/blob/69726e802f87f575699b0b766512ed6845910aef/model/llm_model.py)已经包含带图像位置条件的注意力门控。只采精确 v1 Table 3：ScienceQA test，无视觉预训练配置下同 MoMAE + linear adapter、打开 MAG，overall 89.20→89.60%，IMG 85.57→86.07%，但 TXT 88.51→88.22%，G7–12 88.13→88.00%。同表不同 adapter/预训练轮数的组合不是该开关效应。没有重复 run/区间或真实工作负载净费用，不把这一对当新融合机制或改 Ch23 的保证。

### [LLM-Guided Exploration v2](https://arxiv.org/pdf/2303.03480v2)

[v1](https://arxiv.org/pdf/2303.03480v1) 已有目标 grounding 和路径，旧 RoboTHOR 结果／提示对照不是新增。v2 §IV Table I 在 RoboTHOR validation 同法改变 STOP 判定中的视觉置信阈值：0.60/0.85/0.95 的 SR 为 13.8/35.0/18.0%，SPL 为 7.2/21.9/11.3%。漏过或错认都能使指标下降；作者在同验证设置选阈值，不能给测试、真实导航、碰撞安全或其他目标一刀切。Ch26 保感知、停止与环境验收的分责。

### [Evaluating LMs for Mathematics v2](https://arxiv.org/pdf/2306.01694v2)

[v1](https://arxiv.org/pdf/2306.01694v1) 已描述首问多定义／原题、随后多纠正／追问，以及正确性和有用性不一致。只收 v2 §2.3/Fig. 3 用原交互数据构造的分布：0 是用户首问，1 是接到第一次响应后的下一问；首问按既有使用经历分组，经验少的人更常贴整题。此为观测比较，进入第二问的人口受停止行为影响，不能把两栏差异归因给模型或说专家/新手使用必然如此。把静态题分数和真实交互路径分开，不重做 Ch66。

### [Energy-Based Cross Attention v3](https://arxiv.org/pdf/2306.09869v3)

[v2](https://arxiv.org/pdf/2306.09869v2) 已有动物/物体编辑和两轴代理、旧条件更新与反演；只取 v3 App. D.5/Table 2 新任务中的加眼镜切片。CLIP 判断更像目标文本为 99.0%（该方案）对 74.0%（CycleDiffusion），DINO-ViT 结构距离同时从基线 0.018 增至 0.029（越小越好）。一边提高不证明另一边也胜、局部像素不变或保留身份；任务定点参数与额外生成步骤也计费。Ch24 只保双轴验证，不采用身份编辑流程或外推。

### [SQLPrompt v1](https://arxiv.org/pdf/2311.02883v1)

§3–4/Tables 2–3，只核 Spider Dev 普通查询评估。零样本量化 PaLM FLAN 62B 上，相对单 verbose，混合提示的 EX 70.8→70.5、TS 62.9→63.2，方向可以相反；540B 的 TS 对两个单设定的较强点 64.1→65.5。一次相同执行结果不认证查询等价，测试套件也只覆盖所造实例；更多候选和执行轮次不是零成本。Ch78 已有只读范围、选择与执行准入的区分；不移到生产库，不给绕过或注入内容。

### [Abstract State in Embodied Sequence Modeling v1](https://arxiv.org/pdf/2311.02171v1#page=6)

§3–4/Tables 1–2 在 BabyAI 比只看初态、语言、动作与每步可见环境的序列模型。GoToLocal 各指标跨层取最佳探针：遮中间状态的 Agent-Loc 99.5 对 97.8%，Neighbor-Type mAP 却是 75.2 对 84.4；更复杂的 MiniBossLevel 不能复用简单场景的优势。探针用环境标签评估可读信息，较易解码不等策略用了该量、知道真实场景或鲁棒；旧基线多观测也不是相同输入预算。只作 Ch25 状态可读性与实际控制分验的受限报告。

### [A Foundation Model for Music Informatics v1](https://arxiv.org/pdf/2311.03318v1#page=4)

New #538，§§3.2–3.3/4、Table 1。FM2→FM3 保 330M BERT、75 Hz、随机量化和作者内部数据，预训练片段 5 s→30 s：downbeat F1 0.669→0.703、结构边界 HR.5F 0.490→0.641，但 beat F1 0.856→0.855。另一次 FM5→FM7 比较固定表列 330M Conformer、30 s、随机量化与同类内部数据，75→25 Hz：两个和弦指标 0.702→0.714、0.715→0.726，结构边界 HR.5F 0.710→0.699。前者是预训练所见秒数，后者是每秒表示数量；保留细时间与长范围任务各自验收，不能把两轴交叉拼成同训练预算、两个 tokenizer 的独立因果，或实际吞吐对照。只报告 Ch23 的音频时间轴选择，不外推到语音生成。

## 5. 缺口与下一步

以下外部缺口均为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；依 §2 与本节的定点重开条件，只恢复受影响的来源或贡献。

- 已将实际 [New/Cross 题摘和日期](../_sources/daily-20231108/DISCOVERY.md) 与 [Replace 版差](../_sources/daily-20231108/REVISION_REVIEW.md)分类。#444 CogVLM 的 10 月固定稿有同证据、#862 的参数与上界已有父版，均排除相应贡献。#957、#976 等只保真实改动，Whisper 家族不重复。
- **外部保留，非正面证据。** #77 PASTA、#378 Graph Sampling、#331 MaRio 已证早公开代码，仍缺带可见钟的具体论文对照；#425 GTP-ViT 缺旧代码公开钟和 Table 1 版本。#293、#515、#742、#788 与 Framework Tax 只需重开具名图表的历史确版；不据它们支撑候选、Books 或完整覆盖。#555 CoVLM 只用原榜定论文事件，官方项目页无取到早期档，不宣称项目首公。机构剩余可恢复范围见 §2。
- **早稿归属隔离（受阻）。** #273 Octavius v1、#838 LM-as-an-Examiner v2、#892 MetaGPT v5、#784 RECKONING v3、#989 AMAGO v2 的原 arXiv 事件日期均保留 **2023-11-07**；较早公开 note 未取得必要确版。不入 §3–4 正面证据或 Books。[版本对照、已查路径及最小重开条件](../_sources/daily-20231108/DISCOVERY.md#独审后五项早稿归属隔离)按具名表、图或小节恢复，不重跑整个家族。
- **Books 处置。** S-LoRA 已有覆盖；Ch37 的 LSS 保留原实际 POST。IdleViT v2 仅报告；v1 的 [Ch23 窄段 PRE](../_sources/daily-20231108/CALIBRATION.md#idlevit-v1-独立-pre)归属 10-11，另由该日协调授权、实际写入与独立 POST；不是本日改书，也未计为整合。未修改 Books 或 State。

## 6. 复核

复核者：Codex（Pascal，非本日报作者）

结论：通过

- 重解同期 CS 原榜三分区（558 New、80 Cross、430 Replace），逐条对齐 32 个正面候选、§4 证据与 Books 处置；复用[前批具名回执](../_sources/daily-20231108/CALIBRATION.md)，新核 #538 Table 1 的两轴、#805 Table 6 分母及 Ch78 双 gate。已核相应修正落盘，不把 1,068 条原榜视作全文复核。
- 独核五项保留的 2023-11-07 arXiv 事件未进入正面证据或 Books；核高信号排除、来源实际边界与分层抽样，见[末轮回执](../_sources/daily-20231108/CALIBRATION.md#非作者末轮与验收范围)。§2/§5 的外部保留不支持覆盖无遗漏；只在原件可得后重开所列局部。混元未访问。
- 复用 S-LoRA 已有覆盖和 [LSS 实际独立 POST](../_sources/daily-20231108/BOOKS-REVIEW.md#139-lss独立-post-通过)。IdleViT v2 仅报告；其 v1 的 10-11 Books 处置不计为本日写后或本日未结项。
