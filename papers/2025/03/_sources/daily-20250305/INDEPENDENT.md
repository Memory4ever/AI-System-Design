# 2025-03-05 Daily：独立复核

复核者：Codex（非作者；报告作者 Feynman）。窗口：北京时间 2025-03-04 自然日。对照[日报](../../05/README.md)和[作者找源记录](DISCOVERY.md)。仅修改本回执；No Catchup、混元停查，不绕过访问限制。**阶段性回执，不是全日签收。**

## 首批准入校准

独立重读以下七份精确 v1 的完整题摘、版本/公告线索，并逐项向 DataCite 取精确 DOI；七项均为 `arxiv.content`、`findable`。按 [2025-01-06 官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，这七个 v1 均落在周五至周一的 EST 提交批次，最早可于周一 20:00 EST 公告，即 `2025-03-04T01:00:00Z`。精确 DOI 的 `registered` 给出上界而非实际公开时刻；每个区间整体落在北京时间 03-04（北京时间 09:00 至各自 13 点时段）。不据此断言全球最早正文，也不将五月/八月修订混入。

| 精确版本 | v1 提交 UTC | 03-04 登记上界 UTC | 独立准入判定 |
| --- | --- | --- | --- |
| [DuoDecoding](https://arxiv.org/abs/2503.00784v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.00784) | 03-02 08:27:48 | 05:05:08.000 | 收，6。把串行草稿开销改成 CPU draft / GPU verify 的重叠、硬件相关预算与多序列草稿问题；待区分 TTFT 与解码倍数各自基线。 |
| [Liger](https://arxiv.org/abs/2503.01496v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.01496) | 03-03 13:08:00 | 05:24:34.000 | 收，6。用预训练 K 权重初始化 gate 与层内混合是具体迁移设计；纯递归常量状态不自动适用于带窗口的混合分支。 |
| [RSQ](https://arxiv.org/abs/2503.01820v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.01820) | 03-03 18:46:33 | 05:33:16.000 | 收，5。新变量是 token 重要度改变 GPTQ 校准的二阶统计，而非部署时 token 选择。待核旋转单独对照；不是 TensorRT-LLM 特有机制。 |
| [Four Habits](https://arxiv.org/abs/2503.01307v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.01307) | 03-03 08:46:22 | 05:19:31.000 | 收，7，深入。Llama 同族行为启动对照值得读；跨底座 Qwen/Llama 对比不能单独识别原因，“正确答案不重要”须限于相关实验。 |
| [Difix3D+](https://arxiv.org/abs/2503.01774v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.01774) | 03-03 17:58:33 | 05:32:01.000 | 多模态范围边缘，维持排除：承认扩散去伪影、伪视角重监督与回填这一真实机制；增量服务静态场景重建与渲染，尚不改变基础生成范式或交互世界模型的判断。不是把所有 3D 论文排除。 |
| [Word Form Matters](https://arxiv.org/abs/2503.01714v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.01714) | 03-03 16:31:45 | 05:30:24.000 | 模型机制边缘，首批暂维持排除：受控字序破坏、重构量尺、特定头的模式是实证，不是“仅主题相关”；须定点区分注意力图样与控制分词后的因果机制，不能因任务小排除可能的反证。 |
| [LiteGS](https://arxiv.org/abs/2503.01199v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.01199) | 03-03 05:52:02 | 05:16:27.000 | 系统范围边缘，维持排除：静态 splatting 专用算子/双 API 加速，不改变目前 foundation 模型训练、编译或执行判断。以 v1 为准，不用 DOI 当前可变题名追溯。 |

分层抽检为 arXiv 的静态重建先验、局部语言表征和专用图形执行各 1 项；另有按需 release、安全/修订、扩展候选及其余主题排除待复核。不是对 209 个 DOI 或月榜的全量判定。

## 官方日榜和日期

- [官方月榜](https://arxiv.org/list/cs.CL/2025-03?skip=0&show=50) 直接请求 200，页头只有 2025 年 3 月；[recent](https://arxiv.org/list/cs.CL/recent) 直接请求 200，只返回运行时的近期公告；[03-03 路径](https://arxiv.org/list/cs.CL/2025-03-03)与 [03-04 路径](https://arxiv.org/list/cs.CL/2025-03-04)均返回 400，不是零命中。未抓 Catchup。历史目标是 **03-03 美东晚公告**，对应 **03-04 北京自然日**；如找到同期官方存档，要核榜头日期口径、New/Cross/Replacement 与具体 ID，不能把美东 03-04 晚榜归给本窗。
- 已检查作者实际范围：四组 DataCite 时间+主题查询报告各 1 页读完；12 分类月榜仅作有界标题补检，HF 推荐只作线索；范围原则正确。登记筛选不能找回较晚登记的本窗事件或旧 DOI 的替换，`2503.01860` 也不是实际公告边界。直接历史日榜未恢复，不能签逐日替换覆盖；首批明确落窗的单篇不受此缺口阻塞。

### 后续恢复：官方 cs.LG 日榜

- 已打开 [Wayback 留存的 arXiv 官方 cs.LG 榜原件](https://web.archive.org/web/20250304091357/http://arxiv.org/list/cs.LG/new)，200，快照 UTC 03-04 09:13:57，实际返回榜头 **Tuesday, 4 March 2025**，New 194/194、Cross 134/134、Replacement 340/340（栏目行数，不是候选数）。这个榜头是周二列表/邮件日期，吻合周一美东晚公告在北京周二；不以快照时刻替代公告时刻。
- **日期改判转作者**：Self-Calibration `2503.00031` 是 New [4]；KVCrush `2503.00022` 是 Cross [195]（主类 cs.CL）；Adaptive IPI `2503.00061` 是 Cross [198]（主类 cs.CR）。三个 v1 均已在当窗官方榜拿到直接日期证据；Cross 不是再次计数的事件。原 DOI 下界跨日不再是三项的日期缺口。三者保留独立机制/防守证据筛选，不因已经恢复榜头直接成为证据通过。
- 同一榜还印证 ReMDM [25]、PSA [34]、PipeOffload [136]、VC-PPO [151]、EliteKV [159]、RSQ [187]、STAR-Gen [281]、Liger [302]、Phi-4-Mini [318]、SEM-CTRL [324] 的当窗 arXiv 列榜。EAGLE-3 不在这份 cs.LG 快照，不因此改判；其精确 v1 日期组合有效。
- 邻近快照不混用：[cs.CV new](https://web.archive.org/web/20250304005515/http://arxiv.org/list/cs.CV/new) 的实际榜头是 Monday, 3 March，不是本窗；[cs.CL recent](https://web.archive.org/web/20250307191405/https://arxiv.org/list/cs.CL/recent) 仅取得 Fri, 7 Mar 的前 50 行。只签上述 cs.LG 快照身份和定点覆盖，不声称恢复 12 分类日榜或全量验收 668 行。

## 首批证据与 Books

以下是非作者对原文的必要复核；没有执行代码或复现实验。Books 建议不等于写入验收。

- **[DuoDecoding v1](https://arxiv.org/html/2503.00784v1)** §3.1–3.3、§4.1–4.4、Tables 1–3 / Figs. 3–4：两设备同读当前前缀，CPU 在 GPU 验证时并行起草；剩余候选的验证次序及首处分歧的纠正仍属于 verifier。单 A800、16 核 Xeon、GPU FP16、host Q5_K_M。Table 1 Llama2-7B 平均 2.61× 是相对普通 AR 的 TPS，§4.2 正文却给 2.57×；要么绑定表格并保留冲突，要么不写精确倍数。§4.3 的 TTFT 为传统投机约 83%，仍约为普通 AR 的 1.3–1.4×。Table 2 MT-Bench 静态 2 序列 102.30 TPS > 动态 101.67；不能写动态全胜。Fig. 4 是单轮 profiling，不保证不同 CPU、链路、并发下通信可忽略。Books：对照 [INFER-SPECULATIVE-DECODING，Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md) 的成本模型与异构 SpecStream 分支，若整合只补“独立 CPU drafter 与 GPU verifier 的相位重叠、预算由两支时间约束”，不可把异构验证或接受合同重写成新机制。
- **[Liger v1](https://arxiv.org/html/2503.01496v1)** §3.1–3.4、§4.1–4.4、Tables 2–4 / Fig. 4：K 投影初始化 gate，与复用 Q/V/O 和 LoRA 恢复分开；混合为层内固定窗口 softmax 与 gated recurrent 并行输出加权，默认窗口 64，状态上界仍包含该窗口和递归状态。约 0.02B 是迁移阶段的训练 tokens（50k Alpaca 样本两轮），不是原模型生产费用；约 93% 是所测评估相对底座的恢复率，不是通用 93% 任务准确率或不同模型都恢复到 93%。效率图仅单 A800 80GB、batch 16、1K–32K decode 长度。Books：比较 [MODEL-LONG-CONTEXT，Ch22 Hybrid 与迁移](../../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史)，层内窗口/压缩两路已有；独立增量是既有 K 权重转作 gate 初始化后用小预算恢复，不能用已有混合段替代该判断。建议只将后者作为窄整合候选。
- **[RSQ v1](https://arxiv.org/html/2503.01820v1)** §3.3、§4.2–4.3、§5.1–5.3、Tables 2–3 / App. C.5：在校准时缩放特征 `x_i` 为 `r_i x_i`，故二阶矩的该样本项乘 `r_i²`，不是运行态 attention mask，也没有改变 GPTQ 部署位宽。3-bit 三个底座的保旋转 QuaRot 对照支持重加权的增量；C.5 无旋转的最佳 `r_min` 从 0.005 变 0.1（作者所测 PPL），说明强度与旋转绑定，不能将整套提升归于单旋转或固定权重参数。相同 4K 校准下 Banking77 58.60 vs QuaRot 62.40；不称全项提升。Books：ROADMAP 明确 [INFER-TENSORRT-LLM，Ch49「量化为什么不自动带来加速」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) 承担通用校准，不等于 TensorRT 后端实现。Ch49 已有不同任务下 attention 重权激活的剪枝例；若补，仅补 AR PTQ 的样本权重与旋转联动，不重复已有布局/质量验收原则。
- **[Four Habits v1](https://arxiv.org/html/2503.01307v1)** §3.1–3.5、§4、Figs. 2–6 及 App. A–E 对应训练/指标：同 Countdown 的 Llama3.2-3B 与 Qwen2.5-3B 对比只作动机，主证据是固定底座内用不同示教行为 priming 后再做可验证 RL。空 CoT 和等长占位串不是有效行为示教；全行为的错误解轨迹在该对照可达相近后续结果。不要表述为答案正确性不重要、四行为各自必要、模型生成长链就是有效探索，或跨模型差异由单一原因造成。OpenWebMath 行为过滤是另一干预，不能拼为同一个消融。Books：建议唯一 owner [TRAIN-RLHF，Ch31](../../../../../books/part-04-training-system/31-rlhf.md)，因为新增判断是可验证奖励能否放大初始 policy 已可探索的行为，而非 SFT 损失本身；现有过程/结果与冷启动分工不能完全代替这个行为对照。可能整合需协调方落实并写后复核。
- **[Word Form Matters v1](https://arxiv.org/html/2503.01714v1)** §4、§6、§7.1–7.2 / Figs. 3–4、App. B：输入串扰动与上下文遮盖是干预，但头专门化的证据是 AttentionSelf 统计/热图，没有针对头的移除、替换或独立干预来建立这些头的必要性。维持不入：不是按样本大小关闭，也不把相关性包装成分词器或模型注意力的设计结论。

## 后续拟入选项：日期、证据、Books

另 11 篇 arXiv v1 已独立读取题摘、提交史，并取得 `arxiv.content/findable` 的同 DOI 登记 UTC 上界（依次见下表）。它们同样满足 `03-04 01:00:00Z ≤ registered < 03-04 16:00:00Z` 且最早公告同批次，均是北京时间 03-04 的 arXiv v1。UVA 的 v2 提交为 03-04 08:26:29Z、最早北京时间 03-05，不是本窗替换。下表的 Books 是当前必要范围判断；“建议整合”尚无本次实际书稿 diff，不能签写后复核。

| 精确版本 / 登记上界（03-04 UTC） | 必要证据边界 | Books 判断 |
| --- | --- | --- |
| [EAGLE-3](https://arxiv.org/html/2503.01840v1) / 05:33:46.000 | §3.1–3.2、Fig. 6：已验位置用 target 多层融合特征，尚未验的草稿步重用 drafter 自身状态和所采 token embedding，训练用 test steps 模拟这种输入；不再用 feature prediction loss。§4.2 Table 2 的同模型两次累加对照支持方向；§4.3 Table 3 是另协议的 vLLM、非树、链长 2，batch 56 仅 1.01×，不将其与最高 6.5× 拼成通用吞吐。 | **已有覆盖**：[INFER-SPECULATIVE-DECODING Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) 已有 feature loss、融合、自回馈与 target 绑定实质正文；“解决”应理解为缓解输入错配，不保证消灭 error accumulation。无需重复写 EAGLE-3。 |
| [PSA](https://arxiv.org/html/2503.00392v1) / 04:54:30.000 | §3–5、Figs. 5–6：分块递进以估算 mass 作停机，CPU→GPU 流水、跨层共享的块驻留与实际计算选中的 KV 是不同口径。A100 40GB/EPYC 7J13、PCIe Gen4；98% 是相对 full-vLLM 平均任务评价目标，不是逐条正确或长文本无损。2× 是 LWM-Text-7B 宽松 SLO 的结果，不是严格 SLO 或 Llama 同数值。 | 候选 [INFER-KV-CACHE Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)：只比较自适应预算、候选块驻留和资源调度三者相依的具体增量。 |
| [PipeOffload](https://arxiv.org/html/2503.01328v1) / 05:20:04.000 | §2–4、Table 1、§5.2–5.4：按生存期与调度选择卸载才可能非线性削峰；单 copy stream 排 offload/reload，F/B 间距须覆盖往返，host 容量和共享 PCIe 仍限制。12–19% 是已经启用该 PP 配置对 interleaved 1F1B + TP8/SP 的系统对照，不是同 PP 单开 offload 的加速；部分激活结果是调度计数估算。 | 候选 [TRAIN-PIPELINE-PARALLEL Ch38](../../../../../books/part-04-training-system/38-pipeline-parallel.md#1f1b缩短-activation-lifetime)，不把已有 1F1B 缩寿命当作已经覆盖按峰值选择卸载。 |
| [EliteKV](https://arxiv.org/html/2503.01586v1) / 05:26:59.000 | §3.1–3.2、§4、App. B：头间频率选择后，仅未旋转 K 分支与 V 共用 J-LRD latent，另存旋转支；75% 指 KV 表示大小，不是整机 HBM。作者需 H100 上训；从 25% 降至 12.5% 的更小 cache 需要更多训练/质量取舍，不能推广到无训 GQA 转换、其他模型族或端到端服务。 | 候选 [INFER-KV-CACHE Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，若整合只补“旋转子空间独立保留 + 其余 K/V 合并潜在缓存”的具体区别。 |
| [ReMDM](https://arxiv.org/html/2503.00307v1) / 04:52:13.000 | §3 Eq.8–9、§4、§5.1、Table 1：真值条件的构造保持指定单时刻边缘分布；有限 denoiser 不保证实际生成分布相同，零 remask 回到 MDLM。OWT 5k 样本/模型或 sampler；T=128 ReMDM MAUVE 0.057 < FB 0.064，T=1024 生成 PPL 28.6 > DFM 21.7；步数非墙钟/通用正确性。仅审文本/图像，不展开暂缓范围。 | [MULTIMODAL-GENERATIVE-PARADIGMS Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已写 remasking、修订收益反例与同预算比较；尚需区分“已有通用重掩码”与本篇“保边缘且带 remask 上界的构造”。 |
| [Large-Scale Data Selection](https://arxiv.org/html/2503.01807v1) / 05:32:54.000 | §3–5、Tables 1–3 / Figs. 1、3–4，App. C/E：固定选 10k、把池从 200k 换为 5.8M 是池规模实验；扩大选中数据量是另一实验，后者只比较 RDS+ 与随机。大池不跑 LESS（算力不足），不能称它在 5.8M 实测败于随机；平均优势不带到所有任务或任意新 query domain。 | 候选 [TRAIN-DATA Ch27](../../../../../books/part-04-training-system/27-data.md)，若要补，采用两条规模轴与平衡随机/筛选成本，另保 OOD query 对照，勿整合为通用 RDS+ recipe。 |
| [VC-PPO](https://arxiv.org/html/2503.01491v1) / 05:24:26.000 | §3.1–3.3、Alg. 1、§4 Tables 1–3：critic 先用终局回报监督预训练，再用不同的 actor λ/critic λ 分别算 advantage/拟合 target；同设 AIME 表 2 的 PPO 5.6、去 decoupled 29.4、完整 41.9 为 pass@1，不能混 pass@32 或与另一 16K 对照拼接。150 预训练步不单调压过 100；仅所测 Qwen 长 CoT，不证明 PPO 普遍失效或根因穷尽。 | 候选 [TRAIN-PPO Ch32](../../../../../books/part-04-training-system/32-ppo.md)：泛化 GAE bias–variance 已有；差额是 critic 初始误差与 actor/critic 两个 λ 的用途必须分开。 |
| [UVA](https://arxiv.org/html/2503.00200v1) / 04:49:21.000 | §III–V、§IX：联合视频/动作 latent 和两轻量 diffusion heads，action-only 路径可跳过视频 head；UVA-action 消融与 UniPi 等对比不同，不能把作者系统差额全归并行或全部归联合目标。真机多任务每任务 20 例；同色背景仍会失败，非闭环实时或安全认证。 | [MULTIMODAL-EMBODIED-VLA Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 已实质区分共享表示与异步分头提交；尚需确认联合 diffusion latent 的动作不经过视频解码这个具体例是否有必要另加。 |
| [STAR-Gen](https://arxiv.org/html/2503.01238v1) / 05:17:31.000 | §IV、§VI-C/D、Fig. 2–3、Table IV：BridgeV2 55 个变体、覆盖 13 个轴、885 次主实机评估；设计对照另 390 次，混加不宜称每模型样本。语义轴整体弱但非全无收益；扩大骨干对照中同时换 Llama/Qwen 及型号，不能归因于参数量。组合轴不由边际分数外推。 | 候选 [MULTIMODAL-EMBODIED-VLA Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，限受控变体/边际与组合泛化，不把某套 benchmark 等同于安全边界。 |
| [ToolRet](https://arxiv.org/html/2503.01763v1) / 05:31:43.000 | §3–6、§7.1 Fig. 6 与 §7.2：下游比较是 ToolBench 预标 oracle 工具集合 vs IR 检索给 agent 的集合；GPT-3.5/G1 的 pass rate 50.60、差 11.40 点是这一评价，不等通用执行成功、认证工具权限或所有损失仅来自漏召。工具描述、库与 query/标注资格影响归因。 | [AGENT-TOOL-CALLING Ch78](../../../../../books/part-07-agent/78-tool-calling.md) 已区分 catalog/tenant 检索与调用；评估差额候选是 oracle/ranked 集合及执行分责，不在 RAG 另写一份工具 owner。 |
| [SEM-CTRL](https://arxiv.org/html/2503.01804v1) / 05:32:50.000 | §3.2–3.4、§5.1–5.4/Table 4：完成解析且 tokenizer↔grammar terminal 一致、求解器正确以及规则完整时，只保证被编码的 formal validity；§3.3 的合法循环未达目标就是反例。MCTS 有预算、搜索失败与 task reward，不保证完成或找到解。o1-preview 无同表 wall time，不能从少 tokens 推净速。 | **已有覆盖**：[MODEL-SAMPLING Ch20「约束输出：合法前缀、完整序列与内容正确」](../../../../../books/part-02-model/20-sampling.md#约束输出合法前缀完整序列与内容正确) 已区分合法、预算完成、内容正确；ASG+MCTS 可仅作受限实现例，不重复写三分法，不把该原型当 SGLang 功能。 |

## 官方日榜恢复后的候选和修订

- **[KVCrush v1](https://arxiv.org/html/2503.00022v1)，建议收，2 + 1 + 2 = 5。** §III–IV、Table III：各头访问模式编码成二值描述，按相对锚点的 Hamming 距离分桶，使缓存淘汰不只按高注意力取舍；比较的是新增代表性预算与既有重要性选择的组合。LongBench 对 Mistral-7B-Instruct-v0.2 和 Llama-3-8B-Instruct、2048 cache slots；KVCrush* 搭配该任务上表现最好的基线，不能视作预先固定的 standalone policy。4× 是该表压缩比口径，不是整机 HBM；Fig. 8 的 page 实验与主 LongBench 表不同，不授 vLLM 生产实现、并发收益或原文 <0.5% 通用延迟承诺。建议 owner [INFER-KV-CACHE Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，只留“重要性与代表性不同预算”的备选，和 PSA 的运行时分块读取、EliteKV 的表示改写不是一件事。
- **[Self-Calibration v1](https://arxiv.org/html/2503.00031v1)，建议收，2 + 2 + 2 = 6。** §3–5 / Tables 1–2：先蒸馏重复采样的答案一致性为置信代理，再用代理分配重复采样预算或重权投票。Table 2 用同一已训练模型生成的候选，`16` 是平均 responses/query，不是每请求 cap 或相同墙钟；81.0→83.6 对应 Llama-3.1-8B-Instruct/MathQA，Qwen ARC_Challenge 的加权 SC 还可退。自一致标签不是真值，离线造样、训练/校准、在线置信判读仍计费。建议 owner [MODEL-SAMPLING Ch20](../../../../../books/part-02-model/20-sampling.md)：已有置信停止及独立 verifier 边界，独有增量是将多样本一致性移到离线监督，不能将该代理写成验真机制。
- **[Adaptive IPI v1](https://arxiv.org/abs/2503.00061v1)，建议收为防守评价反证，具名安全信号须深入核对防守口径。** v1 Table 1、结论及 §10 只支持固定测试通过不能证明防护稳健：论文比较八种所测防护，局限于所测白盒、单项防护和首步动作重点，未测组合保障。须区分模型提出未授权调用的测试判据与真实 executor 产生副作用、部署权限和正常任务效用。只记录评估口径，不复现攻击或采用操作链。已见 [PLATFORM-EVALUATION-SYSTEM Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 对固定预算下“至少一次”与生产失败率的分责；[PLATFORM-SECURITY Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) 已有入站内容与 effect 权限分责。此次只给前者作为评估论点 owner，不建议根据这篇为任何生产防护授保证。v2 提交时间按日程落在下一北京日，勿作本窗替换。
- **[AlphaGeometry2 v2](https://arxiv.org/html/2502.03544v2)，补列重要修订，不重复评分。** 同榜 Replacement [654] 与提交史锁定 v2。定点对照 [v1 §3](https://arxiv.org/html/2502.03544v1#S3)：v2 加入多种/按约束的初始化、显式拓扑筛选，再用数值求解；图构造从 v1 报告的 40/44 一小时（多进程）到 v2 的 43/44 一小时（作者称 sequential），并有 41/44 vs 43/44 的总体口径。两协议不能当同硬件加速消融；自动翻译 30/39 到 33/44 的分母也变了。v2 非等式约束与一处打印说明的等号有冲突，不采用精确配方。编译到图的可行性不等于符号证明，原 84% 首发结果不重计。Books 先比对 [AGENT-PLANNING Ch79](../../../../../books/part-07-agent/79-planning.md) 的形式化候选/验证分责，只可能保留拓扑资格和初始化改变的狭窄边界。
- **同榜三项排除抽检。** Replacement [358] [2403.02957v4](https://arxiv.org/html/2403.02957v4) 对 v3 的可读正文差别集中在引言贡献、相关工作及 denoising 流程说明，未发现确切改变主要理论/实验的当窗增量；[425] [2410.02200v4](https://arxiv.org/html/2410.02200v4) 对 v3 的 HTML 可见段落仅摘要差别，不拿 ICLR 接收标记作机制修订；[503] [2502.12215v2](https://arxiv.org/html/2502.12215v2) 作者注明加代码链接，定位的文本整理没有改变既有 test-time 负面结论的直接证据。非全量附件 diff；不由这三个样本关闭其余 Replacement。

## 其他具名线索与按需来源

- **[SDRT 家族 2503.01754v1](https://arxiv.org/html/2503.01754v1)：找源记录已发现、日报未处置，建议标准审阅，2 + 2 + 2 = 6。** v1 实际标题是 Enhancing Multi-hop Reasoning in Vision-Language Models via Self-Distillation with Multi-Prompt Ensembling；v1 提交 `03-03 17:24:42Z`，[DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2503.01754) `03-04 05:31:29.000Z`，同规则定 03-04。§3–4/Tables 1–6 的具体增量是把两次图文查询的 hidden 监督移进单查询时并行的 intervention；不是仅多用几份 prompt。A100 上单一 LLaVA-1.6/Mistral-7B 底座，四份与八份 prompt 不单调，MMMU Art&Design ensemble 49.8 < baseline 50.4；不授通用推理提速。候选 owner [MULTIMODAL-REPRESENTATION Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，建议先以报告保留此特定图文表示证据。
- **[ToolDial 2503.00564v1](https://arxiv.org/abs/2503.00564v1)：有贡献信号，但先判首公开。** 缺参时在澄清与额外工具取值间切换，API 输入输出兼容图和评价可检出参数臆造，不能仅以“新 benchmark”关掉。v1 提交 `03-01 17:23:51Z`、[DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.00564) 登记 `03-04 04:59:07.000Z`只确认 arXiv 公告。已有[可读的 ICLR 审稿期作者稿](https://openreview.net/notes/edits/attachment?id=ji01LcdlSW&name=pdf)及后来的[会议正文](https://proceedings.iclr.cc/paper_files/paper/2025/file/afb27164624b641e8fbba961b2301acf-Paper-Conference.pdf)；OpenReview forum 此次弹出验证未绕过。需要带日期可见的早期官方修订/公开记录，不能把 arXiv 公告自动当首发；未决不进 Books。
- **Phi-4：不以 03-04 列榜充作首发。** [微软 02-26 公布模型及作者仓库入口](https://azure.microsoft.com/en-us/blog/empowering-innovation-the-next-generation-of-the-phi-family/)；[报告文件历史](https://huggingface.co/microsoft/Phi-4-multimodal-instruct/commits/main/phi_4_mm.tech_report.02252025.pdf)显示微软账户 `7fe753a` 02-26 新增报告。实际以 PDFKit 读两份 39 页 PDF：作者仓库固定版已含同标题、同核心摘要、冻结主干+分模态 LoRA/encoder、Phi-4-Mini 与 reasoning 实验，归一化逐页文本第 9–39 页相同，前 8 页有换页及文本差异；不声称字节相同。结论：早期同核心正文有强证据，当前不收为新的 03-04 技术报告；如认为 arXiv 修订有实质新增，应先指出前部具体增量，或补同期报告可见性的直接记录，不用 URL 当前重定向倒推历史。
- **Google Research 日报边界**：[03-04 博文](https://research.google/blog/discovering-new-words-with-confidential-federated-analytics/)的日级字段未给时区。旧 [Gboard 说明](https://research.google/blog/improving-gboard-language-models-via-private-federated-analytics/)已部署/试验 TEE；此篇额外披露的部署约束是客户端认可的代码身份、ledger 发钥与可验证的 DP 预算，不该用“旧论文”忽略部署事件，也不能当新算法已落窗。仅定点等待带日期的原始发帖/发布记录；不用于正面覆盖或 Books。
- **TensorRT-LLM**：[公告 #2851](https://github.com/NVIDIA/TensorRT-LLM/discussions/2851) HTML 时间 `2025-03-04T11:30:44Z`，北京 19:30:44；这是开发版公告，不是稳定版发包。[#2787 官方 diff](https://github.com/NVIDIA/TensorRT-LLM/pull/2787.diff) 实证 `bid` 仍索引紧凑工作区，`slot = batchSlots[bid]` 才索引持久 beam 的 finished/end ID/cumulative logprob；只核这一 kernel 修复，不推全部 logprob 路径正确。动态 processor 的公告语义为加入新路径并弃用旧接口，不能写成“旧接口已经移除”。[固定 v0.18.0 示例](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.18.0/examples/llm-api/llm_logits_processor.py)仍使用预注册 map 与逐请求 name，不能拿它反推当日动态接口的签名或 backend 支持。建议将 API 版本事实只留报告并注明未锁定当日实现；请求槽与批内行是不同身份，可由 [INFER-TENSORRT-LLM Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 接住，但需协调实际写入后再验。
- **JAX 0.5.2**：[官方 changelog](https://docs.jax.dev/en/latest/changelog.html#jax-0-5-2-mar-4-2025)只修 TPU metric logging 和 `tpu-info`；[PyPI 原件](https://pypi.org/pypi/jax/0.5.2/json)两份包均北京 03-05。维持当前按需范围未触发，不由 changelog 日期推当天 artifact 或改变训练执行语义。

## 当前验收边界

- 对照作者当前 16 项，已做 15 篇论文的逐项 v1 日期、贡献和必要证据复核，并核 1 个开发公告及其具名修复；报告尚未写入这些证据更正，动态接口的历史实现仍未锁定。新增 3 个 v1 基于恢复的日榜，另有 SDRT 与 AlphaGeometry2 实质修订建议纳入，不能沿用旧的 16 项作为终态候选数。
- 分层证据已覆盖首批 3 个排除样本、JAX 触发边界、Phi 首公开反例、ToolDial 首公开保留及 4 条 arXiv 具名替换（1 建议收、3 暂关闭）；未抽查作者未提供的其他明确排除项。恢复 cs.LG 榜只做已具名条目与主题相关、带修订信号的有界检查，未对其余 Replacement 或其他分类逐项验收。
- 作者来源表仍有官方日级入口待完成，混元遵照停查不访问；缺口不写零命中。下一轮只复核作者补齐的来源轨迹、变动候选、证据更正与 Books 实际处理。当前没有可验收的本次新增 Books 写入；不签全日通过。
- `python3 -B scripts/validate_research.py --report papers/2025/03/05/README.md` 对作者当前草稿通过 1 份 V3 的结构/一致性检查；不代替语义及全日验收。

## 追加证据复核第一批（4/14）

主协调（非本日报作者；无新增 Books 写入）对照精确原稿与本日报 §4：

- **DDO v1，深入证据通过。** [§3.1–3.3 Eq.9、Theorems 3.2/3.3](https://arxiv.org/html/2503.01103v1#S3)将一轮固定参考的似然比用于判别；双向 KL 界要求比值受控，实际加权目标可能改变最优分布。§5 Table 1 的 35 NFE 复测 EDM 条件 FID 是 1.85→1.30，而 1.79 为另一行；多轮结果不可把单轮开销当全部。认可图像实证，仅报告。
- **CacheQuant v1，证据通过，正文待一处术语修正。** [§4、§5.4 Table 5](https://arxiv.org/html/2503.01323v1#S5.SS4)证明 W8A8 与 DeepCache 直接组合的反退、调度 DPS、误差解耦修正和重建是分开的配置。该模块的表头是 **EDC**（不是 DEC），6.34 还多了 retrain；同一 ImageNet LDM-4/250 steps 不等同 LLM K/V 压缩，也没有替其它设备或延迟签字。认可仅报告。
- **WeightedKV v1，标准证据通过。** [§III–V Alg.1/Fig.4](https://arxiv.org/html/2503.01330v1)保留右邻 key，以历史权重混合 value，最终不再有被删 key 的精确可寻址位置。Fig.4 的同策略纯驱逐对照只有 PG19 第一条 32k，跨数据 Table I 是 PPL，不是准确率、整体 HBM 或墙钟。认可仅报告，与需要未来 query 的选择策略不是同一机制。
- **AdaptVis v1，标准证据通过。** [§5.1–5.2 Table 3 与附录](https://arxiv.org/html/2503.01773v1#S5)明确调的是最后输入位置面向图像 token 的内部 attention logits，不是输出 softmax 温度；阈值经验证集选，直接按生成信心不等于探测几何真值。Table 3 中 Controlled_A 反应与弱增益的 COCO_one 不同。VSR 经模型改写题面，不外推为通用实物定位。认可仅报告。

## 追加证据复核第二批（其余 10 项）

- **Visual-RFT v1。** [§3.2.1 和 Tables 2–3](https://arxiv.org/html/2503.01785v1)中检测用 IoU 与置信项、分类另用正确性，二者都另加格式 reward。Table 2 的 24.3 是比未调基座，不是比 one-shot SFT；反退的 SFT 也不能说明所有 SFT 都更弱。这些信号不验推理文字或跨模型部署。认可现文仅报告。
- **DiffRhythm v1。** [§3.3–3.4、§4/Table 2](https://arxiv.org/html/2503.01183v1)明确声乐/伴奏共享表征，长间奏中句首对齐并非逐词时间固定；同 95s 移除对齐的消融与 285s vs 120s 的跨模型比较不同，后者的 RTF 不能授所有时长的同硬件净速。FAD 与主观可懂度方向可分叉；现文边界及仅报告成立。
- **ST-BoN v1。** [§3.1–3.3、§4/Fig.4 与 §6](https://arxiv.org/html/2503.01422v1)对已分叉序列计算逐层轨迹的 CoE 标量差异，在缓冲窗作频次投票再截断。这是潜表示代理而非已采到终点的真值；实际执行仍需检查 EOS、早期同序列和缓冲开销。原文式 (7) 是正的平均平方差，按 argmin；正文不继承原文“negative”措辞。计全缓存/额外评分分母；认可局部仅报告。
- **DOVE v1。** [§3–5、§9 Figs.8–9](https://arxiv.org/html/2503.01622v1)核的是共享题目下联合扰动，不是把百万次不同 prompt 当独立的百万题；实例级成功分布不推该题永不能答。五样例可减敏感性而 Social IQa 等变化很小，不能给开放生成外推。认可仅报告。
- **PreSelect v1。** [§2.2–2.3、§4.2、附 B Table 7](https://arxiv.org/html/2503.00808v1)由多个 Llama 参考模型的字符级损失产生排序一致性分，再训文档打分器；下游排序与参考池会改变标签。1B/30B vs 1B/300B 是数量和选择都不同，3B/100B 是匹配 token 对照；不能把后二者、标签预计算和目标模型计算混成 10 倍净墙钟。认可仅报告。
- **SampleMix v1。** [§2.4、§4.1–4.2、Tables 3–4 与 Figs.4–5](https://arxiv.org/html/2503.01506v1)先合并归一后的两分数，再作跨文档 softmax 并分配整数/分数重复。受测 1B 中混合与纯多样性 47.77/47.58，平均不授每项最优，也不能由 1.9× 的训练步数当整个数据流程加速。认可仅报告。
- **LADDER v1。** [§3.2.3、§4.1](https://arxiv.org/html/2503.00735v1)的 3B 直接 RL 在固定超参/小题集未超过 3%，使用变体达 82% 也改变训练数量，不是只改单个难度参数。约 800 变体/100 更新步属于逐题额外 TTRL，「任一次验过」与固定检查点 pass@1 不同。组合代换失败及数值校验边界保留，认可仅报告。
- **Phantom v1，待收窄一处对照措辞。** [§III、§IV-E Table VI、§V](https://arxiv.org/html/2503.00779v1)的手部观测、目标机器人渲染与真机执行是三个阶段。给定 50 条示教的 44%/52% 是评价各 25 rollouts，而不是 50 个测试用例；另 300 人示教为 84%、100 遥操为 88%，宜写「接近」不是精确恢复或一般互换。认可仅报告。
- **U-NIAH v1。** [§3–5/Tables 2–3](https://arxiv.org/html/2503.00353v1)拆证据未经检索到、到达后未用及排序噪声；人工填充改变可见内容与上下文负载，阈值由同一数据拟合。按总体反排较弱不能推每个长度/模型都相同。局部诊断不写成实际 RAG 阈值，认可仅报告。
- **Safety Tax v1，具名反证深入。** [§4 Tables 2–3、§5](https://arxiv.org/html/2503.00555v1)明确不同 SFT 对照的所测安全与推理不沿同一方向，例如同表某受测模型在某配方下风险分不降，低推理折损不意味着更安全。8×H200 的训练账只对 s1.1-32B；作者明确未测 RL，未验证一般不可避免常数或生产安全。只留防御回归边界，未读取或引用攻击步骤。认可仅报告。

追加 14 项的技术证据与 Books 局部取舍均核对；两处文字修正及整日来源与补充排除验收仍待同步。

## Google CFA 实质修订、证据与 Books 写前复核

复核者：本轮主协调 Codex，非日报及书稿作者。实取[完整 CS 原榜](https://web.archive.org/web/20250304054249id_/https://arxiv.org/list/cs/new)（5,704,125 bytes；979 New、103 Cross、827 Replacement），独立对照 [1205] 链接的 v2、[官方项目公告](https://research.google/blog/discovering-new-words-with-confidential-federated-analytics/)公开日期与 [v1 的客户端/账本架构](https://arxiv.org/html/2404.10764v1#S3)。允许按官方 03-04 日级发表记录和相互独立的同日 Replacement 归同一项；不把 v2 提交或 2024 v1 改成新的首发，不重评分。恢复原榜后另出现[具名待筛线索](DISCOVERY.md#完整-cs-原榜具名对照)，目前不签整日。

[v2 §3.8](https://arxiv.org/html/2404.10764v2#S3.SS8)实际区分签名背书、日志纳入证明及批准处理策略，描述外部通过背书和可重建二进制检查，明确也可设计多签但现生产未采用。公告具体披露 Gboard 此路径的设备在上传前检查，客户端检查不代替账本的实际按策略发钥，不是模型训练已部署。写前比对 Ch72 上肩联合证明、下肩 SealCall 以及现有的获准代码/密钥路径：已有运行身份和权限证据，未覆盖把公开纳入证明作为上传前的必要条件。**单段写前通过**：采用[完整提案](BOOKS_HANDOFF.md#ch72-google-cfa-单段待-pre)及该精确位置，保签名和日志签名方信任、检查失败不上传、不能证明代码质量/DP/TEE 或独立多方保证、并计审阅和核验成本；主文链接用官方公告根地址以避免不稳定锚点。写后仍须检查实际段和原有上下段，本签不代替写后或整日。

**Ch72 实际写后通过。** 非作者重新读取当前 `72-security.md`：上述一段及来源标记实际位于 CPU–GPU 联合证明之后、SealCall 之前，两肩原文未改，当前该篇来源标记仅一处。官方文章和 v2 匹配；实稿按 PRE 保留日志签名方、失败不上传/走同等受信路径、验证费用，以及 TEE、DP、代码正确性与未采用多方背书的边界。只采上传前的公开可查性，不代替动作授权、可用性、隐私证明或联邦训练经验。候选此单项的证据和实际 Books 处置可签，不签其余新线索或整日。

## 三处实际书稿写后复核（2026-12-02）

复核者：主协调 Codex，非本日日报或这三处书稿作者。Ch49、Ch32、Ch22 的新增段、两侧文本与原件实际读回。下述结论只签三处，不替代 Wegener 的前序复核，也不签整日。

- **Ch49 TensorRT-LLM：通过。** 对读 [#2787 真实 diff](https://github.com/NVIDIA/TensorRT-LLM/pull/2787.diff)不仅看到 `slot = batchSlots[bid]`，还核 finished、endIds、cumLogProbs 的读项由 `bid` 实际替换成 `slot`。上文讲稀疏执行身份，下文讲 routed activation，新增例子没有将临时工作行和持久 beam state 混成一层；测试建议只覆盖这条槽映射边界，不宣布其他 kernel 或发布接口正确。
- **Ch32 VC-PPO：通过。** 对读 [v1 §3.2–3.3 Eq.5、Alg.1 和 §4.1–4.2 Tables 2–4](https://arxiv.org/html/2503.01491v1#S3)。前面的 MSE target 与下一节旧策略概率之间，新增例子把固定初期生成策略、critic 预训练、actor advantage 和 critic return 两消费者分开。可验证终局反馈为所测配方，正文仍保留新策略校准、较多预训练步数非单调及共享 λ 不普遍失效，没把原文近似论证推广成任意 critic 下无偏。
- **Ch22 Liger：通过。** 对读 [v1 §3.1–3.4、§4.4 Table 6](https://arxiv.org/html/2503.01496v1#S3)，现稿保留同一预训练 key projection 再派生 decay gate、局部 softmax 和递归双路径、LoRA 作为后续恢复。放在层内 hybrid 既有思路与其他投影迁移分支之间，未写「删除当前 K」、单纯「复制 gate 初始化」或所有层固定状态；原模型、显式 attention 及能力回归条件保留。未复现实验。

## Feynman 新具名批次独立回执

复核者：Codex，本日日报非作者。本次只复核 [DISCOVERY 所列十一项](DISCOVERY.md#完整-cs-原榜具名对照)和下方三份 Books 预稿；不重签前 35 项、不重签已通过的实际 POST，也不验收整日。独立实取 [2025-03-04 官方 CS 原榜](https://web.archive.org/web/20250304054249id_/https://arxiv.org/list/cs/new)，5,704,125 bytes，SHA-256 `a7bfb0d0b8a60349b0a3c9a34204144e94b2ed05770d0365d99e49592dc61083`；979 New、103 Cross、827 Replacement。以榜日和下列 `itemNNN` 家族/精确版本为公告依据，不用提交时刻替代首公开；只抽这 11 行，不表示读完宽榜。

### 第一组：New 五条

| 原榜和精确原件 | 独立判断 |
| --- | --- |
| [113] [CoSMoEs v1](https://arxiv.org/html/2503.00245v1#S2) | 6，标准证据通过。§2.2–2.3 将硬替换计数乘相邻路由软差异，负载均衡另计，不是运行时预取。§3.4 Table 4 用服务器测 phone-size 配置，1 token prefill 后生成 128 token：offload 15.02、BlES 23.10、未卸载 MoE 40.60 tok/s；前两项峰值同为 5.4 GB，BlES 的平均 LM Eval 51.13→50.70。低秩配置也改变深度和头数。Ch21「Router 连续性必须与 Expert Residency 共同设计」已写相邻重叠、训练与驻留职责、过强连续性和全驻留回退；同意已有覆盖。 |
| [510] [MorphKV v1](https://arxiv.org/html/2503.00979v1#S3) | 6，标准证据通过。Alg. 1 合并近期窗口查询的注意力 profile，再从仍持有的候选中选远距 Top-C，旧条目逐出后不回读；近期窗口和 profile 另有储存成本。§4 LongWriter 600 总槽含近窗 30，Qwen 的 judge 分为 64.9 vs SnapKV 68.4；SnapKV 另外保留全部生成 KV，MHA/GQA 的张量占用也不是同一口径。认可仅报告，不作恒定整机内存或无损保证。 |
| [272] [DR-RLHF v1](https://arxiv.org/pdf/2503.00539v1) | 6，准入和标准证据通过，术语需收紧。§2.1/§3、Algs. 1–2 分别在 prompt–回答对分布的奖励拟合和 prompt 分布上的策略目标取不利重权；是同一类 TV 邻域设计，不是共享同一集合或同一组权重。Alg. 3 的 DPO 直接消费比较对。§5.1 Table 1，400K/两 epoch、半径 0.4 的 RM 平均 71.8→74.7，Chat Hard 45.6→45.0，增半径不单调；§5.2 明文说明用加权 PPO 代替理论 NPG，不能继承线性奖励/log-linear policy 等条件下的保证。Books 条件见下。 |
| [273] [ReKV v1](https://arxiv.org/html/2503.00540v1#S3) | 继续首公开保留，不判无贡献。独立对照 [ICLR 正式稿 §3/Fig.2](https://proceedings.iclr.cc/paper_files/paper/2025/file/67a9b444cbcd647572c88194619f72d5-Paper-Conference.pdf#page=4)，两者都有流式滑窗编码、历史 KV 持久化及按问题回读，正式稿不附可绑定的早期日级日期。OpenReview PDF 直取返回 403，未再请求验证入口。作者所记 01-22 poster 索引不等公开版本，仍只在获得日期绑定的当时稿或能证明 03-04 实质差分的版本时重开。不进候选、Books 或覆盖正证。 |
| [139] [Online DPO v1](https://arxiv.org/html/2503.00295v1) | 继续首公开保留。Alg. 1 的策略按偏好权重条件化；Fig. 5 比 Dirichlet 权重分布的受测取舍，不是人类真实 Pareto 边界。[AAAI 日程第 2 页](https://aaai.org/wp-content/uploads/2025/02/AIA-Poster-Schedule.pdf#page=2)列 02-28 海报 #245，同题同作者，[大会分发页](https://underline.io/lecture/112636-robust-multi-objective-preference-alignment-with-online-dpo)同日，[AAAI DOI 会刊页](https://ojs.aaai.org/index.php/AAAI/article/view/34942)为 04-11；这些分别证明排期/会刊日期，不证明哪份正文于 02-28 已公开。缺当时海报或可验证的同核版本差分，不进候选、Books 或覆盖正证。 |

### 第二组：Replacement 五条，以及 Scaling Laws v3

| 原榜和精确原件 | 独立判断 |
| --- | --- |
| [1807] [Comet v2](https://arxiv.org/html/2502.19811v2) | 支持排除。同 [v1](https://arxiv.org/html/2502.19811v1) 比较正文及附录结构化标题、段、表行、图题，规范化序列一致（全域提取计 123，含一个前置项目）；不同 HTML 哈希不证明实质变化。不重计此前已写的两侧切分机制。 |
| [1693] [s1 v3](https://arxiv.org/html/2501.19393v3) | 支持不重计，但不能说无数据差分。对 [v2](https://arxiv.org/html/2501.19393v2) 比，v3 Appendix A/Table 5 确有 s1.1、AIME25 及新基线；[作者发布记录](https://github.com/simplescaling/s1)将同题换 R1 traces/s1.1 发布列为 02 月。Table 5 的 s1.1 AIME25 无 BF、Wait 1×、2× 均 50.0；同一操作并非新证据下统一有效，未改变 v2 已有的预算强制与饱和取舍。 |
| [1425] [FlashMask v2](https://arxiv.org/pdf/2410.01359v2#page=19) | **原排除不通过，必须重开。** [v1](https://arxiv.org/html/2410.01359v1) 的主文差分只多致谢，但 [v2 Appendix B](https://arxiv.org/html/2410.01359v2#A2) 新增 Tables 10–14，精确 v2 PDF 同。A100、batch 1、BF16、FlashInfer 0.1.6，128K causal document 的 FlashMask forward 84.13 ms vs FlashInfer SparseMask 788.94 ms；同长度普通 document mask，R/C=32 时 FlashInfer 131.31 ms 比 FlashMask 172.81 ms 快（Table 14）。保数据按 64 对齐、仅 mask kernel forward、不是端到端或所有掩码普遍领先。新增的是掩码粒度/块可对齐时的推理选型对照，不是新算法。独立核到 [ICLR 卷稿同一个附录](https://proceedings.iclr.cc/paper_files/paper/2025/file/44c624d8f4e802453ad12593b2aa8e38-Paper-Conference.pdf#page=19)，但未给出可证明早于本窗的版本公开日；OpenReview 论坛返回验证，未绕过。现有最早已核的带日公告是 [1425]；建议作者按 03-04 重要修订、不重评分补审，仅在带日同内容早稿出现时去重，现不签该项 Books 或整日。 |
| [1560] [TokenSelect v2](https://arxiv.org/html/2411.02886v2#A4) | 实质修订通过，不重评分、仅报告。[v1 §5–6](https://arxiv.org/html/2411.02886v1) 已有 soft vote、近似复用选择索引和分块 attention；v2 App. D Table 6 新增单 A100/Llama-3-8B 的 paged prefill 比较。10K 的 1.290 s 输 FA2 0.832 s，128K 的 15.920 s 胜两基线，200K 两基线 OOM。范围是受测 prefill，不得推全长、decode 或整路径。 |
| [1568] [RefreshKV v2](https://arxiv.org/html/2411.05787v2) | 实质修订通过，不重评分。[v1](https://arxiv.org/html/2411.05787v1) 已有全 KV 保留、周期重选、query 相似度调 stride；v2 §4–5/Tables 2–4 才有长输出和拆分消融。Table 2 的 Llama HTML→TSV 为 SnapKV 0、QC=5 为 17、全文 33；Table 4 的 0.5K 输出协议不同，固定 stride 10：仍让本步全量读但不刷新为 0，用全量分数刷新但只读小集为 16，原 RefreshKV 也是 16，vanilla 43。认可候选证据；实稿不可把「不全量读出」写成「不计算全历史分数」或 HBM 减少，Ch45 PRE 不在本次前三项。 |
| [1324] [Inference Scaling Laws v3](https://arxiv.org/html/2408.00724v3#S4.SS3) | 实质修订通过，不重评分、仅报告。[v2 §4](https://arxiv.org/html/2408.00724v2#S4) 已有总量 FLOPs/质量对照及 GSM8K 与 MATH 的饱和差异推测；v3 Fig. 8 才在同一 MATH 数据集按 1–2 与 3–5 级拆开，对两种 Llemma 尺寸分别比较 **Rebase 与加权多数投票采样**。易题接近，难题优势明显；该图没有 MCTS，不能泛化为「树搜索普遍优于采样」，也不证明在线难度识别、PRM 可信或等墙钟。 |

## 前三项 Books：现文与精确稿 PRE

范围按 [开放 Books 表](BOOKS_HANDOFF.md#开放-books-状态)的顺序：Ch20 Self-Calibration、Ch31 Four Habits、Ch31 DR-RLHF。本节仅签可进入写稿协调的内容；无写权限、无 POST，未改 Books。下面的肩句以本次读到的现文为准，行号不作写入定位。

1. **Self-Calibration / `MODEL-SAMPLING` Ch20：窄 PRE 通过，限定信号和预算。** [实际拟稿](BOOKS_HANDOFF.md#self-calibration--model-sampling--ch20)的上肩「Parallel sampling 的预算也不能只写‘调用次数’」已定生成、筛选、选择的全费，下肩「多候选也不一定需要逐条重做相同概率前向」才转 NAR/CTC。章内已有单轨迹与自身末答的一致性监督、继续价值、先付短答池的加权熵，以及先生成首条完整回答后由独立判别器决策是否加样；不为「有置信就停」再写一段。独有差额是把同题多响应按最终答案分组的归一化置信质量蒸馏为监督，部署时在已生成的单条响应后读出，同一信号分别用于追加候选/加权选择，而非在线先生成离线池。依据 [v1 §3.2 SSC 式、§4、§5 Tables 1–2](https://arxiv.org/html/2503.00031v1#S3)：离线权重是同模型在已给响应后问答的 Yes 概率，分子为该答案组、分母为全候选组；不是伪标签等于真值。Qwen 的 ARC Challenge 加权投票对照可退，样本数不等固定单请求 cap 或墙钟。只允许原单段，保额外读出、离线制备/训练、追加样本费用及硬 cap、固定小批/独立 verifier 回退。
2. **Four Habits / `TRAIN-RLHF` Ch31：窄 PRE 通过，只接可验证反馈一段。** 上肩「Verifier 更客观不等于完整」已分终答判定与过程正确，下肩「可验证反馈还可以同时监督一个中间提案」转的是中间奖励；二者均未回答终局评分可靠时起点 policy 仍采不到值得强化的行为。[v1 §3.4 Figs. 5–6](https://arxiv.org/html/2503.01307v1#S3.SS4)在 Llama3.2-3B / Countdown 同底座以空 CoT 和等长占位作对照，保留目标行为但最终答错的示教仍能启动后续 PPO；不以跨模型胜负、错误示教普遍有效或逐步标签正确作证。认可[单段](BOOKS_HANDOFF.md#four-habits--train-rlhf--ch31)分开「初始化使哪些行为可采」与「终局 verifier 判什么」，只留核验/回溯示例，计示教与 RL 的各自费用并独立验 held-out；写时保留原 verifier，不更改 Ch29 的 SFT 所有权。同章须先协调。
3. **DR-RLHF / `TRAIN-RLHF` Ch31：差额成立，修订限定版 PRE 通过。** 上肩「个性化 Agent RL 必须把通用能力与个人偏好分账」及原 end marker 后，下肩「奖励模型的识别边界与读出设计」前。章内已有分组偏好、adversarial objective 的通用有界重权，以及 policy 对一组不确定 RM 的保守更新，均不等于 [DR-RLHF §2.1/§3](https://arxiv.org/pdf/2503.00539v1) 的两次按不同抽样对象重权。仅准[原预稿](BOOKS_HANDOFF.md#dr-rlhf--train-rlhf--ch31)中这一换句：「分别在成对比较分布和策略优化的 prompt 分布上设 TV 邻域，各自按本阶段目标选择不利重权。」其余保半径非单调、Chat Hard 反退明确来自奖励模型表、PPO 不是有理论界的 NPG、分开算重权与训练代价、缺可信支持时回退普通估计/更新及分组验收。不能扩成同一集合、同一个权重向量、任意噪声免疫或部署保证。同章须先协调。

待作者同步：FlashMask 重开；DR-RLHF 的两种分布和 Scaling Laws 的 Fig. 8 对照口径。其余具名项按上述范围处置；未核机构覆盖、其他代表排除或另外七份 Books 预稿。作者补证与任何实际书稿仍另行独立验收。

## 三处实际 Books 写后复核

非写稿人实际回读以下源标记对应的正文与直接前后段落，并检查三处 Git diff 只有各一段与分隔空行新增。精确原件复用上节证据和必要定位；未复现。未签与本次无关的共享文件改动。

| 写入 | 独立写后结论 |
| --- | --- |
| Self-Calibration → [Ch20 生成筛选与选择的预算](../../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算) | 通过。生成/筛选费用段后引入「离线分组、线上单条读出」，后面的 CTC 共享概率不受影响；按最终答案分组的置信质量没有成为正确性判据，额外训练、读出、追加样本及硬 cap/固定小批回退仍在。 |
| Four Habits → [Ch31 可验证反馈](../../../../../books/part-04-training-system/31-rlhf.md#rlhfrlaif-与-verifiable-reward) | 通过。把「终局 verifier 判什么」接到「初态能采到哪些行为」，随后回到中间提案的反馈；保 Llama3.2-3B、Countdown、空思维链与等长占位、错误答案仍含可采行为的范围，不称错误示教普遍有效或可省终局验证。 |
| DR-RLHF → [Ch31 偏好分账](../../../../../books/part-04-training-system/31-rlhf.md#个性化-agent-rl-必须把通用能力与个人偏好分账) | 通过。前一段个性化偏好回退及原标记完整，下一节仍解释奖励模型的识别。实际段落分别写配对分布与 prompt 分布上的 TV 重权；未扩成一套权重或任意标签污染保证。Chat Hard 反退限定奖励模型，PPO 不继承 NPG 理论界；费用与回退均保留。 |

三条实际写入复核闭合；其他窄案、FlashMask 修订及整日状态不由本节签收。

## 四处开放 Books 候选的独立写前复核

只核 03-05（北京时间 2025-03-04 报道窗）开放表中以下四个拟写段落。独立打开精确 v1，核当前章节两肩、同章已有机制及反侧；以下 PRE 只认可所核段落的必要性、边界与位置，不授予共享 Books 写权，不是实际写入、POST 或整日验收。

| 候选与当前两肩 | 独立判断、原件与反侧 |
| --- | --- |
| ReMDM → Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS`。在「可撤回的已见token还须在训练中出现过错误条件」整段（含原来源标记）后、「允许后续重写答案，不等于可以提前撤掉它仍要读取的视觉条件」前。 | **窄 PRE 通过。** 既有 CDLM 讲错误条件训练、按置信度重掩与何时可提交，并未给出怎样改逆转移而仍维持指定边缘。[v1 §3.1 式(8–9)、定理 3.1](https://arxiv.org/html/2503.00307v1#S3.SS1) 支持在已揭示分支引入有上界的回掩概率、同时补偿 masked 分支；保持的是给定干净 token 的指定单时刻边缘，不是整条采样路径、近似去噪器的保证或必能纠错。[§5 Table 1](https://arxiv.org/html/2503.00307v1#S5) 中 OWT 128 步的 MAUVE 为 .057，低于 MDLM+FB 的 .064；1024 步的生成 PPL 28.6，高于 MDLM+DFM 的 21.7。相同步数不代表相同耗时，不加普遍的质量或速度结论。 |
| Large-Scale Data Selection → Ch27 `TRAIN-DATA`。在「即使固定了 subset 比例，筛选方法也不能只按子集训练时长评价」整段（含原来源标记）后、「固定小预算下，独立top-k即使每项都相关」前。 | **窄 PRE 通过。** 现有 Recipe Search 已讲固定池、选择和训练总预算、随机对照与边际重复；新增的是把候选池大小和实际选中量拆成不同实验轴。[v1 §4.1 Table 1、§4.3 Figs. 3–4](https://arxiv.org/html/2503.01807v1#S4) 中，固定选中 10k、比较 Tülu2 的 200k/5.8M 池时，方法有升有降，LESS 未在 5.8M 完成，不能计为效果下降；固定全池再改变选中量，是 RDS+ 和均衡随机的多任务对照，不能与前一轴拼成统一结果。选择加训练是估算 FLOPs，不是墙钟；本实验交叉点不作通用阈值。 |
| STAR-Gen → Ch26 `MULTIMODAL-EMBODIED-VLA`。在「只用 video QA」起、以「开放世界与实机安全仍须真实闭环验证」收束的评测段后、「可执行性还可以作为课程训练信号」前。 | **窄 PRE 通过。** 同章已有独立评估者、分母、技能组合与实机边界；差额是同一基础任务内按扰动实际改变的视觉输入、指令输入及所需动作记账，一种扰动可跨轴，指令不变不代表所需动作不变。[v1 §IV 的 Figs. 2–3 及 §VI/Table IV](https://arxiv.org/html/2503.01238v1#S4) 区分 55 个实例变体所对应的 885 次主实验与有限的组合实验；改写指令只是纯语义变体的例子。分轴不证明轴间独立、组合泛化、因果归因或实机安全。 |
| DuoDecoding → Ch48 `INFER-SPECULATIVE-DECODING`。在「传输窗口还可在同 GPU 推进 drafter」整段（含原 SpecStream 标记）后、「若target的expert权重已需逐层从host搬入、历史KV也驻留DRAM」前。 | **窄 PRE 通过。** 两肩分别是同 GPU 的传输窗内起草、CPU 承担 target 的历史注意力；都不是 CPU 在可能尚未验真的尾部继续起草、GPU 同时校验同一输入。[v1 §3.1–3.3、Algorithms 1–2](https://arxiv.org/html/2503.00784v1#S3) 支持该重叠及依赖回退：前一尾部遭拒时，建立其上的后续 draft 也作废，CPU 没有提交权，进程间仍需同步。[§4.1–4.3 Fig. 3、Table 2](https://arxiv.org/html/2503.00784v1#S4) 的单 A800/16 核 Xeon、GPU FP16 与 CPU Q5_K_M 只约束实测：TTFT 仍高于纯自回归，且 MT 2 的静态吞吐 102.30 高于动态的 101.67。保留传输、回退、首 token 反侧；不引入普遍增速或分布等价断言。 |

四处均只支持按开放表原定边界补各一段；主线程如协调写入，应以届时章节文字和原标记重新定位，不按旧行号盲插。未改 Books、日报或共享路由。
## 共享章节三处窄写前及 FlashMask v2 回读

复核者：协调 Codex（非本日日报或拟书稿作者）。本节只签以下三个具体写入点的 PRE 和 FlashMask v2 的补稿，不代实际落盘、其它 PRE 或日级验收。Ch38、Ch45 并发已核：ChronosPipe 在 Ch38 的 interleaving 段，Beyond RAG 在 Ch45 派生 KV 段，均已签版且不动。

- **PipeOffload：Ch38 窄 PRE 通过，落点调整。** [v1 §2/Figs. 2–4](https://arxiv.org/html/2503.01328v1#S2)比较相同 building block 下 interleaved 与 uniform 重复，同一 rank 的早期 stage 生存期长却因重叠时序不同对峰值贡献不同；优先生存期较长是候选选择，不是峰值比例保证。§§3–5 的整套排程与卸载结果有 bubble、P2P 和主机搬运反侧。现文的 1F1B 段先教生命周期，interleaving 段已有 ChronosPipe 的重排思路；新增仅在 [Ch38「分块、保存与重算怎样共同选择」](../../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择)开头、进入长序列 Attention 例子之前，解释固定排程时按峰值时刻选卸载的 stage，并验回取 deadline/驻留，不重复 ChronosPipe 或加吞吐数字。若候选生存期长却在新峰值仍驻留，不算峰值收益。
- **EliteKV：Ch45 压缩表示窄 PRE 通过。** [v1 §§3.1–3.2、4.3](https://arxiv.org/html/2503.01586v1#S3)用每头对原 QK 分数误差的离线选频保留旋转分量，拼接其余 K 的投影矩阵和 V 再联合低秩分解，二者分用上投影；表 2 与 Fig. 5 只局部比较选频、联合与独立分解，低比例仍要上训练。书稿落在 [Ch45 压缩表示](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩表示从少存条目到降低每条记录的成本)现有 Gemma4 精确模型别名之后、跨层共享小节之前，过渡到「若现有架构没有这种精确等价，可训练近似」；不用同一机制覆盖 Ch15 的 MLA 原生投影，不混精确别名与近似适配，无默认 kernel 或整机收益。
- **RefreshKV v2：Ch45 刷新读集窄 PRE 通过。** [v2 §5.2 Table 4](https://arxiv.org/html/2411.05787v2#S5.SS2)与 [v1 §2.3](https://arxiv.org/html/2411.05787v1#S2.SS3)定点比：v1 的完整 KV 一直驻留和周期刷新不新；v2 将「用完整分数重选」与「让当前步通过全历史 V 得到输出」解耦。Llama-3.1-8B／HTML→TSV 0.5K、stride 10 的两种刷新读出同为 16、固定全读而不刷新为 0、Vanilla 43；不把一次相同读数等同统计等价或长度泛化。放在 Ch45 现文 SnapKV-D 仅消费现有 KV 之后、下一段「未来问题未知又需要一个可复用的压缩 cache」之前。要写全历史必须实际仍存、全分数照算、刷新与输出回退分账；不说已逐出历史可恢复。Beyond RAG 其他位置不动。
- **FlashMask v2：现有 §3/§4 实稿与 Books「仅报告」通过。** [精确 v2 Appendix B](https://arxiv.org/html/2410.01359v2#A2)的 BF16/单 A100 Batch 1、subdocument 对齐和 Tables 10、14 的 84.13/788.94 及 131.31/172.81 ms 均保留；核为不同 mask/块配置的受限前向，不是新算法、通用速度或端到端 SLO。Ch49 现段已有固定逻辑 mask 后才定物理执行布局和成本，只有微基准新增；不添书。继续保旧会议版本的精确日期重开条件，不访问验证页面。

## 本轮七处追加 Books 写后复核：通过

协调 Codex（非作者）回读实际工作树以下七处正文及直接前后语义；与各自 PRE、原始证据重新对齐，不签同章其它差异。已经通过的前七处不重做。

| 实际书稿 | 实际回读 |
| --- | --- |
| [Ch24 ReMDM](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#self-revision并行位置必须在-commit-前保持可撤销) | 原 CDLM 错误条件和后接视觉条件保存仍在；新增依据 v1 定理 3.1 将回掩写成理论后验的受界分支，仅保指定单时刻边缘，留有限指标反侧、耗时与 MDLM 回退。 |
| [Ch27 大规模数据选择](../../../../../books/part-04-training-system/27-data.md#data-selection-要从单点评分演进为-recipe-search) | 前段继续全预算核算，后段进入小预算去冗余；新增写清固定 10k 扩候选池与固定池扩选入量非同实验，保缺测 LESS、随机基线和估算 FLOPs 边界。 |
| [Ch26 STAR-Gen](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#可执行评测先暴露控制缺口低延迟生成再缩短缺口) | 实机闭环和后接课程训练均保留；同任务实例按图像、指令、动作记变化，移动物体跨轴、有限组合不证明独立或安全，保真机重置费用。 |
| [Ch48 DuoDecoding](../../../../../books/part-05-inference-system/48-speculative-decoding.md) | 介于同 GPU 的 SpecStream 与 CPU 承担 target 计算两段之间；新稿明确未验证尾部的后继草稿随拒绝一并作废，保首 token 和静态两序列反侧，不赋 CPU 提交权。 |
| [Ch38 PipeOffload](../../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择) | 实际落于本小节开头，旧 ChronosPipe 和后接长序列 Attention 均保；用时序核新峰值、回取与费用，不把寿命长当比例、对照不代固定 schedule 单因增益。 |
| [Ch45 EliteKV](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩表示从少存条目到降低每条记录的成本) | 精确 Gemma4 别名后的近似分支：保旋转 K 和剩余 K/V 的联合 latent、独立上投影与离线选频；适配和 kernel 计价，后接跨层共享不改，不混 Ch15 的原生参数结构。 |
| [Ch45 RefreshKV](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) | SnapKV-D 与下一段全上下文重建之间；[Table 4](https://arxiv.org/html/2411.05787v2#S5.SS2)同时保有无重选及全输出的反事实，[Appendix Table 6](https://arxiv.org/html/2411.05787v2#A1)证 0.5K 是输出长度组，实稿已纠正此前预稿误将其当读集。全历史分数仍计价、不找回已逐出 KV。 |

本组 7/7 实际写后通过，无整日签署；由日报作者按回执同步状态。

## Anthropic 近窗来源恢复

非本日报作者重取 [Research 窗前原页](https://web.archive.org/web/20250303042718id_/https://www.anthropic.com/research)、[窗后原页](https://web.archive.org/web/20250304235723id_/https://www.anthropic.com/research)（后者北京时间 03-05 07:57）及 [News 原响应](https://web.archive.org/web/20250306124831id_/https://www.anthropic.com/news)。解析嵌入目录实际 `publishedOn`、slug 和题目，不用当前页面维护日期。Research 两份总目录各 60 条，四组分别 60/24/21/12，最新总卡均为 02-25 行为研究，未发现北京时间 03-04 的条目。News 的 99 条中，公开时间由 03-06 10:45Z 政策意见接 03-03 17:00Z 融资：后者转北京已是 03-04 01:00，当窗实际看到了，但融资无模型机制，不入池。覆盖恢复到历史实载目录与具名原件，不再把 Research 首屏不可定位当未恢复目录；不推公司全渠道或无遗漏。

独立复取 [03-07 Engineering 原页](https://web.archive.org/web/20250307015909id_/https://www.anthropic.com/engineering)，这份可见区仅 SWE-bench、Building effective agents、Contextual Retrieval 等此前三篇，配合 Research 和 News 不见当窗技术信号；不把 Engineering 覆盖扩大到未载入分页。

## 日级前置闭合检查

- **身份与窗口。** 重取 [CS 公告榜](https://web.archive.org/web/20250304054249id_/https://arxiv.org/list/cs/new)，读页头 Tuesday, 4 March 和 1,909 实际条目。§3 的 43 项与 §4 的 43 个证据标题一致；41 个归类相关的 arXiv 家族 ID 在原榜，另一个 [DiffRhythm](https://arxiv.org/abs/2503.01183v1)不在 CS 汇总，以[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.01183) `arxiv.content/findable`、`registered=2025-03-04T05:16:01.000Z` 和北京时间同日最早公告窗确定归属；不横扫其它 eess.AS。#2851 是独立维护者公告，未转成 arXiv。重要修订用榜位和精确版本，不用现版回填。
- **代表排除与机构补核。** [Word Form v1 §6–7](https://arxiv.org/html/2503.01714v1#S7)的输入扰动会改变表现，但 head 的结论来自权重热图，70B 中注意力上扬与 SemRecScore 停滞并存；未给受控 head 移除或实际 tokenizer 架构改判，排除非因标题或日期。[CogView4 官方日志](https://github.com/zai-org/CogView4#project-updates)明确 03-04 当日 diffusers 版本权重事件；[原模型卡](https://huggingface.co/zai-org/CogView4-6B)不足以把后补精度或源代码特性登录为当日受控新机制，只核局部可用性，不因缺小时值而排除。[Seed LLaVA-Critic 当日卡](https://seed.bytedance.com/en/public_papers/llava-critic-learning-to-evaluate-multimodal-models)与 [2024 年 arXiv v1](https://arxiv.org/abs/2410.02712v1)题、作者和可见方法同一，作者机构卡已确认日级；现卡的动态 PDF 链不锁当日实质 v2 正文。官方提交史 v2 为 03-04 00:49Z（纽约周一晚，错过该次截止），不得用该字段冒充本窗公告；保当窗另有重大原件才重开。MiniMax 现 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)跳新 Code Research，旧路由的 03-01～03-10 CDX 没有历史响应，中文技术博客的可读段不替代它。
- **已有三项改判及具名修订回读。** [RSQ v1](https://arxiv.org/html/2503.01820v1#S4)的 256×4096 校准下 Banking77 反退成立，Ch49 已分离线校准重权与在线执行；[PSA v1 §§3、5](https://arxiv.org/html/2503.00392v1#S3)的剩余分数是排序后的估算，98% 任务对照与运行期注意力阈值、读过与驻留必须分开，现稿留具体实验且 Ch45 已有机制约束；[ToolRet v1 §7](https://arxiv.org/html/2503.01763v1#S7)在 ToolBench-G1 的 GPT-3.5 是换候选集合的差额，不把 pass rate 全归召回，Ch78 继续分检索、选择、实参和授权。这三项「仅报告」均与实际章节相容。DR-RLHF 的两类 TV 分布、训练与理论人口及反侧已收窄；Inference Scaling Laws v3 已写 Rebase 对加权多数投票、不是 MCTS；前者书稿已在独立 POST，后者不改 Ch20。
- 覆盖审阅以 [四组主题及 12 分类补检](DISCOVERY.md#扩展主题检索及有界补检)和具名项为止，不把宽目录逐条审查。普通排除复用首批三个范围/贡献样例、原 Phi-4 文件复核和三个版本样例；加签 Word Form、CogView4，具名重要更新/历史与安全反证沿前批实际独立回执，不将分层抽检称全量。正式完成还需核已同步的日报及 §5 外部项、§6，不因这段置为完成。

## 整日独立终验：通过

主协调 Codex（非本日日报作者）已回读作者同期来源和 Books 的最终同步，并复算 §3、§4 各 43 项，候选日期均在原冻结窗口，出处和角色见日级前置检查。作者 §2 的 Anthropic Research／News／Engineering 三个实际切片已同步；Seed 的旧论文及当日机构卡与绑定不到当日的重大正文分开；MiniMax 中文技术博客不代 Agent 历史目录。沿用通过的候选证据、具名修订和分层普通排除，以及 7+7 处实际书稿回读。四个 6 分的实际整合项依据其精确 v1 的写前和正文回读，按相关命题定点加深，不改分、不扩全版本。43 项的最终 Books 处置复算为 14 整合、4 已有覆盖、25 仅报告，无本窗未处理的可执行审阅或独立验收工作。

§5 的来源与具名材料采用外部保留，不用于正面证据、Books 或无遗漏断言；取得相应带日可核原件才定点重开，混元只有用户恢复授权才重开。未重跑宽榜、未使用 Catchup、未绕过验证或调整既有候选日期。V3 是表格/字段一致性校验，与本语义结论分别验收。

