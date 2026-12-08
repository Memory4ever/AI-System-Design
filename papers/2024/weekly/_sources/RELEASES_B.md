# 2024 Weekly 工程周源 B：GitHub Release 证据

范围：`SRC-FLASHINFER`、`SRC-NCCL`、`SRC-HF-TRANSFORMERS`、`SRC-KSERVE`、`SRC-RAY`、`SRC-MCP`。这是第一轮周源交接，不是候选或周报验收。与[主协调的 PyPI 日历](PYPI.md)分工：这里只记 GitHub Release、官方公布或具名旧入口，不复抓包时钟。没有查 Daily、Catchup 或无触发的按需源。

## 口径和实际分页

- [GitHub REST 的 List releases](https://docs.github.com/en/rest/releases/releases#list-releases)只列 Release 记录，不列普通 Git tag。对下表 repo 用 `GET https://api.github.com/repos/{owner}/{repo}/releases?per_page=100&page=N`，2026-12-08 北京时间约 13:10–13:11（HTTP Date `05:10:01Z` 至 `05:11:17Z`），按响应 `Link: rel="next"` 连续读至无下一页。逐 release ID 去重、排除 draft，保留实际公开的 prerelease。没有按页位置或 `created_at` 推断年份；body 的筛选限主题，不读窗外发布正文。
- 以 `published_at` 转北京时间自然日；这只是 GitHub Release 时钟，不替代 tag/commit、版本标题、变更合并、官方博客、可下载包的时钟。`2024-W01` 至 `W52` 的连续覆盖窗为 2023-12-31 至 2024-12-28；日历 2024-12-29～31 归 2025-W01，不截断周窗。为查两端读取 2023-12-31～2024-12-31 北京时间；三天尾段及 2023-12-31 在这些列表未见 Release 记录。

| 来源（官方入口） | 实读 API 页、每页返回条数；当窗 Release 记录 | 边界与停止点 |
| --- | --- | --- |
| [FlashInfer](https://github.com/flashinfer-ai/flashinfer/releases) | 1–4：100/100/100/91；18 条在第 4 页 | 无 next。最低 `v0.0.1`，下一日历年首条 `v0.2.0.post2` `2025-01-31T19:49:18Z`（北京 02-01）；不证明此前无代码。 |
| [NCCL](https://github.com/NVIDIA/nccl/releases) | 第 1 页 20；0 条**仅指该列表** | 无 next，最低 `v2.28.3-1` `2025-10-06T16:21:34Z`；不是 2024 零事件。具名旧版本恢复另见 [NCCL 停点](#nccl-旧档与受阻)。 |
| [Transformers](https://github.com/huggingface/transformers/releases) | 1–3：100/100/89；38 条在第 2 页 | 无 next。窗前邻接 `v4.36.2` `2023-12-18T18:44:02Z`；下一年首条 `v4.48.0` `2025-01-10T12:14:21Z`。 |
| [KServe](https://github.com/kserve/kserve/releases) | 第 1 页 64；11 条 | 无 next。窗前 `v0.12.0-rc0` `2023-12-24T19:14:23Z`（北京 12-25）；下一年首条 `v0.15.0-rc0` `2025-01-27T21:59:47Z`（北京 01-28），非稳定版。 |
| [Ray](https://github.com/ray-project/ray/releases) | 1–2：100/39；23 条在第 1 页 | 无 next。窗前 `ray-2.9.0` `2023-12-21T00:32:08Z`；下一年首条 `ray-2.41.0` `2025-01-23T10:02:16Z`。跳号不据推不存在 tag/包。 |
| [MCP 协议](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) | 第 1 页 9；1 条 | 无 next。最早事件为 `2024-10-07` 修订的 Release（实际北京 11-06）；`2024-11-05` Release 对象实际为 2025-01-17T20:37:02Z（北京 01-18）。版本名不是发布日期。 |
| MCP 官方 [Python SDK](https://github.com/modelcontextprotocol/python-sdk/releases) | 第 1 页 73；6 条 | 无 next。最早 `v0.9.1` 为 11-20；下一年首条 `v1.1.3` `2025-01-03T15:49:56Z`。 |
| MCP 官方 [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases) | 1–3：100/100/1；14 条在第 2–3 页 | 无 next。最早 `0.1.0` 为 10-23；下一年首条 `1.1.0` `2025-01-03T09:02:16Z`。SDK 的版本序列不等协议修订序列。 |

16 个成功页、1186 个返回记录，范围内 111 个公开 Release 对象（含 MCP 两 SDK；NCCL 另行保留）；不是 111 个技术候选。页面级时间区间和指纹见文末，范围外记录只用于证实分页边界。

## 1 月交接

北京时间 01-01～31（另核 W01 的 2023-12-31），下列 5 个 Release 对象。没有理由从后续稳定版倒推 RC、用补丁版日期替换初版，或将相关论文改日。

| 事件 | `published_at` UTC → 北京日 / 周 | 材料和第一轮处置 |
| --- | --- | --- |
| [Ray 2.9.1](https://github.com/ray-project/ray/releases/tag/ray-2.9.1) | `2024-01-19T00:28:32Z` → 01-19 / W03 | Serve 具名补查线索：WebSocket 断开处理 #42130，队列长度响应 deadline #42001、退避 #42041。只视为 Serve 生命周期和慢网络下的队列探测限制，不称吞吐结论或跨组件自动重试。 |
| [Transformers 4.37.0](https://github.com/huggingface/transformers/releases/tag/v4.37.0) | `2024-01-22T11:20:12Z` → 01-22 / W04 | #26037 的 bitsandbytes 4-bit 保存/加载、#27539 支持显式 4D mask 的模型范围，以及 assisted generation 的候选来源抽象与 sampling/原 prompt n-gram 分支，都是具名接口线索。Phi-2 从自定义代码移入包、Whisper 长音频 batching 不是模型首发；不从序列化推加速或把不同 assisted 路径合成一个实验。 |
| [Transformers 4.37.1](https://github.com/huggingface/transformers/releases/tag/v4.37.1) | `2024-01-24T16:15:23Z` → 01-25 / W04 | 回补 generation utils 移除的自定义类型造成的 import 兼容性；和 4.37.0 同族记录，不作新生成机制。 |
| [KServe v0.12.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.12.0-rc1) | `2024-01-27T14:10:34Z` → 01-27 / W04 | REST release body 已读：#3301 暴露 batcher 参数默认，#3332 增模型 API 参数，#3334 加入 Hugging Face model server，另有 modelcar/mount 相关。只是 RC 控制和装载信号；稳定 v0.12.0 的 GitHub 时钟为 `2024-02-25T17:17:59Z`（北京 02-26 / W09），不能重复评分同一差额。 |
| [Transformers 4.37.2](https://github.com/huggingface/transformers/releases/tag/v4.37.2) | `2024-01-29T16:11:49Z` → 01-30 / W05 | 核 `safetensors` 跨框架转换依赖（#27599）与 XLA 安全序列化选项（#28669）；processor cache 修补不是 KV 生命周期，Windows checkpoint race 不推出其它后端正确。 |

- FlashInfer：1 月北京窗的 GitHub Release 列表零命中；[v0.0.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.1)同时有 `published_at=2024-01-31T19:03:35Z`、`created_at=2024-02-01T08:55:33Z`，Release 页面也显示 31 Jan 19:03，按前者归 02-01 / W05，不能由两个字段推当时逐字正文或包。旧 `/2024/01/03/introduce-flashinfer.html` [实为重定向](https://flashinfer.ai/2024/01/03/introduce-flashinfer.html)到 [02-02 正文](https://flashinfer.ai/2024/02/02/introduce-flashinfer.html)，旧 URL 不能证明 01-03 另有已公开同文；如需 Jan 03 归属只接受该 URL 的同期同文原件。
- NCCL：1 月 GitHub 首列表无对象，**覆盖受限**，不是当月无厂商发布；不以之后档案页眉替代 1 月实际时钟。MCP 三个本轮所查入口最早是 10 月的 TypeScript SDK，1 月无本项目正式对象，不能以 11 月正式公告否定更早软件。

## NCCL 旧档与受阻

- 原公开 API 恢复后，2026-12-08 14:12 北京时间至 14:13，逐一请求 `NVIDIA/nccl/releases/tags/` 下 `v2.19.3-1`、`v2.19.4-1`、`v2.20.3-1`、`v2.20.5-1`、`v2.21.5-1`、`v2.22.3-1`、`v2.23.4-1`、`v2.24.3-1`；八个均返回 HTTP 404，且仍有 API 剩余额度。这只确认所查正式 Release 对象当前不可取得；不是版本未发布，亦不否定 tag、厂商说明或分发观察。剩余重开条件为具名同版的同期公开时钟；不再把限流当作当前停点。
- [NVIDIA 2.23.4 档案](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2234/archives/index.html) 实见 2.19.3、2.20.3、2.20.5、2.21.5、2.22.3、2.23.4；文档总页的 Last updated 是载体日期，不分配单件。因老版本确有原件信号，按同一官方 API 对具名 `.../releases/tags/v2.19.3-1` 做一次恢复，HTTP 403、`X-RateLimit-Remaining: 0`；停止该批精确标签，不换账号、URL 形态或服务重试。先前已读的 [v2.23.4-1 GitHub 页面](https://github.com/NVIDIA/nccl/releases/tag/v2.23.4-1)未见 `released this` 时钟，不计为已定日 Release。
- 精确恢复：等原 API 明确可用后，只核档案命名的 2.19.3、2.19.4（支持矩阵线索）、2.20.3、2.20.5、2.21.5、2.22.3、2.23.4、右侧 2.24.3 是否真实存在 Release 对象；404 只证明该对象当前不可取得，不否证 tag、官网旧档或包。也可由主协调提交已合法取得的同版 Release 时间原件，不重跑首列表或替动 PyPI 时钟。
- 现有可用对照：[2.19.3 文档](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2203/release-notes/rel_2-19-3.html)明确 local registered buffers 和 NET API v7，并非顶栏 2024-02-12 所指的 2.20.3 发布；[2.21.5 文档](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2223/release-notes/rel_2-21-5.html)区分每节点单 GPU 的 IB SHARP 注册与 multi-node NVLink；[2.22.3 文档](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2223/release-notes/rel_2-22-3.html)列 lazy connection、初始化与 cost estimate。NVIDIA [2024-09-16 技术公告](https://developer.nvidia.com/blog/?p=87077)独立属于 W38，说明延迟建立连接与不实际发起通信的模拟成本接口；它不是 2.22.3 二进制首发。PAT 与 profiler plugin 另见 [2.23.4 档案](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/release-notes/rel_2-23-4.html)及 [2025-01-31 厂商文章](https://developer.nvidia.com/blog/new-scaling-algorithm-and-initialization-with-nvidia-collective-communications-library-2-23/)，后者是晚出的解释，不反证 2024 已有版本，不为旧档补精确公开日。

## 具名技术差额与晚出边界

下列是可优先交各周作者的事件或反证。读官方 release 核心说明与具名 PR 标题/入口，只有注明的实现文件做了定点回读，不宣称全量 PR、性能或兼容性验证。索引其余条目保作版本覆盖，文档、CI、依赖更新、单模型注册、普通修补和只列 benchmark 等不自动入池；周作者与各日/周现有证据定点去重，不需要重扫 Daily。

### FlashInfer

- **W05 / W07 / W10**：02-02 [项目公开正文](https://flashinfer.ai/2024/02/02/introduce-flashinfer.html)讲 prefill、append、decode 的不同瓶颈；02-02 [Cascade 正文](https://flashinfer.ai/2024/02/02/cascade-inference.html)单独提供共享前缀读入/合并的解释（非 v0.1.6 组件首创）。[v0.0.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.2) 的 batch RoPE 参数仅 C++ 面；[v0.0.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.3) #156 的 FP8 KV PyTorch 接口，不等所有 append/prefill 内核支持。
- **W18 / W25–W29**：[v0.0.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.4) 的 FP8 MMA 指令和行求和不是 03-08 同一事件；[v0.0.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.5) 给指定 tensor-core kernel 的 GQA/page size、CUDA Graph 与分割 KV（#310）；[v0.0.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.7) #343 移除 padded batch decode 并指向 paged wrapper（实质兼容边界）。[v0.0.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.8) #353 修空 KV 的 prefill/append，[v0.0.9](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.9) #363 修 decode 的空 KV 输出、#361 输入设备与流语义；不合为一次修复或追复现。[v0.1.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.0) #374 joint top-k/top-p kernel 和 [v0.1.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.1) #383 decoupled KV Python 接口各自独立。
- **W32 / W35**：[v0.1.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.4) #420 明确 FP8 KV 的 append kernel；[v0.1.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.6) #466 将额外参数放到 `plan` 保留至下次规划，`run` 消费 Q/KV；旧方法当时仍可调用，`end_forward` 已无作用。#462 多级共享统一 paged cache，不能混作 02-02 论文/博客首发或当前全部图捕获能力。
- **W51 / W52 / 后出**：12-16 [0.2 官方公告](https://flashinfer.ai/2024/12/16/flashinfer-v02-release.html)与 12-17 [v0.2.0 GitHub](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0) 是同族两事件；Release 实列 #507 JIT、#672 FA3 模板 JIT、#554 `torch.compile`/custom op、#586 多级 cascade 图兼容。不是所有硬件都用 FA3，也不从模板支持推运行速度。12-23 `v0.2.0.post1` 后续，而 `post2` GitHub 已跨到 2025-02-01（北京）；不重置 0.2 归属或拿晚出版本补缺。

### Transformers

- **W08→W12**：02-21 [v4.38.0](https://github.com/huggingface/transformers/releases/tag/v4.38.0) #27931 是实验静态 KV 及受限 `forward` 编译，公告明确未支持 `generate`；#26610 的 `HfQuantizer` 接入层与某量化方法是否无损分开。03-21 [v4.39.0](https://github.com/huggingface/transformers/releases/tag/v4.39.0) 关于 Llama/Cohere/Gemma 三角 causal mask 的说明只限相应路径，不能当所有 attention backend 的行为。03-29 `v4.39.2` 的 AWQ / tokenizers 兼容另记，不倒填为 4.38 接口。
- **W26 / W30 / W32–34**：[v4.42.1](https://github.com/huggingface/transformers/releases/tag/v4.42.1) #31661 修 `HybridCache.get_seq_length`，[v4.42.2](https://github.com/huggingface/transformers/releases/tag/v4.42.2) #31670 修 FlashAttention sliding-window mask，各修自己的范围。[v4.43.0](https://github.com/huggingface/transformers/releases/tag/v4.43.0) #31857 的 `index_copy_` 静态 cache 与发布内模型注册分开。[v4.44.0](https://github.com/huggingface/transformers/releases/tag/v4.44.0) #30788 增受限 `generate` 编译，#31325 是 CPU offload、#32168 是静态 cache export；作者列的 3–5× 是**编译时间**，不能写推理吞吐。`v4.44.1` #32543 多 GPU static-cache 修补和 `v4.44.2` #32894 Jamba cache 是后来维护，不撤销 4.44.0 发布时钟。
- **W39 / W41 / W43 / W49**：[v4.45.0](https://github.com/huggingface/transformers/releases/tag/v4.45.0) #32306 的 TorchAO quantizer 与 [v4.45.2](https://github.com/huggingface/transformers/releases/tag/v4.45.2) #33861 的 DynamicCache 初始化回退分别是接入与向后兼容，不等 Qwen2-VL 模型首发。[v4.46.0](https://github.com/huggingface/transformers/releases/tag/v4.46.0) 的梯度累积修正 #34191/#34198/#34283 是 loss 分母和训练循环的具名证据点，不由 release 标题推所有自定义 loss 或分布式情形等价。[v4.47.0](https://github.com/huggingface/transformers/releases/tag/v4.47.0) #34156 自适应 speculative token 数与 #35007 个别模型的 TP 映射分别看，不拿 LayerSkip 模型卡替实现。窗后 `v4.48.0` 的改动不倒填 4.47。

### KServe

- **W04→W09 / W17**：[v0.12.0](https://github.com/kserve/kserve/releases/tag/v0.12.0) 的 #3334 复用 RC 同一差额；稳定版正文另列 #3395 默认 HF runtime、#3415 vLLM 可选后端、#3371 direct PVC mount 默认改变、#3199/#3194 InferenceGraph 的 RawDeployment。识别可见控制面/装载分支，不写 vLLM 已是所有部署默认；`v0.12.1` 的 Ray 2.10 依赖和 Pydantic 2 属支持矩阵。[KServe 旧文档仓](https://github.com/kserve/archive)列 0.7–0.15 版本入口，可用于 API 对照，不用当前重定向定年。
- **W19 / W21→W23**：`v0.13.0-rc0` 已列 #3475 async predict、#3558 模型和 tokenizer revision、#3477 OpenAI schema；RC1 与 [v0.13.0](https://github.com/kserve/kserve/releases/tag/v0.13.0) 补 #3666 models endpoint、#3603 RawDeployment 可定更新策略、#3705 响应起始超时。#3589 指 HF server 的 vLLM completion 路径，不能概括为同协议所有行为或 RC 与稳定一一等价。
- **W35 / W40 / W42→W52 / 后出**：[v0.14.0](https://github.com/kserve/kserve/releases/tag/v0.14.0) 已有 #3839 Cluster Local Model、#3860 controller、#3955 pending 状态、#3871 多节点/多 GPU **API**；0.14.0 的 RC 以索引各自定日。[v0.14.1](https://github.com/kserve/kserve/releases/tag/v0.14.1) 再见 #3978 node CR、#4089 controller/node agent、#4105 LocalModelCache 改名和 #4095 缺件重下。区分声明、调和与本地可消费；不认为 12-25 是最初有 cache。[v0.15.0](https://github.com/kserve/kserve/releases/tag/v0.15.0) 页面 `relative-time=2025-03-31T11:17:55Z`，特列 #3972 Multi-Node Inference Implementation；不能把 2025 稳定版实现倒填为 0.14 的 API，也不以 0.15 再列 #3978 否定 0.14.1 已有 node CR。

### Ray

- **W12 / W23**：[2.10.0](https://github.com/ray-project/ray/releases/tag/ray-2.10.0) #42950 有 `max_queued_requests` 主动丢载，#42943 有 handle 侧副本队列长度缓存，#42578 把排队观测纳入 handle 侧 autoscaling；与 #42613 `num_replicas="auto"` 的预设策略分开。不把 2.10 release 对之后默认值的预告当已生效。[2.24.0](https://github.com/ray-project/ray/releases/tag/ray-2.24.0) 的 #45430 是 vLLM serving **example**，不是高层 `ray.serve.llm` 包。
- **W28→W39 / W46 / W49 / 后出**：[2.32.0](https://github.com/ray-project/ray/releases/tag/ray-2.32.0) aDAG 开发者预览，支持在预分配资源上预编排路径和 GPU 间 NCCL；同版 #45943 是 Serve 默认请求控制更新，两者无从推全图加速。`2.37.0` #47141 自定义 NCCL group 与 #47594 rank 顺序纠错、[2.39.0](https://github.com/ray-project/ray/releases/tag/ray-2.39.0) #47621 CompiledGraphs AllReduce 分开。Serve 2.39.0 #48444 开始显式取消错误并有 #47873 pending 纠错；[2.40.0](https://github.com/ray-project/ray/releases/tag/ray-2.40.0) #48496 补未分配副本的排队请求，不能由异常类型推出全部资源清理。第 1 页后来 [2.43.0](https://github.com/ray-project/ray/releases/tag/ray-2.43.0) Release HTML `2025-02-27T19:57:08Z`，北京时间 02-28；正文明确 `ray.serve.llm` / `ray.data.llm` 为 Alpha，同时列 #50054 批取消修补，与 2024 的旧路径、预览及库示例不是同一个事件。只记防御性的生命周期边界，不复现。

### MCP：旧实现、规范和公开公告

- **W43 / W45 / W47**：[TypeScript 0.1.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.1.0) HTML 与 API 均表明 10-23 已有可发布 SDK；原件的正文只给初版说明，不给协议全量或断言互通。[协议 `2024-10-07`](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2024-10-07) Release 是北京 11-06、标为该修订的最终更新，而不是 10-07 当日 GitHub 事件。[Python v0.9.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v0.9.1) 11-20 已有工具返回值更正 #56；比较基线 `v0.9.0` 字样存在，不补一个 `v0.9.0` Release 时间。[该 tag `types.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v0.9.1/src/mcp/types.py#L22) 声明 `LATEST_PROTOCOL_VERSION = "2024-11-05"`；只证 SDK 绑定了该修订名，不证 11-05 规范原文何时公开或当时逐字相同。
- **W48 / W52**：[Anthropic 11-25 正式公告](https://www.anthropic.com/news/model-context-protocol)（官方只标日）与两份 1.0.0（[Python](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.0.0) `14:22:55Z`，[TypeScript](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.0.0) `14:59:22Z`）是关联的不同原件，不能用公告否定早期 SDK。两份 release notes 写 stdio、SSE 和客户端/服务端；[TS 1.0.0 类型声明](https://github.com/modelcontextprotocol/typescript-sdk/blob/1.0.0/src/types.ts#L3)列两个旧协议修订，也不代表所有 transport/方法组合互换。12-24 [Python v1.2.0rc1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.2.0rc1) 是集成 FastMCP 的 SDK RC，不是协议升级或正式版。
- **后出**：[规范 `2024-11-05` 的 GitHub Release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2024-11-05) 实发 `2025-01-17T20:37:02Z`；[当日官方仓 #143](https://github.com/modelcontextprotocol/modelcontextprotocol/issues/143)明确此前规范已经显示在旧站，因此晚建 Release 不否证早期可读，也不自动补早期原文时钟。其 [`-final`](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2024-11-05-final) 是 `2025-03-26T13:53:30Z`；[另一修订 `2025-03-26`](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-03-26) 是同日 `14:28:27Z`（页面 `relative-time`），[具名 transport 原件](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports)明说 Streamable HTTP 替代旧 HTTP+SSE、兼容需额外负责；不是否定 2024 有 SSE，也不把旧 SSE 重命名为 Streamable HTTP。只作协议合同划界，不声称端到端互通或安全保证。

## 全年 GitHub Release 时钟索引

这是抓取快照的范围内原始事件表，按 BJT 自然日及 UTC `published_at` 排序；不是入选池。`RC` 指 API `prerelease=true`，不把同系列阶段合并成单个假时钟。

### 2024-01

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-01-19 / 2024-W03 | Ray [ray-2.9.1](https://github.com/ray-project/ray/releases/tag/ray-2.9.1) | `2024-01-19T00:28:32Z` | 137610651 |
| 2024-01-22 / 2024-W04 | Transformers [v4.37.0](https://github.com/huggingface/transformers/releases/tag/v4.37.0) | `2024-01-22T11:20:12Z` | 137702573 |
| 2024-01-25 / 2024-W04 | Transformers [v4.37.1](https://github.com/huggingface/transformers/releases/tag/v4.37.1) | `2024-01-24T16:15:23Z` | 138364354 |
| 2024-01-27 / 2024-W04 | KServe [v0.12.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.12.0-rc1) (RC) | `2024-01-27T14:10:34Z` | 138776749 |
| 2024-01-30 / 2024-W05 | Transformers [v4.37.2](https://github.com/huggingface/transformers/releases/tag/v4.37.2) | `2024-01-29T16:11:49Z` | 138824163 |

### 2024-02

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-02-01 / 2024-W05 | FlashInfer [v0.0.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.1) | `2024-01-31T19:03:35Z` | 139379481 |
| 2024-02-06 / 2024-W06 | Ray [ray-2.9.2](https://github.com/ray-project/ray/releases/tag/ray-2.9.2) | `2024-02-06T01:23:15Z` | 139992649 |
| 2024-02-16 / 2024-W07 | FlashInfer [v0.0.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.2) | `2024-02-16T11:38:42Z` | 142310619 |
| 2024-02-21 / 2024-W08 | Transformers [v4.38.0](https://github.com/huggingface/transformers/releases/tag/v4.38.0) | `2024-02-21T13:40:42Z` | 142933218 |
| 2024-02-22 / 2024-W08 | Transformers [v4.38.1](https://github.com/huggingface/transformers/releases/tag/v4.38.1) | `2024-02-22T00:24:34Z` | 143081680 |
| 2024-02-23 / 2024-W08 | Ray [ray-2.9.3](https://github.com/ray-project/ray/releases/tag/ray-2.9.3) | `2024-02-22T19:57:55Z` | 142880933 |
| 2024-02-26 / 2024-W09 | KServe [v0.12.0](https://github.com/kserve/kserve/releases/tag/v0.12.0) | `2024-02-25T17:17:59Z` | 143530579 |

### 2024-03

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-03-01 / 2024-W09 | Transformers [v4.38.2](https://github.com/huggingface/transformers/releases/tag/v4.38.2) | `2024-03-01T03:24:28Z` | 144300673 |
| 2024-03-08 / 2024-W10 | FlashInfer [v0.0.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.3) | `2024-03-08T10:06:10Z` | 145440589 |
| 2024-03-21 / 2024-W12 | Transformers [v4.39.0](https://github.com/huggingface/transformers/releases/tag/v4.39.0) | `2024-03-21T01:18:35Z` | 147255327 |
| 2024-03-22 / 2024-W12 | Ray [ray-2.10.0](https://github.com/ray-project/ray/releases/tag/ray-2.10.0) | `2024-03-21T19:02:34Z` | 147607691 |
| 2024-03-23 / 2024-W12 | Transformers [v4.39.1](https://github.com/huggingface/transformers/releases/tag/v4.39.1) | `2024-03-22T17:01:14Z` | 147951721 |
| 2024-03-29 / 2024-W13 | Transformers [v4.39.2](https://github.com/huggingface/transformers/releases/tag/v4.39.2) | `2024-03-28T17:36:27Z` | 148916324 |

### 2024-04

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-04-02 / 2024-W14 | Transformers [v4.39.3](https://github.com/huggingface/transformers/releases/tag/v4.39.3) | `2024-04-02T09:36:10Z` | 149354818 |
| 2024-04-18 / 2024-W16 | Ray [ray-2.11.0](https://github.com/ray-project/ray/releases/tag/ray-2.11.0) | `2024-04-17T23:31:04Z` | 151626812 |
| 2024-04-18 / 2024-W16 | Transformers [v4.40.0](https://github.com/huggingface/transformers/releases/tag/v4.40.0) | `2024-04-18T14:01:56Z` | 151700030 |
| 2024-04-23 / 2024-W17 | KServe [v0.12.1](https://github.com/kserve/kserve/releases/tag/v0.12.1) | `2024-04-23T12:20:26Z` | 152388522 |
| 2024-04-24 / 2024-W17 | Transformers [v4.40.1](https://github.com/huggingface/transformers/releases/tag/v4.40.1) | `2024-04-23T22:01:20Z` | 152487444 |
| 2024-04-26 / 2024-W17 | Ray [ray-2.12.0](https://github.com/ray-project/ray/releases/tag/ray-2.12.0) | `2024-04-25T21:50:42Z` | 152871175 |

### 2024-05

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-05-02 / 2024-W18 | Ray [ray-2.20.0](https://github.com/ray-project/ray/releases/tag/ray-2.20.0) | `2024-05-01T21:58:22Z` | 153697103 |
| 2024-05-02 / 2024-W18 | FlashInfer [v0.0.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.4) | `2024-05-02T07:52:09Z` | 153774607 |
| 2024-05-07 / 2024-W19 | Transformers [v4.40.2](https://github.com/huggingface/transformers/releases/tag/v4.40.2) | `2024-05-06T16:09:45Z` | 154435708 |
| 2024-05-07 / 2024-W19 | KServe [v0.13.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.13.0-rc0) (RC) | `2024-05-07T10:11:58Z` | 154550436 |
| 2024-05-09 / 2024-W19 | Ray [ray-2.21.0](https://github.com/ray-project/ray/releases/tag/ray-2.21.0) | `2024-05-08T20:34:48Z` | 154840589 |
| 2024-05-15 / 2024-W20 | Ray [ray-2.22.0](https://github.com/ray-project/ray/releases/tag/ray-2.22.0) | `2024-05-14T23:39:54Z` | 155763119 |
| 2024-05-18 / 2024-W20 | Transformers [v4.41.0](https://github.com/huggingface/transformers/releases/tag/v4.41.0) | `2024-05-17T16:28:45Z` | 156296695 |
| 2024-05-21 / 2024-W21 | KServe [v0.13.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.13.0-rc1) (RC) | `2024-05-21T09:58:39Z` | 156658940 |
| 2024-05-23 / 2024-W21 | Transformers [v4.41.1](https://github.com/huggingface/transformers/releases/tag/v4.41.1) | `2024-05-22T20:36:44Z` | 156992170 |
| 2024-05-23 / 2024-W21 | Ray [ray-2.23.0](https://github.com/ray-project/ray/releases/tag/ray-2.23.0) | `2024-05-22T23:37:00Z` | 157007595 |
| 2024-05-31 / 2024-W22 | Transformers [v4.41.2](https://github.com/huggingface/transformers/releases/tag/v4.41.2) | `2024-05-30T17:59:26Z` | 158220013 |

### 2024-06

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-06-05 / 2024-W23 | KServe [v0.13.0](https://github.com/kserve/kserve/releases/tag/v0.13.0) | `2024-06-05T13:38:29Z` | 158997292 |
| 2024-06-07 / 2024-W23 | Ray [ray-2.24.0](https://github.com/ray-project/ray/releases/tag/ray-2.24.0) | `2024-06-06T18:16:36Z` | 159153179 |
| 2024-06-20 / 2024-W25 | FlashInfer [v0.0.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.5) | `2024-06-20T08:42:08Z` | 161427732 |
| 2024-06-21 / 2024-W25 | Ray [ray-2.30.0](https://github.com/ray-project/ray/releases/tag/ray-2.30.0) | `2024-06-20T23:08:13Z` | 161524028 |
| 2024-06-22 / 2024-W25 | FlashInfer [v0.0.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.6) | `2024-06-21T18:47:29Z` | 161725527 |
| 2024-06-27 / 2024-W26 | Ray [ray-2.31.0](https://github.com/ray-project/ray/releases/tag/ray-2.31.0) | `2024-06-26T22:06:37Z` | 162647166 |
| 2024-06-27 / 2024-W26 | Transformers [v4.42.0](https://github.com/huggingface/transformers/releases/tag/v4.42.0) | `2024-06-27T15:49:01Z` | 162565183 |
| 2024-06-28 / 2024-W26 | Transformers [v4.42.1](https://github.com/huggingface/transformers/releases/tag/v4.42.1) | `2024-06-27T17:47:01Z` | 162835970 |
| 2024-06-28 / 2024-W26 | Transformers [v4.42.2](https://github.com/huggingface/transformers/releases/tag/v4.42.2) | `2024-06-28T06:42:26Z` | 162931227 |
| 2024-06-28 / 2024-W26 | FlashInfer [v0.0.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.7) | `2024-06-28T10:15:20Z` | 162965204 |
| 2024-06-28 / 2024-W26 | Transformers [v4.42.3](https://github.com/huggingface/transformers/releases/tag/v4.42.3) | `2024-06-28T15:35:36Z` | 163022220 |

### 2024-07

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-07-03 / 2024-W27 | FlashInfer [v0.0.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.8) | `2024-07-03T07:58:48Z` | 163749748 |
| 2024-07-11 / 2024-W28 | Ray [ray-2.32.0](https://github.com/ray-project/ray/releases/tag/ray-2.32.0) | `2024-07-10T16:40:35Z` | 164789427 |
| 2024-07-12 / 2024-W28 | Transformers [v4.42.4](https://github.com/huggingface/transformers/releases/tag/v4.42.4) | `2024-07-11T17:09:38Z` | 165047757 |
| 2024-07-12 / 2024-W28 | FlashInfer [v0.0.9](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.9) | `2024-07-12T05:54:48Z` | 165130823 |
| 2024-07-17 / 2024-W29 | FlashInfer [v0.1.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.0) | `2024-07-17T08:29:42Z` | 165794923 |
| 2024-07-20 / 2024-W29 | FlashInfer [v0.1.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.1) | `2024-07-20T09:15:34Z` | 166340177 |
| 2024-07-23 / 2024-W30 | Transformers [v4.43.0](https://github.com/huggingface/transformers/releases/tag/v4.43.0) | `2024-07-23T15:09:04Z` | 166547932 |
| 2024-07-23 / 2024-W30 | Transformers [v4.43.1](https://github.com/huggingface/transformers/releases/tag/v4.43.1) | `2024-07-23T15:55:56Z` | 166741155 |
| 2024-07-24 / 2024-W30 | Transformers [v4.43.2](https://github.com/huggingface/transformers/releases/tag/v4.43.2) | `2024-07-24T15:50:18Z` | 166948237 |
| 2024-07-26 / 2024-W30 | Ray [ray-2.33.0](https://github.com/ray-project/ray/releases/tag/ray-2.33.0) | `2024-07-25T20:28:04Z` | 167189187 |
| 2024-07-26 / 2024-W30 | Transformers [v4.43.3](https://github.com/huggingface/transformers/releases/tag/v4.43.3) | `2024-07-26T15:30:58Z` | 167389642 |
| 2024-07-29 / 2024-W31 | KServe [v0.13.1](https://github.com/kserve/kserve/releases/tag/v0.13.1) | `2024-07-28T17:22:03Z` | 167545924 |
| 2024-07-29 / 2024-W31 | FlashInfer [v0.1.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.2) | `2024-07-29T12:11:27Z` | 167638368 |
| 2024-07-31 / 2024-W31 | FlashInfer [v0.1.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.3) | `2024-07-31T10:47:48Z` | 168017467 |

### 2024-08

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-08-01 / 2024-W31 | Ray [ray-2.34.0](https://github.com/ray-project/ray/releases/tag/ray-2.34.0) | `2024-07-31T18:02:13Z` | 167904015 |
| 2024-08-05 / 2024-W32 | Transformers [v4.43.4](https://github.com/huggingface/transformers/releases/tag/v4.43.4) | `2024-08-05T10:57:24Z` | 168690168 |
| 2024-08-07 / 2024-W32 | Transformers [v4.44.0](https://github.com/huggingface/transformers/releases/tag/v4.44.0) | `2024-08-06T18:39:34Z` | 168950215 |
| 2024-08-09 / 2024-W32 | FlashInfer [v0.1.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.4) | `2024-08-09T09:07:16Z` | 169480129 |
| 2024-08-13 / 2024-W33 | FlashInfer [v0.1.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.5) | `2024-08-13T10:19:44Z` | 169935191 |
| 2024-08-21 / 2024-W34 | Transformers [v4.44.1](https://github.com/huggingface/transformers/releases/tag/v4.44.1) | `2024-08-20T17:51:51Z` | 171078571 |
| 2024-08-23 / 2024-W34 | Transformers [v4.44.2](https://github.com/huggingface/transformers/releases/tag/v4.44.2) | `2024-08-22T16:56:32Z` | 171519087 |
| 2024-08-27 / 2024-W35 | FlashInfer [v0.1.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.6) | `2024-08-27T01:18:51Z` | 172046707 |
| 2024-08-27 / 2024-W35 | KServe [v0.14.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc0) (RC) | `2024-08-27T03:20:43Z` | 172054401 |
| 2024-08-28 / 2024-W35 | Ray [ray-2.35.0](https://github.com/ray-project/ray/releases/tag/ray-2.35.0) | `2024-08-28T00:11:51Z` | 172243993 |

### 2024-09

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-09-18 / 2024-W38 | Ray [ray-2.36.0](https://github.com/ray-project/ray/releases/tag/ray-2.36.0) | `2024-09-17T18:30:24Z` | 175310813 |
| 2024-09-24 / 2024-W39 | Ray [ray-2.36.1](https://github.com/ray-project/ray/releases/tag/ray-2.36.1) | `2024-09-23T18:47:25Z` | 176468299 |
| 2024-09-25 / 2024-W39 | Ray [ray-2.37.0](https://github.com/ray-project/ray/releases/tag/ray-2.37.0) | `2024-09-24T23:37:52Z` | 176738834 |
| 2024-09-26 / 2024-W39 | Transformers [v4.45.0](https://github.com/huggingface/transformers/releases/tag/v4.45.0) | `2024-09-25T18:11:59Z` | 174731587 |
| 2024-09-27 / 2024-W39 | Transformers [v4.45.1](https://github.com/huggingface/transformers/releases/tag/v4.45.1) | `2024-09-26T18:07:17Z` | 177138439 |

### 2024-10

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-10-03 / 2024-W40 | KServe [v0.14.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc1) (RC) | `2024-10-03T08:44:00Z` | 178158027 |
| 2024-10-08 / 2024-W41 | Transformers [v4.45.2](https://github.com/huggingface/transformers/releases/tag/v4.45.2) | `2024-10-07T17:42:52Z` | 178742735 |
| 2024-10-16 / 2024-W42 | KServe [v0.14.0](https://github.com/kserve/kserve/releases/tag/v0.14.0) | `2024-10-16T11:16:32Z` | 180206725 |
| 2024-10-23 / 2024-W43 | MCP TypeScript SDK [0.1.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.1.0) | `2024-10-23T15:31:37Z` | 181513956 |
| 2024-10-24 / 2024-W43 | Ray [ray-2.38.0](https://github.com/ray-project/ray/releases/tag/ray-2.38.0) | `2024-10-23T21:57:05Z` | 181573071 |
| 2024-10-24 / 2024-W43 | Transformers [v4.46.0](https://github.com/huggingface/transformers/releases/tag/v4.46.0) | `2024-10-24T08:15:48Z` | 181420247 |
| 2024-10-29 / 2024-W44 | Transformers [v4.46.1](https://github.com/huggingface/transformers/releases/tag/v4.46.1) | `2024-10-29T15:50:03Z` | 182505809 |

### 2024-11

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-11-06 / 2024-W45 | Transformers [v4.46.2](https://github.com/huggingface/transformers/releases/tag/v4.46.2) | `2024-11-05T18:21:54Z` | 183786512 |
| 2024-11-06 / 2024-W45 | MCP TypeScript SDK [0.2.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.2.0) | `2024-11-06T10:47:08Z` | 183903684 |
| 2024-11-06 / 2024-W45 | MCP 规范 [2024-10-07](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2024-10-07) | `2024-11-06T10:59:21Z` | 183905491 |
| 2024-11-07 / 2024-W45 | MCP TypeScript SDK [0.3.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.3.0) | `2024-11-07T13:11:08Z` | 184142288 |
| 2024-11-07 / 2024-W45 | MCP TypeScript SDK [0.3.1](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.3.1) | `2024-11-07T13:12:57Z` | 184142840 |
| 2024-11-07 / 2024-W45 | MCP TypeScript SDK [0.3.2](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.3.2) | `2024-11-07T13:40:56Z` | 184149903 |
| 2024-11-11 / 2024-W46 | MCP TypeScript SDK [0.4.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.4.0) | `2024-11-11T15:52:13Z` | 184709707 |
| 2024-11-14 / 2024-W46 | Ray [ray-2.39.0](https://github.com/ray-project/ray/releases/tag/ray-2.39.0) | `2024-11-13T19:50:19Z` | 184976906 |
| 2024-11-15 / 2024-W46 | MCP TypeScript SDK [0.5.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.5.0) | `2024-11-15T13:44:54Z` | 185635426 |
| 2024-11-17 / 2024-W47 | MCP TypeScript SDK [0.6.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.6.0) | `2024-11-16T16:41:08Z` | 185766482 |
| 2024-11-19 / 2024-W47 | Transformers [v4.46.3](https://github.com/huggingface/transformers/releases/tag/v4.46.3) | `2024-11-18T22:13:14Z` | 186064426 |
| 2024-11-20 / 2024-W47 | MCP Python SDK [v0.9.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v0.9.1) | `2024-11-20T11:31:52Z` | 186392766 |
| 2024-11-21 / 2024-W47 | MCP TypeScript SDK [0.6.1](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.6.1) | `2024-11-20T18:18:41Z` | 186485894 |
| 2024-11-21 / 2024-W47 | MCP TypeScript SDK [0.7.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.7.0) | `2024-11-20T21:29:35Z` | 186514105 |
| 2024-11-25 / 2024-W48 | MCP Python SDK [v1.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.0.0) | `2024-11-25T14:22:55Z` | 187306977 |
| 2024-11-25 / 2024-W48 | MCP TypeScript SDK [1.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.0.0) | `2024-11-25T14:59:22Z` | 187316522 |
| 2024-11-26 / 2024-W48 | MCP TypeScript SDK [1.0.1](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.0.1) | `2024-11-26T14:45:34Z` | 187557716 |

### 2024-12

| 北京日 / ISO 汇编周 | 来源 / Release | `published_at` (UTC) | Release ID |
| --- | --- | --- | --- |
| 2024-12-04 / 2024-W49 | MCP Python SDK [v1.1.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.1.0) | `2024-12-03T22:19:00Z` | 188815797 |
| 2024-12-04 / 2024-W49 | Ray [ray-2.40.0](https://github.com/ray-project/ray/releases/tag/ray-2.40.0) | `2024-12-04T00:01:15Z` | 188584011 |
| 2024-12-05 / 2024-W49 | MCP TypeScript SDK [1.0.3](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.0.3) | `2024-12-04T17:38:59Z` | 189009266 |
| 2024-12-06 / 2024-W49 | Transformers [v4.47.0](https://github.com/huggingface/transformers/releases/tag/v4.47.0) | `2024-12-05T17:45:28Z` | 188508993 |
| 2024-12-09 / 2024-W50 | MCP Python SDK [v1.1.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.1.1) | `2024-12-09T14:24:38Z` | 189734240 |
| 2024-12-13 / 2024-W50 | MCP Python SDK [v1.1.2](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.1.2) | `2024-12-12T17:14:54Z` | 190484672 |
| 2024-12-17 / 2024-W51 | FlashInfer [v0.2.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0) | `2024-12-17T12:59:20Z` | 191156732 |
| 2024-12-17 / 2024-W51 | MCP TypeScript SDK [1.0.4](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.0.4) | `2024-12-17T13:07:10Z` | 191158221 |
| 2024-12-17 / 2024-W51 | Transformers [v4.47.1](https://github.com/huggingface/transformers/releases/tag/v4.47.1) | `2024-12-17T15:42:54Z` | 191177632 |
| 2024-12-23 / 2024-W52 | FlashInfer [v0.2.0.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post1) | `2024-12-23T00:49:27Z` | 192036685 |
| 2024-12-24 / 2024-W52 | MCP Python SDK [v1.2.0rc1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.2.0rc1) (RC) | `2024-12-23T16:45:22Z` | 192134805 |
| 2024-12-25 / 2024-W52 | KServe [v0.14.1](https://github.com/kserve/kserve/releases/tag/v0.14.1) | `2024-12-25T04:23:53Z` | 192281006 |

## 页级原件指纹

SHA-256 为成功响应的完整 JSON 字节。首末指该页 `published_at` 最小/最大，不是假定顺序。HTTP `Date` 是本次读取响应时钟，不是发布时钟。原件可用表顶同参数重取；实时分页将随新 Release 移动，复核时优先按上表 ID 与链接定位。

| repo / API page | 条数 | UTC 时钟最小 → 最大 | next | JSON SHA-256 |
| --- | --- | --- | --- | --- |
| [FlashInfer p1](https://api.github.com/repos/flashinfer-ai/flashinfer/releases?per_page=100&page=1) | 100 | `2026-06-17T22:48:26Z` → `2026-12-07T07:55:37Z` | 有 | `86391ee651f7af3f3ce1fee3b6341c58de111a510b2be445bfb452a4fe7a4fd2` |
| [FlashInfer p2](https://api.github.com/repos/flashinfer-ai/flashinfer/releases?per_page=100&page=2) | 100 | `2026-03-07T05:38:21Z` → `2026-06-17T07:26:17Z` | 有 | `1a358949bbe1f47dea2da179a1f660aed2707733d0b13a62a3696bf40b78ca72` |
| [FlashInfer p3](https://api.github.com/repos/flashinfer-ai/flashinfer/releases?per_page=100&page=3) | 100 | `2025-11-14T04:27:11Z` → `2026-03-06T05:46:35Z` | 有 | `971f4a24cef137776e7355d5068bd18ed808d24f158f70b7cbf02efdc7d1ea22` |
| [FlashInfer p4](https://api.github.com/repos/flashinfer-ai/flashinfer/releases?per_page=100&page=4) | 91 | `2024-01-31T19:03:35Z` → `2025-11-13T04:26:54Z` | 无 | `ebe4073a08de54237348481f00ee42b94aa9a2feb03803883058c924fcbd1611` |
| [NCCL p1](https://api.github.com/repos/NVIDIA/nccl/releases?per_page=100&page=1) | 20 | `2025-10-06T16:21:34Z` → `2026-12-02T21:02:59Z` | 无 | `c3003943c41a43debd92a8db20964afb9e2d40f90fc08629cf5fe7c8f2c03dc3` |
| [Transformers p1](https://api.github.com/repos/huggingface/transformers/releases?per_page=100&page=1) | 100 | `2025-04-08T09:23:42Z` → `2026-12-07T17:05:26Z` | 有 | `e79d03ce7fe9e766a17ca476a3fb002f12a9da59eebc6b0cd97eda86bf2e714d` |
| [Transformers p2](https://api.github.com/repos/huggingface/transformers/releases?per_page=100&page=2) | 100 | `2022-05-13T18:23:46Z` → `2025-04-05T20:07:09Z` | 有 | `c4b708271a157774d328524966bcc3d54fc268b50a1645a620ed691b7196678a` |
| [Transformers p3](https://api.github.com/repos/huggingface/transformers/releases?per_page=100&page=3) | 89 | `2018-11-17T11:23:16Z` → `2022-05-12T14:57:06Z` | 无 | `0a36466cdc787ea5b9a14f1423e42cafef8e9201c69231ac2394e514d491513b` |
| [KServe p1](https://api.github.com/repos/kserve/kserve/releases?per_page=100&page=1) | 64 | `2019-09-24T16:49:18Z` → `2026-11-28T01:16:36Z` | 无 | `bbc162c46c1be74a5ee4e5fa8143b6d3d8c8adc93d2d0264b23f36826a49a25d` |
| [Ray p1](https://api.github.com/repos/ray-project/ray/releases?per_page=100&page=1) | 100 | `2021-02-13T01:42:06Z` → `2026-12-05T02:07:10Z` | 有 | `a0c183a6a7ba9923e23ee9d03aca60300fd203b4146eeaa4486e04a30640172b` |
| [Ray p2](https://api.github.com/repos/ray-project/ray/releases?per_page=100&page=2) | 39 | `2017-05-21T06:27:36Z` → `2020-12-24T10:07:58Z` | 无 | `b8c7316ed3e075f9eb762ddcecdeef0df9bc22af13361369aa15de2afa569116` |
| [MCP 规范 p1](https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/releases?per_page=100&page=1) | 9 | `2024-11-06T10:59:21Z` → `2026-07-28T16:47:49Z` | 无 | `ae41b396123accfb29418e4345d28658c66a743b41d4d6644b93a8c42b77e720` |
| [MCP Python SDK p1](https://api.github.com/repos/modelcontextprotocol/python-sdk/releases?per_page=100&page=1) | 73 | `2024-11-20T11:31:52Z` → `2026-10-02T22:02:27Z` | 无 | `3d825d51012df6a483a946e895761a5f1790e3085ea3eaaf5c046107a59f1811` |
| [MCP TypeScript SDK p1](https://api.github.com/repos/modelcontextprotocol/typescript-sdk/releases?per_page=100&page=1) | 100 | `2026-06-30T21:00:27Z` → `2026-10-23T18:32:25Z` | 有 | `45d54e56fde1cd61edc1f2faf93d2ea88f90004633416d0f8996cd44262cd18c` |
| [MCP TypeScript SDK p2](https://api.github.com/repos/modelcontextprotocol/typescript-sdk/releases?per_page=100&page=2) | 100 | `2024-11-06T10:47:08Z` → `2026-06-30T22:48:42Z` | 有 | `3388550d00e806636f2312cd3792e7ee3470a387d9b8caa6b35c8fee6130b591` |
| [MCP TypeScript SDK p3](https://api.github.com/repos/modelcontextprotocol/typescript-sdk/releases?per_page=100&page=3) | 1 | `2024-10-23T15:31:37Z` → `2024-10-23T15:31:37Z` | 无 | `31da71cf80aaa08649963f417bcf432fede99fb24e50b24fe3f2963b3fe27e63` |
