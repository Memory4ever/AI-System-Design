# 2023-12-21｜非作者首批证据复核

复核者：12-16～12-20 日期作者（非本日报告作者）。BJT 来源日 12-20；复用 [首批和补批校准](CALIBRATION.md) 的榜位与日期，此处只复核已经进入日报 §4 的四项。未回看尚无作者证据的后批，不签 §6，不改报告或共享 Books。

- **LatestEval：证据通过，限定 Ch66 的 PRE 候选。** [精确 v1 §数据构造、实验及人评表 3](https://arxiv.org/html/2312.12343v1#Sx6)复核了原始 arXiv/BBC/GitHub 的来源窗口，3,000 条实验抽样不同于表 2 的题库全集。表 3 是 200 文档/783 条，标五位标注员、每条至少三次，三类是生成答案不忠实（4.5%）、删后不可答（5.7%）、删后仍可照抄（2.1%），不是三项同一失败的重复度量。注意这是该发布的人评诊断，作者把建设后的质检过滤留未来，不能称实际 pipeline 已把三闸做实时过滤。与 [Ch66 污染传感器](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#contamination-detector-必须随-scale-与-distribution-重新校准)已有时标、暴露 Unknown、不可把高分当洁净分开，窄差额是题目定期刷新时的可回答性与不可直接抄写分开审核、另审参考忠实，不是引入另一个污染分数。仅可建议队列待共享协调，不授权写入。
- **LLM in a flash：证据通过，窄 Ch54 读粒度 PRE 候选。** [精确 v1 §§2–4、表 2](https://arxiv.org/html/2312.11514v1#S4)两行在 OPT 6.7B 16-bit/M1 Max 下报告 DRAM=6.5GB、flash→DRAM 均四舍五入口径 0.2GB；实际 I/O 164→87ms、1.25→2.25GB/s。只说表内报告粒度持平，不宣称逐字节相等；§4.1 的 M1 Max 32-bit/16-bit GPU 与此表另算。不同神经元共激活合包引入热门元素读放大，§3.2 没达到预期；单神经元上投影行/下投影列在同一读取单元，不等 PowerInfer 的冷 CPU 计算，也不同于 [Ch54 现有的物理分段、warmset 和整层回退](../../../../../books/part-05-inference-system/54-gpu-memory.md#模型大于内存时storage-成为显式权重层级)。建议仅把读取粒度与重复传输反例列为可写差额，保模型稀疏/过期缓存/低秩预测器及全部 I/O 管理费用，不从整模型读作基线的相对差直接批准生产时延、SLO 或现代量化优势。等待协调与实际 PRE，未核代码或运行。
- **vTrain：证据与 Ch36 已有覆盖通过。** [精确 v1 §IV、图 9](https://arxiv.org/html/2312.12391v1#S4)的 512 A100 有 116 点，`alpha` 从 .1 到 1.0 用同批验证点扫后选 1.0，14.88% MAPE 不是新硬件外部持出。单节点误差和多节点规模、§V 合成调度/成本均有限定；不能由回归拟合签现实队列或排障。Ch36 已保实际拓扑、步时与尾部/恢复/收敛分责，不需重复写。
- **APP：证据与 Ch36 已有覆盖通过。** [精确 v1 §V–VI、表 IV–V](https://arxiv.org/html/2312.11819v1#S6)分别实际核到不同框架放置条件、最大可用 batch 的选择权限，以及 13B 四节点 46.16 vs 46.81 samples/s 的反侧，作者文字“similar pattern”不可当全配置均赢。trlX 没有对等试验 Separation，8 卡与多节点样本口径不得拿来解释函数同策略；主稿适当收窄。Ch36 已有 rollout/update 资源边界随成本移动、保模型身份与全关键路径约束，无 Books 写入。

## 追加证据与 VideoPoet 准入

以下只核新增项，不复查首四项，不替代 §6。

- **SIFT v1：通过。** [§4/T1–2](https://arxiv.org/html/2312.11875v1#S4)的 `post-backward` 梯度取子集与稳定坐标实现不减少已经发生的稠密求导。T1 无 GC、5% 更新点中的优化器状态 50.21→2.51、激活 35.72 不变；T2 0.8M 是不计分类头的可训练参数，两路 88.6 为各任务不同分项组合的平均，LoRA 还是引文结果。只作适配器/状态成本反例，不能认证所有 GPU 训练预算。
- **ConsistentEE v1：通过，明确指标角色。** [§5/T3](https://arxiv.org/html/2312.11882v1#S5)的 86.9/-34% 与 85.8/-51% 为 dev 不同点，表注还区分个别基线实际耗时与 layer-wise 模型的少层口径；生成实验用跳出层的隐藏态近似深层历史，不是同一 KV 的补算。只报告；不拿分类数给生成服务 p95。
- **ADε v1：通过。** [原文 Experiments/Fig. 1](https://arxiv.org/html/2312.12275v1)确认两组反例都用已知最优行为留 0.5 扰动模拟次优。6.36→14.08、1.0→1.69 仅是两种网格设定，后一组不支持摘要似乎对两者的倍增口径。行为噪声日程给可模仿序列，不保证未见动力学，也没有真机或与真实 RL 训练同成本的结论。
- **MoCLE v1：通过。** [§4.4/T2–3](https://arxiv.org/html/2312.12379v1#S4.SS4)复核 VSR 为 62.6（rank 64）→58.9（仅簇）→64.7（通用专家并存）；原 InstructBLIP 的该格 60.8。动分派和活跃支路，不是只增宽的对照；通用专家承担跨训练数据职责，不等于第二大 gate。保既有多适配器设计，局部结果不需写书。
- **FP8-LM v2：版本差额通过。** [v1](https://arxiv.org/html/2310.18313v1#S3.SS2)/[v2](https://arxiv.org/html/2310.18313v2#S3.SS2) T5 的相同 microbatch 1 读数以及等批 TE 28.7 > 27.1 均吻合；T6/Fig. 8 的 BF16 master 新分支属于 GPT-125M，二阶矩全低精度导致发散的分支与曲线在 v1 已有。TP8/PP4/DP4 的表格工作点不与邻段 32 H100 的长上下文容量例混用。表值替换、不同通信量尺和小模型反侧不证明新训练机制或 175B 同精度收敛。维持仅报告。
- **H2O v3：部分通过，必须修版本归属。** [v3 C.1](https://arxiv.org/html/2306.14048v3#A3.SS1)确有新 100 XSUM 等长度样本的 .0057/.0051/.0436，不能据此签事实性或显著性；但 Winogrande 的 OPT-30B `49.17/47.36/69.06` 三个工作点可在 [**v2 正文**](https://arxiv.org/html/2306.14048v2)直接找到，不能因 v3 C.6/T9 重排而标成新增。请把该行改为父版已有的仅重项反侧；C.3 的 0/1-shot 预算、C.4 多文档及 C.7/9 追加设置各自保协议，不因相似标题回填新结论。无须重写原重项机制。
- **VideoPoet：当窗团队技术发布准入。** 复用已核 [旧 Blogger 原文](https://web.archive.org/web/20231219235708id_/https://blog.research.google/2023/12/videopoet-large-language-model-for-zero.html) BJT 12-20 05:08 的署名时间与同期回放；原文将文本条件、视频图像 token 与音频离散表示纳入自回归配方，提供任务拼接的具体技术分工，不是纯演示。Ch24 是候选 owner。建议标准读同版本已公开的机制与限制；[稍后 arXiv v1 §5](https://arxiv.org/html/2312.14125v1#S5) T2 单模型无需任务适配与 T3 另列 task adapt 必须分开，只能作为后续解释或独立增量对照，不能当作博客发布时已给的表格。超分、编码/解码和端到端成本仍另计。这不是实测或 Books 判定。

## VideoPoet 落稿与两个触发的非作者回执

- **VideoPoet 作者证据通过。** [12-19 UTC 原博客](https://web.archive.org/web/20231219235708id_/https://blog.research.google/2023/12/videopoet-large-language-model-for-zero.html)和 [后续 v1 Table 2](https://arxiv.org/html/2312.14125v1#S5.SS2)已清楚分账；后者 300M/300k 训练步、NO T2I→ALL 的 MSR-VTT .235→.240 与两个 SSv2 FVD 95→127 / 389→636 的反侧都吻合，任务集合同时改变配比，8B 另有全量数据。同主干不等同步生成所有模态或附加工具免费；视频串接和质量分项不作长程保证。Ch24 已分开生成主干、编码和高分辨率/多媒体成本，本例仅报告。
- **百度千帆：限定准入作历史配置事实。** [官方 2023-12 表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 12-20 确有三行，其中一行明确文心 API 的 `function`、`system` 输入需要计入 token 用量；其他两行为同模型的 API 与 SDK 调优支持，非新模型。原[细则地址](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Wlqatm587)实取走到现代首页（最终 200），不能据此给历史公式、币种、单价或默认压包计费。此项只收费用量的计算边界，不写通用成本/服务保证，不以 changelog 代 ERNIE Research。
- **TensorRT-LLM v0.7.0：限定准入。** [官方发版时钟](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.7.0)实取 `2023-12-20T08:38:28Z`，tag 指 `59f41c067d54`。[v0.6.1 说明](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/v0.6.1/README.md)已列 GPT Python runtime 的 LoRA preview，不能写本窗首次支持 LoRA。[v0.7.0 LLaMA 示例](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/v0.7.0/examples/llama/README.md)明确 adapter 如有独立 embedding/head，则构建时替换底座；[build.py](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/v0.7.0/examples/llama/build.py)也读取 adapter vocab size。[run.py](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/v0.7.0/examples/run.py)将任务 UID 送解码；例子沿用同 engine 和 adapter tokenizer，UID -1 跳过 LoRA 模块但不重建恢复原底座。README 的首半句 `don't want to skip` 和后半句/运行例冲突，独立审按后者与代码，不引用笔误作相反行为。建议只报告 build/runtime 合约差额，版本、插件与具体模型边界不外推；未构建或运行 engine。

## 两个接口的实际落稿复核

- **千帆通过。** 回读作者 §4，并重新从 [12 月日志 HTTP 200 正文](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)提取三个 12-20 表行：计费行写明上线 `prompt_token` 用量计费逻辑，`function` 与 `system` 输入计费；其余是同一 ERNIE-Lite-8K-0922 的调优入口说明。[旧说明](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Wlqatm587)最终是 `cloud.baidu.com/doc/qianfan/index.html` 200。日报只据公告写用量边界，不冒称实际账单、价格、缓存或计费的序列化公式。Ch70 已有请求输入与计费分账，现有处置可用。
- **TensorRT-LLM 通过。** 回读作者 §4 且取 tag 所指提交的 [build](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/59f41c067d54/examples/llama/build.py)、[weight](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/59f41c067d54/examples/llama/weight.py) 与 [generation](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/59f41c067d54/tensorrt_llm/runtime/generation.py)。确版两条加载分支只在相应权重存在时替换，tied embeddings 是另一个构建端条件；runtime `-1` 跳 LoRA UID 权重取用并置零 rank，不重新读取或替换引擎中既有层。日报将其与 v0.6.1 GPT preview、词表与 tokenizer 身份分开，没有暗示线上回归已跑。Ch49 的既有设计边界足够，只报告此版。

## Anthropic Python 0.8.0 窄准入

**准入 `2+2+1=5`，Ch62 仅报告协议版本事实。** 窗口为 BJT 2023-12-20；独立下载 [0.8.0 wheel](https://pypi.org/pypi/anthropic/0.8.0/json)，上传 `2023-12-19T16:30:51.541686Z`，实算 SHA-256 `4cd394b22d16013a8846bbea3ff6cbf83cfa6260af01b7142256204c6a8545da` 与登记相同。包内 beta 资源新增 `/v1/messages`、有序角色消息参数及 `max_tokens`，注入默认 `Anthropic-Beta: messages-2023-12-15`，调用者仍可覆盖 header；旧 `/v1/complete` 与 `prompt`/`max_tokens_to_sample` 仍在。对照 [0.7.8 wheel](https://pypi.org/pypi/anthropic/0.7.8/json)的 12-13 旧发布，只见上述 completion 协议，不见该 beta messages 资源。另独立重放 [03:49:42Z 的旧官宣](https://web.archive.org/web/20231220034942id_/https://www.anthropic.com/index/expanded-legal-protections-api-improvements)，HTTP 200、28,529 字节，两个请求各有示例，function calling 只陈述为未来项。日期采用 SDK 交付，不拿 header 日期或迁站日标定线上首发，不据静态包断定账号权限、功能已部署、已有 SDK 自动迁移或无回归。同一技术事件不重复登记公告及工件。非日级签收。

## 右界两条系统候选独立校准

在当窗 [15:47:29Z 真榜](raw/arxiv-cs-20231220154729.html)见 #10、#125，分别复取 [DOI 2312.11488](https://api.datacite.org/dois/10.48550/arXiv.2312.11488) 和 [DOI 2312.11750](https://api.datacite.org/dois/10.48550/arXiv.2312.11750) 登记 `03:04:10Z` 与 `03:10:38Z`（2023-12-20），作为旁证。不把 11-30 与 12-18 提交当作公开日。

- **#10 [Correlation Grouping v1](https://arxiv.org/html/2312.11488v1#S4)，准入 `2+2+2=6`，Ch53。** §4.3 给同触发请求和对象按应用声明的 correlation key 哈希到同 shard，§4.4 实验禁用独立调度策略、模型启动即在本地，改的是工作流状态放置/路由，不是从远端加载模型。§4.6/Fig.4 单 shard 无收益，Fig.6 同簇三客户端、三阶段 3/5/5 shards、每 shard 一节点时，关闭应用缓存的随机放置约 6.7 FPS，低于入口 7.5 FPS，积队列导致中位超 58 秒；该数字不是网络 RTT 或所有基线。Fig.7 的复制先于触发，会引入等待；Azure 手工拆 endpoints 另带重配置、丢自动伸缩代价，不能混为和 Cascade 同硬件的配对测量。[较早 Cascade 技术报告](https://arxiv.org/html/2311.17329v1)已描述平台、shard 与 home-node 本地性，但本次定点未见同一 per-request correlation-key 放置与上述对照；作者当前项目页对两稿分别列名且未给这篇 11 月的公共版本时钟。只采用状态放置的对照，不把先前平台或事前写稿日期重计成新机制。
- **#125 [Heterogeneous Chiplet Transformer v1](https://arxiv.org/pdf/2312.11750v1)，准入 `2+2+2=6`，Ch49。** §§3.3、4.1 由 A40 工作负载轨迹拟合流量而非在 A40 上实现新芯粒；交互链路利用均值/标准差作候选代理，随后用 BookSim2 逐周期互连仿真与 NeuroSim 的 ReRAM 计算模型选方案。§4.2/Figs.4–5 的同设计 3D/2.5D 比较保留长序列 embedding 仍卡在 DRAM→MC 的反侧；§4.3 的 HAIMA/TransPIM 是作者改造成 iso-chiplet 并经同 MOO 调优的仿真基线，不是直接实测对手产物。器件与线宽是建模假设，不称实物、TCO 或线上时延。不要把 v2 的数值倒填，也不要照搬 v1 对 Llama2-7B 的 MQA 身份说法，[Llama 2 官方模型卡](https://github.com/meta-llama/llama/blob/main/MODEL_CARD.md)另将 GQA 限定 70B；该人口歧义使跨架构外推更弱，准入仅用布线/瓶颈对照。

两个接口已有正文通过，后三条需作者消费后再核差额。未改报告、未改 Books，未签 §6。

这不是整日验收，不改变两项主对话正在协调的 Books。
