# Daily Research — 2023-03-16

**规范：** V3
**窗口：** 2023-03-15 ～ 2023-03-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:56:12+08:00

## 1. 结论

实际原榜 589 条、589 个去版本唯一 ID。作者审阅 13 个已独立准入的家族：GPT-4 历史披露、九项首版、三项重要修订；另两项更版因无实质增量关闭，撤回不入选。GPT-4 的训练损失与能力子集外推应分开；检索比较须同时核对初始化、资源和评价口径。Ch7、Ch76 已有相关机制，局部比较和纠错留日报，无 Books 写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [17:43:52Z](https://web.archive.org/web/20230314174352id_/https://openai.com/research)及[次日 UTC 03:31:54](https://web.archive.org/web/20230315033154id_/https://openai.com/research)两张同窗 Research 首页均由 GPT-4 跳到 01-11 旧材料；当前 RSS 1,492 条裁窗 0；单独核 [GPT-4 历史页](https://web.archive.org/web/20230314165432id_/https://openai.com/research/gpt-4)、[CDN 原件](https://web.archive.org/web/20230315140627id_/https://cdn.openai.com/papers/gpt-4.pdf)与账号 | 已检查 | 只核当期首屏和具名资产；尾段目录和最早可见时刻未证实 |
| SRC-ANTHROPIC | [同期 Research 首屏](https://web.archive.org/web/20230315041757id_/https://www.anthropic.com/research)文章从 02-15 往前；[Claude 同窗公告](https://x.com/AnthropicAI/status/1635679544521920512)及官方介绍仅接入与产品示例 | 已检查 | 单一捕获不代晚段目录、未存工件或全 News |
| SRC-GOOGLE-AI | [Pubs 同期壳](https://web.archive.org/web/20230315054859id_/https://research.google/pubs/)的确名资料 404；[旧 DeepMind Blog](https://web.archive.org/web/20230315022311id_/https://www.deepmind.com/blog)首项仍 2022-12-08，下一页跳 04-02；Research Atom 一项病理，范围外，无 next | 受阻 | 缺 Pubs 题录与 DeepMind 同窗分页，不以其他 Blog 替代 |
| SRC-META-AI | Newsroom 唯一非技术 Reels 活动；[旧 FAIR 同窗首页](https://web.archive.org/web/20230315054853id_/https://research.facebook.com/publications/)十项展示日期均晚至 03-27～06-17，下一页却跳 02-06 | 受阻 | 缺可靠的同窗 FAIR 题录接续 |
| SRC-QWEN | [具名路线发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)为 04-11 | 不适用 | 不涵盖阿里其他研究 |
| SRC-DEEPSEEK | [www 近邻](https://archive.org/wayback/available?url=www.deepseek.com%2F&timestamp=20230315080000)仅指向 2022-02-01 根域 JS/cookie 中间页 | 受阻 | 缺同窗官网正文或目录 |
| SRC-MOONSHOT | [发行披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)载 2023 年 4 月成立 | 不适用 | 限该机构 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅解除暂停才恢复 |
| SRC-ZAI | Research 精确窗 CDX 空，Availability 超时；[ChatGLM 核心工件](https://web.archive.org/web/20230314092105id_/https://github.com/THUDM/ChatGLM-6B)为在先窗口，不重复 | 受阻 | 缺该窗 Research 原目录，不改变已知工件日 |
| SRC-BYTEDANCE-SEED | [当前论文/博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四类年回填均 0 且无下一页 | 已检查 | 仅当前入口可见回填，不代表其它语言、地区或历史全量 |
| SRC-BAIDU-ERNIE | Blog 精确窗 CDX 空、Availability 超时；[同期原仓查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-14T16%3A00%3A00Z&until=2023-03-15T15%3A59%3A59Z&per_page=100) HTTP 403 限额 | 受阻 | 限额不作零；缺同期博客或原仓原件 |
| SRC-XIAOMI-MIMO | [具名发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)为 2025 年路线 | 不适用 | 限此具名项目 |
| SRC-MINIMAX | [英文 Blog](https://archive.org/wayback/available?url=www.minimax.io%2Fblog&timestamp=20230315080000)及 Agent 近邻均 2026；中文 Availability 超时、精确 CDX 空 | 受阻 | 缺同期三入口目录或具名原件 |
| SRC-ARXIV | [实际原榜](https://web.archive.org/web/20230315003253id_/https://arxiv.org/list/cs/new) Wed 15 Mar，New 323、Cross 55、Replace 211，589 个去版本 ID；DataCite 裁窗 300/300/191，791 个唯一 DOI | 已检查 | 主题筛题摘，非全榜逐篇；Replace 差额见发现记录 |

原始路线和受影响版差见[发现记录](../_sources/daily-20230316/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GPT-4 历史技术报告 §3](https://web.archive.org/web/20230315140627id_/https://cdn.openai.com/papers/gpt-4.pdf#page=2) | 2023-03-15 | 分别提前验同配方持出损失外推与可估能力子集；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `WORLDVIEW-SCALING-LAW` [可检验外推](../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推)，早期证据留日报 |
| [CKTF v1](https://arxiv.org/html/2303.07599v1) | 2023-03-15 | 在输出蒸馏之外监督中间表示的对比结构；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 teacher/student 压缩配置 |
| [Query2doc v1](https://arxiv.org/html/2303.07678v1) | 2023-03-15 | 以生成文本扩展而非取代原 query，代价是额外候选构造；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG` [词面扩展的消费者边界](../../../../books/part-07-agent/76-rag.md#词面扩展要说明发生在文档侧查询侧还是用户建议侧) |
| [3D-aware Text-to-3D v1](https://arxiv.org/html/2303.07937v1) | 2023-03-15 | 用粗几何投影给每个视角明确约束而非仅独立打分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：粗深度和成像代理对照 |
| [Sparse Latent Point Diffusion v1](https://arxiv.org/html/2303.07938v1) | 2023-03-15 | 点位置和本地 feature 拆为不同采样，解码再组网格；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ShapeNet 生成与重建证据 |
| [MetaMixer v1](https://arxiv.org/html/2303.07951v1) | 2023-03-15 | 低层定位和全局混合为在线蒸馏设置不同监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同架构相互训练的局部消融 |
| [GPT 与代码选择题 v1](https://arxiv.org/html/2303.08033v1) | 2023-03-15 | 把代码有无和所测操作分列，揭示教学分数的组成偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：教育性多选题切片 |
| [TIME v1](https://arxiv.org/html/2303.08084v1) | 2023-03-15 | 定点编辑条件关联后，将目标、相关提示与无关回归分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通条件编辑协议 |
| [LayoutDM v1](https://arxiv.org/html/2303.08137v1) | 2023-03-15 | 条件约束由离散状态与推断 mask 表达，而非每模式训练一网；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离散布局与指标反侧 |
| [DAM-VP v1](https://arxiv.org/html/2303.08138v1) | 2023-03-15 | 视觉输入簇路由与 meta 初始化是两类适配费用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测骨干和族内分类 |
| [SUREALM v2](https://arxiv.org/html/2211.03053v2) | 2023-03-15 | 重要修订：同初始化的新对照中，检索不总降低困惑度；不重复评分 | 深入完成 | 仅报告：有限词表与模型大小对照 |
| [SuS-X v2](https://arxiv.org/html/2211.16198v2) | 2023-03-15 | 重要修订：固定设置的跨任务均值及支持集构造与推断费用；不重复评分 | 深入完成 | 仅报告：受测数据、生成方式和测台的差额 |
| [Theory-of-Mind v5](https://arxiv.org/html/2302.08399v5) | 2023-03-15 | 重要修订：修正输入格式后，撤回一处原有对比结论；不重复评分 | 深入完成 | 仅报告：单例纠错，不是通用能力证据 |

## 4. 证据与知识整合

### [GPT-4 历史技术报告 §3](https://web.archive.org/web/20230315140627id_/https://cdn.openai.com/papers/gpt-4.pdf#page=2)

只读实际历史 PDF pp. 2–4 的正常质量/缩放。§3.1/Fig. 1 用相同方法的小尺度训练（最高约 10,000 倍算力差）拟合独立内部代码集的最终 next-word loss，主运行开始不久作预测，未消费该运行的部分结果。§3.2/Fig. 2 的算力差上限约 1,000 倍，画的是 HumanEval 23 题的第三易分组上 `-mean log pass rate`；求分组前留出最难 15 题，还需小模型在抽样预算内对题至少解出一次。该预测在训练完成前注册、只用训练前已知信息，不说所有预测都在开跑前。最容易组低于预测，逐题可反退，Fig. 3 的逆向例也不能从损失曲线推出。算力以 GPT-4 为 1，绝对量、数据和底层架构未披露；没有进入 System Card。Ch7 已将配方固定、留出和独立任务评估分开，不再为同一取舍改书。

### [CKTF v1](https://arxiv.org/html/2303.07599v1)

§2 的对比目标作用在师生中间表示的多层/结构关系，不是仅拟合输出概率。Table 1 的 CIFAR-100、WRN-40-2→WRN-16-2：传统 KD 74.92，CKTF 75.85，CKTF+KD 75.89，不能把复合目标全部归原有 KD；Table 2 的不同 KT 搭配属于另项对照。特征对齐、教师运行和额外损失有费用，也未把分类提升直接换算成线上吞吐。

### [Query2doc v1](https://arxiv.org/html/2303.07678v1)

§2 生成伪文档用于改写查询，不作为答案证据，也不替代原 query。Table 4 的 BM25/TREC DL 2019：原 query 51.2、仅伪文档 48.7、拼接两者 66.2；稀疏的词面扩展不等 dense 的训练及推断路径。附录 Table 6 的 MS-MARCO 单线程 top-100，索引查找 16→177ms，作者所报 LLM 调用另超 2 秒且随服务器负载变。Ch76 已区分查询侧合成与真实证据，沿用现有边界。

### [3D-aware Text-to-3D v1](https://arxiv.org/html/2303.07937v1)

§4 把低保真粗几何的指定视角投影转为深度条件，并训练图像先验容纳稀疏或不全条件；在看不见的位置不提供真几何。Table 2 按 COLMAP 代理量测的 variance 为 0.0499 对 SJC 的 0.0870，Table 1 的 102 人主观一致性评价是另一分母。粗几何制备、优化及渲染预算仍须结算，不从代理与偏好声称完整拓扑、物理一致或端到端加速。

### [Sparse Latent Point Diffusion v1](https://arxiv.org/html/2303.07938v1)

§3 先生成稀疏点位置，再在这些点上生成局部 feature，最后由训练好的隐式解码器取表面网格。§5 与附录 B.4/B.6 分 ShapeNet 的类别、生成点云和重建 mesh，1-NN、匹配距离及覆盖是各自评估，不由一个点或视角指标保拓扑。闭合 surface、采样分辨率和解码/网格提取费用不能借稀疏 latent 数量扣除；只取普通三维生成的分工。

### [MetaMixer v1](https://arxiv.org/html/2303.07951v1)

§3 让在线互蒸馏先以局部混合保留定位监督，再用全局混合看更高层输出。Table 4 双 WRN-16-2 的 CIFAR-100 中，Local Only 的 ensemble 77.94 略高于完整模型 77.88，完整模型的单网络均值 76.40 又高于 Local Only 76.09；两类指标不能合报。互教、混合批输入和共同训练预算需全计，所测分类不证明目标定位全域改善。

### [GPT 与代码选择题 v1](https://arxiv.org/html/2303.08033v1)

§§4/6–7 把 530 道教育性 MCQ 按有无代码和题型分组，不把预测给出的选项当程序执行。Table 2 中 `text-davinci-003` 在无代码总体为 134/172，含代码的输出推理切片为 53/110，两种人口、难度和回答格式不同。题型占比、输出解析、Jaccard 基线只说明该测量；不能从总分推出代码生成通过率、正确运行或安全。只用汇总证据，不提取具体试题。

### [TIME v1](https://arxiv.org/html/2303.08084v1)

§4 直接改文本—图像交叉注意力中的相关线性映射，对目标与需保留的条件分别约束，不等修改全部生成器或删除训练样本。Table 2 的 104 项 TIMED 中，编辑后目标 efficacy 88.10%、相关泛化 69.04%，不相关的 specificity 却从 baseline 90.13% 降至 68.34%；FID/CLIP 是另一个 COCO 读出。即便编辑时间短，仍需给目标、旁侧与实际生成单独验收，只采用普通语义编辑证据。

### [LayoutDM v1](https://arxiv.org/html/2303.08137v1)

§3 在同一离散去噪模型中保留类型与坐标身份，用输入 mask 固定已知字段、logits 调整施加必要约束，不等每种任务都重训，也不能代后续布局验证。Rico 无条件 Table 4 去模态分开处理后 FID 从 6.65 退至 7.32、alignment 数值 0.162→0.156 反而更优；条件布局和精修的 Tables 1、3 是另两项协议。布局编码、约束及多步采样均计费，不把综合指标签成语义合法。

### [DAM-VP v1](https://arxiv.org/html/2303.08138v1)

§3 先按视觉表示分簇选 prompt，再以 meta 初始化降低适配难度，冻结/缺少头与可训练分类头分别评估。Table 3 ViT-B-1K 在 Flowers 的无两项为 59.9、仅多样性 81.5、叠 meta 为 84.1；SVHN 同表只有 87.9→88.2→88.4。训练支持、簇识别与 prompt 库维护都需计费；压力或新分布失配时，保相同预算的单 prompt/专用头，不认为两个组件是所有任务的固定净收益。

### [SUREALM v2](https://arxiv.org/html/2211.03053v2)

[v2 Table 3](https://arxiv.org/html/2211.03053v2#S4.T3)是新增的 50K 词表对照，不同于 [v1 Table 2](https://arxiv.org/html/2211.03053v1#S4.T2) 的 30K 设置。在 distilgpt2 初始化下，从无检索到 Multi-distilbert 检索，测试困惑度 7.72→7.77，相对模型大小 0.54→0.63；同初始化不等同参数或同预算。差额限定为这组反例，不重报检索后缀。语料、建索引和查询成本不能由困惑度反推，低困惑度也不是问答正确的证据。

### [SuS-X v2](https://arxiv.org/html/2211.16198v2)

对照 [v1](https://arxiv.org/html/2211.16198v1)，采用新增 [Appendix Table 12](https://arxiv.org/html/2211.16198v2#A7.T12) 的固定超参 19 项均值：零样本 CLIP 52.27、生成支持的 SD-P 55.89；不写成任一任务都提高。新增 [Table 14](https://arxiv.org/html/2211.16198v2#A9.T14) 按单张 A100-80GB、一个 ImageNet 类、50 个测试图给出约 60 s 的 SD 支持准备和表列 10.50 ms 推断，两者费用不互相抵消。需按支持集复用、负载和生成后端再算，未读取媒体素材，不重报 v1 的支持集融合机制。

### [Theory-of-Mind v5](https://arxiv.org/html/2302.08399v5)

限 [v4](https://arxiv.org/html/2302.08399v4) 和 v5 的定点更正：作者修正第二个普通信念题输入的空格后，旧版据以作对照的结果翻转不再出现。报告的是原评测结论被收窄，以及输入规范必须与输出判定一起固定；不复写测试输入，也不据此证实、否定或排序通用心智能力。单例纠错不另写 Books。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏判断）：

- Google Pubs 只用同窗可读目录/确名载荷，DeepMind 与 FAIR 只用可靠同期分页或可定日第一方技术原件定点重开；不采用异时分页、Meta Newsroom 或 Google Atom 替换相应历史目录。OpenAI 和 Anthropic 的已核首页不是剩余时段的覆盖证明，只有更晚同窗目录或具名首源才重开相应分支。
- DeepSeek、Z.ai、ERNIE 与 MiniMax 各按 [原入口及停止点](../_sources/daily-20230316/DISCOVERY.md#机构原入口与停止位置)，仅以同窗可读官方题录或具名原发重开；ERNIE 原仓也可用限额解除后的同窗定点原响应。Hunyuan 仍暂停，只有用户明确解除才恢复。
- GPT-4 历史原件的哈希见发现记录；[早期 PDF 近邻](https://web.archive.org/web/20230314165632id_/https://cdn.openai.com/papers/gpt-4.pdf)是北京时间 03-15 00:56:32 的可见线索，不用于判定绝对最早。后到 arXiv 同家族不重算首次披露。只有同资产、可比较确版且可校公开日期的第一方新原件才定点重开。

## 6. 复核

复核者：主线程（非日报作者）

结论：通过

[日级独立终审](../_sources/daily-20230316/FINAL_INDEPENDENT.md)实际逐项核对 13 项、来源停点和现有 Books 覆盖，复用 [OpenAI 与九项 New](../_sources/daily-20230316/ADMISSION_OPENAI_NEW_INDEPENDENT.md)及 [Replace 与撤回](../_sources/daily-20230316/ADMISSION_REPLACE_INDEPENDENT.md)回执。未改 Books；V3 格式和链接校验通过，不替代语义复核。
