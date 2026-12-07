# 2025-02-19 Daily：来源定位与筛选原记录

- 目标窗：北京时间 `2025-02-18`，不是报告日 `02-19`；执行 2026-12-02 15:15–15:30（UTC+08:00）。不读取相邻日报或周报候选，不扫描 Weekly 组，不用 Catchup。
- 官方 arXiv 公告原件：[arxiv.org/list/cs/new 的官方原 HTML，Wayback 时间戳 20250219001940 UTC](https://web.archive.org/web/20250219001940id_/https://arxiv.org/list/cs/new)。原文顶部 `Tuesday, 18 February 2025`，`966 New / 72 Cross / 726 Replacements`，抓取原件 5,213,222 bytes，SHA-256 `8a26d6412dcc25b825cfaeecbd996f3c97a096af06426082eaebcb5aeecb4094`。快照时间、展示的公告日期与提交日期分别保存；以公告批次判落窗，不把 capture time 当首公开时刻。
- 在当批 `dt/dd` 的 subjects、标题与摘要字段定位 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`（分类并集，论文 ID 去重），读到原列表 Replacements 尾部。主题路由见下；宽正则只得到线索，不以其命中数作漏斗分母，不把整个原榜变成逐项关闭清单。先过题义，再读可能相关项的完整题摘；用系统分类和候选同义表达定点回补，重要修订只在有馆藏关联或原结论变化信号时打开。

| 切片 | 实际匹配用语与定点补检 | 停止点 |
| --- | --- | --- |
| 模型能力／训练／理论 | `language model`、`LLM`、`foundation model`、`Transformer`、`pre-training`、`post-training`、`MoE`、`low rank`、`FP4`、`clipping`、`process/outcome supervision`、`reasoning`、`test-time`；题义补看 CoLA/AdaGC、verification/trace cloning 和同批案。 | 条目号见下；不全查通用 ML、领域分类、科学用途。 |
| 推理／系统／硬件 | `KV cache`、`speculative`、`decoder/decoding`、`parallelism`、`prefill`、`offload`、`GPU/kernel`、`compiler/runtime`、`bandwidth`、`data parallel`；单看 DC/AR/PL/OS/PF 的系统标题、近义短语和相关 Replacement 后回论文。 | #29、#87、#155、#350、#371、#390、#565、#637 等；没有把普通硬件/编译器优化或全表替换批当新增。 |
| 多模态／世界模型 | `vision-language`、`multimodal`、`world model`、`VLA`、`diffusion`、`foundation model`、`token pruning/compression`；补查基础表示、共享 transition 和多模态消费边界。 | #71、#624/627、#649 与同类标题；科学使用不进入候选。 |
| RAG／Agent／评估 | `RAG`、`retrieval-augmented`、`agent/agentic`、`tool`、`multi-agent`、`judge/evaluation`、`feedback`、`benchmark`、`robustness`；补查真实任务发布、历史 repo、近邻窗口及有限防御信号。 | 重点 #72、#108、#185、#418、#586、#940；只记录防御性证据，不运行、复现、重述进攻材料。 |

## 可回查的入选定位

下列均是同批 New 公告，`#` 为原列表 item；正文以 exact-v1 的证据位置和 Books 处置为准。一次公告与一篇首稿或一组紧耦合路线只记对应家族一次。

| 原榜 item / exact v1 | 当窗保留理由 |
| --- | --- |
| #29 `2502.10424` | 草拟和验证的历史 KV 分层同底座。 |
| #71 `2502.10486` / #72 `2502.10487` | 各为独立家族；分别核视觉融合后的防御回归，及模拟诊断代理的适用范围。 |
| #87 `2502.10517` | 原论文新增具名阈值/错误分类，不重新发明早期开放套件。 |
| #108 `2502.10563` / #117 `2502.10581` | 两家族；辅助评分估计 human win-rate；可实现的加法回报及覆盖下的监督统计关系。 |
| #155 `2502.10659` | DDR 预算受限时 bare-metal 与总线布局；DATE 决议不等公开正文。 |
| #309 `2502.10940` / #350 `2502.11018` / #362 `2502.11034` | 三家族；带非线性低秩参数化、树草拟监督支持对齐、相对历史局部梯度 clip。 |
| #371 `2502.11058` / #390 `2502.11089` | 两家族；按层错位同步、压缩/选择/滑窗联合训练与连续块粒度。 |
| #418 `2502.11127` / #565 `2502.11417` / #586 `2502.11444` / #597 `2502.11458` | 四家族；按轮防御隔离、设备间流接管、层内 KV 页检索、模拟阶段化低精度前反向。 |
| #624 `2502.11494` + #627 `2502.11501` | 同作者核心和剪枝问题，早期 DART 产品路径与配套对照做一组；不相加命中/指标。窄主题身份核查确认暂停相关字样只在文献表；未查暂停材料，不作为证据。 |
| #637 `2502.11517` / #649 `2502.11537` | 两家族；基于语义标记的异步解码解释器与模态独立 token 化的共享环境转移。 |
| #940 `2502.12115` / #942 `2502.12118` | 两家族；SWE-Lancer 与 OpenAI 02-18 原公告归并，另一论文比较有条件的 verifier/cloner 统计差异。 |

NSA 再核：[v1 标题与历史](https://arxiv.org/abs/2502.11089v1)，`[v1] Sun, 16 Feb 2025 11:53:44 UTC` 为提交，不是公开；[DataCite 精确 DOI 原响应](https://api.datacite.org/dois/10.48550/arXiv.2502.11089) `client=arxiv.content`、`state=findable`、`registered=2025-02-18T04:32:41.000Z` 与原榜一致；后续 v2 不占当窗候选。对应版本只用 v1 的训练和执行命题。

KernelBench 分事件证据：[12 月项目 README 快照](https://github.com/ScalingIntelligence/KernelBench/blob/91bfc2cd4598d5824aa89e29e64969eb69432caa/README.md) 已说明编译、随机输入正确性、eager 与 compile 的评估接口，不能称 02-18 套件初发。作者[事后说明](https://crfm.stanford.edu/2025/05/28/fast-kernels.html)亦将套件发于 2024 年 12 月。与 2025 年 02-18 公开榜的论文 v1（§3.3–4.4）及[同期作者文](https://scalingintelligence.stanford.edu/blogs/kernelbench/)比对，早期原件并非该首篇正文及其硬件/失效实证。02-18 美国东部 12:00 的 [README 增链改动](https://github.com/ScalingIntelligence/KernelBench/commit/1303b499ef979954e08c74344aa7ebb842e2e774)换算为北京时间 02-19，不能替代 arXiv 原榜日，也不重复计作当窗发布。

## 分层排除与保留

下列是检索到需要语义判断的代表样本，不是宽榜全量清点：

| 整理层 | 可复核线索 | 处置理由 |
| --- | --- | --- |
| 范围 | #13 `2502.10406` 买卖场景；#80 `2502.10498` 自动驾驶 world-model 综述；#179 `2502.10703` 医学识别综述 | 领域流程/综述本身未新增模型闭环或可迁移系统设计命题；不将领域指标迁回主线。 |
| 贡献/对照 | #25 `2502.10420`、#30 `2502.10428`、#314 `2502.10954` | position paper 整理状态风险但无新控制契约；D-CoT 模拟与实际模型的非匹配比较不能支持计算预算选择；视觉递归任务的停止规则不能冒通用 LLM 推理深度证据。 |
| 边界与安全信号 | #38 `2502.10438`、#229 `2502.10794`、#369 `2502.11054`、#531 `2502.11358` 等 | 材料核心需要攻击性步骤/复现才可继续，不查实现、不报告方法或采用；已把独立可分的防御证据限定在 #71/#72/#418。 |
| 事件身份 | `2408.10013`、`2410.18038`、`2502.05171` | 属当批 Replacement，不是当日首篇。宽榜标题/摘要无足以新开真实纠错或知识相关实质变化的明确事件说明；未将其纳入首次公开候选。 |
| 原件缺口 | #185 `2502.10709` | arXiv 批次可确认，独立 ICLR 原件具有早期文字线索，但首带公开权限的同核心版本日未闭；按本日报 §5 隔离。 |
| 用户暂停 | 整源及不可隔离关联物、独立指定的单一家族 | 不纳入深审、正文/镜像恢复、候选或书稿；仅等用户解除。 |

## 官方日源的日期定位

Moonshot MoBA：外部用户 [#1](https://github.com/MoonshotAI/MoBA/issues/1) 的官方 API `created_at=2025-02-18T13:19:49Z`，报告文字和行号与[初始代码第 37 行](https://github.com/MoonshotAI/MoBA/blob/28458cc7909e1f15f4a66e7112b9123a63002e7d/moba/moba_efficient.py#L37)相符；初始 [README](https://github.com/MoonshotAI/MoBA/blob/28458cc7909e1f15f4a66e7112b9123a63002e7d/README.md) 与 15 页 [PDF](https://github.com/MoonshotAI/MoBA/blob/28458cc7909e1f15f4a66e7112b9123a63002e7d/MoBA_Tech_Report.pdf) 同树。报告与 02-20 arXiv v1 字节不同，但 §2.2 Eq. (2)–(6)、Alg. 1、§3.1–3.2 Fig. 3–4 的方法和关键对照同核心。使用当日外部访问与同树文档联合核实，北京时间 02-18 公开，不以提交或 02-19 博文日期代替。

域内搜索分别限定 `2025-02-17` 到 `2025-02-19` 近邻与清单主题（如 `after:2025-02-17 before:2025-02-20 model/training/inference/agent/technical report`，中文产品词与英语型号/机制词），只用其定位官方原件；不依赖搜索的发布日期单独签字。当前站原始入口、补齐结果及外部缺口见日报 §2。

Seed 官网动态接口：使用请求头 `x-tt-locale: US`，`publish_year=2025&count=20&order_desc=true`。论文 `article_type=1&page_token=60` 响应 15 条，尾部 `ID219` 的 `PublishDate=1740412800000`（北京时间 02-25）；`page_token=80` 响应 13 条，首部 `ID202=1739721600000`（02-17），`has_more=false`；Blog `article_type=2&page_token=20` 响应 18 条，`ID2455`（02-25）与 `ID2439=1739289600000`（02-12）相邻越过本窗。目录条目日期不是独立同核心正文的首公开；已跨窗停止，不拓展全公司来源。

除实际触发的 OpenReview（指定独立条目日期）、Stanford CRFM（KernelBench 早期发布）和名义 DATE 2025 比对外，未打开该项目的 Weekly 组或扫描按需组的整个站。USENIX FAST 官方会期 02-25–27 的近邻结果只用来判定不触发，未扫议程条目。
