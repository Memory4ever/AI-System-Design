# 2025-W19 周报独立复核

复核者：`/root/week_acceptance`
结论：通过

核对北京时间 2025-05-04～05-10 的[周报正本](../README.md)、实际来源、候选判断及写入后的书稿。本人未撰写正本、候选证据或书稿。

## 窗口与覆盖

- 核到 05-05～05-11 七份已验收 Daily，实际单日窗连续覆盖 05-04～10。回读七份 §2，与复用表的 14 类每日来源状态逐格一致。§3 实际为 0／30／59／23／16／59／0 行，共 187 行，合计 184 个精确 arXiv 身份和 3 个其他 URL 键。旧档 hash 为 `93087c2c2f24f62d6bdb8217eaeb1a03577ec2e2`，其 24 个论文候选有 16 个与日报精确 ID 相交。以当前周窗及真实再版事件重做归属。[日报复用](./DAILY_REUSE.md) · [旧稿对账](./PAPER_DELTA.md#旧稿对账)
- 51 条来源行覆盖 43 项到期来源、4 个登记表的按需判断和 4 个表外入口。各源按实际日卡、公开分页、发布、wheel、代码与具名正文角色停收。复算两批官方 DataCite 的 25＋11 条不同身份，核到 `arxiv.content` 与 findable；9 类 CDX 定点候选中共发出 34 次具名捕获请求，17 次可读，6 份关键原始页面在档。核过主要分类和 cross-list 的区别及访问停止。Hunyuan 全源 Stop 继续适用，OpenReview 具名论坛验证停止，历史缺口沿准确原件定点重开。[机构停止点](./WEEKLY_ORG.md) · [工程停止点](./WEEKLY_PROJECTS.md) · [历史公告原件](./ARXIV_ARCHIVE.json.gz)

## 准入、证据与排除

- 14 项的候选链接与证据标题全部一一对应。10 项深入、4 项标准，3 项实际整合、8 项已有覆盖、3 项仅报告。11 个 Books 指针和锚点与 ROADMAP 一致。同一家族的 LlamaFirewall 评测、MiMo 图表、SGLang post3 三件按重要修订处理。复用独立机构和四个工程家族的原件核验。回读其最终采用边界，并定点打开 Voila、Odds、OpenHelix、SwarmBench、Beyond Recognition 和 Forethought 的证据。修正了 OpenHelix 的 CALVIN-D 动态对象与 CALVIN-E 扩展指令口径、Megatron 的 FP32 路由权重、Forethought 的 Daily 交接路径及实拍布置场景表述。[论文及早稿](./PAPER_DELTA.md) · [机构复核](./ORG_INDEPENDENT_REVIEW.md) · [工程复核](./PROJECT_INDEPENDENT_REVIEW.md)
- Forethought 作者原页为 05-06，早于同题 arXiv。Fig. 4 横轴是人类完成同题的时长。指数和 log-logistic 对不同模型拟合方向可不同，原文将正式统计比较留作后续。常失效率时 ln(.8)／ln(.5)≈.322。一般失效率除以 k 后，固定成功率的累计失效率目标相当于原来的 k 倍。取 h(t)=t 便有 H(t)=t²／2，时长只放大 √k，反例成立。Ch66 现有覆盖和拟合敏感性小节已经分别讨论阈值、模型形状及横轴估算误差。[Forethought 原文](https://www.forethought.org/research/is-there-a-half-life-for-the-success-rates-of-ai-agents) · [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不确定性必须绑定覆盖假设而不是装饰性置信区间)
- 15 个明确排除样本按实际判断分层。机构 4 项是 AI for Science 资助、Mistral Medium 3 产品机制披露，以及 INTELLECT-2、CTM 的窗外相邻版本。工程 5 项是 Transformers 的 SAM-HQ、D-FINE、GraniteMoeHybrid、CSM、BitNet 框架配套预览。论文 6 项是 OSUniverse、General-Level、Toxicity、Seed1.5-VL、低精度训练综述和 Safer Pretraining，分别覆盖评估设计、等条件对照、窗口、二手整理及筛选指标向预训练的归因限制。OSUniverse 有类型检查及复测，但不同级别同时变更任务、权重和动作上限。General-Level 的专用模型阈值比较不识别共享训练的协同效应。其余明确排除只沿原受限日级和周级初筛。另按安全、纠错和版本信号核了 WATCH 与 Kimi-VL 的原局限、相关安全排除及新防御证据，保留测量和授权边界。[日报复用](./DAILY_REUSE.md) · [机构排除](./ORG_INDEPENDENT_REVIEW.md) · [工程排除](./PROJECT_INDEPENDENT_REVIEW.md) · [日期与论文停点](./PAPER_DELTA.md)
- 重要版本逐项限权。LlamaFirewall 05-07 精确 v1 提供新的低误报阈值、多语与固定配置分类证据，旧分类器的英文 AUC 可更高却在同一 1% FPR 的召回显著更低，防御测量与执行权限继续分开。MiMo Figure 5 比较了两份完整 26 页文件及图形，重叠步数的曲线也有变化，后版 strict 与 soft 交叉，末点接近。原 Ch36 使用独立的 rollout 证据。VideoHallu 对比 05-02 与 05-06 精确冻结 CSV，均 3,233 行，八列逐行相同，所有路径改前缀而保留最后两段，49 个答案各只插入一个回车字符。05-10 Qeios 与 arXiv v1 的 §4.2–4.3、Table 3 的主证据一致。[原件与版本差额](./PAPER_DELTA.md#交接和具名版本证据)
- 检查了仍待外部材料的具体条件。ARTIST 已证 05-06 原始主分类 v1，仍缺同题微软稿的首公开原件或能改变采用判断的版差。SweRank 区间 05-09～14 跨周，05-14 捕获只能作为上界。VideoHallu 仍缺 05-05／06 中的具名首次 arXiv 公告。MxMoE 05-05 作者目录只链到 05-12 arXiv，官方会议 note 的 pdate 仍无当日版本全文。其余目录、迟到公告、日级时区和复现缺口均有明确的材料角色及重开位置，不影响本次已经核实的采用判断。[停止与定点恢复](./PAPER_DELTA.md#日期恢复的停止位置) · [周报 §5](../README.md#5-缺口与下一步)

## Books 写后检查

- Ch26 实际新增一段。原来讨论视觉塔替换及运行时陈旧度，本次补的是已有低层策略的训练期接入。Table 6 三组成对保留先固定上游并训练投影和低层，之后按各比较模式适配上游，跳过预对齐的首项失败限 CALVIN。低层从头训练以及真实闭环须另验。复核通过，Ch26 既有 Git 索引对象 `1e045976602573fd82ebbd0c2cef61dc44054735` 未变。[Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#fast-slow-vla把慢语义状态与快控制拆成有界陈旧的异步闭环)
- Ch40 和 Ch42 已按独立工程回执核对真实 diff。前者补逐 token 归约与 MoE 辅助尺度，保留本地路由行数和有效 token 分母的区别。后者补 Ray 路由迟到副本分配的取消传播，只引用模拟回归支持的控制面，不授设备回收或副作用撤回能力。[工程写后回读](./PROJECT_INDEPENDENT_REVIEW.md) · [Ch40](../../../../../books/part-04-training-system/40-megatron.md#一个-64-gpu-rank-grid-小例子) · [Ch42](../../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机)

V3 结构、42 项窗口测试、Markdown 相对链接及章节锚点、工作树及索引空白检查均通过。机器结果与独立判断分别保留。
