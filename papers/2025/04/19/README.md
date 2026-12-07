# Daily Research — 2025-04-19

**规范：** V3
**窗口：** 2025-04-18 ～ 2025-04-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:52:49+08:00

## 1. 结论

已恢复北京时间 04-18 的 arXiv CS 公告（402 New、41 Cross、261 Replacement，共 704 个不同 ID）。40 项完成验收：32 个新项、8 个重要修订；24 项标准、16 项深入。Books 为 34 项仅报告、4 项已有覆盖、2 项整合。Default MoE 的 [Ch21 单段](../../../../books/part-02-model/21-moe.md#L582)与 #373 的 [Ch44 单段](../../../../books/part-05-inference-system/44-decode.md#L282)均已通过独立写后复核。来源限制见 §5，不把限定范围的验收解释为全来源无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,435 项，按绝对时刻转北京时间；[04-19 历史 Research 索引](https://web.archive.org/web/20250419052617id_/https://openai.com/research/index/)实际九张 dated cards。相邻 RSS 为北京 04-16 与 04-22。 | 已检查 | 仅这两个切片；BrowseComp arXiv 不算新发布。 |
| SRC-ANTHROPIC | [Research](https://web.archive.org/web/20250419011054id_/https://www.anthropic.com/research)、[News](https://web.archive.org/web/20250420002820id_/https://www.anthropic.com/news)、[Engineering](https://web.archive.org/web/20250425151510id_/https://www.anthropic.com/engineering) 近窗历史页；实读 [04-20 快照的 Claude Code 实践](https://web.archive.org/web/20250420034405id_/https://www.anthropic.com/engineering/claude-code-best-practices)（不是今日文档重定向）。 | 已检查 | 04-18 官署日只到日期；实践指南不主张新的执行或授权机制，不为排除追造时刻。 |
| SRC-GOOGLE-AI | [Gemini 2.5 Flash](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-flash-preview/)北京 04-18 官发；[官方 April 月表](https://research.google/blog/2025/04/)9 项、DeepMind 历史首屏三卡；InstructPipe 使用同 2023 生成链。 | 受阻 | 仅 [Google Research Publications](https://web.archive.org/web/20250420190901id_/https://research.google/pubs/)有年无日的历史目录缺口，已核博客、DeepMind 切片及 Gemini 官发不受影响。 |
| SRC-META-AI | [五项官网合发全文原样回放](https://web.archive.org/web/20250417163913id_/https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)证北京 04-18 00:39:13 已可见，视频对象另标 00:35:06.414。正文按官方日标在[上一日报](../18/README.md#meta-fairperceptionlocalization-与-reasoning-合发)记录，不当成本日新候选；仍保留本日实际可见见证。另查 04-15 Research、04-21 Blog、#401/#402 arXiv 公告及官卡附件。 | 受阻 | 限子项首次公开与历史逐日目录；不把回放及视频对象时间当正文首发或逐项下载时刻。见[证据分流](../_sources/daily-20250419/SOURCES.md#seed-分页与-fair-具名补件)。 |
| SRC-QWEN | [04-29 官方历史首页](https://web.archive.org/web/20250429124527id_/https://qwenlm.github.io/)五卡，Qwen3 04-29 与 QVQ-Max 03-28 夹窗。 | 已检查 | 限旧版有日期的博客切片。 |
| SRC-DEEPSEEK | [官方模型新闻侧栏](https://api-docs.deepseek.com/news/news250325/) 03-25/05-28 夹窗，V3/R1 两实际 release 页均未见本窗发布。 | 已检查 | 只到新闻与具名模型发布，非项目全 commits。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)读取 26 张 dated cards；04-07 与 05-06 夹窗；[Kimi-VL 原项目](https://github.com/MoonshotAI/Kimi-VL)记 04-09。 | 已检查 | 限博客和项目具名技术事件，未见本窗。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问与未替代。 | 受阻 | 仅用户恢复后检查官方 Research。 |
| SRC-ZAI | [智谱研究](https://www.zhipuai.cn/zh/research)当前目录、release notes 2025-09-30 起的两日期及当前 zai-org；最近研究存档为 2026-06-28。 | 受阻 | 缺近窗论文目录或具名早稿，隔离。 |
| SRC-BYTEDANCE-SEED | [官方论文／博客分页](../_sources/daily-20250419/SOURCES.md#seed-分页与-fair-具名补件)按北京时间在 token 40／20 跨窗，两目录本日均无可见卡；[UI-TARS-1.5-7B 卡](https://huggingface.co/ByteDance-Seed/UI-TARS-1.5-7B/commits/main)同窗两处仅 README 链接及标点。 | 已检查 | 按当前官方目录可见切片，非历史全部论文；两 commit 不算重要修订。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)及 [ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)，06-30 原档只有 ERNIE 4.5 卡，未见近窗历史列表。 | 受阻 | 缺 04-18 历史目录或具名原作者档。 |
| SRC-XIAOMI-MIMO | [MiMo 官方原仓](https://github.com/XiaomiMiMo/MiMo)创建于 04-26；所见首代公开资产均在窗后，官方季度披露只定到 4 月。 | 受阻 | 不以建仓时间倒推本窗以前没有公开；缺本窗可定日的首代发布原件。 |
| SRC-MINIMAX | 英文 17 卡止于 10-27；中文 19 卡中 01-15/10-27 夹窗，中英技术原档和 Agent Tech Blog 入口按[来源账](../_sources/daily-20250419/SOURCES.md#机构原件与限制)实读。 | 受阻 | 英文历史档最近 2026-06-01，缺历史月表。 |
| SRC-ARXIV | [04-18 CS 原榜](../_sources/daily-20250419/DISCOVERY.md#原榜)的 12 类 subjects 切片，独立原档 PL 3/3、MA 7/7 重合、OS 空、LG 50/117 实比重合；[近窗停止位置与版本样本](../_sources/daily-20250419/SOURCES.md#作者扫描停止位置)。 | 已检查 | 仅限主线主题、CS 聚合及已取得的独立分类切片；LG 未验的 67 个 ID 和无精确日的分类单列，不冒称全分类原榜。 |
| SRC-OPENREVIEW | [具名 #10、#74、#108](../_sources/daily-20250419/SOURCES.md#实际触发的-openreview)分别定位会方/论坛；#10 已读实榜精确 v1，04-28 为会期，无具名会前正文可替。 | 受阻 | #74/#108 直接论坛验证页/PDF 403，无法从目录发表日或搜索年龄认定旧正文日期；不重试。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [#23 Speculative Thinking v1](https://arxiv.org/html/2504.12329v1) | 2025-04-18 | 结构信号触发大模型代写推理段；2+2+2=6 | 标准完成 | 仅报告：有限触发策略的质量和估算费用，不改变 exact speculation 的承诺 |
| [#76 Default MoE v1](https://arxiv.org/html/2504.12463v1) | 2025-04-18 | 给未选专家代入默认输出以近似 router 的稠密任务反馈；3+2+2=7 | 深入完成 | 整合：`MODEL-MOE` [Ch21 L582](../../../../books/part-02-model/21-moe.md#L582)，[独立写后复核](../_sources/daily-20250419/INDEPENDENT.md#default-moech21-实际写后通过) |
| [#87 Pre-training Indicators v1](https://arxiv.org/html/2504.12491v1) | 2025-04-18 | 同尺寸基座的预训练代理与 SFT 后成对表现并非同排序；2+2+2=6 | 标准完成 | 仅报告：有限规模与任务的选型诊断 |
| [#106 MOM v1](https://arxiv.org/html/2504.12526v1) | 2025-04-18 | 分开治理逐层临时激活与 KV 驻留峰值；3+2+2=7 | 深入完成 | 仅报告：Ch45/54 已分持久状态与运行峰值，容量/性能变化限所测配置 |
| [#286 ICL Dynamics v1](https://arxiv.org/html/2504.12916v1) | 2025-04-18 | 对齐协方差下，谱模态按不同时间尺度习得；2+2+2=6 | 标准完成 | 仅报告：受限回归定理和独立非线性诊断 |
| [#310 Tilus v1](https://arxiv.org/html/2504.12984v1) | 2025-04-18 | 用线程块布局与转换支持非原生窄位宽；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 低位码的算术消费者](../../../../books/part-05-inference-system/49-tensorrt-llm.md#低位码必须交给匹配的算术消费者) |
| [#336 NoisyRollout v1](https://arxiv.org/html/2504.13055v1) | 2025-04-18 | 混合干净和有噪观察的探索轨迹而非只调 token 温度；2+2+2=6 | 标准完成 | 仅报告：等 rollout 数的局部视觉反侧，不改变通用 GRPO 目标 |
| [#382 MIB v1](https://arxiv.org/html/2504.13151v1) | 2025-04-18 | 电路保真与变量对齐分属两种干预测量；3+2+2=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 重建、解释预测与干预效度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#重建解释预测与干预效度分别验收) |
| [#387 CLIMB v1](https://arxiv.org/html/2504.13161v1) | 2025-04-18 | 在无人工预定义域时用聚类和实训代理迭代配比；3+2+2=7 | 深入完成 | 仅报告：Ch27 已分配比、目标和搜索预算，有限代理不替一般方法 |
| [#393 Sleep-time Compute v1](https://arxiv.org/html/2504.13171v1) | 2025-04-18 | 查询到达前计算派生文本，依可预测性与复用摊销；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 写时摘要与读时构造](../../../../books/part-07-agent/77-memory.md#从-write-time-summary-转向-query-conditioned-late-construction) |
| [Gemini 2.5 Flash preview](https://developers.googleblog.com/en/start-building-with-gemini-25-flash/) | 2025-04-18 | 发布时开放关闭与 thinking token 上限两个控制；2+2+2=6 | 标准完成 | 仅报告：当时 API 约束，不写入持续维护的通用原则 |
| [#655 ReTool v2](https://arxiv.org/html/2504.11536v2) | 2025-04-18 | 明确旧对照的冷启动和解释器条件；重要修订，不重复评分 | 深入完成 | 仅报告：改试验归因，不改变工具授权/调用协议 |
| [#480 Fleet of Agents v2](https://arxiv.org/html/2405.06691v2) | 2025-04-18 | 新模拟购物对照与重采样多样性的代价；重要修订，不重复评分 | 深入完成 | 仅报告：旧家族的任务与预算扩展，不证明通用优势 |
| [#497 ToolSandbox v2](https://arxiv.org/html/2408.04682v2) | 2025-04-18 | 新鲜对照提示选择对排序及得分的影响；重要修订，不重复评分 | 深入完成 | 仅报告：限定 harness 的对照，不授一般排名稳定 |
| [#503 DisBack v3](https://arxiv.org/html/2408.15991v3) | 2025-04-18 | 新任务验证与局部形成、全局结构失败的反侧；重要修订，不重复评分 | 深入完成 | 仅报告：Ch24 已分训练、一步生成及质量，有限图像证据不新增通则 |
| [#522 Attention-Gate v3](https://arxiv.org/html/2410.12876v3) | 2025-04-18 | 补门控算术开销与同量级模型的适用边界；重要修订，不重复评分 | 深入完成 | 仅报告：Ch45 已分 eviction 代理和实际缓存代价，新增结果限模型/数据 |
| [#540 InferMax v3](https://arxiv.org/html/2411.07447v3) | 2025-04-18 | 将选择性驱逐落实为运行态策略，并补真实 vLLM-Sys trace 对照；重要修订，不重复评分 | 深入完成 | 仅报告：Ch56 已分等待、重算和长度预测，不外推生产 SLO |
| [#618 GPG v2](https://arxiv.org/html/2504.02546v2) | 2025-04-18 | 新视觉对照与 invalid 样本对全局梯度分母的缩放；重要修订，不重复评分 | 深入完成 | 仅报告：限定等分片的分母演算和任务内证据 |
| [#644 CameraBench v2](https://arxiv.org/html/2504.10090v2) | 2025-04-18 | 纠正五选任务三个模型分数及模型族解释；重要修订，不重复评分 | 深入完成 | 仅报告：版本表值纠正，不代签视觉推理能力 |
| [#10 Data Metabolism v1](https://arxiv.org/html/2504.12316v1) | 2025-04-18 | 从现有 checkpoint 增量检验数据替换，按目标提升和整体保持决定是否全训；2+2+2=6 | 标准完成 | 仅报告：Ch27 已分替换、验证和训练预算 |
| [#229 Lossless Token Pruning v1](https://arxiv.org/html/2504.12778v1) | 2025-04-18 | 区分固定正 MaxSim 的全方向支配证书与经验索引裁剪；2+2+2=6 | 标准完成 | 仅报告：实验近似不能取得原索引无损资格 |
| [#297 Retrials v1](https://arxiv.org/html/2504.12951v1) | 2025-04-18 | 已有验真时先覆盖、再对未解题有限重试，与文字反馈对照；2+2+2=6 | 标准完成 | 仅报告：依赖验真和费用口径的局部结论 |
| [#373 Sequential Monte Carlo v1](https://arxiv.org/html/2504.13139v1) | 2025-04-18 | 逐段校正权重，延后约束可判时可重分配剩余粒子预算；3+2+2=7 | 深入完成 | 整合：`INFER-DECODE` [Ch44 L282](../../../../books/part-05-inference-system/44-decode.md#L282)，[独立写后复核](../_sources/daily-20250419/INDEPENDENT.md#373-ch44-实际写后通过) |
| [#406 Regist3R v1](https://arxiv.org/html/2504.12356v1) | 2025-04-18 | 上一视图的点图和 confidence 成为下一次配准的状态；2+2+2=6 | 标准完成 | 仅报告：静态批次的状态接口与漂移，不声称动态世界状态 |
| [#169 VLMGuard-R1 v1](https://arxiv.org/html/2504.12661v1) | 2025-04-18 | 防御性输入判定与下游模型分责，正常效用未同向；2+2+2=6 | 标准完成 | 仅报告：Ch66 分验正常效用和拒绝，不据此认证防护 |
| [#174 ACoRN v1](https://arxiv.org/html/2504.12673v1) | 2025-04-18 | 按不同噪声训练查询导向的证据压缩，定点测答串保留；2+2+2=6 | 标准完成 | 仅报告：Ch76 已分原文支持和压缩状态 |
| [#257 MLRBench v1](https://arxiv.org/html/2504.12845v1) | 2025-04-18 | 以相对无干扰基线的退化定义七语任务的有效长度；2+2+2=6 | 标准完成 | 仅报告：Ch22 已分容量与任务有效长度 |
| [#350 Conflicting Evidence v1](https://arxiv.org/html/2504.13079v1) | 2025-04-18 | 在多有效答案中分开测支持失衡与错误材料的影响；2+2+2=6 | 标准完成 | 仅报告：不从多数证据或聚合投票取得真值 |
| [#370 FreshStack v1](https://arxiv.org/html/2504.13128v1) | 2025-04-18 | 分开参考内容辅助建池、判定分母及在线检索；2+2+2=6 | 标准完成 | 仅报告：Ch66 已约束评价人口与参考依据 |
| [#372 EBRM v1](https://arxiv.org/html/2504.13134v1) | 2025-04-18 | 冻结奖励模型，以中间表示训练条件能量模型，推理再迭代求分；2+2+2=6 | 标准完成 | 仅报告：Ch31 分奖励代理、估计和行为回归 |
| [#391 REVERSE v1](https://arxiv.org/html/2504.13169v1) | 2025-04-18 | 用学得的 span 不确定信号触发未提交片段的重采样；2+2+2=6 | 标准完成 | 仅报告：Ch44 已有预算和回退分责 |
| [#395 MIRAS v1](https://arxiv.org/html/2504.13173v1) | 2025-04-18 | 分解记忆、写入目标、保留约束及在线规则并做有界对照；3+2+2=7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 test-time memory](../../../../books/part-02-model/22-long-context.md#将写入变成学习过程test-time-memory-的目标与生命周期) |
| [#17 RAG Fairness v1](https://arxiv.org/html/2504.12323v1) | 2025-04-18 | 检索来源、检索器及读者组合对正常效用和偏差代理存在双向影响；2+2+2=6 | 标准完成 | 仅报告：具体组合的反侧，不为阈值或筛选方法签普适性 |
| [#29 Detecting Modification of Black-Box LLMs v1](https://arxiv.org/html/2504.12335v1) | 2025-04-18 | 以受控输出分布比较作防御回归预警；2+2+2=6 | 标准完成 | 仅报告：Ch66 区分测量、对象身份和原因，不作认证 |
| [#43 Hidden MoE Collaboration v1](https://arxiv.org/html/2504.12359v1) | 2025-04-18 | 从句级联合路由统计生成静态 expert 裁剪掩码；2+2+2=6 | 标准完成 | 仅报告：Ch21 已分共选统计、执行与因果互补 |
| [#46 DMM v1](https://arxiv.org/html/2504.12364v1) | 2025-04-18 | 多风格 teacher 共同训练单一 student，增量蒸馏保旧风格；2+2+2=6 | 标准完成 | 仅报告：[Ch24 L1515](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1515) 已分多 teacher、权重串扰和代价 |
| [#80 D2FT v1](https://arxiv.org/html/2504.12471v1) | 2025-04-18 | 分片与微批组合区分参与前向和实际更新；2+2+2=6 | 标准完成 | 仅报告：Ch36 的分片、梯度与通信账不变 |
| [#105 Knowledge Update Playground v1](https://arxiv.org/html/2504.12523v1) | 2025-04-18 | 基座自产实体片段作旧知识代理，直接识别与间接更新出现反侧；2+2+2=6 | 标准完成 | 仅报告：Ch28/76 分旧知识回归、证据采用与真实检索 |
| [#136 Prior Distribution v1](https://arxiv.org/html/2504.12585v1) | 2025-04-18 | 以答案隔离和 LoRA 行为干预区分探针相关与真正答题变化；2+2+2=6 | 标准完成 | 仅报告：Ch66 已分读出权限及行为回归 |
| [#162 Hierarchical Synthetic Data v1](https://arxiv.org/html/2504.12637v1) | 2025-04-18 | 分层造题与位置课程共同扩有效上下文，最长阶段仍有退步；2+2+2=6 | 标准完成 | 仅报告：Ch22 分位置支持与真实长任务 |

## 4. 证据与知识整合

[作者详细证据](../_sources/daily-20250419/EVIDENCE.md)、[主协调独立回执](../_sources/daily-20250419/INDEPENDENT.md)、[Zeno 第二批七项](../_sources/daily-20250419/INDEPENDENT_SECOND_B.md)及 [Feynman 第二批前八项](../_sources/daily-20250419/INDEPENDENT_BATCH2_A.md)各限实际覆盖范围；未据分项复核宣布整日通过。

### [#23 Speculative Thinking v1](https://arxiv.org/html/2504.12329v1)

§3/Fig.4 用段落结构与反思/验证信号触发较大模型重写或续写，不是逐 token 验收目标分布。Table 2 区分准确、干预率、输出长度和估算速度；§4.3 的 7B/32B 同词表人口不等 1.5B 多项结果。保两模型驻留、上下文同步、同族缓存及提示敏感性；未测实际服务 p95。

### [#76 Default MoE v1](https://arxiv.org/html/2504.12463v1)

Eq.10 用实际路由到该专家的输出更新 EMA；Eq.11 中未选专家的常量向量也参与前向加权，不只是对反传补项。它给 router 一个代理信号，不替未执行专家算该 token 的梯度，选择偏差和梯度权重也不由均值抵消保证。App A.1/Fig.11 比只补反传；§4.4/Table 2 的单卡吞吐有小幅退步，较稀疏 32 专家配置还有更晚受益及 EMA 调参。FineWeb/Edu 的正文与图注标法不统一。[Ch21 L582](../../../../books/part-02-model/21-moe.md#L582)只采用「不增加实际 expert dispatch 的前向代理反馈」及上述适用边界；[独立写后复核](../_sources/daily-20250419/INDEPENDENT.md#default-moech21-实际写后通过)已核该段与两肩，未验收全章其他并行改动。

### [#87 Pre-training Indicators v1](https://arxiv.org/html/2504.12491v1)

50 个同为 1B 的训练变体以模型为单位 60/40 切分，再构成 pair，20 次随机重分。Table 2 中组合代理改善 CMS、CBQA，RAG 接近最佳单代理；Fig.4 性能接近的一组仍接近随机。不把同族固定规模的反例当通用 pretrain 或 scaling-law 否定。

### [#106 MOM v1](https://arxiv.org/html/2504.12526v1)

§3/Algorithm 1 用逐层 mini-sequences 降 MLP 暂态峰值、配合 CPU offload，并安排 decode 时的 KV 恢复。A100 80GB/BF16 的 Fig.6 是 fit/OOM，不是质量；原文 Llama 型号冲突仍未由 checkpoint ID 解决。Table 2 固定生成 200 token，48–112K 的 MOM 稍慢，144K 的基线只做 prefill；logit/needle 是局部核对。

### [#286 ICL Dynamics v1](https://arxiv.org/html/2504.12916v1)

§§2–4 的闭式分析限零均值高斯线性回归、任务与协方差可共同对角化、连续时间与随机性平均；学习时标随特征值平方的倒数。非线性 attention-only 和模块算术只复用谱秩/子空间诊断，不复用相同闭式解。

### [#310 Tilus v1](https://arxiv.org/html/2504.12984v1)

§§3–7 支持非标准窄位宽存放、跨字节加载、转换和既有算术指令分工。§8 的量化 matmul 对照按支持位宽和形状，端到端另看集成 vLLM 的不同模型与配置（主要 L40S 48GiB），不拿算子倍率作 serving 倍率。Ch49 已解释紧码、转换和实际消费者的分责。

### [#336 NoisyRollout v1](https://arxiv.org/html/2504.13055v1)

混干净与适中扰动的轨迹探索，反传统一以干净观察。Fig.4/Table 2 同样本总 12 vs 6+6；提高温度也会改变早期多样性，但结果不同。§3.4 的按原各自观察更新未见明显收益，裁剪或旋转可丢掉验证所需信息；同 rollout 数不等全费。

### [#382 MIB v1](https://arxiv.org/html/2504.13151v1)

§3/Table 2 是反事实消融下小电路能否保行为，§4/Table 3 是交换干预检验给定高层变量。精确逐边 patch 的优势不跨模型；DAS 有高层监督，简单隐藏维度多数不输 SAE，均有例外。App A 只在 InterpBench 一支有电路真值；变量对齐不能认证完整图。Ch66 已分别验解释和干预。

### [#387 CLIMB v1](https://arxiv.org/html/2504.13161v1)

聚类后抽样配比并训练小代理，用实测更新下一轮，并非语义聚类天然得到最优配方。Table 1 的 40B 同基续训检验配比，Table 2 的 400B 跨配方比较不能只归因权重搜索；App A.6 的小代理结果也限校准任务和已测尺度。聚类、搜索和实训全部计费。

### [#393 Sleep-time Compute v1](https://arxiv.org/html/2504.13171v1)

只看上下文就先生成派生文本，收到问题再使用。Fig.9 的 online token 价格权重假定为 10 倍，Fig.10 的可预测性用另一模型对已知问题事后打分；不是预先知道真实问题或证明净 GPU 节省。现 Ch77 已分写时成本交点、未来问题所需细节丢失与原文回读。

### [Gemini 2.5 Flash preview](https://developers.googleblog.com/en/start-building-with-gemini-25-flash/)

以当日 `gemini-2.5-flash-preview-04-17` 的发布约束为依据：0 关闭，0–24,576 是可设 thinking token 上限，实际可能低于 cap。价格、实际用量和尾延迟不是同字段，图表也不能把代际改进全归于思考；不套后续 GA 配置。

### [#655 ReTool v2](https://arxiv.org/html/2504.11536v2)

当窗只保 Table 1 新脚注所揭示的评价边界：text-based RL 也有 text cold-start，Cold-start-only 推理也有解释器。40.9% 和主结果以及反馈 mask 在 [v1](https://arxiv.org/html/2504.11536v1) 已存在；32 次评估估 pass@1，步数不等整个工具 rollout 的成本。原发布仍归 04-18 日报。

### [#480 Fleet of Agents v2](https://arxiv.org/html/2405.06691v2)

v1 已有粒子式筛选，v2 §4.3 加 GPT-3.5 的 50 道模拟 WebShop（按商品属性匹配计分及美元），与其它主要用 GPT-4 的实验分开。§6 比 no selection、全选同一最高值和重采样；不保多样可较省却降低成功率。该模拟不验证真实授权，也不与 #297 有验真后的重试对照混用。

### [#497 ToolSandbox v2](https://arxiv.org/html/2408.04682v2)

有状态工具、模拟用户、里程碑在 v1 已有。v2 App D.1/Table 9 比较四模型的最小提示与 ReAct，GPT-4o 73.0→73.6，Sonnet 63.8→63.7，方向不一致而所测排序不变。模拟用户、人群与工具接口不能混换，不由此断言 harness 不改变排名。

### [#503 DisBack v3](https://arxiv.org/html/2408.15991v3)

App A/B 扩公开视觉任务，App H/Fig.14 补同时可有局部纹理、缺正确轮廓或背景的失败；训练仍有 teacher、辅助估计和 student 工作，生成一步不等制备免费。不把小样例归因推测升格成架构定律。

### [#522 Attention-Gate v3](https://arxiv.org/html/2410.12876v3)

v2 已有学习式 eviction。v3 §3.6 展开 gate 的额外算术与删后的 attention，App A.2/Table 5 补 Mistral-7B 的局部反侧；训练来源不匹配只是作者解释。理论 FLOPs、峰值内存和真实时延分别判断。

### [#540 InferMax v3](https://arxiv.org/html/2411.07447v3)

[v2 §3/Algorithm 1 与 §4](https://arxiv.org/html/2411.07447v2#S3) 已有 batching、排队、KV/phase 约束，以及不同竞争条件和短请求选择性驱逐的分析。[v3 §6/Fig.16](https://arxiv.org/html/2411.07447v3#S6) 的新增实例是在运行中的 decode 里先执行长请求，显存不够优先驱逐短请求，以在线 histogram 估输出长度来预留容量。Azure 一小时 trace（19.7K requests）、Llama-3-70B、四 A100、`C=16384`、`KV budget=100K` 时，真实 vLLM-Sys 工作负载完成时间约 7K→6K 秒；只有最左约 5K 秒的无限内存上界来自估计，不与 §4 的仿真混用。变长时预留可能错估，低估会再引入驱逐与重算，高估会推迟开工；结果不给每类请求的 TPOT 或线上 SLO。仅报告：Ch56 已分排队、短长请求、预测和重算费用。

### [#618 GPG v2](https://arxiv.org/html/2504.02546v2)

§3.3 加视觉对照；App A Eqs.9–17 在每 rank 原样本数相等、无效梯度为零的假设下，同一梯度和除以原总样本数 B 或有效总样本数 S，前者等后者乘 S/B。不误写为逐 rank 有效均值，也不推出过滤、方差归一、不同 optimizer 下的通用收益。

### [#644 CameraBench v2](https://arxiv.org/html/2504.10090v2)

Table 1 的 Task (6) 五选列纠正 GPT-4o 0.280→0.444、GPT-4.5-preview 0.280→0.551、o1 0.290→0.646；其它分数列未变，随机值仍 0.200。v2 不再重复旧的近随机与倍数比较，但未解释是否重新执行；这只纠正该报告的测量和解读。

### [#10 Data Metabolism v1](https://arxiv.org/html/2504.12316v1)

§5.2 从已有 master 用新数据和旧训练数据的 5–20% 做增量验证，目标能力改善且整体保持才进入全训；随后比较只用新数据与降低相关旧数据份额。§6/Table 4 三类任务汇总为完整配方 69.1、去 answer-quality filtering 67.7；不能证明增量试验能预测全训收益或固定比例普适。Ch27 已分 checkpoint、compute、替换份额和回归闸。04-18 取官方榜单公开日，不取 04-10 投稿或 04-28 会期。

### [#229 Lossless Token Pruning v1](https://arxiv.org/html/2504.12778v1)

§3 Eqs.2–4 在固定投影且负内积截零的 ColBERTP 中，只要被删向量不能在任一 query 方向抬高逐 token positive MaxSim，分数就不变；不要求并列最大项保留同一身份。缩维 LP、范数近似和重训是另一层。§6.2/Table 1 的 similarity 正则 `α=0.8`、LP 阈值 `0.7` 行保 **32%**，dev-small/DL19/DL20 为 39.7/73.8/73.3，对 ColBERTv2 rerank 的 40.0/74.4/75.6；正文约 40% 和 DL19 74.8 与该行冲突，不拼核范数行。附带分布外反退；不当成原索引等排序或生产加速。仅报告：Ch76 的索引与评分合同不变。

### [#297 Retrials v1](https://arxiv.org/html/2504.12951v1)

§§3.2–4 先覆盖样本、只重试未解题，在相同预算规则下测试文字反馈是否值得付费；arXiv 的文字重叠标记不是撤回，也不同于 FoA 的粒子式选择。HotpotQA 用离线 gold 的 EM 验真，不能直接上线。美元与尝试次数不互换，温度 sweep 只测 Game of 24；App B/Fig.4 的 Llama-3.3-70B HotpotQA 中 ToT 略胜 CoT。仅报告：Ch80 已分验真、重试与反馈内容三者。

### [#373 Sequential Monte Carlo v1](https://arxiv.org/html/2504.13139v1)

§§2、3.2、App E.1：便宜 parser 条件构造 proposal，每个扩展段按其中间目标校正权重；所需信息可得时（如 `FROM` 后核表列）才把延后约束计入权重，可在终点前重分配尚未花掉的预算。有限粒子会丢分支，合法 SQL 不等执行正确。App A.2/Table 6 的 Spider（Llama 3.1 8B Instruct）Full SMC 10/50 粒子为 0.620/0.622，50 粒子 Full IS 为 0.626；`0.285→0.292` 是 DS-1000 列。后验加权准确率的 bootstrap 区间重叠，App A.4 局部约束检查不等全链生成费用。[Ch44 L282](../../../../books/part-05-inference-system/44-decode.md#L282)只整合约束可判时的预算重分配，已通过[独立写后复核](../_sources/daily-20250419/INDEPENDENT.md#373-ch44-实际写后通过)。

### [#406 Regist3R v1](https://arxiv.org/html/2504.12356v1)

§§3.1/3.3.2/3.4 将上一视图的 pointmap 和 confidence 一起传给下一次配准；无序批次仍先算相似度、建树和用 DUSt3R 初始化，`N−1` 只计树上配准前向。DTU Table 1（49 views）报 7.137 秒，相对 DUSt3R 的 120.671 秒更短，相对 Fast3R 的 2.050 秒更长，且 RRA@5 和 Acc 距离落后 DUSt3R。Table 5 的 `w/o AR` 是同模型把 confidence 填 1，不识别训练因果。仅报告：Ch23 已分参考坐标与消费者，静态批处理不证动态状态或流式 SLA。

### [#169 VLMGuard-R1 v1](https://arxiv.org/html/2504.12661v1)

仅取防御性输入层的职责、正常效用和费用。Table 2 的 VLGuard-Safe 上，配同一下游模型比较，InternVL2.5-38B 93→94、LLaVA-7B 85→83、Qwen2-VL-72B 97.5→96.5，效用并非同方向。§3.4/Fig.5 用 4×A100、72B、100 prompts 测平均响应时间，非生产尾延迟。仅报告：按 Ch66 分验正常效用与拒绝；输入层判断不授权真实动作，也不据此认证防护。

### [#174 ACoRN v1](https://arxiv.org/html/2504.12673v1)

§III 按无关内容与事实错误分别构造噪声，用支持代理训练查询导向压缩。Table III 的 T5-Large/NQ 对 RECOMP，PAR 0.4966→0.6425，只数压缩后保留答案字串，不证明事实支持或多跳证据完整；离线样本保证至少一份证据，不能换成线上未知人口。仅报告：Ch76 区分原文与压缩状态，生成、压缩和后续推理均计费。

### [#257 MLRBench v1](https://arxiv.org/html/2504.12845v1)

Table 1 用七语合成任务及离散长度点，以相对无干扰基线下降不超过 30% 定有效长度 ECW。受测 prompt-only 的 CoT/Fewshot 最佳为 16K，加入受测检索器后可到 32K，既非绝对准确率门槛，也非模型容量上限或线上截断配置；未测同题混多语。仅报告：Ch22 已分容量、任务与有效长度。

### [#350 Conflicting Evidence v1](https://arxiv.org/html/2504.13079v1)

§§5–6 区分问题多义、有效答案的支持失衡和外部错误材料。§6.2 的 200 个双答案问题不加噪，一个有效答案仍可能只获一份支持；计分要求答案集合不缺不多，不能当 recall。§6.3 噪声加大时所提法也退，额外代理与调用未配平总费用。仅报告：Ch76 按来源核支持，不把多数或投票当真值。

### [#370 FreshStack v1](https://arxiv.org/html/2504.13128v1)

§§3.4–3.5 的参考答案或 nugget 辅助 oracle 只构造待判池，不是部署时可用的 query 输入；未入池不等不相关。Table 4 与 Fig.3 中 BM25 加 rerank 在五主题均改善，dense 的 Laravel/Angular 切片有回落，不宜给所有检索器同方向结论。仅报告：Ch66 已分题级支持、判定人口和评价分母，本测试不证明无污染。

### [#372 EBRM v1](https://arxiv.org/html/2504.13134v1)

§4 冻结基础 RM，读中间表示训练条件能量函数，推理时最多 50 步提炼分，不能称免训练或零推理成本。RewardBench 的 chat 78.21 对 base 81.01，chat-hard 35.53 对 31.03；不以分布宽度代已校准置信，也不以榜分当真实策略收益。仅报告：Ch31 已分偏好、估计和行为回归。

### [#391 REVERSE v1](https://arxiv.org/html/2504.13169v1)

§§3.2–3.3 训练 span 的不确定标记，解码才按阈值回退未提交 span 并受最大尝试数约束；同模型自评分不是独立视觉证据。Table 5 加重采样后 Cover 53.2→51.0、CHAIR 7.2→6.0，覆盖与幻觉有相反变化。不把作者数值推广为通用阈；重采样另付费用。仅报告：Ch44 的预算和回退分责足以承载。

### [#395 MIRAS v1](https://arxiv.org/html/2504.13173v1)

§§4–6 将记忆对象、写入目标、保留约束和在线规则分开；非线性小批共享上一块状态是近似，不等原逐 token 递推的精确并行。Table 2 的 760M Wiki PPL：纯 Moneta/Yaad/Memora 为 21.18/20.99/22.28，均不优于混合 Gated DeltaNet-H2 的 19.88；不能把带 attention 的结果归给纯分支，§6.4 的 p sweep 也非单调。已有覆盖：Ch22 已写 MIRAS 四轴与非线性更新的算子边界。

### [#17 RAG Fairness v1](https://arxiv.org/html/2504.12323v1)

CrowS-Pairs 选取的 1,000 条测刻板印象同意率，CRAG 另测任务效用。WebPage/BM25 对无检索时 Llama3-8B overall 0.059→0.152，70B 0.059→0.033；70B 用 INT4，差额不能只归规模。FairFT 用 reader 的回答分布训练 retriever，FairFilter 在已检索文档上筛选。[完整 v1 PDF Table 6](https://arxiv.org/pdf/2504.12323v1#page=7) 中 Mistral/WebPage/Contriever 加筛选反而 0.396→0.426，utility 同为 0.197。仅报告：Ch76/66 已分候选、证据与效用，不让单一代理代公平判断。

### [#29 Detecting Modification of Black-Box LLMs v1](https://arxiv.org/html/2504.12335v1)

只采用防御性的输出回归检查。§§4–5/Tables 7–8 的 K–S 结果在 11,000 条同模型切样与 22,000 条选定模型对上分别得出，不能作为同预算下的灵敏度或误报率；特征、样本量及多重比较会影响读数。拒绝只说明测量分布不相容，不能区分权重、模板、采样或流量；未拒绝不证等价。仅报告：Ch66 已分测试对象和测量协议，不当成身份认证。

### [#43 Hidden MoE Collaboration v1](https://arxiv.org/html/2504.12359v1)

§§3–5 聚合句内多 token 的路由权重，拟合稀疏字典，再按贡献移除原子并更新静态 expert 掩码。句级联合统计不等于同 token 共选或因果互补。Table 1 的 DeepSeek 同 25% 裁剪，CAEP 六项均值 0.612 高于 GEM 0.5870，但 WinoGrande 为 0.635 对 0.649；另一个 Phi 跨域结果不拼同一对照。采集、拟合、重写和回归均计费，不证同延迟。仅报告：Ch21 的裁剪与执行验收不变。

### [#46 DMM v1](https://arxiv.org/html/2504.12364v1)

§§3.3–3.5 用风格身份配对 teacher，通过风格 embedding 调制单 student UNet，不在推理时换入 teacher 权重。Table 2 同一个四风格 checkpoint 接续到八风格，冻结旧合并模型约束后，旧风格的 student/teacher 对角 FID 由 21.0/23.9/26.7/18.5 变为 9.7/9.8/9.6/9.8；新风格第 5、7 项略退。只验证同风格提示下的分布，不证明任意提示保真；teacher、图像生成和训练仍付费。[Ch24 L1515](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1515) 已分多 teacher 选择、共享权重串扰与代价，仅报告。

### [#80 D2FT v1](https://arxiv.org/html/2504.12471v1)

§§II–IV 在 ViT-small 把 attention head 与 FFN 子块组成 subnet，以设备预算和贡献估计为微批选 full/forward-only/shortcut；LoRA 与相应 QKV 共置，冻结参数不代表相关反传可省。[v1 PDF Table IX](https://arxiv.org/pdf/2504.12471v1)（Forward-Pass effectiveness；§IV-E 正文误引 X）中，Stanford Cars 每 subnet 固定一个 full、将 forward-only 从 0 增至 4，top-1 77.2→79.2%，归一估算成本 20→52%。Table X 则是两级调度对照。单 subnet 估计不等多机步时。仅报告：Ch36 保分片语义、计算及通信分账。

### [#105 Knowledge Update Playground v1](https://arxiv.org/html/2504.12523v1)

§§3–5 用基座自产实体描述作 CPT 的旧知识代理，推理再回忆；不是外部真值。Table 7 间接任务不明示实体，且 CPT 分支另接受约 4.2K 直接 QA 的 SFT。LLaMA/Mistral 的该法，新事实蕴含率为 0.8%/1.8%，旧事实为 83.2%/78.5%；即使提供真值段落的检索 oracle，旧事实仍为 25.5%。这是输出蕴含，不是检索命中率。仅报告：Ch28/76 已分训练回归与证据采用。

### [#136 Prior Distribution v1](https://arxiv.org/html/2504.12585v1)

§§3.3–4.3 把未获真实输入时的提示读数作为先验代理，logit-lens 给秩相关；随机拆分的探针高分在按答案隔离后三项生成任务跌至近零。Counting 验证的 Table 1 是原始 11.5%、跨层 LoRA 37.5%、择优单层 LoRA 72.3%；Appendix C 明示在 attention/MLP 用 LoRA，跨层并非全参数微调。带监督的行为干预也可能教入新能力，择优层位不是预注册或通用定位。仅报告：Ch66 分探针、监督权限和实际行为。

### [#162 Hierarchical Synthetic Data v1](https://arxiv.org/html/2504.12637v1)

§§3.2、4.1–4.4 让局部文档链、跨文档取题和旧文档重访配合分阶段 RoPE/SFT；数据、位置设置和长度同变。Table 7 两文档的 180K 实验 59.45 对 58.51 不能给 1M 阶段单因素归因；Table 1 约 100K 输入的 InfiniteBench，180K→1M checkpoint 为 59.45→54.80，Table 2 的 1M LongBench 46.42 也低于基座 48.11。两表裁去代码任务，不拼 RULER，额外 52.5h 续训计费。仅报告：Ch22 已分可达位置、数据课程和真实任务验证。

## 5. 缺口与下一步

**本窗终态保留项**：仅限定实际已查范围；不用于正面证据，不进入 Books，不支持无遗漏或性能、安全保证。取得下列原件才定点重开：

- **#100 AdaVid**：同核心作者页在窗内已可证公开，窗前可见性不明。需能绑定 `ca348da` 的同期可读页面/PDF、作者发布或部署时间记录；不先评分、不移日期。
- **FAIR #401/#402 与历史目录**：[官网合发、arXiv v1 公开与两份同核心 PDF](../_sources/daily-20250419/SOURCES.md#seed-分页与-fair-具名补件)分别已核；需同期同核公开正文、官方公开时间或有实质差额的固定版本才重开对应子项。逐日目录须实际带目标日字段的历史页；不重核官帖。
- **分类原榜**：[CS 主题覆盖及 12 类交叉](../_sources/daily-20250419/SOURCES.md#分类公告)不等各单类独立原榜全覆盖。LG 余 67 个须有 04-18 分页实档；其它缺页须有含 04-18 公告块的原片，或能证 CS 漏出且可定日的具名材料。
- **机构历史目录**：[Google Research Pubs、Z.ai、ERNIE、MiniMax](../_sources/daily-20250419/SOURCES.md#机构原件与限制)分别须带 04-18 日期的论文页/技术列表，或具名的当窗作者原稿；MiMo 只等首代本窗可定日的官方发布原件。已核 Google Blog、Seed 可见目录等既有切片不重开。
- **OpenReview**：[触发原件记录](../_sources/daily-20250419/SOURCES.md#实际触发的-openreview)只在拿到 #74/#108 的具名历史 forum、明确公开权限的 notes 或有日期的同核 PDF，或 #10 的同期会前同稿时重开；不重试验证页。**混元**按用户暂停，只有用户恢复授权才开。

## 6. 复核

复核者：[主线程 Codex](../_sources/daily-20250419/INDEPENDENT.md)、[Zeno](../_sources/daily-20250419/INDEPENDENT_SECOND_B.md)与 [Feynman](../_sources/daily-20250419/INDEPENDENT_BATCH2_A.md)，均为对应范围的非作者。

结论：通过

主会话作为本报告非作者，回读 §2 原榜、具名入口及停止边界，按已签分项复算 §3 的 40 行与 §4 的 40 个原件标题逐项同名、同 URL、同序，日期均属北京时间 04-18。实际统计为 32 新、8 修订；修正了把首批一条修订混入批次数的摘要，候选和日期未变。实查 #540 的 v3 对照、#618 全局分母、#644 三格表值两侧、#76 Ch21 与 #373 Ch44 的实际 Books 写后。带修订、明显反证、早稿或安全信号的排除依分项核对；另核五个不同主题的 New 排除及首批训练成本、教程、重复基准、撤回、同核早稿样本。该范围不是全榜逐项判断。MiMo 只保缺本窗可定日原件的停点，不将晚建仓视为缺席证明；其余真实外部限制作 §5 定点重开，不再有当窗可执行待办。V3 和 `git diff --check HEAD` 通过；校验器不代替本独立判断。
