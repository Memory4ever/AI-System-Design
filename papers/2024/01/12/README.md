# Daily Research — 2024-01-12

**规范：** V3
**窗口：** 2024-01-11 ～ 2024-01-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T20:34:00+08:00

## 1. 结论

正式表共 29 个唯一家族，其中 3 项是既有家族的当窗重要修订，不重复评分。首批 13 项和续批的 3 项修订、5 项工程事件均已通过独立证据复核；Attendre 已整合进 Ch22，实际写后也已通过。后 7 New + 1 Cross 已独立准入，作者确版证据与 Books 判断已落，待独立核验。续批主要区分公开制品和论文时点、模型加载状态和当前可接流量，以及分层胜率、代理指标与真实部署收益。

## 2. 来源覆盖

时间边界：北京时间 2024-01-11 自然日，UTC `[2024-01-10T16:00Z, 2024-01-11T16:00Z)`。原件、查询、旧稿与停点见 [DISCOVERY](../_sources/daily-20240112/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)筛 01-08–12 相邻条目；[GPT Store](https://openai.com/index/introducing-the-gpt-store/)、[Team](https://openai.com/index/introducing-chatgpt-team/)是分发/工作区公告，不是所查模型或系统报告；[同期确认](https://twitter.com/sama/status/1745135061731803571)是北京时间 01-11，不拿 RSS 模板小时定实际上线。 | 已检查 | 无可见技术入选。 |
| SRC-ANTHROPIC | [01-17 旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)可见标题从 12-19 向旧，现站日期补检只见[已知 01-14 公告](https://www.anthropic.com/news/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training)在窗外。 | 受阻 | 旧列表不含后来确知的 Jan14 原件，不能当完整 01-11 学术目录；恢复见 §5。 |
| SRC-GOOGLE-AI | [Google Research 一月月档](https://research.google/blog/2024/01/)核 01-08→11→12；01-11 自纠错为旧稿回顾，[数据原件](https://github.com/WHGTyen/BIG-Bench-Mistake/commit/90084fd567ae952cd021e465b78f0f368442230d)已于 2023-11-16 公开。DeepMind News p9→10 检到一月 01-02、04、17 条目。另查 [Publications p7](https://deepmind.google/research/publications/page/7/)的 01-11 署期条目 [Cognitive Maps](https://deepmind.google/research/publications/63907/)：有摘要，唯一全文链接为[未版本化 arXiv PDF](https://arxiv.org/pdf/2401.05946.pdf)，现件首屏 01-12；[v1](https://arxiv.org/abs/2401.05946v1) 的 01-11 14:30:30Z 是提交，实际在 [01-12 原榜](https://web.archive.org/web/20240112051113id_/https://arxiv.org/list/cs/new) #248。 | 受阻 | 仅具名 Cognitive Maps 的当窗公开正文未证，其余上述切片已查。确版已在 [01-13 §3/4](../13/README.md#tdb从离散预测状态到外部规划)验收，不回填、不重复计；重开条件见 §5。 |
| SRC-META-AI | [FAIR Publications p20](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=20)主列表 Jan18→09→06；[工程博客 01-11](https://engineering.fb.com/2024/01/11/ml-applications/meta-advancing-genai/)是访谈、既有项目回顾。 | 已检查 | 无可见技术入选。 |
| SRC-QWEN | 官方 Blog RSS 及 Qwen/Qwen-VL/Qwen-Audio 主支日期查询至末项；Qwen 唯一 [兼容提交](https://github.com/QwenLM/Qwen/commit/ab109ced9fe05781f5bbd2c3b41500bc58c17eba)改采样与上下文语义。 | 已检查 | 技术实现事件已投影，不是模型公布；不证明服务部署。 |
| SRC-DEEPSEEK | [官方 DeepSeekMoE 公告](https://x.com/deepseek_ai/status/1745304852211839163)、官仓和两模型卡确认 01-11 可见制品；精确论文是 01-12 公告。 | 已检查 | 16B 公开制品已投影，论文不重归。 |
| SRC-MOONSHOT | Kimi Blog/变更档最早可见 05/04 月，[团队回顾](https://platform.kimi.com/blog/posts/kimi-latest)明确公测 01-31；临近 01-18 官网快照仅站壳。 | 受阻 | 缺 01-11 同期旧技术索引/原稿，不作零命中。 |
| SRC-TENCENT-HUNYUAN | 用户明确维持暂停；没有访问或恢复来源。 | 受阻 | 授权未恢复；不等本窗检查或零命中。 |
| SRC-ZAI | Research/Release notes 当前页及临近 01-19 旧站；现站缺当月 Research 日期切片，旧站仅壳，ChatGLM3 #727 窗内只修示例字段。 | 受阻 | 需要 01-11 官方 Research 发布档或可定日的原件。 |
| SRC-BYTEDANCE-SEED | Research/public papers 目录、可见官仓和[方舟后续发布档](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)；旧名称云雀的 01-11 档未恢复，未扫 AI for Science。 | 受阻 | 需同期旧技术公告或可定日原始版本；不是不适用。 |
| SRC-BAIDU-ERNIE | ERNIE 博客临界日期未返回有效 2024 页；ERNIE 官仓同窗空；[千帆一月档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88)的评估/优化控制面已投影，不推后台机制。 | 受阻 | 仅旧 ERNIE 博客切片待有效历史记录。 |
| SRC-XIAOMI-MIMO | 官方项目与官仓创建时刻，目标 MiMo 项目明显晚于窗口。 | 不适用 | 不泛指小米 2024 所有产品。 |
| SRC-MINIMAX | 中英文 Blog/Agent 技术入口、临近 01-12 官网快照只有壳；[厂商回顾](https://www.minimax.cn/news/%E9%80%9A%E7%94%A8%E5%A4%A7%E6%A8%A1%E5%9E%8Babab65%E7%B3%BB%E5%88%97)给月份，[同期公告](https://www.mingshivc.com/index/article?id=358)明称 abab6 01-16 全量，不把客户内测当 01-11 公开。 | 受阻 | 旧研究可见范围需同期技术索引或原发布。 |
| SRC-ARXIV | [01-11 原榜](https://web.archive.org/web/20240111050325id_/https://arxiv.org/list/cs/new) 三栏均为 01-11，205 New / 28 Cross / 190 Replace，423 唯一，按注册分类及主题过滤至末项。续批定读 7 New、1 Cross 和五个具名 Replace，后者三入两排。 | 已检查 | 栏目总数不是逐篇全文审计数；Cross 归窗不代查整个 eess.AS。排除对照和实际检索深度见 [DISCOVERY](../_sources/daily-20240112/DISCOVERY.md)。 |
| SRC-LLAMA-CPP | [窗口主线](https://api.github.com/repos/ggml-org/llama.cpp/commits?sha=master&per_page=50&since=2024-01-10T16:00:00Z&until=2024-01-11T15:59:59Z)一页 12 条；由 `/health` 公开改动实际触发，核独立的 ggml API 与窗前 CUDA 同稿移植。 | 已检查 | `/health` 与 ggml #693 已分别投影；#679 不重复计。 |

实际触发、具名排除和外部恢复点见同日 _sources；不扫描每周组、不用 Catchup。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Benchmark Predictability](https://arxiv.org/html/2401.04757v1) | 2024-01-11 | 从小算力回测汇总外推与单任务误差，区分可预测粒度；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7 分层与留出](../../../../books/part-01-worldview/07-scaling-law.md#loss-曲线不能直接推出具体能力) |
| [Translate-Distill](https://arxiv.org/html/2401.04810v1) | 2024-01-11 | 将译文用于候选生产、教师评分或学生训练的不同阶段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定的检索配方与反侧 |
| [MoSECroT](https://arxiv.org/html/2401.04821v1) | 2024-01-11 | 在语言缺少预训练支持时用相对锚点接替输入 embedding；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限分类验证，未改模型可迁移结论 |
| [Adapting Retrieval Benchmarks](https://arxiv.org/html/2401.04842v1) | 2024-01-11 | 给答案与检索文本一个共用的参考相似度读数，暴露代理权限；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 reference](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#reference-的来源与支持关系必须先被审查) |
| [Attendre](https://arxiv.org/html/2401.04881v1) | 2024-01-11 | 保留早到 query，延期读入按任务授权的后文输入；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 新增衔接](../../../../books/part-02-model/22-long-context.md#L360)，[独立写后通过](../_sources/daily-20240112/INDEPENDENT_EVIDENCE_FIRST.md#attendre-实际写后) |
| [MUCA](https://arxiv.org/html/2401.04883v1) | 2024-01-11 | 分离群聊发言时机、受众与内容并比较配置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控群聊实例，不承诺真实群体治理 |
| [Reasoning Step Length](https://arxiv.org/html/2401.04925v1) | 2024-01-11 | 用压缩、扩写与错示例区分示范样式的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：长度与重写没有被严格拆开 |
| [HaltingVT](https://arxiv.org/html/2401.04975v1) | 2024-01-11 | 以浅层观察和逐层停止控制视频识别 token；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测识别算量，不是净时延 |
| [SimpleFSL](https://arxiv.org/html/2401.05010v1) | 2024-01-11 | 用直接加法对照复杂融合，反证层必然越复杂越好；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有前置适配与有限任务 |
| [OTAS](https://arxiv.org/html/2401.05031v1) | 2024-01-11 | 让期限批处理消费可变图像 token 工作量和正确性效用；3 + 2 + 2 = 7 | 深入完成 | 仅报告：ViT 反侧不可直接迁至 decoder |
| [Self-Talk for Task Dialogue](https://arxiv.org/html/2401.05033v1) | 2024-01-11 | 双角色自对话制备训练集，比较过滤强度的反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：筛选配方与评测人口受限 |
| [AutoAct](https://arxiv.org/html/2401.05268v1) | 2024-01-11 | 在限定问答中比较已授权工具轨迹滤选和角色分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评测有择优 oracle，不证明线上能力或权限 |
| [Theory of Mind: an Illusion?](https://arxiv.org/html/2401.05302v1) | 2024-01-11 | 用原题、无关文本、矛盾信念和重复采样分解稳健性；3 + 2 + 2 = 7 | 深入完成 | 仅报告：实验反证不授认知或人机控制结论 |
| [LaMP v3](https://arxiv.org/html/2304.11406v3) | 2024-01-11 | 重要修订：换 LaMP-2 任务并新增 FiD 对照；不重复评分 | 深入完成 | 仅报告：版本与预算改变，不能当旧榜的增量 |
| [KwaiAgents v3](https://arxiv.org/html/2312.04889v3) | 2024-01-11 | 重要修订：重算 KAgentBench 表及正文对比分母；不重复评分 | 深入完成 | 仅报告：纠正历史读数，不增执行机制 |
| [ChartAssistant v2](https://arxiv.org/html/2401.02384v2) | 2024-01-11 | 重要修订：评测主表与消融分项改数；不重复评分 | 深入完成 | 仅报告：限 v2 更正，不新增架构 |
| [DeepSeekMoE 16B 制品](https://github.com/deepseek-ai/DeepSeek-MoE) | 2024-01-11 | 公开 Base/Chat 配置，实证常开共享与稀疏路由分工；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21 粒度与共享边界](../../../../books/part-02-model/21-moe.md#扩大容量时先决定稀疏单位与共享边界) |
| [千帆 01-11 控制面](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88) | 2024-01-11 | 把评估方式与优化任务暴露为独立控制面操作；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可见接口，不证后端算法 |
| [Qwen 兼容服务差分](https://github.com/QwenLM/Qwen/commit/ab109ced9fe05781f5bbd2c3b41500bc58c17eba) | 2024-01-11 | 静态纠错：API 采样字段与续写 system 的实际传递；2 + 2 + 2 = 6 | 深入完成 | 仅报告：旧服务的路径与参数优先级纠错 |
| [llama.cpp #4860](https://github.com/ggml-org/llama.cpp/pull/4860) | 2024-01-11 | listener 可先于模型加载，显式区分加载状态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-KSERVE` [Ch61 Readiness 不是进程存活](../../../../books/part-06-ai-infrastructure/61-kserve.md#readiness-不是进程存活) |
| [ggml #693](https://github.com/ggml-org/ggml/pull/693) | 2024-01-11 | 公开 copy/cont in-place 入口移除，需按 alias 与梯度语义迁移；2 + 2 + 2 = 6 | 深入完成 | 仅报告：精确版本的公开 API 修订 |
| [DiffSHEG](https://arxiv.org/html/2401.04747v1) | 2024-01-11 | 分离表情对动作的条件方向与长序列拼接；2 + 1 + 2 = 5 | 标准完成 | 仅报告：音频条件的虚拟动作生成，不外推实时闭环 |
| [ANGO](https://arxiv.org/html/2401.04898v1) | 2024-01-11 | 用可重叠知识点和真人考试统计分层看答题表现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：中文选择题人口限定，不改 Ch66 分层读法 |
| [xIoD](https://arxiv.org/html/2401.05072v1) | 2024-01-11 | 从草稿定位难词，验证语境解释而非简单选译文；2 + 1 + 2 = 5 | 标准完成 | 仅报告：挑战集、质量代理和额外开销限制 |
| [Divide and Conquer](https://arxiv.org/html/2401.05190v1) | 2024-01-11 | 用多样本答案一致度分流并缩小候选集；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20 先导采样及校准边界](../../../../books/part-02-model/20-sampling.md#L298)，本实例保留在报告 |
| [PIXART-δ](https://arxiv.org/html/2401.05252v1) | 2024-01-11 | 扩散 Transformer 的可控分支与少步配置组合，不重收旧 LCM；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同等控制质量与端到端成本未核 |
| [Strange Dataset](https://arxiv.org/html/2401.05300v1) | 2024-01-11 | 以成对语言差异和多种读数拆解自指对评测的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型、读数与 prompt 依赖，不作认知断言 |
| [Print Debugging](https://arxiv.org/html/2401.05319v1) | 2024-01-11 | 在公开良性算法题上分开执行反馈与事后解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告：聚合对照，不引入执行流程或扩大能力结论 |
| [ANIM-400K](https://arxiv.org/html/2401.05314v1) | 2024-01-11 | 通过同一视频时钟配合两路 ASR 建立对齐片段，列明评价规格；2 + 1 + 2 = 5 | 标准完成 | 仅报告：时序对齐不代表语义、权利或质量验收 |

## 4. 证据与知识整合

### [Benchmark Predictability](https://arxiv.org/html/2401.04757v1)

N13，§§2–4、Figs. 2/3、App. C/D。用 Chinchilla 方程为异质模型估计**等效算力/可约 loss**，再从低尺度逐步留出右端高尺度回测，最多留出 70%，单任务至少 10 个点。BBH 的 10×外推约 6 个百分点 MAE，对 BIG-Bench 单任务约 18；但各为独立样本集合：单任务 11 架构/36 尺度，BBH 汇总 18/44，不能把分差唯一归因平均消噪。MMLU 的较大误差与低起步区有关；即使限制高起步，10×约 17 pp，非通用校准。原报告者训练数据、prompt 和算法不同，估算不是实测算力；小模型试训、评测和回测均计费。Ch7 「Loss 曲线不能直接推出具体能力」已分解通用 loss 与固定任务的估计、要求分别留出大尺度和真实任务、检查同一 compute 上目标与参照的独立误差；这组异质汇总/单项误差不新增可作为因果的估计规则，留报告。

### [Translate-Distill](https://arxiv.org/html/2401.04810v1)

N24，§3/Fig. 1、Tables 3–5。教师先选可能相关 passages，再由交叉编码器给软排序；选择器、评分器和学生所见译文可不同，学生在英文 query 与目标语原文上训练。Table 3 固定 ColBERTv2 候选生成及 Mono-mT5XXL 教师，E/E 与 E/L 的 309 topic 微平均 nDCG@20 为 .469/.453；不能从聚合分推出每个语言的优势。Table 5 无在线翻译下，在线 rerank 先用 PSQ，学生自行检索，并非同候选池；波斯语同 Mono-mT5XXL 的 .501/.469 反侧排除普遍替代。离线翻译、两阶段评分、训练和建库都计费，教师相关性不是金标。Ch76 分责已能容纳，本篇具体语种与学生配方仅报告。

### [MoSECroT](https://arxiv.org/html/2401.04821v1)

N27，§§4–6、Tables 1/2/4。用平行词锚的相对距离重构目标语到英语 BERT 输入空间，依赖现成目标语静态词向量及翻译锚；不是从零获得目标语语义。Taxi1500 Sakha macro F1：softmax top50 .19、LS .12、mBERT .07，但直接 LR .48；同表五 seed，且 mBERT 并非同信息支持。Amazon 德语总锚 500/.39、3000/.19、6731/.44，锚数不是单调保证。锚翻译、词空间映射及源任务微调仍要付费，词表缺失/语义差时保强基线；不把有限分类迁移写成 Ch12 的通用换词表能力。

### [Adapting Retrieval Benchmarks](https://arxiv.org/html/2401.04842v1)

N33，§§3–6/Figs. 2–5。TREC DL19/20 有标注时用最高等级 qrel 作为参考，取首个非同一 passage 比较，避免检索命中同一文本自动获得相似度 1；生成没有 nDCG@10，不能把散点同轴当同指标。无标注时用 12 种检索器头部段作代理；DistilBERT 条件下排序可对选定检索器稳定，但有标注图里的领跑模型跨年变化，嵌入器、检索偏差及相似的错误答案不被消除。召回、参考制备、嵌入和人工支持审查均计入。Ch66 `Reference 的来源与支持关系必须先被审查` 已分参考来源、语义支撑与独立判定；有限相似度方案留报告，不作答案正确签字。

### [Attendre](https://arxiv.org/html/2401.04881v1)

N52，§§3.1–3.3、§4/Table 3/5。当前 chunk 先将 Q 和 KV 各写入，FIFO 淘汰的是早到 Q，拿它去读当时已到达且按任务可见的 KV；LRA/LFA 另决定保哪些 KV。每层 Q 缓冲 N 位置，多层累计延迟，prefix/encoder 要 flush 或 drain；flush 增峰值，固定 Q/KV 池也不免 top-k 和状态写入。原文 1,000 条 TriviaQA、问题置在文档前，零微调两预训练模型；PaLM 2-S、chunk 128、top128、KV2048 下 LRAmax Q0 51.62、Q1024 69.38 EM，不是等总驻留。FLAN-T5 XXL Table 5 另有 8192 encoder-output memory；同 KV2048/Q1024 的 AS 56.62、LRAsum 58.39，改策略净效较小。不是流式 causal decode 提前读未来 token，也不是长窗口普遍收益。

**Books 已整合。** [Ch22 新增衔接](../../../../books/part-02-model/22-long-context.md#L360)位于原双可见性段之后、`Context Anchor` 之前：前者是事后 query 查旧 K/V，新增段区分早到 Q 等待合法后文，只读已到达且仍保留的 K/V；保留双池、逐层等待、flush 代价和立即局部回答／等全输入再编码的回退，不改写因果输出，不搬实验数值。[独立实际写后](../_sources/daily-20240112/INDEPENDENT_EVIDENCE_FIRST.md#attendre-实际写后)通过，位置已释放。

### [MUCA](https://arxiv.org/html/2401.04883v1)

N53，§§3–4、Table 1。用主题生产器、对话分析器和仲裁器分别决定说什么、何时、对谁；实际研究只有两个四人组（交替用 basic/advanced）、一个八人组和两个主题，模拟不是人试的样本。Table 1 课程主题小组 basic→advanced 平均反馈 4.375→7.25，而 efficiency 两者同为 3；单次小组观察不拆三项模块因果。对话分析、多轮调用与介入打扰都计入；保静默及明确用户发起的回复，不能把群聊模拟外推到真实团体治理。

### [Reasoning Step Length](https://arxiv.org/html/2401.04925v1)

N69，§§3–4、Fig. 5/Table 5。扩写/压缩的是 few-shot 示范步骤而不是目标答案 token 数；压缩后部分表现趋近零样本，但没有等 token、措辞和信息保持的联合控制。Table 5 GSM8K Auto-CoT 65.8、扩步骤 78.8、同时改问句 75.2；§4.3 中示范放错一步在所测算术影响较小、逻辑 Coin 可能破坏链条。示范制作与额外上下文均收费；不据此调全局长度或认证中间过程真实。仅报告。

### [HaltingVT](https://arxiv.org/html/2401.04975v1)

N91，§3、§4/Table 1。联合时空 ViT 用浅层 glimpser 筛早期空间 token，再在层间按数据停止，运动辅助约束选择；算法不等硬件能高效执行动态形状。Mini-Kinetics 无两分支 71.5 Top-1/31.8 GFLOPs 每视频，glimpser R=.3 但无 motion 71.0/14.9，加 motion 71.6/14.1。ActivityNet 用 mAP，不能拼成同指标；checkpoints 间输入帧与测试开销也需引用各自口径。未见匹配的真实时延/显存曲线，保原完整 token 基线。仅报告视觉识别的算量与精度反侧。

### [SimpleFSL](https://arxiv.org/html/2401.05010v1)

N103，§4.2–4.4、§5.3.4/Table 6。文本 prompt/预训练编码、适配和图像特征空间仍付费，随后才比较 Add/Concat/Attention；不是两路原始向量天然同坐标。在 5-way miniImageNet 1-shot，Add 75.27、Attention 75.28、Concat 74.42，5-shot Add 83.89、Attention 83.75；CIFAR 5-shot Add 与 Attention 都是 89.07。该消融没证明数值接近等于统计等价或全链速度；仅保留“匹配任务先测简单基线”，不推全模态融合应选加法。

### [OTAS](https://arxiv.org/html/2401.05031v1)

N110，§§III–V、Tables I/II、Figs. 8/9/13。RTX 4080 / i9-12900K，ImageNet-21K 预训练 ViT-Base 做 CIFAR10/100、EuroSAT 图像分类；任务 prompt 是可训练视觉 token，减的是合并视觉 token，不是 LLM prompt 截短、连续 KV 或 token-output SLO。按到达与期限/效用分批，用 profile 预估准确性和运行；效用只奖励**正确且按时**的请求，另列错答、超时及驱逐。合成 30 分钟 Poisson 与 Azure Functions 到达轨迹重聚合是两种负载，不是原生产应用内容；分别 85.54% 与 75.58% 成功请求，突发会增加拒绝。PetS 固定 token、INFaaS 切模型的反侧含不同端到端开销；形状 profile、提示训练、批控制与成本分摊不可忽略。Ch56 已分有效进度、deadline 与全人口，本研究的视觉质量控制只有类比价值，不改 decoder 调度。

### [Self-Talk for Task Dialogue](https://arxiv.org/html/2401.05033v1)

N111，§§3–4/Table 1。模拟客户与服务端对话，经子目标等规则过滤再训；无过滤相对目标深度 .38、结束率 .29，按子目标保留最优 5% 为 .43/.36，收至 1% 回到 .39/.29，多样性与任务完成也不同方向。另 9 名评审评分 100 份对话（每种 20、每条两评，κ≈.52），不是与真实客户在线交互。所有模拟轮次、丢弃样本、训练和人审都付费。Ch66 区分像真人和结果相符的验收责任，此处只保留过滤过强反侧。

### [AutoAct](https://arxiv.org/html/2401.05268v1)

N187，§§2–5/Tables 2–3。仅限 HotpotQA、ScienceQA 普通授权问答；把有答案校验的训练轨迹筛选与分工学习分开。13B HotpotQA AutoAct 40.49 对 FireAct 36.94，7B 29.18 对 30.44 反向；70B 同表消融去多角色为 48.47→42.81，不能把总体增益全归因工具或分工。§3 等 200 训练轨迹不是等模型/生成/筛选开销；除 Reflexion 的内置标签协议外，作者对其余方法各测两次再按真值择正确，有 oracle，不是上线 Pass@1。不能移用到攻击、无权限或高影响执行；不复制工具流程。仅报告局部证据。

### [Theory of Mind: an Illusion?](https://arxiv.org/html/2401.05302v1)

N195，§§4–6、Figs. 7/9、App. B。五个构造领域按行为类别分二元识别和解释 MCQ，正式真人组 100 人、每域 20，25 人 pilot 另计；模型与真人的一次答题相近不是相同推理。无关上下文使 GPT-4 四类均有退步，矛盾信念干预在 20 情境中仅一例有正确响应；重复测试另用 τ=2、同题十次，不能混作默认解码表现。各扰动、重采样和人评都要付费，统计/人口不能推广其他模型、感知或真实心智，也不授权取消人类控制。Ch66 既有变体稳定性与人评合同足以容纳，一组人机交互探针留报告。

### [LaMP v3](https://arxiv.org/html/2304.11406v3)

R281，重要修订，不重复评分。比对 [v2 §§3–4](https://arxiv.org/html/2304.11406v2#S3) 与 v3 §§2–4、Tables 1/2：LaMP-2 从新闻分类换电影标签，保用户隔离 U 与按时间切分 T。v3 用 Flan-T5-base，对比拼入 profile 的 IPA 与逐条编码、decoder 读取多文档的 FiD；后者用 `k=16`，不与前者做等上下文／算费解释。电影标签 U 的 FiD/IPA Accuracy .642/.556，但 U 学术标题 ROUGE-1 .431/.450，T 引用识别 Accuracy .698/.714，反侧保留。部署前仍须计画像检索、额外编码、模型适配及独立用户/时间留出，不能从用到历史推权限。Ch77 已分画像的来源身份与时间可见性，Ch76 的读取/生成预算可承载；任务换版和历史读数只留报告。

### [KwaiAgents v3](https://arxiv.org/html/2312.04889v3)

R368，重要修订，不重复评分。精准比较 [v2 Table 3](https://arxiv.org/html/2312.04889v2#S4.T3) 与 v3 §4/Table 3：GPT-3.5 overall 21.72→25.63，Qwen-MAT 34.20→39.85，Baichuan2-MAT 38.49→45.34；Planning 与 Tool-use/Reflection 不是同列，后两列有变化。v3 正文 14.22/19.71 是两模型对 GPT-3.5 的差；对各自新版基座 21.17/14.89 则为 18.68/30.45，不能跟 v2 的各自基座差 15.84/25.95 直接纵比。Table 4 人工信息检索读数不随这张表继承改法，且 lite 同时改变记忆与工具集，不能归因单组件。没有版本作者说明可认证重算原因或线上结果；训练/工具调用预算也不能从表复原。仅报告受影响的聚合指标及比较分母，不改 Agent 控制或工具权限。

### [ChartAssistant v2](https://arxiv.org/html/2401.02384v2)

R400，重要修订，不重复评分。核 [v1](https://arxiv.org/html/2401.02384v1#S5.T4) 与 v2 §§5–6/Tables 4/7：相同 Ours-D 的 Pew Chart-to-Text BLEU 16.2→14.1、OpenCQA BLEU 17.2→14.9，Ours-S 的 ChartQA Human 58.2→60.0 属另一 backbone/设置。v2 仍用图表转表格预训对齐再做多任务指令，ChartQA 是 5% 数字容差的 relaxed correctness，不与 BLEU 或表格 RMS_F1 合成统一增益；Table 7 的消融随之变动。未见 v2 说明可把分差归因新算法或完整训练重跑，不能借后来 v3 的说明填旧版。仅报告本次指标修订；不将更正代替图表支持、精确数值或跨域验证。

### [DeepSeekMoE 16B 制品](https://github.com/deepseek-ai/DeepSeek-MoE)

北京时间 01-11 [官宣](https://x.com/deepseek_ai/status/1745304852211839163)，同日 [Base 卡配置](https://huggingface.co/deepseek-ai/deepseek-moe-16b-base/blob/d99310132b6997599a6f8111f23395642ae71469/config.json)与 [Chat 卡配置](https://huggingface.co/deepseek-ai/deepseek-moe-16b-chat/blob/d469c910a13eaa0ac823e5af6b1a3da480379230/config.json)各 28 层、首层 dense、MoE 层 64 个可路由专家、每 token 选 6 个，另有 2 个共享专家。共享执行并不由 top-k 决定；两卡同结构不等同能力/训练，亦无对照仅由发布可证明省算。仓库与模型配置只证公开制品，不能从制品证 145B 权重、无量化运行边界或服务吞吐；调度、驻留、路由通信、核与对应工作负载另验。arXiv v1 公告在次日，非当前论文证据。Ch21 现有总量/激活量、专家粒度和共享路径分账已覆盖，保留此历史配置不写书。

### [千帆 01-11 控制面](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88)

同日发布行分别写模型管理里的人工／自动评价，以及 Prompt 打分、评分总结、创建优化任务和读详情；精准、正则、相似是打分方法选项，不是三套模型算法。公开事实是调用面把评价口径和优化任务分开，未来做对照仍须冻结数据、评分条件，分别核测量误差、优化预算和人工回归。不从 endpoint 名称补后台调度或 evaluator 等价；字段 `int`→`string` 的变更不全见迁移契约，次日 `tool_choice` 和之后 SDK 均不归本窗。仅报告控制面事件，不把命名变化当成新的评价或调优理论。

### [Qwen 兼容服务差分](https://github.com/QwenLM/Qwen/commit/ab109ced9fe05781f5bbd2c3b41500bc58c17eba)

静态纠错，已深查精确 `openai_api.py` 的 request、生成调用、续写和 stream 分支。`top_k` 进入 `gen_kwargs`，但 `temperature < 0.01` 会将其覆写为 1；普通 chat、assistant 末消息续写、接受的流式 chat 才各按路径消费参数，不能由字段可解析承诺无条件生效。续写函数把本次解析的 `system` 送进文本序列化，不再在该分支写死默认文本；流式函数调用和自定 stop 有独立限制。路由和模型成本没有运行数据，不能称已验证兼容或披露训练能力。Ch20 参数顺序已有解释，本次是历史 API 的具体接线和覆盖规则，仅报告。

### [llama.cpp #4860](https://github.com/ggml-org/llama.cpp/pull/4860)

[合入提交](https://github.com/ggml-org/llama.cpp/commit/cd108e641dbdedd8c5641c4cec1762f751f38136)先启动 listener 线程再加载模型，读原 `server_state` 的 `/health` handler 分 `LOADING_MODEL` 503、`READY` 200、`ERROR` 500，初始化后置 ready；失败分支紧接返回，不能承诺加载失败时进程仍可稳定交付 500。无 slot 余量、权重身份或代表性 SLO 检查；探针负载与流量 gate 需独立验证，文档同步不等部署实测。Ch61 `Readiness 不是进程存活` 已将 listener、模型加载、warmup、真实数据路径和路由资格分开，不为旧实现重复写书。上游 #679 窗前已有同 CUDA 修复，本窗移植仅记去重。

### [ggml #693](https://github.com/ggml-org/ggml/pull/693)

API 正确性修订，深核上游和 [llama.cpp 窗内移植](https://github.com/ggml-org/llama.cpp/commit/f85a973aa139ae6f37e8b8e1966f1d278b5e0372)的声明与 `ggml.c`。两个公开 `_inplace` 符号移除；一般 `ggml_cpy` 保留目的张量视图语义，不是复制路径所有 alias 消失。`ggml_cont` 保留非 view 的 dup 结果；建图按输入/目的的 grad 条件处理，不再经旧 `inplace` 参数抑制。窗内两仓记录是同一工程事件；没有运行 tensor alias、梯度、成本或任意 ABI 回归，旧调用不能自动假定逐字节等效或无换代成本。只在报告记精确 API 迁移，不把删除符号写成通用内存优化。

### [DiffSHEG](https://arxiv.org/html/2401.04747v1)

N8，§§3.3/3.5、[Table 1](https://arxiv.org/html/2401.04747v1#S4.T1)。UniEG 让动作分支消费表情预测；FOPPAS 则固定上一片尾部作为下一片前缀，最后两次采样步只对重叠区线性混合，两者分别影响同片条件关系和跨片连续性。BEAT 同表完整模型对反向条件，整体动作（Holistic）FMD 为 324.67 对 357.56，表情（Expression）FED 为 331.72 对 369.72，两列均为低好。但手势多样性 .536 低于反向条件 .553，节拍对齐 .914 也低于去 detach 的 .917。表中的部分 BEAT 动作基线为作者另加表情分支，不能当原始基线头。生成依赖各片已可用的对应音频，不能用拼接消融证明整体交互延迟或真实控制；Ch24 不加这个特定合成配方。

### [ANGO](https://arxiv.org/html/2401.04898v1)

N57，§§2–5、Tables 2/3、Fig. 7。中文行政职业能力选择题可挂 1–6 个知识点；难度结合真实考试得分、单题及相关知识点的人类正确率，知识点命中人口不能当互斥题数。Table 2 实际列 1,768 题，总体 GPT-4 57.69%、人群 62.54%；Level 7（236 题）反为 34.32% 对 27.59%，Level 2 仅两题。Table 3 另列总体 Human Acc 60.5594 和多种命中指标，不拿该行替换 Table 2 的人群比较。难度本身消费所用人群统计，不独立认证通用难度或能力排名；Ch66 的分层与分母规则不需新增该题库。

### [xIoD](https://arxiv.org/html/2401.05072v1)

N123，§§3–4/6、Table 3。先拿草稿定位语境里的难译词，再生成解释并检查解释质量，最后按保留解释改译。I 让模型自判草稿错误，E 使用外部词级质量估计等信号，不是挑出最高分译文。EN→ZH 的 xIoD-E COMET 为 77.57；去草稿/去解释质量控制分别降 .63/1.03；ZH→EN 为 73.23，分别降 .55/.32，两个方向的相对影响次序不同；I/E 的消融不能混成一组。Challenge-MT 选难例，QE/COMET 不等人评或全人口；草稿、解释、检查和重译均付费。只保留这套限定配方，不用它改变教学中的通用翻译或推理机制。

### [Divide and Conquer](https://arxiv.org/html/2401.05190v1)

N161，§§2–3、Tables 2/6。GPT-3.5-turbo-0613（采样温度 .7）先根据选项数采样 4 或 5 条 CoT，以众数比例分档，再按该档决定直接用先验或在缩小的集合内作答；一致度不是外部校准。Table 2 的中档 FCR 63.80% 对单路 ZTCoT 56.81%，换两方均做 self-consistency 后为 65.22% 对 64.63%；高档直接先验 92.05% 对单路 89.28%，低档的 self-consistency FCR 48.15% 对 45.34%。Table 6 只看先前未解子集，均值 w Prior 26.11%、w/o Prior 48.37%，并列 Random 2 为 46.58%；选项数和保留先验条件不同，不能当等预算随机消融。先导样本必须计入总成本；先导分歧、后续选项和验证费用的原则已在 Ch20，占优阈值不迁移。

### [PIXART-δ](https://arxiv.org/html/2401.05252v1)

N185，§§3–4、Tables 1/2、Fig. 4。ControlNet-Transformer 复制起始若干 Transformer 块作为可训练控制支路，逐块经零初始化线性层加回对应冻结块的输出，不是把 UNet 跨层跳接原样搬入。早在 2023 年公开的 LCM 权重不算新增；[当窗 ControlNet 合入](https://github.com/PixArt-alpha/PixArt-alpha/pull/70)与当窗论文的可控组合只计一族。Table 2 在 A100、1024px、batch 1 比 PixArt-δ 4 步 .5s 与 PixArt-α 14 步 2.2s，异步数，不能拆出控制分支的成本或同质量加速；Table 1 的训练步数、batch 也不同。控制图示不是同约束命中率与人评，Ch24 不为该历史移植加新通用规则。

### [Strange Dataset](https://arxiv.org/html/2401.05300v1)

N194，§§3–5、Tables 2/4。用成对的自指/非自指材料保持局部文本差异最小；分开续文似然、验证选项的 logprob 与生成真假格式，不把概率偏好当回答成功。Table 4 的非自指减自指差值，GPT-4 零样本 logprob 为 +12.11±6.84 pp，few-shot 为 +3.68±6.84 pp（区间跨零）；Llama 2 7B base 同一零样本读数为 −1.58±4.21 pp。去自指后仍常接近随机，生成读数还会受格式失败影响。只在报告保留这组反侧，不能把特定形式下的读数差异写成模型一般理解机制。

### [Print Debugging](https://arxiv.org/html/2401.05319v1)

N199，§§4.1–4.4、Tables 1/2。仅核公开普通 LeetCode 算法题的聚合对照；实验用 gpt-4-32k、一示例，测试反馈是实验内可用信息，准确率不是单次调用。Table 1 中等题测试反馈 25.6%、论文方法 41.0%，Hard 二者均 5.0%；Table 2 中等题两类信息分别 35.9%，合用 41.0%。多轮可增加模型调用和执行费，代码任务分层及环境与线上不同，不能据此说任意任务更易修好或总成本下降。Ch80 已区分执行证据和自评；不复现执行步骤，不扩展目标或用途。

### [ANIM-400K](https://arxiv.org/html/2401.05314v1)

C233，§§2/4、Table 3。两路音频借同一视频时轴获得全局定位，再按 ASR 时间戳把相交或近邻片段合并；局部同步不是逐句、逐词译对齐。Table 3 日/英每片平均 3.88/2.75 句、每句 3.09/5.80 词；差异同时受语言与切分影响，不是对齐准确率。§4 的 MUSHRA 参照/基线是评价提案，不代表已做人评或证明相对质量。只报告时间对齐和评价设计：ASR、检查及评测均非免费，公开的受版权保护材料不授训练、复用或人物生成许可；不新增 Ch27 数据机制。

## 5. 缺口与下一步

- 本窗终态保留：Anthropic 旧目录不能由 01-17 非完整快照代证；Moonshot、Z.ai、Seed、Baidu 旧 ERNIE 博客、MiniMax 的有效历史档未恢复。已查可见切片和具名发布；只在取得对应 01-11 有效官方历史索引、可定日技术发布原件或等效同期官方记录时重开 §2 对应行。不用于正面证据、Books 或无遗漏断言。混元按用户暂停，复原授权之前不查询。
- 具名终态保留：[DeepMind Cognitive Maps](https://deepmind.google/research/publications/63907/)缺北京时间 01-11 已公开且版本可绑定的正文。现站署期、摘要和通往次日榜论文的链接不补这个缺口。不入 §3/4、不用于正面证据、Books 或无遗漏断言；只在取得同窗全文捕获，或带公开时间且能绑定当版正文的机构/作者原始记录时，重开 §2 的 SRC-GOOGLE-AI 对应条目并核首次公开及去重；不改既有 arXiv 候选日期。

## 6. 复核

复核者：本对话主协调者，非报告作者。
结论：通过

[首批准入](../_sources/daily-20240112/INDEPENDENT_FIRST.md)、[首批 13 项证据与 Attendre 写后回执](../_sources/daily-20240112/INDEPENDENT_EVIDENCE_FIRST.md)、[续批 16 项准入](../_sources/daily-20240112/INDEPENDENT_SECOND_ADMISSION.md)、[续批前八项证据](../_sources/daily-20240112/INDEPENDENT_EVIDENCE_SECOND.md)和[末八项、重要排除与来源复核](../_sources/daily-20240112/INDEPENDENT_EVIDENCE_FINAL.md)覆盖 §3/4 全部 29 个候选族的窗口、确版证据与 Books 判断。实查唯一 Books 改动 Attendre 的 Chapter 22 写后正文；已核对修正 DiffSHEG 的整体 FMD 与表情 FED。各来源的真实查询和停止边界及分层抽检见回执，不把样本说成全榜正文复核，不把 §5 隔离项计为覆盖。

`scripts/validate_research.py --report` 通过（V3 格式与一致性），不替代上述语义复核。
