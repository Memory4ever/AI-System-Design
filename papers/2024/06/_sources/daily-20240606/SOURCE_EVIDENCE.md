# 2024-06-06 Daily 原始依据

北京时间 2024-06-05 自然日，UTC `[2024-06-04T16:00:00Z, 2024-06-05T16:00:00Z)`。[日报正本](../../06/README.md)

## arXiv 当窗原件

- [窗早 00:20:32Z](https://web.archive.org/web/20240605002032id_/https://arxiv.org/list/cs/new) 4,809,708 bytes，`51c223242cee…`，内标 Tuesday 4 June，771/94/719。[本窗 02:18:50Z](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new)、[10:01:00Z](https://web.archive.org/web/20240605100100id_/https://arxiv.org/list/cs/new) 和[窗后 16:13:24Z](https://web.archive.org/web/20240605161324id_/https://arxiv.org/list/cs/new)各 2,769,306 bytes，SHA256 `e9cd4c4426ef5312925d7862f4be3cd4b38a6dba2cc88600e23a562483dd8c8f`，内标 Wednesday 5 June，442/76/398，共916个唯一身份。读取正文分栏，不能因捕获在 UTC 当天就换公告日。
- [DataCite 当窗精确注册](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-06-04T16%3A00%3A00Z+TO+2024-06-05T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&sort=name) 956 份，一页到尾。目标原榜 New/Cross 的 518 个身份与之交集516。[OAI 日档](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-06-05&until=2024-06-05&set=cs) 元数据 593 项，无下一页。两类辅助查询不能替代直接公告或同族技术正文归属。
- 主题从 442/76/398 原题中分别定位 CL/LG/DC/AI、CV/RO、AR/PL/OS/PF/IR/MA，并对高度相关的外围领域做定点身份核查。先读完整题摘确定可进入，攻击实施、仅领域应用不作证据。N7 是 MTEB 方法综述，N105 是单领域水果模型，N16 只记范围停止。候选原榜 role 和精确版逐项留在正本。

## 同期机构与工件截点

- 官方 [GLM-4 同期作者仓](https://web.archive.org/web/20240605054625id_/https://github.com/THUDM/GLM-4) 383,219 bytes。作者 README 已列出文本、多模态和 1M 各自范围。[Chat 公网讨论](https://huggingface.co/api/models/zai-org/glm-4-9b-chat/discussions/1) 02:50:56Z、[Vision](https://huggingface.co/api/models/zai-org/glm-4v-9b/discussions/1) 02:41:31Z。历史模型主线 06-04 UTC 提交和当前固定 LFS 索引仅证明该对象的早日期，不作当时公开下载证据。GLM-4 与 CogVLM2 是独立身份。已核 #28 的真实合入与示例变更，CogVLM2 具名对象 cd58e672 是 README 变化。
- [Seed-TTS 当期榜与原稿](https://arxiv.org/html/2406.02430v1) 为 Cross #507。作者项目的 [较早说明](https://bytedancespeech.github.io/seedtts_tech_report/) 已有公共站点推出。较早 GitHub Pages 主仓两个公网 PushEvent 38965962491 / 38966134737 为 06-04 02:00:46Z / 02:09:37Z，其中现存补丁只改 Fig.1 文案和标题。06-04 原小时 [GH Archive](https://data.gharchive.org/2024-06-04-2.json.gz) 公开事件说明角色，不证明哪些论文图表已在同日文章完整公开。
- 千帆 2024 年原厂日志 06-05 项确列系统记忆相关的五类操作及十个具名模型文档新增参数。旧链接现在返回重定向或空响应，无法据此证明完整服务响应语义。OpenAI、Anthropic 的所列 Python package first-file 查询当窗无新。Google 六月目录的 06-05 日条为医疗影像域应用。后到更新只留其证据角色。
- GitHub 指定 10 个带分支窗口查询经正常额度恢复均 HTTP 200、无后页。正返回为 Meta Cookbook 5、GLM-4 25、CogVLM2 1，其他 7 项为空。Blog 或模型发布证据与每个 commit 的对象确切公开时钟分别看待。

## 定点原件与闭合

- [RAFT 对应小时](https://data.gharchive.org/2024-06-04-23.json.gz) 解压连续 66,000,000 B，SHA256 `4725df4fbf0eb1b688edde39db482e5c848fdd941c88d5e29b950bd90396240e`，至 UTC 23:47:15Z 共 137,599 条完整 JSON。公开对象 `39002033566` 正证 `7367f7e…→f44281a…`，后续正本的角色是已公开分支精确差分。父对象并不能由此反证此前已公开。在同库所查 #549 官方主线合并 UTC 06-04 19:18:20，源初开早于本窗，示例依赖和同一工具输入留窄，未给主线静态对象重新计分。Groq/Llama3 cookbook commit 含已有模块的普通数据和例程，关闭为指南。
- #28 官方公开时点在 UTC 06-05 08:30:27/10:07:08Z 间，精确 patch 涉及普通角色切割与独立的最大模型长度参数，图文演示的新增示例仍是同发布家族。对不可信模型产物的校验只作防御性判断，不采用攻击或执行测试。Meta/智谱/百度保实际静态原件，不回填现有端点运行状态。
- 版次查明 R520 为子图标题、图形及说明调整，旧双降/SimCLR 主结果在；R600 的连续标签与经典控制实验 v1 已有；R612 的错误位置、反思和可估准确率沿用旧版，只采新增两模型对照；R638 本版重组机制，旧实证不以减稿覆盖。R709 本期未从排版和小范围证明表述取得需另记的可迁移结论。R711/712/788/803/804/827/830/832/836/858/862/869 是措辞、原表或校核说明，逐项没有符合准入的本次差额。R685 主要稀疏门控 v2 已有，只采 v3 的 Triton 子集访存及实际测时。R732 的评价表已有前版。本期经可核差额保精确 R590、612、661、679、683、685、745、792、895。原摘要和范围不合材料不视作逐篇已深审。


## 独立查漏后的窗口与版本纠正

- Cross #443 的精确 `2406.00503v1` 主要类是 math.OC，v1 提交 UTC 06-01 17:22:00，精确 [官方 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2406.00503)为 `arxiv.content`／`findable`／`2024-06-04T03:18:34Z`。能够在目标日之前确认该身份登记，但公告最早界至登记横跨北京时间两日，现有证据不足指定首次公告日；Cross #444 的注册也在当窗前，仅核身份。原研读的二次状态代价、解析转移及其条件保作窗外工作线索。第 4 节新入选的 16 项按原榜 New 的可核日期消费内容。
- New #162 DrEureka 有 [较早作者 PDF](https://web.archive.org/web/20240503165130id_/https://eureka-research.github.io/dr-eureka/assets/dreureka-paper.pdf) 的 CDX MIME PDF、200 及 digest `CWPC7SCE45T7V5QYXJHWFBBH65PMMXLL`，以及 05-24 作者项目可见角色。本期判断仅同一作品的入榜角色，未取得必要的独立新技术增量。仅作来源日期边界，不复述实施或使用自动化执行。
- R590 v2 Table 3 与 Fig. 3 已有分类控制和关联，v3 §4.3 Table 5 才有五次 Self-Consistency 及实际 token 对照。R683 两版均有旧版延迟 EOS 方法和轮次图，v2 增加 Mistral 专用提示配长与跨基座 MT-Bench。R661 v1 的初始 rank 与稀疏率对照保作前史，v2 最大实际增量为绝对效率表。
