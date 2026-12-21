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

## 12-19 确版、早制品和独立送审

复算本日保存的 512 行同期原榜 SHA-256 与原记录一致。以下只处置具名事项，不回写独立回执；窗为 UTC `[2023-11-09 16:00, 2023-11-10 16:00)`。

### 先核两个既有家族

- **#42 Prompt Sketching：窗前可取得核心代码，表 2 的早稿版本仍需核。** [LMQL PR #254 的实际合并事件](https://github.com/eth-sri/lmql/pull/254)显示 10-29 已把 `ef703b8` 合入公开主支；[固定源码](https://raw.githubusercontent.com/eth-sri/lmql/ef703b8d7210da908e84f1e16458f0497de1faf9/src/lmql/runtime/dclib/decoders.py)确有 `beam_var`，越过固定段后再以变量分组评分；不是从 PR 标题或分支 Git 时钟判断机制。旧源证明相关实现已公开，不证明本论文确切执行参数、表 2 或评测协议已经公开。另由 [OpenReview 官方题名查询](https://api2.openreview.net/notes/search?term=Prompt%20Sketching%20for%20Large%20Language%20Models&content=title&limit=10)得到同题 ICLR `D0zeqL7Vnz`，`readers=everyone`、`odate=1697213872796`（北京时间 10-14），同核心题摘已较早公开；同题附件两个正常入口不足以获取确版表 2。保留 11-10 arXiv 行和原技术证据，暂不采用为本窗正面新增，不进 Ch51；只凭当时确版的表 2 或可定位、足以改变采用的 v1 独有差额重开。已有固定实现不再请求。
- **#251 LCM-LoRA：确认本窗确有实质报告，不是权重首发结论。** [GitHub Archive 11-09 16Z](https://data.gharchive.org/2023-11-09-16.json.gz) 给出 `33230697867`、`public=true`、`16:56:26Z`（BJT 11-10 00:56:26），head `73087b75b95b`。[固定报告](https://raw.githubusercontent.com/luosiallen/latent-consistency-model/73087b75b95cdd29ed46daaccaea4f2fd92e7e2a/LCM-LoRA%20Technical%20Report/LCM-LoRA-Technical-Report.pdf)与 [HF 固定报告](https://huggingface.co/latent-consistency/lcm-lora-sdxl/resolve/c97b41c655fbcde9ced2b19dcf5f845bf25ad25a/LCM-LoRA-Technical-Report.pdf)均已有 p.4 的 3.5B/197M 与 p.5 的风格合成图和不同 solver 约定，文本数据与 [arXiv v1](https://arxiv.org/pdf/2311.05556v1)相符，不能声称 arXiv 独有或三个文件逐字节一样。[窗前 Git 时钟的 14:22Z 固定卡](https://huggingface.co/latent-consistency/lcm-lora-sdxl/raw/23c96eeacf17270e176797549c2d6791b71ddf01/README.md)已有 LoRA 可叠加的示例，但无同表、同图和完整对照；时钟本身不证当时可见。[11-09 21:43:55Z 原始 HF 卡面](https://web.archive.org/web/20231109214355id_/https://huggingface.co/latent-consistency/lcm-lora-sdxl)已在本窗，并非窗前捕获。保论文层窄命题、原评分和日期，Books 仍仅报告；只有窗前已公开含同表/图的确版才重开报告归属，权重历史不能替代。

### 五个父子版的实际差分

