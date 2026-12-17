# 2023-08-30 Daily 来源记录

- 报告：[Daily Research — 2023-08-30](../../30/README.md)
- 来源窗：北京 2023-08-29 00:00:00～23:59:59；UTC `2023-08-28T16:00:00Z`（含）至 `2023-08-29T16:00:00Z`（不含）。检查记于 2026-12-16 11:20 北京时间；未用 Catchup，未访问暂停来源，未写 Books。

## arXiv 登记与同期边界

- [DataCite 页 1](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-08-28T16%3A00%3A00Z%20TO%202023-08-29T15%3A59%3A59Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)、[页 2](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-08-28T16%3A00%3A00Z%20TO%202023-08-29T15%3A59%3A59Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=2) `meta.total=1232`，实取 `1000+232`，DOI 去重仍 1,232，全为 `findable`，号码 `2308.13522–2308.14753`；UTC 注册 `01:58:21–02:27:06Z`。分类以 `attributes.subjects` 识别，可重叠：CL 66、LG 180、DC 11、AI 146、CV 179、RO 29、AR 6、PL 2、OS 0、PF 5、IR 23、MA 3。标题以语言模型、Transformer、量化、扩散、多模态、推理、检索、agent、训练/对齐、系统并行等为线索，摘要以大模型、加速和训练核心术语补漏，得 148 条初筛线索，不是候选。
- [原始公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)：正常周五 14:00 ET 后至周一 14:00 ET 的提交，最早周一 20:00 ET = 08-29 00:00Z/BJT 08:00；本日拟入选论文的确版提交都在该批界内，登记时刻给公开上界，无法由任一头单独证明原榜顺序或世界首公开。
- [CDX 模板](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230828160000&to=20230829155959&output=json&filter=statuscode%3A200&matchType=exact) 实取 `cs/new`、`cs/recent`、`cs.CL/cs.CV recent` 及 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 的 12 个 `/new`，均 HTTP 200 `[]`。即停止宽榜重试，保留精确分类榜及 Cross/Replacement 外部限制。[ScienceCast cs.CL `/3075`](https://www.sciencecast.org/digest_issues/3075) 页面题头 Tue 29 Aug 2023，20 IDs 范围 `2308.15022–2308.15459`，是下一批号段线索，不能补本日确版公告。

| 家族 / 确版 | UTC Submitted v1 | UTC Registered | 对接证据 |
| --- | --- | --- | --- |
| [LongBench `.14508`](https://api.datacite.org/dois/10.48550/arXiv.2308.14508) | 08-28 11:53:40 | 08-29 02:21:25 | [早期提交 0697c97](https://github.com/THUDM/LongBench/commit/0697c971e173343707dbc746f40e33d09a944a10) 08-15；[论文及代码增量](https://github.com/THUDM/LongBench/commit/f77be4c3e82dc6fadaab548066b85edfc9227fd1) 08-29 01:23:24Z |
| [EdgeMoE `.14352`](https://api.datacite.org/dois/10.48550/arXiv.2308.14352) | 08-28 06:56:08 | 08-29 02:17:49 | DOI 标题与 v1 HTML 标题不同，版本路径和 ID 固定 |
| [FwdLLM `.13894`](https://api.datacite.org/dois/10.48550/arXiv.2308.13894) | 08-26 14:36:30 | 08-29 02:07:11 | DOI 标题与 v1 HTML 标题不同，`FwdLLM` 方法与同一 ID 相符 |
| [MagicEdit `.14749`](https://api.datacite.org/dois/10.48550/arXiv.2308.14749) | 08-28 17:56:22 | 08-29 02:27:01 | [Seed 初稿文件历史](https://github.com/magic-edit/magic-edit.github.io/commit/7d23d29af50946f053479975b8f74800347d4b30)证明内容存在不证明公开；[精确站点 CDX](https://web.archive.org/cdx/search/cdx?url=magic-edit.github.io%2F&from=20230827&to=20230902&output=json&filter=statuscode%3A200&matchType=exact)最早 `20230829161459` 已跨北京日。GH Archive 08-28 06Z 的单小时文件没有该仓事件，不证明其他时段无早发。 |
| [Confucius `.14034`](https://api.datacite.org/dois/10.48550/arXiv.2308.14034) | 08-27 07:53:00 | 08-29 02:10:27 | v1 PDF §§4–5、7.3–7.6，入选数据选择与反事实对照，不采运行授权 |
| [RDDM `.13712`](https://api.datacite.org/dois/10.48550/arXiv.2308.13712) | 08-25 23:54:15 | 08-29 02:02:56 | v1 §§3、4.2 Fig.4/Fig.6 及 Appendix C，保留负例，不采用一般路径无关结论 |
| [UniPT `.14316`](https://api.datacite.org/dois/10.48550/arXiv.2308.14316) | 08-28 05:38:43 | 08-29 02:16:59 | v1 PDF §§2–3.1 和表 3，与 LST 分开；内存差额有质量非单调反侧 |

## 机构与工程确版

- **复核纠正**：Archimedes 核实 `2308.14306` 确属北京 08-29 的 arXiv 公告，但 [v2 撤回说明](https://arxiv.org/abs/2308.14306v2)指出存在扭曲结果的变量问题，[v3](https://arxiv.org/abs/2308.14306v3)进一步确认实验数据有重大问题。按研究合同撤回其 v1 准入，保留原日期，不以旧表格或其退化结果作为正面证据或采用到 Books；下文的旧准入申请由本条取代。ZhuJiu 维持范围排除：有三种量尺，但未查到以同题、同批模型输出作三种量尺交叉校准。

- 独立定点追查：[ScienceCast cs.CL 的 Mon 28 Aug 切片](https://www.sciencecast.org/digest_issues/3044)由 /3075 的相邻期指针恢复，实取 17 个 ID，范围 `2308.14306–2308.14683`；LongBench `2308.14508` 和作者同日证据吻合。该切片不是官方原榜，也不代 Cross/Replacement。新增 `2308.14306` 的 [v1 §3 与 Table 2](https://arxiv.org/pdf/2308.14306v1)固定输入而同改任务格式和提示，首发提交 08-28 04:57:07Z，[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.14306)为 arxiv.content / findable / 08-29 02:16:45Z，按上文规则把公开日限定在北京 08-29；新增一项待独立准入。ZhuJiu `2308.14353` 的 [v1 §2](https://arxiv.org/pdf/2308.14353v1)确实分别采用规则指标、ChatGPT 打分和人工对战，但仅把已有方法并置，未核到同被测样本人口的三路量尺对照；由同族模型生成题干与评分也不能视为独立污染或偏差控制。保留中文基准这一应用事实，不收为项目通用机制。对临床和金融应用只核范围；`2308.14683` 的题摘只见分类域应用和任务 F1，不以单域防护效果签通用可靠性，未拉取样例。

- Google：同日 DeepMind 与 Vertex 对 SynthID 限量试用一致；Vertex 页保留的精确发表字段 BJT 08-29 14:36:53。Google Research SayTap 的脚接触接口在 [2023-06 v1](https://arxiv.org/abs/2306.07580v1) 已有，不重复候选。TPU v5e [专题公告](https://cloud.google.com/blog/products/compute/announcing-cloud-tpu-v5e-and-a3-gpus-in-ga?hl=en) `published_time=2023-08-29T12:00:57-07:00`、[Next 总稿](https://cloud.google.com/blog/topics/google-cloud-next/welcome-to-google-cloud-next-23?hl=en) `12:01:37-07:00`，分别为北京 08-30 03:00:57/03:01:37；会议是否更早公开须独立锚点，不按美西题头倒填。专题正文是 TPU v5e preview、A3 next month，不采用 SEO 摘要中不加时态的 GA。
- Seed：2023 `article_type=1,count=20,page_token=0,order_desc=true` 实取 11 条且 `has_more=false`；论文目录唯一附近项为 MagicEdit 08-28，2023 博客列表 0、无下一页；原始 HTML 与早公开发布时点分判。
- Phind：由 [HF commit API](https://huggingface.co/api/models/Phind/Phind-CodeLlama-34B-v2/commits/main) 得 `66a980e` 21:29:09Z，卡 `30b5cd7` 21:34:18Z，权重 `29c3be6` 21:42:54Z，随后 merge `949f61e` 21:43:01Z（都为 08-28 UTC）。[讨论 API](https://huggingface.co/api/models/Phind/Phind-CodeLlama-34B-v2/discussions) #1/#2 21:50:04/21:58:57Z 给公开上界，不采声称的训练数据争议；#4 08-29 03:28:54Z，Phind 回应 04:04:33Z 与 04:23:17Z。
- llama.cpp：[限时 commits API](https://api.github.com/repos/ggml-org/llama.cpp/commits?sha=master&since=2023-08-28T16%3A00%3A00Z&until=2023-08-29T16%3A00%3A00Z&per_page=100) 返回 9 项：#2439 与 #2870 保留机制及版本边界；#2873 usage、#2869 文档、#2859 build、debug quiet、pipefail、#2857 YAML 和 #2832 locale 不立新家族。#2839 实际 merge 08-27 18:50:23Z，北京 08-28，已经不在本窗；没有倒改其他日报。
- Qwen：定点 [Chat `2d34a29`](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/2d34a2921f3b621fe18d7395a7e448da9c57f708)、[Chat `1fb8c15`](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/1fb8c15e1ad1d0d4d5a17b550776d28a3f7ef028) 与 [base `c552448`](https://huggingface.co/Qwen/Qwen-VL/commit/c552448e5ac68b13eb2135292781c34e3befe238) 为 08-28 18:12:54/18:13:48/18:14:12Z，固定 `tokenization_qwen.py` 文件对 parent 比较含字体加载、改缓存来源、base 同步；[Chat `a3d284e`](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/a3d284e60f9c8298ed4c7fe6683f6dc1acff4c6c) 08-29 15:21:44Z，`modeling_qwen.py` 仅增加 `input_ids is not None` 条件。只将导入副作用/离线兼容性作窄准入，均未执行代码，不从其中推断安全事件。
- 其余机构：公开目录取到内容；接近界包括 Anthropic 08-08、Meta 08-25 与 08-30、DeepSeek 10-23、Kimi 2024-05-29、ERNIE 产品表 08-25。目录缺口不解释为机构无公开研究。混元未访问。
