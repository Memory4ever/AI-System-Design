# W16 逐源差额记录

北京时间 2025-04-13～04-19（UTC 自 04-12 16:00 含至 04-19 16:00 不含）。这是新周材料的工作记录，不覆盖七份已有 Daily；[START](START.md)保留原停点，[FIRST_BATCH](FIRST_BATCH.md#实际首批准入)保留实际独立校准。

## 日级窗口与原停止位置

| 来源日 | Daily（均为完成，§6 原签收） | 可独立复用及保留项 |
| --- | --- | --- |
| 04-13 | [04-14](../../../04/14/README.md#6-复核)，主线程非作者 | 正常 CS 榜相邻页及同 SHA；Google/FAIR/Z.ai/ERNIE/MiniMax 带日记录不完整；Skywork 需当初配置与同预算反馈开闭。 |
| 04-14 | [04-15](../../../04/15/README.md#6-复核)，主会话与 Harvey | GLM-4-0414 与 vLLM 0.8.4 注意力正确性已独立验收；仅库安装架构和未处理的具体后端变化是新线索。Moonshot/ERNIE 限流不换路线。 |
| 04-15 | [04-16](../../../04/16/README.md#6-复核)，主会话 | Preparedness v2 的版本治理已签；Seedream 的 04-15 原卡与后出技术稿不等，Kimi-VL Base 401 停点继承。 |
| 04-16 | [04-17](../../../04/17/README.md#6-复核)，主线程 | OpenAI 三篇有 RSS 预告，但缺对应文档各自在右界前的可读同文；Locate 3D 需有日期的同一原件，具名仓限流沿原停点。 |
| 04-17 | [04-18](../../../04/18/README.md#6-复核)，Harvey | Codex CLI 首包已独立处置；FAIR 合发正文不能给子项原件定日，FLIP 早稿需公开同核原件；FourierNAT v2 表/图矛盾须勘误或原运行记录。 |
| 04-18 | [04-19](../../../04/19/README.md#6-复核)，主线程、Zeno、Feynman | MIRAS、PerceptionLM/Encoder 及独立对读已有；AdaVid 需同期 `ca348da` 可见性，LG 缺 67 条对应原页，多分类缺页需目标日公告块；#74/#108 验证停止。 |
| 04-19 | [04-20](../../../04/20/README.md#6-复核)，Mencius | 周末原榜无常规公告，无 Catchup。各机构精确历史原件仍分来源隔离。 |

混元及明确保护项全程停查，不持结果充当零候选。必要历史档以含当日字段的一手目录或具名同期正文恢复，不能用相邻列表或后来的材料偷换。

## 周源与触发：实际检查

- [Mistral News](https://mistral.ai/news/)实读 04-09 评估案例 → 05-07 Medium；[Ai2 Papers](https://allenai.org/papers)为精选/筛选页，按[有日期的 Latest Research 73–81](https://allenai.org/research?o=72)定位 04-09 OLMoTrace → 04-15 DataDecide → 04-28 Atlantes，DataDecide 原公告与 v1 分开。
- [BFL Research](https://bfl.ai/research)目录末端到 05-29 Kontext，不能声称本窗零历史研究；[PI 首页](https://www.pi.website/) 02-26 HiRobot 与 04-22 π0.5 相邻；[World Labs](https://worldlabs.ai/blog) 2024-12-02 与 2025-09-16 相邻。
- [SSI Updates](https://ssi.inc/updates)最早列 07-03，缺同期技术档；[Reflection Blog](https://reflection.ai/blog)与 [Newsroom](https://reflection.ai/newsroom)当前页缺同期技术列表；[AMI](https://amilabs.xyz/updates) 2026-03-10 官方启动晚于窗；[Thinking Machines](https://thinkingmachines.ai/blog/)最早技术帖在 09-10。
- [Prime Blog](https://www.primeintellect.ai/blog)历史尾段 02-28 → 04-15 → 04-28，05-11 为成品；[Sakana](https://sakana.ai/blog/)原日期列表及 04-08 原稿窗外；只查公开技术公告边界，不重启 AI for Science。
- [Recursive 主页](https://www.recursive.com/)路由到 [Updates](https://recursive.com/updates)；[EverMind 主页](https://evermind.ai/)和[研究汇总](https://evermind.ai/ai-info-page)只见晚出技术面，不作本窗历史无命中。[Mind Lab 清单入口](https://macaron.im/mindlab)重定向到官网，[Publications](https://www.mindlab.im/publications)与 [Updates](https://www.mindlab.im/zh/updates)分开；后者最早官方介绍 2025-12-01。[Sand.ai](https://github.com/SandAI-org/MAGI-1) 与 [MagiAttention](https://github.com/SandAI-org/MagiAttention/blob/main/docs/source/blog/magi_attn.md)均为 04-21。[METR Research](https://metr.org/research/)及[04-16 初评](https://metr.org/evaluations/openai-o3-report/)限公开日期、早期 checkpoint 与测评人口。七份 Daily 正文及 `_sources` 按 `METR / metr.org / HCAST / RE-Bench / time horizon` 查无同件；再对照 [04-16 Daily](../../../04/16/README.md) 的 Preparedness 流程和 [04-17 Daily](../../../04/17/README.md) 的模型家族外部停点。前者不处理本测量人口，后者没有该结论。两家时钟独立，不复述风险任务。
- PyPI 官方项目 JSON：在给定 UTC 半开区间按每个 artifact `upload_time_iso_8601` 过滤。命中 DeepSpeed 0.16.6/7、Megatron-Core rc3、vLLM 0.8.4、SGLang post1、Transformers 4.51.3、JAX 0.6.0、TensorRT-LLM 两版。torch/verl/triton/flashinfer-python/nvidia-nccl-cu12/kserve/ray/mcp/lm-eval 未命中包上传，不等于主线或 RC 零变化。
- GitHub 确版锚点：[PyTorch 2.7.0](https://github.com/pytorch/pytorch/releases/tag/v2.7.0)公开 04-23 UTC，标签活动不是本窗正式版；[verl v0.3.0.post1](https://github.com/verl-project/verl/releases/tag/v0.3.0.post1) 04-02，[Triton v3.3](https://github.com/triton-lang/triton/releases/tag/v3.3.0) 04-09，[FlashInfer 0.2.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.5) 04-04；[NCCL 2.26.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.26.2-1) 03-12 与 [2.26.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.26.3-1) 04-22；[KServe 0.15.0](https://github.com/kserve/kserve/releases/tag/v0.15.0) 03-31 → [0.15.1](https://github.com/kserve/kserve/releases/tag/v0.15.1) 05-15，[Ray 2.44.1](https://github.com/ray-project/ray/releases/tag/ray-2.44.1) 03-27 → [2.45.0](https://github.com/ray-project/ray/releases/tag/ray-2.45.0) 04-29；[MCP 2025-03-26](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-03-26)与 [Python SDK 1.6.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.6.0) 03-27。只以这些面为界，未把包缺失写成发行全覆盖。
- 触发边界：[Gateway 0.3.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.3.0) 04-02 UTC；[A2A](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/)初发 04-09，窗外；[MLPerf Inference 5.0](https://mlcommons.org/2025/04/llm-inference-v5/) 04-02，[NSDI 正式论文公开](https://www.usenix.org/conference/nsdi25/technical-sessions) 04-28，均不能把整批拿进本周。OpenReview 仅复用已验日级具名触发，不重试验证限制。

## 新确版差额与第二批判断

以下先记录作者定点筛选；与上一轮四项不同。[第二批实际独立准入](#第二批实际独立准入)单独留痕，准入后才据此完成正文标准审阅。

| 事件 | 确版差额与为何值得审 |
| --- | --- |
| [Megatron Core v0.12.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/v0.12.0rc3)，北京 04-16 | 比 [rc2](https://pypi.org/pypi/megatron-core/0.12.0rc2/json) 与 [rc3](https://pypi.org/pypi/megatron-core/0.12.0rc3/json) 的 cp310 aarch64 wheel，SHA-256 依次为 `0a7d888a284d1622fb73c8f5ecd2e6987eed24402cf12ff6536d1229e71cea47`、`75dd73d54c46626ef08f5ced62f5ff6e81323623e0b400a976fff3e53f0b73e0`；`megatron/core/` 的 Python 文件 6 条差分。[RC3 controller L337–352](https://github.com/NVIDIA/Megatron-LM/blob/v0.12.0rc3/megatron/core/inference/text_generation_controllers/text_generation_controller.py#L337)里先给刚生成的 token 更新序列长度，**活跃位**要求非终止 token **且**低于该请求的最大序列长，结束位是其反面。不由调用 `update_requests` 或拿到 finished ID 推论资源回收完成，也不引申 FSDP/五月 stable。 |
| [Transformers v4.51.3](https://github.com/huggingface/transformers/releases/tag/v4.51.3)，北京 04-14 | 4.51.2/4.51.3 官方 wheel SHA-256 `5cb8259098b75ff4b5dd04533a318f7c4750d5307d9617e6d0593526432c404d`、`fd3279633ceb2b777013234bbf0b4f5c2d23c4626b05497691f00cfda55e8a83`；Python 13 条差分。[#37388](https://github.com/huggingface/transformers/pull/37388.diff)定位 `configuration_auto`、`modeling_auto` 相应 `glm4` 映射与 `models/glm4` 实体。建议只记从包内 AutoClass 可识别到 CausalLM 等类的兼容差额，模型发布本身仍在 04-15 Daily；不从映射推 checkpoint 质量、所有版本互通或生产稳定。 |
| [JAX 0.6.0](https://docs.jax.dev/en/latest/changelog.html#jax-0-6-0-april-16-2025)，确版北京 04-17 | 文档标题日期 04-16，PyPI `04-17T00:00:18.542043Z`，[GitHub Release](https://github.com/jax-ml/jax/releases/tag/jax-v0.6.0) `04-17T00:04:02Z`。[#27873 diff](https://github.com/jax-ml/jax/pull/27873.diff) 返回直接 jit/pmap callable，在目标对象类型装 `trace/lower`，修以前包装后静默忽略外层的行为；适合作 AOT 与 wrapper 顺序的正确性反证。不是一般 JAX 性能加速。 |
| [TensorRT-LLM v0.19.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.19.0rc0)，RC GitHub 北京 04-19 | [PyPI](https://pypi.org/pypi/tensorrt-llm/0.19.0rc0/json) `04-16T05:47:19.818991Z`，官方 Release `04-18T23:19:45Z`；不按包名称推同二进制能力。[v0.18.2 header](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.18.2/cpp/include/tensorrt_llm/executor/executor.h#L193)已有请求级 `OutputConfig` 嵌套类与 `gatherContext`；[RC header](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.19.0rc0/cpp/include/tensorrt_llm/executor/executor.h#L1437)仍保留请求级输出并增加 executor 层声明。[#3374](https://github.com/NVIDIA/TensorRT-LLM/pull/3374.diff)由一个公共拷贝游标改为两组；[RC 确版实现](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.19.0rc0/cpp/tensorrt_llm/batch_manager/utils/inflightBatchingUtils.cpp#L127)按每项输出的 `gatherContext` 选游标并核最终尺寸。只申报这项接口/消费差额，不把已有布尔开关或附加输出算作首创。 |
| [TensorRT-LLM 0.18.2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.18.2)，北京 04-16 | `04-16T06:47:32Z` release，PyPI `04-16T09:38:46.541148Z`；只记维护者发布安全修补，未给可单列的长期防御设计。排除机制候选，不调查利用细节、不与 RC 混。 |

### 第二批实际独立准入

2026-12-08（北京）主协调分两条消息校准，先为四项确版/patch，后为 METR。五项均按原评分送标准审阅；作者随后回读并落实到周报 §3–4，未据准入替代终验。

- Megatron RC3：只取 controller L337–352 的计数与活跃位，不拿 finished ID 证明资源清理完成。
- Transformers：#37388 `glm4` 的 AutoConfig 和 CausalLM/sequence/token classes 实际映射与实现，分开已验的模型发布。
- JAX：`functools.wraps` 复制实例属性导致旧 AOT 入口绕过外层；新类型级入口与确版测试限定此现象，不推广到全部 wrapping/接口。
- TensorRT-LLM RC0：L127–211 的声明检查、两个游标及最终首维检查；0.18.2 已有 nested 声明，同名 RC 的 PyPI 日期不证明二进制兑现。
- [METR 原初评](https://metr.org/evaluations/openai-o3-report/) L27–35：04-16 公开、正式发布前三周获得 earlier checkpoints、更新题集不能直接与旧结果比较。只收评估对象/人口的有效性，不采任务或效果数字，不给 OpenAI 同文补日期，已验 Daily 不扩范围。

## 旧稿论文的具名划界

用 `git show 2040758:papers/2025/weekly/2025-W16/README.md` 提取安全主题的具名 ID，与七份正文和对应 `_sources` 对账。AlayaDB、InternVL3、ReZero、Fluid-guided WAIT、Minimalist、Seedream、ReTool、DFloat11、BrowseComp、FramePack、Conflicting RAG、EEF、Nemotron-CLIMB、Generate but Verify、Sleep-time Compute、MIRAS、PerceptionLM/Encoder 等的命中先按其实际正文或原停点判去重，不用旧评价覆盖。未复制攻击或受保护方向。

用 `https://api.datacite.org/dois/10.48550/arxiv.<id>` 与 `python3 -B scripts/arxiv_publication_date.py - --arxiv-id ID` 核未命中项；这是 arXiv 公告判日，不等作者稿最早公开。DataDecide 作者 04-15 发布与 04-16 BJT arXiv 公告分开。日期/内容复查组合如下：

| 切片 | 实得记录 |
| --- | --- |
| 04-15 BJT | `2504.10337` Heimdall、`2504.10449` M1、`2504.10462` SAIL、`2504.10481` xVerify；同日 DataCite 上界 UTC 03:47:54～03:51:22，已读 exact-v1 题摘；选读器成本、固定生成时钟、无 ViT 对照、等价判断四条压力分别留作待校准线索。 |
| 04-16 BJT | `2504.10766` Layer-wise Gradients；定位层梯度谱可作为受限质量代理，不作跨族因果真值。 `2504.10903` survey 只分类既有短/小/快方法，排除新设计。 `2504.11455` SimpleAR 摘要能支持课程实证线索，但泛组合/榜单不足，须具体消融再决定。 |
| 04-17 BJT | `2504.12285` BitNet 2B4T，DataCite 注册 `04-17T02:07:00Z`，与本窗 Thursday CS New 一致。另查[模型库提交史](https://huggingface.co/microsoft/bitnet-b1.58-2B-4T/commits/main)：`9ff478e2487b27ac490680079ebee14890bca22d` 的时钟 `04-14T15:25:08Z`，`24edd43d41aa1b39f016f38a55fcdadde1131a8f` 为 `04-15T07:11:50Z`；[初版 tree](https://huggingface.co/api/models/microsoft/bitnet-b1.58-2B-4T/tree/9ff478e2487b27ac490680079ebee14890bca22d)和[更新 tree](https://huggingface.co/api/models/microsoft/bitnet-b1.58-2B-4T/tree/24edd43d41aa1b39f016f38a55fcdadde1131a8f)列出同名 `model.safetensors`，不同 LFS OID 和字节数（`4fdcb809…df7` / 1,835,292,112；`8143ae11…75b` / 1,178,623,988）。不下载大权重；提交时间不证明当时公开可下，也不能用字节差倒推算法。三元机制早于本窗，准入候选只限报告 v1 的实物与对照。 |
| 04-18 BJT：WorldMem | `2504.12369` 原下界 04-17 00:00Z、上界 04-18 01:44:13Z，不由区间猜日。重解析 [Thursday CS New](https://web.archive.org/web/20250417040455id_/https://arxiv.org/list/cs/new)（SHA-256 `20c95a4d05235b82b95d52080ad6895e93e028dd7f0ca419a06b0b326e756ee8`）未含该 ID；[Friday CS New](https://web.archive.org/web/20250418051633id_/https://arxiv.org/list/cs/new)（`eaecd4ddc3640c26be66910335057845ee19dda9d93a77151bb74c61bd3c7338`）有同 ID，归 Friday New 402 条；同页也含 InstructRAG 和 Antidistillation。只定位具名 arXiv 公告，仍不等作者更早公开。 |
| 04-18 BJT | `2504.13032` InstructRAG 与 `2504.13146` Antidistillation 的 arXiv 同日界已闭；后者不读对抗做法、不送复现。前者的[作者、题名和机制](https://arxiv.org/abs/2504.13032v1)不同于 [2024 同名论文](https://openreview.net/pdf?id=EY45IFgVC5)：本件是历史指令路径图，后者是文本证据去噪。SIGIR 接收不提供早于本公告的公开钟点。 |
| 窗外 | `2504.13471` 04-21；`2504.14350`, `2504.14519`, `2504.14772` 04-22；`2504.15303`, `2504.16112`, `2504.21015` 区间整体晚于本周。无候选移动。 |

只有同期可合法读的精确原件才恢复日级外部缺口。不将后续筛选写作终态。

## 主线定点补查

使用 GitHub 官方 PR Search，按 `repo:<project> is:pr merged:2025-04-12..2025-04-20 <topic> in:title` 查各相关主题，再将实得 merged_at 对到北京窗口。各成功查询 `incomplete_results=false`，下列查询不代表整库。

| 来源 | 实际止点与处置 |
| --- | --- |
| PyTorch / vLLM | `shard` / `scheduler` 两个题名切片分别 0；不当主线零变化。vLLM v0.8.4 注意力只复用 [04-15 Daily](../../../04/15/README.md#vllm-v084)。另在[确版 release](https://github.com/vllm-project/vllm/releases/tag/v0.8.4)对照三项：[#13790](https://github.com/vllm-project/vllm/pull/13790.diff)和[确版 `serial_utils.py`](https://github.com/vllm-project/vllm/blob/v0.8.4/vllm/v1/serial_utils.py#L76)只采 V1 CPU 数组 formatter 路径。标量或低于 512 字节内联，其余以辅助缓冲下标表示；非连续数组先 `tobytes()`，所以连编码本身也不是无条件零拷贝，不宣称 transport/GPU 传输零拷贝。对既有版本家族只作定点工程补充，不增候选。 [#16168](https://github.com/vllm-project/vllm/pull/16168.diff)是按 KV 预算估长度后的报错提示，非配置自动生效。 [#16331](https://github.com/vllm-project/vllm/pull/16331.diff)是模型相关 embedding `dimensions` 兼容；普通模型拒绝显式改变维度。两项均不入候选、不并入注意力机制。 |
| verl | `rollout` 两条。[#960](https://github.com/verl-project/verl/pull/960.diff)把 swap_space 传到既有引擎；null 表示默认，不是新 offload 策略。#1088 是 sglang rollout 的 CI 项；均不单列。 |
| Triton | `pipeline` 一条 [#6437 AttrHelper](https://github.com/triton-lang/triton/pull/6437.diff)，结构是属性/测试迁移；未从中取得新的 pipeline 执行约束。 |
| FlashInfer | `attention` 一条 [#1007](https://github.com/flashinfer-ai/flashinfer/pull/1007.diff)，`2025-04-15T16:30:43Z`即北京 04-16 合入。`single_decode_with_kv_cache` 默认仍回 attention output，显式 `return_lse=True` 才增加一个 LSE 返回项；已有 batch 侧测试也迁到 opt-in 调用。静态核 Python/C++ 可选输出路径，不把 API 可观察性迁移写成新 LSE 计算、首创或内核收益；仅报告兼容差额，不立新机制。 |
| KServe | `inference` 一条 [#4325](https://github.com/kserve/kserve/pull/4325.diff)，`2025-04-18T22:18:08Z`即北京 04-19。`LoggerSpec` 的 `metadataAnnotations` 是 `omitempty` 的可选列表，controller 在非 nil 才转发，worker 只有收集结果非空才添加该标注字段。结论只限这项新增字段的显式选择和默认不附带，不等全部日志默认关闭、权限证明或稳定版发布。只报告隐私边界，不看敏感内容或攻击路径。 |
| Ray | `serve` 官方搜索 HTTP 403 限流，不换 route 重试。相邻 release 和 PyPI 已核，未验证当窗主线；若取得该切片合法的可读原结果或具名合并记录，定点查。 |
| MCP | 协议 repo 仅 #359 Java SDK 文档、#335 FAQ、#332 示例引用；Python SDK `transport` 切片零。不把文档/示例增量当 permission/协议实义变化。 |

## 具名增量的后续筛选

本表为作者定稿处置，不再把旧稿的具名线索当成待决队列。2026-12-08（北京）主协调（非作者）实读 exact-v1，纠正 M1 的题集/时间和 xVerify 的样本口径，并回读 WorldMem、SAIL、InstructRAG、Heimdall、Layer-wise 的下列关键对照。作者据此保留前三项的窄设计差额，其他逐条关闭；该轮反馈不是周报终验。七日 Daily 正文和对应 Markdown 记录按题名与 ID 定点去重，未重扫外围来源。

| 当窗材料 | 最终处置与依据 |
| --- | --- |
| [WorldMem v1](https://arxiv.org/html/2504.12369v1)，04-18 | **入选。** §§3.3–3.4 把全库留存和每次读入分开，用位姿和时间找旧帧；Table 5 给随机抽取对照，§6.2/Table 7 的 Minecraft 受控比较中 8→16 帧反而退步。§6.1 明示库本身仍线性增长，遮挡可破坏检索。不把生成旧画面当真实状态。[作者项目页](https://xizaoqu.github.io/worldmem/)不替 arXiv 提前定日。 |
| [M1 v1](https://arxiv.org/html/2504.10449v1)，04-15 | **不入选。** §4.3 Fig. 3 正文称 AIME24、图注称 AIME25，不作为已确定同一题集。右图按 `8K ÷ 各模型峰值吞吐 × 样本数` 换算（L184–187），不是固定实测墙钟或端到端延迟。§4.2 的独立吞吐测试可保为作者局部测量，但只有两个已训练工件的架构/配方与实现比较，不能闭合「既有任务同时间换成更多样本」的生产选择。原拟准入理由撤销。 |
| [SAIL v1](https://arxiv.org/html/2504.10462v1)，04-15 | **入选。** §4.3.1 的数据扩展对照共享语言架构/初始化与输入 token 数、两边全参可训，模块侧 SigLIP-SO 此前已经昂贵预训；32M 与 512M 图文对的相对次序不能读成等生命周期预算。Table 6 保留空间和知识分项的不同方向；不宣称新 attention 或 PE。 |
| [InstructRAG v1](https://arxiv.org/html/2504.13032v1)，04-18 | **入选。** 独立于 2024 同名去噪工作。§5.2 Table 5 的无图对照改为直接检索整条原历史路径，和去 RL-Agent、去 ML-Agent 是三个不同对照；只采 HotpotQA 上的可组合路径设计。Table 6/7 同任务选参、时延和训练成本不同，不推通用规划。 |
| [BitNet 2B4T v1](https://arxiv.org/html/2504.12285v1)，04-17 | **不入选。** 保留本窗原生 2B/4T 技术报告的存在性及历史工件记录；§4.2 Table 2 比的是另一规模/配方的 Qwen2.5 1.5B BF16 和其 INT4 PTQ，BitNet 的 activation 精度也不同，所列内存排除 embedding。相比旧三元训练和 CPU 推理路径，没有匹配基线把本版优势归因到新的机制或足以支持部署替换的运行成本；不由历史 LFS 提交时钟宣布当时下载。 |
| [SimpleAR v1](https://arxiv.org/html/2504.11455v1)，04-16 | **不入选。** §4.3 Table 4 是特定奖励模型的局部差额且正文百分点写法与表不一致；Table 5 vLLM 是打包后的同机工程结果，不能归因到某个新训练或推理机制。 |
| [Heimdall v1](https://arxiv.org/html/2504.10337v1)，04-15 | **不入选。** §4.3 Fig. 4 分开生成样本数与单解验证重复次数；只固定样本数比较不同验解会增加推理账，且数组采样重用与 v1 文/式 M/N 混用不支持可执行的等总费用切换界线。按等价最终答案分组上的 AIME 小样本不支持证明任务或广义验解替换。 |
| [xVerify v1](https://arxiv.org/html/2504.10481v1)，04-15 | **不入选，理由已改。** §4.1.2 L144 的 5,366 是增强前；数据增强段 L157 明示 6,468，附录 B.1.3 复核增强后数字，并无矛盾。VAR 的人工监督与留出数据可用作客观等价判分工具材料；§5 Tables 1–2 汇总了含合成格式变化的混合题型，部分基线不覆盖所有题型，不能分离增强本身或确认在哪个同口径场景可替换规则/独立真值。[Ch66 的正确性 sensor](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值)已分开打分器与真值；本件不改变选型或验收门，不以修正前的计数为排除理由。 |
| [Layer-wise Gradients v1](https://arxiv.org/html/2504.10766v1)，04-16 | **不入选。** §4.2.2–4.2.3/Figs. 2–3 的同族相对差可作诊断，部分受测族保留差向但曲线基线不同；现有 quality labels 与谱的关联没有用独立下游结果验证谱筛选会改变训练选择，不采用跨族阈值、因果结论或新数据门。 |
| vLLM #13790、FlashInfer #1007、KServe #4325 | 单独实核见上一节。按主协调限定，三条保 CPU formatter、opt-in 兼容和显式字段默认的局部结论，不另立机制候选，不重列 Daily 或把主线合并写成正式版交付。 |
