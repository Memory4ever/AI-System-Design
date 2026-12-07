# 2024-01-02 Daily 首批发现

作者工作记录，待非作者准入校准。来源窗为北京时间 2024-01-01，对应 UTC `[2023-12-31T16:00:00Z, 2024-01-01T16:00:00Z)`；执行时间 2026-12-03 13:09–13:12 +08:00。

## arXiv 原榜

- [CDX exact /list/cs/new](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231230&to=20240103&output=json&filter=statuscode:200) 用于定位换榜，不以快照抓取时间冒充公告时间。[00:59:57Z](https://web.archive.org/web/20240101005957id_/https://arxiv.org/list/cs/new) 和 [01:13:47Z](https://web.archive.org/web/20240101011347id_/https://arxiv.org/list/cs/new) 内页仍列 Fri 29 Dec，均为 413 New、70 Cross、271 Replace，754 唯一身份。[02:06:43Z](https://web.archive.org/web/20240101020643id_/https://arxiv.org/list/cs/new) 和 [15:03:58Z](https://web.archive.org/web/20240101150358id_/https://arxiv.org/list/cs/new) 内页列 Mon 1 Jan；三栏 196、21、131，348 个唯一 ID。两份目标原件均 HTTP 200、692761 bytes，SHA-256 `2f42ae0110765424dcc4c50c351c5a5c73eb75929b2f19ed14cd60ec18a7cb08`。换榜落在窗口内；23 年 ID 字首不是报告归属日。未使用 Catchup。
- [01:34:29Z](https://web.archive.org/web/20240101013429id_/https://arxiv.org/list/cs/new) 已出现 Mon 1 Jan；三栏 ID 顺序与 02:06:43Z 版本相等，原件 SHA-256 `005fe39d6bb0afda6021935633ef7f5caf55d4f22ae8301f6af95e18fb9d7d14`。共享缓存对应的 [05:21:07Z](https://web.archive.org/web/20240101052107id_/https://arxiv.org/list/cs/new) 本地复算为 196/21/131、348 唯一身份，并与 02:06/15:03 两份同哈希。
- [DataCite `arxiv.content` 交叉登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-12-31T16:00:00Z%20TO%202024-01-01T15:59:59Z%5D&page%5Bsize%5D=2) 返回 498 条全学科登记（查询上界精确到秒，非当日榜条数）。样本 `2312.17500` registered `2024-01-01T02:02:38Z`，`2312.17720` `2024-01-01T02:07:57Z`，二者为 `findable`，与当窗已发生换榜相容。不作论文清单或覆盖证明。
- 解析三栏 `dt/dd` 的 ID、分类、标题和榜载摘要，按所列 12 个分类及其交叉身份查模型架构与训练、模态生成/流式计算、工具与状态、评价、部署与检索等同义题目。机器标题筛选直达末项，人工读相关/含糊题目及摘要；未结束去重和主题补查，不把 348 条变成全文审阅队列。New 的以下拟入选和边界项已读完整榜载摘要；Replace 不载摘要，不能将当前摘要或题目当作本次修订内容。

## 首批准入请求

下列是待校准、待精确版本和必要首公开查证的拟入选命题，不是已审阅候选表。聚合防御不保存攻击构造、不运行外部代码。

| 身份 | 原约束 → 实际贡献线索 → 要核的设计判断 |
| --- | --- |
| [2312.17257](https://arxiv.org/abs/2312.17257v1) | 检索对话流水不区分可复用条件 → 结构化 conditional memory → 何时复用经历而不把它当无条件事实。 |
| [2312.17276](https://arxiv.org/abs/2312.17276v1) | 堆参数增长计算 → 补充分支非线性和 shortcut → 等数据与训练下，结构变化是否真能改变质量/推理开销取舍。 |
| [2312.17279](https://arxiv.org/abs/2312.17279v1) | 缓冲式流式编码易重复计算并有训练/推理上下文差 → 限制前后文并复用激活 → 固定声学时延下能否不重算重叠块。 |
| [2312.17294](https://arxiv.org/abs/2312.17294v1) | 静态工具表不能覆盖长尾需求 → 仓库发现与接入被拆成阶段 → 新工具接入成本和人工/权限边界是否明确；只审合法任务及聚合结果。 |
| [2312.17295](https://arxiv.org/abs/2312.17295v1) | 水印可检测性和生成质量有代价 → 计算一类水印的 Pareto 前沿 → 不应仅以单个默认参数点比较。 |
| [2312.17342](https://arxiv.org/abs/2312.17342v1) | 服务端接触用户文本 → tokenizer 和 embedding 适配后做任务微调 → 区分输入表示变换、下游效用与真实隐私保证；不采攻击路径。 |
| [2312.17345](https://arxiv.org/abs/2312.17345v1) | 全句对齐弱化对象/属性/关系组合 → 文本树提供细粒度对照及 anchor → 组合辨别是否来自训练结构或推理时改写。 |
| [2312.17476](https://arxiv.org/abs/2312.17476v1) | 单一 prompt 下测探索策略可能测到协议 → 复测 prompt/温度后改变旧判断 → 能力评价须测试协议敏感性。 |
| [2312.17484](https://arxiv.org/abs/2312.17484v1) | 单方向或单位置真值探针限制干预 → 正交多探针与多位置学习 → probe 性能和生成事实性是否真的可以归因。 |
| [2312.17493](https://arxiv.org/abs/2312.17493v1) | 联邦传参成本及记录隐私 → 低秩更新配合加噪 → 分开核通信、效用、隐私口径。 |
| [2312.17515](https://arxiv.org/abs/2312.17515v1) | 固定搭档协议掩盖对陌生搭档适配 → 语言游戏中显式记忆与规则推理 → 核对合作增量与仅玩特定游戏的边界。 |
| [2312.17532](https://arxiv.org/abs/2312.17532v1) | 数值答案可能忽视单位可比性 → 数据与评价显式拆量纲 → 核对新增评测能否分开数值计算与单位推理。 |
| [2312.17543](https://arxiv.org/abs/2312.17543v1) | 生成式通用模型覆盖面大但专用分类未必需要解码 → 多任务判别式 NLI 分类 → 比较能力/成本边界，先核是否只是既有 NLI recipe 的规模变化。 |
| [2312.17649](https://arxiv.org/abs/2312.17649v1) | cross-encoder 长文档重排 attention 贵 → 比较非对称边和不同稀疏窗口 → passage/document 的质量与资源约束分开判断。 |
| [2312.17673](https://arxiv.org/abs/2312.17673v1) | 通用指令客户端也可能解释不可信输入 → 对不具通用指令行为的基座做单一任务训练 → 仅核六任务合法防御聚合与部署局限，不复现攻击或保留操作细节，不主张通用安全。 |

## 代表性初排与续核

- 范围外：`2312.17251` 钢材显微图分割与 `2312.17553` 医学图像应用；仅应用现有学习机制、无项目主线增量。`2312.17353` 与一个攻击生成主张绑定，按用户/安全约束隔离，不复现、不采用。
- 贡献不够（已读榜载完整摘要）：`2312.17259` 中央 Hub/Episodic Buffer 是概念性蓝图，未给能改变实现选择的编码、优先级或检索协议；`2312.17653` 游戏角色架构组合虽相关，榜载摘要未识别记忆与反馈模块对照或可迁移的动作契约；`2312.17661` 11 个文本和 1 个跨模态既有测试集的模型对照，暂无新评估隔离条件。三项需非作者抽样校准；后两项可定点读实验协议确认是否有可反驳证据。
- Replace 需要独立核版本：`2310.00426` PixArt、`2312.10997` RAG survey、`2312.12450` Can It Edit、`2312.15166` SOLAR、`2312.17044` length extrapolation survey，以及同类设计变动线索。仅列榜不能定重要修订；检查所配版本和实质差分。Cross 需核同日首公开还是已公开转列。其他主题命中与机构目录待补，不能由本记录推为零。

已读上述五个 arXiv 版本史，与榜合用定位本次待比稿：PixArt v3（提交 UTC 12-29 16:42:08）、RAG survey v2（12-29 18:25:00）、Can It Edit v3（12-29 00:03:53）、SOLAR v2（12-29 01:51:29）、位置外推综述 v2（12-29 02:29:17）。提交时间不是本日公告时间；对科学内容的差分判断尚未完成。

## OpenAI 同期目录

复用主会话缓存的原件而非其前窗结论。[2023-12-31T21:04:22Z Research](https://web.archive.org/web/20231231210422id_/https://openai.com/research/) 换算 BJT 2024-01-01T05:04:22+08:00。归档正文实读 334384 bytes，SHA-256 `1daa638b2853bbcbc9c3493bd73b6166bd228d648d3c9208608e636881dea031`。可见最靠前的有日期的研究卡为 [Weak-to-strong generalization](https://openai.com/index/weak-to-strong-generalization/) 与 [Practices for Governing Agentic AI Systems](https://openai.com/index/practices-for-governing-agentic-ai-systems/)，页面均标 Dec 14, 2023；本窗出现的旧发现入口不是本窗研究事件。[News RSS](https://openai.com/news/rss.xml) 按 XML item 的 pubDate 转 BJT 检查，12-14 后下一项为 01-04，01-01 0 条。未基于旧词条技术内容或晨间快照推全天没有其他来源。未见支持本日新增候选条。

## Cross 补查与复核入口

从首项 `2110.11144` 至末项 `2312.17675` 核 21 条标题/分类及六个含糊条的完整摘要。`2110.11144` 是声事件半监督分类方法，特有语音叠加增强及 teacher–student 一致性未给 foundation/audio 概念分离；旧 ID 也不作重发依据。`2312.17255` 的 LLM 缩写为 learnable loss mixup，不是语言模型方法；`2312.16341` 是 contextual bandit 联邦回归框架，摘要所证非 LLM 训练、服务或 rollout，不能借低层类比升格；`2312.17420` 的高斯混合滤波器一致性不是模型驱动 Map/World State 的结论；`2312.17579` 属医疗热影像分类。`2312.17508` 有实例级声线转换的因子保持机制，理应局部核它是否改变 `MULTIMODAL-REPRESENTATION` 的内容/表达分离条件，不能只因分类和应用窄直接排。定点续查精确 v1 与先前同稿线索，未宣称 Cross 无相关材料。

[首八项与初排](INDEPENDENT_FIRST.md)、[后七项与 PixArt](INDEPENDENT_SECOND.md)均是非作者准入校准（PixArt 另有精确比较），不代全日验收。[作者证据 §4](../../02/README.md#4-证据与知识整合) 已有 13 个 New 家族和一项重要修订。另 `2312.17279` 作者目录疑似较早日期、`2312.17543` 旧卡重复及 `2312.17476` ACL 先公开由[正式稿 §5](../../02/README.md#5-缺口与下一步)单独处置。
