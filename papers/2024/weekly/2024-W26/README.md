# Weekly Research — 2024-W26

**规范：** V3
**窗口：** 2024-06-23 ～ 2024-06-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T15:30:47+08:00

## 1. 结论

本周的新差额是实现边界，而非又一个模型版本：Ray 在返回放置组资源前先取消相应待处理 worker lease；FlashInfer 移除矩形 padded Decode 入口并保留 paged 路径；Transformers 的 Gemma 2 确版补丁分别纠正 cache 位置、后端 mask 和 eager softcap。三个材料家族已独立验收；Gemma 2 架构沿日报，不重复评分。无 Books 写入。

## 2. 来源覆盖

汇编日 2024-06-30。逐份核对前一自然日、完成与独立回执：[06-24](../../06/24/README.md)、[06-25](../../06/25/README.md)、[06-26](../../06/26/README.md)、[06-27](../../06/27/README.md)、[06-28](../../06/28/README.md)、[06-29](../../06/29/README.md)、[06-30](../../06/30/README.md)。周新增按[机构档](../_sources/INSTITUTIONS.md)、[正式 A 页](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[正式 B 页](../_sources/RELEASES_B.md#全年-github-release-时钟索引)和[PyPI](../_sources/PYPI.md#2024-w26)，不重复抓七日。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：受阻 7 | 受阻 | 原日报 §2/5 的实际档案边界不变，不写零材料 |
| SRC-ANTHROPIC | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：已查 1／受阻 6 | 受阻 | 原日报 §2/5 的实际档案边界不变，不写零材料 |
| SRC-GOOGLE-AI | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：受阻 7 | 受阻 | 原日报 §2/5 的实际档案边界不变，不写零材料 |
| SRC-META-AI | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：受阻 7 | 受阻 | 原日报 §2/5 的实际档案边界不变，不写零材料 |
| SRC-QWEN | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：已查 7 | 已检查 | 复用原查到的主题及版本，不重新发现 |
| SRC-DEEPSEEK | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：受阻 7 | 受阻 | 原日报 §2/5 的实际档案边界不变，不写零材料 |
| SRC-MOONSHOT | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：受阻 7 | 受阻 | 原日报 §2/5 的实际档案边界不变，不写零材料 |
| SRC-TENCENT-HUNYUAN | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：受阻 7 | 受阻 | 只在授权后才定点重开 |
| SRC-ZAI | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：受阻 7 | 受阻 | 原日报 §2/5 的实际档案边界不变，不写零材料 |
| SRC-BYTEDANCE-SEED | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：受阻 7 | 受阻 | 原日报 §2/5 的实际档案边界不变，不写零材料 |
| SRC-BAIDU-ERNIE | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：受阻 7 | 受阻 | 原日报 §2/5 的实际档案边界不变，不写零材料 |
| SRC-XIAOMI-MIMO | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：不适用 7 | 不适用 | 限当时未公开的注册 MiMo 发布线 |
| SRC-MINIMAX | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：受阻 7 | 受阻 | 原日报 §2/5 的实际档案边界不变，不写零材料 |
| SRC-ARXIV | [每日原覆盖切片](../_sources/DAILY_REUSE.md#2024-w26)：已查 7 | 已检查 | 复用原查到的主题及版本，不重新发现 |
| SRC-MISTRAL | 官方 News 可见旧档和 1 月尾边、Release Notes；6 月 5 日 fine-tuning 已归早周 | 已检查 | 限已有官方归档 |
| SRC-AI2 | Research offsets 81/90/99/108 跨年；Papers 2024 年页和限定主题 | 已检查 | 年页年份不能确定首公开 |
| SRC-BLACK-FOREST-LABS | 官方 08-01 首次公开启动公告、同期 sitemap | 不适用 | 仅这条公开发布线 |
| SRC-PHYSICAL-INTELLIGENCE | Research 可见最早 10-31、右邻 2025-01-16 | 受阻 | 尚未得本周可定日的官方研究档 |
| SRC-WORLD-LABS | Research 12-02 原型至次年档；05-16 是创始人单独演讲 | 受阻 | 缺本窗有明确机构署名的同期稿 |
| SRC-SSI | Updates 只见 09-04 公共融资与次年更新相邻 | 受阻 | 本窗技术原件及明确公开时钟未获 |
| SRC-REFLECTION-AI | Blog 实际公开卡止于 2025-08，Newsroom 更晚 | 受阻 | 缺同期官方技术归档 |
| SRC-AMI-LABS | 官方公开启动为 2026-03-10 | 不适用 | 限本项目 |
| SRC-THINKING-MACHINES | Connectionism 到 2025-09、News 到 2025-10 | 受阻 | 缺同期技术条目或明确的更晚官方起点 |
| SRC-PRIME-INTELLECT | 机构博客可见 04-23 至 11-29 五条，跨年到 2025-01-06；下一候选 07 月 | 已检查 | 只限可见官方目录 |
| SRC-SAKANA-AI | 官方英文/日文同页日期去重，2023-07 至 2025-01 夹界；06-13 DiscoPOP 早于本窗 | 已检查 | 不借扩展领域补数 |
| SRC-RECURSIVE | 官网走出 stealth、首批技术记录都是 2026 年 | 不适用 | 限该公开研究线 |
| SRC-MIND-LAB | 具名 Updates 2025-12-01 公开介绍 | 不适用 | 不套母机构研究 |
| SRC-SAND-AI | Research 末尾三条到 2025-04-21，两个具名仓 release 档 | 受阻 | 缺可定日的当期机构原件 |
| SRC-EVERMIND | 官方 Blogs 2025-11-18 最早实际可见 | 受阻 | 缺本窗自有研究制品 |
| SRC-METR | 官方 Research 2023-07-31～2025-01-31 夹界，读普通评价主题 | 已检查 | 不读风险任务操作或实现 |
| SRC-PYTORCH | A 两页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-MEGATRON-LM | A 一页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-DEEPSPEED | A 两页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-VERL | A 一页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-VLLM | A 两页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-SGLANG | A 一页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-TRITON-LANGUAGE | A 一页至末；未见当窗正式对象，PyPI 无本窗具名件 | 受阻 | 只接同期可定日的旧 tag 发布原件，不用提交时钟 |
| SRC-FLASHINFER | B 四页 100/100/100/91 至末；本窗 v0.0.7（ID 162965204）06-28；见 [#343](https://github.com/flashinfer-ai/flashinfer/pull/343.diff) | 已检查 | 旧对象再次直接访问限流，不影响已取正式对象和源变更 |
| SRC-NCCL | B 首末同页 20 条，仅及 2025；厂商旧档和 PyPI 另账；8 个具名 Release 对象核为 404 | 受阻 | 只有同版同期官方公开日才重开，旧 API 对象未取不证未发行 |
| SRC-HF-TRANSFORMERS | B 三页 100/100/89 至末；4.42.0～4.42.3 四个正式对象及同版 PyPI | 已检查 | 4.42.1～.3 只审确版差额 |
| SRC-KSERVE | B 一页 64 条至末且本周无正式对象，核同窗 PyPI | 已检查 | 限上述正式档 |
| SRC-RAY | B 两页 100/39 至末，Ray 2.31.0（ID 162647166）与同版 PyPI | 已检查 | 不把 2.32 预告当 2.31 已生效设置 |
| SRC-MCP | 规范/Python SDK 分别 1 页、TS SDK 3 页至末；最早所查正式对象在 10 月 | 已检查 | 本窗无已索引正式对象，不由后版否认其它早期软件 |
| SRC-OPENREVIEW | [06-29 §2](../../06/29/README.md#2-来源覆盖) 的 N258 较早同题 workshop 原件一次挑战后停止 | 受阻 | 延续原报告约束，只接可访问同期原件；不重新请求暂停身份 |

## 3. 候选与判断

独立复核确认下列三个家族及其同版本修订。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Ray 2.31.0](https://github.com/ray-project/ray/releases/tag/ray-2.31.0) | 2024-06-27 | 撤回已移除的 placement group 下潜在 worker lease，避免归还资源后再授予待处理租约；2+2+2=6 | 标准完成 | 仅报告：确版 Ray 资源回收顺序反例，不能外推任意组或所有执行者 fencing |
| [Transformers 4.42 家族](https://github.com/huggingface/transformers/releases/tag/v4.42.0) | 2024-06-27 | 对 HybridCache 的未知长度、FlashAttention 的局部遮罩和 eager attention softcap 分别恢复正确路径；2+2+2=6 | 标准完成 | 仅报告：Gemma 2 的长期机制已由 06-28 Daily 单独评估，本次不以三处实现纠错改写模型结论 |
| [FlashInfer v0.0.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.7) | 2024-06-28 | 移除旧 padded batch Decode 对外/构建路径，调用者须迁移到显式页表和有效尾页；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-PAGED-ATTENTION` · [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md) |

## 4. 证据与知识整合

### [Ray 2.31.0](https://github.com/ray-project/ray/releases/tag/ray-2.31.0)

GitHub UTC 06-26T22:06:37、包 21:45:32.336712 都是北京 06-27。[#45919](https://github.com/ray-project/ray/pull/45919.diff)让两个归还路径先取消仍在等的对应 lease：处理未用 bundles 为 intended，删除 placement group 按匹配组给 removed；已租 worker 有自己的销毁遍历。取消 disposition、资源归还、实际运行 worker 停止是三个动作，不能由测试源码推所有网络故障下无重复执行。同期 [#45854](https://github.com/ray-project/ray/pull/45854.diff)只把 GCS 恢复时识别为不用的 actor worker 改走实际销毁路径，不二次评分；[#46135](https://github.com/ray-project/ray/pull/46135.diff)修文件读的 preserve-order 分支，不证全图任意变换保序。2.32 的 Serve defaults 是预告。保留为这个版本的故障示例，不覆盖 [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) 集群准入和真实资源交付机制。

同版 [#45882](https://github.com/ray-project/ray/pull/45882.diff)把 Serve 关闭时的对象析构与「构造是否已经完成」分开：有实际 callable 对象时可以尝试析构，即便初始化还没结束；无可用对象则跳过，初始化未完成的异常与已初始化实例分别记录。仍可能因构造未设置的属性而失败；这不等于事务撤销、业务副作用归零或 placement group 资源已归还，也不建立新的 Books 约束。

### [Transformers 4.42 家族](https://github.com/huggingface/transformers/releases/tag/v4.42.0)

4.42.0 UTC 06-27T15:49:01；4.42.1/2/3 都为北京 06-28，本族不重复评分。注意三处是不同失败：[4.42.1 #31661](https://github.com/huggingface/transformers/pull/31661.diff)不把 HybridCache 的 `None` 当有效 past length；不是新增精确长度计算。[4.42.2 #31670](https://github.com/huggingface/transformers/pull/31670.diff)防 decoder layer 对 FlashAttention 2 走通用局部 mask 分支，不证明所有后端或 KV 布局相同。[4.42.3 #31698](https://github.com/huggingface/transformers/pull/31698.diff)在 eager Attention 的 mask 之前恢复带配置的 tanh softcap，和词表 logits 的最终 softcap 不是同一个点。未运行版本及模型组合，不从带 softcap 的理论/作者结果推所有后端等价。模型的层交替、局部/全局长度和评测边界直接复用 [06-28 Daily](../../06/28/README.md#4-证据与知识整合)，4.42.0 公告的型号描述不替原件。

### [FlashInfer v0.0.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.7)

B 的已取正式对象 clock 为 `2024-06-28T10:15:20Z`；[#343](https://github.com/flashinfer-ai/flashinfer/pull/343.diff)实去 padded 接口、生成代码和专门 kernel；paged wrapper 仍消费 page size、indptr、indices 和 last-page length。迁移不是重命名：消费者须自己给出逻辑页序列和尾页可用 token 范围，分页表、压尾和 workspace 都有维护成本。只说明这代 FlashInfer 接口，无「此前不存在 paged」、无模型 Attention 语义变化、无任意页长/精度性能主张；W25 的 split-KV/GQA 不重列。Ch47 正文已覆盖页表从逻辑 token 到物理页、内存浪费和 kernel 读取的分工，本版本删接口无需再加。

另一个同窗 [#339](https://github.com/flashinfer-ai/flashinfer/pull/339.diff)在受影响的 attention 调用中接收可配置的 logit softcap，正值才进入这条参数化的分数变换，零保无 softcap；[固定 hook](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.7/include/flashinfer/attention/logits_post_hook.cuh#L24-L54)还处理 kernel 的 softmax 内部尺度。这不是删除 padded 入口所导致的语义变化，也不等 Gemma 2 在词表输出端另做 softcap。只取确版 attention 参数与分流，不能推出所有 dtype、布局或后端等价；仅报告，不重复评分。

## 5. 缺口与下一步

**本窗无可继续执行的待办。** FlashInfer #339 与 Ray #45882 已补入相应家族，原件、实际字句与不入 Books 的判断已由非作者回读；未重跑七日。

**本窗终态保留项：** 七日 §5 的具名档案仍按原日期、身份和记录定点重开；OpenReview N258 缺同期同题公开原件，沿 [06-29](../../06/29/README.md#5-缺口与下一步) 原限制。机构缺本窗带署名和公开时钟的官方原件，Triton/NCCL 需对应确版和同期公开时钟，不能用裸 tag、晚出网站或包替其他发布事件。混元仅用户明确恢复后重开。上述保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：`Arendt`（非作者）
结论：通过

[独立回执](_sources/INDEPENDENT.md)记录了七份已验 Daily 的实际窗口与具名触发、正式 A 0／正式 B 6／PyPI 5、三个家族逐项原件及三条代表排除。作者补入的 Ray #45882 和 FlashInfer #339 已对照原件回读，确认分别保留析构失败和零值旁路，不外推资源归还、模型语义或后端等价。两条均仅作同族版本证据，不新增评分或 Books 写入。外部保留项精确沿用 §5，未重试受限入口。签后 V3 结构与一致性校验通过。
