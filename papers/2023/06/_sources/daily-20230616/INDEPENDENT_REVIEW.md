# 2023-06-16 Daily：窗口、来源和既有排除独立回执

复核者：Dalton（非作者）。北京 2023-06-15，UTC `[2023-06-14T16:00:00Z, 2023-06-15T16:00:00Z)`。先对[日报](../../16/README.md)与[发现记录](DISCOVERY.md)原有范围分项验收；作者完成新条后单独复核 OpenLLaMA 13B。**日级通过**，见[最后的确版与整日收尾](#openllama-13b-确版与整日收尾)。外部保留不算覆盖通过。

## 原榜、登记与主题停止

- 独立执行[严格窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230614160000&to=20230615155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=200)得 97 次、3 种摘要，分组 22/67/8；跨窗查询得 151 次，非本窗条目数。实际重放[窗首 06-14 16:04:19Z](https://web.archive.org/web/20230614160419id_/https://arxiv.org/list/cs/new)、[16:07:34Z](https://web.archive.org/web/20230614160734id_/https://arxiv.org/list/cs/new)、[17:11:36Z](https://web.archive.org/web/20230614171136id_/https://arxiv.org/list/cs/new)，覆盖全部摘要，再验[窗中 06-15 01:32:37Z](https://web.archive.org/web/20230615013237id_/https://arxiv.org/list/cs/new)、[窗末 15:45:24Z](https://web.archive.org/web/20230615154524id_/https://arxiv.org/list/cs/new)。均标 `Wed, 14 Jun 23`，逐组解析主 Abstract 链，291 New / 36 Cross / 193 Replace、520 个唯一 ID 完全同序；各组 LF 连接的 SHA-256 前缀为 `6cb9a4621064f3ff / 8a6d0f743290045a / 832add077083e530`。
- [窗后 06-16 00:44:14Z](https://web.archive.org/web/20230616004414id_/https://arxiv.org/list/cs/new)仍旧榜；[01:33:51Z](https://web.archive.org/web/20230616013351id_/https://arxiv.org/list/cs/new)与[05:42:51Z](https://web.archive.org/web/20230616054251id_/https://arxiv.org/list/cs/new)同为 `Fri, 16 Jun 23`、612/83/394且同序。[官方历史日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)列美东 06-14 周三为延期日，名义 20:00 EDT 对应本窗 06-15 00:00Z；这是日程方向核查，回放只界定可见榜，不取整点代实际切榜或各篇首发。
- [DataCite 同窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-14T16%3A00%3A00.000Z+TO+2023-06-15T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)页长 10、1000 均实返 `data=[]`、`total=0`、`totalPages=0`；同口径 06-16 16:00Z 起后一日正对照返回 1,378，[周五榜首 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.07973)实际登记 06-16 16:43:48Z，晚于原榜可见时刻。零仅是补检，不替代原榜、不排除没有新 DOI 的修订，也不关表外作者工件。
- 对架构/训练、运行时/加速、多模态、检索/Agent 关闭的是同一批旧榜的日期重叠，不是对 520 篇逐条给贡献结论。专类独立抽查 `cs.CL/AI/DC/CV` 的 CDX 精确键有效空，`cs.LG` 重取遇超时、其余部分路由 TLS 失败，不拿失败记空。没有因此派发旧榜或窗后新榜队列；未用 Catchup。

## 两个具体排除

- **Google 06-15 端侧扩散博客：同一家族，本窗没有独立技术增量。** [六月官方档](https://research.google/blog/2023/06/)的 06-14/15/18 邻接及[作者博客](https://research.google/blog/speed-is-all-you-need-on-device-acceleration-of-large-diffusion-models-via-gpu-aware-optimizations/#results)均实读。与 [2304.11267v1 §§3.1–3.3、§4](https://arxiv.org/html/2304.11267v1#S3)对读：GroupNorm/GELU 专用 shader、部分 softmax 融合、形状/硬件限定的 FlashAttention、Winograd 的算力与内存取舍早已存在。博客写 SD 1.5、512×512、20 步、2,093 MB 权重/84 MB 中间张量、不到 12 秒；前稿是 SD 1.4，Samsung S23 Ultra 整图 11.5 秒，Table 1 的毫秒是单次 UNet，最后一行也已有 2,093/84 MB。数字重合不是独立复现、同配置对照或相同质量；博客没有披露足以增立机制或 Books 处置的新延迟分解、接口或版本实验。v2 的 [06-16 17:04:09Z](https://arxiv.org/abs/2304.11267) 是窗外提交，不倒用。
- **WebGLM：前窗已知，不重复判技术。** 作者 [README News](https://github.com/THUDM/WebGLM#news)明确 06-14 发布代码和论文。新请求前窗回放遇 TLS 后，定点独立解析已有的 [06-14 01:09:34Z](https://web.archive.org/web/20230614010934id_/https://arxiv.org/list/cs/new#item258) 与 [15:57:45Z](https://web.archive.org/web/20230614155745id_/https://arxiv.org/list/cs/new#item258) 两份原始回放的 `item258`，均为 New `2306.07906`，[该 DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2306.07906) 06-14 01:01:08Z 仅补强、不是首发钟。ChatGLM-6B 网页过滤实际返回的消息和图片两条，按原 offset 为北京时间 06-14 15:04:38 / 15:03:09，早于本窗；同窗 REST 为空。用作者发布与前窗原榜定日，不把 GitHub 日期过滤行为当公开依据，也不签前窗自身的证据或 Books。

## 14 行来源的停止及隔离

| 来源 | 实际复核范围、保留及恢复 |
| --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,481 条，本窗 0；近邻 06-13 / 06-28。CDX 两份均取到：新增恢复[18:00:23Z](https://web.archive.org/web/20230614180023id_/https://openai.com/research/) gzip 原件，解压后与[22:40:07Z](https://web.archive.org/web/20230614224007id_/https://openai.com/research/)去 overview 后 20 个研究路径逐项同序。过程监督[官方日期](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision/)是 05-31。仅关闭可见 RSS/索引，非历史全集。 |
| SRC-ANTHROPIC | Research 同窗 CDX 有效空；[06-13 政策](https://www.anthropic.com/news/charting-a-path-to-ai-accountability)和[07-11 Claude 2](https://www.anthropic.com/news/claude-2)日期及性质与记录相合。News 精确重取 TLS 未当空；需要具日同期 Research 或具名技术原件。 |
| SRC-GOOGLE-AI | Google/旧 DeepMind Publications 精确键有效空；Google Blog 两页的近窗切片与上述排除实核，DeepMind News 第 11 页及 06-12 / 06-16 作者页只作日期夹界。要补覆盖，须具日历史 Publications 或具名原件，不以博客代全量。 |
| SRC-META-AI | FAIR 根 6 档；独立取首、中、末三份，六出版卡同序。四份早期动画/视觉原件及 [PAIR 作者早稿](https://arxiv.org/abs/2203.11027)可定位，磁盘故障卡是领域应用；[Meta Blog](https://ai.meta.com/blog/?page=6) I-JEPA 06-13、Voicebox 06-16 仅时间夹界。Publications 精确键有效空；等具日同期目录或有实际差额的确版，不签精选页以外。 |
| SRC-QWEN | Qwen Blog 和根同窗精确 CDX 有效空；Qwen main REST 空；Qwen-VL REST 重取 404 后改读同窗 GitHub 页面原始 `commitGroups=[]`。需带日历史技术目录/具名发布。 |
| SRC-DEEPSEEK | 官方根 CDX 有效空、DeepSeek-Coder main 同窗 REST 空；仅限点检入口，不能推机构不适用，等同期具日目录或作者发布。 |
| SRC-MOONSHOT | 旧平台和当前注册 Kimi Blog 精确键均有效空；`.github` main、项目站 master 同窗 REST 空；需同期具日技术原件。 |
| SRC-TENCENT-HUNYUAN | 用户授权暂停，全程未访问或替代；只有解除暂停才重开。 |
| SRC-ZAI | 注册 Research 精确键有效空；ChatGLM-6B 同窗网页和 REST 差异、两条窗外 WebGLM 已按实际日期隔离。需具日旧 Research 目录或另有具名确版。 |
| SRC-BYTEDANCE-SEED | Research/Public Papers 精确键有效空；[英语官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=10&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)用 US 头实计 10+1，末页 `has_more=false` 且空 token，日期夹 06-13/08-28；博客终页 0。当前回填不是同期证据，要原档或可定日的首发材料。 |
| SRC-BAIDU-ERNIE | 注册中文博客 CDX 重取有效空；ERNIE main 网页 `commitGroups=[]`，develop 同窗 REST 空；不是旧发布全集，等具日文件。 |
| SRC-XIAOMI-MIMO | [发行人报告 p.3](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)确认 2025-04 的首个开放推理模型，只对注册的 MiMo 线不适用。 |
| SRC-MINIMAX | 英文、中文、Agent Tech Blog 注册键同窗 CDX 均有效空；MiniMax-01 main 同窗 REST 空。只关点检入口，需同期可定日技术资料。 |
| SRC-ARXIV | 同窗 97 个索引、全部 3 个摘要的样本、首中末旧榜、窗后换榜和登记补检如上；限定已核主题及公告，不外推作者仓或专类无事件。 |

以上链接定点支撑已有筛选和停止水平；外部保留不得支撑正面证据、候选、Books 或无遗漏断言。作者增量主稿已同步 OpenAI 的两份同序索引及 Google 相同 2,093/84 MB 的数值重合边界；两条处置未变化。

## OpenLLaMA 13B 确版与整日收尾

- **日期与身份通过。** [作者发布记录](https://github.com/openlm-research/open_llama#06152023)确指正式 13B / 1T 的 06-15 发布，与 06-07 的 600B 预览分开。独立重取 [PyTorch 历史](https://huggingface.co/api/models/openlm-research/open_llama_13b/commits/main)和[首份完整确版树](https://huggingface.co/api/models/openlm-research/open_llama_13b/tree/d7f6a12aef16bbd50515f895a849b78db04daf6a?expand=true)，三片权重、索引、tokenizer 同见于 `d7f6a12`，仓记录 06-15 11:02:26Z，早先 initial commit 不含制品。[EasyLM 确版树](https://huggingface.co/api/models/openlm-research/open_llama_13b_easylm/tree/23a8e76f1099e559590fdfc8b7f379f0d93f9a29?expand=true)有检查点、tokenizer 与 vocab，仓记录 11:11:38Z；两个都是北京 06-15，只计一族。GitHub [公告文件改动](https://github.com/openlm-research/open_llama/commit/7293eb5f168506e7b191dcee806f73ac56fe9732)为 06-16 05:51:43Z；PyTorch / EasyLM tokenizer 替换分别为 06-16 00:47:27Z / 00:46:55Z。以作者日期与对应上传版本定日，不把 Git 时间写成外部可见的第一秒，也不为窗外替换另入本日。
- **确版行为通过。** 独立从 [d7f6a12 原件](https://huggingface.co/openlm-research/open_llama_13b/resolve/d7f6a12aef16bbd50515f895a849b78db04daf6a/tokenizer.model)与 [416e0f5 原件](https://huggingface.co/openlm-research/open_llama_13b/resolve/416e0f5f1990f8800f1e2e51eaaed78843a1b385/tokenizer.model)重取 534,194 字节文件，SHA-256 前缀为 `81c4a3c9a9bbad64` / `ab1b681ec7fc02fe`。一基第 534192 字节是唯一差额（0→1）；直接解析 ModelProto 是 `normalizer_spec.remove_extra_whitespaces` false→true，改该字段后完整 protobuf 序列化相同，32,000 pieces 同序；两棵 PyTorch 树按 Git object ID 对齐，也只变 `tokenizer.model`，权重及外部配置记录不变，未下载权重。SentencePiece 0.2.1 独立 encode/decode：`def f():\n return 1` / 四空格版本在首版是不同的 7/10 个 ID，四空格可还原；替换版两者同为 `[918,278,20940,13,1199,31822,31853]`，都只还原一空格。`a\nb` 两份都给 `[260,13,31842]` 并还原换行。以上不是 fast tokenizer、模型推理或 HumanEval，也不把项目 README 的泛称改成首个确版能力断言。
- **准入与 Books 通过。** 具体兼容性差额达到 2+2+2=6；制品行为/正确性变化按合同加深验证。实读 ROADMAP 的 `MODEL-TOKENIZER` owner、[Ch11「Normalization 与可逆性」](../../../../../books/part-02-model/11-tokenizer.md#normalization-与可逆性)内原文与规范文本往返的区别，以及[部署前的 token 兼容](../../../../../books/part-02-model/11-tokenizer.md)中 tokenizer revision、normalization、segmentation policy 与 checkpoint 的绑定要求。该例验证现有机制，不产生新长期规则或书稿改动。

复用上面的 14 个每日来源和两条排除，无须重扫；另表外这一族验收通过。非实质同步仅将制品上传提交与首次公开秒分开，并收束正文结论和状态；没有改候选日期。外部保留继续隔离，不用于候选、Books、正面证据或无遗漏保证。无剩余可执行项，签[日报 §6](../../16/README.md#6-复核)。
