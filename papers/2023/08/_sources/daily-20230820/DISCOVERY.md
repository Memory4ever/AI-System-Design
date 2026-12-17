# 2023-08-20 Daily：发现与筛选

执行时间 2026-12-16T10:25:09+08:00，只取北京时间 2023-08-19，即 UTC `[2023-08-18T16:00:00Z, 2023-08-19T16:00:00Z)`。无已验收当日正文或既有候选可继承；不恢复其他日期，不扫描周源。

## arXiv 官方依据与停止点

[同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[8 月延期原公告](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)；[CS 榜 CDX 日切片](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230818&to=20230820&output=json&filter=statuscode:200&fl=timestamp,digest)。美东周五 20:00 对应本窗，不是常规公告。目标窗没有该 URL 的 CDX 捕获；上一日快照仍显示 08-17 邻批。DataCite 窗内登记补检为空。

[DataCite registered 客户端窗查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-08-18T16:00:00Z%20TO%202023-08-19T15:59:59Z%5D&page%5Bsize%5D=10)返回 total=0；同窗 created 字段检索也为零，但登记索引不覆盖所有新版本，不能证明无临时替换。原榜最后一次可回放的相邻捕获为 [08-18 10:07:37Z](https://web.archive.org/web/20230818100737id_/https://arxiv.org/list/cs/new)，不能代替空缺时段。

## 具名筛选及复核样本

- 具名排除样本： [Levin Tree Search](https://deepmind.google/research/publications/21589/)、[EXPRESSO](https://ai.meta.com/research/publications/expresso-a-benchmark-and-analysis-of-discrete-expressive-speech-resynthesis/) 和 MuAViC 的目录日标是既有研究的再登记，已有更早正文/作者公告。新发现版本差额才定点重开。 [llama.cpp #2646](https://github.com/ggml-org/llama.cpp/commit/1f0bccb27929e261744c979bc75114955da49e98.patch)改 demo 默认提示文本及角色名；[#2649](https://github.com/ggml-org/llama.cpp/commit/f63564adfaa157ca387071d6b9a06cfaef0ef576.patch)改旧 xxd 的构建方式，不给出新的推理机制、兼容性数值或性能边界。

## 机构和按需入口

实际启用正文 §2 的入口：OpenAI RSS 按 `pubDate` 转北京时间比较半开区间；Seed 接口以 `x-tt-locale: US` 取得 `total=11, has_more=false`；Meta 仅读出版第 25 页同窗附近条目。GitHub REST 403 改用公开 GitHub HTML 的 commitGroups，依据 `committedDate` 过滤显示时区，后续以有日期的发布／合入确认公开事件。Moonshot master 与 ERNIE release/v1.5 实取有效分支，嵌入 JSON 窗内均无条目、无续页；只说明该分支。Qwen 与 ChatGLM2 空分组同理。可见 08-18 的 GGUF 预告不是本窗正式发布证据。

从[报告 §5](../../20/README.md#5-缺口与下一步)继续。

- 定点试查 CDX 精确路径 `arxiv.org/list/<category>/new`（`from=20230818&to=20230819&filter=statuscode:200&output=json&fl=timestamp,digest&limit=8`）：`cs.RO` 首次成功响应空集合；其余 11 个清单分类首次 TLS 建连失败，随后以并发 2 重试，11 个均实取 JSON 空集合。空集合是 URL 和日期查询的结果，不是论文覆盖或无公告证明；与日历、邻榜及 DataCite 独立记录。未用 Catchup。

## 送审前补核

- 机构 CDX 参数 `from=20230818&to=20230820&limit=8&filter=statuscode:200&output=json`：`www.anthropic.com/research`、`deepmind.google/blog/`、`research.google/pubs/`、`www.deepseek.com/`、`moonshot.cn/`、`www.zhipuai.cn/zh/research`、`seed.bytedance.com/en/research`、`ernie.baidu.com/blog/zh/`、`www.minimax.io/blog` 九条均实取空数组。已用现行栏目、作者仓/日志以及官方域「August 19, 2023 / 2023年8月19日 + 模型/训练/推理/评估」补找，索引结果的窗外噪声不承担覆盖证明。DeepMind 博客第 10 页可读的 RT-2/SynthID 项不在本窗；百度平台档 08-16 到 08-22 之间无 08-19。
- Seed 现行 2023 英文目录确定取得论文 11 项、无续页；同接口以 `article_type=2` 和 `3` 定点试查均返回成功、0 条、无续页。由于没有证据证明这两个枚举完整映射 2023 技术博客，不能由接口空响应关闭历史博客缺口。
- 三项机构去重补证：Levin Tree Search [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2305.16945)为 05-29 01:10:52Z，arXiv 最新 v2 提交 06-27；官网和早稿指向同一 context model 与 LTS loss，未新增窗内机制说明。EXPRESSO [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2308.05725)为 08-11 01:15:34Z，arXiv 仅 v1，Meta 日期项还是 26 风格和同一离散重合成 benchmark。MuAViC [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2303.00628)为 03-02 02:05:59Z，另有 03-08 作者公告，最新 arXiv v2 提交 03-07；Meta 同题名、同数据集。三个登记值只作窗前已公开的最晚界，不当实际公告时分。
- llama.cpp [第三项](https://github.com/ggml-org/llama.cpp/commit/2d8b76a110d76ff6b5728ff0af8477531e4db60e)为 README 的 Clojure 链接，与默认 demo 提示和旧 xxd 构建兼容一起排除，没有改变推理执行机制的证据。[vLLM #798](https://github.com/vllm-project/vllm/issues/798) 的 issue 创建为 08-19 07:28:41Z；当窗日志只支持某次 Ray/NCCL 初始化失败，不给受控归因、确版修复或通用配置结论。不扫固定周源。
