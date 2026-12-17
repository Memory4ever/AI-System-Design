# Daily Research — 2023-12-09

**规范：** V3
**窗口：** 2023-12-08 ～ 2023-12-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:38:00+08:00

## 1. 结论

周五来源窗的 37 个材料家族已逐一确版复核：25 项论文公告、1 项同一制品的相继补丁、11 项重要修订（不重复评分）。关键取舍是把 LoRA 的秩与缩放、扩散缓存的近邻与复用深度、后端融合与分配次序分开验证；这三项已整合 Books 并独立写后通过，其余 34 项仅报告。机构历史档、先行会议正文和有冲突的性能读数均按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,450 条转 BJT，本窗无项；历史 Research 实本重定向到右界后，只见旧卡 | 已检查 | RSS/精选卡非逐日全研究目录 |
| SRC-ANTHROPIC | 官文定点核 Claude prompting 12-06 / Discrim-Eval 12-07；旧 Research CDX 返回暂不可用页 | 受阻 | 需当期可枚举目录或带日期的 12-08 具名原件 |
| SRC-GOOGLE-AI | [Google Research 12 月档](https://research.google/blog/2023/12/)的本窗 DP-AdaFEST 博客与 11 月旧 arXiv 同方法；DeepMind p8 的 POMRL 同核心早有 TMLR 会稿 | 已检查 | 仅实读两处官方切片，旧 Pubs 实际逐日可见论文未尽 |
| SRC-META-AI | 05:31:40Z Research 实页与 Blog p8；#83 作者同窗 PDF 与 arXiv v1 同族，#349 已比现载作者 PDF | 受阻 | 精选非逐日档；恢复同窗可枚举 Research 原档或带附件历史原页，方可补全档或确定 EMMA 早稿时钟 |
| SRC-QWEN | GitHub Qwen/Qwen-Audio 窗内主支空；[HF Audio-Chat](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/commits/main)实返两条当窗补丁，按同一制品独立审阅；72B-Chat 无窗内提交 | 受阻 | 博客 RSS 404，缺同期可定日原始技术目录，不用具名仓证明博客零 |
| SRC-DEEPSEEK | LLM/Coder GitHub 主支精确时窗实返空，HF 67B-Chat/Coder 33B Instruct 主支各实返 7/27 条，亦无窗内提交 | 受阻 | 旧首页 CDX 未取得；需同期 Research 目录或有确切日的材料，不推全源零 |
| SRC-MOONSHOT | 现 Blog 实取 200；同时期点查 CDX 超时 | 受阻 | 需同期带日目录或具名技术原件 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 只经用户解除恢复 |
| SRC-ZAI | 当前 Research 不是当日档；ChatGLM3 精确主支实返空，旧归档超时 | 受阻 | 需同期论文目录或确时制品 |
| SRC-BYTEDANCE-SEED | 2023 US/CN paper/blog 四响应，US paper 11/12、CN paper 缺实体、blog 仅两端点零 | 受阻 | 等缺失条目和同版公开时间，不推全源零 |
| SRC-BAIDU-ERNIE | [千帆 2023-12 变更账](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)本窗只给已有模型评估 API 的 SDK 入口；ERNIE 主支实返空、技术 Blog 无当期目录 | 受阻 | 等 ERNIE 原研究条目/档案，不用平台日志作替代 |
| SRC-XIAOMI-MIMO | [发行人中报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)记第一代开源推理模型 2025-04 | 不适用 | 仅 MiMo 来源，不外推小米通用研究 |
| SRC-MINIMAX | 中文末页五项最早 2024-10-23；英文历史入口 CDX 超时 | 受阻 | 需同窗具名技术制品或可枚举目录 |
| SRC-ARXIV | [Fri 8 Dec 实榜](https://web.archive.org/web/20231208044849id_/https://arxiv.org/list/cs/new)两份，384/40/212；New 按主题筛题摘、Cross 全 40 标题、Replace 全 212 标题/comments；核 28 对高信号父子版和两项撤回 | 已检查 | 实榜不等于 636 篇全文或全站覆盖；所查题摘、版本和排除样本见底稿，日期歧义见 §5 |
| SRC-OPENREVIEW | POMRL 旧正文已证；CLadder 论文/API 403、CDX 超时；FoMo/HPO 会议 PDF 首页身份可辨，两组精确 API 403 | 受阻 | 恢复较早带日具名正文或实际公开事件；不按会期回填 |

原入口与题摘见[发现记录](../_sources/daily-20231209/DISCOVERY.md)；实际机构实取、同族时间、父子稿和第二批准入见[补检底稿](../_sources/daily-20231209/FOLLOWUP.md)。[独立确窗与排除](../_sources/daily-20231209/REVIEW_COVERAGE_AND_EXCLUSIONS.md)记录两份实榜复取及安全、撤回和范围样本。Mistral 具名交付指针仅作来源补记，不触发周源全面扫描。

## 3. 候选与判断

准入与代表排除见[发现记录](../_sources/daily-20231209/DISCOVERY.md)、[首批](../_sources/daily-20231209/CALIBRATION.md)和[第二轮独立准入](../_sources/daily-20231209/CALIBRATION_SECOND.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [rsLoRA v1](https://arxiv.org/html/2312.03732v1) | 2023-12-08 | 训练缩放和可用秩是两项决定，固定初始化下分开梯度量级与容量；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-LORA` [Ch30 秩与缩放](../../../../books/part-04-training-system/30-lora.md#学习率alpha-与初始化必须联合比较)，独立写后通过 |
| [Nirvana v1](https://arxiv.org/html/2312.04429v1) | 2023-12-08 | 按相似度选跨请求噪声态深度，驱逐最少算力价值不等驱逐最低命中；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 跨请求状态深度与逐出](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)，独立写后通过 |
| [LLMCompiler v1](https://arxiv.org/html/2312.04511v1) | 2023-12-08 | 计划可边产生边触发依赖已解的调用，不必让完整计划成为全局屏障；3 + 2 + 3 = 8 | 深入完成 | 仅报告：Ch81 已有记录级就绪与提交分责，独立复核通过 |
| [SmoothQuant+ v1](https://arxiv.org/html/2312.03788v1) | 2023-12-08 | 通道互逆平滑用于 W4A16，量化前等价不等于量化后误差为零；2 + 2 + 2 = 6 | 标准完成 | 仅报告：校准/评测重用、跨设备对照不支撑通用工作点 |
| [KOALA v1](https://arxiv.org/pdf/2312.04005v1) | 2023-12-08 | 固定学生内比较蒸馏目标，与换小 U-Net 的推理成本分开；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch24 已分监督粒度与计算，独立复核通过 |
| [Moirai v1](https://arxiv.org/html/2312.04025v1) | 2023-12-08 | 先用目标后端的可融合算子组合缩小异构放置搜索；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 组后放置](../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束)，独立写后通过 |
| [CLadder v1](https://arxiv.org/html/2312.04350v1) | 2023-12-08 | 本首次 arXiv 事件采用可查的因果分层评价，不重收旧提示制品；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成 oracle 不认证现实因果或数据首次公开 |
| [Attention Buckets v1](https://arxiv.org/html/2312.04455v1) | 2023-12-08 | 改 RoPE base 多路执行后融合下一 token，缓和单位置低谷；2 + 2 + 3 = 7 | 深入完成 | 仅报告：独立复核通过，同预算未证更优，不改 Ch13 部署取舍 |
| [Chain of Code v1](https://arxiv.org/html/2312.04474v1) | 2023-12-08 | 语义步骤的模型模拟与真实解释器执行不是一种证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线正常推理不授权真实执行 |
| [MoPE v1](https://arxiv.org/pdf/2312.03734v1) | 2023-12-08 | 冻结双 encoder，动态 prompt 与跨模态映射分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：参数效率无线上吞吐证明 |
| [DreamInpainter v1](https://arxiv.org/pdf/2312.03771v1) | 2023-12-08 | 选择身份 token 和抑制文字目标耦合有反向指标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测参考及修复任务 |
| [DiffusionAtlas v1](https://arxiv.org/pdf/2312.03772v1) | 2023-12-08 | 跨帧共享纹理前先检查 UV 映射在形状变化后是否仍有效；2 + 2 + 2 = 6 | 标准完成 | 仅报告：集成推理与题设人评，不认证一致性 |
| [AnimateZero v1](https://export.arxiv.org/pdf/2312.03793v1) | 2023-12-08 | 共享首帧的 appearance producer 与位置修正时间窗口分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：首帧身份不代整段一致 |
| [AVID v1](https://arxiv.org/pdf/2312.03816v1) | 2023-12-08 | 逐步融合重叠窗口和跨块中帧锚分责；2 + 2 + 3 = 7 | 深入完成 | 仅报告：短片表不能代长片，长片只有选定片段与额外代价 |
| [VRPTEST v1](https://arxiv.org/pdf/2312.04087v1) | 2023-12-08 | 将视觉指代形式当可控干预；2 + 2 + 2 = 6 | 标准完成 | 仅报告：题目不是独立原图，Web/API 条件不同 |
| [Proxima v1](https://arxiv.org/pdf/2312.04257v1) | 2023-12-08 | 近存图搜索须共同结算候选距离、停止、映射与召回；3 + 2 + 3 = 8 | 深入完成 | 仅报告：专用方案是仿真，不作实芯或 RAG 结论 |
| [Prompt Highlighter v1](https://arxiv.org/pdf/2312.04302v1) | 2023-12-08 | 从同请求两支上下文和 attention 干预分别表达高亮偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：成本与全局可靠性未证 |
| [Smooth Diffusion v1](https://arxiv.org/pdf/2312.04410v1) | 2023-12-08 | 单步变化正则与终图插值代理必须分验；2 + 2 + 3 = 7 | 深入完成 | 仅报告：权重变大可使 FID 反退，不泛化连续性 |
| [RAVE v1](https://arxiv.org/pdf/2312.04524v1) | 2023-12-08 | 每步跨网格换同行帧缓和固定组漂移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不计仓发布及绝对长片能力 |
| [GenTron v1](https://arxiv.org/pdf/2312.04557v1) | 2023-12-08 | 固定骨干拆文本注入方式，将时间适配与图像人评分开；2 + 2 + 3 = 7 | 深入完成 | 仅报告：不从规模倍率或文字平票授普适优越 |
| [FdeHBO v1](https://export.arxiv.org/pdf/2312.03807v1) | 2023-12-08 | 指定强凸内层的一阶近似与驻点样本界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有假设、不是训练实测或全局最优 |
| [DiaPer v1](https://arxiv.org/pdf/2312.04324v1) | 2023-12-08 | 更换 attractor 生成方式改变长音频时间与说话人质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：短音频反侧及特定 CPU/任务 |
| [Speech Enhancement Diffusion v1](https://arxiv.org/pdf/2312.04370v1) | 2023-12-08 | 拆条件与扩散参数、采样预算，保换 precondition 的反例；2 + 2 + 3 = 7 | 深入完成 | 仅报告：4/16 步不是整条产品的墙钟倍率 |
| [Pearl v1](https://arxiv.org/pdf/2312.03814v1) | 2023-12-08 | 状态摘要、历史 replay、可用动作与探索策略为可替换组件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测组件可替换不等生产安全或 SLO |
| [Qwen-Audio-Chat 确切制品修订](https://huggingface.co/Qwen/Qwen-Audio-Chat/commit/373d137e440655a9a5d7c593d7babf62f7c22c75.diff) | 2023-12-08 | 音频起始符、允许符号、配置和加载路径须匹配同修订；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态差分，不认证混搭后的运行、FlashAttention 或实际上下文 |
| [PECANN v1](https://arxiv.org/html/2312.03940v1#S3) | 2023-12-08 | N127，按密度谓词逐轮增图候选，保精确回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 已分候选、谓词与回退，不从聚类推服务收益 |
| [Low-rank Transformers v2](https://arxiv.org/html/2307.14023v2#S5) | 2023-12-08 | 重要修订 R523，区分表达能力与有限预算学习效率，不重复评分 | 深入完成 | 仅报告：Ch4/6，不外推泛化或最小深度 |
| [Auto-J v2](https://arxiv.org/html/2310.05470v2#S3.T1) | 2023-12-08 | 重要修订 R551，T1 大幅更正 Code 与总体 agreement，不重复评分 | 深入完成 | 仅报告：Ch66，保与 §6.4 冲突 |
| [SILC v2](https://arxiv.org/html/2310.13355v2#S4.SS5) | 2023-12-08 | 重要修订 R561，固定 OWLv2 配方的视觉表示替换及独立读出，不重复评分 | 深入完成 | 仅报告：Ch23，保伪框训练与读出成本 |

| [MAUVE v2](https://arxiv.org/html/2212.14578v2#S7.SS8) | 2023-12-08 | 重要修订 R466，拆样本数与分箱固定下的统计误差，不重复评分 | 深入完成 | 仅报告：不能把所测估计斜率当普遍样本数处方 |
| [AMPLIFY v3](https://arxiv.org/html/2305.11426v3#A3) | 2023-12-08 | 重要修订 R500，新增代理、样例及候选规模反侧，不重复评分 | 深入完成 | 仅报告：仅是后验提示，不认证解释忠实 |
| [Grounded VSR v2](https://arxiv.org/html/2308.09778v2) | 2023-12-08 | 重要修订 R528，同 LXMERT 和训练集比较冻结主干与端到端，不重复评分 | 深入完成 | 仅报告：不授普遍空间绑定 |
| [LVLM VQA v2](https://arxiv.org/html/2310.06641v2#A3) | 2023-12-08 | 重要修订 R552，句长归一的校准反退与选择改进分别核，不重复评分 | 深入完成 | 仅报告：不把选择效用当每个答案正确率 |
| [OPRO v2](https://arxiv.org/pdf/2309.03409v2) | 2023-12-08 | 重要修订 R534，新增一次搜索和独立验证对照，不重复评分 | 深入完成 | 仅报告：Ch74 已分反馈、候选预算与验证 |
| [CPU INT4 v2](https://arxiv.org/pdf/2311.00502v2) | 2023-12-08 | 重要修订 R570，准确率表注更正和驻留内存，不重复评分 | 深入完成 | 仅报告：Ch49 已分组粒度、scale 和运行字节 |
| [Control-A-Video v2](https://arxiv.org/pdf/2305.13840v2) | 2023-12-08 | 重要修订 R501，拆首帧控制、噪声与组合反侧，不重复评分 | 深入完成 | 仅报告：Ch24，只有局部消融，不授无限长视频 |
| [DIFT v2](https://arxiv.org/pdf/2306.03881v2) | 2023-12-08 | 重要修订 R508，训练测试重叠诊断与敏感性对照，不重复评分 | 深入完成 | 仅报告：Ch23/66，不把重叠当记忆或去重后表现 |

## 4. 证据与知识整合

### [rsLoRA v1](https://arxiv.org/html/2312.03732v1)

§3 定理 3.2 在零 B、A 独立均值零且方差不随 rank 等前提下，以 alpha/sqrt(r) 取代 alpha/r 控制推导中的前向和梯度量级；是对初始化取期望的大秩 SGD 结论，不证明任意有限秩、优化器、初始化或任务质量。§4/Fig.2–3 的 Llama 2、20K OpenOrca、AdamW 是另一个经验设定；只改初始化或在低 rank 提学习率不能重现高 rank 全部变化，附录 B.7 的聚合激活两组可都看似稳定。额外 rank 仍增加算力、状态和未融合 adapter 推理成本；同 r 改缩放不改变形状。Ch30 已整合并独立核过，不保证 rank 越大越好。

### [Nirvana v1](https://arxiv.org/html/2312.04429v1)

§5–6：先找近邻，再选不晚于目标的中间去噪态，按新 prompt 继续采样，不直接使用旧图。LCBFU 以频率乘预计可省步数作代理；T3 的 100 GB 条件其命中 0.82，低于 LRU 的 0.85，不只按命中选逐出。DiffusionDB 约 200 万图、150 万独特 prompt，不把查询数当独特文本。T2 的 Vanilla/Nirvana 平均 8.6/6.9 s，p95/各自中位数 1.02/1.21，不由比值推绝对 p95 变好。匹配、索引和状态存储另有代价；缺态或语义失配应回退。Ch24 已整合跨请求深度与逐出，并实际独立核过。

### [LLMCompiler v1](https://arxiv.org/html/2312.04511v1)

§3.1–3.4 / 图 2：planner 流式给出可解析任务和依赖；executor 只接依赖就绪的任务，因而可与余下规划重叠。重规划不证明崩溃恢复或提交权。T1 HotpotQA 的 GPT-4 Turbo/Llama-2 70B 相对改提示的 ReAct† 为 1.80×/1.40×，原 ReAct 无该组可比时延；GPT 终答正确率还从 ReAct† 的 62.47 降到 62.00。隔离 T1 ParallelQA 70B 的冲突：印为 15.47/26.20 s 却列 2.27×，不取任一格修补倍率。比较 streaming 只用附录 T A.1 的同原型开关：HotpotQA 4.00→3.95 s、ParallelQA 21.72→16.69 s。延迟、token 费和终答正确分账；Ch81 已覆盖就绪和提交边界，仅报告。

### [SmoothQuant+ v1](https://arxiv.org/html/2312.03788v1)

§2 式 5 把输入通道除以尺度、权重乘回，只有量化前精确算术下等价。再按典型 128 权重组做 W4，激活不量化；异常值仍能放大输出误差，alpha 需要校准。表 3–4：用 HumanEval 题描述校准并在同任务评测，34B FP16 为 51.22%、搜索步长 0.05 为 53.05%、0.01 为 48.17%，后者量化 loss 反而更低，不证明独立任务无损。单 A100-40GB PCIe 的 W4 与双 A100-40GB PCIe 的 FP16 出自 §3.3/Fig.7，合成到达与流量重放分开；表 5 仅是方法标记。不能隔离 kernel、通信或显存/并行变化，不能推同卡或生产 SLO。

### [KOALA v1](https://arxiv.org/pdf/2312.04005v1)

§4.2 和 T3(d)：固定 KOALA-1B 学生及 SDXL 教师，30K batches、每批 32，只比较特征蒸馏而无输出 KD。仅自注意力 HPSv2 26.74，加最高分辨率最后层特征为 26.98，所有层/多类型混合反而 26.39。T2 的 RTX4090 24GB、1024×1024、FP16、25 步下三种 U-Net 时延 3.133/1.604/1.257 s 是架构对照，不是 KD 加速或同质量整管线。T2 与附录 B.2 把两学生最深级 Transformer 层数写反，不能取为复现设置；T2 和 §4.1 均显示 700M 去中间块。正式训练的 100K × batch 128 与短消融分账。Ch24 已有监督粒度与实际计算分离，仅报告。

### [Moirai v1](https://arxiv.org/html/2312.04025v1)

§III 算法 1 以目标后端可融合算子组粗化图，再由 MILP 在设备内存、算子/传输代价、DAG 约束内评估放置。合组排除了组内跨设备切法；后端或容量变化时应重新核验，必要时退回细图。Ch49 只整合这条非数值机制和工程回退，实际独立写后已通过，没有引用任何性能读数。

**仅为历史追溯，以下不作正面性能证据。** [后续撤回复核](../_sources/daily-20231213/REVISION_REVIEW_MOIRAI.md)确认 v2 因待修订实验结果而撤，窗外恢复的 v3 与 v1 的实验材料相同，未证已修正或重跑。两版 Fig.10 分报相对原图的跨机和同机时延最大差 5.7%/3.8%，不相加、不与其它工作点捆绑。Table V 的 GPT-3 2.7B 11.48→8.51 min 是离线放置生成时间（i7-8700/RTX 2080 Ti），未标跨机，也不能套在线 warm-up 条款。只有确版勘误、版本化实验日志或同协议独立复算才重开性能使用；不引撤回 v2 作为正面材料。

### [CLadder v1](https://arxiv.org/html/2312.04350v1)

早期 [HF 提示制品](https://huggingface.co/datasets/causalNLP/cladder/tree/ac4f1fe43f83d51c27a7fc1461686a35f32f05a1)已有带真值提示，不以其 10,112 对 T1 的 10,560 推数量增量。本文用合成图/oracle 给不同 rung 真值并拆解释过程：T3 Step 1 图节点/边 F1 为 99.34/97.01，42.12 是 Step 2 Rung 3 查询类型 F1，不是答对率；Step 5 算术正确为 99，除 Step 2 外的细步用 100 个人标案例（附录 D.1），不能用另处 2K 替代。T2 的 GPT-4 加 CausalCoT 后总体 64.28→66.64，Rung 3 反而 63.11→58.23；不外推现实因果。正式会稿 12-15 引用日不支持较早首公开，只随更早带明确公开时钟的同核心正文重开。

### [Attention Buckets v1](https://arxiv.org/html/2312.04455v1)

§3–4 在人工 KV 检索中把证据置于不同 RoPE base 的注意力峰/谷；同一模型多路各出词表分布，按每路最大概率经 softmax 加权，融合的是下一 token。Llama-2-7B 和十份 DPR 上下文的 NQ/WebQA 为 48.5/51.7→50.3/53.1；附录 E T5 的 NQ 单 base 20,000 已达 50.28、最佳七路 50.31（默认 48.56），不能把全部收益归集成。每路计算/KV、设备和额外内存应分账；无等算力时延证据，不推窗口扩大。Ch13 已区分 RoPE base 与历史 Key 的身份，仅报告。

### [Chain of Code v1](https://arxiv.org/html/2312.04474v1)

§2、§3.1 正常算术/可执行语句由解释器计算，不支持的语义由 LMulator 估计下一状态；模拟状态不是外部观察、执行回执或事务状态。BBH T1 在 text-davinci-003 的单任务 few-shot 中 Direct/CoT/CoC 为 55/72/84，跨任务分别 50/55/61；T2 Interweave 的单任务/跨任务 84/61 对另一回退分支 80/60，不能把总差额全归逐行交替。只收正常离线评价，不推线上错误恢复、工具授权或物理执行。

### 第二轮：十五项确版证据

[作者证据](../_sources/daily-20231209/EVIDENCE_AUTHOR_SECOND.md)和[独立原件对照](../_sources/daily-20231209/EVIDENCE_REVIEW_SECOND_REMAINING.md)逐项列原文定位、分母、取舍和反侧。AVID 16 帧比较不覆盖长窗桥接；RAVE 换组和 AnimateZero 首帧读取不是同一缓存。PlayFusion 的 12-02 PMLR 早正文和已知 EMMA 机制不重计。

### [MoPE v1](https://arxiv.org/pdf/2312.03734v1)

§3 与 Table 2：冻结 Swin-B/BERT-base，动态路由作用于 prompt，static+dynamic 在 SNLI-VE 为 **66.92%**，dynamic+mapped 才是 **71.81%**，三者合用 73.85%。前两行不能互换来推映射的边际收益。线性头分别按数据集调；Table 3 的密集／稀疏为 73.85／73.00，叶端少量可训练参数不认证运行时延或任意跨模态泛化。

### [DreamInpainter v1](https://arxiv.org/pdf/2312.03771v1)

§4 Table 3，COCOEE 上参考 token 筛选使 R-FID 17.34→10.33、但 F-CLIP 75.02→74.62，另加解耦后为 10.68/76.17。局部选择数量和参考域也改变可用细节；对照不是两个模块逐指标无条件增益，也不证明遵循文字与保留身份是同一个目标。

### [DiffusionAtlas v1](https://arxiv.org/pdf/2312.03772v1)

§§3.2–3.3/Fig.7：编辑共享纹理后另优化 UV 映射应对形状错位。T1 的四个编辑视频上，本法 CLIP 30.22、直接优化该代理的 Text2LIVE 31.23；与 48 人的成对偏好分开。Fig.8 的大形变仍会因源 atlas 过拟合而失败，不能把纹理共享当帧一致保证。

### [AnimateZero v1](https://export.arxiv.org/pdf/2312.03793v1)

§§4.1–4.2/Fig.3/Eq.2 分开复用首帧去噪 latent 与空间 K/V，以及带位置修正的时间注意；运动 U-Net 编码端局部、解码端仍用全局，不能称全程局部或严格因果。T1 域相似 0.8081→0.8671、Warping Error 0.6719→0.6562；Fig.6 去位置修正后晚帧退化，Fig.7 复杂运动仍受先验限制。

### [AVID v1](https://arxiv.org/pdf/2312.03816v1)

§3.4/Eqs.5–6 将每步重叠区噪声合并与固定中帧 K/V 分开。§4.2 公平 16 帧对照不含长片路径；§4.3/Fig.9 的 32 帧样例中，中帧引导为 0 仍有身份漂移，为 1 可有伪影。附录 C 有额外片段求值与注意成本，不授无限稳定或免费扩窗。

### [VRPTEST v1](https://arxiv.org/pdf/2312.04087v1)

§2、T2 通过表面变化测相同任务语义下的稳定性。2,275 是图题对，174 原图与 2,088 个变体不是独立样本总数。T3 的 GPT-4V Web/API 可测试列不同，拒答、答案抽取是观测规则，不是人类体验或全面视觉鲁棒性。

### [Proxima v1](https://arxiv.org/pdf/2312.04257v1)

§III–V 先以 PQ 近似候选，再按需重排及停止，并以热节点副本换图读局部性。3D NAND 收益来自基于 96 层参数的模拟，其他 CPU/GPU 基线用实际设备；召回曲线、I/O 和误码影响须分别验，不能作生产 RAG 加速结论。

### [Prompt Highlighter v1](https://arxiv.org/pdf/2312.04302v1)

Eq.6 区分包含与减弱高亮信息的两支预测，另有注意调整。T3 的 MMBench dev 67.7／68.5／69.5／69.7 均为同表，不能拼 T7 的 dev/test 超参工作点。两路调用、推理状态与缓存计费，不是新增训练目标或可验证执行。

### [Smooth Diffusion v1](https://arxiv.org/pdf/2312.04410v1)

§3.3/Eqs.9–10 用随机输出方向的 VJP 范数对在线均值作正则，不是硬上界。附录 A.3 的 ISTD 是每提示先求 10 段相邻像素 L2 的标准差，再对 500 条提示取均值。T1 38.63→16.54；另 T3 的权重 1→10 时 ISTD 16.54→11.51，但 FID 12.11→17.44。不由局部代理改进证明语义线性。

### [RAVE v1](https://arxiv.org/pdf/2312.04524v1)

§3.2/Fig.4 每步把 latent 与条件一起重新分组，求值后还原帧序，不用首帧或中帧常驻 attention。T1 的 186 对是 31 个视频各 6 条指令，90 帧的 CLIP-F 为 92.49→95.99，8 帧的 WarpSSIM 反为 71.78→71.44。分组求值和预处理仍计成本。[同窗作者正文与 arXiv 实物](../_sources/daily-20231209/REVIEW_COVERAGE_AND_EXCLUSIONS.md)只计同一个家族，不推仓发布。

### [GenTron v1](https://arxiv.org/pdf/2312.04557v1)

§3.2/T2 只用同 XL/2、CLIP-L 的行，六项均值 34.32→47.84；加入 token cross-attention 仍保 adaLN 接时间与 pooled 文本，换 encoder、放大模型和视频时间层均不归给它。Fig.7 用 100 张图，人评视觉胜 51.1%、平 19.8%，文字胜 42.3%、平 42.9%，不混成人评总体胜率或把约 3,000 个答复当独立图数。

### [FdeHBO v1](https://export.arxiv.org/pdf/2312.03807v1)

§2–3/Theorem 1 在下层强凸、平滑及随机方差条件下用投影辅助的一阶差分估乘积。Corollary 1 样本与梯度调用阶为 $\widetilde O(\epsilon^{-1.5})$，是指定驻点和统计口径，不是任意网络全局最优或实测墙钟。

### [DiaPer v1](https://arxiv.org/pdf/2312.04324v1)

§III 更换 Perceiver attractors；T-VI 同时增加 latent、帧嵌入和 attractor 维度，CH1-2spk 的 4.3M→12.9M 反使 DER 7.96→8.16，不归因单一维度。Fig.6 固定 Xeon E5-2680 v4 / 下采样 10，最短录音可更慢，不混作通用语音编码器加速。

### [Speech Enhancement Diffusion v1](https://arxiv.org/pdf/2312.04370v1)

§§III–V 将条件、SDE、预调节、loss 与 sampler 拆开；特定 preconditioning 单改可使训练不稳。§V-D/Fig.6 比较同预调节和 SDE 的 4 步 EDM 与至少 16 步 PC，只限 VBDMD 和 MultiCorpus 的指定指标；VBDMD 的 ΔSNR 另有 SGMSE+M 反侧。步数不是 NFE 或全链延迟保证。

### [Pearl v1](https://arxiv.org/pdf/2312.03814v1)

§2.1 对动态动作、探索、历史摘要与 replay 分责；§4.3/Fig.8 在两种玩具环境改变可用动作后练 100,000 步，保不同算法的反侧。T4 是应用所需组件列表，不是生产指标或独立安全验证。[同窗作者 PDF](https://web.archive.org/web/20231208060428id_/https://pearlagent.github.io/pearl_submission.pdf)与 arXiv 原稿核为同一家族，不把封面提交日期或代码提交当公开时钟。

### [Qwen-Audio-Chat 确切制品修订](https://huggingface.co/Qwen/Qwen-Audio-Chat/commit/373d137e440655a9a5d7c593d7babf62f7c22c75.diff)

[作者主支时间](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/commits/main)为 12-08 02:51:34Z 及 02:52:30Z，同一制品的相继补丁。首版把 audio_start_id 从 155164 改为 155163、特殊符号接受路径改为文本符号加音频符号，配置字段 8192→2048、FlashAttention true→auto；[后补丁](https://huggingface.co/Qwen/Qwen-Audio-Chat/commit/a52fffad1964a463791eb6a10d354b6de31a069d.diff)删旧配置和旧 `.bin` 索引。前后树的 safetensors 文件列表仍在，不签字节相等、可用上下文或运行兼容性。只报告 tokenizer、配置和 loader 不应跨版混搭，不重计 Qwen-Audio 方法或权重发布。[本条及前四项独立回执](../_sources/daily-20231209/CALIBRATION_MODALITY_AND_ARTIFACT.md)。

### [MAUVE v2](https://arxiv.org/html/2212.14578v2#S7.SS8)

Fig.21 的 100 次 Monte Carlo 分开控制分箱支持与样本数，量的是给定分箱下的统计误差，不重做 v1 的 VQ 近似。图(b) 图像 k=1024，小样本分布相关界较近，大样本分布无关界斜率较贴；(a)/(d) 都不匹配，界乘 30 仅为斜率比较。抽样、嵌入和分箱成本仍在。

### [AMPLIFY v3](https://arxiv.org/html/2305.11426v3#A3)

T9 GSM8K answer-only／CoT／AMPLIFY(gpt2-small) 22.7%／43.5%／27.4%；T8 gpt2-medium 的 Coin Flip OOD 59.6% 低于 CoT 61.0%。不是新 GPT-4 对照；另付候选采样、筛选和 token。

### [Grounded VSR v2](https://arxiv.org/html/2308.09778v2)

T1 同 LXMERT 和 VSR train set，冻结主干只训二元头 vs 端到端的 ZS/random 为 54.0/60.0 vs 65.6/74.1。ZS 是测试拆分而不是零训练，也未配平算力。

### [LVLM VQA v2](https://arxiv.org/html/2310.06641v2#A3)

未温标 PaLI/PaLM/GPT-3 的 ECE 分别 0.081→0.121、0.107→0.175、0.177→0.272，全部变差；另 T6 Lens 集成选择的 logistic BEM 49.9%→50.6%。温标、检索及各模型求值各自计成本。四项见[独立确版](../_sources/daily-20231209/REVISION_REVIEW_CALIBRATION.md)。

### [OPRO v2](https://arxiv.org/pdf/2309.03409v2)

[v1](https://arxiv.org/pdf/2309.03409v1)已见迭代。v2 §5.3 p18–19 同 PaLM 2-L-IT 优化器与预训练 PaLM 2-L 评分器，一次采 50 条时最优仍为初始指令、train/test 64.4/60.8；迭代每轮 8 条，到第 5 轮找到 78.2/76.3，不是配平预算。§5.4/Fig.11 三等分、每 3 轮读验证、3 次重复；趋势相近仍有作者报告 5%–20% 的 train/test 差。

### [CPU INT4 v2](https://arxiv.org/pdf/2311.00502v2)

[v1](https://arxiv.org/pdf/2311.00502v1) p4 准确率 T2 表头已经 32/128；v2 表注纠正 4→32，T3 下一 token 延迟完全没改。v2 §4.1 T4 的 Llama-2-7B FP32 / INT4 g128 / g32 是 22057/3772/4928 MB，未详分配器、峰值、长度或负载；不能把 T3 的 32 入/32 出套给 T4，不比较 FP16。

### [Control-A-Video v2](https://arxiv.org/pdf/2305.13840v2)

[v1](https://arxiv.org/pdf/2305.13840v1)已见首帧、多段生成和 18 人评价。v2 §4.3 T1 同 depth-control baseline，FFC 单加 text alignment 0.238→0.262；FNI 单加 flow error 4.78→3.66，加 FFC 后为 4.09。Figs.8–9 是选定样例，附录 T3 不混入同组。

### [DIFT v2](https://arxiv.org/pdf/2306.03881v2)

[v1](https://arxiv.org/pdf/2306.03881v1)已有 HPatches；v2 App.D.1 报 PF-PASCAL 测试 506 中有 302 张也在训练，T6 只是同一 population 两个 PCK 阈值，不提供去重子集。D.2 Fig.10 的照明/视角是 HPatches；D.3 是 timestep/U-Net 层敏感性。ADM timestep v1 App.A 26、v2 App.C.2 41，不拼同设置。四条见[独立父子证据](../_sources/daily-20231209/REVISION_REVIEW_FIRST_FOUR.md)。

### [PECANN v1](https://arxiv.org/html/2312.03940v1#S3)

N127 §§3/5/6：半径内尚未找到更高密度点的查询另行批量扩图候选，少量剩余点才回退并行穷举；有限轮的图搜索不保证得到 exact NN。30 核 Cascade Lake、60 硬件线程的离线聚类，arXiv embeddings k=8 的索引/密度占 T4 的 60.9%/35.0%；T6 该组最高 ARI 同为 0.07，PECANN 11.65 s、k-means 2.41 s。不借串行对照倍率推在线过滤召回或 SLO。仅报告，见[独立确版](../_sources/daily-20231209/CALIBRATION_FOMO_PECANN_HPO.md)。

### [Low-rank Transformers v2](https://arxiv.org/html/2307.14023v2#S5)

R523 [v1](https://arxiv.org/html/2307.14023v1)已给有前置 FFN 量化等条件的低秩上下文映射/置换等变逼近。v2 §5 Eq.20/Fig.1 才给 CoNLL-2003 训练曲线：batch 32、1/3/6 层、单头维度 1、Q/V 共享向量且无 LayerNorm；一层在 400 epoch 内较慢，另训至 800 epoch 的训练准确率 0.9872。拟合与训练步效率分开，epoch 不是等墙钟，未测测试泛化。

### [Auto-J v2](https://arxiv.org/html/2310.05470v2#S3.T1)

R551 [v1 T1](https://arxiv.org/html/2310.05470v1#S3.T1)→v2 T1：Auto-J Code 59.2→47.5、总体 54.8→55.0；GPT-4 总体 61.9→62.3。§5.1 是 58×24=1392 个人工标注回复对、含平局的 agreement，不见重训或重配协议。v2 §6.4 消融仍写 54.8，与已改 T1 并存，不能据此改显著性或普遍可靠性。

### [SILC v2](https://arxiv.org/html/2310.13355v2#S4.SS5)

R561 [v1](https://arxiv.org/html/2310.13355v1#S3)已有全局图文对齐和 EMA 局部蒸馏；v2 §§4.5–4.6 T4–5 增实证：固定 OWLv2 配方、用 WebLI N-grams 伪框训练，SILC-S* vs SigLIP 的 COCO/LVIS all/LVIS rare AP 为 42.7/34.2/32.4 vs 40.9/32.8/30.4。未在 COCO/LVIS 微调不等没有框监督；另一个冻结主干并训练 LiT-Decoder 的对照不混入检测配置或成本。三项见[独立父子版回执](../_sources/daily-20231209/CALIBRATION_THREE_REVISION_DELTAS.md)。

## 5. 缺口与下一步

- **本窗终态。** 没有未处理的可执行批次。首批、第二轮、具名制品、N127 和 11 个重要修订的实际处置在 §§3–4。PlayFusion 有更早同核心正文，Holmes #631 的 4/8 节点计时已在 v1 Fig.3，皆不重计；两项撤回不采用。N59 的真类文本/闭集条件不能隔离视觉贡献，N209/R606 不添防御效果或协议；[同窗 Mixtral 磁链](../_sources/daily-20231209/REVIEW_COVERAGE_AND_EXCLUSIONS.md)仅留交付凭据，不倒填 12-11 的技术发布。
- **隔离读数。** LLMCompiler v1 T1 的 ParallelQA 70B 时间与倍率自相矛盾，KOALA v1 T2/B.2 学生深度冲突，Moirai 的后续撤回复核没有证实其数值已经纠正。它们均不作正面用途，也未进入 Books；只随该表的确版勘误、可对账测量日志或同协议独立复算定点重开。其余不依赖这些读数的受限证据见 §4。
- **FoMo/HPO 日期隔离：** [N101 FoMo、N356 HPO](../_sources/daily-20231209/CALIBRATION_FOMO_PECANN_HPO.md)确版可见评价差额，尚不能判是当窗独立贡献。前者 OpenReview 同核心首页已定位但原论坛/API 无可定时 T1，只随早窗带同协议表的公开正文或确版差额重开。后者 12-07 合作索引不能代时钟，历史 CDX 200 空、仓 API 403、会议页无早版正文时钟、OpenReview 受挑战，只随可定时、含 T3 的同期正文或版本差额重开；两项均不入 §3、不评分、不入 Books。
- **外部终态保留项：** §2 逐源列可接受的历史目录/具名原件和暂停条件，[机构与早稿实查](../_sources/daily-20231209/FOLLOWUP.md)保查询细节。CLadder 只在取得更早同核心正文或 OpenReview 可验证公开事件时重判；EMMA 现载作者 PDF 与 v1 文本一致，只在取得当期带附件原页或附件可验证公开时钟时重判首公开。缺档不支持正面证据、Books 或无遗漏断言。
- **Books 已落实：** [rsLoRA / Nirvana / Moirai 独立写前](../_sources/daily-20231209/BOOKS_PRE_RANK_REUSE_PLACEMENT.md)限定 Ch30 秩与缩放、Ch24 同一近邻的中间深度与逐出、Ch49 组后放置；[实际写后](../_sources/daily-20231209/BOOKS_POST_RANK_REUSE_PLACEMENT.md)三处均独立通过。Moirai 的 Ch49 不依赖撤回波及的性能读数，保留非数值机制，不重做书稿。

## 6. 复核

复核者：Pascal（本日报非作者；仅按独立原件回执作事实与终态订正，未增候选、未写 Books）

结论：通过

复核 12-08 北京时间自然日，核 14 个每日来源与实际触发的 OpenReview。两份 [arXiv 实榜与分层抽检](../_sources/daily-20231209/REVIEW_COVERAGE_AND_EXCLUSIONS.md)逐位同序；独立实核 10 个普通排除样本、两项撤回和具名防御/去重边界，不声称逐篇复读未入选项。保留机构缺档、早期同族日期和冲突读数在 §5，不据此主张全覆盖。

§§3–4 的 37 个确切版本逐一对应。消费 [首批九项](../_sources/daily-20231209/EVIDENCE_REVIEW_FIRST_NINE.md)、[第二轮十一项](../_sources/daily-20231209/EVIDENCE_REVIEW_SECOND_REMAINING.md)、[第二轮另四项与制品](../_sources/daily-20231209/CALIBRATION_MODALITY_AND_ARTIFACT.md)、[PECANN 与两个日期隔离](../_sources/daily-20231209/CALIBRATION_FOMO_PECANN_HPO.md)和三组独立父子版回执。已落盘修正 AnimateZero 的章节和混合注意范围、Smooth Diffusion 的代理分母、CPU INT4 的表注及 DIFT 的非去重口径，并保反向结果。34 项仅报告；三处实际 Books 写入有独立写前和写后，非本次另写。

验证：`python3 -B scripts/validate_research.py --report papers/2023/12/09/README.md` 通过；本地 Markdown 链接核对与本日报及其证据变更的 `git diff --check` 通过。
