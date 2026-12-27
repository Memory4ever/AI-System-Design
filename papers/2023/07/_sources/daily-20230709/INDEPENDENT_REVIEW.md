# 2023-07-09 Daily 非作者独立复核

复核者：Helmholtz（本日非作者）
结论：通过。最终裁决见[修订后复核](#修订后复核)；以下初审记录保留当时差额与原始依据。

只读 [日报实际稿](../../09/README.md) 和 [DISCOVERY](DISCOVERY.md)，范围为北京时间 2023-07-08（UTC `[2023-07-07T16:00:00Z, 2023-07-08T16:00:00Z)`）。核全 14 个登记行及表外一行的边界、全 1 个候选及具名 Ollama 排除；没有重跑旧榜的题摘/版差、按需整站或周来源。不使用 Catchup，不访问暂停源。不改主稿、Books、状态或 Git 索引。

## 公告与覆盖边界

- 重取 [精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230707160000&to=20230708155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=220)：27 个命中，3 个 WARC digest 的数量为 8、6、13。实际拆 gzip/HTML 复取 [03:00:55Z](https://web.archive.org/web/20230708030055id_/https://arxiv.org/list/cs/new)、[04:27:57Z](https://web.archive.org/web/20230708042757id_/https://arxiv.org/list/cs/new)、[04:34:13Z](https://web.archive.org/web/20230708043413id_/https://arxiv.org/list/cs/new) 和 [15:37:43Z](https://web.archive.org/web/20230708153743id_/https://arxiv.org/list/cs/new)：前三各代表一个 digest，最后是窗内末样本。四份均 Fri, 7 Jul 23，同一顺序的 New 260 / Cross 36 / Replace 188；直接按 `dt / a[name^=item] / a[href^=/abs/]` 比对 `(itemN, ID)` 三组数组全等。独立摘要按 `itemN<TAB>ID<LF>` 得三组 SHA-256 前 16 位 `8288632ef80cac1f` / `3e9241b7f4eb2cff` / `b9b08935b1163431`；键序直比是依据，不要求与未注明序列化的作者散列字节相同。
- [DataCite 精确窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-07T16%3A00%3A00.000Z+TO+2023-07-08T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)重取 `meta.total=0`。另以同窗 200 CDX 定点查 `arxiv.org/list/cs.<类目>/new`，CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 最终均为有效空 JSON（IR、MA 初次 TLS、复取成功）。因此确认现可重放宽榜未换榜，无独立窄榜原件；不以登记零、周末或窄键空替代四份公告实物，不声称全球零新稿或扫描上一公告 484 条。
- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)重解析 1,481 条，半开窗命中 0；`openai.com/research` 和带尾斜杠两键这次均为有效空 JSON。请更新 §2：仅 RSS 已查，Research 是待恢复的历史缺口，不再写成只发生 TLS。Anthropic 旧 News 精确键已可取有效空 JSON；替代的 [2024-01-17 官方 News 快照](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)解出 58 个不同 `publishedOn`，06-29 与 07-11 夹窗，支持这份目录切片，不证明 Research 站无遗漏。[Google Research 月档](https://research.google/blog/2023/07/)确为 07-07 和 07-10 夹窗；旧 `www.deepmind.com/research/publications`、无 www 和现 DeepMind Research 精确键均已返回有效空 JSON，出版目录缺口仍在。
- **Meta 有实物可继续。** [旧 FAIR 根 CDX](https://web.archive.org/cdx/search/cdx?url=research.facebook.com&from=20230707160000&to=20230708155959&output=json&filter=statuscode%3A200)重取到 5 个本窗快照。实读 [07-08 07:34:40Z](https://web.archive.org/web/20230708073440id_/https://research.facebook.com/)是 Meta Research 首页，有精选出版物和 News 链接，没有日级日期；两个主线样本可对回较早作者稿 [2303.17598](https://arxiv.org/abs/2303.17598) 与 [2212.01747](https://arxiv.org/abs/2212.01747)，不把首页出现当作新公开。首张回放仍 TLS，旧 `/publications/`、`/blog/`、`/news/` 及现行 Research/Publication 精确键为空。建议作者再核已有的中间根快照 `20230707231817`、`20230708023424`、`20230708045809`，比较是否有不同的相关卡片，并把“无有效 JSON”改为可重放首页与未恢复日期目录两层。
- 其余行逐项对照边界：Qwen、DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 是单键或单目录限制；Seed 是当前 2023 回填，不是同期发稿账；MiMo 的“不适用”只指该模型线；Tencent 继续暂停。未对这些行重新跑机构扫描。可执行的备选是按同一窗定点查已登记且有具体旧制品的 Z.ai 官方 ChatGLM2 主支/发布说明与 PaddlePaddle/ERNIE 主支/官方版本表，并分别记录提交字段、公开事件和是否只是旧支持；不得把同窗新发现归到下一天。其它行只有恢复可枚举官方日期目录或新的具名原件才重开，不反复追空入口。

## 证据与放行建议

- **1/1 候选可保留，限分发事件。** [PyPI 单版 JSON](https://pypi.org/pypi/chatglm-cpp/0.2.0/json)唯一件为 `chatglm-cpp-0.2.0.tar.gz`，2,502,582 字节，于 `2023-07-08T04:34:37.436295Z`（北京 12:34:37）上传。实取包校验 SHA-256 `490ec87dbe165879b0566068068791d1ff261442d8174dc72b612a419f3f7e90` 与 PyPI 一致；368 个归档条目含 `setup.py` 的 CMake 扩展 `chatglm_cpp._C`、`chatglm_pybind.cpp` 和 C++ 装载器，不含预构建 wheel、现成模型权重，也不含 README 引用的根级 `convert.py`。建议 §4 明写转换需另取匹配仓库版本，加包并不交付可直接装载的模型。包只作静态核读，未安装、构建或跑性能。
- [作者 PR #11](https://github.com/li-plus/chatglm.cpp/pull/11)的实际合并事件是 `052f962`、`2023-07-02T01:24:47Z`，说明和 diff 确认双模型已走统一 `Pipeline`，且 `model_type` / `version` 打破旧转换文件的加载兼容；PR 内亦已有 pybind 工作。0.2.0 的本窗增量是当前可核的 Python 分发，不是 Python 绑定、量化格式、兼容支持或模型的首次公开；不能据现存索引断言被删除制品从未存在。保留 5 分及“仅报告”：可回看 [Ch59 Registry 的逻辑模型及运行时兼容边界](../../../../../books/part-06-ai-infrastructure/59-model-registry.md#registry-的逻辑模型)，本包不产生新的通用机制，也不把 Xeon 测量外推到 Mac、质量或服务 SLO。
- **Ollama 确认窗外。** [原版 release](https://github.com/ollama/ollama/releases/tag/v0.0.1)实际 HTML `relative-time[datetime]` 是 `2023-07-08T17:25:48Z`，即北京时间 `2023-07-09T01:25:48+08:00`。仅证该发布事件，留 07-10 的来源窗；不签首公开，不扩大到 Ollama 其它版本，不阻塞本窗。
- 整日签署前：将本回执的实取来源与两项 §4 限定并回作者稿；完成上面的 FAIR 可执行回放和具名官方制品分流，剩下确需外部材料的入口再按合同隔离。格式校验通过只表示结构一致，不替代本回执，也不替代最后语义验收。

## 修订后复核

- **Meta：** 按 [DISCOVERY 末节](DISCOVERY.md#独立回执指出的具名核查)独立读取四个同期回放的 HTML。保留原始 href、按首见去重，再用换行连接，四份均 13 条、顺序全等，SHA-256 前 12 位均 `91a7ac669bf1`。13 是入口链接口径，含相对导航别名和一个站外链接；解析相对路径、限定旧 FAIR 域名再去重，四份仍是同序 10 条。不是 13 篇论文或日级发布。已见可重放首页与未取得带日期的目录分开，只有同期具日 Publications/News 或带钟的不同研究原件才改变判断。
- **ChatGLM2、ERNIE：** [ChatGLM2 主支实际切片](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-07-07&until=2023-07-09)的三条嵌入提交记录结合北京时间，唯 `7610833` 的作者及提交时间同为 07-08 10:31:56。其 [确版 patch](https://github.com/zai-org/ChatGLM2-6B/commit/7610833fb0fdd1ea355324a1d309d00ebb96bf95.patch)仅修改 `README.md` 的一对行，将邮件地址归一后相同；不记新许可、制品或模型机制。[ERNIE develop 指定日期切片](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-07&until=2023-07-09)实读无可见提交；结论限该 ref 和该页面，不外推其它分支或同期公告。两处只在恢复同期带日期的官方技术公告或作者制品时定点重开，不为已定性排除的提交另求首公开钟。
- **唯一候选：** 复用初审同一已校验 [0.2.0 分发](https://pypi.org/project/chatglm-cpp/0.2.0/#files)，仅复核归档目录与 README 的不对称：README 提到 `convert.py`，归档根下没有该文件；现稿 §4 已明确转换工具另取匹配仓库版本，同时保留无现成权重、无 wheel 和旧绑定/旧格式的边界。维持五分“仅报告”，无 Books 写后事项。
- **整日裁决：通过。** 前次已经核完的 arXiv 公告、14 个登记来源及表外制品、唯一候选和 Ollama 窗外排除沿用实证，不重跑。初审列出的实际可执行项已处理；剩余只等表中各自具名的同期目录、公告或精确制品，暂停源按原授权条件恢复。它们不支持候选、Books 或“无遗漏”断言，Ollama 不阻本窗。作者可将本裁决同步到 §6，并在 §5 区分外部保留项和窗外线索；本回执未改主稿、Books 或 Learning State。
