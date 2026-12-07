# 08-22 Daily：首批九项作者证据

仅 2025-08-21 BJT。以[非作者准入回执](INDEPENDENT_ENTRY_20261123.md)为入口；保留原分和拟采用命题。以下是必要原文标准审阅，不代表独立 Evidence 通过、复现实验或 Books 写入。Seed-OSS 的 08-21 站方披露保留在来源，同核心不重复入选。

## [#41 DLLMQuant v1](https://arxiv.org/html/2508.14090v1)

§3 Algorithm 1 按时间区段和去掩比例采校准状态；IA-AQ §3 / Eq.7 依据价值与 softmax 输出的交互优化注意力内乘积的量化误差；CGQ Eq.10 同时用 mask 状态和预测置信度调整局部权重重构，置信不是正确性。§4 的 128 个 WinoGrande 校准段与 Algorithm 1 的 512 个状态采样容量不是一个分母。A6000 为作者默认，评估 LLaDA、LLaDA-1.5、Dream，RTN/AWQ/QuaRot(+GPTQ) 与 FP 作对照。表 2 的 LLaDA W4A4 九任务均值，GPTQ 51.03 → 按次加入 TMAS 52.36、CGQ 53.16、IA-AQ 54.29；顺序组合不等全因子归因。表 3 GPTQ 的 GSM8K/HumanEval 为 44.57/25.33，两种代理同时加入为 45.58/26.85，单加居中。表 4 报四位实现和 FP16 的实测吞吐/显存，不把它当同质量、同长度的生产 kernel：LLaDA 行 34.59→50.14 TPS 约 1.45×，与同表 1.71× 不闭合，不采用汇总倍数；速度行未见明确请求长、批量、并发和核覆盖，保留 Not Disclosed。

Books 差额方向只保留“轨迹采样用时步与已揭示比例分层，静态权重重构另用位置的 mask/置信代理加权”。对照实际 [Ch49 跨时步校准](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准深度必须覆盖共享权重实际被调用的次数)：现有 Fisher 按时步聚合与激活/权重分责，不等同一步内的 token 人口；[Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)的双向去噪 KV 残留漂移、QDQ 与在线 bit 分配又是不同 consumer。拟暂缓，只送 Ch49 Fisher 段之后的窄差额，置信非正确性、错误闭环与全部校准费不删除；待独立核，不写。

## [#45 Hard Examples for GRPO v1](https://arxiv.org/html/2508.14094v1)

§2 Eq.1 从当前指令基座估每题通过率（Shuffled Objects 每题 10 次，GSM8K 5 次），同训练池选四种 10% 子集；各组固定训练 prompts 数量、每题 rollout、组大小、KL、最大长度和更新步数，不等无需全池估难，也未等实耗 token 或墙钟。表 1 相对基座的绝对百分点：Qwen3-4B GSM8K hard +34.19、random +29.49，Phi-4 则 +37.30/+36.16。§4 表 2–3 所测 learnable 是训练时非零组内奖励方差，不是题的固定难度或因果证明；全对、全错对该差分均没有信号。表 4 只有 15 条 AIME2025-I，hard pass@8 40.0%、base/random 33.3%，相差一题；不证明越难越好。

