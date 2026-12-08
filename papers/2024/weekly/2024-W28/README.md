# Weekly Research — 2024-W28

**规范：** V3
**窗口：** 2024-07-07 ～ 2024-07-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T05:58:19Z

## 1. 结论

本窗三个已独立校准的事件分别是 Ray 预览正式收敛、Gemma 2 缓存与 attention 的层窗口纠错、FlashInfer decode 的空 KV 占位；另实读 07-09 SGLang wheel，新增的语言 API logprob 透传交非作者定点校准。A 正式对象为零，不否定独立分发事件；Books 均有具体对照，不改书稿。

## 2. 来源覆盖

逐份核验 [07-08](../../07/08/README.md)、[07-09](../../07/09/README.md)、[07-10](../../07/10/README.md)、[07-11](../../07/11/README.md)、[07-12](../../07/12/README.md)、[07-13](../../07/13/README.md)、[07-14](../../07/14/README.md) 的日期、前一北京时间自然日、完成与 §6 通过。复用 [Daily 源记录](../_sources/DAILY_REUSE.md#2024-w28)及 [实触发索引](../_sources/DAILY_TRIGGERS.md)；[本周证据](_sources/EVIDENCE.md)区分发布、分发和去重，不重跑日源。

A 组统一复用[恢复后的九个实际分页及 85 个正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)；本窗 0 个。与 [PyPI 分发](../_sources/PYPI.md#2024-w28)分别记时钟，不外推裸 tag、普通提交或未存档事件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 7 个日级目录及具名判断（[07-07](../../07/08/README.md#2-来源覆盖) 至 [07-13](../../07/14/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-ANTHROPIC | 复用 7 份来源记录（3 日已检查）；实际停点见 [07-07](../../07/08/README.md#2-来源覆盖)、[07-13](../../07/14/README.md#2-来源覆盖) | 受阻 | 07-07、07-08、07-09、07-13：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-GOOGLE-AI | 复用 7 份来源记录（2 日已检查）；实际停点见 [07-07](../../07/08/README.md#2-来源覆盖)、[07-13](../../07/14/README.md#2-来源覆盖) | 受阻 | 07-07、07-08、07-09、07-10、07-13：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-META-AI | 复用 7 份来源记录（1 日已检查）；实际停点见 [07-07](../../07/08/README.md#2-来源覆盖)、[07-13](../../07/14/README.md#2-来源覆盖) | 受阻 | 07-07、07-08、07-09、07-10、07-11、07-13：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-QWEN | 复用 7 个日级目录及具名判断（[07-07](../../07/08/README.md#2-来源覆盖) 至 [07-13](../../07/14/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-DEEPSEEK | 复用 7 份来源记录（6 日已检查）；实际停点见 [07-11](../../07/12/README.md#2-来源覆盖) | 受阻 | 07-11：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-MOONSHOT | 复用 7 份来源记录（6 日已检查）；实际停点见 [07-11](../../07/12/README.md#2-来源覆盖) | 受阻 | 07-11：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-TENCENT-HUNYUAN | 原 Daily 按暂停或授权范围外处置，本周未访问 | 受阻 | 仅用户明确恢复授权后重开 |
| SRC-ZAI | 复用 7 份来源记录（1 日已检查）；实际停点见 [07-07](../../07/08/README.md#2-来源覆盖)、[07-13](../../07/14/README.md#2-来源覆盖) | 受阻 | 07-07、07-08、07-09、07-10、07-11、07-13：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-BYTEDANCE-SEED | 复用 7 份来源记录（1 日已检查）；实际停点见 [07-07](../../07/08/README.md#2-来源覆盖)、[07-13](../../07/14/README.md#2-来源覆盖) | 受阻 | 07-07、07-08、07-09、07-10、07-11、07-13：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-BAIDU-ERNIE | 复用 7 份来源记录（3 日已检查）；实际停点见 [07-08](../../07/09/README.md#2-来源覆盖)、[07-11](../../07/12/README.md#2-来源覆盖) | 受阻 | 07-08、07-09、07-10、07-11：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-XIAOMI-MIMO | 复用原 Daily 的来源适用性边界（[07-07](../../07/08/README.md#2-来源覆盖) 至 [07-13](../../07/14/README.md#2-来源覆盖)） | 不适用 | 仅限所注册公开研究线，不否定其他研究 |
| SRC-MINIMAX | 复用 7 份来源记录（1 日已检查）；实际停点见 [07-07](../../07/08/README.md#2-来源覆盖)、[07-13](../../07/14/README.md#2-来源覆盖) | 受阻 | 07-07、07-08、07-09、07-10、07-11、07-13：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-ARXIV | 复用 7 个日级目录及具名判断（[07-07](../../07/08/README.md#2-来源覆盖) 至 [07-13](../../07/14/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-MISTRAL | 复用机构账公开 News 及已夹界 release notes | 已检查 | 限官方可见技术／API 档，标签与工件分别定日 |
| SRC-AI2 | 复用 2024 Papers 主题切片与 Research 81→108；只核当窗有据入口 | 已检查 | 收录年份不等首次公开，查询限定主题 |
| SRC-BLACK-FOREST-LABS | 08-01 的官方公开启动晚于本窗 | 不适用 | 限注册发布线 |
| SRC-PHYSICAL-INTELLIGENCE | 官网 Research 最早可见 10-31 π₀ | 受阻 | 无同期源或可定日公开起点 |
| SRC-WORLD-LABS | 研究档最早官方技术 12-02，News 自 09-20 见外链 | 受阻 | 无本窗官方研究切片或明确起点 |
| SRC-SSI | 机构账可见融资/人事，未见对应的原始技术档 | 受阻 | 缺本窗官方技术条目或公开起点 |
| SRC-REFLECTION-AI | 机构账仅见可定日后期卡片，2024 成立旁证非技术公开 | 受阻 | 缺本窗同期一手技术档 |
| SRC-AMI-LABS | Updates 2026-03-10 Official launch | 不适用 | 限注册研究公开线 |
| SRC-THINKING-MACHINES | 共享 Blog/News 最早所见为 2025 | 受阻 | 缺可定日官方起点或本窗原档 |
| SRC-PRIME-INTELLECT | 07-11 OpenDiLoCo 作者官文与 07-12 Daily exact-v1 同核 | 已检查 | 不当另一个家族；WAN 精度/拓扑仍按 Daily 限定 |
| SRC-SAKANA-AI | 复用机构账 Blog 的 2024 条目及隔年夹界；合并同日英日文 | 已检查 | 限公开技术切片，不取范围外风险主体 |
| SRC-RECURSIVE | 官方研究公开线始于 2026 | 不适用 | 限注册公开研究线 |
| SRC-MIND-LAB | Updates 到最早 2025-12-01 Introducing Mind Lab | 不适用 | 不以母机构早期作品代替 |
| SRC-SAND-AI | Research 只见 2025-04-21 后原件 | 受阻 | 缺本窗原档或官方起点 |
| SRC-EVERMIND | Blog 所见最早定点 2025-11-18 | 受阻 | 缺本窗自有研究档或官方公开起点 |
| SRC-METR | 复用机构账的普通评估目录和日期；风险邻项只作边界 | 已检查 | 只记录测试规范或良性评估；不取攻防内容 |
| SRC-PYTORCH | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-MEGATRON-LM | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-DEEPSPEED | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-VERL | p1 触底，首个正式对象 v0.1rc 为 11-01（窗外）；本窗无分发记录 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-VLLM | 正式对象 07-06 v0.5.1 和 07-16 v0.5.2 夹窗，分发账本窗无 vLLM | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-SGLANG | 正式对象 07-04 v0.1.18 和 07-14 v0.1.20 夹窗；PyPI 0.1.19 首件 `2024-07-09T09:25:39.843641Z`，北京 07-09；三个确版 wheel 静态对照 | 已检查 | 只采本窗工件已有的语言 API 差额，非新后端或完备兼容保证 |
| SRC-TRITON-LANGUAGE | 正式 Release 页到 2025，无 2024 对象；本窗分发账无 Triton | 受阻 | 旧裸 tag 的同期公开时钟仍缺，不以提交日期或 PyPI 代替 |
| SRC-FLASHINFER | 07-12 v0.0.9 原件时钟；#363 确切补丁 | 已检查 | 定位 paged decode 分段元数据，不扩所有空输入路线 |
| SRC-NCCL | [B 旧档停点](../_sources/RELEASES_B.md#nccl-旧档与受阻)；已见文档与二进制时钟分别记 | 受阻 | 原 API 恢复后具名旧正式对象返回 404；缺同期可定日发行原件，不否定历史 tag 或分发 |
| SRC-HF-TRANSFORMERS | [Release B 2024-07](../_sources/RELEASES_B.md#2024-07)（已达相应项目列表底）： Transformers [v4.42.4](https://github.com/huggingface/transformers/releases/tag/v4.42.4) | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-KSERVE | [Release B 2024-07](../_sources/RELEASES_B.md#2024-07)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-RAY | [Release B 2024-07](../_sources/RELEASES_B.md#2024-07)（已达相应项目列表底）： Ray [ray-2.32.0](https://github.com/ray-project/ray/releases/tag/ray-2.32.0) | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-MCP | [Release B 2024-07](../_sources/RELEASES_B.md#2024-07)（已达相应项目列表底），本窗无该列表对象 | 不适用 | 限注册协议/SDK 的公开发布线，不能否证通用工具机制 |
| 表外：[WAIC 2024](https://english.shanghai.gov.cn/en-2024waic/) | 复用 [07-07](../../07/08/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[CCF 系统软件技术论坛](https://ccf.org.cn/13IDppF) | 复用 [07-07](../../07/08/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[Stanford Hazy Research](https://hazyresearch.stanford.edu/blog/2024-07-01-jrt) | 复用 [07-07](../../07/08/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| SRC-OPENREVIEW | 复用 [07-08](../../07/09/README.md#2-来源覆盖)、[07-12](../../07/13/README.md#2-来源覆盖)、[07-13](../../07/14/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| SRC-USENIX | 复用 [07-10](../../07/11/README.md#2-来源覆盖)、[07-11](../../07/12/README.md#2-来源覆盖)、[07-12](../../07/13/README.md#2-来源覆盖)、[07-13](../../07/14/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[Prime Intellect](https://www.primeintellect.ai/blog/opendiloco) | 复用 [07-11](../../07/12/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[Patronus AI](https://www.prnewswire.com/news-releases/patronus-ai-launches-lynx-state-of-the-art-open-source-hallucination-detection-model-302194659.html) | 复用 [07-11](../../07/12/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[NVIDIA 技术博客](https://developer.nvidia.com/blog/next-generation-of-flashattention/) | 复用 [07-12](../../07/13/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[llm.c](https://github.com/karpathy/llm.c/discussions/677) | 复用 [07-12](../../07/13/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[Patronus AI](https://www.patronus.ai/research/lynx-hallucination-detection-model) | 复用 [07-12](../../07/13/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |

## 3. 候选与判断

Ray、Gemma 2、FlashInfer 的确版已由非作者校准；SGLang 的确版透传与旧消费者反例也已独立复核。已在 Daily 处理的事件不重计。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang 0.1.19：语言 API 的 logprob 透传](https://pypi.org/project/sglang/0.1.19/#files) | 2024-07-09 | 可选的 logprob 范围和返回形态从语言 API 传入已有 runtime 消费端；2 + 2 + 1 = 5 | 标准完成 | 仅报告：确版包装器的历史接口差异，不更改 Ch51 的消费端参数契约 |
| [Ray 2.32.0：aDAG Developer Preview](https://github.com/ray-project/ray/releases/tag/ray-2.32.0) | 2024-07-11 | 重要修订：[W27 RC 同家族](../2024-W27/README.md#3-候选与判断)正式公开 Developer Preview 的预分配图和可选 GPU 通道；沿用原 6，不重复评分或再计 timeout | 深入完成 | 仅报告：预览版调度与通信契约，不追加稳定、弹性或生产承诺 |
| [Transformers v4.42.4：Gemma 2 滑窗层的 cache 契约](https://github.com/huggingface/transformers/releases/tag/v4.42.4) | 2024-07-12 | 重要修订：同步纠正滑窗层的奇偶判据与 cache update 参数消费；[W26 的 4.42 家族](../2024-W26/README.md#3-候选与判断)，不重复评分 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 缓存状态身份](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#先固定状态身份再扩大复用范围)，以 Ch51 的混合窗口作为对应实例 |
| [FlashInfer v0.0.9：空 KV 的分段元数据](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.9) | 2024-07-12 | 把零 page 的 batch 行保留为一个占位 chunk，避免 decode 分段索引与零长路径失配；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47 分页状态的算子交接](../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) |

## 4. 证据与知识整合

### [SGLang 0.1.19：语言 API 的 logprob 透传](https://pypi.org/project/sglang/0.1.19/#files)

[三枚官方 wheel](_sources/EVIDENCE.md#sglang-0119-确版差分)校验哈希后静态对照：0.1.18 的 runtime 已接收 logprob 字段，但语言 API 与同步/流式 endpoint 包装器未透传这些选项。0.1.19 的 `api.py` 与 `runtime_endpoint.py` 接通 `return_logprob`、`logprob_start_len`、`top_logprobs_num`、`return_text_in_logprobs`，只省略 `None`，不是把显式 false 或 0 当缺省。0.1.20 保留同一路径。额外 top-k/文本是可选输出成本，不把接口上线当新 logprob 算法、全客户端兼容或成本实测。0.1.18 已有 ragged/paged LSE 合并，不重计 W27；[Ch51 参数适配](../../../../books/part-05-inference-system/51-sglang.md#framework-到-engine-的配置适配不能静默丢弃参数)已讲发送者与实际消费者对齐，版本证据仅报告。

### [Ray 2.32.0：aDAG Developer Preview](https://github.com/ray-project/ray/releases/tag/ray-2.32.0)

正式 aDAG Developer Preview 明确是 Ray Core。[确版图执行实现](https://github.com/ray-project/ray/blob/ray-2.32.0/python/ray/dag/compiled_dag_node.py)按编译/执行阶段组织预分配 worker actor、输入/输出通道和可选 NCCL GPU–GPU 路径，而不是任意调用时重新分配图。W27 已审 RC 的分别提交/取回 timeout，不重计为正式版新语义或取消保证。预分配、重编译和资源丢失的恢复成本仍在，不外推 Serve 或实际吞吐。[Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#多模型依赖还需要一份可发布的计算图契约)已将图语义与服务可用分开。

### [Transformers v4.42.4：Gemma 2 滑窗层的 cache 契约](https://github.com/huggingface/transformers/releases/tag/v4.42.4)

[#31775](https://github.com/huggingface/transformers/pull/31775.diff)在 Gemma 2 attention 与 HybridCache 同时将滑窗判断改为零起下标的偶数层，cache update 从 `cache_kwargs` 取 `sliding_window`。按受影响正确性路径深入：若仅改 attention 或仅改 cache，读写窗口仍可能不一致。只采所改 Gemma 2 路径；[Ch51 的 Hybrid SWA](../../../../books/part-05-inference-system/51-sglang.md#hybrid-swa-的命中还要通过窗口有效性检查)也要求按实际消费层验证窗口，Ch45 状态身份原则不变。

### [FlashInfer v0.0.9：空 KV 的分段元数据](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.9)

[#363](https://github.com/flashinfer-ai/flashinfer/pull/363.diff)将 paged decode 的 `chunk_indptr` 增量从 `num_chunks` 改为 `max(num_chunks,1)`；零长分支仍写原 page indptr 和 `last_page_len=0`，page 数仍为 0。占位不等有效 token，也不代表输出向量以外的统计可消费。[W27 v0.0.8](../2024-W27/README.md#4-证据与知识整合)的 prefill/append 反侧（测试 LSE 指针为空）保留原处；本案只处理另一条 decode 索引路径，未跑原测试，不授全后端空行 LSE。Ch47 已分别验收调度、向量写回和辅助统计量。

### 跨日复用

[07-12 Daily](../../07/12/README.md#opendiloco)已核 OpenDiLoCo 在真实 WAN 的本地更新与伪梯度同步，另有条件性的精度实验。它调整训练更新频率，Ray 预览则预定执行/通信路径；两者都不能把通信拆分写成同幅墙钟加速。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，详见 §6。

**本窗终态保留项：** 各日报具名早稿、访问挑战与机构日期档按 §2 所链原日期、原身份和原件要求定点重开；旧 NCCL 与 Triton 只接明确绑定版本和时钟的同期官方原件；混元仅按原授权。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 07-08～07-14 七份日报与 OpenReview、USENIX 实际触发，A 无本窗正式对象，仍按 B/PyPI 核具体公开事件。重取 0.1.18 和 0.1.19 wheels 验 SHA，对照 `api.py`、同步/流式包装器和旧 `io_struct`；0.1.18 的独立选择辅助已有固定 logprob 请求，这次不是引入 logprob 能力。核 Ray 正式预览不重计 W27 的 RC、Gemma 2 #31775 缓存和 attention 同改、FlashInfer #363 零页占位及反侧；抽检 OpenDiLoCo 日报复用、W26 Transformers 同家族与 W27 FlashInfer 的另一空行机制。现有 Ch45/47/51 已覆盖状态、索引和消费契约，不写书。V3 一致性校验通过；未运行历史服务。
