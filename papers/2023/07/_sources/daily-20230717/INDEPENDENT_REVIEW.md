# 2023-07-17：非作者复核停点

复核对象：[实际日报](../../17/README.md) §1–6，[作者发现记录](DISCOVERY.md)及 `/tmp/asd-d07317.EHU006` 的原件。北京 2023-07-16，UTC `[2023-07-15T16:00:00Z, 2023-07-16T16:00:00Z)`。下列是首轮未通过时的检查记录；最终状态见[最终回执](#最终回执)。

## 唯一待处理的发布线索

**OpenLLaMA 3Bv2 的 PyTorch 制品公开日可界定在本窗。** [HF 仓元数据](https://huggingface.co/api/models/openlm-research/open_llama_3b_v2)初建是 `2023-07-16T00:39:43Z`，[权重上传 `9b22589`](https://huggingface.co/openlm-research/open_llama_3b_v2/commit/9b2258956245f94a09f3fd05e127572939072989)的记录是 `00:45:02Z`。[平台公开转换 PR #1](https://huggingface.co/api/models/openlm-research/open_llama_3b_v2/discussions/1)于 `08:53:54Z` 已注明转换同仓 `pytorch_model.bin`，且 [PR 分支原始提交链](https://huggingface.co/api/models/openlm-research/open_llama_3b_v2/commits/refs%2Fpr%2F1)为转换 `256b166`、只更新 README 的 `bce5d60`、上传 `9b22589`、初建 `f9ef7cc`。上下界均在北京时间 07-16。只签该 PyTorch 制品的公开日，不把 EasyLM 的提交日期单独当公开上界。

[作者确版 README](https://github.com/openlm-research/open_llama/blob/6e7f73eab7e799e2464f38ed977e537bae02873e/README.md)的 `07/15/2023` 小节写 `3Bv3`，但制品链接、模型分组、加载例子和比较表均为 `3Bv2`；不以未标时区的小节标题覆盖上述联合日期证据。作者原表比较同名 3B 与 3Bv2，v2 改用混合数据，结果并非单向（HellaSwag `0.49→0.52`、ARC Challenge normalized accuracy `0.37→0.36`）；不能将差异归因于某个单独数据源、同费或线上能力。请作者按确版补 §2–5 准入和处置，不能仍称没有确日线索。独核不预设 Books 新增。

## 可复用的通过与来源差额

- **ChatGLM2 INT4 排除通过。** 窄对读 `gdiff/pdiff/tdiff`，展平后的 activation 行数 `>8` 走旧展开再 `mm`，`≤8` 才调用 `quant_gemv`，不是请求 batch 数；prefix 投影的两端使用 KV 宽度，内部 hidden width 保留；tokenizer 关闭输出空格清理并显式 `unk_token`。只核 Python diff，不解码嵌入 CUDA 二进制或实跑。[GitHub README `9d50b01`](https://github.com/zai-org/ChatGLM2-6B/commit/9d50b01310ad8f489e07accab3f2089c77822e71.patch)把已有 INT4 入口提为主要示例，但没绑定 HF 新修订。07-16 的 HF 提交钟和较早旧权重公开讨论不能给三修订确定公开日；11-08 的 PR #20 和 08-02 后继链也不能把上界拉回目标窗。保留 §5 的确版公开事件重开条件，无 Books。
- **arXiv 日界结论通过，须同步原件。** 缓存 `oldmid/old2` 都是 225/39/130、合并按 ID 顺序 SHA-256 前缀 `9c66535a9399f702`；`new1` 是 238/32/130、`7570736166a1c7a4`，Memento `07-17 01:02:40Z`，窗外。另实际取回[窗首 07-15 16:07:46Z](https://web.archive.org/web/20230715160746id_/https://arxiv.org/list/cs/new)，同旧榜同哈希；窗前 13 秒亦同。[同窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230715160000&to=20230716155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest&limit=400)恢复 156 条、3 个响应 digest，其中两类有已解析完整原件；第三类代表 07-16 15:03:08Z 回放 429，不声称读过该类。DataCite 缓存的指定 arXiv 注册查询 `total=0`，仅辅助，常规公告不落本窗不等所有例外零。
- **机构范围已复算，须更新被恢复的分支。** OpenAI 1,481 条按北京日过滤确为 0；Seed 英文论文 10+1 已读完、邻接 06-13/08-28 北京日、Blog 0；10 个 GitHub 网页确有 9 个空提交组和上述 `9d50b01`，不代表机构无发布。Google Research 9 卡最近是 07-13/07-18；[窗内 20:58:06Z Publications 原件](https://web.archive.org/web/20230715205806id_/https://research.google/pubs/)实际返回 75,161 bytes、五条旧资源、无具日论文列表。DeepMind Publications 旧正址与 OpenAI Research、Anthropic Research、FAIR Publications 的本窗精确 CDX 重试为成功空索引，不是初次 TLS 或无发布证明。FAIR 当窗确为六个精选条目，不是逐日索引。其他缺可裁日档或暂停来源仍按外部限制处理，不扩大。

首轮复核范围不含受限材料或未定位的新来源。

## 最终回执

复核者：历史 Daily 独立复核（当前对话，非本日作者）。**整日通过。** 已逐段回读作者实际落盘的 §1–5；复用上面的日期、来源与排除证据，不重跑不变项。

- **候选与标准证据：** §1/§3/§4 对应同一项 OpenLLaMA 3Bv2 PyTorch 制品及同一北京公开日。重新检查权重提交树，确有 `config.json`、`tokenizer.model` 和 `pytorch_model.bin`；确认原 README 的 Training 与 Evaluation 对应数据分组，按 3B 与 3Bv2 两列复算 HellaSwag accuracy 0.49→0.52 与 ARC Challenge normalized accuracy 0.37→0.36。作者表的正反例支持分任务验收；不支持单组分、匹配算力或可迁移配比的因果结论。保留 2+1+2=5、标准完成；确日与名称核验不把它升为机制纠错或深入审阅项。
- **Books：** 实读 [Ch27「数据分布就是优化权重」](../../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)的 mixture 方程、各域梯度频率、多目标取舍和同预算复验要求。确定仅报告，未发现要修改的设计判断；无 Books 写入或 POST。
- **来源与收止：** §2 已同步 OpenAI/Anthropic/FAIR 空 CDX 与 Google 窗内旧资源页，并区分空索引、实际正文和仍缺具日目录。arXiv 三份窗内正文都是 225/39/130 的旧版；238/32/130 属窗外。未恢复的响应类别、机构缺档及暂停来源在 §2/5 均有明示边界和恢复点。ChatGLM2 INT4 仅作确版待确日线索，不进候选、Books 或覆盖结论。授权窗内未留可执行差额，不把外部保留项当无遗漏证据。
