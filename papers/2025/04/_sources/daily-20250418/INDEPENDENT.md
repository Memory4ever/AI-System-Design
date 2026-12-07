# 2025-04-18 独立复核

## 首批准入与代表排除

复核者：独立 Codex（仅本批非作者）。范围：DISCOVERY 所列十项及三条代表样本，未做正式证据、Books、来源总覆盖或日级验收。实际重算 `/private/tmp/aisd-0418-cs-20250417040455` 与 `/private/tmp/aisd-0418-cs-20250417133247`：两档 SHA-256 同为 `20c95a4d05235b82b95d52080ad6895e93e028dd7f0ca419a06b0b326e756ee8`。[原榜](https://web.archive.org/web/20250417040455id_/https://arxiv.org/list/cs/new)日期头 2025-04-17，New 364 / Cross 39 / Replacement 283；用已实际出现的 New 条目归北京 04-17 公告，不将精确 v1 页的提交时间当公告。独立读取具名完整榜摘并打开十个 exact v1 题摘/历史，#4 虽 04-10 提交仍在此完整日榜；#37 v2 04-17 16:46:07Z 是提交且已经越过北京日界，禁止倒灌到本批。

| New / exact v1 | 准入、评分及核读边界 |
| --- | --- |
| [#4 SFT or RL?](https://arxiv.org/abs/2504.11468v1) | 同意 3+2+2=7。相同来源的视觉推理数据不等于同样本/难度，论文确实比较 SFT、RL 与组合，并改动奖励信号；轨迹特征不是因果读出。作者 [项目仓](https://github.com/UCSC-VLAA/VLAA-Thinking)提及 04-07 榜分，不等于同一作者正文；保留前置榜分与稿件归属区别。 |
| [#37 ReTool](https://arxiv.org/abs/2504.11536v1) | 同意 3+3+2=8。数学计算结果确实进入多步 rollout；将冷启动、任务结果奖励和工具调用成本分开，400/1080 步不能当全训练费比较，工具接入能力也不是执行授权。 |
| [#40 NodeRAG](https://arxiv.org/abs/2504.11544v1) | 同意 2+2+2=6。异质节点设计使图检索消费的对象粒度可变，不止泛称「图+RAG」；正式核节点角色是否确实进入查询、索引/检索成本和 judge 条件。 |
| [#70 DFloat11](https://arxiv.org/abs/2504.11651v1) | 同意 3+3+2=8。权重无损编码和在线 GPU 解包跨存储和运行时；只在相同运算条件讨论位一致，CPU offload 对照不外推到 GPU 已全驻留场景。 |
| [#119 Climbing the Ladder](https://arxiv.org/abs/2504.11741v1) | 同意 2+2+2=6。 AIME24 的题目与错误层次是有用诊断而非单榜分；核分层是否事后、题量以及风格/训练量的可比性。 |
| [#123 CPU–GPU Coupled Inference](https://arxiv.org/abs/2504.11750v1) | 同意 3+2+2=7。launch/queue trace 找到随 batch 换位的瓶颈，提示小批和大批选择不同；平台同时换了 CPU/GPU/互联，融合只核所测路径。[ISPASS 接收页](https://ispass.org/ispass2025/accepted-papers.php/)可证接收，不能单独证早已公开完整正文。 |
| [#128 Shared RAG-DCache](https://arxiv.org/abs/2504.11765v1) | 同意 3+2+2=7。用排队空档提前生成、实例间共享磁盘 KV 是可改变规划的系统设计；证据先限单主机 2 GPU/1 CPU，不能由命中或可读推出跨文档任意重组有效。 |
| [#153 InferSave](https://arxiv.org/abs/2504.11816v1) | 同意 2+2+2=6。按负载和时限估容量和实测校准 VM，online 的不 offload 与 offline 的 offload 是不同决策；不拼接节省率。 |
| [#332 d1](https://arxiv.org/abs/2504.12216v1) | 同意 3+2+2=7。mask SFT 与 critic-free 更新将 RL 问题放到非 AR 可见性；精确概率/近似、mask 条件与采样步数待正文支持，非 GRPO 名称等价。 |
| [#364 Trajectory Following](https://arxiv.org/abs/2504.12299v1) | 同意 2+2+2=6。IDM 依赖参考轨迹，实际上比较偏离后未来对齐与数据规模/编码器组合；限游戏控制，不能升格为通用世界模型预测或实机保证。 |

- [#87 TurboFNO v1](https://arxiv.org/abs/2504.11681v1) 保持排除：完整题摘支持特定 PDE 的逐步算子融合，未支持基础模型主线上同一约束或架构选择。
- [#347 FLIP v1](https://arxiv.org/abs/2504.12256v1) 不宜按原拟排除关闭：实读 [§3.4.1/§4.1 和 App C.1](https://arxiv.org/html/2504.12256v1#S4.SS1)，同一图序题及 Gemini 1.5 Pro，raw image 为 69.6%，九个另行描述器中表现较好的组合（Llama 3.2 11B）为 75.2%，也有组合比 raw 更差。这个局部反侧足以按 2+1+2=5 继续看输入表示与评价，不意味着等调用数、等预算、同样视觉可用性或 caption 普遍胜出。日期上只确认北京 04-17 为 arXiv 公告；[作者机构目录](https://www.research-collection.ethz.ch/entities/publication/f6dcb764-f200-4f99-901d-63996ac145c2)仅标 2025-04，[会方](https://open-foundation-model.github.io/)标 04-28 workshop，具名 OpenReview API 请求返回 403，不能由会议日或入选标签反推第一份在线正文。作者仅需定点补这条归属信号，未定前不要把它写成已确认首公开。
- #303 保持排除；独立核榜位身份，不延伸到可操作的进攻自动化内容，不评分、不采用。

## 首五正式证据与 Books 判断

复核者：独立 Codex（非 04-18 作者）。实际回读 [日报 §3/§4](../../18/README.md#4-证据与知识整合)、[作者 EVIDENCE](EVIDENCE.md)和下面五项精确 v1，检查对照、反侧和现有章节正文；复用已签窗口/准入。不重开后批、来源、其它日期或整日；无 Books 写入或 PRE 通过声明。

| 正式项 | 必要证据与实际处置 |
| --- | --- |
| [#4 SFT or RL? v1](https://arxiv.org/html/2504.11468v1#S4.SS2) | **通过，限表，仅报告。** §3.1/Table 2 的 Qwen2.5-VL-3B SFT only 不等 §4.2/Table 3 的 Qwen2VL-7B Base/Inst 两对 25K SFT→GRPO 与直接 GRPO；后者平均分分别是 25.7 vs 30.7、19.8 vs 32.5。主文平均下降措辞与表的分母不一致，不合并百分比；§4.2 的 5K/10K 则另是 3B。Table 5 是 3B 混合规则/开放奖励消融，剔除 MCQ 的 WeMath 下降等反侧可保，不把反思词、初期 reward 或背景冻结推成普遍 SFT 无用。Ch29「SFT 数据质量比格式整齐更难」确已有信号和格式的分责。 |
| [#37 ReTool v1](https://arxiv.org/html/2504.11536v1#S2.SS3) | **通过，已有覆盖。** §§2.2–2.3 实核先工具轨迹 SFT、再 PPO 中解释器输出进入后续条件但输出段不算动作 loss；§3.1 的 Qwen2.5-32B-Instruct、16,384 长度上限、mini-batch 512、KL=0，AIME2024/25 各按 32 次采样估单次通过率，不和外部文献 avg@k 混成统一协议。400/1080 是训练步，不计等价冷启动或解释器全费；此收条只采用 v1 有的字段。Ch33 实际段明确区分外部观察和动作 loss，Ch29 确有离线工具示教与真实 rollout 的不同支持，两处不把 PPO 归作 GRPO。 |
| [#40 NodeRAG v1](https://arxiv.org/html/2504.11544v1#S2.SS5) | **通过，已有覆盖；请收窄两处出处措辞。** §2.5 的 N/O（实体名称、上层标题）只作导航起点，向量检索针对可检索信息；浅层 PPR 的候选还须按返回类型过滤。§3.2 对齐 GPT-4o-mini/温度 0/最终提示，App A/Table 3 仍用各自默认索引，GraphRAG local 可更快；**20 条估计只指 GraphRAG global 在 MuSiQue 以外的查询时间与取回 token**，不是所有成本。175 道是 App B.1 的 MuSiQue 总评估抽样，§4 是沿同设置的局部消融；建议作者按两处位置分写。LLM judge 不代人审核来源，Ch76 实际已有身份、关系方向、来源回看与 Reader 的分责。 |
| [#70 DFloat11 v1](https://arxiv.org/html/2504.11651v1#S3.SS3) | **必要证据通过；同意提出窄 PRE，未批准书稿。** §3.3/Algorithm 1：单线程 5-bit gap 是相对已分配读入 byte 的首个有效码字偏移；每 block 另有预知的基础输出位置。第一遍只数本线程的输出量，块内同步后做 prefix sum，第二遍重译并写 BF16；不是每线程都有绝对写指针，也不是固定宽度解包。§4.1 空 prompt 100 token、先 warm-up、各五次；CPU-offload/容量不足和 GPU 已全驻留不混。§4.2/Fig.5 单 A100-40GB、Llama-3.1-8B-Instruct、每配置十次，测的是前向各组件耗时，不是并发服务；低批已有解包额外时延。Ch54「Lossless Weight Compression 需要与 GEMM Tiling 联合调度」已有 ANS tiling 与 NPU 规则化组宽；可以交完整拟段，只补 GPU 任意码长下如何把读起点和不同线程产量还原到输出偏移，并保 scratch/两遍成本和不授净加速。若 PRE 只重复 bit-exact 或 NPU 的 exclusive offset，则应改已有覆盖。 |
| [#119 Climbing the Ladder v1](https://arxiv.org/html/2504.11741v1#S2) | **通过，限分箱诊断，仅报告。** §2.1/App B 明示 AIME24 30 题事后分 4/10/12/4，default Qwen2.5-32B-Instruct、OpenR1-Math-220k 正确轨迹、T=1、avg@8 与至少一次通过 cov@8 不同；部分配置的 4 seeds 则是 avg/cov@8×4。§§2.4–2.5/Fig.4/Table 2 支持 Hard 与 Exh 的反侧；Table 1 的独立逐步成功率乘积是建模假设，不能证明真实错误独立或其它干预无效。**作者 EVIDENCE 的「§§3–5」需改「§§2.1–2.5、§3、App B / Table 2」**，精确 v1 主文只到 §3。Ch29 的少量高质量监督一节已保存有效覆盖与非固定数量边界。 |

不重复首批准入，也不签本日日级。作者只需修正 NodeRAG 两处样本归属、Climbing 的章节定位；DFloat11 若继续，先提交 Ch54 的真实两肩及完整拟段。

## DFloat11：Ch54 单段写前复核

复核者：本线程 Codex（04-18 非作者）。**窄 PRE 通过，拟段可原样采用。** 只批准 [BOOKS_PRE_DFLOAT11 的唯一完整段](BOOKS_PRE_DFLOAT11.md) 在 `INFER-GPU-MEMORY` [Ch54 L328](../../../../../books/part-05-inference-system/54-gpu-memory.md#L328)「Bit-exact entropy coding」与 [L330](../../../../../books/part-05-inference-system/54-gpu-memory.md#L330)「硬件缺少便宜的分支」之间；当前正文尚无该段 marker。上段说明解码的消费、tiling 与驻留匹配只可能隐藏费用，本段补变长输入分段如何恢复原输出槽，右段才是缺少便宜分支或 scan 时的规则化 NPU 选择；不改两肩，不重复 bit-exact、不宣称该 GPU 样机做了上段 ANS/GEMM 融合。

定点回读 [v1 §3.3.2/Algorithm 1、§3.3.3](https://arxiv.org/html/2504.11651v1#S3.SS3.SSS2) 与 [§4.2.1/Fig.5](https://arxiv.org/html/2504.11651v1#S4.SS2.SSS1)：固定每线程输入配额，gap 按起始 byte 的相对 bit 捕获第一有效 Huffman symbol；一个 block 只有一项已知的首输出索引，第一遍译码计数，block 同步和前缀和分配线程输出位置，再从暂存码流重译、按顺序写 BF16。单 A100-40GB 的驻留 Llama-3.1-8B-Instruct 组件计时确有解压负担且随 token batch 摊薄；这不取代容量不足时的 offload 比较，也不承诺全局带宽或服务加速。拟段保留两遍、同步、元数据、暂存和回退边界。

写前实盘全章 SHA-256 `919a5deb99989649acdc5a2125fef43703abb7afdbbb9bdcc84e3687f5f7c8f6`；上肩 L328 `65d8d1dd61ad53d8f2537c2a5630f40fd577667f0231f87dc27a0c9bde606f9b`、下肩 L330 `6254e676cc9b1c0ddfe940ec17b172c18b31e1afdd5a36591444ee5d38455545`（各段不含换行）。批准的拟段正文（不含 Markdown 引用前缀与换行）SHA-256 `81da21334aeb053af96d7d77b7fa19fc69ea12bcd9035d1a44ccc6f013b89407`，留 `SF-2025-ARXIV-2504-11651`。仅此处有 PRE；共享书稿权由协调侧安排，未写 Books、未签 POST、不先标整合。若实盘偏移，重核真实两肩与其间唯一插位，不覆盖并行改动。

## 首五两处修正回读

- **通过：NodeRAG。** 实盘 [EVIDENCE](EVIDENCE.md#40-noderag) 把 App B.1 的 MuSiQue 总评估抽样 175 题、§4 的同设置局部消融、App A 针对 MuSiQue 以外 GraphRAG global 的 20 条查询时间和取回 token 估计分开，不再把 20 条扩大为所有成本。保持 Ch76 已有覆盖。
- **通过：Climbing the Ladder。** 实盘 [EVIDENCE](EVIDENCE.md#119-climbing-the-ladder) 已改 §§2.1–2.5、§3、App B/Table 2，标题链、图表位置与 v1 相符。只复核定位订正，保事后分箱和局部结论、Ch29 仅报告，不重读首批其余证据。

## 后五正式证据与 Books 副读

只读 [本日 §3–4](../../18/README.md#4-证据与知识整合)、[后五作者 EVIDENCE](EVIDENCE.md#123-cpugpu-coupled-inference)、五份精确 v1 必要段及实际章节。复用窗口与准入，不复现实验，不扩范围。

| 材料 | 实际核对与处置 |
| --- | --- |
| [#123 CPU–GPU Coupled Inference v1](https://arxiv.org/html/2504.11750v1#S5.SS4) | **正式证据通过，Ch52/56 仅报告。** §3.1 从 CPU launch 起始计至 GPU kernel 开始，混合 launch、队列与可能的隐式传输；§4.2 固定 FP16、PyTorch 2.4.1/CUDA 12.6，默认 512 输入 tokens。Figs.10–11 的 CPU/GPU idle 与曲线解释各 workload 交叉，BERT-Base BS=1 GH200 比 Intel+H100/AMD+A100 都慢，较大批反向；GPT-2/Llama3.2-1B 切点不同。设备和互联同时变化，encoder prefill 的 TTFT 不是在线 p95。Ch56 L1862 起已有 host control 与设备队列分责，保该 trace 定义和反侧，不加同样原则。 |
| [#128 Shared RAG-DCache v1](https://arxiv.org/html/2504.11765v1#S4.SS2) | **通过，Ch45/76 仅报告。** §§III-A/B 以 chunk/document ID 取磁盘 KV，单主机双 GPU Llama3.2-1B 的 §IV-B 是 SQuAD v1.1 1,000 查询、40 req/s、k=1/2，关闭 RAM cache，只计排队加 prefill，未独立测回答质量。配置 A 一张 GPU 专门制缓存、一张应答，B 用 CPU 制缓存、两张应答；盘缓存随重放变热，baseline 只测一轮，不能将量级全归共享或外推空闲队列。Ch45 L176–183 区分身份、就绪与 construction path；同模型不替位置/前缀兼容，失配时重建而非盲接入。 |
| [#153 InferSave v1](https://arxiv.org/html/2504.11816v1#S4.SS3) | **结果边界通过、流程句待收窄；Ch54/70 仅报告。** §IV-C 先做权重/activation/KV 的显存可行性分类（允许 KV offload），§§IV-D/F 按 phase/VM 校准性能、§IV-E 才按预测 TPS 硬门与价效选型；**EVIDENCE 首句请不要把「时间预算」放到容量筛选，也不要写成 GPU 必须装下全部 KV**。§VI 的三次实例平均、在线 128/512×3,000、离线 1024/128×1,000 及 OPT-2.7B/BS32 代表对照成立。Table V 的 400/600 是含输入与输出 token 的平均 TPS 门，不是 p95；若补离线数字，§VI-C 对 g6e 的约 7600 TPS 与 Table VI 的约 1506 不合，保矛盾而不合值。Ch70 L112–127/L170 的 workload、SLO 与实测利用率合同已有。 |
| [#332 d1 v1](https://arxiv.org/html/2504.12216v1#S3.SS2) | **正式证据通过，Books 仍待单独拟段。** §§3.1–3.2/Fig.2 的 completion 在原 prompt 上由旧策略完整多步去噪取样；内更新复用这批 completion 与 advantage，每次重抽 prompt mask，并用同一 `q'` 的一次全遮 completion 前向读各位置。§3.1 定义单步/mean-field 代理，§3.2 Eq.4 用它构造 ratio/KL；既不是 AR factorization，也不是原多步分布的精确 ratio/KL。§4.1/Table 1 使用 task-specific RL，训练生成长度 256，组合在 Sudoku/512 的 9.5 低于单独 diffu-GRPO 的 11.0；§4.3 高遮盖率的训练不稳不推通用阈值。Ch33 L1006–1018 现有中间态终奖和随机 mask 的序列 ELBO surrogate，不是这个使用「原 prompt 多步采样、重遮 prompt 的一次边缘」的 token 代理；若作者继续，只审该层级与共同条件，不加新 owner、不给精确性或普遍效率，也没有 d1 PRE。 |
| [#364 Trajectory Following v1](https://arxiv.org/html/2504.12299v1#S4.SS3) | **证据通过，Ch26 仅报告；正文一句待精确。** §§3.2、4.1–4.3/Table 1/Fig.4：游戏回放中参考与执行状态会因随机性/动作误差偏离；General 是 8 条留出轨迹，Table 1 交叉比较三类 encoder、MLP/GPT IDM head，ConvNeXt 在两头均值 0.74/0.86，不是每条都胜或逐轨成功。Fig.4 单条 benchmark 中 ConvNeXt 仍有脱离跑，§5 明示 General 最复杂轨迹无人成功。**README §4 的「固定编码器与头的对照」改「在 General 设置交叉比较编码器与 IDM head」**。Ch26 实际有参考候选、重观测、控制提交分界（L31–42、L777–781），不把游戏度量转为实体可控或安全。 |

本回执只处理上述实际范围。未签 DFloat11 写后、d1 写前、来源、后续具名修订或整日；未改 README、EVIDENCE、拟稿、Books、State 或 Git 索引。

## DFloat11 实际 POST 与后五两处修正

复核者：Feynman（Codex，04-18 非作者、非书稿写入者）。只复核实际新增的一段和两处已要求修正，不重做十项分批审阅。

- **DFloat11，Ch54 `INFER-GPU-MEMORY`：实际 POST 通过。** [实稿 L330](../../../../../books/part-05-inference-system/54-gpu-memory.md#L330)与 [批准的逐字段](BOOKS_PRE_DFLOAT11.md)逐字一致；去末尾换行的段 SHA-256 为 `81da21334aeb053af96d7d77b7fa19fc69ea12bcd9035d1a44ccc6f013b89407`，`SF-2025-ARXIV-2504-11651` 在 Books 各章只一处。左肩 L328 的 ANS/tiling 和右肩 L332 的规则化 NPU 分支哈希均等于 PRE 原值。实稿只描述 GPU 变长码的相对输入位偏移、第一遍计数、块内前缀和与第二遍写回；不声称已做 ANS/GEMM 融合或驻留条件下必加速。写后章 SHA-256 `8283f4c6dd4f0d2b2ff1f3e5a891a8a3ba1b24b27f23d816f92cd145d15a2f9f`；仅在内存移除 L330 和其后空行，恢复实际写前 `12b671d45c74a88559062c46e3ec6767d2d03d5c96ee31befba3b2c62d445a4b`，其中仍保留先前 ActiveFlow。限定书稿路径的 `git diff HEAD --check` 通过。作者可同步已整合。
- **InferSave：修正通过。** [证据首句](EVIDENCE.md#153-infersave)现按显存做权重、activation、KV 的可行性分类，允许 KV offload；分阶段实测校准和预测 TPS 门在后，价格在可行实例内才比较，未把时间预算并入容量条件。与 [v1 §§IV-C–F](https://arxiv.org/html/2504.11816v1#S4.SS3)吻合。[日报 §4](../../18/README.md#infersave)也将模型占用、吞吐门和实时尾延迟分开；原文 Table V 的 400/600 是含输入与输出的 TPS 门，不是 p95。维持仅报告，不合并在线与离线样本口径。
- **Trajectory Following：修正通过。** [日报 §4](../../18/README.md#trajectory-following)已写 General 中交叉比较编码器与 IDM head；[v1 §4.3 Table 1](https://arxiv.org/html/2504.12299v1#S4.SS3)确为 ConvNeXt、DINOv2、WHAM 与 MLP、GPT 的两组交叉，而非两者固定的对照。均值不代逐轨成功，所证仍限游戏轨迹，保持仅报告。

只追加本节，未改主稿、证据、拟稿或 Books；未重开 04-18 来源、FLIP 或整日日级判断。

## d1：Ch33 单段逐字 PRE

复核者：Feynman（Codex，非 d1 拟稿及书稿写入者；是本日 ORG_A 作者，不签日级）。**逐字 PRE 通过。** 只批准 [BOOKS_PRE_D1](BOOKS_PRE_D1.md) 的唯一引用段，拟稿文件 SHA-256 `b7ce63542d868900010a1a65857e12742767a3f3dddd4c8e98929091e6a85c54`；段正文去引用前缀和行末换行后为 `a32acc5fd6a99c70ab7765ee9b272054c95535cc2d4fb0b2da9b77245242bdd3`，保留 `SF-2025-ARXIV-2504-12216`。

- **原件与差额。** [v1 §§3.1–3.2、Fig. 2、Algorithm 1、Eq. (4)](https://arxiv.org/html/2504.12216v1#S3.SS2)明确旧策略在原问题上完整多步生成，内更新复用回答和组相对优势；每轮重抽问题 mask 并全遮回答，以同一条件分别求当前、旧、参考策略的一步位置概率。Eq. (4) 的裁剪比率是逐位置代理之比，参考 KL 用按位置相乘的 mean-field 序列代理；不把二者写成真实路径比率、原生成分布的精确 KL 或后文序列 ELBO。新增改变的是概率估计对象，不是去噪时序、chunk 划分或真实轨迹采样。拟段保完整生成、奖励及各策略求值成本，也保质量或遮盖条件失配时的回退；§4.3 的遮盖率稳定性仅支持局部边界，未写成通用净速。
- **实盘插位。** `TRAIN-GRPO` Ch33：在 [L980–985 的 trajectory-balance 前导与其原 marker](../../../../../books/part-04-training-system/33-grpo.md#L980)之后，[L987 的固定 chunk 更新段](../../../../../books/part-04-training-system/33-grpo.md#L987)之前，两肩之间只有空行；不移上段 marker、不改任一肩。写前全章 SHA-256 `5ac1884f25c587b8c574bf7789495def8c404f0fb85da5db48a6e5c27efb703e`；上肩正文、原 marker、下肩分别为 `6b79107ba530efd69ea2040c4062dffd524170f3a1e435a3bdcbcb0df5c93120`、`6fdd2b1913124b223a76eaf89021d21a2d859c4de97c8fdabf8861d0a79251a2`、`b03367f82c93dee58b27cfd2373d43a1197bbd0e4724d9cccd56d1908b167fa3`（不含各段末尾换行）。目标 marker 在 Books 尚无。

本签收不写书、不授权其他落点、不预签 POST 或 DAY。请主会话实际落盘后交非作者核逐字、唯一 marker 及两肩。

## d1：Ch33 实际 POST

复核者：Feynman（Codex，非 d1 拟稿及书稿写入者；不签本日日级）。**实际 POST 通过。** `TRAIN-GRPO` [Ch33 L987](../../../../../books/part-04-training-system/33-grpo.md#L987) 与上一节签过的 [BOOKS_PRE_D1](BOOKS_PRE_D1.md) 唯一批准段逐字一致，段 SHA-256 `a32acc5fd6a99c70ab7765ee9b272054c95535cc2d4fb0b2da9b77245242bdd3`（不含末尾换行），`SF-2025-ARXIV-2504-12216` 在 Books 中只出现一次。L980–983 的 trajectory-balance 前导、L985 的原 marker、L989 的固定 chunk 段均保持原字节及 PRE 哈希。

写后全章 SHA-256 `cf651a13d789de5f20f054ce531bc477376e67711d051b40135c04b9376a2f94`；仅在内存移除 L987 段及其后空行，恢复已签的写前全章 `5ac1884f25c587b8c574bf7789495def8c404f0fb85da5db48a6e5c27efb703e`。限定 Ch33 的 `git diff HEAD --check` 通过。实稿保留完整去噪采样与重遮条件下一步概率估计的区别，以及代理比率／KL、完整成本与回退边界，未扩为精确性或净加速保证。

可由主会话同步 d1 实际整合。本次仅追加独立回执，未改日报、证据、拟稿或 Books，不签 DAY。
