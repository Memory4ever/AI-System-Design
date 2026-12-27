# Daily Research — 2023-03-22

**规范：** V3
**窗口：** 2023-03-21 ～ 2023-03-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:53:35+08:00

## 1. 结论

已恢复北京时间 03-21 原公告三段，按合同验收 23 个家族：17 篇首发论文、1 件具名工程发布、5 件重要修订。可解析率与语义正确率不能互代；同一训练图的分片准备费用与运行中的吞吐也不能混账。更版新增的受控证据、公式纠错与确版收窄各自处理，未把早稿当首发。Books 为八项已有覆盖、十五项仅报告，无书稿改动。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1492 条按原时区裁本窗无项 | 受阻 | News 切片已核；未恢复同期 Research 目录 |
| SRC-ANTHROPIC | [同期 Research](https://web.archive.org/web/20230320182750id_/https://www.anthropic.com/research)解压可读，只有可见首页 | 受阻 | 缺当窗带日题录或技术正文，不能从首页推出无发文 |
| SRC-GOOGLE-AI | [旧 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-20T16%3A00%3A00Z&published-max=2023-03-21T16%3A00%3A00Z&max-results=50)无条；[Pubs 原壳](https://web.archive.org/web/20230321082017id_/https://research.google/pubs/)实际数据跳到次日，仅出版年份；[Bard](https://blog.google/innovation-and-ai/products/try-bard/)本窗开启试用 | 受阻 | 无同期日级 Pubs/DeepMind 题录；试用不作技术机制 |
| SRC-META-AI | [Newsroom 裁窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-20T16:00:00&before=2023-03-21T16:00:00&per_page=100)返回一条 16:00:28Z WhatsApp，已越右界且不属技术题录；FAIR 精确窗索引无有效同期项 | 受阻 | 仅索引不代历史 FAIR 同窗可读目录 |
| SRC-QWEN | [具名模型官方首发](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support)为 04-11 | 不适用 | 只限 Qwen 路线 |
| SRC-DEEPSEEK | 官方研究入口未取得同期带日题录 | 受阻 | 需历史目录或明确日期的具名原件 |
| SRC-MOONSHOT | [发行人历史记录](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)成立晚于本窗 | 不适用 | 仅 Kimi 具名路线 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 明确恢复后才检查 |
| SRC-ZAI | [ChatGLM 历史仓当窗](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-03-20T16:00:00Z&until=2023-03-21T15:59:59Z&per_page=100)实取 403 | 受阻 | 不绕过，需现可读同期目录或具名技术原发 |
| SRC-BYTEDANCE-SEED | [年度四类 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=50&order_desc=true)首末页都 `total=0; has_more=false` | 已检查 | 限当前公开回填，不代历史全部入口 |
| SRC-BAIDU-ERNIE | [ERNIE 历史仓当窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-20T16:00:00Z&until=2023-03-21T15:59:59Z&per_page=100)实取 403 | 受阻 | 不当零，需同期技术目录或具名技术原发 |
| SRC-XIAOMI-MIMO | [官方具名仓](https://github.com/XiaomiMiMo/MiMo)路线晚于本窗 | 不适用 | 只限 MiMo |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)与[英](https://www.minimax.io/blog)现入口不代 2023-03-21 | 受阻 | 缺同期目录或具名带发布日期正文 |
| SRC-ARXIV | [实际公告](https://web.archive.org/web/20230321011040id_/https://arxiv.org/list/cs/new)正文 Tue 21 Mar，New 1–522 / Cross 523–592 / Replace 593–952；按项目主题读题摘、定点比[更版和早稿](../_sources/daily-20230322/DISCOVERY.md#定点更版与登记补检) | 已检查 | 952 是同页发现项，不是逐篇已审 |
| 补检：[DataCite](https://api.datacite.org/dois) | 同一查询四页实际为 300/300/300/259，1,159 个唯一 DOI；按主题定点补查 | 已检查 | 登记项数不是本窗发表论文数，不能用于推定版本公告 |
| 表外：[Google Bard](https://blog.google/innovation-and-ai/products/try-bard/) | 当前一方原稿 `datePublished` 14:00Z，初步打开美英受限试用、反馈和交互 | 已检查 | 发布事实，不是新的可验训练/评价机制 |
| 表外：[Microsoft Bing Image Creator](https://blogs.microsoft.com/blog/2023/03/21/create-images-with-your-words-bing-image-creator-comes-to-the-new-bing/) | 原发 `13:00:12Z`，DALL·E 接入 Bing/Edge，限具名发布 | 已检查 | 未披露形成独立证据的训练、路由或防护机制 |
| 表外：[NVIDIA 推理平台](https://www.globenewswire.com/news-release/2023/03/21/2631624/0/en/NVIDIA-Launches-Inference-Platforms-for-Large-Language-Models-and-Generative-AI-Workloads.html) | 发行 11:52 EDT = 15:52Z，北京 23:52；Investor 原稿同体 | 已检查 | 发布与实际交货不同，不取不限负载倍数；不扩扫 GTC |

## 3. 候选与判断

[原件及停点](../_sources/daily-20230322/DISCOVERY.md)；已消费[首批独立准入](../_sources/daily-20230322/ADMISSION_FIRST_NINE_INDEPENDENT.md)与[第二批独立准入](../_sources/daily-20230322/ADMISSION_SECOND_SEVEN_INDEPENDENT.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PLM for KGQA v1](https://arxiv.org/html/2303.10368v1#S6.T4) | 2023-03-21 | 固定问题集可看图谱规模与候选扇出对检索的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限图谱扩展的阶段诊断，非新的 RAG 检索策略 |
| [DeAR v1](https://arxiv.org/html/2303.10431v1#S6.T3) | 2023-03-21 | 减小一组表征关联须同时看开放分类是否退化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 人口和观察角色](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义) |
| [CoMAC v1](https://arxiv.org/html/2303.10457v1#S4.T2) | 2023-03-21 | 模态内稳定读出、跨模态融合与测试期历史维护分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限测试期在线更新，不转换成一般融合默认 |
| [SPDF v1](https://arxiv.org/html/2303.10464v1#S3.T2) | 2023-03-21 | 预训练可限制可更新位置，微调可恢复被遮权重；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 训练相位与稠密恢复](../../../../books/part-04-training-system/28-pretraining.md#稀疏长上下文预训练可以在末期恢复为稠密部署-artifact) |
| [CLIP4MC v1](https://arxiv.org/html/2303.10571v1#S6.T1) | 2023-03-21 | 训练用的语义奖励必须分开核动作、物体和环境达成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Minecraft 正常模拟与受测奖励代理 |
| [Cheap Talk v1](https://arxiv.org/html/2303.10733v1#S7.SS3) | 2023-03-21 | 发现能用的通信状态与学会用既知通道是两项任务；2 + 1 + 2 = 5 | 标准完成 | 仅报告：预定义协作仿真，非真实网络或安全机制 |
| [MAST v1](https://arxiv.org/html/2303.10757v1#S4.T5) | 2023-03-21 | 缩短时频 token 序列与端到端开销分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：音频分类算量和公开评估切片 |
| [Multimodal Reward v1](https://arxiv.org/html/2303.10766v1#S4.T1) | 2023-03-21 | 添加多模态奖励改变优化信号，不等于字幕事实准确；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定图像字幕试验的指标反侧 |
| [PanGu-Sigma v1](https://arxiv.org/html/2303.10845v1#S4.F9) | 2023-03-21 | 激活专家的计算与全部专家的参数及优化器状态存储是两条账；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-ZERO` [Ch39 训练状态与传输](../../../../books/part-04-training-system/39-zero.md) |
| [NVIDIA 推理平台发布](https://www.globenewswire.com/news-release/2023/03/21/2631624/0/en/NVIDIA-Launches-Inference-Platforms-for-Large-Language-Models-and-Generative-AI-Workloads.html) | 2023-03-21 | 明确按工作负载选硬件与软件服务栈，发布、试用及交付状态分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：历史发行与交付边界，不作为性能原证 |
| [RAFFLE v1](https://arxiv.org/html/2303.10859v1#S2.SS3) | 2023-03-21 | 无奖励收集与收到奖励后的规划分开，评价目标也不相同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：low-rank MDP 的有条件理论 |
| [MigBERT v1](https://arxiv.org/pdf/2303.10893v1#page=4) | 2023-03-21 | 混合字词的输入词表与训练 masking 监督是两个决定；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 多语言](../../../../books/part-02-model/11-tokenizer.md#多语言中的隐藏不公平) |
| [Diffusion h-space v1](https://arxiv.org/html/2303.11073v1#S4.SS1) | 2023-03-21 | 跨样本经验方向与固定当前输入下的局部响应不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定瓶颈和时刻的局部几何 |
| [Knowledge Base Completion v1](https://arxiv.org/html/2303.11082v1#S5.T2) | 2023-03-21 | 已知关系的分层抽样与对候选未知事实的人审是两类验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 分布与评估层级](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评估必须把行为层级测试分布与发布证据分开) |
| [MeBT v1](https://arxiv.org/html/2303.11251v1#S5.T2) | 2023-03-21 | 固定数量 latent slots 改变视频 token 的依赖和内存扩展关系；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定槽数下的生成协议与质量反侧 |
| [Localized Shape Variation v1](https://arxiv.org/html/2303.11306v1#S5.SS2) | 2023-03-21 | 提示何时介入去噪与何处允许改变是不同控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通图像形状和局部背景保留的定性证据 |
| [Context-faithful Prompting v1](https://arxiv.org/html/2303.11315v1#S4.T2) | 2023-03-21 | 参数知识与输入证据冲突、证据不足与主动拒答需分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74 条件不是参数](../../../../books/part-07-agent/74-prompt.md#prompt-改变的是条件不是参数) |
| [GPT-3/3.5 NLU 对照 v1](https://arxiv.org/pdf/2303.10420v1#page=27) | 2023-03-21 | 同端点模板差异可改变可解析人口，不等质量改善；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 响应率、条件及总体质量](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#response-rate条件质量与无条件质量不能互相替代) |
| [Distrust v4](https://arxiv.org/html/2204.07682v4#S7.F8) | 2023-03-21 | 重要修订：新增两组高维分类的分箱误报反证，不重复评分 | 深入完成 | 仅报告：已测关联，不给阈值或逐样本校准 |
| [Merak v3](https://arxiv.org/html/2206.04959v3#S4.T2) | 2023-03-21 | 重要修订：独立计量重复图分片准备工作，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38 计划、准备成本与性能分离](../../../../books/part-04-training-system/38-pipeline-parallel.md#一个不平衡小例子)；实测表保留日报 |
| [Plug-and-Play VQA v3](https://arxiv.org/html/2210.08773v3#S3.E2) | 2023-03-21 | 重要修订：相关性评估式对梯度截取的符号纠错，不重复评分 | 深入完成 | 仅报告：公式改变的输出对象与未测行为，非通用变更 |
| [Query-as-context v2](https://arxiv.org/pdf/2212.09598v2#page=6) | 2023-03-21 | 重要修订：新加域外反例与预训练阶段两项费用，不重复评分 | 深入完成 | 仅报告：同受测 family 的局部耗时、内存和排序变化 |
| [T2I-Adapter v2](https://arxiv.org/pdf/2302.08453v2#page=8) | 2023-03-21 | 重要修订：新增控制条件比较和注入位置／尺度消融，不重复评分 | 深入完成 | 仅报告：特定冻结主干和 COCO 质量读数，非一般注入规律 |

## 4. 证据与知识整合

### [PLM for KGQA v1](https://arxiv.org/html/2303.10368v1#S6.T4)

§5 Table 1 固定 SimpleQuestions 的问答划分，背景图从 718.9 万到 2.921 亿三元组，平均邻接关系由 88 增至 407，并非只扩一个自变量。§6 Table 4 BERT 分类的测试耗时由 45.9 到 76.4 ms，中间一档 84.5 ms；同四档的排序流程又有别，不能当单调曲线或实时 SLA。图谱身份、候选规模、排序器、训练与查询账分开，不把问答准确当索引机制的净收益。

### [DeAR v1](https://arxiv.org/html/2303.10431v1#S6.T3)

§4 在冻结图文表示旁学习视觉残差，用所定义的属性信号校准，评测集额外给出场景语境；不能证明信息被彻底去除或所标属性等同身份真值。Table 3 同 CLIP ViT-B/32，ImageNet 58.08→55.84，CIFAR-100 62.93→60.08；Tables 1–2 限其人口和汇总分数。以保真、各评价群体、源偏差、残差训练和额外执行作独立验收，不获取素材或做个体识别。

### [CoMAC v1](https://arxiv.org/html/2303.10457v1#S4.T2)

§3 用各模态多增强和质心距离给伪标签加权，再跨模态融合，并以动量类队列和伪源特征重新接触既有分布；不能把后两者当免费历史或真实标注。Table 2 的 3D/2D 增强各一次与各五次对应单元格为 33.0 和 36.7，不是 `Avg` 栏；四次到五次 3D 增强在多数搭配中只增零点几，更多样本和步骤的费用不固定。Table 3 在其余设置不变时，跨模态融合参数为 0 是 34.8、默认 .8 是 36.6。只采普通多模态适配表，不使用实体导航或媒体数据。

### [SPDF v1](https://arxiv.org/html/2303.10464v1#S3.T2)

§2 预训练只更新掩码上的权重，微调允许原先的零位置参与，不是部署保持结构稀疏。Table 2 的 GPT‑3 XL 75% 稀疏，E2E 预训练加微调总 FLOPs 为 236.62→95.29 ×10¹⁸；GPT‑2 Small 同任务 2.48→1.52 ×10¹⁸，非通用墙钟倍率。Table 1 GPT‑3 XL E2E BLEU 68.10→67.66，Curation Corpus 8.28→11.03 PPL，任务适配不能替语言建模保持。稀疏 mask/更新、通信、kernel、恢复阶段、可比的 tokens 和训练时钟均需另验。

### [CLIP4MC v1](https://arxiv.org/html/2303.10571v1#S6.T1)

§5.1 把实体语义和多时长间隔的运动线索分别送入奖励代理。在 20 epoch 的视频→文本匹配 Table 1，作者从测试集选 R@1 最优点；CLIP4MC 11.9，MineCLIP(scratch) 12.2，另一个简化配置 12.3。下游普通模拟的闭环成功是另一协议，不可用查找排名或实时奖励给任意环境签字。帧编码、配对筛选、奖励训练和实际交互均付费；不取视频或行动实现。

### [Cheap Talk v1](https://arxiv.org/html/2303.10733v1#S7.SS3)

§4 定义玩具环境内约定的通信状态，显式区分发现和利用。§7.3 Fig. 4 的 SPBMaze 将接收者未得到信号时的两种结果转成期望随机回报 .25，比较多个协作基线和两类训练消融；曲线用 .99 平滑，不将终点外观当训练速度、参数/样本预算相同或真实网络发现。与真实通信接口权限、协议稳定性和成本不作等同。

### [MAST v1](https://arxiv.org/html/2303.10757v1#S4.T5)

§3 在时/频单轴或双轴逐阶段池化，缩短序列同时增加深层宽度；不是把输入音乐或波形本身压缩。Table 5 在相同可下载 AudioSet 子集重测 AST 与 MAST，Full mAP 38.9→39.0、GMAC 103.4→25.6、参数 88.1M→51.3M；源文件缺超过两成，其他公开全集的 45.9 不能直接作为该切片的相同条件 baseline。MAC 约四倍差不是摘要系数或器件时延；不取音频。

### [Multimodal Reward v1](https://arxiv.org/html/2303.10766v1#S4.T1)

论文将空间视觉特征和场景关系输入，与训练时追加的图文一致性代理分开。Table 1 固定作者空间/关系模型与 MSCOCO Karpathy test，SCST 加代理后 CIDEr 103.1→104.2、BLEU‑4 32.1→31.9；同表另有 bottom-up AoANet 的奖励对照，但不能和作者模型混成只变奖励。关系抽取、冻结跨模态评分和采样预算各自付费，不以相似度判实体关系真实性。

### [PanGu-Sigma v1](https://arxiv.org/html/2303.10845v1#S4.F9)

§2.2 将稠密预训练参数带入固定的稀疏专家路线，与学习动态 token router 不同；§4 把执行中的专家与优化器/参数存储分别安置。Fig. 9 的 6.3× 是 Ascend 910 512 卡、MindSpore 1.6 的同稀疏系统相对原始异构路径组合改善，不能归为单个内核、相对任意稠密模型或可迁 GPU。全部参数仍需可读，活跃子集、Host 传输、缓存拥塞和通信重叠都须在实际 workload 验。Ch39 处理状态分片/卸载而非模型 router 本身。

### [NVIDIA 推理平台发布](https://www.globenewswire.com/news-release/2023/03/21/2631624/0/en/NVIDIA-Launches-Inference-Platforms-for-Large-Language-Models-and-Generative-AI-Workloads.html)

发行原件标当地 03-21 11:52 ET，即北京时间 23:52。NVIDIA 在同次产品宣布中分开 L4 视频、L40 图像、H100 NVL 较大模型、Grace Hopper 推荐和 CPU/GPU 数据通路；运行软件涉及 TensorRT 和 Triton，但各项的私有预览、渠道可得、采样或未来交付不是同一状态。文章没有复现上下文长度、并发、精度、服务目标等条件，不采宣发加速比或将交付预期当上线实测。

### [RAFFLE v1](https://arxiv.org/html/2303.10859v1#S2.SS3)

§2.3 区分给奖励后用已采数据的近最优政策、访问分布上的转移误差和表示质量，后半段不能再交互。§6.2 表示接近的结论还需要覆盖/可达性和线性表示条件，不等于见到少量成功轨迹即可精确恢复任意世界动力学。样本复杂度绑定有限动作、rank、轨迹长度和可实现模型类；它不是实际部署使用的 sample 数或物理安全证书。

### [MigBERT v1](https://arxiv.org/pdf/2303.10893v1#page=4)

§2 和 Table 2 用 40K 词表、实际 WordPiece 输入结合跨粒度遮盖，不能简写为仍用原单字表只作 whole-word masking。Table 8 分离词级/字级词表和监督，论文还报告 Base 在部分阅读理解弱于 MacBERT、日文 NER 有反侧；统一百万步不控制词表、语料与参数，中文到日文也不是同 tokenizer 可无校验迁移。需要把不同长度、原域及任务读出和实际训练费用分开；不把分词规则当理解的完备证明。

### [Diffusion h-space v1](https://arxiv.org/html/2303.11073v1#S4.SS1)

§4.1 在每个时间分别对多条生成样本的瓶颈激活做 PCA，再串联方向；§4.2 的单样本方案固定当前 noisy input，只在给定时刻对中间表征的输出响应作线性近似。二者分别依赖采样总体和线性化邻域，不能称同一概念在任何图像都因果解耦，也不能无成本沿所有步使用。原件主要是正常图像局部定性，重复生成、表示提取和受控指标应另验；不取图片或人物特征。

### [Knowledge Base Completion v1](https://arxiv.org/html/2303.11082v1#S5.T2)

§5 Table 2 对相同 41 个关系比较 WD‑Known 随机语料与 LAMA；例如 hasCapital 的 R@固定 P90 从 LAMA .60 到 WD‑Known .01，采样人口变化显著，不是模型是否具有事实知识的直接度量。§6.1 另把尚未收录而类型合理的预测给人判，避免把数据库缺记录当错误；预测也不能自动入库。关系人口、匹配及去重、阈值和人工验证均独立计费，限聚合关系不使用个人事实。

### [MeBT v1](https://arxiv.org/html/2303.11251v1#S5.T2)

§3 的 cross-attention 从可见 token 读入固定 latent 槽，被遮盖位置再读取该状态；所谓线性依赖内部槽数/步数不随输入放大，不能省略多轮解码或 codec。Table 2 同 128 槽、16 帧的完整解码与该方案 18.2→7.4 GB，FVD 92.2→95.2；加到 256 槽质量改变且内存增至 9.5 GB。不同长度另一张表不是同工作点；遮罩、读写与整条视频工具链都另付，不取音视频。

### [Localized Shape Variation v1](https://arxiv.org/html/2303.11306v1#S5.SS2)

§4 使用同种子下的时间段条件来改变对象形状，§5 为背景和指定对象设计独立区域约束；即使原结构基本保持，具体颜色、形状和邻接关系仍可能随所选条件同时变化。§6 的比较主要是定性示例，无同成本的通用像素/分割真值保证。额外注意记录、重演、混合和分割都计费，只写机制与对照口径，不消化原图片。

### [Context-faithful Prompting v1](https://arxiv.org/html/2303.11315v1#S4.T2)

§3 区分提示归属（问文本作者怎么说）和上下文冲突示范，改变信息所担角色，不改基座参数。Table 2 RealTime QA 零样本 NoAns 从 30.6% 到 Opin+Instr 的 87.8%，该筛选后的 HasAns 子集所有法都是 100%；表中 Brier 又是另一指标。不能据此宣布普通问题全面进步、真实证据都可信或可抗工具注入；需保存证据标注、无答案比例、提示与额外 token 成本。

### [GPT-3/3.5 NLU 对照 v1](https://arxiv.org/pdf/2303.10420v1#page=27)

§3.2–3.3 的六端点评价不全是同一人口：作者分别采用每集约 100、1000 或整集，又选三个表现更好的提示。只采 App. A.3/Table 24 的同一历史 davinci 零样本格式对照：添加回答引导文字时 SNLI 可解析率 0→86%、MRPC 0→100%，Restaurant 14→13%、IMDB 95→94%；结果不是准确率，也不证明模型理解改变。App. A.2 的整体评价把不可解析记错，故须同时保 parser、固定输入模板、条件质量与全请求分母。Ch66 现有相同的度量分责；不能从跨模型差异归因 RLHF。

### [Distrust v4](https://arxiv.org/html/2204.07682v4#S7.F8)

[v3](https://arxiv.org/html/2204.07682v3) 已有两个数据侧因素、强弱组合的规则和超参附录。v4 §7.1–7.2 新加 Real-sim/SRAA、Gisette 两个较高维普通分类任务，Fig. 8(e–h) 按各方法给出的警示值分箱报告假阳性率（FPR），分母为箱内实际负例数，不是错误样本数，也不是给每例估计不确定概率。总体准确不能消除某些分箱的误报；分箱占比、实际类别和近邻参考人口仍需独立验，分组识别、离群阈值与查询开销另付。仅采用新增验证，不拿两个新任务批准一般等级或保证。

### [Merak v3](https://arxiv.org/html/2206.04959v3#S4.T2)

[v2 §5.2](https://arxiv.org/html/2206.04959v2#S5.SS2) 已有「同模型子图序列可缓存」设计；v3 §IV-B/Table II 才独立列 graph-sharding 准备分钟数，GPT‑1.4B 6.25→0.19、2.5B 9.85→0.26、175B 48.57→0.48。缓存的是完成过的图分解，不把旧设备布局、画像、优化器或通信计划原样复用；有效性仍取决于结构／trace 身份。存储、缓存验证与重新 profile 计费，不将该段加速换成训练总时长、单步吞吐或不同模型可复用。Ch38 已区分重复准备、画像复用的身份和最终计划验收。

### [Plug-and-Play VQA v3](https://arxiv.org/html/2210.08773v3#S3.E2)

[v2 Eq. 2](https://arxiv.org/html/2210.08773v2#S3.E2) 用梯度非正部分加权位置依赖，v3 对同一位置改取非负部分。下一步以该 relevance 给问句引导的 patch 采样分配注意，符号错会改 selector 看见的信息，不能由表格不变忽略。两版相应效果表未变：没有证据说明原实现曾采取负侧、作者重跑或指标改善。若基于式子实现，核确版、源实现与同输入选择回归；再付读取和实际任务评价，不借一处勘误定新默认。

### [Query-as-context v2](https://arxiv.org/pdf/2212.09598v2#page=6)

[v1](https://arxiv.org/pdf/2212.09598v1) 已有用合成 query 作预训练条件。v2 Tables 2–3 增零样本 BEIR 的公开 14 任务平均：coCondenser 0.441→0.456，CoT-MAE 0.417→0.456；FEVER 两者均退，不能据均值略过域差。coCondenser 迭代 1.41→1.06 秒、内存 16,684→11,822 MB 明确是作者预训练条件，不含先合成 query 或线上检索。Table 5 比较两种监督各半取样，与只取 query 不处处同向；数据制备、域外验证和索引生命周期也必须计费。只报新对照而不从两个编码器推任意领域。

### [T2I-Adapter v2](https://arxiv.org/pdf/2302.08453v2#page=8)

[v1](https://arxiv.org/pdf/2302.08453v1) 已有多层控制和冻结主干；只采 v2 新表。Table 1 COCO validation 5,000 个受测输入各取一次生成，普通 SD 文本图 FID 24.68、文字+分割 16.78，输入额外信息不同，不能归给适配架构单因素。Table 2 同四尺度 encoder-only/decoder-only/两处为 17.36/18.32/18.08，固定 encoder 一尺度为 22.66；加同等数量的另一注入位置非单调。指定控制条件、标注、训练、生成和读取成本仍要验，不能由 FID 批准条件满足或端到端速度。

## 5. 缺口与下一步

- 本窗无尚可执行待办；具名来源缺口按下列恢复条件隔离。
- 本窗终态保留项不用于正面证据、Books 或无遗漏断言。OpenAI、Anthropic、Google Pubs/DeepMind、FAIR、DeepSeek、Z.ai、ERNIE、MiniMax 各缺同期日期题录或同版具名原发，详见 §2；拿到相应原件时仅定点恢复，不把源限额或近邻当无遗漏。暂停的 Hunyuan 只在用户恢复后重开。
- NVIDIA–AWS 合作的[发行人原文](https://nvidianews.nvidia.com/news/aws-and-nvidia-collaborate-on-next-generation-infrastructure-for-training-large-machine-learning-models-and-building-generative-ai-applications)只给当地日；所见同稿分发转载 12:14 EDT 已在北京时间次日，BusinessWire 原链接 403。只有带原始时标的同稿进入本窗才重开该事件的窗口判定；不作为已经交付或实测。

## 6. 复核

复核者：Laplace（非作者）

结论：通过

[独立终审回执](../_sources/daily-20230322/FINAL_INDEPENDENT.md)核对实际窗口、公告三段与补检停止位置、全部 23 个家族、具影响排除、分层抽检和 Books 处置。CoMAC 表内比较口径及 Distrust 分箱 FPR 分母已据原件修正并独立回读。

V3 结构校验：通过；只检可判定一致性，不代替上述语义复核。
