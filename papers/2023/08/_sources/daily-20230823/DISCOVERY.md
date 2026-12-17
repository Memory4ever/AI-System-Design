# 2023-08-23 Daily：发现与筛选

执行时间 2026-12-16T10:40:28+08:00，只取北京时间 2023-08-22，即 UTC `[2023-08-21T16:00:00Z, 2023-08-22T16:00:00Z)`。无已验收当日正文或既有候选可继承；不恢复其他日期，不扫描周源。

## arXiv 官方依据与停止点

[同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[8 月延期原公告](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)；[CS 榜 CDX 日切片](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230821&to=20230823&output=json&filter=statuscode:200&fl=timestamp,digest)。同窗 CS 原榜 CDX 没有直接捕获，按十二分类的机器主题索引得到 45、42、7 个命中，单页止、合并 89 个 DOI。只用 date+版本组合确认具名 v1，不能证明整个日榜或修订覆盖。

注册时间筛选 [2023-08-21T16:00:00Z, 2023-08-22T16:00:00Z)，client-id=arxiv.content，subjects.subject 为清单 12 分类。分别对 titles.title OR descriptions.description 查询 LLM（language model/foundation model/in-context learning/agent/retrieval augmented）、MM（diffusion model/text-to-image/vision-language/multimodal/world model）、SYS（quantization/distributed training/compiler/GPU kernel/model serving），page[size]=100，三组均 1/1 页。ExpeL v1 提交 08-20 03:03:34Z，周末入件按日程最早公告 08-22 00:00Z；[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.10144)登记 08-22 02:01:20Z，整个区间在本窗。FineQuant v1 提交是 08-16 23:57:41Z，经延期最早可能北京 08-21，登记 08-22 01:51:16Z；跨日不可直接靠组合落窗，等待同版作者公告或原榜。SeamlessM4T 的论文 v1 提交时间不能覆盖作者发布正文/制品的 08-22 事件。

## 具名筛选及复核样本

- 首拟 GGUF beta、ExpeL v1、SeamlessM4T 首发。排除对照：Google Language to Rewards 是旧稿的同主题博客发布，确认新评估/方法才重新审；百度千帆 08-22 的功能列表不支持训练机制创新，具体 Prompt Tuning 边界以下文日源补检为准。OpenAI 的训练及质量宣传仍不收；初筛未采用的接口兼容性差额已在[续跑记录](#作者续跑六项确版与合同差额)定点改判。
- 后续精确题摘优先 2308.10248 Activation Engineering、2308.10848 AgentVerse、2308.10901 Structured World Models、2308.10524 Dataset Quantization、2308.09775 Long-range Multimodal Pretraining。保留 FineQuant 日期缺口，不用索引日期挪候选归属。

## 机构和按需入口

实际启用正文 §2 的入口：OpenAI RSS 按 `pubDate` 转北京时间比较半开区间；Seed 接口以 `x-tt-locale: US` 取得 `total=11, has_more=false`；Meta 仅读出版第 25 页同窗附近条目。GitHub REST 403 改用公开 GitHub HTML 的 commitGroups，依据 `committedDate` 过滤显示时区，后续以有日期的发布／合入确认公开事件。OpenAI RSS 08-22 15:00+08:00 明确落窗；[Fine-tuning and API updates](https://openai.com/index/gpt-3-5-turbo-fine-tuning-and-api-updates/)有行为与部署范围但不证明其模型训练细节。百度千帆平台 2023 年 8 月档的 08-22 行含评估、LoRA/P-tuning 周边和 Llama 2 服务，按项目 scope 分开；未恢复完整研究目录。

从[报告 §5](../../23/README.md#5-缺口与下一步)继续。

## 作者补证与时窗封口

- 复取 [GGUF beta release](https://github.com/ggml-org/llama.cpp/releases/tag/master-6381d4e)，发布 HTML 08-21 20:42:53Z，主线提交 20:07:43Z，均北京 08-22；不使用后来的验签时间。[GGUF 确版](https://github.com/ggml-org/llama.cpp/commit/6381d4e110bd0ec02843a60bbeb8b6fc37a9ace9.patch)含实际表类型、转换与 loader 变化。[#2698 固定补丁](https://github.com/ggml-org/llama.cpp/commit/930523c8e.patch)事件 UTC 08-22 00:01:34，仅修 Byte token 十六进制双位表示；另核 #2699（06:18:40Z）、#2684（13:25:19Z）、#2713（14:03:12Z），用途分别为可见性、图内存分配和 embedding prompt 拆批。#2707 在 08-22 16:14:09Z，属于次北京自然日，不把其 PPL 混入本日报。#2709 08-22 11:22:08Z 尚须从同步 patch 分辨模型外围算子与有实际路径的 CUDA 变化。
- [Qwen 英文 6446fe0](https://github.com/QwenLM/Qwen/commit/6446fe043.patch)及 [中文 a998547](https://github.com/QwenLM/Qwen/commit/a99854740.patch)、[日文 ce5f0e1](https://github.com/QwenLM/Qwen/commit/ce5f0e18c.patch)当窗确版只触及 README 标签/措辞；英文 `In4` 改 `Int4`、峰值表数字不改。不重复计 08-21 制品或混入后两合入。
- [SeamlessM4T 当期官方日标博客](https://ai.meta.com/blog/seamless-m4t/)与 [Meta 技术页](https://ai.meta.com/research/publications/seamless-m4t/)都可读；后者摘要明确 into-English 的 BLEU/ASR-BLEU 两种级联对比分量，前者披露 UnitY/语种覆盖。作者同页 470k 小时是待复建的未过滤对齐，406k 是技术摘要的训练混合量，非同一分母，不替换本段评价范围。
- 新增 [Dataset Quantization](https://arxiv.org/abs/2308.10524v1)：08-21 07:24:29Z 投稿、[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.10524)上界 08-22 02:10:16Z；[SWIM](https://arxiv.org/abs/2308.10901v1) 08-21 17:59:32Z 投稿（EDT 截止前 28 秒）、[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.10901)上界 08-22 02:19:11Z。二者周一常规最早公告 08-22 00:00Z，上界均 `arxiv.content/findable`，归本窗而非前一延期批。
- [Activation Addition](https://arxiv.org/abs/2308.10248v1)先核作者同期材料与明确的受限对照；[AgentVerse](https://arxiv.org/abs/2308.10848v1)先核较早公开制品及是否有等预算控制；[长程电影表征](https://arxiv.org/abs/2308.09775v1)需核同一采样预算下音频/台词/长历史贡献。三份 v1 与同 DOI 均已复取，尚未据此加入。FineQuant 的真实日期缺口不由同组其余 v1 解决。

## 同期回放、早稿与待审差额

2026-12-16 15:47 BJT 复取 [CS recent](https://web.archive.org/web/20230822173715id_/https://arxiv.org/list/cs/recent) 和 [cs.CL recent](https://web.archive.org/web/20230822173903id_/https://arxiv.org/list/cs.CL/recent)，两份 HTTP 200 gzip，解压为原始目录。目录标题分别是 `Tue, 22 Aug 2023 (showing first 25 of 640 entries)`、`Tue, 22 Aug 2023 (showing first 25 of 77 entries)`。浏览期是次日北京时间，但用的是目录标签，不把抓取钟当公告；两页去重前各 25，AgentVerse/LatEval 同族合并。CS 第一组实见 SWIM、Giraffe、Can Language Models Learn to Listen?；CL 实见 RaLLe、Algorithm of Thoughts 等。该入口不是原 New/Cross/Replacement 分栏，后续页不可由第一页或显示总量推断。

- [AgentVerse 官方当日 README 差分](https://github.com/OpenBMB/AgentVerse/commit/47eaf52f8e08427edea5d32c017e70c8e5022984.patch)在 08-22 03:28:12Z 记当日论文；原行有五月启动和六月 demo。[11:53:17Z 的后续差分](https://github.com/OpenBMB/AgentVerse/commit/4b4c19808fde8bb513b729fc7bb8e8072183ca93.patch)换为 task-solving 分支指针，今取该分支路径未恢复历史树，不能用后来代码代 v1。论文同时有当期 CS/CL 和 [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.10848) `arxiv.content/findable` 登记 08-22 02:17:54Z；提交 08-21 16:47:11Z，常规下界 08-22 00:00Z。新增限任务循环和通信用对照，不计仓库、模拟和文章为三项。
- [ActAdd 同作者五月全文](https://www.lesswrong.com/posts/5spBue2z2tw4JuDCx/steering-gpt-2-xl-by-adding-an-activation-vector)已有提示对差分、层与强度扫描、困惑度和 token injection 对照。只保留本窗 [v1](https://arxiv.org/html/2308.10248v1)有的 ConceptNet 单 token P@K 和 GPT／OPT 额外推理时间曲线。v1 08-20 12:21:05Z 提交，[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.10248) `arxiv.content/findable` 登记 08-22 02:03:47Z，常规公告下界 08-22 00:00Z。在 §4 不把 v2–v5 的题名、行为和模型回填；与早稿对照的是新增评价，不迁五月归属。
- 电影稿 [2308.09775](https://arxiv.org/abs/2308.09775v1)提交 08-18 18:52:59Z，晚于周五 EDT 14:00 截止；由常规规则最早 08-22 00:00Z，[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.09775) `arxiv.content/findable` 登记 08-22 01:52:30Z，全区间在本窗。核 [v1](https://arxiv.org/html/2308.09775v1) 的模态分路、非等预算长度实验、音频零样本反证；后续 ICCV 正文不作早发表证据。
- [FineQuant v1](https://arxiv.org/abs/2308.09723v1) 未出现在两组各 25 条的可见页。CS `new` 原址及 `?skip=0&show=1000`、CL/LG/AI/CV/stat.ML `new`、LG/CV `recent`、CS `pastweek` 首三页/扩大页的 08-21～23 精确 CDX 均是 HTTP 200 空列表；再尝试前缀列表和旧 RSS 遇超时/TLS，不当有效空。[SciRate 具名条目](https://scirate.com/arxiv/2308.09723)将 v1 归到 08-22，可作为定点线索，不是官方公告；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2308.09723)上界和同期延期允许跨两个北京时间自然日。现不入池、不挪日期；仅同版作者/厂商具名发布日期、可核验当期官方榜条或发送原件到达时重开。

## 日源补检

- 实取当窗默认分支的 GitHub HTML JSON，非空 tip、`commitGroups=[]`、`hasNextPage=false`：Moonshot `master` `4501715f7ca5`；ERNIE `release/v1.5` `c5d8c03cfcb5`；ChatGLM2 `main` `cb8e8b43c095`；DeepSeek-Coder `main` `2f9fd85927c6`。这份检查仅针对 UTC `[2023-08-21T16:00:00Z,2023-08-22T16:00:00Z)` 指定分支，不外推全机构或生产部署。
- `from=20230821&to=20230823&matchType=exact&filter=statuscode:200&output=json` 复取 HTTP 200 `[]`：`www.anthropic.com/research`、`research.google/pubs/`、`www.deepseek.com/`、`moonshot.cn/`、`www.zhipuai.cn/zh/research`、`seed.bytedance.com/en/research`、`ernie.baidu.com/blog/zh/`、`www.minimax.io/blog`、`www.minimaxi.com/blog`（中文最后一次重取成功）。实查路径无回放，不是证明当天无技术发布。
- [Google 08-22 博客](https://research.google/blog/language-to-rewards-for-robotic-skill-synthesis/)的 reward translator→MJPC、模拟四足和机械臂例、交互重规划以及实机非抓取式推动已有 [六月 v1 §§3、4.5–4.6](https://arxiv.org/html/2306.08647v1#S4.SS6)，没有新的隔离对照或事实性能差额，作者博客与旧稿去重，不写部署通用结论。
- [百度千帆 2023 年 8 月变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 08-22 训练行确为 ERNIE-Lite-4K-0704 **Prompt Tuning**（只更新 prompt 参数），不能拿 08-25 的 8K SFT+LoRA 挪入。模型管理同日列裁判模型自动打分、BLOOMZ 压缩后的评估入口，服务行列 Prompt Tuning 发布、三套 Llama-2-Chat 调用；未给 scorer、裁判一致性、压缩对照或训练改法，不立候选。临近的 08-24 自动 prompt 优化也是窗外。产品表不替作者同期技术档。

## 两组 recent 的具名筛选和停止

两份 HTML 的 gzip 响应 SHA-256：CS `3664c77591db92e24d540112836b1451538f27e8abba10e32c87f587d2f5a4da`；CL `25a5a42f116cc29003c14966244e6af0db7702a04c8291c27cabf9d870a0c662`。两页以题名判显然范围外；模糊或可能相关的取足题摘，并只在机制、裁判身份、成本或日期有争点时读必要正文。

- 可见 CS 项：#2 SWIM 和 #23 AgentVerse 使用同日公告实据和已有证据；#5 [Can Language Models Learn to Listen? v1](https://arxiv.org/html/2308.10897v1)、#11 [Giraffe v1](https://arxiv.org/html/2308.10882v1)、#20 [LatEval v1](https://arxiv.org/html/2308.10855v1)收入正文，分别只留时间戳转录到动作码、位置外推实效和主持/答题消费分责。同页 #13 [Embedding Space v1](https://arxiv.org/html/2308.10874v1)回读 §§4–5，作者明示扩写旧框架；T5/Flan-T5 可视化不证层抽象一致，Fig. 10 合成向量替代完整输入在所有模型都未达到参照，但不能区分具体组合算法错误与共享表征假说。既有残差读写和非等价原则不因该视角重计。#1 CamP 是 NeRF 相机优化，#7 数据流异常是传统时序检测，#12 是跨领域元启发式应用汇总，未改变主线。
- 可见 CL 项：#1 LatEval、#2 AgentVerse 和 CS 同 ID 去重。#4 [指令鲁棒性 v1](https://arxiv.org/html/2308.10819v1)、#9 [SOS v1](https://arxiv.org/html/2308.10684v1)、#10 [RaLLe v1](https://arxiv.org/html/2308.10633v1)、#16 [MODE v1](https://arxiv.org/html/2308.10509v1)、#24 [Algorithm of Thoughts v1](https://arxiv.org/html/2308.10379v1)均用 08-22 的实际官方列表固定公告归属，技术只取对应各自 v1。指令鲁棒性保两种判分与量尺反侧，不收干扰制作或授权推断；SOS 保去偏多量尺反侧，非真实群体因果。
- CL 代表排除：#5 [Instruction Tuning Survey v1](https://arxiv.org/abs/2308.10792v1)整理配方／数据／限制，没有新的受控证据；#8 [WanJuan v1](https://arxiv.org/html/2308.10755v1)公布语言、交错图文与视频采集筛选和统计，未给采数据对照到下游收益的因果链；#15 [SeqGPT v1](https://arxiv.org/html/2308.10529v1)把任务归为二类接口并训练专用模型，但 §3 同作者指出 ChatGPT 的评分受输出格式失配干扰，不能据比分把两类指令接口认定为 NLU 改进；#23 [LibriSQA v1 §§2–4](https://arxiv.org/html/2308.10390v1#S2)的题和答案由转录生成并筛为只依赖文本，语音输入的交付不测试声学必需信息，未改变 Ch23 已有的转录/声学分责。#22 原有的跨阶段偏见排序排除继续有效；[FairBench v1](https://arxiv.org/html/2308.10397v1) 的裁判提示/温度对照独立改判入选，不沿用整篇排除。
- 术语主线仅在两份当期可见页及已有主题索引中收束；不可见部分不转成逐篇重建任务。恢复失败范围具体是 08-22 CS/CL 的非首屏、原始三栏、FineQuant 的具名公告；新原件到达只复点受影响命题。报告没有用近邻填内容、Catchup、后版或 08-23 的事件补数。

### 非论文事件的终点

- llama.cpp 主线 19 条，经提交时间转北京窗取 10 条，无续页。复读 [#2709 合入确版](https://github.com/ggml-org/llama.cpp/commit/ef3f333d3775600d1646a9fa249aca532d15fb89.patch)和[同树 llama.cpp](https://github.com/ggml-org/llama.cpp/blob/ef3f333d3775600d1646a9fa249aca532d15fb89/llama.cpp)：CUDA 部分确有 F32 `GGML_OP_ALIBI` 分派，但不在该消费者源码里硬补调用；SAM/SD 算子属 ggml 周边，未证语言模型路由改变。[#2688 确版](https://github.com/ggml-org/llama.cpp/commit/226255b44ef2c2794bfac48d101d35a9c2dbb965.patch)只有明确 null/缺省通向默认值，仍须非空类型有效。[#2695](https://github.com/ggml-org/llama.cpp/commit/8e4364f2af9cd5d57240f23e83c0e29bc068bc02.patch)除 help 和 Markdown 线程列外，实际还令 `llama-bench` 的默认模型路径由 .bin 换 .gguf，不改计时器，不证明两次实际加载同一版本；[#2670](https://github.com/ggml-org/llama.cpp/commit/1e3bc523d8053a77df3ac7126a84d0297ee97ef6.patch)是 aarch64 + CUDA 条件编译的 half 类型头文件兼容。另有删废旧脚本，不分新家族。#2707 等合入在北京 08-23，继续排除而不移日。
- [OpenAI 当日公告](https://openai.com/index/gpt-3-5-turbo-fine-tuning-and-api-updates/)的定价和狭窄任务上达 GPT-4 的宣传缺少可核验样本、评价条件和资源配平，不收为训练证据。任务 API／模型兼容差额则有确切原文，已在下面独立处置；不拿今天的接口文档或事后停用证明回填当日。

## 作者续跑：六项确版与合同差额

本轮按 [研究合同 §§2–6](../../../../../docs/RESEARCH_CONTRACT.md#2-收集与日期去重) 和 [报告合同 §§3–4](../../../../../docs/REPORT_CONTRACTS.md#3-报告只维护六部分)消费[原独立回执](REVIEW_ARCHIMEDES.md)，范围是 08-23 一天的六个具名点和三处实际修订。复对两份归档的 25＋25 条，去除 AgentVerse 和 LatEval 两个跨页重复，仍为 48 独立 ID；新证据只来自其中 CS #3/#9/#14、CL #13/#22 及 OpenAI 原公告。五篇论文均为直接可见的 08-22 官方组条目，另取各 v1 提交与同一 DOI，状态均为 `arxiv.content/findable`；下表 `registered` 只作上界旁证，不作公告钟。均在 08-21 周一 EDT 14:00 截止前收到，常规最早公告为 08-22 00:00Z；不属 08-17 延期组。未发现这五个精确 v1 的撤回提示，不用后版正文替换。

| 同期入口与精确 DOI | v1 提交（UTC，08-21） | DOI registered（UTC，08-22） | 原判断到本次准入的差分 |
| --- | --- | --- | --- |
| CS #3 [2308.10899](https://api.datacite.org/dois/10.48550/arXiv.2308.10899) | 17:59:10 | 02:19:08.000 | 不是只换头像题材：式 5–7 的纹理/几何梯度分路和图 8 的动画对应消融支持窄准入；保第 7 节模板外失效，Ch24 留作局部对照。 |
| CS #9 [2308.10888](https://api.datacite.org/dois/10.48550/arXiv.2308.10888) | 17:42:33 | 02:18:52.000 | 不是只把图像模型用于医疗：§3 图 3 与 C.3–4 的 ImageNet、Places-365 对照可用于下游更新范围和预训练先验取舍；不采用医疗与攻击相关内容，Ch28 不新增。 |
| CS #14 [2308.10873](https://api.datacite.org/dois/10.48550/arXiv.2308.10873) | 17:20:05 | 02:18:30.000 | 不是普通 BERT 蒸馏或脉冲运算标签：确有平衡态作为近似读出、教师监督与隐式梯度接口；图 4 的有限步数与估算代价共同纳入，Ch14 不以它批准硬件替换。 |
| CL #13 [2308.10585](https://api.datacite.org/dois/10.48550/arXiv.2308.10585) | 09:35:33 | 02:11:42.000 | 不按数学题排行榜收：§2.3 的方程/符号求解交接、表 2/3 的终答与方程分母以及失败重试有设计差额；不采附录 A 的普遍正确率解释，Ch79 保持原有终验分责。 |
| CL #22 [2308.10397](https://api.datacite.org/dois/10.48550/arXiv.2308.10397) | 00:25:17 | 02:07:16.000 | 跨阶段异质量尺的排名仍排除；同裁判/人工参照下表 3 有提示方法、温度和量尺的反侧，切出独立计分命题。Ch66 已覆盖，不宣称新偏见放行规则。 |

第六项是 [OpenAI 当日公告](https://openai.com/index/gpt-3-5-turbo-fine-tuning-and-api-updates/)：沿用原批 RSS 08-22 15:00+08:00 的留存定位，本轮另读官网日期和正文（独立重取 RSS 403，不拿来否定原件），与 [七月将来时公告](https://openai.com/index/gpt-4-api-general-availability/#deprecation-of-older-models-in-the-completions-api)对照。七月已给替换名字和旧模型计划，08-22 才有这里可证的上线事件和带分页的新任务端点、旧任务端点弃用；仅本次发布兼容差分，Ch59 既有身份/复验职责足够。

三处原证据修正：SeamlessM4T Fleurs X→English 表 14/15 同为 81 个方向，只拆输出、级联与计分链；AoT 表 3 是逐词命中而非整填字盘；#2695 明示基准默认模型路径 .bin→.gguf 而不改计时。原 16 项非作者回执仍可用于原读域；本轮改文、六项和来源新增由其他非作者验收。

外部范围不变。另消费原独立回执的精确恢复结果：CL recent 的 `skip=25&show=25`，CL/LG recent 的 `skip=0&show=100`，及 `export.arxiv.org/rss/cs.LG` 同窗精确 CDX 都为有效空；[Microsoft FineQuant 条目](https://www.microsoft.com/en-us/research/publication/finequant-unlocking-efficiency-with-fine-grained-weight-only-quantization-for-llms/)标 12 月，未解决 [v1](https://arxiv.org/abs/2308.09723v1) 可能公开区间跨北京日。保持当窗排除在候选数外，等具名同版公告原件，不凭首屏、转载或 DOI 上界补日期。没有改 Books、调度或混元暂停，也未使用 Catchup；当前 22 项均到作者证据，未作整日验收。
