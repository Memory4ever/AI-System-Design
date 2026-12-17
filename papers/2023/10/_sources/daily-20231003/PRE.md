# 2023-10-03 Daily：首批独立准入校准交接

作者停点，非独立回执。北京时间来源窗 `2023-10-02`，即 UTC `[2023-10-01T16:00:00Z, 2023-10-02T16:00:00Z)`；只由原件重建，不用 Catchup、上日报或 Weekly 反推。

| 具名材料 | 提交独立校准的问题 |
| --- | --- |
| [StreamingLLM `2309.17453v1`](https://arxiv.org/abs/2309.17453v1) / [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.17453) | 仅保最近 KV 的窗口在越过容量后可发生性能崩塌；保输入起始 sink 和最近 KV 是不重训基座的固定缓存分支，不是远程历史回读。拟 `MODEL-LONG-CONTEXT`；核 10-02 例行公告下界与 DOI `registered=2023-10-02T01:38:39Z`，并区分 09-29 repo 占位、实际同内容早稿及 10-02 代码事件。 |
| [视觉 SEED-LLaMA 作者页](https://ailab-cvc.github.io/seed/index.html) / [arXiv `2310.01218v1`](https://arxiv.org/abs/2310.01218v1) | 作者日期 `2023.10.02` 与 arXiv v1 提交 `2023-10-02T14:03:02Z`、登记 `2023-10-03T03:17:03Z` 是不同事件；需判断作者落窗时间口径、同期公开内容及 [arXiv 标明实质文本重叠的 2307.08041](https://arxiv.org/abs/2307.08041)，不重复认 1D 因果视觉 tokenizer 为首次机制。与字节 Seed、数据管理 SEED 无关。 |
| [DALL·E 3 system card](https://openai.com/index/dall-e-3-system-card/) / [Google DeepMind RT-X 官页](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types/) | 具名排除样本：官页均标 2023-10-03，前者官方 RSS 也在 10-03 UTC；不能推作本窗来源，也不因此关闭所有同家族早期制品或论文。 |

[Wayback Availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20231002120000) 与 [目标近邻 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20231001&to=20231003&output=json&filter=statuscode%3A200) 均返回 `20231003070141`；CDX digest `PNRBQZW36RB2BRTLRQ73AJHLZWJP6O3C`。捕获发生在来源窗以后，下一步读取实际榜单栏题，不能把捕获日作为公告日，也不能把失败或近邻空结果记为零。腾讯混元维持暂停。

## 同窗 v1 索引恢复后的用于校准的代表样本

原榜的 `Tue, 3 Oct 23` 不在本窗。定日 [DataCite 登记索引](https://api.datacite.org/dois?query=client_id%3Aarxiv.content%20AND%20registered%3A%5B2023-10-01T16%3A00%3A00Z%20TO%202023-10-02T15%3A59%3A59Z%5D&page%5Bsize%5D=100) 的 8 页实际有 781 个唯一 DOI，按来源清单的 12 类标签交并为 314 项标题补检范围，不等同 314 个候选。以下只交可复核的准入理由与待核原件，不代表证据或 Books 已验收。

| v1 或原始来源 | 定点校准 |
| --- | --- |
| [ELIP](https://arxiv.org/abs/2309.16738v1) | 对照传统 vision-only token 压缩，用语言目标对视觉序列的任务相关性为传递信号、逐层做 prune/merge；检查质量、train compute 和扩大 batch 的条件，拟 Ch23。 |
| [FP8 训练与推理](https://arxiv.org/abs/2309.17224v1) | 缩动态范围不是选 FP8 dtype 就结束：动态 per-tensor scaling 分开处理 weight/activation/gradient，拟比较训练用途与导出推理校准区别（Ch28/49 只取唯一本命题）。 |
| [Data Filtering Networks](https://arxiv.org/abs/2309.17425v1) | 改变数据-模型选择：过滤器的独立分类分数并不保证筛出的图文集能训练更强 CLIP；拟 Ch27，检查同预算/数据规模和过滤器训练源差异。 |
| [Batch Calibration](https://arxiv.org/abs/2309.17249v1) / [DyVal](https://arxiv.org/abs/2309.17167v1) / [CoBBLEr](https://arxiv.org/abs/2309.17012v1) | 分别查 batch 边际类别偏差与输入分布假设、DAG 动态造题可调难度与污染边界、LLM judge 的顺序/结构/系统偏好；不能由一个总分互代。 |
| [CRAFT](https://arxiv.org/abs/2309.17428v1) / [ToRA](https://arxiv.org/abs/2309.17452v1) / [AutoAgents](https://arxiv.org/abs/2309.17288v1) | 分别查训练样例代码验证后抽象工具并以检索扩展、数学工具监督由可执行轨迹和输出空间整形产生、按任务动态建角色与固定角色/同 token 预算能否区分。不是都叫 Agent 就准入。 |
| [LLM-grounded Video Diffusion](https://arxiv.org/abs/2309.17444v1) / [GAIA-1](https://arxiv.org/abs/2309.17080v1) | 空间时间表布局作为指导信号，区别直接 prompt 与受控 rollout。GAIA-1 已有 [作者 6 月预告](https://wayve.ai/thinking/introducing-gaia1/)及另行[技术报告公告](https://wayve.ai/press/wayve-releases-gaia-1-technical-report/)；只分开确定预告、正文和新增技术，不重收演示。 |
| [Pushing LLMs to the 6G Edge](https://arxiv.org/abs/2309.16739v1) / [ONNXExplainer](https://arxiv.org/abs/2309.16916v1) | 代表性不收：前者汇总愿景、既有端云分工与量化，无新部署机制或可靠对比；后者确有本地梯度计算优化，但案例围绕 CNN 解说生产链，暂不支持本项目训练或推理 owner 的长期判断。请检查是否把适用条件的小范围证据过早排除。 |

另有 `17207`、`17074`、`17272`、`17382`、`17400`、`17078`、`16948`、`17179`、`17133`、`16976`、`16797`、`17388` 等具名可信增量待确版位置屏读；`2212.08286` 现官方 OAI 的 10-02 metadata datestamp 与当窗版本需要分清，不能当作当天新稿。所有可继续处理仍是作者待办，不隔离为外部保留。

以上为 PRE 时点，不是现存待办。后来以[具名筛选账](SCREENING.md)记录处置，并以[实际单页恢复](DISCOVERY.md#同期单页定点恢复)解决 DRaFT、GAIA-1、Promptbreeder、GPT-4V preliminary 的日期及 ALERT 的旧版疑点；当前准入和仍需的外部原件只看日报 §3、§5。
