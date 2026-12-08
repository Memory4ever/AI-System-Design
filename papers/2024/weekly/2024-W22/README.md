# Weekly Research — 2024-W22

**规范：** V3
**窗口：** 2024-05-26 ～ 2024-06-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T05:56:54Z

## 1. 结论

本窗两项标准审阅及一个 4.41 家族的重要修订：TP 投机的各 rank 共享本轮控制计划，FIM 区分缺口两侧输入，Transformers 4.41.2 的离线修复则因同版本 tag 与 PyPI wheel 的代码不同，必须按消费工件判断。三项均有非作者定点准入校准；HF 新增工件差异交整周终验。Ch48 与 Ch35/59 已有相应长期边界，Codestral 仅报告；不改书稿。

## 2. 来源覆盖

逐份核验 [05-27](../../05/27/README.md)、[05-28](../../05/28/README.md)、[05-29](../../05/29/README.md)、[05-30](../../05/30/README.md)、[05-31](../../05/31/README.md)、[06-01](../../06/01/README.md)、[06-02](../../06/02/README.md) 的日期、前一北京时间自然日、完成与 §6 通过。复用 [Daily 源记录](../_sources/DAILY_REUSE.md#2024-w22)及 [实触发索引](../_sources/DAILY_TRIGGERS.md)；[本周证据](_sources/EVIDENCE.md)区分发布、分发和去重，不重跑日源。

A 组统一复用[恢复后的九个实际分页及 85 个正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)；本窗 1 个。与 [PyPI 分发](../_sources/PYPI.md#2024-w22)分别记时钟，不外推裸 tag、普通提交或未存档事件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 7 份来源记录（2 日已检查）；实际停点见 [05-26](../../05/27/README.md#2-来源覆盖)、[06-01](../../06/02/README.md#2-来源覆盖) | 受阻 | 05-26、05-27、05-30、05-31、06-01：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-ANTHROPIC | 复用 7 份来源记录（2 日已检查）；实际停点见 [05-26](../../05/27/README.md#2-来源覆盖)、[05-31](../../06/01/README.md#2-来源覆盖) | 受阻 | 05-26、05-27、05-29、05-30、05-31：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-GOOGLE-AI | 复用 7 份来源记录（3 日已检查）；实际停点见 [05-26](../../05/27/README.md#2-来源覆盖)、[05-31](../../06/01/README.md#2-来源覆盖) | 受阻 | 05-26、05-27、05-30、05-31：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-META-AI | 复用 7 份来源记录（1 日已检查）；实际停点见 [05-26](../../05/27/README.md#2-来源覆盖)、[05-31](../../06/01/README.md#2-来源覆盖) | 受阻 | 05-26、05-27、05-28、05-29、05-30、05-31：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-QWEN | 复用 7 个日级目录及具名判断（[05-26](../../05/27/README.md#2-来源覆盖) 至 [06-01](../../06/02/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-DEEPSEEK | 复用 7 个日级目录及具名判断（[05-26](../../05/27/README.md#2-来源覆盖) 至 [06-01](../../06/02/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-MOONSHOT | 复用 7 份来源记录（1 日已检查）；实际停点见 [05-26](../../05/27/README.md#2-来源覆盖)、[06-01](../../06/02/README.md#2-来源覆盖) | 受阻 | 05-26、05-27、05-29、05-30、05-31、06-01：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-TENCENT-HUNYUAN | 原 Daily 按暂停或授权范围外处置，本周未访问 | 受阻 | 仅用户明确恢复授权后重开 |
| SRC-ZAI | 复用 7 份来源记录（0 日已检查）；实际停点见 [05-26](../../05/27/README.md#2-来源覆盖)、[06-01](../../06/02/README.md#2-来源覆盖) | 受阻 | 05-26、05-27、05-28、05-29、05-30、05-31、06-01：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-BYTEDANCE-SEED | 复用 7 份来源记录（0 日已检查）；实际停点见 [05-26](../../05/27/README.md#2-来源覆盖)、[06-01](../../06/02/README.md#2-来源覆盖) | 受阻 | 05-26、05-27、05-28、05-29、05-30、05-31、06-01：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-BAIDU-ERNIE | 复用 7 份来源记录（3 日已检查）；实际停点见 [05-26](../../05/27/README.md#2-来源覆盖)、[05-31](../../06/01/README.md#2-来源覆盖) | 受阻 | 05-26、05-27、05-30、05-31：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-XIAOMI-MIMO | 复用原 Daily 的来源适用性边界（[05-26](../../05/27/README.md#2-来源覆盖) 至 [06-01](../../06/02/README.md#2-来源覆盖)） | 不适用 | 仅限所注册公开研究线，不否定其他研究 |
| SRC-MINIMAX | 复用 7 份来源记录（0 日已检查）；实际停点见 [05-26](../../05/27/README.md#2-来源覆盖)、[06-01](../../06/02/README.md#2-来源覆盖) | 受阻 | 05-26、05-27、05-28、05-29、05-30、05-31、06-01：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-ARXIV | 复用 7 份来源记录（6 日已检查）；实际停点见 [05-28](../../05/29/README.md#2-来源覆盖) | 受阻 | 05-28：缺内页日期为 Tuesday 05-28 的 New/Cross/Replacement 合表；DataCite/OAI 辅助不代原榜 |
| SRC-MISTRAL | 05-29 Codestral 公告及共享实际 API 档 | 已检查 | 05-23 tool_call_id 窗外；不读现行 schema 反推 |
| SRC-AI2 | 复用 2024 Papers 主题切片与 Research 81→108；只核当窗有据入口 | 已检查 | 收录年份不等首次公开，查询限定主题 |
| SRC-BLACK-FOREST-LABS | 08-01 的官方公开启动晚于本窗 | 不适用 | 限注册发布线 |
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
| SRC-METR | 复用机构账的普通评估目录和日期；风险邻项只作边界 | 已检查 | 只记录测试规范或良性评估；不取攻防内容 |
| SRC-PYTORCH | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-MEGATRON-LM | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-DEEPSPEED | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-VERL | p1 触底，首个正式对象 v0.1rc 为 11-01（窗外）；本窗无分发记录 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-VLLM | 正式 v0.4.3：06-01 `00:25:13Z`；首包 `04:29:44.284977Z`；#4840 见 §4 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-SGLANG | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-TRITON-LANGUAGE | 正式 Release 页到 2025，无 2024 对象；PyPI 2.3.1 首件 `2024-05-27T21:44:18.740873Z`，北京 05-28 | 受阻 | 旧裸 tag 的同期公开时钟仍缺，不以提交日期或 PyPI 代替 |
| SRC-FLASHINFER | [Release B 2024-05](../_sources/RELEASES_B.md#2024-05)、[Release B 2024-06](../_sources/RELEASES_B.md#2024-06)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-NCCL | [B 旧档停点](../_sources/RELEASES_B.md#nccl-旧档与受阻)；已见文档与二进制时钟分别记 | 受阻 | 原 API 恢复后具名旧正式对象返回 404；缺同期可定日发行原件，不否定历史 tag 或分发 |
| SRC-HF-TRANSFORMERS | Release B 05-31 v4.41.2，包同日；对读两份补丁、确版 tag 和校验哈希的 PyPI wheel | 已检查 | #31010 双 guard 在官方 wheel，不在同名 tag；不把两工件视为等价 |
| SRC-KSERVE | [Release B 2024-05](../_sources/RELEASES_B.md#2024-05)、[Release B 2024-06](../_sources/RELEASES_B.md#2024-06)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-RAY | [Release B 2024-05](../_sources/RELEASES_B.md#2024-05)、[Release B 2024-06](../_sources/RELEASES_B.md#2024-06)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-MCP | [Release B 2024-05](../_sources/RELEASES_B.md#2024-05)、[Release B 2024-06](../_sources/RELEASES_B.md#2024-06)（已达相应项目列表底），本窗无该列表对象 | 不适用 | 限注册协议/SDK 的公开发布线，不能否证通用工具机制 |
| 表外：[GHArchive](https://www.gharchive.org/) | 复用 [05-27 源窗](../../05/28/README.md#2-来源覆盖)的 CogVLM2 公共事件（06–08Z），以及 [05-28 源窗](../../05/29/README.md#2-来源覆盖)的 CogVLM2、iVideoGPT、Qwen、CAL 具名切片（02/03/06Z） | 已检查 | 两日各按原记录停点复用，不是全平台扫描，不合并不同日期的事件 |
| 表外：[PyPI 发布索引](https://pypi.org/) | 复用 [05-28](../../05/29/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| SRC-OPENREVIEW | 复用 [05-28](../../05/29/README.md#2-来源覆盖)、[05-30](../../05/31/README.md#2-来源覆盖) 的原已验记录 | 受阻 | 原日级具名缺口与恢复条件见对应 §5，不扩大为常规扫描 |
| 表外：[EasyAnimate](https://github.com/aigc-apps/EasyAnimate/releases/tag/v1) | 复用 [05-30](../../05/31/README.md#2-来源覆盖) 的原已验记录 | 受阻 | 原日级具名缺口与恢复条件见对应 §5，不扩大为常规扫描 |
| 表外：[MAP-Neo](https://huggingface.co/m-a-p) | 复用 [05-30](../../05/31/README.md#2-来源覆盖) 的原已验记录 | 受阻 | 原日级具名缺口与恢复条件见对应 §5，不扩大为常规扫描 |
| 表外：[PositionCoupling](https://github.com/HanseulJo/position-coupling/tree/0cc57daf05bb658445d2d3ea8d4f732e38dee590) | 复用 [06-01](../../06/02/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |

## 3. 候选与判断

非作者已定点校准三项；Transformers 只列确版 4.41 家族纠错，不重计 W21 事件。HF 的 tag/wheel 差分已通过独立回读和整周复核。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Codestral：FIM 输入接口](https://mistral.ai/news/codestral/) | 2024-05-29 | 将中间补全与聊天指令分为不同使用路径，并区分公开权重与托管交付；2 + 1 + 2 = 5 | 标准完成 | 仅报告：供应商版接口和交付，Ch59/Ch81 不变 |
| [Transformers v4.41.2：本地权重加载纠错](https://github.com/huggingface/transformers/releases/tag/v4.41.2) | 2024-05-31 | 重要修订：wheel 中双 guard 关闭受影响的远端探测和自动转换，同名 tag 只关闭自动转换分支；[4.41 家族 W21 原记录](../2024-W21/README.md#3-候选与判断)，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 交付契约](../../../../books/part-04-training-system/35-checkpoint.md#deployment-artifact-的完整交接契约) 与 `PLATFORM-MODEL-REGISTRY` [Ch59 制品/登记分责](../../../../books/part-06-ai-infrastructure/59-model-registry.md#registry-与-artifact-store-的边界)；不新增历史加载器细节 |
| [vLLM v0.4.3：TP 投机控制流](https://github.com/vllm-project/vllm/releases/tag/v0.4.3) | 2024-06-01 | 驱动 rank 广播 lookahead 与禁用投机决策，其他 rank 跟随相同执行分支；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#拒绝之后从-kv-截断到跨状态原子提交) 已分草稿、目标校验和状态提交；此处为 TP 执行实例 |

## 4. 证据与知识整合

### [Codestral：FIM 输入接口](https://mistral.ai/news/codestral/)

官文 FIM benchmarks 与 Get started 分别给 Python/JavaScript/Java FIM 比较、公开权重研究/测试许可和托管端点。缺口两侧上下文与通用聊天的输入及验收不一样；HumanEval pass@1、RepoBench EM 和伙伴实践不同人口，未见固定负载下的补全质量和 TTFT。已有 [Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md) 的制品及消费权限边界，历史接口只留本周，不宣首次 FIM 或模型结构变化。

### [Transformers v4.41.2：本地权重加载纠错](https://github.com/huggingface/transformers/releases/tag/v4.41.2)

[v4.41.1 L3393](https://github.com/huggingface/transformers/blob/v4.41.1/src/transformers/modeling_utils.py#L3393)只判是否解析到文件。[v4.41.2 tag L3393–3436](https://github.com/huggingface/transformers/blob/v4.41.2/src/transformers/modeling_utils.py#L3393-L3436)含 [#31004](https://github.com/huggingface/transformers/pull/31004.diff)：本地模式跳过 safetensors 探测/自动转换，但 `else` 仍可进入 TF/Flax 诊断。相反，[PyPI 官方 4.41.2 wheel](https://pypi.org/project/transformers/4.41.2/#files)的 L3392 用 `not local_files_only and not is_offline_mode()` 同时保护这两支，与 [#31010](https://github.com/huggingface/transformers/pull/31010.diff)一致。PR 的测试在临时空 cache 验缺件，独立下载预热后再验加载；不宣称已运行、任意缓存都能加载或全引擎断网。见[分发哈希与两侧位置](_sources/EVIDENCE.md#transformers-确版与说明反证)。Ch35 已要求目标运行时对完整交付物单独验收，Ch59 已分存储、登记与可加载，不写版本专属规则。

### [vLLM v0.4.3：TP 投机控制流](https://github.com/vllm-project/vllm/releases/tag/v0.4.3)

[#4840 确切差分](https://github.com/vllm-project/vllm/pull/4840.diff)中 driver 发布 `num_lookahead_slots`／`disable_all_speculation`，non-driver 读同一次计划并走匹配路径，而不是各 rank 自行选支；零 lookahead 仍至少执行一次相应路径，不等于跳过执行。补丁含 TP=2 测试配置，未执行。只采受限通信合同，不是任意 draft/target TP 拓扑、验证等价性或吞吐证明。Ch48 已分开草稿、目标校验和提交，这一 TP 版本协议作为工程例保留。

### 跨日复用

[06-02 Daily](../../06/02/README.md#2-来源覆盖)按固定公共事件和源代码处理 PositionCoupling 工件，原 README 的 TBD 不代正式论文。与本周 Triton／vLLM 的「分发≠GitHub 对象≠机制证据」同理。[05-29 Daily](../../05/29/README.md#5-缺口与下一步)保留 05-28 的原榜缺口。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，详见 §6。

**本窗终态保留项：** 各日报具名早稿、访问挑战与机构日期档按 §2 所链原日期、原身份和原件要求定点重开；旧 NCCL 与 Triton 只接明确绑定版本和时钟的同期官方原件；混元仅按原授权。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 05-27～06-02 七份日报实际窗口，05-31 OpenReview 实际触发和原停点，以及 A 的 vLLM 0.4.3、B 与 PyPI 时钟。复核 Codestral FIM 输入及许可边界、#4840 的 TP driver/non-driver 同支与零 lookahead 反例；重取 Transformers 4.41.2 官方 wheel 校验 SHA，并对照同名 tag 原文件与 #31010，分清本地自动转换和 TF/Flax 探测。抽检 Triton 分发、05-23 Mistral API 窗前和确版 vLLM 的 PP/encoder-decoder 范围，不重计。现有 Ch35/48/59 足够承接，不改书。V3 一致性校验通过；未运行历史环境。
