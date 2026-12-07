# Daily Research — 2024-03-14

**规范：** V3
**窗口：** 2024-03-13 ～ 2024-03-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:00:18+08:00

## 1. 结论

两个有直接系统影响的判断：Acme 把离线评估的权重加载、GPU 生成与 CPU 评分拆开，说明 GPU 闲等可能来自作业边界，而不只是设备不足；SIMA 说明报告「未见环境」时，必须区分策略没在该环境学过动作和视觉编码器没见过该环境。DOMINO 则给出一个可复查的正确性反例：格式都合法，不代表裁剪后的词表还保留了任务需要的生成路径。

本窗 25 个独立材料家族（24 个首次公开、1 个重要修订）完成 20 项标准审阅、5 项深入审阅，未运行作者实现或复现实验。Acme 的评估作业划分已写入 Ch63，SIMA 的分组件留出已写入 Ch26；两处均完成写后独立复核。历史目录与先行公开问题在 §5 隔离；755 条原榜列表行是发现背景，不是本窗候选数。

## 2. 来源覆盖

分组、日期锚、检索停止点与代表性排除见 [发现记录](../_sources/daily-20240314/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)，解析日期筛选，仅取本窗条目；合作公告与领域案例各一。 | 已检查 | 无具体待恢复材料；RSS 范围内判断。 |
| SRC-ANTHROPIC | [模型新闻历史目录](https://www.anthropic.com/news/models)、[Haiku 公告](https://www.anthropic.com/news/claude-3-haiku)，与 3 月 4 日家族发布去重。 | 已检查 | Haiku 可用性事件不等于新运行机制，无可比部署测量。 |
| SRC-GOOGLE-AI | [DeepMind 历史目录第 9 页](https://deepmind.google/blog/page/9/) 找三月条目的原日；[Google Research 三月目录](https://research.google/blog/2024/03/) 对照 12/14 日；SIMA 官方旧页和作者 PDF。 | 已检查 | Research 当月博客不是无日期论文目录的全量历史证明。 |
| SRC-META-AI | [FAIR / AI at Meta 历史第 8 页](https://ai.meta.com/blog/?page=8)，该页已跨过目标日期（相邻日期 03-20、02-15）。 | 已检查 | 无具名原件缺口；不覆盖被迁移掉的目录。 |
| SRC-QWEN | [官方博客历史第 8 页](https://qwenlm.github.io/blog/page/8/)，3 月 28 日至 2 月 4 日之间无本窗模型/系统条目。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [研究/新闻目录](https://www.deepseek.com/en/news/) 与 [DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math)、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2) 两个官方相邻研究锚。 | 受阻 | 改版研究索引未提供目标日原档；未见具体候选，不推断零发布。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog) 返回 26 条至 2024-05-29；[组织研究入口](https://github.com/MoonshotAI) 只作早期长上下文/系统线索补检。 | 受阻 | 3 月 13 日历史目录未覆盖，未发现可定点恢复的具名候选。 |
| SRC-TENCENT-HUNYUAN | 接力明确暂停，不访问、不加载。 | 受阻 | 授权暂停；不视为无命中，不自动重开。 |
| SRC-ZAI | [Research 首查](https://www.zhipuai.cn/zh/research) 见有日期的现行目录和 [官方发布说明](https://docs.z.ai/release-notes/new-released)；以目标日作过滤。 | 受阻 | 没有能回到目标日的日期分页；不以现行告示否定早期 GLM 发布。 |
| SRC-BYTEDANCE-SEED | [论文/博客 API](https://seed.bytedance.com/en/public_papers)，2024 年源返回按日期倒序；论文 token 0/20/40 末页结束，博客 0 后 token 20 无列表。 | 受阻 | 论文返回 47、总数称 52；博客返回 2、总数称 31，不证明源日无发布。 |
| SRC-BAIDU-ERNIE | [百度研究列表](https://ernie.baidu.com/zh/research/) 可取的初始目录止于 2025-06-30；[ERNIE 公开仓库](https://github.com/PaddlePaddle/ERNIE) 指向较晚 4.5 系列。 | 受阻 | 现行技术博客和仓库没有覆盖目标日期。 |
| SRC-XIAOMI-MIMO | [小米 MiMo](https://mimo.xiaomi.com/) 与 [首代模型技术稿](https://arxiv.org/abs/2505.07608v1) 属于 2025 年之后的 MiMo 来源。 | 不适用 | 目标日期无此来源；不否定其他小米研究活动。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog) 与 [Agent 技术博客](https://agent.minimax.io/docs/techblog) 现行日期列表只返回更晚内容。 | 受阻 | 现存目录不覆盖目标日期；无具名早期原件。 |
| SRC-ARXIV | [2024-03-13 官方 CS 历史公告恢复件](https://web.archive.org/web/20240313043322id_/https://arxiv.org/list/cs/new)；按 ROADMAP 主题筛出题摘、定点查相关改版。 | 已检查 | 公告不是全球首公开证明；CL-ALFRED 的先行公开信号单列。 |

按需只定位已知条目的正式出版记录，不扫描单独的会议批次、框架发布或每周来源；暂停的定点不恢复，不用 Catchup。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Guiding LLMs The Right Way](https://arxiv.org/html/2403.06988v1) | 2024-03-13 | 解析器按完整子词字符序列保留跨语法终结符的合法候选；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) |
| [VideoMamba: State Space Model for Efficient Video Understanding, v2](https://arxiv.org/html/2403.06977v2) | 2024-03-13 | 重要修订：新增 Kinetics-400 分辨率/帧数对照和训练配置，原始 v1 保留在 [03-13](../13/README.md)；不重复评分 | 深入完成 | 仅报告：新增 benchmark 口径，不改扫描布局机制。 |
| [AutoEval Done Right](https://arxiv.org/html/2403.07008v1) | 2024-03-13 | 用少量成对真人标注的残差校正大批低成本标签；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [COMQ](https://arxiv.org/html/2403.07134v1) | 2024-03-13 | 固定层校准人口内联动离散权重码和连续 scale 的无反传 PTQ；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同类局部重建中的优化器选择。 |
| [Rebuilding ROME](https://arxiv.org/html/2403.07175v1) | 2024-03-13 | 连续编辑崩溃的现象随原实现和数据集改变；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖 `WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [Which LLM to Play?](https://arxiv.org/html/2403.07213v1) | 2024-03-13 | 把追加微调视为会改变候选收益的探索成本，而非静态模型路由；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限收益曲线的选择策略。 |
| [Curry-DPO](https://arxiv.org/html/2403.07230v1) | 2024-03-13 | 将同 prompt 的多个候选按评分差构造偏好课程；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 `TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [RoLD](https://arxiv.org/html/2403.07312v1) | 2024-03-13 | 分离视觉条件动作轨迹重建与 latent 去噪策略，检验跨来源的预训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限轨迹 codec 对照，不改真实控制合同。 |
| [IM-Unpack](https://arxiv.org/html/2403.07339v1) | 2024-03-13 | 通过展开越界整数，以低位多次乘加精确重建已量化乘积；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [NavCoT](https://arxiv.org/html/2403.07376v1) | 2024-03-13 | 先监督下一观测描述，再监督已知拓扑邻居选择和动作；2 + 1 + 2 = 5 | 标准完成 | 仅报告：导航候选接口内的局部条件。 |
| [SVD-LLM](https://arxiv.org/html/2403.07378v1) | 2024-03-13 | 用激活白化校准截断损失，顺序重拟合以适应上游压缩后的输入；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Hallmarks of Optimization Trajectories](https://arxiv.org/html/2403.07379v1) | 2024-03-13 | 用更新方向相似度区分优化设置下同一类轨迹的探索或停滞；2 + 1 + 2 = 5 | 标准完成 | 仅报告：稀疏快照的诊断证据。 |
| [SmallToLarge](https://arxiv.org/html/2403.07384v1) | 2024-03-13 | 聚类小模型逐样本的 loss 曲线，为目标模型选 SFT 数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两类负载中的数据代理。 |
| [MoAI](https://arxiv.org/html/2403.07508v1) | 2024-03-13 | 专用视觉输出先文本化再压缩，与像素表征共同进入模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定专家及融合的局部实例。 |
| [Truth-Aware Context Selection](https://arxiv.org/html/2403.07556v1) | 2024-03-13 | 将模型内部可信度探针转成位置遮罩，并对接受真信息与拒绝假信息分别测量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：待外部真值校准的防御性诊断。 |
| [Characterization of LLM Development in the Datacenter](https://arxiv.org/html/2403.07648v1) | 2024-03-13 | 将模型加载、GPU 生成、CPU 评分分责并实测评估完工时间；2 + 3 + 2 = 7 | 深入完成 | 整合 `PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#为什么调度会成为-ai-平台的核心问题) |
| [SSM Meets Video Diffusion Models](https://arxiv.org/html/2403.07711v1) | 2024-03-13 | 双向 SSM 代换时序注意力，给出质量与显存的有限可行域对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视频生成局部时序算子，不是世界模型。 |
| [StableToolBench](https://arxiv.org/html/2403.07714v1) | 2024-03-13 | 工具环境漂移与 judge 波动分责，测试分母依据可解性；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Synth²](https://arxiv.org/html/2403.07750v1) | 2024-03-13 | 数据产生者和 VLM 直接共享量化图像表示，不经像素重建再编码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：共享 codec 的合成训练实例。 |
| [Fine-tuning LLMs with Sequential Instructions](https://arxiv.org/html/2403.07794v1) | 2024-03-13 | 在示教中显式保留前一子任务输出，对照组合指令的偏离；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 `TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [Beyond Memorization](https://arxiv.org/html/2403.07805v1) | 2024-03-13 | 能按序背出内容并不等于可按句位键直接取出；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 `WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [Branch-Train-MiX](https://arxiv.org/html/2403.07816v1) | 2024-03-13 | 独立领域 CPT 后保留分支 FFN，合并非专家层再训练稀疏路由；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#专家化模块化与更新边界) |
| [MoPE-CLIP](https://arxiv.org/html/2403.07839v1) | 2024-03-13 | 用跨模态检索退化决定 CLIP 组宽/深剪枝，而非单模态参数幅值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CLIP 的特定压缩验收。 |
| [Rethinking Generative LLM Evaluation](https://arxiv.org/html/2403.07872v1) | 2024-03-13 | 选择顺序和作答接口会改变 MCQ 得分，不能代理开放回答质量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SIMA: a generalist AI agent for 3D virtual environments](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/) | 2024-03-13 | 跨虚拟世界的统一观测–动作接口给出行为留出与编码器见过环境的反例；2 + 2 + 3 = 7 | 深入完成 | 整合 `MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#evaluation-ladder) |

## 4. 证据与知识整合

以下 arXiv 新事件固定为各自 exact-v1，VideoMamba 修订事件固定为 exact-v2；不借用后续版本的数字。每项只取列出的必要方法/评价，不给跨硬件或生产 SLO 保证。

### [Guiding LLMs The Right Way](https://arxiv.org/html/2403.06988v1)

§2.4、§3.2–3.6、§4.1–4.3/Tables 2、4。离线把词表 token 可消费的字符路径按 scanner 状态排入树，在线 parser 判合法，较短 lookahead 可保输出语法却误剪跨越多个终结符的合法 token；足够深才保留完整允许集合。GSM8K、CoNLL-2003 的 JSON 对照中，低 lookahead 会改变空白和结构，影响任务；schema 场景与 free-form JSON 的猜测收益不同，不转引倍率。Ch51「结构化生成」已有完整 token 拼写推进、缓存的局部判定与语义验收分责；这里不讨论规避防护，也不把格式完备等同功能正确。

### [VideoMamba: State Space Model for Efficient Video Understanding, v2](https://arxiv.org/html/2403.06977v2)

Replacement 命中 exact-v2，必要差异见 Appendix 0.A/Table IX 和 0.B/Tables X–XVI，对照 [v1](https://arxiv.org/html/2403.06977v1) 的 §3.2/§4。新增表将不同帧数、输入分辨率、模型尺寸和训练设定列在一起，支持各所列配置内读质量/计算取舍；比较对象的额外数据、预训练与测试 clip/view 计算口径不同，不能把准确率变化归因于 SSM 或帧数单一变量。新附录让训练和数据人口可解释，不提供同精度条件下的服务延迟或新的扫描机制；原 v1 机制不重迁或重复采纳。

### [AutoEval Done Right](https://arxiv.org/html/2403.07008v1)

§2.2 Eq. 8/区间、§3.2–3.3。合成标签预测的大样本均值减去有代表性成对人标子集上的预测偏差（也可降权）；固定权重、同源抽样和标签定义下才有原稿无偏论证。Arena 用 3,355 个成对人工/GPT-4 比较覆盖六个模型，校正的是所测人口和评价量，不把合成判分当真人真值；配对强度不足可退回人评。Ch66 的 PPI 人工校正已承载这一论点，非陌生人口上的自动泛化。

### [COMQ](https://arxiv.org/html/2403.07134v1)

§3.1–3.2、§4.1–4.3。对给定校准激活的层输出残差，固定 scale 按贪心坐标依次更新整数码，再固定码更新 scale；缩减的是校准目标，不证明全网最优。作者的视觉 Transformer/CNN 分类以及 greedy 对 cyclic 的层重建对照支持此实现分支，不能外推到 LLM 任务或已编译低位推理。

### [Rebuilding ROME](https://arxiv.org/html/2403.07175v1)

纠错按受影响内容深入。§3.1–3.4/Figs. 3–5 与 Appendix A/Figs. 6–7：对照 CounterFact、zsRE 的编辑个例和连续编辑，原实现的大更新范数与后续性能突降可同时出现；重实现下范数较小，GPT-J/GPT2-XL 所测序列不再出现同一型崩溃。v1 结果是实现/数据条件的反例，不把发现压成「唯一错误已证明」，不把无突降当编辑事实不串扰；需要分测目标成功、旁侧效果、下游回归。Ch5 的编辑章节已经区分小参数更新、相对表示尺度与实际下游效果。

### [Which LLM to Play?](https://arxiv.org/html/2403.07213v1)

§3.1–4.2、§5 中合成/模型选择实验。拉某个候选会为它推进一个微调阶段，因此当前收益和未来饱和值不同；TI-UCB 用转折检测更新估计。对数 regret 的证明依赖指定线性增长再突变为平台的曲线、置信条件等，不是任意微调收敛定理；基于固定曲线和有限工作负载的对比不能直接替代线上 SLO 路由。

### [Curry-DPO](https://arxiv.org/html/2403.07230v1)

§3.1–3.4、§4–5、§7。UltraFeedback 的 GPT-4 分数和 OpenAssistant 人类排序各自决定先用较易区分的 pair、再加入近邻；保留 pairwise DPO 目标。和单 pair 对照的收益同时可能受监督量、pair 构造和排序影响，不能只归给课程顺序、不证明 judge 普遍有效。Ch34 已有按 score gap 排训练次序，及需固定 pair、reference 与独立收验的具体论点。

### [RoLD](https://arxiv.org/html/2403.07312v1)

§3.1–3.3、§4.1–4.3。CVAE 从示教动作和观测建立轨迹 latent；条件去噪采样后再解码动作，不是把任务文本当直接控制。Robomimic、Meta-World 的 50 次不同 seed 模拟试验及保持相近模型参数的直接 latent 回归消融支持分离设计；去掉 LAT 的观测明显退步。不等价于实机跨 embodiment 转移，命中不同策略需同时验 codec、动作解码和闭环。

### [IM-Unpack](https://arxiv.org/html/2403.07339v1)

§2–4、§5 与 Tables 8–10：将含越界值的行、列或内积维拆成窄码贡献，再按位权组合部分和；在累加范围足够且 scale/舍入一致时，「精确」参照是拆分前的整数乘积，不是原浮点训练。LLaMA-7B 各 GEMM 展开比例不同，权重可一次处理、动态激活不同，额外整数计算/布局和累加不能从比例推得 kernel 加速。Ch49 的异常值拆码重组已区分整数保持、布局代价与实际消费者。

### [NavCoT](https://arxiv.org/html/2403.07376v1)

§C-A、§D-A–D-D、§E。先产生下一视点的文字目标，随后从已给的可导航候选中匹配，再输出动作；有可导航图/视图候选是关键前提。R2R/RxR 等和直接动作预测的受限对照检验了这种监督，可解释标签和猜到图中的正确下一点不能证明学会了 action-conditioned 环境生成或开放物理控制。

### [SVD-LLM](https://arxiv.org/html/2403.07378v1)

§3.1–3.2、§4.1、§4.4/Table 7。校准输入矩阵的二阶矩满秩等条件下，用 Cholesky 因子换坐标，谱尾对应校准层输出误差；顺序重构则在前层已压缩所产生的输入上做局部拟合。相同 256 条 WikiText-2 校准样本上的 LLaMA-7B 消融只支持指定压缩率和数据，不能证明最优全网质量、分布迁移、自动 KV 节省或服务加速。Ch49 已分别解释输入加权因子化与上游压缩后输入改变的三个重构参照。

### [Hallmarks of Optimization Trajectories](https://arxiv.org/html/2403.07379v1)

§2–5/Figs. 6、8。用训练更新方向的 pairwise cosine 图和汇总 MDS 看 warmup/中后期方向变化；视觉控制下 momentum、decay、学习率与 batch 会影响统计。Pythia 的 8 个尺寸各选每第四个 checkpoint 后见到随规模变化，但最后两个点不单调；跨架构、采样粒度和超参不能当作固定定律，方向相似度也不直接证明泛化或收敛。

### [SmallToLarge](https://arxiv.org/html/2403.07384v1)

§4–5.4/Figs. 2–3。以不同训练 checkpoint 对同一例子的 **loss 而非 gradient** 序列聚类，按簇选例，再把选择迁移给重模型。MathInstruct 上有限预算下和随机/其他选法比有人口局部收益；选样小模型本身的训练、打分和聚类有成本，较弱模型相近的曲线不表示两个例子等价或其他目标同样节约。只保留数学推理部分的局部结论。

### [MoAI](https://arxiv.org/html/2403.07508v1)

§3/Figs. 3–4、§4。将检测、分割、场景关系和 OCR 输出按模板转成辅助 token，经可训练查询压缩，Mixer 才和视觉/语言 feature 混合；不是外部专家被 InternLM-7B 免费吸收。作者零样本场景理解对比支持保留外部表示分支，辅助模型误差、文本化丢失、成本和对照家族不同不能归为同算力无条件改进。

### [Truth-Aware Context Selection](https://arxiv.org/html/2403.07556v1)

§3.1–3.3、§4.2–4.4。先以模型内部表征训练探针再生成注意力遮罩；区分接受真实信息和拒绝错误信息，避免单靠「更少相信上下文」充作改进。ConflictQA/TruthfulQA 人为构造的比较不能认证外部事实，模型既有知识错误或更新事实需靠独立来源判真，不能直接把 probe 当信任策略；不采用进一步攻击构造或操作步骤。

### [Characterization of LLM Development in the Datacenter](https://arxiv.org/html/2403.07648v1)

§2.2–2.3、§4.2/Fig. 13、§5.3、§6.2/Fig. 16。2023-03～08 两个内部 GPU 集群中，训练失败会造成重提及进度损失，且每个评估任务分别拉同一 checkpoint、生成后占卡评分，会消耗未计入简单利用率的容量。节点共享内存先装权重；GPU 输出作为文件交 CPU；按先验耗时打包或分片数据集。单一 7B 模型、63 数据集的一/四节点对照是离线完工时间，不提供生产带载或在线 SLO 的对照；精度、在线并发/SLO等不作为可移植依据。Ch63 已在有用容量论点之后落一段，绑定中间产物和重试成本是该章推断，不是论文明示的线上协议。

### [SSM Meets Video Diffusion Models](https://arxiv.org/html/2403.07711v1)

§3.2、§5.1–5.3/Tables 2–3。去噪全段可用双向 S4 处理时间维而保留别的成分；不等于因果流式生成。UCF101 在两种分辨率结果有差，MineRL 64 帧有同设定可比质量，150 帧时该 temporal Attention 对照遇显存错误，不能报 150 帧同质量加速，也无持久环境状态或因果 rollout 证据。

### [StableToolBench](https://arxiv.org/html/2403.07714v1)

§2/Fig. 4、§3.1–3.2、§4.2–4.6。相同工具请求先回放已保存返回，缺失可用的真实响应才以模型模拟；把基准可解性单列，作者用固定 GPT-4 版本评分。受控 API 下线、模拟/缓存消融和小规模人工比对子集，证明特定评测更稳定，不证明模拟等真实，也不消除 judge 的版本和偏差；模拟状态不能冒充真实副作用。Ch66 已有按工具数据可变性选择 fixture/真实回读，以及先证可解、再解释分数的两段。

### [Synth²](https://arxiv.org/html/2403.07750v1)

§3.2–3.3、§4.1–4.2、§5。共享冻结 VQ-GAN 的表示，合成端生成码，VLM 直接消费嵌入；减少一次图像 decode→encode，不等不需要付生成器和共享 codebook 的训练价。CC12M/GenPair→MS-COCO Karpathy 划分的 CIDEr 只测此编码与 caption 人口；外推到像素保真、视觉推理和独立表征不成立。

### [Fine-tuning LLMs with Sequential Instructions](https://arxiv.org/html/2403.07794v1)

§2、§3.2、§4.2–4.4、§5.1。把译文/图像描述等中间目标和最后答案一并写入示教，和 vanilla Alpaca/相应视觉模型对比。原题的规模反例与 SFT 主要对照不是同一批模型；复述或转述的受限收益不证明生成文本反映真实内部推理，也不证明任意未见顺序会学到。Ch29 已有把原子技能和组合 trace 监督分开验收的内容。

### [Beyond Memorization](https://arxiv.org/html/2403.07805v1)

§3–5/Fig. 3：将已写入模型但未给读协议示例的验证文段放在独立人口；可按顺序复述，按编号选择特定句子则明显更依赖靠前位置；把原文放回上下文的对照能改善。由此只区分存入证据、按顺序读出和跳读；人工文档 ID/句位与 GPT-2 设置不是任意参数知识库的结构证明。Ch5 已有记忆覆盖、压缩失真与可读出性/读头权限分责，不把基础认知重复移入 RAG。

### [Branch-Train-MiX](https://arxiv.org/html/2403.07816v1)

§3.1–3.3、§4.1–4.3/Tables 1–2。由同一 Llama-2 7B 独立继续训练领域分支，加一份通用 seed；平均非 FFN 权重，保留各 FFN 作专家，再学逐 token 路由。与稠密、BTM、数据匹配/计算匹配 sparse upcycling 的对照各有不同预算，BTM 无末段训练；只在受测任务和训练资源下获益，不意味着领域语义固定或部署通信不再发生。Ch21「统计偏好不是固定知识部门」已实质承载独立域训练和联合路由的替代分支，以及共享坐标与校准成本。

### [MoPE-CLIP](https://arxiv.org/html/2403.07839v1)

§3、§4.1–4.3/Tables 3、5。看遮掉模块后图↔文检索退步，再决定组宽及层深，教师蒸馏另计；对照 CLIP-ViT-L/14、幅值剪枝和现成小模型。两个方向、两个训练阶段及数据预算不能合并；模块探针对 CLIP 检索有参考，不能外推到所有生成式 VLM 或宣称服务省时。

### [Rethinking Generative LLM Evaluation](https://arxiv.org/html/2403.07872v1)

§3/Tables 1、3、4 和 §4。循环改变选项次序、区分 restricted-choice 与 whole-vocab 解码后，判为正确的问题人口发生变化；同题的开放答案与选项预测也可能不一致。RWQ-Elo 另用 GPT-4 对开放回答作两两偏好判断，衡量的是不同分布和目标，不能替代人评或真值。Ch66 已将标签/位置扰动和开放生成的评价接口拆开。

### [SIMA: a generalist AI agent for 3D virtual environments](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/)

3 月 13 日官方旧页链接的 [DeepMind 原技术稿，固定对象 generation](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/sima-generalist-ai-agent-for-3d-virtual-environments/Scaling%20Instructable%20Agents%20Across%20Many%20Simulated%20Worlds.pdf?generation=1710238522026520) §§3–4.2/Figs. 4、8–9，以屏幕和语言输入、键鼠输出做行为克隆；使用预训练视频模型的表示，不用显式视频 rollout。多环境 vs 专家、leave-one-out 和 no-language 对照不能混读：策略未用该环境的动作示教，不等于编码器未用该环境的视觉数据微调；Goat Simulator 3 在所述实验中没有已知的这一视觉微调混杂，不代表所有上游预训练也没见过。三次种子的主模型与多数单种子的对照、异质 judge、短任务、人类差距都保留。Ch26「Evaluation ladder」已在 ToyBlocks 和 Embody 之间补入这项分组件留出要求；真实机器人部署仍需实际闭环证据。

## 5. 缺口与下一步

- 本窗终态保留项：[CL-ALFRED](https://arxiv.org/abs/2403.07548v1) 为 3 月 13 日 arXiv 新公告，却明示 ICLR 2024 及带工程主页，存在在先正文公开信号。保留其已有 exact-v1 与初筛判断，不将发现日当作首公开；取得原作者公开正文快照或具公开日期的精确会议原页后，只定点重开该家族日期/准入。
- 本窗终态保留项：DeepSeek、Moonshot、Z.ai、百度 ERNIE、MiniMax 的可见官方网页历史断档以及 Seed 2024 论文/博客日期记录不完整。替代材料是对应官方技术目录的 2024-03-13 archive/feed、可复算日期过滤或该日具名技术原文（Seed 可用实际返回全 52 条论文和 31 条博客可核日期的官方列表）；只重开相应 §2 行与命中文章，不以当前目录或 API 总数证明零发布。腾讯混元与指定 OpenReview 定点不查询，只有用户解除暂停才复开其源。
- 以上保留项不用于正面证据、Books 或无遗漏断言，不阻塞其余确定证据的独立验收。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

独立检查历史目录的已查边界、原榜三组终点、25 个家族的实际增量、审阅层级和 Books 处置；抽查 Haiku 可用性、通信综述、LookupFFN 早稿及没有实质差额的替换。VideoMamba 的 v2 新附录不重计 v1；CL-ALFRED 首发仍隔离。Acme 和 SIMA 的真实书稿增量由非写入者 `mar14` 对照精确同期原件和相邻段落后通过；本日未做代码运行或实验复现。单份 V3 与修改范围内空白检查通过。
