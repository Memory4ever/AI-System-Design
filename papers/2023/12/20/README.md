# Daily Research — 2023-12-20

**规范：** V3
**窗口：** 2023-12-19 ～ 2023-12-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:52:00+08:00

## 1. 结论

同期官方榜两端实得 671 New、70 Cross、413 Replace，共 1,154 个唯一 ID；DataCite 的 1,430 个是全学科登记，不能替代实榜。37 个入选材料家族均有证据与 Books 处置，独立验收通过，历史档案缺口见 §5。PowerInfer 的联合稀疏随批量变弱，cold 路径可能转成 CPU 瓶颈，Ch54 已有覆盖；Cascade 的速度数字是带时间假设的估算。SPT 改的是实际训练运算，已整合到 Ch29 并通过独立写后；论文计时设置与另测 OOM 上限有未解释的张力，质量也略降，不据此签等质量提速。ReMax 的无偏不保证贪心基线降方差；补筛的四项只报告受限的读出、选参、对齐或标注方案。OpenAI Beta 不证明实施；VideoPoet 历史博客归后窗。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)与 [Beta 原件回放](https://web.archive.org/web/20231218195930id_/https://cdn.openai.com/openai-preparedness-framework-beta.pdf)；Beta 公开消息和 PDF 在 BJT 12-19。[同期两份 Research、四份 Blog](../_sources/daily-20231220/REVISION_NOTES.md#日期限定的-openai-原目录)也已真实回放，各栏目路径不变 | 受阻 | 首页快照漏已证的 Beta，不代全站；需具名原件或有历史深度的同期目录才补其余研究 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)现行入口及 [Research / Index / 具名公告的 exact 历史查询](../_sources/daily-20231220/REVISION_NOTES.md#机构历史入口定点复查)；Python 0.8.0 工件有确切上传，落右界之后 | 受阻 | 需要本窗历史 Research 目录或可定时的原版技术公告，不用迁移日标补首公开、不从两帧 429 推零 |
| SRC-GOOGLE-AI | [12 月技术博客](https://research.google/blog/2023/12/)、[DeepMind p7](https://deepmind.google/research/publications/page/7/)及旧 Pubs exact；VideoPoet 同源博客定属后窗，Equivariant MuZero 当日目录与 [02 月原稿](https://arxiv.org/abs/2302.04798v1)为同核心 | 受阻 | 旧 Pubs 未获本窗正文；刊版只有确版新证才重开 MuZero，VideoPoet 博客日期不动、仅另核早于右界的同核心其他发布 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)和 Blog 的同期 exact CDX 未给快照；主题补检找回[官方编码器工件 #286](https://github.com/facebookresearch/seamless_communication/pull/286#event-11281134737)，公开合并落窗，旧架构与后窗 HF 卡分开 | 受阻 | 具体工件可校准；当日 FAIR 其他研究切片仍缺 |
| SRC-QWEN | [旧站 p9](https://qwenlm.github.io/page/9/)可枚举当期前后旧博客，无本窗可见条目；Qwen 和 Qwen-VL 的公开主支日期页实见无提交 | 已检查 | 仅所核博客和两仓历史，不代项目其他发布 |
| SRC-DEEPSEEK | [DeepSeek LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2023-12-18T16%3A00%3A00Z&until=2023-12-19T15%3A59%3A59Z)与 [DeepSeek Coder](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-12-18T16%3A00%3A00Z&until=2023-12-19T15%3A59%3A59Z)日切均 HTTP 200、实际无提交 | 受阻 | 两个具名仓到无历史提示，不能替代机构同期研究目录 |
| SRC-MOONSHOT | [官网](https://www.moonshot.cn/)与[现行平台博客](https://platform.kimi.com/blog)，博客 12-17～20 UTC exact CDX 无原载荷；[同期存在的三个官方公开仓](../_sources/daily-20231220/TERMINAL_REVIEW.md#需作者定点补筛不先签收) Cookbook、站点与组织配置的默认分支日切均 HTTP 200 `[]` | 受阻 | 三个具名仓的默认分支已查，不代表旧博客、撤销仓或其他分支；只随可定日的同期具名原件或历史目录重开 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅获授权才恢复 |
| SRC-ZAI | [程序化日切与官方合并](../_sources/daily-20231220/ADMISSION_HANDOFF.md#二次补批重要修订与智谱官方日切)：ChatGLM3/CogVLM 各 6/12 条，#617/#620 独立校准后已审 | 受阻 | 该具名局部证据处置已落；需同期 Research 原始目录补足与公开仓不重叠的材料 |
| SRC-BYTEDANCE-SEED | [2023 年 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)按论文/博客、US/CN 查；US 论文 11/12，最晚可见 12-12，其他切片缺明细 | 受阻 | 需要当时目录、原技术页或缺失实体的题名与日期 |
| SRC-BAIDU-ERNIE | [千帆 2023-12 变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 12-15 到 12-20 无本窗列项，12-20 并非本报告来源日 | 受阻 | 已枚举日志，仍需 [ERNIE](https://ernie.baidu.com/blog/zh/) 同期技术索引或具名正文 |
| SRC-XIAOMI-MIMO | [发行人历史披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11) MiMo 首发开源于 2025-04 | 不适用 | 只限 MiMo 项目 |
| SRC-MINIMAX | [官方英文](https://www.minimax.io/blog)和[中文](https://www.minimaxi.com/blog) Blog 现行入口，12-18～20 UTC 两个 exact CDX 本次均 200 空 | 受阻 | 需可落日的旧目录、技术正文或官方项目披露，不能从捕获无返回判零 |
| SRC-ARXIV | [早档](https://web.archive.org/web/20231219045354id_/https://arxiv.org/list/cs/new)、[右缘](https://web.archive.org/web/20231219155225id_/https://arxiv.org/list/cs/new)，同三栏与 1,154 ID；[同期规则和主题筛选](../_sources/daily-20231220/ADMISSION_HANDOFF.md)、[具名父子版本](../_sources/daily-20231220/REVISION_NOTES.md)和[终筛七条处置](../_sources/daily-20231220/TERMINAL_REVIEW.md#返稿一三项独立准入) | 已检查 | `cs/new` 实榜的主题筛选、具名差分和分层抽检，不是全年、站级或 1,154 条逐项深入复核 |
| 表外：[上海交大 IPADS](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf) | 精确 PowerInfer 原 PDF 首页脚注标 12-19，作者仓发行日志同日 | 已检查 | 限这个首发事件，不用后版实验覆盖旧版 |

## 3. 候选与判断

首批据[独立校准](../_sources/daily-20231220/CALIBRATION.md)推进；公开日为实榜或作者事件，不用提交日替代。未运行实验。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Look Before You Leap v1](https://arxiv.org/html/2312.10091v1#S4) | 2023-12-19 | 正常检索分解与后层局部干预；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch5，局部因果量尺，不重定通用电路 |
| [UINav v1](https://arxiv.org/pdf/2312.10170v1) | 2023-12-19 | 宏动作与失败裁判指导少样本示教采集；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch81，冻结 App 与高变动双切片的局部工作点 |
| [ProTIP v1](https://arxiv.org/pdf/2312.10332v1) | 2023-12-19 | 从隐式向量子查询渐进检索工具；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch78，候选 recall 不证明工具执行 |
| [Opara v1](https://arxiv.org/pdf/2312.10351v1) | 2023-12-19 | GPU 算子发射前考虑依赖与资源干扰；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch49，有限图调度原型，不改跨任务执行原则 |
| [Instruction Mixture v1](https://arxiv.org/pdf/2312.10793v1) | 2023-12-19 | 任务分布与对话偏好可分向退化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch29，有限混合预算与能力对照 |
| [Linear Attention via Orthogonal Memory v1](https://arxiv.org/pdf/2312.11135v1) | 2023-12-19 | 正交状态压旧历史、另保局部直接读取；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch22，固定状态和实际可利用历史分离 |
| [MAC-SQL v1](https://arxiv.org/pdf/2312.11242v1) | 2023-12-19 | schema 筛选和执行反馈的逐项失败差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch81，BIRD dev 的受限局部例，不推生产提交 |
| [NoMIRACL v1](https://arxiv.org/pdf/2312.11361v1) | 2023-12-19 | 人标有/无支持的双分母评价；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch76，已有证据资格与分别报告拒答 |
| [LayerNorm Tuning v1](https://arxiv.org/pdf/2312.11420v1) | 2023-12-19 | 将语言骨架的模态适配限制到归一化参量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch29，证据限一类已有视觉接口 |
| [Cascade Speculative Drafting v1](https://arxiv.org/pdf/2312.11462v1) | 2023-12-19 | 纵向轻量草稿加横向不同位置算量；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch48，仿真不能验证端到端或等分布 |
| [PowerInfer 12-19 原稿](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf) | 2023-12-19 | 以静态热驻留与动态激活拆 CPU/GPU 权重计算；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#expert-是另一种按需物化单位) |
| [OpenAI Preparedness Framework Beta](https://web.archive.org/web/20231218195930id_/https://cdn.openai.com/openai-preparedness-framework-beta.pdf) | 2023-12-19 | 不同开发和部署门槛及独立建议/决策角色；2 + 2 + 2 = 6 | 深入完成 | 仅报告：Ch66，历史治理声明，非实测发布保证 |
| [ChatGLM3 #617/#620](https://github.com/zai-org/ChatGLM3/pull/617) | 2023-12-19 | 自动放置接管部分示例的设备和 dtype 合约；2 + 1 + 1 = 4 | 深入完成 | 仅报告：Ch54，局部接口修订，无运行或性能依据 |
| [PolyGRAD v2](https://arxiv.org/html/2312.08533v2) | 2023-12-19 | 重要修订：更正轨迹误差比较范围；不重复评分 | 深入完成 | 仅报告：Ch25，保留原论文身份与受限对手，不将措辞变更当新实验 |
| [ZeroQuant 4+2 v2](https://arxiv.org/pdf/2312.08583v2) | 2023-12-19 | 重要修订：精度标注和基线描述收窄；不重复评分 | 深入完成 | 仅报告：Ch49，仅修引用口径，不改原来日期或性能条件 |
| [Embodied auxiliary losses v1](https://arxiv.org/html/2312.10069v1) | 2023-12-19 | 用冻结表征和相同导航读出检查辅助损失的迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26，只是受限导航模仿及表征读出 |
| [ICD-LM v1](https://arxiv.org/html/2312.10104v1) | 2023-12-19 | 学习示范的联合选择与次序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch75，目标模型条件下的特定示范配置 |
| [Nuggets v1](https://arxiv.org/html/2312.10302v1) | 2023-12-19 | 用单示范对多个锚任务的影响筛 SFT 数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch29，有限代理，不取代数据判定与独立验证 |
| [SPT v1](https://arxiv.org/html/2312.10365v1) | 2023-12-19 | 稀疏化训练前向的注意力和 FFN，而非只减少更新参数；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 监督位置与反向计算路径](../../../../books/part-04-training-system/29-sft.md#监督位置与反向计算路径也要分开)，独立实际写后通过 |
| [Paloma v1](https://arxiv.org/html/2312.10523v1) | 2023-12-19 | 分领域衡量语言模型拟合，并固定评价和训练可比条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66，只按当窗 arXiv 公告读原协议，不定数据工件首发 |
| [Silkie v1](https://arxiv.org/html/2312.10665v1) | 2023-12-19 | 多维视觉偏好蒸馏与同源评委偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30，限定偏好与评委协议 |
| [Mixed Distillation v1](https://arxiv.org/html/2312.10730v1) | 2023-12-19 | 合训程序和自然语言轨迹，分账测试时采样；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch29，特定算术任务与执行预算 |
| [Adaptive Teacher-Student Collaboration v1](https://arxiv.org/html/2312.10835v1) | 2023-12-19 | 按评分选择教师重生成或修订，区分代理与理想上界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，增加指定负载下的局部对照 |
| [SCEdit v1](https://arxiv.org/html/2312.11392v1) | 2023-12-19 | 在冻结 U-Net 的 skip 路调入条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，适配位置和训练显存分账 |
| [PolyDiff v1](https://arxiv.org/html/2312.11417v1) | 2023-12-19 | 直接对离散三角面表示去噪并分开可用拓扑评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，分布量尺不认证几何有效性 |
| [Meta Seamless #286](https://github.com/facebookresearch/seamless_communication/pull/286) | 2023-12-19 | 已有编码器单独分发，显式卡与检查点转换；2 + 2 + 1 = 5 | 标准完成 | 仅报告：Ch23，指定实现的组件交付，不重计原论文 |
| [UniGen v1](https://arxiv.org/html/2312.11036v1) | 2023-12-19 | 共享编码器、分设 docid 与答案解码器，用合成连接信号联合训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76，固定语料与生成式检索的受限消融 |
| [GraspLDM v1](https://arxiv.org/html/2312.11243v1) | 2023-12-19 | 在同一抓取表示及候选筛查下换潜空间先验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch26，固定夹具的有限 sim-to-real，非通用执行保证 |
| [Mastering Stacking v1](https://arxiv.org/html/2312.11374v1) | 2023-12-19 | 分开实机收集与离线训练，二次收集后再共同消费；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch26，实机接触任务的采集和优化预算 |
| [Social Learning v1](https://arxiv.org/html/2312.11441v1) | 2023-12-19 | 不直接交换原样本也仍有可测的合成代理泄漏；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66，只采合成受控评价反侧，非真实隐私保证 |
| [VolumeDiffusion v1](https://arxiv.org/html/2312.11459v1) | 2023-12-19 | 体积空间中训练末态与纯噪声推理的失配，分测噪声调度与低频混合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，具名体积与评价代理的限定对照 |
| [ReMax v3](https://arxiv.org/html/2310.10505v3) | 2023-12-19 | 重要修订：最优常数基线及贪心基线命题的边界；不重复评分 | 深入完成 | 仅报告：Ch31，数学纠错，不把贪心奖励写成普遍降方差 |
| [Data Contamination Report v2](https://arxiv.org/html/2310.17589v2) | 2023-12-19 | 重要修订：扩模型及 C-Eval，新增污染切片的反向观察；不重复评分 | 深入完成 | 仅报告：Ch66，文字匹配分层不能签真实污染或因果增益 |
| [GSVA v1](https://arxiv.org/html/2312.10103v1) | 2023-12-19 | 分开指代与掩码读出，用拒绝 token 表示空目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，特定视觉读出接口，未改变通用目标绑定与拒绝验收 |
| [Gradient-based Parameter Selection v1](https://arxiv.org/html/2312.10136v1) | 2023-12-19 | 用下游梯度为每个神经元选原位可调连接；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30，视觉原位支集选择，不等替代实际算子或低秩方案 |
| [FuseMix v1](https://arxiv.org/html/2312.10144v1) | 2023-12-19 | 成对混合冻结的单模态特征再学对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，特定冻结基座和检索对照，无全链净成本证据 |
| [WordScape v1](https://arxiv.org/html/2312.10188v1) | 2023-12-19 | 用同份文档的结构与渲染生成布局弱标注；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27，少标签迁移收益未改变现有真值和授权边界 |

## 4. 证据与知识整合

### [Look Before You Leap v1](https://arxiv.org/html/2312.10091v1#S4)

§3/§4.2 图 6–9：把正常请求与上下文读取分开，在给定 ORION 模板看调换内部表示后的结果，选出的 106 个模型—任务组合中 98 个保留超过原正确 token 概率的 70%。图 6 的 Pythia-2.8B 早/中/晚层对照方向不同，80% 分界是作者选取；§5 和附录的更细分析不保证所有模型定位同层或同电路。保结果粒度与支持人口，不能把归一 token 概率当完整答案准确率或真实长文可靠性；只采用正常检索，不采用攻击操作或可执行路径。Ch5 既有相关和干预的证据区分，无需因此独加机制。

### [UINav v1](https://arxiv.org/pdf/2312.10170v1)

动作空间表 1 将 UI 指令拼成有限宏动作；referee 标失败供挑补示教，不把裁判单独正确率视同任务执行。§8.2–8.3 的在线协议为五轮各 100 条，离线表 3 分别为步骤 95.8%、整任务 90.6%、referee 99.5%；SEARCH 因百余应用/站点有 1,700+ 示教，其余单应用平均 30，不能说每种跨站任务也只需 30。版本漂移、人与网页状态未被裁判消除，不涉及自动化攻击。

### [ProTIP v1](https://arxiv.org/pdf/2312.10332v1)

§3 对隐式子查询按步骤做对比学习检索，不要求先生成各个文本子任务。§4/表 1 的 ToolBench Recall@6 从最强表内 TD + semantic 的 57.81 到 80.55；表 2 的计划工具准确与幻觉另计，oracle 给齐正确工具是上界条件，不能假设线上可见。实际执行 API 成功、参数正确、付费和工具库漂移均另验，不由 retrieval 指标代替。

### [Opara v1](https://arxiv.org/pdf/2312.10351v1)

§§3–5/图 4–6 将依赖可重叠与资源可重叠分开，用 profiling 估资源组对提前发射的影响，再生成 CUDA Graph；PyTorch 2.0/CUDA 11.7/cuDNN 8.5.0，A100 PCIe 40GB 与 RTX 2080 SUPER 8GB 分报，工作负载含视觉网、BERT、T5。相对 eager、串行 CUDA Graph、Nimble 的 1,000 次平均不等同生产 tail；不同 baseline 的 host/launch 开销不统一。多 stream 缓存同时存活可改变峰值；需计 profiling、预处理和配置失效，不把图内算子排程推成请求排程或通用乘数。

### [Instruction Mixture v1](https://arxiv.org/pdf/2312.10793v1)

§§3–4/表 1–2：LLaMA 2 7B/13B 在 A（Alpaca）、C（CodeAlpaca）、P（P3）及组合下分测任务能力。P 对部分 NLP 占优、C 对部分代码占优，加入 P 的 ACP 在 13B GPT-4 对话评分均值 61.4，低于 AC 的 65.6；这不改变准确度分项，也不是盲独立人类偏好。语料分布、量与混合不完全可分，不推某比例通用配方。

### [Linear Attention via Orthogonal Memory v1](https://arxiv.org/pdf/2312.11135v1)

§3 的正交基系数递推将旧历史压入固定容量，近场另保读取。§4/T2 的 PG-19 GPT-2 骨架 8,192 训练，在 16,384 测试 LAVO PPL 19.40，FA+RoPE 34.84；同表在 8,192 则 19.43 对 15.09，有限近程反侧。表内 A100 80GB 测量与 §4.3 的 128K 可测能力不同，且内嵌位置与对照不同，不能把更长能运行推成任意历史的精确寻址或任意负载峰值；不选正文与表不完全一致的速度倍率。[Ch22 的状态压缩](../../../../books/part-02-model/22-long-context.md#将历史压入状态先定义读写再讨论容量)已有局部访问与状态合约；此为受限结构例。

### [MAC-SQL v1](https://arxiv.org/pdf/2312.11242v1)

§3：Selector 缩 schema，Decomposer 拆问题，Refiner 用执行结果修订。§4.3 表 3 GPT-4/BIRD dev 全量执行分 59.39，去 Selector 57.28（Simple 同为 65.73，Challenging 40.28→35.14），去 Refiner 54.76。是组合消融而非等调用预算或生产数据库上的权限、幂等、正确性认证；执行成功不等回答语义正确。

### [NoMIRACL v1](https://arxiv.org/pdf/2312.11361v1)

§§3–5/图 5–6：标注 top-10 passages，对“全不相关仍回答”和“有相关却拒绝”分别计率。限 GPT-4 固定 zero-shot 提示、18 语种、每语种每切片最多 250 题，汇报 33.2% 与 14.9%；两个样本人口不同，不能相减当总体警报率。把有相关片段误拒与答案精确性区分；语种/检索难度不均、不是严格同题换上下文，语料大小相关性不能证明因果。Ch76 已分证据资格、完整支持及过拒。

### [LayerNorm Tuning v1](https://arxiv.org/pdf/2312.11420v1)

§3.1–3.2/表 1–2：主 LayerNorm 配方还训练 vision-language connector、词嵌入和 output head；只有 `LayerNorm-simp.` 明说只训 LN，二者不可混。作者单 A100 表的 7B `LoRA` / `LayerNorm` / `LayerNorm-simp.` 分别为 29.4/24.2/18.9GB；认知项有反退，不能从可训练参数量推每步时延。结果依该已有视觉接口、底座和视觉指令数据，不宣传 LN 普适替代 LoRA 或全参。

### [Cascade Speculative Drafting v1](https://arxiv.org/pdf/2312.11462v1)

§§3–5/表 1–2：纵向从更便宜模型为较贵 draft 拟草，横向用便宜的 max-gram 等减少远处逐位置推理；仍由目标进行 speculative rejection/验证，等分布只在相应 verifier、概率和采样条件成立时讨论。GSM8K/MMLU 的 FLAN-T5 base/small 比较给 standardized walltime，模型参数数或引用的延时作代价 proxy；不是设备实测，吞吐、批量、并发、SLO 都不能从该倍率推出。与单 drafter 比还要算额外模型驻留、验证、提案和失配回退，不给上线承诺。

### [PowerInfer 12-19 原稿](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf)

IPADS 早版和团队 12-19 项目记录同源；[非作者校准](../_sources/daily-20231220/CALIBRATION.md)另实得 GitHub 公共事件定窗，不把后日 arXiv 算新家族。§§4–6/图 8：离线激活 profile/资源约束把常用神经元行驻 GPU，在线预测本 token 活跃行；CPU 用其 DRAM 权重计算 cold 的结果，通过互连交回合并，既不是整层 GPU offload，也不是每次 DMA 所需 cold 权重。§8/图 12–14 与表 2：联合 batch 激活削弱稀疏，长 prompt 可能让 CPU 成为瓶颈；Fig 13 的 13.20 平均为 PC-High INT4 切片不是 OPT-175B 本身（后者该配置约 2 token/s），不同 CPU/显卡、量化和 prompt 不能混。质量分项亦非严格无变化；只采用 OPT、ReLU/ReGLU 等受测家族，保留 predictor 漏活跃和 CPU 结果同步反侧。结合独立 PRE 差额回读 [Ch54「Expert 是另一种按需物化单位」](../../../../books/part-05-inference-system/54-gpu-memory.md#expert-是另一种按需物化单位)：已明确神经元热驻 GPU/冷留 CPU、两侧本地计算再合并、预测省算异于预取，以及能全驻 GPU 时收益变弱。这不是其后单列的 PowerInfer-2 闪存路径。早版是已有章论点的历史原始证据，不需要重复写。

### [OpenAI Preparedness Framework Beta](https://web.archive.org/web/20231218195930id_/https://cdn.openai.com/openai-preparedness-framework-beta.pdf)

同版原件第 20–24 页 Governance：只保留两个决策阈值（拟发布要求缓解后至多 medium，继续开发至多 high）、独立建议与管理层决策以及董事会可否决；例外、审批和后续证据不能从制度文字推为已经运行。该 Beta 是版本限定的审批口径，不是有效性评测、风险概率或操作指导，不含攻击或双用细节。Ch66 已有发布证明权的分离，无需写入一个机构当年的具体阈值。

### [ChatGLM3 #617/#620](https://github.com/zai-org/ChatGLM3/pull/617)

官方公开合并时间：#617 08:21:19Z，[#620](https://github.com/zai-org/ChatGLM3/pull/620#event-11286832248) 09:11:45Z；同一局部兼容家族。对实取 [#617 差分](https://github.com/zai-org/ChatGLM3/commit/f1852ec467b5f28f5fe1899c250f99e0f3b42733.patch)及 [#620 主 CLI 差分](https://github.com/zai-org/ChatGLM3/commit/9594024bc611f282b1dade21c09f32da3e4ee9d9.patch)逐行比，若干示例从显式映射切换到 Transformers/Accelerate 自动加载；其中主 CLI 将显式选择设备、非 CUDA `.float().to(DEVICE)` 改为 `device_map="auto"`，仍调用 `.eval()`。`.eval()` 不保证同一 dtype，不能声明新运行方式在 CPU/MPS/多卡均通过，这是一条静态条件改变。移除/替换示例 device map 不等实现 TP/PP 或 GPU 性能发布。Ch54 的部署要求仍成立，不需要从一组兼容示例写新知识。

### [PolyGRAD v2](https://arxiv.org/html/2312.08533v2)

R1122 使用 [v1](https://arxiv.org/html/2312.08533v1) 与 v2 开头及 §5.2、App C 的实验口径。v1 笼统说预测有竞争力，不是声称胜过全部 AR；v2 明说中程以 autoregressive diffusion 为例外，短程只能称可比误差及作者测得的较低计算代价，RL 限所测 MuJoCo。§5.2 比的是同任务状态 rollout 误差，附录测试从 500 个初态取平均，训练模型选点和资源预算不等于任务泛化；不证明 v2 新机制或改性能，也不把相对自回归对照的结果翻写到 v1。Ch25 不就这项文字澄清重复入章。

### [ZeroQuant 4+2 v2](https://arxiv.org/pdf/2312.08583v2)

R1125 两版第 7 页/表 5、6 与 §4：v2 确定此处 FP6/FP5 标签 E3M2/E3M1，并删除 FP6 CGQ 概括等于 full precision 的一段；较窄的接近 baseline 叙述仍在。抽查保持相同的 CGQ 表行，不由删段造出性能或精度新事件；FP5 和 FP6、逐项任务质量和 dtype/kernel 支持分别成账。章节点 Ch49 不据此同日另写格式或速度结论，不更动原版本公开日期。

### [Embodied auxiliary losses v1](https://arxiv.org/html/2312.10069v1)

§2 固定 CLIP ResNet-50，观察经 CNN 压缩并进同维 512 隐状态 GRU；用约 9.5K ProcTHOR 房屋的规则探索轨迹，在各目标 100M 帧条件下预训练，再冻结相应表示，比较 ObjectNav 与 LeaveAndReturn 的三步动作模仿。§3/Fig. 2 报三 seed 的最好值，普通模仿在两项转移中是强基线；Table 1 的预训练留出单步反而是模仿 .756、简单逆动力学 .867、最强 hindsight .894。Table 2 的距离变体在两任务的收益也不同。结论不等在线闭环成功、不覆盖随机或低质量轨迹、其他主干或操纵任务。

### [ICD-LM v1](https://arxiv.org/html/2312.10104v1)

§§3–4 先按目标 OpenFlamingoV2-9B 的答案信心构造示范次序，再训练小模型联合挑选、排序；主要训练配置为 5,000 anchors、每个 64 个候选、两示范训练，另计建库和运行 beam。T2 的 VQA 1–2 shot 平均 48.75 对图像相似 45.39，但 8-shot 53.01 低于后者 53.58；平均也不含 5/7 shot。T5 的 CIDEr 造标签比 confidence 更好于短组而更差于长组，作者报约十倍准备时钟。原论文明确 model-specific，不用本实验证明无需重做建库即可跨目标模型迁移。

### [Nuggets v1](https://arxiv.org/html/2312.10302v1)

§3.1/Eqs. 1–5 用同一底座比较有无单示范时，多条 anchor 答案的条件概率是否提高；GS 汇总符号而非审绝对正确性或单项改善幅度。§4/T1–3 在 LLaMA-7B 与 Alpaca 上，52,002 / 7,525 / 619 样本的 AlpacaEval 为 25.43 / 32.48 / 28.20，生成长度也分别是 396 / 519 / 617；三组同 epoch，不等训练 token 或标注费。换 anchor 池或阈值可退，多锚打分和推理判分成本都保留。anchor 从候选语料抽取，不替独立留出集或证明跨数据源无近重。

### [SPT v1](https://arxiv.org/html/2312.10365v1)

§§4–5 对逐 query 用 PQ 近似选取 top-k 键，再在保留支集算实际 attention；PQ 字典、候选索引和稀疏前后向都付费。FFN 对既有中间单元分块按 token 路由，收拢 token 做 dense GEMM 再合并，不是停止更新某些参数或换成推理 MoE。默认注意力留 1/8、FFN 启 1/2。§6.2 四卡 RTX3090、FP32、DeepSpeed 参数和激活卸载，未测全流程 GPU 峰值。T3 的 OPT-2.7B Full / LoRA / SPT 对照，MMLU 为 27.0 / 27.0 / 26.1，时钟为 6.7 / 5.8 / 4.6h；另测的 OOM 长度上限为 256 / 512 / 768，不是三个实际计时长度。方法段称固定长度 512、batch 16、10k minibatches，未解释 Full 的 256 OOM 上限如何与此共存，因此不把时钟写成已证等长或异长，更不是等质量提速。Fig.8 的最高 2.2× 是单 GPU、随机序列、单块前后向的微测，不能替全训练或服务时钟；稀疏支持率与质量也需要另测。Ch29 已补实际训练图的变化，保留索引/重排开销、质量反侧与稠密回退，不带 T3 提速；[独立实际写后](../_sources/daily-20231220/BOOKS_POST_SPT.md)通过。

### [Paloma v1](https://arxiv.org/html/2312.10523v1)

采用本窗实际 arXiv 公告的 v1 评价协议（18 来源、585 域，非后版），不把数据工件或卡的最早公开日钉在本窗。§2/T1 将子文档去污染、训练顺序、分域抽样、词表与评价格式绑定；跨词表另比较 bits/byte。附录 D/T16 对同一小模型阶段的 C4 抽样，拼接与逐文档呈现不同均值/方差，且拼接组各格 seed 重抽，不能只归因于采样量。只认作者控制的训练语料和该度量，不能从低 PPL 认通用指令能力或无其他污染。

### [Silkie v1](https://arxiv.org/html/2312.10665v1)

§§2–3 在多模型答复上由 GPT-4V 分别评价帮助性、视觉忠实与伦理口径，再对 Qwen-VL-Chat 做 DPO；GPT-4V 同时是候选生成器，100 对的三人平均一致 83.1% 仅检偏好协议，附录 C 有视觉误判。§4/T4 的 MMHal-Bench base 2.89、完整方法 3.02，但最长优先 2.59、直接把 GPT-4V 答案设为优选 2.81；评价本身是 GPT-4 打分，1.4K 对人标比较还换了数据来源与覆盖，不能拿它签视觉事实性或通用安全提升。

### [Mixed Distillation v1](https://arxiv.org/html/2312.10730v1)

§§3–4 将程序答案与自然语言轨迹用于同一学生训练，推理再比较单一路径与混合采样，程序臂需实际执行器和答案合并；两阶段付费分开。T2/§4.3 的 Llama2-7B 在 SVAMP 混训后 20 条 PoT 为 80.5%，10+10 为 84.5%；同一混合配置在 GSM8K 的 53.75% 仍低于表中 GPT-3.5 PoT 的 77.46（另协议）。组合改了路径分布/生成与执行预算，不以相同条数当等时钟或算法独立增益。

### [Adaptive Teacher-Student Collaboration v1](https://arxiv.org/html/2312.10835v1)

§3.2–4 用蒸馏学生先采样，再按评分保留结果或调用教师；教师就地细修和重生成是不同分支。概念上的 oracle 与实测用的 ImageReward 不同，Fig.12 的更准评分是反事实。§4.1 的文生图人评用 COCO2014 与 LAION-Aesthetic 各 600 prompts；§4.3/T1 则是 100 条手工准备的 COCO2014 编辑提示。在 SDEdit 强度 .6、表列 30 步时，作者因额外加噪会损伤参考相似度，自适应 `Ours` 在此只在低分时让教师重生成：DINOv2 距离 .669、ImageReward .281；全细修对照为 .710/.383，分别展示保参考与编辑得分的折中。计学生、评分和教师全费，不把另设人评样本或同一步数当作同硬件服务 p95。

### [SCEdit v1](https://arxiv.org/html/2312.11392v1)

§3.3/Eq. 8 将适配后的 skip 特征送入原冻结 decoder，条件分支按尺度加入 hint；不更新 decoder 参数仍需反传穿过相应下游运算。COCO2017 的 §4.2/T1：LoRA r=64 对 SCEdit 的 FID 13.96/13.82、训练显存 60.57/29.02G；trainable 参数不同，1.98M 小配置虽然更省，FID 13.99 比 19.68M 的 13.82 略退。§4.3 的控制条件实验是另一协议；不以较低训练显存签免费 decoder、线上速度或所有条件质量。

### [PolyDiff v1](https://arxiv.org/html/2312.11417v1)

§§3–5 用量化三角面直接作为去噪表示，而非先做隐式场再后处理；三角面表示不自带跨面连接一致性认证。T1 每类生成 1,000 个样本，点云量尺按网格均匀采样并归一尺度，FID 则每网格八视角渲染；不同表示的基线用自己的生成路径。T2 的 Chair 1000 步：同去噪网络的离散/连续 JSD 14.33/85.49，离散 2000 步反退至 16.69。只给约定样本分布下的差异，不能由点集或渲染分数断定 watertight 或下游拓扑可用。

### [Meta Seamless #286](https://github.com/facebookresearch/seamless_communication/pull/286)

本窗核实 19:59:47Z 公开活动、20:10:18Z 合入（UTC 12-18）。[实际父子补丁](https://github.com/facebookresearch/seamless_communication/commit/85b3e0c1ec665092e52c9e38029e672f3366a7e4.patch)新增独立 600M encoder asset/config/loader：已识别的 fairseq2 checkpoint 可直通，另一路转换历史 fairseq 键、去掉未消费的头/额外归一化参数；构建也删除原独立 chunk mask，不由相对位置参数推同时序或任意旧工件等价。合入版有固定音频夹具的特征均值/标准差检查，未运行。[发布权重地址](https://dl.fbaipublicfiles.com/seamless/models/conformer_shaw.pt)当前 HEAD HTTP 200，只核到长度 2,329,131,983 bytes 及 Last-Modified 12-18 18:58:04Z，不当作首次公开时钟或权重已下载/验证。旧论文架构和下一窗口的 HF 工件另计，不新增 Books。

### [UniGen v1](https://arxiv.org/html/2312.11036v1)

方法段以共享 T5 encoder 分别接 docid 解码器与答案解码器；合成的 Q/D connector 为两条训练路径搭桥，迭代用上轮检索文档及回答更新 Q connector。T3 的 MS MARCO Base 移除 Q connector，R@1 38.75→36.14、B-1 17.02→12.32；移除共享编码器的同组差额更小。NQ 的 Base R@10 88.74 不及 NCI 88.90，不能写成全优；Iter 的参数规模不变也不能省略合成 Q/A、额外外部模型调用、迭代重训和库变动的成本。原实验四卡 RTX3090，固定语料，检索受约束 beam、回答另解码；BLEU 与 recall 都不是忠实度或更新后事实版本。Ch76 只报告这一联合训练对照。

### [GraspLDM v1](https://arxiv.org/html/2312.11243v1)

§IV-E/TII 在同一研究夹具内比较扩散先验与 GraspVAE：16 个物体各五个随机姿态，每次不重试，两组使用同一个 GraspClassifier；64/80 对 61/80，不能据三次差判统计显著性。第三方 6-DoF GraspNet 行未开启其 refinement，不与内部消融混报。只采用 v1 这张同夹具表，不倒填后来双装置版本，也不外推实际安全、时延或任意遮挡下的迁移能力。Ch26 仅报告。

### [Mastering Stacking v1](https://arxiv.org/html/2312.11374v1)

§III/Fig.1 的 CHEF 以既有 RGB Stacking 接触任务为试验：在线收集多任务真实轨迹，冻结经验做离线超参/架构搜索，执行筛出的策略并再收录，最后在两阶段数据上离线训练。§VII-D/T2-D 的热启动后 2M 更新均值 95%，从头 2M 为 91%、4M 为 94%；不是 T1 最终策略整体 96% 的同一对照。T2-C 只用成功过滤后的数据做离线 RL，均值仅 11%，不能用成功筛选替既有广覆盖轨迹。作者估大模型 2M 更新需 16 TPU v3 约 18 天，另花实机交互、重置、筛模型和环境评估；§VII-E 用了仿真设计消融，不能称整个研究零仿真，更非零实机。只有有限任务/夹具证据，非任意策略或世界模型结论。Ch26 仅报告。

### [Social Learning v1](https://arxiv.org/html/2312.11441v1)

冻结接收者权重，通过教师生成文字说明或合成示例传递任务信息，不等于不泄漏。§5/T7–8 只在 LAMBADA/GSM8K 的合成标记对照报告聚合排名，四组在各 100 次中首位分别 8/3、7/4；仅作隐私审计代理，未涉及真人信息提取。1,000 个等可能候选下随机首位每次 0.1%，100 次的期望是 0.1 次，原表注的 1 次与正文概率不符，不采用该注、不据此给显著性或真实风险率。文字生成和重复审计都付费，原样本不直接外流不能替独立隐私验收。Ch66 仅报告受控反侧，不评价如何重建真实记录。

### [VolumeDiffusion v1](https://arxiv.org/html/2312.11459v1)

§§6.3–6.4：在高维三维体积上，训练时加噪末态仍可能留下可用信息，而推理从纯噪声开始。T4 用 5K 子集拆低频混合与末端噪声强度：固定 `beta_T=.03`，低频项从 0 到 .5，R-Precision 50.7%→56.5%；固定 `.02` 则仅 11.3%→11.7%，并有纯噪声下不起物体的反侧。不能把联合最优算成低频充分条件。T5 是体积编解码重建，不是文本一致性：64 格直接训练对 32→64 的 PSNR 29.21 对 28.68、LPIPS .228 对 .167，方向不一致。分辨率提高后的体积表示、显存与重训费用另算；不从重建或图文量尺签实际 3D 几何、部署时延或其他体积表示。Ch24 仅报告。

### [ReMax v3](https://arxiv.org/html/2310.10505v3)

[v2 §4.2](https://arxiv.org/html/2310.10505v2#S4.SS2)已有同 prompt 贪心奖励回退和无偏性，v3 的增量只取附录 B.2–B.3。固定 prompt 且基线不随被采样动作变化时，梯度期望不变；Eq.7 在 score-gradient 二阶矩非零且期望存在时，取按整条轨迹 score-gradient 范数平方加权的奖励常数，才在这类常数中最小化方差。求期望涉及轨迹、奖励与梯度，不能用一条贪心响应冒充最优。按 Proposition 2 的单 token、双 logits 条件，[独立枚举](../_sources/daily-20231220/EVIDENCE_REVIEW_LAST_TOPICS.md)令奖励 +1 的动作概率为 1/4，奖励 −1 的动作概率为 3/4，因此策略的贪心基线为 −1。零基线和贪心基线的向量均值相同，向量方差反从 3/32 升到 27/32；最优常数为 1/2。故不采用原命题在一般有符号奖励上的不等式，也不把反例扩成对既有实测的否定。Ch31 仅报告纠错，不改书。

### [Data Contamination Report v2](https://arxiv.org/html/2310.17589v2)

[v1 §6/T3](https://arxiv.org/pdf/2310.17589v1)已分层表列七个 LLaMA/Llama-2 变体及三个 benchmark；v2 的增量是更广模型、C-Eval 和额外对照。v2 §6/T2 的 Mistral 7B 在 HellaSwag 的 Clean / Dirty i / Dirty ii 为 .8533 / .8287 / .8326，而 ARC 为 .4720 / .5263 / .5769；同模型仍可反向。T3 的 C-Eval 属五样本提示，前述两项是零样本，不拼成同协议。T2 的 Dirty i 包含 input-only 和 input+label，附录 T4 同名列仅 input-only，不可直接合并差分。按模型可知/估计的 Common Crawl 时间和近重片段分层，不是训练暴露标签；不同人口难度与命中覆盖要核，找不到字符串也不能认证无污染。Ch66 仅报告该修订，不视为清洗方案效果。

### [GSVA v1](https://arxiv.org/html/2312.10103v1)

§§3.3–3.4 在 LISA 的语言、空间读出接口上，将每个指代表达绑定自己的掩码 token；不存在的目标另给拒绝 token 和全零掩码，不走该对象的掩码求解。gRefCOCO 验证集 T4 的完整配置与去掉拒绝 token 的 `N-acc` 为 56.45 对 30.32，gIoU 为 63.32 对 51.57；保两个 token 分支但删指代表达时 `N-acc` 为 0。T1 已微调 LISA 的 `N-acc` 是 54.67，比未适配 LISA 的 2.71 强得多；GSVA 未标 `(ft)` 的对照值为 56.45，双方 `(ft)` 比较为 62.43 对 54.67。`N-acc` 只在空目标上计，不代表全请求误拒率；逐对象生成、掩码与监督仍有成本。Ch23 已区分语言目标绑定、密集空间读出与空目标验收；单一数据集支持这里的实现对照，不替通用拒绝机制，故仅报告。

### [Gradient-based Parameter Selection v1](https://arxiv.org/html/2312.10136v1)

§§3.2–3.3 用不经过随机分类头的有监督对比梯度估计下游支集，为每个神经元选部分原位输入连接，随后固定掩码调参。T6 固定被选数量的 CUB 整网、逐层、逐神经元选择分别为 86.86、87.30、88.07；逐神经元随机为 87.17，用随机头交叉熵探针是另一对照，为 87.05。Cars 逐层 90.03 与逐神经元 90.10 相近。Fig.4 是 A100、batch 32、无混精度的单 minibatch，训练显存近全量微调；不能从少量可调连接推断少算前向、反向或已量到节省的总耗时。梯度探针与筛选也付费，排序不等最终更新或普遍最优；不用领域测试支持通用结论。Ch30 已有梯度只提出支集、原位支集与真实算子/显存分账，此处补视觉局部对照，仅报告。

### [FuseMix v1](https://arxiv.org/html/2312.10144v1)

§5 先冻结并分次提取单模态特征，在两对跨模态样本的两侧使用同一个混合系数，再训各自的适配器做对称对比对齐。Fig.5c Flickr30K 图→文/文→图 R@1：无增强 80.5/66.1，随机量化 82.6/67.8，FuseMix 84.8/71.2；T2 的音文检索是另一对照，例如只用 Clotho 15K 时 R@1 文→音/音→文为 15.7/19.7，低于 CLAP-HTSAT 的 16.8/20.0，训练数据也不同。§6.4 的音→图只有定性例子。约 5 GPU-days 的单 V100 数字是特征提取和适配，不含原编码器预训；输出还依赖冻结表示保留的语义，特征存取、训练和独立检索验收仍付费。不把与 CLIP 的跨配方对照写成同预算下 Mixup 的单因果。Ch23 已分独立编码、对齐与融合的成本和信息边界，此处仅报告受限增强。

### [WordScape v1](https://arxiv.org/html/2312.10188v1)

§3 从同一个 Word 文档取结构、文字和渲染布局：原生标签或样式先提出语义实体，无可靠标记时用更噪的格式启发，再渲染并定位边界框。与已从 Open XML 抽取阅读顺序的 LayoutReader 区分，新增的是版面实体弱监督与可重跑管线。T4 的 WordScape 与 PubLayNet 都用 200k 页预训，DocLayNet 目标标签 1k 页时 WordScape、PubLayNet、随机初始化的 mAP 为 .508/.467/.299，69k 时为 .755/.745/.753，差额随目标标签充足而缩小。FUNSD 只验字框，不是 OCR 转写。§4 单快照约 1.25M 件进入标注，其中约 19.9% 失败或拒绝，产出约 5.48M 页；9.5M 是链接量，40M 是估计的可构造页数。渲染、去重、噪声抽验和授权检查仍需单计，格式只是对作者语义的代理。Ch27 已区分标签代理、人工裁决与采集授权，有限迁移结果不改变该设计，仅报告。

## 5. 缺口与下一步

- **已处置的筛选差额**：[终筛回核](../_sources/daily-20231220/TERMINAL_REVIEW.md#返稿一三项独立准入)确认 GSVA、梯度选参、FuseMix、WordScape 狭义准入，均在 §3–4 给出确版、反侧与仅报告理由。[三项代表排除](../_sources/daily-20231220/TERMINAL_REVIEW.md#返稿二一项独立准入与三项排除)不重计长上下文改写与下游图像偏差的旧公开核心；跨语言可靠性只作防御覆盖提醒，不采用攻击流程或未经验证的防御效果。[末段七项独立证据](../_sources/daily-20231220/EVIDENCE_REVIEW_LAST_TOPICS.md)和[确版修订及协议回核](../_sources/daily-20231220/CALIBRATION_REVISIONS.md)已消费：Social Learning 限防御审计，ReMax 保留独立反例，污染报告保留 T2/T4 不同分母；R1037 等旧结果仅作代表排除。
- **Books**：[PowerInfer 独立证据与 PRE](../_sources/daily-20231220/POWERINFER_REVIEW.md)确认 Ch54 已有覆盖，不写。SPT [写前回执](../_sources/daily-20231220/BOOKS_PRE_SPT.md)后由主对话实际写 Ch29，[独立写后](../_sources/daily-20231220/BOOKS_POST_SPT.md)通过。只补稀疏支持改变实际前后向，保留质量反侧、重排开销、稠密回退和 T3 口径，不写提速倍数。本作者未改书。
- **本窗终态保留项（机构档案）**：[历史入口复查](../_sources/daily-20231220/REVISION_NOTES.md#机构历史入口定点复查)已记录实际 CDX 与重放：Google 旧 Pubs 无本窗捕获、Anthropic 两帧在右界之外；Meta、智谱、Kimi、ERNIE、MiniMax 旧 URL 这组未得同期正文。只在取到各源的可枚举同期目录或能定日的具名技术原件时定点重开该源；不能将 CDX、窗外页面或工件切片代全日。不用于正面证据、Books 或无遗漏判断。
- **本窗终态保留项（定日及暂停）**：VideoPoet 原始博客已证 `2023-12-19T13:08:00-08:00` = BJT 12-20 05:08，不列本窗；只凭早于本窗 16:00Z 右界的同核心项目快照或原稿定点重开。现有项目回放/旁证只支持次窗，后日 arXiv 与年报不重计。Seed 只待带日期缺失明细；暂停混元只待明确授权，不发旁路请求。三者不用于本窗正面证据、Books 或无遗漏判断。
- **本窗终态保留项（精确版本）**：Graft 有系统设计增量，但 IEEE 的 Early Access 日期仍无时钟，Crossref 12-07 是建档，作者 PDF 无可定时公开。只在出版者给出同 DOI 的带日期在线发布或同核心同期原件时定点重开。Paloma 仅采用当日 arXiv v1 协议，较早数据集/模型卡的首发仅凭能定日的官方原件重开。保留范围不用于正面证据、Books 或无遗漏判断。

## 6. 复核

复核者：12-11～12-15 日期隔离作者（非本日报作者），与主对话的末段独立复核分工。

结论：通过

独立复取本窗早榜和 DataCite 冲突控制，复用先前实取的右缘榜；按来源、主题、重复/范围/继续审阅理由分层抽查，不视整页为待审队列。终筛新增七项的处置已回核：四项仅报告，三项代表排除；Moonshot 已补实三个具名默认分支，历史目录仍隔离。§3/§4 的 37 个家族逐一核对日期、标题和链接：25 项标准、12 项深入，35 项仅报告、PowerInfer 已有覆盖、SPT 唯一整合。复用[首批与差分](../_sources/daily-20231220/EVIDENCE_RECHECK.md)、[第三批](../_sources/daily-20231220/EVIDENCE_THIRD.md)、[末段七项](../_sources/daily-20231220/EVIDENCE_REVIEW_LAST_TOPICS.md)和实际 [Ch29 写后](../_sources/daily-20231220/BOOKS_POST_SPT.md)；终筛新增四项均有确版反侧、边界与 Books 结论。未复现或补全未捕获目录；§5 只保留有明确恢复条件的外部缺件。V3 结构校验通过。
