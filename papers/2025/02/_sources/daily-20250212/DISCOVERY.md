# 2025-02-12 Daily — 原始发现依据

北京时间窗 `2025-02-11 ～ 2025-02-11`，恢复执行始于 2026-12-02 14:26 +08:00。

- 原件：[arXiv 官方 cs/new 历史公告](https://web.archive.org/web/20250211194652id_/https://arxiv.org/list/cs/new)，保存的是来源正文，不是当前滚动页。原页标题 Tuesday, 11 February 2025；下载字节 SHA-256 `f4b427635f99fc46faea8a43708a7b0ccb47ed874ded1a7545da03865fb14ef5`。828 New、112 Cross、617 Replacement 为全科宽榜边界，均不是逐项审阅计数。以原榜公布日及已校验的 EST 公开批次落本北京时间日期，不把 PDF 提交时间、站点捕获时刻或本次恢复时间当作公告。
- 限定主题（合取分类/主题词与题摘语义）：`cs.CL/LG/AI` 查语言模型、表示、训练、RLHF/数据、采样与评价；`cs.DC/AR/PL/OS/PF` 查 GPU/FPGA/低位宽、模型运行时、通信/诊断、并行与 kernel；`cs.CV/RO` 查通用视觉语言、生成、world model、embodiment/VLA；`cs.IR/MA` 查向量检索、RAG、工具/记忆/多 Agent；跨类同 ID 一次。New/Cross 到本日该页末；补看相关系统、IR、RO/MA 标题，含 Oracular Programming 等未被架构词覆盖的命名。Replacement 只定位明确变更/纠错或具体已知机制信号，不倒推所有旧稿。摘要语义与原件撤回标记优先；AI for Science 暂缓。
- 此文件不镜像禁止材料。腾讯混元整源及关联材料、用户指定的 Google/OpenReview 家族均跳过，不泛排其它 Google/腾讯。安全/生物/暴力仅允许防御判断，未展开放大风险的算法或复现。

## 查询与停止点

| 切片 | 实际检索组合与人工补读范围 |
| --- | --- |
| 语言模型、训练、正式评测 | `cs.CL cs.LG cs.AI`；language/foundation model、Transformer、MoE、tokenizer、pre/continued/post-training、preference/DPO、reward、test-time/sampling、distillation、long context；补看没有 LLM 字样但提及数据/标签、reasoning、residual 或 benchmark 的题名与题摘。 |
| 系统与编译 | `cs.DC cs.AR cs.PL cs.OS cs.PF`；GPU/FPGA/CIM、expert/token routing、offload/prefetch、quantization、kernel/compiler/runtime、latency/throughput、parallel/collective、monitoring/trace；另读有限的这些小类显著机制名（XPUTimer、Oracular Programming、MetaML-Pro、DyPe、LoRASA）。不泛收通用 HPC、传统网络或芯片任务。 |
| 通用多模态与执行 | `cs.CV cs.RO`（含上述交叉分类）；foundation/generative model、vision-language、video/DiT、multimodal、diffusion/consistency、world model、action-conditioned、VLA/embodiment、时序缓存；补查 DSL 命名、同系列项目和已知早发线索。不将所有 CV/机器人任务视为主线。 |
| 检索、记忆、Agent | `cs.IR cs.MA`（含 `cs.AI/cs.CL` 相关交叉）；RAG/vector search、dense/sparse、tool-use/function calling、Agent、planning、多 Agent 协作、workflow/trace、memory、闭环环境；补查不含关键词而题目显示系统接口或评价边界的项。 |
| 重要修订与安全 | 原榜 Replacement 只对目标主题内的新方法/对照、明确更正、撤回或安全信号开展核实。逐项正面结论来自日榜实际版次；只在 2404.02138 与 2406.01561 有改变当窗判断，定点读紧邻版本。安全只记可支持防御和验收的层次，不放入操作/复现细节。 |

切换到站外仅用于明确的 14 个每日源和具名早稿/修订身份核对。覆盖停止在当日历史 `cs/new` 同一页三段，不滚入其它日期，不把多次命中当新家族；[次日原始榜](https://web.archive.org/web/20250212190721id_/https://arxiv.org/list/cs/new)只确认 2502.07617 的归属，不扫描它的其他条目。实际作者证据读到能够说明机制和主要反证为止，v1 以后版本只用来识别撤回、纠错和重复，未当成本窗证据。

## 代表性排除与实际归属

首批接受口径由主协调者先核：2502.05202、2502.05370、2502.05413、2502.06042、2502.05867，以及范围外、贡献不够、仅作者名修订、AI for Science 四类代表。该校准不等同于所有全文已独立签核。

| 分层 | 定点材料及具体判断 |
| --- | --- |
| 清楚不在当前范围 | [2502.05638](https://arxiv.org/abs/2502.05638v1) 将已有 SFT/提示应用于临床信息抽取，证据限该标注流水线；[2502.06026](https://arxiv.org/abs/2502.06026v1) 为 PDE 科学模型，暂缓；[2502.05878](https://arxiv.org/abs/2502.05878v1) 用 RAG/LLM 做金融时间序列应用，题摘未表明新的通用检索/推理机制；[2502.05317](https://arxiv.org/abs/2502.05317v1) 对 Apple Silicon 的通用 HPC 对照未落到实际 LLM 运行。此类不为不影响处置的日期另取原件。 |
| 同主题但未过贡献门槛 | [2502.06559](https://arxiv.org/abs/2502.06559v1) 提供既有 benchmark 问题的荟萃，未新增可证的测度或改变某项评价选择；[2502.06279](https://arxiv.org/abs/2502.06279v1) 新增长辩论语料与难度示例，但初测没有分开长上下文读取、规则领会和评分配置来修正现有机制；[2502.05957](https://arxiv.org/abs/2502.05957v1) 以已有工具/工作流组合做到无代码定制，题摘没有形成有别于通用 Agent 编排的验证、状态提交或稳定控制合同；[2502.05944](https://arxiv.org/abs/2502.05944v1) 泛称动态融合、beam 和局部/全局优化，题摘没有独立增量及可靠性条件足以选它。 |
| 定点边界：通用系统与表示 | [2502.05850](https://arxiv.org/abs/2502.05850v1) 的通用 FPGA DNN HLS 搜索没有实证落到 Transformer 推理预算、内核或本书关键接口；[2502.06304](https://arxiv.org/abs/2502.06304v1) 的异构映射主要是通用不规则工作负载，和 MoE/LLM 调度只能类比；[2502.06309](https://arxiv.org/html/2502.06309v1) 虽有模拟器件非对称更新的理论解释，§3–5 的响应函数条件、合成/CIFAR仿真无法关联到具体的大模型训练取舍，不收进当前主线；[2502.05432](https://arxiv.org/abs/2502.05432v1) 将动作量化用于分类/异常检测，题摘未给出对通用视觉—语言表示、生成或控制的新接口及边界。 |
| 安全/限制（不打开工程化实现） | 2502.05209 与 2502.05772 的题名/题摘要点指向攻击可行性或复现；没有获得足以独立采用的防御设计证据。不从论文提取攻击手段或复现模板，也不因有安全关键词就扩词扫危险材料。给定报告只采用与误判、监测、证据不足相符的防御边界。 |
| 非实质修订与撤回 | [2502.00203v2](https://arxiv.org/abs/2502.00203v2) 更新作者名称，无机制/评测变化；[2501.11613v5](https://arxiv.org/abs/2501.11613v5) 公告只记录 §1.2 更名、§5.3 未来方向和 typo，无可采增量；[2502.05400 的撤回说明](https://arxiv.org/abs/2502.05400v2) 中，作者以发表审批为由临时撤回 submission，v2 标记 withdrawn。该记录提交 UTC 02-11 21:30:16（北京已 02-12），不伪报为本窗撤回公告；只用于本次现在重审中的撤回状态，不评分被撤回后仅由后续版本恢复的稿。 |
| 独立发布不重复 | [IBM ITBench](https://research.ibm.com/blog/it-agent-benchmark) 原作者说明 2025-02-07 已介绍同核的真实运维场景/度量与低成功率；[arXiv 2502.05352](https://arxiv.org/abs/2502.05352v1) 这次是再公告，没有发现另一个实质技术事件。作者项目的旧公开说明不自动把真正新机制倒移：2502.05202 的 2024 UAG 只覆盖 Alg.2，保留本窗算法 3/4。 |
| 已知 ICLR 早稿信号 | 同核 [SeCom 官方出版页](https://www.microsoft.com/en-us/research/publication/secom-on-memory-construction-and-retrieval-for-personalized-conversational-agents/)、[DeGF](https://proceedings.iclr.cc/paper_files/paper/2025/hash/109cf25cbc36037deecdbeabfa199956-Abstract-Conference.html)、[Systematic Outliers](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4e23bee2df5fc72018d9d74d875d7cf3-Abstract-Conference.html)、[ProverQA](https://proceedings.iclr.cc/paper_files/paper/2025/hash/862819c227b16f9af64dd6ad6cfdf275-Abstract-Conference.html)、[在线样本重权](https://proceedings.iclr.cc/paper_files/paper/2025/hash/ded26b348d55953a4863d41540b7d5c4-Abstract-Conference.html) 与当前窗 arXiv 2502.05589/06130/06415/06563/06733 核题名、作者和方法。ICLR [CFP/Policy](https://iclr.cc/Conferences/2025/CallForPapers) 表示 11 月公审、2025-01-22 决定并在通知后公开 submission/reviews；有同核早于本窗的强事件依据，不主张已取精确论坛 pdate 或逐字相同。直接论坛和两 notes API（如 `z8dzEojgvN`、`gU4ZgQNsOC`、`C25SgeXWjE`）受 challenge，未找到有本窗的明确新贡献，不将其作扁平候选或自动启用所有 OpenReview 检索。 |

## 影响候选的日期凭证

- [Self-Training Tool-Use](https://arxiv.org/abs/2502.05867v1) 在本日原榜 New；arXiv v1 提交 2025-02-09 12:06:10 UTC 不是公告，NAACL 全文属后续事件，作者同题核对未发现更早的具体正文信号。
- [Graph-Based Vector Search](https://arxiv.org/abs/2502.05575v1) 在本日原榜；[Crossref 的 ACM DOI](https://api.crossref.org/works/10.1145/3709693) 登记的 `published-print` 为 02-10、`published-online` 为 02-11、`created` 为 02-11 15:45:06Z，纸刊期标不是线上全文日期；未发现更早可证在线全文，合并为一项。
- [Social Deduction](https://arxiv.org/abs/2502.06060v1) 在本日原榜 New。作者 [377a7109](https://github.com/SocialDeductionLLM/SocialDeductionLLM.github.io/commit/377a7109bcd4506467290f1164e1d63f246e218c) 在 UTC 02-09 23:18:52（北京 02-10 07:18:52）增加[固定修订 PDF](https://raw.githubusercontent.com/SocialDeductionLLM/SocialDeductionLLM.github.io/377a7109bcd4506467290f1164e1d63f246e218c/imgs/SocialDeductionPaper.pdf)及首页链接；[Pages 部署](https://api.github.com/repos/socialdeductionllm/socialdeductionllm.github.io/deployments?per_page=10) 同 SHA 创建 UTC 02-09 23:19:20，[状态](https://api.github.com/repos/socialdeductionllm/socialdeductionllm.github.io/deployments/2188183784/statuses) 只剩 23:24:42 inactive，原 Actions run 已 404。当前能下载固定 bytes 不等历史公开。保留可能的提前公开，不把该家族列本窗；若恢复成功上线/可访问时间与正文同核证据按真实日期处理。
  Social Deduction 固定 PDF 已恢复 1,525,442 字节（SHA-256 `d2e47169b076fcdf416e4b4a574ec95cc931d204614300a1df474be1ff724e79`），首面抽查同题、同作者、同听/说训练机制；文件不是无关的同名稿，但仍未填补浏览器可见的历史时间。
- [VLM 100B](https://arxiv.org/abs/2502.07617v1) 不在本窗原榜，确在[次日原榜](https://web.archive.org/web/20250212190721id_/https://arxiv.org/list/cs/new) item448；[DeepMind 02-11 记录](https://deepmind.google/research/publications/132991/) 为摘要，两按钮都是 arXiv，不证明同日作者技术全文，已通知 02-13 独占处理。
- 重要修订在本日 Replacement：[2404.02138v4](https://arxiv.org/abs/2404.02138v4) 的相邻 v3→v4、[2406.01561v4](https://arxiv.org/abs/2406.01561v4) 同理；当窗采用的差额和撤回界限已落于报告，不按最初提交日或最新版本取代。

## 档案恢复记录

这些是实际入口请求 `20250211194652id_` 返回的抓取位置（UTC 时戳是存档时间，不是页面事实发布时间）；读可恢复 HTML 或解压实体后只看本窗近邻领域切片，不用无下载等同空结果。对不可完整覆盖的机构，附表外辅助搜索仅作发现，未解释为零命中。

| 入口 | 返回的原件及限制 |
| --- | --- |
| OpenAI Research | [20250214164852](https://web.archive.org/web/20250214164852id_/https://openai.com/research/)：专题卡头可见 o3-mini 01‑31 等旧条，非完整 02-11 发布目录。 |
| Anthropic Research | [20250211002424](https://web.archive.org/web/20250211002424id_/https://www.anthropic.com/research)：窗口进行中的首页，不代表后续全日。 |
| DeepMind / Google Research | [20250209190308](https://web.archive.org/web/20250209190308id_/https://deepmind.google/research/) 是窗前主题/出版精选含未来已排期会议；[20250206221838](https://web.archive.org/web/20250206221838id_/https://research.google/pubs/) 是更早的目录。不能把出版年份/分类或当时精选解释为当窗全量。 |
| Meta Research | [20250210135835](https://web.archive.org/web/20250210135835id_/https://ai.meta.com/research/)：窗前主题页，未取得可覆盖 02-11 的发布清单。 |
| Seed / Z.ai | [Seed 20250817203449](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers)、[Z.ai 20260628180638](https://web.archive.org/web/20260628180638id_/https://www.zhipuai.cn/zh/research)：快照比目标日晚数月以上，未继承为全窗结果。 |
| ERNIE / MiniMax | [ERNIE 20250630092452](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/) 是 06-30 的 4.5 开源页；[MiniMax 20260603043913](https://web.archive.org/web/20260603043913id_/https://minimaxi.com/blog) 给后来文章卡，不作为 02-11 历史零命中凭证。 |

只复用本窗公开原件，不依赖捕获文件的临时本地位置或前后日报结果。无运行、代码审计、训练或 GPU 复现声明。
