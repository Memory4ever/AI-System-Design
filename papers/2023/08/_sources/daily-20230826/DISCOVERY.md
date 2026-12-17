# 2023-08-26 Daily：发现与筛选

初查 2026-12-16T10:44:53+08:00，作者续查见下；只取北京时间 2023-08-25，即 UTC `[2023-08-24T16:00:00Z, 2023-08-25T16:00:00Z)`。继承同日未验收原稿的三项证据，不恢复其他日期，不扫描周源。

## arXiv 官方依据与停止点

[同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[8 月延期原公告](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)；[CS 榜 CDX 日切片](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230824&to=20230826&output=json&filter=statuscode:200&fl=timestamp,digest)。[08-25 原榜](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new)三段同标 08-25，单页 1–504/504；按题摘切片并用 DateCite 精确窗补检三组 19、23、1，去重 35 条索引线索

原榜 New 1–292、Cross 293–324、Replacement 325–504；只在清单十二分类看语言与多模态模型、训练、扩散、Agent/RAG、计算调度和资源主题。DataCite 用 arxiv.content、相同 12 分类、registered:[2023-08-24T16:00:00Z TO 2023-08-25T15:59:59Z]；title/abstract 分组分别是（language model/foundation model/in-context learning/agent/retrieval augmented）、（diffusion model/text-to-image/vision-language/multimodal/world model）、（quantization/distributed training/compiler/GPU kernel/model serving），100/page 各一页。仅窄索引甚至漏掉原榜 #260 POLCA，不能宣称检索全覆盖。POLCA v1 提交 08-24 16:32:34Z，VIGC v1 提交 08-24 11:21:05Z，两者有窗内官方原榜定位；VIGC 的 DOI 登记 08-25 01:15:29Z 额外佐证，登记不代表公告实际时刻。

## 具名筛选及复核样本

- 拟入 #260 POLCA、#178 VIGC、Qwen #242。代表性排除 [#310 InverseSR](https://arxiv.org/abs/2308.12465v1)是医学 MRI 脑区超分应用，不能仅凭 latent diffusion 把它变成通用生成机制；#278 Code Llama 窗前官方原文须按同一正文去重。#288 Qwen-VL 的 `v1` 技术报告可能新增未披露训练细节，待对读早期制品和本文，不写成 08-25 权重首发。
- 初查排队为 #2、#55、#92、#110、#164、#176、#242；修订 #359、#436、#450、#489、#490、#503。以下初查疑问保留作过程；新一轮实际处置见「作者续查：当窗处置」。

## 机构和按需入口

实际启用正文 §2 的入口：OpenAI RSS 按 `pubDate` 转北京时间比较半开区间；Seed 接口以 `x-tt-locale: US` 取得 `total=11, has_more=false`；Meta 仅读出版第 25 页同窗附近条目。GitHub REST 403 改用公开 GitHub HTML 的 commitGroups，依据 `committedDate` 过滤显示时区，后续以有日期的发布／合入确认公开事件。百度 [8 月平台档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023年8月)的 08-25 是开放 ERNIE-Lite-8K-0725 SFT+LoRA 与私有资源池，未给新训练方法或对照。ChatGLM2 日切片实有 a4b197f TPU README；本窗只是文档引用还是部署兼容条件变化待查作者项目。OpenAI RSS 最近邻 08-24、08-28。

从[报告 §5](../../26/README.md#5-缺口与下一步)继续。

## 标准与深入审阅定位（作者侧补充）

- #260 [POLCA v1](https://arxiv.org/html/2308.12908v1) §2.3 Fig. 6 为 BLOOM 输入 8192/输出 128、batch 1 的服务与功率控件对照；§5 Fig. 12/Alg. 1 分层施加限频和 BMC 紧急保护；§6 Figs. 15/17/18 分别查优先级构成敏感性、单双阈值迟延和急停次数。证据不能把六周代理回放称为生产扩容；Ch63 PRE 不采用规模百分比。
- #178 [VIGC v1](https://arxiv.org/html/2308.12714v1) Methods Fig. 2 为共享网络的不同输入及句级图像重读。Tables 1–3 用来区分常量数据替换、追加数据和下游切片退步；不能由合成数据下游对比认证逐图无幻觉。#310 InverseSR 仍只作领域应用排除样本。
- Qwen [fixeval 实际 patch](https://github.com/QwenLM/Qwen/commit/4864f7b27849398c975be8ea06024f0e313fc7f4.patch)与 `96d10ebc9c6c170d294f2014f1b6926c9e80c95b` 合入成对。本日 GitHub 结构化主线 10 个显示项、7 个窗内；同事件的合入和被合提交去重，另有五个 README。ChatGLM2 `a4b197f` 窗内 13:24:19Z，只改中英文 README 中同一第三方 BM1684X 数字（3→5），未附模型/精度/输入输出/batch 测试，不采作速度或兼容证明。Moonshot `master 4501715f7ca5…` 和 ERNIE `release/v1.5 c5d8c03cfcb5…` 在本日独立实取均 200、有效 ref、无分组、无续页；不是机构全档。
- llama.cpp `master 3f4c934b9534…` 本日实取 25 显示/18 窗内、无下一页。[#1087 `6bbc598`](https://github.com/ggml-org/llama.cpp/commit/6bbc598.patch)新增 HIP 构建和 rocBLAS/hipBLAS 的后端选择，不由编译路径推出 GPU 兼容矩阵或性能。[#2760 `3f460a2`](https://github.com/ggml-org/llama.cpp/commit/3f460a2.patch)把 CUDA NeoX mode 2 的缺口落实为 kernel 与 dispatch；[#2773 `12e2e33`](https://github.com/ggml-org/llama.cpp/commit/12e2e33.patch)让 HF 的 `rope_theta` 写到导出产物，不是新位置算法。[#2267 `c82742a`](https://github.com/ggml-org/llama.cpp/commit/c82742a.patch)为搜索接口和共前缀 callback，仍需核 KV 状态和 beam 参数，不能只凭示例定採用。三个猜测的 `master-<短 SHA>` release 页面 404，仅表示这些 tag 未找到，不能否定实际合入；继续用具名 PR 合入事件或含该提交的 release API 确认。

## 原榜小批的确版定位与下一读点

- [本日榜](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new)第二次实取 504 对条目；v1 题摘已复取。#2 [FedDAT](https://arxiv.org/abs/2308.12305v1)的进一步判断是多模态异构客户端双 adapter teacher 与互蒸馏能否支撑同通信或相同本地成本的设计分工；#55 [Selective Parameter Finetuning](https://arxiv.org/abs/2308.12462v1)要看层定位/重要参数两轴消融与非目标保持，不以少量更新即断能力保持。两项有潜在贡献，未签入选。
- #92 [CALM](https://arxiv.org/abs/2308.12539v1)看轻微模板扰动的敏感性对照，不按 78,400 个样例规模准入；#110 [Retriever–LLM integration](https://arxiv.org/abs/2308.12574v1)的潜在反证是 top-k 有正确 passage 仍答 unknown，下一读点是四种融合的输入与 token/call 预算及弃答分母；#164 [SayCanPay](https://arxiv.org/abs/2308.12682v1)要分别核可行性、长期 payoff 与搜索宽度；#176 [无需闭源 teacher 的指令制数](https://arxiv.org/abs/2308.12711v1)待核两个制数改动各自的实际收益及是否同学生、同生成／评估预算，不以来源可用性单独授质量结论。这四项保留定点、尚未完成证据审阅。
- #242 [Easy attention](https://arxiv.org/abs/2308.12874v1)不是 ViT 或 LLM 去 softmax：它把内容相关 score 换成训练学习的 score，摘要只说明混沌动力系统的重建/预测。使用范围外数据不是唯一排除理由；本 v1 没有向变长度、内容依赖的语言／视觉注意力迁移的设计或对照，不列本窗候选。
- 检查本窗 exact 合入事件：[NeoX #2760](https://github.com/ggml-org/llama.cpp/pull/2760#event-10190647241) 08:55:59Z，且 PR 当时还把 Falcon KV offload 问题留给 #2779，不能说 Falcon CUDA 支持全闭；[HF RoPE scaling #2772](https://github.com/ggml-org/llama.cpp/pull/2772#event-10193846739) 14:41:53Z、[基频 #2773](https://github.com/ggml-org/llama.cpp/pull/2773#event-10192354140) 12:08:53Z 分开 scale 与 base；[beam #2267](https://github.com/ggml-org/llama.cpp/pull/2267#event-10194211699) 15:18:49Z。#1087 有当日主线与原 patch，仍待具名发布；不从 404 猜 release 终态。

## 作者续查：当窗处置

2026-12-16 北京 17:07。续读者为作者，不沿用或代填独立回执；初查条目与此次实际处置分开。

- 实取 [原榜](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new)并按锚点还原 504 对 `dt/dd`，三栏同为 Fri, 25 Aug 23。只关闭已排队的主题，New #2/#55/#92/#110/#164/#176 的题摘及 §§、图表正反证已进入日报 §3–4，#242 保持排除。Cross #310 仍为域外方法应用，不把标题中的 diffusion 误作模型机制。New #278 与 [Meta 08-24 正文](https://ai.meta.com/research/publications/code-llama-open-foundation-models-for-code/)及[前日记录](../../25/README.md#code-llama-2023-首发)是同一首发家族，原榜上架不使前日 FIM、长输入和评估再计一次；本日转换提交另算 llama.cpp 源码事件。
- Replacement #359 AQuant v3、#450 DoReMi v2：v2/v3 及 v1/v2 正文对读后保留实际位宽更正与自动约束生成差额，证据和限制在 §4。#489 [SeamlessM4T v1](https://arxiv.org/pdf/2308.11596v1)/[v2](https://arxiv.org/pdf/2308.11596v2) 去版本页眉后导出正文 token 一致，不双计 [Meta 08-22 首发](https://ai.meta.com/blog/seamless-m4t)。#490 [Halo v1](https://arxiv.org/pdf/2308.11764v1)/[v2](https://arxiv.org/pdf/2308.11764v2) 增一些动机、问答覆盖措辞和移脚注，检测流程、表格数值及训练边界未见实质差额。#503 [CLIPN v1](https://arxiv.org/pdf/2308.12213v1)/[v2](https://arxiv.org/pdf/2308.12213v2) 去版本页眉后导出正文 token 一致。三项只关闭本次修订，不断言两版文件逐字节或图像相同。
- #436 [PromptBench v3](https://arxiv.org/abs/2306.04528v3) 对 [v2 摘要/版本说明](https://arxiv.org/abs/2306.04528v2)：v3 注明增加实验和相关文献，粗粒度任务、数据集与主张不变；不能由摘要相同断言无实质变化。仅取防御证据范围，未打开操作性方法、代码或样本。当前不采正面结论；只有带出处的 v3 新防御对照、明确评估条件及相对 v2 差异才重开该判断，不要求攻击原件。

### Qwen-VL 发布与实现分账

- New #288 的 v1 与 08-22 晚间 [base `492f418`](https://huggingface.co/Qwen/Qwen-VL/tree/492f41828af190731e23651b7e29337dabbdd39a)、[chat `7ce5bb5`](https://huggingface.co/Qwen/Qwen-VL-Chat/tree/7ce5bb5dbf49224b5e4360d86f4ab30e15f426de)的 README、config、visual.py 对读：旧卡已给 448、约 1.5B、跨注意力结构和主要评估，旧制品已有 2D 位置的单层 resampler；v1 新增的是分阶段冻结与解冻、真实数据人口/packing/目标和附录参数，未移动 08-22 的制品归属。模型卡的约 1.5B 与技术报告 1.4B 清洗池、约 1.5B 消费样本分开。
- [Base 历史](https://huggingface.co/api/models/Qwen/Qwen-VL/commits/main) 33 条可见、本窗 3；[Chat 历史](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main) 50 条可见、本窗 2。08-25 base [`7a14bfd`](https://huggingface.co/Qwen/Qwen-VL/commit/7a14bfd72ced063664ed7aebd8c95d5a62cfdf3d)修多模态标签内字符串/字节解码；[`e64b09e`](https://huggingface.co/Qwen/Qwen-VL/commit/e64b09ec89f3e130c1fd37df0e8a6b3b2479b992)纠正 base `chat_format` 从 chatml 到 raw；[`19a0f75`](https://huggingface.co/Qwen/Qwen-VL/commit/19a0f7584cb56ae1ec2dcdcdf967d551017cbc6a)只修对应断言文案的模型名。Chat [`ec221e8`](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/ec221e8059e63df2b127043533b6e5b5feaeda27)题为 tokenizer 修复；[`548275c`](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/548275c8b99de56dec203c0e793be18e030f2f4c)确版 `top_p` 0.4→0.3。未从五个可见提交发现新权重，不把生成默认值或 parser 变化说成重新训练或分数改善。

### llama.cpp 源码与二进制分账

- 官方 PR JSON 返回 `merged_at` 和 `merge_commit_sha`：[#1087](https://api.github.com/repos/ggml-org/llama.cpp/pulls/1087) 09:09:42Z [`6bbc598`](https://github.com/ggml-org/llama.cpp/commit/6bbc598a632560cb45dd2c51ad403bda8723b629.patch)，[#2760](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2760) 08:55:59Z [`3f460a2`](https://github.com/ggml-org/llama.cpp/commit/3f460a2b723c8b936ac29ecfd02f244b3adeba55.patch)。前者 CMake/Make/容器到 HIP 路线且需库和设备架构支持，后者 CUDA mode 2 的 FP32 kernel/dispatch；不据当前 release 回推历史支持，Falcon KV offload 另案。
- [#2772 `28b2c996`](https://github.com/ggml-org/llama.cpp/commit/28b2c996ca0ab90a5669946084f13443ec98e241.patch)只从 HF linear `rope_scaling.factor` 进 GGUF；[#2773 `12e2e33`](https://github.com/ggml-org/llama.cpp/commit/12e2e33a977af73e75885eeee91c5575a77f4e5f.patch)处理 `rope_theta`；[#2267 `c82742a`](https://github.com/ggml-org/llama.cpp/commit/c82742ac9cd96fd34aa961978805c1d8a361d589.patch)提供 `llama_beam_search`、共同前缀回调、server 和例程；这些公开合入日期见上文原始事件。没有基准复现、不同卡的执行验证或当日发布资产。
- 原查猜测 tag 404，续查 `commits/<sha>/check-runs`、`git/matching-refs/tags/master-6bbc598` 和 `actions/runs?created=2023-08-25&branch=master` 被 GitHub REST 403 限流。同期源码事件已证实；仅在找到同窗官方 tag→commit、release `published_at` 或构建资产时重开二进制归属，不据错误响应断言没有 release。

### 机构源切片与恢复边界

- OpenAI 复取 RSS 1,470 个时间字段，半开窗无条，最近为北京 08-24 Scale 微调合作与 08-28 Enterprise，修正旧正文中的相邻日期描述。Anthropic [Newsroom](https://www.anthropic.com/news?subjects=alignment)日期段从 08-23 Claude 2 on Bedrock 跳至 09-07 Claude Pro，未见 08-25 条目；不能代 Research 日档。Google [08 月 Blog](https://research.google/blog/2023/08/)在 08-24/28 间唯一条为 [Perception Fairness](https://research.google/blog/responsible-ai-at-google-research-perception-fairness/)，正文图注明示意、无新的定量对照；其 [肤色标注工作](https://research.google/blog/consensus-and-subjectivity-of-skin-tone-annotation-for-ml-fairness/)和 [Open Images 人群标注](https://research.google/blog/a-step-toward-more-inclusive-people-annotations-in-the-open-images-extended-dataset/)是具名例，不计新指标。DeepMind p9 在 08-22/31 之间无该日，不能代 Google Publications。
- Wayback CDX `matchType=exact`、`from=20230824&to=20230827`、`filter=statuscode:200`：Anthropic Research/News，`research.google/pubs/` 与 `research.google/publications/`、`ai.google/research/pubs/`，`www.deepseek.com/`、`platform.kimi.com/blog`、`www.zhipuai.cn/zh/research`、Seed `/en/research` 与 `/en/blog`、ERNIE `/blog/zh/` 与 `research.baidu.com/Blog`、MiniMax 英中文域 `/blog`，以及 arXiv `/list/stat.ML/new` 均 HTTP 200 `[]`。这些是查询边界，不是发布阴性；等具名当窗作者材料或相应日档，而非重做全站。
- Seed 前端 US 2023 type 1 已读到论文切片 11/11；续取 type 2 成功，`total=0`、`has_more=false`，只界定当前接口返回，兼记其旧博客入口无归档。百度千帆官方日志的 08-25 项是 ERNIE-Lite-8K-0725 的 SFT+LoRA 开放和私有资源池，不披露新的算法、训练条件对照或性能。Moonshot/Z.ai/DeepSeek/MiniMax 各项目与历史机构研究入口分别记，不从空 ref 推机构全局。
- [sophgo/ChatGLM2-TPU 有效 master 当窗](https://github.com/sophgo/ChatGLM2-TPU/commits/master/?since=2023-08-24T16%3A00%3A00Z&until=2023-08-25T16%3A00%3A00Z)补检 `currentOid=df75ea0940a8…`、`commitGroups=[]`、无续页。结合 ChatGLM2 本日补丁只能证明引用里的数字被改，不能证明当天 TPU 权重、部署或运行性能变化；出现确版原测或同日项目公告才重开该发布线索。

### stat.ML 切片

非作者复核重新对照 292 New／32 Cross／180 Replacement，stat.ML 交集 12 个 ID 已在 CS 原榜出现；Dr. DRL [2308.12445v1](https://arxiv.org/abs/2308.12445v1) 在 [New #47](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new#item47)，栏目日期 08-25。只补直接榜位，不迁日期、不把交集当独立修订榜。

[stat.ML 月榜](https://arxiv.org/list/stat.ML/2023-08?skip=0&show=500)一次读到 283 个唯一 ID；[窄窗 DOI 登记](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2308.*+AND+registered%3A%5B2023-08-24T16%3A00%3A00Z+TO+2023-08-25T15%3A59%3A59Z%5D&page%5Bsize%5D=1000) 682 条、单页，交集 12；月榜与登记不是独立修订公告。

- 补检入选并与 CS 去重的 [MARG-CTRL #100](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new#item100)、[FM+V-IP #105](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new#item105)、[Single-shot Bayesian #208](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new#item208) 均在 New；对应 `arxiv.content/findable` 登记为 01:11:41Z、01:11:54Z、01:17:07Z。第三篇和 [2007.03293](https://arxiv.org/abs/2007.03293v1) 的重合已对读，只取卷积/分类与采样、集成的新增对照。`2308.12445v1` 用日期组合：唯一提交 08-23 21:55:20Z（周三 17:55 EDT，过 14:00），最早周四 20:00 EDT → 08-25 00:00Z；[同 ID DOI](https://api.datacite.org/dois/10.48550/arxiv.2308.12445) `arxiv.content/findable` 的登记为 08-25 01:09:07.000Z，整个区间在北京 08-25。没有把登记当公告时刻。
- Geodesic #156 的同名 [ICLR 2023 Tiny Paper 正文](https://openreview.net/pdf?id=cFtt9fU7YB6)已经公开相同 Fisher-Rao 路径与低损失对照，arXiv 补档不重计。[`2308.12820v1`](https://arxiv.org/abs/2308.12820v1) 对用户可改经济/就业特征的可达集做判决可申诉性验证，保留原范围，不移作模型服务或工具执行保障；其余标题切片为低计数时序、推荐、bandit/电信、语言工具包或量子统计学习，无本项目具名增量，不进入逐篇深审。stat.ML 原日榜仍缺，收到同期带分栏原件或具名版本公告才补查对应切片。
