# Weekly Research — 2026-W16

**规范：** V3
**窗口：** 2026-04-12 ～ 2026-04-18
**窗口说明：** 按 2026-11-22 缺周及仅补遗漏授权，新增按北京时间七个自然日检查。[冻结原档](./_sources/REUSE.md#旧-iso-周报原件)为 2026-04-13～04-19，保留其候选、日期、评分和有效证据，不重计或迁移。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T17:17:04+08:00

## 1. 结论

数据批次离开调度队列并不等于内存已经释放。Ray Data 的发布版将下游迭代器预取仍持有的对象存储字节归回唯一末端算子，避免将活跃数据误作空闲。这个边界已写入 Ch27，并由非写入者对照发行源码回读。它不改变数据顺序，也不能保证不发生 spill 或 OOM。

本轮六个差额家族，3 项深入、3 项标准，全部有证据与 Books 处置；1 项整合，3 项已有覆盖，2 项仅报告。其余差额分别涉及训练归一化职责、通信恢复的版本条件、连续流的训练目标、带隐藏正确性门的整段推理优化评估，以及记忆检索的分粒度读取。FlashInfer 发行宣告中的两个具名 FMHA 修正已在 W14 post2 交付，不重评。旧档的 42 个评分行和 3 个具名低分排除留在精确 Git 原件中，不计为 V3 新项。[七份已验 Daily](./_sources/REUSE.md#七个日窗)按原证与处置复用，不相加为新的候选总数。不声称实机复现或完整历史目录。

## 2. 来源覆盖

[日窗和原始停点](./_sources/REUSE.md#七个日窗)、[周频入口、原始日期和排除依据](./_sources/WEEKLY_SCAN.md)为以下范围的复查入口。`已检查` 只指实际可见的入口切片；不能用某一个入口替代另一入口的历史缺口。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七份 Daily 的 RSS、具名原文及 Research 停点 | 受阻 | 目标日历史 Research 列表 Load-more，不由 RSS 替代 |
| SRC-ANTHROPIC | 复用 Research 和原报具名文章及适用范围 | 已检查 | 限已记录原件范围 |
| SRC-GOOGLE-AI | 复用 Blog、DeepMind 公开段和 Robotics-ER 具名事件 | 受阻 | Publications 的按日期历史切片 |
| SRC-META-AI | 复用 Blog、Research 实际返回及具名原件 | 受阻 | 缺历史 Research／Publications 的有界切片 |
| SRC-QWEN | 复用官方可见 40 项目录与具名原文；04-18 预览按已验关闭 | 已检查 | 不把现行可见条数当历史全集 |
| SRC-DEEPSEEK | 复用日级可见官网与报告停点 | 已检查 | 非所有历史发布记录 |
| SRC-MOONSHOT | 复用正式 release 与 Kimi Blog 实际止点 | 受阻 | 缺目标日 Blog／旧版本的可复查分页 |
| SRC-TENCENT-HUNYUAN | 只复用原停点；本轮不查 | 受阻 | 明确停止，不重试、替代或委派 |
| SRC-ZAI | 复用 Research／发布说明有限日段 | 已检查 | 日期归属按具名原证 |
| SRC-BYTEDANCE-SEED | 复用目录；只恢复具名 CAFM 精确 DOI 和 arXiv 公告约束 | 受阻 | Seed Blog 历史目录仍不完整；CMS 早于公告的正文未证 |
| SRC-BAIDU-ERNIE | 复用正式技术 Blog、具名身份和各日停止点 | 受阻 | 个别 repo/事件首次公开记录按各日报保留 |
| SRC-XIAOMI-MIMO | 复用 Paper／组织页；Blog 缺可靠时标 | 受阻 | 历史 Blog 日期目录 |
| SRC-MINIMAX | 复用中英文 Blog；Agent Tech 子入口和 M2.7 精确开放事件未齐 | 受阻 | 需对应历史页，M2.7 需同权重制品的官方首次公开证据 |
| SRC-ARXIV | 复用七日公告或可复算联合依据；只恢复 CAFM 具名 DOI | 受阻 | 原日身份、公开日或精确版本保留项不从批次类推 |
| SRC-MISTRAL | News 04-27 Workflows→04-07 playbook；版本日志 04-28→03-23 | 已检查 | 非业务全量 |
| SRC-AI2 | Papers 为精选；Latest 04-23 OlmPool→04-07 WildDet3D；月报具名评测工具核精确 tag | 受阻 | 缺连续 Papers 历史主题切片，月报与产品新闻不代替 |
| SRC-BLACK-FOREST-LABS | Research 四张公开卡，09-22→03-03 Self-Flow | 已检查 | 限登记研究页，不由后期 Blog 首屏倒推历史 |
| SRC-PHYSICAL-INTELLIGENCE | 明确停止沿用；未访问或替代 | 受阻 | 合法原始材料或明确变更后才定点重开 |
| SRC-WORLD-LABS | Research 06-03→04-14 Spark→03-03；核 Spark 核心说明 | 已检查 | Spark 是已有 3D 高斯场景的浏览器渲染，不是模型状态转移 |
| SRC-SSI | Updates 2026-07→2025-07，共三张公开卡 | 已检查 | 仅公开 Updates |
| SRC-REFLECTION-AI | 独立 Blog 2026-10-05→2025-08-09；不访问 Newsroom | 受阻 | Blog 有限覆盖，Newsroom 停止不变 |
| SRC-AMI-LABS | Updates 可见 03-10 launch，页面构建时间不视为研究事件 | 已检查 | 限公开列表 |
| SRC-THINKING-MACHINES | Connectionism 05-11→2025-10-27 | 已检查 | 限机构研究卡 |
| SRC-PRIME-INTELLECT | Blog 04-20→04-16 FrontierSWE→03-30；只审 Granite 推理评测 | 已检查 | 不用发行后更新的全站排行榜代表首发，也不审科学任务 |
| SRC-SAKANA-AI | Blog 04-21→04-19 Digital Ecosystems→04-07 | 已检查 | 日期级 04-19 为窗外，不把目录统一填的午夜当精确首发时刻 |
| SRC-RECURSIVE | Recent Stories／Updates 可见最早技术稿 06-11 | 已检查 | 不据此推断此前未公开内部研究 |
| SRC-MIND-LAB | Updates 04-23→04-20→04-03；精选 Publications 不重扫 | 已检查 | 限可见当窗邻接，不触达既有受限跳链 |
| SRC-SAND-AI | MagiAttention p1 v1.1.1→v1.1.0；MAGI-1 Releases 无卡 | 已检查 | 不把普通 tag/提交计为发布 |
| SRC-EVERMIND | Blog 04-17 两条→03-18 MSA；EverOS 软件最早可见 v1.0.0 06-06 | 已检查 | 04-17 只证明公开说明，不证明当日开源软件 |
| SRC-METR | Research 05-08→04-10；Notes 04-21→04-01；Updates 有限邻段 | 已检查 | 不以私下分享、晚期披露或全站搜索作为公开日 |
| SRC-PYTORCH | Releases p1 v2.12.0→v2.11.0 | 已检查 | 仅正式发布断面 |
| SRC-MEGATRON-LM | Releases p2 26.04-alpha.rc1→core_v0.17.0→0.16.1 | 已检查 | 4 月 17 日 BJT v0.17.0 同旧档，不重评 |
| SRC-DEEPSPEED | Releases p2 v0.19.0→v0.18.9 | 已检查 | 不扩普通提交 |
| SRC-VERL | Releases p1 v0.8.0→v0.7.1 | 已检查 | 不把底层依赖版本当 verl 发布 |
| SRC-VLLM | Releases p2末／p3 v0.20.0→v0.19.1→v0.19.0 | 已检查 | 0.19.1 是旧档具名排除，保持原判；无版本史遍历 |
| SRC-SGLANG | Releases p2 v0.5.11→v0.5.10.post1，Q2 Roadmap 在旧档 | 已检查 | 不把路线图当已发布行为 |
| SRC-TRITON-LANGUAGE | Releases p1 v3.7.0→v3.6.0 | 已检查 | 不是 Triton Inference Server |
| SRC-FLASHINFER | 官方稳定 tag v0.6.9→v0.6.8→v0.6.7；具名布局和回退已由 [W14 post2](../2026-W14/README.md#3-候选与判断) 交付 | 已检查 | 限正式发行及已有明确变化；不扫 nightly |
| SRC-NCCL | Releases p2 v2.30.4-1→v2.30.3-1→v2.29.7-1 | 已检查 | 不把后续插件支持或下游库功能倒灌到旧 tag |
| SRC-HF-TRANSFORMERS | GitHub Releases p4 v5.6.0→v5.5.4→v5.5.3；核精确 Trainer 改动 | 已检查 | 不是被拒 HF Papers，兼容修复不展开成全部模型变更 |
| SRC-KSERVE | Releases p2 v0.18.0-rc0→v0.17.0；核 release 头原日期 | 已检查 | 04-20 的正式发布不以较早提交日期移入 W16 |
| SRC-RAY | Releases p2 ray-2.55.1→2.55.0→2.54.1，核后端入账边界 | 已检查 | 未复现调度、测峰值或重跑实验；安全项不提供触发细节 |
| SRC-MCP | 规范 Releases p1 2026-07-28-RC→2025-11-25 | 已检查 | 非各语言 SDK |
| 表外：[NVIDIA](https://developer.nvidia.com/blog/full-stack-optimizations-for-agentic-inference-with-nvidia-dynamo/) | 旧档已具名的 Dynamo、NemoClaw／OpenShell 原事件按原证去重 | 已检查 | 不继承通用部署效果，不扩运行安全细节 |
| 表外：[PEFT](https://github.com/huggingface/peft/releases) | 旧档已具名的 PEFT 0.19.0、0.19.1 原事件按原证去重 | 已检查 | 不扩发行和版本史，不继承单篇论文的结果 |
| SRC-OPENREVIEW | 只复用原报告已注明的当时 attribution，日报精确受限请求保持停止 | 受阻 | 缺具名早稿的可验证公开元数据；不扩会议目录或替代被拒请求 |

## 3. 候选与判断

只列本轮确证的公开事件。旧评分、旧日期与原审阅通过[冻结旧档](./_sources/REUSE.md#旧-iso-周报原件)原样复用；三个软件发行均以相同 release 中的具体变化筛选，不按版本号或 PR 数量入选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Continuous Adversarial Flow Models v1](https://arxiv.org/html/2604.11521v1) | 2026-04-14 | 学习判别器对同一位置上两种速度的方向导数，不换流路径，改变有限容量训练的监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告 — 受限训练配方，中心质量主张不外推 |
| [Transformers v5.5.4](https://github.com/huggingface/transformers/releases/tag/v5.5.4) | 2026-04-14 | Trainer 负责累积，不让 Accelerate 重做除法，区分梯度累积步数与有效 token 分母；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 — `TRAIN-DISTRIBUTED-TRAINING`，[Ch36 有效 token 与完整梯度](../../../../books/part-04-training-system/36-distributed-training.md#最简单的扩展data-parallel) |
| [NCCL v2.30.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.30.3-1) | 2026-04-15 | 短暂 IB 端口故障可以局部恢复，不必等价为重建通信组；GIN 新能力仍受后端和重编译约束；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖 — `TRAIN-DISTRIBUTED-TRAINING`，[Ch36 通信域的局部恢复](../../../../books/part-04-training-system/36-distributed-training.md#failure-不再是单进程退出)，精确版本条件仅报告 |
| [Ray 2.55.0](https://github.com/ray-project/ray/releases/tag/ray-2.55.0) | 2026-04-16 | 对象离开产出队列后，消费侧预取仍占用对象存储，末端算子继续入账；2 + 2 + 2 = 6 | 深入完成 | 整合 — `TRAIN-DATA`，[Ch27 输入流水](../../../../books/part-04-training-system/27-data.md#输入流水的吞吐与顺序是不同合同)，已实际写入并独立回读 |
| [FrontierSWE 上线：Granite 推理优化切片](https://www.primeintellect.ai/blog/frontier-swe) | 2026-04-16 | 优化整段推理前，需在隐藏 prefill、decode 上验证中间状态、cache 与输出；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `PLATFORM-EVALUATION-SYSTEM`，[Ch66 隐藏输入和正确性先行](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-kernel-evaluation-要把隐藏-shape-与运行回执分开) |
| [EverOS mRAG 公开说明](https://evermind.ai/blogs/introducing-mrag-how-everos-retrieves-what-actually-matters) | 2026-04-17 | 先粗排 episode，再按优先级展开原子事实，细粒度命中时用它替换粗结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告 — 具体读口和停止策略可核，效果与软件版本未证 |

## 4. 证据与知识整合

### [Continuous Adversarial Flow Models v1](https://arxiv.org/html/2604.11521v1)

定点恢复原日报的具名缺口。官方 arXiv 公告下界与同 DOI 的 `registered` 上界均落在 04-14 BJT；只声明该版本在 arXiv 的公告日，不把 Seed 目录的 04-13 早字段补造成独立全文首次公开。原字段和重新开启条件见[日期核验](./_sources/WEEKLY_SCAN.md#cafm-具名日期)。

§3、式 17–23 和实现伪代码：在同一 `(x_t,t)` 上，把真实插值速度和生成器速度分别作为判别器方向导数的输入。原流的插值路径与生成器速度参数化保留，不需要在训练每一步先积分一整条候选轨迹；D 的 JVP 和多次更新是额外训练费用，不是部署时的判别器。ImageNet 256px 的 SiT-XL/2 评价比较原模型、继续 FM 和继续 CAFM；固定原采样代码和 250 步，但追加 10 epoch 的口径混合 G/D 曝光，D 预热后每次 G 更新配 16 次 D 更新，不是等墙钟因果消融。JiT 的 §4.1 正文与表 2 自相矛盾，不采其无引导 headline；从头训练同 epoch 更慢也是反侧。只保留“训练目标可以改变，不必更换连续路径或做少步蒸馏”的局部机制，不据此写入通用泛化、速度或总体质量规律。

### [Transformers v5.5.4](https://github.com/huggingface/transformers/releases/tag/v5.5.4)

[修正及回归测试](https://github.com/huggingface/transformers/pull/45349.patch)与 [tag 的 Trainer](https://github.com/huggingface/transformers/blob/v5.5.4/src/transformers/trainer.py#L753-L775)显示：Trainer 解析实际 accumulation schedule 后给 Accelerate 的 plugin 固定 `num_steps=1`，同步仍由 Trainer 控制。在 `num_items_in_batch` 路径上，如果下层 `backward` 再以同一累积步数除一次，更新会被不必要地缩小；关闭那次除法不等于禁用 Trainer 的累积。这里不是改有效 token 的分母，也不按该分支推断所有 DeepSpeed 等后端处理都相同。回归针对传播给插件的配置与局部训练语义，不代表跨栈 GPU 实测。Ch36 已明确跨 rank/micro 的有效 token 总分母及更新归属，不为库级实现再写一条定律。

### [NCCL v2.30.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.30.3-1)

精确发行的 Port Recovery、GIN 与 Known Limitations 段：可选 IB 端口恢复使满足条件的短暂链路异常不一定重建 communicator；没有给整个训练 step、故障注入矩阵或尾延时证据。端口恢复既不等于 rank 缺失下的 elastic training，也不授权从任意缓存状态继续 collective。实验性 `gin.get` 的非阻塞完成检查只在 GDAKI 路径声明，不适用于 CPU proxy、directNIC 或 Ampere；发行同时要求现有 GIN 使用方按新版本重新编译。不能用新版本号代兼容矩阵或 CPU proxy 能力。Ch36 已将局部 NIC 路径恢复、可信传输进度、通信组 membership 及 checkpoint 恢复分开，不重复写入 NVIDIA 的版本事实。

### [Ray 2.55.0](https://github.com/ray-project/ray/releases/tag/ray-2.55.0)

发行清单的 Ray Data 分组、[#62117 维护者说明及测试](https://github.com/ray-project/ray/pull/62117)和[发行源码](https://github.com/ray-project/ray/blob/ray-2.55.0/python/ray/data/_internal/execution/resource_manager.py#L178-L234)支持：末端队列已经发出的 block，可能仍被 `iter_batches` 或 `streaming_split` 的预读引用。该版把缓存在消费端的估算字节归给唯一末端算子的 output usage；只有 `InputDataBuffer` 自己也是 sink 才为这部分增长计费，既有外部输入引用不无差别计入动态预算。采用的是最终 tag 的归属实现，不是 PR 的早期“从共享池直接减一次”提案。3 月已合入实现，本事件是 4 月 16 日 BJT 的正式交付，不把旧合并日当 release。局部测试检查归属/预算不重复，不度量其他进程、完整内存层、spill/OOM 或吞吐。Ch27 的输入流水正文已写入这一交接边界及收紧预读的回退，非写入者实读两侧并对照原码，见 §6。

### [FrontierSWE 上线：Granite 推理优化切片](https://www.primeintellect.ai/blog/frontier-swe)

4 月 16 日发布文章的 Performance Engineering 和 Failure Cases：任务要求先在隐藏 prefill／decode 负载上校验 hidden state、cache state 和 logits 是否符合参考，再计整段速度；已有人类优化基线，不能用局部 kernel 计时或仅优化 decode 取代。少数轨迹接近维护者优化线，其余掉在端到端组合或数值容许度；训练任务、科学应用、晚更新排行榜不纳入该切片。文章不足以归因某种框架/模型普遍更快，运行精度、任务组外覆盖及置信界也不能代填。已有 Ch66 将公开开发集、隐藏正确性、完整运行和性能计量分开；Granite 是受限实证，不再写一份重复方法。

### [EverOS mRAG 公开说明](https://evermind.ai/blogs/introducing-mrag-how-everos-retrieves-what-actually-matters)

文章 Phases 1–5：语义与关键词结果先融合成 episode 短表；由待展开的排序和当前 top-N 两个堆决定先展开哪些原子事实，合格细项可以挤掉所属父摘要，无改进若干轮可提前终止，再做可选 rerank。对照一月 [EverMemOS v1 §3.5](https://arxiv.org/html/2601.02163v1#S3.SS5)：旧论文先融合 Atom Facts 级证据，再聚合到 MemScene，不能把旧论文的评价与新读路径的“先粗后细、替换父条目”直接等同。未披露同一语料、输入、预算下与 flat/hybrid retriever 的对照；粗入口漏掉的事实不一定有机会展开，局部最高分替代父摘要也可能丢跨事实关系。仅记录这一具体读出设计，不把报告当第一个开源发行、延迟保证或更优检索的证明。

## 5. 缺口与下一步

**本窗终态保留项：** 只在取得指定证据后定点重开；以下缺口不用于正面证据、Books 或无遗漏判断。

- [日报 §5 原停点](./_sources/REUSE.md#七个日窗)里的公开日期、前稿、精确原文及机构历史目录限制继续有效。OpenAI Research、Google Publications、Meta Research、Kimi Blog、MiMo Blog、MiniMax Agent Tech 以及 Seed/ERNIE 的具体历史子入口，只在获得绑定当日的原始日期列表、历史分页或可靠官方事件材料后重开，不回扫七日。MiniMax M2.7 只待可绑定同权重制品和许可的公开日证据；精确文书缺失不取消其他已经验收的日级结果。
- [Ai2 Papers](https://allenai.org/papers) 缺可复查的当期连续主题目录。Latest 与 4 月月报核过具名出处，不能代替历史 Papers；仅在取得官方历史日序切片或明确当窗漏项原件时重开。
- 腾讯混元、Physical Intelligence、Reflection Newsroom 及既有精确受限访问的 HF／OpenReview 请求维持停止；未重试、替代或委派。只在合法一手原件收到或限制明确变化时，定点重开对应主题或归属；Reflection Blog 独立可见部分不授 Newsroom 覆盖。
- CAFM 的 arXiv 公告日已确证；只在取得早于该公告、带原始公开约束且绑定同正文的作者存档时重开更早日期，JiT headline 只在作者给出 v1 对应勘误或匹配评估输出后重开。现有 CMS、图表差异或新版本不倒填首发，不修改 Daily，也不靠其中任一争议支持 Books。

窗外不扩查：04-19 Sakana 公告、04-20 KServe v0.18.0-rc0、04-21 METR NanoGPT Note 等只保留归属线索；旧 W16 的 04-19 候选留在原档日期，均不迁移。

## 6. 复核

复核者：`root`（非周报作者）；Ch27 写后复核：`w16_recover`（非书稿写入者）。

结论：通过

核七份 Daily 原日窗复用、旧档 42 个评分行和 3 个排除未动、29 个周频及具名触发。复核六个差额：CAFM 公告日与更早 CMS 线索分开，冲突的 v1 数字弃用；Trainer 防止重复除法不等于取消累积；NCCL 局部恢复不改通信组和训练恢复；Ray 采用最终 tag 的末端分账，未把 PR 早稿或估算当全节点内存；FrontierSWE 只保留受控 Granite 切片的正确性门；mRAG 留具体读路径与早停，不借旧论文效果。Ch27 的实际正文与相邻代价、数据时序由非写入者对照 tag 及 #62117 读回通过。

独立核 W14 已交付的同一 FlashInfer 补丁，撤去重复评分；另抽查 Spark 的发布事项只是现有表示的浏览器渲染、窗外 Sakana、KServe 日期字段和不可替代目录。审阅不扩到日源重跑；抽检不作全站无遗漏。V3、局部链接及空白检查通过，不替代语义核对。
