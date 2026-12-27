# Daily Research — 2025-08-19

**规范：** V3
**窗口：** 2025-08-18 ～ 2025-08-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T20:15:46+08:00

## 1. 结论

已恢复 8 月 18 日官方 CS 日榜：373 项 New、40 项 Cross、222 项 Replacement。现在已写 20 条：17 项论文（含 Cross）、两项重要修订和 Qwen-Image-Edit 制品开放。20 项已实际读回，最后五项来自原榜具名后批，分别是负向视觉控制、分类模型模块、有限宽理论、多视图编辑及解码阶段评价。两条有窗前制品时间疑点的线索不拿尚未确认的日期充数；已通过独立日级复核：1 条已有覆盖，19 条仅报告，无 Books 写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [窗内 Research Index 原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250819/hume-openai-index-20250818150836.html)和具名 Status | 已检查 | 仅可见索引页，末段无进一步档；运行状态不构成研究材料 |
| SRC-ANTHROPIC | [窗内](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250819/hume-anthropic-research-20250818114536.html)和[窗后邻接](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250819/hume-anthropic-research-20250818162935.html) Research 目录的 `publishedOn`，两份同最新技术日期 | 已检查 | 只签两个官方目录切片，Settings/抓取日期不是发布 |
| SRC-GOOGLE-AI | [Google Research Blog 八月](https://research.google/blog/2025/08/)夹窗，DeepMind Research 历史概览与出版选录已查 | 受阻 | 可见日流和按月目录不代 Google Pubs/DeepMind 学术目标日原件 |
| SRC-META-AI | FAIR 日期定位、[工程目录第二页](https://engineering.fb.com/category/ai-research/page/2/)和具名 CWM 许可/正式披露 | 受阻 | 许可更新不是开放，工程选录不代历史 FAIR 当日原件 |
| SRC-QWEN | [官博](https://qwenlm.github.io/blog/)次日正式说明与 [Qwen-Image-Edit 本日开放实证](../_sources/daily-20250819/SOURCES_HUME.md#已核正控qwen-image-edit-开放事件提请独立准入) | 已检查 | 开放事件已通过独立准入；只保开放事件与次日博文分开，不定量泛化 |
| SRC-DEEPSEEK | [官方 API](https://api-docs.deepseek.com/news/news250821/) 08-21 → 05-28，英文 Research 的目标日档未取得 | 受阻 | 可见 API 日历不代学术/研究时序，后档不作当日正证 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)的 08-22 → 08-01 与具名官方 repo Releases | 已检查 | 空 Releases 不等无制品；只签当窗正式文章切片 |
| SRC-TENCENT-HUNYUAN | 用户明确停止，未请求入口或替代 | 受阻 | 仅在用户解除限制后定点重开 |
| SRC-ZAI | Research/官方版本入口已取；具名 GLM-4.5V 当日模型卡只修引文；原榜 #539 v4→v5 仅换标题词序 | 受阻 | 两条具体机械改动均不成新贡献，研究目标日目录不可复核 |
| SRC-BYTEDANCE-SEED | [论文首面](../_sources/daily-20250819/hume-seed-papers-2025-first.json)、[Blog 首面](../_sources/daily-20250819/hume-seed-blog-2025-first.json)与官方窗内论文页 | 已检查 | 分别夹住本日；下页已越过 07 月范围，限载明带日文章 |
| SRC-BAIDU-ERNIE | [官方中文 Research](https://ernie.baidu.com/zh/research/) 和 [官方英语 Blog 第 2 页](https://ernie.baidu.com/blog/page/2/) 日期切片 | 已检查 | 08-14 → 09-12 之间均无可见当日技术发布，不推所有仓库提交 |
| SRC-XIAOMI-MIMO | [Paper 目录](https://mimo.xiaomi.com/) 06-04 → 09-19 与 MiMo-VL 正式 Releases | 已检查 | 已发表条目和具名发行查询，不查普通开发历史 |
| SRC-MINIMAX | [英文 News 第 6 页原响应](../_sources/daily-20250819/hume-minimax-news-en-p6.json) 08-22 → 08-11 → 08-05，中英 Research 及 Agent Tech 历史定位 | 受阻 | News 夹窗但不能替 08-18 技术历史列表，目标定位仅回错年 |
| SRC-ARXIV | [官方原榜](../_sources/daily-20250819/arxiv-cs-20250818-official.html)、[首批 & 具名版本](../_sources/daily-20250819/INDEPENDENT_ENTRY_20261123.md)与[有界后批实查](../_sources/daily-20250819/COVERAGE_TAIL.md) 与[独立末批](../_sources/daily-20250819/INDEPENDENT_LAST_FIVE_20261123.md) | 已检查 | 按四个主线的题摘、Cross 普通样本和 Replacement 状态分层；两条同核日期保留见 §5，不是 635 份全读 |

## 3. 候选与判断

[独立首批准入](../_sources/daily-20250819/INDEPENDENT_ENTRY_20261123.md)已通过；以下仅列已落作者标准审阅的部分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SeamlessFlow](https://arxiv.org/html/2508.11553v1) | 2025-08-18 | 不同能力标签决定计算资源何时切换训练/采样，保留多版本轨迹；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 可恢复 Rollout](../../../../books/part-04-training-system/36-distributed-training.md#L1773)，行为版本消费见 Ch33 |
| [CHORD](https://arxiv.org/html/2508.11408v1) | 2025-08-18 | 训练中在线样本与专家辅助监督分别定义，门控阶段和 token；2+2+2=6 | 标准完成 | 仅报告：归 `TRAIN-GRPO`；两种辅助权重同时改全局调度，不能独立选择有效的 token 门 |
| [ELIB](https://arxiv.org/html/2508.11269v1#S4.SS2) | 2025-08-18 | 以模型字节和估算 KV 字节测算峰值带宽利用率，再用真实端侧指标反证；2+1+2=5 | 标准完成 | 仅报告：估计流量/时间不能替真实字节计量或 GPU 严格性能台架 |
| [MoNaCo](https://arxiv.org/html/2508.11133v1) | 2025-08-18 | 多文档 QA 将证据收集、给足文档与答案组合分别评价；2+2+2=6 | 标准完成 | 仅报告：新基准不是可推广的生产检索排序或事实保证 |
| [IOVQA](https://arxiv.org/html/2508.11170v1#S4.T5) | 2025-08-18 | 将视觉评分标签离散化和训练 loss 位置分别比较；2+1+2=5 | 标准完成 | 仅报告：受测评分小差额不能替标签有效性、输出格式和部署校准 |
| [GVT](https://arxiv.org/html/2508.11183v1) | 2025-08-18 | 将视频中静动态可复用表示显式分组，独立验 tokenizer 和消费者；2+2+2=6 | 标准完成 | 仅报告：一致 token 数下的有限 UCF101 对照不等实际码率、端到端时延或所有消费者改善 |
| [DR. SAF](https://arxiv.org/html/2508.11582v1) | 2025-08-18 | 利用受测策略的可解边界调整推理预算，拆分准确率、输出与训练时间；2+2+2=6 | 标准完成 | 仅报告：固定数学任务及模型的组合策略，未定位普适停止界或真实模型自知 |
| [CSGO](https://arxiv.org/html/2508.11287v1) | 2025-08-18 | 把分层权重装载与前段计算重叠，按异构节点重新切层；2+2+2=6 | 标准完成 | 仅报告：真实链路与模型装载未直接测，保标准的冷热分账 |
| [ADMIRE-BayesOpt](https://arxiv.org/html/2508.11551v1) | 2025-08-18 | 以多档规模的训练试验共同选择数据混比，区分搜索费与最终大模型费；2+2+2=6 | 标准完成 | 仅报告：受测规模和选定混合空间的净费用不等通用数据配比策略 |
| [ElasticMM v2](https://arxiv.org/html/2507.10069v2) | 2025-08-18 | 重要修订：注明基线所含模型支持并移除旧生产流量图，不重复评分 | 深入完成 | 仅报告：版本限定的是测量身份，不是新增调度或性能结果 |
| [Central Path PPO v2](https://arxiv.org/html/2506.00700v2#S3.E12X) | 2025-08-18 | 重要修订：将可行性主张收至最终策略，不重复评分 | 深入完成 | 仅报告：有限约束模拟的终点结论不替 LLM 训练过程的约束保证 |
| [Qwen-Image-Edit · 制品开放](https://huggingface.co/api/models/Qwen/Qwen-Image-Edit/discussions/1) | 2025-08-18 | Qwen-Image 家族的可核查开放制品，可据固定资产另行评估编辑；1+2+2=5（开放事件，不重评根稿） | 标准完成 | 仅报告：本窗变化是公开制品，机制已在根稿披露；不认证效果或性能 |
| [BeyondWeb v1](https://arxiv.org/html/2508.10975v1#S4) | 2025-08-18 | 固定来源后分辨重写方式、重写者和真实数据重用，拆同 token 与同质量预算；2+2+2=6 | 标准完成 | 仅报告：本次受测配比的省训练 tokens 不等优化整链或通用合成配方 |
| [EMLIO v1](https://arxiv.org/html/2508.11035v1#S5) | 2025-08-18 | 存储侧预成批和传输重叠，把训练的等待与 I/O 能耗分别计量；2+1+2=5 | 标准完成 | 仅报告：视觉台架的转折点，不替当前语言模型数据平面默认 |
| [EVCtrl v1](https://arxiv.org/html/2508.10963v1#S3) | 2025-08-18 | 条件支路内的空间刷新和时间复用改变缓存粒度；2+2+2=6 | 标准完成 | 仅报告：控制信号有限，不能由阈值和局部质量推出全采样无损 |
| [VSF v1](https://arxiv.org/html/2508.10931v1) | 2025-08-18 | 少步生成中把负面条件约束与正面提示保持分别测量；2+1+2=5 | 标准完成 | 仅报告：弱视觉评分与受测少步条件不能承诺产品级控制或全链收益 |
| [NeMo v1](https://arxiv.org/html/2508.11348v1) | 2025-08-18 | 训练时划分可重用的神经元子集，按分类子任务取模块；2+1+2=5 | 标准完成 | 仅报告：固定任务子集的神经元保留率不等 LLM 专家或上线成本 |
| [Finite-Width NTK v1](https://arxiv.org/pdf/2508.11522v1) | 2025-08-18 | 以图规则显式计算有限宽核与预激活的联合统计，而非用极限核冻结近似；2+1+2=5 | 标准完成 | 仅报告：初始化 MLP 的渐近展开不替实际 Transformer 训练结论 |
| [CoreEditor v1](https://arxiv.org/html/2508.11603v1) | 2025-08-18 | 把跨视角几何与语义对应、候选参考选择分开评价；2+1+2=5 | 标准完成 | 仅报告：形成一致编辑不保证物理正确，原几何还会限制大变形 |
| [Reward-guided Multimodal Decoding v1](https://arxiv.org/html/2508.11616v1) | 2025-08-18 | 在不改主生成模型参数时，用解码期评分分开控制对象覆盖与错误提及；2+2+2=6 | 标准完成 | 仅报告：对象代理与真实事实分开，解码、评分和候选搜索必须付费 |

## 4. 证据与知识整合

### [SeamlessFlow](https://arxiv.org/html/2508.11553v1)

New #340，v1 §§3–5/Figs. 5–7。资源可在其标签允许的角色间切换，轨迹管理服务记录暂停前后 token 的实际策略版本，不把半段在新模型恢复后当同一版本 on-policy。所报与 verl 的数学单轮对照用 32×H800，Fig. 5 的样本吞吐轴是最长 8K，token 吞吐轴是最长 20K，不能用一组速度替另一组。最大 64K 的良性代码评测仍用 Qwen3-8B／32B，但任务及 32／64 GPU 配置是另组。标签迁移、权重同步、半段状态重建和数据利用须付费；与框架总和的对比不隔离调度一项的收益，也不认证任意负载真的无空档。 已有 [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#L1773) 将恢复的权重和在途状态分开；[Ch33](../../../../books/part-04-training-system/33-grpo.md#L3649) 按真实版本边界消费各位置生成时的 behavior logprob，可用无歧义的同版本连续段保存 token 身份，不必增写第二处。

### [CHORD](https://arxiv.org/html/2508.11408v1)

New #256，v1 §§3–4/Figs. 5–6/Tables 1–2。将外部专家 token likelihood 作为 on-policy RL 的辅助项，分别用全局系数控制阶段、局部权重控制不同 token 的监督；辅助样本并不因此变成在线策略样本。Table 1 的 Qwen2.5-7B 对照中，SFT-best+RL、衰减全局系数、固定全局系数加 token 权重的 AIME25 为 16.3／17.9／17.2，MMLU-Pro 为 51.3／43.3／56.2。两种辅助版全局调度也不同，不能把差额全归于局部权重；5k 专家题与 20k RL 题不重合，同底座也不等同成本。专家数据量、构建、采样和额外 loss 都要计；对不同初始模型和训练配方，不能把同一全局权重当普适。 [Ch33](../../../../books/part-04-training-system/33-grpo.md#L1537) 已规范原 rollout 辅助独立专家 CE；本稿的全局与 token 权重并非同一现有规则，但证据无法迁移出通用门控/退火决定，因而只报告，不改变 Ch29/Ch33 职责。

### [ELIB](https://arxiv.org/html/2508.11269v1#S4.SS2)

New #179，v1 §4.2/Eqs. 1–3、§5/Table 6。作者用模型参数字节与估算的总 KV 字节除以 TPOT，再除设备名义峰值；其算式不是硬件计数器，batch 总 KV 与单请求 TPOT、批吞吐倒数必须明确不能互换。三种端侧平台和同一 LLaMA-7B 的五种量化配置把 throughput、延迟与 perplexity 分开，不以单一 MBU 证明硬件瓶颈、质量无损或同一 workload 下设备优劣。Table 6 的 NanoPI Q4_0 切换受测后端时，吞吐 2.93→3.97 tok/s 而 PPL 6.58→54.32，不据此归因为某通用后端缺陷。冷启动装载和 TTFT 也不是同一个分母。

### [MoNaCo](https://arxiv.org/html/2508.11133v1)

New #113，v1 §§3、5、6/Fig. 9、附表 6。人工分解 1,315 答题任务，并为部分中间问与支持文档保标注。将 closed-book、BM25 检索和完整目标文档作为三臂：GPT-4o 和 Llama-3.1-405B 在 oracle 条件有约 10 点提高。附表 6 中 GPT-4o 的 closed-book／BM25／oracle F1 为 48.98／37.28／58.67，Llama-3.1-405B 为 47.67／35.06／58.83，不混入摘要另一汇总的 61.2。评价采用 GPT-4.1 对照 gold 的匹配，非字符串直接判分；检索弱时加入不相关内容可能使任务更难；这不判唯一推理路径、任意问题的事实性或生产中使用相同索引就能重现。

### [IOVQA](https://arxiv.org/html/2508.11170v1#S4.T5)

New #133，v1 §§3–4/Table 5。将评分改写为两位整数标签，并可只让评分的目标数字位置进入 SFT 监督；标签离散和 loss mask 是两项不同变动。表内同底座的小数标签、整数无 mask、整数带 mask 的综合指标为 0.60／0.63／0.64，不能当每题正确比例或挑战赛名次的独立因果。分桶分辨率、标注代价和评估人口限制解释；loss mask 不是推理时的输出约束，不应采用为通用人类主观评分标尺。

### [GVT](https://arxiv.org/html/2508.11183v1)

New #140，v1 §3、§4/Tables 3–4。时空表示生成输入自适应的二维 Gaussians；静态部分跨帧共享、动态部分随帧表达，避免把所有区域塞同样网格。UCF101 消融的固定划分用与完整版相同 token 数，rFVD 为 40 对 12.6（都是 1,868 tokens），支持“选哪些共享”独立于“数量多少”；Table 3 的重建视频交分类器另验，不能由该分类对照证压缩后更好地训练生成器。属性位宽、估计率、编解码成本和意料外运动退化都需另验。

### [DR. SAF](https://arxiv.org/html/2508.11582v1)

New #354，v1 §3、§4.4/Table 2、§4.3/Fig. 5。估计推理预算边界、用不同长度反馈和保留边界训练三者合成，不能用总输出 token 的降幅代准确率或训练净费。Table 2 在五个具名数学集合把精度、长度和效率分开；替代 adaptive length management 的简单长度惩罚使平均长度从 2,773.2 降到 2,105.1，但准确率 75.28→67.54、作者效率分 13.65→11.96，保更短不一定更好。Fig. 5 是另一组 Qwen-3 蒸馏模型训练对照，不能与 Qwen2.5 总输出和同题正确率强合。多轮训练、估计边界和留出任务回归仍付费；熵/长度/自产难度代理不等因果能力或提前停错都可恢复。

### [CSGO](https://arxiv.org/html/2508.11287v1)

New #191，v1 §§III–V/Fig. 3。下游分片的加载可与上游前向同时推进；分层选择要与通信、设备顺序以及权重能否在到达前准备齐联立，不能只优化稳态吞吐。§V 是一 AP、四异构设备、Qwen3-14B 参数的数值模拟，256–8192 token 的 cold-start 对照中相对每长度最强基线平均改善 17.43%；单卡对照使用无限显存的虚拟条件，不能称实机部署基线。组合搜索随设备数指数增长，晚装完、无线干扰或稳态队列变化仍需真实测量，不能宣布无气泡、正式 SLO 或隐私。

### [ADMIRE-BayesOpt](https://arxiv.org/html/2508.11551v1)

Cross #36（全榜 #409），v1 §§5–6、Figs. 5(b)/7。将 LLM 参数量视作搜索所用的保真档，便宜的代理点和更接近目标的贵点更新同一代理，决定下一轮取哪个配比与模型规模。§6.1 的目标模型最终分在只用 0.5B 到用 7B 代理的对照从 59.19 到 59.35，说明代理便宜不意味着其排序完全一致。IFT 多保真搜索的预算用规模内平均训练墙钟，Pile/RegMix 因缺时延以规模代价代理，不能作一次目标模型的完整在线复跑；计算方要付全部候选试训、一次目标规模复核和最终训练，不能把作者搜索阶段倍率当每步训练加速或已找到全局最优。

### [ElasticMM v2](https://arxiv.org/html/2507.10069v2)

Replacement #547。对读 [v1](https://arxiv.org/html/2507.10069v1) 与 v2 §§2.3、4.1。v2 基线沿用 vLLM 0.6.6 架构但另补 Qwen2.5-VL 模型代码，不是 stock 0.6.6；v1 §2.3 Fig. 2 的生产流量图未保留在 v2。评测 token 归一与轻载 SLO 乘数未改，不由此宣布重新跑过或生产流量反例失效。旧家族日期不动，只为新版本可支持的证据范围做限定。

### [Central Path PPO v2](https://arxiv.org/html/2506.00700v2#S3.E12X)

Replacement #525。对读 [v1 §3](https://arxiv.org/html/2506.00700v1#S3.E14X) 与 v2 §§3–5，原目标式的编号变化不等更新规则变化；v2 收窄到最终策略的约束制度，并重申受测是单约束模拟。大多数更新步可行非每步守约，无新 LLM 训练、更大约束集或安全保证证据，因而只记版本声明改变，不重计早期家族。

### [Qwen-Image-Edit · 制品开放](https://huggingface.co/api/models/Qwen/Qwen-Image-Edit/discussions/1)

[固定公开制品目录](https://huggingface.co/api/models/Qwen/Qwen-Image-Edit/tree/3cdedf061e0d86b7c0d8051f64f8e3b1ac73d0a9)与当日 PR 事件固定了制品目录，和[作者固定 README](https://raw.githubusercontent.com/QwenLM/Qwen-Image/6c0567a70a60dfc8d44cba7c67b6b898175dd96b/README.md)按其角色分别记录：作者公告明示 08-18 正式开放；PR 首事件属组织成员，不是外部账户访问正控，也不证明全部制品何时对外可下载。制品目录可见处理器、编码器、VAE 和 Transformer 权重索引；未下载或运行。语义与外观条件、编辑对照已经由根稿 v1 [§4.3](https://arxiv.org/html/2508.02324v1#S4.SS3) 与 [§5.2](https://arxiv.org/html/2508.02324v1#S5.SS2)提出，不能拿目录证明指令跟随提升、像素保真、实际接口效果或成本。次日[英文官博](https://qwenlm.github.io/blog/qwen-image-edit/)是独立说明，并未倒填本窗；不重新列根稿，不因可下载而改 Books。

### [BeyondWeb v1](https://arxiv.org/html/2508.10975v1#S4)

New #47，与[作者同日博客](https://www.datologyai.com/blog/beyondweb)同家族。v1 §§3–4 以开放语料为来源做面向目标的重写，比较只总结、按主题自由生成及复用真实样本。大规模合成语料比较采用 60% RPJ 与 40% 合成，Cosmopedia 原规模不够时需重复；不能把重复与生成质量拆成同一因果。受测 8B 用 23.2B BeyondWeb 配方训练 tokens 到 RPJ 180B 的评价线，用 66.2B 到 Nemotron-Synth 180B 的评价线；比例是作者给定模型和结果的 token 比，不是墙钟、局部训练指标以外的质量或含语料生成后的总成本。§4 的 1B/20B 消融另固定 10B 来源；基础重复、直接总结、BeyondWeb 的受测平均是 45.5／46.7／50.4，不把小规模机制归因搬到全部长程结果。版本、筛源、教师前向、去重与独立 held-out 一起付费；已有训练数据的合成谱系和真实质量回归职责不变。

### [EMLIO v1](https://arxiv.org/html/2508.11035v1#S5)

New #71。§§3–5 用存储端预成批、异步发送与客户端预处理重叠随机小读，既评运行周期也拆 CPU／DRAM／GPU 能耗。VGG-19 的 ImageNet 10 GB 的集中存储组（DALI 为 NFSv4 基线），0.1ms RTT 时 DALI 142.6s 对 EMLIO 141.1s，每 epoch；人为注入 10ms 的相同模型组差距扩大。2 MB 合成大记录却可令单发送流在短 RTT 比 DALI 慢，增加串并行发送是不同设置。网络注入与 WAN 不是同一组、训练等待与直接 I/O 不等价，不能推放宽采样/顺序或换成 LLM 预训练一样节能；需另外核服务端 CPU、管线重试与完整训练预算。仅报告这个可对照的存储端边界。

### [EVCtrl v1](https://arxiv.org/html/2508.10963v1#S3)

New #40。§§3.2–3.3 将控制支路的空间刷新与时间跨步复用分账：用条件响应提供局部刷新候选，时间间隔内还保关键步完整计算，不是将整个去噪器跳步。§4 的视频消融 Table 3，完整组 39.2s／SSIM .81／LPIPS .15，只有时间支路 35.8s／.66／.27，少工作与更贴原输出不是同一个目标。Table 1 的 CogVideoX-ControlNet 属 480p、6s、48 帧，Flux 图像与 Wan 视频不是同一工作点；条件稀疏程度、额外 profile/缓存驻留与质量按任务核。分支限定读数不认证整图语义或无损，保完整条件支路作回退，不将局部缓存规则写成普适章节结论。

### [VSF v1](https://arxiv.org/html/2508.10931v1)

New #20。v1 §§3、4.5–4.6 在 value 路径加入负面提示约束，少步模型上不等另跑整个去噪网络。Table 2 的 SD3.5 Turbo 组，VSF/NAG 的负向遵循 0.545/0.220，但正向遵循 0.870/0.993，画质分 0.952/0.968；Fig. 6 也显示裁判对明显失真仍可给高分。Fig. 8 的扫点只看前 100 提示及一个种子，各方法尝试次数不等；不能用找到的前沿声称任意画质档均更佳。额外条件 token、负词附近的正向细节和更多实测种子是采用条件。跨产品外表不用于归因方法或推理速度。

### [NeMo v1](https://arxiv.org/html/2508.11348v1)

New #223。v1 §§3–4.2 用任务条件的模块损失学习哪些神经元需保留，训练后分别取不同标签任务的子集，不是请求时学一个 MoE router。Table 3 的 ViT/CIFAR10 下，原整模型、MwT、NeMo 准确率为 77.20/75.19/76.57，后两者 NRR 为 20.53/8.03%；ViT/SVHN 的 MwT→NeMo 反见 92.89→92.78，虽然 NRR 更低。采用可直接对应的表格行，不拼接正文和表口径不明的整体均值；训练损失、模型拆解与可执行算子驻留需要另算，神经元比例不能直接换算参数量或运行时加速。对照仅分类模块及有限数据，不宣告语义可读或迁移到通用生成。

### [Finite-Width NTK v1](https://arxiv.org/pdf/2508.11522v1)

New #322。v1 §§2–6 的对象是初始化时 MLP 核：NTK 用输出对参数的 Jacobian 构造，支持小学习率的一阶局部动力学描述。作者按宽度倒数展开混合统计，给出计算具体递推的方法而非只定一个幂次；适当参数化下无限宽冻结的核与有限宽波动不是同一对象。临界状态延伸的是特定统计随深度的稳定；§5.3 对 ReLU 等齐次激活只得到同输入 NTK 均值领先逆宽修正消失，不能读成全部核矩阵或训练收敛无有限宽效应。附录的 Monte Carlo 是对统计/递推的数值检查，不是大模型特征学习收益证明。只报告这条理论工具及边界，不改 Ch4/Ch5 的工程结论。

### [CoreEditor v1](https://arxiv.org/html/2508.11603v1)

New #360。v1 §§III–IV 在有一致投影的跨视角 latent patches 和语义补充之间设约束；挑一个参考视角的选择不是同一机制。Table III 的完整条件 Met3R 0.281，以纯语义对应替换几何为 0.351、只移去语义为 0.294；Table II 另看同方法自动／人工参考，0.283／0.281，不能把前表的差额归给人工选择。指标是特征比较，手工候选确认和编辑前后场景约束仍付费。§IV-E 的大形变失败说明原几何既可约束一致性，也可能限制编辑；不推导物理状态或实际可控性。

### [Reward-guided Multimodal Decoding v1](https://arxiv.org/html/2508.11616v1)

New #367。v1 §§3–4 在生成时为视觉描述的候选用两个分数分别衡量错报和漏报；并非基座模型在推理时更新权重。Table 1 的 LLaVA-1.5-7B，固定 MRGD 候选设置（k=30, T=1），错报权重 1→0 时 COCO 的实例幻觉率 4.53→24.20，召回 76.04→85.23，两个目标不能用单分替代。Table 4 A100 上同 vLLM 的 greedy 1.35±0.49s，而 MRGD@10 为 6.79±1.93s、@30 是 14.78±4.38s；这是作者所测解码时间，未验证批量请求的时延分布或通用 SLO。异框架 beam 的时间不与 vLLM 比成单因素。对象检测与词匹配是有偏代理，不能认证属性、关系或所有视觉事实；出版方 ICCV 收录在后，不拿其月份重写原榜日期。

## 5. 缺口与下一步

[机构实查与停止边界](../_sources/daily-20250819/SOURCES_HUME.md#机构日期切片与停止点)、[独立正文与机构读回](../_sources/daily-20250819/INDEPENDENT_READBACK_20261123.md)、[后段证据](../_sources/daily-20250819/INDEPENDENT_TAIL_EVIDENCE_20261123.md)及[最后五项和日期限制](../_sources/daily-20250819/INDEPENDENT_LAST_FIVE_20261123.md)均在盘。MoNaCo 点修已通过，Qwen 已证明本窗开放，20 条均有 Books 去留；本窗可执行项已核闭合。

**本窗终态保留项**：Google/DeepMind 学术日期档、Meta FAIR、DeepSeek Research、Z.ai Research、MiniMax 技术流未恢复；腾讯混元保持用户停查。已执行的具体入口和定点重开条件见同日机构回执；另有 [#66 Hell or High Water 与 #78 MV-ScanQA 的公开日期边界](../_sources/daily-20250819/COVERAGE_TAIL.md#七条具名后批的实际停点)，仅等可定日同核公开原件或确凿的本窗版本差额再重开。上述缺口不用于正面证据、不进入 Books、不支持无遗漏断言。

## 6. 复核

复核者：Popper（非作者，已核准入、点修、Qwen 制品、分源范围、20 项实际证据与 Books）。
结论：通过

[独立日级回执](../_sources/daily-20250819/INDEPENDENT_DAY_20261123.md)确认 20 条逐项证据和 Books 处置、来源有界范围及隔离项。结构与差异检查另行通过，不替代语义验收。
