# 2025-04-19：第二批有界题摘筛选

只作作者准入判断。身份与日期依 [原榜](DISCOVERY.md#原榜)，榜位为整页顺序；不把完整榜当逐篇审阅任务。按入场机制、结果反侧和出版线索对下列题摘分派，独立复核不用重读宽榜。

| New / Cross 的精确原件 | 具体增量与审阅临界 |
| --- | --- |
| [#17 RAG Fairness v1](https://arxiv.org/abs/2504.12323v1) | 2+2+2=6。检索来源与模型大小改变偏差方向，retriever 微调/滤除不只是提示重写；需限定公开数据、人群、指标及是否保任务性能，不签 8B 通用阈值。 |
| [#29 Detecting Modification of Black-Box LLMs v1](https://arxiv.org/abs/2504.12335v1) | 2+2+2=6。只取防御的服务行为回归：以固定提示与文本分布检验漂移，模型不同和模板/采样变化的因果识别不能混；不展开进攻或其复现。 |
| [#43 Hidden MoE Collaboration v1](https://arxiv.org/abs/2504.12359v1) | 2+2+2=6。用共选结构来选择裁剪而不只按单专家激活频次；字典关联与实际剪除的干预贡献分开，核同剪枝比和恢复成本。 |
| [#46 DMM v1](https://arxiv.org/abs/2504.12364v1) | 2+2+2=6。用风格条件与 teacher score 重组同基座多 checkpoint，和直接 weight interpolation 明确不同；核 teacher 总成本及每风格独立质量。 |
| [#80 D2FT v1](https://arxiv.org/abs/2504.12471v1) | 2+2+2=6。微调中按注意力模块省算/省通信，并用分配优化顾机器负载；只对视觉基础模型的实际测法，不把算量估计当训练 wall-clock 或推到语言模型。 |
| [#100 AdaVid v1](https://arxiv.org/abs/2504.12513v1) | **日期保留，不送正式准入。** 原拟 2+2+2=6（更窄表示换更多帧，另有短片聚合）；已找到窗前同核心作者稿的版本，但未证窗前公开或可排除窗前公开，见下节。 |
| [#105 Knowledge Update Playground v1](https://arxiv.org/abs/2504.12523v1) | 2+2+2=6。用直接记忆 vs 间接推理拆报新知识写入，并测试训练期自生成 memory token；直接改进不能拿来认证间接能力。 |
| [#136 Prior Distribution v1](https://arxiv.org/abs/2504.12585v1) | 2+2+2=6。区分可读出任务信息与输出受先验牵制，再定点干预层；限定确定性任务、替代解释和 held-out co-occurrence。 |
| [#162 Hierarchical Synthetic Data v1](https://arxiv.org/abs/2504.12637v1) | 2+2+2=6。训练用分层合成制造跨位置信息与可验证任务，阶段 RoPE 拉伸和数据独立；1M 可运行不等自由文本推断或吞吐。 |
| [#169 VLMGuard-R1 v1](https://arxiv.org/abs/2504.12661v1) | 2+2+2=6，限防御评估深入。冻结下游模型的输入侧保护层是否兼顾正常效用，与提高安全 judge 分是不同问题；§3.1–3.5 分别核 GPT-4o judge、VLGuard-Safe、固定预算以及去掉效用训练数据的效用反退。不采用原攻防案例、提示或绕过。 |
| [#174 ACoRN v1](https://arxiv.org/abs/2504.12673v1) | 2+2+2=6。按检索噪声类型训练更可保留支持片段的摘要压缩器；答案字符串、完整支持、鲁棒性和压缩/推理总费分开。 |
| [#229 Lossless Token Pruning v1](https://arxiv.org/abs/2504.12778v1) | 2+2+2=6。late interaction 的安全删 token 要看 MaxSim 支持，训练正则与检索分值不变条件不可混；经验保排序不授任意 query 的数学无损。 |
| [#257 MLRBench v1](https://arxiv.org/abs/2504.12845v1) | 2+2+2=6。跨语长窗由检索扩大到聚合、否定/不可知与多跳，分开看所测模型/语言；相对无干扰基线的 30% 允许降幅是作者定义，不是绝对准确率或上下文硬界。 |
| [#350 Conflicting Evidence v1](https://arxiv.org/abs/2504.13079v1) | 2+2+2=6。把答案多义与噪声冲突同放一个受控任务，证据比例变化提供失效反侧；多 Agent 归因与调用预算另核。 |
| [#370 FreshStack v1](https://arxiv.org/abs/2504.13128v1) | 2+2+2=6。IR run 以 nugget 支持来对照，2/5 技术主题 reranking 未改善是机制边界；合成 nugget/候选池不能当完备人标。 |
| [#372 EBRM v1](https://arxiv.org/abs/2504.13134v1) | 2+2+2=6。在原 RM 之上重估标签噪声与不确定性，不能由 post hoc 称无任何训练；仅防御性统计及 proxy reward 过优化，不抽取危险测试内容。 |
| [#373 Sequential Monte Carlo v1](https://arxiv.org/abs/2504.13139v1) | 3+2+2=7。只审无害结构/语义条件：粒子按延迟到来的约束得分重分配，不同于仅掩去非法 token；核近似后验、解码预算与失败条件，不取危险领域案例。 |
| [#391 REVERSE v1](https://arxiv.org/abs/2504.13169v1) | 2+2+2=6。训练自校验与生成中回滚/重新采样区分；保重新采样额外预算、停止、误报率和基础模型质量，不把拒答当纠错。 |
| [#395 MIRAS v1](https://arxiv.org/abs/2504.13173v1) | 3+2+2=7。在线关联记忆的网络结构、内目标、保留正则和更新规则可独立选择，比较旧 Titans 而非重复同已发表架构；Google [后续官博](https://research.google/blog/titans-miras-helping-ai-have-long-term-memory/)是 2025-12-04，不回填。 |
| [#406 Regist3R v1](https://arxiv.org/abs/2504.12356v1) | 2+2+2=6。增量 stereo map 假设能改多视图空间状态更新的质量/成本；核 map 接口和顺序误差，定点看是否超出普通场景重建。 |

**具名负样及日期。** #9 Capybara-OMNI 的完整题摘只支持多模态 recipe/发布，未说明哪个独立机制改变配比或交付；#24 HM-RAG 的 query rewrite、多路检索和投票为常规模块链，摘要对比没识别新交互约束；#123 CDF-RAG 的图路径验证不等因果识别，没有可分离因果真值的证据；#128 Evolutionary Policy Optimization 是传统 Atari 两环境上的 EC+PG，无范围内直接联系；#126 MetaSynth 披露领域适配与多 Agent 生成，暂仅核通用数据多样性，本文题摘主要采用金融/生物域结果，不能转成本项目普适规律。#297 有明确重叠信号，已定点见 [修订记录](REPLACEMENTS.md#代表排除和定点剩余)。#74、#108 属 OpenReview 定点早稿线索，外部原件状态见来源表，不以 ICLR 标签把投稿日变发布时间。

**#378 撤回排除（已有独立回执）。** [arXiv 精确 v1](https://arxiv.org/abs/2504.13145v1) Comments 明示由 arXiv 因作者身份争议且不能核实而撤回，历史中 v1 也标 withdrawn；精确 HTML/PDF 404 不是通常的外部材料缺口。撤销初拟准入，不评分、不作证、不进 Books。后续 v2 的提交为 04-18 19:36:21Z，即北京 04-19 03:36:21，已过窗，且仍不是公开日期；不拿 v2 补 v1。复用[已有独立排除](INDEPENDENT.md)，不重复请求。

## 实际核对与独立准入名单

从 [04-18 官方原榜回放](https://web.archive.org/web/20250418051633id_/https://arxiv.org/list/cs/new)的 `dt a[title=Abstract]` 取上列 20 个 New／Cross 位置，另取 New #297。21/21 个确切 ID、位置及完整摘要与精确 v1 摘要页相符（仅规范空白、去摘要前缀；#169/#297 本轮补取，其余用已实取原件）。这是 arXiv 公告的日期证据，不覆盖作者另有的更早传播，也不表示正式必要正文或 Books 已复核。当前交 **20 项拟准入**（表中 19 项加 #297）；AdaVid 单列日期保留，不入确定候选。

| 校准组 | 交非作者定点核验 |
| --- | --- |
| 优先机制／反侧 | #395 MIRAS（关联记忆四个可独立替换的选择，不把后来的 Google 官博当首发；Ch22 已有具体承载可留正式比差）；#373 Sequential Monte Carlo（只限无害格式和语义约束）；#229 Lossless Token Pruning（定理资格与检索实验分开）；#43 Hidden MoE Collaboration（共选 proxy 与同预算裁剪干预）；#136 Prior Distribution（任务信息可读出不等行为因果）；#297 Retrials（[精确摘要页](https://arxiv.org/abs/2504.12951v1)明示与 [FoA](https://arxiv.org/abs/2405.06691)文字重叠，现有重试对照并非 FoA 的选择实验；请审实质差额，不作撤回或重复家族评分）。 |
| 其余具名拟准入 | #17 RAG Fairness、#29 Black-Box LLM Modification Detection（只防御审计）、#46 DMM、#80 D2FT、#105 Knowledge Update Playground、#162 Hierarchical Synthetic Data、#169 VLMGuard-R1（只防御误报／效用和限制）、#174 ACoRN、#257 MLRBench、#350 Conflicting Evidence、#370 FreshStack、#372 EBRM（只统计与正常效用）、#391 REVERSE、#406 Regist3R（Cross，核增量状态接口是否超出一般重建应用）。 |
| 代表排除抽检 | #9 Capybara-OMNI、#24 HM-RAG、#123 CDF-RAG、#126 MetaSynth（仅相关范围）、#128 Evolutionary Policy Optimization。只按上述理由抽检，不要拉回整榜；#378 与 #157 复用已签回执。 |

**#100 AdaVid 日期保留。** [作者项目文件历史](https://github.com/chaitanya100100/chaitanya100100.github.io/commits/master/?path=AdaVid%2Findex.html)的 `0cd0839`（北京 04-11 09:40:59）只有占位页，固定版本的相对 PDF 路径 404；`ca348da`（北京 04-17 08:20:04）[固定页](https://raw.githubusercontent.com/chaitanya100100/chaitanya100100.github.io/ca348daaa8ecaa6fa38881b926eea4af938b07a2/AdaVid/index.html)和 [04-18 02:34:51Z 项目实档](https://web.archive.org/web/20250418023451id_/https://chaitanya100100.github.io/AdaVid/)逐字节同一（3,268 B，SHA-256 `272e4f03038aff48f57781c1b5d66f083dd5f3c7e2a6bb7d7c2d3268c10a69bd`），已有实际方法、评价与作者 PDF 链，arXiv 链标 coming soon。 [`ca348da` 固定 PDF](https://raw.githubusercontent.com/chaitanya100100/chaitanya100100.github.io/ca348daaa8ecaa6fa38881b926eea4af938b07a2/AdaVid/Patel2025AdaVid.pdf)与 [04-19 19:48:15Z PDF 捕获](https://web.archive.org/web/20250419194815id_/https://chaitanya100100.github.io/AdaVid/Patel2025AdaVid.pdf)同为 1,869,585 B、SHA-256 `1d0f41278aaedf3c51f9dfa7fd3ab790e0a9022ea651d5f70e4b5465d9319bc7`；与 [arXiv v1 PDF](https://arxiv.org/pdf/2504.12513v1)同为 14 页，PDFKit 纯文本逐行仅多 arXiv 标戳。项目实档给北京 04-18 10:34:51 的公开可见上界，不等站点发布下界；Git 历史只是前日已有文件，公开 GitHub 事件定点只见 04-11 的 master push、没有能够绑定 `ca348da` 的发布记录，不由未观测断言未公开。[EDGE 会程](https://cvpr25-edge.github.io/)是 06-12，不能替代当时作者公开时钟。请独立核两种口径，不评分、不移既有日报日期；仅待能界定北京时间归属的同期项目／PDF 公共回放、带该 revision 的作者公开发布或部署记录。

**#406 Regist3R 的早期线索限界。** [官方仓库历史](https://github.com/Liu-SD/Regist3R/commits/main/)实见 03-19 具名代码提交和 04-13 `74b4ea3`；该 [04-13 固定 README](https://raw.githubusercontent.com/Liu-SD/Regist3R/74b4ea3604f77a9be7fc1deca58c1aaf5d952c7a/README.md)仍为 DUSt3R，不能证明同核心作者正文已公开。目标日附近仓库可用回放只得 09-16，[ACM 登记](https://api.crossref.org/works/10.1145/3746027.3755466)的正式发表为 10-27；不据此将 arXiv v1 改归其它日期。独立席位优先判断实际增量状态接口、质量／代价是否跨出常规几何重建。
