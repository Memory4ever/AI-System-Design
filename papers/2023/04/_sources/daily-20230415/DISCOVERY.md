# 2023-04-15 Daily：04-14 北京时间的发现与首批校准

## 本窗原始证据

- [CDX 实际时间戳重放](https://web.archive.org/web/20230414021604id_/https://arxiv.org/list/cs/new)与[本地原件](20230414.arxiv.20230414021604.html.gz)：1–496 单页，281 New / 48 Cross / 167 Replace，实际榜头三段均为 `Fri, 14 Apr 23`。按十二个规定分类和模型/训练/部署/生成/Agent/评价主题检索；先浏览安全相关范围的题名判断，再读可能相关项完整列表摘要。任何候选需版本与前源比对；不把 496 条当审阅量。
- [Google Research Atom 定窗](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-13T16:00:00Z&published-max=2023-04-14T16:00:00Z&max-results=50)有两项。机器人车队 [作者博客](https://research.google/blog/robotic-deep-rl-at-scale-sorting-waste-and-recyclables-with-a-fleet-of-robots/)发布字段 `2023-04-13T12:31:00.000-07:00`，北京时间 04-14 03:31，直接链接[作者报告](https://rl-at-scale.github.io/assets/rl_at_scale.pdf)。已读博客机制，候选为该日披露的仿真/课堂/现场数据回流和训练部署闭环，不以当前 PDF 文件字节证明其 2023 年历史版本。该直链下载 25 秒超时，待恢复同版证据；[论文 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.03270) `registered=2023-05-08T00:48:39.000Z`，不挪到 5 月替代较早的作者材料。
- [AutoBound 作者博客](https://research.google/blog/beyond-automatic-differentiation/)发布时间 `2023-04-14T08:00:00.001-07:00`，北京 04-14 23:00。正文的区间 Taylor 余项传播及 SafeRate 说明指向 [论文](https://arxiv.org/abs/2212.11429)与现有 library；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2212.11429) `arxiv.content/findable` 2022-12-23T01:47:10.000Z 已登记；[PyPI 原始发布数据](https://pypi.org/pypi/autobound/json)当前时序为 0.1 在 2022-12-06、0.1.1 在 2023-03-24、0.1.2 在 04-05 16:50Z、0.1.3 在 08-08，软件没有当窗 release。拟排除重复传播，若能定位博客相对 v1/v2 的新 SafeRate 证据才定点重开，不从当前文章归纳过去提供了哪些结果。OpenAI 新闻官方 RSS 1492 条，转北京该日无条目。
- 同窗精确 CDX 使用 `from=20230413160000`、`to=20230414155959`、`limit=12`、状态 200。OpenAI/Anthropic/Google Publications/Qwen/DeepSeek/Kimi/智谱/Seed/ERNIE 的顶层未有捕获；MiniMax 两路径 TLS 失败。DeepMind [20230413235724 Research](https://web.archive.org/web/20230413235724id_/https://www.deepmind.com/research)与[20230414042004 Blog](https://web.archive.org/web/20230414042004id_/https://www.deepmind.com/blog)实取顶层，各有下一页，尚未恢复该日 Publications 日切片。Meta [20230414084957 Publications](https://web.archive.org/web/20230414084957id_/https://research.facebook.com/publications/)实取首屏 5 卡及 Load More，卡展示日期都是 6 月 18–20，早于标称日期被捕获；不视为 04-14 的首公开正文，不据首屏宣称无研究。需定点处理卡对应正文的实际公开证据。

## 首批拟准入与边界

| ID | 原约束与增量 | Books 对照 owner |
| --- | --- | --- |
| [2304.06364](https://arxiv.org/abs/2304.06364v1) AGIEval | 人类考试题替换人工合成题，保中英文、题型、难度、链式提示的差异以及已广泛公开试题的污染风险；读实验检查新评估边界，不能把考试替代整体智能。 | `PLATFORM-EVALUATION-SYSTEM` Ch66 |
| [2304.06381](https://arxiv.org/abs/2304.06381v1) PowerFlow | 固定 GPU/频率策略不计作业完成时间与集群能源预算的冲突；将作业吞吐/能耗模型加动态分配及拓扑碎片控制，核等能耗对照和缺失的运行假设。 | `PLATFORM-GPU-SCHEDULER` Ch63 |
| [2304.06306](https://arxiv.org/abs/2304.06306v1) PMF | 不能只比 trainable weights；仅在深层插入交互提示使梯度不跨所有底层 activation，同时仍需前向，核实际显存和各任务损失。 | `MULTIMODAL-REPRESENTATION` Ch23 |
| [2304.06401](https://arxiv.org/abs/2304.06401v1) 光学与热图人数估计 | 多模态提升被可见度与标注人口混杂；同架构组件单/双模态区分热模态偏置和融合贡献，保场景限度，不据此否定所有融合。 | `PLATFORM-EVALUATION-SYSTEM` Ch66 |
| [2304.06600](https://arxiv.org/abs/2304.06600v1) 机器人视觉适配 | 冻结表示不必与闭环任务冲突，旁路 adapter 可缩小全参微调的效用差；权重不变与任意输入行为不变分验。 | `MULTIMODAL-EMBODIED-VLA` Ch26 |
| [2304.06648](https://arxiv.org/abs/2304.06648v1) DiffFit | 扩散模型用 bias 与选定层通道缩放适配，需区分训练参数量、峰值开销、步数、前置分辨率 checkpoint 与 FID。 | `TRAIN-LORA` Ch30 的适配分支 |
| [2304.06671](https://arxiv.org/abs/2304.06671v1) LayoutBench | 布局分布内分数不能代表边缘/不规则结构，单独拆出数目、位置、大小、形状，同时测自回归 inpaint 的顺序与额外步骤。 | `PLATFORM-EVALUATION-SYSTEM` Ch66；生成方法不在两处写同一 owner |
| [2304.06708](https://arxiv.org/abs/2304.06708v1) Verbs in Action | 静态名词足以造成视频语义评估的捷径；用平衡词频的动词困难负例和动词短语对齐检查动作表示。 | `MULTIMODAL-REPRESENTATION` Ch23 |
| [2304.06712](https://arxiv.org/abs/2304.06712v1) CLIP 视觉提示 | 无需微调，用画在原图的区域标记改变视语模型读取目标，而不删全局上下文；核红圈与 crop/mask 的固定条件反侧。 | `MULTIMODAL-REPRESENTATION` Ch23 |
| [2304.06720](https://arxiv.org/abs/2304.06720v1) 富文本图像生成 | 用显式颜色/字号/注释作为区域控制接口，而不是把全部条件拼进 prompt；需核区域定位、无编辑扩散先验、附加步骤和跨区域冲突。 | `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 |
| [车队机器人作者博文](https://research.google/blog/robotic-deep-rl-at-scale-sorting-waste-and-recyclables-with-a-fleet-of-robots/) | 单轨迹演示不足以扩展到多地点和真实废物偏差；多个数据孕育路径与部署回流分开，核真实车队对照和自动标注。 | `MULTIMODAL-EMBODIED-VLA` Ch26；正文版本和既往公开需再核 |

代表性排除：[2304.06488](https://arxiv.org/abs/2304.06488)全题摘为 ChatGPT 底层技术及应用综述，未见提供新机制反例；[2304.06638](https://arxiv.org/abs/2304.06638)已读题摘是课堂问题评价的应用，不把教师评价直接外推为通用模型盲点；[AutoBound](https://research.google/blog/beyond-automatic-differentiation/)先走同家族去重。待定点第二批：SeerNet 的成本预测、Control3Diff 的单视图潜变量用途、LasUIE 的结构解码有具体辨识问题；重要修订应检查 ImageReward、JEPA、SpaDE 版本差异，不重计旧机制。被暂停及安全范围不做替换扫描。

## 作者补读

- 车队作者 [当前项目 PDF](https://rl-at-scale.github.io/assets/rl_at_scale.pdf)现已重新成功下载，16 页，SHA-256 `80e0ff9b3fcfde32a032042664004d0718513d027a14ee75c4bb389992fd933b`。§§III–VII、Table I 确认按教室训练、现实部署与污染变化分账；创作元字段异常，且未恢复同期 PDF 的精确字节，不能凭当前文件倒推发布日期。对本日只使用同期带时戳的 Google 作者页能支持的项目主张。
- DeepMind Publications 精确 URL 命中 [20230413235439](https://web.archive.org/web/20230413235439id_/https://www.deepmind.com/research/publications)，实读标题、首屏 12 个可见 arXiv 下载链接（ID 为 2303 及更早）与下一页参数 `a9786241_page=2`。该日期首屏不是历史全索引。复查英文 MiniMax CDX 200 空，中文路径的 TLS 缺口独立；智谱和文心当窗 Git 索引分别为空。
- Seed 年档 US/CN × 论文/博客 11/0/0/0，`PublishDate` 按北京日期后本窗零；仅做实读年档的结论。ImageReward [v1](https://arxiv.org/html/2304.05977v1)和 [v2](https://arxiv.org/html/2304.05977v2)均有同一套人评比较（4 个主表、188 个正文/图表说明块，只有跨模型人评段一处文字变化）；没有将上一真实窗首版和本窗 Replace 双计。[SpaDE v1/v2](https://arxiv.org/html/2209.05917v2)所比对 90 个正文段落及图表说明一致；不推 PDF 字节或完整实现相同。

## 次批与刊载去重

- Replace #422 [I-JEPA v2](https://arxiv.org/html/2301.08243v2) → [v3](https://arxiv.org/html/2301.08243v3) 可读标题、64 个正文段落、图表说明及主表相同；5 个主要嵌图尺寸相同、src 版本不同，未比较图片字节，不称全包无差额。此次不据同内容重算旧方法。New #84 [LasUIE 本窗 arXiv](https://arxiv.org/html/2304.06248v1)与 [NeurIPS 2022 原刊](https://proceedings.nips.cc/paper_files/paper/2022/hash/63943ee9fe347f3d95892cf87d9a42e6-Abstract-Conference.html)同名、同作者；[原论文](https://proceedings.neurips.cc/paper_files/paper/2022/file/63943ee9fe347f3d95892cf87d9a42e6-Paper-Conference.pdf)实际已有结构广播、任务结构微调及主结果／低资源表，不因新 arXiv ID 重记。
- New #150 [SeerNet v1](https://arxiv.org/html/2304.06393v1)已核 §3、Tables 1/4。学习精度预测器后约束剪枝与混合量化选择；Table 1 0.003 GPU 小时只计 CPO 热搜索，Table 4 MobileNet-V2 一类 `750 + 0.004N` 另计冷训练，不能引用 headline 成端到端。但 [IJCV](https://link.springer.com/article/10.1007/s11263-023-01783-0)的公开日期栏为 04-13、同作者同核心机制；[Crossref](https://api.crossref.org/works/10.1007/s11263-023-01783-0)的 DOI 创建 `2023-04-13T18:03:09Z` 不是期刊公布时刻。当前只读到期刊公开摘要与书目信息，正文不可得，不能确定北京首次及实质差额，不计本窗候选；按 §5 定点重开。
- New #265 [Control3Diff v1](https://arxiv.org/html/2304.06700v1)已读完整题摘、§3 与 §4/附录主表，采用普通 ShapeNet 对照而非把人脸或定性示例当身份及部署证据。源内与新视点质量不同，训练监督也不等。落入第 12 个作者候选。
- DeepMind Publications `a9786241_page=2` 精确 CDX 200 空，不把当前跟随页当作历史分页。阿里云 [通义原文](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)明标北京 04-11，去重仅限该发布。HF [ChatGLM-6B INT8 仓提交原件](https://huggingface.co/api/models/THUDM/chatglm-6b-int8/commits/main)准确列北京时间同窗的 08:35:31Z 初始提交、12:40:58Z 权重文件、13:12:48Z tokenizer；主页面和 `/tree/main` 两精确 CDX 200 空。不能以提交或相邻日报公告认首次公开。
