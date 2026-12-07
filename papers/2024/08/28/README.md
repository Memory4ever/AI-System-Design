# Daily Research — 2024-08-28

**规范：** V3
**窗口：** 2024-08-27 ～ 2024-08-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:41:41+08:00

## 1. 结论

本窗最值得保留的是两条不能从表面指标推出的约束：**位置可见不等于可在一层内组合关系**，以及**移出 GPU 的归约没有消失，只是把成本转给了主存和拓扑**。分别补入 Ch14、Ch36，保留理论精度模型和实测机器的适用条件。
另有端侧量化、分布式通信与路由、偏好优化、视觉时序及评价候选；这些结果在各自训练、测试或模拟环境中成立，不能合并为生产收益。
CogVideoX 当日可核实的变化是 5B 权重和 2B 权重许可证，不能把后续卡片上的量化、GPU 配置或论文结果回填到当日。
本窗 35 个家族全部完成证据审阅：29 项标准、6 项深入（含三项重要修订及一项发布/许可例外）；2 项落实 Books，余为仅报告。

## 2. 来源覆盖

原件、受限范围、去重与排除理由见[当日发现记录](../_sources/daily-20240828/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方新闻 RSS](https://openai.com/news/rss.xml)定位 2024-08-26 至 09-05 相邻条目；08-26 教育案例/微调讲座不移到本窗，官方状态入口仅见运营事件，不作为机制报告 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[官方新闻历史段](https://www.anthropic.com/news?subjects=alignment)的 08-14 至 09-03；08-27 Artifacts GA 是已发布工件的可用范围扩大，未有新运行时机制说明 | 受阻 | 可核新闻及邻接不证明当日研究目录完整 |
| SRC-GOOGLE-AI | [Google Research 2024-08](https://research.google/blog/2024/08/)与[DeepMind 历史新闻页](https://deepmind.google/blog/page/9/)的 7–9 月邻接；Google 作者的 FLEURS-ASL 由当日 arXiv 定日，同家族只计一次 | 受阻 | 恢复了历史新闻切片，没有查得当日完整机构论文截面 |
| SRC-META-AI | [Meta/FAIR Research](https://ai.meta.com/research/)公开索引，核到[官方 07-29 SAM2 原文](https://ai.meta.com/research/publications/sam-2-segment-anything-in-images-and-videos/)和 08-25～08-30 的定日补检，不把旧 SAM2、Llama 发布移入本窗 | 受阻 | 当前目录无可复验的全量 2024-08-27 切片；可用定日入口未另发现须采用候选 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml)定位当日前后并核 [Qwen2-VL](https://qwenlm.github.io/blog/qwen2-vl/)的 08-29；不是本窗 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方更新史](https://api-docs.deepseek.com/updates/)检当日附近，08-02 API 调整窗外；当日 Fire-Flyer 作者正文由 arXiv 日榜定日，不重复计家族，也不把后来的 3FS 开源回填 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi 平台更新](https://platform.kimi.com/blog/posts/changelog)定位 07-31、08-28 两条邻接；[官方项目组织](https://github.com/MoonshotAI)按长上下文与系统题材定点，没有将后来的项目回填 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 用户暂停，混元主站及不可分材料不扫描、不用替代入口补回 | 受阻 | 用户恢复授权后仅重开本窗此源及不可分材料 |
| SRC-ZAI | [官方研究目录](https://www.zhipuai.cn/zh/research)与 [CogVideo 官方公告历史](https://github.com/zai-org/CogVideo)；核同日 5B 工件、2B 许可及 08-28 之后卡片改动 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)2024 年英文数据页 0/20/40，声明 52 条、实见 47 个而末页 `has_more=false`；另核官方 Blog 可见项和该日技术线索 | 受阻 | 数量与 envelope 不符，历史 Blog 同有限制，中文回退未给可用列表；不推断缺失记录均在窗外 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)和[千帆官方 2024-08 日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)，08-27 两条分别是 DeepSeek-V2 导入案例及 API/SDK 供给，没有足够新增技术机制 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [官方论文目录](https://mimo.xiaomi.com/)及 [MiMo 首发仓库](https://github.com/XiaomiMiMo/MiMo)底至 2025 年首发；2024-08 尚未有此来源 | 不适用 | 无 |
| SRC-MINIMAX | [官方技术博客](https://www.minimax.io/blog)及中文目录，查当日附近；[Video-01 官方发布](https://www.minimax.io/news/Video-01)标 08-31，不移到本窗 | 受阻 | 当前目录未恢复可验证的历史分页；未发现当日可采用的精确技术原件 |
| SRC-ARXIV | [官方 CS 日榜回放](https://web.archive.org/web/20240827051303id_/http://arxiv.org/list/cs/new)，三段完整 534/58/384，按 12 类的主线主题及标题补检，按 ID 跨分类去重，必要时复核版本和正文 | 已检查 | 宽榜未按论文逐一扩读；详细筛选与边界见发现记录 |
| SRC-MLCOMMONS | 定点核 [MLPerf Inference v4.1 官方结果](https://mlcommons.org/2024/08/mlperf-inference-v4-1-results/)，公告 08-28，不是本窗 | 未触发 | 无 |
| SRC-TENSORRT-LLM | 定点核 [v0.12.0 官方公告](https://github.com/NVIDIA/TensorRT-LLM/discussions/2167)是 08-29；MobileQuant 当日原文和实测不依赖此工件 | 未触发 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Network-Offloaded Allgather](https://arxiv.org/html/2408.13356v1) | 2024-08-27 | 硬件 multicast 和独立进展引擎改变发送侧字节与共享注入竞争；2+2+2=6 | 标准完成 | 仅报告：验证在特定网络及微基准 |
| [A Law of Next-Token Prediction](https://arxiv.org/html/2408.13442v1) | 2024-08-27 | 各层线性 probe 的 FVU 改善呈近似等比，区别逐层可读出与实际输出职责；2+1+2=5 | 标准完成 | 仅报告：probe 关系并非因果、也非模型构造保证 |
| [Intelligent Router](https://arxiv.org/html/2408.13510v1) | 2024-08-27 | 路由混部实例时将输出长度预测与同批干扰计入选择；2+2+2=6 | 标准完成 | 仅报告：仿真和负载边界 |
| [Selective Preference Optimization](https://arxiv.org/html/2408.13518v1) | 2024-08-27 | 以响应标签训练小 oracle 估计 token 偏好信号，分开选 token 与训练目标策略；2+1+2=5 | 标准完成 | 仅报告：oracle、数据与比较预算受限 |
| [NoiserBench](https://arxiv.org/html/2408.13533v1) | 2024-08-27 | 检索污染的来源和结构可以产生方向相反的效应，不能用一个噪声档位概括；2+1+2=5 | 标准完成 | 仅报告：受控噪声不是生产检索分布 |
| [FLEURS-ASL](https://arxiv.org/html/2408.13585v1) | 2024-08-27 | 按签者分割，把短句、连续手语及通用多模态模型的零样本失配分开；2+1+2=5 | 标准完成 | 仅报告：一门手语、五位手语译员与特定评测 |
| [Balancing Diversity and Risk](https://arxiv.org/html/2408.13586v1) | 2024-08-27 | 用完整句前缀树测逐步截断的支持集合和风险，不只挑样例；2+1+2=5 | 标准完成 | 仅报告：经验语料支持不是真实全部合法文本 |
| [Symbolic Working Memory](https://arxiv.org/html/2408.13654v1) | 2024-08-27 | 用显式规则匹配维护可执行状态，分离下一步 grounding 与语言模型应用；2+1+2=5 | 标准完成 | 仅报告：规则形式化及基础模型仍限制可迁移性 |
| [DHP Benchmark](https://arxiv.org/html/2408.13704v1) | 2024-08-27 | 用分级扰动和统计检验检查评估器是否辨认质量变化；2+1+2=5 | 标准完成 | 仅报告：受控扰动不覆盖自然质量分布 |
| [PoEM](https://arxiv.org/html/2408.13738v1) | 2024-08-27 | 明确一致性作代理需独立性，再用模型筛选和迭代校准缓解；2+1+2=5 | 标准完成 | 仅报告：共同偏差仍不受一致性单独识别 |
| [DOCE](https://arxiv.org/html/2408.13745v1) | 2024-08-27 | 拆分候选采样、可执行测试筛选与重排，识别多候选预算的作用；2+1+2=5 | 标准完成 | 仅报告：限于本地受控单元测试 |
| [Evaluating Attribute Comprehension](https://arxiv.org/html/2408.13898v1) | 2024-08-27 | 识别属性与理解属性从属关系是不同能力，接口也影响测得的粒度；2+1+2=5 | 标准完成 | 仅报告：跨 VQA/ITM/ITC 不是所有端到端设计的受控比较 |
| [ConVis](https://arxiv.org/html/2408.13906v1) | 2024-08-27 | 从模型先前误述生成反事实视觉输入，给解码提供特异性的对照项；2+1+2=5 | 标准完成 | 仅报告：额外生成及双分支开销、视觉伪影 |
| [MobileQuant](https://arxiv.org/html/2408.13933v1) | 2024-08-27 | 端侧执行限制反推权重等价变换与 activation 范围的联合校准；2+2+2=6 | 标准完成 | 仅报告：特定 Snapdragon 执行路径 |
| [FocusICL](https://arxiv.org/html/2408.13987v1) | 2024-08-27 | 同时校准示例 token 过滤与组间读取，说明窗口容量不等于当前 query 保真；2+1+2=5 | 标准完成 | 仅报告：任务及模型受限，不断言注意力是唯一原因 |
| [Video-CCAM](https://arxiv.org/html/2408.14023v1) | 2024-08-27 | 在视觉 projector 压缩 token 时显式保序，不把跨帧顺序留给无约束 pooling；2+1+2=5 | 标准完成 | 仅报告：帧数和训练条件限制 |
| [Exploring GPU-to-GPU Communication](https://arxiv.org/html/2408.14090v1) | 2024-08-27 | 将主机/设备 buffer、collective 后端、节点关系和拥塞分开归因；2+2+2=6 | 标准完成 | 仅报告：三台机器的实测，不作设备排名 |
| [Dual-Encoder Feature-Pair Attribution](https://arxiv.org/html/2408.14153v1) | 2024-08-27 | 把单一相似度展开为跨输入特征对，区分全局相似与局部对齐；2+1+2=5 | 标准完成 | 仅报告：归因方法不能充当 grounded 因果证明 |
| [Fire-Flyer AI-HPC](https://arxiv.org/html/2408.14158v1) | 2024-08-27 | 把 GPU 的 AllReduce 执行压力移向 host/PCIe，再重分节点内外通路；2+3+2=7 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING，[Ch36 overlap](../../../../books/part-04-training-system/36-distributed-training.md#overlap-不是免费隐藏communication-与-compute-共享资源预算) |
| [SwiftBrush v2](https://arxiv.org/html/2408.14176v1) | 2024-08-27 | 一步蒸馏需要分别控制分布拟合、语义辅助目标和数据预算；2+1+2=5 | 标准完成 | 仅报告：定制的视觉蒸馏与评测协议 |
| [Drive-OccWorld](https://arxiv.org/html/2408.14197v1) | 2024-08-27 | 将动作条件未来占据与规划成本连接，明确预测到选择的接口；2+2+2=6 | 标准完成 | 仅报告：单驾驶数据集且无实车闭环保证 |
| [1-Bit FQT](https://arxiv.org/html/2408.14267v1) | 2024-08-27 | 用优化器对量化梯度方差的响应解释低精度边界，分配非均匀精度；2+1+2=5 | 标准完成 | 仅报告：迁移实验和边缘 kernel 不证 LLM 预训练 |
| [One-layer Transformers and the Induction Heads Task](https://arxiv.org/html/2408.14332v1) | 2024-08-27 | 一层在指定精度模型下的表示成本相对两层构造有明确分离；3+1+3=7 | 深入完成 | 整合：MODEL-SELF-ATTENTION，[Ch14 表达边界](../../../../books/part-02-model/14-self-attention.md#全局可见不等于单层能够表达全局函数) |
| [ConceptMix](https://arxiv.org/html/2408.14339v1) | 2024-08-27 | 以组合难度拆开生成评价及合取失败，人工核对自动评阅；2+1+2=5 | 标准完成 | 仅报告：题目采样和审题模型影响结果 |
| [LogProber](https://arxiv.org/html/2408.14352v1) | 2024-08-27 | 训练暴露形式不同会留下不同 logprob 痕迹，无痕不是无污染；2+1+2=5 | 标准完成 | 仅报告：短问卷和受控微调边界 |
| [Language-specific Calibration for Pruning](https://arxiv.org/html/2408.14398v1) | 2024-08-27 | 控制剪枝校准语言，观测目标语言困惑度与下游任务收益不一致；2+1+2=5 | 标准完成 | 仅报告：无结构稀疏下的质量结果，不是加速 |
| [K-Sort Arena](https://arxiv.org/html/2408.14468v1) | 2024-08-27 | 区分 K 元比较、排序概率更新和配对策略对排名样本效率的影响；2+1+2=5 | 标准完成 | 仅报告：模拟票数不能替代人时及真实质量 |
| [Grounded Multi-Hop VideoQA](https://arxiv.org/html/2408.14469v1) | 2024-08-27 | 多时间区间依据与文本答案独立验收，比较 grounding 表示和训练监督；2+1+2=5 | 标准完成 | 仅报告：第一视角语料下的指标和区域化观察 |
| [Step-by-Step Unmasking](https://arxiv.org/html/2408.14470v1) | 2024-08-27 | 同一可训练参数上限下分阶段开放标量，区分容量和 update 次数；2+1+2=5 | 标准完成 | 仅报告：有限任务与稀疏训练实现 |
| [FoMo-in-Flux](https://arxiv.org/html/2408.14471v1) | 2024-08-27 | 固定更新预算观察当前数据、已见增量回放、旧预训练池和保留率之间的不同作用；2+2+2=6 | 标准完成 | 仅报告：CLIP 式小幅持续更新，不直接给 LLM 配比 |
| [Denoising World Model Learning](https://arxiv.org/html/2408.14472v1) | 2024-08-27 | 用训练时状态监督恢复部分可观测状态并比较实物控制，区别状态估计与规划；2+1+2=5 | 标准完成 | 仅报告：本体和地形实验不等通用环境建模 |
| [CogVideoX-5B 工件及 2B 许可](https://github.com/zai-org/CogVideo) | 2024-08-27 | 新公开 5B 工件；2B 权重许可能力与 5B 分轨；1+2+1=4 | 深入完成 | 仅报告：发布与工件许可事实 |
| [Anchored Preference Optimization v2](https://arxiv.org/html/2408.06266v2) | 2024-08-27 | 重要修订；主评价扩为两个精确 MixEval-Hard split，另加长度控制辅助评价与其限制，不重复评分 | 深入完成 | 仅报告：修订的是比较协议与排序边界 |
| [Minitron v2](https://arxiv.org/html/2408.11796v2) | 2024-08-27 | 重要修订；增加 4B 宽剪/深剪的 TRT-LLM 运行证据，不重复评分 | 深入完成 | 仅报告：不同 batch 的离线吞吐，不是等质量服务证明 |
| [Adaptive Sparse Training v2](https://arxiv.org/html/2407.20584v2) | 2024-08-27 | 重要修订；增加 2:4 训练消融和独立算子对照，不重复评分 | 深入完成 | 仅报告：新对照限于指定模型和稀疏后端 |

## 4. 证据与知识整合

### [Network-Offloaded Allgather](https://arxiv.org/html/2408.13356v1)

§II–IV 将 FSDP 的 Allgather 与 ReduceScatter 竞争拆成接收量和节点注入量：发端一次 multicast，由网络复制，接收侧仍须收到每份分片；检测缺段后走可靠补齐，快路径并不等于可靠协议。§V–VII 的 UCC/InfiniBand 188 节点试验和 BlueField DPA 实验是两层证据：发/收流量和 datapath 进展可测，未来 1.6 Tbit/s 为扩展估算，不是同设备实测；也未报告全量模型端到端训练质量与 step 分布。故只把它保留为共同注入预算下的候选分支。

### [A Law of Next-Token Prediction](https://arxiv.org/html/2408.13442v1)

§2–5 与附录先在 token 对上拟合线性 probe，再用未解释方差 FVU 看逐层可读性；Pythia 的训练轨迹以及 GPT、RWKV、Mamba 的曲线是此构型下的经验拟合。它不使用每层原生语言建模 logits 来测 layer removal，也不把某个 token 对的线性分离当整任务准确率；训练阶段和数据重复率还能改变曲线。该项否定把 probe 指标直接当内部因果职责，不能据此分配层数或删层。

### [Intelligent Router](https://arxiv.org/html/2408.13510v1)

§4 将请求按 prompt/预估 decode 分类，表 1 对不同来源给出长度分类结果；§5–7 用 V100/Llama 2 7B 的混批测量构建工作量代理，在模拟到达的 2,000 请求、20 req/s 的主设置比较 round robin 与 RL 变体。表 2、图 5 显示 router 等待与实例排队可反向变化；长 prefill 的批干扰和未知输出长度都应计账。保持共享实例，无 prefill/decode 物理拆分；作者的平均端到端收益不是生产 P95、优先级或跨硬件承诺。

### [Selective Preference Optimization](https://arxiv.org/html/2408.13518v1)

§3 定义小 oracle 的 DPO 对数比作为 token 奖励估计，分别在 chosen/rejected 中选高/低分关键 token，再用不依赖 reference 的对比目标训目标模型。§4 表 1、图 4 用 UltraFeedback 与 TinyLLaMA/Pythia oracle 对比全 token 和改变筛选率的效果；30% 是文中的比较组，不是跨任务设定。额外 oracle 训练、两侧打分和选择偏差仍付费，未把模型估计认证为逐 token 人类标签，也未证明总训练 FLOPs 同比例下降。

### [NoiserBench](https://arxiv.org/html/2408.13533v1)

§3–4 将已有 QA 的 golden-only 与叠加单一种噪声分开：表 1 在 Llama3-8B-Instruct、Qwen2-7B-Instruct 的七个集合上区分正字、冗余、随机、反事实等输入，表 2 及图 5 再变动背景或异常句。某些额外线索提高本协议得分，反事实等可能误导；有害与有益不是文档的固定属性。噪声由生成、过滤和 NLI 拼接保证可控，不等于自然检索相关性，也不建议在线系统任意加噪。

### [FLEURS-ASL](https://arxiv.org/html/2408.13585v1)

§2–5 的五位认证译员、零样本/签者独立/依赖分割，把身份泄漏和跨签者泛化区分开。表 2–5 比较短句、篇章与时间对齐；其时间 token 和前文建模基线，与 GPT-4o、Claude 3 Opus、Gemini 1.5 Pro 的当时短句表现属于不同实现/设置。零样本模型未显示可用短句译文，不推出所有手语、视听任务或后续模型一概不会；衡量人类基线也受参考译文差异影响。

### [Balancing Diversity and Risk](https://arxiv.org/html/2408.13586v1)

§3–5 与表 1 用 Wikipedia 句子前缀树估计经验支持集合，比较固定和自适应截断在相同 risk 目标下的 recall 与方差；图 6 检查 entropy 对最优截断大小的代理关系。它能解释为什么不能只看单一参数或样例，但前缀观测稀疏、支持集合随语料和域变化；有价值的未观测续写与长程质量不由逐步代理直接评价。保留语料级选择依据，不保留一个通用温度或 top-p。

### [Symbolic Working Memory](https://arxiv.org/html/2408.13654v1)

§3 图 2–4 保存事实与规则的自然语言和符号双表示；规则匹配负责选择适用关系，语言模型负责应用规则和得出新事实。§4 表 1–2 在 CLUTRR/ProofWriter 上比较 GPT-4、GPT-3.5、scratchpad 及分阶段替换。增益有赖于规则能被可靠形式化、状态可覆盖以及每步 grounding；有限数据的成功不能把外置工作记忆等同事实保障或任意任务可验证。

### [DHP Benchmark](https://arxiv.org/html/2408.13704v1)

§3 表 1 预设与任务对应的轻重扰动，再用统计区分度度量评阅模型能否排列原文本与扰动文本。§4 图 4 覆盖摘要、续写、问答和翻译，多模型在不同任务、指标、扰动上的结果不一致。方向一致的受控扰动提供 evaluator 的回归用例；人工/模型造扰动本身有偏差，也不能证明最会辨认合成缺陷的模型在自然数据上评分最可信。

### [PoEM](https://arxiv.org/html/2408.13738v1)

§3 的等价性要求独立预测分布、无限样本和相应参考条件；有限样本时对参考加权、筛除相关模型并迭代校准。§4 对三类任务、16 模型与真标签分数作相关对照，从图 2 可见参考对间确有相关。可采用的是“评测应检验参考误差相关”，不是把高相关当绝对准确标签或在完全没人能判定时证明真值。

### [DOCE](https://arxiv.org/html/2408.13745v1)

§2–4、图 3–5、表 1–2 以 CodeLlama/DeepSeekCoder 的 HumanEval/MBPP 及加测版本区分生成预算、单元测试筛选、reranking 和 self-debug；图 5 还变动可用测试数量。收益需有足够、可靠且与最终评测区分的测试，不能把选中样本碰巧通过测试当真实需求正确性。执行和多候选成本应分别记账，不把受控基准放大为任意程序或外部系统的能力。

### [Evaluating Attribute Comprehension](https://arxiv.org/html/2408.13898v1)

§3 表 2 用 VAW 标注量属性识别，表 3 增补上位/下位属性去看一致性；在 BLIP 等模型上对比 VQA、图文匹配 ITM 与余弦相似 ITC，§4 另扰动微调描述和 prompt。识别结果尚好不代表能遵守属性层级，匹配接口与训练描述可影响测得结果；类别、提示与预训练不同，不能将 ITM 对此任务的优势当所有多模态结构的设计定律。

### [ConVis](https://arxiv.org/html/2408.13906v1)

§3 以第一遍误述的 caption 生成一个参考图，令原图分支与参考图分支在 logits 上对比，目标是削弱只在参考分支被增强的词；不是重新训练 VLM。§4 表 1 的 CHAIR 对每组 500 张 COCO 图采样三组，表 2–5 另测 POPE、HallusionBench、MME 等，与 prior decoding 对照。参考图未必只体现误述，能删除或新增真实内容，且多一次图像生成与双分支前向；没有端到端时延/成本或独立事实验证证明，不进 Books。

### [MobileQuant](https://arxiv.org/html/2408.13933v1)

§3–4 的 HTP 约束先排除不适用的细粒度和运行时范围选择，再以 equivalent transform 和逐张量 range 做端到端联合优化。§5 表 2–4 是校准/模拟证据；表 5–6 才是在 Galaxy S24/Snapdragon 8 Gen 3 HTP 上对 TinyLLaMA-1.1B-Chat-v1.0 的 W8A8 与 W8A16 对照。256-token prompt 前向的收益较明显，1024/2048 上限自回归单步收益较小；无该校准的 full W8A8 虽更快，表 5 的质量显著下降。30 分钟持续测量不是多用户服务或离线批压测；不能把 W4 模拟、其他端侧后端、模型端到端 SLO 混为一谈。

### [FocusICL](https://arxiv.org/html/2408.13987v1)

§4 用 token triviality 过滤演示、以分组层级 attention 聚合当前 query 的读取，perplexity 搜索阈值和组尺寸；§5 表 1–3 对 LongChat、Vicuna、Llama 3 的固定输入格式作对照，图 5–7 分别观察演示数量、注意力和隐藏态。有限任务说明更多演示不是单调增益；没有隔离全部原因，改 attention 和搜索也不等价普通 prompt 压缩。近百例及标准 decoder 的结果不推出任意长上下文或滑窗机制。

### [Video-CCAM](https://arxiv.org/html/2408.14023v1)

§3 图 1–2 用 learnable queries 在 projector 做视觉 token 压缩，以逐步开放帧的 causal cross-attention mask 保序；这不同于在 LLM 端单独扩大文本上下文。§4 的消融分别变 projector/mask，表 2–4 给短长视频评价，训练主要图像与 16 帧视频，部分评测达 96 帧但横向比较的采样帧数不一。未测无界视频或同预算下所有基线的端到端时延，因此只保留时序接口约束。

### [Exploring GPU-to-GPU Communication](https://arxiv.org/html/2408.14090v1)

§III–VI 表 I、图 5、图 8 分别对 Alps GH200、Leonardo A100、LUMI MI250X 的主机/设备缓冲、小包/大包、节点内/外及 *CCL/MPI 做不同路径的测量。在 Leonardo，跨交换机噪声与服务等级影响 collective；未在三机上用同等条件做全部拥塞对照。后端的 all-to-all 实现也并不完全等价，不能把量出的 goodput 差直接归给不同 GPU。只把它当拓扑定位的方法证据，不作为端到端训练速度。

### [Dual-Encoder Feature-Pair Attribution](https://arxiv.org/html/2408.14153v1)

§3 对可微 dual encoder 的相似度拆分跨模态特征对归因，§4 表 1、图 5 按 COCO/Flickr30k 与不同 OpenAI/OpenCLIP 模型检查局部属性与区域对齐分布，并对比领域适配。类间差异和训练分布影响读数；归因有 baseline/路径选择，局部对应可解释相似度但不证明下游生成必然 grounded，也不是可迁移的统一阈值。

### [Fire-Flyer AI-HPC](https://arxiv.org/html/2408.14158v1)

§III–IV 的 8×PCIe A100 节点（一个 200 Gb/s InfiniBand NIC，EPYC Rome/Milan）上，D2H 先让 CPU 的 SIMD 归约分块，再节点间归约，最后 H2D。图 7 为同平台、186 MiB、16～1,440 GPU 的 HFReduce/NCCL 比较；§IV-D 明确共享根端口、NUMA/主存流量及弱 P2P 条件，成对 NVLink 先本地处理以降低 DDR 压力。§V 图 8–9 提供不同训练工作负载及并行配置的观察，§VI 的共享存储/网络措施并未隔离成 HFReduce 单独收益。**不采用**厂商总成本/能耗作普适比、无开销异步或异厂家结果。在 Ch36 已有纯传输 offload 后实写 CPU 算术分工与 completion/瓶颈迁移，原 GPU 路径仍作对照。

### [SwiftBrush v2](https://arxiv.org/html/2408.14176v1)

§4–5 表 1、5–6 对比 SD Turbo、原 SwiftBrush、初始化/扩数据、普通与截断 CLIP loss，以及高效 LoRA/TinyVAE 分支；§4.5 再合并行为不同的权重。COCO 30k、重采样至 256 的 FID 是该协议下的一维，CLIP/precision/recall 不能代替它，反之亦然；训练数据预算也与初始化共同变化。附录表 8 单 A100/FP16 的复测不证明少步直接换算服务时延。作为一步蒸馏有限证据，不声称全面优于 teacher。

### [Drive-OccWorld](https://arxiv.org/html/2408.14197v1)

§3 将历史 BEV memory、动作条件、未来 occupancy/flow 和候选轨迹 cost 分开；§4 表 6–8 才能分辨历史编码/动作条件/不同代价项的影响，表 5 注意 NoAvg 与 TemAvg、是否输入 ego status 的对照不可直接合并。nuScenes 开环评价不足以证明实际闭环表现、真车安全或世界状态精确；仅支持“以未来占据作为规划接口”的局部设计。

### [1-Bit FQT](https://arxiv.org/html/2408.14267v1)

§4 比较 Adam/SGD 对量化梯度方差的理论敏感性，§5 用裁剪较弱组、给保留组更多位的 AGP 与按样本/通道组合的 SCQ 改变反向传递；“1-bit”含平均位宽，不能读成所有运算都相同 1 bit。图 5–6、表 1 说明部分迁移的方差/精度改善；表 3 的 BERT/GLUE 较 32-bit 梯度 QAT 明显退化，作者也明确未解决从头训练。表 2 的 CPU/树莓派视觉训练时间不能算大型 LLM GPU 训练收益；保留负边界，不把局部配方写入 Books。

### [One-layer Transformers and the Induction Heads Task](https://arxiv.org/html/2408.14332v1)

§2、§3 定理 1 与附录 A 在三个输入符号的单跳精确任务上，以一轮 INDEX 归约读出 `h·m·p = Ω(n)`：固定末位 query 后，Alice 若仅送出每头可按规定舍入的汇总，Bob 仍须找任意位置的信息，协议不可能比所需位数少；`p` 的可舍入条件不是所有内部乘法的硬件 dtype。论文引述既有两层构造 `h,m = O(1)`、`p = O(log n)`。它补的是可见边不自动组合“最近匹配→后继”，不是训练或普遍语言能力下界；Ch14 在 parity 边界之后加入一段独立机制，不替代原路由论证。

### [ConceptMix](https://arxiv.org/html/2408.14339v1)

§3 随机选择对象和 k 个概念并让 GPT-4o 生成提示和核查项，§4 图 3、表 3 对自动判题作人工核对，再用不同 k 分库衡量合取失败。复杂度高时 aggregate 分数跌落说明简单固定模板掩盖边界；判题目标和 prompt 仍由生成器约束，人工一致性有限，不能由 prompt 分布与模型失败的相关性证明训练语料因果。

### [LogProber](https://arxiv.org/html/2408.14352v1)

图 1 用原句和语义不变的变体比对 token logprob 曲线；表 1–2、图 2–4 将旧/新短 CRT 问卷、受控不同微调暴露和预测质量并置。作者发现仅在特定暴露路径 logprob 能显出可辨模式，模型可学会答题却对问题本身不留强痕。受控扰动不是未知训练日志的恢复；无痕不能认证未污染，也不保证黑箱接口提供足够 logprob。

### [Language-specific Calibration for Pruning](https://arxiv.org/html/2408.14398v1)

§3–5 表 1–3 用 50% 无结构稀疏、Wanda/SparseGPT、Llama 3 8B/Aya 23 8B、三次校准分别看困惑度、多语任务与 MKQA。目标语言做校准常帮语言流畅性，不可靠地带来同方向推理/知识成效；不存在统一最佳语言。保留分项验收的反例；没有硬件 kernel、吞吐或固定质量 SLO 对照，不外推执行加速。

### [K-Sort Arena](https://arxiv.org/html/2408.14468v1)

§3 将 K 元排序、模型能力分布和主动配对分别建模。§4 表 1、图 3 的收敛票数来自已知等级与受控偏好噪声的模拟，真实视频排行又混有可用样本/API 的供给差异。K 元每票所含信息更多，也要求比较更多输出，票数、人的耗时和偏差不能同列；不能把模拟收敛倍率或排名等同真实总体质量。

### [Grounded Multi-Hop VideoQA](https://arxiv.org/html/2408.14469v1)

§3–5 用 Ego4D 注释构建跨多个区间的证据与问题；答案正确率与时间区间 grounding 分开，表 3 比较训练目标和推理策略，正文指出单段 timestamp instruction 不足、多段 dense caption 会传递错误。GeLM 用 grounding token 和定位模块给出相关区间，适用于标注语料的多证据定位实验；标注与筛选方式不证明外部视频的真实因果或时间完整性。

### [Step-by-Step Unmasking](https://arxiv.org/html/2408.14470v1)

§3 图 2 区分预先静态选择、反复重选、只增不减直到预算上限；评分近似 Fisher 重要性，从而固定预算时改变每个标量经历的 update 次数。§4–5 表 1–2 的 DeBERTa/GLUE 和 LoRA 对照、附录的重复选择消融支持一个有限质量—参数比较；筛选/梯度/稀疏指针另有成本。没有把 encoder 上参数数目直接替换为解码模型训练显存与速度。

### [FoMo-in-Flux](https://arxiv.org/html/2408.14471v1)

§3–4 按小更新部署设任务/算力、零样本保留与新任务累积。§5–7 图 6、11、15–16 将优化/merge、流顺序和旧预训练池/已见增量 buffer/当前流分开。在 CLIP 视觉语言对比训练所给预算下，更多增量回放通常改善保留，纯全参再训取得较强积累却有遗忘。已见流的 replay 不能替换旧预训练数据的所有功能；数据权限、增量顺序和模型变化尚需测，比例不可套给 LLM、重大更新或产生安全结论。

### [Denoising World Model Learning](https://arxiv.org/html/2408.14472v1)

§IV 用带噪局部观测恢复训练中可见的状态、以 latent 条件化 policy；它不是一个需要推理时预先搜索动作序列的开放世界模型。§V 表 III 的现实测试对 PPO 对照及主动/被动脚踝，控制器表现和硬件同时影响可行地形。只采用“部分观测状态估计与动作执行需分别核验”；两类本体及给定地形的实物结果不外推环境保证。

### [CogVideoX-5B 工件及 2B 许可](https://github.com/zai-org/CogVideo)

公告仅标 08-27，独立以作者模型仓 [5B 发布快照 c08ffac](https://huggingface.co/zai-org/CogVideoX-5b/tree/c08ffaca2d5f52fa4a7c766c0a20ef556e3fc88f) 与 [2B 许可修订 2844d07](https://huggingface.co/zai-org/CogVideoX-2b/commit/2844d07b93dbb09686423ed045f6f8a6ad04d451) 锚定当日；5B 有模型配置与权重目录，自有 CogVideoX License，2B 改 Apache 2.0。标注 08-28 的量化例子和 08-29 更新的 GPU 内存不作本窗原始基准；未做部署，公告的设备声称也不构成可比速度测试。原模型论文 [2408.06072v1](https://arxiv.org/abs/2408.06072v1) 在窗前；同一家族两种工件变化记一次，强制深审实际交付/许可约束，不把具体版本事实写入 Books。

### [Anchored Preference Optimization v2](https://arxiv.org/html/2408.06266v2)

当日 Replacement；[首稿 v1](https://arxiv.org/html/2408.06266v1) 的训练方法和已有长度控制不重复计。精确 v2 §5.1–5.2、表 2 与附录 C 增设 2024-08-11 MixEval-Hard split，并补用 GPT-4 裁决的长度控制 AlpacaEval 2.0，表附响应长度。两个最好的 MixEval checkpoint 才进入后者，不是用同一规则搜索所有 checkpoint；后者里 on-policy Judge 与 CLAIR 的相对次序不同于主结果。附录 C 的重叠条件检验说明长度控制的统计模型不自动带来可靠的反事实比较；不将任一代理说成人类独立真值，也不把方法首发搬到本窗。

### [Minitron v2](https://arxiv.org/html/2408.11796v2)

当日 Replacement；[首稿 §6](https://arxiv.org/html/2408.11796v1) 已写吞吐概述；v2 §5.3 图 10 增加 TensorRT-LLM 单 H100 80 GB、FP8 和不同 ISL/OSL 的 Llama 3.1 8B、Minitron-4B 的实验条件及曲线。4B 用 batch 64，较大模型用 32。深剪分支吞吐高而 §6 的 GSM8K 相对宽剪退得多；正文和 §6 报宽剪倍率口径并不一致，故不采用倍率。可以比较特定 batch 与配置的质量/容量选择，未做等 batch、等质量或线上 SLO 对照，不引申为剪层本身的净收益。

### [Adaptive Sparse Training v2](https://arxiv.org/html/2407.20584v2)

当日 Replacement；[v1](https://arxiv.org/html/2407.20584v1) 已有 2:4 和训练主线，v2 表 4–5 新拆动态掩码、蒸馏及损失作用，表 6 固定 4096×4096 稀疏权重并变化乘法输入，另报指定 LLaMA2-7B 执行。训练质量按 WikiText2/任务值，在支持的 PyTorch 半结构稀疏路线上才谈速度，作者也未据 API 测得普遍的内存降低；矩阵速度不能替全模型或服务吞吐。只采用该修订能支持的控制边界，不泛化训练配方。

## 5. 缺口与下一步

- 本窗终态保留项不用于正面证据、Books 或无遗漏断言。
- 混元由用户暂停，仅待授权重开相应来源及不可分材料，不查替代入口。Anthropic、Google、Meta/FAIR 和 MiniMax 仅确认已列原件和邻近排除；Seed 英文论文目录缺 5 条且博客分页不完整。取得官方 08-27 技术目录快照、能解释差额的分页或具名原件时，只重开对应来源及日期，不将缺口计为零命中。具体范围见[发现记录](../_sources/daily-20240828/DISCOVERY.md)。
- 窗外：MLPerf Inference v4.1 为 08-28，Qwen2-VL、TensorRT-LLM 0.12.0 官方公告为 08-29，MiniMax Video-01 为 08-31，均不作为本窗候选。

## 6. 复核

复核者：`root`（独立复核角色，未撰写该日报）
结论：通过

复核 14 个每日来源、两项具名窗外触发与 35 项证据和去重；抽核记录中的微调综述、三值部署、编排应用和有安全或修订信号的排除边界。交叉核对 Minitron v1 的正文结论与 v2 新增的图 10（不同规模批量不等）、APO 已有训练方法与新增评价比较、AST 消融和矩阵性能表；不采无条件加速。CogVideo 的旧论文与新增工件/许可分别定日；Seed 实际 47 条而非声明数 52，原榜宽列表不算候选。两处书稿均独立写后核对过原文、实际新增段及两侧上下文；Ch14 未把定理舍入条件扩大为实现 dtype，Ch36 未把 CPU 转移理解为免费 overlap。V3 格式和一致性校验通过。
