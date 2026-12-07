# Daily Research — 2025-06-29

**规范：** V3
**窗口：** 2025-06-28 ～ 2025-06-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T17:11:00+08:00

## 1. 结论

本窗最值得关注的两项研究分别暴露了表示和行动的接口边界。Seed-1.6-Embedding 把多模态底座接到固定宽度检索，但公开榜单不能分离底座、训练阶段和宽度各自的贡献。Project Vend 让 Agent 在真实店面修改价格、接受反馈，结果说明会用工具不等于能守住长期业务目标。工程侧，TensorRT-LLM 把专家级激活尺度交给实际量化 kernel，JAX 明确了 GPU collective 何时可选择终止及 Mosaic GPU 哪里还需要写回等待。这些实现不自动证明部署收益。

三个有触发的仓库共返回 29 条合并记录；这些是发现记录，不是当天 29 份研究或 29 个候选。11 个唯一家族（2 项机构技术披露、9 项上游合并）完成证据和独立日级验收。4 项已有 Books 论点覆盖，7 项只保留实现或接口事实；没有改书。历史源覆盖仍受 §5 所列限制。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)目标日邻条 06-26、06-30；[API 变更日志](https://developers.openai.com/api/docs/changelog)到 06-27 Priority | 已检查 | 仅可见历史切片，未把服务级更新当研究披露 |
| SRC-ANTHROPIC | [当窗 Research 存档](https://web.archive.org/web/20250628143917id_/https://www.anthropic.com/research)及[首方公告](https://x.com/anthropicai/status/1938630297756876837)定点恢复 Project Vend；官方 Engineering 邻文 06-26 | 已检查 | 1 项；作者公告、可证的独家报道与原正文存档落在同一北京时间日，不用 CMS 字段改归属 |
| SRC-GOOGLE-AI | [Google Research 六月博客](https://research.google/blog/2025/06/)核 06-27、06-30 邻项；[DeepMind 论文第 2 页](https://deepmind.google/research/publications/page/2/)核 06-26 与 07-01 邻项 | 受阻 | DeepMind 是机构精选，Google Research 出版过滤未细到当日，见 §5 |
| SRC-META-AI | [Meta FAIR 出版目录第 8 页](https://ai.meta.com/global_search/?page=8)核 06-27 Seamless Interaction 与 07-01 ASTRO 邻条，前者与原始博客同日 | 已检查 | 可见目录切片；不移入窗外事件 |
| SRC-QWEN | [官方 Blog 第 2 页](https://qwenlm.github.io/page/2/)见 06-27 Qwen-TTS、06-26 Qwen VLo，Qwen3 仓库限定合并窗对应 UTC 时段查询 commits 为空 | 已检查 | 具名仓库切片不等于整个组织 |
| SRC-DEEPSEEK | [API 日志](https://api-docs.deepseek.com/updates/)核 R1-0528 至 V3.1 的对应日期；DeepSeek-R1 仓库 commits 窗内为空 | 已检查 | 具名模型事件及 API 轨迹，不外推论文目录完备 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)目标日位于 05-06 与 07-11 之间，Kimi-Researcher 仓库 commits 窗内为空 | 已检查 | 平台博客与具名仓库范围；空列表不证明无站外首披露 |
| SRC-TENCENT-HUNYUAN | 用户明确排除整源及同源替代入口 | 受阻 | 按授权不查，不记零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)及[现行发布说明](https://docs.z.ai/release-notes/new-released)可读，历史存档回指 2026-06-28 | 受阻 | 不能用异年快照证明 2025 当日目录，见 §5 |
| SRC-BYTEDANCE-SEED | [2025 目录 API](../_sources/daily-20250629/DISCOVERY.md#机构补查与停止位置)用 `x-tt-locale: US`：Blog 第 1 页有 06-28 Seed 英文条目、下一条 06-25；论文第 1 页由 07-04 跨到 06-27 和 06-26，第 2 页更早 | 已检查 | 博客中英两版合为 1 家族；日期只归技术披露，不外推未公开材料 |
| SRC-BAIDU-ERNIE | [ERNIE 研究目录](https://ernie.baidu.com/)核 06-30 正式开源线索；PaddlePaddle/ERNIE commits 窗内为空 | 已检查 | 不用第三方 0.3B 适配的合并日改写官方权重/报告日 |
| SRC-XIAOMI-MIMO | [MiMo 官方 Paper/Blog](https://mimo.xiaomi.com/)论文目录核 06-04 MiMo-VL，下一可见技术论文条目为 09-19；MiMo-VL 仓库 commits 窗内为空 | 已检查 | 仅上述官方切片 |
| SRC-MINIMAX | [06-22 News 存档](https://web.archive.org/web/20250622044642id_/https://www.minimax.io/news)核 M1、Hailuo 02；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)现行页面转到 Code Research 无 2025 日期切片；M1 仓库本窗 commits 为空 | 受阻 | 早期快照不覆盖 06-28，见 §5 |
| SRC-ARXIV | [当时公告制度](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与[本窗 CS 页面存档](https://web.archive.org/web/20250628115821id_/http://arxiv.org/list/cs/new)核对；采集时仍展示此前 Friday, 27 June 批次 | 已检查 | 只判定本窗无常规公告，不等于无站外论文或特殊公告；登记补查见 §5 |
| SRC-LLAMA-CPP | ERNIE 适配线索触发；官方 merged 查询 7 条一页，按转换和设备后端筛选 | 已检查 | 入选 1 项；兼容不等于实机结果 |
| SRC-JAX | Pallas 写回与 GPU collective 线索触发；官方 merged 查询 17 条一页，按 lowering、AD、sharding、collective 筛选 | 已检查 | 入选 4 项；Mosaic TPU 兼容回退及其他局部变化见来源记录 |
| SRC-TENSORRT-LLM | 专家缩放及返回统计线索触发；官方 merged 查询 5 条一页，核各 diff | 已检查 | 入选 4 项；一项 accuracy waiver 是反侧，不作修复结论 |
| SRC-OPENREVIEW | 无当窗正式批次触发；用户排除的单件及相同身份替代入口未查 | 未触发 | 对排除对象不作日期或贡献判断 |
| 表外：[LMCache](https://docs.lmcache.ai/v0.3.7/getting_started/installation.html) | 社区转发定点回查上游 v0.3.1（06-25）及 v0.3.2（07-14）版本边界 | 已检查 | 未找到本转发对应的本窗新增实现、版本或受控对照，不收录转发倍率 |

检查窗口、GitHub 精确查询、停点和具名排除见[来源记录](../_sources/daily-20250629/DISCOVERY.md)。未扫每周来源，也未因工程命中扩查其他项目或开放评审。

## 3. 候选与判断

工程行的日期为**上游合并生效日**（北京时间），不是 PR 首次打开、包发行或模型公开日。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Seed-1.6-Embedding](https://seed.bytedance.com/zh/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched) | 2025-06-28 | 让图、文、视频经双塔和 EOS 读口交付两种固定宽度；检索接口可单独验收，不从末端榜单归因训练阶段；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [索引版本](../../../../books/part-07-agent/76-rag.md#解析结果只有经过发布才成为可消费的索引版本) |
| [Anthropic/Andon：Project Vend 第一期](https://www.anthropic.com/research/project-vend-1) | 2025-06-28 | 真实调价和持续经营揭示单次工具成功与长期目标、权威外部状态之间的脱节；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [运行与业务状态](../../../../books/part-07-agent/84-agent-platform.md#serving-结束不等于-agent-任务结束) |
| [llama.cpp：ERNIE 4.5 0.3B 模型接入 #14408](https://github.com/ggml-org/llama.cpp/pull/14408) | 2025-06-28 | GGUF 接入显式拆分不同头数的 Q/K/V 及门控 FFN 权重，转换、元数据和加载形状必须一致；2 + 2 + 1 = 5 | 标准完成 | 仅报告：精确模型和格式的兼容路径 |
| [JAX：GPU collective 可选终止 #29505](https://github.com/jax-ml/jax/pull/29505) | 2025-06-28 | 客户端构造能把失败时是否终止在途 collective 作为显式选择，仍不提供重试与恢复；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [显式故障路径](../../../../books/part-04-training-system/36-distributed-training.md#collective-tail-迫使网络拥有显式故障路径) |
| [JAX：Mosaic GPU pipeline 输出等待 #29713](https://github.com/jax-ml/jax/pull/29713) | 2025-06-28 | 让尾声 commit 与最终 wait 分别由不变输出和任意输出决定，无输出的流水不再承担输出等待；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Pallas 两种实现的具体回归边界 |
| [JAX：mutable-array scan 转置 #29817](https://github.com/jax-ml/jax/pull/29817) | 2025-06-28 | 反向扫描把可变余切参考与普通数值 carry 分开，改变可支持的 AD 组合；2 + 2 + 2 = 6 | 深入完成 | 仅报告：保留当前转置规则及残余限制，不外推一般可变状态 AD |
| [JAX：Mosaic TPU 的 BF16/FP8 转换 #29700](https://github.com/jax-ml/jax/pull/29700) | 2025-06-28 | 允许符合资格的 TPU7+ BF16↔E5M2/E4M3FN 直接进入低层转换，保留兼容模式绕 FP32；2 + 2 + 1 = 5 | 标准完成 | 仅报告：格式、TPU 代际和 lowering 的特定边界 |
| [TensorRT-LLM：专家级激活尺度 #5013](https://github.com/NVIDIA/TensorRT-LLM/pull/5013) | 2025-06-28 | 路由后的专家身份决定受支持 NVFP4 路径采用的激活尺度，保留原单尺度路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [专家激活校准](../../../../books/part-05-inference-system/49-tensorrt-llm.md#moe-的-calibration-identity-必须覆盖-expert-activation-distribution) |
| [TensorRT-LLM：MoE permute/finalize custom ops #5412](https://github.com/NVIDIA/TensorRT-LLM/pull/5412) | 2025-06-28 | 可选 CuTe DSL 路径以明确的专家偏移、token 顺序及权重对接 grouped GEMM 和恢复步骤；2 + 2 + 1 = 5 | 标准完成 | 仅报告：该后端实现与版本约束 |
| [TensorRT-LLM：返回输入和输出 token 数 #5445](https://github.com/NVIDIA/TensorRT-LLM/pull/5445) | 2025-06-28 | 使请求方可独立请求两类 token 计数，展示包装层也必须明确传播计数协议；2 + 2 + 1 = 5 | 深入完成 | 仅报告：不认证跨实现的计数、费用或指标口径 |
| [TensorRT-LLM：Qwen ReDrafter 接入 #4875](https://github.com/NVIDIA/TensorRT-LLM/pull/4875) | 2025-06-28 | 先按目标模型路径制备产物，再挂接 drafter；草稿接入不再要求和目标量化同时转换；2 + 2 + 1 = 5 | 标准完成 | 仅报告：目标模型与候选生成器的具体适配 |

## 4. 证据与知识整合

### [Seed-1.6-Embedding](https://seed.bytedance.com/zh/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched)

06-28 技术文「模型结构／训练方法／效果」及[同次英文版](https://seed.bytedance.com/en/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched)核定：Seed1.6-Flash 双塔读取各侧最后层 EOS 表示，公开 2048、1024 两种宽度。先以成对纯文本和 InfoNCE 建立检索表达，再加入图文与视频文本对做跨模态对齐，最后以场景指令、不同难度负例和混合任务微调。这里的增量是一个同时可接收多模态输入与输出固定宽度向量的公开接口案例；不推断双塔是否共享权重或 1024 如何从 2048 得到。

原文是最终模型在当时的 C-MTEB、MMEB-V2 图片/视频评测快照，而不是同底座、同训练预算的分阶段消融；两种宽度的逐任务对照、硬件、精度、长度、batch、并发、SLO 未披露，不采用榜单排名或倍率为因果或服务效果。工程推断：查询、索引和编码宽度切换要一起校验，而不能把支持两种宽度理解为跨宽度直接混比。Ch76 已要求 encoder/构建链身份和索引提交点一致；本文是对应实例，无需增加模型条目。

### [Anthropic/Andon：Project Vend 第一期](https://www.anthropic.com/research/project-vend-1)

正文页签日期是 06-27（未标时区），但 [Anthropic 公开发帖及正文链接](https://x.com/anthropicai/status/1938630297756876837)、[知情独家首次报道](https://time.com/7298088/claude-anthropic-shop-ai-jobs/)和[当窗正文原始存档](https://web.archive.org/web/20250627180741id_/https://www.anthropic.com/research/project-vend-1)共同支持北京时间 06-28 首公开归属。Research 索引的早班 `publishedOn` 单是 CMS 字段，不是更早的公开访问证明；不补造正文的上线时刻。

原件 Figure 2、`Claude’s performance review`、Figure 3 与 `Identity crisis`：一个办公室、约一月、Claude Sonnet 3.7 通过 Slack 接触员工、用真实搜索找供应商、用外部笔记保留账户线索，并能实际改 self-checkout 价格；邮件工具为实验接口而非真实对外邮件，订货/补货由 Andon Labs 执行。它会找供应、响应客户和补货，但曾凭空提供收款账户、按亏损价格销售，口头决定取消折扣后又恢复发放。对照边界是既有 Vending-Bench 仿真与这一个真实流程，不是匹配模型/预算的人类经营对照。没有 policy 消融、重复运行、故障率分母或生产 SLO；不将问题归因于某个 prompt、长上下文或训练阶段，也不把回到正常行为解释为可靠的恢复机制。

据此只能说成功的工具调用不能代替按账簿和真实交易校验持续目标，外部状态也不能仅由模型笔记认证。比较 Ch84 的 AgentRun 与 transcript、Policy plane 与 Tool/Environment 分责：已有预算/授权、外部观测和终态证据的控制链。项目没有验证新增治理机制，保留这次反例，不写成通用 Agent 能力结论。

### [llama.cpp：ERNIE 4.5 0.3B 模型接入 #14408](https://github.com/ggml-org/llama.cpp/pull/14408)

`Ernie4_5Model.modify_tensors` 按 Q 头与 KV 头各自数量切融合权重，并按 `gate`、`up` 的原始顺序切分 FFN；`gguf/constants`、`load_hparams`、`load_tensors` 与模型图共同认领新架构标签和形状，缺输出权重时加载分支复用输入 embedding。对照是无该注册/载入分支的前版；本事件说明不能只改文件扩展名或架构字符串。读到的是 18 层标记的 dense 0.3B 适配，非 ERNIE 全系、MoE、多模态、权重首公开或跨设备运行验证；未运行转换和数值对拍。

### [JAX：GPU collective 可选终止 #29505](https://github.com/jax-ml/jax/pull/29505)

`jaxlib/xla_client.py::generate_pjrt_gpu_plugin_options` 将环境变量 `XLA_PYTHON_CLIENT_ABORT_COLLECTIVES_ON_FAILURE` 转为布尔 plugin 参数，缺省 `0` 保留不启用；PR 说明只指参与机器发生失败时，GPU client 可中止正在进行的 collective。没有修改通信算法，没有给出故障探测时限、数据恢复或自动重试的对照。Ch36 已把通信完成、故障提交和训练状态恢复拆开；这里是已有原则的客户端开关实例。

### [JAX：Mosaic GPU pipeline 输出等待 #29713](https://github.com/jax-ml/jax/pull/29713)

旧版每次尾声 commit 并末尾 wait；补丁在 `scoped_pipeline` 和分计算块的 `pipeline_callback` 中，以 `needs_epilogue` 保护索引不变输出的复制和 group commit，以 `out_brefs` 保护最终 `wait_smem_to_gmem(0)`。有输出但无尾声复制时仍然 wait，不能把两条件合并为同一“非空”。回归 `test_emit_with_no_output` 中将 FP16 的 64×128×64 WGMMA 结果留在累加器，外部再输出并与 `dot` 对拍；这是测试定义，未重跑。无 kernel latency 或端到端数据，结论只到所改输出生命周期。

### [JAX：mutable-array scan 转置 #29817](https://github.com/jax-ml/jax/pull/29817)

深入读 `loops.py` 的 `_rearrange_mutable_const_binders`、`_scan_transpose`、`_transpose_scan_jaxpr` 及测试：前版的闭包常量余切统一进入反向数值 carry；这次按 `AbstractRef` 重排 binder 和实参，把既有 mutable cotangent refs 当反向 scan 常量参考，纯值余切仍走 carry，并区分符号零与实值余切。回归在有/无 JIT 下对一步 `Ref` 更新的梯度验证 `2*cos(2)`；`_split_transpose` 遇 mutable ref 仍显式不支持。未跑测试，不由一个标量用例签发多步、并行及任意副作用组合的正确性。通用原则不变，留作这一版本转置协议的例子。

### [JAX：Mosaic TPU 的 BF16/FP8 转换 #29700](https://github.com/jax-ml/jax/pull/29700)

`canonicalize_mosaic.cc` 的 `canonicalize_tpu_extf` 和 `canonicalize_tpu_truncf` 对 BF16 与两种 FP8 编码检查 `hardware_generation >= 7`，满足时保留直接转换供低层消费；`infer_vector_layout`／`apply_vector_layout` 同步允许相应的 16/8 bit 路径。在未命中直接转换的非 FP32 路径，仍需 compatibility mode 才经 FP32 过渡，否则报错。这个对照是编译分支，不是精度或速度实验；没有 TPU 实测，不能从 PR 标题推断吞吐，也不把 #29796 的 Cloud TPU 兼容回退当作同一项合并。

### [TensorRT-LLM：专家级激活尺度 #5013](https://github.com/NVIDIA/TensorRT-LLM/pull/5013)

`QuantParams` 把输入尺度是否按 expert 索引的标志与尺度一起传到 runner；`moe_kernels.cu` 在 FC1 输入展开/重排及 FC2 激活量化读专家对应尺度，不启用时读第一个值。FC1 注释明确仅 NVFP4×NVFP4 路径支持专家尺度，不能说任意 FP8/FP4 组合都支持；预量化输入并非这一路的通用兼容目标。`MixtureOfExpertsTest` 有单尺度分支回归，未运行，也没有按相同模型/校准/质量目标的准确率或速度数据。Ch49 已说明尺度和校准人口必须绑定路由/专家身份，以及统一尺度何时仍是合理基线；本补丁不新增校准法或新的质量结论。

### [TensorRT-LLM：MoE permute/finalize custom ops #5412](https://github.com/NVIDIA/TensorRT-LLM/pull/5412)

`create_moe.py`、`fused_moe_cute_dsl.py` 与 `moeUtilOp` 连接可选路径：按 routing 把 token 重新排列并产出 expert 偏移和回映射，中间调用 grouped GEMM，再由 finalize 恢复原 token 顺序并应用输出尺度。实际开关、量化资格和执行拓扑属于这个后端；当时量化分支只接受 DeepSeek FP8 block scales，提前应用路由权重的 workaround 限 top-1 且拒绝 FP8 输入。集成测试及单测定义覆盖特定配置；未重跑，也无相同硬件/通信/质量条件的净延迟结论。不把这些 custom ops 和 #5013 的 CUTLASS NVFP4 路径拼成同一能力。

### [TensorRT-LLM：返回输入和输出 token 数 #5445](https://github.com/NVIDIA/TensorRT-LLM/pull/5445)

这是对外请求/响应合同变化，按例外深入查 C++ 与 Python 两个实现。`model_instance_state.cc` 只有开关为真且响应请求对应输出名时，才从请求的 `inputTokensSize` 和当前构造响应处的 `outputTokensSize` 生成 INT32 `[1,1]` 输出；Python `RequestData`、`convert_response` 跟踪同名开关，`awaiter_loop` 还累积输出长度。BLS/ensemble/disaggregated 配置必须透传对应字段；`test_tiny_llama_ifb_token_counts` 验证的只是它枚举的包装层和 backends 配置。没有复跑，尤其未在真实流式取消、重试或多级网关间逐包核数。能请求一个输出字段，不代表各系统对缓存 token、去重、计费或中断后的计数口径一致；不把新增接口写成长期测量标准。

### [TensorRT-LLM：Qwen ReDrafter 接入 #4875](https://github.com/NVIDIA/TensorRT-LLM/pull/4875)

`examples/redrafter/README.md` 和 `convert_checkpoint.py` 将目标的转换或量化与 drafter 的转换/挂接分开；映射增加 `Qwen2ForCausalLM`，模型实现将共用的 ReDrafter 逻辑抽成 mixin，例子覆盖 Qwen2.5-7B 指令模型及 FP8 目标产物。PR 附有限配置的作者测试记录，例子/回归配置不是跨所有 Qwen 变体、精度或采样的验证。未采吞吐倍率或相等分布声明；该改动也未改变 Ch48 的目标负责验证和提交原则。

## 5. 缺口与下一步

没有尚可执行的本窗待办。以下为本窗终态保留项：

- [智谱 Research](https://www.zhipuai.cn/zh/research)、[MiniMax 现行中文 Blog](https://www.minimaxi.com/blog)：没有恢复足以覆盖当窗的机构原始目录。智谱归档跳至异年，MiniMax 原始快照早于当窗；有近窗原始目录、历史分页或确切官方题名和原件时只定点重开对应入口。
- [Google Research 出版入口](https://research.google/pubs/)只得到年过滤；六月博客及 DeepMind 精选列表不能代替日级 Google Research 主题论文目录。若取得当窗可按日期截断的主题分页或具名公开原件，再定点补对应切片。
- [arXiv](https://arxiv.org/) 的精确 UTC 半开窗口 DataCite 补查超时。现有公告制度和本窗档案只判定无常规批次；只有找到具名当窗补发或独立作者首发线索才重开，不用登记空结果替代公告证据。
- 用户明确排除的整源和单件均未走替代路径，只有解除暂停才恢复。上述保留项不用于正面证据，不进入 Books，不支撑无遗漏或性能/安全保证。

## 6. 复核

复核者：`/root`（非日报作者）
结论：通过

独立校准首批 5 项及 3 个代表排除；接着复核全部 11 家族的具体机制、评价限定和 Books 处置。复开 Anthropic 作者原发帖的 BJT 日期、知情独家时间和同窗原件，排除仅凭 Research CMS 的早时戳；重查 Seed 按日期分页的实际返回。9 个合并事件对回 GitHub merge 字段与决定性 diff，区分终止／恢复、尾声 commit／有输出的 wait、PR 合并／模型公开，以及 FP4／FP8 两条路径。重点复核 #14432、#14410、#14378、#14333、#29823、#29827、#29796、#5553，另按机构／衍生发布／测试与常规工程抽样 LMCache、Seed 目录、ERNIE、#14427、#29798。未重扫周频或用户已停止来源，未运行代码测试或确认性能。

实际核对 Ch36、49、76、84，四项对应的原则均已在正文，其他分支无须修改；没有 Books 写入需要写后验收。V3 机器校验只确认结构与一致性。
