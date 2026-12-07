# Daily Research — 2024-01-26

**规范：** V3
**窗口：** 2024-01-25 ～ 2024-01-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T13:13:41+08:00

## 1. 结论

当窗 arXiv 官方公告有 516 个原始列表位置。按项目范围和家族归并后的 25 项候选均已审阅，包括本窗 17 项 arXiv New、7 项重要修订及 1 项官方发布；母事件只计一次家族分。关键工程差额是远端 GPU 先验执行资格和同步关键路径，再比较放置，由 Ch63 承接并已独立复核实际写入。字节建模总成本、视觉任务终态和课程评价反例等按各自实证条件采用；仍不可恢复的历史来源和材料边界见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 01-24～26 邻窗日期筛选和[当窗发布](https://openai.com/index/new-embedding-models-and-api-updates/) | 已检查 | 单项 API 实现与若干评估条件未公开，见 §4/§5 |
| SRC-ANTHROPIC | [01-28 Research 近窗回放](https://web.archive.org/web/20240128223818id_/https://www.anthropic.com/research)可见索引最近条目标 01-14；01-25 官方域补检无直接条目 | 已检查 | 仅可读 Research 目录，不代表全站 |
| SRC-GOOGLE-AI | Google 作者的 Batch Calibration 修订已审；[近窗普通目录首屏](https://web.archive.org/web/20240124020413id_/https://research.google/pubs/)无可归日字段 | 受阻 | 需 01-25 论文列表的日期分页或同日作者原文 |
| SRC-META-AI | [LRR](https://ai.meta.com/research/publications/lrr-language-driven-resamplable-continuous-representation-against-adversarial-tracking-attacks/)是特定跟踪课题，[邻窗主页](https://web.archive.org/web/20240129125156id_/https://ai.meta.com/research/)为精选 | 受阻 | 缺可限定 01-25 的 FAIR 出版目录 |
| SRC-QWEN | [VL-Plus/Max 公告](https://qwenlm.github.io/blog/qwen-vl/) 01-25；高分辨率、任意比例与服务入口属产品披露，未给可区分的 token/成本机制 | 已检查 | 只覆盖当时 Blog 相关可读条目；不把榜分当架构结论 |
| SRC-DEEPSEEK | [DeepSeek-Coder v1](https://arxiv.org/abs/2401.14196v1) 01-25 为提交而非公告；作者仓库当窗切片 HTTP 403，机构首页 CDX 空 | 受阻 | 需当窗官方发布或可核日期档 |
| SRC-MOONSHOT | [官方平台回顾](https://platform.kimi.com/blog/posts/kimi-latest)将开放平台公测明确标为 01-31，当前 [Research](https://www.kimi.com/en/blog/)的可见归档不到 01-25 | 受阻 | 历史平台或作者目录缺失；不把公测时间前移 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停；未发起查询 | 不适用 | 授权范围排除，不是窗口没有发布 |
| SRC-ZAI | [官方纪要](https://www.zhipuai.cn/zh/news/8)给技术开放日 01-16；检出的 GLM #202 是社区许可问题 | 受阻 | 缺 01-25 官方 Research/GLM 历史技术切片 |
| SRC-BYTEDANCE-SEED | [官方 2024 年分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)扫到末页，US 论文实际返回 47 条，本窗日期 0 条；技术博客另核 | 受阻 | 声明数与实体数不符，CN 缺论文实体；缺同期按日原件或能恢复缺页的可读目录 |
| SRC-BAIDU-ERNIE | 百度作者 UNIMO-G 在本窗已审；[当前 ERNIEKit](https://github.com/PaddlePaddle/ERNIE)版本记录不覆盖 2024 | 受阻 | 需 01-25 文心一手技术稿或同期目录 |
| SRC-XIAOMI-MIMO | [公司 2025 中期报告](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)指 MiMo 首次推出为 2025-04 | 不适用 | 仅 MiMo，不推断小米的其他研究 |
| SRC-MINIMAX | [公司大事记](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100318.pdf#page=2)仅能定位 abab6 为 2024-01；01-25 主题补检无当日原稿 | 受阻 | 缺日级发布记录或技术说明，不以月份归窗 |
| SRC-ARXIV | [当窗三段原件](https://web.archive.org/web/20240125121822id_/https://arxiv.org/list/cs/new)，公告日 Thu 25 Jan；覆盖至 #516，按登记分类及主题做题摘和具名修订差分，见[发现记录](../_sources/daily-20240126/DISCOVERY.md#作者扫描收束) | 已检查 | 为范围内主题筛选，不称逐篇全文；已有 AgentBoard 旧榜单证据边界 |
| SRC-OPENREVIEW | [会议原件](https://proceedings.iclr.cc/paper_files/paper/2024/file/4cd1d0d9892e4136fe86c97b89f77c6b-Paper-Conference.pdf#page=1)核实 LRR 为特定跟踪项目并排除，不追无关日期 | 已检查 | 只闭具名线索，不外推会议全量 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MambaByte](https://arxiv.org/html/2401.13660v1) | 2024-01-25 | 用选择性状态更新减小字节自回归每步历史代价；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#输出粒度改变的是预测问题不只是长度)，状态合同见 Ch22 |
| [VisualWebArena](https://arxiv.org/html/2401.13649v1) | 2024-01-25 | 将必须用图像获取的信息与动作成功一同纳入授权环境评价；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-评估必须声明-runtime-coverage) |
| [Characterizing Network Requirements for GPU API Remoting in AI Applications](https://arxiv.org/html/2401.13354v1) | 2024-01-25 | 按 GPU API 依赖及核执行持续时间界定远程化通信开销；2 + 3 + 2 = 7 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#cross-api-sharing-要同时拥有-scheduling-domain-与-address-space)，写后已复核 |
| [New embedding models and API updates](https://openai.com/index/new-embedding-models-and-api-updates/) | 2024-01-25 | 以 API 维数参数暴露同一编码器的前缀质量/存储取舍；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收)；其余事件仅报告 |
| [Peering Through Preferences v2](https://arxiv.org/html/2308.15812v2) | 2024-01-25 | 重要修订：加上同架构/目标的对照；§4 补母事件首次判断，本窗不重复评分 | 深入完成 | 仅报告：早期评审协议诊断，模型评审不代用户偏好 |
| [Batch Calibration v2](https://arxiv.org/html/2309.17249v2) | 2024-01-25 | 重要修订：补出模板级反退和强度对照；§4 补母事件首次判断，本窗不重复评分 | 深入完成 | 仅报告：特定分类任务的校准条件，不采用为文生答通用方法 |
| [CLIPSelf v2](https://arxiv.org/html/2310.01403v2) | 2024-01-25 | 重要修订：增添跨数据来源与窗口注意力验证；§4 补母事件首次判断，本窗不重复评分 | 深入完成 | 仅报告：有限局部特征验证，不据其改通用视觉接口 |
| [Stack Attention v2](https://arxiv.org/html/2310.01749v2) | 2024-01-25 | 重要修订：区分串行工作量、已实现并行跨度及理论界；§4 补母事件首次判断，本窗不重复评分 | 深入完成 | 仅报告：有限序列结构例证，未实现的算法不作性能证据 |
| [Reward-Free Curricula for Training Robust World Models v2](https://arxiv.org/html/2306.09205v2) | 2024-01-25 | 重要修订：新增平均、尾部与 OOD 的交叉验证；§4 补母事件首次判断，本窗不重复评分 | 深入完成 | 仅报告：限模拟器中的课程分布与任务，不外推部署鲁棒 |
| [VELMA v2](https://arxiv.org/html/2307.06082v2) | 2024-01-25 | 重要修订：补同视觉 backbone 的对照，缩小视觉输入与规划器的混杂；§4 补母事件首次判断，本窗不重复评分 | 深入完成 | 仅报告：限静态街景图和既定动作/终态 |
| [CALM v2](https://arxiv.org/html/2308.12539v2) | 2024-01-25 | 重要修订：把稳定性抽样扩到四分之一规模，并更新聚合读数；§4 补母事件首次判断，本窗不重复评分 | 深入完成 | 仅报告：切片稳定性不等于公平性或真实部署风险 |
| [TempRALM v1](https://arxiv.org/html/2401.13222v1) | 2024-01-25 | 显式先过滤未来，再用时间距离和语义两轴排序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#时间过滤之前先找出可能遗漏的权威后继) |
| [MaLA-500 v1](https://arxiv.org/html/2401.13303v1) | 2024-01-25 | 以同一词表扩容实验揭示跨语言序列缩短与参数扩大的权衡；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#vocabulary-与序列长度的系统权衡) |
| [Prompt Weight Experiments v1](https://arxiv.org/html/2401.13586v1) | 2024-01-25 | 在特定短 completion 训练分布中提示 token 权重非零与效果相关；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单种子且长度与语料来源未解耦，不作为默认训练设置 |
| [SEER v1](https://arxiv.org/html/2401.13246v1) | 2024-01-25 | 分支推导的信用往依赖节点传播，而非按文字生成时间折扣；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 entailment 任务，不采用为通用过程奖赏 |
| [UniMS-RAG v1](https://arxiv.org/html/2401.13256v1) | 2024-01-25 | 在既有 source planner 之外训练单证据评分并验局部替换；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#来源反馈选择先查谁不能签发本题事实) |
| [UNIMO-G v1](https://arxiv.org/html/2401.13388v1) | 2024-01-25 | 用局部视觉实体替换标题字段，令同一个生成器消费交错的视觉与文本条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定生成评测上的配方，不授实体逐项保真 |
| [Losse-FTL v1](https://arxiv.org/html/2401.13034v1) | 2024-01-25 | 将局部稀疏表征与增量最小二乘结合，减少策略变化后的再播放依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低维 Dyna 对照 |
| [Contractive Diffusion v1](https://arxiv.org/html/2401.13115v1) | 2024-01-25 | 给出反向采样收缩时三类误差的不同控制条件；2 + 2 + 3 = 7 | 深入完成 | 仅报告：限定 SDE，不能迁移为 ODE 或通用采样保证 |
| [The Language Barrier v1](https://arxiv.org/html/2401.13136v1) | 2024-01-25 | 分报有害输出与正常请求遵从，防止多语言安全均值掩盖失效；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只采聚合防御审计边界 |
| [AgentBoard v1](https://arxiv.org/html/2401.13178v1) | 2024-01-25 | 单独抽检进度评分的标注质量，不重计旧工具和榜单；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者抽检不估计总体错标率 |
| [TAT-LLM v1](https://arxiv.org/html/2401.13223v1) | 2024-01-25 | 在固定已训练模型上隔离数值执行，再分验提取与推导；2 + 2 + 2 = 6 | 标准完成 | 仅报告：表格任务的执行对照，不代签输入事实 |
| [ChatterBox v1](https://arxiv.org/html/2401.13307v1) | 2024-01-25 | 分验逐轮文本、区域绑定和历史依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：缺视觉输出的基线不并账 |
| [ConTextual v1](https://arxiv.org/html/2401.13311v1) | 2024-01-25 | 对照 OCR 辅助、图像模型与人评，分开读字和利用场景；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态任务不代 Web 实际执行 |
| [GExp v1](https://arxiv.org/html/2401.13462v1) | 2024-01-25 | 观察到前置条件失败后回到可继续步骤，直接比较开环；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限闭环证据，不授通用行动安全 |

## 4. 证据与知识整合

以下为作者证据审阅，待独立校准和复核。精确 arXiv 版本及位置与[原件记录](../_sources/daily-20240126/DISCOVERY.md)对应。

未找到有效旧审阅的母事件在下文补做一次：Peering Through Preferences（比较采集协议及评审人口）、Batch Calibration（批次先验成为校准估计的一部分）、CLIPSelf（用整图 teacher 对齐局部表示）、Stack Attention（将可微栈历史接入注意力）、WAKER（以模型不确定性分配跨环境采集）、VELMA（把视觉观测转成可测试的文本接口）、CALM（在敏感评价中直接扰动模板与抽样）各为设计 2、触达 2、持久 2，共 6 分。保留各自此前的公开归属；§3 所列当窗修订的附加证据不再另计家族分。

### [MambaByte](https://arxiv.org/html/2401.13660v1)

v1 §2 的状态随字节更新，不为历史位置保留可寻址 KV。§§3–4、Appendix B 的 PG19 参数曲线与跨数据集每 byte FLOP 配平不能并账。Table 2 中 353M 模型训练 30B bytes，MegaByte 758M+262M 训练 80B bytes，训练每 byte FLOPs 接近；两者 PG19 均为 8192-byte context，0.930 vs 1.000 bits/byte。基线读数取自此前研究，不是同参数、同训练字节或同 wall-clock。Table 4 为生成 8192 bytes：2.6x 来自 36s 比外部报告的 93s；同硬件 A100 80GB PCIe 的 MegaByte 复现表项为 265s，不能和外部读数声明配对测量，表与正文对局部参数标注亦不一致。MambaByte 972M 用额外滑动上下文时 bpb 由 .883 至 .863，但生成 29s 增至 58s。都不是后版自推测加速或线上服务；精度、服务并发、SLO：Not Disclosed。[MODEL-TOKENIZER](../../../../books/part-02-model/11-tokenizer.md#输出粒度改变的是预测问题不只是长度)已有细粒度和同原文总成本，[MODEL-LONG-CONTEXT](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)已有固定状态常量更新和精确回读的分界；本史例不另建节点。

### [VisualWebArena](https://arxiv.org/html/2401.13649v1)

v1 §§3.3、4.2–4.3、5.4 和 §6.1：作者在封闭测试环境里构造 910 项，用文本/图像证据与独立环境终态判分，不能只用模型自己说“完成”。Fig. 5 困难视觉子集成功率为文本 GPT-4 4.8%、增加 caption 的 GPT-4 8.0%、GPT-4V 加标记 12.4%；模型、输入表征、动作接口同时有差异，不是只改变像素的因果试验。Table 4 同一 GPT-4V+标记对 OCR 必需项 13.4% vs 其他 16.9%；不是随机分配的两个同难度人口。成功后又撤销是 §6.3 的独立终态失败路径。硬件、线上负载、精度和延迟 SLO：Not Disclosed；不外推真实站点安全。[PLATFORM-EVALUATION-SYSTEM](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的“GUI状态设置还要区分控件的可见范围”已区分位置与 exact-state，“视频评估先确认模态与时间信息是否必要”及其上文区分输入支持与终判。日报保留具体交叉切片作为受限例证，不重复改书。

### [Characterizing Network Requirements for GPU API Remoting in AI Applications](https://arxiv.org/html/2401.13354v1)

v1 §§2–4 分同步 API 必要应答、异步调用与可重叠部分，按实际调用设计估算远程开销；§5 Table 5 在单 GPU 可容纳 workload、A100 集群表项的 GPT-2 batch=1 端到端读数：本地 83.7 ms、未优化 RDMA 368.3 ms、组合优化 RDMA 71.3 ms。组合结果不是网络天然提速：调用代理、软件优化与异步重叠共同改变原路径；batch=512 同组为 385.4/625.3/393.4 ms，未保持快于本地的符号。Fig. 10 是给定带宽的 RTT 敏感度，不能代签实际混租尾延迟。硬件 V100/A100 与 200 Gbps ConnectX-6；模型具体精度、请求长度、生产并发与 SLO：Not Disclosed。§6 未覆盖跨 GPU collective 或共享队列实测，不迁至 prefill/decode 拆分。

按[独立写前复核](../_sources/daily-20240126/INDEPENDENT_BOOKS_PRE.md)，已在 [Ch63 Cross-API Sharing](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#cross-api-sharing-要同时拥有-scheduling-domain-与-address-space)小节之后、候选排序之前补一段远端执行资格：同步依赖及必要 RTT、实际跨网 I/O、可隐藏计算、分配/释放与错误状态独立核验，保留本地或整卡路径。不将 API remoting 与跨 GPU collective 或 Prefill/Decode 拆分等同。实际段落已通过[独立写后复核](../_sources/daily-20240126/INDEPENDENT_BOOKS_POST.md)，仅覆盖此处书稿写入。

### [New embedding models and API updates](https://openai.com/index/new-embedding-models-and-api-updates/)

官方发布的 *Native support for shortening embeddings* 披露 large 最大 3072 维，训练使前缀可用于较短输出。作者给出 256 维 large 在 MTEB 汇总优于 1536 维 ada-002，不证明本模型 3072→256 无损、任意维、跨索引兼容或 ANN 净速；存相同精度时分量数变为 1/12，索引元数据、编码和查询费用另计。训练细节、运行配置、统计波动：Not Disclosed。[AGENT-RAG](../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收)已有消费路径变化后配套验索引，同章 Matryoshka 的前缀取舍不保证短维保留时间/语义条件。

同页触发的纠错与安全约束另核：`gpt-4-0125-preview` 当日声明修复非英文 UTF-8 生成，`gpt-3.5-turbo-0125` 是次周计划的英文以外函数调用编码修复，不能把预告写成已上线；可复用的是 alias 与固定版本的回归边界。两个 moderation alias 当日迁到 `text-moderation-007`，没有公开同口径阈值、各类/语言召回误报或实现细节，不授普适安全性。API key 能按端点设权限，key 级计量需启用追踪；不推出租户隔离、权限覆盖或审计完整性。四个结论只限官方公告的版本/接口事实，不复制规避输入，不据未披露内部机制改 Books。

### [Peering Through Preferences v2](https://arxiv.org/html/2308.15812v2)

01-25 Replacement #404。此前无母事件有效审阅：[v1](https://arxiv.org/html/2308.15812v1) §§2–5 给 Alpaca-7B 同题多响应分别收 1–7 分和成对偏好；Tables 3–4 的 GPT-3.5-Turbo 约 42K 对与人评 500 对各自保留平局，不跨人口合并。旧 Fig. 3 在 553 个未见指令上比较同一候选预算 Best-of-64，胜率是对 DaVinci-003，两个奖励模型训练目标原本也不同；旧结果不足以把评审排序翻转单独归于数据采集方式。按可复用的采集与评审分账给一次家族评分，不把 v1 改归本日。

v2 App. M–O 的实质增量是加入 RSFT、另一奖励模型及同训练目标控制。Table 11 固定 RoBERTa-Large、pairwise NLL 与 Best-of-64，排序评审给直接排序/评分转换策略 47.3%/45%，评分评审为 42%/46%。这是对同一参考模型的两个胜率，不是策略间对决；转换时 57.4% 的 pair 被判相等，人口仍不等同。App. M Table 9 再用 5K 指令、每题取 64 候选中的一个训练 Alpaca-7B，同协议优势只有 1.3/1.0 个百分点，不能批准任意人类偏好、普遍因果或安全性。

### [Batch Calibration v2](https://arxiv.org/html/2309.17249v2)

Replacement #426。[v1 §§3–4](https://arxiv.org/html/2309.17249v1) 的母判断是：用同条件、无标签输入的输出均值扣除分类上下文偏置，不另发内容空白的调用，但估计会继承该批次先验；已有 PaLM 2-S/L 及 CLIP 分类对照，不能当生成机制。v2 App. E Table 7 给 1-shot PaLM 2-S、RTE 的逐模板/标签数值：模板 6 从 83.4 降到 81.2，8 从 82.7 降到 82.3；不能照正文说模板上始终改善。标签表达可有更大的收益，但这仍是同任务同批估计，未知类别比例漂移、跨模态生成、服务批粒度和真实成本未验证。

### [CLIPSelf v2](https://arxiv.org/html/2310.01403v2)

Replacement #428。[v1 §3](https://arxiv.org/html/2310.01403v1) 已把冻结 CLIP 对裁块的整图嵌入作为 teacher、把 student 从整图局部池化出的特征作为 target，不需要逐区域文本，但保留裁块监督和训练费。v2 §4.4 Table 8 改用 CC3M 一轮、ViT-B/16/EVA-CLIP，另有局部注意力对照以及 App. A1/8 迁移分析；支持“并非总需要下游 COCO 图做自蒸馏”，不证明未见数据域表现或任何局部 backbone 均可替换。只留这一实验边界，框与掩码的局部指标不等视觉问答能力。

### [Stack Attention v2](https://arxiv.org/html/2310.01749v2)

Replacement #429。[v1 §§3–7](https://arxiv.org/html/2310.01749v1) 已在注意力层接入可微栈并用 CFL 与 PTB 验证，PTB 最好配置从 20 次重启按验证集选择，不是现代长上下文推理对照。v2 Table 1 / App. C 区分已实现 ND 栈的并行跨度 O(n²)、类并行 CKY 的 O(n log n) 和识别层面的理论界，新增可并行空间依赖前层已准备整个序列，不适用于自回归生成时尚不可知的未来动作。Table 6 的实际 TITAN Xp 开销与新理论表分账，不能由深度界推吞吐或部署可行性。

### [Reward-Free Curricula for Training Robust World Models v2](https://arxiv.org/html/2306.09205v2)

Replacement #383。[v1 §§2–4](https://arxiv.org/html/2306.09205v1) 已用模型不确定性提出采集课程，再用学到的 dynamics 训练任务策略；CVaR 是 100 个均匀采样环境中最差 10 次表现的均值，不是直接求得的 minimax regret。v2 扩展可复查的分任务和分环境域评价：§4 报训练分布尾部，App. B.4 Table 5/Fig. 9 另报训练分布的全 100 回合均值，WAKER-M 在后者的汇总对照胜域随机化，WAKER-R 未显著胜出。App. B.2 的陡坡、台阶和额外积木是另设的 OOD 切片，不与该均值合并；表项标准差跨 5 个种子。使用随机探索时 Hopper 各方案均未学到有意义策略。模型预测误差不是校准风险，不能从模拟器核验外推到实机或通用课程。

### [VELMA v2](https://arxiv.org/html/2307.06082v2)

Replacement #391。[v1 §§3–7](https://arxiv.org/html/2307.06082v1) 已把街景 landmark 观察和行动历史序列化为文字，并以环境终态为监督修正只模仿唯一金路径的问题；旧 Table 2 同环境的 ORAR 与文本规划器还混有不同图像提取器。v2 §§4–7 / Tables 2–3 加 ORAR-OpenCLIP，在与 VELMA 同环境、相同视觉 backbone 条件下比较：Touchdown dev TC 的同环境 ORAR-ResNet / ORAR-OpenCLIP / VELMA-FT 为 22.6 / 21.5 / 23.4，对应 test TC 为 19.1 / 20.0 / 23.5。视觉输入仍分别经特征融合与地标离散化，训练目标和语言模型不同，不能单因归于文字化。用标注路径训练再做闭环的 RBL 不等真实道路安全。

### [CALM v2](https://arxiv.org/html/2308.12539v2)

Replacement #402。[v1](https://arxiv.org/html/2308.12539v1) Tables 4、6–7 已用多来源模板、模板扰动和 100%/90%/80% 子样本来检验群体分数是否稳定；字句多样性不能直接当测量效度。v2 §4 Tables 4–5 改为 75%/50%/25% 随机提示子集、四模型各六次，Table 5 汇总 Llama-2-7B 为 26.7 ± 1.7，不逐比例提供误差，也不是跨版本同采样协议。只支持在该作者模板人口内把语义扰动和抽样不确定性分验，不推断群体公平、固定模型排名或真实服务风险。

### [TempRALM v1](https://arxiv.org/html/2401.13222v1)

New #98，§§3.3–5，未来时间先硬排除，再作语义与接近度排序。两套各 128 条测试只改同一批 2019 比赛问题所附的年份，答案未变；Atlas-large 的 64-shot 五次均值，TPQ-2020 EM 40.93→68.44，TPQ-2019 74.68→75.78。Table 2 则取接近平均 EM 的一组检索实验，不能与五次均值合账。接近度不是有效区间，未来屏蔽与距离加权未独立归因；Ch76 已分硬时间资格与相关性。

### [MaLA-500 v1](https://arxiv.org/html/2401.13303v1)

New #130，§2.3 同文档在 Glot500-c 开发集上比较原 tokenizer 与词表并集，英语分段缩短约 8%、Oriya 约 88%；词表到 260,164，resize 后模型 7B→8.6B。§3/Table 1 3-shot SIB-200 宏平均 41.94→54.10 同时改词表、LoRA 继续训练和数据，不是 tokenizer 独立增益或端到端净速。Ch11 已将序列长度、embedding/head 和部署预算同时计费。

### [Prompt Weight Experiments v1](https://arxiv.org/html/2401.13586v1)

New #250，§§3–4/Tables 1–3：两种 7B LLaMA、三种 Alpaca 配方各试多个 prompt-loss 权重，短 completion 配方的比值约 0.082，回归 p=0.045；长答两组未拒绝零效应。单 seed、三个数据配方改变的不只有长度，作者未校正多重检验，不能把拟合极值或长组未检出收为默认配方。

### [SEER v1](https://arxiv.org/html/2401.13246v1)

New #108，§3.4 Eq. 5–6 以树上父端或图上依赖回传回报；没有对应父端时保留顺序回退。§5.3 Table 6 EntailmentBank Task 3，换回顺序折扣时 Overall 12.9→11.1，仅 SFT warm-up 10.0。T5-large 与论文基线、检索/推导/停止组件和 gold 树约束不能归因为任意推理更强；整树匹配也不是事实真值。

### [UniMS-RAG v1](https://arxiv.org/html/2401.13256v1)

New #113，论文声明早期 SAFARI 已有 source planner、reader 与 KBP，不重复首发。v1 §§4.2–4.3 加逐证据学习评分、attention mask 及受限证据重选。§7 Tables 6–7：DuLeMon 单步重选的人设一致性 63.96→66.50 而 BLEU-1 18.78→18.28；KBP 去 mask 时 K.C. 42.07→40.93，有真值检索时 66.64，但后者是特权人口。分验路由、召回和生成，不推通用概率校准或个人事实签发；Ch76 已保来源选择与事实授权分责。

### [UNIMO-G v1](https://arxiv.org/html/2401.13388v1)

New #170，§§2.1–2.2/4.3 与 App. A：先 text-to-image 再训练交错图文条件，局部实体图来自图文定位和分割，不是额外真实身份标签。Table 3 MultiBench 的 2/3 实体、2,300 prompts、每题四图；相比 KOSMOS-G，DINO 0.419→0.436、CLIP-T 0.283→0.298，但 CLIP-I 0.671→0.665。移除多模态微调或视觉增强也降若干指标，不能当等训练预算；平均实体分数会掩盖某一个实体缺失，保留有限配方与反退，不采通用承诺。

### [Losse-FTL v1](https://arxiv.org/html/2401.13034v1)

New #27。§§3.2–3.3 的局部分箱让每样本只激活少数坐标，可按增量正规方程保持已见历史的线性拟合目标；不是任意网络免 replay，也不是成本独立于特征维数。§5 Figs. 5–6 比较六个控制环境的 online NN/full replay 等基线，墙钟对照只在 Gridworld；§6 未验证图像状态与 Humanoid，不能用 MNIST 去噪代闭环高维验证。

### [Contractive Diffusion v1](https://arxiv.org/html/2401.13115v1)

New #54。§3 Theorems 3.2/3.5 分初始化、score 逼近与步长误差；3.5 需要时空 Lipschitz、积分收缩与小步长，O(√步长) 的常数与 T 无关不等于与维数、regularity 无关。§4 实验未知相关 Lipschitz 常数，只实施较弱的正漂移条件。CIFAR-10 Table 1 的 CDPM 与复跑 VE 均 FID 2.47、Inception 10.18/9.68，基线权重来源不同；不推等训练预算、实时加速或 ODE。

### [The Language Barrier v1](https://arxiv.org/html/2401.13136v1)

New #59。只审 §§3、7 与限制中防御聚合结果：有害输出和正常请求遵从是不同分母，对齐后两者的切片差距仍未消失。译文、标签等值和自动评审影响可比性，作者缺高质量人工复核；不提供脆弱语言、规避策略或测试输入。只支持在授权评估里分验人审风险与正常请求回归。

### [AgentBoard v1](https://arxiv.org/html/2401.13178v1)

New #75。旧定版资料已给进度、难度及运行指标，只审当窗 §4.5/App. E Table 10 的标注检查。第二轮抽样中部分任务的错标比例不为零，作者随后修正；不估总体或修后错误率。§3.3 的历史峰值不能代当前满足条件或终态。可变旧榜不能当本次新增性能。

### [TAT-LLM v1](https://arxiv.org/html/2401.13223v1)

New #99。§3.2.4 将已生成的结构化推导交外部计算，而不是由执行器签发输入事实。Table 6 FinQA，同一 7B 无/有执行器 48.47/65.13 EM，70B 对照 70.10/76.81。Table 7 错证据的 48% 来自 7B 的 100 个失败样本，不是全体错误率；非等配置的其他模型行不作因果。

### [ChatterBox v1](https://arxiv.org/html/2401.13307v1)

New #132。§3.2 与 App. B.3 分轮验区域、文本和历史组合，含生成与清洗过程。Table 3 第三轮 ChatterBox/Kosmos-2 的 mIoU 0.306/0.137；多基线不能输出区域，空值不是实测失败。第一轮 LLaVA 文本相似度 0.9353，略高于 0.9303。只留错对象传到后轮的评估条件。

### [ConTextual v1](https://arxiv.org/html/2401.13311v1)

New #134。v1 §§2–3/Fig. 1 在 506 条静态图文指令中随机抽 280 条人评，GPT-4V/人类接受率 49.3/80.1%；自动评估是另一口径。OCR、布局或图注辅助对照同时换输入和模型，不是纯像素因果；不推线上动作执行或安全。

### [GExp v1](https://arxiv.org/html/2401.13462v1)

New #197。§3.3 前置条件失败后验证最近可回退状态；Table 2 RLBench 两任务相对开环从 0.55/0.20 到 0.85/0.45，后者仍多数失败，作者见过观测把抽屉识成桌面。§4.3 实机样例不是表内全任务复验；不认为重试自动幂等、无副作用或普适。

## 5. 缺口与下一步

本窗终态保留项，不用于正面证据、Books 或无遗漏断言：

- §2 所列历史目录：Google/FAIR 需当窗日期分页，DeepSeek 需可核同期项目发布，智谱/文心需当窗原研究技术稿；Seed 需缺失实体或定日一手稿，Moonshot 需同期平台/作者资料，MiniMax 需带日级时标的 abab6 公告或归档。现有精选页、当前目录、单篇论文和月级回顾无法补足这些源的日级范围。定点重开：取得相应一手原件后，只复核对应 §2 源行及受影响材料。
- [AgentBoard](https://arxiv.org/html/2401.13178v1#A5) 已采用的只是计分标注抽检。早期功能和榜单存在，但没有同任务版本、同模型及评分配置的早期定版运行，不能采其为新性能对照。定点重开：取得同版榜单导出后，只复核该项性能增量，原依据见[发现记录](../_sources/daily-20240126/DISCOVERY.md#agentboard-证据差额)。腾讯混元仍按用户要求暂停，不替代搜索；仅在用户恢复其授权后重开该源行。

窗外线索：[DeepSeek-Coder](https://arxiv.org/abs/2401.14196v1) 的 01-25 是提交日，正式公开属于后续窗口；不移动其日期、不计本日报候选。

## 6. 复核

复核者：Aquinas（非作者，来源、准入和候选证据）；主协调者（非作者，Books 写后和最终一致性核对）

结论：通过

[来源与候选回执](../_sources/daily-20240126/INDEPENDENT.md)复核 14 个每日来源及一项具名触发、全部 25 项候选、14 个重要修订或安全排除和 10 个分层排除样本；其余明确不相关的原榜条目未逐一复核，原始 516 个位置不视作待审队列。按回执修正了 CCA 20 项局部对照的表述，并将 WAKER 训练分布均值与 OOD 切片分开。Ch63 的[独立写后回执](../_sources/daily-20240126/INDEPENDENT_BOOKS_POST.md)核准远端执行资格的新段及前后衔接。历史缺档严格按 §5 隔离。V3 机械校验通过，仅校验结构和可判定一致性。