| 原榜和精确修订 | 作者处置与请求独立核验 |
| --- | --- |
| #414 [Quantizable Transformers v1](https://arxiv.org/html/2306.12929v1)→[v2 表 3、附录 B.6–B.7](https://arxiv.org/html/2306.12929v2#S5.T3) | 拟窄准入，不重收 clipped softmax/gated attention。v2 新 OPT-350M/1.3B 和更低比特；1.3B 的 W8A8 PPL 989.6±175→29.95±.42，FP16 12.13→12.21 反退，AWQ/其他强校准不在同表。B.6 的有限微调同时改变门与 FFN activation 正则，表 9 是 FP16 和幅度统计，不是量化后微调的 PPL。B.7 BERT 的 W6A8 min/max 与 MSE 另呈，不把校准器差异当 bit-width 优势。对 Ch14/Ch49 最多是精确量化评价边界，拟仅报告，不转为部署性能。[NeurIPS 正式稿](https://papers.neurips.cc/paper_files/paper/2023/file/edbcb7583fd8921dad78adecfe06a99b-Paper-Conference.pdf#page=9)同表，接收条目不等证据早发；请核同期论坛确版是否已公开这些新增实验。 |
| #420 [World Model Backbones v1](https://arxiv.org/html/2307.02064v1)→[v2 附录 G 表 9](https://arxiv.org/html/2307.02064v2#A7.T9) | 增量确为 S5 作为同框架替换；Four Rooms 501 context/500 query，S4WM/S5WM reconstruction MSE 1.7/1.3，generation MSE 44.0/19.2；同表 Ten Rooms 224.4/159.2，不签实际规划成功、训练预算匹配或通用记忆。Ch25 的 action-conditioned rollout 与状态正确性分责不被有限仿真改写，拟仅报告。**先保留归属**：官方 OpenReview 题名接口给 `GDYuzX0rwj` 于北京时间 11-03 已公开，同题 [NeurIPS 正式 PDF 表 9](https://proceedings.neurips.cc/paper_files/paper/2023/file/e6c65eb9b56719c1aa45ff73874de317-Paper-Conference.pdf#page=10)已含 S5；现有公开字段不能锁定 11-03 的确版 PDF，附件直取与编辑 API 受阻。重开只取该时点版的 Table 9 有无，或本窗独有新证据。 |
| #457 [Chameleon v1](https://arxiv.org/html/2310.09949v1#S6.T3)→[v2 §6.2／表 3、图 10](https://arxiv.org/html/2310.09949v2#S6.SS2) | 重要勘误和新模型。同十亿条原向量，SYN-512/1024 的原始字节 4096/8192→2048/4096 GB，PQ+ID 40/72 GB 不变；精确匹配 FP32 十进制字节口径，不是压缩算法新收益。图 10 用单 FPGA 延迟样本最大值加假定的 LogGP 网络，多节点估计不是真机集群 trace。按作者 SYN-512 切片，相对单节点无 batching 的 median +54.5%，batch 64 +7.9%；不合成跨模型、网络或 SLO 保证，§6.3 既有 RALM 曲线不重收。Ch76 的向量/压缩码账及同 recall QPS/P99 分责已读，具体模型、勘误与假设留日报，拟仅报告。 |
| #506 [MALMEN v1](https://arxiv.org/html/2311.04661v1)→[v2](https://arxiv.org/html/2311.04661v2) | 对读题摘、方法和实验表，原 normal-equation 聚合、内存解耦及多事实评价均在父版；可定位差分是摘要链接尾标点，不见采用层增量。排除该次修订，不引入随后 v3。 |
| #512 [LongQLoRA v1 表 6](https://arxiv.org/html/2311.04879v1#S3.T6)→[v2 表 6](https://arxiv.org/html/2311.04879v2#S3.T6) | 表注纠正 `shit short attention` 的拼写；原 PG19 8.51/7.96、Proof-pile 3.07/2.73、1000 步及训练/推理不同 attention 的边界原已存在，正文段落和表值相同。按非实质修订排除，不把拼写修正当推理策略变更。 |

### 同日余项的证据和限制

- **#34／#264 的早稿从匿名线索升级为已知的早公示。** [LooGLE 题名接口](https://api2.openreview.net/notes/search?term=LooGLE%20Can%20Long-Context%20Language%20Models%20Understand%20Long%20Contexts&content=title&limit=50)给 `rtzUW1FU3H` 的 `odate=1697213872796`，[匿名稿 §3](https://openreview.net/pdf?id=rtzUW1FU3H#page=3)已有长短依赖设计；[北大题录](https://ir.pku.edu.cn/handle/20.500.11897/677509)将事件标为 11-07，但不替当时附件版本。保原候选日期，暂缓精确量化增量和 Books。#264 的 [官方论坛](https://openreview.net/forum?id=K5MfysX15Q)题名 API 给出 `odate=1697849374401`、全体读者，核心已见同题；不入表，唯一重开是可定日、可比对的 MiniGrid 定量版或 arXiv v1 独有证据，不复述其它具身用途。
- **#52 [C3M v1 表 1](https://arxiv.org/html/2311.05014v1#S5.T1)：** 同 RoBERTa/CEBaB，转换数据切片里纯瓶颈 task F1 79.29，加入 concept mixing 81.91，原 PLM 82.64；concept F1 与前两者分别 92.23、98.5，不能由标签可预测度代证原模型机制或等真实监督。拟 2+1+2=5，限局部评价、仅报告，待独立校准，未写 Books。
- **#87 [Rationalizers v1 表 3–4](https://arxiv.org/html/2311.05085v1#S7.T4)：** 拟 2+2+2=6，仅取可分离的防误信评价。CSQA 321 个已错预测，后置审阅拦到 166 或 187；分母是原错题，不是全题准确率，不能忽略对本来答对的误拦和额外采样，亦不把“更像证据”当解释模型内部因果。只局部报告，不改 Ch66 发布判据，待独立校准。
- **#172 [RepQ v1 §§4–5](https://arxiv.org/html/2311.05317v1#S5.T2)：** 只保范围边界：实验是重参数化卷积视觉分类/超分，ONNX 风格融合不能外推 LLM 权重；表 4 仍有 QAT 费用，ACNets 的 RepQ-BN 195%/BNEst 150% 对 Plain 100%，不能由推理图更短推出训练便宜。不作为本窗基础模型系统候选。
- **Cross #280：** [BayLearn 当期目录](https://baylearn-org.github.io/www/2023/submissions.html)只提供摘要及制品，不提供可核同一 256 流 Table 4 的早期海报或原始记录。独立审可评该比较增量，但不要入表为机制首发；若历史海报同数则只去重受影响项。Cross #277–316 题名按主题复核，#290 的 Whispered ASR、#291 多体群集为特定应用，通用分类题名未给新的模型系统接口；受限材料不展开。

