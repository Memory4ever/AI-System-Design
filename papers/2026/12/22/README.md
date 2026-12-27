# Daily Research — 2026-12-22

**规范：** V3
**窗口：** 2026-12-21 ～ 2026-12-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T09:10:14+08:00

## 1. 结论

本窗 96 个唯一材料家族：83 个新入选家族、13 个已公开家族的实质修订；39 项深入、57 项标准审阅。12 个 arXiv 分类日榜及机构触发记录是发现范围，不是候选数。三项落实 Books：Ch48 说明冻结 AR 验证器时如何借读其历史 KV；Ch56 说明组合优化为什么要按共同执行形状计价；Ch84 分开原地暂停与验存后释放的恢复保证。其余为既有设计的有界案例或重要修订，未形成另外的书稿改动。§5 的保留项不作无遗漏依据。

## 2. 来源覆盖

仅处理北京时间 12-21（UTC `[12-20 16:00, 12-21 16:00)`）。这里的时钟用来辨认公开日期，不把检索、构建或索引时刻当首发。周二无到期周报。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 目录](https://openai.com/news/research/?display=list)由 12-21 Voyager/Ada 至 12-18 human oversight，[新闻 RSS](https://openai.com/news/rss.xml)顶部四条 12-21 UTC；[Codex 确版](https://github.com/openai/codex/releases)与 [npm](https://registry.npmjs.org/@openai%2Fcodex)夹窗 .10/.18，.11 标签与 .12～.16 公开发行分开。 | 已检查 | 只收 Voyager 的受限系统评价、新分发边界与 Codex 本窗工件。科学领域成果、应用演示、攻击能力或不在项目内的产业消息不采用。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[News](https://www.anthropic.com/news)从 12-21 Opus/Sonnet、对齐、政策至 12-18；[API changelog](https://platform.claude.com/docs/en/release-notes/overview#december-21-2026)、[Claude Code 发行](https://github.com/anthropics/claude-code/releases)同 npm 对齐 .353→.354。 | 受阻 | Claude Code .354 的 npm `12-21T18:16:34Z`、GitHub `19:35:06Z` 均为北京 12-22；官方模型广播和平台目录的时钟见 §5。研究/政策页仅有名义日期；没有据午夜占位归日。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/)12-04→11-29，[News](https://deepmind.google/blog/) 12-18 Helium→12-16 Live Duplex；[Gemini API](https://aistudio.google.com/docs/changelog#12-18-2026)及[Research RSS](https://research.google/blog/rss/)至 12-18 三条→12-16；[Pubs](https://research.google/pubs/)仅年/团队/方向。 | 受阻 | 可定日公告未见新增；通用论文目录的日级编年未取得，见 §5。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)可见首批 9/25：12-18 Glimmer→12-17 Voice→12-16 Video；[FAIR 论文目录](https://ai.meta.com/results/?content_types%5B0%5D=publication)一条访问路径返回验证页；独立复核取到实际出版卡片，上端两条 12-18，再到 11 月；[Muse](https://github.com/meta-models/muse-inference/releases)最新 RC7 在前窗。 | 已检查 | 限可定日的近期目录、官方项目页与具名补检，未取得能够覆盖整日的分页编年，不把可见卡片代全量。Easy Scaling、PGR 与本窗 arXiv 去重。 |
| SRC-QWEN | [EN](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)／[ZH](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)各 42 项，按 `extra.date` 核 12-10 Qwen-SVG→11-16；[Qwen Code](https://github.com/QwenLM/qwen-code/releases)及 npm 定点到 .30.9 稳定版、同包 SDK/桌面与 nightly。 | 已检查 | 包装不另计；.30.8 的已读兼容问题不按新版本再计。 |
| SRC-DEEPSEEK | [Research News](https://www.deepseek.com/en/news/)新闻近端与 [API 更新](https://api-docs.deepseek.com/zh-cn/updates/) 12-14→11-13；[Harness](https://github.com/deepseek-ai/deepseek-harness/releases)到 12-17 rc.4。 | 已检查 | 无本窗实质发布，站点构建时间不作新文时间。 |
| SRC-MOONSHOT | [模型博客](https://www.kimi.com/en/blog/)近期可见 10-24→07-16、[平台博客](https://platform.kimi.com/blog)止于 2025-11-07；[Kimi Code](https://github.com/MoonshotAI/kimi-code/releases)与 npm 查两个稳定包和两组同 head canary。 | 已检查 | 模型性能第三方证据只从 Voyager 具名对照取；Kimi 客户端候选不重复计 CLI 与 Desktop。 |
| SRC-TENCENT-HUNYUAN | [用户暂停记录](../_sources/daily-20261204/DISCOVERY.md)，本窗未访问也未换渠道。 | 受阻 | 用户解除后才定点扫当日官方 Research「全部」。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)按时间 11-22→08-26→08-14，[模型发布](https://docs.z.ai/release-notes/new-released)和 [ZCode](https://zcode.z.ai/en/changelog)最新 12-15→12-08。 | 已检查 | 日级切片没有本窗相关原件。 |
| SRC-BYTEDANCE-SEED | [Models](https://seed.bytedance.com/en/blog_list/models?view_from=research) 12-14→11-30，[Research Blog](https://seed.bytedance.com/en/blog_list/research?view_from=research) 07-07→2025，从[论文新序](https://seed.bytedance.com/en/public_papers) 11-14→11-08 核前段；[VeOmni](https://github.com/ByteDance-Seed/VeOmni/releases)最新 v0.1.15 12-09。 | 已检查 | 不重计前窗 draft；关联本窗论文走 arXiv 确认。 |
| SRC-BAIDU-ERNIE | [研究](https://ernie.baidu.com/zh/research/)置顶 11-11、表内 11-09→11-05；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE/releases)最后稳定 2025-06-30。 | 已检查 | 不由窗口外的导航更新推首发。 |
| SRC-XIAOMI-MIMO | [Paper／Blog](https://mimo.xiaomi.com/)论文表与博客 #01～15 含 More 折叠，首篇[重复调用](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition) 09-27；[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases)稳定到 11-27。 | 已检查 | 新闻卡片与静态内容不当当天模型发布。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)／[中文](https://www.minimax.cn/blog)非置顶更新止于 12-16，后至 12-07；[Agent Tech](https://code.minimax.io/docs/techblog) 11-17→11-05；OpenAgentCore v0.26→v0.27→v0.28 确版 compare。 | 已检查 | .27/.28 同族，不由仅含安装提示的正文判无变化。 |
| SRC-ARXIV | [官方日榜与筛选记录](../_sources/daily-20261222/ARXIV.md)收齐注册表 12 类的 New/Cross/Replacement 当日段，按主题／题摘筛选，再用确版、已知早稿与发布记录归并。 | 已检查 | 覆盖当窗约定主题和具名补查，不是所有分类条目的全量语义／全文队列；候选见 §3。 |
| SRC-OPENREVIEW | 具名提前上线和修订核验，例如[Web2LongTraj 论坛](https://openreview.net/forum?id=96sojUA2ug)，不扫整届会议。 | 已检查 | 正文先于 arXiv 的投稿不作为本窗首发。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Voyager／GPT-Ada](https://openai.com/index/voyager/) | 2026-12-21 | 可交互吞吐曲线衡量优化软件而非只看设备代际，限制模型/软件/负载的归因；2+2+2=6 | 标准完成 | 仅报告：Ch56／Ch66，公开配对不足以归因模型及代码的普适提升 |
| [Codex alpha.11～.16](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.16) | 2026-12-21 | 同族重要修订，不重复评分；模型配置随 provider 标识，目录可等待但不隐式启用，延迟上下文仍按输入提交身份更新 | 深入完成 | 仅报告：Ch75／Ch83／Ch84；确版接入与生命周期，不改一般设计 |
| [Easy Scaling v1](https://arxiv.org/html/2612.31170v1) | 2026-12-21 | 以增加并行窄 lane 而不改每 lane 形状来预测目标损失，区分 forecast 与同数据单 lane rehearsal；2+2+3=7 | 深入完成 | 仅报告：Ch7，实证限作者宽度与算力分账 |
| [Qwen Code v0.30.9](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.9) | 2026-12-21 | 同族重要修订，不重复评分；空闲 worker 可提前装入代码但不能继承租户状态，短尝试上限不替换整个调用恢复合同 | 深入完成 | 仅报告：Ch81／Ch84，具名版本和本地测量 |
| [Kimi Code 2.10.2 与 2.11.0 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.10.2) | 2026-12-21 | 同族重要修订，不重复评分；opaque history 类型、压缩恢复分类及输入受理回执是不同合同 | 深入完成 | 仅报告：Ch75／Ch81／Ch84；既有恢复语义覆盖，不重写协议 |
| [OpenAgentCore v0.27～v0.28](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.28.0) | 2026-12-21 | 同族重要修订，不重复评分；同实例暂停和存档后释放有不同恢复合同，新旧会话的执行介入合同也需分别核对 | 深入完成 | 整合：`AGENT-PLATFORM` [AGENT-PLATFORM](../../../../books/part-07-agent/84-agent-platform.md#resume-是新的状态转换不是简单读回-checkpoint)（仅 #1090） |
| [TriAD v1](https://arxiv.org/html/2612.29567v1) | 2026-12-21 | 冻结原 AR 验证器，从兼容的已提交 KV 借读前缀，避免为 diffusion 再持有一套前缀；2+2+3=7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [INFER-SPECULATIVE-DECODING](../../../../books/part-05-inference-system/48-speculative-decoding.md#ar-与-diffusion-可以组成双视图-proposalverification) |
| [SOLO v1](https://arxiv.org/html/2612.31328v1) | 2026-12-21 | 从日志采样条件构造可验证监督，分开当前策略出 token 与在线环境交互；2+2+3=7 | 深入完成 | 仅报告：Ch31，省的是该训练阶段的交互，不是可证的新环境模型 |
| [RAVEC v1](https://arxiv.org/html/2612.30824v1) | 2026-12-21 | 对仍可被当前选择器接纳的修复计实际净收益，区别修对错题和弄坏对题；3+2+2=7 | 深入完成 | 仅报告：Ch79，估计与选择器依赖已知同轨迹对照 |
| [TTS-Route v1](https://arxiv.org/html/2612.29495v1) | 2026-12-21 | 用选择后成功率而非原始生成成功率拟合模型×搜索策略的资源预算；2+2+2=6 | 标准完成 | 仅报告：Ch79，预算是校准人口均值，不是逐请求额度 |
| [Thinking Fast v1](https://arxiv.org/html/2612.29871v1) | 2026-12-21 | 以多个问题共享的输出配额让训练经历顺序与剩余预算，不补固定长度奖励；2+2+2=6 | 标准完成 | 仅报告：Ch32，小模型数学任务的归纳和预算分配结果 |
| [Memory Conflicts v1](https://arxiv.org/html/2612.30091v1) | 2026-12-21 | 把两份冲突证据交给固定 reader 并调换日期，区分检索命中和时间选择失败；3+2+2=7 | 深入完成 | 仅报告：Ch77，受控日期反事实为新诊断，不替现有事实授权合同 |
| [Matched Trace Attribution v1](https://arxiv.org/html/2612.30344v1) | 2026-12-21 | 串行代理正确率改善可由命中位置及 actor 顺序解释，须与保留命中率的反事实对照；3+2+2=7 | 深入完成 | 仅报告：Ch66，对现有成对控制增加有限反例 |
| [Seed Noise in Pretraining Comparisons v1](https://arxiv.org/html/2612.30317v1) | 2026-12-21 | 交叉随机源与独立目标复测约束替代指标排名，区分训练随机性和评价读数；3+2+2=7 | 深入完成 | 仅报告：Ch28／Ch66，单一训练代理相关在分布变化时失效 |
| [Order-Space Exploration v1](https://arxiv.org/html/2612.30508v1) | 2026-12-21 | 在掩码扩散中扰动先填写哪个位置，而非对 token logits 加温度；2+2+3=7 | 深入完成 | 仅报告：Ch20／Ch24，受限模型与候选预算对照 |
| [Content and Position State Tracking v1](https://arxiv.org/html/2612.31118v1) | 2026-12-21 | 保持输入外任务读数时因果读取仍可能改变，用移位区分内容与固定坐标捷径；2+2+3=7 | 深入完成 | 仅报告：Ch5，受控任务与模型实例的反证，不是通用表示测度 |
| [Decentralized Agent Swarms v1](https://arxiv.org/html/2612.31265v1) | 2026-12-21 | 相同工作仓的收益可随并行度翻转，停止投票不能代替交付验证；3+2+2=7 | 深入完成 | 仅报告：Ch82，已有共享工作区提交权，保局部压力对照 |
| [Fictional Rewrite Pretraining v1](https://arxiv.org/pdf/2612.30115v1) | 2026-12-21 | 区分任务形式、重复 token 和语料改写带来的推导样本覆盖；2+2+3=7 | 深入完成 | 仅报告：Ch27，小规模合成对照，不授权把虚构当事实 |
| [Item-Marginalized IRT v1](https://arxiv.org/html/2612.29610v1) | 2026-12-21 | 模型少而试题多时改变边际化方向，对照传统 person-rich IRT；2+2+2=6 | 标准完成 | 仅报告：Ch66，排序稳定仅对应基准/缺失模式 |
| [LCPO v1](https://arxiv.org/html/2612.30352v1) | 2026-12-21 | 相对偏好 margin 变大时，chosen/rejected 隐式 log-ratio 仍可同向下降；2+2+2=6 | 标准完成 | 仅报告：Ch34，约束依赖给定参考与目标，不是绝对效用 |
| [Variance-Prioritized Replay v1](https://arxiv.org/html/2612.30181v1) | 2026-12-21 | 以 prefix-causal 的方差信号识别同奖励回放组，检验是否值得用相同 rollout 预算；2+2+2=6 | 标准完成 | 仅报告：Ch77，受限长期记忆训练，未量真实遗忘 |
| [Progressive Model Growth v1](https://arxiv.org/html/2612.30244v1) | 2026-12-21 | 模型宽深扩张与样本难度安排分开对照，不能把训练 FLOPs 当全部成本；2+2+2=6 | 标准完成 | 仅报告：Ch28，特定扩张门、离线排序与计费边界 |
| [Action-Diverse Agent Search v1](https://arxiv.org/html/2612.30423v1) | 2026-12-21 | 候选生成先区分实际动作目标，再评估选出的答案而非树大小；2+2+2=6 | 标准完成 | 仅报告：Ch79，开发集的代价和独立题库分开 |
| [Assertion Inferability in Code Training v1](https://arxiv.org/html/2612.30583v1) | 2026-12-21 | 过滤从原描述不能推断的隐含测试条件，以避免把规格缺失奖惩成模型错误；2+2+2=6 | 标准完成 | 仅报告：Ch27，64 项任务和受控种子，不能推广所有训练集 |
| [Temporal Graph Edit and Retrieval v1](https://arxiv.org/html/2612.30707v1) | 2026-12-21 | typed 事实修改分开历史可读和当前可用，同一文本可在索引中但失去采用资格；2+2+2=6 | 标准完成 | 仅报告：Ch76，已有命中、采用和旧新冲突分工 |
| [Active and Stale Memory v1](https://arxiv.org/html/2612.30884v1) | 2026-12-21 | 保留旧账户记忆的查询入口却限制其再被推荐为当前事实；2+2+2=6 | 标准完成 | 仅报告：Ch77，留局部部署边界，不改事实与 recall/commit 分责 |
| [LoRA Merge Perturbation v1](https://arxiv.org/html/2612.30167v1) | 2026-12-21 | 在固定整模中分别替换 OV 与 QK，区分合并失配的来源；2+1+2=5 | 标准完成 | 仅报告：Ch30，CLIP 小范围诊断不是 LLM adapter 配方 |
| [State Registers for Controlled Futures v1](https://arxiv.org/html/2612.30799v1) | 2026-12-21 | 把目标/世界/计划寄存器在可重置未来上区分，与去 bootstrap 的配对实验比较；2+2+2=6 | 标准完成 | 仅报告：Ch77，依赖可复位且匹配的动作和环境 |
| [Soft Distillation from Thinking v1](https://arxiv.org/html/2612.31084v1) | 2026-12-21 | 训练学生看教师的多采样软答案分布而不只看 top1；2+2+2=6 | 标准完成 | 仅报告：Ch29，多选和离线 teacher 成本限制 |
| [Shallow Query Retrieval v1](https://arxiv.org/html/2612.29933v1) | 2026-12-21 | 浅层读出经无标签锚点对齐全深索引，比较重新索引成本和检索损失；2+2+2=6 | 标准完成 | 仅报告：Ch76，现有读出几何和索引重验仍适用 |
| [Joint and Recipient-only Receipts v1](https://arxiv.org/html/2612.29983v1) | 2026-12-21 | 把联合检查和只向接收者披露的可验收回执分开，不能用 batch 计划替代单请求条件；2+2+2=6 | 标准完成 | 仅报告：Ch77，有限声明语言和受测矩阵的防御性验收 |
| [Lexical Session Memory v1](https://arxiv.org/html/2612.30095v1) | 2026-12-21 | 罕见词 session 级稀疏检索对比平均池化，提取何时无需增加表示容量；2+2+2=6 | 标准完成 | 仅报告：Ch77，域外语义检索不可由玩具模型推出 |
| [Normalized Text Retrieval v1](https://arxiv.org/html/2612.31336v1) | 2026-12-21 | 将文本正规化后的训练与索引合在同一检索对象内评估；2+2+2=6 | 标准完成 | 仅报告：Ch76，最终 recipe 不是正规化单因子 |
| [Cooperative Evidence Branches v1](https://arxiv.org/html/2612.30161v1) | 2026-12-21 | 控制同 planner 下的分支交付粒度，比较多路信息选择与直接读全部；2+2+2=6 | 标准完成 | 仅报告：Ch82，两支与固定信息密度的工作点 |
| [Role-private LoRA Core v1](https://arxiv.org/html/2612.30585v1) | 2026-12-21 | 共享冻结 LoRA 基底、每角色保可训核心并用同条轨迹奖励更新；2+2+2=6 | 标准完成 | 仅报告：Ch30，与多 Agent 工作流控制权不同 |
| [Action-only Evaluation v1](https://arxiv.org/html/2612.29776v1) | 2026-12-21 | 对比仅行动与附解释的评估合同，发现零观测不等价；2+2+2=6 | 标准完成 | 仅报告：Ch66，小样本、聚类和不同人口的限制 |
| [Stacking LLM Inference Optimizations v1](https://arxiv.org/html/2612.29477v1) | 2026-12-21 | 单项优化改变后续优化测到的 GEMM 行数和瓶颈；3+2+2=7 | 深入完成 | 整合：`INFER-SCHEDULING` [INFER-SCHEDULING](../../../../books/part-05-inference-system/56-inference-scheduling.md#每个优化如何改变调度) |
| [Perry v1](https://arxiv.org/html/2612.29939v1) | 2026-12-21 | 以显式直达路径提前缓存小的关键 fetch，留大块 DMA 给连续传输；2+2+2=6 | 标准完成 | 仅报告：Ch54，布局与拓扑依赖 |
| [Spec-MK v1](https://arxiv.org/html/2612.30452v1) | 2026-12-21 | persistent kernel 可把预计算重叠在候选等待上，但命中不足会倒贴；2+2+2=6 | 标准完成 | 仅报告：Ch48，既有草稿成本门槛适用 |
| [Caesura v1](https://arxiv.org/html/2612.30744v1) | 2026-12-21 | 预计请求释放可改变下一次 admission，先运行不混入 Prefill 的 Decode 轮；2+2+2=6 | 标准完成 | 仅报告：Ch56，已有按 SLO 余量维护的调度条件 |
| [Obligo v1](https://arxiv.org/html/2612.30793v1) | 2026-12-21 | 缓存可回收并不意味着未来恢复义务消失，为混合 KV 和递归 checkpoint 分别预留；3+2+2=7 | 深入完成 | 仅报告：Ch56，已有 Session Admission 的驻留容量承诺 |
| [VAJP v1](https://arxiv.org/html/2612.29977v1) | 2026-12-21 | 在交错的动作—视觉序列上比较视觉预测与动作可辨性；3+2+2=7 | 深入完成 | 仅报告：Ch25，已有视觉保真与行动可用分开验收 |
| [Solis v1](https://arxiv.org/html/2612.30630v1) | 2026-12-21 | 区分预生成多模态 chunk 与执行端真实反馈后的提交；2+2+2=6 | 标准完成 | 仅报告：Ch25，受限实验不改提交权 |
| [TacFRS v1](https://arxiv.org/html/2612.30045v1) | 2026-12-21 | 用低延迟触觉、本体状态补冻结 VLA 的反馈周期；2+2+2=6 | 标准完成 | 仅报告：Ch26，快慢环分工不变 |
| [Compositional VLA v1](https://arxiv.org/html/2612.30380v1) | 2026-12-21 | 把分解指令正确与运行时识别步骤已推进分开测；3+2+2=7 | 深入完成 | 仅报告：Ch26，已有技能与闭环进度分开 |
| [Open and Closed Driving Evaluation v1](https://arxiv.org/html/2612.29585v1) | 2026-12-21 | 用匹配轨迹反证离线分数对闭环变化的单调代理；3+1+2=6 | 深入完成 | 仅报告：Ch26，设计反证触发，局部结果不改既有安全界限 |
| [PITA v1](https://arxiv.org/html/2612.30448v1) | 2026-12-21 | 输入前端可用原始 RGB patch，比较学习接口与预先编码接口的预算；2+2+2=6 | 标准完成 | 仅报告：Ch24，保留接口选择的工程边界 |
| [JEPath v1](https://arxiv.org/html/2612.29746v1) | 2026-12-21 | 用运动及视觉潜变量给候选轨迹排序，而不只检查视觉预测；2+1+2=5 | 标准完成 | 仅报告：Ch25，受控定位与地图不替代部署 |
| [Padding-aware Deterministic Speculation v1](https://arxiv.org/pdf/2612.31105v1) | 2026-12-21 | 以空余验证槽位追加草稿而不改变有效位置的提交语义；2+2+2=6 | 标准完成 | 仅报告：Ch48，特定执行形状的复验 |
| [NoC FlashAttention Backward v1](https://arxiv.org/html/2612.30497v1) | 2026-12-21 | 用片上网格转发 Q/dQ 让 K/V 与梯度保在本地；2+2+2=6 | 标准完成 | 仅报告：Ch37／Ch49，硬件特化 |
| [ShLoRA v1](https://arxiv.org/html/2612.29764v1) | 2026-12-21 | 按 EP device 共享 adapter 权衡低流量专家可训练性与偏差；2+2+2=6 | 标准完成 | 仅报告：Ch30，独立/共享已有取舍 |
| [CalTree v1](https://arxiv.org/pdf/2612.31111v1) | 2026-12-21 | 兄弟排序正确不代表路径乘积下的预算分配最优；3+1+2=6 | 深入完成 | 仅报告：Ch48，设计反证触发，特定候选树校准 |
| [QuotaAccept v1](https://arxiv.org/html/2612.31275v1) | 2026-12-21 | 在独立抽样草稿节点内做按序接受和补足余量；2+2+2=6 | 标准完成 | 仅报告：Ch48，单节点条件不是端到端保证 |
| [Hardware-profiled Mixed Quantization v1](https://arxiv.org/html/2612.31117v1) | 2026-12-21 | 量化分配在格式、group 及 scale 之间按实际 fetch/dequant/compute 代价选择；2+2+2=6 | 标准完成 | 仅报告：Ch49，受限芯片映射 |
| [LLM-Codec v1](https://arxiv.org/pdf/2612.30101v1) | 2026-12-21 | 把多段量化及变换做成受 KV 速率约束的硬件流水；2+2+1=5 | 标准完成 | 仅报告：Ch45／Ch49，真实服务效果尚无原件 |
| [AGEN-Compiler v1](https://arxiv.org/html/2612.29913v1) | 2026-12-21 | 通用 planner 复用后端构造和资源模型，使新 shape 不必从零生成；2+2+2=6 | 标准完成 | 仅报告：Ch49，既有硬件约束与后端分工 |
| [Shortcut Relocation v1](https://arxiv.org/html/2612.30240v1) | 2026-12-21 | 用成对场景显隐检验视觉依赖是否被转移成策略漂移；3+2+2=7 | 深入完成 | 仅报告：Ch23，增强现有反事实验证 |
| [GRNTok v1](https://arxiv.org/html/2612.30152v1) | 2026-12-21 | 令码表示各层可路由的解码路线，比较同位数下的表示；2+2+2=6 | 标准完成 | 仅报告：Ch23，码率与先验开销仍需联合评估 |
| [RelVerify v1](https://arxiv.org/html/2612.30140v1) | 2026-12-21 | 外部验证器在观察到的关系上判断进度，而不是采信模型自己的完成语句；2+1+2=5 | 标准完成 | 仅报告：Ch26，观察谓词不是全部世界状态 |
| [CCD v1](https://arxiv.org/html/2612.30570v1) | 2026-12-21 | 按同上下文的参照近邻给替代 token 有正负的连续监督；2+2+2=6 | 标准完成 | 仅报告：Ch33，有限目标与计算代价 |
| [THIRD-ARC v1](https://arxiv.org/html/2612.30616v1) | 2026-12-21 | 用固定交互前缀的成对反事实区别看错环境与选错动作；2+2+2=6 | 标准完成 | 仅报告：Ch66，干预同时也是提示 |
| [HadaSmooth v1](https://arxiv.org/html/2612.31016v1) | 2026-12-21 | 混用矩阵优化和逐坐标优化时，接口对齐和量化代理并非同一目标；3+2+2=7 | 深入完成 | 仅报告：Ch28，现有参数化与 optimizer 共同约束，保一组反证 |
| [SpecLM v1](https://arxiv.org/html/2612.30721v1) | 2026-12-21 | 依赖工作暂读版本化草稿，正式确认后按订阅范围校正；2+2+2=6 | 标准完成 | 仅报告：Ch82，已有实际提交结果须独立验证 |
| [Delta Steering v1](https://arxiv.org/html/2612.29747v1) | 2026-12-21 | 用输入相关投影缩放低秩方向，并检验匹配提示到底是否必要；2+1+2=5 | 标准完成 | 仅报告：Ch30，小模型局部反证 |
| [Post-training World Models for Control v1](https://arxiv.org/pdf/2612.29520v1) | 2026-12-21 | 用固定规划器与观测到的任务结果检验世界模型更新，而不是优化另外的策略；3+2+2=7 | 深入完成 | 仅报告：Ch25：已有模型误差与控制效果分别验收 |
| [Drift-WAM v1](https://arxiv.org/html/2612.29867v1) | 2026-12-21 | 从一遍预测的未来图像特征推一遍动作，而非为每轮渲染未来画面；2+2+2=6 | 标准完成 | 仅报告：Ch26：这是缩短控制路径的受限实现 |
| [Progressive Sparse Forcing v1](https://arxiv.org/html/2612.30683v1) | 2026-12-21 | 按深度稀疏路由当前活跃 token，保留后续层重新访问；2+2+2=6 | 标准完成 | 仅报告：Ch26：遮罩不等资源一定回收 |
| [SkipDreaming v1](https://arxiv.org/html/2612.29704v1) | 2026-12-21 | 训练期用仿真状态映到感知特征，少做重复图像渲染；2+2+2=6 | 标准完成 | 仅报告：Ch26：仿真训练替代不能当部署能力 |
| [PAT v1](https://arxiv.org/html/2612.30937v1) | 2026-12-21 | 冻结参考 rollout 来区别下一步误差、传播放大和观测噪声；2+1+2=5 | 标准完成 | 仅报告：Ch25：受限对照，既有传播误差判断不改 |
| [DAPC v1](https://arxiv.org/html/2612.30083v1) | 2026-12-21 | 将终点 reward 分到多个去噪节点，比较解析和学习的信用尺度；2+2+2=6 | 标准完成 | 仅报告：Ch26／Ch32：不将方差和稳定性结论推广 |
| [CrossMemVLA v1](https://arxiv.org/html/2612.30283v1) | 2026-12-21 | 用有界锚帧及步骤状态共同检索动作条件；2+2+2=6 | 标准完成 | 仅报告：Ch26：只留局部状态接口 |
| [EvaluatorWithin v1](https://arxiv.org/html/2612.30320v1) | 2026-12-21 | 只换聚合与时间对齐便可改变同一执行轨迹的检测评价；3+1+2=6 | 深入完成 | 仅报告：Ch26：设计反证，保观测分数和干预效果分责 |
| [SparseDFlash v1](https://arxiv.org/html/2612.30324v1) | 2026-12-21 | 草稿按动态图像块读历史，完整验证器继续拥有提交；2+2+2=6 | 标准完成 | 仅报告：Ch48：已有草稿／验证器可读范围与实际开销分开 |
| [FLUX.2 Representation Counterexample v1](https://arxiv.org/html/2612.31026v1) | 2026-12-21 | 用外部标记与留出样本挑战高激活样本上的可解释性判断；3+1+2=6 | 深入完成 | 仅报告：Ch5：设计反证，仅一层与一类视觉特征 |
| [DYNAMO v1](https://arxiv.org/html/2612.30573v1) | 2026-12-21 | 按阶段和 KV 占用在堆叠存储 bank 间动态分配存储或算术；2+2+2=6 | 标准完成 | 仅报告：Ch54：硬件规划模型待硅片验证 |
| [ExactTTO v1](https://arxiv.org/html/2612.31005v1) | 2026-12-21 | 优化检索阶段时将数值正确性约束为固定参考逐位复算，而非只核均值；3+2+2=7 | 深入完成 | 仅报告：Ch76：保既有索引一致性，特定实现未见跨硬件保证 |
| [Decision Certificates v1](https://arxiv.org/html/2612.31172v1) | 2026-12-21 | 从各来源独立 revision 得到区间，分开可判定与预算内必须弃权；2+2+2=6 | 标准完成 | 仅报告：Ch79：证据不足可弃权，未见全局快照 |
| [PGR v1](https://arxiv.org/html/2612.29759v1) | 2026-12-21 | 区分当前答案得分与继续探索后成功概率；2+2+2=6 | 标准完成 | 仅报告：Ch20：只留控制读出与生成责任的对照 |
| [OS-Native Agents v1](https://arxiv.org/html/2612.29976v1) | 2026-12-21 | 把 OS 原生事件转成有状态的任务，并用外部授权约束工具；2+2+2=6 | 标准完成 | 仅报告：Ch84：特定宿主接口，不改平台边界 |
| [ProvMem v1](https://arxiv.org/html/2612.31089v1) | 2026-12-21 | 恢复来源身份、当前授权与提交前的提议绑定是三次不同检查；3+2+2=7 | 深入完成 | 仅报告：Ch64／Ch84：既有提交归属，报告仅留评价构造 |
| [Cedar Governance Compilation v1](https://arxiv.org/html/2612.29911v1) | 2026-12-21 | 区分规则可编译、运行结果正确、语义吻合三个验收；2+2+2=6 | 标准完成 | 仅报告：Ch64：合成门控证据不写成生产保证 |
| [Argus v1](https://arxiv.org/html/2612.30197v1) | 2026-12-21 | 使规范化权限与上下文监督分开验收，并检查提升后回归；2+2+2=6 | 标准完成 | 仅报告：Ch64：受控防御评估 |
| [VeriOps v1](https://arxiv.org/html/2612.29465v1) | 2026-12-21 | 用冻结的回答和轨迹复核评价版本，而非重执行 agent 并改变样本；3+2+2=7 | 深入完成 | 仅报告：Ch66：已有固定样本与评价版本，共用证据 |
| [EnactPhys v1](https://arxiv.org/html/2612.29952v1) | 2026-12-21 | 把跨块物体状态作为冻结视频生成器的显式条件；2+2+2=6 | 标准完成 | 仅报告：Ch25：视频控制代理不能代闭环行动 |
| [Quantized World Model Rollouts v1](https://arxiv.org/html/2612.29741v1) | 2026-12-21 | 在同 planner 下分别测低精度 rollout 偏移和任务成功；2+1+2=5 | 标准完成 | 仅报告：Ch25，单任务反例不改一般量化策略 |
| [STANCE v1](https://arxiv.org/html/2612.30257v1) | 2026-12-21 | 用接触与可驱动关节约束模型中的残差力，减少 optimizer 借用虚假全身推力；3+2+2=7 | 深入完成 | 仅报告：Ch25，仿真反例不变成实机保证 |
| [Belief Filtering under Aliasing v1](https://arxiv.org/pdf/2612.30235v1) | 2026-12-21 | 在同一多解观测下比较后验恢复与规划器怎么使用它；2+1+2=5 | 标准完成 | 仅报告：Ch25，保有限可解环境作为诊断 |
| [The Halt Vector v2](https://arxiv.org/html/2608.28859v2) | 2026-12-21 | 同族重要修订，不重复评分；纠正停机实验符号和 burst 合并区间 | 深入完成 | 仅报告：Ch79，证据差额保留，未改变书稿设计边界 |
| [Learning to Stop v2](https://arxiv.org/html/2609.31619v2) | 2026-12-21 | 同族重要修订，不重复评分；撤掉严格准确率持平说法 | 深入完成 | 仅报告：Ch79，证据差额保留，未改变书稿设计边界 |
| [Spinning Straw v2](https://arxiv.org/html/2612.04365v2) | 2026-12-21 | 同族重要修订，不重复评分；增加区分演绎与一般流程训练的关键反证 | 深入完成 | 仅报告：Ch27，证据差额保留，未改变书稿设计边界 |
| [SP-ECO v4](https://arxiv.org/html/2612.16465v4) | 2026-12-21 | 同族重要修订，不重复评分；合并专家平衡及编排的计费边界 | 深入完成 | 仅报告：Ch49，证据差额保留，未改变书稿设计边界 |
| [WAM4D v4](https://arxiv.org/html/2606.14048v4) | 2026-12-21 | 同族重要修订，不重复评分；几何监督与运行期状态不是一笔成本 | 深入完成 | 仅报告：Ch26，证据差额保留，未改变书稿设计边界 |
| [CloudEdge v4](https://arxiv.org/html/2608.00569v4) | 2026-12-21 | 同族重要修订，不重复评分；分开远端语义的迟到和端侧当前动作 | 深入完成 | 仅报告：Ch26，证据差额保留，未改变书稿设计边界 |
| [CAR-KV v2](https://arxiv.org/html/2612.01105v2) | 2026-12-21 | 同族重要修订，不重复评分；初始传递变快不意味着连续跟进也加速 | 深入完成 | 仅报告：Ch55，证据差额保留，未改变书稿设计边界 |
| [TempoKV v2](https://arxiv.org/html/2610.15324v2) | 2026-12-21 | 同族重要修订，不重复评分；较小失真优势可能不值校准和密集预测时间 | 深入完成 | 仅报告：Ch45，证据差额保留，未改变书稿设计边界 |
| [SuperFloat v1](https://arxiv.org/pdf/2612.29673v1) | 2026-12-21 | 同族重要修订，不重复评分；公开格式不算新，受控重跑纠正旧训练不稳定解释 | 深入完成 | 仅报告：Ch49，证据差额保留，未改变书稿设计边界 |

## 4. 证据与知识整合

### [OpenAI Voyager／GPT-Ada](https://openai.com/index/voyager/)

官方 RSS `12-21T14:00Z`；Voyager 是有限开放项目，GPT-Ada 是首个邀请预览模型，不等于公开 API 普遍可用。发布页「Kernel optimization」用 Kimi K3.1-Pro 的 AgentX 流量比较 GB300 NVL72 和 MI355X 的软件方案；[InferenceX 具名预览](https://inferencex.semianalysis.com/news/2026-12-21-kimi-k31-pro-gb300-gpt-ada)区分实际吞吐/单用户速度和按成本模型投影后的每元吞吐。可比较配置必须固定模型、同类请求及交互速度并重新核质量，不能用一个硬件成本投影替代真实账本；公开验证不隔离模型、训练或各 kernel 对净提升的份额，也不证明所有请求满足尾延迟。RISC-V 验证展示的是规格、参考模拟器与保留负载的组合，不是硅片实测。只留可核评价边界，不引用缺条件数字或封闭领域演示，不写 Books。

### [Codex alpha.11～.16](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.16)

GitHub [alpha.11 标签页](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.11)展示 `12-20 16:39Z`，仅确认源标签，发行 API 无公开条目、npm 无该包；.12、.13、.14、.15、.16 的 GitHub 发布范围是 `12-20T22:30:07Z` 至 `12-21T10:23:41Z`，npm 随后，同家族一次计。<https://github.com/openai/codex/compare/rust-v0.180.0-alpha.10...rust-v0.180.0-alpha.11> 纳入之前已公开的 [#69530](https://github.com/openai/codex/pull/69530) 与 [#69573](https://github.com/openai/codex/pull/69573)：显式启用时先给可取上下文键，值可惰性取得；有更新义务的内容仍先注入，下一次真实输入替换旧快照，即使键名没变。它是本日工件采用而不是本日发明，不证明召回无损或降低实际 token 费。

[.11→.16](https://github.com/openai/codex/compare/rust-v0.180.0-alpha.11...rust-v0.180.0-alpha.16)的 [#69738](https://github.com/openai/codex/pull/69738)把模型目录和默认写入按实际 provider 及配置版本区分，同名模型不能复用另一 provider 的目录；发生版本冲突时保当前会话选择，不承诺全局写成功。[#69720](https://github.com/openai/codex/pull/69720)只等已请求连接的 MCP，不触发休眠连接；[#69722](https://github.com/openai/codex/pull/69722)把等待首份 Apps 列表放到目录锁外；[#69705](https://github.com/openai/codex/pull/69705)仅对同 namespace 的一致共享说明去重，遇冲突说明、旧宿主或独立搜索结果仍保内联，不从传输节省推出模型输入或遵守率。其他默认权限变化只作防御性升级核验，不根据可见目录推执行权限。没有运行测试或实测网络；不改 Books。

### [Easy Scaling v1](https://arxiv.org/html/2612.31170v1)

§§2–4、App F/H/I：各窄 lane 的参数分开，经可学习双随机 residual mixer 交换表示。小规模校准后固定 lane 形状，只增加 lane 数建立 loss-to-loss 预测；另用相同数据次序和 schedule 的单 lane 查训练突变，不把两者混为训练加速。实际 4.5B 非 embedding 参数为预注册损失预测的一个点；只报分片成本会漏可复用但先付的校准、每步通信与运行总时。没有同硬件时钟成本或跨配方规律。优先保原 Ch7 的多轴外推与独立目标点验收。


### [Qwen Code v0.30.9](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.9)

GitHub `12-20T18:54:24Z`，npm `19:12:55.679Z`；SDK、Desktop 与该发行主线不另计。[#21537](https://github.com/QwenLM/qwen-code/pull/21537)在本地进程路径先热好模块加载，再把匿名 standby 单次交给被准入的会话；池空或不健康回原冷启，默认不开，仍有空闲内存与进程成本。作者分阶段测量的是 process handoff→ready，而不是模型 TTFT 或队列端到端；未验证任意并发、工作负载或线上租户隔离。[#21644](https://github.com/QwenLM/qwen-code/pull/21644)将内层探测次数与外层限流等待、单次回答隔离模式分开；假服务的持续 429 对照显示等待可以缩小而请求数增加，普通 503 和认证 503 也不能用同一归因。只采相应版本的失败边界，不把某处重试缩短写成恢复无损或统一退避最优值。

### [Kimi Code 2.10.2 与 2.11.0 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.10.2)

GitHub 稳定 CLI `12-21T13:53:11Z`、Desktop 1.7.2 `14:10:48Z`；两组 2.11.0 canary/桌面共用 `9d2c7ea`、`41deae3`，GitHub 发布是源工件证据，不能证明桌面 CDN 已上线。[#6716](https://github.com/MoonshotAI/kimi-code/pull/6716)在 API→内部历史→重送路径保留不透明块类型，不把 provider 返回的 redacted thinking 当常规 thinking；老记录若原先就漏类型无法从字面凭空恢复。无底层密码机制推断。[#6707](https://github.com/MoonshotAI/kimi-code/pull/6707)只在接近额度且由长度终止而无可见回答时转入明确溢出分类，主请求用既有压缩恢复，摘要请求缩小历史重试；普通临界之外的空回答仍按原路径处理。

[早间 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.11.0-canary.20261221020352-9d2c7ea)实际取入 [#6454](https://github.com/MoonshotAI/kimi-code/pull/6454)–[#6456](https://github.com/MoonshotAI/kimi-code/pull/6456)的既有改动：只在要求的静止点推进历史前缀，输入受理 ACK 不等待整轮完成，运行循环维持单一输入游标；不能移用到稳定版的未核行为。这与[前窗只核的传输重放和其他主支改动](../21/README.md#4-证据与知识整合)不同。既有书稿区分协议恢复与显示、受理与提交；未跑受控测试、全部平台兼容或外部 exactly-once，不追加书稿。

### [OpenAgentCore v0.27～v0.28](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.28.0)

[v0.27](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.27.0) `12-21T05:42:26Z`，[v0.28](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.28.0) `10:57:19Z`。前者有新会话默认介入的兼容性变化，既有会话仍按固定引擎，升级验证须检查实际会话与权限策略，不给出绕过操作或保障。仅凭此次发布不能证明默认策略适合任意租户。后者正文虽是安装提示，但[确版 compare](https://github.com/MiniMax-AI/OpenAgentCore/compare/v0.27.0...v0.28.0)确认 [#1090](https://github.com/MiniMax-AI/OpenAgentCore/pull/1090) 把短时原地暂停和长时存档再释放分开。停止即时轮询须线程空闲、无待回复/未决执行且同步可写内存；释放前复制并核工作区文件、权限位和链接，重验当前所有权/暂停资格。冷起只恢复声明范围的文件并接既有历史，不恢复进程、运行内存或工作区之外任意文件；缺持久档案、当前状态变动或校验失败时保原实例。作者用隔离 E2B-compatible fixture 与时标控制验证该路径，并非多控制器、真实长时间在线或 provider 条件删除的证明。Ch84 补入短暂停与已验存档后释放的取舍，不由这条实现推广其他 provider。

### [TriAD v1](https://arxiv.org/html/2612.29567v1)

§§3–5、Fig.2–6、Tables 1–3/A.2：LoRA 与独立 normalization 只在 diffusion 路径启用，draft 跳过前段层、仅执行所选后层及其子集 FFN，各层读未缓存锚点之前、对应层的已提交 AR prefix KV；原 AR 验证与写状态。App A.2 在温度 1 下从目标直接采样再匹配，不是接受比率或残差。七个任务的 Qwen3-8B、单 H200、BF16、batch 1 比较为 decode 阶段且有同温度目标与 cap，不推 TTFT、并发或 SLO；全层适配的独立 diffusion 直接提交时的质量与原 AR 并不相同，低秩适配和对齐训练也不是免费。

### [SOLO v1](https://arxiv.org/html/2612.31328v1)

§§2–3、Tables 1/3 与 Fig.9：从日志构造结构受控的错误／正确状态，用当前策略采样并按可验证标签打分。SOLO 阶段不查询真实环境，日志生成、评估与后续 online 段仍用环境。固定 Qwen3.5-9B 及资料的 WebShop 变体中导航好于 BC，而部分普通购物任务 BC+世界模型更好；后续耗费不能算成 SOLO 本段总费用，不以重构奖励代替真实环境因果。

### [RAVEC v1](https://arxiv.org/html/2612.30824v1)

§§3–7、Prop.1 与 Table 2：同 parent prefix 随机干预，固定选择器后把净变化拆成错→对收益减对→错损害，固定池重新打分会改变合适的修复点。实测 Qwen3-8B 在 MATH-500/LiveCodeBench 用相同产出目标和 H100 80 GB、vLLM prefix cache 比较，仅支持这组 matched-accuracy 停点的成本；预算、可达位置及离线反事实采集都要付费。不是在线 selector 对新任务的准确率或 SLO，Ch79 已分候选与接受权。

### [TTS-Route v1](https://arxiv.org/html/2612.29495v1)

§§4–6、Fig.5–6：先探测再对模型和策略组合估计经过 verifier 后的成功率，用成本影子价格择一或扩图。Llama/Gemma/Qwen 多模型离线校准、另有 held-out 与去 verifier 对照；相对强弱端点的 APGR 不是原始正确率，估算 FLOPs 与价格也不是测得墙钟。域、verifier 或报价变了要重验。

### [Thinking Fast v1](https://arxiv.org/html/2612.29871v1)

§§3–5、Tables 1–4：同正确性目标用五问共享 cap，区分 PPO-Single 与显式长度罚；位置匹配的难度对照避免把预算用尽当偏好。Qwen2.5-Math-1.5B 的单问结果与训练组内缩短量是两种分母；另一 DeepSeek-R1-Distill-Qwen-1.5B 在部分条件有准确率反侧，不证任务无关的推理缩短或服务加速。

### [Memory Conflicts v1](https://arxiv.org/html/2612.30091v1)

§§2–6、Tables 1–4：固定 reader，rerank 能改善自然任务样本，却不保证两条证据相互冲突时随日期反转做正确选择。日期互换与 91 日平移是不同干预；同时提供两份原文及正确报告标签后的表现用来定位候选读取与选择，不是线上可得的真标签。只支持具名 LongMemEval-S／MemConflict 和构造样本，不能写成所有 recency 策略失败。

### [Matched Trace Attribution v1](https://arxiv.org/html/2612.30344v1)

§§3–7、Tables 2/4：按题、框架与完整 actor 次序匹配，469 个不同轨迹构成 339 无序对，部分轨迹可重复。某些 hosted 组合胜简单重配但未胜保留框架×真实位置命中率的零假设；thinking 子组还改了输出 cap，事后异质性不是因果。无差额不否定局部故障定位，也不是跨框架的协作无效宣判。

### [Seed Noise in Pretraining Comparisons v1](https://arxiv.org/html/2612.30317v1)

§§2–5、Fig.2/4、Tables 2/3：交叉重跑按随机因素区别互作，单独扫一个 seed picking 不能辨全来源误差；同一 checkpoint 的离散准确率和漂移 log-PPL 噪声方向也不同。跨 DataDecide/Datablations 可见代理相关，但 OSCAR 尺度切换有反例，目标 8.7B 对照单运行并不校准普遍置信度。保同指标、交叉复测及目标 holdout，不把排名点估写成训练规律。

### [Order-Space Exploration v1](https://arxiv.org/html/2612.30508v1)

§§3–5、Fig.2/3：位置顺序噪声改变解码行动空间，只有精确且顺序一致的条件分布才有相同边际，不能套给实际 Dream-7B、LLaDA-8B 去噪器。较长序列受 EOS 次序影响，票选付额外采样；调过的 block 温度仍是有效对照。组内奖励多样性恢复只证明特定 GRPO 配置下的观测，不证精确、免费探索或通用迁移。

### [Content and Position State Tracking v1](https://arxiv.org/html/2612.31118v1)

§§3–6、App A/D：构造网络可同 prediction/loss/gradient，却经不同干预立刻暴露读取差异。固定目标、更改辅助任务比例，再测试固定位置训练与移位；真实模型只在筛选后的 runs 验方向，替换整个 contextual state 不唯一定位内部节点。三 seed 的合成任务不证一般因果方向或无 loss proxy 的普遍规律。

### [Decentralized Agent Swarms v1](https://arxiv.org/html/2612.31265v1)

§§2–6、Fig.11–12、App J：同仓与分仓比较随宽度变化，会争用文件并产生未复用工作，票数一致并非通过测试。四个 GPT-6-Luna 在 TB2.1 的一组运行对 horizon 做共享吞吐补偿，不等固定总成本；相近平均数与个别失败结尾共存。保 Ch82 的独立提交验证，不把指定停止协议当任意任务的优势。

### [Fictional Rewrite Pretraining v1](https://arxiv.org/pdf/2612.30115v1)

PDF §§4/6、Tables 3–5 中语言模型实证：两跳合成任务固定 token 重复不能解释所有收益；App I.2/T11 的格式匹配 identity 改写已追上部分差距，虚构桥接的剩余差不都归因于新知识。估计量与小任务的结果不代替生产数据的事实、授权或因果规模收益；只留格式、数据支持范围与等预算对照，不采用其他推论。

### [Item-Marginalized IRT v1](https://arxiv.org/html/2612.29610v1)

§§3–4、Fig.2–4、App D/E：用 2PL 分别积分掉条目或待测者能力；六个 MetaBench 校准组的几何与稀疏排名对照显示 item-rich 有改善，反转样本比例时传统方向仍可胜。全题库排名只是对应人口中的参照，答题选择性与题目分布仍进合同，不作普遍能力排名。

### [LCPO v1](https://arxiv.org/html/2612.30352v1)

§§3–4、Fig.2–4 与 Table 2：在定义好的等级域增加相对 hinge，并与同 reference 的 DPO/IPO/带 NLL 对照；换参考、偏好域或 judge 会改量尺。Qwen2.5 的 UltraFeedback／TL;DR 工作点只证局部训练轨迹，非硬性质量或抑制所有概率外溢。

### [Variance-Prioritized Replay v1](https://arxiv.org/html/2612.30181v1)

§§3–5：无回放、均匀回放与同采样预算的选择对照表明，同奖励组对比较学习常不提供区分；代理方差是预测，非观察到的下一步梯度。在 LoCoMo／LongMemEval／PerLTQA 的 silent forgetting 代理上读结果，不把未再答出当作权重内容被擦除。

### [Progressive Model Growth v1](https://arxiv.org/html/2612.30244v1)

§§3–4、App C–F：clone-depth 的残差门与扩宽时先更新新坐标区别基线；离线难度累计阶段与只生长/from scratch 比较。匹配 loss 的累计训练 FLOPs 不是包含离线打分与真实墙钟的预算，精确保持函数和跨 scorer 收敛未经验证。

### [Action-Diverse Agent Search v1](https://arxiv.org/html/2612.30423v1)

§§3–5、Fig.2–3：与 fixed beam/Best-of-N 比，扩展时优先多样真实动作，第一答案的可验条件是额外分支。开发集 generate-to-target 的 prompt/输出 token 节省不代表全费用，HLE/BrowseComp 的持出结果也受候选筛选和验收成本限制，不是同工具效应的普遍覆盖。

### [Assertion Inferability in Code Training v1](https://arxiv.org/html/2612.30583v1)

§§2–4、App B/C：受控移除验证与 deterministic call graph 形成对照，保留原 gold 跑法；抽查失败断言推断性并排除不支持项。测试覆盖不等完整意图，种子采样、任务大小和审计判断不同于对所有训练实例的保证；保同环境与验证标准。

### [Temporal Graph Edit and Retrieval v1](https://arxiv.org/html/2612.30707v1)

§§3–4：Add/Replace/Delete/Restore 提供受版本约束的证据采用资格，embedding 只提候选连接；能持久保留历史记录不等物理删除。HoH 一组固定评价有改善，但仍依赖上游编辑身份与适用目标正确、会增加日志和过滤成本，不推所有分布。

### [Active and Stale Memory v1](https://arxiv.org/html/2612.30884v1)

§§3–6、Tables 1–4：两周返回账户 A/B 逐臂 200，盲审检查回答是否采用 stale，异步 writer 等到既定回合后更新替代关系。同步读取耗时及报告的陈旧回答下降都不是全链路端到端质量或全租户保证；失误也可能来自实体绑定与推送时机。

### [LoRA Merge Perturbation v1](https://arxiv.org/html/2612.30167v1)

§§2–4、Table 2、App B：用公开 CLIP ViT-B/32 同一 pair 与固定系数做替换对照，合并 OV 对任务分数的影响大于替换 QK；是局部干预而非任意架构因果。未测 LLM、部署成本或学习合并规则；方向可作诊断，不跨任务归纳。

### [State Registers for Controlled Futures v1](https://arxiv.org/html/2612.30799v1)

§§2–4、Tables 42–44：保持动作/参数、对象、载荷与 continuation，去 Bellman bootstrap 对 direct Monte Carlo，受控模型对照支持该实现的差额。精确算子须有支撑集和相容动作，少量枚举因果模型不证明真实界面能精确复位或可提供同张反事实，计算也增加。

### [Soft Distillation from Thinking v1](https://arxiv.org/html/2612.31084v1)

§§3–5、Figure 2/Table 1：同一模型 thinking 路径采 16 次，给 no-thinking LoRA 对有限候选的软目标，与多数硬目标、散布打乱、单 rollout 分开。教师同意不等 truth，候选集熵与后续路由的收益需在同任务校准，不能外推开放回答和净推理省费。

### [Shallow Query Retrieval v1](https://arxiv.org/html/2612.29933v1)

§§3–6、Table 1：浅层 token 的匹配信息不等与完整向量空间相容；用 45k 无标签 anchors 做 attention readout 后 ridge，对七个具名数据集比较 nDCG 和 query encoding；重建误差不是排序的确定代理，索引维护与完整服务延迟仍另算。

### [Joint and Recipient-only Receipts v1](https://arxiv.org/html/2612.29983v1)

§§3–5/Appendix B：在事先声明的读权限/语法内，对有限开发不重叠组织分别比较细粒度和组计划；宽多请求条件出现收益反转。有限接受样本与语义范围不能证明实现完全无泄漏，不使用也不复述绕过步骤。

### [Lexical Session Memory v1](https://arxiv.org/html/2612.30095v1)

§§4–7、Table 1：同管线只调整粒度与表示，受控 LoCoMo／LongMemEval 和 iid 玩具假设分别支持方法与边界。罕见字面词强并不证明自然改写或通用实体联结，更不是授权事实回写；词项断裂时保普通检索和来源核验。

### [Normalized Text Retrieval v1](https://arxiv.org/html/2612.31336v1)

§§2–6：17M/68M/150M 在受限数据中的检索、压缩与单位成本并报。BEIR 的 late-interaction 是最终组合，不把最终排名差归给单一步骤；多语言、否定词和异体形仍需任务独立重验，不推出生成模型应做同样处理。

### [Cooperative Evidence Branches v1](https://arxiv.org/html/2612.30161v1)

方法、Table 1/Fig.3–4；同 planner 区分按 2K 限额选出的证据与不封顶全量，较稠信息和更大预算能使全读反而占优。固定模型与三次重试的对照不证真实并发、权限或广义分工收益。

### [Role-private LoRA Core v1](https://arxiv.org/html/2612.30585v1)

§§4–5：校准共同左右基底后各角色独立小核心；与全共享和各自独立比较控制参数规模。训练参数较少不消除 rollout、显存或通信，消息长度仍主导部分成本。不能从选定轨迹推通用租户或技能兼容。

### [Action-only Evaluation v1](https://arxiv.org/html/2612.29776v1)

§§3–4、Table 1/§6：模拟决策有 600 条、仅 12 scenario clusters；两种门在全部测试条件均拦下 28 个不正确同意；探索子组的误差是不必要澄清，差异的聚类区间跨零。不据这些样本推等价、安全或通用错误率。


### [Stacking LLM Inference Optimizations v1](https://arxiv.org/html/2612.29477v1)

§§3–5、配对配置表和输出质量对照：验证宽度增加后，权重读取由更多位置分摊，单项低位权重效果不能外推到组合。单开关仍适合识别局部成本；选择部署配置要在同负载独立搜索端到端结果。作者静态格点和 Ada 参考仅覆盖受测硬件、数据与模型；不省略精度和尾部延迟。Ch56 增加组合计价而非将单项收益相加的条件。

### [Perry v1](https://arxiv.org/html/2612.29939v1)

§§III–VI/VIII、Fig.3–12：减少关键小块等待不能让 DMA 和 GPU scatter 消失；按可合并性和阻塞路径选方式。取单系统和具体访存条件作依据，不外推所有互联。

### [Spec-MK v1](https://arxiv.org/html/2612.30452v1)

§§4–5、T10–11：B200、Qwen3-1.7B、batch1 的同模型配对，有四个较低命中的公开集关闭预计算更快；合并 launch 与 precompute 是不同收益项，不外推多请求。

### [Caesura v1](https://arxiv.org/html/2612.30744v1)

§§2–5：仅预计 Decode 释放能让期限内请求入场时牺牲部分批处理，收益需与等待转移同算。大模型 TP2 B300、模拟器和另一组 H200 模型结果分属不同证据，不能合并成服务承诺。

### [Obligo v1](https://arxiv.org/html/2612.30793v1)

§§2–4、T2–4、App A.3/D/E/G：warm 保护是软条件，编辑只保匹配前缀，驱逐后仍要计未来恢复开销，不等于两份状态始终驻留。某些组合首轮尾延迟明显变差，不能直接承诺通用 SLO。

### [VAJP v1](https://arxiv.org/html/2612.29977v1)

§3–5 的同模型实验：连续块 mask，正则项只用在视觉流；视觉预测 R² 高并不保证逆动作能分开。四个受测域不等开放物理世界，使用动作的一致性评价不能由重构质量代替。

### [Solis v1](https://arxiv.org/html/2612.30630v1)

匹配试验与真实任务分开：同一模型融合模态，各 temporal chunk 有独立噪声水平；只把预测缓冲当候选，实际反馈后才提交。受控消融收益弱于组合结果，不拿实验室任务外推。

### [TacFRS v1](https://arxiv.org/html/2612.30045v1)

方法、Table 1 及 App D.5：四项实验室任务的控制结果与 GPU timing 分报。共享修正并不在每个任务上都胜过基础策略；传感误报、额外修正成本和不同接触条件需独验。

### [Compositional VLA v1](https://arxiv.org/html/2612.30380v1)

评测的隔离技能、外部排序、已见自主和新组合四组不能互代；固定初始化时仍发生把过期完成当当前进度和提前切步。checkpoint 选择也不同，不能称任意新任务可泛化。

### [Open and Closed Driving Evaluation v1](https://arxiv.org/html/2612.29585v1)

相机条件与外部配置一致的十条 CARLA 路线对照：DriveMoE 的开放环变化在此闭环未检测到，TCP 并不同样；除 clean 外每格仅单次，不能据无显著差异证明等价或上路安全。

### [PITA v1](https://arxiv.org/html/2612.30448v1)

§§2–3/5、T3–4、App D/E：受控 latent 基线与 VQA 对照的任务和训练成本分别报告。图像入口无预先编码不等整个系统没有 tokenizer 或训练教师。

### [JEPath v1](https://arxiv.org/html/2612.29746v1)

条件包含固定姿态、目标和历史；50 张留出地图、有限 rollout 的对照并非图像独立导航或真机成绩。

### [Padding-aware Deterministic Speculation v1](https://arxiv.org/pdf/2612.31105v1)

§§3–4、Fig.4–9：固定 128 target positions，自适应最大深度 3；H200 上 Qwen3-32B BF16 TP1 的混合负载并非总胜，饱和 batch 的基线可更快。token ID 及 logprob 复验在指定缓存和切片开关下，不保证任意内核或随机实现。

### [NoC FlashAttention Backward v1](https://arxiv.org/html/2612.30497v1)

§§2–4、App F：Blackhole 单卡及八卡 nanoGPT 反向路径，对比实际 stock 两遍及独立的理论 DRAM 界。因果布局和精度有约束，不按片上结果推其他 GPU 或工作负载。

### [ShLoRA v1](https://arxiv.org/html/2612.29764v1)

§§3–5、App M：匹配秩、同数据与 prompt 隔离；参数、kernel 和整服务成本各算，租户常驻和队列也贡献收益。大部分单训练和单节点实验不能保证高并发或 TTFT。

### [CalTree v1](https://arxiv.org/pdf/2612.31111v1)

§§2–5、T3、App K：除受限变换外排序不保持路径分配；小校准器按回放估接受概率。A100 上一个 proposer 家族的离线范围，CPU 建树也涨；高 batch 时普通 AR 仍可能更好，不能推全局吞吐或 token-identical。

### [QuotaAccept v1](https://arxiv.org/html/2612.31275v1)

§§5.2–5.5、T1–4、附录：单节点顺序接受目标只在独立草稿、解码前决策等条件下成立。BF16、固定小树和 batch1 有接受改善，不保证 verifier 成本或自适应树。

### [Hardware-profiled Mixed Quantization v1](https://arxiv.org/html/2612.31117v1)

§§3–5、T2–3：针对 ET-SoC-1 的实测短 Decode 与同存储档比较，并列模型分数；格式转换与 ISA 混合代价可抵销收益。另测了指定 prompt 的 Prefill，但未测完整多并发线上请求或别的芯片。

### [LLM-Codec v1](https://arxiv.org/pdf/2612.30101v1)

§§III–V、Fig.6–9：RTL 与综合仍只是给定工艺及目标频率；H100/TPU 与 8192 上下文的数据是模拟器，不是有该芯片的真实集群。PPA、误差与资源不能拆开看。

### [AGEN-Compiler v1](https://arxiv.org/html/2612.29913v1)

§§III–V、App A/C：Gemmini 与 Trainium2 不混报；已有专家引导的 kernel 迁移到未见 shape 时并非普遍胜过 vendor。维护注册、结果验证与后端专用规则仍收费。

### [Shortcut Relocation v1](https://arxiv.org/html/2612.30240v1)

§§3–5、App A/C–E：在固定基线下约束中心化交互和策略保留，成对对象回答改善不等空间推理解决；2268 对复用 756 个事实，且全局池化仍损失身份，不是表示因果解缠证明。

### [GRNTok v1](https://arxiv.org/html/2612.30152v1)

§§3–4、T1–4：固定布局与 bits/patch 的同分辨率对比和更高分辨率的最好结果不得混用；更稠预算对先验规模/步数有代价。两两互信息下降不能代替联合熵结论。

### [RelVerify v1](https://arxiv.org/html/2612.30140v1)

方法、T1–2：从语言和初始状态产生带类型关系转换，检查可观察谓词。500 个固定 LIBERO episodes 的错误检测和真实子集分开，预定义关系与噪声视角仍会限制判断。

### [CCD v1](https://arxiv.org/html/2612.30570v1)

§§2–5.4：高分近邻从筛过的高支持集得到，同模型贪心最终一致可以是同错，不等语义真值。额外向量代价和任务内同预算基线分开。

### [THIRD-ARC v1](https://arxiv.org/html/2612.30616v1)

§§3–4、Fig.4/T2：机械记录网格变化，两位外部评审；回放中仅补一个已选错误观察，个别关卡及模型改善。不是随机化跨机制效果，也未直接读模型内部感知。

### [HadaSmooth v1](https://arxiv.org/html/2612.31016v1)

§§2.2–4.5、T1–2/App B：在主干和 head 之间以训练时旋转处理方向集中，可折叠到部署；9B MoE 受控训练略改变验证损失。分离梯度路径可能降低被统计的极值，却因 SwiGLU 别处的离群使 W8A8 更差。不能从代理数推出全服务零成本。

### [SpecLM v1](https://arxiv.org/html/2612.30721v1)

§§3–4、T1/T3：待执行队列空时可覆盖依赖等待，未接受版本不能批准效果。十项代码任务中，四代理相较单代理耗时更短、每任务成本更高；Lean 证明是另一组任务；不推规模化吞吐或恢复保证。

### [Delta Steering v1](https://arxiv.org/html/2612.29747v1)

§§IV–IX、TII/IV（匹配／打乱在 §VIII）：共享架构对照；提示匹配的缩放不胜打乱对照。未做 token 对齐，秩、norm、位置不能按同一个因果排序，改进的抽样不确定性高。

### [Post-training World Models for Control v1](https://arxiv.org/pdf/2612.29520v1)

确版 PDF 的 §§3–5、T1–2（[同版 TeX](https://arxiv.org/src/2612.29520v1)）：用终止距离比较 world model 的成对扰动，固定 CEM。低预算／标准预算各看原模型，对照方法仍在个别环境领先；匹配交互量不等匹配总算力，未测实物。

### [Drift-WAM v1](https://arxiv.org/html/2612.29867v1)

§§4–5、T1–3/App D：对齐真实未来特征与单步行动训练分别付费；与原单步基线、蒸馏方法和其他 VLA 都有差别。chunk 时间不等实机闭环时延。

### [Progressive Sparse Forcing v1](https://arxiv.org/html/2612.30683v1)

§§2–4、T1–3：三次 LIBERO 训练及偏移对照与驾驶开放环不同；FP16、kernel 和实际单步时延需按配置核，处理 token 减少不等所有模型等价或加速。

### [SkipDreaming v1](https://arxiv.org/html/2612.29704v1)

§§3–4、T1–3：仍要先感知训练，再付特权策略和 DAgger 交互；规划分数、实际闭环结果与真机安全不能合并，latent 和传感差异仍在。

### [PAT v1](https://arxiv.org/html/2612.30937v1)

§§3–5、T1–2/App E/G：HalfCheetah 采用成对种子，传播指标改善但远 horizon 的置信范围及极端误差不同，Reacher 小试不能迁移；把离线参考成本也计入。

### [DAPC v1](https://arxiv.org/html/2612.30083v1)

§§3–7、T1–3/App F/G/J：跨步联合归一化可能翻转符号。π0 的 LIBERO 评估有 suite 与预算差异，严格配比的训练只在部分组重复；可学习 critic 并非各组都占优。

### [CrossMemVLA v1](https://arxiv.org/html/2612.30283v1)

§§III–IV、T I–IV：当前局部 tokens 和 phase/status 不是一个缓存。17 项基准和三个双臂真机任务分开，Drawer Search 仍弱，依赖传感及示范，不能当长时记忆可靠性保证。

### [EvaluatorWithin v1](https://arxiv.org/html/2612.30320v1)

§§3–4、T1–3：同已执行轨迹上变 token 选择、对齐、norm 和聚合；事件预测的差异不证明实际行为变好，实机敏感性仅有窄范围。

### [SparseDFlash v1](https://arxiv.org/html/2612.30324v1)

§§4–5、T1–3/App E：同草稿权重对照，完整冷历史仍保存。长 caption 与短 QA 可摊销机会不同，有限精度、检索与持有费用未消失。

### [FLUX.2 Representation Counterexample v1](https://arxiv.org/html/2612.31026v1)

§§3–8/10、T1–3/App G：一层的 503 个外部标记样本上，均值由少数大幅响应和正负抵销形成；干预效果需与保留对照比，不能推普遍特征数或非线性尺度规律。

### [DYNAMO v1](https://arxiv.org/html/2612.30573v1)

§§3.1/7.3–4/8–9、T1/Fig.13–19：隔开同面积设计模型与独立的 H100 数字对照，映射随密/稀和长上下文变，查表占 bank 使最大批次下降。DRAM 模拟、Verilog 与综合不是实测芯片。

### [ExactTTO v1](https://arxiv.org/html/2612.31005v1)

§§3–6.5、T3、App B/C/J：先做有界的候选预筛，需精确时回到 FP32 固定次序与 fallback；这不使 TF32 精确。持久重放、带输入更新和单请求待分别核，部分 B1 无净收益。

### [Decision Certificates v1](https://arxiv.org/html/2612.31172v1)

§§II–VI/VIII–XI、T1：optimistic refinement 只界定同验证器在剩余组预算下能否决定，非世界真值保证。历史 replay 少的是源组请求，不等网络次数或 latency。

### [PGR v1](https://arxiv.org/html/2612.29759v1)

§§3–5、App D：临时评价 token 不写入继续生成历史，单独 LoRA 学读出；离线训练、prefill 与读取成本仍在。Qwen/Muse 跨样例、规模结果不一致，匹配任务才可比较不同预算。

### [OS-Native Agents v1](https://arxiv.org/html/2612.29976v1)

§§3–5、T2：Android 三次运行同时改变事件入口及工具调用，不能把合成任务增益只归一个步骤。不从功能成功推出任意应用有同等 API 或权限保证。

### [ProvMem v1](https://arxiv.org/html/2612.31089v1)

§§2–3/5.2/6–7：终态配对的受控合成工具轨迹验证历史证据有差别但结果可相同，不能声称真实效果更安全。授权/执行服务可信是外部假设，只保留防御设计边界。

### [Cedar Governance Compilation v1](https://arxiv.org/html/2612.29911v1)

§§2–4、T2–3：固定政策实验的三层判断采用不同试验；工具字段之外的可观察状态会影响结果。允许／拒绝不推后续动作，合成域不代替实际政策。

### [Argus v1](https://arxiv.org/html/2612.30197v1)

§§3.1–3.5/5.1–5.2、T2–3：三个适配器使用统一政策；小模型串行调用不一定更快，完整组仍有失败，不写零泄漏或生产保证。只留防御架构与评价范围。

### [VeriOps v1](https://arxiv.org/html/2612.29465v1)

§§2–4、§6/T4–6：只采用 lineage 与冻结投影；159 条带盲标签的评估与较宽服务组合不是同一样本，排名并列和投影语义变化可影响判断。不推全局 judge 可靠性。

### [EnactPhys v1](https://arxiv.org/html/2612.29952v1)

§§3–5、T2–3/App G/I/J：匹配 backbone、观察、seed 和场景，约束为短序列与初始 mask；效果建立在视觉和人工代理上，不等可执行控制或已在环境部署。

### [Quantized World Model Rollouts v1](https://arxiv.org/html/2612.29741v1)

§§2–3.4/5、T1–3：18M LeWM 同组矩阵近两位，但全模型仍约 7.54 bits/param，实验解码回 FP32，未证明部署显存或速度。五步累计误差经初步校正仍有分布变化，另一校正规则越过拟合失败阈值；PushT 固定 planner 对照的任务收益不是一般精度定律。

### [STANCE v1](https://arxiv.org/html/2612.30257v1)

§§3–6/8、T1–4/13：固定地面、真实摩擦参数输入、匹配初始状态下分别看残差路由与力约束；熟悉平面密集训练能弥合部分差距，未见摩擦的结果依赖已知参数。软 gate 不保证消除悬空等失败，每次更新较慢，实机仅离线结果。

### [Belief Filtering under Aliasing v1](https://arxiv.org/pdf/2612.30235v1)

§§4–6、T2–5：24 状态闭环上可算精确 Bayes，短窗、滤波和真值规划分开。简单漂移可用多滤波器恢复但成本随数量涨，正常条件效果反降，其他环境后验还原差；不能从探针推通用控制。

### [The Halt Vector v2](https://arxiv.org/html/2608.28859v2)

§7、App D.4/T13/T20：150 题 12 epoch 的输出相对 baseline 是 +0.2% 较长、非 −0.2%；burst 合并区间为 22–27%。只采用勘误边界，不改变其他干预口径。

### [Learning to Stop v2](https://arxiv.org/html/2609.31619v2)

限制明确 Qwen3-4B/GPT-OSS-20B 在 LiveCodeBench 的下降，v2 不承诺 matched accuracy；[既有 09-28](../../09/28/README.md)已保留准确率权衡，不移动旧日。

### [Spinning Straw v2](https://arxiv.org/html/2612.04365v2)

§5.4/T5、§7：非演绎步骤和打乱逻辑仍有部分 ProofWriter/FOLIO 收益；留出 BranchProof 英语任务对顺序更敏感；非演绎步骤与打乱顺序在 formal Web of Lies 的收益不同。等样本数不等预算，否定分布、选择及代码退化需分开，[12-05](../05/README.md)原小范围判断保留。

### [SP-ECO v4](https://arxiv.org/html/2612.16465v4)

§§3–7、T3–5/T14：联合规划共享预算、专家副本及执行图可改部分 decode；在标不出设备 SKU 的隔离对照中额外复制、图嵌套和预留执行单元均付费。仅核当前有效版本，不采用已撤回版本，不泛化。

### [WAM4D v4](https://arxiv.org/html/2606.14048v4)

§§3.2–4、T4/8/11/13：训练期深度监督作用留在登记状态，动作 query 仍由 RGB 历史计算，运行不付完整深度／未来视频 decoder 并不免 prefill。分别看成对任务及十次真实子动作；表中复用行不是新复跑。

### [CloudEdge v4](https://arxiv.org/html/2608.00569v4)

§§3–6、T1–3：三种子模拟和小范围 Franka 实验；仿真 RTT 不等 camera-to-action，局部动态验证不能概括网络与环境。

### [CAR-KV v2](https://arxiv.org/html/2612.01105v2)

§§IV–V、Fig.5–11：30 条 DocVQA 各三轮，BF16 Qwen2.5-VL-7B，RTX4090 到 Orin，限速和 RTT 单独设定；比较送出成本、后续轮重读和 ANLS，不能把不同传输软件混作机制增益。

### [TempoKV v2](https://arxiv.org/html/2610.15324v2)

§§3.3/4.4、T6–7：同 BF16 trace 的 Self-Forcing 对照下，直接 QAO 校准成本较高而误差改善窄，密集 INT4 predictor 可更慢。只作 codec/cache 工作点差额。

### [SuperFloat v1](https://arxiv.org/pdf/2612.29673v1)

[较早官方 release](https://api.github.com/repos/superfloat/superfloat/releases/tags/tpami)已有该格式；确版 §§III-D/IV/V/H 的 ResNet-56 重跑未复得大幅不稳定，高粒度下零初始化问题与尺度吸收另测；不能折叠无前置归一化的路径。Sky130A 布局及 STA 不是流片实测。

## 5. 缺口与下一步

- Anthropic [官方模型发布线](https://platform.claude.com/docs/en/release-notes/overview#december-21-2026)标有 12-21 名义日期；带时钟的[官方帐号发布](https://x.com/claudeai/status/2135097185549070631) `19:36Z`、公开 [OpenRouter catalog](https://openrouter.ai/api/v1/models)该版本 `created` `18:22Z` 分别是广播、代理记录，均在北京 12-22，不能倒推网站首公开。对[对齐报告入口](https://www.anthropic.com/research/aligning-claude)、[政策试行入口](https://www.anthropic.com/news/piloting-a-speed-limit)和[宪法变动](https://www.anthropic.com/news/updating-claudes-constitution)，通用 `datePublished=00:00Z` 与页面名义日同值，不当成可独立证明的正文公开钟。相邻日的精确文章路径未取得同期公开捕获。需有日期域明确的厂商首方发稿/制品回执，届时只重开对应主题和真实归属日；今天不采用相关技术判断，不下移其它报告日期。
- Google Research 的 Pubs 只有团队、方向和年过滤，官方站点地图的更新时间既不完整，也不是首公开。取得同期官方日级论文记录或具名作者原件才定点补查。混元只在用户解除暂停后查当窗官方「全部」，没有改走备用入口。
- FAIR 的近期出版卡片可查；没有可复查的完整逐日编年。后续有官方分日清单或有本窗日期的作者原件时只查具体条目。
- 上述外部限制分别隔离为本窗终态保留项：不用于正面证据、不进入 Books、不支撑无遗漏判断；新增匹配原件只定点重开。

## 6. 复核

复核者：`daily22_audit`（独立智能体）
结论：通过

独立读取 §2–5，核对 96 个候选家族与各自证据段，确认 39 项深入、57 项标准及三处实际 Books 写后边界。原始入口抽验覆盖 12 个 arXiv 分类的 36 段计数和 36 个停止 ID；回看 6 个跨主题排除题摘，并针对具名早稿、重要修订、撤回边界、三处书稿差额和机构日期限制定点开原件。不把抽查称为通读所有正文、复现实验或无遗漏。

复核纠正了 Voyager 的第三方入口、TriAD 的历史锚点与直接提交对照、个别稿件的实验表和评价口径，以及 FAIR 单次访问失败的范围。机械检查：V3 validator、42 项窗口测试、正文候选与证据段一一对应、相对链接与标题锚点、`git diff --check` 通过。
