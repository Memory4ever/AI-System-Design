# Weekly Research — 2024-W43

**规范：** V3
**窗口：** 2024-10-20 ～ 2024-10-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:25:41+08:00

## 1. 结论

10-27 汇编。引擎重叠调度、取消与预取清理都要区分已发起与可消费；训练侧另外分开 token loss 分母、encoder 与 decoder 的通信组。

逐份复用了七份已验收 Daily。上述家族已独立复核，本周未写 Books。

## 2. 来源覆盖

[七日路径、窗口与实际复用](../_sources/DAILY_REUSE.md#2024-w43)、[机构实查及停止](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[工程 A 正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B 正式对象](../_sources/RELEASES_B.md#全年-github-release-时钟索引)、[同期 PyPI](../_sources/PYPI.md#2024-w43)、[实际触发](../_sources/DAILY_TRIGGERS.md)、[本周证据与排除](_sources/START.md)。日级只复用路径、窗口、来源、证据及 Books 决定，不重抓。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 检查 3 / 受阻 4，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-ANTHROPIC | 受阻 4 / 检查 3，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-GOOGLE-AI | 受阻 5 / 检查 2，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-META-AI | 受阻 5 / 检查 2，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-QWEN | 受阻 3 / 检查 4，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-DEEPSEEK | 受阻 3 / 检查 4，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-MOONSHOT | 检查 6 / 受阻 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-TENCENT-HUNYUAN | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 原授权暂停，不访问 |
| SRC-ZAI | 受阻 6 / 检查 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-BYTEDANCE-SEED | 受阻 6 / 检查 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-BAIDU-ERNIE | 受阻 6 / 检查 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-XIAOMI-MIMO | 不适用 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 不适用 | 限该公开发布线 |
| SRC-MINIMAX | 受阻 6 / 检查 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-ARXIV | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w43) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-MISTRAL | 复用官方 News 混合旧切片和发布档至 2024-01-11 | 已检查 | 只限可见档；已审工件不按后出官博挪日 |
| SRC-AI2 | Research offsets 81/90/99/108 跨年夹界，Papers 按可见主题抽取 | 已检查 | 发表年不代公开日，Papers 宽列表不全扫 |
| SRC-BLACK-FOREST-LABS | 官方 sitemap 的四个可见 2024 官稿；Research 最早 2025-05-29 | 已检查 | 只限已取得的旧页，日期冲突的后出 Tools 不当本周证据 |
| SRC-PHYSICAL-INTELLIGENCE | 官方 Research 实读旧端 10-31 π₀ | 受阻 | 只保本窗缺可定日同期技术档，不从早端推此前不存在 |
| SRC-WORLD-LABS | 官方 Research 最旧 12-02，个人外链不作机构原件 | 受阻 | 欠可定日的本窗技术档 |
| SRC-SSI | 官网使命与 Updates 最早 09-04 融资 | 受阻 | 不能据融资、下界或当前目录写历史零；不读风险正文 |
| SRC-REFLECTION-AI | Blog/Newsroom 实读早端在 2025/2026 | 受阻 | 需要同期官方公开资料 |
| SRC-AMI-LABS | 2026-03-10 Official launch | 不适用 | 不拿前身项目填 2024 |
| SRC-THINKING-MACHINES | Connectionism 与 News 实读旧端 2025-09/10 | 受阻 | 只能补同期技术档或正式公开起点 |
| SRC-PRIME-INTELLECT | 官方 Blog 04-23→07-01/07-11→10-11→11-29，2025-01-06 夹界 | 已检查 | 商业入口、开训和完成分别记 |
| SRC-SAKANA-AI | 官方 Blog 2023-07 与 2025-01 夹住 2024；中间按具名稿、英日去重 | 已检查 | 不续母项目/安全范围外的主题 |
| SRC-RECURSIVE | 官方 2026 公开启动 | 不适用 | 不以个人先前活动倒签 |
| SRC-MIND-LAB | Updates 早端 2025-12-01 机构公开研究线 | 不适用 | 不套母机构材料 |
| SRC-SAND-AI | Research 三条具名原件止于 2025-04-21 | 受阻 | 缺可定日同期原件，不推机构未存在 |
| SRC-EVERMIND | Blogs 实得最早 2025-11-18 | 受阻 | 缺同期署名材料 |
| SRC-METR | Research 可见 2023-07→2025-01，复用普通评估切片 | 已检查 | 范围外材料不打开，不作目录命中为零 |
| SRC-PYTORCH | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-MEGATRON-LM | core_r0.9.0 10-24（10:30:36Z，ID 181691272）；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 确版审阅和 Books 另见 §3–5；对象时钟不代包时钟 |
| SRC-DEEPSPEED | v0.15.3 10-23（10-22T21:12:28Z，ID 181318910）；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 确版审阅和 Books 另见 §3–5；对象时钟不代包时钟 |
| SRC-VERL | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-VLLM | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-SGLANG | v0.3.4.post1 10-22（04:30:03Z，ID 181136099）；.post2 有 PyPI 包，不是本表另一个正式对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 确版审阅和 Books 另见 §3–5；对象时钟不代包时钟 |
| SRC-TRITON-LANGUAGE | 已验末页，2024 没有正式 Release 对象 | 受阻 | 仅裸 tag 首发时钟待有日期的同期原件，不由对象空推无源码 |
| SRC-FLASHINFER | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-NCCL | 厂商归档与 PyPI 已见范围；[原 API 恢复后 8 个具名旧对象均 404](../_sources/RELEASES_B.md#nccl-旧档与受阻) | 受阻 | 仅旧正式对象不可取得；不是当前限流、不是未发版本 |
| SRC-HF-TRANSFORMERS | 4.46.0 正式对象 10-24；同日 PyPI 已 yanked，不作推荐或新日期；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-KSERVE | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-RAY | ray-2.38.0 在 10-24，实取 #47847；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-MCP | TypeScript SDK 0.1.0 正式对象 10-23，发布说明只证初版制品；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-LM-EVAL-HARNESS | [10-21 Daily](../../10/21/README.md#2-来源覆盖)的原具名触发 | 已检查 | 只复用日报实查，不打开无关入口 |
| SRC-OPENREVIEW | Daily 未触发记录，不恢复暂停论坛 | 未触发 | 只复用日报实查，不打开无关入口 |

## 3. 候选与判断

以下五项已独立核证；已验收 Daily 的同一事件不另计。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang 0.3.4.post1](https://github.com/sgl-project/sglang/releases/tag/v0.3.4.post1) | 2024-10-22 | future token 与结果就绪分账，给 CPU 排程和 GPU 算子重叠路径；2+2+2=6 | 标准完成 | 仅报告：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md) 的运行时控制职责不依赖这版线程实现；不借 W49 默认启用和测量 |
| [DeepSpeed 0.15.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.3) | 2024-10-23 | trace 失效或步结束时先等在途预取再释放；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md) 现有 Stage 3 取参与释放分责，版内修正不授所有 hook 安全 |
| [Megatron Core 0.9.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_r0.9.0) | 2024-10-24 | encoder/decoder 各在独立 TP 参数上构建 rank 组，并有兼容上界；2+2+2=6 | 标准完成 | 已有覆盖 · `TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md#process-group-是执行语义) 已把组布局与实际共同执行绑定；确版整数边界仅报告 |
| [Transformers 4.46.0](https://github.com/huggingface/transformers/releases/tag/v4.46.0) | 2024-10-24 | 在受支持 causal LM 路径用跨累积组的有效目标总数；2+2+2=6 | 标准完成 | 已有覆盖 · `TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#一个-loss-mask-小例子) 已规定 shift、监督位置和实际分母；仅报告框架交付与撤回边界 |
| [Ray 2.38.0](https://github.com/ray-project/ray/releases/tag/ray-2.38.0) | 2024-10-24 | 已取消的排队请求不再驱动找副本循环；2+2+2=6 | 标准完成 | 仅报告：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机) 已分阶段；不是同版保证已分配任务的资源回收 |

## 4. 证据与知识整合

### [SGLang 0.3.4.post1](https://github.com/sgl-project/sglang/releases/tag/v0.3.4.post1)

[#1738](https://github.com/sgl-project/sglang/pull/1738.diff) 对应[确版 worker](https://github.com/sgl-project/sglang/blob/v0.3.4.post1/python/sglang/srt/managers/tp_worker_overlap_thread.py#L94-L136)：worker 解析 future token 映射，GPU 侧填实际下一 token；异步回拷另记 event，复制线程看到完成才转 CPU 输出。占位不等于 token 已提交，更不代表用户流已返回。离线 Engine API 是同版另一入口，不重复计或借会期日期。

### [DeepSpeed 0.15.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.3)

[#6557](https://github.com/deepspeedai/DeepSpeed/pull/6557.diff) 在 trace invalidate 和 reset_step 引入清理：逐 handle 等待、释放相应参数、清注册表；release_and_reset_all 另对在途项 pop 后 wait。不是取消所有通信，也不是无阻塞或永不回收错。该版还发布 gradient/offload API 和 safetensors 导出，但不借同 release 主张这些路径相互可替。

### [Megatron Core 0.9.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_r0.9.0)

[确版 L492–524](https://github.com/NVIDIA/Megatron-LM/blob/core_r0.9.0/megatron/core/parallel_state.py#L492-L524) 对显式 encoder TP 要求 encoder PP，并拒绝 encoder TP 大于 decoder TP；[L578–614](https://github.com/NVIDIA/Megatron-LM/blob/core_r0.9.0/megatron/core/parallel_state.py#L578-L614) 分建 rank generator 再按 group 类型拼合。这不是任意拓扑或 Mamba 旧 checkpoint 兼容；官方说明另保 Mamba checkpoint 分支限制与序列并行 dropout RNG 已知问题，未证其它改进。

### [Transformers 4.46.0](https://github.com/huggingface/transformers/releases/tag/v4.46.0)

[#34191](https://github.com/huggingface/transformers/pull/34191.diff) 的 loss helper 有分母才用 `sum / num_items_in_batch`，否则保 mean；[Trainer 确版 L5033–5049](https://github.com/huggingface/transformers/blob/v4.46.0/src/transformers/trainer.py#L5033-L5049) 先收集本次累积样本，再数 shift 后非 -100 标签。不能据此保证所有自定义 loss、数据并行全局分母或部分 batch 无差。该 PyPI 版本 yanked，不把正式 release 当安装推荐。

### [Ray 2.38.0](https://github.com/ray-project/ray/releases/tag/ray-2.38.0)

[#47847](https://github.com/ray-project/ray/pull/47847.diff) 在候选副本不足的排程循环清理队前已完成的 future，再判断 pending；具名测试是副本都忙、assignment 排队后取消。只证明当时排程分支，不承诺已分配请求、在途 GPU 算子或跨层取消回执。W49 的 handle 修正另归真实版本。

## 5. 缺口与下一步

**本窗终态保留项：**机构与每日来源的同期缺件沿上述实际日期、原入口和原 §5，只接有日期的同版资料。混元及原暂停身份不打开，不使用 Catchup。NCCL 原 API 已恢复、具名旧对象 404；只待同版同期发布原件。Triton 裸 tag 只待同期官方可定日原件。其余 A 来源不再作为限流待办。 仅以原日期对应的材料或授权定点重开，不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

核 10-21～10-27 七份 Daily 的原日期、处置及实际触发；A 三项、B Ray/Transformers/早期 MCP TS 的标签和时钟及分发互相独立。五项确版核证：SGLang future token 与 CPU 输出就绪、DeepSpeed 等待在途句柄后释放、Megatron encoder TP 与 PP 和 decoder TP 的约束、Transformers 仅在支持计算有效目标的累积路径使用新分母、Ray scheduler 跳过队头已取消 future 不等执行中的请求可撤。保 Transformers yanked 与 MCP SDK/公告/规格三个时钟反侧；按现有书稿范围不写 Books，未运行历史回归。

