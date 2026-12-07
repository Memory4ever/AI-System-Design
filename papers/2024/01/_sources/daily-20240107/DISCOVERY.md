# 2024-01-07 Daily 独立发现记录

北京时间来源日 2024-01-06，UTC `[2024-01-05T16:00Z, 2024-01-06T16:00Z)`。2026-12-03 13:24–13:32 +08:00 检查。尚待机构入口收尾、非作者校准与日级验收。未用 Catchup，暂停混元未访问。

## arXiv：当窗看见的是旧榜，不是同日新发布

- [本窗 05:02:35Z](https://web.archive.org/web/20240106050235id_/https://arxiv.org/list/cs/new) HTTP 200，767466 bytes，SHA-256 `eebd872641b7ac6aea37f04699324dfc5569ca2d3fdfb0a26bf1f8e74441ec19`；[15:01:52Z](https://web.archive.org/web/20240106150152id_/https://arxiv.org/list/cs/new) HTTP 200，767404 bytes，SHA-256 `21df367e5cba67a16bdcfcac84d00155c96c74711463fc241cb35f4046cbd937`。H1 都是 Computer Science，三段仍统一署 Fri, 5 Jan 24，206 New、27 Cross、168 Replace。与[前一日 05:02:43Z 原榜](https://web.archive.org/web/20240105050243id_/https://arxiv.org/list/cs/new)核对各段抽取后的所有 ID、栏目、题名、分类和能读到的摘要，三份均相同，401 独立身份无增减。早档 HTML 哈希不同并无三栏内容变化，不把快照时间当 01-06 公告。
- [DataCite 同窗登记查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2024-01-05T16:00:00Z%20TO%202024-01-06T15:59:59.999Z%5D&page%5Bsize%5D=2) `total=0,totalPages=0`，[前窗阳性对照](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2024-01-04T16:00:00Z%20TO%202024-01-05T15:59:59.999Z%5D&page%5Bsize%5D=2) 为 526；[原 OAI `cs` 的 01-06 查询](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-01-06&until=2024-01-06&set=cs)是明确 `noRecordsMatch`，不是请求空串。OAI 是仓库维护日期，登记也不是全局首公开；三者相合支持本窗没有新的例行 CS 公告，不能证明所有科研入口为零。
- 去重样本：`2401.01952` New 与 `2312.12728` Replacement 同为 01-05 榜跨日留存，在本日不计新作或新修订。不对旧榜重扫题摘，不改原事件窗口。

## 已实查的机构入口与代表排除

- OpenAI [News RSS](https://openai.com/news/rss.xml)逐项转 BJT，01-06 无项，最近 01-04 WHOOP 案例和 01-08 新闻分别在前后窗。必要时用 Research 同期原件核 RSS 未覆盖的具名技术项，不能推整源为零。
- Google [Research 1 月归档](https://research.google/blog/2024/01/) 起于 01-08；[Publication 01-06T09:46:06Z 原档](https://web.archive.org/web/20240106094606id_/https://research.google/pubs/)在本窗，响应为 gzip、解压 175470 bytes，见 15 个不同 `/pubs/…/` 详情路径。列表卡不能用年月/快照时间当首公开。具名效率线索 [MetaMix](https://research.google/pubs/metamix-meta-state-precision-searcher-for-mixed-precision-activation-quantization/) 要定点查精确正文及首发，暂不入选。DeepMind p10 的两张近邻 2024-01 卡只有月级摘要，尚未用它们决定本窗。
- Baidu [技术博客 CDX exact 路径](https://web.archive.org/cdx/search/cdx?url=ernie.baidu.com%2Fblog%2Fzh%2F&from=20231225&to=20240107&output=json&filter=statuscode%3A200)返回空数组；这是一条路径无存档，不等用户当窗无新的技术公开。恢复需要可读日级目录或具名原件。
- DeepSeek [LLM GitHub `/commits` 窗口](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM/commits?since=2024-01-05T16:00:00Z&until=2024-01-06T15:59:59Z&per_page=100)返回空；只核当前可读主线提交时间，不证没有当日公开推送其他对象。`2401.02954` 技术稿提交于 01-05T18:59Z（本窗），编号不在实际 Friday 旧榜，不能按提交接为本日。恢复课题是后来公告或有更早可核原始正文的实际日。
- Seed 官方 2024 [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=false&count=20&page_token=0) 与 [项目内容接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&order_desc=false&count=20&page_token=0) 升序第一页分别给 total 52/43、`has_more:true`、`next_page_token:20`，无条目数组，未完成日冲突核验；响应总数不代按日核题，待补可读目录或具名文章。

恢复点：先查已见的 Google 项目当日公开字段以及剩余机构的历史发布；用户暂停源只在授权恢复时处理。无可签收的整日日报结论，也未作零候选承诺。

## 当窗续跑：发现与原件止点

- OpenAI [01-07 Research 右邻回放](https://web.archive.org/web/20240107102020id_/https://openai.com/research) 334,778 B，实为 Research index，前列机构研究为上一年 12 月；配合本窗 RSS，限这两个可见入口。Anthropic [01-19 Research 近档](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)实读 98,272 B，最新 `publishedOn=2024-01-14T22:10Z`，当时首页不是 01-06 精确目录。Meta [01-02 FAIR 近档](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/) 246,589 B 为 Research 精选，不能代当窗论文库。DeepMind P7 当前所列近邻 01-04/01-10 跨过 01-06；当窗 Google 普通论文库有实际原件但缺日级字段。具名 [MetaMix 的 Google 论文卡](https://research.google/pubs/metamix-meta-state-precision-searcher-for-mixed-precision-activation-quantization/)与 [arXiv v1 2311.06798](https://arxiv.org/abs/2311.06798v1)同题、同作者和同核心精度搜索，后有 [AAAI 2024 出版正文](https://ojs.aaai.org/index.php/AAAI/article/view/29212)；没有本日新增事件的证据，不以同期索引现身当作首发或重要修订。
- Qwen [官方 Blog 末页](https://qwenlm.github.io/page/9/)与[旧站 01-30 原档](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)界住较早 Qwen 研究帖与 01-23 更新，只据已列博客。Moonshot/Kimi 近窗主站查无可读本日技术目录，现平台 Blog 不含 2024-01。Z.ai 官方 Research 近档落 2026，历史发版/主题搜索未找到跨窗可定日原稿；不据现站否定当时全部工件。DeepSeek 单仓当窗主线此前实查为空，其它注册官网档案仍不覆盖本窗；`2401.02954` 当窗是 v1 提交，不按双重时间口径列候选。
- Seed 按真实前端的 `x-tt-locale: US` 重读 2024 年论文目录 `0/20/40` 至 `has_more=false`，实返 19/18/10，47 个唯一实体而非 `total=52`；最早 01-19，01-06 无返回项。两语种博客各可见两项且窗外，未返内容仍是外部限制。[百度官方千帆更新表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 2024 年 1 月段实际邻接 01-04 和 01-12，不代技术博客日索引。MiniMax [中文 API p9](https://www.minimaxi.com/api/news?page=9&locale=zh)实返末五项、最早 2024-10-23；2024 年 1 月的公司里程碑不等于 01-06 技术发布。小米只按 MiMo 历史不适用；暂停混元未访问。

## 端侧主线与表外定点

围绕实际发现的 Mixtral 量化讨论及端侧 runtime 兼容性信号触发[官方 llama.cpp 主线页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-05&until=2024-01-07)，首批 19 条跨窗两端，按 `committedDate` BJT 取 7 条；没有遍历开发支线。定点核精确差异：

| 主线时间（BJT）与版本 | 贡献或排除理由 |
| --- | --- |
| 00:02:06，[1bf681f：graph_compute 状态](https://github.com/ggml-org/llama.cpp/commit/1bf681f90ef4cf37b36e6d604d3e30fc57eda650.patch) | 原上游 [whisper.cpp #1714](https://github.com/ggml-org/whisper.cpp/pull/1714) `mergedTime=2024-01-03T13:39:44Z` 已有此错误状态，01-06 仅下游落地。函数从 void 改 bool，Metal `MTLCommandBufferStatus` 未 completed 时不再断言并返回 false，wrapper 可传递失败；CPU/CUDA 包装仍返回 true。不保证 llama 应用层已经消费此值、重试、回滚或所有后端都报告失败。 |
| 00:02:06，[91d3887：Metal 预编译资源](https://github.com/ggml-org/llama.cpp/commit/91d38876dfa10332359ac671b62353aeceb448d3.patch) | 生产者 CMake debug 分支与运行时 bundle 查找统一 `default.metallib`；SwiftUI 移除单独自定义预编译规则，没找到预编译资源时仍走已有源码路径。路径识别不是着色器计算、速度、更宽 GPU 支持或自动重编译保证。与 #1714 不是同一问题。 |
| 23:12:59，[#4797 SwiftUI EOS](https://github.com/ggml-org/llama.cpp/commit/c75ca5d96f902564cbbbdd7f5cade80d53c288bb.patch) | 将 EOS 查询由 inference `context` 改为 `model`，保持 `n_cur==n_len`。目的是使调用对象符合当前 C 接口，不改采样、EOS 训练或所有客户端的关闭协议；本报告仅采用历史 binding 修复。 |
| 00:04:40，[#4134 OpenBLAS pkg-config](https://github.com/ggml-org/llama.cpp/commit/eec22a1c6378d9a013943cbddb4330c0da621442.patch) | 先找 `openblas64`，未找到时回退 `openblas`；这只是在该构建分支定位包名，不证明调用者和库具备相同 integer width 或设备/模型可互换。按兼容性信号核后，未见该版另引入数学、服务或 ABI 适配机制。 |
| 00:02:06，[d061bf9：Q2_K 位率注释](https://github.com/ggml-org/llama.cpp/commit/d061bf9405cc5fd50792fb2dbdff9c9ea53d6bf9.patch) | 2.5625 改 2.625 是注释，块字段与静态大小检查不变；只作具体计量纠正，不写成新量化方案或整个模型的 bpw。 |
| 00:02:44、17:40:24，Nix 和 translate 示例 | 打包拼写、示例脚本改进；不增运行机制和可归因实证。 |

[Mixtral 量化实验讨论 #4800](https://github.com/ggml-org/llama.cpp/discussions/4800)近窗页标 Jan 6，但原 `datetime=2024-01-06T17:25:37Z` 实为 BJT 01-07 01:25:37，窗外。OpenChat [作者新闻](https://github.com/imoneoi/openchat#-news)列 01-06 版本更新，日期级可登记公告；[模型历史](https://huggingface.co/openchat/openchat-3.5-0106/commits/main)首次两条内容和权重均为 01-07 08:xx UTC，不据此回填本窗的权重公开事实。[后见模型卡](https://huggingface.co/openchat/openchat-3.5-0106)有相对 1210 的指标正负变化但未披露 0106 新训练/生成机制、预算消融；通用 C-RLFT 已在 [2023 v1](https://arxiv.org/abs/2309.11235v1)。标题、版本与非隔离评估不支持独立机制候选，不把缺参数当彻底未发布。若获当日精确技术变更和独立评价原件再只重开这一项。
