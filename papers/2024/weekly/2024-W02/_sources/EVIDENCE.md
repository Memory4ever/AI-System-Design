# W02 确版证据与 Books 对照

## Triton 2.2.0：两个确版 wheel

**事件和范围。** [共享 PyPI 实取](../../_sources/PYPI.md#2024-w02)给首件 `2024-01-10T03:11:56.576448Z`（北京 01-10）。[官方工程账](../../_sources/RELEASES_A.md#1-月先行核查)未找到 2.2.0 的 GitHub Release 对象或可读精确 `v2.2.0` ref；[官方发布史](https://github.com/triton-lang/Triton-to-tile-IR/blob/main/RELEASE.md#release-history)也把 12 月切分支和 01-10 PyPI 分开。采用包分发事件，不推首次公开代码时点，不把当前 `release/2.2.x` 当 wheel 的 build provenance。主线准入已实读 [固定 branch 的装饰分流](https://github.com/triton-lang/triton/blob/0e7b97bd47fc4beb21ae960a516cd9a7ae9bc060/python/triton/runtime/jit.py#L693-L700)作交叉；下文以作者实取 wheel 为证。未重跑包索引，未安装、导入或执行 wheel。

| 静态原件（均 CPython 3.11 Linux x86-64） | SHA-256 核对 | 实读定位 |
| --- | --- | --- |
| [2.1.0 PyPI](https://pypi.org/project/triton/2.1.0/#triton-2.1.0-0-cp311-cp311-manylinux2014_x86_64.manylinux_2_17_x86_64.whl) · [官方 wheel](https://files.pythonhosted.org/packages/5c/c1/54fffb2eb13d293d9a429fead3646752ea190de0229bcf3d591ba2481263/triton-2.1.0-0-cp311-cp311-manylinux2014_x86_64.manylinux_2_17_x86_64.whl) | `919b06453f0033ea52c13eaf7833de0e57db3178d23d4e04f9fc71c4f2c32bf8` | `triton/runtime/jit.py` L501–539；`triton/interpreter/interpreter.py` L44–54、L83–122；`triton/interpreter/memory_map.py` L50–83 |
| [2.2.0 PyPI](https://pypi.org/project/triton/2.2.0/#triton-2.2.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl) · [官方 wheel](https://files.pythonhosted.org/packages/bd/ac/3974caaa459bf2c3a244a84be8d17561f631f7d42af370fc311defeca2fb/triton-2.2.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl) | `da58a152bddb62cafa9a857dd2bc1f886dbf9f9c90a2b5da82157cd2b34392b0` | `triton/runtime/jit.py` L693–704；`triton/runtime/interpreter.py` L153–180、L276–277、L317–357、L408–447、L471–515 |

**旧路径为何合理，实际新在哪里。** 2.1.0 并非没有解释器。`jit(interpret=True)` 选择 `GridSelector`/`DebuggerFunction`，通过 PyTorch 的 CUDA tensor 表示指针，使用 `MemoryMap` 读实际 storage；Python 先构造网格 program IDs，打乱顺序后逐个调用源码并切换语言 proxy。它已经允许不走正常 GPU kernel lowering 的源码调试，但所查路径仍创建 CUDA tensor，不是 host-only。2.2.0 所查 wheel 把选择迁到装饰时的 `TRITON_INTERPRET=1`，保同一个普通 `@jit` 声明，改走 runtime `InterpretedFunction`。`GridExecutor` 把 tensor 参数转到 host，替换语言操作，依据最多三轴网格按固定嵌套顺序逐 program 调用，回拷副作用。可用作受支持操作的源级索引/掩码/读写排查，再按实际 GPU 和工具链另测原来的编译路径；这改变的是调试执行的依赖和可观测边界，不改 GPU 内核的交付语义。保 `2+2+2=6` 标准：不将环境开关单独凑分，分差来自可切换的实际 host 调试路径与设备支撑条件变化。旧包反侧后需非作者定点复校，首批准入不代它。

**受影响的失败条件。** 2.2.0 的 masked load/store 读取 host buffer/path，不消费传入的缓存/eviction 参数来模拟 GPU 层；`create_dot` 的 `allow_tf32` 入参不进入 `np.dot` 计算；无 NumPy 映射的 math 明确走 `NotImplementedError`，原子/屏障相应 builder 位置只是注释占位。顺序化和旧包 shuffle 也都不等真 GPU 的 warp 调度、proxy ordering、原子性或共享内存复用；顺序调试未暴露的竞争不能宣告不存在。调试路径要付 CPU 求值、迁移与回拷，不能作 GPU 性能对照或生产失败 fallback；不签所有 dtype、别名、设备、wheel 或架构。当前证据为 ZIP 和静态代码，不给运行结果、数值误差或时延数字。

## Books 判断

`已有覆盖`，owner `INFER-TENSORRT-LLM`。实读 [Ch49 顺序语义与 Parallel Annotation](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#顺序程序拥有语义parallel-annotation-拥有-schedule)的三个数值域及目标 CUDA lowering 另验，以及 [同章 kernel admission](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#kernel-能加速多少先取决于它拥有多少端到端时间)对完整写出、实际 shape/stride、独立 reference 和目标容差的要求。新 wheel 是这一边界的版本反例：顺序调试能解释源级行为，却不能充当独立 oracle 或放行硬件，尤其不能用它替代已存在的 release gate。没有改变本章的长期主张，不提写入。周报中保留旧、新两包确版和局部范围，不用后来的 Triton 文档回写版本。

## Mistral 01-11 严格 API 参数校验

**证据与采用范围。** [严格校验原始发布说明](https://docs.mistral.ai/resources/release-note/2024-01-11-strict-api-parameter-validation) L63–72 以 01-11 官签明示同一类请求的前后差异：未知或不受支持的参数由无提示忽略改为 fail fast，示例诊断为 `Extra inputs are not permitted`。老客户端曾能送出多余参数，但响应成功不能证明它生效；之后同一 payload 可以直接失败，旧 wrapper 也会受影响。 [同日文档纠错](https://docs.mistral.ai/resources/release-notes/2024-01-11-guardrailing-safe-prompt-documentation-fix)明确误载 `safe_mode` 而实际名称为 `safe_prompt`，只作错误参数可见性的具名例子，不是后端改名、另一个功能事件或防护有效性的证据。评分 2+2+2=6；对旧行为/新行为和失败边界定点深入。只采用已说明的请求校验规则，不推实际 HTTP 状态、SDK 不同版本表现、服务端校验实现、版本协商或当日生产运行状态。

**采用条件和代价。** 上层可把 endpoint 与能表达的参数集合一并固定：重要参数无法保真时显式拒绝或使用已验证的原端点，不能为消除错误而静默丢掉用户请求的约束。这是从公告推得的 adapter 设计判断，不声称 Mistral 已按此实现 adapter；升级还要付旧 wrapper 更新、版本映射和回归，未向服务发送请求或复现。输入接受/拒绝与实际执行权限、模型行为分别验。

**实际 Books：已有覆盖。** `PLATFORM-GATEWAY` [Ch62 §入口状态的归属与协议兼容](../../../../../books/part-06-ai-infrastructure/62-gateway.md#入口状态的归属与协议兼容) 已分同 provider 往返与跨 provider，明确目标不支持的字段会丢能力、warning 不代验收、不可降级时拒绝或留在原 provider。01-11 是具体服务契约的历史例，不新增知识段。不把单一请求校验移入工具权限章。

## Mixtral v1 路由分析

**归窗与独立准入。** [01-09 官方 CS 回放](https://web.archive.org/web/20240109050745id_/https://arxiv.org/list/cs/new#item443)定点可见 `arXiv:2401.04088` **New #443**；回放请求后段超时，但目标项已在正常响应内，[原 Daily](../../../01/10/README.md#2-来源覆盖)已验该回放日期、三栏和完整停止位置，作者不把本次点查记为全页重验。此前 [v1 提交](https://arxiv.org/abs/2401.04088v1) `2024-01-08T18:47:34Z` 与 [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2401.04088) `2024-01-09T03:58:46Z` 的公告包络同样落北京 01-09，提交不是公告。 [2023-12-11 官方 Blog](https://mistral.ai/news/mixtral-of-experts/)已披露 Top-2 / 8 专家及权重；本项只收论文的具名分层分析，不迁权重、架构或日报 Mixtral 量化对照。2+2+2=6，独立准入已核 §5 相关图表，按决定入选的设计反证定点深入。

**测到的对象。** [v1 §5 Figure 7/8、Table 5](https://arxiv.org/html/2401.04088v1#S5)把 The Pile 验证子集里同主题的专家边际频率、个例 token 的可视化和相邻 token 选专家的重合率放在不同量尺。表 5 的 `First choice` 是相邻两 token 的首选 ID 相同；`First or second choice` 是两者的 Top-2 专家集合有交集，不要求两位都相同或同序。首选重复在层 0 为 13.6–14.9%，接近 8 选 1 独立均匀的 12.5%；层 15/31 的实际行合计范围为 19.7–28.4%。Top-2 参考是独立均匀且每 token 不放回选两个：至少一重合的概率为 `1 − (6/8)(5/7) ≈ 46.4%`，不是测得控制组。单看总体边际非均匀性也可能抬高重合率；论文不以分层、保持观测边际的独立打乱来分离这类解释。Figure 8 只是个例，弱题域分离不等于不存在任何专家专门化；相邻重合也不证明域标签因果。

**可用结论与费用。** 对这批模型/语料/层，可用来解释为什么经验路由连续性不应被写成全局常数，是否利用它须比较实际驻留、缓存失配与跨设备争用；同一相邻重合既可能有重用机会，也可能集中热点。正文未隔离它对 EP 负载、命中率或时延的因果作用；不能用活跃参数/重合率推出服务净速。只读论文中的路由测量、反侧和条件，没有执行模型、路由 trace 或 EP/缓存实测。

**实际 Books：已有覆盖。** `MODEL-MOE` [Ch21 §Router 连续性必须与 Expert Residency 共同设计](../../../../../books/part-02-model/21-moe.md#router-连续性必须与-expert-residency-共同设计)已限定时间连续性、负载均衡及拓扑驻留，明确不外推通用 locality 系数；[Ch54 §MoE Expert Staging](../../../../../books/part-05-inference-system/54-gpu-memory.md#moe-expert-staging-可以消费时序与跨层激活相关性)把相关性限定为预取线索，不改变 router，命中率也须与等待、搬运和开销对照。表 5 作为分层历史实证留下，不改已有论点。
