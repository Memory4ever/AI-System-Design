# 2023-06-19 Daily：独立复核

复核者：Wegener（非作者）。实读 [当日报](../../19/README.md)及[当日发现记录](./DISCOVERY.md)。本次自己的日窗是北京时间 2023-06-18、UTC `[2023-06-17T16:00:00Z, 2023-06-18T16:00:00Z)`。不复用相邻日报的签收结果，不用 Catchup，不访问暂停来源。

## 实取公告与登记止点

- [首份 16:43:28Z](https://web.archive.org/web/20230617164328if_/https://arxiv.org/list/cs/new)、[中份 03:45:18Z](https://web.archive.org/web/20230618034518if_/https://arxiv.org/list/cs/new)、[末份 15:47:19Z](https://web.archive.org/web/20230618154719/https://arxiv.org/list/cs/new)均新取 HTTP 200，`memento-datetime` 各与请求相符。解析实际栏头及有序去重的 ID，三份均为 Friday 06-16，625/85/397、1,107 项，LF 拼接无尾 LF 的 SHA-256 均为 `99788ca22450fc00da06cddfe392c6ef473da17e372222acaa7f30dec5bf1ebc`。本窗 CDX 有 88 个捕获，不当作 88 批；窗前原始回放同序，只作身份边界。
- 另实取 [06-19 02:56:10Z 的下一批](https://web.archive.org/web/20230619025610/https://arxiv.org/list/cs/new)（时间头相符），Monday 06-19，301/39/160、500 项，顺序摘要不同。只证在该点已换批，不签后台发布秒，也不审下一批论文。独立重取 [本窗 DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-17T16%3A00%3A00.000Z+TO+2023-06-18T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1) 的 `registered` 异常补检为 `data=[] / total=0 / totalPages=0`。这是特定登记方和字段的阴性，不代不触发 DOI 的修订。结合实际公告与例行日程关闭本窗登记主题，不把旧 1,107 项送审。

## §2 来源和分层排除

- **Anthropic：** [02:20:33Z](https://web.archive.org/web/20230618022033if_/https://www.anthropic.com/research)和 [08:20:11Z](https://web.archive.org/web/20230618082011if_/https://www.anthropic.com/research)分别实取 HTTP 200，`memento-datetime` 各匹配；原始 CDX 的记录摘要也不同。第二个 `id_` 地址实测重定向到 02:20:33，故使用可命中独立捕获的 `if_`。剥除 Wayback 前缀、按 `/index/<slug>` 去重保序，两页确有相同 19 项（SHA-256 前缀 `81b938b3e25488b2`），最晚卡片日期为 05-24；[Interpretability Dreams 官方叶](https://www.anthropic.com/research/interpretability-dreams)的可见日期相符。旧 News 卡夹在 06-13/06-29；两种目录不互代，也不证明未列产品或资料的发布日期。
- **Google／DeepMind：** 重取六月 Blog 两页 12+4，日期命中只此一篇 [Google at CVPR 2023 官方原文](https://research.google/blog/google-at-cvpr-2023/)。通读其会议参与说明、获奖候选/精选论文、论文列表、workshops/tutorials 的组织方式：原文排活动和论文链接，没有给网页所列论文重定发表日或发布新的对照实验。抽核其中两条相关技术线索，[DreamBooth v1](https://arxiv.org/abs/2208.12242v1)、[On Distillation of Guided Diffusion Models v1](https://arxiv.org/abs/2210.03142v1)都有 2022 作者正文；故把导读保留为具名排除，不把约 90 篇变成当窗待筛队列。DeepMind 相邻原叶的出版字段是 06-16 和 06-20；独立 Publications 缺档仍保留。
- **Meta／FAIR：** 原始 CDX 在窗内四个根捕获；实际重解析首末原始响应，六个出版 href 同序，摘要前缀 `2b8330d277b0d22e`。另核独立 Research 选编的六卡，摘要前缀 `05d6cb00b4dd745b`，不从选编推全量。AssemblyHands 卡与 [2023-04 的精确 v1](https://arxiv.org/abs/2304.12301v1)同一论文，[作者工具仓](https://github.com/facebookresearch/assemblyhands-toolkit#release-notes)注明 05-24 已开仓，所列下一项更新在 06-26；没有证据将当窗卡片当论文首发、工具发布或重要修订。仅作为目录变化，另把旧稿复现及范围外硬盘应用分别处理，不深审无关条目。
- **其余到期行：** OpenAI 官方 RSS 重新按本日窗滤 1,481 个日期，命中 0，窗两侧为 06-13/06-28；只签这组 RSS 和已查档案。逐个回读八份 GitHub 原响应（Qwen 两仓、DeepSeek、Moonshot 两仓、智谱、ERNIE、MiniMax），过滤器都确为本窗且 `commitGroups=[]`，不从分支切片推机构没有发布；记录的 CDX 缺档按 §5 保留，复跑超时不算额外阴性。Seed 英文论文原接口两页新取 10+1，末页无 token、`has_more=false`；目录字段夹在 06-13/08-28，精度不支持同期网页已全恢复。MiMo 按发行人披露限定模型线，本窗不适用；腾讯保持暂停。

**结论：通过。** 14 行按实际可见范围和恢复条件处理；候选 0、Books 改动 0。旧批日期排除、机构旧稿/选编去重和目录外部缺口各自有证据，不声称所有可能的论文或未保存来源全量阴性。只更新本日，不写共享状态。
