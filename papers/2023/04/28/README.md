# Daily Research — 2023-04-28

**规范：** V3
**窗口：** 2023-04-27 ～ 2023-04-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:46:00+08:00

## 1. 结论

六项确版证据及一项 LMQL 重要修订通过整日独立复核。画质变好不一定提高同一规划接口下的模拟控制成功率；同类 ViT 的冻结分类、密集定位和微调后读出也不能互相代替。Ch25 和 Ch5 两处增量均已整合并通过独立写后验收。ACT 的同核心正文已在窗外公开，本窗不重收。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)原 1492 条，当窗无项；[Research 04:02:28Z](https://web.archive.org/web/20230427040228id_/https://openai.com/research)实得 20 个正文链接，最新 03-17。 | 已检查 | News 日切片及 Research 晨间快照，不代表出版通道全覆盖。 |
| SRC-ANTHROPIC | [Research 05:20:17Z](https://web.archive.org/web/20230427052017id_/https://www.anthropic.com/research)200 实体，16 条去重正文链接，剔除旧精选后最新 03-16。 | 已检查 | 晨间快照，不代闭窗档。 |
| SRC-GOOGLE-AI | [当窗 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-26T16%3A00%3A00Z&published-max=2023-04-27T16%3A00%3A00Z&max-results=50)一条范围外；另读 [DeepMind ICLR 预告](https://deepmind.google/blog/deepminds-latest-research-at-iclr-2023/)并与具名旧论文定点对照。 | 受阻 | 预告与博客切片已核，论文历史目录未恢复。 |
| SRC-META-AI | FAIR 论文目录精确 CDX 200/空。 | 受阻 | 缺可读当窗模型、训练原件。 |
| SRC-QWEN | [官方项目](https://qwenlm.github.io/)精确 CDX 200/空。 | 受阻 | 缺可读历史原页。 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/)精确 CDX 200/空。 | 受阻 | 缺可读历史原页。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)精确 CDX 200/空。 | 受阻 | 非机构零发布断言。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查。 | 受阻 | 只在明确解除后重开。 |
| SRC-ZAI | [ChatGLM-6B 主支原查询](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-26T16%3A00%3A00Z&until=2023-04-27T15%3A59%3A59Z&per_page=100)三条；训练示例长度、历史数据字段和文档合并，无配套确版权重或实验。 | 受阻 | 仅主支，旧 Research 正文未恢复。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)论文 US/CN 为 11/0、博客 US/CN 为 0/0，均无续页；按原 PublishDate 裁本窗无项。 | 已检查 | 限现有目录。 |
| SRC-BAIDU-ERNIE | [ERNIE develop 当窗 REST](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-26T16%3A00%3A00Z&until=2023-04-27T15%3A59%3A59Z&per_page=100)200/空；旧技术博客精确 CDX 200/空。 | 受阻 | 缺博客和具名模型原件。 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 原披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首代公开在 2025-04。 | 不适用 | 仅指 MiMo。 |
| SRC-MINIMAX | 技术博客精确 CDX 200/空。 | 受阻 | 未恢复当窗原件。 |
| SRC-ARXIV | [04-27 10:31:33Z 官方原榜](https://web.archive.org/web/20230427103133id_/https://arxiv.org/list/cs/new)，New 291/Cross 29/Replacements 187。按 12 类模型、训练/推理、多模态、检索/Agent 的语义切片，定点核 Replacements 和跨源早稿。 | 已检查 | 507 是原始主位置数，非全文审查数；单 DOI 登记不代公告。 |
| 表外：[ICLR 2023](https://iclr.cc/Conferences/2023) | 04-27 预告指向 05-01～05 会期；定点核 [Algorithm Distillation exact v1](https://arxiv.org/abs/2210.14215v1)及[同 DOI 2022 年登记](https://api.datacite.org/dois/10.48550/arxiv.2210.14215)，已窗外先出。 | 已检查 | OpenReview 重取为验证页；未穷举全会，不以预告当整批材料首发。 |

[实际日期、检查端点、旧稿和具名排除](../_sources/daily-20230428/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [VP²](https://arxiv.org/abs/2304.13723v1) | 2023-04-27 | 固定模拟控制消费端，发现画质与任务结果可反序；3+2+3=8 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#条件与支持域先判定预测在回答什么)，独立 POST 通过，见 §6。 |
| [Generative Relevance Feedback](https://arxiv.org/abs/2304.13157v1) | 2023-04-27 | 用生成长文本提供扩词候选，与依赖初检反馈比较；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#词面扩展要说明发生在文档侧查询侧还是用户建议侧)要求标明扩展输入、索引消费者与独立事实核验。 |
| [Objectives Matter](https://arxiv.org/abs/2304.13089v1) | 2023-04-27 | 区分冻结全局探针、密集读出和微调的反序；2+2+3=7 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#用独立读出检查几何任务与消费者)，独立 POST 通过，见 §6。 |
| [SCM](https://arxiv.org/abs/2304.13343v1) | 2023-04-27 | 外部记忆保留、检索必要性与是否压缩分开；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md#写入时保留-lossless-source读取时再构造-derived-memory)已有可回原件、受预算读出及派生摘要的分工。 |
| [CBR-ApSQL](https://arxiv.org/abs/2304.13301v1) | 2023-04-27 | 良性查询场景对照案例骨架与目标 schema 回退；2+2+2=6 | 标准完成 | 仅报告：特定 Spider 切片，执行失败触发不保证语义正确或授权。 |
| [免训位置控制](https://arxiv.org/abs/2304.13427v1) | 2023-04-27 | 给冻结模型的词—区域注意力加软偏好与区外抑制，检测和图质分开；2+1+2=5 | 标准完成 | 仅报告：特定 COCO 筛选、检测器和权重，不推广为位置真值或一般多目标约束。 |
| [LMQL v2](https://arxiv.org/abs/2212.06094v2) | 2023-04-27 | 新增有限远程模型比较与代码规模口径；重要修订，不重复评分 | 深入完成 | 仅报告：API 集成与本地 logits 的能力不同，不沿用其他表的成本下降。 |

## 4. 证据与知识整合

### [VP²](https://arxiv.org/abs/2304.13723v1)

v1 §3 Table 1 用同模型家族施加 MSE 及附加 LPIPS，§4.2 用规定 MPPI、2 个上下文帧预测 10 帧、每步重规划，模拟器终态判成功；不拿预测视频本身给成功标签。FitVid 在 robosuite pushing 的 MSE→LPIPS 权重 10，FVD 30.7→24.3 而成功 65%→35%；同一任务权重 1 为 18.0/67%，RoboDesk upright block 的基线与权重 10 则是 FVD 20.5→7.3、成功 50%→83%，不说画质永远无用。§6 的集成不确定性在三个任务有提升、持平和反退，朴素计算随模型数增长；Table 2 只测 Titan RTX、200 样本、10 帧的前向，不是全规划 latency。书稿只采用受限的图质与闭环结果反序。

### [Generative Relevance Feedback](https://arxiv.org/abs/2304.13157v1)

v1 §§3–5：text-davinci-002 生成词表、摘要或拟文档，扩展模型与原查询词权重插值，仍执行 BM25 相同索引；多数长格式较短格式更有益，但长度与内容/语域共变。Table 2 在 CODEC 的 BM25+RM3→GRF nDCG@10 0.326→0.405、R@1k 0.816→0.830，DL-19 nDCG@10 0.620 仍低于 TCT+PRF 的 0.670。调优框架可对照，不是等 API 调用/词数成本；生成段只帮助召回，事实须回读原证。Ch76 已保这两种证据身份及改写面。

### [Objectives Matter](https://arxiv.org/abs/2304.13089v1)

v1 §3/Table 1，在冻结 ViT 的 ImageNet 上，MAE 末层 CLS 线性 67.73%，加入所有层 70.12%；DINO 末层 77.78%，加入所有层反为 77.24%。Table 2 冻结 ViTDet/Mask R-CNN，MAE vs MoCo-V3 检测 AP-small 18.69/15.49，但 AP-large 39.93/40.21，DINO 去 multi-crop 后也改变比较；Appendix Table A6 对原多裁剪 DINO 有反侧。§3.3 微调使信息在末层更易线性读出，训练 backbone 的 Table A7 不等冻结比较；原预训目标、数据增强、预算、层/探针及修改权限须同行，不能因为相似性 CKA 或一个末层分就断言信息丢失、唯一机制或各目标恒定排序。拟补[读出和目标之间的取舍](../_sources/daily-20230428/BOOKS_PRE.md)。

### [SCM](https://arxiv.org/abs/2304.13343v1)

v1 §3 保存原互动及 embedding、上一轮 flash 和本轮激活集合；控制器先问有没有必要读历史，再按相关性／最近性检索，并可再决定只读摘要。§4 的 100+ 轮兴趣召回与长文汇总是手工案例；主要比较 text-davinci-003 加 SCM 与 ChatGPT-Turbo，不固定基座，也未报等调用字节、检索误漏和跨任务覆盖。实际多轮模型判断、向量查询和摘要成本未被“可长期归档”消除，不从一个案例认定无限有效上下文、隐私或时延。

### [CBR-ApSQL](https://arxiv.org/abs/2304.13301v1)

v1 §§3–4 为获授权的普通只读数据库任务：去掉问题中领域特定词的表面影响以找相似结构案例，生成前再读目标 schema；窄 schema 初次生成无法执行/报错则允许用完整范围重试，与 DIN-SQL 的任务分支不同。Table 2 在 Spider-DK 的 random/cosine/Euclidean SDRE/Hyperbolic SDRE EX 59.4/56.8/71.3/74.2；Fig. 2 另拆有无检索、完整/缩小/回退。能执行不等于所求语义正确，静态测试套件和 EX 要分开；索引、候选文本以及二次调用都应计费，不从 fallback 扩实际访问权限。

### [免训位置控制](https://arxiv.org/abs/2304.13427v1)

v1 §3.3 对冻结扩散模型的指定词在区域内加中心更强的软 bias，区外压其 cross-attention，不取消该模型其他生成路径。§4 在 6000 份 512² COCO 筛选样本中各 3000 个一/二目标，同检测器依据类与框给 IoU/成功率，FID 独立报。Table 1 相对 Stable 0.19 / 12.14% / 20.78，权重 0.2 到 0.27 / 22.31% / 21.35，表中另有 0.15 配置 FID 20.40 但控制分较低；Table 2 小目标全体成功仅 2.95%。软注意力引导与已生成像素不是同一变量，检测器偏差、对象未检出和边缘/小目标单独验，人审与生成预算仍在。

### [LMQL v2](https://arxiv.org/abs/2212.06094v2)

与[v1](https://arxiv.org/html/2212.06094v1#S6)逐段比较：v2 §6.1 加有限 `text-davinci-003` 远程适配的同 API 对照，Odd One Out 标准/LMQL 都 42.86%，Date Understanding 85.29%/86.10%。Table 3 的 decoder 调用和估计费用属于 GPT-J-6B / OPT-30B；Table 4 是对功能实现行数的计数，不能由行数或远端两项准确率推出自动可访问 logits、同约束算子、远程省费或任意提供商可移植。

代表排除和更早来源见[原始记录](../_sources/daily-20230428/DISCOVERY.md)。ACT [03-27 第二份作者 PDF](https://web.archive.org/web/20230327171724id_/https://tonyzhaozh.github.io/aloha/aloha.pdf)已有与当窗 v1 共用的 action chunk 与六实机结果；本窗 arXiv 收录不构成同正文首出。HiQ 不以通用追踪示例证明真实 serving 改进；现实部分观测世界模型的 v2 未加入可配平闭环对照；官方撤回版本不入证据和 Books。

## 5. 缺口与下一步

- 本窗无可执行待办。Ch25、Ch5 两段的写前及实际写后复核均已通过，两处写入位置已释放。
- **本窗终态保留项：** 未恢复的日级论文/机构档以及上述预告不能落实到本窗制品的部分，不用于正面证据、Books 或无遗漏断言。取得具名同窗官方发布、原始日档或实质版本证据后定点重开，不重扫整个 ICLR；Hunyuan 仅用户明确解除暂停后重开。

## 6. 复核

复核者：主协调（非本日报作者及书稿写入者）

结论：通过

[整日独立回执](../_sources/daily-20230428/FINAL_INDEPENDENT.md)实核原榜限定主题、六项确版、LMQL 修订、具名排除和 §5 隔离，并读回 Ch25 与 Ch5 的实际段落和前后文。未把原始列表或全会议当作逐篇审阅范围。V3 报告校验通过。
