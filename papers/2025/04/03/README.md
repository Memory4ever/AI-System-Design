# Daily Research — 2025-04-03

**规范：** V3

**窗口：** 2025-04-02 ～ 2025-04-02

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T15:44:43+08:00

## 1. 结论

已恢复北京时间 04-02 的 arXiv 官方 CS 原榜：466 New、46 Cross、314 Replacement，共 826 个榜项，不是候选数。19 个家族的证据和 Books 处置均通过独立复核：1 项整合（MTA 写入 Ch14 且写后通过）、4 项已有覆盖、14 项仅报告。RDP v2 的基线反转和 FoX 的可视化阈值改变只约束相应版本；MLPerf v5.0 的不同 SLO 档位不是可互换的吞吐排名。整日按实际查到的来源与已隔离的保留项验收。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS 的 04-02 窗口及三个原件](../_sources/daily-20250403/SOURCES.md#openai-官方-rss定点恢复)：PaperBench 官发、咨询委员会、UK 版权咨询提交 | 已检查 | RSS 内 3 条已逐项处理，1 项技术候选；不据历史路由壳或 RSS 断言全网无遗漏 |
| SRC-ANTHROPIC | [04-04 Research 历史页](https://web.archive.org/web/20250404231652id_/https://www.anthropic.com/research) 的发布字段界于 BJT 03-27/28 与 04-03 | 已检查 | 仅当期 Research 卡；Education 更新不是研究 |
| SRC-GOOGLE-AI | [Google Research 4 月页](https://research.google/blog/2025/04/) 与 [DeepMind 两个具名原件](../_sources/daily-20250403/ROUND3.md#具名来源处置) | 已检查 | ECLeKTic 是同协议新增模型对照；安全原件的论证边界与旧稿去重已独立核，限所读原件与目录 |
| SRC-META-AI | [官方 Blog p5](https://ai.meta.com/blog/?page=5) 的 04-02 Tavus 卡与 03-26 Cornerstone、04-05 Llama 4 的日期邻域 | 已检查 | 限该机构分页和具名原件；Tavus 无可比技术对照，MTA 是同日 arXiv 项，不二计 |
| SRC-QWEN | [Blog p2](https://qwenlm.github.io/blog/page/2/) 最晚翻页边界 04-29 Qwen3 与 [p3](https://qwenlm.github.io/blog/page/3/) 首项 03-28 QVQ-Max 邻接 | 已检查 | 限官方 Blog 卡 |
| SRC-DEEPSEEK | [API Change Log](https://api-docs.deepseek.com/updates/#date-2025-03-24) 相邻 05-28 与 03-24 夹窗 | 已检查 | 限该日志，不覆盖全仓 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 04-07 价格通知与 03-03 Muon 技术报告夹窗；[Kimi-VL 官仓](https://api.github.com/repos/MoonshotAI/Kimi-VL) 04-09 创建 | 已检查 | 限 Blog 和具名仓；创建不等发布时间 |
| SRC-TENCENT-HUNYUAN | 继承用户暂停，未请求 | 受阻 | 仅用户恢复授权后重开 |
| SRC-ZAI | [Research 近邻历史取源实际落在 2026-06-28](../_sources/daily-20250403/SOURCES.md#历史存档的补检结果)；现行目录、发布说明与月份级里程碑 | 受阻 | 未恢复当期列表或同窗原件，不记零命中 |
| SRC-BYTEDANCE-SEED | [04-27 Research 快照](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research) 04-03 Multi-SWE-bench 与 04-01 RoR-Bench 邻接 | 已检查 | 限该目录和同族核对，不宣称全仓 |
| SRC-BAIDU-ERNIE | [百度署名稿、千帆更新与中文 Blog 06-30 近邻快照](../_sources/daily-20250403/SOURCES.md#历史存档的补检结果) | 受阻 | 具名模型边界已核；该历史目录不夹窗，不记零命中 |
| SRC-XIAOMI-MIMO | [第一代官方仓](https://api.github.com/repos/XiaomiMiMo/MiMo) 元数据显示 04-26 创建，窗外 | 已检查 | 限具名仓和首代回顾，不以创建字段判发布日 |
| SRC-MINIMAX | [05-14 News 的六张可读卡、04-03 历史详情壳、现行 Speech-02 原页](../_sources/daily-20250403/SOURCES.md#历史存档的补检结果) | 受阻 | News 片段与具名原件已查；04-02 技术正文及历史 Research 列表未恢复，保留缺口，不把 5 月报告倒填 |
| SRC-ARXIV | [完整原榜响应](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new)、[主题入口与实际分页、筛选停点](../_sources/daily-20250403/COVERAGE.md#原榜分页与分层筛选) | 已检查 | 本窗合同主题、具名实质修订和分层排除已通过独立核查，不是逐项审阅 826 条 |
| SRC-MLCOMMONS | [MLPerf Inference v5.0 结果官宣及 LLM 协议说明](../_sources/daily-20250403/COVERAGE.md#mlcommons-按需触发) | 已检查 | 按需触发；两项 LLM 新评测方式，同轮不二计；不从榜单或提交数推导机制收益 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Boundless Byte Pair Encoding](https://arxiv.org/abs/2504.00178v1) | 2025-04-02 | 选择性跨完整预分词单元合并，改变 BPE 的词表容量配置问题；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 §Pre-tokenizer Boundary](../../../../books/part-02-model/11-tokenizer.md#pre-tokenizer-boundary-会形成-bpe-无法补救的硬下界)，允许跨边界的离线词表搜索不等在线改词表 |
| [ShortV](https://arxiv.org/abs/2504.00502v1) | 2025-04-02 | 按模态测层贡献并冻结低贡献层的视觉 token 更新；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17 §跳层决策](../../../../books/part-02-model/17-transformer-layer.md#跳层决策必须分开训练时证据与生成时可见状态)，绕开更新不等去掉可读 K/V |
| [GenPRM](https://arxiv.org/abs/2504.00891v1) | 2025-04-02 | 逐步判分从标量输出改为可分配生成预算，并单独制备进展标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学步骤的条件续写估计与程序核对，不支持一般过程真值或净省 |
| [Multi-Token Attention](https://arxiv.org/abs/2504.00927v1) | 2025-04-02 | 在 QK 分数矩阵上卷积混合邻边，可另混合小组 heads 内的分数；不改 Q/K 投影；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14 §已算出的分数也可以经训练改写](../../../../books/part-02-model/14-self-attention.md#已算出的分数也可以经训练改写)，实际 POST 通过 |
| [SentenceKV](https://arxiv.org/abs/2504.00970v1) | 2025-04-02 | 把语义索引与真实 KV 分层，按句组选择回读；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 §检索成本](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#将-query-检索成本提前支付到-prefill)，候选组、真实 K/V 与已永久淘汰的状态分开 |
| [When To Solve, When To Verify](https://arxiv.org/abs/2504.01005v1) | 2025-04-02 | 固定推理预算比较更多候选解与更多生成式验证；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20 §统一核算预算](../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算)，比较必须计生成和验证双方 |
| [PaperBench](https://openai.com/index/paperbench/) | 2025-04-02 | 官网发布：候选产物由另一环境重跑，再按实现、执行、结果匹配分别判定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史复现评分协议，Ch66 已分重跑和证据权限，不新增章节论点 |
| [WebDreamer v2](https://arxiv.org/abs/2411.06559v2) | 2025-04-02 | 重要修订：可训练的专用预测模型及新线上对照；不重复评分 | 深入完成 | 仅报告：专用预测仍非真实执行，Ch79 分工不变 |
| [Forgetting Transformer v2](https://arxiv.org/abs/2503.02130v2) | 2025-04-02 | 重要修订：改正注意力图的权重显示与解读边界；不重复评分 | 深入完成 | 仅报告：选显阈值变更不改归一化及可见性机制 |
| [Reactive Diffusion Policy v2](https://arxiv.org/abs/2503.02881v2) | 2025-04-02 | 重要修订：纠正 raw tactile 基线与归因；不重复评分 | 深入完成 | 仅报告：新的对照不能给通用触觉编码或闭环安全背书 |
| [SCARLet](https://arxiv.org/abs/2504.00573v1) | 2025-04-02 | 同上下文扰动，在多个任务上制备检索效用标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成器条件标签非跨任务独立效用 |
| [Open-Qwen2VL](https://arxiv.org/abs/2504.00595v1) | 2025-04-02 | 学术预算下用视觉分辨率阶段和按多模态长度 packing 改训练工作点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：联合工作点非 packing 或开放性单变量证明 |
| [CFP](https://arxiv.org/abs/2504.00598v1) | 2025-04-02 | 传播无须通信的分片约束，在块入口下缩小实测搜索空间；3 + 2 + 2 = 7 | 深入完成 | 仅报告：保分块搜索与内存反侧，不从压缩搜索证明全局最优 |
| [GammaTune](https://arxiv.org/html/2504.00030v1) | 2025-04-02 | 用近期接受长度调推测步长，附加版允许起草提前停；2 + 1 + 2 = 5 | 标准完成 | 仅报告：历史调参对照，不改变 Ch48 的验真或提交边界 |
| [On the Robustness of Agentic Function Calling](https://arxiv.org/abs/2504.00914v1) | 2025-04-02 | 固定原题，分测同义表达与工具集扩张所致的匹配变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66/78 区分 AST、语义和执行，结果不证明实际工具行为 |
| [Self-Routing RAG](https://arxiv.org/abs/2504.01018v1) | 2025-04-02 | 用离线有真值样本制备内外证据偏好，再在线混合近邻与模型路由；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练配置内的成本对照，Ch76 不把模型自产文本作外部事实来源 |
| [ViT-Linearizer](https://arxiv.org/html/2504.00037v1) | 2025-04-02 | 用同一 ViT 教师分开监督可见激活与遮罩位置恢复，比较跨架构对齐范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉学生的对齐工作点，Ch29 的训练监督与任务验收边界不变 |
| [MergeVQ](https://arxiv.org/html/2504.00999v1) | 2025-04-02 | 分离量化语义 token 与空间恢复，量化理解/重建的容量取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分内部表示责任，保此视觉码率、重建和生成的有限对照 |
| [MLPerf Inference v5.0 Results](https://mlcommons.org/2025/04/mlperf-inference-v5-0-results/) | 2025-04-02 | 正式公开结果轮次：同模型加入低延迟 Server 档，另立长输入 405B 协议，不能混排；2 + 2 + 2 = 6 | 深入完成 | 仅报告：历史协议参数，Ch56/66 已区分受 SLO 与质量约束的工作点 |

## 4. 证据与知识整合

原榜、排除理由和首批准入范围见 [DISCOVERY](../_sources/daily-20250403/DISCOVERY.md)。无必要原件核验的条目不采摘要倍率。

### [Boundless Byte Pair Encoding](https://arxiv.org/abs/2504.00178v1)

v1 §3.1–3.2/§4：跨界操作只作用于相邻完整 pretokens；普通合并、supermerge 与删除规则按训练顺序重放，改变的是离线字典，不是运行时自由跨边界。5GB MiniPile 留出语料的 bytes/token 至少增 19.7%，词表实际使用率 >97.5% 对基线 82–95%；新 regex 与合并/删除共同改变分布，不能从主比较归因给单一环节、跨语言或 LM 质量。Ch11 已有跨界词表搜索与 ID/checkpoint 兼容边界，保历史对照。[逐项核验](../_sources/daily-20250403/REVIEW.md)。

### [ShortV](https://arxiv.org/abs/2504.00502v1)

v1 §2.2/§3.1 Fig.4：小样本测移除更新的输出偏差，按层排序；冻结层仍供文本查询读取视觉 K/V，只省视觉 Q、输出投影和 FFN，视觉 hidden 留给后续层。§4.3 表 4 同为单 A100、MMMU、24 层冻结，LLaVA-1.5-13B 与 NeXT-13B 首 token 加速分别 1.39×、1.52×；不是完整生成或吞吐。表 5 的 7B 单法 GQA 60.9 对原 61.9，不能称各任务同质。Ch17 区分旁路隐藏态与仍然物化的 K/V。[逐项核验](../_sources/daily-20250403/REVIEW.md)。

### [GenPRM](https://arxiv.org/abs/2504.00891v1)

v1 §3.1–3.2、表 4/5：按前后 prefix 的蒙特卡洛续写估计比值制标签，生成式判分可多次采样，并可用代码执行检查数学子问题。表 4 的 ProcessBench Maj@8 平均值在 1.0 严阈为 79.0，低于 0.8 档的 80.5；非零成功率硬标签基线为 78.5。表 5 联合 CoT+代码设置再打开执行，Maj@8 为 79.9→80.5，不是从零建立 verifier。过程标签依赖续写模型，解可补救不等这一步正确；制标、训练、判分采样及执行全计费。该数学对照不改变 Ch31 的通用评价权限。[逐项核验](../_sources/daily-20250403/REVIEW.md)。

### [Multi-Token Attention](https://arxiv.org/abs/2504.00927v1)

v1 §3.1–3.3 式 3–8：卷积在 QK 分数面，不重投影 Q/K；query 轴只用当前及过去。归一前先阻断源再屏蔽目标，归一后混合不自动重新归一。需要邻近过去 query 的分数或可重算的输入；未验证服务 kernel/cache。§4.2 表 2 的 880M/105B SlimPajama 平均 PPL 11.25→11.09，去 group norm 是 11.16；附 F 表 10 训练显存 17.5→59.1 GB、54.3k→11.5k TPS，baseline 用优化 SDPA 而该实现未用，不从此推算法下界或端到端优势。已整合至 `MODEL-SELF-ATTENTION` [Ch14 §已算出的分数也可以经训练改写](../../../../books/part-02-model/14-self-attention.md#已算出的分数也可以经训练改写) 的 `SF-2025-ARXIV-2504-00927` 段，[实际 POST 通过](../_sources/daily-20250403/INDEPENDENT.md#ch14-实际写后复核通过)。

### [SentenceKV](https://arxiv.org/abs/2504.00970v1)

v1 §4/Fig.2：先按 token 重要度筛选至约 `r·τ`，CPU 只保存所选的真实 K/V，其余丢弃；GPU 代表键只用于给句组排名，最终在不超过 `τ` 的真实 KV 上用单步 query 做 attention。句内 query 平均的更新时钟在 §4.2 和图注表述不齐，不补实现。LongBench 表 1 的 Llama-3.1 PCount 5.28 < FullKV 6.25，LongChat TriviaQA 76.54 < SnapKV 80.88；不授无损。§5.4 Figure 5 的 Llama-3.1-8B、`τ=1024`、256K/17.8 ms/token 是论文解码对照；§5 总列 H100 80GB×2 与 H100 NVL 96GB×2，图未把该点与具体设备分组、TTFT、并发或 CPU 驻留绑定，不补全端到端。Ch45 已分索引、真实回读和淘汰代价。[逐项核验](../_sources/daily-20250403/REVIEW.md)。

### [When To Solve, When To Verify](https://arxiv.org/abs/2504.01005v1)

v1 §3.1/§4/§5.1–5.2：同参量 generator/verifier 用 `S·(1+λV)` 近似生成成本，`λ` 在各主要实验由长度上限 1024/2048 或相同上限定为 2/1，并非真实输出、prefill 或墙时。Llama-3.1-8B/128 道 MATH 子样本，同解数的 verifier 看似更强，加上验证费后低预算自洽占优；在更高预算和难题上方向可反。部分平坦曲线为外推，不把 8×或拟合指数作为跨模型路由阈值。Ch20 已覆盖联合预算，历史对照不改书。[逐项核验](../_sources/daily-20250403/REVIEW.md)。

### [PaperBench](https://openai.com/index/paperbench/)

北京 04-02 18:15 为官网/RSS 发布；[精确 v1](https://arxiv.org/html/2504.01848v1#S2) 是同族证据，arXiv 公告另归北京 04-03，不重复列本窗论文首发。[日期证据](../_sources/daily-20250403/SOURCES.md#openai-官方-rss定点恢复)。

v1 §2.2–2.6/表 1：独立 Ubuntu 24.04/A10 环境重跑提交。代码实现项看源码，不看运行日志；执行项读日志和代码；结果匹配项读重跑新增/修改产物与脚本/日志，不从源码代推结果。20 篇、8,316 个叶项是加权部分分，不是已经复现论文的比例；Code-Dev 取消重跑，只评分代码，§2.6 的 o1 关联 r=0.48 不能换算成全量得分。

§4.2/表 3 的 o3-mini JudgeEval F1=.83 是四篇正式任务与一篇开发任务的部分复现样本，跨论文宏平均；不等所有论文、或真实发现均被准确判断。§5.2–5.4/表 4–6 中，Claude 3.5 的 21.0% ±0.8 属 BasicAgent，IterativeAgent 下变为 16.1%，o1 从 13.2% 到 24.4%；既改变停止条件又改变提示，不归因于一项。人类是小子集 best-of-three，有不同工时和部分机器，且可用 AI 辅助；不外推一般人机差距。原论文作者参与 rubric 构建，正式评分、重跑和 judge 成本均另付，不能消解污染和规格覆盖问题。

仅报告：[Ch66 §Reference Artifact](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先验证-benchmark-的-reference-artifact再比较-agent) 和 [§Deterministic-first](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#deterministic-first-不是拒绝-judge而是限制它的权限) 已把环境重放、真实证据和 judge 可裁决范围分开。PaperBench 的叶类与对照留作历史实例，作者未运行代码，不把沙箱或裁判当绝对保障。

### [WebDreamer v2](https://arxiv.org/abs/2411.06559v2)

原版已有 GPT-4o 短步模拟；本次新增约 310 万交互的教师状态差异描述训练及 Online-Mind2Web。v2 表 1 的 Dreamer-7B 35.0、原 Qwen2-VL-7B 31.0、GPT-4o 37.0 不等真实站点可回滚，树搜只在沙箱比较；表 3 的域内适配使 VWA 总体 21.9→23.2，但 Reddit 15.9 不动。过滤重复 query 不证站点隔离，预测和真实动作仍分责。[差分依据](../_sources/daily-20250403/FOLLOWUP.md#三项修订)。

### [Forgetting Transformer v2](https://arxiv.org/abs/2503.02130v2)

v1/v2 Fig. 3 图注从 >0.5 改为 >0.1，v2 F.10 Fig. 28 补记 >0.1；主文表 1/2 正文未变。未核图像素；未画不等实际为零，不能把可视化阈值当运行期剪枝或凭此声称改了模型。[差分依据](../_sources/daily-20250403/FOLLOWUP.md#三项修订)。

### [Reactive Diffusion Policy v2](https://arxiv.org/abs/2503.02881v2)

表 II 的剥皮任务 raw tactile image 基线 All 从 v1 的 0.03 变为 0.41，embedding 档仍 0.39；v1 的高维原始图像大退不作为现版证据。v2 保留纹理扰动下 embedding 较稳的有限观察，未披露变更原因。附 G/H 加协议和超参；快慢控制不是新机制。[差分依据](../_sources/daily-20250403/FOLLOWUP.md#三项修订)。

### [SCARLet](https://arxiv.org/abs/2504.00573v1)

§3.3–3.5：在共享上下文上做任务合成、段落遮挡和生成器监督，再训练效用检索器。局部 ridge 系数反映固定生成器的真值 token logit 响应，不直接估出相互作用项或线上因果效用。GTI 表 3 的 nDCG 不等回答事实率，§5.2 无单独端到端去归因消融。[扩展证据](../_sources/daily-20250403/FOLLOWUP.md#三项扩展)。

### [Open-Qwen2VL](https://arxiv.org/abs/2504.00595v1)

§2.2–2.4 的低到高图像分辨率与约 4K 多模态 packing 是联合工作点。表 5 据同一个已 packing 模型比较有无 8 个示例，不隔离 packing 收益；表 6 解冻视觉编码器时平均改善但 MMMU 退。不把厂商训练 token 比写成全成本比例。[扩展证据](../_sources/daily-20250403/FOLLOWUP.md#三项扩展)。

### [CFP](https://arxiv.org/abs/2504.00598v1)

§3.1–3.3 将无通信分片传播用作搜索剪枝而非给全图标免通信；§4.4 式 8 仍计相邻段的 reshard。§5.5 的 BERT/GPT/LLAMA 隐层例需编译和测量 180 份程序；同 shape 也可能因 lowering 依赖不同而不能共用。§5.4 剪掉部分内存效率方案，不据局部实验批准全空间最优。Ch37 继续按消费者依赖解释何时要通信；此搜索工作点仅留日报。[扩展证据](../_sources/daily-20250403/FOLLOWUP.md#三项扩展)。

### [GammaTune](https://arxiv.org/html/2504.00030v1)

v1 §4.1–4.2：按近期接受长度平滑调窗；全接受时扩张是 Eq. 7 的设计意图，Algorithm 1 随后的平滑赋值会覆盖该更新，未据代码验证实现。加号版的 draft 置信度只停止起草，不替换 target 验证。§5–6/Table 2 的单 H100 80GB、SpecBench、12 个初始窗口实验中，INT8 Llama-3.1-70B target 的 1.06× 低于基础版 1.13×；这不是多并发服务保证。Ch48 已分起草、验真和提交权，仅存此工作点。[补检依据](../_sources/daily-20250403/ROUND3.md#三项原榜补检)。

### [On the Robustness of Agentic Function Calling](https://arxiv.org/abs/2504.00914v1)

v1 §2–3/Table 2：200 条 BFCL 原题分别做同义改写和工具集扩张。同一 Llama3.1-70B 的 AST 评分在工具集扩张下由 0.965 至 0.925；同义改写另有评分器误拒，错误类别百分比以扩张后的失败为分母。AST 不执行函数，不能外推真实执行或权限。Ch66/78 已分这些验收层，仅报告。[补检依据](../_sources/daily-20250403/ROUND3.md#三项原榜补检)。

### [Self-Routing RAG](https://arxiv.org/abs/2504.01018v1)

v1 §3.3–3.4：离线用真值答案似然比较模型口述和外检上下文，适配后重建近邻标签并结合模型偏好。Table 1 同一训练档的 Llama-2-7B-Chat 从固定外检改自路由，平均 0.634→0.648、外检 100%→64%，TriviaQA 0.669→0.664。§5.4/附 B.2 的分项时延限预建索引与路由库、batch=10；不能用外检次数推出端到端时延，库制备、查询和额外生成另计。Ch76 的路由与事实证据边界不变，仅报告。[补检依据](../_sources/daily-20250403/ROUND3.md#三项原榜补检)。

### [ViT-Linearizer](https://arxiv.org/html/2504.00037v1)

v1 §3.2–3.3/Table 6：用 ViT 教师同时监督可见 token 激活和被遮罩 token 的表征预测。Table 6(c) 把激活匹配从可见改全位置，ImageNet-1K top-1 从 84.3 降至 83.4，ADE20K mIoU 从 51.3 降至 49.0；对照不独立证明作者提出的泄漏原因。Table 4 的 448×448 CLIP ViT-B→Adventurer-B 吞吐 95→199 图/秒，准确率 85.3%→85.0%；不可当全流程质量持平或跨架构普遍净速。Ch29 已区分对齐坐标和下游任务验收，保遮罩机制的历史对照。[依据](../_sources/daily-20250403/COVERAGE.md#原榜分页与分层筛选)。

### [MergeVQ](https://arxiv.org/html/2504.00999v1)

v1 §§3.1–3.3/4.1–4.2：合并并量化语义 token，保留词元到空间位置的关系供重建。随机顺序路径另预测位置关系；raster 路径按训练 mask 和运行期位置缓存管理冗余，不是同一压缩路径。Table 4 的 G+R 256→144 tokens，线性读出 48.6→51.0，rFID 2.15→3.07（反退）；Table 5 的 G 同为 1024 token 列时 MergeAR gFID 3.14→3.05，不是墙时或无损证据。Ch23 已分语义与细节恢复的责任，保这两个工作点。[依据](../_sources/daily-20250403/COVERAGE.md#原榜分页与分层筛选)。

### [MLPerf Inference v5.0 Results](https://mlcommons.org/2025/04/mlperf-inference-v5-0-results/)

结果于北京 04-02 23:00 官方发布，规则并非同刻第一次可见。LLM 技术说明把同 OpenOrca/ROUGE 的 70B Server 常规档与 Interactive 分开，P99 TTFT/TPOT 限值由 2000/200 ms 变为 450/40 ms。405B Server 另用 6000/175 ms；均值约 9400 输入/680 输出 tokens，Closed 准确性门槛相对 FP16 reference 为 99%。离线吞吐不证明在线尾延迟；不比较跨档、跨硬件/精度或不同轮次成绩来归因。规则、结果与可用性不互证；仅保作 Ch56/66 现有论点的历史实例。[时钟与协议](../_sources/daily-20250403/COVERAGE.md#mlcommons-按需触发)。

## 5. 缺口与下一步

- 终态保留项：智谱与百度的同窗目录、MiniMax 的当日技术正文/历史 Research 列表未恢复，不用于正面证据、Books 或无遗漏断言。MiniMax 已读 News 卡保留独立覆盖，不代 Research。仅取得同窗可读官发原件或历史目录夹窗证据后定点重开。
- 混元因用户暂停未访问，不用于正面证据、Books 或无遗漏断言；仅用户恢复授权后对本日定点重开。

## 6. 复核

复核者：Feynman（非报告作者，整日）；协调 Codex（非报告作者，分批）。

结论：通过

[整日独立终验](../_sources/daily-20250403/INDEPENDENT.md#整日独立终验通过)核 19 项日期、必要证据及处置，逐项对齐 §3/§4；复用 [MTA 实际写后](../_sources/daily-20250403/INDEPENDENT.md#ch14-实际写后复核通过)及已签分批结论，补核 ViT-Linearizer、MergeVQ 和 MLPerf 结果轮次。覆盖复查 14 个日源与按需 MLCommons，含原榜分页、分层排除、具名修订和外部缺口隔离，不声称逐篇或全站无遗漏。V3 校验通过。
