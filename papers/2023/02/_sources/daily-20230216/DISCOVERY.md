# 2023-02-16 日报：来源恢复及首批准入提案

唯一来源日：北京时间 2023-02-15，UTC `[2023-02-14T16:00:00Z, 2023-02-15T16:00:00Z)`。作者提案，待非作者校准，不用 Catchup，不访问暂停的 Hunyuan。

## arXiv 实物边界和联合日期

- [CS/new 精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230214160000&to=20230215155959&output=json&filter=statuscode%3A200) 实回 200 `[]`；扩展 `20230215080000..20230217030000` 的 CS、CL、LG、CV、DC 分别返回 `[]`。Availability `20230215080000` 只回 [20230213210638 实物](https://web.archive.org/web/20230213210638id_/https://arxiv.org/list/cs/new)，页头确为 `announced Mon, 13 Feb 23`，不是本窗。相关列表、交叉和 Replace 的覆盖不由空 CDX 或登记集合证明。
- [DataCite 精确窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-14T16%3A00%3A00Z+TO+2023-02-15T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000) 一页 658 项，主题取校准、训练数据、域适配、量化、LLM 规划对照、多模态地图、扩散建模及同义项，未把所有记录投为逐项队列。下表 v1 官网收件 02-13 19:00Z 后、02-14 19:00Z 前，按[同期官方公告与发号规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)的最早界为 02-15 01:00Z（美东周二 20:00，北京周三 09:00），各 v1 DOI `arxiv.content/findable` 的 `registered` 给上界；两界均北京 02-15。限该具名 arXiv 事件，不是逐秒公开或全球首发，旧工件另核。
- 原响应在 `/tmp/asd-20230216/{arxiv-cdx.json,arxiv-extended.json,datacite-all.json,*-v1.abs}`；如能恢复明确 `Wed, 15 Feb 2023` 页头的实际源榜或同日精确版本公告，只重开所能补足的 Cross/Replace 或条目，不能把空档案当研究发布零。
- 下列 11 个拟入 v1 及同族 PlanBench 续作的 exact v1 HTML 均已实取 HTTP 200，存 `/tmp/asd-20230216/2302.*v1.html`。这是证据原件准备，不是非作者准入或标准审阅完成。

## 首批拟入候选

读了下列完整 v1 题摘。时间依次为 2 月 UTC 原始收件→对应 DOI 登记上界；候选证据不援引后版。

| 精确版本 | 收件→登记上界（UTC） | 值得核的增量和边界 |
| --- | --- | --- |
| [2302.06690v1](https://arxiv.org/abs/2302.06690v1) | 13 21:11:52 → 15 01:45:33 | 训练集拟合过紧的 ensemble 也可能欠校准，惩罚置信会改变 accuracy 取舍；核同文本任务的 ECE 与准确率是否同时改善。 |
| [2302.06692v1](https://arxiv.org/abs/2302.06692v1) | 13 21:16:03 → 15 01:45:36 | 在普通游戏和家务仿真，文本先验可提议有意义的预训探索目标，实际达成才发内部反馈；核相对纯新颖度的覆盖、错误目标及下游迁移限制。 |
| [2302.06755v1](https://arxiv.org/abs/2302.06755v1) | 13 23:53:16 → 15 01:47:06 | 双层合成训练集的隐式梯度可用冻结有限宽核及可解析最后一层近似；核额外训练预算与少图协议，不把缩图 ImageNet 数字外推到大模型。 |
| [2302.06845v1](https://arxiv.org/abs/2302.06845v1) | 14 05:47:45 → 15 01:49:12 | 找位宽组合未必需要模型原训练分布；代理搜索保类间区分，核搜索的成本和实际部署评估分开，不能拿搜索倍率代端侧速度。 |
| [2302.06884v1](https://arxiv.org/abs/2302.06884v1) | 14 08:13:55 → 15 01:50:07 | 离线 RL 的保守惩罚放在未覆盖状态而非仅动作 Q；核假设下的界、近数据取样和 D4RL 受测任务，不能签实际控制安全。 |
| [2302.07027v1](https://arxiv.org/abs/2302.07027v1) | 14 13:09:23 → 15 01:53:30 | 不再训练目标域 adapter 时可按相关性平均同一底座的若干独立 adapter 权重，核随机组合、训练成本已付与不相容基模型反侧。 |
| [2302.07121v1](https://arxiv.org/abs/2302.07121v1) | 14 15:30:44 → 15 01:55:43 | 既有去噪器不接受某种条件时，可从去噪后的预测估计获取可微普通视觉条件的引导；限分割、物体等普通条件与实际计算开销，不作任意接口或质量保证。 |
| [2302.07194v1](https://arxiv.org/abs/2302.07194v1) | 14 17:02:35 → 15 01:57:29 | 分数估计和生成分布恢复可依内在子空间维数而非像素总维；核低维线性支持和误差定义，不外推任意非线性流形。 |
| [2302.07241v1](https://arxiv.org/abs/2302.07241v1) | 14 18:40:26 → 15 01:58:35 | 将图像像素对齐的开放语义写入 3D 多视角地图，再分查询模态与空间支持；仅核普通桌面/家居知觉与地图，不能将检索到的语义当几何或可靠动作。 |
| [2302.07253v1](https://arxiv.org/abs/2302.07253v1) | 14 18:51:22 → 15 01:58:53 | 以共享能量下降决定层间更新，而不是把自注意力和 FFN 的组合视为既定，核数学条件与实际任务差异，不称标准 Transformer 等价。 |
| [2302.07261v1](https://arxiv.org/abs/2302.07261v1) | 14 18:57:04 → 15 01:59:04 | 线性多变量扩散统一处理不同辅助状态与末态噪声，不需每个模型重推下界；核 BPD 相对固定扩散与质量未同步的范围。 |

## 分层排除和仍须定点裁的事件

- [2302.06706v1 §6.2–6.3](https://arxiv.org/html/2302.06706v1#S6.SS2) 收件 13 21:37:41Z，登记 15 01:45:56Z；同作者 2022 [PlanBench v1](https://arxiv.org/html/2206.10498v1)已有普通方块规划失败，[v2](https://arxiv.org/html/2206.10498v2)已有自行规划和人类独立基线。**拟入同族实质新增对照，不重报早结论**：本窗才见把模型提议交 LPG 的修复实验和带/不带提示的人组比较。600 个方块题的平均编辑距离 7.22，最终平均长度 11.7；原文无同条件 LPG 无 seed 的净加速对照。人组正确数 17/23、18/22，时间和负担未达统计显著，不称已证人类增益。不借后来 GPT-4 结果，权限定于普通规划评估。
- [UKnow 2302.06891v1](https://arxiv.org/abs/2302.06891v1) 完整摘要贡献为新闻知识数据的五种单元、转换与基准；只要没有证明单元设计相对旧组织改变跨模态训练选择，不因题录规模或基准数准入。仿真安全、医学、生物和 ICT 宽结果不取正文。
- [Anthropic 研究页](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models) 标 `publishedOn=2023-02-15`；移植 CMS 同时生成午夜 UTC 元字段，只保官方日期标签，不报真实时分。精确 [2302.07459v1](https://arxiv.org/abs/2302.07459v1) 收件 15 04:25:40Z 在下一公告批，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2302.07459) `registered=2023-02-16T01:49:49.000Z`，北京 02-16；机构摘要与已链接论文同机制家族，若要据机构事件认定首次公开实证，须日期可核的历史原页/原发稿及正文，当前不从迁移页重建或将 v1 改归本窗。仅核防御性偏差评估，不展开受限范例。其政策 memo 标 4 月，不补本日。
- 该机构线索已定点复取 [同题 /research/ URL CDX](https://web.archive.org/cdx/search/cdx?url=anthropic.com%2Fresearch%2Fthe-capacity-for-moral-self-correction-in-large-language-models&from=20230201&to=20230315&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=15)和[同题 /index/ URL CDX](https://web.archive.org/cdx/search/cdx?url=anthropic.com%2Findex%2Fthe-capacity-for-moral-self-correction-in-large-language-models&from=20230201&to=20230315&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=15)，2023-02-01～03-15 均为 HTTP 200 `[]`（`anthropic-moral-{exact,legacy}-cdx.json`）。需能核定时间与正文可见范围的当日历史页面、官方发布或同版原始稿才使机构事件可进一步采用，不以目录或晚近摘要页重建。
- Google [Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-14T16%3A00%3A00Z&published-max=2023-02-15T16%3A00%3A00Z&max-results=50) 一项，[Robotics 旧作回顾](https://research.google/blog/google-research-2022-beyond-robotics/) 原 `2023-02-14T12:48:00.007-08:00` 即北京 02-15 04:48；其中 [RT-1](https://arxiv.org/abs/2212.06817v1) 已在 2022-12，[Performer-MPC](https://arxiv.org/abs/2209.10780v1) 已在 2022-09，回顾未显示本窗训练/控制实验新增，8ms 数字不另当新运行结果。
- Meta Newsroom 两条属宣传或广告披露，不采机制。FAIR 精确窗 CDX 空，[后邻实际回放](https://web.archive.org/web/20230215232405id_/https://research.facebook.com/publications/)在北京 02-16 07:24:05，可见十张卡片；其中标 02-15 的 Tekin 等四作者家居物体重排与 [1 月作者 v1](https://arxiv.org/abs/2301.09854v1)为同核心，目录标签不等首发。首页不代同期后续分页。OpenAI RSS 1,492 项裁窗 0，Seed 当年四类型各 `total=0/has_more=false`，GLM/ERNIE 日窗 API 403；只限各自入口，不规避、不作覆盖断言。
- FAIR 近邻 HTML 的实际 “Load More” 路由是 `/publications/page/1/?s`（首屏已取 10 项）。[该路径 CDX 通配](https://web.archive.org/cdx/search/cdx?url=research.facebook.com%2Fpublications%2Fpage%2F1%2F%2A&from=20230214000000&to=20230217000000&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=30)为 HTTP 200 `[]`，精确路径的 Availability 请求 TLS 35、无 HTTP 响应。恢复所需的是当窗可复查分页响应、等效的历史索引或同窗具名技术原件，不是当前站点重建的列表。
