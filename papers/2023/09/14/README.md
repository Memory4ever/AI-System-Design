# Daily Research — 2023-09-14

**规范：** V3
**窗口：** 2023-09-13 ～ 2023-09-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T16:54:06+08:00

## 1. 结论

恢复当窗 arXiv CS 原榜和 Anthropic Research 同期目录，独立验收 18 个材料家族（含 FSDP、ProbVLM 两项重要修订）。PagedAttention 的分页和 COW 在 6 月已公开，本窗论文增量是抢占恢复、块大小与负载对照；FSDP v2 更正推荐实验的参数归因。问题重读和引用反馈都出现指标反退，不能因一种策略或一项指标改善就默认增加预算。无 Books 写入；缺失的档案只作保留项。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)本窗命中 [Introducing OpenAI Dublin](https://openai.com/index/introducing-openai-dublin) 09-13 07:00Z，办公室与岗位，不新增模型或系统机制 | 已检查 | 限 RSS |
| SRC-ANTHROPIC | [当窗 Research 回放](https://web.archive.org/web/20230913123147id_/https://www.anthropic.com/research)与同日两份早些抓取：最晚一份解析出 23 篇有日期条目，最新 08-08，未见 09-13 | 已检查 | 最晚抓取为北京 20:31，仅限可见 Research 目录及已回放时段，不证明其后或未入目录无发布 |
| SRC-GOOGLE-AI | [Research 月档](https://research.google/blog/2023/09/)由 09-12 Maps IRL 到 09-14 内容蒸馏；[DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)由 09-11 到 09-19；两处均无 09-13 行。Google Publications 当前仅能按年定位；另查四个历史精确路径无同期快照 | 受阻 | 缺可定位本日发布的 Publications 日档或具名官方发布；不把 Blog 的阴性外推至出版目录 |
| SRC-META-AI | [FAIR 出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)无 09-13 行，页上最近为 09-12；另读最近的 [09-14 Research 回放](https://web.archive.org/web/20230914052534id_/https://ai.meta.com/research/)，未找到 09-13 日级索引 | 已检查 | 只覆盖可见目录切片，不以次日主页替代本日全量归档 |
| SRC-QWEN | 两分支末页的当窗提交仅 [文本 fb52dd3](https://github.com/QwenLM/Qwen/commit/fb52dd330837638afd65fb332c523d83c451966f.patch)与 [VL 9525f70](https://github.com/QwenLM/Qwen-VL/commit/9525f70b103b6d84cb04a59889e79a7f680724b4.patch) README 占位；HF 四模型可见 30/36/50/25 条，当窗无修订；[阿里云同日发布回顾](https://developer.aliyun.com/article/1326956)记录面向公众开放，未披露本窗新模型机制 | 已检查 | 限两代码分支、四个模型修订与具名开放事件 |
| SRC-DEEPSEEK | [官方入口](https://www.deepseek.com/)；2023-09-12～14 exact CDX 200 响应无快照条 | 受阻 | 待当窗作者原件或能显示旧目录的官方镜像，不从抓取空推断零发布 |
| SRC-MOONSHOT | [有效 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-12T16%3A00%3A00Z&until=2023-09-13T16%3A00%3A00Z)当窗 `currentOid=4501715…`，无条目或续页 | 受阻 | 缺同期实际站点部署记录，空项目 history 不代机构入口 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [ChatGLM2 有效 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-12T16%3A00%3A00Z&until=2023-09-13T16%3A00%3A00Z) `currentOid=cb8e8b4…`，空且无续页；当窗前后机构 Research exact CDX 无快照条 | 受阻 | 待当窗 Research 正文或带日期的作者发布说明；项目空不是机构空 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)前端 US type 1，当前 2023 切片 11 条、无续页，无北京 09-13 标日；两地区 type 2 为空 | 受阻 | 缺 2023 技术博客当窗原件，不能用空响应代替 |
| SRC-BAIDU-ERNIE | [有效 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-12T16%3A00%3A00Z&until=2023-09-13T16%3A00%3A00Z)当窗 `currentOid=c5d8c03…`，空且无续页 | 受阻 | 这是后来的 ERNIE 4.5 项目源，缺 2023 机构博客 |
| SRC-XIAOMI-MIMO | [MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo)系 2025 开始的产品线 | 不适用 | 不外推其他小米研究 |
| SRC-MINIMAX | [官方研究入口](https://www.minimax.io/blog)；当窗前后 exact CDX 无快照条 | 受阻 | 等同期官方中文技术页或可追溯的旧址，不沿用前日结果 |
| SRC-ARXIV | [同期 raw CS](https://web.archive.org/web/20230913073221id_/https://arxiv.org/list/cs/new)三段日期 Wed, 13 Sep 23；280 New、48 Cross、212 Replacement；stat.ML 月榜与当日登记交集查至 14 个 ID，并定点查独立榜与聚合榜备选路径 | 受阻 | CS 主题切片和代表排除已核；stat.ML 缺可复查的同期公告，尤其主榜单独列出的修订，不能用 v1 登记交集替代 |
| 表外：[Stability AI](https://stability.ai/research/stable-audio-efficient-timing-latent-diffusion) | 定点读 Stable Audio 技术说明及对应产品发布，两页日期字段一致，按同一事件归并 | 已检查 | 只覆该具名材料，不扫机构目录 |

详见[原榜、日期和筛选停点](../_sources/daily-20230914/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PagedAttention 论文](https://arxiv.org/abs/2309.06180v1) | 2023-09-13 | 已知分页机制的纸面实验增量：切分块大小、抢占重算/交换、服务流量与解码分支；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION`，[Ch47 分块与碎片](../../../../books/part-05-inference-system/47-pagedattention.md#block-数量与内部碎片)、[共享与 COW](../../../../books/part-05-inference-system/47-pagedattention.md#prefix-sharing-与-copy-on-write) |
| [InstaFlow](https://arxiv.org/abs/2309.06380v1) | 2023-09-13 | 让文本条件下的 noise-image coupling 先经 reflow 改善，再蒸馏单步生成；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 少步生成的轨迹与边界](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界) |
| [Uncovering mesa-optimization algorithms in Transformers](https://arxiv.org/abs/2309.05858v1) | 2023-09-13 | 在受控序列任务逆向得到 forward 内的目标及优化过程，再以显式 mesa-layer 检验假设；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控序列模型中的机制构造和逆向证据，未支撑通用 LLM 机制认定 |
| [ACT](https://arxiv.org/abs/2309.05915v1) | 2023-09-13 | 把 return 条件换成由样本内 DP 估计的 advantage，检验随机性和轨迹拼接；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线价值估计作为序列策略条件，有特定环境对照，不认证线上或任意数据外动作 |
| [Language Models as Black-Box Optimizers for Vision-Language Models](https://arxiv.org/abs/2309.05950v1) | 2023-09-13 | 以文本正负反馈和验证分数做黑盒 hill-climbing，不要求 CLIP logits、embedding 或梯度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PROMPT`，[Ch74 文字反馈与候选选择](../../../../books/part-07-agent/74-prompt.md#文字反馈与候选选择是不同收益来源) |
| [Dynamic Visual Prompt Tuning](https://arxiv.org/abs/2309.06123v1) | 2023-09-13 | 用输入条件化 Meta-Net 生成每图提示，而不是所有样本共享固定提示参数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：逐图提示的受测低样本分类成本，不能等同于新的共享多模态表示或新加速接口 |
| [Extended Reverse-time SDE](https://arxiv.org/abs/2309.06169v1) | 2023-09-13 | 通过统一 VP/VE、ODE/SDE 的扩展形式解释不同离散路径，并给出免训练的采样器；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 采样时钟与参数化](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先对齐预测参数化再对齐离散事件与采样时钟) |
| [Speciality vs Generality](https://arxiv.org/abs/2309.06256v1) | 2023-09-13 | 把微调收益和原分布外能力的损失成对结算，比较 LoRA、持续学习正则及权重插值；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29 回退与持续遗忘](../../../../books/part-04-training-system/29-sft.md#早期回退还要区分暂态欠优化与持续遗忘) |
| [PyTorch FSDP v2](https://arxiv.org/abs/2304.11277v2) | 2023-09-13 | 重要修订，不重复评分：更正推荐实验稀疏参数与 FSDP 部分的归属，明确 T5 实验中可运行的 11B | 深入完成 | 已有覆盖：`TRAIN-ZERO`，[Ch39 FSDP 与 ZeRO](../../../../books/part-04-training-system/39-zero.md#fsdp-与-zero-的关系)；分片状态、物化和实际实验人口不混写 |
| [ProbVLM v2](https://arxiv.org/abs/2307.00398v2) | 2023-09-13 | 重要修订，不重复评分：补齐跨模态损失的近似推导与数值代价，增加不同底座/训练域的检索对照 | 深入完成 | 仅报告：历史实现与受限迁移证据，不把 embedding 概率或局部稳定近似当正确率校准、可迁移性或生产阈值 |
| [BHASA](https://arxiv.org/abs/2309.06085v1) | 2023-09-13 | 把通用任务、最小语言诊断和本地文化诊断分开定标，而非只译同一套题；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 评估结论相对于分布](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)；语言、题型与人评协议分别给出人口边界 |
| [Re-Reading](https://arxiv.org/abs/2309.06275v1) | 2023-09-13 | 在同一请求内重放问题是额外输入预算，不等多采样；与 self-consistency 叠加仍有提示策略反转，不能默认开启；2 + 1 + 2 = 5 | 标准完成 | 仅报告：历史模型和数学题的正反对照，[Ch74 输入重读与成本](../../../../books/part-07-agent/74-prompt.md#条件的其他表示输入重读激活与参数侧近似)已有更强对照，不用本项追加内部机制或默认规则 |
| [Stable Audio 技术说明](https://stability.ai/research/stable-audio-efficient-timing-latent-diffusion) | 2023-09-13 | 在固定训练窗裁剪时保留起点和原片总时长，用作生成条件而非无条件裁切；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 相邻的音频长度控制实例；同期说明无等条件的时长控制消融和端到端成本对照，不据此新增稳定质量、性能或时长承诺 |
| [PhotoVerse](https://arxiv.org/abs/2309.05793v1) | 2023-09-13 | 将逐对象拟合移到一次共享训练，用参考图同时提供语义 token 与图像条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人像窄域的训练与推理解耦案例，不能用异协议定性对照改写 Ch24 的质量或费用边界 |
| [Strategic Behavior of Large Language Models](https://arxiv.org/abs/2309.05898v1) | 2023-09-13 | 交叉改变支付矩阵与叙事框架，显示同一形式任务的提示敏感性随受测模型反转；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 邻近的单步选择测量个案，不是多 Agent 协作规约或策略推理机制 |
| [Generative Data Augmentation for QA](https://arxiv.org/abs/2309.06358v1) | 2023-09-13 | 在自然偏移上分开测合成替代、追加和提高占比的结果，区分绝对质量和相对降幅；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch27 邻近的抽取式 QA 筛选案例，无等训练步数混合对照，不能设通用合成比例 |
| [Iterative Feedback Learning for QA](https://arxiv.org/abs/2309.06384v1) | 2023-09-13 | 在已有引用评价上把三维判断送入迭代改写，并给出引用与答案召回不同向的反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ASQA 开发集代理指标对照，未建立换用此 critic 或多轮改写可带来人评、净成本或普遍收益 |
| [Certified Robust Models v1](https://arxiv.org/html/2309.06166v1) | 2023-09-13 | 用相对 margin/证书界而非单独缩全局 Lipschitz 常数选择分类训练损失，实证有收益也有反退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定图像分类器和范数约束的防御认证对照，不变更 Ch66 的跨任务评价规则 |

## 4. 证据与知识整合

### [PagedAttention 论文](https://arxiv.org/abs/2309.06180v1)

[作者 6 月博客](https://vllm.ai/blog/2023-06-20-vllm)已公开非连续物理块、共享和 COW，不把 9 月论文记作机制首发。[论文 v1 §4.5、§6.2–6.4、§7.1–7.3](https://arxiv.org/html/2309.06180v1#S4.SS5)分开验证系统代价：释放被抢占请求的 GPU 块时可将 KV 换出至 CPU，或在恢复请求时重算；Fig.19 按块大小测换出/重算开销，Fig.12 测请求率与归一化延迟，Fig.13 测实批大小。§6.3 的普通采样约 1.3 倍、beam width 6 约 2.3 倍仅限 OPT-13B、Alpaca 对作者实现的 Orca (Oracle)：Fig.14 比分支，Fig.15 则按物理块计共享节省。§6.4/Fig.16 是 LLaMA-13B/WMT16 的跨输入共享前缀，不能引用成上述两比值。长短不同的 ShareGPT/Alpaca 及显存相对宽裕的 OPT-175B 不是同一增益。更大的块可改善 kernel 利用，却增加尾块浪费；页表与 COW 不证明任意跨请求复用或隔离。Ch47 已有尾块公式和共享时复制，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)另解释抢占重算/换出；本案保留历史对照，不写 Books。

### [InstaFlow](https://arxiv.org/abs/2309.06380v1)

[v1 §§3.2–5、Fig.5](https://arxiv.org/html/2309.06380v1#S3.SS2)两阶段先通过旧速度场求 noise/image 配对，再以文本条件 reflow 拉直轨迹，最后以配对数据蒸馏学生；从原 teacher 直接单步蒸馏是关键弱对照，但训练与配对的费用不能省略。COCO 2017 5k 摘要/正文给 23.3/23.4 FID，两处口径不一致，取约 23 而非精确小数；COCO 2014 30k 的 13.1 是另一评估，约 0.09 秒是作者 A100 机器，不代表完整服务延迟。1.7B 是扩网络的不同配置。Ch24 已要求少步结论同时绑定轨迹、训练和推理代价。

### [Uncovering mesa-optimization algorithms in Transformers](https://arxiv.org/abs/2309.05858v1)

[v1 方法与 reverse-engineerable tasks](https://arxiv.org/html/2309.05858v1)：在可控线性动力学/回归任务中识别 forward 所做的梯度式更新，再用已知目标的 mesa-layer 作结构干预。构造中 key/query 是回归输入，value 是监督量，显式层求解正则目标，不能由这一构造推出普通 Transformer 学到同一个目标。该实现递推状态省 inference memory，却不按时间并行训练；合成 few-shot 与初步语言模型对照只是可行性，并非对真实规模 LLM 的普遍机制证明。

### [ACT](https://arxiv.org/abs/2309.05915v1)

[v1 §§3–4/T1](https://arxiv.org/html/2309.05915v1#S3)：在离线样本内估计 Q/V，IAE 用 Q−V，GAE 用沿观测轨迹的多步 TD 估计、λ 平衡偏差方差。ACT 的 action 读的是目标 advantage，不能把未来随机 realized return 当当前动作质量。D4RL 确定性 MuJoCo 的 9 个切片里，作者在其中 8 个优于所列非 Markov 策略；部分基线来自原报告而不是同一次运行。随机与延迟奖励是另设的任务条件，不能从这些测试推出对支持域外动作或实机完整部署有效。

### [Language Models as Black-Box Optimizers for Vision-Language Models](https://arxiv.org/abs/2309.05950v1)

[v1 §§3–5、Fig.3、T1/T3、附录 A.2](https://arxiv.org/html/2309.05950v1#S3)：黑盒优化器仅看候选 prompt 的验证准确率及正负语言反馈，反馈生成、候选筛选和重新开始分开核。1-shot ImageNet 的 Fig.3 固定每个外层 restart 500 次 ChatGPT API calls，在内部 resets 数和每个 reset 的迭代数之间分配；默认 50×10，A.2 的完整设置每数据集另有 20 个 restart、套件还分三折。500 不是单数据集或全套任务预算；跨架构迁移表是另一个 RN50 16-shot 协议。作者明确不占优于领先 white-box CMA，不能把少样本条件下比较 CoOp 的平均增益归为训练替代。Ch74 已分开文字反馈与选择/搜索的增量，本文只给黑盒视觉工作负载。

### [Dynamic Visual Prompt Tuning](https://arxiv.org/abs/2309.06123v1)

[v1 §§3–4、T1–3](https://arxiv.org/html/2309.06123v1#S3)：以 ImageNet-21k 预训练 ViT-B/16 为底座，DVPT 冻结主干，把实例特征送 Meta-Net 为当前图生成 prompts，而非静态 VPT token。VTAB-1K 按 800/200 选超参，最终用全 1,000 训练，测试报告三次均值。逐格复算 T1 的 19 个任务、不含三组均值：分别严格胜 VPT 与 Full 各 18/19，前者输 Flowers102，后者输 SVHN；摘要和 §4.2 却报 Full 17/19，v1 未解释差异，不替作者调和。层数与 instance clue 维度消融只在少数任务；少训练参数不证明同预算更优或前向更省，暂只保留逐图条件化的窄域案例。

### [Extended Reverse-time SDE](https://arxiv.org/abs/2309.06169v1)

[v1 §§3–5](https://arxiv.org/html/2309.06169v1#S3)以同一扩展形式表示反向 SDE/ODE，按 VP/VE 参数化改写 semi-linear 解；确切解依赖其系数/表述条件，高阶近似不消除随机积分误差。§5 用同预训练模型与 NFE 比较不同函数与阶数；不同数据分辨率和 checkpoint 下 FID 不混排，NFE 不等整机 wall-clock。Ch24 已把参数化、离散时钟和求解方式放在同一验收链，本案不新增长期命题。

### [Speciality vs Generality](https://arxiv.org/abs/2309.06256v1)

[v1 §3、Figs.4–6 及缓解对照](https://arxiv.org/html/2309.06256v1#S3)：CLIP 以 ImageNet/DomainNet 专长对相应 OOD 变体；Galactica 以医疗 QA 对普通常识与指令 log-likelihood。后者是代理，不是直接任务完成率，也不能与图像准确率加总。Wise-FT 沿同底座的前后权重插值是一条 Pareto 选择；KD 有切片能保更多专长，LoRA 对任务能学会时才有相应抗忘边界。Ch29 已要求区分专长改善、持续遗忘及不同任务尺度，不把某个插值系数写成通用规则。

### [PyTorch FSDP v2](https://arxiv.org/abs/2304.11277v2)

[v1 §§3–4](https://arxiv.org/html/2304.11277v1)已描述 FlatParameter 的分组、padding、物化和通信节流。[v2 §5.1](https://arxiv.org/html/2304.11277v2#S5.SS1)明确推荐模型中 768B 稀疏参数按传激活的路线划分，550M 稠密参数才用 FSDP，在 8–512 张 A100 80GB 上测；不能说 FSDP 直接分片 768B。§5.2/Fig.6(a) 报 FSDP 容纳 11B T5，开启 BF16 可提高 TFLOPS；更大于 2.28B 的试验模型在 DDP 下 OOM，不是同精度大模型速度对照。§4.4 的参数峰值模型按各组**本地全精度分片之和**计常驻，只用最大未分片组估临时物化项并将这一项换成低精度字节；不能用最大组估总常驻，也不含完整训练状态或多组重叠。修订不是新 runtime 发布。Ch39 已分开常驻分片、临时物化及预取成本，无书稿差异需写。

### [ProbVLM v2](https://arxiv.org/abs/2307.00398v2)

[v1](https://arxiv.org/html/2307.00398v1)已有冻结 encoder 外的概率适配器和双向 alignment。本窗只采 [v2 附录 A 的 Eq.16–18](https://arxiv.org/html/2307.00398v2#A1) 及附录 B 的对照，不以其他版本公式替代：跨模态损失用另一侧冻结 embedding 的点质量近似，Eq.18 在归一化残差为 1 附近做一阶展开，只去掉残差幂项的形状指数；不保证全域逼近、概率校准或部署稳定性。附录 B 表 3–4 的 CLIP ViT-B/16 在 CUB 文到图 R@1 的 15.0→42.3 是目标集微调与 zero-shot 对照，非 ProbVLM 自身等预算收益；也可降低别域结果。不重报适配器首发，不作生产校准依据。

### [BHASA](https://arxiv.org/abs/2309.06085v1)

[v1 PDF §§3–5](https://arxiv.org/pdf/2309.06085v1)：8 个 NLP 任务覆盖印尼语、越南语、泰语及泰米尔语；LINDSEA 与文化诊断只覆盖印尼语和泰米尔语，分别加入最小对、信息恢复、语用与文化表示/敏感性，不与通用任务分数合并。§3.5.2 的 NLG 小样本协议是每目标语招募三名母语标注者，每翻译方向抽 20 句、摘要抽 10 篇；但表 20/24、脚注 9/10 明记泰米尔语翻译双向及摘要均未完成全部标注、不报告人评分，缺值不是零分，也不取消自动指标或已见定性例。相对 SeaEval 的等义同题一致性，新增是本地现象的诊断设计，不是跨模型、跨地区的文化画像。

### [Re-Reading](https://arxiv.org/abs/2309.06275v1)

[v1 §§3.3、4.1–4.4，Tables 3/5/6](https://arxiv.org/html/2309.06275v1#S4.SS4)：在同一次请求内附重读提示和原问题的副本，可与普通作答、CoT、跨样本投票分别组合。Table 5 对 ChatGPT（gpt-3.5-turbo-0613）的同一类 self-consistency 对照：GSM 的 Vanilla+SC 85.52→85.22、CoT+SC 85.75→86.88；SVAMP 则分别 87.50→87.70、84.90→87.70。Table 3 显示重复次数不单调；Table 6 单列直接重复和带重读指令，未用等长度中性文本及配平位置分离输入长度和措辞，也未报告成本实测。采用条件仅是先在固定模型、题型、输出预算与采样设置下做配对，计入额外输入、prefill/KV 和投票成本；不把该对照写成内部双向注意力、普遍提分或延迟净收益。Ch74 已承载输入重读、等长控制和全部成本，保留本期反例，不加书稿。

### [Certified Robust Models v1](https://arxiv.org/html/2309.06166v1)

§3–4/Tables 1–2 的可采用防御判断：压低全局 Lipschitz 上界不是目标本身，认证同时受分类 margin 和所用界限制，过强平滑也会损失 clean accuracy。CIFAR-10 的 LipConv-20 在 Table 2 中 clean accuracy 76.3→77.4、表首个认证档 62.6→64.2；与 SLL XL 的对应对照却是 73.3→73.0、65.8→65.5，非各模型普遍改进。认证指标限指定范数、半径、模型和测试人口，不能外推语义、模型迁移或服务安全；部署仍须分别验 clean 与证书覆盖、训练资源和真实输入分布。不记录对抗构造、测试操作或复现。

### [Stable Audio 技术说明](https://stability.ai/research/stable-audio-efficient-timing-latent-diffusion)

同期说明的 Introduction、Technical details、Dataset 给出裁剪问题与两项独立条件：同一固定训练窗中的短样本可能只是长音轨的一段，不能靠音频片段本身区别开头和中段。训练时把裁剪起点与原片总时长离散为秒级嵌入，与冻结 CLAP 的文本特征拼到 U-Net 的 cross-attention 条件，VAE 负责有损波形压缩；推理为一个训练窗内的长度控制，不等跨窗长期结构或音频编辑。与早期 [Moûsai](https://arxiv.org/abs/2301.11757v1) 所示潜空间音乐生成相比，采用的是显式时间条件，不是把压缩或 U-Net 当首创。发布页给作者音频示例与 A100 演示、没有同窗同预算无时间条件消融；精度、批量与完整服务费用未披露。只记这条条件化设计，不采作者速度宣传，不用后来的正式论文补足当日证据。

### [PhotoVerse](https://arxiv.org/abs/2309.05793v1)

[v1 Method、Experiments、T1/Fig.4、附录 B–C](https://arxiv.org/html/2309.05793v1)：通用训练把参考图映射为可进文本支路的概念 token，同时经独立视觉 cross-attention 保留参考细节；线上不逐人拟合，不等共享训练免费，也不是单图免调参的首例（见早期 [Subject-Diffusion](https://arxiv.org/abs/2307.11410v1)）。Stable Diffusion 底座的适配器、LoRA 和视觉 attention 参与训练；326 张作者收集参考图、每图 5 个默认提示输出，T1 人脸特征余弦均值从无图像支路 0.556 到完整 0.696，从无身份损失 0.643 到 0.696；与语义编辑性不是同一个量。Fig.4 的其他方法结果取自既有工作，附录另有 15 人对 E4T、ProFusion 的成对小样本偏好，仍不是同预算重跑。保留双支路在所测人像条件下的取舍，不采速度倍数、普适编辑性或个体身份保证。

### [Strategic Behavior of Large Language Models](https://arxiv.org/abs/2309.05898v1)

[v1 §§2–3、T1/Figs.2–3](https://arxiv.org/html/2309.05898v1#S2)：4 种两人支付结构与 5 种叙事框架交叉，按模型每格 300 次初始化；模型收到的提示在跨模型比较中固定。对合作动作的 logit dominance 分析中，GPT-3.5 的框架组平均更重要，GPT-4 相反，LLaMa-2 对两者均有反应。保留的设计判断是评估要分别扰动任务结构和表述，不把叙事固定成无关背景。合作率是该二选一任务读出，回归重要性不证明模型拥有对应内部策略，也不是多轮博弈、真实委派或通用推理能力。

### [Generative Data Augmentation for QA](https://arxiv.org/abs/2309.06358v1)

[v1 PDF §§3–5/T1–2](https://arxiv.org/pdf/2309.06358v1#page=3)：用 SQuAD 问题驱动 GPT-3.5 生成上下文，T5 产问答对并做往返过滤；同一 RoBERTa-Base 抽取器训练 3 epochs，三 seed。与等量真实数据相比，纯合成在 4 个自然偏移集的绝对 F1/EM 都落后；追加同量合成后 NYT F1 86.4→88.9，Amazon 79.9→80.3，再增加到 200% 合成时 NYT 与 Reddit 退回一部分。混合组在固定 epochs 下行数更多，不能把增益归给合成内容而排除额外样本和更新数；也不将纯合成的较小相对降幅表述成更高绝对鲁棒性。应按目标偏移分别验合成替代与追加，并计生成、过滤、训练费；不以抽取式 QA 推出通用指令数据配比。

### [Iterative Feedback Learning for QA](https://arxiv.org/abs/2309.06384v1)

[v1 §§3–4/Alg.1/T6–8](https://arxiv.org/html/2309.06384v1#S3)：用伪标数据训练 critic，将流畅、正确、引用三类分数转为分项提示，再让 gpt-3.5-turbo 修答，而非重训该生成器。ASQA 开发集上，基线到 IFL_1 的 citation precision 63.51→67.26、EM recall 22.07→21.25、MAUVE 77.51→85.96；IFL_2 的 EM recall 23.09，但 MAUVE 回到 78.24。引用依据由 NLI 代理、EM 是短答案覆盖、MAUVE 是分布指标；输出也变短，不能当独立人评、稳定事实性或长度控制。与其给改写打一个总分，应保分指标的停止条件，并计 critic 和生成重试；未见独立的人评、等长度等预算改写或完整费用对照。

## 5. 缺口与下一步

- **本窗终态保留项：** `stat.ML` 缺同期 New/Cross/Replacement 公告或带版本的等价官方镜像；收到可定位本窗的榜单或具名修订公告，才重开相应主题/版本。Google Publications 缺同期日档、具体官方条目或作者发布；现有年筛选和已读 Blog/DeepMind 不代原目录。其他机构按 §2 和[续跑停止点](../_sources/daily-20230914/DISCOVERY.md#作者续跑与来源停止点)，只凭带日期的官方档案或作者原件重开。保留项不用于正面证据、不进入 Books、不支持无遗漏断言；不访问暂停源，不重扫 CS 三段，不跨日。

## 6. 复核

复核者：本会话协调者（Plato/Hegel 正文及新增项的非作者）；Euler（原稿实际落文、机构及 stat.ML 的独立校准）

结论：通过

- 来源独立复算 CS 三栏 280/48/212 与 [stat.ML 替代切片](../_sources/daily-20230914/DISCOVERY.md#statml-替代切片)交集 14；06 月 PagedAttention 旧事件、当窗 Qwen 开放而无新模型工件、Anthropic 23 条且截至北京 20:31 的有界范围均保留。按原榜与确版复核 ROSCOE 制品地址、ImageBind-LLM 基线名称更正以及 Zero-Resource 方法与评价未见实质差额；范围抽检的组成性校准和度量学习不代表项目的新通用方法。
- 实文更正已核：PagedAttention §6.3/Figs.14–16 的工作点、FSDP 768B/550M 的 owner 与分片常驻求和，ProbVLM v2 不重报旧点质量近似，黑盒提示的单 restart 预算、DVPT 表文冲突及 BHASA 泰米尔语量化人评缺项。补核原稿其余 mesa-layer 未实测的并行近似、ACT 受限状态与奖励、扩展 SDE 的同 NFE 分母以及专长/通用的任务反侧。
- 新增 Re-Reading 的同协议双向结果、Stable Audio 的裁剪/时长条件、PhotoVerse 的身份代理、Strategic Behavior 的 300 次/格、合成 QA 的纯替代反退、反馈 QA 的引用与答案覆盖分项均按各自确版核，均无必要 Books 改动。认证对照 v1 从 CS New #184 与 stat.ML 仅计一次，保持防御、限定范数与半径口径；V3 格式另验。
