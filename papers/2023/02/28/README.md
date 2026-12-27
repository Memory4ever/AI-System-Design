# Daily Research — 2023-02-28

**规范：** V3
**窗口：** 2023-02-27 ～ 2023-02-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:17:19+08:00

## 1. 结论

实际 Mon 27 Feb 原榜的有界主题切片确认 11 个家族并已独立验收：8 个新稿、3 个实质更版；7 项标准、4 项深入（含 SoundDesc 与 3 更版）。最值得保留的是评测拆分、共享前向质量代价，以及更版对冻结训练预算、知识路由和视觉推理硬件口径的修正。Books 2 项已有覆盖、9 项仅报告，无改书。机构目录及 F-VLM 原会版文档限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [现有 News RSS](https://openai.com/news/rss.xml) 1492 条按 pubDate 裁零 | 已检查 | 不是同期全历史 Research |
| SRC-ANTHROPIC | Availability 近邻 [03-09 研究目录](https://web.archive.org/web/20230309171557id_/https://www.anthropic.com/research)在窗外；精确 CDX 此轮 TLS | 受阻 | 缺同期题录或具名原发 |
| SRC-GOOGLE-AI | [当窗 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-02-26T16%3A00%3A00Z&published-max=2023-02-27T16%3A00%3A00Z&max-results=50)为空；Google Pubs/DeepMind 近邻超时 | 受阻 | 两目录需同期原件或具名原发日期 |
| SRC-META-AI | Newsroom UTC 窗口一条治理公告非模型机制；[FAIR 邻近位置](https://web.archive.org/web/20230228055731/https://research.facebook.com/publications/)为 02-28 05:57Z、在窗外 | 受阻 | 缺本窗 FAIR 目录或具名原发 |
| SRC-QWEN | [官方具名发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)窗后 04-11 | 不适用 | 仅通义千问路线 |
| SRC-DEEPSEEK | 官网 Research 同期精确 CDX 实返空 | 受阻 | 缺可读日目录或具名原发 |
| SRC-MOONSHOT | Kimi Blog 精确 CDX 空，[上海 Moonshot 披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)显示具名线路窗后 | 不适用 | 不外推前身、团队成员早期活动 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，未访问 | 受阻 | 解除暂停才重开 |
| SRC-ZAI | [GLM-130B 具名分支](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-26T16%3A00%3A00Z&until=2023-02-27T15%3A59%3A59Z)实返空，Research 精确 CDX 空 | 受阻 | 当前和单分支都未覆盖本日研究发布 |
| SRC-BYTEDANCE-SEED | [英语目录](https://seed.bytedance.com/en/public_papers) 2023 年接口回填 11 条，日期标签在 02-20 与 05-25 之间无本窗记录 | 已检查 | 只限当前接口标签 |
| SRC-BAIDU-ERNIE | [ERNIE develop 具名分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-26T16%3A00%3A00Z&until=2023-02-27T15%3A59%3A59Z)实返空，原 Blog CDX TLS | 受阻 | 缺当窗发布题录；单分支不是全文首公开 |
| SRC-XIAOMI-MIMO | [发行人报告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首发开源 MiMo 推理模型约 2025 年 4 月 | 不适用 | 仅 MiMo |
| SRC-MINIMAX | [官方中文 Blog](https://www.minimaxi.com/blog)精确 CDX TLS，未得本窗当时原件 | 受阻 | 缺当窗目录或具名技术发布 |
| SRC-ARXIV | [实际 Mon 27 Feb 原榜](https://web.archive.org/web/20230227231226/https://arxiv.org/list/cs/new) New #1–206、Cross #207–248、Replace #249–422；按专题及具名更版收窄 | 已检查 | 422 为宽榜行，不是逐篇审阅数；登记只作补证 |

查询、原件和实际停止点见[发现记录](../_sources/daily-20230228/DISCOVERY.md#公告与机构入口)。

## 3. 候选与判断

[分层排除](../_sources/daily-20230228/DISCOVERY.md)和[本日独立准入及更版](../_sources/daily-20230228/ADMISSION_COORDINATOR.md)。据实际榜头归属 02-27，不按回放抓取日换窗。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SoundDesc split audit](https://arxiv.org/html/2302.12258v1) | 2023-02-27 | 重复与同采集组污染检索拆分；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 数据血缘与分组留出](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [Dynamic-TempLAMA](https://arxiv.org/html/2302.12297v1) | 2023-02-27 | 按事实变化和读出方式拆分时序评估；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 重复开放评估](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#open-world-evaluation-必须重复发生而不是一次验收) |
| [MUX-PLMs](https://arxiv.org/html/2302.12441v1) | 2023-02-27 | 编码叠加共享前向，再按输入身份读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：编码器多路负载，非生成服务 batch 或隔离机制 |
| [Latent Directions in Diffusion Models](https://arxiv.org/html/2302.12469v1) | 2023-02-27 | 用中间特征的局部度量取得编辑方向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定层/时刻的局部方向与度量 |
| [Joint Vision-Language-Action Modeling](https://arxiv.org/html/2302.12610v1) | 2023-02-27 | 共享空间和语言表示比较目标理解与候选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通台架仿真，不给物理执行或安全保证 |
| [Modulating Pretrained Diffusion Models](https://arxiv.org/html/2302.12764v1) | 2023-02-27 | 附加条件模块改写冻结去噪器的噪声预测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：额外条件读出与生成取舍，非免成本通用控制 |
| [LLM-Augmenter](https://arxiv.org/html/2302.12813v1) | 2023-02-27 | 为普通问答/对话分开外部证据、生成及反馈；2 + 2 + 1 = 5 | 标准完成 | 仅报告：具名普通问答与对话协议，不引申工具自主执行 |
| [Automate-CoT](https://arxiv.org/html/2302.12822v1) | 2023-02-27 | 外部答案过滤、示例池与组合选择分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：答案条件下的示例筛选实验 |
| [F-VLM v2](https://arxiv.org/html/2209.15639v2) | 2023-02-27 | 重要修订，Replace #328：新增短训练日程与词表交叠对照；不重复评分 | 深入完成 | 仅报告：冻结 backbone 的特定日程/词表与评价差额 |
| [Knowledge-in-Context v2](https://arxiv.org/html/2210.16433v2) | 2023-02-27 | 重要修订，Replace #336：新增知识来源与选择器拆项；不重复评分 | 深入完成 | 仅报告：该基座、模板与任务的对照，不改知识或路由通用机制 |
| [Dynamic ViT v2](https://arxiv.org/html/2212.02687v2) | 2023-02-27 | 重要修订，Replace #352：GPU 测量口径与模型化调度/资源权衡实质变化；不重复评分 | 深入完成 | 仅报告：特定编译映射与加速器设计空间，非实机横评 |

## 4. 证据与知识整合

### [SoundDesc split audit](https://arxiv.org/html/2302.12258v1)

§3 表 1 固定 CE 模型与原测试集，原训练 R@1 31.3±0.3，移除重复关联训练样本后 26.6±0.6，同数量随机删三组为 29.8–30.2；只看受影响子集时原训练 52.2、去重 21.6。§4 把同录制日期/记录者/主题再分组，缺字段不分；新划分 CE R@1 为 clean 27.3、group-filtered 20.4，两者的样本构成也改变，不能全归因于泄漏。Ch66 已区分同源模板与真正留出，暂不为音频数据集追加规则；未取得或播放音频。

### [Dynamic-TempLAMA](https://arxiv.org/html/2302.12297v1)

§3 用时间化 Wikidata 事实及 11 个同词表 RoBERTa TimeLM（2019Q4–2022Q2，按季累积 Twitter 数据）。单 token 筛掉约 95% 样本，主要保留不变事实；图 3 这种 probe 趋平，而最多五个 mask 的生成总体改善。图 4 更新切片的邻季对照形状不一，2020Q4/2021Q1 的 MLM 评分还有反侧。同年均值不是同一事实或同一输入人口，也不由读出涨跌推全部知识获得/遗忘；Ch66 已要求版本化与区分真实世界变化。

### [MUX-PLMs](https://arxiv.org/html/2302.12441v1)

§3 的多条序列先以不同向量编码叠加：一次共享模型前向，输出为各序列拆读；训练也共同适配该表示，不是沿 batch 维保持各样本独立。表 1 base 12 层/768：MUX-BERT N=2 为 2.0×吞吐且 GLUE 82.5（独立 BERT 85.4），N=10 为 9.8×而 GLUE 77.8；T-MUX N=10 是 8.4×、58.1。GLUE 均值省去 WNLI/CoLA，五 seeds；吞吐是相对于 vanilla BERT-base，不等于单次延迟、实时服务或逐 token decode。共享激活与适配成本不能由倍率免除。

### [Latent Directions in Diffusion Models](https://arxiv.org/html/2302.12469v1)

§3 在所选去噪时刻以模型中间特征的 pullback metric 构造局部方向，时刻、基点和层是读出的一部分；不是找到全局单一属性坐标。表 1 DDPM++ 在 CelebA-HQ 的所定义语义长度从 lerp 10.29±1.11、slerp 7.69±0.87 到 geodesic 5.98±0.76；这不是人评或跨时点因果。§4.4 随机方向退化、去掉归一化会过度饱和；还需方向估计与重复采样，保留个别模型的编辑诊断。

### [Joint Vision-Language-Action Modeling](https://arxiv.org/html/2302.12610v1)

只采用 §III-C 和 §IV-B 的桌面仿真对照。联合表示条件下目标理解与候选分数共享输入，不能把成功率差唯一归因某个分支。表 I 的 seen/unseen，主方案 74.3/78.7，加入 CLIP-guided loss 77.3/74.7，raw-image-grid 对照 60.7/70.7；unseen 上主方法动作数 3.98 高于 grid 3.49，成功与步骤成本不总同向。受限布置、预训练特征与评价条件不能外推真实设备。

### [Modulating Pretrained Diffusion Models](https://arxiv.org/html/2302.12764v1)

§3.2 MCM 读取含噪状态、原预测、条件和噪声时刻，对预测作逐步仿射调制，采样仍需原去噪器和小模块。§4 表 1 Mountains Seg+Sketch 的 FID 由 fine-tune 102.341 到调制 26.145，表 2 相同切片 mIoU 却由 0.331 到 0.212；两项针对不同目标。参数冻结不是行为保真，也不保证换 solver 等价、未见条件有效；另付条件配对数据和每步调制费用。

### [LLM-Augmenter](https://arxiv.org/html/2302.12813v1)

仅采用 v1 §3 普通对话。News Chat 表 1 同 BM25、取五条，反馈前/后 KF1 是 34.96/36.41，回答平均长度 46.74/54.24，BERTScore 83.46/83.33；gold 无反馈为 57.44，说明证据供给有独立瓶颈，不是把采样反馈视为事实验证。Customer Service 表 3 人评一致度仅 0.15/0.07。额外检索、评价和重试都计费，未读入新版工具、外部执行或安全承诺。

### [Automate-CoT](https://arxiv.org/html/2302.12822v1)

§3 在带已知答案的普通题上构候选，筛最终答案一致的文本，再挑上下文示范；正确答案并不核证中间理由。表 2 text-davinci-002 的 GSM8K 使用同自一致性路径为 58.2→67.8；§6.2 图 4 仅 10 个候选时不稳定胜人工，约 20 及以上才观察到收益，最大另测 150。模型采样、带标签的候选核对与组合搜索付费；不据此称免监督、解释忠实或一般预算优越。

### [F-VLM v2](https://arxiv.org/html/2209.15639v2)

对照 [v1](https://arxiv.org/html/2209.15639v1)，本次仅采用 v2 App. B 新表 10 和 App. D 新表 11，v1 同号表不是该对照。五次平均 R50x64 12 epoch/batch16/no LSJ 为 LVIS APr 31.9，而 100 epoch/batch256/LSJ 为 32.8；日程、批量和增强联动，不是各自单因素。跨集词表 COCO/Objects365 按名称为 85%/56%，计近重复后 91%/63%，削弱「都是新类」的解读，不凭覆盖率代替框级新颖性或费用结论。只定性为本次 arXiv 版增量，不重报旧机制。

### [Knowledge-in-Context v2](https://arxiv.org/html/2210.16433v2)

[v1](https://arxiv.org/html/2210.16433v1) Table 12 是其他基座比较；[v2 App. B Table 12](https://arxiv.org/html/2210.16433v2#A2.T12) 新增无知识、纯 Wiki 文本、无 selector、任务适配及无 generalist。P3 跨任务均值 KiC 55.8、无知识 50.2、纯文本 52.1，但 CB 纯文本 59.3 高于 KiC 57.5 且模板间波动很大；WSC 无 selector 63.5 也高于 62.6。知识类型、模板人口与选择成本分账，本版不授「专门路由总胜」。

### [Dynamic ViT v2](https://arxiv.org/html/2212.02687v2)

[v1 §II](https://arxiv.org/html/2212.02687v1#S2.SS2) 的 TITAN V 锁 1005 MHz，不与 v2 §II 的 A5000 曲线跨版相除；v1 已讨论 batch，不能把 batch 本身称首次出现。v2 §V-B 表 II/Figs. 10–11 新列展开的面积、周期和吞吐/面积及能耗/FLOP；同 16 PE 的 D/G，WM/AM 档改变面积 2.3→1.7 mm²，能效与周期须看模型档。§V-C 的 accelerator D 3.5ms 是 5nm 建模执行，不是出片实测；A5000 是另侧 GPU 测量，尺寸、核配置和运行约束不得合并。

原件定位、Books 及更版排除见[作者证据](../_sources/daily-20230228/EVIDENCE.md)。无 Books 写入。

## 5. 缺口与下一步

- 无内部待办。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏判断，只按所列条件重开。
- 外部隔离：Anthropic、Google Pubs/DeepMind、FAIR、DeepSeek、Z.ai Research、ERNIE 原 Blog 及 MiniMax 只接受 §2 对应的同期可读原目录或带公开日的具名原发；单分支/回填/窗外近邻不补全。Hunyuan 仅用户解除暂停后重开。
- arXiv 同窗实际原榜已取得；只核约定主题及当窗更版信号，不以宽榜或补充登记数量证明全站无遗漏。F-VLM 的原会版未实取正文，不推 v2 增量在全渠道首次公开；如有确日会版正文，仅复核该家族的差额与日期。

## 6. 复核

复核者：主线程协调者（非本日报作者）

结论：通过

[日级独立终审](../_sources/daily-20230228/FINAL_INDEPENDENT.md)核实实际公告页头、8 项新稿、3 项重要修订的确版差异及 Books 处置，并复核 Spotlight、撤回和 survey 的排除与外部限制；沿用[首批准入及更版回执](../_sources/daily-20230228/ADMISSION_COORDINATOR.md)。无 Books 写后待办；V3 结构校验通过，不代语义终审。
