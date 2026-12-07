# 2025-07-27 Daily：来源、日期、筛选及交接

检查于 2026-11-22 北京时间 20:46–21:10；仅检查 `[2025-07-26 00:00, 2025-07-27 00:00)` Asia/Shanghai，即 UTC `[07-25 16:00, 07-26 16:00)`。来源资格、公开日期、贡献以及 Books 处置分别判断。主记录见[日报](../../27/README.md)，首批及外部反馈见[校准](./CALIBRATION.md)。未使用既有日报候选反推本日。

## arXiv 公告与正控

- [2025 年初固定公告文档](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)给出周日至周四 20:00 ET 的新稿、替代、撤回、跨列及参考更新时刻；遇节日可能延期。本窗等价纽约 07-25 12:00 至 07-26 12:00 EDT，前后常规公告槽对应北京 07-25 08:00 与 07-28 08:00。[2025-07 博客目录](https://blog.arxiv.org/2025/07/)两条均非本窗口加发通知；[当期状态存档](https://web.archive.org/web/20250726001808/https://status.arxiv.org/)只作状态入口，不以 200 或页面未见日志作负证。
- Wayback Availability 对 `https://arxiv.org/list/cs/new` 查询 `timestamp=20250726050000`、`20250728050000` 得 [20250726045702](https://web.archive.org/web/20250726045702id_/https://arxiv.org/list/cs/new)、[20250728045833](https://web.archive.org/web/20250728045833id_/https://arxiv.org/list/cs/new)。原榜均回 200、读到页尾，标题分别为 Friday 25 July、Monday 28 July；New / Cross / Replacement 的 `showing` 分别等于 `412/55/295` 和 `384/44/244`。前榜回放捕获落在本窗但榜是前窗的 Friday 批次，不能以回放日替代公告日。主题查漏限定 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 的长上下文/训练目标、工具 Agent、生成/具身、推理/GPU 等相关主题标题及已知原始发布；不把前后两份全 CS 榜逐项转为审阅队列。本窗常规槽为空，未使用 Catchup，也没有用提交查询作为公告证据。
- DataCite 二次核验：在 `https://api.datacite.org/dois` 用 `prefix:10.48550 AND registered:[2025-07-25T16:00:00Z TO 2025-07-26T16:00:00Z]`，`page[size]=5`，响应 `total=0,totalPages=0`；前侧正控同样字段改为 `2025-07-25T00:00:00Z TO 2025-07-25T08:00:00Z` 则返回 `total=881`，页中包含 2507.18061。查询上端为闭区间，即比报告半开窗多一个边界瞬时；两者均只是 DOI 旁证。日期级字段 `Available` 不用于填时刻，精确 DOI 逐项回读。

| 精确原件 | `Submitted v1` → `registered`（UTC，均为 `findable/arxiv.content`） | 判定 |
| --- | --- | --- |
| [TELEVAL v1](https://arxiv.org/abs/2507.18061v1) / [DOI](https://api.datacite.org/dois/10.48550/arXiv.2507.18061) | `07-24T03:23:55Z` → `07-25T01:31:55Z` | 前榜 New 具名，最早公告 `07-25T00:00Z`，北京 07-25。当前后续版本不回填历史。 |
| [GSPO v1](https://arxiv.org/abs/2507.18071v1) / [DOI](https://api.datacite.org/dois/10.48550/arXiv.2507.18071) | `07-24T03:50:32Z` → `07-25T01:32:09Z` | 前榜 New 具名，北京 07-25；[作者 Blog](https://qwenlm.github.io/blog/gspo/)另标 07-27。 |
| [Step-3 v1](https://arxiv.org/abs/2507.19427v1) / [DOI](https://api.datacite.org/dois/10.48550/arXiv.2507.19427) | `07-25T16:53:13Z` → `07-28T01:34:42Z` | 提交本身已在北京时间 07-26，仍是后榜 New 具名，北京 07-28；作者[模型页](https://chat.stepfun.com/research/en/step3)没有确定更早正文公开日，[权重仓](https://github.com/stepfun-ai/Step3)不等 07-26 权重发布。分记事件。 |
| [Step-Audio 2 v1](https://arxiv.org/abs/2507.16632v1) / [DOI](https://api.datacite.org/dois/10.48550/arXiv.2507.16632) | `07-22T14:23:55Z` → `07-23T01:55:48Z` | 作者[项目原页](https://chat.stepfun.com/research/en/step-audio2)的音频工具、理解与生成机制不从 WAIC 演示重新定日；最早常规公告和上界均为北京 07-23。 |

## 每日来源可复查停点

有界域名搜索用 `after:2025-07-23 before:2025-07-30` 加各来源名字及模型/训练推理/Agent/多模态相关词，窄检 07-26，旁日只定位正控，未扫描每周来源。Wayback 的日期是捕获 UTC，不冒充条目发布；仅辅助可用性不等当期整目录复原。

| ID | 实际读回及停点 |
| --- | --- |
| SRC-OPENAI | [07-23 Research Index](https://web.archive.org/web/20250723205638id_/https://openai.com/research/index/)与[07-29 同一路径回放](https://web.archive.org/web/20250729225730id_/https://openai.com/research/index/)均为 200；可读卡片同组，最晚 07-22 Penda（临床应用不纳入），随后是 07-17 ChatGPT agent 和 system card；`/news/research/` 作为归档代入口的最近回放仅 08-10。[官方 release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)七月从 07-29 Study Mode 穿 07-24 和 07-17。两端精选卡、notes 与域名时间搜索已查，缺 07-26 历史 Research 出版完整切片。 |
| SRC-ANTHROPIC | 对 07-25 12:00 UTC 查询 Wayback Availability 无精确匹配；[07-27 Research 回放](https://web.archive.org/web/20250727003256id_/https://www.anthropic.com/research)返回框架和内容 JSON，传输字段仅见 07-17/18 的更新时戳，不等发布日列表。[Alignment Science](https://alignment.anthropic.com/)七月主题的 [07-24 auditing](https://alignment.anthropic.com/2025/automated-auditing/) 与 [07-22 Subliminal](https://alignment.anthropic.com/2025/subliminal-learning/)和限时域名线索已查，只验防护边界；缺同源日期化 Research 归档。 |
| SRC-GOOGLE-AI | [DeepMind Blog 07-25 回放](https://web.archive.org/web/20250725085209id_/https://deepmind.google/discover/blog/)日期穿 07-23、22、21（IMO）；[Google Research 七月 Blog](https://research.google/blog/2025/07/)由 07-29/28 到 07-24。[Pubs 07-25](https://web.archive.org/web/20250725114041id_/https://research.google/pubs/)与 [07-28 回放](https://web.archive.org/web/20250728013313id_/https://research.google/pubs/)都返回正常。抽取两份首屏 `href=/pubs/` 去重后集合一致，但为通用目录（后侧 695 页），不是目标日或按日期穷尽的分页。只核上述 Blog、首屏日期锚及域名主题查询；不扩到全站会务或全部论文。 |
| SRC-META-AI | [Research 07-21 回放](https://web.archive.org/web/20250721211030id_/https://ai.meta.com/research/)只有框架，未用作日报负证。[Blog page 4](https://ai.meta.com/blog/?page=4)从 07-21 Llama/AWS 回到 06-27 Seamless Interaction；限时 Meta/FAIR 查询的具名机制线索 The Art of Tool Interface Design 回原稿处理，见 ACL 去重。未恢复目标日 FAIR 归档。 |
| SRC-QWEN | [07-27 Qwen 前页时序](https://web.archive.org/web/20250727195143id_/https://qwenlm.github.io/)列 07-27 GSPO、07-24 Qwen-MT、07-22 Coder，团队 [News](https://github.com/QwenLM/Qwen3)补出 07-25 Thinking；核过 HF [主支历史](https://huggingface.co/api/models/Qwen/Qwen3-235B-A22B-Thinking-2507/commits/main)、07-25 卡和 07-26 许可，详见校准。07-26 WAIC 转述不移动首次发布。 |
| SRC-DEEPSEEK | [主页 07-26 UTC 回放](https://web.archive.org/web/20250726190058id_/https://www.deepseek.com/)和[官方 changelog](https://api-docs.deepseek.com/updates/)；从 2025-08-21 V3.1 直接到 05-28 R1-0528。仅此布局及域名内定点补检，无落窗产品/API/研究正文新事件。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)自 08-01 K2 高速版至 07-17 Playground 和 07-11 K2；[K2 作者技术报告仓](https://github.com/MoonshotAI/Kimi-K2)的[早期报告提交](https://github.com/MoonshotAI/Kimi-K2/commit/776a8c9)与[后续 arXiv](https://arxiv.org/abs/2507.20534)不能把 07-26 模型展示改成首稿。目标窗主支 commit API 403（限流），只声明平台目录和已具名原件侧覆盖。 |
| SRC-TENCENT-HUNYUAN | 执行已知访问停止。未访问官方 Research、官方模型仓及其镜像/代路由，也不将其他来源的顺带提及用作混元证据。 |
| SRC-ZAI | Research 正常入口请求超时，Availability 最近回落到 2026；[官方 release notes](https://docs.z.ai/release-notes/new-released)和 [GLM-4.5](https://z.ai/blog/glm-4.5)官方 Blog 支持 07-28 发布。release/目录不能互代；只完成上述具名定点与开源记录核对，目标 Research 快照缺失。 |
| SRC-BYTEDANCE-SEED | [官方论文目录 08-17 回放](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers)相关日期从 07-31 Seed-Prover 过 07-24 [LiveInterpret 2.0](https://seed.bytedance.com/en/public_papers/seed-liveinterpret-2-0-end-to-end-simultaneous-speech-to-speech-translation-with-your-voice)到 07-21 与之前；[Triton-distributed 作者 News](https://github.com/ByteDance-Seed/Triton-distributed#news)作为系统具名补检。不据主支限流声称无提交。 |
| SRC-BAIDU-ERNIE | [六月末 Blog 回放](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)与 [06-30 开源说明](https://ernie.baidu.com/blog/posts/ernie4.5/)为已有 ERNIE 4.5 范围；当前中文入口转成产品主页；[官方仓](https://github.com/PaddlePaddle/ERNIE)当窗主支请求限流，域名检索未找到 07-26 研发原件，不能排除未归档 Blog 或 artifact。 |
| SRC-XIAOMI-MIMO | [官网 Paper](https://mimo.xiaomi.com/)列 09-19 MiMo-Audio 再往前至 06-04 MiMo-VL、05-12 MiMo。REST 当窗限流后，正常读 [MiMo](https://github.com/XiaomiMiMo/MiMo/commits/main/?since=2025-07-25&until=2025-07-27)和 [MiMo-VL](https://github.com/XiaomiMiMo/MiMo-VL/commits/main/?since=2025-07-25&until=2025-07-27)主支历史，两个加宽日期查询都返回 200 和无匹配，邻近 [MiMo-VL 07-21～24](https://github.com/XiaomiMiMo/MiMo-VL/commits/main/?since=2025-07-21&until=2025-07-24)同入口正控返回 07-22 的 Gradio 提交。因此只确认这两个主支切片，无当期 Paper/Blog 归档；07-26 查询最近可用捕获在 12 月。 |
| SRC-MINIMAX | [官方 WAIC 演讲稿](https://www.minimax.io/news/minimax-ceo-keynote-at-waic-2025-everyones-ai)07-30 后发，明确为开幕日演讲；内容是算力与 Agent 趋势、非新机制或受控证据。[Agent 初发](https://www.minimax.io/news/minimax-agent)06-19；[Agent 技术博客](https://agent.minimax.io/docs/techblog)现重定向，中文/英文历史文章覆盖未恢复，M1 主支当窗请求限流；没有把展台/演讲当成技术版本。 |

## 历史切片重开条件

| 受阻来源 | 仅重开这部分所需原件 |
| --- | --- |
| OpenAI | 07-26 北京自然日的 Research 可分页出版列表，或明确覆盖该窗且带 `publicationDate` 的官方历史导出；只补可能未被前后精选卡收录的模型/研究系统材料。 |
| Anthropic | 可确定 07-26 的 Research 归档数据或实际渲染的分页快照；可接受精确带日期的遗漏作者发布。只恢复正式 Research，已查 Alignment Science 题目不重做。 |
| Google | Google Research Pubs 以首次公开日期定位到 07-26 的相关论文批次/作者列表；DeepMind 则只缺靠近 07-26 收窗的历史研究列表或具体带日期原件，不重查已有七月 Blog。 |
| Xiaomi MiMo | 07-26 的 MiMo Paper/Blog 页面捕获、保留发布日期的原始目录或带日期的 MiMo 作者原件；不重跑已核实的两个主支时间切片。 |
| FAIR、智谱、ERNIE、MiniMax | 分别补 `ai.meta.com/research` 的 FAIR 论文、智谱 Research、ERNIE 旧 Blog/发布、MiniMax 中英技术 Blog 或 Agent Tech Blog 的目标窗归档或具体原件；产品展示或当前重定向不是替代。腾讯混元继续以获授权材料或明确解除访问停止为唯一重开依据。 |

## ACL 工作坊时间与候选归并

- [出版方 Matt Post 两条公告](https://groups.google.com/g/acl-anthology/c/D6JLayDkpHY)HTML 中消息记录的 Unix 秒分别是 `1753209739` 和 `1753471250`，即北京 `07-23 02:42:19`（主会及 Findings）与 `07-26 03:20:50`（工作坊）。邮件的原文说工作坊**已经**发布，因此只提供最晚可见界，不等于部署瞬时。[7 月 26 日会务日志](https://2025.aclweb.org/program/)只有现场签到，教程和宣讲日不等出版日。数据 [PR #5469](https://github.com/acl-org/acl-anthology/pull/5469)合并为 `07-24T22:52:52Z`（北京 07-25），并无公共正文部署证明；对应提交 combined status / PR workflow 列表均没有有效生产部署回执。现存[事件目录回放](https://web.archive.org/web/20250726213044id_/https://aclanthology.org/events/acl-2025/)位于窗后，可验证论文身份/内容，不能卡定首次可见日。抽验 REALM `.14/.16` 当前 PDF `Last-Modified` 为 12 月重存；L2M2 `.11` 和 KnowFM `.7` 的 07-22/21 字段分别只是文件时间，不表示访客可读。已查询 `.25`、L2M2 `.9` 的当期单篇 Availability，最近均为 11 月。重新打开的最小材料是本批 **production deploy 成功且可公开访问** 的记录，或目标作品的当期原始可访问件/带日期作者公告；仅查日期影响贡献未决项。
- 补检范围：07-26 UTC 回放的 [REALM](https://aclanthology.org/volumes/2025.realm-1/)、[L2M2](https://aclanthology.org/volumes/2025.l2m2-1/)、[KnowFM](https://aclanthology.org/volumes/2025.knowllm-1/)、[MAGMaR](https://aclanthology.org/volumes/2025.magmar-1/)、[XLLM](https://aclanthology.org/volumes/2025.xllm-1/)主题标题及相关完整摘要，用 Agent 工具与状态、记忆和隐私防护、多模态检索、结构生成与规划作入口。浏览这些卷标题至 `realm-1.33`、`l2m2-1.17`、`knowllm-1.12`、`magmar-1.13`（条目序号不连续）、`xllm-1.32`，不扫主会或全工作坊键值、不读攻击代码与附件。可复查样本见下；目录改号或后新增不自动属于本批。

| 代表性材料 | 作者筛选与日期结果 |
| --- | --- |
| The Art of Tool Interface Design、date-controlled tool use、StateAct | 同核心先稿 [2503.21036](https://arxiv.org/abs/2503.21036)、[2503.04188](https://arxiv.org/abs/2503.04188)、[2410.02810](https://arxiv.org/abs/2410.02810)，DataCite `registered` 分别是 `03-28T02:00:49Z`、`03-07T03:04:20Z`、`2024-10-07T02:07:45Z`。前稿已有状态机工具、日期控制评价、逐步目标/状态追踪；不能把后收录当成本日首次公开。 |
| Conditional Failure Recovery、CTIM-Rover、GitGoodBench | 具名早稿 [2507.06016](https://arxiv.org/abs/2507.06016)、[2505.23422](https://arxiv.org/abs/2505.23422)、[2505.22583](https://arxiv.org/abs/2505.22583)，登记分别 `07-09T01:51:25Z`、`05-30T02:00:44Z`、`05-29T02:20:29Z`。未因 CTIM-Rover 的负结果排除，排除的是重复公告假设。 |
| Knowledge Editors、From Data to Knowledge、VoxRAG | [2507.05937](https://arxiv.org/abs/2507.05937)、[2506.16912](https://arxiv.org/abs/2506.16912)、[2505.17326](https://arxiv.org/abs/2505.17326)，登记 `07-09T01:49:30Z`、`06-23T02:42:54Z`、`05-26T01:49:29Z`。指标错判、同语料频次测量和非转写音频检索均在先稿。 |
| [ToolReflection](https://aclanthology.org/2025.realm-1.14/)、[Snap-Think](https://aclanthology.org/2025.realm-1.16/)、[ToolReAGt](https://aclanthology.org/2025.knowllm-1.7/) | 分别有真实反馈训练、检测推理循环后切换工作模式、子任务检索与整任务检索对照的可核增量。查题名/同义词和作者、出版方日期后，尚不能把确切正文首公开定在本窗；与批次同一时点问题归并，不评分、不假签深读。 |
| [Loss Masking](https://aclanthology.org/2025.l2m2-1.11/)、[VLM parametric response rates](https://aclanthology.org/2025.l2m2-1.10/) | 前者验证遮掉敏感目标 token 损失这一防护是否能降低有限实验中的记忆，后者以检索失败但回答正确界定代理指标。均非单凭新任务分数入围；只缺准确公开日，合并定点重开，不作正面/安全保证。 |
| [CollEX](https://aclanthology.org/2025.magmar-1.2/)、[FrontierScience Bench](https://aclanthology.org/2025.realm-1.31/)、[XLLM 卷](https://aclanthology.org/volumes/2025.xllm-1/) | 前两者以科学馆藏/科研能力为目标，按 ROADMAP 暂缓，不因有 Agent、RAG 或 LLM 名称转入。XLLM 多数为结构化抽取、解析和特定任务；只对明确改变通用训练、表示或检索选择的题目补读，不为单一任务迁移查日期。攻防混合论文在本轮不取操作内容，只记录整体与单步防护必须分开评价这一抽检边界，不用这类条目作候选、安全保证或零遗漏断言。 |

## 表外与有界补检

- [WAIC 官方开幕说明](https://english.shanghai.gov.cn/en-WAICLatest/20250729/7eb6b488993b4c8e81831a1195a4bbcc.html)确定 07-26 会务；仅追具名作者资料，不把整会算 07-26 同时上线。RockAI 原型及 Runway Aleph 回正文；[SenseTime 日文官方回顾](https://www.sensetime.com/jp/news-detail/51170118?categoryId=51134757)明确 V6.5 现场发布是 07-27。[华为云六月公告](https://www.huaweicloud.com/intl/en-us/news/20250620192415143.html)及 [2506.12708](https://arxiv.org/abs/2506.12708)约束 WAIC 展品，不以展出重算技术正文。[StepFun 官方 Step-3](https://chat.stepfun.com/research/en/step3)确认机制身份，但不为现场原始稿产生日期；保留窗外 arXiv 归属及分离的权重事件。
- **InnoMegrez2：** [SII 07-31 正文](https://www.sii.edu.cn/2025/0730/c27a380/page.htm)的核心是每三相邻 MoE 层复用专家参数，报告储存规模与 active compute 不再由同一个参数数值描述。[联合发布方论坛目录](https://www.infinigence-ai.com/label/zhongyaodongtai-p5.html)和[合作方联想](https://mbrand.lenovo.com.cn/brand/ppn03401.html)定位 07-28 论坛（窗外），不能给第一次展台提供精确时间。固定[卡片 `dec8751`](https://huggingface.co/sii-research/InnoMegrez2-Preview/blob/dec8751be28500bde1c1591d938d6174138c39da/README.md)的 07-24 提交已有结构和 OpenCompass 表，其 `createdAt=07-20T14:44:19Z`、07-22 初始和 07-28 RoPE 修复只证记录时间。保留 07-26 日期疑项，待作者当日技术正文、该日有公开可见性日志的权重/卡片、或带日期的展板/发布录像；不把 07-31 文档日移动，也不以 07-28 论坛证明 07-26 无展示。
- **JoyAgent：** [作者早侧主支](https://github.com/jd-opensource/joyagent-jdgenie/tree/0837e7025e9de2a08851e6aa549eac88515c4744)与[本窗 README 改动](https://github.com/jd-opensource/joyagent-jdgenie/commit/2a3e10642cfc0974b060c301fe99f90fe231f011)已区分工程代码、WAIC 宣介和主支维护。看核心 Plug-in/Plan/Execute/子 Agent 说明及 GAIA 自报分数：可部署产品的组合没有隔离哪个机制或失败边界促成收益；本窗所见 README/初始化修补不构成新架构。因不改变设计，未继续追未核的精确“首次开源”时点。
- **SWE-bench/mini-SWE-agent：** [官方 Bash Only 协议](https://www.swebench.com/verified.html)与榜单 07-26 多模型行只说明固定最小 harness 下的配置和结果，不是 07-26 才发布 harness。[v1.0.0 发布](https://github.com/SWE-agent/mini-swe-agent/releases/tag/v1.0.0)为 07-22；[v1.2.0](https://github.com/SWE-agent/mini-swe-agent/releases/tag/v1.2.0)的精确发布字段 `07-26T21:18:15Z`、[PyPI wheel](https://pypi.org/pypi/mini-swe-agent/1.2.0/json) `07-26T21:18:37.322382Z` 均为北京 07-27；`--exit-immediately` 和上下文提示不冒充当天新实验。不同 harness 排名不是因果对照。

## Yan 2.0 Preview 具名重复排除

**初筛保留：** 曾拟就“离线原型显示模型内可写记忆与外部检索之间的设计分支”给 `2 + 1 + 2 = 5`。此处保留实际进一步比较的材料，分数仅为历史拟议，不进入本窗候选表。

| 原件及定位 | 实际读到的日期、内容和证据权限 |
| --- | --- |
| RockAI 收录[澎湃现场采访](https://www.rockai.net/info/activity/world-first-native-memory-large-model-yan-2-0-preview-waic-2025)；同一作者和正文经[澎湃新闻官方账号原发副本](https://k.sina.com.cn/article_5044281310_12ca99fde01902eidu.html)复取 | 正文 07-26 20:55；小节“当大模型具备记忆能力”写“在25日的媒体沟通会上”，紧接 CTO 展示 **Yan 2.0 Preview** 在再次进入对话时利用先前信息。该场发生于 07-25；第一次报道何时向公众可见并未据此改成 07-25。下一段把相同的自主理解能力与 WAIC 展台相连，再另述灵巧手游戏。 |
| [RockAI 07-27 公司回顾](https://www.rockai.net/info/dynamic/rockai-waic-2025-native-memory-offline-ai) | 页眉 07-27；开头两段是 07-26 开幕与首日展台、07-27 揭秘会和签约；§一.1 将离线展台的自定义动作演示归于同一 Yan 2.0 Preview 记忆模块。它确认离线演示，不提供独立试验。 |
| [后续英文技术回顾](https://www.rockai.net/en/info/activity/offline-memory-evolution-large-models)，§1 与 `Native Memory Module` 图后段 | 页眉 `2025年08月20日`，稿内署 `Shanghai, August 11, 2025-RockAI`。§1 回述同款 Preview 在 WAIC 记住招呼动作和偏好的演示，图后描述 `memory update and memory retrieval`，即门控写入与稀疏读取。正文是团队的事后解释，不是单独公开的 07-26 方法或受控实验。[中文版](https://www.rockai.net/info/activity/offline-memory-evolution-large-models)为媒体栏目呈现，页签日期不同，不把它与英文后发稿混为同一发布事件。 |
| [07-26 机器之心报道的厂商转载](https://www.rockai.net/info/activity/world-first-native-memory-non-transformer-ai-model)及[2024 年 Yan 1.0 公开回复](https://static.cninfo.com.cn/finalpage/2024-03-15/1219310657.PDF) | 前者“Yan 2.0 Preview”小节有可微记忆示意、生成/理解比较图、聊天窗口重开描述；旧披露图 2 已含记忆算子与特征关联，不能把原有非注意力状态路线计作 07-26 新增。旧证据不证明历代记忆算子相同，亦不抹掉 Preview 可能存在的新实现。 |

**改判：** 题材从跨次对话中的信息延后使用变成了机器狗动作/偏好、离线手部操控；这在应用和输入输出上不同，不是相同任务逐字复现。支持的仍是同一 Preview 的本地演示和可写内存主张，没有发布一个新机制，也没有排除连续进程、外部状态、控制器缓存等解释的独立验证对象。相对旧版无可核参数/更新语义差额；相对 07-25 同核心演示不增加可采用的质量、跨重启或成本结论。因**本日事件没有独立贡献增量**而具名重复排除，而非因原件难开、评级降低或 Books 已覆盖。当前不改 Books；`MODEL-LONG-CONTEXT` [Ch22](../../../../../books/part-02-model/22-long-context.md#将写入变成学习过程test-time-memory-的目标与生命周期)已有可写模型内状态，`AGENT-MEMORY` [Ch77](../../../../../books/part-07-agent/77-memory.md)拥有外部耐久状态。若取得 **07-26 新发布的**、能区分 write-on/off 或隔离干净进程重启/控制器状态的规程和结果，才重开该日；事后实验按其真实公开日处理。

**访问复现提示：** 公司回顾、访谈和英文技术回顾读自网页检索工具返回的发布方页面正文；终端重验 `TLS connect error`，部分网页直开也报 502。上表给出正文定位和能单独打开的澎湃稿副本，没有把网页抓取可见说成终端 200，也没有把副本当另一份独立实验。

## 独立复核接手

在日报单独签 §6。复核者检查两份 arXiv 真正栏头、ACL 邮件时间与已见批次的界、不超过主题范围；复核唯一候选的公开事件和标准审阅，及 Qwen 许可、Yan 展台重复排除、ACL 防护信号和 CTIM-Rover 负向结果是否被误排。按官方日级来源、WAIC 表外、评测基准三个层次抽检排除，对每个层次写样本、覆盖与未读范围。当前无 Books 修改可验。作者不代理签署。
