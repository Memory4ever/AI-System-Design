# 2023-05-20 独立整日复核

复核者：05-11～05-19 切片作者，未撰写 05-20 日报及当日书稿。
结论：通过。原 33 个首次家族、定点追收的 3 个首次家族及 5 项重要修订均完成独立复核；Ch66 实际写后通过。验收范围限已声明的主题、时间窗和来源边界。来源保留项不计作覆盖通过；日报完成状态由作者同步。

## 窗口、实读范围与停止点

- 北京 2023-05-19 自然日，UTC `[2023-05-18T16:00Z,2023-05-19T16:00Z)`。以 [11:29:55Z 同期 arXiv 官方 CS 原榜](https://web.archive.org/web/20230519112955id_/https://arxiv.org/list/cs/new) 的 1,278,880 字节实存回放复算：三栏均为 Fri, 19 May 23，New #1–376、Cross #377–430、Replace #431–651；651 个唯一主 ID，原顺序 ID 哈希 `e18a8ac590d23ac378e131975958a967358a342da29cadb08ca7852fa3aa09fb`。只查模型、训练、执行、生成、多模态、评价、Agent 与检索相关线索；未把 651 条作为逐项题摘队列，不以提交时刻、DataCite 或捕获秒点代首公开。
- [两批独立准入](ADMISSION_INDEPENDENT.md)复用，包括 PromptingWhisper 的 Cross #420 与精确 DOI、AnalogNAS/mLongT5 的补证。不重读其已核准的全部题摘；本回执核对决定性对照与反侧。最终表有 34 个 arXiv v1 与 2 个 Meta 首次事件，另有 5 个不重复评分的 Replace 家族；§4 有一一对应的 41 个证据标题。
- 实读两个 OpenAI 同窗回放：原件均 161,573 字节，渲染研究入口相同，所见最新是 [05-09 作者原文](https://openai.com/index/language-models-can-explain-neurons-in-language-models/)；现存 News RSS 1,492 条，本窗 0，仅限这两个入口。Google 当窗 Atom 两条：TubeViT 05:08、PAIR 01:12（北京时）。[TubeViT 博文](https://research.google/blog/sparse-video-tubes-for-joint-video-and-image-vision-transformers/)与[旧 v1](https://arxiv.org/abs/2212.03229v1)的稀疏 tubes 和共享 ViT 相符；[PAIR 博文](https://research.google/blog/responsible-ai-at-google-research-pair/)的 LIT 0.5 有 [2022-12-02 发布工件](https://pypi.org/pypi/lit-nlp/0.5/json)，其 PromptInfuser 也有 [2023-04-19 出版记录](https://api.crossref.org/works/10.1145/3544549.3585628)。两篇博客未给可独立重计的机制结果；[同期 Pubs 内容文件](https://web.archive.org/web/20230520075545id_/https://research.google/static/data/publications-5e68ed40932c3b354ff91572e417b76c02b1311baf33c67cd1abf07175919510.json)实解析 14,951 条、2023 年 225 条，只有年字段可作统一切分，不代日档或 DeepMind 列表。
- Meta [Newsroom 时间原字段](https://about.fb.com/wp-json/wp/v2/posts?slug=metas-infrastructure-for-ai&_fields=date,date_gmt,link)为 `2023-05-18T16:00:00Z`，恰落本窗起点。工程线原件可定案，不反填 FAIR 论文档。其余机构沿用 [作者已登记的查询边界](DISCOVERY.md)：只算精确档案键、已读切片、单仓分支或官方年档。终审读到作者重试 [ERNIE 精确日窗 CDX](https://web.archive.org/cdx/search/cdx?url=ernie.baidu.com%2Fblog%2Fzh%2F&matchType=exact&from=20230518160000&to=20230519155959&output=json&filter=statuscode%3A200)的实存空数组，与 §2 记载的 HTTP 200/空及 develop 单支空结果相容，不据此裁机构无发布。§2 的 arXiv 停在 #651，终态只覆盖既定主题；§5 已明确在具名技术公告、同期带日期目录或等价公开记录取得时逐源定点重开，隔离为不用于正面证据、Books 或无遗漏断言。Hunyuan 暂停，未访问。

## 原 33 个首次家族：证据与处置核对

| 核对范围 | 实读结果与接受条件 |
| --- | --- |
| PYoCo、PTQD、Paxion、TextDiffuser、VideoFactory、Diff-Pruning、DragGAN | PYoCo v1 PDF 表 3 两种时序噪声 FVD/IS 不齐升；PTQD 表 1 的 250 步 LDM-4 把校正、位宽与耗时各记；Paxion 表 1 比同一 Patcher 的 VTC 与额外 DVDM，不代 fuser 或外部任务；TextDiffuser 表 4 的 OCR 和 FID 不同向；VideoFactory 表 2 窗口内比较不与数据扩张合并；Diff-Pruning 表 3–4 的打分步与采样步不同；DragGAN 表 1 单点误差和编辑时间不齐降，原项目回放与论文同一事件。 |
| KaRR、逐 token 隐状态分解、Tree of Thoughts、SpeechGPT、PDDL 域内规划、VisionLLM、GPUSQ-ViT、TrueTeacher | KaRR 表 3 的模板方差不是知识量；固定前向的分解不等删 token 重跑；ToT v1 的 Game of 24 为表 2，填字有误剪，未等调用；SpeechGPT v1 §5 人工案例不是正式同预算级联试验，仍需语音解码；PDDL 表 1 在留出域内任务上用 10 seeds × 30，去 CoT 在 Heavy 反优；VisionLLM 表 3 专用读口/坐标粒度只限对应任务；GPUSQ-ViT 表 2 按 A100/Orin 与各自 batch 核对，不将稀疏和精度当同一因子；日报 §4 已把 Falsesum 改为由模型按人工设计规则扰动参考摘要，TrueTeacher 复用下列 PRE/POST。 |
| Meta MTIA v1、RSC 二期 | MTIA 官方文的片上规格和五类 DLRM 性能/瓦各按口径，未配平通用 LLM；读 [RSC 旧计划](https://ai.meta.com/blog/ai-rsc/)、[二期实机](https://ai.meta.com/blog/supercomputer-meta-research-supercluster-2023/)与本窗 Newsroom，16,000 GPU 先已公开为目标，新的是达成状态和 3-level Clos 披露；不以峰值或拓扑算有效训练吞吐。 |
| TIP-CLIP、AnalogNAS、Masked LM scoring、PiP-MColl、Language Models Meet World Models、Brainstorm、DSD、CoFactSum | TIP-CLIP §6 的 0.842 F1/0.014 MRR 是另一个训练目标，原配对 MRR 0.937 且标签由 CLIP 辅助建立；AnalogNAS §VII 有实测/模拟口径，但正文与表冲突见下；Masked LM 表 1 是同 RoBERTa 的不同遮盖，不成归一联合概率；PiP-MColl 128 CPU 节点 64 B 的 Allgather 与单独 baseline 反退，不是 NCCL；World Models 表 1–3 有原语言 PPL 反退和个别任务移除监督变好；Brainstorm 表 1 样本数不配平前端调用；DSD 表 2 的新读出并非相同基座/监督逐因子对照；CoFactSum 表 4 的 ROUGE 与事实读数可反向变化，不证明真实因果。 |
| OpenShape、Catch-Up Distillation、DDLM、UNIWEB、LLMScore、Evidence of Meaning、PromptingWhisper、mLongT5 | OpenShape 表 3 以无 LVIS 重叠组对照，数据和骨架未全配平；CUD 表 2 的 15 NFE 单次训练与 1 NFE 加最终蒸馏分开；DDLM Fig. 1 的停止代理与表 5 最终 50 步另记，AR-NLL 不代墙钟；UNIWEB 表 4 分开置信触发和显著片段学习；LLMScore 表 1/2 的人评相关不消除描述器开销与漏失；Evidence of Meaning §4 的语义重定义确是探针控制而非模型内部因果实验；PromptingWhisper §3–4 外部视觉提示会使三种较大多语模型在本对照下降，代码切换 ASCEND 22.1→21.3 另记；mLongT5 表 3/4 的跨语摘要和 4K/16K TyDi QA 不拼同任务。 |

[AnalogNAS v1 §VII/Table IV](https://arxiv.org/pdf/2305.10459v1#page=9)的正文报 T500/ResNet32 为 92.05%/89.87%，其引用的表却列五次实测均值 92.07%/89.55%。修订后的 §4 按表并明列冲突，验收仅保方向和既定硬件测量口径，不将模拟执行时间或功耗称为芯片全图实测。

## 五项重要修订与代表性关闭

- Bamboo v2/v3 对读：旧 MAE 质量/宽深已在 v2，v3 B/表 6 才并列训练算量与每 TPUv3 core 实吞吐；B/L/H 约 0.9×，分档 128/128/256 核，不授 offload 生产净收益。
- 推理蒸馏 v1/v2 对读：旧子问拆解不重报；新 StrategyQA 的生成支持事实与只学答案反例成立。修订后的 §4 和 [v2 表 2](https://arxiv.org/html/2212.00193v2#S4.T2)一致：GPT-2 XL（1.5B）为 60.51→58.07，Large（774M）为 61.10→55.90。原论文 §5 文字将前组误指 Large；作者首轮发现稿的同一标签以本勘误为准。两档退步方向一致，非通用因果结论。
- GRAIN v1/v2 对读：v2 新规整及 QNLI 5% density 的 95→25 个 head；M40、128×512 下 4×→约 6–7× 与 QNLI/SQuAD 变化不齐。不从形状统计认证端到端服务。Neural Comprehension v1/v2：旧编译候选、旧任务反例不重报；D.3/表 6 新 T5-large 末字符 CPU 103.739→104.134 秒是等序列数/等长 batch 1 的累计耗时，不是服务单请求。LMEye v1/v2：新同 BLIP-2 型号对照在 OK-VQA 与 VQAv2 反向，VCR 有提示不合规缺测，旧视觉读口不重报；训练亦改变，不能单归视觉模块。
- 代表性关闭：复用 2 项首批排除（综述 #4、未实施 position #21）和 RWS #301 的题摘与定点实证校准；另核 6 组 Replace 前后原件。Unlimiformer 既有 PRIMERA 结果；LLM2Loss 的新表不是同人群对比可采用的普适损失诊断；PKG 已有生产者/消费者扫参，后版增加部分展示与分数细列，不是已配平的新机制；Data Kernels 新说明 exact SVD 的 bootstrap 扩展压力，保该限制但无替代方法或新的受控结果；CoScript 的相关主表与任务不变；MemoryBank 未见训练/记忆机制及评价变化，不从脚注删除推安全。补看 #103 教育导读摘要的反侧，但仅限其场景；#168 数值表征摘要依赖表征相似度到人类反应时间的链接假设，当前不足以改变模型架构或数值接口。未审其余原榜条目全文；不将范围外或不宜采用的主题当作正面研究证据。

## 定向补入的三个首发家族

- [#200 X-IQE v1 §3.4、§4.2–4.3/Table 1](https://arxiv.org/html/2305.10843v1#S4.SS3)：同 MiniGPT-4 的直接打分、加分析提示、再加评分格式得到 alignment Pearson 0.118/0.082/0.263，跨子任务条件另列；非数值响应影响评分覆盖。与 LLMScore 外置图像/对象描述器不同，按同一评审路径的输出协议窄命题准入，标准完成、仅报告。
- [#364 QA4RE v1 §5.2–5.3/Table 2–3](https://arxiv.org/html/2305.11159v1#S5.SS2)：同 text-davinci-003 的 TACRED vanilla RE 为 F1 48.1，四种 QA 模板为 56.6/59.4/48.7/50.1；表 3 另按含无关系（NoTA）的 macro F1 和正负关系指标评价，不是另换 NoTA 输出格式。支持定点检验任务接口与模板敏感性，不将差额归因于训练语料；标准完成、仅报告。
- [#376 Instruct2Act v1 §4.4/Table 2](https://arxiv.org/html/2305.11176v1#S4.SS4)：六种普通桌面仿真任务、三个泛化档，未处理、仅图像、仅掩码、两者皆用为 51.0/50.0/83.0/84.1，部分任务加入图像处理反退。准入仅为具体感知接口消融，不采用实物部署、通用行动权限或安全主张；标准完成、仅报告。

三条来自同一可读 New 原榜，均已写入 §3 和 §4，评分均为 2 + 2 + 2 = 6。未扩大到无关附件、全榜逐项重审或 Books 新写入。

## Books、当前校验与恢复

- 复用 [TrueTeacher 非作者 PRE](BOOKS_PRE_TRUETEACHER_INDEPENDENT.md)及[非作者实际 POST](BOOKS_POST_TRUETEACHER_INDEPENDENT.md)；实读 Ch66 当前唯一 `SF-2023-ARXIV-2305-11171` 的边界段，含 LF 的行哈希仍为 `9655c01afa6126ac4f89adb20ba82d07b29aa2cc4c6cf0d2169ffcd9990e2da6`。T5-11B 固定、源域 100K 增广、独立 target、QAGS-X 单切片反侧和另验放行点的取舍仍在。读回 Ch79 分支/验证、Ch24 字形布局、Ch49 格式与可执行稀疏路径，以及 Ch36 训练可观测口径，支持本批相应的“已有覆盖”。本复核未写 Books 或日报。
- `validate_research --report` 对本次回读的进行中版本通过，不代本回执的语义复核。作者落完成态时请同步 §1/§5/§6、去掉 §4 首段残留的“尚未写 Books”、用上述 NoTA 评价口径、确保三条新增行与 §3 表头连续，再校验完成版。不需重读未改证据。
