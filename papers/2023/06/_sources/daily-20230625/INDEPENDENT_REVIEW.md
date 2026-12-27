# 2023-06-25 Daily：独立整日复核

复核者：Wegener（非作者）。结论：通过。只核北京时间 2023-06-24（UTC `[06-23 16:00, 06-24 16:00)`）、一项 WebGLM 版本与 14 日源，不将窗外组织发布继承到本窗。

## WebGLM 确版

- 独立实取 [GitHub API](https://api.github.com/repos/THUDM/WebGLM/commits/8e0cd293fee4c8ef957b159cbf9bdc041054433f)与[原补丁](https://github.com/THUDM/WebGLM/commit/8e0cd293fee4c8ef957b159cbf9bdc041054433f.patch)：八文件，父版 `3383eebbf8822ca94dde2e4f1354a6b9808244f1`，author/committer 字段同为 `2023-06-24T15:01:16Z`（北京 23:01:16）。[确版 README News](https://github.com/THUDM/WebGLM/blob/8e0cd293fee4c8ef957b159cbf9bdc041054433f/README.md#news)独立标 06-24 Bing 支持、06-14 研究发布，不把提交时刻叫实际首发，也不重收论文。
- `arguments.py` 新增默认 `serpapi` 的 `--searcher`，`load_model` 经 `WebGLM`、`ReferenceRetiever` 传给 `create_searcher`；[注册模块](https://github.com/THUDM/WebGLM/blob/8e0cd293fee4c8ef957b159cbf9bdc041054433f/model/retriever/searching/__init__.py#L1-L11)先无条件导入 [SerpAPI 实现](https://github.com/THUDM/WebGLM/blob/8e0cd293fee4c8ef957b159cbf9bdc041054433f/model/retriever/searching/serpapi.py#L5-L8)，缺 `SERPAPI_KEY` 立即 `exit(0)`，Bing 选项不等于免旧凭据。[Bing `_parse`](https://github.com/THUDM/WebGLM/blob/8e0cd293fee4c8ef957b159cbf9bdc041054433f/model/retriever/searching/bing_search.py#L58-L71)成功条目 `snip=None`，无结果可能返回 `None`，而调用方先迭代 `search_results` 再查 URL 数量；连空结果也不能由注解断言等价。静态阅读，不运行搜索或浏览器；不签召回、容错、时延或端到端可用性。
- 5 分及加深审阅成立：不是只增加连接器名字，而是同时暴露选择接口、导入依赖及返回兼容三条独立边界。[Ch76 现有正文](../../../../../books/part-07-agent/76-rag.md#online-retrieval-pipeline)按获准候选、证据筛选、rerank、打包与引用拆开；源切换不使下游证据等价。本版是具体代码兼容反例，不改变书稿架构或采用标准，保留仅报告。

## 公告与来源

- 重取 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230623160000&to=20230624155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest)：56 条、三摘要 6/46/4。实取三组首 02:01:54/02:06:31/02:12:00Z，组尾 [11:36:02](https://web.archive.org/web/20230624113602id_/https://arxiv.org/list/cs/new)、[15:38:45](https://web.archive.org/web/20230624153845/https://arxiv.org/list/cs/new)、[09:34:47](https://web.archive.org/web/20230624093447id_/https://arxiv.org/list/cs/new)。按 `<dt>` 主 Abstract ID 实复算各 230/57/152，总 439，旧榜顺序 SHA `e4b369ca9a9c4783c591df59b56e831184da687f6dd4b593d88b1e8cde1f50a8`。[窗后新榜](https://web.archive.org/web/20230626045147/https://arxiv.org/list/cs/new)为 Mon 06-26 的 180/45/135。DataCite 同窗指定发行方 `registered` 重取 0 条、无下一页，不能替原榜或排除修订。未逐项扩扫窗外题录。
- 按报告逐行核停止范围，取证切片覆盖 14 个源：OpenAI RSS 本窗 0（1,481 条）；Anthropic 旧 News 的两条六月日期为 13/29，不能替同期 Research；Google 月档实取 12+4，HALP 官方原文明确指向已有视频 CDN 技术，不作 KV 证据，DeepMind 的 RoboCat/07-11 夹界不替 Publications。复读作者节点保存的四个精确 CDX 原始空响应（OpenAI、Google、DeepMind、Seed），不将本次连接失败记成新的空响应。
- FAIR 独立实取 23:41:40、00:47:39、03:25:40Z 三份同序精选，末档 07:55:57Z 仍超时。核 [Animated Drawings](https://arxiv.org/abs/2303.12741)旧作者版本，卡片日期不替技术发布；其余同序卡按原范围隔离，不称机构全集。独立重取九个 GitHub 明定分支切片，均实际 `commitGroups=[]`，涵盖 Qwen、DeepSeek、Moonshot、Z.ai、Baidu、MiniMax，不代替博客/研究档。Seed 实取 10+1 与英语 Blog 0；MiMo 发行人原件只约束该模型线；腾讯从未访问。
- 窗外反侧：[作者公告](https://github.com/zai-org/GLM-130B#news)标 ChatGLM2 发布 06-25；[作者权重历史](https://huggingface.co/api/models/THUDM/chatglm2-6b/commits/main)最早分片 `06-24T17:01:07Z` 已为北京时间 06-25，两类事件均不进本窗；只核版本界，不认定完整制品精确首发秒。外部恢复只按 §5 对应来源或具名项；既有候选日期不动。
