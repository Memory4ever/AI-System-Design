# Weekly Research — 2024-W34

**规范：** V3
**窗口：** 2024-08-18 ～ 2024-08-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T05:59:44Z

## 1. 结论

W34 三项独立校准已完成：动态 PP buffer、按层 KV cache device、采样快路径拒绝后的整批回退。另实测 Mixtral base 两份 tokenizer 对相同输入产生不同 IDs，只作为 W27 同家族重要修订已由非作者定点回核。Vivaria 的同期评估接口未获固定版本，按 §5 隔离；不改书稿。

## 2. 来源覆盖

逐份核验 [08-19](../../08/19/README.md)、[08-20](../../08/20/README.md)、[08-21](../../08/21/README.md)、[08-22](../../08/22/README.md)、[08-23](../../08/23/README.md)、[08-24](../../08/24/README.md)、[08-25](../../08/25/README.md) 的日期、前一北京时间自然日、完成与 §6 通过。复用 [Daily 源记录](../_sources/DAILY_REUSE.md#2024-w34)及 [实触发索引](../_sources/DAILY_TRIGGERS.md)；[本周证据](_sources/EVIDENCE.md)区分发布、分发和去重，不重跑日源。

A 组统一复用[恢复后的九个实际分页及 85 个正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)；本窗 2 个。与 [PyPI 分发](../_sources/PYPI.md#2024-w34)分别记时钟，不外推裸 tag、普通提交或未存档事件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 7 个日级目录及具名判断（[08-18](../../08/19/README.md#2-来源覆盖) 至 [08-24](../../08/25/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-ANTHROPIC | 复用 7 份来源记录（2 日已检查）；实际停点见 [08-18](../../08/19/README.md#2-来源覆盖)、[08-24](../../08/25/README.md#2-来源覆盖) | 受阻 | 08-18、08-20、08-22、08-23、08-24：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-GOOGLE-AI | 复用 7 份来源记录（2 日已检查）；实际停点见 [08-18](../../08/19/README.md#2-来源覆盖)、[08-24](../../08/25/README.md#2-来源覆盖) | 受阻 | 08-18、08-20、08-22、08-23、08-24：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-META-AI | 复用 7 个日级目录及具名判断（[08-18](../../08/19/README.md#2-来源覆盖) 至 [08-24](../../08/25/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-QWEN | 复用 7 个日级目录及具名判断（[08-18](../../08/19/README.md#2-来源覆盖) 至 [08-24](../../08/25/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-DEEPSEEK | 复用 7 个日级目录及具名判断（[08-18](../../08/19/README.md#2-来源覆盖) 至 [08-24](../../08/25/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-MOONSHOT | 复用 7 个日级目录及具名判断（[08-18](../../08/19/README.md#2-来源覆盖) 至 [08-24](../../08/25/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-TENCENT-HUNYUAN | 原 Daily 按暂停或授权范围外处置，本周未访问 | 受阻 | 仅用户明确恢复授权后重开 |
| SRC-ZAI | 复用 7 份来源记录（1 日已检查）；实际停点见 [08-18](../../08/19/README.md#2-来源覆盖)、[08-24](../../08/25/README.md#2-来源覆盖) | 受阻 | 08-18、08-19、08-20、08-22、08-23、08-24：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-BYTEDANCE-SEED | 复用 7 份来源记录（0 日已检查）；实际停点见 [08-18](../../08/19/README.md#2-来源覆盖)、[08-24](../../08/25/README.md#2-来源覆盖) | 受阻 | 08-18、08-19、08-20、08-21、08-22、08-23、08-24：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-BAIDU-ERNIE | 复用 7 份来源记录（2 日已检查）；实际停点见 [08-18](../../08/19/README.md#2-来源覆盖)、[08-24](../../08/25/README.md#2-来源覆盖) | 受阻 | 08-18、08-20、08-22、08-23、08-24：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-XIAOMI-MIMO | 复用原 Daily 的来源适用性边界（[08-18](../../08/19/README.md#2-来源覆盖) 至 [08-24](../../08/25/README.md#2-来源覆盖)） | 不适用 | 仅限所注册公开研究线，不否定其他研究 |
| SRC-MINIMAX | 复用 7 份来源记录（0 日已检查）；实际停点见 [08-18](../../08/19/README.md#2-来源覆盖)、[08-24](../../08/25/README.md#2-来源覆盖) | 受阻 | 08-18、08-19、08-20、08-21、08-22、08-23、08-24：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-ARXIV | 复用 7 份来源记录（4 日已检查）；实际停点见 [08-21](../../08/22/README.md#2-来源覆盖)、[08-24](../../08/25/README.md#2-来源覆盖) | 受阻 | 08-21、08-22、08-24：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-MISTRAL | 08-21 Mixtral base 官方提交及直接父版；两份 tokenizer JSON 已用相同输入运行对照 | 已检查 | 只证原始 JSON 的编码差异；不推 Instruct、慢 tokenizer 或模型质量 |
| SRC-AI2 | 复用 2024 Papers 主题切片与 Research 81→108；只核当窗有据入口 | 已检查 | 收录年份不等首次公开，查询限定主题 |
| SRC-BLACK-FOREST-LABS | 机构账：Research 底在 2025，官方 sitemap 恢复四篇 2024 官稿 | 受阻 | 现有四篇可定点复用，仍缺同期逐日完整档 |
| SRC-PHYSICAL-INTELLIGENCE | 官网 Research 最早可见 10-31 π₀ | 受阻 | 无同期源或可定日公开起点 |
| SRC-WORLD-LABS | 研究档最早官方技术 12-02，News 自 09-20 见外链 | 受阻 | 无本窗官方研究切片或明确起点 |
| SRC-SSI | 机构账可见融资/人事，未见对应的原始技术档 | 受阻 | 缺本窗官方技术条目或公开起点 |
| SRC-REFLECTION-AI | 机构账仅见可定日后期卡片，2024 成立旁证非技术公开 | 受阻 | 缺本窗同期一手技术档 |
| SRC-AMI-LABS | Updates 2026-03-10 Official launch | 不适用 | 限注册研究公开线 |
| SRC-THINKING-MACHINES | 共享 Blog/News 最早所见为 2025 | 受阻 | 缺可定日官方起点或本窗原档 |
| SRC-PRIME-INTELLECT | 机构账 Blog 04-23→年末→2025-01-06 的可见技术段 | 已检查 | 只覆实见档，不从当前目录排除未保留条目 |
| SRC-SAKANA-AI | 复用机构账 Blog 的 2024 条目及隔年夹界；合并同日英日文 | 已检查 | 限公开技术切片，不取范围外风险主体 |
| SRC-RECURSIVE | 官方研究公开线始于 2026 | 不适用 | 限注册公开研究线 |
| SRC-MIND-LAB | Updates 到最早 2025-12-01 Introducing Mind Lab | 不适用 | 不以母机构早期作品代替 |
| SRC-SAND-AI | Research 只见 2025-04-21 后原件 | 受阻 | 缺本窗原档或官方起点 |
| SRC-EVERMIND | Blog 所见最早定点 2025-11-18 | 受阻 | 缺本窗自有研究档或官方公开起点 |
| SRC-METR | [官目录 Vivaria](https://metr.org/research/)标 08-20，目标是会更新的站点，非固定版本 | 受阻 | 卡片认身份与标日，缺同期公开绑定的良性评估接口原件；不进入操作性任务 |
| SRC-PYTORCH | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-MEGATRON-LM | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-DEEPSPEED | 正式 v0.15.0：北京 08-23，UTC `2024-08-22T22:46:51Z`；首包 `22:48:05.491687Z`；#5481 见 §4 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-VERL | p1 触底，首个正式对象 v0.1rc 为 11-01（窗外）；本窗无分发记录 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-VLLM | 正式 v0.5.5：北京 08-24，UTC `2024-08-23T18:37:46Z`；首包 `19:28:39.295449Z`；#7137 见 §4 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-SGLANG | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-TRITON-LANGUAGE | 正式 Release 页到 2025，无 2024 对象；本窗分发账无 Triton | 受阻 | 旧裸 tag 的同期公开时钟仍缺，不以提交日期或 PyPI 代替 |
| SRC-FLASHINFER | [Release B 2024-08](../_sources/RELEASES_B.md#2024-08)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-NCCL | [B 旧档停点](../_sources/RELEASES_B.md#nccl-旧档与受阻)；已见文档与二进制时钟分别记 | 受阻 | 原 API 恢复后具名旧正式对象返回 404；缺同期可定日发行原件，不否定历史 tag 或分发 |
| SRC-HF-TRANSFORMERS | 4.44.1／4.44.2 的正式时钟与包；#32543／#32894 | 已检查 | 不重复 W33 4.44.0 cache 和 compile；限绑定路径 |
| SRC-KSERVE | [Release B 2024-08](../_sources/RELEASES_B.md#2024-08)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-RAY | [Release B 2024-08](../_sources/RELEASES_B.md#2024-08)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-MCP | [Release B 2024-08](../_sources/RELEASES_B.md#2024-08)（已达相应项目列表底），本窗无该列表对象 | 不适用 | 限注册协议/SDK 的公开发布线，不能否证通用工具机制 |
| SRC-MLSYS | 复用 [08-19](../../08/20/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| SRC-OPENREVIEW | 复用 [08-19](../../08/20/README.md#2-来源覆盖) 的原已验记录 | 未触发 | 限原记录身份、主题和已验切片 |
| 表外：[Salesforce xGen-MM](https://www.salesforceairesearch.com/opensource/xGen-MM/index.html) | 复用 [08-19](../../08/20/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[Microsoft Phi-3.5 作者卡](https://huggingface.co/microsoft/Phi-3.5-MoE-instruct) | 复用 [08-20](../../08/21/README.md#2-来源覆盖) 的原已验记录 | 受阻 | 原日级具名缺口与恢复条件见对应 §5，不扩大为常规扫描 |
| 表外：[Microsoft Phi-3.5](https://github.com/microsoft/Phi-3CookBook) | 复用 [08-21](../../08/22/README.md#2-来源覆盖) 的原已验记录 | 受阻 | 原日级具名缺口与恢复条件见对应 §5，不扩大为常规扫描 |
| 表外：[NVIDIA Research：Minitron](https://research.nvidia.com/publication/2024-08_llm-pruning-and-distillation-practice-minitron-approach) | 复用 [08-21 源窗](../../08/22/README.md#2-来源覆盖)的厂商稿、首版权重与配置，以及 [08-22 源窗](../../08/23/README.md#2-来源覆盖)的 arXiv 与机构正文同族判断 | 已检查 | 保留 08-21 已验归属；不因后续 arXiv 重新计入，也不以 10 月更新补本周证据 |
| 表外：[AI21](https://www.ai21.com/blog/announcing-jamba-model-family/) | 复用 [08-23](../../08/24/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |

## 3. 候选与判断

Transformers、DeepSpeed、vLLM 已独立校准；Mixtral 同族修订的确版映射已独立回核，整周通过。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Transformers 4.44.1：StaticCache 设备对齐](https://github.com/huggingface/transformers/releases/tag/v4.44.1) | 2024-08-21 | 按层将 K/V buffer 对齐实际 key/value 的 device 后再更新；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#kv-cache-的生命周期) 的位置、分配与生命周期 |
| [Mixtral 8x22B base：V1 tokenizer 修订](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/commit/988690dfcb44977ec67e8b7f7fb663087b4808c5) | 2024-08-21 | 重要修订：BPE merges 不变但词表映射和相同输入的 IDs 不同；[W27 同族](../2024-W27/README.md#3-候选与判断)，不重复评分 | 深入完成 | 已有覆盖： `MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#L162) 的 tokenizer/checkpoint 版本绑定 |
| [DeepSpeed v0.15.0：PP 动态形状](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.0) | 2024-08-23 | 显式 opt-in 每轮 activation 更新形状元数据并按形状/类型配接收缓冲；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md) 的 stage 边界、在途 buffer 和同步成本 |
| [vLLM v0.5.5：FlashInfer 采样快路径与回退](https://github.com/vllm-project/vllm/releases/tag/v0.5.5) | 2024-08-24 | 受环境开关与依赖条件控制地进入 fused top-k/top-p；任一拒采失败时整批重归一化重采；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限后端、随机语义与版本组合，不在 Ch44 重复泛化 |

## 4. 证据与知识整合

### [Transformers 4.44.1：StaticCache 设备对齐](https://github.com/huggingface/transformers/releases/tag/v4.44.1)

[#32543](https://github.com/huggingface/transformers/pull/32543.diff)在 `StaticCache.update` 各层缓冲按相应 K/V states 的 device 做 `.to`，并去掉未赋回的 `cache_position.to(...)`。实际复制取决于原 device，增加迁移时延/驻留，不能推出稳定地址、任意 multi-GPU layout 或 compile 组合都正确。已有 Ch45 位置和分配生命周期条件，历史兼容边界留报。

### [Mixtral 8x22B base：V1 tokenizer 修订](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/commit/988690dfcb44977ec67e8b7f7fb663087b4808c5)

[直接父版与新文件](_sources/EVIDENCE.md#mixtral-tokenizer-固定行为)的 BPE merges、Metaspace 预分词和 normalizer 不变，模型 vocab 从 32,768 到 32,000，仅查模型字典口径。固定 `tokenizers==0.21.4`、`add_special_tokens=False`，`hello world` 实测从 `[7080, 29477, 2294]` 变为 `[6312, 28709, 1526]`。这是 base JSON 的输入→IDs 反例，不是每种输入都改变或权重重发；未跑样式模板、慢 tokenizer、Instruct 或下游生成。Ch11 已解释 ID 与 embedding 行须按资产版本绑定。

### [DeepSpeed v0.15.0：PP 动态形状](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.0)

[#5481](https://github.com/deepspeedai/DeepSpeed/pull/5481.diff)增加默认关的 `PipelineModule(dynamic_shape=False)`，动态分支逐次发 dtype/ndim/shape 并检查固定 metadata buffer 大小；接收端匹配后分配或复用缓冲，动态时也依本步输出为梯度准备空间。旧固定形状仍节省反复 metadata，动态路径不等无限大小或异步正确，也无等负载速度保证。

### [vLLM v0.5.5：FlashInfer 采样快路径与回退](https://github.com/vllm-project/vllm/releases/tag/v0.5.5)

[#7137](https://github.com/vllm-project/vllm/pull/7137.diff)检查默认 0 的开关和 FlashInfer `find_spec`，启用则走 `top_k_top_p_sampling_from_probs`；只要有一行 success 为假，就用 top-k/top-p 重归一化后整批重采，不是只重采失败行。缺依赖走原路径，是另一个分支。未执行补丁测试；随机数消费和全请求代价须另外验，不套用逐位或统一加速保证。

### 跨日复用

[08-21 Daily](../../08/21/README.md#4-证据与知识整合)的激活卸载与长视频并行覆盖资源迁移与目标形状的相关责任。这里只综合：PP 元数据、静态 cache 的设备和采样回退是各自边界，不能拼接这些日稿的显存或性能数字。Jamba 当周已验日报版本处置不因缓存运行时小补丁重新归档。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理；确版回查见 §6。

**本窗终态保留项：** Vivaria 的 [08-20 官目录卡](https://metr.org/research/)落到[持续更新的文档](https://vivaria.metr.org/)，未取得可绑定该公开事件的通用评估接口/日志格式；只接受同期带日签的官方版本或同窗确版布局与发布证明，定点重开 §2 的 METR 行，不追自主操作、攻击或风险工作流。各日报具名早稿和机构日期档按所链原停点定点重开；旧 NCCL/Triton 只接同版同期原件，混元仅按原授权。不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 08-19～08-25 七份日报及 MLSys 实际触发、A/B/PyPI 确版各钟。独立读 Transformers #32543 设备绑定、DeepSpeed #5481 动态 shape buffer、vLLM #7137 批内任一失败触发整批重采；Mixtral 的两个固定官方 JSON 实取验 SHA-256，merges 相同，vocab 数与相同片段的 ID 映射一致支持作者的固定输入反例，未把其扩到整个模型。抽检 Jamba #32894 的基类构造补丁和 Vivaria 本期接口档缺口。现有 Ch11/38/45 已覆盖或仅报告，不写 Books。V3 校验通过。
