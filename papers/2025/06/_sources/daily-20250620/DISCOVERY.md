# 2025-06-20 Daily：发现、公告日期与筛选

窗口为北京时间 2025-06-19 完整自然日，检查自 2026-11-23T14:21:34+08:00 开始。先查注册表每日项，后按具名证据补检；不扫描每周来源。机构日期有可靠时区字段的保留该字段，不反推任意展示日期的时刻。

## arXiv 原始出处与主题切片

- [Wayback 定点索引](https://archive.org/wayback/available?url=arxiv.org/list/cs/new&timestamp=20250619130000) 指向 20250619125833；[arXiv 原始公告重放](https://web.archive.org/web/20250619125833id_/https://arxiv.org/list/cs/new) 完整 2,297,783 bytes、SHA256 `0b2d789f51be6058b9cac06c0feeda8d35d3f3726e8f2c133782390a5f93ff0a`。页头为 `Showing new listings for Thursday, 19 June 2025`；页面标示 New/Cross/Replacement 共 765，逐段解析分别 409/54/302，首尾为 New `2506.14772..2506.15684`，Cross `2207.01732..2506.15643`，Replacement `2110.07660..2506.14673`（列表顺序，不是提交号区间）。页尾完整；不再翻页。这是单一 CS 聚合页而非逐类别重复清单。
- 按 [2025 年日程及发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，该周三晚美东批次为北京周四。Juneteenth 有[原公告](https://blog.arxiv.org/2025/06/17/attention-authors-temporary-changes-to-announcement-schedule-due-to-upcoming-holidays/)（直达受节流，用[官方 WP 原帖响应](https://blog.arxiv.org/wp-json/wp/v2/posts?after=2025-06-16T00:00:00&before=2025-06-20T00:00:00)返回 `content.rendered`）：周三 14:00 ET 后的新提交会推至周日晚；不取消先前已经发布、页面显示 6 月 19 日的这一批。Wayback 捕获时刻只证明列表当时可见，不声称是每篇发表时刻。
- 主题入口限制 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，匹配每条任一分类。分切模型与后训练（LLM/language model、Transformer/MoE、token/vocabulary/update、instruction/SFT/RL/reward、evaluation/calibration）、运行时（serving/inference/generation、KV/cache、GPU/HBM/CXL/kernel/compiler、distributed/parallel/checkpoint/recovery）、Agent/RAG（agent/tool/plan/retrieval/grounding/memory）、多模态（vision-language/VLM、audio/speech/video、world/model/action、diffusion/caption/quantization）。主题与同义标题补检同一原始页的 New/Cross 与相关 Replacement；只对语义可能相关者读完整摘要，不建立 765 行待审任务。crossover 按裸 arXiv ID 对齐；定点 revision 按榜中当版，而非今天的最新版。
- New/Cross 中本报告条目的截止证据是当日官方入榜 + 精确 v1；已核当日所知的作者早稿、同期项目链接/实质修订信号。当前 abs 的 Comments/历史仅作轻量状态核查；一般后续 v2/v3 不回填为本窗内容。

## 机构检索与停止依据

| 来源 | 实际范围及可追入口 | 处置 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) + 站内域搜索 `June 18/19/20 2025 + model/training/inference/research`；定点 [emergent misalignment 公告](https://openai.com/index/emergent-misalignment/)与[模型发布日志](https://help.openai.com/en/articles/9624314-model-release-notes)。 | 具名首发在窗前；本次限定检索未找到窗内新增技术原件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Engineering](https://www.anthropic.com/engineering)；定点 `June 18/19/20 2025 + inference / model / agent`。官方 [Confidential Inference](https://www.anthropic.com/research/confidential-inference-trusted-vms) HTML 的 `datePublished: 2025-06-18T00:00:00.000Z`，不把记录的 2026 `dateModified` 作为历史新稿。 | 窗前；Engineering 目录的 Desktop Extensions 在后一条周段（6 月 26 日）；由其工具安装线索引出的 MCP 本版另列。 |
| SRC-GOOGLE-AI | [DeepMind 六月博客页](https://deepmind.google/blog/page/7/)、[Google Research 六月档](https://research.google/blog/2025/06/)、[DeepMind 论文目录](https://deepmind.google/research/publications/)和[Google Research 发表目录](https://research.google/pubs/)限定上述主题与 6 月 18–20 的具名匹配。已核 06-17 [Gemini](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-model-family-expands/) 与 [06-24 Gemini Robotics On-Device](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices/) 的时间分列。 | 上述发布不在窗口；具名停查原件及替代路径保持停止。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[博客历史页](https://ai.meta.com/blog/?page=4)、[Global Search 历史页](https://ai.meta.com/global_search/?page=5)，限模型、训练、生成、系统。 | 6 月 18 日 [ANZ 案例](https://ai.meta.com/blog/llama-helps-efficiency-anz-bank/)是既有模型迁移和企业采用，未披露可归因的新机制，不为这一排除另请求时区。V-JEPA 2 新发布在 06-11。 |
| SRC-QWEN | [Qwen 历史页 2](https://qwenlm.github.io/page/2/)覆盖 06-05 的 Qwen3 Embedding 至 06-26 的 Qwen VLo/06-27 TTS；定向标题与 Qwen model/embedding/VL 检查。 | 所见命中均窗外。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)与[官方发布目录](https://api-docs.deepseek.com/news/news250528/)；相邻 R1-0528（05-28）到 V3.1（08-21），`June 18/19/20 + architecture / reasoning / serving`。 | Chimera 为 TNG，并非 DeepSeek 官方模型发布，另按论文家族处理。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)从 K2（07-11）回至长思考 API（05-06），以及 [MoonshotAI GitHub](https://github.com/MoonshotAI)限该三日新项目/长上下文、推理、Agent 的标题线索。 | 没把博客目录或 GitHub 的当前排序当活动时间。 |
| SRC-ZAI | [首查 Research](https://www.zhipuai.cn/zh/research)，官方按钮增加 `page`；[页 2](https://www.zhipuai.cn/zh/research?page=2) 响应状态 `nextPage:3,hasMore:false`，最早展示 2025-12-07；直接请求页 3–6 无增加，按首次末页停。另核 [官方新版本说明](https://docs.z.ai/release-notes/new-released)、[zai-org](https://github.com/zai-org)的目标日期与 GLM、Agent、VL。 | 目录实际没有延伸到这一天；有限补检后仍不作历史完整断言。 |
| SRC-BYTEDANCE-SEED | [Seed Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[模型 portfolio](https://seed.bytedance.com/en/seed_model_portfolio)、[ByteDance-Seed](https://github.com/ByteDance-Seed)，窗前 [Seedance 技术报告](https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available) 06-11、窗后 [Seed1.6](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6) 06-25。 | 合作署名从 arXiv 与作者 repo 核；与 arXiv 跨来源归为同一论文家族。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)当前导向官网与 [ERNIE 官方 repo](https://github.com/PaddlePaddle/ERNIE)，定点区分 06-30 那批开放权重与本窗。 | 本窗有限历史入口；未见可采用机制原件。 |
| SRC-XIAOMI-MIMO | [MiMo 官网 Paper/Blog](https://mimo.xiaomi.com/)原 HTML 有 MiMo-VL Technical Report（06-04）；[XiaomiMiMo GitHub](https://github.com/XiaomiMiMo)日期窗检索，题目限推理/VL/后训练。 | 不以当前页摘录或近邻首发推估目标日内容。 |
| SRC-MINIMAX | [新闻室](https://www.minimax.io/news)、[官方 Blog](https://www.minimax.io/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)和机构域定向查找。 [M1](https://www.minimax.io/news/minimaxm1) 06-16 站点日、[Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02)站点及正式发布已归 06-18；[MiniMax Agent](https://www.minimax.io/news/minimax-agent)官方显示 06-19。 | Agent 发布文从垂直流程到通用产品、展示使用案例和可交付物；没有训练、可靠性或执行架构的可区分受控证据。不按产品声望准入，不为排除项递请求绝对日期。 |
| SRC-MCP | 由 Anthropic Engineering 的具名桌面工具安装条目想到同周的明确版本，直接打开 [本版 changelog](https://modelcontextprotocol.io/specification/2025-06-18/changelog) 和[唯一 tag](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18)，没有遍历 Weekly 源。 | [官方 API](https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/releases/tags/2025-06-18)：`tag_name=2025-06-18`、`draft=false`、`prerelease=false`、`published_at=2025-06-18T20:09:59Z` → 北京 06-19。 |
| SRC-TENCENT-HUNYUAN | 用户要求完全停止，未搜索、未打开、未替代寻访。 | 不是零命中。 |

Google 的具名已停材料保持关闭，不请求替代；本日没有常规扫描按周组或会议全站。补检只用于定位所列原件；搜索结果不是正式日期和证据来源。对两处目录断点的 Wayback 定点结果分别是百度 `20250630092452`、智谱 `20260628180638`，均不覆盖目标日；不把这个查得的最近快照当成目标历史原件。

## 代表性初筛与复核改判

- [2506.14799](https://arxiv.org/abs/2506.14799v1)：使用已有 CLIP 作媒体角色统计的人机信任问卷，影响这一应用的展示，不提供训练、表示或可靠性的新设计边界。
- [2506.14997](https://arxiv.org/abs/2506.14997v1)：针对人群问卷分布的模拟检验；当前结论为所测民调的群体偏差，不搬到一般模型评估或安全判定。
- PARC [2506.14808v1](https://arxiv.org/html/2506.14808v1)虽在 06-19 New，[CVPR 官网](https://cvpr.thecvf.com/Conferences/2025)公告 06-12 proceedings 已可用；[同题官方论文](https://openaccess.thecvf.com/content/CVPR2025/html/Schmalfuss_PARC_A_Quantitative_Framework_Uncovering_the_Symmetries_within_Vision_Language_CVPR_2025_paper.html)刊 pp.25081–25091。两版均有随机猜测校准及 22 模型／7 数据集／11 种变化的核心实验；本日 New 不据为首次公开，也没有已证的重要新差额。早稿在窗外，不为不影响处置的具体时区推定日期。
- [2506.15138](https://arxiv.org/html/2506.15138v1)：复核补纳。其精确 128K 预切分、seed 与评分消融对「少 token 必然保质量」给出反例；保留为标准审阅，但 token 数不代理吞吐。
- [2506.15001](https://arxiv.org/abs/2506.15001v1)：针对每段短文本重新优化特殊 token，不是通用句向量可逆或无训练压缩；局部重建闭合，不纳入长期编码结论。
- [2506.15544](https://arxiv.org/abs/2506.15544v1)：ALE/PQN 中多跳残差和二阶 optimizer 是实际机制，但无 LLM 或本项目训练形态的直接验证；不把领域强化学习的结果借用作 LLM 可扩展性。
- [2506.15513](https://arxiv.org/abs/2506.15513v1)：不带文档和带文档的两个路径输出 KL 低，合理含义仅为当前 perturbation 没使输出显著变化；可靠上下文与模型既有答案相同也可能给同样信号。窄条件的影响间隙、benchmark 和模型输出校准不能独立识别因训练数据记忆造成的污染；不采用宣称的黑盒记忆诊断。
- [2506.15480](https://arxiv.org/html/2506.15480v1#S6.SS1)：独立复核纠正初筛。确版 §6.1 对答案单独监督和上下文一起监督作了对照，并分别测试提供、撤去相关证据；这构成有限但实际的设计取舍，纳入标准审阅。该实验不把监督 token 数量与 mask 完全解耦，不采用真实性或模型内部遗忘主张。
- [2506.15675](https://arxiv.org/abs/2506.15675v1)：采集第一人称步行与无人机视频、补相机轨迹并以子集训练生成模型是有效数据投入；本窗记发现，未把地域规模或样例视频当新 action-conditioned dynamics、长期一致性或可执行控制约束。
- [2506.14794](https://arxiv.org/html/2506.14794v1)：复核区分 [TNG 说明](https://www.tngtech.com/en/about-us/news/new-research-paper-on-the-assembly-of-experts-for-tngs-chimera-model/)确认的四月权重，与 06-19 New 中载有全量/仅 routed 合并和筛选阈值对照的技术稿。HF 的 May 31 字段与 arXiv 提交日一致，不证明早公开正文。仅补纳技术实验差额，不把权重重算或把输出长度当墙钟速度。
- 医疗、气象、分子等范围外的明确项目就地关闭；触及可复用攻击、入侵或危险操作的材料不恢复流程、不记录样例或运行复现，不把排除等同没有防御研究需求。

## 定点核对的先行材料与修订

- SALMONN 第一个相关 [作者历史 README 8f3baf2](https://github.com/bytedance/video-SALMONN-2/blob/8f3baf26eb00ec8bb8a13dc8a434154a7bfa02ec/README.md)明确 06-18 释出代码，计划仍将发布视觉和音频模型及 final 版本。GitHub API 的该提交时刻 06-18T08:00:55Z；其 badge 尚指另一 arXiv ID，不是 2506.15220 的正文。[后继 README](https://github.com/bytedance/video-SALMONN-2/blob/f232209222c9f14869f5aa246da445183a4f5a4f/README.md)在 06-19T03:00:47Z 才改成该论文链接。论文 v1 在 06-19 官方 New 段，因此只计技术报告；不虚构论文全球绝对首发。作品使用同一模型名的后续 2+/Pro 不返写。
- [Show-o 作者库](https://github.com/showlab/Show-o)把 06-19 权重、06-27 训练代码、9 月的视频理解分列。现有 [2506.15564v1](https://arxiv.org/html/2506.15564v1)与 06-19 New 身份相符；HF 等显示 06-18 与提交日期相符但不是官方公告日期。
- [QTIP v4](https://arxiv.org/html/2406.11235v4)在 Replacement 段。只与精确 [v3](https://arxiv.org/html/2406.11235v3)核新增 Appendix Llama 3 对照与初层反证；不是新架构首发。[CloudMatrix v2](https://arxiv.org/html/2506.12708v2)在同段，对比 [v1](https://arxiv.org/html/2506.12708v1)只核摘要所用性能归一及 Tables 3–4/8/10 的分母变化；不回填 v1 的口径。
- [Informed Correctors v3](https://arxiv.org/html/2407.21243v3)在 Replacement 第 501 项。独立复核确认式 9 与算法 1 新增相对备选的 margin 排序，并核 text8 写实指标与 ImageNet 的函数求值预算口径；作为重要修订，不重计原方案。
- 精确引用检查：DreamGen [2505.12705v2](https://arxiv.org/html/2505.12705v2)在相关正文只见标题变化；LaViDa [2505.16839v3](https://arxiv.org/html/2505.16839v3)比较 caption 表头/行文与资助段；NoWait [2506.08343v2](https://arxiv.org/html/2506.08343v2)的 NoThink 免责声明与措辞变谨慎，预算和所比方法不变；TransXSSM [2506.09507v3](https://arxiv.org/html/2506.09507v3)、VideoMAR [2506.14168v2](https://arxiv.org/html/2506.14168v2)未见受检正文变化；Ring-lite [2506.14731v2](https://arxiv.org/html/2506.14731v2)只见团队署名变化。不为格式或文字重述重算家族。其余无当前实质信号的 Replacement 不扩成逐版本队列。

## 独立校准覆盖

`root` 首批独查 14851/14852/15025/15155/15461/15556 v1；第二批独查 14808/14813/14866/14907/14965/15006/15076/15078/15307/15425/15522/15588/15595/15601/15645/15680/15682 v1；第三批核 14824/14912/15021/15220/15564/15649 v1、两项具名修订与协议节点；末批核 15174/15251/15635 v1。制约包括版本身份、仿真不能当部署、下游 SLO、聚合层面的防御性评估，以及产品与实现证据分开。实际 Ch28 / Ch35 / Ch54 三处有单独写后复核；这些不抵整日验收。
