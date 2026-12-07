# Daily Research — 2025-03-04

**规范：** V3

**窗口：** 2025-03-03 ～ 2025-03-03

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T12:31:00+08:00

## 1. 结论

候选共 39 个家族：34 个 v1（17 深入、17 标准）与 5 项具名修订，均已逐项复核。TeleRAG/ByteScale 保留真实查询与全局 token 梯度的计算边界；SPD/Fuzzy SD 分别改变原同步或采样契约；MXFP4 的反传数值控制与 TetraJet 的前向振荡是两道不同门槛。Books 4 项整合并通过独立写后复核、9 项已有覆盖、26 项仅报告。历史原件缺口见 §5，不计为候选或无遗漏证明。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 Research Index 历史原页](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)显示 03-10 推理监控紧接 02-27 GPT-4.5 系统卡与 Release；不以当前 URL 分页猜测历史 | 已检查 | 本窗未见该研究列表的相关条目 |
| SRC-ANTHROPIC | [Newsroom 官方归档](https://web.archive.org/web/20250306124831id_/https://www.anthropic.com/news)由 03-06 政策条目至 02-28 AI Jam；融资原字段为 03-03 17:00Z（北京 03-04），且不是技术发布 | 受阻 | Newsroom 有日期边界；历史 Research 完整主题条目不可复查，仅隔离此缺口 |
| SRC-GOOGLE-AI | [DeepMind 论文第 3 页](https://deepmind.google/research/publications/page/3/)可夹窗，[Google Research 月度博客](https://research.google/blog/2025/03/)无当日条目；ECLeKTic 的 04-02 博客不重计 | 受阻 | Google Research 年度主题论文筛选无首发日字段；仅隔离该日级目录缺口 |
| SRC-META-AI | Research、历史归档和 Blog 第 12 页已检查；归档只展示类别，非连续日期索引 | 受阻 | 缺 FAIR 当期主题日期索引或具名原始发布；不作全源无命中 |
| SRC-QWEN | [Blog 第 3 页](https://qwenlm.github.io/blog/page/3/) 02-25 与 03-06 相邻，未见本窗公告 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方变更日志](https://api-docs.deepseek.com/updates/)夹窗；开源周 Day 6 为 03-01；03-03 具名 README 差分仅删重复 LightLLM 字样，Harvey 已核 | 已检查 | 来源覆盖限于该日志、开源周目录和具名变动；两个库的历史 release 缺口另列 |
| SRC-MOONSHOT | [历史官方目录](https://web.archive.org/web/20250308000524id_/https://platform.moonshot.cn/blog)含 03-03 Moonlight/Muon 文章；同核心技术报告与所引检查点附件均有窗前原件 | 已检查 | 03-03 复述，不是新机制或检查点首次发布；覆盖限于该历史目录及同实体 |
| SRC-TENCENT-HUNYUAN | 继承用户停查；本轮未请求任何该源入口 | 受阻 | 用户未恢复授权；不支持无命中判断 |
| SRC-ZAI | Research「查看更多」实取到 2025-12-08 后无更多；[CogView4 官仓](https://github.com/zai-org/CogView4/blob/main/README_zh.md)标 03-04 公开，03-03 已有模型仓完整文件树 | 受阻 | 缺历史切片、CogView4 当日公开记录；AutoGLM 里程碑仅月级 |
| SRC-BYTEDANCE-SEED | [官方论文目录第 200 偏移](https://seed.bytedance.com/en/public_papers?order_desc=true&offset=200)依次为 03-04 LLaVA-Critic、03-03 Babel Tower、03-01 TC-MoE、02-28 FlexPrefill；Babel Tower 旧核心去重，ByteScale 归并为本窗 arXiv | 受阻 | 论文分页已检查；历史技术博客及具名稿卡的日期/附件仍有限，见 §5 |
| SRC-BAIDU-ERNIE | 旧 Blog 路径呈现新版主页；[百度供稿发布原件](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)核 4.5/X1 为 03-16 | 受阻 | 缺旧技术博客的 03-03 历史条目索引，不作全源无命中 |
| SRC-XIAOMI-MIMO | [官方季度材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认首个 MiMo 推理模型于 2025-04 公开，本窗尚未出现该来源 | 不适用 | 无 |
| SRC-MINIMAX | [Director 发布原件](https://www.minimax.io/news/01-director)标 03-03；缺训练机制、对照和可迁移结论，独立排除 | 受阻 | 中英研究博客与 Agent Tech Blog 迁移/未恢复历史切片，具名排除不覆盖其余条目 |
| SRC-ARXIV | [当日 CS 官方原榜](https://web.archive.org/web/20250303035013id_/https://arxiv.org/list/cs/new)三段 434 新稿、42 交叉、361 替换读到 #837；主题查漏与具名旧稿/修订定点复核 | 已检查 | 宽榜不是逐篇审阅队列，不采用归属未决项 |
| SRC-OPENREVIEW | 按需：FlexPrefill 在 [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/file/03645743ea35690f30d795d6bac149a5-Paper-Conference.pdf) 可读当前会议正文；具名 forum 历史验证受限 | 受阻 | 同机制历史公开版、Speculative RAG 的 PopQA 增量和其他具名日期冲突见发现记录；不绕过验证 |
| SRC-DEEPEP | 按需：[官方 Releases API](https://api.github.com/repos/deepseek-ai/DeepEP/releases?per_page=100)恢复，单页 1 项，最早 09-16 v1.2.1；[开源周](https://github.com/deepseek-ai/open-infra-index) Day 2 是早先公开 | 已检查 | 当前清单无本窗 release；不保证已删历史，取到原始 release 则定点重开 |
| SRC-DEEPGEMM | 按需：[官方 Releases API](https://api.github.com/repos/deepseek-ai/DeepGEMM/releases?per_page=100)恢复，单页 10 项，最早 09-29 v2.1.0；开源周 Day 3 为早先公开 | 已检查 | 当前清单无本窗 release；不保证已删历史 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TeleRAG](https://arxiv.org/abs/2502.20969v1) | 2025-03-03 | 跨 query 生成与 CPU→GPU 数据搬运的检索预取；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#retrieval-可以预测未来需求但必须允许取消与过期)，Harvey POST 通过 |
| [ByteScale](https://arxiv.org/abs/2502.21231v1) | 2025-03-03 | 混长序列使 DP/CP 组由静态 mesh 变为数据感知分配；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束)，Harvey POST 通过 |
| [Training LLMs with MXFP4](https://arxiv.org/abs/2502.20586v1) | 2025-03-03 | 低精度训练将更新误差拆成无偏性和块内方差；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 低比特 Training Graph](../../../../books/part-04-training-system/28-pretraining.md#低比特-training-graph无偏不等于免费) |
| [CODI](https://arxiv.org/abs/2502.21074v1) | 2025-03-03 | 回答位置表征蒸馏使显式推理链可替换为连续潜步；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测数学任务和小模型的代价对照 |
| [ECLeKTic](https://arxiv.org/abs/2502.21228v1) | 2025-03-03 | 配对源语已知与目标语访问，分离跨语评价中的两个故障；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 多语与风格评价](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多语与风格评价要区分内容保持形式控制和迁移增益) |
| [Q-sharp](https://arxiv.org/abs/2502.20548v1) | 2025-03-03 | KL 约束下正确的 value 引导不等于 reference 的未正则化平均回报；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 目标扩展](../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性)，独立写后复核通过 |
| [WorldModelBench](https://arxiv.org/abs/2502.20694v1) | 2025-03-03 | 物理 violation 独立标注反证视觉质量代理；3 + 1 + 2 = 6，具名评价反证深入 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 三类结论](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#world-model-评测要分离三种结论) |
| [Fuzzy Speculative Decoding](https://arxiv.org/abs/2502.20704v1) | 2025-03-03 | 明确放弃 target exactness，以有条件的分布差阈值换接受量；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 Lossless Verification](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-verification-是分布契约) |
| [Sync-Point Drop](https://arxiv.org/abs/2502.20727v1) | 2025-03-03 | 去除部分 TP 输出归约，须用敏感性和蒸馏维持可接受精度；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-TENSOR-PARALLEL` [Ch37 非线性与 partial](../../../../books/part-04-training-system/37-tensor-parallel.md#consumer-不需要完整-tensor-时只同步充分统计量) |
| [TetraJet](https://arxiv.org/abs/2502.20853v1) | 2025-03-03 | 低比特前向的格点振荡与无偏反传不同，需量化器和优化器共同约束；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 逐路径精度](../../../../books/part-04-training-system/28-pretraining.md#precision-policy-应沿误差传播路径分区) |
| [AdaSpa](https://arxiv.org/abs/2502.21079v1) | 2025-03-03 | 由视频去噪步骤间的稀疏结构相似性摊薄搜索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 DiT 的实现与 abs/latency 取舍，不改变生成范式正文 |
| [MobiLLM](https://arxiv.org/abs/2502.20421v1) | 2025-03-03 | 端上冻结前向与云端 adapter 反传分离，避免端侧 backbone 反传；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部设备/网络对照，不提供隐私保证 |
| [Misleading Visualizations](https://arxiv.org/abs/2502.20503v1) | 2025-03-03 | 对照揭示 ChartQA 或原图正确不足以保证误导表示下稳健；3 + 1 + 2 = 6，具名反证深入 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Clean Twin](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的输入扰动必须保留-clean-twin)；表格恢复是任务实证 |
| [ConfLVLM](https://arxiv.org/abs/2502.20560v1) | 2025-03-03 | 可交换校准下约束结果级事实损失，将覆盖和回答效用分开；2 + 2 + 2 = 6，具名可靠性深入 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 声明风险校准](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#raw-score-只有经过标签校准才是概率)，独立写后复核通过 |
| [ECCOS](https://arxiv.org/abs/2502.20576v1) | 2025-03-03 | 路由同时约束预计答案质量、并发与费用，不只测 token 长度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单系统 QA 路由对照 |
| [DexGraspVLA](https://arxiv.org/abs/2502.20900v1) | 2025-03-03 | 高层任务与低层扩散策略通过冻结视觉中介隔离部分域差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：抓取任务与有限域偏移 |
| [GW-Dreamer](https://arxiv.org/abs/2502.21142v1) | 2025-03-03 | workspace 表征接 action rollout，比较缺模态鲁棒性与样本效率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模拟环境及最终回报反侧 |
| [ARIES](https://arxiv.org/abs/2502.21208v1) | 2025-03-03 | thought graph 当前状态驱动 policy 选变换，不再依赖静态顺序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：调用预算与分解深度限定 |
| [Semantic Volume](https://arxiv.org/abs/2502.21239v1) | 2025-03-03 | 分开测 query 歧义和 response 不确定性，覆盖只看输出一致性的盲区；2 + 1 + 2 = 5 | 标准完成 | 仅报告：阈值诊断，不提供事实认证 |
| [FANformer](https://arxiv.org/abs/2502.21309v1) | 2025-03-03 | 以注意力投影中的周期分量作为模型归纳偏置；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测模型和训练预算有限 |
| [ImageNet T2I](https://arxiv.org/abs/2502.21318v1) | 2025-03-03 | 固定源图集时，文本和像素多样性可改变训练结论；3 + 1 + 2 = 6，数据规模反证深入 | 深入完成 | 仅报告：`TRAIN-DATA` 已记录派生 lineage；局部消融不证明通用规模替代 |
| [Stochastic Rounding](https://arxiv.org/abs/2502.20566v1) | 2025-03-03 | BF16 参数更新用随机舍入，分开修正偏差和到达精度格点的成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型、调度、optimizer 条件有限 |
| [LiteASR](https://arxiv.org/abs/2502.20583v1) | 2025-03-03 | activation 统计约束 encoder 投影与缩维 attention，而非权重直接剪枝；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测语音 encoder 及 WER |
| [SafeText](https://arxiv.org/abs/2502.20623v1) | 2025-03-03 | 改变扩散防护的位置，须分别验证被拦截类别和可用质量；2 + 1 + 2 = 5，具名安全深入 | 深入完成 | 仅报告：窄类别和有限生成器 |
| [Two-Stage Training](https://arxiv.org/abs/2502.20681v1) | 2025-03-03 | 受控特征结构解释阶段化学习的存在条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定数学假设，不覆盖一般模型 |
| [Beware of Your Po](https://arxiv.org/abs/2502.20968v1) | 2025-03-03 | 按角色拆分适配增益和安全退化，需独立分组回归；2 + 1 + 2 = 5，具名安全深入 | 深入完成 | 仅报告：角色切片实证，不作普遍防护保证 |
| [Pause-tuning](https://arxiv.org/abs/2502.20405v1) | 2025-03-03 | 定点比较仅插 pause token 与对其微调，分辨长上下文改善来自哪条路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：needle 评价与匹配算力缺口 |
| [Cache-of-Thought](https://arxiv.org/abs/2502.20587v1) | 2025-03-03 | 缓存并检索教师生成的图文推理示例，改变师生推理费用分配而非复用 KV；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线示例与受测 benchmark 费用 |
| [LongRePS](https://arxiv.org/abs/2502.20790v1) | 2025-03-03 | 将答案匹配、支持事实及路径一致性分开筛选，检验过程监督能否改善长文问答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双模型局部对照 |
| [Mechanistic Interpretability Identifiability](https://arxiv.org/abs/2502.20914v1) | 2025-03-03 | 构造多个满足干预对齐的解释，反证观察到对齐足以唯一识别机制；3 + 1 + 2 = 6，具名设计反证深入 | 深入完成 | 仅报告：有限枚举反例，不推断大模型频率 |
| [Agreement-Based Ensembling](https://arxiv.org/abs/2502.21265v1) | 2025-03-03 | 跨 tokenizer 用解码后前缀共识，避免把不同 token ID 当共同支持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：机器翻译集成与额外搜索成本 |
| [RAG Paradox](https://arxiv.org/abs/2502.20995v1) | 2025-03-03 | 对照检验证据相关性与事实可靠性不等价，并评估独立重排防御；2 + 1 + 2 = 5，具名安全深入 | 深入完成 | 仅报告：受测重排，不是来源认证 |
| [FC-Attack 防御对照](https://arxiv.org/abs/2502.21059v1) | 2025-03-03 | 同时测视觉/文本防护残余风险与正常图文效用；2 + 1 + 2 = 5，具名安全深入 | 深入完成 | 仅报告：防御方法依赖表征与任务分布 |
| [LLMs Have Rhythm](https://arxiv.org/abs/2502.20589v1) | 2025-03-03 | 实证硬件与网络共同影响推理时序，不能把流式时序当可信的模型身份；2 + 1 + 2 = 5，具名隐私深入 | 深入完成 | 仅报告：受测流式端点的隐私与审计警告 |
| [Emergent Misalignment v3](https://arxiv.org/abs/2502.17424v3) | 2025-03-03 | 重要修订；不重复评分。对照由提示词「相同」更正为「非常相似」，削弱单因素归因 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29 窄域外溢](../../../../books/part-04-training-system/29-sft.md#L1825)，历史对照保留在日报 |
| [Fiddler v2](https://arxiv.org/abs/2402.07033v2) | 2025-03-03 | 重要修订；不重复评分。逐 expert 局部成本选择及新增 beam 对照，不把 v1 已有 token 阈值/长 prefill 误作新增 | 深入完成 | 仅报告：新局部算法与 beam 实证，Ch54 已承载分侧执行的通用取舍 |
| [BrowserGym v4](https://arxiv.org/abs/2412.05467v4) | 2025-03-03 | 重要修订；不重复评分。新增外部环境故障与内部轨迹错误、借报成绩的限定；预算跳过标记沿用 v3 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L2481) |
| [Cascading KV v3](https://arxiv.org/abs/2406.17808v3) | 2025-03-03 | 重要修订；不重复评分。新增 MInference、PyramidKV 与混合路径对照，区分单层和全层延迟 | 深入完成 | 仅报告：新增比较条件，无新淘汰语义 |
| [AQUA-KV v4](https://arxiv.org/abs/2501.19392v4) | 2025-03-03 | 重要修订；不重复评分。Qwen2.5 LongBench 表值替换，原 7B 2.09-bit 相对方向不宜沿用 | 深入完成 | 仅报告：具体评测纠错，不写压缩性能保证 |

## 4. 证据与知识整合

首批 v1 的准入、榜位和日期原始字段见[发现记录](../_sources/daily-20250304/DISCOVERY.md)，详细原文位置、实验条件与 Books 拟案见[首批证据](../_sources/daily-20250304/CORE_EVIDENCE.md)。下述“完成”仅指作者证据已读到相应深度。

### [TeleRAG](https://arxiv.org/abs/2502.20969v1)

§4/Fig. 6 用改写前 query 的 IVF 簇预取，改写后 query 决定真实集合；GPU 查命中，CPU 查 miss，按合并距离取 top-k。§5 Figs. 8–11 支持固定负载下缩短端到端等待，但也观察到短生成路径的 DMA 干扰及小显存预算下 miss 瓶颈。Ch76 拟只补**预测驻留不改真实查询权威**，不引入生产 P99 或无误差主张。

### [ByteScale](https://arxiv.org/abs/2502.21231v1)

§4–5/Figs. 8–13 把同一步内的近似等 token 和不等 attention FLOPs 分开，以按样本最小 peer 集、全局 communicator 上的 P2P 和按真实 token 归约组成 HDP。§8 三条 MegaScale/HDP 对照测出朴素方案的 rank 等待和 balanced 分配收益，激活 offload 的短上下文反侧仍在。Ch36 拟补同批次变 peer 集与固定池/跨批选 plan 的差异，不写峰值为普遍容量结论。

### [Training LLMs with MXFP4](https://arxiv.org/abs/2502.20586v1)

§3 Alg. 2–3 用随机舍入控制反传乘积偏差，随机正交变换控制共享尺度的方差；前向仍 BF16，master weights 仍 FP32。§4 的 GPT 质量对照和 FP8/INT4 代理性能证据不能推导原生 FP4 实际训练加速。Ch28 已承载该机制；本日最多补精确历史出处，不重复正文。

### [CODI](https://arxiv.org/abs/2502.21074v1)

§3 的显式 teacher/连续 student 共权与回答位置蒸馏，在 §4 去掉 L1 的消融有可见反侧；同 A100 batch=1 下连续步比显式 CoT 短、比不推理的基线长。效果来自受测小模型与数学题，不证明普适推理、生产并发或可忠实重建的内部轨迹。

### [ECLeKTic](https://arxiv.org/abs/2502.21228v1)

§3.2 的双语联合成功率和以源语答对为分母的条件转移率必须同时报告；Wikipedia 存在性只是语种暴露代理，judge 的语义判分也非无误。§4.1 对单模型 overall 的表/正文冲突，本日报不采用该单值；Ch66 已覆盖配对及分母偏差。

扩展项的正式证据位置、可比条件与窄拟案见[扩展证据](../_sources/daily-20250304/EXPANDED_EVIDENCE.md)。

### [Q-sharp](https://arxiv.org/abs/2502.20548v1)

§2 的 reward-to-go 指数矩恒等式以有限时域、确定性 token 转移和固定 reference 为条件；§4 关于估计/学习的证明才额外需要探索覆盖、可实现性与 MLE 假设。不能外推任意工具环境。§3 数学对照含 70B 的 pass@1 上升而 maj1@8 反降，不支持同训练/推理预算最优。

Ch31 原有整序列 KL 倾斜，现就地补上边缘化到下一 token 所需的条件指数矩，并区分理想恒等式和有限 rollout 估计，不另开算法章节。

### [WorldModelBench](https://arxiv.org/abs/2502.20694v1)

§3–4 的 350 条条件和 14 模型把画面质量、指令和物理一致性分开，表现出物理指标不能由现有画质评价置换。相同 prompts 的 judge 测试不等于新环境泛化；静态视频物理合理不等价于施加动作后的状态转移有效。

### [Fuzzy Speculative Decoding](https://arxiv.org/abs/2502.20704v1)

§4–5 的阈值把近似接受和 exact verification 分开；§6、§9 显示 QA 质量与阈值的关系随任务及候选长度变化。Ch48 已承载接受规则一旦改变就成为新采样策略的结论，不采用通用质量或形式偏差上界。

### [Sync-Point Drop](https://arxiv.org/abs/2502.20727v1)

§4–5 把删同步按块敏感性分为直接去掉、蒸馏、重排后蒸馏。A100 上低带宽更易收益，但超过低敏区直接 drop 会退化；Ch37 已区分非线性消费 partial 与保持语义的归约充分统计量，保留此历史对照即可。

### [TetraJet](https://arxiv.org/abs/2502.20853v1)

§3–7 的量化器拆分及 DeiT/ViT/Swin 对照支持前向格点振荡是单独问题。Q-EMA 平滑；Q-Ramping 对频繁振荡权重增加梯度累计、调有效学习率并降低更新频率。证据限 ImageNet1K 预训练，不能与 BF16-forward 的 MXFP4 反传证据拼成全 FP4 LLM 配方。

### [AdaSpa](https://arxiv.org/abs/2502.21079v1)

§3–5 的单 A100 视频生成对照把 head/layer 选择差异与相邻去噪步的结构复用区分开。Fig. 10 的 warmup 主要改变与 dense 输出的相似度，多数 VBench 质量近似不变；不能据此关闭所有步的搜索或宣称生产服务收益。

### [MobiLLM](https://arxiv.org/abs/2502.20421v1)

§3/5 的端云 side-tuning 对照拆开 backbone 反传与激活传输；GLUE、单 A100 服务端配 Xavier/CPU laptop 与受控 Wi-Fi 的结论不外推。服务端仍收量化激活、对应标签及 batch 元数据，不能用原始输入的位置代签隐私。

### [Misleading Visualizations](https://arxiv.org/abs/2502.20503v1)

Figure 3 表明普通 ChartQA 成绩不能替代成对表示干预；§3 只有 CHARTOM 给同题两种呈现。Figure 4 三模型的表格中介缓解是有界结果，表恢复失败和普通图反退仍需分开核验。

### [ConfLVLM](https://arxiv.org/abs/2502.20560v1)

§3.2 在校准与未来请求可交换、按阈值形成嵌套集合且删减不增加事实损失、并合适处理秩与并列时，控制请求级损失超容差的边际概率。§4 的更严格覆盖伴随删减和拒答；空输出也可满足损失，但没有回答效用。合成回答若新增或改写声明不自动继承保证；不能改称逐声明、逐群体或单次事实保证。

Ch66 原有请求级校准、空集合和独立重校准，现就地补「集合变小不保证损失单调」的反例，及重写后这份校准不再适用的交付边界。

### [ECCOS](https://arxiv.org/abs/2502.20576v1)

§2–4 把成功概率、输出长度和调度容量放进一个约束优化；单机 QA 的 batch/流式及预算对照只说明预计质量和成本可以联立，无法把预测分数当真实 SLA。

### [DexGraspVLA](https://arxiv.org/abs/2502.20900v1)

§4 的冻结视觉中介与 §5.3 的小样本 encoder 对照说明有条件鲁棒性，不能将所有未见物体表现归于单组件；功能性抓取和严重拥挤仍未验证。

### [GW-Dreamer](https://arxiv.org/abs/2502.21142v1)

Figs. 3/5/6 将多模态 latent rollout 的环境采样成本与缺模态稳健性并列；单一 Simple Shapes 上最终回报略差于原 Dreamer，不把较少环境步等同真实机器人或训练墙钟收益。

### [ARIES](https://arxiv.org/abs/2502.21208v1)

§4–5 的图状态策略确实取代固定变换顺序，调用数对照却未匹配全部 token/费用；Appendix A 的小策略模型与深任务分解反侧限制迁移。

### [Semantic Volume](https://arxiv.org/abs/2502.21239v1)

§3–6 分开扰动问题和采样答案，再以 embedding 离散度判断歧义或不确定性；价格是多轮生成及 representation 依赖，不能识别信心很高的错误。

### [FANformer](https://arxiv.org/abs/2502.21309v1)

§3–4 的周期投影和 OLMo 派生基线提供局部建模证据；下游不同模型的预算不可直接合并，周期分量占比与任务仍需分别核验。

### [ImageNet T2I](https://arxiv.org/abs/2502.21318v1)

§3–4 的同架构消融给出派生描述/像素增强独立贡献的线索；与大型模型的跨配方评分受分辨率、提示扩展、外部标注器和预算混杂。只反对用源图数作为唯一数据尺度。

### [Stochastic Rounding](https://arxiv.org/abs/2502.20566v1)

§2–5 的 BF16 updater 结果依赖学习率、优化器和并行，不能把无偏等同于步数等价；这里动的是参数更新，不是 MXFP4 GEMM。

### [LiteASR](https://arxiv.org/abs/2502.20583v1)

§3–4 先由激活低秩确定 encoder 表示，再以 Whisper/ESB 的 WER 和 encoder latency 衡量；不能用这一阶段速度替整体推理。

### [SafeText](https://arxiv.org/abs/2502.20623v1)

§4–5 对冻结 denoiser、只对齐 text encoder 的防护做窄类别实证，比较正常生成质量和防护，不从分类代理推普适安全。

### [Two-Stage Training](https://arxiv.org/abs/2502.20681v1)

§3–4 的阶段区分依赖两类人为结构及单层训练设定，外部谱图不能证明任意真实语言训练遵守相同阶段。

### [Beware of Your Po](https://arxiv.org/abs/2502.20968v1)

§2/4 对照发现角色间退化不均，说明不能以平均角色质量代签全部安全；报告现象与防御侧证据，不写诱导复现。

### [Pause-tuning](https://arxiv.org/abs/2502.20405v1)

[v1 §3–5、Tables 1–2 与附 D](https://arxiv.org/html/2502.20405v1#S3)对照不改模型、仅插入 pause token、相应微调等设置。Llama-3.1-8B 的 needle 检索在 64K、128K 可见改进，单纯加 token 或不带该 token 调优不稳定，且不同模型和插入方式并非同向。上下文位置、可用 token 和计算量没有作为独立容量约束等价匹配；不声称改善任意长任务或生产时延。New #4，早期提交不等于上线。

### [Cache-of-Thought](https://arxiv.org/abs/2502.20587v1)

[v1 PDF §4–6、Tables 1–3、§8](https://arxiv.org/pdf/2502.20587v1)用 GPT-4o 离线生成的示例，按图文信息为 Qwen-VL/OpenFlamingo apprentice 选少样本上下文，对比直接回答及其他 ICL；例库制作、检索、向模型新增的输入 token 不是免费的。结论限于选定任务/例库及成本模型，不是 KV 重用、生产缓存 TTL、请求尾延迟或普适换小模型保证。New #89。

### [LongRePS](https://arxiv.org/abs/2502.20790v1)

[v1 §3–5、Tables 3–4](https://arxiv.org/html/2502.20790v1#S5)将自采样 CoT 按答案匹配、支持事实及推理内部一致性递进筛选；Llama-3.1-8B 和 Qwen2.5-7B 的 MuSiQue 结果对照 outcome supervision，扩展数据集和单项筛选的收益并非逐项同向。筛选结果依赖评判器；输出长度及多次采样增加的代价不等于同推理预算改进。New #189。

### [Mechanistic Interpretability Identifiability](https://arxiv.org/abs/2502.20914v1)

[v1 §3–5、Fig. 3、附 D.2–3](https://arxiv.org/html/2502.20914v1#S4)：对受控 Boolean 任务的小 MLP 先找电路再解释、先定算法再找映射，按两个路径分别得到多个符合干预条件的解释；搜索为可枚举的稀疏子集，图还排除了找不到解的网络，数量不是完整普查。加入多个任务会在受控条件缩小解释集，但不能由此建立大模型解释的唯一性或不可辨识普遍定理。New #244。

### [Agreement-Based Ensembling](https://arxiv.org/abs/2502.21265v1)

[v1 §3–5](https://arxiv.org/html/2502.21265v1#S3)：联合搜索用解码后的共同前缀判定一致，不直接平均异构 token IDs；另处理前缀推进停滞。英语到德语等 MT 对照用 BLEU/COMET 比较最佳单模型，同词表只作常规插值对照，未充分训练的成员也可能使结果下滑。多模型与 beam 仍消耗额外计算，不引申为通用得分或部署吞吐。New #412。

### [RAG Paradox](https://arxiv.org/abs/2502.20995v1)

[v1 §3–4、Fig. 3、附 C.1](https://arxiv.org/html/2502.20995v1#S3)把离线防御性重排与其他风险实验分开：HotpotQA/NQ 比较文档选择及答案准确率，重排器单独训练，不重训核心生成器或检索器。原设置要求运营侧可访问查询及模型参数；不能修复召回外的真文档或认证来源。在线实验是风险观察，不是缓解对照。只记录防御边界。New #284。

### [FC-Attack 防御对照](https://arxiv.org/abs/2502.21059v1)

[v1 Defense、Tables 4–5](https://arxiv.org/html/2502.21059v1#S6.SS3)比较检测型和防护提示型方案：前者在固定视觉输入评估的残余风险仍高，后者降低风险但正常 MM-Vet 表现也下降。作者对失效原因的表征解释不是模态因果隔离；没有跨领域安全保证或普适阈值。仅保留防御对照，不写攻击操作。New #320。

### [LLMs Have Rhythm](https://arxiv.org/abs/2502.20589v1)

[v1 §VI、Tables I–III、Figs. 13–15](https://arxiv.org/pdf/2502.20589v1)在 16 个本地小模型及 10 个线上模型上比较设备与链路条件。CPU/GPU 时序不同；远端到达时间混入传输，简单分布的重叠明显增加，跨日和跨网的封闭集实验仍存在同供应商混淆。正面结果提示内容加密不能单独替代流量隐私评估；时序不是模型身份证明，认证应以可信部署身份为准。仅报告防守侧。New #90。

### [Emergent Misalignment v3](https://arxiv.org/abs/2502.17424v3)

v2→v3 对照描述从 prompts 相同修正为非常相似；Fig. 4 的跨任务失配现象仍在，但不能从该对照推断完全隔离的唯一原因。保留独立安全回归的设计判断，不复述危险内容。见[定点差分和 owner 拟案](../_sources/daily-20250304/REVISION_DELTAS.md)。

### [Fiddler v2](https://arxiv.org/abs/2402.07033v2)

v1 已按 expert 输入 token 数选择且覆盖长 prefill；v2 §3.2–3.4 把条件改写成跨 workload 的逐 expert 局部成本比较，另给出 CPU kernel，并于 §4 新增 beam 对照。局部最优不能冒充全层最优；不同用例的比值不能合并。见[修订纠正和对照边界](../_sources/daily-20250304/REVISION_DELTAS.md)。

### [BrowserGym v4](https://arxiv.org/abs/2412.05467v4)

§5/6 与 Appendix H 新增外部故障、漂移、内部任务失败和质性轨迹分析；Table 2 区分跳过本身不是 v4 增量。部分借报结果亦非同一执行条件，不当作新榜单。见[修订纠正与已有覆盖](../_sources/daily-20250304/REVISION_DELTAS.md)。

### [Cascading KV v3](https://arxiv.org/abs/2406.17808v3)

附录 Tables 6–10 的新增对照分辨 sparse prefill/dense decode 与跨阶段裁减，OOM、单层计时与全层延迟不混用。原 6.8× 和级联策略已在 v2，不计新增。

### [AQUA-KV v4](https://arxiv.org/abs/2501.19392v4)

Table 2/Appendix E 的 Qwen 基线和量化结果改变旧比较的数值与局部方向，不推出换表原因、缓存普适 bit 成本或实际 wall time。见[修订版本差分](../_sources/daily-20250304/REVISION_DELTAS.md)。

## 5. 缺口与下一步

本窗仍有以下**终态保留项**，不用于正面证据、Books 或无遗漏断言。取得对应原件或授权后，只定点重开受影响项。

- FlexPrefill 的 02-28 Seed 同核心页不证历史全文可访问，03-03 仅可断定 arXiv 公告；Multi-step GD with CoT 同样缺更早会议正文的可查时间。两项以带公开日期的精确早稿恢复。Speculative RAG v2 已核 PopQA 与 Self-RAG 对照是相对 v1 的增量，但缺该增量历史公开版次，见[精确差分](../_sources/daily-20250304/REVISION_DELTAS.md)。不重复尝试受限论坛。
- Babel Tower v2 的提交日期不等于同版可公开读取，CogView4 的树存在不证当时可公开下载；分别等待公开时点和精确版本原件。MXFP4 维持原榜归属，不采用未核的早期会务线索。
- §2 所列历史目录与疑似已删 release 缺口，仅在取得同窗可复查索引、带日期的具名原件或发布记录时重开；当前目录与独立复核不替这些缺失入口签字。混元仅在用户恢复授权后重开，不计零命中。

## 6. 复核

复核者：Harvey（非候选正文及书稿作者）。

结论：通过

[独立终验收据](../_sources/daily-20250304/INDEPENDENT.md#17-独立终验收据)覆盖实际 17 条来源记录与 39 个候选、具名反证和版本差分，并按理由抽查常规排除；不逐项复核宽榜。Ch76、Ch36、Ch31、Ch66 四项实际写入及两侧衔接已独立通过。窗口内不可恢复的原件单独隔离。V3 校验与空白检查通过，机器校验不替独立证据判断。
