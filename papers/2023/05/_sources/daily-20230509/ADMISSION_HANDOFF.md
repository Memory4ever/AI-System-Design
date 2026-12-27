# 2023-05-09：05-08 来源窗首批准入

作者交接，非独立回执。北京时间 05-08 自然日对应 UTC `[2023-05-07T16:00:00Z,2023-05-08T16:00:00Z)`。

## 已读覆盖与当窗版本

- [arXiv 01:20:31Z](https://web.archive.org/web/20230508012031id_/https://arxiv.org/list/cs/new)实体的 New/Cross/Replace 三段均是 Mon May 8，269/45/142 共 456；[01:33:11Z](https://web.archive.org/web/20230508013311id_/https://arxiv.org/list/cs/new)与 [15:46:58Z](https://web.archive.org/web/20230508154658id_/https://arxiv.org/list/cs/new)三实体有序 ID 行 SHA256 都为 `87aa60a07480be14eb2626b89b4ff57217261713553b25bd2c58a6c0564080a9`。按 12 分类下 LLM 推理/训练、检索/Agent、GPU 系统、视觉与跨模态、评价/表示筛，主题线索 70/2/15；非阅读总量。DataCite 本日 673 日登记、72 条主题线索，只作交叉发现，不代表更早公开或覆盖所有修订。
- [OpenAI News RSS](https://openai.com/news/rss.xml) 1492 节点按北京时间为 0，[Google 博客 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-07T16%3A00%3A00Z&published-max=2023-05-08T16%3A00%3A00Z&max-results=50)本窗 0；精确 Research 和 Google/DeepMind Pubs 无本窗 CDX。[Anthropic 12:36:56Z](https://web.archive.org/web/20230508123656id_/https://www.anthropic.com/research)实际最晚为 05-04 Composition & Superposition，再至 03-16；是当时可查研究目录，而非全天完整事件流。旧 FAIR、Qwen、DeepSeek、Kimi、Z.ai、ERNIE 技术博客、MiniMax 同日精确 CDX 回包皆空。Hunyuan 未访问。
- [ChatGLM #954 实际仓提交](https://github.com/zai-org/ChatGLM-6B/commit/79aff8dff4a7e66410b756098b2c3ab732edca88)：只按合入的单独分支提交 `486edfed8144112489d620678aee2f7c2d939664` 定位 `ptuning/main.py`，不要把合并 first-parent 显示的 README 链接、CLI readline 和另日 Web demo 补丁一起计进本事件。原固定 generation `max_length=512` 改为输入上限加目标上限加一，train 数据长度选择与评估/预测的总长参数因而不再常量错配。作者说修复空结果，当前只验代码语义、不验通过率、模型容量或线上可靠性；不是固定 new-token 预算。合并 05-08 12:18:32 BJT，可达历史总 368、本日 2（该改动和合并）；ERNIE legacy 512/0。拟 PLATFORM-EVALUATION-SYSTEM、2+1+2=5，重要正确性纠错触发深入，Books 不一定需要新段。
- [IBM AIHWKIT discussion #504](https://github.com/IBM/aihwkit/discussions/504)看了原始正文与两条答复，旧帖 `2023-05-07T07:54:34Z` 属前一天；两条答复 `2023-05-07T16:37:41Z`/`16:40:24Z` → BJT 05-08。回复指出正常模拟设备模型的噪声/非理想可使 evaluation 时重复前向不一致，并说明已有权重转换入口。未见同配置测试或修复发布，不把回复当新的算法、缺陷复现或普遍模拟保证。此具名排除供独核。

## 首批实际题摘的提议

| 原始 v1 | 要核对的具体设计判断 | 拟 owner 与评分 |
| --- | --- | --- |
| [TAED 03101](https://arxiv.org/abs/2305.03101v1) | 以语音条件 decoder 替代传统无条件 transducer predictor；检验在同流式延迟下的 WER／翻译对照。 | MULTIMODAL-REPRESENTATION；2+2+2=6 |
| [BIRD 03111](https://arxiv.org/abs/2305.03111v1) | 小库模式对照扩到实际取值和查询执行效率，分开结果正确与可执行；只研究普通、可授权数据集上的良性 SELECT 和评价，不进漏洞。需定点核官方 benchmark 发行与论文。 | PLATFORM-EVALUATION-SYSTEM；3+2+2=7 |
| [MUCMM 03125](https://arxiv.org/abs/2305.03125v1) | 共性与各模态独有部分用不同相关约束拆开，但梯度图不是因果分离；读真正的共性/特有消融。 | MULTIMODAL-REPRESENTATION；2+2+2=6 |
| [Prolex 03129](https://arxiv.org/abs/2305.03129v1) | 语言模型提搜索顺序，有限程序约束与示范一致性由另一路验收；只核普通仿真 LfD、搜索时间和完整分母。 | MULTIMODAL-EMBODIED-VLA；2+2+2=6 |
| [Chain-of-Skills 03130](https://arxiv.org/abs/2305.03130v1) | 多跳检索技能按模块重新配置；核共享预训练、专家隔离和未见数据的跨技能对照。 | AGENT-RAG；2+2+2=6 |
| [SALIENT++ 03152](https://arxiv.org/abs/2305.03152v1) | 选择远程节点 feature 缓存按采样纳入概率而非度；核同图、节点和 GPU 计数，不能将 1 台 vs 8 台加速归于缓存。 | TRAIN-DISTRIBUTED-TRAINING；2+2+2=6 |
| [Hardware-Accelerated Communication 03165](https://arxiv.org/abs/2305.03165v1) | 将 edge 推理多节点路由、跨 GPU 传输和端到端延迟分账；查数据量、硬件、通信配置与 SLO 条件，不作普遍收益。 | INFER-PD-DISAGGREGATION；2+2+2=6 |
| [AttentionViz 03210](https://arxiv.org/abs/2305.03210v1) | 将多样本 Q/K 放到共享投影，不再只看单样本注意图；核二维投影偏差、实例与实际原始注意权重，非因果。 | WORLDVIEW-REPRESENTATION；2+1+2=5 |
| [Verify-and-Edit 03268](https://arxiv.org/abs/2305.03268v1) | 对普通 QA 先暴露模型轨迹，再用外部证据选择性纠句，查证据错配和 verifier 自证，不采用攻击案例。 | AGENT-RAG；2+2+2=6 |
| [Deep RL at Scale 03270](https://arxiv.org/abs/2305.03270v1) | 正常室内垃圾分类任务的模拟先验、真实经验和辅助感知分责，真实规模与 held-out 物体才可检查外推；先核出版/作者更早公开。 | MULTIMODAL-EMBODIED-VLA；2+2+2=6 |
| [HiPool 03319](https://arxiv.org/abs/2305.03319v1) | 分段后用图传播信息，不把段各自决策后合并；核同 token 档和长样本的局限，不当生成模型长上下文。 | MODEL-LONG-CONTEXT；2+2+2=6 |
| [MindGames 03353](https://arxiv.org/abs/2305.03353v1) | 把观测者可见信息和嵌套信念分别建模，比较表现随规模不完全单调；形式测试不等心理能力。 | PLATFORM-EVALUATION-SYSTEM；2+2+2=6 |
| [DisenBooth 03374](https://arxiv.org/abs/2305.03374v1) | 普通物体图像个性化共享对象编码、把每张参考背景作为独立 nuisance；查身份一致和文字遵从是否分测，不进入仿制真实个人。 | MULTIMODAL-GENERATIVE-PARADIGMS；2+2+2=6 |
| [OTSL 03393](https://arxiv.org/abs/2305.03393v1) | 同表结构改 token 语法和序列长度；区分可解析和真实单元格结构、图片编码与解码成本。 | MODEL-TOKENIZER；2+2+2=6 |
| [Descend 03448](https://arxiv.org/abs/2305.03448v1) | 普通 CUDA kernel 的所有权和同步规则前移到静态类型核验，检查比较 kernel 的实测开销和可编译表达范围；只关心防御正确性。 | INFER-GPU-MEMORY；2+2+2=6 |
| [Bilinear Layers 03452](https://arxiv.org/abs/2305.03452v1) | 写出双线性层的显式三阶交互，区分可分析形式与真实模型内部 feature；不声称安全可证或通用性能优于 GLU。 | WORLDVIEW-REPRESENTATION；2+2+2=6 |
| [BSL 03518](https://arxiv.org/abs/2305.03518v1) | 用源任务学习软提示的低维空间而不是固定随机空间，查相似任务假设和 API 输入权限。 | AGENT-PROMPT；2+2+2=6 |
| [WikiWeb2M 03668](https://arxiv.org/abs/2305.03668v1) | 按网页段结构选择图文 global tokens，检验同真实内容下比全注意更省是否仍保跨层实体。 | MULTIMODAL-REPRESENTATION；2+2+2=6 |
| [COLA 03689](https://arxiv.org/abs/2305.03689v1) | 属性对象错配以组合 holdout 测，联合轻适配器对同等数量单模态调参；查是否可靠跨域。 | MULTIMODAL-REPRESENTATION；2+2+2=6 |
| [Vera 03695](https://arxiv.org/abs/2305.03695v1) | 学得的常识 plausibility 代一轮模型自我评分，离开训练任务的 calibration 与实际证据资格分开。 | PLATFORM-EVALUATION-SYSTEM；2+2+2=6 |
| [Otter 03726](https://arxiv.org/abs/2305.03726v1) | 在 OpenFlamingo 上组织多样本图文指令数据，核同任务、多图交互和显存配置；须查早期作者 artifact 关系，不签“同 GPU 预算”。 | MULTIMODAL-REPRESENTATION；2+2+2=6 |

代表性排除：[Diffusion Explainer 03509](https://arxiv.org/abs/2305.03509v1) 是面向入门解释的可视化工具，未给对原模型机制的新干预或可比结果；[APO 03495](https://arxiv.org/abs/2305.03495v1)有普通任务线索，但题摘夹有不在本批采用范围的评测，暂只保留普通文本分类/理解的高层 cue，不读或采用能用于绕过的实验、示例及流程。[2305.03288](https://arxiv.org/abs/2305.03288v1)对象为统计上的 Gaussian MoE 参数一致性，不能借术语直接并入稀疏 Transformer 路由，未见受控迁移约束，停止。

尾项依改判信号核 03204、03347、03403、03510、03573、03610、03653、03701：例如普通 CAAFE 必须独立外层评估把执行成功、回测分数与 feature selection 的数据权限分开，不能用演示代收益；文本扩 query 不等搜证。Replace 先查 2212.01692、2304.04354、2304.09797、2304.11477、2304.14732、2305.01624 等具名版本差。安全、隐写等范围外或启用风险只记身份不深读。
