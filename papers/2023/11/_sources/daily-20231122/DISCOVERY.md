# 2023-11-22 Daily 来源发现与首批准入校准

- 作者范围：只写本日报与当日 `_sources`；Books 判断纳入本次，若有整合建议交主对话协调。作者不签 §6。
- 北京时间来源窗：2023-11-21，整日。查阅始于 2026-12-11（北京时间）。
- arXiv：[精确 URL 的 UTC 2023-11-21 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20231121&to=20231121&output=json) 返回多条 200 历史抓取。[05:04:10 UTC 原榜](https://web.archive.org/web/20231121050410id_/https://arxiv.org/list/cs/new) 页头标明 Fri 17 Nov–Mon 20 Nov 来稿、announced Tue 21 Nov；New 起于 #1、Cross-lists #589、Replacements #675、页头共 1045。按 [官方公告/邮件时钟](https://info.arxiv.org/help/availability.html)，Mon 11-20 20:00 EST 即 Tue 11-21 09:00 北京时间；榜头日期是 UTC/日榜口径，不把提交时间或捕获时间写成论文发布时间。首轮原始请求 20 秒截断（329314 字节），只支持实际读到的条目，不证明全页。恢复位置：同快照完整响应，检查末条与段落边界后再关闭覆盖。
- 首轮从新稿前段标题定位参数稀疏、条件执行、工作流与多模态决策；已读以下精确 v1 的完整题摘。拟准入不等于证据完成，候选家族须经独立校准并定点核稿与早公开。

| 榜位及原件 | 初步判断 | 校准点 |
| --- | --- | --- |
| #34 [MoWE](https://arxiv.org/abs/2311.10768v1) | 拟入选：已有 MoE 以计算稀疏换参数容量；此处把知识关联词的静态路由直接变成参数化记忆入口，改变固定词路由与动态专家/检索之间的设计选择。初拟 2+2+2=6。 | 同 FLOPs 不等于同占用、同硬件延迟；将模型质量与系统收益分开。 |
| #35 [FastBERT](https://arxiv.org/abs/2311.10770v1) | 拟入选：密集 FFN 对所有激活路径付费；二叉条件 FFN 提供每次只执行一路的替代设计，改变「活跃神经元」和「设备/端到端加速」的判断。初拟 2+2+2=6。 | 切勿把作者微基准倍数当成 BERT 整体提速；有 v2，核必要差异及归属。 |
| #24 [ProAgent](https://arxiv.org/abs/2311.10751v1) | 拟入选，边界案：与人工预设 RPA 分支不同，区分工作流构造与运行时决策，拟核「交付可运行工件」与仅生成流程文本是否有机制及证据差异。初拟 2+1+2=5。 | 核心是阶段边界及可执行对象，不把概念命名、编排或案例成功当作长期新知识；有 v2。 |
| #73 [Agent-Driver](https://arxiv.org/abs/2311.10813v1) | 拟入选，边界案：把工具/记忆消费与轨迹生成和后处理分开，拟核离线规划对照能否限定此接口的作用；不当作真实驾驶验证。初拟 2+2+2=6。 | 若证据只显示已知 Agent 模块的领域组合，应改判；v2 同期附近提交，定点核。 |
| #1 [Deep Neuromorphic Networks with Superconducting Single Flux Quanta](https://arxiv.org/abs/2311.10721) | 高相关词但排除：完整题摘的实证对象是深层神经形态 XOR 电路与分类 margin，未建立大模型计算路径或设计约束。 | 不把新器件的潜在可扩展性等同于大模型加速证据。 |
| #40 [范围外条目，arXiv 2311.10776](https://arxiv.org/abs/2311.10776) | 安全及范围排除：化学领域自动化应用，不采用或转述操作方法；AI for Science 暂缓。 | 只复核非操作性范围与排除理由。 |

## 完整原榜恢复与后续入口

- 同一快照加长读取成功：HTTP 200，2,079,541 字节，SHA-256 `7dee43ed34111fc51dedc61e8623e37a6b4e58b4f60c5ecb5cba23ccd1036414`，页尾完整闭合。以 #1–588 新稿、#589–674 交叉、#675–1045 修订的实际段落为入口；#1045 = 2311.10702，不把原榜 1045 条当候选或题摘审阅数。
- 实际从标题字段提取 language/foundation model、vision-language/multimodal、diffusion/world model、agent、GPU/CUDA/kernel、quantization、low-rank、fine-tuning/distillation、retrieval-augmented/parallelism 等入口，扫至 #1045；逐题摘语义判断仍未结束。修订以受影响主张为单位，不把三段处理成所有 CS 条目逐篇深审。
- 追加明确拟入（读精确版本完整题摘）：#381 [HexGen](https://arxiv.org/abs/2311.11514v1) 跨拓扑让 TP/PP 的组内/组间切分不再对称；#585 [LQ-LoRA](https://arxiv.org/abs/2311.12023v1) 让冻结量化分量与可训练低秩分量共同承担初始化重构；#483 [MUVO](https://arxiv.org/abs/2311.11762v1) 把摄像头/激光的感知压缩状态与可供下游消费的三维占用预测分开。证据与 Books 差异见日报 §4，仍需独立准入和证据复核。
- 高信号、待定点核稿：#367 [CLIP 左右关系](https://arxiv.org/abs/2311.11477v1) 完整题摘指向规模无法自动补足位置对比负例，合成反转样本可用于有界测试；下一步验证对照、自然图像转移及 Books 实际覆盖。#163 [Orca 2](https://arxiv.org/abs/2311.11045v1) 完整题摘指向强模型不应只交出自己默认的解法，存在学生特定策略监督；[Microsoft 官方介绍](https://www.microsoft.com/en-us/research/blog/orca-2-teaching-small-language-models-how-to-reason/) 标 11-20，本窗 #163 只证 arXiv 新稿事件，优先确认官网同时发布的正文版本和日期归属，不能把官网/权重/arXiv 重计。
- 修订初始定位：#760 [Data Selection via Importance Resampling](https://arxiv.org/abs/2302.03169)、#820 [Inverse Scaling over Pretraining](https://arxiv.org/abs/2305.14681)、#821 [How To Train Your (Compressed) LLM](https://arxiv.org/abs/2305.14864)、#823 [Landmark Attention](https://arxiv.org/abs/2305.16300)、#975 [Multi Time Scale World Models](https://arxiv.org/abs/2310.18534)、#1029 [UFOGen](https://arxiv.org/abs/2311.09257)。从各当前原件版本史确定同日精确父/子及实际改动，非修订版首次公开，不能以追加编号认定实质。原榜 #526、#529 等危险导向高信号只待非操作性排除复核，不持久化方法或材料细节。
- 机构补检先查 Anthropic [Claude 2.1 原公告](https://www.anthropic.com/news/claude-2-1) 和 OpenAI 当月语音能力历史。[OpenAI 发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 的 11-21 线索需核原文、判断既有语音开放与研究增量；当前 Voice Engine 技术回顾不等当窗发布。DeepMind、Google Research、Meta、Qwen、DeepSeek、智谱、百度仅做过域名/日期/主题搜索的入口探查，目录和在窗覆盖未闭；其他每日源逐项状态见 §2。

## 增补定点复核

- 稿内纠错：#975 MTS3 v2 与 #1029 UFOGen v2 的成对精确 arXiv 源码包已完整取回。[精确差分](./REVISIONS.md) 分别定位到仿射高斯更新的 `r-b` 和扩散 GAN 公式/正文对条件变量的统一。均拟按正确性重要修订保留，不是两篇新稿，未复制实验贡献。原源包只在临时空间使用。
- **Stability AI 同家族、不同事件：** [公开公告](https://stability.ai/news-updates/stable-video-diffusion-open-ai-video-model) 的 HTML meta `itemprop=datePublished` 与 JSON-LD 都是 `2023-11-21T11:14:01+0000`（BJT 11-21 19:14:01），露出的两款 image-to-video 档位为 14/25 帧。当前页面后来更新过，文内链接不单独证明所链 PDF 与权重在该时刻已可下载。[官方报告页](https://stability.ai/research/stable-video-diffusion-scaling-latent-video-diffusion-models-to-large-datasets) 的两处日期元数据为 `2023-11-21T18:00:00+0000`，即 BJT 11-22 02:00；初始 [XT](https://huggingface.co/api/models/stabilityai/stable-video-diffusion-img2vid-xt/commits/main) `f4aeead` 11-21T18:59:00Z、[Base](https://huggingface.co/api/models/stabilityai/stable-video-diffusion-img2vid/commits/main) `3c4e831` 19:00:53Z，也在下一北京时间日。所用元数据不等于绝对首发；本窗只保留官方公告事实，不用当前页外链倒灌报告的新训练机制。arXiv [2311.15127](https://arxiv.org/abs/2311.15127) 是更晚提交，非本日论文首发。本窗不准入公告，后窗仅定点继续核报告/权重。
- **百度代表排除：** [11-21 官方更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 已读项目主线条目。ERNIE Speed-AppBuilder 的垂直客服/创作/问答预置上线未披露新增训练目标或服务执行机制；模型管理给预置模型、Llama2-13B 压缩支持，未给量化/稀疏精度或硬件对照。多人在线人工评分及数据标记确是可新增的工作流，但没公开分歧聚合、任务隔离或复现实验条件；不建立新的评估机制判断。兼容性、评价和推理支持据此只作产品记录，不进候选。

## 第二批完整题摘与首筛

在已复算哈希的 CS 原榜读取下列当窗完整题名和摘要，表列拟采纳的设计判断而非作者宣传数字。尚待独立校准与核准候选的正文证据，不计为完成审阅。

| 榜位 | 原始材料 | 拟准入命题或首筛处置 |
| --- | --- | --- |
| #48 | [Text Sanitization v1](https://arxiv.org/abs/2311.10785v1) | 拟入（防御限定）：从删词改为语境内替换后，应该把保真度和敏感数据残留分测。核替换与原任务效用的隐私对照，而不以输出流畅替隐私保证。 |
| #59 | [TaCo v1](https://arxiv.org/abs/2311.10797v1) | 拟入：对低资源语言训练，比较仅翻译扩增与把翻译过程作为课程监督；核翻译来源、标注/训练可比性，以及 GPT-4 evaluator 对绝对语言质量的边界。 |
| #137 | [EdgeFM v1](https://arxiv.org/abs/2311.10986v1) | 拟入：不确定性与动态网络状态联合决定从本地到云端的请求路径，在线切换区别于离线能力迁移。先核同 workload 和实际端到端测量边界。 |
| #203 | [LLM API regression v1](https://arxiv.org/abs/2311.11123v1) | 拟入边界案：同 prompt 在接口演进后可发生不同方向的变化，模型身份与采样波动是回归控制变量。核实际对照；不以文章的测试倡议代证据。 |
| #221 | [SEDM-G++ v1](https://arxiv.org/abs/2311.11164v1) | 拟入：在判别器引导仍有 exposure bias 的假设下，比较额外 epsilon scaling 对少步采样误差的作用。局部图像分布质量不保证服务加速。 |
| #294 | [TPTU-v2](https://arxiv.org/abs/2311.11315v1) | 拟入边界案：通用 API 召回与相似工具的困难对比示范拆开；需核近邻误选、各模块消融是否实际改变工具选择而不是通用流水线重述。只论工具质量，不做进攻。 |
| #297 | [MoVideo v1](https://arxiv.org/abs/2311.11325v1) | 拟入：将深度、光流和遮挡从图像先验的隐式结果变成视频 latent 的可测中间条件。核各条件的反侧与额外推理成本。 |
| #397 | [Adapt in Contexts v1](https://arxiv.org/abs/2311.11551v1) | 拟入边界案：无目标标签时，需区分检索样本带来的任务标签信号与无标注目标域的语言模型适配；核仅 ICL、检索与训练预算。 |
| #404 | [CORE-MM v1](https://arxiv.org/abs/2311.11567v1) | 拟入边界案：按经人工标注的推理中间步给部分分，与只看最终选项的结论不同；核是否真的隔离猜测/可答性，不能把步骤一致当内部推理真值。 |
| #422 | [DEQ Diffusion Restoration v1](https://arxiv.org/abs/2311.11600v1) | 拟入：重写串行去噪链为联合固定点问题，以更多联合状态换单图沿迭代维并行；核迭代器成本、显存与结果对照，避免用可并行替实际加速。 |
| #528 | [LION v1](https://arxiv.org/abs/2311.11860v1) | 拟入边界案：视区特征和全图标签的两种证据分别接入，region/image 的分阶段 adapter 或软标签的消融需要能隔离一种新增设计。 |
| #533 | [VLM-Eval v1](https://arxiv.org/abs/2311.11865v1) | 拟入边界案：跨视频任务的 GPT judge 与人评分协议须分开验证；文内也称自身基线 Video-LLaVA，先定点核家族身份，不与仅同名项目合并。 |
| #43 | [DOKE](https://arxiv.org/abs/2311.10779v1) | 首筛从领域流程组合考虑排除；正文具有候选分布对照，改为窄准入，见下节。 |
| #266、#361 | [M²UGen](https://arxiv.org/abs/2311.11255v1)、[DiffGANPaint](https://arxiv.org/abs/2311.11469v1) | 首筛代表排除：专用音乐编解码组合、DDPM/GAN 掩码补全。确版对照边界见独立第二批回执，不因摘要不写对照断言无对照。 |
| #32、#274、#421 | [FULCRA](https://arxiv.org/abs/2311.10766v1)、[CPVLF](https://arxiv.org/abs/2311.11273v1)、[FIIG](https://arxiv.org/abs/2311.11598v1) | 首筛待定；定点复对后前两项排除，#421 因早稿公开与版差未决隔离，不记零。 |
| #208、#388 | [知识增强框架](https://arxiv.org/abs/2311.11135v1)、[ADAPTER-RL](https://arxiv.org/abs/2311.11537v1) | 首筛检查理论许可与可迁移 adapter 约束；独立第二批回执分别保留条件理论类比和非项目主线的范围边界。 |

作者正文校准：#48/#59/#203/#221/#294/#297/#397/#404/#422/#528/#533 已据精确版本写入 [日报 §4](../../22/README.md#4-证据与知识整合)，待独立复核。#137 改为高信号窗外重复：中大[正式书目](https://research.cuhk.edu.hk/en/publications/edgefm-leveraging-foundation-model-for-open-set-learning-on-the-e-2/)标 11-12、会议 11-13 至 11-15；[带原 DOI 的作者会议版](https://yanzhenyu.com/assets/pdf/EdgeFM-SenSys23.pdf)已完整给出 §5.3 的分流与网络适配，§6.3 两种底座/两边缘设备的表 3、6/29/55 Mbps 与同网络对照及 34.3 点的音频基准均见 [arXiv v1](https://arxiv.org/html/2311.10986v1)。未见所拟采用的机制和指标当窗有新增，不以排版、图重编号或预印本上榜另算。独立核日期和方法/对照，只有发现当天实质差异才重开。

- 定点校准入口已找到：[API regression v1 §3/Table 2](https://arxiv.org/html/2311.11123v1#S3) 的 `text-davinci-002→003` 同模板对照在 GitHub 与 Civil Comments 方向相反，能作“整体版本序不能替切片回归”证据；表 2 温度为 0，另作 20 次、温度 0.7 的不确定性试验，不能拼成同一实验。保留同类 API 的版本比较，不解释服务端训练归因。
- [SEDM-G++ §5/Table 2](https://arxiv.org/html/2311.11164v1#S5) 的同为 35 次网络评估、无条件 CIFAR-10 FID-50k 的 EDM-G++ 1.77 与 SEDM-G++ 1.73 不能直接作同 seed-policy 对照；作者也重算基线 1.75，且 Heun 增益弱于 Euler。校准问题是组合的 solver 依赖，不是刷新数字本身。
- [MoVideo §4.3–4.4](https://arxiv.org/html/2311.11325v1#S4.SS3) 实有同训练设置复刻 Gen1 的 DAVIS 比较及 warped video / occlusion mask / flow decoder 的分别消融。跨论文汇总表不能替同组因果；接着核各消融到底为可视化还是定量，以及官方项目是否已有更早技术公开。

**作者停点：** 复用[独立回执](./CALIBRATION.md)已覆盖的 11 个第二批入选、#137、六具名修订及 Claude 2.1，不重抓完整快照。下节记录本轮只处理的四项；机构目录及整日验收另由主对话负责，本页不授终态。

## OpenAI 真实目录 API 与定点补检

- 取回[同期 Research HTML](https://web.archive.org/web/20231121002357id_/https://openai.com/research/)正文解压 331,354 B；不执行远程代码，仅检查引用和实际路由。同期 [Research bundle](https://web.archive.org/web/20231121002357id_/https://openai.com/_nuxt/Research.1ccfe14c.js)、[分页 bundle](https://web.archive.org/web/20231121002358id_/https://openai.com/_nuxt/useResourceIndexData.dc2ced4d.js) 与 [entry bundle](https://web.archive.org/web/20231121002357id_/https://openai.com/_nuxt/entry.b64d388a.js) 证实页面的 `?page=n` 调用 Twill 的 `/api/v1/research-publications`，`page[number]`、`page[size]` 和降序 publicationDate/createdAt 参数，而不是路径式静态分页。
- [实际 API 原始 CDX](https://web.archive.org/cdx/search/cdx?url=openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net%2Fapi%2Fv1%2Fresearch-publications%2A&from=20231120&to=20231122&output=json&filter=statuscode:200) 25 行加表头，从中取北京时间 11-21 的 7 个不同响应摘要。[第 1 页（UTC 00:23:59）](https://web.archive.org/web/20231121002359id_/https://openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net/api/v1/research-publications?include=media%2Ctopics%2Cmodels%2Ccontent-types%2Cresearch-publication-links&sort=-publicationDate%2C-createdAt&filter%5Bpublished%5D=true&page%5Bsize%5D=20&page%5Bnumber%5D=1) HTTP 200，实际解析 273,821 B、166 项中的 20 项、9 页，日期范围 2022-05-28～2023-10-03，与页面载荷同。00:21:56 的默认 4 条列表与其首四项（10-03、09-25、08-01、07-06）一致；00:22:17 的 Responsible AI 关联条目为四个旧项（最近 08-01）。当窗 00:21:56、13:43:24、00:22:23 的 announcements、announcements/product、culture-and-careers 切片都实返空 `data` 和 `total=0`，只证这些请求。DALL·E 3 slug 的 07:48:11 捕获回放 503；其发布日在两个目录响应均为 10-03。CDX 无 `page[number]≥2` 的捕获；这些快照不代全天的完整研究发布时间或者未入 CMS 的研究。只用后段真实捕获、可枚举原档或明确带日的技术正文重开。

## 具名第二批作者处置

- **#32 [Value FULCRA v1](https://arxiv.org/html/2311.10766v1#S3.SS3)，按评价证据排除。** 上榜是 5k 条目与多维价值标签的 v1，不把 [2024 年 NAACL 的 20k 版](https://aclanthology.org/2024.naacl-long.486/) 倒填。v1 §3.3 先让三名人工和 GPT-4 各从头标注 200 条，再让同三名人工看机器标签后修改；不同提示下约 0.65/0.72 分别是细、粗两层标签的一致性，同提示两轮 >80% 是另一对照。看标签后的人工一致性升高没有盲法或顺序配平，不能分离共享锚点与独立真值；三名心理学背景标注者也不是目标人群。可记录标签协议，不采用「等同人评」或基于此采纳对齐机制；不转述敏感例子。
- **#43 [DOKE v1](https://arxiv.org/html/2311.10779v1#S5.T4)，窄收，`2 + 1 + 2 = 5`，仅报告。** [表 4](https://arxiv.org/html/2311.10779v1#S5.T4) 的随机候选 ML1M、同 ChatGPT，原／全局 I2I CF／历史 I2I CF 的 NDCG@1 为 .275/.220/.315；[表 7](https://arxiv.org/html/2311.10779v1#A1.T7) 的流行度候选则 .060/.070/.160。两组各是末次正项对 19 个抽样负项的离线重排，不是线上曝光实验。纠正「无受控对照」，不从增益推出外部数据、知识选取与提示 budget 相同。日期用同期 New #43；[arXiv 版本史](https://arxiv.org/abs/2311.10779)只列 v1，11-16 是提交；表头会议名及 DOI 为模板占位，作者 [RecAI 引用](https://github.com/microsoft/RecAI/blob/main/Knowledge_Plugin/README.md) 指同一 arXiv，路径履历所见[引入确版](https://github.com/microsoft/RecAI/commit/b8d1abb59fc61c5111b0586c3e948da23ae4db60)提交于 2024-03-26。未发现更早同证据正式稿，不把路径历史当绝对首发。
- **#274 [CPVLF v1](https://arxiv.org/pdf/2311.11273v1#page=8)，按范围和指标排除。** 实取 v1 PDF 7,722,194 字节；§4.5 表 2 的 CAMO 250 图，增加动态属性相对已有属性行的加权 `F` 为 .554→.573，`Sα` .629→.649、MAE .157→.149。确有同集逐项消融，但像素 mask 量的是所测定位，不是伪概念发生率、因果证据或真实场景风险；后续叠加条件改变输入，也不能从整套结果抽出通用 VLM 验收规则。不采用操作细节或非工程语境。
- **#421 [FIIG v1](https://arxiv.org/html/2311.11598v1)，不入表，外部保留。** [早期项目 README 确版](https://raw.githubusercontent.com/THUNLP-MT/FIIG/313bc4197bc9eaf380b2ea20684604622314498f/README.md) 在 10-23 的树仅有流程图、空代码章节和 OpenReview 主页链接。对应 [note `qo17ZiVnH2`](https://openreview.net/forum?id=qo17ZiVnH2) 需验证；本轮实际请求 `api.openreview.net/notes?id=qo17ZiVnH2` 和 `api2.openreview.net/notes?id=qo17ZiVnH2` 均为 HTTP 403，复用独立确址 CDX 空记录，不据此记无稿。[当前 OpenReview PDF](https://openreview.net/pdf?id=qo17ZiVnH2#page=5) 和[12 月 ACL 正式版](https://aclanthology.org/2023.findings-emnlp.189/) 都能找到关键表（PromptCap 53.50→54.42，以及过滤表），但其当前可读性不能锁定论坛早期版本。重开只需能核公开可见性的原 note 首次公开时点与当时对应正文，或可定日、可逐差的首次当窗实质证据；不以 note 创建、arXiv 提交或正式会务月单独替代。

## arXiv 原榜主题切片：已查范围与剩余具名判断

- **原件与范围。** 重取 [11-21 同期 `cs/new` 原榜（05:04:10 UTC）](https://web.archive.org/web/20231121050410id_/https://arxiv.org/list/cs/new)，回放 `2,079,541` B，SHA-256 `7dee43ed34111fc51dedc61e8623e37a6b4e58b4f60c5ecb5cba23ccd1036414`。复算唯一条目 New #1–588（588）、Cross #589–674（86）、Replace #675–1045（371）。按主、次分类计标签重叠：AI 256、AR 5、CL 143、CV 258、DC 23、IR 23、LG 325、MA 10、OS 0、PF 2、PL 19、RO 63；OS 的 0 仅是本次原榜中无该标签，不是单分类原榜或整日的零声明。系统标题另查 DC/AR/PL/PF 里的 compiler、FPGA、scheduling 等，不以标题中是否写「LLM」为门槛。
- **二级筛选实际覆盖。** 对 1,045 条解析标题、主/次分类并筛四个主题（交叉计数，按 New/Cross/Replace）：架构与训练 81/7/55（attention、Transformer、扩散、微调、优化）；系统 16/3/7（编译、吞吐、内存、并行、CPU/GPU/FPGA）；多模态 43/0/26（视觉语言、视频、3D、文档）；Agent 与评测 50/1/25（工具、检索、推理、标注与评测）。去重为 159/11/101，复扫题名别名及未显式写主题的标题（Tulu、LoRA/SoRA、generalist、benchmark 等）再增 8/4/6，合计 167/15/107 个标题命中；86 个 Cross 全扫题名。**289 是标题命中数，不是 289 个贡献、完整题摘或已核相邻版数。** 上方第二批与下列具名项另读原榜完整题摘，正文/确版实取另标；宽榜枚举与标题切片在此封口，不以其余标题逐篇做相邻 PDF 差分作为恢复条件。

### New：有正文证据的新增拟准入（待非作者，未计入报告）

| 原榜位与确版 | 本轮实际锚点与边界 |
| --- | --- |
| #461 [SoRA v1](https://arxiv.org/html/2311.11696v1) | §4 Table 2：初始 rank 8 的 LoRA/SoRA，GLUE 表内最终保留的适配参数 1.33M→0.91M、均分 88.38→89.36，MNLI 90.47/90.46→90.35/90.38。是稀疏秩门控的参数取舍，不是量化；不能拿最终参数量代替训练峰值或部署时延。 |
| #502 [DocPedia v1](https://arxiv.org/html/2311.11810v1) | §5.3 Table 4：同 1,600 视觉 token，RGB 1280 的 DocVQA/TextVQA 为 29.54/48.80，DCT 2560 为 47.08/60.18；同 1280 分辨率的 DCT 仅 400 token，反降至 21.09/45.05。控制的是 token 或分辨率之一，不是等 FLOPs、端到端内存或无损。 |
| #516 [System 2 Attention v1](https://arxiv.org/html/2311.11829v1) | §3 Figs. 5/8：修改的 TriviaQA 上 Llama-2-70B-chat 原输入/显式改写/干净 oracle 为 62.8/80.3/82.0；同时保留原输入降至 74.5。是额外生成步骤而非注意力内核；另有改写丢上下文、增加调用成本的边界。 |

### New/Cross：已处理的余项与定点重开条件

- **已有判断，不重复计数。** 上方 #32/#274 已排除、#43 已处置，#421 只保留早期论坛确版条件。题摘边界排除例：#28 是在学术条目的多文档摘要语料上加检索复制；#117 是对话回复多样性试验，不能当通用预训练底座证据；#151 是数据中心 FPGA 周期任务调度、不是模型编译或模型负载；#338 风险分类不构成工程防护对照。Cross 读题摘：#594/#636/#664 为综述，#621/#672 是特定医学分割评估/数据，#625/#629 是通用控制或矩阵优化，未示与基础模型当前机制的可比对照；不升级为独立入选。
- **正文已读，日期单独保留。** #560 [FinanceBench v1](https://arxiv.org/html/2311.11944v1) Table 2：同一 150 题人工检查子集，GPT-4-Turbo 共享库/单文件/长上下文/oracle 分别答对 29/75/118/128 题，检索范围和输入条件刻意不同。[作者 11-16 09:47 ET 公告](https://www.prnewswire.com/news-releases/patronus-ai-launches-industry-first-llm-benchmark-for-finance-to-address-hallucinations-301990858.html) 已发布数据集及共享库、长上下文的 81%/21% 失败率；本日不记产品或主结论首发。公告镜像没有论文直链；只核同期官网早稿是否已公开单文件、oracle 及失败/错答拆分，不用[现行官网](https://www.patronus.ai/research/financebench)的题头日期倒推旧 PDF。#228 [RoboEval v1](https://arxiv.org/html/2311.11183v1) §V：16 任务 × 5 措辞 × 50 样本，模拟验证；GPT-4 有 1/80 种提示在该轮样本无成功。[作者组 07-14 同名演示](https://www.youtube.com/watch?v=w4ewTUGJr_A) 证明项目展示在先，不证明论文评测表已公开；只对 [项目页](https://amrl.cs.utexas.edu/codebotler/) 的早期公开版核 80 提示/分组失败评测是否为本窗首见，不读操作细节，不以模拟结果推现实安全。
- **先分审阅深度。** #81/#376/#227 的贡献分别取决于同适配器池的刷新粒度、同预算的多任务数据对照、同标注量的主动/随机选择，必须看确版正文，已核如下。#458/#148/#62/#145/#279/#555/#38 与 Cross #643/#645/#660 的摘要已指出可检验的机制或条件，不以关键词排除，只开下列各自的关键表/定理。#584 只审通用评测协议与汇总；#238/#377 限防御性聚合证据；已列明的范围外/安全排除止于题名或题摘，不开正文寻找无关增量。

| New 确版 | 已核决定性证据、反证与作者判断（日报同步不在本次写入范围） |
| --- | --- |
| #81 [Token-level LoRA v1](https://arxiv.org/html/2311.10847v1#S4) | **拟列标准，只收论文新增的刷新粒度证据。** §4 Table 1：同 Llama-2-7B、同四 adapter 比每 1/2/3/4 token 重算，均分 36.7/48.3/38.3/36.6，任务专用 adapter 40.0；每两 token 的 GSM8K/SQuAD 6.67/60.0 低于对应专用 26.7/80.0。[8 月公开 PushEvent 原件](https://data.gharchive.org/2023-08-25-14.json.gz) 14:41:53Z 指向 [`447e31b` README](https://raw.githubusercontent.com/jb-01/LoRA-TLE/447e31b1e578ed365a6e57354a252353282374fa/README.md) 及 [`evals.py`](https://raw.githubusercontent.com/jb-01/LoRA-TLE/447e31b1e578ed365a6e57354a252353282374fa/evals.py)：已有 token/prompt/静态组合的定性代码，论文栏为待发布，树中没有 Table 1 四档结果；不作机制首发。专用行不是同池静态或整样本的**定量**对照，无端到端时延和缓存测量，不支持「无额外推理算量」外推。 |
| #376 [MultiLoRA v1 PDF](https://arxiv.org/pdf/2311.11501v1#page=6) | **拟列，等参数多任务对照成立。** arXiv HTML 误展模板，使用同一 v1 PDF。§3 并行低秩分支+不同初始化，不作 token 路由；§4.2 Table 2：同 LLaMA-13B、同任务数据 mixture、同表列 2.9% 可训练参数，LoRA `r=96` 与 MultiLoRA `3×32` 均分 77.2→78.5、MMLU 49.7→52.6，但 BoolQ 89.7→89.4、RTE 87.0→86.9。单任务 Table 1 无普遍优胜；65B 同 1.8% 档 83.1→83.5、仍输全参 83.9。收益只支持在任务混合下比较分支/初始化设计，不从该面板单独归因于初始化或分支数，也不把参数相同当训练成本相同。 |
| #227 [PCB v1 PDF](https://arxiv.org/pdf/2311.11178v1#page=5) | **拟列，限同标注预算的采样失效条件。** §4.1/Table 1：CLIP ViT-B/32 每轮标注数等于类数、8 轮、3 次实验；七数据集均分 Random 70.54、Coreset 65.53、Coreset+PCB(AS) 70.17（改善但仍低于随机），BADGE 72.43、BADGE+PCB(AS) 74.36。Fig. 3 统计的是已标注样本真实类别计数的方差，PCB 在选样时用零样本分数推断候选类别，不用事后真标签充当可用输入；`AS` 另叠加类别描述分数，不能把其全部收益归于平衡。结论是固定预算应并报类别覆盖与随机基线，不是主动学习总优于随机、也不等同真实标注成本普降。 |

#### 其余具名 New/Cross：已核正文与停止条件

| 原榜位 / 确版 | 关键证据与处置（按条目止读，不重开榜） |
| --- | --- |
| #38 [MMC v1](https://arxiv.org/html/2311.10774v1#S6) | **不拟列，定点正文确认。** §6 Tables 3/4 分开自由文本的 ChatGPT 裁判与可直接计分的多选；在开源比较里 chart-to-datatable 多选为 MMCA 0.64 / LLaVA 0.33，但同项生成评分只有 0.08 / 0.00，两种口径不互换。正文为不同现有模型与 MMCA 比较，不是相同模型预算、有/无图表指令数据；能留作数据/评测线索，不能将跨模型分差归为某一训练设计的证据。 |
| #62 [ML-Compiler-Bridge v1](https://arxiv.org/html/2311.10800v1#S5) | **拟列，限调用边界。** §5.1 Tables 2/3：SPEC17 的 POSET-RL 原流程 10,342 s、gRPC/Pipe JSON/Pipe bitstream/进程内 ONNX 为 1,221/1,141/1,132/1,093 s；RL4ReAl 的 gRPC 5,572 s、进程内 ONNX 1/8 线程 291/248 s。持久化进程外方案已消掉很大一段开销，迁入进程内对频繁交互的 pass 另有收益；runtime、并发及序列化共变，不把整体差值归给单一 IPC，不是模型算子或生产 LLM 加速。后来的 [CC 2024 作者页](https://compilers.cse.iith.ac.in/publications/mlcompilerbridge/) 不替代本窗原榜。 |
| #145 [Score SDE Wasserstein v1](https://arxiv.org/pdf/2311.11003v1#page=10) | **拟列，限理论条件。** Theorem 5 把初始化偏差、离散化及估计 score 的误差传到 `W2`，需要光滑强 log-concave 目标、受控 score 误差和步长等 Assumptions 1–4。§3 Table 2 / Proposition 6 的若干 VP/VE 例给约 `Õ(d/ε²)`，Proposition 8 的高斯下界约 `Ω(√d/ε)`，两者不闭合；不能说复杂度最优，也不把 §4 图像实验当作满足这些分布假设。与 #645 的连续 ODE 扰动稳定性不同。 |
| #148 [Bit Cipher v1](https://arxiv.org/pdf/2311.11012v1#page=8) | **不拟列，定点正文确认。** §4 Table 1 的静态 POS/NER 探针有外部向量维数、语料、窗口不匹配；§5.1 Fig. 4 的 warm start 同时替换初始化和冻结/解冻日程，cold start 随机初始化且始终训练，未见用相同冻结日程隔离 cipher 的比较。只能支持组合训练演示，不足以把困惑度或算力变化归到输入表示。 |
| #279 [LucidDreamer/ISM v1](https://arxiv.org/html/2311.11284v1#S4) | **当窗不列，同核心正文已窗前公开。** Liang 等 `2311.11284`/EnVision 与同名 `2311.13384` 分家。[GH Archive 11-20 10Z 段](https://data.gharchive.org/2023-11-20-10.json.gz) 的公开 PushEvent `2023-11-20T10:11:14Z`（北京时间 11-20 18:11:14）指向主支 `42c2b67`；[该树确版 PDF](https://raw.githubusercontent.com/EnVision-Research/LucidDreamer/42c2b67a55d6d6718241512918ea3bc3a333e8d3/resources/supplementFiles/LucidDreamer.pdf) 实取全件，SHA-256 `38de3b5a4599ef240a7a89d44cbef5f88941a6c2d9ab20719b652046d1da5f9d`。旧 PDF p.7 已有 Fig. 5 NeRF/3DGS 内的 SDS/ISM 对照、28 提示 Table 1 及 2.37/1.25 排名，与 v1 的关键证据一致，不能当作本窗首发或新证据。只给较早归属线索，不改其他日报。 |
| #458 [PEG v1](https://arxiv.org/html/2311.11691v1) | **不拟列，保留可比结果而不做机制归因。** DuReader 的 8M 文档 Table 4：BGE-large→PEG 的 MRR@10 44.89→51.34、Recall@50 92.60→91.65，头部与尾部取舍相反；中间召回列正文/表头 @1/@10 互相矛盾，不采用。整套改变了数据、负例和课程权重，未给保持数据/负例相同而关掉课程的对照，不能作为任一项机制或端到端 RAG 改进的证据。 |
| #555 [MATTE v1](https://arxiv.org/html/2311.11919v1#S4) | **拟列，限双轴反演与指标。** Table 2 对只有层轴的 P+、只有时间轴的 ProSpect、联合双轴并带新损失的 MATTE，layout/style 0.22/0.20/0.24、color/style 0.20/0.19/0.26；Table 3 仅在 MATTE 内联合加两项正则，颜色/物体相似度 0.62/0.65→0.71/0.72。不能从跨方法分数隔离双轴本身，也不能从联合消融拆两项正则；指标是选定属性的 CLIP 代理，不是普遍因果解耦。 |
| Cross #643 [Bures/shape v1](https://arxiv.org/html/2311.11436v1#S5) | **机制达到拟列，首公开另保留。** Theorem 1 要中心化线性 Gram，正交对齐的 Procrustes 距离等于 Bures 距离，角形状距离余弦等于 NBS；§5 Eqs. 21–24 的 CKA 用欧氏几何，与 `NBS²` 只有依秩包络，双 rank=1 时界重合，不宜互代。以 [UniReps 作者版本入口](https://openreview.net/forum?id=ydiDTfdbzP) 的首次公开及同核心正文为日期恢复点；网页命中验证挑战，当前 [会务目录](https://unireps-2023.netlify.app/2023/publication/) 只证同家族，不提供首次公开时间。 |
| Cross #645 [Gaussian Interpolation Flows v1](https://arxiv.org/html/2311.11475v1#S6) | **拟列，限连续流正则性。** §2 Assumptions 1/2 要求有限二阶矩、绝对连续及指定几何类（如有界分布的高斯卷积）；§§4–5 控制速度场空间 Lipschitz 并得双向流，§6 Prop. 54 Eq. 33 在近似流边际上控制积分 `L2` 速度误差，得到末端 `W2²` 乘 Lipschitz 放大因子。核的是连续流稳定性，不是离散采样步数、训练泛化保证；[JMLR 版](https://jmlr.org/papers/v25/23-1515.html) 为后续版本。 |
| Cross #660 [Random Reshuffling v1](https://arxiv.org/html/2311.11841v1#S3) | **机制达到拟列，首公开另保留。** Assumption 2.1 每个有限和分量下界、梯度 Lipschitz，Lemma 3.1 特定步长；Theorem 3.4 给单次执行以 `1−δ` 概率触发停点并返回全梯度范数不超过 `ε` 的最后迭代，不是期望或历史最好点，更不是现代 LLM 优化器实测。HeavyTails [作者会务 PDF](https://openreview.net/pdf?id=PQn3PoSsPb) 已含同核心一阶结果，论坛端遇验证挑战；重开只核会务版首次公开时点，若窗前已公开，再单判 arXiv v1 的额外二阶分析是否为当窗增量。 |
| #584 [GPQA v1](https://arxiv.org/html/2311.12022v1#S2.SS3) | **拟列，仅评测协议和汇总。** Table 2 的 Extended/Main/Diamond 为 546/448/198，v1 已有 Diamond；按专家同意与非专家答错筛子集，筛后准确率有选择偏差。§4 汇总中 GPT-4 few-shot CoT 的 Extended/Main/Diamond 38.7/39.7/38.8，搜索+弃答回退为 39.4/41.0/38.8；非专家可查网、不用模型助手，协议与 GPT-4 不同。价值是区分专家分歧、辅助条件和数据筛选，不纳入题目、答案、素材或任何生物实验细节，不把协议当作实现了可扩展监督。 |
| #238 [Docta v1](https://arxiv.org/abs/2311.11202v1) | **拟列防御性证据，只作标签质量。** 正文 Tables 1/9：11 数据集平均 6.16% 为算法标疑/改标，并非人工普查。Table 9 有内部人工重标的 2,000 条选样（一半算法标疑，一半从未标疑池随机抽）；在这一固定测试集上原训练标→清洗训练标，BERT F1 47.33→53.89、GPT-2 41.27→55.16。不只在本算法“共识”标签上自证，但筛样富集而非盲选自然分布，不支持自然流行率或生产安全。不摘录样本、拒答边界或规避手段。 |
| #377 [防御检测 v1](https://arxiv.org/abs/2311.11509v1) | **不拟列，止于防御汇总抽核。** §4 Table 2 的正常类支持数仅 107，正常类指标在该作者构造的封闭集满分；没有独立自然流量、有意义的跨分布误报成本对照，不据此纳入部署可靠性。不读取或记录样本、阈值、构造和复现。 |

- **两个 Cross 日期的定点尝试。** `ydiDTfdbzP`、`PQn3PoSsPb` 的 `api.openreview.net/notes?id=` 与 `api2.openreview.net/notes?id=` 各两次身份查询共四次均 HTTP 403；两 note 的 `/forum?id=`、`/pdf?id=` 查同期 CDX（2023 年至 11-21，`statuscode:200`）四次均 `[]`。现有会务 PDF/目录不能锁公开日，空档也不证明无早稿。重开仅需可核的公开版时间和同核心正文；在此之前两条不进正面证据。
- **交接。** 16 条具名中 9 条作者拟列（含优先三条；主日报已同步的行不重复），5 条不列，2 条日期保留。安全排除 #40/#153/#231/#240/#268/#389/#526/#529 仍只做身份/边界筛查，不开正文追攻击步骤、可复现样本、双用途或暴力细节。没有重开 #421、#560/#228 或已处理原榜项。

### Replace：新增相邻版实取、处置与恢复点

原有 #760/#820/#821/#823/#975/#1029 沿用 [REVISIONS](REVISIONS.md)/[CALIBRATION](CALIBRATION.md) 的确版；不把本轮的新锚点混入那六项，也不读将来版替代榜中新版。下列链接均为旧→新；以下处置为作者建议，非独立复核。

| 原榜位 / 相邻版 | 实际变化及判断 |
| --- | --- |
| #752 oneDNN Graph Compiler [v1](https://arxiv.org/pdf/2301.01333v1)→[v2](https://arxiv.org/pdf/2301.01333v2) | **重要实测增补。** v1 pp.10–12 有 MLP/MHA 子图，不是整模型；v2 §VII/Fig. 9 补 IPEX CPU 的 BERT-Large、DLRM 推理，较 oneDNN post-op fusion 的平均吞吐 1.12×/1.15×；两项 INT8 的指定 batch（BERT 128、DLRM 32）为 1.18×/1.21×。不是 GPU/LLM 服务比较，端到端没有 TVM 数据。 |
| #769 Energy-Based Diffusion [v3](https://arxiv.org/src/2302.11552v3)→[v4](https://arxiv.org/src/2302.11552v4) | **重要正确性，仅报告。** 两版各 64 文件，`text/method.tex` 将两个标准正态相乘归一后的协方差由 `I` 更正为 `I/2`，负能量对数梯度的 `∇f` 更正为 `−∇f`；不是新 MCMC 方案，未见图表数据变化。 |
| #873 TokenFlow [v2](https://arxiv.org/src/2307.10373v2)→[v3](https://arxiv.org/src/2307.10373v3) | **重要评测增补。** 实取新版 33,821,687 B。`main.tex` 的 `tab:comparison` 新增用户偏好列和 Fate-Zero、Gen1、Rerender-a-Video；最后一项 warp-error 1.8 对 TokenFlow 3.0（×10⁻³，越低越好），但偏好列 71% 选 TokenFlow。旧共有行的 warp/CLIP 未变；新 `tab:recon` 关闭关键帧编辑，对照 DDIM 的 PSNR/LPIPS 25.32/0.14→25.74/0.13。误差度量与偏好分离，不称全面胜出或算法首发。 |
| #964 SAM-CLIP [v1](https://arxiv.org/src/2310.15308v1)→[v2](https://arxiv.org/src/2310.15308v2) | **重要评测增补。** `tables/representation.tex:tab:sam-head-refine` 新表 Pascal VOC mIoU 60.6（448px CLIP 单头）→66.0（1024px 双头），分辨率共变，不能隔离双头贡献；`tables/zeroshot.tex` 的 ImageNet/Places-365 分别 71.7→72.4、43.4→43.6，不是分割涨点。 |
| #1045 Tulu 2 [v1](https://arxiv.org/src/2311.10702v1)→[v2](https://arxiv.org/src/2311.10702v2) | **重要基线更正，仅报告。** 两版各 20 文件，只改 `tables/baseline_comparisons.tex`、`tables/mtbench.tex`。Zephyr-Beta 7B 的 GSM8K 14.5→28.0、BBH 48.1→44.9、AlpacaEval 85.8→86.3；其 MT-Bench 7.35 和全部 Tulu 行未改，不当成 Tulu 改版或训练增益。 |

- **相邻版已排除。** #927 [ELIP v1→v2](https://arxiv.org/abs/2309.16738) 的 VQA/NLVR² 表迁移，`tab:scale` 的批量、用时、召回行不变；`ms/GB`、PyTorch profiler 与 40% 为可调 `alpha` 的表述属澄清，旧版已有保留比。#943 [Lag-Llama v1→v2](https://arxiv.org/abs/2310.08278) 把高亮从 0.0607 移到已有 0.049 的 TFT，不改分数。#963 [记忆式 embodied agent v1→v2](https://arxiv.org/abs/2310.15127) 改摘要/引言/结语文字（冻结 LLM/键值记忆非新增），无方法和结果表差。#997 [human-like corpus v1→v2](https://arxiv.org/abs/2311.04666) 为引文键与参考文献调整，无训练实测增量。#1012 [ICL/GD v2→v3](https://arxiv.org/abs/2311.07772) 共 33 文件仅 `main.tex` 作者排序移动，不取后续 v4 当本窗证据。
#### 七个具名 Replace：旧确版定点复对

下表仅对旧确版与当窗确版改动判准入；五项拟列重要修订，两项有具体反证不列。未改动既有候选日期、评分或 Books，也不代签独立复核。

| 原榜位 / 相邻版 | 旧版对照与作者处置 |
| --- | --- |
| #773 Diffusion BC [v2](https://arxiv.org/src/2302.13335v2)→[v3](https://arxiv.org/src/2302.13335v3) | **重要评测增补。** v2 `text/5_experiment.tex` 已有专家损失归一化及单 Maze 消融（无/有 80.20%/86.99%），不是 v3 新机制。v3 `table/maze_dataset_size.tex` 新增按相同数据比例比较：25% 的 BC/DBC/Diffusion Policy 为 49.8%/71.2%/72.7%，75% 为 81.7%/93.1%/88.4%；DBC 并非在所有数据比例都优于 Diffusion Policy。新增 `table/expert_norm_ablation.tex` 六任务对照中的 Maze 94.7%→95.4%、AntReach 77.4%→76.5%（均值，3 个种子，差值小于各自标准差）。实际增量是同数据量及跨任务的适用边界；不拿新旧 Maze 表的差值归因于归一化，不推实际机器人表现。 |
| #798 Relevance Judgment [v1](https://arxiv.org/src/2304.09161v1)→[v2](https://arxiv.org/src/2304.09161v2) | **不列。** v1 的活动正文 `body/experimental-evaluation/{experimental-results,charlie}.tex` 已调用 `charlie-results`、`martin-results`、`DL-confusion-single-column` 三表；v2 改由 ICTIR frame 的 Part 5/6 调用，表内样本/矩阵数字不变。更清楚的分组表注（TREC-8 的 GPT-3.5 1,000 对、YouChat 每类 100 对）及 TREC-DL 的二值矩阵也已见 [ICTIR ’23 作者存档版](https://downloads.webis.de/publications/papers/faggioli_2023b.pdf) Tables 3–5；二值 Cohen κ=0.26，不是当窗新增评测。 |
| #816 PDP [v2](https://arxiv.org/src/2305.11203v2)→[v3](https://arxiv.org/src/2305.11203v3) | **重要正确性，仅报告。** 实看两版 `figure/idp_algo.png`（v3 的 `idp_algo_old.png` 与 v2 活动图同 SHA-256），并对 `sections/ablation.tex`：旧图/伪代码用 `W_l = topK(-abs(W), k)`，直接将返回的负值代入 `t = 0.5(min(W_h)+max(W_l))`；新版改 `W_l = bottomK(abs(W), k)`。选中索引可相同，但阈值不等价：用绝对权重 `[1,2,3,4]`、`k=2` 代入，旧 `t=1`、新 `t=2.5`，并改变后续软 mask 的输入。不是新剪枝方案，也未验证实际实现曾算错。另 `sections/result.tex` 的 BERT-base / QQP / 90% 目标稀疏率 acc/F1 由 90.9/87.7 更到 91.0/88.0，仍低于 dense 91.2/88.1；正文无重跑/误录说明，不能把该数值变化归因于公式修正。 |
| #832 VL Adaptation Robustness [v2](https://arxiv.org/src/2306.02080v2)→[v3](https://arxiv.org/src/2306.02080v3) | **重要评测增补，非参数列表注。** `sections/5-Analysis.tex` 的旧 CLIP-BART 表已含 full / multiple adapters 的 VQAv2 clean/RR 66.75/84.86 与 65.30/85.33；新版加 100%/12.22% 更新参数率，不把旧 RR 当新测。实际增量是同节新增 `fig:corr-both`：CLIP-BART、CLIP-T5 各比较 full/Single Adapter，在选定的图像×文本扰动交叉下，组合可比单模态降得更多（作者 `rebuttal.tex` 记 48 组补实验）；还新增 `fig:rad` 自然域迁移，CLIP-BART 的 full 表现弱，但 CLIP-T5 的 full 列第二。仅支持在该配对下需单独考察联合偏移；不是任意扰动都叠加或临床有效性。 |
| #898 Text-to-SQL benchmark [v3](https://arxiv.org/src/2308.15363v3)→[v4](https://arxiv.org/src/2308.15363v4) | **重要离线评测增补。** `sections/s4_04_exp_sft.tex:tab:0shot_spider_ss` 的 Spider-dev 同一 SQL 表示列，Vicuna-33B EX 43.7% 两版不变，68.5% 来自新增 CodeLLaMA-34B；同一 CodeLLaMA 在自然语言表示仅 40.3%，说明前端表示会影响模型比较。新增 `sections/s7_appendix.tex:tab:larger_llm` 中 few-shot DAIL-SQL 的 CodeLLaMA-34B/LLaMA-2-CHAT-70B EX 为 71.4%/59.0%；不同 checkpoint 不是控制训练语料的实验。附录按 11-08 API 单价估费，不是同执行配置的新实测时延。只支持离线模型与提示搭配，不是 DAIL 方法首发，也不涉及线上数据库操作。 |
| #905 Ensemble Disagreement [v1](https://arxiv.org/src/2309.05619v1)→[v2](https://arxiv.org/src/2309.05619v2) | **不列。** `emnlp2023.tex` 的 v1 实验段已用人工标签误差与代理误差之间的 MAE、已有 class-wise calibration 前提；v2 展开 MAE 求和公式并删去单个已校准网络的解释段，不改变定理等式、KPE 的实验组、结果正文或图资产。摘要 0.4% 最低 MAE、相对 silver labels 平均 13.8% 两版已有；本次新增伦理说明，未见改变代理准确度的实测。 |
| #956 Multiple-choice Calibration [v1](https://arxiv.org/src/2310.11732v1)→[v2](https://arxiv.org/src/2310.11732v2) | **重要受控评测增补。** v1 的 `3-emp_study.tex` 已有 MMLU 的 ZSL/5-shot ICL、ECE 与 `A`/`(A)` 格式对照，`4-analysis.tex` 已有仅改格式/选项/二者的 SFT 消融；v2 不重计这些，也不是新温标目标。实际增量是 `4-analysis.tex:fig:lora_exp` 的 DPO 配对及 `0-appendix.tex:table:synthetic-alignment`：Llama-1 7B 的合成题零样本从 base 70.3% 到 DPO-Format 95.82%，SFT-Format 63.47%、DPO-Choice 100%；正文同版 MMLU 验证中 DPO-Format 维持近似校准，DPO-Choice 更过度自信。只支持该设定下可分开测格式与答案信号；合成题准确率不是 MMLU 的 ECE，也不外推开放式回答或任意 DPO。 |

**复核入口。** 上批 3 个 New 与 5 个 Replace 的日报同步由主对话处理，#560/#228 仍为正面证据隔离的日期保留项。此批只交 #773/#816/#832/#898/#956 五个拟列及 #798/#905 两个有版差的排除做非作者校准；七个原具名相邻版待办已有作者处置。其余只沿上述 New/Cross 具名项或 #421 原条件重开，不以宽榜或整段替换作为待办，也不声明日级已验收。

## 后到归属与四项相邻版

以下替换前文 FIIG/Bures/PaRa 的暂定处置，不是新增同一家族。#421 FIIG 与 Cross #643 Bures 的非匿名论坛题名回执确认晚于原榜日期，#117 PaRaFormer 以确版随机初始化对照收窄，三项实际落稿已由[非作者回核](CALIBRATION.md#三条实际落稿与-56-增量复核)。OpenAI 某 slug 作者先回放 503、非作者后取 200 `data:null`，该结果只关闭一个回放请求的可取性，不补研究正文本身。

| 榜位 / 确版 | 差额和当前处置 |
| --- | --- |
| #762 [LDT v1](https://arxiv.org/html/2302.05507v1)→[v2](https://arxiv.org/html/2302.05507v2#S5.SS3) | v1 已有辅助预测与 5 个环境结果，v2 新 Table 5 及大约 60k 扩展人口。OpenReview 同题 `PDAflvlxYY` 的 `odate=1697213872796`（北京 10-14），当前附件同表。实际 note 详情、`/notes/edits?noteId=`、指定 Revision invitation 和固定哈希附件均遇 403；当前附件和现题摘不锁定早稿。只隔离同表差额，不再请求已知公开日。 |
| #819 [LABDet v1](https://arxiv.org/src/2305.13302v1)→[v2](https://arxiv.org/src/2305.13302v2) | v1 `acl2023.tex` 已有冻结表示、六语言训练/语料模板对照及英语 BERT 相关 `r=.59`。v2 `emnlp2023.tex` 展开模板和讨论，仍 `r=.59`，显著性门槛改写、Wikipedia/mC4 平均 `r=.97→.98`，未得到因果干预、独立部署行为或新增可转移系统机制。限定题目和探针口径，不纳入实质修订。 |
| #854 [Waypoint v1](https://arxiv.org/src/2306.14069v1)→[v2](https://arxiv.org/src/2306.14069v2) | 两版已含无／人工／学习子目标 AntMaze 消融，v2 正文引用旧附录不是新增结果。实际增量是 `neurips_2023.tex:table:delayed` 三个终点奖励任务，5 个种子；Hopper 的 DT 107.3±3.5，WT 有/无动作历史 103.9±3.0/104.2±2.4，收益非一致。[同题 NeurIPS 论坛](https://openreview.net/forum?id=BYywOFbRFz) `odate=1698949730411`（北京 11-03），当前同族会议版有 D.4，固定哈希与 ID PDF 都 403。只保留该表时点缺口，不用当前会议版给 11-03 补日期或宣布当窗。 |
| #881 [CG-Eval v2](https://arxiv.org/pdf/2308.04823v2)→[v3](https://arxiv.org/pdf/2308.04823v3#page=7) | 两份 PDF 真读，v3 §4.8/Fig.2 首次出现 55 学科抽样的 1,100 回答专家对照（τ≈.614）；v2 已有 Gscore 与模型分表。官方 [版本史](https://arxiv.org/abs/2308.04823)仅作版本身份，11-21 归属来自 Replace #881。OpenReview 精确题名查询无同题；没有为泛搜索扩大日期假设。新表仅报告，待非作者核现在正文；不采专科题例。 |
| #987 [SVT v1](https://arxiv.org/src/2311.01310v1)→[v2](https://arxiv.org/src/2311.01310v2) | 逐版对照活动 `neurips_2023_arxiv_version_final.tex`（排除注释表）：SVT-H-S 22.0M/3.9 GFLOP/84.2 ImageNet，A100 单样本 14.7 ms 对 GFNet-H-S 14.3 ms，频带混合消融也两版已有；该组可说明 FLOP 和延迟不同，但不是 v2 新结论，不纳入。 |

## 当窗机构目录与仓库续查

### 末核的两个追加修订

- #953 PELA：[v2 Tables 4–5](https://arxiv.org/html/2310.10700v2#S4.T4)相对于 [v1 同表](https://arxiv.org/html/2310.10700v1#S4.T4)替换 ToMe 工作点并新增 VQA；[11-12 固定树](https://github.com/guoyang9/PELA/tree/1aa58707392c0626fc2aa3b60c0e977a1abe2f2e)和[11-15 固定树](https://github.com/guoyang9/PELA/tree/6bda0a2ef7820047f4cb07aac6299c17e278bd05)均由 GH Archive 的公开推送定时。旧树只含实现和论文入口，不含所采新对照。仅以本窗原榜 v2 定表格，不重计早制品；详情见[非作者核验](CALIBRATION.md#有实质差额的漏筛修订)及日报 §4。
- #860 DragonDiffusion：[v2 §4 Table 1](https://arxiv.org/html/2307.02421v2#S4.T1)较 [v1](https://arxiv.org/html/2307.02421v1)新增点误差与准备/推理两账，但 [10-14 公开 note](https://openreview.net/forum?id=OEL4FJMg1b)的旧固定附件受访问限制，现附件有同表且曾更新，不能回填。只隔离该差额；能定时重开研究结果时才作为具名版本处理，不能移动既有日期。

- **OpenAI。** [20231121002357Z 的 Research 载荷](https://web.archive.org/web/20231121002357id_/https://openai.com/research/_payload.js)实读解压正文 202,353 B，SHA-256 `a480a72a22c9edcedfbb9523f89cd252dff0c0869edecdb2c813ef898db60e18`。用文字字段解析而非执行远程脚本，20 个 `publicationDate` 在 2022-05-28～2023-10-03，目录总 166；源窗北京时间 11-21，不将一次请求当全集。页 2 的路径式载荷同期精确 CDX 空，查询参数页和其他有效分页应按同期原页确认，不用首页冒充。
- **Anthropic、DeepMind、FAIR。** `www.anthropic.com/research` 和 `deepmind.google/discover/blog/` 查 11-20～22 UTC exact CDX，前者空，后者唯一在 11-22 13:23:31Z（下一报告窗），不能关闭本窗 Google。同范围旧 FAIR 有多个 200，实取[窗内 08:10:25Z](https://web.archive.org/web/20231121081025id_/https://research.facebook.com/) 81,515 B、SHA-256 `78de891f7aee6d3cbb90516a3f45874f43a82610fc75e0751cee707d46de6647`，六张旧精选卡及三个精选新闻，不是同期全文列表。新主机 `ai.meta.com/research/` 同范围唯一 11-22 00:52:40Z，已在目标窗右界之后。
- **代码与官方列表。** UTC 2023-11-20 16:00:00 至 11-21 15:59:59，GitHub commits API 的 `QwenLM/Qwen main`、`QwenLM/Qwen-VL master`、`QwenLM/Qwen-Audio main`、`deepseek-ai/DeepSeek-Coder main`、`deepseek-ai/DeepSeek-LLM main`、`zai-org/ChatGLM3 main`、`PaddlePaddle/ERNIE develop` 都返回有效 JSON 空数组，非请求失败、非机构全量。Seed 公开论文列表按语言标头 US 读取个别日期，不将其他窗口材料挪到本窗。
- **其他精确旧址。** `www.moonshot.cn/about`、`platform.kimi.com/blog`、`www.zhipuai.cn/zh/research`、`ernie.baidu.com/blog/zh/`、`www.minimaxi.com/blog`、`www.minimax.io/blog` 同范围 exact CDX 200 列表实为空。能接受本窗具名原件或同期可枚举目录时才关闭对应历史覆盖，结果不代机构发布为零。主任务仍未验收。

- **目录定点收尾。** 同一范围以 `https://openai.com/research?page=2` 和 `https://deepmind.google/research/publications/` 两确址查 CDX，均实返 `[]`，不能作为第 2 页正文或同日无条目。[Google 论文目录 JSON](https://web.archive.org/web/20231128054533id_/https://research.google/static/data/publications-7bc6baf2a08de25e4dfecca1a8af3ac918c8225faec85810cb9c7375959c8e1d.json) 同月载荷解压 20,678,041 B，取 `.publications` 共 15,115 条、`year=2023` 522 条，匹配 `language model|transformer|inference|diffusion|reinforcement learning|multimodal|vision.language|model serving|distributed training|retrieval.augmented` 共 72 个题名。每条标年、作者、venue、内部 ID/链接等，不能按日截取；[月度 Blog](https://research.google/blog/2023/11/) 原页精确日期卡 Nov 21 只列 Project Guideline。Google Research 与 DeepMind 需可定日确版原件或可枚举日期页，OpenAI 需其他同期分页或本窗具名研究原件，恢复不牵动候选日期。
