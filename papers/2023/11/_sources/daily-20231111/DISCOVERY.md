# 2023-11-11 Daily 来源发现和独立准入交接

来源窗为北京 2023-11-10，UTC [2023-11-09 16:00:00, 2023-11-10 16:00:00)。作者初筛，不签 §6。

[同期 CS New 原榜](https://web.archive.org/web/20231110152951id_/https://arxiv.org/list/cs/new)对应 [CDX](raw/arxiv-cs-cdx.json) 与 [原件 gzip](raw/arxiv-cs-20231110152951.html.gz)，HTTP 200，解压 1,003,958 bytes，SHA-256 `cdc23ab15f1456297050002139fef280e31ca64cd3e6bf535b99d4fc29dc55ee`。首尾报 512 条，三个分组同为 Fri, 10 Nov 23，New #1–276、Cross #277–316、Replace #317–512。同期 [公告时钟](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)周四 20:00 EST 是北京周五 09:00，逐条归属以原榜和确版为准。未用 Catchup。

## 首批真实完整题摘

| 榜位 | 拟准入的新增命题，非作者待校准 |
| --- | --- |
| #15 [Preference Agreement in RLHF v1](https://arxiv.org/abs/2311.04919v1) | 只用高一致意见可减少噪声，也可能删掉困难/细粒度比较；给训练同一 reward model 构建不同一致性分布、再核摘要生成，拟 Ch31；须看受控预算、共识分层和评价是否同标注人群。 |
| #29 [Prompt Cache v1](https://arxiv.org/abs/2311.04934v1) | 结构化模板把模块及位置映到可预计算 KV，跨非连续片段的复用不同于标准整个前缀 hash；拟 Ch47，核独立编码失去跨模块依赖、边界与 TTFT 成本，不能把原机制说成逐 token 等价或普遍 8 倍。 |
| #34 [LooGLE v1](https://arxiv.org/abs/2311.04939v1) | 用新文档及标注横跨多证据片段的问题测实际可用上下文，分别观测检索对短依赖的收益和长依赖的反侧；拟 Ch22/66 择一。长文档和长依赖问题不是同一条件，不采通用名次。 |
| #40 [DiffNAS v1](https://arxiv.org/abs/2311.04950v1) | Diffusion UNet 分块搜索加动态联合蒸馏，用块训练条件解决不公平的候选分配，不是仅剪去参数；拟 Ch24，核 teacher 对照、搜索训练成本和生成速度与 MAC 的关系。 |
| #42 [Prompt Sketching v1](https://arxiv.org/abs/2311.04954v1) | 不是把中间步骤简单转串行 API 调用，而是在解码中给模板后续固定片段评分，检查受未来指令约束的中间变量；拟 Ch51 或 Ch74 唯一 owner。核可用 logits、算额外搜索及与 CoT 同预算，查 dclib 是否早公开同核心。 |
| #62 [PIM JIT Quantization v1](https://arxiv.org/abs/2311.05034v1) | 训练用低精度计算仍可持有额外权重副本，将低精度在消费附近即用即产、通过 PIM 尝试与训练重叠；拟 Ch54，分容量节省与模拟吞吐，查 directional 格式、设备与多副本假设。 |
| #119 [dINT/AQAS/SLAC v1](https://arxiv.org/abs/2311.05161v1) | W4A8 迁移校准长度及小值 underflow 是独立妨碍，校准时考虑 activation 凑近使用条件，表示层保留小值；拟 Ch49，硬件单位效率不等于端到端且要确认 exact-v1 的题名、表和后版有无改动。 |
| #251 [LCM-LoRA v1](https://arxiv.org/abs/2311.05556v1) | 旧 LCM 不重收，关注少步蒸馏可否由低秩增量积累并迁移到同家族已微调模型，拟 Ch24。SDXL [作者仓历史 API](https://huggingface.co/api/models/latent-consistency/lcm-lora-sdxl/commits/main)有 11-09 01:25:54Z 的早期文件树和本窗 11-09 16:54:13Z 的 [PDF 加入](https://huggingface.co/latent-consistency/lcm-lora-sdxl/commit/c97b41c655fbcde9ced2b19dcf5f845bf25ad25a)，[公式家族作者时间线](https://github.com/luosiallen/latent-consistency-model)记 11-10 同三套制品。入库创建不定可下载时刻；需查当时空间可见性与同一正文，区别报告增量及早制品。 |
| #264 [LLM Augmented Hierarchical Agents v1](https://arxiv.org/abs/2311.05596v1) | LLM 指导要学的高层策略而非每步直接控制，部署可以只用学得策略；拟 Ch26 仅取良性块操作试验与训练/线上边界，样本效率不外推其它物理任务。 |
| Cross #280 [GPU CTC WFST v1](https://arxiv.org/abs/2311.04996v1) | 流式/离线所需吞吐不同，将 beam search 转开 GPU 并保持 WER 与接入契约；拟 Ch44 或 Ch23，核 exact-v1 比较的单/并发流、设备、可测 GPU/CPU 实时间、仓是否早公开同核心。 |

## 排除与下个停点

- #26 [GPT4All 生态 v1](https://arxiv.org/abs/2311.04931v1)完整摘要主张回顾，原训练流程已有 [Nomic 原技术报告](https://s3.amazonaws.com/static.nomic.ai/gpt4all/2023_GPT4All_Technical_Report.pdf)；先排同核心，如有实证新增再核，不能把生态项目历史当技术首发。#41 [OpenVINO 示例](https://arxiv.org/abs/2311.04951v1)题摘只示范组合现成 speculative 和 cache，没有可判新改进的资源/准确率反例，若正文另有组合收益贯穿真实配置才重开。
- #28/#99/#263/Cross #277 仅范围排除医疗；#223/#273 仅安全边界非操作性排除，不采用任何可促进攻击的操作细节或材料。#193 项明确服务混元评估，按用户暂停边界不派生候选，不访问暂停来源。
- [Meta FAIR Step by Step to Fairness](https://ai.meta.com/research/publications/step-by-step-to-fairness-attributing-societal-bias-in-task-oriented-dialogue-systems/)标 11-10，但是 [同名 arXiv](https://arxiv.org/abs/2311.06513v1)稍晚；仍可有官页早发，日期级不足以确定 BJT，补本窗官方发布或原文可公开捕获，不据较晚 arXiv 断定早页不成立。[DeepMind 情感计算具名页](https://deepmind.google/research/publications/35526/)是行为演化模型领域问题，不改本库 Agent/LLM 机制；按范围排除。
- 下一轮 #52/#87/#172 与 Cross 其余主题宽搜；Replace 优先 #414 Quantizable Transformers、#420 World Model、#457 Chameleon、#506 MALMEN、#512 LongQLoRA 的精确父子版本，只记录改变原判的增量。机构、首批独立校准和后续筛选未闭。

## 四项具名材料的定点复取

- #15 与 #40 已复取确版主结果、反向指标及实验分母，见日报 §4；新增结果仍待非作者复核。
- #264 [v1 §§3–4](https://arxiv.org/html/2311.05596v1#S4) 在高层动作分布加 LLM 先验，逐步将先验权重退火到零；MiniGrid 的对照共用既有低层技能，用完成时的稀疏 reward 比较无指导和有手工 shaping 的层级策略。仅支持这些有限任务，未报告可对齐的完整 teacher API 成本，也不证明任意低层技能自学。[同题匿名稿](https://openreview.net/pdf?id=K5MfysX15Q#page=1) 的公开索引已显示同一训练主张，论坛现有浏览器验证，未绕过。取得当时公开可见的确版及决定性实验差额才可归入本窗。
- Cross #280 [确版 §4.2/Table 4](https://arxiv.org/html/2311.04996v1#S4.SS2) 在 256 条实时流的 Triton 对照中，CUDA compact 和 GPU 声学+CPU Flashlight 的计算/队列均值分列为 30.1/24.4 和 53.7/376.2 ms，表内总 54.5 对 430.0 ms，WER 相同；不含网络和右视音频 200 ms，含过载基线而非等稳态 QPS。NVIDIA 同家族 [0.4.2 公开 wheel](https://pypi.org/project/riva-asrlib-decoder/0.4.2/) 已见 9 月 8 日，10 月 19 日 [BayLearn 接收摘要](https://baylearn-org.github.io/www/2023/submissions.html)已写 GPU 解码、DLPack、离线/流式收益与同等 WER，故不作机制首发。仅定点比对当时公开海报是否已有精确 Table 4 两个延迟分母；没有就只判断本窗的比较增量。
