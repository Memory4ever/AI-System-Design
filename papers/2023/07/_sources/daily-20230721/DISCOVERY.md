# 2023-07-21 Daily：原始发现与首批准入交接

窗口：北京时间 2023-07-20，UTC 半开区间 `[2023-07-19 16:00Z, 2023-07-20 16:00Z)`。当前作者仅持 `07/21/README.md` 和本目录写权。未经独立校准，不把首批作者推荐当已验收。未用 Catchup，未访问暂停来源，未写共享 Books、学习进度或其他日期。

## arXiv 原始公告

- 对 `arxiv.org/list/cs/new` 请求 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230719160000&to=20230720155959&fl=timestamp%2Coriginal%2Cdigest&filter=statuscode%3A200)，得 198 条捕获记录（非摘要去重数）。实取 [00:32:44Z 前榜](https://web.archive.org/web/20230720003244id_/https://arxiv.org/list/cs/new) 的 New/Cross/Replace 均标 `Wed, 19 Jul 23`，SHA-256 `31eed11e9b2c58c0a1d4ccb6b183776b0c107ab2736961b5cd5bd4eb733cd6a7`；[00:47:57Z 当期榜](https://web.archive.org/web/20230720004757id_/https://arxiv.org/list/cs/new) 三组均标 `Thu, 20 Jul 23`，SHA-256 `32bbca0c71969a9d32cf2bee59f04d974dc360396fbd21b250a196e1196bfe68`。两次捕获均在北京时间 07-20，只夹界榜单切换，不写成论文发布秒。
- [当窗末端 15:56:22Z 同期榜](https://web.archive.org/web/20230720155622id_/https://arxiv.org/list/cs/new) 仍是 07-20，SHA-256 `2b49bef81d04f7cdfe73e98b64f91b49b38b6b6c40327bd0db504c5452411bfb`。两张当期榜分组均为 New 283 / Cross 37 / Replace 198，末项 #518。事件槽不是候选、全文或整个 arXiv 覆盖数。
- 第一次发现切片：在 CS 榜对注册的 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 交叉主题投影，浏览题名关于约束生成/语法、低比特执行、长度外推、训练数据分片、跨模态检索，以及模型/Agent、GPU/运行时、扩散的相关线索。不以关键词命中代准入；以下拟入选与相关反例已读完整同期题摘、第一批五篇已取确版 PDF 并读定位段。只关闭已定点项，未把宽榜或所有 Replace 变成逐项队列。

## 首批独立校准请求

| 同期榜与确版 | 校准问题与已定位证据 |
| --- | --- |
| New #46 [Dataset Grouper v1](https://arxiv.org/pdf/2307.09619v1#page=5) | 是否认可数据访问契约的增量：预分区后流式读、牺牲任意组访问换可扩展和低内存，而非单凭“联邦”入选？Table 3 为单 CPU 串行巡完所有样本，FedBookCO 192±9.07 s、层级 >7200 s、全内存 OOM；小 CIFAR-100 全内存明显更快，表中没有 FedC4。§5 的 FedAvg/FedSGD 仿真与文件读取实验分开。 |
| New #79 [Efficient Guided Generation v1](https://arxiv.org/pdf/2307.09702v1#page=8) | 是否认可 FSM 预索引把每步全词表检查改为按状态取有效 token 集的设计？算法 2/4 的均摊 O(1) 是映射查找，非整个解码或所有 CFG 场景。§3.1/Fig. 1 中两库示例代码配置不同，单提示、每长度单次计时且只计生成调用；不采普遍加速数字。只按结构化输出合法性判断，非语义、权限或安全保证。 |
| New #122 [ZeroQuant-FP v1](https://arxiv.org/pdf/2307.09782v1#page=6) | 是否认可权重/激活分位拆开比较及尺度对齐的机制？Table 2 LLaMA-13B W4A8 无 LoRC 的三数据集平均 PPL：INT4/INT8 11.48、INT4/FP8 11.31、FP4/FP8 11.08；OPT-13B 后两项同为 11.34，OPT-6.7B（表头 OPT-7b）为 12.20/12.09。Table 3 只按尺度约束/质量读，不把 PPL 当 kernel 速度。 |
| New #200 [CrossTVR v1](https://arxiv.org/pdf/2307.09972v1#page=9) | 是否认可既有余弦召回之后才对候选花空间/时间 token 交互的增量，而非重新收 CLIP？MSR-VTT Table 8 同 TS2Net 的文本到视频 R@1 47.0→49.6，单张 80GB A100 上 1000 个视频一查询总时 8.24→8.39 s。冻结大视觉编码器的训练实验（Table 7）与这个检索口径分开；不能外推全库线上 SLO。 |
| New #270 [Exploring Transformer Extrapolation v1](https://arxiv.org/pdf/2307.10156v1#page=5) | Theorem 3.4 在有界内容项等假设下只支持式 (9) 的注意力输出近邻近似；PPL 另需滑窗解释和 Figs. 3–4 的局部实证。两条不满足充分条件的配置是局部反侧，不能推出一般必要性或远距取回。 |

代表性排除请一并校准：

- **范围外、只读明确题名：** New #90 [SAMConvex v1](https://arxiv.org/abs/2307.09727v1)，切片为 CT 配准的解剖嵌入，不因 SAM/self-supervised 字样扩到医疗专用任务；无本次需承接的纠错信号。
- **同主题但无可采用机制、完整读摘：** New #102 [IR 战略报告 v1](https://arxiv.org/abs/2307.09751v1) 是 4 月研讨会总结并提出方向，未给新系统机制或能改变检索设计的受控对照；New #181 [BPM v1](https://arxiv.org/abs/2307.09923v1) 在三个业务文本应用上试特定 LLM，完整摘要未指出新执行机制或跨域反证，不按“流程”收为 Agent。
- **早源而非低贡献：** 见下文 Anthropic 两篇和 Meta Llama 2。保留真实归属，不把已有较早技术当 07-20 新作，不增写其他日期。

## 机构早源与当前范围

- **Anthropic：** [Measuring Faithfulness](https://www.anthropic.com/research/measuring-faithfulness-in-chain-of-thought-reasoning) 和 [Question Decomposition](https://www.anthropic.com/research/question-decomposition-improves-the-faithfulness-of-model-generated-reasoning) 两个作者 Research 页面分别标 `Jul 18, 2023`，均有各自下载原文和核心摘要，但日期未标时区；[Alignment 旧索引](https://alignment.anthropic.com/)亦把两件列在 07-18。[Alignment Forum 合帖](https://www.alignmentforum.org/posts/BKvJNzALpxS3LafEs/measuring-and-improving-the-faithfulness-of-model-generated)据[首批独立回执](FIRST_BATCH_INDEPENDENT.md)的原帖日期为 `2023-07-18 16:36:34Z`（北京 07-19），明示总结两件原作，不是北京 07-20 发布。这里只排本日重复，不据无时区标签代签两篇的北京时间首发；同期其他研究目录尚未核完。
- **Google：** [DeepMind 07-20 ICML 预告](https://deepmind.google/blog/google-deepmind-research-at-icml-2023/) 的具名示例包含此前已有正文的 [AdA](https://arxiv.org/abs/2301.07608)、[非平稳分布记忆式元学习](https://arxiv.org/abs/2302.03067) 与 [LRU](https://arxiv.org/abs/2303.06349)；把预告当导线，不因报告/会议日期重收这些早稿。此处不等于检查完整计划；[Google Research 七月目录](https://research.google/blog/2023/07/)显示另一具名 07-20 条目，留待读其原文并核目录实际末端。
- **Meta：** [07-18 Llama 2 原公告](https://about.fb.com/news/2023/07/llama-2/)已宣布可用并指论文/披露材料。这里只作较早版本边界，未以它排除当日独立 FAIR 发布；同窗 FAIR/Newsroom 实际边界待查。
- **OpenAI：** [Custom instructions 原文](https://openai.com/index/custom-instructions-for-chatgpt/)标 07-20，系偏好配置、Plus Beta、交互说明和产品边界；不从中推导模型记忆、注入契约或机制。是否在指定 BJT 日的 RSS 精度及同期 Research 目录尚待核；当前只排该记录的项目贡献，不充当无其他发布的证明。

## 续跑位置

[首批独立回执](FIRST_BATCH_INDEPENDENT.md)与[后批证据/PRE](FOLLOW_ON_INDEPENDENT.md)已回写。[后批处置](FOLLOW_ON.md)记录八项并入、#64 五月早源排除、#464/#473/#504 差分及 eess/stat/DataCite 实际停点；[机构停止点](SOURCE_STOPS.md)记录边界与重开依据。[Books 作者读回](BOOKS_AUTHOR.md#实际写入与作者读回)记录 Ch24 单段和唯一 source ID。下一步是非作者实际 POST、整日终验与协调交锁，不重扫宽榜，不提前转日。
