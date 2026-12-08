# W13 日报复用及来源停点

本聊天独占 W13 README 与必要 `_sources`；不写 Books、索引、Learning State，不重开其它周。2025-03-30 周日汇编，窗口北京时间 2025-03-23～29，UTC `[2025-03-22T16:00Z, 2025-03-29T16:00Z)`。已逐日核标题、窗口、完成及 §6 的独立「通过」。`git show 2040758:papers/2025/weekly/2025-W13/README.md` 的 03-24～30 窗只作为名称和版本补检入口，旧日期、评分与结论不继承。

| 日报及其窗口 | 实际原件入口 | 只复用的具体边界 |
| --- | --- | --- |
| [03-24](../../../03/24/README.md) / 03-23 | [来源](../../../03/_sources/daily-20250324/SOURCES.md)、[独立](../../../03/_sources/daily-20250324/INDEPENDENT.md) | 无例行 arXiv 批不等机构零发布；一个合入家族已经日级处置。 |
| [03-25](../../../03/25/README.md) / 03-24 | [来源](../../../03/_sources/daily-20250325/SOURCES.md)、[独立](../../../03/_sources/daily-20250325/INDEPENDENT.md) | Sparse Logit Sampling 已由 Ch28 写后验收，抽样频率期望与一般有限样本自归一分开；Qwen VL-32B 是版本事实。 |
| [03-26](../../../03/26/README.md) / 03-25 | [来源](../../../03/_sources/daily-20250326/DISCOVERY.md)、[独立](../../../03/_sources/daily-20250326/INDEPENDENT.md) | xKV、Aether 有本日证据；RayFlow v2 次日 Replacement 不按提交日期回填。 |
| [03-27](../../../03/27/README.md) / 03-26 | [来源](../../../03/_sources/daily-20250327/SOURCES.md)、[独立](../../../03/_sources/daily-20250327/INDEPENDENT.md) | Gemini 2.5 的发布日已核但无可隔离技术贡献，不重报；AdaptiVocab、PS3、重要修订 CalibQuant 等复用本日边界。 |
| [03-28](../../../03/28/README.md) / 03-27 | [来源](../../../03/_sources/daily-20250328/SOURCES.md)、[独立](../../../03/_sources/daily-20250328/INDEPENDENT.md) | Agents SDK v0.0.7 已处理目录发现与工具循环，不当成 MCP 规范变化；Omni、Open Deep Search、MCTS-RAG 与 Dr. GRPO 不重复入周候选。 |
| [03-29](../../../03/29/README.md) / 03-28 | [来源](../../../03/_sources/daily-20250329/SOURCES.md)、[独立](../../../03/_sources/daily-20250329/INDEPENDENT.md) | Ch27/Ch5 已实际写后核对；UniDisc、UI-R1、Video-R1 的重要技术首稿差额沿用，不把两月前已有 GRPO 重录。 |
| [03-30](../../../03/30/README.md) / 03-29 | [来源](../../../03/_sources/daily-20250330/SOURCES.md)、[独立](../../../03/_sources/daily-20250330/INDEPENDENT.md) | CS 正常榜停在 03-28；03-29 Apps 开放不是 Gemini 2.5 新机制，LSDBench 所查数据树只见文档/已有结果图变更。 |

基于七份 §3 提取到 143 个唯一 arXiv 标识，只供和旧稿逐项比对，不是周级候选数，也不等于全部 Daily 家族或有效首发数。候选标题名相似与源码命中都不代同家族归并。手工优先核正在校准的工程发行、旧稿具名差额及下列实际缺口，不重新抓 Daily 组或用 Catchup。

## 具名保留与停止

- 各日报相应 §5 留有 Anthropic Research（03-23/24 有限旧卡）、Google Research Pubs、Meta FAIR、Z.ai、ERNIE、MiniMax 等历史日期层；DeepSeek/Moonshot 的少数具名快照与时序也是有界切片。旧目录恢复只接受可定日原机构快照或具名首方正文；后者不证明全日。指定暂停整源、关联材料及指定单家族不访问、不替代，仅在用户授权变化后重开。
- DeepSeek 0324 API 日志、03-25 自托管官文和[固定模板资产](../../../03/_sources/daily-20250325/SOURCES.md#deepseek-0324-部署资产定点重开)是不同事件；需要能绑定固定配置并证明当时公众可读的记录，不改日级归属。Qwen2.5-Omni 早期 `4728b48` 同理；[日报时间边界](../../../03/_sources/daily-20250328/SOURCES.md#qwen-时间边界)只接受可公开读取的同期记录或部署。
- [03-27 arXiv 分类缺段](../../../03/_sources/daily-20250328/SOURCES.md#分类原榜与机构入口补验)：CL `skip=78`、AI `skip=110`、PF 当日原分类及 RO 尾 9 条。CS Subjects 只能作投影，需同期精确分页或具名新原件，分别重开，不声明分类完整。两端 03-23、03-29 的排程不代机构覆盖。
- AdaWorld、Collab、QuestBench 的旧论坛在实际验证停点停止；只有同期同核原 note、等价的官方档及公开时标能改归属，不以回放题摘代正文。LogQuant 已由二月作者稿去重，待可公开的 ICLR SLLM 对应 workshop 原件、日期和具体实质差额；Wayve 只在作者勘误或同配置评估记录能把 Fig. 13 分母绑定后重开。[03-26](../../../03/26/README.md#5-缺口与下一步)、[03-28](../../../03/28/README.md#5-缺口与下一步)和[03-29](../../../03/29/README.md#5-缺口与下一步)保留原件与证据权限。
