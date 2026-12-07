# 2024-07-25 Daily：发现与筛选

窗口是北京时间 2024-07-24 单日。按 [来源清单](../../../../../docs/RESEARCH_SOURCES.md) 的每日入口顺序检查；非每日只核 ICML 的具名线索，不扫描 Weekly。未访问暂停的腾讯混元及其不可分割材料、OpenReview 暂停条目或 AI for Science 路线。

## 原榜、日期与停止点

- [arXiv 原榜回放](https://web.archive.org/web/20240724014336id_/https://arxiv.org/list/cs/new) 以三段抬头 `Wednesday, 24 July 2024` 为准：New 362、Cross 46、Replacement 255，均为尚未按范围去重的页面原始行。回放捕获 `2024-07-24T01:43:36Z`，正文 SHA-1 Base32 `DFXZA2LTBXXJ5V3M5YG7ITP7YJJ6EFE2`，与 CDX 一致。按 [arXiv 公告规则](https://info.arxiv.org/help/availability.html)，纽约周二 20:00 常规公告对应北京时间周三；捕获不是论文精确公开时间。原榜和逐项 `/abs/<id>` 提交记录对齐 v1 或实际替换版本；不把 07-08、07-17、07-22、07-23 的提交时间当成首公开，亦不把后续修订回投本窗。
- 在目录末尾止步，按同 ID 归并跨类。对 `cs.CL/LG/DC/AI` 搜模型、Transformer/attention/rank、context/ICL、tokenizer、LoRA、distillation/reward、KV/inference、GPU/CXL/efficiency；对 `cs.CV/RO` 补视觉语言、image/video diffusion、3D/action trajectory、视觉编码与机器人；对 `cs.AR/PL/OS/PF` 补 memory transfer、accelerator、kernel/compiler、runtime/调度；对 `cs.IR/MA` 补 RAG、retrieval、agent/verification/benchmark。附加标题查漏覆盖 SmartQuant、MsT、FVMD、GTN、RazorAttention、Chameleon、DreamDissector、PrimeGuard、Task Haystack 等名称；关键词不决定准入。读相关完整题摘，不把 663 行当作逐项关闭队列。替换分节先看窗口内具体纠错、安全、评价边界或设计信号，只比较可能改变处置的版本。
- 同题家族按机制、作者原件与版本去重。Meta Llama 3.1 详情与作者公开发布为 07-23，非本窗。07-24 Meta [X-CLR 详情](https://ai.meta.com/research/publications/x-sample-contrastive-loss-improving-contrastive-learning-with-sample-similarity-graphs/) 有方法摘要，但指向的 [arXiv v1](https://arxiv.org/abs/2407.18134v1) 仅 07-25T15:38:16Z 提交；[同方法 workshop 稿](https://openreview.net/pdf?id=XdMUx9rhl9) 正文可读，forum/API 未取得可靠的原始公开时间。目录标签不能补成精确正文的当日可读记录，见日报 §5。BoRA 的 v1 在当窗 New 榜，后续 [NLDL 出版](https://proceedings.mlr.press/v265/eide25a.html) 不改日期；SmartQuant 的 [IEEE DOI](https://doi.org/10.1109/LCA.2024.3452699) 不取聚合站自动填充的 01-01 为日期。MsT 的 [匿名 LCFM 稿](https://openreview.net/pdf?id=l2QqHpoA2z) 写明在审稿，不用当前 PDF 可访问状态倒推出提交时已公开；以当窗 arXiv v1 为可核公开事件，后续 NeurIPS 版不回填。ICML 主卷 [PMLR 235 出版说明](https://github.com/mlresearch/v235#readme) 明列 07-08，不能重计会期。
- [OpenAI RSS](https://openai.com/news/rss.xml) 原 pubDate `Wed, 24 Jul 2024 09:00:00 GMT` 对应 17:00 BJT；作者正文同日。范围是方法披露，非首次部署。其同页所链作者 PDF 有 23 页，和后刊 25 页不是同一快照；[arXiv 根稿](https://arxiv.org/abs/2411.01111v1) [v1] 提交 11-02；NeurIPS 不重计同机制。07-25 00:00 GMT 的 SearchGPT 在窗外。DeepSeek [API 日志](https://api-docs.deepseek.com/updates/#date-2024-07-24) 仅声明切到 0724，无可判定机制、行为或安全契约变化；[原 6 月模型报告](https://arxiv.org/abs/2406.11931v1) 与 [HF 0724 仓库提交](https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Instruct-0724/commits/main) 分开，后者权重上传标 09-05。API 07-25 功能/兼容变更是下一时间窗；不把它当 07-24 机制。
- 邻接目录核验：Anthropic 研究及官方域内 07-24 模型、对齐、解释性窄检，见 [07-31 月更](https://www.anthropic.com/research/circuits-updates-july-2024)；Google [07 月 Blog](https://research.google/blog/2024/07/) 07-22→25，DeepMind [出版列表页 4](https://deepmind.google/research/publications/page/4/) 检查 07-21→30；Qwen [Feed](https://qwenlm.github.io/blog/index.xml) 解析 `item/pubDate` 未见 7 月条目；Kimi [开放平台日志](https://platform.kimi.com/blog/posts/changelog) 07-10→31，核 [Mooncake 版本史](https://arxiv.org/abs/2407.00079)；Z.ai Research 当前页与 release-notes、GLM-4/CodeGeeX4 具名核验，历史目录缺口不计空；MiniMax 英/中文目录与作者仓库及 04-17、08-31 具名家族，缺老档；Baidu [千帆 7 月日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年7月) 07-23→25，不能替代技术 Blog。Seed 官方 2024 论文 API 页 0/20/40 英文出现 19/18/10 条、宣称 52；可见近邻为 07-10 与 07-29；中文对应页没有论文数组，技术 Blog 英文 0/20 与中文 0/20/40 均起始仅两条可见，不能断言未显示内容不存在。均未做站点全档扫描。

## 代表性关闭及修订

| 身份 | 决定依据 |
| --- | --- |
| [15904](https://arxiv.org/abs/2407.15904v1) | 横向统计量化/剪枝大小、准确率与时延；题摘未提出公平对照能修正的特定机制或失效边界。 |
| [16126](https://arxiv.org/abs/2407.16126v1)、[16306](https://arxiv.org/abs/2407.16306v1) | 分别是图像修补的 Mamba+Transformer 与机械臂序列架构/replay 组合；跨任务状态分工或长期保留的独立证据未在题摘建立。 |
| [15886](https://arxiv.org/abs/2407.15886v1)、[16030](https://arxiv.org/abs/2407.16030v1) | 单任务试衣已知扩散骨架的输入/模块删减、半结构化表时间问答数据与流程。不同于本窗的通用模态缺失、生成状态或评价边界。 |
| [16300](https://arxiv.org/abs/2407.16300v1)、[16357](https://arxiv.org/abs/2407.16357v1) | 通用 CXL 崩溃一致性未绑定模型生产/消费状态；CTR 用户行为排序不是本项目生成模型长上下文或推理状态，不能因术语相同进入。 |
| [16216](https://arxiv.org/abs/2407.16216v1)、[16521](https://arxiv.org/abs/2407.16521v1) | 对齐方法归纳未修正现有认识；社交推理游戏工件的范围是受控场景，没有新增 Agent 协作/执行设计。 |
| [16235](https://arxiv.org/abs/2407.16235v1) | 防御性分析有意义，但比较对象为 repo 漏洞扫描工具及通用 LLM 在三个语言上的任务指标，题摘不支持可迁移的 LLM 平台门禁机制或通用检测正确性。 |
| 2407.16205、2407.16667、2407.16686 | 原文观察为对齐模型仍有攻击面；这些条目贡献中心是构造或自动化攻击。本次不延展攻防实现、不保留目标/载荷/复现步骤，不作生产安全推断。可独立采用的防御性信号由报告中的规则训练、拒答评估和路由对照承载。 |
| [2312.05705v4](https://arxiv.org/abs/2312.05705v4)、[2403.07718v5](https://arxiv.org/html/2403.07718v5) | 前者作者标注改 related work；后者与 v4 对照正文结构和文本未见新任务或方法。 |
| [2407.06617v4](https://arxiv.org/html/2407.06617v4)、[2407.07053v3](https://arxiv.org/html/2407.07053v3)、[2407.14477v2](https://arxiv.org/html/2407.14477v2)、[2407.15642v2](https://arxiv.org/html/2407.15642v2) | 对上一版比较正文文本未见新方法、实验和安全结论。|
| [2407.08488v2](https://arxiv.org/html/2407.08488v2)、[2407.07791v2](https://arxiv.org/html/2407.07791v2)、[2407.13218v2](https://arxiv.org/html/2407.13218v2)、[2407.09252v2](https://arxiv.org/html/2407.09252v2) | 小规模文本变更：Lynx 与虚假信息传播的原对照不变；LiNR 的过滤表述、COCOM 的格表/自编码解释没有改变技术边界。 |
| [2404.12539v3](https://arxiv.org/html/2404.12539v3)、[2402.10778v2](https://arxiv.org/html/2402.10778v2) | Diff-Control 回看 v1 确认两个真实任务、窗口间动作 gap 和扰动证据已存在；AutoGPT+P 的成功率与自动纠错/外部反馈本在 v1 Tables IV–VII，v2 表次挪动不当作新增机制。 |
| [2405.16341v2](https://arxiv.org/html/2405.16341v2)、[2407.15240v2](https://arxiv.org/html/2407.15240v2) | R.A.C.E. 安全信号核对 v1/v2 §4 Tables 2–4，原评价人口、算法及防御性结论无可采用增量，不刊攻击细节；BIGbench v2 主要标题/标识调整，现条目还标有论文文本重叠，不将其当独立验证或撤回。 |
| [2407.03641v2](https://arxiv.org/html/2407.03641v2) | 新增单 RTX4090 / ResNet101 / CIFAR100 的适用例及附录证明；仍为同一逐层系数与内存分批设计，未看到硬件或样本改变导致的取舍反转。保留版本定位，不把增加跨架构实证直接变新的机制。 |

对落窗且通过筛选的精确事件，比对关键方法/对照/限制的位置见日报 §4。作者性能均按各自配置理解；除正文具体披露者外，生产 concurrency、请求到达率、尾延迟/SLO、未给出的精度/硬件等均为 Not Disclosed，不用同名指标跨论文合并。
