# 2023-08-14 Daily：发现与筛选

本次只取北京 2023-08-13，即 `[2023-08-12T16:00:00Z, 2023-08-13T16:00:00Z)`。历史补跑工作范围仅 08-14～20，授权路径只含各日正文和该日来源记录。

## arXiv

- [同期公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)显示美东周六 20:00 无常规批次。北京时间 08-13 周日不接收该时段的常规新发、cross-list 或修订。 [08-17 延期公告](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)不影响本窗。
- [原榜 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230813&to=20230813&output=json&filter=statuscode:200&fl=timestamp,digest)返回 47 次捕获（不是论文数）。[20230813060231](https://web.archive.org/web/20230813060231id_/https://arxiv.org/list/cs/new) HTTP 200，New/Cross/Replacements 均为 Fri, 11 Aug 23，共 416 项；窗后 [20230814095054](https://web.archive.org/web/20230814095054id_/https://arxiv.org/list/cs/new)三段转为 Mon, 14 Aug 23。邻批不列物料队列；未使用 Catchup。

## 具名首批及其他来源停点

- [llama.cpp #2590](https://github.com/ggml-org/llama.cpp/pull/2590)：作者声明修正 OpenLLaMA 3B MMQ 并减少无关架构模板实例；[确版](https://github.com/ggml-org/llama.cpp/releases/tag/master-f64d44a)落窗。旧代码的行首检查不保证后续偏移也合法；这个纠错改变低比特执行的形状验收，拟入选。排除 [#2594](https://github.com/ggml-org/llama.cpp/pull/2594)：补丁增加解析测试目标和固定符号表、规则元素断言，不改解析/采样运行时，没有报告新失效条件。
- [Qwen #181](https://github.com/QwenLM/Qwen/pull/181.patch)：日语 README 翻译/文档与既有 profile 合并，不改变权重或评估协议；另读 [460ea34](https://github.com/QwenLM/Qwen/commit/460ea3418b5696f04e1ddc998e3b6f5540ee1ca7.patch)，范围为 README_CN。 [#177](https://github.com/QwenLM/Qwen/pull/177.patch) 本窗主分支合入不能重计 08-12 的包装器版本；已对读全部 8 个 patch，含增量的是第 7、8 个；前者显式拒绝无效历史，后者关闭原有 `system` role 处理但 schema 未随之收窄，单独送兼容性校准；其它文档、配置字面值等不作新机制。Qwen `e7072a49` 的 commit date 转北京为 08-14 00:58:52，至少不以 GitHub 展示的 08-13 判落窗；检查 #184 主线合入另行定位公开制品。
- [Seed 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)取 `x-tt-locale: US`，`total=11`、`has_more=false`。Moonshot/ERNIE 误选 `main` 的 `currentOid=null` 已用实际分支复核：Moonshot 为 `master`，ERNIE 为 [release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-08-12T16%3A00%3A00Z&until=2023-08-13T16%3A00%3A00Z)，均为空分组、有效分支且无续页，不代替 2023 站点部署。无固定周源扫描。
- 目标日期 CDX 参数 `from=20230812&to=20230814&limit=8&filter=statuscode:200&output=json`：查询 `www.deepseek.com/`、`moonshot.cn/`、`www.zhipuai.cn/zh/research`、`seed.bytedance.com/en/research`、`ernie.baidu.com/blog/zh/`、`www.minimax.io/blog`、`research.google/pubs/`，均实取 `[]`。随后核对应现行官方入口/主题日期搜索、早期仓和博客邻项；没恢复同窗的完整历史目录。搜索结果不承担覆盖证明。实际可读切片见[报告 §2](../../14/README.md#2-来源覆盖)，精确外部恢复条件见 §5。
