# 2023-08-15 Daily：发现与筛选

执行时间 2026-12-16T10:22:13+08:00，只取北京时间 2023-08-14，即 UTC `[2023-08-13T16:00:00Z, 2023-08-14T16:00:00Z)`。无已验收当日正文或既有候选可继承；不恢复其他日期，不扫描周源。

## arXiv 官方依据与停止点

[同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[8 月延期原公告](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)；[CS 榜 CDX 日切片](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230813&to=20230815&output=json&filter=statuscode:200&fl=timestamp,digest)。[08-14 原榜](https://web.archive.org/web/20230814095054id_/https://arxiv.org/list/cs/new)三段均标 08-14，原榜 1–418/418 单页。已取三项主题首批和同榜排除对照，未按宽榜全量派工。

应用清单十二分类约束，用题摘提取训练/函数保持、语言模型服务、Agent、生成/多模态、并行编译和 RAG；该批 New 1–205、Cross 206–236、Replacements 237–418。三个首发均按 exact v1 的 arXiv history + 同账号 findable DOI 登记上界验证：[#71](https://api.datacite.org/dois/10.48550/arXiv.2308.05960) 01:02:39Z、[#146](https://api.datacite.org/dois/10.48550/arXiv.2308.06103) 01:05:59Z、[#203](https://api.datacite.org/dois/10.48550/arXiv.2308.06259) 01:09:38Z，均为 08-14。对应 v1 提交为 08-11 06:37:54、12:27:22、17:47:54 UTC，皆早于美东当日 14:00 门槛；最早公告 08-14 00:00Z，区间均在北京 08-14。另有当窗原榜，登记字段不是实际公告时刻。

## 具名筛选及复核样本

- 拟入：#71 BOLAA、#146 Composable Expansions、#203 Instruction Backtranslation。排除样本：[#100 Telecom](https://arxiv.org/abs/2308.06013v1)读完整摘要，为领域应用展望与用例，不改变训练／推理／Agent 的选择。Meta 的 MH-SSM 和 MCAT 不按再收录重计，需出现实质版本差异才重开。
- 余量：首段 #15、#36、#108、#132、#169、#179、#185；修订先核 #295 RT-1、#343 扩散 scheduler、#352 Fundamentals 和 #410 中文模型评价的 exact replacement，再决定是否重要。尚未将编号当候选或整日覆盖。

## 机构和按需入口

实际启用正文 §2 的入口：OpenAI RSS 按 `pubDate` 转北京时间比较半开区间；Seed 接口以 `x-tt-locale: US` 取得 `total=11, has_more=false`；Meta 仅读出版第 25 页同窗附近条目。GitHub REST 403 改用公开 GitHub HTML 的 commitGroups，依据 `committedDate` 过滤显示时区，后续以有日期的发布／合入确认公开事件。Meta 两篇的较早原文与会议目录是同一家族；个别会议版差异只有确认实质变化才重开。Qwen、llama.cpp 的跨日显示值只作为题名线索；Qwen #184/#185 合并证据不与同标题的早期 commit 混作当窗。

从[报告 §5](../../15/README.md#5-缺口与下一步)继续。

- 已对读 #184、#185 明确合入记录：UTC 分别为 08-15 03:26:26 和 09:55:24，均不属于本窗。早期普通 commit / PR 草案只在确有不同公开事件时再核，不能重复记已合入制品。
- llama.cpp 主线事件已定位：[语法转换 #2588](https://github.com/ggml-org/llama.cpp/pull/2588#event-10082913605) 08-14 07:16:55Z、[UI 缺省语法 #2604](https://github.com/ggml-org/llama.cpp/pull/2604#event-10083633464) 08:20:17Z、[MMQ 特化 #2596](https://github.com/ggml-org/llama.cpp/pull/2596#event-10083854229) 08:41:23Z、[Metal 初始化失败 #2573](https://github.com/ggml-org/llama.cpp/pull/2573#event-10086809003) 13:37:40Z。#2588 将有限 JSON Schema 翻译成已有 grammar 再交给服务，#2604 改同一 UI 集成的默认值；#2596 改 Q4_K/Q5_K 的实现与 launch bounds，不能说证明端到端加速；#2573 将部分初始化失败从退出进程改成返回空指针，不能凭此说调用方已安全回退。三个方向分别核确版、归并与贡献，不能据四个 PR 就宣称当天四家族。

## 确版补查

- 作者侧已检查 [LongForm v1](https://arxiv.org/abs/2304.08460v1) 与 [本窗 #203 v1 §2.3、§3.3、§4.3](https://arxiv.org/html/2308.06259v1#S2.SS3)：上一轮的答文反推不是原创差额，本篇明确做了未筛选、分档、迭代及人标开发切片，保留迭代筛选的窄命题而非宣布合成文本普遍优越。#146 仍核 RMSNorm/扩维初始化与续训外推，#71 仍核 WebShop 同模型行及环境差异。[#132 exact v1](https://arxiv.org/abs/2308.06077v1)和 [#169 exact v1](https://arxiv.org/abs/2308.06160v1)回读题摘，分别定点续 router 预估的隐性开销与标签生成是否有独立反侧，目前不计候选。
- 定点回读 llama.cpp release 页面实际发布时间（均为 08-14 UTC）：[#2588 `master-5517d6e`](https://github.com/ggml-org/llama.cpp/releases/tag/master-5517d6e) 07:50:46Z，[#2604 `master-2feb893`](https://github.com/ggml-org/llama.cpp/releases/tag/master-2feb893) 08:49:32Z，[#2596 `master-1cd06fa`](https://github.com/ggml-org/llama.cpp/releases/tag/master-1cd06fa) 09:19:47Z，[#2573 `master-d783f79`](https://github.com/ggml-org/llama.cpp/releases/tag/master-d783f79) 14:27:42Z；均落窗而非 PR 合入时刻。[#2524 `master-d75561d`](https://github.com/ggml-org/llama.cpp/releases/tag/master-d75561d) 14:19:48Z 只是 server 接出现有 NUMA 入口，不分一新候选；同窗 #2592/#2610 是 Windows 兼容和签名线索，未计项目机制新项。
- 对照 #2588 的 [确版 converter](https://github.com/ggml-org/llama.cpp/blob/5517d6e69214cdead000a76983b9fe175c3f8329/examples/server/public/json-schema-to-grammar.mjs) 与 [#2604](https://github.com/ggml-org/llama.cpp/pull/2604/files)：分别是把受限 schema 接到语法生成和将 UI 空值恢复为无默认约束，不证明全部 JSON Schema 语义或输出任务正确。[#2596 补丁](https://github.com/ggml-org/llama.cpp/pull/2596/files)限 CUDA 量化点积/launch 配置重排，未作实测。[#2573 补丁](https://github.com/ggml-org/llama.cpp/pull/2573/files)三处 Metal 库初始化失败改返回空指针，`llama_new_context_with_model` 的对应分支记录错误、释放外层 `ctx` 并返回空指针；不声称跑了断连/故障、CPU fallback 或全路径泄漏检查。一家族的三条变更边界交叉校准，不先计入独立验收。

## 续核原榜与确版归并

2026-12-16 15:35 BJT 回取同一 [官方 CS 榜同期回放](https://web.archive.org/web/20230814095054id_/https://arxiv.org/list/cs/new)：HTTP 200、804874 bytes、SHA-256 `affd9eb8ab3e28659753713df052c5d3a4623d0f9b807d8cd25d5770835a588e`。按 DOM 的 `dt/dd` 成对取身份和题摘，核 New 205、Cross 31、Replace 182；三段当期标签仍为 Mon, 14 Aug 23，末行 418/418。题名先按模型训练、上下文与推理、Agent、生成控制、系统与评测的机制同义词选择，再定点读模糊题名；未把术语命中自动变成候选或全学科证明。

- 新增 New #108 [Masked-Attention](https://arxiv.org/html/2308.06027v1)、#132 [CELMOC](https://arxiv.org/html/2308.06077v1)、#139 [EWA](https://arxiv.org/html/2308.06093v1)、#169 [DatasetDM](https://arxiv.org/html/2308.06160v1)、#179 [DIG In](https://arxiv.org/html/2308.06198v1)。以官方 New 栏固定日期、以 v1 正文固定贡献。分别保留掩码和质量/时间反侧、估价和未路由计错、训练随机分支与推理稠密、真标签读出与跨域反退、参照集与 CLIP 构念限制。#203、#146、#71 的作者侧回读已补到日报 §4。
- 早期线索 #15 [Encode-Store-Retrieve v1](https://arxiv.org/abs/2308.05822v1) 的题摘是现成视频语言编码、向量存储和查询的应用组合，不改变索引或记忆提交；#36 [PIPPA v1](https://arxiv.org/abs/2308.05884v1) 是采集角色扮演对话集，未给能改变构数策略的控制对照。不以 BLEU、人评分或语料体量代入选。#100 Telecom 仍为范围排除。
- Replace #295 [RT-1 v1](https://arxiv.org/pdf/2212.06817v1)／[v2](https://arxiv.org/pdf/2212.06817v2) 抽取后的主文、实验和附录文本相同，除了版头仅把项目链接改为 `robotics-transformer1.github.io`；不重记控制机制。#343 [OLSS v1](https://arxiv.org/pdf/2305.14677v1)／[v2](https://arxiv.org/pdf/2305.14677v2) 已对照 §§3、4.1–4.2、两表的 SD/SD2 和闭域口径：线性系数/路径、相同步数 FID 和 A100 速度曲线在 v1 已有，排除重计。#352 [Diffusion Fundamentals v1](https://arxiv.org/pdf/2306.04542v1)／[v2](https://arxiv.org/pdf/2306.04542v2) 核 §§3–6；分过程／采样／加速框架已有，§6.5 扩写社会影响与文献，不提供新的可验证控制、部署凭据或明确纠错。#410 [CG-Eval v1](https://arxiv.org/pdf/2308.04823v1)／[v2](https://arxiv.org/pdf/2308.04823v2) 的 §2 添加题集和代码地址；滑窗编码、榜单、分数与流程未见实质变化，未把换链当新评测机制。
- Replace #358 [v1](https://arxiv.org/pdf/2306.09927v1)／[v2](https://arxiv.org/pdf/2306.09927v2) 的本窗差额是 §4.3 Figure 1 和 App E 的 GPT-2 结构证据；旧版 §4.3 到单层 LSA 对变协方差的限制即止。不采用后版，也不把当前站点的 v3 勘误说明归在 v2。#402 [Dynamic Token Routing v1](https://arxiv.org/pdf/2308.03409v1)／[v2](https://arxiv.org/pdf/2308.03409v2) 主要变化在检测／分割说明及检测参考行；路由和论文所提主模型对照并非新方案。只保留此修订检查，不把它算成扩池。
- 此轮追踪的 #58、#115、#185、#205、#317、#321 与 Cross 主题样本已在下节接续；不以本节早先队列当未做。

### 日频入口续查

- [Anthropic 研究回放](https://web.archive.org/web/20230815154338id_/https://www.anthropic.com/research)返回的是 gzip 原件，解压后有 22 张带日期的静态 Research 卡。最新卡 Influence Functions 标 Aug 8、随后两条 Jul 18，最末 Dec 1, 2021；未见续页。抓取时间 08-15 15:43:38Z 在窗外，能说明近邻目录实际可见范围，不能当成 08-14 抓取或全站零发布。
- 逐入口精确 CDX `from=20230813&to=20230815&matchType=exact&filter=statuscode:200&output=json` 实取 200 `[]`：`research.google/pubs/`、`www.deepseek.com/`、`moonshot.cn/`、`www.zhipuai.cn/zh/research`、`seed.bytedance.com/en/research`、`ernie.baidu.com/blog/zh/`、`www.minimax.io/blog`。以上是所查路径无回放；Seed 的实取现代论文切片与其它 §2 替代档分别保留。
- 本窗 GitHub HTML 嵌入 JSON 的四条实际默认分支均有非空 `currentOid`、空 `commitGroups`、`hasNextPage=false`：Moonshot `master` → `4501715f7ca5`，ERNIE `release/v1.5` → `c5d8c03cfcb5`，ChatGLM2 `main` → `cb8e8b43c095`，DeepSeek-Coder `main` → `2f9fd85927c6`。限各具名分支和本日 UTC 半开区间，不把 branch tip 当历史部署时刻。
- Qwen 的窗内 PR 是真实公开线索而不只提交时钟：[#184 timeline](https://github.com/QwenLM/Qwen/pull/184) 08-13 17:00:18Z，[#185 timeline](https://github.com/QwenLM/Qwen/pull/185) 08-14 07:06:47Z，后者作者 07:17:42Z 已分别列出零样本列表/字符串及标签索引两点。[#184 patch](https://github.com/QwenLM/Qwen/pull/184.patch)在旧 README 增 CMMLU 分数栏和配套脚本，无新评分参照、机制或配平；不入池。[#185 两 patch](https://github.com/QwenLM/Qwen/pull/185.patch)第一笔 `bff91b3`同时改空前缀和末 token 索引，次日 `543ffaf`撤回后者、保留空串。窗内仅记录草案和未采用的标签索引，不改已归档 [08-15 主线纠错](../../16/README.md#qwen-c-eval-185-主线纠错)事件，不拿五样本成绩替零样本修复验证。

### 窄题摘与 Cross 收口

- New #58 [LittleMu v1 §§3.2–3.3、4 / Tables 3–4](https://arxiv.org/html/2308.05935v1#S4) 是既有教学助手的异构检索加面向课程的实例提示。作者版对照同时换底座、接口和生成例，未分离特定检索/提示选择；上线用户量不构成这项差额的受控结果。#115 DiffTPT、#185 HoT、#205 EMMS 在对应确版有同论文的部署代价、组件退步或参照改变，收入正文；不把 #58 的领域应用效果凑数，不把三篇入选的代理指标当作生产效果。
- Cross 的 206–236 标题作限定主题查漏。完整题摘复核 #207 [Cache Content Placement](https://arxiv.org/abs/2308.05591v1)（是 LEO 网络内容、不涉及模型状态缓存）、#208 [Time-series-Transformers](https://arxiv.org/abs/2308.05749v1)（结晶任务预测、不改大模型时序或训练）、#212 [OrcoDCS](https://arxiv.org/abs/2308.05757v1)（无线传感重建的专用自编码器）、#221 [Zero-shot SAM annotation](https://arxiv.org/abs/2308.05785v1)（病理 box-to-mask 应用，不改模型或通用标注验证）、#229 [Learned Point Cloud Compression](https://arxiv.org/abs/2308.05959v1)（PointNet 给单任务分类的编解码率/精度，不支撑多模态模型执行接口）、#236 [ChatGPT Portfolio Selection](https://arxiv.org/abs/2308.06260v1)（现成模型提名投资标的，不改变 Agent 机制）；均未找出准入差额。不声称所有 Cross 全文已核。榜单同一 ID 只计一次。
- Replace #317 [ZSCL v1](https://arxiv.org/pdf/2303.06628v1)／[v2](https://arxiv.org/pdf/2303.06628v2)：旧版已有特征蒸馏、权重整合与两种 MTIL 顺序的 quantitative 对照；v2 §5 的 Figure 5 新增 Aircraft 同次 t-SNE 及距离/精度例证，不能隔离机制、单因素反转结论或推出完整表示保持。#321 [DiffuMask v1](https://arxiv.org/pdf/2303.11681v1)／[v2](https://arxiv.org/pdf/2303.11681v2)：跨注意图、自适应阈值和噪声检查在 v1 §§3–4 已有；v2 重排 ADE20K、域泛化和 mask 质控表，关键本窗比较中的 ADE20K 69.6 和跨域 69.5/59.4 沿用旧支点，不重报或把后版拿来证明 #169 的原始对照。
- llama.cpp 当日 release 用五个发布页时钟、三个相关分支补丁。复读 #2588 确版 converter 中 object `required` 是 TODO、实际遍历全部 declared properties，说明不是完整 schema；#2604 只改同 UI 的默认表示；#2573 对应三支错误返回和一处外层释放。主链按同家族收接口与纠错，#2596 只关局部 CUDA 调整、#2524 只关既有 NUMA 接线，余兼容/签名不入池。未跑后端或模型。

作者侧按当窗主题停止。13 个拟入选家族、两处 Books 拟议差额以及来源边界可交独立复核；未通过的外部入口与恢复条件仍见日报 §2、§5；无独立准入、POST 或整日签收。