拟已有覆盖：[TRAIN-GRPO Ch33「先决定采哪些题，再决定候选支持」](../../../../../books/part-04-training-system/33-grpo.md#先决定采哪些题再决定候选支持)实际区分随策略变化的可学性、全池预估成本、同奖组信号及人口覆盖；本稿硬筛收益仅作报告中的局部样例，不添默认课程。

## [#79 DPad v1](https://arxiv.org/html/2508.14148v1)

§3.2 / Eq.10 固定上限窗，按未定后缀到当前块的距离衰减选择；每完成一块先恢复先前删去的位置，再对新后缀重选。摘要说 deterministic，但正文指定 Gaussian 保留概率及拒绝采样；只采用前向前决定本轮支集，不承诺跨运行确定、所有位置公平或永不再见。框内改变当前前向可见性，保留已定 prefix；prefix KV 是另一开关，也不等价于用 AR 精确注意力。图 3–4 是 LLaDA 条件下的后缀注意力观察，不能证明远距离都没用。§4 单 A100 80 GB，LLaDA-Instruct/1.5 和 Dream-Base，比较 vanilla、并行 unmask（Fast-dLLM）与 prefix cache 等配置；默认 block 32、并行阈值 0.9。表 1 GSM8K 4-shot 中同最大生成 256，Parallel→Parallel+DPad 为 8.55→6.64 s，但 27.14→24.25 TPS、实际长 232→161，strict 38.67→64.97 与 flexible 78.54→79.76 分开；Dream MBPP（表 3）在实际长同为 512 时并行 12.38→9.86 s，得分 55.40→54.80。峰值不是相对于相同缓存的统一收益，缩短实际输出、算子与更早终止均可能影响墙钟，持续吞吐、并发和 SLO 未测。

暂缓：实际 [Ch24「顺序、重开、窗口与搜索是不同控制动作」](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#顺序重开窗口与搜索是不同控制动作)已有最左未解码位置窗口、阈值提交与窗外 KV 暂用，后接局部阈值；[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#缓存刷新和跳块拥有不同的省算资格)有稀疏执行与刷新分账。仅送 Ch24 一个辨析：未定未来位置可在前向前移出上下文支集、跨块重新进入，不是只限制可提交位置、也不是淘汰已提交前缀缓存。恢复/位置语义、实际长度和任务反退必须保留；独立核价值，不写。

## [#201 Disentanglement in T-space v1](https://arxiv.org/html/2508.14413v1)

§3 Algorithm 2 的较少训练噪声状态仍共享一组参数，沿用原千步日程被选位置的 alpha；§4 Algorithm 3 给每个选中 SNR 独立训练单状态 denoiser，采样按 Eq.12 串接对应 denoiser，能并行训练不表示一次出样的步骤并行或变少。§4.1 单状态模型用相同 U-Net 架构、预处理与局部训练设置；ImageNet 的 FID/IS 与文本生图的 CLIP/TIFA/CMMD 为不同读数；1 日对 5 日的 512 分辨率质量证据是样例对照。32 模型的总容量、新增并行资源都变，并不控制总等量 GPU 小时/样本；NVLink 通信解释不是任意拓扑保证。32 sampling steps 表 1，batch 8 为 1.93→1.85 张/s（-4.15%），batch 20 为 2.07→2.04（-1.45%）；低 batch 不能引用“大批低于 2%”。

仅报告：原稿 §5 [eDiff-I](https://research.nvidia.com/labs/cosmos-lab/ediff-i/)已有按噪声区间使用多个专家。此文差额是每个精确 SNR 从头独立训练，再在连续流程中串用，不等区间微调或合并为一个模型。[Ch24 实际 few-step 段](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收)也已有分噪声区间训练/插值单模型与多专家部署区分。单状态极端实现可作为运行/费用反例；缺总费及同容量配对，不为这点重写 Ch24。

## [#332 MCP-Universe v1](https://arxiv.org/html/2508.14704v1#S3.SS4)

只审良性评价协议。§3.4 把格式符合、时间不变内容、需要本次外部状态的真值分别判；模板解析、稳定参照和外部事实有不同的失效方式。表 2 的 84 种 evaluator（4 格式/32 静态/48 动态）不是 231 个任务分母。§4.2 表 4 为按 evaluator 类别的整榜数字，不是只读安全子集成绩，也不是同一例的反事实；§4.1/表 3 还说明一个模型使用了不同的 agent harness，不能当纯模型差异。§4.3 的有限摘要对照有混合结果，不能从更短上下文推出更正确。本文未复做服务器、历史和时变真值，冻结/记录 provider、观察时点、可复验样本及未得到真值的 Unknown 是报告推论，不是作者证明。未提取操作细节或有副作用任务方案。

拟已有覆盖：[PLATFORM-EVALUATION-SYSTEM Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#http-成功只是质量判断的第一道门)的接口/任务 outcome，连同[同章量尺](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先确认量尺的含义再读取分数)与现有对象身份，已把格式和内容分开；该 benchmark 的三类比例和运行套件留日报，不据此新增生产能力主张。时变真值是否仍有新差额交非作者核。

## [#405 Quantization Meets dLLMs v1](https://arxiv.org/html/2508.14896v1)

§3/WikiText-2 单前向发现 LLaDA base/instruct 与 Dream 样本中均出现 activation outliers；这是观察，不等量化损失的单因素因果。§4 表 3 的 LLaDA-8B W4A16 g128 GPTQ 在 GSM8K 68.5 对 FP 69.7，但 HumanEval 28.7 对 32.9；表 4 固定 LLaDA-8B W4A4，SmoothQuant 的 GSM8K/HumanEval 为 0.3/0.0，QuaRot 62.9/23.8、DuQuant 64.4/25.6，FP 为 69.7/32.9。绑定其 4-shot GSM8K 256 与 0-shot HumanEval 512，模型任务切片不能互代；表内局部均值栏存在与组成数不闭合，使用任务列。W8A8 与 W4A4 结论不能混，用 #41 的方法结果也不能替这篇独立横向对照。作者未提供本对照的同质量线上 kernel、批量/并发/SLO，未发布或未来制品不作证。

仅报告：同模型的位宽、任务与后端资格反例足以入日报；具体排序和样本图不构成改写 [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)跨时步数值及部署分责的独立新机制。

## [DeepSeek V3.1 官方 API](https://api-docs.deepseek.com/news/news250821/)

08-21 API 正文 API Update/Model Update 分列同一个混合模型的 Chat 非思考与 Reasoner 思考别名，两者 128K；模板和 tokenizer 跟着版本变化；官方模型仓库的 [Release commit](https://huggingface.co/deepseek-ai/DeepSeek-V3.1/commit/6599f8e755113ef5dcf38bb8eb70364a591f7376)时间 06:29:34Z，[固定 tokenizer config](https://huggingface.co/deepseek-ai/DeepSeek-V3.1/blob/6599f8e755113ef5dcf38bb8eb70364a591f7376/tokenizer_config.json)与[固定 README](https://huggingface.co/deepseek-ai/DeepSeek-V3.1/blob/6599f8e755113ef5dcf38bb8eb70364a591f7376/README.md)只证开放制品配置，不能断言服务端逐 byte 相同。公告的 Think 对 R1-0528 速度主张不作为采用依据：没有本次独立匹配的解码预算、工作负载和完整服务成本；128K 声明不保证任一长度下质量。API 交付事件不重记较早 Base 或把两别名当成两次后训练，不推内部选择器实现。

仅报告：可复核增量是 API 模式与模板的版本合同，不足以补 [Ch31](../../../../../books/part-04-training-system/31-rlhf.md)后训练机制或为具体推理框架批准同质量加速。

## [OpenAI Responses connectors 08-21](https://developers.openai.com/api/docs/changelog)

August 2025 Aug 21 行明确是 v1/responses 的厂商维护 MCP 包装，提供第三方数据读取；下一行 Aug 20 是 Conversations；[May 21 官方公告](https://openai.com/index/new-tools-and-features-in-the-responses-api/)已有自带/通用 remote MCP 支持。08-21 改变包装维护责任，不发明协议，也不能据此推出所有工具无写权限或形成跨租户安全保证。当前[官方说明](https://developers.openai.com/api/docs/guides/tools-connectors-mcp)只用于说明应用单独处理授权、服务 scope 控制访问边界；不倒推历史 connector 全名单、审批默认、延迟、成功率或内部实现。未发起 API 调用。

仅报告：这是具名产品 API 合同，不修改 [AGENT-TOOL-CALLING Ch78](../../../../../books/part-07-agent/78-tool-calling.md)中调用、权限、效果分责，也不把托管包装归入 RAG 的检索算法。

## [Google 端侧生成系统 08-21](https://research.google/blog/from-massive-models-to-mobile-magic-the-tech-behind-youtube-real-time-generative-ai-effects/)

只取系统工程：单效果 student 训练于离线 teacher 产物，部署不跑通用 teacher；MediaPipe 接合每帧前处理、模型求值与后处理。作者针对 30 FPS 的整链目标约 33 ms/frame；Pixel 8 Pro Tensor G3 约 6 ms、iPhone 13 GPU 10.6 ms 是模型单项，不是端到端、设备总体尾延迟或同质量速度对照。未披露同质量基线、端到端分位与能耗；离线数据/训练与多效果积累仍是费用。原文说系统自 2023 已用于 Shorts，08-21 是技术披露不是发布。未采身份处理、仿冒用法或生成操作。

仅报告：披露是窄设备、窄任务的蒸馏及分段样例，不据此重写 [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)的生成范式，不将单模型时延写成端侧 SLO。
