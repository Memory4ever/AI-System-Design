# 03-21 Daily：本窗原榜与首批准入

只处理北京时间 2025-03-20（UTC `[2025-03-19T16:00Z, 2025-03-20T16:00Z)`）。运行日 2026-12-02，未用 Catchup，不访问用户暂停的混元，不加载别日报告候选。

## 原榜和初筛

以 [历史重放可用性](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250320100000)定位，再实际读取 [20250320090927 的 CS 原榜](https://web.archive.org/web/20250320090927id_/https://arxiv.org/list/cs/new)：HTTP 200，传输 649,299 bytes，解包 2,336,821 bytes，SHA-256 `ad2224b72b6a166e0e5cde8ea4b1e2a42056e69caab8a0c6413c7ae7432adf03`。实际页头 Thursday, 20 March 2025；New #1～409、Cross #410～472、Replacement #473～778。抓取时刻不是发布时钟，分类重叠不重复计。宽榜 778 只是同页条目；首轮在 `language model／tokenizer／Mixture of Experts／KV cache／speculative／scheduling／vision-language／diffusion／world model／multi-agent／reinforcement learning` 的标题查找后，只对下面九个 New 实读完整原榜摘要。其余相关、含糊与具名重要修订仍须按更窄分层处理。

| 榜位与精确原件 | 可核的长期问题；本表不是正式准入 |
| --- | --- |
| New #52 [Stored KV Cache Economics v1](https://arxiv.org/abs/2503.14647v1) | 缓存加速不必然省钱；原稿按复用次数、上下文、输出长度和模型组成计算/网络/存储账。若阈值经受测条件核验，能改变缓存与重算选择，而非任意云价保证。 |
| New #89 [Uncertainty Distillation v1](https://arxiv.org/abs/2503.14749v1) | 在 held-out 上把估值映射到答对频率，再生成置信度监督，分开语义和字面不确定性。定点核同源拆分、答对判据与短回答反侧，不把口头概率当真实风险。 |
| New #149 [Visual AR Cache Limits v1](https://arxiv.org/abs/2503.14881v1) | 摘要声称二次下界；可能给视觉 AR 输入的流式状态选择增加边界。必须先查输入序列、状态定义、近似和归约合法性；不能照搬形式为普通线性 KV 容量定律，也不使用 2026 v2 反填。 |
| New #208 [Right Answer, Wrong Score v1](https://arxiv.org/abs/2503.14996v1) | 改评分抽取与改生成约束会影响不同层；作者用人判检查多种抽取，在专门格式和自由生成间给反侧。把行为质量、判分错误与模型比较分别验证。 |
| New #392 [SkyLadder v1](https://arxiv.org/abs/2503.15450v1) | 固定训练 token 时，前期短窗与后期长窗分配可能减少成本并保长样本迁移。保短窗质量与长窗能力两个验收；先复核 pack、实际模型预算和长任务。独立检查 Workshop 公开身份及有无更早同核正文，不用 v2。 |
| New #399 [FP4DiT v1](https://arxiv.org/abs/2503.15465v1) | DiT 的非均匀分布和 patch-dependent activation 使整数量化未必最佳；作者结合浮点权重舍入和动态激活量化给 W4A6 图像质量对比。需核动态工作和真实 kernel，位宽和质量代理不等推理节省。 |
| New #405 [SWEET-RL v1](https://arxiv.org/abs/2503.15478v1) | 训练时可读额外信息的 critic 给多轮步骤归因，执行 policy 不应继承这份可见性。核监督是谁提供、critic 不泄漏到推理、对照及多轮预算，不由基准均值推出任意协作。 |
| New #281 [World Models in AI Perspective v1](https://arxiv.org/abs/2503.15168v1) | 代表拒收：六个研究方向为观点，题摘无新可验证环境模型、干预、训练或评价契约。不是拒收世界模型。 |
| New #387 [VenusFactory v1](https://arxiv.org/abs/2503.15438v1) | 代表范围排除：AI for Science 领域工具链按 ROADMAP 暂缓；无需扩到专业方法、附件或实现。 |

## OpenAI 具名首发

[官方音频模型发布](https://openai.com/index/introducing-our-next-generation-audio-models/)实际读核心说明、WER 对照、训练技术与 API 范围，页面原始发布日期 March 20, 2025，另记八月 Realtime API 更新，不将后来更新当本窗新增。具名候选仅可取：把转录和受限于预设声音的自然语言风格控制作为独立 API 组件，口音/语言的 WER 与 TTS 控制的验收不同；厂商只披露语音数据、中训练/蒸馏和 RL 等方向，未给可辨别各机制因果的受控消融，不宣布模型实现或端到端优势。转录、TTS 同一发行为一个家族，不立第二候选或研究整个 Realtime 历史。

## 机构夹窗补查

- **OpenAI：** 实取 [Research 历史列表](https://web.archive.org/web/20250320215242id_/https://openai.com/research/index/)，原始卡片首项是 03-20 音频发布，下一项 03-10 frontier reasoning（停于窗前）；另外实际解析 [官方 RSS](https://openai.com/news/rss.xml) 1,434 条按北京时间窗筛，命中同一链接一条，`pubDate` 为 03-20 11:00Z。两入口互证的是当窗已公开的公告，而非全网召回。
- **Anthropic：** [Think Tool](https://www.anthropic.com/research/claude-think-tool) 原件可读，官方 `publishedOn=2025-03-20`，`article:published_time=2025-03-20T00:00:00.000Z`，此处只采用日级归属。03-19 16:19Z 的 [旧 Research 目录回放](https://web.archive.org/web/20250319161904id_/https://www.anthropic.com/research)不能排除之后的本窗更新。候选：在收到外部工具结果后，通过无外部副作用的 tool 留出一个检查规则和输入的节点，而非把它等同于首轮 extended thinking；对照 τ-Bench 四种配置，但 airline 最大增益与优化提示共同变化，且正文 pass¹ 叙述与表格具体数字不一致，不作统一效果量。现页 2025-12-15 的替代建议单列为后续信息，不能当作本窗的原始结论。另核 [Claude 网页搜索初始预览](https://claude.com/resources/articles/web-search)：03-20 原段只为美国付费预览，五月全球更新不回填。只给启用、来源引用和产品用例，未披露 retrieval 设计控制、排名质量或评估方法，为本窗代表排除，不评分；同日 subprocessor note 是服务隐私名录变更，不重复入选。
- **Google：** [Google Research Blog 的 2025 年 3 月历史切片](https://research.google/blog/2025/03/)本次实际取得 HTML，连续日期边界 03-21、两条 03-20、03-18；定点打开两条 03-20 原文。[Load Balancing](https://research.google/blog/load-balancing-with-random-job-arrivals/)复述 SPAA 2024 通用 online load/graph balancing 的随机排列假设与界，无模型请求或 GPU 并行约束下的新结果；[Pixel Watch](https://research.google/blog/loss-of-pulse-detection-on-the-google-pixel-watch-3/)是固有医疗检测场景，不入选。另查 [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)可见切片在 03-24 Gensors → 03-11 Gemini Embedding 间无 03-20 记录；[官方 News 第 8 页](https://deepmind.google/blog/page/8/)读 March 2025 标题，Gemini Robotics 为 03-12，Gemini 2.5 为后发。Google Research Publications 的逐日历史切片还待定点核实，不把 Blog 结果代替。
- **Meta：** 实取 [Meta 官方全局搜索第 9 页](https://ai.meta.com/global_search/?page=9)的 2025 年日期带：相关 Publication 在由新到旧的 03-30 到 03-17 reWordBench 间未见 03-20，随后 03-13 Subobject-level；仅该可读目录切片，不冒称 Research 专题与所有历史条目已恢复。
- **Qwen／Kimi：** 重新对本窗筛选 [Qwen Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)的 13,438 bytes 真实卡片，03-24 Qwen2.5-VL-32B 与 03-06 QwQ-32B 夹窗。对 [Kimi 官方技术 Blog](https://platform.kimi.com/blog)的日期卡停止在 04-07 与 03-03 Muon 技术报告，窗内无卡；独立项目正式发布的 [MoBA](https://github.com/MoonshotAI/MoBA/releases)与 [Moonlight](https://github.com/MoonshotAI/Moonlight/releases)结果只用作具名补检，不把 Releases 页面等同历史代码首发证明。
- **DeepSeek：** [官方 API Change Log](https://api-docs.deepseek.com/updates/)的实际标题 03-24 与 01-20 之间无本窗记录。以 03-20 查询官方产品根，实际重定向到[03-30 00:36:35Z 同期原档](https://web.archive.org/web/20250330003635id_/https://www.deepseek.com/en)，HTTP 200，gzip 原响应 19,103 B，SHA-256 `f661a4d1e673aa2851750b98b89c2ba2019b9acc620a89223d9a95fd26de24d2`；解包为真实 DeepSeek 首页。实际链接 R1、V3、Coder/VL 等老仓及 03-25 产品升版，不是 03-20 研究条目日历。[V3 发布页](https://github.com/deepseek-ai/DeepSeek-V3/releases)与 [R1 发布页](https://github.com/deepseek-ai/DeepSeek-R1/releases)各仅呈具名 v1.0.0（分别 `f6e34dd`、`0cf7856`，页面六月标签不落本窗）；[现 Research Index](https://www.deepseek.com/en/news/)的可读索引下界为 05-14，并不盖窗。已查工程与模型具名切片，没有可用的 03-20 研究日目录；终态只保留该入口，不作正证、不入 Books、不称无遗漏。取得含窗且带日的官方分页或具名技术原件后定点重开。

## 官方目录后界与具名日期纠正

- **Anthropic：** [Research 03-21 08:41:29Z 实档](https://web.archive.org/web/20250321084129id_/https://www.anthropic.com/research)解包 351,619 B、SHA-256 `df214dc812f247b60948906aa5b93de832b4cc5630fa7e7d72fca37239833aa1`，最晚所见 dated research 为 03-13；[Engineering 03-28 10:33:55Z 实档](https://web.archive.org/web/20250328103355id_/https://www.anthropic.com/engineering)解包 242,274 B，文章卡最近一条 `publishedOn=2025-03-20` 是已收 Think Tool，另外为 Jan06、2024 Dec19、Sep19；不能用 Research 精选页的缺卡否定它。[News 03-21 01:09:33Z 实档](https://web.archive.org/web/20250321010933id_/https://www.anthropic.com/news)解包 553,668 B、`fd0915836ef8d6730a1f99b69f4458085fb98f2a6cab1d06b33fa596a0bd6286` 对实际同 slug：Claude Web Search 卡 `2025-03-20T16:24Z` 实落北京时间 03-21，当前仅显示日期的媒体页不能倒填本窗；Gov. Newsom 工作组声明 `03-19T20:45:20.016Z` 是本窗政策回应，不进技术候选。Frontier Red Team 同 slug 的历史 `publishedOn=03-19T17:00Z` 亦为北京时间 03-20，[03-19 18:10Z 原正文重放](https://web.archive.org/web/20250319181000id_/https://www.anthropic.com/news/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)载同字段，解包 272,518 B。该历史字段与相邻日报已有候选的现代 `00:00Z` 日期级标记抵触：不搬动既有候选、不在本窗重复收录、不作正面时间证据；保具名日期矛盾给原 owner。
- **Google 和 Meta：** [Google Research Publications 越过窗尾的实页](https://web.archive.org/web/20250320200151id_/https://research.google/pubs/)解包 270,417 B、`f7b96ddcdb1eafc76c17dc5c52cfa6c7eee3343270116fc6a6f453f1eb5fe5ae`，只有 15 个展示卡，非本窗逐日全部论文；已查当月 Blog 和 DeepMind 三处切片的结果不受影响。[Meta 03-20 23:29:35Z Research 档](https://web.archive.org/web/20250320232935id_/https://ai.meta.com/research/)解包且已核首页结构，SHA-256 `b4b6e72a42e54d8c07e4c7e6731280d6e03ee7ece9e0886e16a9ae6633002df3`，与全局搜索第 9 页是两入口，未提供当窗全发布时间过滤。两源均只缺历史日级目录；对应官方原目录、分页或具名正文出现再定点重开。
- **Seed：** [2025 论文第 2 段](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20)实解 15 条、[技术首段](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=20&page_token=0)17 条。北京 03-20 唯一日期卡为 ID 216，Multi-Reward，指向 [2411.04713 家族](https://arxiv.org/abs/2411.04713)；v1 2024-11 已公，v2 提交 03-20 00:04:47Z 未列本窗原榜，不能从同日目录卡推独立新正文已公开。技术数组以 03-12 与 04-14 夹窗。保此家族的后续具名差额，只有落日或本日存在实质作者正文才另开；不查无关仓。
- **智谱、百度 ERNIE、MiniMax：** 实查三个原入口与当窗归档查询：[智谱](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.zhipuai.cn%2Fzh%2Fresearch&timestamp=20250321160000)最近 2026-06-28，[百度](https://archive.org/wayback/available?url=https%3A%2F%2Fernie.baidu.com%2Fblog%2Fzh%2F&timestamp=20250321160000)最接近 06-30 09:24:52Z，[MiniMax](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.minimax.io%2Fblog&timestamp=20250321160000)实际到 2026-06-01；均不是当窗数据。智谱官方日志下界 09-30；百度已有 03-16 具名模型公告和 06-30 开源，MiniMax 01-15 语言和 04-02 语音是不同产品线。只以这些限定已查，不替历史目录或称零。混元仅用户恢复授权时重开，未访问。

## New 与 Cross 的主线补检

扩展原榜标题的词簇至 learning/transformer 表达力、parallel/communication/low-bit、VLA/diffusion/image token、RAG/tool/evaluation 四路，浏览同页 New #1–409、Cross #410–472 的命中标题。按题目目标、方法与完整摘要语义去重；下面是实际读完摘要的判定子集，而不是四路已收口或全文完成。Replacement 相关标题已定位，重要版本判断待做。

| 原榜条目（精确 v1） | 新增拟定判别，待独立复核的限度 |
| --- | --- |
| #22 [真实机器人同步 vs 异步 RL](https://arxiv.org/abs/2503.14554v1) | 拟 2+2+2=6；物理环境不会等更新结束，动作及时性与 gradient steps 数是两个预算；核 Franka 真机控制时基、同步/异步算法与训练交互条件，不能外推为所有异步后训练都更优。 |
| #40 [Unique Hard Attention](https://arxiv.org/abs/2503.14615v1) | 拟 2+1+3=6；argmax tie rule 是表达力假设，不是无关边角实现，左最、右最及 soft 只在规定精度/位置模型下讨论；定点核语言类严格分离和两种模拟，不能写成普通 LLM 能力保证。 |
| #67 [HaploVL](https://arxiv.org/abs/2503.14694v1) | 拟 2+2+2=6；从已训练组件复用能力、一路早期融合，可对比原生单栈与继续组合式路线；核初始化、视觉 token 与真实训练预算，不能从性能接近断言相同语义或成本。 |
| #87 [GR00T N1](https://arxiv.org/abs/2503.14734v1) | 暂不计为无更早信号的当窗首发。[NVIDIA 技术 Blog](https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/)原字段 `datePublished=2025-03-18T17:40:00+00:00` 是北京 03-19，已披露同核心 VLM 条件与连续动作模块，[同期官方发布](https://nvidianews.nvidia.com/news/nvidia-isaac-gr00t-n1-open-humanoid-robot-foundation-model-simulation-frameworks)另称模型可用。Blog 03-31 修改过，当前指向 arXiv 不能反证 v1 全文何时先可下载；只比较此前披露与 v1 是否新增足以单独报道的结论。没有移动其他日报。 |
| #144 [Quantized Diffusion Personalization](https://arxiv.org/abs/2503.14868v1) | 拟 2+2+2=6；只在文本向量上做估计式更新，不反传也不意味着无训练成本，逐次 forward 数与子空间降噪须和峰值内存分开。核 Stable Diffusion 小样本指标及激活/模型量化路径。 |
| #150 [Wireless TP inference](https://arxiv.org/abs/2503.14882v1) | 拟 2+2+2=6；用模拟聚合替换精确数字 all-reduce 时，误差进入每层、决策不只通信量。核仅模拟的链路/LLM、硬件未验证范围及同步信道假设；不是生产 NCCL 替换。 |
| #165 [MASS](https://arxiv.org/abs/2503.14917v1) | 拟 2+2+2=6；把稀薄数学数据的样本选择与技能图关联；分别核同 token 预算和同质量省 token、参考数据重叠和领域外泛化，避免把图质量当已证明的唯一因子。 |
| #184 [Driving Next-Scene Prediction](https://arxiv.org/abs/2503.14945v1) | 拟 2+2+2=6；帧内模态次序与帧间模型分工，把地图坐标随 ego-action 对齐后再判联合一致性。媒体生成和控制仿真不是同一指标，核一致性证据与范围，不外推真机安全。 |
| #260 [Reasoning Effort](https://arxiv.org/abs/2503.15113v1) | 拟 2+2+2=6；规模可控逻辑谜题中出现增加难度不再增加可观测思考预算的反侧；核输出限制、解题复杂度代理、精度和模型计费，不从单任务推所有推理缩放临界点。 |
| #321 [Efficient allocation of image recognition and LLM tasks](https://arxiv.org/abs/2503.15252v1) | 题摘为在 H100 比较 PyTorch 已有通用并行方法，未区分特定 LLM 通信/内存机制及旧设计在何条件应改变。仅定位实验设置/表题以核实是否漏掉明确反证。 |
| #345 [aiXcoder-7B-v2 / CoLT](https://arxiv.org/abs/2503.15301v1) | 拟 2+2+2=6；让仓库续写训练的反馈明确区分近端捷径与远证据使用。定点核作者发布顺序、CoLT 对、预算和过去的数据暴露，不把 code exact match 称真实使用证据。 |
| #361 [EfficientLLaVA](https://arxiv.org/abs/2503.15369v1) | 拟 2+1+2=5；小样本剪枝策略搜索与视觉投影修补分开，关键是校准策略能否跨未见样本保持质量，及搜索/修补/部署的三份成本；核真实模型、设备和速率边界。 |
| #460 [Solla](https://arxiv.org/abs/2503.15338v1) | 拟 2+2+2=6；把语音指令和环境声的两条读出拆验，用中间 ASR 辅助不代表保全非言语信息；核多任务与难度切片、加枝收益和成本，不因是语音同主题与 OpenAI 接口合并。 |
| #472 [Natural Quantization](https://arxiv.org/abs/2503.15482v1) | 主对象是 qubit 和小型 MNIST 量子网络，不是低位权重/KV 表示或 LLM kernel 的证据；贡献边界关闭，不评分。 |

另一组已实读 New #10、123、152、177、181、194、233、268、279、295、298、311、316、329、343、352 的完整摘要。定点处理尚未完结，特别是 #10 激活抑制与权重遗忘、#194 多模态梯度投影、#316 复杂度评价、#343 读出与采样的反侧；不能按标题或“已有主题”批量排除。

## 第三批准入及边界

同一已验证 SHA 的实际 #10–352 原榜位、题摘和具名正文做定点裁决；以下是交付独立校准的工作，不变成全榜逐篇查。相关工件按原件、先行同核和后置修订分别判断。

| 具名材料 | 作者准入及后续限定 |
| --- | --- |
| #10 [SAUCE v1](https://arxiv.org/html/2503.14530v1#S3) | 拟 2+2+2=6。冻结多模态模型，用稀疏特征激活干预定向改变读出，与改权重、全面拒答、可验证删除均不同。查具体/抽象概念、表内保留指标和探针的未覆盖轴，不作数据删除、隐私或普遍测真。 |
| #152 [PromptPRF v1](https://arxiv.org/html/2503.14887v1#S2) | 拟 2+2+2=6。伪相关反馈不是把全文塞向量；摘要/关键词由不同 extractor 产生后重写查询，保候选选择与二次检索可解释反侧。对照要分 Llama 不同规模、反馈深度、选参、query encoding 和额外生成全费。 |
| #181 [UPME v1](https://arxiv.org/html/2503.14941v1#S3) | 拟 2+2+2=6。评估者也在同模型集合内抽取，分别评视觉消费和正确性并自适应权重；局部对人类排名相关与自评共偏不同。核不自评的约束、独立人标样本、MMStar/ScienceQA 与候选问题生成的先验，不将共识当真值。 |
| #194 [Continual Multimodal Contrastive Learning v1](https://arxiv.org/html/2503.14963v1#S3) | 拟 3+2+2=7。旧模态数据/梯度两侧的空/低能子空间约束更新，而非当前 pair loss 自然保旧关系；相关矩阵、截断奇异值、保形变换和下游联合验，理论假设、小资源实验和不同模态保留成本不混。 |
| #311 [API Documentation RAG v1](https://arxiv.org/html/2503.15231v1#S4) | 拟 2+2+2=6。目标精确文档、top-k 检索及删/扰槽位的对照区分证据可达与模型真的消费；不能用 API 名混扰判默认 RAG 失败。核仓/版本与标签、样本分组和解释范围。 |
| #316 [BigO(Bench) v1](https://arxiv.org/html/2503.15242v1#S3) | 拟 3+2+2=7。程序通过功能测试不保证预期复杂度；对有界输入扫描做经验曲线分类和看实测资源/数量级，不等已证渐近性质。保 dataclass 预处理的筛除、输入形状反侧、多次尝试及同等运行条件。 |
| #329 [MAMM-Refine v1](https://arxiv.org/html/2503.15272v1#S4) | 拟 2+2+2=6。将 critique/refine 实际变成选择预生成备选，与多模型并行扩大候选源分工；分阶段失败、额外模型/长文成本和有限 faithfulness 代理不能合算成通用执行。 |
| #343 [Inside-Out v1](https://arxiv.org/html/2503.15299v1#S4) | 拟 3+2+2=7。将生成覆盖、参考答案是否在候选支持及探针打分区分，揭示 1000 次生成仍不等模型没有可读信号；oracle 加真答案不是部署时可取，也不从 probe 反向证训练真的存知识或认知因果。 |

具名普通排除提交校准：#177 眼动增强的 CodeT5 主要是目标域 code summarization 效果，若任务切片未对齐可复用监督因果则不推编程理解；#233 聚焦同一 ChatRepair 缺陷集的普通修补失败、无待采用的防御或漏洞复现内容，须确认无独立于该 pipeline 的可控比较；#268、#279 分别为反馈选配与特定几何遗忘，不把局部评价移成普遍训练或删除证明，实质进展未见则排；#298 BT + suggestor 的组合要先查新执行失败门，不能用仿真/一台设备结果推出安全；#352 的对齐存在及转移只在其 Gaussian 假设和合成设置，若真实系统不消费即不采为新直接边界。#123/#295 只判断公开且可独立核验的防御增量、比较人口和 false positive/negative；必要时保只可采用的防护边界，不复现或记录会促进攻击、规避的细节。
