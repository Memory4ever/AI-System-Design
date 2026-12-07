# 2024-11-04 Daily：原始发现记录

实际检查：2026-12-02T17:32:18+08:00。报告窗口为北京时间 2024-11-03，即 UTC `[2024-11-02T16:00:00Z, 2024-11-03T16:00:00Z)`。只处理本窗月度定向入口，不复用 Weekly 结果或 arXiv Catchup。

## 日程与检查停止点

- [2024 年适用的 arXiv 官方文档](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)是截至 10-31 的最新修订；无美国东部周五/周六常规公告。前一批 10-31 20:00 EDT 为北京时间 11-01 08:00；下一轮 11-03 20:00 EST 为北京时间 11-04 09:00。复算跨夏令时，不把纽约日标签当北京时间。官方 2024 日历未列本窗例外；两份官方列表历史响应分别于 UTC `20241102160339`、`20241103161247` 捕获，均显示 11-01 列表，而非本窗新公告；捕获时间是盘点依据，不当作首公开时刻。该证据覆盖常规事项，不证明罕见站外首发不存在。
- [OpenAI RSS](https://openai.com/news/rss.xml)：倒序 `Thu, 31 Oct 2024 10:00:00 GMT`（ChatGPT Search）和 `Wed, 13 Nov 2024 00:00:00 GMT`（企业应用）相邻。[SimpleQA](https://openai.com/index/introducing-simpleqa/) RSS 为 10-30，是另一窗外资料。RSS 边界不外推到机构全域。Anthropic 校验 [News 原响应](https://web.archive.org/web/20241102224151id_/https://www.anthropic.com/news)（北京时间本窗内重放锚点，`publishedOn` 最新 10-31）；[Research 11-06 重放](https://web.archive.org/web/20241106134958/https://www.anthropic.com/research)的对应日期字段最晚 10-30，不能视作完整卡片。另核[近窗 API 发布记录](https://platform.claude.com/docs/en/release-notes/overview#november-4-2024)；11-01、11-04 日标均不是 11-03，没有具名的独立公开字段改变归属。
- [Google Research 2024/11](https://research.google/blog/2024/11/)可见日期为 11、12、13、14、19、20、21、25 日；[DeepMind Blog p8](https://deepmind.google/blog/page/8/)的 10 月音频研究与 11 月科学栏目分开，AI for Science 不纳入，未还原对应历史论文切片。[Meta AI Blog p11](https://ai.meta.com/blog/?page=11)包含 10-31、11-08、11-19 等；[FAIR](https://ai.meta.com/research/)未找到目标日完整主题目录。现站索引与本窗真空不是同一结论。
- [Qwen RSS](https://qwenlm.github.io/blog/index.xml)中上侧 `Tue, 12 Nov 2024 00:00:02 +0800`，下侧 `Thu, 19 Sep 2024 00:00:04 +0800` 及同日其他 Qwen2.5 发布。DeepSeek [API 更新档](https://api-docs.deepseek.com/updates/)识别 09-05 V2.5、12-10 之间边界；[作者公告](https://www.deepseek.com/en/news/deepseek-v2-5/)确认 V2.5 为 09-05。只限相应公告流，不把仓库活动或当前页推荐项当新技术。
- [Kimi Changelog](https://platform.kimi.com/blog/posts/changelog)查看 09-30 至 11-04 间；[作者仓组织](https://github.com/MoonshotAI)与模型/Agent 查询未取得可验的当日发布。[智谱 Research](https://www.zhipuai.cn/zh/research)和 [GLM-4-Voice](https://github.com/zai-org/GLM-4-Voice)仅用于确定作者/范围，仓 API 请求 403 后转公开项目页；项目页不是当日公告依据。MiniMax 中英 Blog 回到 2025-01-15 作者公告，非 11 月连续切片。不要从页面或 API 缺资料推零。
- Seed 的两个 `publish_year=2024&count=20&page_token=0&order_desc=true` 请求带 `x-tt-locale: US`。type1 响应 `has_more=true`、`next_page_token=20`，总数 52；已夹窗：11-04 ID126 → 10-27 ID138 → 10-24 ID125，后续页更旧。本窗无条目；type2 可见英文响应为 12-12 ID2450、10-11 ID2456，当前覆盖仅限这一返回列表。没有将接口 total 当作已读条数或任意语言通告数据。
- [百度千帆 2024 年 11 月变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)定点读取 11-01、04、05、07。11-04 是调优支持算法的超参配置变化，非 11-03；11-05 是另一 SDK 事件。仍不替代文心历史技术博客。MiMo 当前公开源及首代作者仓在当窗尚不存在；腾讯混元与指定 Google/OpenReview 项按授权停查。

## 代表性排除及触发边界

- 独立复核恢复三份 HTTP 200 历史目录：[Meta FAIR 20241109195127](https://web.archive.org/web/20241109195127id_/https://ai.meta.com/research/)、[Google Publications 20241107184410](https://web.archive.org/web/20241107184410id_/https://research.google/pubs/) 和 [DeepMind Research 20241102142829](https://web.archive.org/web/20241102142829id_/https://deepmind.google/research/)。可识别各自页面，但正文未得到 11-01～09 的 ISO 或英文日历日期字段，不以 HTTP 200 当日切片完整。Seed 额外检查英文 p20（论文无 10-26～11-04 项、技术空终页）及中文 p0 邻接；ID126 `1730649600000` 恰在北京 11-04 00:00，非本窗。
- ChatGPT Search 是已确认的 10-31 官方发布，不凭后续转述进本窗；11-01 Claude 3.5 Sonnet PDF 支持/token counting 与 11-04 Claude 3.5 Haiku 文本 API 归不同日期，不混合模型发布与接口启用。
- [11-04 Meta 新闻](https://about.fb.com/news/2024/11/open-source-ai-america-global-security/)是机构授权与使用说明，不披露新 Llama 模型训练、推理实现或可比评价。Seed 11-04 `ID126` 是次日的目录线索，须由真实正文归属判定；不能作本窗候选。
- 来源只扫 Daily 分组与确有文稿/发布线索的定点入口，没有触发全站会议、常扫每周项目或开放网站清单扩池。暂无可核本窗内候选，受阻来源按日报 §5 单独隔离。
