# 2023-07-03 北京日窗：确版修订差额

对应 [日报](../../04/README.md)。从当日 Replace 的位置回到 arXiv 官方完整版本史，再对读精确 HTML。提取并逐段比较可读正文、表格文字、caption；未声称图片二进制、TeX 或运行制品等价。所有处置是作者初判，待独立复核。

## arXiv Replace

| 当版序号 | 前版 → 窗内版；窗内版收稿字段（UTC） | 对读结果 |
| --- | --- | --- |
| #296 Fairness without Forgetting | [v2](https://arxiv.org/html/2110.05367v2) → [v3](https://arxiv.org/html/2110.05367v3)；06-30 14:52:42 | 双方各 104 条可读正文／表行／caption 逐项无变化。关本窗技术差额，不等于旧稿不相关或二进制同一。 |
| #335 MAGE | [v1](https://arxiv.org/html/2211.09117v1) → [v2](https://arxiv.org/html/2211.09117v2)；06-29 15:30:25 | 各抽取 328 段/表行/caption；可读内容仅致谢机构名称不同，方法与实验表未见差额。不把同家族重新列入；不从可读文本相等推广为所有原件字节一致。 |
| #353 UPop | [v2](https://arxiv.org/html/2301.13741v2) → [v3](https://arxiv.org/html/2301.13741v3)；06-30 03:25:27 | 两版各 323 段/表行/caption 逐项相等，未见剪枝策略、训练或对照新增。仅核旧版与当版，不能把 v1 到 v2 的可能变化算入本日。 |
| #336 Accuracy Boosters | [v2](https://arxiv.org/html/2211.10737v2) → [v3](https://arxiv.org/html/2211.10737v3)；06-30 12:42:50 | 实质修订。v2 §4 表 3 是 WMT16 En→De 的 Transformer-Base，v3 §4.2 表 3 改为 IWSLT’14 De→En；v3 文本选择块大小 64，比较 6-bit、4-bit、后期/敏感层提升位宽和 FP32。v3 §§2、4.2 报告的算术密度来自解析面积模型（§5 是相关工作），不是实测训练吞吐。新版比较不能直连旧表数值；后续 v4 的硬件/实验不回填。 |
| #383 Federated Prompting | [v1](https://arxiv.org/html/2304.13911v1) → [v2](https://arxiv.org/html/2304.13911v2)；06-30 13:21:36 | 保留为评价口径更改。表 3 GSM8K 的 63/70 成为 62.7/70.6；SVAMP 的 baseline/两组变体从 78/87/92 成为 77.2/86.3/91.1，表 4 的 SVAMP 也改。尤其 70.6 和 77.2 不会按普通整数四舍五入成为 70 和 78；不能写成纯精度格式更新。v2 表 3 的差是 18.1／13.9 个百分点，而段落仍说 17.5%／14%；§4.1 数据规模非实际逐实验分母，§5 新说明依赖预存伪答案的模拟前提。无公开选样／分母审计信息，不选任何版本数值作为性能定论；取得作者逐项样本 ID、正确数/分母及模型/运行对应，或发布的勘误后只重开变化原因和幅度。 |
| #393 mFTI | [v1](https://arxiv.org/html/2305.15083v1) → [v2](https://arxiv.org/html/2305.15083v2)；06-30 02:32:11 | 实质修订。v1 表按 seen-pair / unseen source/target 切分，v2 §4.1 将“源/目标均见过”再分为同方向、仅反方向、两向皆未训练。v1 §5.3、表 4 已有 SC/OT/OU/OH 错误分类和加入单语语料的对照；v2 明示单语生成指令形式并更新采样与表值，并非首次做这两类对照。v2 表 3 中 mFTI-16 仅反向 13.7 BLEU 低于 8-shot ICL 的 14.5，不能从见过两种语言推出方向泛化。 |
| #397 LATIN-Prompt | [v1](https://arxiv.org/html/2306.00526v1) → [v2](https://arxiv.org/html/2306.00526v2)；06-30 12:03:58 | 方法主体相同；v2 §4.1 补数据入口，DocVQA 读 DUE 提供的 Azure OCR，其他两个基准读各自官方 OCR，又明示用 Azure OpenAI API。两版均为表 4：DocVQA 的 Alpaca Plain/LATIN ANLS 由 .3525/.4314 → .3567/.4200；消融表亦有值变更。收输入和评价口径更改，不将其当二次方法首发，不由 OCR 说明推定它造成数值变化。 |
| #422 DreamDiffusion | [v1](https://arxiv.org/abs/2306.16934v1) → [v2](https://arxiv.org/abs/2306.16934v2)；06-30 10:46:54 | 按公开摘要作普通范围排除：神经信号特定输入，未提供与通用生成系统设计可分离的对照；不深入专域，不声称全文无差额。只作 SRC-ARXIV 当版筛选，不因此恢复暂停机构入口。 |
| #423 Programming Education | [v1](https://arxiv.org/html/2306.17156v1) → [v2](https://arxiv.org/html/2306.17156v2)；06-30 09:39:03 | 当版只有 Replace 行，不拿两次提交构造两个日事件。两份各 270 评审单元；Figure 11 对应 Correct/Overall 的分数实改（Overall ChatGPT 46→38、GPT-4 60→64），并补样本修复说明；结论仍为同一教学 rubric 内对照，5 道题、自动/人工项混合。记录差额而不纳入通用程序评测／基础设施机制，不拿小样本幅度作跨任务结论。 |

