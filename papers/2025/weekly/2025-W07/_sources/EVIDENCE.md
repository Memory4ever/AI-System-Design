# W07 作者证据备忘

仅记录本周新增事件的必要原件、可采边界和 Books 对读。不是独立校准或 §6 签字。日期、来源和复用分别见 [周源](./WEEKLY_SOURCES.md)、[旧稿差额](./LEGACY_DATES.md)、[日报](./DAILY_REUSE.md)。未运行历史工件、复现实验或改变日级记录。

## 周源新增

### FlashInfer v0.2.1 发布族

[02-13 Release](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.1) `dbb1e4e` 与 [02-14 post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.1.post1) `6805c64` 同族。[#787](https://github.com/flashinfer-ai/flashinfer/pull/787.patch) 在 MLA decode 实际使用以 2 为底的指数路径时转换 softmax scale，并清理另一处的预缩放；不是任意 backend 都再乘一次。[#793](https://github.com/flashinfer-ai/flashinfer/pull/793.patch) 把 Q/K 位置分量旋转留给上游，decode 直接消费已经旋转的表示，测试也先准备匹配输入。[#795](https://github.com/flashinfer-ai/flashinfer/pull/795.patch) 给 BlockSparseAttentionWrapper 的计划调用补上分开的 VO 维度参数，实际把同一维度值传入两个槽，并修正非连续 batch prefill 测试关键字为 `head_dim_qk`；不是宣称任意异维组合已测。[#803](https://github.com/flashinfer-ai/flashinfer/pull/803.patch) 修正 scheduler 中 `gdy` 内层声明遮蔽外层并添加 Graph capture/replay 路径测试。这些是同一“后端替换”下相互独立的数值、输入身份、计划签名和重放元数据约束。post1 的 [SM90 GEMM 签名](https://github.com/flashinfer-ai/flashinfer/pull/827.patch)等是独立局部变更，不重报 MLA 修复或另立长期机制。同版发布还含 [#774 采样循环终止](https://github.com/flashinfer-ai/flashinfer/pull/774) 的窗口前合并（02-01）与公开版分发两层；只保留近似算术可破坏循环不变量及需回归测试，不声称普遍采样/端到端正确。

具体已有覆盖：`INFER-TENSORRT-LLM` [Ch49「验证执行计划」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)已有数值参考、真实调用接口与状态/回放三路；`INFER-PAGED-ATTENTION` [Ch47「分页状态如何交给其它算子」](../../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子)已有布局与消费契约，具体修复不替换通用规则。只核标签、补丁和所含测试；未执行测试，无速度或可移植结论。

### SGLang v0.4.2.post4

[PyPI wheel](https://pypi.org/pypi/sglang/0.4.2.post4/json) 北京 02-10；[post3→post4](https://github.com/sgl-project/sglang/compare/v0.4.2.post3...v0.4.2.post4.patch) 含 [#3407](https://github.com/sgl-project/sglang/pull/3407.patch) 与 [#3411](https://github.com/sgl-project/sglang/pull/3411.patch)。前者按整批采样是否 greedy，选择构树/取回索引的相应表示供验证，不能把 greedy 的树数据自动复用于非 greedy。后者选择无 Graph 路径本地准备的 KV index buffer，保留 Graph 路径已分配的地址；两条分支先分别保正确性，不能用捕获态通过替无捕获态签字。发布版的实例用原有生成对照，不能说明任意温度、所有掩码、混合批、设备或性能；这里只静态读代码/测试，没有执行。北京 02-14 的 [v0.4.3](../../../02/15/README.md#sglang-v043) 已有独立日报审阅，其新 backend 范围不是 v0.4.2.post4 的证据。

具体已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md)已有 proposal 与验证按真实分布/状态分责的论证，Ch49 的 Graph/普通验证不代签；不写特定发布的 bug 清单。

### verl v0.2

[02-15 GitHub Release](https://github.com/verl-project/verl/releases/tag/v0.2)是标签 `828df7e` 对应发布正文，北京 23:18:59；PyPI 工件上传为北京次日 00:13（UTC 仍为 02-15）。见 [发布记录](./WEEKLY_SOURCES.md#工程周源)。

[动态批量 #118](https://github.com/verl-project/verl/pull/118)、[微批次 per GPU #136](https://github.com/verl-project/verl/pull/136.patch) 与 [EOS 修订 #213](https://github.com/verl-project/verl/pull/213.patch)不是同一优化：按 GPU 的最大 token 预算/sequence packing 改变执行分组；按 prompt/response、真实终止后 mask 决定哪些 token 进入训练，分组手段不能独自决定目标人口。#213 通过匹配一个或一组终止 ID 从产生响应建立有效位置，并让 worker 的生成配置向消费端传递终止语义；不能把终止后 padding 算进有效轨迹。特别区分早期 [#102](https://github.com/verl-project/verl/pull/102) 的 SFT **显示损失**归约纠错，不因此宣称 v0.2 改了全部梯度语义。release 示例同时换 vLLM 后端和 Graph 条件，训练/rollout 端到端净收益、任意模型兼容、统一最优分组不由此成立。

已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md)实际用 2/6 有效 token 和 1/3 分片均值反例解释局部分组与目标分母的区别；`TRAIN-PPO` [Ch32](../../../../../books/part-04-training-system/32-ppo.md)把生成策略轨迹的 EOS/截断与概率人口分开，已有受测分支所需论点。不重复写入版本专用参数配方。

### Ray Data 2.42.1

[02-12 Release](https://github.com/ray-project/ray/releases/tag/ray-2.42.1) `c2e38f7`；原 [#50210 六组补丁](https://github.com/ray-project/ray/pull/50210.patch) 只移除对「空队列都在末尾」的错误断言、保留仍有输出的队列并继续消费；中间补丁试加 worker wrapper，最后一组撤掉，不把中间状态写成发布形态。测试针对不同迭代器长度、不同 buffer，验证合法非尾部耗尽不抛断言，不证明全局顺序承诺、分布式调度、死锁自由或 GPU 效率。重要局部纠错已静态核清，`仅报告`：没有改变跨系统的调度协议或长期消费模型。

### MCP Python SDK v1.3.0rc1

[GitHub RC 入口](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.3.0rc1)不作为独立首批已查原件。用于定日的是 [PyPI 发行元数据](https://pypi.org/pypi/mcp/1.3.0rc1/json)：wheel `2025-02-13T16:44:36.498648Z`、sdist `2025-02-13T16:44:37.938190Z`，均为北京时间 02-14，稳定版为下一周。作者实际获取两个 wheel 并复算 SHA256，没有安装或运行：

- [`mcp-1.2.1-py3-none-any.whl`（固定文件由 PyPI JSON 返回）](https://pypi.org/pypi/mcp/1.2.1/json)：`579bf9c9157850ebb1344f3ca6f7a3021b0123c44c9f089ef577a7062522f0fd`。
- [`mcp-1.3.0rc1-py3-none-any.whl`](https://files.pythonhosted.org/packages/c8/55/98f28823dc4d8ba4b871d56af14b8d3d88e478a53054e1bfd0eaa0afe6be/mcp-1.3.0rc1-py3-none-any.whl)：`ff132ee0814463afe63d5eeeb8c0d2b6c8798d32d844c015fbd7d2068fae7790`。

逐文件比较 `mcp/server/session.py` 的 `InitializeResult(... instructions=self._init_options.instructions)`，以及 `mcp/server/lowlevel/server.py` 的异步 lifespan、`enter_async_context`、请求 task group 与 context 传递。另以[版本差分](https://github.com/modelcontextprotocol/python-sdk/compare/v1.2.1...v1.3.0rc1.patch)的 patches 07–08、48–51、55–58、65 和[固定标签 session](https://raw.githubusercontent.com/modelcontextprotocol/python-sdk/v1.3.0rc1/src/mcp/server/session.py)交叉核对。原 [2024-11-05 schema](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/schema/2024-11-05/schema.ts)已有可选 `InitializeResult.instructions`。早期 [#167](https://github.com/modelcontextprotocol/python-sdk/pull/167) 02-04 已合并，不能把预发布叫机制首次实现；取消等待/请求不等撤回外部副作用。`AGENT-MCP` [Ch83 lifecycle](../../../../../books/part-07-agent/83-mcp.md#lifecycle-与-version-contract) 与 [authorization](../../../../../books/part-07-agent/83-mcp.md#mcp-不等于-tool-authorization) 分开会话声明、host 信任与实际授权，已有覆盖，不授稳定 release、协议变化或安全性。

### Ai2 OLMoE iOS

[作者 02-11 公告](https://allenai.org/blog/olmoe-app)列明 App Store、[Swift 应用源码](https://github.com/allenai/OLMoE.swift)、[Base GGUF](https://huggingface.co/allenai/OLMoE-1B-7B-0125-GGUF)、[Instruct GGUF](https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct-GGUF) 与 Q4_K_M 路径；初代设备限 iPhone 15 Pro/更新支持机型或 M 系列 iPad。与较早 OLMoE 权重相比，新增是具名模型/表示/应用消费及设备边界，不是推出新量化方法。作者 IFEval 66.4→63.6 只是一项质量切片；iPhone 16 Pro 演示速度缺可比输入/输出、runtime build、热和长期持续运行条件，不采用作跨平台指标。目前 GitHub 未取得可证固定最早 App Store 构建的依赖锁，也没复现端侧执行。已有 `INFER-TENSORRT-LLM` [Ch49「当执行介质改变」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#当执行介质改变时重新核对它消费的表示)具体分开可打包的低比特表示、后端消费和质量回归；此公告不需新机制段。

### METR 的两份独立评价

- [Measuring Automated Kernel Engineering](https://metr.org/blog/2025-02-14-measuring-automated-kernel-engineering/) 的 “Improving the KernelBench benchmark / Task Filtering / Model solution filtering / Remaining limitations” 给出可拆开的三份验收：任务输出是否随输入变化；比较 reference 时辅助执行状态是否隔离；计时是否覆盖全部参与计算的 stream。Levels 1–3 已有任务中过滤 45/250，作者另排 17 份无法正确计时的多 stream 解。分母变化意味着筛后结果不能回填全套，固定形状、单卡、naive PyTorch、有限容差不签训练反传、优化 backend、已同步的正常多 stream 或整服务。只采用这部分评测有效性反证；不采用与暂停来源相关的新增任务或含该子集的聚合指标，不复述操作性规避/实现。
- [DeepSeek-V3 评估](https://metr.org/evaluations/deepseek-v3-report/) 只看可隔离的 “GPQA Performance Verification / Figure 3”：原 GPQA Diamond、o1 改写和作者保留的 18 题，在同一 Inspect 设置下对比 DeepSeek-V3、GPT-4o 与 Claude 3.5 Sonnet，四次采样、T=0.5。改写和留出未见显著的独特崩落证据，只能收窄“记住公开问法解释此结果”的担忧；非训练语料审计，持出规模小，题难与语义改写可能不等，四次采样不是四份独立题库。未采用报告中其它操作性评价或安全保证。已有 `PLATFORM-EVALUATION-SYSTEM` [Ch66 保义变体与调用噪声](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分保义变体与普通调用噪声)明确要求原题重复与合义变体不同；[负控制](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#负控制要指出切断了哪条信息通道)限定干预只诊断相应通道，这份小样本不另写 Books。

## 旧稿恢复的证据切片

- [Efficient-vDiT v1](https://arxiv.org/html/2502.06155v1) §3／App.D Table 7：沿视频时空 tile 约束可读位置，降低 attention 扫描工作量；另以 MLCD 降步骤，两轴在 Base / MLCD 各自的多 mask 行有可见对照。高稀疏设置速度更快但 CD-FVD 恶化，说明不能用单一 VBench 汇总掩盖反侧。限 Open-Sora-Plan 的受测模型与图像/时长配置，不采用跨卡倍率作线上 SLO。现有 `INFER-TENSORRT-LLM` [Ch49「逻辑 Mask」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#逻辑-mask-固定后才规划物理执行与构建环境)与 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已有逻辑 sparsity、硬件实现、步数／teacher 费用分责；不因单版本误写普遍代换。
- [视觉 SAE v1](https://arxiv.org/html/2502.06755v1) §3.3、§5：保留原 activation 到 SAE 重建的误差，将单个系数干预的增量叠加回原状态，再交给相同 frozen 模型的任务 head。可比时把重建失真与干预读数分开，但探针方向不等唯一概念或独立生成因果；CLIP 与 DINOv2 的训练目标比较还混模型/数据，原案例多为定性。已有 `MULTIMODAL-REPRESENTATION` [Ch23「反事实诊断与局部表示干预」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#反事实诊断与局部表示干预)有 probe/局部干预/选择错误分责；保一份有限例证，不升级为通用概念控制。
- [InSTA v1](https://arxiv.org/html/2502.06776v1) §§4–6、Figure 10/11、Appendix E：把任务可做、轨迹完成、自动评审和训练后迁移分开。100 个安全站点的可行性比较只用一名人类任务作者；部分原基准在全量人类标注时无显著增量，500 条 held-out 轨迹仍由该 pipeline 构成，不是独立全网分布。只采普通导航数据的覆盖与弱判定取舍，不采风险操作或自动运行。已有 `TRAIN-DATA` [Ch27 的生成数据合同](../../../../../books/part-04-training-system/27-data.md)分开可行前缀、接纳和独立迁移，§6 的小样本保周报。
- [Sky-T1 技报 v1](https://arxiv.org/html/2502.07374v1) §§4.1–4.2 / Table 2：同 Qwen2.5-32B-Instruct，局部错误、移除语言标记与重排/插入/删除分别做。替换步骤大致保长度，重排保领域却仍反退；反例是全数字替换也崩溃，故不能采“内容不重要”。删除还改长度，插入改语义一致性，不签单一结构因果。已有 `TRAIN-SFT` [Ch29](../../../../../books/part-04-training-system/29-sft.md)讨论在同内容／权重条件下明确监督依赖与长度/内容/结构区分，原受测数学结果作有限对照。若仅将模型卡配方重述，不算新增；此处保扰动设计。
- [Goedel-Prover v1](https://arxiv.org/html/2502.07640v1) §3.1 和 Tables 1、2、7，只取[窗前卡/项目文件](./LEGACY_DATES.md#具名可判的日期和筛选)未给出的对照：同题不同形式写法可以使证明成功互有胜负；CC 编译门不是完整证明，FC 是语言模型对题意保留的有限判定，不是真值；Lean 核验的是送入的命题。Table 7 双来源均值 44.7，单路 43.3/43.8，ProofNet 混合 15.2 与 B 同，不授全项优势；未见控制两路总数据规模等价的证据。所有形式化、评审、证明采样及迭代 SFT 都有成本。`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已写“原题意到模板的翻译仍可错，kernel 接受只保护所提交形式命题”，无 Books 差额。
- [DarwinLM v1](https://arxiv.org/html/2502.07780v1) §§3.4–3.5／Figure 2／Table 4：先从同等目标压缩率的非均匀结构筛选，少量恢复训练后用相对 dense reference 的 KL 分阶段保留候选。TAS 与无 TAS 都搜索 200 代；无进一步训练时差距很小，1B token 恢复后才扩大，局部支持恢复后排序，不证明统一剪枝率、总搜索成本净省或最优恢复量。保搜索/候选预训练及最终恢复全部费用，作者 1B 对照不能消掉预筛预算混杂；不由稀疏率代签 kernel speed。`INFER-TENSORRT-LLM` [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已明确“若用短恢复后的质量 proxy 评分，该更新可以只服务于候选比较”，单列搜索与最终恢复预算，并按真实 prefill/decode 与质量验收；已有覆盖，不增写特定 KL 配方。
- [ImageRAG v1](https://arxiv.org/html/2502.09411v1) §§3/5.3–5.4／Tables 3–4：用现有支持图像条件的生成器消费检索结果，不需要针对检索另训该生成器，但文本提案、图库编码、检索/重排和图像条件仍有成本。强 SDXL baseline 需要比 OmniGen 更大的图库；重排在某些指标上无足够净价值。复用 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已有参考图是否值得搜索、由接收生成器校验、选择和条件注入分责，不将图搜相关性当实体或文本保真。
- [EQ-VAE v1](https://arxiv.org/html/2502.09509v1) §§3.2–3.3／Figs.2–3／Tables 1–2：原 codec 的普通重建正确不能推出“先变换输入再编码”与“先编码再变换 latent”可交换。直接只压潜变量差可坍缩，原文采用变换 latent 后解码并对照变换过的图像的隐式约束。生成训练的 gFID 与原图 reconstruction 不同，配对 DiT/SiT/REPA 支持选定数据和变换上的适配效益；预训 codec 再微调有成本，匹配迭代并非匹配总体 FLOPs 或推理时间，不授精确等变。
- [CAPI v1](https://arxiv.org/html/2502.08769v1) §3.1、§4.1–4.2/Table 1(c)：teacher 完整 patch 与 student masked query 分布不同，不直接拿 student head 的 EMA 去读 teacher patch；改用对 teacher patch 单独学的 online clustering soft target。在作者纯 MIM 的分离 predictor 设定下，同 MLP head 的 iBOT loss 与 CAPI loss 有大差异，但不证明所有 iBOT 都不稳定。消融是 IN22k/100k iterations，默认两 seed 均值，不代表全项不确定性；分类为 attentive pooling 再线性、密集为冻结特征探针，不抄摘要把两者统一称作 linear probe。已有 Ch23 有聚类只产生训练目标而非部署 codec，输入分布不同时为何分开拟合目标头是窄差额，见下。

## Books 协调稿（未写入）

以下保留原逐字 PRE 建议，当时未写入。实际三处由主协调另写，已通过[独立写后复核](#独立复核回执)；以下原案不代替实际章文。

### METR：正确性对象之外，还需完整计时对象

`PLATFORM-EVALUATION-SYSTEM` [Ch66「Kernel Benchmark 必须先闭合 Correctness Identity」](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#kernel-benchmark-必须先闭合-correctness-identity)，建议在“这里至少有四段不能互相替代的 verdict”段后增加。已有门槛和物理时间下界；差额是明确谁提供参考状态、什么输入对验收有判别力、何时计时有资格参与比较。

> 参考正确性与时间可比性要分别验收：参考输出应独立取得，并确认测试输入能区分预期计算与不依赖输入的输出。计时对象是本次输出所依赖的全部工作，而不是提交调用所挂的单个 CUDA stream；无法确认其完成落在计时范围的返回，应标成不可比，不等于多流实现本身不正确。报告同时给出任务原分母、过滤后的任务数和获得有效计时的覆盖，不把删去的项折算成通过或加速。[METR 的有限 KernelBench 复查](https://metr.org/blog/2025-02-14-measuring-automated-kernel-engineering/)只支持这种验收分责；固定形状、单卡和 naive PyTorch 参考不外推到训练、优化后端或线上请求。

### EQ-VAE：用原任务输出约束潜变量变换

`MULTIMODAL-REPRESENTATION` [Ch23「让坐标适合任务，而不只适合重建」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#让坐标适合任务而不只适合重建)，建议放在 Re-Bottleneck 两段之后。已有重构和生成难度不等；差额是直接拉近期望潜变量可能退化成常量，借解码后像素目标保留内容约束。

> 如果下游希望旋转或缩放能作用在 latent 上，普通重建合格还不够：先改变图像再编码，不必等于先编码再在 latent 网格施加相应变换。直接拉近这两条编码路径，连几乎不随图像变化的表示也可能得到小误差。[EQ-VAE 的受限分支](https://arxiv.org/html/2502.09509v1#S3)改用变换后的 latent 经 decoder 重建变换后的图像，让目标仍要求恢复内容。应绑定变换、网格/插值、codec 和后续生成模型，分别验原重建、变换重建和生成效果。所测训练对照不保证精确等变、任意变换兼容或全链算力下降；重建或生成任务失配时保留原 codec 或较弱的变换约束。

### CAPI：同一簇坐标不要求同一个头产生两边的读数

`MULTIMODAL-REPRESENTATION` [Ch23「离散表示」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#离散表示)，建议放在 PointGAC 段之后。已有两侧用同一聚类表、表不交给部署；差额是 teacher 和 student 的头读到不同人口时，不假定 student 预测头的平均权重适合作 teacher 目标。

> 聚类目标只供训练时，两侧可以共用簇的含义，但不必用同一个预测头产生读数。teacher 读取完整 patch 特征，student 预测头读取遮盖位置的查询；后者头权重的滑动平均仍来自另一种输入，不自动适合给前者分簇。[CAPI 的受限纯遮盖图像建模对照](https://arxiv.org/html/2502.08769v1#S3)在 teacher 特征上单独学习聚类头，生成软目标，再由 student 的预测头学习同一组簇标签。验收应分别看目标分布是否有区分度、冻结特征能否支持实际下游读出，并将 teacher 前向、聚类与训练成本计入比较。局部目标与头结构消融只支持所测设定，不说明所有 EMA teacher 或 iBOT 都不稳；目标不稳定、成本或下游质量不合时仍可保留已验目标头或连续 teacher 特征。

## 独立复核回执

- **三处章文实读：** EQ-VAE 位于 Ch23 的 Re-Bottleneck 后、交错检索前，实际保留解码侧目标、三个验收对象及原 codec 退路，与 v1 式 (5)、(7) 一致；未把基线等迭代换成等总 FLOPs。CAPI 位于 Ch23 PointGAC 后、“量化之前的条件计算”前，保留共享簇与独立目标头的区别；v1 Table 1(c) 的同 MLP 受测切片为 iBOT 1.7 / 11.1、CAPI 26.4 / 80.8（ADE / IN1k），不泛化所有 iBOT／EMA。METR 位于 Ch66 的四段 verdict 和 FLOPs 计量之间；45/250 是任务筛除，17 是计时不可比的候选解，不可相减或折进同一通过率。参考隔离和完整计时是测量要求，不采用风险方法和暂停关联切片。
- **Social Deduction 日期例外：** 实取[固定仓 PDF](https://raw.githubusercontent.com/SocialDeductionLLM/SocialDeductionLLM.github.io/377a7109bcd4506467290f1164e1d63f246e218c/imgs/SocialDeductionPaper.pdf)与[精确 arXiv v1 PDF](https://arxiv.org/pdf/2502.06060v1)，SHA-256 分别为 `d2e47169b076fcdf416e4b4a574ec95cc931d204614300a1df474be1ff724e79`、`ec949cf154f31f5e1034252e3c52b533fbb2ae964269506137b9d42256f48cd3`。均 14 页，逐页抽取并规范化文本，后 13 页 token 顺序一致，首页仅有 13 个额外 token 的差额。此对照未见足以重列的正文差额，不比较图像像素，也不证明仓固定文件在该日已经通过 Pages 对公众可见；只保外部日期条件。
