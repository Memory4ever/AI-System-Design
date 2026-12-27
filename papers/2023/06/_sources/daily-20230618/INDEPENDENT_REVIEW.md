# 2023-06-18 Daily：独立复核

复核者：Wegener（非作者）。核 [当日报](../../18/README.md) 与 [发现记录](./DISCOVERY.md)。固定北京时间 2023-06-17，对应 UTC `[2023-06-16T16:00:00Z, 2023-06-17T16:00:00Z)`；只查本窗，另核相邻批次的日期边界，不重开相邻日报。不用 Catchup，不访问暂停来源。

## 公告、登记和范围排除

- 独立实取 [窗首原榜](https://web.archive.org/web/20230616161014id_/https://arxiv.org/list/cs/new) 并逐份解析其余已保存的原始回放（部分现场重放超时）。三份同期 `Fri, 16 Jun 23` 与窗前 15:37:25Z、窗后仍旧的 00:18:10Z 都是 `625/85/397`、1,107 个唯一 ID 同序；按 `/abs/` 去重后 LF 拼接复算 SHA-256 `99788ca22450fc00da06cddfe392c6ef473da17e372222acaa7f30dec5bf1ebc`。历史 CDX 63 条是捕获索引，不等 63 次新发布；两份 `Mon, 19 Jun 23` 正对照均为 `301/39/160`、500，不能反推精确服务器换榜时分，也不采用为本日候选。公告日程只作旁证。
- 重取 [DataCite 第 1 页](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-16T16%3A00%3A00.000Z+TO+2023-06-17T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1) 和 [第 2 页](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-16T16%3A00%3A00.000Z+TO+2023-06-17T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=2)：`1000+378`，总页数 2，末页无 next；1,378 唯一且均为 `findable`，登记集中在 UTC 06-16 16:25:55–17:39:44。按来源合同 12 个分类的主/副标记取 535 项，534 与窗前已显示的旧榜重合。未把登记当公告或把全表当逐条候选。
- 唯一差异 `2306.08135` 的 `cs.MA` 是副类，按同 DOI 标题、分类和作者范围记录排除：领域研究，不是模型驱动的 Agent、协作或其系统机制。本次只核身份和范围，不展开受限内容或把登记时钟改成发表日。首条 `2306.08263` 仅复核其不在 12 类发现切片，不进入技术审阅。其余旧榜项以日期组统一排除，并未二次读论文。

## §2 来源停止点与具名分层

- OpenAI RSS 原始项 1,481，`pubDate` 本窗 0，相邻 UTC 06-13 07:00／06-28 07:00。Research 有无斜线精确 CDX 各为空，故仅签恢复范围。Anthropic 最新可用旧 News 原页的相邻卡为 06-13／06-29，本窗零卡，不能替同期 Research；Research 精确键无 200，保留受阻。
- Google Research 月档两页实际为 12+4 个不同文章项，06-15 与 06-18 导读夹住目标日。DeepMind 两具名原页的出版字段分别为 UTC 06-16、06-20；前者是既有模型的应用，后者在窗后，未把 06-18 CVPR 导读的链接计作本窗论文。Google 新旧 Publications 与 DeepMind 目录的缺档保留，不由 Blog 代表。精确键复跑超时的也不当新零命中证据。
- FAIR 的五个旧域根页原始响应按出版 href 去重保序均为六卡，LF 序列 SHA-256 前缀 `44616a387214bedd`；独立 CDX 返回同五个时间。另一旧 Research 选编原件为另一组六卡（前缀 `05d6cb00b4dd745b`），不与根页合并为出版史。范围抽样：动画/点云等四卡查作者原版身份为旧稿；硬盘故障项只记专域应用；第二选编按原页面所列既有家族核回，不把精选页复现当新版。两个根页不是 Publications 全量，缺同期目录。
- 仓库原始响应逐项核 `since/until` 和 `commitGroups`：Qwen 两仓、DeepSeek-Coder、ChatGLM-6B、ERNIE、MiniMax-01、Moonshot 的 `.github`/站点仓均是给定分支窗内空组；Moonshot 组织 API 的前两创建时间是 03-28，第三个为 11-10，不能由仓库切片推机构无研究。Seed 官方英文论文原响应两页 10+1，令牌 10→空、末页 `has_more=false`，目录时间与本窗最近为 06-13／08-28，仅覆盖当前回填。MiMo 依发行人披露限该模型线，腾讯暂停未访问。主体缺口及具名重开条件沿用 §5。

## BinDC：继续隔离，补一个早于窗的页面信号

实取 [Meta 具名页](https://research.facebook.com/publications/fully-binarized-distance-computation-based-on-device-few-shot-learning-for-xr-applications/)和它链接的[作者 camera-ready](https://research.facebook.com/file/951970555951680/EVW_FSL_camera_ready.pdf)，与 [CVF 出版方稿](https://openaccess.thecvf.com/content/CVPR2023W/EVW/papers/Parmar_Fully-Binarized_Distance_Computation_Based_On-Device_Few-Shot_Learning_for_XR_Applications_CVPRW_2023_paper.pdf#page=1)的标题、作者及页数一致，不声称文本或二进制相同。原件的模型范围是端侧小样本原型分类，不是通用模型执行。现行 Meta 页的 `datePublished`/`dateModified` 同为 `2023-05-26T20:10:01+00:00`（北京 05-27），是窗前条目日期信号；本窗两官网论文叶子与 CVF PDF 无精确 200，Meta 文件直链截至本窗尾也无 200，不能签该 PDF 在五月已公开。旧根页捕获证明链接已出现；[主办方 EVW 06-19 会程](https://embeddedvisionworkshop.wordpress.com/2024/01/03/2023/)与 [DOI 出版登记](https://api.crossref.org/works/10.1109/CVPRW59228.2023.00473)的月级刊期均不是论文级全文首发。不开候选、不评分、不改日期或 Books，仅得到可定日的同版公开原件才重开。

**结论：通过。** 在实际来源、约定主题和已隔离的外部缺口下，候选 0、Books 0；不把抽查称为全学科召回或全球首发审计。只更新本日签收，不写共享游标。
