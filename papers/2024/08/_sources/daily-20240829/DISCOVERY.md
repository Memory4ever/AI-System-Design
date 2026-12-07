# 2024-08-29 Daily：来源与筛选记录

窗口只覆盖北京时间 2024-08-28。执行时间 `2026-12-03T05:45:18+08:00`。当日结论和精确版本的证据见 [Daily](../../29/README.md)，下列是进入报告的来源依据和未采用的代表样本，不是对全集逐条验收的收据。

- [arXiv 官方 CS 原始日榜回放](https://web.archive.org/web/20240828124601id_/https://arxiv.org/list/cs/new)标 Wednesday 28 August 2024，336/336 New、41/41 Cross、263/263 Replacement，CDX `FA6KLZY6PHCUYNCJCID2ECECRONVP2UF`。本地 `/private/tmp/asd-julaug24.Wfv7wY/20240828.html`。依当日主题、题摘与版本做候选判断，不把原榜作为逐项关闭的研究队列。
- 确定的按需触发：[MLCommons v4.1 结果公告](https://mlcommons.org/2024/08/mlperf-inference-v4-1-results/)和同日 [Mixtral 8×7B benchmark 设计](https://mlcommons.org/2024/08/moe-mlperf-inference-benchmark/)。只处理本次新 suite 的数据/质量门、Offline 与 Server 的不同合同和结果条件，比较适用范围，不遍历全轮结果、所有平台、未来修订或周源。当前 [Results Change Log](https://mlcommons.org/results-change-log/)的 08-28 v4.0 无效结果是独立勘误，是否关乎本项目本次判断应定点核对应行，不误认为 v4.1 的提交状态。没有条件不引用供应商加速率。
- [Kimi 当时功能记录](https://platform.kimi.com/blog/posts/changelog)在 08-28 有 `moonshot-v1-auto`、企业 API、cache 价格变更；只核明示的公开功能，不从产品名称或价格猜路由及内部机制。其他日源的本窗检查见下。

## 原榜切片与停止范围

三组原榜均显示完整，不再补抓同样的分类分页。复用的是原始 HTML，不是其他日报的结论。模型结构、记忆与推理、学习/适配数据、运行时与通信、跨模态与控制、评价与 Agent 的标题/摘要同义词筛选限制在清单指定类别：`cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`。以下是实际用于发现的六组正则切片（忽略大小写；不以关键词决定贡献）：

| 组 | 查询词（`|` 表示或） | New / Cross / Replacement 线索条数 |
| --- | --- | ---: |
| 结构与上下文 | transformer、state space、long context、chain of thought、latent variable、hierarchical correlation、factual association/recall、language model | 73 / 3 / 58 |
| 训练 | continual fine-tuning/learning、low rank、deduplication、instruction tuning、post/pre-training、alignment、fine-tuning、distillation、curriculum | 54 / 3 / 42 |
| 推理/系统 | decode、prefill、inference、matrix multiplication/vector、quantization、kernel、activation sparsity、structural pruning、communication pipeline | 38 / 7 / 35 |
| 评价 | evaluation、benchmark、calibration、human annotation、functional correctness、diversity、prompt instability、perturbation | 91 / 8 / 74 |
| 跨模态/模拟 | multimodal、vision-language、speech-text、world model、action-conditioned、interactive simulation、diffusion、trajectory | 40 / 5 / 31 |
| 检索与 Agent | retrieval、multi-agent、tool call、agentic、deferral、RAG、planning | 111 / 9 / 66 |

六组按榜区段/主 ID 去重为 204/21/158 条关键词命中，仍含大量领域覆盖/共享词噪声，非正式候选也非完整题摘审阅数量。另在相关分类中按标题补看 parallel、tensor、attention、diffusion、agent、language model、transformer、multimodal 等，尤其检查题目出现但摘要中未重复的机制和 Replacement 原榜精确版本。主题不明时读完整题摘，只有本窗设计相关且达到准入的事件才读有影响的正文。实际批次是 New/Cross/Replacement 全区段的这份主题切片，未把剩余原榜作为关闭队列。

用日榜区段定公开归属，用 `/abs/<id>` 的提交历史与备注确认版本线索，并对拟入选的历史原版查 HTML。例：[GameNGen v1](https://arxiv.org/abs/2408.14837v1) 写 `Tue, 27 Aug 2024 07:46:07 UTC` 是提交；官方 New 榜 `[167]` 链 `2408.14837v1` 在 `Wednesday, 28 August 2024` 已公开，不能从 abs 元数据写成 27 日公开。论文链接的 [项目页](https://gamengen.github.io/) 没有提供改变首次公开日的可验证更早日期。MOHAWK 只对照其精确 v1 蒸馏机制，不补跑其他日期。

## 代表性判出与修订

- 领域应用/结构不足：`2408.14508` AI for Science 属暂缓阶段；`2408.14623` MODOC 是科学写作界面的检索/生成组合，题摘没有可迁移的执行或归因机制；`2408.14756` 将图像模型用于时间序列异常检测，没有基础模型迁移条件的证据；`2408.14527` 是仓储地图多机路径和运动约束，没有语言模型/策略闭环；`2408.14706` Galley 正文 §2/5 的逻辑、物理规划和 sparse tensor 编译是通用方案，所测逻辑回归、图计数与遍历未支撑大模型的批量、动态激活或稀疏权重执行合同。
- 评价/安全边界：`2408.14594` MMR 标准抽取饱和作为线索；该项在项目中只给扩任务实例与排名，未用配对干预分离 OCR、空间定位与推理带来的独立失败；不把分低当归因。`2408.14853`、`2408.14866` 及 `2408.15221` 只记安全边界信号，不采用、恢复或复述绕过/攻击机制。新闻归因不足的系统路线不从题名推断。
- 重要修订只接收变化：`2403.03870v1→v2` §5.3/Table 3 dense/MoE 协作基线；`2311.01419v1→v2` §5 Tables 2/4 的未见干扰与 sim-to-real；`2402.05706v1→v2` Appendix A.5.1/Table 7 的中间语义和终端转写解耦；`2209.13643v1→v2` §4–5 的 inter-batch 以及 2PC/3PC、LAN/WAN、训练/推理边界；`2407.21705v1→v2` Appendix Motion VAE/Table 7（Tables 2–4 在 v1 已有）；`2402.12276v1→v2` §4.6/Table 4 的这两种后置 QPP 读取器。报告每项链接对应 exact v2 与旧 v1，不把旧内容或之后版本混入当日增量。
- 核对未形成重要修订的样本：[Quest 2406.10774v1](https://arxiv.org/html/2406.10774v1) 与 [v2](https://arxiv.org/html/2406.10774v2) 核心方法、数据和指标不变，变化为致谢；[FLUTE 2407.10960v1](https://arxiv.org/html/2407.10960v1) 与 [v2](https://arxiv.org/html/2407.10960v2) 所见正文在引言/讨论/致谢改字，无 kernel 或实验条件的新边界；[2406.06484v1](https://arxiv.org/html/2406.06484v1) 与 [v2](https://arxiv.org/html/2406.06484v2) Delta Rule 变化在摘要外的实验叙述、图表引用等，未见新的并行或评价合同；[2404.03605v1](https://arxiv.org/html/2404.03605v1#S6.T4) 和 [v2](https://arxiv.org/html/2404.03605v2#S6.T4) 均有同八 H100、同训练 batch 和相同 TPS 的 Table 4，标题 `Training Throughput` 不是新测实验。`2408.12320` PolyRouter 与 `2408.13423` 长视频专家链的 v1/v2 核心正文及 caption 经规范化比对未见变化，不因版本自增再入。

## 官方入口的日期边界与有限恢复

- OpenAI 检查 [官方 RSS](https://openai.com/news/rss.xml) 当周及 [2024-08 API Changelog](https://developers.openai.com/api/docs/changelog) 20 日微调与 29 日 File Search；Anthropic 检查 [Research](https://www.anthropic.com/research) 附近主题查询与 [Newsroom](https://www.anthropic.com/news?subjects=alignment) 历史排序，8 月 27 日 Artifacts 为 GA，不是新 tool contract。Google 检查 [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)、[8 月博客](https://research.google/blog/2024/08/)，以及 [Gemini Gems/Imagen 3 推出](https://blog.google/products-and-platforms/products/gemini/google-gemini-update-august-2024/)；用户可设置可复用 instructions、Imagen 3 扩展可用范围，但不据此写 28 日新的训练机制。Meta 查 [第 10 页](https://ai.meta.com/blog/?page=10) 的 [Infosys 案例](https://ai.meta.com/blog/built-with-llama-infosys) 及 29 日周边，不用合作案例替代机制证据。
- [Qwen 博客 RSS](https://qwenlm.github.io/blog/index.xml) `pubDate` 换到 UTC+8 为 `2024-08-29T00:24:00+08:00`，与 [Qwen2-VL 官方篇](https://qwenlm.github.io/blog/qwen2-vl/) 页面 29 日一致。[DeepSeek 发布目录](https://deepseek.com/en/transparency/) 、[2024 日志](https://api-docs.deepseek.com/updates/) 可见边界未发现当日主线，9 月 V2.5 归窗外。[MiMo 项目](https://github.com/XiaomiMiMo/MiMo) 首波官方披露 2025 年，不在这个时间。MiniMax [英文](https://www.minimax.io/blog) / [中文](https://www.minimaxi.com/blog) 及 [Agent Tech Blog](https://agent.minimax.io/docs/techblog) 的当前可见技术入口加 8 月 26–30 日定向检索；只恢复近窗 [8 月 31 日 Video-01](https://www.minimax.io/news/Video-01)，不从现行门户反推 2024 全量。
- ByteDance [英文论文 API 数据](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) 的 `page_token=0/20/40` 分别返回 19、18、10 条可见数据，`total=52`，尾页 `has_more=false`；可见的 7 月 29 日至 9 月 3 日在两端，无法将未见的五条做零命中断言。技术博客 `article_type=2` `0→20` 可见 `2+0`，尾页 `has_more=false`；可见 10/12 月记录不证明 8 月历史完整，补官方定窗主题检索，无需周档重扫。百度 [千帆变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 8 月 26–30 日段的 28 日仅 SDK 支持调用已有能力（包括批量预测停止），未证明底层取消原子性或交付状态有变化。
- Z.ai [Research](https://www.zhipuai.cn/zh/research) 当前目录不能覆盖全部 2024；[KDD 官方回顾](https://www.zhipuai.cn/zh/news/69) 页面为 2024-09-12，能确认团队在 KDD 提过 GLM-4-Plus、GLM-4V-Plus 和 CogView3-Plus，不给首公开的具体日。窗边相互不一致的二手报道只当线索，已定窗检索主办方场次和官方 BigModel 日志，无可用于正面命题的同期原件。单独的 [官方 CogVideo 更新](https://github.com/zai-org/CogVideo#project-updates) 与 [HF 公开权重 release commit](https://huggingface.co/zai-org/CogVideoX-5b/commit/c08ffaca2d5f52fa4a7c766c0a20ef556e3fc88f) 支持 CogVideoX-5B `2024-08-27`；首页 `createdAt` 不能代替权重公开。8 月 28 日 `03:42:30Z` [模型卡更新](https://huggingface.co/zai-org/CogVideoX-5b/commit/eb62d3daa28387c6fbf81735de3110353ba7e419) 只新添现有 weight-only 量化（encoder/transformer/VAE）与已有 offload/tiling 的用法，显存值在旧卡已经存在；没有新增受控质量/时延对照或新发布依赖，未纳入。
- Kimi 目标日以 [官方功能记录](https://platform.kimi.com/blog/posts/changelog) 为准，同时定窗查询该模型名、企业 API 与缓存条款；较早的 [缓存公测](https://platform.kimi.com/blog/posts/context-caching) 和较晚的 [Kimi Latest](https://platform.kimi.com/blog/posts/kimi-latest) 都不能给 `moonshot-v1-auto` 补写 8 月 28 日的路由目标、兼容或缓存语义。企业和缓存只保留公开变更类型，不作技术候选。
- MLCommons [结果公告](https://mlcommons.org/2024/08/mlperf-inference-v4-1-results/)、[Mixtral 设计](https://mlcommons.org/2024/08/moe-mlperf-inference-benchmark/)、[v4.1 exact README](https://github.com/mlcommons/inference/blob/v4.1/language/mixtral-8x7b/README.md) 和 [LoadGen 的同 tag](https://github.com/mlcommons/inference/blob/v4.1/mlperf.conf) 四件一起核。后续当前 `master` 的质量与 token 参考并不相同，不采用；[勘误](https://mlcommons.org/results-change-log/) `Round 4.0` 的 `8/28/24` 行处理的是旧 preview 未转 available，独立于 v4.1 suite。未引入被勘误的结果作正面证据，不遍历厂商提交与后续轮次。
