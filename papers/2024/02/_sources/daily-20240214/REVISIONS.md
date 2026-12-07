# 02-13 arXiv Replace：具名版本差额

身份及公告日来自官方原榜 Replace 640–1010 与各论文版本序；本页只对原榜上会改变当前判断的具名线索取确版前后，非宽表逐项审阅。提交时钟用于区分同家族哪些版本在原榜前后，不用它取代公告日。两个精确版本的原始 HTML 缓存为 `/private/tmp/asd-0214-r-<ID>v<版本>.html`；官方版本史缓存 `/private/tmp/asd-0214-p-<ID>.abs`。同名 `.txt` 为定位辅助，不用差异比率替代读原段及表。

## 拟纳重要修订，不重复评分

| 原榜项 | 实际观察及拟保留边界 |
| --- | --- |
| R718 [DDLM v4](https://arxiv.org/html/2305.10818v4) 对 [v3](https://arxiv.org/html/2305.10818v3) | [Table 3](https://arxiv.org/html/2305.10818v4#A0.T3)（标题为 C4 5k 的 Unconditional / Prefix-32）新增固定步质量对照；同 DDLM 147M Euler 在 Prefix-32 50→1000 步，AR-NLL 3.72→3.63、MAUVE .80→.81（200 步 .82）；无条件 AR-NLL 3.98→3.67 但 Dist-3 .93→.91，不能把多步写作各质量同升，也不是早停净时间。Alg.1 仍保低熵阈值方向；Alg.3 的 KL 停止式与正文收敛直觉仍未闭，已有 [01-27 v3 记录](../../../01/27/README.md) 不被覆盖。仅报告固定步基线反侧。 |
| R720 [Trice v2](https://arxiv.org/html/2305.13068v2) 对 [v1](https://arxiv.org/html/2305.13068v1) | v1 主要给数学推理；v2 [§4 Table 4](https://arxiv.org/html/2305.13068v2#S4.T4) 将未见数据/工具分列。只保普通计算/问答/检索离线评价：Vicuna few-shot/Trice-mix 的 AddSub 49.1→80.5，而 HotpotQA 20.6→27.3 仍低于 GPT-3.5 36.7；Table 4 不是受控单因果或可执行工作流保证。不要从附录提取工具实现、动态执行、权限或攻击。仅报告离线可迁移性需要分列。 |
| R721 [DAPR v2](https://arxiv.org/html/2305.13915v2) 对 [v1](https://arxiv.org/html/2305.13915v1) | v1 已有文档上下文/片段检索和 110 个错误分析样本；v2 [§§3.1/5 Table 4/Fig.2](https://arxiv.org/html/2305.13915v2#S5.T4) 加 NQ-hard 的人工类别切片和同线程分报：passage-only 神经检索的 (片段, 文档) nDCG@10 为 (0.0,63.9)，rank fusion (3.5,67.9)，标题前置 (33.6,75.9)；先按片段检索不到的定义构造 hard 子集，因此该片段 0 并非整体 NQ 表现。融合权重跨切片也不固定。只采普通文本 NQ，不纳入 Genomics，不推任意文档证据或发布语义。 |
| R829 [MemGPT v2](https://arxiv.org/html/2310.08560v2) 对 [v1](https://arxiv.org/html/2310.08560v1) | [§3 Figs.5/7、Table 2](https://arxiv.org/html/2310.08560v2#S3) 把 GPT-4 Turbo 具体 API 加入同一家庭比较：文档 QA 的 Turbo/4 接近，合成嵌套 KV 随深度增加时 Turbo 基线可比普通 GPT-4 强，而用 MemGPT 后 Turbo 低于用 GPT-4，且两种设置人口不同。只采离线合成检索和普通文档评价，较大窗口不替代底座反复可靠取回，不推出生产内存、权限或自动执行能力。仅报告。 |
| R917 [PESC v3](https://arxiv.org/html/2401.02731v3) 对 [v2](https://arxiv.org/html/2401.02731v2) | 新增 [§4.5 Table 6](https://arxiv.org/html/2401.02731v3#S4.T6) 的同 7B 底座 4/8/16 专家，对所报聚合为 39.6/39.9/40.5，MMLU 为 49.3/48.3/49.4，和逐步单调改善不等。Table 1 又有两套指令配方，不把新版整体比较的任何变化都归因于 expert 数；不推通信、墙钟、增 expert 会普遍改善。仅报告，延续 [01-09 v1](../../../01/09/README.md) 的参数与激活分账。 |
| R943 [ProxyQA v2](https://arxiv.org/html/2401.15042v2) 对 [v1](https://arxiv.org/html/2401.15042v1) | v1 已有 consolidated/single expert 切片及自一致性，不能当新增；v2 真增 [§5.3](https://arxiv.org/html/2401.15042v2#S5.SS3) 对四个生成来源的 100 条代理题布尔答案，由五位原标注专家核验，GPT-4 evaluator 91%。它不同于 Table 3 的 self/human agreement，且不跨到整篇事实、连贯性、独立专家群或医疗。仅报告，延续 [01-30 v1](../../../01/30/README.md) 的代理边界。 |
| R976 [BGE-M3 v3](https://arxiv.org/html/2402.03216v3) 对 [v2](https://arxiv.org/html/2402.03216v2) | [App.C Table 11](https://arxiv.org/html/2402.03216v3#A3.T11) 新增 BM25 Analyzer vs xlm-roberta 对照：Miracl 38.5/31.9，MLDR 64.1/53.6，MLDR 上 Analyzer 还略高过 M3 Sparse 62.2，不应只保弱分词器基线。M3.All 65.0 是融合读出，不独证 sparse；Analyzer 还包含规范化步骤，不把差额纯归因单一 tokenizer。只保普通检索；[02-07 v1](../../07/README.md) 的已有覆盖不变，不重评分。 |

## 确版比较后不另纳

| 原榜项 | 停点与依据 |
| --- | --- |
| R767 [myQASR v2](https://arxiv.org/html/2307.12659v2) 对 v1 | 摘要表述变；方法、实验表未变，不以本窗修订重审量化。 |
| R859 [Data Contamination Quiz v5](https://arxiv.org/html/2311.06233v5) 对 v4 | 可见正文差异为引用格式（Golchin & Surdeanu）；安全/评估信号的原有评测段未增加，不采绕过或利用。 |
| R872 [LLN Attention v3](https://arxiv.org/html/2311.13541v3) 对 v2 | §1 增 MindSpore/PyTorch artifact 链接，§4 和 App.A.8 实验主体未得新独立对照；发布代码线索不等已经运行或修正设计。 |
| R892 [Attention Buckets v2](https://arxiv.org/html/2312.04455v2) 对 v1 | **撤回重要修订准入。** [v1 §5.1/Table 3](https://arxiv.org/html/2312.04455v1#S5.T3) 与 [v2 §5/Table 4](https://arxiv.org/html/2312.04455v2#S5.T4) 的 DPR、10 文档、Llama-2 7B、NQ/WebQ 三行逐项一致：FiD 50.1/50.8、底座 48.5/51.7、加部件 50.3/53.1。[v1 App.E/Table 5](https://arxiv.org/html/2312.04455v1#A5.T5) 与 [v2 §6/Table 6](https://arxiv.org/html/2312.04455v2#S6.T6) 的同 NQ/10 文档参数扫描已有多个相同关键点；不是两表逐格一致，但重排与个别补点不构成原称的新增条件或合规重要差额。02-13 原榜身份不变；不计候选或 Books，不以工具执行内容补位。 |
| R909 [NPHardEval v4](https://arxiv.org/html/2312.14890v4) 对 v3 | §§4–5 重编排和收窄陈述，Figs.6–7 与 Tables 1–2 的聚合仍在，未得独立新对照；复用 [01-16 v3](../../../01/16/README.md) 评审边界，不录可规避操作。 |
| R928 [Apollo v3](https://arxiv.org/html/2401.09192v3) 对 v2 | 摘要措辞，训练图/实验表未变；[01-19 v1](../../../01/19/README.md) 已有主要机制，不另纳。 |
| R940 [Persona Refinement v3](https://arxiv.org/html/2401.14215v3) 对 v2 | 一个讨论段的文字修改，保留原场景依赖的矛盾画像解释，不新增方法、控制或评价；不另纳。 |
| R979 [DWM v2](https://arxiv.org/html/2402.03570v2) 对 v1 | 新 Concurrent Works 解释多步与同期模型区别、删 Impact 段、补引文/正文细节，未加入可改变 [02-08 v1](../../08/README.md) 的测量；晚窗 v3 数据不能倒充。 |
| R981 [RL-VLM-F v2](https://arxiv.org/html/2402.03681v2) 对 v1 | 相关工作补 Motif，主体对照未变，沿用 [02-08 v1](../../08/README.md)。 |
| R990 [ApiQ v2](https://arxiv.org/html/2402.05147v2) 对 v1 | 确版正文语义文本相同；[02-10 v1](../../10/README.md) 的逐层初始化不变，06 月 v3 的块改动不是本窗。 |
| R992 [AWM v2](https://arxiv.org/html/2402.05290v2) 对 v1 | 引用和早期工作位置修补、致谢变化；§4.2 假设与 Fig.5 对照未得本窗变化，[02-10 v1](../../10/README.md) 的既有结论不变。 |
| R995 [Bonsai v2](https://arxiv.org/html/2402.05406v2) 对 v1 | 作者名校正，§3–4 实验与机制同；不重算 [02-10 v1](../../10/README.md)，无运行/剪枝复现。 |
