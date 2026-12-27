# Daily 2023-06-15 来源与首批准入

本对话作者范围只有 [当日正文](../../15/README.md) 和这里的材料。北京时间 2023-06-14，对应 UTC `[2023-06-13T16:00:00Z, 2023-06-14T16:00:00Z)`。不使用追补轮换榜；不恢复暂停来源。档案抓取时刻、稿件提交时刻、作者标榜日期与实际公开时刻分开记录。

## arXiv 原榜与筛选边界

- [同期 cs/new CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230613160000&to=20230614155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=180)实际返回 96 条捕获、8 个档案摘要。[最早旧榜](https://web.archive.org/web/20230613160837id_/https://arxiv.org/list/cs/new)和[最后恢复的旧榜](https://web.archive.org/web/20230614002433id_/https://arxiv.org/list/cs/new)都为 `Tue, 13 Jun 23`，543 New / 79 Cross / 400 Replace，旧榜 1,022 个唯一 ID 同序，排除而不迁移日期。
- [01:09:34Z](https://web.archive.org/web/20230614010934id_/https://arxiv.org/list/cs/new)、[01:12:33Z](https://web.archive.org/web/20230614011233id_/https://arxiv.org/list/cs/new)、[01:54:21Z](https://web.archive.org/web/20230614015421id_/https://arxiv.org/list/cs/new)、[15:57:45Z](https://web.archive.org/web/20230614155745id_/https://arxiv.org/list/cs/new)都实际标作 `Wed, 14 Jun 23`；四次 `编号<TAB>无版本号 ID<LF>` 的有序序列 SHA-256 一致：`767ac8028ba8cdfeeaf2647cb7b930333f99b1e7fb5183e523c7091f8ecf2b39`。`#1–291 New / #292–327 Cross / #328–520 Replace`。最后旧回放和最早新回放只用于可见性定界，不从它们推出服务器上线秒。
- 按相同 UTC 窗口和成功状态查询十二个主题分类 `arxiv.org/list/cs.{CL,LG,DC,AI,CV,RO,AR,PL,OS,PF,IR,MA}/{new,recent}`。`/new` 本轮复用已实测的 12 个空返回；`/recent` 初次有 9 个连接/TLS 失败，重试后 12 个均成功取得空 CDX 结果。无可读当窗 200 是归档缺口，不是说分类当天没有论文。主题筛选只覆盖与本项目有关的标题线索；不把 520 个 ID 派成 520 篇逐项证据审阅。

## 首批：可独核

[主协调首批非作者回执](./FIRST_BATCH_REVIEW.md)已经通过 #135/#287 标准证据、#152 深入证据及 #149 排除；只覆盖下表四项，不作整日验收。下表保留原校准材料与边界。

| 原榜锚 | 公开身份 / 版本 | 交叉复核点 | 边界及拟定处置 |
| --- | --- | --- | --- |
| #135 New | [2306.07596v1](https://arxiv.org/html/2306.07596v1) | §4 Eq.4、附录 §7.1 Fig.8、Table 2 | 普通物件；冻结基座、训练旁路。两组 FID 不同向，无普通物件子集专门对照。不以图示证明泛化。 |
| #152 New | [2306.07629v1](https://arxiv.org/html/2306.07629v1) | Table 4 的 0.05% CSR/混合/纯 dense；Table 5 的敏感度消融 | 保持卡、模型、生成长度与路径口径；不能把对 CSR 的加速说成超越纯 dense。 |
| #287 New | [2306.07967v1](https://arxiv.org/html/2306.07967v1) | 新增早于本窗的公开制品见下。只校准 v1 §2.2/§2.4 形式化及 §3/Appendix Table 5 真实新证据。 | 单一固定适配器，不把已公开的算子/搜索计作首次公开或把固定配置 `forward` 当静态产物；不推多适配器服务或 LLM 实测。 |
| #149 New（排除） | [2306.07622v1](https://arxiv.org/abs/2306.07622v1)、[v2 撤回版](https://arxiv.org/abs/2306.07622v2) | v1 是原榜材料，页面有 substantial text overlap 正式注记；v2 仅存撤回记录。相关早版、后续编号和正式版已定点对照，见下。 | 不以此作 GPT-4 推理强结论，不把可读 v1 当作未曾存在，也不把后续版本作当窗独立复制。 |

超出安全边界的线索在题面筛选即止，不展开，不作本报告证据。

## 首批确版与较早制品

- #135/#152/#287 的 v1 提交记录分别是 06-13 07:43:10Z、08:57:54Z、17:59:32Z；它们共用本窗原榜身份，前两个早于北京窗左端也不以此退档。#135 查作者论文目录为后续 ICASSP 条目，不用作早期 arXiv 公告证据。#152 的作者仓库 API 创建于 06-12 03:48:17Z；按其默认分支查至窗前、另查本窗都无存留提交。仓库创建本身不证明公开代码、发布内容或更早论文，仍以 #152 的精确 v1 正文复核。
- #287 有真正的早期公开制品：[GH Archive 06-06 14Z 小时片](https://data.gharchive.org/2023-06-06-14.json.gz)成功完整解析 180,805 条，`Arnav0400/ViT-Slim` 的 `PushEvent` `29565885534` 在 14:53:13Z（北京时间 06-06 22:53:13），`refs/heads/master` head 为 [3fe22ed](https://github.com/Arnav0400/ViT-Slim/commit/3fe22edadaa27f3f807b76fc314eb055dbc58f86)。相邻 15Z、16Z 完整解析 169,497 和 161,709 条，未见该仓的公开 Push/Create/Public 事件。该公开 push 的 [README](https://raw.githubusercontent.com/Arnav0400/ViT-Slim/3fe22edadaa27f3f807b76fc314eb055dbc58f86/GLoRA/README.md)及 [layer.py](https://raw.githubusercontent.com/Arnav0400/ViT-Slim/3fe22edadaa27f3f807b76fc314eb055dbc58f86/GLoRA/layer.py)已读；确有同名设计、supernet 与 evolutionary search 入口、A–E 支持项和固定配置的等效线性权重/偏置，不只是空仓或提交钟。改动列表无论文正文，早 README 无该论文链接或结果表。仅证明代码最晚这时已公开，不把 06-06 当作论文公布日、也不另写该日。06-14 的唯一可用新对象是论文的形式化与作者控制实验边界；如果独核认为不足过准入线，仅重新处置此候选，不搬原榜或其他日期。[现行官方 README](https://github.com/Arnav0400/ViT-Slim/tree/master/GLoRA#updates)所列 06-24 LLM 结果、08-15 权重另属窗外。
- #149：[2212.05206v1](https://arxiv.org/abs/2212.05206v1)已有 GPT-3.5 的认知反思测试与语义错觉协议，但不据此宣称十二月版已含 GPT-4 结果。六月版抽象层声称加入多版本模型结果；[2212.05206v2](https://arxiv.org/abs/2212.05206v2)在八月已复述相同核心比较，并与六月稿的撤回版列同一正式文章 DOI；出版方 [Crossmark](https://crossmark.crossref.org/dialog/?doi=10.1038/s43588-023-00527-x)显示正式版 2023-10-05 首发且状态 current。不能说后来的正式版被撤回，也不把同一作者链当独立复现。本窗需要校准的是这段版本/重复关系及未经独立证实的强认知判断，不需为十月已知制品重开本日。

## 作者预读的 owner 止点

这里记录作者读过当前正文后的 owner 对照。两批证据已按[首批独核](./FIRST_BATCH_REVIEW.md)和[第二批独核](./NEXT_BATCH_REVIEW.md)同步；Ch8 拟文不是 PRE 通过或书稿实写，不改变候选评分及日期。

- **#152，独核后仅报告。** [粒度与校准](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算)的 SpQR/OWQ 段已有逐坐标与整输入列的保护选择及两路执行成本；同章 LOOPS 的 CPU 段已有按输出行分别用 CSR/BCSR 的分工并以 profile 核 shape、分布与实际费用。SqueezeLLM 的 0.05% 旁路中重行聚集是独立的 GPU 历史例证，不能用总稀疏率代替测量；不把十行写成通用阈值，也不把 1.8 s 对 3.4 s 的收益冒充超越 1.5 s 的纯 dense。反证保留在日报，本轮不进入 Ch49 写前，不改书。
- **#37，Ch8 有限增量，待具体 PRE。** [Emergence](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#emergence现象指标与解释必须分开)已有同损失横轴匹配与非线性评分例；第二批独核确认量词 v1 的差额是固定评分、去掉欲测刺激。拟接在“除了换评分函数，还要检查横轴”段之后，候审文字与两侧原文见下。
- **#135，独核后仅报告。** Ch24 的 [Diffusion 与 Flow Matching](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态)当前已经区分参考条件与硬保真，也要求分开验内容、原观察和局部接缝。PhD 明确用了 ControlNet 结构并另外训练，差额为同域贴图/掩码的条件载荷和此协议的 scene/ref FID 反向，无普通物件子集的单测，不新增范式。
- **#287，有限准入独核后仅报告。** Ch30 [Merge 与动态 Adapter](../../../../../books/part-04-training-system/30-lora.md#merge-与动态-adapter-是两种资产策略)已有固定合并与在线切换的分工。早公开代码已覆盖支持项/搜索的机制；06-14 论文真正新的是代数表述和受限视觉对照，而非静态执行测量。§3 的 500 epochs、batch 64 限主 ViT-B 设置；Swin-B 表 5 只作独立质量对照，不写书。
- **#258，仅报告。** Ch76 [表示目标可以来自生成](../../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实)先区分生成 teacher、线上生成与 reader 回馈；正文要求分别验原文支持、召回和真实请求费用。生成引用采用/ROUGE 是具体教师标签，不是另一种事实权威。把 Table 1 和 Table 7 按不同分母留在日报，不新增长期规则。
- **#267，仅报告。** Ch77 的 [Outcome Reward 与 Content-level Credit](../../../../../books/part-07-agent/77-memory.md#从-outcome-reward-到-content-level-credit归因只能约束写入不能成为真值)及相邻 [对齐当前环境、目标与表示](../../../../../books/part-07-agent/77-memory.md#先对齐当前环境目标与表示)已有“回报不是事实、旧动作不替当前授权”。只提冻结模型下价值状态可移到外部；WebShop 同一初始化可输、训练误差不是线上收益，不追加受限案例段。
- **#324，仅报告。** Ch23 [从专用特征到统一协议](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示演进从专用特征到统一协议)已区分 CTC 候选与连续声学接口，并有候选热词与音频共同交付消费者及漏词/插词分验的例子。真正差额只剩实体前缀有助于联合任务、ASR-only 无保证的具体实验，不新增接口规则。
- **#406，修订排除，不入 Books。** v1 Table 9 已含 v2 Table 5 的各教师/学生同一组上限、完成率及准确率；没有目标窗的新实验支持。原候选日 `2023-06-14` 保留，排除依据见当日 §4。
- **#486，仅报告。** Ch49 上述段已经分开 OWQ v1 整列保护与 group metadata。v2 Table 8 只新增未分组与 g128 OPTQ 的同表实测参照；OWQ 自身数字仍归 v1，不改变目前分账和验证动作。
- **OpenAI 函数调用，仅报告。** Ch78 [从生成文本到环境转移](../../../../../books/part-07-agent/78-tool-calling.md#从生成文本到环境转移)已分模型提案、应用校验/授权、执行、观察与环境状态；历史 `0613` API 字段不构成另一套机制。

## Ch8 写前复核草案（#37）

状态：仅申请 PRE，作者未写书。插在 Ch8《Emergence：现象、指标与解释必须分开》中，等损失段与“这类反驳”段之间。三段依次为当前上文、唯一拟增段、当前下文；两侧不改。拟文只使用 [2306.07384v1 §3.2.2、Fig.1–2 和 §4.2](https://arxiv.org/html/2306.07384v1#S3.SS2)。

**当前上文（逐字）**

```markdown
除了换评分函数，还要检查横轴选得对不对。参数更多和训练更久都可能降低 loss；只用规模画曲线，会把这两类变化归到同一条解释。[一组受限的等损失比较](https://arxiv.org/html/2403.15796v1#S3)固定架构族、训练语料和分词，用预训练损失而非参数量对齐不同规模和训练进度的 checkpoint，再比较下游结果。在受测的 MMLU、C-Eval 上，把准确率换成正确选项概率或 Brier score 后，较高损失区间仍有接近随机水平的平台，之后才见明显改善。它表明只责怪离散打分不足以解释所测现象，却没有定位内部算法，也不证明跨语料或架构的相同损失意味着相同能力。比较时要保存损失的语料与统计口径、原始概率和任务分数；能力形成仍要用独立任务与其他证据判断。<!-- source-family:SF-2024-ARXIV-2403-15796 -->
```

**唯一拟增段**

```markdown
控制了评分函数和横轴，还可以问：拿掉输入中声称触发该能力的线索，原趋势还在不在？[量词理解的受限对照](https://arxiv.org/html/2306.07384v1#S3.SS2)固定句框与同一对候选续词，删去量词后仍用原词对的 surprisal 排序规则打分，得到近似的规模趋势。因此原曲线不能单独归因于量词处理：没有量词时，模型对续词的默认偏好也能产生相似趋势。若要检验模型是否响应量词，可固定同一个续词，成对检查加量词前后 surprisal 的变化方向，并保留无量词基线。这条负控限定的是所测句框与指标的解释，不证明模型没有量词能力，也不建立普适的逆缩放规律。<!-- source-family:SF-2023-ARXIV-2306-07384 -->
```

**当前下文（逐字）**

```markdown
这类反驳也不能证明所有新能力都是度量幻觉。某些任务可能涉及组合阈值、搜索、交互或训练分布覆盖变化，模型机制本身也可能发生定性变化。可靠结论需要同时检查：
```

## 机构具名处置

- **OpenAI 函数调用（新增校准）：** [厂商贴](https://x.com/OpenAI/status/1668668732347129856)的 [平台官方嵌入](https://publish.x.com/oembed?url=https%3A%2F%2Fx.com%2FOpenAI%2Fstatus%2F1668668732347129856)确认是 `@OpenAI` 发布该功能；状态 ID 按时间字段取毫秒为 06-13 17:16:42.814Z（北京时间 06-14 01:16）。交叉证据是 17:10:39Z 的当日原叶真正公开正文。当前 RSS 的 07:00Z 与两份实证不同，不当作原始上线时间；也不声称排除任何更早的隐含上线。只核 model-generated JSON 提案、应用验证和执行之间的界线。
- **智谱 WebGLM（新增校准）：** [原榜 #258](https://web.archive.org/web/20230614010934id_/https://arxiv.org/list/cs/new#item258) 锚指 [2306.07906v1](https://arxiv.org/html/2306.07906v1)，不是数全部 href 得出的索引；作者项目 README 的 06-14 发布记载相符。已查三具名提交文件 diff：ChatGLM-6B `27b04bc` 加 WebGLM 公告，`0be8a3a` 只加图片；GLM-130B `8f7d2e1` 加同一公告。三处都不是额外模型或新修订；不重复计家族。[HF 官方 revision API 的 `ee1a6b4`](https://huggingface.co/api/models/zai-org/WebGLM/revision/ee1a6b4)保留 05-28 有模型代码/分片的提交时间，但该 revision 的列表不含 README；[06-14 `4457cc1`](https://huggingface.co/api/models/zai-org/WebGLM/revision/4457cc1)则包含 README。现行 `private:false` 不证明五月的可见性，未下载权重；五月制品信号不改确切的 v1 论文事件，六月也不声称权重全局首发。Table 1、Table 7 独立依各自分母复核，另保 Table 4 无重叠子集反侧。
- **Google NeRF（贡献排除）：** 06-14 [官方原文](https://research.google/blog/reconstructing-indoor-spaces-with-nerf/)实读 Capture、Reconstruction 与 A scalable user experience。旧组件 [mip-NeRF 360](https://jonbarron.info/mipnerf360/)、[NeRF in the Wild](https://nerf-w.github.io/) 的逐图外观向量与 [Block-NeRF](https://waymo.com/research/block-nerf/) 的曝光条件均为引入，不算新学习机制。真实部署差额是逐场景训练并沿选定路径离线渲成 360° 视频，复用视频服务、以固定路线换取覆盖和编辑控制；不可推广为客户端实时 6DoF，不具备同预算、同质量的端到端成本对照。不纳入当前模型/训练/推理机制候选，保留实际工程处置而非仅称产品宣传。
- **Meta I-JEPA（技术重复排除）：** [官方发布](https://x.com/AIatMeta/status/1668652154897453056)官方嵌入验明作者及正文，状态时间 06-13 16:10:50.442Z；[合著者的代码/模型同条链接](https://x.com/ylecun/status/1668659230700867584)的官方嵌入亦回读，16:38:57.445Z。都是北京时间 06-14 的开放发布见证，不等于初次发明或逐权重上载钟。 [论文 v1](https://arxiv.org/abs/2301.08243v1)一月，v3 四月；所读官方博客仍宣介同一“预测遮挡块的表示而非像素”设计，不以同架构再入候选。GitHub API 仓库 creation 06-12 14:48:10Z、唯一初始提交 06-13 13:03:30Z，均不作证据证明它们当时已公开，或证明所有文件首次公开时间。只有具名的新制品改变可复核的长期设计条件时才重开，不为无实质增量请求上载秒数。

## 机构入口与实际止点

- **OpenAI：** [22:06:25Z](https://web.archive.org/web/20230613220625id_/https://openai.com/research) 与 [10:43:24Z](https://web.archive.org/web/20230614104324id_/https://openai.com/research/) 的 21 个按序内部文章路径相同（含 overview；原路径换行、SHA-256 前缀 `4ea2ae6ad4ee`）；另实取[旧 Blog 22:06:28Z](https://web.archive.org/web/20230613220628id_/openai.com/blog)及[10:43:40Z](https://web.archive.org/web/20230614104340id_/openai.com/blog)并解压，两次 21 条文章路径同序（前缀 `5e110984ee29`），函数调用居第 2。[官方 RSS](https://openai.com/news/rss.xml) 1,481 条，本窗精确过滤零条；具名函数调用项 RSS 标 06-13 07:00Z，当前官网 [公告](https://openai.com/index/function-calling-and-other-api-updates/)只显示日期。已实取并解压[旧版最早的本窗捕获](https://web.archive.org/web/20230613171039id_/https://openai.com/blog/function-calling-and-other-api-updates)，正文确含 `0613` 各型号与 `function_call`；旧叶路径查询有 22 个窗口捕获。首次可用档案不是首次公开的证明。
- **Anthropic：** [23:14:34Z](https://web.archive.org/web/20230613231434id_/www.anthropic.com/) 与 [11:01:00Z](https://web.archive.org/web/20230614110100id_/www.anthropic.com/) 首页均实际 38 个链接实例；按同域 `/index/` 等文章路径去重，只有同一个 `/index/core-views-on-ai-safety`，不打开超范围子题。[官方 News 历史回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)中 58 条 `publishedOn`，06-13 和 06-29 夹住本窗；同期 Research 与 News 精确路径仍没有成功回放。保留 News 与 Research 的取样边界。
- **Google：** [6 月官方目录](https://research.google/blog/2023/06/)出现 [Reconstructing indoor spaces with NeRF](https://research.google/blog/reconstructing-indoor-spaces-with-nerf/) 的 06-14 日期，部署/技术边界见具名排除。实取 [旧 DeepMind 16:27:02Z](https://web.archive.org/web/20230613162702id_/www.deepmind.com/)、[13:39:16Z](https://web.archive.org/web/20230614133916id_/www.deepmind.com/) 两次，去重后同序的 `/blog/`、`/research/`、`/publications/` 路径共 18 条（含栏目路由，SHA-256 前缀 `9a248c60cc9c`）；同序不等同于完整出版索引。[Google Research 05:58:12Z](https://web.archive.org/web/20230614055812id_/research.google/) 与 [10:50:25Z](https://web.archive.org/web/20230614105025id_/research.google/) 的 10 条论文导航卡同序（前缀 `9d1342b1a299`）。具名抽样：BiLex 已有 [2023-03 的 v1](https://arxiv.org/abs/2303.15265v1)，普通语音环境分离精确记录是 [2022 v1 / 06-04 v2](https://arxiv.org/abs/2203.15578)，首页卡不能改旧归属；Firestore 不是该主题的模型基础设施机制。现行 `research.google/pubs/`、旧 `research.google.com/pubs/`、旧 `www.deepmind.com/research/publications` 和其旧 `/blog`、`/news` 均没有当窗精确 200 回放。
- **Meta：** FAIR 根的当窗 5 次均实际取回。[21:38:59Z](https://web.archive.org/web/20230613213859id_/https://research.facebook.com/) 7 条本域 article href，连续 [01:46:02Z](https://web.archive.org/web/20230614014602id_/https://research.facebook.com/)、[02:31:59Z](https://web.archive.org/web/20230614023159id_/https://research.facebook.com/)、[04:48:45Z](https://web.archive.org/web/20230614044845id_/https://research.facebook.com/)、[06:44:24Z](https://web.archive.org/web/20230614064424id_/https://research.facebook.com/) 均 8 条同序（按去 query 的 `/blog/<leaf>` / `/publications/<leaf>` 哈希前缀 `3ad3d40a6597` → `4f00333d2c38`），唯一新增链接为动画重定向，不作为本组语言/多模态基础模型新机制；不从首页 feature link 的变化推正式出版时间。旧 FAIR `publications/`/`blog/` 和现行 `ai.meta.com/research/publications/` 无当窗 200。I-JEPA 博客、公告和论文分列如上。
- **Qwen / DeepSeek：** 博客/Research 精确日窗 CDX 无 200；按 `[2023-06-13T16:00Z, 2023-06-14T16:00Z)` 指定 GitHub 默认分支提交范围，`QwenLM/Qwen`、`QwenLM/Qwen-VL`、`deepseek-ai/DeepSeek-Coder`、`deepseek-ai/DeepSeek-LLM` 都为零。仓库 API `created_at` 为 Qwen 08-03、DeepSeek-Coder 10-20 和 DeepSeek-LLM 11-29（均 2023 UTC），只给这些仓库定界，不泛化到组织全域。
- **Kimi / ERNIE / MiniMax：** 当窗精确 CDX 无 200，当前 [Kimi Blog](https://platform.kimi.com/blog)、[ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[MiniMax 中文技术博客](https://www.minimaxi.com/blog) 及 MiniMax 英文入口作目录边界，不冒充同期。[MoonshotAI GitHub 组织](https://api.github.com/orgs/MoonshotAI) 2023-03-28 已创建；列当前最早创建的仓库，`.github`、`moonshotai.github.io` 都早于本窗，但两者在此次 UTC 范围的默认分支都无提交，下一仓库创建于 2023-11-10。`PaddlePaddle/ERNIE` 默认分支与显式 `sha=develop` 按上述 UTC 窗口均实际返回空提交数组；`develop` 历史路由 CDX 无 200。[官方 ERNIE 服务版本页](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)仅为服务发布旁证。[MiniMax-AI GitHub 组织](https://api.github.com/orgs/MiniMax-AI) 创建于 2025-01-14，最早可见主仓 MiniMax-01 同日；Agent Tech Blog 精确 CDX 亦无当窗 200，不能排除公司在该组织创建前曾向其他官方入口发布。
- **Z.ai：** 现行官方 Research 精确日窗 CDX 无 200；GitHub 提交查询给出 [ChatGLM-6B 27b04bc](https://github.com/zai-org/ChatGLM-6B/commit/27b04bce90b34e719375576cc67ff5374bb2f38a) 07:04:38Z、[0be8a3a](https://github.com/zai-org/ChatGLM-6B/commit/0be8a3ac4eab8a7c62ca8d42c24c63f1620e6105) 07:03:09Z 和 [GLM-130B 8f7d2e1](https://github.com/zai-org/GLM-130B/commit/8f7d2e1b7ad6e6f6780b4250bda3b46c1e53aa5f) 06:57:48Z；这是提交记录，尚未核当时的公开推送或具名技术首发。
- **Seed：** 官方 Research 与论文目录精确当窗回放缺失；官方英文文章 API `article_type=1/2` 返回 11/0 条，未见下一页。[官方 GitHub 组织](https://api.github.com/orgs/ByteDance-Seed) 创建时间为 2025-03-12；当前最早可见 repo `decoupleQ` 为 2024-04-19（可能由原 owner 迁入），不足以覆盖 2023 的字节技术发布。当前列表限制不证明历史零。
- **MiMo：** [小米披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)可界定 MiMo 线在 2025 年才开始，限此槽。
- **腾讯混元：** 继承暂停，无请求或恢复动作。

## 主题筛选与修订止点

- #37 量词 exact v1 的无量词 negative control 与 §4.1/§4.2 已落本日报；v3 名称变化并不是逆缩放方向反转，v1 和 v3 均讨论替代评价下 most 型的逆向。#267 REMEMBERER 只收 WebShop 普通模拟 shopping，#324 只收普通语音接口/理解，表 2 的联合任务及表 3 ASR-only 边界在主稿，待校准。#486 v1→v2 同表新增直接分组对照，已入正文，只处理当次修订。
- 已对 arXiv 原榜做有界主题查询：语言模型及 LoRA/量化、生成与视觉语言、RAG/Agent 以及模型 GPU/训练/推理资源，使用名词变体与高信号标题补检；在四个实际日期回放中只解析一次相同有序 ID 序列，另对旧批作身份隔离。其余标题不派成全文任务。#254 [人类标注来源案例](https://arxiv.org/abs/2306.07899v1)是单项众包摘要任务的文本/行为代理估计，不是人类数据真实性分母审计方法已验证，不列候选、也未核其他领域。#468 [TextDiffuser v3](https://arxiv.org/pdf/2305.10855v3) → [v4](https://arxiv.org/pdf/2305.10855v4) 两版都是 32 页，表 1–6 同口径； v4 附录加图书封面资料来源短说明，未改变主要两阶段结构或量化比较，排除为重要修订。
- #394 [Complementary Explanations v1](https://arxiv.org/pdf/2211.13892v1) → [v2](https://arxiv.org/pdf/2211.13892v2)：Table 5/6 新增 relevance/diversity 权重扫描与 5 次随机顺序。只单一池/code-davinci-002/BERTScore，GSM 的 66.7（λ=1）、68.2（.6/.5）、63.5（0）支持此实例不宜纯多样性，不形成通用 MMR λ 或顺序无关规则；v1 已有 MMR 方案。Ch8 已把示例选择、截断和其他上下文变量纳入评估；作者暂排除重要修订，接受按设计反证抽核。
- #406 [Reasoning Teachers v1](https://arxiv.org/pdf/2212.10071v1) → [v2](https://arxiv.org/pdf/2212.10071v2)：**重复证据／修订排除，原记录日 `2023-06-14` 不变。** 精确 v1 的 Table 9 与 v2 Table 5 的全部四种模型和八个长度工作点对照均已存在，拟引 GSM8K 行逐项相同；只变编号/标签、截断作用域注释、粗体和 Random 参照。不能将旧实验计入本窗，也无 Books 采用。
- #441 [eP-ALM v1](https://arxiv.org/pdf/2303.11403v1) → [v2](https://arxiv.org/pdf/2303.11403v2)：新增 Table 7/8 比较，其中 eP-ALM-L 的 3→5 beams，VQA v2 54.90→54.92，GQA 42.99→42.95；未计实测时延，不能从捕获的推理开销方向或对照他模型推新 adapter 效果。仅作已有模型解码超参及非匹配跨模型对照，不另入候选。
- 机构入口：上面具名事件已完成日期/身份的作者判断；还需非作者校准。多入口机构的缺失目录并不由这些事件回填，剩余组织级覆盖只在有相应同期原件时恢复。
