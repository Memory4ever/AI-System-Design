# W06：周级机构来源初筛

检查日期：2026-12-08（北京时间）。只查 2025-02-02 至 02-08 的开源模型、训练/推理、Agent、图像生成、VLA 与世界模型技术；相邻日期条目用于划定停止位置，不作为候选。发布页、历史目录、题目索引和月报的权限不同。

| 来源 | 查阅入口、停止与具体发现 | 处置或缺口 |
| --- | --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/)现版结果从新近内容开始；以 site 限定、2025-02-02～08 的 model/deployment query 定位 [02-06 Le Chat](https://mistral.ai/news/all-new-le-chat/)，读开头与 Flash Answers、功能、平台和 Enterprise 预览说明。 | 代表排除：产品可获取和集成事实有据，Flash Answers 只有厂商宣传速度，没有执行机制、台架或同质量对照。当前 News 首屏和定向检索不证明历史 News 全量。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 和 [2025 年分页样例](https://allenai.org/papers?o=101)多只标年/venue；日期切点用[研究目录](https://allenai.org/research?o=81)和[二月月报](https://allenai.org/newsletters/2025-02-newsletter)的项目原文：首个可复现实验 [Tülu 3 405B](https://allenai.org/blog/tulu-3-405B) 为 01-30，[ScholarQA](https://allenai.org/blog/ai2-scholarqa)为 01-21，[DSRI 合作原文](https://dsri.org/blog/tabletop-red-teaming-for-ai-safety/)为 2024-12-20。 | 三个具名结果均非本窗首发，二月再次收录不移动日期；年份型论文档不是逐日公告，目录选择性收录不排除缺项。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)题名及日期表中 2025 最早可见 05-29 Kontext；对 bfl.ai 用 02-02～08 FLUX/image generation 定向补检。 | 可见 Research 切面没有同窗技术发布，非整个机构全史。 |
| SRC-PHYSICAL-INTELLIGENCE | [首页](https://www.pi.website/)的同期相邻卡：01-16 FAST → [02-04 Open Sourcing π₀](https://www.pi.website/blog/openpi) → 02-26 Hi Robot；打开 02-04 正文及 [openpi](https://github.com/Physical-Intelligence/openpi)。 | 提请校准：发布的可验证增量是 π₀ flow 和 FAST AR 的同框架代码、base/任务 checkpoint 与目标平台使用资格；不将两篇旧方法当 02-04 首发，不从若干演示反推任意机体。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog)按 Research/News 两组查日期跨越：技术末段是 2024-12-02 Generating Worlds → 2025-09-16 Generating Bigger and Better Worlds。 | 可见技术目录未见同窗项，新闻/外链不作模型依据。 |
| SRC-SSI | [Updates](https://ssi.inc/updates)核到最早 2025-07-03 人事/公司更新；[主页](https://ssi.inc/)为使命和路线声明。 | 没有可采用的本窗公开技术正文；不推断未公开研究或有日旧目录全量。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)和 [News](https://reflection.ai/news)查可见列表的时间边界与模型/RL/Agent 发布；现站未露出 02-02～08 历史列表。 | 可见档案不到目标期。需本窗官方公开目录或具名同版材料；不记零发布。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)的官方公开启动为 2026-03-10。 | 本窗不适用；没有把后来组织回套到成员早期工作。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)最早可见 2025-09-10，[News](https://thinkingmachines.ai/news/)最早 10-01 Tinker。 | 目标窗早于可见的技术发布档；没有历史记录不单独证明机构不存在。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 01-28 TOPLOC → [02-06 SYNTHETIC-1](https://www.primeintellect.ai/blog/synthetic-1) → 02-20 正式轨迹发布。读 02-06 Tasks & Verifiers 和 GENESYS、核 [作者仓](https://github.com/PrimeIntellect-ai/genesys)。 | 提请校准：本窗实际变化是任务和验证器异步组织的初始 artifact，不是成熟 RL、轨迹终版、外部机器可用性或学生质量。数学等通用安全切面可保留，不纳入双用途题材和可用于攻防复现的任务。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)核 01-30 日文 TinySwallow/TAID 到 02-25 英文 TAID 条目之间的日期卡。 | 02-25 对既有技术的发布不回填本窗；当前 Blog 日期片段未见当窗模型合并/搜索技术。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/)的 [Updates](https://recursive.com/updates)公开启动在 2026-05，首次技术材料更晚。 | 面向此来源不适用；不推断团队成员前序工作。 |
| SRC-MIND-LAB | 配置目录 [Mind Lab](https://macaron.im/mindlab)已转官网，核 [Publications](https://www.mindlab.im/publications)及 [Updates](https://www.mindlab.im/updates)可见起点分别在 2026-05、2025-12。 | 早于可见研究入口，当前技术记录不回填；没有当窗材料。 |
| SRC-SAND-AI | [Org](https://github.com/SandAI-org)、[MAGI-1](https://github.com/SandAI-org/MAGI-1)、[MagiAttention](https://github.com/SandAI-org/MagiAttention)作者发布历史首批分别为 2025-04-21 与 2025-04。 | 本窗不适用这两个有标识的研究入口；不以当今 org 目录断言成员无先前研究。 |
| SRC-EVERMIND | [官网 EverCore 链路](https://evermind.ai/)、[Blogs](https://evermind.ai/blogs)与 [EverOS Releases](https://github.com/EverMind-AI/EverOS/releases)；可见具日技术记录远晚于 W06。 | 需要本窗可追溯的研究资料，现有产品内容与后史不可倒灌。 |
| SRC-METR | [Updates](https://metr.org/blog/) 01-17 → [02-08 Frontier AI Safety Policies](https://metr.org/fsp) → 03-11；[Research](https://metr.org/research/)成功见 02-12 DeepSeek-V3 evaluation。 | 02-08 是政策索引、现页含后来的补充，未见新能力测量机制或本窗技术评价；不用其索引替代 Meta 的精确版 PDF。02-12 评估窗外。 |
