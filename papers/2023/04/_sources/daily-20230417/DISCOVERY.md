# 2023-04-17 Daily：04-16 北京时间判定

## 真实公告期与到期机构

- 窗口 `[2023-04-15T16:00:00Z,2023-04-16T16:00:00Z)`，取得 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230416&to=20230416&output=json&filter=statuscode:200) 收录的 [20230416010459 官方 CS 榜](https://web.archive.org/web/20230416010459id_/https://arxiv.org/list/cs/new)。实物见 [原页](20230416.arxiv.20230416010459.html.gz)；New/Cross/Replace 全部标 `Fri, 14 Apr 23`，页首尾 1–496。没有把这 496 条拿来筛选本窗口。[同期纽约公告规则](https://github.com/arXiv/arxiv-docs/blob/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)及[补齐当年延期的规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)一致：最后一个前置 slot 是周四 20:00 EDT、北京 04-14 08:00，下一个周日 20:00 EDT 在北京 04-17 08:00，晚于本窗结束。DataCite 同窗 `client.id:arxiv.content` 的 `registered` 查询是 1 页 0 登记，只作旁证。
- [OpenAI News RSS](https://openai.com/news/rss.xml)1492 项按 BJT 窗零；[Google Research Blog 日期窗 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-15T16:00:00Z&published-max=2023-04-16T16:00:00Z&max-results=50)总数 0；不替代元研究目录。
- CDX 精确 URL 参数 `from=20230415160000`、`to=20230416155959`、`output=json`、`fl=timestamp,original`、`filter=statuscode:200`、`limit=12`。OpenAI/Anthropic/Google/DeepMind/Qwen/DeepSeek/Kimi/智谱注册地址 200 空；Meta 旧 Publications 有 `20230416074122`，分别按 raw 和普通 [URL](https://web.archive.org/web/20230416074122id_/https://research.facebook.com/publications/) 重放 TLS 失败；Meta 新官网 CDX 200 空。Seed、文心和 MiniMax 中英文路线 000/TLS；Seed 2023 年筛 API 带 `language=en` 返回 total 0，无下一页，但没有历史覆盖资格；文心 develop GitHub API 403。
- 日期与模型/训练/推理概念的限域官方搜索没有提供第二个具名来源。OpenAI Developer Community 有同日地区标签的用户帖子，属外部文章线索，非 OpenAI Research；没有读取或引用论坛帖为模型证据。

## 具名排除：ChatGLM-6B 多卡接口修订

- 官方原始 [4f95c09a 补丁](https://github.com/zai-org/ChatGLM-6B/commit/4f95c09a3b505a5d8891ba2b5b3b6319390f52e0.patch)明确 04-16 条目和实质 diff。GitHub API 日期查询 403 后改用[官方主支日期页](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-04-15&until=2023-04-17)的结构化 commitGroups，按北京日期筛出 3 条：`ffcb1f9`、`90f2e47`、`4f95c09`，均只是提交线索。
- [GH Archive 2023-04-16 13Z 的 GitHub 公开事件批次](https://data.gharchive.org/2023-04-16-13.json.gz)流式解压，限 `repo.name=THUDM/ChatGLM-6B` 和 Push/Release/PR 类型。主支 PushEvent `id=28446363442`、`public=true`、`repo.id=613349035`、`created_at=2023-04-16T13:38:36Z`、`payload.ref=refs/heads/main`、`payload.head=4f95c09a3b505a5d8891ba2b5b3b6319390f52e0`、`payload.before=e182e13cf51474b5f5a445a5f024a144a941d701`（北京时间 21:38:36）。同一目标 commit 的分支事件有 dev_multi_gpu `28446357222` 和 dev `28446361183`，均同窗，不重复计。主支公告文字、精确代码与公开推送原事件互证；没有把 commit author time 当公开时刻。
- 重新从 [commit parent 90f2e47](https://raw.githubusercontent.com/zai-org/ChatGLM-6B/90f2e47f5456cfef637e2d7a5e2f88334d603e14/utils.py) 和 [4f95c09 精确代码](https://raw.githubusercontent.com/zai-org/ChatGLM-6B/4f95c09a3b505a5d8891ba2b5b3b6319390f52e0/utils.py) 做文本与 AST 对照。父版本已含 `load_model_on_gpus` 且 `auto_configure_device_map` 的 AST 两端相同；自定义地图、`load_checkpoint_and_dispatch` 和 offload 参数也没变。新版本直接暴露模型 helper、移去 tokenizer/temp_dir 耦合，把旧单卡包装移入 helper；更新后的默认单卡 helper 不再显式调用 `eval()`，但 Demo 仍调用。没有实跑，不断言实际 mode、性能或兼容回归。修订只作为局部接口变更排除，不写成首次多卡支持。
- 可代表性排除另计：同一 README 公告的 [INT8 制品仓元数据](https://huggingface.co/api/models/THUDM/chatglm-6b-int8/commits/main)列出 04-14 08:35:31Z 建仓、12:40:58Z 上传权重，均早于本窗；这些字段不证公开状态，但足以不把 04-16 README 当权重文件第一次存在。作为同一家族的制品公告记录，不单列新量化方法；若要采用制品首次公开，需要 Hugging Face 当期可读快照或官方发布记录。
- 与下一日报的去重/限制：当前历史明确后续 [01e6313 修改多卡加载](https://github.com/zai-org/ChatGLM-6B/commit/01e6313abf4122d789d6e68128856af52847b355)在 04-17 提交，仅作为不混版本的修订线索；此处不将后续修复算入 04-16 成果。实际运行、延迟、解码吞吐、硬件/输入、单/多卡同条件对照均未核，不可外推。

## Seed 年档再核

[官方 2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)分别用 `x-tt-locale: US/CN` 与文章类型 1/2。四路 US 论文、CN 论文、US 博文、CN 博文实返 11/0/0/0，均无续页；11 项 `ArticleMeta.PublishDate` 换算北京日期无 04-16，前后最近为 02-20/05-25。无 locale 或 `language=en` 误路由不能作为英文目录结果。现行可枚举切片不是同期完整出版物。
