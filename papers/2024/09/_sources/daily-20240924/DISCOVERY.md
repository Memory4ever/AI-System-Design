# 2024-09-24 Daily 原始筛选

## 时间及列表

实际窗口为北京时间 2024-09-23 00:00 至次日 00:00（右端不含），即 09-22T16:00Z 至 09-23T16:00Z。独立日窗按 12 个相关 cs 类别做题名过滤，再按题摘、已有家族、范围读取。没有从周报估算候选。

| 原件或查询 | 实际范围和处置 |
| --- | --- |
| [00:20:52Z](https://web.archive.org/web/20240923002052id_/https://arxiv.org/list/cs/new) 与 [01:21:22Z](https://web.archive.org/web/20240923012122id_/https://arxiv.org/list/cs/new) | 仍为前一原榜 317 New、61 Cross、243 Replacement。旧快照主标题为 Friday, 20 September 2024。 |
| [01:47:57Z](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new) 的新版 | 三段为 338 New、48 Cross、225 Replacement，611 个列表身份，1,816,411 bytes，SHA-256 前缀 `ca9a39ba52de`。新版段首未给目标日字样。02:09:12Z、10:01:38Z 和末个窗内点 15:47:47Z 相同。 |
| [历史 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md) | 由周五前后提交分档。周日 20:00 ET 对应北京快照已有的新批次，网页抬头上正文的 09-20 是 submission 角色。 |
| [DataCite 注册 Client 切片](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-22T16%3A00%3A00Z+TO+2024-09-23T15%3A59%3A59.999Z%5D&page%5Bsize%5D=10&sort=name) | 只取 10 个有序结果作为日期独立佐证，非完整清单。核四个具名工件：.12964 延迟至 01:35:05Z 注册，.13221 为 01:41:14Z；.13682 与 .13691 分别 01:52:13Z/26Z。注册时间与抓取各自计量，不能当首次浏览时间。 |
| 分类和题名初筛 | `cs.CL cs.LG cs.DC cs.AI cs.CV cs.RO cs.AR cs.PL cs.OS cs.PF cs.IR cs.MA`，用训练、推理、语言／视觉、语音、多模态、Agent、长上下文、效率、调度和表示术语。题名层得 New 103、Cross 10、Replacement 70，183 个身份。主题中的宽泛工程、医疗等继续排除。读取优先按机制与差分，原数不作入选量。 |

### 原件、版本和代表性排除

- [原榜 New #1 OpenRANet](https://web.archive.org/web/20240923014757id_/https://arxiv.org/list/cs/new#item1) 是实际延迟公告，因核心为通信频谱控制排除。New #6 .12969 正文含普通识别控制和交换选项对照，改变「识别可行即视角切换可靠」这一点，改列正本中的测量候选。New #60 .13093 偏好画像效果受作者选出的商业对话域限制；New #73 .13120 基于作文 human grade 的局部一致性；New #182 .13359 仅以情绪和同理任务作局部测量，三项均不进入系统主线。New #212 .13423 已读 exact v1 PDF，模拟任务里的对象可动性因果 DAG 与实际硬件、部署协议分开，适用面主要是任务本地。
- .13054 的知识编辑、.13474 的数据遗忘分别判断，前者已有常见编辑/删除目标和受限过渡，后者只记录 TOFU 上替代答复、忘记/保留效用的正常防御性对照；不做模型侧绕过、信息提取或安全认证。New #98 .13174、#121 .13213、#156 .13310，Replacement #487 .20441、#523 .04870、#559 .10997、#560 .11026 记录项目／政策范围的身份判断。本文不承载其攻击、规避或复现细节。Cross 中医疗/生物、特定制造及物理仿真均按方向排除；#344 DiffSSD 单一语音取证数据集变化不引出长期系统协议，保留防御用途身份和范围。
- .13291 点云对应与 .13407 局部图像区域说明无完整状态交接，.13337 单项视觉伺服，.13523 实验域内翻译效率，.13591 人像视频应用，.13490 理论心智数据集，按任务范围落在筛选记录。原 New #77/#78 的正式发表比本日挂入 arXiv 更早，不把本日镜像当全新。未用外部数据库筛查任何已停止身份。
- 版本 history 以精确 v1、v2 等对读，当前 latest 说明仅用来定位。原榜 R396 .13362v4 的 CIFAR/DDIM 对照在 v3 已见，v4 主要移动正文／附录；R402 .19926v4 大改心理测量与角色设定，属于心理量表应用而非系统合同；R420 .12537v5 文本、相关工作和引用；R422 .01041v4 原 Table 2 已有 CommonsenseQA/MedQA，新增知识样例未改研究结论；R430 .13322v3、R439 .03877v3 版本标识之外正文点无变。
- R429 .09822v3、R454 .09583v3 版本大幅重写引言和背景。前者仍在专用软抓取手指，后者仍是受限机器人环境探索，未纳长效 owner。R457 .11130 v1/v2 的 HTML 缺失，精确 PDF 均可读；保留 Arabic tokenizer／词表扫实验，段落顺序及表表达改变不重评分。R461 .15268v4 的命名从 Imagination 改 Awakening，显式写提示、隐式超网与原任务设定同类，本日不二评。R495 .09905v2 已有设备同时时钟、全身轨迹、三级叙述和 38.6/207/196 小时，新增读得到的样例和协议点见正本。
- R445 .19404v4→v5 补对照表和重排同一任务，实体内外、caption 检索与限制均属 NYTimes800k 图文说明，未扩大既有机制。R456 .10996、R526 .08892、R532 .16706 对读的窗口版正文一致；R606 .08165 只改摘要措辞和版本标签。R546 .08479、R553 .10024 的 HTML 无正文，两版 PDF 均通，前者变更单位与排版，后者提取正文相同。R447 .03562v2 的 MERO 新梯度计数证据进入正本。
- R497 .11271 v3→v4 的 PDF 数由 3.45B 订为 3.42B，修正数据表，不承担机制或决策变化。R512 .12366 v1→v2 提示/模型规模说明及 human-study 附列小修，不扩大导航机制。R514 .13089v2、R608 .05910v2 局限在文字和版本标签。R525 .07543v4 保留原图文数学分层设计，表和题例编辑无本日新可执行规则。
- R550 .09564v2 与 [此前同家族 TG-LLaVA](../../18/README.md) 对核，只有机构和版本标签，原潜嵌入不二评。R551 .09646 v1→v2 同 HMM/边界特征、数据和比较主体；R562 .11074v2 图版和引用；R564 .11232v2 保既有随机 K-SAT 任务和措辞界限；R572 .12512 与 R575 .12640 两版正文除标签相同。R578 .12903v2 改 HyperCloning 对照措辞未引入新实验。R580 [JourneyBench v2](https://arxiv.org/html/2409.12953v2) §4 的 GPT-4o 仅语言 16.64% 已在 [v1](https://arxiv.org/html/2409.12953v1) Appendix G.2.1/Table 11 原样给出，本次只是移到正文，保留同一对照，新增无须独立评分。R423 [2311.16618](https://arxiv.org/abs/2311.16618)、R435 [2401.14038](https://arxiv.org/abs/2401.14038)、R552 [2409.10000](https://arxiv.org/abs/2409.10000) 经当前官方状态复核三项均已撤回，身份关闭。
- 混元全源与同身份保持用户停止。唯一已知 Google/OpenReview challenge 仍按已识别身份停止，既不产生候选也不另寻镜像。协议、数据和下游举例限正常工程、普通机器人和防御性度量。

### 固定来源停点

- OpenAI News RSS 读取全 feed 的 1434 项日期，限查 09-22～24；09-24T07:00Z 的 Verdi 和 API 09-26 moderation 预后，前触为 09-12 o1。现在的 Research 页面缺 2024-09-23 当期目录。这一缺口与 Altman [个人文章](https://ia.samaltman.com/) 分开。后者页面日期 Sep 23，只是个人判断，无发布工件、机制或对照。
- Anthropic [当期 News](https://web.archive.org/web/20240923001116id_/https://www.anthropic.com/news) 最邻日期至 08:11 BJT，最新所列 09-19 Contextual Retrieval，09-10 Workspaces 和 09-04 Enterprise 已较早。API 历史版本不补整 Research。DeepMind p4 的 L176/177 跨 09-21～26，Google Research 2024 的现行聚合非全日目录；Vertex 日志的 09-20、09-24、09-25 是官方邻近角色。Meta 官方第 10 页所见日期 09-18、09-24，Engineering 月档最近 09-10；FAIR Publications 归档最邻已落至 2026-10-06。
- Qwen [博客 p6](https://qwenlm.github.io/page/6/) 最接近有 09-19 Qwen2.5、Coder、Math。具体 HF VL 原版 09-21 README，AWQ 09-24T06:06:32Z 先 padding，09-25T08:55:37Z 又修 checkpoint，三者事实分立。QwenVL 仓按 UTC 右开窗口的 commits 为空。DeepSeek V2.5 8 条 main 历史中本日前最近为 09-06，定点 API 09-05～12-10。Moonshot 的中文 Platform blog 邻点 09-02 Context Caching；changelog 08-28～09-30，暂无本窗明确独立新机制。
- Z.ai [CogVideo 提交](https://api.github.com/repos/zai-org/CogVideo/commits?since=2024-09-22T16%3A00%3A00Z&until=2024-09-23T15%3A59%3A59Z&per_page=70) 七条，#335 localized Discord links 立即合并、无系统变更。#336 [四补丁](https://github.com/zai-org/CogVideo/pull/336.patch) 与 [关联 PR API](https://api.github.com/repos/zai-org/CogVideo/commits/51162346b697fc4de3689aa91f62d8a484c3690e/pulls) 保存创建、head/merge 时差。GLM-4 同时段查询为空。研究首屏／p2 和当前 Release 均未回出当日研究目录，Wayback 归档近点至 2026-06-28。
- Seed 年筛请求 `article_type=1` 的 offsets 0/20/40/60 实际 19/18/10/0，offset 40 后 `has_more=false`，总数仍 52；`article_type=2` 返回 2/0/0/0，统计字段仍 31。相关的 LightningDrag（目录 09-16）与 Seed-Music（目录 09-13）都是前项。Pixeldance 同名 [arXiv 2311.10982v1](https://arxiv.org/abs/2311.10982v1) 角色继续分开。日期字段解析从 epoch 转北京时间后比较。研究关心的条目数差未知，种类清单保持受阻。
- ERNIE 当期历史归档查询未得可用近点，现博客及 GitHub release 不补旧日期。MiMo 初始 arXiv v1 是 2025-05 证据。MiniMax 双语 news 的页 8/9/10 为 6/5/0，最早项为英文 2025-02、中文 2024-10-23，而旧 news 最近存档 2025-05；限当期目录和具名原文恢复。
- NVIDIA [51B 博客](https://developer.nvidia.com/blog/advancing-the-accuracy-efficiency-frontier-with-llama-3-1-nemotron-51b/) nominal Sep 23，页面结构 `datePublished=2024-09-23T16:41:34+00:00` 晚于右边界。HF `createdAt` 09-22T07:24:59Z 是预置，作者 main 当前可定位首记录 `b5dfaf40` 09-24T17:20:54Z，均不代表其他权重当日已公开。正式文章与九月工件另有后到的 [Puzzle 论文](https://arxiv.org/abs/2411.19146v1)，不搬正文日期或算作新模型。未按需泛扫 TensorRT-LLM release。
