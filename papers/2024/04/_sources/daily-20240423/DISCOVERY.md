# 2024-04-23 Daily：发现、日期和修订证据

源窗北京时间 2024-04-22，只处理本日。结果与独立复核入口是 [日报](../../23/README.md)。

## 1. 当日公告与查询停点

[Wayback 捕获的 arXiv 原始 CS 日公告](https://web.archive.org/web/20240423004749id_/https://arxiv.org/list/cs/new) 页内原始日期标题 Mon, 22 Apr 2024，抓取戳为 `20240423004749`（不是每篇的发表时间）。原件 SHA-256 `347374749f9e6f357fcb4a6b9f8b0d91f01873efe648d7d530cb3c93fbe1fcbc`。从 New、Cross-lists、Replacements 三组抽出 313 / 29 / 218 个不同 ID，三组互不重；抓到全 CS 宽板只用于查漏，不等于审 560 篇题摘。

以主题/subject 切片找到并读完可能相关者题摘：模型组件与后训练（CL/LG/AI，transformer、representation、multilingual、prompt、pretrain/data/PEFT/optimization/quantization）；系统（DC/AR/PF/PL/OS，multi-GPU、编译、runtime/prefix、通信、collective、设备放置）；多模态生成表征（CV/RO，diffusion/latent/region、vision expert、3D world、机器人动作）；RAG、协作和评估（IR/MA/AI，retrieval、non-abstention 与真实/假设条件、prompt-selection、stateful 等）。每组走到原公告页底；再看相关分类标题和指定作者线索，补到 AmbigDocs、mOthello、adaptive replay、NFDM、CORI 等不会都被 title LLM 关键词提取的条目。Range/贡献关闭后不全类读正文；只在点读能区分机制、先前发布、实质修订、纠错/安全时打开精确版本。

[2404.12940v1](https://arxiv.org/abs/2404.12940v1) 在 CS Cross，提交 2024-04-19 15:10:54 UTC，早于纽约 EDT 当日 14:00 截点；按[官方日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 最早可能为 04-21 20:00 EDT = 04-22 00:00 UTC = 04-22 08:00 BJT，[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2404.12940) 的登记者 `arxiv.content`、`findable`、`registered=2024-04-22T01:45:11.000Z` 构成上界；全区间同落 04-22 BJT。不把登记时间当公开时刻。相同作者更早的 [Neural Diffusion Models](https://proceedings.mlr.press/v235/bartosh24a.html) 是前身，不是当前的可逆噪声条件流与联合训练同稿；[NFDM 后来 NeurIPS 出版](https://proceedings.neurips.cc/paper_files/paper/2024/hash/871a8ccb9232487366feb5e2d9069915-Abstract-Conference.html) 也不改变本日原件归属。

## 2. 代表性早稿、排除与日期纠正

- **MoMA：** [作者 04-22 release log](https://github.com/bytedance/MoMA#release) 列 HF checkpoints，代码公开日另标 04-20；[作者仓历史](https://huggingface.co/KunpengSong/MoMA_llava_7b/commits/main) 先出现上传/替换（例如 04-20 06:03:04 UTC），不等于当时对公众可见。04-22 确认公开 artifact 公告，不改变 [04-09 v1 机制](https://arxiv.org/html/2404.05674v1) 和 [已处理归档](../../10/README.md)；没有足以改判执行接口/评价可比性的另一个贡献，保留身份而不重复初评分，亦不声称权重已运行。
- **Hyper-SD：** Seed 目录项 152 的 `1713628800000` 是 04-21 00:00 BJT，不是当时正文首发。[04-22 01:48:23 UTC 提交的 README 差异](https://huggingface.co/ByteDance/Hyper-SD/commit/c6317a9ef9b64be63ea6e10383644af7a0b66414) 说报告已提交尚待，剔除了未验证的旧引用；无新技术正文或模型产物。其 [早版 checkout 演进](https://huggingface.co/ByteDance/Hyper-SD/commits/main) 中已有 04-20 若干模型文件上传但提交时间不等公开证据；[作者卡](https://huggingface.co/ByteDance/Hyper-SD) 标 04-21 首批 release。论文在 [04-23 原板](https://web.archive.org/web/20240424000243id_/https://arxiv.org/list/cs/new) New 为 2404.13686，不拿目录日期或后来报告回填 04-22。
- **Phi-3/OpenELM：** Phi-3 初始文件 [65be4e0](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/commit/65be4e00a56c16d036e9cbe96b0b35f8aa0f84b0) 04-22 16:21:56Z 已为 BJT 04-23，Microsoft [Azure 官宣](https://azure.microsoft.com/en-us/blog/introducing-phi-3-redefining-whats-possible-with-slms/) 04-23；原板技术稿 2404.14219 在 04-23。OpenELM 的 v1 04-22 23:12:03Z 提交已过 BJT 窗， [仓初版](https://huggingface.co/apple/OpenELM/commit/1900662240bdae4962ac1c37cd57d78af8ec031e) 04-23 18:24:04Z 即 BJT 04-24，[04-24 原板](https://web.archive.org/web/20240424043254id_/https://arxiv.org/list/cs/new) 出现 2404.14619；没有更早可证同核心正文，不把月度作者页当精确日期。
- **Instruction Hierarchy：** [RSS](https://openai.com/news/rss.xml) 的 `Fri, 19 Apr 2024 19:00:00 GMT` 折 04-20 BJT；[精确 v1](https://arxiv.org/abs/2404.13208v1) 的提交与 [04-23 原板](https://web.archive.org/web/20240424000243id_/https://arxiv.org/list/cs/new) 的公开层分开。只保留窗外提醒，不复述安全操作。
- **围绕贡献门槛：** [TV100](https://arxiv.org/abs/2404.12407v1) 用时间相邻的一类节目建立素材，未有机制隔离对照；[Cocoon](https://arxiv.org/abs/2404.12552v1) 在普通业务表上加语义分型/审查，不能由应用提升推出 LLM 架构或 Agent 执行契约；[Dubo-SQL](https://arxiv.org/abs/2404.12560v1) 同时换模型、SFT/RAG 与输入输出组合，较高 BIRD 分不隔离可复用机制，对照入选 LLM-R2 把规则提议与确定性执行分开。 [Proactive Conversational Agents](https://arxiv.org/abs/2404.12670v1) 分类/展望未给新可靠执行或反证；[LLM Supply Chain](https://arxiv.org/abs/2404.12736v1) 是 agenda，不能据此声称已验证治理接口。 [MVRAG](https://arxiv.org/abs/2404.12879v1) 的多角度相对现有 query 扩展主要是法律/医学知识提示调优与域数据，没有可区别的检索消费者机制、权限或质量闭环。
- **安全与阶段边界：** [2404.12916](https://arxiv.org/abs/2404.12916v1) 的主要新增是主动攻击，保留身份而不采可复现过程、转移/绕过参数或数据；[2312.08207](https://arxiv.org/abs/2312.08207) 同样只核安全相关家族身份并关闭操作性采用。防御论文 SOPHON 与联邦真实性证明只采有限验证边界。临床预测、放射报告/数据、PDE 与遥感任务应用不因 Transformer/diffusion 名称变成主线；例如 2404.12634、2404.12920、2404.12355。12452 的采用对象是同题扰动下的拒答实验，不采任务的医学事实。
- **撤回：** [2404.08707v2](https://arxiv.org/abs/2404.08707v2) 命中本日 Replacement，版本记录明确 withdrawn，不评分或进入 Books；后续 v3+ 不是本次事件。定点查询当前本窗口 README 未见依赖该撤回版本的采用链。

## 3. Replacement 层边界和机构停点

公告 Replacement 组入选 MASE、Sycophancy、Low-Resource Cost-Performance 与 MM1 四件。独立复核另发现 New 中的 Lean Copilot 已有 [NeurIPS 2023 MATH-AI 工作坊正文](https://mathai2023.github.io/papers/4.pdf)，故按跨渠道重要修订处理；两边 50 题的自主成功和人工步骤相同，当前稿新写前提检索与聚合读数，不能把旧机制和旧对照重计为首发。只重读差额；两份 arXiv HTML 未生成的技术修订以官方精确 PDF 比对。代表性其余处置：

- [2303.16421v2→v3](https://arxiv.org/html/2303.16421v3) 核同模型题目/结果无实质新增；[2402.16880v1→v2](https://arxiv.org/html/2402.16880v2) 新的是致谢；[2402.17205v1→v2](https://arxiv.org/html/2402.17205v2) 题摘重述，没有新 STEM 评测协议。
- [2310.00074v1→v2](https://arxiv.org/html/2310.00074v2) 的人类一致性、错误类型细分、费用及提示 ablation 在 v1 已有；v2 主要移动正文/附录和显式限制，限定 GPT-4 self-evaluation 未测，不报第二项普遍机制。 [2311.04205v1→v2](https://arxiv.org/html/2311.04205v2) 已有强模型改写给弱模型以及 one-/two-step 主要结果；正文突出 one-step、将重述材料改分章节，不按改写题名计算新实验机制。
- [2401.07553v1→v2](https://arxiv.org/html/2401.07553v2) 已有相同语言约束预测/安全 RL 主方法及表格；[2401.15969v1→v2](https://arxiv.org/html/2401.15969v2) 增说明/评审信号，ViT routers 主对照没有改变；没有访问被暂停评审入口。
- [2404.09894v2→v3](https://arxiv.org/html/2404.09894v3) 改相关工作/内容审核背景，不把 glitch token 分类作新操作或安全承诺。[2404.11098v2→v3](https://arxiv.org/html/2404.11098v3) 正文核心无差，[2404.11769v1→v2](https://arxiv.org/html/2404.11769v2) 无新理论或表格结果，[2404.04997v1→v2](https://arxiv.org/html/2404.04997v2) 仅收录信息。实际版本浏览止于目标更替事件，不拿现行更高版本覆盖它。
- Seed 类型 1 页读到 19/18/10 = 47 停在 offset 40 `has_more=false`；类型 2 为 2/0/0，offset 20 返回无列表但标 `has_more=false`。原 `PublishDate` 以毫秒换 BJT，目录声明分别 52、31；共 49 条并非完整一个月，更不当 04-22 新作品数量。其他厂方实际检查至正文 §2 给出的历史断点。

Books 实际写后只核 Ch76 的检索提案和交付分责、Ch24 的前向条件映射与证据限制；独立日级接受由报告 §6 维护。
