# 07-30 首六项：原文证据与 Books 判断

只覆盖 07-29 BJT。六项已通过[非作者首批准入](INDEPENDENT_ENTRY_20261123.md)，下文是作者实读，未代签证据、Books PRE 或 DAY；无实现复现。评分不变。

## UloRL · 2507.19766

`SF-2025-ARXIV-2507-19766` · [精确 v1 §3.1–3.5、§4、表 1–2、图 2/4/5](https://arxiv.org/html/2507.19766v1#S3) · 6 / 标准完成。

- 约束是极长输出拖慢同步。Alg. 1 区分遇到 EOS 入 experience、只到单段上限留前缀待续、到总上限仍入 experience；§3.5 给截断轨迹零奖励，不是把该样本隐去。SAIS 使用各段生成时的 behavior 概率，POIS 则把比率的旧策略分母指定为本轮 rollout 策略，只有末段真是该策略生成。图 2 对应一个 Qwen3-30B-A3B、4K/32K/64K 曲线，在作者设置下 POIS 比 SAIS 好，另试 SAIS 加宽上裁剪发生熵爆；不证明把历史分母换掉等价、无偏或普适。
- §3.2 Eq. 9–10 说的是 outcome reward 等于 1 且预测概率过阈的 token，只在熵低于目标时屏蔽，非笼统的“正优势 token”；恒屏蔽的实验另伴熵持续上升。Eq. 10 印出的熵项少了通常熵定义的负号，保留正文条件，不转为精确实现。表 1 在 64K、同模型的 1/2/4 段为 1240/774/601 秒每训练步，不是总训练或同质量交付净速。按 §4.1 和表 2 标签，128K AIME-2025 / BeyondAIME（作者 avg@32）为 82.8/60.2，去动态 mask 为 78.6/57.1；85.1/61.9 对应另加 YaRN 的 140K 行，不归给 128K 或 scheduler。
- 续写缓冲、旧策略概率、截断失败、生成式验证与训练都要计费；对应步时表未给出可迁移的完整资源和服务口径。Books **已有覆盖**：`TRAIN-GRPO` [Ch33 Partial Rollout](../../../../../books/part-04-training-system/33-grpo.md#partial-rollout减少-straggler也把-trajectory-变成持久状态) 已区分预算停止/失效、前缀持久状态、真逐段分母及同步退路；POIS 和动态 mask 是受限实验，不用它们替换此合同。

## Flora · 2507.19786

`SF-2025-ARXIV-2507-19786` · [精确 v1 PDF §3、图 3、§4–5、表 3–5、附录 C](https://arxiv.org/pdf/2507.19786v1) · 5 / 标准完成。

- 在已有短 instruction/response 上按领域选择 template，把已有答案编成标签，改变检索目标、问题相对位置和/或示例条件。图 3、§3.2 的目标中模型在 SFT 学习生成已经有标签的长模板答案；没有证据说 Flora 在构造这批数据时另请教师生成新答案。这里纠正题摘阶段措辞；基础短样本标签、模板、训练本身都不免费，理论可拼接不认证真实长程依赖。
- 表 3 的 Llama-3-8B / QwQ-32B 分别改变位置配置并微调；QwQ 的 LongBench v2 仅作者 reasoning-mode 自测。表 4 增强版本以 50k 样本、正态长度抽样方案对照，配比与短样本替换仍不同，不证明训练 tokens/成本完全相等。表 5 长度分布对照各用 8k 个样本；原 8k 上下文的 Llama-3-8B 基线在 LongBench v1 为 38.93、短任务均值 46.37，选定长度分布一行是 49.23、44.82，不能说短能力无损。不要用不能覆盖长输入的基线在 LongBench v2 的零作为架构性能结论。
- Books **仅报告**：`TRAIN-DATA` [Ch27 Tokenizer、切分与 Packing 的边界](../../../../../books/part-04-training-system/27-data.md#tokenizer切分与-packing-的边界) 已要求区分窗口利用率和条件共现、记录样本与标签谱系；该文新增的是几种可复查的模板与受测长短分布，尚无新的通用数据接纳规则。不写模型训练目标章。

## HCAttention · 2507.19823

`SF-2025-ARXIV-2507-19823` · [精确 v1 §3.1–3.3、Eq. 2–5、表 1–3、§4.1–4.3](https://arxiv.org/html/2507.19823v1#S3) · 7 / 深入完成（论文披露命题，不代表精读执行代码或复现）。

- GPU 按相同 feature 分组建立 query–K 码本 LUT，以每行 K 的压缩索引累计 score，再做近似 softmax；Eq. 4 排序后选择到累计概率阈值为止的最小集合。送下去的是**选中位置与权重**，CPU 上的完整 V 由 CPU 取子集并做加权和；并非把选中的 V 行搬回 GPU 求 attention，Eq. 5 也不是对选中项另做一次 softmax。把「本步不读」与「永久删除、物理回收」分开。
- 表 1(a) 50/25/12.5% 是 GPU KV 账，不含 host V、码本完整元数据、排序/softmax workspace 等系统总账。§3.3 的 102.4 MB 是假设 20% 保留率算的权重张量大小，不含同步、位置索引和完整往返费用。按 §4.1 定义的预算读表 2：Llama-3-8B-Gradient-1048K 在 25% 档 LongBench 均值同为 43.2，但 NarrativeQA 26.1 vs 26.6；12.5% 均值为 42.5。Llama-2-7B-32K 在 12.5% 均值 40.0 vs Full 42.0。表 3 关闭 K 量化和 V offload，只在 Llama-2-7B-32K 比较阈值；0.9 时平均选 15.6%，不能用它估异构通信或净速。4M 例是单张 80GB A100、`g=32`、FlashAttention2 对 1024K window 做 prefill 的可容纳展示，不是 4M 准确检索、端到端时延或吞吐。附录 C 是论文实验环境（2× Xeon 8358P/1TB RAM/A100 80GB），不代填 4M 个例的占用、batch 或 SLO。
- Books **暂缓，送窄 PRE**：唯一 `INFER-KV-CACHE` Ch45，拟放[「Eviction 与 Offload」](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload)的磁盘压缩索引取回完整 KV 之后、视频 CacheFlow 之前。另核了「Structured knowledge」下的 CPU/GPU 各自 attention 后合并、GPU selector 后补取 V 行，以及「压缩表示」中的 K 查表。现有组件各自成立，但没说明可以反转每步的 payload 方向、让 V 不跨回读取侧，同一段不重复推导 LUT 或 top-p。待独立读 §3.2 Eq. 2–5、§3.3、对照，确认近文无同义已覆、确认此差额才写。
- 窄拟文（未写 Books）：当加速端保留 K 的可查询表示、冷端保留原 V，还可把每步跨设备载荷从 Value 行改为选中位置和近似权重，让冷端按同一层、头和位置原地求加权和。[HCAttention v1 §3.2](https://arxiv.org/html/2507.19823v1#S3.SS2)以压缩 K 的概率质量提出读集；少读 V 既不意味着释放冷端 V，也不保精确注意力。需同时计入全 K 评分/排序、两向载荷与等待、冷端容量和随机读取；短上下文、读集过大或重要位置漏选时保留本地 dense 或已验分层读法，不用可装下的长度认证质量和净速。唯一来源标记为本节 source-family；仍待 PRE。

## CaliDrop · 2507.19906

`SF-2025-ARXIV-2507-19906` · [精确 v1 §3 Eq. 1/Alg. 1–2、§4 表 1、§5 表 2/图 3](https://arxiv.org/html/2507.19906v1#S3) · 6 / 标准完成；定点隔离伪代码歧义。

- Prefill 选择后，将被降级 KV offload 而不是删除，另存旧 query、冷分区的 softmax 归一质量和部分输出。用同一 query 计算两个分区时可按 Eq. 1 合并；给新 query 用的是旧读数的近似，不是按项精确读回。按 §3.2 正文，高相似用旧统计、低相似召回以当前 query 刷新并合并、中间不补。Alg. 2 低相似分支使用的公式仍印成 (Q_{-1}) 却把 anchor 更新为 (Q_t)，且伪代码分母的缩放写法与注意力正文不同；不把此处拼成可执行实施或精确更新证明。
- 表 1 LLaMA-3-8B-Instruct / 热 KV Size 128 的 SnapKV 均值 43.39→45.15，Lcc 60.29→56.19。该预算不匹配 host KV、缓存的输出/归一质量及搬运。§5.2 的速度实验另为该模型 SnapKV、热 size 256、batch 4、输出 128；更频繁召回或更长输入吞吐降低，不能拿质量表分母推速度。阈值、允许 offload 的上限和层/输入依赖都留在受测环境。
- Books **仅报告**：`INFER-KV-CACHE` Ch45 已有[残余 mass 共归一](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#用-exact-entries-与残余-mass-共同归一化)、[漂移触发 cold recall](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从不可逆-eviction-到可恢复的分层-recall)，并在「双向更新」场景明确保存 query 相关的部分输出和 log-sum-exp、刷新/回退。CaliDrop 是把两条既有选择用在 AR offload 的有限证据；三分支和具体阈值不构成新合同，尤其不能把相似当精确性门。

## Post-Completion Learning · 2507.20252

`SF-2025-ARXIV-2507-20252` · [精确 v1 方法 Eq. 1–6、表 1–3、评价/消融](https://arxiv.org/html/2507.20252v1) · 6 / 标准完成。

- 完成标记分开作答与训练后缀。SFT-R 的交叉熵覆盖 think/answer；SFT-E 以 think/answer/标记为上下文，监督 evaluation/reward，用 GPT-4.1 教师造完整后缀。RL 作者每题组采 8 个完整序列，用外部真值/格式规则以及预测与真实规则分值的 (1-L_1) 一致性奖励；部署评价在完成标记停止，不采后缀。该规则可以是独立可核标签，但模型的自评分及解释不是独立裁判。
- 表中平均完整 67.93、joint SFT+RL 64.87、其加 eval 输出 65.93；去 eval SFT 67.02、去一致性 66.08。对照支持此组合有用，不证明某一因果机制覆盖全部增益，表内两个无 eval SFT 设定的开关不足以解释不同报数，不合并为同一运行。训练成本包含教师、双监督、完整 RL 后缀与规则评估；不输出后缀不认证等 TTFT、生成长度、训练算力或跨任务可靠。
- Books **仅报告**：`TRAIN-RLHF` [Ch31 长度奖励与训练段落](../../../../../books/part-04-training-system/31-rlhf.md#长度奖励改变学习支持不只是节省输出)已实述分别监督生成和自评、独立终局 verifier、训练/测试读数分开。完成标记加 SFT mask 是具体 recipe，不提升为另一条通用信用机制；停止实现仍是 Ch20 的职责。

## Length Representations · 2507.20398

`SF-2025-ARXIV-2507-20398` · [精确 v1 §§3–5、表 2/4/5、图 2/3](https://arxiv.org/html/2507.20398v1) · 5 / 标准完成。

- Probe 多个模型的隐藏状态回归摘要长度；干预不是 probe 本身。在 Llama-2-13B-Chat 等受测设置，选择第二层 attention 输出隐藏单元，以强预测 top-k 和弱预测 smallest-k 对照，缩放应用于各生成输出位置而非 prompt。只改首输出位置无效；zero-shot 的 Priming 最一致，普通/单写目标长度并不稳定缩短。论文的 GQA 家族零样本 top-k 基本不能控制，所测微调后出现变化；跨架构比较不是 GQA 结构的隔离因果对照。
- ΔCR 是生成和参考摘要的压缩率差，不是逐条精确长度；ROUGE-L 不是事实保全。表 5 的 Llama-2-13B Priming 窄人评分中，零样本 +10 的 informativeness 3.63，原倍率 1 为 3.70，显示信息/长短 trade-off；不把该差额误写成表标注的显著性对照。要计 probe/白盒介入和可能的微调，未测成生产长度/SLO 控制。
- Books **仅报告**：`MODEL-MULTI-HEAD-ATTENTION` Ch15 是激活观察的归属，`MODEL-SAMPLING` [Ch20 EOS、停止条件和最大长度](../../../../../books/part-02-model/20-sampling.md#eos停止条件和最大长度)拥有硬部署边界；该实验不是单头功能定位或新停止规则。不在二处重复写。
