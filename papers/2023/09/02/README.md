# Daily Research — 2023-09-02

**规范：** V3
**窗口：** 2023-09-01 ～ 2023-09-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:25:53+08:00

## 1. 结论

28 个唯一材料家族已完成证据、Books 处置和独立复核。本轮补入 Belebele、Sparse Double Descent 的联合预算对照和 DALL-Eval 的外观测量修订。RECLIP 保留原修订日期，已检出窗前同证据而不重计。Ch17/24 的 TCSP 与移动网格、Ch46 的 SARATHI 均已完成独立写后复核。

## 2. 来源覆盖

UTC 窗口为 `[2023-08-31T16:00Z, 2023-09-01T16:00Z)`。[来源记录](../_sources/daily-20230902/DISCOVERY.md)保留查询、实际结果和续跑入口。先前 TLS 失败不代表无结果；本轮恢复出的实际档案及其时间、字段限制见下。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实取 1,459 项、`pubDate` 转 BJT，邻近仅 08-31 与 09-06，未见 09-01；Research 有/无末尾斜杠的精确 CDX 重试均为有效空列表。 | 受阻 | RSS 切片已核；研究目录需可定日同期回放或具名作者正文，不外推机构零发布。 |
| SRC-ANTHROPIC | 实取 [09-04 Research](https://web.archive.org/web/20230904145405id_/https://www.anthropic.com/research) 与 [09-06 Index](https://web.archive.org/web/20230906010347id_/https://www.anthropic.com/index)；Research 最新日期 08-08，Index 最近 08-23；[后续 News 档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)中 08-23 后直接到 09-07。 | 已检查 | 同期与后补的作者目录均未见本窗条目，不外推未归档渠道。 |
| SRC-GOOGLE-AI | [Google Research 09 月 Blog](https://research.google/blog/2023/09/)最早 09-06；DeepMind 刊目跨 08-31 与 09-04；08-30 Publications 资产只给年份。RECLIP v2 的同期 Replace #397 与窗前 TMLR 同证据去重。OpenAlex 的 Google 当日 14 项中，Lightwave Fabrics 的 [Crossref 原登记](https://api.crossref.org/works/10.1145/3603269.3604836)不提供日级出版时钟。 | 受阻 | 需可按日的同期 Publications 或作者/出版方正文，不能由第三方同日索引替代。 |
| SRC-META-AI | [作者出版目录页 24](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)跨本窗，CodeLlama 7B/13B/34B 的具名主支无行；Belebele 原榜 New #253 与[当窗作者仓 README 回放](https://web.archive.org/web/20230901082457id_/https://github.com/facebookresearch/belebele)同族，HF 数据仓创建在窗后。 | 已检查 | README 可见不等 ZIP 当时可下载或首时刻，不把目录空外推机构零发布。 |
| SRC-QWEN | [官方变更史](https://github.com/QwenLM/Qwen-VL#news)、HF/ModelScope 的已签范围不变。语言 Qwen 另核 pin、同树 README、Transformers 两版 loader，并复试语言仓根、Releases、pin 确切提交和官方网站的当窗 CDX，均未恢复回放。 | 受阻 | 只隔离语言模型 pin：旧版也尝试自动加载，缺绑定确版的当窗公开记录和受影响路径，不作为候选。 |
| SRC-DEEPSEEK | [现站](https://www.deepseek.com/)为现代目录，历史最近指针到 11-07；具名 [DeepSeek-Coder 主支](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?until=2023-09-03T00:00:00Z&per_page=1)截止 09-03T00Z 返回空，官网两个根域和 `/en/` 精确 CDX 当窗均空。 | 受阻 | 只排除所查分支与回放；缺可定日的同期作者技术目录或工件。 |
| SRC-MOONSHOT | [当日默认 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-31T16%3A00%3A00Z&until=2023-09-01T16%3A00%3A00Z)分支有效、空分组、无下页；旧站最近指针 12-09。 | 受阻 | 分支空不等没有部署；需可定日本窗的原站回放或作者正文。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 只有用户授权才能恢复；非待检索项。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)为后年；此前三种 ChatGLM 作者 HF 主分支及 [ChatGLM2-6B Git 主支](https://api.github.com/repos/THUDM/ChatGLM2-6B/commits?since=2023-08-31T16:00:00Z&until=2023-09-01T16:00:00Z)日切片空。重试两个 Research 路径和当前开发者发布说明的精确 CDX，均无当窗回放。 | 受阻 | 缺同期研究目录或带日确版；分支空不替研究证据。 |
| SRC-BYTEDANCE-SEED | 实取 [2023 Public Papers](https://seed.bytedance.com/en/public_papers?order_desc=true&publish_year=2023&offset=0)；字节/UCSD 的 [MVDream v1](https://arxiv.org/abs/2308.16512v1)证自同期 New #105，作者项目页有本窗回放，与 arXiv 按家族去重。 | 受阻 | 现代年份切片与本窗具名项目已查；需同期研究／技术博客目录或可定日原文，不由现代目录反推。 |
| SRC-BAIDU-ERNIE | 文心当窗快照为产品壳；[百度发布说明](https://www.youtube.com/watch?v=RinbIh5NU4E)标 08-31 开放，09-01 国图为合作签约。另实取 [PaddleNLP develop](https://github.com/PaddlePaddle/PaddleNLP/commits/develop/?since=2023-08-31T16%3A00%3A00Z&until=2023-09-01T16%3A00%3A00Z) 的七个本窗提交，定点核数据读取、流水线位置、beam cache。 | 受阻 | 工程仓与产品记录均已限定，仍缺同期文心研究记录或带日具名技术正文。 |
| SRC-XIAOMI-MIMO | [厂商披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 MiMo 于 2025-04 推出。 | 不适用 | 仅此项目，不泛化公司研发。 |
| SRC-MINIMAX | 中文／英文 Blog 的精确 CDX 重试均为有效空列表；Wayback Availability 对 09-01 求近邻，只返回 2026-06 的现域技术档指针。 | 受阻 | 缺同期原技术站、带发布日的具名制品或作者原件；不能从后年指针推断无发布。 |
| SRC-ARXIV | [窗内 CS new 原样快照](https://web.archive.org/web/20230901120742id_/https://arxiv.org/list/cs/new)三栏均为 Fri, 1 Sep 23，原列 268 New／51 Cross／197 Replace；按主题筛选并复查具名项，补两条 New 和一条 Replace，#397 判窗前同证据。 | 已检查 | 限来源清单主题、确版和代表性排除，不是 516 篇逐篇原文复核或全站无遗漏；独立范围见 §6。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SARATHI v1](https://arxiv.org/abs/2308.16369v1) | 2023-09-01 | 一个 prefill chunk 锚定混合批，线性层共用权重，Attention 仍分开；改善 decode 边际成本与 PP 工作不均。2 + 3 + 3 = 8 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` [Ch46 混合轮算例](../../../../books/part-05-inference-system/46-continuous-batching.md#一个-iteration-小例子) 补单块策略的搭载上界及失配；局部独立写后通过，见 §4。 |
| [TouchStone v1](https://arxiv.org/abs/2308.16890v1) | 2023-09-01 | 同族重要修订仅采用新增对照：文本裁判对照人评多数票，且一致性随题型和被评模型变化。旧协议与总榜不作新增。不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 构念与信息通道](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)已有参照、scorer 与输入证据分责。 |
| [Qwen-VL 分发修订](https://huggingface.co/Qwen/Qwen-VL-Chat-Int4/commit/3e5e249dcd6d3bda33d6400d6a51f4e81a3da0e3) | 2023-09-01 | 同族重要修订：特定 Int4 快照补相对导入依赖，另两条 Base/Chat 路径改变字体解析时机。不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59 的可执行工件身份](../../../../books/part-06-ai-infrastructure/59-model-registry.md#模型-artifact-的身份必须覆盖可执行架构而不只覆盖权重) 已要求冻结可执行架构、代码与适用 runtime。 |
| [When2Ask v4](https://arxiv.org/abs/2306.03604v4) | 2023-09-01 | 重要修订：[v3](https://arxiv.org/pdf/2306.03604v3) 之外增加 Habitat 中的视觉状态交接与分阶段询问效果；调用预算不等，不重复评分。 | 深入完成 | 仅报告：限该模拟任务，不改变控制权或放行规则。 |
| [SCOTT v4](https://arxiv.org/html/2305.01879v4#S3.SS1) | 2023-09-01 | 重要修订：[v3](https://arxiv.org/html/2305.01879v3#S3.SS1) 的 teacher 对比打分混用概率与对数项，v4 文本改到同尺度；不重复评分。 | 深入完成 | 仅报告：印式纠错不等训练或实现发生变更。 |
| [PYoCo v2](https://arxiv.org/pdf/2305.10474v2#page=4) | 2023-09-01 | 重要修订：相对 [v1](https://arxiv.org/pdf/2305.10474v1#page=4) 修正自回归噪声的边缘方差，并增加反演噪声相关性描述，不重复评分。 | 深入完成 | 仅报告：定位该版印式误差，不重报原噪声先验或训练收益。 |
| [MVDream v1](https://arxiv.org/html/2308.16512v1) | 2023-09-01 | 用带相机条件的联合视图去噪替代独立单视图 score 监督，改变 2D 先验向 3D 资产提供的约束；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：作者的有限视角一致性对照不签发真实几何或统一预算优势。 |
| [SpeechTokenizer v1](https://arxiv.org/html/2308.16692v1) | 2023-09-01 | 将语义教师放在 RVQ 首层的表示监督，让重构和内容评价分别约束输入分工；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 首层语义监督](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#首层语义身份需要额外监督)区分额外语义监督和重构责任。 |
| [CRATE 监督分割 v1](https://arxiv.org/html/2308.16271v1) | 2023-09-01 | 同一分类监督设置下，改变视觉骨干可改变分割线索的可读性；不把自监督目标视为唯一前提；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：是两套数据和特定读出协议的反例，不验证可替换下游分割器或多模态消费链。 |
| [Transformers as Support Vector Machines v1](https://arxiv.org/html/2308.16898v1) | 2023-09-01 | 两种可表示同一双线性分数的参数化，分别沿 Frobenius 范数和核范数的间隔目标选择方向；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch14 已承载因子惩罚与乘积谱的一般区分；本稿额外结论是指定单层问题的极限方向，不改训练或执行建议。 |
| [Sparkles v1](https://arxiv.org/pdf/2308.16463v1) | 2023-09-01 | 在可接收多图的同一模型中，用带标识的多轮交错对话替代单图描述数据，比较跨图、跨轮指令表现；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 专用编码器与连接器](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#专用编码器与连接器)已分开验位置交接、对齐监督与消费者是否实际使用。 |
| [TCSP v1](https://arxiv.org/html/2308.16475v1) | 2023-09-01 | 校准跨层共享的窄残差基并融合到已有权重，区分整模型残差裁窄、内部剪枝和压缩后的质量恢复；2 + 2 + 2 = 6。 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17 状态宽度](../../../../books/part-02-model/17-transformer-layer.md#状态宽度读写方向与干预)，修正及复点通过 |
| [CAR v1](https://arxiv.org/html/2308.16753v1) | 2023-09-01 | 仅在训练侧用标注相关文档引导 LLM 改写来适配排序器，查询运行时不执行生成；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：留作固定排序任务的离线替代证据；未证生产 RAG 可去掉在线改写或缩减检索。 |
| [DiverseViT v1](https://arxiv.org/html/2308.16274v1) | 2023-09-01 | 将训练期头间梯度多样化和依赖 OOD 标签的测试期选头拆开；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`MODEL-MULTI-HEAD-ATTENTION` Ch15；不由诊断数据批准无标签剪头。 |
| [Socratis v1](https://arxiv.org/html/2308.16741v1) | 2023-09-01 | 对冻结的图文样本比较指标是否依据人的偏好正确排序自由文本解释；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；单任务反例不重写评价标准。 |
| [PointLLM v1](https://arxiv.org/html/2308.16911v1) | 2023-09-01 | 将独立点云特征接入统一序列并用两类规模／质量不同的监督对齐、指令化；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；点云接口实例，不外推 3D 场景推理。 |
| [MO-DT v1](https://arxiv.org/html/2308.16379v1) | 2023-09-01 | 在离线决策序列加状态与回报监督，并区分动作分区的额外影响；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`MULTIMODAL-WORLD-MODELS` Ch25；辅助预测只在离线控制对照中验证，不能当世界状态验证。 |
| [Neuro-symbolic Diffusion v1](https://arxiv.org/html/2308.16534v1) | 2023-09-01 | 以可微软逻辑改写冻结 score model 的采样引导；分开软约束和真条件抽样；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的目标、条件与数值修正](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)；局部早期对照不再写硬约束。 |
| [Any-Size-Diffusion v1](https://arxiv.org/html/2308.16582v1) | 2023-09-01 | 将全局构图的比例适配与高分辨率局部去噪分账；以跨步移动的非重叠拼块替代一步内重叠；2 + 2 + 2 = 6。 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，独立写后通过 |
| [ViLTA v1](https://arxiv.org/pdf/2308.16689v1) | 2023-09-01 | 将语言教师的词义邻近度用于 MLM 软标签，同时在在线上下文中合成匹配难负例；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；留作局部难负例与蒸馏证据，不重写跨模态对齐监督。 |
| [DialEvalML v1](https://arxiv.org/html/2308.16797v1) | 2023-09-01 | 用等义扰动和跨语评估拆验自动评分并比较评分器组合；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 的目标变化与不变性](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-先证明看见了目标变化再谈总体准确率)；不由竞赛榜替代构念校准。 |
| [CodeM v1](https://arxiv.org/html/2308.16824v1) | 2023-09-01 | 单语 SFT 后按语言分报跨语单测结果，检验“必须在同语言训练”的前提；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`TRAIN-SFT` Ch29；共用种子与基座不能隔离语言因果，无跨任务采用。 |
| [InterDiff v1](https://arxiv.org/html/2308.16905v1) | 2023-09-01 | 对同一交互扩散中的去噪轨迹加入接触参考系修正，分开碰撞代理和人体轨迹误差；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`MULTIMODAL-WORLD-MODELS` Ch25；接触代理与人体真值分账，非控制器或可部署物理仿真。 |
| [Collage Diffusion v2](https://arxiv.org/html/2303.00262v2) | 2023-09-01 | 重要修订：新增按图层限定 ControlNet 残差强度，并新增人评和种子检查；只收范围新增，不重复评分。 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；有限样例，不能由旧组件消融批准新增 ControlNet。 |
| [Differentiable Mixed Precision v2](https://arxiv.org/html/2206.07741v2) | 2023-09-01 | 重要修订：新增延迟推算、去除阶段对照与达预算运行中的超参相关性。不重复评分。 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` Ch49；单 MAC 推算不改变线上选型或部署校准。 |
| [Belebele v1](https://arxiv.org/html/2308.16884v1) | 2023-09-01 | 将同文章、同四选一题及多书写系统配对，区分可比题目、模型设置和跨语结果；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 多语与风格评价](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多语与风格评价要区分内容保持形式控制和迁移增益)已经要求逐题配对和逐书写系统验证。 |
| [Sparse Double Descent v1](https://arxiv.org/html/2308.16596v1) | 2023-09-01 | 对已有软目标方案追加早停的联合预算、最终稀疏率和准确率对照；1 + 2 + 2 = 5。 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` Ch49；该对照没有可执行稀疏格式或服务测量，不改部署判据。 |
| [DALL-Eval v3](https://arxiv.org/html/2202.04053v3) | 2023-09-01 | 重要修订：只收新的人审子集对照中，固定人脸裁剪改换照明感知量尺的测量差额；不重复评分。 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；测试自动量尺，不赋予评分器身份真值或公平性放行权限。 |

## 4. 证据与知识整合

### [SARATHI v1](https://arxiv.org/abs/2308.16369v1)

同期 New 栏与 v1 身份相符；按独立校准保留 8 分。确版 [§4.2–4.5](https://arxiv.org/html/2308.16369v1#S4) 的实际增量不是动态入批，而是把一个固定目标宽度的 prefill chunk 和每请求一个 decode token 合成线性层行维；decode 批和 prefill chunk 的 Attention 分开，历史 KV 仍要读。理想固定长度、满 decode 槽模型中，充分搭载约在 `P:D = C/(B-1)`；两边一种工作先耗尽，继续纯批或调 chunk，而非假定所有 decode 都获益。过小 chunk 降低算术强度、增加 KV 重读，混合宽度未配平 tile 也会多付费用；等 token 不保证等耗时。

[表 2](https://arxiv.org/html/2308.16369v1#S4.SS3) 与 [§5 表 3–4、图 8–13](https://arxiv.org/html/2308.16369v1#S5) 的三种分母：A6000/13B 图 8 的约 2.8–10 倍是混合批减同宽纯 prefill 批得到的 **decode 边际每 token**，对照独立 decode-only 批；不是每步 TPOT。物理单卡端到端吞吐在 chunk 256、总序列 1K 时，13B/A6000 的 1.33 倍是 B=6、P:D=50:1；33B/A100 的 1.25 倍是 B=10、P:D=28:1。§5.3 的 GPT-3/64 A100 则是 profile 驱动模拟：TP8×PP8、B=27、P:D=10、1K–4K Zipf、chunk=256，对同布局 Orca 式对照的 6.29 倍是每请求中位 bubble time 降幅，1.91 倍是 10K 请求完成时间加速。作者只在单节点 8 卡比对模拟误差，不能当 64 卡实测。精度、在线到达并发和服务 SLO 的边界见[证据记录](../_sources/daily-20230902/DISCOVERY.md#sarathi-v1-证据与-ch46-差额)；未运行代码，未采用后续 Sarathi-Serve 数字。

Books：主会话在独立写前核证据和 owner 后，已把单块搭载策略整合到 `INFER-CONTINUOUS-BATCHING` [Ch46 的混合轮例子末尾](../../../../books/part-05-inference-system/46-continuous-batching.md#一个-iteration-小例子)；不扩大到 Ch43 的 chunk 内历史成本或 Ch56 的全局 SLO。独立写后复核者为本日报续写者（未写该 Books 改动）：已读实际两段、前一段 A/B/C 与后一节 nano-vLLM，对照 [v1 §4.3](https://arxiv.org/html/2308.16369v1#S4.SS3)、[§4.4](https://arxiv.org/html/2308.16369v1#S4.SS4)、[§5.1.3](https://arxiv.org/html/2308.16369v1#S5.SS1.SSS3)，**局部通过**。

写后核验：固定等长且整分、请求槽与就绪条件满足时，上界为 `(P / C_chunk) × (B_slots - 1)`；一槽一个就绪的 decode token。请求 `C` 与块长 `C_chunk` 无混用。上文的 `7+5` 是两个不等长实排块，不代入固定块长公式，按表中第 2、3 轮直接计数：各带 B 一步（`b2`、`b3`），不包含随后 `b4`、`b5`。小块算术强度/KV 重读代价、失配后纯批或改 chunk 的路径与原文一致；边际开销没有当作单请求延迟，未外推 benchmark、SLO 或部署收益。衔接保留了混合执行是 policy、nano-vLLM 可按阶段分批的反例。该结论仅覆盖 Ch46 本次两段及直接上下文，未审其它书稿改动，也不是日报 §6 签收。

### [TouchStone v1](https://arxiv.org/abs/2308.16890v1)

[窗前 Qwen-VL v1 §4.4 和表 8–9](https://arxiv.org/pdf/2308.12966v1#page=8)已报告 GPT-4 评测、英中结果；standalone 图 5 的七个英文总分和窗前表 8 对得上，不再算新协议或排名。[standalone v1 §4.1/图 4](https://arxiv.org/pdf/2308.16890v1#page=7)的新增是：200 道抽样题在 3 个模型各作答一次，共 600 个题答单元，三人给 1,800 张初始票，以多数票为参考；原文称有分歧时加第四人，但未给触发分母或第四票如何合并。作者报模型对人 72.2%、人评一致 78.4%，差 6.2 个百分点，按能力和被评模型有变化。1,800 不是独立样本数。原文没有足以独立重算的逐票条件、分项有效样本数或不确定性，也没有同条件的原图裁判与文字代理对照；不证明等效性、事实准确率或替换原图无损。§4.3 表 2 的幻觉分仍由同类文字代理裁判给出，非独立真值。

主会话已独立回对 standalone v1 PDF §4.1、图 4–5 与窗前 Qwen-VL v1 PDF §4.4、表 8 的日期和内容，确认只准入新增人评对照及其受限口径，不准入旧协议或排名，不将 72.2% 对 78.4% 解释为等效。Books：`PLATFORM-EVALUATION-SYSTEM` [Ch66 构念、参照与信息通道](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)已把参照、scorer 和输入证据分开，同章还区分换信息、换指令与换次序；本项只提供有条件的历史校准例，不写书或改其它日期。差额准入通过不等于整日独立复核。

### [Qwen-VL 分发修订](https://huggingface.co/Qwen/Qwen-VL-Chat-Int4/commit/3e5e249dcd6d3bda33d6400d6a51f4e81a3da0e3)

Hugging Face Int4 的窗前 `9585e2a7` 中，`config.json` 的自定义入口加载 `modeling_qwen.py`，该文件顶层相对导入 `.visual`，确版 `visual.py` 404。窗内 `3e5e249d` 补该文件、`e7cc2ab7` 补根目录字体；但 Int4 三版 tokenizer 字节相同，绘图仍查 **Base Chat 仓的 HF 缓存**，不能从同仓字体出现断言绘图或离线已修。Base/Chat 的窗内 HF 快照、ModelScope 的 `v1.0.3` 用同一份 tokenizer：导入时先查缓存；仅在返回 `None` 且当前目录无字体时尝试下载写入。ModelScope Base/Chat 原 `v1.0.0` 已打包 `visual.py` 和根目录字体，旧绘图取 `model_dir/SimSun.ttf`；同窗 ModelScope Int4 `v1.0.0` 也是独立渠道且两件已在包中，不继承 HF 缺件。详见[确版路径与 tag](../_sources/daily-20230902/DISCOVERY.md#qwen-vl-确版路径与-tag)。没有执行加载、绘图、冷缓存离线或性能测试。

Books：[Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md#模型-artifact-的身份必须覆盖可执行架构而不只覆盖权重)已有权重之外的可执行架构/remote code 与适用 runtime，且[区分 producer 与 consumer 的兼容证据](../../../../books/part-06-ai-infrastructure/59-model-registry.md#producer-provenance-与-consumer-compatibility-evidence-不能由一张-model-card-混代)。本例支持按渠道和快照核加载依赖及消费者环境，不新增模型注册机制；不改书。

独立局部复核（未写原证据的主会话）：直接取原 [HF 提交时钟](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat-Int4/commits/main)和上述 Int4 三快照的模型、视觉和 tokenizer 源文件。模型文件三版摘要一致，仍相对导入 `.visual`；窗前解析视觉文件为 404，窗内两版实际文件摘要一致；Int4 三版 tokenizer 摘要均为 `4e46506c6e0d` 前缀，确实仍查 Chat 仓的缓存。另比对确版 HF Chat 和 ModelScope Chat `v1.0.3` 的 tokenizer，摘要同为 `c8532593ece37cf1` 前缀，只有 cache miss 且 CWD 缺文件时源码才尝试下载。核对 Ch59 的 artifact 身份和消费者兼容两段，确认“已有覆盖”，不制作运行时加载、绘图或离线成功的回执。局部通过限于所列快照路径与 Books 判定，不签收其它来源或整日报。

完整时钟、确版树及代表性排除见[首批校准样本](../_sources/daily-20230902/DISCOVERY.md#首批准入样本待独立校准)。

### [When2Ask v4](https://arxiv.org/abs/2306.03604v4)

Replace 总序 #429。只比较新增 [§IV-C/Table III](https://arxiv.org/pdf/2306.03604v4#page=10)：Habitat 的视觉输入需专家状态翻译器，语言模型负责高层规划，已训低层选项冻结。250 个测试 trial 的末阶段完成率，固定规则 2.0%、随机询问 1.2%、学得策略 35.6%；同序调用数 1.00、295.60、7.99，策略从 10 次训练中选优。未在同调用预算下证实策略单因素收益，不由模拟通关或“少于随机”宣称实机安全、延迟或成本全面改善。

### [SCOTT v4](https://arxiv.org/html/2305.01879v4#S3.SS1)

Replace 总序 #410。v3 §3.1 的基础概率项要与已经取对数的对比项相加，不同于 §2 单项贪心时取对数不改排序；v4 改变联合打分的数学含义且省去候选集符号。早版 ACL 公式仍旧，已有代码快照已经计算两路 log-softmax，不能把印式改动认成代码新增、重训或新性能。不重报蒸馏方法。

### [PYoCo v2](https://arxiv.org/pdf/2305.10474v2#page=4)

Replace 总序 #418。精确两版渲染的 Eq. (4) 显示，重标后在前帧已为单位方差且创新独立的条件下，可保持下一帧同边缘方差；这不意味着帧间相互独立。新增 Table 1 的反演噪声余弦只是同视频／异视频的描述，缺可重算的配对数/误差口径，不由其反推最优系数或质量因果。沿用[来源差分](../_sources/daily-20230902/DISCOVERY.md#replace-二次确版回对)，未证明改公式后重训。

### [MVDream v1](https://arxiv.org/html/2308.16512v1)

New #105，与当窗作者页去重。[§3](https://arxiv.org/html/2308.16512v1#S3) 的扩散模型先联合去噪带相机标签的视图，再用于优化同一 NeRF；引入真实物体的多视图渲染监督，并混合单图数据。§5.1/Table 1 的图像评价从训练集抽 1,000 个物体、每个四视图；FID 等不是独立场景几何指标。图 6/8 的画面和人选也不是几何测量，已列对照还改变多个 pipeline 部件。该证据支持联合先验是可选路径，不证明纯跨视图 attention 的同预算收益、完全消除 Janus 或几何真值。

### [SpeechTokenizer v1](https://arxiv.org/html/2308.16692v1)

New #178。§3 以 HuBERT 监督首层量化表示而非强制等于教师的离散索引；保留声学重建目标。Table 3 的 HuBERT avg 对照中，从首层加齐到 8 层，文本预测 WER 15.58→16.03，而重建 WER 9.57→5.04，证明两种验收不能互代，不证明内容、音色严格独立。Table 4 比的是整套系统；不从其语音结果推同预算 tokenizer 单因素收益或实时表现。

### [CRATE 监督分割 v1](https://arxiv.org/html/2308.16271v1)

New #12。[6 月架构原稿](https://arxiv.org/html/2306.01129v1)已提出子空间注意力与稀疏化，今次仅计 [Fig. 4、Table 1–2](https://arxiv.org/html/2308.16271v1#S3) 的监督反例。Table 2 固定 S/8 和 ImageNet-21k 分类预训设置，VOC 粗分割 mIoU 为 CRATE 23.9、受监督 ViT 14.1；分别换子空间注意力或稀疏化模块的两个混合模型落在中间。Fig. 4 的定性图选各自最佳头，DINO ViT 在该 VOC 比较为 27.0；COCO 细分割还要经过 MaskCut 及后处理，不是网络直接产生高精度掩码。可支持分类监督不排除这种局部空间信息；不支持自监督无用、单模块解释全部收益或热图具有因果分割语义。

### [Transformers as Support Vector Machines v1](https://arxiv.org/html/2308.16898v1)

New #260。[6 月稿 §2](https://arxiv.org/html/2306.13596v1#S2) 已给向量化注意力的 token 最大间隔与适当初始化下的收敛。今次增量为 [§3 Theorem 2](https://arxiv.org/html/2308.16898v1#S3)：在指定线性读出、严格递减损失及其导数条件、最佳 token 唯一且间隔可行时，直接优化 `W` 的全局正则路径指向 Frobenius 最小范数解，因子化 `KQᵀ` 则与秩域内核范数最小解对应；宽度足够时才去掉显式秩约束。正则路径不是任意初始化下的 GD 轨迹，也不是多层语言模型选词、优化器推荐或执行压缩的保证。[Ch14 路由与贡献](../../../../books/part-02-model/14-self-attention.md#路由权重不等于独立的知识贡献)已把因子惩罚导致的权重谱变化与实际 logits、读取和任务质量分开，暂不扩大采用。

### [Sparkles v1](https://arxiv.org/pdf/2308.16463v1)

New #80。[§3](https://arxiv.org/pdf/2308.16463v1#page=5)冻结视觉和语言组件，仅训练 projector；把不同图像的表示放在其被提及的位置，用对话历史条件化回答，只对助手目标计损失。[§5 Table 3–4](https://arxiv.org/pdf/2308.16463v1#page=10) 中，各模型均适配多图输入，SparklesChat 对照数据也有交错格式。因此差额支持对话数据的作用，不隔离交错位置本身或同 token 数的数据收益。BISON 和 NLVR2 各抽 150 题，输出不合格式会重生成；1:1 首末轮数据混合在 BISON 高、2:1 在 NLVR2 高，不能断言唯一最佳比例。GPT-4 按图像描述生成监督并参与 SparklesEval，参考 GPT-4 还拿到详细标注，不是同视觉输入的人评对照；§6 仍报告长对话混图、忘图。

### [TCSP v1](https://arxiv.org/html/2308.16475v1)

New #88。[§4](https://arxiv.org/html/2308.16475v1#S4)用多个层的校准激活求同一 SVD 基，把投影合入注意力与 FFN 的输入和输出权重，让跨层残差本身保持窄形状。式 (17)–(18) 的 T5 RMSNorm 等式只作用于已投影输入；附录 C 的 BERT LayerNorm 在窄状态上用近似。两者均不能让整个模型截断成为无损旋转。区别于 Ch17 的内部预算调整、可回读旧坐标和每层还原宽度的粗子空间修正。[§5 Table 1](https://arxiv.org/html/2308.16475v1#S5) 中，BERT-base 仅裁 25% hidden 的 SQuAD2 F1 从 75.8 降到 11.2、全量任务数据微调后回到 76.6；因此保留「再适配要付费」。[附录 F.6](https://arxiv.org/html/2308.16475v1#A6.SS6) 的 LLaMa-7B 在压前、压后均有 Alpaca LoRA，12.5% hidden 档的三个零样本任务仍退 2.0～2.8 个百分点；未验证长序列并发、精度配置或端到端服务收益。OpenReview 同题匿名稿公开日未核，本行只按同期 arXiv v1 正式公告处理。

### [CAR v1](https://arxiv.org/html/2308.16753v1)

New #204。[§3–5](https://arxiv.org/html/2308.16753v1#S3) 在 MS MARCO 训练时以相关段落消歧，训练经过改写的 query 与候选文本的重排；测试以原 query 重排，不需要相关标注或 LLM 逐查改写。Table 4 同为 BERT 重排，TREC-DL 2020 段落 nDCG@10 从 0.288 到 0.383，33.1% 是这档的相对变化；这是候选内排序，不能推首阶段找回漏文。长文可能把改写引向文档的其它主题，选段与 teacher 构造均有成本，也有弱 rewriter 低于不改写基线。不把较少在线步骤当服务实测；[Ch76](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融)既有排序与答案证据的分层纪律不变。

### [DiverseViT v1](https://arxiv.org/html/2308.16274v1)

§§3–4、Tables 1–2 与 Fig. 2：训练时鼓励不同头对输入的梯度方向分离；仅用单头的实验则用带标签的 OOD 验证集选最佳头，连超参也按该验证集选择。四组分别比较有无正则和有无选头，正则独立于选头也有局部收益；MNIST-CIFAR 与 Waterbirds 都是预设捷径变化的诊断，不从 oracle 结果推无标签部署、头语义唯一或算子加速。

### [Socratis v1](https://arxiv.org/html/2308.16741v1)

§4、Tables 1–3：给相同图像、说明和情绪，盲评 BLIP-2 解释与人工解释；三人投票，抽样的 500 个实例中有 382 个得到多数结论：91 偏机器、233 偏人工、47 同好、11 同差。双差不进入后续。BART 与 CLIPScore 未按人的偏好稳定排序，尤其要区分与图片／参考文本相近和理由令人认可。只用于提示评价器配对校准，不证情绪事实、所有 VLM 或所有评分器均失效。

### [PointLLM v1](https://arxiv.org/html/2308.16911v1)

§§3–5、Tables 2–4：先将预训练点编码器的输出投成 LLM 可读 token，用较多短描述对齐，再用较少复杂描述和对话进行指令训练；复杂数据的构造依赖人写起点与生成模型。与图片基线的视角信息、骨干与训练数据并不一致；13B 在描述指标未稳定优于 7B，不能由差值隔离点云表示的收益，也不推出完整场景或动作能力。日期仅确认本窗 arXiv v1 公告，不以晚改 README 重新指定首发。

### [MO-DT v1](https://arxiv.org/html/2308.16379v1)

§§4–5 与表 1/2：在动作预测之外加入下一状态和回报辅助目标；MO-TRDT 另以动作区域分类再在区域内预测动作，不把后者的差额归给前者。D4RL Hopper medium-replay 的 DT／MO-DT／MO-TRDT 是 82.7／79.43／97.82；两条新行按作者十个种子报告，DT 来自先前工作，不是本稿同种子重跑对照。中等 Hopper 两种都无明确优势。注意力图非因果定位，离线模拟轨迹不提供实体安全、通用动力学或在线改进证据。

### [Neuro-symbolic Diffusion v1](https://arxiv.org/html/2308.16534v1)

Method 的条件 score 先写为无条件 score 加条件项，实际用估计干净样本上的可微软逻辑计算方向；得到的是近似引导，不是对任意硬约束的精确抽样。实验表 2/3：白葡萄酒表格与拒绝采样的边际距离随列变化，若干列偏差超过拒绝采样自身差异量级；部分配置另付 Langevin 步。MNIST 与 CelebA 是局部图像示例，不把“不重新训练”当免费采样、真条件分布或集合满足证明。

### [Any-Size-Diffusion v1](https://arxiv.org/html/2308.16582v1)

为验证 Ch24 缺少的跨步读写，额外核对[确版 PDF 附录算法 2 和表 4](https://arxiv.org/pdf/2308.16582v1)；不改评分。ARAD 在少数选定比例调整全局构图；FSTD 按固定数量的非重叠 tile 去噪，每步移动网格。算法只把去噪结果写回当步选中的位置，其他位置保留上一时刻的 latent，令原先分隔的邻域下一步可能同块；不在单步重叠两块。表 1 区分比例训练、tile 与 overlap；表 4 的 32×32 设定中，显式重叠 166.8 s，随机移位 75.19 s；固定移位的 FID 低于随机（21.37 对 22.25），但 PSNR 排序相反。这是局部对照，不是完整请求性能。分辨率上限为特定 GPU 工作点，不证明任意比例、所有图像无缝、或这个方案与全图执行等价。

### [ViLTA v1](https://arxiv.org/pdf/2308.16689v1)

§§3.2–3.3、4.5–4.6 及表 2、4、6：冻结文本教师见到原词，给被遮住位置的多词概率；在线文本编码器用上下文挑可替换候选，并借教师概率压低近义替换，生成 ITM 难负例。消融分别看到两路局部增益，但叠加 WordNet 时，VQAv2 test-dev 从纯动态生成的 74.93 降到 74.71；COCO 检索也非每个指标优于有 ITC/重排的对照。语境合理且词不同不等图文确实不匹配；需算教师、构造与验证成本，不保证消灭假负例或普遍收敛收益。

### [DialEvalML v1](https://arxiv.org/html/2308.16797v1)

§§3–5、表 2–4：短对话对适切、相关、内容丰富度、语法分项计分；同一组合在多个语言、等义扰动的赛道报告与人评 Spearman。最优 turn 配方不是裸 ChatGPT，而是加权组合；鲁棒赛道的最佳自家组合 dialogue 分仍低于 AM-FM。相关性不是校准或事实正确，需保持语种、译文/改写、单轮与整段分母及额外评分调用分开。

### [CodeM v1](https://arxiv.org/html/2308.16824v1)

§§2–3、表 1/2：7B 主实验用同一源语言约 9K 指令做 SFT，再按各语言的 HumanEval 转换版单测报告 pass@1；15B Python 单语支线用 108K，不混作同预算。许多语言对有迁移，混合语料并非每个工作点最优。多语构造共享 Python 指令种子，HTML 使用不同的构造方式，并不在下游单测中。不能从与未 SFT 基线的差异识别目标语言技能的因果，不外推真实开发、安全或目标语数据可省。

### [InterDiff v1](https://arxiv.org/html/2308.16905v1)

§§3–4、表 1–4：交互扩散同时提出人和物轨迹，修正模块以接触相关参考系预测物体，再合回去噪。BEHAVE 上固定主模型加修正减少穿透和旋转误差，人体 MPJPE 与物体平移误差未一起改善；未见对象的另一数据集上才有不同的受限收益。100 帧的 best-of-many 用真值作事后选择，人评也更偏好真实轨迹；不能等同在线选样、物理定律、控制闭环或安全保证。

### [Collage Diffusion v2](https://arxiv.org/html/2303.00262v2)

Replace 总序 #377；精确 [v1](https://arxiv.org/html/2303.00262v1)已有分层布局、文本反演与区域噪声，不计其首次。v2 §§4.3/5.4 给 ControlNet 的空间残差乘由各层 mask 和权重拼成的空间增益，而非全图一个权重；样例在前景保持边缘时可让背景更自由，外观颜色/纹理仍可变。新增表 2 的多种子人工 rubric 分开量化布局/外观/全图和谐，但表内消融对象是 CA/TI/LN，不是新增 ControlNet 的受控人评；保持外观与布局的同时，部分和谐度相对基础组回落。只收确版的区域条件接口，不背书独立可加、适合集合或编辑端到端效果。

### [Differentiable Mixed Precision v2](https://arxiv.org/html/2206.07741v2)

Replace 总序 #335；原榜所处版本由提交序列限定为 v2，非 2022 年 v1 首次。实际对照 [v1](https://arxiv.org/html/2206.07741v1) 和 v2 §4.1–4.4、A.3/A.5/A.7–9：可微的混精分配、梯度修改思想已经存在；新稿把激活/权重梯度、阶段更新频率、精度前沿及对延迟的硬件假设拆开。表 5 按单 MAC 综合及混精组成估相对延迟，模型是 EfficientNet-Lite0 与 MobileNetV2；不含真实系统内存、路由、编译和完整硬件 datapath，不能从模型位宽或综合结果签发实机延迟。预算达成条件决定表 6 的纳入人口，不能外推所有配置。

### [Belebele v1](https://arxiv.org/html/2308.16884v1)

New #253。相较既有 [XNLI](https://arxiv.org/abs/1809.05053v1) 的翻译蕴含判定，v1 §§3.3–3.4 把 FLoRes 段落和同一组人工译审的四选一阅读题绑定，488 个段落、900 题、122 种语言变体；109,800 行不是独立题数，不测外部知识。Table 7 中 Bengali 原生→拉丁字形，Llama 2 70B（5-shot）39.1→29.6，Falcon 40B（5-shot）22.6→32.1，方向相反；Hindi 的 GPT-3.5 也不是一律原生占优。对齐经人工核对，不证明所有译本同难度，也不能仅凭分差断定预训练语料或 tokenizer 因果。Table 8 的 91 个可翻译变体，Llama-2-chat 70B 零样本题先翻英语时均分 44.0→57.1，但德语 69.4→65.7；翻译、审校和调用成本另计。当前 HF 数据仓的创建时间越过本窗，只收同期论文事件。Ch66 已保同题各书写系统分开报分和同题交集，不增书。

### [Sparse Double Descent v1](https://arxiv.org/html/2308.16596v1)

New #146。[He 等 2022](https://proceedings.mlr.press/v162/he22d.html) 已报告剪枝过程的非单调现象；[同一第一作者的三月 v1 §§4.2–4.3](https://arxiv.org/pdf/2303.01213v1#page=6)也已有稠密及已剪教师的软目标。九月新证据仅取本版 Table 2 的联合比较。VGG-like/CIFAR-10（20% 合成标签噪声）无蒸馏跑完整路径为 48.84 PFLOPs／74.52%／99.62% 稀疏，单用早停为 4.88／60.23%／36.00%；蒸馏加早停时，两种教师均报 35.82 PFLOPs、99.26% 稀疏，准确率为 81.52% 对 86.89%。普通路径与蒸馏路径不是同稀疏率；表中开销是训练口径，不认定教师制备等全部费用已配平。Figure 3/Table 1 的正则分支还显示，平坦曲线本身不证明获得最高精度。不证明软标签消除所有非单调现象、LLM 剪枝或稀疏 kernel 加速。

### [DALL-Eval v3](https://arxiv.org/html/2202.04053v3)

Replace 总序 #332。[v2](https://arxiv.org/html/2202.04053v2) 已用 PaintSkills 及 MST 分类，不重报旧构念。v3 §4.2.3 / Appendix C.2 Table 18 的新控制在同一 FAN 裁剪下，比较原始 RGB 平均与估计照明后在 albedo 上计算 ITA：和人审的平均档距为 2.93→2.25，完全同档仅 0→3.39%，不把近似改善写成标签可靠。C.2 段称两位经训练标注者测试 78 张 Stable Diffusion 图；表内百分比不提供各分支有效检测分母，不能由段落总数倒算逐样本正确率。按实际表格和主方法并保 C.2 开头沿用旧 colorspace 文字的冲突。只说明可见外观统计依赖测量手段；不把生成图的外观标签当真实身份、训练因果或开放域公平性。

## 5. 缺口与下一步

- 已处理：[分项证据](../_sources/daily-20230902/DISCOVERY.md#最小清单分项回读)、[三栏补检](../_sources/daily-20230902/DISCOVERY.md#三栏有界补检与收口)和[收口复核](../_sources/daily-20230902/DISCOVERY.md#终审复点)保留筛选、去重与窄修正。未变化的局部回执无需重做。
- **本窗终态保留项**：混元只由授权方恢复。OpenAI Research、DeepSeek、Z.ai、Google、Moonshot、Seed、ERNIE、MiniMax 的缺档只按 §2 的同期目录或具名一手原件重开，不把空档案当无发布。
- **本窗终态保留项**：TCSP 匿名稿、PointLLM 更早正文或 demo 只在取得可绑定同正文的原始公开记录时重开首发；Lightwave Fabrics 仅待可定北京时间公开日的同期全文或出版公告；语言 Qwen pin 需绑定该改动的公开发行工件，不重开 Qwen-VL。以上不用于正面证据，不进入 Books，不支持无遗漏断言。

## 6. 复核

已有局部复核：主协调者首批校准通过 SARATHI v1（2+3+3）和 Qwen-VL 工件兼容修订，并独立核对 Qwen-VL 的静态工件差分与 Ch59 判断；TouchStone 不作首次，主会话在后续确版对照中仅通过新增人评验证的差额准入。SARATHI 的 Ch46 实际写入和非书稿作者写后复核见 §4。未有非日报作者整日签收。

机器检查：V3 格式和一致性及本地引用检查通过，不代表语义验收。

Euler 独立 Books 写后：对照 Any-Size-Diffusion 算法 2、表 4、前后的随机访问和局部状态讨论，实际写入通过。TCSP 的主机制和两肩通过；初稿的 Norm 表述经修正，Euler 再核附录 C 式 (37)–(40) 与已落盘改句，确认 BERT LayerNorm 只作近似，T5 等式恰只限已投影输入，不代表整个截断模型无损。

Hegel 独立核 When2Ask 至 CAR 一段的拟入选证据及 #146/#253；按回执隔离三月蒸馏旧证据、修正 Mixed Precision 超参对照和 TCSP 表述，补作者仓 README。Plato 独立核 DiverseViT 至 InterDiff 十项及 #332/#397 两个修订，确认 CodeM 的分支预算和 RECLIP 窗前同族依据；另复算原榜 268/51/197、复核九项代表排除及机构日档停点。不扩大到全榜正文。

复核者：Plato（汇总 Hegel、Euler 与独立局部回执）

核实际 §3–4 的 28 项、三处 Books 已写与已通过的独立写后，回读 RECLIP 去重、CodeM 预算及修正后的来源计数。核九项代表排除与未检查范围，不将外部缺件或机器校验转为覆盖证明。

结论：通过
