# W45 每周工程来源：SRC-PYTORCH～SRC-MCP

窗口：2026-11-01～2026-11-07，北京时间自然日。检查：2026-11-08 09:42 +08:00。
作者：`w45_infra_sources`；独立准入/证据复核由 root 承担。本文件不写 Report、Books 或 Learning State，也不预签周报完成。

## 范围与方法

已读 AGENTS、研究/Report 合同、统一 Prompt、ROADMAP、来源使用说明/每周组及 Learning State 近期停点。仅负责下列13项；每日组不重扫。官方 release API 第一页参数均为 `per_page=20`，读实际 `published_at` 并换算北京时间日期。窗口之前的 newest release 是停止依据，不据版本号推日期。无窗内 release 不等于没有普通 commit；本任务没有逐 PR 穷尽仓库、没有声称整个开发历史无变化。Repository 型入口另读首页 README 的 News/Latest News，不追其旧月份链接。

原始请求模式：`https://api.github.com/repos/<owner>/<repo>/releases?per_page=20`。下表各 API 链接可直接复查；必要机制使用精确 release、其所列具名 PR 和相应 diff。首次 web API 打开失败后 shell HTTPS 成功取得13个数组；后段出现 GitHub unauthenticated rate limit，所需 HF/vLLM diff 改用 `github.com/.../pull/<n>.diff`，Ray tag 源码用 raw.githubusercontent.com。已取得有效原件的层不因后续 rate limit 失效；不把失败响应当空列表。

日期口径：这是本周发布/打包/兼容公告事件，不是声称其中每个机制本周首次公开。必要 PR 的较早合并日期另列；不扫描其余旧月事件，不把旧 PR 当本周新增候选。七 Daily 中现有 11-02～11-07 README 仅定点查下列精确 tag/PR 标识，未见同 release 事件；11-08 是否到盘及其去重由 root 统一处理。

## 来源覆盖与停止位置

