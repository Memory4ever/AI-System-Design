# Daily Research — 2023-02-07

**规范：** V3
**窗口：** 2023-02-06 ～ 2023-02-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:39:57+08:00

## 1. 结论

本窗 8 个 arXiv 首发家族完成证据与 Books 判断，均通过独立复核；具名更版没有需另报的技术增量。混合量化的模型时延是由算子实测组合的估计；视觉稀疏注意力的计算量与实际吞吐也不能互换。OCR 正确不代表文字与对象对应正确，跨语言共享文档编码只在 MSM 的预训练中使用。Ch29 的蒸馏监督与 Ch13 的核化位置偏置各整合一段，均通过实际独立写后；机构档案缺口单独隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1492 条，按北京时间 02-06 `pubDate` 过滤为零 | 已检查 | 只限该官方频道 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)目标日期 Availability 最近只给 03-09 | 受阻 | 缺可核日期的同期索引或原发布；邻近日非零结果 |
| SRC-GOOGLE-AI | [Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-05T16%3A00%3A00Z&published-max=2023-02-06T16%3A00%3A00Z&max-results=50)空页已核；[Pubs 原始 JSON](https://web.archive.org/web/20230206211312id_/https://research.google/static/data/publications-dd98916a39a4ebf9a98874b445a9ed5935dc5b608962bec1365b9cbca1efe522.json) 15,015 项，时间字段仅年份；[旧 DeepMind Research 近邻](https://web.archive.org/web/20230203233234id_/https://www.deepmind.com/research)不在本窗 | 受阻 | 需要可按日复算的 Google/DeepMind 目录或带日期具名原件，年度总量不是本窗数量 |
| SRC-META-AI | [FAIR 同期首屏](https://web.archive.org/web/20230206090610id_/https://research.facebook.com/publications/)与[同期分页回放](https://web.archive.org/web/20230206115215id_/https://research.facebook.com/publications/page/1/?s)实际呈现同样十卡；[Newsroom 精确窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-05T16%3A00%3A00Z&before=2023-02-06T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)零 | 受阻 | 分页未恢复不同内容，标签日期不证明首发 |
| SRC-QWEN | [通义官方首发](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)为 2023-04-11 | 不适用 | 仅所列公开项目 |
| SRC-DEEPSEEK | 域名的[最近捕获](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)只含会话检查，无研究内容，未执行脚本 | 受阻 | 缺可核的该项目公开时间边界或本窗具名原发布 |
| SRC-MOONSHOT | [现 Kimi Blog](https://platform.kimi.com/blog)的 Availability 最近仅有 2026 项，[MoonshotAI 公共组织 API](https://api.github.com/orgs/MoonshotAI)返回 403 | 受阻 | 缺现名项目可核日期边界或本窗具名原发布 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 用户明确授权后才重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) Availability 最近为 2026，不是同期目录 | 受阻 | 还缺同期论文目录或能核公开日的具体原件 |
| SRC-BYTEDANCE-SEED | [官方 2023 目录](https://seed.bytedance.com/en/public_papers)地区、论文/博客四响应按日过滤均无项，11/0/0/0 均无续页 | 已检查 | 不替代当年历史发布 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)的 Availability 最近落到 2025，不可证明目标日期覆盖 | 受阻 | 缺本窗原始技术目录或带时点正文 |
| SRC-XIAOMI-MIMO | [小米官方记录](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首款开源 MiMo 推理模型 2025 年 4 月 | 不适用 | 仅所列公开项目 |
| SRC-MINIMAX | [旧中文博客](https://www.minimaxi.com/blog)本窗 Availability 无结果 | 受阻 | 缺同期技术公告/原始题录 |
| SRC-ARXIV | [当时原榜](https://web.archive.org/web/20230206202202id_/https://arxiv.org/list/cs/new)头为 Mon, 6 Feb；New 1–240 / Cross 241–277 / Replace 278–423；[有界主题与具名更版](../_sources/daily-20230207/DISCOVERY.md)已核 | 已检查 | 423 个 ID 是宽榜规模，不是逐项审阅数 |
| 表外：[ACL Anthology](https://aclanthology.org/2022.blackboxnlp-1.21/) | 定点核 #113 的同题同作者和 2022-12 核心对照；#83 的公开会议版本更晚 | 已检查 | 只支持具名日期判断 |
| 补检：[DataCite](https://api.datacite.org/dois) | 标题组合的精确注册窗请求超时；四个具名 DOI 的精确查询均有 `arxiv.content/findable` 数据，可与原榜核身份 | 检索受限 | 只证明已查这四件，不替主榜或重算公开日 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mixed Precision PTQ v1](https://arxiv.org/pdf/2302.01382v1) | 2023-02-06 | 将敏感度代理与搜索算法分开，估计受准确率约束的精度分配；2+2+2=6 | 标准完成 | 仅报告：代理和算子组合时延局部对照，不扩大已有量化部署条件 |
| [Intermediate Layer Distillation v1](https://arxiv.org/html/2302.01530v1) | 2023-02-06 | 分开监督层位与教师监督数据，核目标集过拟合与辅助训练条件；2+2+2=6 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 表示匹配](../../../../books/part-04-training-system/29-sft.md#表示匹配的坐标层位与更新职责)，[独立写后通过](../_sources/daily-20230207/ILD_POST_INDEPENDENT.md) |
| [DEVICE v1](https://arxiv.org/html/2302.01540v1) | 2023-02-06 | 把 OCR 前端、估计深度的坐标作用、视觉特征更新与对象提示分别核对；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 空间读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#辅助空间输出与实际后续消费) |
| [DEPS v1](https://arxiv.org/html/2302.01560v1) | 2023-02-06 | 解释后重规划和在可执行目标集内排序是两种选择；2+1+2=5 | 标准完成 | 仅报告：游戏环境及现有策略、预算的局部证据 |
| [Masked Sentence Model v1](https://arxiv.org/html/2302.01626v1) | 2023-02-06 | 以句表示为预测单位，分开文档层共享和句向量部署；2+2+2=6 | 标准完成 | 仅报告：受所测预训练语料、检索监督和同文负例权重约束；Ch76 已分开负例与索引责任 |
| [DilateFormer v1](https://arxiv.org/html/2302.01791v1) | 2023-02-06 | 同视觉骨干检验浅处多尺度稀疏、深处全局的分工；2+1+2=5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 Local/Global 互补](../../../../books/part-02-model/22-long-context.md#local-与-global-attention-是互补算子不只是精度成本折中) |
| [AdaptDiffuser v1](https://arxiv.org/html/2302.01877v1) | 2023-02-06 | 在模拟中将模型生成的候选样本先评分筛选再回训；2+2+2=6 | 标准完成 | 仅报告：接受标准、已有专家人口和可用任务奖励限制使用 |
| [FourierLearner v1](https://arxiv.org/html/2302.01925v1) | 2023-02-06 | 对相对偏置学习谱表示并用有限随机特征近似，保持可分解读出；2+2+2=6 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` [Ch13 相对位置](../../../../books/part-02-model/13-position-encoding.md#为什么还需要相对位置)，[独立写后通过](../_sources/daily-20230207/FOURIER_POST_INDEPENDENT.md) |

## 4. 证据与知识整合

### [Mixed Precision PTQ v1](https://arxiv.org/pdf/2302.01382v1)

原版 §§3–4/Algorithms 1–2 用量化误差、加噪响应、Hessian trace 分别引导二分和贪心搜索，精度验证才准入具体配置。ResNet-50/ImageNet 与 BERT/SQuAD 的 99% 相对 FP16 正确率目标下，Table 2 的贪心 Hessian 名义大小各为 49.22%/49.91%，对应估计时延 72.41%/65.69%；BERT 贪心随机基线是 53.21%/67.45%，其他代理或搜索并不都优于随机，ResNet-50 的差距也较小。随机次序五次，A100/batch 1 的 CUTLASS profiler **实测关键算子**，再组合得到表中整模型估计，没有真实完整服务时延。敏感度、实际执行预算、数据与精度目标仍须同配置核，现有 Ch49 已讲此责任分离。

### [Intermediate Layer Distillation v1](https://arxiv.org/html/2302.01530v1)

§3.1/Figs. 2–3 将 BERT-base 底六层截断的学生和另行预训练的 BERT-Small 分开；前者四任务二十次对照中末层较稳定，后者的差距变小。§3.2/Figs. 5–6 改变用于蒸馏的任务输入，有的辅助任务反退，STS-B 作为目标也不是一般收益；RTE 用同一任务训练集做表示蒸馏，后续微调训练损失下降更快却伴验证损失更快上升。§4 和 §5.2 区分末层监督、辅助数据和 MixUp 一致性增项；Table 1 的四次 GLUE dev 均值在截断学生上为 80.1（同表重跑 TinyBERT 76.0），在预训练小学生上为 83.0（比较 TinyBERT† 81.7 是引述值），不是一个可等同的对照，也不把同 FLOPs 的理想速度当实测。Algorithm 1 与正文的权重调度口径不一致，不采用该实现细节。依 [独立 PRE](../_sources/daily-20230207/ILD_PRE_INDEPENDENT.md)，在 Ch29 渐进追层之后、混合部署之前已只写入一段，区分匹配层位与提取教师特征的输入，留出比较和总成本是验收条件。

### [DEVICE v1](https://arxiv.org/html/2302.01540v1)

§§3.1–3.3 对同一张图使用外部 OCR、目标检测与单目估计深度，从框内深度取代表值；相对深度既可附到二维坐标，也可用来更新 OCR 的外观特征，再与检测产生的对象词分别供字幕解码器读取。TextCaps 验证集 Table 3：加 Google OCR 后 CIDEr-D 101.5→105.3；从该对照分别加深度坐标或对象词是 109.8/112.4；深度坐标上再加特征更新到 113.9，全配置 115.9。Table 4 的对象词从 5 加到 10 反降至 114.6。深度是估计代理，CIDEr-D 是字幕指标，不直接评价三维关系或文字归属的正确率；也没有把外部 OCR、深度与检测的完整成本记作实测收益。[Ch23 空间读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#辅助空间输出与实际后续消费)已区分文字准确率、区域对应与空间输出是否实际提供证据，此处仅作有限字幕实例。

### [DEPS v1](https://arxiv.org/html/2302.01560v1)

§3.2–3.3 在 Minecraft 中用环境报回的状态解释失败并提议重规划；另在当前可执行目标集合中，按从已有记录学习的预计完成步数排序。排序不改变先决条件，也不证明全局最短计划。§4.3/Fig. 5 仅比较在既定游戏低层控制器、候选目标数和 episode 长度下的选择；Table 3 中 MT5 的 0→3 轮是 3.16→2.84%，允许至 5 轮为 15.23%，MT8 不设固定轮数上限也仅 0.59%，仍有 8000 token 截停。解释或更多轮不等所有任务稳健，不把游戏中的选择器写成现实控制权限或新的通用规划保证。

### [Masked Sentence Model v1](https://arxiv.org/html/2302.01626v1)

§3/Fig. 1 先由 XLM-R 初始化的编码器把句子映为向量，遮盖某个句向量，让顺序文档层预测该处原向量；另保留 token MLM。同文其他句按与跨文档负例的平均相似度差校正，其统计值不反传，不能当作真实相关性标注。预训练后移除文档层，微调和向量检索用句编码器，不在召回时增加文档层。§5.4/Table 4 的英文 NQ 微调、跨语 Mr. TyDi MRR@100：共享文档层与头为 34.0，拆文档层 33.1，同时拆头 30.6；部分语言并非共享更好。§5.5/Table 6 只用跨文负例 32.9，加入未经偏置校正的同文负例 31.1，所选校正配置 34.0。预训练、多语言文档采样、负例设置和检索微调都计费；没有证据表明读者生成或事实准确率提升。[Ch76 表示训练](../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实)已分开文档同源、实际相关性与向量消费者，保留此训练配方及局部证据在报告。

### [DilateFormer v1](https://arxiv.org/html/2302.01791v1)

§III/Fig. 4/Table II 的四阶段金字塔只在前两阶段让各头按不同间距从局部窗口取 K/V，后两阶段保留全局自注意力。§IV-D/Table IX 同为 17.2M 参数的全局与两稀两全分别为 6.36/3.18 GFLOPs，ImageNet-1K top-1 为 81.8/82.1；Table X 一稀三全 82.2、全稀 80.5，不能说「前两阶段」总最优。Table XII 是不同骨干单 A100、batch 256、仅 forward 的实测吞吐与峰值内存：Dilate-S 1368 张/秒，Swin-T 1681，绝不是 FLOPs 减半即服务时延减半。对照受 tokenizer/下采样、图像尺寸、骨干实现和预算约束；[Ch22](../../../../books/part-02-model/22-long-context.md#local-与-global-attention-是互补算子不只是精度成本折中)已明确局部、全局和层分配兼顾可见域与执行成本，不将具体视觉稀疏图外推到 LLM decode。

### [AdaptDiffuser v1](https://arxiv.org/html/2302.01877v1)

§4.2/Fig. 2 的训练闭环从已有数据训练的模型产生候选，再用任务奖励与动态一致性代理筛后入训练集，不是源环境提供了新专家。§5.2/Table 1 普通 Maze2D 的 Diffuser→AdaptDiffuser 三档平均归一收益 119.5→144.3，不是成功率或物理交互。Table 2 的 MuJoCo 为 D4RL 归一收益、三 seed 均值与标准误；筛选、生成和回训均需资源，不能把已有专家与任务特定奖励写成无数据自举。只采用有界模拟比较，不用具身部署实例或给出执行步骤；没有通用新任务或物理安全保证。

### [FourierLearner v1](https://arxiv.org/html/2302.01925v1)

§3.2/Eqs. 3–5 令位置偏置依赖坐标差，从可采样且可计算密度的分布取频率，学习谱权重，构造分别作用于查询、键位置的有限维特征；近似的位置项可折进扩展 Q/K，再由 Performer 的另一组随机特征近似点积的指数相似度，不是任意成对偏置免费恢复。特征维数与宽度固定时，作者给出的线性长度项仍随两份特征预算增长。§4.1/Table 1 的 WikiText-103 验证困惑度为 Performer 31.1、log-linear Performer 30.6、FLT local RPE 30.1，训练与评价序列长度均为 512；§4.2/Table 3 和 A.2 的 TPUv3、batch 4096 视觉实验中，ImageNet 步率从普通 Performer 的 5.331 降至 4.625 steps/s，Places365 也下降，另两集上升，墙钟总时还含抢占。只支持语言和普通图像的所测近似，不证未测长度、任何 RPE、现成模型替换或服务加速。按 [独立 PRE](../_sources/daily-20230207/FOURIER_PRE_INDEPENDENT.md)将这条具体位置接口写在 Ch13 相对位置机制末、ALiBi 前，不重复 Ch22 读写推导。

## 5. 缺口与下一步

无剩余可执行待办。[具名更版](../_sources/daily-20230207/DISCOVERY.md)已关：#417 LQAE v2 文字澄清不重计 02-04 v1，#368 DAG Transformer v4 的正文或代码承诺措辞不重报已有邻接约束。

本窗终态保留项只作恢复线索，不用于正面证据、Books 或无遗漏断言：

- Anthropic Research、Google Publications/旧 DeepMind Research、Z.ai Research、ERNIE 和 MiniMax 技术博客：§2 的原路由只得窗外捕获或无日字段的聚合原件。仅在取得相应机构可按北京 02-06 检查的官方目录或具名、可核公开日的原始资料时重开对应来源。
- FAIR Publications：两个同期回放重复十卡，仅在得到同窗实际不同的后续分页或具名原件时重开。卡片中的 Meta 文本图像质量条目已由 01 月出版商原件排除，不重计。
- DeepSeek 只返回会话检查，Moonshot 公共组织接口 403、新博客只有晚近日。仅当取得可区别项目与域名的官方公开时间边界，或本窗具名原始发布时定点补查。腾讯混元保持用户暂停，只在明确授权后重开。
- DataCite 标题主题请求超时，没有全键词覆盖。只在同一注册窗口的具名查询响应或直接公告带来实际日期/身份冲突时重开受影响项；arXiv 归属仍由现有原榜决定。

## 6. 复核

复核者：本对话协调者（非本日报告或书段作者）

结论：通过

[日级独立回执](../_sources/daily-20230207/FINAL_INDEPENDENT.md)覆盖同期原榜与有界筛选、8 项确版证据和 Books、分层抽检及重要更版排除、来源缺口及重开条件。独立复核指出漏筛四项和 DEPS 调用的 token 上限，已补入实际正文并复核。两处书稿分别由 [Ch29 ILD POST](../_sources/daily-20230207/ILD_POST_INDEPENDENT.md)和 [Ch13 Fourier POST](../_sources/daily-20230207/FOURIER_POST_INDEPENDENT.md)读回通过；不将机构档案保留项当作成功覆盖。
