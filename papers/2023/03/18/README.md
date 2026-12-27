# Daily Research — 2023-03-18

**规范：** V3
**窗口：** 2023-03-17 ～ 2023-03-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:20:52+08:00

## 1. 结论

原榜有 597 个事件、595 个唯一 ID；经有界筛选，本窗独立验收 19 个材料家族：16 个首次公开、两个重要修订、一个可复查的代码披露事件。SelfCheckGPT 的一致性只作排查信号；直接视觉观察与文本替身各保留何种信息，取决于实际评估协议。Ch23 增补一处两路共享子块的可识别条件，独立写后通过，另有两个已有覆盖判断。似然归一化变化只作为两类普通任务的诊断；未恢复的来源与仓发布时刻保留在 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,492 项，北京 03-17 唯一 [GPTs are GPTs](https://openai.com/index/gpts-are-gpts)；读作者摘要后排除劳动市场任务暴露评估 | 已检查 | 限现可读 RSS 和具名原文，不证明历史 Research 完整 |
| SRC-ANTHROPIC | [旧 Research 同窗 CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&from=20230316160000&to=20230317155959&output=json&filter=statuscode%3A200)空；同期 Availability 超时 | 受阻 | 需同期原题录或可验确版与日期的具名原发 |
| SRC-GOOGLE-AI | [当窗 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-16T16%3A00%3A00Z&published-max=2023-03-17T16%3A00%3A00Z&max-results=50)仅 Impact Lab 一项；Pubs 同窗 CDX 空，[03-15 窗外目录](https://web.archive.org/web/20230315054859id_/https://research.google/pubs/)的确名索引回放及现行原站均 404；旧 DeepMind Blog Availability 超时 | 受阻 | 已处理 Blog；尚缺同期 Pubs 载荷和 DeepMind 原目录 |
| SRC-META-AI | Newsroom 同窗空；[旧 FAIR 首屏](https://web.archive.org/web/20230316222522/https://research.facebook.com/publications/)当窗可读，分页同窗 CDX 空；AGRoL 已有 2 月具名同核心原文 | 受阻 | 首页不是同期全量，只有带日期的具名技术原文或同期分页才补 |
| SRC-QWEN | [具名通义千问发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)为 04-11 | 不适用 | 仅限该项目 |
| SRC-DEEPSEEK | [最近原域回放](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)为 2023-02-01，实际 200 但只有 JS 中间页 | 受阻 | 需要同期官网原题录或具名原发；后来仓组织日期不覆盖官网 |
| SRC-MOONSHOT | [具名发行披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2) Moonshot 2023 年 4 月成立 | 不适用 | 仅限该项目 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除暂停后重开 |
| SRC-ZAI | [Research 归档定位](https://archive.org/wayback/available?url=www.zhipuai.cn%2Fzh%2Fresearch&timestamp=20230317)最邻 2026；具名 ChatGLM 仓日段 API 403 | 受阻 | 需同期题录、发布说明或具名原始工件；不将限额算零 |
| SRC-BYTEDANCE-SEED | [2023 年结构查询](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四类均为当前回填 0、无下一页 | 已检查 | 仅可见接口，不证语言地区全量或历史无遗漏 |
| SRC-BAIDU-ERNIE | [精确日仓提交](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-16T16%3A00%3A00Z&until=2023-03-17T15%3A59%3A59Z&per_page=100)实返空；Blog 最邻档到 2025 | 受阻 | 具名仓响应不代 Blog；需带日原件或同期题录 |
| SRC-XIAOMI-MIMO | [具名公开发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首代路线在 2025 年 | 不适用 | 仅限该项目 |
| SRC-MINIMAX | 英中文 Blog 最邻可见回放皆在 2026 年 | 受阻 | 需同期原题录或可校时间和版本的具名原发 |
| SRC-ARXIV | [实际原榜](https://web.archive.org/web/20230318190753id_/https://arxiv.org/list/cs/new)三段全标 Fri, 17 Mar；按主题收窄题摘。DataCite 短页异常修复后 300/300/138 到底、738 唯一 | 已检查 | 不以宽榜/登记数称逐项审阅或全学科无遗漏 |

查询、版本比对、早稿和未恢复路由见[发现记录](../_sources/daily-20230318/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SelfCheckGPT v1](https://arxiv.org/html/2303.08896v1) | 2023-03-17 | 黑盒多样本不一致可作事实复核前的风险分流；2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期受限标注及评分 |
| [VVS v1](https://arxiv.org/html/2303.08906v1) | 2023-03-17 | 将帧抑制和索引粒度放在同一取舍中；2 + 1 + 2 = 5 | 标准完成 | 仅报告：近重复视频检索 |
| [BAT Kernel Tuners v1](https://arxiv.org/html/2303.08976v1) | 2023-03-17 | 跨设备能复用搜索重点，不必能复用最优参数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史计算内核迁移对照 |
| [UniVRD v1](https://arxiv.org/html/2303.08998v1) | 2023-03-17 | 关系统一与对象监督分开，并检验共享模型有反退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉关系任务切片 |
| [ART v1](https://arxiv.org/html/2303.09014v1) | 2023-03-17 | 冻结生成器复用任务库，在工具边界暂停和恢复；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-TOOL-CALLING` [工具资产复用](../../../../books/part-07-agent/78-tool-calling.md#工具资产的制备复用与文档更新) |
| [Language Models Plan from Pixels v1](https://arxiv.org/html/2303.09031v1) | 2023-03-17 | 直接把观察编入规划输入，不把 caption 当充分状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体仿真环境 |
| [Bayesian Patch-Token Prompt v1](https://arxiv.org/html/2303.09100v1) | 2023-03-17 | 分开处理类内提示变化与图块词位匹配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部迁移和训练设置 |
| [DiffGesture v1](https://arxiv.org/html/2303.09119v1) | 2023-03-17 | 骨架扩散将跨窗一致性与多样性分别调节；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语音驱动普通骨架合成 |
| [Multimodal Identifiability v1](https://arxiv.org/html/2303.09166v1) | 2023-03-17 | 给出异构生成机制下共享块可识别的正面充分条件；2 + 1 + 3 = 6 | 深入完成 | 整合 `MULTIMODAL-REPRESENTATION` [共享、子集共享与私有信息](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享子集共享与私有信息)，[写后通过](../_sources/daily-20230318/IDENTIFIABILITY_POST_INDEPENDENT.md) |
| [Capacity Dynamic Distillation v1](https://arxiv.org/html/2303.09230v1) | 2023-03-17 | 解耦训练早期容量和交付容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测检索蒸馏与剪枝 |
| [CASE and LaSCo v1](https://arxiv.org/html/2303.09429v1) | 2023-03-17 | 两模态输入的必要性用单路控制检验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定查询/候选集 |
| [Contrastive Prototypical Prompt v1](https://arxiv.org/html/2303.09447v1) | 2023-03-17 | 无样本回放仍需保留原型，提示改变新旧间干扰；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉类增量协议 |
| [DiffIR v1](https://arxiv.org/html/2303.09472v1) | 2023-03-17 | 只对不可由受损输入直接决定的紧凑恢复先验迭代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限恢复任务的设计例 |
| [P+ v1](https://arxiv.org/html/2303.09522v1) | 2023-03-17 | 层特定文字条件增加个体化入口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定生成器下的编辑实验 |
| [FateZero v1](https://arxiv.org/html/2303.09535v1) | 2023-03-17 | 反演状态保留中间 attention，而不是只保存 latent；2 + 2 + 2 = 6 | 标准完成 | 仅报告：短片编辑的条件分支 |
| [LDMVFI v1](https://arxiv.org/html/2303.09508v1) | 2023-03-17 | 感知插帧质量改善不等保真误差和推理代价同向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部画质及运行取舍 |
| [Likelihood–Utility Alignment v2](https://arxiv.org/html/2210.07228v2#A3.SS1) | 2023-03-17 | 重要修订：只取普通信息抽取和翻译的似然归一化敏感性；不重复评分 | 深入完成 | 仅报告：横轴口径变化，不重写概率与任务效用的分工 |
| [CLIPpy v2](https://arxiv.org/html/2210.09996v2) | 2023-03-17 | 重要修订：增加底向上分组覆盖及训练消融；不重复评分 | 深入完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [共享表示和读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享子集共享与私有信息)；保新增实证范围 |
| [PTQ4DM v3 的代码披露](https://arxiv.org/html/2211.15736v3) | 2023-03-17 | 当期代码指针使 DNTC 可逐项对读；2 + 2 + 1 = 5 | 深入完成 | 仅报告：可查工件，不重报论文或承诺当日可安装 |

## 4. 证据与知识整合

### [SelfCheckGPT v1](https://arxiv.org/html/2303.08896v1)

§§5–6 和 Tables 1–2：被审的是 `text-davinci-003` 温度 0 生成的传记，另采 20 个温度 1 样本；实际 v1 用 BERTScore、MQAG 与组合，不引后版 NLI 或 Prompt。原标注为 65 篇/526 句；[§5.1](https://arxiv.org/html/2303.08896v1#S5.SS1)按准确、轻度不准确、严重不准确逐句赋 0、0.5、1 分，过滤篇内句分均值大于 0.75 的篇章，另得 41 篇/322 句，不是只删除均值为 1 的篇章。BERTScore 的非事实句 AUC-PR 87.51、事实句 46.43；排序 Pearson/Spearman 属另一评价，不写成准确率或同一分母。模型可能一致地产生错误，样本生成、评分和独立人工核验均计费。

### [VVS v1](https://arxiv.org/html/2303.08906v1)

§§3–4 的易干扰帧先裁掉，再学习保留帧的软权重；最后索引是一个视频向量。Table 3 固定 3840 维，FIVR-5K 的 DSVR 从同维等权 0.692 到全部模块 0.744；Table 2 的紧凑视频向量与帧级方法不是同存储/读入预算。稀有决定性画面可能同时被抑制；frame 编码、筛选、建库与检索用时都应独立量测，保局部证据。

### [BAT Kernel Tuners v1](https://arxiv.org/html/2303.08976v1)

§VI-F–H 的可移植性与参数重要性不是同一结果。在具名问题上，RTX 3090 调到的配置搬到 RTX Titan 只有该目标最佳性能的 58.5%；其他迁移可能接近 99.9%，不合并成一个量。重要性排序不能免目标设备校准或选参；约束后空间、搜索试验预算和实际 GPU/形状都要绑定，不外推所有 AI 内核或服务 SLO。

### [UniVRD v1](https://arxiv.org/html/2303.08998v1)

§3 将单对象检测和对象对关系监督分开，用语言/视觉匹配统一标签。Table 4 比各数据集专门模型：ViT-B/32 在 V-COCO 受益而 HICO-DET 多项小退，Visual Genome 的 mR 与 mAP 也须分开。Appendix Table 8 的同 ViT 消融中，把两段训练并成一段使 full mAP 降 4.97；不能把所有收益归给词表合并，更不能跨尺度混算。多源监督、训练规模与推理算力各有成本。

### [ART v1](https://arxiv.org/html/2303.09014v1)

§§3–5 用冻结模型把普通算术和问答示范写成可中断程序；外部工具执行完才把返回值回填到续写上下文。BigBench 的普通算术/问答可核，表中的有工具和无工具语法、手工簇选及程序纠错不是同一条件；簇选择通常用目标任务约 50 个标注样本，小任务可降至 10。失败的工具选择、错误返回、调用延迟与人工修改都进入账本。Ch78 已有示范资产复用、执行许可及反馈回填边界，不写新的通用执行保证。

### [Language Models Plan from Pixels v1](https://arxiv.org/html/2303.09031v1)

§§3–4 将视觉状态直接映射成预训练语言模型的可读 prompt，caption 和 affordance 为不同的状态转换。Table 2 的 VizALF 受测 ID/OD 在 VP2 为 55.3/27.8，换 CLIPCap 为 50.5/15.9；Table 1 的 oracle affordance 另给状态权限，VirtualHome 同样只测模拟协议。视觉 encoder 与示范的成本未被省掉，不凭观察更丰富签物理控制、行动安全或全任务成功。

### [Bayesian Patch-Token Prompt v1](https://arxiv.org/html/2303.09100v1)

§§4–6：类条件 prompt 由随机 latent 经生成器产生；visual patch 与文本 token 的 OT 是额外语义正则。Table 1 在 11 数据集、16-shot 基类、3 seeds 上，去掉 OT 的平均 H 76.40、完整 77.14；新类得分和基类得分需分看。条件 prompt、随机采样、OT 解与搜索均计费，不能以单一平均证真实属性可解释或通用跨域。

### [DiffGesture v1](https://arxiv.org/html/2303.09119v1)

§§3–4 在普通语音条件下对分窗骨架序列去噪，用稳定器处理窗衔接，用条件 guidance 约束语音和动作、多样性。Table 3 的 TED Gesture 完整版相对去稳定器在 FGD、BC 和多样性上各有局部差，TED Expressive 的完整 BC 低于去稳定器（0.718 对 0.721），故不称每项都改善。Table 2 的人评分与自动指标不同；只读文字与表，不取媒体样例，也未生成音频。

### [Multimodal Identifiability v1](https://arxiv.org/html/2303.09166v1)

§3 的成对生成允许两模态有不同的平滑可逆生成映射及相依潜因子；关键仍是成对内容不变、各可变风格坐标有局部正概率变化、联合密度满足支持条件。§4 Definition 1 与 Theorem 1 对对称对齐加最大熵目标的平滑最优解，只识别指定维度的共享子块至可逆重参数化；有限负例的普通 InfoNCE 不自动得到保证。§5 Table 1 的模拟与受控合成图文有高内容 R²，关联风格仍可预测，并不是删除私有信息或逐坐标识别。按[独立写前回执](../_sources/daily-20230318/IDENTIFIABILITY_PRE_INDEPENDENT.md)，已写入 [Ch23「共享、子集共享与私有信息」](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享子集共享与私有信息)开头的 XOR 反例之后、已知子集归属分支之前。两种结果的假设各自保留，[非作者写后复核通过](../_sources/daily-20230318/IDENTIFIABILITY_POST_INDEPENDENT.md)。

### [Capacity Dynamic Distillation v1](https://arxiv.org/html/2303.09230v1)

§§3–4 用可训练通道指示逐渐压缩原本较大的学生；gradient resetting 处理检索与压缩目标冲突。Table 1 的 VeRi776 在同 ResNet101 师生设定中，CDD 到 CDD+RGGR 将参数 18.59M 降到 14.30M、mAP 80.36 到 80.67；MSMT17 的两阶段对照另见 Table 5。省的是最终形状和代理 FLOPs，不等训练初期便宜或目标设备服务延迟。

### [CASE and LaSCo v1](https://arxiv.org/html/2303.09429v1)

§§3–5 把图文 query 提早交叉融合，同时增加改写查询的辅助任务；Table 3 的 CIRR Text-only 在某些子集指标甚至胜过双模态，Table 4 的 LaSCo 两种单模态均明显弱于完整 CASE。全库与子集召回不是一份分母，额外预训练规模、早融合和监督变化须分开，不能把整个提升归给 cross-attention。消费路径只支持受测图文检索。

### [Contrastive Prototypical Prompt v1](https://arxiv.org/html/2303.09447v1)

§§3–4 将固定骨干、任务级 prompt 和每类多中心原型分别留存；不回放原始样本不等不保存历史。Tables 2–3 比较类增量与指定骨干预训，单加多中心或单加提示不在每组同向；Table 5 是每任务新增状态而非模型全内存。新阶段识别、所有历史提示/原型的存留及旧任务回归都计费，不外推为在线无遗忘。

### [DiffIR v1](https://arxiv.org/html/2303.09472v1)

§4 两阶段：先用真值图像构造教师恢复先验和恢复器，再只从受损图像扩散估计紧凑向量，恢复器仍读取受损输入。§6 Table 4 的 CelebA-HQ 256² inpainting 中，同为 51.63G Mult-Adds 的独立扩散优化与联合分支 FID 为 5.9766、5.1440，但真值先验的 4.8045 是训练参考，不得拿到部署比较。少步只是该架构路径，预训练、联合调优和真实延迟均不自动省。

### [P+ v1](https://arxiv.org/html/2303.09522v1)

§§3–4 将一个跨层共享提示改为 U-Net 层特定条件，XTI 为单个对象优化这些提示。Table 1 用户偏好对 TI 的主体与文本保真分开（XTI 分别 76% 与 73%）；不能当通用分类或几何保证。每个主体优化、更多层条件状态及每次生成仍付费，不声称各层天生存放固定语义。

### [FateZero v1](https://arxiv.org/html/2303.09535v1)

§3 分开存 DDIM 反演 latent 和每步的自/交叉 attention，再按编辑条件融合；外观与形状编辑还用了不同模型路线。Table 1 本方法的时序一致性代理 0.965、逐帧编辑 0.903，逐帧编辑并未超过逐帧 Null+p2p 的 0.958。attention 存储、反演与重新去噪需统算，不从短片测试签任意长度一致、无适配或实际低延迟。

### [LDMVFI v1](https://arxiv.org/html/2303.09508v1)

§§3–5 把中间帧作为给定两侧帧的一次 latent 条件生成，分别验像素误差、感知和运动。Table 1 的 Middlebury 中 PSNR 34.033 低于 IFRNet 的 36.368，LPIPS 0.019 略低于其 0.020；表中 runtime 8.48 秒对 0.02 秒是论文受测设置，不由好看推出实时。改变采样数、运动幅度或输入大小需重新验成本和保真。

### [Likelihood–Utility Alignment v2](https://arxiv.org/html/2210.07228v2#A3.SS1)

只纳普通 REBEL 信息抽取与 WMT14 翻译：[v1 Figure 2](https://arxiv.org/html/2210.07228v1#S5.F2)对每个样本以参考答案的 log-likelihood 设横轴零点；[v2 Appendix C.1 / Figure 6](https://arxiv.org/html/2210.07228v2#A2.F6)另绘未减该参考值的横轴。它改变跨样本的比较标度，同一样本内减常数不重排候选，也未增加测试人口、人工真值或解码路径；不声称两图必同向或全局最高模型分证明任务效用。仅保这一诊断和评价条件，不采用论文其他任务或重报旧算法。概率分数与任务效用的分工未变，不改 Books；见[定点非作者回执](../_sources/daily-20230318/LIKELIHOOD_REVISION_INDEPENDENT.md)。

### [CLIPpy v2](https://arxiv.org/html/2210.09996v2)

只审 v1→v2 新差：§4 Tables 3–4 给 Cityscapes-27 和 ADE20K/COCO 底向上分组，Table 6 拆冻结与子采样；v1 的 ADE/COCO 顶向下结果不能当新闻。同训练人口的 ADE20K/COCO Jaccard 对照可说明分组差异，不与 zero-shot 命名 mIoU、Waterbirds 背景关联差值共用分母。新对照不推局部映射的唯一语义；Ch23 已分共享表征与实际读出，因此不为多一个实证表改书。

### [PTQ4DM v3 的代码披露](https://arxiv.org/html/2211.15736v3)

v2/v3 表内容相同；v3 的变动是公开摘要从占位符换成具名代码入口。实查 [作者仓的确版文件树](https://api.github.com/repos/42Shawn/PTQ4DM/git/trees/97c095bfa7ee936d4e8e135cde3153fb3db5ed59?recursive=1)和 [DNTC 脚本](https://raw.githubusercontent.com/42Shawn/PTQ4DM/97c095bfa7ee936d4e8e135cde3153fb3db5ed59/PTQ4DM/quant_sample_ddim_in_backward_DNTC.sh)：把文中的非均匀校准绑定到 8-bit 权重/激活、1,024 样本、反向噪声模式和指定步调配置，因而能用脚本核对实际配置。脚本仍用作者本地权重/数据路径，未运行、未取得检查点，不声明当时可安装，不验证质量或性能。只记 03-17 作者在 arXiv 公告的代码披露，不从提交日反推仓首次公开，也不重复论文的训练或采样贡献。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏判断）：

- FAIR 缺同期后续列表；Anthropic、Google Pubs/DeepMind、DeepSeek、Z.ai、ERNIE、MiniMax 缺本窗相关的可读原始 Research/Blog 题录。若取得同期原题录或具名确版原文与当时可复查发布日，按 §2 对应条目定点重开，不重扫宽榜。
- PTQ4DM 无同期仓快照或具名公开事件，不声明仓第一次可见，且无运行证据；若另得到窗口内的公开记录，才重判该仓发布事件身份。
- 腾讯混元仅解除暂停后恢复。

## 6. 复核

复核者：本对话协调者（非本日报及 Ch23 段落作者）

结论：通过

[整日独立回执](../_sources/daily-20230318/FINAL_INDEPENDENT.md)核 19 项实际证据、日期与范围、受影响的版本排除、分层排除和 Books 处置；SelfCheckGPT 的篇均值阈值已按确版补入。[首批准入](../_sources/daily-20230318/ADMISSION_COORDINATOR.md)、[#455 定点回执](../_sources/daily-20230318/LIKELIHOOD_REVISION_INDEPENDENT.md)及 [Ch23 写前](../_sources/daily-20230318/IDENTIFIABILITY_PRE_INDEPENDENT.md)与[实际写后](../_sources/daily-20230318/IDENTIFIABILITY_POST_INDEPENDENT.md)均保留。V3 格式与一致性校验通过，不代上述语义复核。
