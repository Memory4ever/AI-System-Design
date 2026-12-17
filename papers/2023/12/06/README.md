# Daily Research — 2023-12-06

**规范：** V3
**窗口：** 2023-12-05 ～ 2023-12-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:08:46+08:00

## 1. 结论

本窗保留 44 个家族及对应证据：35 项新材料（其中 8 项来自 Cross）、9 项重要修订。视觉读出与裁减须区分局部匹配、合并现有 token 与重新产生稀疏 token；成环偏好、正则对手和逐前缀归一也不是同一个保证。离线边际评价、评者均值与一致性、理论收缩率各有可核反侧。

TimeChat、GIVT、DeepCache、SARA-RT 与 Nash-LHF 五处窄整合已通过独立写后；日级独立复核通过。历史来源保留边界见 §2/5，不作无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 新闻 RSS 1,451 条；窗内 Research 和 Blog 两个实际回放均 HTTP 200 | 已检查 | RSS 和精选目录只说明所见，不代完整论文发布档 |
| SRC-ANTHROPIC | Claude 2.1 / prompting 分别 11-21 和 12-06；当前 Research 实取、同期 exact CDX 空 | 受阻 | 需本窗技术正文或同期可枚举目录 |
| SRC-GOOGLE-AI | DeepMind p8、Research 月档、窗内 Pubs 框架重放；其 JSON 回到窗前且只有年份。RoboCat/GPP 有同家族早文 | 已检查 | RoboCat 期刊原件被挑战，GPP 正式目录 12-15，不将当日索引当新正文；缺可按日枚举的历史书目 |
| SRC-META-AI | Blog p8 邻项日期 12-04/07；Research 窗前回放实际 200，另一 CDX 命中在右界之后 | 受阻 | 要同窗技术发布原件或同期可枚举 Research 档 |
| SRC-QWEN | 72B-Chat、Qwen-Audio-Chat 两 HF 主支夹窗；官方仓公开历史实取，Qwen 基础仓三条都在次日，Qwen-VL 四条仅同步旧成绩和文档说明 | 已检查 | 仓及制品切片不代同期 Blog 或公开工件全集 |
| SRC-DEEPSEEK | LLM/Coder 两默认支公开历史实取，当窗各一条，仅 README BibTeX 归属 | 已检查 | 无同期可枚举 Research 档；Git 不代带日制品 |
| SRC-MOONSHOT | 当前平台博客不含目标年月，旧 CDX 空；三个同期官方仓的公共历史实际 200、同窗空 | 受阻 | 空只限这三仓；需确日原始技术正文或同期可枚举史档 |
| SRC-TENCENT-HUNYUAN | 用户要求保持暂停，未访问 | 受阻 | 只经用户解除恢复 |
| SRC-ZAI | 当前 Research 非当期；ChatGLM3、CogVLM 主支公开历史实取。#531 路径守卫和依赖属维护；#526 本窗公开提案，采纳在次窗，已由 12-07 记录 | 已检查 | 官方旧 Research 未恢复，不把有界仓记录作全机构覆盖 |
| SRC-BYTEDANCE-SEED | 2023 接口无后页，US paper 重试声明 12、实得 11 个实体；PixelLM 本窗有具名旧项目公开 push，早于次窗 arXiv，不含次窗所采评价 | 受阻 | 接口与旧项目文件不代同期论文全集；需可枚举目录或定日原件，不把缺实体写零 |
| SRC-BAIDU-ERNIE | 千帆 12 月日志最早为 12-07；ERNIE 两分支公共历史实际 200、同窗空，旧技术博客 exact CDX 空 | 受阻 | 平台日志与 Git 均非 Research 全量档；需具名研究原件或同期目录 |
| SRC-XIAOMI-MIMO | [发行人中报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首代 MiMo 开源推理模型 2025-04 | 不适用 | 只限 MiMo 来源，不外推小米其他组 |
| SRC-MINIMAX | 中文新闻第 9 页已到末页，最早 2024-10-23，英文旧路精确 CDX 空 | 受阻 | 需 2023 具名技术资料或可枚举历史档 |
| SRC-ARXIV | [日榜实页](https://web.archive.org/web/20231205050347id_/https://arxiv.org/list/cs/new)三栏 583/79/408，与窗内晚榜一致；按合同主题筛 New/Cross，定点比对具名 Replace 和撤回，[末四对](../_sources/daily-20231206/CALIBRATION_REPLACE_IMPLEMENTATION_COST.md)已独核 | 已检查 | 限项目主题与具名版本，不是逐篇全文审阅、全球首公开或无遗漏证明 |
| 表外：[ACL Anthology](https://aclanthology.org/events/emnlp-2023/) | 已取两家族 HTML/PDF、Crossref；官方页只月、DOI 创建 12-10 | 受阻 | 仅有更早同期确版可见证据会改变 arXiv 归属，不用会期或登记补 |
| SRC-OPENREVIEW | RoboCat [TMLR 指定 PDF](https://openreview.net/pdf/2a72d6fcd3472bdf5725a3e011fe30f7ad1c46e0.pdf)只返回浏览验证；同核心 6 月原发布已取 | 受阻 | 只凭可公开定日、含独立增量的期刊原件重开；不以索引作技术证据 |

详细页码与线索见 [发现记录](../_sources/daily-20231206/DISCOVERY.md)和[作者补检](../_sources/daily-20231206/FOLLOWUP.md)；新增历史回放、公共仓证据和范围修正见[独立来源复核](../_sources/daily-20231206/SOURCE_TERMINAL_REVIEW.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepCache](https://arxiv.org/html/2312.00858v1) | 2023-12-05 | 用 U-Net 深浅分路把跨步近似重用与跳过整步分开；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Cache 小节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)，独立写后通过 |
| [The Cost of Compression](https://arxiv.org/pdf/2312.00960v1) | 2023-12-05 | 按受压模块和模型类型分测，不以单个整体指标代所有能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：当前对照不能得出事实保留与通用能力在同一模型上分离 |
| [SARA-RT](https://arxiv.org/html/2312.01990v1) | 2023-12-05 | 已调优 VLA 的 ViT 注意力可以经过下游 up-training 更换计算机制；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26 提前退出小节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#提前退出须区分视觉前缀动作专家和去噪步数)，独立写后通过 |
| [TimeChat](https://arxiv.org/html/2312.02051v1) | 2023-12-05 | 显式时间戳入帧 token，窗口预算替代全片固定 token 数；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态)，已独立写后核验 |
| [GIVT](https://arxiv.org/html/2312.02116v1) | 2023-12-05 | 离散词表不是 AR 或 masked 的必要条件；3 + 1 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#真实前缀训练为何仍会遇到自产历史)，已独立写后核验 |
| [Competition-Level Problems](https://arxiv.org/pdf/2312.02143v1) | 2023-12-05 | 同一 judge 下按题龄和难度分层可暴露通用均值掩盖的落差；2 + 1 + 3 = 6 | 标准完成 | 仅报告：支持受限协议诊断，不改写模型训练数据或通用污染判断 |
| [Grounding Everything v1](https://arxiv.org/html/2312.00878v1) | 2023-12-05 | 同投影的自相似组合改变 patch 空间读出，修正次数不单调；2 + 2 + 1 = 5 | 标准完成 | 仅报告：Ch23 已以实际任务检验空间读出，不推广特定分割分数 |
| [SCLIP v1](https://arxiv.org/html/2312.01597v1) | 2023-12-05 | 复用最后块 Q/K 投影改为同投影相关性，使密集读取与 CLS 用法可分别验；2 + 2 + 1 = 5 | 标准完成 | 仅报告：不与 GEM 跨表排名，不改变 Ch23 的通用定位判断 |
| [ToFu v1](https://arxiv.org/html/2312.01026v1) | 2023-12-05 | 前层剪、后层合与组内范数修正须联合比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定层切点和局部范数不是跨模型规则 |
| [Bootstrapping SparseFormers v1](https://arxiv.org/pdf/2312.01987v1) | 2023-12-05 | 改 token 入口与局部读出后再适配继承的视觉主干，非逐层删 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态输入和整套适配的吞吐不等迁移免费或生产 SLO |
| [Non-Cross Diffusion v1](https://arxiv.org/html/2312.00820v1) | 2023-12-05 | 自噪声条件与每步评估次数分账，少步单估计可反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部采样反例，不证有限步路径行为 |
| [SymNoise v1](https://arxiv.org/pdf/2312.01523v1) | 2023-12-05 | 成对扰动改变条件分布和可见样本，非均匀噪声只改尺度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：裁判和训练分母不等，Ch29 不变 |
| [URIAL v1](https://arxiv.org/html/2312.01552v1) | 2023-12-05 | 分开 teacher 前缀下的基座读出与基座真实展开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限风格与行为对照，不取代对齐训练和安全评估 |
| [DiffiT v1](https://arxiv.org/html/2312.02139v1) | 2023-12-05 | 去噪时间共享表示直接进 Q/K/V，和更大主干及分类指导分别评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限受控替换及训练预算，不推端到端时延 |
| [iPromptDiff v1](https://arxiv.org/html/2312.01408v1) | 2023-12-05 | 演示对进入文本嵌入、查询图走另一路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未见任务的条件和数据配置敏感，不抬为通用少样本控制 |
| [ELK v1](https://arxiv.org/html/2312.01037v1) | 2023-12-05 | 固定回答角色与难度切分，分别比较探针读出和模型输出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch5 已分读出、因果与外部真值 |
| [Myopic Methods v1](https://arxiv.org/html/2312.01429v1) | 2023-12-05 | 有界 Dyck 下的跨层必要平衡不决定唯一注意图；2 + 2 + 3 = 7 | 深入完成 | 仅报告：不推广到任意模型和长度 |
| [D-Bot v1 的分层评价](https://arxiv.org/html/2312.01454v1) | 2023-12-05 | 人类认可依据与模拟系统根因命中可给出相反排名；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch67，仅收新增防御诊断评价，不重收早稿主机制 |
| [Exchange-of-Thought v1](https://arxiv.org/html/2312.01823v1) | 2023-12-05 | 拓扑与一致性止停共同改变受测答题、调用负担和预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch80，ACL 同族不重计；一致性不替外部核验 |
| [ReCaption/FGHE v1](https://arxiv.org/html/2312.01701v1) | 2023-12-05 | 文本重写改变图像细节训练样本，用属性、关系、行为分别查错；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66，重写器不提供图像真值 |
| [DepEdit v1](https://arxiv.org/html/2312.01858v1) | 2023-12-05 | 直接事实、换模板和下游蕴涵必须分别验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch5，不将事实读出当逻辑传播 |
| [Fakepedia v1](https://arxiv.org/pdf/2312.02073v1) | 2023-12-05 | 一跳与两跳的上下文采用，以及内部分类代理分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76，不把上下文采用当外部事实正确或防护 |
| [StyleAligned v1](https://arxiv.org/html/2312.02133v1) | 2023-12-05 | 固定参考的单向注意力读取，避免全互读的内容混入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，受测风格与文本一致性有反侧 |
| [Marigold v1](https://arxiv.org/html/2312.02145v1) | 2023-12-05 | 由图像生成先验适配相对深度，区分多次采样和度量坐标；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch24，仿射对齐不授绝对物理尺度 |
| [Readout Guidance v1](https://arxiv.org/html/2312.02150v1) | 2023-12-05 | 从冻结去噪器学习读头，采样时仍对 latent 反向传播；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，局部控制例不作通用质量/速度结论 |
| [Planning as In-Painting v1](https://arxiv.org/html/2312.01097v1) | 2023-12-05 | 把含目标的整段预测与新环境观察后的短段重算分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch79，模拟观察轮次非同预算或真实可达 |
| [AIME v1 的新增对照](https://arxiv.org/html/2312.02019v1) | 2023-12-05 | 仅收相对四月工作坊的 Cheetah/V-D4RL 转移和观察扰动证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25，RRL 旧机制与 Walker 旧对照不重计 |
| [Nash-LHF v1](https://arxiv.org/html/2312.00886v1#S6) | 2023-12-05 | Cross #596，成环偏好、正则对手与逐前缀混合边界；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#reverse-kl-会把找到高奖励收缩成单一路径)，序列与逐前缀归一的差额，独立实际写后通过 |
| [无限维极小极大收敛 v1](https://arxiv.org/html/2312.00991v1#S5) | 2023-12-05 | Cross #602，凸凹与非凸凹的保证分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch4，不外推任意博弈 |
| [norm-PRR v1](https://arxiv.org/pdf/2312.01047v1#page=22) | 2023-12-05 | Cross #609，无放回样本梯度与非光滑项的 proximal normal map；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch4，非通用优化替换 |
| [边际密度比离线策略评价 v1](https://arxiv.org/html/2312.01457v1#S3) | 2023-12-05 | Cross #627，共同支持域下的回报边际权重及有限样本反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31/66，非长轨迹或线上保证 |
| [连续时间 batch schedule v1](https://arxiv.org/html/2312.01898v1#S4) | 2023-12-05 | Cross #652，固定样本/步数下区分控方差与改漂移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch4/28，不给 LLM 整数排程处方 |
| [SOCM v1](https://arxiv.org/pdf/2312.02027v1#page=10) | 2023-12-05 | Cross #659，控制预测与路径重参数降低方差分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch25/26，限模拟，不推实机 |
| [ToT v2 重要修订](https://arxiv.org/html/2305.10601v2#A2) | 2023-12-05 | 重要修订 Replace #797：附录新增任务对照和实际费用，不重复评分 | 深入完成 | 仅报告：Ch79 已分提案、评价、搜索费用 |

| [并行神经视频码流 v1](https://arxiv.org/html/2312.00921v1#S6) | 2023-12-05 | Cross #598，以入口压缩、双向打包和联合结束控制子流开销；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定传输 codec，不推生成或 GPU 吞吐 |
| [t³-VAE v1](https://arxiv.org/html/2312.01133v1#S3) | 2023-12-05 | Cross #612，重尾联合分布与 γ-power divergence 的组合；2 + 1 + 3 = 6 | 标准完成 | 仅报告：Ch24，有限生成与重构对照，不作通用长尾结论 |
| [FLD v3 重要修订](https://arxiv.org/html/2302.04440v3#S4.SS1) | 2023-12-05 | 重要修订 R749：固定样本重复与 PFGM++ 变换近拷贝对照，不重复评分 | 深入完成 | 仅报告：只报评价干预，不当记忆检测 |
| [Calibrated LMs v2 重要修订](https://arxiv.org/html/2311.14648v2#S5.SS1) | 2023-12-05 | 重要修订 R1018：由单类型定界扩到预先定义的多事实类型，不重复评分 | 深入完成 | 仅报告：限定 s-sparse regular world，不写成所有幻觉不可避免 |
| [Fractional Gradient Descent v2](https://arxiv.org/pdf/2311.18426v2) | 2023-12-05 | 重要修订 R1052：收紧时变参数及逐步收缩条件，不重复评分 | 深入完成 | 仅报告：限定理论条件，不推 LLM 提速 |
| [Dromedary v2](https://arxiv.org/pdf/2305.03047v2#page=18) | 2023-12-05 | 重要修订 R790：Vicuna 同集按题类和 0/2-shot 拆对照，不重复评分 | 深入完成 | 仅报告：不计为新基准或人工评价 |
| [ImagenHub v3](https://arxiv.org/pdf/2310.01596v3#page=31) | 2023-12-05 | 重要修订 R931：同一图像组比较评分均值及评者一致性对人数的敏感性，不重复评分 | 深入完成 | 仅报告：不从单组推出通用评者人数 |
| [TSLD v4](https://arxiv.org/html/2308.06744v4#S4.E6) | 2023-12-05 | 重要修订 R882：蒸馏权重公式明示位置归一与温度，不重复评分 | 深入完成 | 仅报告：Ch49，不将公式澄清当实测或新算法 |
| [Yuan 2.0 v2](https://arxiv.org/pdf/2311.15786v2#page=13) | 2023-12-05 | 重要修订 R1027：HumanEval 基线勘误改变 51B 对该行的比较，不重复评分 | 深入完成 | 仅报告：不授重测或新 attention 机制 |
| [DMD v2](https://arxiv.org/html/2311.18828v2#A2.SS2) | 2023-12-05 | 重要修订 R1059：ImageNet-64 离线教师配对数勘误，不重复评分 | 深入完成 | 仅报告：Ch24，教师离线费用不等学生推理费用 |

## 4. 证据与知识整合

### [DeepCache](https://arxiv.org/html/2312.00858v1)

§3.2–3.3 / Fig. 3：全量刷新保存指定 U-Net 分支的深层输出，间隔步仍计算当前浅层并与旧特征合流，采样器依次推进；不等删整步或不变的 KV。RTX 2080 上 T3 的 PartiPrompts/Stable Diffusion 对照（512 分辨率、50 PLMS 步、间距 5）为 2.15 倍吞吐、CLIP 29.51→29.46。T5 以 DDPM/CIFAR-10 做缓存诊断：保缓存 FID 9.74，在同超参下把缓存特征换成零矩阵为 192.98；置零不是少步 DDIM。T6 则比较用同样 10 次**全模型**求值的 DDIM 与 DeepCache，FID 13.36 对 10.38；后者另跑浅支路，不是同总步数、同墙钟或等计算量对照。两张表不拼接，精度、生产并发与队列 SLO 未由此认证。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 cache 轨迹节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)只落深层保留、浅层更新与少步退路，见[独立写后](../_sources/daily-20231206/BOOKS_POST_DEEPCACHE_SARA.md#deepcachech24)。

### [The Cost of Compression](https://arxiv.org/pdf/2312.00960v1)

§3.1–3.8 / §4.1：分 attention-only、FFN-only、两者和末层，比较全局 L1 非结构化剪枝（10%–90%）与动态 INT8 PTQ，联合方案先剪后量化。编码器指标为 LAMA cloze top-1；解码器与 encoder-decoder 使用 BoolQ、PIQA、Winogrande，不是同一 checkpoint 对两种评估协议的受控对比。仅在本文 encoder 的中等稀疏区看到剪 FFN 比剪 attention 的 LAMA 降幅更大；不同区域参数数量不等，不支持相同全局字节预算下的模块优先级或真实硬件提速。可保留「部署验收要测目标能力」而不能推广为固定 50% 阈值或所有生成式 LLM 的事实记忆衰退。无运行测试。

### [SARA-RT](https://arxiv.org/html/2312.01990v1)

§II-C / III / IV-B：将 softmax 换成可分解的特征核，在机器人下游数据继续训练 Q/K 等参数；实际 PaLI-X 分支替换的是 ViT 编码器，不是融合器。§III 对归一化、固定范数 Q/K 的存在性边界及其指数映射，不能认证实际 ReLU／单位向量变体与原 softmax 等价。§IV-B Table I：同为单帧、旧 action tokenizer、196 个视觉 token，TPU 的控制器一次 forward 53.2→45.7 ms；新增 3 帧历史和动作向量文本化后的精度改善不是该单变量。TPU 型号、精度、并发和端到端闭环 SLO 不从此数推断。`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#提前退出须区分视觉前缀动作专家和去噪步数)只落不改动作接口时更换并续训视觉子链，区别于删层或改 token 协议，见[独立写后](../_sources/daily-20231206/BOOKS_POST_DEEPCACHE_SARA.md#sara-rtch26)。

### [TimeChat](https://arxiv.org/html/2312.02051v1)

§3.1.2–3.1.3：帧时间戳进入 image Q-Former，后续每个窗口用固定数量 query 汇聚，使视觉 token 随帧数增长；固定的是压缩比例，不是 LLM 上下文总量。§4.5 Table 3 的 YouCook2 去滑窗同时将视觉 token 96→32、F1 19.5→16.5，不识别同 token 预算下的窗口效应。去时间条件一项原件不一致：正文与表注称 F1 少 2.3，表中完整模型为 19.5、去时间条件为 14.2；两者不支持这一差值，不裁定哪处有误，不将该效应大小用于证据或 Books。§4.6 Table 4 的 YouCook2 单任务再适配与其它模型不是等同 backbone/checkpoint；不授流式因果或零信息损失。`MULTIMODAL-REPRESENTATION` [Ch23 时间状态](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态)只核压缩前把时间与内容绑定、视觉 token 随帧数变化，见[独立写前](../_sources/daily-20231206/BOOKS_PRE_TIME_GIVT.md)及[独立写后](../_sources/daily-20231206/BOOKS_POST_TIME_GIVT.md)。

### [GIVT](https://arxiv.org/html/2312.02116v1)

§3.1–3.3 与 §4.1：去掉 VQ 层，连续 VAE latent 接线性投影；decoder 预测连续分布参数并优化目标 latent 的似然。默认对角高斯，混合／全协方差另试；causal 依赖前缀，masked 用显式遮盖和迭代揭示，两者都不用把 latent 当码本 ID。Table 1 的 ImageNet 256 class-conditional 对照中，无引导 causal FID 12.6431，加方差温度与 DB-CFG 为 4.2914；256 个缓存生成步是顺序步数，引导的条件/无条件两支前向及缓存费用另计，不把一步记为一次前向，也不与 16 轮 masked 的每轮全位置工作量等同。16 轮 masked 的 5.5739 并未胜过同表离散 MaskGIT 的 4.509。Fig.4 的 VAE 取舍及 Table 4 的任务反侧不支持将收益单归因于连续表示。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)只核输出密度和生成因子分解分责，见[独立写前](../_sources/daily-20231206/BOOKS_PRE_TIME_GIVT.md)及[独立写后](../_sources/daily-20231206/BOOKS_POST_TIME_GIVT.md)。

### [Competition-Level Problems](https://arxiv.org/pdf/2312.02143v1)

§2.2–2.4 / §3 Tables 1–4：用 Codeforces 在线 judge 实际接受率，排除交互/非标准 I/O 或不支持 C++ 的题，再按时间与难度三组分层，greedy 与多次 top-p 分开。以 GPT-4 zero-shot D1 为例，阈前后 greedy 为 81.42%→11.73%；多样本提高阈后可解率但未消除落差。DeepSeek-Coder 和 CodeLlama 的 D1 时间分层也有下降但幅度不同。发布时间和题目难度并不识别模型实际见过什么，题型、测试与时间段样本混合仍是混杂；这里只支持对评测作动态切片、报告预算和 judge，不支持泄漏已确证。仅使用 v1，不将同日看到的 v2 提交当成版本公开或用后版替现结论。

### [Grounding Everything v1](https://arxiv.org/html/2312.00878v1)

§3 将同投影的 patch 自相似用归一化与温度调节，再组合 q-q、k-k、v-v 空间匹配；可进一步迭代细化。T4 Context 的 0/1/2/3 轮是 31.5/32.6/31.9/31.1 mIoU，VOC 的工作点不同，不能由某一轮更好推出反复修正一直有效。额外相关矩阵、迭代和任务读出仍有费用；只报告所测密集分割，不认为模型的对象因果或通用定位能力已恢复。

### [SCLIP v1](https://arxiv.org/html/2312.01597v1)

§3.2/式(2–3)在最后视觉块复用已有的 q、k 投影分别做自相关，不是输入无关的单位矩阵或重新训练整个模型。T1 无 PAMR 的八任务均值为 CLIP 14.1、MaskCLIP 30.3、SCLIP 38.2 mIoU；T2 的调训投影在多个任务更好，后处理结果也另计。仍需付相关计算与空间读出成本；不把这组均值和 GEM 的不同设置拼成头对头比较，也不据此改写 Ch23 的一般训练判断。

### [ToFu v1](https://arxiv.org/html/2312.01026v1)

§3 以已有 ViT 的局部插值响应区分早层丢弃与后层合并；实验把前六层固定为剪枝，未验证按输入动态切换。MLERP 保组内最大范数，不保方向或输出逐 token 等价。T1 同 ViT-B、ImageNet、V100 FP32、每层裁减量 `r=20`，ToMe／ToFu AVG／ToFu MLERP 的 top-1 为 67.54／72.19／74.06，吞吐 736.91／748.75／745.40 img/s；未裁为 83.74，修正范数相对 AVG 有吞吐代价。只报告这个切点、匹配和质量成本。

### [Bootstrapping SparseFormers v1](https://arxiv.org/pdf/2312.01987v1)

§§3–4 用 ROI focusing 从入口构造固定数稀疏 token，继承 perception cortex 后冻结大部分权重、训练入口及部分块来对齐教师的输出；非将标准 ViT token 按层删去。T2 同 224 输入、A5000 半精度、batch 128，teacher-L 196 tokens 与 SF-L 49 tokens 为 top-1 85.8/84.5、388/1557 img/s；同适配组 80 tokens 为 85.2、1008 img/s。20 epoch bootstrap、增 token 续训与评价仍计，参数表口径不采用。静态吞吐是全路径改造的局部结果，不是纯 token 数归因。

### [Non-Cross Diffusion v1](https://arxiv.org/html/2312.00820v1)

§§3–4/Fig.2 在训练混用零条件与自身噪声估计；推理基础分支传上一时间步的估计，dagger 分支在同一步先零条件估计再前向。CIFAR-10 DDIM 5 步 T1 的基线／单估计／双前向 FID 是 31.37／50.25／27.83；10 步单估计也反退，不能把双前向的同“步数”当同 NFE。IFC 是中间预测对本次终图的 PSNR，不是语义真值或有限步轨迹不相交证明。仅报告，不从局部原证新写 Ch24。

### [SymNoise v1](https://arxiv.org/pdf/2312.01523v1)

§3/Alg.2 对同一个 Bernoulli 样本用正负扰动拼接后训练，对比 NEFTune 的均匀单份噪声，标称 scale 不意味着方差、样本数或前反向预算相同。T1 LLaMA2-7B AlpacaEval 相对 text-davinci-003 的 29.79/64.69/69.04 是 GPT-4 裁判、旧组来自前作；T3 另用 ChatGPT 裁判和长度口径，不拼统计或等预算验证。只保局部条件和噪声成本，不能认证曲率被单独控制。

### [URIAL v1](https://arxiv.org/html/2312.01552v1)

§§2–4 取对齐模型的 greedy 轨迹，再逐位置把真实前缀喂给基座；top-1 77.7%、top-3 92.2% 不等基座能单独展开同一轨迹。部署例固定系统提示加三个示例、约 1,011 tokens，无权重更新；T1 4-bit Llama2-70B+URIAL／Chat 均评为 4.74／4.67，但 safety 为 4.96／5.00。8 个示例不保证更好，风格结果不代数学、代码或安全。前缀复用不算实测服务性能，仅报告。

### [DiffiT v1](https://arxiv.org/html/2312.02139v1)

§3 让共享的时间表示进入 Q/K/V 投影，不是仅在 residual 末端调比例或追加独立时间 token。T5 在其余超参不变的 CIFAR-10 DDPM++ 下，VE 3.77→3.49、VP 3.01→2.76 FID；ImageNet 256 的 1.73 来自另一主干及分类指导工作点，不能单归该开关。保注意、去噪步与实际条件预算，不从 FID 推部署速度或语义。

### [iPromptDiff v1](https://arxiv.org/html/2312.01408v1)

§§3–4 把演示对写入文本嵌入，查询图另由 ControlNet 消费，视觉编码器及该控制路仍联合训练。T1 同 IP2P 的 Seg-to-Img FID 17.32 对旧 19.46，换 MultiGen20M 的训练支反到 24.03；T3 同 IP2P 未见 lineart 的空文本 RMSE .29 对旧 .35，给任务名却 .45 对 .42，代理图由 annotator 生成。保训练、演示和采样入账，不作单变量因果。此组见[条件与调优独立回执](../_sources/daily-20231206/CALIBRATION_CONDITIONING_AND_TUNING.md)及[采样条件确版回执](../_sources/daily-20231206/CALIBRATION_DIFFUSION.md)。

### [ELK v1](https://arxiv.org/html/2312.01037v1)

#98 §§3.3–3.4/5/7 与 T1：易题真值角色训练、较难的另一角色测试，difference-in-means 探针整体 AUROC 0.81、混合模板 0.74。难题真值角色的模型输出约 0.89，是不同对象，不证探针超过模型；CCS 随训练分母由 0.53 到 0.71，后层监督探针也可能转移失败。限定构造数据和源域选层，不当固有真值或现实监控阈值。Ch5 已覆盖，仅报告。

### [Myopic Methods v1](https://arxiv.org/html/2312.01429v1)

#267 定理 1–3 在特定归一化、第一层形式和有界 Dyck 下给最优（或受限近似）的跨层必要平衡，不推出唯一注意图。§4 的两层单头、隐藏和嵌入各 50 维、Dyck(2,4) 长度小于 28 的训练中，分布内闭括号预测至少 97%，不同种子仍有不同图。降低约束违反还要另付训练正则成本，不能作任意长度泛化或解释的唯一因果。Ch5 已覆盖，仅报告。

### [D-Bot v1 的分层评价](https://arxiv.org/html/2312.01454v1)

#277 的[八月同族](https://arxiv.org/pdf/2308.05481v1)已披露工具匹配、搜索回退及多角色报告。只收本窗 §8/T2 在六类模拟应用的分层防御评价：多原因时 GPT-4 D-Bot/人类 DBA 的结果分 0.655/0.487，但另需人工认可诊断依据的 HEval 为 0.669/0.806，排序反转；单原因 DBA 两项都高。5.38 分钟/约 40k 模型 tokens 是一个双原因例，非服务 SLO。只限授权只读诊断与建议，不触发自动处置，不改 Ch67。

### [Exchange-of-Thought v1](https://arxiv.org/html/2312.01823v1)

#446 与 [ACL 正文](https://aclanthology.org/2023.emnlp-main.936.pdf)共用拓扑、一致性止停和成本对照。ACL 月标签和 [Crossref](https://api.crossref.org/works/10.18653/v1/2023.emnlp-main.936) 12-10 晚 UTC 的登记/更新不证明榜前同版公开；只采本窗确证的 arXiv 事件。默认三个 GPT-3.5-0301 角色，T1 六数据集 Relay 平均 87.50 对 CoT-SC(5) 的 85.50，外引 GPT-4 CoT 90.51 不作配平比较；Fig.9 只反映 GSM8K 受测 API 工作点，无等 token/模型及尾延迟条件。早一致不等外部 verifier，不扩大权限；Ch80 已覆盖，仅报告。[四项非作者确版回执](../_sources/daily-20231206/CALIBRATION_PROBE_GRAMMAR_DIAGNOSIS.md)。

### [ReCaption/FGHE v1](https://arxiv.org/html/2312.01701v1)

#396 §§3–5/T1–2：对 500 对图文、每图五种改写抽取并重排名词、动作及属性，只读文本的重写器不验证像素。50 张 MSCOCO 图的 200 道二值题中，关系/属性/行为为 98/87/15；LLaVA 的 FGHE F1 72.22→75.68，召回却 100→89.74。独立看正负样本及类别分布，既不授真实长文错误率，也不只以 F1 认定所有方向改善。

### [DepEdit v1](https://arxiv.org/html/2312.01858v1)

#460 §§4–6/T2–5：先在合成事实集中建立依赖，再分同模板、异模板、近邻事实及蕴涵评估。GPT-XL 上 MEMIT 直接更新 `85.16/56.38`（同/异模板），T4 更新蕴涵仅 `0.68`，未变蕴涵保留 `94.15` 不能当新事实已传播。T5 梯度相似是离线相关；1,106 个合成组各含一个 if-then，不证明真实知识图的更新一致性。

### [Fakepedia v1](https://arxiv.org/pdf/2312.02073v1)

#531 §§4–7/T1/Fig.3：合成知识冲突的受控二选一里，Mistral-7B 在明确要求只用上下文时为一跳/两跳 92%/60%，不要求时 90%/49%。§7 的 92.8%（仅 logits 特征 76.3%）是 GPT2-XL 内部特征及干预产生的分类代理，4,000 条均衡数据、80/20 划分。上下文采用与外部真值分别验收，不外推开放域正确率、真实安全阈值或全局机制。

### [StyleAligned v1](https://arxiv.org/html/2312.02133v1)

#562 §§3–4/Fig.6：同批样本各读自己与固定参考的 K/V，目标不反写参考；全互读更易带入不相关内容。参考图条件另付反演；作者的 SDXL 单 A100 四图共 29 秒仅为受测点。T1 的 61.3% 是相对 DreamBooth-LoRA 的选图组偏好，同时含内容/风格；Fig.6 的风格代理改善伴随文本一致性损失。无通用净收益或因果保证。

### [Marigold v1](https://arxiv.org/html/2312.02145v1)

#572 §§3–4/T1：以约 74K 合成图/深度适配 SD v2 的 latent 去噪，多次预测对齐再融合，非冻结所有权重。测试相对深度用真值拟合缩放与平移，不能冒充米制测距。NYUv2 AbsRel 5.5% 对 HDN 6.9%，DIODE 却 30.8% 对 DPT 18.2%；另有复跑及跨协议基线，不拼全球排名。50 步乘十个初噪，和约 4090 上 2.5 天的训练分别结算，不签实时或物理尺度。

### [Readout Guidance v1](https://arxiv.org/html/2312.02150v1)

#576 §§3–5/Figs.6/8/9：冻结 U-Net，用不同层与扩散步的特征训练小读头；部署时读头误差仍经 U-Net 回传到当前 latent。100 步内只在任务选定区间施加指导，但仍有反向与参考准备付费。固定 seed 的强度或局部组合示例不是可泛化绝对质量；姿态依赖外部估计，强指导或某些空间约束可有伪影。六项皆仅报告，见[独立确版回执](../_sources/daily-20231206/CALIBRATION_GROUNDING_AND_VISUAL_GUIDANCE.md)。

### [Planning as In-Painting v1](https://arxiv.org/html/2312.01097v1)

#130 §3/§4.4/T4：条件扩散先补未来轨迹与目标，执行短段后用新增环境观测更新语义图和规划。CompILE P-MO2G 的单次计划 28.60%、两次 54.70%，足额观察更新约 99.9%（T4/T7 略不同）；新增环境观测和重跑扩散都付费。T3 ALFRED 未见场景 SR 26.1 对 FILM 20.4，已见场景不及最佳对照。不由仿真证明真实可达；早仓的支持文字不含这组对照、不用 Git 日志断定早公开。

### [AIME v1 的新增对照](https://arxiv.org/html/2312.02019v1)

#514 的[四月 RRL 工作坊](https://openreview.net/pdf?id=vjSwY0mftz)已有旧行动数据拟合世界模型、冻结该模型后用观察拟合策略及 Walker 对照。v1 仅取 Cheetah/V-D4RL 和观察不足的反侧：§4 先为每任务用 Dreamer 1M steps，使用 100 个演示；Cheetah 相对收益比 Walker 小。附录 T4 `walker-mix` 的 AIME/BCO(0) 为 3.81±2.07/2.12±0.86（100 轨迹、回报除十），只作新增观察扰动条件，不与主实验专家归一分拼接或重计 Walker。无新任务在线交互并非无离线拟合、跨机体或抗噪保证。NeurIPS 同族不另计，见[两项非作者确版回执](../_sources/daily-20231206/CALIBRATION_EMBODIED_REPLAN.md)。

### [Nash-LHF v1](https://arxiv.org/html/2312.00886v1#S6)

#596 §§3–6 在回复对上直接学习偏好，允许成环；无比较的分布区不受保证。固定参考几何混合约束下的平衡非原博弈平衡，Thm.1 仅表格策略与指定步长。§7.1 每前缀归一不是整序列全局归一，而且两份策略均需打分。TL;DR 92,820 个训练比较下，§8.1 T5X-XL 偏好/标量 reward 峰值测试 agreement 约 0.78/0.76；§8.6 T2 MD1 对 RLHF 为 PaLM 2 Large 代理 0.598（2,000/格，作者区间上界 ±0.023），不是人评或普遍优越。v1 §7.2 Eq.9 不作为实现依据，[12-08](../08/README.md)另收 v3 勘误。Ch31 已有成环及正则对手；新写只收 §6 Eq.3 与 §7.1 的采样/归一单位差额，[独立 PRE](../_sources/daily-20231206/BOOKS_PRE_NASH_LHF.md)和[实际 POST](../_sources/daily-20231206/BOOKS_POST_NASH_LHF.md)均通过，不外推表格策略收敛。

### [无限维极小极大收敛 v1](https://arxiv.org/html/2312.00991v1#S5)

#602 §§5.1–5.2 分开凸凹值收敛与非凸凹的驻点量。后者依赖凸约束上的可微、光滑/强凹和分角色步长；§6 的谱/Lipschitz 约束只是条件来源之一，无同算力端到端实验，不能认任意惩罚或真实网络必稳定。仅报告。

### [norm-PRR v1](https://arxiv.org/pdf/2312.01047v1#page=22)

#609 §5 末迭代分析需要 Kurdyka–Łojasiewicz 条件和受限步长；该条件不是分布 KL。§6.3 CIFAR-10 将交叉熵加 elastic net，对照 PSGD/e-PRR；ResNet-18 为 100 epoch、batch 128、5 次独立运行，目标值差异大于受测误差差异，不能由 epoch 推壁钟。仅报告。

### [边际密度比离线策略评价 v1](https://arxiv.org/html/2312.01457v1#S3)

#627 Prop.3.3 的方差差公式要求同支持域真实比率，目标/行为回报的边际密度比是动作倾向比对回报的条件期望。估计比率会引入偏差，不保证优于 DR 或识别无覆盖动作。§5.2 T1 分类转 bandit 为 1000 eval/500 fit，MNIST MR 的 MSE 0.0121 高于 SwitchDR 0.0087；只用于单步离线评价，不推 PPO 或长轨迹。

### [连续时间 batch schedule v1](https://arxiv.org/html/2312.01898v1#S4)

#652 §4.3 Fig.2 在相同样本限额下，两种一维线性回归各平均 1000 次；固定步数的样本调度控制扩散方差，而学习率还改漂移。少步时与常量 batch 可重合，§5 的非整数最优控制量取整后无原二阶误差保证，所需总体量也未必可得，只作理论和受限实验。

### [SOCM v1](https://arxiv.org/pdf/2312.02027v1#page=10)

#659 §4 的四个 toy SDE 都有真最优控制路径作 L² 对照，easy OU 约五倍是误差而非吞吐；hard OU 从冷启动目标权重方差高、结果波动（附录 E Fig.7），主图依赖 warm start。不能消去离散、估计和采样成本，更不推真实闭环。六项见[非作者确版及当窗证据](../_sources/daily-20231206/CALIBRATION_CROSS_BOUNDARIES.md)。

### [ToT v2 重要修订](https://arxiv.org/html/2305.10601v2#A2)

[原 v1](https://arxiv.org/html/2305.10601v1)已有搜索、评价和三任务；本窗 Replace #797 只取 v2 附录 B 的新增对照，不重复评分。T4 各抽 100 题，GPT-4 CoT→ToT：GSM8K 86→90，StrategyQA 82→83。T5 同名 Game of 24 的 GPT-4／GPT-3.5 为 74%／19%，后者的 proposal 示例改为 3-shot，不能单归模型能力。T7 近似生成 token 并非同总费用，作者账 ToT 0.74／CoT best-of-100 0.47 美元，不能拿一列签等预算。Ch79 已区分提案、评价与搜索费用；本差额仅报告。[五项独立回执](../_sources/daily-20231206/CALIBRATION_VISUAL_READ_WRITE.md)。

### [并行神经视频码流 v1](https://arxiv.org/html/2312.00921v1#S6)

§§I.A/III–VI：独立子流需可定位的入口和结束位。T II 的随机二值算术编码模拟中，独立结束/双向联合/反位序分别平均 4.56/2.77/1.78 位；T III/Fig.15 的平均每子流超过约 95/1,200 字节、对应低于约 1%/0.1% 的开销只限 F+R/RTC 拟合。索引、分流及解码吞吐仍需具体 codec 实测，不作模型内部 tokenizer 证据。

### [t³-VAE v1](https://arxiv.org/html/2312.01133v1#S3)

Eq.14–16 同改 prior、encoder、decoder，Eq.18 改训练目标，不是单换 prior。合成尾部、CIFAR100-LT 重构 T2(b) 与 CelebA 生成 T3 分验；后者 FID 50.6 对相近 β-VAE 51.8，不用于认前者类别召回或单项因果。作者所测耗时接近高斯 VAE，不推任意分布或模型无成本。

### [FLD v3 重要修订](https://arxiv.org/html/2302.04440v3#S4.SS1)

[v2](https://arxiv.org/html/2302.04440v2#S4.SS2)已测类覆盖，Fig.6 FLS/Recall 相关 −0.88；Fig.7 以验证数据代理生成。v3 §§4.1.1–4.1.3 Figs.5–7 固定总数 n，用 n/k 个原样本及每个 k−1 个近拷贝查多样性；另从同变换真实 PFGM++ 样本逐步换入训练近拷贝，比较等样本 train/test FLS gap。轻微变换能改 FID 排序，FLS 同样依赖特征与变换，未验证通用记忆、隐私或泛化判定。

### [Calibrated LMs v2 重要修订](https://arxiv.org/html/2311.14648v2#S5.SS1)

[v1 §5](https://arxiv.org/html/2311.14648v1#S5)有单类型结论；v2 §5.1 Corollary 4 对 k 个预先定义的类型分配 δ/k 再并界，逐类保 missing-fact 与 miscalibration，有限样本稀疏误差和共同置信随 k。对象为指定生成校准、稀疏规则分布而非分类置信分或实测。四条及 R801 的排除见[独立确版](../_sources/daily-20231206/CALIBRATION_CROSS_REPLACE_TAIL.md)。

### [Fractional Gradient Descent v2](https://arxiv.org/pdf/2311.18426v2)

与 [v1](https://arxiv.org/pdf/2311.18426v1) 对读 §§5–5.1，v2 Thm.14、Cor.17、Thm.18 对时变 λ_t 要求 ε>0，将带 t 的收缩率表述修为单步界，不把一个随步变化的量直接取 n 次幂。保证限强凸、平滑、二次可微、指定步长及相应参数条件；不声称胜普通 GD 或大模型训练提速。[具名确版与独核结论](../_sources/daily-20231206/FOLLOWUP_CROSS_REPLACE.md#四对余-replace-的作者确版)。

### [Dromedary v2](https://arxiv.org/pdf/2305.03047v2#page=18)

[v1 pp.10–13](https://arxiv.org/pdf/2305.03047v1#page=10)已有 TruthfulQA 和 GPT-4 judge 的 Vicuna 比较。v2 App.E Figs.7–8 才按题类拆胜/平/负，并分 0/2-shot；总体胜率遮掉题类差异，提示协议不同也不能混算。题类样本少且部分复用对话答案，不证明等预算训练收益、类别内显著性或人工一致性。

### [ImagenHub v3](https://arxiv.org/pdf/2310.01596v3#page=31)

[v2](https://arxiv.org/pdf/2310.01596v2#page=8)已有人评一致性。v3 App.A.6/Fig.20 用 10 名 Prolific 评者给同一组 15 个 Midjourney 样本评分，按人数取组时均分约 0.70，而三人／十人 Krippendorff α 约 0.70／0.64。固定图组和招募程序下两类统计不是同一验收；不能认定加人伤质量、三人通用最优或所有模型相同。两项及 R792 的排除见[独立父子版回执](../_sources/daily-20231206/CALIBRATION_REPLACE_EVALUATION.md)。

### [TSLD v4](https://arxiv.org/html/2308.06744v4#S4.E6)

[v3 Eq.6/Fig.3](https://arxiv.org/html/2308.06744v3#S4.E6)已有用真实下一 token 的教师交叉熵做位置权重；v4 Eq.6–7 明示每位置先沿词表求 CE，再除以温度沿 N 个 token 位置归一，最后加权教师对学生的 CE。两轴不能混同；确版未证明实训温度、padding、跨 batch 口径或该澄清带来的配平收益。

### [Yuan 2.0 v2](https://arxiv.org/pdf/2311.15786v2#page=13)

[v1 p13 T9](https://arxiv.org/pdf/2311.15786v1#page=13) 到 v2，HumanEval 同提示的 ChatGPT pass@1 66.8→66.5，Yuan 2/51/102B 及 102B+SC 的 54.9/66.5/67.1/77.4 未变。51B 从低 0.3 个点变为报告精度下持平；77.4 还付生成单测与筛候选的成本。无重跑或显著性证据，不重计局部过滤注意力。

### [DMD v2](https://arxiv.org/html/2311.18828v2#A2.SS2)

[v1 App.B.2](https://arxiv.org/html/2311.18828v1#A2.SS2) 到 v2，ImageNet-64×64 的教师噪声/图像对 200,000→25,000，确定性 Heun 的每轨迹 256 步不变；CIFAR-10 属 B.1。未见新增结果表，不推换过训练集、重训、总成本降八倍或学生单步收益的因果性。[四对确版独核](../_sources/daily-20231206/CALIBRATION_REPLACE_IMPLEMENTATION_COST.md)。

## 5. 缺口与下一步

- 本窗终态保留项：§2 机构旧档按各行的同期可枚举目录或具名可定日技术原件重开；RoboCat 只凭可定日且有独立差额的 TMLR 确版重开，Compression/EoT 只凭更早同核心可公开原件重开首公开归属。eess.IV 与 math.OC 无独立可用当窗历史页，已纳 Cross 有真实 CS 双榜；只在取得相应类的同期实榜或具名差额时重开。不因分类档缺失计零。混元仅经授权恢复。这些缺口不用于正面证据、Books 或无遗漏断言。
- **实质排除与版本边界：** #655 拓扑稳定性范围外；R801 的主表和人评已出现于 v2，R792 的 v1 T7 与 v2 T6 是同一 XSum 人评。R996 两版 T3 表注均固定每副本步数，加副本增总算力，非 IID 的 16→64 副本 PPL 14.91→14.96 已在 v1；另一个动态资源对照不与 T3 混读，均不重计。过程见[作者记录](../_sources/daily-20231206/FOLLOWUP_CROSS_REPLACE.md)及[末轮独立记录](../_sources/daily-20231206/CALIBRATION_REPLACE_IMPLEMENTATION_COST.md)。`2312.02143v2` 属下一来源窗 BJT 12-06 榜 Replace #627，§4 仍用 v1，不阻塞本窗。
- **Books：** TimeChat/GIVT 已写并通过[独立写前](../_sources/daily-20231206/BOOKS_PRE_TIME_GIVT.md)及[独立写后](../_sources/daily-20231206/BOOKS_POST_TIME_GIVT.md)，TimeChat 矛盾数值未采用。DeepCache、SARA-RT [实际写后通过](../_sources/daily-20231206/BOOKS_POST_DEEPCACHE_SARA.md)。Nash-LHF Ch31 实际正文与相邻段、末注均[独立写后通过](../_sources/daily-20231206/BOOKS_POST_NASH_LHF.md)。五个局部回执不代整日验收。
- **可复查的来源停止位置：** [机构及同家族恢复点](../_sources/daily-20231206/FOLLOWUP.md#旧正文身份与恢复办法)。GPP 已取得的会稿主要调整对照说明，早正文已有核心与 T1；官方索引不是本窗独立评价。Compression/EoT 的会方元字段只精确到月，Crossref 12-10 创建不能代公开。#944/#1009 明确撤回，不使用其作正面证据。

## 6. 复核

复核者：Popper（非日报作者）

结论：通过

- 复核 12-05 BJT 半开窗口及两份实际日榜，核对三栏 583/79/408 与主题停止位置；[来源回执](../_sources/daily-20231206/SOURCE_TERMINAL_REVIEW.md)记录机构回放、公开仓和归属更正。分层抽查 11 项非入选样本，另核有明确纠错、重要差量或撤回信号的具名版本；未逐条复核其余宽榜，不以受阻认零。外部保留项按 §5 定点重开。
- §3 与 §4 实数同为 44，arXiv 家族 ID 一一匹配：35 项新材料（8 Cross）、9 项重要修订，无重评分。复用[首批准入](../_sources/daily-20231206/CALIBRATION.md)与各批独立确版回执，补查 #67/#570 关键对照和撤回版本。R790/R931 只取新增评价、R792 重复排除；[末四对](../_sources/daily-20231206/CALIBRATION_REPLACE_IMPLEMENTATION_COST.md)仅收 R882/R1027/R1059 的澄清或勘误，R996 的副本预算说明两版均有，排除。
- 重读 TimeChat、GIVT、DeepCache、SARA-RT、Nash-LHF 的五处实际正文及相邻段；正文指纹均与 §5 的独立 POST 一致，Nash-LHF 同族末注不另计。五处照原边界，其余仅报告；本次复核未改 Books。
- 运行 `python3 scripts/validate_research.py --report papers/2023/12/06/README.md`，并检查本地链接、Markdown 空白及 `git diff --check`。结构校验不代语义复核。
