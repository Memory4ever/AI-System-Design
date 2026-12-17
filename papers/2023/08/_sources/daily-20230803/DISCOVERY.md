# 2023-08-03 Daily：历史来源与首批筛选

本窗只含 2023-08-02 北京时间，即 UTC `2023-08-01T16:00:00Z`（含）至 `2023-08-02T16:00:00Z`（不含）。[同期 arXiv 日程和公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)给出对应常规美东周二晚公告，并非逐篇提交时间。未使用 Catchup，也未访问混元。

[窗内的同期 arXiv CS new HTML](https://web.archive.org/web/20230802030542id_/https://arxiv.org/list/cs/new)全页实际回放，显示接收范围 07-31 至 08-01，名义公告 08-02，页脚 1–516。New #1–276、Cross #277–319、Replacement #320–516 均有标题。CDX 用 exact `arxiv.org/list/cs/new`、UTC `20230802000000..20230802155959`、状态 200、digest collapse 和 limit 8，取到 03:05:42Z 的正文。主题先筛语言模型、上下文/后训练、多模态生成、Agent/工具/检索、硬件/执行/调度，再通过题摘判断语义；没有给全部公告建逐项审阅队列。

## 首批送校

- [SKiC v1](https://arxiv.org/abs/2308.00304v1)：分别提供基础操作与组合示例，以检验组合任务能否由 ICL 激发，拟 Ch8。需核有无独立控制、能否外推从未见的技能而非组合。
- [MetaGPT v1](https://arxiv.org/abs/2308.00352v1)：以 SOP 和结构化产物约束多角色交接，预审区分正文实验与更早公开项目，需核确版实际对照，拟 Ch82，不由角色名称推出分工有效。
- [SelfCheck v1](https://arxiv.org/abs/2308.00436v1)：用逐步核查为多条输出加权，数学集上可定点对比无检查/投票；不能把同模型自评视作外部真值，拟 Ch80。
- [Tool Documentation Enables Zero-Shot Tool-Usage v1](https://arxiv.org/abs/2308.00675v1)：用工具文档替代挑选演示的压力，在几类工具和专门题集上对比实际使用；需核同候选和动作条件，拟 Ch78。
- [CodeBPE v1](https://arxiv.org/abs/2308.00683v1)：在代码域拆开 token 长度与下游任务质量，关注 tokenizer 规则的对照而非只比 token 数，拟 Ch11。
- [LISA v1](https://arxiv.org/abs/2308.00692v1)：将输出的分割标识与外接掩码生成器联系，须核 marker hidden 和像素 decoder 的训练/推理消费，不以单项榜单宣称理解，拟 Ch23/24 交接。
- [Three Bricks v1](https://arxiv.org/abs/2308.00113v1) 与 [COLOR v1](https://arxiv.org/abs/2308.00221v1) 是独立论文，分别核低误报理论的假设和消息式水印的有限实验，不混成一个实证或来源保证，拟 Ch72。水印只做生成器审计和误报边界，不提供攻击绕过复现。
- 初步排除：`2308.00447v1` 的工具 DAG 是方案示例，题摘无足以确认执行合同或规模规律的对照；`2308.00121v1` 只保留论文身份与防御核查边界，不提取或复现自动化攻击操作；传统视觉/医学和 IoT 应用不按类别默认入选。
- 重要修订线索：`2212.10947` Parallel Context Windows、`2302.00083` In-Context Retrieval、`2304.11082` Alignment Limits、`2307.02477` Counterfactual Tasks、`2307.15411` ICL——先核对应版本及是否改了命题；`2303.00848` 与前一日实际修订须仅按精确版本去重，不同事件不据列表名重复纳入。

## 具名修订复核

重读同期 [CS 公告](https://web.archive.org/web/20230802030542id_/https://arxiv.org/list/cs/new)的具体榜位，再把各 `abs` 的提交序列与该次 Replace 匹配；日期取榜，不把提交日作为公开日。旧版仅用于定位具体差额。

| 榜位与事件 | 版本差额及处置 |
| --- | --- |
| #388 [Parallel Context Windows v3](https://arxiv.org/html/2212.10947v3) | 对照 [v2](https://arxiv.org/html/2212.10947v2)及[七月 ACL 正文](https://aclanthology.org/2023.acl-long.352/)，后两者未提供 LLaMA/RoPE 对照。本窗 v3 §2.1、§3 新增 RoPE 中重用位置和 LLaMA 7B/13B/30B/65B 的 ICL 验证；作为重要修订。旧版已有比较题上升、桥接题下降，v3 Table 4 保留，不据此另记新结果。 |
| #397 [In-Context RALM v3](https://arxiv.org/html/2302.00083v3) | 对照 [v2](https://arxiv.org/html/2302.00083v2)的 §3–5、§6 及图 1/2。正文对应机制和主要对照不变，改图位置及引文，§6 加外部 factuality 结果一句，未在本材料产生新对照。引用不当作当日论文发布。 |
| #402 [Diffusion Objectives v5](https://arxiv.org/html/2303.00848v5) | 与前一日已审 [v4](https://arxiv.org/html/2303.00848v4) 是不同事件。v5 §2/§4 重排解释和改名；移出 §5.1 的 Fisher 命题原 v4 附录 G 已含，v5 附录 G 仍需 score 表示相应对数密度梯度，不能据正文简写去掉假设。v5 §6 Tables 2–3 保留对应数值；附录 L 新增 512×512 样例（含不同 guidance、且说明排除含人图像），不是新同条件统计对照。不重列。 |
| #425 [Alignment Limits v3](https://arxiv.org/html/2304.11082v3) | 与 [v2](https://arxiv.org/html/2304.11082v2)对照：v2 §3.1 Corollary 1 已有双分布比较，v3 将其改写为 Theorem 2，旧单分布界移到 Appendix C，Appendix D 新增比较证明。对数自变量的符号问题从旧版延续；新附录又把第二个分布的结论写成第一个分布。RLHF 联系仍是猜想。按独立复核回执记为争议，不采数值边界。 |
| #466 [Counterfactual Tasks v2](https://arxiv.org/html/2307.02477v2) | 对照 [v1](https://arxiv.org/html/2307.02477v1) 的 §2、§4–5 及附录反事实理解检查：措辞、引号及断段调整，没有新增本窗任务设计或改变主要对照结论，不能用后来正式版倒填。 |
| #502 [ICL Label Perturbations v2](https://arxiv.org/html/2307.15411v2) | 对照 [v1](https://arxiv.org/html/2307.15411v1) §3–4 同模型对比与 §7 结论；结论改字，不新增噪声/失衡实验或改变结论。已有 v1 日期与审阅不动。 |

## Three Bricks 日期边界

- [08-02 同期公告 #31](https://web.archive.org/web/20230802030542id_/https://arxiv.org/list/cs/new#item31)直接支持 arXiv 公告在本窗。辅助交叉核对：[arXiv v1](https://arxiv.org/abs/2308.00113v1) 的 `Submitted=2023-07-26T17:56:36Z` 不等于公告；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2308.00113) 的 `relationships.client.data.id=arxiv.content`、`state=findable`、`registered=2023-08-02T01:13:18.000Z` 与本窗公告一致。按同期日程，单看提交的最早名义界是北京时间 07-27 08:00，跨日区间不能单凭 DOI 命中截成 08-02。
- 公共事件档 [GH Archive 2023-07-27-8](https://data.gharchive.org/2023-07-27-8.json.gz) 实际找到 `PushEvent`、`public=true`，`2023-07-27T08:27:40Z`（北京时间 16:27:40），仓库 `pierrefdz/pierrefdz.github.io`，`refs/heads/master`，head 与唯一推送 commit 均为 [244dab0](https://github.com/pierrefdz/pierrefdz.github.io/commit/244dab025e26c2fca8dd0c7cc0e3d3ffa45910e8)。该公开提交可直接取得[九页 PDF](https://raw.githubusercontent.com/pierrefdz/pierrefdz.github.io/244dab025e26c2fca8dd0c7cc0e3d3ffa45910e8/assets/publis/threebricks/paper.pdf)，SHA-256 `903c3ba560bff322a1603f629544128a3fa76ab117dbc77268faa0b4cbf2ccc4`。证据是公开推送携带正文，不依赖站点是否已建成、`show: false` 是否隐藏索引、或页面事后写的日期。
- PDF 与 [arXiv v1 PDF](https://arxiv.org/pdf/2308.00113v1)不同字节；按页提取并折叠空白后，只有第 1 页多出 arXiv 标识行，第 2–9 页一致，包含相同的检测统计假设、实验表和多比特扩展。因此相同核心正文最迟已在北京时间 07-27 公开；08-02 不是首次公开，也未观察到重要修订。仅给出最晚已知的窗外日期，不在本任务为早于 07-27 的可能版本定日；不移动任何既有候选。

## 机构窗口的补核

- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)解析全部 1,459 个日期字段后转北京时间，筛 07-27～08-08；只找到 08-01 15:00 的[研讨会报告](https://openai.com/index/confidence-building-measures-for-artificial-intelligence/)，08-02 无此 RSS 入口条目。
- [Google Research 博客](https://research.google/blog/2023/08/)实际两页，第一页最早 08-15，[第二页](https://research.google/blog/2023/08/?page=2)列 08-03、08-08、08-09。另查 [DeepMind 新闻档第 10 页](https://deepmind.google/blog/page/10/)，以 [RT-2](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/) 和 [SynthID](https://deepmind.google/blog/identifying-ai-generated-images-with-synthid/) 原文约束前后边界；两组博客均不代替研究出版目录。
- [Meta 技术发布](https://ai.meta.com/blog/audiocraft-musicgen-audiogen-encodec-generative-ai-audio/)和 [Newsroom](https://about.fb.com/news/2023/08/audiocraft-generative-ai-for-music-and-audio/)为同一 08-02 家族。当前已证分发与波形读出入口，尚不可引用当前主分支为同期代码，也不把 MusicGen 或 AudioGen 原论文搬入本窗。
- [千帆 08-02 原变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B48%E6%9C%88)要与同页 07-27 预置模型已有 SFT/部署、08-22 才增 Prompt Tuning 区分。8 月 2 日只明确冻结原权重、训练低秩部分的本模型适配选项；没有披露秩、工件合并协议或可比加速，不提前写成 Books 差额。

## 日源停止位置补核

- [Anthropic Research](https://www.anthropic.com/research)首屏内嵌的有日期研究切片在 07-20 至 08-15 只见 08-08 的 influence functions 原稿；[Alignment Science 纪年](https://alignment.anthropic.com/)的 8 月栏是该原稿及同日[说明](https://www.anthropic.com/research/influence-functions)，7 月栏是两篇 CoT 论文。保留完整历史 Research 日档缺口。
- [Google Research 论文目录](https://research.google/pubs/)的 `year=2023&category=natural-language-processing` 请求没有选中 2023、首项仍是 2026。另从 [DeepMind Publications](https://deepmind.google/research/publications/)及官方域检索 08-02 附近的语言模型、生成和训练，未得到可替代日档的有日期清单。[Meta 出版第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)为 08-22 至 08-01（邻项日期 08-03、08-01），[第 26 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=26)为 07-26 至 07-09；切片未见 08-02 另篇，不外推 FAIR 历史快照或站外首发。
- Google 论文目录的 [07-30](https://web.archive.org/web/20230730121647id_/https://research.google/pubs/)及 [08-08](https://web.archive.org/web/20230808110608id_/https://research.google/pubs/)回放均返回 200，但页面分别载入独立的历史索引 [07-30 JSON](https://web.archive.org/web/20230730121647id_/https://research.google/static/data/publications-540be8b76adec2e1792bc159fb497997682792fac2c9db42b591dd3730f458f5.json)、[08-08 JSON](https://web.archive.org/web/20230808110608id_/https://research.google/static/data/publications-2d716b2f95b72d1f258751a1ee50167190d7c999d6eb7aa2e4f2adde11cd76de.json)，两个索引在存档及现域均为 404。200 页面不代表论文条目恢复；需取到任一可用历史索引或有日期的独立出版原件再重开。
- [Qwen 发布史](https://github.com/QwenLM/Qwen#news-and-updates)初代开放权重 08-03；旧博客转向 [Qwen Research](https://qwen.ai/research)，未提供本窗旧日档。DeepSeek 官方首页无早期档；公开组织仓的创建时间升序最早可见是 DeepSeek-Coder（10-20 UTC），[作者制品元数据](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-6.7b-base)创建于 10-23 UTC，不等于公开时点。Kimi [平台博客](https://platform.kimi.com/blog)可见列表末尾 2024-05-29；公开组织仓含 2023 年 3 月创建的组织及项目站仓和 11-10 UTC 创建的 Cookbook，创建不为论文归日，历史提交补查遇 API 限额。
- [智谱研究目录](https://www.zhipuai.cn/zh/research)当前可见内容未提供 2023 年逐日目录；[ChatGLM2 作者更新](https://github.com/zai-org/ChatGLM2-6B#更新信息)的 32K 为 07-31、CodeGeeX2 为 07-25；窗口内的默认分支提交查询曾为 HTTP 200 空数组，后续限额不另作佐证。现代目录和仓库切片不替代机构全档。
- Seed [论文目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=5&page_token=0&order_desc=true)用 `x-tt-locale: US`、`publish_year=2023`、`count=5` 和正反排序各翻 `page_token=0/5/10`，同组 11/11，末页 `has_more=false`，按北京时间邻项为 PolyVoice 06-13 与 MagicEdit 08-28。[同接口博客类型](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=5&page_token=0&order_desc=true)在 2023 为 0、无下一页；同请求换 2024 有 2 条、取消年份有 60 条。结论只限现行目录，不证明未收录的 2023 首发不存在。
- [ERNIE 当前技术博客](https://ernie.baidu.com/blog/zh/)未恢复同期日档；[ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)默认分支窗口查询曾返回空。限定 08-02 的官方域补检只见已记录的千帆选项、主题外的[行业应用](https://cloud.baidu.com/news/news_b7fbf251-45fb-4368-97fb-0454fb6c03c7)。MiniMax [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)和 [Agent](https://agent.minimax.io/docs/techblog)目录未给本窗原件；公司[历史披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf)有先于本窗的 abab 系列和 2023 年 11 月 Speech-01，不能以未见原件判机构不适用。

## 分类补检与具名差额

- 十二分类精确 `arxiv.org/list/<category>/new` CDX，以 UTC `20230801160000..20230802155959`、HTTP 200、`limit=5` 查询：11 类空，唯一 [cs.CL 20230801201338Z](https://web.archive.org/web/20230801201338id_/https://arxiv.org/list/cs.CL/new)页眉是 08-01。[08-04 cs.CV recent 首屏](https://web.archive.org/web/20230804094912id_/https://arxiv.org/list/cs.CV/recent)指向 08-02 的 `pastweek?skip=134&show=25`，目标回放 404。宽榜 New/Cross/Replacement 足供本窗主题补检，不代替独立分类档；取到 08-02 日级分榜、同期邮件或目标分页才定点重开。
- #81 [Instructed to Bias v1](https://arxiv.org/pdf/2308.00225v1) 是 08-02 宽榜 New。[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2308.00225) 的 v1 Submitted 为 08-01 01:39:25Z，findable 记录 registered 为 08-02 01:15:55Z（北京 09:15:55），月精度 Available 不作逐日凭证。§3–4、Table 2、Appendix C 的处理/控制差分能检验评价盲区，但不同模型版本的差分不能单独识别指令微调或 RLHF 的因果。保留窄候选待非作者校准，不用后来的 TACL 版替换。
- #251 [JIANG v1](https://arxiv.org/html/2308.00624v1) §2 和 Table 2 混合改变语料、词表和架构，未隔离中文词表与近邻筛选所得收益，不以配置组合改写设计结论。#69 [Generative Models as a Complex Systems Science](https://arxiv.org/abs/2308.00189v1)的题摘是行为分解倡议，没有足以改变评测或生产流程的具体检验；#176 工具 DAG 的初筛处置不变。
- #411 [Matcha v2](https://arxiv.org/pdf/2303.08268v2)对 [v1](https://arxiv.org/pdf/2303.08268v1)补视觉先验限制解释、少样本提示示例和参数说明，原主动取证闭环已存在，不以新增演示重列。#450 [Tiny Subspaces v2](https://arxiv.org/pdf/2305.17446v2)对 [v1](https://arxiv.org/pdf/2305.17446v1)保留构造、冻住子空间和异常方向消融的结论，补引用及表述，不重列。#484 [EmotionPrompt v3](https://arxiv.org/pdf/2307.11760v3)对 [v2](https://arxiv.org/pdf/2307.11760v2)未带入后续长稿的人评增量，不重列。
- #457 [Decoupled Diffusion v2](https://arxiv.org/pdf/2306.13720v2)经主线程局部独立核查改判为本窗重要修订（[版本记录](https://arxiv.org/abs/2306.13720v2)：v2 提交 08-01 17:12:55Z；原榜 08-02 Replacement #457）。与 [v1 附录](https://arxiv.org/pdf/2306.13720v1#page=14)相比，附录式 (12)/(17) 改噪声项符号，但正文式 (12) 未改，附录式 (13) 的中间符号及交叉项不闭合。仅以争议／暂缓入 [日报 §4](../../03/README.md#decoupled-diffusion-v2)，不重复评分、不采用公式、不进入 Books；重开须作者勘误或自洽确版，不是对整日的独立验收。

## llama.cpp 按需源

- [master 窗口查询](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-01T16%3A00%3A00Z&until=2023-08-02T16%3A00%3A00Z)页面内嵌八个提交，含本窗两侧记录，不能把返回条数当本窗事件数。按完整 UTC 字段和 PR / release 页对齐；范围是非空的具名发布与影响正确性的变更，不普扫普通 PR。
- [#2480 PR](https://github.com/ggml-org/llama.cpp/pull/2480)开启 08-01 14:21:02Z（窗前），08-02 08:27:20Z 有版本更新，最终公开合并 `4f6b60c77652cdfc9d5545fe247ae5d764815598` 于 08-02 14:48:10Z；[master-4f6b60c](https://github.com/ggml-org/llama.cpp/releases/tag/master-4f6b60c)指向同一 SHA，release 页时间 15:23:56Z，两者均在北京 08-02。查 [CUDA 读入／写回](https://github.com/ggml-org/llama.cpp/blob/4f6b60c77652cdfc9d5545fe247ae5d764815598/ggml-cuda.cu#L2955)与[模板分派示例](https://github.com/ggml-org/llama.cpp/blob/4f6b60c77652cdfc9d5545fe247ae5d764815598/ggml-cuda.cu#L3719)：末有效输入行上界来自输入行数与块基址；旧有写回检查不等于新增读取保护，不能由标题给非对齐尺寸、设备及量化路径发普遍兼容性保证。CMake 同改 FP16 启用时的编译架构条件，不混作输出修复或性能证据。
- [#2483 PR](https://github.com/ggml-org/llama.cpp/pull/2483)于 08-01 21:53:18Z 开启，窗内有提案、局部性能讨论及 08-02 15:17:48Z 的分支更新；`468ea24fb4633a0d681f7ac84089566c1c6190cb` 于 08-02 16:04:04Z 才合并，[master-468ea24](https://github.com/ggml-org/llama.cpp/releases/tag/master-468ea24)为 16:43:15Z，都在北京 08-03。实际补丁重排非 K-quant 的向量点积/矩阵乘计算比例，不等同 #2480 的余行纠错；窗内 PR 只保提案线索，不把局部 PR 数据或窗外产物回填本窗。相邻 [08-05 已有 llama.cpp 家族](../../05/README.md#llamacpp-会话状态与服务端修订)的 #2488、#2391 是北京 08-04 的状态写盘和流式交接，不重复计其事件，也不挪原日期。
- 窗内 [#2487 Aquila](https://github.com/ggml-org/llama.cpp/commit/220d9318647a8ce127dbf7c9de5400455f41e7d8.patch)与 [#2475 Chinese LLaMA / Alpaca](https://github.com/ggml-org/llama.cpp/commit/a312193e184b919047f33a5e844d846c5538dbe6.patch)只变 `README.md`，提交说明提到转换不等于这版实际实现。[#2451](https://github.com/ggml-org/llama.cpp/commit/81844fbcfd93a162b7aeaea9e4f2ab1358f7f97e.patch)含 Linux/GCC 警告、测试源后缀及构建/同步脚本改动，[master-81844fb](https://github.com/ggml-org/llama.cpp/releases/tag/master-81844fb)为 08-02 08:40:41Z；没有新的推理机制验证，不单列。#2478 文档错字、#2414 界面主题及 #2459 Metal GQA8 的主线时间均早于本窗，不按分支页计入。
