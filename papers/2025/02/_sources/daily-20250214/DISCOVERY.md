# 2025-02-14 Daily · 发现与排除

本次在 2026-12-02 14:57～15:11（UTC+08:00）独立重建北京时间 2025-02-13；[日报](../../14/README.md)是候选、精确证据及 Books 决定的维护入口。本记录不读取或复用旧周报候选。

## 原始边界

- arXiv [固定捕获的官方 cs/recent](https://web.archive.org/web/20250215015346id_/http://www.arxiv.org/list/cs/recent?skip=407&show=2000)，入口参数 `skip=407&show=2000`，捕获标识 `20250215015346`。原响应 SHA-256：`cee8fad69caec6fe87b8b0beee21284a141fd818d20c53bcecfae6d941bc43a9`。该响应后段截断，但目标日期标题至后续 h3 前的 447 行完整：从 item 532 `2502.08646` 到 item 978 `2306.14969`，447 个唯一 ID；不读取顶部 02-14 段作本窗材料。总数包含目录 New/Cross 线索，不等同 447 个首次公开作品。
- [arXiv 当时公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)区分提交和公告；使用 Thu, 13 Feb 2025 官方标题结合 [公告日程](https://info.arxiv.org/help/availability.html)作北京时间日期边界，不把 abs 的 Wed/Thu 提交 UTC 字段和 Wayback 抓取时刻当公开时刻。显式处理目录延迟出现、Cross、重叠作者和有早发正文信号的材料。
- `cs/recent` 不给当窗各类 Replacements 完整精确版本；[CDX 同时段定点恢复](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250212&to=20250214&output=json)未提供核心类目对应日有替换段的有效捕获。目录中个别 HTML 链接反映捕获时可见版本，不用它重造日级 Replacements；如 Re3Sim 和训练稀疏 embedding 的页已经指向更新版，本日报依首次正文的可核 v1，不用后版补数据或假定替换发生在本窗。只在获得带目标日、类别、ID/版本的原始公告/目录分段后定点重开，不扫整月版本史。

## 主题 query、补检与停点

实际检索从上述限定分段取题名、分类、作者，可相关者再打开官方 arXiv 事件页（HTTP 200 的 103 个 `/abs/2502.<id>`，含访问后按身份隔离的材料）。这不是 103 篇入池，也不意味着隔离项已看正文。识别同一 canonical ID；精确 v1 方法和评价条件通过其 `/html/2502.<id>v1` 核验。无明显相关题名的外围专业类别不建逐项队列。解析足以复查的最小停止条件：`h3(Thu, 13 Feb 2025)` 到下一 `h3` 前的 `dt/dd`，每个 `a[title=Abstract]` 一次，分类取 Subject 的所有标签；在主题命中后，以相关分类标题分段补检新名称。

| 分类切片 | 实际分组的术语与补检 |
| --- | --- |
| cs.CL / cs.LG | language/foundation model、pretrain、distillation、continuous concept、embedding、LoRA、reasoning、token/character、in-context、decoding；补 Coupled Adam、S3FT、ICL depth、implicit SSM 的易漏名称 |
| cs.DC / cs.AR / cs.PL / cs.OS / cs.PF | inference/serving、GPU/heterogeneous、offload/SLO、memory/cache、quantization、attention/batching、kernel、parallel；补 Saap、Top-Theta、HexGen-2、SHARP、AxoNN 的上下游原件 |
| cs.AI / cs.MA / cs.IR | agent/workflow/GUI、execution、evaluation、overthinking、retrieval/pivot、RAG、tree/embedding；补 utility 测量、Cognify、WorldGUI、ReTreever；不用领域 multi-agent 标签代替 LLM Agent |
| cs.CV / cs.RO | multimodal/vision-language、VLA、video/diffusion、world/simulation、manipulation、data curation；补 PAR、Re3Sim、DemInf、CFG/噪声轨迹，视觉生成只到通用机制与图像实验 |

机构按日报 §2 的官方入口与邻窗停止位置收窄：OpenAI Research/02-12 Model Spec，Anthropic 02-10/02-24，DeepMind Publications 页 3 的 02 月事件，Meta 官方 Research 加本窗 FAIR 作者归并，Qwen 博客第 3 与第 4 页夹住本窗并定点 01-26 发布及随后报告，DeepSeek R1 原件加作者归并，Kimi Blog 的现存早期切片加 Kimi-k1.5，GLM-4 Project Updates 的相邻开源节点，Seed AI Infra/Frontier 的 02 月项，百度报告/仓库，MiMo 首次发布的机构财报，MiniMax 01-15/02-28 两原件。停止于能分辨窗口的相关线索；Moonshot、Z.ai、ERNIE、MiniMax 缺可恢复的目标日历史目录，隔离在日报 §5，不因当前目录缺旧条目即断言历史全量零发布。不扫描每周组。按需组无额外必要触发；特别不访问暂停的 `FDruZlKWUb`（含别名/搜索/镜像），也不把一个家族的暂停推广到整个 OpenReview。

## 有界排除及其实际原因

下列短 ID 统一加 `2502.`；用于独立抽检，可按已知 ID 回官方事件页（暂停项不访问）。未进主题分支的其余宽列表不被计为逐篇关闭。不对排除项打分。

| 层 | 身份/依据 | 处置 |
| --- | --- | --- |
| 必查撤回 | [08026](https://arxiv.org/abs/2502.08026) 当前官方 arXiv Admin 标记 withdrawn，署名权属不可核 | 不以历史摘要替代撤回，不评分、不采用、不因访问失败重开 |
| 首公开与重复 | [08145](https://arxiv.org/abs/2502.08145v1) 的四维并行、collective overlap、关键训练设置和标题已在 [SC24 出版方正文](https://ieeexplore.ieee.org/abstract/document/10793182) / [作者提供的正式稿](https://www.cs.umd.edu/~bhatele/pubs/pdf/2024/sc2024b.pdf)出现 | 先前同核心事件的后续归档，本窗不当新研究 |
| 先期资料核验 | [PAR 的 DeepMind 书目](https://deepmind.google/research/publications/122892/)标 02-12，只给题摘，View/Download 均指向 arXiv；本窗捕获 item 532 对应精确 v1 | 既不误把网站日期当全文，也不按 v1 提交秒数判 02-12；当前最早可证正文 02-13 |
| 先期资料核验 | [Model Spec 更新](https://openai.com/index/sharing-the-latest-model-spec/)标 02-12 日期级字段；Git 历史请求未给可证发布的记录，而且 commit 也不等公共网页首公开 | 不回填北京时间时刻或挪日期；若发现窗口内的带公开日期的官方原件，依日报 §5 定点重开 |
| 用户授权隔离 | `07825`、`08512` 作者署名包含腾讯研究体系，不能在授权范围内隔离；未采用这些页的正文，也不访问腾讯混元及不可隔离关联来源 | 不当零结果或待重试，不以人名子串泛排其它研究 |
| 安全边界与非重现 | `07807` 是车端协同感知任务防御，不是通用 LLM Agent 基建；`07985`、`08011`、`08142`、`08332` 局部 safety/水印，分别为特定提示代理优化、特定生成器筛查、组合 guardrail、训练/评价局部水印；未据其声称生产安全 | 不采操作性攻击、复现、规避细节；同原榜 `08586`、`08374`、`08467` 等明确攻击线索只做范围隔离 |
| 范围外 | `08160` 是纵向联邦学习跨机构数据设置，不给基础模型训练新执行机制；`08337` 是通用数据中心负载/冷却模型，不提供模型 workload 带宽或 SLO；`08298` 对既有组合优化方法的领域改造，不证明通用 Agent 自动改进；`08612` ICU 预测与题名明确的科学应用 | 相关词出现不改变研究对象；不向任务/科学领域展开 |
| 综述与设计愿景 | `07829`、`07855`、`08181`、`08364` 给范式、部署/训练方法或损失的分类；`08381` 把一组已有压缩、部署、更新策略放进边缘 MoE 框架，未建立跨端实测边界 | 不把综述表或概念图当新增机制/对照 |
| 工程估算或未支撑声明 | `07846` 是第三方 DeepSeek 配置计算，不建立新的执行机制，不能当官方训练配置；`08323` 给概括的结构剪枝主张，未从所见 v1 建立可追踪到可执行布局的同条件增量；`08213` 把冻结大模型特征接小模型，比较局限单语料和有限训练，并未解决大模型消费成本；`08474` 给一般剪枝神经元重建，未定位 Transformer/LLM 布局适用性，所注早期投稿也不是公开事件 | 限制来自实际证据，不为已确定排除项重建早期资料 |
| 视觉/操控应用 | `07802`、`07811`、`07837`、`07838`、`07842`、`07862`、`07870`、`08106`、`08189`、`08244`、`08377`、`08449`、`08639`、`08643` 分别是有限个性化、表示/图文任务、机器人配方、专用域采样/算子、信号条件或局部实装；未见可从任务、特定模型或环境分离的本项目级设计边界。如 `08244` 的流场控制只证其受测视频镜头/物体表示，不是可干预世界转移，`08643` 的 VLM 空间奖励只保其仿真构建及受控任务，未用作物理 Agent 安全性 | 不按 CV 或 RO 全量开池；范围内材料与技术价值不是同一判断 |
| 评估范围与控制 | `07803`、`07813`、`07847`、`07980`、`08080`、`08148`、`08317`、`08395`、`08514`、`08515`、`08636` 的增加评测项、特定一致性/校准、指标或任务变化，没有额外足以修正项目选择的控制。例：`08636` 虽分能力/难度，但合成难度趋势不等测到了真实 3D，未见和本日 `08503` 输入信息干预同等的证据；`08395` 标识 realistic prompts 的立场分布，不将政治/问法相关性推广到整个对齐评价 | Benchmark 的具体反例和仅增加样本/名次分开 |
| Agent/RAG 应用组合 | `07942`、`07949`、`08109`、`08166`、`08178`、`08224`、`08226`、`08557`：局部 Web 训练/子目标、解释/人口报告、召回加权/事故 SOP/画面 grounding 或角色化 query expansion。例：`08178` 的句段权重不提供新表示或可分离召回边界，`08557` 的角色化对话提问没有独立的新执行状态契约 | 保 `08047` 的固定目标变化初始状态对照与 `08056` 的显式搜索预算，避免因同属 GUI 或 workflow 误排 |
| 机制/小规模应用不足 | `07962` 的 ESP 替换是受测小非 LLM task 的排序/归一化替代，无工程边界；`08006`、`08009`、`08059`、`08075`、`08167`、`08448`、`08482`、`08489`、`08593` 的引导采样、表征/电路、知识切换、训练早期行为、几何优化、循环推理或技术模型报告，缺与本项目选择绑定的独立受测变化。例：`08593` 的算法信息论异常量不等模型激活/系统异常，`08489` 部署了特定多语言模型但规模与数据/训练配方同时变 | 审过题摘的局部假设保留，不把可能类比变成证实 |

不将题名明确的外围列表内容编成待办。以上限域排除包含后见撤回、首次公开、暂停边界与安全信号；后续新增/修订只有改变具体判定才恢复。
