# 2026-08-28 Daily：08-27 增量补查依据

执行日：2026-11-21，北京时间。只查 2026-08-27 完整自然日的新增事件。原 39 项、滚动窗及有效证据见[补查前原稿](baseline-before-supplement-20260828.md)，未重筛原候选。源页入口、名单构成和数量以[发现记录](DISCOVERY_20261121.md)为准；本文只补充对实际信号的筛选、停点与证据边界。

## 机构入口：实际日期切片与排除

| 来源 | 停止位置、身份或原因 |
| --- | --- |
| SRC-OPENAI | 重用官方 RSS 1,421 条的目标日切片；两条分别是教育用法研究和区域业务，未改变模型或系统。与发现记录同一依据，未重抓全年。 |
| SRC-ANTHROPIC | 官方 Research 与 [News 日期段](https://www.anthropic.com/news?s=08)的 08-31／08-27／08-25。08-27 MHS 是限量科学/工业硬件 research preview 公开说明，不是公开的通用标准本体；科学应用暂缓，未读取其工作流、设备集成或受限附件。另一个面向科学家的公告是计划额度，不是技术事件。 |
| SRC-GOOGLE-AI | 复用 DeepMind 官方 RSS：双盲评测 `2026-08-27 20:59:16 +08:00`，Transcribe `2026-08-27 01:01:00 +08:00`，Omni 1.1 Flash `2026-08-28 00:11:32 +08:00` 不入本窗。Google Research 只核 [Earth AI](https://research.google/blog/planetary-prediction-engine-automating-global-models-via-earth-ai/) 的身份与范围，领域建模暂缓。双盲技术报告图 1 和 §3.1 对允许输出的口径不同（示例聚合 vs 授权评方可解密输出），§4 明确双方代码检查和证明签验的信任限制。本次未公开可核得分或可比开销，未加载题目或运行用例。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) / [Blog 页 2](https://ai.meta.com/blog/?page=2) 可读边界回到 07-27；域内以 `"August 27, 2026"` 加模型／训练／研究主题补检，仅断言未得可核本日材料，不称目录覆盖完整。 |
| SRC-QWEN | 模型目录可见日期字段跨 08-26 至 09-03；npm 原 `time` 边界 `0.22.2=2026-08-26T12:55:44.532Z`、`0.22.2-nightly.20260828.7357136dd1=2026-08-28T03:37:30.887Z`；BJT 目标日无独立发行。[当日周回顾](https://qwenlm.github.io/qwen-code-docs/en/blog/updates/)和[上手教程](https://qwenlm.github.io/qwen-code-docs/en/blog/quickstart/)不将旧产品行为重新计作发行或本日研究。未审远端操作。 |
| SRC-DEEPSEEK | 官方官网及 API 更新目录标题从 09-10 至 08-21、08-13，未得到当窗的模型、训练、推理机制正文。未用当期产品页证明全历史发版。 |
| SRC-MOONSHOT | 平台博客的可见列表与 CLI changelog 相邻日期；Kimi CLI `0.39.0=2026-08-27T11:36:25.525Z`（BJT 19:36），`0.39.1=2026-08-28T10:01:03.520Z`。仅核快照上下文与独立超时，保留实验性质；不从次日修复推导本版本的原始授权或把快照当可继承许可。 |
| SRC-TENCENT-HUNYUAN | 动态 Research 的既有停止边界，未复访、未用新工具另行进入；仅记不可判定的历史目录缺口。 |
| SRC-ZAI | Research 排序最晚项为 08-26、前一项 08-14；Release Notes 对应 08-26、08-18，GLM-5.3-Flash 跨日不搬回。 |
| SRC-BYTEDANCE-SEED | 研究精选页与 Publications 第 1 页；08-31 发布条目后是 08-26、08-18。未深入本日外的材料。 |
| SRC-BAIDU-ERNIE | 官方博客与 Research 日期段近界 05-09 / 11-05；没有可定位为当日的技术主线信号。 |
| SRC-XIAOMI-MIMO | 官方 Paper/Blog 可显示研究日期 06-29，精确日加模型／推理主题定点补检不足以补历史目录。 |
| SRC-MINIMAX | 英文／中文 Research 原日期字段均从 08-13 跨到 10-19；Agent Tech Blog 可见历史没有达到 08-27；Code World Model 的权威正文是 arXiv 同一家族，不按模型消费方另计。 |

[Transcribe 公告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5-transcribe/)的独立 Live / Interactions 模式不是一个统一的可回放词流；[录音 API](https://aistudio.google.com/docs/transcribe)把可编辑 Smart 文本和可对齐的逐字稿分开，词级时间戳/分说话人与自定义词汇还有组合限制，[Live API](https://aistudio.google.com/docs/live-api/live-transcribe)披露回合与输出接口，但现行文档不能倒填首发全套运行合同。首发信号不足以证明新架构、训练机制或普遍 ASR 延迟边界；只保留该产品可见接口，不将受测 WER 或延迟宣传作为证据。

## arXiv：目标主题与落窗

复用 12 个分类的官方定日 Catchup；复读具名 ID 所在 New/Cross/Replacement 区和断点，不把千余混合列表变成候选或逐项审阅队列。关注主题为主线中的权重量化、生成验收、on-policy distillation、Agent 记忆、VLA 视觉读出与世界模型；其余无明确技术信号不扩扫。同一题跨分类只计 New 一次；页面正文链接可能跳到当前新版本，审阅均固定本窗 v1，不继承新版结果。仅核冻结表和近邻既有日报的精确身份；Code World Model、MA-VLA 有实际旧 Books 书稿与注记，未查到相邻现行日报候选行或其他已验日报的同一事件，本日补报告、书稿不重复。

| New 主类 | 已核目标身份（省略前缀 2608.） |
| --- | --- |
| cs.LG | 24945、25311、25643、26019 入选；25017、25936 排除 |
| cs.AI | 25329 入选；25518 排除 |
| cs.CV | 25308、25356、25927 入选 |
| cs.RO | 24959、25572、25659、25864 入选 |

以上 15 条具名 New 信号看完整题摘。排除原因：25017 唯一扎实的支持来自单个专门 PDE，通用世界模型控制验证属初步，暂不因领域预测的局部增益建立主线材料；25936 按三种已有信号调整维度组织 OPSD，不报告新实验或新的训练机制；25518 组合引擎局部反馈与人类接受来提出训练设想，未给足以比较 world-model 轨迹证据的系统性验证，不因游戏类比入选。25927 不同：有持久可执行态到代理渲染的实际实现与有限定性演示，报告明确不证明真实环境控制。

| Replacement 信号 | 定点差分与处置 |
| --- | --- |
| [2608.16287v2](https://arxiv.org/html/2608.16287v2) | 对 v1/v2 的引言和直接对照表，比值句新增，但同一核心实验与几何机制、表和设计条件未变；未见可复查的独立计时配置，不把孤立数量用作同硬件／同 SLO 推论。保留新成本提示，不重评分。 |
| [2608.09263v2](https://arxiv.org/html/2608.09263v2) | v1 已入 [08-12 Daily](../../12/README.md)。只核两版 AIME 同窗 AUC、cross-fit 与对照结论；数学分支的 0.505 及局部反退不改变既有判断，新领域实验不纳入暂缓范围。未涉其数据、问题或方法细节。 |
| [2608.14940v2](https://arxiv.org/html/2608.14940v2) | 两版结论对读限于 finality／separation、受控回放计数及十协议表 1–3。v2 增加图与计量称谓，未发现这些量尺／控制差异；更晚 v3 的提交记录不证明它在本日公告。 |
| [2608.24650v2](https://arxiv.org/html/2608.24650v2) | 与 v1 的正文／表标题文本差分为空；与 [08-26 Daily](../../26/README.md) 同家族，不重开。 |
| [2608.23720v2](https://arxiv.org/html/2608.23720v2) | 可见正文差异为项目页链接文本；New 身份属前一公告，不重计。 |

不扫描每周来源；双盲试点引用 MLCommons 保留语料不等于新 suite 或新评价规则发布；没有据此触发 MLCommons 或其他按需来源扫描。开发制品、训练和仿真实验没有由本次补查重新运行。
