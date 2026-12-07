# Daily Research — 2024-04-28

**规范：** V3
**窗口：** 2024-04-27 ～ 2024-04-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:41:08+08:00

## 1. 结论

本窗没有足以进入候选表的新增证据，也没有 Books 修改。Qwen1.5-110B-Chat 的 AWQ 精确产物可以核验，但作者仓上传记录与首次可见的公开信号横跨北京日界，不能按上传日把它当成本窗发行。

确认入窗的候选 0，Books 整合 0。周六没有常规 arXiv 公告不等于机构无发布：Vidu 等发布按原件审查后未纳入；未复原的历史档案和待核公开日期分别见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 04-24～04-29 相邻带时区条目，模型/训练/系统定点核 [Research](https://openai.com/research/) | 已检查 | 窗内没有具名命中；04-29 [Financial Times](https://openai.com/index/content-partnership-with-financial-times/) 不移入 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Alignment News](https://www.anthropic.com/news?subjects=alignment) 查 04-27 Claude、解释性/可靠性；核 [Circuits Updates](https://www.anthropic.com/research/circuits-updates-april-2024) 原日期字段 | 受阻 | Circuits 标注和发布时间元数据都落 BJT 04-26；仍缺 04-27 历史入口切片 |
| SRC-GOOGLE-AI | [Google Research April archive](https://research.google/blog/2024/04/) 月段，及 [DeepMind Publications p5](https://deepmind.google/research/publications/page/5/) 04-25 Gated SAE 到 05-06 ExeDec 的相邻段，定点补语言模型/推理机制 | 已检查 | 已核的官方段未见 04-27 相关独立发布 |
| SRC-META-AI | [历史 Blog](https://ai.meta.com/blog/?page=8) 与 [FAIR](https://ai.meta.com/research/) 查同日/模型研发，并回核 [Llama 3 发布](https://ai.meta.com/blog/meta-llama-3/) 与 [Hackathon 回顾](https://ai.meta.com/blog/llama-3-hackathon-recap-cerebral-valley/) | 已检查 | Llama 3 首发 04-18，回顾 05-20；没有可证本窗同类增量 |
| SRC-QWEN | [Qwen 历史博客附近页](https://qwenlm.github.io/blog/page/7/) 与 [110B 家族原公布](https://qwenlm.github.io/blog/qwen1.5-110b/)；官方 Hugging Face 110B 同系五仓止于精确前缀，并核 [AWQ payload](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-AWQ/commit/80d079d18270c7419216b4e42457bff4bcb76dc4) | 受阻 | AWQ 当日分片上传可核，首公开日期无法收窄到本窗；不重算家族首发或仅凭提交倒填新发 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[VL](https://github.com/deepseek-ai/DeepSeek-VL#2-release)、[V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news) 和 [API 更新](https://api-docs.deepseek.com/updates/) 按 04-27/训练/模型版本点查 | 受阻 | VL/V2 的邻月发布只夹定已有版本，不能代替 04-27 官网归档 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 可见早期档与 [MoonshotAI 仓](https://github.com/MoonshotAI) 按 04-27/长上下文和 Agent 定点 | 受阻 | 可见列表没有可复查的 04-27 目录或作者正文 |
| SRC-TENCENT-HUNYUAN | 按授权维持暂停，不扫备用入口 | 受阻 | 本窗不恢复该来源，不作覆盖断言 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[GLM-4 项目](https://github.com/zai-org/GLM-4#project-updates)、[Release notes](https://docs.z.ai/release-notes/new-released) 及具名会议发布身份检查 | 受阻 | 现存索引没恢复 04-27 研究档，不由论坛参与者名单倒推当日发布 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)、[Research / Blog](https://seed.bytedance.com/en/research) 分别查 offset 0/20/40；49 实得（47/52 论文、2/31 博客）按 BJT 过滤 | 受阻 | 实得列表未命中并不意味着声明集合零命中，终页提前停止 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 及 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 由 04-27 文心模型训练、部署再到具名论坛线索 | 受阻 | 现行页只有新近内容，不是 04-27 的发布索引 |
| SRC-XIAOMI-MIMO | [官方 MiMo 初代仓](https://github.com/XiaomiMiMo/MiMo) 和 [首版技术稿](https://arxiv.org/abs/2505.07608v1) | 不适用 | 家族至 2025 才公开 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog) 技术博客、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)，点查 [abab6.5 原公布](https://www.minimax.io/news/abab65-series) | 受阻 | 已确认 04-17 点状档，未恢复 04-27 目录 |
| SRC-ARXIV | [公告时表](https://info.arxiv.org/help/availability.html) 联合 [Fri 04-26 页](https://web.archive.org/web/20240426024426id_/https://arxiv.org/list/cs/new) 及 [Mon 04-29 页](https://web.archive.org/web/20240429020235id_/https://arxiv.org/list/cs/new) 原板标题和分组尾 | 已检查 | 04-27 BJT 没有常规公开公告；两侧板只夹界并定点去重，不重扫相邻日 |
| 表外：[清华开发团队 / 生数科技](https://ml.cs.tsinghua.edu.cn/~jun/index.shtml) | 核 Vidu [原活动日期](https://english.www.gov.cn/information/202404/27/content_WS662cfb3fc6d0868f4e8e6822.html)、U-ViT 原稿和后续精确 v1 的归属边界 | 已检查 | 公开演示不是实验；首发原文未给能够重新选择视频系统机制的对照 |
| 表外：[智源/TeleAI 具名发布](https://www.baai.ac.cn/zh-cn/news?formCategoryid=86&page=11&year=2024) | [论坛记录](https://fgw.beijing.gov.cn/gzdt/fgzs/mtbdx/bzwlxw/202404/t20240429_3647256.htm) 与 Tele-FLM 原板、作者权重仓交叉，不扫论坛全部论文 | 已检查 | 04-27 现场正式发布不是其技术报告或权重首公开 |
| 表外：[BIGAI](https://www.bigai.ai/) | 核 TongSIM/TongTest/通通的原活动资料和早期方法身份，[完整停止理由](../_sources/daily-20240428/DISCOVERY.md) | 已检查 | 定性展示不能证明可迁移的仿真评估协议 |
| 表外：[北京人形机器人创新中心](https://www.x-humanoid.com/news-view-4.html) | 只核天工当日原件，核其开放接口和运动学习说明的实际披露范围 | 已检查 | 展示没有可比较的具身控制机制与验收条件 |

没有需要展开的按需触发；没做每周扫描、没有 arXiv Catchup，暂停来源保持暂停。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无已核准的本窗候选。

## 4. 证据与知识整合

无本窗可采用证据，无 Books 修改。日期受阻材料的静态证据保留在来源记录，不作本窗正面依据。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

| 限制 | 恢复条件与定点范围 |
| --- | --- |
| Anthropic | 取得 04-27 的 Research/Alignment 历史目录快照，或作者同日机制原文，只重查解释性、Claude 与可靠性；现有 Circuits 已确为窗外。 |
| DeepSeek | 取得 04-27 官网/更新日志的原始历史切片或有日期的官方模型、推理正文，只回查当天两个主题。 |
| Moonshot/Kimi | 获得原平台 Blog 当日条目或官方原版长上下文、Agent 文档后，核明确首次公开和家族去重。 |
| Z.ai | 恢复 Research 目标日目录及具名原文，或版本化 GLM 发布页能确证 04-27；只补当日模型/训练/Agent。 |
| Seed | 补全缺失的论文 5 条与博客 29 条历史分页记录，或得到可定位的具名同日技术原文，再按 UTC+08 严格筛日，不把声明总数当实得数。 |
| ERNIE | 恢复该日原始历史目录或具名文心训练、模型、部署版本正文；当前新刊不作为否定。 |
| MiniMax | 取得 04-27 英文/中文或 Agent 历史目录、当日具名技术版本，再查同日，不重复 abab6.5。 |
| 腾讯混元 | 本批明确暂停；仅在恢复授权且取得 04-27 历史研究页“全部”列表或带同日日期的作者原件时重开。 |
| Qwen AWQ 公开日期 | [16 分片 payload](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-AWQ/commit/80d079d18270c7419216b4e42457bff4bcb76dc4) 于 04-27 上传，[当天夜间之后的公开讨论](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-AWQ/discussions/1)已是北京 04-28，不能判定哪天首次可公开读取。若取得 04-27 北京日期下的作者发布／公开快照，Hub 历史可见性事件，或同期确曾公开读取且绑定该精确 16 分片版本的记录，只重开此产物归属；不从另一账号的独立 AWQ 转换或空仓日期推断。 |

窗外及分层关闭项见[发现记录](../_sources/daily-20240428/DISCOVERY.md)。Vidu 后来的技术稿不回填；若取得能定位为 04-27 且具体披露新机制或匹配对照的原始演讲材料，只定点重开 Vidu，不能由功能声称代证。

## 6. 复核

复核者：`root`、`apr22_v3`（均未撰写本日报原稿；后者定点复核 AWQ 日期证据）。

结论：通过

核对官方 arXiv 排程和两侧历史公告，只认证不存在该日常规批次；分层复核同日亮相的 Vidu、Tele-FLM、通通和天工以及其早期原件差异。Qwen 两份精确配置、权重索引、官方仓的空仓与权重提交、原始讨论和日期边界已定点核验；Ch49 已有相同位宽不可替换的接口判断。复核将新发现尚未验收的 AWQ 从候选隔离到 §5，不移动既有候选或归入相邻日报。无剩余普通待办；V3、链接和空白检查通过。
