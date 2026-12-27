# 2023-06-07 Daily：来源范围与排除复核

复核者：Codex 会话 `01a29bc9-7c6c-7493-a400-9378388a720c`，非日报研究主稿、Ch36 提案和写入作者。2026-12-22 +08:00。仅复核北京时间 2023-06-06，UTC `[06-05 16:00, 06-06 16:00)`。**结论：具名排除 8 项可关闭；arXiv 覆盖/准入未通过，20 个具名线索待作者处置，不是 20 个已入选项。** 本回执不代整日通过。未用 Catchup、未恢复暂停源，未触及其他日期。

## 实际来源范围

- **OpenAI / Anthropic / Qwen：** 实取 [OpenAI RSS](https://openai.com/news/rss.xml)，解析全部 1,487 项的 `pubDate` 并转北京日期，当窗 0；近邻 05-31 过程监督与 06-13 API 发布，未读范围外条目。计数是本次 RSS 快照，不改历史 1,481 项。实取 [Anthropic 旧 News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)，嵌入 `publishedOn` 的 05-24 Circuits Updates 与 06-13 Accountability 夹住目标日，目标日无同目录条目；独查 [同期 Research 精确 CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&from=20230605160000&to=20230606155959&output=json&filter=statuscode%3A200&limit=20) 返回 `[]`，不是旧 Research 全目录无发布。[Qwen 作者发布表](https://qwenlm.github.io/zh/blog/qwen/) 确认开源 Qwen-7B 为 08-03；[阿里云当时公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 已在 04-11 介绍通义千问。8 月起点只限开源线，不是家族首次出现。
- **Google / Meta / Seed / 智谱 / 百度 / DeepSeek / Moonshot / MiniMax：** 复用 [发现与停止点](DISCOVERY.md)、[FAIR 的 75 路径与六卡边界](FAIR.md#查询和处置)与 Dalton 的[外部原件独核](EXTERNAL_REVIEW.md)。实核 Google [06-06 博文](https://research.google/blog/visual-captions-using-large-language-models-to-augment-video-conferences-with-dynamic-visuals/)指向已发表 CHI 与 VC1.5K；以已核准确切公开树的 05-25 上界排除数据首次公开，不把博文日期当制品首发。历史目录、Seed 第 12 条实体及 Talkie 技术稿仍须相应具名原件；不重做已完成的恢复，不用采样捕获、后发索引或 06-16 Android 商品记录替这些缺口。MiMo 仍只覆盖该模型线，Hunyuan 未访问。
- **MLSys：** 重取 [正式 Accepted Papers API](https://mlsys.org/api/q/search_papers?slug=mlsys&calendar_year=2023&limit=50&offset=0)，`total=46`、实得 46、两具名题目均在其中，到页尾停止。复用 AutoScratch 确版 PDF 同一性及可见上界的独核；会议目录、展示日与 #815 arXiv 修订均不能给 AutoScratch 首公开定日。
- **arXiv：** 复用 [13:05:59Z 同期原榜](https://web.archive.org/web/20230606130559id_/https://arxiv.org/list/cs/new)的 New #1–655、Cross #656–741、Replace #742–1183，按 ID 去重后 1,183 个榜位。2026-12-22 就这一页使用榜上 Subjects 与标题做以下四路定点补检；对 New 命中读完整题摘，Replace 用确切父子版核差。一个题名/主题词不能自动入选或排除。共 29 个具名命中，条目在下文都有去向；这是用于验证原候选池的有界查漏，不是把 1,183 条或全部子类变成逐项必审。首轮宽松词面浏览只用于选择窄检方向，不作为已关闭的筛选集。本次不逐子类恢复独立总榜，不能据这一页声明全类别证尽；发现共同漏项后重开受影响主题，不无限扩池。

| Subjects 任一匹配 | 实际窄检标题词（不区分大小写；连字符等可作任意单字符） | 原榜命中 |
| --- | --- | --- |
| cs.CL/LG/AI | mixture of experts、adaptive inference、model pre-training、tensor train、task-adaptive reference、Scientific Debt、token-wise decomposition、DecompX、prioritized training | #224 #295 #431 #484 #535 #559 #561 #815 #1091 |
| cs.DC/AR/PL/OS/PF/LG | large model inference、photonic tensor core、declarative framework…sparse tensor、memory optimization methods、GPU scheduling、shard…train、dynamic voltage…offloading | #45 #149 #1019 #1043 #1157 |
| cs.CV/RO/AI/LG | counterfactual world model、training priors、VisualGPTScore、provable dynamic fusion、ordinary vs stochastic、text-guided diffusion、mobile devices within、compositional generation、text-to-behavior、vision-language…robust | #13 #57 #80 #172 #178 #981 #1174 #1175 #1176 |
| cs.IR/MA/CL/AI | middle-trained…neural search、retrieval augmentation、SelfEvolve、in-context…influences、pre-computed memory、model merging、merging weights、analogi…reasoning | #556 #575 #917 #938 #980 #1145 |

## 已核排除

已在日报 §5 完成的 #1、#11、#690、#912 和 #1143 不重新签。追加窄检样本如下；#815 独立 PRE/POST [另见实际回执](TUTEL_PRE.md#实际写后通过)。

| 原榜 | 这次实际确认的排除依据 |
| --- | --- |
| New [#224 TART v1](https://arxiv.org/abs/2306.02175v1)；New [#431 GALM v1](https://arxiv.org/abs/2306.02592v1) | 前者四个文本分类数据集验证任务特定原型重映射，不足以改变基础 LM 的 ICL/训练选择；后者面向带文本异构图的图任务预训练与下游迁移，原题摘未给可迁入本项目基础 LM 的新约束。是具体范围/贡献排除，不按语种、模型规模或榜段排除。 |
| Replace [#917 v3](https://arxiv.org/html/2212.09849v3) → [v4](https://arxiv.org/html/2212.09849v4) | 当窗是 v4，不误比 v1→v2。归一化 363 个文表块、240 个公式标注及图引用序列一致，RegMean §4/5、附录 D 没有当窗机制或对照变化；不把项目链接当新 release。 |
| Replace [#1145 v1](https://arxiv.org/html/2305.17626v1#A2) → [v2](https://arxiv.org/html/2305.17626v2#A2) | 主文结论不变。差额集中在附录 A.2 表 3/4，标题压缩、移除各行反复写的 OPT 标签，并把原 GPT-3 175B 行具体化为 text-davinci-002、其余为 OPT。数表与排序没有改变；保留模型身份澄清，不报新增模型试验。 |
| Replace [#1157 v1](https://arxiv.org/html/2305.19533v1#S5.SS3) → [v2](https://arxiv.org/html/2305.19533v2#S5.SS3) | 方法/对照文表差额仅 HEATVit→HEATViT；Figure 12 对应的 energy/fps 两图实取字节指纹逐对相同，不引入新 A100 或 FPGA 实测。 |
| Replace [#1174 v1](https://arxiv.org/html/2306.00937v1) → [v2](https://arxiv.org/html/2306.00937v2) | 核训练、普通游戏目标、短/长时域限制及 Figures 4–5：可见文字差额为排印/表述，公式序列相同；定点实取 `4.2_final_perf_mineclip.png` 逐版字节相同。不把新版图名或标点算新对照。 |
| Replace [#1175 v1](https://arxiv.org/html/2306.00974v1) → [v2](https://arxiv.org/html/2306.00974v2) | 对比摘要、主结果和附录；此次文字差额仅引用呈现及拼写，139 个公式标注一致，主结果图 `EXP-attText.png` 两版字节相同。仅签本次报告与图的版本差，不扩展到后版。 |
| Replace [#1176 v1](https://arxiv.org/html/2306.00980v1) → [v2](https://arxiv.org/html/2306.00980v2) | 312 个归一化文表块及 273 个公式标注一致；五张实际图资源逐版均 HTTP 200 且 SHA-256 一致（含补图）。移动推断主张已在父版；不重收。 |

## 须作者处理的漏项

以下编号来自同一原榜。New 段与作者 v1 完整题摘、Replace 段与各精确版史和差额绑定。榜位证实当日 arXiv 事件，不假定全球首次；作者还要定点核更早同版、重复、准入与证据，更新日报 §§2–5，再由非作者审其正式处置。**原有 24 家族不改分、不改日、不因新增线索被重审；下表不算作者新增候选。**

| New 当窗 v1 | 需要明确准入的理由 |
| --- | --- |
| [#13 Training Priors](https://arxiv.org/abs/2306.01755v1)、[#57 CWM](https://arxiv.org/abs/2306.01828v1)、[#80 VisualGPTScore](https://arxiv.org/abs/2306.01879v1) | 分别是反转配对的先验频率反证、结构遮挡加反事实读出的视觉接口、把字幕文本边缘概率与图像条件证据分账；不是三个普通图像指标。核匹配人口、原模型和任务边界。 |
| [#45 DVFO](https://arxiv.org/abs/2306.01811v1)、[#149 Caching/Multiplexing](https://arxiv.org/abs/2306.02003v1) | 端云卸载与频率联合控制值得按边缘范围判定，不将普通 DNN 外推至 LLM；响应缓存和模型选择联合优化的代价分解直接进入推理主线，不把表格设定当实际服务 SLO。 |
| [#172 QMF](https://arxiv.org/abs/2306.02050v1)、[#178 ODE/SDE](https://arxiv.org/abs/2306.02063v1) | 质量波动下自适应融合的理论条件，以及 score 误差出现时点使 ODE/SDE 优劣反转；核理论假设、小实验与可采用边界，不能因属于消融或局部理论而跳过。 |
| [#295 SWEET](https://arxiv.org/abs/2306.02307v1)、[#484 Tensor Train GPT](https://arxiv.org/abs/2306.02697v1)、[#535 COMET](https://arxiv.org/abs/2306.02824v1) | 分离早退头的共享梯度、改变 GPT 训练参数化并自定义前后向、用可微树门控与局部搜索分别改变稀疏选择和优化。核各自对照，不能从参数减少推吞吐或从任务分数推 MoE 执行收益。 |
| [#556 Retrieval middle training](https://arxiv.org/abs/2306.02867v1)、[#559 Scientific Debt](https://arxiv.org/abs/2306.02870v1)、[#561 DecompX](https://arxiv.org/abs/2306.02873v1)、[#575 SelfEvolve](https://arxiv.org/abs/2306.02907v1) | 同微调协议拆开预训练域与骨干；重调旧基线检验收益归因；把逐 token 分解贯穿非线性与读出；把普通编程任务的解释器反馈和语义验证分开。前两项有具体对照而非综述，后两项需保留解释忠实度与执行诊断的限制。 |

| Replace 精确差额 | 为什么不能按父稿跳过 |
| --- | --- |
| [#938 LUMEN v1](https://arxiv.org/html/2301.10448v1#S2.SS3) → [v2](https://arxiv.org/html/2301.10448v2#A2) | v2 加 Table 1 的 FLOPs/存储并改字节口径，加附录 B 的 Figures 11–12。新时延对照使用 MQA，和原主结果 checkpoint 不同；不能沿用父版 FLOPs 当新证据。 |
| [#980 ICL influences v1](https://arxiv.org/html/2302.11042v1) → [v2](https://arxiv.org/html/2302.11042v2) | 从 6 模型/10 任务换为 8 模型/9 任务，加入 LLaMA 组和负选择对照；摘要末例 22.2%→16.3% 同时改变所报模型。不是同人口或单纯修辞。 |
| [#981 Compositional Diffusion v1](https://arxiv.org/html/2302.11552v1#S4.SS2) → [v2](https://arxiv.org/html/2302.11552v2#S4.SS2) | §4.2 的 noise/energy gradient 符号与附录 B 的 KL/MSE 推导变更，§2.1 也纠正反向条件索引。需核推导和受影响的组合解释；暂不主张方法或结果新做。 |
| [#1019 Memory Optimization v1](https://arxiv.org/html/2303.14633v1) → [v2](https://arxiv.org/html/2303.14633v2#S5) | v1 以 Papaya 性能模型为核心，v2 改为分场景指标，§§3–5 比最大吞吐、给定吞吐的可运行模型尺寸、时间与租赁成本，并补 GPU 数量对照。须按 v2 实验清点版本增量，不把单机 8 卡对照泛化。 |
| [#1043 TeAAL v4](https://arxiv.org/html/2304.07931v4#S5) → [v5](https://arxiv.org/html/2304.07931v5#S5) | 当窗 v5 唯一检出的正文变化是 §5 Gamma 映射示例第 30 行时间维度末项从 `M` 到 `N`；公式、图引用与其余可见块未变。是示例正确性信号，须明确更正影响范围，不称新增架构或 benchmark。 |
| [#1091 Token-wise Decomposition v1](https://arxiv.org/html/2305.10614v1#S6) → [v2](https://arxiv.org/html/2305.10614v2#S6) | 表 2/3 新增随机词/最近同 POS 朴素基线；后者在 personal pronoun 为 36.80，而归因方法 26.55。新增对照收窄可解释性而非只更换排版。 |

**恢复点：** 先让作者处置上列 14 个 New 线索、6 个 Replace 信号，尤其 #149/#535/#57 与 #938/#1019/#1091。随后仅在受影响主题补足检索/停止记录并独核改稿；无须重开已隔离的外部原件或已核 8 个样本。候选池不完整前整日 §6 不通过。
