# Daily Research — 2026-11-23

**规范：** V3
**窗口：** 2026-11-22 ～ 2026-11-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T09:15:48+08:00

## 1. 结论

OpenAI 的固定留出集能提供纵向训练读数，但不能设跨实验室阈值。几项工程纠错明确了原机制的条件：工具结果落盘之后仍须保住恢复入口；训练算子的异步寿命、配置参数和数值对照都要绑定实际执行路径；Agent 记忆的隐私约束须在采集与召回各自的入口生效。共 6 个独立家族：1 项标准审阅、5 项因明确纠错或重要修订定点深入。1 项已有书稿覆盖，5 项仅报告；没有更改 Books。

## 2. 来源覆盖

窗口为北京时间 11 月 22 日自然日，等价于 UTC `2026-11-21T16:00:00Z ≤ t < 2026-11-22T16:00:00Z`；只用于核对事件归属。只查每日来源及实际触发的按需入口，不重扫每周来源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 不是全量日期目录；[官方新闻列表](https://openai.com/news/?display=list)和 [RSS](https://openai.com/news/rss.xml)首项均为 11-22 的 Perplexity，下一事件是 11-20；正文及脚注支撑 1 家族。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 最近卡片 11-17、11-16、11-13；[News](https://www.anthropic.com/news) 日期列表首项 11-20，Engineering 11-13，[平台更新](https://platform.claude.com/docs/en/release-notes/overview) 11-17 后接 11-16。相关最近条均早于窗口。 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/) 首屏近期模型与研究卡片回原文核到 11-18 的 Neon、Genie 4，之后及前版无当窗命中；[Google Research 11 月目录](https://research.google/blog/2026/11/) 7 则最新 11-20，[Gemini API 更新](https://ai.google.dev/gemini-api/docs/changelog) 近条目 11-19、11-18。[Publications](https://research.google/pubs/) 日期只按年，抽近项 Muir、VISTA、Statistical Evaluability 回原论文均窗外。 | 已检查 | 只证实际日期化切片；年度论文索引不能证明当天零论文。 |
| SRC-META-AI | [Research](https://research.meta.ai/) Latest 最新 Muse Ember 11-09；[十一月新闻](https://about.fb.com/news/2026/11/) 首屏 11-20 后接 11-19；[FAIR 论文目录](https://ai.meta.com/results/?content_types%5B0%5D=publication) 前两页近期卡片核至 10 月中旬并见旧材料混排。Unbundling 原文显示 11-13，列表 11-12，均窗外。 | 已检查 | 论文目录并非全局日期顺序；不宣称完整日批次。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/) 跟随重定向核双语文章索引各 41 条，日期最新 11-16；[Qwen Code Releases](https://github.com/QwenLM/qwen-code/releases) 首屏核过上一稳定版之后三件当窗发布工件，归为 v0.28.4 一个家族。 | 已检查 | 未扩扫限流的普通 commit 列表；发布页及具名 PR 可用。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)新闻上沿 09-10，[Research 目录](https://www.deepseek.com/news/)上沿 06-24，[API 更新](https://api-docs.deepseek.com/updates/)上沿 11-13；不展开更旧条。 | 已检查 | 无 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)及更新记录先到 2025-11-07/06；[Kimi Blog](https://www.kimi.com/blog/)上沿 10-24；[组织仓库](https://api.github.com/orgs/MoonshotAI/repos?sort=pushed&direction=desc&per_page=5)首五仅 kimi-code 进入当窗，[发布页](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=20)回查至 11-18。11-22 canary 与前一 canary 同源 `83e4dde`，为重复构建；当窗主支菜单动画不改变系统机制。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 遵守用户既有停止要求，未访问官网、GitHub 或替代入口。 | 受阻 | 仅用户明确解除后重开；不作零命中或覆盖判断。 |
| SRC-ZAI | [Research 全部](https://www.zhipuai.cn/zh/research)及[发布说明](https://docs.z.ai/release-notes/new-released)上沿均为 08-26；[组织仓库](https://api.github.com/orgs/zai-org/repos?sort=pushed&direction=desc&per_page=5)最新 11-20 zcode-plugins 无 tag，ZCode 最新发布 11-16。 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)及 5 个主题目录首屏上沿不晚于 11-09；[论文目录](https://seed.bytedance.com/en/public_papers)按日期首 1–20／278，上沿 10-25，无需读旧页。[GitHub](https://api.github.com/orgs/ByteDance-Seed/repos?sort=pushed&direction=desc&per_page=5)首五只有 VeOmni 有相关当窗活动，下一仓 11-20；[仓库活动](https://github.com/ByteDance-Seed/VeOmni/activity)与具名 PR 支持 3 个草案修订家族，无同窗正式 release 或默认分支 commit。 | 已检查 | 分支公开纠错不是默认分支合入；不按聚合 `pushed_at` 推断发布。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)可见日期上沿 11-11，[Research](https://ernie.baidu.com/research/)上沿 11-09，[ERNIE Releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=5)仅 2025-06-30。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/) Paper 上沿 06-29，首个未标日期的博客回[原文](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)为 09-27；[组织](https://api.github.com/orgs/XiaomiMiMo/repos?sort=pushed&direction=desc&per_page=5)最新 MiMo-Code push 是上一自然日，[Releases](https://github.com/XiaomiMiMo/MiMo-Code/releases)上沿 11-13。 | 已检查 | 未逐篇打开位置更旧的无日期卡片，不作全量目录零结论。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)及[中文](https://www.minimax.cn/blog)首屏各 16 卡，日期上沿 11-20；[Agent Tech Blog](https://code.minimax.io/docs/techblog)上沿 11-05，[组织仓库](https://api.github.com/orgs/MiniMax-AI/repos?sort=pushed&direction=desc&per_page=5)最新 11-20，新 Research 仓无 release；未见当窗条。 | 已检查 | 无 |
| SRC-ARXIV | [公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)及[状态页](https://status.arxiv.org/)核到本窗没有常规公告批次。核 [CL](https://arxiv.org/catchup/cs.CL/2026-11-22)、[AI](https://arxiv.org/catchup/cs.AI/2026-11-22)、[LG](https://arxiv.org/catchup/cs.LG/2026-11-22)、[DC](https://arxiv.org/catchup/cs.DC/2026-11-22)、[CV](https://arxiv.org/catchup/cs.CV/2026-11-22)、[RO](https://arxiv.org/catchup/cs.RO/2026-11-22)、[AR](https://arxiv.org/catchup/cs.AR/2026-11-22)、[PL](https://arxiv.org/catchup/cs.PL/2026-11-22)、[OS](https://arxiv.org/catchup/cs.OS/2026-11-22)、[PF](https://arxiv.org/catchup/cs.PF/2026-11-22)、[IR](https://arxiv.org/catchup/cs.IR/2026-11-22)、[MA](https://arxiv.org/catchup/cs.MA/2026-11-22)，12 个官方页均显示 0 entries。上一常规公告为北京时间 11-20 09:00，下一常规排程为 11-23 09:00，均不入窗。 | 已检查 | 只说明约定分类无本窗常规公告，不以作者提交日替代公开日，不排除其他渠道首发。 |
| 表外：[MemHub](https://github.com/shibing624/memhub/releases/tag/v0.2.5) | 只定点核版本 `v0.2.5` 的公开时间、采集与召回说明、对应 tag 的实现和测试，1 家族。 | 已检查 | 不外推其他版本与未检查宿主。 |

明确排除：[VeOmni #1486](https://github.com/ByteDance-Seed/VeOmni/pull/1486) 的[较早同日修订 `4a49542`](https://github.com/ByteDance-Seed/VeOmni/commit/4a49542ee)纠正同一个模块在模块级 build 已编译、进入组合 wrap 后又编译而导致的启动失败；当前头 [ `4da9b1c`](https://github.com/ByteDance-Seed/VeOmni/commit/4da9b1cc4f2f1e4ed7523fe45e0cebc38a8ce626)是对这条既定单一编译责任的测试桩，不是另一个实现修复。两次改动不改变编译作用域、语义或成本的设计选择，作为局部回归记录而不另立候选；[后续审查](https://github.com/ByteDance-Seed/VeOmni/pull/1486#pullrequestreview-6011555829)指出的混合 DDP/FSDP2 与非 CUDA 条件仍未闭，未用于证明修复或通用可用性。辅助核对只查看已知相关作者项目 AutoMaster、MemFolder 的最近发布/原活动，以及官方会议日历，没有证据触发对应的整站扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/) | 2026-11-22 | 固定内部留出集提供跨代预训练观测；即使该读数有连续性，能力与安全仍需独立测量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [第 28 章「Perplexity 能回答什么」](../../../../books/part-04-training-system/28-pretraining.md#perplexity-能回答什么) |
| [Qwen Code v0.28.4](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.4) | 2026-11-22 | 生产者的结构化恢复句柄优先于易变展示文本；临时 Runtime 私有目录的建立移到进程实际启动处；2 + 2 + 2 = 6 | 深入完成 | 仅报告：稳定版交付纠错，不把具体实现提升为通用保证。 |
| [VeOmni #1452：activation offload 公开草案修订](https://github.com/ByteDance-Seed/VeOmni/commit/09c11afe2753a03c13996542a366cb713a21c9bb) | 2026-11-22 | 有效的延迟释放依赖底层分配器拥有 storage；遇到写时复制则保留主机端完成等待。PR 首公开为 11-11，本窗只审重要修订，不重复评分。 | 深入完成 | 仅报告：未合入的实现约束，不作框架级保证。 |
| [VeOmni #1492：DeepGEMM 数值对照和激活条件纠错](https://github.com/ByteDance-Seed/VeOmni/commit/662b55bb086c79c253f1994c1f3e54f8548197d9) | 2026-11-22 | FP8 前向与梯度参考不等价；精确限制 gated/routed 激活并重新说明对照范围。PR 11-21 已公开，本窗只审重要修订，不重复评分。 | 深入完成 | 仅报告：未合入文档/测试修订，没有硬件实测支持。 |
| [VeOmni #1472：按实际选定的实现合并算子参数](https://github.com/ByteDance-Seed/VeOmni/commit/b891f99520781c3e4ec75c2f336ccc9b4b10ca39) | 2026-11-22 | 先解析 host 缺省实现，再决定按同一实现合并参数还是切换后重新开始；本窗只审已有 PR 的重要修订，不重复评分。 | 深入完成 | 仅报告：限现有草案的配置正确性，不当作通用支持声明。 |
| [MemHub v0.2.5](https://github.com/shibing624/memhub/releases/tag/v0.2.5) | 2026-11-22 | 全私密用户轮次在采集层丢弃；项目退出约束同时挡住持久写入和官方召回，不能只在展示时脱敏；2 + 2 + 2 = 6 | 深入完成 | 仅报告：限版本与宿主，未证明新增长期治理机制。 |

## 4. 证据与知识整合

### [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/)

作者用下一 token 的平均交叉熵（对数 PPL，见脚注 2）读出预训练基座的预测表现。脚注 3 明确图中数据来自固定的内部代码库留出快照；这是多代模型在同一观测对象上的作者披露，不是公开可复现实验。固定快照减少评估对象变化造成的混淆，但不等于 tokenizer、mask、样本规模、训练配方或测量误差均已披露。脚注 4 还解释了为什么代码分布上的预测表现不能代表早期模型的通用能力；正文明确说这种读数不直接回答具体任务，不能覆盖推理策略或后训练带来的行为变化。

原图本身也不是逐次发布单调下降：同一内部快照上，GPT‑4.5 是 0.876，后列 GPT‑4.1/o3 组是 0.902；这些是原图的对数 PPL，不是下游分数。可复用的边界是：先保持观测对象及计量协议可比，用损失趋势回答预训练读数怎样变化，再用独立任务测量回答能力或放行问题。原文没有分离算力、数据、训练配方的因果贡献，也没有验证通用能力阈值、跨机构同尺度或发布/安全门，相关建议仍是作者提案。第 28 章同节已要求固定 tokenizer、语料与 loss mask，并将事实、代码执行、安全和指令任务评估分开；没有需要新增的机制。没有采用原文的预测阈值或安全能力外推。

### [Qwen Code v0.28.4](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.4)

稳定版公开 `2026-11-22T12:04:21Z`；同日 Desktop 构建与 11-21 `22:28:14Z`（北京时间 11-22）的 [nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.3-nightly.20261121.56ef346859) 是同一家族的相关工件，不另计三项。只收本版交付后的纠错，不把 PR 创建或早期讨论改记成当天。

[持久工具结果修复 #17875](https://github.com/QwenLM/qwen-code/pull/17875)说明，文件已保存并不等于模型能再找到它：不同生产者的可见占位文本不一致，按文字区分占位符的微压缩会擦掉到文件的唯一入口。运行中先依据非空的生产者 `persistedOutputFiles` 元数据保留该项；JSON 恢复时不可枚举字段会丢失，所以继续保留能识别的文本退路。作者定向回归对照生产者格式、JSON 回放、空元数据与普通输出；本轮未运行，不证明任意持久资产能恢复。另一个[启动边界修复 #17964](https://github.com/QwenLM/qwen-code/pull/17964)把临时状态目录的创建从 provider 构造移到 worker spawn：未启动不先写目录；POSIX 上新建目录限 owner，既有目录不在此分支重设权限，其他平台不套用 POSIX 结论。

[第 75 章](../../../../books/part-07-agent/75-context.md)已有压缩视图与原始工件引用分离；[第 84 章](../../../../books/part-07-agent/84-agent-platform.md)以 Runtime 生命周期与权限边界承载后一问题。本次是版本具体的兼容/正确性修复，不在通用 Books 里列厂商内部接口。

### [VeOmni #1452：activation offload 公开草案修订](https://github.com/ByteDance-Seed/VeOmni/commit/09c11afe2753a03c13996542a366cb713a21c9bb)

[PR](https://github.com/ByteDance-Seed/VeOmni/pull/1452) 11-11 已公开，[仓库事件](https://api.github.com/repos/ByteDance-Seed/VeOmni/events?per_page=30)记录 11-22 `05:22:54Z` 的分支 push `09c11af`。从设备向 host 发起异步拷贝后，只在 native caching allocator 能保留源 storage 时，才可用 `record_stream` 把释放延到拷贝完成。该次修订纠正的反例是写时复制（COW）storage：虽可报告 `resizable() == True`，却包装了 deleter，不能据此推断 allocator 能追踪其寿命。

再对照同窗[公开 CI 事件](https://github.com/ByteDance-Seed/VeOmni/actions/runs/44993794202)绑定的[精确源码 `ffec668`](https://github.com/ByteDance-Seed/VeOmni/blob/ffec6687f895e96376de22fa9ce34e72794bf08f/veomni/distributed/async_offload.py#L258-L375)：兼容路径才注册 `record_stream`；不支持延迟释放时，正常脱离和仍在 D2H 的放弃路径都先等待 event。COW 判断依赖私有 API，缺少该 API 时不能推断可以拦住所有这种 storage。源 storage 的生存期与目的端 pinned buffer 的复用是两笔独立责任：后者等待发生在池锁外。[定向测试](https://github.com/ByteDance-Seed/VeOmni/blob/ffec6687f895e96376de22fa9ce34e72794bf08f/tests/distributed/test_async_offload_unit.py)覆盖 guard、放弃路径和 buffer 池的合成事件；本次未运行，CI 时间只证当窗版本公开，不视作 GPU 复现。

代价是在保守回退时等待完成、可能失去重叠；当前是未合入草案，无部署结果或吞吐证据。[第 39 章](../../../../books/part-04-training-system/39-zero.md#offload-把状态放到更慢层级)已有以搬运完成时间而非提交时间决定 buffer 复用的规则；本次只记录这版 COW/allocator 的纠错，不把私有判断接口写成通用合同。

### [VeOmni #1492：DeepGEMM 数值对照和激活条件纠错](https://github.com/ByteDance-Seed/VeOmni/commit/662b55bb086c79c253f1994c1f3e54f8548197d9)

[仓库 Activity](https://github.com/ByteDance-Seed/VeOmni/activity)与 [PR 时间线](https://github.com/ByteDance-Seed/VeOmni/pull/1492)在 11-22 08:40 UTC 把公开 push 绑定到 `662b55b`。该 PR 堆叠在 #1472 上，问题是各算子行实际可运行的配置和如何验数值，不是[上一日报的 #1480](../22/README.md#4-证据与知识整合)中已合入的 routed experts/EP 修复，也不是 #1472 的配置合成。此精确修订只改文档与 Python 静态契约测试：gated MLP 与 routed experts 只支持 `silu` 和同义 `swish`，不能把 GELU 算入路径；dense `linear` 无此激活参数。

[精确测试](https://github.com/ByteDance-Seed/VeOmni/blob/662b55bb086c79c253f1994c1f3e54f8548197d9/tests/ops/moe_experts/test_deepgemm.py#L663)用独立重新量化的参考核 FP8 前向，用 BF16 参考单独核输入/权重梯度；gated 前向参照配置了 clamp，但没有断言样本实际触发截断，其 BF16 autocast 梯度对照则是无 clamp 分支。这些对照不足以单独归因量化和算子融合各造成多少误差，也不能用无 clamp 对照验证 clamp 的反向。作者披露 SM80 跳过硬件相关用例，未给出 SM90/SM100 对应运行证据。[第 40 章](../../../../books/part-04-training-system/40-megatron.md#低精度数据流不能只传-fp8-字节)已区分前向、两种梯度及各自精度与布局责任；这里只保留草案支持和对照条件，不把工具链测试当训练收敛结论。

### [VeOmni #1472：按实际选定的实现合并算子参数](https://github.com/ByteDance-Seed/VeOmni/commit/b891f99520781c3e4ec75c2f336ccc9b4b10ca39)

[仓库 Activity](https://github.com/ByteDance-Seed/VeOmni/activity)记录 11-22 `09:11:46Z` 公开 push 到 `b891f99`，[PR](https://github.com/ByteDance-Seed/VeOmni/pull/1472)仍未合入。[registry 实现](https://github.com/ByteDance-Seed/VeOmni/blob/b891f99520781c3e4ec75c2f336ccc9b4b10ca39/veomni/ops/registry.py#L424)先把 `name=None` 解析为当前 host 缺省行；override 指向同一行才合并旧参数，切换实现时不把已选算子行的精度等参数带过去，未命中位置维持原选择。这里修的是缺省声明与实际执行对象不同造成的配置泄漏，不改变 #1492 的量化参考。合并语义只能在具体 host/算子表下判断，定向测试源码不证明部署或跨设备性能。[第 40 章](../../../../books/part-04-training-system/40-megatron.md#低精度数据流不能只传-fp8-字节)已要求格式和实际消费者一同核验；暂不跨版本把该内部 registry 行为写为稳定设计保证。

### [MemHub v0.2.5](https://github.com/shibing624/memhub/releases/tag/v0.2.5)

[官方 release API](https://api.github.com/repos/shibing624/memhub/releases/tags/v0.2.5) 给出 `published_at=2026-11-22T09:24:09Z`；[tag](https://api.github.com/repos/shibing624/memhub/git/ref/tags/v0.2.5) 指向 `1efcdb4`。在 [redact.py](https://github.com/shibing624/memhub/blob/v0.2.5/memhub/hub/redact.py#L148-L165) 中，有非空用户文字且移除私密片段后全部为空，才将整轮视为全私密；[混合轮次](https://github.com/shibing624/memhub/blob/v0.2.5/memhub/hub/redact.py#L309-L316)仍保留非私密片段，因此不能保证回复不复述私密内容。在 [Core 写入入口](https://github.com/shibing624/memhub/blob/v0.2.5/memhub/hub/server.py#L663-L709)，全私密轮次和退出项目在持久队列前被拒；[主召回入口](https://github.com/shibing624/memhub/blob/v0.2.5/memhub/hub/server.py#L847-L857)另对退出项目返回空结果。[扫描代码](https://github.com/shibing624/memhub/blob/v0.2.5/memhub/hub/sources.py#L1526-L1553)还推进被排除项目的游标，不把退出期间待扫事件留给后续自动回填。发布说明中的后台/子会话过滤依赖宿主给出的来源标记，不能推广到缺失标记的宿主。与行为对应的[测试样例](https://github.com/shibing624/memhub/blob/v0.2.5/tests/test_memhub.py#L3830)已核源码，未运行。

旧的片段脱敏可保住一轮的可用上下文；当整轮输入被明确标为私密时，仍保存回答会让派生内容跨出原访问边界。此版本以少收、少回填换取更清晰的路径约束，未披露历史删除、未验证宿主原始 transcript 的去留，也不构成通用数据防泄漏证明。[第 77 章](../../../../books/part-07-agent/77-memory.md#memory-write-是高风险决策)已把来源与授权作为写入条件，并要求召回先做硬过滤；此处保留为具体工程纠错，不新增一套治理规则。

## 5. 缺口与下一步

- 本窗终态保留项：腾讯混元按照既有用户要求停止访问。只在用户明确解除后重开此入口；不用于正面证据、Books 或无遗漏断言。
- 目录边界：Google Research / FAIR 的论文目录不提供可信的完整自然日切片，MiMo 旧卡片无逐项日期。若拿到带公开日期的正式机构切片，或发现可定位到本窗的具体同主题原件，只重开对应条目；新闻页和已查切片不用于全库零命中断言。

## 6. 复核

复核者：`live_arxiv_review`
结论：通过

独立复核核对 14 个到期来源的实际入口、停止位置或限制，并实查 12 个 arXiv 公告切片；没有无差别重扫各机构的完整库。逐项核对 6 个家族的窗口、去重、评分与审阅深度、原件证据和 Books 处置；抽查 Kimi 同 SHA 重发、VeOmni #1486 已知启动修订与测试，以及未改变 loader 执行路径的 `9d5d6a4` 测试改动。写后收窄 #1492 的 clamp 证据，区分 #1486 的实际修订、定向测试和未决条件。确认 1 项已有覆盖、5 项仅报告，未改书稿。腾讯混元停查及目录覆盖边界未作为正面或无遗漏证据。V3 结构与一致性校验、引用和空白检查通过；没有运行候选代码或 GPU 测试。
