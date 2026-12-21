# Daily Research — 2026-12-21

**规范：** V3
**窗口：** 2026-12-20 ～ 2026-12-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T09:14:47+08:00

## 1. 结论

本日最值得保留的是：模型 fallback 后，整轮价格不能按最终出答的模型倒推，而要逐次绑定实际服务配置与用量。该判断已写入 Ch70。其余材料提示另两条边界：CLI 已发布不等于配套运行器可取，工具已发送后收不到回执也不等于没有产生效果。

共 6 个材料家族：5 项同族重要修订定点深入、不重复评分，1 项按 5 分标准审阅。1 项整合、3 项已有覆盖、2 项仅报告；没有把 draft、发布包或作者局部测试等同生产可用。arXiv 未见本窗常规公告，来源限制见 §5。

## 2. 来源覆盖

只处理北京 12-20 全天；精确时钟换算为 UTC `[12-19 16:00, 12-20 16:00)`。周一不新建 Weekly，只在日频入口的明确项目或触发版本取必要的一手资料。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)到 12-18 监督研究→12-11 Astra，[RSS](https://openai.com/news/rss.xml)最新文章 12-18 11:30Z；[API changelog](https://developers.openai.com/api/docs/changelog)到 12-18 GPT-Live；Codex [alpha.10](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.10) `12-19T06:57:06Z` 与 [alpha.11](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.11) `12-20T16:39:37Z` 夹窗；[npm](https://registry.npmjs.org/@openai%2Fcodex)无同窗包，下一 .12 `22:38Z`。 | 已检查 | alpha.9 为 12-18 22:34Z 亦在窗前；不以 npm 无包否定 GitHub 版本。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)12-17 两项→12-15，[News](https://www.anthropic.com/news)12-18→12-16，[Engineering](https://www.anthropic.com/engineering)近端 11-25；[Platform](https://platform.claude.com/docs/en/release-notes/overview#december-18-2026)及 [Claude Code 发行](https://github.com/anthropics/claude-code/releases)，npm 核 v2.1.353。 | 已检查 | .353 在前窗，不把 News 动态页眉的 12-21 当新文章。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/)12-04→11-29；[DeepMind Blog](https://deepmind.google/blog/)近端 Helium→Live Duplex；[API](https://aistudio.google.com/docs/changelog#12-18-2026)至 12-18；[Google Research Blog](https://research.google/blog/)至 12-18 三项→12-16；[Pubs](https://research.google/pubs/)实读 1–15／11,924，只有年／团队／主题。 | 受阻 | 带日期入口和官方域具名补检无另一个本窗命中；Google Pubs 无逐日编年，不能据此断言该子集无遗漏。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)可见 9/25，最新 12-18 Glimmer→12-17 Voice→12-16 Video；[FAIR Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication)12-18 Corpus→11-12；[Engineering](https://engineering.fb.com/)12-14→12-10；Muse [release](https://github.com/meta-models/muse-inference/releases)和 PyPI 对齐 RC7。 | 已检查 | Corpus 与 Glimmer 原报告是旧事件；RC7 才是本窗差额。 |
| SRC-QWEN | 研究目录公开 [EN](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)／[ZH](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)各 42 项，`extra.date` 顶部 Qwen-SVG 12-10→Qwen4-Max 11-16；[GitHub 发行](https://github.com/QwenLM/qwen-code/releases)、npm 和 #21617、#21624 具名材料。 | 已检查 | SDK／CLI 合族；窗内 PR 与发布包分开。 |
| SRC-DEEPSEEK | [Research News](https://www.deepseek.com/news/)顶部 06-24；[API 更新](https://api-docs.deepseek.com/zh-cn/updates/)12-14→11-13；[Harness rc.4](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.3.0-rc.4)止于 12-17。 | 已检查 | 具名工程切片无窗内新增，不把组织搜索作完整编年。 |
| SRC-MOONSHOT | [Research](https://www.kimi.com/en/blog/)10-24→07-16、[平台](https://platform.kimi.com/blog)至 2025-11-07，[Kimi Code](https://github.com/MoonshotAI/kimi-code/releases)已核前窗 canary，[npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)无当窗发包；当日具名的工具／恢复 PR 见 §4。 | 已检查 | 只认相关 PR 已公开，不等于二进制已部署。 |
| SRC-TENCENT-HUNYUAN | [用户暂停记录](../_sources/daily-20261204/DISCOVERY.md)，本次不访问。 | 受阻 | 仅解除暂停后补当日 Research「全部」及必要原件。 |
| SRC-ZAI | [Research「所有」按时序](https://www.zhipuai.cn/zh/research)11-22→08-26、[发布说明](https://docs.z.ai/release-notes/new-released)到 08-26、[ZCode](https://zcode.z.ai/en/changelog)12-15→12-08。 | 已检查 | 所见 chart adapter、gift skill、catalog plugin 不改变本次核心机制。 |
| SRC-BYTEDANCE-SEED | [Models](https://seed.bytedance.com/en/blog_list/models?view_from=research)12-14→11-30、[Research Blog](https://seed.bytedance.com/en/blog_list/research?view_from=research)直接取有日期目录 07-07→2025、[Publications](https://seed.bytedance.com/en/public_papers)11-14→11-08；EdgeBench、VeOmni 具名 PR 定点。 | 已检查 | 项目提案不等于 merge 或发布。 |
| SRC-BAIDU-ERNIE | [全部研究](https://ernie.baidu.com/zh/research/)置顶 11-11，普通表 11-09→11-05；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE/releases)稳定发布止于 2025-06-30，所查活动近端越过窗口两侧。 | 已检查 | 只限官方可见列表与相关发布，不作历史全查。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)近端论文 06-29，博客首项[工具重复分析](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)09-27；[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases)最新 11-27。 | 已检查 | 目录置顶与普通社区关注不作新技术发布。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)／[中文技术博客](https://www.minimax.cn/blog)最新非置顶 12-16，[Agent Tech](https://code.minimax.io/docs/techblog)至 11-05，[Code changelog](https://code.minimax.io/docs/changelog)桌面至 12-15；[OpenAgentCore v0.26](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.26.0)与确版比较。 | 已检查 | 只取可重查的实际运行差额，不把安装说明、UI 卡片或 CI 当贡献。 |
| SRC-ARXIV | [官方排程](https://info.arxiv.org/help/availability.html#announcement-schedule)及[假日公告](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)；直接核 12 个注册类别的 [RSS](https://rss.arxiv.org/rss/cs.CL) `cs.{CL,LG,DC,AI,CV,RO,AR,PL,OS,PF,IR,MA}`，均为有效 12-20 feed、各 0 条；[cs.CL 官榜](https://arxiv.org/list/cs.CL/new?show=2000)仍为标识 12-18 的 89 New／53 Cross／50 Replacement。 | 已检查 | 本窗对应周六 11:00～周日 11:00 EST；下一常规公告 Sun 20:00 EST 即北京 12-21 09:00，落后窗。不把 RSS 构建时刻当发布时间，未发现本窗例外。 |

具名工程补检只把公开正文、日期、确版 diff 或测试可以支持的增量收入。未翻逐页宽搜索、未把普通修复或此前公开且无独立增量的 merge 全部入池；MCP 只采用 Kimi PR 中确切客户端行为，不声称协议本身有新发布。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Muse Inference Glimmer v0.1.0rc7](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc7) | 2026-12-20 | 同族重要修订，不重复评分；同模型名仍分别受入口默认值、后端可取工件与固定下载快照约束 | 深入完成 | 仅报告：Ch49、Ch59；确版可用边界，不改变通用设计 |
| [Qwen Code v0.30.8／两项主分支改动](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.8) | 2026-12-20 | 同族重要修订，不重复评分；配套运行器、旧状态兼容和尝试进展及回退证据须分别验 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 工件与 schema 兼容](../../../../books/part-07-agent/84-agent-platform.md#releasecanary-与-rollback)；主分支局部机制仅报告 |
| [Kimi Code 工具与恢复差额](https://github.com/MoonshotAI/kimi-code/pull/6661) | 2026-12-20 | 同族重要修订，不重复评分；连接后重发资格、恢复时事件折叠顺序及编辑所有权不能从界面状态推得 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 重试与幂等](../../../../books/part-07-agent/78-tool-calling.md#retryidempotency-与-exactly-once-幻觉)、`AGENT-CONTEXT` [Ch75 压缩提交](../../../../books/part-07-agent/75-context.md#compaction-从-blocking-rewrite-演进为带-commit-的后台状态转换)、`AGENT-PLATFORM` [Ch84 权威执行日志](../../../../books/part-07-agent/84-agent-platform.md#长任务恢复依赖-event-log而不是-transcript) |
| [VeOmni Qwen3-VLM FSDP2＋PP 规划草案](https://github.com/ByteDance-Seed/VeOmni/pull/1671) | 2026-12-20 | 把视觉注入模块的状态所有权显式纳入 stage 切分，以一阶段偏重换更窄的跨 stage 接口；2+2+1=5 | 标准完成 | 仅报告：Ch38，有规划器和 CPU 结构检查，未验证实际流水线 |
| [EdgeBench Lean reference 纠正提案](https://github.com/ByteDance-Seed/EdgeBench/pull/70) | 2026-12-20 | 同族重要修订，不重复评分；固定提交和 grader，改变任务规范仍会改变评测结果 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 reference artifact](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先验证-benchmark-的-reference-artifact再比较-agent) |
| [OpenAgentCore v0.26.0](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.26.0) | 2026-12-20 | 同族重要修订，不重复评分；把每次模型调用的实际配置归给成本账本，分开一次 sandbox 启动时限与整个 claim | 深入完成 | 整合：`PLATFORM-COST` [Ch70 多模型的调用级计价](../../../../books/part-06-ai-infrastructure/70-cost.md#agent-trajectory-的-token-数必须折算为-state-dependent-work)；sandbox 分支仅报告 |

## 4. 证据与知识整合

### [Muse Inference Glimmer v0.1.0rc7](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc7)

[PyPI 确版](https://pypi.org/pypi/muse-inference/0.1.0rc7/json)首个包 12-19 16:18:51Z；[GitHub 发布原字段](https://api.github.com/repos/meta-models/muse-inference/releases/tags/v0.1.0rc7)16:30:05Z，ROCm 10.0 wheel 后于 21:24Z 上传，均落本窗。相对 [RC6](../20/README.md#4-证据与知识整合)，[#85](https://github.com/meta-models/muse-inference/pull/85)只新增 Metal、CUDA 的显式选用图像版本，平台默认仍是纯文本；[确版模型目录](https://github.com/meta-models/muse-inference/blob/v0.1.0rc7/models.yaml)将能力、权重制品和后端前提一起声明。ROCm 已在 RC5 声明带视觉的默认模型，但 RC6 无 ROCm wheel；RC7 实际补齐 wheel，才把 [#87 的修复](https://github.com/meta-models/muse-inference/pull/87)交付到这一路包。新拉取时解析一次 `main` 快照后做文件校验，不从失效的固定 revision 取件；不重复把 RC6 的校验当新机制。支持工件可取及选择范围，不证明已装旧缓存自动升级、GPU 可执行或者性能；未安装或复跑，Ch49、Ch59 不改。

### [Qwen Code v0.30.8／两项主分支改动](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.8)

[GitHub 发行](https://api.github.com/repos/QwenLM/qwen-code/releases/tags/v0.30.8) `12-19T23:28:41Z`，[npm 同版](https://registry.npmjs.org/@qwen-code%2Fqwen-code) `23:49:45.619Z`；同日 [SDK v0.1.58](https://github.com/QwenLM/qwen-code/releases/tag/sdk-typescript-v0.1.58)捆绑该 CLI，不再计一项。官方版本告警和 [#21542](https://github.com/QwenLM/qwen-code/issues/21542)注明 Managed server 的发布任务未交付同版 JAR，已发布 CLI 不能靠正常下载进入该路径；即使提供内部运行器，[#21543](https://github.com/QwenLM/qwen-code/issues/21543)还指出已有早期 Managed 本地库的 Flyway baseline checksum 不兼容，并且旧工作区的 marker 与新建状态须分别处理。重置不等于迁移，也没有证明历史记录可无损接续。此处只采用 Managed 路径的已知问题，不泛化到普通 CLI、所有数据库或跨平台兼容。v0.30.9 在本窗之外，未提前计入修复或 worker pool。Ch84 已分开可执行工件与状态迁移，保留同产品的本次新增失败证据，不重写书稿。

同日另有两项首次公开并合入主分支，不是 v0.30.8 的发布内容。12-20 [#21617](https://github.com/QwenLM/qwen-code/pull/21617) 09:18Z 起，以整轮工具结果比对无进展，等价的路径或结果、运行提醒不单独重置，新的证据或真实用户输入才会走重置分支。连续触发后仅在输入可容纳时给一次不带工具的收尾机会；空回答或再次发工具归为 loop detected，仍与上游错误／取消分开，不能代表任务完成。[#21624](https://github.com/QwenLM/qwen-code/pull/21624) 09:58Z 起，只对本地 classic CLI 中有前／后状态证据、可唯一定位的改动做反向补丁，尽量保留可分离的后来编辑；重核失败、历史不足或改动重叠时拒绝工作区回退，允许仅回退对话。局部测试不证明多文件原子撤销或其他执行引擎一致。两项在 Ch81 [恢复点对齐](../../../../books/part-07-agent/81-workflow.md#context-与-environment-必须在同一恢复点对齐)及 Ch84 的停止控制框架下仅报告具体实现。

### [Kimi Code 工具与恢复差额](https://github.com/MoonshotAI/kimi-code/pull/6661)

本窗同一项目的具名 PR，不等于已随公开二进制发布。[#6651](https://github.com/MoonshotAI/kimi-code/pull/6651)在 12-20 10:15Z 首开，解决收到无法解析的响应时的协议错误分类及不重发；[#6661](https://github.com/MoonshotAI/kimi-code/pull/6661)在 13:40Z 首开，补上发送后失联／超时的未知状态，明确发送前断连仍可重连，明确收到 session expired 拒绝可恢复。作者在模拟服务中对照：接受请求后丢响应，客户端不能区分远端已写和未写；停止自动重发可少一次重复写风险，也会让一部分原来靠重试成功的调用不再自动完成。客户端传输与受控测试支持该重试边界，不支持 exactly-once；重新发起仍需当前授权和外部对账。

[#6660](https://github.com/MoonshotAI/kimi-code/pull/6660)在 13:10Z 首开：中断后恢复 compaction 前先折叠缓冲工具结果与跟进，保留旧 open-frame 切点和原记录的回复，不以重调工具补旧事件。[#6635](https://github.com/MoonshotAI/kimi-code/pull/6635)在 02:52Z 首开：占用期间只读预览，编辑前取新租约并重载，回执前 flush；本地文件系统与真实 SDK 的受控测试，不是跨主机的单写证明。另以 [#6656](https://github.com/MoonshotAI/kimi-code/pull/6656)对照 ACP 进程退出时的滑动快照与最后读尽，未被观察的内容不会凭重叠推断恢复。Ch75、Ch78、Ch84 已分别承载压缩提交、未知外部结果、执行者与展示分工；不为局部修复复制机制。

### [VeOmni Qwen3-VLM FSDP2＋PP 规划草案](https://github.com/ByteDance-Seed/VeOmni/pull/1671)

公开 draft 12-20 15:14:46Z；提交 `d9374b1` 让 Qwen3-VL、Qwen3-VL-MoE、Omni Thinker 的参数按原模块路径落到唯一 stage。把 encoder 与全部 DeepStack 注入放 stage 0，拟令边界只传 decoder hidden state，而不把注入特征逐 stage 移交；代价是首段偏重，视频负载尤其需实测。作者在 macOS arm64 CPU、PyTorch 2.11.0／Transformers 5.24.1 的 7 个规划测试只证模块归属；既有 12 个 Qwen3 检查中相同 2 个 bitwise 检查在基线也失败。`VLMTrainer` 实际仍限 `pp_size=1`，未运行 GPipe/1F1B、跨 stage 通信、梯度等价、checkpoint resume 或 GPU/NPU 吞吐。只作 Ch38 的规划实例，等实际训练对照再判断是否落书。

### [EdgeBench Lean reference 纠正提案](https://github.com/ByteDance-Seed/EdgeBench/pull/70)

[#31](https://github.com/ByteDance-Seed/EdgeBench/issues/31)已在 10-22 UTC 报告两条不可证的旧规范；本窗 08:07:58Z 的 #70 新增可读的任务修订与配对评分，不宣称首次发现或已正式发布。拟同步更改 starter 与 judge reference（任务 1.0.0→1.1.0），不改 grader。三份固定提交逐一在同一对应 E2B worker 上配对试验（8 vCPU、8 GiB）：S 与 T 仍为 0、26，A 在 2901 个修复目标中 1→3，原因是新 reference 才承认两个修正后的命题。这不是模型变强；作者没有重评历史 runs，另两条已知问题未改。**窗后状态：** 提案于 12-20 18:14Z 关闭而未合并，因此只收局部对照，不视为正式采用。保留 [7 月首公开隔离](../../07/08/README.md#5-缺口与下一步)；Ch66 已要求先验 reference，再比较模型或 Agent。

### [OpenAgentCore v0.26.0](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.26.0)

[确版差额](https://github.com/MiniMax-AI/OpenAgentCore/compare/v0.25.0...v0.26.0)，GitHub release `12-19T20:14:52Z`；前版已引入本轮 fallback，不重计。[#1075](https://github.com/MiniMax-AI/OpenAgentCore/pull/1075)传实际提供服务的模型配置别名；[#1077](https://github.com/MiniMax-AI/OpenAgentCore/pull/1077)按请求事件分模型折叠 token，把 list cost 及内部 cost cap 共用的估算归到相应费率。没有别名的旧事件仍按会话模型价，已知别名缺费率时亦用回退估价并列警告；会话模型价也缺失时 list cost 为空。新建／修改成本限额会检查可达模型的报价，不代表真实供应商账单或绝不超预算。未执行计费回放。此处的知识增量是切换模型后不能再由会话名或最终模型价格代理所有调用。

已将实际配置归价与估价边界写入 [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#agent-trajectory-的-token-数必须折算为-state-dependent-work)，保持 Ch69 负责采集、Ch84 负责路由，未把内部标价改写成通用成本上限。另 [#1079](https://github.com/MiniMax-AI/OpenAgentCore/pull/1079)让一次 sandbox Create 用单独的子期限，非终态失败可在总启动预算和尝试上限内保留 claim 并原地重试；[#1078](https://github.com/MiniMax-AI/OpenAgentCore/pull/1078)令复用 sandbox 的新 worker 立即发第一次 heartbeat，而不是在下个周期才证明存在。收到 heartbeat 只说明特定 worker 可见，不是目标工具已经可用或旧执行者安全退出；超出预算仍失败。对账、资源占用与外部效果仍需独立判断。只作 Ch84 的实装例，不泛化具体重试参数。

## 5. 缺口与下一步

- 本窗终态保留项：混元按用户暂停，不走替代入口，解除后只补 §2 对应行和具名增量。Google Research publications 主要按年份展示，精确当窗的可复查论文编年未取到；官方博客、API、DeepMind 和具名补检已单列。取得带日期的同一官方论文原件／公告或同期日级归档时定点重开。两项不用于正面证据、不进入 Books、不支撑无遗漏判断。
- 准入反例：Qwen 的 .30.9 及其 worker pool、Codex alpha.12/.13 皆落后窗；旧 Claude 和早期 Glimmer 不重计；ZCode 普通插件、MiniMax 卡片显示／CI 同批但不改变实际运行合同。官方假日安排没有北京 12-20 的常规 arXiv 公告，未重读 12-18 原榜已在前窗处理的全文。

## 6. 复核

复核者：`daily21_audit`

结论：通过

非作者检查 14 个到期源的窗口和停止依据，独立复取 12 个有效 arXiv RSS 并对读官方排程；逐家族核对 6 项的日期、贡献、确版证据与 Books 处置，写后复核 Ch70 实际段落及前后语义。复核修正了 Codex 中间版的两侧日期、Kimi 停止重发的可用性代价及 ACP 退出范围、EdgeBench 窗后的关闭未合并状态；抽检普通插件／CI 和具名旧版及窗外排除。Google Pubs 编年缺口与混元暂停不作正面证据。本次不运行模型、安装发行或复现实验；V3 与窗口测试不替代前述核查。
