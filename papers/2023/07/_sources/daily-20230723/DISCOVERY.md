# 2023-07-23 Daily：原始范围与停止点

只查北京时间 2023-07-22，自 UTC 07-21 16:00:00 至 07-22 15:59:59。登记补检包括末秒的毫秒。

## 同期公告和补检

- [当窗 CS 精确索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230721160000&to=20230722155959&output=json&filter=statuscode%3A200)为 119 个捕获；[窗前 07-21 15:41:39Z](https://web.archive.org/web/20230721154139id_/https://arxiv.org/list/cs/new)即有 Fri, 21 Jul 23 榜。[本窗首 16:05:34Z](https://web.archive.org/web/20230721160534id_/https://arxiv.org/list/cs/new)、[中间 07-22 00:27:57Z](https://web.archive.org/web/20230722002757id_/https://arxiv.org/list/cs/new)及[末 15:58:22Z](https://web.archive.org/web/20230722155822id_/https://arxiv.org/list/cs/new)同标题，按 `<dt>` 里的主 Abstract 链逐项得到 New/Cross/Replace 396/55/227。有序主 ID 678 个以 LF 拼接而无尾 LF，SHA-256 `fde2541f7ce22f47bbeb6b7c991f38cc98f9c84c7dcf1d96daf2e9ddbcda9161`。全页去重 `/abs/` 链为 698，另含说明或摘要引用，不能当榜单数；据真实批次排除当窗，不扩为逐篇队列。
- 窗后 [07-24 00:17:41Z](https://web.archive.org/web/20230724001741id_/https://arxiv.org/list/cs/new)仍给 Fri；[07-24 08:02:25Z](https://web.archive.org/web/20230724080225id_/https://arxiv.org/list/cs/new)为 Mon, 24 Jul 23，新旧榜顺序与主题不同。只用来确定确实能观察换榜，不宣称实际公告时刻。按 12 类主线不挪用已确认的上一公告；[历史日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)是非例行日的核对，不是单篇归属。
- [DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-21T16%3A00%3A00.000Z+TO+2023-07-22T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)确取指定发行人的 `total=0`、`totalPages=0`，不单独用于排除修订与无 DOI 来源。不用 Catchup。

## 机构与具名排除

- OpenAI 同期 Research HTML 的 `/research/` 路径移除 payload JS、overview 后为 20 个文章链接，第一条 [Frontier AI Regulation](https://openai.com/index/frontier-ai-regulation/)只标 07-06。RSS 当窗无条；两侧 [07-21 自愿承诺](https://openai.com/index/moving-ai-governance-forward/)与 07-26 Forum；同窗未查得改变所披露的模型或工程机制。后者不是将前者的新技术内容重新定日。
- Anthropic [旧官方 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)已有 7 月分段，核 07-11、07-26 的作者叶及旧 Research 精确键。07-21 联合自愿承诺为政策语境，不作新技术原件；缺 Research 独立日期索引，见 §5。
- Google Research 7 月列表两种页码实际相同九个路径，查询到末；[07-23 ICML 导读](https://research.google/blog/google-at-icml-2023/)属窗外，且参会汇总不能给单篇定首公开。[07-20 DeepMind 会议导读](https://deepmind.google/blog/google-deepmind-research-at-icml-2023/)亦窗外。同期旧 Publications HTML 公开引用 `/static/data/publications-d04b0ab0332fbe92d1e2b907684287a0e64d2b7c5aa2ba6105b7c2b192d043b5.json`，同日回放 404。保留叶而非空目录判断。
- FAIR 两端回放卡片是 [Pose-guided Diffusion 的旧作者项目](https://poseguided-diffusion.github.io/)、多人交互、Animated Drawings、既有检索、HDD 预测、点云直流。首卡的 [2303.17598](https://arxiv.org/abs/2303.17598)、[作者同期独立制品展示](https://www.youtube.com/watch?v=eV1jwq14lE0)分别是先前作者稿和 06-01 视频，网站精选不改归属。其余主要项目的作者稿 ID 具体为 `2305.20041`、`2303.12741`、`2203.11027`、`2212.01747`，均非本窗；HDD 是专域应用。旧独立出版目录无可读同窗档。
- GitHub 精确日期参数为 `since=2023-07-21T16:00:00Z`、`until=2023-07-22T15:59:59Z`；七个 main 切片 （Qwen/Qwen-VL、DeepSeek-Coder、MoonshotAI/.github、ChatGLM-6B、PaddlePaddle/ERNIE、MiniMax-01）及 MoonshotAI 项目站 master 均回显 `commitGroups=[]`。Seed 2023 官方英语论文 API 核到两页 10+1，没有中间目标日字段。未把历史入口不可达、声明月份或 GitHub 提交空等同全站零发现，不恢复暂停来源。
