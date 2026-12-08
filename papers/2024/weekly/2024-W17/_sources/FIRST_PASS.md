# 2024-W17 作者首批准入

本周由 Carver 撰写。2024-04-28（周日）汇编，来源窗是北京时间 04-21 ～ 04-27，首尾含；复用对应七日报，不重抓日频、不移动候选。以下四项已送独立协调方；此处记录作者申请，不是通过回执或正式候选表。只定位 W17，暂未改 Books。

| 申请 | 窗口与第一手证据 | 拟采用与反侧 |
| --- | --- | --- |
| vLLM v0.4.1；2+2+2=6，标准 | [Release](https://github.com/vllm-project/vllm/releases/tag/v0.4.1) HTML `2024-04-24T02:28:08Z` → BJT 04-24；[确版调度器 L772–821](https://github.com/vllm-project/vllm/blob/v0.4.1/vllm/core/scheduler.py#L772-L821)、[CLI L415–419](https://github.com/vllm-project/vllm/blob/v0.4.1/vllm/engine/arg_utils.py#L415-L419)。旧版同文件只有旧 `_schedule`。 | 选择启用后运行队列先占预算；没有抢占/换出才尝试 swap-in，再让新 prefill 使用剩余 token/sequence 预算。以具体排队及预算边界为差额，不说默认、不说尾延迟必下降、不把同版 FP8/推测解码合成同一机制。 |
| PyTorch 2.3.0；3+2+2=7，深入 | [Release](https://github.com/pytorch/pytorch/releases/tag/v2.3.0) HTML `2024-04-24T16:12:17Z` → BJT 04-25；[官博](https://pytorch.org/blog/pytorch2-3/)标 04-24（当前未确其时区时刻），[torch 首包](../../_sources/PYPI.md#2024-w17)是 BJT 04-24；都在本周。 | 只收 Beta 自定义 Triton kernel 的执行副作用表示。[确版 L620–638](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/_higher_order_ops/triton_kernel_wrap.py#L620-L638)分析失败保守视 Tensor 输入全可变；[L754–767](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/_higher_order_ops/triton_kernel_wrap.py#L754-L767)保 stride 克隆路径反证无条件零拷贝。未运行，不承诺所有 kernel 无 graph break。 |
| DeepSpeed v0.14.2；同族正确性差额，定点深入，不重评分 | [Release](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.2) HTML `2024-04-23T23:25:20Z` → BJT 04-24；[#5411 diff](https://github.com/deepspeedai/DeepSpeed/pull/5411.diff)。 | fused FP16 optimizer 先记录扁平梯度中应排除的 TP 副本区间，再用于 norm，不把它当 ZeRO-3、或断言收敛收益。反侧须看参数组、专家分支与 mask 何时重用。 |
| Transformers v4.40.1；EOS 正确性差额，定点深入 | [Release](https://github.com/huggingface/transformers/releases/tag/v4.40.1)对象 `2024-04-23T22:01:20Z` → BJT 04-24；[v4.40.0 L147–150](https://github.com/huggingface/transformers/blob/v4.40.0/src/transformers/generation/stopping_criteria.py#L147-L150)与[v4.40.1 L147–160](https://github.com/huggingface/transformers/blob/v4.40.1/src/transformers/generation/stopping_criteria.py#L147-L160)。 | MPS 后端才对末 token 与多个结束 ID 比较后对 EOS 维归并；非 MPS 保持 `torch.isin`。不改变调用方 EOS 集合，不称 Llama 3 新协议或所有生成路径复现。 |

代表排除：Prime 04-23 [官博](https://www.primeintellect.ai/blog/our-approach-to-distributed-training)是既有 DiLoCo/DiPaCo 等方法的比较与自己公开路线，未展示当日新运行制品。首批对 KServe 只计划保 Ray/Pydantic 支持边界；读完整 Release 与 #3612 后对此改判，见下方补充准入。Phi-3、SnapKV、Qwen1.5-110B 已各日报审阅，不重表。Sakana [EvoSDXL-JP](https://sakana.ai/evosdxl-jp/) 实见两段合并与 40/4 步对照，尚未把有新权重或跨任务结果直接当成工程机制；待核同期模型卡与对照。

## 补充准入申请

| 申请 | 精确证据 | 反侧 |
| --- | --- | --- |
| KServe v0.12.1；同族正确性差额，定点深入，不重评分 | [Release](https://github.com/kserve/kserve/releases/tag/v0.12.1)对象 `2024-04-23T12:20:26Z` → BJT 04-23，包首件 BJT 04-21。实读 [#3612 diff](https://github.com/kserve/kserve/pull/3612.diff)：同名 volume、mount 或 sidecar 已存在不再 append；测试同样的 Pod 输入下比较含 transformer 的一次注入与两次注入。 | 同名 mount 未验证路径相等，不是任意初始状态修复或多 webhook 顺序无关；不重报早期 Modelcar 交付，不把 Ray/Pydantic 支持当新控制面。 |
| Ray 2.12.0；同族正确性差额，定点深入，不重评分 | [Release](https://github.com/ray-project/ray/releases/tag/ray-2.12.0)对象 `2024-04-25T21:50:42Z` → BJT 04-26。实读 [#44569 diff](https://github.com/ray-project/ray/pull/44569.diff)：可用 FSDP 且 Lightning `>=2.0,<2.1` 才由 Ray 强制把模型 state dict 汇到 rank 0 CPU；较新版本委托 Lightning 基类。 | 发布说明简写 `>2.1`，实际 2.1.0 已走基类；不声称新版默认 sharded、恢复状态等价或全链路 CPU 峰值下降。Serve 日志与 Data 日志不扩为调度机制。 |
| EvoSDXL-JP；2+2+1=5，标准 | [04-22 官页](https://sakana.ai/evosdxl-jp/)与[原表](https://sakana.ai/assets/evosdxl-jp/results.png)实读：第 6 行组合 1+2+3+4，第 7 行另合入 4 步 SDXL-Lightning（第 5 行）。第 5→7 行同为 4 步，FID 42.56→15.88，HPS 21.62→28.85；第 6 行 40 步 FID 13.51、HPS 27.19。 | 仅拟收已有演化合并法跨扩散模型的具名对照差额；[三月精确 v1](https://arxiv.org/html/2403.13187v1) §4 是 LLM/VLM，不重评分方法首发。04-22 [固定仓](https://huggingface.co/SakanaAI/EvoSDXL-JP-v1/tree/fa559b161e2842a6a2d96a233618361d26fc6b77)有重建入口；04-20 初始提交不证当时已公开，勿称整权重首传。步数减少非测得测速；同 4 步仍非同模型单变量，FID 对 40 步 Base 反而变差。 |

## 实际独立回执

作者先送工程首批四项和补充两项；主协调之后实读六件并通过局部准入：vLLM 6 分、显式启用且保抢占/换出与余额路径；PyTorch 7 分、失败视 Tensor 为可能可变且 CompositeExplicitAutograd 克隆真实发生、与 Ch49 对照；DeepSpeed、Transformers、KServe、Ray 均按同家族重要修订不重评分，分别仅收非专家 TP mask 与独立专家 norm、MPS EOS、同名查重不是交错幂等，以及 Lightning 2.1 已委托基类。作者据此写入确版属实边界；独立准入不是整周终验。

主协调另读 Sakana 04-22 官页 L28–37，与 W12 同核方法去重，核准两次合并与扩散质量/步数局部比较，改判为同家族重要修订、不重复评分、仅报告。上面的 5 分是作者初拟，不是结果；保同为 4 步不是单变量、40→4 非 wall-clock。该回执发生在工程六项之后。
