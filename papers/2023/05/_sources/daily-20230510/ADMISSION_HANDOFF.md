# 2023-05-10：05-09 来源窗作者交接

UTC 半开 `[2023-05-08T16:00:00Z,2023-05-09T16:00:00Z)`。以下为作者筛选、来源和证据停点，未独立验收。

## 实际实体与机构材料

- [01:01:56Z](https://web.archive.org/web/20230509010156id_/https://arxiv.org/list/cs/new)与 [01:15:33Z](https://web.archive.org/web/20230509011533id_/https://arxiv.org/list/cs/new)均见 Tue May 9 的 New/Cross/Replace，533/64/363 共 960；原顺序 `arXiv:ID</a>` 的 SHA256 为 `db34dc87837d71623faaf6ade04af8cc1589379f4d736fc207bf7784bf2db24d`。[00:12:57Z](https://web.archive.org/web/20230509001257id_/https://arxiv.org/list/cs/new)和 [00:24:17Z](https://web.archive.org/web/20230509002417id_/https://arxiv.org/list/cs/new)实际还用 Mon May 8 456 条。主题同义线索 New/Cross/Replace=105/4/36，限 12 类的模型架构、训练/优化、推理 kernel、多模态图文和空间、RAG/Agent 评估，无全文齐读。宽 DataCite 分页 1200 登记、112 初线索，非官方公告或覆盖判断。
- OpenAI [News RSS](https://openai.com/news/rss.xml)1492 日期节点包含唯一当窗的 [神经元解释发布](https://openai.com/index/language-models-can-explain-neurons-in-language-models/)，原 RSS `Tue, 09 May 2023 07:00:00 GMT` → BJT 15:00；旧 Research 精确 CDX 空，但有作者主报告而非全来源阻塞。
- Anthropic [当窗 Research 11:52:30Z](https://web.archive.org/web/20230509115230id_/https://www.anthropic.com/research)实体最近仍见站标字符串 05-04 的 Composition & Superposition；[Claude's constitution](https://www.anthropic.com/news/claudes-constitution)是另版的实际当日 News 原文，JSON-LD 与 OpenGraph 日期 `2023-05-09T00:00:00.000Z` 且可见日期一致，只用日期，不把 midnight 当实际发布时刻。作者说 Claude 的 principle 集相较 [2022 论文](https://arxiv.org/abs/2212.08073v1)已更新；当天新增的是已标日期的政策材料，给读者可见的指导来源，不是训练步骤、当期控制组或可复制的部署保证。拟 2+1+2=5、TRAIN-RLHF 仅报告（或复核后以无新增机制关闭），不用原则文本替测量，且不复述不必要的安全细目。
- [Google Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-08T16%3A00%3A00Z&published-max=2023-05-09T16%3A00%3A00Z&max-results=50) 0；Google/旧 DeepMind Pubs、旧 FAIR、Qwen、DeepSeek、Kimi、智谱 Research、ERNIE 博客、MiniMax 当窗精确 CDX 都为空。ChatGLM 368/旧 ERNIE 512 可达提交按 `[1683561600,1683648000)`均 0，非全站零。Hunyuan 未打开。

## OpenAI 神经元报告：提请先校准

[原技术报告](https://openaipublic.blob.core.windows.net/neuron-explainer/paper/index.html)的静态 HTML 只呈目录、日期和作者；方法正文从同原站 [index.bundle.js](https://openaipublic.blob.core.windows.net/neuron-explainer/paper/index.bundle.js)载入。读取 bundle 中作者布置的 Setting、Algorithm step 3、Ablation scoring、Human scoring、Limitations 文本而非运行不受信任脚本。作者用 GPT-4 根据输入／激活产文字假设，再从该解释模拟激活。相关分衡量同一批 token 的激活共变，不是唯一机制；另用模拟值替换原模型单神经元并相对均值替换基线比较输出 Jensen–Shannon divergence。相关约 0.9 时，纯随机片段的平均 ablation score 约 0.3，top+random 约 0.6，这两组不能混成一个全网准确率。人评在同一批片段与可见激活下对五个解释排序，是解释质量代理而非完整因果真值。作者概览报告公开 GPT-2 的 307,200 个自动解释，但只有约千量级解释分 ≥0.8，抽样不是 OOD 或单元独立见证。拟 `WORLDVIEW-REPRESENTATION`、3+2+2=7，深入到 activation 相似与原网络行为两个验收对象；下游功能和相关置信不冒充普遍可解释，已见 [Ch5 当前论点](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)后再定实际 Books。

## 首批实际题摘拟入选

以下取自 05-09 榜实际完整题摘，链接是精确版本。暂不是锁定候选或已完成证据。需要安全限定的仅留正常任务证据，不读风险启用细节。

| v1 | 论点限定 | 拟 owner、评分 |
| --- | --- | --- |
| [DSR-LM 03742](https://arxiv.org/abs/2305.03742v1) | 感知事实与加权规则推演分工，比较外部符号图与端到端基线的监督预算及长度失效。 | AGENT-PLANNING；2+2+2=6 |
| [RegularGPT 03796](https://arxiv.org/abs/2305.03796v1) | 共享参数加按长度走不同深度、局部窗口；检验正则语言长度外推和不是固定计算深度。 | MODEL-LONG-CONTEXT；2+2+2=6 |
| [Diffusion ODE MLE 03935](https://arxiv.org/abs/2305.03935v1) | 区分训练速度参数与高阶匹配、评价去量化；低 bits/dim 不等全部图像或通用现实时延。 | MULTIMODAL-GENERATIVE-PARADIGMS；2+2+2=6 |
| [Residual Prompt Tuning 03937](https://arxiv.org/abs/2305.03937v1) | 给 soft prompt 单独的残差重参数而不是改主模型，核训练参数、实际提示长度、初始化和 lr 扫描。 | TRAIN-LORA；2+2+2=6 |
| [xQG4xDR 03950](https://arxiv.org/abs/2305.03950v1) | 把跨语言查询生成移到文档侧增强向量；线上 query 不走生成，不等重建索引、离线生成免费。 | AGENT-RAG；2+2+2=6 |
| [Diffusion-NAT 04044](https://arxiv.org/abs/2305.04044v1) | BART 转向离散 masked 更新，把扩散和非因果填充对齐；固定质量下同时核并行步数、上下文与采样成本。 | MULTIMODAL-GENERATIVE-PARADIGMS；2+2+2=6 |
| [Self-Edit 04087](https://arxiv.org/abs/2305.04087v1) | 普通程序合成先用题给样例执行普通功能测试，再给编辑器诊断；验隐藏测试和等预算，不涉及漏洞利用。 | AGENT-REFLECTION；2+2+2=6 |
| [Plan-and-Solve 04091](https://arxiv.org/abs/2305.04091v1) | 分开遗漏步骤、计算和语义错误，核同模型提示和样例条件是否支持“计划先行”的受限收益。 | AGENT-PLANNING；2+2+2=6 |
| [UDR 04320](https://arxiv.org/abs/2305.04320v1) | 统一演示检索训练量尺为 LM feedback 排序，核任务/模型迁移和训练打分是否独立。 | AGENT-RAG；2+2+2=6 |
| [Unfaithful CoT 04388](https://arxiv.org/abs/2305.04388v1) | 正常多选评估中控制输入因素，见答案改变却解释不提；把输出正确、解释一致及实际依赖分开。先核作者早期博客或报告。 | WORLDVIEW-LLM-INTELLIGENCE；3+2+3=8 |
| [Step-by-Step Instructions 04429](https://arxiv.org/abs/2305.04429v1) | 修改 SFT 的指令分步与顺序而不只加文字；验覆盖新任务和顺序反例。 | TRAIN-SFT；2+2+2=6 |
| [LAS-Diffusion 04461](https://arxiv.org/abs/2305.04461v1) | 先壳 occupancy 再只细化占据部位，二维局部条件与三维控制分责，查一致性和失败区域。 | MULTIMODAL-GENERATIVE-PARADIGMS；2+2+2=6 |
| [False-negative VLP 04474](https://arxiv.org/abs/2305.04474v1) | 对负例权重按部分匹配的浓度再调，而不是假定一张图和所有其它文不相关；核条件和普通跨模态对照。 | MULTIMODAL-REPRESENTATION；2+2+2=6 |
| [SNT 04526](https://arxiv.org/abs/2305.04526v1) | 训练时改变参数化以便后续压缩，查量化/剪枝与普通 optimizer 的训练预算及未压时质量。 | TRAIN-PRETRAINING；2+2+2=6 |
| [HiFi 04573](https://arxiv.org/abs/2305.04573v1) | 用任务相关性选少数 head 更新，比较随机门控、等更新比例与分析/梯度成本。 | TRAIN-LORA；2+2+2=6 |
| [HistAlign 04782](https://arxiv.org/abs/2305.04782v1) | 当前状态对齐历史 cache 的训练，而不是 KV 内存缓存本身；先看合成状态需求、再分解文字忠实与困惑度。 | AGENT-MEMORY；2+2+2=6 |
| [CoFe 04835](https://arxiv.org/abs/2305.04835v1) | 结构相近、相互多样、单例简单三种示例性质；虚构词和未覆盖结构给出组合泛化的反侧。 | WORLDVIEW-LLM-INTELLIGENCE；2+2+2=6 |
| [Random Padding 04859](https://arxiv.org/abs/2305.04859v1) | 绝对位置在微调时实际梯度曝光不均，重分配长度档；核尾部关系和训练/测试长度，不泛化全部相对位置法。 | MODEL-POSITION-ENCODING；2+2+2=6 |

代表性排除：[N-back 03731](https://arxiv.org/abs/2305.03731v1)比较不同时期的人类资料和 ChatGPT 行为，但任务接口和策略权限不同；不能从分数相似反推人类工作记忆同机制。[Refining Responses 04039](https://arxiv.org/abs/2305.04039v1)题摘主要是自评分的文字迭代，缺能改变判断的匹配指标；用几项 GPT-3.5 与 GPT-4 样例不能签新机制，愿接受独核补到等预算对照才改判。[MPC 04533](https://arxiv.org/abs/2305.04533v1)需要除了模块接线之外具体的长期一致性或回读失败诊断，当前题摘未显示该对照。

尚需短核：03981 的多目标和采样是否在相同总训练预算独立获益，04160 较早作者 repo 与独立跨模态控制，04329 的角度验证是否有证据层的实际对照，04465 的 100×/200×具体 reference 和净 latency，04639 的普通仿真实际传感器缺失对照，04673 只核记忆代理相关不读潜在泄漏增强，04722 的归纳偏置反侧，04749 的 ICLR 2023 早稿，04790 的早稿/实际同数据消融，04926 的旧 RelPose 差值。Replace 优先 TabPFN、Quantized Sparse Tensor Cores、ALCOP、校准、SelfCheckGPT、LLM-Adapters、Causal Reasoning、PET 和 OctFormer；不由当前版本号推测当期增量。
