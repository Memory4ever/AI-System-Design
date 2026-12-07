# Daily Research — 2025-08-21

**规范：** V3
**窗口：** 2025-08-20 ～ 2025-08-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T20:15:46+08:00

## 1. 结论

当期原榜为 426 New、55 Cross、280 Replacement，761 个 ID。已写十二项 arXiv v1、两个机构发布和一个重要修订，共 15 项。本窗从新模型和分层存储延伸到离线代码评测、视觉预算与工作流回退，按各自执行与评价人口记证据，不把校验器通过当独立验收。已通过独立日级复核：15 条仅报告，无 Books 写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方更新记录](https://developers.openai.com/api/docs/changelog#august-2025) 08-20 Conversations 为本窗；Research Index 定点无档、Research 概览最近档为 08-18 | 受阻 | API 发布已落 §3/4；不以更新记录替 Research。本窗索引实档或确切技术原件可重开 |
| SRC-ANTHROPIC | [本窗 Research 回放](https://web.archive.org/web/20250820030918id_/https://www.anthropic.com/research)为 08-20 11:09:18 BJT，实取 288,878 字节；快照中最新 `publishedOn` 为 08-15T16:52:42.888Z（08-16 BJT） | 已检查 | 只签实取页面与时段，不以档案捕获作发布时间，不证窗末或分栏目全流 |
| SRC-GOOGLE-AI | [Google Research 月 Blog](https://research.google/blog/2025/08/)实际有 08-20 DP 分区选择；[PMLR 原件](https://proceedings.mlr.press/v267/chen25m.html)早已给同核心。[DeepMind 选录](https://deepmind.google/research/publications/page/2/)可见 09-04 与 08-08 相邻项 | 受阻 | 代码仓元信息 06-18 创建和最后 push，08-20 Blog 未见本窗新实现版本，不重收；选录和 Blog 不代 Google Research 学术日流。以本窗学术切片或具名不同原件重开 |
| SRC-META-AI | [官方全局索引第 7 页](https://ai.meta.com/global_search/?page=7)的具名 Publications 08-22 Deep Think、08-14 DINOv3 夹窗；[专用 Publications](https://ai.meta.com/research/publications/)当前只回不可用 | 受阻 | 只签这页可见结果；要恢复专门日流须实际历史页或具名作者原件 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/)所见 Qwen-Image-Edit 卡 08-19，编辑制品更早，未见本日独立官方发布 | 已检查 | 仅覆盖官博切片和这个具名家族，不从第三方排行榜收录推定另一回发布 |
| SRC-DEEPSEEK | [Base 的非作者讨论原记录](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.1-Base/discussions/1)已见 08-19 22:49 BJT，[V3.1 API 公告](https://api-docs.deepseek.com/news/news250821/)则是 08-21 | 受阻 | 两件均窗外，不认定权重齐备时间；正式 API 段已查，缺当日 Research 原页或可定日的不同发布点 |
| SRC-MOONSHOT | [Kimi 官方 Blog](https://platform.kimi.com/blog)可见 K2 08-22 提速与 08-01 高速版相邻，另实见 [平台更新日志](https://platform.kimi.com/blog/posts/changelog)的 09-05／08-01 | 已检查 | 限官博和更新可见发布段，邻日不填入此窗 |
| SRC-TENCENT-HUNYUAN | 用户停查，未请求对应源或替代入口 | 受阻 | 仅用户解除后定点重开 |
| SRC-ZAI | [Z.ai Research](https://www.zhipuai.cn/en/research)可读的是后期目录；正式 GLM-4.5 和 GLM-4.6 官方公告分别落 07-28／09-30，非本窗，含 08-20 的公司大事记条目是 2022 年 GLM-130B | 受阻 | 缺 2025 当日正式研究列表或具名材料，不能用发版邻接替研究流 |
| SRC-BYTEDANCE-SEED | 官网 [2025 论文首面](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0)和[年度 Blog 首面](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0)均实取 18 条并跨窗；08-21 Blog 与 08-20 作者固定公告分别定日 | 已检查 | 同一家族；只认作者 08-20 公告，不认当天全部权重已齐，后日 Blog 不回填 |
| SRC-BAIDU-ERNIE | [官方可见目录](https://ernie.baidu.com/research/)列 09-12 ERNIE 4.5 Inference Speed Boost 和 08-14 FastDeploy 2.0 相邻 | 已检查 | 不外推未列 Git 历史或其他发布渠道 |
| SRC-XIAOMI-MIMO | [官方 Paper](https://mimo.xiaomi.com/)的 MiMo-Audio 09-19 与 MiMo-VL 06-04 夹窗 | 已检查 | 仅所列报告及日期，不从首页反推所有当时制品 |
| SRC-MINIMAX | [英文 News 第 6 页接口](https://www.minimax.io/api/news?page=6&locale=en)实取 6 条，可见 UTC 08-21 16:00 与 08-10 16:00，分别是北京时间 08-22／08-11，夹窗 | 受阻 | 限英文新闻；没有实际当日独立 Research、中文和 Agent Tech 原件，不能记为零命中 |
| SRC-ARXIV | [官方原榜及首批](../_sources/daily-20250821/CALIBRATION.md)，[七项独立准入](../_sources/daily-20250821/INDEPENDENT_ENTRY_20261123.md) 与[后批分层/版本](../_sources/daily-20250821/TAIL_REVIEW_AVICENNA.md) | 已检查 | 只证所示主题和各栏代表，含 #576 修订、#687 撤回、#719 链接变化；非逐篇审阅、全版本或完整召回 |

## 3. 候选与判断

以下十五项已完成作者必要阅读，不以来源归档捕获时间替代发布日。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Dynamic KV Placement v1](https://arxiv.org/html/2508.13231v1) | 2025-08-20 | 容量约束下把未来访问与迁移开销一起放进异构 KV placement；2+2+2=6 | 标准完成 | 仅报告：离线、可前视的近似搜索比较不能落为生产调度或严格可达上界 |
| [X-MoE v1](https://arxiv.org/html/2508.13337v1#S4) | 2025-08-20 | 同目的节点去重发送、节点内展开与不补齐、分片激活分开；2+2+2=6 | 标准完成 | 仅报告：组合实例不独立定出跨平台拓扑、精度或规模选择；限定 Ch36 已有调度约束 |
| [GPU-aware Allreduce v1](https://arxiv.org/html/2508.13397v1) | 2025-08-20 | 同 GPU 多进程处理分段消息，区分并发 stream 与换语义；2+2+2=6 | 标准完成 | 仅报告：受测 NUMA/消息尺寸/collective 分界不是推荐固定进程数 |
| [VGQ v1](https://arxiv.org/html/2508.13515v1) | 2025-08-20 | 显式结构与 VQ 外观同用而分测，改变每 token 内几何表示密度；2+2+2=6 | 标准完成 | 仅报告：同 token 数不等同物理位宽、画质或下游语义预算 |
| [MSRL v1](https://arxiv.org/html/2508.13587v1#S4.SS4) | 2025-08-20 | 规则指标和渲染后的视觉指标在良性图表上可有相反反侧；2+1+2=5 | 标准完成 | 仅报告：所测 SFT/RL 比较不定普适饱和线或可执行代码可靠性 |
| [DARS v1](https://arxiv.org/html/2508.13755v1#S4) | 2025-08-20 | 定向加深一题的 rollout 与增加每次更新题数分别改变观察人口；2+2+2=6 | 标准完成 | 仅报告：选 checkpoint、训练 FLOPs 及超参未锁成单因素，不另定义联合预算 |
| [LongMab-PO v1](https://arxiv.org/html/2508.13993v1#S5) | 2025-08-20 | 用不同证据片段产生偏好候选，而非改变 DPO 目标或部署检索；2+1+2=5 | 标准完成 | 仅报告：片段质量、配对人口与完整输入成本不是同一个差额 |
| [OpenAI Conversations API 发布](https://developers.openai.com/api/docs/changelog#august-2025) | 2025-08-20 | 长会话状态由单独对象承载，而不是把单轮生成资源当会话资源；2+2+1=5 | 标准完成 | 仅报告：发布只证接口边界，不证状态后端、KV 复用或推理成本 |
| [Seed-OSS 开放模型公告](https://github.com/ByteDance-Seed/seed-oss/blob/79f8ca3ce8976861ac3735916b312bee5ec77e7a/README.md#news) | 2025-08-20 | 同一发布分别披露含／不含合成指令数据的 Base 及另一个 Instruct 制品；2+1+2=5 | 标准完成 | 仅报告：作者模型卡给出制品差异和题组反侧，未配平训练数据及成本 |
| [EvoVerilog v1](https://arxiv.org/html/2508.13156v1#S4.SS5) | 2025-08-20 | 从单次尝试改为带资源目标的群体搜索，单个样本与多样本命中不同；2+1+2=5 | 标准完成 | 仅报告：离线 HDL 受测执行预算和规格覆盖不等芯片验证 |
| [Prune2Drive v1](https://arxiv.org/html/2508.13305v1#S4) | 2025-08-20 | 同 token 额度拆视角覆盖及各视角比例，分别测 Prefill/Decode；2+2+2=6 | 标准完成 | 仅报告：公开离线 VQA 的计算与答题反侧，不是驾驶可用性或安全 |
| [The Hidden Cost of Readability v1](https://arxiv.org/html/2508.13666v1#S3) | 2025-08-20 | 用 FIM 同题分辨格式 token 付费与格式作为语法输入；2+1+2=5 | 标准完成 | 仅报告：离线 Pass@1，不抽象成删除空白的生产规则 |
| [CausalPlan v1](https://arxiv.org/html/2508.13721v1#S4.SS4) | 2025-08-20 | 分开重排计划、状态失配的备用动作以及合作对象差异；2+1+2=5 | 标准完成 | 仅报告：游戏及代理分数不证现实因果、真人人群或实机恢复 |
| [COCO v1](https://arxiv.org/html/2508.13815v1) | 2025-08-20 | 旁路监测和保上下文的回退是两笔运行成本；2+2+2=6 | 标准完成 | 仅报告：良性工作流台架未证无副作用、自动校验或生产回滚 |
| [Hawkeye v2](https://arxiv.org/html/2504.00424v2#S3.SS2) | 2025-08-20 | 同家族重要修订：长度惩罚的参照从正确答案改为原 CoT，并加评测反侧；不重复评分 | 深入完成 | 仅报告：精确稿变更不能证明哪版实现曾经运行或确认单因素成本下降 |

## 4. 证据与知识整合

### [Dynamic KV Placement v1](https://arxiv.org/html/2508.13231v1)

New #45。§III 把容量内的快慢层放置、缓存移动与读请求竞争放入同一阶段耗时；预知访问是候选策略的信息优势，退火结果仍是求解近似，不是正确性可证明的最优上界。§IV 用 LLaMA-3.1-8B，NarrativeQA 约 30k 输入、生成 10k，采层访问交给内存模拟，模型权重约 16 GB、HBM KV 余量约 8 GB；不是同一实机 serving 测量。Fig. 3 以不搬移的静态 placement 归一，低稀疏时页级与 reactive 的迁移冲销收益；Fig. 4 另有合成漂移轨迹并改用无限 HBM 归一，不能拼成实测增益。现有 [Ch45 分层 recall](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从不可逆-eviction-到可恢复的分层-recall)保留热冷池、重取和漂移开销；只报前视近似对照。

### [X-MoE v1](https://arxiv.org/html/2508.13337v1#S4)

New #78。§4 的无 padding 格式只为实际 routing 到达的 token 分配计算；跨节点每目的节点避免部分重复传输，节点内仍需按专家展开。Sequence-sharded MoE blocks 另管激活驻留，并不替代路由负载平衡或强扩展。Fig. 10 在 Frontier 上以每个 MI250X 的一个 GCD 计一个 effective GPU。弱扩展用 10.1B、EP=8、16–256 GCD，同时扩大 batch 256→4096；强扩展另用 55.2B、batch 2048，X-MoE EP=64 对 Tutel EP=128，128 GCD 时后者不能跑，到 1024 GCD 两者表现接近且 All-to-All 占主导。545B 的最大可训练展示不是与 55.2B 同规模强扩展；不由 128 GCD 容量反侧推出同 EP 或同训练质量加速。[Ch36 dispatch contract](../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract)已保 routing、并行组、交换和还原分责；本项仅报受测组合与平台边界。

### [GPU-aware Allreduce v1](https://arxiv.org/html/2508.13397v1)

New #106。§§3–4 把同设备的大 buffer 分给多个进程而不改变目标规约所覆盖的逻辑 GPU 集合：MPI 的 lane-aware 路径区分节点内和跨节点流量；NCCL/RCCL 的对照让不同进程在各自 stream 处理各自片段。Delta 的 MPI 使用 OpenMPI 5.0.5/CUDA 12.4、同 NUMA，并有每节点四卡；Fig. 5 的标准单进程在最小消息优于 multi-lane，Fig. 8 的 16 进程收益则属大消息，不能混为同臂。Fig. 11 的 RCCL/NCCL 是另一组硬件、驱动和库版本及 `2^29` floats 大消息，增开进程并不单调改善。需要计启动、复制、同步、跨节点争用和最终训练步时，不按局部基准设置生产默认。仅报告，[Ch36 通信账](../../../../books/part-04-training-system/36-distributed-training.md#通信时间与全网字节效率需要不同账目)保对应用实际收益另验。

### [VGQ v1](https://arxiv.org/html/2508.13515v1)

New #169。方法的两路分别保 VQ 外观和经离散化的高斯结构，解码融合，不用单一向量相似代位置结构。Table 3 的小规模对照，每 token 1→4 个 Gaussian 时 rFID 13.11→8.38，但由 3→4 时 PSNR 20.61→20.59。另在 ImageNet 256×256、256 tokens/image 的作者台架（RTX 4090、30 epochs），原 VGQ rFID 1.00，四高斯变体 0.556；增加结构载荷不等实际 bits 相同。编码、光栅化、码本占用和模型体积同时计，重建不认证下游生成、系统时延或多模态语义。保 Ch23 表示与消费者分别验收，不指定结构密度默认值。

### [MSRL v1](https://arxiv.org/html/2508.13587v1#S4.SS4)

New #210。只核良性图表的结构字段、视觉相似度与评价。Qwen2.5-VL-7B-Instruct 的 ChartMimic Table 3 比较 SFT-only 与 RL-only，后者只用文本 reward。两者的执行率 93.17/93.83，但高层指标 77.61/62.29，执行率不能替整体效果。Table 4 中仅文本 vs 加视觉，低层 78.06→78.56、高层 82.69→82.44、执行率 97.00→96.33；联合不保证各项都增。语料、标注、生成后渲染和 judge 各付费，不把 SFT 曲线的受测平台推广为全域上限，不获取执行方式或复现。Ch31 的奖励角色和 Ch66 的结果验收不改。

### [DARS v1](https://arxiv.org/html/2508.13755v1#S4)

New #296。§3–4 把同题的补采上限和每批题数分开；基线 8 rollout/128 题，Depth-Naive 改至 32，Breadth-Naive 改至 3,072 题。用 Math-Verify、温度 1，报告从每题 128 样本估单答及 Pass@128，按最高 Pass@1 选 checkpoint。Table 1 的 Qwen2.5-Math-7B，DARS 对 Breadth-Naive 的 Avg@128 57.0 对 57.7，Pass@128 81.7 对 79.2；DARS-B 为 58.1／82.1。深广实验的学习率也不同，不能从组合胜出认定两个调节轴严格正交或预算等价。保补采、训练更新、完成验证和测试采样全费；Ch33 分开采样效率与单答/多答能力，不写通用阈值。

### [LongMab-PO v1](https://arxiv.org/html/2508.13993v1#S5)

New #397。§§4–5 在建偏好对前按反馈调整给生成器的片段，之后仍在 DPO 目标上消费这些对。Table 3 的 Qwen2.5-7B 同每题 30 响应，LongMab-PO 与随机片段的 Avg F1 为 42.26 对 40.97，但 MuSiQue F1 为 43.25 对 44.87；整上下文生成做 Direct-PO 的 Avg F1 为 39.47。Table 4 变片段数的若干任务并非单调，等响应数也不配平总输入 token、候选重合、评分和有效 pair 数。不能用生成样本的 embedding 多样性证事实或用训练期片段路由替运行时 RAG；本稿只报数据构造见证。

### [OpenAI Conversations API 发布](https://developers.openai.com/api/docs/changelog#august-2025)

官方历史日志当日新增与 Responses 搭配管理长期对话的接口。对比由应用在每次请求携带消息历史，单独的 conversation identity 让应用以会话对象为单位保存与继续交互；[现行状态指南](https://developers.openai.com/api/docs/guides/conversation-state#using-the-conversations-api)用于确认这个对象与生成请求的职责，不倒填 2025 年的全部 API 字段、对象保留和计费。关系仍是会话状态供生成消费，不等物理 KV 留存或任务执行日志。若采用服务端持有状态，迁移、对象权限、回收和故障恢复需要另外验收；不取次日 Connectors 为此事件的能力。仅报告这次接口分离，不把会话对象当 Agent 的可恢复执行状态。

### [Seed-OSS 开放模型公告](https://github.com/ByteDance-Seed/seed-oss/blob/79f8ca3ce8976861ac3735916b312bee5ec77e7a/README.md#news)

作者固定公告和模型卡标 08-20，是同一发布，区分 Base、Base-woSyn 和 Instruct，不夸成三个独立研究事件。作者 [Base-woSyn 模型卡的公开对照](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base-woSyn#evaluation-results)称合成指令数据是否混入预训练为关键差别；写入版／未写入版的 MMLU-Pro 为 65.1／60.4，GPQA-D 却为 31.7／35.2。模型卡未控制全套数据组成、总算量和多次跑种子，不能把这些数差全归因于合成数据。512K 是声明的长度配置，不意味着记忆提取或服务可用长度已验证；权重最早全部可下载的时刻也没有独立证明。既有 Ch27 的数据分布与 Ch22 的长窗边界不变。

### [EvoVerilog v1](https://arxiv.org/html/2508.13156v1#S4.SS5)

New #1。§§3–4.5 的两个组件分别决定变体怎样扩展以及候选如何在正确与资源指标之间被选中。Table 5 的 DeepSeek-V3/VerilogEval-Machine，完整版本和无进化组件的 pass@1 为 50.8/64.4，pass@10 却为 89.1/86.7；去提议树的 pass@10 为 83.3。论文以独立重复提示为另一条基线；固定 k 统计不等匹配 verifier 调用、编译与 LLM 生成 token。只保无风险台架的验证与多候选代价，不取案例或代码，不把候选集无支配点当全局硬件最优。

### [Prune2Drive v1](https://arxiv.org/html/2508.13305v1#S4)

New #69。§4 对只有约 10% 视觉 token 的同底座各臂，改变跨视角选覆盖和各视角比例，不把所有视觉 token 当可交换。Table 3 单 A100-80GB，DriveMM 保 438 token 时，相对完整臂 Prefill/Decode CUDA 时间为 6.40×/1.09× 加速、均分 59.1→57.4；DriveLMM-o1 保 153 token 时分别 2.64×/1.04×、74.2→68.3。Table 4 在同预算下 min-distance 与 cos 的整体分 63.0/68.3，另有视角比例调参费。两模型和评价量尺不合并，不将 GPU 片段时延当端到端、交互或行车安全。仅采用离线观察保留与资源反侧，不取动作设计。

### [The Hidden Cost of Readability v1](https://arxiv.org/html/2508.13666v1#S3)

New #255。§2–3 用 McEval 的相同 fill-in-the-middle 题，先检查格式处理保留语法的资格，再用单候选测试通过率与 tokenizer 计数分别评价。Table 1 的 DeepSeek-V3/C++ 格式化对未格式化 76.1→76.8，输入减 30.8%；Phi-3.5 同语言 16.9→12.7，输入同样减少。Python 的缩进不能等同可随意删除的空白，作者 Python 处理的缩减值另列。Pass@1 非全语义等价，输入数和 wall-clock/输出修复也非同账；语言、模型、恢复的可测性更换后须重新对照。不记录代码实例或运行路径。

### [CausalPlan v1](https://arxiv.org/html/2508.13721v1#S4.SS4)

New #278。§3–4 用学习的轨迹约束重排提议，另测失配时有无备用动作；只看 Overcooked 仿真。Table 2 同 CR 布局和 Llama-8B，两个 prompt 的均分 121.3，不带备用动作 141.3，完整 150.7；PBT 合作对象反由 146.7→133.3。Fig. 4 的 human proxy 是 5 个行为克隆队友各 400 steps，不是实际人类试验；附录还更换训练轨迹来源，不能把总结果当已隔离而可迁移的因果。补计划采样、验证和回退成本，也不把这个环境的备用动作换成生产权限或回滚承诺。

### [COCO v1](https://arxiv.org/html/2508.13815v1)

New #325。方法把异步监测与失败节点携历史上下文回退分开，同时人工选定监测位置。Table 2 的良性 GSM-Hard，Qwen3-8B 主模型的 AFlow/同模型监测为 .6399→.6875，平均时间 15.6→22.7s；15.0s 的臂换用了 Llama-3.1-8B 监测者，不是相同监测者的无成本异步。只据良性推理集的质量与均时评述；没有对接外部状态提交、全局回滚副作用及错误审批，不取实际工具操作。已有 Ch81 的运行与验证分责不改。

### [Hawkeye v2](https://arxiv.org/html/2504.00424v2#S3.SS2)

Replacement #576。对照 [v1 §3.2 原式与 Algorithm 1](https://arxiv.org/html/2504.00424v1#S3.SS2)，旧版以标答 token 长度作压缩参照，新版算法及目标式改用原始 CoT 长度，仍由冻结的应答模型输出与标答做逐样本 exact match，再扣长度罚项。两版文档改变了可实现的训练义务，但未证明实际历史代码采用哪个式子。v2 Table 2 的 MATH500 用 DeepSeek-R1-Distill-Qwen-7B，Hawkeye 同设置的准确率 80.1%→75.5%，CoT 长度 1463.0→474.9；对照 CoT-Valve/O1-Pruner 在别的模型或任务，不能归为同底座 head-to-head。Table 1 的完整和仅 CoT 路径另用 SGLang 的请求时延口径，不将压缩比或仅 CoT 时间等同服务收益；并发、切换和输出质量均须验。只记文档的真实变更与测量限制，不重写旧报告或 Books。

## 5. 缺口与下一步

- **本窗可执行项已闭合。** 累计 15 项所需证据、Books 判定、分源范围与具名排除均已独立复核。
- **先不入选：** [MM-BrowseComp 与 Chain-of-Agents 的公示线索](../_sources/daily-20250821/INDEPENDENT_ENTRY_20261123.md#四个排除或待证)不能从当前作者页倒推出早期正文可得。分别等待精确的旧正文公开日界或当日独立制品/技术差额证据，不改已有候选日期。混元不请求。
- **MMAU-Pro** 位于当天 Cross #479；[作者后期固定 README](https://github.com/Sakshi113/MMAU/blob/8e0ed4cd58363e546dda52cc21f9a733e684bae3/README.md)日期标 08-19，但 [arXiv v1](https://arxiv.org/abs/2508.13992v1)提交 16:33:49 UTC 已是北京时间 08-20，且不是首公开时间。当前两条不能替能确定日界的早期正文；仅在取得当时项目页、带时区的公开制品或可辨实质差额时重开，不把检索日期移入候选。
- **本窗终态保留项：** OpenAI、DeepSeek 的历史 Research 日期片，Google 学术和 Meta FAIR 专用目录，Z.ai Research 与 MiniMax 中英技术/Agent 子流，只有当窗原目录或可定日的具名技术原件可重开；可读子流见 §2。具名日期项按上述证据缺口定点；混元只待用户明确解除。以上保留不用于正面证据、不进入 Books、不支持无遗漏断言。

## 6. 复核

复核者：Avicenna（非作者，首批准入、15 项正文及 Books、分源范围和关键排除）。
结论：通过

[首批非作者回执](../_sources/daily-20250821/INDEPENDENT_ENTRY_20261123.md)、[实际证据及 DAY 差分](../_sources/daily-20250821/REVIEW_AVICENNA.md)和[后批分层证据](../_sources/daily-20250821/TAIL_REVIEW_AVICENNA.md)证明上述范围，不作宽榜全审。
