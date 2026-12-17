# 2023-12-23｜非作者分批证据及 #637 准入

复核者：12-16～12-20 日期作者（非本日报告作者）。来源日 BJT 12-22。复用[此前首批准入](CALIBRATION.md)和已核榜边界，只对已落证据五项和后到 #637 做定点工作；未重做 AppAgent/VideoPoet 日期，不签 §6，不改作者正文或 Books。

- **DSPy Assertions v1：通过。** [§§3–5、T1](https://arxiv.org/html/2312.13382v1#S5.SS3)核 FewShot 的 Suggestions 65.0→82.7 只在该口径，检索 40.3→42.0、答案 49.3→50.0，两项增幅显然不同；软谓词未满足时的降级和硬断言失败分开。编译生成的演示/运行重试都有成本，且谓词不能签核真实操作。Ch81 已把反馈修复与独立隐藏回归、结果验证分责，无书稿差额。
- **Task Performance and Model Calibration v1：通过，修定位。** [正文 T1/T2](https://arxiv.org/html/2312.13772v1#S5)的 SST-2 95.22→95.63 是 T1 任务分，ECE .915→.945 与 NLU++ .129→.002 是 T2 的另一量尺；不要笼统说 T1 同时给 ECE。模板、示例与调用数不同，限制分类、小样本、三随机种子，不以曲线分向证明置信机制普适。Ch66 已按概率校准与放行策略分责，不需同机制再写。
- **T-Eval v1：通过。** [§§2–3、T1](https://arxiv.org/html/2312.14033v1#S3)的 LLaMA2-7B 68.7/0.2 是 Instruct 两种格式；同表 Qwen-7B 28.7/94.2 方向反转，可说明这不是所有模型统一因果效应。构造例项不是独立任务，分阶段指标和报告分数不能替真实权限或执行终态。Ch66 已有阶段拆分与涵盖写回结果的验证要求，无需补写。
- **Diffusion Reward v1：通过。** [§4/图 4 及 App F](https://arxiv.org/html/2312.14134v1#A6)是条件预测代理，真实设备 20 条是一项抓碗任务，10 条示范和 10 条随机是该原始总数，作者用专家示范训练，既评专家也评随机，不能称两个队列都是保留测试或真机 RL 对照。模拟图有两个开门任务末阶段 reward 下降的负例，支持限「训练代理」而不是普遍进展。Ch26 现有环境成功/反馈与代理分账，认可仅报告。
- **V* / SEAL v1：通过，补一项成本与表号锚点。** [§5/T2–5](https://arxiv.org/html/2312.14135v1#S5)支持成功定位样本 4.65 对 Sequential-BFS 6.62 步；§5.1 另报单 A100 每目标搜索均约 6s，不是端到端请求或所有失败时钟。作者对 T2 的无搜索 LLaVA* 写了 VQA 部件同结构同数据，但有/无 VWM 也变化；T2 在相同 VWM 更换检测器的行更贴近可比较机制。T2 的 75.39/45.02 与 T5 报 75.3/45.0 区分原表，不把后二位差给统计显著。Ch23 配置、重渲染和区域证据/搜索费用已有，不改书。

**#637 补批准入（不是最终证据验收）**：重取 [官方合入事件](https://github.com/zai-org/ChatGLM3/pull/637#event-11323898818) 为 `2023-12-22T07:51:40Z`，与本窗一致；[精确补丁](https://github.com/zai-org/ChatGLM3/commit/9030d0c7fba11bf6fcc8a5bd08f53e117dbbaad9.patch)仅设置 `EventSourceResponse.DEFAULT_PING_INTERVAL=1000`。[v1.8.2 实现](https://github.com/sysid/sse-starlette/blob/v1.8.2/sse_starlette/sse.py#L156-L204)在实例未给 `ping` 时取类默认，原来 15，`_ping` 用秒数等待后发心跳；[合入版代码](https://github.com/zai-org/ChatGLM3/blob/f53ea7c791cea889cd54b29018ae9791328da4dc/openai_api_demo/openai_api.py)的三个工厂调用没有传参，适用的是该进程内此类无显式配置的调用，不是独立请求 deadline/反向代理 idle timeout。建议 `2+1+1=4` 局部配置/兼容事实，因已有原因误读按受影响实现深查；仍需作者复核实际固定依赖与历史工件，不能重现性外推或据提交注释确认 15 秒断流根因。若选择只报告，请说明已有传输生命周期划分与没有同配置修复证据。

## 追加独立校准与 #637 证据回执

只核第二批，不重复已过的五项。两次日榜各解析 554 个序号，新增各项在两个 New 段的序号与 ID 一致；早晚 HTML 的 SHA 不同（前缀 `8a943bc101c696`、`49b300f46bec3a`），不称载荷一致。六项 [DOI 登记原页](raw/datacite-window-p1.json)按下表顺序为 12-22 01:59:00、02:01:14、02:05:15、02:05:32、02:20:58、02:12:08Z，都在整个 UTC [12-21 16:00, 12-22 16:00)；登记只作实榜辅证。

| 位置 | 定点准入与审阅边界 |
| --- | --- |
| N8 [Progressive Diffusion v1](https://arxiv.org/html/2312.13307v1#S5) | 准入：按噪声日程给不同时间步组选择不同去噪网络，先共享训练，再裁剪及组内续训。§5/T1 的 CIFAR10 FID 4.08→3.76、8.14G→6.56G 是裁剪方案；§5.1/T2 的 3.52 是保持结构、分组复制的另一实验。参数和 FLOPs 都是对 100 个采样步取平均，不是权重常驻峰值或实测延迟；不要合并两组形成更大收益，不以 SNR 计算量代替因果验证。 |
| N34 [Time Vectors v1](https://arxiv.org/html/2312.13401v1#S4) | 准入：日期域分片微调得到权重差，插值与使用目标期无标签文本的外推是两种协议。§4.3 使用目标月/年两侧训练的模型，不是仅过去可用的线上更新；§4.4 最佳系数经扫参，部分模型/时段无收益，且单独缩放源域系数亦可能改善；§4.5/T3 多年训练赢过 soups。不能写成不接触目标期文本、自动过去外推或事实保证。 |
| N91 [How to Prune Your Language Model v1](https://arxiv.org/html/2312.13547v1#S4) | 准入：可构成简单基线反证，但改进配方包含蒸馏、剪枝时钟/学习率及保留不同模块，不以 T7 的整体差孤证一个参数。T8 的 oBERT 仍常更好；§3/Fig. 2 的实测只在 DeepSparse、四核 EPYC、batch 32、长度 384，且多剪 embedding/head 无明显额外性能收益。 |
| N96 [LASER v1](https://arxiv.org/html/2312.13558v1#A5) | 准入：逐模型/任务在 validation 选层、矩阵、秩，accuracy 与 loss 可能反向。证据只支持有限选点，既非通用压缩，也非复用同一层 across tasks；检查 App. A 与 App. E 的 Hotpot 数据处理提示不同表述（原官方 split 与过滤后重组内部 split），不得保证按原数据集划分、按事实实体隔离，或宣称未见预训练数据。 |
| N242 [Carve3D v1](https://arxiv.org/html/2312.13980v1#S5) | 准入：将重建后同视角回渲一致性放入反馈；T1 的 414 prompts、每题四个同噪声比较点，主要仍是同一个 MRC 奖励代理。小型人评是 20 个未见 prompt 对比 base，不是 20K/100K 全组独立几何真值；保留代理偏差、分布漂移与 KL 控制。 |
| N197 Fairy | 维持不重计。实取 [GH Archive 公开事件](https://data.gharchive.org/2023-12-19-1.json.gz)（原请求 403，加查询重试 HTTP 200），ID `34266119764`、`PushEvent`、`public=true`、`refs/heads/main`、`2023-12-19T01:58:50Z`；与 [同一 head 的确版原页](https://raw.githubusercontent.com/fairy-video2video/fairy-video2video.github.io/6c27ea67f280d0138669f8552d1d66d06f18ad6b/index.html)吻合，图 4 正文列 anchor attention 特征缓存、后续帧复用。只排除当窗作为新核心首发，若找到 v1 的实质新证据再按版本重开。 |

**#637 确版证据通过，仅报告**：实际复取上述三个调用、[根目录 requirements](https://raw.githubusercontent.com/zai-org/ChatGLM3/f53ea7c791cea889cd54b29018ae9791328da4dc/requirements.txt)的 `sse-starlette>=1.8.2` 和 v1.8.2 类默认及异步 sleep。没有严格依赖锁、代理 idle timeout 修复或中断根因证据。现有 [Ch62](../../../../../books/part-06-ai-infrastructure/62-gateway.md#llm-请求改变传统代理假设)已按入口连接、排队与流式输出区分时间边界，局部事实不需写书。不是本日 §6。

## 第二批落稿证据回执

- **Progressive Diffusion：通过。** [§5/T1–3](https://arxiv.org/html/2312.13307v1#S5)已将 3.76（裁剪）和 3.52（同结构复制）写成不同实验。T3 的各 FLOPs 日程只是近似同算力，不能归因给单变量；不以步均活动参数替多副本驻留。认可仅报告。
- **Time Vectors：通过。** [§4.4/式与 §4.5/T3](https://arxiv.org/html/2312.13401v1#S4)支持目标时段的无标签文本及公式的三系数扫描；正文孤立一处来源期表述已正确标注与公式不符。不以全期训练 29.17 对 34.70 说明等训练预算。只有作者正文的身份和时钟证明才改变首公开，匿名副本不给先时钟；Books 无实质新要求。
- **Pruning：通过。** [T7–8 与 Fig. 2](https://arxiv.org/html/2312.13547v1#S4)在 97% 目标稀疏、10 epoch 时为 59.6→81.3，同任务在 30 epoch 的 oBERT 86.0 对 85.4；四核 EPYC 测量来自稀疏引擎而非实际线上。保留仅报告，不把质量差按一个超参归因。
- **LASER：证据基本通过，建议一个定位修正。** [§5.1/Fig. 2](https://arxiv.org/html/2312.13558v1#S5.SS1)正文的 13.3→24.1% 是特定 GPT-J CounterFact 的 top-1；T1 同名行是 13.1→24.0，应分列而不混舍入。[App. C/Fig. 8](https://arxiv.org/html/2312.13558v1#A3.SS2)讲过度降秩退化时用 top-10，不是同一条 top-1 曲线。App. D 幅值剪枝反侧与 App. E 重新切分界限均已保，维持局部证据、只报告。
- **Carve3D：通过。** [§5/T1、§5.3 与 App. C](https://arxiv.org/html/2312.13980v1#A3)同噪声 414×4 与小样本人评按不同协议写；训练提示不是直接复用这 414 原句，但确由测试提示排序后抽取特征，再新生成并筛选，不能宣称严格分布隔离。48 张 A100 80GB 是训练设置，MRC 增益仍依赖重建器和所比较的 LPIPS；既非真三维全局保证，也不改变 Books 的代理/终点分责。

本回执不重查前五项、#637 或 Fairy。余下日级覆盖和未处理修订仍由作者收束；当前不签 §6。
