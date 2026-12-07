# 2024-01-14 Daily｜发现与日界

本日由接力 `ASD-DAILY-2024-0102-RELAY` 的当前作者续做。报告窗口为北京时间 2024-01-13；以下记录不继承 01-13 报告的候选结论。

## arXiv：北京周六仍显示旧榜

用共享只读 CDX 缓存按 UTC 抓取日期定位，不把 CDX 索引当日榜。实际取到以下 `id_` 原样重放，并按 dateline、三个 `h3` 与 `dt/dd` 明细复算。各行 New / Cross / Replace 相加等于页首总数，且单页 ID 无重复。

| 快照 | 正文榜标 | New / Cross / Replace | 原件 SHA-256 |
| --- | --- | --- | --- |
| [20240113050258](https://web.archive.org/web/20240113050258id_/https://arxiv.org/list/cs/new) | Fri, 12 Jan 24 | 310 / 74 / 192 | `780b3d577923bca89c65748ae791a6dc7477a660a7e90981b6eeea4c83ae90ea` |
| [20240113234916](https://web.archive.org/web/20240113234916id_/https://arxiv.org/list/cs/new) | Fri, 12 Jan 24 | 310 / 74 / 192 | `17d0be0022fc18e6b24a60794c9580c261bd21699f5a43954ff74a55e63ab490` |
| [20240114050310](https://web.archive.org/web/20240114050310id_/https://arxiv.org/list/cs/new) | Fri, 12 Jan 24 | 310 / 74 / 192 | `eef5ca3f6aed69e1572ade7a5609b1dcb4705f5e25cc0a9acfb3580e3bbc8ddc` |
| [20240115050223](https://web.archive.org/web/20240115050223id_/https://arxiv.org/list/cs/new) | Mon, 15 Jan 24 | 260 / 46 / 160 | `c73a112fe98b85f5ed58bdae819f4f648efb417367876134e16ec5e89527fa13` |

[历史官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)不在 ET 星期五、星期六常规公告。北京时间 01-13 两侧的实际原榜均支持旧榜仍可见，故本窗不将三栏旧材料导入，也不把周一新榜移入。分别保留 01-15 ET 假日与上述北京 01-15 已发榜事实：后者是 ET 星期日的批次。无 Catchup、未把周末新提交当公开。

四个 UTC 抓取时间换算为北京时间依次是 01-13 13:02:58、01-14 07:49:16、01-14 13:03:10、01-15 13:02:23。按每个 `dt` 的材料链接计数（不计摘要正文里的交叉引用）：前三份共 576 条，三栏末条依次是 `2401.06129`、`2401.06098`、`2401.05254`；后一份共 466 条，末条为 `2401.06769`、`2401.06755`、`2401.06102`。四份均低于页面列出的 2,000 条显示上限，且含完整 HTML 尾部。本机复核镜像：前三份位于 `/private/tmp/asd-0114-cs-<抓取时间>.html`，第四份位于 `/private/tmp/asd240102-boards/20240115-20240115050223.html`；失效时用上表原档 URL 与散列恢复。

## 机构发现与日期邻项

- [OpenAI RSS](https://openai.com/news/rss.xml) 缓存 XML 的 `channel/item`（1,441 条）按原 `pubDate` 解析并换北京时间。窗口前邻 01-12 08:00 GMT 为 [Digital Green](https://openai.com/index/digital-green/) 场景介绍；后邻 01-15 08:00 GMT 是 [elections 说明](https://openai.com/index/how-openai-is-approaching-2024-worldwide-elections/)。该 feed 的这两个记录之间无 01-13 条目；不把 feed 当全部研究发布登记。
- [Google Research 2024-01 月档](https://research.google/blog/2024/01/)相邻原栏目日期为 01-12 AMIE / 01-18 ASPIRE，未列 01-13；AMIE 作者站的日期不预设为任意时区的精确时间，其领域实验不作本日报正面证据。DeepMind 正式论文入口仍需核查，不能由 Google Research Blog 的邻项替代。
- [Anthropic 官方原文](https://www.anthropic.com/news/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training)页面日期 01-14，arXiv 家族已标在 01-12 原榜 N77，二者没有提供本窗新公开证据。不把后来的介绍当论文二次首发，也不展开攻击材料；官方存档覆盖仍待核。

## 机构补检及停止理由

| 来源 | 本日实际探查 | 结果与恢复依据 |
| --- | --- | --- |
| Anthropic | [现官网新闻](https://www.anthropic.com/news)当前返回的是后期栏目，2024-01 只以已知 01-14 官方介绍定点回查；不把发布日期在 01-14 的介绍回填本日 | 待恢复覆盖本日前后并有原文章链接的新闻/研究档 |
| Google | [DeepMind News 第 9 页](https://deepmind.google/blog/page/9/)末为 01-17 AlphaGeometry，第 10 页接更早条目；[DeepMind Publications](https://deepmind.google/research/publications/)和 [Google Research Publications](https://research.google/pubs/)取得现有入口，未能从这两页恢复本日历史清单 | 有日期分片的历史出版物目录或同日作者页可定点恢复，不以 Blog 缺项代论文历史 |
| Meta | [01-19 近邻研究原档](https://web.archive.org/web/20240119022346id_/https://ai.meta.com/research/)有 Curated publications、LLaMA、NLLB 等策展内容，没有目标日时序列表 | 需原日研究/发布清单或有日期的可核原文；策展页不能作无发布证据 |
| Qwen | 博客[第 8 页](https://qwenlm.github.io/blog/page/8/)末为 01-25 Introducing Qwen-VL；[第 9 页](https://qwenlm.github.io/blog/page/9/)开头 01-23 Introducing Qwen，再接 2022，页底终止。[Qwen 仓库提交日切片](https://api.github.com/repos/QwenLM/Qwen/commits?since=2024-01-12T16:00:00Z&until=2024-01-13T15:59:59Z&per_page=100)实际返回空数组 | 在博客与此仓切片未发现本日主线事件，未断言所有 Qwen 仓库无动作 |
| DeepSeek | [DeepSeek-MoE](https://api.github.com/repos/deepseek-ai/DeepSeek-MoE/commits?since=2024-01-12T16:00:00Z&until=2024-01-13T15:59:59Z&per_page=100)和 [DeepSeek-LLM](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM/commits?since=2024-01-12T16:00:00Z&until=2024-01-13T15:59:59Z&per_page=100)的本窗 commit API 均返回空数组，当前 `/news/` API 文档页 404 | 只确认两项目的该次查询未命中；旧公告不能据此宣称空 |
| Moonshot | [旧站一月 CDX](https://web.archive.org/cdx/search/cdx?url=kimi.moonshot.cn&from=20240101&to=20240131&output=json&filter=statuscode%3A200)仅 01-18、01-29、01-31 三条；实取 [01-18](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)只有前端入口，无本日研究目录 | 需有历史日期和条目的研究/项目发版目录，不把索引称覆盖 |
| 智谱 | [Research 当前目录](https://www.zhipuai.cn/zh/research)没有本窗日切片；ChatGLM3 项目本窗对照 [f17ec026](https://github.com/zai-org/ChatGLM3/commit/f17ec0262a9e4657e3c55a7a11a40c788ecf3686) 的两处单行修改是修正文档 pip 参数及示例拼写，不改变模型/Agent 机制 | 项目变更作为代表性低增量排除；commit 时间不单证公开，本次不追不影响判断的公开日。机构目录需历史原件 |
| Seed | [当前论文页](https://seed.bytedance.com/en/public_papers)未暴露可复查的 01-13 条目；[作者说明](https://seed.bytedance.com/en/blog/bytedance-and-tsinghua-air-establish-joint-research-center-to-advance-industry-academia-research-collaboration-on-large-models)证明团队 2023 年已存在 | 不能标不适用；历史日期筛选和正文工件尚未闭合 |
| 百度 | [01-14 近邻原档](https://web.archive.org/web/20240114134503id_/https://yiyan.baidu.com/)仅是 1,812 字节的文心一言 JS 外壳；[ERNIE GitHub 日切片](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2024-01-12T16:00:00Z&until=2024-01-13T15:59:59Z&per_page=100)返回空数组 | 需当期技术目录、保有数据的接口原件或具名官方公告 |
| MiniMax | [01-12 近邻原档](https://web.archive.org/web/20240112065154id_/http://minimaxi.com/)实取 379 字节、标题「我的网站」，不含研究清单；[现行 Blog](https://www.minimax.io/blog)只有新近内容 | 恢复旧官方研究列表或本日具名原件才重开，不以 200 状态号算覆盖 |

### 补取并收口

- Anthropic [新闻 01-17 原档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 的第一屏从 Expanded legal protections 回到 2023 旧项，SHA-256 `c7304496ce3d24c11e16253e9e1bcb8d8cd5efff79615e9969400a968dbe55a8`；[研究 01-19 原档](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)第一项为标 01-14 的作者介绍，其后回到早期材料，SHA-256 `e3b7758797d7d543b4d5849b2aaaa9d8c2e8e4cbb2984e484e0d3090d3252684`。新闻与研究不是同一排序；两入口只核邻日可见段，不做全站无遗漏保证。
- Seed 原 [2024 论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=false) / [2024 博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=false)用官网公开 US/CN locale 与升序，批量 20。论文 US 页偏移 0/20/40 实返 18/17/12，CN 同三页都不返实体，总数均声明 52；博客 US 0/20 实返 1/1（声明 31），CN 0/20/40 实返 0/2/0（声明 43），末页 `has_more=false`。US 论文最早字段 `1705593600000`（北京 01-19），这些接口可见项无本日命中，但剩余差额不是零；目录日期也不代原论文首发。
- 本窗无已核触发的按需入口。旧/后榜、日期检索碰到错年份的材料、策展目录和常规小修不触发会议/发布的全站扫描；发现真实同日重要触发可只补该项。

作者侧当前切片已处理到待非作者复核；无可列本日候选。对缺历史实体的入口，仅在出现本日原始目录、带时间的官方发布/修订记录或同行可核的历史工件后重开对应来源。混元继续停止。
