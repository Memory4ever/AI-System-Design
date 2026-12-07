# 2024-03-23 来源与筛选记录

- 报告窗口：北京时间 2024-03-22 单日。2026-12-03 上午执行，原始页按各自日期字段判定；不把提交或捕获时间当公告时刻。
- [arXiv 官方 CS 新公告存档](https://web.archive.org/web/20240322161809id_/https://arxiv.org/list/cs/new)：页面头日期 Fri, 22 Mar 2024；三组 New / Cross / Replacement 384 / 45 / 270，原始捕获 SHA-256 `ff96da374f6046a8097f9829c41472576b6cefc45297d60c0ce6b25227ffae27`。这三个数字是原板行数，不是本研究题摘队列、当日新论文总数或候选数。
- 发现方式：对本单页做有界主题筛选；先在 cs.CL/LG/AI 识别基础模型、表示、训练/后训练、采样、评估和可靠性；cs.DC/AR/PL/OS/PF 补访存、稀疏/加速器、编译、spot/多卡；cs.CV/RO 补多模态融合、视频生成、视觉 grounding、动作/世界状态；cs.IR/MA 补检索、策略路由、工具/对照轨迹。实际可复查标题检索含 `language model|llm|transformer|diffusion|foundation model|inference|distributed training|parallelism|quantiz|gpu|retrieval|multi.modal|agent|world model|grounding|fine.tun|benchmark|safety`，随后人工读对应类别邻域中的新命名题名（例如 Parcae、depyf、ReNoise、WikiFactDiff、Cobra）；不以标题正则作为准入门。明确无关的类别主题不扩池。停止于该公告三个组末尾和具体事件必要原件，无跨日 Catchup。
- 计数单位是 arXiv ID/来源家族。同冠名不同作者/年份如 Parcae 不自动去重。以当日公告的 New ID 和当前身份页核对，正式会议日期不回写为首发；仅有具体较早版本线索才恢复。修订只在对当日判断有影响时读精确版本与需要的旧依据。在已见安全题名中只保防御、评价或隐私边界，不记录可操作攻击流程、材料或样例。腾讯混元和用户暂停的 OpenReview 条目没有访问。

## 机构入口：各自停止边界

| 入口 | 实际边界、相邻物和限制 |
| --- | --- |
| OpenAI [Research](https://openai.com/research/) / [官方 RSS](https://openai.com/news/rss.xml) | RSS 完整条目，3 月 21 日 JetBrains 与 3 月 25 日 Sora first impressions 夹窗，无 3 月 22 日主线条目；论坛 MFA 是产品账户事项，不作研究命中。 |
| Anthropic [Research](https://www.anthropic.com/research) / [Alignment News](https://www.anthropic.com/news?subjects=alignment) | 研究/公告索引按目标日期定点，回核 [Claude 3 family](https://www.anthropic.com/news/claude-3-family) 3 月 4 日和 [Haiku](https://www.anthropic.com/news/claude-3-haiku) 3 月 13 日，未把后续补充版卡片倒计。 |
| Google [Research 三月档](https://research.google/blog/2024/03/) / [DeepMind](https://deepmind.google/research/) | Research 三月档跨 3 月 20 日至 3 月 28 日；DeepMind 官方历史页 8–9 的 Jan–May 2024 邻域及 [Evaluating Frontier Models](https://deepmind.google/research/publications/78150/) 具名日期 3 月 21 日（[arXiv 2403.13793](https://arxiv.org/abs/2403.13793) 非本窗公告），不以风险出版物的后来版本倒推。 |
| Meta [博客第 8 页](https://ai.meta.com/blog/?page=8) | V-JEPA 2 月 15 日、SceneScript 3 月 20 日、OpenEQA 4 月 11 日；同窗论文由 arXiv 主题回核，不据目录断言论文零遗漏。 |
| [Qwen 第 8 页](https://qwenlm.github.io/blog/page/8/) | 2 月 4 日 Qwen1.5 到 3 月 28 日 Qwen1.5-MoE、4 月 2 日 Qwen1.5-32B 的档案，目标日无相应新技术文章。 |
| DeepSeek [研究入口](https://www.deepseek.com/) / [官方 DeepSeek-VL 发布日志](https://github.com/deepseek-ai/DeepSeek-VL#2-release) | 3 月可核机制原件/版本中 DeepSeek-VL 3 月 11 日发布、3 月 13–14 日 demo；不把 demo 或新版文档当目标日同机制首发。 |
| [Kimi 技术博客](https://platform.kimi.com/blog) / [MoonshotAI](https://github.com/MoonshotAI) | 官方可见档案最早到 2024-05-29，仓库和具体长上下文线索补检未恢复 3 月 22 日技术原文。3 月 18 日产品内测转述不算本窗新机制，未用转述填历史目录。 |
| [Z.ai Research](https://www.zhipuai.cn/zh/research) / [GLM-4](https://github.com/zai-org/GLM-4) | 公开 Research 目录可见条目与 2024 年 GLM 具名原件查漏；仓库里后续公开的模型不能替代本日技术稿，未获本日原件。 |
| [Seed Research](https://seed.bytedance.com/en/research) / [论文入口](https://seed.bytedance.com/en/public_papers) | 官方历史目录实际分页 type1 token 0/20/40 各 19/18/10（47/52），最后 `has_more=false`；type2 token 0/20/40 各 2/0/0（2/31），20、40 均终止。type1 最早一页覆盖 2024-01 至 2024-04，复核可见 PublishDate，未出现本日条目。类型总数与可见行不等，arXiv 具名补检不能补齐厂商历史目录。 |
| [百度 ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) / [官方标签](https://github.com/PaddlePaddle/ERNIE/tags) | 中文目录实际可见时间止于 2026-04-15，标签及所见 2024 文心研究线索未定位本窗机制正文；目录不覆盖本窗。 |
| [Xiaomi MiMo](https://mimo.xiaomi.com/) | 官方 Paper 清单最早技术报告 MiMo 为 2025-05-12，目标窗不适用该公开研究线。 |
| [MiniMax English](https://www.minimax.io/blog) / [中文](https://www.minimaxi.com/blog) | 可见中英档案下界分别是 2025-10-27、2025-01-15；2024 定点回查未找到当日机制原件。下界是当前网页可见边界，不推断机构不存在或无发布。 |

## 具名去重与排除

- [2403.13839 depyf v1](https://arxiv.org/html/2403.13839v1)：作者在 [PyTorch Dev Discuss 原帖](https://dev-discuss.pytorch.org/t/torch-compile-can-be-debugged-now/1595) 2023-10-23 已公开生成码可调试机制；对照原帖与 §4/Table 1 后，只将论文新给的固定兼容性验证列为本日事件，不重计工具首发。
- [2403.14197 FiD](https://arxiv.org/abs/2403.14197)：[ACL 2023-12 原文](https://aclanthology.org/2023.findings-emnlp.784/) 同作者、同任务与同一 context quality 结果、cross-attention 偏置处置；arXiv 不是首发，无新的设计事件。
- [2403.14148 CMD](https://arxiv.org/abs/2403.14148)：[2024-02-26 OpenReview 捕获](https://web.archive.org/web/20240226150805id_/https://openreview.net/forum?id=dQVtTdsvZH) 已显示 `readers=["everyone"]`、`pdate=1705410884697`、可用 paper link 和相同方法、抽样条件及网页摘要 FVD。捕获至少给出 2024-02-26 已公开的上界，不将采集时刻当发表时刻；ICLR proceedings 当前摘要另有数字，不反灌本日。
- [2403.14097 Parcae](https://arxiv.org/abs/2403.14097)：当日 arXiv 公告可核，[NSDI 2024](https://www.usenix.org/conference/nsdi24/presentation/duan) 正式 Apr 2024；[Catalyst 2024-02-29 捕获](https://web.archive.org/web/20240229161743id_/https://catalyst.cs.cmu.edu/publications.html) 原响应是 gzip，解压可见同作者标题列 2023 年 12 月并链接 [作者 PDF](https://hsword.github.io/assets/pdf/nsdi2024-parcae.pdf)。现链接 404、精确 CDX 无 200、2023-12-02 的目录捕获无条目；证明 2 月已有公开列载，不能把失效链接当已恢复的原稿。未采用本窗首公开或性能主张。
- [2403.14119 C-TPT](https://arxiv.org/abs/2403.14119)：当日公告确切；[ICLR 论文目录](https://proceedings.iclr.cc/paper_files/paper/2024/hash/23ff02034404b65776080cbf7148addd-Abstract-Conference.html) 著录同内容，[OpenReview 精确条目](https://openreview.net/forum?id=jzzEHTBFOT) Web/API 重定向 challenge，精确 forum/PDF 的截至窗内 CDX 无成功快照；[2024-03-05 作者仓库 README](https://github.com/hee-suk-yoon/C-TPT/blob/c60268f9cc93c5a5f2f001ba167824c9abea6b7e/README.md) 只有代码将更新，不能算正文日期。保留外部日期核验，不由登记日期补造公开。
- [2403.14608](https://arxiv.org/abs/2403.14608)：PEFT 总结算法/系统目录，题摘未提出改变比较前提的新对照。 [2403.14562](https://arxiv.org/abs/2403.14562)：semantic decoding 是术语与研究议程，没有收敛/执行机制或经验证的系统节省。
- [2403.14006](https://arxiv.org/abs/2403.14006)：affective computing 中更换提示、温度、top-p，域内结果不能和“改写同意图的成对一致性”混用；无可采用的迁移条件。 [2403.14077](https://arxiv.org/abs/2403.14077)：媒体取证应用套用 MLLM 的提示比较，未建立可接受的跨来源认证或可靠性门槛。
- [2403.14074](https://arxiv.org/abs/2403.14074)：混合密集检索目标在 FEVER 的改进未提供可复用的 RAG 证据消费边界。 [2403.14252](https://arxiv.org/abs/2403.14252)：把图文档、布局、指令整合到文档提取，题摘增量是专用适配和任务覆盖，没有隔离版面导入与任务混合的通用选择条件。
- [2403.14141](https://arxiv.org/abs/2403.14141) 与 [2403.14598](https://arxiv.org/abs/2403.14598)：视觉模型提示现成 segmenter 对保留对话有帮助，后者以 mask token/head 承接多个分割任务；按现有外部模块接口保留局部事实，不把分割榜单和单任务迁移推断为模型融合/执行边界改变。 [2403.14599](https://arxiv.org/abs/2403.14599) 个人概念头触发新 embedding 是受限加标签任务，未建立通用身份、授权或缺失概念的可靠回退。
- [2403.14274](https://arxiv.org/abs/2403.14274)：仅筛防御性代码评估；角色讨论与初步单评测数值不支持自主执行或可靠安全审批。 [2403.14358](https://arxiv.org/abs/2403.14358) 仅可分隔的规则/分布图任务仍是特定能力试用，相关 AI for Science 部分未进入候选。 [2403.14018](https://arxiv.org/abs/2403.14018) 非模型基础设施， [2403.14023](https://arxiv.org/abs/2403.14023) 非本项目范围，不进入攻击/合成系统细节。
- [2403.13910](https://arxiv.org/abs/2403.13910) 三项短程机器人操作的 AR 演示采集，未提供 VLA 模型/闭环迁移对照；[2403.14353](https://arxiv.org/abs/2403.14353) 设备专用局部连续视频分类的 NPU 三任务调度，未涉及基础模型 workload 或模型生命周期的通用语义。 [2403.13916](https://arxiv.org/abs/2403.13916) 输入生物特征场景的生成拼接，不是基础生成方法。 [2403.13850](https://arxiv.org/abs/2403.13850) 领域流体建模，按 AI for Science 暂缓；明确范围外不再做精确日期查询。
- [2403.14409](https://arxiv.org/abs/2403.14409) 仅域内职业代词介入与选择性 benchmark 界，不能把定位 proxy 和有限行为保持宣称为普遍去偏；与更具体的编辑约束/单独泛化测试证据分开。 [2403.14227](https://arxiv.org/abs/2403.14227) 教育场景角色试验不定义 Agent 的独立编排机制。 [2403.14312](https://arxiv.org/abs/2403.14312) 任务提示演化/过滤与逐步讨论组合，题摘没有预算隔离或新执行失败边界。

## 替换组的定点处理

- `2306.01181v2`：比较精确版本的版本说明和题摘；当日明显变化是公开实现链接，预训练样本隐私暴露的中心判断早于本窗，排除操作性 artifact，不当新防御机制。
- `2310.04451v2`：题摘不变、会议状态说明变化；不复述或链接操作性攻击方法，未将会议收录当作新机制。 `2403.13507v2` 主题主要是操作性攻击，精确版本题摘同、无校正/撤回信号，排除；`2403.13502v2` 专用工业故障诊断领域的安全评测，精确题摘不变，不外推到基础模型。
- `2403.13213v2`：基线身份与题摘不变，报告 9 页 4 图不变，删除投稿状态文字，不把安全主题或后来的正式发表单独判为重要修订。当前身份页可见后续 v3/v4，但未据此跨窗整读。
- `2310.16343v2`：实际题摘从 ChatGPT/GPT-4 叙述改为开放模型为主，新增 constrained generation 方法/评价口径，作为本窗修订独立查看；不重算家族分数，证据见报告。对其他 replacement 只查找题名、原板说明及实际有重要变化信号的可分隔内容，不遍历整个历史。
