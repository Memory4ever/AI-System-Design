# 2023-03-13 整日独立复核

复核者：Schrodinger（03-13 非作者；只写本回执，不修改作者报告）。

复核对象：[V3 日报](../../13/README.md)、[作者发现记录](DISCOVERY.md)及所引公告、机构原件与 API 响应。检查时作者日报仍为“进行中”。首批准入校准已覆盖 0 拟入选项、arXiv 的 3 个事件分段，以及来源/主题/排除理由分层的 8 个样本。没有打开旧宽榜作逐论文复审，也没有访问暂停的 Hunyuan。

## 已核实

- 日期：UTC `[2023-03-11 16:00, 2023-03-12 16:00)` 换算为北京时间 `[03-12 00:00, 03-13 00:00)`，正好是报告日前一完整日。窗内及右边界近邻回放同 SHA-256 `70d3898aec67edbae05bd3eb3229bc26d1191ee40fbb5aab2a5769eba6275776`，New、Cross-lists、Replacements 的公告头均为 `Fri, 10 Mar 23`；后续原榜为 `Mon, 13 Mar 23`。历史日程经 EST/EDT 换算亦无北京 03-12 例行公告。这不排除具名的非例行公开。DataCite `total=0,totalPages=0` 只核 v1 DOI 登记，不推断修订不存在。
- OpenAI [RSS](https://openai.com/news/rss.xml) 独立重取并解析全部 1,492 项的有效 `pubDate`，精确半开窗 0；RSS 不是全量历史 Research。Google 同版 `publications-61ae…` 独立回放 HTTP 404，可用性查询无快照；有壳不等有目录。Anthropic、FAIR、智谱、ERNIE、MiniMax 的近邻/现行接口只证明路线切片和恢复限制。具名 GPT-4、Claude、Stanford Alpaca 日期均窗外。
- Seed：独立重取官方年档 `publish_year=2023`，`article_type=1,2,3,4` 各请求第一页，四份均成功 `total=0,has_more=false,next_page_token=""`，回应 SHA-256 均为 `4bcd58e699b8255796548cbea508c3ec4c6c2773814f76b1a09b1089ea71b009`。另看[英文入口](https://seed.bytedance.com/en/public_papers)与[中文入口](https://seed.bytedance.com/zh/public_papers)只确认分别是现行 `en`、`zh-CN` 页面；这不是分别核完两个语言站同期目录。页面服务器配置的 `region=cn,vregion=China-North` 也不是论文地域覆盖字段。零结果限当前接口可见回填，不外推其他地区、语言、入口、字节团队或历史发布。
- 0 个确认候选、0 个必要 Books 写入维持；未发现应计为候选的具名反例。外部覆盖限制不得支持正面证据、Books 或无遗漏判断。独立运行 V3 校验通过；它未替代上述语义复核。

## 改正回读

`SRC-DEEPSEEK` 原以 GitHub 现组织创建日关闭官网范围，证据不足。作者已改为受阻；复查了同一次 Wayback 可用性响应和 2023-02-01 22:24:27 UTC 近邻回放正文，后者只是要求 JavaScript/Cookies 的中间页。现有 §5 逐项隔离、约束为同期可读官方题录或具名第一方技术稿及窗内日期后定点重开，未继续访问中间页脚本。Seed 现有日报申明“可见回填切片”，其语言/地区不外推的具体边界在本回执补清；作者归档时一并补到源表。§5 已命名本窗终态保留项，等作者状态翻转时移除已了复核待办。

结论：通过。批准作者在 §6 引用本回执、移除已了待办并按实况标完成；签字时未把尚为“进行中”的日报当成已落盘的完成状态。已独立复跑 V3 校验及范围内 diff 检查，实际 Books 改动不适用。
