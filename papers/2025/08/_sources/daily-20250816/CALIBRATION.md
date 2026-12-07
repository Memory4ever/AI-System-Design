# 2025-08-16 Daily 首批准入校准

窗口仅 2025-08-15 00:00 至 2025-08-16 00:00（北京时间，右端不含）。从当期原源启动，不继承旁日或旧周报证据、不调整既有论文日期。以下保留首批提名时的范围；[独立首批准入回执](INDEPENDENT_ENTRY_20261123.md)已通过八项，[现稿](../../16/README.md#4-证据与知识整合)记实际证据和 #613/#748 后续处置。未签独立 Evidence 或 DAY，不写共享章。

## 官方原榜与日期对照

- 实取 [arXiv 当期 CS 原公告](https://web.archive.org/web/20250815095544id_/https://arxiv.org/list/cs/new) HTTP 200，`Memento-Datetime: Fri, 15 Aug 2025 09:55:44 GMT`，正文标题 `Friday, 15 August 2025`；解压响应体 **2,432,175 bytes**，SHA-256 `87080d8d56a4feec68d5e9657b223bf7747b4a9fb71582a6bb5eaa5bdc652375`。按 [2025 当期的 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，美东周四 08-14 20:00 EDT（北京时间 08-15 08:00）对应这份周五页签。没有美东周五晚公告不等北京时间周五无公告；计算值和捕获时刻均非单篇实测公开时刻。未用 Catchup。
- [前档 08-14](https://web.archive.org/web/20250814100401id_/https://arxiv.org/list/cs/new)与 [后档 08-18](https://web.archive.org/web/20250818093607id_/https://arxiv.org/list/cs/new)都实际返回 200 和相应页签；各有实际首项正控 `2508.09144`、`2508.10903`。只核六个 New 的精确 ID，前后档均无：#67/#72/#133/#175/#211/#404（含下批 #175）；这不是旁日题摘筛选。#672 GLM 在前档 #691、当档 #672、后档 #539 都是 Replacement，按 [官方各版提交记录](https://arxiv.org/abs/2507.01006#submission-history)及公告截止，依次定位 v3、v4、v5；不是用同一 ID 的在场证明新首次公开。
- 全页从 `item1` 连续到 `item794`，解析 794 行及 794 个不重复的 arXiv ID：**458 New（#1–458）、47 Cross（#459–505）、289 Replacement（#506–794）**。三个分区均显示完整计数，不另翻 `show=1000`。单次官方 Advanced Search（abstract=`model serving`、CS 含交叉、提交日期 08-13 至 08-14，首面 50）返回 HTTP 400，仅记检索受限；即使可达也不替代公告日期。本窗主题主要用同一真实原页筛分。

## 专业分层与实读范围

- 将官网题名与 Subjects 结构化提取；主题词只是路由，在 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 中按服务/并行/kernel/KV/量化、模型/Attention/MoE/预后训练/强化、扩散/多模态/VLA/World Model、Agent/RAG/记忆/工具/评测四组映射，多组命中合并。得 New 178、Cross 7、Replacement 99 个题名线索；不把 284 个路由命中当摘要实读或待逐条关闭队列。按原号补看路线内的邻近有信号标题；替换栏只比较具名版本。
- 首批实际读取题摘：New #15/#32/#67/#72/#88/#101/#109/#133/#154/#175/#199/#209/#211/#223/#224/#231/#278/#284/#295/#390/#397/#404/#424/#427/#430/#437/#447；Cross #464/#465/#472/#496；Replacement #563/#613/#642/#672/#748。New/Cross/Replacement 的实际数量分别为 27/4/5，共 **36** 条，未读整栏。明显操作性风险标题不进题摘队列；#295 仅看评价和训练信号是否可分离，不读目标漏洞、执行过程和复现。#496 只判断领域边界，不跟生物流程或实现。
- 下批已读正信号：#175 的训练侧目标区域重建，不是独立上线视线传感；#101 前向数据价值代理、#209 新增跨簇关系与下层向上取证、#223 回采偏航数据、#397 Pass@k 进入训练目标、#430 回合奖励与采样，分别待定点身份/对照和准入，不计入本批。#613 [BitDecoding v1](https://arxiv.org/html/2503.18773v1)已有多 warp 协同 softmax（Algorithm 3）；[v2](https://arxiv.org/html/2503.18773v2) Table III 新给 4 warp 的同档对照：未协同 0.610 ms 但判无效，协同 0.613 ms 且判有效，1 warp 未协同有效是另一臂。只提这份正确性/局部开销反证供后批准入，不冒充新 kernel 首发。

## 八项拟入选

| 当窗材料 | 拟采用贡献与 owner | 准入后所需最小反侧 |
| --- | --- | --- |
| New #67 [Constrained Decoding of Diffusion LLMs v1](https://arxiv.org/abs/2508.10111v1) | 左到右前缀合法性不能直接处理多个未知区域；将当前不完整输出能否扩展到 CFG 语言改写为非空交集，使乱序填空可保语法约束。拟 `MODEL-SAMPLING` Ch20；作者[项目页](https://constrained-diffusion.ai/)同核，后续会议不替本档。 | 区分一次局部可扩展、实际完成输出、解析器和 token 切分、成本与语义/程序正确性；不认“首个”的版权或优先权声明为证据。 |
| New #72 [Nested-ReFT v1](https://arxiv.org/abs/2508.10123v1) | RL rollout 不一定由完整策略同权重执行：按 batch 跳层构造行为模型；因分布已变，训练须单列偏移校正、方差和质量。拟 `TRAIN-RLHF` Ch31，非推理端等分布 speculative。 | 只取 v1，区分有条件无偏推导、实际校正/截断、有效样本率、rollout tokens/s 与整轮训练，不把后版当本日。 |
| New #133 [FMwork v1](https://arxiv.org/abs/2508.10251v1) | 将省略 benchmark 配置的扫测开销与相对已测密网格的偏差分账；选点或截短输出能以少量代表性换采证成本，但不是模型速度变快。拟 `PLATFORM-EVALUATION-SYSTEM` Ch66；Ch42 保指标语义。 | 回读参照网格/精度定义、缩短输出的适用区间、模型/硬件及误差最差区域，不能把作者局部 `24x` 当服务收益或普遍测量标准。 |
| New #211 [XQuant v1](https://arxiv.org/abs/2508.10395v1) | 改变持久状态的对象：量化保存层输入 `X`，用投影重物化 K/V；跨层变体进一步利用层输入相关性。不是把已经存好的 K/V 再压一遍。拟 `INFER-KV-CACHE` Ch45；Ch54 只跟真实容量费用。 | 含 MHA/GQA 情形、投影/旋转/激活暂存、残差基态与适用范围；区分缓存字节、总显存、吞吐/时延与 PPL，核真实台架与估算。 |
| New #404 [Video-BLADE v1](https://arxiv.org/abs/2508.10774v1) | 将在线块稀疏 mask 写入步蒸馏学生的训练，而非少步蒸馏后外挂稀疏；目标是控制联合改变时的轨迹和质量损失。拟 `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24。作者[官方仓](https://github.com/xiaolong-li1/VIDEO-BLADE)只作同核。 | 固定 v1，配平步数、稀疏率、分辨率/帧数、算子和硬件，拆开 data-free 不等无需 teacher、额外训练及 50 步对照与同等少步的比较。 |
| Replacement #672 [GLM-4.1V/4.5V v4](https://arxiv.org/html/2507.01006v4) | **重要评测修订，不是新发版。** 对读 [v3](https://arxiv.org/html/2507.01006v3) 与 v4：同表分值仍有复用，v4 记录视频使用 SGLang 与输入预算从 30,000 到 48,000，扩了任务清单/表中第三方口径标记及附 B。拟 `PLATFORM-EVALUATION-SYSTEM` Ch66。官方[模型页](https://huggingface.co/zai-org/GLM-4.5V)已记模型 08-11。 | 查两版实际任务/表列的配置边界，不能断言所有旧分都重跑、变化归于 backend 或新模型；仅取非操作性评测对照，不采 GUI 指令构造。 |
| SRC-ANTHROPIC [Opus 4/4.1 会话终止试验](https://www.anthropic.com/research/end-subset-conversations) | 08-15 官方日期。与单回合拒绝不同，可以在消费者聊天端提交当前会话终止；其它会话仍可用，并可从旧消息分支。只看终止作用域、恢复路径、用户许可/例外，拟 `AGENT-WORKFLOW` Ch81，非安全机制复现。 | 产品试验，不叫 API 或训练发布；不验证危险情景、触发策略和案例，不从无分母的描述推安全有效性，也不采模型福利因果。 |
| SRC-BAIDU-ERNIE [#1142 checkpoint converter](https://github.com/PaddlePaddle/ERNIE/pull/1142) | 官方 PR `merged_at=2025-08-15T06:56:03Z`；固定 [`e0cc64c`](https://github.com/PaddlePaddle/ERNIE/commit/e0cc64c07126e7deb85b5d51bc42cc4eea98dafd) 确加 sharding + expert-parallel checkpoint 到 unified 文件的离线转换工具，产物有目标 MP degree 参数，不只 README/RFC。拟 `TRAIN-CHECKPOINT` Ch35。 | 区分权重重组与优化器状态续训、源并行规格与目标分片、本地/多节点支持；同窗 #1141 是另一 converter 适配，不能混作同一个新增机制。 |

## 代表排除与隔离

- New #109 [FFTMatvec](https://arxiv.org/abs/2508.10202v1) 有实测硬件移植和精度权衡，工作对象仍为特定科学 HPC FFT–Toeplitz 算子，未建立当前大模型计算机制差额；非因「GPU」命中就纳。New #424 [Memory-Augmented Transformers 综述](https://arxiv.org/abs/2508.10824v1)提供分类和类比，题摘未给独立对照或改变设计条件的新证据。New #447 [Diffusion LM 综述](https://arxiv.org/abs/2508.10875v1)同样不等于提出新的 CFG 接口。
- Cross #464 的人脑与模型特征相似性只支持该任务相关性，没有显示可复验的共用计算机制；不拿会期当公开时刻。Cross #496 是领域药研工作，既不纳科学应用也不取双用流程。New #35/#127/#208 标题已明确以攻击或规避为主要贡献，不进入对应正文、运行、样例或构造；不从标题说论文不存在防御价值。
- Replacement #642 [FreeKV v1](https://arxiv.org/html/2505.13109v1)→[v2](https://arxiv.org/html/2505.13109v2)实取 HTML；145 个标题/正文段/图注/表行比较只发现引言 `SoTA` → `SOTA`；不重复收该版正文，不由此断定图件与其它制品未变。#748 [OpenCUA v1](https://arxiv.org/html/2508.09123v1)→[v2](https://arxiv.org/html/2508.09123v2)不能只信「typos」标签：Table 9 公司行 3,000→5,000、合计 22,095→24,095，时间栏不变；只保数据人口纠正，定点核差额是否影响原数据比例或下游结论后再决定是否按重要修订收录，不宣称全版无差额。#613/#672 不是同类排除。
- [OpenAI 08-15 GPT-5 更新](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)说默认风格调整，并提复用内部评测；未披露新训练/路由机制或可独立验证的分母，不纳机制。本条不替 Research 源清零。ERNIE [FastDeploy 2.0 的 08-14 原帖](https://ernie.baidu.com/blog/zh/posts/fastdeploy2.0/)是窗前具名正控，不替日期明确的 #1142 patch。按需项目页只因具名论文身份触发；没有另开全会议榜或周频源。
