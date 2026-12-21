# Daily Research — 2023-10-21

**规范：** V3
**窗口：** 2023-10-20 ～ 2023-10-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T19:35:56+08:00

## 1. 结论

北京时间 10-20 的 arXiv CS 回放含 New、Cross、Replacement 三段共 638 条。22 个家族已独立验收：12 项标准审阅（含 3 个制品发布事件）、1 份深入审阅的训练报告和 9 项实质修订。重点是 DALL·E 3 的重标消融：受测结果随评估用的描述类型变化，不能把产品跨代差额归给一项重标。REFT 分开易失快照与持久恢复；人类事实核验分开准确率与判断时间；Qwen 的脚本恢复语法可读，不代表训练已能运行。Eureka 和 Habitat 只计当窗制品，中文 Backpack 只计比 6 月公开前稿新增的训练对照。无需改 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,481 项、本窗 0；同期 Research API 的有用策展页两条均为旧项；具名训练报告[首批可见捕获](https://web.archive.org/web/20231019182649id_/https://cdn.openai.com/papers/dall-e-3.pdf)正文完整，见[确版核查](../_sources/daily-20231021/DISCOVERY.md#机构切片与两个原始发布) | 受阻 | 报告入表，窗前产品公告和评价制品不重计；Research 其它分页仍缺 |
| SRC-ANTHROPIC | [当窗 12:13Z Research 存档](https://web.archive.org/web/20231020121307id_/https://www.anthropic.com/research)实取原页，最新可见日期为 10-17；对照当前公开目录 | 受阻 | 只关闭存档可读切片，未恢复本日后段目录或具名当窗研究 |
| SRC-GOOGLE-AI | [Google Research 10 月页](https://research.google/blog/2023/10/)与 [DeepMind Publications p9](https://deepmind.google/research/publications/page/9/)；同日 Napa 在广告 SQL 仓库，SNNK 已有 10-14 公开同题论坛 | 受阻 | 二者不计新候选；缺同期 Pubs 目录和 SNNK 可绑定早公开正文，见 §5 |
| SRC-META-AI | [10-20 官方发布](https://ai.meta.com/blog/habitat-3-socially-intelligent-robots-siro/)与 [Habitat-Lab v0.3.0](https://github.com/facebookresearch/habitat-lab/releases/tag/v0.3.0)配对；HSSD 具名版本、HomeRobot 和旧 Publications 的日期切片另核 | 受阻 | 具名发布已处置；旧 FAIR Publications 无同期快照，非整站覆盖 |
| SRC-QWEN | 现站同期 CDX 空；主支限窗列表与公开 PushEvent、三份具名差分定点，[训练脚本语法修复](https://github.com/QwenLM/Qwen/commit/3e63f107fa072858ae863cc35293707e0a000f09.patch)入表 | 受阻 | 主支/具名事件不代同期技术目录，静态语法不代训练 |
| SRC-DEEPSEEK | [Coder 仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)对象创建于 10-20 06:38:01Z；现主分支截至窗口的提交及 releases API 空，主页 exact CDX 空 | 受阻 | 未取得同期原公开树、公告或确版制品，不收对象创建 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)现行可见载荷、同期 CDX 与 Cookbook `master` 当窗空切片 | 受阻 | 缺同期可枚举技术目录或具名确版，不由仓空推各面无发布 |
| SRC-TENCENT-HUNYUAN | 批次授权下来源暂停，未访问 | 受阻 | 仅在用户恢复来源时重开，不作无命中证据 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现页、同期 CDX 与 ChatGLM2 主支当窗空切片 | 受阻 | 缺同期目录或可确定为本日发布的原始材料 |
| SRC-BYTEDANCE-SEED | 官方 2023 论文查询实取 11 条、无续页；唯一目录日期命中为 SALMONN，其 [arXiv](https://arxiv.org/abs/2310.13289v1)公告归 10-23、[13B 具名权重历史](https://huggingface.co/tsinghua-ee/SALMONN/commits/main)在 10-08 | 受阻 | 题录不能替当窗公开全文，也不证明 2023 日目录完整 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)现页、同期 CDX 与 `release/v1.5` 当窗空切片 | 受阻 | 缺同期技术目录或可定日具名原件 |
| SRC-XIAOMI-MIMO | [官方 2025Q1 披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)给 MiMo 研究线 2025-04 的首发 | 不适用 | 只限 MiMo，不代小米其它研究 |
| SRC-MINIMAX | 实取[官方 Blog](https://www.minimax.io/blog)现页，官网 exact CDX 无同期命中 | 受阻 | 缺可定日历史目录或技术原件，不由公司里程碑推当日覆盖 |
| SRC-ARXIV | [同期 CS 原榜](https://web.archive.org/web/20231020143249id_/https://arxiv.org/list/cs/new) New 334 / Cross 48 / Replacement 256，逐段按主题及相邻标题补检，以确版和原榜归属；[查证](../_sources/daily-20231021/DISCOVERY.md) | 已检查 | 只限本日注册主题切片，原榜条数不等候选或全文数量；早附件限制见 §5 |
| SRC-OPENREVIEW | 具名定点核公开时间及相同核心，包含 Eureka、Habitat、SNNK、EFT 等早稿 | 受阻 | 部分首批固定附件未取得，不能拿最终会版填补具体版本差 |
| 表外：[NVIDIA 研究发布](https://blogs.nvidia.com/blog/eureka-robotics-research/) | 10-20 Eureka 仿真制品发布，对应主榜 #307；同题 OpenReview note 已于北京 10-14 公开 | 已检查 | 定点同一家族，不作 NVIDIA 全站扫描 |
| 表外：[AILab-CVC 项目页](https://ailab-cvc.github.io/seed/seed_llama.html) | 10-20 开放 SEED-LLaMA 8B/14B 制品，[原 HF 仓](https://huggingface.co/AILab-CVC/SEED/commits/main)两个 pretrain 记录均在窗内 | 已检查 | 不是字节 Seed，也不是 10-04 根论文的重新首发 |
| SRC-STANFORD-CRFM | [10-18 原发布](https://hai.stanford.edu/news/introducing-foundation-model-transparency-index)和[十月原计分板](https://crfm.stanford.edu/fmti/October-2023/index.html)与 #312 同族 | 已检查 | 10-20 arXiv 本身不是指数首发，不重收 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GPT-4 Doesn’t Know It’s Wrong v1](https://arxiv.org/html/2310.12397v1) | 2023-10-20 | 把谁给纠错、谁决定停止与额外采样拆开；可检查图着色中，自己批准停止不等真正正确；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 反馈独立性](../../../../books/part-07-agent/80-reflection.md#feedback-来源决定价值) |
| [MASFormer v1](https://arxiv.org/html/2310.12442v1) | 2023-10-20 | 保留少数全局注意力层恢复跨块读取，但放在哪一段以及多放一层的收益需实测，不以同样跨度替任务验收；2+2+2=6 | 标准完成 | 仅报告：[Ch22 访问图](../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)下的具体试验，而非通用层位规则 |
| [REFT v1](https://arxiv.org/html/2310.12670v1) | 2023-10-20 | 将训练步一致的高频易失快照、存活节点上的保护与低频持久副本分开；恢复读入慢仍可能因少滚回改变总故障损失；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 保存与恢复开销](../../../../books/part-04-training-system/35-checkpoint.md#保存频率是故障成本权衡)，易失内存不能替持久提交 |
| [Eureka 仿真制品发布](https://blogs.nvidia.com/blog/eureka-robotics-research/) | 2023-10-20 | 开放对奖励提案进行仿真训练、独立评价的配套制品；人偏好与速度指标可反向，不由程序可跑批准真实动作；2+2+2=6 | 标准完成 | 仅报告：[Ch31 独立奖励评价](../../../../books/part-04-training-system/31-rlhf.md#evaluation-必须独立于-reward-model)的仿真案例，不改实机门槛 |
| [AutoMix v1](https://arxiv.org/html/2310.12963v1) | 2023-10-20 | 从上下文读局部核验信号再决定采样或升级，核验不是准确率真值；相对调用价值依赖模型价比和验证集；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-GATEWAY` [Ch62 候选资格与级联](../../../../books/part-06-ai-infrastructure/62-gateway.md#学习式路由先限制候选再优化效用)，保留 v2 引证但本日不混 v2 实验 |
| [Habitat-Lab v0.3.0](https://github.com/facebookresearch/habitat-lab/releases/tag/v0.3.0) | 2023-10-20 | 发布版将同任务的人形代理、策略伙伴和真人接入分开；人参与仿真不等物理人机协作，碰撞与完成效率须分别验；2+2+2=6 | 标准完成 | 仅报告：Ch26 仿真协作制品发布，旧论文和真机事实不重复 |
| [SEED-LLaMA 8B/14B 制品发布](https://ailab-cvc.github.io/seed/seed_llama.html) | 2023-10-20 | 从描述离散接口变为实际开放供下游绑定的 checkpoint；具体版本和可用运行件是新事件，不是论文机制再发表；2+1+2=5 | 标准完成 | 仅报告：Ch23 [共享离散协议](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享离散编码协议)不新增模型或质量断言 |
| [MAF v1](https://arxiv.org/html/2310.12426v1) | 2023-10-20 | 多方面反馈改的是候选诊断，带 oracle 早停会换评价权限，不可将两种工作点合并；2+2+2=6 | 标准完成 | 仅报告：Ch80 已区分反馈、停止和验证，留典型反例 |
| [CLAIR v1](https://arxiv.org/html/2310.12971v1) | 2023-10-20 | 只从参考字幕推断语义一致性的评分可改善部分人评相关性，但没有看到原图，不得授客观视觉真值；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 代理的参照与人口](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口) |
| [Speech LM ICL v1](https://arxiv.org/html/2310.12477v1) | 2023-10-20 | 先用可在示例里复见的目标话语训练深软提示，再让测试语音只复用标签映射、不重复目标话语；2+1+2=5 | 标准完成 | 仅报告：Ch23 的音频表示/临时读出个案，不成为默认路由 |
| [Self-Verification v5：版本差额](https://arxiv.org/html/2212.09561v5) | 2023-10-20 | 重要修订（Replacement #428）：v5 新增条件选择评价，已有正确答案的池子和全体生成不同；不重复评分 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 停止策略](../../../../books/part-07-agent/80-reflection.md#stopping-policy) |
| [Patch Diffusion v2：版本差额](https://arxiv.org/html/2304.12526v2) | 2023-10-20 | 重要修订（Replacement #473）：增 ImageNet 同步数、带和不带 CFG 以及 LSUN 同类 latent baseline 的反侧；不重复评分 | 深入完成 | 仅报告：Ch24 训练空间与采样条件的补充对照，不覆盖旧机制 |
| [Prompt Diffusion v2：版本差额](https://arxiv.org/html/2305.01115v2) | 2023-10-20 | 重要修订（Replacement #474）：新增对 ControlNet-FT 同步数但不同条件的六项量尺，正向和反向结果并存；不重复评分 | 深入完成 | 仅报告：Ch24 的视觉条件对照，不批准统一替换 |
| [Logic-LM v2：版本差额](https://arxiv.org/html/2305.12295v2) | 2023-10-20 | 重要修订（Replacement #490）：新增专家制题工作点，修订后的可执行率和可执行子集的正确率可以反向；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 意图与规范](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#形式验证先证明所提交规范意图忠实度仍需独立验收)，[Ch80](../../../../books/part-07-agent/80-reflection.md#feedback-来源决定价值)保留独立反馈门 |
| [Voyager v2：版本差额](https://arxiv.org/html/2305.16291v2) | 2023-10-20 | 重要修订（Replacement #503）：新增技能检索 top-k 审阅及版本敏感性，不等动作成功率；不重复评分 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 构建与召回失败分责](../../../../books/part-07-agent/77-memory.md#先分开-construction-与-retrieval-failure再选择-memory-结构) |
| [人类事实核验：解释与检索 v1](https://arxiv.org/pdf/2310.12558v1) | 2023-10-20 | 将人类核验的准确率与耗时分开，显示较快的生成解释可在解释错误时引导错误判断；2+2+2=6 | 标准完成 | 仅报告：Ch66/76 的具名人评对照，不从一个数据集导出解释优先规则 |
| [中文 Backpack v1](https://arxiv.org/pdf/2310.12751v1) | 2023-10-20 | 重要修订：比 6 月已公开的中文实现与课程报告，增加训练更长、双方从头训练的 small 对照，新旧比较中的相对次序翻转；不重复评分 | 深入完成 | 仅报告：Ch12 的局部模型对照，不重收字级预测机制或推出通用嵌入合成规则 |
| [参数共享语言模型的步数调节 v1](https://arxiv.org/pdf/2310.12818v1) | 2023-10-20 | 在重复同一组参数的模型里以步长补偿更少迭代，但质量随步数减少可陡降；2+2+2=6 | 标准完成 | 仅报告：Ch17 块语义的特定共享布局，不把未共享的 Transformer 层直接跳过 |
| [RETRO 预训练研究 v2：版本差额](https://arxiv.org/pdf/2304.06762v2) | 2023-10-20 | 重要修订（Replacement #464）：增 NQ 零样本中分别做指令微调的对照，不将后训练增量混入预训练检索；不重复评分 | 深入完成 | 仅报告：Ch76 的工作点，不改变检索与训练的职责区分 |
| [MEFT v4：版本差额](https://arxiv.org/pdf/2306.00477v4) | 2023-10-20 | 重要修订（Replacement #511）：新增可逆激活、低比特权重及参数 offload 的对照，不能只以一类显存比另一类；不重复评分 | 深入完成 | 仅报告：Ch30/39 的局部组合实验，不推普遍吞吐或质量优势 |
| [DALL·E 3：Improving Image Generation with Better Captions](https://web.archive.org/web/20231019182649id_/https://cdn.openai.com/papers/dall-e-3.pdf) | 2023-10-20 | 固定图像与生成训练设置，换训练文字的长度／来源／配比，再分别用原始与合成文字评价；同一生成标签也会改变训练和评估的人口；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 过滤与重标](../../../../books/part-04-training-system/27-data.md#sieve-caption-as-selection-signal)的直接前后文已区分替换、筛选及目标验证；用本报告留具名混合反例，不重复写 |
| [Qwen 微调脚本语法修复 3e63f10](https://github.com/QwenLM/Qwen/commit/3e63f107fa072858ae863cc35293707e0a000f09.patch) | 2023-10-20 | 重要修订：延续[前一日公开合入](../20/README.md)，父版欠缺条件表达式的另一分支，到确版恢复脚本解析；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 加载与恢复验证](../../../../books/part-04-training-system/35-checkpoint.md#load-成功不等于-restore-正确)，不把语法通过当内存/训练收益 |

## 4. 证据与知识整合

### [GPT-4 Doesn’t Know It’s Wrong v1](https://arxiv.org/html/2310.12397v1)

§§3、4.1–4.3、Figs.2–3：外部图校验器批准停止时，二值反馈、单一反例和全反例三个条件没有显著差异；模型自己验停的 100 个问题中只有 4 个触发停止，均不正确。把所有自评中间答案重新交外部真值挑选，约 40%；独立 15 份、温度 1 的候选也约 40%。后者温度/上下文不同，不是精确等 token；替换停止权、给更多尝试和提升自评能力不是一件事。开销包括历史、检查及未采到可验候选的代价；在其他领域没有可用验证器不能照搬。与同月较早 Cannot Self-Correct 家族不同，这里只留图着色、按停止提取的对照。

### [MASFormer v1](https://arxiv.org/html/2310.12442v1)

§§3、4.2–4.3，Tables 1、4：局部块之外由少数层完整读取历史，不必每层重复全图。ArXiv 语料 full 的注意力预算代理 1,610M / PPL 8.63，block-2048 为 402M / 10.75，l=4 混合 436M / 9.31，l=8 则 671M / 9.63。在受测设置中，底部集中全局与交错的效果不同；层数更多或预算更大都不能替质量。该代理非端侧时延、KV 字节或训练总 FLOPs，任务是语料建模和特定摘要，不推广长文档推理或生产默认层位。

### [REFT v1](https://arxiv.org/html/2310.12670v1)

§§4–6、Fig.6、Table 1、重启与内存小节。GPU 异步拷至 CPU 共享内存，写入中缓冲与一致快照分开；后者才作为重建与下沉持久盘的源。在 V100 的 DP-6 单节点注入中，作者分别说读入参数比从 checkpoint 更慢、一个实例读入 58 秒并减少十分钟以上的旧进度重算；不拼成统一倍率或真实大集群故障分布。OPT-2.7B 的峰值 20.45 GB 含数据加载缓存；并非全部机型可承受。相关节点掉电、高层存储失效或训练状态不一致仍须持久文件、合法提交与恢复检查；不能从仅参数读入认证 RNG、数据游标和完整作业恢复。

### [Eureka 仿真制品发布](https://blogs.nvidia.com/blog/eureka-robotics-research/)

同题 [OpenReview IEduRUO55F](https://openreview.net/forum?id=IEduRUO55F) 已于北京 10-14 公开，初始附件不可据现稿还原；本次只计 NVIDIA 当窗声明及与之对应的 [代码树](https://github.com/eureka-research/Eureka/commit/f447f15755075df6c8f7259a63518175d5627197)，不主张首发论文或方法。以下 [arXiv v1](https://arxiv.org/html/2310.12931v1) 数值只说明同族仿真配套的边界：

§§2–4、Fig.2、Table 1、App.D.3：模型提出奖励程序，独立 simulator 里训练候选策略再按外部目标选择、反馈，程序可执行不意味着奖励指向真正目标或策略可上实机。所列 29 个是仿真任务；去详细训练反馈而只给 fitness 快照，作者报告在受测 Isaac 任务上的平均归一分下降 28.6%。另一设置的 20 人视频偏好从 5/20 对 15/20 选人反馈分支，但该分支前向速度 5.58 低于 7.53，且单轮候选预算不同，不能把两支局部差额归给单个因素。评估训练、无效候选、人工判断与重跑均费；不据此证明稳定性、平均全费优势或实机安全。

### [AutoMix v1](https://arxiv.org/html/2310.12963v1)

§§3–4、Table 1、Fig.4 与附录 B.1：以小模型先产出并根据可见上下文给核验读数，在验证集上拟合决策，可继续买小模型核验或升级大模型。Llama 2 13B/70B 的成本设为 1:50 代理，验证集上的 POMDP 相对比较在五个数据集中的 Qasper 有反侧，不能用跨数据的曲线抹掉。拟合、额外核验采样、升级、并发及真实 token/尾时延分别核算；上下文缺证时，读数不能补证。Ch62 已有硬资格先行、读数后决策和 v2 三档机制；本日不借 v2 中转路径和实验数值写 v1。

### [Habitat-Lab v0.3.0](https://github.com/facebookresearch/habitat-lab/releases/tag/v0.3.0)

[release API](https://api.github.com/repos/facebookresearch/habitat-lab/releases/tags/v0.3.0) 的公开字段 10-20 01:17:47Z，tag `afe4058` 下发布多主体训练、人形与人在环重排工具。OpenReview 早稿 [4znwzG92CE](https://openreview.net/forum?id=4znwzG92CE) 10-14 已可见；用后来 [arXiv v1 §4.3 Table 1](https://arxiv.org/html/2310.13724v1#S4) 对应制品边界，不把论文首发放在本日。30 位参与者用键鼠控制仿真 avatar，Learn-Single 的任务步数由 solo 1253.17 到 936.60，但发生碰撞的 episode 比例为 .12；均值减步不能认证安全、物理迁移或任意人群。HSSD 和 HomeRobot 是另两条对象，不共用此分母。

### [SEED-LLaMA 8B/14B 制品发布](https://ailab-cvc.github.io/seed/seed_llama.html)

只计作者宣布 10-20 开放的 checkpoint 和演示，公用 HF [8B/14B 分别加入的历史](https://huggingface.co/AILab-CVC/SEED/commits/main)已对原件。HF 仓对象 10-19 创建不是权重发布；两个独立模型库是后来迁移对象，非本日证据。早期生成接口与分析沿用 [10-04](../04/README.md) 对确版论文的判断；现不以在线 demo 可展示反推真实质量或已复现。权重、离散词表、SEED-2 和解码器须版本匹配，端到端时延及适用质量另验，不能借用 10-23 的 8-bit 动态加载结果。

### [MAF v1](https://arxiv.org/html/2310.12426v1)

§§3–4.4/Table 2 将多方面反馈合成再修订候选，独立外部 oracle 另作一组。ChatGPT 的 GSM-IC 500 题切片是 72.0→77.8（标准）或 82.8（oracle）；DROP 无 oracle 从 70.7 降到 67.9，而 oracle 72.7 不能为标准负例背书。需要计合成、逐方面反馈、追加生成和决策的费用，外部 oracle 不等生产可用检验器；与同日图着色论文不同人口、许可与成本，二者不做跨表排名。

### [CLAIR v1](https://arxiv.org/html/2310.12971v1)

§§2–3 Tables 1–2：LLM 比较参考/候选字幕而非检查原图。COMPOSITE 样本级 Kendall τ 的 GPT3.5 支路 .604，三模型集合 .592，RefCLIP-S .554；MS-COCO 同三者 .296、.374、.305，不能只报告集合优势。人/系统级口径也不同，均为同一受测语料，而非用户总体效用；人类原标注、参考覆盖和多个外部模型调用都计费，只有图像+人工判据才可核实缺失或伪造对象。

### [Speech LM ICL v1](https://arxiv.org/html/2310.12477v1)

§§3.1–3.2、4.2–5.1/Table 1。训练的目标话语从示例中取，推断不再复放同一条，只保证候选里有正确标签；编码、块长和训练过的软提示仍需费用。Group 1 Arabic SC 在未训练任务为 40.9%，无 warmup 3.9%，但由示例训练的 SVC 是 50.8%；不能用局部低基线证成通用优势。只看普通语音命令分类和语音接口，不研究伪造语音或规避检测。Cross #354 的同期触及与单件 DOI 一致，未见更早首次公告。

### [Self-Verification v5：版本差额](https://arxiv.org/html/2212.09561v5)

只看 [v4](https://arxiv.org/html/2212.09561v4) 未有的 v5 §4 Table 2。先筛出唯一正确和一至四条错候选；GSM8K 只有 601/1306，平均候选 2.80；正确选择 58.9%，随机代理 35.7%，温度 0 CoT 53.4%。35.7% 是用平均候选数反推，不是逐题平均且后者改了生成设定。该表不能回答候选覆盖、误接收或验证器独立性，筛题/全候选及后验打分也有额外费；不重新计旧稿的反推机制。

### [Patch Diffusion v2：版本差额](https://arxiv.org/html/2304.12526v2)

只取 [v1](https://arxiv.org/html/2304.12526v1) 对照后可对应的 v2 §4.2–4.3 Tables 2–3/Fig.5。LSUN 同 50 NFE，LDM-ADM / LPDM-ADM 的 bedroom FID 4.32→2.75，文中近似训练 8→4 天；不同版本的其他计时不是同工况。ImageNet-256、250 NFE，LDM-4 的 FID 10.56/3.60，LPDM-ADM 7.64/2.72（无/有 CFG），有 CFG 时 IS 247.67→243.25 反向；GFLOPs 不是训练时长或线上墙钟。ControlNet 的 20k 步只有视觉示例，不由其推出等约束保真或任意尺寸外推。

### [Prompt Diffusion v2：版本差额](https://arxiv.org/html/2305.01115v2)

[v1](https://arxiv.org/html/2305.01115v1) 已有样例对条件与跨任务定性，v2 §4.4/Table 1 才给数值：5,000 步各法、逆向每项 10,000 生成用于 FID，depth-to-image 19.81→18.60，HED-to-image 13.07→13.35；正向在归一图上报 RMSE，image-to-depth .20→.21。训练步数相同不等数据准备、全部任务或运行相同；FID、RMSE 和提示遵循是不同验收，v2 §5 Fig.8 保留模糊指导反例。

### [Logic-LM v2：版本差额](https://arxiv.org/html/2305.12295v2)

[v1 §§3–4](https://arxiv.org/html/2305.12295v1#S3)已有翻译、符号求解、修订及四组逻辑题；v2 §§4.1–4.4 / Tables 2–3 增 231 个 AR-LSAT 分析推理选择题与条件分母。GPT-4 的 AR-LSAT 修订前后可执行率 32.6%→39.8%，可执行子集正确率 60.0→58.8；FOLIO 也为 79.9%→85.8%、80.4→79.9。子集随修订变化，不能读作原有样本的修订逐题降质；Table 2 无修订总分还对不可执行项回退 CoT，非纯求解正确率。规格转写、修订轮次、求解和回退分别计费；可执行并不认证翻译符合原问题，不替独立规格审核，也不从选择题外推生产正确性。仅比较普通分析推理评测，不重计旧求解机制。

### [Voyager v2：版本差额](https://arxiv.org/html/2305.16291v2)

对 [v1](https://arxiv.org/html/2305.16291v1) 只取 v2 新增 Table A.4/§B.4.4 与相邻模型对照：309 个技能检索样本，表上 top-1 80.2±3.0 对 top-5 96.5±0.3，运行消费的是给代码生成者的五项上下文。它未分证召回正确便可安全复用、成功执行或逐样本收益，也没有使技能库的写入验证免费。图 A.4 更换 GPT-4 版本，不是环境或成本保持不变时的通用结论。此处限游戏环境，不外推自主外部执行。

### [人类事实核验：解释与检索 v1](https://arxiv.org/pdf/2310.12558v1)

§§4–6 的 80 名众包参与者分到五组，每组 16 人。受测难例中，同时看模型真假判断与解释为 74%、读检索的前十段材料为 73%、无辅助为 59%；前两组每断言平均用时分别为 1.01±0.45 和 2.53±1.07 分钟。这不是只换同一证据的表达形式，准确率差 `p=.32` 也不证明等效；解释错时受试者可能随之误判，论文另比较了单解释与对照解释。结果只描述给定题目、模型及人工验收，不替其它人群、真实业务或自动裁判证明可靠性；人读时间不含所有生成与检索成本。

### [中文 Backpack v1](https://arxiv.org/pdf/2310.12751v1)

6 月已从[公开仓固定树](https://raw.githubusercontent.com/SwordElucidator/nanoBackpackLM/e22ce2cf09160c2c1814f2a18bdd49955919d351/README.md)链接课程报告；[课程原件](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1234/final-reports/final-report-169449903.pdf) §§4–6/Tables 1、5 已给字级预测向量、上下文加权、加性 logits、局部干预及 micro PPL 16.25/16.66。这里只取 10 月 v1 §§3.4、4.3、Table 1 的 small 对照差额：课程版 124M Backpack 训练 250K 步、GPT2-small 借用旧模型，PPL 10.74/12.60、WCPC top-1 4.45%/3.46%；v1 用相同上下文模块和训练条件，把总参 134M/104M 的两个模型各从头训 500K 步，PPL 9.18/8.87、WCPC top-1 4.16%/4.27%，相对次序改变。两代设置并不等模型、等总参或等预算，差额无单一因果。Table 6 的局部干预更新不证明普遍可解释性、稳定消偏或词语可由字向量机械求和。

### [参数共享语言模型的步数调节 v1](https://arxiv.org/pdf/2310.12818v1)

§§2–4、Table 1/Fig.4：用步长重标共享参数残差迭代，不是在任意独立权重层上降深度。Table 1 的 checkpoint 以步长 1 训练，各迭代预算用 Optuna 搜索逐层 `β` 并报选出的配置，不是无搜索直接减少步数；Fig.4 是另训的不同步长 checkpoint。GPT-2 Large 的 24/20/12 次前向墙钟倍率 1/1.16/1.77，WikiText-103 PPL 33.0/33.5/105.1，LAMBADA 31.1/29.6/5.3；BERT Large 的 SQuAD2 在 24 到 12 次从 81.5 到 65.0。训练语料分别为 OpenWebText 和 The Pile；该表的服务并发、请求长度和 SLO 不适用，不能把前向测速当端到端逐 token 吞吐。

### [RETRO 预训练研究 v2：版本差额](https://arxiv.org/pdf/2304.06762v2)

对 [v1](https://arxiv.org/pdf/2304.06762v1) 只计 v2 §7.3 Table 8 新增的指令微调前后量尺。NQ 零样本 exact match 中 RAGGPT 为 24.43→29.75，RETRO++ 为 25.93→31.16；训练时引入检索与后训练指令是不同干预，前后应按模型各自比较。保留检索与指令数据的成本，不以同一评测等于同样的训练预算或线上延迟。旧版已有的 NQ/TriviaQA 对比不重新归日。

### [MEFT v4：版本差额](https://arxiv.org/pdf/2306.00477v4)

对 [v3](https://arxiv.org/pdf/2306.00477v3) 限于 v4 App. E.2–3 Tables 5–6；可逆层本身及旧 OPT 问答不重计。Table 5 的 BERT-base（序长 512、batch 32、r=8）中，MEFT1 为 2.33 GB 激活 / 33.5 样本每秒；都用 gradient checkpointing 的 LoRA 和 QLoRA 分别为 2.62 GB / 36.1、2.97 GB / 8.7。激活项排名不等总显存或所有低比特 kernel 的吞吐。Table 6 对同一 OPT-1.3B MEFT1 加入 DeepSpeed ZeRO-3 参数与优化器 CPU offload，峰值 28.2→6.4 GB、激活 8.2→6.4 GB；未给完整 CPU 占用、传输/墙钟与同质量组合效果，不据其批准生产配置。

### [DALL·E 3：Improving Image Generation with Better Captions](https://web.archive.org/web/20231019182649id_/https://cdn.openai.com/papers/dall-e-3.pdf)

采用首批可见完整 28,086,899 字节 PDF；版本生成和可验证公开上界均在北京时间 10-20，区别于 10-19 产品页日期、早期系统卡与样本仓。§§2.2、3.1–5、Figs. 4–5：对同图池、T5 条件扩散训练，内层抽样用固定概率选原 alt-text 或生成描述，试不同描述长度与混比。§3.2 披露 500,000 步、batch 2,048、每模型 50,000 生成评估样本；Fig.4 用人写文字算 CLIP-S 的幅度小于用合成长描述的差，不能用后者替代真实提示人口。Fig.5 的 65% 中途停、80/90/95% 是已测点，不求全局最优；原文的计分公式名词与图上方向不作为重新定义指标证据。§4 Table 1 的 Drawbench 人工未改写/模型扩写提示的 GPT-V 对照，DALL·E 3 为 70.4% / 81.0%，但含跨代多个改动，而且 GPT-V 在部分数数题不强于随机，另须人评；MSCOCO 未做训练去重，空间关系仍有失败（§5.1）。生成标注、训练、独立人评和应用输入扩写都付费。只采用“测试同一图下具体文字策略，并用独立人写提示测迁移”而不移植 95% 配方；Ch27 已有不同素材/监督路径与独立核验合同。

### [Qwen 微调脚本语法修复 3e63f10](https://github.com/QwenLM/Qwen/commit/3e63f107fa072858ae863cc35293707e0a000f09.patch)

[公开 PushEvent 32711678038](https://data.gharchive.org/2023-10-20-5.json.gz) 05:22:12Z 落在当窗，精确 `before=8c5beaba…` 与 `head=3e63f107…`。父树 `finetune.py` 第 305 行缺条件表达式 `else` 不能解析；子树唯一改动加显式 `else False`，Python AST 静态检查通过。该布尔设置与 LoRA/QLoRA 条件有关，未运行依赖加载、量化路径、设备放置、训练或显存测量。只称修复语法，不把后来的支路默认、安装文档、打印参数或产品性能混进此事件。

## 5. 缺口与下一步

- 日期及去重：Stanford 指数已有窗前正文；SALMONN 13B 制品和 arXiv 正文分别有 10-08 与 10-23 的正证据，10-20 不采。DeepSeek-Coder 仅仓对象创建，不以第三方日期替公开；须见当窗公开历史或确版发布原件才收。
- 本窗终态保留项：§2 同期机构缺档仅在取得目标日相关研究目录/分页、带公开日具名原件或可证发布的代码树时重开。Jorge、AgentTuning、Eureka-Moments、EFT、冻结 Transformer 视觉编码器、视觉奖励以及 SNNK 均有北京 10-14 的同题记录；早稿附件缺失时只隔离未知差额，不收作首发。恢复时需能固定到早期公开的原始 PDF/等价副本，定点比表与制品。以上不支持本窗正面证据、Books 或无遗漏断言。混元仅在用户解除暂停时重开。

## 6. 复核

复核者：主对话（前 15 项）、Nietzsche（新增 7 项及日级复核），各自独立于所审稿件。

复用[前 15 项实际稿回执](../_sources/daily-20231021/CALIBRATION.md)；[新增与改后日级回执](../_sources/daily-20231021/INDEPENDENT-REVIEW.md#修订后日级回执)核中文 Backpack 早稿、DALL·E 3 训练报告完整双捕获、Qwen 父子语法验证及其它确版，同时抽核代表排除、历史机构切片和范围。四处证据条件已按回执修正，既有候选日期不变；没有 Books 改动。V3 校验辅助，不替代语义签署。

结论：通过
