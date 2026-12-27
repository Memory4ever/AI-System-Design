# Daily Research — 2023-02-08

**规范：** V3
**窗口：** 2023-02-07 ～ 2023-02-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:55:24+08:00

## 1. 结论

本窗 7 项 arXiv 首发、3 项重要修订均完成证据和 Books 判断并通过独立日级终审。Ch28 已整合主编码路径与遮盖监督分工，并通过实际写后复核。通信压缩不等于压缩训练状态，符号成本不替代实机测量。更版只采用新增对照或评价更正：不迁移卷积加速到 BERT，不使用有疑义的检索行，也不把语言重新分桶当作学习收益。Bard 为窗内产品预览而非技术候选；机构档案缺口没有计作覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,492 条按北京 02-07 筛原 `pubDate` 无项；此结果只限该频道 | 受阻 | [Research](https://openai.com/research/) 的同窗历史目录未恢复，不能将 RSS 结果外推 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) Availability 对目标日仅见 03-09 的最近捕获 | 受阻 | 缺本窗可核告知或研究目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-06T16%3A00%3A00Z&published-max=2023-02-07T16%3A00%3A00Z&max-results=50)空；[Bard 官方预览](https://blog.google/technology/ai/bard-google-ai-search-updates/)为本窗产品消息；[Pubs 原始数据](https://web.archive.org/web/20230206211312id_/https://research.google/static/data/publications-dd98916a39a4ebf9a98874b445a9ed5935dc5b608962bec1365b9cbca1efe522.json) 15,015 项只有年；旧 DeepMind 定日 Availability 两次超时 | 受阻 | Blog 已处理；需带日的研究目录或具名发布，不拿年档当本窗覆盖 |
| SRC-META-AI | [FAIR 同期首页](https://web.archive.org/web/20230207100515id_/https://research.facebook.com/publications/)十卡，两条本日标签都有较早原件；本窗次页未恢复，[Newsroom 本窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-06T16%3A00%3A00Z&before=2023-02-07T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)四条为产品、政策或活动 | 受阻 | 需要实际的后续同期目录或具名原发布，目录标签不单证首发 |
| SRC-QWEN | [通义官方首发](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024) 2023-04-11 | 不适用 | 仅所列公开项目 |
| SRC-DEEPSEEK | 原域名目标查询超时，[另一原域名近邻](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)仅会话检查，未执行脚本 | 受阻 | 缺可核早期项目日期或本窗原发布 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)对目标日仅返回 2026 近邻 | 受阻 | 缺同时期原件或官方适用性边界 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 用户明确授权后才重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)目标 Availability 最近为 2026 | 受阻 | 缺本窗官方研究目录或原件 |
| SRC-BYTEDANCE-SEED | [2023 官方目录](https://seed.bytedance.com/en/public_papers)地区及论文/博客四原响应过滤本窗均无项，均无续页 | 已检查 | 只限现存四目录切片 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)对目标日最近为 2025 | 受阻 | 缺带日期的同窗官方目录或原报告 |
| SRC-XIAOMI-MIMO | [官方记录](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 2025-04 首开 MiMo 推理模型 | 不适用 | 仅所列公开项目 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)和[中文](https://www.minimaxi.com/blog)博客均只见 2026 近邻 | 受阻 | 缺可核本窗的技术公告或同期题录 |
| SRC-ARXIV | [同期公告](https://web.archive.org/web/20230207101011id_/https://arxiv.org/list/cs/new)页头 `Tue, 7 Feb 23`，New 1–440 / Cross 441–512 / Replace 513–877；主题与确版差异见[原始记录](../_sources/daily-20230208/DISCOVERY.md)和[独立准入](../_sources/daily-20230208/ADMISSION_COORDINATOR.md) | 已检查 | 877 是宽榜唯一 ID 数，不逐项扫全文 |
| 补检：[DataCite](https://api.datacite.org/dois) | 核六个具名 DOI 的身份和 `arxiv.content/findable` 登记 | 已检查 | 限具名补证，不代公告或覆盖验证 |
| SRC-OPENREVIEW | 定点核 [UniVL-DR](https://openreview.net/forum?id=PQOlkgsBsik)和 [Sap](https://openreview.net/forum?id=wCFB37bzud4)的会议对应稿；公开 notes 接口均 403，不绕开 | 受阻 | 可采用精确 arXiv v2 的公告事件与原证；不证明会议稿中这些更正的最早公开日 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MAE-LM v1](https://arxiv.org/html/2302.02060v1) | 2023-02-07 | 将掩码位置从主 encoder 输入移除，但保留重建监督；2+2+2=6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 编码输入和监督分工](../../../../books/part-04-training-system/28-pretraining.md#预测方向与知识可访问方向并不相同)，[独立写后通过](../_sources/daily-20230208/MAE_POST_INDEPENDENT.md) |
| [ToM 任务 v1](https://arxiv.org/pdf/2302.02083v1) | 2023-02-07 | 成对改变信念题条件、按组合全对计题；2+1+2=5 | 标准完成 | 仅报告：旧模型和受限协议，不引心理归因或人类能力尺度 |
| [PMT v1](https://arxiv.org/html/2302.02136v1) | 2023-02-07 | 在金字塔分开空间和时间分支，测试后续文字条件融合；2+1+2=5 | 标准完成 | 仅报告：视频问答骨干与有限消融，不将原理外推为部署预算 |
| [OFQ v1](https://arxiv.org/html/2302.02210v1) | 2023-02-07 | 分开尺度变化、阈值附近摆动与 Q/K 串扰；2+2+2=6 | 标准完成 | 仅报告：受模型、网格和量化图约束的训练控制，不证明通用 W/A 或硬件加速 |
| [ShiftDDPMs v1](https://arxiv.org/html/2302.02373v1) | 2023-02-07 | 区分把条件写进终点先验与只写进中间前向路径；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 条件与源分布](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#条件不仅能注入网络也能改变源分布与增广状态) |
| [QSDP v1](https://arxiv.org/html/2302.02390v1) | 2023-02-07 | 分别压缩权重与梯度的通信，并核低比特质量与网络条件；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-ZERO` [Ch39 的通信与状态分账](../../../../books/part-04-training-system/39-zero.md#分片与低比特状态压缩是两条不同的轴) |
| [MAP v1](https://arxiv.org/html/2302.02599v1) | 2023-02-07 | 按符号图和拓扑估算切法，与真实运行和重算收益分验；2+2+2=6 | 标准完成 | 仅报告：单机特定拓扑弱扩展，未验收两阶段联合求解收益 |
| [AQuant v2](https://arxiv.org/html/2208.11945v2) | 2023-02-07 | 重要修订：新增 BERT/GLUE W4A4 精度证据；不重复评分 | 深入完成 | 仅报告：受测 BERT 不使用卷积 fusion，不能据模型间报速 |
| [UniVL-DR v2](https://arxiv.org/html/2209.00179v2) | 2023-02-07 | 重要修订：新增组合方式与浅位排名评价；不重复评分 | 深入完成 | 仅报告：限不受表 7 可疑列序影响的证据；不重报统一检索空间 |
| [Sap v2](https://arxiv.org/html/2209.14500v2) | 2023-02-07 | 重要修订：修正语言资源组的分桶，非整体性能改变；不重复评分 | 深入完成 | 仅报告：协议纠正与长生成代价，不重报旧双向提示机制 |

## 4. 证据与知识整合

### [MAE-LM v1](https://arxiv.org/html/2302.02060v1)

§§2–3 将 `[MASK]` 位置从 encoder 序列删除，保留其余位置的原坐标；在预训练的浅双向 decoder 中恢复缺位并预测原词，下游只用 encoder。§4.3/Table 2 的 base 消融：原设计 GLUE 86.1，encoder 带 mask、decoder 重置 mask 为 85.9，标准 MLM 消融 85.2；六层 decoder 降至 84.8。Table 3 的 0.9 有效秩是协方差/奇异谱代理，预训练 462→491，SQuAD 微调后 103→260，不是模型全部语义维数或因果增益。编码器缩短仍需付 decoder 训练、位置对齐与回归；不证明同训练预算普遍更快，也不迁给生成式 decoder。按 [独立 PRE](../_sources/daily-20230208/MAE_PRE_INDEPENDENT.md)，Ch28 在频率遮蔽之后、FIM 前只补一段编码输入与监督消费分工；[独立 POST](../_sources/daily-20230208/MAE_POST_INDEPENDENT.md)已确认上下文与实际证据一致。

### [ToM 任务 v1](https://arxiv.org/pdf/2302.02083v1)

原 PDF pp.10–12 Study 3 与 Fig. 3：意外内容、意外转移各 20 题，每题三个问题（客观状态和两种信念读出），原题与反转变体的六答须全对。原文 `text-davinci-002` 70%；`text-davinci-003` 两题族分别 85% 与 100%，合起来 37/40，摘要取整 93%。打乱文本的有限对照不排除所有语言线索、熟悉提示或预训练重叠；版本、提示和计分方式不构成规模因果，也不采用年龄类比或心理能力归因。只保留成对题式与分项计分的评价例。

### [PMT v1](https://arxiv.org/html/2302.02136v1)

方法 §「Pyramidal Video-Language Interaction」/Figs. 2–3 用不同空间、时间轴下的视觉子流，逐尺度做文字条件交互，另比较自顶向下逐级融合。TGIF-QA Table 5 的 Action 原 PMT 87.6、去分解 85.4、改上采样 86.7；Count（越低越好）是 3.41/3.50/3.46。它们是同骨干对照；Fig. 4 则以 16 帧算模型 GFLOPs，部分基线的外部检测器不计、离线特征路径不同。预训练、视频编码、文本融合和下游部署各付成本，不以算量代实测或承诺宽域视觉迁移。

### [OFQ v1](https://arxiv.org/html/2302.02210v1)

§§4–5 量化格的学习尺度与原权重都可令邻近阈值的编码变动；StatsQ 用权重统计量定尺度，CGA 在退火中让远离量化边界的权重先冻结，QKR 在量化前组合 Q/K 权重的乘积，避免将两个离散权重直接乘起来。对连续乘法可重排，不代表低比特结果保持等价。§6/Table 3 DeiT-S/ImageNet-1K W2A2：LSQ 68.00，StatsQ 74.30，加 QKR 或 CGA 分别 75.00/75.07，完整 75.72；有全精度初始化与蒸馏，U/DQ 数不直接给 kernel 或时延。只报告受测训练分支，不给部署精度或通用稳定性保证。

### [ShiftDDPMs v1](https://arxiv.org/html/2302.02373v1)

原式 5–8 把条件作为随噪声时钟变化的均值偏移并允许条件协方差，需用相符的逆核和终点采样分布。Prior-Shift 能改变以噪声开始采样的均值，Quadratic-Shift 的均值偏移在两端回到近零，因此只改中途路径；只把条件输入去噪器是独立选择。CIFAR-10 Table 1 中仅逆向条件 DDPM FID 3.12，Quadratic-Shift 3.05，再给逆网络条件是 3.02，Data-Normalization 5.51 且训练不稳定。不是所有迁移都赢，也不以 FID 单独证明条件有效性、速度或编辑精确。Ch24 已负责前向、源分布及反向目标的接口，不另写。

### [QSDP v1](https://arxiv.org/html/2302.02390v1)

§§3–5 分别给权重 AllGather 和梯度 Reduce-Scatter 低位传输，分桶编码并保归一化层、bias 全精度通信；并非低位保存全部优化器状态。§4 的随机移位格保证有光滑性、PL 条件及有界方差的无偏梯度等假设，基准是格上的目标，不是实验 AdamW 的无损收敛。§6/Table 1 在 C4、V100 SXM2 多节点、W8G8 与 1024 桶下，125M/350M/1.3B 最终 PPL 为 35.58/23.95/18.34，基线 35.81/23.94/18.00；直用不分桶 INT8 在 125M 损失超过 2 PPL 单位。Fig. 3 的限带宽实验最高从 100 Gbps 的 15% 到模拟 10 Gbps 的 2.25 倍，基线权重 FP32、梯度 FP16 传输；50 步稳态测量不是任意拓扑的全程墙钟，压解码费用不可省。Ch39 继续分列通信、分片和常驻状态。

### [MAP v1](https://arxiv.org/html/2302.02599v1)

§§4–6 用 FX 图和形状/dtype 传播对可枚举的切法计算算量、内存，给布局转换附通信代价，再由求解器选择切法；激活重算是另一阶段。可测的是 §7/Tables 3–4 的 GPT2 形状弱扩展，均四层、长度 1024，单机最多 8×80GB A100，同一对相邻 GPU 有 NVLink、其他经 PCIe；8 卡时方案 0.824 PFLOPS，Megatron 0.728、3D TP 0.715，1 卡同为 0.161。弱扩展同时加大模型，不是同一模型的强扩展；§8.2 仍将基础模型上两阶段联合收益列未来工作。符号覆盖不了的算子、真实拓扑与执行设备须另验，不能由可解或静态估计授端到端净收益。

### [AQuant v2](https://arxiv.org/html/2208.11945v2)

对比 [v1](https://arxiv.org/html/2208.11945v1#S5)，v2 §4.1/Table 2 新增微调 BERT 的线性层 W4A4；embedding/分类层不在中间激活量化内，BERT 不使用卷积 border fusion。同用 LSQ 优化，RTE 为全精度 70.39、AdaRound 55.60、AQuant 61.37，MNLI matched 84.06/65.77/68.57；对照提高不等恢复全精度。v2 §4.3/Fig. 3 的实际融合计时仍是 ResNet-18，不能赋给 BERT 或判 bit 级部署接口兼容。

### [UniVL-DR v2](https://arxiv.org/html/2209.00179v2)

相对 [v1](https://arxiv.org/html/2209.00179v1#A1)，v2 A.6 比较图像与图像文字向量的连接、外积、求和；[精确 PDF 的 Table 7](https://arxiv.org/pdf/2209.00179v2#page=16) Sum 行的前两格违反同候选集标准 MRR@k 的单调性，四个值与 Table 1 的 CLIP-DPR 同序但表头顺序不同，故不修猜列、不采用 Sum 的数字或优越性证明。A.7/Table 8 新的 MRR@1/NDCG@5 对照可单用：WebQA 上 UniVL-DR 为 47.56/55.28，BM25+CLIP-DPR 的 oracle modality 为 46.19/54.20，是知道模态的基准而不是无先验线上基线。只报告这份新增分拆与浅位排名，不重收统一表示或宣布普适数据融合选择。

### [Sap v2](https://arxiv.org/html/2209.14500v2)

对照 [v1 Table 2](https://arxiv.org/html/2209.14500v1#S4.T2) 与 [v2 Table 2](https://arxiv.org/html/2209.14500v2#S4.T2)，FLORES-101 的资源组四档 56/48/48/30→110/33/33/6，总数仍 182；mT5 3.7B Sap 的总体 2-shot 12.3、zero-shot 13.2 spBLEU 不变。改变的是评价人口而不是新训练获得的性能；不把修订前后的分组分数直接相减。v2 限制更明确说长生成不适用，串行重复调用已在 v1，不能由短输出或并批批准任意生成成本。只报告这次分桶更正与限制。

Google 官方 Bard 预览的 `published_time` 是北京时间 02-07 02:00；只支持面向受邀测试者的轻量 LaMDA 与网页信息联合预览，不作新机制或整个机构覆盖的证据。

## 5. 缺口与下一步

无剩余可执行待办。本窗终态保留项不用于正面证据、Books 或无遗漏断言：

- OpenAI [News RSS](https://openai.com/news/rss.xml) 只证明该频道当窗无项；[Research](https://openai.com/research/) 同期目录未恢复，需北京时间 02-07 的原目录或具名、可核发布日的原报告才定点重开。FAIR 待同期实际分页或可定日原发布，不把目录卡片当首发。
- Google Publications/DeepMind、Anthropic、Z.ai、ERNIE、MiniMax 和 Moonshot 分别待可核当窗的同期目录、原发布或项目公开适用性边界。DeepSeek 的近邻回放无研究正文，须具名本窗发布或可核项目日期。腾讯混元仅在用户明确授权时重开。
- UniVL-DR Table 7 的 Sum 行只在有确定列序的确版勘误或作者释义时重开；A.7 的不受影响证据已验收。OpenReview 两个具名版本的原公开史缺失，仅在取得同期版本记录时重开会议优先权问题；不影响按确版公告计入本窗的 arXiv 修订。其余具名排除见 [当日记录](../_sources/daily-20230208/DISCOVERY.md)。

## 6. 复核

复核者：本对话主线程协调者（非本日报告及 Ch28 段落作者）

结论：通过

[日级独立终审](../_sources/daily-20230208/FINAL_INDEPENDENT.md)核对原榜、全部十项确版证据、重要修订、分层排除和机构来源边界。Ch28 [实际写后](../_sources/daily-20230208/MAE_POST_INDEPENDENT.md)独立通过。RSS 不扩为 Research 覆盖，UniVL-DR 可疑表行不计采用；V3 只校验字段与一致性。
