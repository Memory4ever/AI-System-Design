# Weekly Research — 2024-W35

**规范：** V3
**窗口：** 2024-08-25 ～ 2024-08-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T15:17:54+08:00

## 1. 结论

三个技术家族已通过独立复核：FlashInfer 的分层 plan、KServe RC 的模型登记资格，以及 SGLang 批请求取消与后端采样的区别。复用七日日报，Books 无写入；不沿 SDK 状态声称真实执行已完成。

## 2. 来源覆盖

从 [七日实际窗口/日报路径](../_sources/DAILY_REUSE.md#2024-w35)、[逐日触发回执](../_sources/DAILY_TRIGGERS.md)只读复用原 §2～6；不重扫原榜或暂停入口。每周源采用[机构实际止点](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release A 恢复账](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B 对应月份](../_sources/RELEASES_B.md#2024-08)及[首件包记录](../_sources/PYPI.md#2024-w35)；这些是不同的公开时钟，未把共享账户记为本周重拉。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：7 日已检查 | 已检查 | 限当七日原入口与已存回执 |
| SRC-ANTHROPIC | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：1 日已检查、6 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-GOOGLE-AI | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：0 日已检查、7 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-META-AI | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：2 日已检查、5 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-QWEN | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：7 日已检查 | 已检查 | 限当七日原入口与已存回执 |
| SRC-DEEPSEEK | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：6 日已检查、1 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-MOONSHOT | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：5 日已检查、2 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-TENCENT-HUNYUAN | 七日已暂停记录；未访问 | 受阻 | 仅用户明示恢复 |
| SRC-ZAI | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：1 日已检查、6 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-BYTEDANCE-SEED | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：0 日已检查、7 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-BAIDU-ERNIE | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：3 日已检查、4 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-XIAOMI-MIMO | 七日以 2025 起的公开 MiMo 线为界 | 不适用 | 仅限此注册研究线 |
| SRC-MINIMAX | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：0 日已检查、7 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-ARXIV | [七日账](../_sources/DAILY_REUSE.md#2024-w35)：6 日已检查、1 日受阻 | 受阻 | 仅凭受阻日具名原榜或当期公告恢复，不重抓七日 |
| SRC-MISTRAL | 官方新闻档/发布档；08-07、08-21 具名近邻不移入本窗 | 已检查 | 只限实得历史官档 |
| SRC-AI2 | Papers 与 Research 切片；Digital Socrates 为窗前 | 已检查 | 年页收录日期不是首公开 |
| SRC-BLACK-FOREST-LABS | 官方 sitemap 的同期官稿与 Research/Blog 历史下界 | 受阻 | 只接该窗带日期的厂家公开原档，不把下界当无其它条目 |
| SRC-PHYSICAL-INTELLIGENCE | 官方 Research 读至 10-31 π₀ 末项 | 受阻 | 需此前同期官方原件，不按目录末尾推精确起点 |
| SRC-WORLD-LABS | Research/News 历史下界；最早技术研究卡 12-02 | 受阻 | 需同期机构技术原件；个人外链不当机构发布 |
| SRC-SSI | Updates 的 09-04 融资卡及前后可见边界 | 受阻 | 需同期带日期官方技术档；融资非技术 |
| SRC-REFLECTION-AI | Blog/Newsroom 已可见条目的历史下界 | 受阻 | 需 2024 同期官方档 |
| SRC-AMI-LABS | 正式公开启动 2026-03-10 | 不适用 | 限该公开项目 |
| SRC-THINKING-MACHINES | Connectionism 与 News 可见的 2025 下界 | 受阻 | 需同期资料或官方可定日的公开起点 |
| SRC-PRIME-INTELLECT | 07-11 至 10-11 公开可见卡夹界 | 已检查 | 限可见公开档；时间相邻不等其他条目不存在 |
| SRC-SAKANA-AI | 按官档日签；融资和独立技术差额分开 | 已检查 | 只从具名技术入口到原件，不扫描组织仓 |
| SRC-RECURSIVE | 官方研究线 2026 才公开走出 stealth | 不适用 | 限该研究线 |
| SRC-MIND-LAB | 机构公开介绍 2025-12-01 | 不适用 | 限该研究线 |
| SRC-SAND-AI | 官方目录止于 2025-04-21 三卡 | 受阻 | 需同期官方研究或可定公开的发行 |
| SRC-EVERMIND | 官方 Blog 现存下界 2025-11-18 | 受阻 | 缺 2024 自有同期目录/原件 |
| SRC-METR | 只筛官方普通评价切片及可见目录边界 | 已检查 | 风险任务不进入本稿；不声称无其它公开 |
| SRC-PYTORCH | 共享 Release A 恢复账和首件表皆未记录当窗正式对象或包 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-MEGATRON-LM | 共享 Release A 恢复账和首件表皆未记录当窗正式对象或包 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-DEEPSPEED | 共享 Release A 恢复账和首件表皆未记录当窗正式对象或包 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-VERL | Release A 正式对象从 11-01 RC 起；本窗无新增正式对象 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-VLLM | 共享 Release A 恢复账和首件表皆未记录当窗正式对象或包 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-SGLANG | 0.2.14/首包 08-26、post1 08-28、post2 08-29；固定 tag，不写正式 GitHub Release | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-TRITON-LANGUAGE | 正式 Release 年度账从 2025 起；本窗已核首包表无该项目 | 已检查 | 旧裸 tag 的公开时钟仅凭同期正式原档；不从两个入口外推无其他发布 |
| SRC-FLASHINFER | v0.1.6 08-27 正式对象；同页树、多层计划与兼容入口分开 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-NCCL | Release B 的 NCCL 旧档具名查止 | 受阻 | 需精确版本与日期的厂商原件 |
| SRC-HF-TRANSFORMERS | 共享 Release B 的对应月份完整窗口未列该项目正式对象 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-KSERVE | 0.14.0-rc0 正式 08-27；包首件 09-01 归 W36 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-RAY | 2.35.0 正式和包同北京 08-28；仪表盘口径不代调度机制 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-MCP | 三条登记通道正式发布对象到 10 月前无本窗记录 | 不适用 | 限登记历史公开线，不外推任何早期实现 |
| SRC-MLCOMMONS | [08-29 已验触发](../../08/29/README.md#4-证据与知识整合) | 已检查 | 规则、场景、长度与质量门不能换算 |
| SRC-TENSORRT-LLM | [08-30 已验触发](../../08/30/README.md#4-证据与知识整合) | 已检查 | 0.12.0 确版兼容只复用，不声称实跑 |

## 3. 候选与判断

正式表只列已获独立准入的唯一家族；后续同家族的重要修订在 §4 记录。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer v0.1.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.6) | 2024-08-27 | 分层计划读取同一分页 KV 容器，末层才消费调用者的 causal 标志；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#共享页的状态身份与完整性)已有物理页与请求可见范围之分；版本 wrapper 边界留报告。 |
| [KServe v0.14.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc0) | 2024-08-27 | ModelServer 只登记 ready 模型，非空清单无 ready 才失败；同族重要修订，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-KSERVE` [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#发布流量与回滚) 的加载状态与流量门 |
| [SGLang 0.2.14.post1](https://pypi.org/project/sglang/0.2.14.post1/#files) | 2024-08-28 | 批取消显式走本地逐请求派发，`cancelled` 状态不确认工作已停；2+1+2=5 | 标准完成 | 仅报告：未补 worker 回执；采样移动为对应版本的执行例，不改 Ch42／51 |

## 4. 证据与知识整合

### [FlashInfer v0.1.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.6)

同一分页 KV 容器可为多层挂不同页描述和 prefill 计划。除末层外明确关 causal；各 wrapper 读相同 KV 容器、返回自己的 attention 结果和 log-sum-exp，再归并状态。不能套为任意 mask、任意 recurrent cache 或已测吞吐。兼容的旧接口并没有同一发行就消失。[确版与代码反侧](_sources/EVIDENCE.md#flashinfer-多层计划)。

### [KServe v0.14.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc0)

[#3275](https://github.com/kserve/kserve/pull/3275.diff)在 ModelServer 循环中登记 `model.ready`；只有候选列表非空且无 ready 才抛 `NoModelReady`。用非空/全未就绪与空列表区分反例；其中一项可登记不等全部 ready，也不签业务 readiness 或线上放量。[RC 的确版与 owner](_sources/EVIDENCE.md#kserve-rc-ready-过滤)；PyPI 首包北京 09-01 在下周，不改 08-27 GitHub RC。

### [SGLang 0.2.14.post1](https://pypi.org/project/sglang/0.2.14.post1/#files)

[#1222](https://github.com/sgl-project/sglang/pull/1222.diff)先置作业 cancelling，逐条取 JSONL custom ID 发 abort，循环后置 cancelled，未等待 GPU worker 回执；tokenizer 层对未登记 ID 直接返回。不能据 API 值认运行停止、账单回滚或外部效果撤销。同期 [#1242](https://github.com/sgl-project/sglang/pull/1242.diff)让模型路径交 logits，调用者再采样并更新本轮 penalty，不从 graph 可重放推采样也在图内；post2 [#1252](https://github.com/sgl-project/sglang/pull/1252.diff)复用加载器的 expert 参数映射，保 expert/shard ID，不造新 router。三者不当速度对照；[确版依据](_sources/EVIDENCE.md#sglang-post1-两个分责)。

**范围与去重：** MLCommons 场景/长度/质量门与 TensorRT-LLM 的当期兼容性只链接已验 Daily，不重立项。KServe RC 与同名 stable 不混用。 [作者首批依据](_sources/FIRST_PASS.md)和[实审及反侧记录](_sources/EVIDENCE.md)保留原件与已核边界。未运行历史测试、未写 Books。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，详见 §6。

**本窗终态保留项：** arXiv 受阻日及其它目录缺档沿已验 Daily 的具名停点定点重开；NCCL 只接版本与日期对应的厂商原件。KServe 09-01 包在窗外，不用于为 08-27 RC 推断生产交付。 这些限制不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 08-26～09-01 七份日报、08-29 MLCommons 和 08-30 TensorRT-LLM 实际触发及已验原件、正式 A 空窗与 B／PyPI 实件。实读 FlashInfer v0.1.6 每层 plan、末层 causal 和 LSE 合成，KServe #3275 非空无 ready 才失败，SGL #1222 取消与无回执反例、#1242 sampler consumer 及 #1252 loader 映射反例。另核 0.2.14 两个官方 post 文件 SHA 及 37/27 路径改变，不将代码计数当证据。抽检 KServe RC 和后来 PyPI、Ray 仪表盘统计和实际调度分开。Ch47/61 已有覆盖；取消等具体版本留报告，不改 Books。V3 一致性校验通过；未运行历史 GPU/服务。