## MSR 早稿的限定对读

实取厂商链接的 [2023-02-20 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2023/02/ChatGPT___Robotics.pdf)和 [New #154 的 arXiv v1 PDF](https://arxiv.org/pdf/2306.17582v1)。各 25 页，文件 SHA-256 分别为 `00acc631b20d2acf973acc5b1b65462f015b1d6999bea88648a476e1e0eec4df` 和 `e27145843b4fed405221bb803552340cbf79ea6e55cb080dc0c440e6ab85078b`；前者首页标 02-20，公示日由[作者首发文章](https://www.microsoft.com/en-us/research/articles/chatgpt-for-robotics/)补锚，不能拿 PDF 自带创建时间代替首公开。

作者本轮以同一 PDF 提取器定点比较通用 §2 方法、§4 公开工具说明与 §6 主结论的对应正文，主要差分是旧/新 PDF 连字的编码、跨页页眉和链接脚注位置；未在这三处看到可改变准入的新增机制。该对照不含所有应用、小节、图或实现，不推出二进制相同、逐版本无差额、代码权限或可实际部署。主协调原有独核仅覆盖 02-20 核心首发；本轮定点对读是作者证据，另交复核。只有出现两稿间具名的技术差额线索才重开该差额，不重开核心首发。

## AquilaChat-7B 可定位的制品更新

[OpenVINO 厂商稿](https://blog.openvino.ai/blog-posts/aquilachat-7b-language-model-enabling-with-hugging-face-optimum-intel)显示 Jul 3、Oct 5 两个日期，现行文章不是已复原的 07-03 逐字文本。但作者制品仓 [PR #6 公共记录](https://huggingface.co/api/models/sammysun0711/aquilachat-7b-hf/discussions/6)有可独立核实的服务器事件：`createdAt=2023-07-03T03:26:22.000Z`，`status=merged` 事件为 `2023-07-03T09:08:29.000Z`，即北京时间 17:08:29。与[主线提交史](https://huggingface.co/api/models/sammysun0711/aquilachat-7b-hf/commits/main)的精确 [`6a8efde`](https://huggingface.co/sammysun0711/aquilachat-7b-hf/commit/6a8efde5279fec095ac5f70f34796eb5cae33c5d)对上，区别于仓里 06-28 已上传转换脚本的 [`f667769`](https://huggingface.co/sammysun0711/aquilachat-7b-hf/commit/f66776936d58621bb6a43b8b42df812281924532)。日级证据是公开 PR 的合并事件，不仅是 Git 字段或改版博客日期。

直接差额显示 [转换器](https://huggingface.co/sammysun0711/aquilachat-7b-hf/blob/6a8efde5279fec095ac5f70f34796eb5cae33c5d/convert_aquila_weights_to_hf.py)的入口真正调用 `GPTNeoXTokenizerFast` 保存新 tokenizer，取代前版未启用的 LLaMA/SentencePiece 保存调用；新构造器显式写 auto-map、ID 和词表大小。不要把脚本多了赋值误写成已发布 ID 改变：[旧 config](https://huggingface.co/sammysun0711/aquilachat-7b-hf/blob/f66776936d58621bb6a43b8b42df812281924532/config.json)与[新 config](https://huggingface.co/sammysun0711/aquilachat-7b-hf/blob/6a8efde5279fec095ac5f70f34796eb5cae33c5d/config.json)都保留 BOS/EOS 100006/100007、词表 100008，dtype 声明从 float32 变 float16，序列化库版本字段从 4.30.2 变 4.29.2；权重分片可见调整。相对前版 `modeling_aquila.py` 文本差异只有末尾换行，不是新增 RoPE。没有加载或查看实际 tensor 数值，不确认模型加载兼容、ONNX 等价或 OpenVINO 吞吐。
