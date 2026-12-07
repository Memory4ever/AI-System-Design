# 2025-03-01 Daily：机构来源 B 独立复核

- **复核者：** Codex（本独立复核会话，非日报及 `SOURCES_B.md` 作者）
- **复核日期：** 2026-12-02，北京时间
- **结论：** 通过（限机构 B 来源停点、指定事件和保留项处置；非整日报 Coverage、Evidence 或 Books 验收）。
- **窗口：** 北京时间 2025-02-28，UTC `[2025-02-27 16:00, 2025-02-28 16:00)`。

按本日报适用的 [Research 合同](../../../../../docs/RESEARCH_CONTRACT.md)、[Daily 来源清单](../../../../../docs/RESEARCH_SOURCES.md#每日检查)和 [Report 合同](../../../../../docs/REPORT_CONTRACTS.md#6-复核)，对照[作者记录](SOURCES_B.md)及[日报](../../01/README.md#2-来源覆盖)的实际停点。核查 5 个来源和 1 个用户停查项，定点复核 FlexPrefill、Image-01、MiMo 首次推出和 ERNIE 定档/发布边界；未重扫所有分页、仓库、历史快照或其余机构，不验收其他 arXiv 分片。未访问混元或检索其替代，未重试或绕过被阻的 OpenReview 原入口，不使用 Catchup。

## 来源、实际停点与处置

| 来源 | 作者停点与本次独核 | 可签批处置 |
| --- | --- | --- |
| `SRC-TENCENT-HUNYUAN` | 作者与本次均按用户停查；本次仅核对本地记载，零原站访问、零外部检索、零替代。 | 保留停查，不写已检查或零命中；须用户解停才可重开。 |
| `SRC-ZAI` | 作者 Research 第 1 页止于 2025-12-09、第 2 页止于 12-07，未见可再取的历史页；中文 News 在 2025-08-25 和 2024-12-30 间跳跃，当前 release notes、官仓具名查找及已试档案均未补齐。复取[官方 Research 第 2 页](https://www.zhipuai.cn/zh/research?page=2)的公开 HTML，最早可见卡片日期仍为 12-07；[官方沿革](https://www.zhipuai.cn/zh/about)是里程碑，不是日级论文目录。 | 历史目录受阻。有明确晚期停点，无 02-28 日级覆盖；需要跨目标窗的带日期官方目录/历史 feed 或具名作者原件。具名原件只能关闭对应事件。 |
| `SRC-BYTEDANCE-SEED` | 作者论文 offsets `0,20,40,60,80`、Blog `0,20,40`。按同一官网接口、年份、倒序、`x-tt-locale: US` 复取[论文 offset 60](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=true&count=20&page_token=60)（15 条，UTC 03-19 16:00 至 02-24 16:00），只有 FlexPrefill 落窗；上下界样本为 TC-MoE（北京时间 03-01）及 Comet、SuperGPQA（02-27）。复取 [Blog offset 20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=true&count=20&page_token=20)（18 条，UTC 06-17 16:00 至 02-11 16:00），北京时间 02-25 BFS-Prover 和 03-04 SuperGPQA 之间无当日条目。末页 `has_more=false` 是作者实录，本次不重跑；总数字段不当实收数。 | 目录本窗有界检查成立；FlexPrefill 目录收录不等于论文首公开，另保留具名修订缺口。日报若保留总体「受阻」，应明确阻的是修订证据，不是 Seed 目标目录未读取。 |
| `SRC-BAIDU-ERNIE` | 复读[当前官方研究页](https://ernie.baidu.com/zh/research/) 18 张列表卡，最旧为 2025-06-30。作者已查旧 Blog 06-30 回放、11-03 索引，均未到目标窗；千帆 2025-02 月表止于 02-27，遇见的另一条 02-28 属 2024，不补本窗。02-28 定档定点检索仍未取得百度原帖；[北京科委 03-04 转载](https://kw.beijing.gov.cn/xwdt/kcyx/xwdtyqqy/202503/t20250304_4024238.html)仅交叉佐证定档线索，[百度智能云 03-16 原公告](https://cloud.baidu.com/news/news_463e8d84-17a5-40e0-a178-b5add18623e4)则独证 ERNIE 4.5/X1 正式发布不落窗。 | 保留历史目录及定档原帖缺口。只定档不准入，不把 03-16 发布或 06-30 开源回填；取得百度当日原帖或保存原作者、日期和正文的同期回放后只复判该条，取得近窗官方目录才重开覆盖。 |
| `SRC-XIAOMI-MIMO` | 独读[小米 2025 年一季度披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)，明确为 2025 年 4 月推出公司首款开源大语言推理模型 Xiaomi MiMo；[作者 Base 工件历史](https://huggingface.co/XiaomiMiMo/MiMo-7B-Base/commits/main)最早可见 04-29 `2295e30` 初始提交、04-29/30 模型初始化，与月份一致，不把提交时刻当公开时刻。 | `不适用`；结论仅限注册的 MiMo 公开研究线，并非小米此前无模型研发，也不是访问失败。 |
| `SRC-MINIMAX` | 作者英文 Blog 止于 2025-10-27，中文 Blog 与 Agent Tech 入口迁移；02-14 与 03-07 的中文 News 回放只给目标日两侧可见链接，03-03 英文详情回放及 03-06 平台旧文档未恢复正文。独读现在可见的 02-28 英文公告和当前同名接口文档，见下。 | 确认 Image-01 当窗公告但排除；历史目录仍部分缺失。需目标窗附近的官方目录正文、带日期 feed 或可读历史快照，不用单份公告关闭其他报道面。 |

## MiniMax Image-01：当窗公告，贡献排除

[官方英文公告](https://www.minimax.io/news/image-01)署 `2025.02.28`，称首款文生图模型已上线 API，列每请求最多 9 图和 RPM/TPM 限额，并有质量示例及价格主张。[现行 API 文档](https://platform.minimax.io/docs/api-reference/image-generation-t2i)只交叉核对 `image-01` 和 `n` 的接口含义，不倒推当时 API 版本或更早分区上线日。多图数是响应形态，限额是服务口径，均不能识别底层 batching、排队或硬件吞吐；公告没有生成机制、部署调度细节、可比 workload 和质量控制，无法改变多模态生成或 serving 的方案选择。复核接受排除、不评分、不进 Books。只有同事件的作者机制稿或可比性能原件会重开此判断。

## Seed FlexPrefill：四条时线，不合并为本窗首发

1. **已有公开家族。** 独立读同一条[已公开历史论坛回放（2025-03-16）](https://web.archive.org/web/20250316035527id_/https://openreview.net/forum?id=OfjIlbelrT)的 `__NEXT_DATA__.props.pageProps.forumNote`：`OfjIlbelrT`、`readers=["everyone"]`，同一标题、五名作者和按输入/head 选择稀疏模式及预算的摘要。页面 Published 显示 22 Jan，`pdate=1737562215342` 即 UTC 01-22 16:10:15.342、北京时间 01-23 00:10:15.342，支持至少 1 月已公开同一家族，不证明当时逐字内容。`odate=1728008565725` 和 `citation_online_date=2024/10/04` 是更早线索，非可核的首公开正文。
2. **Seed 目录收录。** [官方详情](https://seed.bytedance.com/en/public_papers/flexprefill-a-context-aware-sparse-attention-mechanism-for-efficient-long-sequence-inference)标 02-28；列表 `PublishDate=1740672000000` 即 UTC 02-27 16:00，正好是北京时间窗口下界。详情导向 arXiv，不是新的独立正文，也不提供修订变更单。
3. **OpenReview 当窗修改信号。** 同一历史回放 `version=2`，`mdate=tmdate=1740724797376` 即 UTC 02-28 06:39:57.376、北京时间 14:39:57.376；有 `Rebuttal_Revision` 和 `Camera_Ready_Revision` 邀请，PDF 路径尾为 `edab632a2af3db247483aa2ac696e374a2894aa9.pdf`。这组字段不说明哪一 edit 改了正文、何时公开或增量是否重要。作者记录现站 forum/PDF 验证、API 403、Revisions 仅 Loading、已查同路径历史回放不能提供修改前正文；本次不绕过这些入口。
4. **arXiv v1 公告为北京时间 03-03。** 复取[官方 CS 原榜回放](https://web.archive.org/web/20250303032139id_/https://arxiv.org/list/cs/new#item175)，题头 Monday, 3 March 2025，New #175 精确匹配五名作者及 `2502.20766v1` HTML；[较早回放](https://web.archive.org/web/20250303024350id_/https://arxiv.org/list/cs/new)仍为 Friday, 28 February 2025，无该 ID。[提交记录](https://arxiv.org/abs/2502.20766v1)唯一 v1 是 02-28 06:34:53 UTC，早于 note 修改约 5 分钟，但不是当日公开或旧 OpenReview 正文。[当时有效日程与发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)给最早 03-03 01:00 UTC（纽约 03-02 20:00 EST）；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2502.20766)为 `version=1`、`arxiv.content`、`findable`，`registered=2025-03-03T03:02:09.000Z`。两界均落北京 03-03，与原榜一致；不把任一边界字段或快照时刻改写为实际公告时刻。

### 旧版可恢复性：实际跑过的公开替代

- **新确认的可用制品：** [ICLR Proceedings 条目](https://proceedings.iclr.cc/paper_files/paper/2025/hash/03645743ea35690f30d795d6bac149a5-Abstract-Conference.html)的 [Supplemental ZIP](https://proceedings.iclr.cc/paper_files/paper/2025/file/03645743ea35690f30d795d6bac149a5-Supplemental-Conference.zip)可独立读取。流式列包只有 `ICLR_supp/readme.md`、`ICLR_supp/flex_prefill.py`；SHA-256 `c6f036c0ada3763ecf062ec59c0c0ca3559f8a57ce9a118dc08b91a90fe465ff`。README 自称投稿补充，代码 `get_active_blocks` 使用平方根 JS 距离与 `tau` 分支、按 `gamma` 覆盖选择块，印证成稿的两路 selector 与预算思想。包内 2024-10-02 文件日期只是归档元数据；未确立其与 OpenReview 某次 edit 的逐字对应或当时公开日。包不含论文、版差或随版实验表，不能关闭修订判断。未执行代码或复现实验。
- **其他具名替代已检查：** [第一作者公开条目](https://xunhaolai.github.io/publication/2025-02-28-flexprefill)有摘要，下载只指向同一 arXiv ID；URL 的 02-28 不是独立旧稿证据。[ICLR 成稿](https://proceedings.iclr.cc/paper_files/paper/2025/file/03645743ea35690f30d795d6bac149a5-Paper-Conference.pdf)及 [arXiv v1](https://arxiv.org/html/2502.20766v1#S3)可检查 §3 的设计，但不等同于修改前已公开的 OpenReview 正文，也未证明 ICLR 成稿与历史 note 所指附件字节相同。[作者仓库与 Releases](https://github.com/ByteDance-Seed/FlexPrefill/releases)未得当日具名 release。上述均非被阻接口的代理或替代访问。
- **签批处置：** `OfjIlbelrT` / `2502.20766` 为同一家族。已排除当窗首发；修改信号作为外部保留项，不能写成「重要修订」或「仅排版」。当窗不新增候选、不评分、不采为正面证据或 Books，不据此宣称无遗漏。只在获得能分辨 02-28 修改前后的两份精确稿，或能指明机制/评价变更与公开版本的作者原始 changelog 后，定点重开 §3、§4 及附录 C、E–G 的对照；若只改排版/元数据则关闭，有实质变化则按重要修订复核，不重计家族。潜在 owner 为 `INFER-PREFILL`（Ch43），本回执不验收或改变书稿。

此回执可用于日报 §2、§5、§6 的机构 B 合并：Seed 区分目录与修订，Image-01 排除，MiMo 不适用，Z.ai/百度/MiniMax 历史缺口和混元停查不归零。未改作者记录、日报、其他日期、Books、索引或 Git 状态。
