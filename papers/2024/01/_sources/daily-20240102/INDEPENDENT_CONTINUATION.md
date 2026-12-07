# 2024-01-02｜补充家族和来源独立核验

复核者：主协调者（非本日报作者）。只处理北京时间 2024-01-01 日窗的 §2、我负责的现有证据、四个后加首次版和代表排除。早期来稿已见 [第一批](INDEPENDENT_FIRST.md)；同日最终验收还要合并其余论文与修订的非作者回执。

## 实际证据是否支撑正文

- [AI Content Self-Detection v1](https://arxiv.org/html/2312.17289v1) 在原榜 New #30，读完三类原始题摘及 §III–IV Tables I–II。原始体裁是文本样本，输出辨别每比较 50 机器、50 人类，Bard/ChatGPT/Claude 自归因等值反映这个平衡集，换生成方另测，各 0.63 不是开放部署准确率；正文保留机器身份不能自发证成和不作处罚依据。2 + 1 + 2 = 5，标准与仅报告合理，不记录规避做法。
- [DB-GPT v1](https://arxiv.org/html/2312.17449v1#S4.SS3) 在 New #87。§4.3 Tables 5–6 实测 Qwen/Baichuan 7B、RTX 4090、8 token 输入/输出上限 256 和 4/16/32 并发；作者报告的 22/765 ms 对应首 token、4/97 s 对应整次请求、258/10 t/s 对应所有请求总量。延时与吞吐不是同一分母或同质量检验；大差异不能单归到框架内核。旧项目的可用史与新报告的实测证据是不同事件。2 + 2 + 2 = 6，正文只采用局部对照，Books 不新增通用选型。
- [Olapa-MCoT v1](https://arxiv.org/pdf/2312.17535v1) 在 New #128。§3.2 的投影相似度与完整策略 KL 不等效；§4.2 Tables 5–6 的三个配置峰值来自不同步数，邻近五 checkpoint 不是独立训练重复。Table 7 的错题回灌同时改变样本构成和权重，不能归因于一个旋钮。1 + 2 + 2 = 5，中文数学小对照仅报告，不改通用策略目标。
- [K-PERM v1](https://arxiv.org/pdf/2312.17748v1) 在 New #196。§3–4.3/Table 1 同检索加全量、预测、真值画像的 ROUGE-L 顺序 31.18/33.47/37.95；真值行诊断数据选择误差，不是现实可用召回。训练/测试构造谱系及盲评的覆盖小、效果不等版权限或长期记忆，且另行其他模型比较参数不同。2 + 2 + 2 = 6，局部采用，不改 Ch77 的画像与事实证据约束。
- 回读 §3–4 第一批已核机制与具体界线：FastConformer 正确区分有界 look-ahead、可复用激活与不含 network inference 的 EIL；PanGu 的 1B 同表对照和 7B 跨系统比较分开；Gemini §4.5 错误条件比例未等同无条件率；Long-Term Conditional Memory 的有用性不是统一替代原事件；GitAgent、Sentinel、watermark 的结果保持在合法聚合和限定测试中；3VL 不掩盖平均 zero-shot 的反侧。此组处置符合现有书稿，不需要写后校验不存在的 Books diff。

## 来源与代表排除

- 逐行核 [作者续核](CONTINUATION.md#每日机构入口和停止位置) 各日来源的实际停止和搜不到的日期/实体。OpenAI 早窗研究索引与 RSS 有范围证据；Anthropic 按 12-19 公告技术描述与 01-01 生效分开，近邻原档没有第二份技术稿；Google/DeepMind 月刊和出版子集过日界而不代全站；Meta 精选、Moonshot 产品和 MiniMax 现代 API 边界分开；Qwen 旧年度分页与实际默认分支截面不等全机构；确认 DeepSeek 早权重与技术论文区分。混元仍未访问，小米仅 MiMo 来源不适用。Seed 官页公共头 `x-tt-locale: US`，2024 论文 0/20/40 有 19/18/10 题，与 total=52 不相等；两个语言博客也仅保实际可读。
- 补查 [千帆正式产品变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 2024 年 1 月节已读到 01-04 首项，未见 01-01 产品变更；这不能填百度技术论文/旧 Blog 缺口。还需在报告 §5 明确保留 Google 非博客/非精选总库及 Seed 差额，如对应覆盖行继续受阻。
- 在原 [CS 榜](https://web.archive.org/web/20240101150358id_/https://arxiv.org/list/cs/new)独立查 New 中四项的位置，定点分层查科学应用范围外、程序/体系结构无系统增量、旧材料与机构小步变更。`2312.17256` 是两个现有产品的文化价值题归类，无法据此归因模型设计；`2312.17355` 材料无大模型运行场景；`2312.17508` 与先期 [ISCA 正文](https://www.isca-archive.org/interspeech_2023/chen23_interspeech.html)重合，不把 Cross 等于首发。ChatGLM3 #677 为合并已有示例支持的代码组织更动，不是新算法或模型发布。其他早期样本见 [第一批](INDEPENDENT_FIRST.md)，未声称检查全部 348 条全文。
- SPLiCe 定点查到 [OpenReview 官方索引 PDF](https://openreview.net/pdf?id=PN0SuVRMxa#page=1)可读片段与 ICLR 2024 匿名同名稿，内容含 §4 的 OpenLLaMA 3B 与附录 I 的 7B，不能用比当前可见稿更小的假设认定 arXiv v1 独有证据。[ICLR 2024 开放政策](https://iclr.cc/Conferences/2024/CallForPapers)给会议流程范围，但不绑定该 PDF 的逐版公开读权限；[forum](https://openreview.net/forum?id=PN0SuVRMxa)仍要求浏览器验证，不能绕过或以当前索引代替历史公开日。已有充分理由隔离，待有可核日期/版本的原始记录才只重开此材料，暂不入 Books。
