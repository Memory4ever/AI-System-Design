# Daily Research — 2023-10-31

**规范：** V3
**窗口：** 2023-10-30 ～ 2023-10-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T20:05:00+08:00

## 1. 结论

北京时间 2023-10-30 窗内完成 13 个材料家族的证据审阅与 Books 判断：7 项标准、6 项深入，含 3 项不重复评分的重要修订。Qwen 两个公开事件按一个家族计：批量评测改变输入和读出协议，不证明跑分等价；非流式补丁只证指定模型和依赖组合的调用兼容性。

最有用的结论是把资源与量尺拆开：FP8 的算子、通信和优化器状态各有精度边界；PockEngine 的收益来自删去实际反传工作，不是仅声明少训练参数。TIES/BST 的新对照分别区分合并之后是否再微调、长序列基线是否分块；TorchAudio 仅保留两套 WER 协议各自的对照，不从局部 PESQ 同序推出通用校准。2 个家族已有 Books 覆盖，11 个仅报告，无需改书。同期原榜及实际可查的日源切片已复核；未取得的确版和机构历史档在 §5 隔离，不据此宣称来源无遗漏。

## 2. 来源覆盖

账内区分直接公告、仓库公开事件、现行回填目录和缺失的同期原件。下表按[具名补检回执](../_sources/daily-20231031/DISCOVERY.md#carver-独立语义复核newcross-与日源停止边界)同步；已查切片不代表全站当日零发布。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 实读 1,481 条，本 UTC 窗 0，最近两项北京 10-26／11-06；10-25 历史 Research 锚已查 | 受阻 | 同窗档案索引未返回可用 Research 快照，需同期目录或可定日具名正文 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)当前页与 10-23 历史页各有限切片；后者最新具名项为 10-17 Collective Constitutional AI | 受阻 | 同窗档案索引未返回可用 Research 快照，不能把窗前页当日录 |
| SRC-GOOGLE-AI | [Google Research 10 月博客](https://research.google/blog/2023/10/)最晚 10-27；[DeepMind 具名页](https://deepmind.google/research/publications/22497/)写 10-30，重复博弈基准 3 月已有正文 | 受阻 | 缺 Google Publications 同期目录；TMLR 的确版增量与日期单列，不重报首发 |
| SRC-META-AI | [03:41Z](https://web.archive.org/web/20231030034102id_/research.facebook.com/)和 [08:35Z](https://web.archive.org/web/20231030083555if_/https://research.facebook.com/)实取同窗旧主页，六条精选论文及三条旧博客顺序相同 | 受阻 | 仅关精选切片；缺独立的 All Publications 或 Research 当日目录／可定日具名原文 |
| SRC-QWEN | 两仓限窗，Qwen 主支两条公开推送均绑定补丁，Qwen-VL 0；7B/14B Chat、两 Int8、VL-Chat 五个制品历史窗内提交各 0 | 受阻 | 两仓和五制品切片已查；官站同窗查询重试超时，需同期旧目录或可定日具名发布 |
| SRC-DEEPSEEK | [当前主页](https://www.deepseek.com/)及 [DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder) 主支按本 UTC 窗，0 条提交 | 受阻 | 需同期 Research 目录或具名早期技术稿；不报站点零公开 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)同窗档案索引无可用 200 快照；[早站仓](https://github.com/MoonshotAI/MoonshotAI.github.io) 历史分支，本窗 0 条主支提交 | 受阻 | 缺当日可枚举官页或明确日期的具名技术稿 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，未查询 | 受阻 | 仅用户明确恢复后重开，不写零命中 |
| SRC-ZAI | [当前 Research](https://www.zhipuai.cn/zh/research)与 ChatGLM3 四条主支窗内记录；[#67](https://github.com/zai-org/ChatGLM3/pull/67/files) 只增五份英文文档，单独 README 提交只加英译链接 | 受阻 | 文档切片已查，不是机制变更；缺同期官方技术目录 |
| SRC-BYTEDANCE-SEED | [2023 年英文论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true) 11 条无续页，原字段近邻 10-19／11-17；同窗 Blog 无 200 快照 | 受阻 | 回填目录不等同期原始发布；需同期目录或可定日具名原件 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)实际取回，ERNIE release/v1.5 限窗 0 条 | 受阻 | 需同期官方技术公告或可枚举日期目录 |
| SRC-XIAOMI-MIMO | [集团披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)初代 MiMo 为 2025 年 4 月 | 不适用 | 只限当前注册来源 |
| SRC-MINIMAX | [现行 Blog](https://www.minimax.io/blog)与 [MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01) 主支本窗 0 条 | 受阻 | 当前切片不足以枚举当时 abab 技术研究，须同期目录或具名原文 |
| SRC-ARXIV | [Mon 30 同期原榜](https://web.archive.org/web/20231030111525id_/https://arxiv.org/list/cs/new) New 257／Cross 42／Replacement 247，共 546 个唯一 ID；主线定点补筛与相邻版差额已记账 | 已检查 | 不视为逐篇或全学科审阅；具名窗前稿的差额缺原件，见 §5 |
| SRC-OPENREVIEW | 定点核 [DeepMind TMLR](https://openreview.net/forum?id=gQnJ7ODIAx) 与原榜具名早稿；确认同题早公开，不将后续出版当作首发 | 受阻 | TMLR 下载验证与固定附件 403；其他早稿缺精确正文，按 §5 仅重开指明的差额 |
| 表外：[MICRO 56](https://www.microarch.org/micro56/program/) | 仅定点查 PockEngine 报告场次、印本日期、线上论文三种事件 | 已检查 | 不是整届会议补扫；不把印本日期用作在线时刻 |

## 3. 候选与判断

以下为补查后的当前表：13 个材料家族，含三项不重复评分的重要修订。Qwen 同一家族有两个独立公开事件，保留原批评测行和评分，另审非流式兼容性，不重复计家族。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FP8-LM v1](https://arxiv.org/html/2310.18313v1) | 2023-10-30 | FP8 扩至通信与部分优化器状态时，必须把精度分开验；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 Precision policy](../../../../books/part-04-training-system/28-pretraining.md)，首次推出的具体配置不作默认训练配方 |
| [ZeroQuant-HERO v1](https://arxiv.org/html/2310.17723v1) | 2023-10-30 | W8A8 增量覆盖同一末级算子会随任务放大精度风险；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的算子覆盖、局部退回与净性能验证 |
| [PockEngine v1](https://arxiv.org/html/2310.17752v1) | 2023-10-30 | 编译期把冻结/少量更新承诺下沉到 backward graph 和中间物化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：先对照 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) 参数量与实际反传边界；狭窄端侧试验不改变通用预算 |
| [CodeFusion v1](https://arxiv.org/html/2310.17680v1) | 2023-10-30 | 在完整程序的 latent 上迭代去噪，再读出多候选，以有限执行评价检验可选择性；2 + 1 + 2 = 5 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已分生成修正、候选计算和最终验收 |
| [Qwen 批量评测补丁](https://github.com/QwenLM/Qwen/commit/c00209f932c38c45ac885a4db7c2429885d93f5c) | 2023-10-30 | 评测改用左填充、pad mask 和逐行答案读取；单题与批量是否等价仍需验证；2 + 2 + 1 = 5。另有同窗非流式 API 调用与模型确版的兼容性修复 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 负责评测可比性；API 事件另按 `INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md) 判断，不改现行请求路径 |
| [TIES-Merging v2](https://arxiv.org/html/2306.01708v2#S6) | 2023-10-30 | 重要修订：区分同任务直接合并与跨任务合并作微调初始化，并报告 WNLI 反侧；不重复评分 | 深入完成 | 仅报告：受限 BERT 模型与限定选择，不改合并与发布通则 |
| [Block-State Transformers v3](https://arxiv.org/pdf/2306.09539v3#page=15) | 2023-10-30 | 重要修订：把分块和未分块长序列基线分开；不重复评分 | 深入完成 | 仅报告：新 LRA 分类对照，不能代替因果生成的工作集、状态成本或服务质量 |
| [Sliceformer v1](https://arxiv.org/pdf/2310.17683v1) | 2023-10-30 | 以按通道排序替换判别模型中的成对加权，保留任务反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-MULTI-HEAD-ATTENTION` [Ch15](../../../../books/part-02-model/15-multi-head-attention.md) 的局部替代证据，不进入因果长上下文论证 |
| [ControlLLM v1](https://arxiv.org/html/2310.17796v1) | 2023-10-30 | 在限定媒体任务中分开依赖可行性与方案搜索预算，采确版策略对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#从目标到状态图) 已分依赖、真实状态和动作授权，有限评分不改通则 |
| [TarGEN v1](https://arxiv.org/pdf/2310.17876v1) | 2023-10-30 | 按任务语义造数据并做标签复核，与其他训练数据包比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) 已分按规格合成、血缘和独立验证，未隔离复核的收益 |
| [Knowing What LLMs DO NOT Know v1](https://arxiv.org/html/2310.17918v1) | 2023-10-30 | 用措辞变化和回答分歧估计可观测答案错误，保留对同题重采样的反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从运行证据到逐项声明先证明支持再估计置信) 已分正确性信号、独立标签和实际接纳门槛 |
| [Fine-Tuning Language Models Using Formal Methods Feedback v1](https://arxiv.org/html/2310.18239v1) | 2023-10-30 | 将外部规格符合程度用作偏好对的依据，限抽象模型与仿真验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#preference-pair-需要先验证事实关系) 已分偏好对资格与真实结果验证 |
| [TorchAudio 2.1 v1](https://arxiv.org/html/2310.17864v1) | 2023-10-30 | 重要修订：相对早期发布，新增将无参考代理接到增强评估，并并列两种 WER 协议；原反向排序说法已撤回；不重复评分 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已分代理及实际任务指标；不重收语音组件 |

## 4. 证据与知识整合

### [FP8-LM v1](https://arxiv.org/html/2310.18313v1)

§2–3 Tables 2、5–8 与 Fig. 8。分别安排 GEMM、梯度交换、master 和两阶 moments 的数值格式，保留较敏感的二阶 moment；把两个 moment 都设为 FP8 的一项 GPT-125M 配对发散，即使 master 仍为 FP16，也不能把“FP8 训练”解释为所有状态共用一个 dtype。Azure NDv5 H100 GPT-175B、TP8/PP4/DP4 的同 microbatch=1 样本/s，BF16 22.5、TE 31.4、自家 FP8 24.3；自家 microbatch=4 到 36.8，变化同时使用多出的容量，不能解释为 matched-batch 对 TE 的提速。7B/13B 的九项 zero-shot 平均略退，不能以 loss 曲线近似重合判所有下游能力等价。Ch28 已定义精度路径分责和弱更新反例，Ch39 另记状态体积；不加重复机理，也不借用 v2 的数字。

### [ZeroQuant-HERO v1](https://arxiv.org/html/2310.17723v1)

§2 与 Tables 1–2：M2→M3 只把 FC2 加入 INT8 覆盖，BERT-base CoLA 验证 Matthews 59.47→41.65，其他任务收益和损失并不同向。标定 100 个 batch、每批 16、序长 128；未改超参寻找最佳量化质量，缺对应 kernel 实现、线上延迟与端到端速度证据。层级精度配置是质量承诺而非部署收益承诺，Ch49 已把 W8A8 定义与 kernel 实际路径分开。

### [PockEngine v1](https://arxiv.org/html/2310.17752v1)

§3、Table 4–5：静态选层和选通道后生成、优化训练图，减少实际执行的反传、优化器路径及保存的数据，不是算完梯度后才清零。Jetson AGX Orin LlamaV2-7B，作者设 Alpaca、最大长 512、microbatch=1／累积 16、Lion；同一 PockEngine 下全量 1.8 秒／43.1 GB 对 Sparse 0.9 秒／31.2 GB。表 5 的 Sparse AlpacaEval/MT-Bench 为 43.1%/5.7，对该引擎全量 43.7%/6.1，§5.1 将 43.7 归给 Sparse，与原表矛盾，按表仅取有轻微退步的有限结论。与 PyTorch 全量混比含编译及更换框架，不能把所有收益归给稀疏，也不能外推未测覆盖、隐私或更多适配效果。印本、在线日期和报告场次详见来源账，未发现早于本窗已公开的同版正文，未承诺排除所有会前分发。

### [CodeFusion v1](https://arxiv.org/html/2310.17680v1)

§3.3、§4.1–4.4/Table 1，限 Excel 条件格式的执行匹配。Diffusion 在完整候选的表示上去噪，再 decode 候选，允许重新分配候选概率；CodeFusion 在此列 top-1/top-5 为 72.8/78.5，CodeT5 72.7/75.8。多候选预算、候选如何选和执行环境均另有成本；Python 和 Bash 为不同代理，不合成程序执行率，不采用 ChatGPT 参数量或成本等价性。官方 v1 页面指向后版撤回；v2/v3 不采，该字段又明确被后续 [EMNLP 定稿](https://aclanthology.org/2023.emnlp-main.716.pdf)改为未知，限定的 CF 执行对照仍保留。本次不把 v1 未核实字段或后版数字写入 Books。

### [Qwen 批量评测补丁](https://github.com/QwenLM/Qwen/commit/c00209f932c38c45ac885a4db7c2429885d93f5c)

[11Z 公开推送](https://data.gharchive.org/2023-10-30-11.json.gz) `32945369227` 11:13:19Z 使此版主支可见。三份脚本只在不同长度输入左侧加 padding，以 pad-id 区分真实位置，末位取 logits，每样本只比较 A/B/C/D 候选；MMLU 的前导空格与长度裁剪仍参与协议。CLI batch 默认为 1；新的 shape 与 mask 路径不是分数稳定证明，tokenizer、实际输入、位置语义和浮点误差都需要用匹配逐题结果另验。提交没有测时、统一加速或重新训练证据。其他当窗 API 变更按同家族的不同事件处置，不用它给批处理加分。

#### [Qwen 非流式 API 兼容性补丁](https://github.com/QwenLM/Qwen/commit/83368388aa51f2b29272f49538b1a7cf9505cc2c)

[07Z 公开推送](https://data.gharchive.org/2023-10-30-7.json.gz) `32939723723` 07:50:38Z 固定补丁；父子 `requirements.txt` 同锁 Transformers 4.32.0。两端对比只移除非流式常规响应调用里的 `append_history=False`。10-26 [7B-Chat](https://huggingface.co/Qwen/Qwen-7B-Chat/blob/013d71a2b7be6824faf45c30534fbea570970468/modeling_qwen.py#L1175)／[14B-Chat](https://huggingface.co/Qwen/Qwen-14B-Chat/blob/98a5dbc202bc9c5f6aabe001ac237b838009702b/modeling_qwen.py#L1175) 的 `chat` 均复制输入历史，不消费该关键字；父版会经 `generate` 传给 [4.32.0 的参数校验](https://github.com/huggingface/transformers/blob/v4.32.0/src/transformers/generation/utils.py#L1110-L1153)，它会拒绝未消费的非空关键字。新调用不再传这一参数，服务端也不使用返回的历史；这是绑定调用方、模型确版和依赖的静态兼容性结论，未执行服务，不证明历史持久化、会话安全、线上出错或其他版本等价。Ch42 区分 API 与请求生命周期，本历史修复不改变其运行时边界。

### [TIES-Merging v2](https://arxiv.org/html/2306.01708v2#S6)

[v1](https://arxiv.org/html/2306.01708v1) 已给 trim、符号选举和仅合并同符号更新，不重审这三步。v2 §6 同一任务先挑十个微调 BERT checkpoint 做直接合并（Fig. 7），与先合多任务 checkpoint 再微调目标（Fig. 8）是两种不同消费路径。WNLI 同任务合并的 Task Arithmetic/TIES 为 59.2/58.8；作不同初始化后再微调时 base/平均均 56.3、TIES 54.9。不能用“多个任务提升”掩盖反侧，也没有独立覆盖成本相同、任意结构兼容或免微调对照。Ch35 持有制品血缘和可用性，Ch30 的 adapter 组合不等本文整模型合并；这里只留选型反例。

### [Block-State Transformers v3](https://arxiv.org/pdf/2306.09539v3#page=15)

对读 [v2 源码](https://arxiv.org/src/2306.09539v2) 与 [v3 源码](https://arxiv.org/src/2306.09539v3) 的 `main.tex`：旧版已有局部块加远程 SSM 状态的机制、层位/状态消融，以及加一层的训练 step 时间说法；新版不能重计这些。新增 Table 2 中，使用双向层的六任务 LRA 均分 BST 86.96、Mega-chunk 85.66、未分块 Mega 88.21；Mega 基线为作者引用的已有结果，未分块对照不是同容量/算力板上的结果。作者按任务调 BST/BRecT 层数与维度以接近 S4/Mega-chunk 的参数数目，同参数也不等同训练时延、状态容量或自回归生成质量。只采“分块与非分块须列不同基线”的实证；Ch22 不移植池化、状态默认值或 PPL/SLO 结论。

### [Sliceformer v1](https://arxiv.org/pdf/2310.17683v1)

New #12，§3–4/Tables 2–4。按通道对投影后的序列重新排序，替换 Q/K 学得的成对加权，不是稀疏近似同一组配对。LRA 的 Retrieval 中 Ascend 62.23、Cosformer 61.36，两者 Path-X 都未收敛；均分不含失败。Tiny-ImageNet 同深度、宽度、从头训练的 Ascend 51.77 低于 ViT 52.74，参数量并不相同。Table 3 的正文说明与表行对计时变体标注不一致，不采用具体速度。排序会改变位置对应且需要计算全段；证据只到判别任务，不能从 Ch15 的替代设计推到 Ch22 的因果状态、KV 回读或生成吞吐。

### [ControlLLM v1](https://arxiv.org/html/2310.17796v1)

New #55。[10-26 的作者仓旧树](https://github.com/OpenGVLab/ControlLLM/tree/a2ef3727afa0c77ce597b0d7bebcc493bc83cf39)已有三阶段和资源图概述，不含论文链接或 Table 5；[04Z 公开推送](https://data.gharchive.org/2023-10-30-4.json.gz) `32936166677` 及同期 arXiv 榜只支撑本窗这份对照，不据此宣称整个方法首次公开。§3.2、§4.1–4.4.2/Table 5 限良性媒体任务：百余条指令、比较方法的工具集交集、三位标注专家。Greedy／Adaptive／Exhaustive 全体方案分 0.49／0.94／0.97，困难组 0.19／0.81／0.91；扩大搜索多付候选评分费，表无端到端时延。标注方案分不抽查工具实际效果，图上的依赖、类型可行性不替代真实状态、独立授权或执行验收。Ch79 持有规划预算判断；仅采 v1 有限对照，不抄后版数字或工具操作路径。

### [TarGEN v1](https://arxiv.org/pdf/2310.17876v1)

New #87，§2.3/Fig. 2、§3.1/Table 4、§4/Table 6。先按任务构造语义要素再生成样本，并让同族模型复核标签；不依赖现成训练实例做种子不代表没有任务说明、验证示例或同源偏误。Fig. 2 的改标不是独立人标准确率。同为 T5-3B 多任务的 WiC 原数据 68.42、合成 74.78，ReCoRD 列用 Rouge-L；Table 6 的 47.48／43.34 是合成 SuperGLUE／Self-Instruct 两个数据包预微调后再在目标训练集微调的均值，不是零样本、标签复核的消融或后版 Llama2 结果。生成、复核及学生训练都付费，Ch27 的合成血缘与独立验证要求无需由这组组合对照改写。

### [Knowing What LLMs DO NOT Know v1](https://arxiv.org/html/2310.17918v1)

New #107，§4、§5.1–5.2/Table 5。对候选保义措辞分别贪心生成，再按答案一致性聚簇；ConsistAnswers 对同一问题反复采样，且聚合规则不同，差值不能单归于改写。GPT-4 同模型 PR-AUC：ARC 36.45 对 27.44，SVAMP 24.78 对 25.99。正例是模型原答案相对标准答案的 exact-match 失败；不同模型的错误人口不同，不比较跨模型 PR-AUC。改写、候选生成及比较均有成本，模型自判会共同出错；既不证明模型内部未知，也没有校准部署拒答阈值。Ch66 保持信号、标签与可达到的接纳覆盖分离。

### [Fine-Tuning Language Models Using Formal Methods Feedback v1](https://arxiv.org/html/2310.18239v1)

New #229，§4.2、§5.2/Figs. 8–9，仅采防御性验收。工作用外部给定的规格符合计数构造约 3,000 个 Llama2-7B DPO 训练样本；Fig. 8 的五 seed 只变数据顺序，训练偏好指标不是检查通过率。Fig. 9 在抽象模型中验 15 项规格，划分的是任务是否见于训练，不证明规格独立或已覆盖域外组合。仿真观测是另一验收条件，同类视觉表现不证明现实状态转移相同，不采 §5.3 的现实安全外推。另计规格建模、判定、训练和独立回归；Ch34 已保留偏好对资格与最终行为验证，本日不纳入控制实现。

### [TorchAudio 2.1 v1](https://arxiv.org/html/2310.17864v1)

Cross #280 只采用 §5.5–5.6/Tables 9–10 的新下游用例，不重收 [10-04 CTC 组件](https://github.com/pytorch/audio/releases/tag/v2.1.0)、[10-10 AV-ASR](https://pytorch.org/blog/real-time-speech-rec/)或 [4 月 SQUIM](https://arxiv.org/abs/2304.01448v1)。以 [v1 PDF p.6](https://arxiv.org/pdf/2310.17864v1#page=6) 与 HTML 表核对：L3DAS22 Task 1 的 Noisy Mixture／MIMO-UNet／MVDR 的无参考 PESQ 是 1.22／1.83／2.25，参考 PESQ 是 1.21／1.93／2.46，两者此处没有反向排序。MIMO-UNet→MVDR 在同表 Conformer WER 9.4%→3.5%，另一列用 Wav2Vec-2.0 下两次转写互比为 25.0%→5.6%，不能把两列相减当同一质量提升。保留该测试集上的对照，不把少数工作点一致写成代理普适校准或线上验收替代，Ch66 不改。

## 5. 缺口与下一步

本窗无剩余普通待办。以下为终态保留项：指当前可用入口已核、但必要历史原件不能取得或来源暂停的明确范围；不用于正面证据、Books、无遗漏断言或性能／安全保证。材料到达只定点重开受影响的一项，不重跑原榜或日期。

- **具名早稿。** [#22、#205、#211](../_sources/daily-20231031/DISCOVERY.md#具名关闭与可恢复差额) 的窗前公开已确认，但固定早稿附件不可读。只有取回当期附件或同版作者存档，能实比 #22 Table 1 未见环境行为切片、#205 §§2–3/Fig. 4 探针与合成对照、#211 §§4–5/App. E 步数与超时，才重开对应修订判断。#256 CoRL 早稿已有核心机制，已见定性图换基线不足；仅在早版实图或可定版原件能验证可比新结果时重开。PockEngine 只在具名、可定日的更早公开正文出现时重开归属。
- **具名出版差额。** [DeepMind/TMLR 重复博弈](https://openreview.net/forum?id=gQnJ7ODIAx) 已有 3 月 arXiv 正文，不重报首发；TMLR `pdate` 为北京时间 10-31 00:15:51，而机构页面只标 10-30，现取不到当期固定附件。恢复对应 PDF 或同版官方原件及可定日公开证据后才核本窗评价增量，不用后发 arXiv v2 代替。
- **机构历史档。** OpenAI/Anthropic 缺同窗 Research 目录，Google 缺 Publications 日档，Meta 缺独立于已读精选页的 All Publications/Research 日档；Qwen 官站目录未恢复，已读两仓与五个制品记录不受影响。Z.ai、Seed、DeepSeek、Moonshot、ERNIE、MiniMax 缺相应同期技术目录或具名原件；可枚举的同期官档、能锁定本窗的前后快照，或可定日的官方具名正文／制品才触发对应 §2 行。入口及失败范围见[日源回执](../_sources/daily-20231031/DISCOVERY.md#日源实得切片与精确重开)。混元保持暂停、未查询，仅用户明确恢复才重开，不记零命中。

## 6. 复核

复核者：主对话（Carver 所写六项）；Carver（原稿、主对话所写纠偏及整日汇总）
结论：通过

- **主对话独立复核。** [写后回执](../_sources/daily-20231031/DISCOVERY.md#实际落稿的局部独立复核)核了 Carver 写入的 New #12/#55/#87/#107/#229 和 Qwen 07Z 非流式兼容性实稿，覆盖日期、确版对照、条件与 Books 处置。主对话另查出 #280 初稿的 PESQ 倒序错误并改写；六项通过沿用主对话回执，不由 Carver 自签。
- **Carver 独立复核。** 复用原稿 FP8-LM、ZeroQuant-HERO、PockEngine、CodeFusion 的独校和实际稿核对，保留印本／线上归属和撤回版本边界。Qwen 11Z 批评测单独核公开推送、父子三份脚本与当前评测边界，不由 07Z 兼容性回执代审。[写后回执](../_sources/daily-20231031/DISCOVERY.md#carver-写后回执280-纠偏及-405420-重要修订)确认 #280 纠偏实稿的 PESQ 同序及两套 WER 参照，以及 #405/#420 的确版新旧差与不重复评分。无 Books 写入需要另签。
- **整日覆盖复点。** 复算 Mon 30 原榜 SHA-256，与[来源账](../_sources/daily-20231031/DISCOVERY.md#直接公告与停止范围)一致；New/Cross/Replacement 为 257／42／247，共 546 个唯一榜 ID，只作按主题定点筛选的入口。分层复用 [New/Cross 具名排除与早稿](../_sources/daily-20231031/DISCOVERY.md#具名关闭与可恢复差额)、[相邻版差额](../_sources/daily-20231031/DISCOVERY.md#相邻版落稿与排除)（#467/#470 为旧版已有）和 ChatGLM3 #67 英译排除；安全敏感条目停在限定范围。已核机构切片按 §2 收口，§5 的终态保留项不作为覆盖或采用的正证；不宣称全榜深审或全机构无遗漏。

校验：V3 结构与一致性检查通过，42 项窗口测试通过；机器校验不替代上述独立语义复核。
