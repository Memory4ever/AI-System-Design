# Weekly Research — 2024-W13

**规范：** V3
**窗口：** 2024-03-24 ～ 2024-03-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:43:07+08:00

## 1. 结论

本周三个确版差额均已深入审阅并经独立复核：FSDP 放宽二维布局的完整状态字典入口、Transformers 从原 tokenizer 保存特殊 token 身份、vLLM 把已算前缀交给 worker 而只前填后缀。三者都有具体 Books 覆盖，不重复写入；不把通过入口当成恢复、行为等价或运行性能验收。Mistral 托管 JSON 输出扩大模型范围但非新解码机制；已有 Daily 的评测、权重和运行时差额不再立项。

## 2. 来源覆盖

[03-25～03-31 的七份已验 Daily](../_sources/DAILY_REUSE.md#2024-w13)各自的窗口、采用与 §5 有效；只复用有实际触发的[具名入口](../_sources/DAILY_TRIGGERS.md)。周频检查分[机构原件历史层](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[工程正式 A](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[正式 B](../_sources/RELEASES_B.md#2024-03)和[包分发](../_sources/PYPI.md#2024-w13)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日原官源及各日报已判断的具名项 | 已检查 | 仅实际读取范围 |
| SRC-ANTHROPIC | 七日 Research、News 范围 | 已检查 | 不代历史镜像 |
| SRC-GOOGLE-AI | 五日已核；03-27、29 含 Papers 目录与 DTV 旧稿线索 | 受阻 | 对应日的确版原稿或可定日清单 |
| SRC-META-AI | 六日已核；03-30 G-HOP 摘要和 xFormers 具名 | 受阻 | 03-29 的确版首发正文及同期 FAIR 切片 |
| SRC-QWEN | 七日，含 03-28 MoE 官稿的已验处置 | 已检查 | 不外推组织仓所有变更 |
| SRC-DEEPSEEK | 五日查，03-27、30 只有具名仓旧线 | 受阻 | 相应的三月历史公开档 |
| SRC-MOONSHOT | 七日查当前目录与当时具名发布 | 受阻 | 所列三月日期的同期技术实件 |
| SRC-TENCENT-HUNYUAN | 七日按用户授权暂停 | 受阻 | 仅待明确恢复授权 |
| SRC-ZAI | 两日检查，余五日历史目录缺 | 受阻 | 对应日官方可定日目录，非现里程碑 |
| SRC-BYTEDANCE-SEED | 七日继承可见 47/52 篇论文及 2/31 博文 | 受阻 | 未返回实体的日期索引或确版 |
| SRC-BAIDU-ERNIE | 两日检查，余五日缺历史分段 | 受阻 | 同期具名技术稿，不用后来版本倒填 |
| SRC-XIAOMI-MIMO | MiMo 官方公开发布线晚于本窗 | 不适用 | 不外推其它小米研究 |
| SRC-MINIMAX | 七日历史线索，仅可见部分 | 受阻 | 同期中英文技术档实际原件 |
| SRC-ARXIV | 七日已验公告与合同主题、具名修订 | 已检查 | 保留日级日期及暂停，未做 Catchup |
| SRC-MISTRAL | 03-24 Base 已归 03-25 Daily，03-28 JSON 接口扩围见原件 | 已检查 | 输出语法非 schema、工具调用或引擎升级 |
| SRC-AI2 | 03-20 RewardBench 在前窗，目录到 2024 分组 | 已检查 | 项目卡年份不代正文公开日 |
| SRC-BLACK-FOREST-LABS | 08-01 官方公开发布线 | 不适用 | 仅注册机构线 |
| SRC-PHYSICAL-INTELLIGENCE | 可见早期技术目录到 10-31 | 受阻 | 早期可定日官档 |
| SRC-WORLD-LABS | 12-02 可定日技术档为当年可见最早 | 受阻 | 三月机构原件，不转用个人演讲 |
| SRC-SSI | 公开 Updates 可见融资 | 受阻 | 同期技术档或带日期启动原件 |
| SRC-REFLECTION-AI | 现站最早可见主题止于 2025 | 受阻 | 三月同期历史索引 |
| SRC-AMI-LABS | 2026-03-10 公开启动 | 不适用 | 限该机构发布线 |
| SRC-THINKING-MACHINES | 官方 Blog 和 News 可见 2025 以后 | 受阻 | 同期目录或可证公开起点 |
| SRC-PRIME-INTELLECT | 官方 Blog 实得最早 04-23 | 受阻 | 三月可定日技术原件 |
| SRC-SAKANA-AI | 03-21 演化合并属前窗，原 Blog 夹查 | 已检查 | 只限已有公开目录 |
| SRC-RECURSIVE | 2026 公开项目线 | 不适用 | 不判其他机构/个人早期发表 |
| SRC-MIND-LAB | Updates 公开自我介绍 2025-12-01 | 不适用 | 限所登记的技术发布线 |
| SRC-SAND-AI | 可得最早 Research 2025-04-21 | 受阻 | 同名以机构与作者原件核 |
| SRC-EVERMIND | Blog 档案现可见最早 2025-11-18 | 受阻 | 三月无原始历史档 |
| SRC-METR | 02-29 与下一期公开目录夹界 | 已检查 | 目录范围，不取操作性任务内容 |
| SRC-PYTORCH | A 唯一同窗 v2.2.2，03-28 正式对象及首件包，定点 #120837 | 已检查 | 不用本版替任意拓扑回归 |
| SRC-MEGATRON-LM | 正式 03-23 `core_v0.5.0` 和 04-20 `core_v0.6.0` 夹窗，无同窗包 | 已检查 | 只限可见对象/包 |
| SRC-DEEPSPEED | 正式 03-08 v0.14.0 和 04-16 v0.14.1 夹窗，无同窗包 | 已检查 | 不扫普通提交 |
| SRC-VERL | 原公开首个正式对象 v0.1rc 为 11-01 | 已检查 | 仅实际公开 Release |
| SRC-VLLM | A 唯一本窗 v0.4.0 03-30；包 03-31 归隔周 | 已检查 | 新交付与既有 PR 分层，不推性能 |
| SRC-SGLANG | 03-11 v0.1.13 至 05-14 v0.1.16 正式夹窗；本窗 PyPI 无新 | 已检查 | 03-23 分发不倒算正式对象 |
| SRC-TRITON-LANGUAGE | A 正式对象到 2025，包本窗无新 | 受阻 | 旧裸 tag 仍须同期公开时间 |
| SRC-FLASHINFER | 03-08 v0.0.3 与 05 月下一正式对象夹窗 | 已检查 | 限已读列表 |
| SRC-NCCL | 厂商说明、分发、八个具名旧对象 404 | 受阻 | 具名同版公开时钟，不作未发行判断 |
| SRC-HF-TRANSFORMERS | B 正式 v4.39.2 03-29、同日包、确版 converter | 已检查 | 不声称任意 tokenizer 等价 |
| SRC-KSERVE | 02-26 v0.12.0 到 04-23 v0.12.1 夹窗 | 已检查 | 限正式目录与包 |
| SRC-RAY | 03-22 2.10.0、04-18 2.11.0 夹窗，无同窗包 | 已检查 | 限实际 B 正式对象和分发 |
| SRC-MCP | 注册协议和官方 SDK 均为晚出 | 不适用 | 不外推其它早期工具协议 |
| SRC-LLAMA-CPP | 03-26、29、31 三日实际主线与固定身份 | 已检查 | 只复用命中切片 |
| SRC-MLCOMMONS | [03-28](../../03/28/README.md#2-来源覆盖)与[03-30](../../03/30/README.md#2-来源覆盖) 的 Inference 4.0 | 已检查 | 不重收同版，不查未触发日 |
| SRC-OPENREVIEW | 03-28、29、30 三个日级具名切片 | 受阻 | 仅原身份确版/日期；暂停不重开 |
| SRC-TENSORRT-LLM | [03-28](../../03/28/README.md#2-来源覆盖)的 MLPerf 提交触发具名实现 | 已检查 | 不将组合与基础 TensorRT EA 当此项目新版本 |
| 表外：[NVIDIA TensorRT](https://github.com/NVIDIA/TensorRT/blob/main/CHANGELOG.md#1000-ea---2024-03-27) | 03-28 已处理基础编译器 10.0 EA | 已检查 | EA 说明与后出 OSS tag/GA 时钟分开 |
| 表外：[Stability AI](https://stability.ai/news-updates/introducing-stable-code-instruct-3b) | [03-26](../../03/26/README.md#2-来源覆盖)及[03-27](../../03/27/README.md#2-来源覆盖)的确版技术披露 | 已检查 | 不将官页结构化日期倒作权重上传 |
| 表外：[NVIDIA Toronto](https://web.archive.org/web/20240322092033id_/https://research.nvidia.com/labs/toronto-ai/LATTE3D/) | 复用 03-26 对 LATTE3D 原快照的比较 | 已检查 | 不重报同核心 |
| 表外：[Amazon Science](https://www.amazon.science/blog/updating-large-language-models-by-directly-editing-network-layers) | 复用 03-26 区分 MEND 旧研究与转述 | 已检查 | 限具名对照 |
| 表外：[Databricks DBRX](https://www.prnewswire.com/news-releases/databricks-launches-dbrx-a-new-standard-for-efficient-open-source-models-302100601.html) | 03-28 同日官稿及后续技术证据 | 受阻 | 技术披露可用，匿名权重获取仍隔离 |
| 表外：[xFormers](https://github.com/facebookresearch/xformers/releases/tag/v0.0.25.post1) | 03-30、31 的同版 GitHub 发布与次日 wheel | 已检查 | 兼容性事件不重复入选 |
| 表外：[Graphcore](https://graphcore-research.github.io/2024-03-30-potm/) | 03-31 复用综述而非新技术工作 | 已检查 | 限所列原件 |
| 表外：[Hugging Face](https://huggingface.co/) | 03-31 Smaug 具名衍生工件 | 已检查 | 不据此认定新机制，不全站扫描 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PyTorch v2.2.2](https://github.com/pytorch/pytorch/releases/tag/v2.2.2) | 2024-03-28 | 删除二维 FSDP/完整 state dict 的通用禁止并调整 DTensor 发出条件；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难) 的状态身份、保存归属和恢复验证 |
| [Transformers v4.39.2](https://github.com/huggingface/transformers/releases/tag/v4.39.2) | 2024-03-29 | slow→fast 迁移从源 tokenizer 读 id 对应特殊符号；2+2+2=6 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#special-tokens-是协议不是普通文本) 的协议和 Ch59 制品身份 |
| [vLLM v0.4.0](https://github.com/vllm-project/vllm/releases/tag/v0.4.0) | 2024-03-30 | 正式交付显式 APC 开关与确版后缀执行边界；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，Ch47/50 分担物理页和执行；Carver 独立核对，不重复写 |

## 4. 证据与知识整合

### [PyTorch v2.2.2](https://github.com/pytorch/pytorch/releases/tag/v2.2.2)

[#120837 原差分](https://github.com/pytorch/pytorch/pull/120837.diff)移除 FULL 路径的 parent-mesh `RuntimeError`，旧测试删两条 FULL + DeviceMesh 的 warning 断言；`LOCAL_STATE_DICT` 的明确拒绝仍在。[确版权重 `_set_use_dtensor`](https://github.com/pytorch/pytorch/blob/v2.2.2/torch/distributed/fsdp/_state_dict_utils.py#L791-L804)与[优化器对应选择](https://github.com/pytorch/pytorch/blob/v2.2.2/torch/distributed/fsdp/_optim_utils.py#L2071-L2088)仍区分 FULL 与 SHARDED 的返回制品，不是“所有 FULL 返回 DTensor”。FULL 下权重 [rank0 过滤](https://github.com/pytorch/pytorch/blob/v2.2.2/torch/distributed/fsdp/_state_dict_utils.py#L185-L212)与[优化器保存归属](https://github.com/pytorch/pytorch/blob/v2.2.2/torch/distributed/fsdp/_optim_utils.py#L1917-L1935)不能互当证明。未运行测试，不推所有二维拓扑和恢复结果；Ch35 已有覆盖。

### [Transformers v4.39.2](https://github.com/huggingface/transformers/releases/tag/v4.39.2)

[#29797 原差分](https://github.com/huggingface/transformers/pull/29797.diff)中 Llama slow→fast converter 的 vocab 头从原 tokenizer 取 0/1/2 的符号；在 BPE 分支注册 `AddedToken` 也取同来源，不写死默认内容。[确版 LLaVA 测试](https://github.com/huggingface/transformers/blob/v4.39.2/tests/models/llava/test_modeling_llava.py#L580-L604)断言的是 `tokenize()` 输出的字符串列表，特定空白仍分别处理，不据此推数字 ID 或往返逐位相同。Ch11 的 special token 协议与 Ch59 的制品身份已有覆盖。

### [vLLM v0.4.0](https://github.com/vllm-project/vllm/releases/tag/v0.4.0)

固定 0.4.0 以完整块前缀加 LoRA ID 作匹配输入，Block Manager V1 只交连续已算块并排除末块，worker 对应裁去已算前缀而继续构造真实后缀位置；它是旧实验手动缓存的正式自动化路径，非首次发明分页或通用缓存语义。Carver 以非作者核对 sequence、block manager、scheduler 和 worker；提前标记依赖实例执行失败后不在原地续算，不代表 GPU 完成回执。滑窗和 chunked prefill 有拒绝/排除，旧 V2 block manager 不支持该开关。Ch45/47/50 已分别解释状态身份、物理页和复用执行，不为旧版行为单独写入。仍只把 03-30 认作正式对象时钟，[确版与发布时钟](_sources/FIRST_PASS.md#vllm-v040a-恢复后新确认的周内正式对象)不移入 03-31 包窗。

[03-27 的 Data Mixing Laws](../../03/27/README.md#4-证据与知识整合)用目标训练检验配方外推，[03-28 的 MLPerf 4.0](../../03/28/README.md#4-证据与知识整合)以真实负载、协议、质量线限定服务比较。两条链共同说明先确认可比较输入再评估结果，训练配方外推和服务规格不能相互代签。只复用日级结论。

## 5. 缺口与下一步

**本窗终态保留项：** 日级受限身份、DTV 早稿、可定日 G-HOP 精确正文、DBRX 同版权重可得性、Triton 裸 tag、NCCL 具名旧版发行日期和真实早期机构档案仍缺。按各 §2、日级 §5 原件定点重开；明确暂停条目只等授权。不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：Carver（非本周作者、非 Books 写入者）

结论：通过

逐份核对 03-25～03-31 Daily 实际窗口、§5 和独立回执，核周频目录止点、正式 Release A/B 与包时钟、实际 MLCommons／TensorRT-LLM／llama.cpp／OpenReview 触发。全部三件核了确版和 Books 处置：PyTorch 区分已删 FULL warning 断言及 parent-mesh guard、仍保留的 LOCAL 拒绝、权重和优化器的 rank0 分工；Transformers 核源符号、BPE 注册范围及 LLaVA 字符串而非数字 ID 的反例；vLLM 核显式 APC、仅复用连续已算前缀、末块保护和调度提前标记假设，确认不重复计分、不把 03-31 包日移进本周。Ch35、Ch11/59、Ch45/47/50 各有具体覆盖，无本周 Books 写入或历史回归实跑。

分层回读六类代表处置：接口扩围（Mistral JSON）、同核早稿（LATTE3D）、旧机制转述（MEND）、同版分发（xFormers）、窄既有评测/实现复用（MLPerf 与 TensorRT-LLM，另分表外基础 TensorRT EA）、普通综述或制品（Graphcore、Smaug）。另核 DTV/G-HOP 日期、DBRX 权重、Triton/NCCL 和暂停授权为原件缺口，仅保隔离与重开条件。未重扫所有榜单，不将抽检或缺口改写为完全覆盖。

V3 结构、本地引用路径与空白检查通过。
