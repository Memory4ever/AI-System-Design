# 2023-04-21：来源检查与准入交接

窗口：2023-04-20 北京时间，UTC [2023-04-19T16:00Z, 2023-04-20T16:00Z)。作者检查始于 2026-12-25T09:15+08:00；此为作者记录，不是独立复核。

- [原始 CS 集合公告](https://web.archive.org/web/20230420110442id_/https://arxiv.org/list/cs/new)重放 200，原请求 11:04:35Z 重定向到 11:04:42Z。Thu, 20 Apr 23 三栏原始条目 275 New / 34 Cross-lists / 162 Replacements；这是原榜规模，不是候选或逐条审阅数。先对 12 个注册分类做同义主题检索，再查相关标题；排除受限领域，不作深入调阅。拒绝把 cross-list 当作新论文。
- [同期官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)中 Wed 20:00 ET 对应 Thu 00:00 UTC／08:00 BJT；榜头与同日重放不是精确公告时分。[DataCite 登记窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-04-19T16%3A00%3A00Z%20TO%202023-04-20T16%3A00%3A00Z%5D&page%5Bsize%5D=1000)共享查询实际返回一页 683 条，归窗仍按 UTC 半开区间检查。只用已核身份的论文登记字段形成上界；不按登记日期为论文或源覆盖赋值。

## 请主线程做首批准入校准

以下读自当窗快照完整摘要；评分和 Books 归属均为拟议而非验收。需比较原文确版和现章，尚不发 Books PRE。

| 材料 | 现有判断 → 增量 → 影响的设计选择 | 拟分及 owner |
| --- | --- | --- |
| [Chameleon](https://arxiv.org/abs/2304.09842v1)，登记 01:03:05Z | 直接作答不保证可调用异构能力；先生成模块序列，再执行以形成答案；比较一步生成与显式编排，而非证明任意任务可靠。 | 2+2+2=6；`AGENT-PLANNING`，工具契约不重复纳入 |
| [RankGPT](https://arxiv.org/abs/2304.09542v1)，登记 00:55:54Z | 点式/监督排序要求标签与固定域；提示式列表排序可用排名输出蒸馏至较小学生；改变部署时质量/标签与推理预算的比较。 | 2+2+2=6；`AGENT-RAG` |
| [NeuralField-LDM](https://arxiv.org/abs/2304.09787v1)，登记 01:01:46Z | 观察帧生成不携带可渲染的共享场景表示；分层场景潜变量承载神经场解码；比较生成多视角场景与单帧图像，不是 action-conditioned 世界模型。 | 2+2+2=6；`MULTIMODAL-GENERATIVE-PARADIGMS` |
| [EVAPORATE](https://arxiv.org/abs/2304.09433v1)，登记 00:53:21Z | 直接 LLM 抽取每份文档，成本随遍历增加；可复用抽取器集成并弱监督分配信任；影响重复结构化工作负载的编译执行选择，不把该结果推广到任意 Agent。 | 2+2+2=6；待证据比较 `AGENT-WORKFLOW` |

代表排除（可独立抽检）：

- [Promptify](https://arxiv.org/abs/2304.09337v1)：完整摘要所示增量是在人控制的迭代界面中使用现有模型建议提示与整理图像；指标对应用户工作流，不证实生成/条件机制或系统可执行性新边界。
- [Google DeepMind 合并](https://deepmind.google/blog/announcing-google-deepmind/)：站点标 04-20；已读核心内容，是两研究团队组织调整，不披露新的训练/推理机制；与 [Google 企业公告](https://blog.google/innovation-and-ai/technology/ai/april-ai-update/)同一事件。无需为该排除恢复精确时区。

主线程已明确通过上表四项的首批准入，以及 Promptify 和 DeepMind 代表排除；证据阶段按其实际边界处理，独立正式回执由主线程另记。

## 第二批准入与抽检交接

以下标题和完整摘要来自同日 CS New；最终保留 VLaMP、EC²、LipsFormer 及核准后补入的 MetaBEV。撤回家族只留必要识别。

- [VLaMP](https://arxiv.org/abs/2304.09179v1) 2+2+2=6，`AGENT-PLANNING`：仅文本目标不足以知道哪些步骤已完成；视频 action segmentation 和 LM-based forecasting 独立输入、可分消融；区别预测其余步骤与实际控制，不能由视频离线评价证明交互完成。
- [EC²](https://arxiv.org/abs/2304.09448v1) 2+2+2=6，`MULTIMODAL-EMBODIED-VLA`：纯视频/语言对比对齐不保两者互补信息；用无监督涌现视频符号作为第三视图，再针对少样本控制微调轻策略，检验 caption 替代与先验/训练预算。
- [LipsFormer](https://arxiv.org/abs/2304.09856v1) 2+2+2=6，`MODEL-TRANSFORMER-LAYER`：残差、归一化、attention 及初始化联合限制变化，而不只调 warmup；审理论域、消融和有无 warmup 的同规模模型、数据、训练长度，不能推任意 LLM。

补充代表排除：BIM-GPT 2304.09333（读完整摘要，动态提示模板做特定建筑信息任务；分类指标不证明新检索机制）；BRENT 2304.09649（读完整摘要，REALM 在挪威语迁移和 reader 拆用，有局部证据但尚未表明新检索机制或对既有 reader 取舍的反证）；MPMQA 2304.09660（读完整摘要，任务是特定手册、图文答案与统一模型，该伴随指标未给出新的多模态检索或规划机制）。

校准后纠偏：

- [MetaBEV exact v1](https://arxiv.org/pdf/2304.09801v1)经主协调独核补入 2+2+2=6，唯一 owner `MULTIMODAL-REPRESENTATION`。§3.2–3.4 允许真正变更传感分支；§4.5/Table 5(d) 见日报。真实少一路与补零是两个缺失协议。现 Ch23 的完整输入／缺一模态训练支持和按坐标与下游任务验收，均已有具体承载。New 榜与 `arxiv.content` 登记 `2023-04-20T01:02:07Z` 一致。
- [LLM as a Robotic Brain，2304.09349](https://arxiv.org/abs/2304.09349)：当窗早期版本的比较原已不足以独立证明拟议增量；现行官方记录标记作者撤回，亦由[同家族尾筛](../../../05/_sources/daily-20230502/TAIL_SCREEN.md)定点互证。不入选、不评分、不作机制证据或 Books。

## 机构实际停止点

- [OpenAI News RSS](https://openai.com/news/rss.xml)共享下载 1492 个 item，按原 pubDate 转 Asia/Shanghai，04-20 切片无条目；不冒充独立 Research 同期穷尽。
- [Google Research Atom 当窗](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-19T16%3A00%3A00Z&published-max=2023-04-20T16%3A00%3A00Z&max-results=50) totalResults=1，实际 1 条且无下一页：[TASC 原文](https://blog.research.google/2023/04/responsible-ai-at-google-research.html) `2023-04-19T11:12:00.002-07:00` 对应北京时间 04-20 02:12；完整读正文，是研究议程与已有 Data Cards／标注分歧工作的综述，未产生本日新机制、基准或采用合同。[月档](https://research.google/blog/2023/04/) 的 04-20 TiDE 在下一北京日 04:26，不计本窗。DeepMind 04-20 组织合并关闭；Google/DeepMind 的 research publications 另用官方域名做日期限定主题补检，结果无可确证的独立本日出版集合。
- [Anthropic Research](https://www.anthropic.com/research) 200，当代入口无日级旧档；[Alignment 入口](https://alignment.anthropic.com/)现站目录并未构成逐日新闻档。域名日期辅助查询只回引到已发布的 [Introducing Claude](https://www.anthropic.com/news/introducing-claude)（原文 03-14）；不记 04-20 为已完整检查。
- [Meta Research](https://ai.meta.com/research/) 200，主题日检用官方域名、模型/训练/推理/多模态词和 04-19～21 边界，只找到不支持当窗的结果；仍缺同期日级 Research 入口。
- [Seed 官方配置 US 的 2023 论文目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 200，`11/11, has_more=false`，各 PublishDate 转 BJT，临近为 2023-02-20 ByteTransformer 和 2023-05-25 Efficient Neural Music Generation，无 04-20；只证当前 US 目录切片、不是所有 ByteDance 作者发文。
- [ChatGLM-6B 主支 REST](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-19T16%3A00%3A00Z&until=2023-04-20T15%3A59%3A59Z&per_page=100)实返 4 条，19:11:34 BJT 的 [afe08a1 补丁](https://github.com/zai-org/ChatGLM-6B/commit/afe08a19ccadc8b238c218b245bb4c1c62598588.patch)仅更新 PROJECT.md 的第三方微调项目链接，不能成为 ChatGLM 新发布；其余为同类文档/链接线索，未作为代码机制。Research 同期目录仍缺。[ERNIE develop](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-19T16%3A00%3A00Z&until=2023-04-20T15%3A59%3A59Z&per_page=100) 200 空，不能代文心其他发布渠道。
- [阿里发行人 04-11 按日原公告](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)证实通义千问已现身，不能将 Qwen 整体记为不适用；仅原 04-11 事件与当前 Qwen blog 不能恢复 04-20 日档。

## 重要修订的准入交接

正文恢复到同一 Thu, 20 Apr 23 快照 Replacements；原始没有显式版本号时，以官方该日前最近/同槽可发布的历史提交确定 exact version，不把 v1 DOI 当作修订的登记。

- **DyLoRA [v1](https://arxiv.org/html/2210.07558v1) → [v2](https://arxiv.org/html/2210.07558v2)**。当日唯一 v2 提交为 04-19 04:28:24Z，榜后未再换版。yesterday 首版机制不重收，v2 新 §5.7/Table 6 与 Appendix C/Table 9 补 GPT-2 Medium 的 E2E、DART 和 WebNLG。同基座分不同 rank 有新的生成任务证据，DART rank 1 表中 LoRA 0.71 BLEU 对 DyLoRA 44.77，rank 4 比较则 LoRA 47.10 对 46.56，不能透露为全 rank 提升。归属 `TRAIN-LORA`；原 7× 是一组选秩多次训练成本对比，不是 v2 端到端 runtime。作者对比章需核生成任务、rank 分母和预训练参数冻结后决定“已有覆盖”或小增量。
- **NoisyQuant [v1](https://arxiv.org/html/2211.16056v1) → [v2](https://arxiv.org/html/2211.16056v2)**。v2 提交 04-19 17:30:33Z，当日 Replacements。v1 已有偏置后激活量化的机制和模型输出误差，不在本日重新评分；v2 Appendix E/Tables 8/9 新增已有重参数化上加偏置、32 vs 1024 校准与 ResMLP-24 扩域。W6A6 下重参数化 ViT-S 76.66 对改法 78.90±0.06，其他两例改善较小；只限指定激活/模型、校准与评测，不推广到 LLM、不同 kernel 或端到端服务。归属 `INFER-TENSORRT-LLM`，需核是否只报告局部增补。
- **Fighting FIRe with FIRE [v1](https://arxiv.org/html/2210.05038v1) → [v2](https://arxiv.org/html/2210.05038v2)**。v2 04-19 03:50:48Z、同期重发，v1 已有跨模型 pool 和重新判相关性造成指标变动的主要设计。v2 新 Table 5 和相邻段给过于宽泛的 caption 例子、以及限域/public API/人群说明；是旧 benchmark 约束的解释和公开边界，尚未发现新排名反转或收录基准改变，代表性修订排除待独立抽检。
- **HiLo [v4](https://arxiv.org/html/2205.13213v4) → [v5](https://arxiv.org/html/2205.13213v5)**。v5 04-19 12:04:13Z 提交、当日 Replacements；v4 主体已有高/低频注意力拆分，v5 新 Appendices C–E 给 window 规模、池化 Q 导致的下游插值/吞吐反例，以及单层同 14×14、12 heads、head-dim 64 的 CPU i9-10900X/RTX3090 实际对照。附录支持“更少前向 FLOPs 不保证更快，插值与内存访问要进预算”，不支持生产 LLM 服务或不同设备同倍率。拟作重要修订，`MODEL-SELF-ATTENTION` 或 `INFER-GPU-MEMORY` 窄选择，不在两章重复。
- **零样本视觉语言校准 [v3](https://arxiv.org/html/2303.12748v3) → [v4](https://arxiv.org/html/2303.12748v4)**确版 HTML 常规对读只变日期／版本路径；**Sabiá [v1](https://arxiv.org/html/2304.07880v1) → [v2](https://arxiv.org/html/2304.07880v2)**确版 HTML 的实差为署名与致谢，不作为新 benchmark 或训练配方。两项均从当日 Replacements 读取，作者提交不直接代替公告公开日。

机构定点复尝：`from=20230419160000` 到 `to=20230420155959`、`matchType=exact`、`filter=statuscode:200`、`limit=5`，对 OpenAI、Anthropic、DeepMind、Google Research、FAIR、Qwen、DeepSeek、Moonshot、MiniMax、Z.ai、ERNIE 共 11 个所列官方/历史入口，初轮未达，后逐一得到 200/空，未达到 limit。精确键举例：[Anthropic](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20230419160000&to=20230420155959&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=5&output=json)、[DeepMind](https://web.archive.org/cdx/search/cdx?url=www.deepmind.com%2Fresearch%2Fpublications&matchType=exact&from=20230419160000&to=20230420155959&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=5&output=json)。空索引限该键，不能代读过正文或穷尽。GitHub REST 重试通过，确认 ChatGLM 4 条和 ERNIE 一支空。

ChatGLM-6B 四条的实际补丁：`afe08a1` 将 Efficient-Tuning 加入 `PROJECT.md`，[`9f571c4`](https://github.com/zai-org/ChatGLM-6B/commit/9f571c42f218b589a769f392f3c0950658578bda.patch)重分 `README/PROJECT.md` 的社区加速、应用、微调链接，[合并 #719](https://github.com/zai-org/ChatGLM-6B/pull/719.patch)与[`a6af7c4`](https://github.com/zai-org/ChatGLM-6B/commit/a6af7c4bcb1569b24804812cf1e0f54cc59ebccc.patch)是同一转载部署笔记，不是四个发布。定点核被引用项目里机制可能新增的原始项目记录：[Efficient-Tuning #4](https://github.com/hiyouga/ChatGLM-Efficient-Tuning/issues/4)的实际运行问题 04-15、[ChatGLM-MNN README PR #2](https://github.com/wangzhaode/mnn-llm/pull/2)在 03-28、[JittorLLMs PR #1](https://github.com/Jittor/JittorLLMs/pull/1)在 04-02、[InstructGLM #1](https://github.com/yanqiangmiffy/InstructGLM/issues/1)在 03-24 已有公开痕迹，均早于目录提交。不按旧链接推断这些项目本日或全球首次发布，不代第三方逐版本普查。

**验收：**04-21 八个首公开家族及三个重要修订共十一项已进入正文，两个书稿 POST 已通过。[整日非作者回执](FINAL_INDEPENDENT.md)核了原榜全部位置、十一项证据、代表排除与实际 Books 段，认定通过。机构定点 CDX 与原补丁已收口；剩余外部保留项不得作为零发布断言，仅按日报 §5 定点重开。
