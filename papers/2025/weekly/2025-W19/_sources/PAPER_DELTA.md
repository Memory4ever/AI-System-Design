# 2025-W19 日级材料的定点差额

七份 Daily 覆盖完整自然日，详见 [复用矩阵](./DAILY_REUSE.md)。本次只核旧稿、前周交接、已有待定身份与重要修订。旧稿保留 Git 原件，身份和日期以精确来源为准。

## 旧稿对账

- Gemini I/O 端点已有 05-07 Daily 的发布与迁移记录，Anthropic 05-05 AI for Science 沿 05-06 Daily 关闭。Anthropic 服务端搜索和官方源日差额见正文。
- 旧稿 §3 的 24 个 arXiv 身份，16 个与七份 Daily 中精确 ID 相交。Voila、OpenHelix 分别为 05-06 与 05-08 两个可采正文。OSUniverse（05-07）与 General-Level（05-08）沿 [05-08](../../../05/_sources/daily-20250508/RESEARCH_20261122.md) 和 [05-09](../../../05/_sources/daily-20250509/RESEARCH_20261122.md) 对照，保留排除结果。前者虽有可执行终态检查与人工对照，任务、权重和动作预算一起变化。后者以任务阈值和相对专用模型分数计广度与协同，未隔离协同增益。
- [LLaVA 数据毒性研究](https://arxiv.org/abs/2505.06356v1) 与 [Seed1.5-VL](https://arxiv.org/abs/2505.07062v1) 均由精确 v1 及登记最晚界限定在 05-13，另在同期 [cs.CV 原告](https://web.archive.org/web/20250513183427id_/https://arxiv.org/list/cs.CV/new)新稿定位。旧日期 05-09 与 05-11 不沿用，W20 再作候选判断。原 Seed 官网产品公告和权重日另有各自口径。
- [SweRank](https://arxiv.org/abs/2505.07849v1) v1 提交 05-07T19:44:09Z 晚于当日美东截止。北京时间下界 05-09 08:00，上界 05-14 09:37:39。两个官方主机名的 cs.SE 同期 new CDX 无保存的成功响应。现存最早论文页捕获于 05-14，只支持已有上界。需 05-09～14 的具名首公告、原始作者正文日期或等价存档。HunyuanCustom 沿既有全源 Stop，仅保留旧稿所列身份和授权恢复条件。

## 交接和具名版本证据

- W18 交接中的 Graph of Tokens 2505.00792 是 [05-06 Daily](../../../05/06/README.md) 的 Similarity-Aware MoE，同 ID。Llama-Nemotron 2505.00949、PIPA 2505.01592、Muon 2505.02222、Embedding 2505.02266 已分别在 [05-06](../../../05/06/README.md)／[05-07](../../../05/07/README.md) 采用。低精度训练、推理引擎综述沿原 Daily 的排除，医学 ICL 位于项目范围外。Safer Pretraining 2505.02009 已有同报告精读，保持量尺筛除与固定预训练模型的质量区分，缺受控下游预训练因果。Odds 2505.01595 具体正反对照见周报。
- ARTIST [05-06 官方分类公告快照](https://web.archive.org/web/20250512230002id_/http://www.arxiv.org/list/cs.AI/recent?skip=500&show=100)是 Tue 6 May 中段 100／205，item 521 指向精确 HTML v1，且属主分类。arXiv v1 公告日期已恢复。[同题 Microsoft Research 作者页](https://www.microsoft.com/en-us/research/publication/agentic-reasoning-and-tool-integration-for-llms-via-reinforcement-learning/) 只标 2025-04 并链接作者 PDF，[五月研究综述](https://www.microsoft.com/en-us/research/blog/research-focus-week-of-may-7-2025/)列项不足以确定更早正文实际公开日。仍须区分作者稿首公开日或能改变原结论的版本差额。
- 2505.03821v1 在 [cs.CV 05-08 原告](https://web.archive.org/web/20250514021336id_/http://www.arxiv.org/list/cs.CV/recent?skip=510&show=50) 是该日 50／92 的主分类条目。[另一 05-08 cs.CV 深页](https://web.archive.org/web/20250512132037id_/http://www.arxiv.org/list/cs.CV/recent?skip=275&show=25) 的 2505.03788v1 是来自 cs.CL 的 cross-list，该稿仍缺主分类日期证据。[05-05 cs.AI 新稿页](https://web.archive.org/web/20250506013755id_/https://arxiv.org/list/cs.AI/new) 的 Zoomer 00742、Coral 00749、MT2IE 00759 都是 cross-list。MT2IE 也在 [cs.CL 05-05](https://web.archive.org/web/20250505113218id_/https://arxiv.org/list/cs.CL/recent) cross-list。这些证据只佐证该日已列出。Coral 原 Daily 对增量不足的判断仍成立。
- [SwarmBench 精确 v1 正文](https://arxiv.org/html/2505.04364v1)已完整取回，复用原 05-08 日期后审阅模拟器任务、视野及沟通相关性。
- [LlamaFirewall v1](https://arxiv.org/html/2505.03574v1) 精确 DOI 复算北京时间 05-07 08:00～10:04:08。05-06T14:34:21Z 提交及 05-07T02:04:08Z 登记在[官方 DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.03574)复核。复用 W18 04-29 架构，补当前正文给的防御评价阈值、人口与性能证据。
- [MiMo 精确变更](https://github.com/XiaomiMiMo/MiMo/commit/9f9a5e252891000095f70f0c92e0d335becaaff3)为 05-08T05:47:47Z。完整父、子 PDF 分别为 1,971,962 与 1,972,538 bytes，均 26 页。SHA-256 依次为 1075ac5766b47c5138c3c8e7287961a3c41e94a41298930a8b4187d01beaa7ae、04d2249b4d7707ae3c84dc7993047b0c43f3f1d505f81d67e74b0f5a148abc1e。PDFKit 全文差异除署名外只见 Fig.5 右图。核图确认右侧训练步、点值、曲线上下关系和图轴都改变，左侧通过率分桶与奖励定义相同。两图不能按同次运行的简单延长互用。本家族已有的 Ch36 写入基于 rollout 与采样停止（原 §3.4），没有引用更换的 §3.3.1 图。
- [MxMoE 作者目录](https://seed.bytedance.com/en/public_papers/mxmoe-mixed-precision-quantization-for-moe-with-accuracy-and-performance-co-design) 标 05-05，精确 v1 2505.05799 限定 arXiv 05-12。未见能证明 05-05 可公开取得正文的冻结作者 PDF。早期目录状态仍保留。
- [MxMoE 的 ICML 具名页](https://icml.cc/virtual/2025/poster/43995)与 [PMLR 同题最终稿](https://proceedings.mlr.press/v267/duanmu25a.html)确认身份。独立复核用常规 OpenReview 官方精确标题搜索取得论坛 pXoZLGMNDm 的公开 note 元数据，pdate 为北京时间 05-01 21:17:57.553。随后论坛给出访问验证，停于该响应。该 note 的公开字段未能证明完整 PDF 当日公开，ICML 的 camera-ready 流程另属 6 月。
- VideoHallu 05-02 到 [05-06 冻结工件](https://huggingface.co/datasets/IntelligenceLab/VideoHallu/commit/ccd6518d174f94131a17d4e5fc28b9c4b769445c)的 CSV 行顺序、3,233 条记录、题目与标签可比。3,233 条 video_path 换前缀，路径尾两段保留。49 条表面不同的答案规整标点及格式后等价，无分类、标签或任务协议增量。05-06 CSV 999,623 bytes，SHA-256 为 47595b8e45dd03a679a62bba093ba078611a61ca0dd6f6c68191e2610da8e5fa。05-02 校验见 [W18 回执](../../2025-W18/_sources/WEEKLY_ACCEPTANCE.md#videohallu-冻结数据回读)。[Qeios 作者版本](https://www.qeios.com/read/BXC6X1) 明列 05-10 Preprint v1，独立证明该镜像的公开事件，不用于把 arXiv 05-05／06 的首日精确化。
- [Forethought 原文](https://www.forethought.org/research/is-there-a-half-life-for-the-success-rates-of-ai-agents)标 05-06，按 [05-10 Daily 的日期交接](../../../05/10/README.md#5-缺口与下一步)采用单参数生存曲线对照。arXiv 后挂载同身份 2505.05115，不重复计家族。原公式与拟合能力的具体限制见周报。

## 日期恢复的停止位置

本次定点取得 [25 个 DOI](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/weekly/2025-W19/_sources/EXACT_DATACITE_01.json)与[另外 11 个 DOI](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/weekly/2025-W19/_sources/EXACT_DATACITE_02.json)两批官方原件，按时段适用的 arXiv 公告日程、同 ID v1、登记方 arxiv.content 和 findable 复算。登记或档案抓取仅给上界。查询九类 CDX 的 05-04～14 片段，筛出 34 个 new/recent 捕获，17 个返回原页，其余为 HTTP 429 或 TLS EOF，未重试限流。日期节、抽取条目及本次采用的具名原件见 [历史公告读回](./ARXIV_ARCHIVE.json.gz)。缺页不能用来断言无论文或修订。

尚欠材料见各 Daily 记录的 [05-05](../../../05/06/README.md#5-缺口与下一步)、[05-06](../../../05/07/README.md#5-缺口与下一步)、[05-07](../../../05/08/README.md#5-缺口与下一步)、[05-08](../../../05/09/README.md#5-缺口与下一步)和 [05-09](../../../05/10/README.md#5-缺口与下一步)精确上下界及重开条件。本周恢复的材料用上述原件更新相应证据。其余跨日未决项按各日具名材料定点恢复。
