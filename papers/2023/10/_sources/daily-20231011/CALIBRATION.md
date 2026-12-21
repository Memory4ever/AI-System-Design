# 2023-10-11 Daily：原首批独立实稿复核

Boyle，非这一批日报实稿作者。只核 [§§3–4 原 12 项](../../11/README.md#3-候选与判断)（11 篇固定 v1、1 个工件家族），包含同一批次中提请后核的 UReader、ICL、NOPE；不扩后补候选、GEAR 等后续排除、宽榜、机构全量或整日。没有写 Books 或签正式 §6。

## 日期与版本

11 条逐一对读 arXiv 确版 v1 提交履历与 [DataCite exact DOI 原回包](DISCOVERY.md#arxiv-入口与日期)：最早提交 10-06 20:01:33Z、最晚 10-09 17:05:25Z，均在纽约周五至周一的同一公告截线内；名义下界 10-10 00:00Z。相同 ID 的 `arxiv.content / findable` 登记上界从 10-10 01:56:16Z 到 02:27:12Z，11 个各自区间均在北京 10-10，不把注册钟当公告钟或全文全球首公开。DxPU [Crossref 原对象](https://api.crossref.org/works/10.1145/3617995)的 10-05 11:41:35Z 是创建，在线出版字段为 12-14、纸刊 12-31，各不取代 arXiv 日；v1 页脚月份也不是更早公开日。工件另以 GH Archive 事件实核，见下。

## 实稿、反侧与需修项

- [ReLU Strikes Back v1 §§3–4/Table 1](https://arxiv.org/html/2310.04564v1#S4)：OPT-2.7B 基线/s2 的 QKV 输入稀疏 0/50%、估计 FLOPs 1.8/1.1G、九任务平均 54.5/53.1。阶段一换 FFN 非线性、阶段二在归一化后加 ReLU；另一从零训练组不作为 s2 的同预算反事实。既有 Ch49 执行边界不动。通过。
- [LLM Accelerator Performance v1 §V-B.3/Fig. 6](https://arxiv.org/pdf/2310.04607v1#page=8)：64 A100 的 GAS 1→4（明确 micro-batch 1、TP 1）约 1.74×，4 MI250 约 1.2×；SN30 小本地 batch 可获益、大 batch 饱和。Fig. 6 的纵轴是 **samples/s**，不要借同页 Table III 的 tokens/s 写本图单位；正文另报 A100 本地 batch 32 的独立 sweep，不拼成同一次配置。无同质量、同软件、同设备数结论。通过，建议明记原图单位。
- [Copy Suppression v1 §§3.3、4.1/Eqs. 3–4](https://arxiv.org/pdf/2310.04625v1)：76.9% 是 OpenWebText 上 L10H7 的直接影响相对均值消融的平均 KL 回收，不是准确率；39% 是另一个 IOI 实验中两个负向头占被消融 Name Movers 下游组件 logit 差变化之和的份额。后备头不是同一补偿机制，不跨数据或架构。通过。
- [DxPU v1 §§3.4、4.2/Tables 5–7](https://arxiv.org/pdf/2310.04648v1#page=13)：1.2+1.9+3.7 μs 及 HtoD 11.2→2.7、DtoH 12.5→11.6 GB/s 均对。建议把“host→GPU 读取”明确写成 **GPU 发起 DMA 读、数据走 HtoD**，不要让数据方向替代请求方向；有限 tag/最大读请求量和 RTT 共同约束该 non-posted 路径，posted DtoH 不等零开销。单跳 V100 计时不迁多卡或 SLO。窄结论通过，Ch54 写入仍待协调。
- [Block-based Quantisation v1 §4.2/Tables 3–4](https://arxiv.org/html/2310.05079v1#S4.SS2)：**需修分母**：Table 4 的 OPT-1.3B 69.6/67.8/57.2 分别是 FP32/W6A6/W4A4 的 **五任务**平均（ARC-easy、COPA、LAMBADA、PIQA、SST2）；§4.1–4.2 提到八项候选，但排除 QNLI/MRPC/COLA 后才成该表。Table 3 的 4.9×/19.2× 是密度，WikiText2 PPL 与下游任务准确率各自分账，不是芯片实测速率。
- [UReader v1 §§3.1–3.2、§5/Table 2、App. B.2/Table 4](https://arxiv.org/pdf/2310.05126v1#page=7)：r8→r10 是局部裁剪上限 **20** 不变、加入全景图，DocVQA 64.1→65.4 而 ChartQA 60.7→59.3；r7→r8 才是提高局部图上限。DocVQA 的外部 OCR 流水线 84.7 对 UReader 65.4；86M 是可训练参数，不等整体计算。通过，建议把原稿 §4 的裁剪机制定位到 §3、把“固定 20 crops”写成上限。
- [In-Context Convergence v1 §§2–4/Thms. 3.1–3.2](https://arxiv.org/pdf/2310.05249v1#page=5)：单层单头、正交特征、人口 GD 和长 prompt 条件下，分别有均衡总体损失、失衡条件损失及对应注意力集中。测试可换任务向量但仍使用同特征分布，不是输入域外保证。**需删掉“§5 数值例”**：确版 v1 的 §5 是 Additional Related Work；必要证据是 §3 定理及 §4 阶段分析，不引用未见的实验或后版。
- [NOPE v1 §§3–5/Table 3、§8](https://arxiv.org/pdf/2310.05338v1#page=7)：GIT-LARGE 的 4.00% 是 NOPE 新测子集的精确匹配，NegP 汇总为精确匹配 9.51%、规则否定 17.92%。规则可能误计或漏计等义句，不能当视觉依据或生产幻觉率。维持报告级；通过。
- [FREE v1 §§5.2–5.3、§6/Tables 3/5、App. C](https://arxiv.org/html/2310.05424v1#S5.SS2)：实际计算积压的深层 K/V，不是复制浅层状态。SAMSum 同浅深结构、阈值 .5 的 43.92→48.65 ROUGE-L 与 SQuAD 自适应 91.90→91.82 F1、2.16× 是两个对照；后者是批 1、500 条/设置、编译、贪心解码的该表结果，保留 GPU 型号原印异常。需将实稿的 §4/§5 机制定位改为 §§5.2–5.3；§4 是原早退问题回顾。浅深一致性只从可同算位置取得，不证明对全部浅出已校准。证据可用，Ch45 待协调。
- [LLMLingua v1 §§4.1–4.2、§5/Tables 2/6](https://arxiv.org/html/2310.05736v1#S4)：示例预算和按压缩后上下文迭代重评属于 §4 方法，实稿的 §3 仅问题形式化，应更正定位。Table 2 同一 quarter-shot 组的 GSM8K 2366→117 token、78.85→77.33 EM，对应 BBH 774→110、70.07→56.85，不叫统一 20× 或近无损；Table 6 另为 GSM8K 计时，8.6/2.3s 及压缩器 .3s 如稿，印出的 3.3× 不直接由秒数得出。维持 Ch75 现有处置。
- [HyperAttention v1 §3/Thm. 1、§4/Fig. 3/Table 1](https://arxiv.org/html/2310.05869v1#S3)：固定大项掩码的非零数和取得成本、归一化列范数、去大项后非归一化行质量比以及误差条件均限制该定理；只给概率谱误差，不保证模型任务输出。单 A100 40GB、32,768 的累积 attention 时钟与单层 131k 是不同工况；ChatGLM2 替换末 0/14/28 层的 single-QA 80.63/71.32/27.07 不变。证据通过，Ch22 待协调，不把稀疏候选等同统计尾部。
- [CogVLM 公开补丁](https://github.com/zai-org/CogVLM/commit/d246b79ebb4fe92a1bbd2b8ee8ef977ff5d7ba0f.patch)：实解 [04Z](https://data.gharchive.org/2023-10-10-4.json.gz) `32436062740` 和 [11Z](https://data.gharchive.org/2023-10-10-11.json.gz) `32446176986`，对象均是当时 `THUDM/CogVLM`（仓 ID 692935244）主支公开 PushEvent；04:09:50Z 指向 d246b79、11:10:25Z 指向 [7302407](https://github.com/zai-org/CogVLM/commit/73024077fba89cd3f5a8a2c0c6b00ef402cafcb7.patch)。首件的尺寸化保存位置与评测输入方向正确，224 的 max length 是新脚本与 490 的配置区别，不是两份都改过同一既有路径；后一件只证明 CLI/Web 删除显式本地 loader 参数，不证明 SAT 当时装到哪版。README 的预期比例不是实验。工程事件通过，不签模型首发或实际运行。

## Books 协调交接

实读 [Ch45 的 RetroAttention 邻段](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)及 [Ch49 的提前退出合同](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#提前退出与动态深度必须保留未执行状态的边界)：FREE 仅拟给 Ch45 增加“深层从未执行、后续进入深层才按因果批量补算”的状态生产分支，不复制 Ch49 门控。[Ch54 异构池化](../../../../../books/part-05-inference-system/54-gpu-memory.md#从单设备-hbm-到异构近数据与池化状态)只拟加 DxPU 的方向、tag/最大读请求量和 RTT 联合验收，不接 Ch63 放置决策。[Ch22 无法重训 target 段](../../../../../books/part-02-model/22-long-context.md#无法重训-target-时draft-只能提供稀疏候选)已有选择合同；HyperAttention 只拟补保留大项之后仍估计尾部与归一化、严格绑定误差条件的分支。以上是给主对话协调的最小差额，未占写锁、未保存、未作实际 POST；不替任何后批候选或来源停点。

## 八项实际正文写前建议

以下对过确版与当前 Books 正文邻段。只授权范围供主对话协调，不是对尚未写出的字稿或写后结果签字；不改现有证据日期。

- **FREE → Ch45，RetroAttention 标记 `SF-2025-ARXIV-2508-09001` 后、Write-Gated KV 前。** [v1 §§5.2–5.3、Tables 3/5、App. C](https://arxiv.org/html/2310.05424v1#S5.SS2)：既有两侧讲已生成 K/V 的保存/读取决策；这里新增的是浅出时根本未生成的深层状态，后续确需访问时从积压浅层表示按因果批算，不能复制浅层状态、改写已提交 token，或由此认定与全深解码等价。按层核补算与峰值、浅出和突发连续深算及输出质量；回退固定全深。SAMSum Table 5 的复制 43.92 对补算 48.65 ROUGE-L（同门槛 .5）足够，SQuAD 2.16× 不必进书；Ch49 持有门控合同。
- **DxPU → Ch54「从单设备 HBM 到异构近数据与池化状态」，放在验收引言后、阵列非均匀段前。** [v1 §§3.4、4.2/Tables 5–7](https://arxiv.org/pdf/2310.04648v1#page=13)：GPU 发起 non-posted DMA 读，读取数据走 HtoD；并发 tag × 最大读请求大小除以 RTT 是该模型的读上界，反向 posted write 不是同一等待模型；单跳 V100、200 Gb/s 原生→远端 HtoD 11.2→2.7、DtoH 12.5→11.6 GB/s。验收读写分开、方向/拓扑/并发完整记录；不足保本地，不能推任意拓扑或 SLO，不接 Ch63 放置政策。
- **HyperAttention → Ch22，`SF-2026-ARXIV-2605-15508` 后、「检索信号也可以只改变…」前。** [v1 §3/Thm. 1、§4/Fig. 3/Table 1](https://arxiv.org/html/2310.05869v1#S3)：旁边是候选硬掩码与密集重加权；新分支保留大项后，对剩余 softmax 分母及加权 V 做采样近似，而非丢掉尾项。定理受归一化列范数、剔除大项后非归一化行质量比、掩码尺寸/取得费用和误差条件约束，是概率谱误差不是质量担保。尾层替换 0/14/28 层的 single-QA 80.63/71.32/27.07 保为反侧；保 dense 回退，不能用单 A100 attention 计时代替完整服务。
- **SKR → Ch76「Retrieval Router 选择的是检索系统，而不只是文档」，现有 query-only 的成本/回退段后、hop 数反例前。** [v1 §3.1/Eq. 4、Table 1](https://arxiv.org/pdf/2310.05002v1)：新增的只是监督人口：同一 reader/问题分别跑无检索和带检索；无检索正确归 known（即便加检索弄错），无检索错而加检索对归 unknown，两边错从监督丢弃。不是内省真值或在线拒答，必须按全流量（包括双错）及更换 reader/retriever 后复验，必要时回退已验固定策略。text-davinci-003 五任务均分 kNN 68.15 / 总检索 66.36 / 不检索 65.48，只是该协议；不重述章首已有的成对净收益定义。
- **IdleViT → Ch23，`SF-2026-ARXIV-2606-31903` 段后、事件流例子前。** [v1 §3/Fig. 3、§4/Table 1](https://arxiv.org/pdf/2310.05654v1)：现段在完整视觉 encoder 之后跳过语言主干算子；本项位于视觉 encoder 内，每层只让选中 token 真正进入推理 MHSA/FFN，余项按原 index 还回，下一层可重选。微调为 token-cut loss 算全注意力图，不能拿推理省时签训练；Table 1 DeiT-S、V100、batch 128、k=.7 为 2476.8→3361.3 img/s，top-1 79.8→79.6。位置映射/稀疏调度/质量不合，退密集 encoder；不写固定 token 删除或 LLM prefill。
- **MAGVIT-v2 → Ch23「量化单位、预测符号与实际码费」，现有 FSQ 标记后、MGVQ 前。** [v1 §3.1/Eqs. 3–5/Fig. 1、§3.2/§4.1、Table 5b](https://arxiv.org/pdf/2310.05737v1)：现段已覆盖免学习向量查表和容量非码长；只补二值符号位形成名义词表后，生成消费者可用两个 2⁹ 读出头预测子索引，而非一个 2¹⁸ 头；这不自动证明位独立、码流更省、重建与生成同向。Fig. 1 的既有 VQ 反向趋势可留；Table 5b 2.65→2.48→1.34 是 128² 重建 FID 分阶段，不是生成 FID 或单因果，再分开验消费训练/真实码率/退旧 codec。
- **PNC → Ch23「有序前缀的覆盖与下游可预测性」，失真预算段标记 `SF-2025-ARXIV-2507-07995` 后、随机截尾学习反例前。** [v1 §§V.D–E、VII/Figs. 6–10](https://arxiv.org/pdf/2310.05306v1)：邻段是固定模型前缀或调用方失真预算；新点是发送按优先序、接收只用截止前已经收到可独立解码的完整 feature，缺失通道零填给重建/分类；前缀计数不等于字节数、耗时或分类 SLA。到达周期 300/500/700ms、2,000 张 ImageNet、下一图第一个 feature 到达触发停止，只限定该试验；宽裕时 Progressive JPEG 接近。不把经验优先序写成逐图最优；保固定码流/更长前缀或不输出不够充分的结果。
- **DiffuSeq-v2 → Ch24「连续高斯去噪迁往离散文本时，采样路径也要重验」，`SF-2026-ARXIV-2604-02028` 后、稀有词重启段前。** [v1 §§3.1–3.2、§4.5/Table 2](https://arxiv.org/pdf/2310.05793v1)：与相邻连续重采样及整条轨迹重启不同，只补训练/反程配对地把部分已加噪位置换成可学习连续向量，连续求解器加速另算。QQP BLEU 24.11、去 clamp 23.98、不在采样中加入该扰动但保留训练身份 20.50；非精确离散逆核、非无偏输出、非全吸收态初始化，不把混合设置下的 800× 归给此噪声。保原求解器及离散 diffusion/AR 回归路径。

## 新增 21 项的非作者候选与证据回读

对实际 §3/§4，不复签自己上节的写前建议。21 个精确 DOI 的原始 DataCite 记录（`arxiv.content`、`findable`、`registered`）用仓库 `arxiv_publication_date.py` 逐个复算；唯一 v1 提交均在目标来稿组，纽约 10-09 20:00 EDT 的允许下界为 10-10 00:00Z，上界逐项为 01:55:55–02:27:33Z，均在 BJT 10-10。复用 [DISCOVERY 的两组单篇原链](./DISCOVERY.md#续查游标与代表排除)，不认建档/mtime 为公告，不把结果扩成全球首公开或补齐 New/Cross/Replace。Lemur 的 v2 时钟不替 v1，GEAR 和 CCN 具名早稿另见下节。五项有写入候选的源证据见上节；SKR、IdleViT、MAGVIT-v2、PNC、DiffuSeq-v2 的实稿对照及保留反侧均可用；PNC 的“下一幅输入”严格说是接收端看到下一图的首个 feature，MAGVIT 的写入锚点用本回执的现有 FSQ 段后，不重复加免码表概述。DiffuSeq-v2 消融准确定位在 §4.5/Table 2。

| 普通项 | 确版、实稿反侧与 Books 处置 |
| --- | --- |
| [OPTIMA](https://arxiv.org/pdf/2310.04550v1) | **需改机制措辞**：§3 Eq. 6 的 reward 是跑若干步被选模块后、按原值归一化并截断的**全模型蒸馏损失**下降，平均 DKL、隐藏表示及注意力三项，不是选中模块的独立任务 loss。§4.5/Table 1 CoCa-Tiny12 五 seed 中位数 NLVR2 80.4→81.3、COCO CIDEr 116.8→121.2；Table 1 的 inference speedup 对教师，Fig. 3 不支持模块越多越好。保局部调度，仅报告。 |
| [MemWalker](https://arxiv.org/pdf/2310.05029v1) | §3、Tables 3–4/Figs. 3–4：预建摘要树与实际叶段读出分开。15% 是发生回退的路径比率，70% 只在这些路径中答对；70B LLaMA 2 Chat 59.9→52.0 是要求理由的反退，非同一 reader 的恢复率。Ch76 层级导航已区分摘要、真实原片和回读费用，已有覆盖。 |
| [Scaling Studies](https://arxiv.org/pdf/2310.05350v1) | p.2–3/Table 1 六个数和固定有效 batch/步数通过；每点取 fastest observed s/step，8 节点反慢，通信/数据装载只是解释线索。Ch39 Stage 3 的 gather、时延与实际 profile 已有覆盖。 |
| [SFT Data Composition](https://arxiv.org/pdf/2310.05492v1) | §3/Table 1：两个 GSM8K 差额和 33B 只练数学 57.9 均可用；后段按 `k=1/256` 重放的工作点不构成样本暴露恒定的单变量因果。不要借正文另述代码 25.5 代替表内数。Ch29 replay 与多切片验收已覆盖。 |
| [BioKaLMA](https://arxiv.org/pdf/2310.05634v1) | 仅核传记与出处通用评估。§5.2/Table 5/Fig. 4 正确性 95.5→93.9、引用召回 57.1→20.4、NA 召回约 15% 是分开的量；不是改进生物能力或网页普适评价。Ch76「答案覆盖、引用支持与来源信用分别验收」已覆盖。 |
| [Automatic LLM Evaluation](https://arxiv.org/pdf/2310.05657v1) | §§2.2–3.4/Tables 1–2：固定指标下仅分→先分析后给分，Topical-Chat grounding 无 auto-CoT 的两种相关量正确；其它属性/数据不能背书统一有益，评分理由不授事实独立性。仅报告。 |
| [Talk Like a Graph](https://arxiv.org/pdf/2310.04560v1) | §3/Table 2：同图下变措辞，42.8→60.8、边计数 5.6→4.4；PaLM 62B CoT 边存在 46.6→38.6。受控小图、局部 prompt 对照，不能支持现实规划；仅报告。 |
| [Uncertainty-Aware ICL](https://arxiv.org/pdf/2310.04782v1) | §§2.3–3.1/Table 1：1,000 SciQ validation 作测试；LLaMA Log-sum 条件正确率/回答率/全题乘积对齐，若只比 77.2% 与 66.9% 就丢拒答分母。§3.1 对 AUROC 高低方向的文字互相抵触，维持不采。仅报告。 |
| [CriticBench](https://arxiv.org/pdf/2310.04815v1) | §5/Table 1：只核 GSM8K，三组 SC@64/SC2@64 的差额通过；自查按置信阈值另付调用，候选数相同并非等总耗费，不能承担独立验证。仅报告，不延伸到安全测试。 |
| [Lemur](https://arxiv.org/pdf/2310.04870v1) | §3 Thm. 3.1、§5.2/Table 1a：仅采用有效规则链达 SUCCESS 蕴涵所编码的程序不变量；工具 UNKNOWN 无证书。133 个普通程序功能判定，10 分钟上限 68 对 107，0.34/24.9 s 各自成功人口；长尾 177 提案，不以较高解出数宣称同延迟。Ch80 独立检查与命题边界已有覆盖，不采用漏洞分析。 |
| [ITRG](https://arxiv.org/pdf/2310.05149v1) | §§2–4/Tables 1–4，§3.1 每个 dataset 抽 500；Table 1 对的是 5-shot、最后一轮 T=5。NQ 29.8→38.0 与 TriviaQA refine 80.6 vs refresh 79.4 都对；生成段落 answer recall 不算来源。Ch76 已分派派生状态与原件；固定预算证据仅报告。 |
| [FOLK](https://arxiv.org/pdf/2310.05253v1) | §§3–4/Tables 2–3：HoVER 指定 Wikipedia→开放搜索是变来源，60.35/54.66 是 4-hop Macro-F1；2-hop 66.26 反不及 71.00。没有结构化蕴涵证明；Ch76 逐 claim 绑原件和独立支持已有覆盖。 |
| [MuggleMath](https://arxiv.org/pdf/2310.05506v1) | §§3–4/Tables 4–5/Fig. 5：表 4 是 GSM8K 域内且一组 decode 上限 512 对普通 256；表 5 的迁移支路还真的见过目标 MATH，须写成“含 MATH 训练”而非纯零样本域外转移。关于 AugGSM8K 不单调/部分 LLaMA2 仍获益的实稿边界成立，仅报告。 |
| [Planning Tokens](https://arxiv.org/pdf/2310.05707v1) | §§2–3/Tables 1–2：Llama2-13B 的 N/A 31.0、General 32.8、SQ-VAE 34.3、Arithmetic 27.4 通过；General 在每步前加统一 learnable token，参数增加小于 0.001% 不说明生成近免费。仅报告，不签外部计划。 |
| [Program Testing Ability](https://arxiv.org/pdf/2310.05727v1) | **限定“最高”的比较轴**：v1 Table 3 GPT-3.5-turbo 的 71.03% 是 Oracle 参考程序提示列，另有 Self-generated 72.45%，不作总表最大。Table 5 仅收同一模型会产对/错实现的题，模型间题数不同；测试的 pass、覆盖与独立等价证明分开。仅报告普通功能验证。 |
| [Meta-Learning Transformers](https://arxiv.org/pdf/2310.05884v1) | §4 Prop. 1 与 §5.2–5.3/Table 1：线性替身的输入条件不证明原模型，pair/non-decrease 与 whole sequence 必须分开，且末层被划到 predictor；loss 图另按第五位置及末值阈值筛样。四个比率无误，不升格隐式优化定律。仅报告。 |

仍需作者实稿更正：上表 OPTIMA reward 和 Program Testing 比较轴；旧组回读时 Block Quantisation 仍写“八任务”，ICL 仍写“§5 数值例”，并未被上一回执消去。UReader（§3 方法、20 是上限）、FREE（§§5.2–5.3 方法）、LLMLingua（§4 机制）、Accelerator（Fig. 6 是 samples/s）定位建议仍适用。作者改后只需回读涉及这些点，不重审其它行。

## 代表排除与未开放的归属

- GEAR 05205：对读 [PMLR 2023 正文](https://proceedings.mlr.press/v202/wang23aj/wang23aj.pdf#page=2) 与 [arXiv v1 §§3–4](https://arxiv.org/html/2310.05205v1#S4)，零拷贝读取和 RDMA 及引言 35 对 6 GB/s 的旧实验均同在；§4.1/Fig. 5 的 33.0 对单节点 6.73 GB/s 是更具体人口，不替换引言或签训练倍率。早稿排除通过。
- Diagnosing Catastrophe 05644：对读 [CCN 编号 1256 原件](https://2023.ccneuro.org/view_paper0f17.html?PaperNum=1256)固定附件和 [arXiv v1](https://arxiv.org/pdf/2310.05644v1)，CIFAR-10→CIFAR-100 十任务/五划分、三种读出与 Procrustes 约解释一半差距、宽度效应在早稿已存在。未核所有版面，不重收该命题。
- Step-Back： [DeepMind 页](https://deepmind.google/research/publications/50274/)确写日期 10-09、TimeQA 34%，其所链 [arXiv exact v1](https://arxiv.org/abs/2310.06117v1)写 27%，且提交 `10-09 19:48:55Z` 已过周一截点。保持 arXiv 不入本窗、机构支路未确版；仅待窗内带日的固定公开正文，不从目录反推发布。
- ELM 04475：10-06 `05:27:28Z` 的来稿和 10-10 `01:54:08Z` 的登记上界不能缩到单一日。原件 Fig. 2/Table 1 的外部协同表示映射有信号，但不因日期邻居入表，不改日期；仅凭该版实际公告或带日期正文恢复。
- GPT-Efficio 04573：v1 §3、§4/Tables 1–2、§6 给权重置零与微调，不给同条件稀疏 kernel、实工件大小和端到端前向；保部署增量不足的排除，不与 ReLU 激活证据拼表。

本段不代 §2 全来源闭环、OAI 版差逐项结论，也不是整日 §6 或 Books 实际写后。未执行论文代码、复现测试或使用暂停源。

## 独审交接：复用与待分配

- **父子与早件：** 可直接复用本回执的 CogVLM 首件与后续补丁（两个公开 PushEvent 锁定主支，不另计家族），以及 GEAR、Diagnosing Catastrophe 的同命题早件对照。后二者是去重，不是本窗重要修订通过。Step-Back 实读的是 DeepMind 目录与 arXiv exact v1，不是 arXiv v1/v2 父子差异。没有我独立读毕的 arXiv Replace 父子稿可补签；[作者的 Replace 定点交接](./DISCOVERY.md#replace-定点交接)原样复用作线索，不重做、不改计数。
- **机构：** 独立实核只到 Z.ai 的 CogVLM 工程事件与 Google DeepMind 的 Step-Back 具名叶；前者不补 GLM 历史目录或安装行为，后者不补 Google Research 历史目录及发布时钟。其它机构保 [作者实际读到的子集](./DISCOVERY.md#第二轮机构回读)，不转记为非作者实核，也不扩大来源覆盖。
- **Books：** [八项实际正文 PRE 建议](#八项实际正文写前建议)可供写者使用。仍待分配确切字稿与窄写 ownership：Ch45 FREE、Ch54 DxPU、Ch22 HyperAttention、Ch76 SKR、Ch23 IdleViT/MAGVIT-v2/PNC（三个不同段落）、Ch24 DiffuSeq-v2；每处落盘后各等非写者实核正文和相邻段。现有建议不是对未落稿字句的批准，也没有任何本组实际 POST。
- **其余待分配：** 作者收尾后，仅回读已修的实稿点；若分派版差独核，优先拿到 QA-LoRA、LLM-Adapters、AttrScore 的当窗精确版公告，再复核已有的具体差额。其余父子仅沿作者列出的窄队列；没有新原件的机构/分类榜和 Step-Back 按现有重开条件，不另派全量重扫。

## 作者修订回读与 §2 抽核

**非作者回读结论：以下九个具名修正通过。** 逐条对实际 [日报 §4](../../11/README.md#4-证据与知识整合)，复用本回执各条已核的 exact-v1，不重做未变化的证据或日期：

- LLM Accelerator：Fig. 6 为 `samples/s`，不借相邻表的 `tokens/s`；A100 的 micro-batch 1、TP 1 与独立 batch sweep 分开。Block Quantisation：Table 4 是五任务，三个格式的均值仍绑定此表。UReader：机制移到 §§3.1–3.2；r8/r10 同为裁剪上限 20，加入全景图和 r7→r8 提高上限分开。ICL：Thms. 3.1–3.2 + §4 阶段分析，不再声称 §5 数值实验。LLMLingua：机制归 §§4.1–4.2，Table 6 秒数不与 Table 2 质量或印刷倍率拼接。
- OPTIMA：Eq. 6 已写被选模块参与训练后全模型蒸馏损失的相对下降及截断，区分 KL/隐藏表示/注意力与选中模块自身任务 loss。Program Testing：Table 3 的 GPT-3.5-turbo 71.03% 限 Oracle、72.45% 限 Self-generated，Table 5 不是跨模型同题人口。
- FREE、DxPU 已随后实存：FREE 定位 §§5.2–5.3，续深时实际按因果顺序补算而不复制浅层、回改已提交 token；两个表的任务/配置仍分开。DxPU 明确 GPU 发起 DMA read、完成数据走 HtoD，反向写入 posted；带宽/RTT、ACM DOI 建档与正式在线出版边界保留。这里只签日报修正，不签其 Books 文字及 POST。

**§2 独立抽核：四行，不代其它日源或整日。**

- **SRC-BYTEDANCE-SEED，行内补一个可读子集，整源仍受阻。** 实解析已存 `asd1011-institution-seed`、`asd1011-institution-seedBlog` 与 `asd1011-x-seed{1,2,p1,p2}`，确为 `total=0, has_more=false, next_page_token=""`，无实体。这与相邻日独立存下的英文请求结果并不等价：复用其请求形状，在同一个 [2023 论文 URL](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 实发两次，无 header 为 0；只加 `x-tt-locale: US`，业务状态 0、`total=11`、11 个唯一 `ArticleMeta.ArticleID`、无下一页。按 `ArticleMeta.PublishDate` 转 BJT，最近邻 ID 17 为 09-09 00:00、ID 16 为 10-20 00:00，10-10 零实体；这个数字只适用于现可枚举的英文回填目录，不是 2023 当时的公开日证。相同 header 的 [博客查询](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true) 仍为 0、无实体，不宣称历史博客为零。两个论文响应由请求条件区分，不是两个同口径历史档互相否定。建议作者在 §2 保留原空响应及明确加入英文子集，历史官方目录/当窗具名技术叶仍待恢复；不扩 AI for Science。
- **SRC-OPENAI，数字通过，整源仍受阻。** 用 XML item 的 `pubDate` 逐条解析保存件 `asd1011-institution-openai` 与新取 [官方 RSS](https://openai.com/news/rss.xml)，均为 1,481 个 item、1,481 个可转 BJT 时间、10-10 零条；保存件窗前为 10-03 15:00 DALL·E 3 system card、窗后为 10-11 15:00 三案例。两份响应字节不相同，不称同一捕获。[官方 API 更新账](https://developers.openai.com/api/docs/changelog.md#october-2023)十月小节只列 10-06、10-16。两子集均不替代 Research 研究目录。
- **SRC-META-AI，受阻边界通过。** 保存的 `asd1011-res-meta` 为 45 字节不可用提示，不是空研究列表；[出版总入口](https://ai.meta.com/research/publications/)本次也只读到不可用提示。[长上下文官方叶](https://ai.meta.com/research/publications/effective-long-context-scaling-of-foundation-models/)标 09-27、与 arXiv 2309.16039 同题；[Connect/Llama 叶](https://ai.meta.com/blog/llama-2-updates-connect-2023/)亦标 09-27、属生态/渠道更新，不把两件窗外叶当目标窗覆盖。本次不另查 Blog 各页；待 FAIR 同期可枚举目录或确日原件。
- **SRC-XIAOMI-MIMO，不适用通过。** [小米发行人一季报第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)明确其首个开源大语言推理模型 Xiaomi MiMo 于 2025 年 4 月推出，[官方模型仓](https://github.com/XiaomiMiMo/MiMo)与该身份相符。这是合同所列 MiMo 源在目标窗不适用，不是因网页打不开，也不推断 2023 年小米没有其它 AI 活动。

未改 README/Books/State，未签整日 §6。Books 实际 POST 与 revision 由已分配人员处理；机构抽样发现的新报告级待同步点只有 Seed 的英文目录子集。

## Pascal：Carver 四处实稿独立 POST

**复核结论：4/4 局部通过。** 顺读落盘的四个唯一 `source-family` 标记所在段及各自直接前后段，回对 fixed v1 的必要方法和实验。未打开实现复现；不签其它 Books 改动、日报同步、来源覆盖或整日 §6。

- **IdleViT `SF-2023-ARXIV-2310-05654`｜[Ch23 实稿](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1149)。** [v1 §3.2/Fig.3、§4.1/Table 1](https://arxiv.org/pdf/2310.05654v1#page=8)确版：视觉 encoder 内，仅所选 token 推理走 MHSA/FFN，闲置 token 按索引放回且后层可重选；训练给 token-cut 仍计算整张注意力图。DeiT-S 的基础 k=.7 对应分阶段 [1,k,k²,k³]，不是所有层 .7；单 V100、B128 的 2476.8→3361.3 图/秒及 top-1 79.8→79.6 都归该配置。语义和回退既接前段「视觉 encoder 后语言主干跳算子」，也未侵入后段事件数据分派。
- **MAGVIT-v2 `SF-2023-ARXIV-2310-05737`｜[Ch23 实稿](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L480)。** [v1 §3.1/Eqs.3–5、Fig.1](https://arxiv.org/pdf/2310.05737v1#page=4)为 sign/整数索引；[§3.2/§4.2](https://arxiv.org/pdf/2310.05737v1#page=5)明示两组 embedding 求和、各以 2⁹ 类输出头代单个 2¹⁸ 类头。[Table 5b](https://arxiv.org/pdf/2310.05737v1#page=9)的 ImageNet 128² 2.65→2.48→1.34 是逐项重建 FID；Fig.1 的旧 VQ 反侧不替代生成端独立评价。实稿不说少位置、真实码位独立或真实码流更短；承接前方 FSQ 的量化而不覆盖后方 MGVQ 的多码本和有序截尾。
- **PNC `SF-2023-ARXIV-2310-05306`｜[Ch23 实稿](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1068)。** [v1 §§V.D–G、Fig.3](https://arxiv.org/pdf/2310.05306v1#page=7)中，下一图首项**在发送端编码就绪**，发送端停止旧图并发停止信号；接收端消费当时完整可解码的特征，缺失通道补零后再重建与分类。实稿正确区分了这两处，旧 PRE 的「到达」仅是试验叙述的简写，不作接收端触发。各特征可独立熵编；[§VII、Figs.6–10](https://arxiv.org/pdf/2310.05306v1#page=10)的 2,000 张 ImageNet、300/500/700 ms 周期及宽裕下 JPEG 接近只限试验。两侧分别是调用者失真预算和随机截尾不保证新增信息；本段只补链路上的真实前缀，不授逐图最优或 SLA。
- **DiffuSeq-v2 `SF-2023-ARXIV-2310-05793`｜[Ch24 实稿](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L2205)。** [v1 §§3.1–3.2/Eqs.2、4](https://arxiv.org/pdf/2310.05793v1#page=2)为先加高斯、再替换部分位置为同维可学习软吸收态，反程去噪输入施加同类扰动；不是全吸收态起点或精确离散逆核。[§4.5/Table 2](https://arxiv.org/pdf/2310.05793v1#page=4)的 QQP BLEU 24.11/23.98/20.50 是所列 clamp/去 clamp/采样去扰动三设定，去扰动仍保相同训练身份，不扩大为普遍无偏或等费。实稿单列数值/求解器/步数影响，不写速度倍率；与前段从前向噪声重采样、后段为稀有词固定条件整轨重启均分责。

## Pascal：ELM 准入与两项重要修订独立回核

- **日期。** 独立实取 [20231010060629 cs.AI/new 同期回放](https://web.archive.org/web/20231010060629/https://arxiv.org/list/cs.AI/new)，实读 `announced Tue, 10 Oct 23`、New/Cross-lists/Replacements 三段及页尾 #369。[#76](https://web.archive.org/web/20231010060629/https://arxiv.org/list/cs.AI/new#item76)确为 `2310.04475`、`cross-list from cs.CL`，其 [arXiv 版本史](https://arxiv.org/abs/2310.04475)表明同期只有 v1，取代上面 ELM 的日期隔离。[#289](https://web.archive.org/web/20231010060629/https://arxiv.org/list/cs.AI/new#item289) `2304.04704` 与 [#307](https://web.archive.org/web/20231010060629/https://arxiv.org/list/cs.AI/new#item307) `2305.18507` 均在 #247–#369 Replace 段且标 `(replaced)`；官方版本史分别只有当批 [10-06 18:29:26 UTC 的 v2](https://arxiv.org/abs/2304.04704v2)、[10-07 08:07:46 UTC 的 v2](https://arxiv.org/abs/2305.18507v2)。三项归北京 10-10 来源窗、10-11 Daily；快照时间不作实际发布秒数，本检查不等于其它榜或整日覆盖。
- **#76 ELM：准入 2+2+2=6，仅报告。** [v1 §§2.2、3.1、4](https://arxiv.org/pdf/2310.04475v1#page=3)：两层 MLP 把外部向量映成与文字 token embedding 同空间的一个输入位置；电影文本语义向量和仅由评分做协同过滤得到的用户向量用两个模型分别解释，输出监督由 PaLM 2-L 制备，消费者从 PaLM 2-XS 起步。只有第一阶段冻结消费者、训练 projector，第二阶段联合微调，不能称全程冻结或即插即用。先准入再评分：重要替代是把无显式语言语义的行为表示接入文本模型并能另验行为排序（2）；跨独立表示生产者、生成消费者和输出评测边界（2）；能复用的是将描述可读和保留行为信号分别验收（2），不是 MovieLens 数值本身。
- **ELM 证据边界与 owner。** [§3.2/Table 1/§4、Figs.3–4](https://arxiv.org/pdf/2310.04475v1#page=5)：SC 把生成文本用同源 DLM 回嵌后算 cosine；BC 另由文本 ranker 的排序对照记录的 MovieLens 评分排序，独立的是对照信号，不是域、评分数据谱系或所有评估模型。24 项电影任务的留出测试中，`summary` 的 SC/BC 为 0.91/0.94，`common with nn` 为 0.77/0.46（BC 在此用 Spearman，人评另列）。实看 Fig.3：插值电影用 SC、插值用户用 NDCG，ELM 与拿到文字示例的 PaLM 2-L/GPT-4 输入不同，且虚拟实体没有真实评分可验；Fig.4 仅画两个电影任务的 SC，包含 Forrest Gump 插值和 CAV 外推，部分曲线在远端下跌，不是行为或任意坐标泛化。已读 [Ch12「固定模型也可以接收经过训练的连续输入」](../../../../../books/part-02-model/12-embedding.md#固定模型也可以接收经过训练的连续输入)及直接两侧：GAG 已分开外部 producer、anchor projector 与固定消费者；PPFT 已分开连续 prefix、两阶段适配与真实效用。ELM 的接口变化不超此覆盖，独有收益和行为对照仍是单一 MovieLens 域下的受限实证，且需评分嵌入、合成文本监督、两阶段适配和单独评测。不补 Ch12，不把 SC、行为排序或流利叙述当偏好真值。
- **#289 POMP：重要修订通过，仅报告，不重复家族评分。** [v1 §3.2、§5.4/Table 8](https://arxiv.org/pdf/2304.04704v1)已有按类别采样、对采到的负 logits 加 margin、随 K 调整及移除修正的对照；不是 v2 新造机制。[v2 §4.4/Table 9](https://arxiv.org/html/2304.04704v2#S4.SS4)新做 `K×m` 扫描，K 含真类和 K−1 个负类；用 CLIP ViT-B/16 在 ImageNet-21K 上预训练 prompt 后，10 个跨数据集分类准确率均值在固定 K 内，m 从 1 到 1.5 时 K=319 为 66.2%→66.5%，K=1000 则 67.0%→66.4%。只支持给定 K 的最佳**所测** margin 不同，不是等预算比、通用最优或检测/分割增益。与实读 [Ch23「配对范围、正负关系与不变性」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#配对范围正负关系与不变性)对照，新表没有改变负类支持或读出合同，也没有足够的新预算/迁移证据改变现有判断；不写 Books。
- **#307 Code Prompting：重要修订通过，仅报告，不重复家族评分；需纠正旧表归属。** [v1 §§4.2–4.3/Table 1](https://arxiv.org/pdf/2305.18507v1#page=5)的 zero-shot code 是模型自行完成符号题，**没有**独立 Python 行；v1 §5.2/Table 2 已有 Python 解释器的 few-shot 算术。到 [v2 §4.3/Table 1](https://arxiv.org/html/2305.18507v2#S4.SS3) 才有单列 Python 的 zero-shot 符号题对照，不能说两行都在旧表。另 [v2 App.D/Table 26](https://arxiv.org/html/2305.18507v2#A4) 新测五套 few-shot 算术的模型自行给答案：gpt-3.5-turbo 的 GSM8K 77.62%、MultiArith 96.83%；同版 §5/Table 2 的解释器加 self-debug 配置为 80.59%、97.33%（后一行数值 v1 已有）。这是两种求解配置的最终答案准确率，并非单一解释器开关、程序实际执行正确率，也不给同效、等费或替换工具的承诺。实读 [Ch78「从生成文本到环境转移」](../../../../../books/part-07-agent/78-tool-calling.md#从生成文本到环境转移)及双 gate 入口，表未检验授权、环境效果或输出验收，不构成 runtime 机制增量；不写 Books。

范围仅为上述确版、原榜行、必要 owner/相邻文字；未运行代码或复现，不签实稿 §6、Books 写后或整日验收。本轮只追加独立回执。

## Codex（10-21/25 独审对话）：主对话四处 Books 实稿独立 POST

本对话非四段写入者，逐项实读唯一 source-family 正文、直接两侧与固定 v1，分工不覆盖 Boyle/Pascal 已签范围。**三项通过，HyperAttention 待改后复核；不签整日。**

- **FREE [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L646)：通过。** [v1 §5.2、Table 5](https://arxiv.org/html/2310.05424v1#S5.SS2) 为补算浅出时未生成的深层 K/V，非取回、浅层复制或改写已交付 token。SAMSum 同浅深结构、阈值 0.5 的 43.92/48.65 正确；两侧 RetroAttention/Write-Gated KV 分别是已有状态补算与长期准入。保补算峰值、独立质量验收及固定全深回退。
- **DxPU [Ch54](../../../../../books/part-05-inference-system/54-gpu-memory.md#L877)：通过。** [v1 §3.4 Eq. 1、§4.2 Table 7](https://arxiv.org/html/2310.04648v1#S4.SS2) 的 GPU 发起 non-posted DMA read、HtoD 完成数据、tag×每请求最大字节数÷RTT 与反向 posted write 分责正确。单跳 V100 11.2→2.7、12.5→11.6 GB/s 不代多卡尾延迟；接池化引言和后方介质内部非均匀，不侵调度归属，关键读仍可留本地。
- **HyperAttention [Ch22](../../../../../books/part-02-model/22-long-context.md#L558)：待改。** [v1 §3 Algorithms 2–3、Lemma 2/Thm. 1](https://arxiv.org/html/2310.05869v1#S3)：分母精算大项、采样估计余下行和；其后按 V 行范数另采样，近似**整个**加权 V 乘积，不是只近似尾项。把首句拆为这两步，并把定理条件明确为行归一化后列的平方 L2 范数与去掉大项后未归一化行和的最大/最小比；保掩码稀疏、取得费用与概率谱误差边界。两侧硬掩码与 dense 重加权的对举、Table 1 反侧 80.63/71.32/27.07，以及减少替换层或回退精确 Attention 可保。这是对旧 PRE 概括的精确收窄。
- **SKR [Ch76](../../../../../books/part-07-agent/76-rag.md#L2097)：通过。** [v1 §3.1 Eq. 4](https://arxiv.org/html/2310.05002v1#S3.SS1) 的二值口径下，直答正确即“不必检索”；直答错且检索后对才归需要；双错弃自监督、不从线上验收剔除。位置接 query-only 路由成本与 hop 数反例，保配置变更后重验和固定策略回退，不是模型内省真值。

## Codex（10-21/25 独审对话）：三组 Replacement 原件回读

仅给主对话写实稿使用，不签尚未回读的稿件、Books 或整日。实解析 [10-10 06:06:29Z 的 cs.AI 原榜回放](https://web.archive.org/web/20231010060629/https://arxiv.org/list/cs.AI/new) 的三处 `(replaced)` 和 `Replacements for Tue, 10 Oct 23` 栏头。子版都在该批次唯一提交，故归北京时间 10-10；下列 UTC 是提交钟，不是发布钟。未查 #323 SoT。

- **[#318 SAR](https://web.archive.org/web/20231010060629/https://arxiv.org/list/cs.AI/new#item318)，[v1](https://arxiv.org/pdf/2307.01379v1) → [v2](https://arxiv.org/pdf/2307.01379v2#page=9)**（[10-09 14:26:59Z](https://arxiv.org/abs/2307.01379v2)）。v1 已有 SAR、RoBERTa 及温度消融（旧 Table 3）；v2 §5.4/Table 3、App. D 新增句相似度模型敏感性。以 OPT-13B 生成器一行为例，SE 0.725；SAR 用 RoBERTa / MiniLM / MPNet / OPT-13B 相似度分别为 0.753 / 0.741 / 0.740 / 0.733 AUROC。RoBERTa 是旧方案参照，新增为替换相似度模型的比较；AUROC 是区分排序，不是概率已校准、回答准确率提高或检索/额外相似度成本可忽略。
- **[#330 PlatoLM](https://web.archive.org/web/20231010060629/https://arxiv.org/list/cs.AI/new#item330)，[v2](https://arxiv.org/pdf/2308.11534v2) → [v3](https://arxiv.org/pdf/2308.11534v3#page=7)**（[10-09 15:39:21Z](https://arxiv.org/abs/2308.11534v3)）。v2 ReaLM 已有 free、WizardLM、Dolly 引导及这三种的评价，不能说新发下种机制或首次使用 Dolly。v3 §5.1/Table 3 增 trainable Socratic + ShareGPT 及 static ChatGPT + ShareGPT 具名对照。对同表 trainable free，ShareGPT 在 MT-Bench 是 5.6494 vs 5.3325，但 Vicuna-Bench 是 8.0963 vs 8.4288；Dolly 为 5.5744 / 8.4925，Evol-instruct 为 5.0106 / 8.0488。± 属重复 GPT-4 评价的均值/标准差，不证明独立训练重复；种子、训练集构成和成本不同，不称人源种子或 trainable 分支在两榜普胜。
- **[#341 MetaMath](https://web.archive.org/web/20231010060629/https://arxiv.org/list/cs.AI/new#item341)，[v2 §4.4/Table 4](https://arxiv.org/pdf/2309.12284v2#page=8) → [v3 §4.7/Table 4](https://arxiv.org/html/2309.12284v3#S4.SS7)**（[10-09 16:22:17Z](https://arxiv.org/abs/2309.12284v3)）。v2 三行样本数都明列 7,473，原始 SFT / 错误 / 正确为 41.6 / 43.6 / 47.3；v3 报 41.6 / 43.6 / 52.2，只把正确组报告值改高，未解释为何变值。v3 删样本数列，段落只明示错误组抽 7,473、与原始训练集等量；不能据 v3 单独确认正确组仍为 7,473 或同一训练运行。错误样本胜原始 SFT 已是旧结果，正确组仍优；中间步骤可能有益是作者解释，不是逐步监督的独立因果证据，不批准训练使用错误轨迹的通用处方。

## Codex（10-21/25 独审对话）：HyperAttention 定点复核

- **两步机制改稿通过。** 实读 [Ch22 L558 及两侧](../../../../../books/part-02-model/22-long-context.md#L558) 和 [日报 §4](../../11/README.md#hyperattention-v1)。现稿已分开算法 2 的分母（精算大项、采样估计剩余行和）与算法 3/Lemma 2 的乘积（采样概率按 V 行范数平方，估计整个加权 V 乘积）；两项矩阵统计量的改写正确。硬掩码和 dense 重加权邻接不变；Table 1 的 0/14/28 层反侧及恢复精确 Attention 的回退保留。
- **整段 POST 尚有一句，日报另需同步 §3。** [固定 v1 §3，Theorem 1](https://arxiv.org/html/2310.05869v1#S3)给定掩码后，谱误差条件是行归一化后最大列的平方 L2 范数、掩码外未归一化行和的最大/最小比及所述精度；掩码非零数与取得耗时约束**总运行时间**，不直接进入谱误差保证。现 Ch22 L558 和日报 §4 仍把掩码稀疏度/获取代价列作误差条件，宜拆开。日报 §3 贡献栏仍写「归一化后尾部采样」，宜改为「分开估计归一化分母与整个 attention–V 乘积」。不重核其他三处已通过的 Books；不改书、日报或日期，不签整日。
