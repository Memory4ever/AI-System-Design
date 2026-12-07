# 2024-08-02 Daily：原始发现及筛选依据

执行窗口：北京时间 2024-08-01；2026-12-03 03:37～03:57（UTC+08）恢复。此记录保存检索和去重的可复查部分，不把全榜做逐条关闭队列。候选与评价只维护在[日报 §3/4](../../02/README.md)。独立准入分批校准了范围、差额、所需深度和代表性反例；最终语义复核看 [§6](../../02/README.md#6-复核)。

## arXiv 直接日期和停止范围

- [CS 官榜原始回放](https://web.archive.org/web/20240801014456id_/https://arxiv.org/list/cs/new)及 [CDX 精确行](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240801014456&to=20240801014456&fl=timestamp%2Coriginal%2Cstatuscode%2Cdigest&output=json)：`20240801014456`、original `https://arxiv.org/list/cs/new`、HTTP 200、`2XHEGW4FRXLTLO53SOJXV67JTFVVI2GU`。三段均为 Thursday, 1 August 2024，338 / 39 / 206，分别标明 showing 全条数；无后续分页。回放抓取是 UTC 01:44，不是实际上架时刻。原公告完整比按登记日期倒扫更直接；DataCite 精确 DOI 的 `arxiv.content` / `findable` 只在交叉检查时用，不用提交日、`updated`、推荐日或显示月份代替公告。
- 使用 12 个清单分类（CL/LG/DC/AI、CV/RO、AR/PL、OS/PF、IR/MA）的标签从 New/Cross/Replacement 三段检索，取标题与完整摘要；跨类按 arXiv ID/正式 DOI 归一；New 与 Cross 均只保留对应事件。原件另看可识别后续有无撤回、纠错、实质修订，不遍历全部历史。按下面实际查询/相邻标题补检至该主题三段原榜尾。不以检索站返回的 07-31 submission 列作日界。

| 主题 | 查询及补检范围 |
| --- | --- |
| 模型、训练、推理 | 组合 `KV cache / key.value cache / cache compress / token pruning / long.context / early exit / autoregressive / speculative decod / LLM inference / model serving / continuous batching` 及 `mixture.of.expert / fine.tun / preference / instruction.following / sparse attention / optimiser/optimizer`，回看相关标题 Palu、AQUA、Early Exits、MoMa、PMoE、Adam 和 ReSet；关注不同 depth routing、目标冲突与结构反例。 |
| 系统和编译 | `GPU kernel / compiler / dynamic shape / distributed training / pipeline parallel / tensor parallel / collective / communications overlap / GPU triggering / memory offload / flash memory`，定位 FTuner、GPU Triggering、LLM in a flash、FrameQuant 及租用 GPU 的版本变更；不是一般并行算法全扫。 |
| 多模态、生成、具身 | `image token / multimodal foundation / vision.language model / discrete diffusion / image generation / video generation / DiT / model hallucination / temporal / world models? / robot policy / vision.language.action / replan`，通过明确标题补查 Tora、ZS²、VQA 质量、控制、重规划和防御证据。仅处理防御、限制与良性使能，不寻找或复述越过保护的过程。AI for Science 与用户暂停材料不展开。 |
| Agent、RAG 和评价 | `retrieval.augmented generation / rerank / knowledge graph / tree traversal / tool.call / task.plan / long.horizon / query gate / language model reasoning` 等与标题补检 Modular RAG、PolyRAG、RAGate、RagLLaVA、Tree-of-Traversals、ReplanVLM；分别判断新增方法还是既有组件拼接。 |

精确身份和边界样本：

- Adam `2407.21078v1` 在 CS 本窗是 Cross，[math 同日原榜](https://web.archive.org/web/20240801014107id_/https://arxiv.org/list/math/new)确在 Thursday 1 August 的 New，[前一日 math 榜](https://web.archive.org/web/20240731140735id_/https://arxiv.org/list/math/new)无此 ID；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2407.21078)的登记为 08-01 `01:38:47Z`，但单用提交/发号排程会跨北京日，故原始 math New 才是本次确日主证。同家族只计一次。
- [Palu](https://arxiv.org/abs/2407.21118v1) 07-30 提交、08-01 上榜，包含算法与旧版实验；当前 v2 的量化组合加速不能替换 v1 当日数据。[Self-Supervised Early Exits](https://arxiv.org/abs/2407.21082v1) 与上一自然日的不同团队 early-exit 材料不是同题去重；arXiv HTML 的动态文档日期不等 v1 提交／公告日。2026 年 v3 另有独立改动。MoMa 的当前 v2/v3 标注相关工作和拼写，未影响本日 v1 文件；PMoE 仅 v1。
- [AQUA](https://arxiv.org/abs/2407.21255v1) v1（UTC 07-31 00:34:33 投稿）见本窗 New；第二版 UTC 08-01 02:20 投稿晚于档案抓取，不借其正文，也不借 2025 版本。类似地 CIDER 的 v2 晚于本窗此批公告，不使用最新测量。
- [Tora v1](https://arxiv.org/abs/2407.21705v1)：07-31 15:53:20Z 是提交；8 月 1 日新稿列表直接证版本。[原作者项目页回放](https://web.archive.org/web/20240801045931id_/https://ali-videoai.github.io/tora_video/)可读论文标题、作者摘要和图示；CDX `RDD6DBRNIPKJSU6DXTG4GKAEWMFDPSQY`，原 HTTP Last-Modified `Thu, 01 Aug 2024 03:29:37 GMT`、回放 `04:59:31Z` 均在 BJT 窗内。[作者仓库](https://github.com/alibaba/Tora/blob/main/README.md)把 submission 和项目页起步记 07-31，未标时区，且明确 10-15 发布的是不同 CogVideoX 版本；不拿后者证明早版实现或移回前一天。

## 定点首公开与修订辨析

- **ShieldGemma** [07-31 地区发布日期的发布 Blog](https://developers.googleblog.com/en/smaller-safer-more-transparent-advancing-responsible-ai-with-gemma/)与[历史 PDF](https://web.archive.org/web/20240731170912id_/https://storage.googleapis.com/deepmind-media/gemma/shieldgemma-report.pdf) **不是同一种日期证据**。实际 PDF HTTP 200、11 页，头带 `arXiv:submit/5738819`，不是 v1 提交记录中的最终编号；其 CDX 时间 `20240731170912` = BJT 08-01 01:09:12，digest `I5JI4XIN3PBXAGI6V3FS4Q4FN5YR3IQU`；原 `Last-Modified Wed, 31 Jul 2024 10:59:37 GMT` / generation `1722423577414092`，标对象早版本，不标早已匿名开放。Blog 的最早取得历史回放 `20240731164505Z`（BJT 08-01 00:45:05），页面日期自身不宣布附件北京时间。当前 Google URL generation `1722454758481699` / `Last-Modified Wed, 31 Jul 2024 19:39:18 GMT`；不能倒投到 07-31 日报。技术证据限在本日有 Archive 及 [arXiv v1](https://arxiv.org/html/2407.21772v1) 的标题、T1 和不覆盖范围；发布本身及既有守护组件不二次纳入。何时匿名开放的跨日不确定隔离，未声称全球首次。
- **Llama 3** [早发官方 HTML](https://web.archive.org/web/20240723160549id_/https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)确指[早期署名 PDF](https://web.archive.org/web/20240723161604id_/https://scontent-sjc3-1.xx.fbcdn.net/v/t39.2365-6/452256780_3788187148167392_9020150332553839453_n.pdf?_nc_cat=103&ccb=1-7&_nc_sid=3c67a6&_nc_ohc=XG3_BvYG0wwQ7kNvgGQDYiT&_nc_ht=scontent-sjc3-1.xx&oh=00_AYCW2Szv4wLVEGMhnL1wWsWrqCjyhBVVtYDK8GobdHCcCQ&oe=66A5A0DC)，带实际签名参数的回放为 HTTP 200/92 页/9,221,938 bytes，CDX `20240723161604`／`DQ5UOLHX4ZWGONOQY6W4Z5X2FDPZNSBJ`，SHA-256 `fd40fea6caf085375b2ce6f6e0e4b465dabe7ebede81fab7df19240d88296e3b`；07-26/27 同 digest。原 Last-Modified 为 UTC 07-22 18:29:35，仅是对象时间；公告标当地 07-23，实际下载回放在北京时间 07-24 00:16:04，均已证明早于本窗，不据此重排先前日报。[arXiv v1](https://arxiv.org/abs/2407.21783v1)同 92 页且关键内容早已存在：早版与 v1 §3.3.2/3.3.4 T4/5、Fig.5 的 4D 并行与中断样本、§3.4.2 扩窗阶段和 §4.1.4 DPO 对比吻合。此结论只核对拟主张的训练机制和值得采纳的差额，不声称两个字节对象或整份附录完全一致。对照 [07-24 既有发布记录](../../../07/24/README.md#4-证据与知识整合)而不更改它。同日 [作者公告](https://ai.meta.com/blog/meta-llama-3-1/)是模型发布，非晚 arXiv 证据。
- **Gemma 2** [06-27 首方发布](https://blog.google/innovation-and-ai/technology/developers-tools/google-gemma-2/)指向作者报告；当前 GCS 是 10-02 的对象，不能据其修改头重定早版。arXiv [2408.00118v1](https://arxiv.org/abs/2408.00118v1)在[晚一日的 CS 08-02 公告](https://web.archive.org/web/20240802161822id_/https://arxiv.org/list/cs/new)而非本榜，留其归属日定点去重；不把上述发布并为新模型。
- **发布或纠错型深化。** Flash v2→v3 方法与所列新增实验，MPI v2→v3 严格完成语义和分类变化、Agent v3→v4 数据 split 冲突，见本日正文。三者均以 08-01 Replacement 与版本记录核定，不重复评分。四个防御原件只深查实际验收、效用、错拒和外部可用边界，未读/不保留规避流程或复现实例。ShieldGemma、AQUA 与其它阶段证据不混融。

| 代表性排除／去重 | 理由及核查范围 |
| --- | --- |
| [Generative Masked Language Modeling, v1](https://arxiv.org/abs/2407.21046v1) | 早会同题同团队，[PMLR 235 正式论文](https://proceedings.mlr.press/v235/li24af.html)含同一理论与 T5 并行翻译对照；不是 08-01 机制首次。 |
| [FrameQuant v2](https://arxiv.org/html/2403.06082v2) | v1/v2 T4/6/7 的确新增 MNLI、模型大小、A100 相对于 GPTQ 的反侧，但[此前 ICML 正文](https://raw.githubusercontent.com/mlresearch/v235/main/assets/adepu24a/adepu24a.pdf)同一 §4.5/5 已刊这些表。保留语义反侧所在原件，不把晚 arXiv 当新增结果。 |
| [Context-augmented Retrieval](https://arxiv.org/abs/2406.16383) | 具体 Replacement 为 v2 撤回：原页日期 07-31 15:02:07Z 的 1 KB withdrew，并非新结果、评分候选或访问故障。 |
| [A2SF v2](https://arxiv.org/html/2407.20485v2)、[Multimodal Hallucination Snowballing v3](https://arxiv.org/html/2407.00569v3)、[Vid3D v3](https://arxiv.org/html/2406.11196v3) | A2SF v1/v2 关键方法、指标及长序列结论不变；Snowballing 与 v2 比只见 T8 caption 高亮文字变动、数表未见新反侧；Vid3D v2/v3 的 relevant 方法与测试未见实质差额。均不只凭 PDF 大小判断。 |
| [How to Rent GPUs on a Budget v3](https://arxiv.org/html/2406.15560v3)／[REAPER v2](https://arxiv.org/html/2407.18553v2) | 前者 v2/v3 有效文本 delta 为基金信息；后者去标识商用场景、举例和文字，没有改变旧实验、预算或 plan 语义。 |
| [Modular RAG](https://arxiv.org/html/2407.21059v1)、[Social Learning Survey](https://arxiv.org/abs/2407.21713v1) | 前者把路由、分支、循环拆为分类/术语，未提出可独立归因的运行时、接口或评价差额；后者综述未给本窗独立可执行/反证结论，不因映射 Agent 节点收录。 |
| [Big Cooperative Learning](https://arxiv.org/html/2407.21319v1) | 完整题摘及 §3/4 定点：统一命名 joint/marginal/conditional 的已有训练目标，特殊反向 KL 景观模拟和示例 GAN 没有隔离足以改写基金模型选择的跨训练目标约束。判断不因实验规模本身。 |
| [SimpleLLM4AD](https://arxiv.org/abs/2407.21293v1)、[Stream k-means RAG](https://arxiv.org/abs/2407.21300v1) | 读含糊题名的题摘；前者把驾驶规定阶段表示为图 QA，摘要不支持跟踪独立状态转移、控制或物理反馈机制；后者未隔离 streaming/k-means 对检索成本、质量或索引时效的新增支配条件。 |
| [Bailicai](https://arxiv.org/abs/2407.21055v1)、[KemenkeuGPT](https://arxiv.org/abs/2407.21459v1)、[Vietnamese VQA](https://arxiv.org/abs/2407.21229v1) | 分别是医疗、政务、语种适配的已有机制应用，领域标题/题摘不改变当前主线。领域科学材料仅确认范围即停止。 |
| [AI Lab 的 Claude 巴西上线](https://www.anthropic.com/news/claude-brazil) | 助手现有能力扩大地域，而不是安全策略、API 协议、训练/推理新机制。 |

## 机构源历史边界

- [OpenAI RSS](https://openai.com/news/rss.xml)的两个相关连续边界是 07-25 00:00 GMT 的 SearchGPT 与 08-06 10:00 GMT 的 Structured Outputs，时区转换后均在窗外；原 [Model release notes](https://help.openai.com/en/articles/9624314-model-release-notes)亦不把 08-08 System Card 或 08-12 模型更新提到本窗。
- [Anthropic News](https://www.anthropic.com/news?subjects=alignment) 以 07-17、08-01、08-08、08-14 的相邻栏目止步；细阅唯一具名 08-01 项是巴西可用，不把后续缓存功能或安全公告移回。[Google Research 目录](https://research.google/blog/2024/07/)末项 07-26、[八月目录](https://research.google/blog/2024/08/)首项 08-09；DeepMind 同族定点见上。Meta FAIR 看 [Research Publications 邻窗切片](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)、[SAM 2 先发](https://ai.meta.com/blog/segment-anything-2/)与厂商报表。
- [Qwen RSS](https://qwenlm.github.io/blog/index.xml) 08-08 Math 与 08-09 Audio 均窗外；[DeepSeek 官方 changelog](https://api-docs.deepseek.com/updates/)夹 07-25/08-02，08-02 缓存说明仍属次窗；[Kimi](https://platform.kimi.com/blog/posts/changelog)限 07-31～08-28 及 08-07 独立计费说明，未把 UI 行为泛化为缓存语义。
- [Seed 2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=20&order_desc=true)：英文实际 19/18/10，末页 `has_more=false`；实际 47 项与 API 声明的 `total=52` 不同，缺的 5 项身份未见。Blog 英文 2/0 项在 token=20 stop，中文 Blog 2/0/0 stop=40，中文论文切片无目标记录。读每页日期与标题字段：最邻近具名 ByteCheckpoint 在目录为 07-29 日期，不把 `UpdateTime`、`total` 或当前目录当临时首发。按需 ICML 仅去重两项，publisher 不是 OpenReview 代理抓取。
- Z.ai（[Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[旧组织](https://github.com/THUDM)）、百度（[现技术博客](https://ernie.baidu.com/blog/zh/)、[旧仓库](https://github.com/PaddlePaddle/ERNIE)）、MiniMax（[英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)）走了当前目录相关历史段与官域 08-01 主题定点，但结果不是有日期的旧全目录；分别隔离为覆盖限制且非零命中。目标窗口早于 [MiMo 首代原仓库](https://github.com/XiaomiMiMo/MiMo)，不是站点失败导致不适用。其余每日入口没有扩大到周频。用户暂停源、相关不可分割项与指定暂停记录均未请求或绕行。
