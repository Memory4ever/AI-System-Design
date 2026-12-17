# Daily Research — 2026-12-12

**规范：** V3
**窗口：** 2026-12-11 ～ 2026-12-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-12T09:29:00+08:00

## 1. 结论

有三条能改变日后验收的问题：**缓存命中不是服务就绪**（策略钩子、物理回收、首 token 排队/执行成本须分别测）；**可读结果不代表状态正确或证据可用**（视频编码捷径、视觉读出与帧预算）；**观察到轨迹改善不等于干预有效**（从同一可重放前缀分叉，还须分提议、准入和测试人口）。

本窗列出 146 个唯一材料家族（含 17 项仅有实质修订或扩版增量的既有家族）；证据分为 69 个深入和 77 个标准审阅，均指作者证据范围，未复现实验。原始列表行有交叉分类和修订重复，不将其相加为论文数或初筛阅读数。5 项已实际写入 Ch23、25、45、56、81，分别补状态、视觉与可重放验证的具体判断；其余为具有局部参考价值的原始证据、发行事实和重要修订，不借此扩大书稿结论。候选、保留项和 Books 写入的独立复核见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)的 GPT、Visual、Audio 近端卡，[Research Index](https://openai.com/research/index/) 从 12-11 Astra 与系统卡到 12-10 CryoAnalysisBench；[Deployment Safety](https://deploymentsafety.openai.com/)从 12-11 Astra 卡到 12-02 Dots，[news RSS](https://openai.com/news/rss.xml)读前 18 到 12-03；[API Changelog](https://developers.openai.com/api/docs/changelog)查 12-11 条目；[Codex Release Atom](https://github.com/openai/codex/releases.atom)首组跨到上一窗 0.177.0-alpha.7，以具名发行页 HTML `relative-time[datetime]` 和 npm 分发区分。 | 已检查 | RSS 唯一落窗的是 Mozilla 客户案例；Astra 发行 12-11 19:00Z 属 12-12 北京，系统卡见下文。Codex 稳定、预发行与后补丁区别见下。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)上沿 12-10 两项到 12-09 多 Agent 治理；[News](https://www.anthropic.com/news)从 12-10 Risk Report 向下到 12-05；[Apps Changelog](https://claude.com/changelog)由 12-11 状态口径/退役至 12-10 受邀分享，配合 [Apps RSS](https://claude.com/changelog/rss.xml)前九条至 12-10T16:08Z，逐个核可能属于本窗的具名说明；[Platform Feed](https://platform.claude.com/docs/en/release-notes/feed.xml)止于 12-10 `00:00Z` 两条和 12-09；[Claude Code 发布](https://api.github.com/repos/anthropics/claude-code/releases?per_page=30)在 v2.1.346 与 v2.1.341 间夹住 v2.1.345。 | 已检查 | Apps Feed 重曝旧项且未显示全部新公告；使用原事件页面，不采 RSS 空值或新闻页顶端的当前日期作证据。 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/) December 列表至 Nano Banana 3 及 Live；[DeepMind RSS](https://deepmind.google/blog/rss.xml)从 12-11T14:59:34Z 到 12-10T13:59:25Z、12-08；[Google Blog RSS](https://blog.google/rss/)近页从 12-11T17:00Z 过 12-10T17:00Z；[Google Research Blog](https://research.google/blog/2026/)从 12-11 eye screening 至 12-08 flood、12-04 commitment tuning；[DeepMind Publications](https://deepmind.google/research/publications/)选编从 11-29（video in-context learning）向下、[Google Research Publications](https://research.google/pubs/)近页是年度/出版记录，另查 [Gemini API](https://aistudio.google.com/docs/changelog#12-11-2026)日级变更至 12-08。 | 受阻 | 有界公告已检查，论文日级目录受阻。Google 主站 RSS 返回片段不证明覆盖所有产品稿。至少检查 Transcribe、缓存更新、SynthID、Chrome Skills 和下文消费端排除；CANOS-PST/Switch 原文只用于判断范围。取得带目标日的论文编年或具名作者原稿才重开论文切片。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)与 [AI Blog](https://ai.meta.com/blog/)的可见研究；[Meta Research](https://research.meta.ai/)第 1 批 9 个可见故事，PSIVal 12-11 → Ember 1.1 12-08 → Ember 11-09，未把首页主推顺序当时间顺序；[Publications](https://ai.meta.com/research/publications/)仍只有不可用提示。 | 受阻 | PSIVal 具名有效；FAIR 论文编年受阻。只在能核目标日的 FAIR 列表或具名作者原稿可读时重开，不用 PSIVal 单篇填补全 FAIR 覆盖。 |
| SRC-QWEN | [入口](https://qwenlm.github.io/)转 [Research](https://qwen.ai/research)，页面壳与同域快照均未取得可读列表，[实际目录查询](https://qwen.ai/api/v2/article/retrieval?key=research.research-list)回 `success:true,data.articles:[]`；[QwenCloud Model Releases](https://docs.qwencloud.com/changelog/models)上沿 12-09；[Code 发布 API](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=30)近端由当窗 0.29.9 / Desktop / SDK 跨到 0.29.8 与 0.29.7 nightly。 | 受阻 | 模型研究目录受阻，Code 入选发行同一家族。空响应不作零命中；真实目标日动态索引或具名作者稿到达才重开。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)按官方指针核现有 V4.1-Flash-1017/Harness；[Research & News](https://deepseek.com/en/news/)上沿 09-10，继续至 04-24；[API Changelog](https://api-docs.deepseek.com/updates/)11-13 → 10-17；[Harness Releases](https://github.com/deepseek-ai/deepseek-harness/releases)锁定 v0.3.0-alpha.1 12-11T13:42:33Z → v0.2.3-alpha.4 12-05T14:16:33Z。 | 已检查 | 已检查，恢复到当窗具名 Harness 预发行，不把第三方托管旧模型计为 DeepSeek 新技术。Harness API 限额 403 后用原发行页的 HTML 时间恢复。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)2025-11-07 → 11-06，[研究博客](https://www.kimi.com/en/blog/) 2026-10-24 → 07-16；[官方组织](https://github.com/MoonshotAI)到 [Kimi Code Releases API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=30)，检查首批 30 条按 `published_at`（不能遇第一条旧 tag 就停止），并核 [kimi-cli](https://api.github.com/repos/MoonshotAI/kimi-cli/releases?per_page=30)上沿 1.52.0 09-22。 | 已检查 | 两条当窗 canary；首批上一日止点包含 b90ad00 12-10T13:28:05Z，正式 2.10.0 / 1.7.0 也在上一日。 |
| SRC-TENCENT-HUNYUAN | 依 [现存暂停记录](../_sources/daily-20261204/DISCOVERY.md)不访问官方目录、组织、第三方或其他替代入口。 | 受阻 | 受阻，不记零；解除暂停后才定点恢复当日 Research「全部」和必要原件。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 11-22 GLM-5.4 → 08-26 Flash；[模型发布](https://docs.z.ai/release-notes/new-released)上沿 08-26；[官方组织](https://github.com/zai-org)具名 [ZCode发行 API](https://api.github.com/repos/zai-org/ZCode/releases?per_page=7)上沿 v4.0.0（11-23）→ 09-24。 | 已检查 | 未见当窗具名技术发布，不把未定年的 ASR 条或旧模型扩展应用计入。 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research)及 [论文](https://seed.bytedance.com/en/public_papers)第 1 页配合 [官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true)，2026 年倒序从 cursor 0，`article_type=1/2,x-tt-locale=US/CN`。上沿 US 论文 `1794585600000`（北京 11-14，19/139），US 博客 `1795968000000`（11-30，15/22），CN 博客同时间（13/28）；下一个 cursor 20 无需为可读组拉取。[VeOmni](https://api.github.com/repos/ByteDance-Seed/VeOmni/releases?per_page=30)上沿 v0.1.15 12-09T04:07:06Z。 | 受阻 | CN 论文 API 返回总 139、`has_more=true,next_page_token=20` 但未返回有效首行，受阻；不用 US 覆盖代替。等中文目录目标日编年或具名日级作者原稿。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)最新 11-11 Flash Preview → 11-09 Evolve → 11-05 Flash Base；[ERNIE GitHub Releases API](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=30)只有 2025-06-30 ERNIE 4.5。 | 已检查 | 无当窗具名新技术发行。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) Paper 最新 06-29 MOPD，Blog 止于近期 MiMo-V2.6、工具重复和 MiMo Code，日期窄查；[官方组织](https://github.com/XiaomiMiMo)与 [MiMo-Code](https://api.github.com/repos/XiaomiMiMo/MiMo-Code/releases?per_page=30)上沿 v0.1.18 11-27 → 11-13。 | 受阻 | 有界发行已检查，研究日级编年受阻；需要可读目标日研究索引或确切日期的具名作者稿，旧已公开文章不迁日。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)近端由 MFlashKV 12-07 → Finance Last Exam 12-05 → M4 / Forge 12-04；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)11-05 → 10-29，[MiniMax Code](https://api.github.com/repos/MiniMax-AI/minimax-code/releases?per_page=30) 0.8.5 12-07T17:36Z → 10-31、[OpenAgentCore](https://api.github.com/repos/MiniMax-AI/OpenAgentCore/releases?per_page=30) 0.0.14 11-07，[CLI Releases](https://github.com/MiniMax-AI/cli/releases) v1.0.31 12-04T09:07:02Z → v1.0.29 11-10。 | 已检查 | 已检查有界公告；不以 github 仓库 activity 或 MFlashKV 再分发作为当窗新事件。 |
| SRC-ARXIV | [模型分类](../_sources/daily-20261212/ARXIV_MODELS.md) CL 64/37/54、LG 116/119/128、AI 89/171/143、CV 186/22/100、RO 83/11/56；[系统分类](../_sources/daily-20261212/ARXIV_SYSTEMS.md) DC 37/9/13、AR 9/7/3、PL 3/2/2、OS 2/3/2、PF 2/1/7、IR 8/10/12、MA 3/13/8。按官方 12-11 期次 New/Cross/Replacement，完整列表做限定主题检索、题摘语义准入与编号去重，不逐条深读宽列表。 | 已检查 | 仅注册主题；存在确版身份或增量未定项，见 §5。 |
| SRC-LLAMA-CPP | [官方 Releases](https://github.com/ggml-org/llama.cpp/releases)按三类具名触发查 b13146、b13159、b13170、b13171；由包时间与合入、部署时间分别判断。 | 已检查 | 未做安装、验证设备矩阵或复现安全问题，不把旧 PR 当今日首公开。 |
| SRC-OPENREVIEW | [OpenReview](https://openreview.net/)定点核 BiAlign 和 ProvDOM 的首公开/确版。前者用公开 note 和作者链接；后者用官方题名 API 的公开记录核其早期同核心。 | 受阻 | ProvDOM 旧稿 PDF 两个官方入口不可读；只影响其是否有本窗增量，不移日。 |
| 表外：[AgentOptimizer](https://github.com/AgentOptimizer/agentopt/releases) | 由同族论文触发，核 v0.2.0 tag 发行时间、当前文档与 10 月作者初版。 | 已检查 | 仅该次具名 package 更新；不扫其他项目。 |

本次不读每周组，不将未触发的协议、会议或发行列为“零命中”。新闻、非实质版面变动、AI for Science 与不能改变大模型系统判断的专域任务不入选；具体归并与排除保留在上述三份证据单中。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Codex CLI 0.177.0 / 0.177.1](https://github.com/openai/codex/releases/tag/rust-v0.177.1) | 2026-12-11 | 稳定与预发行必须按确切差值分看，不能把旧 alpha 或下窗口补丁算成新增；2+2+2=6 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch84） |
| [Claude Code v2.1.345](https://github.com/anthropics/claude-code/releases/tag/v2.1.345) | 2026-12-11 | 组织可收窄可配置的执行权限例外，工作流恢复不意味着已完成代理都不会再跑；2+2+2=6 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch72） |
| [Claude 状态页面：请求口径](https://claude.com/changelog/status-page-uptime-from-requests) | 2026-12-11 | 从按事故计算转成按请求计算；失败分母变了不能把新旧数接成同一序列；2+2+2=6 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch67） |
| [Claude Cowork Dispatch 退役](https://claude.com/changelog/dispatch-is-now-retired) | 2026-12-11 | 原桌面定时任务停止，不能按‘旧配置仍存在’推定云端继续运行；2+2+2=6 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch81） |
| [Claude Artifact 受邀账号](https://claude.com/changelog/accept-artifact-invites-existing-account) | 2026-12-11 | 收邀请的邮箱不同于当前登录账号时可接受邀请，但登录不代替组织域授权；2+1+2=5 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch72） |
| [Gemini Transcribe 1 / Live 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) | 2026-12-11 | 流式交付的 interim/final 接口与长录音批处理属于不同请求合同；2+2+2=6 | 标准完成 | 仅报告：公开接口、兼容或度量边界（Ch23） |
| [Gemini 4：prompt cache 计费变更](https://aistudio.google.com/docs/changelog#12-11-2026) | 2026-12-11 | 缓存写入与复用分账，短时间内没有实际命中时不能从读价反推成本；2+2+2=6 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch70） |
| [SynthID Detector / Verify AI](https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector/) | 2026-12-11 | 内容凭据和水印是不同观察；消费端模态与 Cloud API 接入范围也不同；2+2+2=6 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch72） |
| [Chrome Skills：导入与自动匹配](https://blog.google/products-and-platforms/products/chrome/gemini-chrome-skills-update/) | 2026-12-11 | 导入与自动匹配并不等于授予执行权限；2+2+2=6 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch78） |
| [Meta PSIVal v0.2.5](https://research.meta.ai/blog/psival) | 2026-12-11 | 世界会在推理和预算耗尽后继续演进；成功率须区分随机运行与场景；2+3+2=7 | 深入完成 | 仅报告：厂商模拟证据（Ch66） |
| [Qwen Code v0.29.9](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.9) | 2026-12-11 | 会话排序不应复用 mutation 时间；读取提示和会话权威状态分开；2+2+2=6 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch84） |
| [DeepSeek Harness v0.3.0-alpha.1](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.3.0-alpha.1) | 2026-12-11 | 插件创建和恢复走公共 registry，局部结果不冒充完整覆盖；2+2+2=6 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch84） |
| [Kimi Code Desktop canary 1.7.1](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.1-canary.20261211032504-482a458) | 2026-12-11 | 预算估计可从最近有效 usage 锚点往后估，不把整段会话重估都当实测；2+1+2=5 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch75） |
| [Latent Transform Attention](https://arxiv.org/html/2612.15909v1) | 2026-12-11 | 把视角相对变换用于实际读取而不只加逐对组合正则；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch25） |
| [Privileged Latent Reasoning](https://arxiv.org/html/2612.15943v1) | 2026-12-11 | 训练时把可验证多步计划监督到各段 latent，行动必须走该接口而非绕读答案；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch79） |
| [Latent Attention Models](https://arxiv.org/html/2612.15965v1) | 2026-12-11 | 不把整帧差异压成一个动作，而从跨帧对应保留密集几何 token，并分开外观路径；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch23） |
| [RRSD for Autoregressive Image Generation](https://arxiv.org/html/2612.16102v1) | 2026-12-11 | 拒绝 draft 后从目标重采相似视觉代码再继续本轮验证，代价是余段条件已不同；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch24） |
| [AudioMixdown](https://arxiv.org/html/2612.16135v1) | 2026-12-11 | 互相冲突的声域奖励先由各自专家学习，再在同一 student 的采样轨迹上按域对齐；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch29） |
| [Glial-MoE](https://arxiv.org/html/2612.16137v1) | 2026-12-11 | 专家维护的表面收益依赖未来控制者与 CPU 预算；3+2+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch21） |
| [Seeing but Not Speaking](https://arxiv.org/html/2612.16174v1) | 2026-12-11 | 相同帧数不是相同视觉 token 预算，且输出失败未必是模型未看到证据；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 · 长视频的按需读取与跨区域比较](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#长视频的按需读取与跨区域比较) |
| [RoCA](https://arxiv.org/html/2612.16296v1) | 2026-12-11 | 视觉证据不清有可恢复和不可恢复两类，不能把所有视觉扰动均视为需要更强对比；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch23） |
| [Frame Attention](https://arxiv.org/html/2612.16349v1) | 2026-12-11 | 视频每帧分结构化稀疏布局和未算块聚合，避免把加速等同丢掉全局背景；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch24） |
| [HeCo](https://arxiv.org/html/2612.16354v1) | 2026-12-11 | 冻结模型输出前把可重新绑定的初态和可跨 episode 学习的转移分开；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch17） |
| [ResiSight](https://arxiv.org/html/2612.16368v1) | 2026-12-11 | 向低视觉预算学生蒸馏时，teacher 全视图不可从裁剪输入恢复的 token 不宜被一律强推；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch23） |
| [Thinking is Talking](https://arxiv.org/html/2612.16395v1) | 2026-12-11 | 共享循环单元提供原生跨深度接口，区别同模块状态传输和任意模型内部向量互通；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch82） |
| [Suppress-Release Decoding](https://arxiv.org/html/2612.16437v1) | 2026-12-11 | 全局过早提交远端 EOS 与块内晚停导致的复读是两类失效；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch20） |
| [FlowRDM](https://arxiv.org/html/2612.16508v1) | 2026-12-11 | 非可微奖励不必逐样本加权也不必只移动均值，可匹配同组表示分布至奖励重加权目标；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch24） |
| [Dissecting In-Context Continual Learning](https://arxiv.org/html/2612.16519v1) | 2026-12-11 | 被动移位的侦测成本与把旧状态丢弃的收益分开，主动对手反馈不与离线重放混为一谈；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch75） |
| [Decision-Aligned Credit Factorization for MoE Agents](https://arxiv.org/html/2612.16587v1) | 2026-12-11 | 专家选择和选定后产生动作的收益归因不同；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch33） |
| [CS-LoRA](https://arxiv.org/html/2612.16596v1) | 2026-12-11 | 输入通道共享聚合、输出通道稀疏选择针对的是固定 adapter 参数预算下不同瓶颈；2+1+2=5 | 标准完成 | 仅报告：局部设计或测量反例（Ch30） |
| [CARE-OPD](https://arxiv.org/html/2612.16783v1) | 2026-12-11 | 多老师对同一流轨迹的目标可用带符号外推；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch29） |
| [Optimizer State as Implicit Protection](https://arxiv.org/html/2612.16785v1) | 2026-12-11 | 过去梯度能量留在累积预条件器，使旧方向更新受限；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch28） |
| [When Gradient Agreement Misleads](https://arxiv.org/html/2612.16824v1) | 2026-12-11 | 局部同模块可复现排名不能直接作为跨模块共享预算的刻度；3+2+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch30） |
| [Candidate-Aware Localized VCD](https://arxiv.org/html/2612.16828v1) | 2026-12-11 | 在充足证据与候选指向不同区域时全分布共同扰动会混淆解释；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch23） |
| [Improved Cross Tokenizer Distillation](https://arxiv.org/html/2612.16905v1) | 2026-12-11 | 词表删减若暴露能触发的不同 merge，简单拆旧 token/合并概率不再保持原空间可追踪；3+2+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch29） |
| [LoopExit](https://arxiv.org/pdf/2612.17080v1) | 2026-12-11 | 循环层用部分全前缀、部分后缀补算保 decode 深度；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch17） |
| [Semantic Gravity Fields](https://arxiv.org/pdf/2612.17084v1) | 2026-12-11 | 固定大小的驻留近似状态与会随数据增长的磁盘回忆是两笔账；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch22） |
| [SoPhy](https://arxiv.org/html/2612.17344v1) | 2026-12-11 | 更丰富的关键帧给 teacher 的插值能力可蒸馏给不见这些帧的 student；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch24） |
| [A List a Model May Read Is Not a Lookup](https://arxiv.org/html/2612.15508v1) | 2026-12-11 | 完整目录消除某些对真工具的误拒，却不能代替由系统执掌的精确成员查询；3+2+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch78） |
| [SafeDecontam](https://arxiv.org/html/2612.15610v1) | 2026-12-11 | 先给误删干净原料设预算；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch27） |
| [SuBitKV](https://arxiv.org/html/2612.15740v1) | 2026-12-11 | 缓存长期历史时始终保基础码，挤掉的是可截断的补偿层而不是全部 token；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch45） |
| [Edge-Expert VLA](https://arxiv.org/html/2612.15996v1) | 2026-12-11 | 增加相机不必等比例推高语言干路 token，可在 action 端复合轻量视觉专家输出；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch26） |
| [Point or Abstain](https://arxiv.org/html/2612.16058v1) | 2026-12-11 | “物体可见”与“要求的部件可定位”明确分三类做匹配对照；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch23） |
| [ExFlow](https://arxiv.org/html/2612.16079v1) | 2026-12-11 | world model 若从臆想视频得不出可执行控制，先对齐接口再验证有限 rollout 提案；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch25） |
| [How Far Next](https://arxiv.org/html/2612.16123v1) | 2026-12-11 | 同一个 action chunk 内不按统一不确定性阈值，可按交互阶段和关键事件提早读回；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch26） |
| [VSAS detection and recovery](https://arxiv.org/html/2612.16143v1) | 2026-12-11 | 在重复动作失败前，结合策略内部视觉状态变化与动作关联的注意力停滞；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch26） |
| [State-Grouped Task Memory](https://arxiv.org/html/2612.16239v1) | 2026-12-11 | 同一份可复查候选事实在 checkpoint 后分组，能改变重复调用，不只是润色文本；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch77） |
| [Learning Latent Skills for Hierarchical World Models](https://arxiv.org/html/2612.16244v1) | 2026-12-11 | 稀疏 skill 状态及每帧 latent action 属不同决策时钟；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch25） |
| [GeoAlign-WAM](https://arxiv.org/html/2612.16256v1) | 2026-12-11 | 用未来几何监督动作但不允许资源路径在执行时读取真实未来；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch26） |
| [SAVER](https://arxiv.org/html/2612.16278v1) | 2026-12-11 | 只用成功轨迹也能建立“联合状态偏离”和“哪类因素不一致”的恢复门；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch26） |
| [Screenshot or Text Memory for GUI Agents?](https://arxiv.org/html/2612.16433v1) | 2026-12-11 | 先检索放回同源屏幕，下一步才可说收益来自像素；3+2+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch77） |
| [FocalRoute](https://arxiv.org/html/2612.16444v1) | 2026-12-11 | 在同 token/动作步数预算内，把视角中应保的动作相关区域与其余信息的聚合分开；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch26） |
| [PhAIL](https://arxiv.org/html/2612.16633v1) | 2026-12-11 | 让跨日期/场景的不完整机器人试验仍可比，依赖共享批次和锚策略，而不是稀疏胜率拼接；3+2+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch26） |
| [When Good Plans Rank Low](https://arxiv.org/html/2612.16738v1) | 2026-12-11 | 已存在可行候选仍会被选错，不能先归因模型不懂物理或继续加搜索预算；3+2+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch25） |
| [When the Gain Is in the Ruler](https://arxiv.org/html/2612.16742v1) | 2026-12-11 | 训练同一批结果可以因评分尺改变而被判成有/无增益；3+2+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch66） |
| [CAMEO](https://arxiv.org/html/2612.16786v1) | 2026-12-11 | 安全评估的仪器有效和被测上线风险是不同命题；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch66） |
| [EvidenceQuest](https://arxiv.org/html/2612.16826v1) | 2026-12-11 | 可重放 browsing 环境、tool dependence 与评分器是否正确三件事要各自验证；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch66） |
| [What Makes a Good Rubric Reward?](https://arxiv.org/html/2612.16829v1) | 2026-12-11 | 达标的单元测试只应打开质量监督入口，轨迹与最终产物未必需要相同粒度 rubric；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch33） |
| [Benchmarking Data Agent Learning](https://arxiv.org/html/2612.16865v1) | 2026-12-11 | 一次答对和可转移的过往程序/状态知识应分开验证；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch77） |
| [What to Follow in In-Context Imitation Learning](https://arxiv.org/html/2612.16879v1) | 2026-12-11 | 示范物体与位置总同时变对时，成功并没证明学会跟随哪一个；3+2+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch26） |
| [MIRACLE](https://arxiv.org/html/2612.16936v1) | 2026-12-11 | 无动作示范的迁移要分“初态偏移”与“控制接口换具身”；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch26） |
| [Future Marginalization in Latent WAMs](https://arxiv.org/html/2612.16972v1) | 2026-12-11 | 多个未来不是都重算一条完整动作链；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch25） |
| [PersistentMem](https://arxiv.org/html/2612.16990v1) | 2026-12-11 | 共享稀疏空间索引并不需要强行把所有新估计融合成一份有偏世界状态；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch25） |
| [DoS-VLA](https://arxiv.org/html/2612.17024v1) | 2026-12-11 | 启发自安全 teacher 的动作分布和部署是否仍需 runtime filter 要分账；2+2+2=6 | 深入完成 | 仅报告：局部设计或测量反例（Ch26） |
| [Diagnose Before You Distill](https://arxiv.org/html/2612.17052v1) | 2026-12-11 | 少步 WAM 失败可来自后级 conditioning 尚未适配，而不是必须重做完整蒸馏；3+2+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch26） |
| [Real-Time VLAs with World Model Foresight](https://arxiv.org/html/2612.17132v1) | 2026-12-11 | 让预测时域对齐策略动作真正会执行的时刻；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch26） |
| [DONK](https://arxiv.org/html/2612.17162v1) | 2026-12-11 | 将可编辑世界实体当生成模态与多机位帧一同去噪，编辑在缓存写回前明确提交；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch25） |
| [ASSAY](https://arxiv.org/html/2612.17171v1) | 2026-12-11 | 轨迹转好不说明补丁在因果转折点生效，另需从同一执行状态做有/无干预分叉；3+2+2=7 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81 · 分支共享及 Harness 验收](../../../../books/part-07-agent/81-workflow.md#搜索分支需要共享环境约束而不是共享所有思考) |
| [End-of-Turn Cross-Corpus Validation](https://arxiv.org/html/2612.17185v1) | 2026-12-11 | 判断何时开口的延迟应在相同抢话预算下比较，数据标注/信道不能当已控；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch23） |
| [Arrow of Time and Compression Artifacts](https://arxiv.org/html/2612.17284v1) | 2026-12-11 | 时序物理测试可能被编码器留下的时间方向线索破坏；3+2+3=8 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 · 状态推进的评价边界](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从视频构造可执行-belief-planning-基准需要显式-transition) |
| [Lemon v2](https://arxiv.org/html/2602.07092v2) | 2026-12-11 | 扩展多实例协调与证据共识，但保留单实例基线，不重计同义主链；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch82） |
| [Benchmark Contamination v2](https://arxiv.org/html/2603.16197v2) | 2026-12-11 | 同 benchmark 的不同污染测量会互相冲突，不能用网页可见度代替行为证据；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch66） |
| [Temperature-Controlled Verdict Aggregation v2](https://arxiv.org/html/2604.08595v2) | 2026-12-11 | 撤销温度聚合改善人工相关性的旧论断，严格度与相关性不是同一指标；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch66） |
| [Dual-Path Vision Token Routing v2](https://arxiv.org/html/2606.09131v2) | 2026-12-11 | 新对照区分撤回视觉信息与复用状态，公开预算口径不能跨模型直接拼接；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch23） |
| [WorldSimProbe v2](https://arxiv.org/html/2608.09298v2) | 2026-12-11 | 增加控制校准与下游训练干预，受控模拟与真机迁移仍各自验收；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch25） |
| [Intent Speaks Louder v2](https://arxiv.org/html/2608.09420v2) | 2026-12-11 | 增加闭环样本以区分单轮人设相似与跨轮意图兑现；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch66） |
| [Knowledge Acquisition During Pre-training v3](https://arxiv.org/html/2609.04180v3) | 2026-12-11 | 新版纠正辅助视图 Table 7 总份数和 token 加总；匹配曝光及组合推断的归因仍未定；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch28） |
| [Don't Train It, Write It v2](https://arxiv.org/html/2611.28483v2) | 2026-12-11 | 新实验检查写入模块在递接任务上的边界，固定宿主仍不等可给任意机制赋义；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch17） |
| [Multi-Adapter Serving Evaluation v2](https://arxiv.org/html/2611.35270v2) | 2026-12-11 | 容量字段修正，不混作活跃适配器并发；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch66） |
| [Plausible but Not Valid](https://arxiv.org/html/2612.15548v1) | 2026-12-11 | 相似的轨迹解释不等于对手会在行动后给出有反事实意义的反馈；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch66） |
| [Sink-Scoped Control and Recovery](https://arxiv.org/html/2612.15592v1) | 2026-12-11 | 有权读取或执行的目的地未必是任务真正指定的目的地；3+2+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch72） |
| [Typed Plans, Lightweight Judges](https://arxiv.org/html/2612.17231v1) | 2026-12-11 | 结构化计划可以只把可疑步骤交给重审，但修对错案和改坏好案须分账；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch79） |
| [Intervened Partial Replay](https://arxiv.org/html/2612.17271v1) | 2026-12-11 | 离线定位首次错误与测补救后实际重新执行的剩余路径是不同端点；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch81） |
| [MI-MMSearch](https://arxiv.org/html/2612.17347v1#S3.SS2) | 2026-12-11 | 硬分视觉搜索与文本检索可能阻断回看，须用同题的工具顺序和去除证据对照；2+2+2=6 | 标准完成 | 仅报告：特定数据及工具接口的测量反例（Ch66） |
| [MM-SkillRouter](https://arxiv.org/html/2612.17174v1#S4.SS3) | 2026-12-11 | 在同检索协议内加视觉卡改变部分技能排序，不能从命中推实际工具完成；2+1+2=5 | 标准完成 | 仅报告：合成请求上的检索对照（Ch76） |
| [STextGrad](https://arxiv.org/html/2612.16044v1) | 2026-12-11 | 在批文本反馈中检验优先标记的独立效果；提示长度稳定不是语义正确；2+1+2=5 | 标准完成 | 仅报告：特定模型和数据的 Prompt 优化对照（Ch74） |
| [SparseHBF v1](https://arxiv.org/html/2612.15728v1#S4) | 2026-12-11 | 原生稀疏不意味着 HBF 等价 HBM：program 会阻塞 plane 上的 reads，细粒度 indexer page 可能集中而被最忙 plane 决定时间；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch54） |
| [ServiceDebt v1](https://arxiv.org/html/2612.15521v1#S3) | 2026-12-11 | 前缀与 token 负荷相同并不意味着首 token 等待相同，活跃请求的形状值得单独估计；2+2+3=7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 · Prefix 放置必须联合计算、传输与驻留](../../../../books/part-05-inference-system/56-inference-scheduling.md#prefix-放置必须联合计算传输与驻留) |
| [KVCC v1](https://arxiv.org/html/2612.16243v1#S3) | 2026-12-11 | 跨阶段的 KV 策略不等于一个快的 attention kernel；实现需要保读写与回收顺序；2+3+3=8 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 · 把近似收益收束为可验证的状态合同](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#把近似收益收束为可验证的状态合同) |
| [Dynamo E/PD v1](https://arxiv.org/html/2612.15515v1#S5) | 2026-12-11 | 图像编码可单独使用 XPU，前提是把视觉 embedding 的传输与设备收益联合测量；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch55） |
| [Capacity-Law v1](https://arxiv.org/html/2612.15529v1) | 2026-12-11 | 窗口准入取各层在多 token 上的 expert 并集并要求每层都装得下，不能以平均活跃参数量近似；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch54） |
| [HeteroLLM v1](https://arxiv.org/html/2612.15731v1#S7) | 2026-12-11 | 稀疏/检索的四段状态图将 prepare、relevance、retrieve、apply 分开，先用功能/拓扑模型选设备，逐步以已有 kernel profiling 代替预测，运行时实现跨设备收益；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch55） |
| [QuettaSim v1](https://arxiv.org/html/2612.15798v1#S4) | 2026-12-11 | 仅按峰值带宽/算力替换卡会错估异构成本边界；用架构感知 tile/wave、collective 链路和 serving loop 走完整负载；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch70） |
| [Refit v1](https://arxiv.org/html/2612.15982v1#S6) | 2026-12-11 | 对既有异构集群，设备增减和链路升级在同一个预算内可替代/互补；两层调度同时搜索配置及模型部署，不把既有最优映射当升级后的固定模板；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch70） |
| [SwiftReboot v1](https://arxiv.org/html/2612.16000v1#S8) | 2026-12-11 | engine process 退出与资源失效不是同一边界；按配置依赖分别决定 weights/KV pages/graphs 等重挂、修补或重建，资源 owner 跨进程且配 standby；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch51） |
| [APRO-MoE v1](https://arxiv.org/html/2612.16084v1#S4) | 2026-12-11 | gate mass 定精度、次数定放置可分开；常驻低比特 base，SSD 只取 refinement，CPU 融合重构与算子；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch54） |
| [Alcor v1](https://arxiv.org/html/2612.16088v1#S4) | 2026-12-11 | 按最忙 rank 调匀 token 可因多读权重和 tile 反而变慢；本地 CPU 路径减少成对通信；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch21） |
| [Edro v1](https://arxiv.org/html/2612.16178v1#S7) | 2026-12-11 | SM/容量隔离后 HBM bandwidth 仍同域；GPU 上 probe 延迟反馈门控重写过的 background kernels，host 按步选择阈值和算力分区，不能用静态 GPU 利用率代替；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch71） |
| [BraidKV v1](https://arxiv.org/html/2612.16196v1#S3) | 2026-12-11 | 命中高层、时间近都不等关键路径；用历史 tool type 的 suffix 分布推载入与计算 overlap deadline，按并行带宽拆同请求 KV，优先逐出边际 stall 小的块；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch54） |
| [CoRE + APP v1](https://arxiv.org/html/2612.16206v1#S4) | 2026-12-11 | KV 有副本不等可达的连续前缀；CoRE 全局逻辑 block 优先回收重复副本，APP 独立处理被改写的不可用后缀，按交织请求数估 revisit 并切换三模型；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch45） |
| [Unison v1](https://arxiv.org/html/2612.16457v1#S3) | 2026-12-11 | 用 serving 完工与 replica-ready 两条时间线合计 joint-SLO，而非 inference 始终优先或权重传输始终抢带宽；用限在途 RDMA bytes 控制回收粒度；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch55） |
| [DualCol TP v1](https://arxiv.org/html/2612.16928v1#S4) | 2026-12-11 | MoE 两个 projection 均沿 output 分片，保持 contraction 轴完整以提高 GEMM tile 效率，对齐通信与 PDL kernel 链；反例推翻「大 batch 一定 EP」；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch21） |
| [vCheck v1](https://arxiv.org/html/2612.15803v1#S4) | 2026-12-11 | 训练保存哪些状态由训练端决定；异步检查点只负责按同一步完整保存和恢复交付的字节；2+3+3=8 | 深入完成 | 仅报告：局部设计或测量反例（Ch35） |
| [CanonSparse v1](https://arxiv.org/html/2612.16055v1#S4) | 2026-12-11 | 旧稀疏排名只给当前查询剪枝线索；用本步上下界证明不可能入选的条目才可跳过；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch33） |
| [CoRoll v1](https://arxiv.org/html/2612.16393v1#S9) | 2026-12-11 | 每条 rollout 轨迹固定策略身份，不必让整个 rollout engine 在同一版本停住；2+3+3=8 | 深入完成 | 仅报告：局部设计或测量反例（Ch33） |
| [RFold v1](https://arxiv.org/html/2612.16382v1#S5) | 2026-12-11 | 周期拓扑碎片不必只能散放或等原矩形；将作业形状同态折叠、配合更细 OCS 重配保通信模式，再用重配成本和未来碎片排序；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch63） |
| [FuseFlow v1](https://arxiv.org/html/2612.16414v1#S4) | 2026-12-11 | 短矩阵乘或夹有归一处理时，两两融合仍可能露出通信；需要检验跨三段分块；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch37） |
| [PipeTempo v1](https://arxiv.org/html/2612.17260v1#S5) | 2026-12-11 | 并发 microbatch 和每更新 accumulation 不必一致；按 stage delay 给后几层更短累积，保持最老局部梯度只落后一轮并至多两版本；2+3+3=8 | 深入完成 | 仅报告：局部设计或测量反例（Ch38） |
| [Tree-MSA v1（专稿增量）](https://arxiv.org/html/2612.16864v1#S6) | 2026-12-11 | 既有树式训练的专稿仅增加可用于判断分枝相关性、依赖长度与预算的对照；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch33） |
| [Torchguard v1](https://arxiv.org/html/2612.15542v1#S7) | 2026-12-11 | 用运行中规约 verdict 做轻量发现、事件时再打开 trace；host enqueue view 看不到 transport 数据路径，NIC 计数需按 TCP/RDMA 分账；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch67） |
| [Restricted history energy v1](https://arxiv.org/html/2612.16925v1#S3) | 2026-12-11 | 减少 attention FLOPs 不保证节能；须分别测不同缓冲和反传实现的能耗；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch70） |
| [Periodic synchronization v1](https://arxiv.org/html/2612.17020v1#S4) | 2026-12-11 | 减少 collective 次数不保证更快达到同一训练质量，须同时测实际带宽往返和优化收敛；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch36） |
| [AMMO / Fast Kernel v1](https://arxiv.org/html/2612.15505v1#S5) | 2026-12-11 | 用 baseline、真实 ABI/activation envelope、matched whole-system timing 和失效账做 gate；快 kernel 可能已经隐藏在 MoE GEMM 后，或者仅适合某 shape；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch73） |
| [Auto-KForge v1](https://arxiv.org/html/2612.15895v1#S3) | 2026-12-11 | 生成 kernel 要分别管正确性、形状覆盖和同负载比较，弱基线不能证明工程收益；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch49） |
| [Alloy v1](https://arxiv.org/html/2612.16421v1#S5) | 2026-12-11 | vendor header/manual 有语法不保证可执行约束；离线执行验证 primitive contract，再在 agent 无目标机调用生成时供查询；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch49） |
| [OptiLean v1](https://arxiv.org/html/2612.16515v1#S6) | 2026-12-11 | 仿真观测运行时间只能给 worst-case 下界，而有结构的本地算术证明及 core/router contract composition 能在搜索中锁住功能和完成上界；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch49） |
| [StackEvolve v1](https://arxiv.org/html/2612.16914v1#S4) | 2026-12-11 | 把能探索代码的 actor 与不可动的验收核分开，AB/BA interleave 控共享节点漂移、限证据 review、失败整步回滚；2+3+3=8 | 深入完成 | 仅报告：局部设计或测量反例（Ch73） |
| [nano-vLLM Verus v1](https://arxiv.org/html/2612.16993v1) | 2026-12-11 | 组合 shape、精度、路由与分片的验证契约，不把任务平均分当推理实现等价；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch50） |
| [PicoVMs / Picobox v1](https://arxiv.org/html/2612.16603v1#S3) | 2026-12-11 | 将 ephemeral environment 作为可确定重放的状态机，私有可写 RAM 与共享只读镜像分开，外部输入用 event journal，branch 用 CoW、落盘再 checkpoint；2+3+3=8 | 深入完成 | 仅报告：局部设计或测量反例（Ch84） |
| [AgentsOS v1](https://arxiv.org/html/2612.15688v1#S8) | 2026-12-11 | 将 Agent 片段的依赖等待显式化以减少逐步起进程；运行时边界须与程序验证分开；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch84） |
| [FleetRSI v1](https://arxiv.org/html/2612.16214v1#S5) | 2026-12-11 | 优化 agent 的慢决策不需要占住 GPU，较短 testbed lease 要显式保设备拓扑、resident engine/engine epoch，跨主干候选先独立验证再提交；2+3+2=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch84） |
| [Operation-Visible Agent v1](https://arxiv.org/html/2612.15536v1#S4) | 2026-12-11 | 将工具目录搜索/具体 schema/验证/调用显式留给中央 loop，避免 lead-worker 隐掉 schema 决策且不把 8K operations 全展开；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch83） |
| [Cost-accuracy of coordination v1](https://arxiv.org/html/2612.15580v1#S4) | 2026-12-11 | 多次调用的协作应和预算口径对齐的独立采样及投票比较，同总 token 并非同费用；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch82） |
| [SwiftMem v1](https://arxiv.org/html/2612.15525v1#S4) | 2026-12-11 | 检索准入与检索后给多少上下文是两道决策，可用模块消融分别检验；2+1+2=5 | 标准完成 | 仅报告：局部设计或测量反例（Ch77） |
| [Occupancy Curve v1](https://arxiv.org/html/2612.15573v1#S5) | 2026-12-11 | 按样例密度拆开记忆归档质量，密集目录的平均成绩会掩盖冷目录失败；2+1+2=5 | 标准完成 | 仅报告：局部设计或测量反例（Ch66） |
| [Query-aware handoff v1](https://arxiv.org/html/2612.16320v1#S3) | 2026-12-11 | 为当前问题压缩提高当下得分，不代表保住下一问需要的证据；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch75） |
| [Agent4FastVLM v1](https://arxiv.org/html/2612.16326v1#S4) | 2026-12-11 | 视觉减 token 和 FFN 剪枝单项满足质量不等组合满足，若超限用组合反馈成对补回容量，runtime/KV 继续真硬件验证；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch23） |
| [Trans-KV v1](https://arxiv.org/html/2612.16389v1#S5) | 2026-12-11 | 同存储预算下比较 KV 量化需核何处保精度、对当前查询的误差和路由影响；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch45） |
| [OPQSpec v1](https://arxiv.org/html/2612.16478v1#S4) | 2026-12-11 | 低比特 drafter 的收益取决于生成时间和实际接受的步数，不能只看单步变快；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch48） |
| [ASIQ v1](https://arxiv.org/html/2612.16186v1) | 2026-12-11 | uniform int 的离群点压低小权重分辨率，group scale 又破坏模拟累加；FeFET 存离散 scale、RRAM 存低位 mantissa，多阈值读与局部 shift 支持阵列内 per-weight scale；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch54） |
| [HBFetch v1](https://arxiv.org/html/2612.17137v1#S5) | 2026-12-11 | 不把 HBF 读延迟隐藏等同计算访存变快；不可变专家数据从 HBF 短期迁入 HBM，并对 migration writes/前台 reads 做调度，KV 仍在 HBM；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch54） |
| [MemCtrl v1](https://arxiv.org/html/2612.16892v1#S4) | 2026-12-11 | 记忆的不写、遗忘和暂不使用需要独立验收，并检查无关功能有无受损；2+2+3=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch77） |
| [Agent Contract Protocol v1](https://arxiv.org/html/2612.16953v1#S4) | 2026-12-11 | 传输完好无法证明工具结果语义正确；受控噪声实验分离 deterministic verifier、typed error 和状态 handle；2+2+2=6 | 标准完成 | 仅报告：局部设计或测量反例（Ch83） |
| [Nested Agent Policies v1](https://arxiv.org/html/2612.17087v1#S4) | 2026-12-11 | 执行树里的授权范围与任务完成率需分账，监控只对它实际调停的路径提供证据；2+2+3=7 | 深入完成 | 仅报告：局部设计或测量反例（Ch72） |
| [Concordia Island v1](https://arxiv.org/html/2612.16981v1#S5) | 2026-12-11 | 用受控长期任务检验仿真规则何时压住或放大代理差异，不能用单轮行为相似替代；2+1+2=5 | 标准完成 | 仅报告：局部设计或测量反例（Ch66） |
| [Search-Engine Bench v1](https://arxiv.org/html/2612.16984v1#S3) | 2026-12-11 | Agent 在开发 validation 上有奖励反馈，不能用相同 queries 作搜索部署证明；47 tasks、14 配置、GPU 子集单 A100-SXM4 40GB、私有 held-out 独评与 Table 2/3 的失分类型；2+1+2=5 | 标准完成 | 仅报告：局部设计或测量反例（Ch66） |
| [AgentOpt v0.2 release](https://github.com/AgentOptimizer/agentopt/releases/tag/v0.2.0) | 2026-12-11 | 旧路由机制不重计；本次 release 新增按部署费用与质量的前沿推荐，不把评估软预算当部署限额；2+2+1=5 | 标准完成 | 仅报告：局部设计或测量反例（Ch70） |
| [RePrism v2](https://arxiv.org/html/2611.32545v2#S5) | 2026-12-11 | 补内化准入/适配器代理回放，不能把运行时代理收益当任务准确率；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch56） |
| [DVBench v2](https://arxiv.org/html/2611.25066v2) | 2026-12-11 | 补 evaluator 的误判与参考边界，同一任务集扩写不算独立证据；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch66） |
| [When Constraints Backfire v2](https://arxiv.org/html/2606.21619v2#S5) | 2026-12-11 | 重估语法约束不完整的损害以及完备约束的收益，两者不等功能正确；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch20） |
| [CRE-Router v3](https://arxiv.org/html/2606.27457v3#S5) | 2026-12-11 | 加入同费用随机分配和最佳单模型塌缩对照，收窄多模型路由选择；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch62） |
| [Visual Query Trust / TARFuSE v2](https://arxiv.org/html/2601.20391v2) | 2026-12-11 | 新证据分开视觉查询的忠实度、相关竞争者的排名和生成前节省成本；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch76） |
| [Truffle v4](https://arxiv.org/html/2608.25735v4#S7) | 2026-12-11 | 厘清已有逐查询放行边界与候选泄漏，扩展成对成本和质量证据；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch76） |
| [When Agent Responses Shape What Follows v1](https://arxiv.org/html/2612.17122v1#A7) | 2026-12-11 | 同题同作者的先前版本已公开，当前长版补独立的用户侧离线对照；重要修订或确版扩版，不重复评分 | 深入完成 | 仅报告：仅公开本次确版增量，不推及原主张（Ch66） |
| [ALSet：音频语言模型安全评价 v1](https://arxiv.org/html/2612.15578v1#S4) | 2026-12-11 | 同一音频的自然输出与另行询问的安全自报可不同步，不能互代验收；2+2+2=6 | 深入完成 | 仅报告：局部设计或测量反例（Ch66） |
| [llama.cpp b13146～b13171](https://github.com/ggml-org/llama.cpp/releases/tag/b13171) | 2026-12-11 | 图内专家缓存、Vulkan 路径与 RPC 权限分别需要自己的准入条件；2+2+2=6 | 深入完成 | 仅报告：公开接口、兼容或度量边界（Ch54） |

## 4. 证据与知识整合

按机构、论文与正式来源、工程发行排序。论文条目是作者按给定模型、环境或负载得出的实验，不是生产复现；发行项仅确证公开版本合同。性能判断不把不同实验轨迹或基线合并为一个数字。

### [Codex CLI 0.177.0 / 0.177.1](https://github.com/openai/codex/releases/tag/rust-v0.177.1)

v0.177.0 与 .1、并行 0.176.1 补丁和 0.178 alpha 与窗外 .2/.3 按发行页时间分开。相对前窗 alpha.7，观察到 Persistent 根 turn 预算模型目录、音频上下文估计与 musl 基线兼容等各自差值；不声称全平台兼容、Astra 已切换或通过本地安装。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [Claude Code v2.1.345](https://github.com/anthropics/claude-code/releases/tag/v2.1.345)

托管设置改变谁能设置例外，不能替网络隔离；恢复入口引用官方文档，前环节失败或提示词变化时后缀可能重跑，执行权限和外部副作用须单独确认。仅报告确版的运行及管理边界。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [Claude 状态页面：请求口径](https://claude.com/changelog/status-page-uptime-from-requests)

按服务组看五分钟请求，4xx（含 429）排除，529 仍计服务端错误，客户 SLA 未变；客户端超时和重试应另记。仅报告厂商披露的量尺变更。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [Claude Cowork Dispatch 退役](https://claude.com/changelog/dispatch-is-now-retired)

官方只承诺停止旧路径、给适用计划和组织权限的导出/迁移入口；30 天从用户看到退役提示起算。没有配置、能力或权限自动迁移证据。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [Claude Artifact 受邀账号](https://claude.com/changelog/accept-artifact-invites-existing-account)

公告与 RSS 确认这次身份边界，仅声明相关计划 owner 限制仍有效；没有邮箱控制权证明的实现或通用外链转让机制。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [Gemini Transcribe 1 / Live 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)

官方接口区分实时 WebSocket、输入采样率和最大会话，以及批量说话人标签适用的长度。跨语言与噪声评价并非同一个端到端比较，没有架构或生产 SLO 证据。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [Gemini 4：prompt cache 计费变更](https://aistudio.google.com/docs/changelog#12-11-2026)

公告列明 2027-01-12 生效而非当窗已生效；仅适用 Gemini 4，禁写仍可读取已有条目，单次 Interactions 选项不继承。折扣适用期限不承诺 GPU 驻留或服务时延。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [SynthID Detector / Verify AI](https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector/)

同日官方公告与 Cloud 文档对照：消费端支持图、音、视频，公告的 Cloud 范围是图片且需 allowlist、全球端点不可当数据驻留承诺；无标记不证明真实性。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [Chrome Skills：导入与自动匹配](https://blog.google/products-and-platforms/products/chrome/gemini-chrome-skills-update/)

根据官方公告，保存前扫描、按 skill 管理自动选择，敏感动作还有确认；不由这三项承诺检测全覆盖或无授权执行，不采用未披露实现。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [Meta PSIVal v0.2.5](https://research.meta.ai/blog/psival)

作者让世界时钟与独立角色推进，代理只得获准的视图，评审器可读取更完整的事件；将任务效用、打扰成本、信任约束和重复运行分别计量。仅报告这个未开放完整复现实验的模拟人口；实际产品长程可靠性与跨系统排名不由此证明。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [Qwen Code v0.29.9](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.9)

精确三 tag 按 CLI 源码及包装 commit 归同族。Serve 写独立 recencyAt，前端能力位选择新排序；恢复索引是读优化而非真值，工具事件匹配不授执行权，替换流不能混入旧页面。仅报告这组可确认的实现，未测跨地域一致性。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [DeepSeek Harness v0.3.0-alpha.1](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.3.0-alpha.1)

只按准确的 pre-release 说明认定插件接口变更；人工接管后显式交还，工具取消可传递但不等回滚，检索的 partial marker 是证据边界。当前文档同时存在内部便利委托，不解释成所有 loop 已移除。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [Kimi Code Desktop canary 1.7.1](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.1-canary.20261211032504-482a458)

提交祖先对照表明修复只进 Desktop canary，同日 CLI 不包含；运行时选最近有限正用量，不能认证供应商实测；没有锚才用全量保守估算。版本实际修复可供判断，不推生产计费和普遍估计误差。

[原件、日期和条件](../_sources/daily-20261212/INSTITUTIONS.md)。

### [Latent Transform Attention](https://arxiv.org/html/2612.15909v1)

§§3–5：从参考视角推正交 latent transform，Q/K 消费成对相对变换；共同坐标变换不改变乘积，但不等于任意估计视角全局无矛盾。新视角合成和视频扩散有对照；不证明制动、接触或物体动作可组合。报告保留该相机条件实现。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Privileged Latent Reasoning](https://arxiv.org/html/2612.15943v1)

§3.2–3.7/§4.3：solver 供逐步 board 表示，行动注意力 mask 只读 latent；现在棋盘、预测后屏与未来计划分开对照。有部分上下文跨动作保留。只支持有可得求解器和可观察短状态的合成任务；未来读出与正确行动不是等价。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Latent Attention Models](https://arxiv.org/html/2612.15965v1)

§§3–4：非对称 inverse/forward latent，K/Q 不直接读外观内容；同 16 帧切片、冻结 backbone、同 probe 标签/头比较迁移。对光流和相机估计的优势不证明完全去外观或任意可辨识动作接口，局部保留研究。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [RRSD for Autoregressive Image Generation](https://arxiv.org/html/2612.16102v1)

§3.2 Fig 2 以 codebook 接近作继续许可；后续 logits 仍来自原 forward，故非等分布。§4 同模型与数据比较 exact、近似两类；两模型的偏好/对齐变化并不一致，不能把 likelihood 降低当图像差或把视觉容差用于文本。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [AudioMixdown](https://arxiv.org/html/2612.16135v1)

§§3.2–3.4/§4：同初始 AudioX，按音效/乐器/配乐选奖励和停止点，学生每步读对应专家 velocity，推理只有一模型。和 joint/cascade RL 比须保训练成本和域标签；仅固定域、奖励口径和已试模型，不默认跨音频类型。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Glial-MoE](https://arxiv.org/html/2612.16137v1)

§§2–5 同 checkpoint 复制并重放下一窗口，区分避免有害 reset 和真正优于普通训练；等更新领先转为等时间反退。语言 MoE 同资料最优轨迹会伤新域，held-out 回读收益不明。仅报告：小规模/单末层实验不替换常规增量训练协议。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Seeing but Not Speaking](https://arxiv.org/html/2612.16174v1)

固定视觉 token 而非帧数，再固定视觉输入比较生成和受限读出。模型间干扰反侧及输出格式未隔离都留在书稿。

§4.3–4.6/§7：同 visual budgets 下换帧数/清晰度，比较生成与受约束读出；受测 Qwen2.5-VL-7B 强干扰在 3B 不显著、在 Qwen3-VL-8B 可反向。限输出/任务；作者也未跑裸单字母提示以完全排除格式。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。 写入：`MULTIMODAL-REPRESENTATION` [Ch23 · 长视频的按需读取与跨区域比较](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#长视频的按需读取与跨区域比较)，增加验证边界而非写入性能数字。

### [RoCA](https://arxiv.org/html/2612.16296v1)

§§3–4：反事实视觉分解估计增强/压抑文字偏置的适用条件，按 recover/calibrate 两支做；基准对照仍是已知幻觉分布，耗额外前向，不能把探针 confidence 当视觉真值或通用拒答授权。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Frame Attention](https://arxiv.org/html/2612.16349v1)

§§3–5：共享 frame patterns，选中块精算，余部以近似聚合进入共同 softmax；对比 dense 和其它视频 kernel，受压缩布局/复用影响。近似误差不是每一帧物理一致性保证；和同期另一恢复方法为替代分支，不假设共同代码或继承。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [HeCo](https://arxiv.org/html/2612.16354v1)

§§3–5：替换另一轮快速实体绑定或清空慢规则 bank 得到不同故障；受小型符号任务/已知类型格式约束，native 文字对照常遇输出上限。不是 optimizer-free 通用参数更新或对任意任务无退化。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [ResiSight](https://arxiv.org/html/2612.16368v1)

§§3–4 Fig 2：同一 EMA teacher 与真实答案下，计算全/保留视图输出差，配合 Hellinger 权重分配学生实际生成位置的监督。LoRA 与压缩切片上有反例；差异不是内容可见性的真值，不能用表现均值批准任意剪除。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Thinking is Talking](https://arxiv.org/html/2612.16395v1)

§§3–5：同系模块传状态，用同容量 shuffled state/文本和送受深度比较；接口须识别 recurrent design（直接/增量/投影）。成本是状态尺寸、边界对齐和排队，不构成跨 checkpoint/异构授权合同。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Suppress-Release Decoding](https://arxiv.org/html/2612.16437v1)

Diagnosis/Method/Ablations：先抑远端位置置信度，后期放开并行；固定 LLaDA/Dream 两类 mask 解码比较不同画布长度、EOS/重复率与任务。指标/生成质量和额外扫描分别验，尚不能推广其它训练目标或找到统一长度参数。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [FlowRDM](https://arxiv.org/html/2612.16508v1)

§§3–5 Fig 2：核匹配产生逐样本方向，表征与近邻分组改变优化身份；闭环用状态对齐的分组，避免独立样本相似却控制状态不同。实验覆盖 SD/FLUX、Wan 与受测 VLA，不证明任意表征兼容或和外部回报等价。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Dissecting In-Context Continual Learning](https://arxiv.org/html/2612.16519v1)

§§2–4 Fig 2：同非静态 bandit/RPS 重放，依次提供已知转折、清掉陈旧历史及匹配参考；控制风险随观察/反馈可得性变化。真实状态漂移未必可由基准 oracle 标定，不能据局部收益默认清空长期上下文。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Decision-Aligned Credit Factorization for MoE Agents](https://arxiv.org/html/2612.16587v1)

Method/credit ablation：以跨专家条件对照训练路由，再以残差信用训练 shared/private 行为专家；同预算及同局部进度对照限制“多信号”解释。有限行为支持、稀有专家和路由基线错误会偏，不能当原 MoE 的无偏稀疏训练替代。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [CS-LoRA](https://arxiv.org/html/2612.16596v1)

§§3.1–3.7：重叠输入组/行能量、梯度分配及 warm-up 后裁剪，冻结基座；原型可并入权重但这不同于热更/多租户时零成本。报告留固定预算学习分配机制，不据低秩参数数推吞吐。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [CARE-OPD](https://arxiv.org/html/2612.16783v1)

§§4–5：对各奖励域分别校准速度外推；均匀抽一个时间点评估定义的平均损失，不能由目标期望推梯度方差/终点等效。SD3.5-M 三教师局部对照有迁移限制，版本内数不跨视频/控制。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Optimizer State as Implicit Protection](https://arxiv.org/html/2612.16785v1)

§§4–5 对固定线性层做旧任务输出一阶扰动，借干预 preconditioner 区分整体步幅和方向；在 MLP/ViT/ResNet/GPT-2 比较。不是全球不遗忘定理，矩阵状态费用及非平稳任务需要另验；不把 ungrafted 设为默认。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [When Gradient Agreement Misleads](https://arxiv.org/html/2612.16824v1)

§§3–5：Grounding DINO-T 对供体转移/只取目标/gradient norm 固定总预算，跨模块不同归一能比去掉投影改变更多预算。配对种子 AP 与实际域/OOD 置信分开，有旧 COCO 保持代价；不把局部检测结果改写通用 LoRA 分配规则。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Candidate-Aware Localized VCD](https://arxiv.org/html/2612.16828v1)

Method/Experiments：按层概率犹豫选择候选、针对该候选定位区域，再配无视觉分支审持久性；多 LVLM 基准，局部 mask 并非因果解释，额外开销需单报。只留其控制粒度和受测对照。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Improved Cross Tokenizer Distillation](https://arxiv.org/html/2612.16905v1)

§§4–6：exposure-closure 保幸存 merges 的开启决策，原 prefix 递增并可合一遍前向；CTLS 做原/缩小词表特定概率转移，不声称独立训练词表 logits 可逐项互换。Gemma/Phi/Qwen 证据含精确合成规则和局部学生目标，只报告，避免在 Ch11 原理再写一份蒸馏流程。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [LoopExit](https://arxiv.org/pdf/2612.17080v1)

§§3–5 Tables 1–2：midpoint 共享历史 KV，剩余只重放最近窗口，Coda 只算最后 prompt 位置；decode 仍完整执行，区分新训大 MoE 和适配已有小 dense checkpoint。局部 replay 非任意模型语义不变，未将 GPU 测量外推所有吞吐/SLO。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Semantic Gravity Fields](https://arxiv.org/pdf/2612.17084v1)

§§3、9–11：保固定容量合并 field，精确细节另选写盘，读则放回提示；报告的显存/RAM 定长不等持久存储常量。缺关键合并函数、写入/检索 guard 与代码，无组件消融且作者承认 full KV 能运行时明显更快；仅报告，不实践采购/SLO 决策。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [SoPhy](https://arxiv.org/html/2612.17344v1)

§§3–4.3：EMA teacher 适配关键帧，student 对齐中间特征跨帧关系，区分只匹配帧内容；同生成模型多个任务/物理 plausibility 评分及 keyframe 消融。画面被判断更合理不等因果动力学或接触安全。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [A List a Model May Read Is Not a Lookup](https://arxiv.org/html/2612.15508v1)

§§4–7 Tables 1–3 固定 Qwen3-4B 精度、对照真工具与疑似假工具，显式完整性提示的正反效果分开；真正前置解析与外部 registry 查验不同于“看得见”。实际 gate 的困难测试子集为 14 而非所有 109，真工具端另有 66，不能扩写为覆盖任意字段/下游授权。仅采通用工具验证，不纳领域科研。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [SafeDecontam](https://arxiv.org/html/2612.15610v1)

§III–IV 以上游找得到的 source 为处理单位，一条题的多个保留类候选取最大风险；固定 scorer 后对 clean pool 作单侧容忍界。MMLU 判例、其他语言和家族的召回有差异，不估计训练实际接触或基准分数膨胀。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [SuBitKV](https://arxiv.org/html/2612.15740v1)

§§3–4：对保留 K/V 以残差向量索引供底层表示，预算按层/时段分配 refinement，紧时缩掉额外 bits；三类视频/世界模型上质量与显存数受码本、长度和生成协议约束。低于一 bit 的编码比不是显存/解码的无条件倍率。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Edge-Expert VLA](https://arxiv.org/html/2612.15996v1)

§§3.2–3.4/§4.3：先压每视角表示，再由动作头跨视角融合；out-of-sight 场景比较视角和轻量头。设备工作点、视角同步和遮挡失败不能以平均操控分保证。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Point or Abstain](https://arxiv.org/html/2612.16058v1)

§§3–5 按相同物体/部件查询构造三联体，评估打点与拒答；候选局部证据 + yes/no margin 有利某些模型但有限扣分规则会改变结果。不把可见性估计当图像无误或执行许可。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [ExFlow](https://arxiv.org/html/2612.16079v1)

§§3.2–3.4/4.3–4.5：训练本体可解释 action code/ground proposal，选择与执行回到可用 rollout；消融规划瓶颈与生成质量，实验世界和原控制器语义限制迁移。不把更逼真的画面等同可执行命令。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [How Far Next](https://arxiv.org/html/2612.16123v1)

§§3–4 步不确定性分通道校准，用状态与事件成本选择 horizon，静态与变长运行比较；实机动作延迟及错误一旦超出探针支持，仍需独立停止与恢复，不能以少重规划推安全。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [VSAS detection and recovery](https://arxiv.org/html/2612.16143v1)

§§3–5：在单次 forward 的两类局部读数上做检测，再由近历史的微变化驱动恢复尝试；与简单停滞信号、不开干预路径比较。近静势不一定失效，检测误报、视角变化和多个控制周期的稳定性仍独验。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [State-Grouped Task Memory](https://arxiv.org/html/2612.16239v1)

§§3–4 固定常规清空点、同工作流和事实，ID 顺序清单对照状态分组。重复读少并非都促使完成，后者集中少数批；表示还改了排序与长度，不能归因于唯一变量或任意文件。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Learning Latent Skills for Hierarchical World Models](https://arxiv.org/html/2612.16244v1)

§3/§4.2：双向 oracle 做训练标签；部署策略因果选 skill，连续相同码组成可变段，再条件生成动作。相同策略骨干的学习/模拟对照，未证明内在 code 跨机器人语义或未经验证动作可执行。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [GeoAlign-WAM](https://arxiv.org/html/2612.16256v1)

§§3–4 Fig 2：同一裁剪/相机序的 RGB 与 robot-frame XYZ，未来分支/辅助动作训练使用，当前观察独立从可见前缀编码。评价限目标平台与点图注册；无候选 action 条件，不把内容预测当可反事实执行。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [SAVER](https://arxiv.org/html/2612.16278v1)

§§3.2–3.4、4.3–4.4：从成功数据区分联合/边际候选，检查因子后只对对应类型取参考，不把整条固定轨迹硬重放。合成不一致标签与真正故障不完全相同；一条偏离告警不是致因或保证恢复。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Screenshot or Text Memory for GUI Agents?](https://arxiv.org/html/2612.16433v1)

§§3–4：静态像素必要性抽查，固定单次回放和同一消费者，分同源不同格式、邻屏、重访问等对照。真私有屏幕、压缩选择与最终点击验证仍需联合核验；不以当前公开题集决定生产只能保文本。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [FocalRoute](https://arxiv.org/html/2612.16444v1)

§§3–4 Tables 2/S3：语义得分引导离散路由，训练允许连续代理梯度，推理使用实际选中项；固定视觉 encoder。模型整体受训、条件真机成本、部分视角遗漏是真边界，不作无损可插拔宣称。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [PhAIL](https://arxiv.org/html/2612.16633v1)

§§2–5：正则 log-odds 分 policy/任务/session 后，按预期每实验分钟的信息选择下一批。真机器人与模拟验证是不同 evidence；任务-策略交互、稀疏未覆盖动作族和嵌套时间 cap 均限制单值可靠性。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [When Good Plans Rank Low](https://arxiv.org/html/2612.16738v1)

§§3–5 Tables 1–2 固定候选池，用条件真实回放标识可行、可读结局与目标距离排名，并给原规划器成对初态。几何帮助取决于可读物体位置；迷宫等局部场景不保证稠密世界泛化。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [When the Gain Is in the Ruler](https://arxiv.org/html/2612.16742v1)

§§3–6 Tables 2–3：冻结工具评估输出，用不同 criteria 重计，再分 judge 家族、样本和训练独立种子差异，别把测量改动记成训练贡献。复用日志与独立训练数有限，不能比较不等类型效应大小，也不保证更严格标签更真。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [CAMEO](https://arxiv.org/html/2612.16786v1)

§§3–6：评价条件对照、方向性决策翻转和噪声地板；校准在作者构造的对照上有效，不等同观察线索真的到达真实模型；商业模型受限空结果不能证明无风险。只记防御性评价，不记录构造/提示细节。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [EvidenceQuest](https://arxiv.org/html/2612.16826v1)

§3：链式题以无工具探针筛题，固定同接口的快照，并以人工复核 typed grader 假阳/阴；同模型的 closed-book 对照、单次与多次统计是不同指标。葡语 120 题快照不证明活网页普适性和不存在新污染。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [What Makes a Good Rubric Reward?](https://arxiv.org/html/2612.16829v1)

§§3–5 同 RL recipe 先 correctness gate，再比较通用、pairwise、逐题 rubric；外部确定性 proxy 核遗留文件/行为而非再问同 judge。价差、可学习性以及程序评估本身不完备，所以不把 judge 分或通过率等同所有代码质量。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Benchmarking Data Agent Learning](https://arxiv.org/html/2612.16865v1)

§§2–4：15 数据空间的按 workload 多题对照，有无经验/有关与无关经验、状态切换前后分别验；题目依赖知识有执行复核。不能以重用省调用推跨模式优势，旧 schema 还可能产生错误记录。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [What to Follow in In-Context Imitation Learning](https://arxiv.org/html/2612.16879v1)

§§3–4 OPTIC 把对象和位置拆成互补干预，分别测试六种策略并控制训练示范配对；少数读出条件下可改变跟随。受测仿真、三任务各难度语义和分布支持限制，不概括全部 ICIL。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [MIRACLE](https://arxiv.org/html/2612.16936v1)

III–VI 相同无动作示范与验收规则跨本体，匹配复位和实测动作再回模拟。自由空间接近和接触互动转移差异明显，600 真机试验局限指定平台；不是单看有无视频就授予跨具身效果。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Future Marginalization in Latent WAMs](https://arxiv.org/html/2612.16972v1)

§§3.3–3.4/4：从共同当前态采样多未来，选近 latent medoid 的真实候选再执行动作头；与单未来和推理预算回归。距离函数不是真实动作代价、多个错误未来可互相同意，不能批准安全。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [PersistentMem](https://arxiv.org/html/2612.16990v1)

§§3–4：统一坐标下保留验证 keyframe，按目标视锥和互补几何读取，同视角往返对比。一致帧不能当真实几何稳态；相机误差、dynamic objects 和全局内存增长还需对照。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [DoS-VLA](https://arxiv.org/html/2612.17024v1)

§§3–4.2 从真状态相关的 teacher 信号到 event-aware distillation，报告 safe completion、任务成功、违规代理，不将任一项代理值当证书。只采用区分学习监督与实体执行防护，不复述对抗过程或放宽安全治理。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Diagnose Before You Distill](https://arxiv.org/html/2612.17052v1)

§§4–6 同任务/初态种子拆视频⇒动作条件错配、引导与速度标定，普通 WAM 与不执行视频的 Fast-WAM 受不同环节影响。不降低复训需求的通用判断；真实机器人、长 horizon 模态/safety 验证仍在先。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Real-Time VLAs with World Model Foresight](https://arxiv.org/html/2612.17132v1)

§§4–5 同 frozen VLA 基线把同步等待与天真的异步旧观察分开，预估输入分布需适配；模拟不同策略延迟和小规模真机对照。局部渲染时间不代表 action ack 或受未知扰动 SLO。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [DONK](https://arxiv.org/html/2612.17162v1)

§§3.1–3.3/4.3 Fig 2：world state token 与各视角共读、共去噪、按时序写回。消融显示离线真历史单步学好也会长 rollout 多视角漂移；学习状态近似固定简单游戏，不等价权威物理引擎或真实一致性证明。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [ASSAY](https://arxiv.org/html/2612.17171v1)

同一可重放前缀在首次触发前分叉，分开提议、留出准入和最终测试；不能把缺真实环境状态的回放当严格配对。

§§3.2–3.4/4：找前缀分岔，从同 replay 前缀分叉，保留候选需未参与提议的状态顺序检验；冻基座和同 rollout 预算。工具环境能安全快照、配对的前置，不能把离线修正泛化到外部实时不可逆副作用。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。 写入：`AGENT-WORKFLOW` [Ch81 · 分支共享及 Harness 验收](../../../../books/part-07-agent/81-workflow.md#搜索分支需要共享环境约束而不是共享所有思考)，增加验证边界而非写入性能数字。

### [End-of-Turn Cross-Corpus Validation](https://arxiv.org/html/2612.17185v1)

这是受限语音输入对照，不外推所有音色/线上等待。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Arrow of Time and Compression Artifacts](https://arxiv.org/html/2612.17284v1)

在同组素材内控制播放/编码方向；两组互补材料拆物理与编码线索，不能外推全部编码器或模型。早期摘要与代码不作本版完整定量证据。

§§4–6 Fig 8：两种互补对照分别验证保留物理与保留编码的情形，组内固定素材；探针响应和作者选定模型/编码切片不代表所有模型。[北京 11-26 的早期公开代码与摘要](https://github.com/gmum/aot-cheat/tree/caba862dbd3fcda026c470ba2f5ff75be729c1e1)不等于本版完整正文。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。 写入：`MULTIMODAL-WORLD-MODELS` [Ch25 · 状态推进的评价边界](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从视频构造可执行-belief-planning-基准需要显式-transition)，增加验证边界而非写入性能数字。

### [Lemon v2](https://arxiv.org/html/2602.07092v2)

§§4–6：保单 agent 前提，再用并行候选、专长覆盖和证据核查扩大，局部指标受任务/预算与搜索条件约束；2 月早已有单实例链路，不移首发，本次增强叙述和实验。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Benchmark Contamination v2](https://arxiv.org/html/2603.16197v2)

§§3–7 将字面、表面选项和行为记忆分开。Exp1 与 Exp3 共享原题子集，但 Exp2 换为六类另采样的题目；v2 的 Wilson 区间及更新的改写生成条件是本窗证据，不把三种方法当成严格同题对照。不由网页可见或评测退步推定特定模型训练泄漏。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Temperature-Controlled Verdict Aggregation v2](https://arxiv.org/html/2604.08595v2)

确版 v2 在同五级判词上改变聚合器和阈值；严格度可改，原 v1 所说的人工相关性改善不成立，不将文字视为全部论文撤回。未见活跃 Books 引用采用旧结论。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Dual-Path Vision Token Routing v2](https://arxiv.org/html/2606.09131v2)

§§3–5 Tables 1–3：同深度对比直接撤回、固定和 late-fusion 路径；Qwen2.5-VL 试点及 LLaVA 不同模型，算 FLOPs 不等 wall clock，部分指标反退；不把探针或新标题作无条件减少视觉深度的证明。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [WorldSimProbe v2](https://arxiv.org/html/2608.09298v2)

v1 已有 standard/OOD 下游评价。v2 §§5.3–5.4 新增等量替换原训练轨迹及定向干预，把训练数据选择与实任务分开；仍限指定模拟器、任务和轨迹，不证明真机迁移。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Intent Speaks Louder v2](https://arxiv.org/html/2608.09420v2)

§§3–5 / Table 15 的 expanded 480 closed-loop 分别给 simulator×assistant 组合，受意图对象/评分。高分不证明用户置信、满意或反馈代理与真实人一致。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Knowledge Acquisition During Pre-training v3](https://arxiv.org/html/2609.04180v3)

[确版 Table 7](https://arxiv.org/html/2609.04180v3#A1.T7) 修正总份数 1764→1815、总 token 10,904,160→11,215,836，三领域分项未变；这关闭[9 月 4 日 §5](../../09/04/README.md#5-缺口与下一步)所指出的新版表内算术问题，不关闭真实语料 manifest、事实曝光匹配和因果归因，旧报告的日期和 v1 证据原样保留。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Don't Train It, Write It v2](https://arxiv.org/html/2611.28483v2)

§§2–6：外部构造小模块并映射入冻结 host 的接口，再按任务路由；仅能读被暴露的中间语义。一次密封考试和离散数字任务不支持任意未知任务精准写权；实验角色、人类给的运行边界和定点重写成本共同限定结果。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Multi-Adapter Serving Evaluation v2](https://arxiv.org/html/2611.35270v2)

对照确版 Table 1 与同文正式结果：更正的是适配器试验容量行而非端到端主要并发。旧日报只用了基线执行路径的比较，不改既有日期和正文。 [v1](https://arxiv.org/html/2611.35270v1) 对比 [v2 Table 1](https://arxiv.org/html/2611.35270v2)：主端到端数 32 不变，所列最大试验从 1280 改为 1024（都不是运行同步并发数）。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Plausible but Not Valid](https://arxiv.org/html/2612.15548v1)

CL Cross；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2612.15548) 的注册时间 12-11T05:12:34Z、确版 Updated 同日；09-02 是提交，不把它当公告日。§§3–8 在同谈判环境换响应者，静态对手不能反报价，某些认可规则还忽略出的价格，推理文本相近却观察到不同后果。§11 对手池难度与代理交互人口不同，不能归因全部差异或推断真人行为；只支持对已知环境设响应灵敏度测试。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Sink-Scoped Control and Recovery](https://arxiv.org/html/2612.15592v1)

AI Cross；§§5.2–6 固定候选重放与有反馈的恢复测试分开；可信引用与仅有可信候选池给不同结论，后者可能安全地选错。测试使用模拟执行及有界模型/步数，不能认证真实外部操作或零风险；只采用防御性评价，不记录攻击材料。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Typed Plans, Lightweight Judges](https://arxiv.org/html/2612.17231v1)

AI New；§§3–8 在固定流程比较 typed 计划与图计划并评估选择性审阅，长依赖链和高风险调用稀少、许多设置只跑一次，所谓类型和阈值不等于动作正确或授权。有限的审阅收益不改写工作流权限。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [Intervened Partial Replay](https://arxiv.org/html/2612.17271v1)

AI New、MA Cross；§§3–7 使用前缀回放和受控干预观察后续；研究假设错误可离散、彼此近似独立，弱依赖任务或连续误差积累不能沿用。与 ASSAY 不同之处是诊断和恢复端点，而非为已知触发基准挑选策略；仅报告有限任务证据。

确版位置、对照与去重依据见[模型与行为证据](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [MI-MMSearch](https://arxiv.org/html/2612.17347v1#S3.SS2)

§3.2 同题、同评分/工具和步数预算下比较允许交错和强制先图后文，Table 3 另以固定的图像槽位逐张扣除证据，分别检验顺序约束与非冗余证据。不同图片数量对应不同题组，不能证明图片数本身导致退化；该数据尚未正式释出，结果不外推到任意检索 Agent。[确版证据与范围](../_sources/daily-20261212/ARXIV_MODELS.md#定点补检agent-评估与运行控制)。

### [MM-SkillRouter](https://arxiv.org/html/2612.17174v1#S4.SS3)

§4.3 Table 7 按同一任务比较原文、摘要、清单 schema 与视觉卡，视觉卡的增量不能当全部改动的收益。合成任务和卡片可共享生成线索；只看到检索排序，不是执行授权、执行成功或真实工作负载泛化。[证据与范围](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [STextGrad](https://arxiv.org/html/2612.16044v1)

§§3–4 Tables 1–2、5–6 在同模型同批量比较可估计重要性、打乱标签和不加标签，另观察不同批量下的 prompt 长度波动，未施加长度约束。证据是三组领域文本上的有限优化对照，未作临床判断，也不能由较小的长度波动推出语义正确。[证据与范围](../_sources/daily-20261212/ARXIV_MODELS.md)。

### [SparseHBF v1](https://arxiv.org/html/2612.15728v1#S4)

原生稀疏不意味着 HBF 等价 HBM：program 会阻塞 plane 上的 reads，细粒度 indexer page 可能集中而被最忙 plane 决定时间。§IV 用 prefill selector 历史减少冷 KV 写、按请求条带化 index keys、空闲读槽预取下一层可能的 main KV；三项对应不同瓶颈。§V Table I–III/Fig 10–11：四 native sparse 模型、H100-class 32 GPU/六 HBF stack 模拟；长文本 Poisson、agent trace 只给到达/长度，选择模式用相似 LongBench 补齐。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [ServiceDebt v1](https://arxiv.org/html/2612.15521v1#S3)

前缀和剩余 token 总量匹配仍可能有不同首 token 代价；按活跃集合校准并保留样本外 token-pressure 回退。

支持 router 区分相同 token 数的执行形状，非普适负载分数。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。 写入：`INFER-SCHEDULING` [Ch56 · Prefix 放置必须联合计算、传输与驻留](../../../../books/part-05-inference-system/56-inference-scheduling.md#prefix-放置必须联合计算传输与驻留)，增加验证边界而非写入性能数字。

### [KVCC v1](https://arxiv.org/html/2612.16243v1#S3)

策略声明按读写依赖放在 prefill 前、写入、读取和 forward 后；版本相关钩子不授物理回收权，仍由 allocator 及 reader 义务约束。

KV 政策不是单个可换 attention kernel：编译器按依赖将 DSL 的 record/read/topk 等放在 pre-prefill、write、attend、post-forward，运行时经版本相关 hook 维护 side state、head-wise compaction 与 block 回收，脱离了按方法维护 engine fork。§5 Tables 2–3/Figs 5–9：H200 141GB，Qwen3-8B/Qwen3.5-9B/MiniMax-M2.7/Mistral-7B-Instruct，14 方法两引擎（包含 runtime monkeypatch）；与 hand-written 比对按各自 engine 版本的 full KV 归一，不能解释成同版本的速度绝对排序。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。 写入：`INFER-KV-CACHE` [Ch45 · 把近似收益收束为可验证的状态合同](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#把近似收益收束为可验证的状态合同)，增加验证边界而非写入性能数字。

### [Dynamo E/PD v1](https://arxiv.org/html/2612.15515v1#S5)

轻负载不普遍改善，中负载须看请求相对 prefill 的到达时机；本实验的重负载改善主要来自 PD 排队缩短，不直接归给视觉重叠；不能将异构拓扑胜出归给单传输原语。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Capacity-Law v1](https://arxiv.org/html/2612.15529v1)

固定硬件、权重和专家追踪，在单层内按 token 聚合需要的专家，再以所有层中最窄的窗口决定可满足性；平均层的槽位结论不能当端到端接纳率。仅报告指定 CPU/NVMe 与模型条件。

2026-12-16 定点更正：[v2](https://arxiv.org/html/2612.15529v2)撤回 v1 的预取对照，该命题和原始倍率不再引用。可保留本段窗口约束；设备和单位按 v2 原件解释，候选仍保原公开日期。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [HeteroLLM v1](https://arxiv.org/html/2612.15731v1#S7)

稀疏/检索的四段状态图将 prepare、relevance、retrieve、apply 分开，先用功能/拓扑模型选设备，逐步以已有 kernel profiling 代替预测，运行时实现跨设备收益。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [QuettaSim v1](https://arxiv.org/html/2612.15798v1#S4)

仅按峰值带宽/算力替换卡会错估异构成本边界；用架构感知 tile/wave、collective 链路和 serving loop 走完整负载。§4 Fig 4/6、Tables 5–9 有 microbench、真实 vLLM(-Omni) 到 96 GPU 交叉校准；§5 Fig 11–12 的 PIM decode expert 或光学 prefill GEMM 收益受设备间链路、交互目标和假设价格制约，是模型推断，不是拟用芯片实证。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Refit v1](https://arxiv.org/html/2612.15982v1#S6)

对既有异构集群，设备增减和链路升级在同一个预算内可替代/互补；两层调度同时搜索配置及模型部署，不把既有最优映射当升级后的固定模板。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [SwiftReboot v1](https://arxiv.org/html/2612.16000v1#S8)

engine process 退出与资源失效不是同一边界；按配置依赖分别决定 weights/KV pages/graphs 等重挂、修补或重建，资源 owner 跨进程且配 standby。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [APRO-MoE v1](https://arxiv.org/html/2612.16084v1#S4)

gate mass 定精度、次数定放置可分开；常驻低比特 base，SSD 只取 refinement，CPU 融合重构与算子。§4 对 122B/397B 同组内设 host/GPU 容量预算；Q8 重构对照用同导出权重对齐精确输出，模型准确率则是 122B 两数据集、Q4/Q2、同题顺序单次直接比较；不同长度/并发组内存预算不同，不能合画阈值或保证低精度等价。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Alcor v1](https://arxiv.org/html/2612.16088v1#S4)

作者实测在负载更均匀时吞吐仍可因额外读权重变差；把部分工作放本地先估 CPU 余量，再减少通信。原型不外推未知设备拓扑或普遍比 EPLB 快。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Edro v1](https://arxiv.org/html/2612.16178v1#S7)

SM/容量隔离后 HBM bandwidth 仍同域；GPU 上 probe 延迟反馈门控重写过的 background kernels，host 按步选择阈值和算力分区，不能用静态 GPU 利用率代替。对不可重写的工作、缺少隔离的负载或全部租户均 SLO 不作保证。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [BraidKV v1](https://arxiv.org/html/2612.16196v1#S3)

命中高层、时间近都不等关键路径；用历史 tool type 的 suffix 分布推载入与计算 overlap deadline，按并行带宽拆同请求 KV，优先逐出边际 stall 小的块。限工具分布、相应 tier 平行传输和 replay，不同时证明低尾时延或独立介质耐用性。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [CoRE + APP v1](https://arxiv.org/html/2612.16206v1#S4)

KV 有副本不等可达的连续前缀；CoRE 全局逻辑 block 优先回收重复副本，APP 独立处理被改写的不可用后缀，按交织请求数估 revisit 并切换三模型。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Unison v1](https://arxiv.org/html/2612.16457v1#S3)

用 serving 完工与 replica-ready 两条时间线合计 joint-SLO，而非 inference 始终优先或权重传输始终抢带宽；用限在途 RDMA bytes 控制回收粒度。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [DualCol TP v1](https://arxiv.org/html/2612.16928v1#S4)

MoE 两个 projection 均沿 output 分片，保持 contraction 轴完整以提高 GEMM tile 效率，对齐通信与 PDL kernel 链；反例推翻「大 batch 一定 EP」。严格限制 HY4 权重/激活与 peer collective/调度条件。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [vCheck v1](https://arxiv.org/html/2612.15803v1#S4)

把恢复语义分成“训练端选状态/编码和解码”与“异步检查点按完整的同一步精确保留不透明 bytes”；§4 Fig 2/Table 2 给 Lean 证明链覆盖并发 Go checkpointer，§5 的 RDMA 证明信任 FFI wrapper/映射/硬件模型；完整训练状态和相同 nondeterministic choices 仍是先决条件。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [CanonSparse v1](https://arxiv.org/html/2612.16055v1#S4)

rollout sparse pattern 可复用于索引裁剪与训练重放，但不应无条件沿用旧排名：对本步 query 先用候选 exact score 得 top-k 下界，只有上界更低才剔除，最终重算幸存者；选中 index 编码供对应版本训练复用，同时作为 MoE 专家 staging 线索。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [CoRoll v1](https://arxiv.org/html/2612.16393v1#S9)

policy 固定于 trajectory，不必固定整个 rollout engine：在观测 BF16 weight byte 变化不到 1% 时以最老仍活 anchor + 无损稀疏 delta chain 保任意 active 版本，prefill/decode 采用不同重构路径，版本感知清 straggler/迁 KV。具体受控条件、位置与不采用的范围见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)同题条目。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [RFold v1](https://arxiv.org/html/2612.16382v1#S5)

周期拓扑碎片不必只能散放或等原矩形；将作业形状同态折叠、配合更细 OCS 重配保通信模式，再用重配成本和未来碎片排序。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [FuseFlow v1](https://arxiv.org/html/2612.16414v1#S4)

pairwise GEMM/collective fusion 在短 GEMM 或夹 topk 时露出通信；跨 GEMM、collective、normalization 的三段 pipeline 让 chunk 与归一处理粒度共存，stage simulator 限搜索成本。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [PipeTempo v1](https://arxiv.org/html/2612.17260v1#S5)

并发 microbatch 和每更新 accumulation 不必一致；按 stage delay 给后几层更短累积，保持最老局部梯度只落后一轮并至多两版本。§4 理论是带动量 stochastic conditional gradient 在 expected μ-KL 条件，§5 不是该优化器：FineWeb-Edu 的 SmolLM2 135M/360M Muon、1024 context，对同步/PipeDream(-2BW) 做 matched-token 和 LR ladder，另 1.09B iso-time 以吞吐换 token 数。支持给定异步深度与预算可分耦合，不把小模型质量/数学定理推广到任意优化器或生产训练。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Tree-MSA v1（专稿增量）](https://arxiv.org/html/2612.16864v1#S6)

MiniMax 12-04 Forge 已公开同主机制；本稿只取梯度恢复可见性、scan-balanced CP、可重用布局及新对照。训练步及重放并非端到端 RL 时长。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Torchguard v1](https://arxiv.org/html/2612.15542v1#S7)

用运行中规约 verdict 做轻量发现、事件时再打开 trace；host enqueue view 看不到 transport 数据路径，NIC 计数需按 TCP/RDMA 分账。注入故障局部检出不替代长期误报/集群覆盖。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Restricted history energy v1](https://arxiv.org/html/2612.16925v1#S3)

Tables 1,4–6，V100/A100 整节点 PDU、三 paired seeds/每 seed 两 trial，单 GPU/八卡独立 worker 区分 utilization。固定预算质量不证明同收敛 target；只报告执行方式与测量控制的反例。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Periodic synchronization v1](https://arxiv.org/html/2612.17020v1#S4)

§4.4 时间不含 evaluator/job setup；是小模型控制实验对测量和通信口径的反证，不迁移为 LLM 训练的普遍阈值。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [AMMO / Fast Kernel v1](https://arxiv.org/html/2612.15505v1#S5)

用 baseline、真实 ABI/activation envelope、matched whole-system timing 和失效账做 gate；快 kernel 可能已经隐藏在 MoE GEMM 后，或者仅适合某 shape。Tables 1–4，Hopper/Blackwell 四 campaign；作者证据清单冻结于 6 月 22 日，PR 当时 open/draft，not merged，不断言当前状态或“已上线”。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Auto-KForge v1](https://arxiv.org/html/2612.15895v1#S3)

speedup 的分母可弱，correctness 与 shapes coverage 为独立准入轴；§3/App B 只在所测 KernelBench conv/bmm/gemm 的同 BF16 参照和 workload-specific SOL 比较，precision/output contract 与开关回归不能由一项 microbench 通过替代，也不是派生跨平台 speed-of-light。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Alloy v1](https://arxiv.org/html/2612.16421v1#S5)

vendor header/manual 有语法不保证可执行约束；离线执行验证 primitive contract，再在 agent 无目标机调用生成时供查询。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [OptiLean v1](https://arxiv.org/html/2612.16515v1#S6)

仿真观测运行时间只能给 worst-case 下界，而有结构的本地算术证明及 core/router contract composition 能在搜索中锁住功能和完成上界。§V–VI Tables IV–VI 受约束的 compute array（asap7 合成、固定服务假设），对比分别由 simulation、CEC、整体 SAT、结构化 Lean 接纳；给机算可承载合成的反例，不能当 GPU kernel 已认证或量产架构测量。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [StackEvolve v1](https://arxiv.org/html/2612.16914v1#S4)

把能探索代码的 actor 与不可动的验收核分开，AB/BA interleave 控共享节点漂移、限证据 review、失败整步回滚。是特定合法优化流程，不代表未验证补丁可自动部署或所有 stack 获益。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [nano-vLLM Verus v1](https://arxiv.org/html/2612.16993v1)

用可组合的 shape/dtype/routing/sharding 契约审多并行路径，而不把任务 accuracy 当语义验证；Table 1、§3.2、Tables 3–4：七受控数学 mutation 多数绕过 GSM8K aggregate 检验，另与 FP32 reference 比按元素误差。Qwen3-30B-A3B 教学 fork 的 Verus 抽象可组合≠已证明 Triton/浮点/全 vLLM runtime；定位测试盲区及受信任边界，不宣称现场漏洞。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [PicoVMs / Picobox v1](https://arxiv.org/html/2612.16603v1#S3)

将 ephemeral environment 作为可确定重放的状态机，私有可写 RAM 与共享只读镜像分开，外部输入用 event journal，branch 用 CoW、落盘再 checkpoint。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [AgentsOS v1](https://arxiv.org/html/2612.15688v1#S8)

原生路径使 generated fragments 在受检查的边界接续，活动缺代码/依赖时暂停并唤醒拥有者，减少每步 spawn 与序列化；§8/Table 5 的 128 并发同规格 8-vCPU/32GB KVM 对比 resident Python 和默认 CLI，另 production trace 的 10K 是回放，并非通用 Linux 兼容或原生生成代码安全结论。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [FleetRSI v1](https://arxiv.org/html/2612.16214v1#S5)

优化 agent 的慢决策不需要占住 GPU，较短 testbed lease 要显式保设备拓扑、resident engine/engine epoch，跨主干候选先独立验证再提交。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Operation-Visible Agent v1](https://arxiv.org/html/2612.15536v1#S4)

将工具目录搜索/具体 schema/验证/调用显式留给中央 loop，避免 lead-worker 隐掉 schema 决策且不把 8K operations 全展开。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Cost-accuracy of coordination v1](https://arxiv.org/html/2612.15580v1#S4)

Tables 2–3、6–9 以小型量化 Qwen 为主；同一难数学题的部分比较约束总 token 不增，但一组对照未匹配费用，换成输出 token 的比较又可能改变方向。HumanEval 在该口径未检出两种协作的差别，不证普遍无益；实测/能耗代理和调用预算须分开。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [SwiftMem v1](https://arxiv.org/html/2612.15525v1#S4)

把「是否检索」和「检后给多少」分开，先 probe/tag expansion，再按收益成本选子集；Tables 2–4 LongMemEval/BEAM 用 accuracy/rubric 与 QA input token，并有去除模块比较。仅报告两协议下的选择门槛信号，消耗指标不是全生命周期成本、在线用户 recall 或权限正确性。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Occupancy Curve v1](https://arxiv.org/html/2612.15573v1#S5)

note attachment 的平均值混合“往已有密集相似样例的目录投放”和冷文件夹；§5/Tables 1–4 27 public vaults 上 kNN 与 cascade 在 1–2 vs ≥10 的排序反转，另私有 corpus 的 occupancy=0 用不同 folder-disjoint 配置。只作 label support/样本层级的评估切片，不将桶内反转解释为增加目录内容的因果收益。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Query-aware handoff v1](https://arxiv.org/html/2612.16320v1#S3)

针对眼前问题压缩提高当前 F1 未必保存下一问题所需证据；§3 Fig 1 以 200 QASPER papers 的 current/held-out probe，控制同一原文与 word budgets，§4 extractive 选择缩小 gap 但绝对表现变低。是 handoff 源证据生命周期的问题，不推广到开放 agent world 或固定预算下最优压缩率。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Agent4FastVLM v1](https://arxiv.org/html/2612.16326v1#S4)

视觉减 token 和 FFN 剪枝单项满足质量不等组合满足，若超限用组合反馈成对补回容量，runtime/KV 继续真硬件验证。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Trans-KV v1](https://arxiv.org/html/2612.16389v1#S5)

Fig 1 在每模型配对上下文用等位宽 Walsh–Hadamard 比较块误差，方向因 checkpoint 而异，不能单独归因投影结构。§5 Tables 3–4 是另一组长上下文任务，按各自人口看预设效用边界，保守的六层分层下界未确认非劣。Table 6 未融合解码还可能更慢；不把两组样本、容量效益和部署吞吐合并。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [OPQSpec v1](https://arxiv.org/html/2612.16478v1#S4)

低比特 draft 的时间与被 target 接受的步数要联合记账，保护敏感子层并用 empirical pre-verify 减少被拒的浪费；Tables 2/4–8 分离 draft quantization、parallel verification、AR 与同 PEARL 的对照；7B→70B 固定 pipeline 5.76→6.48 accept，512 output 三任务 6.06× 最大值相对 AR，不是同 speculative baseline 增幅或全模型精度保证。具体受控条件、位置与不采用的范围见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)同题条目。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [ASIQ v1](https://arxiv.org/html/2612.16186v1)

uniform int 的离群点压低小权重分辨率，group scale 又破坏模拟累加；FeFET 存离散 scale、RRAM 存低位 mantissa，多阈值读与局部 shift 支持阵列内 per-weight scale。28 模型量化/器件模拟和 measured FeFET 特性不是端到端 silicon；5-bit 下 Qwen2.5-7B量化误差和 Qwen3-8B C4 PPL 的局部反证不能当吞吐/能耗/制造证据。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [HBFetch v1](https://arxiv.org/html/2612.17137v1#S5)

不把 HBF 读延迟隐藏等同计算访存变快；不可变专家数据从 HBF 短期迁入 HBM，并对 migration writes/前台 reads 做调度，KV 仍在 HBM。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [MemCtrl v1](https://arxiv.org/html/2612.16892v1#S4)

分别测不写、遗忘和暂不使用，且用 instruction-blind 参照扣除 unaffected utility 损失；Tables 1–2 同时测 recall/application，把操作是否执行和覆盖事实派生副本分开，六系统+两生产聊天产品。行为 recall 失败与系统看不见不等物理删除，conversational evaluator 也不提供 retention/合规保证。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Agent Contract Protocol v1](https://arxiv.org/html/2612.16953v1#S4)

传输完好无法证明工具结果语义正确；受控噪声实验分离 deterministic verifier、typed error 和状态 handle。Tables 2–3/Fig 4：移除 oracle FCR .000→.615，移除 typed errors 的损失是 TCR 而非假承诺率；APPS/InterCode-Spider/SWE-bench/TravelPlanner 只证明可机械验证的受测条件，不称 MCP 规范有漏洞、协议本身能给任意现实结果同样上界。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Nested Agent Policies v1](https://arxiv.org/html/2612.17087v1#S4)

执行树内相对位置/数据范围约束与任务完成是两条轴；SafeT 规约转 inline monitor，§4 Tables 4–7 分开 orchestrator-only、全员说明、详细 guardrail、完成及本地执行判据；所测四模型合成 workflow 的 16.6–60% 合规偏差不是现实漏洞证明，能拒绝已调停路径不表示 monitor 看得到所有访问或能验证任意信息传播。具体受控条件、位置与不采用的范围见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)同题条目。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Concordia Island v1](https://arxiv.org/html/2612.16981v1#S5)

§§4–5 在同一模拟城镇比较代理与决策规则。Table 1 的定性评定每格取十位角色；Fig 14 则按发生裁员事件后的子人群观察，不用同一分母。仿真规则会改变对变故的反应，可用于检验长期任务的评价设计，不可用来认证真实心理机制。早期仓库日志不等于这组比较的正式正文。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Search-Engine Bench v1](https://arxiv.org/html/2612.16984v1#S3)

Agent 在开发 validation 上有奖励反馈，不能用相同 queries 作搜索部署证明；47 tasks、14 配置、GPU 子集单 A100-SXM4 40GB、私有 held-out 独评与 Table 2/3 的失分类型。可执行件和有效处于质量/资源 tradeoff 是两指标，非遍及所有 RAG 或检索体系的能力排名。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [AgentOpt v0.2 release](https://github.com/AgentOptimizer/agentopt/releases/tag/v0.2.0)

原 10 月算法与同组离线实验已归档。v0.2.0 发行显示质量—费用前沿、独立的搜索和部署预算及可恢复的搜索状态；搜索 cap 是软约束，不属于逐调用路由或第三目标。 官方 release datetime `2026-12-11T04:58:11Z`：0.2.0 把原 package 的 single optimum 改为显式质量—费用候选接口，将评估预算与部署预算分开、支持 SQLite resume 并可停，仍不是逐 call routing，latency 不是官方 package multi-objective 第三目标；[当前文档](https://agentoptimizer.github.io/agentopt/) 明确 search cap 软约束且已在途调用或超过。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [RePrism v2](https://arxiv.org/html/2611.32545v2#S5)

本版新增 §3 的内化资格评估（Table 1）与 §3.3 proxy adapter 微基准。Table 5 是旧版 Table 2 的同一数据，不重收；代理适配器可用于运行时对照，不能替代真实任务质量或说明端到端普遍加速。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [DVBench v2](https://arxiv.org/html/2611.25066v2)

95 个任务及主结果不是新增；App I 定点扩写不同断言/时序/参考语义的误判证据，功能完成与覆盖可以分别出错，用同一组 95 任务不另计新验证。只留 `PLATFORM-EVALUATION-SYSTEM` Ch66 的 evaluator coding case，不引用涉及安全结构的具体输入/失效复现。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [When Constraints Backfire v2](https://arxiv.org/html/2606.21619v2#S5)

定点对照 v1/v2 §V/Tables IV–V，明确样本和语法约束完备性；旧极端数字已不适用。只在各自 synthesis/repair 条件讨论，不能从句法正确推功能正确。 查 `MODEL-SAMPLING` Ch20，不能延续旧极值为 v2 结论。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [CRE-Router v3](https://arxiv.org/html/2606.27457v3#S5)

由训练数据估出的根因不是 production 泛化，A100 per-model 1/2 卡及三个 verifiable benchmarks，强模型同样依赖 C/配置；`PLATFORM-GATEWAY` Ch62 仅报告模型池/预算条件。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Visual Query Trust / TARFuSE v2](https://arxiv.org/html/2601.20391v2)

确版 §5–6 和 Appendix A 区分目标排名、同图库竞争者及文本回退；生成后丢弃不能收回已付出的生成费。只报告给定图集/模型验证切片。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [Truffle v4](https://arxiv.org/html/2608.25735v4#S7)

v3 已有逐查询授权 payload、learned hash 和加密重排。v4 扩展 §7 与 Appendix D 的成对质量/成本对照，Table 5 从 NQ 抽样走向全查询，Table 6 另列候选数和隐私预算；被准许读原文与候选阶段泄漏是不同边界，不认证未测跨轮情形。

确版位置、对照与去重依据见[系统与实现证据](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

### [When Agent Responses Shape What Follows v1](https://arxiv.org/html/2612.17122v1#A7)

OpenReview 同题同作者记录的公开日为北京 12-08（10-03 是录用而非公开），旧正文已有 Agent 侧历史处理和训练对照。当前 arXiv v1 附录 G 单列既往有标记玩家发言的一组韩语离线回放，模型判词改变不证明玩家适应、在线效果或跨语言安全；不复述对抗细节。

确版位置、对照与去重依据见[独立补检证据](../_sources/daily-20261212/AUDIT_DELTA.md)。

### [ALSet：音频语言模型安全评价 v1](https://arxiv.org/html/2612.15578v1#S4)

确版 §§IV–VI：自然输出与单独结构化安全自报来自两次独立测量，输出发生变化不代表模型的内部风险判断发生变化；按缺测人口和有限人工校准设边界，不可外推生产安全。 它验证比较对象必须分责，不证明模型内部怎样判断，也不足以更新通用运行防护。

确版位置、对照与去重依据见[独立补检证据](../_sources/daily-20261212/AUDIT_DELTA.md)。

### [llama.cpp b13146～b13171](https://github.com/ggml-org/llama.cpp/releases/tag/b13171)

同一项目的三次确切公开包：图内 MoE cache 并未消除紧容量 miss 的开销；Vulkan f32 只扩展特定 indexer，设备仍需满足精确共享内存 gate；RPC 修复收窄远程支持面，不证明整体通道安全。只报告准确发行合同，未安装或做设备矩阵测量。

[原件、日期和条件](../_sources/daily-20261212/ARXIV_SYSTEMS.md)。

## 5. 缺口与下一步

以下为**本窗终态保留项**。可执行的本窗工作已验收。这些外部缺口不用于正面证据、Books 或无遗漏断言，收到下列材料时才定点重开。

- 2026-12-16 定点更正：[2612.16465v2](https://arxiv.org/abs/2612.16465v2)为作者整篇撤回。现从候选、评分和正面证据移除，未发现 Books 依赖；仅待正式重发才重开。

- [Google Research](https://research.google/pubs/) 与 [FAIR publications](https://ai.meta.com/research/publications/) 未得到可按目标日收口的论文列表；已分别核到当窗公开频道和具名证据，不等于研究目录查无遗漏。出现可核 12-11 编年的官方列表或具名作者原件时，只重开对应行。
- [Qwen Research](https://qwen.ai/research) 动态目录与 API 空响应不能作零命中；[Seed 中文论文目录](https://seed.bytedance.com/en/public_papers) 有后页却无首行，复点 cursor 20 和 40 仍无条目，英文对照结果不替代它；[MiMo 研究](https://mimo.xiaomi.com/)缺足以覆盖该日的可读研究编年。取得当日目录/作者原稿时只恢复各自受影响项，不重复可见发行。
- [腾讯混元暂停记录](../_sources/daily-20261204/DISCOVERY.md)：不访问、不换替代源；用户解除暂停后只恢复该日官方列表与必要正文。
- [ProvDOM v1](https://arxiv.org/abs/2612.15715v1)：较早 [OpenReview](https://openreview.net/forum?id=E4dyBlD5z7) 的公开记录已有同核心机制和主结果；旧版 PDF 回源仍失败。仅在可比较的旧版正文或确版新增防御证据可读时重开，不重计首发。
- [Anthropic Risk Report 更新](https://www.anthropic.com/news/risk-report-updates)公开日标 12-10，CMS 创建/修改落在北京 12-11、封面日期不能证明具体上架时点；未找到本窗独立勘误或实质修订。仅取得可界定首公开日的官方发行记录或带版号的实质改动时定点重开。
- 窗外不混入：[GPT-6.3 Astra 官方主发布](https://openai.com/index/introducing-gpt-6-3-astra/) 12-11 19:00Z 是北京时间 12-12；同链系统卡只有日标，没有独立更早公开的原件。留给真实时间窗，不纳入候选。
- 窗外恢复线索：[When Do Two Hops Suffice? 的公开论文](https://openreview.net/forum?id=7gjlGpGNEn)北京 10-03 已有同核心；11-19 的公开作者回复覆盖拟采用的等待状态与写读诊断。仅留对应原归属窗口的查漏线索，不在本日重收或写入 Ch17；本轮此前草拟的段落已撤回，未改动原书稿内容。
- [On-Policy Self Distillation As Automatisation](https://arxiv.org/html/2612.17319v1) 的[同题 OpenReview 公示](https://openreview.net/forum?id=6Birfvnqm0)为北京 10-03（官方 notes API 的 `readers:everyone`，`odate=2026-10-03T12:42:08.286Z`），已有答案特权条件、自采样、任务难度及信任继承结果；本窗未核到应另记的重要新证据。留原归属日的恢复线索，不按本窗首发计数或更新 Books。

## 6. 复核

复核者：独立语义复核 d12_audit；跨分片非作者复核 d12_org（系统）、d12_systems（模型）
结论：通过

原复核逐项核对 147 个拟入选家族的归属、证据边界与处置；原验收表中 132 个 arXiv ID 均见 12 份当窗官方列表，17 项确认只处理实质版本增量。复核另按机构、模型、系统、公告和排除理由分层看明确排除项：例如 EEG/材料任务、旧发行、单任务调参和客户案例之间并未共用一个理由；未声称阅尽所有目录行或复现实验。复核补回确认有反事实对照的素材，收紧 Trans-KV 与 Concordia 的分母、RePrism 与 Truffle 的真实版本差异，并核对两项在 OpenReview 已经公开的同核心材料没有留在当天候选。官方入口的剩余外部保留项见 §5。 2026-12-16 定点撤下一项作者整篇撤回，当前正式表为 146 家族，其中 131 个 arXiv ID；未重跑其他条目。

逐段回读 Ch23、25、45、56、81 的实稿、证据与相邻论证，确认共五个实际写入；Ch17 的原有内容不变。没有要求为每项发现制造章节增量。机械校验当时包括 V3 结构与状态、147 对候选/证据链接、五章链接与锚点、42 个窗口测试和 `git diff --check`；机械检查不能代替上述语义复核。
