# 2023-12-08 Daily：末轮两个有条件项的独立确版和去重

复核者 Codex `01a25b21-8dc4-7211-8437-fa0c96534b52`。BJT 12-07 来源窗，UTC `[12-06 16:00, 12-07 16:00)`。只补 N169、N290，不写报告、Books 或日级 §6。

## N169 Lazy-k：本窗论文证据不等首实现或独占首正文

- 实取 [arXiv v1 PDF](https://arxiv.org/pdf/2312.03367v1) 与 [ACL PDF](https://aclanthology.org/2023.emnlp-main.416.pdf)，分别 SHA-256 `36b839e14787f61c24ae9ea8323cc591bdffc49588958774a0c0308c56ff4d24`、`234f6b9e85e33cccc688ddd082b3e492b8f5d3b8c4fadfefcb87a769970bc996`，各 10 页，版式/字节不同。对读 §4–5、T2–3（两份 PDF 的第 5、7 页）：同样三数据集，共用测试筛选分母和表格；例如 `k=2^13→2^16`，WildReceipt 的联合指标 79.5→82.1，但单页 CPU 解码 0.620→4.155 秒；CORD 保持 93.9 但 0.046→0.333 秒。该指标是 micro-F1 × 满足全部约束的样本比例；测试集预筛真标签可满足约束，且缺失必需字段时相关约束可不查。不是部署拒绝率，也不是 LLM 解码。
- [作者 10 月 README](https://raw.githubusercontent.com/ArthurDevNL/lazyk/31922aab1b1835748bd2078aa6577af4e901cc10/README.md)实际解释固定概率矩阵上的高概率标签赋值与缓存/内存取舍，历史树有算法与测试，README 未给这三数据集结果。ACL 仅见月份/会期，Crossref 受理非公开时钟，不能认定 arXiv 独有新实验或先于 ACL。建议保真榜日，若纳入，只作为同一源族的论文级实证，明确相对可见代码增加的是受控评价，出版先后未判、不能另列 ACL；若采用条件是排他性的首发/版本增量，隔离该口径。不建议改 Books。

## N290 Concordia：前窗制品已实现核心模拟分工

- 按 [PyPI JSON](https://pypi.org/pypi/gdm-concordia/json)下载 dev0 和 dev3 wheel，SHA-256 与发布元数据一致：dev0 `78b7c75a5081516b5a8b6a50707e033eb6342eceda55b408421b5d40de099d4f`，dev3 `7c4f1084f62a117198b0a3cbed5347a85b9b2ac843949440e89653cfb9d2b2d2`。前窗 dev0 `12-05 16:21:46.902202Z`，本窗 dev3 `12-07 13:41:59.126697Z`。只静态读取，未安装或执行。
- 前窗 dev0 的 `concordia/environment/game_master.py` 已把 agent 的 `action_attempt` 与 GM 判成的 `event_statement` 分开，然后由 GM 写入记忆、决定玩家观察与推进模拟时钟；已有与记忆、库存、场景、测试配套的文件。[v1 §2/Fig.1、§2.2–2.3、A.2](https://arxiv.org/html/2312.03664v1#S2)的核心机制因此已有公开制品，不能以 12-07 新算法重计。dev3 在同文件仍保核心分工，确有移除独立测量回调并不再把组件返回后果统一写入 GM 记忆的接口差，未见可匹配的定量/效度对照，不用它反推生产行为。
- v1 可单独证明的是正式文本把实验者预定义的 grounded variables、GM 判定和环境可见性说清，明确在 §5 尚缺模拟有效性程序，A.8 是示例。未找到与前窗制品对照的独立实证；建议原先的「模拟器核心分工」作为前窗已有、后续技术文档化，不收为本窗新机制，不改 Books。不处理外部工具执行。
