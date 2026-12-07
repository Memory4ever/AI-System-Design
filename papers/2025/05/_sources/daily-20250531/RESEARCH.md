# 2025-05-31 日报：原始入口、首公开归属与筛选记录

窗口为北京时间 `2025-05-30`。实际取证始于 `2026-11-23T08:12:30Z`。本记录不是第二份候选表；当前判断与进度见[日报](../../31/README.md)。未处理每日窗口之外的来源组。用户停查腾讯及替代入口，以及已指定的 Google OpenReview 原件和同身份替代；不以停查代替负结果。

## arXiv：日期与停止位置

- [Wayback Availability HTTPS 原始地址](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250530190000) 返回 `timestamp=20250530184228`、`status=200`；HTTP 原始地址的 Availability 查询单次返回 5.0s `client timeout`。HTTPS 的 [id_ 重放](https://web.archive.org/web/20250530184228id_/https://arxiv.org/list/cs/new) 可读（`curl --compressed`），原站页头 `Showing new listings for Friday, 30 May 2025`，`Total of 1186 entries`；New `#1–639`、Cross `#640–693`、Replacement `#694–1186`；原页 2,000 上限，All/More 已不可用，非后面仍有页。日期根据页头与[历史日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)（美国东部周四 20:00 公告、周五邮件日；05-29 EDT 20:00 对应 05-30 BJT 08:00）。实际抓取为 `05-30 18:42:28Z` 即 `05-31 02:42:28 BJT`，**是次日保存的快照，不是公开时刻**；不把 v1 提交时刻当公开时刻。
- 切片：在 `cs.CL/LG/DC/AI`（以及同义词 recall 的 `cs.DL`）查训练目标、并行、KV、内核/SLO、评估与 Agent；`cs.CV/RO` 查 VLM、生成、世界状态与 VLA；`cs.AR/PL/OS/PF` 查 GPU kernel／推理运行时；`cs.IR/MA` 查 RAG、工具与协作。在上述类别内查看 title/subject 并以 `MTP|语言模型|reasoning|speculative|KV|kernel|GPU|distributed|MoE|quantization|world model|vision-language|multimodal|agentic|tool use|retrieval` 等同义表达召回，再用具名材料补检（FlashFormer、SCORPIO、Mustafar、DINGO、MAPLE、VideoReasonBench、TrajViT、ToolHaystack 等）。跨号段按 arXiv ID 去重；Replacement 仅对具名变化信号核验，不转成全部 493 条的阅读队列。来源是原站快照，工具过滤只用于发现，不作为贡献判断。

### 首批独立准入

独立读者 `/root` 回查六个精确原文完整题摘，两项关闭、四项保留：

| 榜编号／固定来源 | 贡献或排除理由 |
| --- | --- |
| [#22 MTP 课程](https://arxiv.org/abs/2505.22757v1) | 活跃未来头顺序改变 NTP-only 与 draft 端的质量取舍。 |
| [#23 FlashFormer](https://arxiv.org/abs/2505.22758v1) | 首批按机制保留；后续发现作者仓库已有同核心早稿，首公开日期移至保留项（下文），不算本窗候选。 |
| [#130 MAD](https://arxiv.org/abs/2505.22960v1) | 对照独立采样和单体细化；讨论组织方式、模型能力与难度的条件。 |
| [#409 KVzip](https://arxiv.org/abs/2505.23416v1) | 重构改变共享上下文打分者的可见性和可复用边界。 |
| [#8 LLM-ODDR](https://arxiv.org/abs/2505.22695v1) | 关闭：收益粒度是出租车调度及公平业务目标，不改变模型／Agent 机制。 |
| [#47 Anomalies by Synthesis](https://arxiv.org/abs/2505.22805v1) | 关闭：有 test-time guidance 与编辑特征比较手段，但对象是越野图像像素异常检测，不支持状态、VLA 或控制设计判断。 |

FlashFormer 新发现的早稿与日期隔离：作者仓库 [PDF 路径提交记录](https://api.github.com/repos/cheetah-lang/flashformer/commits?path=Flashformer.pdf&per_page=10) 有 [641d4ce3 原件](https://raw.githubusercontent.com/cheetah-lang/flashformer/641d4ce3f148ab449e32ac829652e03ab0810dac/Flashformer.pdf)（上传 commit 05-27T20:08:24Z，SHA-256 `a1d02d176f51c5d237221a1045db7c0601b94409b5fa408d737672037b3e982e`）和 [2dbcbb45 原件](https://raw.githubusercontent.com/cheetah-lang/flashformer/2dbcbb459b81a6433d0b8e6260ef964e972d74df/Flashformer.pdf)（作者列表格式 commit 21:39:35Z，SHA-256 `850c9f1905083b6ec1264ed310b9cc22ad30abb2818ff365b9c9a9f560298363`）。两份 PDF 与 05-30 公告的 arXiv v1 均有相同标题、交叉作者、整模型共享搬运/全局同步、同一 H100 对照及流水深度实验；arXiv v1 多三作者，未检出影响本项目采用命题的新增机制。它们不是只含实现的提交。[同期公开事件档](https://data.gharchive.org/2025-05-27-21.json.gz)对唯一仓库记录 `CreateEvent 2025-05-27T21:37:40Z, public:true`（BJT 05-28），但该事件未绑定 PDF；21/22 UTC 两小时匹配该仓库未见 PushEvent、[仓库最近历史存档查询](https://archive.org/wayback/available?url=https%3A%2F%2Fgithub.com%2Fcheetah-lang%2Fflashformer&timestamp=20250528160000)无快照。文件内容与提交时间可核、具体文件可见日未核；只留精确日期重开条件，不认定 05-30 首次公开或另收一个重要修订。

### 具名边界与后批停点

- [#590 Knowledge Insulation](https://arxiv.org/abs/2505.23705v1)：作者 [05-28 发布页](https://www.pi.website/research/knowledge_insulation)具同一作者、同一 action expert 与预训练语义隔离贡献，并链接[正文](https://www.physicalintelligence.company/download/pi05_KI.pdf)；排除本窗初次发布，只交真实归属日定点去重。
- [#16 HiDream-I1](https://arxiv.org/abs/2505.22705v1)：作者 [官方项目](https://github.com/HiDream-ai/HiDream-I1#updates)分别标 I1 权重 04-07、E1 权重 04-28 和技术报告 05-28；05-28 日期声明链接现在的 arXiv，而目标日榜确有 v1，需分开处理是否存在窗前同核心全文，不用权重提前证明全文已公开。
- #614 ATLAS：原站宽榜有 Google 作者线索，无法不扩大停查范围来排除身份碰撞。因此仅留身份／范围隔离；对该候选未访问原始论文或 OpenReview，不作同一性的推论，不计候选。
- 精确修订点查：#1019 [AMoE v2](https://arxiv.org/html/2505.08944v2)，公布槽解析为 v2；与 v1 的有意义正文变化限三处 `AsyncMoE`→`AMoE` 名称一致，基线、实验结果和机制未变，不入选。#1041 [Quartet v2](https://arxiv.org/html/2505.14669v2) 增 A.3–A.6 的直接性能分解、Prefill、PTQ 与训练计算披露，保留为重大证据修订，不重计家族评分。#1122 [SpecMQuant v2](https://arxiv.org/html/2505.22179v2) 修剪摘要排版并把 Fig. 1 最后图例 `W4A8-QQQ` 更正为 `W4A8-QQQ-g128`，暴露分组标签，未换正文的 W4A16/A100 采用命题、主表或验证机制；与 [05-30 日报的 v1 唯一身份](../../30/README.md)定位比较，作为定点测量标签纠错保留、不另收首发和评分，不将图例修订用来推广到未验量化配置。
- 后批已有正文的六项为 #106、#140、#176、#205、#530、#546。其余已查看原页完整题摘的具名续跑范围：#72、#77、#119、#193、#198、#221、#234、#269、#302、#323、#338、#340、#378、#382、#391、#420、#449、#485、#494、#497、#516、#521、#522、#533、#547、#548、#550、#559、#560、#569、#573、#629、#638。优先核 #323 的 SSD pinned buffer 布局对照（§III–V）、#497 的 segment credit 及 MC 费用（§3–4/App）、#533 的 fixed-precision/strict future mask 改变的表达域（Theorem 与 H）、#560 的同工具短对照与跨距离工具参数（§3–5）、#569 的 grounding/zoom 消融（§5/App A2）。这是下一步候选审阅或排除，不转成全部含术语命中的逐篇队列；已见原文节选的支撑域不能提前代签完整证据。安全相关材料只保留防御侧和评估边界，不传播攻击载荷、复现步骤或自动化攻击设计。

后续只处理本节已定位的切片：原榜 `#16, #77, #193, #198, #234, #302, #323, #338, #340, #378, #382, #391, #494, #497, #516, #521, #533, #548, #560, #569, #573` 共 21 项的精确 v1 已完成证据并写入报告。#16 的 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.22705) `registered=2025-05-30T01:43:44Z`、`findable`，原 README 的 05-28 链接到同一 ID；按路径、05-26～06-01 的上游 [README 提交查询](https://api.github.com/repos/HiDream-ai/HiDream-I1/commits?path=README.md&since=2025-05-26T00%3A00%3A00Z&until=2025-06-01T00%3A00%3A00Z&per_page=20) 空，不把它当全仓覆盖或前发证据。#340 的 [项目 README 历史](https://api.github.com/repos/eth-sri/matharena/commits?path=README.md&since=2025-04-25T00%3A00%3A00Z&until=2025-05-30T16%3A00%3A00Z&per_page=20)有 05-13 BRUMO 与 05-15 scripts，保留早 artifact，今日只审方法正文。#338 的 v1 不继承现页所列 2026 reader；#516 v1 是 MAPLE，不用现版 Agent-SAMA 的扩展模型和任务。

读精确 v1 摘要，必要时补决断段落后关闭的其余线索：

- `#72` 是 CaMeL 防御建议与威胁范围评论，没有新的可核实现、正式保证或相互控制的防御对照；既有 [#546 的主论文](https://arxiv.org/html/2505.23643v1)另审。仅记录防御边界，不采用侧信道操作。`#119` 奖励格式与单步动作准确，未把真实跨步质量或效果授权与任务特定奖励隔离。
- `#547` 以不同训练系的 checkpoint 和事实问答作相关比较，未隔离后训练或生成长度因果。[#550 HDRQ](https://arxiv.org/html/2505.23651v1) §§3–5 按局部曲率与量化模型至共同浮点起点的距离控制参数插值的误差屏障，ResNet 的 W3A3 消融有保持相同合并路径的结果。该方案的增量依赖共同浮点起点、连续参数插值及有代表性的多域校准；没有量化制品在不同 scale/group/layout 下直接合并的规则，也未比较任务适配后的基础模型或作用于 token loss 的校准稳定性。这一视觉域自适应局部结果不修改本项目量化制品可组合的条件；不因无 LLM 规模实验就否定曲率机制。`#559` 用已知可训练 connector 桥接两套资产，v1 主要给开源 baseline，没有新的交界语义或受控反证。
- `#629` 是驾驶 corner-case 数据与训练切片，仿真结果不足以证明可迁移的状态/action owner 或安全合同；`#638` 最初作为同类视区 grounding 排除，后查视觉再读取的独立对照改判（下文）。

两轮定点复核改判，均在本日报 New 段；不是重扫全榜：

- [#15 REAL v1](https://arxiv.org/html/2505.22704v1) 是题目明确的模型训练与防御质量判定，补足先前未记录的具名线索。§§3.2、4.1–4.3 区分功能与质量监督，以及分析和测试两类质量判定器的对照；仅记录防御评估结论，不采用或转述攻击样例、细节或复现。
- [#522 Muddit v1](https://arxiv.org/html/2505.23606v1) §4.4 Tables 3–5 定点核清：视觉主干的预训练未隔离，但联合图文 vs 仅文字预测损失确有对照，收益集中于图像生成、部分理解指标反向；原笼统「组合没拆开」不足以排除该命题。
- [#638 Argus v1](https://arxiv.org/html/2505.23766v1) §3.2、§4.5.1 Tables 3–4、附录 A.1 定点核清：不仅比较有无反馈，也比较对同一区域重编码和复用已提取的视觉 token，观察不同结果及上下文扩张与初始编码器条件。与 [#569 ViGoRL](https://arxiv.org/html/2505.23678v1) 的有无裁剪反馈不是同一设计对照。
- [#221 Infi-MMR](https://arxiv.org/html/2505.23091v1)、[#269 RoboTransfer](https://arxiv.org/html/2505.23171v1)、[#420 Diversity-Aware Policy Optimization](https://arxiv.org/html/2505.23433v1)、[#449 Socratic-PRMBench](https://arxiv.org/html/2505.23474v1)、[#485 PCPO](https://arxiv.org/html/2505.23540v1)：此前按未分离配方、外部证据有限或只测代理排除，实际分别存在同超参／起点、实机混配、同权重正负资格、分开的错误位置与识别方向、固定损失／样本的决定性对照。已局部恢复为本窗标准审阅，只采用 §4 写出的小命题，不推为通用因果，也不改 Books。

## 小米 MiMo：两家族的不同公开物

- MiMo-VL： [GitHub 作者 commit Atom](https://github.com/XiaomiMiMo/MiMo-VL/commits/main.atom) 的 `init MiMo-VL-7B` 是 `7280a2d029ce99fbbb50607d661dbf06c690e7b4`，`updated=2025-05-30T01:30:03Z`。固定版本 [README](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-VL/7280a2d029ce99fbbb50607d661dbf06c690e7b4/README.md)明确发布模型、链接报告；同 commit 的 [PDF](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-VL/7280a2d029ce99fbbb50607d661dbf06c690e7b4/MiMo-VL-Technical-Report.pdf) 实际 12,773,948 bytes，SHA-256 `3d64b57cc23ebfd837f443eef060db15fc06be2400a72d9ca259e3a08bbc2d97`。固定 commit 的原件与作者的 [RL 提交列表](https://huggingface.co/api/models/XiaomiMiMo/MiMo-VL-7B-RL/commits/main)（`736cf4f6b58290aeecb7d8d737fd3be7b2ad6803`, 05-30 00:50:20Z）、[SFT 列表](https://huggingface.co/api/models/XiaomiMiMo/MiMo-VL-7B-SFT/commits/main)（`eed818cd575e1232b65c910ac54134e30426c5c0`, 00:59:12Z）同日，均有实际四片 safetensors 的 [RL tree](https://huggingface.co/api/models/XiaomiMiMo/MiMo-VL-7B-RL/tree/736cf4f6b58290aeecb7d8d737fd3be7b2ad6803?recursive=true)／[SFT tree](https://huggingface.co/api/models/XiaomiMiMo/MiMo-VL-7B-SFT/tree/eed818cd575e1232b65c910ac54134e30426c5c0?recursive=true)。`git ls-remote … refs/tags/*` 无可见 tag，不能补造 release tag。
- Git commit 时间不单独证明公开。其同日可见的外界上界有[IT 之家 05-30 公开报道](https://www.ithome.com/0/857/200.htm)，它明确报道同日官方公众号公告，并指向相同作者 PDF 位置及两种权重；只能用为同期可见性的外部佐证，机制和数值从固定作者 PDF 读取。小米 [2025 Q2 公司业绩公告](https://ir.mi.com/system/files-encrypted/nasdaq_kms/assets/2025/08/19/5-36-23/25Q2%20AC_ENG.pdf)亦把首次正式发布定位 2025 年 5 月，不能单独细定到日。不存在作者报告只有稍晚 arXiv 的情形：[该 v1](https://arxiv.org/abs/2506.03569v1) `Submitted Wed, 4 Jun 2025 04:32:54 UTC`，另一个渠道与事件，不能回填为 05-30 arXiv 公告。未采用当前 repo 中 2508 产品更新。
- 文本 MiMo-7B-RL-0530：[作者固定卡](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL-0530/blob/1c580f28e94561d9634b30d4c002284bf7d0671a/README.md) Updates 原字段 `[2025.05.30]`；[HF 提交 API](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL-0530/commits/main) 有 `60804bd37b9f45fee1d6cb5ab6ac5d98fb9256a4` 05-30 01:26:37Z 与 `2ab7cb1423ca7d880a07e1f0ef3d57f7a1649984` 05-30 11:47:03Z 均为权重上传。两 tree 均四分片（仅同路径和长度不足以鉴定相同 LFS 内容），同日发布只计一次、固定卡不追认任意后续权重。固定卡与[同日作者 GitHub README](https://github.com/XiaomiMiMo/MiMo/blob/6416c1715d7685f27388c5af040eed5e7b5b1908/README.md)只在 Updates 披露 RL 窗口变化，AIME 指标注明 32 次平均；[较后 GitHub 版本](https://github.com/XiaomiMiMo/MiMo/blob/3a3fe65e6081c9f340ff0d24d82c4d7a96a247c5/README.md)的 SFT 数量补述不能归给本日冻结原件。与 [MiMo 文本原报告](https://arxiv.org/abs/2505.07608) 及 MiMo-VL 都拆开。

## 到期机构查询依据

定点索引采用 `after:2025-05-29 before:2025-06-01` 或次日边缘 `before:2025-06-02`、`May 30 2025`，限定官网或作者账号；结果只用于发现，确切公开日回到原件。停止于定向结果首屏及原站下列日历／目录片段，不处理跨全域论坛、二手排行榜或未来日期。

| 来源 | 实际切片与可见边界 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/) + [官方 Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes) 与 [API 日期日志](https://developers.openai.com/api/docs/changelog)；官网小范围查模型、系统报告，论坛同日帖子排除，不视作 OpenAI 研究。 |
| Anthropic | [Research](https://www.anthropic.com/research) 与 `site:anthropic.com May 30 2025 research`；当前研究页不恢复当日，不能将结果限制等同完整覆盖。 |
| Google | [DeepMind News](https://deepmind.google/blog/) + [Research Publications](https://research.google/pubs/) 的按年过滤及域限定主题搜索。5-20 安全公告不在窗内；停查身份保持隔离，无 OpenReview 替代查找。 |
| Meta | [第 4 页](https://ai.meta.com/blog/?page=4) 与 `site:ai.meta.com May 30 2025 research model`；FAIR 原子模型属于暂缓的 AI for Science，不借 MoE 名目纳入。 |
| Qwen | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml)，返回近邻 05-22，官方域名定点查询；论文作者使用 Qwen 或出自 Tongyi Lab 不自证 Qwen 官方另行发布。 |
| DeepSeek | [官方版本日志](https://api-docs.deepseek.com/updates/#date-2025-05-28)、[原公告](https://api-docs.deepseek.com/news/news250528/) 日期 05-28；窗口索引不见新技术报告。 |
| Moonshot | [平台文章日期](https://platform.kimi.com/blog) 05-06 到 07-11 无中间项；GitHub 作者组织同日长上下文／模型／Agent 定点，无同日具名材料。 |
| Z.ai | [官方 Research 首入口](https://www.zhipuai.cn/zh/research) 可达，历史条目日期片段未能恢复；再定点官方发布说明与 GitHub 组织，首屏没有具名日期落窗，记受限。 |
| Seed | [研究页](https://seed.bytedance.com/en/research)及[公共论文](https://seed.bytedance.com/en/public_papers) 的可见新结果，另查官方域与 org 窗内研究；页面首屏不连续达 05-30，未把动态页面空响应写成零命中。 |
| Baidu | [技术博客](https://ernie.baidu.com/blog/zh/)可见栏目，官网/官方仓库日期限定；未得 05-30 历史目录。 |
| MiniMax | [英文](https://www.minimax.io/news)与 [中文](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 首屏／机构定点，不能恢复窗口完整日级历史条目。 |
