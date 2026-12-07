# 04/15 首批七项正式证据

窗口北京 2025-04-14。准入见 Mencius [七项与两排](INDEPENDENT.md)；以下为作者实读结论，待正式独立核验，不是整日回执。性能数字只属原作者的对应设置；未复现实验。

## GPT-4.1 API

- [发布原文](https://openai.com/index/gpt-4-1/) Long Context 与 Appendix 的 Long context evals 分开了内部单针与公开 OpenAI-MRCR、Graphwalks。前者把明显信息放在不同位置，三个发布变体都能在到 1M 的测试上取出单针，不能替代长对话相似项消歧、多跳组合或真实工作负载。
- 同一两针 MRCR 行，4.1 / mini / nano 的 128K 为 57.2 / 47.2 / 36.6%，1M 为 46.3 / 33.3 / 12.0%；128K 的 GPT‑4o(2024-11-20) 31.9%，表中没有它的 1M 对照。MRCR 另有四针和八针测试，不把两针数字泛化。Graphwalks 合成十六进制节点，BFS 要找指定深度的节点；4.1 表列低于 128K 为 61.7%、高于为 19.0%，两者是长度分桶，不是恰好 128K→1M 的配对干预。模型/算力、重复次数和采样不确定性不足以归因为某训练或 kernel；厂家单针与两个公开集的协议不能合并。真实伙伴内部评测、Vision 和 TTFT 均不作上述机制因果；约 15 秒/128K、约一分钟/1M 仅为本厂初测，硬件、并发与缓存命中 Not Disclosed。
- Books：已有覆盖，[Ch22 生产评估不能只看最大长度](../../../../../books/part-02-model/22-long-context.md#生产评估不能只看最大长度)已分开声明长度、位置、任务与实际实现的资源曲线；其下一节进一步要求等长度控制内容结构、比较检索和组合推理。发布实数留日报，不需要另写相同原则。

## GLM-4-0414

- [原项目发布](https://github.com/zai-org/GLM-4#project-updates)及[沉思版固定卡](https://huggingface.co/zai-org/GLM-Z1-Rumination-32B-0414/blob/f6f6dfc8f25fe688f0a69fa12d5104845588420c/README.md)分清：Base 作者报 15T 预训练含合成推理数据；普通对话分支有偏好对齐、拒绝采样和 RL；Z1 另做冷启动、持续 RL，数学/代码/逻辑和一般成对反馈；Rumination 在较开放任务上结合搜索并称使用多种规则奖励。不能据此复原奖励分量、采样/工具预算或同检查点的单变量演进效果。
- 固定卡的 Function Call 给出搜索、读取结果/指定页面和结束收集的接口示意；示例中的搜索结果与观察由 mock 函数返回，不能作为实际浏览质量、控制状态正确性或工具贯通测试。生成例 temperature 0.95/top-p 0.7 只是示例，不能强加给所有模型表。README 的同族/他族指标只说明发布方列出的对比；缺等预算、奖励与独立搜索评测时，不据模型路线证明哪种训练或搜索机制带来增益，也不把较早下载准备记录当首发。
- Books：仅报告。对话反馈、推理反馈与在线外部工具分工已有节点；本资料只披露组合分支和接口，未公开足以新增训练约束或 agent 终止/验收规则的消融。

## vLLM v0.8.4

- [v0.8.3](https://github.com/vllm-project/vllm/blob/v0.8.3/vllm/model_executor/models/llama4.py)→[v0.8.4](https://github.com/vllm-project/vllm/blob/v0.8.4/vllm/model_executor/models/llama4.py) diff：[PR #16311](https://github.com/vllm-project/vllm/pull/16311)的 Q 和 K 在 RoPE 分支分别从原来沿本 rank 拼接的 Q/K 分别算 RMS 统计，改为 reshape 出实际 Q heads / KV heads 并各自沿 `head_dim`，归一化后再恢复布局。两版都在适用模型开启且非 NoPE 时进入，`has_weight=False`；复用同一无参数算子不等于共享统计。多头幅度不等时拼接统计和逐头统计不同（直接从归约维推出，不是作者 benchmark）。[Transformers 4.51.1 原实现](https://github.com/huggingface/transformers/blob/v4.51.1/src/transformers/models/llama4/modeling_llama4.py#L269)的 head 形状和 RoPE guard 可交叉验证轴，未证明所有 dtype、epsilon、backend、TP 或完整输出逐 bit 相同。
- [PR #16439](https://github.com/vllm-project/vllm/pull/16439)更改已存在的温度分支的 fallback：先合并 generation config 与 override，只有键缺省才以引擎 `max_model_len > 32768` 决定；显式 false 仍可关闭。实际执行只在 NoPE 层、attention 前缩放 Q，以 token position 而非请求的总长度计算 scale；`floor_scale`（缺省 8192）与引擎阈值是不同变量。不能把它写成开启任意 RoPE 层、某请求跨 32K 后才启用整个分支或新增温度公式。代码核验静态语义差异，不采准确率或吞吐保证；发布、先前 PR 与 PyPI 日期分开。
- 同 tag 的局部注意力另核，不是 NoPE 温度的一部分：[Llama 4 调用](https://github.com/vllm-project/vllm/blob/v0.8.4/vllm/model_executor/models/llama4.py#L194)把 `use_irope` 交给非 NoPE 层；[#16209](https://github.com/vllm-project/vllm/pull/16209)在 [V1 FlashAttention 局部批次页表 gather](https://github.com/vllm-project/vllm/blob/v0.8.4/vllm/v1/attention/backends/flash_attn.py#L263)把页号索引夹在现有表上界，内核仍按[各局部批次有效 KV 长度](https://github.com/vllm-project/vllm/blob/v0.8.4/vllm/v1/attention/backends/flash_attn.py#L482)消费。这是特定路径的页表边界，不扩大上下文或证明 padding/后端数值等价。[#16212](https://github.com/vllm-project/vllm/pull/16212) / [#16198](https://github.com/vllm-project/vllm/pull/16198)对应该 tag 的 [V0 FlashInfer](https://github.com/vllm-project/vllm/blob/v0.8.4/vllm/attention/backends/flashinfer.py#L913)和 [V0 ROCm FlashAttention](https://github.com/vllm-project/vllm/blob/v0.8.4/vllm/attention/backends/rocm_flash_attn.py#L465)：收到 `use_irope` 会告警，长上下文仍用全局注意力。不是所有 FlashInfer/ROCm 版本的断言；这些是同一 release 的支持边界，不新增候选或扩大下面的 Books 拟稿。
- Books 窄案，主人 [`INFER-VLLM` Ch50](../../../../../books/part-05-inference-system/50-vllm.md#serving-引擎不是模型-loader)，不同时改 Ch14：Ch50 开头已区分 loader 与 serving，随后把 runner、sampler、output 分责，但没有用具体 checkpoint 的归约轴与默认配置验证**能加载不等价于语义相同**。拟在开头“GPU 上装不下足够多的并发请求，再强的 compute 也会空转”段后、PagedAttention 标题前加一段。只提 PRE，尚未获书稿权。

> Serving 的兼容性还要求检查权重以外的算子契约：模型能加载、张量形状能对上，不代表归约轴与默认控制仍与检查点匹配。[vLLM v0.8.4 的 Llama 4 变更](https://github.com/vllm-project/vllm/releases/tag/v0.8.4)将启用的 Q/K 归一化从本分片拼接维改为各自 head 内统计，复用无权重算子不等于共享统计；NoPE 层现有的 Q 温度缩放只在 generation 配置缺项时按引擎最大长度决定是否默认启用，不是单条请求超阈值才打开。应固定 checkpoint、每层位置策略、归约维度与显式配置，分别回归短长输入与参考结果，并计验证与兼容保留成本；相等性或预算未验证时保留已验版本、显式配置或参考后端，不能由可加载或单次通过承诺全后端等价。 <!-- source-family:SF-2025-VLLM-0-8-4 -->

提案时 Ch50 整文件 SHA-256：`e868e7741c44572850008c3f6f342053771bbb52c7cfb111ff3ece79a224db65`。若共享文件另处变化，写前以两肩实际占位为准。

## ActiveFlow v1

- [v1 §§3–4](https://arxiv.org/html/2504.08378v1#S3)：当前层 activation 预测同一未来层组的活跃权重通道；预取覆盖 attention 与 FFN，flash 采用重排的跨层组 layout 以把零散通道组合成较大读。实际 Top-K 要等当前层激活才知道；预测漏掉但本步需要的通道走阻塞补取，不用预测集合取代真实 sparse mask。作者本例 Q/K/V 预测分别对应各自权重，图 7 的较大读取块才接近该组设备的峰值带宽，不作其他 flash 设备通用阈值。
- [§4 Eq.5–7](https://arxiv.org/html/2504.08378v1#S4)的模型是 `T_onload + max(T_preload, T_comp)`：当前层实际需要却未就绪的字节按小块读带宽计，未来组待预取字节按大块读带宽另计；只有后者与计算重叠，miss 仍暴露。DRAM 还要给当组/未来组/热 cache 及 KV 留空间，组大可能先卡容量；不足或画像变动须重新调参、按需读。§5–6 的 STE 与 adaptive CE/KL sparse distillation 对冲 Top-K 近似，而不是补 I/O 预测 miss；与全模型 distribution 一致或无额外训练费用均不成立。实现是作者在 llama.cpp CPU backend、big core 计算/little core 读、组粒度信号；未测试其他执行器。
- [§7/Table 2/Figs.14–18](https://arxiv.org/html/2504.08378v1#S7)：Q4_0 Llama/Mixtral，OnePlus 12、Pixel 6、Infinix ZERO 30，按 Android Studio Profiler 报内存、decode stopwatch，质量 WikiText‑2 PPL 等。Fig.14(a) 是全量驻留基准的 60% 内存：Llama-2-7B 在 Pixel 6、Infinix 保持作者所报速度，OnePlus 12 却慢 54%（作者归因快 CPU/flash 瓶颈）；Fig.14(b) 另报质量，不能拼成无损操作点。Fig.15 的 60% 是稀疏率，不是 Fig.14 的内存分母；Fig.16(b) 的组深消融是八层子模型，组大小 4 只是受测工作点。局部重叠/缓存增益不替完整请求、prefill/首 token、并发或生产 SLO（完整请求口径 Not Disclosed）。
- Books 窄案，主人 [`INFER-GPU-MEMORY` Ch54](../../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级)。相邻已有 Pie 层顺序/小读有效带宽，也有后面的逐帧 VLM 以连续窗口权衡访问成本；缺的是在活跃集合最终确认之前，组预读和真实掩码的读取责任不同，并用同一快层容量约束确定组深。拟在同小节 Pie 段后、现有“权重下沉到 flash 后”段前；不改两者，不覆盖直接读取分支。

> 对 flash 上只按当前激活取权重的模型，还可用当前层预测一整个后继层组，以较大块提前搬回可复用的通道；实际 Top-K 就绪后，预测没有覆盖的必需权重仍按需补读，不能把预测集合当最终掩码。[ActiveFlow v1 的端侧分支](https://arxiv.org/html/2504.08378v1#S3)因此把小块补读留在暴露时延里，只将大块预取与计算取较慢一侧来估计重叠。组深要同时受当组与预取组 buffer、权重缓存和 KV 的快层预算限制；稀疏蒸馏另付训练费且不使原模型无损。作者 Q4_0 手机 CPU 解码在不同 flash/计算工作点可反退，不能由更小 DRAM 驻留批准整请求净速；预测、质量或预算不合时，缩小组、保按需读或更大快层驻留。 <!-- source-family:SF-2025-ARXIV-2504-08378 -->

提案时 Ch54 整文件 SHA-256：`058408c60255d01f348e2fbe11d22fd8b3af01b57046b7710659bbcdefa3e830`。若共享文件另处变化，写前以两肩实际占位为准。

## MixDiT v1

- [§III](https://arxiv.org/html/2504.08398v1#S3)先离线按平均激活幅度重排线性层的 channel 并同步重排权重；只对大幅度区用 MX9，余激活/权重 MX6。Q/K、Softmax/V 的 activation×activation 路径改按 head 选择，非同一通道规则；超参跨模型变化，按小规模生成的 FID×latency 权衡选择。专用 systolic array 及 reorder/controller/MX converter 才能兑现低精度路径；高精度 group dot product 占用 16 cycles vs 低低 4 cycles（group=16），转换隐藏是该流水假设而非 GPU 自然具备。
- §§IV–V/Table II/III/Fig.11：DiT-XL/SD3/PixArt-Σ，25 steps、batch=1，DiT 用 ImageNet-val-5k，其他 COCO-1k；SD3-1024 混合 FID 72.48 vs FP16 74.07，但 CLIP 29.34 vs 29.56。纯 MX6 退化显著；不是任意质量指标都无损，也不把 Q-DiT/ViDiT-Q 强制 W6A6 当其原最佳配方。2.10–5.32× 为 DaCapo 扩展模拟 accelerator 与 RTX 3090 的异构对照（INT8 ViDiT-Q speed 对照仅 PixArt），不是量产芯片或纯软件 GPU 提速；未审真实硅片或端到端负载。
- Books：仅报告。本文的增益绑定定制模拟器、重排开销和离线选择；未证明能单独改变现有通用 GPU 执行路径或部署约束，保留联合校准的对照实例。

## Genius v1

- [§2](https://arxiv.org/html/2504.08672v1#S2)：用未来续写平均 log-prob 给当前步造自评分布；同分布既帮助继续抽样，也用来选正轨迹/重采样负轨迹，ACO 用由采样估出的 advantage 调整负例的 surrogate。没有外部训练判题信号，不等于输入模型没有先前监督或步置信度就是答案真值。
- §§3–4/Tables 1–4：Llama3.1-8B-Instruct、Magpie 25K / OpenHermes 32K，配置 M=2、N=4、K=4，分别形成 100K/128K 配对；运行额外 look-ahead，此成本不因没标注而消失。Magpie 七任务均分 57.08 对基模 CoT 49.65；删除 foresight 53.91、改 greedy exploration 52.98（Table 3），同 foresight 换损失为 DPO 得 55.51（Table 4）；只后者分离了采样条件下的损失比较，不能推同采样计算预算优于所有外部方法。Table 2 Magpie 的 MMLU-Pro 从 48.62 到 48.44，主体评测和客观反侧区分。小模型、多任务对照不授无限自改进或失配自评分可校准到真值。
- Books：仅报告。自评代理不能替外在真实性已有覆盖；本文的 ACO 证据是这组样本和训练路径的优化比较，不足以另定一本书中的通用反馈契约。

## GigaTok v1

- [§§3–5](https://arxiv.org/html/2504.08736v1#S3)：固定图像 tokenizer 和下游 AR 两阶段边界；用冻结 DINOv2-B 约束 tokenizer decoder 中间层、而非在推理时加入视觉 teacher。Fig.3 和 Fig.7 的 111M AR probing 区分 rFID、gFID、验证 loss 和线性探针；无约束时重建与生成逆向，有约束时该套设置的生成和表示趋势改善，Fig.6 有更大 LlamaGen-XL 比较但不证小 proxy 对所有生成器成立。
- Table 3 同 256 tokens、111M AR 的作者行中，GigaTok S-S rFID/gFID 1.01/4.05，XL-XXL（2.9B tokenizer）0.79/3.15；不把不同 AR 模型、token 预算或 sampling guidance 下的排行榜作单变量因果。Table 2 交换 B-S/S-B 时 gFID 6.56→5.65 而线性 probe 64.5→59.8，decoder 优先不支配所有指标；Table 5–7 层/强度有反侧。Table 4 XXL decoder 在 B size AR 的测量约占 32.4%，在 XXL AR 约 9.9%，不是普遍可忽略成本。实验以 ImageNet 256×256 为主，不证明视频、任意生成器或共享理解的全域增益。
- Books：已有覆盖，[Ch23 按消费者分配信息与容量](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#按消费者分配信息与容量)正文已有“表示容量仍须按三类消费者共同验收”及后续语义/可学邻域、生成回归的不同权衡；此课题提供离散 AR 的同期受限实证，不重写一般原则。