### Daily 来源定点补查

- OpenAI [官方 RSS](https://openai.com/news/rss.xml)解析 1,481 项，`pubDate` 换算源窗为零。续查找到 Research `_payload.js` 两条当窗索引，[11-09 18:09:42Z](https://web.archive.org/web/20231109180942id_/https://openai.com/research/_payload.js)实取 gzip、解码 199,791 bytes，静态读 20 个 `publicationDate`、2022-05-28～2023-10-03，无本窗；11-10 07:53:54Z 重放、实际 Twill API 的 CDX 请求均超时。只关闭 RSS 与首屏实际切片，不声称全天无研究条目。Google [DeepMind 目录 p8](https://deepmind.google/research/publications/page/8/)跨 11-14/11-10/11-08，其中 11-10 所见一项已按领域排除；Google Research 论文历史目录仍不由它替代。
- FAIR 旧域同期 exact CDX 命中 3 个首页：[11-09 17:15:12Z](https://web.archive.org/web/20231109171512id_/https://research.facebook.com/)实取 83,275 bytes；[11-10 05:52:41Z](https://web.archive.org/web/20231110055241id_/https://research.facebook.com/)实取 82,862 bytes；11-09 18:42:49Z 回放超时。两份实际首页均是 LLaMA、Presto 等六张精选和三条旧新闻；published 索引 `/publications/` exact CDX 空，所见精选不是具名 Fairness 论文或全站发布记录。
- Seed [2023 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)用 `x-tt-locale: US` 返回 11/11、`has_more=false`，实际日期邻项 10-20 SALMONN 和 11-18 Make Pixels Dance。此可枚举目录的本窗切片处理完毕；有历史独立站具名原件才重开，不承诺所有旧团队制品迁入。
- [Qwen](https://api.github.com/search/issues?q=repo%3AQwenLM%2FQwen+is%3Apr+created%3A2023-11-09T16%3A00%3A00Z..2023-11-10T15%3A59%3A59Z&per_page=100)、[Qwen-VL](https://api.github.com/search/issues?q=repo%3AQwenLM%2FQwen-VL+is%3Apr+created%3A2023-11-09T16%3A00%3A00Z..2023-11-10T15%3A59%3A59Z&per_page=100)、[PaddlePaddle/ERNIE](https://api.github.com/search/issues?q=repo%3APaddlePaddle%2FERNIE+is%3Apr+created%3A2023-11-09T16%3A00%3A00Z..2023-11-10T15%3A59%3A59Z&per_page=100)源窗 PR 查询均 HTTP 200，`total_count=0,incomplete_results=false`。仅关闭新开 PR 切片；历史模型卡/API 日志并未恢复，不能用空 PR 签技术发布为零。
- DeepSeek [Coder 主干](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-09&until=2023-11-11)列表的 `cae2ab37` 显示 BJT 11-10 17:47:42 Git 时钟，[确版 patch](https://github.com/deepseek-ai/DeepSeek-Coder/commit/cae2ab3765bc307c2dd641ebf78e6474fc38adb5.patch)只新增 33B Instruct 人评以外的 HumanEval 使用文档，不含新分数、匹配对照或权重变化；不立候选。其它可见变更在源窗前；官网快照仍缺。
- 智谱 [GH Archive 12Z](https://data.gharchive.org/2023-11-10-12.json.gz)给 #258 开帖事件 `33252561944`，base `bae8899f`、head `75f90e01`，`12:05:19Z` 同 head 关闭、下一秒主线有 PushEvent。其[开帖差分](https://github.com/zai-org/ChatGLM3/compare/bae8899fba0eba5b3918471b1ae0e684ab59a0cd...75f90e01491bd7480a51ec24d09fc293e3280880.diff)和 #256/#257/#259/#260 的具名入口分开。WebSocket 几次提案是同传输 demo 家族，不等产品协议发布或重新训练；#258 是 API/demos 路径及响应接口调整，不复述工具执行或把文档当兼容性和部署证书。GitHub 事件已完成局部核查，官方 Research 本窗实体仍缺。
- Anthropic、Meta、MiniMax 与 Moonshot 的待件仍是 11-10 同期官方研究目录、可读具名技术正文或可定日的原始公告；Moonshot 的组织 API 本轮 403 不报零。Meta 公平性页面标 11-10 但只有日期级、同稿 arXiv 在后，需有时区可限定本窗的公开正文记录；日期保留不进入候选或书稿。其余当日 arXiv New/Replacement 仍依主题确定补检边界，不把 512 行变成逐项全文队列。

### 后续八个具名主题点

从当日 gzip 的标题和主次分类补筛解码、分布式、相对位置、视觉控制与联合评价。只对能改变判断的材料打开必要正文；#250 保持安全边界排除，不展开。

| 原榜 | 确版及当前判断 |
| --- | --- |
| #154 | [MBMBR v1](https://arxiv.org/pdf/2311.05263v1#page=6)，§§3–5/Table 2–4。去重支持上对序列模型概率再归一而非计重复频次；WMT19 德英 16 候选下 nucleus 31.90→32.43、ancestral 27.75→27.43。已入主表，不由 KL 一项外推实际效用；OpenReview `qDUaH9xHVV` 晚于 2023（UTC 2024-06-06）。[10 月已公开的一般 MBR 框架](https://arxiv.org/abs/2310.01387)不作为本方法首发；这里只采明确的参考权重差额。 |
| #215 | [LLaVA-Plus v1](https://arxiv.org/html/2311.05437v1#S4.T5) 是给定工具结果与不调用都有监督的多模态后训练；Table 5 不是模型原生感知或工具执行安全测量，仓与论文的 `11/10`、`11/11` 日标也不能单独界定 UTC 或本窗。先见 [同题论坛](https://openreview.net/forum?id=IB1HqbA2Pn) `odate=1697213872796`（BJT 10-14）；原 PDF 路由进入验证。只接受能绑定早公开点的固定实验表或本窗确凿的新对照，不从当前项目重计。 |
| #275 | [AA-Scaling v1](https://arxiv.org/pdf/2311.05610v1#page=15) 的 Table 4 同 LLaMA-13B / 64 A100 扫并行布局，但 kernel 与 checkpointing 也变化，不以横比 MFU 认证单一布局。已有 [同题论坛](https://openreview.net/forum?id=Y0AHNkVDeu) `odate=1698494383000`（BJT 10-28）；PDF ID 触发验证。只核早版 Table 4／可定位同工况差额，不拿当版代理其它节点数或拓扑。 |
| #276 | [Absolute Win v1](https://arxiv.org/html/2311.05613v1#S3) Table 1 中 Hiera-L/MAE 的 224→256，全局绝对插值的 85.6→85.2 对拆为全局和重复局部模板的 85.7→86.0；不是控制精确相同位置参数的结果，不移植到文本长上下文。[同题 ICLR note](https://openreview.net/forum?id=IPhm01y9a9) `odate=1697213872796`（BJT 10-14），按 ID 的旧附件入口遇验证；当前可索引 PDF 不绑定 10-14。只接受早公开确版 Table 1 或带日期的本窗独有证据重开。 |
| #68 | [arXiv v1 Table 1](https://arxiv.org/pdf/2311.05043v1#page=7)和 [GCPR 2023 会务 PDF Table 1](https://www.dagm-gcpr.de/fileadmin/dagm-gcpr/pictures/2023_Heidelberg/Paper_MainTrack/024.pdf#page=7)同一训练免费语言生成解释任务、同 GQA-REX/VQA-X 表；不以词面相似证明解释忠实，也不把会务 PDF 的采集时钟作首发。仅当某个独有新增对照有原证才重开。 |
| #23 | [集体决策 v1 §§4–5](https://arxiv.org/html/2311.04928v1#S5)的多轮趋势来自模拟参与者；人评只看一个合成会议、两组建议及分组的可接受性，没有真实会议落定、少数决策权或同环境多臂基线。该受限调查不新增项目运行时机制，不入表。 |
| #183 | [u-LLaVA v1 Table 4/§3](https://arxiv.org/html/2311.05348v1#S4.T4)把特殊 token 的状态投影给 SAM，作者明确以 LISA 为同构前提；主表比较专用器与不同 MLLM 训练，不能隔离联合监督的一般作用。未获能独立改变 Ch23 连接器选型的配对，不因多任务覆盖单列为结构增量。 |
| #118 | [RAPID v1](https://arxiv.org/abs/2311.05160v1)实际题摘对象为日志异常、冻结 PLM 与近邻 token 特征，不是 LLM Serving 或模型监控基座的通用设计；不把普通检索方法加行业数据当新系统机制。 |

三条历史论坛边界只隔离具体差额，不据截图或现验正文填日期、不入 Books。#154 的作者采用域与书稿仅为提案，送非作者逐项复核。

### 具名修订的相邻确版对照

从同一原榜抽取与推理预算、生成约束、训练及协作直接相关的修订。只取以下相邻版本的对应段落和表；未把学科宽表改成全面版本审计。

| 榜位 | 原件、差额和决定 |
| --- | --- |
| #365 | [v2](https://arxiv.org/pdf/2302.04023v2) 已有通用推理分项、幻觉及对话后编辑。[当前 v3](https://arxiv.org/pdf/2302.04023v3) 的 §6 脚注却将 GPT-4 API 评价标为 11-27，晚于原榜 11-10。不能据当前 PDF 认定这些 GPT-4 对照曾在本窗可见；原有 2022-12 的 ChatGPT 评价不重收。要改变采用，需 11-10 同期可绑版正文及其真实评测时间。 |
| #369 | [v1](https://arxiv.org/pdf/2302.10093v1) 已有说话指令和传感时序 early prediction 的同一组数字（Google-13 在 75% 档 E-RNN 88.42、B-DISTIL 89.31）及有界中断的 RESCHED 对照；[v2](https://arxiv.org/pdf/2302.10093v2)扩展表述和附录，不把同一弱学习条件、FLOPs 对照和已有表当新结果。 |
| #386 | [v3 Table 1、§5.4](https://arxiv.org/pdf/2304.07880v3) 对 [v4 Table 2、§5.3](https://arxiv.org/pdf/2304.07880v4)：7B 葡萄牙语 native NPM 20.2→43.4、翻译集 45.8→53.6 和英语 50.10→49.02 都已在父版。v4 的整理、数据污染约束和新版局限不产生新的匹配因果对照，不重收。 |
| #413 | [v3 §4.3/Table 5](https://arxiv.org/pdf/2306.11167v3) 与 [v4 §4.3/Table 5](https://arxiv.org/pdf/2306.11167v4) 对齐原、打乱和 WordNet 三人口的 GPT-4 zero-shot 全解数 6/59/471；同组答案判分也已在父版，不将更新版式或回填会务当新干预。 |
| #425 | [v1](https://arxiv.org/pdf/2307.05439v1) 的约束生成与同一合成拟合表不重收。[v2 Figure 4 与 §5.1](https://arxiv.org/pdf/2307.05439v2#page=7) 新增支持域内的前向混合成本实测，超立方体/单纯形上的拟合趋势不是一般复杂度证明；亦不采用领域应用。官方 [OpenReview 确题记录](https://api2.openreview.net/notes/search?term=Metropolis+Sampling+for+Constrained+Diffusion+Models&content=title&limit=10) 的 jzseUq55eP 早在北京时间 11-03 02:28:11.392 公开、附件固定路由 403。只在找到当时可核的 Figure 4 或能确定为 11-10 独有的合成混合对照时重新评估；当前不支撑本窗正面证据、Books 或无遗漏断言。 |
| #466 | [Wonder3D v2](https://arxiv.org/pdf/2310.15008v2) 与 [v3](https://arxiv.org/pdf/2310.15008v3) 对照：首页署名及机构变化，§§4–5 跨域扩散、对比组和指标文本一致，不重收。 |
| #478 | [v1](https://arxiv.org/pdf/2311.00153v1) 到 [v2](https://arxiv.org/pdf/2311.00153v2)增写人机分派与消融**计划**，仍无执行人的受控试验、失败条件或真实结果；不是新系统证据。 |
