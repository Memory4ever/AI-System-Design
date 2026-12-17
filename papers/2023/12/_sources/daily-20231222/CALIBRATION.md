# 2023-12-22｜独立首批准入校准

复核者：12-16～12-20 日期作者（未参与本日报告写作）。BJT 窗 2023-12-21，UTC `[2023-12-20T16:00Z,2023-12-21T16:00Z)`；仅读 [SCREENING](SCREENING.md) 首批与明确的近邻，不签 §6。

- 独立比较 [04:49Z](raw/arxiv-cs-20231221044904.html)、[04:59Z](raw/arxiv-cs-20231221045945.html)、[15:35Z](raw/arxiv-cs-20231221153547.html) 的全部条目行：三组相同 SHA-256 `0aa9f70e46aec184b269b33b689d9968e6cc138fb03a389ef8945c945dbae9d8`；Thu 21 三段 337/52/241、末项 #630。五拟入及三代表排除均 New；直接榜只定 arXiv 公告日。DataCite 原响应确 851/851 unique、单页，是 2312 精确 DOI 登记窗的发现上界，不是日级主题分母。
- [当期规则](raw/arxiv-schedule-20231219.md) 12-20 ET 20:00 = 12-21 01:00Z。核 [登记原件](raw/datacite-window-p1.json)，五条 findable；#125 Lookahead v1 12-20 02:55:15Z、上界 03:29:31Z，双界同 BJT 日；#37 StreamDiffusion v1 12-19 18:18:33Z、上界 12-21 03:23:59Z，名义下界 12-20 01:00Z，跨日依实榜。#325 DMD 双界 12-21 01:00～03:42:10Z；#114、#286 也与该批及各自登记吻合。未将源列表余项、各机构、非表内发行或 Replace 证据签成覆盖。

| 原件 | 独立准入意见 |
| --- | --- |
| [#37 StreamDiffusion v1](https://arxiv.org/abs/2312.12491v1) | 准入，Ch24。把不同帧的去噪阶段装入同一计算 batch 是吞吐/交互排队的变化，CFG 近似与跳过相似帧不能被冒称基线等质。核 FPS、TTFT/每帧就绪、队列等待、分辨率、GPU 与同配置质量；[PyPI 0.1.0](https://pypi.org/project/streamdiffusion/0.1.0/)的 12-22 上传不是 12-21 论文的公开时钟。 |
| [#114 Frontier v1](https://arxiv.org/abs/2312.12705v1) | 准入，Ch36。限定拓扑/collective/并行组合的实证，不因规模亮眼通过；分别核硬件测量、投影/假设、per-GPU 与系统总量以及是否训练到收敛。[ORNL 正式记录](https://www.ornl.gov/publication/optimizing-distributed-training-frontier-large-language-models)为后来的 ISC 版本，不替 v1；有 v2 时按其实际公告和内容单独判。 |
| [#125 Lookahead v1](https://arxiv.org/abs/2312.12728v1) | 准入，Ch48。检索 trie 拼共享前缀，一次核验后才能提交，确切改变草稿来源和预算对照。分清限制候选的策略、减少模型步骤和实际推理成本；greedy token 一致不自动推出随机采样分布保持。同名 concurrent n-gram 解码不可混作本稿。 |
| [#286 GR-1 v1](https://arxiv.org/abs/2312.13139v1) | **技术准入；先定点核早稿**。关键信号是无动作标注的视频预训练，再让带语言/机器人状态的动作微调共训未来图像和动作，不是能生成视频就能控制。要求匹配无视频/无预测目标数据、机器人示教量、模拟/真机任务分母。存在明确 [ICLR OpenReview forum](https://openreview.net/forum?id=NxoFmGgWC9) 线索；该页挑战、官方 API 本次 403，未取得首公开字段；[作者项目页](https://gr1-manipulation.github.io/)未见早于本批的带日期同版正文。不能以早投稿倒推已公开，也不能宣称已排除早稿。 |
| [#325 DMD v1](https://arxiv.org/abs/2312.13252v1) | 准入，Ch23。显式 FOV 条件在特定几何和数据下解开某部分射线尺度歧义，和训练域混合、目标表示与采样步数须分开看；焦距缺/错、未见相机范围是边界。DeepMind 12-20 目录标签转向论文，不能证明当天已有可访问正文。 |
| [#7 PowerInfer](https://arxiv.org/abs/2312.12456v1) | 维持不重计论文首发：[IPADS 同期 PDF](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf)与[作者仓 12-19](https://github.com/Tiiny-AI/PowerInfer#news)给同核心。12-21 arXiv 有独立时钟，只核确有实质新增的内容，不倒移旧机制。 |
| [#271 Radiology](https://arxiv.org/abs/2312.13103v1)、[#189 RadEdit](https://arxiv.org/abs/2312.12865v1) | 前者维持领域排除。后者读完整原榜摘要后建议**关闭本窗近邻**：多 mask 的确是编辑约束，但本文的三种 shift、训练数据和诊断针对胸片病变/医疗装置共现，未见脱离医学的基础模型评价或机制证据，不以“反事实”绕开范围。若正文已有明确通用模型或非医主要对照，才按该实际增量复开。 |
| [#87 sequential ICL](https://arxiv.org/abs/2312.12655v1) | 额外近邻建议按标准候选审阅：受控滑窗函数族在扰动 y 标签时还能保留部分 ICL 能力、随噪声加重又退步，为序列位置结构能否独立提供证据的局部反例。限定 toy GPT-2 与原合成函数族，不授自然语言归纳回路解释。 |

已核 5/5 拟入及 3/3 首批代表项，另读一个具体近邻。不替作者定最终清单、证据深度、Books 或除该处之外的日期。