| 来源 | 实际入口、分页/停止 | 结果与边界 |
| --- | --- | --- |
| SRC-PYTORCH | [release API](https://api.github.com/repos/pytorch/pytorch/releases?per_page=20)，第一页20项；最新 `v2.15.0`，2026-10-28T17:09:49Z，即10-29 BJT；末项 `v2.3.0` 2024-04-24 | 已检查注册 release 窗口，无窗内 release；最新即早于窗首，停止，不把2.15旧事件挪入本周。 |
| SRC-MEGATRON-LM | [Repository](https://github.com/NVIDIA/Megatron-LM)、[release API](https://api.github.com/repos/NVIDIA/Megatron-LM/releases?per_page=20)，第一页20项；最新 `core_v0.20.0` 2026-10-29T21:06:49Z，即10-30 BJT；末项 `core_v0.15.0` 2025-12-17 | 已检查 release/README Latest News；News最新标2026/10，未暴露本周具名公告；不逐普通 commit/PR 扫描，不授“本周无工程变更”。 |
| SRC-DEEPSPEED | [release API](https://api.github.com/repos/deepspeedai/DeepSpeed/releases?per_page=20)，第一页20项；最新 `v0.19.9` 2026-10-29T23:42:23Z，即10-30 BJT；末项 `v0.18.0` 2025-10-07 | 已检查注册 release 窗口，无窗内 release，停止。 |
| SRC-VERL | [Repository](https://github.com/verl-project/verl)、[release API](https://api.github.com/repos/verl-project/verl/releases?per_page=20)，实际列表少于20项；最新 `v0.9.1` 2026-09-20T07:24:43Z；README News最新2026/08 | 已检查 release/首页News，无暴露的本周具名公告；不把README的成熟HybridFlow机制计本周贡献，不穷尽普通 commits。 |
| SRC-VLLM | [release API](https://api.github.com/repos/vllm-project/vllm/releases?per_page=20)，第一页20项；最新窗内 `v0.33.0rc3`；列表末 `v0.19.1` 2026-04-18，已越窗下界 | 已检查；1 release事件，见 I1。tag/name/prerelease字段不一致，artifact正式可用结论隔离。 |
| SRC-SGLANG | [release API](https://api.github.com/repos/sgl-project/sglang/releases?per_page=20)，第一页20项；最新窗内 `v0.5.23`；末 `v0.5.8` 2026-01-23，已越窗下界 | 已检查；1 release事件，见 I2。 |
| SRC-TRITON-LANGUAGE | [release API](https://api.github.com/repos/triton-lang/triton/releases?per_page=20)，实际8项即列表末；最新 `v3.9.0` 2026-10-27T18:56:21Z，即10-28 BJT | 已检查注册 release 窗口，无窗内 release，停止；仅kernel语言，不混Triton Inference Server。 |
| SRC-FLASHINFER | [Repository](https://github.com/flashinfer-ai/flashinfer)、[release API](https://api.github.com/repos/flashinfer-ai/flashinfer/releases?per_page=20)，第一页20项；窗内 `v0.7.4rc1`/`v0.7.3`；末 `nightly-v0.6.18-20260819` 2026-08-19，已越窗下界 | 已检查release核心说明和RC公开变更目录；2事件同一家族，见 I3，不双计候选。RC官方body自行截断，不能据此声称穷尽普通commit或所有内核组合。 |
| SRC-NCCL | [release API](https://api.github.com/repos/NVIDIA/nccl/releases?per_page=20)，实际17项即列表末；最新 `v2.32.3-1` 2026-09-17T21:09:42Z | 已检查注册 release 窗口，无窗内 release，停止。 |
| SRC-HF-TRANSFORMERS | [release API](https://api.github.com/repos/huggingface/transformers/releases?per_page=20)，第一页20项；窗内 `v5.22.2`；前一 `v5.22.1` 2026-10-30；末 `v5.12.1` 2026-06-15 | 已检查；1 patch release事件，见 I4。 |
| SRC-KSERVE | [release API](https://api.github.com/repos/kserve/kserve/releases?per_page=20)，第一页20项；最新 `v0.21.0` 2026-09-25T17:04:20Z；末 `v0.15.2` 2025-05-27 | 已检查注册 release 窗口，无窗内 release，停止。 |
| SRC-RAY | [release API](https://api.github.com/repos/ray-project/ray/releases?per_page=20)，第一页20项；窗内 `ray-2.60.0`/`ray-2.59.1`；末 `ray-2.50.1` 2025-10-18 | 已检查；2 release事件同一家族，见 I5。列表顺序不完全等于发布时间顺序，逐项核本页窗口字段，不仅看第一项。 |
| SRC-MCP | [release API](https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/releases?per_page=20)，实际9项即列表末；最新 `2026-07-28`，2026-07-28T16:47:49Z | 已检查注册 protocol release 窗口，无窗内 release，停止；不扩扫SDK/SEP/PR。 |

13项release边界已处理，窗内7 release事件归并5 family；不是7篇新论文。没有因API rate limit留下必要正文未取得项，也没有由此声称普通提交全覆盖。

## 准入与代表性排除

首批 P/N 和后续关键反侧已通过消息交 root；root已实际读五家族release核心、必要PR与本文件，准入、必要证据反侧及仅报告建议通过。其指出SGLang旧PR的prompt-logprob限制不得倒灌当前release、vLLM API/Web正文快照不一致，两处已窄纠并保来源差异；不是周报整体完成或Books实际写入验收。采用入口均为“现有主线具体贡献”，没有 Structural Candidate。

| 项 | 准入的最小命题 | 评分与路由 |
| --- | --- | --- |
| I1 vLLM rc3 release | 旧部署可依单item限制/远端metadata选择本地verifier；本周release说明把请求级媒体预算、metadata信任边界和artifact支持矩阵一起变为升级合同；须重新核frontend与依赖组合，不能只换engine版本。 | `2 + 2 + 1 = 5`；标准，安全/兼容受影响域局部深入。只评分本周release采纳事实，不借成熟通用安全原则抬分。 |
| I2 SGLang0.5.23 | 旧launch未显式选replay仍可假设full prefill；本次release公告CUDA DSv4.1默认bounded replay、PD layout互验与旧tar加载拒绝，改写rollout数值和双端升级资格。 | `2 + 2 + 1 = 5`；标准，数值/兼容/反序列化受影响域局部深入。 |
| I3 FlashInfer0.7.3 +0.7.4rc1 | recurrent state旧API需packed checkpoints+copy；release提供caller-owned分页池/精确边界materialize并改变EP公共接口与kernel包版本约束，需重新核可写页、后端及capture资格。 | `2 + 2 + 1 = 5`；标准；只页式状态/SM120 race与API migration受影响域深入，RC不重复评分。 |
| I4 Transformers5.22.2 | 旧Jinja环境可看见rich Python对象，且非CPUbackend均传device_id；patch实改模板数据面与NCCL-only communicator binding，改变安全和设备兼容约束。 | `2 + 2 + 1 = 5`；标准；上述两处具名变化局部深入。 |
| I5 Ray2.60.0 +2.59.1 | 旧失败rolling update可继续吃掉健康replica，部分外部Arrow reader未拒pickle；release把failure-terminal/surge与读入反序列化gate、打包CA修复公开成用户升级合同。 | `2 + 2 + 1 = 5`；标准；失败状态与外部反序列化受影响域局部深入；patch不重复评分。 |

代表 N（均只关闭对应claim，不排掉同family有实质变化的其余项）：

- PyTorch2.15/Megatron0.20/DeepSpeed0.19.9：日期已在窗前，不是本周新事件，不因当前readme仍显示它们而搬归属。
- vLLM/SGLang的新增模型名、parser接线、硬件支持名单：名字或支持数量不新增长期机制；不逐模型稿件或无关PR扩扫。
- FlashInfer大量单shape route/tile/launch调优：所列局部kernel数据不能单独改变端到端质量/资源设计结论；不把型号多、程序多或“up to”作准入依据。
- FlashInfer0.7.4rc1：不是另一个独立family，也不能因更大版本号认定0.7.3所有实验已重验；其body是自动changelog并明确截断，完整compare范围 `v0.7.3rc1...v0.7.4rc1` 还会重复稳定版内容，不展开为逐PR队列。
- Ray ORC写入、连接器名单、文档转换与普通typing/CI：不足以改变当前模型系统主线选择；具体安全、failure与数据丢失信号保留在本family核心审阅，不用此排除理由掩盖。
- vLLM FLy明确为opt-in有损verification policy；不将其速度数字改写成exact speculative sampling普遍加速，也不为其另开未核性能结论。

## I1 — vLLM v0.33.0rc3

[精确release](https://github.com/vllm-project/vllm/releases/tag/v0.33.0rc3)，`published_at=2026-11-02T10:10:05Z`，本次日期2026-11-02；`updated_at=2026-11-02T10:11:34Z`。实际`tag_name=v0.33.0rc3`、`name=v0.33.0`、`prerelease=false`、`target_commitish=releases/v0.33.0`并存。本作者实际API body快照在Release Artifacts下还有`TODO: verify every URL and tag after publishing`注释；root随后web读取的artifact列表不再暴露该注释。这是所取表示/快照差异，不断言当前全页始终含TODO。API列出7个命名0.33.0资产，只证明目录有这些条目，不证明Docker/PyPI正式v0.33.0全平台可装或可运行。本周采用精确rc3说明，不把name替换tag。

已读release Highlights/Engine Core/Large Scale Serving/API/Security/Dependencies/Build/Breaking Changes。重要版本事实：CUDA12.9 wheels/images停止发布，default为13.0；PyTorch2.14.0/Triton3.8.0；NIXL>=1.5；旧Ray compiled-graph executor和Medusa/MLP speculator移除；paused generation新请求503。是本版本兼容合同，不是对所有CUDA12构建的“不支持”定理。[62575说明](https://github.com/vllm-project/vllm/pull/62575)明确仅删除pipeline步骤且未实际release-build验证，残留`setup.py`预编译variant映射是原说明的已知边界。

具名安全必要原件：

- [61226](https://github.com/vllm-project/vllm/pull/61226)、[diff](https://github.com/vllm-project/vllm/pull/61226.diff)，原PR merged 2026-10-13，不称本周首机制。旧per-item限制允许一次request聚集很多压缩item；Python multimodal tracker新增共用下载与decoded-byte budgets，并发音频reserve/settle与其它媒体共占预算。HTTP流在追加buffer前charge，image在raster前charge，video某些路径frame extraction后charge；不是整个请求peak-memory的硬上界。已实际读diff的`connections.py` request-scope锁/charge、`envs.py`默认、AudioMediaIO reserve/finally settle和docs约束；作者局部测试是作者报告，本次未跑。Rust frontend和offline user-code helpers不在此Python修复内，设0可禁预算，不授全frontend防DoS。
- [61587](https://github.com/vllm-project/vllm/pull/61587)、[diff](https://github.com/vllm-project/vllm/pull/61587.diff)，merged 2026-10-14。实际diff在`maybe_override_with_speculators`赋值model/tokenizer前验remote repo-id并拒`Path.exists()`/`is_symlink()`；因此repo-id语法合法仍可能命中local entry是必要威胁，不只挡`../`。operator显式选择本地verifier仍允许；不是禁止全部本地模型，也不证明后续文件系统无TOCTOU或全部加载安全。作者23 tests/startup拒绝不等本次复现。

Books建议：本周release compat/安全落实**仅报告**，不把旧机制再写一份。`INFER-VLLM` [Ch50](../../../../../books/part-05-inference-system/50-vllm.md)155–204已有cache layout/replica/credential、release unit包含connector handshake、parser/frontend/pre-GPU gate与fail-fast组合边界；不能据此称本次两个patch的exact实现已在书中，故不将它们伪标“全部已有覆盖”。

## I2 — SGLang v0.5.23

[release](https://github.com/sgl-project/sglang/releases/tag/v0.5.23)，`published_at=2026-11-02T22:14:10Z`，日期2026-11-03 BJT。已读Highlights、Speculative/BCG相关说明、state/cache目录、完整Security/Dependencies/Breaking Changes。性能名单没有逐PR拉通。

- [44403](https://github.com/sgl-project/sglang/pull/44403) merged Oct17：支持的standalone CUDA DSv4.1默认decoder SWA bounded replay，full-prefill opt-out；本周release现行开关为`--no-enable-decoder-swa-bounded-replay`。PR历史disable flag与release当前名称不同，以精确release启动合同为准。[45035](https://github.com/sgl-project/sglang/pull/45035)将默认扩到CUDA PD两角色，不扩ROCm PD。Replay与full prefill不数值相同；44403原说明曾不支持prompt logprobs，但当前0.5.23已列[44850](https://github.com/sgl-project/sglang/pull/44850)和[45050](https://github.com/sgl-project/sglang/pull/45050)的新支持，不可沿用旧限制。实际补读44850核心/diff：prompt-row reader的late-layer tail改为whole extend/plain windows，超graph-tail容量则eager并协调DP vote；45050让encoder replay的scored rows在replayed window后重算。返回prompt logprobs不等于所有output-token logprobs与trainer数值一致，RL要求一致仍保full prefill。44403的fixed-token4×GB300/TP4/EP4/DSpark5数据来自保留的修复runtime而非fresh当前PR头，不能贴作0.5.23现行性能复现；单seed/顺序off→on及三重复不证明质量等价，MMMU作者实有更长输出、总时间更慢，不拼成统一速度优势。
- [45075](https://github.com/sgl-project/sglang/pull/45075) merged Oct19：DSv4.1 SM100/103 PD两端默认`flashmla_mega`，KV不同layout不能仅凭dtype相同就传；bootstrap携main+compression-ratio layout并decode fail-fast，旧decode读不了新字段。两端同backend/同时升级；其它pool无layout会skip检查；`trtllm` PD仍untested拒绝。作者两个GB300节点/GSM8K1319 greedy相同96.66%只是该验证，不是所有PD组合兼容。
- [42760](https://github.com/sgl-project/sglang/pull/42760)、[diff](https://github.com/sgl-project/sglang/pull/42760.diff)，merged Oct27。实际diff删除srt与diffusion `_load_pt_file`的legacy tar→`weights_only=False` fallback，相关model/postprocessor显式`weights_only=True`。旧tar文件现在失败，应离线可信转换safetensors/zip pt；debug tensor-dump路径未变。只采这条加载面变更，不将`weights_only`标签当成任意checkpoint绝对安全认证。

Books建议：**仅报告**本版本默认/数值与加载合同。`INFER-SGLANG` [Ch51](../../../../../books/part-05-inference-system/51-sglang.md)66–105具体区分统一radix identity、model-state payload、state-specific restore/replay、generation及Decode可见性；`INFER-VLLM` Ch50 release-unit链已有跨端layout互验的稳定判断。这两者承载的是通用论点，非本次配置/patch已写入。root如要判“已有覆盖”应只对其采纳的那条长期命题作窄判，不冒充完整release已覆盖。

## I3 — FlashInfer v0.7.3 与 v0.7.4rc1

[0.7.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.3) `published_at=2026-11-04T05:57:12Z`，日期11-04；[0.7.4rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.4rc1) `published_at=2026-11-06T01:42:59Z`、`prerelease=true`，日期11-06。稳定版core Highlights逐段已读：Rubin后端、Blackwell EP/低batch MoE、GDN state、sparse attention、cuDNN auto dispatch、experimental training与升级说明。RC仅为同family后续事件，不重复评分；公开auto-changelog含deterministic/non-deterministic backend区分、stream/workspace及页表修正，但不据每个title声称其具体正确性已验证。

必要实现增量：

- [7785](https://github.com/flashinfer-ai/flashinfer/pull/7785) merged Oct29，release纳入的页式GDN pool。`state_pool[num_pages,H,V,K]`/CSR由caller拥有；prefill读prefix尾state，跨page边界直接写目标pool、避免packed checkpoints+copy；完整prefix页不写，partial末页可原地继续，所以caller仍须保证该页可写，不是kernel自动完成所有COW。decode开新页读previous/write-new，否则in-place最后页。非CP native prefill SM80/90/100/103/107/120；paged decode SM90+；CP、cake_gdn、cuDNN拒新参数。`slots`按batch算一次跨layer复用，有launch成本。
- 7785同时修SM120两处真实shared-memory race：ldmatrix未完成就release导致TMA覆写，及QK读/后块写未同步；补fence/barrier。作者repeated-call和old-call bitwise检查支持其受测条件，未由本任务运行。表内RTX PRO6000单seq new8K paged比packed+copy更慢（speedup0.940 fp32/0.910 bf16），其它形状才有收益；数据为first run/CUDA graph、q/k/v heads16/16/32、dim128/page1024/torch2.14.1+cu130，不能外推请求SLO。packed buffer>2^31 elements的host marshalling限制在部分kernel仍存在，不说“大offset全解”。
- [5073](https://github.com/flashinfer-ai/flashinfer/pull/5073) merged Oct20：materialize固定token边界state，由较早checkpoint重放ring所需前缀到独立dst，source/ring只读。例如checkpoint120/ring121～129，要128只折前8项，必须在下一flush越过128之前调用；不把最终129state向前截断。SM90+、K=V128及state/ring dtype约束留原说明，作者B200内核时间不当E2E收益。
- [6047](https://github.com/flashinfer-ai/flashinfer/pull/6047) merged Oct16，EP公共接口迁移：`MoeAlltoAll/MnnvlMoe`移除，`NVLinkOneSidedAlltoAll/CakeAlltoAll/...`承接；共享workspace同一时间只能一轮，checkpoint_prepare/restore collective且需保虚拟地址/endpoint identity，不由恢复API名字推所有graph复原。release还要求cuDNN frontend>=1.32/CuTe DSL>=4.8，stale cubin/JIT wheels被忽略并回JIT/on-demand下载，升级应refresh kernels；experimental源码不由PyPI stable wheel保证。

Books建议：**仅报告**release-specific页池/迁移与已披露kernel反侧，不把较早PR机制重计为本周新长期知识。Ch51 66–105已有prefix/state恢复与较早checkpoint replay分责，可支持狭义已有覆盖；direct pool、partial-page可写资格与SM120 fence是本release实现事实，不冒称都已写书。RC不授0.7.3 benchmark重复跑过或所有deterministic路径已验证。

## I4 — Transformers v5.22.2

[release](https://github.com/huggingface/transformers/releases/tag/v5.22.2)，`published_at=2026-11-06T15:43:27Z`，日期11-06。完整core只有两项，均已必要审阅。

- [50431](https://github.com/huggingface/transformers/pull/50431)、[实际diff](https://github.com/huggingface/transformers/pull/50431.diff)，merged11-06。Jinja minimum3.1.6并保ImmutableSandboxedEnvironment；`dict` global改limited callable/fromkeys，namespace拒`_`前缀属性；conversations/tools/documents/kwargs经`_plain_template_data`重建plain data，非plain rich objects化惰性类型占位，减少其方法/属性暴露。实际diff还处理numpy scalar、dataclass/Pydantic；这不是“只升级依赖”，会改变靠rich-object方法和underscore namespace的自定义模板兼容性。PR作者CPython说明仅作其动机，不重复未经官方CPython核验的漏洞版本结论。本次未运行恶意模板或复现测试，不授沙箱普遍不可逃逸。
- [50281](https://github.com/huggingface/transformers/pull/50281)、[实际diff](https://github.com/huggingface/transformers/pull/50281.diff)，merged11-03。rank仍bind local device；只有backend==nccl时将device_id传processgroup。DeviceMesh见bound_device_id会用split_group，而Neuron等backend不支持，这是具体兼容因果，不是CPU以外都无设备绑定，也不证明所有其它backend已验。

Books建议：**仅报告**patch实施和自定义模板/分布式升级边界；归属`PLATFORM-SECURITY` [Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md)，没有据该章包含沙箱就误写具体已有覆盖。若root选择新增长期讲解，应另作必要owner/相邻章节比较，而非把5分patch默认转全章深审。

## I5 — Ray 2.60.0 与2.59.1

[2.60.0](https://github.com/ray-project/ray/releases/tag/ray-2.60.0) `published_at=2026-11-04T02:08:53Z`，[2.59.1](https://github.com/ray-project/ray/releases/tag/ray-2.59.1) `published_at=2026-11-04T08:13:40Z`；两者日期11-04。已读Highlights、Data与Serve核心/安全、2.59.1全部短说明，不将RLlib/连接器普通接线逐PR扩扫。

- [66042](https://github.com/ray-project/ray/pull/66042)、[diff](https://github.com/ray-project/ray/pull/66042.diff)，merged Sep11，外部Arrow reader读到`ray.data.arrow_pickled_object`列会在访问时unpickle，不能以Arrow/Parquet容器名推安全。实际diff新增BigQuery/ClickHouse/Databricks/HF/Iceberg/LeRobot gate；LeRobot第三方metadata materialization前先读footer schema，以empty_table过gate，不先物化再拒。与release提到的Delta Sharing修复共同属于逐reader覆盖，不证明整个生态所有reader完备。
- 已实际读[精确tag helper](https://github.com/ray-project/ray/blob/ray-2.60.0/python/ray/data/_internal/object_extensions/arrow.py)24–67：递归查nested/extension/dictionary列，默认raise；`RAY_DATA_AUTOLOAD_PICKLE_OBJECT_SCALAR=1`显式opt-in使helper no-op，因此“Ray永不unpickle”错误。测试/作者安全断言不代本次复现；部署应在数据来源信任与显式opt-in范围内解释。
- [66290](https://github.com/ray-project/ray/pull/66290) merged Sep23：rolling update达到startup/health failure阈值后进入terminal DEPLOY_FAILED，保留存活old replicas继续路由，且checkpoint跨controller restart维持；target deploy改变才重启更新。小deployment仍可在达到threshold前丢尽旧副本，不是零停机保证。
- [66267](https://github.com/ray-project/ray/pull/66267) merged Oct15：max_surge_percent默认0保旧stop-then-start；显式surge先start再stop，足够replacement运行才退旧，资源不足保old并等待，whole-gang round-up会增临时资源。failure-stop与surge互补，不能把failure阈值当容量预算或“恢复了旧revision”。作者unit/E2E tests是其报告，未由本任务执行。
- 2.59.1的CA/pip/certifi/virtualenv捆绑更新说明指出只升OS CA不涵盖工具vendored trust-store；本次仅采打包清单与层次边界，不重复未经其它原始权威核验的CA compromise或CVE安全结论。aiohttp/yarl更新为版本事实；patch的request-router proxy scale-down/data metadata修正不另计family或普遍调度机制。

Books建议：**仅报告**release升级/局部安全与可用性合同。`PLATFORM-PRODUCTION` [Ch73](../../../../../books/part-06-ai-infrastructure/73-production-best-practice.md)85–109已有target-runtime/failure tests、canary/blue-green/rollback及GPU容量成本，但并未因此声称Ray具体threshold state machine已有覆盖；本周未发现足够理由重写通用发布链。root若采survivor/threshold区别作长期补充，应以同一owner比较后决定，不把原PR早公开当本周机制首发。

## 受限断言与交接

本文件作者没有运行GPU、复现benchmark、部署服务、执行攻击或下载模型。所有测试/性能数字均保作者、精确配置及反侧身份。所读diff/代码只是静态实现证据，不授编译/完整依赖兼容/生产可用性。

必要外部缺口：无尚未取得而决定本文件采用命题的原件。保留的限制不是“已证明无遗漏”：普通commits不穷尽、FlashInfer RC上游changelog自截断、vLLM tag/name/artifact命名矛盾不用于正式可安装结论。恢复只在具名release/原件变化、真实新版artifact验证或root复核发现的具体遗漏处进行，不扩大其它周。

已由root实际读五family并接受准入/必要反侧及仅报告建议，两处版本/快照措辞按其独核窄纠。本作者范围已交接；后续11-08 Daily精确事件去重、最终Books处置与报告写入由root统一。本文件不预标任何Books实际整合或周报完成。
