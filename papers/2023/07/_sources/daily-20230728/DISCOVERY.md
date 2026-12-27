# 2023-07-28 Daily：实际发现与首批位置

唯一窗为北京时间 2023-07-27，UTC `[2023-07-26T16:00:00Z, 2023-07-27T16:00:00Z)`。本轮主协调为该日作者，仅持有本日 README 与 _sources；没用 Catchup、未碰暂停源，未改旧报告日期。

## 原榜与边界

| 原榜回放 | 公告段和停止点 | LF 无末尾 LF 的 ID SHA-256 |
| --- | --- | --- |
| [CS 00:47:25Z](https://web.archive.org/web/20230727004725id_/https://arxiv.org/list/cs/new)；复对 [01:47:29Z](https://web.archive.org/web/20230727014729id_/https://arxiv.org/list/cs/new)及[15:34:34Z](https://web.archive.org/web/20230727153434id_/https://arxiv.org/list/cs/new) | 07-27 New 264 / Cross 26 / Replace 151，末 `2307.13617`，三份顺序相同。 | `f105d281a0b18e5409f073ebb9ce664f53f9437dde61392c14962ee022f0556c` |
| [eess 01:19:01Z](https://web.archive.org/web/20230727011901id_/https://arxiv.org/list/eess/new)及[01:52:26Z](https://web.archive.org/web/20230727015226id_/https://arxiv.org/list/eess/new) | 同期 20/24/21，末 `2307.12171`，两份同序。只补受注册主题约束的语音与模型评估。 | `61915a99045a19c3b60088406e8a14326d2f23fe8461daf66cb54ea5c87ee9c6` |
| [stat 01:31:07Z](https://web.archive.org/web/20230727013107id_/https://arxiv.org/list/stat/new)及[15:11:49Z](https://web.archive.org/web/20230727151149id_/https://arxiv.org/list/stat/new) | 同期 17/11/21，末 `2307.13364`，两份同序。只补学习、评价和具体优化边界。 | `5482ee312822597b5a9af80332af6a9a4d2ce96e4e990edebdf5fc620c743f1e` |

以当窗 CDX `from=20230726160000&to=20230727155959`、精确 `/list/{cs,eess,stat}/new`、HTTP 200 和 digest 分组复算，返回 68/64/62 指针；只用真正取到并读的 HTML 判断原榜。三分区仅按 ID 合并并查主线主题，不将宽列表都设逐项任务，也不将捕获时刻冒充公开时钟。

## 首批校准

后批都由 [非作者回执](FOLLOWUP_INDEPENDENT.md) 对确版复核。#416 的 v2 把 RHO loss 明列为算法 4，但 v1 已把代理训练、全数据预计算与在线选择前向分开，并已给统一时间预算反侧；两版实际 Fig.4 不是所称新增情况。#420 v2 只补单 A100 80G，Table 5 的 65B/2-bit、17.8 GiB 加载显存、5-shot Base/LoRAq 的 22.6/44.4 两版早已有，不把累计机型披露计成新训练显存或关键成本证据。两个原拟重要修订移出正表，保留各自精确日期及本次改判记录，不改已有归属。#438 逐页版差仅版本戳，不作为新实验。

CS New #17, #58, #76, #111, #126, #144 的精确证据与评分提案在 [日报 §3–4](../../28/README.md#3-候选与判断)。已读同期完整题摘，实取 PDF 和局部必要段、逐表条件。代表排除：#77/#109 明确为病变/病理任务，不查技术正文；#161 明确是攻击研究，停止不取方法；#175 完整题摘为 ChatGPT 应用分类综述，没有可复查新机制或边界反证。#162 和 #229 有具体差额，未塞进首批准入或作明示排除；#416/#420/#438 仅在同窗原版有真正改变时收修订；尚待核 #148、#251、#256 等评估主题和两个次类的净新项。

## 机构初始实取

13 个精确 [历史 CDX](https://web.archive.org/cdx/search/cdx) 路径中只有 OpenAI Research 有 3 个索引指针：07-26 16:46:51Z、19:24:11Z、07-27 14:14:43Z；其余精确路径无指针并不证明站点无新材料。RSS 1,487 条在北京时间 07-27 为 0。Meta Newsroom 查询响应有 3 行，其中 18:05:02Z 的选举研究已在本窗 UTC 16:00 截止后，待细读 09:09:43Z、14:02:30Z 的两页；API 的 after/before 不能直接当 UTC 筛选。Seed 现行 API 同 US 请求头实际 2023 年论文 11，博客 0，均无下一页。Qwen/ERNIE/Z.ai 的 GitHub 日期请求非 200，不作零。其余具体具名线索和实际停点后续先按本日主稿 §2 续做。

## 机构定点读回

- [OpenAI 16:46:51Z 原页](https://web.archive.org/web/20230726164651id_/https://openai.com/research)与[翌日 14:14:43Z 原页](https://web.archive.org/web/20230727141443id_/https://openai.com/research/)实际可读。两个 HTML 字节指纹不同但已提取 Research 首屏卡片同序，均从 July 6 的 Frontier AI regulation 退至 05-31 process supervision、05-09 neuron research。它是档案当时的策展页，不是日期精确的全部技术输出；仅在符合业界工程主线的具名本窗 Research 正文或可裁索引到达时恢复。
- [Meta/India AI 当窗正文](https://about.fb.com/news/2023/07/meta-and-india-ai-to-foster-advancements-in-ai-technologies-in-india/)，09:09:43Z，写 MoU 与未来资料规划，无当窗发布的可复查数据集、模型、训练法或独立实验；[WhatsApp video messages](https://about.fb.com/news/2023/07/video-messages-on-whatsapp/)，14:02:30Z，消费应用说明，排范围，不核其安全或传输技术。另一条 18:05:02Z 转北京为 07-28，严格排出。不用这两条补 FAIR 研究日期目录。
- [Google Research 七月 Blog](https://research.google/blog/2023/07/)实际列日期最大为 07-26，下一为 07-23；[DeepMind 原档](https://deepmind.google/blog/page/11/)的 [RT-2](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/)作者标签为 07-28，之前可见具名为 07-21 气候总结。RT-2 不由日标签补造本窗的确切先行全文日期；需核具体作者稿；不借 Blog 代 Google Pubs。
- [Anthropic Alignment 原目录](https://alignment.anthropic.com/)的 2023 年七月邻接两条仍标 07-18；当窗旧 Research 无可取 200 指针。Qwen 自述开放家族起点 08-03、DeepSeek 现存官方仓首条创建于 10-20、Kimi 现存平台历史起于 2024；三个当前记录均非同期研究日档。
- [ChatGLM2 README 差分](https://github.com/zai-org/ChatGLM2-6B/commit/f01259efb46bdca93ef8d54bbc59b8ba9aba1a61.patch)与[同提交元数据](https://github.com/zai-org/ChatGLM2-6B/commit/f01259efb46bdca93ef8d54bbc59b8ba9aba1a61)支持 07-27 11:42:47Z 的提交字段和 C-Eval 12B Chat 新增一行，不支持新权重发行或从 61.6→57.0 推断 Chat 训练的净因果。参数化模型仓的日期查询空不表示无材料。
- [百度千帆旧更新表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023年7月)实读 07-27 两行：一行有 Llama-2 Chat 三档部署以及 ERNIE-Lite-4K-0704 SFT/推理部署预置；一行说明 Llama 2 API。都是采用/目录事实，不代表新增训练算法、Serving net gain 或跨部署兼容。07-28 的请求文档/助手另属窗外。MiMo 与 MiniMax 区分公开模型起始披露和月级产品线。

## 尾部筛选与实质版差

CS 审阅分组覆盖多模态融合/生成、模型表示和训练、评价协议与计算约束；eess 定点核转录与音频生成，stat 定点核采样/受限学习和评价。#186/#261、#273/#280 与副榜同 ID 合并。#17、#58、#76、#111、#126、#144、#148、#162、#229、#251、#256 的确版正文与四个副路新增按 §3/4 逐条回读。#175 应用综述只读题摘；#77/#109 和 #161 等明确不合范围不取技术内容，宽榜无逐篇全文义务。

- **#338** v1 小规模展示与 v2 数值评估分开；收 v2 §4/Fig. 4 的匹配训练条件及种子、步数比较，不把概念首创重收。**#356** v1 已有数值交互估计及单模态对照，v2 §4.2/Table 3 增加人工参照和分歧；只采新的普通多模态评价切片。**#398** v2 更正同设表值，并非新实验；出版方处理的[作者勘误帖](https://github.com/acl-org/acl-anthology/issues/2682)及已实读附件为 07-26 02:38:53Z 的早证。07-27 的公告位置保留，不将勘误重复计入候选。
- **#327 AudioLM** v2 的 §IV 训练场时间和辅助报告细节不改变已有分层声学 token 条件机制和主表。**#333 GP** v2 Table 1 与正文仍总结原有 free-energy 单调性和 posterior 双下降，补表达和引文，不做新 theorem 或把结论推到语言模型。**#368 SwiftFormer** 既有 ImageNet/手机延迟已在 v1；v2 Table 2 补已有 EfficientNet/EfficientFormer 比较行，但配置选择没有新主对照或配置校正，本窗不重记注意力机制。
- **#372 TATU** v2 算法与附图使现有截断流程更可查；v1 与 v2 的参数比较仍在相同离线模型 rollout 和五种子口径。**#379 Maillard** 正文重排及附录补证明展开，未给影响本项目选型的模型/运行条件变更。**#383 Null-text** 两版的实验节点、可提取正文长度同；未发现新指标或中心结果。**#421 SMT** v2 摘要基线算量表述变、主文配置仍为 32M/7.7 GFLOPs；Table 4 起先按同图像/检测规模解读，未列新的主实验。修订不以页面、字数或单处宣传语作为入选依据。受限主题不扩读。

## 末轮独立复核发现

- **CS New #60 WebArena**：[07-27 00:49:58Z 的 arXiv 摘要/导向](https://web.archive.org/web/20230727004958id_/https://arxiv.org/abs/2307.13854)、[作者项目页 14:19:50Z 实取](https://web.archive.org/web/20230727141950id_/https://webarena.dev/)与当窗 New 对齐。定点 CDX 实查 07-24 到窗尾，作者主页首读 07-27 14:19:50Z、摘要首读 07-27 00:49:58Z、精确 PDF URL 无 200 指针，不能用空 PDF 指针覆盖其余正证。[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2307.13854)的 07-27 01:06:11Z 登记仅支持当窗记录。[HF 日期查询](https://huggingface.co/api/daily_papers?date=2023-07-26)返回两个不同字段 07-25 18:59:32Z / 22:59:32Z，后者与 [arXiv v1 提交](https://arxiv.org/abs/2307.13854v1)完全一致；不是窗前同版公开正文，也不以四小时差补时区。较早仓 `b454f2dc` 提交的 README 有项目说明，提交字段不证同期公众可取完整论文。只收当窗有原文正证的评价协议及配置级结果，不宣称代码制品同日首发。
- **CS New #85 Points-to-3D**：[DataCite 登记](https://api.datacite.org/dois/10.48550/arXiv.2307.13908)在 07-27 01:07:29Z，作为原始 New 公告的旁证。用 v1 的局部几何/外观分责和实际两种量尺做窄准入，不用 ACMMM 接收标签当公开日；未取到可证早于当窗的同试验正文。采纳聚焦评价，不写入 Books。
- **Z.ai 具名早源补回**：[CodeGeeX2-6B 公开 PR #3](https://huggingface.co/zai-org/codegeex2-6b/discussions/3)创建 07-27 12:09:11Z、合并记录 12:13:35Z；[更早精确 README](https://huggingface.co/zai-org/codegeex2-6b/raw/4658913a1dc0c7d0e63f970d198da038fab2e15a/README.md)已有模型及量化框架。留作已有制品兼容/数值修正，不把它当本窗新基座、权重质量或性能声明；不得与 ChatGLM2 评测更新合并。
