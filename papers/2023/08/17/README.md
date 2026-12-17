# Daily Research — 2023-08-17

**规范：** V3
**窗口：** 2023-08-16 ～ 2023-08-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:48:06+08:00

## 1. 结论

08-16 的主要设计差额是：一次性 DNN 批处理可在剩余截止预算内主动等一次合批机会，且调度策略会改变忙闲指标的扩缩容含义；RAVEN 则须分开续训目标、示例检索与 FiCL 编排的证据。24 个候选家族均核过确版与 Books 判断，含 Style Over Substance 的专家评审、Qwen 契约修订和 IP-Adapter 制品发布，不把跨分类或前窗论文重计。#218 仅采跨 API 快照的防御侧汇总。Ch56 一处窄差额已落稿并通过写后复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 个 pubDate 转北京；本窗只有收购 Global Illumination 公告（不含目标机制） | 已检查 | 限带日期的 RSS |
| SRC-ANTHROPIC | [Research 升序第 1 页](https://www.anthropic.com/listing/research/sort-oldest/1)止于 08-08，[第 2 页](https://www.anthropic.com/listing/research/sort-oldest/2)起于 10-04，各 24 条，无 08-16 条目；[08-15 SKT 公告](https://www.anthropic.com/news/skt-partnership-announcement)为窗外近邻 | 已检查 | 限当前作者目录的有序日切片，不证明未收录渠道无发布 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/08/)与[末页](https://research.google/blog/2023/08/?page=2)、[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)；两处切片跨过 08-16。[Google 2023 出版目录](https://research.google/pubs/?category=2023)抽查仅能定位年，官方出版入口当窗 CDX 无捕获 | 受阻 | 需日级同期 Google Research 目录或具名一手发布；现行博客不代论文日档 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)；08-14 与 08-19 之间无该日出版日标 | 已检查 | 限实际返回的日期切片；再版若出现实质变化须定点重开 |
| SRC-QWEN | [主分支日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-15T16%3A00%3A00Z&until=2023-08-16T16%3A00%3A00Z)；显示 15 项，实际窗内 7 条。已对读 #201 合并前后原文件；#204 GIF 与文案不改变行为 | 已检查 | 仅此主分支与具名合并，不代表同期全组织或 tag 发布 |
| SRC-DEEPSEEK | [组织仓按创建升序](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=5)已恢复，首 5 条最早为 2023-10-20 的 DeepSeek-Coder，官网当窗精确 CDX 无捕获 | 受阻 | 仓库创建不是首公开时钟；需同期官网或具名作者制品 |
| SRC-MOONSHOT | [早期网站 master 精确窗](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?sha=master&since=2023-08-15T16:00:00Z&until=2023-08-16T15:59:59Z&per_page=100)返回空；旧站和 Kimi 博客精确 CDX 无捕获 | 受阻 | Git 不代部署；需同期站点或可定日作者工件 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现行页可读但当窗精确 CDX 无捕获；[ChatGLM2 主分支日切片](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-15T16%3A00%3A00Z&until=2023-08-16T16%3A00%3A00Z)无窗内项 | 受阻 | 仅结束该分支；待同期目录或具名发布原件 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11/11、无续页，窗跨 06-13 PolyVoice 与 08-28 MagicEdit 之间 | 受阻 | 同期技术博客未恢复；不能从目前论文档推断无发布 |
| SRC-BAIDU-ERNIE | ERNIE `release/v1.5` 精确窗为空，PaddleNLP `develop` 一页仅 [#6738](https://github.com/PaddlePaddle/PaddleNLP/commit/d75741bbfa1d4391fff9cd84d712f7819ea21817) 移除 GPT-3 benchmark/CI 环境开关，非通信实现或 ERNIE 模型发布；现技术博客无旧切片，两旧入口当窗 CDX 无捕获 | 受阻 | 按可定日作者技术正文或工件重开；千帆日志和分支不代研究日档 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)及[中文现行档](https://www.minimaxi.com/blog)可读；中英文博客及旧域首页精确 CDX 未恢复同期回放 | 受阻 | 当期技术发布、可定日作者工件或有实际分页的旧目录可重开 |
| SRC-ARXIV | [08-16 CS 原榜](https://web.archive.org/web/20230816060319id_/https://arxiv.org/list/cs/new) 249 New、41 Cross、201 Replace；主题筛选及具名续读已记录。独立 `stat.ML` 9 条、`cs.DC` 6 条，定点去重 #288/#58；[#491](../_sources/daily-20230817/DISCOVERY.md#具名修订差额) 无新防御评价 | 已检查 | 限 CS 覆盖主题和实际分类补检；独立 CV/CL/LG/AI 只得邻日，不用 CS 主题切片冒充独立原页 |
| SRC-LLAMA-CPP | 主线 REST 精确窗为空；HTML 日切片的 5 项均在窗外。[#2615](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2615) 与 [#2627](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2627) 的 Metal 合入分别是北京 08-17 04:07:05 / 04:08:29；#2627 在本窗仅开 PR，非主线交付 | 已检查 | 限两个具名 Metal 合入及主线；现 release 查询未能把 tag 绑定到本窗差额，不称已核全量发布 |
| 表外：[IP-Adapter 作者制品](https://github.com/tencent-ailab/IP-Adapter/tree/3006c4194777dd1a9476d473a5933ba455360c9b) | 窗内作者 GitHub push、模型加载确版和 HF 权重指针共同核身份；前窗论文不重计 | 已检查 | 仅静态链与 SD1.5 组合，非实际加载回归；不据此恢复混元来源 |

[发现和本日恢复记录](../_sources/daily-20230817/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Symphony v1](https://arxiv.org/html/2308.07470v1) | 2023-08-16 | 用最紧完成期限与下一档批执行 profile 约束主动空等，并以同系统对照检查批效率如何改变容量信号；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) 仅补一次性 DNN 的有界等待与容量信号，独立写后通过 |
| [RAVEN v1](https://arxiv.org/pdf/2308.07922v1) | 2023-08-16 | 固定检索器后改变 reader 的续训目标；推理另用 FiCL 分组突破每段编码长度，两种干预分别验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` Ch76 的证据/示例分责和 `TRAIN-PRETRAINING` Ch28 的目标责任不改；不从选点结果批准 FiCL 为默认输入布局 |
| [Style Over Substance: Evaluation Biases for Large Language Models v2](https://arxiv.org/abs/2307.03025v2) | 2023-08-16 | 重要修订：新增专家与众包在同类成对评价协议下的对照；Multi-Elo 不是 v2 首创，不重复评分 | 深入完成 | 仅报告：有价值的受限复核样本；不改变 PLATFORM-EVALUATION-SYSTEM 的分维度、来源与偏差校准要求 |
| [Qwen #201 非流式主线修订](https://github.com/QwenLM/Qwen/pull/201) | 2023-08-16 | 重要修订：非流式 wrapper 改用一次性 chat 返回；流式分支不改，不重复评分 | 深入完成 | 仅报告：特定版本包装器的返回契约纠错，不新增服务抽象 |
| [STEER v1](https://arxiv.org/html/2308.07645v1) | 2023-08-16 | 生成合成集时分别调域内一致性与样本多样性，并用真实保留集上的下游模型检验两者不互代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27 的合成数据验收不因局部解码配方或代理分数更新 |
| [Gradient-Based PTQ v1](https://arxiv.org/html/2308.07662v1#S3.SS1) | 2023-08-16 | 同一校准设置的特征匹配目标在不同视觉架构上改换排序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 校准人口与重构目标](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替) 已分开匹配目标、量化误差和持出质量 |
| [AGM v1](https://arxiv.org/html/2308.07686v1) | 2023-08-16 | 用静音子集的边际输出估计模态相对学习速率，为没有独立 late-fusion head 的模型提供梯度调制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 保留早/晚融合下的具体反例；静音反事实和独立训练参照不是因果归因，不写通用调制策略 |
| [FOBAR v1](https://arxiv.org/pdf/2308.07758v1) | 2023-08-16 | 以候选答案回填题中已知量，与正向投票联合排序，改变「更多正向样本」这一个验证选项；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-PLANNING` Ch79 的验证责任不变；同模型回填不是外部事实或规则裁决 |
| [SciRE-Solver v1](https://arxiv.org/pdf/2308.07896v1) | 2023-08-16 | 复用先前分数求值递推估计积分项导数，改变同 NFE 下的误差–画质取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；不把噪声日程、时间网格及固定 NFE 比较改写成通用低延迟配方 |
| [IP-Adapter SD1.5 初版制品](https://github.com/tencent-ailab/IP-Adapter/tree/3006c4194777dd1a9476d473a5933ba455360c9b) | 2023-08-16 | 重要修订（同族制品发布，非论文换版）：确版 loader、投影/attention 权重及编码器配套，不重复评分 | 深入完成 | 仅报告：验证可取得的组合身份与消费边界；不重复 [前窗论文和 Ch24 处置](../16/README.md#ip-adapter-v1)，不宣称实际运行 |
| [Inference Delivery Networks v4](https://arxiv.org/pdf/2105.02510v4#page=17) | 2023-08-16 | 重要修订：给既有时均分配目标补上 NP-hard 归约，不重复评分 | 深入完成 | 仅报告：`INFER-SCHEDULING` Ch56；限定离线优化模型，不作为线上求解复杂度或运行性能结论 |
| [SuS-X v4](https://arxiv.org/html/2211.16198v4#A14) | 2023-08-16 | 重要修订：固定 SuS-X 路线更换生成支持库的模型，观察不同消费任务的名次反转，不重复评分 | 深入完成 | 仅报告：Ch23 的数据来源与消费者需分验；四集生成器敏感性不形成默认支持库配方 |
| [FLD v1](https://arxiv.org/pdf/2308.07336v1) | 2023-08-16 | 用可组合形式规则合成证明，再分别验同族复杂性、跨语料及自然解释迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27；当前证明格式和受限 T5 实验不批准通用语言推理 |
| [DreamWalker v1](https://arxiv.org/pdf/2308.07498v1) | 2023-08-16 | 把连续导航变成可展开的图上候选，并用真值预测替代和不同搜索深度检验想象误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-WORLD-MODELS` Ch25；视觉导航实例不改变既有抽象世界状态与真实控制分责 |
| [Multimodal Dataset Distillation v1](https://arxiv.org/html/2308.07545v1) | 2023-08-16 | 在配对图文对比目标上联合蒸馏两个输入，定对数比较只蒸馏一侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27；少训练对不等少生命周期计算或跨骨干可迁移 |
| [Prompt Switch v1](https://arxiv.org/pdf/2308.07648v1) | 2023-08-16 | 训练侧以跨帧提示和 caption 监督补视频表示，部署可保查询无关的离线特征；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；离线表示与在线交互是可选分支，不新增通用索引协议 |
| [EQ-Net v1](https://arxiv.org/pdf/2308.07650v1) | 2023-08-16 | 权重共享的量化超网同时覆盖位宽、对称性和权重粒度，再对可选子网做受预算搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` Ch49；不把精度预测与压缩比当硬件可执行或性能证明 |
| [Link-Context Learning v1](https://arxiv.org/pdf/2308.07891v1) | 2023-08-16 | 用支持集内的局部命名监督训练，再以新类别与替换标签检查模型是否消费当次示例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；构造名测的是上下文读出，并非学习因果或免适配 |
| [CMOTA v1](https://arxiv.org/html/2308.07575v1) | 2023-08-16 | 把跨帧记忆连接由每层收窄至顶层，并与无记忆及全层连接分开检验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；局部故事图像对照不证明长视频状态或所有层贡献 |
| [UniTR v1](https://arxiv.org/html/2308.07732v1) | 2023-08-16 | 在同一骨干交替使用图像 2D 与点云 3D 邻域，而非先将全部信息挤入同一投影；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；传感器投影与读出须独立验，不由离线检测推真实控制 |
| [Code-based Math Verification v1](https://arxiv.org/html/2308.07921v1) | 2023-08-16 | 固定数学题任务，区分计算过程自检、最终答题评分和多样本投票；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-PLANNING` Ch79；模型自产检验不是独立证明，不提炼开放工具执行策略 |
| [DiffGuard v1](https://arxiv.org/html/2308.07687v1) | 2023-08-16 | 图像 OOD 检测用带条件的生成式参照另做证据，并检验生成预算与检测质量不同向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；限固定图像类别与静态数据，不推出线上防御效果或阈值 |
| [DiffV2S v1](https://arxiv.org/html/2308.07787v1) | 2023-08-16 | 区分仅视觉观测、训练侧音频监督和测试时真值音频参照，并以分项评价说明替代边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；不引入身份重建配方或授权结论 |
| [Robustness Over Time: Understanding Adversarial Examples’ Effectiveness on Longitudinal Versions of Large Language Models v1](https://arxiv.org/html/2308.07847v1) | 2023-08-16 | 两代 API 快照的防御测量出现任务间反向，干净准确率、受扰准确率和相对降幅不能互作升级门；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分保义变体与普通调用噪声) 的同题分项和评估身份不变；不据两代快照建立通用发布规则 |

## 4. 证据与知识整合

### [Symphony v1](https://arxiv.org/html/2308.07470v1)

原榜 New #58。v1 §2.1 的 goodput 是各模型各自 p99 均满足其 SLO 时的最大合计吞吐，不等于逐条达标请求计数。§4.3 把「还可多等一个请求」与「当前批最晚能开始」分开：最早请求扣除网络时延后的执行截止，减去多一项的批执行预测时间，是前一条的边界；它不是 GPU 已预留或真实完成保证。固定启动开销不明显、已有大批、到达突发或期限不足时，不能把等待当默认。Fig. 4 的混合负载提升 34%–89% 是同系统的策略对照，BERT 弱合批工作点近持平；§4.5 的每模型排队与全局后端绑定分属不同线程，后者依然是共享协调点。§5.3 的 24 个模拟 GPU、10 个 ResNet、100 ms SLO 与 Poisson 到达才支持 Fig. 10 容量信号：Clockwork 和 Nexus 会先到满忙、后到峰值 goodput；不能把这组模拟写成实机扩缩收益。只采用一次性 DNN 的候选规则与观测边界，不外推到逐 token、KV 驻留或生产扩缩阈值。

Ch56 实际写后由未写该段的 Hegel 复核通过；用一次性 DNN 的范围，不授流式 LLM 扩缩容阈值。

### [RAVEN v1](https://arxiv.org/pdf/2308.07922v1)

原榜 New #245，[v1 §§3.3、4–5 / Tables 2–7](https://arxiv.org/pdf/2308.07922v1)。ATLAS 11B 的 5-shot NQ 把目标题放首/末是 0.7/29.8 EM，不证明所有 prompt 顺序效应同向。Table 5 在 3B 下对照额外 5,000 步 MLM，未复现前缀续训收益；续训固定 ATLAS 检索器、更新 reader，从另一起点训练的两条线还同时改变索引/检索器日程，不是完整的目标顺序因果消融。FiCL 不改权重，把不同组示例放入各段供独立编码，再让 decoder 融合；Table 3 的 11B 标准 5-shot/FiCL 报 NQ 32.7/33.5、TriviaQA 66.7/67.3，但 FiCL 用 64 段、每段 5 个示例，不是严格等编码或等示例预算。**Table 6 的 1-shot +9.8/−0.5 是示例检索对照，不是 FiCL 增益。** Table 7 中 3B 即使加 FiCL 仍低于自身零样本。只保两种输入组织的取舍；[Ch76](../../../../books/part-07-agent/76-rag.md#示例检索的目标是条件适配不是事实支持)已有示例与事实源分责，[Ch28](../../../../books/part-04-training-system/28-pretraining.md#曝光目标权重与少样本适配目标)把目标和适配单位分开；不从这组不等费对照写默认 FiCL 或通用训练配方。

### [Style Over Substance: Evaluation Biases for Large Language Models v2](https://arxiv.org/abs/2307.03025v2)

原榜 Replace #440。7 月 [v1 §2.3](https://arxiv.org/pdf/2307.03025v1) 把专家标注明列后续工作，Multi-Elo 当时已提出。落窗 [v2 §2.4、Table 1](https://arxiv.org/pdf/2307.03025v2) 从 5,280 个配对比较抽 200 个，20 名专家每人 10 个，众包与专家用同一指令。受控回答的 Elo 中，长答重大事实错误相对短而正确的答案在众包列是 1025 对 970，专家列为 892 对 1029；专家仍存在长度/展示位置偏好。200 是比较项而非问题数，受控答案由 GPT-4 生成并人工调整；未证明专家在任意任务无偏，亦不把 v1 的多维 Elo 重算为当日新机制。该证据为现有 Ch66 分维度与评分人群校准提供反例，不建议另写一段。

### [Qwen #201 非流式主线修订](https://github.com/QwenLM/Qwen/pull/201)

08-16 15:13:24 北京最终合入。对读[此前主线](https://raw.githubusercontent.com/QwenLM/Qwen/677180a65340c11f0ee9c9d44bfee7adb17a4352/openai_api.py)和[合入后原件](https://raw.githubusercontent.com/QwenLM/Qwen/718c7f2ea0e5c44356e4aa3e35b62b24ad8220fe/openai_api.py)：原非流式分支把 chat_stream 当二元返回解包，最终改用 chat；流式仍返回 EventSourceResponse，并由 predict 遍历 chat_stream。中间逐项收集生成器的尝试未合入，与此前 #177 role 策略也不同。静态差额不是服务运行测试、新 tag 或通用 OpenAI 兼容性证明。

### [STEER v1](https://arxiv.org/html/2308.07645v1)

New #134。相较已有的 expert/anti-expert 解码思路，STEER 将域微调模型与底模的预测差用于生成阶段，再以真实/已生成样本作为单独的负条件，目标是减少合成集重复而非提升单条回答的事实性。v1 方法段、Tables 1–2 / Figs. 3–4：同一 Falcon-7B 路线每法生成 1,000 条；CommonsenseQA 另用生成集训练 BERT、在五个真实切分验收，STEER 0.41±0.03、nucleus 0.40±0.03，真实训练资料参考为 0.55，不把均值小差写成已证优势。多样性、MAUVE 等代理与真实任务不能互作验收；另计域模型微调、更多解码分支、合成与下游训练，证据不支持合成集替换真实资料。

### [Gradient-Based PTQ v1](https://arxiv.org/html/2308.07662v1#S3.SS1)

New #141，v1 §3.1/Table 1 与 Table 4 的共同设置：AdaRound 的 W4/A4 ImageNet 中，ResNet-50 的 KL 低于 L2（59.738/61.318），ViT-B/16 则反过来（38.714/31.256）；MobileNet V2 的实验另用 W4/A8，不拿来混算。结论是校准匹配目标要在固定校准人口、块和位宽后以持出任务验收，不是「KL 更适合 Transformer」；原稿的 GPTQ 指 gradient-based PTQ，不是特指 LLM GPTQ。校准、迭代、硬件可执行格式与实际时延各自计费，不由图像分类给文本或实机签放行。

### [AGM v1](https://arxiv.org/html/2308.07686v1)

New #149。v1 §3 用真实/被置零输入集合的边际输出估计各模态贡献，以单模态 CE 与其移动平均调节反传；对照的 2022 OGM-GE 已经调制 late fusion，今次只计跨早/晚融合与不强求模态等强。Table 1 的 AV-MNIST 早融合联合准确率 71.15→72.26；§4.3/Table 3 的 CREMA-D 有一模态竞争指标上升、另一下降；App. B Table 5 换填充值亦改变指标。争用代理用另训单模态参照和 held-out 的线性拟合，不是部署时直接看到的内部因果；多个子集求值、移动统计和独立参照有成本。旧作者仓日期与实际公开文件的区别见来源记录。

### [FOBAR v1](https://arxiv.org/pdf/2308.07758v1)

New #178，v1 §§3.1–3.3、Algorithm 1 / Tables 2–4：先从正向采样去重候选，再对每个候选给定该答案、逐项遮住原题中的已知数，比较回填是否重现已知值；正反向分数联合排序，不发外部验算回执。GPT-4 普通 CoT 的 GSM8K 有局部增益，Complex CoT 的 SingleEQ 是反侧；不同底模和提示不可合并。反向链数还乘候选数、掩码题数，固定每方向采样数不是总模型调用或 token/墙钟配平；原题有歧义、错误候选能回填、或者题目不能局部重构时，保独立解算/规则验证或原投票。不把后续版本的证据带回 v1。

### [SciRE-Solver v1](https://arxiv.org/pdf/2308.07896v1)

Cross #288 与 `stat.ML` 同一事件。v1 §§3–4 把连续 ODE 的分数积分项写成另一种展开，并用已求值的邻点分数递归估导；保持预训练分数模型，不等于不用网络或精确导数。连续 CIFAR-10 VP-deep 报 12/20 NFE 的 FID 3.48/2.42；离散模型另用时间表，Figure 4 / Table 2 的递归和有限差分比较应保持作者给定轨迹与 NFE，不与上述连续数字混用。步宽、差分及历史近似误差可能使更高阶不稳；NFE 不含各次调用成本、缓存/数值处理或整链延迟，不由小图分数签任意现成 checkpoint。

### [IP-Adapter SD1.5 初版制品](https://github.com/tencent-ailab/IP-Adapter/tree/3006c4194777dd1a9476d473a5933ba455360c9b)

08-16 作者 GitHub push、确版 loader 与 HF 权重指针共同支持本窗制品，不重计 08-15 论文。loader 将图像投影和 adapter attention 分开装载，须配同系列底模、图像编码器和对应处理器；单个权重文件不是完整可执行 bundle。确版仅支持所列 SD1.5 路径的静态证据；08-29 训练代码和后续 SDXL 不倒填。没有运行加载或复现实验，不宣称运行兼容、清权或质量保证。相关工件身份仍由 Ch59 的冻结组合及独立兼容回归原则负责，不加书。

### [Inference Delivery Networks v4](https://arxiv.org/pdf/2105.02510v4#page=17)

Replace #299。[v3](https://arxiv.org/pdf/2105.02510v3) 已有面向精度、通信代价和资源约束的 INFIDA 分配机制和相关模拟。v4 App. B/Theorem B.1 用 similarity caching 的特例给式 (14) 的时均分配收益最大化补困难性依据。只收该问题定义下离线精确优化的复杂度边界；不是对具体在线策略、每次请求调度或模型规模的运行时间下界，也不把已有模拟当复现实验。Ch56 不改路由、放置、扩缩分责。

### [SuS-X v4](https://arxiv.org/html/2211.16198v4#A14)

Replace #337。[v3](https://arxiv.org/pdf/2211.16198v3) 已有 name-only 支持集和免目标数据微调的 SuS/TIP-X。v4 App. N/Table 21 固定 SuS-X-SD 路线，另比较 Kandinsky 2.1、OpenJourney-4、Protogen-2.2，四集取平均：相较 SD1.4，Kandinsky 的 OxfordPets 小升而 EuroSAT、DTD 下降。保同一消费路线的生成器敏感性，不重报原方法，不从四集均值选择通用生成器；生成/编码、支持库搜索和实际消费均有成本，不是免计算、等预算或部署证明。

另一个新增对照是 [App. O/Table 22](https://arxiv.org/pdf/2211.16198v4#page=27)：EuroSAT 列为免目标微调 SuS-X 44.23、全量微调 CLIP 55.37、SuS-X-F 59.22。采用合成支持与是否微调是两个选择；不把两张表混为同一控制或等预算。额外微调亦计费，不推通用配方。

### [FLD v1](https://arxiv.org/pdf/2308.07336v1)

New #11。v1 §§3/5/6 从一组形式推导规则组合生成证明及自然语句，改进任意规则子集不易覆盖多步组合的问题。Table 3 的同族全量训练在 FLD 与更难 FLD⋆ 上的证明准确率 66.4/37.7；Table 4 固定深度人口比较跨语料，critical-only 组无法方便组成多步，是单列例外。Table 5 的 EntailmentBank Task 1，FLD.D5 39.2±1.2 与 RuleTaker.D5 39.4±0.9 相近，不把合成证明收益写成自然解释全面改善。规则/模板、合成、额外训练、评估归约均计费；只采可控监督加真实迁移对照，不采后版语料数据倒填。

### [DreamWalker v1](https://arxiv.org/pdf/2308.07498v1)

New #72，v1 §§3、4.4–4.7/Table 2/Figs. 4–5。路线在抽象环境图上先展开部分候选，再将所选下一步交回连续仿真。真值视图或距离替换只是 privileged 上界，不是在线可用输入；记忆复制/贪心对照与搜索增加的运行开销须分开看，展开更远时预测视图偏差累积，不能只加深来换收益。保局部图规划与观测回读的接口，训练中额外真值轨迹、视图预测和搜索均付费；不由 VLN-CE 成功率推实际地面或控制安全。

### [Multimodal Dataset Distillation v1](https://arxiv.org/html/2308.07545v1)

New #92，v1 §§3–4/Tables 1–4。匹配在完整图文数据上得到的参数轨迹以优化小套合成图像和文本表示，配对和批内对比仍是消费条件。Flickr30K 固定 100 对，Table 4 图到文 R@1 联合 9.9、图侧单蒸馏 3.5、文本侧 1.3；Table 1 的标准差来自同一蒸馏集上的五次下游初始化，不是五次独立蒸馏。Table 3 的整集训练仍更强；更换 encoder 的附录切片也不一致。全量教师轨迹与二阶蒸馏、储存以及重训均计费，小训练集不等少训练成本，不从邻近句可视化推合成语言真值。

### [Prompt Switch v1](https://arxiv.org/pdf/2308.07648v1)

New #135，v1 §§3–4/Tables 1–3。相邻 ViT 层让额外 prompt 在不同帧间交换，caption 目标只在训练帮助保留视频语义；在线不用为每条文本重算视频 encoder。MSR-VTT 1K-A 的逐项对照 baseline 43.1→只加 Switch 44.8 R@1，后续聚合与 caption 是另外两步。Table 3 中同套视频特征也能换在线交互，部分反向检索更好却更贵；表内时延是融合工况，不是带索引、传输、重排的服务 SLO。只采训练语义迁入可复用表示的取舍，不从单一主榜否定在线交互。

### [EQ-Net v1](https://arxiv.org/pdf/2308.07650v1)

New #136，v1 §§3–4/Tables 1–3/Fig. 4。沿用一次训练多子网思想，把弹性轴从位宽扩到对称性及权重粒度；分支损失缓和共享权重的冲突，另用精度预测器筛选压缩预算内配置。轻量 MobileNetV2/EfficientNetB0 的搜索空间明确排除 2 bit，不能从 ResNet 的位宽表外推；CIFAR ResNet20 分支的正则消融也不替 ImageNet 端到端。预测排序有误差，各点的训练/搜索/硬件内核、激活格式、回归均付费，压缩比不是实机吞吐，不改 Ch49 的上机判据。

### [Link-Context Learning v1](https://arxiv.org/pdf/2308.07891v1)

New #235，v1 §§3–4/Tables 1–2/Fig. 8。先用专门构造的支持/查询 episodes 微调 Shikra；测试改用局部新命名的图像组检验当次映射，故测试不更新不等整个系统没训练。ISEKAI-pair 的混合训练路线从 8-shot 0.40 降到 16-shot 0.35，另一路不同采样更稳；ImageNet-100 的未见类别只相对任务微调集合，不能保证底座未见。标签扰动是输入依赖诊断，不证明模型学到了真实因果。另计构造、配对、微调和少样本输入费用，不把合成新类别排名外推到任意开放识别。

### [CMOTA v1](https://arxiv.org/html/2308.07575v1)

New #105，v1 §§3.1–3.2 / Tables 2–3。只从最后一层接续叙事记忆，以少层间依赖保跨句身份信号；Pororo-SV 上无记忆、加顶层记忆的 FID 是 63.88/59.05，全层连接另在 Table 3 报 61.23，参数量也不同。表 2 之后再叠加注意力加权、双向训练与 caption 扩增；不能把整套增益归到连接层数。正文称加权后 FID 微退，而 Table 2 对加顶层记忆一行显示继续下降，未用这句判定加权的单项收益。只采用直接连接对照；参数数目不等时延，短视频/故事数据不是无限历史状态支持。

### [UniTR v1](https://arxiv.org/html/2308.07732v1)

New #165，v1 交替用 camera 2D 投影和 LiDAR 3D 邻域给 DSVT 模块分组。nuScenes val Table 3 从同一骨干的 LiDAR-only 分支出发，单投影、双投影、再加 BEV unifier 分行，不把最终输出合并到任一投影或权重复用。附录明确 Table 4 的时延排除传感器 tokenizer 与 partition；检测指标不是校准精度、控制闭环或行车安全。保表示阶段的坐标与消费边界，投影、对齐、分区、融合和完整部署成本均要付。

### [Code-based Math Verification v1](https://arxiv.org/html/2308.07921v1)

New #244，仅核封闭数学任务。Table 1 同一 GPT4-Code 在 MATH 的基础、加内部验证、再加 16 路投票报告 69.69/73.54/84.32；53.90 是另一个基线。Table 5 定义验证混淆格，其实测来自 §4.4/Fig. 6 的五条采样路径，不是主表的 16 路投票。多路增加采样和实际计算，不与单路当等费用；自产验证状态会错，不能视为独立验证器或可泛化的工具控制策略。无工具执行、实现或攻击复现。

### [DiffGuard v1](https://arxiv.org/html/2308.07687v1)

New #150，仅采用防御侧测量。v1 §§4–5/Tables 1–2/Fig. 7 的本地结论：同一图像分类/OOD 设定中，条件参照供检测器比较，预测类别错误也会改变所比参照，不等持有独立标注；生成步数增加并不单调改善 OOD AUROC。AUROC 与固定召回下误报分报，离线人口不替生产基率。每幅图的额外生成有实测吞吐代价，不采用论文阈值、不发开放输入保障，不取任何攻防复现内容。

### [DiffV2S v1](https://arxiv.org/html/2308.07787v1)

New #192，只采评价边界。v1 §4.3/§5.3 Table 4 分无额外条件、真值音频参照、视觉替代三条：LRS3 真值参照 WER 38.4%，视觉替代 39.2%，与 §5.3 称有更优 WER 的文字不符；视觉替代略优一项同步 proxy，并未替代全指标。推理不供音频不等训练没有音频监督，内容误差、同步、相似度和人的接受都不能互证。未听取样本或验证真声身份，无授权、无复现或可用性结论。

### [Robustness Over Time: Understanding Adversarial Examples’ Effectiveness on Longitudinal Versions of Large Language Models v1](https://arxiv.org/html/2308.07847v1)

原榜 New #218。只核 v1 §4.3 的评价定义、§5.2.1/Figs. 6、8 的任务汇总和 §7 的范围。两代 GPT-3.5 API 快照 v0301/v0613 的干净分类准确率（CTS）、受扰分类准确率（RTS）与相对降幅（PDR，以 CTS 为基准）应分报；干净基线变化时，相对降幅不能代替绝对 RTS。少样本对照中，Fig. 6 的 MNLI 两项准确率均下降；Fig. 8 的另一组受扰准确率对照中，QNLI 改善而 RTE 反退。只据此保留同任务切片的升级回归，不把两张图合并为一组同条件对照，也不把两个 API 快照归因为某一模型内部变化。分项输入与标签准备、两代 API 调用、评分和复验都要计费；不从有限分类数据推线上防御效果或发布安全。不读或采用攻击机制、步骤、示例、实现和复现。Ch66 已区分评估身份、同题分项和调用变异，本项仅报告。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 所列机构的当窗历史目录、独立 CV/CL/LG/AI 的 Wed 原页及未见的 llama.cpp 当窗确版发布绑定；取得同期可定日正文、可枚举原页或发行事件与 SHA 的对应关系才定点重开。混元持续暂停。保留项不用于正面证据、不进入 Books、不支持无遗漏断言。

## 6. 复核

复核者：Archimedes（原 23 项、来源与排除）；本会话协调者（#218 非作者）；Hegel（Ch56 独立写后）

结论：通过

原 23 项核过日期、确版及 Books 处置，复点 11 个具名 Replacement 排除及 New、Cross、分类、机构的代表项，验证 CS 249/41/201、stat.ML 9 条、cs.DC 6 条。SuS-X、Code Math、IP 归源更正已落盘。新增 [#218](../_sources/daily-20230817/DISCOVERY.md#new-218-跨快照防御测量)复算同 DOI 登记上界与原榜归窗，核 [v1 PDF §§4.3、5.2.1](https://arxiv.org/pdf/2308.07847v1#page=8) 的 PDR 基于 CTS、Fig. 6 的 MNLI 双降和 Fig. 8 的两任务反向；只留防御评估，不采用可操作方法或改 Ch66。Ch56 实际段落保留截止、弱合批与模拟容量的限制。§5 缺件不作正面依据；V3 格式另验。
